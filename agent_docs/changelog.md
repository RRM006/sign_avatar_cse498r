# changelog.md — Session-by-Session History

## Session 51 close - 2026-12-17 - Lab PC folder `bdsl_avatar_lab`: raw videos + FinalSheet2 only
- Did: Made the Lab PC start from the raw videos and FinalSheet2 only (sentence generator, "inputs"
  step, fresh split with the earlier-experiment exclusion, new checks); renamed `lab_pc/` to
  `bdsl_avatar_lab/`, `Keggel 400` to `kaggle400_run1_reference/` and the junk folder to
  `old_unused_files/`; cut `docs/` to 5 guides; wrote a short README with the copy commands; checked
  the README commands in a Linux-style shell. Details in the two Session 51 entries below.
- Decided: ADR-0054 and ADR-0055 (owner). No change to the models, settings, MediaPipe settings or
  the test-once protocol.
- Broke / problem: none open. Fixed on the way: an early misreading of "Bangla meaning" (corrected by
  asking) and a test workspace left inside the package (removed).
- Deferred: everything on the Lab PC (setup, GPU, full preparation, training, evaluation, final
  test); G30 (keep or remove the earlier-experiment test exclusion) unanswered; commit/push (owner:
  "Not now"); deleting `old_unused_files/` (owner: keep for now).
- Next: owner copies `bdsl_avatar_lab` and the 5,010 videos to the Lab PC and follows its README.

## Session 51 (later) - 2026-12-17 - Folder names, Kaggle 400 kept, short README
- Did: Double-checked the package (no unused Python module, no broken file reference in the guides;
  every junk item has a copy elsewhere). On the owner's answers: moved `Keggel 400` out of the junk
  folder as `kaggle400_run1_reference/` (its note became its README); renamed `junk_lab_pc/` to
  `old_unused_files/` (kept, nothing deleted); renamed `lab_pc/` to `bdsl_avatar_lab/` and updated 140
  text places (not `config/lab_pc.yaml`, the `labpc` package or the `bdsl_lab_pc` record folder);
  replaced `README.md` with a short start page; added a rename tip for an older Lab PC copy.
  168 tests pass in the renamed folder; `check --quick` rows PASS; `COPY_CHECK.sha256` rebuilt (117).
