# Kaggle Owner Walkthrough - Full Dataset

Date: 2026-11-28.
Status: EXPLANATION / PROPOSED DELIVERY CONTRACT; not implementation or plan approval.
Subsequent update: owner approved proposal 06/P01 via ADR-0045. This walkthrough's original approval
context below is historical; full_v1 training notebooks remain unimplemented. Current P01 runtime
acceptance is recorded in P01_IMPLEMENTATION_REPORT.md. Do not request plan approval again.
Read alongside research/design_proposals/06_full_dataset_kaggle_execution_plan.md.
File prefixes, directory names and step identifiers are identifiers, not measurements.

## Current status

MEASURED filesystem inspection: versions/k400/notebooks/ contains ten historical notebooks.
They belong to the older kaggle400 experiment and are not the new full-dataset package.
MEASURED: versions/full_v1/notebooks/ and work/export/full_v1/kaggle_package/ do not exist.
The existing planning review ZIP contains the proposal and paired-data review artifacts.
It is not the package to upload for full-dataset training.

The owner has requested this explanation before deciding whether to approve the plan and P01.
No implementation, training, upload, model download or installation is authorised by this question.

## Who does what

| Stage | Assistant's implementation responsibility after the relevant approval | Owner's operating responsibility |
|---|---|---|
| Local preparation | Fix adapters, verify Index/Names pairs, deduplicate, preserve split groups, implement feature extraction/QC/resume and exact commands | Run approved CPU extraction on the PC, keep source videos unchanged, share actual logs if assistance is needed |
| Package | Supply actual tested notebooks, code/config snapshot, requirements, derived features/text metadata, manifests and click-by-click README | Review the concrete upload list, then explicitly authorise or perform the private upload |
| Kaggle training | Supply preflight, training, checkpoint/resume and validation workflows | Attach correct input versions, select available GPU, run the indicated notebook and monitor logs |
| Return and demonstration | Supply verification/import helpers and model inference/render commands; optional local UI | Download saved outputs, verify/import them, launch the tested local demo |

The intended operating experience is choosing a prepared notebook and its input/seed/resume settings,
then running it. The owner should not need to write training code. Any environment install or model
download will be listed explicitly for its separate permission, not hidden in notebook startup.

## Data flow before Kaggle

Source videos stay on the PC. CPU extraction converts each usable unique video into derived motion
arrays, timestamps and validity masks. Aliases preserve all source Index mappings without multiplying
the training weight of identical video payloads. Failed clips and QC exclusions are logged.
The source workbook is read-only. Names is the gloss target; synthetic Bangla_Sentence is Model A's
input, with expanded and same_as_gloss metadata preserved.

The upload package will contain the permitted derived features, text/split metadata and pinned code.
It will exclude raw videos, images, raw dense face mesh, credentials and personal reviewer details.
A paired workbook by itself is insufficient for training motion models.
MEASURED from the previously saved manifest: 3,456 distinct stored video hashes among 5,010 rows.
A current complete feature set, package size and extraction duration are UNKNOWN until produced.

## Proposed notebook delivery and run order

These filenames are PROPOSED and are not existing full-dataset notebooks.

| Notebook | Purpose | Result |
|---|---|---|
| 00_preflight.ipynb | Check mounted inputs, manifests, runtime, CUDA and writable output location | Environment/hash report; clear PASS or actual error |
| 01_train_model_a.ipynb | Train synthetic Bangla to original Names gloss | Checkpoints, vocabulary/tokenizer, logs and validation text metrics by type |
| 02_train_model_b.ipynb | Train the existing non-autoregressive motion family on the new data contract | Model B checkpoints, preprocessing/config and logs |
| 03_train_attn_bigru.ipynb | Train attention BiGRU continuous-pose model | BiGRU checkpoints/config/logs |
| 04_train_progressive.ipynb | Train compact Progressive Transformer adaptation | Progressive checkpoints/config/logs |
| 05_validation_report.ipynb | Compare models plus B0/B1 using validation only | Validation tables, curves, subset/coverage reports |
| 06_freeze.ipynb | Freeze model/config selection and provenance | Freeze record and selected run inventory; no test tuning |
| 07_final_evaluation.ipynb | One authorised final test batch across the frozen required runs | Final per-item/per-seed metrics and comparison tables |
| 08_render_export.ipynb | Export motion predictions and the supported rendering inputs/debug outputs | Motion JSON, rendering inputs and available verified debug previews |
| 09_return_outputs.ipynb | Collect/hash the selected files for download | Result bundle and OUTPUT_MANIFEST.csv |

OWNER REQUIREMENT: three seeds per learned family, including Model A as specified in the proposal.
One model notebook can run the configured seeds sequentially or resume a bounded chunk.
The training notebooks do not run the final test. B0 mean motion and B1 retrieval have no comparable
neural optimisation loop, but their training-pool state and evaluation provenance must be saved.

## Kaggle clicks when the actual package is ready

1. Open https://www.kaggle.com/datasets and choose New Dataset.
2. Select the verified upload package. Confirm Private visibility and owner-only access.
   Dataset and notebook privacy are separate; verify both.
3. Create a notebook and import the supplied .ipynb using the import control available in the editor.
   Use Add Input / Add Data to attach the exact private dataset version.
