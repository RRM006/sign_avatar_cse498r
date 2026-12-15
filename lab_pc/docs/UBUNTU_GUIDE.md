# Ubuntu Lab PC guide (step by step)

Every command below is for **Ubuntu** (22.04 or 24.04 LTS), typed in a terminal
(open one with `Ctrl+Alt+T`). Lines starting with `#` are comments; do not type them.
`ESTIMATE` means a time that has not been measured on the Lab PC yet.

For the owner's Lab PC (two RTX 3090, a 2.7 TB drive under `/media`) the plan, storage layout, GPU
choice and time estimates are in [LAB_PC_EXECUTION_GUIDE.md](LAB_PC_EXECUTION_GUIDE.md); this page
is the step-by-step reference.

Contents: 1 Copy the folder · 2 Raw dataset location · 3 Check GPU and system · 4 Ubuntu libraries ·
5 Python · 6 PyTorch and MediaPipe · 7 Verify CUDA · 8 Verify MediaPipe · 9 Preprocess the dataset ·
10 Read the preprocessing report · 11 Train · 12 Resume training · 13 Evaluate · 14 Start the app ·
15 Test Bangla input · 16 Compare the three models · 17 Troubleshooting · 18 Final end-to-end check

---

## 1. Copy the folder from the USB drive

Plug in the USB drive. Ubuntu mounts it under `/media/<your user name>/<drive name>`.

```bash
ls /media/$USER/                      # shows the drive name, for example MYUSB
cp -r /media/$USER/MYUSB/lab_pc ~/lab_pc
cd ~/lab_pc
ls                                    # you should see setup.sh, config, src, web, ...
du -sh .                              # about 40 MB
sha256sum --quiet -c COPY_CHECK.sha256 && echo "COPY OK"   # checks every file arrived intact
```

`COPY OK` means all files arrived byte-identical. Any `FAILED` line names a
file that was damaged or not copied: copy the folder again.

Work from the copy in your home folder, **not** directly on the USB drive (USB file systems do not
keep Linux permissions or links). The first script you run makes all scripts executable.

## 2. Raw dataset location

The videos are already on the Lab PC. Find their folder; it must directly contain `0.mp4`,
`1.mp4`, ..., `5009.mp4`:

```bash
ls /path/to/SIGN_LANGUAGE_DATA | head          # example names: 0.mp4 1.mp4 10.mp4 ...
ls /path/to/SIGN_LANGUAGE_DATA/*.mp4 | wc -l   # should print 5010
```

Then tell lab_pc where they are. Open the settings file:

```bash
nano config/lab_pc.yaml          # or: gedit config/lab_pc.yaml
```

and change the `video_dir` line under `dataset:` to the full path, for example:

```yaml
dataset:
  video_dir: /home/YOUR_USER_NAME/datasets/SIGN_LANGUAGE_DATA
```

Save (`Ctrl+O`, `Enter`, `Ctrl+X` in nano). Other ways (a link, or copying the videos) are in
[data/raw_videos/README.md](../data/raw_videos/README.md). The pipeline only reads the videos.

## 3. Check the GPU and the system

```bash
bash scripts/check_system.sh
nvidia-smi
```

`nvidia-smi` must list the RTX 3090 and a driver version. Read the line `CUDA Version: 12.x/13.x`:
that is the newest CUDA the driver supports.

**If `nvidia-smi` is not found** (no NVIDIA driver):

```bash
sudo ubuntu-drivers devices          # shows the recommended driver, e.g. nvidia-driver-580
sudo ubuntu-drivers install          # installs the recommended driver
sudo reboot
```

Or use the app *Software & Updates → Additional Drivers* and pick the recommended "proprietary,
tested" driver. If Secure Boot is on, Ubuntu asks for a password during installation and shows a
blue "Enroll MOK" screen after the reboot: choose *Enroll MOK*, then enter that password.
`setup.sh` never installs or changes the driver itself. Do **not** install a separate CUDA toolkit:
PyTorch brings its own CUDA runtime.

