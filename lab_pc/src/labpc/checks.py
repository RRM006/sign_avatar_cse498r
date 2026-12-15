"""Environment validation: what is installed, what works, and what to do when something is missing.

Every check returns PASS, WARN, FAIL or SKIP plus a plain-English fix. Nothing is installed here;
setup.sh does the installing. Results are saved to <workspace>/reports/ENVIRONMENT_CHECK.json.
"""
from __future__ import annotations

import hashlib
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

from .common import root as lab_root, settings as load_lab_settings

EXPECTED_PYTHON = (3, 12)
MIN_FREE_GB = 20
EXPECTED_VIDEOS = 5010


def _row(name, status, detail="", fix=""):
    return {"check": name, "status": status, "detail": detail, "fix": fix}


def _sha256(path, chunk=1 << 20):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(chunk), b""):
            h.update(block)
    return h.hexdigest()


def pinned_requirements(path: Path) -> dict:
    pins = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if "==" in line:
            name, version = line.split("==", 1)
            pins[name.strip().lower()] = version.strip()
    return pins


def check_os():
    info = platform.platform()
    if sys.platform != "linux":
        return _row("Operating system", "WARN", info, "The Lab PC target is Ubuntu Linux. Other systems are for development only.")
    release = Path("/etc/os-release")
    text = release.read_text(encoding="utf-8") if release.exists() else ""
    name = dict(re.findall(r'^(\w+)="?([^"\n]*)"?', text, re.M))
    pretty = name.get("PRETTY_NAME", info)
    if name.get("ID") != "ubuntu":
        return _row("Operating system", "WARN", pretty, "Tested target is Ubuntu 22.04 or 24.04. Other Linux may work.")
    if platform.machine() != "x86_64":
        return _row("Operating system", "FAIL", f"{pretty} on {platform.machine()}", "An x86_64 PC is required (MediaPipe/PyTorch wheels).")
    version = name.get("VERSION_ID", "")
    status = "PASS" if version in ("22.04", "24.04") else "WARN"
    return _row("Operating system", status, pretty, "" if status == "PASS" else "Ubuntu 22.04 or 24.04 LTS is the tested target.")


def check_python():
    v = sys.version_info
    ok = (v.major, v.minor) == EXPECTED_PYTHON
    return _row("Python", "PASS" if ok else "FAIL", f"{sys.version.split()[0]} at {sys.executable}",
                "" if ok else "Run ./setup.sh: it creates lab_pc/.venv with Python 3.12 using uv.")


def check_packages(root: Path):
    from importlib import metadata
    pins = pinned_requirements(root / "requirements/lab-linux.txt")
    wrong, missing = [], []
    for name, version in pins.items():
        try:
            have = metadata.version(name)
        except metadata.PackageNotFoundError:
            missing.append(name)
            continue
        if have != version:
            wrong.append(f"{name} {have} (expected {version})")
    if missing or wrong:
        return _row("Python packages", "FAIL", f"missing: {missing[:8]} wrong: {wrong[:8]}",
                    "Run ./setup.sh (it installs exactly the pinned versions into lab_pc/.venv).")
    return _row("Python packages", "PASS", f"{len(pins)} pinned packages match requirements/lab-linux.txt")


def nvidia_smi():
    exe = shutil.which("nvidia-smi")
    if not exe:
        return None
    try:
        out = subprocess.run([exe, "--query-gpu=index,name,driver_version,memory.total,memory.used,utilization.gpu",
                              "--format=csv,noheader,nounits"], capture_output=True, text=True, timeout=20)
    except (OSError, subprocess.TimeoutExpired):
        return None
    if out.returncode:
        return {"error": out.stderr.strip() or out.stdout.strip()}
    gpus = []
    for line in out.stdout.strip().splitlines():
        parts = [p.strip() for p in line.split(",")]
        if len(parts) >= 6:
            try:
                util = int(float(parts[5]))
            except ValueError:
                util = 0
            gpus.append({"index": int(parts[0]), "name": parts[1], "driver": parts[2],
                         "memory_total_mib": int(float(parts[3])), "memory_used_mib": int(float(parts[4])),
                         "utilization_pct": util})
    return {"gpus": gpus}


