"""Tests for the second definition-grade score (Phase 608).

*Created 2 January 2027 (Phase 608).*
"""
from __future__ import annotations

from fractions import Fraction
from pathlib import Path

from glm_universal.knowledge import definition_grade as dg
from glm_universal.knowledge import definition_grade_two as dg2
from glm_universal.reasoning import exactness


def test_score_parts_reach_four_and_bands_cover_all_scores():
    top = {"strength": 0, "source": "state document", "support": 6}
    assert dg2.parts_of(top) == {
        "base": True, "stronger": True, "written": True}
    assert dg2.score_of(top) == 4
    assert dg2.band_of(4) == "top"
    assert dg2.band_of(3) == "top"

    middle = {"strength": 3, "source": "docstring", "support": 6}
    assert dg2.parts_of(middle) == {
        "base": False, "stronger": False, "written": False}
    assert dg2.score_of(middle) == 0
    assert dg2.band_of(0) == "low" and dg2.band_of(1) == "low"

    base_only = {"strength": 2, "source": "archive or supplied", "support": 2}
    assert dg2.parts_of(base_only) == {
        "base": True, "stronger": False, "written": False}
    assert dg2.score_of(base_only) == 2
    assert dg2.band_of(2) == "middle"

    stronger = {"strength": 1, "source": "docstring", "support": 0}
    assert dg2.score_of(stronger) == 1
    written = {"strength": 9, "source": "tier-0", "support": 0}
    assert dg2.score_of(written) == 1


def test_report_scores_current_stored_rows_and_can_reach_top():
    report = dg2.definition_grade_two_report()
    assert report["available"] is True and report["fresh"] is True
    assert report["terms"] == 27
    assert report["answered"] == 22 and report["described"] == 22
    assert len(report["rows"]) == 22
    assert report["score_counts"]["3"] + report["score_counts"]["4"] > 0
    assert report["bands"]["top"]["terms"] > 0
    assert sum(report["score_counts"].values()) == 22
    assert len(report["refused"]) == 5


def test_marks_match_the_declared_bars_exactly():
    report = dg2.definition_grade_two_report()
    bands, control = report["bands"], report["control"]
    top, middle, low = bands["top"], bands["middle"], bands["low"]
    expected = {
        "H1": (top["terms"] >= 3 and low["terms"] >= 3
               and top["rate"] - low["rate"] >= Fraction(25, 100)),
        "H2": (top["terms"] >= 3
               and top["rate"] >= Fraction(2, 3)),
        "H3": (min(top["terms"], middle["terms"], low["terms"]) >= 3
               and top["rate"] > middle["rate"] > low["rate"]),
        "H4": report["answered"] == report["described"] > 0,
        "H5": (control["top"]["rate"] - control["low"]["rate"]
               <= Fraction(10, 100)),
    }
    assert report["marks"] == expected
    assert dg2.marks(report) == expected
    assert report["taken"] == 5
    assert report["met"] == sum(1 for v in expected.values() if v)
    assert dg.state()["fresh"] is True


def test_no_float_site_and_no_stored_retake():
    path = Path(dg2.__file__)
    assert exactness.module_float_sites(path) == {}
    assert not exactness.module_certain_float_divisions(path)
    report = dg2.definition_grade_two_report()
    assert report["source_digest"] == dg.measurements()["source_digest"]
