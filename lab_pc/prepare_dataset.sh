#!/usr/bin/env bash
# Dataset preparation: spreadsheets -> video check -> split -> MediaPipe features -> QC -> freeze
# -> normalization -> report (workspace/reports/PREPROCESSING_REPORT.md).
# Resumable: if it stops, run it again and it continues. Source videos are only read.
#   ./prepare_dataset.sh                 the full dataset (about 1-3 hours on an i9)
#   ./prepare_dataset.sh --background    same, keeps running after you close the terminal
#   ./prepare_dataset.sh --subset 40     ENGINEERING test with 40 short videos (separate workspace)
#   ./prepare_dataset.sh --workers 8     more parallel MediaPipe processes
set -euo pipefail
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/scripts/lib.sh"
need_env
split_background_flag "$@"
if [[ $BACKGROUND -eq 1 ]]; then run_background prepare prepare "${REST[@]}"; else run_logged prepare prepare "${REST[@]}"; fi
