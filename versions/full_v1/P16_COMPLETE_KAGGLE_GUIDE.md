# P16: Complete PC-to-Kaggle-to-avatar operating guide

Updated: 2026-11-29, Asia/Dhaka. Project: `D:/sign_avatar_cse498r`.

LATEST KAGGLE TRANSPORT UPDATE: owner bootstrap fails source_snapshot.zip before training; local
original release bytes/hash remain correct. Code-only repair kit is in
work/export/full_v1/KAGGLE_TRANSPORT_REPAIR_20261129, with a ZIP beside it. Upload its
SOURCE_SNAPSHOT_BASE64.txt to a SECOND PRIVATE dataset, keep original features attached, import
the repaired notebooks at versions/full_v1/notebooks_transport_recovery. Same 00-09 order and
model commands; original integrity checks remain enabled. Fourteen local transport checks PASS;
actual cloud rerun not verified yet. Old running/preparation snapshots below are historical.

CURRENT OPERATOR CORRECTION: the older 08:37 PID 11216 is running extract_full. The newer 08:41
PID 5072 failed with WinError 32 at 09:10. Do not relaunch. Run tools/watch_full_v1.ps1 again:
the corrected monitor selects all validated live operators instead of only the newest receipt.
At 09:19, independent integrity audit PASS for 1,326 saved features; later counts continue rising.
The older active operator passed 310 tests in 52.52 seconds. Full preparation/package still pending.
See agent_docs/OPERATOR_MONITOR_CORRECTION_2026-11-29.md and the standalone owner runbook.
The older status paragraphs below are historical.
Scope: the whole operating workflow in one document. Instructions are provided together; execution
still follows the dependencies below. This document does not claim that features, trained models,
cloud results or human reviews already exist.

LATEST PREPARATION UPDATE: owner Prepare run `20261129T001658703` passed P02 pairing but stopped
on a Windows access-denied replacement of manifest_cache.json. A bounded replacement retry and
batched manifest checkpoint patch is now written; its new tests/actual recovery remain unverified.
There are MEASURED 1,342 resumable cache records. To run the patched local steps and package in
one operation, use `tools/run_full_v1.ps1 -Action PrepareAndPackage` from the normal owner terminal.
The older engineering PASS is real, but predates this patch. See
`agent_docs/P00_P16_REMAINING_WORK_STATUS.md` for all parts and actual pending execution.

## 1. Your actual current position

| Evidence | Classification / status |
|---|---|
| Old `operator/20261128T235015989/verification.json` | Historical FAIL: assistant-side Python child could not launch |
| New `operator/20261129T000908685/verification.json` | MEASURED owner-PC Verify PASS |
| Current pytest result | MEASURED 304 passed in 51.35 seconds |
| Notebook schema and ordinary Python syntax | MEASURED PASS for all ten notebooks; zero cells executed |
| Original/paired workbook and old k400 locks | MEASURED hashes unchanged |
| Delivered code versus tested project | MEASURED 130 source/config/helper/viewer/notebook files compared, zero differences |
| Full features/QC/data freeze/preprocessing | NOT_RUN in the inspected full_v1 state |
| Actual feature upload package | NOT_CREATED |
| Full-study Kaggle training, final metrics and comparison videos | NOT_RUN |

The old FAIL does not replace the newer PASS. Keep both dated reports. Do not reinstall Python just
because the assistant connection has a launch restriction: the owner's ordinary terminal passed.
The next action is **Prepare**, followed by **Package** after preparation succeeds.

The notebook files already exist in `versions/full_v1/notebooks/`. The guide/notebook download ZIP
does not contain the completed features dataset. An actual verified feature package is created on
your PC by the Package command below.

## 2. What runs on the PC and what runs on Kaggle

| Location | Work | Why |
|---|---|---|
| PC | Read source videos/workbooks, deduplicate, extract features, QC, freeze splits, fit preprocessing | Raw videos stay local; extraction uses the existing local MediaPipe asset |
| Kaggle | GPU benchmark, Model A and three motion-family training runs, validation, deliberate final evaluation, point export | Uses allowed derived data and pinned code |
| PC | Verify returned outputs, merge registry, render VRM and compose the local real-video reference | Checkpoints and raw reference footage meet only on your PC |

