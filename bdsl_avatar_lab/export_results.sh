#!/usr/bin/env bash
# Copies the results and the evidence of the study into ONE folder: workspace/exports/results_<time>/
# (reports, result tables and figures, trained checkpoints best.pt, freeze and final-test records,
# settings and logs; never the raw videos or the feature files). Run it any time; it only copies.
#   ./export_results.sh               the normal export
#   ./export_results.sh --with-last   also the last.pt checkpoints (only needed to continue training elsewhere)
set -euo pipefail
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/scripts/lib.sh"
need_env
run_logged export export "$@"
