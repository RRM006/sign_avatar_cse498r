# Operator monitor correction command and result ledger

Date 2026-11-29 Asia Dhaka. Owner pasted stopped status at 09:10 and requested investigation.

Read current AGENTS/current_task, both launcher and operator helpers, features.py/extract_worker.py
without editing them, background logs, owner operator logs/live states and latest feature metadata.
status_full_v1.ps1 initially selected failed newer 08:41 PID 5072. Its actual final report appeared
at 09:10:41 and extract_full returned exit 2 with WinError 32 on a generated .44fb...extract.npz.

Get-Process showed older PowerShell PID 11216 alive and Python launcher/worker processes; fresh
features continued to appear. Win32_Process CIM query was denied; no bypass/escalation attempted.
Read operator/20261129T083704617/live_status.json: PID 11216, ResumeAndPackage, extract_full.
Its pytest log reports 310 PASS in 52.52s. The newer failed operator's 310 PASS/53.55s remains
valid engineering evidence but not a completed preparation.

Both operators shared generated intermediate names from the unchanged extraction implementation.
This is a concrete concurrency risk; the exact Windows file-handle owner was not captured. No
new system reboot is inferred. The older live run was not killed or restarted.

Added full_v1_operator_state.ps1, modified status/watch/launcher/operator helpers only. Discovery
validates PID birth (legacy folder-start fallback), prefers live jobs, then most recent update/
completion time rather than folder name. Status retains last-launcher info separately. New launch
routes reject existing active jobs and future operators hold an exclusive OS-owned file handle.
Final lock release is in an outer finally. No extraction source fingerprint or schema changed.

Actual checks:
- Parser.ParseFile initially PASS for five changed/new scripts; final parse repeated after edits.
- watch_full_v1.ps1 -Once at 09:18: process True, active_jobs 1, saved 1,319/3,456,
  step extract_full, selected PID 11216/083704617. Newer failed report preserved separately.
- test_full_operator_state.ps1: seven actual regression checks PASS. Covers older active/newer
  failed, duplicate rejection, stale PID identity, completed process exclusion, latest completion
  preference, OS exclusive lock/release and unreadable-state fail-closed behavior. No real job started.
  Report: work/full_v1/recovery/operator_tests_20261129T092002986/checks.json.
- Actual start_full_v1_background.ps1 -DryRun rejected existing PID 11216 before any process launch:
  ACTUAL_DUPLICATE_LAUNCH_GUARD_PASS. No duplicate Python was started.
- audit_full_v1_features.ps1: 1,326/1,326 files/162,463 frames PASS with source hashes, finite values,
  schema/times/masks and CRC32; report audit_20261129T091920780/feature_audit.json. No full QC claim.

Wrote correction note, updated current task/progress/AGENTS/CLAUDE/changelog/questions/milestones,
P16 guide/README and engineering registry. No new design choice or ADR. Word/PDF retain their
dated snapshot; correction note and updated code archive carry the current monitor behavior.
Source videos, workbooks, completed features and old locks were not overwritten or removed.
Final archive/delivery identities are recorded by their actual export/replace results, not invented.

Final checks: source workbook, paired workbook and both old k400 locks retain all four known
SHA-256 values. git diff --check PASS with existing CRLF warnings. ZIP replacement version 1
succeeded and metadata application PASS after absolute-path correction. Active older operator
still running; no process killed/restarted and no completed feature deleted.
