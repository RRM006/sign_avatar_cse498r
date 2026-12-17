# CLAUDE.md — Bangla Text-to-BdSL Translation Using a 3D Avatar

> Claude Code (and any AI assistant) reads this file at the start of every session.
> Keep it SHORT. The detailed, living docs are in `agent_docs/` (listed at the bottom).

## Active owner instructions - 2026-11-28 (ADR-0032 to ADR-0047)

These instructions supersede conflicting older policy text below and historical handoffs.
- Latest 2026-12-17 (ADR-0054, ADR-0055): the Lab PC folder is now `bdsl_avatar_lab/` (was
  `lab_pc/`; Lab PC path `~/bdsl_avatar_lab`). It starts from the raw videos and FinalSheet2.xlsx
  ONLY (`Names` = the real meaning) and makes the Model A input sentences, a fresh split and the
  features itself. Never ship derived data files in it again. `kaggle400_run1_reference/` (old Kaggle
  run, kept) and `old_unused_files/` (safe to delete) are git-ignored; Lab PC AI notes live in
  agent_docs/lab_pc_build_history.
- 2026-12-16 (ADR-0053): the Lab PC (`lab_pc/`) is the official platform for training,
  evaluation, the ONE final test and results; never run a Kaggle full-study final test. Videos go
  into `lab_pc/data/raw_videos`; owner guide `lab_pc/docs/MANUAL_SETUP_GUIDE.md`. Read
  `agent_docs/current_task.md` first. Nothing has run on the Lab PC yet.
- Latest 2026-11-29 Kaggle source_snapshot.zip transport error: original local package hashes PASS.
  Exact-byte code supplement + ten wrappers at versions/full_v1/notebooks_transport_recovery ready;
  14 local tests PASS. Keep immutable data/package; user attaches original feature data plus private
  SOURCE_SNAPSHOT_BASE64.txt input, runs repaired 00. Actual cloud retry remains pending.
- Latest 2026-11-29 21:09 cleanup (ADR-0048): 1,554 generated/superseded work files moved to
  work/junk/20261129T210831882, no deletions. Current data/packages/logs/registry retained.
  Read work/README.md and cleanup_records before moving anything else; five locked test dirs kept.
- Latest 2026-11-29 13:24: owner ResumeAndPackage final PASS, all 3,456 features and QC/freeze/
  preprocessing/package verified. Do not rerun preparation. Ready local upload ZIP under work/export/
  full_v1/BDSL_FULL_V1_KAGGLE_UPLOAD_20261129T083704617.zip. Next: user private Kaggle upload + 00.
- Session 38 2026-11-29: older PID 11216 / operator 083704617 is extracting. Newer PID 5072 failed
  with WinError 32; do not relaunch. Monitor/discovery and duplicate guards fixed; seven checks PASS.
  Independent 1,326-feature integrity audit PASS. tools/watch_full_v1.ps1 selects the live job.
- Morning 2026-11-29: owner 310 tests PASS; manifest/split complete; reboot interrupted extraction.
  1,103 saved features independently audit PASS; 2,353 remain. Extractor version must stay unchanged.
  Next normal-terminal tools/start_full_v1_background.ps1; monitor tools/status_full_v1.ps1.
  Actual resume not started; full feature package/models/results still pending. No new go needed.
- Latest 2026-11-29: all remaining P00-P16 work requested; no new go. Owner Prepare P02 PASS,
  manifest WinError 5; retry/cache batching patch written, new tests NOT_RUN. Next owner-terminal
  tools/run_full_v1.ps1 -Action PrepareAndPackage. See P00_P16_REMAINING_WORK_STATUS.md.
- Runtime evidence 2026-11-29: owner-PC Verify PASS, 304 tests in 51.35s, ten notebook schema/code
  compilation checks PASS (zero cells executed). Next is owner-PC -Action Prepare, then Package.
  Agent Python remains denied; full features/Kaggle/training/final results are not yet measured.
- Current scope (ADR-0047): finish remaining implementation through P16, including notebooks/guide.
  Source/notebook handoff written; current Python runtime acceptance pending. Do not ask another go.
  See agent_docs/FULL_V1_IMPLEMENTATION_STATUS.md and versions/full_v1/README_KAGGLE.md.
- Current go (ADR-0046): implement P02-P13 as one batch; do not ask for go between those parts.
  Kaggle notebooks/package are P15; upload/training/resume/return guidance is P16. Record actual
  implementation versus runtime readiness; external-action permissions and test-once rule remain.
- Latest go (ADR-0045): proposal 06 approved after the Kaggle explanation; implement P01 only.
  P01 cumulative checks PASS: owner-PC Python/imports/snapshot and 266 pytest tests passed;
  Git stderr-warning handling fixed and five native regressions passed. P02 requires its next go.
  Preserve explicit later-step and external-action gates; never label unrun checks PASS.
