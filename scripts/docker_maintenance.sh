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
# This script performs the repair, or a cheap trim-only pass once discard is on.
# It refuses to act while a benchmark or container is active, serializes
# maintenance separately, and holds `gc.lock` only during the VM maintenance
# window. The GC child owns that lock while collecting; the parent never does.
#
# Usage:
#   docker_maintenance.sh --dry-run              # report only, no VM change
#   docker_maintenance.sh                        # full repair (requires idle host)
#   docker_maintenance.sh --trim-only            # GC + guest fstrim, no restart
#   docker_maintenance.sh --no-public            # keep public images this pass
#
# Exit codes: 0 ok, 2 usage, 3 busy, 4 rollback/failed start,
#             5 shutdown failed (VM left running), 6 precondition/query failure,
#             7 post-restart verification failed.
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
GC_LOCK="$ROOT/.runtime/docker-lifecycle/gc.lock"
MAINTENANCE_LOCK="$ROOT/.runtime/docker-lifecycle/maintenance.lock"
LOCK_WAIT_SECONDS=60
DOCKER_API_TIMEOUT=60

DRY=0
TRIM_ONLY=0
ALLOW_PUBLIC=1
for arg in "$@"; do
  case "$arg" in
    --dry-run) DRY=1 ;;
    --trim-only) TRIM_ONLY=1 ;;
    --no-public) ALLOW_PUBLIC=0 ;;
    --force)
      echo "refusing --force: maintenance may only run on a genuinely idle host" >&2
      exit 2 ;;
    *) echo "unknown argument: $arg" >&2; exit 2 ;;
  esac
done

say() { printf '%s %s\n' "$(date '+%F %T')" "$*"; }
abort() {
  code=$1; shift
  say "ABORT($code): $*" >&2
  exit "$code"
}

guest() {
  ssh -i "$GUEST_KEY" -o StrictHostKeyChecking=no -o UserKnownHostsFile="$GUEST_KNOWN" \
      -o BatchMode=yes -o ConnectTimeout=10 -p 12222 root@127.0.0.1 "$@" 8>&- 9>&-
}

qcow_logical() { stat -c %s "$QCOW" 2>/dev/null || echo 0; }
qcow_allocated() {
  blocks=$(stat -c %b "$QCOW" 2>/dev/null || echo 0)
  bsize=$(stat -c %B "$QCOW" 2>/dev/null || echo 512)
  echo $(( blocks * bsize ))
}
qcow_du() { du -B1 "$QCOW" 2>/dev/null | cut -f1 || echo 0; }
host_avail() { df -B1 --output=avail /home 2>/dev/null | tail -1 | tr -d ' '; }

metrics() {
  label=$1
  say "$label qcow2 logical=$(qcow_logical) allocated=$(qcow_allocated) du=$(qcow_du) host_avail=$(host_avail)"
}

docker_ok() {
  DOCKER_HOST="unix://$SOCK" timeout "${DOCKER_API_TIMEOUT}s" docker info --format '{{.ID}}' >/dev/null 2>&1
}

containers() {
  out=$(DOCKER_HOST="unix://$SOCK" timeout "${DOCKER_API_TIMEOUT}s" docker ps -q 2>/dev/null) || return 1
  printf '%s\n' "$out" | sed '/^$/d' | wc -l
}

benchmarks() {
  out=$(pgrep -f "modelrouter\.benchmark" 2>/dev/null) || {
    rc=$?
    if [ "$rc" -eq 1 ]; then echo 0; return 0; fi
    return 1
  }
  printf '%s\n' "$out" | sed '/^$/d' | wc -l
}

wait_guest() {
  i=0
  while [ "$i" -lt 100 ]; do
    if guest true >/dev/null 2>&1; then return 0; fi
    sleep 3
    i=$((i + 1))
  done
  return 1
}