Model A learns **synthetic Bangla_Sentence -> original Names gloss**. The three learned motion
families are existing Model B, attention BiGRU, and the compact Progressive Transformer adaptation.
B0 mean motion and B1 unrelated-training retrieval are additional baselines. Do not count Model A
as another motion family. `expanded` and `same_as_gloss` are reported separately.

## 3. Prepare the full dataset on the PC

EXECUTABLE NOW in your existing normal PowerShell terminal:

```powershell
Set-Location -LiteralPath 'D:/sign_avatar_cse498r'
& .\tools\run_full_v1.ps1 -Action Prepare
```

This operator includes its own engineering checks, then:

1. Reads the unchanged original and separate paired workbooks; checks every Index/gloss/input/type.
2. Hashes/probes the videos using a resumable audit cache. Keeps every original Index as an alias.
3. Groups byte-identical video, identical normalized gloss/input and known linked segments into
   connected blocks. Previously exposed examples cannot silently become fresh test examples.
4. Benchmarks representative training/validation clips, then extracts each unique video SHA once.
   Each clip uses a new extraction process. Complete sequences are retained; no arbitrary cuts.
5. Stores derived points/masks/times/expressions, runs QC and conservative overlap-candidate checks.
6. Finalizes the split and fits scaler/vocabularies on training data only.

Raw videos and source workbooks are not overwritten. Missing hand frames remain masked; they do
not become valid zero-valued supervision. Facial expression coefficients are derived features;
raw dense face mesh/pixels are excluded from the export.

Expected output directories (created only by successful execution):

| Directory/file | What to inspect |
|---|---|
| `versions/full_v1/data/PAIR_PROVENANCE.json` | Original mapping, synthetic labels/types, coverage |
| `data/manifest.csv`, `data/aliases.csv` | Measured file hashes, canonical recording/Index aliases |
| `data/SPLIT_REPORT.json`, `data/groups.csv` | Split counts, connected blocks and limitations |
| `features/by_sha/` | One derived feature file per successful unique recording |
| `qc/extraction_failures.csv` | Actual extraction errors; not silently omitted clips |
| `qc/extraction_timing.csv`, `qc/coverage.csv` | Measured time, missing hands and coverage |
| `qc/QC_REPORT.json` | Actual QC scope; signer/mirroring/overlap limitations |
| `data/DATA_FREEZE.json` | Must exist with status READY before packaging/training |
| `preprocessing/PREPROCESS.json` | Frozen train-only scaler/vocabulary identities |

The printed `work/full_v1/operator/<timestamp>/verification.json` must say action Prepare / PASS.
Keep its logs. Preparation duration is UNKNOWN until measured; leave the PC and terminal running.
After interruption, rerun the same Prepare command with matching source/config: completed matching
feature files resume. Changed extractor/config identities require a new output version, not mixed files.

If Prepare fails, the numbered log identifies the failed operation. Do not launch Kaggle notebooks
with incomplete features or replace expected hashes to hide an error.

## 4. Build the actual feature upload package

EXECUTABLE AFTER Prepare PASS and inspection of its actual QC/freeze artifacts:

```powershell
Set-Location -LiteralPath 'D:/sign_avatar_cse498r'
& .\tools\run_full_v1.ps1 -Action Package
```

Read the `folder` value printed by packaging and its operator log. It is a new timestamped directory
under `work/export/full_v1/`. That directory, not the earlier CODE_NOTEBOOKS ZIP, is the upload payload.

Required payload includes `UPLOAD_MANIFEST.csv`, `CODE_SNAPSHOT.json`, `code/source_snapshot.zip`,
`data/`, `features/by_sha/`, `preprocessing/`, `configs/study.yaml`, `notebooks/`, requirements and README.
The package checks strict paths, feature schemas, coverage and SHA-256. Actual size/counts are
MEASURED when it finishes. There is no raw video/image, raw face mesh, personal review data or token.
The helper creates files locally; it does not upload anything.

If a dependency is absent, packaging reports the actual error. It does not invent a version pin,
install a package or overwrite Kaggle's CUDA torch with the desktop CPU wheel.

## 5. Upload and attach the private dataset

USER ACTION after reviewing the actual successful package:

1. Sign in to Kaggle and open Datasets. Choose New/Create Dataset.
2. Select only the verified package directory contents or a ZIP of those contents.
3. Set visibility **Private** and keep access owner-only. Create/save its version.
4. In the dataset file view, locate `UPLOAD_MANIFEST.csv`, features and `code/source_snapshot.zip`.
5. Create a notebook, import `00_preflight.ipynb`, and use Input / Add Input to attach that dataset.

Menu wording can differ slightly. The notebook discovers the actual mount by its manifest; no
assumed account name or dataset slug is hardcoded. Exactly one matching full_v1 package is required.
Keep this dataset and all notebook outputs private. This guide does not perform an account action.

## 6. GPU and the first notebook

In the notebook's Settings/Session options, choose GPU under Accelerator. Record the device and
quota actually shown in your account. The last owner report was 30h available of 30h; current
remaining quota and hardware are UNKNOWN until you inspect/run them. The code uses one CUDA device;
selecting a multi-GPU option does not automatically distribute this trainer.

Run notebook 00 before a real training notebook. It checks package/source hashes, feature schema,
imports/CUDA and representative validation timing. The environment report records actual versions.
Keep preinstalled CUDA torch. Missing imports require a concrete dependency fix; no automatic install
or model download is hidden in these notebooks.

Inputs are read from `/kaggle/input/`. Writable study state is `/kaggle/working/full_v1/`.
Imported cells are ordinary Python; the actual package's bootstrap supplies all project paths.
Do not paste the old proposal's placeholder `tools/resume_state.py` or `import-results` commands:
current restore/collection is implemented by the notebook bootstrap and `bdsl.full` commands.

## 7. The exact notebook order and attachments

| File | Run it for | Attach besides the feature package |
|---|---|---|
| `00_preflight.ipynb` | Environment/hash/CUDA/representative benchmark | None |
| `01_train_model_a.ipynb` | Synthetic Bangla -> Names | Latest saved output of this notebook only when resuming |
| `02_train_model_b.ipynb` | NAR Model B -> motion | Latest saved output of this notebook only when resuming |
| `03_train_attn_bigru.ipynb` | Attention BiGRU -> motion | Latest saved output of this notebook only when resuming |
| `04_train_progressive.ipynb` | Causal/counter Transformer adaptation -> motion | Latest saved output of this notebook only when resuming |
| `05_validation_report.ipynb` | Baselines, all models, types/subsets/CIs/graphs | Latest completed outputs of notebooks 01, 02, 03 and 04 |
| `06_freeze.ipynb` | Immutable validation-selected study | Notebook 05 output, which carries the restored training state |
| `07_final_evaluation.ipynb` | Single deliberately approved final attempt | Notebook 06 output plus a PC-issued ticket; disabled initially |
| `08_render_export.ipynb` | Bangla query -> predicted gloss + native point files | Completed training outputs; edit QUERY as desired |
| `09_return_outputs.ipynb` | Assemble a verified downloadable result ZIP | Latest outputs you want to return, such as 05, 06, 07 or 08 |

Notebook identifiers are file names, not measured outcomes. Approved seed identifiers: 42, 43, 44.
Validation requires all three seeds for Model A and each motion family. Initial session budget
7,200 seconds is an ESTIMATE setting, not a promise of completion. An interrupted seed must be
resumed before the required experiment matrix is called complete.

For a saved background execution, use Save Version -> Save & Run All. It starts a clean session;
interactive variables/checkpoints will not magically appear there. Avoid duplicating a background
GPU run with an idle interactive GPU session. Confirm outputs are saved in the finished version.

If you already executed the cells interactively and only need to preserve existing files, Quick
Save with output saving enabled can preserve them without a second training execution. Confirm
the saved version actually contains the files; availability of the save option is a UI check.

## 8. Recognize completion and resume correctly

In the saved output, inspect each selected seed's `run.json`: status, epochs, completion_reason,
elapsed time and actual best-validation score. A notebook finishing successfully can still mean
the bounded training call stopped as interrupted. That is a resumable state, not convergence.

Resume procedure:

1. Open the same training notebook and attach its latest SAVED output via Add Input / Notebook Output.
2. Keep the original feature package. Remove older conflicting output versions from the attachments.
3. Run the notebook. The bootstrap verifies output hashes/source/data identity and restores state.
4. `--resume auto` continues the interrupted seed using last.pt, optimizer/RNG/order/cursor, skips
   completed seeds and then reaches the remaining seeds.
