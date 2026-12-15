# Lab PC: Bangla text to BdSL avatar

This folder is the complete project for the **Ubuntu Lab PC with two NVIDIA RTX 3090 cards**: it
prepares the dataset with **MediaPipe**, trains the models, evaluates them, and runs a **local web
app** where you type Bangla text and see signing on a 3D avatar from all three motion models.

The raw videos are not inside this folder; the run finds them on the Lab PC.

## Start here

```bash
cd ~/lab_pc
bash run_all.sh        # setup + videos + checks, then preparation, training and the report in the background
./run_ui.sh            # the app at http://127.0.0.1:8765/ (any time; after training it shows the trained models)
```

`bash run_all.sh --status` shows the progress, `bash run_all.sh --stop` stops safely, and
`bash run_all.sh` continues after any stop, crash or reboot.

The full guide: [docs/LAB_PC_EXECUTION_GUIDE.md](docs/LAB_PC_EXECUTION_GUIDE.md).

## Single steps (optional, for experts)

| Step | Command | What it does |
|---|---|---|
| 1 | `bash setup.sh` | Installs only what is missing, creates `.venv`, checks the environment |
| 2 | `./prepare_dataset.sh` | MediaPipe features for all videos, split, QC, freeze, report |
| 3 | `./train.sh --check`, then `./train.sh` | GPU check, then the 12 training runs (resumable); `--gpu N` picks a card |
| 4 | `./evaluate.sh` | Validation report |
| 5 | `./run_ui.sh` | The app |

`./status.sh` shows where everything stands; `./verify.sh` runs the automated tests.

## Where to read next

- [docs/LAB_PC_EXECUTION_GUIDE.md](docs/LAB_PC_EXECUTION_GUIDE.md): **start here** (15 parts, from copying to final checklist)
- [docs/UBUNTU_GUIDE.md](docs/UBUNTU_GUIDE.md): every single command in detail
- [docs/CONFIGURATION.md](docs/CONFIGURATION.md): the settings you may change
- [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md): problems and fixes
- [docs/VERIFICATION.md](docs/VERIFICATION.md): what was tested before delivery, and what the Lab PC run checks
- [docs/LIMITATIONS.md](docs/LIMITATIONS.md): what the system cannot do or prove
- [docs/PREPROCESSING_AND_MEDIAPIPE.md](docs/PREPROCESSING_AND_MEDIAPIPE.md), [docs/TRAINING_AND_EVALUATION.md](docs/TRAINING_AND_EVALUATION.md), [docs/APP_GUIDE.md](docs/APP_GUIDE.md)
- [CLAUDE.md](CLAUDE.md) and [agent/](agent/): notes for Claude Code sessions on the Lab PC

## Folder map

```
run_all.sh                the one command (setup, videos, checks, preparation, training, report)
setup.sh prepare_dataset.sh train.sh evaluate.sh run_ui.sh verify.sh status.sh   single steps
config/lab_pc.yaml        machine settings: video folder, GPU, workers, app port
config/study.yaml         research settings (models, losses, seeds) - change only with the owner's OK
config/extraction.yaml    MediaPipe settings (version, model hash, thresholds) - research setting
src/bdsl/                 research pipeline (changes from the main project in docs/CHANGES_FROM_MAIN.md)
src/labpc/                Lab PC tools: checks, GPU choice, one-command run, inference engine, web server
web/                      the app page (web/app) and the avatar player (web/avatar)
assets/                   MediaPipe Holistic model and the VRM avatar
data/metadata/            the dataset spreadsheets (FinalSheet2 and the paired Bangla sentences)
data/research_reference/  the frozen research split, QC and feature list (for comparison)
data/raw_videos/          optional place for the videos (normally the run finds them elsewhere)
scripts/                  installers and helpers used by the commands
tests/                    automated tests (./verify.sh)
docs/ agent/              guides and continuity notes
workspace/                created automatically: features, checkpoints, reports, logs
```