- Working format (ADR-0044): provide planning together; stop serial questions. Proposal 06 was
  approved by ADR-0045; later per-step and explicit external-action permissions still apply.
- Treat `dataset/initial_dataset/FinalSheet2.xlsx`, `Names` joined by `Index`, as the
  owner-confirmed real dataset gloss source for every subset/version of this corpus.
  This designation does not invent an independent expert review or change historical G0/mock artifacts.
- Model A uses synthetic `Bangla_Sentence` -> original `Names` (ADR-0035). Never invent content or
  leave inputs blank. Retain short/uncertain/near-copy phrases as `same_as_gloss`; grammar-corrected
  rows are `expanded`. Report synthetic-input metrics and split counts separately by both types.
  Derived workbook: `work/paired_dataset/FinalSheet2_paired.xlsx`; source workbook stays unchanged.
- No inherited project blocking condition is a prerequisite to newly authorised work. Missing
  reviews, a dirty tree, old minimum-review counts, the old assistant-Python restriction and the
  old post-cleanup-test handoff must not halt inspection/planning or another approved step.
  Record actual technical failures and provenance honestly; never pretend a failed check passed.
- Follow the owner's CURRENT phase order and approval gates: Phase 0 inspection only; then
  fix-first list, topic-by-topic discussion, an approved proposal 06, one approved implementation
  step at a time, and the Kaggle package. See `agent_docs/full_dataset_workflow_requirements.md`.
- The owner's explicit permissions for install/download/upload/commit/push are still required;
  source data stays unchanged, test is used once, and public artifact exclusions still apply.
- Use plain, easy English in chat and in all files, code and plans; never Banglish (ADR-0050).
  Bangla is only for app input/output and dataset content.
- Update `PROGRESS.md` and project memory after each step; record commands/results in
  `agent_docs/test_log.md` and runs in the ignored `work/registry.csv`.
- Phase 0 changes documentation/tracking only. Existing executable guards and historical results
  are not silently edited or relabelled; report code/policy mismatches for the fix-first stage.

## What this project is (historical overview; active amendments above take precedence)

An initial research project, **"Bangla Text-to-Bangla Sign Language (BdSL) Translation Using a 3D
Avatar"**, by a beginner ML/NLP team (CSE498R, inferred from folder and file names). The goal is to
investigate research, methods, datasets, models and technologies for converting Bangla text into BdSL
and showing the result through a 3D avatar.

**Confirmed scope (ADR-0007):** Bangla text sentence → BdSL on a 3D avatar only (no speech input, no
sign → text). Sentence-level translation with BdSL grammar/word order, not word-by-word lookup.
Deliverable: report + literature review + trained model + results, aimed at a publishable paper.

**Current phase: 5-day prototype (Phase 3), in progress (Days 1–2 done 2026-10-22; Day 3 code done and run in TEST mode on fake review data only, ADR-0025; Day 4 Model B and Day 5 avatar demo done 2026-10-22, ADR-0026/0027; real pilot gloss review pending).** The literature review is complete
(ADR-0012). The research design was approved in principle on 2026-10-22 (ADR-0014–0021; rationale in
`research/design_proposals/04_…`): Bangla → gloss (Model A) → motion (Model B, MediaPipe-derived
features) → retargeted VRM avatar. Technical specifics marked "Accepted in principle" may change from
evidence, only with the owner's OK. Implementation runs one owner-approved step at a time
(`agent_docs/current_task.md`).

**Not a medical project** (owner, 2026-09-27). No medical audio, no medical entity extraction, no
dialect focus (ADR-0003). The wrong context blocks were removed from analyses 01–08 (ADR-0012).
Remaining medical/dialect mentions there are genuine paper findings.

## NON-NEGOTIABLE RULES (never break these)

1. **Don't invent project facts.** If it isn't in the repo or said by the owner, write "(TBD — decide
   with owner)" or ask. Say "I don't know" rather than guess.
2. **Don't finalize design decisions yourself.** Pipeline, model, dataset strategy, sign
   representation, avatar tech, training and evaluation are chosen by the owner. Record a decision in
   `agent_docs/decisions.md` only after the owner confirms it.
3. **Keep evidence, owner requirements, proposals and future work separate.** Recommendations inside
   `research/paper_analyses/` ("our v0.1 baseline", "we should…") are AI-written **proposals**, not
   decisions.
4. **Don't read the PDFs in `research/papers/`.** The owner keeps that notice on purpose (ADR-0006).
   Use the analyses in `research/paper_analyses/` instead.
