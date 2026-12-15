# Project status (Lab PC)

Last updated: 2026-12-15, on the Windows desktop, after the owner reported the real Lab PC
(two RTX 3090, driver 580, Ubuntu 24.04.5). Nothing has run on the Lab PC yet.

## Purpose

Run the whole project locally on the owner's Ubuntu Lab PC (RTX 3090): prepare the 5,010-video
dataset with MediaPipe, train Model A and the three motion families (3 seeds each), evaluate them
against the baselines, and demonstrate Bangla text → BdSL signing on a 3D avatar in a local web app.

## Current status

| Area | Status |
|---|---|
| Code, launchers, app, tests, docs | Implemented (2026-12-14) |
| Automated tests | 132 pass on Windows/CPU (2026-12-15; see VERIFICATION_STATUS.md); not yet run on Ubuntu |
| Two-GPU support | One card per process (`hardware.gpu`, `--gpu`); optional two jobs on different models. Not yet run on the GPUs |
| Lab PC setup (`./setup.sh`) | NOT RUN |
| Full dataset preparation on the Lab PC | NOT RUN |
| GPU engineering check | NOT RUN (passed on CPU on the build PC) |
| Full training (12 runs) | NOT STARTED |
| Validation report | NOT RUN |
| Study freeze / final test | NOT RUN (owner decision; the test set has never been used) |
| App with real trained models | NOT VERIFIED (verified with engineering subset models on CPU) |

## Completed (on the build PC)

- Lab PC folder with its own copy of the research pipeline and documented changes.
- MediaPipe preparation chain with parallel workers, hand-absence analysis, frozen-split policy,
  video inventory, reports; tested end to end on a 30-video engineering subset of the real dataset.
- Training launcher with engineering check, resume, quick subset mode; tested on CPU.
- Evaluation launcher (validation, freeze, guarded one-time final test).
- Local app (demo, references, three model panels, speed/replay/mirror, word table) tested in a browser.

## Next steps (in order, on the Lab PC; detailed in docs/LAB_PC_EXECUTION_GUIDE.md)

0. Copy the 2026-12-15 version of lab_pc (COPY OK); `bash scripts/check_system.sh`; find the video
   folder; check the big drive's file system (`findmnt -T /media/dhrubo/df`).
1. `bash setup.sh` → all rows PASS (Ubuntu, driver, PyTorch+CUDA on the RTX 3090, MediaPipe).
2. Set `dataset.video_dir`; `./verify.sh` (full tests, including the real-clip MediaPipe test).
3. `./prepare_dataset.sh --subset 40`, then `./prepare_dataset.sh --background`; read the report.
4. `./train.sh --check` → PASS with GPU timings; then `./train.sh --background` (one GPU), or two jobs
   (`--gpu 1 --models model_a model_b attn_bigru` and `--gpu 0 --models progressive`).
5. Early look after Model B seed 42 finishes: `./evaluate.sh` (PARTIAL) + `./run_ui.sh` to check
   for damped (too-still) motion before the remaining runs.
6. All 12 runs → `./evaluate.sh` → owner reads the report → owner decides on `--freeze` and `--final`.
7. `./verify.sh --e2e` and the browser checklist (docs/UBUNTU_GUIDE.md step 18).
