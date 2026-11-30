# Kaggle Quota and Model Recommendation - Command Ledger

Date: 2026-11-28. Scope: Phase 2 inspection/discussion/tracking. No implementation or experiment.
Owner reports GPU quota 30h available of 30h; exact GPU/VRAM/throughput UNKNOWN. ADR-0038 records
this resource snapshot, not acceptance of the proposed model set. No model or dataset downloaded.

## Shell invocations

### 1. protocol

```powershell
Get-Content -LiteralPath 'agent_docs/session_protocol.md' -Raw
```

Actual result: exit 0. Read-only source/documentation/saved-metadata inspection; no model execution.

### 2. current

```powershell
Get-Content -LiteralPath 'agent_docs/current_task.md' -Tail 40
```

Actual result: exit 0. Read-only source/documentation/saved-metadata inspection; no model execution.

### 3. history

```powershell
Get-Content -LiteralPath 'agent_docs/changelog.md' -TotalCount 34
```

Actual result: exit 0. Read-only source/documentation/saved-metadata inspection; no model execution.

### 4. milestones

```powershell
Get-Content -LiteralPath 'agent_docs/milestone_log.md' -Tail 23
```

Actual result: exit 0. Read-only source/documentation/saved-metadata inspection; no model execution.

### 5. inventory

```powershell
Get-ChildItem -LiteralPath 'research/paper_analyses' -File | Select-Object Name; Get-ChildItem -LiteralPath 'src/bdsl/models' -File | Select-Object Name; Get-ChildItem -LiteralPath 'versions/k400/outputs/runs' -Directory | Select-Object Name; Get-Content -LiteralPath 'agent_docs/PHASE1_FIX_FIRST_2026-11-28.md' -TotalCount 45
```

Actual result: exit 0. Read-only source/documentation/saved-metadata inspection; no model execution.

### 6. current_docs

```powershell
Get-Content -LiteralPath 'agent_docs/decisions.md' -Tail 32; Get-Content -LiteralPath 'agent_docs/PHASE2_DISCUSSION_PLAN.md' -Tail 40; Get-Content -LiteralPath 'PROGRESS.md' -TotalCount 33; Get-Content -LiteralPath 'agent_docs/open_questions.md' -TotalCount 53; Select-String -LiteralPath 'agent_docs/open_questions.md' -Pattern '^### G3\.' -Context 0,18
```

Actual result: exit 0. Read-only source/documentation/saved-metadata inspection; no model execution.

### 7. model_source

```powershell
Get-Content -LiteralPath 'src/bdsl/models/gloss2motion.py' -TotalCount 210; Select-String -LiteralPath 'src/bdsl/train_gloss2motion.py' -Pattern 'cuda|device|epoch|best|velocity|time|Transformer|NAR' -Context 1,1 | Select-Object -First 60; Get-Content -LiteralPath 'configs/base.yaml' -TotalCount 55
```

Actual result: exit 0. Nonterminating Select-String error: src/bdsl/train_gloss2motion.py does not exist. Actual trainer is src/bdsl/models/train_gloss2motion.py, read later; other reads succeeded.

### 8. source_corrected

```powershell
Get-Content -LiteralPath 'src/bdsl/models/gloss2motion.py' -TotalCount 185; Get-ChildItem -LiteralPath 'configs/base' -File | Select-Object Name; Get-ChildItem -LiteralPath 'versions/k400/outputs/runs/gloss2motion_gloss_kaggle400_20261023T135437Z' -Recurse -File | Where-Object { $_.Name -in @('run.json','metrics.json','history.csv','metrics.csv') } | Select-Object FullName
```

Actual result: exit 0. Nonterminating directory error: configs/base does not exist. Correct configs/base.yaml read in timing_inspection; actual Model B and saved-run paths succeeded.

### 9. timing_inspection

```powershell
Get-Content -LiteralPath 'versions/k400/outputs/runs/gloss2motion_gloss_kaggle400_20261023T135437Z/run.json' -TotalCount 75; Get-Content -LiteralPath 'versions/k400/outputs/runs/gloss2motion_gloss_kaggle400_20261023T135437Z/metrics.json' -TotalCount 45; Select-String -LiteralPath 'src/bdsl/models/train_gloss2motion.py' -Pattern 'elapsed|perf_counter|time\.|device|cuda|epoch|seed' -Context 0,1 | Select-Object -First 42; Get-ChildItem -LiteralPath 'configs' -File | Select-Object Name; Get-Content -LiteralPath 'configs/base.yaml' -TotalCount 8
```

Actual result: exit 0. Read-only source/documentation/saved-metadata inspection; no model execution.

### 10. saved_timing_keys

```powershell
$r=Get-Content -LiteralPath 'versions/k400/outputs/runs/gloss2motion_gloss_kaggle400_20261023T135437Z/run.json' -Raw | ConvertFrom-Json; $r.PSObject.Properties | Select-Object Name; $m=Get-Content -LiteralPath 'versions/k400/outputs/runs/gloss2motion_gloss_kaggle400_20261023T135437Z/metrics.json' -Raw | ConvertFrom-Json; $m.PSObject.Properties | Select-Object Name; Get-ChildItem -LiteralPath 'versions/k400/outputs/runs/gloss2motion_gloss_kaggle400_20261023T135437Z' -Directory | Select-Object Name; Get-Content -LiteralPath 'agent_docs/full_dataset_workflow_requirements.md' -TotalCount 15; Get-Content -LiteralPath 'agent_docs/test_log.md' -TotalCount 26; Get-Content -LiteralPath 'agent_docs/codebase_map.md' -TotalCount 18
```

