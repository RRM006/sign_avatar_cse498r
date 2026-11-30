# Full V1 Run Recovery and Kaggle Guide

Project D:/sign_avatar_cse498r

Prepared for Rafiur Rahman Mashrafi on 29 November 2026 Asia Dhaka time

This guide lets you monitor the current Windows run, recover an interruption, prepare the private Kaggle upload, train the supplied models, download verified results and show the avatar. Keep a downloaded copy on your PC. Local preparation is an ordinary Windows process and does not depend on this ChatGPT conversation remaining open. This guide does not claim that unfinished training or evaluation has already happened.

## 1 Current state and the next action

MEASURED at 08:54 on 29 November 2026: the background process is running, PID 5072, step extract_full. There are 1,197 saved feature files out of 3,456 unique recordings, leaving 2,259. A file count is progress evidence; full QC still follows extraction. The resumed engineering suite passed 310 tests in 53.55 seconds. No new model has been trained by this operator.

The current operator folder is:

```text
D:/sign_avatar_cse498r/work/full_v1/operator/20261129T084120775
```

The current background logs are:

```text
D:/sign_avatar_cse498r/work/full_v1/recovery/background_20261129T084120481/console.log
D:/sign_avatar_cse498r/work/full_v1/recovery/background_20261129T084120481/errors.log
```

Your next action is to monitor this job. Do not start a second copy. The command that launched it has already returned to the prompt; that is expected for a hidden background process.

```powershell
cd D:\sign_avatar_cse498r
.\tools\status_full_v1.ps1
```

ESTIMATE: approximately 4 to 6 more hours for extraction at the previously measured speed, then additional UNKNOWN time for QC, preprocessing and packaging. From the 08:54 snapshot that suggests roughly 12:54 to 14:54 for extraction only. This is not a deadline or a promise. Slower clips, disk activity or a restart can change it. Kaggle training is a later job with a separate UNKNOWN total duration.

Keep the PC powered on. The launcher requests temporary idle sleep prevention while the operator runs. It cannot prevent a power failure, forced restart, shutdown or hardware failure. No automatic restart service was installed.

## 2 Monitor progress and recognize completion

For an on screen monitor, run this in another PowerShell window and leave that window open:

```powershell
cd D:\sign_avatar_cse498r
.\tools\watch_full_v1.ps1
```

The monitor checks every 60 seconds, prints the count and active phase, and tries an audible beep when the operator completes, fails or disappears. Sound depends on Windows and the output device. It does not send email or phone notifications. Closing the monitor stops monitoring only. Ctrl+C stops that monitor, not the separate preparation job.

| Status field or message | Meaning and your action |
|---|---|
| background_job_running true and extract_full | The recorded operator process is alive. Count should usually increase over time. |
| saved_feature_files increases | More feature files have been saved. This is not a model score. |
| count stays at 3456 while step is qc or preprocess | Extraction is complete; later preparation is still running. |
| no new feature for over 15 minutes | Inspect the logs and process. This warning alone does not prove a hang. |
| verification.status PASS | The entire selected operator action completed successfully, including package verification. |
| verification.status FAIL | Read verification.error and the failed numbered log before any retry. |
| background_job_running false with no final report | The recorded job is absent. An interruption is possible; use Section 3. |

The timestamp inside live_state marks when a phase last changed. It is not a heartbeat. An old extract_full timestamp can coexist with healthy increasing feature counts. The numbered extraction log can stay quiet until the native command returns; an empty log alone is not failure.

To display the latest report after completion:

```powershell
$s = .\tools\status_full_v1.ps1 | ConvertFrom-Json
$s.operator_folder
$s.verification | ConvertTo-Json -Depth 10
```

Completion requires the final report to exist and say PASS. A full count alone, or PACKAGE_REPORT.json saying BUILT_PENDING_VERIFY, is insufficient. The verifier result is authoritative. The operator does not train models, upload data or score the final test.

## 3 Recover an interruption safely

If the PC is completely off, no local script can notify you while it is off. After restarting Windows, open PowerShell, change to the project folder and run the status command. The job does not automatically resume on boot.

```powershell
cd D:\sign_avatar_cse498r
.\tools\status_full_v1.ps1
```

If the recorded process is absent, the run has no PASS report, and the cause was a reboot or terminal/process interruption, resume with:

```powershell
.\tools\start_full_v1_background.ps1
```

