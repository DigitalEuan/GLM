"""``glm_universal.knowledge.take_pin`` -- a take of a reading, pinned.

One pattern, one definition (D21).  A friction reading is taken on a corpus
that grows every time a study is written, so the figures a document quotes
move under the writer's hand unless the take says which corpus it read.  The
pattern is:

* :func:`write` stores a reading as JSON, with the reading's own fields;
* :func:`stored` reads the stored take back, ``None`` when nothing is stored;
* :func:`state` compares the take's ``corpus_digest`` with the live one and
  names the corpus ``absent``, ``current`` or ``stale``;
* :func:`measure` returns the stored take while the corpus matches it -- the
  figures of record -- and a live reading otherwise, with ``source`` and
  ``corpus`` saying which was returned.

The module holds no paths and no knowledge model: the caller passes its own
take path, its own reading and its own corpus digest, so two readings of the
same corpus can be pinned side by side without sharing anything else.

Exact and plain (D7): the stored take is JSON of integers, strings and lists.

*Created 12 December 2026 (Phase 226: the pin that `friction_four` and
`contact_basin` had written twice, in one place).*
"""

from __future__ import annotations

import json
import pathlib
from typing import Any, Callable, Dict, Optional

__all__ = ["plain", "write", "stored", "state", "measure"]


def plain(value: Any) -> Any:
    """The value as JSON holds it: keys as strings, tuples as lists."""
    if isinstance(value, dict):
        return {str(k): plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [plain(v) for v in value]
    return value


def write(path: pathlib.Path, reading: Dict[str, Any]) -> pathlib.Path:
    """Store ``reading`` at ``path`` as JSON, one key per line."""
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(plain(reading), indent=1, sort_keys=True,
                      ensure_ascii=False) + "\n"
    path.write_text(text, encoding="utf-8")
    return path


def stored(path: pathlib.Path) -> Optional[Dict[str, Any]]:
    """The take stored at ``path``, or ``None`` when nothing is stored."""
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def state(path: pathlib.Path, live_corpus: str) -> Dict[str, Any]:
    """Whether the corpus still matches the corpus the take was read on."""
    taken = stored(path)
    if taken is None:
        return {"present": False, "fresh": False, "verdict": "absent",
                "live_corpus": live_corpus, "stored_corpus": None}
    taken_corpus = taken.get("corpus_digest")
    return {"present": True, "fresh": taken_corpus == live_corpus,
            "verdict": "current" if taken_corpus == live_corpus else "stale",
            "live_corpus": live_corpus, "stored_corpus": taken_corpus}


def measure(path: pathlib.Path, reading: Callable[[], Dict[str, Any]],
            live_corpus: str) -> Dict[str, Any]:
    """The reading of record.

    The stored take while the corpus still matches it, and a live reading
    otherwise, with ``source`` and ``corpus`` saying which was returned.
    """
    condition = state(path, live_corpus)
    if condition["fresh"]:
        out = dict(stored(path) or {})
        out["source"] = "stored"
    else:
        out = reading()
        out["source"] = "live"
    out["corpus"] = condition["verdict"]
    return out
