# Phase 1 Inspection Command Ledger

Date: 2026-11-28. Workspace: D:/sign_avatar_cse498r. Shell: PowerShell.
Owner authorisation: "Phase 1 go" - assessment only.
No Python/pytest/extraction/inference/training/install/download/upload/commit/push command was run.
Reading a source or Markdown file did not execute commands contained in it.
MEASURED evidence here is source/config/saved-artifact inspection, not a new runtime test.
Long output captures were sometimes truncated; focused follow-ups supplied the relevant code.
No raw dataset/workbook/video was reopened in this phase; Phase 0 dataset measurements are cited as such.

## Inspection invocation 1: protocol

Exact script:

```powershell
Get-Content -LiteralPath agent_docs/session_protocol.md -Encoding UTF8
```

Observed process exit code: 0. Actual result: Read session protocol. Current owner Phase 1 approval supersedes the old start-prompt stop and Phase 0-only handoff.

## Inspection invocation 2: current

Exact script:

```powershell
Get-Content -LiteralPath agent_docs/current_task.md -Encoding UTF8 -Tail 31
```

Observed process exit code: 0. Actual result: Read Phase 0 handoff before assessment. No runtime command was run.

## Inspection invocation 3: history

Exact script:

```powershell
Get-Content -LiteralPath agent_docs/changelog.md -Encoding UTF8 -TotalCount 42
```

Observed process exit code: 0. Actual result: Read newest session entries; Phase 0 findings and approved ADR-0032/0033/0034 were current.

## Inspection invocation 4: milestones

Exact script:

```powershell
Get-Content -LiteralPath agent_docs/milestone_log.md -Encoding UTF8 -Tail 22
```

Observed process exit code: 0. Actual result: Read milestone supplements; research roadmap Phase 4 remains distinct from the new Phase 1 assessment.

## Inspection invocation 5: scope_status

Exact script:

```powershell
Get-Content -LiteralPath AGENTS.md -Encoding UTF8 -TotalCount 30; Get-Content -LiteralPath CLAUDE.md -Encoding UTF8 -TotalCount 30; Get-Content -LiteralPath PROGRESS.md -Encoding UTF8; Get-Content -LiteralPath agent_docs/full_dataset_workflow_requirements.md -Encoding UTF8; git status --short; git config --get core.autocrlf; Test-Path -LiteralPath .gitattributes
```

Observed process exit code: 0. Actual result: Read current AGENTS/CLAUDE amendments, PROGRESS and workflow requirements. Read-only git status showed existing documentation edits; core.autocrlf=true; .gitattributes absent.

## Inspection invocation 6: label_length_code

Exact script:

```powershell
Select-String -Path src/bdsl/cli.py,src/bdsl/models/train_gloss2motion.py,src/bdsl/models/train_text2gloss.py,src/bdsl/models/gloss2motion.py,src/bdsl/provenance.py,src/bdsl/features/normalize.py -Pattern '^def |max_frames|max_tokens|lengths|truncate|clip\(|min\(|usable_for_training|Only --data|choices=|result_run_policy|DirtyCode|reviewed|not_for_paper' | Select-Object Path,LineNumber,Line; Get-Content -LiteralPath src/bdsl/models/train_gloss2motion.py -Encoding UTF8 -TotalCount 180; Get-Content -LiteralPath configs/base.yaml -Encoding UTF8 | Select-Object -Last 115
```

Observed process exit code: 0. Actual result: Static search/read inspected existing labels, training batches, loss monitor and base config. Tool capture truncated; focused reads followed. Source showed true-length training, G0 tokenization, unsafe B1 empty-pool fallback and position-only validation monitor.

## Inspection invocation 7: precise_code

Exact script:

