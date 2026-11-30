# Phase 1 - Fix-First Assessment

Date: 2026-11-28.
Status: PROPOSALS FOR OWNER REVIEW. Phase 1 assessment only; no implementation approval implied.
Research roadmap: Phase 4. Active staged workflow: Phase 1 complete, waiting for Phase 2 approval.
Authority: ADR-0032 to ADR-0034; full_dataset_workflow_requirements.md.

## Scope and evidence

The owner authorised "Phase 1 go": identify actual issues, explain impact, propose corrections and
estimate effort. No implementation, training, extraction, runtime tests, dependency actions, uploads
or Git mutations were performed. No proposal 06 was written.

Labels: MEASURED means source/config/artifact inspection; HISTORICAL MEASURED means saved run evidence;
OWNER-CONFIRMED is the owner's instruction; ESTIMATE is an unmeasured effort projection;
UNKNOWN means not measured or decided.
All times below are ESTIMATE engineering effort unless explicitly UNKNOWN. They exclude owner
discussion, review availability, installation/download/upload time and model training. No full-project
delivery date is implied. The priority order is a proposal, not an approved execution schedule.

The real gloss source is settled: FinalSheet2.xlsx Names joined by Index across this corpus.
No additional glossary-review requirement is introduced. Independent expert validation is still
unmeasured and limits claims; it is not a prerequisite to approved engineering work.

## Corrections to historical known-problem statements

| Old statement | Current evidence | Consequence |
|---|---|---|
| All training runs were dirty | HISTORICAL MEASURED: three main k400 run.json files record dirty=false and package commit 933e9032ac3a3664e447c4e658a335f0ed621ffa. Pilot dirty flags remain historical facts. | Retain both histories; do not relabel old runs or force a commit to continue new work. |
| Training has no GPU support | MEASURED source plus saved runs: CUDA support already exists and main k400 runs used cuda:0. | Adapt the existing device layer; do not rebuild it from scratch or promise use of both GPUs. |
| There are no Kaggle notebooks/results | MEASURED Phase 0 inventory: ten k400 notebooks and saved training/evaluation/report artifacts exist. | Reuse their working pieces; they are not yet a full-corpus feature-only package. |
| Velocity loss must be added | MEASURED code: masked position, velocity and length losses already exist; _val_loss monitors position only. | Diagnose damping and validation selection before choosing new losses/weights. |
| The corpus has about 3,456 unique sentences, all 10-30 s | MEASURED saved manifest: 3,456 stored unique video hashes, 3,378 normalized sentences; duration 1.300-47.731 s, median 6.3515 s. | Video count, sentence count and sequence length are separate facts. |

## Fix-first register

### F01 - Connect the confirmed source to the executable pipeline

- Evidence: MEASURED. train_gloss2motion.py::input_tokens uses sentence_norm or G0-derived gloss_auto
  plus tags_auto. train_text2gloss.py::make_pairs supports reviewed/g0 only. avatar/demo.py::run_demo
  calls G0; the trained Model A is not in the current inference path. Old review and source-label
  restrictions still appear in the CLI.
- Why it matters: Updated rules alone do not change what a run learns from. Continuing unchanged
  would use G0 targets while labelling the new run as FinalSheet2 real-gloss conditioning.
- Proposed correction: Add a distinct source adapter for FinalSheet2 Names/Index and its sheet,
  normalization and label-source fingerprints. Route training and inference through the selected
  source; align inherited review guards with ADR-0032/0033. Keep old G0/mock adapters and saved
  artifacts available with their original identities. New source means a new run, not an overwrite.
- Effort: ESTIMATE 0.5-1 engineering day. Includes focused adapter/provenance/regression checks later.
- Owner topic: F02 determines whether a distinct learned Model A is possible.

### F02 - Define a meaningful text-to-gloss task

- Evidence: MEASURED in Phase 0: workbook named fields are Names and Index, with no separate
  natural-language/gloss pair. OWNER-CONFIRMED: Names is the real corpus gloss.
- Why it matters: Using Names for both source and target creates a copy/normalization task. Its WER,
  BLEU or chrF cannot establish learned Bangla-to-BdSL word-order translation.
- Proposed correction: In Phase 2, clarify whether a separate natural-language input field exists.
  If it does, preserve its pairing by Index. If it does not, discuss direct gloss-conditioned motion
  as the supported task and explicitly define how the requested arbitrary Bangla input will map
  to that gloss representation. Do not invent missing text/gloss pairs or choose this design silently.
