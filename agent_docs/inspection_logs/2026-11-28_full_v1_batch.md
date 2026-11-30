# Full_v1 batch command and edit ledger

Date: 2026-11-28, Asia/Dhaka. Working directory for shell commands: D:/sign_avatar_cse498r.
No commands below install/download/upload/commit/push, copy source video or score the research test.
Large source reads were grouped; returned text was inspected before the corresponding edits.

## Reconnection and read-only inspection

Earlier retries in this conversation read the project and then lost the execution connection:
`exec-server transport disconnected`, followed by `No usable execution environment is available`.
Those attempts did not save the missing rendering/CLI/package work. The latest retry recovered.

Shell operations in the recovered batch (read commands exit zero unless stated):

```powershell
Get-Location
Test-Path -LiteralPath 'D:\sign_avatar_cse498r\src\bdsl\full\common.py'
Get-Content -Raw src/bdsl/full/data.py
Get-Content -Raw src/bdsl/full/protocol.py
Get-Content -Raw src/bdsl/full/features.py
Get-Content -Raw src/bdsl/full/dataset.py
Get-Content -Raw src/bdsl/full/metrics.py
Get-Content -Raw src/bdsl/full/motion_models.py
Get-Content -Raw src/bdsl/avatar/export.py
Get-Content -Raw src/bdsl/full/reference.py
Get-Content -Raw web/avatar_viewer/viewer.js
Get-Content -Raw web/avatar_viewer/index.html
Get-Content -Raw pyproject.toml
Get-Content -Raw configs/full_v1/study.yaml
Get-Content -Raw src/bdsl/full/registry.py
Get-Content src/bdsl/avatar/postprocess.py -TotalCount 55
Get-Content src/bdsl/models/baselines.py -TotalCount 75
Get-Content src/bdsl/data/video.py -TotalCount 100
Get-Content -Raw src/bdsl/device.py
Get-Content src/bdsl/full/foundation.py -TotalCount 90
Get-Content -Raw src/bdsl/data/video.py
Get-Content -Raw src/bdsl/models/baselines.py
Get-Content -Raw src/bdsl/full/foundation.py
Get-Content src/bdsl/avatar/postprocess.py -TotalCount 70
Get-Content -Raw .gitignore
Get-Content -Raw src/bdsl/retrieval.py
Get-Content -Raw src/bdsl/eval/text_metrics.py
Get-Content src/bdsl/full/evaluation.py -TotalCount 175
Get-Content src/bdsl/models/text2gloss.py -TotalCount 140
Get-Content -Raw .venv/pyvenv.cfg
Get-ChildItem Env: | Where-Object { $_.Name -like 'CODEX_PRIMARY_RUNTIME*' }
Get-Command node,python,python3 -ErrorAction SilentlyContinue
Get-Content src/bdsl/full/common.py -Tail 44
Get-Content src/bdsl/models/gloss2motion.py -TotalCount 160
Get-Content src/bdsl/features/extract.py -TotalCount 65
Get-Content -Raw tools/p01_native.ps1
Get-Content -Raw tools/verify_p01.ps1
Get-Content tests/test_full_foundations.py -TotalCount 160
Get-Content src/bdsl/full/features.py -Tail 65
Get-Content src/bdsl/full/training.py -Tail 65
Get-Content agent_docs/decisions.md -Tail 55
Get-ChildItem -LiteralPath 'C:\Workspace\Apps\Programming' -Name
Get-ChildItem -LiteralPath 'C:\Workspace\Apps\Programming\Python' -Name
Select-String -LiteralPath src/bdsl/features/normalize.py -Pattern 'class Standardizer' -Context 0,45
Get-Item -LiteralPath 'C:\Workspace\Apps\Programming\Python'
Get-ChildItem -LiteralPath 'C:\Workspace\Apps\Programming\Python' -Force
Get-ChildItem versions/full_v1 -Name
Select-String -LiteralPath src/bdsl/features/extract.py -Pattern '^def extract_clip','lcfg\[','blendshape_names','np.savez' -Context 0,6
Get-Content -Raw configs/base.yaml
Get-Content src/bdsl/provenance.py -TotalCount 100
Get-Content -Raw tools/verify_full_notebooks.py
Get-Content agent_docs/test_log.md -TotalCount 16
Get-Content agent_docs/open_questions.md -TotalCount 22
Get-Content agent_docs/codebase_map.md -TotalCount 10
Get-Content CLAUDE.md -TotalCount 18
Get-Content agent_docs/decisions.md -TotalCount 9
Get-Content -Raw work/full_v1/operator/20261128T235015989/verification.json
Get-Content work/registry.csv -TotalCount 3
Select-String -LiteralPath tools/export_full_code_bundle.ps1 -Pattern 'Replace'
Get-Content tools/build_full_notebooks.ps1 -TotalCount 29
Get-Content tests/test_full_study.py -Tail 22
Get-Content work/full_v1/notebook_json_checks_20261128.json -TotalCount 10
Get-ChildItem -LiteralPath versions/full_v1 -Directory -Name
```

