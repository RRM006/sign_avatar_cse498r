#!/usr/bin/env bash
# Checks the shipped model files. If the MediaPipe model is missing, downloads it from Google's
# official address and accepts it ONLY if its SHA-256 equals the approved one. The avatar is not
# downloaded: copy bdsl_avatar_lab/assets/avatar again from the USB drive if it is missing.
set -euo pipefail
LAB="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CFG="$LAB/config/extraction.yaml"
get() { sed -n "s/^[[:space:]]*$1:[[:space:]]*//p" "$CFG" | head -1; }
MODEL="$LAB/$(get model_file)"
SHA="$(get model_sha256)"
URL="$(get model_url)"

if [[ -f "$MODEL" ]] && [[ "$(sha256sum "$MODEL" | cut -d' ' -f1)" == "$SHA" ]]; then
  echo "MediaPipe model: OK ($(basename "$MODEL"), hash verified)"
else
  echo "MediaPipe model missing or different: $MODEL"
  tmp="$(mktemp)"
  echo "Downloading from $URL ..."
  curl -fL --retry 3 -o "$tmp" "$URL"
  got="$(sha256sum "$tmp" | cut -d' ' -f1)"
  if [[ "$got" != "$SHA" ]]; then
    rm -f "$tmp"
    echo "The downloaded file has a different hash ($got). It is NOT used, because features made with"
    echo "a different model cannot be mixed with the research features. Copy assets/models from the USB drive."
    exit 1
  fi
  mkdir -p "$(dirname "$MODEL")"
  mv "$tmp" "$MODEL"
  echo "MediaPipe model restored and verified."
fi

if [[ -f "$LAB/assets/avatar/Base_Female.vrm" ]]; then
  echo "Avatar: OK (assets/avatar/Base_Female.vrm)"
else
  echo "Avatar missing: copy bdsl_avatar_lab/assets/avatar/Base_Female.vrm from the USB drive."
  exit 1
fi
