# Architecture

```
Raw videos (dataset.video_dir, read-only)      Spreadsheets (data/metadata)    Windows reference split
        │                                              │                       (data/reference_windows)
        ▼                                              ▼                              │
 prepare: pairs → manifest (SHA-256, OpenCV) → split (leakage blocks + frozen policy) ◄┘
        → extract (MediaPipe Holistic, parallel processes, 15 fps) → qc → freeze → preprocess
        ▼
 workspace/features/by_sha/*.npz  (208 values/frame + 4 part masks + diagnostics)
        ▼
 train: Model A (Bangla→gloss)  |  Model B · Attention BiGRU · Progressive (gloss→motion)   × seeds 42/43/44
        ▼                                       workspace/runs/<model>/seed<N>/<run>/best.pt
 evaluate: baselines B0/B1/copy, validation report, freeze, one-time final test
        ▼
 app (src/labpc/server.py, localhost) ─ Engine: normalize → Model A → each motion model
        → de-standardize → One-Euro smoothing → retarget (bdsl.avatar.export.build_motion)
        → JSON motion → browser (web/app + web/avatar/vrm_panel.js, three.js + three-vrm, VRM avatar)
```

## Packages

| Path | Role | Identity rule |
|---|---|---|
| `src/bdsl/` | research pipeline (data, features, models, training, evaluation, protocol, retargeting) | training-code files define trained models; evaluation files are pinned at the freeze |
| `src/labpc/` | Lab PC tools: settings use, checks, GPU choice (`gpu.py`), prepare/train/evaluate launchers, inference engine, demo, server, status, verify | free to change |
| `web/app/` | app page (input, controls, panels, info) | free to change |
| `web/avatar/vrm_panel.js` | side-effect-free avatar player (same retargeting algorithm as the main project's viewer) | free to change |
| `config/` | `lab_pc.yaml` machine settings; `study.yaml` research; `extraction.yaml` MediaPipe | study/extraction = research settings |
| `scripts/`, `*.sh` | installers and launchers (bash, Ubuntu) | free to change |

## Important behaviours

- Every output carries its kind: model / reference / demo / engineering. See docs/APP_GUIDE.md.
- Test rows are reachable only through `evaluate_final` after a freeze and a ledger ticket.
- One preparation job per workspace (`workspace/.prepare.lock`). Training locks per model
  (`workspace/.train_<model>.lock`, 2026-12-15), so two jobs may train different models at once
  (one per GPU); `registry.csv` writes hold `registry.csv.lock`.
- GPU choice (2026-12-15): `python -m labpc` sets `CUDA_DEVICE_ORDER=PCI_BUS_ID` and
  `CUDA_VISIBLE_DEVICES=<one card>` before PyTorch starts (`hardware.gpu` / `--gpu`). Each process
  sees one card as `cuda:0`; checkpoints then hold one CUDA random-number state and resume on either card.
- Engineering subsets live in `workspace/subsets/subset_N/` with `SUBSET.json`; they can never use the test set.
