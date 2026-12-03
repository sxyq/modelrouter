"""Tests for the Docker image lifecycle manager.

Run with:  python -m pytest our-project/code/src/modelrouter/benchmark/test_docker_lifecycle.py -q
       or: python our-project/code/src/modelrouter/benchmark/test_docker_lifecycle.py
"""
from __future__ import annotations

import json
import os
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import docker_lifecycle as dl  # noqa: E402


class FakeDocker:
    """Minimal stand-in for the docker CLI."""

    def __init__(self, images, containers=(), history=None, digests=None):
        self._images = images
        self._containers = list(containers)
        self._history = history or {}
        self._digests = digests or {}
        self.removed = []
        self.removed_containers = []
        self.host = "fake://"
        self.daemon = "fake-daemon"

    def images(self):
        return list(self._images)

    def containers(self):
        return list(self._containers)

    def image_history(self, ref):
        return self._history.get(ref, [{"created_by": "/bin/sh -c #(nop) ADD file:x"}])

    def image_inspect(self, ref):
        return {"Id": ref, "RepoTags": [ref], "Config": {}, "RootFS": {"Layers": []},
                "History": self._history.get(ref, [])}

    def rmi(self, ref):
        self.removed.append(ref)
        return True

    def rm_container(self, cid):
        self.removed_containers.append(cid)
        return True

    def ok(self, args, timeout=180):
        if args[:2] == ["image", "inspect"]:
            ref = args[2]
            if args[-1].endswith("RepoDigests}}"):
                return json.dumps(self._digests.get(ref, []))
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
    dl.LOCK = dl.STATE / "gc.lock"
    dl._ensure_state()


def install(fake, monkeypatch):
    monkeypatch.setattr(dl, "Docker", lambda host=None: fake)


def test_public_owned_is_removed(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        fake = FakeDocker([row("sha256:a", "alexgshaw/foo", "20251031")],
                          digests={"alexgshaw/foo:20251031": ["alexgshaw/foo@sha256:deadbeef"]})
        install(fake, monkeypatch)
        dl._atomic_write(dl.OWNERS, {"sha256:a": {"ref": "alexgshaw/foo:20251031",
                                                  "status": "owned"}})
        report = dl.collect(min_age=60)
        assert fake.removed == ["alexgshaw/foo:20251031"], report
        assert report["freed_bytes"] == 1024


def test_public_not_owned_is_held(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        fake = FakeDocker([row("sha256:b", "alexgshaw/bar", "20251031")],
                          digests={"alexgshaw/bar:20251031": ["x@sha256:1"]})
        install(fake, monkeypatch)
        report = dl.collect(min_age=60)
        assert fake.removed == []
        assert any(h["why"] == "public_not_owned_by_this_run" for h in report["held"])


def test_lease_blocks_collection(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        fake = FakeDocker([row("sha256:c", "alexgshaw/baz", "20251031")],
                          digests={"alexgshaw/baz:20251031": ["x@sha256:2"]})
        install(fake, monkeypatch)
        dl._atomic_write(dl.OWNERS, {"sha256:c": {"ref": "alexgshaw/baz:20251031",
                                                  "status": "owned"}})
        lease = dl.acquire(Path("/tmp/iter"), {"job_name": "u1"}, ["alexgshaw/baz:20251031"])
        report = dl.collect(min_age=60)
        assert fake.removed == []
        assert any(s["why"] == "leased_or_in_use" for s in report["skipped"])
        dl.release(lease)
        dl.collect(min_age=60)
        assert fake.removed == ["alexgshaw/baz:20251031"]


def test_container_blocks_collection(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        fake = FakeDocker([row("sha256:d", "alexgshaw/qux", "20251031")],
                          containers=[{"id": "c1", "image": "alexgshaw/qux:20251031",
                                       "status": "Up 2 minutes", "name": "n",
                                       "created_at": ""}],
                          digests={"alexgshaw/qux:20251031": ["x@sha256:3"]})
        install(fake, monkeypatch)
        dl._atomic_write(dl.OWNERS, {"sha256:d": {"ref": "alexgshaw/qux:20251031",
                                                  "status": "owned"}})
        dl.collect(min_age=60)
        assert fake.removed == []


def test_min_age_protects_fresh_image(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        fake = FakeDocker([row("sha256:e", "alexgshaw/fresh", "20251031", age_seconds=10)],
                          digests={"alexgshaw/fresh:20251031": ["x@sha256:4"]})
        install(fake, monkeypatch)
        dl._atomic_write(dl.OWNERS, {"sha256:e": {"ref": "alexgshaw/fresh:20251031",
                                                  "status": "owned"}})
        report = dl.collect(min_age=600)
        assert fake.removed == []
        assert any(s["why"] == "younger_than_min_age" for s in report["skipped"])


def test_self_built_is_held_and_evidence_written(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        fake = FakeDocker([row("sha256:f", "modelrouter-v9-global", "task-1")])
        install(fake, monkeypatch)
        dl._atomic_write(dl.OWNERS, {"sha256:f": {"ref": "modelrouter-v9-global:task-1",
                                                  "status": "owned"}})
        report = dl.collect(min_age=60)
        assert fake.removed == []
        assert any(h["why"] in ("no_rebuild_evidence", "self_built_requires_approval")
                   for h in report["held"])
        files = list((dl.EVIDENCE).glob("*.json"))
        assert files, "evidence must be persisted before any self-built image is considered"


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
                          digests={"alexgshaw/dead:20251031": ["x@sha256:5"]})
        install(fake, monkeypatch)
        dl._atomic_write(dl.LEASES / "dead.json", {
            "id": "dead", "pid": 999999, "created": time.time(), "heartbeat": time.time(),
            "images": ["alexgshaw/dead:20251031"], "job": "gone"})
        dl._atomic_write(dl.OWNERS, {"sha256:h": {"ref": "alexgshaw/dead:20251031",
                                                  "status": "owned"}})
        dl.collect(min_age=60)
        assert fake.removed == ["alexgshaw/dead:20251031"]


def test_queued_unit_protects_image(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        fake = FakeDocker([row("sha256:q", "alexgshaw/queued", "20251031")],
                          digests={"alexgshaw/queued:20251031": ["x@sha256:7"]})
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


def test_dry_run_reports_without_deleting(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        with_state(Path(tmp))
        fake = FakeDocker([row("sha256:i", "alexgshaw/dry", "20251031")],
                          digests={"alexgshaw/dry:20251031": ["x@sha256:6"]})
        install(fake, monkeypatch)
        dl._atomic_write(dl.OWNERS, {"sha256:i": {"ref": "alexgshaw/dry:20251031",
                                                  "status": "owned"}})
        report = dl.collect(dry_run=True, min_age=60)
        assert fake.removed == []
        assert report["removed"] and report["freed_bytes"] == 1024


def main() -> int:
    import pytest  # noqa: F401  (only used when present)
    return 0


if __name__ == "__main__":
    failures = 0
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
    print(f"\n{10 - failures}/10 passed")
    sys.exit(1 if failures else 0)
