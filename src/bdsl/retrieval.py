"""Leakage exclusions shared by motion training, evaluation and future full-study adapters."""
from __future__ import annotations


def _known(value) -> bool:
    if value is None:
        return False
    return str(value).strip().lower() not in ("", "-1", "none", "nan", "<na>")


def unrelated_pool(query: dict, train: list[dict]) -> list[dict]:
    """Never reintroduce related candidates when the safe pool is empty.

    Group identifiers may be integers or strings. Unknown group IDs do not match each other.
    Full-study callers must provide block_id after component/split validation in P03.
    """
    def related(candidate):
        if candidate.get("split") not in (None, "", "train"):
            return True
        if str(candidate["index"]) == str(query["index"]):
            return True
        for key in ("sha256", "link_group", "block_id", "group_id"):
            q, t = query.get(key), candidate.get(key)
            if _known(q) and _known(t) and str(q) == str(t):
                return True
        return False

    return [candidate for candidate in train if not related(candidate)]