- Decided: ADR-0055 (owner).
- Broke / problem: a `check --quick` run made a `workspace/` folder with one report inside the
  package; removed (it was this session's test output).
- Next: owner copies `bdsl_avatar_lab` and the videos; Lab PC path `~/bdsl_avatar_lab`.
- Later the same session (owner request "remove what not need, make it short"): kept `tests/` (used by
  `./verify.sh` and `bash run_all.sh` step C); `docs/` reduced from 12 to 5 files: new short
  `APP_GUIDE.md` (the app on Ubuntu) and `HOW_IT_WORKS.md` (one page incl. limitations), settings
  table as Appendix G of the manual; the long docs moved to `old_unused_files/docs/`;
  `CHANGES_FROM_MAIN.md` and `COPIED_FROM_MAIN.json` moved to `src/bdsl/` (tests updated). Explained
  `assets/` (MediaPipe model, CC0 avatar) and that the web app has no Windows-only parts. 168 tests
  pass; `COPY_CHECK.sha256` rebuilt (112 files), COPY OK.
- Then (owner: "is command work for linux"): no WSL on this PC, so the README commands were run in
  Git Bash on a fresh test copy: COPY OK, chmod OK, all 15 scripts parse, every launcher stops with
  the ".venv is missing. Run ./setup.sh first." guard before setup, `run_all.sh --status` answers, a
  damaged file is caught. README now starts with "where to type" and gives the copy commands; the
  manual's update box warns that an update also replaces `config/lab_pc.yaml`.

## Session 51 - 2026-12-17 - Lab PC starts from raw videos + FinalSheet2 only; junk folder
- Did: Answered owner questions (no commit yet; why scripts instead of notebooks; nothing trained or
  prepared for the Lab PC here except a 40-video test; why `data/metadata` and `data/research_reference`
  existed). Then, after two question rounds, changed lab_pc so that the Lab PC needs only the raw
  videos and FinalSheet2.xlsx: new `src/labpc/sentences.py` (the November rules ported to Python:
  reproduces all 3,378 November sentences exactly; plus one different sentence per different meaning
  and near-duplicate links) with `sentence_rewrites.json`; new `src/labpc/inputs.py` (first
  preparation step "inputs", writes `inputs/` in the workspace); `config/prior_exposure.yaml` (485
  earlier-used videos never in test); split made on the Lab PC (`split_policy: recompute`); engineering
  subset chosen without reference files; checks for FinalSheet2 and for the sentence fingerprint;
  export includes `inputs/`. Moved to `lab_pc/junk_lab_pc/` (owner's choice, nothing deleted): `Keggel 400`,
  `KAGGLE_400_REFERENCE.md`, `UBUNTU_GUIDE.md`, `LAB_PC_EXECUTION_GUIDE.md`, lab_pc `CLAUDE.md` and
  `agent/`, the November paired workbook, draft split, review sample and research reference. Their
  unique guide content moved into `MANUAL_SETUP_GUIDE.md` (Appendices E, F) and `TROUBLESHOOTING.md`.
  Copied the lab_pc AI notes to `agent_docs/lab_pc_build_history/agent_notes_2026-12-16/`. Rebuilt
  `lab_pc/COPY_CHECK.sha256` (117 files, junk excluded).
- Decided: ADR-0054 (owner): FinalSheet2 `Names` is the real meaning; dataset = raw videos +
  FinalSheet2; all preprocessing on the Lab PC; generated input sentences need not follow November;
  fresh split; junk folder. Kept by default and explained: the earlier-experiment test exclusion.
- Broke / problem: none. A misread first: the owner's "for each video each Bangla meaning will be
  provide" meant FinalSheet2 already gives the meaning, not new human writing; corrected by asking.
- Deferred: everything on the Lab PC. Nothing committed (owner said "Not now" to the earlier commit question).
- Next: owner copies the new `lab_pc` (without `junk_lab_pc` if desired) and the videos, then follows
  `docs/MANUAL_SETUP_GUIDE.md`.

## Session 50 - 2026-12-16 - Complete local Lab PC workflow; G27-G29 answered
- Did: Inspected `lab_pc/Keggel 400/` (kaggle400 run 1; byte-identical to its hash list) and the
  whole `lab_pc` package against the owner's requirements. Fixed a first-run bug (video names are
  the Index numbers 0-332 and 784-5460, not 0-5009). Added: spreadsheet SHA-256 check; a second
  final-test record in the home folder; the app's Study results section (`/api/results`, figures);
  `./export_results.sh`; `docs/MANUAL_SETUP_GUIDE.md` (17 steps), `docs/OFFICIAL_RESULTS_AND_FINAL_TEST.md`,
  `docs/KAGGLE_400_REFERENCE.md`, data-folder READMEs; updated guides and agent notes. Regenerated
  `lab_pc/COPY_CHECK.sha256`.
- Decided: ADR-0053 (owner): Lab PC = official platform for training, evaluation, the one final test
  and results (protocol unchanged); videos into `lab_pc/data/raw_videos`; manual guide saved.
  Agent choices LPD-17 to LPD-19 under ADR-0051.
- Broke / problem: found and fixed during the browser check: learning-curve figures with `+` in the
  name returned 404. No other failure. 156 tests pass.
- Deferred: everything on the Lab PC (setup, GPU, full preparation, training, evaluation, final test).
  Nothing committed.
- Next: owner copies `lab_pc` and the videos, then follows `docs/MANUAL_SETUP_GUIDE.md` (or `bash run_all.sh`).

## Session 49 - 2026-12-15 - Lab PC package committed and pushed
- Did: Committed 140 source, test, documentation and verification files as `2e229659ac43eab68f5871d953cbf0f5bcb96136` and pushed to `origin/main`; verified the remote ref matches local HEAD. Credential-pattern and staged whitespace checks passed.
- Decided: Per owner choice, `lab_pc/COPY_CHECK.sha256` stays local because it lists names and hashes of Git-ignored metadata and model assets. Those local-only assets remain uncommitted.
- Broke / problem: No Git error. No tests were run in this Git-only step.
- Deferred: Lab PC copy and execution remain for the owner; Ubuntu/GPU work is not verified here.
- Next: Owner copies the local `lab_pc/` folder (including its local checksum file and assets) to the Lab PC and follows the current handoff.

## Session 48 - 2026-12-15 - Session close
- Did: Explained in chat what each step of `bash run_all.sh` does, what I understood the owner wants
  (copy only the code; no output can come back; start, run, open the UI; professional UI; no Windows
  mentions in lab_pc; MediaPipe 0.10.35; ask when unclear), and the full manual route (copy, check
  system, set `video_dir`, `bash setup.sh`, `./verify.sh`, subset trial, `./prepare_dataset.sh
  --background --workers 12`, `./train.sh --check`, two training jobs `--gpu 1` / `--gpu 0`,
  `./evaluate.sh`, `./run_ui.sh`, backup, freeze/final only by decision). No code changed after Session 47.
- Decided: nothing new (ADR-0051 and ADR-0052 already recorded).
- Broke / problem: none.
- Deferred: whether to save the manual steps as `lab_pc/docs/MANUAL_STEPS.md` (G29). Everything on
  the Lab PC. Kaggle repair/V2 still paused, NOT_RUN. Nothing committed.
- Next: owner copies the new `lab_pc` to `~/lab_pc` and runs `bash run_all.sh` (or the manual steps),
  then `./run_ui.sh`.

## Session 47 - 2026-12-15 - One-command Lab PC run, professional UI, Lab-PC-only folder
- Did: Asked the owner four questions and followed the answers (ADR-0052). Built `lab_pc/run_all.sh`
  and `src/labpc/pipeline.py`: setup (`setup.sh --yes --no-check`), automatic search for the
  0-5009.mp4 folder (saved in config), environment check and tests, then a background run
  (preparation, GPU check, training on both GPUs with Progressive alone on one card, validation
  report), resumable, `--status`/`--stop`/`--foreground`, sleep inhibited while running, never
  freeze/final. Redesigned the app (top bar with status pill, cards with chips, progress bars,
  loading state, Details panel, short messages). Removed Windows mentions from the lab_pc guide,
  notes, settings and report text; renamed `data/reference_windows` to `data/research_reference`;
  moved the build evidence and copied the old notes to `agent_docs/lab_pc_build_history/`.
  Rewrote `lab_pc/docs/LAB_PC_EXECUTION_GUIDE.md` around the one command.
- Found and fixed: `config/lab_pc.yaml` would still have pointed at the old reference folder after the
  rename; the library install step no longer stops setup when sudo is unavailable.
- Verified (this PC, CPU, no GPU): 142 tests passed (8 new for the one-command run); a real
  `labpc run-all` on the prepared subset skipped preparation, started the real GPU check and stopped
  with a clear message (no GPU here); new UI checked in the browser (empty, generating, results,
  English input, demo). `COPY_CHECK.sha256`: 130 files + itself, COPY OK.
- MediaPipe: kept 0.10.35 (owner: "use stable version"). PyPI shows 1.0.0-1.4.0 (newest 1.4.0,
  2026-12-11), untested with this code; 0.10.35 has a manylinux_2_28_x86_64 wheel (works on 24.04).
- Next: owner copies the new `lab_pc` (131 files) to `~/lab_pc` and runs `bash run_all.sh`; later `./run_ui.sh`.

## Session 46 - 2026-12-15 - Lab PC audit against the real Lab PC; two-GPU and storage fixes
- Did: Read the project memory, lab_pc notes and code; compared them with the owner's Lab PC output
  (Ubuntu 24.04.5, 2x RTX 3090, driver 580.196.07, i9-14900K, 62 GiB, `/` 115 GB free, 2.7 TB drive
  at /media/dhrubo/df, no uv, no nvcc). Made safe app-side fixes in `lab_pc/`: GPU choice before
  PyTorch starts (`src/labpc/gpu.py`, `hardware.gpu`, `--gpu`), per-model training locks and a
  registry file lock (two jobs on two GPUs), storage and multi-GPU rows in the environment check,
  GPU numbers and storage in `check_system.sh`, `libportaudio2`, no text-mode browser over SSH, a
  separate process file per background job. Wrote `lab_pc/docs/LAB_PC_EXECUTION_GUIDE.md` (15 parts)
  and updated the lab_pc docs and agent notes. Regenerated `lab_pc/COPY_CHECK.sha256` (131 files + itself).
- Decided (owner): ADR-0051 (audit and safe fixes authorised, with limits). Agent choices LPD-11
  (one GPU per process), LPD-12 (optional two jobs), LPD-13 (storage layout) are not owner decisions.
- Broke / problem: none open. Found and fixed before any Lab PC run: GPU 0 (the desktop card) would
  have been used; a run started with two visible GPUs could not resume with one; two jobs could lose
  registry rows (shown: 32 of 75 rows kept without the lock, 75 of 75 with it).
- Verified (Windows, CPU): 132 tests passed (112 old + 20 new); 40-video subset preparation PASS
  (1.8 min MediaPipe, 4 processes, identical to the Windows features); 3-epoch test models; app in the
  browser (demo, model panels, reference avatar + video, English refused). No GPU or Ubuntu run.
- Deferred: everything on the Lab PC. Kaggle repair/V2 still paused, NOT_RUN. Nothing committed.
- Next: owner copies the new `lab_pc/` to USB; at the Lab PC: COPY OK, `bash scripts/check_system.sh`,
  find the video folder and the big drive's file system (guide Part 4), then `bash setup.sh`.

## Session 45 - 2026-12-14 - Lab PC folder built; guided Lab PC execution started
- Did: Built `lab_pc/`, a self-contained copy of the pipeline for the owner's Ubuntu Lab PC
  (RTX 3090, Core i9): MediaPipe preparation, training of Model A and the three motion families,
  evaluation, and a local VRM avatar app on Python's built-in server. Added short pointers in
  current_task, changelog and codebase_map (owner approved). Then started guided execution:
  roadmap Phases 0-15, time estimates, risks and a preparation checklist; taught Phases 0 and 1;
  added `lab_pc/COPY_CHECK.sha256` so the USB copy can be checked on Ubuntu; showed where the
  preparation and training code lives. Phase tracker: `lab_pc/agent/LAB_PC_EXECUTION.md`.
- Decided (owner): ADR-0049 (Lab PC track and its requirements) and ADR-0050 (plain English only;
  the root CLAUDE.md Banglish line was changed to plain English on the owner's go).
  The implementation choices LPD-02 to LPD-10 in `lab_pc/agent/DECISIONS.md` are agent choices,
  not owner decisions.
- Broke / problem: Nothing open. Bugs found by the checks during the build (for example empty
  subset tables, unstable manifest column order, CRLF line endings in copied files) were fixed
  before the final test run. Official sources show PyTorch 2.14.1 has no cu128 Linux wheel, so the
  Ubuntu guide's PyTorch table was corrected (driver 580+: CUDA 13.0 build; 525-579: cu126).
  RTX 3090 support in the CUDA 13 build is expected but not proven (`lab_pc` KI-02).
- Deferred: Everything on Ubuntu and the GPU: setup, full MediaPipe preparation, training,
  evaluation, the app with trained models. Kaggle repair/V2 stays paused and NOT_RUN. Main project
  code unchanged; nothing committed (`lab_pc/` is untracked).
- Next: Owner copies `lab_pc/` to a USB drive (Phase 0). At the Lab PC: copy it to `~/lab_pc`, run
  the COPY_CHECK command and send the outputs plus the lab admin answers (Phase 1).

## Session 44 - 2026-11-30 - All visible pending files published
- Did: Committed the remaining 169 visible files as `9918b78` and pushed to `origin/main`.
  Verified the remote ref equals local HEAD. Owner confirmed public release of report contributors'
  names/IDs and the bundled Times fonts/report materials.
- Decided: The latest "commit everything" direction supersedes the earlier report exclusion. No new
  research or model decision was made. Ignored work/data/model assets remain excluded by repo policy.
- Broke / problem: No commit/push error. Credential checks passed; the decoded 142-entry source
  snapshot had no secret-file names or credential-pattern matches. No runtime tests were run.
- Deferred: Kaggle repair/V2 execution remains NOT_RUN. The CSE499 folder was absent from the
  current workspace, so it was not part of this commit.
- Next: Follow the owner's next instruction; if Kaggle is selected, inspect actual inputs/outputs
  before preflight.

## Session 43 - 2026-11-30 - Scoped full-study commit pushed
- Did: Committed 139 staged project files as `fcd649f` and pushed to `origin/main`.
  Verified the remote branch points to the same commit. Staged whitespace and credential-pattern
  checks passed; no runtime suite was run for this Git-only follow-up.
- Decided: Excluded the CSE498R report bundle per owner selection, plus the unrelated CSE499 report,
  private Kaggle recovery input, workspace AGENTS.md and generated report captures.
- Broke / problem: None observed in commit/push. Other intentionally excluded local files remain
  untracked and unchanged.
- Deferred: Kaggle transport-repair/V2 execution remains NOT_RUN; follow the owner's next direction.
- Next: Read current_task.md and wait for the next owner-selected task; if Kaggle is selected,
  inspect actual inputs/outputs before the preflight.

## Session 42 - 2026-11-30 - Pause with transport repair and V2 still unrun
- Did: Updated current task, milestone/progress, code map, open questions, implementation status
  and check ledger for the owner's requested end-of-session handoff. Located both kits and read
  the V2 README/verification record; the older active handoff had not recorded V2.
- Decided: Owner wants to stop here. Both `KAGGLE_TRANSPORT_REPAIR_20261129` and
  `KAGGLE_READY_V2_20261129` remain NOT_RUN on Kaggle. Next session can resume them or do
  another owner-selected task. No new architecture/model/dataset decision or research ADR.
- Broke / problem: Original Kaggle source-archive transport failure remains unresolved remotely;
  current GPU/runtime/input-attachment state was not inspected. No new runtime failure observed.
- Deferred: Actual repaired/V2 preflight, training, evaluation, returned results and full-study
  avatar comparison. Prior local preparation PASS and saved local kit checks are historical evidence,
  not new cloud acceptance. No code, data, package, installation, upload or Git mutation performed.
- Next: Read the 2026-11-30 authoritative block in current_task.md and follow the owner's next
  instruction. If Kaggle is selected, inspect V2 instructions and actual remote output/inputs first.

## Session 41 - 2026-11-29 - Repair exact pinned source transport on Kaggle
- Owner bootstrap fails source_snapshot.zip transport check. Local source bytes, receipt and full
  upload ZIP rechecked PASS. Actual mounted missing/size/hash condition remains unidentified.
- Built code-only supplement and ten notebook wrappers; exact original archive decoded with
  original size/SHA pin, declared payload working copy, unchanged transport/package verification.
  No feature extraction/model/split/source-code change, original immutable release retained.
- Verified 14 transport regressions and ten JSON/code compilations PASS; nbformat unavailable,
  no package installation. Code-only kit saved for direct download; actual cloud execution pending.
- Next: owner attaches original features plus private code recovery input, imports patched 00.
  Detailed ledger inspection_logs/2026-11-29_kaggle_transport_repair.md. No new research ADR.

## Session 40 - 2026-11-29 21:09 - Reversible cleanup inside work
- Owner authorized moving unneeded work files to junk for later deletion (ADR-0048). Suggested
  private Kaggle title: BdSL Full V1 Derived Features; no cloud account action performed.
- Moved 1,554 files / 90,207,488 bytes in 237 groups, zero deletions. All moved content hashes PASS;
  actual Kaggle package 3,491 payload hashes and eight protected-file checks PASS.
- Retained dataset/pairing provenance, reports/logs, latest actual package/upload/source ZIPs,
  foundations, registry and report builders/templates. Five unreadable pytest_tmp folders left.
- Added folder/junk guides, exact move records and optional restore helper. Full ledger:
  inspection_logs/2026-11-29_work_cleanup.md. Next remains private upload and preflight notebook 00.

## Session 39 - 2026-11-29 13:24 - Full local preparation and package verified
- Actual owner operator finished ResumeAndPackage PASS: 3,456 unique targets, QC, frozen data,
  train-only preprocessing, package and independent verify-package. All four protected hashes unchanged.
- Built a local single-file upload ZIP from the immutable verified package and checked every archived
  payload plus UPLOAD_MANIFEST SHA-256; PASS. No original package file edited or cloud upload performed.
- Next: owner private Kaggle upload and notebook 00 preflight, then actual model training/evaluation.
  No new training/checkpoint/final-test score/avatar output is implied by package readiness.

## Session 38 - 2026-11-29 - Discover older live operator and fix false stopped indication
- Found: 08:41 job FAIL/WinError 32 but 08:37 PID 11216 still extracting; complete counts increase.
  Earlier PID-only launcher receipt and newest-folder monitor missed that older concurrent job.
- Fixed: shared process-birth-validated operator discovery, live selection then most recent report,
  duplicate guards on both launch routes, exclusive OS execution lock, qualified package completion.
- Verified: seven PowerShell regression scenarios PASS, real duplicate launch rejected, all 1,326
  audited saved features PASS. Active run preserved; four extractor source identities unchanged.
- Pending: let the older run complete extraction/QC/freeze/preprocess/package. No new model score.
  Details: inspection_logs/2026-11-29_monitor_duplicate_fix.md. No new ADR or design choice.

## Session 37 - 2026-11-29 - Owner resume confirmed and standalone operating handoff
- Verified: actual PID 5072 running extract_full; features increasing; resumed 310 tests PASS in
  53.55 seconds. Existing job preserved. No new extractor/model code or final test execution.
- Added: read-only watch helper with best-effort beep; actual once and parser PASS. English owner
  Word guide plus 11-page PDF covering all operating and recovery steps, and refreshed source ZIP.
- Checked: guide command syntax, DOCX construction, archive payload hashes; all PDF pages inspected.
  Native Word preview unavailable (80070520), canonical renderer lacks bundled LibreOffice.
- Delivery: three files saved with durable download identities; prepared helper reported capability
  unavailable before transfer, then ordered direct create batch succeeded and identities applied.
- Pending: existing extraction/QC/preprocess/package; user Kaggle upload/training/results and actual
  avatar comparison. Detailed command/result ledger: inspection_logs/2026-11-29_owner_runbook.md.

## Session 36 - 2026-11-29 morning - Recover reboot-interrupted full extraction
- Did: Inspected requested operator/full_v1 folders and redacted relevant Windows reboot evidence.
  Found 310-test PASS, full manifest/split complete, 1,103 saved features and interrupted extraction.
- Verified: All 1,103 features independently audit PASS; source fingerprints unchanged; copied-fixture
  corruption tests PASS. Original data/locks unchanged; no training/final evaluation occurred.
- Implemented: ResumeAndPackage skips finished steps, preserves timing, audits/reuses features;
  hidden background launcher, live status, read-only monitor and temporary scoped idle-sleep request.
- Limits: New helpers parse/dry-run/audit tested; actual resumed job not started. Agent Python denied.
  Underlying unclean reboot cause UNKNOWN. Full freeze/package/model results remain incomplete.
- Next: Owner runs start_full_v1_background.ps1; monitor status_full_v1.ps1 until real PASS/package.

## Session 35 - 2026-11-29 - Full P00-P16 scope; fix actual manifest failure
- Did: Delivered complete P16 guide/notebooks, then applied the owner's clarification to all remaining
  P00-P16 work. Found newer owner Prepare: 304 tests PASS, P02 actual adapter PASS, manifest FAIL.
- Fixed in source: Bounded Win32 replacement retries preserving old bytes; batched cache checkpoints;
  six new regressions; one-action PrepareAndPackage. New Python patch/tests NOT_RUN on agent.
- Measured: 1,342 resumable cache records; original/paired/old-lock hashes unchanged. No complete
  features/package/training/current final results. Exact external replacement-denial cause UNKNOWN.
- Decided: No new design/ADR; existing bulk authorisation applies. No repeat per-part go.
- Next: Owner normal terminal runs PrepareAndPackage; inspect actual recovery and package evidence.

## Session 34 - 2026-11-29 - Accept actual owner verification; advance to preparation
- Did: Read saved owner report/pytest/notebook logs. MEASURED 304 passed in 51.35s; Python, CLI,
  ten notebook schema/cell-compilation checks PASS. Cells were compiled, not executed.
- Verified: Four protected hashes unchanged; 130 source/config/helper/viewer/notebook files match
  the delivered source ZIP. Saved acceptance receipt and engineering registry row (eight rows total).
- Decided: No new design decision or ADR. Existing ADR-0047 authorises the pending preparation.
- Problem: Agent Python remains permission-denied; normal owner terminal has measured working Python.
- Pending: Full features/QC/freeze/preprocess, package, Kaggle runs/metrics/videos and actual review.
- Next: Owner runs tools/run_full_v1.ps1 -Action Prepare; inspect its real logs before packaging.

## Session 33 - 2026-11-28 - Full-study source, notebooks and operator handoff
- Did: Continued the interrupted P02-P13 batch; implemented remaining CLI/freeze/final/reference/
  common VRM recording plus optional UI and strict feature-only package/return transport; wrote ten
  operational notebooks and the PC/Kaggle/resume/demo guide. Added synthetic engineering regressions.
- Decided: Owner asked to retry access and finish all parts; ADR-0047 extends implementation through P16.
- Measured: Ten notebook JSON files valid; both viewer JS syntax checks PASS; five native checks PASS;
  Git diff whitespace exit zero; four protected original/paired/legacy-lock hashes unchanged.
- Problem: Agent Python launch denied. Operator Verify FAIL at launch; no current pytest, notebook
  cell execution, full extraction/training/test scoring, actual feature package or browser playback.
- Deferred by actual runtime: Complete extraction, measured models/metrics/videos and actual Kaggle
  preflight. No install/download/upload/commit/push or human-review outcome invented.
- Next: Owner runs tools/run_full_v1.ps1 -Action Verify; repair real failures then Prepare and Package.

> The running memory of the project. **Newest entry at the top.** One short entry per session.
>
> Template for each entry:
> ```
> ## Session N — YYYY-MM-DD — <short title>
> - Did: <what we actually did or changed>
> - Decided: <any decision; also add it to decisions.md>
> - Broke / problem: <anything that failed or is fragile>
> - Deferred: <what we chose NOT to do yet, and why>
> - Next: <the one thing to do next — also update current_task.md>
> ```

---

## Session 32 - 2026-11-28 - Resolve Git stderr false failure; complete P01 checks
- Did: Inspected owner saved run: MEASURED 266 pytest tests passed in 44.72s, Python/imports/
  snapshot PASS. Original wrapper stopped on Git CRLF stderr warning; independent Git exit was 0.
- Fixed/tested: Added native-result capture and exit-code handling for the Git step; five PS/native
  regressions PASS, preserving true nonzero/launch/whitespace failures. First helper test exposed
  a local LASTEXITCODE shadow; corrected scope, rerun passed. No Python code changed this step.
- Evidence: Original FAIL verification JSON preserved. Fresh 100-source-payload archive verified;
  completion_20261128/completion.json records cumulative PASS, with full wrapper replay NOT_RUN.
  Owner tested Python files/configs unchanged; protected workbook/old-lock hashes unchanged.
- Decided: No new design/ADR. P01 acceptance follows its approved checks; P02 still needs its go.
- Deferred: P02/data/features/models/full notebooks/package; all dependency/cloud/Git mutations.
- Next: Report P01 completion and request P02 go for the paired-source adapter/validation export.

## Session 31 - 2026-11-28 - Fix empty-B1 logger after owner suite result
- Did: Read saved owner verification/pytest logs: MEASURED Python/imports PASS, 265 passed and
  one failed in 50.82s. Located KeyError at the one-clip B1-empty summary/logging boundary.
- Fixed: Empty B1 summary retains error keys as NaN, zero availability/coverage and no fake motion;
  logger prints unavailable and coverage. Existing one-clip integration test and P01 regression
  assertions strengthened. No change to safe-candidate exclusions or saved research scores.
- Decided: No new design decision; current P01 approval covers the correction.
- Broke / problem: Post-fix focused attempt failed before Python starts in the assistant runtime.
  Owner run demonstrates its normal PC environment works; post-fix test outcome remains UNKNOWN.
  An initial tracking patch missed wrapped context; corrected patch succeeded.
- Deferred: Acceptance until owner rerun; P02/later implementation and external/dependency/Git actions.
- Next: Rerun tools/verify_p01.ps1 on the owner PC and inspect actual verification/logs. Earlier
  v2 archive remains a pre-fix historical snapshot; use updated repository files for the rerun.

## Session 30 - 2026-11-28 - Plan accepted; P01 foundations implemented, runtime incomplete
- Did: Owner supplied go after the Kaggle explanation and plan/P01 prompt. Implemented LF/binary
  attributes, current-source snapshot/hash helpers and CLI, per-seed preserving registry/status
  checks, Names-source nonblocking policy API, safe B1 empty-pool coverage and final-state hash order.
  Added focused Python regressions, local verification helper, state ignores and command report.
- Decided: ADR-0045 approves proposal 06 and P01 only; later step/action gates remain. No plan
  reapproval needed for current P01 correction/verification. Original source/historical results preserved.
- Broke / problem: Existing Python/uv trampoline permission failures prevented imports/pytest. Default
  uv cache failed first; ignored cache did not fix interpreter launch. Runtime locator/managed Node
  failed; native PowerShell/Node available. Existing suite attempt failed before pytest execution.
- Verification: PowerShell syntax and git whitespace checks PASS; protected workbook/locks unchanged.
  Created PowerShell/.NET source review snapshot: MEASURED 98 source files, payload hashes verified,
  dirty=true honestly recorded. Python snapshot command/tests remain NOT_RUN, not PASS.
- Deferred: P01 runtime acceptance; P02 data adapter and later features/models/notebooks/package;
  all installs, model/data downloads, uploads, video copies and Git mutations.
- Next: Deliver source/review files and exact owner-PC verification command. Inspect actual logs and
  resolve P01 failures under existing go; only then request the next implementation step.

## Session 29 - 2026-11-28 - Original front structure and actual VRM report outputs
- Did: Owner requested another report rebuild with exact cover/approval/declaration alignment,
  genuine output screenshots under versions and at least 65 pages (previous maximum 70 retained).
  Re-read the latest supplied template and retrieved its exact bytes. SHA-256 matches the local
  original: 3fa0d0ecf193001279890d9275496547ae50dc61abf9a9a8b2cfcbfd4825b774.
  Reconstructed the original front paragraph sequence including blank lines, centred signature
  blocks and justified declaration. Author names/IDs now share common aligned columns.
- Outputs: Loaded five existing frozen k400 test motion exports through the original VRM renderer;
  saved 15 actual unmirrored canvas captures under versions/report_captures/2026-11-28/. Five
  report plates pair a real VRM render with the same frame of the original skeleton/reference video.
  Added one temporal comparison, a separately labelled current rig-diagnostic table and analysis.
  Final PDF: 68 pages, 22 figures, 19 tables, 17 references. Full Overleaf folder/ZIP rebuilt.
- Verification: All 68 PDF pages rendered and inspected; no missing refs/cites/inputs, unbalanced
  TeX braces/environments or out-of-margin text. All 15 captures and source motion hashes match.
  Original result scores were not recomputed. Archive CRC and all manifest hashes PASS.
- Broke / problem: Existing viewer first failed on HTTP 304. A report-only localhost server disables
  conditional caching; original project viewer/code remains unchanged. Native Word app approval
  timed out. Built-in TeX compiler unavailable; no offline bundle. Cross-renderer pixel identity
  and successful XeLaTeX compilation are not claimed. An unrendered native companion is internal,
  excluded from the requested PDF/LaTeX deliverables. Corrected previously unfilled native tabbed
  author placeholders while checking the source template.
- Decided: Report/rendering work directly authorized, including model execution if needed. Existing
  saved motions sufficed; no training, new ML prediction or final-test scoring was run. Rendering
  round-trip diagnostics are current engineering checks, separate from frozen ML results.
- Deferred: All proposal 06/P01 gates, dataset/model changes and external dataset/Git actions.
- Next: Deliver revised PDF/ZIP and retain actual captures. Do not infer implementation approval.

## Session 28 - 2026-11-28 - Original-template report revision, 65 pages
- Did: Owner required the exact original CSE498R template format, real output images and 60-70
  pages. Inspected the original DOCX OOXML and report-related project output inventory. Revised
  CSE498R_LaTeX_project to five chapters, 21 figures, 18 tables, 17 references and a verified
  65-page PDF. Included eight untouched experiment plots, five saved-video frame plates and two
  preparation previews with source/image hashes. The editable DOCX retains all 53 original style
  definitions, defaults and page geometry. No new appendices or abbreviations page were added.
- Decided: Formatting/length revision directly authorized by the owner; no new model decision.
  Retained the source template's literal Chapter 5 subsection labels 8.1-8.3. Actual output images
  are distinguished from diagrams and preparation screenshots; saved skeletons are not VRM captures.
- Broke / problem: Built-in TeX compiler request failed; offline TeX bundle unavailable. Word
  COM export failed (80070520). PDF is separately typeset with measured template settings; exact
  Word/TeX/PDF rendering identity is not claimed. Initial missing xcolor, inherited placeholder
  colors, signature styling and a dangling appendix reference were corrected. fontTools was absent;
  the installed ReportLab font parser performed the glyph check without an installation.
- Verification: 60-70 page requirement PASS; all 65 pages rendered and reviewed; zero missing
  inputs/refs/citations, unbalanced TeX environments/braces or out-of-margin text. Image hashes,
  DOCX style/default/geometry equality, ZIP CRC and all manifest payload hashes PASS. TeX was
  statically audited independently but not compiled successfully. Evidence values checked against
  saved artifacts; no new ML training/inference/final evaluation or project source change.
- Deferred: Full-data implementation, external dataset actions and Git actions remain unchanged.
- Next: Deliver revised PDF/Overleaf ZIP. Earlier proposal 06/P01 approval handoff remains pending;
  report delivery does not authorize that implementation.

## Session 27 - 2026-11-28 - CSE498R report and Overleaf source
- Did: Owner explicitly requested a complete report without clarification questions. Read the
  supplied CSE498R template and CSE499 LaTeX metadata; audited current code, saved k400 results
  and literature analyses. Created CSE498R_LaTeX_project with five chapters, three appendices,
  nine figures, ten tables, 17 references and a 46-page separately typeset PDF.
- Decided: No model/design acceptance or proposal 06 approval. Report production was authorized
  independently. Historical G0 metrics, damping, failed test-access attempt and pending human
  validation are preserved; the prepared synthetic-pair extension is not reported as trained.
- Broke / problem: Local Tectonic could not compile because the offline resource bundle was
  absent; no dependency was installed/downloaded. ReportLab produced the PDF from the same
  manuscript. LaTeX structural checks passed; actual XeLaTeX/Overleaf compilation is unverified.
  Initial report-builder syntax/TOC-page-type errors and one missing equation glyph were fixed.
- Deferred: Full-data implementation, model experiments, external dataset actions and Git actions.
- Next: Deliver report PDF and Overleaf ZIP. Resume the prior proposal 06/P01 approval handoff
  only when the owner requests that implementation; do not treat report delivery as approval.

## Session 26 - 2026-11-28 - Kaggle owner walkthrough before plan approval
- Did: Inspected actual notebook locations and proposal 06 delivery/runtime contracts; created an
  English walkthrough for data preparation, notebook order, saved outputs/resume, return and demo.
- Decided: No new design decision or plan approval. Owner requests explanation before approval.
- Broke / problem: rg unavailable; used native PowerShell. Historical kaggle/notebooks path absent;
  actual older notebooks found in versions/k400/notebooks. One tracking patch failed atomically;
  readback confirmed unchanged files and targeted correction succeeded. Direct official docs had
  no readable body; official-domain search provided input/private-dataset/saved-run explanations.
- Deferred: Full_v1 notebooks/package implementation and all model/dependency/cloud/Git actions.
- Next: Explain in Banglish, then request one plan/P01 approval as the owner explicitly asked.

## Session 25 - 2026-11-28 - Full consolidated plan supplied now
- Did: Drafted complete proposal 06 on the owner's request for everything together, including all
  part contracts, current/proposed commands, models, evaluation, Kaggle workflow and risks/timeline.
- Decided: ADR-0044 replaces further serial questions with one consolidated plan review. Optional
  defaults/settings are proposals, not new accepted architecture decisions.
- Broke / problem: Initial tracking patch missed a wrapped line; readback confirmed no partial
  changes, targeted patches succeeded. Gradio direct guide fetch failed; official repo/search used.
- Deferred: All new model/data/runtime work, actual review, dependencies and external actions.
- Next: One owner plan review; after approval/P01 go implement only that step with real checks.

## Session 24 - 2026-11-28 - Owner-only private package scope accepted
- Did: Recorded package contents/audience choice; inspected existing text/gloss input routing and
  primary direct-versus-stacked model reference; updated Phase 2 discussion/tracking.
- Decided: ADR-0043: private owner-only derived feature/text/metadata/code package. No actual
  upload, sharing/access change or package verification is claimed.
- Broke / problem: None in this inspection/documentation step. Extra ablation runtime UNKNOWN.
- Deferred: Model/data/code implementation, training, package export/upload and actual human review.
- Next: Choose optional direct-input ablation scope; recommend main route/core comparison only,
  alternative adds Model-B-only direct-input training with three seeds. Optional UI follows.

## Session 23 - 2026-11-28 - BdSL reviewer availability reported
- Did: Recorded owner availability answer; inspected feature-schema/privacy source for the next
  concrete private Kaggle contents/audience discussion; updated tracking and Phase 2 record.
- Decided: ADR-0042 records an available BdSL-competent reviewer, OWNER-REPORTED. No completed
  review, verified qualification, reviewer identity or model result is claimed.
- Broke / problem: Two ledger-format patches missed context/hunk order; readback and a targeted
  ordered correction succeeded. No source/data failure; actual package not built/audited.
- Deferred: Review itself/protocol, code/data implementation, training, proposal 06 and external actions.
- Next: Clarify planned feature/text/code categories and owner-only versus approved-team private
  package access, with any restrictions; actual upload remains a later concrete-package approval.

## Session 22 - 2026-11-28 - Complete-sequence strategy accepted
- Did: Recorded owner length-handling choice; updated Phase 2 discussion/tracking and next question.
- Decided: ADR-0041: complete sentence/video pairings, length-aware batching/masks and smaller
  batches for long clips; no arbitrary cuts or silent truncation. Exact settings remain later work.
- Broke / problem: None in this documentation step. Full-data runtime/memory still UNKNOWN.
- Deferred: All code/data/model/render implementation, training, proposal 06 and dependency/Git actions.
- Next: Ask actual BdSL-review versus Bangla-text-review availability; no review is claimed and
  missing reviewers do not block other authorised engineering.

## Session 21 - 2026-11-28 - Avatar output accepted; long-sequence discussion
- Did: Recorded rendering choice, inspected actual caps/batching and audited saved manifest durations.
  Updated Phase 2 record/tracking with full-sequence versus aligned-segmentation recommendation.
- Decided: ADR-0040 confirms VRM avatar/common model-panel settings, real reference and skeleton debug.
  No generated-human pipeline or sequence-length policy selected.
- Broke / problem: One functions authoring call had a JavaScript syntax error before any nested tool
  executed; corrected call succeeded. No data/code/runtime test failure or mutation.
- Deferred: All model/data/render implementation, training, proposal 06, dependencies and publication.
- Next: Owner chooses full sentences with length-aware batching (recommended), or a separate aligned
  segmentation task. Full-data runtime/memory and alignment effort UNKNOWN.

## Session 20 - 2026-11-28 - Recommended core model families accepted
- Did: Recorded owner model choice; updated Phase 2 discussion/tracking. Inspected actual viewer/
  skeleton-export source and primary rendering references for the next discussion topic.
- Decided: ADR-0039: Model B + attention BiGRU + compact Progressive Transformer adaptation,
  with B0/B1 additional; Model A separate and three seeds retained. Exact implementation still pending.
- Broke / problem: An initial multi-file documentation patch failed because a wrapped text anchor
  did not match; readback confirmed no partial change, then a targeted patch succeeded. No runtime test.
- Deferred: All model/data/render implementation, training, proposal 06, dependencies and publication.
- Next: Clarify intended rendered video; recommend existing VRM route with fair panels/skeleton and
  real reference. Generative-human pipeline would be a separate owner scope decision, not assumed.

## Session 19 - 2026-11-28 - Kaggle quota recorded; concrete model recommendation
- Did: Read active handoff/history and relevant source/saved runs; checked primary model/docs sources.
  Updated Phase 2 discussion with three-core/four-model options, evidence limits and ESTIMATE quota caps.
- Decided: ADR-0038 records owner-reported 30h available of 30h. No model family selected by owner.
- Broke / problem: Two assumed source/config paths were absent and corrected to models/train_gloss2motion.py
  and configs/base.yaml. Kaggle docs direct text empty; official-domain search supplied session-cap text.
  Current GPU/throughput and full-data training time remain UNKNOWN.
- Deferred: All model/data implementation, training, new evaluation, proposal 06 and dependency/upload/Git actions.
- Next: Owner chooses three core learned models (Model B, attention BiGRU, compact PT adaptation) or
  four with frozen BanglaBERT-small. B0/B1 additional, required seeds retained; options remain proposals.

## Session 18 - 2026-11-28 - One-week window confirmed
- Did: Read active handoff/protocol/history/milestones and relevant discussion/tracking notes;
  recorded the owner's deadline answer and updated Phase 2 discussion/tracking.
- Decided: ADR-0037: owner has one week. ESTIMATE calendar endpoint around 2026-12-05;
  exact institutional due date/cutoff UNKNOWN. No architecture or evaluation shortcut selected.
- Broke / problem: None in this documentation step; training duration and current quota unmeasured.
- Deferred: Model selection/training, proposal 06, datasets and dependency/publication actions.
- Next: Ask current Kaggle GPU availability and remaining quota (G3), one topic, then assess models.

## Session 17 - 2026-11-28 - Model-count recommendation accepted
- Did: Read active handoff/protocol/history/milestones and relevant Phase 2/question/decision notes;
  recorded the owner's recommendation acceptance and updated discussion/tracking.
- Decided: ADR-0036: existing Model B counts within the requested three/four learned motion models;
  B0/B1 remain additional baselines. No remaining architecture or final count selected.
- Broke / problem: None in this documentation step. Current deadline and compute quota UNKNOWN.
- Deferred: Model selection/training, proposal 06, datasets and all dependency/publication actions.
- Next: Ask G6 actual submission/defense deadline, one topic; current Kaggle constraints follow.

## Session 16 - 2026-11-28 - Synthetic paired workbook and Phase 2 update
- Did: Created the owner-requested separate paired workbook/CSVs, duplicate-aware draft split,
  complete near-copy review list, random sample, provenance and independent saved-file verifier.
  Updated PHASE2_DISCUSSION_PLAN.md, rules and tracking. MEASURED: 5,010 rows, 1,548 expanded,
  3,462 same_as_gloss, zero blanks; train/val/test 4,051/583/376. Source/old test-lock hashes unchanged.
- Decided: ADR-0035 records owner B answer and latest no-blank/near-copy rule, superseding earlier
  nonidentical-only and blank-uncertain instructions. Inputs are synthetic; report both types separately.
- Broke / problem: Managed dependency/node tools and venv Python were unusable; used existing bundled
  Node/artifact-tool without installation. Corrected ambiguous tense rewrites conservatively and a
  CSV whitespace-quoting bug found by independent readback; final saved-file checks PASS.
- Deferred: Video/human review, all model integration/training/metrics, unknown shared-segment QC,
  final study freeze, proposal 06, dependencies, uploads and Git publication. No model experiment ran.
- Next: Continue Phase 2 on motion-model comparison scope; deadline and current Kaggle resources
  remain UNKNOWN. See test_log and the exact paired-dataset command ledger for evidence.

## Session 15 - 2026-11-28 - Phase 2 opened; source/gloss topic
- Did: On "Phase 2 go", read the active protocol/handoff/history/milestones and current rule,
  progress/requirements/G24 notes. Opened the first discussion topic and updated tracking.
- Decided: No new dataset/model/evaluation design. FinalSheet2 real-gloss designation remains
  settled; only availability of a distinct paired normal-Bangla source is being asked.
- Broke / problem: None; no runtime code/test executed.
- Deferred: Further topic choices, implementation, proposal 06, dependencies and publication.
- Next: Owner answers whether separate paired Bangla text exists (path/column if available).
  Continue Phase 2 one topic at a time without asking for phase permission again.

## Session 14 - 2026-11-28 - Phase 1 fix-first assessment
- Did: On "Phase 1 go", reviewed active instructions and targeted source/saved-artifact evidence.
  Created PHASE1_FIX_FIRST_2026-11-28.md with thirteen proposed fixes, impact and ESTIMATE/UNKNOWN
  effort; updated tracking, technical open findings and exact inspection command records.
- Decided: No new model/data/evaluation decision. The owner authorised assessment only; ADR-0032
  to ADR-0034 remain authoritative. No new ADR merely for beginning Phase 1.
- Broke / problem: Found an unsafe B1 fallback (historical impact UNKNOWN), inference/token caps,
  global/version registry mismatch, old packager feature exclusion and state-event/hash ordering.
  A whole-document current_task patch failed to match its historical text; a targeted update retained
  history and added the new authoritative handoff instead. No implementation file changed.
- Deferred: All fixes/runtime tests, model discussion/selection, full-data runs, proposal 06,
  dependencies and publication. Compute/review effort remains UNKNOWN where not benchmarked.
- Next: Owner OK for Phase 2; recommended first topic is G24/F02 input-text versus gloss mapping.

## Session 13 - 2026-11-28 - Owner rule amendments and Phase 0 full-dataset inspection
- Did: Inspected the repository, ADRs through 0031, proposals 03/04/05, pilot report, current source and
  saved experiment artifacts. Read FinalSheet2 schema/IDs, matched all video filenames, checked
  manifest/split hashes, main k400 provenance and feature/notebook inventories. Updated rules and
  tracking; created PROGRESS.md, the English workflow requirement record, exact command ledger and
  header-only ignored work/registry.csv. Historical experiment registries/artifacts were retained.
- Decided: Owner-designated FinalSheet2 Names/Index is the real corpus gloss source (ADR-0032);
  inherited blockers no longer gate authorised work while current explicit phase/action approvals
  remain (ADR-0033); full-dataset workflow/language/tracking requirements recorded (ADR-0034).
  No architecture, new split or training schedule selected.
- Broke / problem: Two inspection assumptions used absent directories: k400 features are split by
  train/val/test, not feat_ver; configs are in base/data/env, not configs/model. Both were corrected
  by inspection. No runtime test result is claimed. Several older docs are stale or have corrupted text.
- Deferred: All implementation, full runtime tests, model feasibility discussion, proposal 06,
  dependency/model actions, uploads and Git publication. Expert evaluation remains missing evidence,
  not an administrative prerequisite.
- Next: Owner instructs continuation to Phase 1; present fix-first list with evidence/impact/proposed
  fix/time, then wait before Phase 2.

## Session 12 - 2026-11-28 - Project status review
- Did: Read the current handoffs, recent history, milestone board, open-question titles, version/run guides and recorded test evidence. Confirmed the pilot50/k400 validation demo logs and k400 results/notes files exist; summarized the completed experiment and remaining validation work for the owner.
- Decided: No new design or implementation decision.
- Broke / problem: No new runtime result; the recorded 238-pass suite was run before cleanup.
- Deferred: Python/tests/demos, real gloss review, expert validation, model improvements, larger experiments and final paper work.
- Next: Owner runs `uv run pytest -q` in the existing offline/no-sync environment per `versions/RUN_AND_SHOW.md`, shares the full output, then chooses the next research task.

## Session 11 (continued) - 2026-11-11 - Canonical version layout published
- Did: The owner approved a scoped commit/push. Added selective ignore rules for local version data, features, checkpoints, run/demo state, shared indexes/model assets, and updated the current layout/publishing docs. Committed the reviewed source, tests, notebooks, docs, safe aggregate summaries, and path migration as `bf24f6f`; pushed to `origin/main`. Protected artifacts were excluded; workspace `AGENTS.md` remains untracked.
- Decided: The approved public scope does not include raw videos, derived feature files, checkpoints, model assets, full dataset indexes, or private run/demo state.
- Broke / problem: No post-cleanup test run was performed; the owner-reported 238-pass suite predates cleanup.
- Deferred: Post-cleanup pytest remains an owner-PC check.
- Next: The owner runs `uv run pytest -q` in the existing offline environment, then chooses the next project task.

## Session 10 — 2026-10-24 — kaggle400 commits pushed
- Did:
  - The owner asked to commit and push. Published `933e903` and `b705768` to the public GitHub repository
    after checking the outgoing paths against the project's exclusions.
  - Committed the project-memory updates for the kaggle400 run, G20, and the next-step status.
- Decided: G20 answered by the owner's explicit request to push; no new research or model decision.
- Broke / problem: None.
- Deferred: The owner chooses the next work item; no experiment or model change was started.
- Next: Ask the owner which work item to take next; see the options in `current_task.md`.

## Session 9 (part 2) — 2026-10-23 — run-1 results committed locally (`b705768`) + 2-page run-1 report
- Did:
  - The owner ran the commit block on the desktop: **210 tests passed** (50.27 s); the forbidden-file check
    found nothing (no `.pt/.pth/.ckpt/.npz/.mp4/.zip`, `motion_real`, `motion_B1`, `mediapipe_route`,
    `kaggle.json`); **162 files** committed as **`b705768`** ("kaggle400 run 1: Kaggle results, notebook-07
    safety stop, notes"); `git status --short` empty; **not pushed** (`origin/main` = `acb711c`).
  - Wrote the 2-page run-1 report as a Claude Doc in the owner's claude.ai account: "kaggle400 Run 1 —
    Bangla Text to BdSL Avatar: Experiment Report" (main findings · what we did · test results table · what
    the skeleton videos show · what it means · how to improve it (proposals) · where each output comes
    from). Numbers taken from `test_log.md` / `RUN1_NOTES.md`; the folders it names were checked on the desktop.
    Not in the repo.
- Decided: Nothing new (the local commit and "no push" are ADR-0029).
- Broke / problem: Nothing failed. Git warned "LF will be replaced by CRLF" for every new text file
  (`core.autocrlf`, G12) — expected.
- Deferred: push (new question G20); paper write-up; improvement proposals (report section 6, not decided);
  G16, G18.
- Next: the owner reads the report and answers G20 (push or keep local) and picks the next work item.

## Session 9 — 2026-10-23 — kaggle400 on Kaggle: upload, notebooks 00–09, final test, results downloaded
- Did: Owner did everything on Kaggle, step by step; the AI checked each result and recorded it (test_log):
  - C1 account + phone verified; C2 limits recorded (G3: T4 x2, 30 GPU h/week, 12 h per run; disk 20.9 GB
    measured by notebook 00); C3/C4 PRIVATE dataset `bdsl-k400` Version 1 (535 files, 5.94 GB, unzipped — G17).
  - Notebooks 00–09 all PASS (Python 3.13, MediaPipe main route; 01 upload 532/532 identical + 10/10 split
    checks; 02 400/400 clips in 56.8 min, feat_ver = pilot; 03 glosses identical; 04–06 trained on T4;
    07 Version 2 froze 04/05/06 and ran the single TEST evaluation; 08 12 tables + 8 figures; 09 avatar export).
  - Outputs downloaded through a helper zip notebook, verified (2,447/2,448; STATE.json mismatch explained and
    proven harmless), small results copied into `kaggle/outputs/` + `kaggle/processed/qc/`, privacy scan
    (only `env/mediapipe_route.json` holds the Kaggle username → kept out of Git), `RUN1_NOTES.md` written.
  - Safety stop added to notebook 07 (+ generator + test; 210 tests in the workspace).
- Decided (owner): freeze and test now (G19); re-run 07 once after the failed first attempt and report it
  (option a); keep `mediapipe_route.json` out of Git; one local commit, no push → ADR-0029.
- Results (measured, 40 test clips): Model B beats B0 and B1 on every position/DTW metric (CIs exclude 0;
  DTW body 0.181 vs 0.199 / 0.198) but its motion is strongly damped (velocity 0.14–0.18, hand energy
  0.03–0.05 of real) and over-fits early; G0 gloss input = Bangla word input. Model A test WER vs G0 19.7
  (agreement with the rule glosser only).
- Broke / problem: notebook 07 Version 1 ran without Internet and reached the test code before crashing (no
  result); progress logs silent until a step ends; skeleton videos not browser-playable (`mp4v`); STATE.json
  hashed before its last update; Kaggle has no "download all outputs" button (G18 items 4–8).
- Deferred: push (owner); G18 fixes (need a new commit + package); G16 (ADR-0028); paper write-up.
- Next: the owner runs the commit block (tests first, then one local commit, no push) and pastes the output.

## Session 8 (part 2) — 2026-10-23 — kaggle400 Step B: desktop script passes, upload zip ready
- Did: Wrote the 91 Step A files into `D:\sign_avatar_cse498r`. The owner ran
  `kaggle/tools/run_local_steps.ps1` three times (logs in `kaggle/work/`, gitignored):
  - Run 1 (12:07): selection reproduced identically on the desktop; **400/400 copies byte-identical**
    (5.94 GB, sources unchanged); `verify_split --require-videos` **10/10 PASS**; tests 208/209.
  - Run 2 (12:26): steps 1–4 PASS again (copies re-hashed, not re-copied); tests 208/209 (another test).
  - Run 3 (12:34): **all 7 steps PASS** — 209 tests; local commit **`933e903`** (93 files, not pushed);
    upload zip `kaggle/work/upload/bdsl-k400-933e9032.zip`, 5,938,005,200 bytes (Windows shows 5.53 GB),
    535 files, re-hashed PASS.
  - Fixes between runs (all tests pass in the workspace after each): `k400.setup.restore` reports paths with
    `/` on every OS; a re-run of the copy step replaces its SPLIT_REPORT section and adds a dated
    "Re-check" line to the DATASET_WORK_LOG entry; training time moved out of the per-seed quality
    metrics into `metrics["train_seconds"]` (both trainers, report T3, notebooks 04/05 one line each);
    new regression assertions in `test_k400_split.py` / `test_k400_training.py`; older tests unchanged.
  - Found the zip's `code/` has CRLF text files (desktop git `core.autocrlf` + `git archive`); a workspace
    smoke run of all notebooks on a package built the same way gave identical PASS/FAIL lines → harmless.
  - Started Step C: gave the owner the C1 instructions (Kaggle account + phone verification, GUIDE §1).
- Decided: Nothing new by the owner. (Running the script, the local commit and the zip were already
  approved in Step A.) ADR-0028 is still PROPOSED.
- Broke / problem: Two desktop test failures, both bugs from Session 8, fixed: a Windows path separator in a
  report message; a wall-clock value inside metrics that the older resume tests compare exactly (they
  passed only by luck). Also: one file write to the desktop reported success but left the previous
  content of `test_log.md` and `current_task.md`; found at the end of the session and rewritten, with every
  saved file read back and compared. The guide still says "about 5.95 GB" (Windows shows 5.53 GB for the same
  5.94 GB zip) — left as is, so code paths keep matching `933e903` (G18).
- Deferred: The guide size text and a `core.autocrlf=false` archive for later packages (G18; need a new
  commit + package); committing the agent_docs / DATASET_WORK_LOG edits made after `933e903` (next local
  commit, owner's OK); push (owner decides).
- Next: Step C1 — the owner creates or logs into the Kaggle account and verifies the phone (GUIDE §1), then
  reports "C1 done"; then C2 (GPU quota numbers → G3), C3 (PRIVATE dataset `bdsl-k400` from the zip), C4.

## Session 8 — 2026-10-23 — kaggle400: the 400-video Kaggle experiment folder (Step A)
- Did: Built `kaggle/` (README, beginner Kaggle guide, pinned requirements, data/processed/notebooks/
  src/tools/outputs with READMEs) and the code behind it, in the AI's cloud workspace (no shell on the
  desktop this session; files were written into the project folder):
  - 400-clip selection from manifest_v1 + S1 v0 (seed 20261023): 320/40/40, every clip in its S1
    partition, colour cluster kept together in train, 10 + 10 minimal-pair held-out clips with train
    siblings, stratified fill; manifests with a reason per clip, SPLIT_REPORT.md, SPLIT_SUMMARY.png.
  - `kaggle/src/verify_split.py` (10 PASS/FAIL checks), SHA-256-verified copy step, line-ending-
    independent SPLIT_LOCK.json, private-dataset package (git archive of a clean commit + allow-list).
  - bdsl: CUDA device support in both training loops, `--data kaggle400`, `--max-steps`, `--set`,
    `--device`, `--not-for-paper`, test-split guard, `freeze` / `evaluate --split val` /
    `evaluate --final` with FINAL_TEST_LOCK.json, bootstrap 95% CIs, run registry, env.json,
    clean-code rule, B1 excludes exact copies and shared-segment partners, Model A on G0 references.
  - Notebooks 00–09 (Kaggle), report (tables CSV/MD/LaTeX, figures, RESULTS_SUMMARY.md), avatar export.
  - `kaggle/tools/run_local_steps.ps1` for the owner: selection check → copy 400 videos → verify →
    tests → one local commit (no push) → upload zip.
- Decided: Owner instructions in chat (2026-10-23), recorded as stated: copy 400 videos into
  `kaggle/data/`; upload videos + features + metadata + code (`code/` from a clean commit) to a PRIVATE
  Kaggle dataset, this experiment only; do everything on Kaggle incl. MediaPipe extraction (local
  extraction only as a backup); GPU support; refuse dirty result runs or mark NOT FOR PAPER; no push;
  Model A labelled "agreement with the rule glosser (G0 pseudo-gloss)"; notebook 09 only after the test
  lock; known split limits in SPLIT_REPORT.md; line-ending-independent lock hashes. Technical design
  choices by the AI are written as **PROPOSED ADR-0028** in decisions.md (not accepted yet).
- Broke / problem: found and fixed while testing — the training lock check opened the test manifest;
  two runs started in the same second shared a folder (the second would have resumed the first);
  `--not-for-paper` did not mark runs from clean code; prediction needed targets; MediaPipe log noise;
  big scratch files would have been saved as Kaggle output. Not possible this session: any run on the
  desktop (no shell) or on Kaggle (owner's account).
- Deferred: Kaggle runs (owner), real gloss review (G10), shared-segment scan (G2), Colab.
- Next: Owner runs `kaggle/tools/run_local_steps.ps1` and pastes the output (Step B); then Kaggle
  account / GPU quota / private dataset (Step C); then notebooks 00 → 09 (Step D).

## Session 7 — 2026-10-22 — Publish audit reports and prototype work
- Did: At the owner's request, committed the Session 6 reports and documentation as `62e719e`, then
  pushed `main` to `origin/main` (`edadec9..62e719e`). This also published the six commits already
  ahead of origin, including the Day 3 TEST run and mock annotation rows; the rows are explicitly
  marked `is_mock=true` and "TEST DATA: ... not video-verified".
- Decided: No standing push-policy decision or ADR; this push was explicitly requested by the owner.
- Broke / problem: None during commit or push. `git diff --check` passed; no test suite was run for
  the documentation-only commit (the prior audit recorded 140 passing tests).
- Deferred: Owner review of the reports and Phase A decision register; push policy, G12, G13 and G14
  remain open.
- Next: Owner reviews both reports and answers the Phase A decision register in proposal 05,
  Appendix C.

## Session 6 — 2026-10-22 — Read-only audit; pilot report and full-dataset plan (Markdown + PDF)
- Did: Stage 1 read-only audit (repo, work/ artifacts, git, hardware, PDF tools): manifest/split/pilot
  hashes match their meta; 50/50 pilot copies match; leakage re-check 0/0/0 on S1 v0; all 60
  checkpoints load; pytest 140 passed; gloss-validate exits 1 (normal) / 0 (--allow-test-data).
  Stage 2 (owner-approved): research/reports/ with PILOT_TEST_VERSION_COMPLETE_REPORT.{md,pdf},
  FULL_DATASET_EXECUTION_PLAN.pdf, figures/ (7 SVG), build_reports.py; research/design_proposals/
  05_FULL_DATASET_EXECUTION_PLAN.md (PROPOSAL). PDFs: system Python markdown-it-py 4.2.0 + headless
  Chrome; checked with pdf.js in the browser pane.
- Decided: No design decision (the owner approved the report files and toolchain: process only, no ADR).
- Broke / problem: Found — core.autocrlf=true without .gitattributes changes tracked-CSV hashes
  (annotation CSV: working copy 9cd37d3d…, committed a0be4e91…); every run.json has dirty=True; the
  training code has no GPU device support; notebooks 01–06 never executed; README.md status stale.
  Fixed in my own build script: image paths, cached figures, chart font.
- Deferred: All implementation in proposal 05; committing the reports (public repo); README,
  .gitattributes, device support (owner decisions).
- Next: Owner reviews both reports and answers the Phase A decision register (proposal 05, Appendix C).

## Session 5 (continued) — 2026-10-22 — Day 5: retargeting + avatar viewer + end-to-end demo
- Did: On the owner's go (Steps 1 and 2, defaults; G11 = Model B and B1 side by side):
  - added `src/bdsl/avatar/` (`postprocess` One-Euro + hand rest blend; `retarget` rt-v1 direction-
    based solver; `export` motion JSON + skeleton video; `demo` end-to-end) and
    `bdsl.cli demo --sentence`;
  - added `web/avatar_viewer/` (three 0.186.1 + three-vrm 3.5.5 via jsDelivr; side-by-side
    avatars, labels, mirror toggle, record to .webm), `.claude/launch.json` (local preview server),
    notebook 06 and 15 tests (140 pass);
  - downloaded the approved CC0 `base_female.zip` (13,149,860 bytes) → `work/models/vrm/Base_Female.vrm`
    (gitignored);
  - ran the demo for sentence 3246 and checked the viewer in the built-in browser (`test_log.md`).
- Decided: ADR-0027 (owner): G11 = both motions side by side, labelled; the Day 5 defaults.
- Broke / problem: Four bugs in my own new code were found and fixed during the run (`test_log.md`).
- Deferred:
  - A BdSL-competent review of the demo.
  - The real Day 3 run (G10).
  - Pushing (`main` holds the fake-labelled Day 3 rows).
  - Phase 4 planning.
- Next: Owner reviews the demo; decide the Phase 4 / Week 2 plan (design doc 04 §G).

## Session 5 (continued) — 2026-10-22 — Day 4: Model B pilot (gloss → motion) + ablation T + B0/B1
- Did: On the owner's go (Steps 1 and 2, with my recommendations):
  - added `src/bdsl/features/normalize.py`: 208-value frames, part masks, hand gaps ≤ 5 frames
    interpolated, standardiser;
  - added `src/bdsl/eval/motion_metrics.py` (MPJPE, DTW-MJE, duration, velocity/jerk, hand energy,
    diversity) and B0/B1 in `models/baselines.py`;
  - added the NAR Transformer `models/gloss2motion.py` (2,663,441 parameters) with a masked loss, and
    `models/train_gloss2motion.py`;
  - added `bdsl.cli train-gloss2motion [--input gloss|text]`, notebook 05 and 14 tests (125 pass).
  Ran overfit 1 and 40, 3 seeds × {gloss, text} and a real kill-and-resume test (`test_log.md`). No
  installs.
- Decided: ADR-0026 (owner): 9 named upper-body points; MediaPipe hand labels as given (G8); no clip
  excluded (G9); loss weights hands ×2, λ_v 0.5, λ_len 0.1.
- Broke / problem: Found and fixed during the run:
  - the decoder's time code was too coarse to tell neighbouring frames apart;
  - MediaPipe Holistic hand "world" points are not hand-centred: the wrist is ≈ 0.55 m from their
    origin. The Day 2 layout note was wrong; hands are now made wrist-relative.
  The runs from before the hand fix are in `work/runs/_superseded_day4_hand_offset/`.
- Deferred: Day 5 (retarget + viewer + demo). Which motion drives the demo is new open question G11.
- Next: Day 5 plan — show it and wait for the owner's go.

## Session 5 — 2026-10-22 — Day 3 Step 1 as a labelled TEST run; merged into main
- Did: Checked the pilot review twice; both versions failed `gloss-validate`.
  - First version: role `reviewer` was not allowed, and the notes said "video not checked".
  - Second version: all 50 rows had `is_mock=true` and the notes "TEST DATA … not video-verified".
  On the owner's request, a local practice run on branch `test-run-fake-review`:
  - added `--allow-test-data` (off by default) to `gloss-validate`. `validate()` now also refuses
    reviewed rows whose notes say "not video-verified";
  - installed sacreBLEU 2.6.0 (+5 small dependencies; pinned in the `train` extra);
  - built Day 3 Step 1: `bdsl.cli train-text2gloss` (G0 vs A-GRU, tag prefix tokens, 3 seeds, early
    stopping, beam 4, checkpoints with resume, guard), `src/bdsl/{models,eval}/` and notebook 04;
  - ran the guard, the overfit tests, the 3-seed TEST run and a real kill-and-resume test
    (`test_log.md`); 111 tests pass.
  The owner then had the branch merged into `main` (merge `0eef7c6`, not pushed).
- Decided: ADR-0025. The practice run, including the fake annotation rows, is merged into `main`. The
  test option stays off by default; nothing trained with it is a Model A result.
- Broke / problem: Two bugs in my own Day 3 code were found by the run and fixed:
  - the overfit stop used greedy decoding, while the final score uses beam search;
  - resume ignored the run's original seeds.
  The superseded TEST run folders stay in `work/runs/` (gitignored).
- Deferred:
  - A real team review of the 50 pilot glosses (G10) and the real Model A run.
  - Pushing (a push would publish the fake-labelled annotation rows).
  - agent_docs updates for anything beyond Day 3.
- Next: Day 4 (Model B) plan — show it and wait for the owner's go.

## Session 4 — 2026-10-22 — Publish the approved Day 1–2 work
- Did: Ran `uv run pytest` (93 passed). Committed and pushed the implementation, pilot metadata,
  annotations, design/docs and session memory authorized by the owner.
- Decided: The owner authorized committing and pushing the current work.
- Broke / problem: None during validation or publication.
- Deferred: Day 3 and all other work remain subject to the owner's next-step decision in
  `current_task.md`.
- Next: Owner decision on how Day 3 proceeds (current_task.md: review first, swap Day 3/4, or a
  labelled auto-draft pipeline test), then the matching "go".

## Session 3 — 2026-10-22 — Phase 1 design review; docs recorded; Days 1–2 done
- Did: Read-only review of all agent_docs, ADRs, plan 03, the dataset READMEs and the work log.
  Re-checked:
  - git and the GitHub visibility (public);
  - `SIGN_LANGUAGE_DATA/` (5,010 MP4 + SESSION_LOG.md + a byte-identical copy of FinalSheet2.xlsx);
  - the Python setup (3.14 only; no 3.12);
  - the colour cluster (SHA-256 + frame-difference profile);
  - sentence/token statistics;
  - the 50 sample-clip headers;
  - the earlier project's model files and notes.
  Web-checked mediapipe 0.10.35 wheels, the Holistic API outputs, three-vrm, Kalidokit, VRoid CC0
  models, BanglaT5 and (secondary sources only) Kaggle limits. Wrote design review 04 and the
  documentation change set; the owner approved both, and the doc edits were applied.
  Day 1 Step 1 (on the owner's go and install approval):
  - installed CPython 3.12.13 and the pinned packages into `.venv` (uv, `uv.lock`);
  - downloaded the official `holistic_landmarker.task` (SHA-256 pinned);
  - added `pyproject.toml`, `configs/`, `src/bdsl/{config,paths,io,env}.py`, `tests/` (30 tests),
    `notebooks/00_env_check.ipynb`, and 5 `.gitignore` entries.
  Env check: 8/8 pass (`test_log.md`).
  Day 1 Step 2 (on the owner's go, plan and install approval):
  - added pandas/openpyxl, `src/bdsl/{text,data}/` and `src/bdsl/cli.py` (54 tests);
  - built manifest v1 (5,010 rows, 3,456 unique files, 3,378 sentences, 3,376 groups, 0 conflicts);
  - built split S1 v0 (no leakage found);
  - selected pilot50_v1 (option B) and copied it (50/50 SHA-256 OK) to `dataset/pilot50_v1/`.
  Sources unchanged.
  Day 2 Step 1 (on the owner's go and plan approval; no new packages):
  - added `src/bdsl/features/` and `bdsl.cli extract` (67 tests);
  - extracted MediaPipe features for the 50 pilot copies in VIDEO and IMAGE mode (50/50 each,
    0 failures; no face mesh or image data stored);
  - wrote the QC and the mode comparison; the kill-and-resume test passed (array-identical).
  Day 2 Step 2 (on the owner's go and plan approval, with R5; no new packages):
  - added `src/bdsl/text/{gloss_rules,annotations}.py`, `bdsl.cli gloss-draft | gloss-validate`
    and `annotations/` (convention v0.1, review guide, empty reviewer register);
  - wrote 50 G0 auto-drafts (deterministic, validation clean, 93 tests).
  End of session: added thin notebooks `01_manifest`, `02_extract`, `03_gloss` (the same `bdsl` code
  as the CLI; saved without outputs; structurally checked, not executed).
- Decided: ADR-0014–0021. Owner bullets Accepted; technical specifics Accepted in principle. The
  public repo is intentional, with permission to make the dataset public (ADR-0017). G4 answered:
  Python 3.12 + mediapipe 0.10.35 works. ADR-0022: pilot held-out rule, option B. ADR-0023: VIDEO
  mode for extraction (feat_ver fa89892d4908). ADR-0024: G0 v0.1 with R5; annotations in `annotations/`.
- Broke / problem:
  - The first env-check run failed `torch_devices` because of a wrong constant in the check (fixed;
    torch was fine).
  - Step 2: three bugs in my own code, caught by tests or review before the real run (fixed).
  - Day 2 Step 2: one bug in my own tests (fixed).
  - The first pilot rule gave 1/10 held-out clips with seen words only (superseded by option B).
  - Found: edited "shared-segment" clips are a leakage risk; Kalidokit is deprecated; hands are
    often missing (right hand 35.7% of frames); MediaPipe's left/right may be mirrored (G8).
- Deferred: Day 3 and later, until the owner's go. The team review of the 50 drafts (G10, owner).
  Commit/push (owner decides): all work since commit 1809048 is uncommitted, including `annotations/`
  (a push publishes it). Reuse licence (G1), deadline (G6), hand sides (G8) and QC thresholds
  (G9) need owner input. Kaggle/Colab environment checks. Full shared-segment scan (G2, Week 2).
  Full-set extraction.
- Next: Owner decides how Day 3 proceeds (current_task.md: review first, swap Day 3/4, or a labelled
  auto-draft pipeline test), then the matching "go".

## Session 2 — 2026-10-21 — Read-only audit + Stage-1 research design plan
- Did: Read all agent_docs, ADRs, analyses 01 and 07, design proposal 02, the dataset logs, and the
  earlier project `D:\CSE498R\Sign_Language\CSE498R_v2\` (found this session; sign→voice scope). Re-measured
  dataset facts read-only:
  - the sheet and the video ID mapping;
  - duplicate CSV consistency, plus SHA-256 spot-checks;
  - header metadata of all 5,010 files;
  - rotation via OpenCV;
  - packet timestamps on 80 clips.

  Results are in `test_log.md`. Checked hardware and software read-only, and verified Bangla-SGP, the
  mBART text-to-gloss paper, MediaPipe Holistic, torch-directml and avatar tools on the web. Wrote the
  plan `research/design_proposals/03_Stage1_Audit_and_Design_Plan_2026-10-21.md` (PROPOSAL). Corrected
  the wrong "only the 50-clip sample is in the repo" line in `CLAUDE.md` and `dataset/README.md`. Added
  the `DATASET_WORK_LOG.md` entry.
- Decided: Nothing. No owner decision was given. The proposed ADR-0014–0018 wait for F1–F6.
- Broke / problem:
  - PyAV 17.1 segfaulted during a long in-process packet-demux loop; it worked one file per process.
  - PyAV did not report rotation, so OpenCV was used.
  - Old claims are contradicted: "all VFR" and "0 badly VFR" (5/80 irregular), and stale docs
    (reorganisation is committed, no leftover branch/worktree, the full set is inside the repo folder).
  - The 50 sample videos (identifiable faces) are pushed to GitHub; repo visibility unknown.
- Deferred: All implementation (owner rule: wait for "go"). Full SHA-256 re-hash, pHash re-run,
  MediaPipe re-runs, signer inspection. ADR-0009 / constitution wording fixes (need an owner decision).
- Next: Owner answers F1–F6, then "go" for Day 1 step 1 (environment check + config only).

## Session 1 — 2026-09-27 — Finalize setup: record owner answers, retire old worktree
- Did: Confirmed the session runs in the real folder (not a worktree). Verified the owner's manual
  fixes: dataset files are byte-identical moves, `FinalSheet.xlsx` is in `superseded/`, `videos.txt`
  is gone, `README.md` / `dataset/README.md` / `research/papers/README.md` match the answers, and the
  wrong medical/dialect context is removed from analyses 01–07 (08 needed none). Recorded answers
  A1–D4 in `decisions.md` and `open_questions.md`. Updated stale facts in `CLAUDE.md`,
  `constitution.md`, `codebase_map.md`, `milestone_log.md`. Added a one-line D1 citation note to
  analysis 05 (original text kept). Ran `git worktree prune`: git no longer tracks the old worktree.
- Decided: ADR-0007 (scope/deliverable), ADR-0008 (dataset), ADR-0009 (storage/compute roles),
  ADR-0010 (C1–C4 stay open; MediaPipe Holistic interim only), ADR-0011 (evaluation direction),
  ADR-0012 (literature closed; IsharaKotha citation; analyses cleaned), ADR-0013 (defaults kept).
- Broke / problem: The empty folder `.claude/worktrees/bangla-sign-avatar-setup-699b03` could not be
  removed ("Device or resource busy"), probably held by the old Claude session. Not forced. The branch
  `claude/bangla-sign-avatar-setup-699b03` (same commit as `main`) was left in place.
- Deferred: `open_questions.md` E1–E4 (RX 570 machine, missing `new_project_intake/`, two "Medical"
  rows in analysis 07, video-sharing rule wording). Nothing committed.
- Next: End-to-end pipeline/system design research based on the confirmed scope and dataset.

## Session 0 — 2026-09-27 — Project bootstrap and folder organization
- Did: Inspected every folder. Read `BOOTSTRAP_PROJECT_PROMPT.md`, all templates, all 8 paper analyses,
  the paper-reading form and the dataset sheets. Only a first-page identity check was done on the PDFs.
  Created `CLAUDE.md` + `agent_docs/` (constitution, session_protocol, current_task, changelog,
  milestone_log, decisions, codebase_map, test_log, plus `open_questions.md`). Moved papers, analyses,
  the reading form and the dataset into `research/` and `dataset/` with `git mv`. Renamed analysis 08
  (it had the same name as 07 but different content). Removed the medical and dialect lines from the
  paper-reading form. Added `research/paper_analyses/README.md` (index + scope warning). Deleted the
  generic `templates/` folder.
- Decided: ADR-0001 (memory system), ADR-0002 (design stays open), ADR-0003 (not medical, no dialects),
  ADR-0004 (zero budget; Colab + local machine), ADR-0005 (folder layout), ADR-0006 (AI doesn't read the
  PDFs).
- Broke / problem: Nothing broke. Fragile: 50 videos (~767 MB) are committed straight to git. The
  existing analyses still contain wrong medical/dialect context.
- Deferred: All design decisions (pipeline, model, data strategy, sign representation, avatar,
  evaluation), per the owner. Also deferred: cleaning the analyses (D3) and deciding which dataset sheet
  is current (B2).
- Next: First research/design session. The owner gives first ideas and answers A1, B1 and B5 in
  `open_questions.md`.


---

## Session 11 — 2026-11-11 — Version overview, copy verification ও demo code (runtime pending)

এই entry owner-এর append-only নির্দেশে file-এর শেষে; পুরোনো newest-first entries অপরিবর্তিত।

- Did: read-only audit ও source/config review; Gate 2-এ version-aware demo/resolver/tests লিখেছি; Gates 3–4-এ 28 dry-run/copy jobs দিয়ে 1,899 file / 907,101,104 bytes copy করেছি, সব source/copy SHA-256 identical। Gate 5-এ পাঁচটি documentation file লিখেছি; Gate 6-এ exact text দেখিয়ে append-only memory updates করেছি।
- Decided: owner প্রতিটি gate-এর কাজ অনুমোদন করেছেন; ADR-0030 explicit confirmation না পাওয়া পর্যন্ত **Proposed**। কোনো নতুন research/model decision নয়। k600 এখন শুধু guide।
- Broke / problem: uv cache error 183 ও interpreter-query Access denied error 5; তাই pytest, config-hash runtime regression, pilot/k400 local demos ও viewer **not run**। পরিচিত historical STATE.json hash/size mismatch অপরিবর্তিত রেখে current source/copy hashes মিলিয়েছি।
- Deferred: owner PC runtime outputs, Gate 7 acceptance, owner-এর `/versions/` ignore rule ও ADR-0030 final confirmation। কোনো install/download/retrain/final-test rerun হয়নি।
- Next: Gate 7 go ও owner PC outputs; `versions/RUN_AND_SHOW.md` অনুযায়ী tests, pilot regression, k400 validation demo ও viewer যাচাই। Outputs না পাওয়া পর্যন্ত success দাবি নয়।

Git add/commit/push হয়নি। AGENTS.md ও `.gitignore` অপরিবর্তিত; original data/output folders অক্ষত।


---

## Session 11 addendum — 2026-11-11 — Gate 7 evidence

- Did: saved TEMP demo logs/files ও current checkpoint/run.json hashes যাচাই; pilot motion JSONs পুরোনো reference-এর সঙ্গে byte-identical; localhost browser-এ pilot50 ও k400 avatar দেখা গেছে। Temporary Node helper বন্ধ করা হয়েছে।
- Decided: কোনো নতুন decision নয়; ADR-0030 Proposed থাকে।
- Broke / problem: k400 viewer-এ পুরোনো pilot captions রয়ে গেছে; code বদলানো হয়নি।
- Deferred: pytest ও exact PC command transcripts; full Gate 7 acceptance। Assistant Python execution not run। নতুন TEMP outputs versions/-এ copy করা হয়নি।
- Next: owner-এর pytest output সংগ্রহ; error থাকলে exact output দিয়ে diagnosis। Git add/commit/push হয়নি; .gitignore অপরিবর্তিত।


---

2026-11-11 — Owner copy-only goal বদলে consolidation/duplicate cleanup ও notebook relocation চেয়েছেন। Read-only inventory/hash audit ও exact proposed file-action CSV প্রস্তুত। Proposed: 1387 unique moves, 1 preserved variant, 2053 redundant instances / 911823762 bytes removal after acceptance। কোনো move/delete/source/config/notebook edit হয়নি; implementation পরের gate-এ। Shared src/configs/web শুধু pilot50-এর নয়। PC tests pending; git mutation হয়নি।


---

## Session 11 migration implementation — 2026-11-11

- Did: approved 1,388 file moves, source/destination SHA-256 verified; canonical configs/video separation, shared assets, 17 notebook locations/bootstrap, helper imports, pytest paths, viewer paths/captions ও docs ঠিক করেছি। Local helper script এখন validation-only; automatic git mutation/raw-copy/package steps বাদ।
- Decided: ADR-0031 records owner-approved local consolidation; archival-only ADR-0030 proposal historical।
- Checks: 127 unique checkpoints/metrics/run JSON (146 plan references), Get-FileHash mismatch 0; 2,053 deferred duplicate pairs এখনও identical। 17 notebook JSON valid, saved outputs preserved; JavaScript/PowerShell syntax checks ও tracked git diff --check clean। Non-path YAML settings source comparison unchanged। Python tests/demos **not run**।
- Deferred: owner PC pytest/demo acceptance, duplicate removal, publishing/ignore policy। Git mutations, installs/downloads, raw-video changes, retraining ও final-test rerun হয়নি।
- Next: owner PC commands in versions/RUN_AND_SHOW.md; exact error হলে diagnosis। Tests ছাড়া duplicate cleanup নয়।


---

## Session 11 follow-up — 2026-11-11 — Fix missed test references

- Owner PC result: 5 failed, 203 passed, 3 skipped in 53.55s.
- Fixed: missed old test roots for k400 notebooks/tools/corpus, pilot annotations and shared manifest/split index; updated the obsolete script copy/commit expectation to validation-only checks.
- Verified statically: target files present, expected notebook/helper lists discoverable, helper ASCII and scoped diff whitespace clean. Python retest not run by assistant.
- Next: owner full pytest output; demo acceptance and duplicate cleanup remain pending. No model/data changes or git mutations.


---

## Session 11 follow-up — 2026-11-11 — Owner PC tests passed

Owner reports uv run pytest -q: 238 passed in 46.03s. No new code changes. Next is the pilot50 seed-42 real-checkpoint demo on the owner's PC, followed by k400/viewer acceptance. Assistant Python execution and duplicate cleanup remain pending.


---

## Session 11 follow-up — 2026-11-11 — Pilot regression accepted; k400 pending

Owner pilot demo output received; independent file inspection found five outputs and two motion JSONs byte-identical to the historical reference. Read-only cleanup preflight found 2,053 matching pairs, 911,823,762 bytes, no mismatch. No deletions.

Owner authorized k400 validation demo followed by duplicate cleanup. Assistant Python execution remains prohibited/not run; await the owner's k400 PC result, then artifact/viewer acceptance and reviewed cleanup.


---

## Session 11 completion — 2026-11-11 — Canonical cleanup verified

- Did: accepted owner k400 demo log, inspected both real outputs/hashes and browser viewers, then executed the already-approved 2,053-file redundant cleanup; 194 empty directories removed. Updated version/run/future guides with exact current results and paths.
- Measured: 911,823,762 logical bytes removed; 1,931 retained file SHA-256 and all 127 critical hashes match; file-count/byte reduction exact; no unexpected loss. Pilot motion regression byte-identical.
- Decided: no new research/model decision; ADR-0031 local consolidation implemented. Protected raw videos/upload, differing line-ending corpus provenance and k600 remain unchanged/absent.
- Deferred: optional final owner post-cleanup pytest; selective Git ignore/publishing decision; full future k600 workflow and the existing expert/gloss-review blockers. Owner pre-cleanup pytest: 238 passed; assistant Python not run.
- Next: owner post-cleanup pytest output, then owner chooses next project work. No add/commit/push/install/download/retraining/final-evaluation run.