```powershell
Get-Content -LiteralPath src/bdsl/models/gloss2motion.py -Encoding UTF8 | Select-Object -Skip 44 -First 65; Get-Content -LiteralPath src/bdsl/provenance.py -Encoding UTF8 | Select-Object -Skip 60 -First 16; Get-Content -LiteralPath src/bdsl/models/train_text2gloss.py -Encoding UTF8 | Select-Object -Skip 56 -First 25; Get-Content -LiteralPath src/bdsl/cli.py -Encoding UTF8 | Select-Object -Skip 195 -First 13; Get-Content -LiteralPath src/bdsl/cli.py -Encoding UTF8 | Select-Object -Skip 670 -First 24; Get-Content -LiteralPath versions/k400/KAGGLE_WORKFLOW.md -Encoding UTF8 -TotalCount 74; Get-Content -LiteralPath versions/k400/src/k400/setup.py -Encoding UTF8 -TotalCount 110; Get-Content -LiteralPath versions/k400/src/k400/package.py -Encoding UTF8 -TotalCount 70
```

Observed process exit code: 0. Actual result: Focused reads inspected generated-length clamp, dirty-code refusal, Model A reference modes, pilot/full CLI mismatch, old Kaggle guide/setup/package. Long tool capture truncated; targeted finish/package line reads followed. No imported module or quoted doc command was executed.

## Inspection invocation 8: evidence_edges

Exact script:

```powershell
Select-String -Path src/bdsl/models/train_gloss2motion.py,src/bdsl/eval/kaggle400_eval.py,src/bdsl/data/kaggle400.py,src/bdsl/avatar/demo.py,versions/k400/src/k400/setup.py,versions/k400/src/k400/package.py -Pattern 'b1_pool|link_group|sha256|TRAINING_SPLITS|write_hashes|OUTPUT_HASHES|finish\(|git archive|feature_path|_registry' -Context 1,1 | Select-Object -First 57; Get-Content -LiteralPath versions/k400/outputs/RUN1_NOTES.md -Encoding UTF8 -Tail 54; Get-Content -LiteralPath src/bdsl/avatar/export.py -Encoding UTF8 | Select-Object -Skip 100 -First 17; Get-Content -LiteralPath src/bdsl/models/baselines.py -Encoding UTF8 -Tail 13
```

Observed process exit code: 0. Actual result: Source matches and saved RUN1_NOTES confirmed baseline callers, final-test history, state hash issue and mp4v exporter; B1 uses Jaccard. Some capture truncated; focused source reads followed.

## Inspection invocation 9: targeted_refs

Exact script:

```powershell
$taskPatterns = @(@{File='src/bdsl/models/train_gloss2motion.py';Pattern='def input_tokens|def b1_pool|def _val_loss|def _batch|append_registry'},@{File='src/bdsl/provenance.py';Pattern='REGISTRY_COLUMNS|def result_run_policy|def append_registry'},@{File='src/bdsl/models/gloss2motion.py';Pattern='max_tokens|def generate|clamp\(2|def masked_loss'},@{File='src/bdsl/cli.py';Pattern='def cmd_extract|def cmd_train_text2gloss|def cmd_train_gloss2motion|def _k400_setup|choices=\["pilot50"'},@{File='versions/k400/src/k400/setup.py';Pattern='def finish|write_hashes|OUTPUT_HASHES|finished|STATE.json'},@{File='versions/k400/src/k400/package.py';Pattern='def |archive|raw|videos|git|CODE_VERSION|allow'},@{File='src/bdsl/avatar/demo.py';Pattern='def run_demo|gloss_auto|b1_pool'},@{File='src/bdsl/avatar/export.py';Pattern='def skeleton_video|mp4v'},@{File='src/bdsl/eval/kaggle400_eval.py';Pattern='def _b1|def .*baseline|def evaluate|def freeze|if not pool|related'}); foreach ($taskPattern in $taskPatterns) { Select-String -LiteralPath $taskPattern.File -Pattern $taskPattern.Pattern | ForEach-Object { '{0}:{1}: {2}' -f $taskPattern.File,$_.LineNumber,$_.Line.Trim() } }; Get-Content -LiteralPath versions/k400/src/k400/setup.py -Encoding UTF8 -Tail 68; Get-Content -LiteralPath versions/k400/src/k400/package.py -Encoding UTF8 -TotalCount 48; Get-Content -LiteralPath src/bdsl/eval/kaggle400_eval.py -Encoding UTF8 | Select-Object -Skip 165 -First 61
```

