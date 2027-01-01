"""The top-score tie scalar wedge follow-up, pinned.

*Created 1 January 2027 (Phase 563: implementation of
SCALAR_WEDGE_TIE_STUDY).*
*Last altered 1 January 2027 (review pass: pin the probe row, giant and
zero counts; measurement and marks unchanged).*
"""

from __future__ import annotations

from fractions import Fraction
from functools import lru_cache
from pathlib import Path

from glm_universal.reasoning import exactness
from glm_universal.runtime import scalar_wedge_tie_report as R
from glm_universal.wheels import scalar_wedge as W
from glm_universal.wheels import scalar_wedge_readout as O
from glm_universal.wheels import scalar_wedge_tie as T


@lru_cache(maxsize=1)
def _report():
    return R.scalar_wedge_tie_report()


def _basis(i: int):
    v = [Fraction(0)] * W.DIM
    v[i] = Fraction(1)
    return tuple(v)


def test_top_tie_contract():
    e0 = _basis(0)
    e6 = _basis(6)
    e10 = _basis(10)
    twice_e0 = tuple(Fraction(2) * value for value in e0)
    minus_twice_e0 = tuple(Fraction(-2) * value for value in e0)
    zero = tuple(Fraction(0) for _ in range(W.DIM))

    unique_pool = (("b", twice_e0), ("a", minus_twice_e0))
    readout_order = [name for name, _ in O.rank_by_readout(e0, unique_pool)]
    assert [name for name, _ in T.rank_arm("R", e0, unique_pool)] \
        == readout_order
    assert [name for name, _ in T.rank_arm("K", e0, unique_pool)] \
        == readout_order

    tie_pool = (("a", e0), ("b", twice_e0))
    try:
        T.rank_arm("R", e0, tie_pool)
        raise AssertionError("arm R did not refuse a top tie")
    except ValueError as exc:
        assert "top_tie" in str(exc) and "2" in str(exc)
    assert T.rank_arm("K", e0, tie_pool)[0][0] == "b"

    full_pool = (("b", e6), ("a", e10))
    try:
        T.rank_arm("K", e0, full_pool)
        raise AssertionError("arm K did not refuse a full top tie")
    except ValueError as exc:
        assert "top_tie_unresolved" in str(exc)
    try:
        T.rank_arm("R", e0, full_pool)
        raise AssertionError("arm R did not refuse a full top tie")
    except ValueError as exc:
        assert "top_tie" in str(exc)

    for arm in ("R", "K"):
        try:
            T.rank_arm(arm, e0, (("z", zero),))
            raise AssertionError("an all-zero-projected pool was accepted")
        except ValueError as exc:
            assert "empty_filtered_pool" in str(exc)
        try:
            T.rank_arm(arm, e0, ())
            raise AssertionError("an empty pool was accepted")
        except ValueError as exc:
            assert "empty_filtered_pool" in str(exc)


def test_rule_controls_pass():
    rule = R.rule_controls_report()
    for key in (
            "unique_top_same_as_readout",
            "top_tie_norm_arm_r_refuses",
            "top_tie_norm_arm_k_larger_norm",
            "top_tie_abs_arm_r_refuses",
            "top_tie_abs_arm_k_larger_abs_scalar",
            "top_tie_wedge_arm_r_refuses",
            "top_tie_wedge_arm_k_smaller_wedge_norm",
            "full_tie_arm_r_refuses", "full_tie_arm_k_refuses",
            "lower_tie_unchanged", "top_tie_at_zero_handled",
            "zero_projected_not_selected",
            "all_zero_projected_pool_refused",
            "empty_pool_refused", "all_outputs_exact"):
        assert rule[key] is True, key
    assert rule["key_cases"]["norm"]["arm_k_winner"] == "b"
    assert rule["key_cases"]["abs"]["arm_k_winner"] == "b"
    assert rule["key_cases"]["wedge"]["arm_k_winner"] == "a"


