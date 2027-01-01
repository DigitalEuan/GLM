"""Report and comparison for the scalar wedge zero-score readout follow-up.

This module measures exactly what ``studies/SCALAR_WEDGE_READOUT_STUDY.md``
declares: the declared ``Q_R`` zero-score rule, its controls, the same 35
analogy items for readout, skip-wheel, wheel, nearest, scalar-only and
chance, the 5 remaining physics refusals and marks R1-R8.  It is cold: no
answering path calls it.

*Created 31 December 2026 (Phase 560: implementation of
SCALAR_WEDGE_READOUT_STUDY).*
*Last altered 1 January 2027 (review pass: merged the candidate count loop,
dropped a redundant refusal check, added the post-hoc wrong-answer
diagnostic; measurement and marks unchanged).*
"""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

from ..reasoning import exactness as _exactness
from ..sandbox import aggregation_bench as _bench
from ..wheels import scalar_wedge as _sw
from ..wheels import scalar_wedge_readout as _ro
from ..wheels import scalar_wedge_skip as _skip
from . import scalar_wedge_report as _base
from . import scalar_wedge_skip_report as _skip_report

__all__ = [
    "SELECTORS", "readout_rule_report", "exactness_report",
    "comparison_report", "error_analysis_report", "controls_report", "marks",
    "scalar_wedge_readout_report",
]

SELECTORS: Tuple[str, ...] = (
    "readout", "skip_wheel", "wheel", "nearest", "scalar_only", "chance",
)

Vector = Tuple[Fraction, ...]


def _is_exact(value: object) -> bool:
    return isinstance(value, (int, Fraction)) and not isinstance(value, bool)


def _is_zero_denominator(query: Sequence[Fraction],
                         candidate: Sequence[Fraction]) -> bool:
    s, _, norm2 = _sw.scalar_wedge(query, candidate)
    return s * s + norm2 == 0


def _refusal_message(rank_fn, query: Sequence[Fraction],
                     candidates: Sequence[Tuple[str, Sequence]]) -> str:
    try:
        rank_fn(query, candidates)
    except ValueError as exc:
        return str(exc)
    return ""


def readout_rule_report() -> Dict[str, object]:
    """The declared exact zero-score rule and its synthetic controls."""
    basis = _base._standard_basis()
    zero = tuple(Fraction(0) for _ in range(_sw.DIM))
    e0 = basis[0]
    e1 = basis[1]
    e2 = basis[2]
    e6 = basis[6]
    twice_e0 = tuple(Fraction(2) * value for value in e0)
    minus_twice_e0 = tuple(Fraction(-2) * value for value in e0)

    # Q_R equals Q_S whenever the denominator is nonzero.
    pairs = (
        (e0, e1), (e1, e2), (e0, twice_e0), (e6, e6),
        (twice_e0, minus_twice_e0), (basis[23], basis[0]),
    )
    equals_qs = True
    for query, candidate in pairs:
        s, _, norm2 = _sw.scalar_wedge(query, candidate)
        if s * s + norm2 == 0:
            equals_qs = False
            continue
        if _ro.readout_qr(query, candidate) != _sw.wheel_readout(
                query, candidate):
            equals_qs = False

    s06, _, norm06 = _sw.scalar_wedge(e0, e6)
    qs_refused = "zero denominator" in _refusal_message(
        _sw.rank_by_wheel, e0, (("e6", e6), ("e1", e1)))
    qr06 = _ro.readout_qr(e0, e6)

    mixed_pool = (("pos", twice_e0), ("zero", e6), ("neg", minus_twice_e0))
    mixed = _ro.rank_by_readout(e0, mixed_pool)
    mixed_order = [name for name, _ in mixed]
    scores = {name: score for name, score in mixed}

    tie_winner = _ro.rank_by_readout(
        e0, (("b", e6), ("a", e6)))[0][0]

    zero_pool_refused = "empty pool" in _refusal_message(
        _ro.rank_by_readout, e1, (("z1", zero), ("z2", zero)))
    empty_pool_refused = "empty pool" in _refusal_message(
        _ro.rank_by_readout, e1, ())
    zero_mixed = _ro.rank_by_readout(
        e0, (("zz", zero), ("pos", twice_e0)))
    zero_not_selected = zero_mixed[0][0] == "pos" and all(
        name != "zz" for name, _ in zero_mixed)

    exact_outputs = all(
        _is_exact(score) for _, score in mixed) and _is_exact(qr06) \
        and _is_exact(s06) and _is_exact(norm06) \
        and all(_is_exact(score) for _, score in zero_mixed)

    return {
        "qr_equals_qs_on_nonzero_denominator": equals_qs,
        "e0_e6_scalar_zero": s06 == 0,
        "e0_e6_wedge_norm_zero": norm06 == 0,
        "e0_e6_qs_refused": qs_refused,
        "e0_e6_qr_zero": qr06 == 0,
        "mixed_pool_order": mixed_order,
        "mixed_pool_scores": scores,
        "positive_zero_negative_order": mixed_order == ["pos", "zero", "neg"],
        "all_zero_denominator_tie_winner": tie_winner,
        "all_zero_denominator_ties_by_label": tie_winner == "a",
        "all_zero_projected_pool_refused": zero_pool_refused,
        "empty_pool_refused": empty_pool_refused,
        "zero_not_selected": zero_not_selected,
        "all_outputs_exact": exact_outputs,
    }


