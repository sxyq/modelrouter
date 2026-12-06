#!/bin/sh
# Idle-window maintenance watcher.
#
# It polls until the host has had no container and no `modelrouter.benchmark`
# process for IDLE_MINUTES in a row, then runs the maintenance script.  Once the
# VM is on discard=unmap it only performs a cheap GC + fstrim pass, so every
# finished batch returns its blocks to the host without another restart.
#
# Safety properties:
#   * a Docker query failure is treated as "busy", never as zero containers;
#   * the idle condition must hold continuously, so a gap between units cannot be
#     mistaken for the end of a batch;
#   * maintenance has a separate mutex; after GC it rechecks leases, queue,
#     containers and benchmark processes before holding gc.lock for VM changes;
#   * .done is written only after a successful maintenance; a failed attempt
#     writes .failed and stops the watcher instead of retrying a risky action;
#   * the watcher itself never kills QEMU or a benchmark.
#
# Usage:
#   docker_maintenance_watch.sh start     # background watcher
#   docker_maintenance_watch.sh status
#   docker_maintenance_watch.sh stop
set -eu

ROOT=${MODELROUTER_ROOT:-/home/syy/路由}
HERE=$(cd "$(dirname "$0")" && pwd)
LOG="$ROOT/.runtime/docker-maintenance.log"
PIDFILE="$ROOT/.runtime/docker-maintenance-watch.pid"
DONE="$ROOT/.runtime/docker-maintenance.done"
FAILED="$ROOT/.runtime/docker-maintenance.failed"

IDLE_MINUTES=${IDLE_MINUTES:-10}
MAX_HOURS=${MAX_HOURS:-72}
POLL=${POLL:-60}
TRIM_COOLDOWN=${TRIM_COOLDOWN:-3600}
SOCK="$ROOT/.runtime/docker-vm/docker.sock"
START="$ROOT/.runtime/docker-vm/start.sh"
QEMU_PIDFILE="$ROOT/.runtime/docker-vm/qemu.pid"
MAINT=${MAINTENANCE_CMD:-$HERE/docker_maintenance.sh}

mkdir -p "$ROOT/.runtime"

now() { date '+%F %T'; }
say() { printf '%s %s\n' "$(now)" "$*" >>"$LOG"; }

containers() {
  if [ -n "${CONTAINERS_CMD:-}" ]; then
    sh -c "$CONTAINERS_CMD" 2>/dev/null || return 1
    return 0
  fi
  out=$(DOCKER_HOST="unix://$SOCK" docker ps -q 2>/dev/null) || return 1
  printf '%s\n' "$out" | sed '/^$/d' | wc -l
}

benchmarks() {
  if [ -n "${BENCHMARKS_CMD:-}" ]; then
    sh -c "$BENCHMARKS_CMD" 2>/dev/null || return 1
    return 0
  fi
  out=$(pgrep -f "modelrouter\.benchmark" 2>/dev/null) || {
    rc=$?
    if [ "$rc" -eq 1 ]; then echo 0; return 0; fi
    return 1
  }
  printf '%s\n' "$out" | sed '/^$/d' | wc -l
}

discard_enabled() {
  # Check the *running* QEMU, not just the start script: a VM started before
  # discard was added still has the old backend even though start.sh is fixed.
  cmd=""
  if [ -f "$QEMU_PIDFILE" ]; then
    qpid=$(cat "$QEMU_PIDFILE" 2>/dev/null || true)
    if [ -n "$qpid" ]; then
      if [ -r "/proc/$qpid/cmdline" ]; then
        cmd=$(tr '\0' ' ' <"/proc/$qpid/cmdline" 2>/dev/null || true)
      else
        cmd=$(ps -o args= -p "$qpid" 2>/dev/null || true)
      fi
      case "$cmd" in
        *discard=unmap*) return 0 ;;
        *) return 1 ;;
      esac
    fi
  fi
  # No running QEMU: the next start will use start.sh, so its config is what matters.
  [ -f "$START" ] && grep -q "discard=unmap" "$START"
}

