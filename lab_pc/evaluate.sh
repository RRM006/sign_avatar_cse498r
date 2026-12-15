#!/usr/bin/env bash
# Evaluation.
#   ./evaluate.sh            validation report -> workspace/reports/VALIDATION_SUMMARY.md
#   ./evaluate.sh --freeze   freeze the study (needs all 12 runs and the validation report)
#   ./evaluate.sh --final    ONE-TIME test-set evaluation (asks you to type a confirmation)
set -euo pipefail
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/scripts/lib.sh"
need_env
run_logged evaluate evaluate "$@"
