"""Stratify existing official task pairs by their upstream task metadata."""
from __future__ import annotations

from collections import defaultdict
from decimal import Decimal
from itertools import combinations, product
from math import sqrt


def analyze_workloads(batches, configs, task_metadata, comparisons_by_run, *, official_subtasks):
    """Keep scored pairs, known reference costs and complete cash costs separate."""
    def number(row, key):
        value = row.get(key)
        return Decimal(str(value)) if value not in (None, "") else None

    def flag(row, key):
        return row.get(key) in (True, "True", "true")

    def interval(successes, total):
        # Simultaneous 95% bounds for the paired win and loss probabilities.
        z = 2.241402727604947
        p, denominator = successes / total, 1 + z * z / total
        center = (p + z * z / (2 * total)) / denominator
        spread = z * sqrt(p * (1 - p) / total + z * z / (4 * total * total)) / denominator
        return max(0, center - spread), min(1, center + spread)

    tasks = task_metadata["tasks"]
    strategies = {run: {row["id"]: row for row in config["strategies"]}
                  for run, config in configs.items()}
    definitions = {run: {row["task_id"]: row for row in config["tasks"]}
                   for run, config in configs.items()}
    table, seen, repeated = [], set(), defaultdict(dict)
    for source, comparisons in comparisons_by_run.items():
        for record, comparison in enumerate(comparisons, 1):
            if comparison["factor"] != "fixed_vs_router":
                continue
            sides = []
            for side in ("left", "right"):
                records = defaultdict(list)
                for run in comparison[f"{side}_run_ids"]:
                    for position, row in enumerate(batches[run], 1):
                        if row["strategy_id"] == comparison[side]:
                            records[(row["task_id"], int(row["seed"]))].append((run, position, row))
                sides.append(records)
            identity = (comparison["left"], comparison["right"],
                        tuple(sorted(comparison["left_run_ids"])),
                        tuple(sorted(comparison["right_run_ids"])),
                        tuple(sorted(map(tuple, comparison["scored_task_seeds"]))),
                        tuple(sorted(map(tuple, comparison["reference_known_task_seeds"]))))
            duplicate = identity in seen
            seen.add(identity)
            groups = defaultdict(list)
            for task, seed in comparison["scored_task_seeds"]:
                key = (task, seed)
                for a, b in product(*(side[key] for side in sides)):
                    left, right = a[2], b[2]
                    if not all(number(row, "reward") in (0, 1)
                               and flag(row, "effort_comparison_eligible")
                               and not flag(row, "verifier_dependency_failure") for row in (left, right)):
                        continue
                    independent = all(flag(row, "independent_of_training_and_selection")
                                      for row in (left, right))
                    definition = definitions[a[0]][task]
                    dimensions = {**{field: tasks[task][field] for field in
                                     ("category", "difficulty", "instruction_characters")},
                                  "agent_timeout_sec": definition["agent"]["timeout_sec"],
                                  "environment_cpus": definition["environment"]["cpus"],
                                  "environment_memory": definition["environment"]["memory"]}
                    if task in official_subtasks:
                        dimensions["official_subtask_targets"] = len(official_subtasks[task])
                    for field, label in dimensions.items():
                        groups[(a[0], b[0], field, label, "all")].append((key, left, right))
                        if independent:
                            groups[(a[0], b[0], field, label, "independent")].append((key, left, right))
                    commit = configs[a[0]]["dataset_commit"]
                    if not (independent and strategies[a[0]][comparison["left"]]["stage"] == "fixed"
                            and strategies[b[0]][comparison["right"]]["stage"] == "router"
                            and right["checkpoint_path"]
                            and commit == configs[b[0]]["dataset_commit"]
                            and all(row["official_status"] == "OFFICIAL_ARTIFACT_VERIFIED"
                                    and row["benchmark_commit"] == commit for row in (left, right))):
                        continue
                    condition = (comparison["left"], comparison["right"],
                                 right["checkpoint_path"], commit, task)
                    origin = (a[0], a[1], b[0], b[1])
                    observations = repeated[condition]
                    if origin not in observations:
                        baseline_cost, router_cost = (number(row, "reference_cost_usd") for row in (left, right))
                        difference = int(number(right, "reward") - number(left, "reward"))
                        observations[origin] = {
                            "seed": seed, "baseline_source_batch": a[0], "baseline_source_record": a[1],
                            "router_source_batch": b[0], "router_source_record": b[1],
                            "baseline_reward": int(number(left, "reward")),
                            "router_reward": int(number(right, "reward")), "quality_difference": difference,
                            "quality_outcome": {1: "ROUTER_WIN", 0: "TIE", -1: "BASELINE_WIN"}[difference],
                            "baseline_reference_usd": float(baseline_cost) if baseline_cost is not None else None,
                            "router_reference_usd": float(router_cost) if router_cost is not None else None,
                            "reference_cost_lower": (router_cost < baseline_cost
                                                     if baseline_cost is not None and router_cost is not None else None),
                            "source_references": [],
                        }
                    observations[origin]["source_references"].append(
                        {"source_batch": source, "source_comparison_record": record})
            if duplicate:
                continue
            for (left_run, right_run, field, label, subset), pairs in sorted(groups.items()):
                differences = [int(number(b, "reward") - number(a, "reward"))
                               for _, a, b in pairs]
                wins, losses = differences.count(1), differences.count(-1)
                lower_win, upper_win = interval(wins, len(pairs))
                lower_loss, upper_loss = interval(losses, len(pairs))
                paid = [(key, a, b) for key, a, b in pairs
                        if all(number(row, "reference_cost_usd") is not None for row in (a, b))]
                def total(rows, side, column):
                    values = [number(pair[side], column) for pair in rows]
                    return (float(sum(values, Decimal(0)))
                            if values and all(v is not None for v in values) else None)
                row = {
                    "source_run_id": source, "source_comparison_record": record,
                    "baseline_source_batch": left_run, "router_source_batch": right_run,
                    "baseline": comparison["left"],
                    "router": comparison["right"], "workload_field": field,
                    "workload": label, "subset": subset, "scored_pairs": len(pairs),
                    "task_seeds": [list(key) for key, _, _ in pairs],
                    "baseline_passed": sum(number(a, "reward") == 1 for _, a, _ in pairs),
                    "router_passed": sum(number(b, "reward") == 1 for _, _, b in pairs),
                    "router_only_passed": wins, "baseline_only_passed": losses,
                    "success_rate_difference": sum(differences) / len(pairs),
                    "success_rate_difference_ci95": [lower_win - upper_loss,
                                                       upper_win - lower_loss],
                    "reference_known_pairs": len(paid),
                    "baseline_passed_reference_known": sum(number(a, "reward") == 1 for _, a, _ in paid),
                    "router_passed_reference_known": sum(number(b, "reward") == 1 for _, _, b in paid),
                    "baseline_reference_usd": total(paid, 1, "reference_cost_usd"),
                    "router_reference_usd": total(paid, 2, "reference_cost_usd"),
                    "baseline_complete_cash_usd": total(pairs, 1, "complete_cost_usd"),
                    "router_complete_cash_usd": total(pairs, 2, "complete_cost_usd"),
                }
                for side, index in (("baseline", 1), ("router", 2)):
                    for column in ("router_wall_s", "episode_wall_s", "attempts_wall_s"):
                        row[f"{side}_{column}"] = total(pairs, index, column)
                table.append(row)

    def direction(observations):
        unknown = any(row["reference_cost_lower"] is None for row in observations)
        outcomes = {(row["quality_difference"] >= 0, row["reference_cost_lower"])
                    for row in observations if row["reference_cost_lower"] is not None}
        gain = not unknown and outcomes == {(True, True)}
        return {"quality_nondecreasing_reference_cost_lower": gain,
                "reference_cost_unknown": unknown, "direction_inconsistent": len(outcomes) > 1,
                "status": ("QUALITY_NONDECREASING_REFERENCE_COST_LOWER" if gain else
                           "REFERENCE_COST_UNKNOWN" if unknown else
                           "DIRECTION_INCONSISTENT" if len(outcomes) > 1 else "NO_REFERENCE_GAIN")}

    replication = []
    for (baseline, router, checkpoint, commit, task), observations in sorted(repeated.items()):
        seeds = defaultdict(list)
        for _, observation in sorted(observations.items()):
            seeds[observation["seed"]].append(observation)
        if len(seeds) < 2:
            continue
        replication.append({
            "baseline": baseline, "router": router, "checkpoint_path": checkpoint,
            "dataset_commit": commit, "task_id": task,
            **{field: tasks[task][field] for field in ("category", "difficulty", "instruction_characters")},
            "seeds": sorted(seeds), "source_pair_count": len(observations),
            "per_seed": [{"seed": seed, **direction(rows), "sources": rows}
                         for seed, rows in sorted(seeds.items())],
            **direction(list(observations.values())),
        })
    gains = [row for row in replication if row["quality_nondecreasing_reference_cost_lower"]]
    strata = defaultdict(list)
    for number, row in enumerate(table, 1):
        if row["subset"] == "independent" and row["workload_field"] in ("category", "difficulty", "official_subtask_targets"):
            strata[tuple(row[key] for key in ("source_run_id", "source_comparison_record", "baseline_source_batch", "router_source_batch",
                                              "baseline", "router", "workload_field"))].append((number, row))
    interactions = []
    for identity, rows in sorted(strata.items()):
        for (left_number, left), (right_number, right) in combinations(sorted(rows, key=lambda item: str(item[1]["workload"])), 2):
            def reference_difference(row):
                count = row["reference_known_pairs"]
                return ((row["router_reference_usd"] - row["baseline_reference_usd"]) / count
                        if count else None)
            a, b = reference_difference(left), reference_difference(right)
            interactions.append({
                **dict(zip(("source_run_id", "source_comparison_record", "baseline_source_batch", "router_source_batch", "baseline", "router", "workload_field"), identity)),
                "left_workload": left["workload"], "right_workload": right["workload"],
                "left_scored_pairs": left["scored_pairs"], "right_scored_pairs": right["scored_pairs"],
                "left_workload_record": left_number, "right_workload_record": right_number,
                "left_success_rate_difference": left["success_rate_difference"],
                "right_success_rate_difference": right["success_rate_difference"],
                "success_rate_interaction": left["success_rate_difference"] - right["success_rate_difference"],
                "left_reference_known_pairs": left["reference_known_pairs"],
                "right_reference_known_pairs": right["reference_known_pairs"],
                "left_reference_difference_per_pair_usd": a, "right_reference_difference_per_pair_usd": b,
                "reference_cost_interaction_usd": a - b if a is not None and b is not None else None,
            })
    return {
        "experiment_id": "RQ5_WORKLOAD_APPLICABILITY_BOUNDARY",
        "data_origin": "OFFICIAL_HARBOR_PAIRED_RESULTS",
        "analysis_design": "DESCRIPTIVE_STRATIFICATION_OF_EXISTING_RUNS",
        "workload_source": "UPSTREAM_TERMINAL_BENCH_2_0_TASK_TOML_METADATA",
        "size_measure": "UPSTREAM_INSTRUCTION_MD_CHARACTERS_BEFORE_EXECUTION",
        "additional_size_measures": {
            "agent_timeout_sec": "OFFICIAL_TASK_AGENT_TIME_ALLOWANCE_SECONDS",
            "environment_cpus": "OFFICIAL_TASK_DECLARED_CPU_COUNT",
            "environment_memory": "OFFICIAL_TASK_DECLARED_MEMORY",
            "source": "SAVED_BATCH_CONFIG_TASK_DEFINITIONS; DECLARED_BEFORE_EXECUTION",
        },
        "size_grouping": "EXACT_DECLARED_VALUES; NO_FITTED_THRESHOLD",
        "subtask_structure": {
            "source": "RQ3_OFFICIAL_INSTRUCTION_TARGETS; NO_TRAJECTORY_DERIVED_COUNTS",
            "task_targets": official_subtasks,
            "unknown_tasks": sorted(set(tasks) - set(official_subtasks)),
            "zero_semantics": "REVIEWED_SINGLE_WHOLE_TASK_TARGET_WITHOUT_INTERNAL_SUBTASKS",
            "comparison_records": sum(row["workload_field"] == "official_subtask_targets" for row in table),
        },
        "observed_size_values": {
            field: sorted({row["workload"] for row in table if row["workload_field"] == field})
            for field in ("instruction_characters", "agent_timeout_sec", "environment_cpus", "environment_memory")
        },
        "workload_grouping_preregistered": False,
        "paired_interval_method": "BONFERRONI_WILSON_WIN_LOSS_MARGINALS_Z_2_2414027276",
        "task_metadata_source": "our-project/results/benchmarks/rq5_task_metadata.json",
        "task_metadata_provenance": task_metadata["provenance"],
        "benchmark_commits": sorted({config["dataset_commit"] for config in configs.values()}),
        "table_9_workload_boundary": table,
        "policy_workload_interaction": {
            "analysis": "DESCRIPTIVE_DIFFERENCE_OF_ROUTER_MINUS_FIXED_CONTRASTS_BETWEEN_WORKLOAD_STRATA",
            "scope": "INDEPENDENT_SCORED_PAIRS; SAME_SOURCE_BATCHES_AND_POLICIES; OBSERVED_CATEGORY_DIFFICULTY_AND_KNOWN_OFFICIAL_SUBTASK_TARGETS",
            "cost_scope": "ALL_ATTEMPTS_REFERENCE_COST_PER_KNOWN_PAIR; UNKNOWN_IS_NULL",
            "comparisons": interactions,
        },
        "cross_seed_replication": {
            "scope": "INDEPENDENT_OFFICIAL_SAME_TASK_POLICY_CHECKPOINT_DATASET_AT_LEAST_TWO_SEEDS",
            "cost_scope": "ALL_ATTEMPTS_REFERENCE_COST; UNKNOWN_IS_NULL; NOT_COMPLETE_CASH_COST",
            "source_handling": "ALL_DECLARED_SOURCE_PAIRS; NO_POOLING_OR_SOURCE_WEIGHTING",
            "direction_rule": "ALL_SOURCES_IN_EVERY_SEED; MIXED_QUALITY_NONDECREASE_OR_COST_LOWER_IS_INCONSISTENT",
            "task_policy_groups": len(replication), "observations": replication,
            "consistent_reference_gain_groups": len(gains),
            "observed_reference_gain_scope": [
                {key: row[key] for key in ("baseline", "router", "checkpoint_path", "dataset_commit",
                                           "task_id", "seeds", "category", "difficulty", "instruction_characters")}
                for row in gains],
        },
        "fig_8_phase_diagram": {"table": "table_9_workload_boundary", "gain_boundary": None,
                                "boundary_status": ("CROSS_SEED_REFERENCE_GAIN_OBSERVED_NO_FITTED_BOUNDARY" if gains else
                                                    "NO_CONSISTENT_CROSS_SEED_REFERENCE_GAIN" if replication else
                                                    "NO_ELIGIBLE_CROSS_SEED_PAIRS")},
    }
