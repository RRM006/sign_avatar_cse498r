#!/usr/bin/env bash
# OPTIONAL: save offline copies of the three.js / three-vrm files the avatar page uses, so the app
# also works without internet. Without this, the browser loads them from cdn.jsdelivr.net.
# After it finishes, ./run_ui.sh uses web/vendor automatically.
set -euo pipefail
LAB="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
V="$LAB/web/vendor"
THREE="https://cdn.jsdelivr.net/npm/three@0.186.1"
VRM="https://cdn.jsdelivr.net/npm/@pixiv/three-vrm@3.5.5"
files=(
  "$THREE/build/three.module.js|three.module.js"
  "$THREE/build/three.core.js|three.core.js"
  "$THREE/examples/jsm/loaders/GLTFLoader.js|jsm/loaders/GLTFLoader.js"
  "$THREE/examples/jsm/utils/BufferGeometryUtils.js|jsm/utils/BufferGeometryUtils.js"
  "$THREE/examples/jsm/utils/SkeletonUtils.js|jsm/utils/SkeletonUtils.js"
  "$VRM/lib/three-vrm.module.min.js|three-vrm.module.min.js"
)
tmp="$(mktemp -d)"
for entry in "${files[@]}"; do
  url="${entry%%|*}"; rel="${entry##*|}"
  mkdir -p "$tmp/$(dirname "$rel")"
  echo "Downloading $rel"
  curl -fsSL --retry 3 -o "$tmp/$rel" "$url"
done
rm -rf "$V"
mv "$tmp" "$V"
( cd "$V" && find . -type f -exec sha256sum {} + | sort -k2 > SHA256SUMS )
echo "Offline copies saved in web/vendor (hashes in web/vendor/SHA256SUMS). Restart ./run_ui.sh."
