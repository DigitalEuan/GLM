"""The quoted guard of the remaining answer measurements (Phase 553).

``QUOTED_GUARD_STUDY.md`` guards the four stored measurements that record the
evaluation's answers and were still guarded by their sources only:
``query_escalation``, ``frozen_path``, ``budget_guard_frozen`` and
``ties_ladder_frozen``.  Their digest now also covers every per-study store
their answers quote, by the pattern guard of
:func:`glm_universal.quoted_measurements.store_digest`: every
``*/_data/*.json`` store except the record's own file and the answer records
taken after it, so two answer records cannot stale each other in a cycle.
The stored payloads are unchanged; only the digest beside them moved.  Exact
and float-free (D7).

*Created 31 December 2026 (Phase 553).*
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Tuple

from .. import quoted_measurements as qm

__all__ = ["MEASUREMENTS", "MODULES", "MARKS", "marks", "marks_report",
           "quoted_guard_report"]

#: The four guarded records, oldest first (the order of
#: ``quoted_measurements.ANSWER_RECORDS``), as dotted module names so this
#: report module does not make the measurement-only modules reached in the
#: wiring census.
MODULES: Tuple[Tuple[str, str], ...] = (
    ("query_escalation", "glm_universal.reasoning.query_escalation"),
    ("lattice_frozen_path", "glm_universal.reasoning.frozen_path"),
    ("budget_guard_frozen",
     "glm_universal.reasoning.budget_guard_frozen"),
    ("ties_ladder_frozen", "glm_universal.reasoning.ties_ladder_frozen"),
)
MEASUREMENTS: Tuple[str, ...] = tuple(name for name, _ in MODULES)


def _module(name: str):
    import importlib
    return importlib.import_module(dict(MODULES)[name])

#: Declared marks P1-P4.
MARKS: Tuple[Tuple[str, str], ...] = (
    ("P1", "the four answer measurements are present and fresh"),
    ("P2", "each digest covers the per-study stores by pattern and excludes "
           "its own file and the three later records that digest it"),
    ("P3", "no two guards quote each other: each covers only earlier answer "
           "records"),
    ("P4", "writing a quoted store makes all four stale and removing it makes "
           "them fresh again"),
)

_SOURCES = ("runtime/quoted_guard.py", "quoted_measurements.py",
            "reasoning/query_escalation.py", "reasoning/frozen_path.py",
            "reasoning/budget_guard_frozen.py",
            "reasoning/ties_ladder_frozen.py")

_PROBE_NAME = "_quoted_guard_probe.json"


def _rel(path: Path) -> str:
    return Path(path).resolve().relative_to(qm.PACKAGE_ROOT).as_posix()


def quoted_guard_report() -> Dict[str, Any]:
    """The live guards, their exclusions, the probe rewrite and P1-P4."""
    mods = tuple((name, _module(name)) for name in MEASUREMENTS)
    states = {name: mod.state().get("verdict") for name, mod in mods}
    fresh = {name: bool(mod.state().get("fresh")) for name, mod in mods}
    own = {name: _rel(mod.DATA_PATH) for name, mod in mods}
    guards = {name: qm.store_digest(mod.DATA_PATH) for name, mod in mods}

    all_stores = {p.relative_to(qm.PACKAGE_ROOT).as_posix()
                  for p in qm.PACKAGE_ROOT.glob(qm.STORE_PATTERN)
                  if p.is_file()}
    non_answer = sorted(all_stores - set(qm.ANSWER_RECORDS))
    earlier = {}
    later = {}
    for name in own:
        idx = qm.ANSWER_RECORDS.index(own[name])
        earlier[name] = tuple(rec for rec in qm.ANSWER_RECORDS[:idx]
                              if rec in guards[name] and rec in all_stores)
        later[name] = tuple(rec for rec in qm.ANSWER_RECORDS[idx + 1:]
                            if rec in all_stores)

    own_excluded = all(own[name] not in guards[name] for name in own)
    downstream_excluded = all(
        rec not in guards[name] for name in own for rec in later[name])
    covers_non_answer = all(
        set(non_answer) <= set(guards[name]) for name in own)
    ordered = all(
        set(guards[name]) & set(qm.ANSWER_RECORDS) == set(earlier[name])
        for name in own)

    probe = qm.PACKAGE_ROOT / "reasoning" / "_data" / _PROBE_NAME
    stale_when_present = False
    fresh_when_removed = False
    probe.write_text(json.dumps({}), encoding="utf-8")
    try:
        stale_when_present = all(
            not mod.state().get("fresh") for _, mod in mods)
    finally:
        probe.unlink()
    fresh_when_removed = all(
        bool(mod.state().get("fresh")) for _, mod in mods)

    import importlib
    exactness = importlib.import_module("glm_universal.reasoning.exactness")
    root = Path(__file__).resolve().parent.parent
    sites: Dict[str, int] = {}
    certain: Tuple[str, ...] = ()
    for name in _SOURCES:
        path = root / name
        sites.update(exactness.module_float_sites(path))
        certain += tuple(exactness.module_certain_float_divisions(path))
    exact_path_ok = sites == {} and certain == ()

    report: Dict[str, Any] = {
        "measurements": list(MEASUREMENTS),
        "states": states,
        "guards": {
            name: {
                "stores": len(guards[name]),
                "own": own[name],
                "own_excluded": own[name] not in guards[name],
                "earlier_answer_records": list(earlier[name]),
                "later_answer_records": list(later[name]),
                "downstream_excluded": all(
                    rec not in guards[name] for rec in later[name]),
                "covers_non_answer": set(non_answer) <= set(guards[name]),
            }
            for name in own
        },
        "stores": {"all": len(all_stores),
                   "non_answer": len(non_answer),
                   "answer_records": list(qm.ANSWER_RECORDS)},
        "probe": {"name": _PROBE_NAME,
                  "stale_when_present": stale_when_present,
                  "fresh_when_removed": fresh_when_removed},
        "checks": {
            "fresh_ok": all(fresh.values()),
            "pattern_ok": own_excluded and downstream_excluded
                          and covers_non_answer,
            "ordered_ok": ordered,
            "probe_ok": stale_when_present and fresh_when_removed,
            "model_float_sites": sites,
            "certain_float_divisions": certain,
            "exact_path_ok": exact_path_ok,
        },
    }
    report["marks"] = marks_report(report)
    return report


def marks(report: Dict[str, Any]) -> Tuple[Tuple[str, str, bool], ...]:
    c = report["checks"]
    held = {
        "P1": bool(c["fresh_ok"]),
        "P2": bool(c["pattern_ok"]),
        "P3": bool(c["ordered_ok"]),
        "P4": bool(c["probe_ok"]) and bool(c["exact_path_ok"]),
    }
    return tuple((name, statement, held[name])
                 for name, statement in MARKS)


def marks_report(report: Dict[str, Any]) -> Dict[str, Any]:
    got = marks(report)
    met = [name for name, _, ok in got if ok]
    missed = [name for name, _, ok in got if not ok]
    return {"marks": len(got), "met": len(met), "met_names": met,
            "missed": missed}
