#!/usr/bin/env python3
"""Isolated behaviour test for the checkpoint safety patch.

Loads the two patched functions directly from source (AST extraction) and exercises
them with stub managers, so no torch/transformers/CUDA import is required.
"""
import ast, sys, types, json

SRC = sys.argv[1] if len(sys.argv) > 1 else "checkpoint_disk.py"
src = open(SRC, encoding="utf-8").read()
tree = ast.parse(src)
wanted = {"is_mandatory_checkpoint", "pre_run_disk_check"}
funcs = {}
for node in tree.body:
    if isinstance(node, ast.FunctionDef) and node.name in wanted:
        funcs[node.name] = ast.get_source_segment(src, node)

assert wanted.issubset(funcs), f"missing: {wanted - set(funcs)}"

ns = {"List": list, "Dict": dict, "Optional": object, "Tuple": tuple, "Any": object, "Set": set,
      "GIB": 1024 ** 3, "OLD_CORE_CHECKPOINT_IDS": {"P0_B03_C01_QB_PB-e02"},
      "_rankable_node": lambda n: True, "shutil": __import__("shutil"),
      "json": __import__("json"), "os": __import__("os"), "time": __import__("time"),
      "ESTIMATED_RUN_PEAK_TEMP_BYTES": 2 * 846196824,
      "_now_iso": lambda: "2026-12-03T00:00:00+08:00",
      "DiskBudgetExceededError": type("DiskBudgetExceededError", (Exception,), {})}
for name, code in funcs.items():
    exec(compile("from __future__ import annotations\n" + code, f"<{name}>", "exec"), ns)
is_mandatory_checkpoint = ns["is_mandatory_checkpoint"]
pre_run_disk_check = ns["pre_run_disk_check"]

results = []
def check(name, cond, detail=""):
    results.append((name, bool(cond), detail))
    print(("PASS " if cond else "FAIL ") + name + (f"  [{detail}]" if detail else ""))

class FakeManager:
    def __init__(self, free_pct=12.7, serving_pinned=None):
        self.active_budget_bytes = 120 * 1024 ** 3
        self.stop_free_pct = 20.0
        self.stop_free_bytes = 200 * 1024 ** 3
        self.warn_free_pct = 25.0
        self.warn_free_bytes = 300 * 1024 ** 3
        self.serving_pinned = serving_pinned or {"F05-e01"}
        self.benchmark_pinned = {"V9-K3-GLM-LAYA-20261111"}
        self.cleanup_calls = []
    def disk_status(self, simulated_statvfs=None):
        total = 3778190245888
        avail = int(total * self.free_pct / 100) if hasattr(self, "free_pct") else int(total * 0.127)
        return {"root_total_bytes": total, "root_avail_bytes": avail,
                "root_avail_pct": round(avail / total * 100, 2),
                "stop_triggered": (avail / total * 100) < self.stop_free_pct,
                "active_weights_bytes": 0,
                "breakdown_bytes": {"retained_best_bytes": 0, "pinned_parent_bytes": 0,
                                    "temp_recovery_bytes": 0, "best_bytes": 0,
                                    "pinned_bytes": 0, "active_bytes": 0}}
    def two_phase_cleanup(self, manifest=None, allow_legacy_cleanup=False, dry_run=False):
        self.cleanup_calls.append(dry_run)
        return {"phase2_freed_bytes": 0, "dry_run": dry_run, "deleted_count": 0}

# 1. serving weight is always protected
m = FakeManager()
ok, reason = is_mandatory_checkpoint(m, "F05-e01", {"retention_pool": "PRUNED_LOW_SCORE"}, None, None, "completed")
check("serving weight protected despite PRUNED label", ok and reason == "protected_serving_weight", reason)

# 2. formal benchmark entity protected
ok, reason = is_mandatory_checkpoint(m, "V9-K3-GLM-LAYA-20261111", {}, None, None, "completed")
check("benchmark entity protected", ok and reason == "protected_formal_benchmark_weight", reason)

# 3. old-core still protected
ok, reason = is_mandatory_checkpoint(m, "P0_B03_C01_QB_PB-e02", {}, None, None, "completed")
check("old core pool protected", ok and reason == "protected_old_core_pool", reason)

# 4. low disk: cleanup must be dry-run only
m2 = FakeManager()
try:
    res = pre_run_disk_check(m2, "F99", manifest={}, simulated_statvfs=None,
                             estimated_peak_bytes=2 * 846196824)
except Exception as e:
    payload = str(e)
    try:
        res = json.loads(payload)
    except Exception:
        res = {"raw": payload}
check("cleanup invoked in dry_run mode only", all(m2.cleanup_calls) and len(m2.cleanup_calls) >= 1,
      f"dry_run_flags={m2.cleanup_calls}")
check("run not allowed under 12.7% free",
      res.get("allowed_to_start") is False or res.get("allowed") is False, str(res.get("status")))
check("status requires explicit confirmation",
      "REQUIRES_CONFIRMATION" in str(res.get("status")), str(res.get("status")))

# 5. no dry_run=False anywhere in the two functions
check("no dry_run=False in patched functions", "dry_run=False" not in funcs["pre_run_disk_check"])

failed = [r for r in results if not r[1]]
print(json.dumps({"total": len(results), "failed": len(failed),
                  "result": "PASS" if not failed else "FAIL"}, ensure_ascii=False))
sys.exit(0 if not failed else 1)
