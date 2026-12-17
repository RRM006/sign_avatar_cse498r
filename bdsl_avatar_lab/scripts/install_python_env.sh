#!/usr/bin/env bash
# Creates bdsl_avatar_lab/.venv (Python 3.12) and installs the pinned packages plus a PyTorch build that
# matches the installed NVIDIA driver. Safe to re-run: correct versions are kept, not reinstalled.
#
# Options / environment:
#   --yes                 do not ask questions
#   --cpu-only            install the CPU build of PyTorch (no GPU training)
#   TORCH_VERSION=x.y.z   PyTorch version to install (default: the main project's tested 2.14.1)
#   TORCH_INDEX=name      force a PyTorch build: pypi, cu130, cu128, cu126 or cpu
set -euo pipefail

LAB="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VENV="$LAB/.venv"
PY="$VENV/bin/python"
TORCH_VERSION="${TORCH_VERSION:-2.14.1}"
YES=0
CPU_ONLY=0
for a in "$@"; do
  case "$a" in
    --yes) YES=1 ;;
    --cpu-only) CPU_ONLY=1 ;;
    *) echo "Unknown option: $a"; exit 2 ;;
  esac
done

ask() {  # ask "question" -> returns 0 for yes
  [[ $YES -eq 1 ]] && return 0
  read -r -p "$1 [Y/n] " answer
  [[ "${answer,,}" != "n" ]]
}

# ---------------------------------------------------------------- uv
UV="$(command -v uv || true)"
[[ -z "$UV" && -x "$HOME/.local/bin/uv" ]] && UV="$HOME/.local/bin/uv"
if [[ -z "$UV" ]]; then
  echo "uv (the Python installer used here) is not installed."
  echo "Official installer: curl -LsSf https://astral.sh/uv/install.sh | sh   (installs into ~/.local/bin)"
  ask "Install uv now?" || { echo "Cannot continue without uv."; exit 1; }
  command -v curl >/dev/null || { echo "curl is missing: run scripts/install_system_deps.sh first."; exit 1; }
  curl -LsSf https://astral.sh/uv/install.sh | sh
  UV="$HOME/.local/bin/uv"
  [[ -x "$UV" ]] || { echo "uv installation failed."; exit 1; }
fi
echo "uv: $("$UV" --version)"

# ---------------------------------------------------------------- Python 3.12 virtual environment
if [[ -x "$PY" ]] && "$PY" -c 'import sys; sys.exit(0 if sys.version_info[:2] == (3, 12) else 1)'; then
  echo "Python environment: $("$PY" --version) at $VENV (kept)"
else
  [[ -e "$VENV" ]] && { echo "Existing $VENV is not Python 3.12; recreating it."; rm -rf "$VENV"; }
  echo "Creating $VENV with Python 3.12 (uv downloads Python 3.12 if this system does not have it)..."
  "$UV" venv --python 3.12 "$VENV"
fi

# ---------------------------------------------------------------- pinned packages
echo "Installing the pinned packages (already-correct versions are skipped)..."
"$UV" pip install --python "$PY" -r "$LAB/requirements/lab-linux.txt"

# ---------------------------------------------------------------- PyTorch for this driver
torch_ok() {  # torch_ok WANT_CUDA -> 0 if the installed torch has the right version and works
  "$PY" - "$TORCH_VERSION" "$1" <<'EOF' 2>/dev/null
import sys
import torch
want_version, want_cuda = sys.argv[1], sys.argv[2] == "1"
ok = torch.__version__.split("+")[0] == want_version and (torch.cuda.is_available() if want_cuda else True)
if ok and want_cuda:
    x = torch.ones(8, device="cuda")
    ok = float((x * 2).sum()) == 16.0
sys.exit(0 if ok else 1)
EOF
}

driver_major=""
if command -v nvidia-smi >/dev/null && nvidia-smi >/dev/null 2>&1; then
  driver="$(nvidia-smi --query-gpu=driver_version --format=csv,noheader | head -1)"
  driver_major="${driver%%.*}"
  echo "NVIDIA driver: $driver"
fi

if [[ -n "${TORCH_INDEX:-}" ]]; then
  candidates=("$TORCH_INDEX")
elif [[ $CPU_ONLY -eq 1 ]]; then
  candidates=(cpu)
elif [[ -z "$driver_major" ]]; then
  echo "No working NVIDIA driver found. The GPU is needed for training."
  echo "Install the driver first (docs/TROUBLESHOOTING.md, 'No NVIDIA driver'), reboot, and run ./setup.sh again."
  echo "To continue anyway with a CPU-only PyTorch (inference and tests only): ./setup.sh --cpu-only"
  exit 1
elif (( driver_major >= 580 )); then
  candidates=(pypi cu130 cu128)           # CUDA 13 builds need driver 580+
elif (( driver_major >= 525 )); then
  candidates=(cu128 cu126)                # CUDA 12.x builds run on driver 525+
else
  echo "Driver $driver is too old for current PyTorch CUDA builds (needs 525 or newer, 580+ preferred)."
  echo "Update it with Ubuntu's 'Additional Drivers' tool (or: sudo ubuntu-drivers install), reboot, re-run ./setup.sh."
  echo "This script never changes the driver itself."
  exit 1
fi

want_cuda=1
[[ "${candidates[0]}" == "cpu" ]] && want_cuda=0
if torch_ok "$want_cuda"; then
  echo "PyTorch: $("$PY" -c 'import torch; print(torch.__version__, "CUDA", torch.version.cuda)') already works (kept)"
else
  installed=0
  for c in "${candidates[@]}"; do
    if [[ "$c" == "pypi" ]]; then
      args=("torch==$TORCH_VERSION")
      label="PyPI default build"
    else
      args=("torch==$TORCH_VERSION" --index-url "https://download.pytorch.org/whl/$c")
      label="PyTorch $c build"
    fi
    echo "Trying PyTorch $TORCH_VERSION ($label)..."
    if "$UV" pip install --python "$PY" --reinstall-package torch "${args[@]}"; then
      if torch_ok "$want_cuda"; then installed=1; echo "PyTorch works: $label"; break; fi
      echo "Installed, but the GPU test failed with this build; trying the next one."
    else
      echo "Not available for this build."
    fi
  done
  if [[ $installed -eq 0 ]]; then
    echo
    echo "Could not get a working PyTorch $TORCH_VERSION for driver ${driver:-none}."
    echo "Options: (1) update the NVIDIA driver to 580 or newer and re-run ./setup.sh, or"
    echo "         (2) choose a PyTorch version that has a CUDA 12 build, for example:"
    echo "             TORCH_VERSION=2.9.1 TORCH_INDEX=cu128 ./setup.sh"
    echo "See docs/TROUBLESHOOTING.md 'PyTorch and CUDA'."
    exit 1
  fi
fi

mkdir -p "$LAB/workspace/reports"
"$UV" pip freeze --python "$PY" > "$LAB/workspace/reports/installed_packages.txt"
echo "Installed package list saved to workspace/reports/installed_packages.txt"
