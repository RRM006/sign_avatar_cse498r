# milestone_log.md — Big-Picture Status Board

## 2026-12-17 - Lab PC needs only the raw videos and FinalSheet2 (ADR-0054, ADR-0055)

Owner decisions: FinalSheet2 `Names` is the real meaning of each video; the Lab PC makes the Model A
input sentences, a fresh train / validation / test split and the features itself. On the real data
here: 3,378 different input sentences (rules identical to November), a leak-free split (3,940 / 612
/ 458) with no earlier-used video in the test set; 168 tests, a 40-video chain and the app
end-to-end check pass (CPU). ADR-0055: the folder is now `bdsl_avatar_lab/` (Lab PC path
`~/bdsl_avatar_lab`), with `kaggle400_run1_reference/` kept and `old_unused_files/` set aside; `docs/`
is 5 short guides and the README gives every command in order; the README commands were checked in
a Linux-style shell. Still nothing on the Lab PC.

## 2026-12-16 - Complete local Lab PC workflow delivered; Lab PC is the official platform (ADR-0053)

Owner decisions: the Lab PC does the official training, evaluation, the one final test and the
results (G27); the videos go into `lab_pc/data/raw_videos` (G28); the manual guide is saved (G29).
`lab_pc` gained a fixed video-name check (Index 0-332/784-5460), a spreadsheet hash check, a second
final-test record, a Study results view in the app, a results export and
`docs/MANUAL_SETUP_GUIDE.md`. 156 tests and a 40-video chain pass here (CPU). Still nothing on the
Lab PC: no Ubuntu, GPU, full-dataset, training, evaluation or final-test result yet.

## 2026-12-15 (later) - One-command Lab PC run delivered; still not run there

`lab_pc/run_all.sh` runs setup, checks, preparation, training on both GPUs and the validation report
by itself (ADR-0052); the app was redesigned; the folder talks only about the Lab PC. 142 tests pass
here (CPU). No Ubuntu, GPU, full-dataset, training or evaluation result yet.

## 2026-12-15 - Lab PC folder adapted to the real Lab PC (two RTX 3090); still not run there

Owner reported the Lab PC (Ubuntu 24.04.5, two RTX 3090, driver 580, i9-14900K, 62 GiB). The folder
now picks one GPU per process, can run two training jobs on different models, and checks storage;
a 15-part execution guide was written (ADR-0051). Re-verified on Windows/CPU: 132 tests, 40-video
subset, app in the browser. Lab PC phases: 0 IN PROGRESS (copy the new version), 2-3 facts partly
collected, others NOT STARTED. No Ubuntu, GPU, full-dataset, training or evaluation result yet.

## 2026-12-14 - Lab PC track started; folder built, Ubuntu work not started

The owner started a local Lab PC track (ADR-0049). `lab_pc/` was built and verified on the
Windows desktop, CPU only: 112 tests pass; a 30-video real-data subset ran end to end with features
identical to the Windows set; the app passed 17/17 end-to-end checks and a browser check.
Guided execution started: Phase 0 (USB copy) IN PROGRESS, Phases 1-15 NOT STARTED
(`lab_pc/agent/LAB_PC_EXECUTION.md`). No Ubuntu, GPU, full-dataset, training or evaluation result
exists yet. Kaggle repair/V2 is paused, NOT_RUN. Full-study models, results and the paper remain open.

## 2026-11-30 - Session paused; repaired and V2 Kaggle runs NOT_RUN

Owner confirms neither `KAGGLE_TRANSPORT_REPAIR_20261129` nor `KAGGLE_READY_V2_20261129`
has been run on Kaggle. V2's saved local verification reports 17 regression checks PASS, ten
compiled notebooks and zero executed cells; this record was read, not rerun today. Existing local
feature preparation/package PASS remains historical evidence. No training, GPU acceptance,
final score or research milestone completed in this documentation-only session.
Next session may resume at V2 preflight or follow another owner-selected task. See current_task.md;
older launch/upload/monitor instructions below are historical, not a direction to run now.

## 2026-11-29 - Kaggle bootstrap transport recovery pending remote verification

Owner hit source ZIP transport mismatch before training. Local original archive/upload hashes PASS.
Exact-byte code recovery kit plus ten patched wrappers ready; 14 local transport tests/code compile
PASS. Owner must attach the extra private code-only input and rerun notebook 00. Cloud preflight/
training remain unmeasured; full local feature preparation stays PASS and unchanged.