Observed process exit code: 0. Actual result: Read precise function/line references. Setup.finish writes hashes then appends finished state. Old package explicitly forbids .npz and supports scoped raw videos. B1 fallback source and inference/token cap sites were inspected. Output capture had minor truncation; relevant finish/package bodies were visible.

## Inspection invocation 10: saved_provenance

Exact script:

```powershell
$taskRunNames=@('gloss2motion_gloss_kaggle400_20261023T135437Z','gloss2motion_text_kaggle400_20261023T141059Z','G0REF_text2gloss_kaggle400_20261023T142908Z'); foreach($taskRunName in $taskRunNames) { $taskMeta=Get-Content -LiteralPath (Join-Path ('versions/k400/outputs/runs/'+$taskRunName) 'run.json') -Raw -Encoding UTF8 | ConvertFrom-Json; [PSCustomObject]@{Run=$taskRunName;Code=$taskMeta.code;Device=$taskMeta.device;Seeds=$taskMeta.seeds} | ConvertTo-Json -Depth 3 -Compress }; Get-Content -LiteralPath configs/data/kaggle400.yaml -Encoding UTF8 -Tail 7; Get-Content -LiteralPath agent_docs/open_questions.md -Encoding UTF8 -TotalCount 38; Select-String -LiteralPath versions/k400/outputs/RUN1_NOTES.md -Pattern 'velocity|energy|coverage|STATE|pip|lock|mp4v' | ForEach-Object { '{0}: {1}' -f $_.LineNumber,$_.Line }; Get-Content -LiteralPath work/registry.csv -Encoding UTF8
```

Observed process exit code: 0. Actual result: Rechecked three main saved k400 run.json files: dirty=false, cuda:0, seeds 42/43/44, clean package commit 933e9032ac3a3664e447c4e658a335f0ed621ffa. Read k400 cap 360, current open questions, known run issues and header-only global registry.

## Inspection invocation 11: full_current_for_update

Exact script:

```powershell
Get-Content -LiteralPath agent_docs/current_task.md -Raw -Encoding UTF8
```

Observed process exit code: 0. Actual result: Read full current_task text for the intended handoff update. Subsequent whole-file apply_patch failed to match historical text; targeted ASCII-context update succeeded instead. No data or implementation file was touched.

## Documentation operations and observed write failure

Created PHASE1_FIX_FIRST_2026-11-28.md using apply_patch: assessment with thirteen proposed fixes,
evidence/impact/corrections and ESTIMATE/UNKNOWN effort. This is not proposal 06.
A batch beginning with whole-current_task replacement failed on historical-text matching.
No implementation edits were involved. Reapplied as targeted English/ASCII-context handoff updates;
the corrected apply_patch call succeeded. Current task history was retained.

Updated PROGRESS/current_task/changelog/test_log/open_questions/codebase_map/milestone_log,
workflow active-stage text and README. No new design ADR or registry experiment was added.
Final readback/scope verification is recorded after execution below.

## Verification invocation 12: scope/readback and temporary line-ending override

Exact script:

