"""Docker image / container lifecycle management for the ModelRouter benchmark.

The upstream Harbor runner only issues ``docker compose down --rmi local`` when a
trial ends.  ``--rmi local`` skips every image that carries an explicit tag, which
is exactly the case for both the official Terminal-Bench images
(``alexgshaw/<task>:20251031``) and our self-built ones
(``modelrouter-v9-*``).  As a result images accumulate forever while the container
count returns to zero.

This module adds the missing half of the lifecycle:

* a **lease** registry so a task that is running (or about to run) pins the images
  it needs.  A lease is tied to a live pid and never expires on wall-clock time,
  so a benchmark that runs longer than a day keeps its protection;
* a **queue** registry for units that are explicitly waiting, using the same
  ``gc.lock`` as leases and collection;
* a **mutex** shared with maintenance: task start and collection use ``gc.lock``;
  VM maintenance has a separate mutex and holds ``gc.lock`` only across the
  idle recheck and VM operation, never while invoking a command that locks it;
* an **ownership** ledger that attributes newly appeared images to the unit that
  produced them;
* **evidence** capture for self-built images, plus an optional verified ``docker
  save`` archive before an image that cannot be rebuilt is deleted;
* a narrowly scoped collector that only removes images it can prove are idle and
  re-obtainable.  Public images must match a **real remote manifest digest**, not
  just a non-empty local ``RepoDigests``.  It never calls ``docker system prune``
  and never touches images it does not own.

Everything is fail-closed with respect to deletion: if Docker cannot be queried,
nothing is removed and the caller is told to abort.  Housekeeping errors are
logged and never stop a benchmark.
"""

from __future__ import annotations

import argparse
import fcntl
import hashlib
import json
import os
import re
import socket
import subprocess
import sys
import tarfile
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Set, Tuple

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
REMOTE = STATE / "remote.json"
LOCK = STATE / "gc.lock"
ARCHIVES = STATE / "archives"
LOCK_WAIT_SECONDS = 60

# Images that come from a public registry and can in principle be pulled again.
PUBLIC_PREFIXES = (
    "alexgshaw/",
    "swerebenchv2/",
    "swebench/",
    "ghcr.io/",
    "docker.io/",
    "quay.io/",
    "nvcr.io/",
    "mcr.microsoft.com/",
    "registry.k8s.io/",
    "library/",
)
PUBLIC_EXACT = {
    "ubuntu", "alpine", "debian", "busybox", "node", "python", "golang",
    "rust", "eclipse-temurin", "maven", "gradle", "postgres", "redis",
    "mysql", "nginx", "openjdk",
}

DEFAULT_MIN_AGE = 30 * 60          # never collect an image younger than this
DEFAULT_CONTAINER_AGE = 10 * 60    # exited containers are swept after this
ORPHAN_TTL = 24 * 3600             # only for records without a usable pid
REMOTE_RETRY = 6 * 3600            # retry an unverifiable ref after this
REMOTE_CACHE_OK = 24 * 3600        # a successful digest check is valid this long
DEFAULT_VERIFY_TIMEOUT = 45

# Direct registry access is broken on the A6000 (DNS -> ::1).  Once a direct
# manifest call has failed and the proxy worked, stop paying that timeout for
# every image in the inventory.
_DIRECT_REGISTRY_OK: Optional[bool] = None
_REGISTRY_TOKENS: Dict[str, Tuple[str, float]] = {}

REGISTRY_ACCEPT = ", ".join((
    "application/vnd.docker.distribution.manifest.v2+json",
    "application/vnd.oci.image.manifest.v1+json",
    "application/vnd.docker.distribution.manifest.list.v2+json",
    "application/vnd.oci.image.index.v1+json",
))

SIZE_UNITS = {"B": 1, "kB": 1_000, "MB": 1_000_000, "GB": 1_000_000_000,
              "TB": 1_000_000_000_000, "PB": 1_000_000_000_000_000}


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
    """True only for a live, non-zombie process."""
    if pid <= 0:
        return False
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        pass
    try:
        raw = Path(f"/proc/{pid}/stat").read_text()
        state = raw[raw.rindex(")") + 2]
        return state not in ("Z", "X")
    except (OSError, ValueError, IndexError):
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


def _registry_proxy() -> Optional[str]:
    """A proxy that can reach the registry when the host's direct DNS cannot.

    The A6000 resolves ``registry-1.docker.io`` to ``::1``; direct TLS therefore
    fails with "wrong version number" while a local HTTP proxy works.  Prefer an
    explicit override, then the conventional environment variables, then probe
    the usual local proxy port.
    """
    for key in ("MODELROUTER_REGISTRY_PROXY", "HTTPS_PROXY", "https_proxy",
                "HTTP_PROXY", "http_proxy"):
        value = os.environ.get(key)
        if value:
            return value
    try:
        with socket.create_connection(("127.0.0.1", 7890), timeout=0.4):
            return "http://127.0.0.1:7890"
    except OSError:
        return None