This verifies the environment, audits saved features and resumes compatible files. It skips completed pairing, manifest, draft split and benchmark steps, then finishes QC, frozen splits, preprocessing and packaging. Matching complete features are reused. A generated .request.json is not a completed feature; leave intermediate handling to the extractor.

| Situation | What to do |
|---|---|
| Windows restarted, process absent, no final report | Run the same launcher once, then monitor the new operator folder. |
| Process is still running | Do not relaunch it. Check counts and logs. |
| Report says PASS | Preparation is done. Go to Section 4 and Kaggle. |
| Report says FAIL | Read the specific error and failed log. Correct that cause before a single retry. |
| Python launch or import fails | Use the existing project environment in normal PowerShell. Preserve the error; do not reinstall everything. |
| Hash, provenance, audit or feature schema fails | Keep the files and report. Do not bypass checks or delete all features. Use the matching pinned source. |
| No progress for a long time with a live process | Inspect Task Manager, free disk space, logs and last save time. Do not start a duplicate job. |

To open the final failure report and durable launcher logs:

```powershell
$s = .\tools\status_full_v1.ps1 | ConvertFrom-Json
$report = Join-Path $s.operator_folder 'verification.json'
if (Test-Path -LiteralPath $report) { notepad $report }
$job = Get-Content -Raw .\work\full_v1\recovery\background_latest.json |
    ConvertFrom-Json
Get-Content -LiteralPath $job.error_log -Tail 40
Get-Content -LiteralPath $job.console_log -Tail 40
```

The old overnight job stopped near an unclean reboot at 02:59. The underlying cause remains UNKNOWN. Keep original workbooks, videos, old k400 locks and saved features unchanged. Never mix changed extractor code or feature versions into this same cache.

## 4 Find and verify the completed upload package

ResumeAndPackage already includes packaging after successful preparation. Do not launch a second Prepare or Package while it is running. After its final PASS, the exact package folder is recorded in the package log and the P15 step record.

```powershell
cd D:\sign_avatar_cse498r
$s = .\tools\status_full_v1.ps1 | ConvertFrom-Json
$s.verification.status
$packageStep = Get-Content -Raw .\versions\full_v1\state\steps\P15.json |
    ConvertFrom-Json
$packageStep.folder
```

The folder is under work/export/full_v1/kaggle_package_<timestamp>/. Use the folder from the actual successful run, not a stale partial folder selected only by its date.

| Required package item | Purpose |
|---|---|
| UPLOAD_MANIFEST.csv | SHA 256 and byte size of every upload payload |
| CODE_SNAPSHOT.json and code/source_snapshot.zip | Pinned code that will run on Kaggle |
| data/DATA_FREEZE.json with status READY | Frozen accepted data and split identities |
| data and features/by_sha | Allowed text, splits and derived features |
| preprocessing and configs/study.yaml | Train only vocabularies, scaling and experiment settings |
| requirements and notebooks | Environment record and the ten ready notebooks |
| README_KAGGLE.md | Detailed operating instructions inside the package |

This package contains derived features, not source videos or raw dense face mesh. Keep it private. The earlier CODE_NOTEBOOKS ZIP is a code backup; it is not this full feature upload dataset.

Optional independent package check after completion, using the actual printed folder:

```powershell
$package = $packageStep.folder
$env:PYTHONPATH = Join-Path (Get-Location) 'src'
& .\.venv\Scripts\python.exe -m bdsl.full verify-package --root $package
```

If that check fails, retain the exact error. Do not edit manifests to force a match. The operator PASS includes its own verify-package check; this optional command is useful after moving or copying a package.

## 5 Upload privately and run Kaggle preflight

These are user actions on your Kaggle account. The local operator has not uploaded anything.

1. Sign in to Kaggle and open Datasets. Choose New Dataset or Create Dataset.
2. Select the complete verified package contents. If your upload dialog needs a ZIP, zip that package folder and preserve the internal directory structure.
3. Choose Private visibility. Keep access owner only. Create the dataset version and wait for processing to finish.
4. In the dataset file view, confirm UPLOAD_MANIFEST.csv, code/source_snapshot.zip, the data directory and feature NPZ files are present.
5. Open Code and create a new notebook. Use File then Import Notebook or Upload Notebook to import 00_preflight.ipynb from versions/full_v1/notebooks on your PC or from the actual package notebooks directory.
6. Use Add Input or Add Data to attach the private feature dataset. Exactly one matching full_v1 feature package should be attached.
7. In Settings or Session options choose a GPU accelerator. Record the hardware and quota actually displayed. The last reported account allowance was 30 hours; current availability is UNKNOWN until checked.
8. Run the preflight notebook. Read its environment, hash, CUDA and benchmark results before training. Retain Kaggle's working CUDA torch installation.
9. Save the output version. Confirm files actually appear in that saved version's Output view.

