"""The skip-zero scalar wedge follow-up, pinned.

*Created 31 December 2026 (Phase 557: implementation of SCALAR_WEDGE_SKIP_STUDY).*
*Last altered 31 December 2026 (review pass: key list follows the simplified
filter rule report).*
"""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path

from glm_universal.reasoning import exactness
from glm_universal.runtime import scalar_wedge_skip_report as R
from glm_universal.wheels import scalar_wedge as W
from glm_universal.wheels import scalar_wedge_skip as S


def _basis(i: int):
    v = [0] * W.DIM
    v[i] = 1
    return tuple(v)


def test_skip_filter_contract():
    zero = tuple(Fraction(0) for _ in range(W.DIM))
    assert S.is_zero_projected(zero) is True
    assert S.is_zero_projected(_basis(1)) is False
    assert S.filter_zero_projected(
        (("z", zero), ("a", _basis(1)))) == (("a", _basis(1)),)
    try:
        S.rank_by_wheel_skip_zero(_basis(1), (("z1", zero), ("z2", zero)))
        raise AssertionError("an all-zero pool was accepted")
    except ValueError as exc:
        assert "empty pool" in str(exc)
    try:
        S.rank_by_wheel_skip_zero(
            _basis(0), (("e6", _basis(6)), ("e1", _basis(1))))
        raise AssertionError("a nonzero zero-denominator candidate was skipped")
    except ValueError as exc:
        assert "zero denominator" in str(exc)


def test_filter_rule_and_controls_pass():
    rule = R.filter_rule_report()
    for key in (
            "zero_detected", "nonzero_not_zero",
            "filter_keeps_nonzero_only",
            "mixed_ranking_matches_nonzero_only",
            "zero_not_selected", "all_zero_pool_refused",
            "empty_pool_refused", "ties_by_label",
            "e0_e6_scalar_zero", "e0_e6_wedge_norm_zero",
            "nonzero_zero_denominator_refused", "all_outputs_exact"):
        assert rule[key] is True, key


def test_report_measures_declared_follow_up():
    report = R.scalar_wedge_skip_report()
    assert report["preregistration"]["preregistration_commit"] == "bd421098"
    assert report["parent"]["miss_unchanged"] is True
    assert report["controls"]["non_physics"]["preserved"] is True
    assert report["controls"]["checks_a1_a7"]["all_passed"] is True
    assert report["controls"]["giant_decoy"]["passed"] is True
    assert report["controls"]["candidate_order"]["passed"] is True
    assert report["controls"]["filter_controls_passed"] is True
    physics = report["controls"]["physics"]
    assert physics["rows"] == 13
    assert physics["all_reported"] is True
    assert physics["zero_caused_refusals"] == 0
    assert physics["refusal_check_passed"] is True
    assert physics["skipped_zero_total"] == 1937
    assert all(row["zero_skipped"] == 149
               for row in physics["details"])
    assert all(row["filtered_pool_size"] > 0
               for row in physics["details"])
    totals = report["comparison"]["totals"]
    assert all(totals[selector]["total"] == 35 for selector in R.SELECTORS)
    for counts in totals.values():
        assert (counts["correct"] + counts["refused"] + counts["wrong"]
                == counts["total"])
    assert totals["skip_wheel"] == {
        "correct": 17, "refused": 5, "wrong": 13, "total": 35}
    assert totals["wheel"] == {
        "correct": 9, "refused": 13, "wrong": 13, "total": 35}
    assert totals["nearest"] == {
        "correct": 26, "refused": 0, "wrong": 9, "total": 35}
    assert report["comparison"]["verdict"] == "miss"
    assert report["comparison"]["gain_condition_met"] is False
    assert report["marks"]["F1"] is True
    assert report["marks"]["F2"] is True
    assert report["marks"]["F3"] is True
    assert report["marks"]["F4"] is True
    assert report["marks"]["F5"] is True
    assert report["marks"]["F6"] is True
    assert report["marks"]["F7"] is False
    assert report["marks"]["F8"] is True


def test_exactness_instrument_is_clean_on_new_modules():
    for module in (S, R):
        path = Path(module.__file__).resolve()
        assert exactness.module_float_sites(path) == {}
        assert exactness.module_certain_float_divisions(path) == ()
    report = R.exactness_report()
    assert report["passed"] is True
    assert all(not sites for sites in report["float_sites"].values())
    assert all(not values for values in
               report["certain_float_divisions"].values())
