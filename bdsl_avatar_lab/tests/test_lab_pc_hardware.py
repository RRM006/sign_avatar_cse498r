"""Lab PC hardware handling (added 2026-12-15 for the two-GPU Ubuntu Lab PC). SYNTHETIC inputs only:
the GPU lists and /proc/mounts lines below are made up, no GPU is needed."""
import os
import subprocess
import sys
import textwrap
from pathlib import Path, PurePosixPath

import pytest

from conftest import REAL_ROOT, make_root

# Two RTX 3090 cards as on the Lab PC: GPU 0 drives the desktop, GPU 1 is free.
GPUS = [{"index": 0, "name": "NVIDIA GeForce RTX 3090", "memory_used_mib": 1130, "memory_total_mib": 24576, "utilization_pct": 3},
        {"index": 1, "name": "NVIDIA GeForce RTX 3090", "memory_used_mib": 18, "memory_total_mib": 24576, "utilization_pct": 0}]


def test_auto_picks_the_card_with_least_memory_in_use_and_hides_the_other():
    from labpc import gpu
    env = {}
    choice = gpu.select("auto", env=env, gpus=GPUS)
    assert choice["index"] == 1
    assert env["CUDA_VISIBLE_DEVICES"] == "1" and env["CUDA_DEVICE_ORDER"] == "PCI_BUS_ID"
    text = gpu.describe(choice)
    assert "number 1" in text and "GPU 0 1130 MiB in use" in text


def test_a_tie_prefers_the_higher_number_and_a_single_card_is_used_directly():
    from labpc import gpu
    same = [dict(g, memory_used_mib=10, utilization_pct=0) for g in GPUS]
    assert gpu.pick(same, "auto")[0] == 1
    assert gpu.pick(GPUS[:1], "auto") == (0, "the only GPU")


def test_explicit_number_and_command_line_override():
    from labpc import gpu
    env = {}
    assert gpu.select(0, env=env, gpus=GPUS)["index"] == 0 and env["CUDA_VISIBLE_DEVICES"] == "0"
    env = {}
    choice = gpu.select("auto", override="0", env=env, gpus=GPUS)
    assert choice["index"] == 0 and choice["reason"] == "set with --gpu"


def test_unknown_gpu_number_is_refused_with_the_numbers_that_exist():
    from labpc import gpu
    with pytest.raises(ValueError, match=r"has GPU number\(s\) \[0, 1\]"):
        gpu.select(3, env={}, gpus=GPUS)
    for bad in ("two", -1, True):
        with pytest.raises(ValueError, match="auto or a GPU number"):
            gpu.parse_setting(bad)


def test_your_own_cuda_visible_devices_is_kept():
    from labpc import gpu
    env = {"CUDA_VISIBLE_DEVICES": "0"}
    choice = gpu.select(1, env=env, gpus=GPUS)
    assert env["CUDA_VISIBLE_DEVICES"] == "0" and "set by you" in choice["reason"]
    assert env["CUDA_DEVICE_ORDER"] == "PCI_BUS_ID"


def test_a_child_process_does_not_choose_again_and_no_gpu_changes_nothing():
    from labpc import gpu
    env = {}
    gpu.select("auto", env=env, gpus=GPUS)
    again = gpu.select(0, env=env, gpus=GPUS)          # e.g. pytest started by ./verify.sh
    assert env["CUDA_VISIBLE_DEVICES"] == "1" and again["env_set"] is False
    env = {}
    choice = gpu.select("auto", env=env, gpus=[])
    assert choice["index"] is None and env == {}


@pytest.mark.parametrize("value,ok", [("auto", True), (0, True), (1, True), ("two", False), (-1, False), (True, False)])
def test_settings_validate_hardware_gpu(tmp_path, value, ok):
    from bdsl.settings import load_settings
    root = make_root(tmp_path, hardware={"gpu": value})
    if ok:
        assert load_settings(root)["hardware"]["gpu"] == value
    else:
        with pytest.raises(ValueError, match="hardware.gpu"):
            load_settings(root)


def test_shipped_settings_use_automatic_gpu_choice():
    from bdsl.settings import load_settings
    assert load_settings(REAL_ROOT)["hardware"]["gpu"] == "auto"


