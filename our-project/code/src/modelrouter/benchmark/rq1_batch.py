"""Batch the existing official Harbor runner; retain one independent episode per unit."""
from __future__ import annotations

import argparse
import asyncio
from concurrent.futures import ThreadPoolExecutor, as_completed
from copy import deepcopy
from dataclasses import asdict
from datetime import datetime
from importlib.metadata import version
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import tomllib

from . import iterations
from .harbor_agent import legal_actions, mini_configuration
from .official_artifacts import audit_job
from . import docker_lifecycle as docker_gc
from modelrouter.providers.registry import MODEL_REGISTRY, V9_MODEL_IDS
from modelrouter.v9.capabilities.features import load_current
from modelrouter.providers.base import ProviderResponseError
from modelrouter.providers.provider import OpenAICompatibleProvider
from modelrouter.providers.protocols import Responses, response_error


def prepare(config_path, revision):
    config = json.loads(config_path.read_text())
    root = iterations.ROOT / config["result_dir"]
    if (root / "manifest.json").exists():
        return root, {**json.loads((root / "config.json").read_text()), "source_revision": revision,
                      "environment_source_revision": revision}
    registry = json.loads((iterations.ROOT / config["registry_path"]).read_text())
    dataset = next(d for d in registry if d["name"] == "terminal-bench" and d["version"] == "2.0")
    original = json.loads((iterations.ROOT / "router_data/terminal_bench_manifest.json").read_text())
    subsets = {t["task_id"]: subset for subset, group in original["subsets"].items() for t in group["tasks"]}
    source = iterations.ROOT / config["task_source"]
    tasks = []
    for task in dataset["tasks"]:
        if "task_ids" in config and task["name"] not in config["task_ids"]:
            continue
        definition = tomllib.loads((source / task["path"] / "task.toml").read_text())
        exposed = task["name"] in config["historically_exposed_tasks"]
        tasks.append({"task_id": task["name"], "path": task["path"],
                      "git_url": task["git_url"], "git_commit_id": task["git_commit_id"],
                      "original_subset": subsets[task["name"]], "historically_exposed": exposed,
                      "used_for_current_training": task["name"] in config["current_training_tasks"],
                      "used_for_model_selection": task["name"] in config["model_selection_tasks"],
                      "environment": definition["environment"], "agent": definition["agent"],
                      "verifier": definition["verifier"]})
    priority = {task: index for index, task in enumerate(config.get("task_priority", []))}
    tasks.sort(key=lambda t: (priority.get(t["task_id"], len(priority)), t["agent"]["timeout_sec"], t["task_id"]))
    config.update(source_revision=revision, started_at=iterations.now(), tasks=tasks,
                  capability_snapshot=(json.loads((iterations.ROOT / config["capability_snapshot_path"]).read_text())["capability_snapshot"]
                                       if config.get("capability_snapshot_path") else load_current()),
                  harbor_version=version("harbor"), mini_swe_version=version("mini-swe-agent"),
                  model_registry={k: asdict(MODEL_REGISTRY[k]) for k in V9_MODEL_IDS},
                  candidate_actions=legal_actions(V9_MODEL_IDS))
    units = [{"task_id": t["task_id"], "strategy_id": s["id"], "seed": seed,
              "unit_id": f"{t['task_id']}--{s['id']}--s{seed}", "status": "PENDING"}
             for t in tasks for s in config["strategies"] for seed in config["seeds"]]
    iterations.write_atomic(root / "config.json", config)
    (root / "jobs.jsonl").touch()
    iterations.write_atomic(root / "manifest.json", {
        "run_id": config["run_id"], "benchmark_name": "Terminal-Bench", "benchmark_version": "2.0",
        "source_revision": revision, "dataset": dataset, "tasks": tasks, "units": units,
        "protocol": {k: config[k] for k in ("max_steps", "max_output_tokens", "resources", "seeds")},
        "checkpoint_selection": "PREDECLARED_GLM_POOL_REPRESENTATIVES_NOT_PROVEN_STRONGEST",
        "capability_snapshot_id": config["capability_snapshot"]["snapshot_id"]})
    return root, config


