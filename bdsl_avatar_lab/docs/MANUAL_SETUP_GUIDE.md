# Manual setup guide: Lab PC, from copying to the final demonstration

This guide takes you through the whole project on the Lab PC by hand, one command at a time, in
the right order. It is written for a beginner: every command says **where** to type it, **what**
it does, **what you should see**, and **what to do if there is an error**.

The Lab PC: Ubuntu 24.04.5, Intel Core i9-14900K (32 threads), 62 GiB RAM, two NVIDIA RTX 3090
(24 GB each), NVIDIA driver 580.196.07 ("CUDA Version: 13.0"). These are the values you reported.

> **Honest status.** This code was tested on another computer without an NVIDIA GPU (automated
> tests, a 40-video preparation, short CPU training, the app in a browser). **Nothing has run on
> the Lab PC yet.** Times marked ESTIMATE are not measured there. Every step below tells you how
> to check that it really worked.

> **Shortcut.** `bash run_all.sh` does steps 6 to 13 by itself, in the background (see Appendix A).
> This guide is the manual way: the same work, step by step, so you see and control each part.

## Overview

| Step | What | Time (ESTIMATE) |
|---|---|---|
| 1 | What to copy to the Lab PC | - |
| 2 | Put the project folder in place, check the copy | 5 min |
| 3 | Put the raw videos in place (5,010 files, about 71 GB) | 20-60 min |
| 4 | FinalSheet2 (already in place: check only) | 1 min |
| 5 | Open a terminal | 1 min |
| 6 | Create (and, if you like, activate) the Python environment | part of step 7 |
| 7 | Install the dependencies (`bash setup.sh`) | 5-20 min, about 4 GB download |
| 8 | Check CUDA and both GPUs | 5 min |
| 9 | Dataset preprocessing: first a 40-video smoke test, then the full dataset | 15 min + 1-4 h |
| 10 | Training: GPU check, then 12 training runs on both GPUs | 5 min + 4-15 h |
| 11 | Watch the training progress | any time |
| 12 | Where checkpoints and logs are saved | - |
| 13 | Evaluation (validation report) | 10-60 min |
| 14 | The final test (ONE time only, your decision) | 10-60 min |
| 15 | Start the local app | 1 min |
| 16 | Demonstrate the avatar (before and after training) | - |
| 17 | Where the final results are; export and back them up | 5 min |

**Rules that protect the research (please keep them):**
- Do not edit `config/study.yaml`, `config/extraction.yaml`, `config/prior_exposure.yaml` or
  `data/metadata/FinalSheet2.xlsx`. They define the approved study and the dataset.
- Do not delete anything in `~/bdsl_avatar_lab/workspace/` (features, checkpoints, the final-test record).
- The test set is used **once in total** (step 14). Nothing else ever opens it.

---

## Step 1. What to copy to the Lab PC

Copy these to a USB drive (or a private online folder):

| What | Which files | Size | Needed? |
|---|---|---|---|
| The project folder `bdsl_avatar_lab` | the whole folder | about 30 MB, plus about 530 MB for the optional `kaggle400_run1_reference` | Required |
| The 5,010 raw videos | the dataset video folder `SIGN_LANGUAGE_DATA` (only its `.mp4` files) | about 71 GB | Required (unless they are already on the Lab PC) |
| `FinalSheet2.xlsx` | already inside `bdsl_avatar_lab/data/metadata/` | - | Nothing extra to copy (step 4) |

That is the whole dataset: the raw videos and `FinalSheet2.xlsx`. Everything else (the Model A
input sentences, the train / validation / test split, the MediaPipe features) is made on the Lab PC
in step 9.

Notes:
- `kaggle400_run1_reference` is the earlier Kaggle run, kept only as a reference (see its README).
  No program uses it. Copying it is optional; it shows a Kaggle user name, so keep it private.
- If a folder `old_unused_files` is inside `bdsl_avatar_lab`, it holds old files that no program
  uses (see its README). You may delete it before copying; nothing breaks.
- A USB drive of at least 128 GB is needed for the videos. Any file system works (exFAT, NTFS or
  FAT32; the largest video is 92 MB).
- If you share the folder online, keep the share **private**: it holds the dataset sheet, and a
  workspace holds data derived from real signers.

## Step 2. Put the project folder in place

The project folder goes into your **home folder** on the Lab PC: `~/bdsl_avatar_lab`
(full path `/home/<your user name>/bdsl_avatar_lab`).

Plug in the USB drive. Ubuntu shows it under `/media/<your user name>/<drive name>`.

```bash
ls /media/$USER/
```
- **Where:** a terminal (step 5 shows how to open one).
- **What it does:** lists the connected drives.
- **Expected:** the name of your USB drive, for example `MYUSB`.
- **If you get an error:** `No such file or directory` means no drive is mounted. Open the Files
  app and click the USB drive once, then try again.

