"""The held-out folds dealt by path digest (Phase 351).

``HELDOUT_FOLDS_STUDY.md`` declares marks F1-F4.  The fold rule in
:mod:`glm_universal.knowledge.study` assigns each document to
``sha256(path) mod 5``, so adding a document leaves every existing fold and
train/held side unchanged; :mod:`glm_universal.knowledge.confidence_curve`
reads the same definition.  Two small exact controls in
:mod:`glm_universal.knowledge.heldout_folds_tasks` read the marks; the stored
measurements are never retaken or written here.  Exact and float-free (D7).

*Created 18 December 2026 (Phase 351).*
"""
from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace
from typing import Any, Dict, Iterable, List, Tuple

from .. import integrity
from ..reasoning import exactness
from . import confidence_curve as ccv
from . import heldout_folds_tasks as tasks
from . import source_tiers as stt
from . import study as cks

__all__ = ["MARKS", "folds_report", "marks", "marks_report"]

#: Declared marks F1-F4.
MARKS = tasks.MARKS

_SOURCES = (
    "knowledge/study.py", "knowledge/heldout_folds.py",
    "knowledge/heldout_folds_tasks.py", "knowledge/confidence_curve.py",
    "knowledge/source_tiers.py",
)


def _docs(paths: Iterable[str]) -> Tuple[SimpleNamespace, ...]:
    """Minimal documents for the split: it reads only ``.path``."""
    return tuple(SimpleNamespace(path=p) for p in paths)


def _split(paths: Iterable[str]) -> Tuple[List[str], List[str]]:
    train, held = cks.heldout_split(_docs(paths))
    return [d.path for d in train], [d.path for d in held]


def _stored_snapshot(module: Any) -> Tuple[Dict[str, Any], Any]:
    """The stored measurement's state and bytes (``None`` when absent)."""
    path = Path(module.DATA_PATH)
    try:
        data = path.read_bytes()
    except OSError:
        data = None
    return dict(module.state()), data


def folds_report() -> Dict[str, Any]:
    """The live small controls and marks F1-F4."""
    before = {
        "study": _stored_snapshot(cks),
        "source_tiers": _stored_snapshot(stt),
    }

    fold_map = tasks.FOLD_MAP
    pairs = tuple(fold_map["folds_by_path"])
    paths = [p for p, _ in pairs]
    expected_folds = {p: f for p, f in pairs}
    got_folds = {p: cks.fold_of(p) for p in paths}
    digest_folds = {
        p: int(integrity.sha256_hex(p.encode("utf-8")), 16) % 5
        for p in paths
    }
    map_train, map_held = _split(paths)
    expected_held = sorted(p for p, f in pairs if f == fold_map["held_fold"])
    expected_train = sorted(p for p, f in pairs if f != fold_map["held_fold"])
    f1 = (
        cks.FOLDS == fold_map["folds"] == 5
        and cks.HELD == fold_map["held_fold"] == 4
        and got_folds == expected_folds == digest_folds
        and map_held == expected_held
        and map_train == expected_train
        and sorted(map_train + map_held) == sorted(paths)
    )

    stable = tasks.STABLE_ADD
    base_paths = tuple(stable["base"])
    added = stable["added"]
    base_folds = {p: cks.fold_of(p) for p in base_paths}
    base_train, base_held = _split(base_paths)
    after_paths = base_paths + (added,)
    after_train, after_held = _split(after_paths)
    after_folds = {p: cks.fold_of(p) for p in after_paths}
    reversed_train, reversed_held = _split(tuple(reversed(base_paths)))
    old_index_held = [
        p for i, p in enumerate(sorted(after_paths))
        if i % fold_map["folds"] == fold_map["held_fold"]
    ]
    f2 = (
        base_train == list(stable["base_train"])
        and base_held == list(stable["base_held"])
        and after_train == list(stable["after_train"])
        and after_held == list(stable["after_held"])
        and cks.fold_of(added) == stable["added_fold"]
        and after_folds[added] == stable["added_fold"]
        and all(after_folds[p] == base_folds[p] for p in base_paths)
        and all((p in after_train) == (p in base_train) for p in base_paths)
        and all((p in after_held) == (p in base_held) for p in base_paths)
        and ((reversed_train == base_train and reversed_held == base_held)
             == bool(stable["reversed_base_same"]))
        and old_index_held == list(stable["old_index_held_after"])
    )

    after = {
        "study": _stored_snapshot(cks),
        "source_tiers": _stored_snapshot(stt),
    }
    stored_unchanged = (
        all(before[name][0] == after[name][0] for name in before)
        and all(before[name][1] == after[name][1] for name in before)
    )
    one_definition = (
        ccv.fold_of is cks.fold_of
        and ccv.FOLDS == cks.FOLDS
        and ccv.HELD_FOLD == cks.HELD
        and ccv.CALIBRATION_FOLD == 3
    )
    f3 = one_definition and stored_unchanged

    root = Path(__file__).resolve().parent.parent
    sites: Dict[str, int] = {}
    certain: Tuple[str, ...] = ()
    for name in _SOURCES:
        path = root / name
        sites.update(exactness.module_float_sites(path))
        certain += tuple(exactness.module_certain_float_divisions(path))
    f4 = sites == {} and certain == ()

    report: Dict[str, Any] = {
        "controls": {
            "fold_map": {
                "paths": paths,
                "expected": expected_folds, "got": got_folds,
                "train": map_train, "held": map_held,
            },
            "stable_add": {
                "base": list(base_paths), "added": added,
                "base_folds": base_folds, "after_folds": after_folds,
                "base_train": base_train, "base_held": base_held,
                "after_train": after_train, "after_held": after_held,
                "old_index_held_after": old_index_held,
            },
        },
        "checks": {
            "fold_map_ok": f1, "stable_add_ok": f2,
            "one_definition_ok": one_definition,
            "stored_measurements_unchanged": stored_unchanged,
            "exact_path_ok": f4,
            "model_float_sites": sites,
            "certain_float_divisions": certain,
        },
    }
    report["marks"] = marks_report(report)
    return report


def marks(report: Dict[str, Any]) -> Tuple[Tuple[str, str, bool], ...]:
    c = report["checks"]
    held = {
        "F1": bool(c["fold_map_ok"]),
        "F2": bool(c["stable_add_ok"]),
        "F3": bool(c["one_definition_ok"]
                   and c["stored_measurements_unchanged"]),
        "F4": bool(c["exact_path_ok"]),
    }
    return tuple((name, statement, held[name])
                 for name, statement in MARKS)


def marks_report(report: Dict[str, Any]) -> Dict[str, Any]:
    got = marks(report)
    met = [name for name, _, ok in got if ok]
    missed = [name for name, _, ok in got if not ok]
    return {"marks": len(got), "met": len(met), "met_names": met,
            "missed": missed}
