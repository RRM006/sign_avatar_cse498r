# Configuration: what you can change, and where

There are three settings files. You normally edit only the first.

## 1. `config/lab_pc.yaml` — machine settings (yours to change)

| Key | Default | When to change |
|---|---|---|
| `dataset.video_dir` | `data/raw_videos` | **Always**: the folder with `0.mp4` ... `5009.mp4` (full path or relative to lab_pc; `~` works) |
| `dataset.split_policy` | `frozen_reference` | Keep it. `recompute` recomputes the split on this PC (may move videos between train/val/test: a method change, owner decision) |
| `dataset.*_workbook`, `draft_split`, `reference_dir` | files in `data/` | Only if you replace the spreadsheets |
| `workspace_dir` | `workspace` | To keep outputs on another disk, e.g. `/mnt/fastdisk/bdsl_workspace`. A new workspace starts empty. Prefer a Linux (ext4) disk that is always mounted; `./verify.sh --env` warns about `/media/...` drives and NTFS/exFAT. Never change it after training started |
| `hardware.device` | `auto` | `cpu` to force the CPU |
| `hardware.gpu` | `auto` | Which NVIDIA card (number as in `nvidia-smi`). `auto` = least memory in use when the command starts. One card per command; `--gpu N` overrides it once. A `CUDA_VISIBLE_DEVICES` you set yourself is respected |
| `hardware.extract_workers` | 6 | Parallel MediaPipe processes. Core i9: 6-10. About 1.5 GB RAM each |
| `hardware.manifest_workers` | 4 | Parallel video hashing threads (disk-speed bound) |
| `hardware.physical_batch` | 8 | Clips per GPU forward pass. Must not exceed the study's `effective_batch` (8) |
| `hardware.frame_budget` | 7200 | Longest clip × clips per pass. 7200 = 8 clips of the 60 s maximum. Lower it only after an out-of-memory error (e.g. 3600) |
| `hardware.validation_batch` | 16 | Clips per validation inference batch (speed only; same results) |
| `training.models` | all four | Order of training; change only to train a subset |
| `training.seeds` | `[42, 43, 44]` | The study needs all three for the freeze |
| `training.session_hours` | 0 | 0 = no time limit. A number stops cleanly after that many hours (resumable) |
| `app.port` | 8765 | If the port is taken |
| `app.host` | `127.0.0.1` | Keep localhost. Another value exposes the app to the network |
| `app.seed` | 42 | Which seed's models the app shows (42 is the study's qualitative seed) |
| `app.device` | `auto` | `cpu` to keep the GPU free for training while demonstrating |
| `app.open_browser` | `true` | `false` to not open a browser automatically |

Run `./status.sh` after editing: it re-reads the file and reports problems in plain words.

**Do the memory knobs change the research?** `physical_batch` and `frame_budget` only decide how
clips are grouped into one GPU pass; the optimizer still averages exactly `effective_batch = 8`
clips per update, so the method is the same. They are still recorded in each run's identity, so
changing them starts new runs instead of mixing two groupings in one run.

## 2. `config/study.yaml` — research settings (change only with the owner's OK)

Copied unchanged from the main project's approved full study: seeds, fps 15, maximum 60 s, epochs
120, patience 12, learning rate 5e-4, weight decay 0.01, effective batch 8, teacher forcing
1.0 → 0.5, loss weights (hands ×2, velocity 0.5, length 0.1, counter 1), validation selection score,
model sizes, bootstrap (2000 replicates, 95%, seed 1729), avatar smoothing. Changing any of them is
a method change.

## 3. `config/extraction.yaml` — MediaPipe settings (research setting)

MediaPipe 0.10.35, the Holistic model file and its SHA-256, VIDEO running mode, the default
detection thresholds, and the wrist-in-picture rule of the hand-absence report. Changing them
creates a new feature version (never mixed with existing features).

## Environment variables (one-off overrides)

`BDSL_VIDEO_DIR`, `BDSL_WORKSPACE`, `BDSL_LAB_CONFIG` override the matching settings for one
command, e.g. `BDSL_WORKSPACE=/tmp/trial ./status.sh`. `TORCH_VERSION` and `TORCH_INDEX` control
which PyTorch `scripts/install_python_env.sh` installs.
