# Dataset

- **Raw videos**: 5,010 files `<Index>.mp4` (about 67 GB) in one folder on the Lab PC. Location is
  set by `dataset.video_dir` in `config/lab_pc.yaml` (record the actual path here: ________).
  Never copied into lab_pc, never modified.
- **Labels**: `data/metadata/FinalSheet2.xlsx`, column `Names` joined by `Index` (owner-confirmed gloss
  source). The non-standard spelling is intentional; do not correct it.
- **Bangla inputs**: `data/metadata/FinalSheet2_paired.xlsx` (`Bangla_Sentence`, `Sentence_Type`):
  synthetic sentences generated from the gloss; `same_as_gloss` (short/uncertain, often an exact
  copy) or `expanded` (grammar-corrected). Human review: NOT PERFORMED (99 rows were flagged as
  needing the video to judge meaning).
- **Draft split / exposure**: `data/metadata/paired_split.csv` (draft blocks, prior exposure from the
  earlier 400-video Kaggle experiment: exposed videos are never in test).
- **Frozen research split** (Windows desktop, 2026-11-29): `data/reference_windows/split.csv`
  — rows train 4,051 / val 583 / test 376; unique videos 2,782 / 407 / 267 = 3,456; no cross-split
  sharing of video bytes, gloss, Bangla sentence or block (checked by a test).
- **Policy on the Lab PC**: `split_policy: frozen_reference` keeps that split and reports any new
  leakage evidence instead of moving videos. Test set: never evaluated so far.
- **Windows reference files** also include `manifest.csv` (video hashes), `features.csv` (frame
  counts) and `coverage.csv`, used only for comparisons in the preprocessing report.
