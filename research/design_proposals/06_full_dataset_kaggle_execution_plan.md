# Proposal 06 - Full-Dataset Bangla-to-BdSL Avatar and Kaggle Execution Plan

Date: 2026-11-28. Project: D:/sign_avatar_cse498r.
Status: OWNER-APPROVED PLAN (ADR-0045); P01 implementation authorised by the subsequent go.
P01 cumulative technical checks PASS; owner Python suite and local native/Git regressions verified.
See agent_docs/P01_IMPLEMENTATION_REPORT.md for component evidence and original report history.
Later step/action gates remain; next is P02 only after owner go.
This file grants no independent upload, installation, model-download, commit or push permission.
Authority: owner decisions ADR-0032 through ADR-0043. The latest owner request asks for everything
together now, replacing serial discussion for the remaining recommendations.

## Read this first

This document supplies the full plan now. Confirmed choices remain confirmed. The optional choices
and technical settings below are PROPOSED for one consolidated review; they are not owner decisions
until the owner approves this plan or changes those items.

Approval update: the owner replied "go . giver me all" after the Kaggle explanation and explicit
plan/P01 prompt. ADR-0045 records consolidated plan approval and P01 go. The original proposal
wording/defaults below are retained as the approved schedule/settings, with every ESTIMATE still an
estimate. Further execution remains one approved step at a time. See agent_docs/P01_IMPLEMENTATION_REPORT.md.

- CONFIRMED: synthetic Bangla -> Model A -> original Names gloss -> motion -> VRM avatar.
- CONFIRMED: existing Model B NAR Transformer, attention BiGRU motion model, compact Progressive
  Transformer adaptation; B0 mean motion and B1 retrieval additional.
- CONFIRMED: three seeds per learned model; complete sentence/video pairs, length-aware batching,
  common rendering, private owner-only Kaggle package, derived data/text/code only.
- OWNER-REPORTED: one-week available window and current free Kaggle GPU quota 30h available of 30h.
  A BdSL-competent reviewer is available; no actual human/video review has been completed.
- PROPOSED DEFAULT: do not add direct-input motion training this delivery. Do not claim that an
  intermediate gloss is better than direct text without that comparison.
- PROPOSED DEFAULT: optional local Gradio UI only after core artifacts pass; localhost, no public
  share link. UI is not required to call the study complete.
- PROPOSED DEFAULT: LaBSE sentence embeddings for qualitative nearest-video retrieval, frozen and
  revision-pinned after explicit model-download approval. It is not a fourth motion model.
- PROPOSED DEFAULT: no back-translation score unless a separately validated, non-circular BdSL
  recognition/translation evaluator is actually available. Otherwise report NOT_RUN with a reason.
- No trained-result ranking, linguistic correctness, reviewer score, download permission or
  completion-time guarantee is implied.

Evidence labels used throughout:
MEASURED = current source/saved-artifact inspection; HISTORICAL MEASURED = saved earlier-run evidence;
MEASURED OWNER REPORT = the owner's account/window observation, not independent assistant verification;
ESTIMATE = proposed setting, target, count or engineering/resource allocation; UNKNOWN = not measured.
All proposed numeric hyperparameters, seeds, targets and time allocations are ESTIMATE unless stated
otherwise. Section IDs, file/version names, model IDs, references and command flags are identifiers.
A proposed target is not a measured outcome or a minimum-review administrative gate.

Command labels:
EXECUTABLE NOW means an existing read-only or existing verification action; it does not claim that
the command was executed in this planning step. PROPOSED means a future approved operation, often
an interface that must first be implemented and tested. No proposed bdsl.full command exists today.
Do not paste PROPOSED training/extraction commands into the current CLI and expect them to work.

The existing assistant-side venv Python trampoline previously failed with permission denied. An
owner-PC environment may work; current runtime compatibility is UNKNOWN. No uv sync, pip install or
model download is authorised now. Independent document/data checks already used PowerShell/.NET and
an existing bundled Node runtime, without installation.

## Existing evidence and artifacts

| Quantity or artifact | Classification and value |
|---|---|
| Original source rows / unique Index values | MEASURED 5,010 / 5,010 |
| Distinct stored video SHA-256 values | MEASURED saved manifest 3,456; not a fresh video rehash |
| Normalized unique Names glosses | MEASURED 3,378; different from the video count |
| Paired rows: expanded / same_as_gloss / blank | MEASURED 1,548 / 3,462 / 0 |
| Unique paired glosses: expanded / same_as_gloss | MEASURED 1,261 / 2,117 |
| Draft split rows: train / val / test | MEASURED 4,051 / 583 / 376 |
| Draft unique gloss representatives: train / val / test | MEASURED 2,717 / 398 / 263 |
| Known connected leakage blocks in paired draft | MEASURED 3,339 |
| Random unique-gloss review sample | MEASURED 100, stratified 50 per type; review fields empty |
| Duration, original rows: min / median / max | MEASURED saved metadata 1.300 / 6.3515 / 47.731 seconds |
| Rows longer than historical k400 generation cap | MEASURED 10 over 24 seconds; 7 distinct stored video hashes |
| Feature grid and model representation | MEASURED code: 15fps grid; 208 values/frame with masks |
| Full current-corpus features/QC/epoch times | UNKNOWN |
| Old pilot results | Pipeline engineering tests, not generalisation evidence |
| Old k400 final test | Already consumed; preserve lock/results; do not rerun |
| Human review | NOT_PERFORMED; availability is OWNER-REPORTED |

Existing paired workbook:
work/paired_dataset/FinalSheet2_paired.xlsx
Main columns: Index, Gloss (Names), Bangla_Sentence, Sentence_Type.
Auxiliary sheets: Review_Sample, Same_As_Gloss, Split_Summary, Provenance.
Also present: paired_split.csv, same_as_gloss_rows.csv, same_as_gloss_review.csv,
manual_review_sample.csv, generation_metadata.json, verification_report.json, ARTIFACT_MANIFEST.csv.

Original source SHA-256:
15348b36e11ea8f0c6f03098268a4c8b94f57d53503bee0b314afb6d6f8ad64c

Saved paired workbook SHA-256:
5344cff314c2cf1bef3630d540cc083abfb7ec54952907e14db48233672fed15

Historical k400 final-test lock SHA-256:
7a099550782599786bce0c035b89f30a729027835addcaf8c60c4e21df81168e

The paired inputs are synthetic: assistant-authored grammar templates plus MEASURED 348 individual
rewrite entries and deterministic normalization. They are not independent per-row external LLM calls.
Exact serving-model revision is UNKNOWN. Short/uncertain phrases remain nonblank near-copies.
The original gloss spelling/bytes are preserved. Same-as-gloss includes already-grammatical near-copies.

## End-to-end data preparation and why each step exists

1. Read the original Names/Index mapping and the separate paired workbook; verify IDs/source hashes.
   This keeps videos, gloss targets and synthetic inputs aligned without changing source data.
2. Verify the video manifest, deduplicate by content SHA, retain every original Index as an alias.
   This avoids training repeatedly on identical footage or wasting extraction on duplicate files.
3. Extract each unique video once, storing derived points/masks/timestamps and derived facial features.
   Pixels/raw dense face mesh remain local and outside the Kaggle export.
4. Measure detection coverage, gaps, units, orientation/mirroring and segment overlap; preserve masks.
   Missing hands must not become apparently valid zero-coordinate supervision.
