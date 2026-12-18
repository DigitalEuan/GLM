"""The union census read by its own declared words (Phase 349).

``DOMAIN_CENSUS_STUDY.md`` declares marks C1-C4.  The census in
:mod:`glm_universal.engineering.domains` now uses the post-hoc reading of
``DOMAIN_WHEELS_STUDY.md`` §7.3 as its rule -- a one-wheel answer from the
licensed union counts as in-wheel, and labels match up to any non-zero
multiple -- with the positive-multiple comparison kept beside it in
``positive``.  Two small exact controls in
:mod:`glm_universal.engineering.domains_census_tasks` read the marks; the
stored census is never retaken or written here.  Exact and float-free (D7).

*Created 18 December 2026 (Phase 349).*

*Last altered 18 December 2026 (Phase 350 review: the stored census file's
bytes are checked unchanged beside its state, and C1 and C2 read the declared
expectations directly).*
"""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Optional, Tuple

from . import domains as dmn
from . import domains_census_tasks as tasks
from . import domains_reread as drr
from ..reasoning import exactness

__all__ = ["MARKS", "census_report", "marks", "marks_report"]

#: Declared marks C1-C4.
MARKS = tasks.MARKS

_SOURCES = (
    "engineering/domains.py", "engineering/domains_census.py",
    "engineering/domains_census_tasks.py", "engineering/domains_reread.py",
)


def _control(declared: Dict[str, Any]) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    """Run one declared control and return its census and recorded row."""
    cen = dmn.census(names=declared["names"], labels=declared["labels"])
    pos = cen.get("positive") or {}
    got = {
        "questions": cen["questions"], "in_wheel": cen["in_wheel"],
        "one_wheel_in_wheel": cen["one_wheel_in_wheel"],
        "gained": cen["gained"], "gained_right": cen["gained_right"],
        "positive_gained_right": pos.get("gained_right"),
        "naive_new": cen["naive_new"], "naive_refused": cen["naive_refused"],
        "positive_naive_new": pos.get("naive_new"),
        "positive_naive_refused": pos.get("naive_refused"),
    }
    expected = dict(declared["expected"])
    row = {
        "key": declared["key"], "names": list(declared["names"]),
        "labels": list(declared["labels"]),
        "expected": expected, "got": got,
        "matches": all(got[k] == v for k, v in expected.items()),
        "rows": [{"target": r["t"], "formula": r["formula"],
                  "wheels": list(r["wheels"]),
                  "one_wheel": bool(r.get("one_wheel"))}
                 for r in cen["rows"]],
    }
    return cen, row


def _stored_bytes() -> Optional[bytes]:
    """The stored census file's bytes, or ``None`` when it cannot be read."""
    try:
        return dmn._CENSUS_PATH.read_bytes()
    except OSError:
        return None


def census_report() -> Dict[str, Any]:
    """The live small controls, old checks and marks C1-C4."""
    before = dmn.census_state()
    before_bytes = _stored_bytes()
    one_cen, one_row = _control(tasks.ONE_WHEEL)
    label_cen, label_row = _control(tasks.LABEL_MULTIPLE)
    after = dmn.census_state()
    after_bytes = _stored_bytes()

    gained_rows = list(one_cen["rows"]) + list(label_cen["rows"])
    rows_ok = all(len(r["wheels"]) > 1 and not r.get("one_wheel")
                  for r in gained_rows)
    c1 = one_row["matches"] and rows_ok

    rr = drr.reread(label_cen, labels=list(tasks.LABEL_MULTIPLE["labels"]))
    reread_ok = (
        rr["one_wheel"] == 0
        and rr["reread_gained"] == label_cen["gained"]
        and rr["right"] == label_cen["gained_right"]
    )
    c2 = label_row["matches"] and reread_ok

    old = dmn.domains_report(census=True)
    old_wheels = {w["id"] for w in old["wheels"]}
    density = dmn.derive_domains("density", ("mass", "volume"))
    energy = dmn.derive_domains("energy", ("power", "time"))
    state_ok = before == after
    bytes_ok = before_bytes == after_bytes
    old_ok = (
        state_ok and bytes_ok
        and old_wheels == {"W11", "W12", "W13", "W14", "W15"}
        and len(old["junctions"]) == 10
        and old["marks"]["D4"] is True
        and density.formula == "mass / volume"
        and energy.reason == (
            "ambiguous: the licensed union gives energy = power * time (W15); "
            "energy = 1/2 * power * time (W1+W3+W15)")
    )

    root = Path(__file__).resolve().parent.parent
    sites: Dict[str, int] = {}
    certain: Tuple[str, ...] = ()
    for name in _SOURCES:
        path = root / name
        sites.update(exactness.module_float_sites(path))
        certain += tuple(exactness.module_certain_float_divisions(path))
    c4 = sites == {} and certain == ()

    report: Dict[str, Any] = {
        "controls": {one_row["key"]: one_row,
                     label_row["key"]: label_row},
        "checks": {
            "one_wheel_ok": c1, "labels_ok": c2, "old_ok": old_ok,
            "exact_path_ok": c4, "reread_ok": reread_ok,
            "census_state_unchanged": state_ok,
            "stored_census_unchanged": bytes_ok,
            "model_float_sites": sites,
            "certain_float_divisions": certain,
        },
    }
    report["marks"] = marks_report(report)
    return report


def marks(report: Dict[str, Any]) -> Tuple[Tuple[str, str, bool], ...]:
    c = report["checks"]
    held = {
        "C1": bool(c["one_wheel_ok"]),
        "C2": bool(c["labels_ok"]),
        "C3": bool(c["old_ok"]),
        "C4": bool(c["exact_path_ok"]),
    }
    return tuple((name, statement, held[name])
                 for name, statement in MARKS)


def marks_report(report: Dict[str, Any]) -> Dict[str, Any]:
    got = marks(report)
    met = [name for name, _, ok in got if ok]
    missed = [name for name, _, ok in got if not ok]
    return {"marks": len(got), "met": len(met), "met_names": met,
            "missed": missed}
