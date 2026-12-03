"""Docker image / container lifecycle management for the ModelRouter benchmark.

The upstream Harbor runner only issues ``docker compose down --rmi local`` when a
trial ends.  ``--rmi local`` skips every image that carries an explicit tag, which
is exactly the case for both the official Terminal-Bench images
(``alexgshaw/<task>:20251031``) and our self-built ones
(``modelrouter-v9-*``).  As a result images accumulate forever while the container
count returns to zero.

This module adds the missing half of the lifecycle:

* a **lease** registry so a task that is running (or about to run) pins the images
  it needs;
* a **mutex** so garbage collection can never race with a task that is preparing
  its environment;
* an **ownership** ledger that attributes newly appeared images to the unit that
  produced them;
* **evidence** capture for self-built images before they are ever considered for
  deletion;
* a narrowly scoped collector that only removes images it can prove are idle and
  re-obtainable.  It never calls ``docker system prune`` and never touches
  images it does not own.

Everything is fail-open: any error is logged and the benchmark continues.
"""

from __future__ import annotations

import argparse
import fcntl
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Set

try:  # Python 3.11+
    import tomllib
except ModuleNotFoundError:  # pragma: no cover - the benchmark venv is 3.12
    tomllib = None  # type: ignore[assignment]

ROOT = Path(__file__).resolve().parents[5]
STATE = ROOT / ".runtime" / "docker-lifecycle"
LEASES = STATE / "leases"
EVIDENCE = STATE / "evidence"
EVENTS = STATE / "events.jsonl"
OWNERS = STATE / "owners.json"
QUEUED = STATE / "queued"
LOCK = STATE / "gc.lock"

# Images that come from a public registry and can be pulled again on demand.
PUBLIC_PREFIXES = (
    "alexgshaw/",
    "swerebenchv2/",
    "swebench/",
    "ghcr.io/",
    "docker.io/",
    "library/",
)
PUBLIC_EXACT = {
    "ubuntu", "alpine", "debian", "busybox", "node", "python", "golang",
    "rust", "eclipse-temurin", "maven", "gradle", "postgres", "redis",
    "mysql", "nginx", "openjdk",
}

DEFAULT_MIN_AGE = 30 * 60          # never collect an image younger than this
DEFAULT_CONTAINER_AGE = 10 * 60    # exited containers are swept after this
LEASE_TTL = 12 * 3600              # hard ceiling; liveness is primarily pid based


# --------------------------------------------------------------------------- #
# small helpers
# --------------------------------------------------------------------------- #
def _now() -> float:
    return time.time()


def _ensure_state() -> None:
    for path in (STATE, LEASES, EVIDENCE, QUEUED):
        path.mkdir(parents=True, exist_ok=True)


def _atomic_write(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + f".tmp{os.getpid()}")
    tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=1, sort_keys=True))
    os.replace(tmp, path)


def _read_json(path: Path, default: Any = None) -> Any:
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return default


def _event(kind: str, **data: Any) -> None:
    try:
        _ensure_state()
        with EVENTS.open("a", encoding="utf-8") as stream:
            stream.write(json.dumps({"ts": _now(), "event": kind, **data},
                                    ensure_ascii=False) + "\n")
    except OSError:
        pass


def _pid_alive(pid: int) -> bool:
    if pid <= 0:
        return False
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def _proc_start(pid: int) -> Optional[str]:
    """Field 22 of /proc/<pid>/stat, used to survive pid reuse."""
    try:
        raw = Path(f"/proc/{pid}/stat").read_text()
    except OSError:
        return None
    try:
        tail = raw[raw.rindex(")") + 2:].split()
        return tail[19]
    except (ValueError, IndexError):
        return None


def docker_host() -> Optional[str]:
    host = os.environ.get("DOCKER_HOST")
    if host:
        return host
    config = _read_json(ROOT / ".runtime" / "runtime.json", {}) or {}
    host = config.get("docker_host")
    if host:
        return host
    sock = ROOT / ".runtime" / "docker-vm" / "docker.sock"
    if sock.exists():
        return f"unix://{sock}"
    return None


