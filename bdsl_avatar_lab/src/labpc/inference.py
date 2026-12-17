"""Text -> gloss -> motion -> avatar motion files, using the trained checkpoints.

What the app shows is always labelled by kind:
  model      a prediction of a trained checkpoint (Model A gloss -> motion family)
  reference  MediaPipe landmarks of the recorded dataset video whose Bangla sentence matches the
             input exactly (real data, not a prediction)
  demo       a procedural test motion (not sign language)
Nothing is substituted: if a model is missing or cannot handle the input, the app says so.
"""
from __future__ import annotations

import re
import threading
import time
from collections import Counter
from pathlib import Path

import numpy as np

from bdsl.full.common import MOTION_LABELS, MOTION_MODELS, digest, norm, read_csv, save_json, yes

from .common import context, read_json

BANGLA = re.compile(r"[ঀ-৿]")


class InputError(ValueError):
    """A problem with the user's input, shown as a normal message (not a crash)."""


class Engine:
    def __init__(self, lab_config=None, work_dir=None, device=None):
        self.lab_config, self.work_dir = lab_config, work_dir
        self.ctx = context(lab_config=lab_config, work_dir=work_dir)
        self.device_setting = device or self.ctx.settings["app"]["device"]
        self.seed = int(self.ctx.settings["app"]["seed"])
        self.lock = threading.Lock()
        self.data = None
        self.models = {}
        self.model_errors = {}
        self.runs = {}
        self.problems = []
        self.loaded_at = None
        self.load()

    # ---------------------------------------------------------------- loading
    def _data_ready(self):
        freeze = self.ctx.source("data/DATA_FREEZE.json")
        return freeze.exists() and read_json(freeze).get("status") == "READY" and \
            self.ctx.source("preprocessing/PREPROCESS.json").exists()

    def load(self):
        from bdsl.device import resolve_device
        from bdsl.full.dataset import Data
        from bdsl.full.evaluation import choose_runs
        from bdsl.full.training import load_run
        self.device, self.device_note = resolve_device(self.device_setting)
        self.data, self.models, self.model_errors, self.runs, self.problems = None, {}, {}, {}, []
        kind = self.ctx.out / "WORKSPACE_KIND.json"
        self.workspace_kind = read_json(kind)["kind"] if kind.exists() else "study"
        if not self._data_ready():
            self.problems.append("The dataset is not prepared yet (run ./prepare_dataset.sh). Only the demo works.")
            self.loaded_at = time.strftime("%H:%M:%S")
            return
        try:
            self.data = Data(self.ctx)
        except Exception as exc:
            self.problems.append(f"Prepared data could not be loaded: {exc}")
            return
        train = self.data.rows("train")
        reps = [r for r in train if yes(r["model_a_rep"])]
        self.input_counts = Counter(w for r in reps for w in r["bangla_norm"].split())
        self.gloss_counts = Counter(w for r in train for w in r["gloss_norm"].split())
        self.blend_names = [str(n) for n in self.data.feature(train[0]["sha256"])["blend_names"].tolist()]
        self.features = {r["sha256"]: r for r in read_csv(self.ctx.source("data/features.csv"))}
        self.runs = choose_runs(self.ctx, require_all=False)
        for name in ("model_a", *MOTION_MODELS):
            key = f"{name}:{self.seed}"
            if key not in self.runs:
                self.model_errors[name] = "not trained yet"
                continue
            try:
                model, meta = load_run(self.ctx, self.ctx.source(self.runs[key]["path"]), self.data, self.device)
                self.models[name] = (model, meta)
            except Exception as exc:
                self.model_errors[name] = f"{type(exc).__name__}: {exc}"
        self.loaded_at = time.strftime("%H:%M:%S")

    def status(self):
        def info(name):
            if name in self.models:
                meta = self.models[name][1]
                return {"loaded": True, "run_id": meta["run_id"], "epochs": meta.get("epochs"),
                        "engineering": bool(meta.get("engineering_check") or meta.get("engineering_subset"))}
            return {"loaded": False, "reason": self.model_errors.get(name, "dataset not prepared")}
        return {"workspace": str(self.ctx.out), "workspace_kind": self.workspace_kind,
                "data_ready": self.data is not None, "seed": self.seed,
                "device": str(self.device), "device_note": self.device_note, "device_name": self._device_name(),
                "models": {name: {"label": MOTION_LABELS.get(name, "Model A (Bangla to gloss)"), **info(name)}
                           for name in ("model_a", *MOTION_MODELS)},
                "vocabulary": {"bangla_words": len(self.data.bangla) - 4, "gloss_words": len(self.data.gloss) - 4}
                if self.data is not None else None,
                "problems": self.problems, "loaded_at": self.loaded_at,
                "final_test_complete": self._final_complete()}

    def _device_name(self):
        """'NVIDIA GeForce RTX 3090' on a GPU, 'CPU' otherwise (shown in the app footer)."""
        if self.device.type != "cuda":
            return "CPU"
        try:
            import torch
            return torch.cuda.get_device_name(self.device)
        except Exception:  # noqa: BLE001 - informational only
            return "GPU"

    def _final_complete(self):
        p = self.ctx.source("state/FINAL_TEST_STATE.json")
        return p.exists() and read_json(p).get("state") == "COMPLETE"

    # ---------------------------------------------------------------- helpers
    def _motion(self, x, mask, label, meta):
        from bdsl.avatar.export import build_motion
        motion, roundtrip = build_motion(x, mask, self.ctx.config["fps"], self.blend_names, label, meta,
                                         self.ctx.config["render"]["smooth"])
        return motion, roundtrip

    def examples(self, count=8):
        """Validation sentences (never test) whose words are all known, for quick testing."""
        if self.data is None:
            return []
        rows = [r for r in self.data.rows("val", text=True) if all(w in self.data.bangla.stoi for w in r["bangla_norm"].split())]
        rows.sort(key=lambda r: digest(["examples", r["index"]]))
        return [{"text": r["bangla"], "gloss": r["gloss"], "index": r["index"]} for r in rows[:count]]

    def reference(self, text):
        from bdsl.full.features import load_feature
        from bdsl.full.reference import exact_matches
        matches, pool = exact_matches(self.ctx, text)
        if not matches:
            return {"status": "none", "pool": pool,
                    "message": "No matching dataset sentence."}
        r = matches[0]
        video = Path(self.ctx.settings["dataset"]["video_dir"]) / r["video_relpath"]
        out = {"status": "exact", "index": r["index"], "split": r["split"], "bangla": r["bangla"], "gloss": r["gloss"],
               "sentence_type": r["sentence_type"], "aliases": [m["index"] for m in matches], "pool": pool,
               "video_url": f"/media/video/{r['index']}.mp4" if video.is_file() else None,
               "video_missing": not video.is_file()}
        sha = r["sha256"]
        feature_path = self.ctx.source(f"features/by_sha/{sha}.npz")
        if sha in self.features and feature_path.exists():
            d = load_feature(feature_path)
            motion, _ = self._motion(d["x"], d["mask"], f"REFERENCE: dataset video {r['index']} (MediaPipe landmarks)",
                                     {"kind": "reference", "index": r["index"], "not_model_output": True})
            out.update(motion=motion, frames=len(d["x"]), seconds=round(len(d["x"]) / self.ctx.config["fps"], 2),
                       hand_coverage=round(float(d["mask"][:, 1:3].any(1).mean()), 3))
        return out

    def allowed_video(self, index):
        """Only videos that the app may show as references (train/val; all splits after the final test)."""
        if self.data is None or not re.fullmatch(r"\d+", str(index)):
            return None
        pools = ("train", "val")
        rows = [r for sp in pools for r in self.ctx.rows(sp)]
        if self._final_complete():
            self.ctx._final_access = True
            try:
                rows += self.ctx.rows("test", final=True)
            finally:
                self.ctx._final_access = False
        for r in rows:
            if r["index"] == str(index):
                p = Path(self.ctx.settings["dataset"]["video_dir"]) / r["video_relpath"]
                return p if p.is_file() else None
        return None

    # ---------------------------------------------------------------- main entry
    def generate(self, text: str) -> dict:
        from bdsl.full.training import predict_motion, predict_text
        from bdsl.models.text2gloss import UNK
        limit = int(self.ctx.settings["app"]["max_input_chars"])
        if not isinstance(text, str) or not text.strip():
            raise InputError("Please enter a Bangla word or sentence.")
        if len(text) > limit:
            raise InputError(f"Please shorten the text to at most {limit} characters.")
        normalized = norm(text)
        if not normalized:
            raise InputError("Please enter a Bangla word or sentence.")
        if not BANGLA.search(normalized):
            raise InputError("Please enter text in Bangla.")
        if self.data is None:
            raise InputError("The models are not available yet. Use Play demo to preview the avatar.")
        started = time.perf_counter()
        with self.lock:
            words = normalized.split()
            if len(words) > self.data.policy["source_token_guard"]:
                raise InputError("Please enter a shorter sentence.")
            word_info = [{"word": w, "known": w in self.data.bangla.stoi, "training_count": self.input_counts.get(w, 0)}
                         for w in words]
            unknown = [w["word"] for w in word_info if not w["known"]]
            notices = []
            result = {"input": {"raw": text, "normalized": normalized, "words": word_info, "unknown": unknown,
                                "known_count": len(words) - len(unknown)},
                      "reference": self.reference(text), "models": [], "gloss": None, "notices": notices,
                      "seed": self.seed, "workspace_kind": self.workspace_kind}
            if unknown:
                notices.append(f"Not in the vocabulary, so not signed: {' '.join(unknown)}")
            if "model_a" not in self.models:
                result["status"] = "no_model"
                result["message"] = "The translation model is not trained yet." + \
                    (" Showing the dataset reference." if result["reference"]["status"] == "exact" else "")
                return self._finish(result, started)
            if not result["input"]["known_count"]:
                result["status"] = "not_translatable"
                result["message"] = "None of these words are in the vocabulary. Please try another sentence."
                return self._finish(result, started)
            model_a, meta_a = self.models["model_a"]
            prediction = predict_text(model_a, self.data, {"bangla_norm": normalized}, self.device)
            tokens = prediction["tokens"]
            gloss_unknown = [t for t in tokens if t not in self.data.gloss.stoi or self.data.gloss.stoi[t] == UNK]
            result["gloss"] = {"tokens": [{"token": t, "training_count": self.gloss_counts.get(t, 0)} for t in tokens],
                               "text": " ".join(tokens), "guard_hit": prediction["guard_hit"],
                               "run_id": meta_a["run_id"], "unknown_tokens": gloss_unknown}
            if prediction["guard_hit"]:
                notices.append("The gloss reached its maximum length and may be incomplete.")
            if not tokens:
                result["status"] = "empty_gloss"
                result["message"] = "No gloss could be produced for this sentence. Please try another sentence."
                return self._finish(result, started)
            gloss = " ".join(tokens)
            for name in MOTION_MODELS:
                entry = {"name": name, "label": MOTION_LABELS[name], "kind": "model"}
                if name not in self.models:
                    entry.update(available=False, reason=self.model_errors.get(name, "not trained yet"))
                    result["models"].append(entry)
                    continue
                model, meta = self.models[name]
                t0 = time.perf_counter()
                p = predict_motion(model, self.data, {"gloss_norm": gloss}, self.device, gloss=gloss)
                x = p["x"]
                if not np.isfinite(x).all() or x.shape[1] != 208:
                    entry.update(available=False, reason="the model produced an invalid motion")
                    result["models"].append(entry)
                    continue
                mask = np.ones((len(x), 4), bool)
                motion, roundtrip = self._motion(x, mask, f"MODEL: {MOTION_LABELS[name]}",
                                                 {"kind": "model", "run_id": meta["run_id"], "seed": self.seed,
                                                  "gloss": gloss, "synthetic_training": True})
                entry.update(available=True, run_id=meta["run_id"], frames=len(x),
                             seconds=round(len(x) / self.ctx.config["fps"], 2), stop=p.get("stop"),
                             guard_hit=bool(p["guard_hit"]), engineering=bool(meta.get("engineering_subset")),
                             inference_seconds=round(time.perf_counter() - t0, 2), motion=motion,
                             roundtrip_mean_deg={k: (v or {}).get("mean_deg") for k, v in roundtrip.items()})
                if p["guard_hit"]:
                    notices.append(f"{MOTION_LABELS[name]}: output stopped at the 60-second limit.")
                result["models"].append(entry)
            result["status"] = "ok" if any(m.get("available") for m in result["models"]) else "no_motion_model"
            if result["status"] != "ok":
                result["message"] = "The motion models are not trained yet."
            return self._finish(result, started)

    def _finish(self, result, started):
        result["seconds"] = round(time.perf_counter() - started, 2)
        result["created"] = time.strftime("%Y-%m-%d %H:%M:%S")
        folder = self.ctx.path(f"app_outputs/{time.strftime('%Y%m%d_%H%M%S')}_{digest(result['input']['raw'])[:8]}")
        save_json(folder / "result.json", result)
        result["saved_to"] = str(folder)
        return result
