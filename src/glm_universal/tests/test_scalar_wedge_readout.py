"""The zero-score readout scalar wedge follow-up, pinned.

*Created 31 December 2026 (Phase 560: implementation of
SCALAR_WEDGE_READOUT_STUDY).*
*Last altered 1 January 2027 (review pass: pin the post-hoc wrong-answer
diagnostic; measurement and marks unchanged).*
"""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path

from glm_universal.reasoning import exactness
from glm_universal.runtime import scalar_wedge_readout_report as R
from glm_universal.wheels import scalar_wedge as W
from glm_universal.wheels import scalar_wedge_readout as O


def _basis(i: int):
    v = [Fraction(0)] * W.DIM
    v[i] = Fraction(1)
    return tuple(v)


def test_zero_score_rule_contract():
    e0 = _basis(0)
    e1 = _basis(1)
    e6 = _basis(6)
    zero = tuple(Fraction(0) for _ in range(W.DIM))
    assert O.readout_qr(e0, e1) == W.wheel_readout(e0, e1)
    assert O.readout_qr(e0, e6) == 0
    assert isinstance(O.readout_qr(e0, e6), Fraction)
    try:
        W.wheel_readout(e0, e6)
        raise AssertionError("Q_S scored a zero denominator")
    except ValueError as exc:
        assert "zero denominator" in str(exc)
    try:
        O.rank_by_readout(e1, (("z1", zero), ("z2", zero)))
        raise AssertionError("an all-zero-projected pool was accepted")
    except ValueError as exc:
        assert "empty pool" in str(exc)
    try:
        O.rank_by_readout(e1, ())
        raise AssertionError("an empty pool was accepted")
    except ValueError as exc:
        assert "empty pool" in str(exc)


def test_readout_rule_and_controls_pass():
    rule = R.readout_rule_report()
    for key in (
            "qr_equals_qs_on_nonzero_denominator",
            "e0_e6_scalar_zero", "e0_e6_wedge_norm_zero",
            "e0_e6_qs_refused", "e0_e6_qr_zero",
            "positive_zero_negative_order",
            "all_zero_denominator_ties_by_label",
            "all_zero_projected_pool_refused",
            "empty_pool_refused", "zero_not_selected",
            "all_outputs_exact"):
        assert rule[key] is True, key
    assert rule["mixed_pool_order"] == ["pos", "zero", "neg"]


def test_report_measures_declared_follow_up():
    report = R.scalar_wedge_readout_report()
    assert report["preregistration"]["preregistration_commit"] == "3e8cdbc1"
    assert report["parent"]["miss_unchanged"] is True
    assert report["skip_study"]["miss_unchanged"] is True
    controls = report["controls"]
    assert controls["non_physics"]["preserved"] is True
    assert controls["non_physics"]["rows"] == 22
    assert controls["answered_physics"]["preserved"] is True
    assert controls["answered_physics"]["rows"] == 8
    assert controls["preserved_outcome_mismatches"] == 0
    assert controls["checks_a1_a7"]["all_passed"] is True
    assert controls["baselines"]["match_recorded"] is True
    assert controls["giant_decoy"]["passed"] is True
    assert controls["giant_decoy"]["refusals"] == 0
    assert controls["candidate_order"]["passed"] is True
    assert controls["candidate_order"]["changed"] == 0
    assert controls["readout_rule_controls_passed"] is True
    physics = controls["physics"]
    assert physics["rows"] == 13
    assert physics["all_reported"] is True
    assert physics["previously_refused"] == 5
    assert physics["resolved"] == 5
    assert physics["readout_refusals"] == 0
    assert physics["refusal_check_passed"] is True
    assert physics["skipped_zero_total"] == 1937
    assert physics["zero_denominator_total"] == 71
    assert all(row["zero_skipped"] == 149
               for row in physics["details"])
    assert all(row["readout"]["observed"] is not None
               for row in physics["details"])
    totals = report["comparison"]["totals"]
    assert all(totals[selector]["total"] == 35 for selector in R.SELECTORS)
    for counts in totals.values():
        assert (counts["correct"] + counts["refused"] + counts["wrong"]
                == counts["total"])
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
    assert report["comparison"]["per_domain"]["physics"]["readout"] == {
        "correct": 9, "refused": 0, "wrong": 4, "total": 13}
    assert report["comparison"]["verdict"] == "miss"
    assert report["comparison"]["gain_condition_met"] is False
    assert report["marks"] == {
        "R1": True, "R2": True, "R3": True, "R4": True,
        "R5": True, "R6": True, "R7": False, "R8": True}
    error = report["error_analysis"]
    assert error["post_hoc"] is True
    assert error["wrong_total"] == 17
    assert error["by_domain"] == {
        "chemistry": 8, "lexicon": 5, "physics": 4}
    assert error["expected_tied_at_top"] == 8
    assert error["expected_tied_at_top_lost_by_label"] == 8
    assert error["expected_outranked"] == 9
    assert error["expected_excluded_from_pool"] == 2
    assert error["expected_score_negative"] == 1


def test_exactness_instrument_is_clean_on_new_modules():
    for module in (O, R):
        path = Path(module.__file__).resolve()
        assert exactness.module_float_sites(path) == {}
        assert exactness.module_certain_float_divisions(path) == ()
    report = R.exactness_report()
    assert report["passed"] is True
    assert all(not sites for sites in report["float_sites"].values())
    assert all(not values for values in
               report["certain_float_divisions"].values())