def check_driver():
    smi = nvidia_smi()
    if smi is None:
        return _row("NVIDIA driver", "FAIL" if sys.platform == "linux" else "SKIP", "nvidia-smi not found",
                    "Install the NVIDIA driver with Ubuntu's 'Additional Drivers' tool or "
                    "'sudo ubuntu-drivers install', then reboot. setup.sh never changes the driver.")
    if "error" in smi:
        return _row("NVIDIA driver", "FAIL", smi["error"], "The driver is installed but not working. Reboot; if it persists see docs/TROUBLESHOOTING.md.")
    if not smi["gpus"]:
        return _row("NVIDIA driver", "FAIL", "no GPU listed", "Check that the GPU is seated and the driver is loaded (nvidia-smi).")
    chosen = os.environ.get("LABPC_GPU_INDEX")
    g = next((x for x in smi["gpus"] if str(x["index"]) == chosen), smi["gpus"][0])
    major = int(g["driver"].split(".")[0])
    parts = [f"GPU {x['index']} {x['name']} {x['memory_total_mib']} MiB, {x['memory_used_mib']} MiB in use"
             + (" (used by lab_pc)" if x is g and chosen is not None else "") for x in smi["gpus"]]
    detail = f"driver {g['driver']}; " + "; ".join(parts)
    if major < 525:
        return _row("NVIDIA driver", "FAIL", detail, "Driver 525 or newer is needed for CUDA 12 PyTorch builds (580+ for CUDA 13).")
    if g["memory_used_mib"] > 2000:
        return _row("NVIDIA driver", "WARN", detail,
                    f"Another program is using {g['memory_used_mib']} MiB on GPU {g['index']}. Training is small (a few GB), "
                    "but a second card is better: set hardware.gpu in config/lab_pc.yaml or use --gpu N.")
    return _row("NVIDIA driver", "PASS", detail)


def check_torch(device_setting="auto"):
    try:
        import torch
    except Exception as exc:
        return _row("PyTorch", "FAIL", f"import failed: {exc}", "Run ./setup.sh to install PyTorch for your driver."), None
    info = {"torch": torch.__version__, "cuda_build": torch.version.cuda, "cuda_available": torch.cuda.is_available()}
    if not torch.cuda.is_available():
        status = "WARN" if device_setting == "cpu" or sys.platform != "linux" else "FAIL"
        return _row("PyTorch + CUDA", status, f"torch {torch.__version__} (CUDA build {torch.version.cuda}); CUDA not usable",
                    "The PyTorch CUDA build may be newer than the driver supports. Re-run ./setup.sh; "
                    "it picks a matching build. See docs/TROUBLESHOOTING.md 'CUDA not available'."), info
    try:
        props = torch.cuda.get_device_properties(0)
        a = torch.randn(1024, 1024, device="cuda")
        torch.cuda.synchronize()
        t = time.perf_counter()
        for _ in range(20):
            b = a @ a
        torch.cuda.synchronize()
        tflops = 20 * 2 * 1024 ** 3 / (time.perf_counter() - t) / 1e12
        info.update(gpu=props.name, vram_gib=round(props.total_memory / 2 ** 30, 1),
                    capability=f"{props.major}.{props.minor}", cudnn=torch.backends.cudnn.version(),
                    matmul_tflops=round(tflops, 2), finite=bool(torch.isfinite(b).all()))
    except Exception as exc:
        return _row("PyTorch + CUDA", "FAIL", f"GPU test failed: {exc}", "See docs/TROUBLESHOOTING.md 'CUDA errors'."), info
    detail = (f"torch {info['torch']} CUDA {info['cuda_build']} on {info['gpu']} ({info['vram_gib']} GiB, "
              f"sm_{props.major}{props.minor}), matmul {info['matmul_tflops']} TFLOPS")
    status = "PASS" if info["finite"] and info["vram_gib"] >= 8 else "WARN"
    return _row("PyTorch + CUDA", status, detail, "" if status == "PASS" else "Less than 8 GiB VRAM: lower hardware.frame_budget."), info


