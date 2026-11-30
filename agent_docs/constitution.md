# constitution.md — The Project Constitution

> This is the stable core of the project. It changes very rarely. If something here needs to change,
> record it as a decision in `decisions.md`. Everything else must obey this file.

---

## Active owner amendment - 2026-11-28

ADR-0032 to ADR-0045 and full_dataset_workflow_requirements.md supersede conflicting older
policy below. FinalSheet2.xlsx Names/Index is the owner-confirmed real dataset gloss source
for every subset of this corpus. No independent expert review is inferred, and historical
G0/mock provenance is preserved. Legacy blocking conditions are not prerequisites to authorised
work; actual errors and uncertainty are recorded honestly. The current phase sequence, explicit
action permissions, source-data protection, public artifact exclusions and test-once rule remain
the owner's requirements. Chat is simple Banglish; files/code/plans are English.

Current work: proposal 06 approved and P01 authorised (ADR-0045); cumulative P01 checks PASS;
await P02 owner go. No plan reapproval required. Current exact handoff/report supersedes
the older planning-stage details below. The owner-authorised synthetic paired workbook was created
under work/paired_dataset/ with no blanks and separate expanded/same_as_gloss types (ADR-0035).
Source data stays unchanged. No independent video/human review or new training result is claimed.
Model families selected (ADR-0039): Model B, attention BiGRU and compact Progressive Transformer
adaptation, with B0/B1 additional. ADR-0040 confirms VRM-avatar/common settings, real reference and
skeleton debug. ADR-0041 confirms complete sequences with length-aware batching; exact settings
remain later. ADR-0042 records owner-reported BdSL reviewer availability, not completed review.
ADR-0043 confirms private owner-only derived feature/text/code package scope; actual upload later.
ADR-0044 requested consolidated planning; ADR-0045 accepts proposal 06 and its defaults and starts
P01. Later steps/actions still require their go. Honest failed/unrun checks are not labelled PASS.
The older prototype descriptions below are historical, not the current execution handoff.

## 1. Purpose (one paragraph)

The project **"Bangla Text-to-Bangla Sign Language (BdSL) Translation Using a 3D Avatar"** investigates
how Bangla text can be converted into Bangla Sign Language and shown through a 3D avatar. It is an
initial, research-based project by a beginner ML/NLP team. The deliverable is a report, a literature
review, a trained model and results, aimed at a publishable research paper (ADR-0007). The literature
review is complete (ADR-0012); the research design was approved in principle on 2026-10-22
(ADR-0014–0021), and the current phase is the 5-day prototype, run one owner-approved step at a time. Who the end users are is
**(TBD — decide with owner)**.
The project must always stay grounded in evidence and owner decisions. It must never present guesses,
proposals or future plans as facts or completed work.

## 2. Non-negotiable rules

1. **No invented facts.** Only the repo and the owner are sources of project facts. Unknowns are marked
   "(TBD — decide with owner)" or asked about. *Why:* the owner requires accuracy over speed, and a
   wrong "fact" in these docs spreads into every later session.
2. **The owner makes the design decisions.** The AI may research, compare and recommend, but it never
   locks in the pipeline, model, dataset strategy, sign representation, avatar technology, training or
   evaluation method. *Why:* the design is intentionally open during the research phase (ADR-0002).
   *Enforced by:* nothing goes into `decisions.md` as Accepted without the owner's explicit yes.
3. **Evidence, owner requirements, proposals and future work stay labelled and separate.** *Why:* the
   paper analyses contain many AI-written recommendations that could be mistaken for decisions.
4. **Not a medical project; no dialect focus** (ADR-0003). The wrong medical/dialect context blocks
   were removed from analyses 01–08 (ADR-0012); remaining mentions are genuine paper findings.
5. **AI does not read `research/papers/*.pdf`** (ADR-0006). Use `research/paper_analyses/`.
6. **Uncertain file operations need the owner's go.** No moving, renaming or deleting files when the
   reason is uncertain.