## 2026-11-29 21:09 - Work cleanup complete without changing prepared data

Reversible quarantine: 1,554 files/90,207,488 bytes, all moved hashes PASS, no deletion.
Current verified Kaggle package still 3,491 matching payloads. Five permission-denied test-temp
directories left unchanged. Ready next action remains private upload and actual notebook 00.

## 2026-11-29 13:24 - Full local corpus and Kaggle handoff PASS

3,456/3,456 features; QC/data freeze/train-only preprocessing/package verification PASS. Owner
operator final report PASS, original workbooks/old locks unchanged. Verified local upload ZIP ready.
Next milestone: actual private Kaggle preflight and training; all learned model results remain pending.

## 2026-11-29 Session 38 - Live operator selection repaired

Older 08:37 PID 11216 is active; newer 08:41 PID 5072 failed on a shared-intermediate WinError 32.
Monitor/launcher now discover all operators and protect future runs with an exclusive handle.
Seven focused regressions and real duplicate guard PASS. 1,326 saved features audit PASS.
Next: monitor the existing job to package verification; full study training/results still pending.

## Owner resume and operating handoff - 2026-11-29

Actual owner job started 08:41 local; PID 5072, extract_full running, count increasing, 310 tests
PASS in 53.55s. Local data preparation is still incomplete, not a completed model study.
Standalone Word guide and separately verified 11-page PDF delivered with recovered code/notebook
ZIP download. Read-only watch helper parse/once checks PASS. Next: monitor the existing job through
actual package verification PASS, then user Kaggle workflow. No new ML metric/final attempt.

## Morning execution evidence - 2026-11-29

310 tests PASS; full manifest/draft split complete. Extraction 1,103/3,456 files independently
audited PASS before reboot interruption; 2,353 remain. No final operator report/data freeze/package.
Background ResumeAndPackage/status tools written and audit/parse/dry-run checked. Actual resumed
execution pending owner terminal; no new per-part go. See OVERNIGHT_RECOVERY_2026-11-29.md.

## Latest execution - 2026-11-29

P02 real-corpus adapter now PASS (5,010 rows). P03 resumable audit has 1,342 cached records but
failed atomic Windows cache replacement; full features/freeze/package remain incomplete. Recovery
patch/tests written, runtime verification pending. One owner action PrepareAndPackage now chains
the remaining local work. Complete P00-P16 status table: P00_P16_REMAINING_WORK_STATUS.md.

## Current full-study evidence - 2026-11-29

Owner-PC engineering Verify PASS: MEASURED 304 tests in 51.35s; Python/CLI and ten notebook
schema/code-compilation checks PASS. No notebook cell execution or research test-set scoring.
Protected hashes unchanged; 130 delivered code payloads match. Preparation remains next:
full features/QC/data freeze/train-only preprocessing, then actual feature-package creation.
Training, Kaggle acceptance and final study results remain NOT_RUN. No new go required.

## Active full-study supplement - 2026-11-28

ADR-0047 authorises implementation through P16. Code/notebooks/guide/operator handoff is written;
runtime acceptance remains INCOMPLETE. Current Python launch fails on the agent connection, so
new pytest/notebook execution/full features/training/final metrics/VRM playback are NOT_RUN.
Ten notebook JSON checks, two JS syntax checks and five PS/native regressions PASS. Actual
feature-upload package NOT_CREATED. Next is owner-PC Verify, then Prepare and Package.
See FULL_V1_IMPLEMENTATION_STATUS.md; do not promote source creation to a measured research milestone.

> This answers one question: **"Where are we in the whole project right now?"**

**Status keys:** ⬜ Not started · 🟨 In progress · 🟦 Blocked · ✅ Done · ⛔ Retired

**Last updated:** 2026-11-28 (active supplement below; historical status board retained)
**Current phase:** Phase 4 started 2026-10-23 with milestone 11a (kaggle400 run 1: done; commits `933e903` and `b705768` and the Session 10 project-memory update pushed 2026-10-24). Phase 3 — 5-day prototype — is still open for milestone 8 (milestones 5–7 done 2026-10-22; milestone 8 code done and run in TEST mode only, ADR-0025; milestones 9–10 done 2026-10-22; real team review of the pilot drafts pending). The design was approved in principle on
2026-10-22 (ADR-0014–0021). Each step starts only on the owner's explicit go.

