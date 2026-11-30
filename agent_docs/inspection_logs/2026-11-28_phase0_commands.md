# Phase 0 Inspection Command Ledger

Date: 2026-11-28. Workspace: D:/sign_avatar_cse498r. Shell: PowerShell.
Scope: source/docs/saved-artifact inspection and requested documentation/tracking amendments.
No Python, pytest, model inference, extraction, training, dependency installation, download, upload,
commit, push or final-test rerun was executed. Embedded commands inside read documents were not run.
All findings are MEASURED inspection/saved-artifact evidence unless explicitly owner-confirmed or UNKNOWN.
Exit code 0 alone is not a proof of success: nonterminating PowerShell errors below are retained.
Long captures that were truncated are labelled; missing relevant sections received focused follow-up reads.

## Inspection invocation 1: session_memory

Exact script:

```powershell
Get-Content -LiteralPath agent_docs/session_protocol.md -Encoding UTF8; Get-Content -LiteralPath agent_docs/current_task.md -Encoding UTF8 -Tail 55; Get-Content -LiteralPath agent_docs/changelog.md -Encoding UTF8 -TotalCount 48; Get-Content -LiteralPath agent_docs/milestone_log.md -Encoding UTF8 -Tail 38
```

Observed process exit code: 0. Actual result: Read current session protocol, last active handoffs, newest history and milestone supplements. Latest pre-request handoff was post-cleanup owner pytest; no runtime test ran.

## Inspection invocation 2: repository_inventory

Exact script:

```powershell
Get-ChildItem -Path . -Filter AGENTS.md -Recurse -File | Where-Object { $_.FullName -notmatch '\\(\.git|\.venv|SIGN_LANGUAGE_DATA)\\' } | Select-Object -ExpandProperty FullName; git status --short; git log -4 --oneline; git config --get core.autocrlf; Get-ChildItem -LiteralPath . -Name
```

Observed process exit code: 0. Actual result: Only root AGENTS.md discovered. Existing working changes: current_task/changelog and untracked AGENTS.md. HEAD 2c20c42, prior layout commit bf24f6f; core.autocrlf=true. Read-only Git inspection.

## Inspection invocation 3: initial_rules_decisions_constitution

Exact script:

```powershell
Get-Content -LiteralPath CLAUDE.md -Encoding UTF8; Get-Content -LiteralPath agent_docs/decisions.md -Encoding UTF8 -Tail 200; Get-Content -LiteralPath agent_docs/constitution.md -Encoding UTF8
```

Observed process exit code: 0. Actual result: Read rules, newer ADRs and constitution. ADR numbering already extends through 0031; 0028/0030 include historical proposals. Initial combined output was truncated; focused reads followed.

## Inspection invocation 4: initial_map_dataset_questions

Exact script:

```powershell
Get-Content -LiteralPath agent_docs/codebase_map.md -Encoding UTF8; Get-Content -LiteralPath dataset/README.md -Encoding UTF8; Get-ChildItem -LiteralPath research/design_proposals -Name; Get-ChildItem -LiteralPath research/reports -Name; Select-String -LiteralPath agent_docs/open_questions.md -Pattern '^#{1,4} '
```

Observed process exit code: 0. Actual result: Read historical/current codebase map and dataset facts, listed proposals/reports and open-question headings. No proposal 06 existed; no paper PDF was opened.

## Inspection invocation 5: decisions

Exact script:

```powershell
Get-Content -LiteralPath agent_docs/decisions.md -Encoding UTF8
```

Observed process exit code: 0. Actual result: Read ADR record; historical policies and statuses inspected, no decision changed by this command.

## Inspection invocation 6: proposal03

Exact script:

```powershell
Get-Content -LiteralPath research/design_proposals/03_Stage1_Audit_and_Design_Plan_2026-10-21.md -Encoding UTF8
```

Observed process exit code: 0. Actual result: Read historical proposal 03; its no-code/no-features state is a past snapshot, superseded by later implementation.

## Inspection invocation 7: source_inventory

Exact script:

```powershell
Get-ChildItem -LiteralPath src/bdsl/models -Name; Get-ChildItem -LiteralPath src/bdsl/data -Name; Get-Content -LiteralPath pyproject.toml -Encoding UTF8; Get-Content -LiteralPath configs/data/full.yaml -Encoding UTF8; Get-Content -LiteralPath configs/data/pilot50.yaml -Encoding UTF8; Get-Content -LiteralPath configs/data/kaggle400.yaml -Encoding UTF8; Get-Content -LiteralPath .gitignore -Encoding UTF8
```

