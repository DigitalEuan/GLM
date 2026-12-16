"""Tests for the exact float-free frame of the 555 rotated rows.

``studies/ROTATED_FRAME_STUDY.md`` declares marks F1-F6.  These tests pin the
exact spinor bounds and quadratic checks, the frame of one rotated row,
containment and separation controls, the one-row report, the absence of a
float on the path, and the tool and phrase routes.

Created 16 December 2026.  Last altered 16 December 2026 (the frame tests
match the completed `ROTATED_FRAME_STUDY.md`).
"""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path

import pytest

from glm_universal.reasoning import exactness
from glm_universal.reasoning import rotated_frame as rf
from glm_universal.reasoning import square_table as st
from glm_universal.runtime import toolbox as tb


@pytest.fixture(scope="module")
def table():
    return st.read_table()


def test_an_angle_zero_frame_is_the_exact_axis_word():
    c, s, half, norm_ok, dot_ok = rf.frame_spinor(Fraction(0))
    assert c.lo == c.hi == 1 and s.lo == s.hi == 0
    assert half.lo == half.hi == Fraction(1, 2)
    assert norm_ok and dot_ok


def test_a_rotated_angle_has_rational_bounds_and_passes_quadratic_checks():
    angle = Fraction("0.785398163397")
    c, s, half, norm_ok, dot_ok = rf.frame_spinor(angle, 40)
    assert c.lo < c.hi and s.lo < s.hi
    assert c.lo > 0 and s.lo > 0
    assert norm_ok and dot_ok
    #  the bounds are exact rationals, not floats
    assert isinstance(c.lo, Fraction) and isinstance(s.hi, Fraction)
    #  a deliberately inconsistent frame fails the norm check
    bad = rf.quadratic_checks(rf.pl.Interval(Fraction(1), Fraction(1)),
                              rf.pl.Interval(Fraction(1), Fraction(1)))
    assert bad["norm_contains_one"] is False


def test_the_frame_of_row_5_verifies_exactly(table):
    row = rf.build_row_frame(table[5])
    assert row.n == 5 and len(row.frames) == 5
    assert row.rotated_cells == 1
    assert all(f.quadratic_ok for f in row.frames)
    verdict = rf.verify_row_frame(row)
    assert verdict["separation"] == "ok"
    assert verdict["containment"] == "inside"
    assert verdict["violations"] == 0 and verdict["ambiguous"] == 0
    assert verdict["quadratic_ok"] is True
    assert verdict["clearance_lower"] > 0
    assert verdict["extent_lo"] <= verdict["extent_hi"]
    assert verdict["fits_after_translation"] is True


def test_an_overlap_is_refused_not_reported_as_apart():
    angle = Fraction("0.785398163397")
    items = ((Fraction(1, 2), Fraction(1, 2), angle),
             (Fraction(1, 2), Fraction(1, 2), angle))
    from glm_universal.reasoning import square_table as st_mod
    row = st_mod.Row(2, Fraction(2), items, "test")
    verdict = rf.verify_row_frame(rf.build_row_frame(row, 40))
    assert verdict["separation"] == "overlap"
    assert verdict["violations"] == 1


def test_a_translated_row_fits_after_translation_but_not_the_stored_box(table):
    row = rf.build_row_frame(table[994])
    verdict = rf.verify_row_frame(row)
    assert verdict["separation"] == "ok"
    assert verdict["containment"] == "outside"
    assert verdict["translation_needed"] is True
    assert verdict["fits_after_translation"] is True
    assert len(row.frames) == 994 and row.rotated_cells > 0


def test_the_frame_report_holds_its_five_module_marks_on_a_small_set():
    report = rf.frame_report(rows=[5, 10, 11])
    assert report["rows"] == 3
    assert report["holds"] is True
    assert report["held"] == report["of"] == 5
    assert [m["mark"] for m in report["marks"]] == ["F1", "F2", "F3", "F4", "F5"]
    assert report["violations"] == 0 and report["ambiguous_rows"] == []
    assert report["quadratic_failures"] == []
    assert report["width_exceeds_side"] == []
    assert report["translated_rows"] == [10, 11]


def test_no_float_site_in_the_module():
    sites = exactness.module_float_sites(Path(rf.__file__))
    assert sites == {}


def test_the_tool_reaches_the_frame_of_row_5(table):
    result = tb.run_tool("tool rotated frame row 5")
    assert result.ok
    assert "row 5" in result.text and "separation ok" in result.text
    assert result.figures["row"] == 5
    assert result.figures["separation"] == "ok"


def test_the_phrase_routes_reach_the_rotated_frame():
    assert tb.phrase_tool("rotated frame") == "tool rotated frame"
    assert tb.phrase_tool("rotated frame row 5") == "tool rotated frame row 5"
    assert tb.phrase_tool("show the rotated row frame for row 5") == "tool rotated frame row 5"
