# Lab PC Execution Guide

Lab PC: Ubuntu 24.04.5 LTS, Intel Core i9-14900K, 62 GiB RAM, two NVIDIA RTX 3090 (24 GB each),
NVIDIA driver 580.196.07 ("CUDA Version: 13.0").

## Quick start (everything in two commands)

Open a terminal (`Ctrl+Alt+T`) and type:

```bash
cd ~/lab_pc
bash run_all.sh
```

It sets everything up, finds the videos, checks the PC, and then prepares the data, trains all
models and writes the validation report **by itself in the background** (about 6-24 hours,
ESTIMATE). You may close the terminal. When it has finished:

```bash
cd ~/lab_pc
./run_ui.sh
```

The app opens in the browser at **http://127.0.0.1:8765/**.

| You want to | Type (in `~/lab_pc`) |
|---|---|
| See the progress | `bash run_all.sh --status` |
| Stop safely | `bash run_all.sh --stop` |
| Continue after a stop, a crash or a reboot | `bash run_all.sh` |
| Open the app (any time) | `./run_ui.sh` |

Nothing is ever lost by stopping or by running a command again.

---

## Part 1 — What the project does

You type a **Bangla sentence**; a **3D avatar** shows it in **Bangladeshi Sign Language (BdSL)**.

1. **Model A** turns the Bangla sentence into a *gloss* (the sign words in signing order).
2. Three **motion models** turn the gloss into movement: **Model B** (non-autoregressive
   Transformer), **Attention BiGRU** and **Progressive Transformer**. The app shows all three side by side.
3. The movement (15 frames per second, 208 numbers per frame for body, hands and face) is smoothed
   and played on the avatar.

The models learn from the 5,010 dataset videos. **MediaPipe** finds the body, hand and face points
in every video frame; those points are what the motion models learn to produce.

## Part 2 — What is already complete

- The code, the one-command run, the app and the documents in this folder.
- Tested before delivery on a computer without an NVIDIA GPU: 142 automated tests passed; 40 real
  dataset videos were prepared with MediaPipe and gave the same frame counts and coverage as the
  frozen research features; short test models were trained; the app was checked in a browser.

## Part 3 — What remains (done by `bash run_all.sh` on the Lab PC)

Setup, MediaPipe preparation of all videos, the GPU check, training of 12 runs (Model A and the three
motion models, seeds 42, 43, 44), and the validation report. After that, two decisions stay with
you: the study freeze and the one-time final test (Part 10).

## Part 4 — Lab PC preparation

**Copy the folder.** Put the `lab_pc` folder from the USB drive into your home folder:

```bash
cp -r /media/$USER/<USB name>/lab_pc ~/lab_pc
cd ~/lab_pc
sha256sum --quiet -c COPY_CHECK.sha256 && echo "COPY OK"
```

You should see `COPY OK`. If a `FAILED` line appears, copy the folder again. If `~/lab_pc` already
exists from an older copy, rename it first: `mv ~/lab_pc ~/lab_pc_old`.

**Storage (chosen automatically).**

| What | Where | Size (ESTIMATE) |
|---|---|---|
| Code | `~/lab_pc` | 40 MB |
| Python environment | `~/lab_pc/.venv` | 6-8 GB |
| Results: features, checkpoints, logs, reports | `~/lab_pc/workspace` | 5-15 GB |
| Raw videos | where they already are; only read, never changed | about 67 GB |

Everything new goes to your home folder on `/` (115 GB free): about 20-30 GB in total. The big
2.7 TB drive (`/media/dhrubo/df`) is used only if the videos are on it, and for backups (Part 14).

## Part 5 — Environment setup (step A of `bash run_all.sh`)

Installed only when missing: `uv` (a Python installer, in your home folder), a few Ubuntu libraries
(`libgl1`, `libglib2.0-0t64`, `libegl1`, `libgles2`, `libportaudio2`, `curl`; this is the only part
that may ask for your password), the Python packages in `~/lab_pc/.venv`, and the PyTorch build
for your NVIDIA driver. Your system Python, the NVIDIA driver and the rest of Ubuntu are not changed.
It needs internet (about 4 GB of downloads).

You should see `Setup finished (environment check skipped).` and then step B.

