# open_questions.md - Undecided Questions + Candidate Options

## Lab PC track - 2026-12-14

The open "next task" from the 2026-11-30 session close is answered by ADR-0049: the owner started
the Lab PC track. Kaggle repair/V2 stays paused and NOT_RUN. Since ADR-0055 (2026-12-17) the Lab PC
folder is `bdsl_avatar_lab/` (formerly `lab_pc/`); older entries below keep the old name.

### G30. Keep the rule that videos used by earlier experiments never go into the test set? - OPEN (asked 2026-12-17)

`bdsl_avatar_lab/config/prior_exposure.yaml` lists the 485 videos that kaggle400 (400), pilot50 (50)
and the public 50-clip sample (50) used. The Lab PC split keeps every group containing one of them
out of the test set (798 rows with their groups; 0 in test on the real data). It is kept as the
research-preserving default and was explained to the owner twice; the owner has not answered
("Keep the rule" / "Remove the rule"). Removing it would change the split (a method change).

### G31. Commit and push the Lab PC changes? - DEFERRED by the owner (2026-12-16: "Not now")

All Lab PC work since commit `2e22965` is uncommitted (Git sees `lab_pc/` as deleted and
`bdsl_avatar_lab/` as new). Commit only when the owner asks; `kaggle400_run1_reference/`,
`old_unused_files/`, `data/metadata/` and `src/labpc/sentence_rewrites.json` stay git-ignored.

### Answered 2026-12-17 - Lab PC data and folders (ADR-0054, ADR-0055)

- What does FinalSheet2 hold, and where do Model A's Bangla inputs come from? `Names` is the real
  meaning of each video; no new human meanings are coming; the Lab PC makes one input sentence per
  meaning itself (ADR-0054).
- Ship the November split and paired files, or make everything on the Lab PC? Everything on the Lab
  PC from the raw videos and FinalSheet2 only; fresh split (ADR-0054).
- Folder names, the Kaggle 400 folder, the junk folder, a short README and short docs (ADR-0055).

### G27. Which platform gives the official full-study results and the one final-test attempt? - ANSWERED 2026-12-16 (ADR-0053)

Owner: the Lab PC, for the complete official workflow (training, evaluation, final test, results).
Checked against the records; the protocol is unchanged (test once in total, after the freeze). The
Kaggle full-study path stays paused and never runs a final test for this study. LPD-10 is now
owner-confirmed. Details: `lab_pc/docs/OFFICIAL_RESULTS_AND_FINAL_TEST.md`.

Original question: Kaggle (paused, NOT_RUN) and the Lab PC (ADR-0049) each have a training path
and a final-test ledger. The test set may be used once in total, not once per platform.

### Answered 2026-12-15 - Lab PC delivery (ADR-0052)

Asked and answered in chat: MediaPipe version (keep stable 0.10.35), UI texts (clean professional
redesign), Windows mentions (none inside lab_pc guide and notes), how the Lab PC steps run (one
command `bash run_all.sh` + short guide). Recorded as ADR-0052.

### G29. Save the manual steps as a file in lab_pc? - ANSWERED 2026-12-16 (ADR-0053)

Owner: "Save for now." Saved as `lab_pc/docs/MANUAL_SETUP_GUIDE.md` (17 steps, every command with
where / what / expected output / what to do on errors); the Lab PC setup is not executed for the owner.

### G28. Lab PC facts still unknown (partly answered 2026-12-15; data locations answered 2026-12-16)

Update (2026-12-16, ADR-0053): the owner copies the raw videos by hand into
`lab_pc/data/raw_videos/` (all 5,010 files); `FinalSheet2.xlsx` already ships in
`lab_pc/data/metadata/`. Still unknown: sudo rights, proxy, home quota, the big drive's file
system, overnight use, other GPU users.

Update (2026-12-15, later): the raw video folder no longer has to be known in advance;
`bash run_all.sh` finds it and saves it in `config/lab_pc.yaml`. Still unknown: sudo rights, proxy,
home quota, the big drive's file system, overnight use, other GPU users.

Answered by the owner's command output (2026-12-15): Ubuntu 24.04.5, kernel 6.17; two RTX 3090 24 GB;
driver 580.196.07 ("CUDA Version: 13.0", so the CUDA 13 PyTorch build); i9-14900K, 32 threads;
62 GiB RAM; `/` 115 GB free; a 2.7 TB drive at `/media/dhrubo/df`; Python 3.12.3; no uv; no nvcc.
Still unknown: sudo rights, proxy, home quota, the raw video folder path and .mp4 count, the big
drive's file system type, overnight use, other GPU users. Original text:

To be collected by the owner at the Lab PC (Phases 1-3): Ubuntu version; sudo rights; internet or
proxy; NVIDIA driver version (580+ allows the CUDA 13.0 PyTorch build, 525-579 the cu126 build,
below 525 setup stops); CPU threads, RAM, free space and home quota; raw video folder path and
.mp4 count; whether the PC may run unattended overnight; other GPU users. Also unmeasured: the RTX
3090 with the CUDA 13 PyTorch build (expected to work, not proven), and extraction and training
speed on the Lab PC. The time estimates given to the owner stay ESTIMATES until measured.

## Session-close status - 2026-11-30

Owner confirms both repair kits (`KAGGLE_TRANSPORT_REPAIR_20261129` and
`KAGGLE_READY_V2_20261129`) are NOT_RUN on Kaggle. This resolves whether a successful
repair retry may be assumed: it may not. Remote source transport recovery, dependency/CUDA
compatibility, measured GPU timings and actual model outcomes remain unverified.
The next task is intentionally open: resume this Kaggle work or follow another owner instruction.
No new design question requires an answer before this session can close. Preserve earlier evidence;
if Kaggle resumes, obtain actual V2 notebook-00 logs and current input state first.

## Kaggle source transport issue - 2026-11-29

Confirmed owner bootstrap fails source_snapshot.zip integrity predicate, but local release remains
byte-correct. Unknown remote condition: missing file, directory, wrong size or changed hash. Kaggle
ZIP ingestion can extract archives, but the exact mounted contents have not been observed.
Prepared exact-byte source recovery and patched wrappers with 14 local tests PASS. No data/model
identity change or weakened checks. Next evidence: actual patched notebook 00 output with both
private datasets attached. No cloud training or final evaluation is claimed complete.

## Work cleanup result - 2026-11-29 21:09