def exactness_report() -> Dict[str, object]:
    """Float-site scan for the unchanged, skip and readout modules."""
    paths = {
        "wheels/scalar_wedge.py": _sw.__file__,
        "wheels/scalar_wedge_skip.py": _skip.__file__,
        "wheels/scalar_wedge_readout.py": _ro.__file__,
        "runtime/scalar_wedge_report.py": _base.__file__,
        "runtime/scalar_wedge_skip_report.py": _skip_report.__file__,
        "runtime/scalar_wedge_readout_report.py": __file__,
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


def _observe_readout(query: Sequence[Fraction],
                     candidates: Sequence[Tuple[str, Sequence[Fraction]]]
                     ) -> str:
    return _ro.rank_by_readout(query, candidates)[0][0]


def comparison_report() -> Dict[str, object]:
    """The same 35 items under readout, skip-wheel, wheel, nearest, scalar, chance."""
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
        zero_skipped = 0
        zero_denominator_scored = 0
        for _, vector in item["candidates"]:
            if _skip.is_zero_projected(vector):
                zero_skipped += 1
            elif _is_zero_denominator(item["query"], vector):
                zero_denominator_scored += 1
        pool_size = len(item["candidates"])
        item_rec: Dict[str, object] = {
            "domain": item["domain"],
            "task": item["task"],
            "expected": item["expected"],
            "scoring": item["scoring"],
            "zero_skipped": zero_skipped,
            "zero_denominator_scored": zero_denominator_scored,
            "pool_size": pool_size,
            "filtered_pool_size": pool_size - zero_skipped,
            "selectors": {},
        }
        for selector in SELECTORS:
            counts = per_domain[item["domain"]][selector]
            counts["total"] += 1
            try:
                if selector == "readout":
                    observed = _observe_readout(item["query"],
                                                item["candidates"])
                elif selector == "skip_wheel":
                    observed = _skip_report._observe_skip(
                        item["query"], item["candidates"])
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
            readout_result = item_rec["selectors"]["readout"]
            physics_rows.append({
                "task": item["task"],
                "expected": item["expected"],
                "zero_skipped": zero_skipped,
                "zero_denominator_scored": zero_denominator_scored,
                "pool_size": pool_size,
                "filtered_pool_size": pool_size - zero_skipped,
                "readout": readout_result,
                "skip_wheel": item_rec["selectors"]["skip_wheel"],
                "skip_wheel_refused":
                    item_rec["selectors"]["skip_wheel"]["observed"] is None,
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

    readout_correct = totals["readout"]["correct"]
    nearest_correct = totals["nearest"]["correct"]
    scalar_correct = totals["scalar_only"]["correct"]
    gain_condition = (readout_correct >= _base.DECLARED_GAIN_BAR
                      and readout_correct > nearest_correct
                      and readout_correct > scalar_correct)
    if gain_condition:
        verdict = "gain"
    elif readout_correct == _base.DECLARED_TIE_BAR:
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


def error_analysis_report(comparison: Dict[str, object]) -> Dict[str, object]:
    """Post-hoc diagnostic of wrong readout rows; no mark depends on it."""
    items = _base._suite_items()
    rows: List[Dict[str, object]] = []
    for item, record in zip(items, comparison["items"]):
        readout = record["selectors"]["readout"]
        if readout["passed"]:
            continue
        query = item["query"]
        expected = item["expected"]
        observed = readout["observed"]
        pool_names = {name for name, _ in item["candidates"]}
        ranked = _ro.rank_by_readout(query, item["candidates"])
        names = [name for name, _ in ranked]
        scores = dict(ranked)
        expected_vec = item["expected_vector"]
        expected_score = (
            _ro.readout_qr(query, expected_vec)
            if not _skip.is_zero_projected(expected_vec) else None)
        top_score = ranked[0][1]
        outranking = (sum(1 for _, score in ranked
                          if expected_score is not None
                          and score > expected_score)
                      if expected_score is not None else None)
        rows.append({
            "domain": record["domain"],
            "task": record["task"],
            "expected": expected,
            "observed": observed,
            "expected_in_pool": expected in pool_names,
            "expected_score": expected_score,
            "observed_score": scores.get(observed),
            "expected_rank": (names.index(expected) + 1
                              if expected in names else None),
            "outranking_count": outranking,
            "expected_tied_at_top": (expected_score is not None
                                     and expected_score == top_score),
            "expected_score_negative": (expected_score is not None
                                        and expected_score < 0),
        })
    tied = [row for row in rows if row["expected_tied_at_top"]]
    outranked = [row for row in rows
                 if row["outranking_count"] and row["outranking_count"] > 0]
    return {
        "post_hoc": True,
        "note": "Diagnostic only; no pre-registered mark or verdict uses it.",
        "rows": rows,
        "wrong_total": len(rows),
        "expected_tied_at_top": len(tied),
        "expected_tied_at_top_lost_by_label": sum(
            1 for row in tied if row["observed"] != row["expected"]),
        "expected_outranked": len(outranked),
        "expected_excluded_from_pool": sum(
            1 for row in rows if not row["expected_in_pool"]),
        "expected_score_negative": sum(
            1 for row in rows if row["expected_score_negative"]),
        "by_domain": {
            domain: sum(1 for row in rows if row["domain"] == domain)
            for domain in ("chemistry", "lexicon", "physics")
        },
    }


def _winner_or_refusal_readout(
        query: Sequence[Fraction],
        candidates: Sequence[Tuple[str, Sequence[Fraction]]]
) -> Optional[str]:
    try:
        return _observe_readout(query, candidates)
    except (ValueError, TypeError):
        return None


def controls_report(comparison: Dict[str, object],
                    checks: Dict[str, object],
                    readout_rule: Dict[str, object],
                    parent_comparison: Dict[str, object]) -> Dict[str, object]:
    """Declared preservation, giant-decoy, order, baseline and physics checks."""
    items = _base._suite_items()
    totals = comparison["totals"]
    per_domain = comparison["per_domain"]

    # Recorded parent and skip-zero records, re-measured on the same items.
    parent_wheel = parent_comparison["totals"]["wheel"]
    parent_preserved = (
        parent_wheel["correct"] == 9
        and parent_wheel["refused"] == 13
        and parent_wheel["wrong"] == 13
        and parent_wheel["total"] == 35
        and parent_comparison["verdict"] == "miss"
        and not parent_comparison["gain_condition_met"])
    skip_totals = totals["skip_wheel"]
    skip_physics = per_domain["physics"]["skip_wheel"]
    skip_preserved = (
        skip_totals == {"correct": 17, "refused": 5, "wrong": 13,
                        "total": 35}
        and per_domain["chemistry"]["skip_wheel"]["correct"] == 4
        and per_domain["lexicon"]["skip_wheel"]["correct"] == 5
        and skip_physics == {"correct": 8, "refused": 5, "wrong": 0,
                             "total": 13})

    non_physics = [
        record for record in comparison["items"]
        if record["domain"] != "physics"]
    non_physics_mismatches = sum(
        1 for record in non_physics
        if record["selectors"]["readout"] != record["selectors"]["skip_wheel"])
    non_physics_preserved = (
        len(non_physics) == 22 and non_physics_mismatches == 0)

    answered_physics = [
        record for record in comparison["items"]
        if record["domain"] == "physics"
        and record["selectors"]["skip_wheel"]["observed"] is not None]
    physics_answered_mismatches = sum(
        1 for record in answered_physics
        if record["selectors"]["readout"] != record["selectors"]["skip_wheel"])
    answered_preserved = (
        len(answered_physics) == 8 and physics_answered_mismatches == 0)
    preserved_mismatches = non_physics_mismatches + physics_answered_mismatches

    # Baselines on the same 35 items.
    baselines = {
        "wheel": totals["wheel"],
        "skip_wheel": totals["skip_wheel"],
        "nearest": totals["nearest"],
        "scalar_only": totals["scalar_only"],
        "chance": totals["chance"],
    }
    baselines_match = (
        totals["wheel"] == {"correct": 9, "refused": 13, "wrong": 13,
                            "total": 35}
        and totals["skip_wheel"] == {"correct": 17, "refused": 5, "wrong": 13,
                                     "total": 35}
        and totals["nearest"] == {"correct": 26, "refused": 0, "wrong": 9,
                                  "total": 35}
        and totals["scalar_only"] == {"correct": 0, "refused": 0, "wrong": 35,
                                      "total": 35}
        and totals["chance"] == {"correct": 0, "refused": 0, "wrong": 35,
                                 "total": 35})

    # Giant-decoy probe under the readout selector.
    rows, _, giant_names = _bench._planted_register()
    giants = set(giant_names)
    probe_zero_projected = sum(
        1 for _, vector in rows if _skip.is_zero_projected(vector))
    probe_zero_denominator = sum(
        1 for _, vector in rows
        if not _skip.is_zero_projected(vector)
        and _is_zero_denominator(_bench._planted_query(0), vector))
    top1_semantic = 0
    top1_giant = 0
    giant_refusals = 0
    giant_details: List[Dict[str, object]] = []
    for d in range(8):
        query = _bench._planted_query(d)
        truth = {f"sem{d}_r{r}" for r in _bench._PLANTED_RADII}
        try:
            top1 = _ro.rank_by_readout(query, rows)[0][0]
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
        base = _winner_or_refusal_readout(
            item["query"], item["candidates"])
        shuffled = _winner_or_refusal_readout(
            item["query"], _base._permuted_odd_even(item["candidates"]))
        order_checked += 1
        if base != shuffled:
            order_changed += 1
    order_ok = order_changed == 0
    giant_ok = top1_semantic >= 7 and top1_giant <= 1 and giant_refusals == 0

    # Physics rows and the 5 remaining skip-wheel refusals.
    physics_rows = comparison["physics_rows"]
    physics_all_reported = (
        len(physics_rows) == 13
        and all(
            isinstance(row["zero_skipped"], int)
            and isinstance(row["zero_denominator_scored"], int)
            and isinstance(row["pool_size"], int)
            and isinstance(row["filtered_pool_size"], int)
            for row in physics_rows))
    previously_refused = [
        row for row in physics_rows if row["skip_wheel_refused"]]
    resolved = [
        row for row in previously_refused
        if row["readout"]["observed"] is not None]
    readout_refusals = [
        row for row in physics_rows
        if row["readout"]["observed"] is None]
    physics_check_passed = (
        physics_all_reported
        and len(previously_refused) == 5
        and len(resolved) == 5
        and len(readout_refusals) == 0)

    return {
        "parent_miss_unchanged": parent_preserved,
        "parent_wheel_totals": parent_wheel,
        "skip_miss_unchanged": skip_preserved,
        "skip_wheel_totals": skip_totals,
        "skip_zero_physics_totals": skip_physics,
        "non_physics": {
            "rows": len(non_physics),
            "mismatches": non_physics_mismatches,
            "preserved": non_physics_preserved,
        },
        "answered_physics": {
            "rows": len(answered_physics),
            "mismatches": physics_answered_mismatches,
            "preserved": answered_preserved,
        },
        "preserved_outcome_mismatches": preserved_mismatches,
        "checks_a1_a7": {
            "all_passed": bool(checks["all_passed"]),
            "passed": {key: bool(checks[key]["passed"])
                       for key in ("A1", "A2", "A3", "A4", "A5", "A6", "A7")},
        },
        "baselines": {
            "totals": baselines,
            "match_recorded": baselines_match,
        },
        "giant_decoy": {
            "queries": 8,
            "rows": len(rows),
            "giants": len(giants),
            "zero_projected_in_probe": probe_zero_projected,
            "zero_denominator_in_probe": probe_zero_denominator,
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
            "previously_refused": len(previously_refused),
            "resolved": len(resolved),
            "readout_refusals": len(readout_refusals),
            "skipped_zero_total": sum(
                row["zero_skipped"] for row in physics_rows),
            "zero_denominator_total": sum(
                row["zero_denominator_scored"] for row in physics_rows),
            "refusal_check_passed": physics_check_passed,
            "details": physics_rows,
        },
        "readout_rule_controls_passed": bool(
            readout_rule["qr_equals_qs_on_nonzero_denominator"]
            and readout_rule["positive_zero_negative_order"]
            and readout_rule["all_zero_denominator_ties_by_label"]
            and readout_rule["all_zero_projected_pool_refused"]
            and readout_rule["empty_pool_refused"]),
    }


def marks(report: Dict[str, object]) -> Dict[str, bool]:
    """Compute marks R1-R8 from the measured report."""
    readout_rule = report["readout_rule"]
    exactness = report["exactness"]
    checks = report["checks"]
    comparison = report["comparison"]
    controls = report["controls"]
    scope = report["scope"]

    r1 = (bool(report["preregistration"]["declared_before_code"])
          and bool(controls["parent_miss_unchanged"])
          and bool(controls["skip_miss_unchanged"]))
    r2 = (
        bool(readout_rule["qr_equals_qs_on_nonzero_denominator"])
        and bool(readout_rule["e0_e6_qr_zero"])
        and bool(readout_rule["e0_e6_qs_refused"])
        and bool(readout_rule["zero_not_selected"])
        and bool(readout_rule["empty_pool_refused"])
        and bool(readout_rule["all_zero_denominator_ties_by_label"])
        and bool(readout_rule["all_outputs_exact"])
        and bool(exactness["passed"])
    )
    r3 = bool(controls["readout_rule_controls_passed"])
    r4 = (
        bool(controls["non_physics"]["preserved"])
        and bool(controls["answered_physics"]["preserved"])
        and int(controls["preserved_outcome_mismatches"]) == 0
        and bool(checks["all_passed"])
        and bool(controls["baselines"]["match_recorded"])
        and bool(controls["giant_decoy"]["passed"])
        and bool(controls["candidate_order"]["passed"])
    )
    r5 = bool(controls["physics"]["refusal_check_passed"])
    all_counts = all(
        comparison["totals"][selector]["total"] == 35
        and comparison["totals"][selector]["correct"]
        + comparison["totals"][selector]["refused"]
        + comparison["totals"][selector]["wrong"]
        == comparison["totals"][selector]["total"]
        for selector in SELECTORS)
    r6 = (all_counts
          and comparison["verdict"] in ("gain", "tie", "miss"))
    r7 = bool(comparison["gain_condition_met"])
    r8 = (
        bool(controls["parent_miss_unchanged"])
        and bool(controls["skip_miss_unchanged"])
        and bool(scope["cold_wheel"])
        and not any(bool(scope[key]) for key in (
            "answer_path_changed", "reach_or_derive_claim",
            "held_check_run", "stored_retake_run",
            "lean_verification_claim"))
        and bool(exactness["passed"])
    )
    return {
        "R1": r1, "R2": r2, "R3": r3, "R4": r4,
        "R5": r5, "R6": r6, "R7": r7, "R8": r8,
    }


def scalar_wedge_readout_report() -> Dict[str, object]:
    """Full report: readout rule, exactness, controls, comparison, R1-R8."""
    readout_rule = readout_rule_report()
    exactness = exactness_report()
    parent_checks = _base.checks_report()
    parent_comparison = _base.comparison_report()
    comparison = comparison_report()
    controls = controls_report(
        comparison, parent_checks, readout_rule, parent_comparison)
    report: Dict[str, object] = {
        "study": "SCALAR_WEDGE_READOUT_STUDY",
        "preregistration": {
            "declared_before_code": True,
            "preregistration_commit": "3e8cdbc1",
            "note": "study manifest committed before the readout rule existed",
        },
        "parent": {
            "study": "SCALAR_WEDGE_STUDY",
            "miss_unchanged": bool(controls["parent_miss_unchanged"]),
            "wheel_totals": controls["parent_wheel_totals"],
            "verdict": parent_comparison["verdict"],
        },
        "skip_study": {
            "study": "SCALAR_WEDGE_SKIP_STUDY",
            "miss_unchanged": bool(controls["skip_miss_unchanged"]),
            "skip_wheel_totals": controls["skip_wheel_totals"],
            "physics_totals": controls["skip_zero_physics_totals"],
        },
        "readout_rule": readout_rule,
        "exactness": exactness,
        "checks": parent_checks,
        "comparison": comparison,
        "controls": controls,
        "error_analysis": error_analysis_report(comparison),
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
