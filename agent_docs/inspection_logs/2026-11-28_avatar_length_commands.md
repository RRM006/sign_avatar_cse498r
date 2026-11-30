# Avatar Choice and Length Discussion - Command Ledger

Date: 2026-11-28. Scope: Phase 2 discussion/tracking; no model/video execution or implementation.
Owner selected VRM avatar option A (ADR-0040). Next length-handling choice remains unselected.

## Shell invocations

### protocol

```powershell
Get-Content -LiteralPath 'agent_docs/session_protocol.md' -Raw
```

Actual result: exit 0. Read-only documentation/config/source/saved-manifest inspection, not a runtime test.

### current

```powershell
Get-Content -LiteralPath 'agent_docs/current_task.md' -Tail 38
```

Actual result: exit 0. Read-only documentation/config/source/saved-manifest inspection, not a runtime test.

### history

```powershell
Get-Content -LiteralPath 'agent_docs/changelog.md' -TotalCount 31
```

Actual result: exit 0. Read-only documentation/config/source/saved-manifest inspection, not a runtime test.

### milestones

```powershell
Get-Content -LiteralPath 'agent_docs/milestone_log.md' -Tail 18
```

Actual result: exit 0. Read-only documentation/config/source/saved-manifest inspection, not a runtime test.

### status

```powershell
Get-Content -LiteralPath 'agent_docs/decisions.md' -Tail 30; Get-Content -LiteralPath 'agent_docs/PHASE2_DISCUSSION_PLAN.md' -Tail 47; Get-Content -LiteralPath 'agent_docs/open_questions.md' -TotalCount 56; Get-Content -LiteralPath 'PROGRESS.md' -TotalCount 34; Get-Content -LiteralPath 'PROGRESS.md' -Tail 24
```

Actual result: exit 0. Read-only documentation/config/source/saved-manifest inspection, not a runtime test.

### length_evidence

```powershell
Get-Content -LiteralPath 'shared/dataset_index/manifests/manifest_v1.csv' -TotalCount 1; Select-String -LiteralPath 'configs/base.yaml','configs/data/full.yaml','configs/data/kaggle400.yaml' -Pattern 'max_frames|fps:|max_tokens|batch_size' | ForEach-Object { '{0}:{1}: {2}' -f $_.Filename,$_.LineNumber,$_.Line }; Get-Content -LiteralPath 'src/bdsl/models/train_gloss2motion.py' | Select-Object -Skip 78 -First 35; Get-Content -LiteralPath 'src/bdsl/models/gloss2motion.py' | Select-Object -Skip 65 -First 18
```

Actual result: exit 0. Read-only documentation/config/source/saved-manifest inspection, not a runtime test.

### requirements

```powershell
Get-Content -LiteralPath 'agent_docs/full_dataset_workflow_requirements.md' -TotalCount 22; Get-Content -LiteralPath 'agent_docs/test_log.md' -TotalCount 22; Get-Content -LiteralPath 'agent_docs/codebase_map.md' -TotalCount 12; Get-Content -LiteralPath 'dataset/initial_dataset/DATASET_WORK_LOG.md' -TotalCount 16
```

Actual result: exit 0. Read-only documentation/config/source/saved-manifest inspection, not a runtime test.

### duration_stats

```powershell
$ErrorActionPreference='Stop'; $rows=@(Import-Csv -LiteralPath 'shared/dataset_index/manifests/manifest_v1.csv'); function Duration-Summary($items){$d=@($items | ForEach-Object { [double]::Parse($_.duration_s,[Globalization.CultureInfo]::InvariantCulture) } | Sort-Object); $mid=[int][math]::Floor($d.Count/2); $median=if($d.Count%2){$d[$mid]}else{($d[$mid-1]+$d[$mid])/2}; [PSCustomObject]@{rows=$d.Count;min_s=$d[0];median_s=$median;max_s=$d[-1];over_20s=@($d | Where-Object {$_ -gt 20}).Count;over_24s=@($d | Where-Object {$_ -gt 24}).Count;over_30s=@($d | Where-Object {$_ -gt 30}).Count} }; $unique=@($rows | Group-Object sha256 | ForEach-Object { $_.Group[0] }); [PSCustomObject]@{evidence='MEASURED from saved manifest metadata; videos not re-probed';all_rows=(Duration-Summary $rows);unique_video_hashes=(Duration-Summary $unique);base_frame_cap=300;k400_frame_cap=360;feature_fps=15;actual_full_feature_counts='UNKNOWN'} | ConvertTo-Json -Depth 5
```