Reversible cleanup completed for 1,554 readable generated/superseded files; five old pytest_tmp
directories were permission-denied and retained, exact paths in cleanup_records SKIPPED.csv.
No permission changes or escalation attempted. These retained test temp folders do not alter
the verified dataset/package. Current cloud upload/preflight status is still not inspected.
Suggested dataset title BdSL Full V1 Derived Features; owner has not separately confirmed title.
An extra historical paired-artifact check found verification_report.json has a stale digest in
its old ARTIFACT_MANIFEST.csv (report last edited 2026-11-28 23:56, manifest 11:13). Thirteen other
paired artifacts match. Canonical XLSX and the actual Kaggle package manifest pass; cleanup did
not change this report. Recorded for future provenance maintenance, no manifest rewritten here.

## Local preparation resolved - 2026-11-29 13:24

ResumeAndPackage final PASS. All 3,456 targets, QC/freeze/train-only preprocessing and actual
Kaggle feature package verified. Local upload ZIP is ready; no preparation restart needed.
Remaining unknowns: actual Kaggle environment/GPU/quota/performance, model learning/metrics,
rendered full-study comparisons and real human review. QC signer-disjointness remains UNKNOWN;
segment recall is not exhaustive. No cloud training or final scoring has occurred.

## Latest monitor incident resolved - 2026-11-29 Session 38

The stopped message referred to newer PID 5072 only. Its actual report now exists: extract_full
failed on WinError 32. Older PID 11216 remains active. Two operators shared generated intermediate
paths; precise Windows file-handle owner was not captured. Do not infer a new reboot from this.
Monitor/discovery and duplicate guards corrected, seven regressions PASS, independent 1,326-file
audit PASS. Current next action is monitoring the existing 08:37 job, not launching another copy.
Overall QC/freeze/package/model outcomes and remaining completion time are still unmeasured.

## Owner run confirmed and handoff delivered - 2026-11-29

Owner resume is now RUNNING, no longer pending launch. PID 5072 and increasing saved feature counts
confirmed; 310 resumed tests PASS in 53.55 seconds. Full extraction finish time remains ESTIMATE,
later QC/preprocessing/package duration UNKNOWN. Final package/model results still absent.
Crash notification resolved as optional local monitor and best-effort beep; no phone/offline alert.
After reboot the owner checks status and relaunches once if absent/uncompleted. Standalone runbook
and durable Word/PDF/code-ZIP download identities delivered. No new model/design decision or ADR.
Underlying overnight reboot cause, actual current Kaggle quota and actual linguistic review remain
UNKNOWN. Native Word pagination unverified; independent PDF pages visually verified.

## Morning overnight status - 2026-11-29

Previous manifest replacement recovery is now verified by owner 310-test PASS and complete manifest.
Current gap is extraction interrupted by an unclean Windows reboot near 02:59. Exact underlying
cause UNKNOWN. Saved 1,103 features pass independent integrity audit; no need to discard/re-extract.
2,353 remain. New background/resume helpers are ready but actual owner launch/recovery is pending.
No new approval needed; keep original test/asset/privacy boundaries. Full package/model/cloud
results and real human review remain unmeasured.

## Latest actual runtime issue - 2026-11-29

Prepare run 20261129T001658703 reaches P02 PASS but fails manifest cache replacement with WinError 5.
1,342 valid cache entries remain. Windows retry/batched-cache patches written; actual recovery and
new Python tests are pending owner execution. Do not assume the external denial cause from the code.
Scope question resolved by owner clarification: all remaining P00-P16 work, not only a guide;
existing ADR-0047 applies, no new go. Next normal-terminal command: -Action PrepareAndPackage.

## Current runtime evidence - 2026-11-29

Owner-PC Verify is resolved PASS: 304 pytest tests, CLI/Python and ten notebook schema/Python
compilation checks passed. Current code matches the handoff archive; no new approval is needed.
The assistant connection still cannot launch Python; run preparation in the working owner terminal.
Full extraction/QC/device/throughput/package/model quality and actual human review remain unmeasured.
Next evidence needed: tools/run_full_v1.ps1 -Action Prepare report and its actual derived artifacts.

## Active implementation amendment - 2026-11-28

- ADR-0047 answers remaining implementation scope through P16; do not ask for another go.
- Current runtime gap: agent Python launch denied; owner-PC current Verify result is needed.
  New pytest/notebook/feature/training checks are NOT_RUN, not inherited from the old P01 pass.
- Full extraction throughput/QC/eligible split, Kaggle device/versions/VRAM/epoch time and model
  quality remain UNKNOWN. Feature-upload package has not been built.
- Pinned local LaBSE and optional Gradio availability UNKNOWN; no dependencies/assets downloaded.
- Actual linguistic/hand-side/mirroring/segment review remains NOT_PERFORMED. Reviewer availability
  does not answer those measurements. No back-translation score is supplied without an independent evaluator.
- Final test remains NOT_ATTEMPTED; exact freeze/ticket action is deliberately separate from code checks.

## Active owner-policy update - 2026-11-28

Latest: proposal 06 approved, P01 go supplied (ADR-0045). Do not ask for plan approval again.
P01 technical acceptance is complete from cumulative evidence: owner suite 266 passed, Python/imports/
snapshot PASS, actual Git exit 0 and five native wrapper regressions PASS. Original warning-induced
FAIL report preserved; separate completion.json records the evidence. P02 awaits its owner go.

ADR-0032: FinalSheet2.xlsx Names/Index is the real corpus gloss source. G10 is superseded as a
mandatory training/planning gate; an independent human/expert review has not thereby occurred.
ADR-0033 removes inherited blockers, including the old review/dirty-tree/post-cleanup handoffs.
Current implementation still contains the old guards; this mismatch belongs in the fix-first list.
Explicit new phase approvals, test-once protocol, source protection and action permissions remain.
G14's old clean-tree refusal is superseded as policy; actual provenance must still be recorded.
G21's demo engineering acceptance and G22's selective publication scope were completed on
2026-11-11; older pending statements below are historical. Post-cleanup pytest is still unmeasured
and optional for starting this workflow. G2/G8/G9 are unresolved technical measurements, not new
administrative gates. Current owner-reported Kaggle quota is 30h available of 30h (ADR-0038);
exact accelerator/throughput remains UNKNOWN. The older October snapshot below stays historical.

### G26. B1 no-safe-candidate fallback and historical impact