def _parse_size(text: str) -> int:
    match = re.match(r"\s*([0-9.]+)\s*([kMGTP]?B)\s*$", text or "")
    if not match:
        return 0
    return int(float(match.group(1)) * SIZE_UNITS.get(match.group(2), 1))


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


# --------------------------------------------------------------------------- #
# registry HTTP digest check
# --------------------------------------------------------------------------- #
def _split_ref(ref: str) -> Optional[Tuple[str, str, str]]:
    """``alexgshaw/foo:20251031`` -> (registry, repo, reference)."""
    if "@" in ref:
        name, reference = ref.split("@", 1)
    else:
        name, reference = ref, "latest"
        head, sep, tail = ref.rpartition(":")
        if sep and "/" not in tail:
            name, reference = head, tail
    first = name.split("/", 1)[0]
    if "." in first or ":" in first or first == "localhost":
        registry = first
        repo = name.split("/", 1)[1] if "/" in name else ""
    else:
        registry = "registry-1.docker.io"
        repo = name
        if "/" not in repo:
            repo = f"library/{repo}"
    if registry in ("docker.io", "index.docker.io"):
        registry = "registry-1.docker.io"
    if not repo:
        return None
    return registry, repo, reference


def _opener(proxy: Optional[str]):
    handler = (urllib.request.ProxyHandler({"http": proxy, "https": proxy})
               if proxy else urllib.request.ProxyHandler({}))
    return urllib.request.build_opener(handler)


def _registry_token(registry: str, repo: str, proxy: Optional[str],
                    timeout: int) -> Optional[str]:
    """Anonymous pull token for Docker Hub, cached for five minutes."""
    key = f"{registry}/{repo}"
    cached = _REGISTRY_TOKENS.get(key)
    if cached and _now() - cached[1] < 300:
        return cached[0]
    if registry != "registry-1.docker.io":
        return None
    query = urllib.parse.urlencode({
        "service": "registry.docker.io",
        "scope": f"repository:{repo}:pull",
    })
    try:
        with _opener(proxy).open(f"https://auth.docker.io/token?{query}",
                                 timeout=timeout) as response:
            payload = json.loads(response.read())
    except (OSError, ValueError, urllib.error.URLError):
        return None
    token = payload.get("token") or payload.get("access_token")
    if token:
        _REGISTRY_TOKENS[key] = (token, _now())
    return token


def registry_digest(ref: str, proxy: Optional[str] = None,
                    timeout: int = 30) -> Optional[str]:
    """The real ``Docker-Content-Digest`` for a tag, via the registry API.

    Docker Hub is checked directly over HTTPS (through the local proxy when the
    host's DNS cannot reach it).  This is ~40x faster than
    ``docker manifest inspect --verbose`` and returns the digest the registry
    actually serves, which is exactly what the retention rule requires.
    """
    parsed = _split_ref(ref)
    if parsed is None:
        return None
    registry, repo, reference = parsed
    if reference.startswith("sha256:"):
        return reference
    if registry != "registry-1.docker.io":
        return None
    token = _registry_token(registry, repo, proxy, timeout)
    if not token:
        return None
    url = f"https://{registry}/v2/{repo}/manifests/{reference}"
    request = urllib.request.Request(url, method="HEAD", headers={
        "Authorization": f"Bearer {token}",
        "Accept": REGISTRY_ACCEPT,
    })
    try:
        with _opener(proxy).open(request, timeout=timeout) as response:
            digest = response.headers.get("Docker-Content-Digest")
            return digest.strip() if digest else None
    except urllib.error.HTTPError as exc:
        if exc.code != 401:
            return None
    except (OSError, urllib.error.URLError):
        return None
    # Token expired between the cache read and the request: refresh once.
    _REGISTRY_TOKENS.pop(f"{registry}/{repo}", None)
    token = _registry_token(registry, repo, proxy, timeout)
    if not token:
        return None
    request = urllib.request.Request(url, method="HEAD", headers={
        "Authorization": f"Bearer {token}",
        "Accept": REGISTRY_ACCEPT,
    })
    try:
        with _opener(proxy).open(request, timeout=timeout) as response:
            digest = response.headers.get("Docker-Content-Digest")
            return digest.strip() if digest else None
    except (OSError, urllib.error.URLError):
        return None


# --------------------------------------------------------------------------- #
# docker CLI wrapper
# --------------------------------------------------------------------------- #
class DockerError(RuntimeError):
    """The daemon could not be queried.  Callers must not delete anything."""