5. Save the new version with outputs and retain its version name/URL in your experiment notes.

Use only the newest snapshot of each lineage. When attaching notebook 05 output, do not also attach
older snapshots of all its already-restored model directories. Conflicting files are rejected rather
than overwritten. Missing unsaved checkpoints cannot be recovered after a hard platform termination.
Record current runtime/output limits; the session cap should leave time for final checkpoint and ZIP
collection. Do not treat the whole account allowance as one continuous session.

Validation uses predicted native duration, not the real clip length passed into a model. Continue
to tune only on validation. Do not change source/config after freezing the final study.

## 9. Results: location and interpretation

In a saved notebook's Output view, open the `full_v1` directory:

| Path within `full_v1/` | Meaning / what to show |
|---|---|
| `runs/<family>/seed<id>/<run>/best.pt` | Model weights chosen using validation; needed for inference |
| Same folder `last.pt` | Training resume state; not a second independent model result |
| `run.json`, `source.zip` | Actual config, environment, hashes, seed, status and pinned executed code |
| `curves.csv` | Train loss and validation-selection history; show overfitting/early stopping honestly |
| `registry.csv` | Actual experiment rows, including failures/interruptions |
| `eval/val/text_by_type.csv` | Synthetic-input WER/BLEU/chrF, copy baseline, both types and row weighting |
| `eval/val/text_confidence_intervals.csv` | Connected-block corpus uncertainty and seed variation |
| `eval/val/motion_per_item.csv` | Errors, coverage, native lengths and availability per video/seed/model |
| `eval/val/comparison.csv`, `paired_differences.csv` | Means/intervals and paired differences versus B0/B1 |
| `eval/val/motion_by_type_seed.csv` | Type, duration, coverage, OOV, interpolation and gloss-length subsets |
| `eval/val/motion_sentence_balanced.csv` | Secondary estimates giving each normalized Names label equal weight |
| `eval/val/figures/` | Actual bars/scatters/learning curves generated from those CSVs |
| `state/FROZEN_STUDY.json` | Immutable study definition before final evaluation |
| `render/kaggle_points/` | Predicted point arrays and INFERENCE.json for your query |
| `STATE_CONTRACT.json`, `OUTPUT_MANIFEST.csv` | Source/data identity and every saved payload hash |

Final `eval/test/` results are absent until the intentional final attempt. Missing scores are NOT_RUN,
not zero. Lower coordinate error is not verified BdSL. Hand-energy/velocity/jerk/diversity ratios help
reveal static output. Body errors use shoulder-width units; hands use wrist-relative MediaPipe-derived
mm, not calibrated motion capture. Face coefficients and head degrees are separate quantities.
Model A scores describe synthetic input; copy-heavy same_as_gloss scores cannot support arbitrary
human-input generalization. Pilot results stay pipeline tests; historical k400 results stay separate.

## 10. Download results and verify them on the PC

Collection writes `/kaggle/working/full_v1_results_<timestamp>.zip`, with an internal `full_v1/` tree,
and prints its SHA-256. Download that ZIP from the saved version's Output view. Notebook 09 also
prints file links/hashes. Save the log hash beside your downloaded file.

EXECUTABLE AFTER you have downloaded the real ZIP; replace the example ZIP path with your file:

```powershell
Set-Location -LiteralPath 'D:/sign_avatar_cse498r'
$resultZip = 'D:/Downloads/REPLACE_WITH_ACTUAL_RESULTS.zip'
Get-FileHash -LiteralPath $resultZip -Algorithm SHA256
# Compare with the exact hash printed by the saved notebook.
$returnFolder = Join-Path (Get-Location) ('versions/full_v1/returned/run_' + (Get-Date -Format 'yyyyMMddTHHmmss'))
Expand-Archive -LiteralPath $resultZip -DestinationPath $returnFolder
$returned = Join-Path $returnFolder 'full_v1'
$env:PYTHONPATH = (Join-Path (Get-Location) 'src')
& .\.venv\Scripts\python.exe -m bdsl.full verify-return --root $returned
```

Use a new return directory; do not overwrite the original package or historical versions. Confirm
PASS and the source/data/split/feature/preprocess identities in the returned contract. Keep the
hash-verified source that produced the models; changed source/config is rejected when loading.