```bash
cp -r /media/$USER/MYUSB/bdsl_avatar_lab ~/bdsl_avatar_lab
```
- **What it does:** copies the folder into your home folder (replace `MYUSB` with your drive name).
- **Expected:** no output; it takes about a minute.
- **If `~/bdsl_avatar_lab` already exists** (an older copy), do NOT use this command, because it would
  create `~/bdsl_avatar_lab/bdsl_avatar_lab`. Use the update command in the box below.
- **If an older copy is on the Lab PC under its old name `~/lab_pc`:** rename it once with
  `mv ~/lab_pc ~/bdsl_avatar_lab` (your videos inside it move with it), then use the update
  command in the box below.

```bash
cd ~/bdsl_avatar_lab
sha256sum --quiet -c COPY_CHECK.sha256 && echo "COPY OK"
chmod +x *.sh scripts/*.sh
```
- **Where:** in the terminal; the first line moves into the project folder.
- **What it does:** checks every project file against its SHA-256 fingerprint (were all files
  copied without damage?), then makes the scripts runnable.
- **Expected:** `COPY OK` and nothing else.
- **If you get an error:** a line like `src/labpc/server.py: FAILED` or `No such file` names a
  damaged or missing file. Copy the folder from the USB drive again.

> **Updating the folder later (a newer version of `bdsl_avatar_lab`).** Copy the new files OVER the old
> folder, so your videos, `.venv` and `workspace` stay where they are:
> ```bash
> cp -r /media/$USER/MYUSB/bdsl_avatar_lab/. ~/bdsl_avatar_lab/
> cd ~/bdsl_avatar_lab && sha256sum --quiet -c COPY_CHECK.sha256 && echo "COPY OK" && chmod +x *.sh scripts/*.sh
> ```
> Never rename or delete the old `~/bdsl_avatar_lab`: your videos and results live inside it.
> The update also replaces `config/lab_pc.yaml`: if you had changed a setting there (for example
> `video_dir`), set it again afterwards (`bash run_all.sh` finds the videos again by itself).

## Step 3. Put the raw videos in place

The videos go into: **`~/bdsl_avatar_lab/data/raw_videos/`** (this folder already exists; it holds a README).
This is the project's default video folder, so no setting needs to change.

- Copy the **complete dataset: all 5,010 `.mp4` files**, not a selection. Every video is used; the
  split into train, validation and test is made on the Lab PC in step 9.
- The file names are the `Index` numbers from FinalSheet2: `0.mp4` ... `332.mp4`, then
  `784.mp4` ... `5460.mp4`. The numbers 333-783 do not exist. That is normal.
- Put the files **directly** in the folder (no subfolder). Do not rename, convert or cut them.

First check the free space:

```bash
df -h ~
```
- **What it does:** shows the free space of the disk that holds your home folder.
- **Expected:** the `Avail` column shows at least `100G`. (Videos 71 GB + Python environment
  about 8 GB + workspace about 5-15 GB, with room to spare.)
- **If less than 100G:** do not copy the videos. Leave them on the big drive and use the
  alternative at the end of this step.

Copy the videos (one line):

```bash
rsync -a --info=progress2 --include='*.mp4' --exclude='*' /media/$USER/MYUSB/SIGN_LANGUAGE_DATA/ ~/bdsl_avatar_lab/data/raw_videos/
```
- **Where:** any terminal.
- **What it does:** copies only the `.mp4` files from the USB folder into the project's video
  folder and shows the progress. Replace `MYUSB/SIGN_LANGUAGE_DATA` with where the videos are. If
  they are already on the Lab PC (for example on the 2.7 TB drive), use that folder as the source,
  for example `/media/dhrubo/df/SIGN_LANGUAGE_DATA/`. Keep the `/` at the end of both folders.
- **Expected:** a progress line that reaches `100%`; about 20-60 minutes from a USB 3 drive (ESTIMATE).
- **If it stops** (USB unplugged, an error): run the same command again; finished files are skipped.
- **If `rsync: command not found`:** `sudo apt install rsync`, or copy with the Files app (select
  all `.mp4` files, copy, open `Home > bdsl_avatar_lab > data > raw_videos`, paste).

Check the count:

```bash
ls ~/bdsl_avatar_lab/data/raw_videos/*.mp4 | wc -l
```
- **Expected:** `5010`.
- **If less:** the copy is incomplete. Run the `rsync` command again. (Later, step 7's check and
  `bash run_all.sh` also list the missing names, for example "Missing, for example: 4021.mp4".)

**Alternative (no second copy, saves 71 GB):** leave the videos where they are and tell the project
where they are. Open `config/lab_pc.yaml` (`gedit ~/bdsl_avatar_lab/config/lab_pc.yaml`) and change the line
`video_dir: data/raw_videos` to the full folder path, for example
`video_dir: /media/dhrubo/df/SIGN_LANGUAGE_DATA`. Save. That drive must then be mounted whenever
you prepare the data or use the app.

## Step 4. FinalSheet2 (already in place)

`FinalSheet2.xlsx` is already inside the project: **`~/bdsl_avatar_lab/data/metadata/FinalSheet2.xlsx`**.
You do not need to copy it separately. Do not replace or edit it.