7. **Never commit secrets or credentials.** *(Conservative default — kept by owner, ADR-0013.)*
8. **Dataset sharing follows ADR-0017.** The repository is public by the owner's choice and the owner
   has permission to make the dataset public (2026-10-22). Each *new* channel or form of
   redistribution (e.g. a public Kaggle dataset, a paper supplement) still needs the owner's explicit
   OK; consent, privacy, licence and attribution requirements are kept; uploads of derived features
   follow ADR-0017's minimisation rules. *Why:* the clips show real, identifiable people, and
   permission for one use does not cover every use.

## 3. Scope & major pieces (how it fits together)

**Owner-confirmed (ADR-0007):**
- **Input:** a Bangla text sentence. Speech input is out of scope.
- **Output:** BdSL, shown by a 3D avatar. Sign → text is out of scope.
- **Translation:** sentence-level, handling BdSL grammar/word order — not word-by-word lookup.
- **Data role (ADR-0008):** the team's videos are primarily training data; extracted pose/landmarks feed
  the sign-generation model; a held-out evaluation split is reserved.
- **Extraction step (ADR-0010, ADR-0019):** MediaPipe Holistic.

**Approved in principle on 2026-10-22 (ADR-0014–0021):** Bangla → gloss (Model A) → motion
(Model B) → retargeted VRM avatar; annotation layers; split policy; evaluation protocol; compute
roles. Technical specifics may be revised from evidence, only with the owner's OK. Still open:
`open_questions.md` §G.

**What exists today (evidence):**
- A completed literature base: 6 papers, 6 per-paper analyses and 2 comparisons (`research/`), plus
  4 design documents (`research/design_proposals/`; `01`–`03` proposals, `04` approved in principle).
- A team-owned dataset (ADR-0008): Bangla sentence sheets, the full 5,010-video set inside this
  project folder at `dataset/initial_dataset/SIGN_LANGUAGE_DATA/` (desktop, gitignored), and a
  committed 50-clip sample in `dataset/initial_dataset/videos/` (ADR-0017).

**Build order:** the 5-day prototype in `milestone_log.md`, then the one-month plan in
`research/design_proposals/04_…` §G.

## 4. Hard constraints (the box we build inside)

- **Zero budget.** Free tools, data and services only. *(Owner-confirmed 2026-09-27; reason not
  stated.)*
- **Compute (ADR-0016):** the desktop (Ryzen 5 3500X, ~24 GB RAM, AMD Radeon RX 570) holds the full
  dataset and runs data work and MediaPipe extraction on CPU; Kaggle is the primary training
  platform; Google Colab (T4 GPU, ~15 GB VRAM, ~12 h session limit) is the fallback; the laptop is
  for code and small samples.
  - *Unverified notes from the paper analyses (not facts yet):* Colab has no display, so desktop GUI
    tools cannot render there, and the RX 570 may have poor GPU-compute (ROCm) support. Verify these
    before relying on them.
- **Language:** Bangla (primary). The sign language is BdSL.

## 5. Realistic expectations (so we don't fool ourselves)

Points the paper analyses raise repeatedly (evidence from the literature, not project results):
- **BdSL resources are scarce.** The largest BdSL sign corpus found so far (IsharaKotha, 3,823 signs)
  is not confirmed to be publicly available. The public SiGML set found is small (~90–94 classes).
- **Word-by-word lookup is not full translation.** No analysed paper spells out BdSL grammar or
  word-order rules (paper 05 says it uses some but never lists them). Sentence-level quality was lower
  than word-level quality where both were measured (`07` §8).
- **Evaluation is weak across the field.** None of the analysed papers used an automatic or objective
  metric for signed output; results were human-judged. Credible evaluation likely needs BdSL-fluent
  people, which takes time to arrange.
- **Non-manual signals** (facial expressions and similar grammatical cues) were missing, unused, or not
  BdSL-specific in the analysed systems (`07` §8).
- Evaluation will combine human evaluation (experts / deaf signers / interpreters) with an automatic
  metric (ADR-0011). The exact metric and protocol are **(TBD — decide with owner)**. "It runs" is not
  success.