- Effort: ESTIMATE 15-30 minutes for the initial discussion; any new paired-data work is UNKNOWN.
- This is a design question, not a new prerequisite to the approved assessment/planning workflow.

### F03 - Stabilise line endings and distinguish transport/content hashes

- Evidence: MEASURED: core.autocrlf=true and .gitattributes absent. Saved manifest and split byte
  hashes currently match. Historical pilot CSV hashes changed across working/committed copies.
- Why it matters: The same text can get different raw SHA-256 values after a checkout, obscuring
  whether labels/splits changed and causing false resume/integrity failures.
- Proposed correction: Define text LF and binary-file attributes; use canonical content fingerprints
  for semantic dataset/config identity and raw SHA-256 for exact uploaded/downloaded bytes.
  Keep historical lock/checkpoint fingerprints valid; do not renormalise or replace their source
  artifacts silently. Any Git staging/commit remains a separately authorised action.
- Effort: ESTIMATE 1-2 hours for policy/code integration and focused verification; a compatibility
  migration, if required, may add time.

### F04 - Reproducibility without a mandatory clean commit, and one compatible registry

- Evidence: MEASURED: provenance.py::result_run_policy still refuses dirty runs by default;
  package.py depends on git archive of committed files. The existing writer uses a multi-seed
  version-local schema; the newly requested ignored work/registry.csv is header-only with per-seed
  config/data/split/feature hashes. Existing append_registry replaces a matching run_id row.
- Why it matters: These executable assumptions conflict with the owner's newer nonblocking rule.
  A commit ID alone cannot reproduce uncommitted changes; using the existing writer on the new
  registry could discard required fields or collapse per-seed records.
- Proposed correction: Record commit, dirty flag and a versioned, hashed snapshot of the actual
  executed allow-listed code, plus its changes. Dirty state is disclosed rather than automatically
  refusing work or forcing a NOT FOR PAPER status. Define per-seed keys and all required hashes,
  metrics/status transitions; adapt writers explicitly and preserve historical registries.
  Keep synthetic/overfit status honest independently of the dirty flag.
- Effort: ESTIMATE 0.5-1 engineering day. No commit/push is part of this proposal.

### F05 - Add genuine full-corpus extraction and training support

- Evidence: MEASURED: cli.py::cmd_extract accepts pilot50 only; both trainer parsers list
  pilot50/kaggle400. full.yaml specifies a video root but does not implement a full trainer.
  K400 extraction/packaging helpers are subset-specific.
- Why it matters: Replacing a config filename is insufficient. Wrong routing could silently retain
  pilot/k400 manifests, labels, feature paths or preprocessing statistics.
- Proposed correction: Introduce a shared manifest-driven dataset adapter for the full eligible
  corpus. Extract each unique video SHA once, retaining source-row/Index mapping; preserve distinct
  videos of the same sentence inside one leakage group. Use train-only vocabulary/statistics/B0/B1.
  Add progress, failure/resume logs and version-specific output routing. Reuse existing extraction,
  device and checkpoint primitives.
- Effort: ESTIMATE 1-2 engineering days. Full extraction wall time UNKNOWN until a representative
  approved benchmark; no all-video extraction is started here.

### F06 - Preserve evaluation independence and complete leakage grouping

- Evidence: HISTORICAL MEASURED: k400 final TEST already ran; existing S1_v0 links only known
  shared segments such as the colour cluster. A full shared-segment scan remains unfinished.
- Why it matters: Exact dedup alone misses shared recordings. Previously examined test results
  cannot become a fresh final test for a changed model. "Unused rows" are not automatically
  independent videos or leakage groups.
- Proposed correction: Maintain an exposure history for prior pilot/k400 evaluations; identify
  prospective eligible held-out groups, excluding related exposed/used components as appropriate.
  Complete shared-segment candidate checking using available evidence and version the group links.
  Agree a fresh study split without erasing the historical one. Tune only on validation and persist
  test-attempt/final state across Kaggle output carry-over; no old test rerun.
- Effort: ESTIMATE 1-2 engineering days; full scan/review wall time UNKNOWN.
- The new split and exact claim protocol remain owner decisions in Phase 2/3.

### F07 - Handle long motion and long input safely

- Evidence: MEASURED source/config: inference clamps predicted length at max_frames, 300 in the
  base/pilot config and 360 for k400. At the configured 15 fps these caps represent 20/24 seconds
  (DERIVED from inspected config). Training batches use true full lengths, not this inference cap.
  The Transformer token-position embedding has a fixed capacity of 32 positions.