Actual result: exit 0. Saved-metadata duration aggregation succeeded; raw videos not opened/probed/hashed.

## Other tool outcomes

- One functions authoring call failed with SyntaxError: Unexpected token ':' before any nested
  tools executed; no file or dataset changed. Corrected batch executed successfully.
- Opened official PyTorch stable data/pad_sequence documentation; followed its redirects to the
  published documentation version. Find terms: sequence lengths, batch_sampler and longest.
  These are batching/padding references, not proof of compatibility, GPU fit or a new benchmark.
- URLs: https://docs.pytorch.org/docs/stable/data.html and
  https://docs.pytorch.org/docs/stable/generated/torch.nn.utils.rnn.pad_sequence.html.
  No package install, model/data download, local paper PDF read, upload or Git mutation.
- Documentation edits record ADR-0040 and propose complete-sequence length-aware batching versus
  truly aligned segmentation. Actual model sizes, duration guards, memory/time and sequence policy
  remain pending. No experimental result/registry row added; no final-test model use.

## Measured audit evidence

## Final documentation/scope readback

```powershell
$ErrorActionPreference='Stop'; foreach($p in @('agent_docs/decisions.md','agent_docs/PHASE2_DISCUSSION_PLAN.md','agent_docs/open_questions.md','agent_docs/current_task.md','PROGRESS.md','agent_docs/full_dataset_workflow_requirements.md')){$t=Get-Content -LiteralPath $p -Raw; if(-not $t.Contains('ADR-0040')){throw ('Missing avatar choice: '+$p)}}; $plan=Get-Content -LiteralPath 'agent_docs/PHASE2_DISCUSSION_PLAN.md' -Raw; foreach($p in @('47.731s','6.3515s','PROPOSED, not selected','No length/segmentation policy is selected')){if(-not $plan.Contains($p)){throw ('Missing sequence evidence/boundary: '+$p)}}; $registry=@(Import-Csv -LiteralPath 'work/registry.csv'); if($registry.Count -ne 0){throw 'Unexpected global experiment rows'}; $proposal06=@(Get-ChildItem -LiteralPath 'research/design_proposals' -Filter '06*' -File); if($proposal06.Count -ne 0){throw 'Unexpected proposal 06'}; [PSCustomObject]@{documentation='PASS';rendering='VRM avatar accepted';next_topic='complete sequences versus aligned segmentation';sequence_choice='PENDING';model_runtime='NOT_RUN';global_experiment_rows=$registry.Count;proposal06_files=$proposal06.Count} | ConvertTo-Json -Compress; git diff --name-only -- src configs tests web versions shared dataset/initial_dataset/FinalSheet2.xlsx; git diff --check
```

Actual result: exit 0; ADR-0040 references, duration evidence and pending sequence-choice boundary
present; registry zero experiment rows; proposal 06 absent; tracked implementation/shared/source-
workbook diff empty. git diff --check PASS with existing documentation LF-to-CRLF warnings.


- All saved rows: 5,010; duration min/median/max 1.300/6.3515/47.731s; >20/24/30s counts 24/10/2.
- Distinct stored video SHA pool: 3,456; min/median/max 1.300/6.654/47.731s; >20/24/30s 16/7/1.
- Existing 15fps grid; base cap 300 frames = 20s; k400 override 360 frames = 24s. Inference clamps,
  training batches pad to actual length. Historical cap hits and full feature frame counts UNKNOWN.
- About 716 frames for the longest duration is an ESTIMATE, not an actual extracted frame count.
- Aggregate corpus duration audit is not used to tune on final-test target lengths. All later
  model/length tuning must use train/validation only; sequence choice itself is not made here.
