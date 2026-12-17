# Official results and the one-time final test (G27)

## The decision

**Owner decision, 2026-12-16 (open question G27, recorded as ADR-0053 in the main project):** the
Lab PC is the platform for the complete official workflow of the full study: training,
evaluation, the one final test, and result generation.

What did **not** change: the final-test protocol. The test set is used **once in total**, only after
the study freeze, never for tuning, and validation is used for every choice. The decision only says
*where* this happens.

## Checked against the project records

| Record | What it says | Consistent? |
|---|---|---|
| ADR-0049 (2026-12-14) | Lab PC track started; which platform owns the official results and the single test attempt was left open (G27) | Yes: G27 is now answered |
| LPD-10 (Lab PC decision, agent default, 2026-12-14) | The Lab PC ledger is the authority for the single test attempt | Yes: now owner-confirmed |
| Kaggle full-study track (2026-11-30) | Transport repair and the V2 kit: NOT_RUN on Kaggle (owner-confirmed); no full-study model trained there; full-study final test NOT_ATTEMPTED | Yes: no Kaggle result competes and no test attempt was used |
| kaggle400 run 1 (2026-10-23, ADR-0029) | A separate, earlier 400-video experiment with its own 40-clip test, used once (`FINAL_TEST_LOCK.json`) | Yes: it stays a historical pilot experiment, not the official full-study result. The Lab PC's test set excludes every group with a video that kaggle400, the pilot or the public sample used (`config/prior_exposure.yaml`) |
| Study protocol (proposal 06, ADR-0045 to ADR-0047) | Test once after a verified freeze; validation for selection; no test tuning | Unchanged |
| Owner decision 2026-12-17 (ADR-0054 in the main project) | The Lab PC starts from the raw videos and FinalSheet2 only: it makes the Model A input sentences and the train / validation / test split itself; the November 2026 split is not used | Yes: that split was never used for any result, so no test data was used up. The split rule (related rows stay together; earlier-used videos never in the test set) and the test-once protocol are unchanged |

So: the Kaggle full-study path stays paused. If it is ever used again, it may only do engineering
checks; its final-test notebook must never be run for this study, because the one attempt belongs
to the Lab PC.

## Which results are official

**Official full-study results** = the results of `./evaluate.sh --final` on the Lab PC, for the frozen
study, written to `workspace/reports/FINAL_TEST_SUMMARY.md` and `workspace/eval/test/`:
- 12 trained runs: Model A and the three motion families (Model B, Attention BiGRU, Progressive
  Transformer), seeds 42, 43 and 44 each;