Phase 1 MEASURED source inspection: train_gloss2motion.py::b1_pool falls back to different-index
clips/all train items if no unrelated candidates exist. Hash/shared-segment exclusions can thereby
be undone. The non-pilot demo adds a later check; shared helper and evaluator paths need separate
inspection/tests during approved implementation. Historical branch activation and score impact
UNKNOWN; no observed leakage is claimed. Proposed correction: explicit unavailable retrieval
with coverage, without substituting related motion. Not a phase gate.

### G24. Separate natural-language source versus FinalSheet2 gloss target - ANSWERED

Answered 2026-11-28 (ADR-0035): owner chose B, no separate normal-Bangla source. Synthetic
Bangla_Sentence -> original Names is the intended Model A task. No blanks or invented content;
short/incomplete/uncertain phrases remain same_as_gloss, with grammar corrections labelled expanded.
Report both types separately and declare synthetic-input results. Derived workbook and review lists
created under work/paired_dataset/; source unchanged. Do not ask this source question again.
Human/video review is unperformed; natural-human-input generalization cannot be claimed.

### G25. Final full-dataset comparison and package scope details

Latest clarification (2026-11-28): owner requests a practical Kaggle/notebook/results/demo explanation
before plan approval. See KAGGLE_OWNER_WALKTHROUGH.md. No approval was received by this request;
after explaining, ask once for Plan approved - P01 go. Do not restart serial design questions.

The owner requested feasibility assessment of attention RNN, Progressive Transformer, pretrained
Bangla encoder/decoder and diffusion/VQ-VAE candidates, retaining Model B/B0/B1. The core family set
is now selected in ADR-0039; avatar rendering chosen in ADR-0040 and full-sequence strategy in
ADR-0041. Exact sizes/settings, export/UI
details and final study freeze remain
open. A duplicate-aware paired-data draft split
exists (PHASE2_DISCUSSION_PLAN.md); unknown shared segments remain a limitation. Deadline (G6), current Kaggle quota (G3),
review availability and exact approved upload contents are Phase 2 discussion topics. Existing
kaggle400 test results cannot serve as an unseen final evaluation for modified models.

The requested order and package contents are in full_dataset_workflow_requirements.md (ADR-0034).
Model-count scope ANSWERED (2026-11-28, ADR-0036): owner accepted the recommendation to include
existing Model B in the three/four learned motion models. B0/B1 remain additional baselines.
Family set ANSWERED (ADR-0039): owner accepted the recommended core three, Model B + attention
BiGRU + compact Progressive Transformer adaptation; B0/B1 additional, Model A separate.
No required fourth pretrained model. G6 one-week window and current quota are already answered.
Rendering ANSWERED (ADR-0040): owner chose A, VRM avatar with common settings, model labels,
real-video reference and skeleton debug. No photorealistic generated-human scope selected.
Length strategy ANSWERED (ADR-0041): owner chose full sentences, length-aware batching/masks and
smaller long-clip batches; no arbitrary cuts or silent truncation. Exact memory/batch/limit settings
and full-data GPU fit remain UNKNOWN. Reviewer availability ANSWERED (ADR-0042): owner reports a
BdSL-competent reviewer available this week. Actual review NOT_PERFORMED; role/count/protocol and
text-review capability TBD, without public personal identifiers or invented qualification evidence.
Private-package scope ANSWERED (ADR-0043): derived motion + Names/synthetic Bangla/type/split
metadata + pinned code/config/notebooks; no raw video/image/face mesh or personal reviewer data;
private owner-only access. Actual prepared/verified upload still needs later explicit OK.
LATEST OWNER UPDATE, ADR-0044: supply all remaining recommendations/full plan together now;
do not ask further serial A/B questions. Proposal 06 includes proposed defaults for optional direct
input/UI/retrieval, technical settings/evaluation/review protocol and timeline, for one review.
These are not accepted until the owner approves/changes the concrete plan. Actual runtime, final
QC/split and reviewer protocol details retain their documented UNKNOWN/proposed status.

> Everything still **unclear, missing or undecided**. An AI must **ask rather than guess** on any of
> these. When the owner answers one, record the decision in `decisions.md` (ADR) and move the item to
> "Answered" at the bottom with the ADR id.
>
> "Candidate options" are ideas found in the paper analyses (`research/paper_analyses/NN`) and the
> design proposals (`research/design_proposals/`). They are **proposals, not decisions**.

**Last updated:** 2026-10-24 (Session 10: G20 answered; open items remain in §G)

---

## Scope (settled — ADR-0007)
Text sentence → BdSL avatar only; sentence-level translation with BdSL grammar/word order; deliverable
is report + literature review + trained model + results, aimed at a publishable paper.

---

## B. The initial dataset — answered 2026-10-22

### B7. How many distinct signers? (from B3)
- **Evidence:** One signer per clip (owner, ADR-0008). The total number of distinct signers is
  unverified.
- **Why it matters:** A signer-independent split is only possible if signer identities are known.
- **2026-10-21:** No signer field exists in any sheet or filename. The old SESSION_LOG's "~5–7 signers"
  is a visual estimate from 100 thumbnails, so it is unverified. Index blocks differ in orientation and
  resolution (e.g. all 350 low-res clips are in Index 3675–5415), but blocks are **not** signers. See F4.
- **Status:** Answered 2026-10-22 — not determinable from the data and not pursued; no identity or demographic inference; results are signer-dependent (ADR-0018).

### B8. How is the held-out evaluation split defined?
- **Evidence:** A held-out evaluation split must be reserved (owner, ADR-0008). It has not been
  created, and how it is grouped (by sentence, duplicate group, signer, …) is not decided.
- **2026-10-21 evidence:** 1,424 of the 1,516 exact-duplicate groups have their second copy at
  Index ≥ 4000, so a random split leaks. Proposal (plan 03 §F/§J): group by normalised sentence ∪
  duplicate group ∪ near-duplicate cluster. Splits: S1 sentence-grouped, S2 unseen combination,
  S3 index-block stress test. The old "80/10/10 sentence-grouped" simulation is not adopted.
- **Status:** Answered 2026-10-22 — split S1, accepted in principle (ADR-0018).

---

## C. Design questions — answered 2026-10-22 (candidate options kept for history)

> **2026-10-22:** Settled by ADR-0014, ADR-0015, ADR-0019 and ADR-0020 (technical specifics accepted
> in principle). The options below are kept as history.