Observed process exit code: 0. Actual result: Read existing model/data inventory, dependency pins, full/pilot/kaggle400 configs and ignore rules. Trainers include A-GRU/NAR and baselines; work/ ignored.

## Inspection invocation 8: decisions_tail

Exact script:

```powershell
Get-Content -LiteralPath agent_docs/decisions.md -Encoding UTF8 | Select-Object -Skip 270; Get-Content -LiteralPath agent_docs/constitution.md -Encoding UTF8
```

Observed process exit code: 0. Actual result: Read ADR-0020 through 0031 and constitution; confirmed next unused ADR is 0032.

## Inspection invocation 9: proposal04

Exact script:

```powershell
Get-Content -LiteralPath research/design_proposals/04_Phase1_Design_Review_2026-10-22.md -Encoding UTF8
```

Observed process exit code: 0. Actual result: Read approved-in-principle design rationale. Tool capture truncated part of the long source; a focused middle-section read followed.

## Inspection invocation 10: schema_preread

Exact script:

```powershell
Get-Content -LiteralPath dataset/initial_dataset/README.md -Encoding UTF8; Get-Content -LiteralPath dataset/initial_dataset/DATASET_WORK_LOG.md -Encoding UTF8 -Tail 35; Get-ChildItem -LiteralPath shared/dataset_index -Recurse -File | Select-Object FullName,Length; Get-Content -LiteralPath versions/k400/outputs/RESULTS_SUMMARY.md -Encoding UTF8; Get-Content -LiteralPath versions/k400/outputs/RUN1_NOTES.md -Encoding UTF8 -TotalCount 100
```

Observed process exit code: 0. Actual result: Read dataset handling instructions/work-log tail, index inventory and saved k400 summary/notes. Combined tool output truncated; key provenance/metrics were checked by focused reads later.

## Inspection invocation 11: code_guards

Exact script:

```powershell
Select-String -Path src/bdsl/cli.py,src/bdsl/models/*.py,src/bdsl/data/manifest.py,src/bdsl/text/*.py,src/bdsl/features/normalize.py,src/bdsl/avatar/*.py,src/bdsl/eval/*.py -Pattern 'choices=|dirty|not_for_paper|allow_test_data|reviewed|FinalSheet|read_excel|208|max_frames|cuda|device|registry|G0REF|FINAL_TEST_LOCK|mp4v|semantic|labse|bert|Gradio|Streamlit' -Context 1,1
```

Observed process exit code: 0. Actual result: Static source search found existing CUDA, review/dirty guards, 208-value motion, pilot/k400 CLI choices, test lock and mp4v export. Output truncated due match volume; targeted source reads followed.

## Inspection invocation 12: proposal05a

Exact script:

```powershell
Get-Content -LiteralPath research/design_proposals/05_FULL_DATASET_EXECUTION_PLAN.md -Encoding UTF8 -TotalCount 255
```

Observed process exit code: 0. Actual result: Read proposal 05 lines 1-255, including its historical starting point and phase/approval structure. No command quoted inside the plan was run.

## Inspection invocation 13: proposal05b

Exact script:

```powershell
Get-Content -LiteralPath research/design_proposals/05_FULL_DATASET_EXECUTION_PLAN.md -Encoding UTF8 | Select-Object -Skip 255 -First 420
```

Observed process exit code: 0. Actual result: Read proposal 05 lines 256-675, including setup/data/splits/full-extraction proposals. No quoted command was run.

## Inspection invocation 14: proposal05c

Exact script:

```powershell
Get-Content -LiteralPath research/design_proposals/05_FULL_DATASET_EXECUTION_PLAN.md -Encoding UTF8 | Select-Object -Skip 675
```

Observed process exit code: 0. Actual result: Read remainder of proposal 05, including annotation, Kaggle, models, evaluation/release and appendices. No quoted command was run.

## Inspection invocation 15: pilot_report

Exact script:

```powershell
Get-Content -LiteralPath research/reports/PILOT_TEST_VERSION_COMPLETE_REPORT.md -Encoding UTF8
```

Observed process exit code: 0. Actual result: Read historical complete pilot report. Its all-dirty/no-CUDA/no-Kaggle claims refer to the 2026-10-22 pilot, not later k400.

## Inspection invocation 16: sheet_measurement

