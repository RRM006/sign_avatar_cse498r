"""Atomic writes and hashing."""

import hashlib
import json

import pytest

from bdsl.io import atomic_write_json, atomic_write_text, sha256_file


def test_atomic_write_creates_and_replaces(tmp_path):
    target = tmp_path / "sub" / "out.txt"
    atomic_write_text(target, "first")
    atomic_write_text(target, "second")
    assert target.read_text(encoding="utf-8") == "second"
    assert [p.name for p in target.parent.iterdir()] == ["out.txt"]  # no .tmp left behind


def test_failed_json_write_keeps_the_old_file(tmp_path):
    target = tmp_path / "report.json"
    atomic_write_json(target, {"ok": 1})
    with pytest.raises(TypeError):
        atomic_write_json(target, {"bad": object()})
    assert json.loads(target.read_text(encoding="utf-8")) == {"ok": 1}
    assert [p.name for p in tmp_path.iterdir()] == ["report.json"]


def test_json_is_utf8_and_sorted(tmp_path):
    target = atomic_write_json(tmp_path / "b.json", {"z": 1, "a": "বাংলা"})
    text = target.read_text(encoding="utf-8")
    assert "বাংলা" in text and text.index('"a"') < text.index('"z"')


def test_sha256_matches_hashlib(tmp_path):
    data = b"abc" * 1000
    path = tmp_path / "f.bin"
    path.write_bytes(data)
    assert sha256_file(path, chunk_size=7) == hashlib.sha256(data).hexdigest()


@pytest.mark.parametrize("winerror", [5, 32, 33])
def test_transient_windows_replace_retries_without_losing_old_data(tmp_path, monkeypatch, winerror):
    import bdsl.io as module
    target = tmp_path / "cache.json"
    target.write_bytes(b"old valid cache")
    real_replace = module.os.replace
    calls, pauses = [], []
    def briefly_locked(source, destination):
        calls.append(1)
        if len(calls) < 3:
            assert target.read_bytes() == b"old valid cache"
            error = PermissionError("Simulated Windows replacement denial")
            error.winerror = winerror
            raise error
        return real_replace(source, destination)
    monkeypatch.setattr(module.os, "replace", briefly_locked)
    monkeypatch.setattr(module.time, "sleep", pauses.append)
    module.atomic_write_bytes(target, b"new complete cache")
    assert target.read_bytes() == b"new complete cache"
    assert len(calls) == 3 and pauses == [0.01, 0.02]
    assert [p.name for p in tmp_path.iterdir()] == ["cache.json"]


def test_persistent_windows_denial_is_bounded_and_preserves_destination(tmp_path, monkeypatch):
    import bdsl.io as module
    target = tmp_path / "cache.json"
    target.write_bytes(b"old valid cache")
    calls, pauses = [], []
    def always_denied(*args):
        calls.append(1)
        error = PermissionError("Simulated persistent ACL/lock denial")
        error.winerror = 5
        raise error
    monkeypatch.setattr(module.os, "replace", always_denied)
    monkeypatch.setattr(module.time, "sleep", pauses.append)
    with pytest.raises(PermissionError):
        module.atomic_write_bytes(target, b"new cache")
    assert len(calls) == 10 and len(pauses) == 9
    assert target.read_bytes() == b"old valid cache"
    assert [p.name for p in tmp_path.iterdir()] == ["cache.json"]


def test_non_windows_filesystem_error_is_not_retried(tmp_path, monkeypatch):
    import bdsl.io as module
    target = tmp_path / "cache.json"
    target.write_bytes(b"old valid cache")
    calls, pauses = [], []
    def wrong_filesystem(*args):
        calls.append(1)
        raise OSError(18, "Simulated cross-device replacement failure")
    monkeypatch.setattr(module.os, "replace", wrong_filesystem)
    monkeypatch.setattr(module.time, "sleep", pauses.append)
    with pytest.raises(OSError):
        module.atomic_write_bytes(target, b"new cache")
    assert len(calls) == 1 and pauses == []
    assert target.read_bytes() == b"old valid cache"
