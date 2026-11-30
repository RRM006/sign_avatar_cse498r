# Report generation command ledger - 2026-11-28

Scope: explicitly requested CSE498R report/Overleaf source/PDF. No model experiment.

## Inspection

Read AGENTS.md and the ordered session memory files. Read the supplied CSE498R template through
the resolved Library file libfile_5d75eb3a1bf481918d38d77fa05cc7f6. Read CSE499 main/preamble/cover/
approval source and relevant local methodology, evaluation and literature-analysis files.
Used Get-ChildItem/Get-Content/Select-String after rg was confirmed unavailable. No source PDFs
under research/papers/ were opened. Primary publisher, author and official documentation URLs
were checked for bibliography details; no downloaded model/package was used.

## Compiler probes

```powershell
tectonic --only-cached --keep-logs work/report_build/probe.tex
$env:TECTONIC_CACHE_DIR='D:\sign_avatar_cse498r\work\report_build\tectonic_cache'
tectonic --only-cached --keep-logs work/report_build/probe.tex
```

Results: default cache access failed, then the relocated cache reported the required TeX bundle
was unavailable offline. Compilation FAILED; no successful TeX build or resource download claimed.

## Generation and review

```powershell
$rtPy='C:\Program Files\WindowsApps\OpenAI.CodexPrimaryRuntime.v26-1123-915-0_26.1123.915.0_x64__3k8sg7r9htsxt\dependencies\python\python.exe'
& $rtPy work/report_build/build_report.py
& $rtPy work/report_build/check_report.py
```

The builder uses the installed ReportLab, Pillow, pypdf and PDFium libraries. It writes matching
manuscript content to the LaTeX source and a separately typeset PDF, and draws exact vector charts
from saved aggregate values/curves. Initial Python quoting and TOC page-type failures were fixed.
Actual final generation: exit 0; 46 pages, 9 figures, 10 tables, 17 references. Structural checks:
missing inputs/references/citations 0, unresolved manuscript tokens 0. All pages rendered to PNG.
Visual review found one missing glyph in equation 3.3; corrected, rebuilt and reviewed again.
Read-only source/result reviews corrected extraction order, validation monitoring and diversity
denominator descriptions. No runtime test or model inference was used to generate a new result.

## Final packaging and delivery

```powershell
& $rtPy work/report_build/finalize_report.py
git diff --check
git status --short
```

Result: exit 0. LaTeX environments/braces balanced; PDF text outside intended margins 0.
ZIP contains 51 files with main.tex at archive root. CRC and all 50 manifest-listed payload hashes
PASS. ZIP 2,951,220 bytes; PDF 1,376,910 bytes / 46 pages. PDF SHA-256:
64cd74a634c233b0939e22754fa07edc0c2419590f3e984395e6123ea88efb24.
ZIP SHA-256: ad6cff00f72705833908bb20ddc20dd2940b3eb7e63b7772763f90bd522381b5.
The ignored registry has one documentation_only report-artifact row and no new ML run.
git diff --check passed with pre-existing LF/CRLF configuration warnings; no Git writes occurred.

The prepared-transfer helper failed at tools/list with a network error before any preparation or
write. Both final artifacts were then saved through the available host-supported create action,
sequentially, with successful results; the identity helper succeeded for each local file.
No raw dataset, feature, checkpoint or credential was included in these report deliverables.
