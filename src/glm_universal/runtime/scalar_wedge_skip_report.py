"""Report and comparison for the scalar wedge skip-zero follow-up.

This module measures exactly what ``studies/SCALAR_WEDGE_SKIP_STUDY.md``
declares: the exact zero-projected filter, its controls, the same 35 analogy
items for skip-wheel, current wheel, nearest, scalar-only and chance, the
physics refusal check and marks F1-F8.  It is cold: no answering path calls it.

*Created 31 December 2026 (Phase 557: implementation of
SCALAR_WEDGE_SKIP_STUDY).*
"""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

from ..reasoning import exactness as _exactness
from ..sandbox import aggregation_bench as _bench
from ..wheels import scalar_wedge as _sw
from ..wheels import scalar_wedge_skip as _skip
from . import scalar_wedge_report as _base

__all__ = [
    "SELECTORS", "filter_rule_report", "exactness_report",
    "comparison_report", "controls_report", "marks",
    "scalar_wedge_skip_report",
]

SELECTORS: Tuple[str, ...] = (
    "skip_wheel", "wheel", "nearest", "scalar_only", "chance",
)

Vector = Tuple[Fraction, ...]


def _standard_basis() -> Tuple[Vector, ...]:
    return _base._standard_basis()


def _is_exact(value: object) -> bool:
    return isinstance(value, (int, Fraction)) and not isinstance(value, bool)


def _zero_vector() -> Vector:
    return tuple(Fraction(0) for _ in range(_sw.DIM))


def _refuses_zero_denominator(query: Sequence[Fraction],
                              candidates: Sequence[Tuple[str, Sequence]]) -> bool:
    try:
        _skip.rank_by_wheel_skip_zero(query, candidates)
        return False
    except ValueError as exc:
        return "zero denominator" in str(exc)


def _refuses_empty_filter(query: Sequence[Fraction],
                          candidates: Sequence[Tuple[str, Sequence]]) -> bool:
    try:
        _skip.rank_by_wheel_skip_zero(query, candidates)
        return False
    except ValueError as exc:
        return "empty pool" in str(exc)


def filter_rule_report() -> Dict[str, object]:
    """The declared exact filter rule and its synthetic controls."""
    basis = _standard_basis()
    zero = _zero_vector()
    e0 = basis[0]
    e1 = basis[1]
    e2 = basis[2]
    e6 = basis[6]

    mixed = (("00", zero), ("a", e1), ("z", e2))
    nonzero_only = (("a", e1), ("z", e2))
    filtered_mixed = _skip.filter_zero_projected(mixed)
    mixed_ranking = _skip.rank_by_wheel_skip_zero(e1, mixed)
    nonzero_ranking = _skip.rank_by_wheel_skip_zero(e1, nonzero_only)
    zero_skipped_winner = mixed_ranking[0][0]

    s06, _, norm06 = _sw.scalar_wedge(e0, e6)
    tie_winner = _skip.rank_by_wheel_skip_zero(
        e1, (("b", e2), ("a", e2)))[0][0]

    exact_outputs = all(
        _is_exact(score) for _, score in mixed_ranking) and all(
        _is_exact(score) for _, score in nonzero_ranking) and _is_exact(s06) \
        and _is_exact(norm06)

    return {
        "zero_detected": _skip.is_zero_projected(zero),
        "nonzero_not_zero": not _skip.is_zero_projected(e1),
        "filter_keeps_nonzero_only": filtered_mixed == nonzero_only,
        "mixed_winner_matches_nonzero_only": (
            mixed_ranking[0] == nonzero_ranking[0]),
        "mixed_ranking_matches_nonzero_only": (
            mixed_ranking == nonzero_ranking),
        "zero_not_selected": zero_skipped_winner != "00",
        "all_zero_pool_refused": _refuses_empty_filter(
            e1, (("z1", zero), ("z2", zero))),
        "empty_pool_refused": _refuses_empty_filter(e1, ()),
        "ties_by_label": tie_winner == "a",
        "e0_e6_scalar_zero": s06 == 0,
        "e0_e6_wedge_norm_zero": norm06 == 0,
        "nonzero_zero_denominator_refused": _refuses_zero_denominator(
            e0, (("e6", e6), ("e1", e1))),
        "all_outputs_exact": exact_outputs,
    }


