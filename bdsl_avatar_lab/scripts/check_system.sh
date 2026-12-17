#!/usr/bin/env bash
# Read-only report of the machine: OS, CPU, RAM, disk, GPU and driver, tools. Installs nothing.
set -euo pipefail
LAB="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

line() { printf '  %-18s %s\n' "$1" "$2"; }
echo "== System =="
if [[ -r /etc/os-release ]]; then
  # shellcheck disable=SC1091
  . /etc/os-release
  line "OS" "${PRETTY_NAME:-unknown}"
  if [[ "${ID:-}" != "ubuntu" ]]; then echo "  NOTE: the tested target is Ubuntu 22.04 or 24.04."; fi
else
  line "OS" "$(uname -s)"
fi
line "Kernel" "$(uname -r)"
line "Architecture" "$(uname -m)"
if command -v lscpu >/dev/null; then line "CPU" "$(lscpu | sed -n 's/^Model name:[[:space:]]*//p' | head -1)"; fi
line "CPU threads" "$(nproc)"
if [[ -r /proc/meminfo ]]; then line "RAM" "$(awk '/MemTotal/ {printf "%.0f GiB", $2/1048576}' /proc/meminfo)"; fi
line "Free disk (bdsl_avatar_lab)" "$(df -hP "$LAB" | awk 'NR==2 {print $4 " free of " $2}')"

echo "== GPU =="
if command -v nvidia-smi >/dev/null; then
  echo "  number, name, driver, memory total, memory in use (numbers as used by hardware.gpu and --gpu)"
  nvidia-smi --query-gpu=index,name,driver_version,memory.total,memory.used --format=csv,noheader | sed 's/^/  GPU /' || echo "  nvidia-smi failed: the driver may not be loaded (reboot?)"
  cuda_line="$(nvidia-smi 2>/dev/null | grep -o 'CUDA Version: [0-9.]*' || true)"
  line "Driver supports" "${cuda_line:-unknown} (newest CUDA this driver can run; PyTorch brings its own CUDA runtime)"
else
  echo "  nvidia-smi not found: the NVIDIA driver is not installed (see docs/TROUBLESHOOTING.md, 'No NVIDIA driver')."
fi

echo "== Storage =="
echo "  (file system type matters: ext4 is the normal Linux type; vfat/exfat/ntfs/fuseblk are not Linux types)"
paths=("$LAB")
if [[ -x "$LAB/.venv/bin/python" ]]; then
  while IFS= read -r p; do [[ -n "$p" ]] && paths+=("$p"); done < <(cd "$LAB" && PYTHONPATH="$LAB/src" "$LAB/.venv/bin/python" -c \
    'from labpc.common import settings; s = settings(); print(s["dataset"]["video_dir"]); print(s["workspace_dir"])' 2>/dev/null || true)
fi
for p in "${paths[@]}"; do
  q="$p"; while [[ ! -e "$q" && "$q" != "/" ]]; do q="$(dirname "$q")"; done
  df -hPT "$q" 2>/dev/null | awk -v p="$p" 'NR==2 {printf "  %-40s %s on %s (%s), %s free of %s\n", p, $1, $7, $2, $5, $3}'
done
for m in /media/"${USER:-none}"/* /mnt/*; do
  [[ -d "$m" ]] || continue
  df -hPT "$m" 2>/dev/null | awk 'NR==2 {printf "  other drive: %s (%s), %s free of %s\n", $7, $2, $5, $3}'
done

echo "== Tools =="
for tool in uv python3 python3.12 curl git tmux firefox google-chrome chromium; do
  if command -v "$tool" >/dev/null; then line "$tool" "$(command -v "$tool")"
  elif [[ "$tool" == "uv" && -x "$HOME/.local/bin/uv" ]]; then line "$tool" "$HOME/.local/bin/uv (not on PATH yet; open a new terminal)"
  elif [[ "$tool" == "uv" ]]; then line "$tool" "not found (setup.sh offers to install it into ~/.local/bin)"
  else line "$tool" "not found"; fi
done
if command -v nvcc >/dev/null; then line "nvcc" "$(nvcc --version | tail -1)"; else line "nvcc" "not found (not needed: PyTorch brings its own CUDA runtime)"; fi
if [[ -x "$LAB/.venv/bin/python" ]]; then line "bdsl_avatar_lab/.venv" "$("$LAB/.venv/bin/python" --version)"; else line "bdsl_avatar_lab/.venv" "not created yet"; fi