def test_training_locks_allow_other_models_but_never_the_same_model_twice(tmp_path):
    from labpc.common import workspace_locks
    with workspace_locks(tmp_path, ["train_model_a", "train_model_b"]):
        with workspace_locks(tmp_path, ["train_attn_bigru", "train_progressive"]):   # second job, other models
            assert (tmp_path / ".train_attn_bigru.lock").exists()
        with pytest.raises(RuntimeError, match="train_model_b"):
            with workspace_locks(tmp_path, ["train_progressive", "train_model_b"]):
                pass
        assert not (tmp_path / ".train_progressive.lock").exists(), "a refused job must release what it took"
    assert not list(tmp_path.glob(".*.lock"))


WRITER = textwrap.dedent("""
    import sys
    from pathlib import Path
    from bdsl.full.registry import upsert_seed_run
    path, job = Path(sys.argv[1]), sys.argv[2]
    H = "a" * 64
    for i in range(25):
        row = {"run_id": f"{job}_{i}", "model": "model_b", "seed": 42, "status": "running", "config_hash": H,
               "data_hash": H, "split_hash": H, "feature_hash": H, "annotation_hash": H,
               "code_content_sha256": H, "code_snapshot_sha256": H, "metrics": {}, "notes": ""}
        upsert_seed_run(path, row)
""")


def test_registry_keeps_every_row_when_three_jobs_write_at_once(tmp_path):
    from bdsl.full.common import read_csv
    registry = tmp_path / "registry.csv"
    env = dict(os.environ, PYTHONPATH=str(REAL_ROOT / "src"))
    jobs = [subprocess.Popen([sys.executable, "-c", WRITER, str(registry), f"job{j}"], env=env,
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True) for j in range(3)]
    for job in jobs:
        out, err = job.communicate(timeout=300)
        assert job.returncode == 0, err
    rows = read_csv(registry)
    assert sorted(r["run_id"] for r in rows) == sorted(f"job{j}_{i}" for j in range(3) for i in range(25))


MOUNTS = ("/dev/nvme0n1p2 / ext4 rw,relatime 0 0\n"
          "tmpfs /run tmpfs rw 0 0\n"
          "/dev/sda2 /media/dhrubo/df ntfs3 rw,nosuid,nodev 0 0\n"
          "/dev/sdb1 /media/dhrubo/My\\040Drive exfat rw 0 0\n")


def test_mount_lookup_uses_the_longest_matching_mount_point():
    from labpc.checks import mount_of
    assert mount_of(PurePosixPath("/home/u/bdsl_avatar_lab/workspace"), MOUNTS) == ("/", "ext4")
    assert mount_of(PurePosixPath("/media/dhrubo/df/bdsl/workspace"), MOUNTS) == ("/media/dhrubo/df", "ntfs3")
    assert mount_of(PurePosixPath("/media/dhrubo/dfx"), MOUNTS) == ("/", "ext4")      # only whole folder names match
    assert mount_of(PurePosixPath("/media/dhrubo/My Drive/x"), MOUNTS) == ("/media/dhrubo/My Drive", "exfat")


def test_storage_check_passes_for_a_writable_local_folder(tmp_path):
    from labpc.checks import check_storage
    row = check_storage({"workspace_dir": str(tmp_path / "not_yet_created" / "workspace")})
    assert row["status"] == "PASS", row
    assert "writable" in row["detail"]


def test_storage_check_warns_for_a_drive_under_media(monkeypatch, tmp_path):
    from labpc import checks
    monkeypatch.setattr(checks, "mount_of", lambda path, mounts_text=None: ("/media/dhrubo/df", "ntfs3"))
    row = checks.check_storage({"workspace_dir": str(tmp_path / "ws")})
    assert row["status"] == "WARN"
    assert "ntfs3" in row["fix"] and "mounted" in row["fix"]


def test_browser_is_opened_only_with_a_desktop_display(monkeypatch):
    from labpc import server
    monkeypatch.setattr(sys, "platform", "linux")
    monkeypatch.delenv("DISPLAY", raising=False)
    monkeypatch.delenv("WAYLAND_DISPLAY", raising=False)
    assert server.has_display() is False                     # e.g. an SSH login
    monkeypatch.setenv("DISPLAY", ":0")
    assert server.has_display() is True


def test_background_jobs_get_their_own_process_files():
    lib = (REAL_ROOT / "scripts/lib.sh").read_text(encoding="utf-8")
    assert 'pidfile="$logs/${name}_${stamp}.pid"' in lib
    deps = (REAL_ROOT / "scripts/install_system_deps.sh").read_text(encoding="utf-8")
    assert "pick libportaudio2" in deps