## 4. Ubuntu libraries (needs sudo)

`setup.sh` (next step) does this for you. It installs, **only if missing**: `curl`,
`ca-certificates`, `libgl1`, `libglib2.0-0` (named `libglib2.0-0t64` on 24.04), `libegl1`,
`libgles2`. It shows the exact `apt-get` command and asks before running it. To do only this part:

```bash
bash scripts/install_system_deps.sh
```

If you have no sudo rights, ask the lab administrator to run the `apt-get install` line it prints.

## 5. Python (and the whole setup)

```bash
cd ~/lab_pc
bash setup.sh
```

It runs five stages and asks before installing anything:
1. machine report, 2. missing Ubuntu libraries, 3. Python environment, 4. model file check,
5. environment check (a PASS/WARN/FAIL table; every FAIL line says how to fix it).

The Python environment is `lab_pc/.venv` with **Python 3.12**, created with `uv` (installed into
`~/.local/bin` if missing; uv downloads Python 3.12 itself if Ubuntu does not have it). Your system
Python is not changed. Re-running `setup.sh` is safe: correct packages are kept.

Options: `bash setup.sh --yes` (no questions), `bash setup.sh --cpu-only` (no GPU; tests and app only).

## 6. PyTorch and MediaPipe

All Python packages are pinned in `requirements/lab-linux.txt` (the versions tested together for this
project, including **MediaPipe 0.10.35**, which made the research features). PyTorch is
chosen for your driver:

| `nvidia-smi` driver | PyTorch build tried | Why |
|---|---|---|
| 580 or newer | PyTorch 2.14.1 from PyPI (CUDA 13.0), then the cu130 build | the main project's tested version; CUDA 13 needs driver 580+ |
| 525 to 579 | PyTorch 2.14.1 cu128 (not published, so it is skipped), then cu126 (CUDA 12.6) | CUDA 12 builds run on drivers 525+ (NVIDIA minor-version compatibility) |
| older or none | stops and explains | update the driver first (step 3) |

The installer tests the GPU after installing and only keeps a build that works. To force a build:

```bash
TORCH_INDEX=cu128 bash scripts/install_python_env.sh
# if 2.14.1 has no build for your driver, pick a version that does (see pytorch.org "Previous versions"):
TORCH_VERSION=2.9.1 TORCH_INDEX=cu128 bash scripts/install_python_env.sh
```

A different PyTorch version is an engineering difference (small numerical differences), not a
method change; it is recorded in every run (`run.json`, `workspace/reports/installed_packages.txt`).

## 7. Verify CUDA

```bash
./verify.sh --env
```

The row `PyTorch + CUDA` must be PASS and name the RTX 3090 with about 24 GiB. The first line says
which card the command uses (`GPU: number 1, ...`; `hardware.gpu: auto` picks the card with the
least memory in use, `--gpu N` chooses). Direct check:

```bash
.venv/bin/python -c "import torch; print(torch.__version__, torch.version.cuda, torch.cuda.is_available(), torch.cuda.get_device_name(0))"
```

Expected: a version, a CUDA number, `True`, `NVIDIA GeForce RTX 3090`.

## 8. Verify MediaPipe

The `MediaPipe` row of `./verify.sh --env` checks the version, the model file hash, and runs the
Holistic model once. Then run the MediaPipe tests, including one real dataset clip:

```bash
.venv/bin/python -m pytest -m mediapipe -v
```

All must say PASSED (the real-clip test says SKIPPED if `dataset.video_dir` is wrong).
Then run the whole automated test suite once:

```bash
./verify.sh
```

## 9. Preprocess the complete dataset

Optional first: a quick ENGINEERING trial with 40 short videos (about 2-5 minutes; a separate
workspace; never results):

```bash
./prepare_dataset.sh --subset 40
```