- motion compared with the real recordings, as the mean over seeds with 95% block-bootstrap
  intervals, for the motion models given the true gloss (`_oracle`) and given Model A's gloss
  (`_e2e`, the app's path), against the baselines B0 (average motion) and B1 (most similar training clip);
- Model A against the "copy the input" baseline (WER, BLEU-4, chrF), by sentence type.

The validation report of the same workspace (`workspace/reports/VALIDATION_SUMMARY.md`) is reported
too, clearly as **validation** (it was used for choosing models).

**Never official results:** the GPU engineering check (`workspace/engineering_check/`), engineering
subsets and their quick models (`workspace/subsets/...`), the app's *Demo* motion, dataset
*Reference* motion, the kaggle400 results (a historical, earlier experiment), anything from the Kaggle
full-study kits (never run), and any run trained or changed after the freeze.

The limits of these numbers stay as written in every summary: they compare generated landmarks with
MediaPipe landmarks of real recordings; they do not show that the signing is correct or
understandable BdSL; the Bangla inputs are synthetic (made automatically from each meaning on the
Lab PC, not written by people); human evaluation was not performed.

## Where the complete evaluation happens

On the Lab PC, in `~/bdsl_avatar_lab/workspace/`:

| Step | Command | Uses |
|---|---|---|
| Validation report | `./evaluate.sh` (also the last step of `bash run_all.sh`) | the validation rows only (about a tenth, chosen during preparation) |
| Study freeze | `./evaluate.sh --freeze` | no test data |
| The one-time final test | `./evaluate.sh --final` | the test rows (about a tenth), once |

## How the final-test attempt is controlled and recorded

1. **Preconditions.** All 12 runs `completed`; a complete validation report for exactly the
   selected runs. `./evaluate.sh --freeze` then writes `workspace/state/FROZEN_STUDY.json`: the
   selected runs with the SHA-256 of each `best.pt` and `run.json`, the data, split, feature and
   preprocessing hashes, the training-code and evaluation-code hashes, the metric settings and a
   freeze hash. A second, different freeze is refused.
2. **Before anything is used**, `./evaluate.sh --final` refuses when: the workspace is an
   engineering subset; there is no freeze; anything pinned by the freeze changed (data, code or a
   checkpoint); or the test set was already used, according to either record:
   - the **workspace record** `workspace/final_attempts/<data hash>.json`, and
   - the **PC record** `~/.local/share/bdsl_lab_pc/final_test_attempts/<attempt id>.json`, kept outside
     `bdsl_avatar_lab`, so that copying `bdsl_avatar_lab` again or starting a new workspace cannot allow a second test.
3. **Confirmation.** You must type `USE THE TEST SET ONCE`. Anything else stops with
   "Not confirmed. Nothing was done."
4. **Recording, then evaluation.** The attempt is written first (workspace record created with
   "create only, never overwrite", `state/FINAL_ATTEMPT_TICKET.json`, then the PC record). All
   models are loaded before any test row is read. The state file `state/FINAL_TEST_STATE.json`
   says `RUNNING_CONSUMED`, then `COMPLETE` (or `FAILED_CONSUMED` with the error).
5. **Code guards.** The test rows can only be read inside this attempt; training and validation code
   raise an error if they try. The app shows test-set reference videos only after the final test is
   `COMPLETE`.
6. **If it fails after the confirmation**, the attempt counts as used. There is no automatic retry.
   A retry would be an owner decision that must be reported openly (as was done for the kaggle400
   notebook 07 in October 2026).

## Evidence to keep (never delete)

`./export_results.sh` copies all of these into `workspace/exports/results_<date>_<time>/` with a
`SHA256SUMS.txt` list (see `docs/MANUAL_SETUP_GUIDE.md`, step 17). Keep the export on a second drive.

| Evidence | File(s) |
|---|---|
| Final test results | `reports/FINAL_TEST_SUMMARY.md` and `.json`, `eval/test/` (comparison, paired differences, per-item tables, figures) |
| Validation results | `reports/VALIDATION_SUMMARY.md` and `.json`, `eval/val/` |
| The freeze | `state/FROZEN_STUDY.json` |
| The one attempt | `final_attempts/<data hash>.json`, `state/FINAL_ATTEMPT_TICKET.json`, `state/FINAL_TEST_STATE.json`, the PC record in `~/.local/share/bdsl_lab_pc/final_test_attempts/` |
| The trained models | `runs/<model>/seed<N>/<run id>/best.pt`, `run.json`, `curves.csv` (each run also keeps `source.zip`, the exact code) |
| Data identity | `inputs/INPUTS.json`, `inputs/pairs.xlsx` (the Model A input sentences), `data/DATA_FREEZE.json`, `data/split.csv`, `data/SPLIT_REPORT.json`, `preprocessing/PREPROCESS.json`, `reports/PREPROCESSING_REPORT.md` |
| Environment | `reports/ENVIRONMENT_CHECK.json`, `reports/installed_packages.txt`, `reports/ENGINEERING_CHECK.json` |
| Logs | `logs/` (every command) |
| Optional review forms | `review/final_blinded_forms.csv` (blank; human review not performed) and `review/PRIVATE_BLINDING_KEY.json` |
