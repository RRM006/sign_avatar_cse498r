# decisions.md - Decision Record (ADR style)

> Latest (2026-12-17): ADR-0054 the Lab PC starts from the raw videos and FinalSheet2 only (fresh
> split, input sentences made there); ADR-0055 folder `bdsl_avatar_lab/`, short README and docs.
> Earlier: ADR-0053 Lab PC = official platform (2026-12-16); ADR-0049 Lab PC track; ADR-0050 plain English only.

> Latest owner amendments: ADR-0032 to ADR-0047 (2026-11-28). These supersede conflicting older
> gloss-source and administrative-blocker policies as specified; historical experiment evidence remains.

> A dated record of real design choices: what we chose, why, and what we rejected, so decisions
> aren't silently re-opened later. **Only the owner confirms a decision.** Undecided items live in
> `open_questions.md`.
>
> Template:
> ```
> ## ADR-NNNN — YYYY-MM-DD — <title>
> - Decision: <what we will do>
> - Why: <the reason>
> - Rejected: <the main alternative(s) and why not>
> - Status: Accepted | Accepted in principle | Superseded by ADR-XXXX
> ```
>
> **Accepted** = the owner stated or confirmed it. **Accepted in principle** = the owner approved the
> direction; the listed technical specifics are working choices that may be revised from evidence,
> only with the owner's OK. Bullets inside an ADR are tagged **(owner)** or **(in principle)**.

---

## ADR-0001 — 2026-09-27 — Use a markdown project-memory system (CLAUDE.md + agent_docs/)
- Decision: Keep a short `CLAUDE.md` at the root and living docs in `agent_docs/`, updated every
  session (see `session_protocol.md`).
- Why: The owner asked for the project to be set up following `BOOTSTRAP_PROJECT_PROMPT.md`. Its
  stated purpose is to let any AI assistant resume the project session after session without
  re-explaining it.
- Rejected: None recorded.
- Status: Accepted

## ADR-0002 — 2026-09-27 — The design stays open during the research phase
- Decision: No translation pipeline, ML/NLP architecture, dataset strategy, sign representation, 3D
  avatar technology, model, training method or evaluation method is chosen yet. Options are collected
  in `open_questions.md` and decided later with the owner.
- Why: Owner statement. The project is in idea generation and research, and the owner will provide
  ideas and requirements in future sessions.
- Rejected: Adopting a pipeline suggested in the paper analyses now. The owner explicitly deferred these
  decisions.
- Status: Accepted. Items settled by ADR-0014–0021 (2026-10-22); still applies to anything they do not cover.

## ADR-0003 — 2026-09-27 — Not a medical project; no dialect focus
- Decision: The project has no medical-domain focus, no medical audio recordings, no medical entity
  extraction (symptoms, diseases, medications, duration, allergies) and no dialect focus (Dhaka,
  Sylhet, Chittagong, Barishal). Those lines were removed from `research/paper_reading_template.md`.
- Why: Owner correction: "this not medical project this is new project". The lines had been in the
  paper-reading form's context block by mistake, and several analyses already flagged them as a possible
  leftover.
- Rejected: Keeping them as possible scope.
- Status: Accepted

## ADR-0004 — 2026-09-27 — Zero budget; Colab + one local machine
- Decision: Work within zero budget, using Google Colab (T4 GPU, ~15 GB VRAM, ~12 h session limit)
  and a local machine with 24 GB RAM and an AMD Radeon RX 570.
- Why: Owner-confirmed as true for this project. The underlying reason is not stated (TBD).
- Rejected: None recorded.
- Status: Accepted; compute roles amended by ADR-0016 (2026-10-22).

## ADR-0005 — 2026-09-27 — Folder layout: research/ + dataset/ + inbox
- Decision: Papers → `research/papers/`, paper analyses → `research/paper_analyses/`, reading form →
  `research/paper_reading_template.md`, data → `dataset/initial_dataset/`. `new_project_intake/` stays
  as the inbox for new owner material. The generic `templates/` folder was deleted after use. Analysis
  08 was renamed so it no longer shares its name with 07.
- Why: The owner chose the reorganization for clarity. Files were moved with `git mv` (history kept);
  no file contents changed except the reading-form edit in ADR-0003.
- Rejected: Keeping files in their original `misc/` + `new_project_intake/` locations (the other option
  offered). No reason recorded beyond the owner's choice.
- Status: Accepted; the inbox part is superseded by ADR-0021 (2026-10-22).

## ADR-0006 — 2026-09-27 — AI does not read the paper PDFs
- Decision: The notice in `research/papers/README.md` (formerly `misc/README.md`) stays. AI assistants
  use `research/paper_analyses/` instead of reading the PDFs.
- Why: Owner confirmed the notice is intentional. The reason is not stated (TBD).
- Rejected: Removing the notice.
- Status: Accepted

## ADR-0007 — 2026-09-27 — Scope and deliverable (answers A1–A3)
- Decision: The deliverable is a report, a literature review, a trained model and results, aimed at a
  publishable research paper (A1). The direction is Bangla text sentence → BdSL on a 3D avatar only
  (A2). Translation is sentence-level and must handle BdSL grammar/word order (A3).
- Why: Owner answers to `open_questions.md` A1–A3.
- Rejected: Speech input and sign → text (out of scope, A2). Word-by-word lookup as the translation
  approach (A3).
- Status: Accepted. Target end users: not stated (TBD — decide with owner).

## ADR-0008 — 2026-09-27 — The initial dataset (answers B1, B2, B3, B5, B6)
- Decision:
  - B1: The dataset was collected by the team and is fully team-owned. Permissions are in place.
  - B2: `FinalSheet2.xlsx` is the current sheet. `FinalSheet.xlsx` is obsolete/superseded (kept in
    `dataset/initial_dataset/superseded/`).
  - B3: One signer per clip. The total number of distinct signers is still unverified.
  - B5: The videos are primarily training data. Pose/landmarks extracted from them feed the
    sign-generation model. A held-out evaluation split must be reserved.
  - B6: The non-standard spelling is intentional and stays unchanged. `videos/videos.txt` was
    unnecessary (no longer in the folder).
- Why: Owner answers to `open_questions.md` B1–B3, B5, B6.
- Rejected: Correcting the spelling in the sheets (B6).
- Status: Accepted. Still open: number of distinct signers; how the split is defined.

## ADR-0009 — 2026-09-27 — Data storage and what runs where (answers B4, C6)
- Decision: The full dataset stays on the desktop or goes Google Drive → Colab. Only the 50-clip
  sample is in this repo. Colab is for training, the desktop for full-dataset work, the laptop for code
  and small samples only.
- Why: Owner answers to `open_questions.md` B4 and C6.
- Rejected: None recorded.
- Status: Accepted. Refines ADR-0004. Data-location wording superseded by ADR-0017; compute roles
  amended by ADR-0016; the RX 570 machine is the desktop (ADR-0016). All 2026-10-22.

## ADR-0010 — 2026-09-27 — Sign representation, mapping and lexicon stay open (answers C1–C4)
- Decision:
  - C1: The final sign representation and avatar technology are **not decided**. MediaPipe Holistic
    is only the interim landmark-extraction step.
  - C2: The text → sign mapping is **not decided**.
  - C3: The sign lexicon / data source is **not decided**.
  - C4: Fingerspelling is the recommended fallback for words without a sign, but this still has to
    be validated as a research/design decision.
- Why: Owner answers to `open_questions.md` C1–C4. ADR-0002 stays in force for these items.
- Rejected: None recorded.
- Status: Accepted; C1–C4 settled by ADR-0014 and ADR-0019 (2026-10-22, technical specifics in
  principle). MediaPipe Holistic remains the extraction step.

## ADR-0011 — 2026-09-27 — Evaluation combines human and automatic evaluation (answer C5)
- Decision: Evaluation combines human evaluation (BdSL experts, deaf signers, interpreters) with an
  automatic metric. Which metric, who the evaluators are and the exact protocol are (TBD — decide with
  owner).
- Why: Owner answer to `open_questions.md` C5.
- Rejected: None recorded.
- Status: Accepted (direction); refined by ADR-0020 (2026-10-22).

## ADR-0012 — 2026-09-27 — Literature review closed; IsharaKotha citation; analyses cleaned (answers D1–D3)
- Decision:
  - D1: Cite IsharaKotha as **arXiv:2511.16896 (2025)**. The "Rahman et al. 2023, Heliyon" reference
    in analysis 05 is not the project citation.
  - D2: The literature review is complete. The next phase is pipeline/system design.
  - D3: Remove the unrelated medical/dialect context blocks from analyses 01–08 and keep the genuine
    research-paper findings. Done by the owner; verified on 2026-09-27 (see `test_log.md`).
- Why: Owner answers to `open_questions.md` D1–D3.
- Rejected: Keeping the wrong context blocks with a warning (the earlier interim approach).
- Status: Accepted. ADR-0003 (not medical, no dialect focus) still applies.

