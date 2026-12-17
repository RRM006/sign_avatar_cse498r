#!/usr/bin/env bash
# Where everything stands (settings, dataset preparation, training, evaluation) and the next step.
set -euo pipefail
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/scripts/lib.sh"
need_env
cd "$LAB" && "$PY" -m labpc status "$@"
