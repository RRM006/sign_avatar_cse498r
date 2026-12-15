# Hardware and environment

## Lab PC (owner-stated, 2026-12-14; owner's command output 2026-12-15)

The owner ran `lsb_release -a; uname -r; lscpu | head -20; nvidia-smi; free -h; df -h; python3 --version;
which uv git; nvcc --vers` on the Lab PC and reported the values below in chat on 2026-12-15
(owner-reported; `scripts/check_system.sh` has not run there yet).

| Item | Value |
|---|---|
| Ubuntu version | 24.04.5 LTS, kernel 6.17.0-40-generic |
| GPUs | **two** NVIDIA GeForce RTX 3090, 24 GB each. GPU 0: desktop/remote-desktop processes, about 1.1 GiB in use; GPU 1: about 18 MiB in use |
| NVIDIA driver / CUDA shown by nvidia-smi | 580.196.07 / "CUDA Version: 13.0" |
| CPU / threads | Intel Core i9-14900K, 24 cores / 32 threads |
| RAM / swap | 62 GiB / 8 GiB (3.3 GiB of swap in use at that moment) |
| Free disk | `/`: 937 GB, 115 GB free (88% used). `/dev/sda2` mounted at `/media/dhrubo/df`: 2.7 TB, about 2.5 TB free (file system type not yet known) |
| Python | system 3.12.3 |
| Tools | `git` at /usr/bin/git; `uv` not found; `nvcc` not found (not needed) |
| Raw video folder | NOT YET KNOWN |
| sudo rights, proxy, overnight use, other GPU users | NOT YET KNOWN (G28) |
| PyTorch build installed | (fill in from workspace/reports/installed_packages.txt) |

## Requirements (ESTIMATE unless marked)

| Item | Need |
|---|---|
| OS | Ubuntu 22.04 or 24.04 LTS, x86_64 |
| GPU | NVIDIA with CUDA; RTX 3090 target. VRAM need: small models (1.4-2.9 M parameters, measured); peak memory measured by `./train.sh --check` |
| Driver | 580+ for the default PyTorch 2.14.1 (CUDA 13); 525-579 works with CUDA 12 builds |
| CPU | MediaPipe extraction runs on the CPU; 6-10 parallel processes on a Core i9 |
| RAM | 16 GB minimum, 32 GB comfortable (about 1.5 GB per MediaPipe process; about 2 GB feature cache in training) |
| Disk | lab_pc about 40 MB + .venv about 6 GB (PyTorch with CUDA) + workspace about 5-10 GB |
| Browser | Firefox or Chrome with WebGL 2 |
| Internet | for setup downloads; for the app once (jsDelivr) unless `scripts/vendor_web_libs.sh` was run |

## Software (pinned)

Python 3.12 (uv-managed venv `lab_pc/.venv`), numpy 2.4.6, PyYAML 6.0.3, mediapipe 0.10.35,
opencv-contrib-python 5.0.0.93, matplotlib 3.11.2, openpyxl 3.1.5, sacrebleu 2.6.0, pytest 9.1.1
(full list `requirements/lab-linux.txt`). PyTorch 2.14.1 by default, build chosen per driver by
`scripts/install_python_env.sh` (PyPI/cu130 for driver 580+, cu128/cu126 for 525-579). No system
CUDA toolkit is needed or installed. Ubuntu libraries installed only if missing: curl,
ca-certificates, libgl1, libglib2.0-0(t64), libegl1, libgles2.

## Build machine (where this folder was made and tested)

Windows 11, Ryzen 5 3500X (6 cores), ~24 GB RAM, AMD RX 570 (no CUDA), Python 3.12.13 with
torch 2.14.1+cpu. No WSL or Docker, so Ubuntu-specific steps could not be run there.