class Docker:
    def __init__(self, host: Optional[str] = None, proxy: Optional[str] = None) -> None:
        self.host = host or docker_host()
        self.proxy = proxy if proxy is not None else _registry_proxy()
        self.env = dict(os.environ)
        if self.host:
            self.env["DOCKER_HOST"] = self.host
        self._daemon: Optional[str] = None

    def run(self, args: Sequence[str], timeout: int = 60,
            env: Optional[Dict[str, str]] = None) -> subprocess.CompletedProcess:
        try:
            return subprocess.run(["docker", *args], env=env or self.env, text=True,
                                  capture_output=True, timeout=timeout)
        except (OSError, subprocess.SubprocessError) as exc:
            reason = f"timed out after {timeout}s" if isinstance(exc, subprocess.TimeoutExpired) else type(exc).__name__
            _event("DOCKER_API_ERROR", command=args[0], timeout_seconds=timeout, reason=reason)
            raise DockerError(f"docker {args[0]} failed: {reason}") from exc

    def ok(self, args: Sequence[str], timeout: int = 60) -> Optional[str]:
        try:
            proc = self.run(args, timeout=timeout)
        except (OSError, subprocess.SubprocessError, DockerError):
            return None
        return proc.stdout if proc.returncode == 0 else None

    def available(self) -> bool:
        out = self.ok(["info", "--format", "{{.ID}}"], timeout=60)
        return bool(out and out.strip())

    @property
    def daemon(self) -> str:
        if self._daemon is None:
            out = self.ok(["info", "--format", "{{.ID}}"], timeout=60) or ""
            self._daemon = out.strip() or (self.host or "default")
        return self._daemon

    # -- inventory ---------------------------------------------------------
    def images(self) -> List[Dict[str, Any]]:
        proc = self.run(["images", "-a", "--no-trunc",
                         "--format", "{{.ID}}\t{{.Repository}}\t{{.Tag}}\t{{.CreatedAt}}"])
        if proc.returncode != 0:
            raise DockerError((proc.stderr or "docker images failed").strip()[:400])
        rows: List[Dict[str, Any]] = []
        for line in (proc.stdout or "").splitlines():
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
        proc = self.run(["ps", "-a", "--no-trunc",
                         "--format", "{{.ID}}\t{{.Image}}\t{{.Status}}\t{{.Names}}\t{{.CreatedAt}}"])
        if proc.returncode != 0:
            raise DockerError((proc.stderr or "docker ps failed").strip()[:400])
        rows: List[Dict[str, Any]] = []
        for line in (proc.stdout or "").splitlines():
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
        proc = self.run(["image", "inspect", ref])
        if proc.returncode != 0:
            if "No such image" in (proc.stderr or ""):
                return None
            raise DockerError((proc.stderr or "docker image inspect failed").strip()[:400])
        if not proc.stdout:
            raise DockerError("docker image inspect returned no data")
        try:
            data = json.loads(proc.stdout)
        except ValueError as exc:
            raise DockerError("docker image inspect returned invalid JSON") from exc
        if not data:
            raise DockerError("docker image inspect returned an empty result")
        return data[0]

    def image_history(self, ref: str) -> List[Dict[str, Any]]:
        out = self.ok(["history", ref, "--no-trunc",
                       "--format", "{{.CreatedBy}}\t{{.Size}}\t{{.Comment}}"])
        rows = []
        for line in (out or "").splitlines():
            parts = line.split("\t")
            if len(parts) >= 2:
                rows.append({"created_by": parts[0][:4000], "size": parts[1]})
        return rows

    def local_digests(self, ref: str) -> Set[str]:
        out = self.ok(["image", "inspect", ref, "--format", "{{json .RepoDigests}}"])
        try:
            digests = json.loads(out or "[]")
        except ValueError:
            return set()
        found: Set[str] = set()
        for item in digests or []:
            if "@sha256:" in str(item):
                found.add(str(item).split("@", 1)[1])
        return found

    def manifest_digests(self, ref: str, timeout: int = DEFAULT_VERIFY_TIMEOUT) -> Optional[Set[str]]:
        """Real remote manifest digest(s), or ``None`` when the registry is unreachable.

        ``docker manifest inspect`` is client-side, so it honours ``HTTPS_PROXY``.
        Docker Hub is checked with the registry HTTP API first (fast and exact);
        other registries fall back to the CLI.  A failure is never interpreted as
        "image absent" -- the caller must treat it as unverifiable.
        """
        parsed = _split_ref(ref)
        if parsed and parsed[0] == "registry-1.docker.io":
            digest = registry_digest(ref, self.proxy, timeout=min(timeout, 30))
            return {digest} if digest else None
        env = dict(self.env)
        proc: Optional[subprocess.CompletedProcess] = None
        if _DIRECT_REGISTRY_OK is not False:
            try:
                proc = self.run(["manifest", "inspect", "--verbose", ref], timeout=timeout, env=env)
            except (OSError, subprocess.SubprocessError, DockerError):
                proc = None
            if proc is not None and proc.returncode == 0:
                globals()["_DIRECT_REGISTRY_OK"] = True
            elif self.proxy:
                globals()["_DIRECT_REGISTRY_OK"] = False
        if (proc is None or proc.returncode != 0) and self.proxy:
            env = dict(self.env)
            env["HTTPS_PROXY"] = self.proxy
            env["HTTP_PROXY"] = self.proxy
            env["https_proxy"] = self.proxy
            env["http_proxy"] = self.proxy
            try:
                proc = self.run(["manifest", "inspect", "--verbose", ref],
                                timeout=timeout, env=env)
            except (OSError, subprocess.SubprocessError, DockerError):
                return None
        if proc is None or proc.returncode != 0:
            return None
        try:
            payload = json.loads(proc.stdout or "null")
        except ValueError:
            return None
        found: Set[str] = set()

        def walk(node: Any) -> None:
            if isinstance(node, dict):
                descriptor = node.get("Descriptor")
                if isinstance(descriptor, dict) and descriptor.get("digest"):
                    found.add(str(descriptor["digest"]))
                if node.get("digest"):
                    found.add(str(node["digest"]))
                ref_text = node.get("Ref")
                if isinstance(ref_text, str) and "@sha256:" in ref_text:
                    found.add(ref_text.split("@", 1)[1])
                for value in node.values():
                    walk(value)
            elif isinstance(node, list):
                for value in node:
                    node_digest = value.get("digest") if isinstance(value, dict) else None
                    if node_digest:
                        found.add(str(node_digest))
                    walk(value)

        walk(payload)
        return found or None

    def rmi(self, refs: Sequence[str]) -> bool:
        try:
            proc = self.run(["rmi", *refs], timeout=300)
        except DockerError:
            return False
        return proc.returncode == 0

    def pull_probe(self, ref: str = "hello-world:latest", timeout: int = 90,
                   protected_refs: Iterable[str] = ()) -> bool:
        """Prove the daemon itself can still fetch an image.

        A matching remote manifest is not enough: the daemon may be unable to
        reach the registry (this VM currently gets EOF from Docker Hub).  Pulling
        a tiny public image is the only honest test of "re-obtainable".
        """
        try:
            existed = self.image_inspect(ref) is not None
        except DockerError:
            return False
        _event("GC_PHASE", phase="pull_probe", timeout_seconds=timeout)
        try:
            proc = self.run(["pull", ref], timeout=timeout)
        except (OSError, subprocess.SubprocessError, DockerError):
            return False
        if proc.returncode != 0:
            return False
        if not existed and ref not in protected_refs and not self.rmi([ref]):
            _event("GC_PHASE", phase="pull_probe_cleanup_failed")
            return False
        return True

    def rm_container(self, cid: str) -> bool:
        try:
            proc = self.run(["rm", "-f", cid], timeout=120)
        except DockerError:
            return False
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
def default_task_source() -> Path:
    return ROOT / "external/benchmarks/terminal-bench-2-1/tasks"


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
# locking
# --------------------------------------------------------------------------- #
class _FileLock:
    def __init__(self, mode: int, timeout: float = LOCK_WAIT_SECONDS) -> None:
        self.mode = mode
        self.timeout = timeout
        self.handle = None

    def __enter__(self):
        _ensure_state()
        self.handle = LOCK.open("a+")
        deadline = time.monotonic() + self.timeout
        try:
            while True:
                try:
                    fcntl.flock(self.handle, self.mode | fcntl.LOCK_NB)
                    return self.handle
                except BlockingIOError:
                    remaining = deadline - time.monotonic()
                    if remaining <= 0:
                        kind = "exclusive" if self.mode == fcntl.LOCK_EX else "shared"
                        _event("GC_LOCK_TIMEOUT", mode=kind, timeout_seconds=self.timeout)
                        raise DockerError(f"timed out waiting {self.timeout:g}s for {kind} gc.lock")
                    time.sleep(min(0.05, remaining))
        except BaseException:
            self.handle.close()
            self.handle = None
            raise

    def __exit__(self, *exc):
        if self.handle is not None:
            fcntl.flock(self.handle, fcntl.LOCK_UN)
            self.handle.close()
            self.handle = None
        return False