The following OPTIONAL registry-import snippet uses the existing verified APIs. Run only after the
return check passes. It verifies the whole return and compares identities before merging per-seed rows.
It does not retrain a model or score held-out data. `$returned` must be the actual folder above.

```powershell
@'
import csv, sys
from pathlib import Path
from argparse import Namespace
from bdsl.full.common import Context
from bdsl.full.packaging import verify_return
from bdsl.full.training import code_digest
from bdsl.full.registry import upsert_seed_run
root = Path.cwd()
returned = Path(sys.argv[1]).resolve()
verified = verify_return(returned)
ctx = Context(Namespace(project_root=root, input_dir=root/'versions/full_v1', work_dir=returned, config=None))
contract = verified['contract']
if contract['fingerprints'] != ctx.fingerprints() or contract['code_content_sha256'] != code_digest(root):
    raise ValueError('Returned state belongs to different source/data; use the pinned correct project')
with (returned/'registry.csv').open(encoding='utf-8-sig', newline='') as f:
    rows = list(csv.DictReader(f))
for row in rows:
    upsert_seed_run(root/'work/registry.csv', row)
print('Merged verified experiment rows:', len(rows))
'@ | & .\.venv\Scripts\python.exe - $returned
```

## 11. Run your trained models and show the avatar

EXECUTABLE AFTER all required trained checkpoints are returned, verified and available. Use the same
PowerShell session's `$returned` or assign it to your actual returned full_v1 directory again.
The PC's prepared `versions/full_v1` supplies immutable data/features; `$returned` supplies trained runs.

```powershell
Set-Location -LiteralPath 'D:/sign_avatar_cse498r'
$env:PYTHONPATH = (Join-Path (Get-Location) 'src')
$sentence = Read-Host 'Type your Bangla sentence'
& .\.venv\Scripts\python.exe -m bdsl.full infer --query $sentence --seed 42 --device cpu --input-dir versions/full_v1 --work-dir $returned
& .\.venv\Scripts\python.exe -m bdsl.full serve --work-dir $returned --port 8766
```

Open the printed `viewer_url` from inference. Keep the server terminal open. Click Restart to play;
Record and save one pass writes `comparison.webm` into that query's `render/query_.../` folder.
The native `points_<model>.npz`, `motion_<model>.json`, INFERENCE.json, RENDER_CONFIG.json and
RENDER_COMPLETE.json preserve the generation/render provenance. Actual browser playback must be checked.

Show your supervisor the entered Bangla, Model A's predicted gloss, three labelled VRM panels,
the exact/nearest real-reference label, and the matching comparison table/curves. The same VRM,
camera/light/smoothing policy is used across model panels. An ended panel holds its final pose with
an ENDED label; output is not speed-stretched to hide duration error.

An exact paired sentence can retrieve a real local video. Otherwise semantic nearest-reference
search needs a local revision/file-hash-pinned LaBSE model and sentence-transformers dependency.
If unavailable, the current implementation explicitly says semantic_unavailable; it does not fake
semantic retrieval with word overlap. A nearest reference is not the input sentence's ground truth.
Before final evaluation, the reference pool is train-only by default. The full reference pool requires
completed final evaluation. Raw reference videos remain on your PC; no Kaggle upload is needed.

For already exported notebook-08 points, use the same prepared input and returned work roots:

```powershell
& .\.venv\Scripts\python.exe -m bdsl.full render --folder (Join-Path $returned 'render/kaggle_points') --input-dir versions/full_v1 --work-dir $returned
```

Then start serve as above and open that command's viewer URL. The optional local Gradio UI is:

```powershell
& .\.venv\Scripts\python.exe -m bdsl.full ui --seed 42 --device cpu --input-dir versions/full_v1 --work-dir $returned --port 8766
```

Start serve separately for viewer links. The optional UI uses localhost at the next port and
`share=False`. If Gradio is not installed, CLI + viewer is the available route; no install occurs.
VRM playback uses the existing local asset and pinned CDN viewer libraries; those must be reachable.

## 12. Final evaluation is a separate deliberate action