Then the full dataset. It takes hours (ESTIMATE 1-4 h on the Core i9 with 12 MediaPipe processes;
measured before delivery: 40 short videos in 1.8 minutes with 4 processes), so run it in the
background:

```bash
./prepare_dataset.sh --background
tail -f workspace/logs/prepare_*.log        # watch progress (Ctrl+C stops watching, not the job)
./status.sh                                 # overall status
```

Steps: spreadsheet check → video inventory and SHA-256 → split → MediaPipe extraction →
quality checks → data freeze → normalization fitted on the training set → report.
More parallel MediaPipe processes: `./prepare_dataset.sh --workers 8` (or `hardware.extract_workers`
in the settings; each needs about 1.5 GB RAM). If it stops for any reason, run
`./prepare_dataset.sh` again: finished videos are kept. Once frozen, running it again only rewrites
the report.

## 10. Read the preprocessing report

```bash
xdg-open workspace/reports/PREPROCESSING_REPORT.md      # or: less workspace/reports/PREPROCESSING_REPORT.md
```

Check:
- **Raw videos**: missing 0; "Same video bytes as the research reference: 5010 ... IDENTICAL".
- **Split**: policy `frozen_reference`, counts train 4051 / val 583 / test 376 rows, leakage warnings 0.
  If warnings appear, they are listed in `workspace/data/SPLIT_POLICY_REPORT.json`; the research
  split is kept unchanged and you decide with the owner (see docs/PREPROCESSING_AND_MEDIAPIPE.md).
- **Extraction**: status PASS, failed videos 0 (otherwise `workspace/qc/extraction_failures.csv`).
- **Landmark quality** and **Comparison with the frozen research features**: frame counts should be the
  same and coverage values close. Small differences can come from different CPU/OS math.

## 11. Train

First the 2-minute GPU engineering check (tiny runs in a separate folder; never results):

```bash
./train.sh --check
```

It must end with `Engineering check: PASS` and shows the peak GPU memory per model. Then the study
(Model A, then Model B, Attention BiGRU, Progressive; seeds 42, 43, 44 each = 12 runs):

```bash
./train.sh --background
./status.sh                         # epochs, best validation score per run
nvidia-smi                          # GPU in use
tail -f workspace/logs/train_*.log  # one line per epoch
```

ESTIMATE: Model A minutes per seed; each motion run 1-6 hours (early stopping after 12 epochs
without improvement, at most 120 epochs). The engineering check prints real per-step times.
Each job trains on one GPU. A second job is refused only if it asks for a model that is already
being trained, so with two GPUs you can split the models, for example
`./train.sh --background --gpu 1 --models model_a model_b attn_bigru` and
`./train.sh --background --gpu 0 --models progressive`.
Memory knobs (only if you see "out of memory"): `hardware.frame_budget` and `physical_batch` in
`config/lab_pc.yaml` (see docs/TRAINING_AND_EVALUATION.md).

## 12. Resume training

Just run the same command again:

```bash
./train.sh            # or ./train.sh --background
```

Each run saves a checkpoint every 10 steps and after every epoch (with the random-number state), so
after a crash, power cut or `Ctrl+C` it continues from the last checkpoint. Finished runs are
skipped. A run that **failed** (an error) is kept for inspection and a new run starts. To start
over on purpose: `./train.sh --fresh` (old runs are kept). Stop a background job safely with the
`kill <number>` line it printed; nothing is lost except the steps since the last checkpoint.

## 13. Evaluate

```bash
./evaluate.sh
xdg-open workspace/reports/VALIDATION_SUMMARY.md
```

The validation report compares the three motion families with the B0 (mean motion) and B1
(retrieval) baselines and Model A with the copy baseline, with 95% block-bootstrap intervals.
It runs with partial results too (marked PARTIAL). Read "How to read this" at its end.

When the study is final (all 12 runs, the owner agrees):

