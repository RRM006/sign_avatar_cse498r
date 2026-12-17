# Session handoff

## State at delivery (2026-12-16)

Nothing has run on the Lab PC yet. The owner copies `lab_pc` to `~/lab_pc`, copies the 5,010 videos
into `~/lab_pc/data/raw_videos/`, and follows `docs/MANUAL_SETUP_GUIDE.md` (step by step) or runs
`bash run_all.sh` (one command). The owner cannot send Lab PC output back to a chat session, so the
run checks itself and stops with plain messages.

Changes of 2026-12-16 (owner request: complete local workflow, G27-G29): video names fixed (Index
0-332 and 784-5460, read from the spreadsheets); spreadsheet SHA-256 check; second final-test record
in the home folder; "Study results" view in the app; `./export_results.sh`; the manual guide; the
official-results document; a note on the `Keggel 400` reference folder. Decisions LPD-14 to LPD-19.

## If a Claude Code session runs on the Lab PC: do this

1. `./status.sh` (or `bash run_all.sh --status`) and read `workspace/reports/RUN_ALL_SUMMARY.md` (if it exists).
2. If something stopped: read the step log (`workspace/logs/`), fix the cause (app-side code may
   change; training code may not after training started), then run the same command again.
3. Record results in VERIFICATION_STATUS.md, PROGRESS_LOG.md, LAB_PC_EXECUTION.md and
   HARDWARE_AND_ENVIRONMENT.md (measured GPU memory, step times).

## Facts still unknown

The big drive's file system, sudo rights, proxy, overnight use, other GPU users.

## Open owner decisions

- Study freeze and the one-time final test (only after the validation report). The Lab PC is the
  official platform (G27); the protocol is unchanged.
- What to do if preparation reports leakage warnings or videos with no detectable person.
- Mirroring/handedness validation (KI-05).