```powershell
$taskAssessmentPath='agent_docs/PHASE1_FIX_FIRST_2026-11-28.md'
$taskAssessment=Get-Content -LiteralPath $taskAssessmentPath -Raw -Encoding UTF8
$taskProgress=Get-Content -LiteralPath PROGRESS.md -Raw -Encoding UTF8
$taskCurrent=Get-Content -LiteralPath agent_docs/current_task.md -Raw -Encoding UTF8
$taskLedger=Get-Content -LiteralPath agent_docs/inspection_logs/2026-11-28_phase1_commands.md -Raw -Encoding UTF8
$taskChanged=@(git -c core.autocrlf=false diff --name-only)
git -c core.autocrlf=false diff --check
$taskDiffCheckExit=$LASTEXITCODE
[PSCustomObject]@{
    AssessmentExists=(Test-Path -LiteralPath $taskAssessmentPath)
    FixSections=@([regex]::Matches($taskAssessment,'(?m)^### F[0-9]{2} -')).Count
    EstimateLabelPresent=$taskAssessment.Contains('ESTIMATE engineering effort')
    UnknownHistoricalB1Impact=$taskAssessment.Contains('whether this branch affected any historical score')
    ProgressAwaitingPhase2=$taskProgress.Contains('awaiting Phase 2 approval')
    CurrentHasPhase1Handoff=$taskCurrent.Contains('Phase 1 complete; await Phase 2 approval')
    LoggedInspectionInvocations=@([regex]::Matches($taskLedger,'(?m)^## Inspection invocation ')).Count
    Proposal06Files=@(Get-ChildItem -LiteralPath research/design_proposals -Filter '06*.md' -File).Count
    GlobalRegistryRows=@(Import-Csv -LiteralPath work/registry.csv).Count
    ExistingRegistryRows=@(Import-Csv -LiteralPath versions/k400/outputs/registry.csv).Count
    UnexpectedTrackedImplementationEdits=@($taskChanged | Where-Object { $_ -match '(^src/|^configs/|^tests/|^web/|\.ipynb$|\.xlsx$|\.csv$|\.pt$|\.npz$|^\.gitignore$)' })
    DiffCheckExit=$taskDiffCheckExit
    AssessmentLedgerLinkExists=(Test-Path -LiteralPath agent_docs/inspection_logs/2026-11-28_phase1_commands.md)
} | ConvertTo-Json -Depth 3
git check-ignore -- work/registry.csv
Get-Content -LiteralPath agent_docs/current_task.md -Encoding UTF8 -Tail 24
Get-Content -LiteralPath agent_docs/changelog.md -Encoding UTF8 -TotalCount 32
if($taskDiffCheckExit -ne 0) { throw 'Documentation whitespace check failed.' }
```

Observed process exit code: 1. Actual result: assessment exists with thirteen
fix sections; estimates/UNKNOWN labels and historical B1 uncertainty present; progress/handoff await
Phase 2; eleven inspection invocations recorded; no proposal 06; global registry zero rows, old k400
registry ten rows; no tracked implementation edits; ledger link exists.
Whitespace check FAILED (Git exit 2; script exit 1): per-command core.autocrlf=false exposed existing
CRLF line endings as trailing whitespace. No persistent Git configuration was changed. The failed
check was not accepted as a pass and no mass renormalization was attempted.

## Verification invocation 13: normal repository whitespace check

Exact script:

```powershell
$taskDefaultDiffOutput=@(git diff --check 2>&1)
$taskDefaultDiffExit=$LASTEXITCODE
$taskNewDocPaths=@('agent_docs/PHASE1_FIX_FIRST_2026-11-28.md','agent_docs/inspection_logs/2026-11-28_phase1_commands.md')
$taskNewDocWhitespace=@(Select-String -LiteralPath $taskNewDocPaths -Pattern '[ \t]+$')
[PSCustomObject]@{
    DefaultRepoDiffCheckExit=$taskDefaultDiffExit
    WarningLines=@($taskDefaultDiffOutput | Where-Object { $_.ToString() -match '^warning:' }).Count
    NewDocumentTrailingWhitespaceMatches=$taskNewDocWhitespace.Count
    RequiredFilesExist=@($taskNewDocPaths | Where-Object { -not (Test-Path -LiteralPath $_) }).Count -eq 0
    Note='Previous temporary core.autocrlf=false override exposed CRLF as trailing whitespace. Existing repository configuration is unchanged.'
} | ConvertTo-Json
if($taskDefaultDiffExit -ne 0 -or $taskNewDocWhitespace.Count -ne 0) { throw 'Whitespace verification failed.' }
```

Observed process exit code: 0. Actual result: default git diff --check exit 0;
twelve existing line-ending warning lines; zero trailing-whitespace matches in the two new assessment/
ledger documents; both files exist. This corrected the verification invocation, not the underlying
open line-ending portability issue F03. No code, dependency, data, test set or Git history was changed.
