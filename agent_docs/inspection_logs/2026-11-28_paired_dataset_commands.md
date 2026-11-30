# Paired Dataset Command Ledger - 2026-11-28

Scope: owner-authorised synthetic pairing and Phase 2 discussion update. Exact shell commands below
were run; document examples elsewhere were not implicitly executed. All data counts are MEASURED.
No model experiment, training, inference or test evaluation ran. Source workbook/videos and historical
final-test lock remain unchanged. Raw dataset text output is not reproduced in this public-facing log.

## Non-shell tool outcomes

- Spreadsheet creation instructions and bundled API references read. No dependencies installed.
- Managed dependency setup tool failed: Codex app tool request failed. Node-repl tool failed:
  Managed execution requires a usable CODEX_CLI_PATH. Existing bundled Node/artifact-tool worked.
- One functions JavaScript authoring invocation failed before execution with SyntaxError: Unexpected
  identifier '$' from a nested template. No file write occurred; corrected invocation succeeded.
- apply_patch authored local builders, conservative rewrite catalog, individual entries, verification
  script and English tracking/documents. All generated data/build snapshots stay in ignored work/.
- Rendered/visually inspected Paired, Review_Sample, Same_As_Gloss, Split_Summary and Provenance.
  This was layout/assistant inspection, not human/video semantic review.

## Shell invocations

### 1. paired_protocol

```powershell
Get-Content -LiteralPath agent_docs/session_protocol.md -Encoding UTF8
```

Actual result: Exit 0. See paired-dataset test-log entry for measurement/role.

### 2. paired_current

```powershell
Get-Content -LiteralPath agent_docs/current_task.md -Encoding UTF8 -Tail 29
```

Actual result: Exit 0. See paired-dataset test-log entry for measurement/role.

### 3. paired_history

```powershell
Get-Content -LiteralPath agent_docs/changelog.md -Encoding UTF8 -TotalCount 31
```

Actual result: Exit 0. See paired-dataset test-log entry for measurement/role.

### 4. paired_milestones

```powershell
Get-Content -LiteralPath agent_docs/milestone_log.md -Encoding UTF8 -Tail 10
```

Actual result: Exit 0. See paired-dataset test-log entry for measurement/role.

### 5. paired_source_preread

```powershell
Get-Content -LiteralPath dataset/initial_dataset/README.md -Encoding UTF8 -TotalCount 28; Get-Content -LiteralPath dataset/initial_dataset/DATASET_WORK_LOG.md -Encoding UTF8 -TotalCount 22; Get-Content -LiteralPath shared/dataset_index/manifests/manifest_v1.csv -Encoding UTF8 -TotalCount 3; Get-Content -LiteralPath shared/dataset_index/splits/S1_v0.csv -Encoding UTF8 -TotalCount 3; Get-ChildItem -LiteralPath dataset/initial_dataset -Filter '*paired*' -File | Select-Object Name,Length; git status --short
```

Actual result: Exit 0. See paired-dataset test-log entry for measurement/role.

### 6. paired_runtime_inventory

```powershell
Get-ChildItem Env:CODEX_PRIMARY_RUNTIME* | Select-Object Name,Value; Get-Command node,python,uv -ErrorAction SilentlyContinue | Select-Object Name,Source; Test-Path -LiteralPath 'C:/Users/User/.cache/codex-runtimes/codex-primary-runtime/dependencies'; Get-ChildItem -LiteralPath 'C:/Users/User/.cache/codex-runtimes/codex-primary-runtime' -ErrorAction SilentlyContinue | Select-Object Name
```

Actual result: Exit 0. See paired-dataset test-log entry for measurement/role.

### 7. paired_unicode_runtime

```powershell
[Console]::OutputEncoding=[System.Text.UTF8Encoding]::new($false)
$OutputEncoding=[System.Text.UTF8Encoding]::new($false)
Get-ChildItem -LiteralPath 'C:/Users/User/.cache/codex-runtimes/codex-primary-runtime/dependencies' -Force | Select-Object Name,FullName
node --version
Get-Content -LiteralPath shared/dataset_index/manifests/manifest_v1.csv -Encoding UTF8 -TotalCount 8
Get-ChildItem -LiteralPath .venv/Scripts -Filter '*python*' -File | Select-Object Name,FullName
```

