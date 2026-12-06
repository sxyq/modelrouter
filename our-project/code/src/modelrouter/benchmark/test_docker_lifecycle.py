"""Tests for the Docker image lifecycle manager.

Run with:  python -m pytest our-project/code/src/modelrouter/benchmark/test_docker_lifecycle.py -q
       or: python our-project/code/src/modelrouter/benchmark/test_docker_lifecycle.py
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import docker_lifecycle as dl  # noqa: E402

WATCHER = Path(__file__).resolve().parents[5] / "scripts" / "docker_maintenance_watch.sh"


class FakeDocker:
    """Minimal stand-in for the docker CLI."""

    def __init__(self, images, containers=(), history=None, digests=None,
                 remote=None, available=True, fail=None, layers=None, pull=True):
        self._images = images
        self._containers = list(containers)
        self._history = history or {}
        self._digests = digests or {}
        self._remote = remote if remote is not None else {}
        self._remote.setdefault("ubuntu:22.04", {"sha256:probe"})
        self._available = available
        self._fail = fail
        self._layers = layers or {}
        self._pull = pull
        self.removed = []
        self.removed_containers = []
        self.host = "fake://"
        self.daemon = "fake-daemon"
        self.proxy = None

    def available(self):
        return self._available

    def images(self):
        if self._fail == "images":
            raise dl.DockerError("images query failed")
        return list(self._images)

    def containers(self):
        if self._fail == "containers":
            raise dl.DockerError("containers query failed")
        return list(self._containers)

    def image_layers(self, ref):
        return self._layers.get(ref, [f"layer:{ref}"])

    def image_history(self, ref):
        return self._history.get(ref, [{"created_by": "/bin/sh -c #(nop) ADD file:x",
                                        "size": "1024B"}])

    def image_inspect(self, ref):
        return {"Id": ref, "RepoTags": [ref], "Config": {}, "RootFS": {"Layers": []},
                "History": self._history.get(ref, [])}

    def local_digests(self, ref):
        found = set()
        for item in self._digests.get(ref, []):
            if "@sha256:" in item:
                found.add(item.split("@", 1)[1])
        return found

    def manifest_digests(self, ref, timeout=45):
        value = self._remote.get(ref)
        return set(value) if value else None

    def pull_probe(self, ref="hello-world:latest", timeout=90, protected_refs=()):
        return self._pull

    def rmi(self, refs):
        self.removed.append(list(refs) if isinstance(refs, (list, tuple)) else [refs])
        return True

    def rm_container(self, cid):
        self.removed_containers.append(cid)
        return True

    def run(self, args, timeout=180, env=None):
        class Result:
            returncode = 1
            stdout = ""
            stderr = "not supported"
        return Result()

    def ok(self, args, timeout=180):
        if args[:2] == ["image", "inspect"]:
            return "1024"
        return ""


def row(image_id, repo, tag, age_seconds=7200):
    ts = time.time() - age_seconds
    return {"id": image_id, "repo": repo, "tag": tag, "ref": f"{repo}:{tag}",
            "created_at": "", "created_ts": ts}


def with_state(tmp: Path):
    dl.STATE = tmp / "state"
    dl.LEASES = dl.STATE / "leases"
    dl.EVIDENCE = dl.STATE / "evidence"
    dl.EVENTS = dl.STATE / "events.jsonl"
    dl.OWNERS = dl.STATE / "owners.json"
    dl.QUEUED = dl.STATE / "queued"
    dl.REMOTE = dl.STATE / "remote.json"
    dl.ARCHIVES = dl.STATE / "archives"
    dl.LOCK = dl.STATE / "gc.lock"
    dl._ensure_state()


def install(fake, monkeypatch):
    monkeypatch.setattr(dl, "Docker", lambda host=None: fake)


def digest(ref):
    return [f"{ref.split(':')[0]}@sha256:{'a' * 64}"]


def test_public_owned_is_removed(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        fake = FakeDocker([row("sha256:a", "alexgshaw/foo", "20251031")],
                          digests={"alexgshaw/foo:20251031": digest("alexgshaw/foo:20251031")},
                          remote={"alexgshaw/foo:20251031": {"sha256:" + "a" * 64}})
        install(fake, monkeypatch)
        dl._atomic_write(dl.OWNERS, {"sha256:a": {"ref": "alexgshaw/foo:20251031",
                                                  "status": "owned"}})
        report = dl.collect(min_age=60)
        assert fake.removed == [["alexgshaw/foo:20251031"]], report
        assert report["freed_bytes"] == 1024


def test_historic_public_image_is_removed_without_ownership(monkeypatch):
    """The 89 Terminal-Bench images predate this module and have no ledger entry."""
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        fake = FakeDocker([row("sha256:old", "alexgshaw/historic", "20251031")],
                          digests={"alexgshaw/historic:20251031": digest("alexgshaw/historic:20251031")},
                          remote={"alexgshaw/historic:20251031": {"sha256:" + "a" * 64}})
        install(fake, monkeypatch)
        report = dl.collect(min_age=60)
        assert fake.removed == [["alexgshaw/historic:20251031"]], report
        assert not report["held"]


def test_public_remote_digest_mismatch_is_held(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        fake = FakeDocker([row("sha256:m", "alexgshaw/mismatch", "20251031")],
                          digests={"alexgshaw/mismatch:20251031": ["x@sha256:" + "b" * 64]},
                          remote={"alexgshaw/mismatch:20251031": {"sha256:" + "c" * 64}})
        install(fake, monkeypatch)
        report = dl.collect(min_age=60)
        assert fake.removed == []
        assert any(h["why"] == "remote_manifest_unverified" for h in report["held"])


def test_public_registry_unreachable_is_held(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        fake = FakeDocker([row("sha256:u", "alexgshaw/offline", "20251031")],
                          digests={"alexgshaw/offline:20251031": digest("alexgshaw/offline:20251031")},
                          remote={"ubuntu:22.04": None})
        install(fake, monkeypatch)
        report = dl.collect(min_age=60)
        assert fake.removed == []
        assert report["registry"] == "unreachable"
        assert any(h["why"] == "remote_manifest_unverified" for h in report["held"])


def test_public_pull_unavailable_is_held(monkeypatch):
    """A matching manifest is not enough if the daemon cannot actually pull."""
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        fake = FakeDocker([row("sha256:p", "alexgshaw/nopull", "20251031")],
                          digests={"alexgshaw/nopull:20251031": digest("alexgshaw/nopull:20251031")},
                          remote={"alexgshaw/nopull:20251031": {"sha256:" + "a" * 64}},
                          pull=False)
        install(fake, monkeypatch)
        report = dl.collect(min_age=60)
        assert fake.removed == []
        assert report["pull"] == "unavailable"
        assert any(h["why"] == "remote_manifest_unverified" for h in report["held"])


def test_docker_unavailable_blocks_everything(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        fake = FakeDocker([row("sha256:x", "alexgshaw/foo", "20251031")],
                          available=False)
        install(fake, monkeypatch)
        report = dl.collect(min_age=60)
        assert fake.removed == []
        assert report["aborted"] is True
        assert "docker_unavailable" in report["errors"]


def test_docker_query_failure_blocks_deletion(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        fake = FakeDocker([row("sha256:y", "alexgshaw/foo", "20251031")],
                          fail="containers")
        install(fake, monkeypatch)
        report = dl.collect(min_age=60)
        assert fake.removed == []
        assert report["aborted"] is True
        assert any("docker_query_failed" in e for e in report["errors"])


def test_lease_blocks_collection(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        fake = FakeDocker([row("sha256:c", "alexgshaw/baz", "20251031")],
                          digests={"alexgshaw/baz:20251031": digest("alexgshaw/baz:20251031")},
                          remote={"alexgshaw/baz:20251031": {"sha256:" + "a" * 64}})
        install(fake, monkeypatch)
        dl._atomic_write(dl.OWNERS, {"sha256:c": {"ref": "alexgshaw/baz:20251031",
                                                  "status": "owned"}})
        lease = dl.acquire(Path("/tmp/iter"), {"job_name": "u1"}, ["alexgshaw/baz:20251031"])
        report = dl.collect(min_age=60)
        assert fake.removed == []
        assert any(s["why"] == "leased_or_in_use" for s in report["skipped"])
        dl.release(lease)
        dl.collect(min_age=60)
        assert fake.removed == [["alexgshaw/baz:20251031"]]


def test_long_lived_lease_survives_ttl(monkeypatch):
    """A benchmark running longer than ORPHAN_TTL must keep its image pinned."""
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        fake = FakeDocker([row("sha256:long", "alexgshaw/long", "20251031")],
                          digests={"alexgshaw/long:20251031": digest("alexgshaw/long:20251031")},
                          remote={"alexgshaw/long:20251031": {"sha256:" + "a" * 64}})
        install(fake, monkeypatch)
        dl._atomic_write(dl.LEASES / "long.json", {
            "id": "long", "pid": os.getpid(), "pid_start": dl._proc_start(os.getpid()),
            "created": time.time() - dl.ORPHAN_TTL * 4, "images": ["alexgshaw/long:20251031"]})
        report = dl.collect(min_age=60)
        assert fake.removed == []
        assert any(s["why"] == "leased_or_in_use" for s in report["skipped"])


def test_queue_entry_survives_ttl(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        fake = FakeDocker([row("sha256:q2", "alexgshaw/q2", "20251031")],
                          digests={"alexgshaw/q2:20251031": digest("alexgshaw/q2:20251031")},
                          remote={"alexgshaw/q2:20251031": {"sha256:" + "a" * 64}})
        install(fake, monkeypatch)
        dl._atomic_write(dl.QUEUED / "iter.json", {
            "iteration": "/tmp/iter", "pid": os.getpid(),
            "pid_start": dl._proc_start(os.getpid()),
            "updated": time.time() - dl.ORPHAN_TTL * 4,
            "images": ["alexgshaw/q2:20251031"]})
        report = dl.collect(min_age=60)
        assert fake.removed == []
        assert any(s["why"] == "leased_or_in_use" for s in report["skipped"])


def test_container_blocks_collection(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        fake = FakeDocker([row("sha256:d", "alexgshaw/qux", "20251031")],
                          containers=[{"id": "c1", "image": "alexgshaw/qux:20251031",
                                       "status": "Up 2 minutes", "name": "n",
                                       "created_at": ""}],
                          digests={"alexgshaw/qux:20251031": digest("alexgshaw/qux:20251031")},
                          remote={"alexgshaw/qux:20251031": {"sha256:" + "a" * 64}})
        install(fake, monkeypatch)
        dl._atomic_write(dl.OWNERS, {"sha256:d": {"ref": "alexgshaw/qux:20251031",
                                                  "status": "owned"}})
        dl.collect(min_age=60)
        assert fake.removed == []


def test_min_age_protects_fresh_image(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        fake = FakeDocker([row("sha256:e", "alexgshaw/fresh", "20251031", age_seconds=10)],
                          digests={"alexgshaw/fresh:20251031": digest("alexgshaw/fresh:20251031")},
                          remote={"alexgshaw/fresh:20251031": {"sha256:" + "a" * 64}})
        install(fake, monkeypatch)
        dl._atomic_write(dl.OWNERS, {"sha256:e": {"ref": "alexgshaw/fresh:20251031",
                                                  "status": "owned"}})
        report = dl.collect(min_age=600)
        assert fake.removed == []
        assert any(s["why"] == "younger_than_min_age" for s in report["skipped"])


def test_self_built_without_evidence_is_held(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        fake = FakeDocker([row("sha256:f", "modelrouter-v9-global", "task-1")])
        install(fake, monkeypatch)
        dl._atomic_write(dl.OWNERS, {"sha256:f": {"ref": "modelrouter-v9-global:task-1",
                                                  "status": "owned"}})
        report = dl.collect(min_age=60)
        assert fake.removed == []
        assert any(h["why"] == "no_rebuild_evidence" for h in report["held"])
        files = list((dl.EVIDENCE).glob("*.json"))
        assert files, "evidence must be persisted before any self-built image is considered"


def test_self_built_rebuildable_is_removed(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        with_state(root)
        task_source = root / "tasks"
        (task_source / "t1" / "environment").mkdir(parents=True)
        (task_source / "t1" / "environment" / "Dockerfile").write_text("FROM scratch\n")
        fake = FakeDocker([row("sha256:r", "modelrouter-v9-global", "t1")])
        install(fake, monkeypatch)
        dl._atomic_write(dl.OWNERS, {"sha256:r": {
            "ref": "modelrouter-v9-global:t1", "status": "owned",
            "task_id": "t1", "task_source": str(task_source)}})
        report = dl.collect(min_age=60)
        assert fake.removed == [["modelrouter-v9-global:t1"]], report


def test_unknown_origin_is_held(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        fake = FakeDocker([row("sha256:g", "someorg/custom", "v1")])
        install(fake, monkeypatch)
        dl._atomic_write(dl.OWNERS, {"sha256:g": {"ref": "someorg/custom:v1", "status": "owned"}})
        report = dl.collect(min_age=60)
        assert fake.removed == []
        assert any(h["why"] == "unknown_origin" for h in report["held"])


def test_dead_lease_is_reaped(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        fake = FakeDocker([row("sha256:h", "alexgshaw/dead", "20251031")],
                          digests={"alexgshaw/dead:20251031": digest("alexgshaw/dead:20251031")},
                          remote={"alexgshaw/dead:20251031": {"sha256:" + "a" * 64}})
        install(fake, monkeypatch)
        dl._atomic_write(dl.LEASES / "dead.json", {
            "id": "dead", "pid": 999999, "created": time.time(), "heartbeat": time.time(),
            "images": ["alexgshaw/dead:20251031"], "job": "gone"})
        dl._atomic_write(dl.OWNERS, {"sha256:h": {"ref": "alexgshaw/dead:20251031",
                                                  "status": "owned"}})
        dl.collect(min_age=60)
        assert fake.removed == [["alexgshaw/dead:20251031"]]


def test_queued_unit_protects_image(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        fake = FakeDocker([row("sha256:q", "alexgshaw/queued", "20251031")],
                          digests={"alexgshaw/queued:20251031": digest("alexgshaw/queued:20251031")},
                          remote={"alexgshaw/queued:20251031": {"sha256:" + "a" * 64}})
        install(fake, monkeypatch)
        dl._atomic_write(dl.OWNERS, {"sha256:q": {"ref": "alexgshaw/queued:20251031",
                                                  "status": "owned"}})
        dl._atomic_write(dl.QUEUED / "iter.json", {
            "iteration": "/tmp/iter", "pid": os.getpid(),
            "pid_start": dl._proc_start(os.getpid()), "updated": time.time(),
            "images": ["alexgshaw/queued:20251031"]})
        report = dl.collect(min_age=60)
        assert fake.removed == []
        assert any(s["why"] == "leased_or_in_use" for s in report["skipped"])


def test_shared_layers_are_counted_once(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        shared = ["layer:shared"]
        fake = FakeDocker([row("sha256:s1", "alexgshaw/one", "20251031"),
                           row("sha256:s2", "alexgshaw/two", "20251031")],
                          digests={
                              "alexgshaw/one:20251031": digest("alexgshaw/one:20251031"),
                              "alexgshaw/two:20251031": digest("alexgshaw/two:20251031")},
                          remote={
                              "alexgshaw/one:20251031": {"sha256:" + "a" * 64},
                              "alexgshaw/two:20251031": {"sha256:" + "a" * 64}},
                          layers={"alexgshaw/one:20251031": shared,
                                  "alexgshaw/two:20251031": shared})
        install(fake, monkeypatch)
        report = dl.collect(min_age=60)
        assert len(fake.removed) == 2
        assert report["freed_bytes"] == 1024, report


def test_dry_run_reports_without_deleting(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        fake = FakeDocker([row("sha256:i", "alexgshaw/dry", "20251031")],
                          digests={"alexgshaw/dry:20251031": digest("alexgshaw/dry:20251031")},
                          remote={"alexgshaw/dry:20251031": {"sha256:" + "a" * 64}})
        install(fake, monkeypatch)
        dl._atomic_write(dl.OWNERS, {"sha256:i": {"ref": "alexgshaw/dry:20251031",
                                                  "status": "owned"}})
        report = dl.collect(dry_run=True, min_age=60)
        assert fake.removed == []
        assert report["removed"] and report["freed_bytes"] == 1024


def test_verify_protected_checks_held_images(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        fake = FakeDocker([row("sha256:held", "modelrouter-v9-global", "t1")])
        install(fake, monkeypatch)
        dl._atomic_write(dl.OWNERS, {"sha256:held": {
            "status": "held", "why": "no_rebuild_evidence"}})
        result = dl.verify_protected()
        assert result["ok"] is True
        assert "sha256:held" in result["checked"]


def test_task_start_waits_for_exclusive_maintenance_lock(monkeypatch):
    """A unit cannot start between maintenance's idle check and its VM restart."""
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        holder = subprocess.Popen(
            [sys.executable, "-c",
             "import fcntl,sys,time; f=open(sys.argv[1],'a+'); "
             "fcntl.flock(f,fcntl.LOCK_EX); print('locked',flush=True); time.sleep(1.2)",
             str(dl.LOCK)],
            stdout=subprocess.PIPE, text=True)
        try:
            assert holder.stdout.readline().strip() == "locked"
            started = time.time()
            lease = dl.acquire(Path("/tmp/iter"), {"job_name": "u"}, ["alexgshaw/x:1"])
            elapsed = time.time() - started
            assert elapsed >= 0.8, f"acquire returned after {elapsed:.2f}s while the lock was held"
            dl.release(lease)
        finally:
            holder.kill()
            holder.wait()


