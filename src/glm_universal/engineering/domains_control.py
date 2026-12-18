"""The naive control over the domain wheels, wheel pair by wheel pair (Phase 345).

``DOMAIN_WHEELS_STUDY.md`` §7.5 left the naive control untaken: the census of
the union compares the naive union of all fifteen wheels at once, where the
conflation of every shared name leaves no derivation.  This module takes the
control wheel pair by wheel pair, as Phase 66's was: for every unordered pair
of distinct wheels, on every two-input question over the pair's distinct
names, it compares the naive pair union (no split) with the licensed pair
union (the declared junctions and non-identities, restricted to the pair).

``DOMAIN_CONTROL_STUDY.md`` declares the marks N1-N5.  Exact and float-free
(D7).

*Created 18 December 2026 (Phase 345).*
"""
from __future__ import annotations

import itertools
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

from . import domains as dmn
from . import wheels as wh
from ..reasoning import exactness
from ..wheels import ALL_WHEELS, Wheel

__all__ = ["MARKS", "pair_control", "control_report", "marks", "marks_report"]

#: Declared marks N1-N5.
MARKS: Tuple[Tuple[str, str], ...] = (
    ("N1", "the control is taken wheel pair by wheel pair over all 105 pairs "
           "of the fifteen wheels, each on every two-input question over its "
           "distinct names"),
    ("N2", "the naive pair union makes derivations whose certificate uses both "
           "wheels; every such derivation and its licensed outcome is "
           "recorded"),
    ("N3", "the licensed pair union refuses at least three quarters of the "
           "naive cross-wheel derivations and never answers a different "
           "formula"),
    ("N4", "every cross-wheel answer of the licensed pair union crosses a "
           "declared junction of the pair, and every other naive "
           "cross-wheel derivation is refused or answered from one wheel"),
    ("N5", "the path has no float site, the old domain report is unchanged, "
           "and no held check or Lean claim is made"),
)

_SOURCES = ("engineering/domains.py", "engineering/domains_control.py")


def _pair_row(wa: Wheel, wb: Wheel) -> Dict[str, Any]:
    """One wheel pair's naive and licensed outcomes over its names."""
    pair = (wa, wb)
    names = sorted({q for w in pair for q in wh.wheel_quantities(w)})
    questions = len(names) * (len(names) - 1) * (len(names) - 2) // 2
    naive = dmn.split_system(wheels=pair, split=False)
    row: Dict[str, Any] = {
        "pair": f"{wa.id}/{wb.id}", "names": len(names),
        "questions": questions, "naive_answers": 0, "naive_one_wheel": 0,
        "naive_cross": 0, "licensed_refused": 0,
        "licensed_cross": 0, "licensed_one_wheel": 0,
        "same_formula": 0, "different_formula": 0,
        "with_junction": 0, "without_junction": 0,
        "derivations": [],
    }
    for t in names:
        rest = [q for q in names if q != t]
        for y, z in itertools.combinations(rest, 2):
            found = dmn.derive_relations(t, (y, z), naive)
            if found is None:
                continue
            row["naive_answers"] += 1
            if len(found.wheels) < 2:
                row["naive_one_wheel"] += 1
                continue
            row["naive_cross"] += 1
            record: Dict[str, Any] = {
                "target": t, "inputs": [y, z],
                "naive_formula": found.formula,
                "naive_wheels": list(found.wheels),
                "licensed": None,
            }
            got = dmn.derive_domains(t, (y, z), wheels=pair)
            if not got.answered:
                row["licensed_refused"] += 1
                record["outcome"] = "refused"
            else:
                record["outcome"] = ("one_wheel" if len(got.wheels) == 1
                                     else "cross_wheel")
                record["licensed"] = {
                    "formula": got.formula, "wheels": list(got.wheels),
                    "junctions": list(got.junctions),
                }
                if got.formula == found.formula:
                    row["same_formula"] += 1
                else:
                    row["different_formula"] += 1
                if len(got.wheels) == 1:
                    row["licensed_one_wheel"] += 1
                else:
                    row["licensed_cross"] += 1
                    if got.junctions:
                        row["with_junction"] += 1
                    else:
                        row["without_junction"] += 1
            row["derivations"].append(record)
    return row


