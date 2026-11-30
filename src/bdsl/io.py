"""Safe file writing and hashing.

Every write goes to a temporary file in the same folder first and is then renamed over the target
(`os.replace` is atomic on one filesystem). A crash mid-write therefore leaves either the old file
or the new one — never a half-written file.
"""

from __future__ import annotations

import hashlib
import json
import os
import time
from pathlib import Path
from typing import Any


def atomic_write_bytes(path: str | os.PathLike, data: bytes) -> Path:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = target.with_name(f".{target.name}.{os.getpid()}.tmp")
    try:
        with open(tmp, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        # A Windows reader may briefly deny replacement. Retry only these Win32 failures,
        # keeping the existing destination intact; persistent denial still raises normally.
        for attempt in range(10):
            try:
                os.replace(tmp, target)
                break
            except OSError as exc:
                if getattr(exc, "winerror", None) not in (5, 32, 33) or attempt == 9:
                    raise
                time.sleep(min(0.01 * 2 ** attempt, 0.25))
    finally:
        if tmp.exists():
            tmp.unlink()
    return target


def atomic_write_text(path: str | os.PathLike, text: str) -> Path:
    return atomic_write_bytes(path, text.encode("utf-8"))


def atomic_write_json(path: str | os.PathLike, obj: Any) -> Path:
    # Serialise first: if `obj` cannot be encoded, nothing on disk is touched.
    text = json.dumps(obj, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    return atomic_write_text(path, text)


def sha256_file(path: str | os.PathLike, chunk_size: int = 1 << 20) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(chunk_size), b""):
            h.update(block)
    return h.hexdigest()


def canonical_text_bytes(data: bytes) -> bytes:
    """Text bytes with the UTF-8 BOM removed and every line ending turned into LF.

    Used for lock files (kaggle400 SPLIT_LOCK.json): Git's `core.autocrlf` may rewrite line endings
    on checkout (open question G12), and Excel adds a BOM; neither changes the content, so neither may
    change the hash."""
    if data.startswith(b"\xef\xbb\xbf"):
        data = data[3:]
    return data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")


def sha256_text_canonical(path: str | os.PathLike) -> str:
    """SHA-256 of a text file after `canonical_text_bytes` (line-ending and BOM independent)."""
    return hashlib.sha256(canonical_text_bytes(Path(path).read_bytes())).hexdigest()