## ADR-0013 — 2026-09-27 — Conservative defaults and working style kept (answer D4)
- Decision: These stay unchanged: never commit secrets; don't share dataset videos outside the
  repo/team; no implementation code unless the owner asks; explain things simply.
- Why: Owner answer to `open_questions.md` D4.
- Rejected: None recorded.
- Status: Accepted; the video-sharing default is re-worded by ADR-0017 (owner's public-release
  permission, 2026-10-22). The other defaults are unchanged.

## ADR-0014 — 2026-10-22 — Research direction and pipeline (answers F1; C2–C4)
- Decision:
  - (owner) This is text → sign generation, not recognition. Direction: Bangla sentence → gloss
    sequence → generated motion → 3D avatar. Two trained models: Model A (Bangla → gloss) and
    Model B (gloss → motion, on MediaPipe-derived features). A direct Bangla text → motion model is
    a comparison (ablation). Learned models are always compared with simple baselines. The team's own
    videos are the primary training source; no external dataset becomes a required dependency
    without the owner's OK.
  - (in principle) Model A: rule glosser G0 (baseline); BiGRU-attention seq2seq; BanglaT5
    fine-tuning once ≥ 300 reviewed pairs exist. Model B: non-autoregressive Transformer with a
    length predictor (primary); autoregressive GRU optional. Model B baselines: mean motion (B0) and
    nearest-sentence retrieval of a real training motion (B1).
  - (in principle) Full-set Model B training uses G0 pseudo-glosses, always labelled
    "pseudo-gloss". No word-level timestamps or sign-level clips are created or claimed; each video is
    one complete sentence.
  - (in principle) Lexicon (C3): a gloss vocabulary table built from reviewed annotations — not a
    library of per-sign motion clips.
  - (in principle) Unknown words (C4): `UNK(word)` = neutral hold + on-screen caption + log entry.
    `FS()`/`NUM()` tokens are kept in glosses and rendered as UNK until reviewed assets exist.
    Fingerspelling is future work.
- Why: Owner direction 2026-10-22; design review `research/design_proposals/04_…` approved in
  principle 2026-10-22. Measured: 646 of 1,417 tokens occur in only one sentence (2026-10-22);
  98.4% of normalised sentences have one video (2026-10-21).
- Rejected: Notation avatars (HamNoSys/SiGML/JASigning): our videos cannot produce notation.
  Per-word clip concatenation: no per-sign clips exist. Diffusion/VQ motion models: too data- and
  time-hungry for the timeline. Treating pseudo-glosses as BdSL annotations.
- Status: Accepted (owner bullets); Accepted in principle (technical specifics). Refines ADR-0010
  for C2–C4; ADR-0002 applies to anything not covered here.

## ADR-0015 — 2026-10-22 — Annotation layers, statuses and review (answers F2)
- Decision:
  - (owner) Normal Bangla sentences are not assumed to be BdSL glosses. Provisional gloss drafts use
    a defined convention and review process. The four statuses `auto_draft`, `team_reviewed`,
    `expert_validated` and `rejected` stay distinct. A BdSL-competent person is available for later
    validation; the initial test uses provisional annotations and claims no linguistic validation.
    No human review, expert identity or expert approval is ever fabricated. Mock or simulated cases
    are explicitly marked (`is_mock=true`, reviewer `MOCK`) and excluded from real training and
    evaluation. No word-level timestamps are invented.
  - (in principle) Gloss convention v0.1 as in `research/design_proposals/03_…` §F (provisional).
    Review: a team member checks each draft against the video (`team_reviewed`); a second member
    spot-checks 20%; disagreements are logged; the BdSL-competent person reviews a stratified
    sample. `expert_validated` is set only from a review record carrying a reviewer code assigned by
    the owner. No reviewer names are stored in git.
- Why: Owner requirements 2026-10-22.
- Rejected: Treating Bangla text as gloss; marking AI drafts as reviewed.
- Status: Accepted (owner bullets); Accepted in principle (convention v0.1 and review details).

## ADR-0016 — 2026-10-22 — Compute and environment (answers F6, E1; amends ADR-0004, ADR-0009)
- Decision:
  - (owner) The desktop (Ryzen 5 3500X, ~24 GB RAM, AMD Radeon RX 570 8 GB) holds the full dataset.
    Local CPU is used for data inspection and MediaPipe feature extraction. Kaggle is the primary
    training platform; Google Colab is the fallback. The laptop is for code and small samples.
  - (owner, conditional) Python 3.12 with mediapipe 0.10.35, adopted only if the Day-1 environment
    check confirms that the combination works. If it fails, the owner chooses the alternative.
  - (in principle) A pinned `uv` virtual environment in the project. The RX 570 is not on the
    critical path (torch-directml is a 2024 pre-release).
- Why: Owner answers 2026-10-22. Hardware verified 2026-10-21. The mediapipe 0.10.35 wheel lists
  Python 3.12 as supported (checked 2026-10-22; not installed or tested yet).
- Rejected: Colab as primary (owner preference); upgrading mediapipe mid-project.
- Status: Accepted (roles); the Python/mediapipe pin is conditional on the Day-1 check — passed 2026-10-22 (test_log), so the pin is in effect. Amends the
  compute roles of ADR-0004 and ADR-0009.

## ADR-0017 — 2026-10-22 — Data location, sharing and handling (answers F3, F10, E4)
- Decision:
  - (owner) The full 5,010-video set is inside the project folder on the desktop, at
    `dataset/initial_dataset/SIGN_LANGUAGE_DATA/`, and is gitignored; it is never added to git. The
    50-clip sample in `dataset/initial_dataset/videos/` is committed. The Drive → Colab route of
    ADR-0009 remains allowed.
  - (owner) The GitHub repository is public by the owner's choice, and the owner has permission to
    make the dataset publicly available. Permission for one use does not cover every use: each new
    distribution channel or redistribution (for example a public Kaggle dataset, a paper supplement or
    another platform) needs the owner's explicit OK, and consent, privacy, licence and attribution
    requirements are kept. A formal licence for reuse by others is (TBD — decide with owner).
  - (owner) 50 pilot videos may be copied into `dataset/pilot50_v1/videos/` (gitignored); the
    originals stay untouched.
  - (owner, subject to checks) Derived features — never the original videos — may be uploaded to a
    private Kaggle dataset shared with team members only. Check done 2026-10-22: no project rule
    forbids this.
  - (in principle) Upload minimisation: no video frames or images and no raw 478-point face mesh
    (only body and hand landmarks, 52 face blendshapes, head rotation and masks); an upload manifest
    with SHA-256; an automatic pre-upload check.
  - (in principle) Because the repo is public, a commit is a publication: derived features,
    checkpoints, `work/`, credentials and reviewers' personal data are never committed.
- Why: Owner statements 2026-10-22. Verified: the full set is inside the folder and gitignored
  (2026-10-21); the repo is public (2026-10-22).
- Rejected: Uploading original videos to Kaggle; uploading the raw face mesh.
- Status: Accepted (owner bullets); Accepted in principle (minimisation and commit controls).
  Supersedes ADR-0009's "only the 50-clip sample is in this repo" wording and the video-sharing
  wording kept by ADR-0013.

## ADR-0018 — 2026-10-22 — Split and leakage policy (answers B7, B8, F4; rule for F7)
- Decision:
  - (owner) One visible signer per video. About 4–6 distinct signers, estimated by the owner and
    unverified. Which signer recorded which Index is unknown. No signer identity, gender or other
    demographic attribute is predicted or assumed. No random video split without duplicate and
    sentence-overlap checks.
  - (in principle) One fixed split S1: group-disjoint 80/10/10 by leakage group (same normalised
    sentence ∪ same SHA-256 ∪ shared recorded segments), assigned deterministically by a hash of the
    group key. The test set is reported for in-vocabulary vs OOV items, and for items with vs without
    a minimal-pair sibling in train. The test set is locked and used once for final numbers.
    Leakage tests are automated; a run refuses to start on a split-hash mismatch. The pilot is drawn
    from S1's partitions. S1 is `v0` until the full shared-segment scan, then frozen as `v1`.
  - (in principle) Near-duplicates with different labels: an "edited minimal pair" (retained, one
    group, flagged) if a differing segment exists; a "label conflict" (excluded until resolved) if
    not. Colour cluster: 3456, 3457 and 3458 are retained as one group, with labels provisional until
    the BdSL-competent person checks the endings; 5096, 5100 and 5102 are exact duplicates of them.
  - (owner consequence) All results are reported as signer-dependent. Index blocks are recording
    batches, not signers.
- Why: Measured 2026-10-22: the colour-cluster clips share identical frames for ~70% of their
  length. 1,424 of 1,516 exact-duplicate second copies sit at Index ≥ 4000 (2026-10-21).
- Rejected: Random video split; grouping whole minimal-pair families (removes compositional tests);
  treating Index blocks as signers; clustering signers by face.