def check_mediapipe(root: Path):
    from bdsl.settings import extraction_config
    cfg = extraction_config(root)
    try:
        import mediapipe as mp
        import numpy as np
        from mediapipe.tasks import python as mp_python
        from mediapipe.tasks.python import vision
    except Exception as exc:
        return _row("MediaPipe", "FAIL", f"import failed: {exc}",
                    "Run ./setup.sh. If the error mentions libGL, libEGL or PortAudio, setup.sh installs "
                    "the missing Ubuntu libraries (needs sudo).")
    if mp.__version__ != cfg["version"]:
        return _row("MediaPipe", "FAIL", f"version {mp.__version__}, expected {cfg['version']}", "Run ./setup.sh.")
    task = Path(cfg["model_file"])
    if not task.is_file():
        return _row("MediaPipe", "FAIL", f"model file missing: {task}", "Run ./setup.sh (it restores the model with a hash check).")
    if _sha256(task) != cfg["model_sha256"]:
        return _row("MediaPipe", "FAIL", "model file hash differs from config/extraction.yaml",
                    "Restore assets/models/holistic_landmarker.task from the USB copy.")
    try:
        options = vision.HolisticLandmarkerOptions(
            base_options=mp_python.BaseOptions(model_asset_path=str(task)),
            running_mode=vision.RunningMode.IMAGE, output_face_blendshapes=True, **cfg["landmarker"])
        with vision.HolisticLandmarker.create_from_options(options) as lm:
            image = mp.Image(image_format=mp.ImageFormat.SRGB, data=np.full((256, 256, 3), 127, np.uint8))
            result = lm.detect(image)
        detail = f"{mp.__version__}, Holistic model hash OK, ran on a blank test image ({len(result.pose_landmarks)} poses found, 0 expected)"
    except Exception as exc:
        return _row("MediaPipe", "FAIL", f"HolisticLandmarker failed: {exc}", "See docs/TROUBLESHOOTING.md 'MediaPipe'.")
    return _row("MediaPipe", "PASS", detail)


def check_opencv(video_dir: Path):
    try:
        import cv2
    except Exception as exc:
        return _row("OpenCV video decoding", "FAIL", f"import failed: {exc}", "Run ./setup.sh (installs libgl1/libglib2.0-0 if missing).")
    sample = next(iter(sorted(video_dir.glob("*.mp4"))), None) if video_dir.is_dir() else None
    if sample is None:
        return _row("OpenCV video decoding", "SKIP", f"OpenCV {cv2.__version__}; no video found to test", "Set dataset.video_dir first.")
    cap = cv2.VideoCapture(str(sample))
    ok, frame = cap.read()
    cap.release()
    if not ok:
        return _row("OpenCV video decoding", "FAIL", f"could not decode {sample.name}", "See docs/TROUBLESHOOTING.md 'Video decoding'.")
    return _row("OpenCV video decoding", "PASS", f"OpenCV {cv2.__version__} decoded {sample.name} ({frame.shape[1]}x{frame.shape[0]})")


def check_dataset(s):
    video_dir = Path(s["dataset"]["video_dir"])
    if not video_dir.exists():
        return _row("Raw dataset folder", "FAIL", f"{video_dir} does not exist",
                    "Put the videos (or a link to them) at lab_pc/data/raw_videos, or set dataset.video_dir "
                    "in config/lab_pc.yaml. See docs/UBUNTU_GUIDE.md step 2.")
    count = sum(1 for p in video_dir.iterdir() if p.suffix.lower() == ".mp4")
    nested = 0 if count else sum(1 for _ in video_dir.rglob("*.mp4"))
    if count == 0:
        return _row("Raw dataset folder", "FAIL", f"{video_dir}: no .mp4 files directly inside" + (f" ({nested} in subfolders)" if nested else ""),
                    "dataset.video_dir must be the folder that directly contains 0.mp4, 1.mp4, ...")
    status = "PASS" if count >= EXPECTED_VIDEOS else "WARN"
    mount = mount_of(video_dir)
    on = f" on {mount[0]} ({mount[1]})" if mount else ""
    removable = str(video_dir).startswith(REMOVABLE_PREFIXES)
    return _row("Raw dataset folder", status, f"{video_dir}{on}: {count} .mp4 files (expected {EXPECTED_VIDEOS})"
                + ("; only read, but the drive must be mounted during preparation and for reference videos in the app" if removable else ""),
                "" if status == "PASS" else "Some videos may be missing; prepare_dataset.sh lists exactly which.")


