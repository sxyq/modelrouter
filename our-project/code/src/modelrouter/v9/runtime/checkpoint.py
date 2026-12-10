"""Use the existing native Adapter for an experimental server checkpoint."""
from __future__ import annotations

import json
import os
import re
import select
import socket
import socketserver
import subprocess
import sys
import time
from pathlib import Path
from uuid import uuid4

from modelrouter.agent.router_clients import RouterDecision
from modelrouter.benchmark.iterations import event
from modelrouter.serving.schemas import LegalAction, PreDecisionState, route_questions


class CheckpointRouterClient:
    def __init__(self, config, record_dir):
        self.checkpoint = config["router_checkpoint"]
        self.record_dir = str(record_dir)
        self.family = self.checkpoint.get("family", "laya")
        self.selection_scope = config.get("selection_scope", "MODEL_NATIVE_EFFORT")
        self.timeout = config.get("router_timeout_sec", 20.0)
        self.process = None

    def route(self, *, pre_decision_state, legal_actions, episode_id, decision_id, **_):
        limits = [value for value in (self.timeout, pre_decision_state.get("time_remaining_sec"))
                  if value is not None]
        timeout = min(limits) if limits else None
        if timeout is not None and timeout <= 0:
            raise TimeoutError("Original task Router deadline reached")
        actions = {action.action_id: action.model_dump()
                   for action in map(LegalAction.model_validate, legal_actions)}
        target = "route_decision"
        payload = {
            "episode_id": episode_id, "decision_id": decision_id,
            "record_dir": self.record_dir,
            "checkpoint_path": self.checkpoint["path"],
            "device": self.checkpoint.get("device", "cpu"),
            "router_family": self.family,
            "router_max_len": self.checkpoint.get("max_len", self.checkpoint.get("router_max_len", 8192)),
            "router_head_max_len": self.checkpoint.get("head_max_len", 512),
            "state": PreDecisionState.model_validate(pre_decision_state).router_text(),
            "questions": route_questions([LegalAction.model_validate(a) for a in actions.values()]),
            "selection_scope": self.selection_scope,
            "action_models": {key: action["model"] for key, action in actions.items()},
            "deadline": time.monotonic() + timeout if timeout is not None else None,
        }
        started = time.perf_counter()
        if self.checkpoint.get("socket_path"):
            with socket.socket(socket.AF_UNIX) as connection:
                connection.settimeout(timeout)
                connection.connect(self.checkpoint["socket_path"])
                connection.sendall((json.dumps(payload) + "\n").encode())
                with connection.makefile("r") as stream:
                    body = json.loads(stream.readline())
            if "error" in body:
                raise RuntimeError(body["error"])
        else:
            if self.process is None:
                self.process = subprocess.Popen(self.checkpoint["command"], stdin=subprocess.PIPE,
                                                stdout=subprocess.PIPE, text=True)
            self.process.stdin.write(json.dumps(payload) + "\n")
            self.process.stdin.flush()
            if not select.select([self.process.stdout], [], [], timeout)[0]:
                raise subprocess.TimeoutExpired(self.checkpoint["command"], timeout)
            body = json.loads(self.process.stdout.readline())
        answer = body["answers"][target]
        probabilities = answer["probabilities"]
        return RouterDecision(
            request_id=str(uuid4()), router_family=self.family, checkpoint_id=body["checkpoint_id"],
            selected_action=actions[answer["choice"]],
            ranked_actions=[{"action": actions[key], "score": probability, "probability": probability}
                            for key, probability in sorted(probabilities.items(),
                                                              key=lambda item: item[1], reverse=True)],
            decision_latency_ms=(time.perf_counter() - started) * 1000,
            inference_latency_ms=body["decision_latency_ms"], confidence=answer.get("confidence"),
            router_identity={"router_run_id": body["run_id"],
                             "router_weights_path": body["weights_path"],
                             "router_initialization_ms": body["initialization_latency_ms"],
                             "router_process_reused": body["process_reused"],
                             "router_device": body["device"],
                             "router_gpu_wait_ms": body["gpu_wait_ms"],
                             "router_gpu_oom_retries": body.get("gpu_oom_retries", 0),
                             "router_device_transfer_ms": body["device_transfer_ms"],
                             "router_worker_pid": body["worker_pid"],
                             "router_cpu_time_sec": body["cpu_time_sec"],
                             "router_question_id": target,
                             "router_candidate_order": list(payload["questions"][target]["criteria"]),
                             "router_input_usage": body["usage"],
                             "router_selection_scope": self.selection_scope,
                             "router_model_stage": body["model_stage"],
                             "router_identity_source": "SERVER_NATIVE_ADAPTER_OVER_SSH_STDIO",
                             "router_identity_status": "SERVER_NATIVE_CHECKPOINT_METADATA"},
        )

    def close(self):
        if self.process is not None:
            self.process.stdin.close()
            try:
                self.process.wait(timeout=self.timeout)
            except subprocess.TimeoutExpired:
                self.process.kill()
                self.process.wait()
            self.process = None