5. Union duplicates/shared-segment links/identical normalized labels and synthetic inputs into blocks.
   Keep each block in one split and exclude previously exposed components from the fresh test.
6. Retain complete sequences; batch similar lengths and use smaller batches for longer clips.
   There are no time-aligned sub-sentence labels permitting arbitrary cuts.
7. Fit vocabularies/scalers/B0/B1 pools on training data only, then freeze their fingerprints.
8. Train Model A on unique synthetic-Bangla -> Names pairs and all motion families on the same
   eligible unique-video/Names mapping. Report both sentence types and actual eligible denominators.
9. Tune on validation; freeze all runs/protocol before the single final evaluation.
10. Generate motion, apply common rendering, then assemble raw real-video reference panels on the PC.

PROPOSED full-data training unit: one canonical item per exact video hash with all aliases preserved;
Model A has one canonical item per normalized gloss. Different recordings of the same gloss remain
distinct motion examples in one split. If the source audit finds conflicting labels for one video,
flag them for an explicit documented resolution; do not invent a target or silently drop records.
Full dataset means all eligible unique videos, with original-row coverage/exclusions reported, not
the old pilot or k400 subset. Final eligible counts are UNKNOWN until audit/extraction/QC.

## Proposed layout and execution conventions

New outputs belong under versions/full_v1/ (PROPOSED new version, never overwrite existing state):
data/, features/by_sha/, qc/, preprocessing/, runs/, eval/, render/, review/, state/, reports/.
Version-specific notebooks belong under versions/full_v1/notebooks/.
Shared implementation remains in src/bdsl/, configs/ and web/avatar_viewer/.
Final local upload staging: work/export/full_v1/kaggle_package/ (ignored).
Tracking: PROGRESS.md, agent_docs/* and ignored work/registry.csv.

Before implementation, verify that target paths are new and protected by ignore policy. Do not
move/delete legacy state, change old locks or force-add ignored data. A public code commit/push
needs separate explicit permission; an allowlisted, hashed code archive can pin dirty working code.

EXECUTABLE NOW - existing read-only identity checks, PowerShell from the project root:
~~~powershell
Set-Location -LiteralPath 'D:/sign_avatar_cse498r'
Get-FileHash -LiteralPath 'dataset/initial_dataset/FinalSheet2.xlsx' -Algorithm SHA256
Get-Content -LiteralPath 'agent_docs/decisions.md' -Tail 45
git status --short
~~~

For later existing-environment Python operations, use no-sync/offline settings. These environment
assignments themselves install/download nothing:
~~~powershell
$env:UV_NO_SYNC = '1'
$env:UV_OFFLINE = '1'
$env:UV_PYTHON_DOWNLOADS = 'never'
$env:PYTHONDONTWRITEBYTECODE = '1'
~~~
Commands below using uv/Python are PROPOSED until the approved runtime step confirms they work.

## P01 - Reproducibility, runtime and shared fixes

**Purpose:** implement F01/F03/F04/F09/F11/F13 foundations without a mandatory clean commit.
**Inputs:** current source, Phase 1 fix list, accepted ADRs, existing environment and version state.
**Exact steps:** inspect target roots; add LF/binary .gitattributes policy; leave historical CSV bytes/
locks intact; distinguish canonical content hashes from transport-byte hashes. Snapshot allowlisted
executed source with commit/dirty/archive hashes. Adapt per-seed registry schema/status transitions.
Remove inherited review/dirty refusals for the new approved source path while retaining honest
provenance and historical adapters. Fix B1 empty-safe-pool fallback to explicit unavailable coverage.
Finalize state/events before export hashes. Run existing suite once in the existing environment.
**Commands:**
EXECUTABLE NOW: git diff --check
PROPOSED:
~~~powershell
uv run --no-sync --offline pytest -q
uv run --no-sync --offline python -m bdsl.full env-check --data full_v1
uv run --no-sync --offline python -m bdsl.full snapshot-code --data full_v1
~~~
**Files created:** .gitattributes; new full-data interface/modules; environment/provenance reports;
allowlisted source snapshot; compatible registry writer/tests. No Git staging/renormalize/commit.
**Verification:** focused line-ending/content-hash, resume/registry, source-adapter and adversarial
no-safe-retrieval tests; actual imports/device inventory; historical lock/source hashes unchanged.
**Pass/fail:** actual required checks pass and provenance is complete, or exact failures are reported.
A dirty tree is not a failure. A dependency/import failure is not relabelled PASS.
**Common errors:** uv tries sync; blocked trampoline; a CPU torch wheel replaces CUDA; registry columns lost.
**Recovery:** stop automatic dependency mutation, use the existing owner-PC runtime or an approved
compatible runtime; request only a concrete necessary install/download action when identified.
**Time:** ESTIMATE 4-8 active engineering hours; unexpected runtime repair UNKNOWN.
**Approval gate:** after plan approval, owner go for this step; dependency/Git actions separately explicit.

## P02 - Real-gloss adapter and synthetic-pair quality

**Purpose:** connect the confirmed Names target and preserve synthetic provenance/copy-sensitive types.
**Inputs:** unchanged workbook, paired artifacts, Index mapping, generation metadata and review sample.
**Exact steps:** rerun independent saved-file checks; create new adapter with explicit source/target/type
fields; preserve all Index aliases and original gloss strings. Normalize separately for tokenization/
metrics without mutating source. Add identity/copy baseline. Prepare pseudonymous review forms;
record actual corrections only in a new version/change log, never in the original workbook.
**Commands:**
EXECUTABLE NOW - existing verifier:
~~~powershell
& 'work/paired_dataset/verify_saved_files.ps1'
~~~
PROPOSED:
~~~powershell
uv run --no-sync --offline python -m bdsl.full pairs --source 'dataset/initial_dataset/FinalSheet2.xlsx' --paired 'work/paired_dataset/FinalSheet2_paired.xlsx' --data full_v1
~~~
**Files created:** versions/full_v1/data/paired_manifest.csv, PAIR_PROVENANCE.json, review/pair_review.csv.
**Verification:** exact Index/source-gloss mapping, nonblank input, valid types, representative selection,
source and artifact hashes; identical normalized expanded rows reclassified/reported rather than hidden.
**Pass/fail:** complete source coverage and explicit synthetic/type fields; actual review entries only.
No human-reviewed claim without evidence; uncertainty remains flagged rather than invented.
**Common errors:** Names used as both fields accidentally; punctuation-only copies called expanded;
reviewer availability mistaken for a signed review.
**Recovery:** reject the new adapter export, correct derived mapping/version, rerun the focused check.
**Time:** ESTIMATE 2-4 engineering hours; actual human-review time UNKNOWN.
**Approval gate:** owner go for adapter/review preparation; no reviewer contact/sharing is performed implicitly.

## P03 - Manifest, exact deduplication, exposure and draft split

**Purpose:** reserve a fresh evaluation population while covering the eligible full corpus.
**Inputs:** saved manifest/S1, raw source files read-only, paired split, pilot/sample/k400 exposure records.
**Exact steps:** verify IDs/metadata and refresh source content hashes with a resumable audit if needed;
map exact duplicates to canonical video hashes. Union normalized Names, identical synthetic input,
video hash, known segment links and prior group IDs. Preserve draft membership where compatible;
promote collision/exposed groups as documented. Save exposure ledger. Finalize only after P04
segment/QC evidence; no model training starts against an unversioned moving split.
**Commands - PROPOSED:**
~~~powershell
uv run --no-sync --offline python -m bdsl.full manifest --data full_v1 --resume
uv run --no-sync --offline python -m bdsl.full split --data full_v1 --draft 'work/paired_dataset/paired_split.csv' --exposure-history prior
~~~
**Files created:** data/manifest.csv, aliases.csv, exposure.csv, groups.csv, split_draft.csv, SPLIT_REPORT.md.
**Verification:** no Index/hash/normalized-gloss/identical-input/known-segment block crosses splits;
exposed components excluded from new test; canonical video aliases cover every original row.
**Pass/fail:** exact/known-group checks clean with explicit denominators. Unknown shared-segment
coverage remains a stated limitation, not a fabricated signer/session-disjoint guarantee.
**Common errors:** splitting rows independently; training duplicate copies; assuming unused Index means
unseen recording; overwriting S1/k400 final-test state.
**Recovery:** correct group unions/exposure and rebuild the new split before training; invalidate only
new dependent artifacts with changed fingerprints; preserve historical results.
**Time:** ESTIMATE 2-4 engineering hours; full disk hashing wall time UNKNOWN.
**Approval gate:** owner go for read-only source audit/derived split; approve final split fingerprint after P04.

## P04 - Full extraction, QC, shared segments and complete sequences

**Purpose:** produce usable privacy-filtered motion supervision with visible missingness.
**Inputs:** canonical video manifest, existing VIDEO-mode extractor/model/config, source orientation/timestamps.
**Exact steps:** benchmark representative train/validation durations first; extract each unique SHA once
on desktop CPU, with atomic writes/checkpoints/failure log and source aliases. Preserve full extent on
the existing grid; no arbitrary chunks. Store derived body/hands/expression/head/mask/time fields only.
Check missingness, timing gaps, nonfinite values, shoulder-width/hand units and hand-side conventions.
Check duplicate/shared-segment candidates using locally computed evidence and reviewer/manual checks
where needed; retain unresolved cases honestly. Finalize groups/splits with P03 before fitting anything.
**Commands - PROPOSED:**
~~~powershell
uv run --no-sync --offline python -m bdsl.full extract --data full_v1 --mode video --unique-sha --benchmark --split train
uv run --no-sync --offline python -m bdsl.full extract --data full_v1 --mode video --unique-sha --resume
uv run --no-sync --offline python -m bdsl.full qc --data full_v1 --segment-audit
uv run --no-sync --offline python -m bdsl.full split --data full_v1 --finalize-data
~~~
**Files created:** features/by_sha/, qc/coverage.csv, failures.csv, timing.csv, segment_candidates.csv,
SEGMENT_AUDIT.md, final groups/split/aliases and DATA_FREEZE.json.
**Verification:** artifact schema/privacy/content hashes; no pixel/dense-face arrays; all clips extracted
or explicitly failed; masks/interpolation distinguished; restart skips verified completed work.
**Pass/fail:** no unreadable/unreported training target; no cross-split known segment. Missing hand
detections are measured/stratified, not automatically declared acceptable. QC policy/exclusions and
remaining unresolved overlap are explicit. No minimum reviewer count halts unrelated approved work.
**Common errors:** duplicate extraction, stale feat_ver, wrong mirror convention, false-valid zero hands,
privacy guard mistaken for an actual whole-package audit.
**Recovery:** resume failed hashes only; version any extractor/QC change; reconcile split before runs.
Do not crop/drop long examples to make an OOM disappear or silently claim complete coverage.
**Time:** ESTIMATE 3-6 engineering hours; full extraction/segment-scan wall time UNKNOWN until benchmark.
**Approval gate:** owner go for benchmark/full extraction; review proposed QC exclusions and final data/split.

## P05 - Train-only representation, batching and timing benchmark

**Purpose:** one comparable data/mask/length contract for all motion families.
**Inputs:** finalized eligible features/split, P02 pairs, exact feature/layout hashes.
**Exact steps:** fit vocab/scaler and B0/B1 pools only on train. Use the current derived representation
initially, after checking units. Length-bucket shuffled train batches; preserve masks/full sequences.
Replace fixed token-position assumptions; benchmark short/median/long train/val examples. Use actual
GPU/VRAM, peak memory and seconds/batch to forecast the entire matrix. Do not use final-test target
lengths or scores to choose caps. Handle unsupported user inputs with an explicit message, not a
silently cropped prefix.
**Commands - PROPOSED:**
~~~powershell
uv run --no-sync --offline python -m bdsl.full preprocess --data full_v1 --fit-split train
uv run --no-sync --offline python -m bdsl.full benchmark --data full_v1 --split val --models model_b attn_bigru progressive
~~~
**Files created:** preprocessing/vocab*, standardizer.npz, PREPROCESS.json, LENGTH_POLICY.json,
reports/BENCHMARK.json and quota_forecast.csv.
**Verification:** changing held-out targets cannot change fitted training statistics; padded/missing
values have no loss contribution; longest supported examples run without hidden clipping; feature
units/part boundaries correct; limited checkpoint/resume comparison on train/val only.
**Pass/fail:** contract and forecast are measured, or limitations/failures reported. Full-data fit within
the resource window is UNKNOWN until this stage. No model-quality pass is invented.
**Common errors:** fixed token positions overflow; long padding wastes memory; missingness inflates
derivatives; oracle target durations leak into inference.
**Recovery:** reduce physical batch size/adjust accumulation/bucketing within the declared policy;
report needed resource/scope changes instead of silently reducing seeds/data.
**Time:** ESTIMATE 2-4 engineering hours plus GPU allowance below.
**Approval gate:** owner go for preprocessing/benchmark; confirm any material scope/representation change.

## P06 - Model A, synthetic Bangla to original Names

**Purpose:** the actual learned front end, with honest copy-sensitive evaluation.
**Inputs:** unique normalized-gloss representatives, synthetic input/type fields, train-only vocabulary.
**Exact steps:** adapt existing GRU/attention training and inference to paired fields; train independently
for the proposed seeds; include input-copy baseline. Decode a predicted gloss, then send that result
to each motion family for end-to-end evaluation/demo. Keep oracle-Names evaluation separate.
**Commands - PROPOSED:**
~~~powershell
uv run --no-sync --offline python -m bdsl.full train-text --data full_v1 --seeds 42 43 44 --config 'configs/full_v1/model_a.yaml'
uv run --no-sync --offline python -m bdsl.full evaluate-text --data full_v1 --split val
~~~
**Files created:** runs/model_a/seed*/, vocab/config/checkpoints/curves/predictions, val_text_by_type.csv.
**Verification:** trained input/target fields and types correct; no fake review guard required for owner-
confirmed Names source; targets never pass through G0; resume fingerprints match; demo really uses A.
**Pass/fail:** valid resumable runs/outputs for every required seed, actual WER/BLEU/chrF and baseline
on validation; improvement is a research outcome, not a condition that permits fabricating success.
**Common errors:** training a Names->Names copy task; reporting G0 agreement as real-gloss accuracy;
mixing synthetic scores with human-input claims; collapsed EOS/UNK output.
**Recovery:** debug on training examples/overfit mode labelled pipeline test, fix decoding/source mapping,
start a new fingerprinted run as needed, never tune on final test.
**Time:** ESTIMATE 2-4 engineering hours; GPU allocation is a cap, not predicted convergence.
**Approval gate:** owner go for Model A implementation/run; no model/package installation implicit.