Interface labels can vary. The bootstrap finds the mount using the actual manifest; no username or dataset slug is hardcoded. /kaggle/input is read only; /kaggle/working/full_v1 is the writable study directory.

Do not upload raw sign videos, original personal reviewer records, tokens or raw dense face mesh. Do not upload the whole project root. The package is the selected upload payload.

If a dependency import fails, retain the exact missing package and version error. Inspect the package requirements and compatibility first. Do not blindly replace Kaggle CUDA torch with the desktop wheel. Preflight cannot promise all training will fit within the remaining quota.

Official references are https://www.kaggle.com/docs/notebooks and https://www.kaggle.com/docs/datasets. Kaggle staff explain saving outputs with Quick Save at https://www.kaggle.com/product-feedback/161328. Check the actual controls and quota in your account.

## 6 Run the supplied notebooks in order

Import each notebook as a separate private Kaggle notebook and attach the same verified feature package. Train sequentially initially so quota and saved state are easy to track. Model A is a separate text model, not a fourth motion family.

| Notebook | Work | Additional saved input |
|---|---|---|
| 00_preflight.ipynb | Environment hashes CUDA benchmark | None |
| 01_train_model_a.ipynb | Synthetic Bangla to Names gloss | Own latest output when resuming |
| 02_train_model_b.ipynb | Existing NAR Transformer motion | Own latest output when resuming |
| 03_train_attn_bigru.ipynb | Attention BiGRU motion | Own latest output when resuming |
| 04_train_progressive.ipynb | Counter based Transformer adaptation | Own latest output when resuming |
| 05_validation_report.ipynb | B0 B1 models metrics plots and intervals | Latest completed outputs of 01 to 04 |
| 06_freeze.ipynb | Lock the validation selected study | Latest notebook 05 output |
| 07_final_evaluation.ipynb | One deliberate final test attempt | Notebook 06 output and PC ticket |
| 08_render_export.ipynb | Query to predicted gloss and native points | Completed training outputs |
| 09_return_outputs.ipynb | Collect a verified result ZIP | Latest outputs to bring back |

Approved seed identifiers are 42, 43 and 44 for Model A and each motion family. They are configuration identifiers, not measured results. B0 mean motion and B1 training retrieval remain baselines.

Use Save Version then Save and Run All for a saved execution. This starts a clean session and reruns the notebook. Attach the latest saved output first when resuming; an unsaved interactive checkpoint does not automatically move into the clean run. Avoid paying for two GPU sessions by leaving an idle interactive GPU session beside the saved execution.

If you already ran everything interactively, inspect the available Quick Save option with output saving rather than accidentally training a second time. Verify the saved version really contains files. Saving source alone is not saving checkpoints.

The training notebooks have an ESTIMATE session cap of 7,200 seconds per bounded call. A successful notebook can still contain an interrupted seed. Inspect each run.json, not only the green notebook badge. The total GPU time for all seeds is UNKNOWN until benchmark and real runs are measured. If the budget is insufficient, report incomplete runs honestly; do not merge several seeds into one claimed result.

## 7 Resume Kaggle training and handle failures

For a timeout or intentionally bounded training call:

1. Open the same training notebook and select Add Input then Notebook Output.
2. Attach its newest saved output version plus the original immutable feature package.
3. Remove older conflicting snapshots of the same training lineage from the attached inputs.
4. Run the notebook. Its bootstrap verifies state hashes and restores saved state.
5. The existing resume auto setting continues the interrupted seed from last.pt and skips already completed seeds before proceeding.
6. Save the new output version and record its URL or version identifier.

last.pt is resume state including optimizer and training order. best.pt is the validation selected model used for inference. Missing unsaved state cannot be recovered after a hard Kaggle termination.

