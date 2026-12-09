"""Stratify existing official task pairs by their upstream task metadata."""
from __future__ import annotations

from collections import defaultdict
from decimal import Decimal
from math import sqrt


def analyze_workloads(batches, configs, task_metadata, comparisons_by_run):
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
    table, seen = [], set()
    for source, comparisons in comparisons_by_run.items():
        for record, comparison in enumerate(comparisons, 1):
            if comparison["factor"] != "fixed_vs_router":
                continue
            sides = []
            for side in ("left", "right"):
                records = {}
                for run in comparison[f"{side}_run_ids"]:
                    for row in batches[run]:
                        if row["strategy_id"] == comparison[side]:
                            records[(row["task_id"], int(row["seed"]))] = row
                sides.append(records)
            identity = (comparison["left"], comparison["right"],
                        tuple(sorted(comparison["left_run_ids"])),
                        tuple(sorted(comparison["right_run_ids"])),
                        tuple(sorted(map(tuple, comparison["scored_task_seeds"]))),
                        tuple(sorted(map(tuple, comparison["reference_known_task_seeds"]))))
            if identity in seen:
                continue
            seen.add(identity)
            known = {tuple(key) for key in comparison["reference_known_task_seeds"]}
            groups = defaultdict(list)
            for task, seed in comparison["scored_task_seeds"]:
                key = (task, seed)
                left, right = (side[key] for side in sides)
                for field in ("category", "difficulty", "instruction_characters"):
                    label = tasks[task][field]
                    independent = all(flag(row, "independent_of_training_and_selection")
                                      for row in (left, right))
                    groups[(field, label, "all")].append((key, left, right))
                    if independent:
                        groups[(field, label, "independent")].append((key, left, right))
            for (field, label, subset), pairs in sorted(groups.items()):
                differences = [int(number(b, "reward") - number(a, "reward"))
                               for _, a, b in pairs]
                wins, losses = differences.count(1), differences.count(-1)
                lower_win, upper_win = interval(wins, len(pairs))
                lower_loss, upper_loss = interval(losses, len(pairs))
                paid = [(key, a, b) for key, a, b in pairs if key in known]
                def total(rows, side, column):
                    values = [number(pair[side], column) for pair in rows]
                    return (float(sum(values, Decimal(0)))
                            if values and all(v is not None for v in values) else None)
                row = {
                    "source_run_id": source, "source_comparison_record": record,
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
    return {
        "experiment_id": "RQ5_WORKLOAD_APPLICABILITY_BOUNDARY",
        "data_origin": "OFFICIAL_HARBOR_PAIRED_RESULTS",
        "analysis_design": "DESCRIPTIVE_STRATIFICATION_OF_EXISTING_RUNS",
        "workload_source": "UPSTREAM_TERMINAL_BENCH_2_0_TASK_TOML_METADATA",
        "size_measure": "UPSTREAM_INSTRUCTION_MD_CHARACTERS_BEFORE_EXECUTION",
        "size_grouping": "EXACT_OBSERVED_LENGTH; NO_FITTED_THRESHOLD",
        "workload_grouping_preregistered": False,
        "paired_interval_method": "BONFERRONI_WILSON_WIN_LOSS_MARGINALS_Z_2_2414027276",
        "task_metadata_source": "our-project/results/benchmarks/rq5_task_metadata.json",
        "task_metadata_provenance": task_metadata["provenance"],
        "benchmark_commits": sorted({config["dataset_commit"] for config in configs.values()}),
        "table_9_workload_boundary": table,
        "fig_8_phase_diagram": {"table": "table_9_workload_boundary", "gain_boundary": None,
                                "boundary_status": "NOT_ESTIMATED"},
    }