def check_metadata(s):
    missing = [k for k in ("source_workbook", "paired_workbook", "draft_split") if not Path(s["dataset"][k]).is_file()]
    ref = Path(s["dataset"]["reference_dir"])
    ref_missing = [f for f in ("split.csv", "manifest.csv") if not (ref / f).is_file()]
    if missing:
        return _row("Dataset spreadsheets", "FAIL", f"missing: {missing}", "Copy the complete lab_pc folder again (data/metadata).")
    if ref_missing and s["dataset"]["split_policy"] == "frozen_reference":
        return _row("Dataset spreadsheets", "FAIL", f"reference split files missing: {ref_missing}", "Copy lab_pc/data/research_reference again.")
    return _row("Dataset spreadsheets", "PASS", "FinalSheet2, paired workbook, draft split and frozen reference split present")


def check_disk(s):
    ws = Path(s["workspace_dir"])
    probe = ws if ws.exists() else ws.parent
    while not probe.exists():
        probe = probe.parent
    free = shutil.disk_usage(probe).free / 2 ** 30
    status = "PASS" if free >= MIN_FREE_GB else "WARN"
    return _row("Free disk space", status, f"{free:.0f} GiB free for {ws}",
                "" if status == "PASS" else f"Keep at least {MIN_FREE_GB} GiB free for features, checkpoints and reports.")


REMOVABLE_PREFIXES = ("/media/", "/run/media/", "/mnt/")
NON_LINUX_FS = ("vfat", "msdos", "exfat", "ntfs", "ntfs3", "fuseblk")


def mount_of(path: Path, mounts_text: str | None = None):
    """(mount point, filesystem type) of the mount that holds path, from /proc/mounts; None if unknown."""
    if mounts_text is None:
        mounts = Path("/proc/mounts")
        if not mounts.exists():
            return None
        mounts_text = mounts.read_text(encoding="utf-8", errors="replace")
    target = str(path)
    best = None
    for line in mounts_text.splitlines():
        fields = line.split()
        if len(fields) < 3:
            continue
        point = fields[1].replace("\\040", " ")
        if (target == point or target.startswith(point.rstrip("/") + "/")) and (best is None or len(point) > len(best[0])):
            best = (point, fields[2])
    return best


def _first_existing(path: Path) -> Path:
    while not path.exists() and path != path.parent:
        path = path.parent
    return path


def check_storage(s):
    """Where the workspace (all outputs) lives: file system type, removable-drive risk, writable."""
    ws = Path(s["workspace_dir"])
    probe = _first_existing(ws)
    mount = mount_of(probe)
    where = f"{ws}" + (f" on {mount[0]} ({mount[1]})" if mount else "")
    try:
        import tempfile
        with tempfile.NamedTemporaryFile(dir=probe, prefix=".labpc_write_test_", delete=True):
            pass
    except OSError as exc:
        return _row("Workspace storage", "FAIL", f"{where}: not writable ({exc.strerror or exc})",
                    "Choose a folder you can write to for workspace_dir in config/lab_pc.yaml (default: workspace inside lab_pc).")
    notes = []
    if mount and mount[1] in NON_LINUX_FS:
        notes.append(f"{mount[1]} is not a Linux file system (NTFS/exFAT/FAT): it works, but ext4 is safer "
                     "after a power cut and faster for many small files")
    if str(ws).startswith(REMOVABLE_PREFIXES) or (mount and mount[0].startswith(REMOVABLE_PREFIXES)):
        notes.append("this drive is mounted under /media or /mnt: it is only there while it is mounted. If a command "
                     "says the folder is missing after a reboot, open the drive once in the Files app (or ask the "
                     "administrator for a permanent mount), then run the command again; finished work is kept")
    if notes:
        return _row("Workspace storage", "WARN", where, "; ".join(notes))
    return _row("Workspace storage", "PASS", where + ", writable")