# --------------------------------------------------------------------------- #
# docker CLI wrapper
# --------------------------------------------------------------------------- #
class Docker:
    def __init__(self, host: Optional[str] = None) -> None:
        self.host = host or docker_host()
        self.env = dict(os.environ)
        if self.host:
            self.env["DOCKER_HOST"] = self.host
        self._daemon: Optional[str] = None

    def run(self, args: Sequence[str], timeout: int = 180) -> subprocess.CompletedProcess:
        return subprocess.run(["docker", *args], env=self.env, text=True,
                              capture_output=True, timeout=timeout)

    def ok(self, args: Sequence[str], timeout: int = 180) -> Optional[str]:
        try:
            proc = self.run(args, timeout=timeout)
        except (OSError, subprocess.SubprocessError):
            return None
        return proc.stdout if proc.returncode == 0 else None

    @property
    def daemon(self) -> str:
        if self._daemon is None:
            out = self.ok(["info", "--format", "{{.ID}}"], timeout=60) or ""
            self._daemon = out.strip() or (self.host or "default")
        return self._daemon

    # -- inventory ---------------------------------------------------------
    def images(self) -> List[Dict[str, Any]]:
        out = self.ok(["images", "-a", "--no-trunc",
                       "--format", "{{.ID}}\t{{.Repository}}\t{{.Tag}}\t{{.CreatedAt}}"])
        rows: List[Dict[str, Any]] = []
        for line in (out or "").splitlines():
            parts = line.split("\t")
            if len(parts) != 4:
                continue
            image_id, repo, tag, created = parts
            rows.append({
                "id": image_id,
                "repo": repo,
                "tag": tag,
                "ref": None if repo == "<none>" else f"{repo}:{tag}",
                "created_at": created,
                "created_ts": _parse_docker_time(created),
            })
        return rows

    def containers(self) -> List[Dict[str, Any]]:
        out = self.ok(["ps", "-a", "--no-trunc",
                       "--format", "{{.ID}}\t{{.Image}}\t{{.Status}}\t{{.Names}}\t{{.CreatedAt}}"])
        rows: List[Dict[str, Any]] = []
        for line in (out or "").splitlines():
            parts = line.split("\t")
            if len(parts) < 5:
                continue
            rows.append({"id": parts[0], "image": parts[1], "status": parts[2],
                         "name": parts[3], "created_at": parts[4]})
        return rows

    def image_layers(self, ref: str) -> List[str]:
        out = self.ok(["image", "inspect", ref, "--format", "{{json .RootFS.Layers}}"])
        try:
            return list(json.loads(out or "[]"))
        except ValueError:
            return []

    def image_inspect(self, ref: str) -> Optional[Dict[str, Any]]:
        out = self.ok(["image", "inspect", ref])
        if not out:
            return None
        try:
            data = json.loads(out)
        except ValueError:
            return None
        return data[0] if data else None

    def image_history(self, ref: str) -> List[Dict[str, Any]]:
        out = self.ok(["history", ref, "--no-trunc",
                       "--format", "{{.CreatedBy}}\t{{.Size}}\t{{.Comment}}"])
        rows = []
        for line in (out or "").splitlines():
            parts = line.split("\t")
            if len(parts) >= 2:
                rows.append({"created_by": parts[0][:4000], "size": parts[1]})
        return rows

    def rmi(self, ref: str) -> bool:
        proc = self.run(["rmi", ref], timeout=300)
        return proc.returncode == 0

    def rm_container(self, cid: str) -> bool:
        proc = self.run(["rm", "-f", cid], timeout=120)
        return proc.returncode == 0


def _parse_docker_time(text: str) -> Optional[float]:
    """'2025-10-31 04:12:33 +0800 CST' -> epoch seconds."""
    from datetime import datetime, timezone

    text = (text or "").strip()
    if not text:
        return None
    head = " ".join(text.split()[:3])
    for fmt in ("%Y-%m-%d %H:%M:%S %z", "%Y-%m-%d %H:%M:%S"):
        try:
            parsed = datetime.strptime(head, fmt)
        except ValueError:
            continue
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)
        return parsed.timestamp()
    return None