| Symptom | Practical response |
|---|---|
| CUDA unavailable | Select GPU, restart the session if requested, rerun preflight. |
| No matching package | Attach the real verified feature package, not only the code ZIP. |
| Source data or checkpoint hash differs | Restore the matching pinned version. Do not bypass checks. |
| Conflicting attached state | Keep the newest output per lineage; remove stale snapshots. |
| Notebook succeeds but seed is interrupted | Resume its latest saved output. Do not report the matrix complete. |
| GPU out of memory | Preserve the failed run. Before freezing, use a recorded compatible new config with smaller physical batch or frame budget; do not silently crop sequences. |
| Account quota exhausted | Save real checkpoints and outputs. Resume only when compute is available. |
| Platform killed unsaved session | Return to the newest real saved version; unsaved progress may be lost. |
| Final test attempt crashes | Preserve consumed ticket, logs and predictions. Do not silently rerun the held out test. |

Run validation only after the required model seeds are actually available. Continue tuning on validation only. Keep raw reference footage on the PC. Back translation and human linguistic review remain NOT_PERFORMED unless the required independent evaluator or real reviewer is available and actually used.

## 8 Find results and understand what they mean

Open a saved Kaggle notebook version and select its Output view. The writable study is saved under full_v1. Missing scores mean NOT_RUN, not zero.

| Path under full_v1 | What it contains |
|---|---|
| runs/<family>/seed<id>/<run>/best.pt | Validation selected trained weights |
| Same run folder last.pt | Resumable training state |
| run.json and curves.csv | Actual status completion reason epochs and loss history |
| registry.csv | Actual successful failed and interrupted run records |
| eval/val/text_by_type.csv | Synthetic input WER BLEU chrF and copy baseline by type |
| eval/val/text_confidence_intervals.csv | Block uncertainty and seed variation |
| eval/val/motion_per_item.csv | Native duration motion errors coverage and availability |
| eval/val/comparison.csv | Motion model comparison and confidence intervals |
| eval/val/paired_differences.csv | Paired differences against B0 and B1 |
| eval/val/figures | Actual graphs generated from saved metrics |
| state/FROZEN_STUDY.json | Immutable selected study definition |
| render/kaggle_points | Query point arrays and inference provenance |
| STATE_CONTRACT.json and OUTPUT_MANIFEST.csv | Source data identity and saved payload hashes |

For the supervisor, show the comparison table, learning curves, confidence intervals and a matched query demonstration. Small coordinate error measures coordinate agreement; it does not prove correct BdSL. Static motion can score deceptively well, so inspect velocity, hand energy and diversity alongside errors and actual playback.

Original Names are the owner confirmed dataset gloss source. Generated Bangla_Sentence is synthetic. Report expanded and same_as_gloss separately: near copy examples can inflate text scores. Do not claim natural human input generalization or BdSL linguistic correctness without appropriate held out evidence and actual competent human assessment. Pilot numbers remain pipeline checks.

## 9 Download and verify the returned results

Notebook 09 collects a full_v1_results_<timestamp>.zip and prints its SHA 256. Download that ZIP from the finished saved version's Output view. Save the notebook hash beside it. The ZIP contains a full_v1 directory. Use a new return folder for every downloaded version.

```powershell
cd D:\sign_avatar_cse498r
$resultZip = Read-Host 'Paste the downloaded result ZIP full path without quotes'
Get-FileHash -LiteralPath $resultZip -Algorithm SHA256
```

Compare the displayed hash with the exact value printed by that saved notebook. If different, retain the old download, obtain the correct complete file and compare again. Do not edit payloads before verification.

```powershell
$returnFolder = Join-Path (Get-Location) (
    'versions/full_v1/returned/run_' + (Get-Date -Format 'yyyyMMddTHHmmss'))
Expand-Archive -LiteralPath $resultZip -DestinationPath $returnFolder
$returned = Join-Path $returnFolder 'full_v1'
$env:PYTHONPATH = Join-Path (Get-Location) 'src'
& .\.venv\Scripts\python.exe -m bdsl.full verify-return --root $returned
$returned
```

Require PASS. Keep that returned path: the next section needs it. If you open a new PowerShell window, set $returned again to the actual full_v1 folder printed here. Keep the exact matching source snapshot and config; model loads reject incompatible identities.

The complete optional verified registry merge snippet is in versions/full_v1/P16_COMPLETE_KAGGLE_GUIDE.md Section 10. Copying files alone does not verify or merge experiment records. Keep at least the downloaded ZIP, its hash, output manifest, source snapshot, checkpoints, curves, result tables and plots as your study record.

