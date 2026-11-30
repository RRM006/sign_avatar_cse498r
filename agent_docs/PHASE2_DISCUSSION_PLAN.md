# Phase 2 Discussion and Synthetic Pairing Update

Date: 2026-11-28. Status: PHASE 2 CLOSED; proposal 06 accepted and P01 go supplied (ADR-0045).
Authority: ADR-0032 to ADR-0045 and the owner's latest chat instructions.
The older review-stage wording below is historical. P01 cumulative checks PASS; next is P02 go;
see P01_IMPLEMENTATION_REPORT.md. Do not restart serial questions or ask for plan approval again.
Numeric evidence below is MEASURED unless explicitly marked OWNER REQUIREMENT or UNKNOWN.

Latest owner request: supply everything together now (ADR-0044); do not continue serial questions.
Full review draft: research/design_proposals/06_full_dataset_kaggle_execution_plan.md. It contains
all part contracts/commands/tests/recovery/estimates/gates and proposed remaining defaults: defer
direct-input training, optional local Gradio after core work, LaBSE retrieval after download approval,
and back-translation only with an independent validated evaluator. Not yet owner-approved.

## Confirmed input and target

The owner answered option B: no separate normal-Bangla sentence source exists. FinalSheet2.xlsx
Names joined by Index remains the real dataset gloss source. The owner explicitly requested creation
of a separate synthetic paired workbook during Phase 2; that scoped data step is completed.

Model A's intended direction is synthetic Bangla_Sentence -> original Names gloss. No new subject,
event, object, facts or context may be invented. Correct grammar only where the expressed structure
supports it. Short, incomplete or uncertain phrases remain close to the gloss, with conservative
normalization and Sentence_Type=same_as_gloss. Do not force complete sentences or leave blanks.
Use Sentence_Type=expanded for structural/case/agreement correction. Already-grammatical near-copies
are also same_as_gloss, so the copy-sensitive group includes more than short phrases.

This latest owner rule supersedes the earlier absolute nonidentical-input rule and the interim
preference for blank uncertain rows. It does not change the original workbook or historical G0 runs.

## Completed data artifact and verification

Artifact: work/paired_dataset/FinalSheet2_paired.xlsx, outside public Git content.
Main columns: Index, Gloss (Names), Bangla_Sentence, Sentence_Type. Original row order and gloss
strings are preserved. Auxiliary sheets contain Review_Sample, Same_As_Gloss, Split_Summary and
Provenance. The same directory contains CSVs, the draft split, metadata and independent verification.
same_as_gloss_rows.csv supplies every retained original row; same_as_gloss_review.csv is the unique
phrase review list with Related_Indices, so repeated videos do not require duplicate text reviews.

| MEASURED quantity | Value |
|---|---:|
| Source/paired rows and unique Index values | 5,010 |
| Exact source gloss strings, including spacing/spelling variants | 3,414 |
| Normalized unique source glosses | 3,378 |
| expanded rows / unique normalized glosses | 1,548 / 1,261 |
| same_as_gloss rows / unique normalized glosses | 3,462 / 2,117 |
| Blank Bangla_Sentence values | 0 |
| Leakage-component blocks | 3,339 |
| Deterministic random unique-gloss review samples | 100, with 50 of each type |

Generation was performed locally by assistant-authored grammar templates and 348 individual
rewrite entries, with minimal normalization for remaining phrases. It was not thousands of
independent external LLM API calls. Exact serving-model revision is UNKNOWN. All generated inputs
are synthetic. Video semantic verification and independent human/BdSL review are NOT_PERFORMED.
The supplied review forms are empty; assistant inspection is not human review.

The source workbook SHA-256 remains
15348b36e11ea8f0c6f03098268a4c8b94f57d53503bee0b314afb6d6f8ad64c.
Independent saved-XLSX/CSV/ID/type checks are recorded in work/paired_dataset/verification_report.json.
No training, model inference, final evaluation, installation, download, upload, commit or push ran.

## Draft duplicate-aware assignment

Version: paired_synthetic_v1, saved separately as work/paired_dataset/paired_split.csv.

| Split | expanded rows | same_as_gloss rows | Total rows | Unique gloss representatives |
|---|---:|---:|---:|---:|
| train | 1,239 | 2,812 | 4,051 | 2,717 |
| val | 190 | 393 | 583 | 398 |
| test | 119 | 257 | 376 | 263 |