# --------------------------------------------------------------------------- #
# task metadata
# --------------------------------------------------------------------------- #
def declared_image(task_source: Path, task_id: str) -> Optional[str]:
    """The ``docker_image`` a task declares, if it uses the prebuilt path."""
    task_dir = task_source / task_id
    manifest = task_dir / "task.toml"
    if tomllib is not None and manifest.exists():
        try:
            data = tomllib.loads(manifest.read_text(encoding="utf-8"))
            image = (data.get("environment") or {}).get("docker_image")
            if image:
                return str(image).strip()
        except (OSError, ValueError):
            pass
    for name in ("docker-compose.yaml", "docker-compose.yml"):
        path = task_dir / "environment" / name
        if not path.exists():
            continue
        for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
            match = re.match(r"\s*image:\s*[\"']?([^\s\"']+)", line)
            if match and "$" not in match.group(1):
                return match.group(1).strip()
    return None


def task_dockerfile(task_source: Path, task_id: str) -> Optional[Path]:
    candidate = task_source / task_id / "environment" / "Dockerfile"
    return candidate if candidate.exists() else None


def unit_declared_images(config: Dict[str, Any], units: Iterable[Dict[str, Any]]) -> Dict[str, str]:
    source = ROOT / str(config.get("task_source") or
                        "external/benchmarks/terminal-bench-2-1/tasks")
    found: Dict[str, str] = {}
    for unit in units:
        image = declared_image(source, str(unit.get("task_id", "")))
        if image:
            found[str(unit.get("job_name") or unit.get("task_id"))] = image
    return found


# --------------------------------------------------------------------------- #
# leases
# --------------------------------------------------------------------------- #
def _lease_path(lease_id: str) -> Path:
    return LEASES / f"{lease_id}.json"


def acquire(iteration: Path, unit: Dict[str, Any], images: Sequence[str]) -> str:
    """Pin ``images`` while a unit runs.  Takes the shared lock so a concurrent
    collection cannot remove an image between the check and the container start."""
    _ensure_state()
    lease_id = hashlib.sha256(
        f"{iteration}:{unit.get('job_name')}:{os.getpid()}:{_now()}".encode()
    ).hexdigest()[:16]
    payload = {
        "id": lease_id,
        "iteration": str(iteration),
        "job": unit.get("job_name"),
        "task_id": unit.get("task_id"),
        "pid": os.getpid(),
        "pid_start": _proc_start(os.getpid()),
        "created": _now(),
        "heartbeat": _now(),
        "images": sorted({i for i in images if i}),
    }
    with _shared_lock():
        _atomic_write(_lease_path(lease_id), payload)
    _event("LEASE_ACQUIRE", id=lease_id, job=payload["job"], images=payload["images"])
    return lease_id


def release(lease_id: str) -> None:
    try:
        _lease_path(lease_id).unlink()
    except FileNotFoundError:
        pass
    _event("LEASE_RELEASE", id=lease_id)


def _lease_alive(payload: Dict[str, Any]) -> bool:
    stamp = float(payload.get("created") or payload.get("updated") or 0)
    if not stamp or _now() - stamp > LEASE_TTL:
        return False
    pid = int(payload.get("pid") or 0)
    if not _pid_alive(pid):
        return False
    recorded = payload.get("pid_start")
    if recorded and _proc_start(pid) not in (None, recorded):
        return False
    return True


def live_leases() -> List[Dict[str, Any]]:
    alive: List[Dict[str, Any]] = []
    for path in sorted(LEASES.glob("*.json")) if LEASES.exists() else []:
        payload = _read_json(path, {}) or {}
        if not payload:
            continue
        if _lease_alive(payload):
            alive.append(payload)
        else:
            try:
                path.unlink()
            except OSError:
                pass
    return alive


def register_queue(iteration: Path, config: Dict[str, Any],
                   units: Iterable[Dict[str, Any]]) -> List[str]:
    """Record the images still needed by units that have not finished yet.

    Queued units must survive a collection even though no lease is held for them
    yet, otherwise the next unit of the same task would have to re-pull a
    multi-gigabyte image.
    """
    pending = [u for u in units if str(u.get("status", "")).upper() not in ("EVALUATED", "SKIPPED")]
    images = sorted({i for i in unit_declared_images(config, pending).values() if i})
    key = hashlib.sha256(str(iteration).encode()).hexdigest()[:16]
    _atomic_write(QUEUED / f"{key}.json", {
        "iteration": str(iteration), "pid": os.getpid(),
        "pid_start": _proc_start(os.getpid()), "updated": _now(), "images": images})
    return images


