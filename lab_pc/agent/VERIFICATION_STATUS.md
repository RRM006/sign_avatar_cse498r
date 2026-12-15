# Verification status

Categories: VERIFIED (ran, result seen) · TESTED WITH SYNTHETIC DATA · REQUIRES LAB PC GPU ·
REQUIRES REAL DATASET · NOT TESTED · BLOCKED. Details: docs/VERIFICATION.md.

## Before delivery (computer without an NVIDIA GPU), 2026-12-15

| Item | Status |
|---|---|
| 142 automated tests | VERIFIED: 142 passed |
| Preparation chain on 40 real videos | VERIFIED: PASS, identical frame counts and coverage to the frozen research features |
| Training mechanics of the 4 models, resume, best checkpoint | VERIFIED (CPU) |
| One-command run (step order, skip finished steps, stop at a failed step) | TESTED WITH SYNTHETIC DATA; one real GPU-check step correctly stopped without a GPU |
| App in a browser (new design, demo, model panels, references, messages) | VERIFIED |
| GPU choice, two training jobs, storage check on Ubuntu | REQUIRES LAB PC GPU (unit-tested with synthetic inputs) |
| Full preparation, training, validation report | REQUIRES REAL DATASET + LAB PC GPU |

## Lab PC (fill in as you go)

| Date | Check | Result | Notes |
|---|---|---|---|
| | `bash run_all.sh` step A (setup) | | |
| | step B (videos found) | | |
| | step C (environment check + tests) | | |
| | preparation (`PREPROCESSING_REPORT.md`) | | |
| | GPU check (`ENGINEERING_CHECK.json`) | | |
| | 12 training runs | | |
| | validation report | | |
| | app with trained models | | |
