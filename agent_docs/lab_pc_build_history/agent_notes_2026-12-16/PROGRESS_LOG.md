# Progress log (newest first)

Add one dated entry per session on the Lab PC: what was run, what happened (with numbers), what changed.

## 2026-12-16 — complete local workflow delivered (nothing has run on the Lab PC yet)

- Owner decisions: the Lab PC is the official platform for training, evaluation, the one final
  test and results (G27); videos go into `data/raw_videos` (G28); the manual steps are saved (G29).
- Fixed before the first Lab PC run: the video finder expected `0.mp4` ... `5009.mp4`, but the
  dataset's Index numbers are 0-332 and 784-5460 (step B would have said "4559 of 5010").
- Added: spreadsheet SHA-256 check, a second final-test record in the home folder, the app's Study
  results section, `./export_results.sh`, `docs/MANUAL_SETUP_GUIDE.md`,
  `docs/OFFICIAL_RESULTS_AND_FINAL_TEST.md`, `docs/KAGGLE_400_REFERENCE.md`, data-folder READMEs.
- Tested before delivery on a computer without an NVIDIA GPU: 156 automated tests passed; the
  real 5,010-video folder counted "5010 of 5010"; a 40-video chain (MediaPipe preparation PASS in
  1.6 min, 3-epoch test models, PARTIAL validation report, export with checksums EXPORT OK, final
  test refused for the subset); the app with the Study results section in a browser.
- Not run yet: anything on the Lab PC.

## 2026-12-15 — delivered (nothing has run on the Lab PC yet)

- Folder prepared for the Lab PC (Ubuntu 24.04.5, two RTX 3090, driver 580.196.07): the one-command
  run `bash run_all.sh` (setup, video search, checks, then preparation, GPU check, training on both
  GPUs and the validation report in the background, resumable), GPU choice per process, storage
  checks, a redesigned app, and the guide `docs/LAB_PC_EXECUTION_GUIDE.md`.
- Tested before delivery on a computer without an NVIDIA GPU: 142 automated tests passed; 40 real
  videos prepared (identical to the frozen research features); short test models; app checked in a browser.
- Not run yet: anything on the Lab PC (setup, GPU, full preparation, training, evaluation).