4. Run the lightweight file/hash checks first. For the CUDA check and training, choose an available
   GPU under the actual Settings/Session options -> Accelerator control. Record what is supplied.
5. Use the notebook's documented settings for dataset mount, seed, run ID and resume source.
   The preflight must detect wrong/stale inputs clearly rather than silently importing old k400 code.
6. Use Save Version -> Save & Run All for the intended saved execution. This starts a new clean
   session: interactive memory is not transferred automatically. A Quick Save does not execute cells.
   Stop a redundant interactive GPU session to avoid paying quota for duplicate active sessions.
7. Wait for the saved version to finish and inspect its logs/output files. A trained checkpoint left
   only in an unsaved temporary session is not a durable backup.
8. Before running the next notebook, use Add Input to attach the required saved output versions.
   In particular, validation needs all required model/seed outputs; it cannot see other notebooks'
   working directories automatically.
9. Run validation and freeze first. Final evaluation needs its separate approved attempt and the
   authoritative PC attempt record. Never casually rerun that notebook with Run All.
10. Open the completed saved version's output files and download the generated result bundle.
    UI labels can change; the final README will be checked against the actual account/runtime.

The owner's reported remaining GPU quota is 30h of 30h. That is not a measured training runtime or
one guaranteed continuous session. Current GPU type, availability and full-data throughput are UNKNOWN.
GPU is needed for the selected training; local CPU feature extraction does not consume Kaggle GPU quota.

## Where outputs live and how they move

PROPOSED writable run root: /kaggle/working/full_v1/.
Inputs are read from the actual /kaggle/input/ mount reported by preflight.
Planned output categories: runs/<run_id>/, eval/, reports/, render/ and state/.
Exact checkpoint/curve filenames will be documented after implementation and actual smoke verification.

Expected downloadable contents:
- model weights plus the vocabulary/tokenizer, train-fitted normalizer, configuration and code identity;
- resumable training state, including epoch/cursor, optimiser/scheduler and random-generator state;
- validation/final metric CSVs, comparison tables, plots, per-item predictions and registry;
- motion JSON and rendering provenance;
- output hash manifest, environment report and final-attempt record.

A checkpoint alone is insufficient when preprocessing/vocabulary/configuration are missing.
Attach saved training outputs to later notebooks through Add Input; copy verified resumable files into
the new writable working root. Training resume must preserve run ID/seed and matching data/code/config.
Epoch progress is only recoverable through the last checkpoint actually saved and retained.
Checkpoint frequency and measured time budget will be specified by the tested notebook.
A crash during the final test does not receive the same automatic retry policy as training.

After download, extract into a new local destination, PROPOSED:
D:/sign_avatar_cse498r/versions/full_v1/returned/<saved_version_id>/.
Use the supplied verification helper to compare every SHA-256 against OUTPUT_MANIFEST.csv.
Do not overwrite old runs. Import/merge registry entries only after the correct run/seed and fingerprints
have been checked. Downloading .ipynb alone does not include the trained checkpoint and result files.

## How to show the model to a supervisor

Training learns the weights. Inference loads those saved weights to generate a new prediction;
it does not retrain the model for each sentence.

The implemented demo will load the returned models and their exact preprocessing:
Bangla sentence -> Model A gloss -> selected motion family -> points -> common VRM avatar.
Select a sentence and each available trained model. Generate motion JSON and a labelled comparison
video under a new demo output folder. Show the generated gloss and model names.

The final real-reference comparison will be assembled locally, where raw videos remain.
Use an exact matching dataset reference if available; otherwise use the selected semantic retrieval
method and explicitly label the returned video as a nearest reference, not the true video of the query.
All model panels use the same avatar/camera/settings. LaBSE weights require their explicit download
permission before semantic retrieval can be provided.

The PC can run checkpoint inference on CPU; its actual latency is UNKNOWN until benchmarked.
If it is too slow for a live query, use a clearly labelled pre-rendered demonstration and disclose that
it is cached. Optionally generate allowed derived predictions on Kaggle and render them locally.
A local Gradio interface is a proposal after the core workflow; the tested command/viewer remains the
core demonstration route. No functioning full-dataset UI or new demo command is claimed today.

Research results remain synthetic-input results with expanded and same_as_gloss text metrics separate.
An arbitrary Bangla input can be accepted by the eventual interface, but correct or generalisable BdSL
for every sentence is not established. A human sign-language review is distinct from coordinate scores.

## What happens next

First explain this flow in Banglish and let the owner review it.
Then ask once for "Plan approved - P01 go", as requested by the owner in this message.
That approval starts only P01 foundations, not all implementation steps or a cloud upload.
Each subsequent approved implementation step delivers its actual files/tests/results.
The notebooks are a planned concrete deliverable, not an instruction for the owner to invent code.

## Official sources checked

Checked 2026-11-28. Direct documentation pages returned no readable body; official-domain search
returned the dataset/input workflow, and Kaggle's staff announcement describes clean saved runs.
- https://www.kaggle.com/docs/datasets
- https://www.kaggle.com/docs/notebooks
- https://www.kaggle.com/discussions/product-feedback/139884
No account UI, upload, download of project payloads, dependency install or model execution was performed.