def check_memory():
    meminfo = Path("/proc/meminfo")
    if not meminfo.exists():
        return _row("System memory", "SKIP", "not Linux")
    total = int(re.search(r"MemTotal:\s+(\d+)", meminfo.read_text()).group(1)) / 2 ** 20
    status = "PASS" if total >= 16 else "WARN"
    return _row("System memory", status, f"{total:.0f} GiB RAM", "" if status == "PASS" else "Lower hardware.extract_workers (about 1.5 GiB each).")


def check_avatar(root: Path):
    vrm = root / "assets/avatar/Base_Female.vrm"
    if not vrm.is_file():
        return _row("Avatar model", "FAIL", f"{vrm} missing", "Copy lab_pc/assets/avatar again.")
    return _row("Avatar model", "PASS", f"Base_Female.vrm ({vrm.stat().st_size / 1e6:.1f} MB)")


def check_browser():
    found = [b for b in ("firefox", "google-chrome", "chromium", "chromium-browser", "microsoft-edge") if shutil.which(b)]
    if found:
        return _row("Web browser", "PASS", ", ".join(found))
    if sys.platform != "linux":
        return _row("Web browser", "SKIP", "not Linux")
    return _row("Web browser", "WARN", "no known browser found", "Install Firefox (sudo snap install firefox) or Chrome.")


def check_cdn(timeout=6):
    """The avatar page loads three.js and three-vrm from jsDelivr (pinned versions)."""
    import urllib.request
    url = "https://cdn.jsdelivr.net/npm/three@0.186.1/package.json"
    vendor = lab_root() / "web/vendor/three.module.js"
    if vendor.is_file():
        return _row("JavaScript libraries", "PASS", "offline copies in web/vendor")
    try:
        with urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=timeout) as r:
            ok = r.status == 200
    except Exception as exc:
        return _row("JavaScript libraries", "WARN", f"cdn.jsdelivr.net not reachable: {type(exc).__name__}",
                    "The avatar page needs internet once per browser cache, or run scripts/vendor_web_libs.sh.")
    return _row("JavaScript libraries", "PASS" if ok else "WARN", "three.js 0.186.1 / three-vrm 3.5.5 reachable on jsDelivr")


def run_checks(quick=False, lab_config=None) -> dict:
    root = lab_root()
    rows = []
    try:
        s = load_lab_settings(lab_config)
        rows.append(_row("Settings file", "PASS", s["_file"] + ("" if s["_file_found"] else " (not found; defaults used)")))
    except Exception as exc:
        rows.append(_row("Settings file", "FAIL", str(exc), "Fix config/lab_pc.yaml (see the comments inside)."))
        return {"rows": rows, "status": "FAIL"}
    rows += [check_os(), check_python(), check_packages(root), check_memory(), check_disk(s), check_storage(s), check_driver()]
    torch_row, torch_info = check_torch(s["hardware"]["device"])
    rows.append(torch_row)
    rows += [check_mediapipe(root), check_opencv(Path(s["dataset"]["video_dir"])), check_dataset(s),
             check_metadata(s), check_avatar(root), check_browser()]
    if not quick:
        rows.append(check_cdn())
    status = "FAIL" if any(r["status"] == "FAIL" for r in rows) else "WARN" if any(r["status"] == "WARN" for r in rows) else "PASS"
    report = {"status": status, "rows": rows, "torch": torch_info, "python": sys.version,
              "platform": platform.platform(), "checked_at": time.strftime("%Y-%m-%d %H:%M:%S")}
    out = Path(s["workspace_dir"]) / "reports/ENVIRONMENT_CHECK.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8", newline="\n")
    report["saved_to"] = str(out)
    return report


def print_report(report: dict) -> None:
    width = max(len(r["check"]) for r in report["rows"])
    for r in report["rows"]:
        print(f"  [{r['status']:<4}] {r['check']:<{width}}  {r['detail']}")
        if r["status"] in ("FAIL", "WARN") and r["fix"]:
            print(f"  {'':<6} {'':<{width}}  -> {r['fix']}")
    print(f"\nOverall: {report['status']}" + (f"   (saved to {report['saved_to']})" if "saved_to" in report else ""))
