"""Shared filesystem, GPU, and matrix-materialization operations for training queues."""
import argparse
import json
import os
import subprocess
import sys
import tempfile
import time
import uuid
from pathlib import Path
from typing import Any, Dict, List, Tuple

_WORKSPACE_ROOT = str(Path(__file__).resolve().parents[6])
_SRC_ROOT = str(Path(__file__).resolve().parents[3])
for _path in (_WORKSPACE_ROOT, _SRC_ROOT):
    if _path not in sys.path:
        sys.path.insert(0, _path)


def _now_iso() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

def _write_json(path: Path, data: Any) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf8")
    tmp.replace(path)

def run_with_gpu_scheduler(argv: List[str], cwd: Path, task_label: str) -> int:
    services = Path.home() / "ai-serving" / "services"
    if str(services) not in sys.path:
        sys.path.insert(0, str(services))
    import gpu_scheduler

    budget_mib = 12 * 1024
    client = gpu_scheduler.Client()
    owner_id = f"laya-training:{os.getpid()}:{uuid.uuid4()}"
    task_id = f"{owner_id}:{task_label}"
    client.register(owner_id, "Laya 421M", pid=os.getpid(), gpu_index=0,
                    minimum_mib=budget_mib, preferred_mib=budget_mib)
    lease = None
    process = None
    outcome = "failed"
    error = None
    try:
        lease = client.acquire(task_id, owner_id, "Laya 421M", budget_mib,
                               budget_mib, requested_mib=budget_mib,
                               mode="elastic", scope="incremental",
                               priority_class="offline", gpu_index=0)
        env = os.environ.copy()
        env["GPU_SCHEDULER_APPROVED_MIB"] = str(lease["approved_mib"])
        process = subprocess.Popen(argv, cwd=str(cwd), env=env, start_new_session=True)
        try:
            client.attach_worker(task_id, process.pid)
        except Exception:
            if process.poll() is None:
                process.terminate()
                process.wait()
            raise
        return_code = process.wait()
        outcome = "completed" if return_code == 0 else "failed"
        error = None if return_code == 0 else f"exit {return_code}"
        return return_code
    except BaseException as exc:
        error = f"{type(exc).__name__}: {exc}"
        raise
    finally:
        if lease is not None:
            client.release(task_id, outcome=outcome, error=error, gpu_index=0)
        client.unregister(owner_id)


def materialize_plan_on_demand(
    project_root: Path,
    out_root: Path,
    manifest: Dict[str, Any],
    manifest_path: Path,
    run_id: str,
) -> bool:
    """Materialize an eligible unmaterialized plan using `router_data/batch_prep.py`."""
    plans = manifest.get("plans") or {}
    spec = plans.get(run_id)
    if not spec:
        return False
    base_id = spec.get("base_run_id") or (run_id[3:] if run_id.startswith("P0_") else run_id)
    p0_id = run_id if run_id.startswith("P0_") else f"P0_{base_id}"

    data_dir = out_root / "data" / p0_id
    groups = list(spec.get("groups") or spec.get("supervision_classes") or [])
    if all((data_dir / "train" / f"{g}.jsonl").is_file() for g in groups):
        return True

    if str(project_root) not in sys.path:
        sys.path.insert(0, str(project_root))
    from router_data.batch_prep import prepare_full_matrix

    graded_root = project_root / "runs" / "MR-ALLDATA-PREP-20261011" / "quality_grading_v2_1"
    if not graded_root.is_dir():
        return False
    generation = manifest.get("generation") or {}
    materialization_started = time.monotonic()
    # Stage only new data; the existing preparation function writes a complete matrix.
    # Keep its temporary metadata away from the current plans and completed-run material.
    with tempfile.TemporaryDirectory(prefix="_matrix_prep_", dir=out_root) as prep_dir:
        prepared = prepare_full_matrix(argparse.Namespace(
            all_data_out_dir=str(graded_root.parent),
            cleaned_root=str(project_root / "data" / "公开数据" / "清洗数据"),
            matrix_out_dir=prep_dir,
            matrix_run_prefix="P0_",
            matrix_run_ids=base_id,
            matrix_source_manifest=str(manifest_path),
            matrix_pool_limit=int(generation.get("pool_limit", 6000)),
            matrix_max_items=int(generation.get("max_items_per_class", 4096)),
        ))
        materialized_spec = prepared["plans"][p0_id]
        if not materialized_spec.get("materialized"):
            return False
        materialized_spec.setdefault("materialization_audit", {})["materialization_seconds"] = time.monotonic() - materialization_started
        data_dir.parent.mkdir(parents=True, exist_ok=True)
        (Path(prep_dir) / "data" / p0_id).rename(data_dir)
        plans[run_id] = materialized_spec
        manifest.setdefault("materialized", {})[run_id] = prepared["materialized"][p0_id]
        manifest.setdefault("materialization_audit", {})[run_id] = prepared["materialization_audit"][p0_id]
        manifest.setdefault("aggregate", {})["materialized_runs"] = len(manifest["materialized"])
        _write_json(manifest_path, manifest)
    return True

