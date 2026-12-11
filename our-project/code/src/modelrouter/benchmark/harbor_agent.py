"""Official mini-swe-agent v2 with a per-request ModelRouter model hook.

Upstream owns the loop, parsing, observations and exit semantics.
The historical Agent Pilot loop is isolated in modelrouter.agent.legacy.
"""
from __future__ import annotations

import asyncio
import http.client
import json
import os
import time
import urllib.error
from importlib.metadata import version
from pathlib import Path

import litellm
import yaml
from harbor.agents.base import BaseAgent
from harbor.environments.docker.docker import DockerEnvironment
from harbor.agents.capabilities import AgentCapabilities
from harbor.agents.installed.base import NonZeroAgentExitCodeError, OutputTokenExceededError as HarborOutputTokenExceededError
from harbor.agents.installed.mini_swe_agent import convert_mini_swe_agent_to_atif
from harbor.models.agent.context import AgentContext
from harbor.models.trial.config import TaskConfig
from harbor.trial.errors import AgentTimeoutError
from minisweagent import package_dir
from minisweagent.agents.default import DefaultAgent
from minisweagent.environments.local import LocalEnvironment
from minisweagent.exceptions import Submitted
from minisweagent.models.litellm_model import LitellmModel
from minisweagent.models.utils.actions_toolcall import BASH_TOOL

from modelrouter.agent.state import AgentState, EpisodeStatus
from modelrouter.baselines.policy import create_policy
from modelrouter.providers.provider import OpenAICompatibleProvider, OpenAIResponsesProvider, ProviderResponseError
from modelrouter.providers.registry import ModelRegistry, V9_MODEL_IDS, legal_actions
from modelrouter.providers.usage import known_request_cost
from modelrouter.serving.schemas import LegalAction, PreDecisionState
from modelrouter.v9.runtime.context import record_tool_result, rq3_task_state
from .iterations import ROOT, append, event, now, rows


class OutputTokenExceededError(HarborOutputTokenExceededError, NonZeroAgentExitCodeError):
    """Retain Harbor's budget cause while its single-step handler runs the verifier."""