Actual result: exit 0. Read-only source/documentation/saved-metadata inspection; no model execution.

### 11. historical_training_seconds

```powershell
$metrics=Get-Content -LiteralPath 'versions/k400/outputs/runs/gloss2motion_gloss_kaggle400_20261023T135437Z/metrics.json' -Raw | ConvertFrom-Json; [PSCustomObject]@{source='saved k400 gloss Model B metrics.json';train_seconds=$metrics.train_seconds;model_b_seed_keys=@($metrics.model_b.PSObject.Properties.Name)} | ConvertTo-Json -Depth 4; Get-ChildItem -LiteralPath 'versions/k400/outputs/runs/gloss2motion_gloss_kaggle400_20261023T135437Z/seed42' -File | Select-Object Name
```

Actual result: exit 0. HISTORICAL MEASURED saved k400 Model B seed training counters: 98.7 / 87.3 / 77.9 seconds for seeds 42 / 43 / 44. Not notebook total, new timing, or full-data forecast.

## Web documentation inspection

No packages, checkpoints or datasets were installed/downloaded. Web pages were read through search;
no local paper PDF in research/papers/ was opened. Only primary sources support technical conclusions.

Search engine 2 queries:

- Progressive Transformers End-to-End Sign Language Production Saunders ECCV 2020 github counter pose
- BanglaBERT csebuetnlp official github pretrained discriminator encoder
- site.kaggle.com docs notebooks GPU quota session limit 30 hours

Search engine 1 verification queries after official pages had no readable direct text:

- site.kaggle.com/docs/efficient-gpu-usage "quota" "30"
- site.kaggle.com/docs/notebooks "12 hours"

Opened:

- https://github.com/BenSaunders27/ProgressiveTransformersSLP
- https://arxiv.org/abs/2004.14874 (opened again at the abstract section)
- https://github.com/csebuetnlp/banglabert
- https://www.kaggle.com/docs/efficient-gpu-usage
- https://www.kaggle.com/docs/notebooks
- https://docs.pytorch.org/tutorials/intermediate/seq2seq_translation_tutorial.html
- https://github.com/BenSaunders27/ProgressiveTransformersSLP/blob/master/requirements.txt
- https://huggingface.co/csebuetnlp/banglabert_small

Finds: Progressive repo Requirements/2020; BanglaBERT pretrained; PyTorch GRU/attention;
Progressive requirements torch==/tensorflow. Documentation snippets verified the relevant architecture
mechanics and historical dependency stack. Kaggle direct pages returned zero readable lines; official
notebook search retrieval supplied session-cap text. Non-primary search results were not relied on.
Current account quota itself is owner-reported, not independently verified by these public pages.

## Interpretation and limits

## Final documentation/scope readback

```powershell
$ErrorActionPreference='Stop'; foreach($p in @('agent_docs/decisions.md','agent_docs/PHASE2_DISCUSSION_PLAN.md','agent_docs/open_questions.md','agent_docs/current_task.md','PROGRESS.md')){$text=Get-Content -LiteralPath $p -Raw; if(-not $text.Contains('ADR-0038')){throw ('Missing quota reference: '+$p)}}; $plan=Get-Content -LiteralPath 'agent_docs/PHASE2_DISCUSSION_PLAN.md' -Raw; foreach($phrase in @('PROPOSED, not owner-selected','Neither option is accepted yet','18h','Exact GPU model/VRAM/throughput remains UNKNOWN')){if(-not $plan.Contains($phrase)){throw ('Missing proposal boundary: '+$phrase)}}; $registry=@(Import-Csv -LiteralPath 'work/registry.csv'); if($registry.Count -ne 0){throw 'Unexpected global experiment row'}; $proposal06=@(Get-ChildItem -LiteralPath 'research/design_proposals' -Filter '06*' -File); if($proposal06.Count -ne 0){throw 'Unexpected proposal 06'}; [PSCustomObject]@{documentation='PASS';quota='owner-reported 30h available of 30h';model_set='PROPOSED only';benchmark='NOT_RUN';global_experiment_rows=$registry.Count;proposal06_files=$proposal06.Count} | ConvertTo-Json -Compress; git diff --name-only -- src configs tests web versions shared dataset/initial_dataset/FinalSheet2.xlsx; git diff --check
```

Actual result: exit 0; ADR-0038 references, explicit model-proposal boundary and UNKNOWN accelerator
present; registry zero experiment rows, proposal 06 absent; tracked engine/config/test/viewer/version/
shared/source-workbook diff empty. git diff --check PASS with twelve existing line-ending warnings.


- PROPOSED: core three learned motion families (existing Model B, attention BiGRU, compact PT
  adaptation) versus four including frozen BanglaBERT-small. B0/B1 additional. Owner choice pending.
- Proposed quota caps are ESTIMATE allocations, not predictions or measured completion times.
- Existing source has CUDA/resume/masked position+velocity+duration losses, but new real-gloss/data/
  length/evaluation integration is not implemented. No inference or test score was computed.
- Saved k400 training metadata does not establish full-data runtime or quality. Exact GPU and full
  extraction/training/memory requirements remain UNKNOWN. No new experiment registry row.
