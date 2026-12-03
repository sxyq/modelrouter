#!/bin/sh
# Wait for a genuinely idle window, then run the qcow2 repair once.
#
# The benchmark batches currently hold the GPU and the Docker VM; restarting the
# VM to enable discard while they run would destroy the trials.  This watcher
# polls until the host has had no container and no `modelrouter.benchmark`
# process for IDLE_MINUTES in a row, then performs the repair exactly once.
#
# Safety properties:
#   * never runs the repair while anything is active;
#   * requires the idle condition to hold continuously, so a gap between units of
#     a running batch cannot be mistaken for the end of the batch;
#   * gives up after MAX_HOURS and leaves a log rather than acting late;
#   * writes the reason for every decision to the log.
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

IDLE_MINUTES=${IDLE_MINUTES:-10}
MAX_HOURS=${MAX_HOURS:-12}
POLL=${POLL:-60}
SOCK="$ROOT/.runtime/docker-vm/docker.sock"

now() { date '+%F %T'; }
say() { printf '%s %s\n' "$(now)" "$*" >>"$LOG"; }

containers() {
  DOCKER_HOST="unix://$SOCK" docker ps -q 2>/dev/null | wc -l
}
benchmarks() { pgrep -fc "modelrouter\.benchmark" 2>/dev/null || true; }

watch() {
  say "watcher start pid=$$ idle_minutes=$IDLE_MINUTES max_hours=$MAX_HOURS"
  start=$(date +%s)
  idle_since=""
  while :; do
    elapsed=$(( $(date +%s) - start ))
    if [ "$elapsed" -gt $(( MAX_HOURS * 3600 )) ]; then
      say "giving up: still busy after ${MAX_HOURS}h"
      rm -f "$PIDFILE"
      exit 0
    fi
    c=$(containers); b=$(benchmarks)
    if [ "$c" -eq 0 ] && [ "$b" -eq 0 ]; then
      [ -n "$idle_since" ] || { idle_since=$(date +%s); say "idle window candidate begins"; }
      idle=$(( $(date +%s) - idle_since ))
      if [ "$idle" -ge $(( IDLE_MINUTES * 60 )) ]; then
        say "idle for ${idle}s; starting maintenance"
        if "$HERE/docker_maintenance.sh" >>"$LOG" 2>&1; then
          say "maintenance finished ok"
        else
          say "maintenance exited with $?"
        fi
        touch "$DONE"
        rm -f "$PIDFILE"
        exit 0
      fi
    else
      [ -z "$idle_since" ] || say "activity resumed (containers=$c benchmarks=$b); idle timer reset"
      idle_since=""
    fi
    sleep "$POLL"
  done
}

case "${1:-status}" in
  start)
    if [ -f "$PIDFILE" ]; then echo "already running: $(cat "$PIDFILE")"; exit 0; fi
    setsid nohup "$0" __run >>/dev/null 2>&1 &
    echo $! >"$PIDFILE"
    echo "watcher started pid=$! log=$LOG"
    ;;
  __run) watch ;;
  status)
    if [ -f "$PIDFILE" ]; then
      echo "running pid=$(cat "$PIDFILE")"
    else
      echo "not running"
    fi
    if [ -f "$DONE" ]; then echo "last maintenance completed at $(stat -c %y "$DONE" 2>/dev/null)"; fi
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
