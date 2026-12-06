"""RQ3 observations from official single-agent Harbor runs."""

from __future__ import annotations

from collections import defaultdict
from typing import Any, Dict, List, Optional


def compute_decomposition_benchmarks(
    base_records: Optional[List[Dict[str, Any]]] = None,
    events: Optional[List[Dict[str, Any]]] = None,
) -> Dict[str, Any]:
    """Report decision-time sources for task, phase, generation and subtask boundaries."""
    by_episode = defaultdict(list)
    tools_by_episode = defaultdict(list)
    requested = {(str(e["episode_id"]), e.get("decision_id")) for e in events or []
                 if e.get("event") == "GENERATOR_START" and e.get("episode_id") is not None}
    returned = {(str(e["episode_id"]), e.get("decision_id")) for e in events or []
                if e.get("event") == "GENERATOR_END" and e.get("episode_id") is not None}
    from modelrouter.v9.runtime.context import official_subtask_targets, rq3_task_state
    for event_index, event in enumerate(events or []):
        if event.get("event") in ("ROUTER_END", "ROUTER_REUSE") and event.get("episode_id") is not None:
            by_episode[str(event["episode_id"])].append((event_index, event))
        elif event.get("event") == "TOOL_END" and event.get("episode_id") is not None:
            tools_by_episode[str(event["episode_id"])].append((event_index, event))

    observations = []
    for trial in base_records or []:
        if trial.get("agent") == "oracle" or not trial.get("trial_id"):
            continue
        decisions = sorted(by_episode[str(trial["trial_id"])],
                           key=lambda item: item[1].get("decision_sequence", item[1].get("step", 0)))
        generations = []
        subtask_ids = []
        subtask_boundaries = []
        previous_subtask = None
        task_id = trial.get("task_name") or trial.get("task_id")
        initial_state = rq3_task_state(task_id)
        for index, (event_order, decision) in enumerate(decisions):
            state = decision.get("pre_decision_state") or {}
            phase = state.get("phase")
            agent_state = state.get("agent_state") or {}
            subtask_id = agent_state.get("subtask_id") or agent_state.get("subtask")
            subtask_source = agent_state.get("subtask_source")
            subtask_evidence_step = agent_state.get("subtask_evidence_step")
            tracking_status = agent_state.get("subtask_tracking_status")
            if initial_state is not None and tracking_status is None:
                tracking_status = initial_state["subtask_tracking_status"]
                if tracking_status == "OFFICIAL_INSTRUCTION_TARGETS":
                    prior_targets = [target for order, tool in tools_by_episode[str(trial["trial_id"])]
                                     if order < event_order and tool.get("exit_code") == 0
                                     for target in official_subtask_targets(task_id, tool.get("command", ""))]
                    subtask_id = prior_targets[-1] if prior_targets else initial_state["subtask_id"]
                    subtask_source = ("OFFICIAL_INSTRUCTION_AND_PRIOR_SUCCESSFUL_TOOL_TARGETS"
                                      if prior_targets else "OFFICIAL_INSTRUCTION_INITIAL_TARGET")
                    subtask_evidence_step = next((tool.get("step") for order, tool in reversed(
                        tools_by_episode[str(trial["trial_id"])]) if order < event_order and
                        tool.get("exit_code") == 0 and official_subtask_targets(task_id, tool.get("command", ""))), None)
            if subtask_id is not None and (not subtask_ids or subtask_ids[-1] != subtask_id):
                subtask_ids.append(subtask_id)
            if subtask_id is not None and previous_subtask is not None and subtask_id != previous_subtask:
                subtask_boundaries.append({"from": previous_subtask, "to": subtask_id,
                                           "generation": state.get("step_index", decision.get("step"))})
            if subtask_id is not None:
                previous_subtask = subtask_id
            generations.append({
                "decision_id": decision.get("decision_id"),
                "step": state.get("step_index", decision.get("step")),
                "phase": phase,
                "phase_source": (agent_state.get("progress") or {}).get("phase_source"),
                "selected_action": decision.get("selected_action"),
                "subtask_id": subtask_id,
                "subtask_source": subtask_source,
                "subtask_evidence_step": subtask_evidence_step,
                "subtask_tracking_status": tracking_status,
                "task_start": index == 0 and state.get("step_index", 0) == 0,
                "model_request_started": (str(trial["trial_id"]), decision.get("decision_id")) in requested,
                "model_response_recorded": (str(trial["trial_id"]), decision.get("decision_id")) in returned,
            })
        phase_changes = []
        previous_phase = None
        for row in generations:
            if row["phase"] is not None and previous_phase is not None and row["phase"] != previous_phase:
                phase_changes.append({"from": previous_phase, "to": row["phase"],
                                      "generation": row["step"]})
            if row["phase"] is not None:
                previous_phase = row["phase"]
        observations.append({
            "trial_id": str(trial["trial_id"]),
            "task_id": task_id,
            "policy": trial.get("strategy_id") or trial.get("policy"),
            "seed": trial.get("seed"),
            "status": trial.get("status"),
            "reward": trial.get("reward"),
            "official_reward": trial.get("official_reward", trial.get("reward")),
            "quality_valid": trial.get("quality_valid", trial.get("reward") in (0, 1)),
            "technical_fault": trial.get("technical_fault"),
            "execution_model": "singleAgent",
            "task_scope": "WHOLE_TASK_SINGLE_AGENT",
            "task_start_observed": any(row["task_start"] for row in generations),
            "phase_changes": phase_changes,
            "implemented_subtask_ids": subtask_ids or None,
            "subtask_boundaries": subtask_boundaries or None,
            "subtask_boundary_status": (
                "OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS" if subtask_boundaries else
                "NO_INTERNAL_SUBTASKS_IN_OFFICIAL_INSTRUCTION" if generations and all(
                    row["subtask_tracking_status"] == "OFFICIAL_TASK_HAS_NO_INTERNAL_SUBTASKS" for row in generations
                ) else "NO_SUBTASK_TRANSITION_OBSERVED" if generations and any(
                    row["subtask_tracking_status"] == "OFFICIAL_INSTRUCTION_TARGETS" for row in generations
                ) else "NOT_RECORDED"
            ),
            "generation_count": sum(row["model_response_recorded"] for row in generations),
            "generation_count_source": "RECORDED_GENERATOR_END",
            "generator_request_count": sum(row["model_request_started"] for row in generations),
            "decision_boundary_count": len(generations),
            "router_call_count": sum(not decision.get("decision_reused", False)
                                      for _, decision in decisions),
            "generation_granularity": decisions[0][1].get("routing_granularity", "generation") if decisions else None,
            "generations": generations,
        })

    valid = {(row["task_id"], row["seed"], row["policy"]): row["quality_valid"]
             for row in observations}
    subtask_pairs = [(left, left.replace("_subtask", "_task_start"))
                     for left in ("laya_trained_subtask", "kev_trained_subtask")]
    scored_boundary_pairs = sum(
        valid.get((task, seed, subtask)) is True and valid.get((task, seed, start)) is True
        for task, seed in {(task, seed) for task, seed, _ in valid}
        for subtask, start in subtask_pairs
    )
    from modelrouter.v9.runtime.context import RQ3_SUBTASK_TARGETS, rq3_task_state
    task_ids = sorted({row["task_id"] for row in observations if rq3_task_state(row["task_id"]) is not None})
    source_defined_subtasks = {
        task_id: ([rq3_task_state(task_id)["subtask_id"]] +
                  [subtask_id for subtask_id, _ in RQ3_SUBTASK_TARGETS[task_id]]
                  if rq3_task_state(task_id)["subtask_tracking_status"] == "OFFICIAL_INSTRUCTION_TARGETS"
                  else [])
        for task_id in task_ids
    }
    return {
        "data_origin": "OFFICIAL_HARBOR_TRIALS_AND_ROUTER_EVENTS",
        "execution_model": "singleAgent",
        "decomposition_comparison_status": "RECORDED_OFFICIAL_PAIRED_EPISODES" if scored_boundary_pairs else "NOT_EVALUATED",
        "valid_subtask_pair_count": scored_boundary_pairs,
        "subtask_boundary_source": ("Official instruction requirements and successful tool targets; no final Evaluator state enters decisions"
                                    if any(row["subtask_boundaries"] for row in observations) else
                                    "Official instruction requirements; no successful target transition recorded in this batch"),
        "official_subtasks_by_task": source_defined_subtasks,
        "subtask_boundaries_implemented": any(
            row["subtask_boundary_status"] == "OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS" for row in observations
        ),
        "observations": observations,
    }
