# Verification status

Categories: VERIFIED (ran here, saw the result) · TESTED WITH SYNTHETIC DATA · REQUIRES LAB PC GPU ·
REQUIRES REAL DATASET · NOT TESTED · BLOCKED. Details: docs/VERIFICATION.md.

## Build PC (Windows 11, CPU only), 2026-12-14

| Item | Status |
|---|---|
| 112 automated tests (incl. real-clip MediaPipe, bash syntax) | VERIFIED: 112 passed |
| Preparation chain on 30 real videos (subset) | VERIFIED: PASS, features identical to the Windows set |
| Training engineering check, 4 models (CPU) | VERIFIED: PASS (resume to the exact step, best checkpoint loads) |
| Quick subset training, seed 42 | VERIFIED: completed, reproducible scores |
| End-to-end app server check (subset models) | VERIFIED: 17/17 PASS |
| Browser check of the app (Chromium-based pane) | VERIFIED |
| Training identity, resume, OOM, batching rules | TESTED WITH SYNTHETIC DATA |
| Ubuntu setup scripts (apt, uv, PyTorch selection) | NOT TESTED (syntax only) |
| GPU training / speed / memory | REQUIRES LAB PC GPU |
| Full dataset preparation, full training, validation report | REQUIRES REAL DATASET + LAB PC GPU |
| App with real trained models, Firefox on Ubuntu | REQUIRES LAB PC |

## Build PC again, 2026-12-15 (after the two-GPU and storage changes)

| Item | Status |
|---|---|
| 132 automated tests (112 old + 20 new: GPU choice, per-model locks, concurrent registry, mounts, storage, browser guard) | VERIFIED: 132 passed, 0 skipped |
| Preparation chain on 40 real videos | VERIFIED: PASS, MediaPipe 1.8 min with 4 processes, identical frame counts/coverage to the Windows set |
| Quick 3-epoch subset models, seed 42, with the new per-model locks | VERIFIED: completed, locks released |
| App in the browser: empty workspace and subset models | VERIFIED: demo, labelled panels, reference avatar + video, word table, English refused |
| GPU choice with real nvidia-smi / two RTX 3090 | REQUIRES LAB PC GPU (unit-tested with synthetic GPU lists) |
| Two training jobs at once on two GPUs | REQUIRES LAB PC GPU (locking/registry tested on CPU) |
| Storage check on Ubuntu mounts (`/proc/mounts`) | REQUIRES LAB PC (unit-tested with synthetic mount lines) |

## Lab PC (fill in as you go)

| Date | Check | Result | Notes |
|---|---|---|---|
| | `bash setup.sh` | | |
| | `./verify.sh` | | |
| | `./prepare_dataset.sh --subset 40` | | |
| | `./prepare_dataset.sh` (full) | | |
| | `./train.sh --check` (GPU) | | |
| | Full training, 12 runs | | |
| | `./evaluate.sh` | | |
| | `./verify.sh --e2e` | | |
| | Browser checklist (guide step 18) | | |