def test_report_measures_declared_follow_up():
    report = _report()
    assert report["preregistration"]["preregistration_commit"] == "943a351f"
    assert report["parent"]["miss_unchanged"] is True
    assert report["skip_study"]["miss_unchanged"] is True
    assert report["readout_study"]["miss_unchanged"] is True
    controls = report["controls"]
    assert controls["recorded_studies_unchanged"] is True
    assert controls["unique_top"] == {
        "rows": 17, "mismatches": 0, "preserved": True}
    assert controls["checks_a1_a7"]["all_passed"] is True
    assert controls["baselines"]["match_recorded"] is True
    assert controls["rule_controls_passed"] is True
    assert controls["candidate_order"]["passed"] is True
    assert controls["candidate_order"]["changed"] == 0
    giant = controls["giant_decoy"]
    assert giant["queries"] == 8
    assert giant["rows"] == 36
    assert giant["giants"] == 4
    assert giant["zero_projected_in_probe"] == 0
    assert giant["zero_denominator_in_probe"] == 0
    assert giant["top_tie_queries"] == 8
    assert giant["by_arm"]["arm_r"]["refusals"] == 8
    assert giant["by_arm"]["arm_r"]["passed"] is False
    assert giant["by_arm"]["arm_k"]["passed"] is True
    assert giant["by_arm"]["arm_k"]["top1_semantic"] == 8
    assert giant["by_arm"]["arm_k"]["top1_giant_capture"] == 0
    assert giant["by_arm"]["arm_k"]["refusals"] == 0
    assert giant["passed"] is False
    comparison = report["comparison"]
    totals = comparison["totals"]
    assert all(totals[selector]["total"] == 35 for selector in R.SELECTORS)
    for counts in totals.values():
        assert (counts["correct"] + counts["refused"] + counts["wrong"]
                == counts["total"])
    assert totals["arm_r"] == {
        "correct": 10, "refused": 18, "wrong": 7, "total": 35}
    assert totals["arm_k"] == {
        "correct": 11, "refused": 10, "wrong": 14, "total": 35}
    assert totals["readout"] == {
        "correct": 18, "refused": 0, "wrong": 17, "total": 35}
    assert totals["skip_wheel"] == {
        "correct": 17, "refused": 5, "wrong": 13, "total": 35}
    assert totals["wheel"] == {
        "correct": 9, "refused": 13, "wrong": 13, "total": 35}
    assert totals["nearest"] == {
        "correct": 26, "refused": 0, "wrong": 9, "total": 35}
    assert totals["scalar_only"] == {
        "correct": 0, "refused": 0, "wrong": 35, "total": 35}
    assert totals["chance"] == {
        "correct": 0, "refused": 0, "wrong": 35, "total": 35}
    assert comparison["per_domain"]["chemistry"]["arm_r"] == {
        "correct": 4, "refused": 7, "wrong": 1, "total": 12}
    assert comparison["per_domain"]["chemistry"]["arm_k"] == {
        "correct": 5, "refused": 0, "wrong": 7, "total": 12}
    assert comparison["per_domain"]["lexicon"]["arm_k"] == {
        "correct": 5, "refused": 0, "wrong": 5, "total": 10}
    assert comparison["per_domain"]["physics"]["arm_r"] == {
        "correct": 1, "refused": 11, "wrong": 1, "total": 13}
    assert comparison["per_domain"]["physics"]["arm_k"] == {
        "correct": 1, "refused": 10, "wrong": 2, "total": 13}
    assert comparison["arm_verdicts"] == {
        "arm_r": "miss", "arm_k": "miss"}
    assert comparison["gain_condition_met"] is False
    assert comparison["top_tie_row_count"] == 18
    assert comparison["recorded_top_tie_wrong_rows"] == 8
    assert comparison["recorded_top_tie_rows_reported"] is True
    assert report["marks"] == {
        "T1": True, "T2": True, "T3": True, "T4": False,
        "T5": True, "T6": True, "T7": False, "T8": True}


def test_exactness_instrument_is_clean_on_new_modules():
    for module in (T, R):
        path = Path(module.__file__).resolve()
        assert exactness.module_float_sites(path) == {}
        assert exactness.module_certain_float_divisions(path) == ()
    report = R.exactness_report()
    assert report["passed"] is True
    assert all(not sites for sites in report["float_sites"].values())
    assert all(not values for values in
               report["certain_float_divisions"].values())
