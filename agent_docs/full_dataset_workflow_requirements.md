# Full-Dataset Research Workflow - Owner Requirements

Date: 2026-11-28.
Status: ACCEPTED OWNER REQUIREMENTS and selected model families, not an implementation plan.
Authority: owner's chat instruction; ADR-0032 through ADR-0045.
Active stage: PROPOSAL 06 APPROVED; P01 CUMULATIVE CHECKS PASS; P02 WAITS FOR OWNER GO.
Owner supplied go after the Kaggle walkthrough. Do not request plan approval again. P01 verification
and correction were completed; further implementation/external actions retain their explicit gates.
Latest owner clarification: explain practical notebook delivery, Kaggle runs, output recovery and
local demonstration first; only then request plan/P01 approval. See KAGGLE_OWNER_WALKTHROUGH.md.
This clarification is not approval of the plan, implementation or an external action.
The original Phase 0-only starting scope has been superseded by the later phase authorisations.
Research roadmap phase remains Phase 4. The owner specifically authorised synthetic pairing now;
the model family set is now selected (ADR-0039), while implementation/training still need later approval.
Available time confirmed by owner (ADR-0037): one week. ESTIMATE calendar endpoint around
2026-12-05; exact institutional cutoff UNKNOWN. Feasibility depends on current compute and later
benchmarks; no new architecture, reduced evaluation requirement or completion guarantee is implied.
Current compute snapshot (MEASURED owner-reported UI, ADR-0038): free Kaggle GPU quota 30h available
of 30h. Actual accelerator/VRAM/throughput UNKNOWN. No future reset, paid compute or automatic
dual-GPU acceleration is assumed. Selected families: Model B + attention BiGRU + compact Progressive
Transformer adaptation; B0/B1 additional, Model A separate. Exact sizes/settings remain pending.
Rendering choice confirmed (ADR-0040): VRM-avatar model comparison with identical model-panel
settings, model labels, real-video reference and skeleton debug. No generated-human scope selected.
Length strategy confirmed (ADR-0041): preserve complete sentence/video pairs, use length-aware
batching/masks and smaller batches for long clips; no arbitrary cuts/silent truncation. Exact
batching/stopping/resource settings and export/assembly details remain later approved-plan work.
Reviewer availability (OWNER-REPORTED, ADR-0042): BdSL-competent reviewer available this week.
Actual review NOT_PERFORMED; exact protocol/sample/role details and text-review capability pending.
Package scope confirmed (ADR-0043): derived feature/text/metadata/code categories, private owner-only;
no raw videos/images/face mesh or personal reviewer details. Actual prepared-package upload still
requires later explicit OK; no existing cloud sharing settings or audiences are changed now.
Latest amendment (ADR-0044): supply all remaining recommendations/full plan together now instead
of more serial questions. Remaining defaults are proposed for one plan review; action gates retained.

## Communication and evidence

Use simple Banglish in chat and English in every file, code change and plan document.
Act as the senior ML research engineer and project planner; inspect before claiming or changing.
Separate owner requirements, existing evidence, proposals and future work.
Label numeric findings MEASURED, ESTIMATE or UNKNOWN, with source and date.
Never fabricate a review, metric, experiment, citation or successful command.
Paper PDFs in research/papers/ remain outside the inspection scope; use paper analyses.

## Source-of-truth amendment

FinalSheet2.xlsx is the owner-confirmed real dataset gloss source. Use the Names value for each
Index across pilot50, k400 and future subsets of this corpus. Keep the workbook and videos unchanged.
A derived dataset must retain Index and source-sheet provenance. An unmatched row is reported,
rather than assigned an invented label.
This owner designation is separate from an independently documented expert validation.
Historical G0 transformations remain automatic pseudo-glosses; historical mock CSVs and TEST runs
keep their original provenance. Do not retrospectively relabel their training targets or scores.
The owner confirms there is no separate ordinary-Bangla source. ADR-0035 defines synthetic
Bangla_Sentence -> Names for Model A. A separate derived workbook under work/paired_dataset/
preserves Index/original gloss and adds Sentence_Type=expanded or same_as_gloss. Never invent content
or leave blanks; short/uncertain phrases remain near-copies. This supersedes the earlier absolute
nonidentical-input rule and interim blank preference. Same-as-gloss rows cannot demonstrate a
nontrivial grammar translation. Report overall and per-type synthetic-input metrics and split counts.
Manual review samples and a complete same_as_gloss list are supplied; review remains unperformed.
See PHASE2_DISCUSSION_PLAN.md for measured data/split counts, checks and remaining discussion.

## Blocking-condition amendment

The owner removed inherited project blocking conditions for newly authorised work. Do not require
a real gloss-review session, a minimum reviewed-pair count, a clean tree, a post-cleanup test run,
or the old assistant-Python restriction before inspecting, discussing, planning or doing an approved step.
Retain honest diagnostic results and code/data fingerprints. Technical missing capabilities and
failures are reported as facts, not hidden or marked successful.
This does not cancel the explicit phase order, per-step go, or action-specific permissions in the
same owner request. Do not install, download, upload, commit or push without explicit authorisation.
Phase 0 does not authorise editing implementation guards. Record that mismatch for Phase 1.

