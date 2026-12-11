"""Export RQ2–RQ5 from saved public Harbor results and upstream task metadata."""

from __future__ import annotations

import argparse
import csv
import io
import json
import time
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[5]
BATCH_IDS = (
    "20261112-v9-model-only", "20261112-v9-joint-paired",
    "20261108-v9-rq1-glm", "20261111-v9-joint-followup",
    "20261206-v9-rq3-subtask", "20261206-v9-rq3-subtask-kev-cpu",
    "20261207-v9-rq4-effort-only", "20261207-v9-rq4-effort-only-kev-cpu",
    "20261207-v9-rq4-effort-only-kev-cpu-vm", "20261207-v9-rq4-info-only",
    "20261210-v9-rq2-rq4-followup", "20261210-v9-rq4-teacher-summary",
    "20261210-v9-rq4-supervision",
    "20261210-v9-rq2-actions",
    "20261210-v9-rq3-seed44",
    "20261211-v9-rq1-simple-controls",
)
BASE = Path("our-project/results/benchmark/rq1/terminal-bench-2.0")
OUTPUT = Path("our-project/results/benchmarks")
GRAIN_OUTPUT = Path("our-project/results/benchmark/rq3")
IDENTITY_FIELDS = (
    "role", "request_model_id", "requested_native_effort", "returned_model_id",
    "returned_native_effort", "native_effort_status", "identity_status",
    "provider_endpoint_id", "protocol", "http_status", "finish_reason",
)
EPISODE_FIELDS = """run_id task_id strategy_id seed trial_id latest_trial_id
    reward official_reward official_status technical_fault error_type
    status execution_status effort_comparison_eligible independent_of_training_and_selection
    historically_exposed used_for_current_training used_for_model_selection
    checkpoint_path router_device teacher_enabled aa_snapshot_id source_revision
    harbor_trial_count generator_requests teacher_requests provider_retry_count unknown_provider_cost_requests
    reference_cost_usd generator_known_reference_usd teacher_known_reference_usd
    selected_trial_reference_usd latest_trial_reference_usd supplier_billed_usd
    router_compute_cost_usd environment_cost_usd complete_cost_usd
    router_wall_s router_cpu_time_sec router_gpu_wait_s router_transfer_s
    teacher_wall_s generator_wall_s episode_wall_s attempts_wall_s harness_command_wall_s
    router_usage_unknown_decisions teacher_consumed_decisions evidence_path""".split()
NUMBER_FIELDS = set("""seed reward official_reward harbor_trial_count
    generator_requests teacher_requests provider_retry_count unknown_provider_cost_requests
    reference_cost_usd generator_known_reference_usd teacher_known_reference_usd
    selected_trial_reference_usd latest_trial_reference_usd supplier_billed_usd
    router_compute_cost_usd environment_cost_usd complete_cost_usd
    router_wall_s router_cpu_time_sec router_gpu_wait_s router_transfer_s
    teacher_wall_s generator_wall_s episode_wall_s attempts_wall_s harness_command_wall_s
    router_usage_unknown_decisions teacher_consumed_decisions""".split())
SEMANTICS = [
    "reward 沿正式 CSV：有效 0/1 与缺分分列；official_reward 保留原官方分数。",
    "请求、选择、费用及路由耗时包含原 CSV 累计的全部尝试；不新增 Trial。",
    "对照只使用双方同题同 seed 有效且档位比较可用的位置；费用另取双方费用齐全子集。",
    "各批及对照保留各自任务、权重和协议；跨表重复位置不可相加。",
    "旧 SYNTHETIC 数值由真实汇总替换；空字段保留为空。",
]


def read_text(path):
    chunks = []
    with path.open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            chunks.append(chunk)
            time.sleep(len(chunk) / (16 * 1024 * 1024))
    return b"".join(chunks).decode("utf-8")


def write_text(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    data = text.encode("utf-8")
    with path.open("wb") as stream:
        for offset in range(0, len(data), 1024 * 1024):
            chunk = data[offset:offset + 1024 * 1024]
            stream.write(chunk)
            time.sleep(len(chunk) / (8 * 1024 * 1024))


def write_json(path, value, *, indent=2):
    write_text(path, json.dumps(value, ensure_ascii=False, indent=indent, allow_nan=False) + "\n")


def write_csv(path, rows):
    columns = list(dict.fromkeys(key for row in rows for key in row))
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=columns)
    writer.writeheader()
    for row in rows:
        writer.writerow({key: json.dumps(value, ensure_ascii=False) if isinstance(value, (list, dict))
                         else value for key, value in row.items()})
    write_text(path, output.getvalue())


def load_batches(root=ROOT):
    """Return raw CSV strings for RQ5, alongside configs/comparisons/source paths."""
    root = Path(root)
    data = {key: {} for key in ("batches", "configs", "comparisons", "sources", "rq3_boundaries", "training")}
    csv.field_size_limit(16 * 1024 * 1024)
    for run_id in BATCH_IDS:
        folder = BASE / run_id
        episode_path = folder / "metrics/per_episode.csv"
        data["batches"][run_id] = list(csv.DictReader(io.StringIO(read_text(root / episode_path))))
        data["configs"][run_id] = json.loads(read_text(root / folder / "config.json"))
        training_path = root / folder / "analysis/supervision_training.json"
        if training_path.is_file():
            data["training"][run_id] = json.loads(read_text(training_path))
        data["comparisons"][run_id] = json.loads(read_text(root / folder / "metrics/comparisons.json"))
        boundary_path = root / folder / "analysis/rq3_single_agent_observations.json"
        if boundary_path.is_file():
            data["rq3_boundaries"][run_id] = json.loads(read_text(boundary_path))
        data["sources"][run_id] = {
            "per_episode": str(episode_path), "config": str(folder / "config.json"),
            "comparisons": str(folder / "metrics/comparisons.json"),
            "per_episode_mtime": datetime.fromtimestamp(
                (root / episode_path).stat().st_mtime).astimezone().isoformat(),
        }
    return data


