# Troubleshooting

First steps for any problem: `./status.sh`, `./verify.sh --env`, and the newest log file in
`workspace/logs/`. Every command can be re-run safely; finished work is kept.

## Setup

| Symptom | Cause | Fix |
|---|---|---|
| `Permission denied` when running `./setup.sh` | The USB copy lost the executable flag | `bash setup.sh` (it sets the flags), or `chmod +x *.sh scripts/*.sh` |
| `$'\r': command not found` | A script was edited with an editor that saved CRLF line endings | `sed -i 's/\r$//' *.sh scripts/*.sh` |
| `lab_pc/.venv is missing` | Setup not run, or the folder was moved | `bash setup.sh` (a moved folder needs a new .venv: `rm -rf .venv && bash setup.sh`) |
| apt asks for a password / "not in the sudoers file" | Administrator rights needed for Ubuntu libraries | Ask the administrator to run the `apt-get install ...` line that `scripts/install_system_deps.sh` prints |
| `uv: command not found` after installing | `~/.local/bin` not on PATH in this terminal | Open a new terminal, or `export PATH="$HOME/.local/bin:$PATH"`; setup.sh finds it anyway |
| Downloads fail | No internet or a proxy | Check `curl -I https://pypi.org`; with a proxy set `export HTTPS_PROXY=http://proxy:port` before `bash setup.sh` |

## PyTorch and CUDA

| Symptom | Cause | Fix |
|---|---|---|
| `nvidia-smi: command not found` | No NVIDIA driver | `sudo ubuntu-drivers install`, reboot (UBUNTU_GUIDE step 3) |
| `NVIDIA-SMI has failed ... couldn't communicate with the driver` | Driver installed but not loaded (often after a kernel update, or Secure Boot blocked it) | Reboot. With Secure Boot, complete the "Enroll MOK" screen, or re-run `sudo ubuntu-drivers install` and reboot |
| `PyTorch + CUDA: CUDA not usable` | PyTorch's CUDA build is newer than the driver supports | Re-run `bash scripts/install_python_env.sh` (it picks a matching build). Driver 525-579: CUDA 12 builds; 580+: CUDA 13 |
| "Could not get a working PyTorch 2.14.1" | That version has no build for your driver | Update the driver to 580+ (recommended), or choose an older PyTorch with a CUDA 12 build: `TORCH_VERSION=2.9.1 TORCH_INDEX=cu128 bash scripts/install_python_env.sh` |
| `CUDA error: no kernel image is available` | A build without RTX 30-series support (very unusual) | Use one of the official builds above |
| "GPU out of memory" during training | Another program uses the GPU, or the memory knobs are too high | `nvidia-smi` to find other GPU users and stop them. Otherwise lower `hardware.frame_budget` (e.g. 7200 → 3600) in `config/lab_pc.yaml` and run `./train.sh --fresh` for that model (a memory-knob change starts a new run) |
| Training refuses: "PyTorch cannot see a CUDA GPU" | No working CUDA | Fix CUDA first. `--allow-cpu` exists but CPU training takes days |

## MediaPipe and video

| Symptom | Cause | Fix |
|---|---|---|
| `ImportError: libGL.so.1` / `libEGL.so.1` / `libgthread` | Missing Ubuntu libraries | `bash scripts/install_system_deps.sh` |
| `OSError: PortAudio library not found` | `sounddevice` (a MediaPipe dependency) needs the PortAudio library | `sudo apt install libportaudio2` (setup installs it when missing) |
| "MediaPipe model file hash differs" | A different `holistic_landmarker.task` | Copy `assets/models/holistic_landmarker.task` from the USB again (`bash scripts/restore_assets.sh` downloads it only if the hash matches) |
| "Some expected videos are missing" | Wrong `dataset.video_dir`, or videos in subfolders | Fix the path; the folder must directly contain `0.mp4` ... (see `workspace/data/DATASET_DISCOVERY.json`) |
| Some videos in `qc/extraction_failures.csv` with "No valid body frames" | MediaPipe found no person in that video | Look at the video. Missing bodies are never invented; the data freeze waits until every video has features. Ask the owner how to handle a truly unusable video (it is a dataset decision) |
| "Feature identity changed; use a new workspace" | Extraction code or settings changed after some features were made | Features from different code are never mixed. Restore the code, or start a new workspace (`workspace_dir` in the settings) |
| "Cannot extend a frozen feature set" | Data already frozen | Nothing to do; use the existing features |
| Preparation is slow | Few workers | `./prepare_dataset.sh --workers 8` (about 1.5 GB RAM each) |

## Training and evaluation

| Symptom | Cause | Fix |
|---|---|---|
| "Another 'train_<model>' job is already running" | That model is already being trained (maybe in the background, maybe by a job on the other GPU) | `./status.sh` shows it ("training model_b (process N ...)"). Wait, or stop it with `kill N`. Other models can be trained at the same time |
| "GPU N was requested ... this PC has GPU number(s) [...]" | `--gpu` or `hardware.gpu` names a card that does not exist | Use a number from `nvidia-smi` (0 or 1 on the Lab PC), or `auto` |
| Training is on the GPU that drives the desktop | `auto` picks the card with the least memory in use at the start | Choose with `--gpu 1` (or `hardware.gpu: 1`). Resuming on the other card is fine |
| "The training code changed after this model was trained" | A file in `src/bdsl` that defines training was edited after training | Restore it (each run keeps `source.zip` with the exact code), or retrain. App/UI/test changes never cause this |
| A run shows `failed` | An error (see the log) | Fix the cause and run `./train.sh`; a new run starts and the failed one is kept |
| `evaluate.sh --freeze`: "Missing completed non-engineering run" | Not all 12 runs finished | Finish training first |
| Validation is slow for the Progressive model early in training | An untrained model generates up to 900 frames per clip | Normal; it speeds up as the model learns to stop |

## App

| Symptom | Cause | Fix |
|---|---|---|
| Browser shows "Server not reachable" | The app is not running | `./run_ui.sh` and keep that terminal open |
| No browser opens; the terminal says "No desktop display was found" | You are logged in over SSH | On your own computer: `ssh -L 8765:127.0.0.1:8765 <user>@<lab-pc>`, keep it open, browse http://127.0.0.1:8765/ (same port number on both sides) |
| "Raw dataset folder ... does not exist" or "workspace not writable" after a reboot | A drive under `/media/...` is mounted only after someone logs in to the desktop | Open the drive once in the Files app, then run the command again (finished work is kept). For unattended use ask the administrator for a permanent mount |
| `Address already in use` | Port 8765 is taken (maybe another app instance) | `./run_ui.sh --port 8800`, or change `app.port` |
| The avatar area stays empty; browser console says it cannot load `three` | No internet for the jsDelivr libraries | Connect once, or `bash scripts/vendor_web_libs.sh` for offline copies |
| "Model A is not available ... training code changed" | See above | Restore code or retrain |
| New models not shown after training | The app loads checkpoints at start | Stop (`Ctrl+C`) and start `./run_ui.sh` again |
| Bangla shows as boxes | Missing font | `sudo apt install fonts-noto-core` or `sudo apt install fonts-beng` |
| No reference video although the sentence is in the dataset | The sentence is in the test split (hidden until the final evaluation), or the video file is missing | Expected before `./evaluate.sh --final`; otherwise check `dataset.video_dir` |
| WebGL error / very slow rendering | Browser has hardware acceleration off | Firefox: `about:support` → check "WebGL 2"; enable hardware acceleration in settings |
