# OPTIONAL: human evaluation (not part of the pipeline)

Human evaluation is **optional** and **never blocks** preparation, training, evaluation or the app.
It has **not been performed**. No file in this folder contains human-evaluation results, and none
may be written without a real review having taken place.

If the owner later arranges a review by BdSL-competent people:

- After the final test, `./evaluate.sh --final` writes blank blinded forms to
  `workspace/review/final_blinded_forms.csv` (20 test sentences × 3 model panels, seed 42, model
  names hidden behind panel labels; the key is in `workspace/review/PRIVATE_BLINDING_KEY.json`).
- `workspace/review/OPTIONAL_pair_review.csv` lists the synthetic Bangla/gloss pairs if someone wants
  to check whether the Bangla sentences mean the same as the signs.
- Record reviewer codes only (no names), the review date, and the reviewer's stated BdSL competence.
- Report reviewed results separately from automatic metrics, with the number of reviewers and items.
