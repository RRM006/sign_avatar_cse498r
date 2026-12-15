"""Which NVIDIA GPU a Lab PC command uses.

The training code uses exactly one GPU per process (PyTorch's "cuda:0"). It has no multi-GPU
training. This module decides which physical card is "cuda:0", BEFORE PyTorch starts, by setting
two environment variables:

    CUDA_DEVICE_ORDER=PCI_BUS_ID    GPU numbers match the numbers nvidia-smi shows
    CUDA_VISIBLE_DEVICES=<number>   the process sees exactly one GPU

Why exactly one visible GPU:
  - The GPU that drives the desktop (often GPU 0) is left alone when another card is free.
  - A checkpoint stores one random-number state per visible GPU. With one visible GPU, a run that
    was started on one card can be resumed on the same or on the other card.
  - Two training jobs (one per card, different models) never touch each other's GPU.

Setting (config/lab_pc.yaml):  hardware.gpu: auto | 0 | 1 | ...
  auto   the card with the least memory in use when the command starts
  N      the card with number N in nvidia-smi
A CUDA_VISIBLE_DEVICES value you set yourself is always respected.
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys

MARK = "LABPC_GPU_CHOICE"  # set after a choice, so child processes do not choose again


def list_gpus(timeout: int = 20):
    """[{index, name, memory_used_mib, memory_total_mib, utilization_pct}] from nvidia-smi,
    [] when nvidia-smi runs but lists nothing, None when there is no working nvidia-smi."""
    exe = shutil.which("nvidia-smi")
    if not exe:
        return None
    try:
        out = subprocess.run([exe, "--query-gpu=index,name,memory.used,memory.total,utilization.gpu",
                              "--format=csv,noheader,nounits"], capture_output=True, text=True, timeout=timeout)
    except (OSError, subprocess.TimeoutExpired):
        return None
    if out.returncode:
        return None
    gpus = []
    for line in out.stdout.strip().splitlines():
        parts = [p.strip() for p in line.split(",")]
        if len(parts) < 5:
            continue
        try:
            gpus.append({"index": int(parts[0]), "name": parts[1], "memory_used_mib": int(float(parts[2])),
                         "memory_total_mib": int(float(parts[3])),
                         "utilization_pct": int(float(parts[4])) if parts[4].replace(".", "", 1).isdigit() else 0})
        except ValueError:
            continue
    return gpus


def parse_setting(value):
    """'auto' or a whole number >= 0. Raises ValueError with a plain message."""
    if isinstance(value, str) and value.strip().lower() == "auto":
        return "auto"
    if isinstance(value, bool):
        raise ValueError("hardware.gpu must be auto or a GPU number such as 0 or 1")
    try:
        number = int(str(value).strip())
    except ValueError:
        raise ValueError("hardware.gpu must be auto or a GPU number such as 0 or 1") from None
    if number < 0:
        raise ValueError("hardware.gpu must be auto or a GPU number such as 0 or 1")
    return number


def pick(gpus, setting):
    """(index, reason) for a parsed setting and an nvidia-smi list. Pure function (tested)."""
    if setting == "auto":
        if len(gpus) == 1:
            return gpus[0]["index"], "the only GPU"
        # Least memory in use; then least busy; then the higher number (the desktop is usually on GPU 0).
        best = min(gpus, key=lambda g: (g["memory_used_mib"], g["utilization_pct"], -g["index"]))
        return best["index"], "chosen automatically: least memory in use"
    known = [g["index"] for g in gpus]
    if setting not in known:
        raise ValueError(f"GPU {setting} was requested (hardware.gpu or --gpu), but this PC has GPU number(s) {known} "
                         "(see nvidia-smi). Use one of those numbers, or auto.")
    return setting, "set in hardware.gpu" if setting is not None else ""


def select(setting="auto", override=None, env=None, gpus=None) -> dict:
    """Choose the GPU and set the environment. Must run before PyTorch initializes CUDA.

    Returns {"index": N or None, "reason": text, "gpus": [...], "env_set": bool}.
    """
    env = os.environ if env is None else env
    if env.get(MARK):
        return {"index": env.get("LABPC_GPU_INDEX"), "reason": env[MARK], "gpus": None, "env_set": False}
    if env.get("CUDA_VISIBLE_DEVICES") not in (None, ""):
        env.setdefault("CUDA_DEVICE_ORDER", "PCI_BUS_ID")
        reason = f"CUDA_VISIBLE_DEVICES={env['CUDA_VISIBLE_DEVICES']} was set by you; kept"
        env[MARK] = reason
        return {"index": env["CUDA_VISIBLE_DEVICES"], "reason": reason, "gpus": None, "env_set": False}
    value = parse_setting(override if override is not None else setting)
    if override is not None and value != "auto":
        reason_prefix = "set with --gpu"
    else:
        reason_prefix = None
    gpus = list_gpus() if gpus is None else gpus
    if not gpus:
        return {"index": None, "reason": "no NVIDIA GPU found by nvidia-smi", "gpus": gpus or [], "env_set": False}
    if "torch" in sys.modules:
        torch = sys.modules["torch"]
        if getattr(torch, "cuda", None) is not None and torch.cuda.is_initialized():
            return {"index": None, "reason": "PyTorch had already started CUDA; GPU choice not applied",
                    "gpus": gpus, "env_set": False}
    index, reason = pick(gpus, value)
    reason = reason_prefix or reason
    env["CUDA_DEVICE_ORDER"] = "PCI_BUS_ID"
    env["CUDA_VISIBLE_DEVICES"] = str(index)
    env["LABPC_GPU_INDEX"] = str(index)
    env[MARK] = reason
    return {"index": index, "reason": reason, "gpus": gpus, "env_set": True}


def describe(choice: dict) -> str:
    """One plain line for the log, e.g. 'GPU: number 1, NVIDIA GeForce RTX 3090 (18 MiB in use); ...'."""
    if choice["index"] is None:
        return f"GPU: none selected ({choice['reason']})"
    gpus = choice.get("gpus") or []
    chosen = next((g for g in gpus if str(g["index"]) == str(choice["index"])), None)
    if chosen is None:
        return f"GPU: {choice['index']} ({choice['reason']})"
    others = [f"GPU {g['index']} {g['memory_used_mib']} MiB in use" for g in gpus if g is not chosen]
    text = (f"GPU: number {chosen['index']}, {chosen['name']} ({chosen['memory_used_mib']} of "
            f"{chosen['memory_total_mib']} MiB in use) - {choice['reason']}")
    return text + (f". Not used by this command: {', '.join(others)}" if others else "")