Exact script:

```powershell
$taskSheetPath = Join-Path (Get-Location) 'dataset/initial_dataset/FinalSheet2.xlsx'
$taskSheetBefore = (Get-FileHash -LiteralPath $taskSheetPath -Algorithm SHA256).Hash
$taskZip = [IO.Compression.ZipFile]::OpenRead($taskSheetPath)
try {
    $taskReadXml = {
        param($entryName)
        $taskEntry = $taskZip.GetEntry($entryName)
        if ($null -eq $taskEntry) { return $null }
        $taskReader = [IO.StreamReader]::new($taskEntry.Open())
        try { [xml]$taskReader.ReadToEnd() } finally { $taskReader.Dispose() }
    }
    $taskStringsXml = & $taskReadXml 'xl/sharedStrings.xml'
    $taskStrings = @($taskStringsXml.sst.si | ForEach-Object { $_.InnerText })
    $taskSheetXml = & $taskReadXml 'xl/worksheets/sheet1.xml'
    $taskRows = @($taskSheetXml.worksheet.sheetData.row)
    $taskCellValue = {
        param($cell)
        if ($cell.t -eq 's') { return $taskStrings[[int]$cell.v] }
        if ($cell.t -eq 'inlineStr') { return $cell.is.InnerText }
        return [string]$cell.v
    }
    $taskHeaders = @($taskRows[0].c | ForEach-Object { [PSCustomObject]@{Cell=$_.r;Value=(& $taskCellValue $_)} })
    $taskRecords = @($taskRows | Select-Object -Skip 1 | ForEach-Object {
        $taskNameCell = $_.c | Where-Object { $_.r -match '^A[0-9]+$' } | Select-Object -First 1
        $taskIndexCell = $_.c | Where-Object { $_.r -match '^B[0-9]+$' } | Select-Object -First 1
        [PSCustomObject]@{Name=(& $taskCellValue $taskNameCell);Index=(& $taskCellValue $taskIndexCell)}
    })
    $taskNonemptyHeaders = @($taskHeaders | Where-Object { $_.Value })
    $taskVideos = @(Get-ChildItem -LiteralPath dataset/initial_dataset/SIGN_LANGUAGE_DATA -Filter *.mp4 -File)
    $taskMissing = @($taskRecords | Where-Object { -not (Test-Path -LiteralPath (Join-Path 'dataset/initial_dataset/SIGN_LANGUAGE_DATA' ($_.Index+'.mp4'))) })
    $taskExtra = @($taskVideos | Where-Object { $_.BaseName -notin $taskRecords.Index })
    [PSCustomObject]@{
        Headers=$taskHeaders
        DataRows=$taskRecords.Count
        UniqueIndices=@($taskRecords.Index | Sort-Object -Unique).Count
        EmptyNames=@($taskRecords | Where-Object { -not $_.Name }).Count
        RawVideoCount=$taskVideos.Count
        RawVideoBytes=($taskVideos | Measure-Object Length -Sum).Sum
        MissingVideos=$taskMissing.Count
        ExtraVideos=$taskExtra.Count
        SeparateTextAndGlossColumns=($taskNonemptyHeaders.Count -gt 2)
        SheetSHA256=$taskSheetBefore
        SheetUnchanged=($taskSheetBefore -eq (Get-FileHash -LiteralPath $taskSheetPath -Algorithm SHA256).Hash)
    } | ConvertTo-Json -Depth 5
} finally { $taskZip.Dispose() }
Get-Content -LiteralPath shared/dataset_index/manifests/manifest_v1.csv -Encoding UTF8 -TotalCount 1
Get-Content -LiteralPath shared/dataset_index/manifests/manifest_v1.meta.json -Encoding UTF8
Get-Content -LiteralPath shared/dataset_index/splits/S1_v0.meta.json -Encoding UTF8
```

Observed process exit code: 0. Actual result: Read XLSX as ZIP/XML without Python/packages; measured 5010 rows/unique IDs, no empty Names, exact match with 5010 raw MP4 filenames, 71206505652 bytes. Names/Index plus blank third header; no separate text/gloss pair. Sheet hash unchanged before/after. Read saved manifest/split metadata.

## Inspection invocation 17: implementation

Exact script:

```powershell
Get-Content -LiteralPath src/bdsl/cli.py -Encoding UTF8 -TotalCount 195
Get-Content -LiteralPath src/bdsl/cli.py -Encoding UTF8 | Select-Object -Skip 375 -First 72
Get-Content -LiteralPath src/bdsl/models/baselines.py -Encoding UTF8
Get-Content -LiteralPath src/bdsl/avatar/demo.py -Encoding UTF8 -TotalCount 105
Get-Content -LiteralPath src/bdsl/device.py -Encoding UTF8
Get-ChildItem -LiteralPath versions/k400/outputs -Name
Select-String -Path src/bdsl/eval/motion_metrics.py,src/bdsl/eval/text_metrics.py -Pattern '^def '
```

Observed process exit code: 0. Actual result: Read shared CLI, k400 setup, B0/B1, demo and device implementation plus metric function names. Demo actually uses G0 then Model B; B1 is Jaccard; CUDA supported. Long tool capture had minor truncation.

## Inspection invocation 18: artifact_measurement

Exact script:

```powershell
$taskManifestPath = 'shared/dataset_index/manifests/manifest_v1.csv'
$taskManifest = @(Import-Csv -LiteralPath $taskManifestPath -Encoding UTF8)
$taskDurations = @($taskManifest | ForEach-Object { [double]::Parse($_.duration_s, [Globalization.CultureInfo]::InvariantCulture) } | Sort-Object)
$taskSplit = @(Import-Csv -LiteralPath shared/dataset_index/splits/S1_v0.csv -Encoding UTF8)
[PSCustomObject]@{
    ManifestRows=$taskManifest.Count
    UniqueSHA256=@($taskManifest.sha256 | Sort-Object -Unique).Count
    UniqueNormalizedSentences=@($taskManifest.sentence_norm | Sort-Object -Unique).Count
    DurationMinSeconds=$taskDurations[0]
    DurationMedianSeconds=(($taskDurations[2504]+$taskDurations[2505])/2)
    DurationMaxSeconds=$taskDurations[-1]
    ManifestSHA256=(Get-FileHash -LiteralPath $taskManifestPath -Algorithm SHA256).Hash
    SplitSHA256=(Get-FileHash -LiteralPath shared/dataset_index/splits/S1_v0.csv -Algorithm SHA256).Hash
    GitAttributesExists=(Test-Path -LiteralPath .gitattributes)
    ProgressExists=(Test-Path -LiteralPath PROGRESS.md)
    GlobalRegistryExists=(Test-Path -LiteralPath work/registry.csv)
    PilotFeatureFiles=@(Get-ChildItem -LiteralPath versions/pilot50/features/fa89892d4908 -Filter *.npz -File).Count
    K400FeatureFiles=@(Get-ChildItem -LiteralPath versions/k400/processed/features/fa89892d4908 -Filter *.npz -File).Count
    PilotNotebooks=@(Get-ChildItem -LiteralPath versions/pilot50/notebooks -Filter *.ipynb -File).Count
    K400Notebooks=@(Get-ChildItem -LiteralPath versions/k400/notebooks -Filter *.ipynb -File).Count
    K400RegistryRows=@(Import-Csv -LiteralPath versions/k400/outputs/registry.csv).Count
} | ConvertTo-Json
$taskRunDirs = @(Get-ChildItem -LiteralPath versions/k400/outputs/runs -Directory)
foreach ($taskRunDir in $taskRunDirs) {
    $taskRunMetaPath=Join-Path $taskRunDir.FullName 'run.json'
    if (Test-Path -LiteralPath $taskRunMetaPath) {
        $taskRunMeta = Get-Content -LiteralPath $taskRunMetaPath -Raw -Encoding UTF8 | ConvertFrom-Json
        [PSCustomObject]@{Run=$taskRunDir.Name;Code=$taskRunMeta.code;Device=$taskRunMeta.device;Seeds=$taskRunMeta.seeds;ForPaper=$taskRunMeta.for_paper;TestRun=$taskRunMeta.TEST_RUN} | ConvertTo-Json -Depth 4 -Compress
    }
}
Get-Content -LiteralPath src/bdsl/cli.py -Encoding UTF8 | Select-Object -Skip 195 -First 72
Get-Content -LiteralPath versions/k400/outputs/FINAL_TEST_LOCK.json -Encoding UTF8
Get-Content -LiteralPath versions/k400/processed/qc/hand_coverage_summary.csv -Encoding UTF8
Select-String -Path web/avatar_viewer/viewer.js,web/avatar_viewer/index.html -Pattern 'pilot model|50 pilot|MediaRecorder|webm|pilot' | Select-Object -First 12
Get-ChildItem -LiteralPath versions/k400/notebooks -Filter *.ipynb -File | ForEach-Object { $taskNb=Get-Content -LiteralPath $_.FullName -Raw -Encoding UTF8 | ConvertFrom-Json; [PSCustomObject]@{Notebook=$_.Name;Cells=@($taskNb.cells).Count;Format=$taskNb.nbformat} } | ConvertTo-Json
```

