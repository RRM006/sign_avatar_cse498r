# Model Family Selection and Rendering Discussion - Command Ledger

Date: 2026-11-28. Owner accepted Recommended/A; ADR-0039 records the three learned motion
families. This step is documentation/discussion only; no implementation, model/video runtime or
experiment. No source data, checkpoints, feature files or model results changed.

## Shell reads

### protocol

```powershell
Get-Content -LiteralPath 'agent_docs/session_protocol.md' -Raw
```

Actual result: exit 0. Read-only inspection; no model/render test.

### current

```powershell
Get-Content -LiteralPath 'agent_docs/current_task.md' -Tail 42
```

Actual result: exit 0. Read-only inspection; no model/render test.

### history

```powershell
Get-Content -LiteralPath 'agent_docs/changelog.md' -TotalCount 34
```

Actual result: exit 0. Read-only inspection; no model/render test.

### milestones

```powershell
Get-Content -LiteralPath 'agent_docs/milestone_log.md' -Tail 22
```

Actual result: exit 0. Read-only inspection; no model/render test.

### decisions_plan

```powershell
Get-Content -LiteralPath 'agent_docs/decisions.md' -Tail 26; Get-Content -LiteralPath 'agent_docs/PHASE2_DISCUSSION_PLAN.md' -Tail 112; Get-Content -LiteralPath 'agent_docs/open_questions.md' -TotalCount 56
```

Actual result: exit 0. Read-only inspection; no model/render test.

### tracking

```powershell
Get-Content -LiteralPath 'PROGRESS.md' -TotalCount 34; Get-Content -LiteralPath 'PROGRESS.md' -Tail 25; Get-Content -LiteralPath 'agent_docs/full_dataset_workflow_requirements.md' -TotalCount 18; Get-Content -LiteralPath 'agent_docs/test_log.md' -TotalCount 23; Get-Content -LiteralPath 'agent_docs/codebase_map.md' -TotalCount 15
```

Actual result: exit 0. Read-only inspection; no model/render test.

### viewer

```powershell
Get-ChildItem -LiteralPath 'web/avatar_viewer' -File | Select-Object Name; Select-String -LiteralPath 'web/avatar_viewer/viewer.js' -Pattern 'VRMLoaderPlugin|MediaRecorder|video/webm|PerspectiveCamera|WebGLRenderer|startRecording|animate|OrbitControls|motion_model' -Context 1,2 | Select-Object -First 30; Get-ChildItem -LiteralPath 'src/bdsl/avatar' -File | Select-Object Name
```

Actual result: exit 0. Initial mixed-object formatting obscured match lines; direct source read and explicit line output followed.

### viewer_details

```powershell
Get-Content -LiteralPath 'web/avatar_viewer/viewer.js' -TotalCount 95; Get-Content -LiteralPath 'web/avatar_viewer/index.html' -TotalCount 42; Select-String -LiteralPath 'src/bdsl/avatar/export.py' -Pattern 'VideoWriter|mp4v|fps|render|skeleton' -Context 0,1 | Select-Object -First 18
```

Actual result: exit 0. Read-only inspection; no model/render test.

### viewer_lines

```powershell
Select-String -LiteralPath 'web/avatar_viewer/viewer.js' -Pattern 'VRMLoaderPlugin|MediaRecorder|video/webm|PerspectiveCamera|WebGLRenderer|motion_modelB' | ForEach-Object { '{0}: {1}' -f $_.LineNumber,$_.Line }
```

Actual result: exit 0. Read-only inspection; no model/render test.

### patch_recovery

```powershell
Select-String -LiteralPath 'agent_docs/decisions.md' -Pattern 'Latest owner amendments|^## ADR-0039' | ForEach-Object { $_.Line }; Get-Content -LiteralPath 'agent_docs/PHASE2_DISCUSSION_PLAN.md' | Select-Object -Skip 115 -First 24
```

Actual result: exit 0. Confirmed failed patch left decision/plan unchanged; targeted corrected patch applied later.

### active_readback

```powershell
Select-String -LiteralPath 'agent_docs/full_dataset_workflow_requirements.md','agent_docs/PHASE2_DISCUSSION_PLAN.md' -Pattern 'not selected|not selected architectures|not selected architectures|not a plan|not selected|not decisions|not selected architectures|not selected|not selected' | ForEach-Object { '{0}:{1}: {2}' -f $_.Filename,$_.LineNumber,$_.Line }; Get-Content -LiteralPath 'agent_docs/constitution.md' -TotalCount 25; Get-Content -LiteralPath 'README.md' -TotalCount 9; Get-Content -LiteralPath 'agent_docs/full_dataset_workflow_requirements.md' | Select-Object -Skip 53 -First 26
```

Actual result: exit 0. Read-only inspection; no model/render test.

## Non-shell tool outcomes

## Final documentation/scope verification

```powershell
$ErrorActionPreference='Stop'; foreach($p in @('agent_docs/decisions.md','agent_docs/PHASE2_DISCUSSION_PLAN.md','agent_docs/open_questions.md','agent_docs/current_task.md','PROGRESS.md','agent_docs/full_dataset_workflow_requirements.md')){$t=Get-Content -LiteralPath $p -Raw; if(-not $t.Contains('ADR-0039')){throw ('Missing selection reference: '+$p)}}; $plan=Get-Content -LiteralPath 'agent_docs/PHASE2_DISCUSSION_PLAN.md' -Raw; if($plan.Contains('Neither option is accepted yet')){throw 'Stale pending model-choice text'}; $registry=@(Import-Csv -LiteralPath 'work/registry.csv'); if($registry.Count -ne 0){throw 'Unexpected model experiment rows'}; $proposal06=@(Get-ChildItem -LiteralPath 'research/design_proposals' -Filter '06*' -File); if($proposal06.Count -ne 0){throw 'Unexpected proposal 06'}; [PSCustomObject]@{documentation='PASS';selection='Model B + attention BiGRU + compact PT adaptation';baselines='B0/B1 additional';rendering='discussion pending; avatar scope retained';model_runtime='NOT_RUN';global_experiment_rows=$registry.Count;proposal06_files=$proposal06.Count} | ConvertTo-Json -Compress; git diff --name-only -- src configs tests web versions shared dataset/initial_dataset/FinalSheet2.xlsx; git diff --check
```

Actual result: exit 0; selection references present, obsolete pending model-choice marker absent,
registry zero experiment rows and proposal 06 absent. Tracked implementation/source-workbook diff
empty. git diff --check PASS with twelve existing/current documentation LF-to-CRLF warnings.


- Initial apply_patch failed on a wrapped Phase 2 text anchor. No partial mutation was found in
  readback. Corrected targeted patch succeeded; no model/data artifact was affected.
- Opened official VRM format https://vrm.dev/en/vrm/gltf/format/ and official AnimateDiff repository
  https://github.com/guoyww/AnimateDiff. Find patterns Requirements, Download and GPU on the latter:
  first returned README/setup/limitations text; the latter two exact-case finds had no matches.
- Sources support VRM as an avatar format and AnimateDiff as a separate model/checkpoint pipeline.
  Additional project cost and sign-fidelity risk are engineering inferences, not measured findings.
  No model weights downloaded or third-party service contacted with project data.
- Current viewer source loads VRM, renders Model B/B1 and records canvas WebM. Skeleton exporter
  uses mp4v. No current rendering runtime or multi-model real-reference composite was executed.
- Updated selected model-family status and next rendering question. Avatar scope stays accepted;
  a generated-human scope change is not assumed. Public/derived-only Kaggle rules retained.