## P07 - B0, B1 and existing Model B on the new source

**Purpose:** retain meaningful baselines and a comparable existing learned architecture.
**Inputs:** common train-only representation/pools, Names input, finalized split/config.
**Exact steps:** compute B0 from train; B1 retrieval uses only unrelated train candidates, never fallback
to forbidden data. Record unavailable coverage. Retrain Model B architecture on this new source;
diagnose motion damping with free-running validation, energy and duration diagnostics.
**Commands - PROPOSED:**
~~~powershell
uv run --no-sync --offline python -m bdsl.full baselines --data full_v1 --split val
uv run --no-sync --offline python -m bdsl.full train-motion --data full_v1 --model model_b --seeds 42 43 44
~~~
**Files created:** runs/model_b/seed*/, baselines/, val_model_b.csv, retrieval_coverage.csv, curves.
**Verification:** train-only pool/statistics; adversarial empty-safe-pool check; predicted rather than
oracle duration; long sequences retain extent; source hash distinguishes new Names from historical G0.
**Pass/fail:** correct baseline contract/coverage, finite generated motion and true per-seed status.
Low coordinate error does not by itself pass a sign-correctness criterion.
**Common errors:** using old weights under a new label; leakage via B1 fallback; mean-like damped motion;
position-only validation hiding timing/motion collapse.
**Recovery:** investigate masks/normalization/loss and selection on validation; report trade-offs. Preserve
the existing architecture identity and document any shared bug fixes; no old final evaluation rerun.
**Time:** ESTIMATE 2-4 engineering hours plus measured training later.
**Approval gate:** owner go for baselines/Model B step after shared contract checks.

