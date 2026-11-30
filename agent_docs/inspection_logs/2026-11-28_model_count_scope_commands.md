# Model-Count Scope Discussion - Command Ledger

Date: 2026-11-28. Scope: documentation/tracking only; no data/code/model operation.
Owner accepted the recommendation that the requested three/four learned motion models include
existing Model B, with B0/B1 additional (ADR-0036). Remaining architectures/count pending.
All shell command outcomes below are actual execution results; no model metrics were calculated.

## Final documentation verification

```powershell
$ErrorActionPreference='Stop'; $checks=@{ADR='agent_docs/decisions.md';Plan='agent_docs/PHASE2_DISCUSSION_PLAN.md';Progress='PROGRESS.md';Current='agent_docs/current_task.md';Questions='agent_docs/open_questions.md'}; foreach($k in $checks.Keys){$text=Get-Content -LiteralPath $checks[$k] -Raw; if(-not $text.Contains('ADR-0036')){throw ('Missing scope reference: '+$k)}}; $registry=@(Import-Csv -LiteralPath 'work/registry.csv'); if($registry.Count -ne 0){throw 'Unexpected global experiment row'}; [PSCustomObject]@{documentation='PASS';scope='Model B included; B0/B1 additional';architecture_choice='PENDING';deadline='UNKNOWN';global_experiment_rows=$registry.Count} | ConvertTo-Json -Compress; git diff --check
```

Actual result: exit 0; ADR-0036 reference present in decision/plan/progress/current/questions;
registry has zero model-experiment rows. git diff --check passes with twelve existing LF-to-CRLF
warnings. No training/test model score or execution-time benchmark is claimed.


## Invocation 1: protocol

```powershell
Get-Content -LiteralPath 'agent_docs/session_protocol.md' -Raw
```

Result: exit 0; read-only documentation inspection.

## Invocation 2: current

```powershell
Get-Content -LiteralPath 'agent_docs/current_task.md' -Tail 55
```

Result: exit 0; read-only documentation inspection.

## Invocation 3: history

```powershell
Get-Content -LiteralPath 'agent_docs/changelog.md' -TotalCount 42
```

Result: exit 0; read-only documentation inspection.

## Invocation 4: milestones

```powershell
Get-Content -LiteralPath 'agent_docs/milestone_log.md' -Tail 35
```

Result: exit 0; read-only documentation inspection.

## Invocation 5: Relevant decision, questions and discussion plan

```powershell
Get-Content -LiteralPath 'agent_docs/decisions.md' -Tail 50; Get-Content -LiteralPath 'agent_docs/open_questions.md' -TotalCount 54; Get-Content -LiteralPath 'agent_docs/PHASE2_DISCUSSION_PLAN.md' -Tail 48
```

Result: exit 0; read-only documentation inspection.

## Invocation 6: Progress, requirements and deadline history

```powershell
Get-Content -LiteralPath 'PROGRESS.md' -TotalCount 47; Get-Content -LiteralPath 'PROGRESS.md' -Tail 29; Get-Content -LiteralPath 'agent_docs/full_dataset_workflow_requirements.md' -TotalCount 17; Get-Content -LiteralPath 'agent_docs/test_log.md' -TotalCount 22; Select-String -LiteralPath 'agent_docs/open_questions.md' -Pattern 'G6\.' -Context 0,6
```

Result: exit 0; read-only documentation inspection.