- Status: Accepted (owner bullets); Accepted in principle (split mechanics and the F7 rule).

## ADR-0019 — 2026-10-22 — Motion representation and avatar route (answers C1, F5)
- Decision:
  - (owner) MediaPipe Holistic is the landmark-extraction step. A browser VRM avatar (three.js +
    three-vrm) is the route to investigate; Blender is the fallback.
  - (in principle) Motion target: MediaPipe 3D world landmarks (upper body + both hands),
    body-normalised, plus 52 face blendshapes and head rotation, with validity masks, resampled to
    15 fps (configurable). The project writes its own direction-based retargeter; the avatar is a
    CC0 VRM model; a skeleton viewer is always produced. Kalidokit is not a dependency.
- Why: three-vrm 3.5.5 is maintained (2026-07-09, MIT). Kalidokit is deprecated (last release
  2022-02-05) and tied to the legacy MediaPipe API (both checked 2026-10-22). Feasibility counts as
  confirmed only when the Day-5 prototype runs.
- Rejected: Notation avatars (no notation data); SMPL-X fitting (too heavy for the timeline).
- Status: Accepted (owner bullets); Accepted in principle (representation, solver), feasibility
  pending Day 5. Refines ADR-0010 C1.

## ADR-0020 — 2026-10-22 — Evaluation protocol (answers C5; refines ADR-0011)
- Decision:
  - (owner) Text → gloss, gloss → motion and the rendered avatar are evaluated separately; expert
    evaluation where feasible. Never claim correct BdSL grammar or natural signing from low landmark
    error alone. Never claim statistical significance from a handful of pilot items. Never report
    synthetic or mock examples as observations.
  - (in principle) Model A: gloss WER, BLEU-4, chrF (sacreBLEU), exact match, tag accuracy.
    Model B: masked MPJPE and DTW-MJE per body part, duration error, velocity/jerk statistics,
    hand-motion energy ratio, output diversity, compared with B0/B1. Avatar: round-trip angular
    error, FPS, latency, visual checklist. Human (when the BdSL-competent person is available):
    comprehension within minimal-pair families, 1–4 naturalness, gloss correctness. 50-video pilot
    results are labelled "pipeline test". Reported results use 3 seeds and bootstrap confidence
    intervals on the S1 test set.
- Why: Owner requirements 2026-10-22; ADR-0011 direction.
- Rejected: A single automatic score as proof of quality; back-translation with a recogniser trained
  on the same data (circular).
- Status: Accepted (owner bullets); Accepted in principle (metric set).