def pair_control(pairs: Optional[Sequence[Tuple[Wheel, Wheel]]] = None,
                 wheels: Sequence[Wheel] = ALL_WHEELS) -> Dict[str, Any]:
    """The pair-wise naive control over ``pairs`` (default: every pair of
    ``wheels``).

    Returns ``rows`` for each measured pair, the summed counts of the pairs
    whose naive union uses both wheels, and the ten-wheel subset summary for
    comparison with Phase 66.
    """
    if pairs is None:
        pairs = list(itertools.combinations(wheels, 2))
    rows = [_pair_row(wa, wb) for wa, wb in pairs]
    active = [r for r in rows if r["naive_cross"]]

    def total(key: str) -> int:
        return sum(r[key] for r in active)

    counts = {key: total(key) for key in (
        "naive_answers", "naive_one_wheel", "naive_cross",
        "licensed_refused", "licensed_cross", "licensed_one_wheel",
        "same_formula", "different_formula", "with_junction",
        "without_junction")}
    derivations = [dict(d, pair=r["pair"], pair_names=r["names"])
                   for r in active for d in r["derivations"]]
    ten_ids = {w.id for w in ALL_WHEELS[:10]}
    ten = [r for r in active
           if all(part in ten_ids for part in r["pair"].split("/"))]
    ten_counts = {key: sum(r[key] for r in ten) for key in (
        "naive_cross", "licensed_refused", "licensed_cross",
        "licensed_one_wheel", "same_formula", "different_formula")}
    return {
        "pairs": len(rows), "questions": sum(r["questions"] for r in rows),
        "pairs_with_naive_cross": len(active),
        "counts": counts, "derivations": derivations,
        "ten_wheel": {"pairs": len(ten), "counts": ten_counts},
        "rows": rows,
    }


def control_report() -> Dict[str, Any]:
    """The live pair-wise control and the marks N1-N5."""
    con = pair_control()
    c = con["counts"]
    rows = con["rows"]
    expected_pairs = {f"{a.id}/{b.id}"
                      for a, b in itertools.combinations(ALL_WHEELS, 2)}
    rows_ok = (
        con["pairs"] == len(expected_pairs)
        and {r["pair"] for r in rows} == expected_pairs
        and con["questions"] == sum(r["questions"] for r in rows)
        and all(r["questions"] == r["names"] * (r["names"] - 1)
                * (r["names"] - 2) // 2 for r in rows)
    )
    n1 = rows_ok and con["pairs_with_naive_cross"] > 0
    der = con["derivations"]
    keys = {(d["pair"], d["target"], tuple(d["inputs"])) for d in der}
    recorded_ok = (
        len(der) == c["naive_cross"] and len(keys) == len(der)
        and all(len(d["naive_wheels"]) == 2 for d in der)
        and all((d["outcome"] == "refused") == (d["licensed"] is None)
                for d in der)
        and sum(d["outcome"] == "refused" for d in der)
        == c["licensed_refused"]
        and sum(d["outcome"] == "cross_wheel" for d in der)
        == c["licensed_cross"]
        and sum(d["outcome"] == "one_wheel" for d in der)
        == c["licensed_one_wheel"]
        and sum(d["licensed"] is not None
                and d["licensed"]["formula"] == d["naive_formula"]
                for d in der) == c["same_formula"]
    )
    n2 = c["naive_cross"] > 0 and recorded_ok
    n3 = (c["naive_cross"] > 0
          and c["licensed_refused"] * 4 >= c["naive_cross"] * 3
          and c["different_formula"] == 0)
    n4 = (c["licensed_cross"] == c["with_junction"]
          and c["without_junction"] == 0
          and c["licensed_one_wheel"] + c["licensed_cross"]
          + c["licensed_refused"] == c["naive_cross"])
    root = Path(__file__).resolve().parent.parent
    sites: Dict[str, int] = {}
    certain: Tuple[str, ...] = ()
    for name in _SOURCES:
        path = root / name
        sites.update(exactness.module_float_sites(path))
        certain += tuple(exactness.module_certain_float_divisions(path))
    old = dmn.domains_report(census=True)
    old_wheels = {w["id"] for w in old["wheels"]}
    n5 = (sites == {} and certain == ()
          and old_wheels == {"W11", "W12", "W13", "W14", "W15"}
          and len(old["junctions"]) == 10)
    checks = {
        "coverage_ok": n1, "naive_found_ok": n2,
        "refusal_ok": n3, "jurisdiction_ok": n4,
        "exact_path_ok": n5,
        "model_float_sites": sites, "certain_float_divisions": certain,
    }
    report: Dict[str, Any] = {
        "control": {k: v for k, v in con.items() if k != "rows"},
        "checks": checks,
    }
    report["marks"] = marks_report(report)
    return report


def marks(report: Dict[str, Any]) -> Tuple[Tuple[str, str, bool], ...]:
    c = report["checks"]
    held = {
        "N1": bool(c["coverage_ok"]),
        "N2": bool(c["naive_found_ok"]),
        "N3": bool(c["refusal_ok"]),
        "N4": bool(c["jurisdiction_ok"]),
        "N5": bool(c["exact_path_ok"]),
    }
    return tuple((name, statement, held[name])
                 for name, statement in MARKS)


def marks_report(report: Dict[str, Any]) -> Dict[str, Any]:
    got = marks(report)
    met = [name for name, _, ok in got if ok]
    missed = [name for name, _, ok in got if not ok]
    return {"marks": len(got), "met": len(met), "met_names": met,
            "missed": missed}
