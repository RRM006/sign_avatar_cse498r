# Preprocessing report

Created 2026-12-14 12:53:37 for workspace `D:\sign_avatar_cse498r\lab_pc\workspace\subsets\subset_30`.

> **ENGINEERING SUBSET.** A few videos only, to test the chain. Nothing here is a research result.

## 1. Raw videos

- Folder: `D:\sign_avatar_cse498r\dataset\initial_dataset\SIGN_LANGUAGE_DATA`
- Videos needed: 30; numbered .mp4 files in the folder: 5010; missing: 0; not used (not in the spreadsheet or not in this subset): 4980
- Same video bytes as the Windows PC: 30; different: 0; not in the Windows list: 0 -> **IDENTICAL**

## 2. Labels and synthetic Bangla input

- Rows: 30; unique normalized glosses: 28
- Sentence types: {'expanded': 17, 'same_as_gloss': 13}
- Bangla inputs are synthetic (generated from the gloss). Human review: NOT PERFORMED.

## 3. Train / validation / test split

- Policy: **frozen_reference**; counts: {'test': 0, 'train': 24, 'val': 6}; leakage blocks: 30
- The Windows research split is kept. Recomputing on this PC would move 0 rows (shown for information; nothing was moved).
- Leakage warnings: **0** (none)

## 4. MediaPipe extraction (Holistic landmarker, VIDEO mode, 15 fps grid)

- Status: **PASS**; features available: 30 of 30 unique videos
- Failed videos: 0
- Feature version: `e2122f80188d0de4`

## 5. Landmark quality

Coverage = share of frames where MediaPipe found the part (p10 / median / p90 over videos):

- body: {'median': 1.0, 'p10': 1.0, 'p90': 1.0}
- face: {'median': 1.0, 'p10': 1.0, 'p90': 1.0}
- lhand: {'median': 0.8141, 'p10': 0.4453, 'p90': 0.9038}
- rhand: {'median': 0.5179, 'p10': 0.1161, 'p90': 0.7653}
- Any hand: {'median': 0.8424, 'p10': 0.7727, 'p90': 0.9157}; videos with a hand in under 50% of frames: 1; with no hand at all: 0
- left hand missing in 666 frames: 64% of those (with a body pose) have the wrist outside the picture or not visible, so the hand is probably really absent; 241 frames are likely detection misses.
- right hand missing in 1364 frames: 59% of those (with a body pose) have the wrist outside the picture or not visible, so the hand is probably really absent; 563 frames are likely detection misses.
- Missing landmarks are never invented: short hand gaps (up to 5 frames) are interpolated and flagged; longer gaps stay masked and are excluded from losses and metrics.
- Possible shared-segment links found: 0
- Left/right hand labels follow MediaPipe; mirroring has not been validated (see docs/LIMITATIONS.md).

## 6. Comparison with the Windows feature set

- Videos compared: 30; same frame count: 30; different: 0
- Mean body coverage: this PC 1.0, Windows 1.0
- Mean lhand coverage: this PC 0.7542, Windows 0.7542
- Mean rhand coverage: this PC 0.4663, Windows 0.4663
- Mean face coverage: this PC 0.9988, Windows 0.9988

## 7. Data freeze and normalization

- Data freeze: **READY** (30 unique videos), data hash `ba0a8c6ef279deed`
- Standardizer and vocabularies fitted on the training split only (24 training videos, 22 Model A training pairs)
- Longest training clip: 89 frames; predicted length guard: 900 frames

## What this report cannot tell you

- Whether the Bangla sentences mean the same as the signs (no human review).
- Whether MediaPipe's landmarks are accurate for fast finger movements (no ground-truth motion capture).
- Whether two different videos show the same signer (signer identity is unknown).
