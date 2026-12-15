# Session handoff

## State at delivery (2026-12-15)

Nothing has run on the Lab PC yet. The owner copies `lab_pc` to `~/lab_pc` and runs `bash run_all.sh`.
The owner cannot send Lab PC output back to a chat session, so the run checks itself and stops with
plain messages; the guide is `docs/LAB_PC_EXECUTION_GUIDE.md`.

## If a Claude Code session runs on the Lab PC: do this

1. `bash run_all.sh --status` and read `workspace/reports/RUN_ALL_SUMMARY.md` (if it exists).
2. If the run stopped: read the step log named in the status (`workspace/logs/run_all_*.log`), fix
   the cause (app-side code may change; training code may not after training started), then
   `bash run_all.sh` again.
3. Record results in VERIFICATION_STATUS.md, PROGRESS_LOG.md and HARDWARE_AND_ENVIRONMENT.md
   (measured GPU memory, step times, the video folder path).

## Facts still unknown

Raw video folder path (the run finds it), the big drive's file system, sudo rights, proxy, overnight use, other GPU users.

## Open owner decisions

- Study freeze and the one-time final test (only after the validation report).
- What to do if preparation reports leakage warnings or videos with no detectable person.
- Mirroring/handedness validation (KI-05).
