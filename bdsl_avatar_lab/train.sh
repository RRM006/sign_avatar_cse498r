#!/usr/bin/env bash
# Training: Model A and the three motion families, seeds 42, 43, 44 (resumable).
#   ./train.sh --check          2-minute GPU engineering check (do this first)
#   ./train.sh                  the full study; continues unfinished runs from their checkpoints
#   ./train.sh --background     same, keeps running after you close the terminal
#   ./train.sh --models model_b --seeds 42     only some runs
#   ./train.sh --fresh          start new runs instead of continuing (old runs are kept)
#   ./train.sh --quick --workspace workspace/subsets/subset_40    3-epoch test models for a subset
set -euo pipefail
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/scripts/lib.sh"
need_env
split_background_flag "$@"
if [[ $BACKGROUND -eq 1 ]]; then run_background train train "${REST[@]}"; else run_logged train train "${REST[@]}"; fi
