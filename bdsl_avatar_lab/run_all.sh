#!/usr/bin/env bash
# THE ONE COMMAND for the Lab PC. In the bdsl_avatar_lab folder type:   bash run_all.sh
#
# What it does:
#   A. Setup: installs only what is missing (uv, a few Ubuntu libraries, the Python packages, and the
#      PyTorch build for your NVIDIA driver). It may ask for your password once.
#   B. Checks the 5,010 dataset videos in data/raw_videos (or finds their folder on this PC and
#      saves it in config/lab_pc.yaml). An incomplete copy stops here with the missing names.
#   C. Checks the PC and runs the automated tests.
#   D. Starts the long work in the background: MediaPipe preparation -> GPU check -> training
#      (on both GPUs when they are free) -> validation report. You may close the terminal.
# Run it again at any time: it shows the progress, or continues where it stopped.
# When everything has finished, running it again opens the app (the same as ./run_ui.sh).
# It never runs the study freeze or the one-time final test.
#
#   bash run_all.sh               start, or continue after a stop
#   bash run_all.sh --status      show the progress only
#   bash run_all.sh --stop        stop the background work safely (finished work is kept)
#   bash run_all.sh --foreground  run the long work in this terminal instead of the background
set -euo pipefail
LAB="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
MODE=start
for a in "$@"; do
  case "$a" in
    --status) MODE=status ;;
    --stop) MODE=stop ;;
    --foreground) MODE=foreground ;;
    *) echo "Unknown option: $a (use --status, --stop or --foreground)"; exit 2 ;;
  esac
done
chmod +x "$LAB"/*.sh "$LAB"/scripts/*.sh 2>/dev/null || true
cd "$LAB"

line() { printf '%s\n' "------------------------------------------------------------------------"; }

# Process number of the background run, if one is running (needs .venv).
running_pid() {
  local ws lock pid
  ws="$(workspace_dir)"
  lock="$ws/.run_all.lock"
  [[ -f "$lock" ]] || return 0
  pid="$("$PY" -c 'import json,sys; print(json.load(open(sys.argv[1]))["pid"])' "$lock" 2>/dev/null || true)"
  if [[ -n "$pid" ]] && kill -0 "$pid" 2>/dev/null; then echo "$pid"; fi
}

show_status() {
  "$PY" -m labpc status
  local ws latest
  ws="$(workspace_dir)"
  latest="$(ls -t "$ws"/logs/run_all_2*.log 2>/dev/null | head -1 || true)"
  if [[ -n "$latest" ]]; then
    line
    echo "Latest lines of $latest:"
    tail -n 8 "$latest"
  fi
}

# ------------------------------------------------------------------ --status and --stop
if [[ "$MODE" == status || "$MODE" == stop ]]; then
  if [[ ! -x "$LAB/.venv/bin/python" ]]; then echo "Nothing has been set up yet. Start with: bash run_all.sh"; exit 0; fi
  # shellcheck source=scripts/lib.sh
  source "$LAB/scripts/lib.sh"
  if [[ "$MODE" == status ]]; then show_status; exit 0; fi
  pid="$(running_pid)"
  if [[ -z "$pid" ]]; then echo "No background run is running."; exit 0; fi
  echo "Stopping the background run (process $pid). Training saves its progress; this can take up to a minute..."
  kill "$pid"
  for _ in $(seq 1 90); do kill -0 "$pid" 2>/dev/null || break; sleep 1; done
  if kill -0 "$pid" 2>/dev/null; then echo "Still stopping; check again with: bash run_all.sh --status"
  else echo "Stopped. Finished work is kept. Continue later with: bash run_all.sh"; fi
  exit 0
fi

# ------------------------------------------------------------------ already running or finished?
if [[ -x "$LAB/.venv/bin/python" ]]; then
  # shellcheck source=scripts/lib.sh
  source "$LAB/scripts/lib.sh"
  pid="$(running_pid)"
  if [[ -n "$pid" ]]; then
    echo "The background run is already working (process $pid). Progress:"
    line
    show_status
    line
    echo "Nothing else to do now. Check again later with: bash run_all.sh --status"
    exit 0
  fi
  if "$PY" -c 'import sys; from labpc.pipeline import progress; sys.exit(0 if progress().startswith("finished") else 1)' 2>/dev/null; then
    echo "Everything has finished. Opening the app (stop it with Ctrl+C)..."
    exec "$LAB/run_ui.sh"
  fi
fi

# ------------------------------------------------------------------ A. setup
line; echo "A. Setup (installs only what is missing; it may ask for your password)"; line
bash "$LAB/setup.sh" --yes --no-check
# shellcheck source=scripts/lib.sh
source "$LAB/scripts/lib.sh"
need_env

# ------------------------------------------------------------------ B. videos
line; echo "B. Dataset videos"; line
"$PY" -m labpc find-videos

# ------------------------------------------------------------------ C. checks and tests
line; echo "C. Checking this PC and running the automated tests (1-3 minutes)"; line
if ! "$PY" -m labpc check; then
  echo
  echo "STOPPED: the environment check above has a FAIL line. Each FAIL line says how to fix it."
  echo "Fix it, then run bash run_all.sh again (nothing is lost)."
  exit 1
fi
if ! "$PY" -m pytest -q -p no:cacheprovider; then
  echo
  echo "STOPPED: some automated tests failed (see above). This points to a setup problem on this PC."
  echo "See docs/TROUBLESHOOTING.md, fix it, then run bash run_all.sh again."
  exit 1
fi

# ------------------------------------------------------------------ D. the long work
WS="$(workspace_dir)"
mkdir -p "$WS/logs"
LOG="$WS/logs/run_all_$(date +%Y%m%d_%H%M%S).log"
CMD=("$PY" -m labpc run-all)
# Keep the PC from going to sleep while the work runs (only if Ubuntu allows it; nothing is changed permanently).
if command -v systemd-inhibit >/dev/null 2>&1 && \
   systemd-inhibit --what=sleep:idle --who="bdsl_avatar_lab" --why="test" --mode=block true >/dev/null 2>&1; then
  CMD=(systemd-inhibit --what=sleep:idle --who="bdsl_avatar_lab" --why="BdSL preparation and training are running" --mode=block "${CMD[@]}")
fi

if [[ "$MODE" == foreground ]]; then
  line; echo "D. Preparation, GPU check, training and validation report (in this terminal)"; line
  "${CMD[@]}" 2>&1 | tee "$LOG"
  exit "${PIPESTATUS[0]}"
fi

line; echo "D. Starting preparation, GPU check, training and validation report in the background"; line
nohup "${CMD[@]}" >"$LOG" 2>&1 &
PID=$!
sleep 5
if ! kill -0 "$PID" 2>/dev/null; then
  echo "The background run stopped right after starting. Its log says:"
  tail -n 25 "$LOG"
  exit 1
fi
cat <<EOF
Started (process $PID). It keeps running if you close this terminal or log out of the desktop.

  See the progress:         bash run_all.sh --status
  Follow it live:           tail -f "$LOG"      (Ctrl+C stops watching, not the work)
  Stop it safely:           bash run_all.sh --stop
  Continue after a stop,
  a crash or a reboot:      bash run_all.sh
  When it has finished:     ./run_ui.sh   (or bash run_all.sh again) opens the app

The whole run takes about 6 to 24 hours (estimate). The app can be opened at any time with ./run_ui.sh.
EOF