5. **Don't move, rename or delete files when the reason is uncertain.** Ask first.
6. **Never commit secrets or credentials.** *(Conservative default — kept by owner, ADR-0013.)*
7. **Dataset sharing follows ADR-0017.** The repo is public by the owner's choice, and the owner has
   permission to make the dataset public. Any *new* channel or use (e.g. a public Kaggle dataset, a
   paper supplement, another platform) needs the owner's explicit OK; keep consent, privacy, licence
   and attribution requirements. Only derived features (no videos, no raw face mesh) go to the
   private Kaggle dataset. **Exception (owner, chat 2026-10-23), for the kaggle400 experiment only:**
   the 400 videos in `kaggle/data/`, their features, metadata and the code may go to a PRIVATE Kaggle
   dataset, team collaborators only (`kaggle/README.md`). Never public.

## HOW I WANT YOU (THE AI) TO WORK WITH ME

- Inspect the actual files before making claims or changes. Never claim something was read, created,
  moved or verified unless you actually did it.
- If an important detail is unclear and it changes the result, ask. Don't ask questions that don't
  change anything.
- Label clearly: existing evidence · owner requirement · proposed idea · future work.
- Write implementation code only for the step the owner has approved, and stop at its end.
  *(Owner-confirmed, ADR-0013.)*
- Never install packages, download models, upload data, copy videos, commit or push without the
  owner's explicit OK for that action.
- Explain things simply; the team is new to ML/NLP. *(Owner-confirmed, ADR-0013.)*

## TECH CONSTRAINTS

- **Zero budget.** Free tools and resources only (owner-confirmed 2026-09-27, ADR-0004).
- **Compute (ADR-0016):** the desktop (Ryzen 5 3500X, ~24 GB RAM, RX 570 8 GB) holds the full
  dataset and runs inspection and MediaPipe extraction on CPU; Kaggle is the primary training
  platform (derived features only); Google Colab is the fallback; the laptop is for code and small
  samples. Python 3.12 + mediapipe 0.10.35 (Day-1 check passed 2026-10-22).
- **Data location (verified 2026-10-21):** the full 5,010-video set is in
  `dataset/initial_dataset/SIGN_LANGUAGE_DATA/` on the desktop and is **gitignored** — never add it to
  git. Only the 50-clip sample (`videos/`) is committed. Drive → Colab remains allowed (ADR-0009);
  derived features may go to a private Kaggle dataset (ADR-0017).
- **Public repo (ADR-0017):** everything committed is published. Never commit derived features,
  checkpoints, `work/`, credentials or reviewers' personal data.
- **Language:** Bangla (primary).

## CURRENT STACK

Installed in `.venv` (2026-10-22, pins in `pyproject.toml` / `uv.lock`): Python 3.12.13, mediapipe
0.10.35, opencv-contrib-python 5.0.0.93, numpy 2.4.6, PyYAML 6.0.3, pandas 3.0.3, openpyxl 3.1.5, torch 2.14.1 (CPU), sacrebleu 2.6.0; viewer (browser, jsDelivr): three 0.186.1,
@pixiv/three-vrm 3.5.5; dev: pytest,
ipykernel, nbclient, nbformat. Planned (ADR-0019): three.js + three-vrm.

## COMMANDS

Run from the project root. The environment is the uv-managed `.venv` (Python 3.12; ADR-0016).
- Set up or update the environment: `uv sync --extra extract --extra train`
- Run the tests: `uv run pytest`
- Environment check: open `notebooks/00_env_check.ipynb` with the `.venv` kernel and run all cells
  → `work/reports/env_report.json`
- Dataset (Day 1 Step 2): `uv run python -m bdsl.cli manifest --data full`, then `… split`, then
  `… pilot-select`; `… pilot-copy --confirm` only after the owner approves the pilot list.