### C1. Sign representation and avatar technology
- **Owner (ADR-0010):** Not decided. MediaPipe Holistic is only the interim landmark-extraction step.
- Candidate options seen:
  - **Notation-based:** HamNoSys → SiGML → JASigning / SiGML Player avatar (01, 05).
  - **Animation clips:** 3D character (Blender / Mixamo rig) animated by motion capture from sign
    videos, then retargeted and smoothed (04).
  - **Browser 3D:** Three.js avatar with Bezier interpolation + inverse kinematics (06).
  - **Learned pose/motion generation** from extracted landmarks (e.g. Ham2Pose, SignAvatar in 05 §10;
    further options in `research/design_proposals/`).
- **Status:** Answered 2026-10-22 → ADR-0019.

### C2. Text → sign mapping
- **Owner (ADR-0010):** Not decided. Must be sentence-level with BdSL grammar/word order (ADR-0007).
- Candidate options seen:
  - Lemmatise + dictionary lookup (01, BiLSTM seq2seq lemmatiser, 79.22% reported).
  - Rule-based parsing + BdSL reordering rules + fingerspelling fallback (05; rules not listed).
  - Contextual-model restructuring into sign-language word order before lookup (06).
  - Learned text → pose/motion model trained on the team's videos (`research/design_proposals/`).
- **Status:** Answered 2026-10-22 → ADR-0014, ADR-0015.

### C3. Sign lexicon / data source
- **Owner (ADR-0010):** Not decided. The team's videos are primarily training data (ADR-0008).
- Candidate options seen:
  - **IsharaKotha** corpus: 3,823 BdSL signs as SiGML (01). Public availability **unconfirmed**.
  - **Zenodo BdSL SiGML set:** ~90–94 classes (letters, numerals, 41 words), public; licence
    unverified (05).
  - **BDSL-49:** 49 BdSL character images, public (02). Characters only, images not motion.
  - This repo's `dataset/initial_dataset/` (team-owned, ADR-0008).
- **Status:** Answered 2026-10-22 → ADR-0014 (gloss vocabulary table, not sign clips).

### C4. Handling words that have no sign
- **Owner (ADR-0010):** Fingerspelling is the recommended fallback, still to be validated.
- Other options seen: a placeholder, or other strategies discussed in 01 §9. Known issue: Bangla
  compound letters (যুক্তাক্ষর) animated incorrectly in 05.
- **Status:** Answered 2026-10-22 → ADR-0014 (UNK policy now; fingerspelling future).

### C5. Evaluation method — details
- **Owner (ADR-0011):** Human evaluation (experts / deaf signers / interpreters) plus an automatic
  metric.
- Still open: which automatic metric(s); who the human evaluators are and how many; the protocol.
- Candidate options seen: human 1–4 rating (01); expert pass/fail + accuracy (05); gloss BLEU, lemma
  accuracy, sign-sequence exact match (01 §6, 06 §12); pose-distance and back-translation metrics
  (`research/design_proposals/`); scenario-based stress tests (04).
- **Status:** Answered 2026-10-22 → ADR-0020.

---

## E. Housekeeping found on 2026-09-27 — answered 2026-10-22

### E1. Which local machine has 24 GB RAM + RX 570?
- ADR-0004 names "one local machine (24 GB RAM, AMD Radeon RX 570)". ADR-0009 names two local
  machines (desktop, laptop). Which one is which is not stated.
- **2026-10-21 evidence:** The machine holding the full dataset is `DESKTOP-4NDR99B`: Radeon RX 570 with
  8 GB (registry), 23.9 GB RAM, Ryzen 5 3500X. `DATASET_WORK_LOG.md` (2026-09-28) says "Computer:
  Desktop". So the desktop is very likely the RX 570 machine. **Status:** Answered 2026-10-22 — yes, the desktop (owner; ADR-0016).

### E2. `new_project_intake/` is missing
- The folder no longer exists on disk (its `README.md` is staged as modified but deleted in the working
  tree). `README.md` and `CLAUDE.md` still point to it as the inbox. Restore it, or change the inbox
  convention? **Status:** Answered 2026-10-22 — inbox retired (ADR-0021).

### E3. Analysis 07 still has two "Medical" comparison rows
- `07` table rows "Medical-domain signs" (line 21) and "Medical coverage" (line 80): IsharaKotha's 84
  "Disease & Treatment" signs vs 0 vs 0. The number is a genuine paper finding; the row exists because of the old
  medical context. Keep or remove (D3)? **Status:** Answered 2026-10-22 — removed (ADR-0021).

### E4. Conservative rule on sharing videos
- `CLAUDE.md` rule 7 / `constitution.md` §2.8 say "until origin, licence and consent are known". B1 now
  answers that, but D4 keeps the defaults unchanged, so the rule stays as written. Should the wording
  change? **Status:** Answered 2026-10-22 — re-worded per the owner's public-release permission (ADR-0017).

---

## F. Raised by the 2026-10-21 audit + design plan — answered 2026-10-22

**Blocking (needed before implementation):**

### F1. Approve the proposed overall direction?
- Model A (Bangla → gloss) + Model B (gloss → MediaPipe motion), pseudo-glosses for the full set,
  retrieval/mean baselines, avatar as a display layer (plan 03 §C–§E).
- Alternative: direct text → motion (simpler; weaker gloss/grammar story).
- **AI recommendation:** approve; keep text → motion as an ablation. **Status:** Answered 2026-10-22 (ADR-0014).

### F2. Is a BdSL-competent gloss reviewer available?
- A team member, a signer from the recordings, or the RA.
- Without one, glosses stay "team-reviewed" and every grammar claim is provisional.
- **Recommendation:** name one person, even for a 20-item check. **Status:** Answered 2026-10-22 — a BdSL-competent person is available later; provisional annotations now (ADR-0015).

### F3. Data permissions + repo visibility
- (a) May 50 videos be **copied** into `dataset/pilot50_v1/` (gitignored)?
- (b) May derived features (which include face landmarks) be uploaded as a **private** Kaggle dataset
  (no videos)?
- (c) Is `github.com/RRM006/sign_avatar_cse498r` public? The 50 sample videos with identifiable faces
  are pushed there.
- Relates to E4. **Recommendation:** yes to (a), yes to (b) for features only. **Status:** Answered 2026-10-22 — (a) yes; (b) yes, features only, no raw face mesh; (c) public on purpose, with permission (ADR-0017). Reuse licence: G1.

### F4. Can the team say who recorded which Index ranges?
- This is the only route to a signer-independent test. Record it as "team-reported".
- **Status:** Answered 2026-10-22 — unknown; not pursued (ADR-0018).