- Why it matters: Full-corpus targets can be longer than the inference output limit; long batches
  raise attention/padding memory use. Arbitrary user sentences can exceed token positions.
  The cap restricts output length; this inspection does not show that training clips are truncated.
- Proposed correction: Profile train/validation lengths and memory; make length/cap/OOV handling
  explicit and logged. Consider length buckets/frame-budget batches and a suitable token-position
  policy. Keep sentence identity and timing; no silent cropping or invented sign boundaries.
  Choose segmentation or hierarchical processing only after discussion if needed.
- Effort: ESTIMATE 0.5-1 engineering day; GPU memory/runtime benchmark UNKNOWN.

### F08 - Make hand quality, masks and mirroring visible before larger experiments

- Evidence: HISTORICAL MEASURED k400 QC: mean per-clip hand coverage is about 63.35% left and
  25.27% right. Mirroring/hand-side interpretation and full-corpus QC thresholds remain unresolved.
  Existing masks and short-gap interpolation are already implemented.
- Why it matters: More examples cannot repair systematically missing handshape or a side mismatch.
  Unreported missingness can make an apparently better metric misleading.
- Proposed correction: Aggregate full-corpus QC, retain masks/interpolation flags, inspect poor
  recordings and compare side conventions on permitted examples. Propose retain/mask/reprocess
  policies from measured distributions; record any exclusions and compare on a consistent set.
  Do not silently repair source videos or require an expert review to start unrelated work.
- Effort: ESTIMATE 0.5-1 engineering day for QC/reporting; any re-extraction time UNKNOWN.

### F09 - Remove unsafe B1 fallback behaviour

- Evidence: MEASURED source inspection at train_gloss2motion.py::b1_pool, especially line 79:
  after filtering index/hash/shared-group matches, an empty result falls back to different-index
  clips and then the entire training list. Those fallbacks can reintroduce excluded relationships.
  avatar/demo.py adds a later relationship check for matched non-pilot queries; that does not
  change the shared helper's contract. The k400 evaluator has its own baseline path.
- Why it matters: Reused full-data adapters or future small subsets must not accidentally retrieve
  a related ground-truth recording and make B1 appear better.
- Proposed correction: Return only eligible candidates. When none exist, emit a logged unavailable
  prediction and explicit coverage count; continue other items/models without silently substituting
  a forbidden clip. Report comparable-item and coverage results.
- Effort: ESTIMATE 2-4 hours including an adversarial empty-safe-pool test in the implementation step.
- UNKNOWN: whether this branch affected any historical score. No claim of observed historical
  leakage is made; historical results are not silently recomputed.

### F10 - Diagnose damping and validation selection before changing model families

- Evidence: HISTORICAL MEASURED k400 gloss model: velocity ratio 0.14, hand-energy ratio 0.03;
  position errors beat B0/B1 but motion is strongly damped. MEASURED code: velocity/length terms
  exist; _val_loss selects by masked position L1 alone, at true lengths.
- Why it matters: Selecting only low position error can favour average-looking motion. A new
  architecture by itself does not establish that signs, motion energy or duration improved.
- Proposed correction: First establish comparable validation diagnostics for position, timing,
  velocity, hand energy and diversity, plus visual outputs. Investigate normalization/masks,
  length predictions and loss/selection weighting on train/validation only. Predefine the selection
  criterion before the fresh final test; retain Model B/B0/B1 and report trade-offs.
  Do not attribute damping to a single untested cause or promise a particular loss will solve it.
- Effort: ESTIMATE 0.5-1 engineering day for diagnostic/selection integration; tuning runs UNKNOWN.
- Loss weights and model choices remain proposals for Phase 2/3.

### F11 - Adapt Kaggle packaging and repair output integrity/recovery

- Evidence: MEASURED package.py permits the old private k400 raw-video archive and forbids .npz;
  it cannot serve the new derived-features-only request unchanged. setup.py::finish hashes outputs,
  writes OUTPUT_HASHES.csv and then calls _mark("finished"), changing STATE.json after hashing.
  Run-1 notes record unchecked pip failure, silent progress and cross-version test-lock concerns.
- Why it matters: The new package could contain the wrong artifact type; a correctly transferred
  STATE.json produces a false checksum failure; unnoticed dependency errors can fail late; timeouts
  or fresh notebook versions may lose experiment/test-attempt state.
- Proposed correction: Create a separate feature-only allow-listed package, source snapshot,
  requirements/configs, upload manifest and portable input/output layout. Finalise state before
  computing its hash (or explicitly version/exclude mutable state), validate dependencies before
  data/test access, and make checkpoint/output/test-attempt carry-over explicit. Adapt working k400
  notebook components to the new study. Include exact Kaggle operation/recovery instructions later.
  Preserve the existing k400 archive and accepted raw-video exception as historical scope.