Actual result: Exit 0. See paired-dataset test-log entry for measurement/role.

### 8. paired_runtime_check

```powershell
[Console]::OutputEncoding=[Text.UTF8Encoding]::new($false)
Get-ChildItem -LiteralPath 'C:/Users/User/.cache/codex-runtimes/codex-primary-runtime/dependencies/node' -Force | Select-Object Name,FullName
Get-ChildItem -LiteralPath 'C:/Users/User/.cache/codex-runtimes/codex-primary-runtime/dependencies/python' -Force | Select-Object Name,FullName
Get-Content -LiteralPath 'C:/Users/User/.cache/codex-runtimes/codex-primary-runtime/runtime.json' -Encoding UTF8 -TotalCount 45
& ./.venv/Scripts/python.exe -c "import sys; print(sys.version); import openpyxl; print(openpyxl.__version__)"
```

Actual result: FAILED: venv/uv Python trampoline permission denied. No installation or sync attempted.

### 9. paired_import_attempt

```powershell
[Console]::OutputEncoding=[Text.UTF8Encoding]::new($false)
$taskModules='D:/sign_avatar_cse498r/work/paired_dataset/node_modules'
if(-not(Test-Path -LiteralPath $taskModules)) { New-Item -ItemType Junction -Path $taskModules -Target 'C:/Users/User/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules' | Out-Null }
node work/paired_dataset/build_paired.mjs
```

Actual result: Source import session 7308 completed, exit 0; 5,010 source rows and 3,378 normalized unique glosses.

### 10. paired_import_status

```powershell
[Console]::OutputEncoding=[Text.UTF8Encoding]::new($false)
Get-CimInstance Win32_Process -Filter "Name = 'node.exe'" | Where-Object { $_.CommandLine -like '*build_paired.mjs*' } | Select-Object ProcessId,CommandLine
Get-ChildItem -LiteralPath work/paired_dataset -File | Select-Object Name,Length
```

Actual result: Diagnostic CIM process access was denied (nonterminating); saved snapshot existed. No review/training result.

### 11. paired_gloss_read_1

```powershell
[Console]::OutputEncoding=[Text.UTF8Encoding]::new($false)
Get-Content -LiteralPath work/paired_dataset/unique_glosses.txt -Encoding UTF8 -TotalCount 380
```

Actual result: Exit 0. Read-only source-text inspection; no video/human review.

### 12. paired_gloss_read_2

```powershell
[Console]::OutputEncoding=[Text.UTF8Encoding]::new($false)
Get-Content -LiteralPath work/paired_dataset/unique_glosses.txt -Encoding UTF8 | Select-Object -Skip 380 -First 650
```

Actual result: Exit 0. Read-only source-text inspection; no video/human review.

### 13. paired_gloss_read_3

```powershell
[Console]::OutputEncoding=[Text.UTF8Encoding]::new($false)
Get-Content -LiteralPath work/paired_dataset/unique_glosses.txt -Encoding UTF8 | Select-Object -Skip 1030 -First 750
```

Actual result: Exit 0. Read-only source-text inspection; no video/human review.

### 14. paired_gloss_read_4

```powershell
[Console]::OutputEncoding=[Text.UTF8Encoding]::new($false)
Get-Content -LiteralPath work/paired_dataset/unique_glosses.txt -Encoding UTF8 | Select-Object -Skip 1780 -First 600
```

Actual result: Exit 0. Read-only source-text inspection; no video/human review.

### 15. paired_gloss_read_5

```powershell
[Console]::OutputEncoding=[Text.UTF8Encoding]::new($false)
Get-Content -LiteralPath work/paired_dataset/unique_glosses.txt -Encoding UTF8 | Select-Object -Skip 2380 -First 620
```

Actual result: Exit 0. Read-only source-text inspection; no video/human review.

### 16. paired_gloss_read_6

```powershell
[Console]::OutputEncoding=[Text.UTF8Encoding]::new($false)
Get-Content -LiteralPath work/paired_dataset/unique_glosses.txt -Encoding UTF8 | Select-Object -Skip 3000
```