### F5. Avatar route for the prototype?
- Browser VRM (three-vrm + Kalidokit-style solver; fastest, older library).
- Or Blender + MPFB2 (robust offline renders; more retargeting work).
- **Recommendation:** browser VRM first, Blender as fallback. **Status:** Answered 2026-10-22 (ADR-0019; feasibility pending Day 5).

### F6. Kaggle as the main training platform?
- Kaggle primary, Colab fallback, local CPU for MediaPipe extraction. Amends ADR-0004/0009.
- **Recommendation:** yes. **Status:** Answered 2026-10-22 (ADR-0016).

**Not blocking:**

### F7. Colour-label cluster
- Index 3456/3457/3458/5096/5100/5102: visually identical (old pHash), but labelled white/red/black.
- Wrong labels, or subtly different videos? Proposed: exclude from training and the pilot.
- **Status:** Answered 2026-10-22 — retained as one "edited minimal pair" group; labels provisional (ADR-0018).

### F8. The earlier project `D:\CSE498R\Sign_Language\CSE498R_v2\`
- Sign→voice scope; remote `RRM006/sign-language-to-voice`.
- May its code and `.task` model files be reused (copied, not moved)? Should it be referenced in docs?
- Also: a 70 GB `D:\CSE498R\Sign_Language.zip` exists (not opened). **Status:** Answered 2026-10-22 — read-only reference, no code copied (ADR-0021).

### F9. Is Bangla-SGP (LREC 2026, 1,000 sentence–gloss pairs) released?
- The paper says GitHub, CC BY 4.0, "upon publication". **Status:** Answered 2026-10-22 — not a dependency; not investigated (ADR-0021).

### F10. Data-location wording
- ADR-0009 and `constitution.md` §3 say only the 50-clip sample is in the repo and the full set is on
  the desktop/Drive.
- Fact: the full set is inside this repo folder (gitignored) on the desktop.
- Amend the wording (proposed ADR-0017)? `CLAUDE.md` and `dataset/README.md` were corrected on
  2026-10-21. **Status:** Answered 2026-10-22 (ADR-0017).

### F11. Empty folder `misc/pdf/`
- It exists on disk (untracked, empty). Keep or remove? **Status:** Answered 2026-10-22 — left alone (ADR-0021).

---

## G. Open after the 2026-10-22 design review

### G1. Reuse licence and attribution for the public dataset
- The repo is public and the owner has permission to make the dataset public (ADR-0017). The repo has
  no LICENSE file, so the terms for reuse by others are not stated. Which licence (if any), which
  attribution text, and whether it covers videos, annotations, derived features and models:
  (TBD — decide with owner). Not blocking Day 1. **Status:** Open (owner input).

### G2. How common are edited "shared-segment" clips?
- The colour cluster shares identical opening frames across differently labelled clips. The full
  scan (Week 2) decides split S1 v1. S1 v0 (2026-10-22) links only the known colour cluster.
  **Status:** Open (measurement).

### G3. Kaggle limits
- Weekly GPU hours, session length and disk: record the numbers shown in the owner's account.
- 2026-11-28 owner reports "GPU 30h available of 30h" (ADR-0038). Remaining-quota question answered.
  Exact current GPU/VRAM, throughput and reset time UNKNOWN; do not infer them from this number.
  The October account snapshot below remains historical. No current account/browser/API check or
  benchmark was run. Do not repeat the answered quota question before continuing model discussion.
- **Account-specific values** (owner, read in the own Kaggle account on 2026-10-23; settings only — no code
  run, no accelerator selected): GPU offered **NVIDIA T4 x2**; TPU offered **TPU v5e-8**; weekly GPU quota
  **30 h** (used 0 h, remaining 30 h on 2026-10-23).
