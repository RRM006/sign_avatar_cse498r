# P01 Implementation and Verification Report

Date: 2026-11-28. Authority: ADR-0045; proposal 06, P01 only.
Status: P01 CUMULATIVE TECHNICAL ACCEPTANCE PASS; waiting for the owner's P02 go.
No full-data training/notebook/package readiness is implied.

## Current completion evidence

MEASURED saved owner run verification_20261128T215430580: Python launch/imports PASS, full suite
266 passed in 44.72s, Python source-snapshot creation/verification PASS. Its wrapper then stopped
on Git stderr under ErrorActionPreference=Stop, before recording Git's real exit code.
Independent Git execution returned 0. Fixed the wrapper to capture native text and evaluate the
actual exit code; process launch/log-write failures still fail. Five real PowerShell regressions
PASS, including stderr with zero exit, exit 7, missing executable, actual repository Git check and
a synthetic real Git whitespace failure (nonzero exit). An initial local LASTEXITCODE reset in the
new helper shadowed the native result; corrected to its native global scope, then all checks passed.

No Python source changed after the passing owner suite. Compared its archive manifest to current
files: only tools/verify_p01.ps1 changed among previously snapshotted files; the two new PS helpers
are covered by the native regression run. A fresh PowerShell/.NET snapshot pins all 100 current
source payloads. Original owner verification.json remains FAIL and byte-unchanged as history.
work/full_v1/foundation/completion_20261128/completion.json records PASS from cumulative component
evidence; full-wrapper post-fix replay is explicitly NOT_RUN. No passing replay is invented.

Current source snapshot SHA-256: 6b454c58214d47d3ab01d0be14bf28860d20d49e45f933f8fadf70f684782aaf.
Protected original/paired workbook and both historical lock byte hashes still match. No research
model training/final scoring or external/dependency/Git mutation occurred. Earlier sections below
record the chronological failures and older snapshots, not the current handoff.

## Latest owner-PC verification and correction

MEASURED saved owner run: verification_20261128T213930353, Python launch/environment PASS;
full suite 265 passed and one failed in 50.82s. The failure is
tests/test_gloss2motion.py::test_overfit_one_clip_and_outputs, KeyError: mpjpe_body in logging.
The one-clip B1 pool correctly has no unrelated candidate, but the empty summary omitted the
error keys that the logger still indexed. Added the normal missing-metric schema with NaN values,
explicit unavailable/coverage logging and assertions in the existing integration/regression tests.

Post-fix focused tests were attempted by the assistant but could not start Python (permission
denied). The fix is not yet runtime-verified. Rerun tools/verify_p01.ps1 in the owner's normal
terminal; P01 remains authorised, with no plan reapproval. Older NOT_RUN descriptions below refer
to the first agent attempt. The previous v2 code archive is frozen before this logging correction;
current repository files carry the fix. Original data/historical results are not relabelled.

## Inputs and acceptance contract

Inputs: existing shared sources/configuration, Phase 1 fixes F01/F03/F04/F09/F11/F13,
approved new Names-source policy, legacy version state and existing Python environment.
Expected outputs: stable file attributes, raw/content hashing, current-source snapshot, compatible
per-seed registry, no unsafe B1 fallback, state finalisation before manifest hashes and actual checks.
Acceptance requires the Python regressions and existing suite to run successfully, as well as
preserved source/paired workbook and old split/test locks. That runtime requirement is not met yet.

## Implemented source

