# Session handoff

## Last session: 2026-12-15 (Windows build PC, with the owner's Lab PC facts)

The owner reported the Lab PC: Ubuntu 24.04.5, **two** RTX 3090, driver 580.196.07, i9-14900K,
62 GiB RAM, `/` 115 GB free, a 2.7 TB drive at /media/dhrubo/df, no uv, no nvcc. The folder was
adapted (GPU choice, optional two jobs, storage check; PROGRESS_LOG.md 2026-12-15) and re-verified
on the build PC (132 tests, 40-video subset, browser). Still nothing has run on the Lab PC.
The owner must copy this NEW version (the 2026-12-14 copy lacks the two-GPU handling).
Main guide for the owner: docs/LAB_PC_EXECUTION_GUIDE.md.

Previous session: 2026-12-14, folder built and verified on the build PC.

## State to expect on the Lab PC

- No `.venv`, no `workspace/` (both are created by the commands).
- `config/lab_pc.yaml`: `dataset.video_dir` still `data/raw_videos` until the owner sets the real path.

## Next session: do this

1. `./status.sh` (if `.venv` is missing, run `bash setup.sh` first) and read the "Next step" line.
2. Follow agent/PROJECT_STATUS.md "Next steps". Record every result in VERIFICATION_STATUS.md and PROGRESS_LOG.md.
3. If `setup.sh` fails on Ubuntu, fix the script (it was never run on Ubuntu; KI-01), re-run, log the fix.
4. After `./train.sh --check` on the GPU, write the measured peak memory and step times into
   HARDWARE_AND_ENVIRONMENT.md and the time estimates in docs/UBUNTU_GUIDE.md.

## Facts still needed from the Lab PC

Raw video folder path; big drive file system type (`findmnt -T /media/dhrubo/df`); sudo rights;
proxy; overnight use; other GPU users (G28 in the main project).

## Open owner decisions

- Study freeze and the one-time final test (only after the validation report).
- What to do if preparation reports leakage warnings or videos with no detectable person.
- Mirroring/handedness validation (KI-05).