Actual result: Exit 0. Read-only source-text inspection; no video/human review.

### 17. paired_first_generation

```powershell
[Console]::OutputEncoding=[Text.UTF8Encoding]::new($false)
node work/paired_dataset/check_paraphrases.mjs
```

Actual result: Superseded aggressive draft; not the delivered pairing or current rules.

### 18. paired_unresolved_read_1

```powershell
[Console]::OutputEncoding=[Text.UTF8Encoding]::new($false)
Get-Content -LiteralPath work/paired_dataset/needs_individual.txt -Encoding UTF8 -TotalCount 310
```

Actual result: Exit 0. Read-only source-text inspection; no video/human review.

### 19. paired_conservative_generation

```powershell
[Console]::OutputEncoding=[Text.UTF8Encoding]::new($false)
node work/paired_dataset/check_paraphrases.mjs
```

Actual result: Intermediate conservative generation; superseded by individual and ambiguity refinements.

### 20. paired_refinement

```powershell
[Console]::OutputEncoding=[Text.UTF8Encoding]::new($false)
node work/paired_dataset/refine_individuals.mjs
node work/paired_dataset/check_paraphrases.mjs
```

Actual result: Intermediate 348 individual-entry refinement; final data uses the later conservative review too.

### 21. paired_build

```powershell
[Console]::OutputEncoding=[Text.UTF8Encoding]::new($false)
node work/paired_dataset/build_paired.mjs --build
```

Actual result: Intermediate export completed, exit 0 on later poll; superseded by final export.

### 22. paired_export_status

```powershell
[Console]::OutputEncoding=[Text.UTF8Encoding]::new($false)
Get-ChildItem -LiteralPath work/paired_dataset -File | Select-Object Name,Length
Get-Content -LiteralPath agent_docs/decisions.md -Encoding UTF8 -Tail 14
Get-Content -LiteralPath agent_docs/full_dataset_workflow_requirements.md -Encoding UTF8 -TotalCount 14
```

Actual result: Exit 0. See paired-dataset test-log entry for measurement/role.

### 23. paired_preexport_counts

```powershell
[Console]::OutputEncoding=[Text.UTF8Encoding]::new($false)
$taskMeta=Get-Content -LiteralPath work/paired_dataset/generation_metadata.json -Raw -Encoding UTF8 | ConvertFrom-Json
$taskMeta | Select-Object counts,split_type_counts,checks,collision_or_exposure_promoted_blocks | ConvertTo-Json -Depth 6
Get-Content -LiteralPath work/paired_dataset/FinalSheet2_paired.csv -Encoding UTF8 -TotalCount 9
Get-Content -LiteralPath work/paired_dataset/manual_review_sample.csv -Encoding UTF8 -TotalCount 5
```

Actual result: Exit 0. See paired-dataset test-log entry for measurement/role.

### 24. paired_final_export

```powershell
[Console]::OutputEncoding=[Text.UTF8Encoding]::new($false)
node work/paired_dataset/build_paired.mjs --build
```

Actual result: Intermediate five-sheet export completed, exit 0 on later poll; superseded by ambiguity/CSV fixes.

### 25. paired_preview_inventory

```powershell
[Console]::OutputEncoding=[Text.UTF8Encoding]::new($false)
Get-ChildItem -LiteralPath 'C:/Users/User/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin' -File | Select-Object Name,Length
Get-ChildItem -LiteralPath work/paired_dataset -Filter 'preview_*.png' -File | Select-Object Name,Length
```

Actual result: Exit 0. See paired-dataset test-log entry for measurement/role.

### 26. paired_final_conservative_review

```powershell
& 'C:\Users\User\.cache\codex-runtimes\codex-primary-runtime\dependencies\node\bin\node.exe' 'work/paired_dataset/final_conservative_review.mjs'
```

Actual result: Exit 0. See paired-dataset test-log entry for measurement/role.

### 27. paired_build_final

```powershell
& 'C:\Users\User\.cache\codex-runtimes\codex-primary-runtime\dependencies\node\bin\node.exe' 'work/paired_dataset/build_paired.mjs' --build
```

Actual result: Conservative revised export session 83280 completed, exit 0. Superseded only by CSV quoting rebuild.