Results: current source present; old partial modules confirmed; only Node was found by the command
lookup. The optional Python application directory was empty. Runtime environment variables were
absent. The mixed Get-Command discovery command exited one for missing Python commands, not a
source/file failure. No unrelated private/credential content was enumerated.

## Actual runtime and verification attempts

```powershell
& 'C:\Users\User\AppData\Roaming\uv\python\cpython-3.12-windows-x86_64-none\python.exe' -c "import sys; print(sys.version)"
```

MEASURED FAIL: ResourceUnavailable / Access is denied. No alternative runtime installed.

```powershell
& 'C:\Workspace\Apps\Programming\NodeJS\node.exe' --version
& 'C:\Workspace\Apps\Programming\NodeJS\node.exe' --check web/avatar_viewer/comparison_viewer.js
& 'C:\Workspace\Apps\Programming\NodeJS\node.exe' --check web/avatar_viewer/viewer.js
git diff --check
```

MEASURED Node v24.13.0; both JavaScript syntax checks exit zero; Git diff whitespace check exits zero
with existing CRLF replacement warnings. These checks were repeated after the final source edits;
they do not execute the browser renderer or verify Python.

```powershell
& .\tools\build_full_notebooks.ps1
& .\tools\build_full_notebooks.ps1 | Out-File -LiteralPath work/full_v1/notebook_json_checks_20261128.json -Encoding utf8
& .\tools\test_p01_native.ps1
& .\tools\run_full_v1.ps1 -Action Verify
```

MEASURED notebook generation/JSON validation PASS, ten files; rerun after adding notebook cell IDs.
MEASURED five native-process regressions PASS, report in
work/full_v1/foundation/native_checks_20261128T234944904/native_checks.json.
MEASURED operator Verify FAIL at python_launch; report
work/full_v1/operator/20261128T235015989/verification.json. Error: uv trampoline failed to spawn
Python child, permission denied (os error 5). Pytest, notebook compilation and remaining actions
were NOT_RUN. The operator's finally block verified all four protected hashes unchanged.

The PS parser was invoked for build_full_notebooks.ps1, run_full_v1.ps1 and
export_full_code_bundle.ps1 using Management.Automation.Language.Parser.ParseFile. All three
returned zero parse errors. The script checks parse errors explicitly rather than inferring success
from an empty output stream.

## Source edits and delivery verification

Edits used apply_patch. New/updated paths and part statuses are listed in
agent_docs/FULL_V1_IMPLEMENTATION_STATUS.md and codebase_map.md. No existing workbook/video/old
split/old final-lock was rewritten. New tests use synthetic temporary fixtures only.

A Unicode inspection counted MEASURED 78 Bengali codepoints in test_full_study.py. An unnecessary
read-only wildcard filter in the same command used an invalid bracket pattern and emitted errors;
it did not mutate source. Removed that filter from subsequent checks. PS parsing and the archive
builder ran independently afterwards; the archive's own hash checks passed.

```powershell
& .\tools\export_full_code_bundle.ps1
& .\work\paired_dataset\verify_saved_files.ps1
```

The first code/notebook archive contains MEASURED 117 payload files, each size and SHA-256 checked
inside the ZIP. Initial archive SHA-256:
11352ea7dcfe686b04798cda5795bc44bc3924b5d818db8d4c4caa7d8f004ce4.
This is a code/notebook handoff; no completed full feature package or trained result is implied.
The saved paired-file verifier is read-only. Its fresh result and final handoff identity are recorded
in the end-of-session addendum and work/export/full_v1/LATEST_CODE_BUNDLE.json.

All real model/feature/GPU/evaluation results for full_v1 remain NOT_RUN/UNKNOWN. No cloud action
or publication was performed. Public-branch dirty state is retained and pinned by source archives.

## End-of-session addendum

Fresh saved-pair verifier exited zero, PASS. MEASURED 5,010 rows, zero blanks; expanded 1,548,
same_as_gloss 3,462; 100 random forms; 3,339 connected blocks, 3,456 video SHA values. Its normalizer
counted 3,378 unique gloss values; do not silently conflate a different normalizer's count.
Draft row/type cells: train 1,239/2,812, validation 190/393, test 119/257 (expanded/same_as_gloss).
These are split-integrity checks, not test-set model scoring. Original/paired/old final-lock hashes
remain identical; manual meaning/video checks NOT_PERFORMED.

The source handoff was rebuilt after adding the existing k400 helper source/tool trees needed by
the retained legacy tests. Final ZIP identity is in work/export/full_v1/LATEST_CODE_BUNDLE.json.
The earlier 117-file archive is superseded; none of the source data were copied into either archive.

Final delivery: BDSL_FULL_V1_CODE_NOTEBOOKS_20261128T235759596.zip, MEASURED 137 payload files,
399,244 bytes; all archived payload sizes and SHA-256 values checked. ZIP SHA-256:
8c45210240043a1d8a208eba84b679fd3c64a29ae6253b54fe6846941f115cb5.
An engineering-only row was appended to ignored work/registry.csv using its existing column order;
Import-Csv reported seven total rows. No new ML run/seed/metric was invented. Get-FileHash repeated
all four protected hash checks after delivery, unchanged; final git diff --check exited zero.