## P08 - Attention BiGRU motion model

**Purpose:** add a recurrent learned motion baseline under the same supervision.
**Inputs:** common Names tokens, points/masks, train/val split and shared metrics.
**Exact steps:** build bidirectional GRU encoder, attention and continuous-pose GRU decoder; use
documented teacher forcing during training and autoregressive free-running decoding during validation/
inference, with predicted stopping/duration. Reuse shared losses/provenance/renderer interfaces.
**Commands - PROPOSED:**
~~~powershell
uv run --no-sync --offline python -m bdsl.full train-motion --data full_v1 --model attn_bigru --seeds 42 43 44
~~~
**Files created:** shared recurrent model/config/tests; runs/attn_bigru/seed*/, validation outputs.
**Verification:** shapes/masks, tiny train-only overfit, free-running sequence/stopping, resume and common
interface, parameter count and timings measured rather than copied from a text tutorial.
**Pass/fail:** required runs generate valid predicted-length motion with correct provenance; no leakage.
Accuracy/meaning improvement remains an empirical result.
**Common errors:** teacher-forced validation presented as free-running; drift; EOS/duration never stops;
whole sequence labels assigned to arbitrary chunks.
**Recovery:** inspect train/validation decoding, adjust only recorded settings within tuning budget;
retain complete pairs; report generation guard hits and budget-limited runs.
**Time:** ESTIMATE 4-8 engineering hours; new-family runtime UNKNOWN.
**Approval gate:** owner go for this model implementation and its run.

## P09 - Compact Progressive Transformer adaptation

**Purpose:** compare a counter-based continuous-pose Transformer with the existing NAR model.
**Inputs:** same Names/feature/mask contract and counter/time targets constructed from training sequences.
**Exact steps:** implement compact causal pose decoder with counter prediction/conditioning and native
autoregressive inference. Record exactly how the published mechanism is adapted; do not merely
rename the NAR model. Unit-test counter/stopping/masks; train the required seeds.
**Commands - PROPOSED:**
~~~powershell
uv run --no-sync --offline python -m bdsl.full train-motion --data full_v1 --model progressive --seeds 42 43 44
~~~
**Files created:** progressive model/config/counter tests, ADAPTATION_NOTES.md, runs/progressive/seed*/.
**Verification:** counter progresses/stops under explicit rules, no future-pose leakage in causal
attention, no held-out target length at inference; model differences and parameter counts recorded.
**Pass/fail:** valid free-running motions and per-seed provenance; correct adaptation label. Matching
published PHOENIX results is not a promised outcome on this corpus/representation.
**Common errors:** copying incompatible historical dependency stack; oracle counter/end length at
inference; failed stopping; reporting this as an exact published-method reproduction.
**Recovery:** implement against the tested current environment after approval; use training/validation
diagnostics and logged safety guards; identify incomplete runs honestly.
**Time:** ESTIMATE 6-12 engineering hours; runtime/optimization difficulty UNKNOWN.
**Approval gate:** owner go for adaptation/model step; any needed dependency action separately approved.

## P10 - Experiment matrix, scheduling and validation freeze

**Purpose:** make every run comparable and reserve the final test.
**Inputs:** approved configurations, benchmarks, finalized hashes and registry.
**Exact steps:** run the matrix below; log one row per model/input/seed. Use equal declared tuning
opportunity, whole eligible data, the same validation protocol and fixed settings before final test.
Select checkpoints with the proposed free-running standardized position/velocity/log-duration
composite; also publish separate energy/diversity/duration diagnostics. No selecting the best test seed.
**Commands - PROPOSED:**
~~~powershell
uv run --no-sync --offline python -m bdsl.full validate-study --data full_v1
uv run --no-sync --offline python -m bdsl.full freeze --data full_v1 --split val
~~~
**Files created:** work/registry.csv rows; versions/full_v1/reports/validation_comparison.csv;
state/FROZEN_STUDY.json with checkpoint/config/data/code/feature/split/metric hashes and run statuses.
**Verification:** required independent seeds present, all hashes consistent, failures/budget limits
visible; vocab/scaler/retrieval pools train-only; freeze includes reporting/human-sample settings.
**Pass/fail:** internally valid frozen study, or explicitly incomplete matrix. Missing seeds do not
become duplicated checkpoints or a falsely complete mean. A poor model remains reportable.
**Common errors:** comparing different clip sets or oracle lengths; replacing run IDs; hidden tuning
trials; using a validation formula different from the declared selection metric.
**Recovery:** correct the new study before final exposure; maintain old run records and identify
superseded runs. If time is insufficient, discuss a scope revision rather than silently changing it.
**Time:** ESTIMATE 1-3 orchestration hours plus actual GPU runs.
**Approval gate:** owner go for orchestration/freeze and review the concrete frozen validation report.

ESTIMATE proposed seed IDs: 42, 43, 44. Confirming the plan adopts these settings, not past results.

| Planned experiment | Input | Seeds/status basis | Output comparison |
|---|---|---|---|
| Copy baseline | synthetic Bangla | deterministic baseline | Synthetic text metrics, overall and both types |
| Model A | synthetic Bangla -> Names | ESTIMATE three runs | WER/BLEU/chrF vs Names |
| B0 | train-only mean | deterministic baseline | Motion metrics and coverage |
| B1 | unrelated train-only retrieval | deterministic baseline | Motion metrics and unavailable coverage |
| Model B | Names -> motion | ESTIMATE three runs | Common motion metrics |
| Attention BiGRU | Names -> motion | ESTIMATE three runs | Common motion metrics |
| Progressive adaptation | Names -> motion | ESTIMATE three runs | Common motion metrics |
| Shared end-to-end route | predicted A gloss -> each frozen motion model | reuse frozen checkpoints | Accumulated text/motion error separated from oracle-gloss results |
| Optional direct-input ablation | synthetic Bangla -> Model B motion | PROPOSED DEFAULT: not scheduled | No claim that gloss is superior |
| Frozen BERT/diffusion/VQ-VAE | future options | not required by accepted family set | No fabricated result row |