---

## Milestones / modules

Implementation milestones will be added once the owner chooses a design. The deliverable they must
lead to: report + literature review + trained model + results, aimed at a publishable paper (ADR-0007).

| # | Milestone / Module | Status | "Done" means (testable) |
|---|--------------------|:------:|--------------------------|
| 0 | Project folder bootstrap | ✅ | `CLAUDE.md` + `agent_docs/` exist; materials are in `research/` and `dataset/`; `templates/` removed; file counts verified (see `test_log.md`, 2026-09-27) |
| 1 | Initial literature review | ✅ | Owner declared it complete, 2026-09-27 (ADR-0012). 6 papers analysed + 2 comparisons; wrong context removed |
| 2 | Scope questions answered | ✅ | A1–A3 answered and recorded (ADR-0007), 2026-09-27 |
| 3 | Initial dataset understood | ✅ | B1–B6 answered and recorded (ADR-0008, ADR-0009), 2026-09-27. Left open: signer count (B7), split definition (B8) |
| 3b | Read-only repo + dataset re-audit | ✅ | Done 2026-10-21. Measurements in `test_log.md` (2026-10-21); contradictions listed in `research/design_proposals/03_…` §B |
| 4 | Design / pipeline chosen | ✅ | Approved in principle 2026-10-22; recorded as ADR-0014–0021 (owner bullets Accepted, specifics Accepted in principle) |
| 5 | Day 1 — Step 1: env check + config | ✅ | env_report.json with real values; tests pass or failures documented; only authorised files changed. Done 2026-10-22: 8/8 checks pass, 30 tests pass (`test_log.md`) |
| 6 | Day 1 — Step 2: manifest + S1 v0 + pilot50_v1 | ✅ | 5,010 manifest rows; leakage tests pass; 50/50 copies SHA-256 identical; sources unchanged. Done 2026-10-22: all met; S1 v0 2,700/357/319 groups; pilot 40/5/5, option B (ADR-0022) (`test_log.md`) |
| 7 | Day 2 — Step 1: pilot extraction + QC; Step 2: gloss convention v0.1 + G0 drafts (+ team review) | ✅ | 50/50 extracted or failures logged; timestamp irregularity measured per clip; kill-and-resume test passes; 50/50 annotation rows with a status (no row marked reviewed without a real review). Step 1 done 2026-10-22: 50/50 per mode, resume test passed, VIDEO mode chosen (ADR-0023). Step 2 done 2026-10-22: 50/50 rows auto_draft, validation clean (ADR-0024). The team review itself is pending (open_questions G10) (`test_log.md`) |
| 8 | Day 3 — Model A pilot | 🟨 | G0 vs GRU curves + per-item table ("pipeline test") on team-reviewed rows — or, only if the owner decides, a clearly labelled auto-draft pipeline test; resume test passes. Needs G10 (team review). 2026-10-22: code done and run in TEST mode on fake review data (ADR-0025): overfit 1/40 and kill-and-resume pass, 111 tests (`test_log.md`). The real run waits for a real video review |
| 9 | Day 4 — Model B + text ablation + B0/B1 | ✅ | masked-loss unit test; overfit 1 → 40; table vs B0/B1 ("pipeline test"). Done 2026-10-22: masked-loss test passes; overfit 1 → 5.1% of the start loss, overfit 40 beats B0 on train; 3 seeds × {gloss, text}; kill-and-resume identical; 125 tests (`test_log.md`, ADR-0026). Finding: Model B ≈ B0 on held-out clips (G11) |
| 10 | Day 5 — retarget + viewer + end-to-end demo | ✅ | one sentence → video with versioned log; skeleton fallback; limitations written. Done 2026-10-22: sentence 3246 → Model B + B1 side by side (G11, ADR-0027); skeleton MP4 + browser VRM viewer with .webm recording; `demo_log.json` (versions, hashes); round-trip ≤ 3.4° on the real avatar; `LIMITATIONS.md`; 140 tests (`test_log.md`). Not reviewed by a BdSL-competent person |
| 11a | kaggle400 — 400-video Kaggle experiment (owner request 2026-10-23) | ✅ | Step A (folder, code, notebooks, tests, guide) done 2026-10-23 in the AI workspace (209 tests pass there). Step B done 2026-10-23 on the desktop: all 7 script steps PASS (400/400 copies verified, 10/10 split checks, 209 tests, local commit `933e903` not pushed, zip 5.94 GB re-hashed PASS). Step C done 2026-10-23 (account + phone verified, G3 recorded, PRIVATE dataset `bdsl-k400` Version 1: 535 files, 5.94 GB, unzipped by Kaggle). Step D done 2026-10-23: notebooks 00–09 PASS on Kaggle (07 on its second attempt — ADR-0029); outputs downloaded and verified (2,447/2,448 + STATE.json explained); results in `test_log.md` and `kaggle/outputs/RUN1_NOTES.md`. Results committed locally 2026-10-23 as `b705768` (162 files; 210 tests pass on the desktop; not pushed); 2-page run-1 report written (Claude Doc, owner's account). Done when: desktop script passes (copies verified, 10/10 split checks, tests, local commit, zip); private dataset uploaded; notebooks 00–09 run on Kaggle with saved outputs; test evaluated once; RESULTS_SUMMARY.md with measured numbers; results recorded in test_log |
| 11 | Weeks 2–4 — full data, model comparison, evaluation, report | ⬜ | per design doc 04 §G; deadline (TBD — G6). Full-dataset plan drafted as proposal 05 on 2026-10-22; not approved |

---

## Roadmap phases

### Phase 0 — Setup
**Goal:** An organized folder and a living project memory.
**Move on when:** Milestone 0 is done. ✅ (2026-09-27)

### Phase 1 — Research & idea generation
**Goal:** Collect and understand the literature, bring in the owner's ideas and requirements, and answer
the scope and dataset questions.
**Move on when:** Done ✅ (2026-09-27 — ADR-0007, ADR-0008, ADR-0009, ADR-0012).

### Phase 2 — Design & pipeline decision
**Goal:** Choose, with the owner, the end-to-end pipeline.
**Move on when:** Done ✅ (2026-10-22 — design approved in principle, ADR-0014–0021).

### Phase 3 — 5-day prototype (current, in progress)
**Goal:** An end-to-end pipeline test on the 50-video pilot (milestones 5–10).
**Move on when:** Milestone 10 is done or the owner decides.

### Phase 4 — Full-dataset experiments, evaluation and report
**Goal:** Milestone 11. Deadline: (TBD — confirm with owner, G6).
**Started 2026-10-23** with milestone 11a (kaggle400 on Kaggle, owner-approved); proposal 05 as a whole
is still not approved.

---

## Notes
- Nothing is "done" until its testable definition above is met **and** the result is recorded
  (in `test_log.md` where measurement applies).
- Don't start a later milestone early without the owner's go.
- 2026-10-22: notebooks `01_manifest`, `02_extract`, `03_gloss` were added as thin wrappers of the
  Day 1–2 CLI steps (not executed); `00_env_check` ran on Day 1. The Session 6 reports and memory
  updates, along with six earlier commits, were published in Session 7 at `62e719e`.


---

## 2026-11-11 — Session 11 status supplement (append-only)

- Research phase ও পুরোনো milestones-এর status পরিবর্তন করা হয়নি; milestone 8-এর real gloss-review blocker বহাল। নতুন model training বা final evaluation হয়নি।
- Version overview/data-copy কাজ সম্পন্ন: দুইটি version, 1,899 copied files, সব source/copy SHA-256 identical। পাঁচটি overview/run/how-to documentation file-ও তৈরি হয়েছে।
- Version-aware demo implementation ও tests লিখিত; runtime acceptance **not run**, Gate 7 pending। ADR-0030 **Proposed**।
- k600 **not started**; কোনো folder/config/data নেই। `/versions/` ignore rule owner-এর হাতে; assistant কোনো git add/commit/push করেনি।
- এটি dated supplement; পুরোনো status board historical অবস্থায় অক্ষত রাখা হয়েছে।


---

## 2026-11-11 — Local engineering acceptance supplement

Version consolidation and reviewed redundant cleanup completed. Owner PC full pytest: 238 passed before cleanup. Real pilot50/k400 checkpoint demo artifacts and both canonical browser viewers verified; pilot regression matches. Post-removal hashes/counts verify canonical data retained. Assistant Python execution/post-cleanup full pytest not run.

This closes the local folder migration/cleanup work, not a new research milestone. Human-reviewed Model A/BdSL expert validation remains open; no new training/final evaluation or k600 experiment.

## 2026-11-28 - Active full-dataset workflow supplement

- Phase 0 inspection and requested rules/tracking updates complete (MEASURED checks in test_log.md).
- Research roadmap Phase 4 remains active; the first kaggle400 experiment is complete. No new
  training, evaluation, full-corpus feature extraction or k600 work occurred in this inspection.
- ADR-0032 makes FinalSheet2 Names/Index the owner-confirmed real corpus gloss source. Milestone 8's
  old review gate is superseded for new work, not marked completed. Historical TEST/G0REF evidence
  and the absence of independent linguistic validation are unchanged.
- ADR-0033 removes inherited blockers while retaining the owner's current explicit phase/action gates.
- Next: Phase 1 fix-first list when the owner asks to continue. Models/split/schedule and proposal 06
  remain undecided/not written. See PROGRESS.md and full_dataset_workflow_requirements.md.

## 2026-11-28 - Phase 1 assessment complete

Owner authorised Phase 1. Fix-first assessment and tracking completed; thirteen corrections are
proposals with ESTIMATE/UNKNOWN effort, not accepted design choices or completed implementation.
No research metric, experiment or runtime-test result changed. Next: owner OK for Phase 2 discussion;
recommended first topic is G24 input-text/gloss mapping. Proposal 06 remains unwritten.

## 2026-11-28 - Phase 2 discussion started

Owner authorised "Phase 2 go". Topic 1 is G24/F02 (separate normal-Bangla input versus confirmed
gloss). Answer and design choices pending. No research metric, training or implementation milestone
changed; proposal 06 remains unwritten.

## 2026-11-28 - Phase 2 synthetic pairing step complete

Owner answered B and explicitly requested synthetic pairs with the latest no-blank/near-copy rule
(ADR-0035). MEASURED: 5,010 rows, expanded 1,548, same_as_gloss 3,462, blank 0. Derived workbook,
random sample, full same-as-gloss list and draft leakage-component split saved under work/paired_dataset/.
Independent saved-XLSX/CSV/disjointness checks PASS; original workbook and historical lock unchanged.
Video/human review remains unperformed. No new training or model metric; model-loader integration
is pending. Phase 2 discussion continues on model scope. PHASE2_DISCUSSION_PLAN.md is not proposal 06.

## 2026-11-28 - Phase 2 model-count scope answered

OWNER-CONFIRMED ADR-0036: existing Model B is included in the requested three/four learned motion
models; B0/B1 are additional baselines. Final families/count remain pending; no training milestone
or result changed. Next discussion is actual deadline (G6), then current Kaggle constraints.

## 2026-11-28 - Phase 2 available-time constraint answered

OWNER-CONFIRMED ADR-0037: one-week delivery window. ESTIMATE endpoint around 2026-12-05;
exact institutional cutoff UNKNOWN. No model family, training milestone or score changed.
Next discussion: current Kaggle GPU options/remaining quota; feasibility remains unbenchmarked.

## 2026-11-28 - Phase 2 quota answered; models proposed

MEASURED owner-reported account snapshot: 30h available of 30h (ADR-0038), exact GPU/throughput
UNKNOWN. Proposed core study is Model B + attention BiGRU + compact Progressive Transformer
adaptation, with B0/B1 additional; fourth frozen BanglaBERT-small option offered. Owner choice
pending. No new model implemented/trained, no benchmark or result, no proposal 06 approval.

## 2026-11-28 - Phase 2 learned model families selected

OWNER-CONFIRMED ADR-0039: Model B, attention BiGRU motion seq2seq and compact Progressive
Transformer adaptation; B0/B1 additional, Model A separate. Required three seeds retained.
No training milestone or model score changed. Exact settings/runtime fit pending. Next: intended
rendered output, retaining accepted avatar scope unless owner explicitly changes it.

## 2026-11-28 - Phase 2 avatar deliverable selected

OWNER-CONFIRMED ADR-0040: VRM avatar with common settings, labelled model panels, real reference
and skeleton debug. No generative-human scope or rendering implementation milestone changed.
Next is long-sequence policy; saved manifest/config evidence inspected, no runtime benchmark.

## 2026-11-28 - Phase 2 full-sequence strategy selected

OWNER-CONFIRMED ADR-0041: complete sentence/video pairings, length-aware batching/masks and
smaller long-clip batches. Exact settings and GPU fit unmeasured. No extraction/training/result
milestone changed. Next discussion is actual reviewer availability; review remains unperformed.

## 2026-11-28 - Phase 2 reviewer availability answered

OWNER-REPORTED ADR-0042: a BdSL-competent reviewer is available during the delivery window.
Actual review NOT_PERFORMED; protocol/role/count pending, no data validation milestone completed.
Next is concrete planned private Kaggle contents/audience; no upload or sharing action authorised.

## 2026-11-28 - Phase 2 private package scope selected

OWNER-CONFIRMED ADR-0043: derived motion, text labels/metadata and code/config/notebooks,
private owner-only. No raw video/image/face mesh or personal reviewer details. Package audit/export/
upload and all external permission actions remain later; no data/model milestone changed.
Next is optional direct-input ablation scope, then UI choice and proposal 06 for review.

## 2026-11-28 - Consolidated proposal 06 review draft complete

Owner requested everything together now (ADR-0044). Full plan created; MEASURED structure check
18 parts with all 11 required fields each. Current/proposed command status explicit; remaining
optional defaults await one plan review. No model/training/result/Kaggle-package milestone completed.

## 2026-11-28 - CSE498R report deliverable

Report production authorized directly by the owner. Created a complete local LaTeX source
folder and a 46-page PDF with five chapters, three appendices, nine figures, ten tables and
17 references. The PDF uses the shared manuscript and ReportLab; TeX compilation remains
unverified because the offline bundle is absent. Structural source checks and PDF review
completed. This does not complete the pending full-data training/comparison milestone or
change any proposal 06 approval gate.

## 2026-11-28 - Original-template report revision complete

Owner requested unchanged original-template formatting, actual output images and 60-70 pages.
Revised deliverable: 65-page PDF, complete Overleaf source and native template-style DOCX,
21 figures / 18 tables / 17 references, no appendices. All 53 original Word styles and defaults
retained; PDF and archive checks PASS. TeX compilation/Word rendering unavailable and unverified.
No new training, inference, final evaluation, human review or dataset-package milestone completed.

## 2026-11-28 - Report rebuilt with actual 3D avatar output

Directly authorized documentation/rendering task complete: original front paragraph order and
signature spacing restored, exact uploaded template hash matched, verified 68-page report with
22 figures / 19 tables / 17 references. Fifteen real VRM captures from existing motion exports
saved under versions/report_captures/2026-11-28/. Current rig checks labelled separately.
All PDF pages reviewed and file integrity checks PASS. TeX compilation/Word rendering unavailable.
No training, new prediction, final scoring, expert review or full-dataset implementation milestone.


## 2026-11-28 - Proposal 06 approved; P01 runtime acceptance incomplete

ADR-0045: owner supplied go after the Kaggle walkthrough and plan/P01 prompt. P01 source changes
and focused regressions written, including safe B1 empty-pool handling and state/hash ordering.
MEASURED PowerShell syntax/whitespace/protected-hash/archive payload checks PASS; 98 allowlisted
source files in review snapshot. Python interpreter could not launch; tests/imports are NOT_RUN.
P01 is not fully accepted or a new trained-model result. Further data/model/notebook/package work
remains later approved steps; plan reapproval is unnecessary.

## 2026-11-28 - P01 owner run exposed one empty-B1 logging regression

MEASURED saved owner run: Python/imports PASS; 265 tests passed, one failed in 50.82s. Fixed the
empty-B1 metric-schema/logger KeyError and strengthened existing regression assertions. Assistant
focused retry could not launch Python; post-fix pass/fail remains UNKNOWN. P01 acceptance pending
owner rerun, no new model/feature/review milestone or new design decision.

## 2026-11-28 - P01 cumulative technical checks complete

MEASURED owner suite: 266 passed in 44.72s, Python/imports/snapshot PASS. Git warning false-failure
fixed; five native regressions PASS, actual Git exit 0, protected hashes unchanged. No Python
source changed after the passing suite; 100-source-payload current archive verified. Original
wrapper FAIL preserved; cumulative completion.json PASS, full-wrapper post-fix replay NOT_RUN.
P01 complete, next P02 only after owner go. No new trained model or research score.