def recovery_reason(path, restored_providers=()):
    """Recover technical interruptions only; never repeat a valid official score."""
    from .rq1_analysis import has_valid_official_reward, technical_interruption
    observed = [t for job in (path / "jobs").glob("*") for t in audit_job(job)["trials"]]
    events = iterations.rows(path / "events.jsonl")
    if any(has_valid_official_reward(t, events) for t in observed):
        return None
    if not observed:
        return None
    trial = max(observed, key=lambda t: t.get("finished_at") or "")
    interruption = technical_interruption(trial, events)
    if interruption:
        return interruption
    error = trial.get("error") or {}
    kind, message = error.get("exception_type"), error.get("exception_message", "")
    if (kind == "AttributeError" and message == "'NoneType' object has no attribute 'raw'"
            and "_set_timeout" in error.get("exception_traceback", "")):
        return "PROVIDER_RESPONSE_EOF"
    if ("gpt-6-luna" in restored_providers and kind == "RuntimeError"
            and message == "No active Luna account endpoint"):
        return "PROVIDER_ACCESS_RESTORED"
    if restored_providers and kind in ("NonZeroAgentExitCodeError", "HTTPError") and trial.get("reward") is None:
        request = next((e for e in reversed(events) if e.get("episode_id") == trial["trial_id"]
                        and e["event"] == "ERROR" and e.get("role") == "generator"), {})
        model, status = request.get("request_model_id"), request.get("http_status")
        if model in restored_providers and status == 401:
            return "PROVIDER_ACCESS_RESTORED"
        if model in restored_providers and status in (403, 404):
            attempts = request.get("account_attempts", [])
            retry = attempts[-1].get("attempt_index", 0) if attempts else 0
            suffix = f".retry-{retry:03d}" if retry else ""
            raw = path / "provider_responses" / f"{request['decision_id']}{suffix}.sse"
            response = raw.read_bytes().lower() if raw.is_file() else b""
            if (status == 403 and any(code in response for code in
                    (b"insufficient_balance", b"insufficient balance", b"subscription_not_found",
                     b"pre_consume_token_quota_failed"))
                    or model == "glm-5.3-flash" and status == 404 and b"model_not_found" in response):
                return "PROVIDER_ACCESS_RESTORED"
    if kind == "PermissionError" and "/proc/self/fd/" in message:
        return "PRIVATE_CONFIG_DESCRIPTOR_UNAVAILABLE"
    if kind == "NonZeroAgentExitCodeError":
        request = next((e for e in reversed(events)
                        if e.get("episode_id") == trial.get("trial_id")
                        and e.get("event") == "ERROR"
                        and e.get("http_status") is not None), {})
        status = request.get("http_status")
        if status in (408, 429, 500, 501, 502, 503, 504, 509, 520, 522, 524):
            return "PROVIDER_HTTP"
    if "FileExistsError" in message and "provider_responses" in message:
        return "PROVIDER_CAPTURE_COLLISION"
    if kind == "NonZeroAgentExitCodeError" and any(e.get("episode_id") == trial["trial_id"]
            and e["event"] == "AGENT_OUTPUT_LIMIT" for e in events):
        return "AGENT_OUTPUT_LIMIT_NO_VALID_REWARD"
    if trial.get("reason", "").startswith("Official test dependency") or "CTRF report absent" in trial.get("reason", ""):
        return "VERIFIER_DEPENDENCY"
    if kind in ("URLError", "RemoteDisconnected", "ConnectionResetError", "TimeoutError", "IncompleteRead"):
        return "PROVIDER_TRANSPORT"
    if kind == "HTTPError" and any(str(code) in message for code in (408, 429, 500, 502, 503, 504, 509, 520, 522, 524)):
        return "PROVIDER_HTTP"
    if kind in ("ProviderResponseError", "JSONDecodeError"):
        request = next((e for e in reversed(iterations.rows(path / "events.jsonl"))
                        if e.get("episode_id") == trial["trial_id"] and e.get("event") == "GENERATOR_END"), {})
        if kind == "ProviderResponseError" and message in ("error", "INCOMPLETE_RESPONSE") and request.get("diagnostic_capture_enabled"):
            response = json.loads((path / "provider_responses" / (request["decision_id"] + ".json")).read_text())["response"]
            if message == "INCOMPLETE_RESPONSE" and request["protocol"] == "responses":
                with (path / "provider_responses" / (request["decision_id"] + ".sse")).open("rb") as raw:
                    response, _ = Responses.read(raw, True, 0, None, b"", OpenAICompatibleProvider._record_response_bytes)
                if "_stream_end" in response:
                    request = dict(request, response_stream=True, stream_end=response["_stream_end"])
            message = response_error(response, request["protocol"])
        if kind == "ProviderResponseError" and (request.get("finish_reason") == "length" or
                (request.get("incomplete_details") or {}).get("reason") == "max_output_tokens"):
            return "AGENT_OUTPUT_LIMIT_NO_VERIFIER"
        if kind == "ProviderResponseError" and message in ("incomplete_stream", "upstream_http2_stream_error"):
            return "PROVIDER_INTERRUPTED_RESPONSE"
        if kind == "JSONDecodeError" and "Unterminated string" in message or kind == "ProviderResponseError" and OpenAICompatibleProvider._retryable(ProviderResponseError(message, {}, request), request):
            return "PROVIDER_INTERRUPTED_RESPONSE"
    runtime_log = Path(trial["runtime_log"]) if trial.get("runtime_log") else None
    if kind == "VerifierTimeoutError" or (kind == "AgentTimeoutError" and runtime_log
            and "VerifierTimeoutError" in runtime_log.read_text()):
        stdout = Path(trial["trial_dir"]) / "verifier/test-stdout.txt"
        output = stdout.read_text() if stdout.exists() else ""
        if "test session starts" in output:
            if (path.parent.parent.name == "overfull-hbox" and output.rstrip().endswith("test_outputs.py")
                    and datetime.fromisoformat(trial["started_at"]) <
                    datetime.fromisoformat("2026-11-15T15:11:54+00:00")):
                return "VERIFIER_TIMEOUT_BEFORE_KVM"
            if (path.parent.parent.name == "filter-js-from-html" and "Installed 24 packages in " in output
                    and output.rstrip().endswith("test_outputs.py")):
                return "VERIFIER_CHROMIUM_ORPHAN_RESOURCE_EXHAUSTION"
            if (path.parent.parent.name == "query-optimize" and output.rstrip().endswith("test_outputs.py")
                    and not any(e.get("event") == "EXECUTION_ENVIRONMENT" and
                        e.get("episode_id") == trial["trial_id"] for e in iterations.rows(path / "events.jsonl"))):
                return "VERIFIER_REFERENCE_QUERY_TIMEOUT_BEFORE_KVM"
            if (path.parent.parent.name == "pytorch-model-recovery" and "Installed 31 packages in " in output
                    and "m " in output.split("Installed 31 packages in ", 1)[1].splitlines()[0]):
                return "VERIFIER_PACKAGE_COPY_TIMEOUT"
            if (path.parent.parent.name == "pytorch-model-cli" and output.rstrip().endswith("collecting ...")
                    and any(line.startswith("Fetched ") and "min " in line for line in output.splitlines())):
                return "VERIFIER_SYSTEM_PACKAGE_DOWNLOAD_TIMEOUT"
            if (path.parent.parent.name == "pytorch-model-cli" and output.rstrip().endswith("collecting ...")
                    and "Installed 20 packages in " in output and
                    "m " in output.split("Installed 20 packages in ", 1)[1].splitlines()[0]):
                return "VERIFIER_PACKAGE_COPY_TIMEOUT"
            return None
        if (any(s in output.lower() for s in ("downloading", "apt-get", "fetch", "failed to connect"))
                or path.parent.parent.name in ("caffe-cifar-10", "overfull-hbox") and " InRelease" in output):
            return "VERIFIER_DOWNLOAD_TIMEOUT"
    if kind == "EnvironmentStartTimeoutError":
        return kind
    if kind == "RuntimeError" and (any(s in message for s in ("failed to fetch anonymous token", "connection refused", "Connection refused", "502 Bad Gateway"))
            or "failed to resolve reference" in message and any(s in message for s in ("EOF", "connection reset by peer"))
            or all(s in message for s in ("apt-get update", "InRelease", "NOSPLIT"))
            or path.parent.parent.name == "qemu-startup" and all(s in message for s in
                ("Failed to fetch http://deb.debian.org/debian-security/", "404  Not Found"))):
        return "ENVIRONMENT_NETWORK"
    return None


