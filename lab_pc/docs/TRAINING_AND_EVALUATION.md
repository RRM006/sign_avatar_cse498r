# Training and evaluation

## What is trained (the approved study, unchanged)

| Model | Task | Architecture |
|---|---|---|
| Model A | synthetic Bangla sentence → gloss (Names) | word-level BiGRU encoder, attention GRU decoder, beam search 4 |
| Model B | gloss → motion (208 values per frame) | non-autoregressive Transformer (d 192, 4 heads, 3+3 layers), predicts the length first |
| Attention BiGRU | gloss → motion | BiGRU encoder, attention GRU decoder frame by frame, predicts the length |
| Progressive Transformer | gloss → motion | causal Transformer decoder with a learned progress counter that decides when to stop |
| Baselines | | B0 mean motion, B1 retrieval of the most similar training sentence's real motion, copy baseline for Model A |

Each model is trained with seeds 42, 43 and 44 (12 runs). Settings (config/study.yaml): AdamW,
learning rate 5e-4, weight decay 0.01, gradient clipping 1.0, effective batch 8, at most 120 epochs,
early stopping after 12 epochs without improvement, teacher forcing 1.0 → 0.5, masked L1 loss on
positions (hands ×2) + 0.5 × velocity + 0.1 × length (+ counter loss for Progressive). The best
epoch is chosen on the validation set by a free-running score (the model decides the length itself;
no target length is given). No learning-rate schedule is used, because the approved study has none.

## RTX 3090 settings

| Setting | Value | Research effect |
|---|---|---|
| `effective_batch` (study) | 8 clips per optimizer step | unchanged method |
| `physical_batch` (lab) | 8 | how many clips share one GPU pass; no method change |
| `frame_budget` (lab) | 7200 | lets 8 maximum-length clips (8 × 900 frames) share one pass. On Kaggle it was 1800, so long clips were split into several passes with gradient accumulation; the update still averaged the same 8 clips |
| `validation_batch` (lab) | 16 | validation inference in batches; identical results (tested) |
| Mixed precision | **off** | Not used. The models are small (1.4 to 2.9 million parameters), fp32 is fast enough on a 3090, and fp16/bf16 would change the numerics without a validated benefit |
| Data cache | all clips in RAM (about 2 GB) | speed only |
| GPU choice (lab, 2026-12-15) | one card per process, `hardware.gpu: auto` or `--gpu N`; the other card is hidden from the process | none. One visible card also keeps checkpoints resumable on either card (a checkpoint stores one random-number state per visible card) |
| Two jobs at once (optional) | different models on different cards, e.g. Progressive alone on one card | none: each run is the same as when trained alone; a per-model lock prevents training one model twice at once |

Peak GPU memory is measured by `./train.sh --check` (engineering check) and written to
`workspace/reports/ENGINEERING_CHECK.json`. If it ever runs out of memory, lower `frame_budget`.

## Resume, crashes and identity

- Checkpoints: `last.pt` every 10 steps and after every epoch (model, optimizer, epoch, batch
  order position and all random-number states) and `best.pt` at the best validation epoch.
  Resuming reproduces the uninterrupted run exactly (tested on CPU; GPU kernels may add tiny rounding differences).
- `./train.sh` continues the latest run of each model/seed; finished runs are skipped; a failed run
  is kept and a new one starts; `--fresh` always starts new runs.
- Every run stores its **identity**: data, split, feature, annotation and preprocessing hashes, the
  result-defining config, and a digest of the **training code**. A checkpoint is loaded only by
  the same training code. Each run also keeps `source.zip`, a copy of all lab_pc code at its start.
- Changing app, server, UI, tests or docs never blocks loading a model.

## Changes compared with the Kaggle plan, by kind

**Research-preserving (engineering):** Lab PC instead of Kaggle; parallel MediaPipe extraction;
memory knobs for the 3090; batched validation inference; feature cache; resume rules; per-epoch
progress lines; out-of-memory handling; exact-match references only.

**Would change the method (not done; owner decision):** recomputing the split, a different
MediaPipe model or thresholds, a new representation, mixed precision, larger effective batch,
other learning rates or epochs, a learning-rate schedule, new architectures.

**Possible improvements for a later study (not implemented):** a separate MediaPipe hand model
for frames where the wrist is visible but no hand was found; key-value caching to make
Progressive decoding faster; word-to-motion alignment, which would allow neutral poses for unknown
words.

## Evaluation

`./evaluate.sh` writes `workspace/eval/val/` and `workspace/reports/VALIDATION_SUMMARY.md`:

- **Motion**, per family, both *oracle* (true gloss in) and *end-to-end* (Model A's gloss in), and
  the B0/B1 baselines: body position error (shoulder widths), hand shape error (mm), DTW versions,
  duration error, velocity/jerk ratios, wrist and finger movement energy ratios (near 1.0 = as much
  movement as the real signer; low values = damped motion), face blendshape error, head angle error.
- **Model A**, compared with the copy baseline: WER, BLEU-4, chrF, by sentence type.
- **Uncertainty**: 95% block-bootstrap intervals (2000 replicates; resampling leakage blocks, not
  single clips), seed standard deviation, paired differences against the baselines.
- Subsets: sentence type, duration quartile, hand coverage, words unseen in training, gloss length.

Then, only when the study is final: `--freeze` pins the selected checkpoints, the training and
evaluation code and the metric settings; `--final` opens the test set once (you type a
confirmation phrase; a ledger in `workspace/final_attempts/` prevents a second attempt). The
final evaluation also writes blank, blinded, OPTIONAL human-review forms; leaving them blank is fine.

See LIMITATIONS.md for what these numbers cannot show.
