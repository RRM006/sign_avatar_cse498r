#!/usr/bin/env bash
# Installs the few Ubuntu libraries the Python packages need, ONLY if they are missing.
# Needs sudo (administrator) rights. Never touches the NVIDIA driver or CUDA.
#   --yes   do not ask before installing
set -euo pipefail

YES=0
[[ "${1:-}" == "--yes" ]] && YES=1

if ! command -v dpkg >/dev/null || ! command -v apt-get >/dev/null; then
  echo "This is not a Debian/Ubuntu system (no dpkg/apt-get). Install these yourself if imports fail:"
  echo "  curl, ca-certificates, libGL (OpenGL), GLib 2, libEGL, libGLES, PortAudio"
  exit 0
fi

installed() { dpkg-query -W -f='${Status}' "$1" 2>/dev/null | grep -q "install ok installed"; }

# Ubuntu 24.04 renamed some libraries with a t64 suffix; accept either name.
want=()
pick() {  # pick NAME [ALTERNATIVE] -> adds the first available name if none is installed
  for name in "$@"; do installed "$name" && return 0; done
  for name in "$@"; do
    if apt-cache show "$name" >/dev/null 2>&1; then want+=("$name"); return 0; fi
  done
  want+=("$1")
}
pick curl                                  # to download uv
pick ca-certificates                       # secure downloads
pick libgl1                                # OpenCV
pick libglib2.0-0t64 libglib2.0-0          # OpenCV / MediaPipe
pick libegl1                               # MediaPipe
pick libgles2                              # MediaPipe
pick libportaudio2                         # sounddevice (a MediaPipe dependency) loads it on import

if [[ ${#want[@]} -eq 0 ]]; then
  echo "System libraries: all present."
  exit 0
fi
echo "Missing Ubuntu packages: ${want[*]}"
echo "Command: sudo apt-get update && sudo apt-get install -y ${want[*]}"
if [[ $YES -eq 0 ]]; then
  read -r -p "Install them now (needs your sudo password)? [Y/n] " answer
  if [[ "${answer,,}" == "n" ]]; then echo "Skipped. Install them later with the command above."; exit 0; fi
fi
if sudo apt-get update && sudo apt-get install -y "${want[@]}"; then
  echo "System libraries installed."
else
  echo "Could not install them (no administrator rights, or no internet)."
  echo "Setup continues; the environment check will say if something is really missing."
  echo "An administrator can run: sudo apt-get install -y ${want[*]}"
fi