```bash
./evaluate.sh --freeze       # pins checkpoints, code and metric settings
./evaluate.sh --final        # the test set, ONCE. You must type: USE THE TEST SET ONCE
```

The final test can never be repeated in this workspace.

## 14. Start the app

```bash
./run_ui.sh
```

The browser opens http://127.0.0.1:8765/ (if not, open that address yourself). The terminal shows
which models were loaded. Over SSH no browser is opened; the terminal prints the
`ssh -L 8765:127.0.0.1:8765 ...` line to use on your own computer. Stop with `Ctrl+C`. Restart it after training finishes, so it loads the
new checkpoints. The page needs internet once to load three.js from jsDelivr (the browser then
caches it); for fully offline use run `bash scripts/vendor_web_libs.sh` once.

## 15. Test Bangla input

Add a Bangla keyboard: *Settings → Keyboard → Input Sources → + → Bangla → Bangla (Probhat)*
(or another Bangla layout you know). Switch layouts with `Super+Space`. If Bangla letters show as
boxes, install a font: `sudo apt install fonts-noto-core` (24.04) or `sudo apt install fonts-beng`.

In the app, try:
1. **An example sentence**: choose one in *Example sentences* and press **Generate**.
2. **A single word**, for example `আমি`.
3. **A sentence with an unknown word**: it continues and lists the word ("Not in the vocabulary, so not signed").
4. **Only unknown words or English text**: a short message, nothing is generated.

## 16. Compare the three motion models

After Generate you see up to five cards, each with a chip:
- **Model output**: Model B (non-autoregressive Transformer), Attention BiGRU and Progressive
  Transformer, all from the same predicted gloss, same avatar, camera and smoothing.
- **Reference** and **Original video**: only when the sentence exactly matches a training/validation
  sentence: the recorded movement on the avatar and the recorded video. Test-set sentences stay
  hidden until the final evaluation.
- **Demo** (*Play demo*): a short preview animation, not sign language.
- **Test model**: added next to outputs of short test models (engineering subset only).

Controls: Pause/Play, Replay, Speed (0.25× to 2×), Mirror (swaps left and right). The Details
column shows the input words, the predicted gloss with training counts, and each model's length and time.
Each result is saved in `workspace/app_outputs/`.

## 17. Troubleshooting

See [TROUBLESHOOTING.md](TROUBLESHOOTING.md). First steps for any problem: `./status.sh`,
`./verify.sh --env`, and the newest log in `workspace/logs/`.

## 18. Final end-to-end check

After training (and preparation) are complete:

```bash
./verify.sh                 # automated tests
./verify.sh --e2e           # starts the app server, generates validation sentences with all models, checks references and video streaming
./run_ui.sh                 # then check by eye:
```

Browser checklist (tick each):
- [ ] The status at the top right says "Models ready".
- [ ] *Play demo* shows the avatar waving with a "Demo" chip.
- [ ] An example sentence shows three "Model output" cards that move, plus the reference and the original video.
- [ ] Speed 0.5× and 2× visibly change the speed; Replay restarts all cards together.
- [ ] An unknown word is listed; English input shows "Please enter text in Bangla."
- [ ] The models' movements look different from each other and are not frozen (if a model barely moves, note it: that is "damped" motion, a known risk).

Record what you saw in `agent/VERIFICATION_STATUS.md` (date, PASS/FAIL, notes).

---

### Where the outputs are

| What | Where |
|---|---|
| Logs of every command | `workspace/logs/` |
| Preprocessing report | `workspace/reports/PREPROCESSING_REPORT.md` |
| Features (MediaPipe) | `workspace/features/by_sha/` |
| Checkpoints | `workspace/runs/<model>/seed<N>/<run id>/best.pt` and `last.pt` |
| Training curves | `.../<run id>/curves.csv` |
| Validation report | `workspace/reports/VALIDATION_SUMMARY.md`, tables in `workspace/eval/val/` |
| App results | `workspace/app_outputs/` |
