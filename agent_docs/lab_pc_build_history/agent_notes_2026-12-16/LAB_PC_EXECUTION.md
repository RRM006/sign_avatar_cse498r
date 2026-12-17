# Lab PC execution tracker

Trust `bash run_all.sh --status` (or `./status.sh`) over this file. Statuses: NOT STARTED · IN PROGRESS · DONE · BLOCKED.
Step numbers refer to `docs/MANUAL_SETUP_GUIDE.md`.

| Stage | What | Status | Evidence / notes |
|---|---|---|---|
| Copy (steps 1-2) | `lab_pc` → `~/lab_pc`, `COPY OK` | NOT STARTED | |
| Videos (step 3) | 5,010 `.mp4` files in `~/lab_pc/data/raw_videos` (the count command prints 5010) | NOT STARTED | |
| Setup (steps 6-7) | uv, libraries, Python packages, PyTorch for driver 580 | NOT STARTED | |
| GPU (step 8) | `./verify.sh --env`: two RTX 3090, PyTorch + CUDA PASS; `./verify.sh` tests pass | NOT STARTED | |
| Smoke test (step 9.1) | 40-video subset: prepare, `train --check`, `--quick`, evaluate, app | NOT STARTED | |
| Preparation (step 9.2) | MediaPipe preparation of 3,456 unique videos; report: 0 missing, 0 failed | NOT STARTED | |
| GPU check (step 10.1) | `./train.sh --check` on the full data | NOT STARTED | |
| Training (step 10.2) | 12 runs on two GPUs | NOT STARTED | |
| Validation (step 13) | `workspace/reports/VALIDATION_SUMMARY.md` | NOT STARTED | |
| App (steps 15-16) | `./run_ui.sh` with trained models, Study results shown | NOT STARTED | |
| Owner (step 14) | Study freeze and the one-time final test (official, G27) | NOT STARTED | owner decision |
| Results (step 17) | `./export_results.sh`, export copied to a second drive | NOT STARTED | |

## Facts about the Lab PC

- Ubuntu 24.04.5 LTS, kernel 6.17; Intel Core i9-14900K, 32 threads; 62 GiB RAM.
- Two RTX 3090 (24 GB); driver 580.196.07, "CUDA Version: 13.0"; GPU 0 also drives the desktop.
- `/` has 115 GB free (reported 2026-12-15); a 2.7 TB drive is mounted at `/media/dhrubo/df`.
- Python 3.12.3; `git` present; `uv` and `nvcc` not present (setup installs uv; nvcc is not needed).
- Video folder: `~/lab_pc/data/raw_videos` (owner decision 2026-12-16).
- Unknown: the big drive's file system, sudo rights, proxy, overnight use, other GPU users.