ESTIMATE motion runs: nine. ESTIMATE Model A runs: three. Baselines add no independent learned seeds.

ESTIMATE starting settings for plan review, benchmark-adjustable before freeze:
- Model B: retain measured existing architecture dimensions initially (d=192, heads=4, encoder/decoder
  layers=3/3, feedforward=512); changes require recorded validation evidence.
- BiGRU: proposed encoder hidden=128 per direction, layers=2; decoder hidden=256; attention=128.
- Progressive adaptation: proposed d=192, heads=4, encoder/decoder layers=2/2, feedforward=512.
- Common starting optimizer: AdamW, lr=0.0005, weight decay=0.01, dropout=0.1, gradient clip=1.0.
  Start with existing position/velocity/length weights, then document any train/val-only tuning.
- Proposed effective batch=8; physical batch may become 1 or 2 for long sequences, with accumulation.
  These are settings, not a VRAM-fit claim.
- Proposed maximum=120 epochs, patience=12 validation checks, with a common measured wall-budget
  policy; budget-limited runs explicitly labelled. Do not imply convergence from a time cap.
- Proposed initial safety duration guard=60 seconds at the chosen grid, flagged whenever hit.
  It is an application/resource guard, not a true test-length input or silent source cropping.
  Final guard/token policy is fixed using train/validation and resource evidence before test.
- Proposed Model A decoder guards and teacher-forcing schedules must be explicit in configs;
  no hidden defaults or silent prefix truncation.

## P11 - Final metrics, confidence intervals, subsets and human evaluation

**Purpose:** one final frozen study evaluation with transparent units and claims.
**Inputs:** frozen checkpoints/protocol, eligible fresh test, authoritative attempt ledger and real reviewer.
**Exact steps:** validate all code/dependencies before test access; persist an attempt marker on the PC
before launching the final cloud version. Generate every required model/seed and baseline prediction
in one planned final evaluation workflow; save immutable predictions/hashes. Compute metrics,
paired block bootstrap, subsets and blinded review samples; no tuning afterwards.
**Commands - PROPOSED, only after final-evaluation approval:**
~~~powershell
uv run --no-sync --offline python -m bdsl.full mark-final-attempt --data full_v1 --freeze 'versions/full_v1/state/FROZEN_STUDY.json'
~~~
PROPOSED on Kaggle:
~~~bash
python -m bdsl.full evaluate-final --data full_v1 --freeze /kaggle/working/full_v1/state/FROZEN_STUDY.json
~~~
**Files created:** persistent PC attempt record, state/FINAL_TEST_STATE.json, frozen predictions,
eval/per_item.csv, comparison.csv, bootstrap.csv, figures/, human review forms/results with real dates.
**Verification:** all fingerprints and attempt state, baseline exclusion, native prediction durations,
mask handling, valid denominators and real review records. Reporting reuses immutable final predictions.
**Pass/fail:** one documented attempt and honest complete/incomplete results; no implicit retry after
a crash/timeout. Contact the owner about any failure; old k400 exception does not authorise new retries.
No global one-time guarantee is claimed from an ephemeral notebook file alone: the persistent PC
ledger/operator history is authoritative and must be carried across sessions/versions.
**Common errors:** fresh session loses test lock; reading test to install/debug; best-test-seed choice;
mixed metric units; fixed/blank human scores; confidence intervals treating frames as independent.
**Recovery:** report the consumed failed attempt and surviving outputs; derive tables/plots from saved
frozen predictions when possible. Any new test exposure needs an explicit fresh evaluation decision.
**Time:** ESTIMATE 2-4 engineering/report hours; DTW/human-review wall time UNKNOWN.
**Approval gate:** separate owner go on the concrete freeze/eligible split/attempt action; human contact/
sharing still needs explicit scope. No final test is executed as a planning check.

Metric/report contract (PROPOSED definitions fixed before final exposure):

| Metric | Definition, units and caution |
|---|---|
| Body MPJPE / DTW-MJE | Shoulder-width-normalized coordinates; report shoulder-width units, not body millimetres |
| Left/right hand MPJPE / DTW-MJE | Wrist-relative hand-shape distances, MediaPipe-derived millimetre scale; do not call this calibrated motion-capture accuracy |
| Face | Blendshape MAE separately from head-angle error in degrees; not a 3D joint MPJPE |
| Time-normalized MPJPE | Resampling for metric alignment only; explicitly labelled; never used as prediction-time oracle |
| DTW | Pairwise temporal alignment with masks and recorded path/implementation settings; no speed-correctness claim from low DTW alone |
| Duration error | Absolute native predicted/reference duration difference in seconds, with cap-hit counts |
| Velocity / jerk | Mask-aware consecutive-frame derivatives, with physical-time convention and native grid documented; report ratio and valid coverage |
| Hand-energy ratio | Existing wrist-motion energy labelled as wrist energy; optional finger-shape energy separately, not conflated |
| Diversity ratio | Between-sentence trajectory diversity vs reference on matched samples; not stochastic within-sentence diversity |
| WER / BLEU / chrF | Against Names, synthetic input, overall + expanded + same_as_gloss; copy baseline and counts |
| Back-translation | NOT_RUN unless a genuinely independent validated BdSL evaluator and resources are established |
| Human outcomes | Actual subset meaning/intelligibility, source fidelity and hand clarity; no invented full-corpus correctness |

PROPOSED analysis: primary Model A unit is unique gloss representative; report row-weighted metrics
secondarily. Motion uses eligible distinct videos with sentence-balanced secondary analysis. Pairwise
model comparisons resample connected leakage blocks, preserve pairing across models and include
the frozen seeds. ESTIMATE confidence level=95%; bootstrap replicates=2,000. Report mean/SD across
the required three seeds separately and describe limited seed uncertainty. No frame-level
pseudoreplication or cherry-picked non-overlapping intervals.

Subsets: Sentence_Type, duration bins fixed from train/validation, gloss length, hand coverage/
missingness, interpolation and lexical OOV. Include subset denominators, missing/unavailable predictions
and excluded-feature counts. A signer-independent subgroup is UNKNOWN unless identities are documented.

Figures: body/hand metric bars with CIs, per-seed points, learning curves, native duration scatter,
duration/error and hand-coverage/error plots, energy/diversity ratios, both text types and failure cases.
No example plots are supplied with fabricated values; all result tables remain NOT_RUN until evaluated.

Human protocol proposal: pseudonymous reviewer code/declared relevant competence, review date and
actual count; randomized model labels, fixed representative seed for qualitative outputs, recorded
access to source/reference/query. ESTIMATE target final sample=20 queries and pilot rubric check on
validation examples; this is a proposed workload, not a mandatory minimum or completed count.
Record intelligibility/meaning and hand clarity separately, plus free-text errors; sample/rubric/time
must be agreed with the available reviewer. If only one person reviews, report that and do not invent
inter-rater agreement. Report actual reviewed-subset findings only. No reviewer contact occurs here.

## P12 - Exact/semantic real-video reference retrieval

