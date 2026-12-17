#!/usr/bin/env bash
# One-command Lab PC setup. Safe to run again: it only installs what is missing.
#   ./setup.sh            normal setup (asks before installing anything)
#   ./setup.sh --yes      no questions
#   ./setup.sh --cpu-only no GPU PyTorch (only for tests/inference on a machine without NVIDIA)
#   ./setup.sh --no-check install only; skip the final environment check (run_all.sh checks later)
# What it does: 1) machine report  2) missing Ubuntu libraries (sudo)  3) Python 3.12 + pinned
# packages + matching PyTorch in bdsl_avatar_lab/.venv  4) model files check  5) full environment check.
# It never installs or changes the NVIDIA driver or a system CUDA toolkit.
set -euo pipefail
LAB="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
YES=()
PYARGS=()
CHECK=1
for a in "$@"; do
  case "$a" in
    --yes) YES=(--yes); PYARGS+=(--yes) ;;
    --cpu-only) PYARGS+=(--cpu-only) ;;
    --no-check) CHECK=0 ;;
    *) echo "Unknown option: $a"; exit 2 ;;
  esac
done
chmod +x "$LAB"/*.sh "$LAB"/scripts/*.sh 2>/dev/null || true

echo "=== 1/5 Machine report ==="
"$LAB/scripts/check_system.sh"
echo
echo "=== 2/5 Ubuntu libraries ==="
"$LAB/scripts/install_system_deps.sh" "${YES[@]}"
echo
echo "=== 3/5 Python environment ==="
"$LAB/scripts/install_python_env.sh" "${PYARGS[@]}"
echo
echo "=== 4/5 Model files ==="
"$LAB/scripts/restore_assets.sh"
echo
if [[ $CHECK -eq 0 ]]; then
  echo "Setup finished (environment check skipped)."
  exit 0
fi
echo "=== 5/5 Environment check ==="
# shellcheck source=scripts/lib.sh
source "$LAB/scripts/lib.sh"
set +e
(cd "$LAB" && "$PY" -m labpc check)
status=$?
set -e
echo
if [[ $status -eq 0 ]]; then
  echo "Setup finished. Next: docs/MANUAL_SETUP_GUIDE.md step 8 (check the GPUs), or bash run_all.sh for everything."
else
  echo "Setup finished with problems marked FAIL above. Fix them (each line says how) and run ./setup.sh again."
fi
exit $status
