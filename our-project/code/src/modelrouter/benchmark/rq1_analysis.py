#!/usr/bin/env python3
"""Aggregate RQ1 and observed research factors from official Harbor evidence."""

from __future__ import annotations

import csv
import fcntl
import json
import math
import os
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Tuple
from modelrouter.providers.usage import known_request_cost, known_request_tokens, request_decision_id


def wilson_score_interval(successes: int, total: int, confidence: float = 0.95) -> Tuple[float, float]:
    """Calculates Wilson score confidence interval for binomial proportion."""
    if total <= 0:
        return (0.0, 0.0)
    z = 1.95996  # 95% confidence
    p = successes / total
    denom = 1.0 + (z**2) / total
    center = (p + (z**2) / (2 * total)) / denom
    spread = z * math.sqrt((p * (1 - p) + (z**2) / (4 * total)) / total) / denom
    lower = max(0.0, center - spread)
    upper = min(1.0, center + spread)
    return (round(lower, 4), round(upper, 4))


def analyze_rq1(episodes: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Summarize recorded episode values without estimating missing measurements."""
    from .iterations import percentile

    grouped = defaultdict(list)
    for ep in episodes:
        grouped[ep["policy_id"]].append(ep)

    table3_rows, table10_rows, pareto_candidates = [], [], []
    for policy, rows in grouped.items():
        n = len(rows)
        successes = sum(bool(row["resolved"]) for row in rows)
        costs = [row.get("total_cost_usd") for row in rows]
        total_cost = sum(costs) if all(cost is not None for cost in costs) else None
        rate = successes / n
        latency = [row.get("router_latency_ms") for row in rows]
        latency = [value for value in latency if isinstance(value, (int, float))]
        mean_cost = total_cost / n if total_cost is not None else None
        table3_rows.append({
            "policy_id": policy, "episodes": n, "resolved": successes,
            "task_success_rate": rate, "ci_95_success": wilson_score_interval(successes, n),
            "mean_episode_usd": mean_cost,
            "cost_per_resolved": total_cost / successes if total_cost is not None and successes else None,
            "p95_time_sec": percentile([row.get("elapsed_time_sec") for row in rows], .95),
            "router_latency_ms": percentile(latency, .5),
            "router_cost_usd": (sum(row["router_cost_usd"] for row in rows) / n
                                if all(row.get("router_cost_usd") is not None for row in rows) else None),
        })
        unresolved = [row.get("total_cost_usd") for row in rows if not row["resolved"]]
        table10_rows.append({
            "policy_id": policy,
            "unresolved_episode_cost_usd": sum(unresolved) if all(v is not None for v in unresolved) else None,
            "router_cost_usd": table3_rows[-1]["router_cost_usd"],
            "mean_trace_steps": (sum(row["total_steps"] for row in rows) / n
                                 if all(row.get("total_steps") is not None for row in rows) else None),
            "total_episode_usd": mean_cost,
        })
        if mean_cost is not None:
            pareto_candidates.append({"policy_id": policy, "x_cost_usd": mean_cost,
                                      "y_success_rate": rate})

    # Identify Pareto optimal points (maximize success, minimize cost)
    # A point (c, s) is dominated if there exists another (c', s') such that c' <= c and s' >= s (with at least one strict)
    for cand in pareto_candidates:
        c = cand["x_cost_usd"]
        s = cand["y_success_rate"]
        dominated = False
        for other in pareto_candidates:
            if other == cand:
                continue
            oc = other["x_cost_usd"]
            os_ = other["y_success_rate"]
            if oc <= c and os_ >= s and (oc < c or os_ > s):
                dominated = True
                break
        cand["is_pareto_optimal"] = not dominated

    pareto_frontier = [c for c in pareto_candidates if c["is_pareto_optimal"]]
    pareto_frontier.sort(key=lambda p: p["x_cost_usd"])

    return {
        "data_origin": "RECORDED_EPISODE_VALUES",
        "publication_eligible": False,
        "total_episodes_analyzed": len(episodes),
        "table3_main_results": table3_rows,
        "table10_cost_ledger": table10_rows,
        "fig3_pareto_frontier": {
            "all_points": pareto_candidates,
            "pareto_optimal_points": pareto_frontier,
            "x_axis": "Mean Complete Episode USD",
            "y_axis": "Task Success Rate (Pass@1)",
        },
        "fig4_cost_decomposition": table10_rows,
    }


def technical_interruption(trial, events):
    """Separate unfinished Router decisions and unresolved generator transport timeouts."""
    episode_events = [e for e in events if e.get("episode_id") == trial.get("trial_id")]
    error = trial.get("error") or {}
    if error.get("exception_type") == "RuntimeError" and error.get("exception_message") == "KeyError: 'gpu_lock_path'":
        return "ROUTER_RUNTIME_VERSION_MISMATCH"
    if error.get("exception_type") == "RuntimeError" and "OutOfMemoryError: CUDA out of memory" in error.get("exception_message", ""):
        return "ROUTER_CUDA_OUT_OF_MEMORY"
    if error.get("exception_type") == "RuntimeError" and "Original task Router deadline reached while waiting for" in error.get("exception_message", ""):
        return "ROUTER_GPU_RESOURCE_TIMEOUT"
    failures = [e for e in episode_events if e.get("event") == "AGENT_PROVIDER_FAILURE"]
    if trial.get("reward") != 1 and failures:
        failure = failures[-1]
        failed_request = next((request for request in reversed(provider_requests(trial, events))
                               if request["role"] == "generator" and request.get("account_attempts")), {})
        failed_attempts = failed_request.get("account_attempts", [])
        if failed_attempts and failed_attempts[-1].get("response_status") in (
                "MODEL_IDENTITY_MISMATCH", "NATIVE_EFFORT_MISMATCH"):
            return failed_attempts[-1]["response_status"]
        request_error = next((e for e in reversed(episode_events)
                              if e.get("event") == "ERROR" and e.get("category") == "PROVIDER"
                              and e.get("role") == "generator"), {})
        attempts = request_error.get("account_attempts", [])
        last = attempts[-1] if attempts else {}
        status = last.get("http_status") if last.get("http_status") is not None else failure.get("http_status")
        if (last.get("retry_stop_reason") == "NON_RECOVERABLE" or
                status is not None and 400 <= status < 500 and status not in (408, 429)):
            return None
        return "PROVIDER_REQUEST_FAILED"
    if error.get("exception_type") != "AgentTimeoutError" and not (
            error.get("exception_type") == "JSONDecodeError"
            and "agent.config.output_path.read_text()" in error.get("exception_traceback", "")
            and any(e["event"] == "AGENT_CANCELLED" for e in episode_events)):
        return None
    if any(e["event"] == "ROUTER_START" for e in episode_events) and not any(
            e["event"] == "GENERATOR_START" for e in episode_events):
        return "ROUTER_BEFORE_GENERATION_TIMEOUT"
    returned = {e["decision_id"]: e for e in episode_events if e["event"] == "ROUTER_END"}
    ended = [datetime.fromisoformat(e["timestamp"]) for e in episode_events
             if e["event"] in ("AGENT_CANCELLED", "AGENT_END")]
    if returned and ended:
        previous_wall_s = max(e["router_latency_ms"] for e in returned.values()) / 1000
        if any(e["event"] == "ROUTER_START" and e["decision_id"] not in returned and
               (min(ended) - datetime.fromisoformat(e["timestamp"])).total_seconds() > previous_wall_s
               for e in episode_events):
            return "ROUTER_DECISION_TIMEOUT"
    for request in provider_requests(trial, events):
        attempts = request.get("account_attempts", [])
        if request["role"] == "generator" and request.get("event") == "ERROR" and attempts:
            last = attempts[-1]
            if (len(attempts) == 1 and last.get("error_type") == "TimeoutError"
                    and last.get("error") == "The read operation timed out"
                    and last.get("retry_stop_reason") == "TASK_DEADLINE"
                    and not any(e.get("event") == "PROVIDER_ATTEMPT" and
                                e.get("role") == "generator" and e.get("retry_scheduled")
                                for e in episode_events)):
                continue
            if last.get("error_type") and (last.get("retry_scheduled") or
                                          last.get("retry_stop_reason") == "TASK_DEADLINE"):
                return "PROVIDER_RETRY_DEADLINE"
    return None


def provider_requests(trial, events):
    events_by_episode = defaultdict(list)
    for event in events:
        if event.get('episode_id') is not None:
            events_by_episode[str(event['episode_id'])].append(event)
    episode = str(trial.get("trial_id") or next((e["episode_id"] for e in events if e.get("event") == "AGENT_START"), None))
    episode_events = events_by_episode[episode]
    metadata = trial.get("agent_metadata") or {}
    recorded = {}
    request_keys = defaultdict(list)
    request_info = {}
    active = {}
    latest_by_decision = {}
    event_attempts = defaultdict(list)

    def new_request(role, decision_id, order, start=None):
        pair = (role, decision_id)
        key = (role, decision_id, len(request_keys[pair]))
        request_keys[pair].append(key)
        request_info[key] = {"order": order, "start": start}
        active[pair] = key
        latest_by_decision[decision_id] = key
        return key

    def resolve_request(role, decision_id, order):
        key = active.get((role, decision_id)) if role is not None else latest_by_decision.get(decision_id)
        return key if key is not None else new_request(role or "generator", decision_id, order)

    def fill_missing(target, source):
        for field, value in source.items():
            if (target.get(field) is None or field == "account_attempts" and not target.get(field)) and value is not None:
                target[field] = value

    for order, item in enumerate(episode_events):
        kind = item.get("event")
        if kind in ("GENERATOR_START", "TEACHER_START"):
            role = "generator" if kind == "GENERATOR_START" else "teacher"
            decision_id = request_decision_id(item)
            new_request(role, decision_id, order, item)
            continue
        if kind == "PROVIDER_ATTEMPT":
            role = item.get("role")
            decision_id = request_decision_id(item)
            if decision_id is not None:
                key = resolve_request(role, decision_id, order)
                event_attempts[key].append(item)
            continue
        if kind not in ("GENERATOR_END", "TEACHER_END", "TEACHER_ERROR") and not (
                kind == "ERROR" and item.get("category") == "PROVIDER"):
            continue
        if kind == "TEACHER_ERROR" and not item.get("provider_request_attempted", True):
            continue
        role = "teacher" if kind.startswith("TEACHER") or item.get("role") == "teacher" else "generator"
        decision_id = request_decision_id(item)
        key = resolve_request(role, decision_id, order)
        recorded[key] = {**recorded.get(key, {}), **item, "role": role}

    metadata_items = []
    for source, role, items in (("metrics", "generator", metadata.get("provider_metrics", [])),
                                ("failure", "generator", metadata.get("provider_failures", []))):
        metadata_items.extend((source, role, index, item) for index, item in enumerate(items))
    v9 = metadata.get("v9") or {}
    metadata_items.extend(("teacher", "teacher", index, item)
                          for index, item in enumerate(v9.get("teacher_metrics", []))
                          if item.get("provider_request_attempted", True))

    assigned_metadata = set()
    for source, role, source_index, item in metadata_items:
        identity = request_decision_id(item)
        pair = (role, identity)
        candidates = [key for key in request_keys[pair] if key not in assigned_metadata]
        scored = []
        for key in candidates:
            row = recorded.get(key, {})
            start = request_info[key].get("start") or {}
            selected = start.get("selected_action") or {}
            score = 0
            for field in ("request_model_id", "requested_native_effort", "provider_endpoint_id"):
                value = item.get(field)
                candidate = row.get(field)
                if candidate is None and field == "request_model_id":
                    candidate = selected.get("model")
                if candidate is None and field == "requested_native_effort":
                    candidate = selected.get("native_effort")
                if value is not None and value == candidate:
                    score += 3
            event_kind = row.get("event")
            if source == "metrics" and event_kind == "GENERATOR_END":
                score += 2
            if source == "failure" and event_kind == "ERROR":
                score += 2
            if source == "teacher" and event_kind in ("TEACHER_END", "TEACHER_ERROR"):
                score += 2
            scored.append((score, -request_info[key]["order"], key))
        matched = max(scored)[2] if scored and (max(scored)[0] > 0 or len(scored) == 1) else None
        if matched is None:
            matched = new_request(role, identity, len(episode_events) + source_index)
            recorded[matched] = dict(item)
            recorded[matched].setdefault("event", "ERROR" if source == "failure" else
                                         "TEACHER_END" if source == "teacher" else "GENERATOR_END")
            recorded[matched]["role"] = role
        else:
            assigned_metadata.add(matched)
            row = recorded.setdefault(matched, {"role": role, "decision_id": identity})
            fill_missing(row, item)
            row["role"] = role
            row.setdefault("decision_id", identity)

    for key, info in sorted(request_info.items(), key=lambda pair: pair[1]["order"]):
        if key not in recorded:
            recorded[key] = {"event": "ERROR", "cost_usd": None,
                             "role": key[0], "decision_id": key[1]}

    attempt_keys = set(event_attempts)
    attempt_keys.update(key for key, row in recorded.items() if row.get("account_attempts"))
    for key in attempt_keys:
        row = recorded.setdefault(key, {"event": "ERROR", "role": key[0], "decision_id": key[1]})
        values = {}
        for sequence, attempt in enumerate(event_attempts.get(key, [])):
            index = attempt.get("attempt_index")
            values[sequence if index is None else index] = dict(attempt)
        for sequence, attempt in enumerate(row.get("account_attempts") or []):
            index = attempt.get("attempt_index")
            index = sequence if index is None else index
            if index in values:
                fill_missing(values[index], attempt)
            else:
                values[index] = dict(attempt)
        ordered = [dict(values[index]) for index in sorted(values)]
        for index, attempt in enumerate(ordered):
            attempt.setdefault("attempt_index", index)
        registry = None
        for attempt in ordered:
            if (attempt.get("protocol") != "responses" or attempt.get("error") != "INCOMPLETE_RESPONSE"
                    or attempt.get("http_status") != 200 or attempt.get("prompt_tokens") is not None):
                continue
            if key[2]:
                continue
            private = Path(trial["trial_dir"]).parents[2]
            suffix = ".teacher" if key[0] == "teacher" else ""
            index = attempt["attempt_index"]
            suffix += f".retry-{index:03d}" if index else ""
            capture = private / "provider_responses" / f"{key[1]}{suffix}.sse"
            if not capture.is_file():
                continue
            raw = capture.read_bytes().lstrip()
            if not raw.startswith(b"{"):
                continue
            try:
                body = json.loads(raw)
            except json.JSONDecodeError:
                continue
            from modelrouter.providers.protocols import Responses
            from modelrouter.providers.registry import ModelSpec
            p, c, r, cached, written = Responses.usage(body.get("usage") or {})
            if (p is None or c is None or r is not None and r > c
                    or body.get("model") != attempt["request_model_id"]):
                continue
            if registry is None:
                registry = json.loads((private / "run_config.json").read_text())["model_registry"]
            spec = ModelSpec(**registry[attempt["request_model_id"]])
            usage = body["usage"]
            attempt.update(prompt_tokens=p, completion_tokens=c, reasoning_tokens=r, cached_tokens=cached,
                           cache_write_tokens=written, cost_usd=spec.calculate_cost(p, c, r or 0, cached or 0, written or 0),
                           actual_billed_cost_usd=usage.get("cost") if (usage.get("cost_currency") or usage.get("currency")) == "USD" else None,
                           raw_response_usage_recovered=True, response_usage_evidence=str(capture),
                           recovered_returned_model_id=body["model"], recovered_response_status=body.get("status"),
                           recovered_returned_native_effort=(body.get("reasoning") or {}).get("effort"))
        row.update(account_attempts=ordered, retry_count=max(0, len(ordered) - 1),
                   max_extra_retries=100)
        for field in ("prompt_tokens", "completion_tokens", "reasoning_tokens", "cached_tokens",
                      "cache_write_tokens", "cost_usd", "actual_billed_cost_usd"):
            amounts = [a.get(field) for a in ordered]
            row[field] = sum(amounts) if all(v is not None for v in amounts) else None
        known = [a["cost_usd"] for a in ordered if a.get("cost_usd") is not None]
        row["known_model_rate_cost_usd"] = sum(known) if known else None
    return list(recorded.values())


def quality_fault(trial, events):
    reason = trial.get("reason", "")
    if reason.startswith("Official test dependency"):
        return "VERIFIER_DEPENDENCY"
    if "CTRF report absent" in reason:
        return "VERIFIER_REPORT_ABSENT"
    if trial.get("reward") == 1:
        return None
    interruption = technical_interruption(trial, events)
    if interruption:
        return interruption
    error = trial.get("error") or {}
    if error.get("exception_type") == "OutputTokenExceededError" and any(
            r.get("completion_tokens") is not None and r.get("requested_max_output_tokens") is not None
            and r["completion_tokens"] > r["requested_max_output_tokens"]
            for r in provider_requests(trial, events)):
        return "PROVIDER_OUTPUT_BUDGET_EXCEEDED"
    return None


def has_valid_official_reward(trial, events):
    return (trial.get("status") == "OFFICIAL_ARTIFACT_VERIFIED"
            and trial.get("reward") in (0, 1) and quality_fault(trial, events) is None)


def export_official_results(iteration_dir: Path) -> Dict[str, Any]:
    """Aggregate Harbor outcomes and the costs recorded by each Provider response."""
    from .iterations import collect_trials, rows, write_atomic, percentile

    raw = collect_trials(iteration_dir)
    events = rows(iteration_dir / "events.jsonl")
    usable = [r for r in raw if r["status"] == "OFFICIAL_ARTIFACT_VERIFIED"
              and r.get("agent") != "oracle" and not r.get("router_fallback_used")
              and r.get("reward") in (0, 1)
              and has_valid_official_reward(r, events)
              and r.get("policy_implementation_status") != "UNVERIFIED_EXAMPLE"
              and r.get("policy") not in ("routellm", "sr_knn", "laya_v2", "kev_4b")
              and (r.get("policy") not in ("joint_laya", "joint_kev")
                   or r.get("neural_router_evidence_eligible") is True)]
    by_policy = defaultdict(list)
    for trial in usable:
        by_policy[trial["policy"]].append(trial)
    trial_requests = {str(trial["trial_id"]): provider_requests(trial, events) for trial in raw
                      if trial.get("trial_id")}
    table3, table10 = [], []
    for policy, trials in by_policy.items():
        n = len(trials)
        successes = sum(t["reward"] == 1 for t in trials)
        requests = [request for trial in trials for request in trial_requests[str(trial["trial_id"])] ]
        costs = [request.get("cost_usd") for request in requests]
        costs_known = bool(costs) and all(c is not None for c in costs)
        ids = {str(t["trial_id"]) for t in trials}
        calls = [e for e in events if e["event"] == "GENERATOR_END" and str(e.get("episode_id")) in ids]
        routing = [e for e in events if e["event"] == "ROUTER_END" and e.get("episode_id") in ids]
        table3.append({
            "policy": policy, "episodes": n, "successes": successes,
            "success_rate": successes / n, "ci95": wilson_score_interval(successes, n),
            "provider_recorded_mean_usd": sum(costs) / n if costs_known and n else None,
            "provider_recorded_cost_per_success_usd": sum(costs) / successes if costs_known and successes else None,
            "complete_cost_usd": None,
            "episode_p95_s": percentile([t.get("duration_sec") for t in trials], .95),
            "router_p50_ms": percentile([r.get("router_latency_ms") for r in routing], .5),
            "router_p95_ms": percentile([r.get("router_latency_ms") for r in routing], .95),
            "trial_ids": sorted(ids), "verifier_paths": [t["verifier_path"] for t in trials],
        })
    attempted_by_policy = defaultdict(list)
    for trial in raw:
        if (trial.get("agent") != "oracle" and trial.get("policy")
                and trial.get("policy") not in ("routellm", "sr_knn", "laya_v2", "kev_4b")
                and trial.get("policy_implementation_status") != "UNVERIFIED_EXAMPLE"):
            attempted_by_policy[trial["policy"]].extend(trial_requests.get(str(trial.get("trial_id")), []))
    table10 = []
    for policy, requests in attempted_by_policy.items():
        costs = [request.get("cost_usd") for request in requests]
        known_costs = [known_request_cost(request) for request in requests]
        failed = [request for request in requests if request.get("event") in ("ERROR", "TEACHER_ERROR")
                  or request.get("status") not in (None, "RECORDED", "SUCCESS")]
        known_failed_costs = [known_request_cost(request) for request in failed]
        calls = [request for request in requests if request.get("event") == "GENERATOR_END"]
        sources = {(request.get("cost_model_id"), request.get("cost_source"), request.get("cost_status"))
                   for request in requests}
        sources.update((attempt.get("cost_model_id"), attempt.get("cost_source"), attempt.get("cost_status"))
                       for request in requests for attempt in request.get("account_attempts", []))
        table10.append({"policy": policy,
                        "provider_recorded_cost_usd": sum(costs) if costs and all(c is not None for c in costs) else None,
                        "known_provider_recorded_cost_usd": sum(c for c in known_costs if c is not None) if any(c is not None for c in known_costs) else None,
                        "failed_provider_cost_usd": (sum(request.get("cost_usd") for request in failed)
                                                      if all(request.get("cost_usd") is not None for request in failed) else None),
                        "known_failed_provider_cost_usd": (sum(c for c in known_failed_costs if c is not None)
                                                            if any(c is not None for c in known_failed_costs) else None),
                        "failed_provider_request_count": len(failed),
                        "unknown_provider_cost_request_count": sum(c is None for c in costs),
                        "provider_cost_sources": sorted(sources, key=str),
                        "input_tokens": sum(c["prompt_tokens"] for c in calls) if calls and all(c.get("prompt_tokens") is not None for c in calls) else None,
                        "output_tokens": sum(c["completion_tokens"] for c in calls) if calls and all(c.get("completion_tokens") is not None for c in calls) else None})
    task_sets = [{t.get("task_name") or str(t.get("task_id")) for t in v} for v in by_policy.values()]
    paired = len(task_sets) > 1 and all(s == task_sets[0] for s in task_sets)
    output = {
        "data_origin": "OFFICIAL_HARBOR_TRIALS", "status": "PARTIAL" if usable else "NOT_EVALUATED",
        "publication_eligible": False, "paired_task_sets": paired,
        "table3": table3, "table10": table10,
        "fig3": [{"policy": r["policy"], "success_rate": r["success_rate"],
                  "provider_recorded_mean_usd": r["provider_recorded_mean_usd"]} for r in table3],
        "fig4": table10,
        "pending": {
            "RQ1": "Need paired task/seed sets, attributable model identities and full infrastructure billing",
            "RQ2_Table6_Fig5": "Need repeated official trials grouped by registry-derived Model×Native Effort action sets",
            "RQ3_Table7_Fig6": "Need repeated official trials at declared single-agent decomposition settings",
            "RQ4_Table4_Table5_Table8_Table11_Fig7": "Need observed ablation and checkpoint assignments",
            "RQ5_Table9_Fig8": "Need workload labels independent of outcomes and paired observed costs",
        },
        "excluded": [{"trial_id": r.get("trial_id"), "status": r["status"],
                      "official_reward": (r.get("reward") if r.get("status") == "OFFICIAL_ARTIFACT_VERIFIED"
                                          and r.get("reward") in (0, 1) else None),
                      "raw_verifier_rewards": [a.get("rewards") for a in r.get("verifier_artifacts", [])],
                      "quality_valid": has_valid_official_reward(r, events),
                      "technical_fault": quality_fault(r, events), "policy": r.get("policy")}
                     for r in raw if r not in usable],
    }
    output.update(observed_research_groups(usable, events, trial_requests))
    from .rq3_analysis import compute_decomposition_benchmarks
    rq3 = compute_decomposition_benchmarks(raw, events)
    trials_by_id = {str(r["trial_id"]): r for r in raw if r.get("trial_id")}
    for observation in rq3["observations"]:
        trial = trials_by_id[observation["trial_id"]]
        official_reward = (trial.get("reward") if trial.get("status") == "OFFICIAL_ARTIFACT_VERIFIED"
                           and trial.get("reward") in (0, 1) else None)
        valid = has_valid_official_reward(trial, events)
        observation.update(official_reward=official_reward, reward=official_reward if valid else None,
                           quality_valid=valid, technical_fault=quality_fault(trial, events),
                           raw_verifier_rewards=[a.get("rewards") for a in trial.get("verifier_artifacts", [])])
    output["rq3_single_agent_observations"] = rq3
    grain = output["rq3_single_agent_observations"]
    grain["granularity_comparisons"] = [r for r in output["table7"] if r["paired_task_seed_sets"]]
    grain["granularity_comparison_status"] = "RECORDED_OFFICIAL_RESULTS" if grain["granularity_comparisons"] else "NOT_EVALUATED"
    destination = iteration_dir / "analysis"
    write_atomic(destination / "official_results.json", output)
    for number in range(3, 12):
        name = f"table{number}"
        records = output.get(name, [])
        write_atomic(destination / f"{name}.json", records)
        with (destination / f"{name}.csv").open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(records[0]) if records else ["status"])
            writer.writeheader()
            writer.writerows(records)
    for number in range(3, 9):
        write_atomic(destination / f"fig{number}.json", output.get(f"fig{number}", []))
    return output


def observed_research_groups(trials, events, request_rows):
    """Group only declared experimental factors and observed official outcomes."""
    from .iterations import percentile

    def label(trial, field):
        decisions = [e for e in events if e.get("event") in ("ROUTER_END", "ROUTER_REUSE")
                     and str(e.get("episode_id")) == str(trial.get("trial_id"))]
        if field in ("granularity", "checkpoint_id", "information_ablation", "capability_snapshot_id", "teacher_enabled"):
            values = set()
            for row in decisions:
                pre = row.get("pre_decision_state") or {}
                values.add({"granularity": row.get("routing_granularity"),
                            "checkpoint_id": row.get("checkpoint_id"),
                            "information_ablation": tuple(pre.get("disabled_information_groups", [])),
                            "capability_snapshot_id": pre.get("capability_snapshot_id"),
                            "teacher_enabled": pre.get("teacher_status") != "DISABLED"}[field])
            return next(iter(values)) if len(values) == 1 else None
        if field == "model_effort_action_set":
            episode = str(trial.get("trial_id"))
            action_sets = {
                tuple(sorted((action.get("model") or action.get("model_id"),
                              action.get("native_effort")) for action in event.get("legal_actions", [])))
                for event in events if event.get("event") == "ROUTER_END"
                and str(event.get("episode_id")) == episode and event.get("legal_actions")
            }
            return next(iter(action_sets)) if len(action_sets) == 1 else None
        value = trial.get(field)
        if value is None:
            value = (trial.get("agent_metadata") or {}).get(field)
        return value

    def task_seed(trial):
        return (trial.get("task_name") or str(trial.get("task_id")), trial.get("seed"),
                trial.get("task_git_sha"), trial.get("task_digest"))

    def full_cost(trial):
        metadata = trial.get("agent_metadata") or {}
        parts = [trial.get("actual_billed_cost_usd"), metadata.get("sandbox_cost_usd"),
                 metadata.get("router_compute_cost_usd")]
        return sum(parts) if all(p is not None for p in parts) else None

    def summarize(group, labels):
        ids = {str(t["trial_id"]) for t in group}
        routed = [e for e in events if e["event"] == "ROUTER_END" and e.get("episode_id") in ids]
        calls = [e for e in events if e["event"] == "GENERATOR_END" and e.get("episode_id") in ids]
        success = sum(t["reward"] == 1 for t in group)
        requests = [r for t in group for r in request_rows[str(t["trial_id"])]]
        generator = [r.get("cost_usd") for r in requests if r["role"] == "generator"]
        teacher = [r.get("cost_usd") for r in requests if r["role"] == "teacher"]
        complete = [full_cost(t) for t in group]
        return {**labels, "episodes": len(group), "successes": success,
                "success_rate": success / len(group), "ci95": wilson_score_interval(success, len(group)),
                "generator_mean_usd": sum(generator) / len(group) if generator and all(c is not None for c in generator) else None,
                "teacher_mean_usd": sum(teacher) / len(group) if all(c is not None for c in teacher) else None,
                "actual_complete_mean_usd": sum(complete) / len(group) if all(c is not None for c in complete) else None,
                "actual_cost_per_success_usd": sum(complete) / success if success and all(c is not None for c in complete) else None,
                "episode_p95_s": percentile([t.get("duration_sec") for t in group], .95),
                "router_inference_p50_ms": percentile([r.get("inference_latency_ms") for r in routed], .5),
                "router_inference_p95_ms": percentile([r.get("inference_latency_ms") for r in routed], .95),
                "ttft_p50_ms": percentile([c.get("ttft_ms") for c in calls], .5),
                "output_tokens_per_s": percentile([c.get("output_tokens_per_s") for c in calls], .5),
                "execution_model": "singleAgent",
                "trial_ids": sorted(ids), "verifier_paths": [t["verifier_path"] for t in group],
                "data_origin": "OFFICIAL_HARBOR_TRIALS", "publication_eligible": False}

    result = {}
    factors = {"table6": ("model_effort_action_set",), "table7": ("granularity",),
               "table4": ("information_ablation",), "table5": ("action_ablation",),
               "table8": ("supervision_ablation",), "table11": ("checkpoint_id",),
               "teacher": ("teacher_enabled",)}
    controls = ("checkpoint_id", "capability_snapshot_id", "information_ablation", "teacher_enabled", "model_effort_action_set", "granularity")
    group_status = {}
    for table, fields in factors.items():
        grouped = defaultdict(list)
        for trial in trials:
            values = tuple(label(trial, f) for f in fields)
            if any(value is None for value in values):
                continue
            cohort = ((trial.get("agent_metadata") or {}).get("policy", trial["policy"]),
                      tuple((f, label(trial, f)) for f in controls if f not in fields))
            grouped[(cohort, *values)].append(trial)
        records = []
        for key, group in sorted(grouped.items(), key=lambda kv: str(kv[0])):
            same_policy = [v for k, v in grouped.items() if k[0] == key[0]]
            sets = [{task_seed(t) for t in v} for v in same_policy]
            paired = len(sets) > 1 and all(s == sets[0] for s in sets)
            records.append(summarize(group, {"policy": key[0][0], **dict(key[0][1]), **dict(zip(fields, key[1:])),
                                            "paired_task_seed_sets": paired}))
        result[table] = records
        group_status[table] = {"status": "PARTIAL" if records else "NOT_EVALUATED",
                               "required_observed_fields": list(fields)}

    workloads = defaultdict(list)
    for trial in trials:
        workload = label(trial, "workload")
        if workload is not None and label(trial, "workload_label_source") == "PRE_TASK_MANIFEST":
            workloads[workload].append(trial)
    comparisons = []
    for workload, group in workloads.items():
        fixed_groups = defaultdict(list)
        for trial in group:
            if trial["policy"] == "fixed_strong":
                fixed_groups[task_seed(trial)].append(trial)
        fixed = {key: records[0] for key, records in fixed_groups.items() if len(records) == 1}
        for policy in sorted({t["policy"] for t in group} - {"fixed_strong"}):
            routed_groups = defaultdict(list)
            for trial in group:
                if trial["policy"] == policy:
                    routed_groups[task_seed(trial)].append(trial)
            routed = {key: records[0] for key, records in routed_groups.items() if len(records) == 1}
            pairs = [(fixed[key], routed[key]) for key in sorted(fixed.keys() & routed.keys(), key=str)]
            if not pairs:
                continue
            delta = [b["reward"] - a["reward"] for a, b in pairs]
            costs = [full_cost(a) - full_cost(b) if full_cost(a) is not None and full_cost(b) is not None else None for a, b in pairs]
            comparisons.append({"workload": workload, "policy": policy, "paired_episodes": len(pairs),
                "delta_success_rate": sum(delta) / len(delta),
                "actual_mean_cost_saving_usd": sum(costs) / len(costs) if all(c is not None for c in costs) else None,
                "gain_boundary": None, "boundary_status": "NOT_ESTIMATED",
                "trial_pairs": [[a["trial_id"], b["trial_id"]] for a, b in pairs],
                "publication_eligible": False})
    result.update(table9=comparisons, fig5=result["table6"], fig6=result["table7"],
                  fig7={"information": result["table4"], "teacher": result["teacher"], "actions": result["table5"],
                        "supervision": result["table8"], "checkpoints": result["table11"]},
                  fig8=comparisons, observed_factor_status=group_status)
    return result


def export_batch_results(root, config, output_root=None, *, units=None):
    output_root = root if output_root is None else output_root
    output_root.mkdir(parents=True, exist_ok=True)
    lock_fd = os.open(output_root, os.O_RDONLY)
    try:
        fcntl.flock(lock_fd, fcntl.LOCK_EX)
        return _export_batch_results(root, config, output_root, units)
    finally:
        os.close(lock_fd)


def _export_batch_results(root, config, output_root, units):
    """Collect the same Provider and official facts, including unscored paid attempts."""
    from .iterations import ROOT, rows, write_atomic, percentile
    if output_root != root:
        from shutil import copyfile
        output_root.mkdir(parents=True, exist_ok=True)
        for name in ("config.json", "manifest.json", "jobs.jsonl", "metrics/resource_observations.json"):
            destination = output_root / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            copyfile(root / name, destination)
    tasks = {t["task_id"]: t for t in config["tasks"]}
    strategies = {s["id"]: s for s in config["strategies"]}
    if units is None:
        units = json.loads((root / "manifest.json").read_text())["units"]
    task_ids = {u["task_id"] for u in units}
    strategy_ids = {u["strategy_id"] for u in units}
    tasks = {key: value for key, value in tasks.items() if key in task_ids}
    strategies = {key: value for key, value in strategies.items() if key in strategy_ids}
    job_states = {r["unit_id"]: r for r in rows(root / "jobs.jsonl")}
    episodes, command_starts, command_ends = [], [], []
    rq3_trials, rq3_events = [], []
    for unit in units:
        relative = Path(unit["task_id"]) / unit["strategy_id"] / str(unit["seed"])
        public = output_root / "trials" / relative
        source_public = root / "trials" / relative
        private = root / ".private/episodes" / relative
        if (source_public / "summary.json").exists() and not private.exists():
            episodes.append(json.loads((source_public / "summary.json").read_text()))
            continue
        strategy, task = strategies[unit["strategy_id"]], tasks[unit["task_id"]]
        row = {**unit, "run_id": config["run_id"], "benchmark_name": "Terminal-Bench",
               "benchmark_version": "2.0", "benchmark_commit": config["dataset_commit"],
               "source_revision": config["source_revision"], "original_subset": task["original_subset"],
               "historically_exposed": task["historically_exposed"],
               "used_for_current_training": task["used_for_current_training"],
               "used_for_model_selection": task["used_for_model_selection"],
               "independent_of_training_and_selection": not task["used_for_current_training"] and not task["used_for_model_selection"],
               "checkpoint_path": strategy.get("checkpoint", {}).get("path"),
               "router_device": strategy.get("checkpoint", {}).get("device"),
               "teacher_enabled": strategy.get("teacher_enabled", False),
               "aa_snapshot_id": config["capability_snapshot"]["snapshot_id"],
               "harbor_version": config["harbor_version"], "mini_swe_version": config["mini_swe_version"],
               "task_resources": task["environment"], "reward": None, "error_type": None,
               "execution_status": job_states.get(unit["unit_id"], unit)["status"],
               "effort_comparison_eligible": not job_states.get(unit["unit_id"], {}).get("unsupported_effort", False),
               "episode_wall_s": None, "generator_known_reference_usd": None,
               "execution_environment": None,
               "harbor_trial_count": 0, "attempts_wall_s": None, "harness_command_wall_s": None,
               "teacher_known_reference_usd": None, "reference_cost_usd": None,
               "latest_trial_id": None, "latest_trial_duration_sec": None,
               "selected_trial_known_reference_usd": None, "selected_trial_reference_usd": None,
               "selected_trial_unknown_cost_requests": None,
               "latest_trial_reference_usd": None, "verifier_dependency_failure": False,
               "supplier_billed_usd": None, "router_compute_cost_usd": None,
               "environment_cost_usd": None, "complete_cost_usd": None,
               "physical_kv_sharing": "UNKNOWN", "evidence_path": str(private)}
        state_path = private / "resume_state.json"
        if not state_path.exists():
            episodes.append(row)
            continue
        state = json.loads(state_path.read_text())
        row["status"] = state["status"]
        if row["status"] in ("EVALUATED", "PARTIAL", "BLOCKED"):
            row["execution_status"] = "FINISHED"
        trials = [t for t in rows(private / "official_trials.jsonl") if t.get("finished_at")]
        if state["status"] not in ("EVALUATED", "PARTIAL", "BLOCKED") and not trials:
            episodes.append(row)
            continue
        ordered_trials = sorted(trials, key=lambda t: t["finished_at"])
        events = rows(private / "events.jsonl")
        rq3_events.extend(events)
        latest_trial = ordered_trials[-1] if ordered_trials else {}
        trial_faults = {t["trial_id"]: quality_fault(t, events) for t in ordered_trials}
        valid_trials = [t for t in ordered_trials if t.get("status") == "OFFICIAL_ARTIFACT_VERIFIED"
                        and t.get("reward") in (0, 1) and trial_faults[t["trial_id"]] is None]
        trial = valid_trials[-1] if valid_trials else latest_trial
        trial_index = ordered_trials.index(trial) if ordered_trials else 0
        error = trial.get("error") or {}
        command_starts.extend(datetime.fromisoformat(e["timestamp"]) for e in events if e["event"] == "COMMAND_START")
        command_ends.extend(datetime.fromisoformat(e["timestamp"]) for e in events if e["event"] == "COMMAND_END")
        command_wall_s = sum(e["duration_ms"] for e in events if e["event"] == "COMMAND_END") / 1000
        requests = [request for attempt in trials for request in provider_requests(attempt, events)]
        generator = [r for r in requests if r["role"] == "generator"]
        teacher = [r for r in requests if r["role"] == "teacher"]
        trial_ids = {t["trial_id"] for t in trials}
        routing = [e for e in events if e["event"] == "ROUTER_END" and e.get("episode_id") in trial_ids]
        returned = {e["decision_id"] for e in routing}
        unanswered = [e for e in events if e["event"] == "ROUTER_START"
                      and e.get("episode_id") in trial_ids and e["decision_id"] not in returned]
        agent_ends = {e["episode_id"]: datetime.fromisoformat(e["timestamp"]) for e in events
                      if e["event"] == "AGENT_END" and e.get("episode_id") in trial_ids}
        unanswered_wall = [(agent_ends[e["episode_id"]] - datetime.fromisoformat(e["timestamp"])).total_seconds()
                           if e["episode_id"] in agent_ends else None for e in unanswered]
        contexts = [e for e in events if e["event"] == "V9_CONTEXT_END"]
        def known_cost(group):
            values = [known_request_cost(r) for r in group]
            return sum(v for v in values if v is not None) if any(v is not None for v in values) else None
        def reported(group, field):
            values = [r.get(field) for r in group]
            return sum(values) if all(v is not None for v in values) else None
        trial_history = []
        for attempt in ordered_trials:
            attempt_requests = provider_requests(attempt, events)
            attempt_generator = [r for r in attempt_requests if r["role"] == "generator"]
            attempt_teacher = [r for r in attempt_requests if r["role"] == "teacher"]
            attempt_reward = (attempt.get("reward") if attempt.get("status") == "OFFICIAL_ARTIFACT_VERIFIED"
                              and attempt.get("reward") in (0, 1) else None)
            trial_history.append({**{k: attempt.get(k) for k in (
                "trial_id", "job_name", "trial_dir", "status", "reward", "started_at",
                "finished_at", "duration_sec", "phase_wall_s")},
                "error_type": (attempt.get("error") or {}).get("exception_type"),
                "official_reward": attempt_reward,
                "quality_valid": attempt_reward is not None and trial_faults[attempt["trial_id"]] is None,
                "technical_fault": trial_faults[attempt["trial_id"]],
                "raw_verifier_rewards": [a.get("rewards") for a in attempt.get("verifier_artifacts", [])],
                "generator_known_reference_usd": known_cost(attempt_generator),
                "teacher_known_reference_usd": known_cost(attempt_teacher),
                "known_reference_usd": known_cost(attempt_requests),
                "reference_cost_usd": reported(attempt_requests, "cost_usd") if attempt_requests else None,
                "unknown_cost_requests": sum(r.get("cost_usd") is None for r in attempt_requests)})
        returned_wall = reported(routing, "router_latency_ms")
        router_cpu, router_wait, router_transfer = (
            reported(routing, field) if not unanswered else None
            for field in ("router_cpu_time_sec", "router_gpu_wait_ms", "router_device_transfer_ms"))
        result_requests = provider_requests(trial, events) if trial else []
        latest_requests = provider_requests(latest_trial, events) if latest_trial else []
        output_overruns = [r for r in requests if r.get("completion_tokens") is not None
                           and r.get("requested_max_output_tokens") is not None
                           and r["completion_tokens"] > r["requested_max_output_tokens"]]
        latest_output_overruns = [r for r in latest_requests if r.get("completion_tokens") is not None
                                  and r.get("requested_max_output_tokens") is not None
                                  and r["completion_tokens"] > r["requested_max_output_tokens"]]
        interrupted = trial_faults.get(trial.get("trial_id"))
        official_reward = (trial.get("reward") if trial.get("status") == "OFFICIAL_ARTIFACT_VERIFIED"
                           and trial.get("reward") in (0, 1) else None)
        valid_official_reward = official_reward is not None and interrupted is None
        row["verifier_dependency_failure"] = interrupted == "VERIFIER_DEPENDENCY"
        row.update(trial_id=trial.get("trial_id"), latest_trial_id=latest_trial.get("trial_id"),
                   reward=official_reward if valid_official_reward else None,
                   execution_environment=next((e for e in events if e["event"] == "EXECUTION_ENVIRONMENT"
                       and e.get("episode_id") == trial.get("trial_id")), None),
                   official_reward=official_reward,
                   technical_fault=interrupted,
                   raw_verifier_rewards=[a.get("rewards") for a in trial.get("verifier_artifacts", [])],
                   provider_output_budget_exceeded_requests=len(output_overruns),
                   latest_output_budget_exceeded_requests=len(latest_output_overruns),
                   effort_comparison_eligible=row["effort_comparison_eligible"] and (not strategy.get("model") or not any(r.get("native_effort_status") == "PROVIDER_REPORTED_MISMATCH" for r in generator)),
                   harbor_trial_count=len(trials),
                   attempts_wall_s=sum(t["duration_sec"] for t in trials),
                   harness_command_wall_s=command_wall_s,
                   outside_harbor_wall_s=command_wall_s - sum(t["duration_sec"] for t in trials),
                   previous_attempts=trial_history[:trial_index],
                   subsequent_attempts=trial_history[trial_index + 1:],
                   official_status=trial.get("status"), error_type=error.get("exception_type"),
                   failed_provider_http_status=next((r.get("http_status") for r in result_requests if r.get("event") in ("ERROR", "TEACHER_ERROR") and r.get("http_status")), None),
                   verifier_path=trial.get("verifier_path"), episode_wall_s=trial.get("duration_sec"),
                   latest_trial_duration_sec=latest_trial.get("duration_sec"),
                   selected_trial_known_reference_usd=known_cost(result_requests),
                   selected_trial_reference_usd=reported(result_requests, "cost_usd") if result_requests else None,
                   selected_trial_unknown_cost_requests=sum(r.get("cost_usd") is None for r in result_requests) if trial else None,
                   phase_wall_s=trial.get("phase_wall_s"),
                   generator_requests=len(generator), teacher_requests=len(teacher),
                   provider_attempt_count=sum(len(r.get("account_attempts", [])) or 1 for r in requests),
                   provider_retry_count=sum(r.get("retry_count", max(0, len(r.get("account_attempts", [])) - 1)) for r in requests),
                   provider_retry_stop_reasons=dict(Counter(a["retry_stop_reason"] for r in requests
                       for a in r.get("account_attempts", []) if a.get("retry_stop_reason"))),
                   provider_attempts=[{**{k: a.get(k) for k in ("attempt_index", "request_model_id",
                       "requested_native_effort", "http_status", "error_type", "response_status", "finish_reason",
                       "latency_ms", "retry_wait_sec", "retry_stop_reason", "prompt_tokens", "completion_tokens",
                       "cached_tokens", "cost_usd", "actual_billed_cost_usd")},
                       **{k: a[k] for k in ("raw_response_usage_recovered", "response_usage_evidence",
                           "recovered_returned_model_id", "recovered_response_status", "recovered_returned_native_effort")
                          if a.get("raw_response_usage_recovered")}, "role": r["role"],
                       "decision_id": request_decision_id(r)} for r in requests for a in r.get("account_attempts", [])],
                   technical_recovery_count=sum(u.get("provider_retry_limit") == 100 for u in state["units"]),
                   started_tool_calls=sum(e["event"] == "TOOL_START" for e in events),
                   completed_tool_calls=sum(e["event"] == "TOOL_END" for e in events),
                   generator_known_reference_usd=known_cost(generator), teacher_known_reference_usd=known_cost(teacher),
                   reference_cost_usd=reported(requests, "cost_usd"),
                   latest_trial_reference_usd=reported(latest_requests, "cost_usd") if latest_requests else None,
                   latest_trial_known_reference_usd=known_cost(latest_requests),
                   latest_trial_unknown_cost_requests=sum(r.get("cost_usd") is None for r in latest_requests) if trial else None,
                   latest_trial_prompt_tokens=reported(latest_requests, "prompt_tokens") if latest_requests else None,
                   latest_trial_completion_tokens=reported(latest_requests, "completion_tokens") if latest_requests else None,
                   latest_trial_known_tokens=sum(known_request_tokens(r, "prompt_tokens") +
                       known_request_tokens(r, "completion_tokens") for r in latest_requests) if latest_requests else None,
                   latest_trial_usage_unknown_requests=sum(r.get("prompt_tokens") is None or
                       r.get("completion_tokens") is None for r in latest_requests) if trial else None,
                   supplier_billed_usd=reported(requests, "actual_billed_cost_usd"),
                   unknown_provider_cost_requests=sum(r.get("cost_usd") is None for r in requests),
                   prompt_tokens=reported(requests, "prompt_tokens"), completion_tokens=reported(requests, "completion_tokens"),
                   known_prompt_tokens=sum(known_request_tokens(r, "prompt_tokens") for r in requests),
                   known_completion_tokens=sum(known_request_tokens(r, "completion_tokens") for r in requests),
                   usage_unknown_requests=sum(r.get("prompt_tokens") is None or r.get("completion_tokens") is None for r in requests),
                   generator_known_tokens=sum(known_request_tokens(r, "prompt_tokens") + known_request_tokens(r, "completion_tokens") for r in generator),
                   teacher_known_tokens=sum(known_request_tokens(r, "prompt_tokens") + known_request_tokens(r, "completion_tokens") for r in teacher),
                   reasoning_tokens=reported(requests, "reasoning_tokens"),
                   reported_cache_read_tokens=reported(requests, "cached_tokens"),
                   known_cache_read_tokens=sum(known_request_tokens(r, "cached_tokens") for r in requests),
                   cache_read_unknown_records=sum(r.get("cached_tokens") is None for r in requests),
                   reported_cache_write_tokens=reported(requests, "cache_write_tokens"),
                   cache_write_unknown_records=sum(r.get("cache_write_tokens") is None for r in requests),
                   router_wall_s=returned_wall / 1000 + sum(unanswered_wall)
                       if returned_wall is not None and all(v is not None for v in unanswered_wall) else None,
                   initial_gpu_queue_wait_s=sum(e["duration_ms"] for e in events if e["event"] == "GPU_QUEUE_WAIT") / 1000,
                   router_known_input_tokens=sum(e["router_input_usage"]["input_tokens"] for e in routing if e.get("router_input_usage")),
                   router_known_output_tokens=sum(e["router_input_usage"]["output_tokens"] for e in routing if e.get("router_input_usage")),
                   router_usage_unknown_decisions=sum(not e.get("router_input_usage") for e in routing) + len(unanswered)
                       if strategy.get("checkpoint") else 0,
                   router_cpu_time_sec=router_cpu,
                   router_gpu_wait_s=router_wait / 1000 if router_wait is not None else None,
                   router_transfer_s=router_transfer / 1000 if router_transfer is not None else None,
                   teacher_wall_s=sum(r.get("teacher_wall_ms", 0) for r in teacher) / 1000,
                   generator_wall_s=sum(r.get("agent_request_wall_ms", r.get("duration_ms", 0)) for r in generator) / 1000,
                   selected_actions=[e["selected_action"] for e in routing],
                   request_return_identities=[{k: r.get(k) for k in ("role", "request_model_id", "returned_model_id", "requested_native_effort", "returned_native_effort", "native_effort_status", "sent_effort_parameter", "protocol", "stream", "requested_max_output_tokens", "reported_max_output_tokens", "finish_reason", "http_status", "physical_backend_identity_status", "provider_endpoint_id", "identity_status", "cost_source", "cost_status", "cache_cost_policy", "reasoning_cost_policy")} for r in requests],
                   logical_model_changes=sum(bool(e.get("logical_model_changed")) for e in contexts),
                   endpoint_changes=sum(e.get("previous_provider_endpoint_id") is not None and e.get("previous_provider_endpoint_id") != e.get("provider_endpoint_id") for e in contexts),
                   prefix_continuity_counts={label: sum(e.get("input_prefix_continuity") == label for e in contexts) for label in ("FIRST_REQUEST", "EXACT_PREVIOUS_MESSAGES", "PREFIX_CHANGED")},
                   router_truncated_decisions=sum(bool((e.get("router_input_usage") or {}).get("truncated")) for e in routing),
                   teacher_consumed_decisions=sum(e.get("assessment_consumed_by_router") is True for e in events if e["event"] == "TEACHER_ROUTER_INPUT"))
        public.mkdir(parents=True, exist_ok=True)
        write_atomic(public / "official_result.json", {**{k: trial.get(k) for k in ("trial_id", "task_name", "task_git_sha", "status", "reward", "duration_sec", "started_at", "finished_at", "verifier_path")}, "error_type": row["error_type"], "failed_provider_http_status": row["failed_provider_http_status"]})
        write_atomic(public / "summary.json", row)
        fields = {"timestamp", "monotonic_ns", "event", "episode_id", "decision_id", "command_id", "duration_ms", "selected_action", "request_model_id", "returned_model_id", "requested_native_effort", "returned_native_effort", "native_effort_status", "sent_effort_parameter", "protocol", "stream", "requested_max_output_tokens", "reported_max_output_tokens", "finish_reason", "physical_backend_identity_status", "provider_endpoint_id", "cost_usd", "cost_source", "cost_status", "cache_cost_policy", "reasoning_cost_policy", "actual_billed_cost_usd", "prompt_tokens", "completion_tokens", "reasoning_tokens", "cached_tokens", "cache_write_tokens", "router_latency_ms", "inference_latency_ms", "router_input_usage", "router_cpu_time_sec", "teacher_wall_ms", "capability_snapshot_id", "assessment_consumed_by_router", "http_status", "category"}
        fields.update({"router_gpu_wait_ms", "router_device_transfer_ms", "router_device", "router_weights_path",
                       "subtask_id", "subtask_tracking_status", "subtask_source", "subtask_evidence_step"})
        fields.update({"qemu_pid", "machine", "vm_cpus", "vm_memory_mib"})
        with (public / "events.jsonl").open("w") as stream:
            for event in events:
                stream.write(json.dumps({k: v for k, v in event.items() if k in fields}, ensure_ascii=False) + "\n")
        episodes.append(row)
        rq3_trials.append({"trial_id": trial.get("trial_id"), "task_name": task["task_id"],
                           "task_id": task["task_id"], "policy": strategy["id"],
                           "strategy_id": strategy["id"], "seed": unit["seed"],
                           "status": trial.get("status"), "reward": row["reward"],
                           "official_reward": row["official_reward"],
                           "quality_valid": row["reward"] in (0, 1),
                           "technical_fault": row["technical_fault"],
                           "agent": "modelrouter"})
    from .rq3_analysis import compute_decomposition_benchmarks
    write_atomic(output_root / "analysis/rq3_single_agent_observations.json",
                 compute_decomposition_benchmarks(rq3_trials, rq3_events))
    if config.get("training_selection", {}).get("materials"):
        material_path = ROOT / config["training_selection"]["materials"]
        write_atomic(output_root / "analysis/supervision_training.json", {
            "materials": json.loads(material_path.read_text()),
            "runs": [dict(json.loads(path.read_text()), source=str(path.relative_to(ROOT)))
                     for path in sorted((material_path.parent / "training").glob("*.json"))] + [
                dict(json.loads((ROOT / path).read_text()), source=str(path), family=family,
                     groups=["S1", "S2", "S3"], reused_full_group=True)
                for family, run_id in config["training_selection"]["full_group_reused_from"].items()
                for path in [Path("our-project/results/iterations") / run_id / f"{family}_training.json"]
            ],
        })
    metrics = output_root / "metrics"
    metrics.mkdir(exist_ok=True)
    def write_csv(name, records):
        fields = list(dict.fromkeys(k for row in records for k in row))
        with (metrics / name).open("w", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields)
            writer.writeheader()
            writer.writerows({k: json.dumps(v, ensure_ascii=False) if isinstance(v, (list, dict)) else v for k, v in row.items()} for row in records)
    grouped = []
    def measured_sum(group, field):
        values = [r[field] for r in group if r.get(field) is not None]
        return sum(values) if values else None
    for strategy in strategies:
        all_rows = [r for r in episodes if r["strategy_id"] == strategy]
        for subset, group in (("all", all_rows), ("independent_of_training_and_selection", [r for r in all_rows if r["independent_of_training_and_selection"]]), ("historically_exposed", [r for r in all_rows if r["historically_exposed"]]), ("not_historically_exposed", [r for r in all_rows if not r["historically_exposed"]])):
            n = len(group)
            eligible = [r for r in group if r["effort_comparison_eligible"] and not r.get("verifier_dependency_failure")]
            one, zero = sum(r["reward"] == 1 for r in eligible), sum(r["reward"] == 0 for r in eligible)
            finished = [r for r in group if r["status"] in ("EVALUATED", "PARTIAL", "BLOCKED")]
            running = sum(r["status"] == "RUNNING" for r in group)
            unavailable = sum(r["execution_status"] == "UNAVAILABLE_PROVIDER_EFFORT" for r in group)
            costs = {}
            for field in ("supplier_billed_usd", "router_compute_cost_usd",
                          "environment_cost_usd", "complete_cost_usd"):
                costs["known_" + field] = measured_sum(group, field)
                costs[field] = (costs["known_" + field]
                                if all(r.get(field) is not None for r in group) else None)
            grouped.append({"strategy_id": strategy, "subset": subset, "tasks": n,
                            "attempted": len(finished), "reward_1": one, "reward_0": zero,
                            "harbor_trial_count": sum(r["harbor_trial_count"] for r in group),
                            "no_official_reward": sum(r["reward"] is None and not r.get("verifier_dependency_failure") for r in finished),
                            "verifier_dependency_failed_positions": sum(r.get("verifier_dependency_failure", False) for r in finished),
                            "running": running, "not_started": n - len(finished) - running - unavailable,
                            "unavailable": unavailable, "effort_mismatch_completed": sum(not r["effort_comparison_eligible"] for r in finished),
                            "not_finished": n - len(finished), "scored_pass_rate": one / (one + zero) if one + zero else None,
                            "benchmark_success_lower": one / n if n else None,
                            "benchmark_success_upper": (n - zero) / n if n else None,
                            "generator_known_reference_usd": measured_sum(group, "generator_known_reference_usd"),
                            "teacher_known_reference_usd": measured_sum(group, "teacher_known_reference_usd"),
                            **{field: measured_sum(group, field) for field in ("generator_requests", "teacher_requests", "provider_attempt_count", "provider_retry_count", "technical_recovery_count", "prompt_tokens", "completion_tokens", "known_prompt_tokens", "known_completion_tokens", "usage_unknown_requests", "generator_known_tokens", "teacher_known_tokens", "reasoning_tokens", "known_cache_read_tokens", "cache_read_unknown_records", "unknown_provider_cost_requests", "router_wall_s", "router_known_input_tokens", "router_known_output_tokens", "router_usage_unknown_decisions", "router_cpu_time_sec", "router_gpu_wait_s", "teacher_wall_s", "logical_model_changes", "endpoint_changes")},
                            **costs,
                            "selected_action_counts": dict(Counter(action["action_id"] for row in group for action in row.get("selected_actions", []))),
                            "episode_total_wall_s": measured_sum(group, "attempts_wall_s"),
                            "harness_total_wall_s": measured_sum(group, "harness_command_wall_s"),
                            "outside_harbor_total_wall_s": measured_sum(group, "outside_harbor_wall_s"),
                            "episode_p50_s": percentile([r["episode_wall_s"] for r in group], .5),
                            "episode_p95_s": percentile([r["episode_wall_s"] for r in group], .95)})
    comparisons = []
    suffixes = [""] + sorted({f"_model_only_{s['effort']}" for s in strategies.values()
                              if s.get("v9_config", {}).get("selection_scope") == "MODEL_ONLY_FIXED_NATIVE_EFFORT"})
    pairs = [(f"{family}_{version}_off{suffix}", f"{family}_{version}_on{suffix}", "teacher") for suffix in suffixes for family in ("laya", "kev") for version in ("original", "trained")]
    pairs += [(f"{family}_original_{teacher}{suffix}", f"{family}_trained_{teacher}{suffix}", "training") for suffix in suffixes for family in ("laya", "kev") for teacher in ("off", "on")]
    pairs += [(pair["left"], pair["right"], pair["factor"]) for pair in config.get("paired_comparisons", [])]
    fixed = [s for s in strategies.values() if s["stage"] == "fixed"]
    pairs += [(x["id"], y["id"], "native_effort" if x.get("model") == y.get("model") else "fixed_strategy")
              for i, x in enumerate(fixed) for y in fixed[i + 1:]]
    model_only = [s for s in strategies.values()
                  if s.get("v9_config", {}).get("selection_scope") == "MODEL_ONLY_FIXED_NATIVE_EFFORT"]
    for base in sorted({s["id"].rsplit("_model_only_", 1)[0] for s in model_only}):
        same = sorted((s for s in model_only if s["id"].startswith(base + "_model_only_")), key=lambda s: s["id"])
        pairs += [(x["id"], y["id"], "native_effort") for i, x in enumerate(same) for y in same[i + 1:]]
    comparison_episodes = list(episodes)
    comparison_strategies = dict(strategies)
    for batch in config.get("comparison_batches", []):
        comparison_episodes.extend(json.loads(path.read_text()) for path in
                                   (ROOT / batch / "trials").glob("*/*/*/summary.json"))
        comparison_strategies.update({s["id"]: s for s in json.loads((ROOT / batch / "config.json").read_text())["strategies"]})
    pairs += [(fixed["id"], router["id"], "fixed_vs_router")
              for fixed in comparison_strategies.values() if fixed.get("model")
              for router in comparison_strategies.values() if router["stage"] == "router"
              and (router["id"] in strategies or router.get("v9_config", {}).get("selection_scope") == "MODEL_ONLY_FIXED_NATIVE_EFFORT")]
    for left, right, factor in pairs:
        a = {(r["task_id"], r["seed"]): r for r in comparison_episodes if r["strategy_id"] == left}
        b = {(r["task_id"], r["seed"]): r for r in comparison_episodes if r["strategy_id"] == right}
        if not a or not b:
            continue
        paired = [(a[k], b[k]) for k in a.keys() & b.keys() if a[k]["reward"] in (0, 1) and b[k]["reward"] in (0, 1) and a[k]["effort_comparison_eligible"] and b[k]["effort_comparison_eligible"] and not a[k].get("verifier_dependency_failure") and not b[k].get("verifier_dependency_failure")]
        cost_pairs = [(x, y) for x, y in paired if x["reference_cost_usd"] is not None and y["reference_cost_usd"] is not None]
        latest_pairs = [(x, y) for x, y in paired if x.get("latest_trial_reference_usd") is not None and y.get("latest_trial_reference_usd") is not None]
        comparisons.append({"factor": factor, "left": left, "right": right, "scored_pairs": len(paired),
                            "scored_task_seeds": sorted({(x["task_id"], x["seed"]) for x, y in paired}),
                            "reference_known_task_seeds": sorted({(x["task_id"], x["seed"]) for x, y in cost_pairs}),
                            "left_run_ids": sorted({r["run_id"] for r in a.values()}),
                            "right_run_ids": sorted({r["run_id"] for r in b.values()}),
                            "left_reward_1": sum(x["reward"] == 1 for x, y in paired),
                            "right_reward_1": sum(y["reward"] == 1 for x, y in paired),
                            "reference_known_pairs": len(cost_pairs),
                            "left_reward_1_reference_known_pairs": sum(x["reward"] == 1 for x, y in cost_pairs),
                            "right_reward_1_reference_known_pairs": sum(y["reward"] == 1 for x, y in cost_pairs),
                            "left_reference_known_pairs_usd": sum(x["reference_cost_usd"] for x, y in cost_pairs) if cost_pairs else None,
                            "right_reference_known_pairs_usd": sum(y["reference_cost_usd"] for x, y in cost_pairs) if cost_pairs else None,
                            "latest_trial_reference_known_pairs": len(latest_pairs),
                            "latest_trial_reference_known_task_seeds": sorted((x["task_id"], x["seed"]) for x, y in latest_pairs),
                            "left_reward_1_latest_trial_reference_known_pairs": sum(x["reward"] == 1 for x, y in latest_pairs),
                            "right_reward_1_latest_trial_reference_known_pairs": sum(y["reward"] == 1 for x, y in latest_pairs),
                            "left_latest_trial_reference_usd": sum(x["latest_trial_reference_usd"] for x, y in latest_pairs) if latest_pairs else None,
                            "right_latest_trial_reference_usd": sum(y["latest_trial_reference_usd"] for x, y in latest_pairs) if latest_pairs else None,
                            "reward_delta_sum": sum(y["reward"] - x["reward"] for x, y in paired),
                            **{field + "_delta_sum": sum(y[field] - x[field] for x, y in paired) if paired and all(x.get(field) is not None and y.get(field) is not None for x, y in paired) else None for field in ("generator_requests", "teacher_requests", "teacher_known_reference_usd", "known_cache_read_tokens", "logical_model_changes", "router_wall_s", "episode_wall_s", "harness_command_wall_s")},
                            "known_reference_delta_usd": sum(y["reference_cost_usd"] - x["reference_cost_usd"] for x, y in paired) if paired and all(x["reference_cost_usd"] is not None and y["reference_cost_usd"] is not None for x, y in paired) else None,
                            "complete_cash_net_benefit_usd": None})
    write_csv("per_episode.csv", episodes)
    task_rows = [{"task_id": task, "attempted_strategies": sum(r["task_id"] == task and r["status"] in ("EVALUATED", "PARTIAL", "BLOCKED") for r in episodes),
                  "ended_fixed_strategies": sum(r["task_id"] == task and strategies[r["strategy_id"]]["stage"] == "fixed" and r["status"] in ("EVALUATED", "PARTIAL", "BLOCKED") for r in episodes),
                  "scored_strategies": sum(r["task_id"] == task and r["reward"] in (0, 1)
                                           and r["effort_comparison_eligible"] and not r.get("verifier_dependency_failure")
                                           for r in episodes)} for task in tasks]
    write_csv("per_task.csv", task_rows)
    write_csv("per_strategy.csv", grouped)
    write_csv("cost_breakdown.csv", [{k: r[k] for k in ("task_id", "strategy_id", "seed", "generator_known_reference_usd", "teacher_known_reference_usd", "reference_cost_usd", "supplier_billed_usd", "router_compute_cost_usd", "environment_cost_usd", "complete_cost_usd")} for r in episodes])
    write_atomic(metrics / "comparisons.json", comparisons)
    all_groups = [r for r in grouped if r["subset"] == "all"]
    totals = {field: sum(r[field] for r in all_groups)
              for field in ("tasks", "attempted", "harbor_trial_count", "reward_1", "reward_0", "no_official_reward", "running", "not_started", "unavailable")}
    verifier_dependency_failures = sum(r["verifier_dependency_failed_positions"] for r in all_groups)
    model_usd = sum(r["generator_known_reference_usd"] or 0 for r in all_groups)
    teacher_usd = sum(r["teacher_known_reference_usd"] or 0 for r in all_groups)
    if command_starts and command_ends:
        first, last = min(command_starts), max(command_ends)
        write_atomic(metrics / "execution_span.json", {"first_command_started_at": first.isoformat(),
            "last_command_finished_at": last.isoformat(), "elapsed_wall_s": (last - first).total_seconds(),
            "command_starts": len(command_starts), "command_ends": len(command_ends)})
    fixed_count = sum(s["stage"] == "fixed" for s in strategies.values())
    fixed_summary = (f"{sum(r['ended_fixed_strategies'] == fixed_count for r in task_rows)}题已结束全部{fixed_count}个固定/简单策略；"
                     if fixed_count else "")
    report = [f"# {config.get('report_title', 'Terminal-Bench 2.0 RQ1')}\n", f"官方版本：{config['dataset_commit']}；源码：{config['source_revision']}。\n",
              "**Single-Agent；Luna/GLM-5.3-Flash/Terra；Model×Native Effort；完整T/M/H；AA精确档位能力；缓存连续性；Luna教师；Laya/Kev原始与最终训练版；A6000原Harbor；完整任务质量—总成本净收益。**\n",
              f"共{totals['tasks']}个任务/策略/seed位置；已结束{totals['attempted']}，运行中{totals['running']}，未开始{totals['not_started']}，渠道档位不可用{totals['unavailable']}。有效官方任务评分1/0为{totals['reward_1']}/{totals['reward_0']}，缺有效评分 {totals['no_official_reward']}，原Verifier依赖失败{verifier_dependency_failures}位置另列；固定组已报告档位不符另列，Router组保留实际Reward及内部请求/返回档位差异。\n",
              f"已保存原Harbor Trial {totals['harbor_trial_count']}次。恢复尝试保留原Trial、原失败及费用；逐位置评分采用最后有效Trial；无有效评分时列最新Trial，全部尝试计入费用与时长。\n",
              f"已知模型参考费${model_usd:.8f}、教师${teacher_usd:.8f}，合计${model_usd + teacher_usd:.8f}；{sum(r['unknown_provider_cost_requests'] or 0 for r in all_groups)}次请求费用未知。供应商实收、Router、工具、CPU/GPU和VM美元价缺失，完整现金费用未知。\n",
              "费用主表包含全部已结束尝试。逐Episode表的latest_trial_*字段单列最后一次运行的参考费和API Token。official_reward保留原分数；缺有效评分包含未返回Reward及已记录请求/资源故障的原0。官方测试依赖缺失且未执行任务断言的尝试另列。\n",
              f"Harbor命令累计墙钟{sum(r['harness_total_wall_s'] or 0 for r in all_groups):.6f}秒，内含官方Trial累计{sum(r['episode_total_wall_s'] or 0 for r in all_groups):.6f}秒；差值包含CLI启动、退出及已发生的等待。以上是并发尝试时长之和。\n",
              f"按逐题表：{sum(r['attempted_strategies'] > 0 for r in task_rows)}/{len(tasks)}题已有结束记录；{fixed_summary}{sum(r['attempted_strategies'] == len(strategies) for r in task_rows)}题已结束全部{len(strategies)}个策略。\n",
              "GLM Low/High/Max按请求档位分组，返回档位未报告；Luna/Terra的请求与返回档位逐次登记。\n",
              f"本批{len(tasks)}题，旧2.1不计入。独立于训练/选择和历史暴露分别列出；缺有效评分不补0，完整实收与资源USD保持未知。已报告档位冲突的官方结果保留在逐Episode表，并从按请求档位主比较中另列。通过率分母仅为该策略已取得的有效官方评分任务。\n",
              f"| 策略 | 已结束 | Reward1 | Reward0 | 有效评分通过率 | 评分覆盖 | {len(tasks)}题通过率区间 | 缺有效评分 | 运行中 | 未开始 | 渠道档位不可用 | 已知模型+教师USD |",
              "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for r in grouped:
        if r["subset"] == "all":
            cost = "UNKNOWN" if r["generator_known_reference_usd"] is None else f"{r['generator_known_reference_usd'] + (r['teacher_known_reference_usd'] or 0):.8f}"
            rate = "缺有效评分" if r["scored_pass_rate"] is None else f"{r['reward_1']}/{r['reward_1'] + r['reward_0']} = {r['scored_pass_rate']:.2%}"
            coverage = f"{r['reward_1'] + r['reward_0']}/{r['tasks']}"
            interval = f"{r['benchmark_success_lower']:.2%}—{r['benchmark_success_upper']:.2%}"
            report.append(f"| {r['strategy_id']} | {r['attempted']} | {r['reward_1']} | {r['reward_0']} | {rate} | {coverage} | {interval} | {r['no_official_reward']} | {r['running']} | {r['not_started']} | {r['unavailable']} | {cost} |")
    if command_starts and command_ends:
        report.append(f"\n实际执行跨度：{first.isoformat()}至{last.isoformat()}，{(last - first).total_seconds():.6f}秒；按最早COMMAND_START与最晚COMMAND_END计算，包含批次间等待。\n")
    cache_tokens = measured_sum(all_groups, "known_cache_read_tokens")
    cache_label = "UNKNOWN" if cache_tokens is None else f"{cache_tokens:,}"
    token_counts = [measured_sum(all_groups, field) for field in
                    ("known_prompt_tokens", "known_completion_tokens", "usage_unknown_requests")]
    input_label, output_label, missing_label = ["UNKNOWN" if value is None else f"{value:,}" for value in token_counts]
    router_input_label, router_output_label, router_missing_label = [
        "UNKNOWN" if value is None else f"{value:,}" for value in
        (measured_sum(all_groups, field) for field in ("router_known_input_tokens", "router_known_output_tokens", "router_usage_unknown_decisions"))]
    report += [f"\n评分覆盖是已取得有效官方评分的任务数/{len(tasks)}；通过率区间把其余位置分别按全部未通过或全部通过计算。\n",
               f"已报告输入{input_label}、输出{output_label} Token；{missing_label}次请求缺用量。推理包含在输出内，缓存读取包含在输入内，各只计一次；数值包含模型、教师及全部已发生尝试。\n",
               f"Router本地前向另报告输入{router_input_label}、输出{router_output_label} Token；{router_missing_label}次决策缺用量。其计算费用按A6000资源计量，美元单价未知。\n",
               f"Provider实际报告缓存读取{cache_label} Token；{sum(r['cache_read_unknown_records'] or 0 for r in all_groups)}次请求未报告缓存读取；跨模型物理KV共享未知。\n",
               f"教师请求{sum(r['teacher_requests'] or 0 for r in all_groups)}次，短评实际输入Router {sum(r.get('teacher_consumed_decisions', 0) for r in episodes)}次；同一短评可由多次决策消费。\n"]
    report.append(f"Provider实际额外重试{sum(r.get('provider_retry_count') or 0 for r in all_groups)}次；已记录技术恢复{sum(r.get('technical_recovery_count') or 0 for r in all_groups)}次，涉及{sum(bool(r.get('technical_recovery_count')) for r in episodes)}个位置。最多额外100次，原任务时限有效，4096输出耗尽不重试；逐尝试原因、耗时及已知消费沿PROVIDER_ATTEMPT和account_attempts保存。\n")
    report.append(f"Provider报告输出超过请求额度{sum(r.get('provider_output_budget_exceeded_requests', 0) for r in episodes)}次；"
                  f"其中{sum(r.get('technical_fault') == 'PROVIDER_OUTPUT_BUDGET_EXCEEDED' for r in episodes)}个"
                  "额度终止位置单列渠道故障，原官方Reward及全部费用保留。请求额度内的正常length原0继续保留；不因本项重复已评分任务。\n")
    truncated = [r for r in episodes if r.get("router_truncated_decisions")]
    report.append(f"已记录Router输入截断{sum(r['router_truncated_decisions'] for r in truncated)}次，涉及{len(truncated)}个位置；原输入及官方结果保留在逐Episode表。\n")
    mismatch = Counter((q.get("request_model_id"), q.get("requested_native_effort"), q.get("returned_native_effort"))
                       for r in episodes for q in r.get("request_return_identities", [])
                       if q.get("native_effort_status") == "PROVIDER_REPORTED_MISMATCH")
    report += ["\n## 已报告Native Effort差异\n",
               "以下保留实际请求与返回档位，不改请求标签；登记菜单不代表渠道逐档已经确认。\n",
               "| 请求模型 | 请求Effort | 返回Effort | 请求次数 |", "|---|---|---|---:|"]
    for (model, requested, returned), count in sorted(mismatch.items(), key=str):
        report.append(f"| {model} | {requested} | {returned} | {count} |")
    report += ["\n## Episode结束事件\n",
               "按每个位置最后结束的原Harbor Trial记录；超时且取得Reward的两项事实同时保留。\n",
               "| 原异常类型 | Reward1 | Reward0 | 缺有效评分 |",
               "|---|---:|---:|---:|"]
    ended = [r for r in episodes if r.get("episode_wall_s") is not None]
    for error in sorted({r.get("error_type") or "NO_RECORDED_ERROR" for r in ended}):
        group = [r for r in ended if (r.get("error_type") or "NO_RECORDED_ERROR") == error]
        report.append(f"| {error} | {sum(r['reward'] == 1 for r in group)} | {sum(r['reward'] == 0 for r in group)} | {sum(r['reward'] is None for r in group)} |")
    report += ["\n## 同题训练、教师与消融对照\n",
               "评分对只包含两侧均有有效任务评分的同题同seed；费用对是其中两侧请求参考费均齐全的子集。通过数差异与费用差异分别按对应集合报告。\n",
               "| 因素 | 左侧 → 右侧 | 评分对 | 通过数左/右 | 费用齐全对 | 费用对通过数左/右 | 参考费左/右USD |",
               "|---|---|---:|---:|---:|---:|---|"]
    for r in comparisons:
        if r["factor"] in ("training", "teacher", "native_effort", "granularity", "information", "joint_vs_model_only", "fixed_vs_router", "model_pool", "model_then_effort"):
            costs = ["UNKNOWN" if r[key] is None else f"{r[key]:.8f}"
                     for key in ("left_reference_known_pairs_usd", "right_reference_known_pairs_usd")]
            report.append(f"| {r['factor']} | {r['left']} → {r['right']} | {r['scored_pairs']} | {r['left_reward_1']}/{r['right_reward_1']} | {r['reference_known_pairs']} | {r['left_reward_1_reference_known_pairs']}/{r['right_reward_1_reference_known_pairs']} | {' / '.join(costs)} |")
    report += ["\n## 实际Router动作\n", "以下登记实际选中模型及请求Native Effort；Model-only组固定档位、只选择模型。教师短评输入Router，不直接写入执行模型消息。\n"]
    for r in all_groups:
        if strategies[r["strategy_id"]]["stage"] == "router":
            report.append(f"- {r['strategy_id']}: `{json.dumps(r['selected_action_counts'], ensure_ascii=False)}`")
    (output_root / "review.md").write_text("\n".join(report) + "\n")
    return {"episodes": episodes, "strategies": grouped, "comparisons": comparisons}


