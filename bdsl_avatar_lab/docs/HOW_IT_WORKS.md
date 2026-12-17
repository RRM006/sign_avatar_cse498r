# How it works (one page)

**Bangla text → Model A → gloss → motion model → 3D avatar.** Everything below runs on the Lab PC.

## 1. Data (preparation, `./prepare_dataset.sh`)

- **Input:** the 5,010 videos `<Index>.mp4` and `data/metadata/FinalSheet2.xlsx` (`Names` = the
  meaning of each video in Bangla words, in signing order: the gloss). Nothing else.
- **Model A input sentences:** one Bangla sentence per different meaning, made by fixed rules that
  never add words (spelling fixes, 348 hand-written fixes, case and agreement fixes; `src/labpc/sentences.py`).
- **Split:** related rows (copies of a video, the same meaning, near-duplicate meanings, linked
  recordings) form groups; groups go to train / validation / test (about 80 / 10 / 10 %). Videos that
  earlier experiments used (`config/prior_exposure.yaml`) never go to the test set.
- **MediaPipe Holistic 0.10.35** (`assets/models/holistic_landmarker.task`), VIDEO mode, 15 frames
  per second. Each frame becomes **208 numbers**: 9 upper-body points (27), each hand's 21 points
  (63 + 63), 52 face-expression scores and 3 head angles (55). Missing body parts are never invented:
  short hand gaps (up to 5 frames) are filled and marked, longer ones stay masked.
- **Data freeze and normalization:** fingerprints lock the data; means and spreads come from the
  training videos only.

## 2. Models (training, `./train.sh`)

| Model | Task | Design |
|---|---|---|
| Model A | Bangla sentence → gloss | BiGRU encoder, attention GRU decoder, beam search 4 |
| Model B | gloss → motion | non-autoregressive Transformer; predicts the length first |
| Attention BiGRU | gloss → motion | BiGRU encoder, attention GRU decoder, frame by frame |
| Progressive Transformer | gloss → motion | causal Transformer with a progress counter that decides when to stop |

Each model is trained with seeds 42, 43 and 44 (12 runs), at most 120 epochs, stopping after 12
epochs without improvement; the best epoch is chosen on the validation set (`config/study.yaml`).
Training saves a checkpoint every 10 steps, so a stop or reboot loses nothing.

## 3. Evaluation (`./evaluate.sh`)

- **Motion** compared with the real recordings: body position error, hand shape error, timing (DTW),
  duration, and movement-energy ratios (near 1.0 = as lively as the real signer; low = damped
  motion). Both with the true gloss (`_oracle`) and with Model A's gloss (`_e2e`, the app's path).
- **Baselines:** B0 (average motion) and B1 (the real motion of the most similar training sentence);
  Model A against "copy the input" (WER, BLEU-4, chrF).
- Values are averaged over the three seeds, with **95% block-bootstrap intervals** (groups of
  related rows are resampled, not single clips). Validation is used for every choice; the test set
  is used **once**, after the study freeze (see `OFFICIAL_RESULTS_AND_FINAL_TEST.md`).

## 4. The app (`./run_ui.sh`)

Your text → the same normalization → Model A's gloss → each motion model → smoothing → the VRM
avatar (`assets/avatar/Base_Female.vrm`). If the sentence is a training or validation sentence, the
recorded movement and the original video are shown too. See `APP_GUIDE.md`.

## 5. What it cannot show (say this when presenting results)

- The scores compare generated landmarks with MediaPipe landmarks of real recordings. They do **not**
  show that the signing is correct, understandable BdSL. A model can score well and still move too little.
- Model A's inputs are automatic sentences, not sentences written by people (about two-thirds keep the
  meaning's own words). Its scores say nothing about freely written Bangla.
- The models know only the words in their training data; unknown words are listed, not signed.
  They make one motion for the whole sentence (no per-word timing).
- Landmarks come from MediaPipe, not motion capture: hands are often missing (mostly out of the
  picture), left/right labels and video mirroring were not validated, and signer identity is unknown,
  so the split is not signer-independent.
- The avatar copies directions, not exact positions; it has no physics.
- **No human evaluation was done.** It is optional; blank forms appear in `workspace/review/` after
  the final test, and leaving them blank is fine.
