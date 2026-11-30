# 2026-11-28 report revision command and result ledger

Scope: authorized report revision only. No experiment, final-test evaluation, dependency installation,
model download, Git mutation or source-data change. Exact original template found at
C:/Users/User/Downloads/498R-Final-Report-Template_v1.docx; retained under ignored report work.

Read operations: original OOXML styles/sections/paragraphs/tables/logo; report-related whole-tree
output inventory; saved run CSV/JSON/figures/videos; existing code, literature analyses and CSE499
identity metadata. research/papers/*.pdf not opened. Inventory: 224 report-related image/video/docx
entries, excluding environments/cache and protected raw recordings.

Python runtime: C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1123-915-0_26.1123.915.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe

Executed report scripts:
1. work/report_revision/inspect_template.py -> original format specification/logo extracted.
2. work/report_revision/prepare_assets.py -> 15 actual image assets and provenance, including
   frames at 20/50/80 percent of each of five already-saved skeleton MP4s. No new motion generated.
3. work/report_revision/make_revision.py -> revised shared manuscript and report builder.
4. work/report_revision/build_report.py -> PDF, TeX/assets and native DOCX; final exit 0.
5. work/report_revision/check_report.py -> final 65 pages; 13 TeX files; 21 figures; 18 tables;
   missing refs/cites/inputs/unresolved tokens 0. All 65 rendered for visual QA.
6. work/report_revision/finalize_report.py -> original 53 styles/defaults/geometry match; glyph
   coverage, margins, source-image hashes and ZIP CRC/payload hashes PASS; final exit 0.

Corrected report-source issues: xcolor not loaded, inherited red/blue placeholder colors, missing
approval bold styling, dangling appendix reference, and sparse qualitative discussion pagination.
Rebuilt and rechecked after changes. TeX independently audited statically: no material blocker.

Actual failures/limitations:
- Tectonic offline resource bundle absent; no install/download attempted.
- Built-in compile_latex_document request failed with Codex app tool request failed, including
  the final retry. Successful TeX compilation remains UNVERIFIED.
- Word COM export failed 80070520 (logon session does not exist); DOCX rendering UNVERIFIED.
- Library prepared-transfer helper failed tools/list network before preparation/write. Local
  authoritative template was used; host-supported replacement used for final report saves.
- Native app control approval timed out; browser viewer did not provide a usable VRM capture.
  No VRM screenshot claimed; only genuine saved skeleton outputs included. Browser activity closed.
- One runtime-root environment variable was absent, corrected using installed absolute path.
- fontTools import unavailable; switched to installed ReportLab's TrueType cmap parser.

The PDF is independently typeset with the measured original template settings, not described as
TeX compiled. Pixel-identical Word/TeX/PDF rendering is not claimed. The delivered PDF has 65 pages.

Final local payload (before identity metadata, which does not alter content bytes):

```json
{
  "pages": 65,
  "payload_files": 100,
  "pdf_bytes": 3964127,
  "zip_bytes": 18519409,
  "pdf_sha256": "2a0491f2b248436b09e4e8ab01e02e61089032a09eb7ea6ff1d1e5f2a26cc23e",
  "zip_sha256": "f3e5c7a4e255b92ed933f7d27608dfa861ffcbaaf8c01f1a6f7112a228dc0872",
  "archive_crc_and_payload_hash_check": "PASS"
}
```

Delivery verification: existing PDF and ZIP identities replaced successfully; both local identity
metadata applications passed with expected SHA-256. A fresh read of the saved PDF confirms
num_pages=65 and the final references page. The saved PDF is 3,989,125 bytes after host processing;
the local independently checked PDF is 3,964,127 bytes. The ZIP is 18,519,409 bytes in both cases.
Scoped git diff --check passed (exit 0). The task-created localhost server session was stopped.