def _shared_lock() -> _FileLock:
    return _FileLock(fcntl.LOCK_SH, LOCK_WAIT_SECONDS)


def _exclusive_lock() -> _FileLock:
    return _FileLock(fcntl.LOCK_EX, LOCK_WAIT_SECONDS)


# --------------------------------------------------------------------------- #
# leases
# --------------------------------------------------------------------------- #
def _lease_path(lease_id: str) -> Path:
    return LEASES / f"{lease_id}.json"


def _record_alive(payload: Dict[str, Any]) -> bool:
    """Liveness is pid based.

    A benchmark that legitimately runs longer than a day must keep its images
    pinned, so a live pid (with a matching start time) never expires.  The TTL is
    only a fallback for records that have no usable pid at all.
    """
    pid = int(payload.get("pid") or 0)
    if pid > 0:
        if not _pid_alive(pid):
            return False
        recorded = payload.get("pid_start")
        if recorded and _proc_start(pid) not in (None, recorded):
            return False
        return True
    stamp = float(payload.get("updated") or payload.get("created") or 0)
    return bool(stamp) and (_now() - stamp) <= ORPHAN_TTL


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
    with _shared_lock():
        try:
            _lease_path(lease_id).unlink()
        except FileNotFoundError:
            pass
    _event("LEASE_RELEASE", id=lease_id)


