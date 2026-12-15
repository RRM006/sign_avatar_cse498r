# Preprocessing and MediaPipe: what was chosen and why

## Which MediaPipe components

MediaPipe 0.10.35 offers the Tasks API only (the old "solutions" API is gone). Options considered:

| Option | What it gives | Assessment for this dataset |
|---|---|---|
| **Holistic Landmarker** (chosen) | 33 pose points (+ world coordinates, visibility), 21 points per hand (+ world), 478 face points, 52 face blendshapes, from one model and one timeline | One consistent result per frame; hands are searched near the pose's wrists, so left/right come attached to the body; face blendshapes feed the avatar's expressions directly. It is the model that produced the frozen research features, so the research comparison stays valid. |
| Pose + Hand + Face Landmarkers (three models) | The same kinds of points, from three independent models; the hand model also scores handedness | Needs three models (two new downloads), and the separate hand results must be matched to the body's wrists by hand-written rules. Could recover some missed hands. Changes the features, so all research comparisons would need to be redone. |
| Pose only / Hands only | Part of the information | Loses hand shape or body context; not enough for signing. |

**Evidence used for the choice.** On 12 random training videos (2026-12-14),
about 85% of the frames where a hand was missing had the pose wrist **outside the picture or not
visible**: the hand was really out of view, so a stronger hand detector could not have found it.
Only about 15% looked like detection misses. A separate hand model would therefore recover only a
small share, at the cost of a new feature version. The full-dataset numbers are produced on the Lab
PC by the new **hand-absence analysis** in the preprocessing report (section 5).

## What is stored per video (unchanged research representation)

MediaPipe runs on a uniform **15 frames per second** time grid (the nearest decoded frame for each
grid time; VIDEO mode, so it tracks between frames). The raw 478-point face mesh and images are
never stored. Each frame becomes **208 values** in four parts, each with its own presence mask:

| Part | Values | Content | Normalization |
|---|---|---|---|
| body | 27 | 9 upper-body points (nose, shoulders, elbows, wrists, hips), MediaPipe world coordinates | centred on the shoulder midpoint, divided by the clip's mean shoulder width |
| left hand | 63 | 21 hand points minus the hand's own wrist | metres (hand shape); the hand's position comes from the body wrist |
| right hand | 63 | same | same |
| face | 55 | 52 blendshape scores + head yaw/pitch/roll (degrees, from 4 face points) | as given |

Masks (per frame): pose, left hand, right hand, face. **Missing detections are never invented**:
hand gaps of at most 5 frames (0.33 s) between two detections are linearly interpolated and
flagged; longer gaps stay missing (masked) and are excluded from the standardizer, the losses and
the metrics. A video with no usable body is reported as a failure, never filled. Values are
standardized with means and spreads computed on **training videos only**, from present values only.

**Why keep 208 values (not a redesign).** The avatar retargeting, the three model families, the
baselines and every metric are built for this layout; the representation already carries
confidence information through masks, interpolation flags and the hand-absence analysis. A
redesign (e.g. adding finger velocities or confidence channels as model inputs) would be a new
study, not a Lab PC port. Recorded as decision LPD-03 in agent/DECISIONS.md.

## The preparation steps (`./prepare_dataset.sh`)

| Step | What happens | Output (in `workspace/`) |
|---|---|---|
| pairs | Checks the paired Bangla workbook against the original Names workbook (every Index, no empty input, sentence type); both read-only | `data/paired_manifest.csv`, `data/PAIR_PROVENANCE.json` |
| manifest | Video inventory (missing / extra / nested files), SHA-256 and an OpenCV decode test of every video, in parallel and cached; byte-identical videos share one canonical Index; comparison with the frozen reference video hashes | `data/DATASET_DISCOVERY.json`, `data/manifest.csv`, `data/REFERENCE_VIDEO_COMPARISON.json` |
| split | Leakage blocks (same video bytes, same gloss, same Bangla sentence, same draft block, known shared segments) and the split policy | `data/split_draft.csv`, `data/SPLIT_POLICY_REPORT.json` |
| extract | MediaPipe Holistic, one fresh process per video, several in parallel | `features/by_sha/<sha256>.npz`, `qc/extraction_failures.csv`, `qc/extraction_timing.csv` |
| qc | Coverage per part, hand-absence totals, conservative shared-segment detection | `qc/QC_REPORT.json`, `qc/coverage.csv`, `qc/segment_candidates.csv` |
| freeze-data | Split recomputed with the new segment links, then everything frozen with hashes | `data/split.csv`, `data/{train,val,test}.csv`, `data/DATA_FREEZE.json` |
| preprocess | Standardizer, vocabularies and length policy from the training split only | `preprocessing/` |
| report | Human-readable summary | `reports/PREPROCESSING_REPORT.md` |

## The split: research-preserving by default

The research split was frozen earlier (rows train 4,051 / val 583 / test 376; 3,456 unique
videos; stored in `data/research_reference`) and the test set has never been evaluated. With `split_policy: frozen_reference` (default)
the Lab PC **keeps exactly that assignment**, and checks it: if anything found on this PC (for
example a newly detected shared segment) links videos across train/validation/test, it is listed as
a **leakage warning** in the report. It is not silently fixed, because moving videos would change
the research split; the owner decides. `split_policy: recompute` runs the original algorithm with
this PC's QC instead (a method change).

## Feature versions

Every feature file records a version made from the MediaPipe version, the model hash, the
thresholds, fps, gap limit and the extraction code. Features of different versions are never
mixed; changing any of these needs a new workspace. Lab PC features are a new version of the same
method (the research features are not copied); the report compares frame counts and coverage with
the frozen research features.
