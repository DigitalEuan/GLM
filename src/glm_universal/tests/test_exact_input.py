"""The LLL decimal recognizer and the approximate-input measurement floor.

Created 16 December 2026 (Phase 311).  The marks are those of
``studies/EXACT_COMPARE_STUDY.md`` §9, declared before the module was written.
Last altered 16 December 2026 (Phase 311 review: cover the exhausted-budget
floor branch).
"""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path

import pytest

from glm_universal.reasoning import exact_compare as ec
from glm_universal.reasoning import exact_input as xi
from glm_universal.reasoning import exactness
from glm_universal.runtime.toolbox import phrase_tool, run_tool


class TestTheRecognizer:
    def test_positive_controls_are_recognized(self):
        for decimal_text, eps_text, expected in xi.POSITIVE_CONTROLS:
            answer = xi.recognize_quad_surd(decimal_text, eps_text)
            assert answer["verdict"] == "recognized"
            assert answer["candidate"] == expected
            assert answer["b"] not in (None, 0)
            assert answer["radicand"] in xi.CANDIDATE_RADICANDS
            assert answer["reason"] == f"unique_LLL_match_within_{eps_text}"

    def test_candidate_lies_in_exact_tolerance_interval(self):
        for decimal_text, eps_text, expected in xi.POSITIVE_CONTROLS:
            answer = xi.recognize_quad_surd(decimal_text, eps_text)
            q = Fraction(decimal_text)
            eps = Fraction(eps_text)
            low = ec.compare_notation(expected, str(q - eps))
            high = ec.compare_notation(expected, str(q + eps))
            assert low["order"] in ("above", "equal")
            assert high["order"] in ("below", "equal")

    def test_undetermined_controls_stay_undetermined(self):
        for decimal_text, eps_text in xi.UNDETERMINED_CONTROLS:
            answer = xi.recognize_quad_surd(decimal_text, eps_text)
            assert answer["verdict"] == "undetermined"
            assert answer["candidate"] is None
            assert answer["reason"].startswith("no_small_surd_within_")

    def test_tolerance_must_be_positive(self):
        for eps_text in ("0", "-1/1000"):
            with pytest.raises(xi.ExactInputError) as error:
                xi.recognize_quad_surd("1.5", eps_text)
            assert "eps must be positive" in str(error.value)

    def test_tolerance_below_lattice_floor_is_refused(self):
        with pytest.raises(xi.ExactInputError) as error:
            xi.recognize_quad_surd(
                "2.414213562373095", "1/1000000000000000000000")
        assert "lattice floor" in str(error.value)

    def test_non_rational_inputs_are_refused_by_name(self):
        with pytest.raises(xi.ExactInputError) as error:
            xi.recognize_quad_surd("sqrt(2)", "1/10")
        assert "must be a rational" in str(error.value)
        with pytest.raises(xi.ExactInputError) as error:
            xi.recognize_quad_surd("2.41", "sqrt(2)")
        assert "must be a rational" in str(error.value)


