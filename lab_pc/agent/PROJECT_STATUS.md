# Project status (Lab PC)

Last updated: 2026-12-15, at delivery. Nothing has run on the Lab PC yet.

## Purpose

Run the whole project on the owner's Ubuntu Lab PC (two RTX 3090): prepare the 5,010-video dataset
with MediaPipe, train Model A and the three motion families (3 seeds each), evaluate them against the
baselines, and demonstrate Bangla text → BdSL signing on a 3D avatar in a local web app.

## Current status

| Area | Status |
|---|---|
| Code, one-command run, app, tests, docs | Implemented; 142 tests pass before delivery |
| Setup on the Lab PC | NOT RUN |
| Full dataset preparation | NOT RUN |
| GPU check | NOT RUN |
| Full training (12 runs, two GPUs) | NOT STARTED |
| Validation report | NOT RUN |
| Study freeze / final test | NOT RUN (owner decision; the test set has never been used) |
| App with trained models | NOT VERIFIED (verified with short test models) |

## Next steps (all done by `bash run_all.sh`)

1. Setup, video search, environment check and tests (steps A-C, in the terminal).
2. Preparation → GPU check → training (two GPUs) → validation report (step D, background).
3. Owner: `./run_ui.sh`, read the validation report, then decide on `./evaluate.sh --freeze` and `--final`.
