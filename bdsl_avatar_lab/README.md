# bdsl_avatar_lab: Bangla text to Bangla Sign Language on a 3D avatar (Lab PC)

This folder is the whole project for the Ubuntu Lab PC with two RTX 3090 cards. It prepares the
dataset, trains the models, evaluates them, and runs a local app where you type Bangla and see an
avatar sign it. Every step, in detail: [docs/MANUAL_SETUP_GUIDE.md](docs/MANUAL_SETUP_GUIDE.md).

## 1. Where to type the commands

Open a terminal on the Lab PC with `Ctrl+Alt+T`. Type each command there and press `Enter`.
Paste with `Ctrl+Shift+V` (not `Ctrl+V`); stop a running command with `Ctrl+C`.

## 2. Copy the folder and the videos

| What | Where on the Lab PC |
|---|---|
| This folder | `~/bdsl_avatar_lab` (your home folder) |
| The 5,010 dataset videos (`0.mp4` ... `5460.mp4`, about 71 GB) | `~/bdsl_avatar_lab/data/raw_videos/` (all `.mp4` files, directly in that folder) |
| `FinalSheet2.xlsx` | already inside, in `data/metadata/`: nothing to copy |

Plug in the USB drive, then type (replace `MYUSB` with your drive's name; `ls /media/$USER/` shows it):

```bash
cp -r /media/$USER/MYUSB/bdsl_avatar_lab ~/bdsl_avatar_lab
rsync -a --info=progress2 --include='*.mp4' --exclude='*' /media/$USER/MYUSB/SIGN_LANGUAGE_DATA/ ~/bdsl_avatar_lab/data/raw_videos/
ls ~/bdsl_avatar_lab/data/raw_videos/*.mp4 | wc -l
```

The last line must print `5010`. If `~/bdsl_avatar_lab` already exists, or the disk has less than
100 GB free (`df -h ~`), follow steps 2 and 3 of the manual instead. Everything else (Bangla input
sentences, train / validation / test split, MediaPipe features) is made by the program.

## 3. The commands, in order

First go into the folder; type every command of the table there:

```bash
cd ~/bdsl_avatar_lab
```

Times are estimates.

| Step | Type this | What it does | Time |
|---|---|---|---|
| 1 | `sha256sum --quiet -c COPY_CHECK.sha256 && echo "COPY OK"` | checks that the copy is complete | 1 min |
| 2 | `chmod +x *.sh scripts/*.sh` | makes the commands runnable | - |
| 3 | `bash setup.sh` | installs everything it needs (internet; may ask for your password) | 5-20 min |
| 4 | `./verify.sh` | checks the PC, both GPUs, the dataset, and runs the tests | 2-5 min |
| 5 | `./prepare_dataset.sh --subset 40`, then `./train.sh --check --workspace workspace/subsets/subset_40` | a small test with 40 videos before the real run (more: guide step 9.1) | 15 min |
| 6 | `./prepare_dataset.sh --background --workers 12` | Bangla sentences, split and MediaPipe for all videos | 1-4 h |
| 7 | `./train.sh --check` | GPU check on the real data | 5 min |
| 8 | `./train.sh --background --gpu 1 --models model_a model_b attn_bigru` and `./train.sh --background --gpu 0 --models progressive` | the 12 training runs, one job per GPU | 4-15 h |
| 9 | `./status.sh` | shows the progress and the next step (any time) | - |
| 10 | `./evaluate.sh` | validation report | 10-60 min |
| 11 | `./run_ui.sh` | the app at http://127.0.0.1:8765/ | - |
| 12 | `./evaluate.sh --freeze`, then `./evaluate.sh --final` | the ONE-TIME final test: only when you decide the study is final (read [docs/OFFICIAL_RESULTS_AND_FINAL_TEST.md](docs/OFFICIAL_RESULTS_AND_FINAL_TEST.md) first) | 10-60 min |
| 13 | `./export_results.sh` | copies all results into one folder for backup | 5 min |

**Shortcut:** `bash run_all.sh` does steps 3, 4 and 6-10 by itself in the background.
`bash run_all.sh --status` shows the progress; `bash run_all.sh --stop` stops safely; running
`bash run_all.sh` again continues after any stop or reboot. Afterwards: steps 11-13.

## 4. Where the results are

Everything the program makes is in `~/bdsl_avatar_lab/workspace/`:
`reports/` (preprocessing, validation and final-test reports), `runs/` (trained models), `logs/`
(one log per command) and `exports/` (the backup folders from step 13).

## 5. If something goes wrong

Run `./status.sh` and `./verify.sh --env`, and read the newest file in `workspace/logs/`. Every
error message says what to do; more help in [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md).
Running a command again is always safe: finished work is kept.

## 6. Folders

| Folder | What is in it |
|---|---|
| `data/raw_videos/` | put the dataset videos here |
| `data/metadata/` | `FinalSheet2.xlsx` (do not edit) |
| `config/` | settings; `lab_pc.yaml` is the only one you may change (video folder, GPU, port) |
| `docs/` | 5 guides: `MANUAL_SETUP_GUIDE.md` (every step), `TROUBLESHOOTING.md`, `APP_GUIDE.md` (the app on Ubuntu), `HOW_IT_WORKS.md` (one page), `OFFICIAL_RESULTS_AND_FINAL_TEST.md` |
| `workspace/` | made by the program: inputs, features, models, reports, logs |
| `kaggle400_run1_reference/` | the earlier Kaggle run, reference only; no program uses it |
| `old_unused_files/` | old files no program uses; safe to delete |
| `src/`, `scripts/`, `tests/`, `web/`, `assets/` | the program itself (do not change) |

**Please keep:** never edit `FinalSheet2.xlsx`, `config/study.yaml`, `config/extraction.yaml` or
`config/prior_exposure.yaml`; never delete `workspace/`; the final test can be run only once.