def queued_images() -> Set[str]:
    refs: Set[str] = set()
    for path in sorted(QUEUED.glob("*.json")) if QUEUED.exists() else []:
        payload = _read_json(path, {}) or {}
        if payload and _lease_alive(payload):
            refs.update(payload.get("images") or [])
        elif payload:
            try:
                path.unlink()
            except OSError:
                pass
    return refs


# --------------------------------------------------------------------------- #
# locking
# --------------------------------------------------------------------------- #
class _FileLock:
    def __init__(self, mode: int) -> None:
        self.mode = mode
        self.handle = None

    def __enter__(self):
        _ensure_state()
        self.handle = LOCK.open("a+")
        fcntl.flock(self.handle, self.mode)
        return self.handle

    def __exit__(self, *exc):
        if self.handle is not None:
            fcntl.flock(self.handle, fcntl.LOCK_UN)
            self.handle.close()
            self.handle = None
        return False


def _shared_lock() -> _FileLock:
    return _FileLock(fcntl.LOCK_SH)


def _exclusive_lock() -> _FileLock:
    return _FileLock(fcntl.LOCK_EX)


# --------------------------------------------------------------------------- #
# ownership
# --------------------------------------------------------------------------- #
def snapshot() -> Set[str]:
    with _shared_lock():
        return {row["id"] for row in Docker().images()}


def record_new(before: Set[str], iteration: Path, unit: Dict[str, Any]) -> List[str]:
    """Attribute images that appeared while ``unit`` ran to that unit."""
    docker = Docker()
    after = {row["id"]: row for row in docker.images()}
    new_ids = [i for i in after if i not in before]
    if not new_ids:
        return []
    ledger = _read_json(OWNERS, {}) or {}
    for image_id in new_ids:
        row = after[image_id]
        ledger[image_id] = {
            "ref": row.get("ref"),
            "repo": row.get("repo"),
            "tag": row.get("tag"),
            "iteration": str(iteration),
            "job": unit.get("job_name"),
            "task_id": unit.get("task_id"),
            "first_seen": _now(),
            "status": "owned",
        }
    _atomic_write(OWNERS, ledger)
    _event("OWNERSHIP", ids=new_ids, job=unit.get("job_name"))
    return new_ids


def ownership() -> Dict[str, Any]:
    return _read_json(OWNERS, {}) or {}


# --------------------------------------------------------------------------- #
# evidence
# --------------------------------------------------------------------------- #
def capture_evidence(docker: Docker, image_id: str, ref: Optional[str],
                     task_source: Optional[Path] = None,
                     task_id: Optional[str] = None) -> Dict[str, Any]:
    """Persist everything needed to rebuild a locally built image."""
    target = ref or image_id
    inspect = docker.image_inspect(target) or {}
    history = docker.image_history(target)
    dockerfile = task_dockerfile(task_source, task_id) if (task_source and task_id) else None
    evidence = {
        "image_id": image_id,
        "ref": ref,
        "captured_at": _now(),
        "created": inspect.get("Created"),
        "parent": inspect.get("Parent"),
        "labels": (inspect.get("Config") or {}).get("Labels") or {},
        "env": (inspect.get("Config") or {}).get("Env") or [],
        "cmd": (inspect.get("Config") or {}).get("Cmd"),
        "entrypoint": (inspect.get("Config") or {}).get("Entrypoint"),
        "layers": (inspect.get("RootFS") or {}).get("Layers") or [],
        "history": history,
        "task_source": str(task_source) if task_source else None,
        "task_id": task_id,
        "dockerfile": str(dockerfile) if dockerfile else None,
        "dockerfile_text": dockerfile.read_text(encoding="utf-8", errors="replace")
        if dockerfile else None,
    }
    # A history log alone is not a rebuild recipe: it proves how the image was
    # assembled but not which base digest or build context was used.  Only an
    # on-disk Dockerfile or a task definition that names the image counts.
    evidence["rebuildable"] = bool(dockerfile) or bool(
        task_source and task_id and declared_image(task_source, str(task_id)))
    _atomic_write(EVIDENCE / f"{image_id.replace('sha256:', '')[:16]}.json", evidence)
    return evidence


