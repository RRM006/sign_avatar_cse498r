#!/usr/bin/env bash
# Starts the local avatar app at http://127.0.0.1:8765/ (port in config/lab_pc.yaml) and opens
# the browser. Stop it with Ctrl+C.
#   ./run_ui.sh --workspace workspace/subsets/subset_40   use an engineering subset's test models
#   ./run_ui.sh --port 8800 --no-browser
set -euo pipefail
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/scripts/lib.sh"
need_env
run_logged app serve "$@"
