# Verification status

Categories: VERIFIED (ran, result seen) · TESTED WITH SYNTHETIC DATA · REQUIRES LAB PC GPU ·
REQUIRES REAL DATASET · NOT TESTED · BLOCKED. Details: docs/VERIFICATION.md.

## Before delivery (computer without an NVIDIA GPU), 2026-12-16

| Item | Status |
|---|---|
| 156 automated tests | VERIFIED: 156 passed, 0 skipped |
| Video names: the real 5,010-video folder | VERIFIED: "5010 of 5010 dataset videos found"; environment row "Raw dataset folder" PASS (the older code would have counted 4,559) |
| Spreadsheet SHA-256 check | VERIFIED: PASS on the shipped files; FAIL on an edited copy (test) |
| Preparation chain on 40 real videos | VERIFIED: PASS in 1.6 min (MediaPipe 40/40, 0 failed) |
| Training mechanics of the 4 models, resume, best checkpoint | VERIFIED (CPU; 3-epoch test models in 4.3 min) |
| Validation report on the test models | VERIFIED: PARTIAL report written (4 of 12 runs, as expected) |
| Export (`./export_results.sh`) | VERIFIED: 70 files, 89.4 MiB; `sha256sum -c` EXPORT OK |
| Final test refused for an engineering subset; second attempt refused by the PC record | VERIFIED (run and tests) |
| App in a browser: generation, three model panels, reference, Study results (tables, figures, both tabs) | VERIFIED |
| One-command run (step order, skip finished steps, stop at a failed step) | TESTED WITH SYNTHETIC DATA |
| GPU choice, two training jobs, storage check on Ubuntu | REQUIRES LAB PC GPU (unit-tested with synthetic inputs) |
| Full preparation, training, validation report, final test | REQUIRES REAL DATASET + LAB PC GPU |

## Lab PC (fill in as you go; step numbers from docs/MANUAL_SETUP_GUIDE.md)

| Date | Check | Result | Notes |
|---|---|---|---|
| | step 2: `COPY OK` | | |
| | step 3: 5010 videos in `data/raw_videos` | | |
| | step 7: setup (`bash setup.sh`) | | |
| | step 8: `./verify.sh --env` (two RTX 3090, PyTorch + CUDA PASS), `./verify.sh` | | |
| | step 9.1: 40-video smoke test on the GPU | | |
| | step 9.2: preparation (`PREPROCESSING_REPORT.md`) | | |
| | step 10.1: GPU check (`ENGINEERING_CHECK.json`) | | |
| | step 10.2: 12 training runs | | |
| | step 13: validation report | | |
| | steps 15-16: app with trained models, Study results | | |
| | step 14: freeze and the one-time final test | | |
| | step 17: export, `EXPORT OK` on the second drive | | |