stop_failed_qemu() {
  PID=$(cat "$PIDFILE" 2>/dev/null || echo "")
  [ -n "$PID" ] || return 0
  say "sending TERM to the failed QEMU pid=$PID (never KILL)"
  kill -TERM "$PID" 2>/dev/null || true
  i=0
  while [ -f "$PIDFILE" ] && [ "$i" -lt 30 ]; do
    sleep 1
    i=$((i + 1))
  done
  [ ! -f "$PIDFILE" ]
}

rollback() {
  if [ ! -f "$VM/start.sh.nodiscard" ]; then
    abort 4 "no rollback script; VM is DOWN and needs manual attention"
  fi
  say "rolling back to the previous start script"
  cp -f "$VM/start.sh.nodiscard" "$START"
  if [ -f "$PIDFILE" ] && ! stop_failed_qemu; then
    abort 4 "failed QEMU did not stop after TERM; VM needs manual attention"
  fi
  "$START" 8>&- 9>&- || abort 4 "rollback start failed; VM is DOWN"
  wait_guest || abort 4 "rollback guest did not return; VM needs manual attention"
  say "ROLLBACK OK: VM is running on the old (no-discard) configuration"
  exit 4
}

# ---------------------------------------------------------------- preconditions
[ -f "$START" ] || abort 6 "missing $START"
[ -f "$QCOW" ] || abort 6 "missing $QCOW"
[ -f "$PIDFILE" ] || abort 6 "VM is not running (no pidfile); start it first"
command -v flock >/dev/null 2>&1 || abort 6 "flock is required for maintenance"
mkdir -p "$(dirname "$MAINTENANCE_LOCK")"
exec 8>"$MAINTENANCE_LOCK"
flock -w "$LOCK_WAIT_SECONDS" -x 8 || { say "another maintenance run holds $MAINTENANCE_LOCK; treating as busy"; exit 3; }

check_idle() {
  docker_ok || abort 6 "docker daemon unreachable; refusing to act"
  RUNNING=$(containers) || abort 6 "docker ps failed; refusing to act"
  ACTIVE=$(benchmarks) || abort 6 "cannot count benchmark processes; refusing to act"
  say "containers=$RUNNING benchmark_processes=$ACTIVE"
  [ "$RUNNING" -eq 0 ] || abort 3 "containers are running; maintenance cancelled"
  [ "$ACTIVE" -eq 0 ] || abort 3 "benchmark processes are active; maintenance cancelled"
}

check_ledger_idle() {
  status=$(DOCKER_HOST="unix://$SOCK" "$PY" -m modelrouter.benchmark docker-status 8>&- 9>&-) \
    || abort 6 "Docker lease/queue status failed"
  state=$(printf '%s\n' "$status" | "$PY" -c 'import json,sys; d=json.load(sys.stdin); print("busy" if d.get("leases") or d.get("queued_images") else "idle")' 8>&- 9>&-) \
    || abort 6 "Docker lease/queue status was invalid"
  [ "$state" = idle ] || abort 3 "Docker leases or queued images remain; maintenance cancelled"
}

# The maintenance mutex is distinct from `gc.lock`; the collector child must
# acquire `gc.lock` itself and must not inherit a parent-held collector lock.
check_idle
metrics "before"

# ---------------------------------------------------------------- image reclaim
GC_ARGS=""
[ "$ALLOW_PUBLIC" -eq 1 ] || GC_ARGS="--no-public"
if [ "$DRY" -eq 1 ]; then
  say "dry-run: collecting image report only"
  DOCKER_HOST="unix://$SOCK" "$PY" -m modelrouter.benchmark docker-gc --dry-run $GC_ARGS 8>&- 9>&- \
    || abort 6 "image inventory failed; nothing was changed"
  say "dry-run: skipping shutdown/restart/trim"
  exit 0
fi

say "GC start"
if ! DOCKER_HOST="unix://$SOCK" "$PY" -m modelrouter.benchmark docker-gc $GC_ARGS 8>&- 9>&-; then
  abort 6 "image collection failed; refusing to touch the VM"
