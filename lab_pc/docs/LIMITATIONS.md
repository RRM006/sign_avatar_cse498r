# Limitations (read before presenting results)

## What the automatic evaluation can and cannot show

- It **can** show how close generated body, hand and face landmarks are to MediaPipe landmarks of
  real recordings, whether duration and the amount of movement look like the recordings, and how
  the three motion families compare with each other and with simple baselines on the same data.
- It **cannot** show that the signing is correct BdSL, understandable to Deaf signers, grammatical,
  or natural. A model can score well while moving too little ("damped" motion).
- Model A (Bangla → gloss) is trained and scored on **synthetic** Bangla sentences generated from the
  gloss; about 59% of them are exact copies of the gloss. Its scores say nothing about real, freely
  written Bangla. Always compare it with the `copy` baseline and per sentence type.
- **Human evaluation was not performed.** It is optional and not part of this pipeline
  (see OPTIONAL_HUMAN_EVALUATION.md). No result in this folder may be described as human-verified.

## Input

- The models know only the words in their training data (about 1,145 Bangla input words and 1,281
  gloss words in the training split). Unknown words are shown and **not translated**.
- The motion models generate **one motion for the whole sentence**. They have no per-word timing,
  so a neutral pose cannot be inserted for an unknown word. Model A always outputs known gloss
  words, so the motion models never receive unknown tokens.
- Input made only of unknown words, or non-Bangla text, is refused.
- Single words work, but only 16 dataset videos have a one-word gloss, so single-word signing is
  thinly covered by the training data.

## Data and landmarks

- Landmarks come from MediaPipe Holistic, not motion capture. Fast finger movements, hands that
  overlap the face, and motion blur reduce hand detection.
- Hands are often missing: in the frozen research features, the left-hand label is present in about
  62-65% of frames and the right-hand label in about 21-25%. A spot check on 12 videos found that
  most missing-hand frames have the wrist outside the picture (the hand is really absent); the
  preprocessing report gives the full-dataset numbers. Missing hands are masked, never invented.
- MediaPipe's left/right hand labels and possible video mirroring have **not been validated**. The
  app has a *Mirror left/right* switch; it does not fix the training data.
- Signer identity is unknown, so the split is not signer-independent.
- Shared recorded segments between different videos are detected only conservatively.

## Avatar

- Retargeting is direction-based: it reproduces arm, hand and finger directions, not exact positions.
  Face blendshapes are mapped coarsely onto 9 VRM expressions; mouth shapes and eyebrows are only
  partly represented. Nothing here has been checked by a signer.
- The avatar has no physics and no collision handling (hands can pass through the body).

## Engineering

- The three.js libraries load from jsDelivr unless `scripts/vendor_web_libs.sh` was run.
- The app serves one request at a time and listens on localhost only.
- Training and the final test had **not** been run when this folder was delivered (they need the
  Lab PC's GPUs); see VERIFICATION.md for what was tested before delivery.