class A6000DockerEnvironment(DockerEnvironment):
    """Use upstream Docker transfers when its engine is on the remote VM."""

    def __init__(self, *args, apt_mirrors=None, verifier_dependencies=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.apt_mirror = (apt_mirrors or {}).get(self.environment_name) or (
            "http://mirrors.ustc.edu.cn/debian/"
            if self.environment_name in (
                "break-filter-js-from-html", "raman-fitting", "sanitize-git-repo",
                "sqlite-db-truncate", "tune-mjcf", "mteb-retrieve",
                "protein-assembly", "mteb-leaderboard") else None)
        self.verifier_dependencies = (verifier_dependencies or {}).get(self.environment_name)
        if self.verifier_dependencies:
            self._mounts.append({"type": "bind", "source": self.verifier_dependencies,
                                 "target": self.verifier_dependencies, "read_only": True})
            for archive in (Path(self.verifier_dependencies) / "cache/archive-v0").iterdir():
                self._mounts.append({"type": "bind", "source": str(archive),
                                     "target": "/root/.cache/uv/archive-v0/" + archive.name,
                                     "read_only": True})

    async def start(self, force_build):
        await super().start(force_build)
        if self.verifier_dependencies:
            await self._run_docker_compose_command([
                "exec", "-T", "main", "sh", "-ec",
                "ln -s " + self.verifier_dependencies + " /opt/modelrouter-verifier "
                "&& mkdir -p /root/.local/bin && cp /opt/modelrouter-verifier/bin/uv "
                "/opt/modelrouter-verifier/bin/uvx /opt/modelrouter-verifier/bin/env /root/.local/bin/ "
                "&& sed -i 's#/opt/modelrouter-verifier/cache#/root/.cache/uv#g; "
                "s#/opt/modelrouter-verifier/python#/root/.local/share/uv/python#g; "
                f"s#^export UV_INDEX_URL=.*#export UV_INDEX_URL={self._persistent_env['UV_INDEX_URL']}#g' /root/.local/bin/env "
                f"&& echo 'export UV_LINK_MODE={'symlink' if self.environment_name in ('pytorch-model-cli', 'pytorch-model-recovery', 'torch-pipeline-parallelism', 'torch-tensor-parallelism', 'mteb-retrieve') else 'copy'}' >> /root/.local/bin/env "
                "&& mkdir -p /root/.cache/uv/archive-v0 /root/.local/share/uv/python; "
                "for d in /opt/modelrouter-verifier/cache/*; do "
                "if [ \"${d##*/}\" != archive-v0 ]; then cp -a \"$d\" /root/.cache/uv/; fi; done; "
                "cp -a /opt/modelrouter-verifier/cache/.lock /opt/modelrouter-verifier/cache/CACHEDIR.TAG /root/.cache/uv/; "
                "for d in /opt/modelrouter-verifier/python/cpython-*; do "
                "cp -a \"$d\" /root/.local/share/uv/python/; done; "
                "cp -a /opt/modelrouter-verifier/python/.lock /root/.local/share/uv/python/.lock"])
        if self.apt_mirror:
            debian = self.apt_mirror.endswith("/debian/")
            expression = "s#http://(archive|security).ubuntu.com/ubuntu/?#" + self.apt_mirror + "#g"
            if debian:
                expression = ("s#http://deb.debian.org/debian-security/?#" +
                              self.apt_mirror.replace("/debian/", "/debian-security/") + "#g; "
                              "s#http://deb.debian.org/debian/?#" + self.apt_mirror + "#g")
            await self._run_docker_compose_command([
                "exec", "-T", "main", "sed", "-i", "-E",
                expression, "/etc/apt/sources.list.d/" + ("debian.sources" if debian else "ubuntu.sources")])
        apt_packages = {
            "pytorch-model-cli": "libgl1 curl ffmpeg libsm6 libxext6",
            "break-filter-js-from-html": "curl",
            "portfolio-optimization": "curl",
            "regex-chess": "curl",
            "train-fasttext": "curl",
            "video-processing": "curl",
            "sam-cell-seg": "libgl1",
            "git-leak-recovery": "curl",
            "qemu-startup": "curl",
            "raman-fitting": "curl",
            "sanitize-git-repo": "curl",
            "sqlite-db-truncate": "curl",
            "sqlite-with-gcov": "curl",
            "tune-mjcf": "curl",
            "mteb-retrieve": "curl",
            "protein-assembly": "curl",
            "rstan-to-pystan": "curl",
            "compile-compcert": "curl",
            "mteb-leaderboard": "curl",
        }
        if self.environment_name in apt_packages:
            if self.environment_name in (
                    "sam-cell-seg", "qemu-startup", "compile-compcert",
                    "git-leak-recovery", "rstan-to-pystan", "sqlite-with-gcov"):
                apt_command = "apt-get update && apt-get install -y " + apt_packages[self.environment_name]
            else:
                apt_command = ("cp -a /opt/modelrouter-verifier/apt/lists/. /var/lib/apt/lists/ "
                               "&& apt-get install -y " + apt_packages[self.environment_name])
            if self.environment_name == "qemu-startup":
                apt_command = ("find /etc/apt -maxdepth 2 -type f "
                               "\\( -name '*.list' -o -name '*.sources' \\) -exec sed -i "
                               "'/bullseye-security/s#http://deb.debian.org/debian-security#"
                               "https://archive.debian.org/debian-security#g' {} + && " + apt_command)
            apt_env = []
            for name in ("http_proxy", "https_proxy", "no_proxy", "NO_PROXY"):
                value = self._persistent_env[name]
                if name.lower() == "no_proxy":
                    value = ",".join(host for host in value.split(",")
                                     if host != "mirrors.ustc.edu.cn")
                apt_env.extend(("-e", f"{name}={value}"))
            await self._run_docker_compose_command([
                "exec", "-T", *apt_env, "main", "sh", "-ec",
                "cp -a /opt/modelrouter-verifier/apt/archives/. /var/cache/apt/archives/ "
                "&& echo 'DPkg::Lock::Timeout \"-1\";' > /etc/apt/apt.conf.d/99modelrouter-lock "
                "&& " + apt_command])
        if self.environment_name == "filter-js-from-html":
            # The official verifier kills ChromeDriver before quit; its browsers must exit too.
            launcher = "import ctypes,os,sys; ctypes.CDLL(None).prctl(1,15); os.execv(sys.argv[1],sys.argv[1:])"
            await self._run_docker_compose_command([
                "exec", "-T", "main", "python3", "-c",
                "from pathlib import Path; p=Path('/usr/bin/chromium'); "
                "p.write_text(p.read_text().replace('exec $LIBDIR/$APPNAME $CHROMIUM_FLAGS', "
                + repr("exec python3 -c '" + launcher + "' $LIBDIR/$APPNAME $CHROMIUM_FLAGS") + "))"])

    @property
    def capabilities(self):
        return super().capabilities.model_copy(update={"mounted": False})


def mini_configuration(max_steps=30, cost_limit=0.0):
    config = yaml.safe_load((package_dir / "config/mini.yaml").read_text())
    config["agent"].update(step_limit=max_steps, cost_limit=cost_limit, mode="yolo")
    # The official bash function tool does not use LiteLLM's MCP gateway.
    config["model"]["model_kwargs"]["_skip_mcp_handler"] = True
    # Both harness variants use the recorded chat-completions protocol.
    config["model"]["model_kwargs"]["_skip_responses_api_bridge"] = True
    config["model"]["model_kwargs"]["num_retries"] = 0
    return config


class PolicyModel(LitellmModel):
    """Reuse official tool handling; call the existing Provider once per query."""

    abort_exceptions = LitellmModel.abort_exceptions + [
        ValueError, RuntimeError, TypeError, OSError, http.client.HTTPException]

    def __init__(self, *, policy, state, record_dir, provider=None, seed=42, max_output_tokens=2048,
                 v9_config, candidate_actions=None, **kwargs):
        super().__init__(**kwargs)
        self.policy_name = policy
        if candidate_actions is not None:
            self.actions = [LegalAction.model_validate(action).model_dump() for action in candidate_actions]
        else:
            self.actions = legal_actions(v9_config.get("formal_model_ids", V9_MODEL_IDS))
        policy_key = {"joint_laya": "laya_v2", "joint_kev": "kev_4b"}.get(policy, policy)
        target = "gpt-6.1-terra" if policy == "fixed_strong" else "gpt-6-luna"
        target = v9_config.get("fixed_model_id", target)
        self.policy = create_policy(policy_key, seed=f"{seed}:{state.task_id}", target_model=target)
        self.state, self.record_dir = state, record_dir
        self.provider = provider
        if self.provider is None:
            provider_type = (OpenAIResponsesProvider if v9_config.get("generator_protocol") == "responses"
                             else OpenAICompatibleProvider)
            self.provider = provider_type(request_timeout_sec=None)
        self.max_output_tokens = max_output_tokens
        self.routing_granularity = v9_config.get("routing_granularity", "generation")
        self.last_router_decision = None
        self.last_route_phase = None
        self.last_route_subtask_id = None
        self.generator_stream = v9_config.get("generator_stream", True)
        self.last_metrics, self.usage = {}, []
        self.provider_failures = []
        self.fallback_used = False
        from modelrouter.v9.runtime.decision_hook import V9DecisionHook
        self.v9_hook = V9DecisionHook(v9_config, self.provider, Path(record_dir))
        if hasattr(self.policy, "client"):
            self.policy.client.protocol = "system_one"
            self.policy.client.endpoint = v9_config["router_endpoint"].rstrip("/")
            self.policy.client.timeout = v9_config.get(
                "router_timeout_sec", 60.0 if self.policy.client.router_family == "kev" else 20.0)
            if v9_config.get("router_checkpoint"):
                from modelrouter.v9.runtime.checkpoint import CheckpointRouterClient
                self.policy.client = CheckpointRouterClient(v9_config, self.record_dir)
        self.teacher_metrics = self.v9_hook.teacher_metrics
        self.action_validation = {action["action_id"]: "REAL_API_NOT_OBSERVED" for action in self.actions}

    def _query(self, messages, **kwargs):
        if self.state.status == EpisodeStatus.TIMEOUT:
            raise RuntimeError("Harbor episode timed out")
        decision_id = f"{self.state.episode_id}-{self.state.step_index}"
        snapshot = self.state.build_pre_decision_snapshot().to_dict()
        snapshot.update(decision_id=decision_id, decision_sequence=self.state.step_index)
        input_bound = len(json.dumps(messages, ensure_ascii=False).encode("utf-8"))
        conditions = [self.provider.candidate_conditions(ModelRegistry().get_spec(model), input_bound, self.max_output_tokens)
                      for model in dict.fromkeys(action["model"] for action in self.actions)]
        excluded = {row["model_id"] for row in conditions if row["exclusion_reason"]}
        available_actions = [action for action in self.actions if action["model"] not in excluded]
        snapshot["candidate_conditions"] = conditions
        if not available_actions:
            raise RuntimeError("No available model/effort candidate: " + json.dumps(conditions))
        subtask_id = (self.state.agent_state or {}).get("subtask_id")
        route_due = (self.last_router_decision is None or self.routing_granularity == "generation"
                     or self.last_router_decision.selected_action not in available_actions
                     or self.routing_granularity == "subtask" and subtask_id != self.last_route_subtask_id
                     or self.routing_granularity == "phase" and self.state.current_phase != self.last_route_phase)
        self.provider.request_timeout_sec = snapshot["time_remaining_sec"]
        self.provider.cancel_requested = lambda: self.state.status == EpisodeStatus.TIMEOUT
        self.provider.attempt_callback = lambda attempt: event(
            self.record_dir, "PROVIDER_ATTEMPT", **dict(attempt, episode_id=self.state.episode_id,
                                                       decision_id=decision_id, role="teacher"))
        snapshot = self.v9_hook.before_route(self.state, messages, snapshot, available_actions, route_due=route_due)
        snapshot = PreDecisionState.model_validate(snapshot).model_dump()
        self.state.pre_decision_snapshot = snapshot
        route_start = time.perf_counter()
        if route_due:
            event(self.record_dir, "ROUTER_START", episode_id=self.state.episode_id,
                  decision_id=decision_id, decision_sequence=self.state.step_index,
                  elapsed_time_sec=snapshot["elapsed_time_sec"], time_remaining_sec=snapshot["time_remaining_sec"],
                  capability_snapshot_id=snapshot.get("capability_snapshot_id"))
        if not route_due:
            decision = self.last_router_decision
        elif hasattr(self.policy, "client"):
            decision = self.policy.client.route(
                episode_id=self.state.episode_id, decision_id=decision_id,
                pre_decision_state=snapshot, legal_actions=available_actions,
                policy_version="mini-v9")
        else:
            fixed_effort = self.v9_hook.config.get("fixed_native_effort")
            if fixed_effort is not None and self.policy_name in ("fixed_strong", "fixed_cheap"):
                fixed_actions = [action for action in available_actions if action["model"] == self.policy.target_model
                                 and action["native_effort"] == fixed_effort]
                if not fixed_actions:
                    raise RuntimeError("The fixed model/effort is unavailable")
                decision = self.policy.select(self.state, fixed_actions)
            else:
                decision = self.policy.select(self.state, available_actions)
        selected = LegalAction.model_validate(decision.selected_action).model_dump()
        router_wall_ms = (time.perf_counter() - route_start) * 1000
        if route_due:
            self.last_router_decision = decision
            self.last_route_phase = self.state.current_phase
            self.last_route_subtask_id = subtask_id
        if self.state.router_time_sec is not None:
            self.state.router_time_sec += router_wall_ms / 1000
        if selected not in available_actions:
            raise ValueError("Selected action is not part of this trial's candidate set")
        self.state.last_decision_id = decision_id
        self.state.last_router_checkpoint_id = decision.checkpoint_id
        self.state.last_selected_action = selected
        self.v9_hook.after_route(decision, neural_route=route_due and hasattr(self.policy, "client"))
        router_identity = {key: value for key, value in self.v9_hook.current_context.items()
                           if key.startswith("router_") and key not in
                           ("router_checkpoint_id", "router_family", "router_fallback_used")}
        self.fallback_used = self.fallback_used or decision.fallback_used
        event(self.record_dir, "ROUTER_END" if route_due else "ROUTER_REUSE", episode_id=self.state.episode_id, step=self.state.step_index,
              decision_id=decision_id,
              routing_granularity=self.routing_granularity, decision_reused=not route_due,
              policy=self.policy_name, router_family=decision.router_family,
              router_latency_ms=router_wall_ms,
              inference_latency_ms=decision.inference_latency_ms if route_due else None,
              checkpoint_id=decision.checkpoint_id, fallback_used=decision.fallback_used,
              ranked_actions=decision.ranked_actions, confidence=decision.confidence,
              **router_identity,
              policy_implementation_status=self.policy.implementation_status,
              effort_validation_status=self.action_validation[selected["action_id"]],
              selected_action=selected, pre_decision_state=snapshot, legal_actions=available_actions)
        spec = ModelRegistry().get_spec(selected["model"])
        if self.state.status == EpisodeStatus.TIMEOUT:
            raise RuntimeError("Harbor episode timed out")
        self.provider.request_timeout_sec = self.state.time_budget_sec - self.state.elapsed_time_sec
        self.provider.attempt_callback = lambda attempt: event(
            self.record_dir, "PROVIDER_ATTEMPT", **dict(attempt, episode_id=self.state.episode_id,
                                                       decision_id=decision_id, role="generator"))
        started = time.perf_counter()
        event(self.record_dir, "GENERATOR_START", episode_id=self.state.episode_id, decision_id=decision_id,
              decision_sequence=self.state.step_index, selected_action=selected,
              elapsed_time_sec=self.state.elapsed_time_sec)
        response_error = None
        try:
            body, metrics = self.provider.query_raw(
                messages, spec, selected["native_effort"], self.max_output_tokens, [BASH_TOOL], self.generator_stream,
                raw_response_path=self.record_dir / "provider_responses" / f"{decision_id}.sse")
        except ProviderResponseError as exc:
            body, metrics = exc.response, exc.metrics
            response_error = exc
        except Exception as exc:
            duration_ms = (time.perf_counter() - started) * 1000
            if self.state.model_time_sec is not None:
                self.state.model_time_sec += duration_ms / 1000
            failed = event(self.record_dir, "ERROR", category="PROVIDER", error=type(exc).__name__,
                  error_message=str(exc), http_status=exc.code if isinstance(exc, urllib.error.HTTPError) else None,
                  episode_id=self.state.episode_id, decision_id=decision_id,
                  model=selected["model"], role="generator",
                  selected_model_id=spec.model_id, cost_model_id=spec.model_id,
                  actual_backend_model_id=None, request_model_id=spec.model_id,
                  returned_model_id=None, requested_native_effort=selected["native_effort"],
                  effective_native_effort=selected["native_effort"],
                  router_checkpoint_id=decision.checkpoint_id,
                  execution_mode="REAL_API",
                  cost_usd=None, actual_billed_cost_usd=None, usage_status="MISSING",
                  cost_status="UNKNOWN",
                  duration_ms=duration_ms,
                  account_attempts=getattr(exc, "account_attempts", []))
            self.provider_failures.append(failed)
            raise
        metrics = dict(metrics, episode_id=self.state.episode_id, decision_id=decision_id,
                       router_checkpoint_id=decision.checkpoint_id,
                       router_family=decision.router_family, **router_identity,
                       capability_snapshot_id=snapshot.get("capability_snapshot_id"))
        metrics["execution_mode"] = "REAL_API"
        identity_status = ("REAL_API_IDENTITY_MATCHED" if metrics["identity_status"] == "MATCHED_REQUEST"
                           else "REAL_API_IDENTITY_UNVERIFIED")
        effort_status = metrics["native_effort_status"]
        self.action_validation[selected["action_id"]] = effort_status
        metrics["model_validation_status"] = identity_status
        metrics["effort_validation_status"] = effort_status
        self.last_metrics = metrics
        self.usage.append(metrics)
        self.state.accumulated_cost_usd += known_request_cost(metrics) or 0
        metrics["agent_request_wall_ms"] = (time.perf_counter() - started) * 1000
        if self.state.model_time_sec is not None:
            self.state.model_time_sec += metrics["agent_request_wall_ms"] / 1000
        self.v9_hook.after_generation(metrics, selected, body)
        event(self.record_dir, "GENERATOR_END", **metrics,
              step=self.state.step_index, policy=self.policy_name, model=selected["model"],
              returned_model=metrics["returned_model_id"], effort=selected["native_effort"])
        self.state.step_index += 1
        if response_error is not None:
            raise response_error
        if metrics["protocol"] == "responses":
            calls = [{"id": item["call_id"], "type": "function",
                      "function": {"name": item["name"], "arguments": item["arguments"]}}
                     for item in body["output"] if item["type"] == "function_call"]
            content = "".join(part.get("text", "") for item in body["output"]
                              if item["type"] == "message" for part in item["content"])
            message = {"role": "assistant", "content": content}
            if calls:
                message["tool_calls"] = calls
            finish_reason = (body["incomplete_details"]["reason"]
                             if body["status"] == "incomplete" else "tool_calls" if calls else "stop")
            if finish_reason == "max_output_tokens":
                finish_reason = "length"
            body = {"id": body["id"], "model": body["model"],
                    "choices": [{"index": 0, "message": message,
                                 "finish_reason": finish_reason}],
                    "usage": {"prompt_tokens": metrics["prompt_tokens"],
                              "completion_tokens": metrics["completion_tokens"]}}
        return litellm.ModelResponse(**body)

    def _calculate_cost(self, response):
        # Upstream needs a number; unpriced API usage remains null in records.
        cost = self.last_metrics.get("cost_usd") or 0.0
        teacher_cost = sum(row.get("cost_usd") or 0 for row in self.v9_hook.last_teacher_metrics)
        return {"cost": cost + teacher_cost}

    @property
    def episode_usage(self):
        return self.usage + self.provider_failures + [row for row in self.teacher_metrics
                            if row.get("provider_request_attempted", True)]

    @property
    def complete_episode_cost_usd(self):
        usage = self.episode_usage
        return sum(row["cost_usd"] for row in usage) if usage and all(
            row.get("cost_usd") is not None for row in usage) else None

    def serialize(self):
        model_config = self.config.model_dump(mode="json")
        model_kwargs = model_config.get("model_kwargs", {})
        model_kwargs.pop("api_key", None)
        if model_kwargs.get("extra_headers"):
            model_kwargs["extra_headers"] = {name: value for name, value in model_kwargs["extra_headers"].items()
                                              if name.lower() != "authorization"}
        result = {"info": {"config": {"model": model_config,
                                    "model_type": type(self).__name__, "policy": self.policy_name,
                                    "legal_actions": self.actions,
                                    "action_validation": self.action_validation,
                                    "policy_implementation_status": self.policy.implementation_status},
                         "fallback_used": self.fallback_used, "provider_metrics": self.usage,
                         "provider_failures": self.provider_failures}}
        result["info"]["v9"] = {
            "teacher_metrics": self.teacher_metrics, "continuity": self.v9_hook.continuity,
            "capability_snapshot_id": self.v9_hook.capability_snapshot.get("snapshot_id"),
            "router_checkpoint_ids": sorted({row["router_checkpoint_id"] for row in self.usage}),
            "router_checkpoints": [dict(router_family=family, run_id=run_id, checkpoint_id=checkpoint_id)
                                   for family, run_id, checkpoint_id in sorted(
                                       {(row["router_family"], row.get("router_run_id"), row["router_checkpoint_id"])
                                        for row in self.usage}, key=lambda item: (item[0], item[1] or "", item[2]))],
            "feature_training_status": self.v9_hook.config.get("feature_training_status", "FEATURE_NOT_TRAINED"),
            "backend_deployment_status": self.v9_hook.config.get("backend_deployment_status", "PROVIDER_RETURNED_IDENTITY_NOT_WEIGHT_INSPECTION"),
            "complete_episode_cost_usd": self.complete_episode_cost_usd,
            "upstream_cost_accounting": "KNOWN_COSTS_PLUS_UNKNOWN_PLACEHOLDERS_NOT_BILLING",
        }
        return result


class HarborEnvironment(LocalEnvironment):
    """Keep upstream submission handling, executing only in Harbor's sandbox."""

    def __init__(self, environment, loop, record_dir, state, system_info):
        super().__init__()
        self.environment, self.loop = environment, loop
        self.record_dir, self.state, self.system_info = record_dir, state, system_info

    def execute(self, action, cwd="", *, timeout=None):
        if self.state.status == EpisodeStatus.TIMEOUT:
            raise RuntimeError("Harbor episode timed out")
        tool_timeout = min(timeout or self.config.timeout,
                           self.state.time_budget_sec - self.state.elapsed_time_sec)
        started = time.perf_counter()
        try:
            result = asyncio.run_coroutine_threadsafe(
                self.environment.exec(command=action["command"], timeout_sec=tool_timeout),
                self.loop,
            ).result()
        except RuntimeError as exc:
            if str(exc) == f"Command timed out after {tool_timeout} seconds":
                output = {"output": "", "returncode": -1, "exception_info": str(exc),
                          "extra": {"actual_exit_code": None, "actual_output": None,
                                    "exception_type": "RuntimeError"}}
                record_tool_result(self.state, self.record_dir, action, output,
                                   (time.perf_counter() - started) * 1000)
                return output
            record = {"kind": "agent_tool", "timestamp": now(), "episode_id": self.state.episode_id,
                      "step": self.state.step_index, "command": action["command"],
                      "tool_call_id": action.get("tool_call_id"), "exit_code": None, "output": None,
                      "duration_ms": (time.perf_counter() - started) * 1000,
                      "exception_info": str(exc), "submission": False, "phase": self.state.current_phase}
            append(self.record_dir / "tool_calls.jsonl", record)
            event(self.record_dir, "TOOL_ERROR", **record)
            raise
        output = {"output": (result.stdout or "") + (result.stderr or ""),
                  "returncode": result.return_code, "exception_info": ""}
        duration = (time.perf_counter() - started) * 1000
        try:
            self._check_finished(output)
        except Submitted:
            record_tool_result(self.state, self.record_dir, action, output, duration, submission=True)
            raise
        record_tool_result(self.state, self.record_dir, action, output, duration)
        return output

    def get_template_vars(self, **kwargs):
        return self.system_info | kwargs

    def serialize(self):
        return {"info": {"config": {"environment_type": "harbor", "system_info": self.system_info}}}


class ModelRouterMiniSweAgent(BaseAgent):
    capabilities = AgentCapabilities(atif=True)
    def __init__(self, logs_dir=None, model_name=None, *, policy="fixed_strong", seed=42,
                 max_steps=30, max_output_tokens=2048, cost_limit=0.0,
                 v9_config, candidate_actions=None, provider=None, **kwargs):
        super().__init__(logs_dir=Path(logs_dir or "/tmp/modelrouter-mini"), model_name=model_name, **kwargs)
        self.policy, self.seed = policy, int(seed)
        self.max_steps, self.max_output_tokens = int(max_steps), int(max_output_tokens)
        self.cost_limit = float(cost_limit)
        self.v9_config, self.candidate_actions, self.provider = v9_config, candidate_actions, provider

    @staticmethod
    def name():
        return "modelrouter-mini-swe-agent"

    @staticmethod
    def version():
        return "10.0-mini-" + version("mini-swe-agent")

    async def setup(self, environment):
        self.logs_dir.mkdir(parents=True, exist_ok=True)

    async def run(self, instruction, environment, context: AgentContext):
        config = mini_configuration(self.max_steps, self.cost_limit)
        trial_config = self.logs_dir.parent / "config.json"
        task_id = "unknown"
        if trial_config.is_file():
            task = TaskConfig.model_validate(json.loads(trial_config.read_text())["task"])
            task_id = task.get_task_id().get_name()
        state = AgentState(task_id=task_id, episode_id=str(self.context_id or self.logs_dir.parent.name),
                           policy_id=self.policy, seed=self.seed, max_steps=self.max_steps,
                           usd_budget=self.cost_limit)
        state.task_prompt = instruction
        state.agent_state = {"framework": "Mini-SWE-agent", "responsibility": "terminal_task_executor"}
        if self.v9_config.get("routing_granularity") == "subtask":
            subtask_state = rq3_task_state(task_id)
            if subtask_state is None:
                raise ValueError(f"No official subtask source for RQ3 task {task_id}")
            state.agent_state.update(subtask_state)
        state.start()
        if trial_config.is_file():
            from harbor.models.task.task import Task
            task_definition = Task(task.path).config
            state.time_budget_sec = task_definition.agent.timeout_sec
            state.task_domain = task_definition.metadata.get("category", "UNKNOWN")
            agent_budget = json.loads(trial_config.read_text()).get("agent", {}).get("override_timeout_sec")
            if agent_budget is not None:
                state.time_budget_sec = agent_budget
        record_dir = Path(os.environ.get("MODELROUTER_ITERATION", str(self.logs_dir)))
        event(record_dir, "AGENT_START", episode_id=state.episode_id, task_id=task_id,
              time_budget_sec=state.time_budget_sec, execution_scope="SINGLE_AGENT")
        if isinstance(environment, A6000DockerEnvironment):
            qemu_pid = int((ROOT / ".runtime/docker-vm/qemu.pid").read_text())
            qemu_args = Path(f"/proc/{qemu_pid}/cmdline").read_text().split("\0")
            event(record_dir, "EXECUTION_ENVIRONMENT", episode_id=state.episode_id,
                  qemu_pid=qemu_pid, machine=qemu_args[qemu_args.index("-machine") + 1],
                  vm_cpus=int(qemu_args[qemu_args.index("-smp") + 1]),
                  vm_memory_mib=int(qemu_args[qemu_args.index("-m") + 1]))
        model = PolicyModel(policy=self.policy, state=state, record_dir=record_dir, seed=self.seed,
                            provider=self.provider, v9_config=self.v9_config,
                            candidate_actions=self.candidate_actions,
                            max_output_tokens=self.max_output_tokens,
                            model_name=self.model_name or "openai/gpt-6-luna", **config["model"])
        setup_started = time.perf_counter()
        info_command = "uname -s && uname -r && uname -v && uname -m"
        result = await environment.exec(command=info_command, timeout_sec=10)
        system, release, kernel_version, machine = result.stdout.strip().splitlines()
        system_info = dict(system=system, release=release, machine=machine, version=kernel_version)
        append(record_dir / "tool_calls.jsonl", {"kind": "agent_setup", "timestamp": now(),
               "episode_id": state.episode_id, "command": info_command, "exit_code": result.return_code,
               "duration_ms": (time.perf_counter() - setup_started) * 1000, "output": result.stdout})
        env = HarborEnvironment(environment, asyncio.get_running_loop(), record_dir, state, system_info)
        agent_config = {k: v for k, v in config["agent"].items() if k != "mode"}
        agent_config.update(step_limit=self.max_steps, output_path=self.logs_dir / "mini-swe-agent.trajectory.json")
        agent = DefaultAgent(model, env, **agent_config)
        agent_result = {}
        try:
            agent_result = await asyncio.to_thread(agent.run, instruction)
        except (ProviderResponseError, OSError, http.client.HTTPException, json.JSONDecodeError) as exc:
            if not isinstance(exc, ProviderResponseError) and not model.provider_failures:
                raise
            if isinstance(exc, ProviderResponseError) and (exc.metrics.get("finish_reason") == "length" or
                    (exc.metrics.get("incomplete_details") or {}).get("reason") == "max_output_tokens"):
                event(record_dir, "AGENT_OUTPUT_LIMIT", episode_id=state.episode_id,
                      error=str(exc), max_output_tokens=self.max_output_tokens)
                raise OutputTokenExceededError(f"Provider output limit exhausted: {exc}") from exc
            attempts = getattr(exc, "account_attempts", [])
            if attempts and attempts[-1].get("retry_stop_reason") == "TASK_DEADLINE":
                state.finish(EpisodeStatus.TIMEOUT)
                event(record_dir, "AGENT_PROVIDER_DEADLINE", episode_id=state.episode_id,
                      error_type=type(exc).__name__, error=str(exc), retry_count=len(attempts) - 1)
                raise AgentTimeoutError("Provider retries could not recover within the original task deadline") from exc
            if (not isinstance(exc, ProviderResponseError) or
                    OpenAICompatibleProvider._retryable(exc, exc.metrics) or
                    str(exc) in ("MODEL_IDENTITY_MISMATCH", "NATIVE_EFFORT_MISMATCH")):
                state.finish(EpisodeStatus.PROVIDER_UNAVAILABLE)
                event(record_dir, "AGENT_PROVIDER_FAILURE", episode_id=state.episode_id,
                      error_type=type(exc).__name__, error=str(exc),
                      http_status=exc.code if isinstance(exc, urllib.error.HTTPError) else None,
                      retry_count=getattr(exc, "retry_count", 0))
            raise NonZeroAgentExitCodeError(f"Provider request stopped: {type(exc).__name__}: {exc}") from exc
        except asyncio.CancelledError:
            state.finish(EpisodeStatus.TIMEOUT)
            event(record_dir, "AGENT_CANCELLED", episode_id=state.episode_id, step=state.step_index)
            raise
        finally:
            if state.status not in (EpisodeStatus.TIMEOUT, EpisodeStatus.PROVIDER_UNAVAILABLE):
                state.finish(EpisodeStatus.SUBMITTED if agent_result.get("exit_status") == "Submitted"
                             else EpisodeStatus.FAILED)
            event(record_dir, "AGENT_END", episode_id=state.episode_id, step=state.step_index,
                  elapsed_time_sec=state.elapsed_time_sec, status=state.status.value,
                  reward_status="AWAITING_OFFICIAL_EVALUATOR")
            if self.v9_config.get("router_checkpoint") and hasattr(model.policy, "client"):
                model.policy.client.close()
            context.metadata = {**(context.metadata or {}), "harness": "minisweagent.agents.default.DefaultAgent",
                                "mini_version": version("mini-swe-agent"), "policy": self.policy,
                                "task_id": task_id,
                                "task_identity_source": "harbor_task_config" if task_id != "unknown" else "UNAVAILABLE",
                                "fallback_used": model.fallback_used,
                                "policy_implementation_status": model.policy.implementation_status,
                                "action_validation": model.action_validation,
                                "neural_router_evidence_eligible": bool(model.usage) and (
                                    model.policy.implementation_status == "REMOTE_NEURAL_ROUTER"
                                    and not model.fallback_used
                                    and all(u.get("identity_status") == "MATCHED_REQUEST"
                                            for u in model.usage)),
                                "raw_trajectory": str(self.logs_dir / "mini-swe-agent.trajectory.json")}
            context.metadata["provider_failures"] = model.provider_failures
            context.metadata["v9"] = model.serialize()["info"]["v9"]
            if model.usage:
                usage = model.episode_usage
                if all(u["usage_status"] == "REPORTED" for u in usage):
                    context.n_input_tokens = sum(u["prompt_tokens"] for u in usage)
                    context.n_output_tokens = sum(u["completion_tokens"] for u in usage)
                    if all(u["cached_tokens"] is not None for u in usage):
                        context.n_cache_tokens = sum(u["cached_tokens"] for u in usage)
                if model.complete_episode_cost_usd is not None:
                    context.cost_usd = model.complete_episode_cost_usd
                context.metadata["provider_metrics"] = model.usage
                context.metadata["cost_statuses"] = sorted({u.get("cost_status", "UNKNOWN") for u in usage})
                context.metadata["actual_billed_cost_usd"] = (
                    sum(u["actual_billed_cost_usd"] for u in usage)
                    if all(u.get("actual_billed_cost_usd") is not None for u in usage) else None)
            agent.save(agent.config.output_path)
            raw = json.loads(agent.config.output_path.read_text())
            trajectory = convert_mini_swe_agent_to_atif(raw, state.episode_id).to_json_dict()
            generated = [step for step in trajectory["steps"] if step["source"] == "agent"]
            for step, usage in zip(generated, model.usage):
                step["model_name"] = usage["selected_model_id"]
                step["reasoning_effort"] = usage.get("effective_native_effort", usage["native_effort"])
                step["metrics"] = {"prompt_tokens": usage.get("prompt_tokens"),
                                   "completion_tokens": usage.get("completion_tokens"),
                                   "cached_tokens": usage.get("cached_tokens"),
                                   "cost_usd": usage.get("cost_usd"),
                                   "extra": usage}
            tool_records = [row for row in rows(record_dir / "tool_calls.jsonl")
                            if row.get("kind") == "agent_tool" and row.get("episode_id") == state.episode_id]
            tool_by_id = {row["tool_call_id"]: row for row in tool_records if row.get("tool_call_id")}
            for step in generated:
                for observation in (step.get("observation") or {}).get("results", []):
                    record = tool_by_id.get(observation.get("source_call_id"))
                    if record:
                        observation["extra"] = (observation.get("extra") or {}) | {
                            "exit_code": record["exit_code"], "duration_ms": record["duration_ms"]}
            (self.logs_dir / "trajectory.json").write_text(json.dumps(trajectory, ensure_ascii=False, indent=2))
            context.metadata["atif_trajectory"] = str(self.logs_dir / "trajectory.json")