watch() {
  say "watcher start pid=$$ idle_minutes=$IDLE_MINUTES max_hours=$MAX_HOURS"
  start=$(date +%s)
  idle_since=""
  last_success=0
  while :; do
    elapsed=$(( $(date +%s) - start ))
    if [ "$elapsed" -gt $(( MAX_HOURS * 3600 )) ]; then
      say "giving up: host stayed busy for ${MAX_HOURS}h"
      rm -f "$PIDFILE"
      exit 0
    fi

    if ! c=$(containers); then
      say "docker query failed; treating the host as busy"
      idle_since=""
      sleep "$POLL"
      continue
    fi
    if ! b=$(benchmarks); then
      say "cannot count benchmark processes; treating the host as busy"
      idle_since=""
      sleep "$POLL"
      continue
    fi

    if [ "$c" -eq 0 ] && [ "$b" -eq 0 ]; then
      [ -n "$idle_since" ] || { idle_since=$(date +%s); say "idle window candidate begins"; }
      idle=$(( $(date +%s) - idle_since ))
      if [ "$idle" -ge $(( IDLE_MINUTES * 60 )) ]; then
        if discard_enabled; then
          mode="--trim-only"
        else
          mode=""
        fi
        # A trim-only pass is cheap but pointless more than once an hour.
        if [ -n "$mode" ] && [ $(( $(date +%s) - last_success )) -lt "$TRIM_COOLDOWN" ]; then
          say "idle, but the last trim was less than ${TRIM_COOLDOWN}s ago"
          idle_since=""
          sleep "$POLL"
          continue
        fi
        if discard_enabled; then
          say "idle for ${idle}s; starting trim-only maintenance"
        else
          say "idle for ${idle}s; starting full maintenance (discard not enabled)"
        fi
        rc=0
        # shellcheck disable=SC2086
        "$MAINT" $mode >>"$LOG" 2>&1 || rc=$?
        case "$rc" in
          0)
            say "maintenance finished ok"
            date '+%F %T' >"$DONE"
            rm -f "$FAILED"
            last_success=$(date +%s)
            start=$(date +%s)
            idle_since=""
            ;;
          3)
            say "maintenance found the host busy; idle timer reset"
            idle_since=""
            ;;
          4|5|6|7)
            say "maintenance failed with exit $rc; writing failure state"
            printf '%s exit=%s\n' "$(now)" "$rc" >"$FAILED"
            rm -f "$PIDFILE"
            exit "$rc"
            ;;
          *)
            say "maintenance failed with unexpected exit $rc"
            printf '%s exit=%s\n' "$(now)" "$rc" >"$FAILED"
            rm -f "$PIDFILE"
            exit "$rc"
            ;;
        esac
        if [ "${WATCH_ONCE:-0}" = "1" ]; then
          rm -f "$PIDFILE"
          exit 0
        fi
      fi
    else
      [ -z "$idle_since" ] || say "activity resumed (containers=$c benchmarks=$b); idle timer reset"
      idle_since=""
      # A batch with thousands of queued units can run for weeks; only a host
      # that stays busy without any observed activity for MAX_HOURS is given up.
      start=$(date +%s)
    fi
    sleep "$POLL"
  done
}

case "${1:-status}" in
  start)
    if [ -f "$PIDFILE" ]; then
      old=$(cat "$PIDFILE" 2>/dev/null || echo "")
      if [ -n "$old" ] && kill -0 "$old" 2>/dev/null; then
        echo "already running: $old"
        exit 0
      fi
      rm -f "$PIDFILE"
    fi
    setsid nohup "$0" __run >>/dev/null 2>&1 &
    echo $! >"$PIDFILE"
    echo "watcher started pid=$! log=$LOG"
    ;;
  __run) watch ;;
  status)
    if [ -f "$PIDFILE" ]; then
      pid=$(cat "$PIDFILE")
      if kill -0 "$pid" 2>/dev/null; then
        echo "running pid=$pid"
      else
        echo "stale pidfile ($pid not running)"
      fi
    else
      echo "not running"
    fi
    if discard_enabled; then echo "discard: enabled on the running QEMU"; else echo "discard: NOT enabled on the running QEMU"; fi
    if [ -f "$DONE" ]; then echo "last success: $(cat "$DONE")"; fi
    if [ -f "$FAILED" ]; then echo "last failure: $(cat "$FAILED")"; fi
    if [ -f "$LOG" ]; then tail -n 8 "$LOG"; fi
    ;;
  stop)
    if [ -f "$PIDFILE" ]; then
      kill "$(cat "$PIDFILE")" 2>/dev/null || true
      rm -f "$PIDFILE"
      echo "stopped"
    else
      echo "not running"
    fi
    ;;
  *) echo "usage: $0 {start|status|stop}" >&2; exit 2 ;;
esac
