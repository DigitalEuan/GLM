"""Declared controls and marks for ``HELDOUT_FOLDS_STUDY.md`` (Phase 351).

*Created 18 December 2026 (Phase 351; declared before the code of this round).*

The declarations in this module were written before the code of the round.
They fix the two small exact controls and the marks F1-F4 that give the
held-out folds a path-digest deal in ``knowledge/study.py``, as
``SOURCE_TIERS_STUDY.md`` §7.5 asks:

* **FOLD_MAP**: five invented paths whose UTF-8 SHA-256 digests modulo 5 are
  exactly the folds 0, 1, 2, 3 and 4; fold 4 is the held-out fold.
* **STABLE_ADD**: four documents split with one held (``notes/larch.md``);
  adding ``aaa/new.md`` at the front of the sorted list leaves the held set
  and every existing document's side unchanged, where the old index rule
  would hold ``notes/pine.md``.

Strings, paths and exact integer counts only; exactness stays with the digest
and the split.
"""
from __future__ import annotations

from typing import Any, Dict, Tuple

__all__ = ["MARKS", "FOLD_MAP", "STABLE_ADD"]

#: The four marks declared before the first run.
MARKS: Tuple[Tuple[str, str], ...] = (
    ("F1", "a document's fold is the SHA-256 of its path modulo 5, and "
           "heldout_split holds fold 4 out of the training documents"),
    ("F2", "adding a document leaves every existing document's fold and "
           "train/held side unchanged, and input order does not change the "
           "split"),
    ("F3", "the fold rule has one definition shared by confidence_curve, "
           "and the stored corpus-knowledge and source-tiers measurements "
           "are not retaken or changed"),
    ("F4", "the path has no float site and no held check or Lean claim is "
           "made"),
)

#: The fold-map control: five paths, one in each fold 0 to 4.
FOLD_MAP: Dict[str, Any] = {
    "folds": 5,
    "held_fold": 4,
    "folds_by_path": (
        ("notes/elm.md", 0),
        ("notes/oak.md", 1),
        ("notes/pine.md", 2),
        ("notes/maple.md", 3),
        ("notes/larch.md", 4),
    ),
}

#: The stable-add control: add a path at the front of the sorted list.
STABLE_ADD: Dict[str, Any] = {
    "base": ("notes/elm.md", "notes/larch.md", "notes/oak.md", "notes/pine.md"),
    "added": "aaa/new.md",
    "added_fold": 1,
    "base_held": ("notes/larch.md",),
    "base_train": ("notes/elm.md", "notes/oak.md", "notes/pine.md"),
    "after_held": ("notes/larch.md",),
    "after_train": ("aaa/new.md", "notes/elm.md", "notes/oak.md",
                    "notes/pine.md"),
    "old_index_held_after": ("notes/pine.md",),
    "reversed_base_same": True,
}
