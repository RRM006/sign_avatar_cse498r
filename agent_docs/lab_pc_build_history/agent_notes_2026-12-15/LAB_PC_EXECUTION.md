# Lab PC execution tracker (guided sessions with the owner)

Update this file at the end of every session. Trust `./status.sh` over this file when they disagree.
Statuses: NOT STARTED · IN PROGRESS · DONE (with evidence) · BLOCKED (with reason).

| Phase | What | Status | Evidence / notes |
|---|---|---|---|
| 0 | Prepare before going to the Lab PC (USB copy, questions for the lab) | IN PROGRESS | 2026-12-15: folder updated for the real Lab PC (two GPUs, storage checks, guide); COPY_CHECK.sha256 regenerated. Copy THIS version (an older copy must be replaced) |
| 1 | Copy lab_pc from USB to `~/lab_pc`, verify with `COPY_CHECK.sha256` | NOT STARTED | |
| 2 | Check Ubuntu and hardware (`bash scripts/check_system.sh`) | IN PROGRESS | 2026-12-15: owner's own commands: Ubuntu 24.04.5, i9-14900K, 62 GiB RAM, `/` 115 GB free, 2.7 TB drive at /media/dhrubo/df. `check_system.sh` not run yet |
| 3 | Check NVIDIA GPU and driver (`nvidia-smi`) | IN PROGRESS | 2026-12-15: two RTX 3090, driver 580.196.07, CUDA 13.0 → PyTorch CUDA 13 build; no `nvcc` (not needed). GPU test in PyTorch pending (Phase 5) |
| 4 | Python 3.12 virtual environment (`bash setup.sh`, stage 3) | NOT STARTED | |
| 5 | PyTorch + MediaPipe installed and working (`./verify.sh --env`, `./verify.sh`) | NOT STARTED | |
| 6 | Dataset location set (`config/lab_pc.yaml` → `dataset.video_dir`) | NOT STARTED | |
| 7 | Small subset preparation (`./prepare_dataset.sh --subset 40`) | NOT STARTED | |
| 8 | Full MediaPipe preparation (`./prepare_dataset.sh --background`) | NOT STARTED | |
| 9 | Training engineering check (`./train.sh --check`) | NOT STARTED | |
| 10 | Real GPU training (pilot: Model B seed 42 first, then all 12 runs) | NOT STARTED | Needs the owner's explicit go |
| 11 | Monitoring and handling interruptions (`./status.sh`, logs, resume) | NOT STARTED | |
| 12 | Evaluation (`./evaluate.sh`; freeze/final only with the owner's go) | NOT STARTED | |
| 13 | Local avatar app with trained models (`./run_ui.sh`) | NOT STARTED | |
| 14 | Demonstration to the supervisor | NOT STARTED | |
| 15 | Final verification (`./verify.sh --e2e`, browser checklist) and backup | NOT STARTED | |

## Facts collected at the Lab PC (fill in)

- Ubuntu version: 24.04.5 LTS (kernel 6.17) · Username has sudo: UNKNOWN · Internet / proxy: UNKNOWN
- GPU / driver / "CUDA Version" from nvidia-smi: 2× RTX 3090 24 GB / 580.196.07 / 13.0 (GPU 0 has desktop processes, ~1.1 GiB)
- CPU / threads / RAM: i9-14900K / 32 / 62 GiB · Free space in home folder: `/` 115 GB free · Home folder quota: UNKNOWN
- Big drive: /dev/sda2 at /media/dhrubo/df, 2.7 TB, ~2.5 TB free, file system type UNKNOWN
- Raw video folder path: UNKNOWN · Number of .mp4 files: UNKNOWN
- May the PC run unattended overnight? UNKNOWN · Other GPU users? UNKNOWN (GPU 0 shows desktop/remote-desktop processes)
- Python 3.12.3 system; git present; uv absent (setup installs it); nvcc absent (not needed)

## Session log (newest first)

### 2026-12-15 — Session 2 (on the build PC; owner sent Lab PC facts)
- Owner's Lab PC output recorded above. Audited lab_pc against it: no CUDA extensions (nvcc not
  needed); driver 580 suits the CUDA 13 PyTorch build; Python 3.12 matches; two GPUs were not handled.
- Changes (see PROGRESS_LOG.md): one-GPU-per-process choice (`hardware.gpu`, `--gpu`), optional two
  training jobs (per-model locks, registry lock), storage check, GPU list in the reports, PortAudio
  library, no text-mode browser over SSH, new docs/LAB_PC_EXECUTION_GUIDE.md.
- Verified on the build PC (CPU): 132 tests passed; 40-video subset preparation PASS (1.8 min, 4
  processes); 3-epoch test models; app checked in the browser (demo, model panels, references, errors).
- Next exact action: owner copies the NEW lab_pc to USB (Phase 0), then Phase 1 at the Lab PC
  (COPY OK), then Phase 2 (`bash scripts/check_system.sh` + the big-drive and video-folder commands in
  the guide, Part 4).

### 2026-12-14 — Session 1 (on the build PC, before the Lab PC)
- Explained the full roadmap, time estimates, risks, preparation checklist; taught Phases 0 and 1.
- Checked official sources: torch 2.14.1 Linux cp312 wheels exist for cu130 and cu126 (not cu128);
  CUDA 13.x needs driver 580+, CUDA 12.x works on 525+.
- Added `COPY_CHECK.sha256` so the USB copy can be verified on Ubuntu.
- Next exact action: owner copies `D:\sign_avatar_cse498r\lab_pc` to a USB drive (Phase 0), then
  Phase 1 at the Lab PC.

## Decisions made in these sessions

- (none yet)