Each block is a connected component of normalized gloss, stored exact-video SHA-256, original
known group/shared-segment links, and identical normalized synthetic inputs. Every block stays in
one split. This is not a claimed signer/session-disjoint or index-range-block split.
Preserve original S1 assignment when compatible; train takes precedence in joined collision blocks,
then validation. Previously exposed k400, pilot or committed-sample blocks are excluded from the
new proposed final test. All-original-test unexposed blocks remain test. Existing S1 and final-test
locks are unchanged. No test model score was calculated.

This assignment is a reproducible draft for the later approved training pipeline, not a claim that
all possible shared segments have been discovered. Stored video hashes were used without rehashing
or decoding all videos. Unknown near-duplicates, signer identities and recording sessions remain
limitations. The full QC/shared-segment work and study freeze still belong in proposal 06.

## Evaluation update

OWNER REQUIREMENT: report synthetic-input WER/BLEU/chrF overall and separately for expanded and
same_as_gloss, including both row counts and unique-gloss denominators. Overall scores alone can
be inflated by the near-copy subset. All metric values are currently NOT_RUN.

Proposed details for the later approved plan: primary Model A evaluation on one representative per
normalized gloss; retain row-weighted results as secondary; include an input-copy baseline; use the
owner-required three seeds and block-level confidence intervals. Define tokenization, normalization,
bootstrap settings and checkpoint selection before final evaluation. Tune only on validation.
Use the fresh final test once, after freeze. Model loaders/evaluators have not been connected to this
new workbook or split yet. Do not relabel old G0REF scores as scores against Names.

These results can describe reconstruction of dataset glosses from synthetic inputs under the saved
split. They cannot establish generalization to arbitrary human-written Bangla, signer-independent
BdSL, linguistic correctness or sign intelligibility. Low coordinate error does not establish BdSL
correctness. Video/human review can assess label meaning later; its availability is not a blocker
to other authorised work.

## Remaining discussion, one topic at a time

| Topic | Current status | Decision needed |
|---|---|---|
| Model A source/target | Answered; derived workbook created | No repeated source-designation question |
| Motion-model comparison | Answered, ADR-0039 | Three core learned families selected; implementation specifics pending |
| Deadline | One-week window confirmed, ADR-0037 | ESTIMATE endpoint around 2026-12-05; exact institutional cutoff UNKNOWN |
| Compute fit | Quota answered, ADR-0038; actual GPU/throughput UNKNOWN | Owner reports 30h available of 30h; benchmark before promising hours |
| Rendering | Answered, ADR-0040 | Same VRM/avatar settings, model labels, real reference and skeleton debug; automation pending |
| Direct text-to-motion | Batched into proposal 06, not selected | Proposed default: defer extra direct-input training |
| Long sequences | Answered, ADR-0041 | Complete pairs, length-aware batching and smaller long-clip batches; exact settings pending |
| Review | Availability answered, ADR-0042; review NOT_PERFORMED | Owner reports BdSL reviewer available; role/count/protocol/text capability pending |
| Upload contents/audience | Answered, ADR-0043 | Derived motion + text/metadata + pinned code/notebooks; private owner-only; export/upload still later |
| Demo UI | Batched into proposal 06, not selected | Proposed optional local Gradio after core results |

Use actual project evidence and primary model documentation when assessing feasibility; no new model
download is authorised. Do not select models from the synthetic-pairing request alone.
Answered scope question: the owner accepted the recommendation to include existing Model B within
the requested three/four learned motion models (ADR-0036). B0 mean motion and B1 retrieval remain
additional baselines. This is an OWNER REQUIREMENT, not a MEASURED trained-model count. The final
choice is now the three core families in ADR-0039; exact sizes/settings remain later work.
Deadline question answered: the owner has one week (ADR-0037). ESTIMATE planning endpoint around
2026-12-05 from the current discussion date; exact institutional cutoff UNKNOWN. Do not ask the
available-time question again. The window alone does not prove that the complete comparison fits.
Compute update: MEASURED owner-reported account snapshot is 30h available of 30h (ADR-0038).
Exact GPU model/VRAM/throughput remains UNKNOWN. Do not repeat the answered remaining-quota question
or assume the older T4 options apply now. Continue the model discussion without making accelerator
identity an administrative blocker. No full-data training benchmark or new model result is claimed.
After discussion, write proposal 06 with the requested detailed steps, checks, estimates and approval
gates. Do not create proposal 06 or start model implementation in this data step.