fi
say "GC complete; rechecking leases and queue"
check_ledger_idle

# Reacquire only after the GC child released its own lock. Benchmark processes
# that began between stages are counted after this lock, before any VM change.
exec 9>"$GC_LOCK"
flock -w "$LOCK_WAIT_SECONDS" -x 9 || { say "GC/task lock wait timed out; VM left running"; exit 3; }
say "GC lock acquired; rechecking active work before VM maintenance"
check_idle

# ---------------------------------------------------------------- trim only
if [ "$TRIM_ONLY" -eq 1 ]; then
  say "trim-only: trimming the guest filesystem"
  guest "fstrim -v /" || abort 6 "fstrim failed; VM left untouched"
  sleep 3
  metrics "after"
  say "trim-only done"
  exit 0
fi

# ---------------------------------------------------------------- shutdown
BEFORE_LOGICAL=$(qcow_logical)
BEFORE_ALLOC=$(qcow_allocated)
BEFORE_DU=$(qcow_du)
BEFORE_AVAIL=$(host_avail)

say "shutting the guest down cleanly"
guest "sync; poweroff" >/dev/null 2>&1 || say "poweroff command returned nonzero"
i=0
while [ -f "$PIDFILE" ] && [ "$i" -lt 90 ]; do
  sleep 2
  i=$((i + 1))
done
if [ -f "$PIDFILE" ]; then
  # Never escalate to KILL.  A guest that will not power off means we do not
  # understand its state; leave it running and cancel the maintenance.
  say "guest did not power off in 180s; maintenance cancelled, VM left running"
  exit 5
fi

# ---------------------------------------------------------------- restart
say "starting with discard=unmap,detect-zeroes=unmap"
grep -q "discard=unmap" "$START" || abort 6 "$START does not enable discard; refusing to continue"
if ! "$START" 8>&- 9>&-; then
  say "start script failed"
  rollback
fi
if ! wait_guest; then
  say "guest did not come back within 300s"
  rollback
fi
say "guest is up"

# ---------------------------------------------------------------- trim + verify
say "trimming guest filesystem"
guest "fstrim -v /" || say "WARNING: fstrim failed"

sleep 5
AFTER_LOGICAL=$(qcow_logical)
AFTER_ALLOC=$(qcow_allocated)
AFTER_DU=$(qcow_du)
AFTER_AVAIL=$(host_avail)
FREED=$((AFTER_AVAIL - BEFORE_AVAIL))
say "qcow2 logical: $BEFORE_LOGICAL -> $AFTER_LOGICAL bytes"
say "qcow2 allocated: $BEFORE_ALLOC -> $AFTER_ALLOC bytes"
say "qcow2 du: $BEFORE_DU -> $AFTER_DU bytes"
say "host /home available: $BEFORE_AVAIL -> $AFTER_AVAIL (+$FREED bytes)"

if ! docker_ok; then
  say "ERROR: docker daemon did not come back after the restart"
  exit 7
fi
flock -u 9
exec 9>&-
if ! DOCKER_HOST="unix://$SOCK" "$PY" -m modelrouter.benchmark docker-verify 8>&- 9>&-; then
  say "ERROR: a leased or queued image is missing after the restart"
  exit 7
fi

QCOWS=$(find "$VM" -maxdepth 1 -name '*.qcow2' -type f | wc -l)
[ "$QCOWS" -le 1 ] || say "WARNING: $QCOWS qcow2 files in $VM; keep exactly one official disk"

if [ "$FREED" -lt 1073741824 ]; then
  say "less than 1 GiB reclaimed; TRIM was not enough, an offline convert may help:"
  say "  qemu-img convert -O qcow2 -c docker.qcow2 docker.compact.qcow2  (VM stopped)"
  say "  then replace docker.qcow2, verify boot, and keep only the official disk"
else
  say "TRIM reclaimed $FREED bytes on the host; no qcow2 conversion needed"
fi

say "done"