Do NOT run this section now. First finish validation, notebook 06, download/verify its frozen output,
and review the concrete complete seeds/checkpoints/split/protocol. Obtain approval for that specific
final attempt. The following command consumes the persistent PC attempt and is not a smoke check:

```powershell
# DELIBERATE FINAL ACTION ONLY. Use the verified notebook-06 return root.
& .\.venv\Scripts\python.exe -m bdsl.full mark-final-attempt --input-dir versions/full_v1 --work-dir $returned --confirm-final
```

The PC ledger is under `work/full_v1/final_attempts/`; the ticket is
`$returned/state/FINAL_ATTEMPT_TICKET.json`. Attach that actual ticket and notebook-06 output to
notebook 07, set its TICKET_FILE to the real mounted ticket path, and enable its explicit final flag
only for the approved single saved execution. Do not start duplicate interactive/background attempts.
Never delete/reset a consumed ledger or retry after a crash without a new explicit evaluation decision.

Final tables/plots and blank blinded review forms are generated from actual predictions. Reviewer
availability is not a completed review; actual human checks remain NOT_PERFORMED until submitted.
Back-translation stays NOT_RUN without an independent validated BdSL evaluator. Coordinate errors
and rendering quality alone cannot establish linguistic correctness.

## 13. Common failure -> practical recovery

| Actual symptom | Action |
|---|---|
| You opened the old launch FAIL report | Use the newer successful Verify report; proceed to Prepare on the owner terminal |
| Prepare reports a real failure | Read its numbered log, repair that cause, resume matching work |
| No matching package in notebook bootstrap | Attach the verified feature package with its manifest; the guide ZIP is insufficient |
| Missing source_snapshot.zip after upload | Check dataset contents against the actual manifest before training; preserve the required payload structure |
| CUDA unavailable | Select GPU, restart session if required, rerun preflight; no implicit CPU training substitution |
| Missing package import | Retain the exact environment error; make a specific approved dependency fix, not a blanket torch reinstall |
| Notebook finishes but seeds are incomplete | Attach latest saved own output and resume; interrupted is not completed |
| Conflicting restore state | Keep newest output per lineage; remove stale attached snapshots |
| Source/config/data/checkpoint hash differs | Use the matching pinned version; do not bypass identity checks |
| GPU OOM | Record a new pre-freeze config/run with smaller physical batch/frame budget; never silently crop clips |
| Quota/session/output limit reached | Resume from real saved training state; unsaved progress may be lost |
| No semantic reference | Exact lookup still works; semantic model is explicitly unavailable until provided |
| Browser/VRM/encoder failure | Keep points and the actual error; debug skeleton is not proof of a completed VRM video |
| Final attempt crashes | Preserve its consumed state/predictions/logs; do not silently rerun test |

## 14. Completion checklist

- [x] MEASURED owner engineering Verify PASS, including 304 tests and ten notebook compilations.
- [ ] Actual Prepare PASS and inspected QC/frozen data/preprocessing.
- [ ] Actual Package PASS and complete UPLOAD_MANIFEST.csv.
- [ ] Private dataset/version and notebook inputs checked.
- [ ] Actual notebook-00 environment/GPU/contract benchmark PASS.
- [ ] Required independent seeds completed and recorded for all learned families.
- [ ] Validation comparisons/graphs inspected; no test-based tuning.
- [ ] Frozen study reviewed and carried across return/resume.
- [ ] One deliberate final attempt, if approved, with persistent PC history.
- [ ] Result ZIP and every extracted payload verified; compatible registry rows merged.
- [ ] Actual common VRM video playback checked, with truthful exact/nearest reference labels.
- [ ] Actual human outcomes recorded only when performed; missing outcomes labelled honestly.

Blank boxes are pending measurements/actions, not new administrative approval gates. No additional
per-part go is needed for the already authorised implementation/preparation. This guide provides
all operating steps now; its existence does not perform cloud actions or fill missing research results.

## Official interface references

- [Kaggle notebook documentation](https://www.kaggle.com/docs/notebooks)
- [Kaggle dataset documentation](https://www.kaggle.com/docs/datasets)
- [Kaggle staff: advanced save options and saving outputs with Quick Save](https://www.kaggle.com/product-feedback/161328)

These references support platform controls. Project commands/paths were checked against the local
implementation. Actual Kaggle account UI/GPU/runtime execution has not been operated or verified here.