**Purpose:** show a truthful real reference for the demo without contaminating model evaluation.
**Inputs:** approved paired text/index mapping, local raw-video paths, frozen retrieval encoder and pool policy.
**Exact steps:** exact normalized paired-sentence lookup first, retaining Index/aliases; otherwise encode
the query and candidate synthetic sentences with frozen revision-pinned LaBSE and rank normalized
embeddings by cosine. Retain the associated original Names and source Index. No claim that nearest
means equivalent sign meaning. Keep B1's baseline candidate restrictions separate.
**Commands - PROPOSED after explicit model-download approval:**
~~~powershell
uv run --no-sync --offline python -m bdsl.full retrieval-index --data full_v1 --encoder labse --pool train
uv run --no-sync --offline python -m bdsl.full retrieve --data full_v1 --query 'Bangla sentence entered here'
~~~
**Files created:** retrieval/embeddings.*, encoder/revision manifest, candidate index and retrieval_log.json.
**Verification:** known exact lookup; deterministic cosine ranking; query encoder frozen; correct local
video mapping, no held-out search used during tuning. Input length overflow is explicit, not cropped.
**Pass/fail:** exact/nearest status, reference text/Index/score/pool visible. A low-similarity nearest
candidate stays labelled unrelated/weak reference, not ground truth.
**Common errors:** mean-pooled general encoder called a tested sentence retriever; B1 and visual
reference retrieval mixed; full-test retrieval pool exposed while tuning.
**Recovery:** use train-only reference pool before final freeze; publish frozen post-final reference
selection separately. If encoder unavailable/unapproved, exact retrieval works and semantic fallback
is visibly unavailable, not falsely replaced by token Jaccard under a semantic label.
**Time:** ESTIMATE 2-4 engineering hours; download/index wall time UNKNOWN.
**Approval gate:** plan/step approval plus explicit encoder/dependency download permission; no raw-video upload.

## P13 - Common rendering and local real-video composition

**Purpose:** fair labelled videos for the selected models and debug access to their points.
**Inputs:** frozen motions/durations, common VRM asset, retargeting code, local real-video mapping.
**Exact steps:** reuse the VRM viewer/retargeter; add arbitrary model panels and automated export.
Use the same avatar, camera, light, smoothing policy, output size and display clock for every model.
Retain native predicted durations; mark ended panels/hold policy rather than speed-stretch to hide
errors. Export skeleton debug separately. Compose the original or labelled nearest real-reference
panel on the PC; Kaggle stays derived-only. Verify a browser-playable encoder/format.
**Commands - PROPOSED:**
~~~powershell
uv run --no-sync --offline python -m bdsl.full render --data full_v1 --predictions frozen --renderer vrm
uv run --no-sync --offline python -m bdsl.full compose --data full_v1 --references local --models model_b attn_bigru progressive
~~~
**Files created:** render/motion_*.json, skeleton_*.mp4 or verified WebM, model videos, comparison video,
RENDER_CONFIG.json, reference provenance, playback/retargeting check report.
**Verification:** actual browser playback/duration, identical model settings, panel labels, points and
finger/wrist retargeting checks. Rendering artifacts and model errors analysed separately.
**Pass/fail:** playable labelled videos with exact/nearest disclosure and real provenance; no appearance/
linguistic correctness claim from the renderer alone. Current manual WebM viewer is not automatic export.
**Common errors:** mp4v fails browser playback; missing VRM/CDN; headless renderer dependency absent;
different smoothing per model; nearest reference shown as the query's real ground truth.
**Recovery:** use an already available verified WebM path or skeleton diagnostics while recording the
VRM automation gap; request a specific necessary tool installation only when identified. A skeleton
fallback alone does not silently satisfy the accepted VRM deliverable.
**Time:** ESTIMATE 3-6 engineering hours; automation/codec repair UNKNOWN.
**Approval gate:** owner go for rendering step and any necessary browser/encoder/asset action separately.

## P14 - Optional minimal local demo UI

**Purpose:** convenient query/model/video inspection after the core workflow works.
**Inputs:** working inference/retrieval/render interface and actual environment.
**Exact steps:** PROPOSED DEFAULT choose Gradio for a minimal local form: Bangla input, selected models,
generated/predicted gloss, synthetic-training notice, exact/nearest reference label and common comparison
video. Reuse cached outputs, show missing models clearly, no public share link or cloud raw-video upload.
**Commands - PROPOSED, only if selected and installed with permission:**
~~~powershell
uv run --no-sync --offline python -m bdsl.full ui --data full_v1 --host 127.0.0.1
~~~
**Files created:** local UI module/config and demonstration instructions.
**Verification:** actual local submit/playback/error handling, share disabled, no hidden upload/network
API dependency, identical output to command-line inference.
**Pass/fail:** optional UI works under the same data/source identities; failure is reported as optional
UI incomplete without disguising missing core model/VRM results.
**Common errors:** dependency absent; public share auto-enabled; serving source videos publicly;
UI implies general correctness or complete models that are not trained.
**Recovery:** keep the verified command-line/viewer workflow; defer UI rather than using training quota.
**Time:** ESTIMATE 1-3 engineering hours if interfaces already work; otherwise UNKNOWN.
**Approval gate:** consolidated plan may select this optional default; implementation/dependency actions
still require their approved step. No hosted/public deployment is proposed.

## P15 - Build and verify the feature-only Kaggle package

**Purpose:** a concrete, hash-verified upload-ready package, not a folder of untested placeholders.
**Inputs:** real completed features/data contract, verified source snapshot, configs and tested wrappers.
**Exact steps:** allowlist the approved categories, sanitize paths/metadata, verify array schemas and
all payloads, exclude source video/pixels/dense face mesh/credentials/personal reviews. Capture actual
tested environment pins; preserve CUDA torch rather than copying desktop CPU pins blindly. Generate
notebooks with preflight/hash/paths/checkpoint logic, run dependency/contract smoke checks without final
test, calculate UPLOAD_MANIFEST.csv last and verify it. Include licensed render-asset handling explicitly.
**Commands - PROPOSED:**
~~~powershell
uv run --no-sync --offline python -m bdsl.full package --data full_v1 --out 'work/export/full_v1/kaggle_package'
uv run --no-sync --offline python -m bdsl.full verify-package --root 'work/export/full_v1/kaggle_package'
~~~
**Files created:** complete tree below, tested requirements/lock, hashes, notebook smoke report.
**Verification:** schema/content/file allowlist; no private local paths; manifest rehash; imports; no
wrong-version default; training data/split/hash identities and resume lock carry-over.
**Pass/fail:** actual files and checks pass, or explicit incomplete package. README placeholders are not
ready-to-run notebooks. Current Kaggle GPU dependency versions remain UNKNOWN until preflight;
do not invent pins. All install/download operations require explicit permission.
**Common errors:** old raw-video packager used; features forbidden by old extension list; ZIP points
to stale G0 code; STATE hashed before final event; source archive omits uncommitted code.
**Recovery:** rebuild new allowlisted export from frozen source/data; do not modify historical archives,
raw data or locks. Rehash after any mutation. Keep under ignored work/; no public commit of payload.
**Time:** ESTIMATE 3-5 engineering hours; archive/upload size and transfer time UNKNOWN.
**Approval gate:** owner go for package creation; show final manifest, size, privacy checks and source
identity before asking for the separate actual-upload OK.

