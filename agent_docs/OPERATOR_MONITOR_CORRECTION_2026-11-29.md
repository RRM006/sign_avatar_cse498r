# Full V1 monitor correction

Date 29 November 2026 Asia Dhaka.

The 09:10 stopped message did not mean that every extraction job had stopped. The newer 08:41
operator PID 5072 failed with WinError 32 on a generated .extract.npz. An older 08:37 operator,
PID 11216 in work/full_v1/operator/20261129T083704617, was still extracting. Do not start another
job while this one is active. Both operators used the same intermediate paths; the exact locking
file handle was not captured. No new reboot is inferred from this caught failure.

The old helper checked only the newest background receipt/log folder. The corrected helpers
discover all operator states, validate PID birth time, select live work first, then the most recent
final report. This also allows an older job's later PASS to supersede a newer folder's older FAIL.
The compatibility field background_job_running now means any validated active operator. The new
operator_running and active_operator_count fields are clearer; recorded_background_job_running
still refers to the last launcher receipt specifically.

Run only the monitor now:

```powershell
cd D:\sign_avatar_cse498r
.\tools\watch_full_v1.ps1
```

Expected while healthy: process=True, active_jobs=1, step=extract_full, saved count increasing.
At later QC/preprocessing/package phases the count may stop increasing normally. Completion
requires the selected actual operator PASS and its verify_package check; a bare Verify PASS
is not the complete preparation. The separate newer failed report is preserved as real evidence.

Future launcher and operator calls reject an already-active job. A process-owned exclusive lock
also prevents two new operators from winning a simultaneous launch. Do not delete a lock file
to bypass a running job. A crash releases the handle automatically. No scheduler/auto-restart
service, permanent power setting or notification to another person was created.

MEASURED at 09:19: independent NPZ integrity/provenance audit PASS for 1,326 files/162,463 frames.
Report: work/full_v1/recovery/audit_20261129T091920780/feature_audit.json. This is not semantic
BdSL review or a model score. Four extraction source identities and version remain unchanged.
No active process was stopped/restarted and no completed feature was deleted for this correction.

The Word/PDF owner guides contain their dated 08:54 snapshot. Use this correction and the current
status command for live selection. Existing source videos/workbooks and old k400 locks stay intact.
