#!/usr/bin/env bash
# Verification.
#   ./verify.sh          environment check + automated tests (about 2-5 minutes)
#   ./verify.sh --env    environment check only
#   ./verify.sh --e2e    end-to-end with the trained models (after training)
set -euo pipefail
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/scripts/lib.sh"
need_env
run_logged verify verify "$@"