def test_gc_lock_wait_is_bounded(monkeypatch):
    import pytest

    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        holder = subprocess.Popen(
            [sys.executable, "-c",
             "import fcntl,sys,time; f=open(sys.argv[1],'a+'); "
             "fcntl.flock(f,fcntl.LOCK_EX); print('locked',flush=True); time.sleep(2)",
             str(dl.LOCK)], stdout=subprocess.PIPE, text=True)
        try:
            assert holder.stdout.readline().strip() == "locked"
            monkeypatch.setattr(dl, "LOCK_WAIT_SECONDS", 0.05)
            with pytest.raises(dl.DockerError, match="timed out waiting"):
                with dl._exclusive_lock():
                    pass
        finally:
            holder.kill()
            holder.wait()


def test_docker_api_timeout_aborts_collection(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        docker = dl.Docker(host="fake://daemon")

        def timed_out(argv, **kwargs):
            assert kwargs["timeout"] == 60
            raise subprocess.TimeoutExpired(argv, kwargs["timeout"])

        monkeypatch.setattr(dl, "Docker", lambda: docker)
        monkeypatch.setattr(dl.subprocess, "run", timed_out)
        report = dl.collect()
        assert report["aborted"] is True
        assert report["errors"] == ["docker_unavailable"]
        assert report["removed"] == []


def test_pull_probe_timeout_is_unavailable(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        docker = dl.Docker(host="fake://daemon")
        calls = []

        def timed_out(argv, **kwargs):
            calls.append((argv[1], kwargs["timeout"]))
            raise subprocess.TimeoutExpired(argv, kwargs["timeout"])

        monkeypatch.setattr(dl.subprocess, "run", timed_out)
        assert docker.pull_probe(timeout=0.05) is False
        assert calls == [("image", 60)]


def test_pull_probe_keeps_a_leased_or_queued_probe_image(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        docker = dl.Docker(host="fake://daemon")
        calls = []

        def run(argv, **kwargs):
            calls.append(argv[1])
            if argv[1:3] == ["image", "inspect"]:
                return subprocess.CompletedProcess(argv, 1, "", "Error response: No such image: hello-world:latest")
            return subprocess.CompletedProcess(argv, 0, "pulled", "")

        monkeypatch.setattr(dl.subprocess, "run", run)
        assert docker.pull_probe(protected_refs={"hello-world:latest"}) is True
        assert calls == ["image", "pull"]


def test_maintenance_rechecks_queue_without_nested_gc_lock():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        runtime = root / ".runtime"
        vm = runtime / "docker-vm"
        bin_dir = root / "bin"
        python = runtime / "benchmark-venv" / "bin" / "python"
        vm.mkdir(parents=True)
        bin_dir.mkdir()
        python.parent.mkdir(parents=True)
        (vm / "docker.qcow2").touch()
        (vm / "qemu.pid").write_text("123456789\n")
        (vm / "guest_ed25519").touch()
        (vm / "guest_known_hosts").touch()
        start_marker = root / "start-ran"
        (vm / "start.sh").write_text(f"#!/bin/sh\ntouch '{start_marker}'\n")

        flock = bin_dir / "flock"
        flock.write_text(f"""#!/bin/sh
exec {sys.executable!r} -c 'import fcntl,os,sys,time
a=sys.argv[1:]
fd=int(a[-1])
if "-u" in a: fcntl.flock(fd,fcntl.LOCK_UN); raise SystemExit(0)
t=time.monotonic()+float(a[a.index("-w")+1])
while True:
 try: fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB); break
 except BlockingIOError:
  if time.monotonic()>=t: raise SystemExit(1)
  time.sleep(.01)' "$@"
""" )
        (bin_dir / "timeout").write_text("#!/bin/sh\nshift\nexec \"$@\"\n")
        (bin_dir / "docker").write_text("#!/bin/sh\ncase \"$1\" in info) printf fake;; ps) :;; *) exit 1;; esac\n")
        (bin_dir / "pgrep").write_text("#!/bin/sh\nexit 1\n")
        python.write_text(f"""#!/bin/sh
REAL_PY={sys.executable!r}
if [ "$1" = -c ]; then exec "$REAL_PY" "$@"; fi
if [ "$3" = docker-gc ]; then
  exec "$REAL_PY" -c 'import fcntl,os,sys
p=os.path.join(os.environ["MODELROUTER_ROOT"],".runtime/docker-lifecycle/gc.lock")
f=open(p,"a+"); fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)'
fi
if [ "$3" = docker-status ]; then
  printf '{{"leases":[],"queued_images":["new-task-image"]}}\\n'
  exit 0
fi
exit 2
""")
        for path in (flock, bin_dir / "timeout", bin_dir / "docker", bin_dir / "pgrep", python):
            path.chmod(0o755)

        env = {**os.environ, "MODELROUTER_ROOT": str(root),
               "PATH": f"{bin_dir}:{os.environ['PATH']}"}
        maintenance = Path(__file__).resolve().parents[5] / "scripts" / "docker_maintenance.sh"
        proc = subprocess.run(["/bin/sh", str(maintenance)], env=env,
                              capture_output=True, text=True, timeout=20)
        assert proc.returncode == 3, proc.stdout + proc.stderr
        assert "queued images remain" in proc.stderr
        assert (vm / "qemu.pid").exists()
        assert not start_marker.exists()


def test_watcher_success_writes_done_only_on_success(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / ".runtime").mkdir(parents=True)
        env = {**os.environ,
               "MODELROUTER_ROOT": str(root),
               "IDLE_MINUTES": "0", "POLL": "1", "MAX_HOURS": "1",
               "CONTAINERS_CMD": "echo 0", "BENCHMARKS_CMD": "echo 0",
               "MAINTENANCE_CMD": "true", "WATCH_ONCE": "1"}
        proc = subprocess.run(["/bin/sh", str(WATCHER), "__run"], env=env,
                              capture_output=True, text=True, timeout=30)
        assert proc.returncode == 0, proc.stderr
        assert (root / ".runtime" / "docker-maintenance.done").exists()
        assert not (root / ".runtime" / "docker-maintenance.failed").exists()


def test_watcher_failure_does_not_write_done(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / ".runtime").mkdir(parents=True)
        env = {**os.environ,
               "MODELROUTER_ROOT": str(root),
               "IDLE_MINUTES": "0", "POLL": "1", "MAX_HOURS": "1",
               "CONTAINERS_CMD": "echo 0", "BENCHMARKS_CMD": "echo 0",
               "MAINTENANCE_CMD": "false", "WATCH_ONCE": "1"}
        proc = subprocess.run(["/bin/sh", str(WATCHER), "__run"], env=env,
                              capture_output=True, text=True, timeout=30)
        assert proc.returncode != 0
        assert not (root / ".runtime" / "docker-maintenance.done").exists()
        assert (root / ".runtime" / "docker-maintenance.failed").exists()


def test_watcher_discard_checks_running_qemu(monkeypatch):
    """start.sh may say discard=unmap while the running QEMU predates it."""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        vm = root / ".runtime" / "docker-vm"
        vm.mkdir(parents=True)
        (vm / "start.sh").write_text("-drive file=x,discard=unmap,detect-zeroes=unmap\n")
        env = {**os.environ, "MODELROUTER_ROOT": str(root)}
        old = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(20)"])
        try:
            (vm / "qemu.pid").write_text(str(old.pid))
            proc = subprocess.run(["/bin/sh", str(WATCHER), "status"], env=env,
                                  capture_output=True, text=True, timeout=20)
            assert "NOT enabled" in proc.stdout, proc.stdout
        finally:
            old.kill()
            old.wait()
        if Path("/proc/self/cmdline").exists():
            new = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(20)",
                                    "discard=unmap"])
            try:
                (vm / "qemu.pid").write_text(str(new.pid))
                proc = subprocess.run(["/bin/sh", str(WATCHER), "status"], env=env,
                                      capture_output=True, text=True, timeout=20)
                assert "enabled on the running QEMU" in proc.stdout, proc.stdout
            finally:
                new.kill()
                new.wait()


def main() -> int:
    import pytest  # noqa: F401  (only used when present)
    return 0


if __name__ == "__main__":
    failures = 0
    total = 0
    class _MP:
        def __init__(self):
            self._undo = []

        def setattr(self, obj, name, value):
            self._undo.append((obj, name, getattr(obj, name)))
            setattr(obj, name, value)

        def undo(self):
            for obj, name, value in reversed(self._undo):
                setattr(obj, name, value)
    for name, func in sorted(globals().items()):
        if not name.startswith("test_") or not callable(func):
            continue
        total += 1
        mp = _MP()
        try:
            func(mp)
            print(f"PASS {name}")
        except AssertionError as exc:
            failures += 1
            print(f"FAIL {name}: {exc}")
        except Exception as exc:  # noqa: BLE001
            failures += 1
            print(f"ERROR {name}: {type(exc).__name__}: {exc}")
        finally:
            mp.undo()
    print(f"\n{total - failures}/{total} passed")
    sys.exit(1 if failures else 0)
