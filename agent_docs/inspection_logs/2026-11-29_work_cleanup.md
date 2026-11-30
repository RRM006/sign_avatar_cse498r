# Reversible work cleanup command and result ledger

Date 29 November 2026 Asia Dhaka. Owner explicitly requested a junk folder for unneeded files
inside D:/sign_avatar_cse498r/work and a suggested private Kaggle dataset title.

Read AGENTS/current task/decisions and actual status: no active operator; final package PASS,
3,456 features. Enumerated work and its children, measured folder file counts/bytes and read
references from tools/src/configs/docs and report builders. rg was unavailable; used bounded
PowerShell Get-ChildItem/Select-String. Recursive inventory encountered access-denied test-temp
paths; no permission bypass/escalation attempted. A paired node_modules reparse point was kept.

Inspected latest bundle receipts, paired ARTIFACT_MANIFEST.csv, source report/template dependencies,
delivered final LaTeX project, current upload ZIP and actual operator reports. Unique report source,
manuscript/template, review provenance and logs retained. QA PNGs are regenerable; JSON checks kept.
Expanded export staging directories were byte/hash checked against their existing ZIP archives.

Implemented tools/quarantine_work_junk.ps1. Default dry run, -Apply explicit mutation, no delete
command. Parser PASS. Every absolute move source/destination verified inside the resolved work
root and intended junk batch. Reparse points/uncertain/unreadable directories skipped, existing
destinations never overwritten. All moves used native PowerShell Move-Item -LiteralPath only.

Actual dry run: 237 move groups, 1,554 files, 90,207,488 bytes, five permission-denied pytest_tmp
directories excluded. Owner's existing authorization used; no additional confirmation requested.
Actual -Apply: all 237 groups MOVED_HASH_PASS, zero move failures, zero deletions. Every moved
file SHA-256 verified at its new path and source disappearance checked. Eight protected file
hashes unchanged during moves; registry gets a deliberate tracking append afterwards.
The kept Kaggle package's entire 3,491-entry manifest reverified against current paths/bytes/hashes.

Junk batch: work/junk/20261129T210831882.
Records: work/cleanup_records/20261129T210831882, including CANDIDATES.csv, MOVE_RESULTS.csv,
MOVE_MANIFEST.csv, PROTECTED_BEFORE.csv, SKIPPED.csv and RESULT.json.

Copied/superseded items moved: expanded code/guide/planning handoffs, eight older code ZIPs,
first superseded P01 delivery/receipt, 205 report QA PNGs, two older report ZIP checkpoints,
compiler probe/empty cache, owner-guide PNGs, copied corrupted NPZ/test-state fixture trees,
verbose workbook inspection cache and empty uv cache markers. No raw video, canonical feature,
paired manifest artifact, model run, registry row or actual source/template was quarantined.

Created work/README.md, junk README and optional RESTORE.ps1 with original-path occupancy checks,
work/junk path bounds, content hashes, no overwrite/delete and standard -WhatIf support. Restore
not executed because owner asked to retain the cleanup. Added ADR-0048 for the explicit cleanup
authorization only. Suggested title is not falsely recorded as an owner-confirmed research choice.

Post-move checks: paired manifest, latest code archive receipt/hash and current status checked;
exact final command output retained in test log/result files. No pytest/training/final-test rerun
for these reversible file moves. No install/download/upload/commit/push or permanent setting change.

Additional paired-artifact check found 13/14 recorded hashes matching. The remaining entry is the
paired verification_report.json metadata report, last changed 2026-11-28 23:56, whereas its old
artifact manifest dates 2026-11-28 11:13. This predates cleanup; the canonical report was not moved
or rewritten. The independent actual Kaggle package manifest still matches all 3,491 payloads.
Did not rewrite old manifest/report to conceal this stale metadata digest. Original/paired XLSX
and core source hashes match. Detailed comparison retained in PAIRED_ARTIFACT_CHECKS.json.

Final read-only repeat of cleanup dry run: zero additional readable candidates, same five locked
pytest_tmp folders retained. Kept operator status PASS, 3,456 features, no active operator and actual
upload ZIP still present. Junk batch file count 1,554. git diff --check PASS with existing CRLF
warnings only. Registry append occurred after the protected registry hash preservation check.