def run_unit(root, config, unit, strategy, unavailable, recover_infrastructure=False, restored_providers=()):
    if unit["strategy_id"] in unavailable and not recover_infrastructure:
        return dict(unit, status="UNAVAILABLE_PROVIDER_EFFORT", cause=unavailable[unit["strategy_id"]])
    path = root / ".private/episodes" / unit["task_id"] / unit["strategy_id"] / str(unit["seed"])
    job = path / "jobs" / unit["unit_id"]
    observed = audit_job(job)
    state = path / "resume_state.json"
    if recover_infrastructure or restored_providers:
        reason = recovery_reason(path, restored_providers)
        if reason is None or restored_providers and reason != "PROVIDER_ACCESS_RESTORED":
            return dict(unit, status="FINISHED", reused=True)
        recovery, _, _ = iterations.prepare_recovery(path, reason, config)
        job = path / "jobs" / recovery["job_name"]
        observed = audit_job(job)
    if observed["status"] == "OFFICIAL_ARTIFACT_VERIFIED" or state.exists() and json.loads(state.read_text())["status"] in ("EVALUATED", "PARTIAL"):
        return dict(unit, status="FINISHED", reused=True)
    if not state.exists():
        v9 = deepcopy(config["v9_config"])
        v9.update(strategy.get("v9_config", {}))
        v9.update(teacher_enabled=strategy.get("teacher_enabled", False),
                  capability_snapshot=config["capability_snapshot"])
        actions = [a for a in config["candidate_actions"] if a["model"] in v9.get("formal_model_ids", V9_MODEL_IDS)]
        if strategy.get("model"):
            v9["fixed_model_id"] = strategy["model"]
            actions = [a for a in actions if a["model"] == strategy["model"]
                       and (not strategy.get("effort") or a["native_effort"] == strategy["effort"])]
        elif strategy.get("effort"):
            actions = [a for a in actions if a["native_effort"] == strategy["effort"]]
        if strategy.get("checkpoint"):
            v9["router_checkpoint"] = {**strategy["checkpoint"], "socket_path": config["router_socket"]}
        runtime = json.loads((iterations.ROOT / "our-project/experiments/configs/benchmark_runtime.json").read_text())
        runtime.pop("dashboard_ssh", None)
        episode = {**runtime, "run_id": config["run_id"], "git_sha": config["source_revision"],
                   "dataset": "terminal-bench@2.0", "dataset_version": "2.0",
                   "dataset_git_sha": config["dataset_commit"], "task_source": str(iterations.ROOT / config["task_source"]),
                   "seed": unit["seed"], "agent": "modelrouter", "environment": "docker",
                   "model": "openai/gpt-6-luna", "max_steps": config["max_steps"],
                   "max_output_tokens": config["max_output_tokens"], "cost_limit": 0.0,
                   "harness_config": mini_configuration(config["max_steps"], 0.0),
                   "model_registry": config["model_registry"], "v9_config": v9,
                   "candidate_actions": actions, "policies": [unit["strategy_id"]],
                   "strategy_configs": {unit["strategy_id"]: {"policy": strategy["policy"]}},
                   "dashboard_output": str(path / "progress.json"),
                   "ledger_runs_root": str(path / "ledger-runs"), "ledger_root": str(path / "ledgers"),
                   "units": [{"task_id": unit["task_id"], "policy": unit["strategy_id"], "agent": "modelrouter",
                              "job_name": unit["unit_id"], "status": "PENDING", "pipeline_stage": "RQ1"}]}
        episode["environment_kwargs"].update(config.get("environment_kwargs", {}))
        iterations.start(path, episode)
    iterations.append(root / "jobs.jsonl", dict(unit, status="RUNNING", timestamp=iterations.now()))
    with (path / "batch.log").open("a") as output:
        result = subprocess.run([sys.executable, "-m", "modelrouter.benchmark", "resume", str(path)],
                                stdout=output, stderr=subprocess.STDOUT, env=dict(os.environ))
    observed = audit_job(job)
    mismatch = next((e for e in iterations.rows(path / "events.jsonl")
                     if e.get("native_effort_status") == "PROVIDER_REPORTED_MISMATCH"), None)
    return dict(unit, status="FINISHED" if observed["status"] == "OFFICIAL_ARTIFACT_VERIFIED" else "UNKNOWN",
                exit_code=result.returncode, reward=[t.get("reward") for t in observed["trials"]],
                timestamp=iterations.now(), evidence_path=str(path),
                unsupported_effort=bool(strategy.get("model") and mismatch),
                returned_effort=mismatch.get("returned_native_effort") if mismatch else None)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Official Terminal-Bench 2.0 RQ1 batch")
    parser.add_argument("config", type=Path)
    parser.add_argument("--source-revision", required=True)
    parser.add_argument("--collect-only", action="store_true")
    parser.add_argument("--stage", choices=("fixed", "router"), help="Execute one existing stage of the same comparison batch")
    parser.add_argument("--export-dir", type=Path, help="Public output directory")
    parser.add_argument("--watch-pids", type=int, nargs="+", help="Observe these existing batch processes without launching episodes")
    parser.add_argument("--watch-interval", type=int, default=1200, help="Seconds between batch snapshots; default 20 minutes")
    parser.add_argument("--recover-infrastructure", action="store_true", help="One separate attempt after a recorded technical fault; retain valid scores")
    parser.add_argument("--restored-provider", action="append", choices=V9_MODEL_IDS, default=[],
                        help="Resume only access failures for the specified model after its account is restored")
    parser.add_argument("--task", action="append", help="Select existing task IDs without changing the matrix")
    parser.add_argument("--exclude-task", action="append", default=[], help="Leave selected task IDs unexecuted; retain their existing results")
    parser.add_argument("--strategy", action="append", help="Select existing strategy IDs without changing the matrix")
    parser.add_argument("--unit", action="append", help="Select an exact existing task/strategy/seed unit ID")
    parser.add_argument("--router-workers", type=int, help="Router concurrency for this invocation")
    parser.add_argument("--fixed-workers", type=int, help="Fixed strategy concurrency for this invocation")
    parser.add_argument("--after-pids", type=int, nargs="+", help="Wait for existing batches before executing this batch")
    parser.add_argument("--then-config", type=Path, action="append", help="Continue with another saved batch after this one")
    args = parser.parse_args(argv)
    credential_path = os.environ.get("EXTERNAL_TEXT_MODEL_CONFIG", "")
    if credential_path.startswith("/proc/self/fd/"):
        os.environ["EXTERNAL_TEXT_MODEL_CONFIG"] = credential_path.replace("/proc/self/", f"/proc/{os.getpid()}/", 1)
    if args.after_pids:
        # Keep the same private memfd open across the preceding holder's natural exit.
        fd = os.open(os.environ["EXTERNAL_TEXT_MODEL_CONFIG"], os.O_RDONLY)
        os.environ["EXTERNAL_TEXT_MODEL_CONFIG"] = f"/proc/{os.getpid()}/fd/{fd}"
        async def await_batches():
            while any(Path(f"/proc/{pid}").exists() for pid in args.after_pids):
                await asyncio.sleep(20)
        asyncio.run(await_batches())
    root, config = prepare(args.config, args.source_revision)
    if args.router_workers is not None:
        config["concurrency"]["router"] = args.router_workers
    if args.fixed_workers is not None:
        config["concurrency"]["fixed"] = args.fixed_workers
    config["router_socket"] = str(iterations.ROOT / ".runtime" / (config["run_id"] + "-router.sock"))
    units = json.loads((root / "manifest.json").read_text())["units"]
    units = [u for u in units if (not args.task or u["task_id"] in args.task)
             and u["task_id"] not in args.exclude_task
             and (not args.strategy or u["strategy_id"] in args.strategy)
             and (not args.unit or u["unit_id"] in args.unit)]
    # Pin every image the remaining units declare, so a collection triggered by one
    # finishing episode can never delete an image a queued episode still needs.
    if os.environ.get("MODELROUTER_DOCKER_GC", "auto").strip().lower() not in ("off", "0", "false", "no"):
        try:
            docker_gc.register_queue(root, config, units)
        except Exception as exc:  # housekeeping must never break a batch
            iterations.event(root, "ERROR", category="DOCKER_GC", error=f"queue: {exc}")
    from .rq1_analysis import export_batch_results
    if args.watch_pids:
        destination = args.export_dir or Path(tempfile.mkdtemp(prefix="rq1-watch-export.", dir=iterations.ROOT / ".runtime"))
        async def watch():
            while True:
                result = export_batch_results(root, config, destination)
                groups = [r for r in result["strategies"] if r["subset"] == "all"]
                live = [pid for pid in args.watch_pids if Path(f"/proc/{pid}").exists()]
                fields = ("tasks", "attempted", "harbor_trial_count", "reward_1", "reward_0", "no_official_reward", "running", "not_started")
                print(json.dumps({"observed_at": iterations.now(), "controllers_running": live,
                                  "export_dir": str(destination), "interval_sec": args.watch_interval,
                                  **{field: sum(r[field] for r in groups) for field in fields}}, ensure_ascii=False), flush=True)
                if not live:
                    return 0
                await asyncio.sleep(args.watch_interval)
        return asyncio.run(watch())
    if args.collect_only:
        export_batch_results(root, config, args.export_dir)
        return 0
    if args.recover_infrastructure or args.restored_provider:
        selected = []
        for unit in units:
            path = root / ".private/episodes" / unit["task_id"] / unit["strategy_id"] / str(unit["seed"])
            if not (path / "resume_state.json").exists():
                continue
            saved_units = json.loads((path / "resume_state.json").read_text())["units"]
            attempted_recovery = any(u.get("provider_retry_limit") == 100 for u in saved_units)
            if attempted_recovery and not (args.task or args.unit or args.restored_provider):
                continue
            reason = recovery_reason(path, args.restored_provider)
            if reason and (not args.restored_provider or reason == "PROVIDER_ACCESS_RESTORED"):
                selected.append(unit)
        units = selected
    if args.unit:
        print(json.dumps({"run_id": config["run_id"], "selected_units": [u["unit_id"] for u in units],
                          "concurrency": config["concurrency"]}), flush=True)
    worker = None
    unavailable = {r["strategy_id"]: r["unit_id"] for r in iterations.rows(root / "jobs.jsonl") if r.get("unsupported_effort")}
    try:
        for stage in ([args.stage] if args.stage else ("fixed", "router")):
            strategies = [s for s in config["strategies"] if s["stage"] == stage]
            by_id = {s["id"]: s for s in strategies}
            pending = [u for u in units if u["strategy_id"] in by_id]
            if not pending:
                continue
            if stage == "router":
                socket_path = Path(config["router_socket"])
                socket_path.unlink(missing_ok=True)
                command = strategies[0]["checkpoint"]["command"] + [
                    "--socket", str(socket_path), "--preload-config", str(root / "config.json")]
                worker = subprocess.Popen(command, stdout=subprocess.DEVNULL)
                # Readiness comes from the worker, not a model generation or a separate demo.
                import select
                while not socket_path.exists():
                    if worker.poll() is not None:
                        raise RuntimeError("Native Router worker exited before accepting requests")
                    select.select([], [], [], .1)
            with ThreadPoolExecutor(max_workers=config["concurrency"][stage]) as pool:
                futures = [pool.submit(run_unit, root, config, u, by_id[u["strategy_id"]], unavailable,
                                       args.recover_infrastructure, args.restored_provider) for u in pending]
                for future in as_completed(futures):
                    try:
                        record = future.result()
                    except Exception as exc:
                        unit = pending[futures.index(future)]
                        record = dict(unit, status="UNKNOWN", error_type=type(exc).__name__,
                                      error=str(exc), timestamp=iterations.now())
                    if record.get("unsupported_effort"):
                        unavailable[record["strategy_id"]] = record["unit_id"]
                    iterations.append(root / "jobs.jsonl", record)
                    print(json.dumps(record, ensure_ascii=False), flush=True)
    finally:
        if worker is not None:
            worker.terminate()
            worker.wait()
            Path(config["router_socket"]).unlink(missing_ok=True)
        export_batch_results(root, config, args.export_dir)
    for following in args.then_config or []:
        main([str(following), "--source-revision", args.source_revision,
              *(value for task in args.exclude_task for value in ("--exclude-task", task)),
              *(value for model in args.restored_provider for value in ("--restored-provider", model)),
              *(["--recover-infrastructure"] if args.recover_infrastructure else [])])
    return 0