def _read_leases_unlocked() -> List[Dict[str, Any]]:
    alive: List[Dict[str, Any]] = []
    for path in sorted(LEASES.glob("*.json")) if LEASES.exists() else []:
        payload = _read_json(path, {}) or {}
        if not payload:
            continue
        if _record_alive(payload):
            alive.append(payload)
        else:
            try:
                path.unlink()
            except OSError:
                pass
    return alive


def live_leases() -> List[Dict[str, Any]]:
    with _shared_lock():
        return _read_leases_unlocked()


def register_queue(iteration: Path, config: Dict[str, Any],
                   units: Iterable[Dict[str, Any]]) -> List[str]:
    """Record the images still needed by units that have not finished yet.

    Queued units must survive a collection even though no lease is held for them
    yet, otherwise the next unit of the same task would have to re-pull a
    multi-gigabyte image.  Registration uses the same shared lock as leases;
    collection reaps stale entries while holding the exclusive lock.
    """
    pending = [u for u in units if str(u.get("status", "")).upper() not in ("EVALUATED", "SKIPPED")]
    images = sorted({i for i in unit_declared_images(config, pending).values() if i})
    key = hashlib.sha256(str(iteration).encode()).hexdigest()[:16]
    payload = {
        "iteration": str(iteration), "pid": os.getpid(),
        "pid_start": _proc_start(os.getpid()), "updated": _now(), "images": images}
    with _shared_lock():
        _atomic_write(QUEUED / f"{key}.json", payload)
    return images


def _read_queue_unlocked() -> Set[str]:
    refs: Set[str] = set()
    for path in sorted(QUEUED.glob("*.json")) if QUEUED.exists() else []:
        payload = _read_json(path, {}) or {}
        if payload and _record_alive(payload):
            refs.update(payload.get("images") or [])
        elif payload:
            try:
                path.unlink()
            except OSError:
                pass
    return refs


def queued_images() -> Set[str]:
    with _shared_lock():
        return _read_queue_unlocked()


# --------------------------------------------------------------------------- #
# ownership
# --------------------------------------------------------------------------- #
def snapshot() -> Set[str]:
    with _shared_lock():
        return {row["id"] for row in Docker().images()}


def record_new(before: Set[str], iteration: Path, unit: Dict[str, Any],
               task_source: Optional[str] = None) -> List[str]:
    """Attribute images that appeared while ``unit`` ran to that unit."""
    docker = Docker()
    after = {row["id"]: row for row in docker.images()}
    new_ids = [i for i in after if i not in before]
    if not new_ids:
        return []
    with _shared_lock():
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
                "task_source": task_source,
                "first_seen": _now(),
                "status": "owned",
            }
        _atomic_write(OWNERS, ledger)
    _event("OWNERSHIP", ids=new_ids, job=unit.get("job_name"))
    return new_ids


def ownership() -> Dict[str, Any]:
    return _read_json(OWNERS, {}) or {}


# --------------------------------------------------------------------------- #
# evidence / archiving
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


def archive_image(docker: Docker, ref: str, image_id: str,
                  archive_dir: Path) -> Optional[Path]:
    """Save an image to a verified tar before its only local copy is deleted.

    Verification is intentionally independent of Docker: the tar's ``manifest.json``
    must point at a config blob whose SHA-256 equals the image id.  A truncated or
    corrupted archive therefore never authorises deletion.
    """
    archive_dir.mkdir(parents=True, exist_ok=True)
    safe = re.sub(r"[^A-Za-z0-9_.-]+", "_", ref)
    target = archive_dir / f"{safe}.tar"
    tmp = archive_dir / f"{safe}.tar.part{os.getpid()}"
    try:
        proc = docker.run(["save", "-o", str(tmp), ref], timeout=7200)
        if proc.returncode != 0 or not tmp.exists():
            return None
        with tarfile.open(tmp) as tar:
            manifest = json.load(tar.extractfile("manifest.json"))
            config_name = manifest[0]["Config"]
            config_bytes = tar.extractfile(config_name).read()
        expected = image_id.replace("sha256:", "")
        actual = hashlib.sha256(config_bytes).hexdigest()
        if expected and actual != expected:
            return None
        digest = _sha256_file(tmp)
        os.replace(tmp, target)
        target.with_suffix(target.suffix + ".sha256").write_text(
            f"{digest}  {target.name}\n")
        return target
    except (OSError, ValueError, KeyError, IndexError, TypeError,
            AttributeError, tarfile.TarError):
        return None
    finally:
        try:
            tmp.unlink()
        except OSError:
            pass


# --------------------------------------------------------------------------- #
# classification / sizing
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


def layer_sizes(docker: Docker, ref: str) -> Optional[Dict[str, int]]:
    """Map each rootfs layer digest to its size.

    ``docker history`` lists newest first and includes metadata-only entries with
    size 0; ``RootFS.Layers`` lists oldest first.  Pairing the non-zero history
    entries with the layers in reverse gives per-layer sizes without double
    counting layers shared by several tags.
    """
    layers = docker.image_layers(ref)
    history = docker.image_history(ref)
    if not layers or not history:
        return None
    sizes = [_parse_size(str(row.get("size") or "0")) for row in history]
    nonzero = [size for size in reversed(sizes) if size > 0]
    if len(nonzero) != len(layers):
        return None
    return dict(zip(layers, nonzero))


