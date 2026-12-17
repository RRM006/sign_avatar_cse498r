# Dataset

- **Raw videos**: 5,010 files `<Index>.mp4` (71.2 GB = 66.3 GiB, measured 2026-12-16), named after
  the `Index` of FinalSheet2: `0.mp4` ... `332.mp4` and `784.mp4` ... `5460.mp4` (333-783 do not
  exist). Owner decision 2026-12-16 (G28, LPD-15): copy all of them directly into
  `lab_pc/data/raw_videos/` (the default `dataset.video_dir`). The pipeline only reads them.
  The expected names are read from `data/research_reference/manifest.csv` (`video_relpath`).
- **Labels**: `data/metadata/FinalSheet2.xlsx`, column `Names` joined by `Index` (owner-confirmed gloss
  source). The non-standard spelling is intentional; do not correct it.
- **Bangla inputs**: `data/metadata/FinalSheet2_paired.xlsx` (`Bangla_Sentence`, `Sentence_Type`):
  synthetic sentences generated from the gloss; `same_as_gloss` (short/uncertain, often an exact
  copy) or `expanded` (grammar-corrected). Human review: NOT PERFORMED (99 rows were flagged as
  needing the video to judge meaning).
- **Draft split / exposure**: `data/metadata/paired_split.csv` (draft blocks, prior exposure from the
  earlier 400-video Kaggle experiment: exposed videos are never in test).
- **Spreadsheet identity**: `FinalSheet2.xlsx` SHA-256 `15348b36...ad64c`, `FinalSheet2_paired.xlsx`
  `5344cff3...fed15`, `paired_split.csv` `899fb244...fb63a` (full values in `data/metadata/README.md`
  and `src/labpc/checks.py`); the environment check fails on any other file.
- **Frozen research split** (2026-11-29): `data/research_reference/split.csv`
  — rows train 4,051 / val 583 / test 376; unique videos 2,782 / 407 / 267 = 3,456; no cross-split
  sharing of video bytes, gloss, Bangla sentence or block (checked by a test).
- **Policy on the Lab PC**: `split_policy: frozen_reference` keeps that split and reports any new
  leakage evidence instead of moving videos. Test set: never evaluated so far.
- **Research reference files** also include `manifest.csv` (video hashes), `features.csv` (frame
  counts) and `coverage.csv`, used only for comparisons in the preprocessing report.