def normalize_batches(data):
    batches = {}
    for run_id, rows in data["batches"].items():
        records = []
        for number, raw in enumerate(rows, 1):
            row = {key: raw.get(key) or None for key in EPISODE_FIELDS}
            for key, value in row.items():
                if value in ("True", "False"):
                    row[key] = value == "True"
                elif value is not None and key in NUMBER_FIELDS:
                    row[key] = json.loads(value)
            row["selected_actions"] = json.loads(raw["selected_actions"]) if raw.get("selected_actions") else None
            row["request_return_identities"] = json.loads(raw["request_return_identities"]) if raw.get("request_return_identities") else None
            row["source_csv"] = data["sources"][run_id]["per_episode"]
            row["source_record"] = number
            row["verifier_dependency_failure"] = raw.get("verifier_dependency_failure") == "True"
            records.append(row)
        batches[run_id] = records
    return batches


def total(rows, field, *, known=False):
    values = [row.get(field) for row in rows]
    present = [value for value in values if value is not None]
    return sum(present) if present and (known or len(present) == len(values)) else None


def source_summary(data, batches):
    def state(row):
        if row["status"] in ("EVALUATED", "PARTIAL", "BLOCKED"):
            return "ENDED"
        if row["execution_status"] == "UNAVAILABLE_PROVIDER_EFFORT":
            return "UNAVAILABLE"
        if row["status"] in ("PENDING", "NOT_STARTED") or row["execution_status"] == "PENDING":
            return "NOT_STARTED"
        if row["status"] == "RUNNING" or row["execution_status"] == "RUNNING":
            return "RUNNING"
        return "ENDED"

    return [{"run_id": run_id, **data["sources"][run_id], "positions": len(rows),
             "ended": sum(state(row) == "ENDED" for row in rows),
             "running": sum(state(row) == "RUNNING" for row in rows),
             "not_started": sum(state(row) == "NOT_STARTED" for row in rows),
             "unavailable": sum(state(row) == "UNAVAILABLE" for row in rows),
             "valid_reward_1": sum(row["reward"] == 1 for row in rows),
             "valid_reward_0": sum(row["reward"] == 0 for row in rows),
             "missing_reward": sum(state(row) == "ENDED" and row["reward"] is None for row in rows),
             "benchmark_version": data["batches"][run_id][0]["benchmark_version"],
             "benchmark_commit": data["configs"][run_id]["dataset_commit"]}
            for run_id, rows in batches.items()]


def comparison_pool(data, batches, run_id):
    # Preserve the source export's order: own rows, then declared comparison batches.
    pool = list(batches[run_id])
    for path in data["configs"][run_id].get("comparison_batches", []):
        pool.extend(batches[Path(path).name])
    return {(row["strategy_id"], row["task_id"], row["seed"]): row for row in pool}


def paired_rows(pool, comparison):
    return [(pool[(comparison["left"], task, seed)], pool[(comparison["right"], task, seed)])
            for task, seed in comparison["scored_task_seeds"]]


def enrich_comparison(data, batches, run_id, comparison, number=None, pool=None):
    pool = comparison_pool(data, batches, run_id) if pool is None else pool
    paired = paired_rows(pool, comparison)
    left = {(task, seed) for policy, task, seed in pool if policy == comparison["left"]}
    right = {(task, seed) for policy, task, seed in pool if policy == comparison["right"]}
    n = len(paired)
    result = {"source_batch": run_id,
              **{key: value for key, value in comparison.items() if not isinstance(value, (list, dict))},
              "source_comparisons": data["sources"][run_id]["comparisons"] if number is not None else None,
              "source_comparison_record": number,
              "declared_common_task_seeds": len(left & right),
              "unpaired_or_ineligible_common_positions": len(left & right) - n,
              "left_reward_0": n - comparison["left_reward_1"],
              "right_reward_0": n - comparison["right_reward_1"],
              "left_success_rate_on_pairs": comparison["left_reward_1"] / n if n else None,
              "right_success_rate_on_pairs": comparison["right_reward_1"] / n if n else None}
    for side, index in (("left", 0), ("right", 1)):
        rows = [pair[index] for pair in paired]
        for field in ("router_wall_s", "generator_requests", "teacher_requests", "teacher_wall_s",
                      "generator_wall_s", "attempts_wall_s", "teacher_consumed_decisions"):
            result[f"{side}_{field}_sum"] = total(rows, field)
        result[f"{side}_recorded_router_returns"] = (
            sum(len(row["selected_actions"]) for row in rows)
            if rows and all(row["selected_actions"] is not None for row in rows) else None)
    return result


def comparisons_for(data, batches, factors):
    unique = {}
    for run_id, records in data["comparisons"].items():
        pool = comparison_pool(data, batches, run_id)
        for number, row in enumerate(records, 1):
            if row["factor"] not in factors:
                continue
            paired = paired_rows(pool, row)
            key = json.dumps({
                "comparison": {field: sorted(value) if isinstance(value, list) else value
                               for field, value in row.items()},
                "paired_episodes": sorted((left["task_id"], left["seed"], left["run_id"], left["trial_id"],
                                           right["run_id"], right["trial_id"]) for left, right in paired),
            }, sort_keys=True, ensure_ascii=False)
            reference = {"source_batch": run_id, "source_comparison_record": number,
                         "source_comparisons": data["sources"][run_id]["comparisons"]}
            if key not in unique:
                unique[key] = enrich_comparison(data, batches, run_id, row, number, pool)
                unique[key]["source_references"] = []
            unique[key]["source_references"].append(reference)
    return list(unique.values())