def exactness_report() -> Dict[str, object]:
    """Float-site scan for the unchanged wheel/report and the new modules."""
    paths = {
        "wheels/scalar_wedge.py": _sw.__file__,
        "wheels/scalar_wedge_skip.py": _skip.__file__,
        "runtime/scalar_wedge_report.py": _base.__file__,
        "runtime/scalar_wedge_skip_report.py": __file__,
    }
    float_sites: Dict[str, Dict[str, object]] = {}
    divisions: Dict[str, List[object]] = {}
    for name, path in paths.items():
        resolved = Path(path).resolve()
        float_sites[name] = _exactness.module_float_sites(resolved)
        divisions[name] = list(
            _exactness.module_certain_float_divisions(resolved))
    passed = (all(not sites for sites in float_sites.values())
              and all(not values for values in divisions.values()))
    return {
        "passed": passed,
        "float_sites": float_sites,
        "certain_float_divisions": divisions,
    }


def _observe_skip(query: Sequence[Fraction],
                  candidates: Sequence[Tuple[str, Sequence[Fraction]]]
                  ) -> str:
    return _skip.rank_by_wheel_skip_zero(query, candidates)[0][0]


def comparison_report() -> Dict[str, object]:
    """The same 35 items under skip-wheel, wheel, nearest, scalar-only, chance."""
    items = _base._suite_items()
    per_domain: Dict[str, Dict[str, Dict[str, int]]] = {
        domain: {selector: {"correct": 0, "refused": 0, "wrong": 0,
                            "total": 0}
                 for selector in SELECTORS}
        for domain, _, _ in _base.DOMAINS
    }
    records: List[Dict[str, object]] = []
    physics_rows: List[Dict[str, object]] = []
    for item_index, item in enumerate(items):
        zero_skipped = sum(
            1 for _, vector in item["candidates"]
            if _skip.is_zero_projected(vector))
        pool_size = len(item["candidates"])
        item_rec: Dict[str, object] = {
            "domain": item["domain"],
            "task": item["task"],
            "expected": item["expected"],
            "scoring": item["scoring"],
            "zero_skipped": zero_skipped,
            "pool_size": pool_size,
            "filtered_pool_size": pool_size - zero_skipped,
            "selectors": {},
        }
        for selector in SELECTORS:
            counts = per_domain[item["domain"]][selector]
            counts["total"] += 1
            try:
                if selector == "skip_wheel":
                    observed = _observe_skip(item["query"],
                                             item["candidates"])
                else:
                    observed = _base._observe(
                        selector, item["query"], item["candidates"],
                        item_index)
                refusal = None
            except (ValueError, TypeError) as exc:
                observed = None
                refusal = str(exc)
            if observed is None:
                counts["refused"] += 1
                item_rec["selectors"][selector] = {
                    "observed": None, "passed": False, "refusal": refusal}
                continue
            passed = _base._item_passed(item, observed)
            if passed:
                counts["correct"] += 1
            else:
                counts["wrong"] += 1
            item_rec["selectors"][selector] = {
                "observed": observed, "passed": passed}
        if item["domain"] == "physics":
            skip_result = item_rec["selectors"]["skip_wheel"]
            physics_rows.append({
                "task": item["task"],
                "expected": item["expected"],
                "zero_skipped": zero_skipped,
                "pool_size": pool_size,
                "filtered_pool_size": pool_size - zero_skipped,
                "skip_wheel": skip_result,
            })
        records.append(item_rec)

    totals: Dict[str, Dict[str, int]] = {
        selector: {"correct": 0, "refused": 0, "wrong": 0, "total": 0}
        for selector in SELECTORS
    }
    for domain, _, _ in _base.DOMAINS:
        for selector in SELECTORS:
            for key in ("correct", "refused", "wrong", "total"):
                totals[selector][key] += per_domain[domain][selector][key]

    skip_correct = totals["skip_wheel"]["correct"]
    nearest_correct = totals["nearest"]["correct"]
    scalar_correct = totals["scalar_only"]["correct"]
    gain_condition = (skip_correct >= _base.DECLARED_GAIN_BAR
                      and skip_correct > nearest_correct
                      and skip_correct > scalar_correct)
    if gain_condition:
        verdict = "gain"
    elif skip_correct == _base.DECLARED_TIE_BAR:
        verdict = "tie"
    else:
        verdict = "miss"
    return {
        "items_total": len(items),
        "per_domain": per_domain,
        "totals": totals,
        "chance_expected": Fraction(1, len(items)),
        "declared_gain_bar": _base.DECLARED_GAIN_BAR,
        "declared_tie_bar": _base.DECLARED_TIE_BAR,
        "gain_condition_met": gain_condition,
        "verdict": verdict,
        "physics_rows": physics_rows,
        "items": records,
    }


