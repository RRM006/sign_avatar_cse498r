# Verification: what was tested before delivery, and what the Lab PC run proves

## Tested before delivery (on a computer without an NVIDIA GPU)

| What | Result |
|---|---|
| Automated test suite (`./verify.sh`): settings, video discovery, split policy, MediaPipe on a real clip, QC, training identity/resume/batching, GPU choice, per-model locks, registry safety, storage check, the one-command run, app engine, web server, portability of the scripts | 142 passed, 0 failed |
| Preparation of 40 real dataset videos (pairs → manifest → frozen split → MediaPipe → QC → freeze → normalization → report) | PASS, 0 failures; video bytes, frame counts and coverage identical to the frozen research features |
| Training mechanics of all 4 models (train, checkpoint, resume to the exact step, load the best checkpoint) | PASS |
| Short test models (3 epochs) and the app with them | worked; never results |
| The app in a browser: demo, three model panels, reference avatar and video, details, input messages, the new layout | PASS |
| The one-command run: step order, skipping finished steps, stopping with a clear message at a failed step | PASS (with test steps, and once with a real GPU check that correctly stopped without a GPU) |
| Bash syntax of every script, Linux line endings | PASS |

## Only the Lab PC can prove (done by `bash run_all.sh`)

| What | Where you see the result |
|---|---|
| Setup on Ubuntu 24.04 (uv, libraries, PyTorch for driver 580) | step A messages |
| PyTorch sees the RTX 3090 cards | step C: `[PASS] PyTorch + CUDA ... RTX 3090` |
| All tests pass on Ubuntu | step C: `... passed` |
| Full preparation of 3,456 videos | `workspace/reports/PREPROCESSING_REPORT.md` |
| GPU check (speed and memory) | `workspace/reports/ENGINEERING_CHECK.json` |
| 12 training runs on the two GPUs | `bash run_all.sh --status` |
| Validation report | `workspace/reports/VALIDATION_SUMMARY.md` |
| App with the trained models | `./run_ui.sh`: status **Models ready**, three moving avatars |

Not done automatically (your decision): the study freeze and the one-time final test.