def analyze_rq2(data, batches):
    coverage, identities, fixed_outcomes = [], [], []
    for run_id, rows in batches.items():
        strategies = {row["id"]: row for row in data["configs"][run_id]["strategies"]}
        declared = {(row["model"], row["native_effort"]): row
                    for row in data["configs"][run_id]["candidate_actions"]}
        action_stats = defaultdict(Counter)
        identity_counts = Counter()
        for row in rows:
            selected = Counter((a["model"], a["native_effort"]) for a in row["selected_actions"] or [])
            requested = Counter()
            for identity in row["request_return_identities"] or []:
                identity_counts[tuple(identity.get(key) for key in IDENTITY_FIELDS)] += 1
                if identity["role"] != "generator":
                    continue
                key = identity["request_model_id"], identity["requested_native_effort"]
                requested[key] += 1
                stats = action_stats[key]
                stats["generator_request_records"] += 1
                for prefix, actual, expected in (
                    ("model", identity["returned_model_id"], key[0]),
                    ("effort", identity["returned_native_effort"], key[1]),
                ):
                    label = "not_reported" if actual is None else "matched" if actual == expected else "different"
                    stats[f"returned_{prefix}_{label}"] += 1
            outcome = "valid_1" if row["reward"] == 1 else "valid_0" if row["reward"] == 0 else "missing_reward"
            for key in selected:
                action_stats[key]["recorded_router_returns"] += selected[key]
                action_stats[key]["selecting_positions"] += 1
            for key in requested:
                action_stats[key]["requesting_positions"] += 1
                action_stats[key][f"requesting_episode_{outcome}"] += 1
            strategy = strategies[row["strategy_id"]]
            if strategy.get("model") is not None and strategy.get("effort") is not None:
                stats = action_stats[(strategy["model"], strategy["effort"])]
                stats["fixed_positions"] += 1
                stats[f"fixed_position_{outcome}"] += 1
                if row["effort_comparison_eligible"] is True:
                    stats[f"fixed_effort_eligible_{outcome}"] += 1
                else:
                    stats["fixed_effort_ineligible_positions"] += 1
        for strategy in strategies.values():
            if not strategy.get("model") or not strategy.get("effort"):
                continue
            fixed = [row for row in rows if row["strategy_id"] == strategy["id"]]
            scored = [row for row in fixed if row["reward"] in (0, 1)
                      and row["effort_comparison_eligible"] is True]
            costed = [row for row in scored if row["reference_cost_usd"] is not None]
            passed = sum(row["reward"] == 1 for row in scored)
            cost_sum = total(costed, "reference_cost_usd")
            fixed_outcomes.append({"run_id": run_id, "strategy_id": strategy["id"],
                "model": strategy["model"], "native_effort": strategy["effort"],
                "positions": len(fixed), "scored_positions": len(scored),
                "passed": passed, "failed": len(scored) - passed,
                "success_rate": passed / len(scored) if scored else None,
                "reference_complete_scored_positions": len(costed),
                "passed_reference_complete": sum(row["reward"] == 1 for row in costed),
                "all_attempts_reference_usd_on_complete_scored_positions": cost_sum,
                "mean_reference_usd_on_complete_scored_positions": cost_sum / len(costed) if costed else None,
                "source_csv": data["sources"][run_id]["per_episode"]})
        count_fields = """recorded_router_returns selecting_positions generator_request_records requesting_positions
            returned_model_matched returned_model_different returned_model_not_reported
            returned_effort_matched returned_effort_different returned_effort_not_reported
            requesting_episode_valid_1 requesting_episode_valid_0 requesting_episode_missing_reward
            fixed_positions fixed_position_valid_1 fixed_position_valid_0 fixed_position_missing_reward
            fixed_effort_eligible_valid_1 fixed_effort_eligible_valid_0 fixed_effort_eligible_missing_reward
            fixed_effort_ineligible_positions""".split()
        for key in sorted(declared.keys() | action_stats.keys(), key=str):
            action = declared.get(key, {})
            coverage.append({"run_id": run_id, "model": key[0], "native_effort": key[1],
                             "declared_provider": action.get("provider"), "declared_revision": action.get("revision"),
                             "action_id": action.get("action_id"), "declared_in_batch": key in declared,
                             **{field: action_stats[key][field] for field in count_fields},
                             "action_attributed_reference_usd": None, "action_attributed_router_wall_s": None})
        identities.extend({"run_id": run_id, **dict(zip(IDENTITY_FIELDS, key)), "request_records": count}
                          for key, count in sorted(identity_counts.items(), key=lambda item: str(item[0])))
    declared_keys = {(row["model"], row["native_effort"]) for row in coverage if row["declared_in_batch"]}
    requested_keys = {(row["model"], row["native_effort"]) for row in coverage if row["generator_request_records"]}
    action_totals = [{"model": model, "native_effort": effort,
                      **{field: sum(row[field] for row in coverage
                                    if (row["model"], row["native_effort"]) == (model, effort))
                         for field in count_fields}}
                     for model, effort in sorted(declared_keys)]
    measurements = []
    for run_id, rows in batches.items():
        measurements.append({"run_id": run_id, "positions": len(rows),
                             "reference_complete_positions": sum(row["reference_cost_usd"] is not None for row in rows),
                             "unknown_provider_cost_requests_known_sum": total(rows, "unknown_provider_cost_requests", known=True),
                             **{f"{field}_known_sum": total(rows, field, known=True) for field in (
                                 "generator_known_reference_usd", "teacher_known_reference_usd", "router_wall_s",
                                 "router_cpu_time_sec", "router_gpu_wait_s", "router_transfer_s", "teacher_wall_s", "generator_wall_s")},
                             "router_wall_s_reported_positions": sum(row["router_wall_s"] is not None for row in rows),
                             "reference_cost_usd": total(rows, "reference_cost_usd"),
                             "complete_cost_usd": total(rows, "complete_cost_usd")})
    pool_comparisons = comparisons_for(data, batches, {"model_pool", "fixed_model_effort_only"})
    for row in pool_comparisons:
        pool = comparison_pool(data, batches, row["source_batch"])
        for side in ("left", "right"):
            episode = next(value for (policy, _, _), value in pool.items() if policy == row[side])
            config = data["configs"][episode["run_id"]]
            strategy = next(value for value in config["strategies"] if value["id"] == row[side])
            models = ([strategy["model"]] if strategy.get("model") else
                      strategy.get("v9_config", {}).get("formal_model_ids", config["v9_config"]["formal_model_ids"]))
            row[f"{side}_model_pool"] = models
            row[f"{side}_k"] = len(models)
    result = {"experiment_id": "RQ2_MODEL_POOL_NATIVE_EFFORT", "fixed_k": None if pool_comparisons else 3,
              "model_pool_comparisons": pool_comparisons,
              "evaluated_model_pool_sizes": sorted({row[f"{side}_k"] for row in pool_comparisons
                                                     if row["scored_pairs"] for side in ("left", "right")}),
              "declared_model_effort_count": len(declared_keys),
              "requested_model_effort_count": len(requested_keys),
              "fixed_scored_model_effort_count": sum(row["fixed_position_valid_1"] + row["fixed_position_valid_0"] > 0
                                                     for row in action_totals),
              "action_coverage_totals": action_totals,
              "action_coverage_totals_scope": "Distinct run positions summed; repeated tasks and seeds remain repeated observations",
              "unrequested_declared_actions": [{"model": key[0], "native_effort": key[1]}
                                              for key in sorted(declared_keys - requested_keys)],
              "table_6_action_coverage": coverage, "request_return_identities": identities,
              "table_6_fixed_action_outcomes": fixed_outcomes,
              "episode_measurements": measurements,
              "native_effort_comparisons": comparisons_for(data, batches, {"native_effort"}),
              "outcome_scope": "requesting_episode_* 是含该请求的整任务终局，不能作为动态单动作成功率；fixed_position_* 为固定动作策略。",
              "cost_scope": "固定动作费用采用评分有效且费用齐全的位置，累计全部尝试；动态动作归属费用为空。逐 Episode 的费用、未知请求数和路由耗时见 sources.per_episode。",
              "pending": ["未报告的返回档位/物理后端身份"] +
                         (["登记但没有真实生成请求的动作"] if declared_keys - requested_keys else []) +
                         ["缺失的逐档能力与任务结果"]}
    return result