## Part 6 — GPU and CUDA verification (step C)

| Word | Meaning | On this PC |
|---|---|---|
| NVIDIA driver | The system program that lets software use the GPU (`nvidia-smi`) | 580.196.07, working |
| "CUDA Version: 13.0" | The newest CUDA version this driver can run | 13.0 |
| CUDA runtime | The CUDA libraries a program uses while it runs | comes inside PyTorch |
| CUDA toolkit / `nvcc` | Tools to compile new GPU code | not needed, not installed |
| PyTorch CUDA build | PyTorch made for one CUDA version | the CUDA 13 build, chosen by setup |

Step C runs the environment check and the automated tests. You should see rows like
`[PASS] NVIDIA driver  driver 580.196.07; GPU 0 ...; GPU 1 ... (used by lab_pc)` and
`[PASS] PyTorch + CUDA  ... NVIDIA GeForce RTX 3090 (24.0 GiB, sm_86)`, then `... passed` with no `failed`.

**Two GPUs.** Each training job uses one card. The run uses **both**: Model A, Model B and the
Attention BiGRU on the free card (GPU 1), the Progressive Transformer (the slowest) on the other
card. A card with less than 6 GB free is skipped. Mixed precision is off: it would change the
numbers the study is based on.

## Part 7 — Dataset preparation (step B and the start of step D)

**Step B** looks for the folder that contains `0.mp4 ... 5009.mp4` (in your home folder, `/media`,
`/mnt` and the rest of the disk) and saves it in `config/lab_pc.yaml`. You should see
`Found: <folder> (5010 videos)`. If several folders are found it asks you to choose a number; if
none is found it asks you to paste the folder path (open the Files app, find the folder, copy its path).

**Step D** then prepares the data: it checks the spreadsheets, fingerprints every video, keeps the
frozen research split (train 4,051 / validation 583 / test 376 rows), runs MediaPipe, checks the
quality, freezes the data and computes the normalization from the training videos only.
Report: `workspace/reports/PREPROCESSING_REPORT.md`.

## Part 8 — Feature extraction

Per frame, 208 numbers: body 27 (9 upper-body points), left hand 63 and right hand 63 (21 points
each), face 55 (52 expression values and the head angle). Missing hands are marked as missing,
never invented. Output: `workspace/features/by_sha/<fingerprint>.npz`, one file per unique video.

Time (ESTIMATE): 1-4 hours with 12 parallel MediaPipe processes (chosen from the CPU and memory).

**Why MediaPipe 0.10.35, not the newest 1.4.0?** Both are official releases. 0.10.35 is the
version that made the frozen research features, and this code is tested with it. Using the same
version means the Lab PC features can be checked against the research features: the report
(section 6) compares frame counts and how often body, hands and face were found, video by video.
If they match, the Lab PC setup is proven correct, and results stay fair to compare with the
earlier experiments, because any difference then comes from the models, not from a different
landmark detector. Version 1.4.0 (December 2026) is new, has never been run with this code and may
detect points slightly differently, so that comparison would be lost.

## Part 9 — Training (step D, automatic)

| | Optimistic | Realistic | Conservative |
|---|---|---|---|
| GPU check (tiny test runs, never results) | 2 min | 5 min | 15 min |
| 12 training runs on two GPUs | 4 h | 7-9 h | 15 h |

Each run stops early after 12 epochs without improvement (at most 120). Saved in
`workspace/runs/<model>/seed<N>/<run>/`: `last.pt` every 10 steps and after every epoch,
`best.pt` at the best validation epoch, `curves.csv`, `run.json`. A stop, crash, power cut or reboot
loses at most the last 10 steps: run `bash run_all.sh` again and it continues.

Progress: `bash run_all.sh --status` shows every run with its epochs and best validation score.
`watch -n 5 nvidia-smi` shows both GPUs working (Ctrl+C to leave).

## Part 10 — Evaluation (end of step D, automatic)

The validation report uses the 583 validation rows only; the test set stays closed.
Open it with `xdg-open workspace/reports/VALIDATION_SUMMARY.md`. It compares:
- the three motion models with two baselines (the average movement, and the real movement of the
  most similar training sentence): position error, hand-shape error, timing-tolerant (DTW) error,
  duration error, speed and movement energy (near 1.0 = moves as much as the real signer);
