"""Report and comparison for the scalar wedge top-score tie follow-up.

This module measures exactly what ``studies/SCALAR_WEDGE_TIE_STUDY.md``
declares: two label-free top-tie arms for the readout (arm R refuses a top
tie, arm K narrows it by exact keys and refuses only a full tie), their rule
controls, the same 35 analogy items for eight selectors, the tie census and
marks T1-T8.  It is cold: no answering path calls it.

*Created 1 January 2027 (Phase 563: implementation of
SCALAR_WEDGE_TIE_STUDY).*
*Last altered 1 January 2027 (review pass: dropped duplicate control
vectors, counted the probe top ties and zero denominators once over all
eight queries; measurement and marks unchanged).*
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
from ..wheels import scalar_wedge_tie as _tie
from . import scalar_wedge_readout_report as _ro_report
from . import scalar_wedge_report as _base
from . import scalar_wedge_skip_report as _skip_report

__all__ = [
    "SELECTORS", "ARM_SELECTORS", "rule_controls_report", "exactness_report",
    "comparison_report", "controls_report", "marks",
    "scalar_wedge_tie_report",
]

ARM_SELECTORS: Tuple[str, ...] = ("arm_r", "arm_k")

SELECTORS: Tuple[str, ...] = (
    "arm_r", "arm_k", "readout", "skip_wheel", "wheel", "nearest",
    "scalar_only", "chance",
)

Vector = Tuple[Fraction, ...]


def _is_exact(value: object) -> bool:
    return isinstance(value, (int, Fraction)) and not isinstance(value, bool)


def _is_zero_denominator(query: Sequence[Fraction],
                         candidate: Sequence[Fraction]) -> bool:
    s, _, norm2 = _sw.scalar_wedge(query, candidate)
    return s * s + norm2 == 0


def _arm_name(selector: str) -> str:
    return "R" if selector == "arm_r" else "K"


def _decide_selector(selector: str, query: Sequence[Fraction],
                     candidates: Sequence[Tuple[str, Sequence[Fraction]]]
                     ) -> Dict[str, object]:
    return _tie.decide_arm(_arm_name(selector), query, candidates)


def _observe_selector(selector: str, query: Sequence[Fraction],
                      candidates: Sequence[Tuple[str, Sequence[Fraction]]],
                      item_index: int) -> str:
    if selector in ARM_SELECTORS:
        decision = _decide_selector(selector, query, candidates)
        if decision["winner"] is None:
            raise ValueError(
                f"scalar_wedge_tie: {decision['refusal']} "
                f"({decision['refusal_count']} candidates at top score)")
        return str(decision["winner"])
    if selector == "readout":
        return _ro_report._observe_readout(query, candidates)
    if selector == "skip_wheel":
        return _skip_report._observe_skip(query, candidates)
    return _base._observe(selector, query, candidates, item_index)


def _refusal_reason(selector: str, query: Sequence[Fraction],
                    candidates: Sequence[Tuple[str, Sequence[Fraction]]]
                    ) -> Optional[str]:
    try:
        _observe_selector(selector, query, candidates, 0)
    except ValueError as exc:
        return str(exc)
    return None


def rule_controls_report() -> Dict[str, object]:
    """The declared exact top-tie rule controls on synthetic 24-vector pools."""
    basis = _base._standard_basis()
    zero = tuple(Fraction(0) for _ in range(_sw.DIM))
    e0 = basis[0]
    e1 = basis[1]
    e2 = basis[2]
    e3 = basis[3]
    e6 = basis[6]
    e10 = basis[10]
    twice_e0 = tuple(Fraction(2) * value for value in e0)
    minus_twice_e0 = tuple(Fraction(-2) * value for value in e0)
    abs_tie_early = tuple(
        a + b for a, b in zip(e0, tuple(Fraction(2) * v for v in e3)))
    abs_tie_late = tuple(
        a + b for a, b in zip(twice_e0, e3))
    small_wedge = tuple(a + b for a, b in zip(e1, e3))
    large_wedge = tuple(a + b for a, b in zip(e1, e2))

    unique_pool = (("b", twice_e0), ("a", minus_twice_e0))
    unique_r = _tie.decide_arm("R", e0, unique_pool)
    unique_k = _tie.decide_arm("K", e0, unique_pool)
    unique_readout = _ro.rank_by_readout(e0, unique_pool)[0][0]
    unique_same = (
        unique_r["winner"] == unique_readout == "b"
        and unique_k["winner"] == unique_readout)

    # Top tie at Q_R = 1 with different norms; the larger-norm label is later.
    norm_pool = (("a", e0), ("b", twice_e0))
    norm_r = _tie.decide_arm("R", e0, norm_pool)
    norm_k = _tie.decide_arm("K", e0, norm_pool)

    # Top tie at Q_R = 1 with equal norms and different |s|.
    abs_pool = (("a", abs_tie_early), ("b", abs_tie_late))
    abs_r = _tie.decide_arm("R", e0, abs_pool)
    abs_k = _tie.decide_arm("K", e0, abs_pool)

    # Top tie at Q_R = 0 with equal norms, equal |s| and different N_S.
    wedge_pool = (("a", small_wedge), ("b", large_wedge))
    wedge_r = _tie.decide_arm("R", e0, wedge_pool)
    wedge_k = _tie.decide_arm("K", e0, wedge_pool)

    # Full tie on all three keys.
    full_pool = (("b", e6), ("a", e10))
    full_r = _tie.decide_arm("R", e0, full_pool)
    full_k = _tie.decide_arm("K", e0, full_pool)

    # A lower-score tie leaves the unique top unchanged under both arms.
    lower_pool = (("top", twice_e0), ("b", e6), ("a", e10))
    lower_r = _tie.decide_arm("R", e0, lower_pool)
    lower_k = _tie.decide_arm("K", e0, lower_pool)
    lower_unchanged = (lower_r["winner"] == "top"
                       and lower_k["winner"] == "top"
                       and lower_r["tie_size"] == 1
                       and lower_k["tie_size"] == 1)

    # Top tie at score 0 with two zero-denominator candidates, a negative
    # candidate and a zero-projected candidate.
    zero_tie_pool = (
        ("z1", e6), ("z2", e10), ("neg", minus_twice_e0), ("zp", zero))
    zero_r = _tie.decide_arm("R", e0, zero_tie_pool)
    zero_k = _tie.decide_arm("K", e0, zero_tie_pool)

    zero_pool = (("z1", zero), ("z2", zero))
    empty_pool: Tuple[Tuple[str, Sequence], ...] = ()
    zero_pool_refused = all(
        "empty_filtered_pool" in str(
            _refusal_reason(selector, e1, zero_pool))
        for selector in ARM_SELECTORS)
    empty_pool_refused = all(
        "empty_filtered_pool" in str(
            _refusal_reason(selector, e1, empty_pool))
        for selector in ARM_SELECTORS)

    selections = (norm_r, norm_k, abs_r, abs_k, wedge_r, wedge_k,
                  full_r, full_k, zero_r, zero_k, unique_r, unique_k)
    zero_projected_not_selected = all(
        decision["winner"] != "zp" for decision in selections)
    no_zero_tied_selected = (
        zero_r["winner"] is None and zero_r["refusal"] == _tie.TIE_REASON
        and zero_k["winner"] is None
        and zero_k["refusal"] == _tie.UNRESOLVED_REASON
        and zero_r["refusal_count"] == 2
        and zero_k["refusal_count"] == 2
        and "neg" not in zero_r["top_tie_names"]
        and "zp" not in zero_r["top_tie_names"])
    all_outputs_exact = all(
        _is_exact(decision["top_score"])
        for decision in selections)

    keys_r = {
        "norm": (norm_r, norm_k, "b"),
        "abs": (abs_r, abs_k, "b"),
        "wedge": (wedge_r, wedge_k, "a"),
    }
    return {
        "unique_top_same_as_readout": unique_same,
        "unique_top_readout": unique_readout,
        "top_tie_norm_arm_r_refuses": (
            norm_r["winner"] is None
            and norm_r["refusal"] == _tie.TIE_REASON
            and norm_r["refusal_count"] == 2),
        "top_tie_norm_arm_k_larger_norm": (
            norm_k["winner"] == "b" and norm_k["tie_size"] == 2),
        "top_tie_abs_arm_r_refuses": (
            abs_r["winner"] is None and abs_r["refusal"] == _tie.TIE_REASON),
        "top_tie_abs_arm_k_larger_abs_scalar": (
            abs_k["winner"] == "b" and abs_k["tie_size"] == 2),
        "top_tie_wedge_arm_r_refuses": (
            wedge_r["winner"] is None
            and wedge_r["refusal"] == _tie.TIE_REASON),
        "top_tie_wedge_arm_k_smaller_wedge_norm": (
            wedge_k["winner"] == "a" and wedge_k["tie_size"] == 2),
        "full_tie_arm_r_refuses": (
            full_r["winner"] is None
            and full_r["refusal"] == _tie.TIE_REASON
            and full_r["refusal_count"] == 2),
        "full_tie_arm_k_refuses": (
            full_k["winner"] is None
            and full_k["refusal"] == _tie.UNRESOLVED_REASON
            and full_k["refusal_count"] == 2),
        "lower_tie_unchanged": lower_unchanged,
        "top_tie_at_zero_handled": no_zero_tied_selected,
        "zero_projected_not_selected": zero_projected_not_selected,
        "all_zero_projected_pool_refused": zero_pool_refused,
        "empty_pool_refused": empty_pool_refused,
        "all_outputs_exact": all_outputs_exact,
        "key_cases": {
            name: {
                "arm_r_refusal": data[0]["refusal"],
                "arm_k_winner": data[1]["winner"],
                "expected_winner": data[2],
                "top_score": data[0]["top_score"],
            }
            for name, data in keys_r.items()
        },
    }


def rule_controls_passed(rule: Dict[str, object]) -> bool:
    return all(bool(rule[key]) for key in (
        "unique_top_same_as_readout",
        "top_tie_norm_arm_r_refuses",
        "top_tie_norm_arm_k_larger_norm",
        "top_tie_abs_arm_r_refuses",
        "top_tie_abs_arm_k_larger_abs_scalar",
        "top_tie_wedge_arm_r_refuses",
        "top_tie_wedge_arm_k_smaller_wedge_norm",
        "full_tie_arm_r_refuses",
        "full_tie_arm_k_refuses",
        "lower_tie_unchanged",
        "top_tie_at_zero_handled",
        "zero_projected_not_selected",
        "all_zero_projected_pool_refused",
        "empty_pool_refused",
        "all_outputs_exact",
    ))


def exactness_report() -> Dict[str, object]:
    """Float-site scan for the wheel, skip, readout and tie modules."""
    paths = {
        "wheels/scalar_wedge.py": _sw.__file__,
        "wheels/scalar_wedge_skip.py": _skip.__file__,
        "wheels/scalar_wedge_readout.py": _ro.__file__,
        "wheels/scalar_wedge_tie.py": _tie.__file__,
        "runtime/scalar_wedge_report.py": _base.__file__,
        "runtime/scalar_wedge_skip_report.py": _skip_report.__file__,
        "runtime/scalar_wedge_readout_report.py": _ro_report.__file__,
        "runtime/scalar_wedge_tie_report.py": __file__,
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


def _verdict(correct: int, nearest: int, scalar: int) -> Tuple[bool, str]:
    gain = (correct >= _base.DECLARED_GAIN_BAR
            and correct > nearest
            and correct > scalar)
    if gain:
        return True, "gain"
    if correct == _base.DECLARED_TIE_BAR:
        return False, "tie"
    return False, "miss"


def comparison_report() -> Dict[str, object]:
    """The 35 items under arm R, arm K and six unchanged selectors."""
    items = _base._suite_items()
    per_domain: Dict[str, Dict[str, Dict[str, int]]] = {
        domain: {selector: {"correct": 0, "refused": 0, "wrong": 0,
                            "total": 0}
                 for selector in SELECTORS}
        for domain, _, _ in _base.DOMAINS
    }
    records: List[Dict[str, object]] = []
    for item_index, item in enumerate(items):
        query = item["query"]
        candidates = item["candidates"]
        try:
            _, top, tied = _tie.filtered_scores(query, candidates)
            top_score: Optional[Fraction] = top
            top_names = sorted(name for name, _, _ in tied)
        except ValueError:
            top_score = None
            top_names = []
        decisions = {
            selector: _decide_selector(selector, query, candidates)
            for selector in ARM_SELECTORS
        } if top_score is not None else {}
        item_rec: Dict[str, object] = {
            "domain": item["domain"],
            "task": item["task"],
            "expected": item["expected"],
            "scoring": item["scoring"],
            "top_score": top_score,
            "tie_size": len(top_names),
            "top_tie_names": top_names,
            "selectors": {},
        }
        for selector in SELECTORS:
            counts = per_domain[item["domain"]][selector]
            counts["total"] += 1
            try:
                observed = _observe_selector(
                    selector, query, candidates, item_index)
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
        item_rec["arms"] = {
            selector: {
                "winner": decisions[selector]["winner"],
                "refusal": decisions[selector]["refusal"],
                "refusal_count": decisions[selector]["refusal_count"],
                "top_score": decisions[selector]["top_score"],
                "tie_size": decisions[selector]["tie_size"],
            }
            for selector in ARM_SELECTORS
        } if decisions else {}
        records.append(item_rec)

    totals: Dict[str, Dict[str, int]] = {
        selector: {"correct": 0, "refused": 0, "wrong": 0, "total": 0}
        for selector in SELECTORS
    }
    for domain, _, _ in _base.DOMAINS:
        for selector in SELECTORS:
            for key in ("correct", "refused", "wrong", "total"):
                totals[selector][key] += per_domain[domain][selector][key]

    nearest_correct = totals["nearest"]["correct"]
    scalar_correct = totals["scalar_only"]["correct"]
    arm_verdicts: Dict[str, str] = {}
    arm_gain: Dict[str, bool] = {}
    for selector in ARM_SELECTORS:
        gain, verdict = _verdict(totals[selector]["correct"],
                                 nearest_correct, scalar_correct)
        arm_gain[selector] = gain
        arm_verdicts[selector] = verdict
    any_gain = any(arm_gain.values())

    top_tie_rows: List[Dict[str, object]] = []
    recorded_top_tie_rows = 0
    recorded_top_tie_all_reported = True
    for item, record in zip(items, records):
        if record["tie_size"] >= 2:
            top_tie_rows.append({
                "domain": record["domain"],
                "task": record["task"],
                "expected": record["expected"],
                "top_score": record["top_score"],
                "tie_size": record["tie_size"],
                "top_tie_names": record["top_tie_names"],
                "arms": record["arms"],
            })
        readout = record["selectors"]["readout"]
        if readout.get("observed") is None or readout["passed"]:
            continue
        expected_vec = item["expected_vector"]
        if _skip.is_zero_projected(expected_vec):
            continue
        try:
            expected_score = _ro.readout_qr(item["query"], expected_vec)
        except (ValueError, TypeError):
            continue
        if expected_score == record["top_score"]:
            recorded_top_tie_rows += 1
            if record["tie_size"] < 2:
                recorded_top_tie_all_reported = False

    return {
        "items_total": len(items),
        "per_domain": per_domain,
        "totals": totals,
        "chance_expected": Fraction(1, len(items)),
        "declared_gain_bar": _base.DECLARED_GAIN_BAR,
        "declared_tie_bar": _base.DECLARED_TIE_BAR,
        "arm_verdicts": arm_verdicts,
        "arm_gain_condition_met": arm_gain,
        "gain_condition_met": any_gain,
        "verdict": "gain" if any_gain else (
            "tie" if any(v == "tie" for v in arm_verdicts.values())
            else "miss"),
        "top_tie_rows": top_tie_rows,
        "top_tie_row_count": len(top_tie_rows),
        "recorded_top_tie_wrong_rows": recorded_top_tie_rows,
        "recorded_top_tie_rows_reported": recorded_top_tie_all_reported,
        "items": records,
    }


def _winner_or_refusal_arm(selector: str, query: Sequence[Fraction],
                           candidates: Sequence[Tuple[str, Sequence[Fraction]]]
                           ) -> Optional[Tuple[object, object]]:
    try:
        decision = _decide_selector(selector, query, candidates)
    except (ValueError, TypeError):
        return None
    return (decision["winner"], decision["refusal"])


def controls_report(comparison: Dict[str, object],
                    checks: Dict[str, object],
                    rule: Dict[str, object],
                    parent_comparison: Dict[str, object]) -> Dict[str, object]:
    """Declared preservation, giant-decoy, order and baseline controls."""
    items = _base._suite_items()
    totals = comparison["totals"]
    per_domain = comparison["per_domain"]

    parent_wheel = parent_comparison["totals"]["wheel"]
    parent_preserved = (
        parent_wheel == {"correct": 9, "refused": 13, "wrong": 13,
                         "total": 35}
        and parent_comparison["verdict"] == "miss"
        and not parent_comparison["gain_condition_met"])
    skip_totals = totals["skip_wheel"]
    skip_preserved = (
        skip_totals == {"correct": 17, "refused": 5, "wrong": 13,
                        "total": 35}
        and per_domain["chemistry"]["skip_wheel"]["correct"] == 4
        and per_domain["lexicon"]["skip_wheel"]["correct"] == 5
        and per_domain["physics"]["skip_wheel"] == {
            "correct": 8, "refused": 5, "wrong": 0, "total": 13})
    readout_totals = totals["readout"]
    readout_preserved = (
        readout_totals == {"correct": 18, "refused": 0, "wrong": 17,
                           "total": 35}
        and per_domain["chemistry"]["readout"] == {
            "correct": 4, "refused": 0, "wrong": 8, "total": 12}
        and per_domain["lexicon"]["readout"] == {
            "correct": 5, "refused": 0, "wrong": 5, "total": 10}
        and per_domain["physics"]["readout"] == {
            "correct": 9, "refused": 0, "wrong": 4, "total": 13})
    studies_unchanged = parent_preserved and skip_preserved \
        and readout_preserved

    unique_items = [record for record in comparison["items"]
                    if record["tie_size"] == 1]
    unique_mismatches = 0
    for record in unique_items:
        readout_observed = record["selectors"]["readout"]["observed"]
        for selector in ARM_SELECTORS:
            if record["selectors"][selector]["observed"] != readout_observed:
                unique_mismatches += 1
    unique_preserved = (len(unique_items) > 0 and unique_mismatches == 0)

    baselines = {
        "wheel": totals["wheel"],
        "skip_wheel": totals["skip_wheel"],
        "readout": totals["readout"],
        "nearest": totals["nearest"],
        "scalar_only": totals["scalar_only"],
        "chance": totals["chance"],
    }
    baselines_match = (
        totals["wheel"] == {"correct": 9, "refused": 13, "wrong": 13,
                            "total": 35}
        and totals["skip_wheel"] == {"correct": 17, "refused": 5, "wrong": 13,
                                     "total": 35}
        and totals["readout"] == {"correct": 18, "refused": 0, "wrong": 17,
                                  "total": 35}
        and totals["nearest"] == {"correct": 26, "refused": 0, "wrong": 9,
                                  "total": 35}
        and totals["scalar_only"] == {"correct": 0, "refused": 0, "wrong": 35,
                                      "total": 35}
        and totals["chance"] == {"correct": 0, "refused": 0, "wrong": 35,
                                 "total": 35})

    rows, _, giant_names = _bench._planted_register()
    giants = set(giant_names)
    queries = tuple(_bench._planted_query(d) for d in range(8))
    probe_zero_projected = sum(
        1 for _, vector in rows if _skip.is_zero_projected(vector))
    probe_zero_denominator = sum(
        1 for _, vector in rows
        if not _skip.is_zero_projected(vector)
        and any(_is_zero_denominator(query, vector) for query in queries))
    probe_top_ties = sum(
        1 for query in queries
        if len(_tie.filtered_scores(query, rows)[2]) >= 2)
    giant_by_arm: Dict[str, Dict[str, object]] = {}
    for selector in ARM_SELECTORS:
        top1_semantic = 0
        top1_giant = 0
        giant_refusals = 0
        details: List[Dict[str, object]] = []
        for d, query in enumerate(queries):
            truth = {f"sem{d}_r{r}" for r in _bench._PLANTED_RADII}
            decision = _decide_selector(selector, query, rows)
            if decision["winner"] is None:
                giant_refusals += 1
                details.append({"direction": d,
                                "refusal": decision["refusal"]})
                continue
            top1 = str(decision["winner"])
            semantic_hit = top1 in truth
            giant_hit = top1 in giants
            top1_semantic += int(semantic_hit)
            top1_giant += int(giant_hit)
            details.append({
                "direction": d, "top1": top1,
                "semantic": semantic_hit, "giant": giant_hit,
                "tie_size": decision["tie_size"]})
        giant_by_arm[selector] = {
            "queries": 8,
            "top1_semantic": top1_semantic,
            "top1_giant_capture": top1_giant,
            "refusals": giant_refusals,
            "details": details,
            "passed": (top1_semantic >= 7 and top1_giant <= 1
                       and giant_refusals == 0),
        }

    order_by_arm: Dict[str, Dict[str, object]] = {}
    for selector in ARM_SELECTORS:
        changed = 0
        checked = 0
        for item in items:
            base = _winner_or_refusal_arm(
                selector, item["query"], item["candidates"])
            shuffled = _winner_or_refusal_arm(
                selector, item["query"],
                _base._permuted_odd_even(item["candidates"]))
            checked += 1
            if base != shuffled:
                changed += 1
        order_by_arm[selector] = {
            "checked": checked,
            "changed": changed,
            "passed": changed == 0,
        }

    return {
        "parent_miss_unchanged": parent_preserved,
        "parent_wheel_totals": parent_wheel,
        "skip_miss_unchanged": skip_preserved,
        "skip_wheel_totals": skip_totals,
        "readout_miss_unchanged": readout_preserved,
        "readout_totals": readout_totals,
        "recorded_studies_unchanged": studies_unchanged,
        "unique_top": {
            "rows": len(unique_items),
            "mismatches": unique_mismatches,
            "preserved": unique_preserved,
        },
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
            "top_tie_queries": probe_top_ties,
            "by_arm": giant_by_arm,
            "passed": all(bool(data["passed"])
                          for data in giant_by_arm.values()),
        },
        "candidate_order": {
            "by_arm": order_by_arm,
            "passed": all(bool(data["passed"])
                          for data in order_by_arm.values()),
            "changed": sum(int(data["changed"])
                           for data in order_by_arm.values()),
        },
        "rule_controls_passed": rule_controls_passed(rule),
    }


def marks(report: Dict[str, object]) -> Dict[str, bool]:
    """Compute marks T1-T8 from the measured report."""
    rule = report["rule_controls"]
    exactness = report["exactness"]
    comparison = report["comparison"]
    controls = report["controls"]
    scope = report["scope"]

    t1 = (
        bool(report["preregistration"]["declared_before_code"])
        and bool(controls["recorded_studies_unchanged"])
    )
    t2 = (
        bool(rule["unique_top_same_as_readout"])
        and bool(rule["top_tie_norm_arm_r_refuses"])
        and bool(rule["top_tie_norm_arm_k_larger_norm"])
        and bool(rule["top_tie_abs_arm_k_larger_abs_scalar"])
        and bool(rule["top_tie_wedge_arm_k_smaller_wedge_norm"])
        and bool(rule["full_tie_arm_k_refuses"])
        and bool(rule["lower_tie_unchanged"])
        and bool(rule["zero_projected_not_selected"])
        and bool(rule["all_outputs_exact"])
        and bool(exactness["passed"])
    )
    t3 = bool(controls["rule_controls_passed"])
    t4 = (
        bool(controls["recorded_studies_unchanged"])
        and bool(controls["unique_top"]["preserved"])
        and int(controls["unique_top"]["mismatches"]) == 0
        and bool(controls["checks_a1_a7"]["all_passed"])
        and bool(controls["baselines"]["match_recorded"])
        and bool(controls["giant_decoy"]["passed"])
        and bool(controls["candidate_order"]["passed"])
        and int(controls["candidate_order"]["changed"]) == 0
    )
    census_ok = (
        comparison["items_total"] == 35
        and all(
            isinstance(record["top_score"], Fraction)
            and isinstance(record["tie_size"], int)
            and record["tie_size"] >= 1
            and all(selector in record["selectors"]
                    for selector in SELECTORS)
            and all(
                (record["arms"][selector]["winner"] is not None)
                or (record["arms"][selector]["refusal"] in (
                    _tie.TIE_REASON, _tie.UNRESOLVED_REASON))
                for selector in ARM_SELECTORS)
            for record in comparison["items"])
    )
    t5 = (
        census_ok
        and comparison["top_tie_row_count"] == len(
            comparison["top_tie_rows"])
        and comparison["recorded_top_tie_wrong_rows"] == 8
        and bool(comparison["recorded_top_tie_rows_reported"])
    )
    all_counts = all(
        comparison["totals"][selector]["total"] == 35
        and comparison["totals"][selector]["correct"]
        + comparison["totals"][selector]["refused"]
        + comparison["totals"][selector]["wrong"]
        == comparison["totals"][selector]["total"]
        for selector in SELECTORS)
    t6 = (
        all_counts
        and all(comparison["arm_verdicts"][selector] in ("gain", "tie", "miss")
                for selector in ARM_SELECTORS)
    )
    t7 = bool(comparison["gain_condition_met"])
    readout_wrong = comparison["totals"]["readout"]["wrong"]
    t8 = (
        any(comparison["totals"][selector]["wrong"] < readout_wrong
            for selector in ARM_SELECTORS)
        and bool(controls["recorded_studies_unchanged"])
        and bool(scope["cold_wheel"])
        and not any(bool(scope[key]) for key in (
            "answer_path_changed", "reach_or_derive_claim",
            "held_check_run", "stored_retake_run",
            "lean_verification_claim"))
        and bool(exactness["passed"])
    )
    return {
        "T1": t1, "T2": t2, "T3": t3, "T4": t4,
        "T5": t5, "T6": t6, "T7": t7, "T8": t8,
    }


def scalar_wedge_tie_report() -> Dict[str, object]:
    """Full report: tie rules, exactness, controls, comparison, T1-T8."""
    rule = rule_controls_report()
    exactness = exactness_report()
    parent_checks = _base.checks_report()
    parent_comparison = _base.comparison_report()
    comparison = comparison_report()
    controls = controls_report(
        comparison, parent_checks, rule, parent_comparison)
    report: Dict[str, object] = {
        "study": "SCALAR_WEDGE_TIE_STUDY",
        "preregistration": {
            "declared_before_code": True,
            "preregistration_commit": "943a351f",
            "note": "study manifest committed before the tie module existed",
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
        },
        "readout_study": {
            "study": "SCALAR_WEDGE_READOUT_STUDY",
            "miss_unchanged": bool(controls["readout_miss_unchanged"]),
            "readout_totals": controls["readout_totals"],
        },
        "rule_controls": rule,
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