def direct_granularity_comparison(data, batches, run_id, left, right):
    pool = comparison_pool(data, batches, run_id)
    a = {(task, seed): row for (policy, task, seed), row in pool.items() if policy == left}
    b = {(task, seed): row for (policy, task, seed), row in pool.items() if policy == right}
    keys = sorted(key for key in a.keys() & b.keys()
                  if a[key]["reward"] in (0, 1) and b[key]["reward"] in (0, 1)
                  and a[key]["effort_comparison_eligible"] is True and b[key]["effort_comparison_eligible"] is True
                  and not a[key]["verifier_dependency_failure"] and not b[key]["verifier_dependency_failure"])
    costs = [key for key in keys if a[key]["reference_cost_usd"] is not None and b[key]["reference_cost_usd"] is not None]
    comparison = {"factor": "granularity", "left": left, "right": right, "scored_pairs": len(keys),
                  "scored_task_seeds": keys, "left_run_ids": [run_id], "right_run_ids": [run_id],
                  "left_reward_1": sum(a[key]["reward"] == 1 for key in keys),
                  "right_reward_1": sum(b[key]["reward"] == 1 for key in keys),
                  "reference_known_pairs": len(costs), "reference_known_task_seeds": costs,
                  "left_reward_1_reference_known_pairs": sum(a[key]["reward"] == 1 for key in costs),
                  "right_reward_1_reference_known_pairs": sum(b[key]["reward"] == 1 for key in costs),
                  "left_reference_known_pairs_usd": total([a[key] for key in costs], "reference_cost_usd"),
                  "right_reference_known_pairs_usd": total([b[key] for key in costs], "reference_cost_usd"),
                  "derived_from": data["sources"][run_id]["per_episode"],
                  "complete_cash_net_benefit_usd": None}
    return enrich_comparison(data, batches, run_id, comparison, pool=pool), paired_rows(pool, comparison)


def analyze_rq3(data, batches):
    comparisons = comparisons_for(data, batches, {"granularity"})
    pair_sets = [(row, paired_rows(comparison_pool(data, batches, row["source_batch"]),
                                  data["comparisons"][row["source_batch"]][row["source_comparison_record"] - 1]))
                 for row in comparisons]
    grain_batches = {row["source_batch"] for row in comparisons}
    for run_id in sorted(grain_batches):
        strategy_ids = {row["id"] for row in data["configs"][run_id]["strategies"]}
        for family in ("laya", "kev"):
            left, right = f"{family}_trained_task_start", f"{family}_trained_phase"
            if left not in strategy_ids or right not in strategy_ids:
                continue
            comparison, paired = direct_granularity_comparison(
                data, batches, run_id, left, right)
            comparisons.append(comparison)
            pair_sets.append((comparison, paired))
    episodes, details = [], []
    for run_id in sorted(grain_batches):
        policies = {row[side] for row in comparisons if row["source_batch"] == run_id for side in ("left", "right")}
        strategies = {row["id"]: row for row in data["configs"][run_id]["strategies"]}
        for row in batches[run_id]:
            if row["strategy_id"] in policies:
                episodes.append({**{key: row[key] for key in EPISODE_FIELDS},
                                 "routing_granularity": strategies[row["strategy_id"]].get("v9_config", {}).get("routing_granularity", "generation"),
                                 "recorded_router_returns": len(row["selected_actions"]) if row["selected_actions"] is not None else None,
                                 "source_csv": row["source_csv"], "source_record": row["source_record"]})
    for comparison, paired in pair_sets:
        comparison["paired_episodes_csv"] = str(GRAIN_OUTPUT / "paired_episodes.csv")
        for left, right in paired:
            detail = {"source_batch": comparison["source_batch"], "left": comparison["left"], "right": comparison["right"],
                      "task_id": left["task_id"], "seed": left["seed"]}
            for side, row in (("left", left), ("right", right)):
                detail.update({f"{side}_{key}": row[key] for key in (
                    "run_id", "trial_id", "reward", "reference_cost_usd", "router_wall_s", "generator_requests",
                    "teacher_requests", "source_csv", "source_record")})
            details.append(detail)
    subtask_comparisons = [row for row in comparisons if "_subtask" in (row["left"] + row["right"])]
    episode_lookup = {(row["run_id"], row["task_id"], row["strategy_id"], row["seed"]): row for row in episodes}
    subtask_pairs = []
    for comparison in subtask_comparisons:
        for task, seed in sorted({(row["task_id"], row["seed"]) for row in batches[comparison["source_batch"]]
                                  if row["strategy_id"] in (comparison["left"], comparison["right"])}):
            left = episode_lookup.get((comparison["source_batch"], task, comparison["left"], seed))
            right = episode_lookup.get((comparison["source_batch"], task, comparison["right"], seed))
            if left is None or right is None:
                continue
            paired = (left["reward"] in (0, 1) and right["reward"] in (0, 1)
                      and left["effort_comparison_eligible"] is True
                      and right["effort_comparison_eligible"] is True)
            subtask_pairs.append({"source_batch": comparison["source_batch"], "left": comparison["left"],
                                  "right": comparison["right"], "task_id": task, "seed": seed,
                                  "valid_pair": paired,
                                  **{f"{side}_{field}": record.get(field) for side, record in
                                     (("left", left), ("right", right)) for field in
                                     ("trial_id", "reward", "official_reward", "technical_fault", "reference_cost_usd",
                                      "router_wall_s", "generator_requests", "provider_retry_count")}})
    granularity_policies = {row[side] for row in comparisons for side in ("left", "right")
                            if row["factor"] == "granularity"}
    boundary_observations = [
        {"source_batch": run_id, **row}
        for run_id, run in data.get("rq3_boundaries", {}).items()
        for row in run.get("observations", []) if row["policy"] in granularity_policies
    ]
    for row in boundary_observations:
        record = episode_lookup.get((row["source_batch"], row["task_id"], row["policy"], row["seed"]))
        if record is not None:
            row.update({field: record.get(field) for field in
                        ("reference_cost_usd", "generator_known_reference_usd", "generator_requests",
                         "provider_retry_count", "router_wall_s", "attempts_wall_s")})
    boundary_status = (
        "DECISION_TIME_BOUNDARIES_RECORDED" if any(
            row["subtask_boundary_status"] == "OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS"
            for row in boundary_observations
        ) else "NO_INTERNAL_SUBTASKS_IN_SELECTED_TASKS" if boundary_observations and all(
            row["subtask_boundary_status"] == "NO_INTERNAL_SUBTASKS_IN_OFFICIAL_INSTRUCTION"
            for row in boundary_observations
        ) else "OFFICIAL_SOURCE_DEFINED_TRANSITION_NOT_OBSERVED" if any(
            row["subtask_tracking_status"] == "OFFICIAL_INSTRUCTION_TARGETS"
            for observation in boundary_observations for row in observation["generations"]
        ) else "NOT_RECORDED"
    )
    return {"analysis_target": "RQ3 single-agent routing granularity",
            "execution_model": "singleAgent", "table7_decomposition_matrix": comparisons,
            "granularity_comparison_status": "RECORDED_OFFICIAL_PAIRED_EPISODES",
            "subtask_boundary_comparisons": subtask_comparisons,
            "subtask_boundary_pairs": subtask_pairs,
            "subtask_boundary_observations": boundary_observations,
            "subtask_boundary_status": boundary_status,
            "valid_subtask_pair_count": sum(row["valid_pair"] for row in subtask_pairs),
            "decomposition_comparison_status": "RECORDED_OFFICIAL_PAIRED_EPISODES" if any(
                row["valid_pair"] for row in subtask_pairs
            ) else "NOT_EVALUATED",
            "official_subtasks_by_task": {
                task: targets for run in data.get("rq3_boundaries", {}).values()
                for task, targets in run.get("official_subtasks_by_task", {}).items()},
            "source_subtask_boundary_statements": {run_id: data["configs"][run_id].get("subtask_boundary_status") for run_id in grain_batches},
            "pending": [f'{row["source_batch"]}: {row["left"]} vs {row["right"]} 尚缺 '
                        f'{row["declared_common_task_seeds"] - row["scored_pairs"]} 个有效任务对'
                        for row in comparisons if row["scored_pairs"] < row["declared_common_task_seeds"]],
            "limitations": ["边界仅取各批已声明的官方要求与成功工具目标；regex-log 为单一整体目标。",
                            "新增 subtask 状态未加入训练；各批任务、Seed 与实际评分数量单列。"],
            "scope": "task_start/phase/subtask/generation；只使用原任务要求与决策前成功工具目标；不含多 Agent 数量/角色/handoff。"}, episodes, details