Proposed package tree:
~~~text
kaggle_package/
  README_KAGGLE.md
  UPLOAD_MANIFEST.csv
  CODE_SNAPSHOT.json
  code/source_snapshot.zip
  requirements/requirements_kaggle.lock
  requirements/ENVIRONMENT.json
  configs/
  data/paired_manifest.csv
  data/aliases.csv
  data/groups.csv
  data/split.csv
  data/DATA_FREEZE.json
  features/by_sha/*.npz
  notebooks/00_preflight.ipynb
  notebooks/01_train_model_a.ipynb
  notebooks/02_train_model_b.ipynb
  notebooks/03_train_attn_bigru.ipynb
  notebooks/04_train_progressive.ipynb
  notebooks/05_validation_report.ipynb
  notebooks/06_freeze.ipynb
  notebooks/07_final_evaluation.ipynb
  notebooks/08_render_export.ipynb
  notebooks/09_return_outputs.ipynb
  tools/verify_package.py
  tools/resume_state.py
  tools/collect_outputs.py
~~~
Names are PROPOSED file identifiers; no such package/notebooks are claimed created in this planning step.
Raw reference videos and reviewer personal details remain on the PC. A needed licensed VRM asset,
dependency wheel or retrieval checkpoint must be separately listed/approved rather than smuggled into
a generic features export. Notebook outputs/checkpoints stay private and outside public Git.

## P16 - Kaggle clicks, bounded sessions, resume and return to PC

**Purpose:** operate the real approved package on free Kaggle without losing state or rerunning test.
**Inputs:** verified package, actual owner account/GPU, tested notebooks and separately approved upload.
**Exact steps - PROPOSED UI workflow; labels from official docs, account UI not operated here:**
1. Sign in to the owner's Kaggle account. Use Datasets -> New Dataset / Create Dataset, upload the
   reviewed package, set visibility Private, verify owner-only access, then create/save the version.
   If labels differ, identify the equivalent control and verify visibility before confirming creation.
2. Open/create a Notebook; use Add Input / Add Data to attach that exact dataset version and load
   00_preflight. Record the actual mounted /kaggle/input path; do not hardcode an assumed slug.
3. In Settings/Session options, choose a currently available GPU under Accelerator. Run preflight:
   actual torch CUDA/device/VRAM, imports, pins, source/data/hash checks and writable output root.
   Do not install packages or download models automatically without the approved action.
4. Use /kaggle/input as read-only; write state/runs to /kaggle/working/full_v1. Run notebook roles in
   order. Model notebooks accept seed/budget/resume config and write per-seed registry/checkpoints.
5. Save Version -> Save & Run All creates a new clean execution. Stop an unnecessary interactive
   GPU session so it does not duplicate active compute. Select the tested/original environment
   where available and record the actual notebook/container identity.
6. Keep each run chunk below the actual session/output limits with a margin, based on measured
   throughput. Finish checkpoints/output collection before the cap; a saved checkpoint on an
   ephemeral session is not automatically durable outside a saved version.
7. For resume, attach the previous saved notebook output/version as input, copy only verified run/
   checkpoint/state files into the writable root, verify all fingerprints, and resume the same run ID/
   seed/cursor. Never start from a clean UNUSED test state or an incompatible data/code checkpoint.
8. Final evaluation notebook runs only after P10/P11 approval and the authoritative PC attempt
   marker is consumed. Never use Run All to casually debug that notebook or retry it after a crash.
9. After a completed version, collect outputs and OUTPUT_MANIFEST.csv, download the approved
   result bundle, extract to a new PC destination and rehash every output. Verify model/seed counts,
   code/data/split/feature/config identities and final-attempt state before importing registry rows.

**Commands - PROPOSED Kaggle preflight/restore:**
~~~bash
python tools/verify_package.py --root /kaggle/input/ACTUAL_DATASET_MOUNT
python -m bdsl.full env-check --data full_v1 --work-dir /kaggle/working/full_v1
python tools/resume_state.py --from /kaggle/input/ACTUAL_PRIOR_OUTPUT --to /kaggle/working/full_v1 --verify
python tools/collect_outputs.py --root /kaggle/working/full_v1
~~~
PROPOSED PC return:
~~~powershell
uv run --no-sync --offline python -m bdsl.full import-results --bundle 'D:/PATH/TO/APPROVED_RESULT_BUNDLE' --data full_v1 --verify
~~~
The ACTUAL_* mounts/download path are replaced from the real environment, not guessed strings.
**Files created:** saved private dataset/notebook versions only after action approval; verified PC
result folder, OUTPUT_MANIFEST.csv, transfer report and merged per-seed registry.
**Verification:** preflight passes without test access; deliberate bounded resume on train/val;
hash match, lock carry-over and exact source/config/data provenance on return.
**Pass/fail:** correct private versions, viable resume and validated outputs. A timeout with lost
unsaved state is a failure to report, not an excuse to rerun the consumed final test.
**Common errors:** notebook reruns in another clean session; input mount is read-only; wrong attached
dataset version; output cap reached; old source imports first; GPU queue/availability changes.
**Recovery:** resume only training from verified last saved outputs, cleanly version changed inputs;
stop duplicate sessions; preserve authoritative PC test history. Session/transfer failures stay logged.
**Time:** ESTIMATE 1-2 operator hours spread across sessions; queue/transfer/runtime UNKNOWN.
**Approval gate:** actual upload, GPU execution and results download must be explicitly authorised in
their concrete steps. Never publish a dataset/notebook or add collaborators under owner-only scope.

Official documentation currently describes a CPU/GPU session limit of 12h and saved output space of
20GB (MEASURED public documentation retrieval, not account/runtime verification). The owner reports
30h GPU quota. Recheck actual limits before execution; do not assume these are one continuous run.
Official UI/runtime versions move; exact clicks must be checked again in the final tested README.

## P17 - Final report, reproducible artifacts and claim boundaries

**Purpose:** a research report that distinguishes measurements from pipeline tests and proposals.
**Inputs:** actual frozen metrics/predictions, logs/hashes, real human reviews and labelled videos.
**Exact steps:** produce comparison/seed/subset/coverage tables and publication graphs; include data
flow, source/split/exposure definitions, synthetic generation provenance, model differences, compute,
failed runs and privacy/sharing scope. Cross-link immutable artifacts/registry. Mark missing scores
NOT_RUN, never zero. Keep old pilot/k400 sections distinct and source their original definitions.
**Commands - PROPOSED:**
~~~powershell
uv run --no-sync --offline python -m bdsl.full report --data full_v1 --frozen
uv run --no-sync --offline python -m bdsl.full audit-delivery --data full_v1
~~~
**Files created:** research/reports/FULL_DATASET_REPORT.md, comparison/metric-definition tables,
figures with source CSVs, dataset/model/limitation notes and local video index.
**Verification:** every reported number traces to an actual artifact/denominator/seed; synthetic
and near-copy text scores separate; real review logged; no model ranked from a different test set.
**Pass/fail:** honest complete or explicitly partial study. No arbitrary-human-Bangla, calibrated 3D,
signer-independent, real-world accessibility or universal linguistic-correctness claim without evidence.
**Common errors:** low coordinate error equated with correct BdSL; averaged mixed units; a pretty
video treated as validation; copy-heavy Model A score presented as natural-language generalisation.
**Recovery:** correct the report from immutable outputs; label analysis deviations; do not retrain or
select using final test. Any publication/commit is a separately approved action.
**Time:** ESTIMATE 2-4 engineering/write-up hours; supervisor/reviewer feedback UNKNOWN.
**Approval gate:** owner go for final report assembly and separate publication/Git action if requested.

## P18 - Timeline, quota, risks and one-step execution handoffs

**Purpose:** a reviewable critical path for the confirmed window, with honest uncertainty.
**Inputs:** this plan, owner approvals, measured benchmark/extraction throughput and reviewer availability.
**Exact steps:** perform dependent foundation/data steps first; overlap CPU extraction with model code
only after their approved step scopes; update progress/commands after every step. Reforecast after
the first measured extraction/GPU benchmark. Keep the full eligible-data/required-seed commitments
unless the owner explicitly changes them. Finish one authorised step, report tests/results and stop.
**Commands:**
EXECUTABLE NOW:
~~~powershell
Get-Content -LiteralPath 'PROGRESS.md'
Get-Content -LiteralPath 'research/design_proposals/06_full_dataset_kaggle_execution_plan.md'
~~~
**Files created:** updated PROGRESS/current_task/test_log/decisions/questions and per-run registry; no
fake schedule-completion events.
**Verification:** critical-path and quota ledger updated with actual elapsed/remaining resources;
no unapproved dependency/cloud/Git action hidden inside a step.
**Pass/fail:** a technically valid measured schedule or an honest feasibility revision. Missing reviews/
dirty state are not administrative blockers, but actual technical failures cannot be called passed.
**Common errors:** adding every optional model/UI; ignoring CPU extraction/upload time; promising
all Phase 1 effort fits automatically; rushing an incomplete final evaluation.
**Recovery:** defer proposed optional work first, explain incomplete core work promptly, request a
specific scope/deadline revision if benchmarks show it is needed; do not silently reduce data/seeds.
**Time:** owner window one week; ESTIMATE endpoint around 2026-12-05; exact cutoff UNKNOWN.
**Approval gate:** one consolidated plan review now, then owner go per concrete implementation step.
A plan approval is not blanket install/download/upload/commit/push permission.

ESTIMATE critical-path calendar, not a completion promise:

| Planning day | Target |
|---|---|
| Day 1 | P01/P02 and initial manifest/exposure; benchmark extraction; new adapters/contracts |
| Day 2 | CPU extraction/QC/segment work continues; finalize split/preprocess; model implementation |
| Day 3 | New model tests/overfit/resume on train/val; actual GPU forecast; verified package/preflight |
| Day 4 | Model A/core motion runs and validation, respecting measured resource forecasts |
| Day 5 | Complete required seeds; diagnostics; freeze only when actual study is ready |
| Day 6 | Single approved final workflow, actual human-review sample and common output videos |
| Day 7 | Verified return/report/delivery; optional UI only if core results/rendering are complete |

ESTIMATE quota allocations (caps, not predicted training times):

| Activity | Allocation |
|---|---:|
| Environment/smoke/timing | 2h |
| Core motion runs combined | 18h |
| Model A work | 2h |
| GPU evaluation | 2h |
| Recovery/remaining experiments | 6h |
| Total planned against current account snapshot | 30h |

CPU extraction, engineering, review and transfers are additional wall time, not covered by this GPU
table. Summed active engineering estimates across parts may exceed the window for a single engineer;
parts share work and may overlap, but this does not establish feasibility. Full-data throughput,
shared-segment effort, new-model correctness and renderer automation are the main unknowns.
If measured readiness is late, deliver an honestly labelled partial study/extension request rather
than fabricate a complete comparison or consume final test while the study is still changing.

| Material risk | Evidence and planned response |
|---|---|
| Full extraction/QC exceeds window | UNKNOWN throughput; benchmark then forecast unique-video work, resume safely |
| Shared-segment leakage remains | Known-block draft verified, unknown overlaps unresolved; audit/version before freeze, state residual limits |
| Missing/mirrored hands | HISTORICAL MEASURED weak hand coverage; mask/QC/side-convention checks and subset reporting |
| Damped motion despite low error | HISTORICAL MEASURED k400 result; free-running multi-metric validation, no accuracy promise |
| New AR/counter models fail or run slowly | UNKNOWN; tiny train-only checks, measured lengths/throughput, logged failures |
| Mixed coordinate units/derivative masks | MEASURED source; separate units and mask-aware metrics, no aggregate millimetre claim |
| Kaggle state/limit/version loss | Resume/state/output verification and persistent PC final-attempt record |
| Synthetic copy-heavy text scores | MEASURED paired types; copy baseline, unique units, separate types and limited claims |
| Reviewer time/competence evidence insufficient | OWNER-REPORTED availability only; actual protocol/log/count, exploratory claims only |
| VRM export/codec not ready | Existing manual viewer; explicit automation/playback acceptance, no fake completed video |
| New dependency/model download needed | Explicit permission on concrete action, no hidden install; mark unavailable features honestly |

## Consolidated approval record to fill after owner response

2026-11-28: ACCEPTED via the owner's subsequent go (ADR-0045), following the Kaggle walkthrough.
P01 authorised only; its verification outcome is separately recorded. The earlier review ZIP is an
unchanged historical review bundle, not this updated approval status or a ready Kaggle package.

Confirmed decisions are listed at the beginning; do not ask them again.
Remaining defaults presented together for approval:
- omit extra direct-input training from this delivery;
- local Gradio UI optional after core deliverables, no public sharing;
- frozen LaBSE semantic reference retrieval, subject to explicit download permission;
- independent back-translation only if genuinely feasible, otherwise NOT_RUN;
- proposed technical settings, metrics/CI/review protocol, command interfaces and schedule above.

Owner may approve this plan as written or give changes in one message. Approval adopts a plan;
it does not assert that results exist, approve every external action, or allow skipping per-step go.
After approval, the first concrete implementation handoff is P01, with its inputs/outputs/acceptance
tests stated before running. No implementation was run while drafting this document.

## Primary references and local evidence

Local source of truth: accepted ADRs; Phase 1 fix-first record; paired generation/verification metadata;
shared manifest/split; current Model A/B, feature, metric and viewer/export source; saved k400 outputs.
No PDFs inside research/papers/ were read.

Primary references checked on 2026-11-28:
- https://arxiv.org/abs/2004.14874 and https://github.com/BenSaunders27/ProgressiveTransformersSLP :
  continuous sign-pose generation/counter and direct/stacked variants; project adaptation required.
- https://docs.pytorch.org/tutorials/intermediate/seq2seq_translation_tutorial.html :
  attention/GRU mechanics, not an existing continuous-pose decoder.
- https://docs.pytorch.org/docs/stable/data.html and
  https://docs.pytorch.org/docs/stable/generated/torch.nn.utils.rnn.pad_sequence.html :
  length-aware sampling/padding references, not full-data throughput proof.
- https://docs.pytorch.org/docs/stable/notes/randomness.html :
  seed/environment reproducibility limits; do not guarantee equality across releases/hardware.
- https://huggingface.co/sentence-transformers/LaBSE :
  multilingual sentence-embedding model; retrieval performance on this corpus UNKNOWN.
- https://www.kaggle.com/docs/notebooks and https://www.kaggle.com/docs/datasets :
  official versioned notebook/private-data operation and limits; account UI not operated here.
- https://www.gradio.app/guides/quickstart and https://github.com/gradio-app/gradio :
  local UI option; public sharing is a distinct action, not proposed here.
- https://vrm.dev/en/vrm/gltf/format/ : VRM format reference; current project viewer provides the
  concrete implementation evidence, not an assertion of correct sign retargeting.