## Resource-informed model set - families selected; implementation/budget still proposed

Owner accepted option A (ADR-0039): the core study has three learned motion models including
existing Model B, plus B0/B1. This is not a measured feasibility guarantee. Retain the required three
seeds for each learned model. ESTIMATE planned count: nine motion-training runs, with Model A work
additional. Model A is not counted as one of the motion families. This is a smaller implementation
scope than requiring a fourth new encoder integration during the one-week window.

| Selected family or future option | Purpose and source support | Current local status / work needed |
|---|---|---|
| Existing Model B, NAR Transformer | Parallel frame prediction with duration head; current architecture reference | MEASURED source exists in src/bdsl/models/gloss2motion.py. Retrain on new Names source and split; old G0 weights/scores are historical. Shared ingestion/length/evaluation fixes still needed. |
| M1, attention BiGRU encoder + continuous-pose GRU decoder | Recurrent sequence baseline; attention/GRU mechanics supported by the official PyTorch seq2seq tutorial | New motion implementation required. The tutorial produces text tokens; a continuous pose output, duration/stopping and masked losses are a project adaptation, not an existing working tutorial model. |
| M2, compact Progressive Transformer-style model | Compare counter-based continuous pose generation with Model B's parallel decoding; motivated by Saunders et al. | New implementation/adaptation required for the project's points/masks/data. Name it an adaptation, not a faithful published-result reproduction; preserve/report its counter and inference behavior. |
| Future option, not required: frozen BanglaBERT-small + Transformer motion decoder | Test pretrained Bangla representations; the official release provides a small ELECTRA discriminator encoder | Additional model download/normalizer/tokenizer and integration approval/work; not selected for this core study. |

B0 mean motion and B1 retrieval remain additional baselines for either option. Diffusion/VQ-VAE and
BanglaT5 fine-tuning are recommended future work for this delivery, not rejected scientifically or
claimed impossible on this corpus. The recommendation is based on extra implementation/validation
scope, not an observed runtime or accuracy comparison. No improvement ranking is predicted.

Proposed controlled comparison: train all motion families from the same original Names glosses,
eligible clips, representation/masks and split. Evaluate gold-gloss motion separately from the
end-to-end route using the same Model A front end for every motion model. Keep normalizers fit on
training only, identical rendering and comparable model-selection/tuning opportunity. A pretrained
encoder adds external pretraining; disclose that difference and do not claim a pure decoder-only
ablation or a demonstrated benefit on BdSL gloss word order.

### Timing evidence and budget interpretation

HISTORICAL MEASURED: saved k400 gloss Model B metrics record training seconds of 98.7, 87.3 and
77.9 for seeds 42, 43 and 44, respectively, with cuda:0 in run.json. These were a small G0-conditioned
run, not the new full-corpus task. Training counters are not total notebook/extraction/evaluation
time, and are not a valid full-data/new-architecture forecast. No new timing run was executed.

UNKNOWN: full-data feature readiness/extraction wall time, long-sequence batch memory, epoch time,
epochs to useful validation behavior and total quota consumption for the new families. The quota
does not supply CPU extraction, engineering/review/upload time or verified motion quality. Dataset
adapter, shared-segment/QC work and trainer/evaluator integration are still required. Successful
completion of the full requested comparison within the window cannot yet be guaranteed.

Proposed ESTIMATE quota-allocation caps, for discussion only (not runtime predictions):

| Activity | ESTIMATE allocation cap |
|---|---:|
| Environment/smoke checks and representative timing | 2h |
| Core motion-training runs, combined | 18h |
| Model A training/validation work | 2h |
| GPU evaluation work | 2h |
| Recovery/resume and remaining experiments | 6h |
| Total account quota planned against current snapshot | 30h |

Use local CPU for extraction/rendering where appropriate; do not leave a GPU session allocated
for CPU-only work unnecessarily. Do not interpret these caps as a fixed two-hour convergence
promise per motion run. Later approved runs must measure throughput and forecast remaining cost;
if the scope does not fit, report it and discuss an adjustment rather than silently removing seeds,
clips or evaluation. No extra quota/reset is assumed. The official Kaggle notebook documentation
currently reports a session execution cap of twelve hours for CPU/GPU sessions; resumable runs
must respect the actual environment/account limit, not treat the whole quota as one session.