| Change | Concrete behaviour | Boundary |
|---|---|---|
| .gitattributes | LF for code/config/CSV/text; binary data/model/media extensions marked binary | No staging, renormalisation or historical CSV rewrite |
| full/foundation.py | Transport versus canonical-text fingerprints; current-byte allowlisted source ZIP/receipt/verifier; import/device report; final state before output hashes | Hash helpers do not change text spelling/CSV values or open training/test data |
| full/__main__.py | env-check, snapshot-code and verify-snapshot; explicit project root wins over stale environment | No full-study trainer/extractor command exists yet |
| provenance.py | New finalsheet2_names policy has no inherited dirty/review prerequisite; registry preserves unknown fields/other seed records | Historical source adapters remain identifiable; policy eligibility is not scientific quality |
| full/registry.py | Per-run/model/seed keys, resume identity/status checks, JSON metrics, preserved legacy/report rows | Single writer; concurrent runs need separate registries and later merge |
| retrieval.py and callers | No self/hash/group/block or explicit held-out candidates; empty safe pool stays unavailable | Future full-data block IDs must come from P03; no semantic reference encoder implemented |
| Training/evaluator | Missing B1 gives coverage/unavailable rows and no fabricated motion; pairwise comparisons use available paired items | Historical saved scores are not recomputed or relabelled |
| k400/setup.py | Final state is written before calculating its output hash | Existing historical archives/manifests unchanged |
| Demo/export | Clear B1-unavailable error; legacy multi-panel exporter records skipped items | Full multi-model VRM automation is a later step |
| .gitignore | New full_v1 data/QC/preprocessing/eval/render/review/state/returned files stay private | Future notebook/source files are not blanket-ignored |
| tools/verify_p01.ps1 | One local verification command, private logs/report, no package sync/install | Needs a launchable existing Python runtime |
| tests/test_full_foundations.py | Regression fixtures for byte/content identity, dirty policy, archive tamper/allowlist, seed registry/resume, B1 exclusion/coverage, final state hashing and root routing | Synthetic engineering fixtures; not research results |

The new Names-source policy API is implemented. Reading/routing the actual paired workbook into
training is P02 and later model work; it is not completed by the policy function alone.

## Actual verification

MEASURED:
- PowerShell helper syntax parse PASS.
- git diff --check PASS at the recorded implementation readback, with pre-existing checkout warnings.
- Git attribute checks report text/eol=lf for Python and binary treatment for the source workbook.
- Full-study state/output paths and work/ reports are ignored.
- Original workbook, paired workbook, historical split lock and consumed final-test lock retain
  their pre-step byte SHA-256 values (listed below).
- Existing work/registry.csv has documentation-only historical entries from report production.
  No new ML experiment row was written.
  MEASURED after tracking: four rows total, preserving the three report rows and adding one P01
  engineering_checks attempt marked RUNTIME_VERIFICATION_INCOMPLETE; no learned-model row added.

Actual runtime failures:
- uv run --no-sync --offline could not initialise its default cache (os error 183).
- Using an ignored writable cache removed that first error, but interpreter query failed with
  Access is denied (os error 5).
- Direct .venv Python failed: uv trampoline could not spawn its Python child (permission denied).
- Direct configured base interpreter also failed to launch with Access is denied.
- Windows py launcher reports no installed Python.
- Configured workspace runtime helper failed; managed Node REPL reports no usable CODEX_CLI_PATH.
- Native Node is available, but it does not certify Python imports or execute these Python tests.

The existing suite was attempted once through offline/no-sync uv. It failed before pytest started.
The local verification helper exited 2 at Python launch and wrote a real failure report:
work/full_v1/foundation/verification_20261128T212014736/verification.json.

Python syntax/import checks, regression test results, full-suite pass count, device/import inventory
and the new Python snapshot command execution are UNKNOWN / NOT_RUN, not PASS.
The precise underlying Windows/runtime permission cause is UNKNOWN; no install/ACL/security change
or sandbox-approval bypass was attempted.

A review source snapshot is built separately using PowerShell/.NET with exact allowlisted source
bytes and its manifest/receipt. Its hash checks are independent filesystem/archive checks, not a
successful execution of the new Python snapshot implementation. See the receipt and static check
report under work/full_v1/foundation/. The Python verifier remains to be run in a usable runtime.