### 28. paired_docs_tail_final

```powershell
Get-Content -LiteralPath 'agent_docs/current_task.md' -Tail 65; Get-Content -LiteralPath 'agent_docs/decisions.md' -Tail 100; Get-Content -LiteralPath 'agent_docs/open_questions.md' -Tail 120; Get-Content -LiteralPath 'agent_docs/milestone_log.md' -Tail 55
```

Actual result: Read current handoff/ADRs/questions/milestones; session 44887 completed, exit 0.

### 29. paired_docs_heads_final

```powershell
Get-Content -LiteralPath 'agent_docs/test_log.md' -TotalCount 60; Get-Content -LiteralPath 'agent_docs/codebase_map.md' -TotalCount 60; Get-Content -LiteralPath 'README.md' -TotalCount 45; Get-Content -LiteralPath 'dataset/README.md' -TotalCount 40; Get-Content -LiteralPath 'dataset/initial_dataset/README.md' -TotalCount 40; Get-Content -LiteralPath 'dataset/initial_dataset/DATASET_WORK_LOG.md' -TotalCount 55; Get-Content -LiteralPath 'AGENTS.md' -TotalCount 32; Get-Content -LiteralPath 'CLAUDE.md' -TotalCount 32
```

Actual result: Read rule/tracking/dataset headers; session 89927 completed, exit 0.

### 30. paired_verify

```powershell
& 'work/paired_dataset/verify_saved_files.ps1'
```

Actual result: FAILED: saved Excel/CSV comparison row 1. Found unquoted whitespace trimming in CSV import; corrected writer and rebuilt.

### 31. paired_open_topics

```powershell
Select-String -LiteralPath 'agent_docs/open_questions.md' -Pattern '^### G2[1-9]' -Context 0,13; Get-Content -LiteralPath 'agent_docs/test_log.md' -TotalCount 30; Get-Content -LiteralPath 'agent_docs/codebase_map.md' -TotalCount 24; Get-Content -LiteralPath 'dataset/README.md' -TotalCount 14; Get-Content -LiteralPath 'work/registry.csv' -TotalCount 3
```

Actual result: Exit 0. See paired-dataset test-log entry for measurement/role.

### 32. paired_csv_rebuild

```powershell
& 'C:\Users\User\.cache\codex-runtimes\codex-primary-runtime\dependencies\node\bin\node.exe' 'work/paired_dataset/build_paired.mjs' --build
```

Actual result: Final export session 74070 completed, exit 0. Final workbook SHA-256 5344cff314c2cf1bef3630d540cc083abfb7ec54952907e14db48233672fed15.

### 33. paired_verify_final_attempt

```powershell
& 'work/paired_dataset/verify_saved_files.ps1'
```

Actual result: PASS after CSV whitespace quoting correction; independent saved-XLSX/CSV/group checks.

### 34. paired_rowwise_review_export

```powershell
$pairedRows = @(Import-Csv -LiteralPath 'work/paired_dataset/FinalSheet2_paired.csv' -Encoding UTF8); $retainedRows = @($pairedRows | Where-Object Sentence_Type -eq 'same_as_gloss'); $retainedRows | Export-Csv -LiteralPath 'work/paired_dataset/same_as_gloss_rows.csv' -NoTypeInformation -Encoding utf8BOM; [PSCustomObject]@{all_rows=$pairedRows.Count;same_as_gloss_rows=$retainedRows.Count;file='same_as_gloss_rows.csv'} | ConvertTo-Json -Compress
```

Actual result: Exit 0. See paired-dataset test-log entry for measurement/role.

### 35. paired_verify_with_rowwise_list

```powershell
& 'work/paired_dataset/verify_saved_files.ps1'
```

Actual result: PASS including every-row same_as_gloss list integrity.

### 36. Metadata readback

```powershell
Get-Content -LiteralPath 'work/paired_dataset/generation_metadata.json' -Raw
```

Actual result: Exit 0; read intermediate metadata before final refinements.

### 37. Generation-method inspection

