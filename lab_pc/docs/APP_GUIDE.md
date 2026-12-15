# The local avatar app

Start: `./run_ui.sh` → http://127.0.0.1:8765/ (Python standard library server; this PC only).

## What it does with your text

1. **Normalize**: Unicode NFC, remove `। ? ! . ,`, collapse spaces (the same rule as training).
2. **Check words** against Model A's training vocabulary. Words that are not in it are listed
   ("Not in the vocabulary, so not signed: ...") and marked in the Details table.
3. **Model A** predicts the gloss (beam search 4).
4. **Each motion model** (Model B, Attention BiGRU, Progressive Transformer; seed 42 by default)
   turns the gloss into 15 fps frames of 208 values. Lengths are the models' own predictions (maximum 60 s).
5. **Avatar motion**: the frames are de-standardized, smoothed (One-Euro filter), turned into bone
   directions and expression weights and played on the VRM avatar, all models with the same avatar,
   camera, lighting and smoothing.
6. **Dataset reference**: if the sentence equals a training or validation sentence, the recorded
   movement (on the avatar) and the original video are shown too. Test-set sentences are searched
   only after the final evaluation.

## The page

- **Top bar**: title and a status pill: *Demo mode* (data not prepared), *Models not trained yet*,
  *Models ready* (all trained models loaded; hover for details), *Test models ready* (short test
  models of an engineering subset), *Offline* (server stopped).
- **Input**: Bangla text box, **Generate** (`Ctrl+Enter`), **Play demo**, **Clear**, **Example sentences**.
  Short messages: "Please enter text in Bangla.", "Please enter a Bangla word or sentence.",
  "Please shorten the text to at most 500 characters.", "None of these words are in the vocabulary.
  Please try another sentence."
- **Player**: Pause/Play, Replay (all panels and the video together), Speed 0.25×-2×, Mirror
  (swaps the avatar's left and right), a clock. One card per output with a chip that says what it
  is — **Model output**, **Reference**, **Original video**, **Demo**, and **Test model** next to
  outputs of short test models — plus a progress bar and the frame counter.
- **Details**: the input words (known / not in vocabulary, how often in training), the gloss,
  each model's length and time, and the matching dataset video.
- **Footer**: the device (e.g. *Running on NVIDIA GeForce RTX 3090*) and credits.

## What appears when

| Situation | What you can do | Chip |
|---|---|---|
| No prepared data yet | *Play demo*: a short preview animation (wave, head turn, blink) | Demo |
| Data prepared, no trained models | Sentences from the dataset: recorded movement and video | Reference, Original video |
| Models trained | Everything | Model output |
| Engineering subset / quick models | Everything, for testing only | Model output + Test model |

Nothing replaces a missing model: an untrained model's card says "Not trained yet".

## Other workspaces and settings

- `./run_ui.sh --workspace workspace/subsets/subset_40` uses an engineering subset's quick models.
- `./run_ui.sh --port 8800 --no-browser`, `--device cpu`, `--gpu 0`.
- `app.seed` in `config/lab_pc.yaml` selects which seed's models are shown.
- Restart the app after training to load new checkpoints.

## Outputs

Every generation is saved as `workspace/app_outputs/<time>_<id>/result.json` (input, word table,
gloss, per-model frames, motion files, reference).

## Server API (for scripts)

`GET /api/status`, `GET /api/examples`, `GET /api/demo`, `POST /api/generate {"text": "..."}`,
`POST /api/reload` (reload checkpoints without restarting), `GET /media/video/<Index>.mp4`
(allowed reference videos only, with seeking). Requests must be addressed to localhost; requests
from other web pages are refused.