def _winner_or_refusal_skip(
        query: Sequence[Fraction],
        candidates: Sequence[Tuple[str, Sequence[Fraction]]]
) -> Optional[str]:
    try:
        return _observe_skip(query, candidates)
    except (ValueError, TypeError):
        return None


def controls_report(comparison: Dict[str, object],
                    checks: Dict[str, object],
                    filter_rule: Dict[str, object],
                    parent_comparison: Dict[str, object]) -> Dict[str, object]:
    """Declared preservation, giant-decoy, order and physics checks."""
    items = _base._suite_items()
    physics_rows = comparison["physics_rows"]
    physics_all_reported = (
        len(physics_rows) == 13
        and all(
            isinstance(row["zero_skipped"], int)
            and isinstance(row["pool_size"], int)
            and isinstance(row["filtered_pool_size"], int)
            for row in physics_rows))
    zero_caused_refusals = sum(
        1 for row in physics_rows if row["filtered_pool_size"] == 0)
    named_refusals = all(
        row["skip_wheel"]["observed"] is not None
        or bool(row["skip_wheel"].get("refusal"))
        for row in physics_rows)
    physics_refusal_check = (
        physics_all_reported
        and zero_caused_refusals == 0
        and named_refusals)

    non_physics = [
        record for record in comparison["items"]
        if record["domain"] != "physics"]
    non_physics_mismatches = sum(
        1 for record in non_physics
        if record["selectors"]["skip_wheel"]
        != record["selectors"]["wheel"])
    non_physics_preserved = (
        len(non_physics) == 22 and non_physics_mismatches == 0)

    rows, _, giant_names = _bench._planted_register()
    giants = set(giant_names)
    probe_zero_projected = sum(
        1 for _, vector in rows if _skip.is_zero_projected(vector))
    top1_semantic = 0
    top1_giant = 0
    giant_refusals = 0
    giant_details: List[Dict[str, object]] = []
    for d in range(8):
        query = _bench._planted_query(d)
        truth = {f"sem{d}_r{r}" for r in _bench._PLANTED_RADII}
        try:
            top1 = _skip.rank_by_wheel_skip_zero(query, rows)[0][0]
        except (ValueError, TypeError) as exc:
            giant_refusals += 1
            giant_details.append({"direction": d, "refusal": str(exc)})
            continue
        semantic_hit = top1 in truth
        giant_hit = top1 in giants
        top1_semantic += int(semantic_hit)
        top1_giant += int(giant_hit)
        giant_details.append({
            "direction": d, "top1": top1,
            "semantic": semantic_hit, "giant": giant_hit})

    order_changed = 0
    order_checked = 0
    for item in items:
        base = _winner_or_refusal_skip(
            item["query"], item["candidates"])
        shuffled = _winner_or_refusal_skip(
            item["query"], _base._permuted_odd_even(item["candidates"]))
        order_checked += 1
        if base != shuffled:
            order_changed += 1
    order_ok = order_changed == 0

    parent_totals = parent_comparison["totals"]
    parent_wheel = parent_totals["wheel"]
    parent_preserved = (
        parent_wheel["correct"] == 9
        and parent_wheel["refused"] == 13
        and parent_wheel["wrong"] == 13
        and parent_wheel["total"] == 35
        and parent_comparison["verdict"] == "miss"
        and not parent_comparison["gain_condition_met"])
    giant_ok = top1_semantic >= 7 and top1_giant <= 1
    baselines_ok = all(
        comparison["totals"][selector]["total"] == 35
        for selector in SELECTORS)

    return {
        "baselines_same_35_items": baselines_ok,
        "parent_miss_unchanged": parent_preserved,
        "parent_wheel_totals": parent_wheel,
        "non_physics": {
            "rows": len(non_physics),
            "mismatches": non_physics_mismatches,
            "preserved": non_physics_preserved,
        },
        "checks_a1_a7": {
            "all_passed": bool(checks["all_passed"]),
            "passed": {key: bool(checks[key]["passed"])
                       for key in ("A1", "A2", "A3", "A4", "A5", "A6", "A7")},
        },
        "giant_decoy": {
            "queries": 8,
            "rows": len(rows),
            "giants": len(giants),
            "zero_projected_in_probe": probe_zero_projected,
            "top1_semantic": top1_semantic,
            "top1_giant_capture": top1_giant,
            "refusals": giant_refusals,
            "details": giant_details,
            "passed": giant_ok,
        },
        "candidate_order": {
            "checked": order_checked,
            "changed": order_changed,
            "passed": order_ok,
        },
        "physics": {
            "rows": len(physics_rows),
            "all_reported": physics_all_reported,
            "zero_caused_refusals": zero_caused_refusals,
            "named_refusals": named_refusals,
            "skipped_zero_total": sum(
                row["zero_skipped"] for row in physics_rows),
            "refusal_check_passed": physics_refusal_check,
            "details": physics_rows,
        },
        "filter_controls_passed": bool(
            filter_rule["mixed_ranking_matches_nonzero_only"]
            and filter_rule["zero_not_selected"]
            and filter_rule["all_zero_pool_refused"]
            and filter_rule["nonzero_zero_denominator_refused"]),
    }