## Final requested outcome

- Any Bangla sentence as input; generated MediaPipe-style motion points and a rendered sign video.
  Unseen-sentence quality is an evaluation question, not an achieved capability or a guarantee.
- Original requested range: three or four motion-model candidates on the full eligible corpus,
  with a held-out test set. ADR-0039 selects three learned families, with B0/B1 additional.
- Count scope confirmed by owner, ADR-0036: existing Model B is one of the three/four learned motion
  models. ADR-0039 now selects Model B, attention BiGRU motion seq2seq and a compact counter-based
  Progressive Transformer adaptation. B0/B1 remain additional baselines and Model A is separate.
- Other initially requested candidates (pretrained Bangla encoder/decoder, diffusion/VQ-VAE) are
  future options, not required additional models. Exact technical settings and any download need
  their later approval; selecting families does not approve an implementation or a new model run.
- Compare motion by body-part MPJPE, DTW-MJE, duration error, velocity/jerk, hand-energy and diversity
  ratios. Text-to-gloss metrics: WER, BLEU and chrF when a meaningful separate mapping is defined.
  Back-translation is optional if a non-circular evaluation is feasible.
- Use three seeds, confidence intervals, per-subset error analysis, tables and graphs.
- Use validation for all tuning. Test is used once after freezing the study.
  The old kaggle400 test has already been consumed; it is not a fresh final test for changed models.
- Side-by-side presentation: an exact sentence's real video when available; otherwise a clearly
  labelled nearest sentence's real video using semantic embeddings and cosine similarity.
  Proposed embedding choices are BanglaBERT or LaBSE; no model is downloaded in Phase 0.
- Render every generated model panel identically and label the model. A nearest real video is a
  qualitative reference, not paired ground truth for the query or a source of test tuning.
- A Gradio or Streamlit demo is optional, subject to time and later selection.
- Make the complete approved workflow Kaggle-ready on free resources.

## Required phase order

| Phase | Required work and stopping point |
|---|---|
| 0 | Inspect repository/docs/data schema; summarize existing, verified, broken and missing items. No plan yet. |
| 1 | Show the fix-first list with evidence, why each issue matters, proposed fix and ESTIMATE/UNKNOWN time. Wait for OK before Phase 2. |
| 2 | Original serial discussion amended by ADR-0044: consolidate remaining recommendations in the full review draft now. Do not invent decisions. |
| 3 | Write research/design_proposals/06_...md after discussion; wait for plan approval. |
| 4 | Implement one owner-approved step per go; state inputs, outputs and acceptance tests first; run approved checks, report actual results, then stop. |
| 5 | Produce the complete upload-ready Kaggle package; uploading still needs explicit OK. |

Phase 2 topics: model selection; avatar vs generative video; text-to-gloss vs direct text-to-motion;
actual sentence/video lengths; deadline; reviewer availability; current Kaggle quota; and upload scope.
Reviewer availability limits linguistic claims; it is not a prerequisite to other approved work.
The avatar route is the current accepted design; a generative-video change needs discussion.
Check model feasibility against actual corpus, time and available GPU. Do not promise correctness
for every Bangla sentence or signer-independent generalisation.

## Requirements for the future plan

Every part needs purpose, inputs, exact steps, commands labelled EXECUTABLE NOW or PROPOSED,
files created, verification, pass/fail criteria, common errors, recovery, time estimate and approval gate.
Cover data/QC, leakage-safe splits, models, schedule, experiment matrix, evaluation, semantic retrieval,
rendering, side-by-side video, optional UI, Kaggle operation, risks and timeline.
Every number must be MEASURED, ESTIMATE or UNKNOWN. No proposal 06 is created during Phase 0.

## Requirements for the future Kaggle package

Include approved derived features, no raw videos or raw face mesh, SHA-256 UPLOAD_MANIFEST.csv,
pinned code commit or a hashed source archive, requirements, configs, one notebook per selected model,
evaluation/rendering notebooks and a step-by-step README.
Explain private dataset creation, GPU selection, Save Version, timeout recovery/resume,
bringing outputs back to the PC, and verifying checksums.
The earlier private raw-video exception was for kaggle400 only; it does not extend this new package.
Quota snapshot is owner-reported in ADR-0038. Actual allocated GPU, throughput and current Kaggle
UI/runtime/package compatibility remain UNKNOWN until checked later. Concrete contents/audience
are the active Phase 2 scope question; no actual upload permission is requested before package review.

## Tracking and reply format

- PROGRESS.md: dated done, in progress, next and blocked status.
- agent_docs/test_log.md: actual commands, results and failures; exact command ledgers may be linked.
- agent_docs/decisions.md: confirmed owner decisions only; continue the existing numbering after ADR-0031.
- agent_docs/open_questions.md: unresolved topics without inventing answers.
- work/registry.csv: run ID, model, seed, config/data/split/feature hashes, git commit, metrics and status.
  Keep this ignored and preserve existing version-local registries.
- End every reply with what was done, what is running/pending, and the next step/input needed.