- **What it is used for:** it is the owner-confirmed dataset sheet. `Index` names the video
  (`<Index>.mp4`); `Names` is the meaning of the video in Bangla words (the gloss, in signing
  order), the label that the models learn.
- **Nothing else needs to be next to it.** In step 9 the Lab PC makes from it, inside the
  workspace: one Bangla input sentence for every different meaning (for Model A; made by fixed
  rules that never add words) and the train / validation / test split. Details:
  `data/metadata/README.md`.

```bash
sha256sum ~/bdsl_avatar_lab/data/metadata/FinalSheet2.xlsx
```
- **Expected:** `15348b36e11ea8f0c6f03098268a4c8b94f57d53503bee0b314afb6d6f8ad64c  /home/<user>/bdsl_avatar_lab/data/metadata/FinalSheet2.xlsx`
- **If the number is different:** the file is not the confirmed version. Copy `bdsl_avatar_lab/data/metadata`
  from the USB drive again. (The environment check in step 7 also checks it, and checks that the
  sentences made from it are exactly the tested ones.)

## Step 5. Open a terminal

Press **`Ctrl+Alt+T`** (or open *Activities*, type `Terminal`, press Enter). A window with a
prompt like `dhrubo@labpc:~$` appears. Then go into the project folder:

```bash
cd ~/bdsl_avatar_lab
```
- **Expected:** the prompt now ends with `~/bdsl_avatar_lab$`.
- Every `./something.sh` command in this guide is typed **in `~/bdsl_avatar_lab`**. If a command says
  `No such file or directory`, first type `cd ~/bdsl_avatar_lab`.
- Paste into the terminal with `Ctrl+Shift+V` (not `Ctrl+V`). Stop a running command with `Ctrl+C`.

## Step 6. Create (and activate) the Python environment

The project uses its own Python 3.12 environment in **`~/bdsl_avatar_lab/.venv`**. It is created by
`bash setup.sh` in step 7, using `uv` (a fast Python installer). Your system Python is not changed.

You **do not need to activate it**: every `./*.sh` command uses `~/bdsl_avatar_lab/.venv` by itself. If you
want to use Python by hand, activate it like this (after step 7):

```bash
cd ~/bdsl_avatar_lab
source .venv/bin/activate
python --version
```
- **What it does:** makes `python` mean the project's Python in this terminal.
- **Expected:** the prompt starts with `(.venv)` and `Python 3.12.x` is printed.
- Leave it again with `deactivate`.
- **If `No such file or directory`:** `.venv` does not exist yet; run step 7 first.

## Step 7. Install the dependencies

```bash
cd ~/bdsl_avatar_lab
bash setup.sh
```
- **Where:** in `~/bdsl_avatar_lab`. Needs internet (about 4 GB of downloads).
- **What it does** (5 parts, it asks before installing anything):
  1. a report of the PC (Ubuntu, CPU, RAM, disk, GPUs);
  2. installs missing Ubuntu libraries (`curl`, `libgl1`, `libglib2.0-0t64`, `libegl1`,
     `libgles2`, `libportaudio2`). Only this part needs your password (sudo);
  3. installs `uv`, creates `.venv` with Python 3.12, installs the pinned packages
     (`requirements/lab-linux.txt`, including MediaPipe 0.10.35) and the PyTorch build that matches
     your NVIDIA driver (driver 580: PyTorch 2.14.1 with CUDA 13), then tests the GPU with it;
  4. checks the MediaPipe model file and the avatar file;
  5. runs the environment check (a PASS / WARN / FAIL table).
- **Expected at the end:** lines like
  `PyTorch works: PyPI default build`,
  `MediaPipe model: OK (holistic_landmarker.task, hash verified)`, `Avatar: OK (assets/avatar/Base_Female.vrm)`,
  then the table, then `Setup finished. Next: ...`. In the table these rows must be PASS:
  `NVIDIA driver`, `PyTorch + CUDA`, `MediaPipe`, `OpenCV video decoding`,
  `Raw dataset folder ... 5010 of 5010 dataset videos`, `Dataset spreadsheet`,
  `Model A input sentences ... 3378 meanings -> 3378 different sentences ... identical to the tested version`.
- **If you get an error:**
  - It asks for a password you do not have, or says "not in the sudoers file": ask the lab
    administrator to run the `sudo apt-get install ...` line that it printed, then run `bash setup.sh` again.
  - Download errors: check the internet (`curl -I https://pypi.org`). Behind a proxy, first type
    `export HTTPS_PROXY=http://<proxy>:<port>` (ask the administrator), then `bash setup.sh` again.
  - `Could not get a working PyTorch 2.14.1`: see `docs/TROUBLESHOOTING.md`, "PyTorch and CUDA".
  - A FAIL row: each FAIL row prints a line starting with `->` that says how to fix it.
  - Running `bash setup.sh` again is always safe: correct parts are kept.

Optional, for using the app without internet later:

```bash
bash scripts/vendor_web_libs.sh
```
- **What it does:** saves the 3D libraries (three.js, three-vrm) in `web/vendor/`, so the app page
  does not need internet. Without it, the browser loads them from the internet the first time.
- **Expected:** `Offline copies saved in web/vendor ...`.

## Step 8. Check CUDA and both GPUs

```bash
nvidia-smi
```
- **What it does:** shows the NVIDIA cards, the driver and what uses them.
- **Expected:** two lines `NVIDIA GeForce RTX 3090` with about `24576MiB`, `Driver Version: 580.196.07`,
  `CUDA Version: 13.0`. GPU 0 also drives the desktop (about 1 GB in use); GPU 1 is almost empty.
- **If `command not found` or `couldn't communicate with the driver`:** restart the PC once and try
  again. Do not install or change the driver yourself; ask the administrator if it still fails.

```bash
./verify.sh --env
```
- **What it does:** the full environment check (nothing is installed).
- **Expected:** the first line names the card this command uses, for example
  `GPU: number 1, NVIDIA GeForce RTX 3090 (18 of 24576 MiB in use) - ...`, and in the table
  `[PASS] PyTorch + CUDA  torch 2.14.1 CUDA 13.0 on NVIDIA GeForce RTX 3090 (24.0 GiB, sm_86), matmul ... TFLOPS`.
  WARN rows are allowed (they explain themselves); FAIL rows are not.

Direct check that PyTorch can use both cards:

```bash
.venv/bin/python -c "import torch; print(torch.__version__, torch.version.cuda, torch.cuda.is_available(), torch.cuda.device_count(), [torch.cuda.get_device_name(i) for i in range(torch.cuda.device_count())])"
```
- **Expected:** something like `2.14.1 13.0 True 2 ['NVIDIA GeForce RTX 3090', 'NVIDIA GeForce RTX 3090']`
  (the version may end in `+cu130`).
- **If `False`:** PyTorch cannot use the GPU. Run `bash setup.sh` again (it picks a matching build);
  then see `docs/TROUBLESHOOTING.md`, "PyTorch and CUDA".

Then the automated tests (2-5 minutes):

```bash
./verify.sh
```
- **Expected:** the environment table, then a line like `... passed` with no `failed`
  (a few `skipped` are fine, for example tests that need a desktop browser).
- **If some tests fail:** the names point to the problem (often a missing Ubuntu library). Fix it,
  run `./verify.sh` again. See `docs/TROUBLESHOOTING.md`.

## Step 9. Dataset preprocessing

