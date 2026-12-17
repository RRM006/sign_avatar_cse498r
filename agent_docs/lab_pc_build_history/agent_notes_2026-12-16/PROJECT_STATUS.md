# Project status (Lab PC)

Last updated: 2026-12-16, at delivery. Nothing has run on the Lab PC yet.

## Purpose

Run the whole project on the owner's Ubuntu Lab PC (two RTX 3090): prepare the 5,010-video dataset
with MediaPipe, train Model A and the three motion families (3 seeds each), evaluate them against the
baselines, do the one-time final test (the official full-study result, owner decision G27), and
demonstrate Bangla text → BdSL signing on a 3D avatar in a local web app with the study results.

## Current status

| Area | Status |
|---|---|
| Code, one-command run, manual guide, app (with Study results), export, tests, docs | Implemented; 156 tests pass before delivery; 40-video chain run on real videos (CPU) |
| Copy and videos on the Lab PC | NOT DONE (owner) |
| Setup on the Lab PC | NOT RUN |
| Full dataset preparation | NOT RUN |
| GPU check | NOT RUN |
| Full training (12 runs, two GPUs) | NOT STARTED |
| Validation report | NOT RUN |
| Study freeze / final test | NOT RUN (owner decision; the test set has never been used) |
| App with trained models | NOT VERIFIED (verified with short test models) |
| Results export | NOT RUN on the Lab PC (verified on the 40-video test models) |

## Next steps (owner, at the Lab PC)

1. Copy the folder and the videos (`docs/MANUAL_SETUP_GUIDE.md` steps 1-4).
2. Setup, GPU check, smoke test (steps 5-9.1).
3. Full preparation, training, validation report (steps 9.2-13), or `bash run_all.sh`.
4. App (steps 15-16); then decide on the freeze and the one-time final test (step 14).
5. `./export_results.sh` and a backup (step 17).
