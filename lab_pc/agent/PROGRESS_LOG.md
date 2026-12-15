# Progress log (newest first)

Add one dated entry per session on the Lab PC: what was run, what happened (with numbers), what changed.

## 2026-12-15 — delivered (nothing has run on the Lab PC yet)

- Folder prepared for the Lab PC (Ubuntu 24.04.5, two RTX 3090, driver 580.196.07): the one-command
  run `bash run_all.sh` (setup, video search, checks, then preparation, GPU check, training on both
  GPUs and the validation report in the background, resumable), GPU choice per process, storage
  checks, a redesigned app, and the guide `docs/LAB_PC_EXECUTION_GUIDE.md`.
- Tested before delivery on a computer without an NVIDIA GPU: 142 automated tests passed; 40 real
  videos prepared (identical to the frozen research features); short test models; app checked in a browser.
- Not run yet: anything on the Lab PC (setup, GPU, full preparation, training, evaluation).