Observed process exit code: 0. Actual result: Measured saved manifest 5010 rows, 3456 stored distinct video hashes, 3378 normalized sentences; min/median/max duration 1.3/6.3515/47.731 s. Manifest/split hashes match metadata. Core three runs dirty=false, cuda:0, seeds 42/43/44. Seven pilot and ten k400 notebooks; k400 registry ten rows. NONTERMINATING ERROR: assumed k400 feature-version subdirectory does not exist; intermediate feature count 0 is invalid and superseded by next script's count 400. Ten k400 notebooks parsed as JSON; final-test lock and saved QC inspected.

## Inspection invocation 19: followup

Exact script:

```powershell
Get-ChildItem -LiteralPath versions/k400/processed/features -Force | Select-Object Name,Mode,Length -First 12
$taskK400Features = @(Get-ChildItem -LiteralPath versions/k400/processed/features -Recurse -Filter *.npz -File)
[PSCustomObject]@{K400FeatureFiles=$taskK400Features.Count;FeatureParentFolders=@($taskK400Features.DirectoryName | Sort-Object -Unique)} | ConvertTo-Json -Depth 3
Get-Content -LiteralPath README.md -Encoding UTF8 -TotalCount 100
Get-Content -LiteralPath agent_docs/open_questions.md -Encoding UTF8 | Select-Object -Skip 183 -First 137
Get-Content -LiteralPath agent_docs/open_questions.md -Encoding UTF8 -Tail 43
Get-Content -LiteralPath src/bdsl/provenance.py -Encoding UTF8 | Select-Object -Last 70
Get-Content -LiteralPath versions/k400/requirements_kaggle.txt -Encoding UTF8
```

Observed process exit code: 0. Actual result: Corrected k400 feature layout to processed/features/{train,val,test}; recursive count 400. Read README, open questions, provenance guards and Kaggle requirements; old clean-code rule remains implemented. Long output truncated.

## Inspection invocation 20: edit_preread

Exact script:

```powershell
Get-Content -LiteralPath AGENTS.md -Encoding UTF8 -TotalCount 37
Get-Content -LiteralPath agent_docs/test_log.md -Encoding UTF8 -TotalCount 28
Get-Content -LiteralPath dataset/initial_dataset/DATASET_WORK_LOG.md -Encoding UTF8 -TotalCount 22
Get-Content -LiteralPath annotations/REVIEW_GUIDE.md -Encoding UTF8 -TotalCount 22
Get-Content -LiteralPath annotations/GLOSS_CONVENTION_v0.1.md -Encoding UTF8 -TotalCount 18
Get-Content -LiteralPath versions/k400/outputs/tables/T3_training.csv -Encoding UTF8 -TotalCount 5
Get-Content -LiteralPath src/bdsl/models/gloss2motion.py -Encoding UTF8 -TotalCount 48
Get-Content -LiteralPath agent_docs/open_questions.md -Encoding UTF8 | Select-Object -Skip 252 -First 15
Get-ChildItem -LiteralPath configs/model -Name
Get-Content -LiteralPath src/bdsl/provenance.py -Encoding UTF8 -TotalCount 32
```

Observed process exit code: 0. Actual result: Read rule/log/review headings, Model B source and saved training table before editing. NONTERMINATING ERROR: configs/model does not exist; next script inventories actual configs/base.yaml, data and env. No implementation error was inferred from this inspection assumption.

## Inspection invocation 21: proposal04_missing_middle

Exact script:

```powershell
Get-Content -LiteralPath research/design_proposals/04_Phase1_Design_Review_2026-10-22.md -Encoding UTF8 | Select-Object -Skip 230 -First 215
```

Observed process exit code: 0. Actual result: Read focused proposal 04 middle section omitted by earlier tool capture; inspected annotation/model/evaluation/signer/shared-segment/split rationale.

## Inspection invocation 22: remaining_status_checks

Exact script:

```powershell
Get-ChildItem -LiteralPath configs -Recurse -File | Select-Object -ExpandProperty FullName; Get-Content -LiteralPath agent_docs/test_log.md -Encoding UTF8 -TotalCount 210; Get-Content -LiteralPath versions/k400/outputs/tables/T4_modelB_test.csv -Encoding UTF8 -TotalCount 6; Get-Content -LiteralPath versions/k400/outputs/registry.csv -Encoding UTF8 -TotalCount 1
```

Observed process exit code: 0. Actual result: Inventoried actual config files (base.yaml + data/env), read recent saved Kaggle test history and measured comparison table, inspected old registry header. No code, test or model execution.

## Documentation changes

Requested documentation/tracking changes were applied with apply_patch, not shell execution:
AGENTS.md, CLAUDE.md, constitution, README/dataset/review policy notes, confirmed ADR-0032 to 0034,
current_task/changelog/milestones/open_questions/codebase_map/test_log/dataset work log,
PROGRESS.md, workflow requirements, this ledger, and header-only ignored work/registry.csv.
No existing source/annotation CSV, feature, model checkpoint, notebook code or final-test lock was edited.
No proposal 06 was created. Final readback/diff verification is recorded below after execution.

## Verification invocation 23: final documentation and scope readback

Exact script:

```powershell
$taskRequiredFiles = @('AGENTS.md','CLAUDE.md','PROGRESS.md','agent_docs/full_dataset_workflow_requirements.md','agent_docs/inspection_logs/2026-11-28_phase0_commands.md','work/registry.csv')
$taskRules = Get-Content -LiteralPath AGENTS.md -Raw -Encoding UTF8
$taskClaude = Get-Content -LiteralPath CLAUDE.md -Raw -Encoding UTF8
$taskDecisions = Get-Content -LiteralPath agent_docs/decisions.md -Raw -Encoding UTF8
$taskLedger = Get-Content -LiteralPath agent_docs/inspection_logs/2026-11-28_phase0_commands.md -Raw -Encoding UTF8
$taskChangedFiles = @(git diff --name-only)
$taskUnexpectedImplementationEdits = @($taskChangedFiles | Where-Object { $_ -match '(^src/|^configs/|^tests/|^web/|\.ipynb$|\.xlsx$|\.csv$|\.pt$|\.npz$|^\.gitignore$)' })
[PSCustomObject]@{
    RequiredFilesExist=@($taskRequiredFiles | Where-Object { -not (Test-Path -LiteralPath $_) }).Count -eq 0
    AgentsHasActiveOwnerAmendment=$taskRules.Contains('Active owner instructions - 2026-11-28')
    ClaudeHasActiveOwnerAmendment=$taskClaude.Contains('Active owner instructions - 2026-11-28')
    NewADRHeaders=@([regex]::Matches($taskDecisions,'(?m)^## ADR-003[234] -')).Count
    InspectionInvocations=@([regex]::Matches($taskLedger,'(?m)^## Inspection invocation ')).Count
    GlobalRegistryRows=@(Import-Csv -LiteralPath work/registry.csv).Count
    ExistingK400RegistryRows=@(Import-Csv -LiteralPath versions/k400/outputs/registry.csv).Count
    Proposal06Files=@(Get-ChildItem -LiteralPath research/design_proposals -Filter '06*.md' -File).Count
    SheetSHA256=(Get-FileHash -LiteralPath dataset/initial_dataset/FinalSheet2.xlsx -Algorithm SHA256).Hash
    UnexpectedImplementationEdits=$taskUnexpectedImplementationEdits
} | ConvertTo-Json -Depth 4
git check-ignore -- work/registry.csv
git diff --check
git status --short
Get-Content -LiteralPath agent_docs/current_task.md -Encoding UTF8 -Tail 27
Get-Content -LiteralPath agent_docs/decisions.md -Encoding UTF8 -Tail 17
```

Observed process exit code: 0. Actual results: all required files exist;
AGENTS.md/CLAUDE.md contain the active owner amendment; three new ADR headers (0032/0033/0034);
22 preceding inspection invocations logged; global registry zero rows, historical k400 registry
ten rows; proposal 06 absent; source workbook hash unchanged; no tracked implementation/config/test/
viewer/notebook/dataset/checkpoint/feature edits. git check-ignore confirms work/registry.csv ignored.
git diff --check printed no whitespace errors. Git printed existing core.autocrlf LF-to-CRLF warnings.
Current handoff and ADR tail read back correctly. No commit or push occurred.