- Model A with a "copy the input" baseline: WER (lower is better), BLEU-4 and chrF (higher is better);
- 95% intervals and the spread over the three seeds. A model is better only when the intervals do not overlap.

**Your decision, never automatic:** `./evaluate.sh --freeze` pins the final models, then
`./evaluate.sh --final` uses the test set **once** (you must type a confirmation sentence).

## Part 11 — Local web UI

```bash
cd ~/lab_pc
./run_ui.sh
```

- Opens **http://127.0.0.1:8765/** in the browser by itself (only on this PC; other computers cannot open it).
- Stop the app with `Ctrl+C` in the terminal. Start it again after training to load the new models.
- The page loads the 3D library from the internet the first time.

On the page: a text box for Bangla, **Generate** (or `Ctrl+Enter`), **Play demo**, **Clear** and
**Example sentences**; a player with **Pause/Play**, **Replay**, **Speed** and **Mirror**; one avatar
per motion model with its own progress bar; and **Details** on the right (the words, the gloss,
the models' timing, the matching dataset video). The status at the top right says **Models ready**
when the trained models are loaded.

## Part 12 — Before and after training

| When | What the app shows |
|---|---|
| Before preparation | **Play demo**: a short preview animation of the avatar ("Demo") |
| After preparation | For a sentence from the dataset: the recorded movement on the avatar and the original video ("Reference", "Original video") |
| After training | The gloss and three avatars, one per motion model ("Model output"), next to the reference when the sentence is in the dataset |

## Part 13 — If something stops

`bash run_all.sh` stops with a line `STOPPED at step '...'` and the reason. Fix the reason, then run
`bash run_all.sh` again.

| Message | What to do |
|---|---|
| `[FAIL] NVIDIA driver` / `PyTorch + CUDA` | Restart the PC once, then `bash run_all.sh`. Do not change the driver |
| `apt` asks for a password you do not have | Ask the administrator to run the `sudo apt-get install ...` line shown; then `bash run_all.sh` |
| Download errors | Check the internet connection; with a proxy: `export HTTPS_PROXY=http://<proxy>:<port>` |
| `The dataset videos were not found` | Paste the folder path when asked, or set `video_dir` in `config/lab_pc.yaml` |
| Videos on `/media/...` missing after a reboot | Open that drive once in the Files app, then `bash run_all.sh` |
| `STOPPED at step 'prepare'` | Open `workspace/reports/PREPROCESSING_REPORT.md`: it names missing or failed videos |
| `STOPPED at step 'train'` | `bash run_all.sh --status` names the run; run `bash run_all.sh` again to continue |
| `GPU out of memory` | Close other programs that use the GPU (`nvidia-smi`), then `bash run_all.sh` |
| App: Bangla shows as boxes | `sudo apt install fonts-noto-core` |
| App: avatar area stays empty | Connect to the internet once and reload the page |

More: [TROUBLESHOOTING.md](TROUBLESHOOTING.md).

## Part 14 — Complete workflow

1. Copy `lab_pc` to `~/lab_pc`; `COPY OK` (Part 4).
2. `bash run_all.sh` (Parts 5-10 run by themselves).
3. `bash run_all.sh --status` from time to time; after a stop or reboot `bash run_all.sh` again.
4. When the status says `finished`: `./run_ui.sh` and read `workspace/reports/VALIDATION_SUMMARY.md`.
5. Back up the results (copies, never moves):
   `rsync -a ~/lab_pc/workspace/ /media/dhrubo/df/bdsl_backup/workspace_$(date +%Y%m%d)/`
6. Decide on the study freeze and the one-time final test (Part 10).

## Part 15 — Final checklist

- [ ] `COPY OK`
- [ ] `bash run_all.sh --status` says `One-command run : finished`
- [ ] All 12 training runs `completed`
- [ ] `workspace/reports/PREPROCESSING_REPORT.md`: 0 missing, 0 failed, split 4,051 / 583 / 376
- [ ] `workspace/reports/VALIDATION_SUMMARY.md` read
- [ ] App shows **Models ready** and three moving avatars for an example sentence
- [ ] Results backed up
- [ ] Freeze and final test done once, by your decision