def analyze_rq4(data, batches):
    effort_only = comparisons_for(data, batches, {"fixed_model_effort_only"})
    hierarchical = comparisons_for(data, batches, {"model_then_effort"})
    teacher_summary = comparisons_for(data, batches, {"teacher_summary"})
    information = comparisons_for(data, batches, {"information"})
    supervision = comparisons_for(data, batches, {"supervision"})
    training_runs, training_summary = [], []
    training_evaluations = []
    for run_id, training in data.get("training", {}).items():
        runs = training["runs"]
        training_summary.append({
            "source_batch": run_id, "recorded_attempts": len(runs),
            "new_successful_runs": sum(run.get("exit_code") == 0 for run in runs
                                       if not run.get("reused_full_group")),
            "failed_attempts": sum(run.get("exit_code") not in (None, 0) for run in runs),
            "reused_full_groups": sum(bool(run.get("reused_full_group")) for run in runs),
            "independent_joint_validation_rows": training["materials"]["independent_joint_validation_rows"],
            "source": str(BASE / run_id / "analysis/supervision_training.json"),
        })
        for run in runs:
            metrics = run.get("native_metrics", run)
            steps_field = "native_metrics.optimizer_steps" if "native_metrics" in run else "optimizer_steps"
            records_field = "train_items" if "train_items" in run else "records_seen"
            training_runs.append({
                "source_batch": run_id,
                **{key: run.get(key) for key in (
                    "family", "groups", "checkpoint", "parent_checkpoint", "training_material",
                    "exit_code", "reused_full_group", "requested_optimizer_updates", "requested_rows",
                    "independent_joint_validation_rows", "optimizer_steps_source", "source")},
                "actual_optimizer_steps": metrics.get("optimizer_steps"),
                "actual_optimizer_steps_field": steps_field if metrics.get("optimizer_steps") is not None else None,
                "actual_training_records": metrics.get(records_field),
                "actual_training_records_field": (
                    ("native_metrics." if "native_metrics" in run else "") + records_field
                    if metrics.get(records_field) is not None else None),
            })
        if run_id in batches:
            strategies = {strategy["id"]: strategy for strategy in data["configs"][run_id]["strategies"]}
            for strategy_id, strategy in strategies.items():
                records = [record for record in batches[run_id] if record["strategy_id"] == strategy_id]
                if not records:
                    continue
                status_counts = Counter(record["status"] for record in records)
                training_evaluations.append({
                    "source_batch": run_id, "strategy_id": strategy_id,
                    "family": strategy["checkpoint"]["family"],
                    "supervision_groups": strategy.get("supervision_groups"),
                    "checkpoint": strategy["checkpoint"]["path"],
                    "positions": len(records),
                    "task_ids": sorted({record["task_id"] for record in records}),
                    "seeds": sorted({record["seed"] for record in records}),
                    "status_counts": dict(status_counts),
                    "scored_positions": sum(record["reward"] in (0, 1) for record in records),
                    "independent_joint_validation_rows": training["materials"]["independent_joint_validation_rows"],
                    "source_csv": data["sources"][run_id]["per_episode"],
                })
    trained = {(run["source_batch"], run["family"], tuple(run["groups"])): run
               for run in training_runs if run["exit_code"] == 0 or run["reused_full_group"]}
    for row in supervision:
        strategy = next(s for s in data["configs"][row["source_batch"]]["strategies"]
                        if s["id"] == row["right"])
        row["supervision_groups"] = strategy["supervision_groups"]
        row["requested_optimizer_updates"] = data["configs"][row["source_batch"]]["training_selection"]["optimizer_updates"]
        for side, groups in (("left", ("S1", "S2", "S3")), ("right", tuple(row["supervision_groups"]))):
            run = trained[(row["source_batch"], strategy["checkpoint"]["family"], groups)]
            row[f"{side}_optimizer_steps"] = run["actual_optimizer_steps"]
            row[f"{side}_optimizer_steps_field"] = run["actual_optimizer_steps_field"]
            row[f"{side}_training_source"] = run["source"]
            row[f"{side}_reused_full_group"] = run["reused_full_group"]
        row["optimizer_updates"] = row["right_optimizer_steps"]
    information_seeds = sorted({seed for records in data["comparisons"].values()
                                for row in records if row["factor"] == "information"
                                for _, seed in row["scored_task_seeds"]})
    action_comparisons = comparisons_for(data, batches, {"joint_vs_model_only", "native_effort", "fixed_vs_router"})
    action_comparisons.extend(effort_only + hierarchical)
    return {"experiment_id": "RQ4_RECORDED_SYSTEMATIC_ABLATION",
            "table_4_information_ablation": information,
            "information_scored_seeds": information_seeds,
            "table_5_action_ablation": action_comparisons,
            "fixed_model_effort_only_comparisons": effort_only,
            "model_then_effort_comparisons": hierarchical,
            "teacher_summary_comparisons": teacher_summary,
            "table_8_supervision_ablation": supervision,
            "supervision_training": data.get("training", {}),
            "supervision_training_runs": training_runs,
            "supervision_training_summary": training_summary,
            "supervision_training_evaluations": training_evaluations,
            "table_11_checkpoint_comparison": comparisons_for(data, batches, {"training"}),
            "teacher_comparisons": comparisons_for(data, batches, {"teacher"}),
            "pending": [f'{row["source_batch"]}: {row["left"]} vs {row["right"]} 无有效配对'
                        for row in effort_only + hierarchical if not any(
                            other["left"] == row["left"] and other["right"] == row["right"]
                            and other["scored_pairs"] for other in effort_only + hierarchical)] +
                       ([] if any(row["scored_pairs"] for row in hierarchical) else ["Model→Effort 分层动作对照"]) +
                       ([] if any(row["scored_pairs"] for row in teacher_summary) else ["确定性摘要与独立教师短评的成对结果"]) +
                       ([] if len(information_seeds) > 1 else ["T/M/H单组的新增Seed复现"]) +
                       [f"{row['right']} 与完整S组尚缺 {row['declared_common_task_seeds'] - row['scored_pairs']} 个有效任务对"
                        for row in supervision if row["scored_pairs"] < row["declared_common_task_seeds"]] +
                       ([] if supervision else ["相同父权重和预算下，S1/S2/S3 独立及组合训练监督的任务级结果"]) +
                       ["供应商实收及 Router/工具/计算资源 USD"],
            "training_scope": "S组固定各架构父权重与seed42；requested字段仅为计划，实际更新及记录数取原训练日志或native_metrics，缺失保留为空。两模型完整组复用20261111-v9-rq4-joint权重，复用记录与新增训练、历史失败分列；kev_supervision_full在当前批的两题官方评测沿原记录统计。独立联合验证为0；官方任务评分另列，不计作训练验证。"}