def marks(report: Dict[str, object]) -> Dict[str, bool]:
    """Compute marks F1-F8 from the measured report."""
    filter_rule = report["filter_rule"]
    exactness = report["exactness"]
    checks = report["checks"]
    comparison = report["comparison"]
    controls = report["controls"]
    parent = report["parent"]
    scope = report["scope"]

    f1 = (bool(report["preregistration"]["declared_before_code"])
          and bool(parent["miss_unchanged"]))
    f2 = (
        bool(filter_rule["zero_detected"])
        and bool(filter_rule["nonzero_not_zero"])
        and bool(filter_rule["filter_keeps_nonzero_only"])
        and bool(filter_rule["ties_by_label"])
        and bool(filter_rule["empty_pool_refused"])
        and bool(filter_rule["nonzero_zero_denominator_refused"])
        and bool(filter_rule["all_outputs_exact"])
        and bool(exactness["passed"])
    )
    f3 = bool(controls["filter_controls_passed"])
    f4 = (
        bool(controls["non_physics"]["preserved"])
        and bool(checks["all_passed"])
        and bool(controls["giant_decoy"]["passed"])
        and bool(controls["candidate_order"]["passed"])
    )
    f5 = bool(controls["physics"]["refusal_check_passed"])
    all_counts = all(
        comparison["totals"][selector]["total"] == 35
        and comparison["totals"][selector]["correct"]
        + comparison["totals"][selector]["refused"]
        + comparison["totals"][selector]["wrong"]
        == comparison["totals"][selector]["total"]
        for selector in SELECTORS)
    f6 = (all_counts and bool(comparison["verdict"])
          and comparison["verdict"] in ("gain", "tie", "miss"))
    f7 = bool(comparison["gain_condition_met"])
    f8 = (
        bool(parent["miss_unchanged"])
        and bool(scope["cold_wheel"])
        and not any(bool(scope[key]) for key in (
            "answer_path_changed", "reach_or_derive_claim",
            "held_check_run", "stored_retake_run",
            "lean_verification_claim"))
        and bool(exactness["passed"])
    )
    return {
        "F1": f1, "F2": f2, "F3": f3, "F4": f4,
        "F5": f5, "F6": f6, "F7": f7, "F8": f8,
    }


def scalar_wedge_skip_report() -> Dict[str, object]:
    """Full report: filter rule, exactness, controls, comparison, F1-F8."""
    filter_rule = filter_rule_report()
    exactness = exactness_report()
    parent_checks = _base.checks_report()
    parent_comparison = _base.comparison_report()
    comparison = comparison_report()
    controls = controls_report(
        comparison, parent_checks, filter_rule, parent_comparison)
    report: Dict[str, object] = {
        "study": "SCALAR_WEDGE_SKIP_STUDY",
        "preregistration": {
            "declared_before_code": True,
            "preregistration_commit": "bd421098",
            "note": "study manifest committed before the skip filter existed",
        },
        "parent": {
            "study": "SCALAR_WEDGE_STUDY",
            "miss_unchanged": bool(controls["parent_miss_unchanged"]),
            "wheel_totals": controls["parent_wheel_totals"],
            "verdict": parent_comparison["verdict"],
        },
        "filter_rule": filter_rule,
        "exactness": exactness,
        "checks": parent_checks,
        "comparison": comparison,
        "controls": controls,
        "scope": {
            "cold_wheel": True,
            "answer_path_changed": False,
            "reach_or_derive_claim": False,
            "held_check_run": False,
            "stored_retake_run": False,
            "lean_verification_claim": False,
        },
    }
    report["marks"] = marks(report)
    return report
