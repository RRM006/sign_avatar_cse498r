#!/usr/bin/env bash
# Shared helpers for the bdsl_avatar_lab launchers. Sourced, not run directly.
set -euo pipefail

LAB="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PY="$LAB/.venv/bin/python"
export PYTHONPATH="$LAB/src${PYTHONPATH:+:$PYTHONPATH}"
export PYTHONUNBUFFERED=1
export GLOG_minloglevel=2          # hide MediaPipe's informational log lines
export TF_CPP_MIN_LOG_LEVEL=2

say() { printf '%s\n' "$*"; }
die() { printf 'ERROR: %s\n' "$*" >&2; exit 1; }

need_env() {
  [[ -x "$PY" ]] || die "bdsl_avatar_lab/.venv is missing. Run ./setup.sh first."
}

# Workspace folder from config/lab_pc.yaml, or from --workspace if the caller passed one.
workspace_dir() {
  local ws=""
  local args=("$@")
  for ((i = 0; i < ${#args[@]}; i++)); do
    if [[ "${args[$i]}" == "--workspace" && $((i + 1)) -lt ${#args[@]} ]]; then ws="${args[$((i + 1))]}"; fi
  done
  if [[ -n "$ws" ]]; then (cd "$LAB" && "$PY" -c 'import sys,pathlib; print(pathlib.Path(sys.argv[1]).resolve())' "$ws"); return; fi
  "$PY" -c 'from labpc.common import settings; print(settings()["workspace_dir"])'
}

# run_logged NAME ARGS...  -> runs "python -m labpc ARGS" with output on screen AND in a log file.
run_logged() {
  local name="$1"; shift
  local logs; logs="$(workspace_dir "$@")/logs"
  mkdir -p "$logs"
  local file="$logs/${name}_$(date +%Y%m%d_%H%M%S).log"
  say "Log file: $file"
  set +e
  (cd "$LAB" && "$PY" -m labpc "$@") 2>&1 | tee "$file"
  local status="${PIPESTATUS[0]}"
  set -e
  return "$status"
}

# run_background NAME ARGS... -> keeps running after you close the terminal; prints how to follow it.
# Each background job gets its own log and process-number file (two training jobs can run at once,
# one per GPU); NAME.pid always holds the newest one.
run_background() {
  local name="$1"; shift
  local logs; logs="$(workspace_dir "$@")/logs"
  mkdir -p "$logs"
  local stamp; stamp="$(date +%Y%m%d_%H%M%S)"
  local file="$logs/${name}_${stamp}.log"
  local pidfile="$logs/${name}_${stamp}.pid"
  (cd "$LAB" && nohup "$PY" -m labpc "$@" >"$file" 2>&1 &
   echo $! >"$pidfile")
  cp "$pidfile" "$logs/${name}.pid"
  local pid; pid="$(cat "$pidfile")"
  sleep 3
  if ! kill -0 "$pid" 2>/dev/null; then
    say "The job stopped right after starting. Its log says:"
    tail -n 20 "$file"
    return 1
  fi
  say "Started in the background (process $pid). It keeps running if you close this terminal."
  say "Follow progress:   tail -f \"$file\"      (Ctrl+C stops watching, not the job)"
  say "Overall status:    ./status.sh"
  say "Stop it safely:    kill $pid   (finished work is kept; run the same command again to continue)"
}

# split_background_flag ARGS... -> sets BACKGROUND=1 and REST=(args without --background)
split_background_flag() {
  BACKGROUND=0
  REST=()
  for a in "$@"; do
    if [[ "$a" == "--background" ]]; then BACKGROUND=1; else REST+=("$a"); fi
  done
}