# --------------------------------------------------------------------------- #
# classification
# --------------------------------------------------------------------------- #
def classify(row: Dict[str, Any]) -> str:
    ref = row.get("ref")
    if not ref:
        return "dangling"
    repo = str(row.get("repo") or "")
    if any(repo.startswith(prefix) for prefix in PUBLIC_PREFIXES) or repo in PUBLIC_EXACT:
        return "public"
    if repo.startswith("modelrouter") or repo.startswith("hb__"):
        return "self_built"
    return "other"


def _younger_than(row: Dict[str, Any], seconds: float) -> bool:
    created = row.get("created_ts")
    if created is None:
        return True  # unknown age -> treat as fresh
    return (_now() - created) < seconds


# --------------------------------------------------------------------------- #
# collector
# --------------------------------------------------------------------------- #
def collect(dry_run: bool = False, min_age: int = DEFAULT_MIN_AGE,
            container_age: int = DEFAULT_CONTAINER_AGE,
            scope: Optional[str] = None,
            include_public: bool = False,
            only: Optional[Sequence[str]] = None) -> Dict[str, Any]:
    """Remove images that are provably idle.  Returns a report dict.

    By default only images this module watched appear (``owned``) are eligible.
    ``include_public`` additionally reclaims public task images that nothing
    references any more -- that is the one-off clean-up path, not the steady
    state, because it forces a re-pull the next time the task runs.
    """
    docker = Docker()
    report: Dict[str, Any] = {
        "daemon": docker.daemon, "dry_run": dry_run, "scope": scope,
        "removed": [], "skipped": [], "held": [], "containers_removed": [],
        "freed_bytes": 0, "errors": [],
    }
    with _exclusive_lock():
        leases = live_leases()
        protected_refs: Set[str] = set()
        for lease in leases:
            protected_refs.update(lease.get("images") or [])
        protected_refs.update(queued_images())

        containers = docker.containers()
        protected_ids: Set[str] = set()
        for container in containers:
            protected_ids.add(container["image"])
            protected_refs.add(container["image"])

        images = docker.images()
        by_id: Dict[str, List[Dict[str, Any]]] = {}
        for row in images:
            by_id.setdefault(row["id"], []).append(row)

        ledger = ownership()
        now = _now()

        # 1. containers: only exited/dead ones, and only when old enough
        for container in containers:
            status = container.get("status", "")
            if not status.startswith(("Exited", "Dead", "Created")):
                continue
            stamp = _parse_docker_time(container.get("created_at", ""))
            if stamp is not None and (now - stamp) < container_age:
                report["skipped"].append({"container": container["name"], "why": "too_young"})
                continue
            if dry_run:
                report["containers_removed"].append(container["name"])
                continue
            if docker.rm_container(container["id"]):
                report["containers_removed"].append(container["name"])

        # 2. images
        for image_id, rows in by_id.items():
            tagged = [r for r in rows if r.get("ref")]
            primary = tagged[0] if tagged else rows[0]
            refs = [r["ref"] for r in tagged]
            record = ledger.get(image_id) or {}
            kind = classify(primary)
            if only and not _selected(primary, kind, only):
                report["skipped"].append({"image": refs or image_id, "why": "not_selected"})
                continue
            size = _image_size(docker, primary.get("ref") or image_id)

            if image_id in protected_ids or (set(refs) & protected_refs):
                report["skipped"].append({"image": refs or image_id, "why": "leased_or_in_use"})
                continue
            if _younger_than(primary, min_age):
                report["skipped"].append({"image": refs or image_id, "why": "younger_than_min_age"})
                continue
            if record.get("status") == "held":
                report["held"].append({"image": refs or image_id, "why": "held_by_policy"})
                continue
            if kind == "other":
                report["held"].append({"image": refs or image_id, "why": "unknown_origin"})
                continue
            if kind == "self_built":
                evidence = capture_evidence(docker, image_id, primary.get("ref"))
                if not evidence["rebuildable"]:
                    ledger[image_id] = {**record, "status": "held", "why": "no_rebuild_evidence"}
                    report["held"].append({"image": refs or image_id, "why": "no_rebuild_evidence"})
                    continue
                report["held"].append({"image": refs or image_id, "why": "self_built_requires_approval"})
                continue
            if (kind == "dangling" and record.get("status") != "owned"
                    and not (only and "dangling" in only)):
                report["held"].append({"image": refs or image_id, "why": "untracked_dangling"})
                continue
            if kind == "public":
                if record.get("status") != "owned" and not include_public:
                    report["held"].append({"image": refs or image_id, "why": "public_not_owned_by_this_run"})
                    continue
                if not _has_registry_digest(docker, primary.get("ref") or image_id):
                    report["held"].append({"image": refs or image_id, "why": "no_registry_digest_not_repullable"})
                    continue

            if dry_run:
                report["removed"].append({"image": refs or image_id, "kind": kind, "bytes": size})
                report["freed_bytes"] += size
                continue
            gone = [docker.rmi(ref) for ref in (refs or [image_id])]
            if any(gone):
                report["removed"].append({"image": refs or image_id, "kind": kind, "bytes": size})
                report["freed_bytes"] += size
                ledger.pop(image_id, None)

        if not dry_run:
            _atomic_write(OWNERS, ledger)
            _event("GC", **{k: len(v) if isinstance(v, list) else v
                            for k, v in report.items() if k != "errors"})
    report["protected_leases"] = len(leases)
    return report