def load_adapter(payload, adapters):
    initialized = time.perf_counter()
    checkpoint = Path(payload["checkpoint_path"]).resolve()
    reused = str(checkpoint) in adapters
    initialization_ms = 0.0
    if not reused:
        if payload["router_family"] == "kev":
            from modelrouter.serving.kev_adapter import KevAdapter
            adapter = KevAdapter(adapter_dir=str(checkpoint), device="cpu")
        else:
            from modelrouter.serving.laya_adapter import LayaAdapter
            adapter = LayaAdapter(model_dir=str(checkpoint), device="cpu")
            adapter.agent.cfg["max_len"] = payload["router_max_len"]
            adapter.agent.cfg["head_max_len"] = payload["router_head_max_len"]
        adapters[str(checkpoint)] = adapter
        initialization_ms = (time.perf_counter() - initialized) * 1000
    return adapters[str(checkpoint)], initialization_ms, reused


def answer(payload, adapters):
    import resource
    import torch
    record_dir = Path(payload["record_dir"])
    identity = {"episode_id": payload["episode_id"], "decision_id": payload["decision_id"],
                "worker_pid": os.getpid()}
    cpu_started = resource.getrusage(resource.RUSAGE_SELF)
    event(record_dir, "ROUTER_NATIVE_ADAPTER_START", **identity)
    adapter, initialization_ms, reused = load_adapter(payload, adapters)
    event(record_dir, "ROUTER_NATIVE_ADAPTER_END", initialization_ms=initialization_ms,
          process_reused=reused, **identity)
    checkpoint = Path(payload["checkpoint_path"]).resolve()
    device = payload.get("device", "cpu")
    gpu_wait_ms, transfer_ms, gpu_oom_retries = 0.0, 0.0, 0
    if device == "cuda":
        model = adapter.model if payload["router_family"] == "kev" else adapter.agent.model
        required_bytes = sum(t.numel() * t.element_size()
                             for t in (*model.parameters(), *model.buffers()))
    while True:
        if device == "cuda":
            before = time.perf_counter()
            event(record_dir, "ROUTER_GPU_WAIT_START", required_bytes=required_bytes, **identity)
            while True:
                if payload.get("deadline") is not None and time.monotonic() >= payload["deadline"]:
                    raise TimeoutError("Original task Router deadline reached while waiting for GPU memory")
                free_bytes = torch.cuda.mem_get_info()[0]
                if free_bytes >= required_bytes:
                    event(record_dir, "ROUTER_GPU_MEMORY_READY", free_bytes=free_bytes,
                          required_bytes=required_bytes, **identity)
                    break
                time.sleep(.1)
            gpu_wait_ms += (time.perf_counter() - before) * 1000
        try:
            if device == "cuda":
                before = time.perf_counter()
                event(record_dir, "ROUTER_NATIVE_TRANSFER_START", target_device="cuda", **identity)
                if payload["router_family"] == "kev":
                    adapter.model.to("cuda")
                    adapter.model.device = "cuda"
                    adapter.model.lm.set_attn_implementation("sdpa")
                else:
                    from laya.agent import _cuda_amp_dtype
                    adapter.agent.model.to("cuda")
                    adapter.agent.device = torch.device("cuda")
                    adapter.agent.dtype = _cuda_amp_dtype(adapter.agent.cfg.get("amp_dtype", "fp16"))
                    adapter.agent.amp_enabled = True
                transfer_ms += (time.perf_counter() - before) * 1000
                event(record_dir, "ROUTER_NATIVE_TRANSFER_END", target_device="cuda", **identity)
            event(record_dir, "ROUTER_NATIVE_FORWARD_START", **identity)
            with torch.inference_mode():
                questions = payload["questions"]
                model_stage = None
                if payload.get("selection_scope") == "MODEL_THEN_EFFORT":
                    model_answers, model_latency, model_usage = adapter.system_one(payload["state"], {
                        "route_model": {"type": "choice", "instructions":
                            "Select the model for the next agent generation. Prioritize task quality; "
                            "among adequate models, prefer lower cost. Native effort will be selected next.",
                            "criteria": {model: model for model in sorted(set(payload["action_models"].values()))}}})
                    model_stage = {"answer": model_answers["route_model"],
                                   "inference_latency_ms": model_latency, "usage": model_usage}
                    event(record_dir, "ROUTER_MODEL_SELECTION", **identity, **model_stage)
                    questions = {"route_decision": {**questions["route_decision"], "criteria": {
                        key: text for key, text in questions["route_decision"]["criteria"].items()
                        if payload["action_models"][key] == model_stage["answer"]["choice"]}}}
                answers, latency, usage = adapter.system_one(payload["state"], questions)
                if model_stage is not None:
                    latency += model_stage["inference_latency_ms"]
            event(record_dir, "ROUTER_NATIVE_FORWARD_END", inference_latency_ms=latency, **identity)
            break
        except torch.cuda.OutOfMemoryError as exc:
            allocation = re.search(r"Tried to allocate ([\d.]+) ([KMG]iB)", str(exc))
            if device != "cuda" or allocation is None or payload.get("deadline") is None:
                raise
            requested = float(allocation[1]) * 1024 ** {"KiB": 1, "MiB": 2, "GiB": 3}[allocation[2]]
            required_bytes = max(required_bytes, torch.cuda.memory_reserved()) + int(requested)
            gpu_oom_retries += 1
            print(json.dumps({"event": "ROUTER_GPU_ALLOCATION_WAIT", "error": str(exc),
                              "checkpoint_path": str(checkpoint), "required_bytes": required_bytes,
                              "attempt": gpu_oom_retries, "deadline": payload.get("deadline")}),
                  file=sys.stderr, flush=True)
        finally:
            if device == "cuda":
                before = time.perf_counter()
                event(record_dir, "ROUTER_NATIVE_TRANSFER_START", target_device="cpu", **identity)
                if payload["router_family"] == "kev":
                    adapter.model.to("cpu")
                    adapter.model.device = "cpu"
                    adapter.model.lm.set_attn_implementation("eager")
                else:
                    adapter.agent.model.to("cpu")
                    adapter.agent.device = torch.device("cpu")
                    adapter.agent.dtype = torch.float32
                    adapter.agent.amp_enabled = False
                torch.cuda.empty_cache()
                transfer_ms += (time.perf_counter() - before) * 1000
                event(record_dir, "ROUTER_NATIVE_TRANSFER_END", target_device="cpu", **identity)
    cpu_end = resource.getrusage(resource.RUSAGE_SELF)
    return {"answers": answers, "decision_latency_ms": latency, "usage": usage, "model_stage": model_stage,
            "initialization_latency_ms": initialization_ms, "process_reused": reused,
            "device": device, "gpu_wait_ms": gpu_wait_ms, "device_transfer_ms": transfer_ms,
            "gpu_oom_retries": gpu_oom_retries,
            "run_id": adapter.run_id, "checkpoint_id": str(checkpoint), "weights_path": str(checkpoint),
            "worker_pid": os.getpid(),
            "cpu_time_sec": cpu_end.ru_utime + cpu_end.ru_stime - cpu_started.ru_utime - cpu_started.ru_stime}


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--socket", type=Path)
    parser.add_argument("--preload-config", type=Path)
    parser.add_argument("--preload-strategy", action="append", default=[])
    args = parser.parse_args()
    adapters = {}
    if args.preload_config:
        for strategy in json.loads(args.preload_config.read_text())["strategies"]:
            if args.preload_strategy and strategy["id"] not in args.preload_strategy:
                continue
            checkpoint = strategy.get("checkpoint")
            if checkpoint:
                load_adapter({"checkpoint_path": checkpoint["path"],
                              "router_family": checkpoint["family"],
                              "router_max_len": checkpoint.get("max_len", 8192),
                              "router_head_max_len": checkpoint.get("head_max_len", 512)}, adapters)
    if args.socket:
        class Handler(socketserver.StreamRequestHandler):
            def handle(self):
                payload = json.loads(self.rfile.readline())
                try:
                    event(Path(payload["record_dir"]), "ROUTER_NATIVE_REQUEST_RECEIVED",
                          episode_id=payload["episode_id"], decision_id=payload["decision_id"],
                          worker_pid=os.getpid())
                    if payload.get("deadline") is not None and time.monotonic() >= payload["deadline"]:
                        raise TimeoutError("Original task Router deadline reached in request queue")
                    response = answer(payload, adapters)
                except Exception as exc:
                    response = {"error": f"{type(exc).__name__}: {exc}"}
                try:
                    self.wfile.write((json.dumps(response) + "\n").encode())
                except BrokenPipeError:
                    # Harbor already ended this task and closed its request socket.
                    return
        with socketserver.UnixStreamServer(str(args.socket), Handler) as server:
            args.socket.chmod(0o600)
            server.serve_forever()
    else:
        for line in sys.stdin:
            print(json.dumps(answer(json.loads(line), adapters)), flush=True)


if __name__ == "__main__":
    main()
