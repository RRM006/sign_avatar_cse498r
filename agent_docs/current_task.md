# current_task.md — What We Are Doing RIGHT NOW

## Authoritative handoff - 2026-12-17 - Lab PC folder `bdsl_avatar_lab`: raw videos + FinalSheet2 only (ADR-0054, ADR-0055)

**Read this block first.** All blocks below are historical (kept unchanged on the owner's 2026-11-11 request).
Older blocks call the folder `lab_pc`; since ADR-0055 it is `bdsl_avatar_lab/` (Lab PC path `~/bdsl_avatar_lab`).

| Item | State |
|---|---|
| Owner decisions | ADR-0054: FinalSheet2 `Names` = the real meaning; dataset = raw videos + FinalSheet2 only; the Lab PC makes the Model A input sentences, a fresh split and the features. ADR-0055: folder names, Kaggle 400 kept as `kaggle400_run1_reference/`, old files kept in `old_unused_files/` for now, short README. ADR-0053 still holds (Lab PC = official platform; test once) |
| `bdsl_avatar_lab/` | 113 files, 29.5 MB without the two archive folders: `kaggle400_run1_reference/` (1,286 files, 532 MB, optional reference) and `old_unused_files/` (old notes, long docs, November data; safe to delete); both git-ignored. `docs/` = 5 guides (MANUAL_SETUP_GUIDE, TROUBLESHOOTING, APP_GUIDE, HOW_IT_WORKS, OFFICIAL_RESULTS_AND_FINAL_TEST); developer records `src/bdsl/CHANGES_FROM_MAIN.md` + `COPIED_FROM_MAIN.json`. `COPY_CHECK.sha256`: 112 files, COPY OK here. Uncommitted (Git sees the old `lab_pc/` files as deleted) |
| New | `src/labpc/sentences.py` + `sentence_rewrites.json`, `src/labpc/inputs.py` (preparation step "inputs"), `config/prior_exposure.yaml` (485 videos never in test), `split_policy: recompute`, checks "Dataset spreadsheet" and "Model A input sentences", guides updated (Appendices E, F) |
| Verified | Windows desktop, CPU only: 168 tests; real data: 3,378 different sentences (port exact vs November), split 3,940 / 612 / 458 with 0 leaks and 0 earlier-used videos in test; 40-video chain; app e2e check. **Nothing ran on the Lab PC yet** |
| Records | Lab PC AI notes now only in `agent_docs/lab_pc_build_history/agent_notes_2026-12-16/` |
| Checked last | README commands in Git Bash on a fresh copy (COPY OK, all 15 scripts parse, every launcher stops with the `.venv` message before setup). No WSL here, so `setup.sh` and later steps are untested on Ubuntu |
| Open | G30: keep or remove the rule that the 485 earlier-used videos never go into the test set (unanswered; kept). G31: commit/push (owner: "Not now"). `old_unused_files/` kept until the owner deletes it |

### The single next step

Owner: copy `D:\sign_avatar_cse498r\bdsl_avatar_lab` (deleting `old_unused_files/` first is fine;
`kaggle400_run1_reference/` is optional) and the 5,010 `.mp4` files of
`dataset/initial_dataset/SIGN_LANGUAGE_DATA` to a USB drive of at least 128 GB. At the Lab PC follow
`~/bdsl_avatar_lab/README.md`: copy commands, `COPY OK`, `bash setup.sh`, `./verify.sh`, the 40-video
test, then the full run.

### AI, next session

Read this block, then `bdsl_avatar_lab/README.md`. The Lab PC must stay "raw videos + FinalSheet2
in, everything else made there": never ship derived data files in the folder again, and keep
`docs/` at its 5 guides. Any edit in `bdsl_avatar_lab/`: run its tests (Git Bash on PATH,
`BDSL_VIDEO_DIR` = the video folder), rebuild `COPY_CHECK.sha256` (both archive folders excluded),
tell the owner to copy again in place. If the sentence rules change, update
`sentences.EXPECTED_FINGERPRINT` and its test. If the owner reports a Lab PC problem in words, fix it
here so it checks itself. Ask G30 again only if the owner raises it. Freeze and final test only on
the owner's decision. Commit/push only when the owner asks.

## Historical session close - 2026-12-16 - Complete local Lab PC workflow ready (ADR-0053)

All blocks below are historical (kept unchanged on the owner's 2026-11-11 request).

| Item | State |
|---|---|
| Owner decisions | ADR-0053: Lab PC = official platform for training, evaluation, the one final test and results (G27; protocol unchanged; Kaggle full-study path paused, never runs a final test); videos into `lab_pc/data/raw_videos` (G28); manual guide saved (G29) |
| `lab_pc/` | 140 files, 25 folders, 39.7 MB (+ the optional `Keggel 400/` reference, 1,285 files, 558 MB); `COPY_CHECK.sha256` regenerated (139 listed, COPY OK here). Uncommitted changes since `2e22965` |
| New | video names from the spreadsheets (bug fix), spreadsheet SHA-256 check, home-folder final-test record, app Study results, `./export_results.sh`, `docs/MANUAL_SETUP_GUIDE.md`, `docs/OFFICIAL_RESULTS_AND_FINAL_TEST.md`, `docs/KAGGLE_400_REFERENCE.md` |
| Verified | Windows desktop, CPU only: 156 tests; real 5,010-video folder "5010 of 5010"; 40-video chain incl. export; app in the browser. **Nothing ran on the Lab PC yet** |
| Paused | Kaggle repair/V2 (NOT_RUN). Final test never used |

### The single next step

Owner: copy the whole `lab_pc` folder and the 5,010 `.mp4` files of `SIGN_LANGUAGE_DATA` to a USB
drive (at least 128 GB). At the Lab PC follow `lab_pc/docs/MANUAL_SETUP_GUIDE.md` from step 2:
`~/lab_pc`, `COPY OK`, videos into `~/lab_pc/data/raw_videos` (5010), `bash setup.sh`, GPU check,
40-video smoke test, then the full run (manual steps or `bash run_all.sh`).

### AI, next session

Do not ask the owner for Lab PC output. If the owner reports a problem in words, fix it inside
lab_pc so it checks itself, regenerate `COPY_CHECK.sha256`, and tell the owner to copy again (in
place: `cp -r .../lab_pc/. ~/lab_pc/`, so videos and workspace stay). Freeze and final test only on
the owner's explicit decision. Commit/push only when the owner asks (`Keggel 400/` is git-ignored).

## Historical session close - 2026-12-15 - Lab PC one-command package ready

All blocks below are historical (kept unchanged on the owner's 2026-11-11 request).

| Item | State |
|---|---|
| Lab PC | Ubuntu 24.04.5, i9-14900K, 62 GiB, two RTX 3090, driver 580.196.07 (owner-reported) |
| `lab_pc/` | Source, tests and docs committed/pushed as `2e229659ac43eab68f5871d953cbf0f5bcb96136`; local copy still has 131 files, 25 folders, about 40 MB and `COPY_CHECK.sha256` (COPY OK here). The checksum manifest stays uncommitted because it lists local-only asset and metadata hashes |
| How it runs | `bash run_all.sh` does setup, video search, checks, then preparation, GPU check, training (both GPUs) and the validation report in the background; resumable; never freeze/final. Manual route explained in chat (Session 48) and in `lab_pc/docs/UBUNTU_GUIDE.md` |
| Verified | Windows desktop, CPU only: 142 tests, 40-video subset, real run-all check, new UI in the browser. **Nothing ran on the Lab PC yet** |
| Owner rules | ADR-0052: owner only copies the code and cannot send Lab PC output back; professional UI; no Windows mentions in lab_pc; MediaPipe 0.10.35; plain English (ADR-0050) |
| Paused | Kaggle repair/V2 (NOT_RUN). Final test never used; G27 open |

### The single next step

Owner, at the Lab PC: copy the new `lab_pc` to `~/lab_pc`, check `sha256sum --quiet -c COPY_CHECK.sha256`
→ `COPY OK`, run `bash run_all.sh`; check with `bash run_all.sh --status`; when it says finished,
`./run_ui.sh`. Guide: `lab_pc/docs/LAB_PC_EXECUTION_GUIDE.md`.

### AI, next session

Do not ask the owner for Lab PC output. If the owner reports a problem in words, fix it inside
lab_pc so it checks itself, regenerate `COPY_CHECK.sha256`, and tell the owner to copy again.
Ask about G29 (save the manual steps as `lab_pc/docs/MANUAL_STEPS.md`?) if relevant. Freeze and
final test only on the owner's explicit decision.

## Historical handoff - 2026-12-15 (later) - one command delivered

**Read this block first.** Owner decisions ADR-0052: the owner only copies the code and cannot send
Lab PC output back; one command + short guide; professional UI; no Windows mentions inside lab_pc;
MediaPipe 0.10.35 kept.

Single next step (owner, at the Lab PC): copy the new `lab_pc` (131 files, 25 folders, about 40 MB) to
`~/lab_pc`, check `COPY OK`, run `bash run_all.sh`, later `./run_ui.sh`. Guide:
`lab_pc/docs/LAB_PC_EXECUTION_GUIDE.md`. Do not ask the owner for Lab PC output; any future fix
must be self-checking inside lab_pc. Nothing has run on the Lab PC; nothing committed.

## Earlier handoff - 2026-12-15 - Lab PC audit done; owner copies the new folder

The table below is still accurate except: the folder now has 131 files and the one command.

| Item | State on 2026-12-15 |
|---|---|
| Lab PC (owner-reported) | Ubuntu 24.04.5, kernel 6.17, i9-14900K (32 threads), 62 GiB RAM, **two RTX 3090**, driver 580.196.07 (CUDA 13.0), Python 3.12.3, `/` 115 GB free, 2.7 TB drive at `/media/dhrubo/df`, no `uv`, no `nvcc` |
| `lab_pc/` | Updated for that PC (ADR-0051): GPU choice, optional two jobs, storage checks, guide. 132 files, 26 folders, about 40 MB; COPY_CHECK.sha256 regenerated. Untracked; nothing committed |
| Verified | Windows desktop, CPU only: 132 tests, 40-video subset, app in the browser. **Nothing ran on the Lab PC or a GPU yet** |
| Kaggle repair / V2 | Paused, NOT_RUN |
| Final test | Not used. Freeze and final test need the owner's go; G27 still open |

### The single next step

Owner, on this Windows PC: copy the **new** `D:\sign_avatar_cse498r\lab_pc` to a USB drive (an older
copy from 2026-12-14 lacks the two-GPU handling). At the Lab PC follow
`lab_pc/docs/LAB_PC_EXECUTION_GUIDE.md` Part 4: copy to `~/lab_pc`, `COPY OK` and 132 files, then
`bash scripts/check_system.sh`, `findmnt -T /media/dhrubo/df`, find the video folder (`5009.mp4`),
and send all outputs. Then Part 5 (`bash setup.sh`).

AI next session: check those outputs, record the facts (video path, drive file system) in
`lab_pc/agent/HARDWARE_AND_ENVIRONMENT.md` and `LAB_PC_EXECUTION.md`, then guide setup and the GPU
check one stage at a time. Do not start full preparation or training without showing the owner the
command, time, disk use, logs, stop and resume steps first.

## Previous handoff - 2026-12-14 - Lab PC track, Phase 0

**Read this block first.** Every block below it is a historical handoff. The older blocks were
kept, not deleted, because the owner asked on 2026-11-11 that old entries stay unchanged.

### Where we are

| Item | State on 2026-12-14 |
|---|---|
| Active track | Lab PC (ADR-0049): Ubuntu PC with an RTX 3090 and a Core i9; the raw videos are already there |
| `lab_pc/` folder | Built and verified on the Windows desktop, CPU only. 129 files, 26 folders, about 41 MB. Untracked in Git; nothing committed |
| Lab PC phases (tracker: `lab_pc/agent/LAB_PC_EXECUTION.md`) | Phase 0 (USB copy) IN PROGRESS; Phases 1-15 NOT STARTED |
| Ubuntu setup, GPU, full preparation, training, evaluation, app with trained models | NOT RUN. Nothing has run on Ubuntu or a GPU yet |
| Kaggle repair / V2 | Paused and still NOT_RUN (see the 2026-11-30 block below). Not cancelled |
| Final test | Not used for the full study. Freeze and final test need the owner's go. Which platform owns the one attempt is open (G27) |

### What to read first next session

1. `lab_pc/CLAUDE.md`
2. `lab_pc/agent/LAB_PC_EXECUTION.md` (phase table and session log)
3. `lab_pc/agent/SESSION_HANDOFF.md` and `lab_pc/agent/KNOWN_ISSUES.md` (KI-02: PyTorch and driver)
4. The outputs the owner sends from the Lab PC

### The single next step

Owner, Phase 0 (on this Windows PC): copy the whole folder `D:\sign_avatar_cse498r\lab_pc` to a
USB drive. Expect 129 files and 26 folders. There must be no `workspace` or `.venv` folder in it.

Owner, Phase 1 (at the Lab PC): copy it to `~/lab_pc` (`lab_pc/docs/UBUNTU_GUIDE.md`, step 1),
then run these commands and send the full output:

    cd ~/lab_pc
    pwd
    ls
    du -sh .
    sha256sum --quiet -c COPY_CHECK.sha256 && echo "COPY OK"
    df -h ~

Also send the lab admin's answers: sudo rights, internet proxy, may the PC run overnight, other GPU
users, the raw video folder path, home folder quota (open question G28).

AI, next session: check the outputs against the expected values. Mark Phase 1 DONE, or explain
the failure and how to fix it. Then teach Phase 2 (`bash scripts/check_system.sh`) and Phase 3
(`nvidia-smi`, and which PyTorch build the driver allows). Wait for the owner's output after each
phase.

### Rules for the next session

- Plain, easy English only (ADR-0050). Teach step by step. Do not assume a step was done until the
  owner confirms it with output.
- If any file inside `lab_pc/` changes, regenerate `lab_pc/COPY_CHECK.sha256` and tell the owner to
  copy the folder again. COPY OK was rechecked at session close on 2026-12-14.
- No NVIDIA driver change, no full training, no freeze and no final test without the owner's go.
- Do not change the split, the 208-value representation, the study settings or the model code
  without explaining the research effect and getting the owner's approval.

## Historical handoffs below (superseded by the 2026-12-14 block above)

## Authoritative all-visible-files follow-up - 2026-11-30 (Asia/Dhaka)

Owner broadened the earlier scoped request to all visible pending local files. The remaining 169
non-ignored files were committed as `9918b78ff2cbf03a6b1fa271c236655cfa3fdc6f` and pushed to
`origin/main`; remote ref verification matched local HEAD. Owner confirmed public release of report
contributor names/IDs and the report/font materials.

The decoded 142-entry transport source snapshot had no secret-file names or credential-pattern
matches. No runtime tests were run. Ignored work, dataset, feature, checkpoint, video and model
artifacts remain uncommitted under repository protections. CSE499 was absent from the workspace.

### Single next-session step

Follow the owner's next instruction. Kaggle transport repair/V2 are still NOT_RUN; if selected,
inspect actual inputs/outputs before preflight. No upload, installation, notebook execution, training,
or final-test attempt is implied.

## Authoritative Git publication follow-up - 2026-11-30 (Asia/Dhaka)

Owner requested commit and push of the pending local project changes. Scoped project changes were
committed as `fcd649f46f45d27652228634f35aae1c3aa854e3` and pushed to `origin/main`; a remote-ref
check confirmed the same SHA. This follow-up made no implementation or data changes and ran no
runtime tests.

Per owner selection, the CSE498R report folder/ZIP is excluded. Also excluded: unrelated CSE499
report, private Kaggle recovery input, workspace `AGENTS.md`, and generated report captures. These
remain local and unchanged. 139 project files were committed. Staged credential-pattern and
protected-path checks passed.

### Single next-session step

Read this handoff and follow the owner's next instruction. Kaggle transport repair/V2 are still
NOT_RUN; if selected, inspect actual inputs/outputs before the preflight. No upload, installation,
notebook execution, training, or final-test attempt is implied.

## Authoritative session close - 2026-11-30 (Asia/Dhaka)

**Owner direction:** finish this session after updating project memory. The owner confirms that
`KAGGLE_TRANSPORT_REPAIR_20261129` and `KAGGLE_READY_V2_20261129` have **NOT_RUN on Kaggle**.
Next session may resume this work or follow a different owner-selected task. This is a pause,
not completion of the full study, cancellation of prior implementation authority, or a new model decision.

**Read this block first.** Earlier dated handoffs below are historical snapshots. Their instructions
to launch preparation, monitor old PIDs, upload or run notebooks are not the current session action.

### Current evidence and pending work

| Item | State at session close |
|---|---|
| Original full_v1 preparation | Previously verified PASS: 3,456 features, QC, frozen data, train-only preprocessing and feature package. Do not rerun preparation. |
| Original Kaggle bootstrap | Previously failed the `code/source_snapshot.zip` transport check before training. Exact remote mounted-file cause remains UNKNOWN. |
| Transport repair kit | Prepared; prior local record reports 14 transport checks PASS. Actual repaired Kaggle retry: **NOT_RUN**, confirmed by owner. |
| Kaggle ready V2 kit | Prepared; saved `VERIFICATION.json` reports 17 local runtime regressions PASS and ten notebooks compiled, zero cells executed. Actual V2 Kaggle execution: **NOT_RUN**, confirmed by owner. |
| Full_v1 training, measured GPU checks and model results | **NOT_RUN / pending actual Kaggle execution**. No new learned result is implied by either kit's local checks. |
| Full_v1 final test | **NOT_ATTEMPTED** in the saved V2 record; no attempt consumed in this session. Preserve the once-only protocol and historical k400 lock. |

V2 retains the exact-byte transport repair and adds missing-dependency setup, including SacreBLEU,
plus project explanation and local-demo guidance. It supplements the original frozen feature package.
The prior local checks above were read from existing records; they were not rerun on 2026-11-30.

### Exact restart locations (relative to D:/sign_avatar_cse498r)

| Purpose | Existing path |
|---|---|
| Extracted transport kit at project root | `KAGGLE_TRANSPORT_REPAIR_20261129/` |
| Transport kit archive | `work/export/full_v1/KAGGLE_TRANSPORT_REPAIR_20261129.zip` |
| V2 archive | `work/export/full_v1/KAGGLE_READY_V2_20261129.zip` |
| Extracted V2 guide and verification | `work/export/full_v1/KAGGLE_READY_V2_20261129/README.md` and `VERIFICATION.json` |
| Suggested V2 restart notebook | `work/export/full_v1/KAGGLE_READY_V2_20261129/notebooks/00_preflight.ipynb` |
| Original frozen feature upload ZIP | `work/export/full_v1/BDSL_FULL_V1_KAGGLE_UPLOAD_20261129T083704617.zip` |
| Original verified feature package | `work/export/full_v1/kaggle_package_20261129T083704617/` |

### Single next-session step

Read this handoff and the owner's new message, then follow that message. If the owner chooses to
resume Kaggle, start by reading the V2 README and checking any actual saved Kaggle output/input
attachments. Suggested continuation is V2 notebook `00_preflight.ipynb`, using the existing original
private feature input plus private `SOURCE_SNAPSHOT_BASE64.txt` recovery input. Reuse existing
private inputs when present; their current remote attachment state was not inspected here.
V2 is the suggested combined repair path, not an owner-confirmed new research design.

Capture the real notebook-00 output before claiming environment/GPU/package acceptance or starting
dependent training. Its setup cell can install missing runtime wheels; existing explicit external-action
permissions still apply. Keep package/source/data hashes and final-test guards intact.
If the owner chooses another task, retain this Kaggle work as pending and follow the new scope.
No automatic upload, installation, notebook run, training or Git action follows from session closure.

This session changed documentation/tracking only. No preparation, Python/pytest, notebook execution,
training, final scoring, package modification, upload, installation, download, commit or push occurred.

## Historical handoffs (superseded by the 2026-11-30 session close above)

## Current handoff - 2026-11-29 Kaggle transport error

Owner bootstrap fails check_transport at code/source_snapshot.zip before any training. Local
archive/manifest/receipt agree, full upload ZIP hash unchanged. Remote mounted file listing not
available; ZIP extraction/change is possible, not proven. No integrity guard weakened.

Code-only recovery: work/export/full_v1/KAGGLE_TRANSPORT_REPAIR_20261129.zip and
versions/full_v1/notebooks_transport_recovery/00..09. Upload the kit's 545,460-byte
SOURCE_SNAPSHOT_BASE64.txt to a SECOND private Kaggle dataset and attach both datasets. Import
the patched wrappers. They reconstruct exact pinned source bytes if needed, build a writable copy
of only original declared payloads, then run unchanged snapshot/package checks. Original model
code/data/split identities remain fixed. TRANSPORT_RECOVERY.json records the wrapper patch.
Fourteen local transport tests PASS; ten JSON structures/code compilations PASS. Standard nbformat
library unavailable in bundled runtime, no install. Actual Kaggle rerun still pending owner output.

## Latest handoff - 2026-11-29 21:09 work cleanup

Owner-authorized reversible junk move complete: 1,554 files/90,207,488 bytes, 237 groups, all moved
hashes PASS. Work/junk/20261129T210831882 holds duplicate/superseded staging, report QA images,
old checkpoints and generated fixtures/caches. No deletion. Five unreadable pytest_tmp folders left.
Keep paths for actual Kaggle package/upload ZIP, paired workbook, registry, source foundations,
operator/audit logs and report builders/templates unchanged. All package payload hashes PASS.
Records and optional restore: work/cleanup_records/20261129T210831882; folder guide work/README.md.
Next remains private Kaggle upload/notebook 00. Suggested title BdSL Full V1 Derived Features.

## Authoritative handoff - 2026-11-29 13:24 local preparation PASS

Owner operator/20261129T083704617 completed ResumeAndPackage PASS at 13:24:50. All 3,456 features,
QC, data freeze, train-only preprocessing and package verification passed. No training/test scoring.
Do not restart preparation. Final report: work/full_v1/operator/20261129T083704617/verification.json.

Actual private Kaggle payload: work/export/full_v1/kaggle_package_20261129T083704617.
Ready local upload ZIP: work/export/full_v1/BDSL_FULL_V1_KAGGLE_UPLOAD_20261129T083704617.zip.
ZIP contents/manifest hashes PASS, 231,451,368 bytes. Snapshot source is pinned; dirty=True is
recorded honestly. Do not modify the verified package. Nothing has been uploaded to Kaggle.
NEXT: user uploads ZIP privately, imports 00_preflight.ipynb from the actual package notebooks,
attaches dataset and selects GPU. Then follow notebooks 01-04, validation, freeze and return guide.
Final test requires deliberate single attempt; no new model score/human review is claimed.

## Latest read-only checkpoint - 2026-11-29 12:55 Asia Dhaka

Actual status: 3,110 saved feature files/3,456 expected, 346 remaining, one active PID 11216,
extract_full. No final verification/data freeze yet. Existing operator continues to QC/freeze/
preprocess/package. Do not start another job. After actual package PASS follow the owner runbook
for private Kaggle upload, preflight, Model A and three motion-family training notebooks.

## Authoritative handoff - 2026-11-29 Session 38

Do not restart preparation. PID 11216, operator/20261129T083704617, is the still-active 08:37
ResumeAndPackage job (310 tests PASS in 52.52s). The later 08:41 PID 5072 job failed at 09:10 with
WinError 32 on a generated .extract.npz while both jobs shared the output directory.
Old monitor incorrectly treated only the latest launcher receipt as the whole pipeline state.

Fixed operator discovery, status/monitor selection, duplicate launcher/operator guards and future
exclusive process-owned lock. Seven regression checks PASS, actual blocked launch check PASS,
independent 1,326-feature audit PASS at 09:19. No extraction source changed; saved features kept.
Use tools/watch_full_v1.ps1 again; it selects older active jobs and later their final completion.
Code-only correction note: agent_docs/OPERATOR_MONITOR_CORRECTION_2026-11-29.md.
No active process killed or relaunched. Package/freeze/model training remain incomplete.

## Authoritative handoff - 2026-11-29 Session 37

Owner actually launched ResumeAndPackage at 08:41 local, PID 5072. Read-only status confirms running
extract_full and saved count rising (1,231 at 09:01); resumed pytest 310 PASS in 53.55 seconds.
Do not start another preparation job or modify extraction source identities. Final report/freeze/
feature package not yet present. The older NOT_STARTED handoff below is now historical.

Owner needs to continue independently after subscription changes. English owner runbook written in
agent_docs/FULL_V1_OWNER_RUNBOOK_2026-11-29.md and .docx, with a separately rendered 11-page PDF.
All PDF pages visually inspected; guide PowerShell blocks parse. Native Word render unavailable,
not claimed. New tools/watch_full_v1.ps1 checks status and tries a beep; -Once and parser PASS.
All three requested delivery files saved with verified identities, including updated code ZIP.

NEXT: monitor existing job, require actual ResumeAndPackage PASS, locate P15 package folder, then
follow the self-contained Kaggle/resume/return/avatar instructions. No repeat go for implementation.
Training/model results/final evaluation and human review remain genuinely unperformed.

## Authoritative handoff - 2026-11-29 morning (Session 36)

Owner asks why PowerShell disappeared after overnight run and to finish remaining authorised work.
Actual run work/full_v1/operator/20261129T004353020: 310 tests PASS in 49.60s; pairing, full manifest
and draft split complete. Manifest 5,010 rows/3,456 hashes, split rows 4,051/583/376, 3,339 blocks.
Windows unclean reboot near 02:59 interrupted extraction after the last saved file 02:58:35.
Underlying reboot cause UNKNOWN. No final verification.json and no current extraction Python process.

MEASURED 1,103 saved features audit PASS; 128,528 frames, 2,353 missing. Four extraction source
hashes match metadata and 108 Python/config files match the delivered snapshot. Do not change
full/features.py/extract/normalize/worker identities or discard completed features. Current inventory
CSV is benchmark-only; full extractor rebuilds it at completion. One generated request JSON remains.

NEXT: normal owner terminal runs tools/start_full_v1_background.ps1, then tools/status_full_v1.ps1.
ResumeAndPackage skips completed pairing/manifest/split/benchmark, preserves old timing CSVs, audits
and reuses features, finishes extraction/QC/freeze/preprocess/package. New helpers parse and dry-run;
fault-injection audit checks PASS. Actual background/resume has NOT_STARTED on this connection
because agent Python still cannot spawn. Temporary idle-sleep request is scoped to the operator;
it cannot prevent power failure/reboot. No permanent power settings/scheduled task created.

All authorisations remain ADR-0047, no repeat go. Read OVERNIGHT_RECOVERY_2026-11-29.md for exact
state and commands. Full trained models/metrics/rendering/cloud actions/final attempt remain pending.
Earlier dated handoffs below are historical, superseded by this measured morning assessment.

## Authoritative handoff - 2026-11-29 (Session 35, full P00-P16 completion scope)

Owner clarified all remaining P00-P16 work, not merely the P16 guide; ADR-0047 already covers it.
Found real owner Prepare run 20261129T001658703: 304 tests passed in 47.35s, P02 pairing PASS,
then manifest failed with WinError 5 during atomic cache replacement. 1,342 cache records survived.
Wrote bounded Win32 replacement retry (old target preserved; permanent denial still fails) and
batched manifest checkpoints. Six new Python regression cases NOT_RUN; previous 304 PASS does not
verify the patch. Added PrepareAndPackage operator to complete all local data/package steps together.

NEXT: owner normal terminal runs tools/run_full_v1.ps1 -Action PrepareAndPackage. It first runs
current tests, resumes existing cache, extracts/QCs/freezes/preprocesses and builds the actual
package only on success. Agent Python retry still denied; no additional go is needed.
No full feature dataset, trained full-model weights/metrics/rendered comparisons or new final test yet.
Complete status table: agent_docs/P00_P16_REMAINING_WORK_STATUS.md. Complete operating guide:
versions/full_v1/P16_COMPLETE_KAGGLE_GUIDE.md. Ten notebooks exist, final notebook remains disabled.
All earlier dated handoffs below are historical; preserve old locks/results and failed logs.

## Authoritative handoff - 2026-11-29 (Session 34)

Owner-PC Verify PASS, saved at work/full_v1/operator/20261129T000908685/verification.json.
MEASURED 304 pytest tests passed in 51.35s; Python/CLI and all ten notebooks' schema/Python cell
compilation PASS. Cells executed: zero. Protected workbook and historical lock hashes unchanged.
MEASURED handoff comparison: 130 source/config/helper/viewer/notebook files, zero differences.
Acceptance receipt: same folder acceptance.json; global registry now eight rows, zero new ML runs.

NEXT: owner runs tools/run_full_v1.ps1 -Action Prepare from the normal existing PowerShell terminal.
Agent Python still fails at uv child spawn (error 5); this does not invalidate the measured owner run.
Prepare performs pairing/manifest/duplicate groups, CPU extraction, QC, data freeze and train-only
preprocessing. No package/training/final scoring is implied by Verify PASS. Inspect real Prepare
artifacts/logs next, repair actual failures if any, then Package. ADR-0047 already authorises this;
do not ask for another go, install/download/upload/commit/push or consume a final attempt implicitly.
Older runtime-unverified handoffs below are historical, superseded by this dated acceptance.

## Authoritative handoff - 2026-11-28 (Session 33, ADR-0047)

All remaining implementation through P16 is authorised. No additional per-part go is required.
Full-study modules/CLI/config/tests/common VRM viewer/optional Gradio/feature packager/result
transport/operator scripts and ten Kaggle notebooks are written. Guide:
versions/full_v1/README_KAGGLE.md. Exact status: agent_docs/FULL_V1_IMPLEMENTATION_STATUS.md.
Current source is RUNTIME_UNVERIFIED, not a completed research experiment or feature package.
MEASURED: ten notebook JSON files parse; two JS syntax checks and five native regressions PASS.
Owner-PC protected workbook/old-lock hashes unchanged. Agent operator Verify FAILS at Python launch:
work/full_v1/operator/20261128T235015989/verification.json (permission denied, uv child spawn).
No current pytest/cell execution/extraction/training/new test scoring; no human review or upload.

NEXT: run tools/run_full_v1.ps1 -Action Verify in the existing owner terminal. Read its real log,
fix any actual implementation/runtime failure, then run -Action Prepare and -Action Package.
Do not run training/final notebooks before their required inputs are actually complete. Keep the
final-attempt ledger/test-once rule. Source/notebook ZIP is a handoff, not the feature-upload dataset.
The older dated blocks below are historical and do not supersede this handoff.

**Date:** 2026-11-28 (Session 32; P01 cumulative checks PASS, P02 waits for go)
**Active handoff:** The final dated block below is authoritative. Earlier handoffs are historical.
**Current scope amendment:** ADR-0046 authorises P02-P13 together, superseding P02-only/one-step
handoffs below. Implement/check the complete batch without another go prompt inside that range.
**Batch checkpoint:** common/data/features/dataset/motion_models/training/metrics/evaluation modules
and configs/full_v1/study.yaml written. CLI wiring, freeze/final protocol, retrieval/rendering and
batch regression/operator scripts remain IN PROGRESS; do not present the partial source as done.
Agent Python launch still fails permission checks. Existing paired-file PowerShell verifier PASS:
5,010 rows, no blank inputs, 1,548 expanded/3,462 same_as_gloss; no new ML run. Continue batch.
**Phase:** Phase 4 started as one owner-approved experiment: **kaggle400** (400 videos, real training on
Kaggle), folder `kaggle/`. Proposal 05 as a whole is still not approved. Phase 3 still has milestone 8
open (Model A on really reviewed glosses; waits for G10).

## Where we are right now
- **Milestone 11a done** (2026-10-23): Steps A–D complete. PRIVATE Kaggle dataset `bdsl-k400` Version 1
  (code = commit `933e903`); notebooks 00–09 all PASS on Kaggle; notebook 07 passed on its second
  attempt — the first crashed after reading the test split in memory, with no result (ADR-0029, reported in
  `kaggle/outputs/RUN1_NOTES.md`).
- **The owner requested commit and push on 2026-10-24.** The kaggle400 commits `933e903` and `b705768`,
  plus the Session 10 project-memory update, are published to the public GitHub repository.
- Final TEST (40 clips, measured): Model B beats B0/B1 on every position/DTW metric (CIs exclude 0), but its
  motion is strongly damped (velocity 0.14–0.18, hand energy 0.03–0.05 of real) and over-fits early;
  G0 gloss input = Bangla word input; Model A test WER vs G0 19.7 (agreement with the rule glosser only).
  Details: `test_log.md`, `kaggle/outputs/tables/`, `RESULTS_SUMMARY.md`, `RUN1_NOTES.md`.
- **Run-1 report** (2026-10-23): a 2-page Claude Doc in the owner's claude.ai account, "kaggle400 Run 1 —
  Bangla Text to BdSL Avatar: Experiment Report" (findings, method, test table, skeleton videos, meaning,
  improvement proposals, output provenance). Not in the repo.
- Desktop only (gitignored): `kaggle/work/downloads/run1/k400/` (all 2,448 output files, incl. checkpoints,
  features, skeleton videos, `motion_real.json` / `motion_B1.json`).

## The one thing we are doing next
👉 **The owner decides the next direction; nothing runs before that.** G20 is answered: the owner requested
the push on 2026-10-24. Ask which work item comes next (list below). Every improvement in the report is a
**proposal**, not a decision.

## After that (owner decides the order)
- Paper write-up of run 1 (use the report + `RUN1_NOTES.md`; include the failed first attempt of notebook 07,
  the damped motion and the small, signer-dependent test set).
- Improvement proposals from the report (not decided): motion/velocity losses and higher hand weight; a
  retrieval + generation hybrid; more data (proposal 05); real glosses (G10); BdSL-competent raters; hand-side
  check (G8). A changed model must be tested on the **437 unused S1-test clips**, never on the kaggle400 test
  split again.
- G18 fixes (need a new commit + a new package), incl. browser-playable H.264 skeleton videos.
- G16 (ADR-0028), G12 line endings, G15 general rule; older open items G1, G2, G6–G10.
- Optional (owner's OK): export the run-1 report (Markdown or PDF) into `research/reports/`.

## Evidence rules
- kaggle400 results: small-scale, signer-dependent; test used once (FINAL_TEST_LOCK.json) — plus the
  documented crashed attempt without result; measured vs estimated labels; low coordinate error ≠ correct
  BdSL; G0 = pseudo-gloss; Model A = "agreement with the rule glosser (G0 pseudo-gloss)"; no human/expert
  validation. Never re-run notebook 07.
- Pilot numbers stay "pipeline test". `TEST_…`, `NFP_…`, `DRYRUN_…` and overfit runs are never results.
  Workspace smoke runs are never results.

## Locked decisions — do NOT re-open without the owner
- ADR-0003, 0006, 0007, 0008, 0012; ADR-0004/0005/0009/0010/0011/0013 as amended;
  ADR-0014–0021 (owner bullets Accepted; technical specifics Accepted in principle); ADR-0022–0027; ADR-0029.
- ADR-0028 is only PROPOSED.


---

## Latest active task — 2026-11-11 — Session 11, Gates 1–6

এই append-only dated block এখন active handoff। উপরের 2026-10-24 next-step text historical; owner পুরোনো entries অপরিবর্তিত রাখতে বলেছেন।

- Gate 1 audit/plan শেষ। Gate 2-এ `demo --data` (default pilot50), `--out-root`, config-selected full k400 state, resolver/checks ও tests লিখিত। Runtime **not run**; Python এই assistant session-এ unavailable।
- Gates 3–4 শেষ: `versions/pilot50/` ও `versions/k400/`-তে 1,899 selected data/output file copy; 907,101,104 bytes; সব SHA-256 identical, mismatch 0। Original `work/`/`kaggle/` অক্ষত।
- Gate 5 শেষ: overview ও version READMEs, `HOW_TO_ADD_NEW_VERSION.md`, `RUN_AND_SHOW.md` তৈরি; মোট পাঁচটি new doc। k600 folder/config/data নেই।
- Gate 6: preview করা text শুধু memory files-এর শেষে append; ADR-0030 **Proposed**। `/versions/` ignore line owner-কে প্রস্তাব করা হয়েছে; `.gitignore` বদলানো হয়নি। AGENTS.md অপরিবর্তিত/untracked; git add/commit/push হয়নি।

### পরের একমাত্র step — Gate 7 runtime acceptance

Owner-এর Gate 7 go ও PC outputs-এর জন্য অপেক্ষা করুন। Assistant Python/pytest/demo চালাবে না। Owner-কে `versions/RUN_AND_SHOW.md`-এর existing-environment commands ব্যবহার করতে হবে: pytest; pilot “আমি স্কুল যাই”, seed 42; তারপর k400 validation Index 912 “আমার নানা অনেক ভালো”, seed 42; viewer ও actual output folders।

Owner-এর output ছাড়া success, regression pass, config-hash test pass বা local compatibility দাবি করবেন না। Current runtime status সব **not run**। Error এ exact output ধরে diagnosis করুন; install/download/retrain বা final test rerun নয়। নতুন outputs `--out-root` দিয়ে রাখুন; original outputs overwrite নয়।

Data/config নাম: display folder `k400`, CLI `kaggle400`। Full k400 state `kaggle/work/downloads/run1/k400/`; `kaggle/outputs/runs/` শুধু small summaries। k600 শুধু future guide; training workflow এখনো নির্ধারিত নয়।

Pilot fake review/Model A blocker (G10), signer-dependent সীমা, damped motion, expert-validation gap এবং final TEST lock আগের মতো বহাল। Session 11-এর নতুন entries append-only নিয়মে memory files-এর শেষে আছে।


---

## Latest active handoff — 2026-11-11 — Gate 7 pending

Gate 7 go পাওয়া গেছে। Assistant Python/pytest/demo চালায়নি। Saved TEMP pilot50/k400 outputs পাওয়া গেছে; hashes ও pilot JSON regression মেলে; দুইটির avatar viewer browser-এ দেখা গেছে। বিস্তারিত test_log.md-এর Gate 7 entry-তে।

পরের একমাত্র step: owner PC-তে existing environment দিয়ে `uv run pytest -q` চালিয়ে সম্পূর্ণ output দেবেন। Demo command transcripts থাকলে সেগুলোও দেবেন; না থাকলে RUN_AND_SHOW.md-এর commands নতুন --out-root-এ চালাবেন। কোনো install/download/final-test rerun নয়।

নতুন saved demos এখনও TEMP-এ; versions/-এ copy করা হয়নি। Overview-তে Gate 4-এর copies ও Gate 5-এর docs আছে। Viewer-এর পুরোনো pilot captions একটি known issue; ঠিক করার জন্য owner approval দরকার। ADR-0030 Proposed; /versions/ ignore line এখনও শুধু proposal। Gate 7 পুরোপুরি closed নয়।


---

2026-11-11 — Active goal changed by owner: copies নয়; canonical version folders, duplicate cleanup ও version-specific notebooks চান। Read-only migration plan প্রস্তুত; source/config/notebook edit বা move/delete হয়নি। পরের gate: reviewed plan অনুযায়ী path fixes ও unique-file moves; owner PC tests-এর পরে hash-verified redundant copies সরানো। Exact plan: C:/Users/User/AppData/Local/Temp/bdsl_restructure_plan_5e02d2e6-9d35-4997-b40e-e4206df30025/RESTRUCTURE_PLAN.md। Raw videos/ZIP ও k600 অপরিবর্তিত থাকবে। Python/tests not run।


---

## Latest active handoff — 2026-11-11 — Canonical migration implemented; PC acceptance pending

Owner-approved move/path-fix gate শেষ। 1,388 unique/variant file move হয়েছে, 1,227,494,033 bytes; immediate SHA-256 mismatch 0। pilot50 notebooks/state এখন versions/pilot50/; k400 notebooks/helpers/state versions/k400/; shared assets/index shared/-এ। Shared src/configs/web root-এ থাকে।

পরের একমাত্র step: owner PC-তে versions/RUN_AND_SHOW.md-এর pytest ও দুইটি seed-42 validation demo চালিয়ে সম্পূর্ণ outputs দেবেন। Assistant Python/pytest/demo চালাবে না। Default demo output এখন version-specific; --out-root explicit override। নতুন paths-এর runtime acceptance **not run**।

2,053 reviewed redundant source instances এখনও আছে; কিছু মুছিনি। Tests/validation গ্রহণযোগ্য হলে original proposed manifest অনুযায়ী প্রতিটি source/retained hash আবার মেলাতে হবে, তারপর cleanup gate। Move plan আবার চালাবেন না: source files ইতিমধ্যে সরানো হয়েছে; execution logs ব্যবহার করুন।

Execution reports: C:/Users/User/AppData/Local/Temp/bdsl_restructure_plan_5e02d2e6-9d35-4997-b40e-e4206df30025/execution_1648dc03bc5f4f48857f621630f95f58/ । Full diff পরে এই report folder-এ থাকবে। Raw videos/ZIP, AGENTS.md, .gitignore অপরিবর্তিত; k600 নেই। ভবিষ্যৎ compatible demo-এর default outputs আর pilot50 inherit করে না; full k600 training CLI এখনও প্রস্তুত নয়।


---

## Latest active handoff — 2026-11-11 — Retest after stale-test-path fix

Owner PC reported 5 failed / 203 passed / 3 skipped (53.55s). The five failures were stale kaggle/ path references in test_k400_misc.py. Fixed those plus related pilot/shared-index paths in two test files, and aligned the script safety assertion with its validation-only behavior. Runtime retest **not run**; do not claim success.

Next: owner reruns uv run pytest -q with the same offline/no-sync environment and sends the complete output. Then validation demos; only after acceptance may the duplicate cleanup gate proceed. No more moves or duplicate removal yet.


---

## Latest active handoff — 2026-11-11 — Pytest accepted; pilot demo next

Owner PC retest: 238 passed in 46.03s. Next: owner runs pilot50 sentence "আমি স্কুল যাই", seed 42, run gloss2motion_gloss_pilot50_20261022T133822Z, with --out-root ./versions/pilot50/demo_validation and shares the full output. Assistant must not run Python.

Then inspect the actual outputs/regression and proceed to k400 validation Index 912 and viewers. Duplicate cleanup is still pending; no further moves/deletes are authorized by the pytest result alone.


---

## Latest active handoff — 2026-11-11 — k400 PC demo next; cleanup conditionally authorized

Pilot50 real-checkpoint PC demo received and files verified: versions/pilot50/demo_validation/demo_20261111T150500Z/. Both motion JSONs exactly match the old reference. Owner pytest already reported 238 passed.

Owner explicitly requested k400 demo, then duplicate cleanup. Assistant must not run Python; next owner PC command uses kaggle400 validation Index 912 "আমার নানা অনেক ভালো", run gloss2motion_gloss_kaggle400_20261023T135437Z, seed 42, --out-root ./versions/k400/demo_validation. No post-migration k400 output exists yet.

After successful k400 artifact/viewer acceptance, proceed with the already authorized, reviewed cleanup scope; do not ask for the same cleanup permission again. Revalidate retained/source hashes and absolute paths immediately before removal, then critical hashes/counts. Current read-only preflight matches all 2,053 pairs / 911,823,762 bytes; zero files deleted. Retain protected raw data/ZIP and the non-identical corpus variant.


---

## Latest active handoff — 2026-11-11 — Local consolidation and reviewed cleanup complete

Completed: canonical pilot50/k400 folders, version notebooks/helpers, shared engine/assets/index, configs/output routing, owner PC pytest 238 passed, both real-checkpoint validation demos and browser viewers, reviewed duplicate cleanup. Removed 2,053 redundant files / 911,823,762 bytes and 194 empty directories; retained hashes/counts match, including 127 critical files. No raw videos/ZIP, checkpoints/settings/final-test lock, AGENTS.md or .gitignore changed. Root work/ and notebooks/ are gone; do not use their old paths.

Current demos:
- versions/pilot50/demo_validation/demo_20261111T150500Z/
- versions/k400/demo_validation/demo_20261111T151556Z/
Current commands/viewer URLs: versions/RUN_AND_SHOW.md. Assistant did not run Python; full pytest was not repeated after cleanup.

Next useful owner check: uv run pytest -q once after cleanup to catch any surviving legacy-path dependency. Do not rerun migration/removal scripts: their reviewed sources are already gone. Publishing/ignore policy still needs owner review because notebooks/helpers now live inside versions/. No git mutations; no k600 folder/config/data. Future full k600 training workflow remains separate work.


---

## Latest active handoff — 2026-11-11 — Scoped public commit/push complete

The owner-approved safe scope was committed as `bf24f6f` and pushed to `origin/main`; remote ref verification matched. `.gitignore` excludes version-local data/features/checkpoints/run and demo state, the full dataset index, and model assets. Protected artifacts were not published. Workspace `AGENTS.md` remains untracked and was not committed.

`git diff --cached --check` and the staged protected-path/secret-pattern audit passed. Post-cleanup Python/pytest/demo were not run by the assistant; owner-reported 238 passed occurred before cleanup. No k600 folder/config/data exists.

Next: owner runs `uv run pytest -q` in the existing offline environment to check for legacy-path dependencies after cleanup. Assistant must not run Python. Do not rerun migration/cleanup scripts.

---

## Latest active handoff - 2026-11-28 - Status review only

Owner asked where the project stands. Reviewed the session memory, milestone board, version/run guides and recorded test evidence; confirmed both canonical validation demo logs and the k400 results/notes files still exist. No Python, pytest, demos, training or final evaluation ran during this review.

Research status: Phase 4 has one completed 400-video Kaggle experiment; the pilot and k400 avatar demos have recorded engineering acceptance. Real pilot gloss review/Model A validation, BdSL expert assessment, broader experiments and the final paper remain unfinished. k600 is not started. The 238-pass test result predates duplicate cleanup.

Single next step remains: owner runs `uv run pytest -q` using the existing offline/no-sync environment documented in `versions/RUN_AND_SHOW.md`, then shares the complete output. Assistant must not run Python. After that, the owner chooses the next research task; improvement ideas are proposals, not approved work.

---

## Latest active handoff - 2026-11-28 - Phase 0 complete; owner source/rule amendments recorded

The owner requested the full-dataset comparison workflow, starting with Phase 0 only, and explicitly
designated FinalSheet2.xlsx as the real dataset gloss source while removing inherited blocking
conditions. ADR-0032/0033/0034 and full_dataset_workflow_requirements.md are authoritative.
Speak in simple Banglish; write files/code/plans in English.

Completed this step: inspection of the current repository, accepted/proposed ADRs through 0031,
proposals 03/04/05, pilot report, recent test history, workbook schema/IDs, saved manifest/split hashes,
main k400 provenance, feature/notebook counts and source capabilities. See PROGRESS.md and the
2026-11-28 Phase 0 entry in test_log.md for MEASURED/UNKNOWN findings and command records.

No implementation or runtime job ran. No plan 06, install, download, upload, commit or push.
Current code still uses historical G0/review paths and still contains legacy guards; the documentation
amendment is not a claim that the code already implements it. Existing G0/mock artifacts stay unchanged.
Human/expert evaluation is still missing evidence, but is not a prerequisite to further authorised work.

Single next step: on the owner's instruction to continue, present Phase 1 fix-first list only:
existing issue, evidence, why it matters, proposed correction and ESTIMATE/UNKNOWN time.
Wait for OK before Phase 2. Do not implement fixes or write the plan during Phase 1.
The old post-cleanup pytest handoff and review blockers do not gate this workflow.

---

## Latest active handoff - 2026-11-28 - Phase 1 complete; await Phase 2 approval

Owner authorised "Phase 1 go". Completed the fix-first assessment in
PHASE1_FIX_FIRST_2026-11-28.md: thirteen proposed fixes with evidence, impact, proposed correction
and ESTIMATE/UNKNOWN effort. No implementation or design choice was approved.

New code-inspection findings: inference frame caps differ from true-length training; fixed token
positions; b1_pool fallback can reintroduce related clips (historical impact UNKNOWN); velocity loss
already exists but validation selection monitors position only; global/per-version registry schemas
differ; old raw-video package excludes .npz features; finish() hashes state before its final event.

ADR-0032/0033/0034 remain authoritative: FinalSheet2 Names/Index is the owner-confirmed real gloss
source, inherited blockers do not gate authorised work, evidence/provenance stays honest, Banglish
chat and English files. Source data and historical G0/mock/result identities remain unchanged.

No Python, pytest, training, extraction, inference, dependency action, upload, commit or push ran.
No proposal 06 was written; the global registry receives no experiment rows.

Single next step: wait for owner OK to enter Phase 2. Recommended first discussion topic is
G24/F02, distinct natural-language input versus confirmed FinalSheet2 gloss; it affects Model A
metrics and model selection. Discuss one topic at a time, at most three questions per message.
Do not begin Phase 2 questions, implementation or proposal 06 before their required approval.

---

## Latest active handoff - 2026-11-28 - Phase 2 active; topic 1 awaiting owner answer

Owner authorised "Phase 2 go". Discussion is authorised across its topics; do not ask for Phase 2
permission again after each answer. Ask one topic at a time, at most three questions per message,
with options and a recommendation. No implementation or proposal 06 yet.

Current topic: G24/F02, distinct natural-language source versus the confirmed FinalSheet2 gloss.
Established OWNER REQUIREMENT: Names joined by Index is the real corpus gloss source (ADR-0032).
Established Phase 0 evidence: workbook has Names/Index, without a separate natural-language/gloss pair.
Question awaiting answer: Is separate ordinary-Bangla text paired to the same Index available elsewhere?
Options: available (provide path/column); unavailable (Names/videos only); unsure (identify likely source).
Do not ask the owner to reconfirm whether Names is real gloss.

Conditional recommendation, not a decision: use distinct paired source text for a learned Model A
when available. Without it, plan the supported gloss-conditioned motion comparison and discuss the
arbitrary-Bangla-to-gloss front end separately; do not call an identical-field copy task learned grammar.
Owner answer and any resulting architecture choice are still pending; no new ADR is created yet.

Next: receive the answer, inspect any named local source before claiming its contents, record a
confirmed decision only if the owner actually chooses one, and continue the same topic as needed.
Then move to the next Phase 2 topic without repeating approval requests. Other discussions include
model feasibility, rendering, long sentences, deadline, reviewers, Kaggle resources and upload scope.
No runtime job or new experiment ran; the global registry remains unchanged.

---

## Latest active handoff - 2026-11-28 - Synthetic pairs complete; continue Phase 2

This block supersedes the earlier topic-1-pending handoff. Owner answered B: no separate ordinary
Bangla text. Owner explicitly authorised synthetic paired-data creation and then amended the rule:
no blank inputs, no invented content; short/uncertain/near-copy phrases are same_as_gloss;
supported grammar changes are expanded. Record ADR-0035; do not repeat the answered source question.

Completed: work/paired_dataset/FinalSheet2_paired.xlsx and CSV, full near-copy list, random review
sample, duplicate-aware draft split, metadata, reproducible local builder and independent verification.
MEASURED: 5,010 rows; 3,378 normalized unique glosses; expanded 1,548 rows; same_as_gloss 3,462;
blank 0. Random review: 100 unique-gloss examples, 50 per type. Full retained list: 2,117 unique
glosses covering all 3,462 near-copy rows. Source workbook and historical final-test lock unchanged.

MEASURED draft split totals train/val/test = 4,051/583/376 rows. Known normalized gloss, identical
synthetic inputs, stored exact-video hashes and known group blocks are split-disjoint. Prior exposed
k400/pilot/sample blocks are excluded from proposed final test. Unknown shared segments and signer
identities remain limitations; this is not a signer/session-disjoint claim or final study freeze.

Generation used assistant-authored templates plus 348 individual entries; no external per-row LLM
calls. Independent video/human/expert review NOT_PERFORMED. WER/BLEU/chrF NOT_RUN. Future scores
must be labelled synthetic-input and reported overall + both types, with copy baseline proposed.
New dataset is not yet connected to trainer/demo code. No model training/inference/final evaluation,
install/download/upload/commit/push ran. Node data builder and PowerShell integrity checks did run.
Global experiment registry remains header-only; no model experiment occurred.

Phase 2 discussion plan updated: PHASE2_DISCUSSION_PLAN.md. Next topic is G25 model-comparison
scope; no family selected. Discuss one topic at a time and continue without requesting Phase 2 go
again. Deadline, current Kaggle quota, rendering details, long sequences, reviewers and upload scope
remain unresolved. Do not write proposal 06 or begin model implementation until the later approvals.

---

## Latest active handoff - 2026-11-28 - Model-count scope accepted; ask actual deadline

Owner said "follow ewcommendation" in response to the explicit model-count/scope recommendation.
ADR-0036: the requested three/four learned motion models INCLUDE existing Model B. B0 mean motion
and B1 retrieval are additional baselines. Model A is a separate text-to-gloss stage. Remaining
architectures and final count at three versus four are not selected. Do not ask the count-scope
question again. No new model training, dependency action or proposal 06 is authorised.

Next single-topic discussion: G6, actual submission/defense deadline. Ask exact date if known,
otherwise approximate available time or record UNKNOWN. The old assumed 2026-11-20 date is not
an owner-confirmed current deadline. Then discuss current Kaggle resources separately before
assessing feasibility of remaining families. Continue Phase 2 without repeating phase approval.

This step changed discussion/tracking only. No dataset, model, source code or experiment changed;
no runtime job or model metric. Global experiment registry remains unchanged. Synthetic-pairing
provenance, review gaps and evidence limits in the preceding handoff remain applicable.

---

## Latest active handoff - 2026-11-28 - One week confirmed; ask current Kaggle compute

Owner answered "1 week" to the available-time/deadline question. ADR-0037 records the one-week
window. ESTIMATE planning endpoint around 2026-12-05 using today's Asia/Dhaka date; exact
institutional submission/defense cutoff remains UNKNOWN. Do not repeat the time-window question.

Next single topic: current account-specific Kaggle GPU options and remaining GPU quota (G3).
Historical October T4/quota values are not current evidence. Ask current values; allow unknown or
unavailable, without assuming a fresh full weekly quota. Then assess the remaining candidate
families within the one-week window. No complete-comparison timing guarantee or architecture choice.

ADR-0036 still applies: three/four learned motion models include Model B; B0/B1 additional. Final
families/count are pending. Continue Phase 2 without another phase go; proposal 06 and model
implementation require the later stated approvals. No training, test evaluation, data/code change,
dependency action, upload, commit or push in this documentation step. Global registry unchanged.

---

## Latest active handoff - 2026-11-28 - Quota answered; choose model set

Owner reports free Kaggle "GPU 30h available of 30h"; ADR-0038 records this current account snapshot
(owner-reported, not independently verified). Exact accelerator/VRAM/throughput UNKNOWN; do not
infer dual-GPU use, assume another reset or repeat the answered quota question. One week remains
the confirmed available window (ADR-0037), with ESTIMATE endpoint around 2026-12-05.

Read actual Model B source/trainer/config and saved k400 metadata; checked primary PyTorch,
Progressive Transformer, BanglaBERT and Kaggle sources. Updated PHASE2_DISCUSSION_PLAN.md with
a PROPOSED set and budget caps. None of these architecture recommendations is owner-selected.

Next single-topic question: A (recommended) three core learned models, existing Model B + attention
BiGRU + compact Progressive Transformer adaptation, with B0/B1 additional; or B, four learned models
by adding frozen BanglaBERT-small + Transformer motion decoder. Model A is separate. All require
the later approved data/source/length/loader work and training; do not treat historical G0 weights
as new full-data Names-conditioned models. Diffusion/VQ-VAE recommended future work, not a claim
of impossibility or an accepted exclusion. Keep the owner-required three seeds.

Full-data/new-family timing and feature-readiness remain UNKNOWN; do not promise completion within
quota or silently reduce data/seeds. Exact model sizes and sequence-length policy are not selected.
After model choice, continue remaining Phase 2 topics (rendering, length policy, reviewers, uploads,
optional UI), then proposal 06. No Phase 3/4 implementation or dependency/data-upload/Git action.
This step ran inspection/documentation only; no new experiment, model metric, benchmark or registry
row. Two incorrect inspection paths were corrected; details are in test_log and the command ledger.

---

## Latest active handoff - 2026-11-28 - Three learned families selected; clarify rendered output

Owner answered Recommended to the explicit model-set A/B question. ADR-0039 selects existing
Model B NAR Transformer, attention BiGRU motion seq2seq and compact Progressive Transformer
adaptation. B0/B1 additional; Model A separate. Three seeds retained; ESTIMATE planned motion runs
nine. Frozen BanglaBERT-small is not a required fourth model. Do not repeat the answered model set.

Family selection does not approve exact sizes, long-sequence policy, budget caps, new downloads,
training or proposal 06. Current GPU/throughput/full-data timing remain UNKNOWN. New data/source/
loader/evaluation work is still required; old G0 scores/checkpoints stay historical.

Next single topic: intended rendered video. Accepted project scope remains VRM avatar. Proposed A
(recommended): same avatar/retargeting/render settings for all selected models, labelled panels and
exact/clearly-labelled nearest real-video reference, plus skeleton debug. Proposed B is a separately
discussed photorealistic generated-human scope change with extra integration/compute and likeness/
consent/sharing considerations. Do not assume it is requested or claim it produces correct BdSL.

Current viewer source has Model B/B1 panels and browser WebM recording; skeleton export uses mp4v.
New real-reference plus multi-model automated export is not done. Under derived-only Kaggle scope,
real source-video panel assembly is proposed locally. No browser/render runtime or new video ran.

Continue Phase 2 after rendering on remaining length/reviewer/upload/UI/direct-ablation topics,
then proposal 06 under its later approval. This step changed discussion/tracking only; no code/data,
experiment, metrics, model download, installation, upload, commit or push. Registry unchanged.

---

## Latest active handoff - 2026-11-28 - Avatar selected; discuss complete sentences versus segmentation

Owner chose A - Recommended in the rendering question. ADR-0040: use the VRM avatar with the
same avatar/camera/render settings for every selected model, model labels, real reference and
skeleton debug. Photorealistic generated-human pipeline not selected. Exact codec/export automation
and local real-reference assembly remain later implementation; no rendering runtime ran.

Next single topic: long sequences. Recommend A, preserve whole sentence/gloss/video pairs and
timing; group similar lengths in batches, use masks and smaller batches where needed, remove
silent inherited text/motion clipping. Alternative B requires trustworthy time-aligned chunk labels
and separate annotation work. Arbitrary cuts must not inherit the full-sentence label. No sequence
policy has yet been selected; do not implement it from avatar approval alone.

MEASURED saved-manifest audit: all-row durations min/median/max 1.300/6.3515/47.731s; 10 rows
over 24s. Distinct stored-hash pool has 3,456 items and 7 over 24s. Existing 15fps base/k400
predicted-length caps 300/360 frames correspond to 20/24s; training batches pad to actual length.
This does not establish historical cap-hit rates. Full-data frame counts/memory/time UNKNOWN.
All length/cap tuning must use train/validation, not held-out target lengths or test performance.

Full details: PHASE2_DISCUSSION_PLAN.md. Continue remaining Phase 2 topics, then proposal 06 and
its approval. No source/code/data edits, new model/video/test run, dependencies, upload or Git action.
This step changed documentation only; global experiment registry unchanged, no new metrics.

---

## Latest active handoff - 2026-11-28 - Full sequences selected; ask reviewer availability

Owner chose A - Recommended to the complete-sequence versus aligned-segmentation question.
ADR-0041: retain complete sentence/gloss/video pairings and timing, use length-aware batching,
padding/masks and smaller long-clip batches. No arbitrary cuts, invented chunk labels or silent
truncation/dropping to meet old pilot caps. Do not ask this question again. Exact batch sizes,
accumulation/stopping limits, memory strategy and implementation remain proposal 06 details.

Next single topic is actual reviewer availability during this delivery window: A, a BdSL-competent
person available (recommended if true); B, Bangla-text review only; C, none arranged/unknown.
Do not assume a title implies competence or ask for personal identifiers in public tracking.
Text review can assess synthetic Bangla grammar/meaning versus Names; it is not sign-language
validation. Sample/list files and availability are not completed review. Human/video review remains
NOT_PERFORMED until actual evidence exists; no old minimum-review prerequisite is reinstated.

After this topic continue upload scope, optional direct-text ablation/UI and remaining Phase 2
details, then proposal 06. Family/seed/render/source/time/quota choices remain as accepted.
No model/code/data action, experiment, benchmark, metrics, install/download/upload/commit/push
ran in this step. Documentation/tracking only; global experiment registry unchanged.

---

## Latest active handoff - 2026-11-28 - Reviewer available; clarify private package contents/audience

Owner answered A to actual reviewer availability. ADR-0042 records OWNER-REPORTED BdSL-competent
reviewer availability during this delivery window. Do not repeat availability. This is not a completed
review or verified qualification; role/count/time, text-review capability and protocol remain TBD.
No reviewer contacted, data shared or personal identifier requested. Workbook review fields and
human/video review status remain NOT_PERFORMED until genuine evidence exists. No review gate.

Next single topic: private Kaggle contents/audience. Derived-only/private, no raw videos/face mesh,
is already accepted. Propose derived body/hand/expression motion + masks/timestamps, Names gloss,
synthetic Bangla/type, Index/split/block metadata, sanitized hashes/QC and pinned code/configs/
notebooks. Source schema/privacy code inspected, not actual package contents or anonymity proved.
Options: A owner-only private access (recommended), B same categories plus explicitly approved
team collaborators, C specify text/metadata/audience restrictions. Do not create a dataset or invite
anyone now. Scope choice informs design; actual upload requires later explicit OK on a prepared,
verified file list/hash manifest. Raw source-video reference composition remains local.

After this topic continue remaining direct-text-ablation/UI choices, then proposal 06. All prior
source/model/seed/render/length/time/quota decisions retained. No model/code/data mutation, review,
training/test/video runtime, metric, install/download/upload/commit/push occurred in this step.
Global experiment registry unchanged. Detailed human-evaluation protocol belongs in proposal 06.

---

## Latest active handoff - 2026-11-28 - Private owner-only scope selected; optional direct ablation next

Owner chose A to package contents/audience. ADR-0043 accepts derived motion, original Names and
synthetic Bangla/type/Index/split metadata, sanitized QC/hashes and pinned code/config/notebooks;
private owner-only access. No raw source video/image/face mesh, credentials or personal reviewer
details. Do not repeat the contents/access question. No external dataset/access/invitation change;
actual upload requires later explicit OK on the prepared package/file list/hashes. Old k400 unchanged.

Next single topic: optional direct-text-to-motion ablation. Main Model A -> gloss -> motion route
is already chosen. Recommend A, main route plus the selected three motion families/B0/B1 only for
this delivery. B would add separately trained Model-B-only synthetic Bangla -> motion, three seeds:
ESTIMATE three extra motion runs, twelve total instead of nine. It is an input ablation, not a new
family. Extra time/quota fit UNKNOWN. No claim that gloss is superior without a matched comparison.

Source inspected: existing --input text reads sentence_norm; current gloss path uses G0 fields.
New Bangla_Sentence/Names adapter is still missing. Do not re-label old experiments or treat a
gloss checkpoint given different tokens as a separately trained direct-input baseline.

After ablation answer, discuss optional UI, then prepare proposal 06 for owner review once Phase 2
is complete. No implementation before plan and per-step approval. Review remains NOT_PERFORMED;
availability is only owner-reported. This step inspected docs/source and changed documentation:
no model/data/config/viewer mutation, experiment, metric, training/test/video runtime, dependency,
upload or Git action. Global registry unchanged.

---

## Latest active handoff - 2026-11-28 - Full plan together now; one consolidated review

Owner requested all remaining work/planning together immediately. ADR-0044 supersedes serial
questions. Created research/design_proposals/06_full_dataset_kaggle_execution_plan.md with
MEASURED 18 part contracts and 11 required fields each; commands distinguish existing checks
from proposed, unimplemented interfaces. A local review bundle also includes existing paired data.

Confirmed choices through ADR-0043 are retained. Still PROPOSED in the plan: defer extra direct-
input training, optional local Gradio after core results, LaBSE retrieval with separate download
approval, detailed settings/metrics/review schedule and conditional independent back-translation.
Do not record these as accepted before the consolidated plan approval/change response.

Next: deliver the complete plan/review bundle and receive one review. If approved with P01 go,
implement only P01, state inputs/outputs/tests, report real results and stop. Do not restart serial
questions or run new model/data/dependency/cloud/Git actions now. No human review/experiment/
benchmark/training or new model score; registry unchanged. Full Kaggle notebooks/package are
specified, not implemented by the plan. Historical results and original data stay unchanged.

---

## Latest active handoff - 2026-11-28 - Explain Kaggle operation before requesting approval

Owner asks how to run Kaggle, whether notebooks will be supplied, where results are saved/downloaded
and how to demonstrate the returned models. Explain these first, then ask once for plan/P01 approval.
Created agent_docs/KAGGLE_OWNER_WALKTHROUGH.md as an English delivery/operation explanation.
MEASURED: ten historical notebooks exist under versions/k400/notebooks/; the old kaggle/notebooks/
path is absent. Full_v1 notebook and package paths do not yet exist. New notebook names are proposals.
Clarify saved-version outputs, cross-notebook Add Input, checkpoint resume, output hash verification
and local real-video/VRM rendering. Training and per-query inference are different operations.
Next: provide the Banglish explanation and ask for Plan approved - P01 go, per owner's request.
No new design acceptance, implementation, model execution, dependency, cloud or Git action occurred.

---

## Latest active handoff - 2026-11-28 - Requested CSE498R report completed

Owner explicitly requested a professional CSE498R report, complete Overleaf folder and PDF,
using project evidence plus reusable identity/formatting from CSE499_LaTeX_project. This is an
authorized report task, not approval of proposal 06 or any model implementation step.

Created CSE498R_LaTeX_project/: five core chapters matching the supplied directed-research
template, unsigned front matter, three appendices, nine figures, ten tables and 17 references.
The 46-page PDF was typeset with ReportLab from the same manuscript. No successful local TeX
compilation is claimed: Tectonic's offline resource bundle is missing. Overleaf instructions
specify main.tex and XeLaTeX. README_OVERLEAF.md and BUILD_STATUS.txt disclose this difference.

Report checks: no missing LaTeX inputs/references/citations or unresolved manuscript markers;
all pages rendered for visual review, detailed equation/table pages inspected and a missing
quaternion-product glyph removed. Numeric tables cross-checked against saved outputs. No model
training, inference, test evaluation, package installation/download, commit or push ran.

Next: deliver the requested report and archive. The earlier full-dataset plan/P01 approval
handoff remains pending and must not be inferred from report creation. Follow the owner's
next request without restarting serial planning questions.

## Latest active handoff - 2026-11-28 - Original-template 65-page report revision

Owner explicitly required the unchanged original 498R final-report format, real project outputs
and 60-70 pages. The revised folder CSE498R_LaTeX_project/ and ZIP now contain 21 figures,
18 tables, 17 references and a verified 65-page PDF. No appendices/abbreviations page were added.
The native editable DOCX retains all 53 original template style definitions and defaults, with
Letter/one-inch geometry. Filled placeholder text is black; table borders and heading settings
follow the original. Chapter 5 retains the template's printed 8.1-8.3 labels.

Eight untouched saved experiment plots, five decoded saved-test-video plates and two preparation
previews have provenance hashes. Skeleton frames are not described as VRM screenshots. Quantitative
claims remain historical G0-input results; synthetic Names-task preparation is not a trained result.
The report-related output inventory is work/report_revision/output_inventory.json.

PDF visual/structural checks and ZIP integrity PASS. Built-in TeX compilation and Word export were
unavailable; README/BUILD_STATUS disclose the separately typeset PDF and possible Overleaf pagination
differences. Source compilation and cross-renderer pixel identity are not claimed. No ML execution,
source-data modification, install/model download, dataset upload, commit or push occurred.

Next: deliver the revised PDF and ZIP. The pending proposal 06/P01 approval remains independent.
Do not restart serial planning questions or infer a training/implementation approval from this task.

## Latest active handoff - 2026-11-28 - Rebuilt report with actual 3D outputs

Owner required original cover/approval/declaration alignment, genuine output screenshots from
versions (new model run allowed only if needed) and 65+ pages, retaining the earlier 70-page cap.
The latest uploaded template matches the original byte-for-byte (SHA-256 in Session 29).
Original front blank paragraphs/signature sequence restored; names/IDs share aligned columns.

Final CSE498R_LaTeX_project/ and ZIP: verified 68-page PDF, five chapters, 22 figures, 19 tables,
17 references and all Overleaf source/assets. Fifteen actual VRM captures are saved in
versions/report_captures/2026-11-28/ with JSON provenance. Five figures combine an actual avatar
render and corresponding saved skeleton/reference frame; an additional figure shows two times.
Current rig round-trip checks are separately labelled, not presented as new ML performance.

No new training/inference/final-test scoring was necessary or run. No original motion, checkpoint,
dataset or project implementation changed. The report-only capture server solved an HTTP 304 issue.
68-page PDF/structural/image-source/archive checks PASS. TeX compilation/Word rendering unavailable;
pixel-identical renderer output is not claimed. Unrendered native reference remains internal only.

Next: deliver revised PDF/ZIP. Earlier proposal 06/P01 approval remains pending and independent.


## Latest active handoff - 2026-11-28 - Proposal 06 approved; P01 source ready, runtime incomplete

Owner's "go . giver me all" followed the Kaggle explanation and explicit plan/P01 prompt.
ADR-0045 records plan approval and P01 go only; no more plan approval request or serial questions.
New code: .gitattributes, full foundation CLI/snapshot/hash/registry, Names-source policy API,
safe B1 empty-pool coverage, final state before hashes and ignored full_v1 state directories.
Added regressions and tools/verify_p01.ps1. P02 workbook adapter/trainers are not implemented yet.

Actual checks: PowerShell helper syntax and git whitespace checks PASS. Source/paired workbook,
old SPLIT_LOCK and consumed FINAL_TEST_LOCK unchanged. Existing Python launch fails permission
checks; suite attempt stopped before pytest. Python tests/imports/device inventory remain NOT_RUN.
PowerShell/.NET built a 98-file allowlisted current-source snapshot with verified payload hashes
and honest dirty=true. It is a code review snapshot, not full-data Kaggle training readiness.

Next: supply review files and owner-PC tools/verify_p01.ps1 command. Use its actual private logs to
resolve P01 verification under the current authorisation. P01 acceptance remains incomplete until
required checks run/pass or actual failures are resolved. Do not advance to P02 without its later go.
No real data extraction/training/inference/final scoring/human review/install/model download/upload/
video copy/commit/push. See P01_IMPLEMENTATION_REPORT.md and inspection_logs/2026-11-28_p01_commands.md.

## Latest active handoff - 2026-11-28 - Empty-B1 summary/logger correction

Owner provided verification JSON. Saved logs exist at
work/full_v1/foundation/verification_20261128T213930353/: Python/environment PASS; MEASURED pytest
265 passed and one failed in 50.82s. Root cause: one-clip safe B1 pool empty, empty summary omitted
mpjpe_body, logger indexed it. This was a P01 regression, not an owner environment failure.
Fixed full unavailable metric schema with NaN, explicit coverage/unavailable logging, and added
assertions to the existing integration/empty-coverage tests. No candidate exclusion relaxed.
Assistant focused retry still failed at Python launch; post-fix tests NOT_RUN here. Old archive v2
is a pre-fix snapshot; current repository source carries this correction. No new plan approval needed.

Next: owner reruns the existing tools/verify_p01.ps1 command and provides verification.json and
available logs. Resolve any remaining P01 failures under its existing go; do not enter P02 yet.
Updated test log/registry record the actual owner engineering run, not a trained research result.

## Latest active handoff - 2026-11-28 - P01 checks complete; P02 next after owner go

Owner saved run verification_20261128T215430580: MEASURED pytest 266 passed in 44.72s; Python/
environment/source snapshot PASS. Wrapper's original FAIL was a Git stderr warning under Stop.
Fixed Git native-result capture; five native regressions PASS, real Git exit 0 and protected hashes
unchanged. No Python code changed after the passing suite. Original FAIL JSON preserved, not edited.
Fresh source archive pins 100 payloads; completion_20261128/completion.json records cumulative
technical acceptance PASS and explicitly marks full-wrapper post-fix replay NOT_RUN.

P01 is complete from component evidence; no need to repeat the passing Python suite or ask for
plan approval again. Next request P02 go, as the owner retains one approved step at a time.
P02 inputs: original workbook/paired artifacts/provenance; outputs: explicit Names/synthetic/type
adapter, paired_manifest/provenance/review form and identity baseline, with source/coverage tests.
No P02 code or new data/model step until that go. No ML run, test scoring, review, installation,
download, upload, video copy, commit or push in this wrapper correction.