## ADR-0021 — 2026-10-22 — Housekeeping (answers E2, E3, F8, F9, F11)
- Decision:
  - (owner) The `new_project_intake/` inbox is retired; new owner material is given in chat and
    recorded in `agent_docs/`.
  - (owner) The two "Medical" comparison rows in analysis 07 are removed.
  - (owner) The earlier project `D:\CSE498R\Sign_Language\CSE498R_v2\` is a read-only reference:
    lessons only, no code copied.
  - (owner) Bangla-SGP is not a required dependency.
  - (owner) The empty `misc/pdf/` folder is left alone.
- Why: Owner answers 2026-10-22.
- Rejected: None.
- Status: Accepted. Amends ADR-0005 (inbox part only).

## ADR-0022 — 2026-10-22 — pilot50_v1 held-out selection rule (option B)
- Decision: (owner) Pilot held-out (val/test) clips are chosen after the 40 train clips, preferring
  sentences made only of pilot-train words. A core held-out family sibling that contains unseen
  words is swapped for a free same-split sentence made only of pilot-train words when one exists
  (config `pilot.heldout_prefer_in_vocab: true`, `pilot.heldout_fallback_pool: true`). Each held-out
  clip's unseen words are listed (`unseen_in_pilot_train`). Result for pilot50_v1: 6/10 held-out
  clips use only pilot-train words; 4 keep unseen words.
- Why: Owner choice on 2026-10-22 after seeing both lists. With family siblings only, 1/10 held-out
  clips used only seen words (15 of 676 val/test sentences are covered by the pilot-train
  vocabulary), so the pilot test would mostly measure unknown-word handling.
- Rejected: Option A (family siblings only); a fixed val/test alternation per family (it left some
  families with no eligible sibling).
- Status: Accepted. Refines design doc 04 §F-6 for pilot50_v1; ADR-0018 is unchanged. Pilot
  results remain "pipeline tests".

## ADR-0023 — 2026-10-22 — Feature-extraction mode: MediaPipe VIDEO mode
- Decision: (owner) MediaPipe Holistic runs in VIDEO mode (tracking across the 15 fps grid) for
  feature extraction. The pilot feature set is feat_ver `fa89892d4908`:
  - layout `feat_layout_v1`, 15 fps;
  - the documented default confidence thresholds;
  - mediapipe 0.10.35;
  - model SHA-256 e2dab611…c3f8.
  Full-set extraction will use the same settings when the owner authorises it. The IMAGE-mode pilot
  features (`395e878f9861`) are kept only as the record of the comparison.
- Why: Pilot comparison on 2026-10-22 (50 clips, 4,806 frames per mode). Hand coverage was
  practically equal: any hand 79.5% (VIDEO) vs 79.2% (IMAGE); 18 clips higher, 17 lower, 15 equal.
  Wrist jitter was lower in VIDEO mode: left 15.8 vs 19.6 m/s², right 19.0 vs 24.8 m/s² (`test_log.md`).
- Rejected: IMAGE mode (same coverage, more jitter).
- Status: Accepted. Settles the mode choice left open in design doc 04 §F-8.

## ADR-0024 — 2026-10-22 — G0 v0.1 drafter and the annotation files
- Decision: (owner) Pilot gloss drafts are written by G0 v0.1 with rules R0–R6, including R5: a
  genitive ending is stripped only when the stem is itself a word in the sheet, and the result is
  marked `~`. G0 never reorders words and never guesses a lemma (`?`).
  - Annotation files live in the tracked top-level `annotations/` folder: a commit publishes them,
    and reviewers appear only as codes.
  - Reviewer codes are registered by the owner in `annotations/REVIEWERS.csv` (roles team / expert).
  - `bdsl.cli gloss-validate` accepts a reviewed row only from a registered reviewer, and
    `gloss-draft` never overwrites human-reviewed rows.
  - Model A trains only on reviewed, non-mock rows. If no review is done, the Day 3 options in
    `current_task.md` apply.
- Why: Owner approval of the Day 2 Step 2 plan and its three scope details (2026-10-22); ADR-0015.
- Rejected: G0 without R5 (offered as an option, not chosen).
- Status: Accepted. Implements ADR-0015 for pilot50_v1; the convention itself stays provisional.

## ADR-0025 — 2026-10-22 — Day 3 practice run on fake review data, merged into main
- Decision:
  - (owner) The current `annotations/pilot50_v1_gloss_v01.csv` is test data on purpose: glosses
    derived from the sentence text, no clip watched, `is_mock=true`, notes "TEST DATA … not
    video-verified". It is kept as is; the notes are never rewritten to claim a video check.
  - (owner) A test-only option `--allow-test-data` on `gloss-validate` and `train-text2gloss`
    accepts such rows. It is off by default; without it both commands refuse the data. With it,
    every output is named `TEST_…` and carries `TEST_RUN: true`.
  - (owner) Day 3 Step 1 was run in this TEST mode on branch `test-run-fake-review`. On the owner's
    request, the branch was merged into `main` (merge commit `0eef7c6`, local; not pushed).
  - (owner, rule kept) TEST numbers are never reported as Model A results. The real Model A run
    needs a real video review by a registered reviewer, `is_mock=false`, honest notes, and no test
    option (ADR-0024 unchanged).
- Why: The owner wanted to learn the annotation → validation → training process before the real
  review (owner, 2026-10-22).
- Rejected: Rewriting the notes to say the videos were checked; turning the test option on by default.
- Status: Accepted. Milestone 8 stays open until the real run.

## ADR-0026 — 2026-10-22 — Day 4 Model B feature and loss choices
- Decision:
  - (owner) Upper body = the 9 points named in design doc 04: nose, shoulders, elbows, wrists,
    hips. The "11 points" in the same doc is treated as a counting slip.
  - (owner) MediaPipe "left/right hand" labels are used as given for Day 4; G8 stays open for Day 5.
  - (owner) No pilot clip is excluded for weak hand coverage (G9). Missing hands are masked; gaps
    ≤ 5 frames are interpolated and flagged.
  - (owner) Loss weights: hands ×2, λ_velocity 0.5, λ_length 0.1.
  - (in principle) Hands are wrist-relative: hand world points minus the hand's own wrist. Global
    hand position comes from the body wrist (design doc 04 §C1). Reason: the stored hand world
    points are not hand-centred (measured 2026-10-22, `test_log.md`).
- Why: Owner's go for Day 4 with the AI's recommendations (2026-10-22).
- Rejected: An 11-point set (no 2 extra points were named); excluding weak clips on the pilot.
- Status: Accepted (owner bullets); Accepted in principle (wrist-relative hands).

## ADR-0027 — 2026-10-22 — Day 5 demo setup (answers G11; G5 measured)
- Decision:
  - (owner) The demo shows Model B output and B1 retrieval side by side, each clearly labelled
    (G11).
  - (owner) Avatar: CC0 VRoid `Base_Female.vrm` (VRM 0.x) from opengameart.org, kept in
    `work/models/vrm/` (gitignored, never committed).
  - (owner) Viewer libraries: three 0.186.1 and @pixiv/three-vrm 3.5.5, loaded from jsDelivr at
    runtime (no npm install).
  - (owner) MediaPipe hand labels are used as given, with a mirror toggle in the viewer (G8 stays
    open). The demo sentence is pilot test clip 3246. Text → gloss uses G0. Model B = seed 42 of the
    gloss run `…T133822Z`.
  - (in principle) Our own direction-based retargeter (rt-v1, `src/bdsl/avatar/retarget.py`; the
    same algorithm in `web/avatar_viewer/viewer.js` with the model's own rest directions); One-Euro
    smoothing; a rough blendshape → VRM expression mapping.
- Why: Owner's go for Day 5 with the AI's defaults (2026-10-22); design doc 04 §F-12; ADR-0019.
- Rejected: Kalidokit (deprecated); committing the VRM file.
- Status: Accepted (owner bullets); Accepted in principle (retargeter, smoothing, expression mapping).

## ADR-0028 — 2026-10-23 — kaggle400: 400-video Kaggle experiment — **PROPOSED (not accepted)**
> Written as a proposal at the owner's request ("decisions as PROPOSALS only"). The **(owner)** bullets
> repeat instructions the owner gave in chat on 2026-10-23; the **(proposed)** bullets are the AI's
> technical choices and stay open until the owner confirms them.
- Decision (owner, chat 2026-10-23):
  - Create `kaggle/` with train/val/test folders of 400 videos copied from the full set (originals
    read-only, SHA-256 of every copy checked); target ≈ 320/40/40, group-disjoint, S1 partition kept,
    colour cluster in one split, stratified, minimal-pair families, fixed seed, reason per clip.
  - Upload the 400 videos, features, metadata and the code (`code/` from a clean commit via
    `git archive`) to a PRIVATE Kaggle dataset, team collaborators only, this experiment only — this
    overrides the "features only" rule (ADR-0017 / CLAUDE.md rule 7) for this experiment only.
  - Everything runs on Kaggle, including MediaPipe extraction (notebook 02 on Kaggle CPU; local
    extraction only as a backup).
  - Add GPU (cuda) support; `--max-steps`, `--data kaggle400`, `--stop-after-epochs`, `--set key=value`;
    3 seeds; bootstrap 95% CIs (1,000 resamples over test items); run registry + env.json; refuse a
    result run from a dirty tree or mark it NOT FOR PAPER (answers G13, G14).
  - Train uses train only; val for early stopping/choices; test locked, used once by `evaluate --final`
    with a frozen config and a lock file; notebook 09 only after the lock.
  - Model A on G0 references is reported only as "agreement with the rule glosser (G0 pseudo-gloss)".
  - No `git push`; videos, features, checkpoints, large outputs and credentials are never committed.
- Proposed (AI, needs owner confirmation):
  - Selection details: pool = one representative clip per normalised sentence; 10 val + 10 test
    minimal-pair held-out clips plus their train siblings and "vocabulary support" train clips; greedy
    distribution matching on length bucket, question/negation word lists, orientation, resolution
    bucket and duration quartile; seed 20261023; val/test sentences of the colour-cluster family excluded.
  - Model B config unchanged from the pilot (ADR-0026) except `max_frames` 360 (longest clip 22.1 s).
  - B1 never retrieves an exact copy (same SHA-256) or a known shared-segment partner of the query.
  - Freeze picks the newest finished for-paper run per role with the default configuration; NFP_ /
    DRYRUN_ / overfit runs can never be frozen.
  - The MediaPipe model is downloaded on Kaggle from the pinned URL and checked against its SHA-256
    (nothing from `work/` is uploaded); fallback = a uv Python 3.12 environment with the desktop pins.
  - Split-lock hashes ignore BOM and line endings (owner accepted the line-ending-independent hash).
- Why: owner request for a real, paper-grade Kaggle experiment (2026-10-23); proposal 05 Phases D, H, J,
  L, O (subset version).
- Rejected: moving clips across S1 partitions; uploading `work/`; tuning on test.
- Status: **Proposed** — owner bullets stated in chat; AI bullets await confirmation.

## ADR-0029 — 2026-10-23 — kaggle400 run 1: the final test, its failed first attempt, and what goes into Git
- Decision (owner, chat 2026-10-23):
  - Freeze the runs of notebooks 04/05/06 and run the single TEST evaluation now (G19, option a); report
    Model B as it is, with its damped motion as a measured limitation.
  - Notebook 07 Version 1 crashed (no Internet → no `sacrebleu`) after the code had read the test split in
    memory but before any test number was printed or saved; no lock was written. Run notebook 07 once more
    with the same frozen runs and report the failed attempt openly (option a; the strict alternative — a new
    test set from the 437 unused S1-test clips — was not chosen). A safety stop was added to notebook 07.
  - `kaggle/outputs/env/mediapipe_route.json` (contains the owner's Kaggle username) stays out of Git.
  - One local commit of the run-1 results, the notebook-07 safety stop and the notes; no push.
- Applied rule (ADR-0017, not a new decision): checkpoints, `.npz` features/motion, videos and
  `motion_real.json` / `motion_B1.json` (landmarks derived from real people's recordings) stay on the desktop.
- Why: test results must never influence choices — no test result existed before Version 2, and the frozen
  configuration did not change; transparency about the failed attempt (`kaggle/outputs/RUN1_NOTES.md`).
- Status: **Accepted** (owner). ADR-0028 (technical choices) is still PROPOSED (G16).



---

## ADR-0030 — 2026-11-11 — versions overview ও version-aware local demo

- Status: **Proposed**। Owner implementation/copy/documentation-এর প্রতিটি gate অনুমোদন করেছেন; এই ADR final করার স্পষ্ট confirmation এখনো পাওয়া যায়নি।
- Owner requirements (chat): original files রেখে শুধু copies; overview names `pilot50` ও `k400`; raw videos/engineering runs overview-তে নয়; `k600` folder/data এখন তৈরি নয়, শুধু how-to; public git-এ heavy artifacts নয়।
- Proposed/implemented layout: `versions/README.md`, `pilot50/`, `k400/`, `HOW_TO_ADD_NEW_VERSION.md`, `RUN_AND_SHOW.md`। মূল execution inputs original `work/` ও `kaggle/`-এ থাকবে।
- Proposed/implemented demo interface: `--data` default `pilot50`; `--out-root` ছাড়া পুরোনো `work/demo/` output path। Split-layout demo config-এ `paths.demo_data_root` ও `paths.demo_state_root`; k400 full state = `${project_root}/kaggle/work/downloads/run1/k400`। Existing training roots বদলানো হয়নি।
- Code লিখিত: version/run identity, split/input/vocab/standardizer/checkpoint fingerprints; CPU `map_location`; train-only B1 sources; fresh output folder allocation। New resolver ও tests আছে; execution acceptance **not run**।
- Hash design: `config.py::_hashable_view` পুরো `paths` section বাদ দেয়; নতুন demo keys সেখানেই। Saved k400 training hash অপরিবর্তিত থাকার runtime regression test **not run**; success দাবি করা হয়নি।
- Measured evidence: Gate 4-এ 1,899 copied files / 907,101,104 bytes; 1,899/1,899 SHA-256 identical; mismatch 0। Required 30 checkpoints + 12 metrics/run JSON-ও মেলে। Gate 5-এ পাঁচটি documentation file তৈরি হয়েছে।
- Runtime acceptance: owner PC-তে pytest, pilot “আমি স্কুল যাই” seed 42 regression, k400 val Index 912 “আমার নানা অনেক ভালো” seed 42 demo ও viewer checks বাকি; assistant Python চালাবে না। Final evaluation/notebook 07 আবার চলবে না।
- Future work: compatible split/G0 artifacts থাকলে নতুন data config দিয়ে demo version যোগের ব্যবস্থা লিখিত; tests **not run**। বর্তমান training CLI শুধু `pilot50`/`kaggle400`; k600 selection/training-এর পরিকল্পনা আলাদা, এখন **not started**।
- Existing evidence limits অপরিবর্তিত: pilot review rows fake; G0REF rule-glosser agreement only; B0 শক্ত baseline; k400 coordinate gains-এর সঙ্গে damped motion; small-scale/signer-dependent; expert validation নেই। কোনো নতুন research result বা model decision যোগ হয়নি।
- Git: `/versions/` ignore line শুধু প্রস্তাবিত; owner নিজে যোগ করবেন। এই session-এ git add/commit/push হয়নি।


---

## ADR-0031 — Canonical version state and notebook consolidation

- Date: 2026-11-11.
- Status: Accepted for the local layout/move implementation (owner requested consolidation instead of copies, then approved the exact move/path-fix plan with go). Runtime acceptance and duplicate removal remain pending.
- Supersedes: ADR-0030's Proposed copy-only overview goal; the historical entry is preserved.
- Decision: pilot50 state/notebooks belong in versions/pilot50/; k400 state/notebooks/helpers belong in versions/k400/. Root src/configs/web are shared, not pilot50-only. Shared model assets/full-set index have one canonical shared/ location. Version-specific defaults route new demo/training outputs to their own state roots.
- Safety boundary: preserve raw-video folders/upload ZIP, experiment settings, checkpoints, saved run metadata and final-test lock. Keep engineering/superseded evidence separate. Only reviewed hash-identical redundant copies may be removed after owner PC acceptance. No git mutation or dependency changes.
- Evidence: 1,388 moves verified; runtime tests not run by assistant.
- Future limit: no k600 folder/data/config now. Compatible future demo roots resolve generically; a full k600 training workflow still needs implementation/approval. No research/model/evaluation decision changed.


---

## ADR-0031 implementation note — 2026-11-11

The owner-approved local consolidation has been implemented and its requested duplicate cleanup executed after owner PC tests/demo evidence and independent viewer/hash checks. Exact removals: 2,053 reviewed redundant files; 194 verified-empty directories. No additional data/model/evaluation policy changed. The publishing/ignore policy and future full k600 training remain unresolved; no git mutation was performed.

---

## ADR-0032 - 2026-11-28 - FinalSheet2 is the real dataset gloss source

- Decision (owner, chat): Treat `dataset/initial_dataset/FinalSheet2.xlsx` as the real gloss source for
  every dataset subset/version derived from this corpus. Join `Names` to video `<Index>.mp4` by
  `Index`; preserve spelling, workbook bytes and source videos.
- Evidence: MEASURED workbook inspection found 5,010 data rows, 5,010 unique Index values, zero empty
  Names values, and exact agreement with 5,010 raw-video filenames. The named columns are Names and
  Index; a third header is blank. No separate text/gloss pair is present.
- Provenance: "real dataset gloss" is the owner's annotation designation. It does not assert that an
  independently documented expert review occurred. Do not invent reviewer identities or approval.
- Historical boundary: G0 transformations stay automatic pseudo-glosses, mock annotation records stay
  mock, and TEST/G0REF scores retain their original reference definitions. Existing checkpoints and
  old results are not retroactively changed by a documentation amendment.
- Consequence: A new input/target adapter and the separate Model A task need discussion and later
  implementation; no code/data mutation is authorised by the Phase 0 inspection alone.
- Supersedes: conflicting source-designation assumptions and mandatory review prerequisites in
  ADR-0014/0015/0024/0025 for new work on this owner-confirmed source. Their historical evidence and
  the rule against fabricated human/expert review remain valid.
- Status: Accepted (owner requirement, not independent linguistic validation).

## ADR-0033 - 2026-11-28 - Remove legacy blocking conditions; retain current explicit workflow gates

- Decision (owner, chat): "no blocking condition apply for any things." Do not impose inherited project
  blockers on newly authorised work, including a gloss-review requirement, minimum reviewed-pair
  threshold, clean-tree prerequisite, the old assistant-Python restriction, or the old owner-PC
  post-cleanup-test handoff. Technical issues are recorded and addressed, not turned into new
  administrative prerequisites.
- Current explicit scope: The same owner request says Phase 0 only now; wait between later phases
  as instructed, get approval of proposal 06, and implement one approved step per go.
  Install/download/upload/commit/push still require explicit OK; source data is never overwritten.
- Evidence rules retained by the owner: use validation for tuning and test once after freeze; no
  fabricated results/reviews/citations; no new work/raw videos/features/checkpoints/personal data
  in public commits. Unknown or failed technical checks must not be called successful.
- Implementation boundary: Documentation changes now do not remove executable guards. Record current
  code/policy differences for the fix-first discussion and amend code only in an approved step.
  Dirty provenance must still be recorded honestly; historical dirty runs are not relabelled clean.
- Supersedes: prior administrative prerequisites in current_task/session handoffs, the review gates
  referenced by ADR-0024/0025, and ADR-0028's clean-tree refusal requirement for future authorised work.
  Preserves the explicit phase/action gates and test protocol in the owner's newer request.
- Status: Accepted (owner working-policy amendment).

## ADR-0034 - 2026-11-28 - Staged full-dataset comparison requirements and tracking

- Decision (owner, chat): Start with Phase 0 inspection only, then Phase 1 fix-first list; Phase 2
  topic-by-topic discussion; Phase 3 proposal 06 and approval; Phase 4 one implementation step per go;
  Phase 5 a ready-to-upload Kaggle package.
- Requirements: Generated motion and rendered video for Bangla input; compare candidate motion models
  on the full eligible corpus while retaining Model B/B0/B1; three seeds, confidence intervals,
  motion/text metrics where meaningful and subset analysis; side-by-side real-reference/model panels;
  semantic nearest-sentence retrieval; optional Gradio/Streamlit UI; free Kaggle workflow.
- Candidate architectures are discussion options, not decisions: attention RNN, Progressive
  Transformer, pretrained Bangla encoder plus motion decoder, diffusion/VQ-VAE. This reopens
  feasibility assessment of candidates previously set aside, without selecting them.
- Source facts must come from current evidence: the existing corpus is not uniformly 10-30 seconds;
  the saved manifest has 3,456 video hashes but 3,378 normalized sentences. These are different counts.
- New Kaggle package scope: approved derived features, no raw videos or raw face mesh, upload hashes,
  pinned source, requirements/configs, model/evaluation/rendering notebooks and exact operation/recovery
  instructions. The earlier kaggle400 raw-video exception does not authorise raw videos in this package.
- Communication: Simple Banglish chat; all files/code/plans in English. End every reply with done,
  running/pending, and next step plus needed owner input.
- Tracking: PROGRESS.md, current_task/changelog, decisions/open_questions/test_log and an ignored
  work/registry.csv with run/model/seed/config/data/split/feature/code/metrics/status provenance.
  Continue numbering after existing ADR-0031; do not reuse 0028-0031.
- Full requirement record: `agent_docs/full_dataset_workflow_requirements.md`.
- Status: Accepted requirements/process. No final model set, changed renderer, deadline or new
  full-dataset split/training protocol has been selected.

## ADR-0035 - 2026-11-28 - Synthetic Bangla inputs paired with original gloss, without blanks

- Decision (owner): No separate normal-Bangla input sentences exist (option B). Generate synthetic
  Bangla inputs from unique Names glosses, retaining Index, original gloss and sentence in a separate
  FinalSheet2_paired.xlsx. Model A's intended direction is Bangla_Sentence -> original Names gloss.
- Latest owner amendment: Never invent information, subjects, actions, objects or context. For short,
  incomplete or uncertain glosses, retain a normalized near-copy; do not force a complete sentence
  or leave blanks. Correct grammar only where the expressed structure supports it.
- Required type: expanded for grammar/structure correction, same_as_gloss for retained/near-copy
  content. Supply the complete same_as_gloss review list and random samples for later manual review.
- Reporting (owner): Declare the inputs synthetic. Report split counts and WER/BLEU separately for
  expanded and same_as_gloss; near-copy rows can inflate overall Model A scores. Human/expert/video
  review and natural-human-input generalization must not be fabricated.
- Split (owner): Duplicate-aware, block-disjoint assignment; related duplicates stay in one split.
  Implementation details of the saved draft are evidence in PHASE2_DISCUSSION_PLAN.md, not a newly
  confirmed final study freeze or a signer/session-disjoint claim. Test is still used once after freeze.
- Supersedes: The owner's earlier absolute rule that input and target can never be the same, and
  the interim preference to leave uncertain meanings blank. The latest near-copy exception governs.
- Scoped authorisation: The owner explicitly requested this data-generation step and Phase 2 plan
  update now. It does not authorise new model code/training, proposal 06 approval, or dependency,
  upload or Git actions. Source workbook/videos and historical experiment identities remain unchanged.
- Status: Accepted owner requirements. Independent linguistic validation remains unperformed.

## ADR-0036 - 2026-11-28 - Count existing Model B within the learned motion-model total

- Decision (owner): On the explicit count/scope question, the owner said "follow ewcommendation".
  Accept the recommendation: the requested three or four learned motion models INCLUDE existing
  Model B. B0 mean motion and B1 retrieval remain additional comparison baselines.
- Boundary: This confirms how the requested model count is interpreted. It does not select the
  remaining architectures, fix the final count at three versus four, or count Model A as a motion
  model. It does not approve new training, downloads or proposal 06.
- Next: Establish the actual deadline and current compute constraints, then assess the remaining
  candidate families during Phase 2. Training time, available quota and final architecture set remain
  UNKNOWN. Continue one topic at a time without asking for Phase 2 permission again.
- Status: Accepted owner scope decision; no model experiment or new performance claim.

## ADR-0037 - 2026-11-28 - One-week delivery window

- Constraint (owner): In response to the deadline question, the owner answered "1 week".
  Treat a one-week available delivery window as confirmed, rather than the old assumed deadline.
- Calendar interpretation (ESTIMATE): Using 2026-11-28 in Asia/Dhaka as the discussion date gives
  a planning endpoint around 2026-12-05. The exact institutional submission/defense date and cutoff
  time remain UNKNOWN; the owner confirmed a window, not a precise timestamp.
- Consequence: Assess the remaining model families against this window and current compute. The
  existing Model B remains inside the requested three/four learned models (ADR-0036), with B0/B1
  additional. No model family, seed reduction, evaluation shortcut or deadline-completion guarantee
  is selected by this answer. Training/extraction duration and current Kaggle quota remain UNKNOWN.
- Next: Ask current account-specific Kaggle GPU availability and remaining quota, one topic at a
  time. Then discuss a feasible model-set recommendation. No reminder or future job was requested.
- Status: Accepted owner time constraint; not proposal 06 approval or implementation authorisation.

## ADR-0038 - 2026-11-28 - Current owner-reported Kaggle GPU budget

- Resource constraint (owner): Free Kaggle account shows "GPU 30h available of 30h" on 2026-11-28.
  Evidence classification: MEASURED account-UI snapshot reported by the owner; not independently
  verified through an account/API session by the assistant. Use this current available budget,
  rather than assuming that the October snapshot is still valid.
- UNKNOWN: exact currently offered/allocated GPU, VRAM, realized throughput and account reset time.
  Do not infer dual-GPU use or a particular accelerator from the quota text. Do not budget on an
  unconfirmed future reset, an additional account or paid compute.
- Boundary: Combined with the one-week window (ADR-0037), this informs the Phase 2 feasibility
  discussion. It does not select the proposed learned model set, reduce the required seeds, approve
  a dependency/model download, or authorise training/test evaluation or proposal 06 implementation.
- Status: Accepted owner resource constraint. Remaining model recommendations are PROPOSED only.

## ADR-0039 - 2026-11-28 - Select the recommended three learned motion families

- Decision (owner): The owner answered "Recommended" to the explicit A/B model-set question.
  Select option A: existing Model B NAR Transformer architecture, M1 attention BiGRU-based motion
  seq2seq, and M2 compact Progressive Transformer-style adaptation. B0 mean motion and B1 retrieval
  remain additional baselines. Model A remains the separate synthetic Bangla-to-Names front end.
- Evaluation requirement retained: three seeds for each learned motion family; ESTIMATE planned
  motion-training count is nine runs. No reduction of eligible full-corpus data or evaluation is
  authorised by the one-week window or the model choice.
- Scope: Frozen BanglaBERT-small is not a required fourth model for this delivery. Other candidate
  families remain future options; this is not a scientific claim that they cannot work on this data.
- Technical boundary: Family set is accepted. Exact architecture sizes, duration/stopping details,
  sequence-length handling, losses/selection settings and quotas are not finalised by this answer.
  The Progressive Transformer is an adaptation to project features, not a claimed faithful published
  reproduction. Existing G0 checkpoints/results are not re-labelled as new Names-conditioned training.
- Authorisation boundary: No implementation, training, downloads or proposal 06 approval implied.
  Continue Phase 2 on intended rendered output; avatar-based scope remains accepted unless the
  owner explicitly changes it. Other unresolved topics and per-step approvals still apply.
- Status: Accepted family selection; implementation specifics pending later approved plan.

## ADR-0040 - 2026-11-28 - Select the VRM-avatar comparison deliverable

- Decision (owner): The owner chose "A - Recommended" in the rendering A/B question. Use the 3D
  VRM avatar route for this delivery, with the same avatar/camera/render settings for all selected
  motion models, labelled model panels, real-video reference and a skeleton debug view.
- Reference rule retained: use an exact matching sentence's real video when available; otherwise
  clearly label the nearest-sentence reference. Retrieval is not paired ground truth. All model
  panels must use the same rendering/retargeting policy; do not disguise duration errors by stretching.
- Scope: Photorealistic generated-human video is not selected. No new likeness-generation use,
  generative-model download or extra GPU pipeline is authorised by this avatar choice.
- Implementation boundary: Current viewer/export code is an existing starting point, not a completed
  multi-model automatic comparison. Codec/automation/settings, local real-reference assembly under
  derived-only Kaggle scope, and exact commands belong in the later approved proposal/steps.
- Evidence boundary: Rendering does not establish linguistic BdSL correctness or intelligibility.
  Independent video/human review remains unperformed; source data and historical results unchanged.
- Status: Accepted output choice, consistent with ADR-0007/0019. No implementation/training,
  dependency/upload/Git action or proposal 06 approval implied. Next topic is long-sequence handling.

## ADR-0041 - 2026-11-28 - Preserve complete sentence/video pairs with length-aware batching

- Decision (owner): The owner chose "A - Recommended" to the full-sequence versus aligned-cut
  question. Preserve each complete source sentence/gloss/video pairing and timing. Batch similar
  durations together, use variable-length padding/masks and smaller batches for long clips.
- Data boundary: No arbitrary sentence/video cuts, invented chunk labels, silent text/motion
  truncation or dropping long clips merely to satisfy inherited pilot limits. Source videos stay
  unchanged. Retaining a complete pair does not constitute an independent linguistic validation.
- Implementation implications: Address token/time positions and inherited inference caps in the
  later approved pipeline step. Exact batch sizes, accumulation, stopping/safety limits and memory
  strategy remain proposal 06 details. Use train/validation for tuning, predicted durations at
  inference, and report safety-limit hits rather than hiding clipping or using held-out target lengths.
- Scope: An aligned-segmentation annotation task is not selected for this delivery. The decision
  does not claim all source clips have perfect sign boundaries or that full-data GPU fit is measured.
  Runtime/memory and feature-readiness remain UNKNOWN; retain the existing seed/evaluation requirements.
- Authorisation boundary: No code/config/data mutation, feature extraction, training, download,
  upload or Git action authorised by this choice alone. Continue Phase 2 on reviewer availability.
- Status: Accepted length-handling strategy; exact implementation and proposal 06 approval pending.

## ADR-0042 - 2026-11-28 - Owner reports BdSL reviewer availability

- Owner answer: "A" to the actual availability question, whose option A states that a BdSL-competent
  reviewer is available during the delivery window. Record availability as OWNER-REPORTED.
- Evidence boundary: This is not a completed review, independent qualification verification or a
  rating. Exact reviewer role/count, review time, Bangla-text review capability, rubric, sample size
  and agreement protocol remain UNKNOWN/TBD. Do not invent names, qualifications or approvals.
- Next plan requirement: Include a genuine human-review protocol and actual review log in proposal
  06. Report claims only for what is actually reviewed, and keep text-pair quality distinct from
  sign-video meaning/intelligibility. Test-output review must not become test tuning.
- Privacy/scope: No personal identifiers/contact details are required in public tracking. No reviewer
  was contacted or given data by the assistant; sharing/contact permissions are not inferred.
- Historical/data boundary: Existing synthetic pairs, sample forms and G0/mock artifacts remain
  unchanged; human/video review status stays NOT_PERFORMED until actual evidence is recorded.
- Status: Accepted owner resource/availability report; no new review prerequisite, implementation,
  training, upload or proposal 06 approval. Next Phase 2 topic is planned Kaggle contents/audience.

## ADR-0043 - 2026-11-28 - Owner-only private Kaggle package scope

- Decision (owner): The owner chose A to the concrete package contents/access question. The new
  package is PRIVATE and accessible only to the owner's account. No team collaborator or public
  access is selected for this new package; old k400 sharing/settings are not changed.
- Accepted planned categories: derived motion features and masks/timestamps; original Names gloss,
  synthetic Bangla_Sentence/Sentence_Type, Index and split/block metadata; sanitized QC/provenance/
  hashes; pinned code, configs, requirements, notebooks and guide. Preserve synthetic-label provenance.
- Exclusions retained: no raw source video/image frames, raw dense face mesh, credentials or
  personal reviewer details. Source data stays unchanged and excluded local artifacts stay out of
  public Git. This scope is not a claim of anonymity or a completed export/schema/hash audit.
- Action boundary: This is package-design scope only. No dataset creation, external upload,
  permission/invitation change, contact or Git action now. Actual upload still requires the later
  explicit OK on the prepared, reviewable file list and verified hashes.
- Status: Accepted contents/audience for future packaging. No proposal 06 implementation/training
  approval implied. Next is the optional direct-text-to-motion ablation scope.

## ADR-0044 - 2026-11-28 - Supply all remaining planning together now

- Owner instruction: supply everything together immediately, superseding serial remaining Phase 2
  questions. Provide one full proposal 06 review draft with all recommendations and step contracts.
- Remaining optional defaults/settings stay PROPOSED, not individually confirmed: direct ablation,
  UI, retrieval encoder, technical settings, review protocol and resource schedule.
- Deliverable: research/design_proposals/06_full_dataset_kaggle_execution_plan.md and a local
  review bundle of the plan/existing paired artifacts. Not an implemented training/Kaggle package.
- Boundary: prior source/data/model/render/seed/privacy choices retained. Plan/per-step approvals
  and explicit install/download/upload/commit/push permissions are not cancelled.
- Status: Accepted working-format/delivery amendment. Next is one consolidated plan review;
  implementation begins with P01 only after the relevant owner approval/go.

## ADR-0045 - 2026-11-28 - Approve proposal 06 and begin P01 after the Kaggle walkthrough

- Context: the owner requested an explanation of notebook delivery, Kaggle operation, result return
  and local demonstration before another approval prompt. The explanation and English walkthrough
  were supplied, ending with the explicit plan/P01 request. The owner then replied "go . giver me all".
- Decision: accept consolidated proposal 06 and its presented defaults/settings as the execution plan;
  authorise P01 foundations now. All ESTIMATE settings/budgets remain estimates, not measured outcomes.
  Retain the accepted model/data/seed/avatar/private-derived-data scope and current phase order.
- Adopted defaults: omit extra direct-input motion training; optional local Gradio after core work;
  frozen/pinned LaBSE reference retrieval subject to its separate model-download permission;
  independent back-translation only when genuinely feasible, otherwise NOT_RUN with reason.
- Scope: current working-source snapshots, line-ending/hash policy, compatible per-seed registry,
  new Names-source nonblocking policy API, safe B1 empty-pool handling, final-state/hash ordering,
  current-path command documentation and actual verification. The paired-source reader/training
  integration remains P02 and later steps; it is not implemented merely by this approval.
- Action boundary: no package installation, model/data download, upload, video copy, commit or push
  is authorised by this reply. Do not infer that "all" cancels the owner's explicitly retained
  one-step-per-go requirement. Finish/report P01 before another implementation step.
- Status: accepted plan/P01 authorisation. Actual execution evidence and failures belong in the test
  log and P01 report, not this decision record. No model result or completed human review inferred.

## ADR-0046 - 2026-11-28 - Authorise P02 through P13 as one implementation batch

- Owner instruction: "P02 theke p13 sob ek sathe dao go", with an initial explanation of when
  Kaggle notebooks and upload/training guidance will be supplied.
- Decision: authorise the approved P02-P13 implementation scope together, superseding individual
  go prompts inside that range. Continue dependent work/checks without requesting another go
  between these parts. Record each part's actual source/runtime/result status separately.
- Delivery sequence retained: model/data/evaluation/render foundations P02-P13; optional UI P14;
  tested Kaggle notebook/package delivery P15; operational upload/resume/return guide P16.
  No calendar delivery guarantee is inferred; extraction/training/runtime remains measured later.
- External boundary: no installation, model/data download, upload, collaborator access change,
  video copying, commit or push is authorised. Use already available local assets/dependencies.
- Research boundary: source workbooks remain unchanged; training/selection use train/validation.
  Final-test execution still requires a complete verified freeze and deliberate once-only attempt
  invocation; do not consume it while implementing or debugging. Untrained outputs/reviews are
  never invented. The batch go does not claim models/data/features are already ready.
- Scope status: accepted batch authorisation. P01 cumulative checks remain PASS; later outputs
  are implemented/verified only when actual artifacts/checks exist.

## ADR-0047 - 2026-11-28 - Continue all remaining implementation, including notebook delivery

- Owner instruction after the interrupted connection: retry access and finish all parts; subsequent
  retries preserve that authorisation. This extends ADR-0046's implementation scope through P16,
  including the optional local UI source, Kaggle package/notebooks and operating guide.
- Do not ask for another per-part go. Preserve original Names/synthetic/type/split/model/seed/VRM
  choices, immutable source data and honest source-versus-runtime status.
- Broad access permission is not a completed execution result. Actual technical launch/connection
  failures remain documented; unrun tests/training, nonexistent packages and reviews are not PASS.
- No installation, model/data download, upload, video copying, commit or push is performed merely
  to claim completion. Deliberate final-test invocation still follows a concrete frozen study and
  persistent PC attempt; no test is consumed during implementation or verification.
- Status: accepted implementation-scope extension. Runtime acceptance, actual packaging and research
  outcomes depend on their measured execution, not this decision entry.

## ADR-0048 - 2026-11-29 - Authorise reversible cleanup of unused work files

- Owner instruction: create a junk folder and move unneeded files from D:/sign_avatar_cse498r/work
  there so the owner can delete them later.
- Decision: authorize reversible moves of inspected generated/superseded work items into work/junk;
  this instruction does not authorize deletion now. Preserve current datasets, verified packages,
  experiment state, source data, useful provenance/logs and sources needed for report rebuilding.
- Scope: work directory only, exact move map and content hashes retained. Do not change permissions
  or move uncertain/reparse targets to force completion. No model/split/seed/research design change.
- Status: accepted owner cleanup authorization. Actual item counts/results belong in the test log
  and cleanup manifest. The proposed Kaggle dataset title is not recorded as an accepted decision.

## ADR-0049 - 2026-12-14 - Local Lab PC track for preparation, training, evaluation and the avatar app

- Owner instruction (chat, 2026-12-14): build a portable `lab_pc/` folder that is copied by USB to an
  Ubuntu Lab PC with an RTX 3090, a Core i9 and internet, where the raw videos already are.
- Decision (owner): MediaPipe preparation runs again on the Lab PC; training, evaluation and a local
  avatar app run there too. App: English UI, Bangla input through the Ubuntu keyboard, Python's
  built-in web server on localhost, no Gradio, FastAPI or cloud, exact dataset-reference matching
  only. Demo, dataset-reference and trained-model outputs must be clearly labelled, and the app must
  work before and after training. Human evaluation is optional and never blocking. No Git steps in
  the Lab PC documents. No blind NVIDIA driver upgrade. Any change to the research method, split or
  models must be explained and approved first.
- Effect: amends ADR-0016 (compute) by adding the Lab PC as a training platform. Kaggle repair/V2 is
  paused, not cancelled. Which platform gives the official full-study results and owns the single
  final-test attempt is not decided (open question G27).
- Not owner decisions: the implementation choices LPD-02 to LPD-10 in `lab_pc/agent/DECISIONS.md`
  (for example keeping the frozen Windows split by default, and the RTX 3090 batch settings). They
  can be changed; research-affecting ones need the owner's approval.
- Status: Accepted (owner).
## ADR-0050 - 2026-12-14 - Plain English only

- Owner instruction (chat, 2026-12-14): "Do not write anything in Banglish. Use plain, easy English
  in all explanations and project documentation."
- Decision: chat and all project documents use plain, easy English. Bangla is used only for app
  input/output and dataset content.
- Supersedes: the "Simple Banglish chat" rule in ADR-0034 and the "Speak in simple Banglish in chat"
  line in the root CLAUDE.md. On the owner's go (2026-12-14) that CLAUDE.md line now says plain
  English only.
- Status: Accepted (owner).

## ADR-0051 - 2026-12-15 - Lab PC audit and safe fixes authorised

- Owner instruction (chat, 2026-12-15): audit `lab_pc/` against the actual Lab PC (Ubuntu 24.04.5,
  two RTX 3090, driver 580.196.07, no nvcc), "I explicitly authorize you to inspect and make
  necessary, safe changes to the project code and configuration", then guide setup, training,
  evaluation and the app step by step.
- Limits stated by the owner: no unnecessary rewrite; no change to architectures, labels, the
  evaluation protocol, the splits or hyperparameters without explanation; no test-set use without
  explicit approval; keep MediaPipe; delete no files or results; do not modify videos; no commit or
  push without asking; no package install, driver upgrade or full training before showing the plan;
  ask first for destructive, research-altering, expensive or irreversible steps.
- Effect: the 2026-12-15 changes in `lab_pc/` (GPU choice, two-job locking, storage checks, guide)
  were made under this authorisation. GPU strategy and storage layout are agent choices LPD-11 to
  LPD-13 in `lab_pc/agent/DECISIONS.md`, not owner decisions.
- Status: Accepted (owner).

## ADR-0052 - 2026-12-15 - Lab PC delivery: one command, professional UI, Lab-PC-only folder, MediaPipe 0.10.35

- Owner instructions and answers (chat, 2026-12-15): the owner only copies the `lab_pc` code and does
  all setup on the Lab PC, and **cannot send Lab PC output back**, so everything must be delivered at
  once. Answers to four questions: (1) MediaPipe: "use stable version" (0.10.35 kept; the newest
  release is 1.4.0); (2) UI: clean professional redesign without the "not verified as correct BdSL"
  subtitle, the "trained on Bangla only" error and the "ENGINEERING TEST MODELS ... meaningless"
  banner; a short input message and a model-status pill instead; (3) no Windows-PC mentions in the
  `lab_pc` guide and notes; (4) one command plus a short guide.
- Effect: `lab_pc/run_all.sh` + `src/labpc/pipeline.py` (setup, automatic video search, checks and
  tests, then preparation, GPU check, training on both GPUs and the validation report in the
  background; resumable; never freeze or final test); redesigned `web/app`; `data/reference_windows`
  renamed `data/research_reference`; build-PC notes and evidence kept in
  `agent_docs/lab_pc_build_history/`. Research method, split, models and settings unchanged.
- The study freeze and the one-time final test stay separate owner decisions.
- Status: Accepted (owner).

## ADR-0053 - 2026-12-16 - Lab PC is the official full-study platform; data locations; manual guide

- Owner instructions (chat, 2026-12-16, "Lab PC - Complete Local Training, Backup, UI Setup, and
  End-to-End Project Requirements"):
  - **G27:** the Lab PC is the platform for the complete official workflow: training, evaluation,
    the final test and result generation. The owner asked to verify this against the records and
    not to change the final-test protocol or the one-attempt rule.
  - **G28:** the owner copies the raw videos by hand into a folder of the Lab PC project; the AI names
    the folder and the place of FinalSheet2.
  - **G29:** "Save for now": keep the manual setup steps as a file in `lab_pc`; do not execute the
    Lab PC setup for the owner.
  - The `lab_pc/Keggel 400/` folder (kaggle400 run 1 notebooks and outputs) is a reference for the
    earlier training; the full Kaggle V1 workflow is not repeated.
- Verification against the records: ADR-0049 had left G27 open; LPD-10 (agent default) already
  made the Lab PC ledger the authority; the Kaggle full-study repair and V2 kits are NOT_RUN and the
  full-study final test was never attempted, so no test attempt was used and no Kaggle result
  competes; the kaggle400 test (2026-10-23, ADR-0029) belongs to a separate, earlier experiment.
- Decision: G27 answered as above. The protocol is unchanged: the test set is used once in total,
  after the study freeze, never for tuning; validation is used for every choice. The Kaggle
  full-study path stays paused and never runs a final test for this study. G28: the videos go into
  `lab_pc/data/raw_videos/` (all 5,010 `<Index>.mp4` files, directly in the folder; the default
  `video_dir`); `FinalSheet2.xlsx` and its companion spreadsheets already ship in
  `lab_pc/data/metadata/`. G29: `lab_pc/docs/MANUAL_SETUP_GUIDE.md`.
- Implementation choices made under ADR-0051 to support this (agent, `lab_pc/agent/DECISIONS.md`
  LPD-17 to LPD-19, not owner decisions): a second final-test record outside lab_pc
  (`~/.local/share/bdsl_lab_pc/final_test_attempts/`, refusal only); a read-only "Study results"
  view in the app and `./export_results.sh`; expected video names read from the shipped spreadsheets
  (fixes a bug: the code expected `0.mp4 ... 5009.mp4`, but the Index numbers are 0-332 and
  784-5460); an SHA-256 check of the shipped spreadsheets. Research method, split, models, settings
  and training-code identity unchanged.
- Status: Accepted (owner).

## ADR-0054 - 2026-12-17 - Lab PC starts from the raw videos and FinalSheet2 only; fresh split; junk folder

- Owner instructions and answers (chat, 2026-12-17):
  - "FinalSheet2.xlsx is real meaning for each video": the `Names` column is the meaning of each
    video (the study's gloss). No new human-written Bangla meanings will be supplied.
  - The dataset is only the raw videos and FinalSheet2.xlsx; all preprocessing happens on the Lab PC
    ("i dont want do anything here all things happens in lab pc"). If a new column is needed, the
    Bangla sentence for each line is generated; it need not follow the November 2026 rules ("you can
    make unique sentence for each sentence to matching").
  - Split: "no keep previous one make sure all things clean way can do in lab pc": the Lab PC makes
    its own split; the November 2026 split (`data/research_reference`) is not kept.
  - Files no program needs go into `lab_pc/junk_lab_pc/`, to be deleted before the folder is given to
    the owner's RA: the `Keggel 400` folder and its note, the older overlapping guides
    (`UBUNTU_GUIDE.md`, `LAB_PC_EXECUTION_GUIDE.md`), the Lab PC AI notes (`CLAUDE.md`, `agent/`), and
    the November data files.
  - FinalSheet2.xlsx stays exactly as it is (SHA-256 `15348b36...ad64c`); any other version is refused.
- Implementation (agent, within these answers):
  - `lab_pc/src/labpc/sentences.py` + `sentence_rewrites.json`: one Bangla input sentence per
    different meaning, made by fixed rules that never add words. They are the November 2026 rules
    ported to Python; the port reproduces all 3,378 November sentences and types exactly. New:
    different meanings always get different sentences (37 near-duplicate meanings keep their own
    words), and such near-duplicates are linked so the split keeps them in one set. 348 hand-written
    fixes are keyed by the meaning text. Result: 1,541 expanded / 3,469 same_as_gloss rows; fingerprint
    `a36a390f...e970`, checked on the Lab PC by `./verify.sh --env` (row "Model A input sentences").
  - `lab_pc/src/labpc/inputs.py`: new first preparation step "inputs"; writes `inputs/pairs.xlsx`,
    `inputs/draft.csv` and `inputs/INPUTS.json` in the workspace; the research modules read them
    unchanged. `split_policy: recompute` (default changed in `bdsl/settings.py`).
  - Earlier-experiment exclusion kept (research-preserving default, explained to the owner):
    `lab_pc/config/prior_exposure.yaml` lists the 485 videos used by kaggle400 (400), pilot50 (50) and
    the public 50-clip sample (50); a group containing one never goes to the test set.
  - Engineering subset chosen from FinalSheet2 and video durations (one video per meaning, at most
    6 s), no reference file needed. Export also copies `inputs/` and `config/prior_exposure.yaml`.
  - The lab_pc AI notes were copied to `agent_docs/lab_pc_build_history/agent_notes_2026-12-16/`
    before they moved to the junk folder.
- Not changed: models, losses, settings (`config/study.yaml`), MediaPipe settings, the 208-value
  representation, the evaluation, and the test-once protocol (ADR-0053). The November split was
  never used for any result, so no test data was used up.
- Status: Accepted (owner).
## ADR-0055 - 2026-12-17 - Lab PC folder names; Kaggle 400 reference kept; short README

- Owner answers (chat, 2026-12-17): rename "both and also lab_pc"; keep the Kaggle 400 folder and
  move it out of the junk folder; keep the rest of the junk folder for now (nothing deleted); replace
  the README with a short one (what to do, which command, where to type it).
- Done (names chosen by the agent, as the owner asked "give a good name"):
  - `lab_pc/` -> `bdsl_avatar_lab/` (the Lab PC path becomes `~/bdsl_avatar_lab`). No program depends
    on the folder name (the root is found by `pyproject.toml`, name `bdsl-lab-pc`); all guide, message
    and comment text updated. Not renamed: `config/lab_pc.yaml`, the `labpc` code package, the
    home-folder final-test record `~/.local/share/bdsl_lab_pc/`.
  - `lab_pc/junk_lab_pc/` -> `bdsl_avatar_lab/old_unused_files/` (git-ignored; every file in it also
    exists elsewhere: agent_docs/lab_pc_build_history, work/paired_dataset, versions/full_v1, Git).
  - `Keggel 400` -> `bdsl_avatar_lab/kaggle400_run1_reference/` (out of the junk folder; git-ignored;
    the former `docs/KAGGLE_400_REFERENCE.md` is now its README).
  - `bdsl_avatar_lab/README.md` rewritten as a short start page; the manual guide stays the detail.
- The Lab PC guide tells an owner with an older copy to run `mv ~/lab_pc ~/bdsl_avatar_lab` once.
- Later the same day (owner: "remove what not need make it short"): `docs/` reduced to 5 guides
  (`MANUAL_SETUP_GUIDE.md`, `TROUBLESHOOTING.md`, a new short `APP_GUIDE.md` for Ubuntu, a new one-page
  `HOW_IT_WORKS.md`, `OFFICIAL_RESULTS_AND_FINAL_TEST.md`); the longer guides went to
  `old_unused_files/docs/` (nothing deleted); `CHANGES_FROM_MAIN.md` and `COPIED_FROM_MAIN.json` moved
  to `src/bdsl/`. `tests/` stays: `./verify.sh` and `bash run_all.sh` step C run it on the Lab PC.
- Status: Accepted (owner).