### Owner model choice answered

The owner chose Recommended/A: Model B + attention BiGRU + compact Progressive Transformer
adaptation, with B0/B1 additional (ADR-0039). Frozen BanglaBERT-small is not a required fourth
model. Do not repeat the answered family/count question. This family choice does not start training,
authorise a model download or approve proposal 06. Exact sizes/length policy/schedule and budget
caps remain later proposals. No existing result is re-labelled as a new full-data result.

### Primary sources checked on 2026-11-28

- [Official PyTorch seq2seq/attention tutorial](https://docs.pytorch.org/tutorials/intermediate/seq2seq_translation_tutorial.html): GRU and attention reference, not an existing motion implementation.
- [Saunders et al., Progressive Transformers](https://arxiv.org/abs/2004.14874): text/gloss to continuous sign poses and counter-based generation.
- [Author's official code](https://github.com/BenSaunders27/ProgressiveTransformersSLP) and [requirements](https://github.com/BenSaunders27/ProgressiveTransformersSLP/blob/master/requirements.txt): historical dependency stack; do not assume compatibility with current project pins. No installation was attempted.
- [Official BanglaBERT release](https://github.com/csebuetnlp/banglabert) and [small model card](https://huggingface.co/csebuetnlp/banglabert_small): pretrained discriminator encoder and model-specific normalization, not a pose decoder. Only documentation read; no model files downloaded.
- [Official Kaggle notebook documentation](https://www.kaggle.com/docs/notebooks): direct page returned no readable lines, but official-domain search retrieval exposed the session cap. The account quota itself comes from the owner, not this public page. Current accelerator allocation was not checked.

## Rendered-video choice - accepted avatar route

Owner chose Recommended/A (ADR-0040): VRM-avatar comparison, consistent with ADR-0007/0019.
The intended visual deliverable is now confirmed; no generated-human scope is selected.

MEASURED source inspection: web/avatar_viewer/index.html and viewer.js load the VRM via three-vrm,
retarget stored motion and show Model B/B1 panels. MediaRecorder records the canvas as WebM.
src/bdsl/avatar/export.py provides skeleton rendering using mp4v. No viewer/render runtime ran
in this step. The requested multi-model plus real-reference composite/automatic export is still work.

Accepted A (ADR-0040): retain the VRM route, use the same avatar/retargeting/camera/lighting/
render settings for all selected learned models, preserve predicted durations, label model panels,
and retain a skeleton debug view. Show an exact real-video reference when available, otherwise a
clearly labelled nearest-sentence reference. A retrieved sentence is not paired ground truth.
Video appearance does not establish correct BdSL; independent review remains unperformed.

Under the derived-only Kaggle scope, raw real-video references remain on the PC. Proposed workflow
is cloud motion generation with local real-reference assembly after returning results; the detailed
export/assembly commands belong in proposal 06. No new video copy/upload or encoding dependency
is authorised here. Format/codec/recording automation must be verified during approved implementation.

Unselected option B: a photorealistic generated-human video stage. That would be a scope change
requiring an explicit owner decision and a separate generative-model pipeline. The official
[AnimateDiff repository](https://github.com/guoyww/AnimateDiff) documents a text-to-image-animation
module, environment/checkpoint setup and visual limitations; it does not establish BdSL hand/meaning
fidelity for this project. Extra integration/validation and GPU cost are engineering inferences;
actual cost and fidelity UNKNOWN. Recommend future work under the current window, not a claim
that generative video is impossible. No generative model was installed/downloaded or tested.

If any real person's likeness/source footage would condition or be shared through a new generated
video use, clarify consent/rights/sharing scope rather than assuming dataset permission covers it.
These are the owner's data/use/public-repo constraints, not an invented legal ruling or a blocker
to other approved engineering work. Public artifact exclusions remain unchanged.

The avatar-versus-generated-human question is answered; do not repeat it. Complete-sequence
handling is now accepted below (ADR-0041). Reference assembly/codec automation remain proposals.
Primary references checked: [official VRM format](https://vrm.dev/en/vrm/gltf/format/) and the official
AnimateDiff repository. No performance/quality comparison was measured.

## Complete sentence handling - accepted strategy, implementation pending

MEASURED from saved manifest metadata, not a new video probe or extracted-feature measurement:

| Pool | Count | Minimum duration | Median duration | Maximum duration | Over 20s | Over 24s | Over 30s |
|---|---:|---:|---:|---:|---:|---:|---:|
| All original rows | 5,010 | 1.300s | 6.3515s | 47.731s | 24 | 10 | 2 |
| Distinct stored video hashes | 3,456 | 1.300s | 6.654s | 47.731s | 16 | 7 | 1 |

These counts describe video rows/hashes, not unique sentence meanings. Full-corpus feature frame
counts/readiness and GPU memory/throughput remain UNKNOWN. Corpus-wide duration summaries are
data-audit evidence, not a basis for using final-test targets to tune generation limits/checkpoints.

MEASURED source/config: features use a 15fps sampling grid. Base predicted-length cap is 300
frames (20s); historical k400 override is 360 frames (24s). Model B generate() clamps predicted
lengths, while training _batch() pads to actual batch length. These are existing-code facts, not
evidence that historical test predictions actually hit a cap. New full-data routing is still missing.
The longest manifest duration would be about 716 sampled frames (ESTIMATE); actual timestamp-grid
frame counts must be measured after extraction rather than inferred from duration alone.

Accepted A (ADR-0041): retain each complete sentence/gloss/video pairing and original timing.
Use variable-length features and masked padding, group similar-length training items into batches,
and use smaller batches for long sequences. This preserves the source pairing without needing
invented chunk labels. Full sequence means no silent text/motion truncation and no discarding long
clips merely to fit old pilot caps; it does not assert perfect data/sign boundaries or zero OOM risk.

Proposed implementation implications for proposal 06: make token/time positions and batching
compatible with intended lengths; replace inherited short generation limits with a documented
validation/resource-based duration/stopping policy for every family. Tune on train/validation only,
use predicted durations at inference, never pass held-out target lengths as prediction-time input.
Record any generation safety-limit hits instead of hiding truncation or changing ground truth.
Measure memory/time across length buckets. The owner accepted smaller batches for long clips;
exact batch sizes/accumulation settings and measured performance remain pending. No benchmark ran.

Unselected alternative B: segment long clips only if trustworthy time-aligned gloss/subsentence labels are available
or can actually be created/reviewed. Alignment availability, reviewer effort and timing UNKNOWN.
An arbitrary video cut must not inherit the entire sentence label. Derived children, if later made,
must retain parent Index/times and the same leakage block/split; source videos stay unchanged.
This is a semantic data requirement, not a restored minimum-review administrative gate.

Owner chose Recommended/A: full sentences with length-aware batching (ADR-0041), without the
separate segmentation task. Do not repeat this question. Exact implementation remains later work;
official PyTorch
[data batching](https://docs.pytorch.org/docs/stable/data.html) and
[variable-length padding](https://docs.pytorch.org/docs/stable/generated/torch.nn.utils.rnn.pad_sequence.html)
are implementation references, not proof of full-data fit within the quota.

## Reviewer availability - owner-reported available; actual review pending

Owner answered A (ADR-0042): a BdSL-competent reviewer is available during this delivery window.
Do not repeat the availability question. This is an owner report, not verified competence or a review.
No names/personal contact details are needed in public tracking. Preserve these capability distinctions:

- A (recommended when actually available): a BdSL-competent person can inspect sign meaning and
  intelligibility, for example a signer/interpreter with relevant competence. Bangla text review
  capability can be recorded separately; do not assume it from a role/title alone.
- B: someone can check Bangla grammar/meaning of synthetic sentences versus Names, but no
  BdSL-competent sign-video reviewer is available. This is text review, not BdSL validation.
- C: no reviewer arranged yet, or availability unknown. Keep human/video review NOT_PERFORMED
  and include that limitation; continue other authorised engineering without an inherited review gate.

Existing review sample/list files are preparation for review, not evidence that review happened.
Review count, evaluator qualifications, sample size, rubric, split timing and agreement protocol remain
UNKNOWN/TBD until evidence/owner choices exist. Do not invent approval, identity or a rating. Any
later test-output human evaluation must be frozen/blinded appropriately and not become test tuning.
No reviewers are contacted or given project data by the assistant in this step. The full human-
evaluation protocol belongs in proposal 06. Existing workbook/review fields remain unchanged.

## Private Kaggle contents and audience - accepted scope, export/upload pending

Already accepted: use derived data in a PRIVATE Kaggle dataset, without raw source videos or raw
face mesh. Do not reopen that baseline policy or apply the old k400 raw-video exception here.
Owner chose A (ADR-0043): the following categories may accompany the features, with private
access limited to the owner's account. No current upload or account-permission action is authorised.

Accepted planned content categories (ADR-0043):

- Derived motion features: body/hand points, visibility/presence masks, timestamps, and approved
  derived expression/head-motion features. No image frames or dense raw face mesh.
- Training labels: original Names gloss, synthetic Bangla_Sentence, Sentence_Type, Index and the
  split/block mapping; retain synthetic provenance. These texts are needed for the planned Model A
  and gloss-conditioned motion task, so restrictions on them affect where training can run.
- Minimal QC/provenance/hashes, sanitized relative file IDs and UPLOAD_MANIFEST.csv; avoid absolute
  local paths, credentials and personal reviewer information.
- Pinned source archive/commit reference, configs, requirements, notebooks and operation guide.
  Actual contents/manifests are created and checked in the later approved packaging step.

MEASURED code inspection: src/bdsl/features/layout.py defines a feature-key allowlist and a privacy
check; extract.py reduces facial data to blendshapes/head rotation rather than exporting the dense
mesh. This is not verification of every future payload, proof of anonymity, or a completed package.
The actual export must verify its schema, contents, metadata and hashes before final upload approval.

Accepted audience: private owner-only. Team access and additional field restrictions were not
selected; do not invite anyone, change the historical k400 audience or repeat this scope question.
The scope informs proposal 06/package design; actual upload still
requires the later explicit OK after the concrete package, file list and hashes are reviewable.
No dataset, permission/invitation, external sharing or upload is created by this discussion step.
Raw-video reference composition remains local under the accepted derived-only cloud scope.

## Next topic: optional direct-text-to-motion ablation - PROPOSED, not selected

The main route is already confirmed: synthetic Bangla_Sentence -> Model A -> Names gloss ->
selected motion family -> common VRM render. Do not ask the owner to choose this main route again.
The remaining question is whether an additional direct-input experiment is required this delivery.

Proposed A (recommended engineering scope): complete the selected main route and the three-family
motion comparison; keep the direct-text-to-motion ablation as later work. The one-week window and
current quota motivate limiting extra experiments, not a claim that direct input is inferior or
cannot fit. Without a matched direct baseline, do not claim that gloss intermediates outperform
direct text, or that an observed difference is caused by the gloss stage.

Alternative B: additionally train only Model B's architecture on synthetic Bangla_Sentence -> motion,
with the same data/split/representation and the required three seeds. ESTIMATE planned additional
motion runs: three; total motion runs become twelve instead of the core nine. This is an input
ablation, not a fourth new model family. Extra compute/engineering time and available-quota fit
remain UNKNOWN. Matched tuning and comparison details must be specified in proposal 06.

MEASURED source inspection: existing input_tokens(mode='text') uses sentence_norm, while its gloss
mode uses historical G0 fields; CLI exposes --input text. The source currently does not wire this
new paired Bangla_Sentence/Names mapping. Existing text mode is not a ready full-data synthetic-
Bangla ablation or proof that real gloss has been used. Old results retain their original reference.

If B is chosen, compare the actual end-to-end Model A + Model B route with a separately trained
direct-input Model B; report gold-gloss-conditioned motion separately. Merely feeding Bangla text
to a gloss-trained checkpoint is not that comparison. Keep synthetic-input provenance and expanded/
same_as_gloss subset analysis. No inference/training or new comparison result exists in this step.

The [Progressive Transformers primary paper](https://arxiv.org/abs/2004.14874) describes direct and
gloss-intermediate configurations. It motivates the question; it does not establish a benefit or
runtime for this BdSL corpus. Current recommendation is a project-specific scope judgment.

ADR-0044 replaces another serial A/B question. The recommendation and optional UI are included
together in proposal 06 for one review; not yet owner-selected. Implementation waits for plan/
per-step approval. Do not resume serial discussion unless the owner requests it.