```powershell
[Console]::OutputEncoding=[Text.UTF8Encoding]::new($false); $OutputEncoding=[Text.UTF8Encoding]::new($false); Get-Content -LiteralPath 'work/paired_dataset/conservative_catalog.mjs' -Raw -Encoding UTF8; Get-Content -LiteralPath 'work/paired_dataset/individual_rewrites.json' -Raw -Encoding UTF8
```

Actual result: Exit 0; long output truncated; subsequent compact comparisons covered every individual entry.

### 38. Source and builder inspection

```powershell
[Console]::OutputEncoding=[Text.UTF8Encoding]::new($false); $OutputEncoding=[Text.UTF8Encoding]::new($false); Get-Content -LiteralPath 'work/paired_dataset/source_snapshot.json' -TotalCount 16; Get-Content -LiteralPath 'work/paired_dataset/check_paraphrases.mjs' -Raw -Encoding UTF8; Get-Content -LiteralPath 'work/paired_dataset/build_paired.mjs' -Encoding UTF8 | Select-Object -First 150
```

Actual result: Exit 0; read active builder/source schema.

### 39. Individual grammar comparison

```powershell
[Console]::OutputEncoding=[Text.UTF8Encoding]::new($false); $OutputEncoding=[Text.UTF8Encoding]::new($false); $s=Get-Content -LiteralPath 'work/paired_dataset/source_snapshot.json' -Raw -Encoding UTF8 | ConvertFrom-Json; $m=Get-Content -LiteralPath 'work/paired_dataset/individual_rewrites.json' -Raw -Encoding UTF8 | ConvertFrom-Json; $m.PSObject.Properties | Select-Object -First 120| ForEach-Object { $i=[int]$_.Name; '{0}: {1} => {2}' -f $i,$s.unique[$i].key,$_.Value.sentence }
```

Actual result: Exit 0; compact source/output comparisons read; ambiguous aspect/context subsequently retained.

### 40. Individual grammar comparison

```powershell
[Console]::OutputEncoding=[Text.UTF8Encoding]::new($false); $OutputEncoding=[Text.UTF8Encoding]::new($false); $s=Get-Content -LiteralPath 'work/paired_dataset/source_snapshot.json' -Raw -Encoding UTF8 | ConvertFrom-Json; $m=Get-Content -LiteralPath 'work/paired_dataset/individual_rewrites.json' -Raw -Encoding UTF8 | ConvertFrom-Json; $m.PSObject.Properties | Select-Object -Skip 120 -First 125| ForEach-Object { $i=[int]$_.Name; '{0}: {1} => {2}' -f $i,$s.unique[$i].key,$_.Value.sentence }
```

Actual result: Exit 0; compact source/output comparisons read; ambiguous aspect/context subsequently retained.

### 41. Individual grammar comparison

```powershell
[Console]::OutputEncoding=[Text.UTF8Encoding]::new($false); $OutputEncoding=[Text.UTF8Encoding]::new($false); $s=Get-Content -LiteralPath 'work/paired_dataset/source_snapshot.json' -Raw -Encoding UTF8 | ConvertFrom-Json; $m=Get-Content -LiteralPath 'work/paired_dataset/individual_rewrites.json' -Raw -Encoding UTF8 | ConvertFrom-Json; $m.PSObject.Properties | Select-Object -Skip 245 | ForEach-Object { $i=[int]$_.Name; '{0}: {1} => {2}' -f $i,$s.unique[$i].key,$_.Value.sentence }; Get-Content -LiteralPath 'work/paired_dataset/refine_individuals.mjs' -Encoding UTF8 | Select-Object -First 70
```

Actual result: Exit 0; compact source/output comparisons read; ambiguous aspect/context subsequently retained.

### 42. Whitespace failure diagnosis

```powershell
[Console]::OutputEncoding=[Text.UTF8Encoding]::new($false); $OutputEncoding=[Text.UTF8Encoding]::new($false); $line=Import-Csv -LiteralPath 'work/paired_dataset/FinalSheet2_paired.csv' -Encoding UTF8 | Select-Object -First 1; $line | ConvertTo-Json -Compress; Get-Content -LiteralPath 'work/paired_dataset/FinalSheet2_paired.csv' -Encoding UTF8 -TotalCount 2; Add-Type -AssemblyName System.IO.Compression.FileSystem; $z=[IO.Compression.ZipFile]::OpenRead('D:\sign_avatar_cse498r\work\paired_dataset\FinalSheet2_paired.xlsx'); $r=[IO.StreamReader]::new($z.GetEntry('xl/sharedStrings.xml').Open()); [xml]$d=$r.ReadToEnd(); $r.Dispose(); $d.sst.si | Select-Object -First 8 | ForEach-Object { $_.InnerText }; $z.Dispose()
```