- Features (Day 2 Step 1): `uv run python -m bdsl.cli extract --data pilot50 --mode video` (VIDEO
  mode, ADR-0023; full-set extraction only on the owner's go).
- Annotations (Day 2 Step 2): `uv run python -m bdsl.cli gloss-draft --data pilot50` (never overwrites
  reviewed rows) and `… gloss-validate` (run after every review session).
- Model A (Day 3 Step 1): `uv run python -m bdsl.cli train-text2gloss` (refuses unless
  `gloss-validate` is clean; `--overfit N`, `--resume <run folder>`). `--allow-test-data` on both
  commands is for practice runs on fake data only: outputs are named `TEST_…` and are never results
  (ADR-0025).
- Model B (Day 4): `uv run python -m bdsl.cli train-gloss2motion --input gloss` (and `--input text`
  for ablation T; `--overfit N`, `--resume <run folder>`). Uses G0 glosses, not reviewed ones.
- Avatar demo (Day 5): `uv run python -m bdsl.cli demo --sentence "…"` → `work/demo/demo_<time>/`.
  Viewer: `uv run python -m http.server 8765 --bind 127.0.0.1`, then open
  `http://127.0.0.1:8765/web/avatar_viewer/?demo=/work/demo/<demo folder>/` (needs
  `work/models/vrm/Base_Female.vrm` and internet access for the pinned jsDelivr libraries).
- Choose the platform layer with `BDSL_ENV` (local / kaggle / colab); move outputs with `BDSL_WORK_DIR`.
- kaggle400 (Session 8): `kaggle/tools/run_local_steps.ps1` (desktop steps), notebooks in
  `kaggle/notebooks/` (run on Kaggle), guide `kaggle/GUIDE_KAGGLE_STEP_BY_STEP.md`; training/eval with
  `python -m bdsl.cli … --data kaggle400`, `freeze`, `evaluate --split val`, `evaluate --final` (once).
- Never `git add` work/, .venv/ or videos (CLAUDE.md rules 6–7, ADR-0017); never `kaggle/data/` videos,
  features, checkpoints, `kaggle/work/` or `kaggle.json`.

## CONVENTIONS

- Dates are absolute, `YYYY-MM-DD`.
- New paper analyses: fill `research/paper_reading_template.md` and save as
  `research/paper_analyses/NN-<short_title>.md` (next number: 09). Add the PDF to `research/papers/`.
- Dataset: `FinalSheet2.xlsx` is the current sheet (ADR-0008). Each sentence's `Index` equals the
  video filename `videos/<Index>.mp4`. The non-standard spelling is intentional; don't correct it.
- New ideas, notes or requirements from the owner: given in chat; the AI records them in
  `agent_docs/` (ADR-0021).

## PROJECT MEMORY FILES — our shared brain (in `agent_docs/`)

**At the START of every session, read these in order:**
1. `agent_docs/session_protocol.md` — how we start and end a session
2. `agent_docs/current_task.md` — what we are doing RIGHT NOW + the next step
3. `agent_docs/changelog.md` — recent session history (newest first)
4. `agent_docs/milestone_log.md` — status of all milestones and phases

**Read these when relevant:**
5. `agent_docs/constitution.md` — stable purpose, rules, constraints, what's hard
6. `agent_docs/decisions.md` — decisions made so far (ADR style)
7. `agent_docs/open_questions.md` — undecided questions + candidate options from the literature
8. `agent_docs/codebase_map.md` — where everything lives in the repo
9. `agent_docs/test_log.md` — what was checked/tested + results
10. `README.md` and `dataset/README.md` — confirmed scope and dataset facts
11. `research/papers/README.md` — which analysis covers which paper
12. `research/design_proposals/` — AI-written design proposals (not decisions)

**At the END of every session**, update `changelog.md` and `current_task.md` (and
`milestone_log.md` / `decisions.md` / `open_questions.md` / `test_log.md` / `codebase_map.md` if they
changed). The exact steps are in `session_protocol.md`.


## 2026-11-11 owner-approved layout amendment

The owner replaced copy-only archiving with canonical version folders and deferred hash-verified duplicate cleanup. Unique files and notebooks have moved: versions/pilot50/ and versions/k400/. Shared src/configs/web stay at root; shared/models/ and shared/dataset_index/ hold one shared asset/index set. Read versions/README.md and versions/RUN_AND_SHOW.md before using older commands above. Default demo outputs are now version-specific. Raw videos and the existing raw-video ZIP remain untouched. No k600 folder/data/config exists. Python/tests/demos after this migration are not run by the assistant; await owner PC outputs before duplicate removal. AGENTS.md and .gitignore are not edited; git mutations remain prohibited.


---

## 2026-11-11 cleanup completion supplement

Canonical version consolidation and reviewed cleanup are complete: 2,053 redundant files and 194 empty directories removed with retained hash/count verification. Root work/ and notebooks/ no longer exist; use versions/README.md and versions/RUN_AND_SHOW.md. Owner PC pytest reported 238 passed; both real demo artifacts/browser viewers verified. Assistant Python and post-cleanup full pytest were not run. Raw videos/upload ZIP remain in their protected old locations; k600 is absent. Ignore/publishing policy still awaits owner review; no git mutation.


## 2026-11-11 owner-approved publishing scope

The owner approved a scoped commit and push to the configured remote: source, tests, notebooks, documentation and safe aggregate research summaries may be published. `.gitignore` selectively keeps version data, derived features, checkpoints, run/demo state, the full dataset index, and model assets local. Never publish those protected artifacts. The workspace `AGENTS.md` remains untracked and is not included.