def _unique_layer_bytes(docker: Docker, refs: Sequence[str],
                        seen: Optional[Set[str]] = None) -> Tuple[int, bool]:
    """Bytes of layers not already counted, plus whether the value is exact.

    ``seen`` is shared across every image removed in one collection so layers
    shared by several tags are counted exactly once.
    """
    seen = seen if seen is not None else set()
    total = 0
    exact = True
    for ref in refs:
        mapping = layer_sizes(docker, ref)
        if mapping is None:
            exact = False
            size = docker.ok(["image", "inspect", ref, "--format", "{{.Size}}"])
            try:
                total += int((size or "0").strip())
            except ValueError:
                pass
            continue
        for layer, size in mapping.items():
            if layer in seen:
                continue
            seen.add(layer)
            total += size
    return total, exact


# --------------------------------------------------------------------------- #
# remote verification
# --------------------------------------------------------------------------- #
def _load_remote_cache() -> Dict[str, Any]:
    return _read_json(REMOTE, {}) or {}


def _save_remote_cache(cache: Dict[str, Any]) -> None:
    _atomic_write(REMOTE, cache)


def _remote_verified(docker: Docker, ref: str, cache: Dict[str, Any],
                     timeout: int) -> Tuple[bool, Dict[str, Any]]:
    now = _now()
    entry = cache.get(ref) or {}
    checked = float(entry.get("checked_at") or 0)
    if entry.get("ok") and now - checked < REMOTE_CACHE_OK:
        return True, entry
    if not entry.get("ok") and checked and now - checked < REMOTE_RETRY:
        return False, entry

    _event("GC_PHASE", phase="remote_digest", timeout_seconds=timeout)
    local = docker.local_digests(ref)
    remote = docker.manifest_digests(ref, timeout=timeout)
    if remote is None:
        entry = {"checked_at": now, "ok": False, "error": "registry_unreachable",
                 "local": sorted(local)}
    elif not local:
        entry = {"checked_at": now, "ok": False, "error": "no_local_repo_digest",
                 "remote": sorted(remote)}
    elif remote & local:
        entry = {"checked_at": now, "ok": True, "digest": sorted(remote & local)[0]}
    else:
        entry = {"checked_at": now, "ok": False, "error": "digest_mismatch",
                 "local": sorted(local), "remote": sorted(remote)}
    cache[ref] = entry
    return bool(entry.get("ok")), entry


def _registry_reachable(docker: Docker, timeout: int) -> bool:
    """One cheap probe so an offline registry costs one timeout, not 99."""
    _event("GC_PHASE", phase="registry_reachability", timeout_seconds=min(timeout, 30))
    return docker.manifest_digests("ubuntu:22.04", timeout=min(timeout, 30)) is not None


