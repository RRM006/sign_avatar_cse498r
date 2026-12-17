"""A procedural avatar TEST motion for the app before any data or model exists.

It is NOT sign language and NOT a model output: a hand-written wave of the right arm, a small head
turn, blinks and a mouth movement, expressed in the same 208-value frame format as real features,
so it goes through the same smoothing and retargeting as model predictions. Hands are marked
absent (the avatar's fingers stay at rest) because no real hand shape is invented.
"""
from __future__ import annotations

import math

import numpy as np

# The 52 MediaPipe face blendshape names, in MediaPipe's output order (checked against real
# feature files by tests/test_app.py).
BLENDSHAPES = [
    "_neutral", "browDownLeft", "browDownRight", "browInnerUp", "browOuterUpLeft", "browOuterUpRight",
    "cheekPuff", "cheekSquintLeft", "cheekSquintRight", "eyeBlinkLeft", "eyeBlinkRight", "eyeLookDownLeft",
    "eyeLookDownRight", "eyeLookInLeft", "eyeLookInRight", "eyeLookOutLeft", "eyeLookOutRight", "eyeLookUpLeft",
    "eyeLookUpRight", "eyeSquintLeft", "eyeSquintRight", "eyeWideLeft", "eyeWideRight", "jawForward", "jawLeft",
    "jawOpen", "jawRight", "mouthClose", "mouthDimpleLeft", "mouthDimpleRight", "mouthFrownLeft",
    "mouthFrownRight", "mouthFunnel", "mouthLeft", "mouthLowerDownLeft", "mouthLowerDownRight",
    "mouthPressLeft", "mouthPressRight", "mouthPucker", "mouthRight", "mouthRollLower", "mouthRollUpper",
    "mouthShrugLower", "mouthShrugUpper", "mouthSmileLeft", "mouthSmileRight", "mouthStretchLeft",
    "mouthStretchRight", "mouthUpperUpLeft", "mouthUpperUpRight", "noseSneerLeft", "noseSneerRight"]

# Body points (shoulder-width units, centred on the shoulder midpoint; MediaPipe world axes:
# +x = the person's left, +y = down, +z = away from the camera). Order: nose, L/R shoulder,
# L/R elbow, L/R wrist, L/R hip.
REST = np.array([[0.0, -0.75, -0.25], [0.5, 0.0, 0.0], [-0.5, 0.0, 0.0], [0.62, 0.85, 0.05], [-0.62, 0.85, 0.05],
                 [0.66, 1.65, -0.02], [-0.66, 1.65, -0.02], [0.3, 1.8, 0.0], [-0.3, 1.8, 0.0]])


def _ease(u: float) -> float:
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


def demo_frames(fps: float = 15.0, seconds: float = 6.0) -> tuple[np.ndarray, np.ndarray]:
    """(T, 208) raw frames and (T, 4) part masks (body and face present, hands absent)."""
    n = int(round(seconds * fps))
    x = np.zeros((n, 208), np.float32)
    jaw, blink_l, blink_r = (BLENDSHAPES.index(k) for k in ("jawOpen", "eyeBlinkLeft", "eyeBlinkRight"))
    for t in range(n):
        s = t / fps
        lift = _ease(s / 1.0) * (1 - _ease((s - 4.6) / 1.0))       # raise, hold, lower
        body = REST.copy()
        elbow = np.array([-0.95, 0.35, -0.15])
        wrist = np.array([-1.0 + 0.22 * math.sin(2 * math.pi * 1.2 * s), -0.45, -0.25])
        body[4] = (1 - lift) * REST[4] + lift * elbow
        body[6] = (1 - lift) * REST[6] + lift * wrist
        x[t, 0:27] = body.reshape(-1)
        face = np.zeros(55, np.float32)
        face[jaw] = 0.25 * max(0.0, math.sin(2 * math.pi * 0.8 * s))
        blink = 1.0 if (s % 2.5) < 0.15 else 0.0
        face[blink_l] = face[blink_r] = blink
        face[52] = 12.0 * math.sin(2 * math.pi * 0.25 * s)          # yaw (degrees)
        face[53] = 3.0 * math.sin(2 * math.pi * 0.5 * s)            # pitch
        x[t, 153:208] = face
    mask = np.zeros((n, 4), bool)
    mask[:, 0] = True
    mask[:, 3] = True
    return x, mask


def demo_motion(fps: float = 15.0, smooth: dict | None = None) -> dict:
    from bdsl.avatar.export import build_motion
    x, mask = demo_frames(fps)
    motion, roundtrip = build_motion(x, mask, fps, BLENDSHAPES, "DEMO: procedural avatar test motion",
                                     {"kind": "demo", "not_sign_language": True, "not_model_output": True}, smooth)
    return {"kind": "demo", "label": "Avatar preview",
            "badge": "Preview animation (not sign language)", "motion": motion, "frames": len(x),
            "seconds": round(len(x) / fps, 2), "roundtrip_deg": roundtrip}
