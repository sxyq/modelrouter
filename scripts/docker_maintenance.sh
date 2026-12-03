#!/bin/sh
# Docker VM / qcow2 idle-window maintenance.
#
# Why this exists
# ---------------
# The guest disk is a qcow2 that was started without `discard=unmap`, so every
# block the guest filesystem released (deleted images, removed containers,
# rotated logs) stays allocated in the host file.  The guest reports the space as
# free and `fstrim` "succeeds", but the host file never shrinks.
#
# Measured on 2026-12-04: `fstrim -v /` inside the guest trimmed 75,416,797,184
# bytes, host docker.qcow2 stayed at 211,176,980,480 bytes.  That is the defect.
#
# This script performs the repair.  It refuses to run while a benchmark is
# active, shuts the VM down cleanly, restarts it with `discard=unmap`, lets the
# guest trim, and reports the host-side reclaim.
#
# Usage:
#   docker_maintenance.sh --dry-run              # report only
#   docker_maintenance.sh                        # repair (requires idle host)
#   docker_maintenance.sh --reclaim-public       # also drop idle public task images
#   docker_maintenance.sh --force                # ignore the active-benchmark guard
set -eu
# Do not force LC_ALL=C: the project path contains Chinese characters and ASCII
# mode makes the venv's site module fail while reading .pth files.
PYTHONUTF8=1
PYTHONIOENCODING=utf-8
export PYTHONUTF8 PYTHONIOENCODING

ROOT=${MODELROUTER_ROOT:-/home/syy/路由}
VM="$ROOT/.runtime/docker-vm"
QCOW="$VM/docker.qcow2"
PIDFILE="$VM/qemu.pid"
GUEST_KEY="$VM/guest_ed25519"
GUEST_KNOWN="$VM/guest_known_hosts"
PY="$ROOT/.runtime/benchmark-venv/bin/python"
SOCK="$VM/docker.sock"
START="$VM/start.sh"

DRY=0
FORCE=0
RECLAIM_PUBLIC=0
INCLUDE=
for arg in "$@"; do
  case "$arg" in
    --dry-run) DRY=1 ;;
    --force) FORCE=1 ;;
    --reclaim-public) RECLAIM_PUBLIC=1 ;;
    *) echo "unknown argument: $arg" >&2; exit 2 ;;
  esac
done

if [ "$RECLAIM_PUBLIC" -eq 1 ]; then INCLUDE="--include-public"; fi

say() { printf '%s %s\n' "$(date '+%F %T')" "$*"; }
fatal() { say "ABORT: $*" >&2; exit 1; }

guest() {
  ssh -i "$GUEST_KEY" -o StrictHostKeyChecking=no -o UserKnownHostsFile="$GUEST_KNOWN" \
      -o BatchMode=yes -o ConnectTimeout=10 -p 12222 root@127.0.0.1 "$@"
}

qsize() { stat -c %s "$QCOW" 2>/dev/null || echo 0; }
host_avail() { df -B1 --output=avail /home | tail -1; }

containers() {
  DOCKER_HOST="unix://$SOCK" docker ps -q 2>/dev/null | wc -l
}

benchmarks() {
  pgrep -fc "modelrouter\.benchmark" 2>/dev/null || true
}

# ---------------------------------------------------------------- preconditions
[ -f "$START" ] || fatal "missing $START"
[ -f "$PIDFILE" ] || fatal "VM is not running (no pidfile); start it first"

RUNNING=$(containers)
ACTIVE=$(benchmarks)
say "containers=$RUNNING benchmark_processes=$ACTIVE"
say "qcow2=$(qsize) host_avail=$(host_avail)"

if [ "$DRY" -eq 0 ] && [ "$FORCE" -eq 0 ]; then
  [ "$RUNNING" -eq 0 ] || fatal "$RUNNING container(s) still running; rerun when the batch is idle"
  [ "$ACTIVE" -eq 0 ] || fatal "$ACTIVE benchmark process(es) active; rerun when the batch is idle"
fi

if [ "$RUNNING" -ne 0 ]; then
  say "containers are running: a restart would kill them; stopping here"
  exit 3
fi

# ---------------------------------------------------------------- image reclaim
if [ "$DRY" -eq 1 ]; then
  say "dry-run: would collect idle images (policy below)"
  DOCKER_HOST="unix://$SOCK" "$PY" -m modelrouter.benchmark docker-gc --dry-run $INCLUDE || true
else
  say "collecting idle images"
  DOCKER_HOST="unix://$SOCK" "$PY" -m modelrouter.benchmark docker-gc $INCLUDE || true
fi

if [ "$DRY" -eq 1 ]; then
  say "dry-run: skipping shutdown/restart/trim"
  exit 0
fi

# ---------------------------------------------------------------- shutdown
BEFORE=$(qsize)
BEFORE_AVAIL=$(host_avail)
say "shutting the guest down cleanly"
guest "sync; poweroff" >/dev/null 2>&1 || true

i=0
while [ -f "$PIDFILE" ] && [ "$i" -lt 90 ]; do
  sleep 2
  i=$((i + 1))
done
if [ -f "$PIDFILE" ]; then
  PID=$(cat "$PIDFILE" 2>/dev/null || echo "")
  say "guest did not power off in 180s; sending TERM to ${PID:-<none>}"
  [ -n "$PID" ] && kill -TERM "$PID" 2>/dev/null || true
  sleep 10
  [ -f "$PIDFILE" ] && kill -KILL "$(cat "$PIDFILE")" 2>/dev/null || true
  sleep 3
fi

# ---------------------------------------------------------------- restart
say "starting with discard=unmap"
grep -q "discard=unmap" "$START" || fatal "$START does not enable discard; refusing to continue"
"$START"

i=0
until guest true >/dev/null 2>&1; do
  sleep 3
  i=$((i + 1))
  if [ "$i" -ge 100 ]; then
    say "guest did not come back within 300s; rolling back to the previous start script"
    if [ -f "$VM/start.sh.nodiscard" ]; then
      cp -f "$VM/start.sh.nodiscard" "$START"
      PID=$(cat "$PIDFILE" 2>/dev/null || echo "")
      if [ -n "$PID" ]; then kill -TERM "$PID" 2>/dev/null || true; sleep 10; fi
      "$START" || fatal "rollback start failed; VM is DOWN and needs manual attention"
      j=0
      until guest true >/dev/null 2>&1; do
        sleep 3
        j=$((j + 1))
        [ "$j" -lt 100 ] || fatal "rollback did not restore the guest; manual attention required"
      done
      say "ROLLBACK OK: VM is running on the old (no-discard) configuration"
      exit 4
    fi
    fatal "no rollback script available; VM is DOWN and needs manual attention"
  fi
done
say "guest is up"

# ---------------------------------------------------------------- trim
say "trimming guest filesystem"
guest "fstrim -v /" || true

sleep 5
AFTER=$(qsize)
AFTER_AVAIL=$(host_avail)
FREED=$((AFTER_AVAIL - BEFORE_AVAIL))
say "qcow2: $BEFORE -> $AFTER bytes"
say "host /home available: $BEFORE_AVAIL -> $AFTER_AVAIL (+$FREED bytes)"

if [ "$FREED" -lt 1073741824 ]; then
  say "less than 1 GiB reclaimed; consider an offline convert:"
  say "  qemu-img convert -O qcow2 -c docker.qcow2 docker.compact.qcow2  (VM stopped)"
  say "  then replace docker.qcow2 and verify boot before deleting the original"
fi

say "done"