# --------------------------------------------------------------------------- #
# collector
# --------------------------------------------------------------------------- #
def collect(dry_run: bool = False, min_age: int = DEFAULT_MIN_AGE,
            container_age: int = DEFAULT_CONTAINER_AGE,
            scope: Optional[str] = None,
            allow_public: bool = True,
            only: Optional[Sequence[str]] = None,
            archive_dir: Optional[Path] = None,
            verify_timeout: int = DEFAULT_VERIFY_TIMEOUT) -> Dict[str, Any]:
    """Remove images that are provably idle.  Returns a report dict.

    Public images are eligible by default once nothing references them and their
    tag matches a real remote manifest digest.  ``allow_public=False`` keeps them
    as a manual pin.  If Docker cannot be queried the report is marked
    ``aborted`` and nothing is removed.
    """
    docker = Docker()
    report: Dict[str, Any] = {
        "daemon": None, "dry_run": dry_run, "scope": scope,
        "removed": [], "skipped": [], "held": [], "containers_removed": [],
        "freed_bytes": 0, "freed_exact": True, "aborted": False, "errors": [],
        "registry": "not_checked", "pull": "not_checked",
    }
    _event("GC_PHASE", phase="inventory", dry_run=dry_run, scope=scope)
    if not docker.available():
        report["aborted"] = True
        report["errors"].append("docker_unavailable")
        _event("GC_ABORT", reason="docker_unavailable", scope=scope)
        return report
    report["daemon"] = docker.daemon

    with _exclusive_lock():
        try:
            containers = docker.containers()
            images = docker.images()
        except DockerError as exc:
            report["aborted"] = True
            report["errors"].append(f"docker_query_failed: {exc}")
            _event("GC_ABORT", reason="docker_query_failed", error=str(exc), scope=scope)
            return report

        leases = _read_leases_unlocked()
        protected_refs: Set[str] = set()
        for lease in leases:
            protected_refs.update(lease.get("images") or [])
        queue_refs = _read_queue_unlocked()
        protected_refs.update(queue_refs)
        # Public images are only reclaimed once the whole batch is finished and
        # nothing is queued.  During a batch they are cheap to keep and expensive
        # to re-pull; verifying 89 manifests after every episode would also be
        # needless work.
        host_idle = not leases and not queue_refs

        protected_ids: Set[str] = set()
        for container in containers:
            protected_ids.add(container["image"])
            protected_refs.add(container["image"])

        by_id: Dict[str, List[Dict[str, Any]]] = {}
        for row in images:
            by_id.setdefault(row["id"], []).append(row)

        ledger = ownership()
        remote_cache = _load_remote_cache()
        now = _now()
        candidates: List[Dict[str, Any]] = []
        public_refs: List[str] = []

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

        # 2. decide per image
        for image_id, rows in by_id.items():
            tagged = [r for r in rows if r.get("ref")]
            primary = tagged[0] if tagged else rows[0]
            refs = [r["ref"] for r in tagged]
            record = ledger.get(image_id) or {}
            kind = classify(primary)
            label = refs or image_id
            if only and not _selected(primary, kind, only):
                report["skipped"].append({"image": label, "why": "not_selected"})
                continue
            if image_id in protected_ids or (set(refs) & protected_refs):
                report["skipped"].append({"image": label, "why": "leased_or_in_use"})
                continue
            if _younger_than(primary, min_age):
                report["skipped"].append({"image": label, "why": "younger_than_min_age"})
                continue
            if record.get("status") == "held":
                report["held"].append({"image": label, "why": record.get("why") or "held_by_policy"})
                continue
            if kind == "other":
                report["held"].append({"image": label, "why": "unknown_origin"})
                continue

            if kind == "public":
                if not allow_public:
                    report["held"].append({"image": label, "why": "public_disabled"})
                    continue
                if not host_idle:
                    report["held"].append({"image": label, "why": "batch_still_active"})
                    continue
                public_refs.extend(refs)
                candidates.append({"id": image_id, "refs": refs, "kind": kind,
                                   "label": label, "primary": primary,
                                   "record": record, "needs_remote": True})
                continue

            if kind == "self_built":
                task_source = Path(record["task_source"]) if record.get("task_source") else default_task_source()
                evidence = capture_evidence(docker, image_id, primary.get("ref"),
                                            task_source, record.get("task_id"))
                if evidence["rebuildable"]:
                    candidates.append({"id": image_id, "refs": refs, "kind": kind,
                                       "label": label, "primary": primary,
                                       "record": record, "needs_remote": False})
                    continue
                archived = None
                if archive_dir is not None:
                    archived = archive_image(docker, primary.get("ref") or image_id,
                                             image_id, archive_dir)
                if archived is not None:
                    report.setdefault("archived", []).append(str(archived))
                    candidates.append({"id": image_id, "refs": refs, "kind": kind,
                                       "label": label, "primary": primary,
                                       "record": record, "needs_remote": False})
                    continue
                ledger[image_id] = {**record, "status": "held", "why": "no_rebuild_evidence"}
                report["held"].append({"image": label, "why": "no_rebuild_evidence"})
                continue

            # dangling: only layers this module watched, unless explicitly selected
            if record.get("status") != "owned" and not (only and "dangling" in only):
                report["held"].append({"image": label, "why": "untracked_dangling"})
                continue
            candidates.append({"id": image_id, "refs": refs, "kind": kind,
                               "label": label, "primary": primary,
                               "record": record, "needs_remote": False})

        # 3. re-obtainability: first prove the daemon can pull at all, then
        #    compare the tag's real remote digest with the local one.
        if public_refs:
            if not docker.pull_probe(timeout=90, protected_refs=protected_refs):
                report["pull"] = "unavailable"
                for candidate in candidates:
                    if candidate["needs_remote"]:
                        candidate["verified"] = False
                        candidate["verify_detail"] = [{"error": "pull_unavailable"}]
            elif _registry_reachable(docker, verify_timeout):
                report["pull"] = "ok"
                report["registry"] = "reachable"
                for candidate in candidates:
                    if not candidate["needs_remote"]:
                        continue
                    verified_all = True
                    reasons = []
                    for ref in candidate["refs"]:
                        ok, entry = _remote_verified(docker, ref, remote_cache, verify_timeout)
                        if not ok:
                            verified_all = False
                            reasons.append({"ref": ref, **entry})
                    candidate["verified"] = verified_all
                    candidate["verify_detail"] = reasons
            else:
                report["pull"] = "ok"
                report["registry"] = "unreachable"
                for candidate in candidates:
                    if candidate["needs_remote"]:
                        candidate["verified"] = False
                        candidate["verify_detail"] = [{"error": "registry_unreachable"}]

        # 4. delete
        seen_layers: Set[str] = set()
        for candidate in candidates:
            if candidate.get("needs_remote") and not candidate.get("verified"):
                report["held"].append({"image": candidate["label"],
                                       "why": "remote_manifest_unverified",
                                       "detail": candidate.get("verify_detail")})
                continue
            refs = candidate["refs"]
            size, exact = _unique_layer_bytes(docker, refs or [candidate["id"]],
                                              seen_layers)
            if not exact:
                report["freed_exact"] = False
            if dry_run:
                report["removed"].append({"image": candidate["label"],
                                          "kind": candidate["kind"], "bytes": size})
                report["freed_bytes"] += size
                continue
            if docker.rmi(refs or [candidate["id"]]):
                report["removed"].append({"image": candidate["label"],
                                          "kind": candidate["kind"], "bytes": size})
                report["freed_bytes"] += size
                ledger.pop(candidate["id"], None)
            else:
                report["errors"].append(f"rmi_failed: {candidate['label']}")

        if not dry_run:
            _atomic_write(OWNERS, ledger)
            _save_remote_cache(remote_cache)
            _event("GC", **{k: len(v) if isinstance(v, list) else v
                            for k, v in report.items() if k != "errors"})
    report["protected_leases"] = len(leases)
    return report