def markdown_table(rows, columns):
    lines = ["| " + " | ".join(columns) + " |", "| " + " | ".join("---" for _ in columns) + " |"]
    for row in rows:
        values = []
        for column in columns:
            value = row.get(column)
            text = "" if value is None else f"{value:.8f}".rstrip("0").rstrip(".") if isinstance(value, float) else str(value)
            values.append(text.replace("|", "\\|").replace("\n", " "))
        lines.append("| " + " | ".join(values) + " |")
    return "\n".join(lines)


def export_results(root=ROOT, data=None, *, task_metadata=None):
    """Write research summaries from the same saved official episode records."""
    root = Path(root)
    data = load_batches(root) if data is None else data
    batches = normalize_batches(data)
    common = {"data_origin": "OFFICIAL_HARBOR_PUBLIC_CSV_AND_COMPARISONS",
              "status": "PARTIAL_RECORDED_RESULTS", "sources": source_summary(data, batches), "semantics": SEMANTICS}
    rq2 = analyze_rq2(data, batches)
    rq3, grain_episodes, grain_details = analyze_rq3(data, batches)
    rq4 = analyze_rq4(data, batches)
    results = {"rq2": {**common, **rq2}, "rq3": {**common, **rq3}, "rq4": {**common, **rq4}}
    write_json(root / OUTPUT / "rq2_data.json", results["rq2"])
    for name, rows in (("action_coverage", rq2["table_6_action_coverage"]),
                       ("fixed_action_outcomes", rq2["table_6_fixed_action_outcomes"]),
                       ("action_coverage_totals", rq2["action_coverage_totals"]),
                       ("request_return_identities", rq2["request_return_identities"]),
                       ("native_effort_comparisons", rq2["native_effort_comparisons"]),
                       ("model_pool_comparisons", rq2["model_pool_comparisons"]),
                       ("episode_measurements", rq2["episode_measurements"])):
        write_csv(root / OUTPUT / f"rq2_{name}.csv", rows)
    write_json(root / GRAIN_OUTPUT / "rq3_summary.json", results["rq3"])
    write_json(root / GRAIN_OUTPUT / "table7_decomposition.json", rq3["table7_decomposition_matrix"])
    write_json(root / GRAIN_OUTPUT / "fig6_decomposition.json", {**common, "series": rq3["table7_decomposition_matrix"]})
    write_json(root / GRAIN_OUTPUT / "subtask_boundary_pairs.json", rq3["subtask_boundary_pairs"])
    write_csv(root / GRAIN_OUTPUT / "subtask_boundary_observations.csv", rq3["subtask_boundary_observations"])
    for name, rows in (("table7_decomposition", rq3["table7_decomposition_matrix"]),
                       ("subtask_boundary_pairs", rq3["subtask_boundary_pairs"]),
                       ("subtask_boundary_observations", rq3["subtask_boundary_observations"]),
                       ("granularity_episodes", grain_episodes), ("paired_episodes", grain_details)):
        write_csv(root / GRAIN_OUTPUT / f"{name}.csv", rows)
    write_json(root / OUTPUT / "rq4_data.json", results["rq4"])
    for name, field in (("information", "table_4_information_ablation"), ("action", "table_5_action_ablation"),
                        ("training", "table_11_checkpoint_comparison"), ("teacher", "teacher_comparisons"),
                        ("supervision", "table_8_supervision_ablation")):
        write_csv(root / OUTPUT / f"rq4_{name}_comparisons.csv", rq4[field])
    pair_columns = ["source_batch", "source_comparison_record", "left", "right", "scored_pairs", "declared_common_task_seeds",
                    "left_reward_1", "right_reward_1", "reference_known_pairs",
                    "left_reference_known_pairs_usd", "right_reference_known_pairs_usd",
                    "left_router_wall_s_sum", "right_router_wall_s_sum"]
    source_table = markdown_table(common["sources"], ["run_id", "positions", "ended", "running", "not_started", "unavailable",
                                                        "valid_reward_1", "valid_reward_0", "missing_reward",
                                                        "per_episode_mtime"])
    for rq, path, tables in (
        ("rq2", OUTPUT / "rq2_review.md", [("费用与路由计量（已报告部分）", rq2["episode_measurements"],
            ["run_id", "generator_known_reference_usd_known_sum", "teacher_known_reference_usd_known_sum",
             "unknown_provider_cost_requests_known_sum", "reference_complete_positions", "router_wall_s_known_sum",
             "router_wall_s_reported_positions", "complete_cost_usd"]),
            ("登记动作汇总（逐批位置合计）", rq2["action_coverage_totals"],
             ["model", "native_effort", "generator_request_records", "returned_effort_matched",
              "returned_effort_different", "returned_effort_not_reported", "fixed_positions",
              "fixed_position_valid_1", "fixed_position_valid_0", "fixed_position_missing_reward"]),
            ("固定动作的官方评分与全部尝试参考费", rq2["table_6_fixed_action_outcomes"],
             ["run_id", "model", "native_effort", "positions", "scored_positions", "passed", "failed",
              "success_rate", "reference_complete_scored_positions", "passed_reference_complete",
              "all_attempts_reference_usd_on_complete_scored_positions",
              "mean_reference_usd_on_complete_scored_positions"]),
            ("逐批动作记录", rq2["table_6_action_coverage"],
            ["run_id", "model", "native_effort", "generator_request_records", "returned_effort_matched",
             "returned_effort_different", "returned_effort_not_reported", "fixed_position_valid_1", "fixed_position_valid_0", "fixed_position_missing_reward"]),
            ("K=1、K=2 与 K=3 模型池", rq2["model_pool_comparisons"],
             ["left_k", "right_k", "left_model_pool", "right_model_pool", *pair_columns])]),
        ("rq3", GRAIN_OUTPUT / "review.md", [
            ("同题同 seed 粒度比较", rq3["table7_decomposition_matrix"], pair_columns),
            ("真实子任务边界与决策前来源", rq3["subtask_boundary_observations"],
             ["source_batch", "task_id", "policy", "seed", "reward", "official_reward", "technical_fault",
              "subtask_boundary_status", "implemented_subtask_ids", "subtask_boundaries", "subtask_source",
              "router_call_count", "generation_count", "reference_cost_usd", "generator_known_reference_usd",
              "generator_requests", "provider_retry_count", "router_wall_s", "attempts_wall_s"]),
            ("真实子任务边界与整任务对照", rq3["subtask_boundary_pairs"],
             ["source_batch", "left", "right", "task_id", "seed", "valid_pair",
              "left_reward", "left_official_reward", "left_technical_fault", "left_reference_cost_usd",
              "left_router_wall_s", "left_generator_requests", "right_reward", "right_official_reward",
              "right_technical_fault", "right_reference_cost_usd", "right_router_wall_s", "right_generator_requests"]),
        ]),
        ("rq4", OUTPUT / "rq4_review.md", [("输入", rq4["table_4_information_ablation"], pair_columns),
            ("训练版本", rq4["table_11_checkpoint_comparison"], pair_columns),
            ("S1/S2/S3同父监督对照", rq4["table_8_supervision_ablation"],
             [*pair_columns, "requested_optimizer_updates", "left_optimizer_steps", "right_optimizer_steps",
              "left_optimizer_steps_field", "right_optimizer_steps_field", "left_training_source", "right_training_source"]),
            ("监督训练次数与独立验证", rq4["supervision_training_summary"],
             ["source_batch", "recorded_attempts", "new_successful_runs", "failed_attempts",
              "reused_full_groups", "independent_joint_validation_rows", "source"]),
            ("当前官方监督评测范围", rq4["supervision_training_evaluations"],
             ["source_batch", "strategy_id", "family", "supervision_groups", "checkpoint", "positions",
              "task_ids", "seeds", "status_counts", "scored_positions",
              "independent_joint_validation_rows", "source_csv"]),
            ("逐次训练证据（含历史失败与完整组复用）", rq4["supervision_training_runs"],
             ["source_batch", "family", "groups", "exit_code", "reused_full_group",
              "requested_optimizer_updates", "actual_optimizer_steps", "actual_optimizer_steps_field",
              "optimizer_steps_source", "requested_rows", "actual_training_records", "actual_training_records_field",
              "independent_joint_validation_rows", "checkpoint", "source"]),
            ("教师", rq4["teacher_comparisons"], pair_columns),
            ("固定模型的动态 Effort-only", rq4["fixed_model_effort_only_comparisons"], pair_columns),
            ("联合动作与 Model→Effort", rq4["model_then_effort_comparisons"], pair_columns),
            ("确定性摘要与教师短评", rq4["teacher_summary_comparisons"], pair_columns),
            ("联合动作与 Model-only", [row for row in rq4["table_5_action_ablation"] if row["factor"] == "joint_vs_model_only"], pair_columns)]),
    ):
        report = [f"# {rq.upper()} 真实公开结果", "", *SEMANTICS, "", "## 来源", "", source_table]
        for title, rows, columns in tables:
            report.extend(["", "## " + title, "", markdown_table(rows, columns)])
        if results[rq]["pending"]:
            report.extend(["", "## 尚无结果", "", *["- " + item for item in results[rq]["pending"]]])
        report.extend(["", "## 运行", "", "`PYTHONPATH=our-project/code/src python3 -m modelrouter.benchmark.research_results --root . --task-metadata our-project/results/benchmarks/rq5_task_metadata.json`", "",
                       "source_record 为 CSV 数据记录序号，source_comparison_record 为原 JSON 数组序号；合并行的全部原比较出处见 source_references。"])
        if rq == "rq2":
            report.extend(["", rq2["outcome_scope"], "", rq2["cost_scope"]])
        if rq == "rq4":
            report.extend(["", rq4["training_scope"]])
        write_text(root / path, "\n".join(report) + "\n")
    if task_metadata is not None:
        from .rq5_analysis import analyze_workloads
        rq5 = analyze_workloads(data["batches"], data["configs"], task_metadata, data["comparisons"],
                               official_subtasks=rq3["official_subtasks_by_task"])
        results["rq5"] = {**common, **rq5}
        write_json(root / OUTPUT / "rq5_data.json", results["rq5"], indent=None)
        write_csv(root / OUTPUT / "rq5_workload_comparisons.csv", rq5["table_9_workload_boundary"])
        interactions = rq5["policy_workload_interaction"]["comparisons"]
        write_csv(root / OUTPUT / "rq5_policy_workload_interactions.csv", interactions)
        replication = rq5["cross_seed_replication"]
        replication_columns = ["baseline", "router", "checkpoint_path", "task_id", "seeds",
                               "instruction_characters", "source_pair_count", "status"]
        write_csv(root / OUTPUT / "rq5_cross_seed_replication.csv",
                  [{key: row[key] for key in replication_columns} for row in replication["observations"]])
        direction_counts = Counter(row["status"] for row in replication["observations"])
        columns = ["source_run_id", "baseline", "router", "workload_field", "workload", "subset",
                   "scored_pairs", "baseline_passed", "router_passed", "reference_known_pairs",
                   "baseline_passed_reference_known", "router_passed_reference_known",
                   "baseline_reference_usd", "router_reference_usd"]
        headline = [row for row in rq5["table_9_workload_boundary"]
                    if row["workload_field"] == "category" and row["subset"] == "independent"
                    and row["baseline"] == "terra_high" and row["router"] == "kev_trained_off"]
        subtask_rows = [row for row in rq5["table_9_workload_boundary"]
                        if row["workload_field"] == "official_subtask_targets" and row["subset"] == "independent"
                        and row["baseline"] == "terra_high" and row["router"] == "kev_trained_off"]
        write_text(root / OUTPUT / "rq5_review.md", "\n".join([
            "# RQ5 官方任务属性与同题收益", "",
            "类别和难度取原Terminal-Bench 2.0 task.toml；任务规模按执行前指令字符数、原任务时限、声明CPU数和内存分别分层。时限和资源量取各批保存的官方任务配置。", "",
            "评分、费用分别采用原对照的有效同题同Seed集合与费用齐全子集；费用累计全部尝试。", "",
            "all含已有训练/选参暴露位置；independent只含原表标记独立于训练和选参的双方位置。", "",
            "跨Seed结果只采用同题、同策略、同权重路径和同官方版本的独立任务；各Seed的全部来源逐项保留。", "",
            "## 来源", "", source_table, "",
            "## 任务规模", "",
            markdown_table([{"field": field, "minimum": values[0], "maximum": values[-1],
                             "observed_values": len(values)}
                            for field, values in rq5["observed_size_values"].items()],
                           ["field", "minimum", "maximum", "observed_values"]), "",
            "## 跨Seed同题方向", "",
            f"共{replication['task_policy_groups']}个任务策略组；方向分布：" +
                "、".join(f"{key}={count}" for key, count in sorted(direction_counts.items())) + "。", "",
            "以下各组在所有观察Seed与来源中均未降低质量且全部尝试参考费用更低。", "",
            markdown_table(replication["observed_reference_gain_scope"],
                           ["baseline", "router", "task_id", "seeds", "category", "difficulty", "instruction_characters"]), "",
            "指令长度为这些任务的执行前观察值；连续长度阈值与完整现金收益字段仍为空。逐Seed胜负和费用见rq5_data.json，来源组索引见rq5_cross_seed_replication.csv。", "",
            "## Terra High与训练Kev OFF：独立任务类别", "", markdown_table(headline, columns), "",
            "## 策略与任务属性的交互", "",
            f"同批次、同固定策略和同Router的独立任务中，共{len(interactions)}组类别、难度或已知子任务结构之间的描述性对照。成功率交互为两层各自Router减固定策略的成功率差之差；费用交互采用各层费用齐全配对的每对参考费用差。", "",
            "逐层样本数、同题Seed集合和交互数值见rq5_policy_workload_interactions.csv；分层沿原官方属性。", "",
            "## 原任务子任务结构", "",
            "仅使用RQ3已逐项读取的官方任务要求；0表示已读取且没有内部子任务，其余未读取任务保持未知。下表沿用Terra High与训练Kev OFF，其余策略见rq5_workload_comparisons.csv。", "",
            markdown_table(subtask_rows, columns), "",
            "全部固定模型与Router的类别、难度及四种规模对照见rq5_workload_comparisons.csv；同题集合见JSON，原比较序号对应双方Trial和费用子集。", "",
            "成功率差的95%区间采用配对胜/负概率的Bonferroni Wilson区间；不按事后轨迹生成类别或边界。", "",
        ]) + "\n")
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--task-metadata", type=Path, help="Terminal-Bench 2.0 task.toml metadata for RQ5")
    args = parser.parse_args()
    metadata = json.loads(read_text(args.task_metadata)) if args.task_metadata is not None else None
    results = export_results(args.root, task_metadata=metadata)
    print(json.dumps({rq: {"status": result["status"], "source_positions": sum(row["positions"] for row in result["sources"])}
                      for rq, result in results.items()}, ensure_ascii=False))


if __name__ == "__main__":
    main()