def _image_size(docker: Docker, ref: str) -> int:
    out = docker.ok(["image", "inspect", ref, "--format", "{{.Size}}"])
    try:
        return int((out or "0").strip())
    except ValueError:
        return 0


def _selected(primary: Dict[str, Any], kind: str, only: Sequence[str]) -> bool:
    repo = str(primary.get("repo") or "")
    return any(token == kind or (token and repo.startswith(token)) for token in only)


def _has_registry_digest(docker: Docker, ref: str) -> bool:
    """A non-empty RepoDigests means the image really came from a registry and
    can be pulled again; a locally built image has none."""
    out = docker.ok(["image", "inspect", ref, "--format", "{{json .RepoDigests}}"])
    try:
        digests = json.loads(out or "[]")
    except ValueError:
        return False
    return bool(digests)


# --------------------------------------------------------------------------- #
# status
# --------------------------------------------------------------------------- #
def status() -> Dict[str, Any]:
    docker = Docker()
    images = docker.images()
    containers = docker.containers()
    leases = live_leases()
    groups: Dict[str, Dict[str, Any]] = {}
    for row in images:
        kind = classify(row)
        slot = groups.setdefault(kind, {"count": 0, "ids": set()})
        slot["count"] += 1
        slot["ids"].add(row["id"])
    summary = {k: {"tags": v["count"], "images": len(v["ids"])} for k, v in groups.items()}
    return {
        "daemon": docker.daemon,
        "docker_host": docker.host,
        "images_total": len(images),
        "images_unique": len({r["id"] for r in images}),
        "containers": len(containers),
        "containers_running": sum(1 for c in containers if c["status"].startswith("Up")),
        "leases": [{"id": l["id"], "job": l.get("job"), "images": l.get("images")} for l in leases],
        "by_kind": summary,
    }


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #
def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(prog="modelrouter.benchmark.docker_lifecycle")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("status", help="print inventory grouped by origin")

    gc = sub.add_parser("gc", help="collect idle images")
    gc.add_argument("--dry-run", action="store_true")
    gc.add_argument("--min-age", type=int, default=DEFAULT_MIN_AGE)
    gc.add_argument("--container-age", type=int, default=DEFAULT_CONTAINER_AGE)
    gc.add_argument("--scope", default=None)
    gc.add_argument("--include-public", action="store_true",
                    help="Also reclaim public task images this module did not watch (forces a re-pull next run)")
    gc.add_argument("--only", action="append", default=None,
                    help="Restrict to a repo prefix or an image kind (public/self_built/dangling)")

    args = parser.parse_args(argv)
    if args.command == "status":
        print(json.dumps(status(), ensure_ascii=False, indent=2))
        return 0
    report = collect(dry_run=args.dry_run, min_age=args.min_age,
                     container_age=args.container_age, scope=args.scope,
                     include_public=getattr(args, "include_public", False),
                     only=getattr(args, "only", None))
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