- Effort: ESTIMATE 1-2 engineering days for shared foundation; new model-specific notebooks depend
  on Phase 2 model selection. Current Kaggle account quota/runtime compatibility are UNKNOWN.
- No installation, download, packaging upload or external account action is authorised here.

### F12 - Deliver browser-playable, comparable rendered outputs

- Evidence: MEASURED export.py::skeleton_video writes mp4v; historical run notes record browser
  playback failure. Existing VRM viewer records webm manually. B1 uses token Jaccard, not semantic
  embeddings. Full real-reference plus multi-model rendered-video automation is absent.
- Why it matters: A correct motion file is insufficient for a reliable video deliverable. Different
  rendering settings can make one model look better independently of its prediction.
- Proposed correction: Select and verify an available browser-playable export path; standardise
  camera/avatar/fps/postprocessing across model panels and preserve truthful duration/ended labels.
  Add a common export interface. Exact/nearest real-video reference presentation stays separate
  from training/evaluation retrieval and respects the local-video/feature-only Kaggle boundary.
- Effort: ESTIMATE 0.5-1 engineering day for codec/common-export foundations. Multi-model orchestration
  and semantic retrieval are goal additions below, not already implemented fixes.
- Any renderer/tool installation needs the owner's explicit OK later.

### F13 - Refresh execution docs and verify current path compatibility

- Evidence: MEASURED: canonical versions/shared layout exists but old documents still name work/
  as the execution root and some stored text contains question-mark replacements. Last full pytest
  was owner-reported 238 passed before cleanup; the current post-cleanup result is UNKNOWN.
- Why it matters: A copied historical command can read the wrong version or fail. Old or corrupted
  text is not reliable evidence of the present pipeline.
- Proposed correction: Provide one English current command map and mark older instructions as
  historical. During approved implementation verification, run the existing suite in the existing
  environment without package sync, then focused adapter/length/provenance/rendering checks.
  Re-run only when new changes/failures justify it; do not rerun the historical final evaluation.
- Effort: ESTIMATE 2-4 hours excluding investigation of previously unseen failures.
- This diagnostic test run is not a prerequisite to Phase 2 discussion.

## Requested additions after foundations and design discussion

These are new deliverables rather than repairs of existing implemented features.

| Addition | Proposed handling, pending owner design choice | Effort |
|---|---|---|
| Additional motion-model families | Select a feasible comparison set in Phase 2; retain Model B/B0/B1 and one common data/evaluation contract. No architecture selected here. | UNKNOWN until models/deadline/compute are agreed. |
| Semantic nearest-real-video reference | Decide embedding model/licence/availability; separate train-only baseline retrieval from illustrative reference search; label nearest sentences explicitly. A nearest clip is not query ground truth. | ESTIMATE 1-2 engineering days after an approved model is available; download/compute UNKNOWN. |
| Real-video plus model video composition | Use a shared renderer/exporter; perform reference-video composition locally if raw videos remain off Kaggle. Do not upload raw clips implicitly to make rendering convenient. | ESTIMATE 1-2 engineering days after export interfaces/model outputs exist. |
| Gradio/Streamlit UI | Optional after core data/training/export workflow; UI choice is a Phase 2 decision. | ESTIMATE 0.5-1 engineering day for a minimal UI, not a production service. |
| Human/BdSL evaluation | Record actual available reviewers and feasible protocol; without it make motion/engineering claims only. No fabricated validation and no reviewer gate on unrelated work. | UNKNOWN; not an engineering estimate. |

No sum of these estimates is a promised project timeline: tasks overlap and several depend on
undecided scope. A concrete schedule belongs in proposal 06 after Phase 2.

## Phase 1 outcome and next gate

The list is an evidence-based proposal; nothing in it is recorded as an accepted design decision.
No new ADR is created merely for authorising this assessment. The ignored global registry has no
new run rows because no experiment ran.

Next: wait for the owner's OK to enter Phase 2. Recommended first discussion topic is F02/G24,
the distinct natural-language input versus confirmed gloss source; it affects which models and text
metrics are meaningful. Discuss one topic at a time, at most three questions per message.
Do not begin Phase 2 questions or implementation before that OK. Do not write proposal 06 yet.

Command record: [Phase 1 inspection ledger](inspection_logs/2026-11-28_phase1_commands.md).