Actual result: Exit 0; observed import trimming unquoted leading space; original Excel passed source-gloss check.

### 43. Git status/exclusions

```powershell
git status --short; git diff --stat; git check-ignore work/paired_dataset/FinalSheet2_paired.xlsx work/paired_dataset/paired_split.csv work/registry.csv
```

Actual result: Exit 0. Data/registry ignored. Only existing/current documentation changes visible; no git mutation.

### 44. Active-policy readback

```powershell
Get-Content -LiteralPath 'agent_docs/constitution.md' -TotalCount 28; Get-Content -LiteralPath 'agent_docs/open_questions.md' -TotalCount 48; Get-Content -LiteralPath 'agent_docs/milestone_log.md' -Tail 32; Get-Content -LiteralPath 'agent_docs/full_dataset_workflow_requirements.md' -Tail 16
```

Actual result: Exit 0; read exact current anchors before documentation update.

## Final measured evidence

- Source and paired workbooks: 5,010 rows; source Index/gloss/order preserved; zero blank inputs.
- expanded 1,548 rows / 1,261 normalized unique glosses; same_as_gloss 3,462 / 2,117.
- Draft train/val/test totals 4,051 / 583 / 376; known blocks, normalized gloss, synthetic input,
  stored exact-video hashes and original known groups are split-disjoint. Prior exposure excluded.
- Random sample 100 unique glosses (50 per type), empty reviewer fields. Full retained list supplied
  both per unique gloss with Related_Indices and for all 3,462 original rows.
- Final independent verifier PASS; unknown shared segments/signers and semantic correctness remain
  unverified. Model metrics NOT_RUN. Global registry remains header-only.
- Original source hash: 15348b36e11ea8f0c6f03098268a4c8b94f57d53503bee0b314afb6d6f8ad64c.
- Final paired XLSX: 5344cff314c2cf1bef3630d540cc083abfb7ec54952907e14db48233672fed15.
- Historical final-test lock: 7a099550782599786bce0c035b89f30a729027835addcaf8c60c4e21df81168e.

## Delivery checks

### Final documentation readback

```powershell
$ErrorActionPreference='Stop'; $expected=@('PROGRESS.md','agent_docs/PHASE2_DISCUSSION_PLAN.md','agent_docs/inspection_logs/2026-11-28_paired_dataset_commands.md','work/paired_dataset/FinalSheet2_paired.xlsx','work/paired_dataset/same_as_gloss_rows.csv','work/paired_dataset/ARTIFACT_MANIFEST.csv'); foreach($p in $expected){if(-not(Test-Path -LiteralPath $p -PathType Leaf)){throw ('Missing file: '+$p)}}; $active=Get-Content -LiteralPath 'agent_docs/current_task.md' -Raw; if(-not $active.Contains('Synthetic pairs complete; continue Phase 2')){throw 'Current handoff missing'}; $adr=Get-Content -LiteralPath 'agent_docs/decisions.md' -Raw; if(-not $adr.Contains('## ADR-0035')){throw 'ADR-0035 missing'}; $plan=Get-Content -LiteralPath 'agent_docs/PHASE2_DISCUSSION_PLAN.md' -Raw; foreach($text in @('1,548','3,462','same_as_gloss_rows.csv','NOT_RUN','not proposal 06')){if(-not $plan.Contains($text)){throw ('Phase 2 detail missing: '+$text)}}; [PSCustomObject]@{documentation='PASS';required_files=$expected.Count;active_handoff='Phase 2, pairing complete';next_topic='model count/scope';training_metrics='NOT_RUN'} | ConvertTo-Json -Compress; git diff --check
```