class TestTheMeasurementFloor:
    def test_overlap_is_undecided_and_non_refinable(self):
        for budget in (16, 96):
            answer = xi.compare_measurement(
                "1.41", "1.42", "sqrt(2)", "canvas_drag_1px", budget=budget)
            assert answer["relation"] == "undecided"
            assert answer["reason"] == "approximate_floor_overlaps_target"
            assert answer["width"] == Fraction(1, 100)
            assert answer["provenance"] == "canvas_drag_1px"
            assert answer["witnesses"] == {
                "target_vs_lo": "above", "target_vs_hi": "below"}
        exhausted = xi.compare_measurement("3", "4", "pi", budget=2)
        assert exhausted["relation"] == "undecided"
        assert exhausted["reason"] == "budget_not_separated_within_floor"
        assert exhausted["witnesses"] == {
            "target_vs_lo": "undecided", "target_vs_hi": "below"}

    def test_below_and_above_have_exact_certificates(self):
        below = xi.compare_measurement("1.40", "1.41", "sqrt(2)")
        assert below["relation"] == "below"
        assert below["reason"] == "approximate_floor_separated"
        assert below["width"] == Fraction(1, 100)
        certificate = below["certificate"]
        assert abs(certificate["left_at"] - certificate["right_at"]) > certificate["slack"]
        above = xi.compare_measurement("1.42", "1.43", "sqrt(2)")
        assert above["relation"] == "above"
        assert above["reason"] == "approximate_floor_separated"
        certificate = above["certificate"]
        assert abs(certificate["left_at"] - certificate["right_at"]) > certificate["slack"]

    def test_point_floor_equals_exact_rational(self):
        answer = xi.compare_measurement("3/2", "3/2", "3/2")
        assert answer["relation"] == "equal"
        assert answer["reason"] == "approximate_floor_equals_target"
        assert answer["width"] == 0
        assert answer["decided_at"] == 0

    def test_endpoint_target_overlaps(self):
        answer = xi.compare_measurement("1", "3/2", "3/2")
        assert answer["relation"] == "undecided"
        assert answer["reason"] == "approximate_floor_overlaps_target"

    def test_reversed_bounds_refused(self):
        with pytest.raises(xi.ExactInputError) as error:
            xi.compare_measurement("1.42", "1.41", "sqrt(2)")
        assert "lo must be <= hi" in str(error.value)

    def test_empty_provenance_refused(self):
        with pytest.raises(xi.ExactInputError) as error:
            xi.compare_measurement("1.41", "1.42", "sqrt(2)", "  ")
        assert "provenance" in str(error.value)

    def test_unread_target_refused(self):
        with pytest.raises(ValueError) as error:
            xi.compare_measurement("1.41", "1.42", "banana")
        assert "not a notation" in str(error.value)


class TestTheTools:
    def test_recognize_tool_answers_and_refuses(self):
        result = run_tool(
            "tool recognize 2.414213562373095 within 1/1000000000000")
        assert result.ok
        assert "1 + sqrt(2)" in result.text
        assert result.figures["candidate"] == "1 + sqrt(2)"
        undetermined = run_tool("tool recognize 2.41 within 1/10")
        assert undetermined.ok
        assert "undetermined" in undetermined.text
        refused = run_tool("tool recognize banana within 1/10")
        assert not refused.ok
        malformed = run_tool("tool recognize 2.41")
        assert not malformed.ok
        assert "within" in malformed.text

    def test_measurement_tool_answers_and_refuses(self):
        overlap = run_tool("tool measurement 1.41, 1.42 against sqrt(2)")
        assert overlap.ok
        assert "undecided" in overlap.text
        assert "overlap" in overlap.text
        below = run_tool("tool measurement 1.40, 1.41 against sqrt(2)")
        assert below.ok and "below" in below.text
        above = run_tool("tool measurement 1.42, 1.43 against sqrt(2)")
        assert above.ok and "above" in above.text
        equal = run_tool("tool measurement 3/2, 3/2 against 3/2")
        assert equal.ok and "equals" in equal.text
        malformed = run_tool("tool measurement 1.41 against sqrt(2)")
        assert not malformed.ok
        reversed_bounds = run_tool("tool measurement 1.42, 1.41 against sqrt(2)")
        assert not reversed_bounds.ok

    def test_sentence_routes_reach_the_tools(self):
        assert (phrase_tool("recognize 2.414213562373095 within 1/1000000000000")
                == "tool recognize 2.414213562373095 within 1/1000000000000")
        assert (phrase_tool("compare the interval from 1.40 to 1.41 with sqrt(2)")
                == "tool measurement 1.40, 1.41 against sqrt(2)")
        assert (phrase_tool("is the measurement from 1.41 to 1.42 below sqrt(2)")
                == "tool measurement 1.41, 1.42 against sqrt(2)")


class TestTheReport:
    def test_report_holds_all_six_marks(self):
        report = xi.input_report()
        assert report["holds"], [m for m in report["marks"] if not m["holds"]]
        assert report["held"] == 6

    def test_no_float_sites_or_float_divisions(self):
        path = Path(xi.__file__)
        assert exactness.module_float_sites(path) == {}
        assert not [line for relative, line in exactness.certain_float_divisions()
                    if relative == "reasoning/exact_input.py"]