Preprocessing starts from the raw videos and `FinalSheet2.xlsx` only. It first makes one Bangla
input sentence for every different meaning (Model A's input; `workspace/inputs/pairs.xlsx`), then
reads every video once with **MediaPipe Holistic** (body, hands, face points; 15 frames per second,
208 numbers per frame), makes the **train / validation / test split** (about 80% / 10% / 10% of the
groups of related videos), checks the quality, freezes the data and fits the normalization on the
training videos only. Everything is written into `~/bdsl_avatar_lab/workspace/`.

How the split protects the results: copies of the same video, rows with the same meaning,
near-duplicate meanings and linked recordings always stay in one set, so no test video (and no test
sentence) is ever seen in training. Videos that earlier experiments of this project used
(`config/prior_exposure.yaml`, 485 videos) can be in train or validation, never in the test set.

### 9.1 Smoke test first: 40 short videos (about 15 minutes in total)

This small test runs the whole chain (preparation, GPU, training, evaluation, app) on 40 short
videos in a separate folder, `workspace/subsets/subset_40`. Its numbers are never results.

```bash
./prepare_dataset.sh --subset 40
```
- **Expected:** `ENGINEERING SUBSET of 40 videos in .../workspace/subsets/subset_40 (not for results)`,
  then sections `=== inputs ===` (with `Model A input sentences: 3378 meanings, 5010 rows ...`),
  `=== pairs ===`, `=== manifest ===`, `=== split ===`, `=== extract ===`, ... `=== report ===`,
  and at the end `"status": "PASS"`. About 2-5 minutes.
- **If it fails:** the last lines name the cause; `workspace/subsets/subset_40/reports/PREPROCESSING_REPORT.md`
  explains missing or failed videos.

```bash
./train.sh --check --workspace workspace/subsets/subset_40
```
- **What it does:** a few tiny training steps of all four models on the GPU, a save, a resume and a
  reload (an engineering check, never a result).
- **Expected:** one line per model with `'device': 'cuda:0'` and `peak_gpu_mib`, then
  `Engineering check: PASS`. (`cuda:0` means "the first card this program can see". Each command
  sees only the one card it was given, so `cuda:0` can be physical GPU 1; the first log line says
  which: `GPU: number 1, NVIDIA GeForce RTX 3090 ...`.)
- **If `PyTorch cannot see a CUDA GPU`:** go back to step 8.

```bash
./train.sh --quick --workspace workspace/subsets/subset_40
./evaluate.sh --workspace workspace/subsets/subset_40
./run_ui.sh --workspace workspace/subsets/subset_40
```
- **What they do:** 3-epoch test models for the subset (a few minutes on the GPU), a validation
  report for them, then the app with these test models.
- **Expected:** `Training call finished ...` with every run `completed`; `Validation report written
  ...`; the browser opens the app with the status **Test models ready**. Type an example sentence
  (menu *Example sentences*) and press **Generate**: three avatars move, marked *Test model*.
  Stop the app with `Ctrl+C` in the terminal.
- If all of this works, the Lab PC is ready for the real run.

### 9.2 The full dataset (about 1-4 hours, ESTIMATE)

```bash
./prepare_dataset.sh --background --workers 12
```
- **What it does:** prepares all 5,010 videos (about 3,456 different recordings: some files are
  exact copies) in the background with 12 parallel MediaPipe processes. You may close the terminal.
- **Expected:** `Started in the background (process 12345). ...` with a `tail -f` line to follow it.
- Follow it: `tail -f workspace/logs/prepare_*.log` (Ctrl+C stops watching, not the work). You see
  `Model A input sentences: 3378 meanings, 5010 rows ...`, then `[manifest] 500/5010 videos probed`,
  later `[extract] 250/3456 videos, 0 failed, about 95 min left`.
- **When it has finished:** `./status.sh` shows every preparation step as `PASS`. Open the report
  with `xdg-open workspace/reports/PREPROCESSING_REPORT.md`. It must say: missing videos 0, failed
  0; "Same sentences as tested before delivery: **True**"; the split counts (train, validation,
  test; about 80% / 10% / 10%, measured here); and for the videos used by earlier experiments
  "test **0**". The exact split is in `workspace/data/split.csv`.
- **If it stops** (error, reboot, power cut): run `./prepare_dataset.sh --background --workers 12`
  again; finished videos are kept. If a video fails, the report and
  `workspace/qc/extraction_failures.csv` name it.

## Step 10. Training

What is trained: **Model A** (Bangla sentence to gloss) and three motion models (gloss to
movement): **Model B** (non-autoregressive Transformer), **Attention BiGRU**, **Progressive
Transformer**. Each with seeds 42, 43 and 44: **12 runs**. The settings are the approved study
(`config/study.yaml`); each run stops early after 12 epochs without improvement (at most 120).

### 10.1 GPU check on the full data (about 5 minutes)

```bash
./train.sh --check
```
- **Expected:** `Engineering check: PASS (saved to .../workspace/reports/ENGINEERING_CHECK.json)`.

### 10.2 Start the 12 runs on both GPUs (about 4-15 hours, ESTIMATE)

Two jobs, one per card (the Progressive Transformer is the slowest, so it gets a card alone):

```bash
./train.sh --background --gpu 1 --models model_a model_b attn_bigru
./train.sh --background --gpu 0 --models progressive
```
- **What it does:** each line starts one training job in the background on one card. Each job
  trains its models one after another, seeds 42, 43, 44.
- **Expected:** for each line `Started in the background (process N). ...`.
- **Simpler alternative (one card only, slower):** `./train.sh --background`.
- **If `Another 'train_model_b' job is already running`:** that model is already being trained;
  `./status.sh` shows the job. Do not start it twice.

**Stopping and continuing.** `kill <process number>` (printed when the job started) stops a job
safely. Running the same `./train.sh ...` command again continues every run from its last
checkpoint (at most the last 10 steps are repeated). Finished runs are skipped.

## Step 11. Watch the training progress

```bash
./status.sh
```
- **Expected:** a table of all 12 runs: `completed`, `running`/`interrupted` or `not started`, with
  epochs and the best validation score; at the bottom `Next step: ...`.

```bash
tail -f workspace/logs/train_*.log
```
- **Expected:** one line per epoch, for example
  `[train] model_b seed 42 epoch 7/120: train loss 0.5123, validation score 0.6012 (best), no improvement for 0/12 epochs, 21.4 min`.
  Ctrl+C stops watching (the training continues).

```bash
watch -n 5 nvidia-smi
```
- **What it shows:** both cards working. Under "Processes" each card lists a `python` process with
  a few GB of memory, and `GPU-Util` is above 0%. This proves the GPU is used. Ctrl+C to leave.

## Step 12. Where checkpoints and logs are saved

Everything new is inside **`~/bdsl_avatar_lab/workspace/`**:

| What | Where |
|---|---|
| Log of every command | `workspace/logs/` (`prepare_*.log`, `train_*.log`, `evaluate_*.log`, `app_*.log`) |
| Preprocessing report | `workspace/reports/PREPROCESSING_REPORT.md` |
| MediaPipe features (one file per unique video) | `workspace/features/by_sha/<fingerprint>.npz` |
| Trained models | `workspace/runs/<model>/seed<N>/<run id>/best.pt` (the best epoch; used by the app and the evaluation) and `last.pt` (to continue training) |
| Learning curves and run record | `.../<run id>/curves.csv`, `.../<run id>/run.json` |
| GPU check | `workspace/reports/ENGINEERING_CHECK.json` |
| Training status | `workspace/reports/TRAINING_STATUS.json` |

## Step 13. Evaluation (validation report)

```bash
./evaluate.sh
```
- **What it does:** compares the three motion models with two baselines (B0: the average movement;
  B1: the real movement of the most similar training sentence) and Model A with the "copy the input"
  baseline, on the **validation set only** (about a tenth of the videos, chosen in step 9). The
  test set is not touched.
- **Expected:** `Completed runs: 12 of 12`, then `Validation report written in ... min: .../workspace/reports/VALIDATION_SUMMARY.md`
  and `"status": "COMPLETE"`. (With missing runs it still works and says `PARTIAL`.)
- Read it: `xdg-open workspace/reports/VALIDATION_SUMMARY.md`, or in the app (step 15, section
  **Study results**, tab **Validation**). Tables: `workspace/eval/val/`, figures: `workspace/eval/val/figures/`.

## Step 14. The final test (ONE time only)

The test set (about a tenth of the videos, chosen in step 9 on the Lab PC) is used **once in
total** for the whole study. The Lab PC is the official
platform for it (your decision G27, recorded as ADR-0053). Read
`docs/OFFICIAL_RESULTS_AND_FINAL_TEST.md` first. Do this only when all 12 runs are finished, you
have read the validation report, and you decide the study is final. **After this, no setting or
model may be changed for the reported study.**

```bash
./evaluate.sh --freeze
```
- **What it does:** pins the chosen checkpoints (by SHA-256), the training and evaluation code and
  the metric settings in `workspace/state/FROZEN_STUDY.json`. It does not touch the test set.
- **Expected:** `Study frozen: .../workspace/state/FROZEN_STUDY.json (hash ...)`.
- **If `Missing completed non-engineering run`:** a training run is not finished (step 11).

```bash
./evaluate.sh --final
```
- **What it does:** checks the freeze, checks that the test set was never used before (in this
  workspace and on this PC), asks for confirmation, records the attempt, then evaluates the
  test set.
- **Expected:** it asks `Type "USE THE TEST SET ONCE" to continue:`. Type exactly
  `USE THE TEST SET ONCE` and press Enter. Then `Final attempt recorded in the workspace: <id>`,
  `Final attempt recorded for this PC: ...`, and at the end
  `Final test evaluation COMPLETE: .../workspace/reports/FINAL_TEST_SUMMARY.md`.
- **If you type anything else:** `Not confirmed. Nothing was done.` (nothing is used up).
- **If it says the test set was already used:** that is the protection working. It cannot be repeated.
- **If it stops with an error after the confirmation:** the attempt counts as used
  (`FAILED_CONSUMED`). Do not try again; keep the log and the workspace, and decide with your team
  how to report it (as was done for the kaggle400 run).

## Step 15. Start the local app

```bash
./run_ui.sh
```
- **Where:** in `~/bdsl_avatar_lab`, on the Lab PC desktop (not over SSH).
- **What it does:** starts the local web app and opens the browser at **http://127.0.0.1:8765/**.
  Only this PC can open it.
- **Expected in the terminal:** `Workspace: ...`, `Device: cuda:0 ...`, one line per model
  (`loaded <run id>` after training), then
  `Open http://127.0.0.1:8765/ in a browser. Press Ctrl+C here to stop the app.`
  Keep this terminal open while you use the app.
- The page needs the internet once to load the 3D library (unless you ran `scripts/vendor_web_libs.sh`).
- Stop it with `Ctrl+C`. Start it again after training finishes, so it loads the new models.
- **If `Address already in use`:** the app already runs in another terminal; or use `./run_ui.sh --port 8800`.
- **If Bangla shows as boxes:** `sudo apt install fonts-noto-core`.

To type Bangla: *Settings → Keyboard → Input Sources → + → Bangla (Probhat)*; switch layouts
with `Super+Space`.

## Step 16. Demonstrate the avatar (before and after training)

The status pill (top right) tells you what the app can show:

| When | Status pill | What you can show |
|---|---|---|
| Before preparation | Demo mode | **Play demo**: a short preview animation (marked *Demo*; not sign language) |
| After preparation, before training | Models not trained yet | A sentence from the dataset: the **recorded movement** on the avatar and the **original video** (marked *Reference*, *Original video*) |
| After training | Models ready | The gloss and **three avatars, one per trained motion model** (marked *Model output*), next to the reference when the sentence is in the dataset |

A demonstration in five steps (after training):
1. `./run_ui.sh`; wait for **Models ready**.
2. **Play demo** shows the avatar itself.
3. Choose a sentence in **Example sentences** (or type one), press **Generate**: Model A writes
   the gloss, and the three motion models sign it on three avatars. Use **Replay**, **Speed**
   (0.25× to 2×) and **Mirror**.
4. The **Details** column shows the input words, the gloss and each model's length and time.
5. Scroll down to **Study results**: the training runs, the validation results (tab
   **Validation**) and, after step 14, the final test results (tab **Final test**), with figures.

Inputs worth trying: an example sentence; a single word such as `আমি`; a sentence with one word
the models do not know (it continues and lists the word under "Not in the vocabulary, so not
signed"); only unknown words or English text (a short message, nothing is generated).

The app uses only the models trained on this Lab PC (from `workspace/runs/`). It never uses models
from anywhere else (for example the earlier Kaggle run) and never invents a missing model: an
untrained model's card says "Not trained yet". Each generation is saved in `workspace/app_outputs/`.

## Step 17. Where the final results are; export and back them up

| Result | Where |
|---|---|
| Validation summary | `workspace/reports/VALIDATION_SUMMARY.md` (tables `workspace/eval/val/`) |
| **Final test summary (official)** | `workspace/reports/FINAL_TEST_SUMMARY.md` (tables `workspace/eval/test/`) |
| Figures | `workspace/eval/val/figures/`, `workspace/eval/test/figures/` |
| Trained models | `workspace/runs/<model>/seed<N>/<run id>/best.pt` |
| Study freeze and final-test record | `workspace/state/FROZEN_STUDY.json`, `workspace/state/FINAL_ATTEMPT_TICKET.json`, `workspace/state/FINAL_TEST_STATE.json`, `workspace/final_attempts/`, and `~/.local/share/bdsl_lab_pc/final_test_attempts/` |
| Preprocessing report | `workspace/reports/PREPROCESSING_REPORT.md` |

Collect all results and evidence in one folder:

```bash
./export_results.sh
```
- **What it does:** copies (never moves) the reports, result tables and figures, the trained
  checkpoints (`best.pt`) with their run records, the freeze and final-test records, the settings
  and the logs into `workspace/exports/results_<date>_<time>/`, with a `SHA256SUMS.txt` list.
  Videos and feature files are not copied.
- **Expected:** `Exported N files (... MiB) to .../workspace/exports/results_...` and a `cp -r` line.

Copy that folder to the USB drive or the big drive, then check the copy:

```bash
cp -r ~/bdsl_avatar_lab/workspace/exports/results_<date>_<time> /media/$USER/MYUSB/
cd /media/$USER/MYUSB/results_<date>_<time> && sha256sum --quiet -c SHA256SUMS.txt && echo "EXPORT OK"
```

Full backup of the whole workspace on the 2.7 TB drive (copies, never moves):

```bash
rsync -a ~/bdsl_avatar_lab/workspace/ /media/dhrubo/df/bdsl_backup/workspace_$(date +%Y%m%d)/
```

---

## Appendix A. The one-command route

`bash run_all.sh` (in `~/bdsl_avatar_lab`) does steps 6-13 by itself: setup, video check, environment check
and tests, then in the background: full preparation, GPU check, training on both GPUs, validation
report. It never runs the freeze or the final test.

| You want to | Type (in `~/bdsl_avatar_lab`) |
|---|---|
| Start, or continue after any stop | `bash run_all.sh` |
| See the progress | `bash run_all.sh --status` |
| Stop safely | `bash run_all.sh --stop` |
| When it says `finished` | `./run_ui.sh`, then steps 14 and 17 |

Do not mix the two routes at the same time (for example `bash run_all.sh` while a manual
`./train.sh --background` job runs). One route at a time; both use the same workspace, so you
can switch after a job has finished.

## Appendix B. Stop, reboot, power cut

Nothing is lost by stopping. Preparation keeps finished videos; training keeps a checkpoint every
10 steps and after every epoch. After a reboot: `cd ~/bdsl_avatar_lab`, then repeat the command that was
running (`./prepare_dataset.sh --background --workers 12`, the two `./train.sh --background ...`
lines, or `bash run_all.sh`). `./status.sh` always says where things stand and the next step.

## Appendix C. Common errors

| Message | What to do |
|---|---|
| `Permission denied` for `./something.sh` | `chmod +x ~/bdsl_avatar_lab/*.sh ~/bdsl_avatar_lab/scripts/*.sh` (a USB copy loses this flag) |
| `bdsl_avatar_lab/.venv is missing. Run ./setup.sh first.` | `bash setup.sh` (step 7) |
| `The video folder ... has only N of the 5010 dataset videos` | The video copy is incomplete: run the `rsync` command of step 3 again |
| `[FAIL] Dataset spreadsheet ... different from the owner-confirmed version` | Copy `bdsl_avatar_lab/data/metadata/FinalSheet2.xlsx` again; never edit it |
| `[FAIL] Model A input sentences ...` | Copy the whole `bdsl_avatar_lab` folder again (`COPY OK`). If it stays FAIL, do not prepare or train (docs/TROUBLESHOOTING.md) |
| `The dataset videos were not found` | Copy the videos into `~/bdsl_avatar_lab/data/raw_videos` (step 3), or set `video_dir` in `config/lab_pc.yaml` |
| Videos on `/media/...` missing after a reboot | Open that drive once in the Files app, then run the command again |
| `STOPPED at step 'prepare'` (one-command route) | Open `workspace/reports/PREPROCESSING_REPORT.md`: it names missing or failed videos |
| `STOPPED at step 'train'` (one-command route) | `bash run_all.sh --status` names the run; `bash run_all.sh` again continues it |
| `[FAIL] PyTorch + CUDA` | Restart the PC; then `bash setup.sh` again. Do not change the driver |
| `GPU out of memory` | `nvidia-smi`: close other programs on that card; then run the same command again |
| `Another '...' job is already running` | That job is still working (`./status.sh`); wait or `kill` it |
| `Freeze the study first` | `./evaluate.sh --freeze` before `--final` |
| App: page empty, avatar does not load | Connect to the internet once and reload, or `bash scripts/vendor_web_libs.sh` |

More: `docs/TROUBLESHOOTING.md`. First steps for any problem: `./status.sh`, `./verify.sh --env`,
and the newest file in `workspace/logs/`.

## Appendix D. What was tested before delivery, and what only the Lab PC can show

| Part | Before delivery (computer without an NVIDIA GPU) | Needs the Lab PC |
|---|---|---|
| Automated tests | passed | `./verify.sh` on Ubuntu |
| Video names and spreadsheet check | the real 5,010-video folder: "5010 of 5010 dataset videos" | step 3 / step 7 |
| Model A input sentences from FinalSheet2 | made from the real FinalSheet2: 3,378 meanings, 3,378 different sentences, fingerprint recorded | the row `Model A input sentences` (step 7) |
| Split made from the videos and FinalSheet2 | the real 5,010 videos: no group crosses sets, no earlier-used video in the test set | step 9.2 (the report) |
| Preparation with MediaPipe | 40 real videos: PASS | the full 5,010 videos |
| Training, resume, best checkpoint | short CPU runs | the 12 runs on the RTX 3090 cards, speed and memory |
| Validation report, export, results view | on the 40-video test models | on the real models |
| One-time final test protocol | the protections are tested; the test set was never opened | step 14, once |
| Setup scripts on Ubuntu, driver 580 with PyTorch CUDA 13, two GPUs | not possible there | steps 7-10 |

Write what you saw (date, PASS/FAIL, notes) in a file such as `workspace/reports/MY_CHECKS.md`;
`./export_results.sh` copies it together with the results.

## Appendix E. Final end-to-end check

After preparation and training are complete:

```bash
./verify.sh                 # automated tests
./verify.sh --e2e           # starts the app server, generates validation sentences with all models, checks references and video streaming
./run_ui.sh                 # then check by eye
```

Browser checklist (tick each):
- [ ] The status at the top right says **Models ready**.
- [ ] **Play demo** shows the avatar waving with a *Demo* chip.
- [ ] An example sentence shows three *Model output* cards that move, plus the reference and the original video.
- [ ] Speed 0.5× and 2× visibly change the speed; **Replay** restarts all cards together.
- [ ] An unknown word is listed; English input shows "Please enter text in Bangla."
- [ ] The three models move differently and are not frozen. If a model barely moves, write it down:
  that is "damped" motion, a known risk, not a fault of the app.
- [ ] **Study results** shows the 12 training runs and the validation tables.

## Appendix F. Final checklist

- [ ] `COPY OK`; `ls ~/bdsl_avatar_lab/data/raw_videos/*.mp4 | wc -l` prints `5010`
- [ ] `./verify.sh --env`: `Dataset spreadsheet` and `Model A input sentences` are PASS
- [ ] `workspace/reports/PREPROCESSING_REPORT.md`: 0 missing, 0 failed, sentences as tested, earlier-used videos in test: 0
- [ ] All 12 training runs `completed` (`./status.sh`)
- [ ] `workspace/reports/VALIDATION_SUMMARY.md` read
- [ ] Appendix E done: the app shows **Models ready**, three moving avatars and the study results
- [ ] Freeze and final test done once, by your decision (step 14)
- [ ] `./export_results.sh` done and the export copied to a second drive (step 17)

## Appendix G. Settings you may change

Only `config/lab_pc.yaml`. Run `./status.sh` after editing: it re-reads the file and names problems.

| Setting | Default | Change it when |
|---|---|---|
| `video_dir` | `data/raw_videos` | the videos stay in another folder (write its full path) |
| `workspace_dir` | `workspace` | outputs should go to another disk (never after training started) |
| `gpu` | `auto` | you want a fixed card (0 or 1); `--gpu N` does it for one command |
| `extract_workers` | 6 | preparation should use more or fewer MediaPipe processes (about 1.5 GB RAM each) |
| `frame_budget` | 7200 | only after "GPU out of memory": lower it, e.g. to 3600 |
| `session_hours` | 0 | training should stop by itself after this many hours (it can continue later) |
| `app.port`, `app.device`, `app.seed` | 8765, `auto`, 42 | the port is taken; the app should use the CPU; another seed's models should be shown |

Never change `source_workbook` or `split_policy`, and never edit `config/study.yaml`,
`config/extraction.yaml` or `config/prior_exposure.yaml`: they define the study.