Actual result: exit 0; six required deliverable/documentation paths exist; active handoff, ADR-0035,
measured type counts, per-row review-list reference and NOT_RUN/proposal scope present. Next topic
is model count/scope. git diff --check passes; twelve existing line-ending warnings remain.


### Final artifact manifest

```powershell
$artifactDir = 'D:\sign_avatar_cse498r\work\paired_dataset'; $artifactFiles = @('FinalSheet2_paired.xlsx','FinalSheet2_paired.csv','same_as_gloss_rows.csv','same_as_gloss_review.csv','manual_review_sample.csv','paired_split.csv','evaluation_by_type.csv','generation_metadata.json','verification_report.json','README.md','build_paired.mjs','conservative_catalog.mjs','individual_rewrites.json','verify_saved_files.ps1'); $artifactHashes = foreach ($name in $artifactFiles) { $path = Join-Path $artifactDir $name; $item = Get-Item -LiteralPath $path; [PSCustomObject]@{File=$name;Bytes=$item.Length;SHA256=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()} }; $artifactHashes | Export-Csv -LiteralPath (Join-Path $artifactDir 'ARTIFACT_MANIFEST.csv') -NoTypeInformation -Encoding utf8BOM; [PSCustomObject]@{manifest_entries=$artifactHashes.Count;paired_xlsx_sha256=($artifactHashes | Where-Object File -eq 'FinalSheet2_paired.xlsx').SHA256} | ConvertTo-Json -Compress
```

Actual result: exit 0. Fourteen SHA-256 entries written; paired workbook hash matches final verifier.

### Final scope and hashes

```powershell
$ErrorActionPreference = 'Stop'; $manifestRows = @(Import-Csv -LiteralPath 'work/paired_dataset/ARTIFACT_MANIFEST.csv' -Encoding UTF8); foreach ($row in $manifestRows) { $actual = (Get-FileHash -LiteralPath (Join-Path 'work/paired_dataset' $row.File) -Algorithm SHA256).Hash.ToLowerInvariant(); if ($actual -ne $row.SHA256) { throw ('Hash mismatch: ' + $row.File) } }; $registryRows = @(Import-Csv -LiteralPath 'work/registry.csv'); if ($registryRows.Count -ne 0) { throw 'Unexpected global experiment rows' }; $proposal06 = @(Get-ChildItem -LiteralPath 'research/design_proposals' -Filter '06*' -File); if ($proposal06.Count -ne 0) { throw 'Unexpected proposal 06' }; [PSCustomObject]@{manifest_checks='PASS';files=$manifestRows.Count;global_experiment_rows=$registryRows.Count;proposal06_files=$proposal06.Count} | ConvertTo-Json -Compress; git check-ignore work/paired_dataset/FinalSheet2_paired.xlsx work/paired_dataset/same_as_gloss_rows.csv work/paired_dataset/paired_split.csv work/registry.csv; git diff --name-only -- src configs tests web versions shared dataset/initial_dataset/FinalSheet2.xlsx; git diff --check
```

Actual result: exit 0. All fourteen hashes match; zero global experiment rows; proposal 06 absent; work data ignored; tracked implementation diff empty; diff --check passes with twelve existing line-ending warnings.

Additional exact read-only invocations during final review (each exited 0):

```powershell
Get-Content -LiteralPath 'agent_docs/current_task.md' -TotalCount 100; Get-Content -LiteralPath 'PROGRESS.md' -TotalCount 85; Get-Content -LiteralPath 'agent_docs/changelog.md' -TotalCount 55; Get-Content -LiteralPath 'agent_docs/decisions.md' -TotalCount 65
```

```powershell
Get-Content -LiteralPath 'agent_docs/full_dataset_workflow_requirements.md' -TotalCount 130; Get-Content -LiteralPath 'agent_docs/open_questions.md' -TotalCount 130; Get-Content -LiteralPath 'agent_docs/milestone_log.md' -TotalCount 65
```

```powershell
Get-Content -LiteralPath 'work/paired_dataset/build_paired.mjs' -TotalCount 140; Get-Content -LiteralPath 'work/paired_dataset/conservative_catalog.mjs' -TotalCount 200; Get-Content -LiteralPath 'work/paired_dataset/source_snapshot.json' -TotalCount 20
```