def _selected(primary: Dict[str, Any], kind: str, only: Sequence[str]) -> bool:
    repo = str(primary.get("repo") or "")
    return any(token == kind or (token and repo.startswith(token)) for token in only)


# --------------------------------------------------------------------------- #
# verification of protected images
# --------------------------------------------------------------------------- #
def verify_protected() -> Dict[str, Any]:
    """Confirm every leased/queued image still exists after a VM restart."""
    docker = Docker()
    result: Dict[str, Any] = {"ok": True, "missing": [], "checked": [],
                              "docker_available": docker.available()}
    if not result["docker_available"]:
        result["ok"] = False
        return result
    refs: Set[str] = set()
    for lease in live_leases():
        refs.update(lease.get("images") or [])
    refs.update(queued_images())
    for ref in sorted(refs):
        result["checked"].append(ref)
        if docker.image_inspect(ref) is None:
            result["missing"].append(ref)
    # Images explicitly held by policy (self-built without rebuild evidence) are
    # necessary too: a VM restart must not silently lose them.
    for image_id, record in ownership().items():
        if record.get("status") != "held":
            continue
        result["checked"].append(image_id)
        if docker.image_inspect(image_id) is None:
            result["missing"].append(image_id)
    result["ok"] = not result["missing"]
    return result


# --------------------------------------------------------------------------- #
# status
# --------------------------------------------------------------------------- #
def status() -> Dict[str, Any]:
    docker = Docker()
    available = docker.available()
    if not available:
        return {"docker_available": False, "docker_host": docker.host,
                "aborted": True, "error": "docker_unavailable"}
    try:
        images = docker.images()
        containers = docker.containers()
    except DockerError as exc:
        return {"docker_available": True, "docker_host": docker.host,
                "aborted": True, "error": f"docker_query_failed: {exc}"}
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
        "docker_available": True,
        "registry_proxy": docker.proxy,
        "images_total": len(images),
        "images_unique": len({r["id"] for r in images}),
        "containers": len(containers),
        "containers_running": sum(1 for c in containers if c["status"].startswith("Up")),
        "leases": [{"id": l["id"], "job": l.get("job"), "images": l.get("images"),
                    "age_s": int(_now() - float(l.get("created") or 0))} for l in leases],
        "queued_images": sorted(queued_images()),
        "by_kind": summary,
    }


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #
def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(prog="modelrouter.benchmark.docker_lifecycle")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("status", help="print inventory grouped by origin")
    sub.add_parser("verify", help="confirm leased/queued images exist")

    gc = sub.add_parser("gc", help="collect idle images")
    gc.add_argument("--dry-run", action="store_true")
    gc.add_argument("--min-age", type=int, default=DEFAULT_MIN_AGE)
    gc.add_argument("--container-age", type=int, default=DEFAULT_CONTAINER_AGE)
    gc.add_argument("--scope", default=None)
    gc.add_argument("--no-public", action="store_true",
                    help="Keep public task images even when nothing references them")
    gc.add_argument("--include-public", action="store_true",
                    help=argparse.SUPPRESS)  # backwards-compatible no-op
    gc.add_argument("--archive-dir", default=None,
                    help="Verified docker-save destination for self-built images without rebuild evidence")
    gc.add_argument("--verify-timeout", type=int, default=DEFAULT_VERIFY_TIMEOUT)
    gc.add_argument("--only", action="append", default=None,
                    help="Restrict to a repo prefix or an image kind (public/self_built/dangling)")

    args = parser.parse_args(argv)
    if args.command == "status":
        print(json.dumps(status(), ensure_ascii=False, indent=2))
        return 0
    if args.command == "verify":
        result = verify_protected()
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result["ok"] else 3
    report = collect(dry_run=args.dry_run, min_age=args.min_age,
                     container_age=args.container_age, scope=args.scope,
                     allow_public=not args.no_public,
                     only=getattr(args, "only", None),
                     archive_dir=Path(args.archive_dir) if args.archive_dir else None,
                     verify_timeout=args.verify_timeout)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 2 if report.get("aborted") else 0


if __name__ == "__main__":
    sys.exit(main())