MEASURED source review snapshot: 98 payload source files plus CODE_SNAPSHOT.json, 14 new test
function definitions (not a collected/passed test count). Snapshot SHA-256:
7c059f268d3650528c10a626f8870b7a9dbd61f2e4c2dd7a049395b9c0b3504d.
Canonical source-content SHA-256:
7a54d7d545f4fc5ca9c588b86044f6dcbda06b2c3149bbbdf7ca73194e24a065.

## Protected byte hashes

| File | MEASURED SHA-256 before and after |
|---|---|
| Original FinalSheet2.xlsx | 15348b36e11ea8f0c6f03098268a4c8b94f57d53503bee0b314afb6d6f8ad64c |
| FinalSheet2_paired.xlsx | 5344cff314c2cf1bef3630d540cc083abfb7ec54952907e14db48233672fed15 |
| Historical SPLIT_LOCK.json | 529d82c2619f56265f6a1357beb3969e3f1bdae0001274c1a755189a67d79cee |
| Historical FINAL_TEST_LOCK.json | 7a099550782599786bce0c035b89f30a729027835addcaf8c60c4e21df81168e |

No raw video was opened/copied/decoded/rehashed in this step. No extraction, training, inference,
rendering, human review, final-test evaluation, install, model/data download, upload, commit or push.

## Owner-PC verification

EXECUTABLE NOW in a normal PowerShell terminal on the owner's PC, using existing installed packages:

~~~powershell
Set-Location 'D:/sign_avatar_cse498r'
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\tools\verify_p01.ps1
~~~

This temporary process option runs the supplied local script; it does not change permanent machine
execution-policy settings. The script does not install dependencies or run research evaluation.

The script writes a new work/full_v1/foundation/verification_<timestamp>/ directory containing
verification.json, commands/logs, environment report, pytest log and a source snapshot when those
stages can actually run. On failure, only the reached stages produce files.
Send the exact verification.json and available logs for diagnosis. A failed launch is not fixed by
retrying Kaggle training or fabricating a successful report.

If an already-installed compatible Python must be selected explicitly, PROPOSED only after its
actual path/package environment is verified:
~~~powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\tools\verify_p01.ps1 -PythonPath 'ACTUAL_EXISTING_PYTHON_PATH'
~~~
Do not replace that placeholder with an assumed path or install a runtime under this step's permission.

## Next handoff

P01 remains open for runtime acceptance and any failures the tests reveal.
Do not ask the owner to approve the plan again. Current P01 authority persists for its verification
and correction. P02 pairing/loader integration and later full-data features/trainers/notebooks/package
require their later step go under the owner's retained workflow.
A code review archive is not the ready-to-upload derived-features Kaggle training package.

## Superseded first local delivery

Final readback found an extra character in the manually copied split-lock hash in this report.
The actual lock matches its original 64-character measurement; no source/lock changed. The first
bundle below is retained as a superseded review snapshot. Use the corrected v2 delivery instead.

MEASURED: work/export/BDSL_P01_DELIVERY_2026-11-28.zip contains 20 payloads plus manifest,
896,198 bytes; all archived payload sizes/hashes match. It bundles the source snapshot, approved
plan, walkthrough, this report, existing paired/review/split files and actual check/tracking snapshots.
SHA-256: 4e5698ced45a09546777a1681106cf927faf55598dba3f3cad7585a0ff21d3e4.
The archived report/tracking files are snapshots from bundle assembly; later verification notes
remain in the live project log. No raw video/face mesh/full features/checkpoint is included.

## Current corrected delivery and final checks

Use work/export/BDSL_P01_DELIVERY_2026-11-28_v2.zip. MEASURED: 20 payloads plus manifest,
896,655 bytes; SHA-256 7db1ba02898d731c836bb76caf2b45dc2119c8d6f0fe1890f8915ff2e0d6965f.
Strict final check exit 0: protected hashes, all 98 live source payloads, source/delivery ZIP hashes,
registry history, current authority references, ignored paths and whitespace checks PASS.
Python runtime acceptance remains INCOMPLETE. The archive's report snapshot precedes these final
delivery notes; its own manifest/receipt identifies its exact bytes.