- **Official documented limits** (owner, from https://www.kaggle.com/docs/notebooks, 2026-10-23): maximum
  execution time **12 h** for CPU/GPU notebooks and **9 h** for TPU notebooks. Interactive sessions also have
  a separate **idle timeout** (value not recorded); it is not the same as the maximum execution time. (The AI
  could not read that page itself — it loads its text with JavaScript — so these values rest on the owner's
  check.)
- **Measured by notebook 00** (Kaggle GPU T4 x2 session, 2026-10-23, `test_log.md`): free disk **20.9 GB of
  21.0 GB** in `/kaggle/working`; 4 CPU cores; 33.7 GB RAM; Python 3.13.15; PyTorch 2.11.0+cu128.
- Code fact (AI, from the repository, not a Kaggle limit): training uses one GPU (`cuda:0`,
  `src/bdsl/device.py`), so the second T4 stays unused; no project code uses a TPU.
  **Status:** Answered 2026-10-23 — GPU type, weekly GPU quota and execution-time limits (owner); disk,
  CPU and RAM measured by notebook 00. The idle-timeout value is not recorded (not needed: we run saved
  versions).

### G4. Python 3.12 + mediapipe 0.10.35
- The wheel lists 3.12; not installed or tested yet. Day 1 Step 1 checks it (ADR-0016).
  **Status:** Answered 2026-10-22 — works: Python 3.12.13 + mediapipe 0.10.35 in `.venv`;
  HolisticLandmarker in IMAGE and VIDEO mode with all 8 expected result fields (`test_log.md`,
  Day 1 Step 1). The ADR-0016 condition is met.

### G5. Avatar model details
- Whether the chosen CC0 VRM model has finger bones; VRM 0.x handling in three-vrm. Checked on Day 5.
  **Status:** Answered 2026-10-22 — `Base_Female.vrm` has 54 humanoid bones, including 30 finger bones.
  three-vrm 3.5.5 loads it as VRM 0.x; with `rotateVRM0` and x/z-negated quaternions, the round-trip
  error is ≤ 3.4° (`test_log.md`).

### G6. Delivery window - ANSWERED
- Owner answered "1 week" on 2026-11-28; recorded in ADR-0037. The available window is confirmed.
- ESTIMATE calendar endpoint around 2026-12-05, based on the discussion date in Asia/Dhaka.
  Exact institutional due date/cutoff time UNKNOWN; do not invent it or repeat the answered question.
- Plan 03's assumed 2026-11-20 buffer was never confirmed and is not a current deadline.

### G7. End users of the system
- Not stated (ADR-0007). **Status:** Open, not blocking.

### G8. Hand sides and mirroring
- Pilot QC (VIDEO mode, 2026-10-22): MediaPipe "left hand" coverage is 69.7% vs "right hand" 35.7%;
  left > right in 40 of 50 clips. By recording type:
  - portrait (38 clips): left 0.76 vs right 0.25;
  - landscape (9): left 0.59 vs right 0.73;
  - low-res (3): left 0.23 vs right 0.60.
  MediaPipe's hand labels agree with its own body-wrist labels (median 0.90), so the labels are
  consistent with each other.
- Unknown: whether some clips (or recording batches) are mirrored, e.g. by a front camera. If so,
  MediaPipe's "left" is the signer's real right hand. This matters for the avatar (Day 5) and for any
  statement about the dominant hand. Not inferred from the data.
- Needs: someone who knows how the videos were recorded, or a team member looking at a few clips per
  recording type. **Status:** Open (owner input). Day 4 used the labels as given (ADR-0026); the
  answer matters for Day 5 retargeting.

### G9. QC thresholds for weak clips
- Pilot QC reports values only. For example:
  - 792: right hand missing for up to 11.9 s;
  - 1829 (val): any-hand coverage 0.34;
  - 3802: no left hand at all.
- Whether and how weak clips are excluded or down-weighted is (TBD — decide with owner) before
  full-set training. **Status:** Open (owner input).

### G10. Team reviewer(s) for the pilot drafts
- The 50 drafts in `annotations/pilot50_v1_gloss_v01.csv` need a registered team reviewer
  (`annotations/REVIEWERS.csv`, `annotations/REVIEW_GUIDE.md`) before Model A can be trained on them
  (ADR-0024). Who reviews, and when: (TBD — decide with owner). Blocks Day 3 as planned; the
  alternatives are listed in `current_task.md`.
- 2026-10-22: T1 is registered (role `team`). The current rows are fake on purpose: no clip
  watched, `is_mock=true` (ADR-0025). Day 3 ran only as a labelled TEST run. **Status:** Open — a
  real video review by T1 is still needed for the real Model A run.

### G11. Which motion drives the Day 5 avatar demo?
- Day 4 pilot (`test_log.md`, 2026-10-22): Model B is close to the mean-motion baseline B0 on val/test.
  It moves at about 20–30% of the real speed (velocity ratio 0.20–0.30; hand-energy ratio
  0.05–0.09); diversity ratio 0.27–0.39.
- B1 (retrieval of a real training clip) has realistic motion amounts (velocity ratio ≈ 1.0), but it
  only replays a different sentence.
- Design doc 04 (D4 risk row): "Model does not fit → report it, keep B1 output for the demo".
- Options: Model B output, B1 output, or both side by side, each clearly labelled.
  **Status:** Answered 2026-10-22 — both side by side, labelled (ADR-0027).

### G12. Line-ending policy (`.gitattributes`)
- Found in the 2026-10-22 audit: Git `core.autocrlf=true` and no `.gitattributes`, so tracked CSV
  files get Windows line endings on checkout and their byte hash changes (annotation CSV: working
  copy `9cd37d3d…`, committed blob `a0be4e91…`, which the Day 3 runs recorded). Proposal 05 Step B4
  suggests fixed `eol=lf`. (TBD — decide with owner). **Status:** Open (owner input).
- New evidence 2026-10-23 (kaggle400 Step B): `git archive` applies `core.autocrlf`, so the `code/` folder
  of the upload zip `bdsl-k400-933e9032.zip` has CRLF text files (data/ is LF). Checked harmless: a smoke
  run of all notebooks on a package built the same way gave identical results (`test_log.md`). The
  split lock and gloss checks already ignore line endings.
- 2026-10-23 (commit `b705768`): Git warned "LF will be replaced by CRLF" for every new text file of the
  run-1 results (`core.autocrlf=true`). Expected; the commit itself is fine.

### G13. GPU device support in the training code
- Found in the 2026-10-22 audit: `src/bdsl/models/` never moves models or tensors to a GPU, so
  `configs/env/kaggle.yaml` `device: cuda` has no effect and Kaggle runs would be CPU-only. Proposal
  05 Appendix A lists the change. **Status:** Answered 2026-10-23 — owner approved GPU (cuda) support
  in chat; implemented in Session 8 (`src/bdsl/device.py`, both training loops; device recorded in
  run.json). Recorded in proposed ADR-0028.

### G14. Clean-commit rule for result runs
- Found in the 2026-10-22 audit: every `run.json` records `dirty=True` (uncommitted code at run
  time), so the exact code of a run cannot be recovered from its commit. Proposal 05 Step B4
  suggests refusing result runs on a dirty tree. **Status:** Answered 2026-10-23 for kaggle400 —
  owner: refuse a result run when the tree is dirty, or clearly mark it NOT FOR PAPER; implemented
  (`src/bdsl/provenance.py`, `--not-for-paper` → `NFP_` runs). Pilot commands unchanged.

### G15. The Kaggle test lock across notebook versions
- `FINAL_TEST_LOCK.json` is written in notebook 07's output. A NEW version of notebook 07 that does not
  have the earlier output attached cannot see the lock and would run the test again. Proposal: never
  re-run 07 after a successful version (GUIDE section 12); download the lock and commit it; if 07 must
  be re-run, attach its previous output (then the second run is refused).
- 2026-10-23: Version 1 of notebook 07 crashed (no Internet → no sacrebleu) after the code had read the test
  split in memory, but before any test number was printed or saved; no lock was written (`test_log.md`).
  Owner decision (chat): run 07 once more with the same frozen runs and report the failed attempt openly;
  a safety stop for the missing package was added to notebook 07. **Status:** Open (owner) for the general
  rule; this case decided (ADR-0029).

### G16. Confirm proposed ADR-0028 (kaggle400 technical choices)
- Selection details, B1 exclusions, freeze rule, MediaPipe model download, `max_frames` 360.
  **Status:** Open (owner).

### G17. Does Kaggle unpack the uploaded zip?
- Unknown until the upload. The notebooks work either way (they unpack a kept zip into `/tmp`).
- Measured 2026-10-23 (owner, Kaggle dataset page after uploading `bdsl-k400-933e9032.zip`): Kaggle
  **unzipped** the archive automatically. The Data Explorer shows `code/`, `data/`, `PACKAGE_INFO.json`,
  `README_UPLOAD.md`, `UPLOAD_MANIFEST.csv`; size 5.94 GB, 535 files, Version 1, Private, no error.
  The notebook setup cell searches `/kaggle/input` at any depth for the folder with `UPLOAD_MANIFEST.csv` +
  `PACKAGE_INFO.json`, so the unzipped layout needs no change. Notebook 01 re-hashes every file.
  **Status:** Answered 2026-10-23 — unzipped (owner's observation).

### G18. Small fixes that need a new commit and a new upload package
- Found in Step B (2026-10-23), both harmless now: (1) the guide says the zip is "about 5.95 GB", but
  Windows shows the same 5.94 GB file (5,938,005,200 bytes) as 5.53 GB (it counts 1 GB = 1024³ bytes);
  (2) `package.py` could call `git -c core.autocrlf=false archive` so `code/` is byte-identical to the
  repository (see G12). (3) Notebook 01 shows `SPLIT_REPORT.md` right after the live split check; its
  section 7 is the selection-time snapshot ("7 passed, 3 skipped", before the copy), which the owner first
  read as the live result (2026-10-23). Proposal: the final list prints the live `RESULT:` counts, and the
  displayed report marks section 7 as "historical". (4) Progress lines of a child command (e.g. extraction
  "20/400 clips") reach the Kaggle log only when the command ends, because the child's stdout is buffered;
  the owner saw a silent log for ~57 min in notebook 02 (2026-10-23). Proposal: `flush=True` in the
  progress prints or `PYTHONUNBUFFERED=1` in `Setup._stream`. (5) A failed `pip install` (no Internet) does not
  stop a notebook: notebook 07 Version 1 went on to freeze and to the final test without `sacrebleu`
  (2026-10-23). Proposal: notebooks stop when `S.pip_install(...)` returns non-zero, before any test access.
  (6) `FINAL_TEST_LOCK.json` is written only after a successful final evaluation, so a crash after the test
  split was read leaves no record in the code's own files. Proposal: write an "attempt started" record
  before reading test. (7) The skeleton MP4s (`src/bdsl/avatar/export.py`, OpenCV fourcc `mp4v` = MPEG-4
  Part 2) do not play in browsers (Kaggle's player stays at 0:00; owner, 2026-10-23). Proposal: re-encode to
  H.264 with ffmpeg after writing (or write H.264 directly where available). (8) `Setup.finish()` appends the
  "finished" entry to `STATE.json` after writing `OUTPUT_HASHES.csv`, so `verify-download` always reports
  STATE.json as a mismatch (run 1: 2,447/2,448; proven harmless, `test_log.md`). Proposal: hash after the
  final STATE.json write, or leave STATE.json out of the list. Changing any of these touches
  code paths, so the uploaded `code/` would no longer equal commit `933e903`. Proposal: do them only when a new package is needed anyway, or after the Kaggle runs.
  **Status:** Open (owner).

### G19. Run the final TEST now, or improve Model B on VAL first?
- Found 2026-10-23 after notebooks 04–06 (`test_log.md`): on VAL, Model B (gloss and text input) has slightly
  lower position error than B0, but its motion is strongly damped (velocity ratio 0.13 gloss / 0.18 text vs
  0.98 for real-clip retrieval B1). Notebook 07 freezes the 04/05/06 runs and reads TEST once
  (`FINAL_TEST_LOCK.json`). After that, any changed model judged on the same test split is test-informed.
- Options: (a) freeze now and run 07 once — report Model B as it is (fast, clean); (b) first try
  improvements judged on VAL only (needs code/config changes → new commit, new `code/` on Kaggle, re-run
  04–06), then run 07; (c) wait and decide later (all outputs up to 06 are saved).
- Fact for the choice (measured from `S1_v0.csv`): 437 clips of the S1 test partition are not in kaggle400,
  so a later, changed model can be tested on clips this experiment never touched.
  **Status:** Answered 2026-10-23 — owner chose (a): freeze the 04/05/06 runs and run notebook 07 once now;
  Model B is reported as it is, with the damped motion as a measured limitation. Recorded as ADR-0029.

### G20. Push the kaggle400 commits to the public GitHub repo?
- Facts: The owner requested the push on 2026-10-24. Commits `933e903` and `b705768`, and the Session 10
  project-memory update, were pushed to the public repository after checking the outgoing paths against the
  project's exclusions.
  **Status:** Answered 2026-10-24 — pushed at the owner's request; no ADR required.

---

## Answered

- **2026-09-27** — Is this a medical project / are dialects in scope? → **No** (ADR-0003).
- **2026-09-27** — Are the budget & hardware constraints real? → **Yes** (ADR-0004).
- **2026-09-27** — Reorganize the folders? → **Yes**, into `research/` + `dataset/` (ADR-0005).
- **2026-09-27** — Is the "don't read" notice on the papers intentional? → **Yes** (ADR-0006).
- **2026-09-27** — A1 Deliverable → report + literature review + trained model + results, aimed at a
  publishable paper (ADR-0007).
- **2026-09-27** — A2 Direction → text sentence → sign avatar only; speech input and sign → text out of
  scope (ADR-0007).
- **2026-09-27** — A3 Translation depth → sentence-level with BdSL grammar/word order (ADR-0007).
- **2026-09-27** — B1 Origin/licence/consent → collected by the team, fully owned, permissions in place
  (ADR-0008).
- **2026-09-27** — B2 Current sheet → `FinalSheet2.xlsx`; `FinalSheet.xlsx` superseded (ADR-0008).
- **2026-09-27** — B3 Video content → one signer per clip; distinct-signer count still open as B7
  (ADR-0008).
- **2026-09-27** — B4 Storage → full dataset on desktop or Drive → Colab; laptop code/small samples
  only (ADR-0009).
- **2026-09-27** — B5 Purpose → primarily training data; extracted pose/landmarks feed the
  sign-generation model; reserve a held-out evaluation split (ADR-0008; split definition open as B8).
- **2026-09-27** — B6 Data observations → spelling is intentional, leave unchanged; `videos.txt`
  unnecessary (ADR-0008). Duplicate groups and `Index` gaps are documented in `dataset/README.md`; no
  action requested.
- **2026-09-27** — C6 What runs where → Colab training; desktop full data; laptop code/small samples
  (ADR-0009).
- **2026-09-27** — D1 IsharaKotha citation → arXiv:2511.16896 (2025) (ADR-0012).
- **2026-09-27** — D2 Literature review → complete; next phase is pipeline/system design (ADR-0012).
- **2026-09-27** — D3 Wrong context in analyses → removed from 01–08, genuine findings kept (ADR-0012).
- **2026-09-27** — D4 Conservative defaults / working style → unchanged (ADR-0013).
- **2026-10-22** — B7 Signer count → unknown (~4–6 estimated by the owner, unverified); not inferred;
  results are signer-dependent (ADR-0018).
- **2026-10-22** — B8 Held-out split → S1 group-disjoint, deterministic, locked test (ADR-0018, in principle).
- **2026-10-22** — C1 Representation/avatar → 3D landmarks + blendshapes + masks; three-vrm + own
  retargeter; Blender fallback (ADR-0019).
- **2026-10-22** — C2 Text → gloss → G0 + Model A with review layers (ADR-0014, ADR-0015).
- **2026-10-22** — C3 Lexicon → gloss vocabulary table from reviewed data (ADR-0014).
- **2026-10-22** — C4 Unknown words → UNK hold + caption + log; fingerspelling future (ADR-0014).
- **2026-10-22** — C5 Evaluation → per-stage metrics + human evaluation when available (ADR-0020).
- **2026-10-22** — E1 RX 570 machine → the desktop (ADR-0016).
- **2026-10-22** — E2 Inbox → retired (ADR-0021).
- **2026-10-22** — E3 Medical rows in 07 → removed (ADR-0021).
- **2026-10-22** — E4 Video-sharing rule → re-worded: public release permitted, new channels need the
  owner's OK (ADR-0017).
- **2026-10-22** — F1 Direction → Model A + Model B + text → motion ablation + baselines (ADR-0014).
- **2026-10-22** — F2 Reviewer → BdSL-competent person later; provisional annotations now (ADR-0015).
- **2026-10-22** — F3 Pilot copy / private Kaggle features / public repo → yes / yes, features only /
  public on purpose with permission (ADR-0017). Reuse licence → G1.
- **2026-10-22** — F4 Signer per range → unknown; not pursued (ADR-0018).
- **2026-10-22** — F5 Avatar route → three-vrm first, Blender fallback (ADR-0019).
- **2026-10-22** — F6 Kaggle → primary; Colab fallback; local CPU extraction (ADR-0016).
- **2026-10-22** — F7 Colour cluster → retained as one edited-minimal-pair group (ADR-0018).
- **2026-10-22** — F8 Earlier project → read-only reference, no code copied (ADR-0021).
- **2026-10-22** — F9 Bangla-SGP → not a dependency (ADR-0021).
- **2026-10-22** — F10 Data-location wording → corrected (ADR-0017).
- **2026-10-22** — F11 `misc/pdf/` → left alone (ADR-0021).
- **2026-10-22** — G4 Python 3.12 + mediapipe 0.10.35 → works (Day 1 Step 1; `test_log.md`).
- **2026-10-23** — G3 Kaggle limits → account: GPU T4 x2, TPU v5e-8, 30 GPU h/week; official docs
  (owner-checked): max 12 h per CPU/GPU notebook, 9 h per TPU notebook, separate idle timeout; measured by
  notebook 00: 20.9 GB free disk in `/kaggle/working`, 4 CPU cores, 33.7 GB RAM.
- **2026-10-23** — G19 Final TEST now or improve Model B first? → freeze 04/05/06 and run notebook 07 once
  now; report Model B as it is (owner, chat; ADR-0029).
- **2026-10-23** — G17 Does Kaggle unpack the uploaded zip? → yes, unzipped automatically (owner, dataset
  `bdsl-k400` Version 1: 535 files, 5.94 GB, Private).
- **2026-10-23** — G13 GPU device support → yes (owner, chat; implemented Session 8; proposed ADR-0028).
- **2026-10-23** — G14 clean-commit rule → refuse dirty result runs or mark NOT FOR PAPER (owner, chat;
  kaggle400; proposed ADR-0028).
- **2026-10-23** — Push policy for the kaggle400 task → no push (owner, chat). General policy still open.


---

## 2026-11-11 — Session 11 additive open items

পুরোনো answered/open entries পরিবর্তন করা হয়নি।

### G21. Version-aware demo runtime acceptance ও ADR-0030 final confirmation

- Owner PC থেকে pytest, config-hash regression, pilot seed 42 regression, k400 val Index 912 demo ও viewer outputs প্রয়োজন। এখন status **not run**; outputs পাওয়া যায়নি।
- ADR-0030 **Proposed** থাকবে যতক্ষণ owner স্পষ্টভাবে final confirmation না দেন। Copy verification এই acceptance পূরণ করে না।
- Status: Open; Gate 7 pending।

### G22. Owner কি /versions/ ignore rule প্রয়োগ করেছেন?

- Proposed exact line: `/versions/`। Owner নিজে যোগ করবেন; assistant প্রয়োগ করেনি। Overview বর্তমানে untracked, git-এ add/commit করা হয়নি।
- Status: Open; rule প্রয়োগ ও read-only verification বাকি।

### G23. Future k600 data selection/training workflow

- কোনো k600 folder, config বা data তৈরি হয়নি। Guide শুধু compatible future artifacts থেকে একই demo/overview structure যোগ করার পদ্ধতি দেয়।
- বর্তমান training CLI-তে supported data choices pilot50/kaggle400; k600-এর source selection, split, seeds, training launcher ও evaluation protocol owner-এর সঙ্গে নির্ধারণ বাকি।
- Status: Future work / not started; এই session-এ কোনো model/dataset decision নেওয়া হয়নি।


---

## 2026-11-11 migration follow-up

- Runtime acceptance: owner PC pytest and seed-42 pilot50/k400 validation demos are pending; duplicate removal waits for these outputs.
- Publishing/ignore policy: blanket /versions/ hides the relocated notebooks/helpers as well as data. Before publishing, owner must review selective ignore rules or explicitly keep version code local-only. .gitignore is not applied by assistant; heavy artifacts must never be committed.
- Future k600: default demo/output root isolation implemented generically, but full training/extraction/evaluation routing remains future work; no k600 files created.


---

## 2026-11-11 — Cleanup follow-up status

Owner PC pytest and both real-checkpoint demo/viewer acceptance received; reviewed duplicate cleanup completed with matching retained hashes/counts. A final owner post-cleanup pytest is still useful; assistant did not run it.

Ignore/publishing policy remains open: /versions/ would hide the relocated helper code/notebooks too. .gitignore is unchanged; no heavy artifact may be committed. k600 is not started; full training/extraction/evaluation routing is future work. Expert BdSL/gloss review blockers remain unchanged.