Do not overwrite pilot50 or k400 outputs. New results belong to the full_v1 return folder. A cloud notebook's result path and the corresponding local path are different locations.

## 10 Run your trained model and show the avatar

Use this only after compatible trained checkpoints have been returned and verify-return passes. The prepared versions/full_v1 directory supplies immutable data and features; the returned folder supplies the trained runs. Raw sign videos remain on this PC.

```powershell
cd D:\sign_avatar_cse498r
$returned = Read-Host 'Paste the verified returned full_v1 folder without quotes'
$env:PYTHONPATH = Join-Path (Get-Location) 'src'
$sentence = Read-Host 'Type your Bangla sentence'
& .\.venv\Scripts\python.exe -m bdsl.full infer `
    --query $sentence --seed 42 --device cpu `
    --input-dir versions/full_v1 --work-dir $returned
& .\.venv\Scripts\python.exe -m bdsl.full serve `
    --work-dir $returned --port 8766
```

Open the viewer_url printed by inference in your browser. Keep the server terminal open. Click Restart to replay. Record and save one pass writes comparison.webm into that query's render/query_... directory. Inspect actual playback and the resulting video before showing it.

Show the entered Bangla, predicted Names gloss, three labelled motion model panels and the reference label. All predicted panels use the same VRM, camera and rendering policy. A panel that finishes holds its final pose with an ENDED label; duration differences are preserved.

An exact matched sentence may retrieve the real local video. Semantic nearest reference requires a separately available pinned LaBSE model and sentence transformers dependency. If unavailable, the program says semantic_unavailable. A nearest video is a reference, not ground truth for your new input. Before final evaluation, the default reference pool is train only.

For points exported by notebook 08, render first, then serve:

```powershell
& .\.venv\Scripts\python.exe -m bdsl.full render `
    --folder (Join-Path $returned 'render/kaggle_points') `
    --input-dir versions/full_v1 --work-dir $returned
```

The optional Gradio UI is not required for CLI and viewer use. Its command and prerequisites are in the P16 guide Section 11. If a port is already occupied, stop the previous server normally or choose a recorded free port. Local VRM assets and the viewer library dependencies must be available; retain the actual error if they cannot load.

## 11 Final evaluation and your independent checklist

Do not run final evaluation now. First complete validation, inspect the required seeds and checkpoints, freeze with notebook 06, then download and verify the frozen output. Decide deliberately as the project owner whether the study is ready for its single final attempt. This decision does not require another ChatGPT subscription or chat response; it requires the concrete study evidence and your recorded approval. Keep reviewer outcomes honest if no reviewer is available.

Only for that deliberate final action, using the verified notebook 06 return folder:

```powershell
# DELIBERATE FINAL ACTION ONLY NOT A SMOKE TEST
& .\.venv\Scripts\python.exe -m bdsl.full mark-final-attempt `
    --input-dir versions/full_v1 --work-dir $returned --confirm-final
```

This consumes the persistent PC attempt ledger under work/full_v1/final_attempts and writes state/FINAL_ATTEMPT_TICKET.json in the returned folder. Attach that actual ticket and notebook 06 output to notebook 07, set TICKET_FILE to the actual mounted file and enable the explicit final flag for one saved execution. Never start parallel final attempts or delete/reset consumed state to retry. After a crash, preserve evidence and record an explicit new evaluation decision before considering further test access.

Completion checklist:

- Current local operator report PASS and verified package located.
- Private Kaggle dataset and notebook inputs checked.
- Preflight actual CUDA and environment checks passed.
- Required seeds completed and statuses inspected for Model A and each motion family.
- Validation comparison tables and graphs inspected; no test based tuning.
- Frozen study and pinned source retained.
- Single deliberate final attempt performed only if ready and recorded.
- Result ZIP and extracted payloads verified on the PC.
- Actual common VRM video playback checked.
- Synthetic input caveat and unavailable human or semantic evaluation recorded.

If a command fails without further assistant access, keep the exact command, full error, operator report, failed numbered log and matching hashes. Continue only along a documented recovery path that matches the error. Do not erase evidence or substitute invented results.

The project already contains the source and notebooks. Open versions/full_v1/notebooks in File Explorer to find them. The code ZIP is a backup, so a broken chat download does not remove your local project. Keep this Word guide and the P16 guide locally before your subscription changes.
