# Lab PC execution tracker

Trust `bash run_all.sh --status` over this file. Statuses: NOT STARTED · IN PROGRESS · DONE · BLOCKED.

| Stage | What | Status | Evidence / notes |
|---|---|---|---|
| Copy | `lab_pc` → `~/lab_pc`, `COPY OK` | NOT STARTED | |
| A | Setup (uv, libraries, Python packages, PyTorch for driver 580) | NOT STARTED | |
| B | Dataset videos found and saved in `config/lab_pc.yaml` | NOT STARTED | |
| C | Environment check (two RTX 3090) and automated tests | NOT STARTED | |
| D1 | MediaPipe preparation of 3,456 unique videos | NOT STARTED | |
| D2 | GPU check | NOT STARTED | |
| D3 | 12 training runs on two GPUs | NOT STARTED | |
| D4 | Validation report | NOT STARTED | |
| App | `./run_ui.sh` with trained models | NOT STARTED | |
| Owner | Study freeze and one-time final test | NOT STARTED | owner decision |

## Facts about the Lab PC

- Ubuntu 24.04.5 LTS, kernel 6.17; Intel Core i9-14900K, 32 threads; 62 GiB RAM.
- Two RTX 3090 (24 GB); driver 580.196.07, "CUDA Version: 13.0"; GPU 0 also drives the desktop.
- `/` has 115 GB free; a 2.7 TB drive is mounted at `/media/dhrubo/df`.
- Python 3.12.3; `git` present; `uv` and `nvcc` not present (setup installs uv; nvcc is not needed).
- Unknown: video folder path, the big drive's file system, sudo rights, proxy, overnight use.
