"""Tests for the packing method as a certificate (Phase 199).

``studies/PACKING_METHOD_STUDY.md`` declares five marks.  These tests pin what
they rest on: the exact surd arithmetic, the word set and its refusal, a
certified placement with its clearance and density, the two controls, and the
three laws read from the supplied table.

Created 11 December 2026.
"""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path

import pytest

from glm_universal.reasoning import exactness
from glm_universal.reasoning import placement as pl
from glm_universal.reasoning import square_table as st


def test_surd_signs_are_exact():
    """3 - 2*sqrt 2 is positive; 2 - 2*sqrt 2 is negative."""
    assert (pl.Surd(3) - pl.Surd(0, 2)).sign() == 1
    assert (pl.Surd(2) - pl.Surd(0, 2)).sign() == -1
    assert (pl.Surd(2) - pl.Surd(0, 2) + pl.Surd(0, 2) - pl.Surd(2)).sign() == 0


def test_surd_arithmetic_is_the_field():
    """(1 + sqrt 2)(1 - sqrt 2) = -1, exactly."""
    root = pl.Surd(0, 1)
    assert (1 + root) * (1 - root) == pl.Surd(-1)
    assert (pl.Surd(0, Fraction(1, 2))) * (pl.Surd(0, Fraction(1, 2))) == (
        pl.Surd(Fraction(1, 2)))


def test_the_word_set_is_the_axis_a_rational_t_and_45():
    assert pl.spinor("axis") == (pl.Surd(1), pl.Surd(0))
    c, s = pl.spinor(Fraction(1, 2))
    assert (c, s) == (pl.Surd(Fraction(3, 5)), pl.Surd(Fraction(4, 5)))
    half = pl.Surd(0, Fraction(1, 2))
    assert pl.spinor("45") == (half, half)


def test_an_angle_outside_the_word_set_is_refused_by_name():
    with pytest.raises(pl.PlacementRefusal) as refused:
        pl.spinor("30")
    assert refused.value.cause == "not-a-word"


def test_the_declared_pair_is_certified_exactly():
    """Side 1 + sqrt 2, one contact, density 6 - 4*sqrt 2."""
    verdict = pl.demo_pair()
    assert verdict["ok"] and verdict["refused"] is None
    assert verdict["clearance"].sign() == 0
    assert len(verdict["contacts"]) == 1 and not verdict["violations"]
    assert verdict["density"] == pl.Surd(6) - pl.Surd(0, 4)
    assert pl.density_text(verdict["density"], 9) == "0.343145750"


def test_an_overlap_is_refused_by_name():
    verdict = pl.demo_pair_overlap()
    assert not verdict["ok"] and verdict["refused"] == "overlap"
    assert verdict["violations"]


def test_a_square_outside_the_box_is_refused_by_name():
    verdict = pl.certify(((0, 0, "axis"),), 1)
    assert not verdict["ok"] and verdict["refused"] == "outside"
    assert verdict["outside"] == [0]


def test_a_touching_pair_has_zero_clearance():
    """Two axis squares a unit apart: one contact, clearance zero."""
    verdict = pl.certify(((Fraction(1, 2), Fraction(1, 2), "axis"),
                          (Fraction(3, 2), Fraction(1, 2), "axis")), 2)
    assert verdict["ok"] and verdict["clearance"].sign() == 0
    assert len(verdict["contacts"]) == 1


def test_the_alphabet_law_holds_on_the_supplied_table():
    law = pl.table_law()
    assert law["rows"] == 1000
    assert law["beats"] == 555 and law["ties"] == 445
    assert law["beats_all_tilted"] and law["ties_none_tilted"]


def test_the_clearance_price_is_a_small_positive_interval():
    low, high = pl.table_law()["tie_price"]
    assert 0 < low <= high < Fraction(1, 10 ** 7)


def test_the_tilt_gain_reads_the_item_figure():
    from glm_universal.reasoning.exact_forms import decimal
    low, high = pl.table_law()["tilt_gain"]
    assert 0 < low <= high
    assert Fraction(decimal(low, 9)) == Fraction(6729185574, 10 ** 9)


def test_the_report_holds_every_declared_mark():
    report = pl.packing_report()
    assert report["holds"] is True
    assert report["held"] == report["of"] == 5
    assert [m["mark"] for m in report["marks"]] == ["P1", "P2", "P3", "P4",
                                                    "P5"]


def test_the_module_holds_no_float():
    assert not exactness.module_float_sites(Path(pl.__file__))


# ---------------------------------------------------------------------------
#  A placement the caller declares, and the bracket track (11 December 2026)
# ---------------------------------------------------------------------------

def test_a_declared_placement_is_certified_from_its_text():
    items, side = pl.parse_placement(
        "0.5 0.5 axis; 1.7071067812 0.7071067812 45 at 2.4142135624")
    assert len(items) == 2 and side == Fraction("2.4142135624")
    verdict = pl.certify(items, side)
    assert verdict["ok"] and verdict["pairs"] == 1
    assert verdict["clearance"].sign() > 0


def test_a_declared_overlap_is_not_certified():
    items, side = pl.parse_placement("0.5 0.5 axis; 0.6 0.6 axis at 2")
    verdict = pl.certify(items, side)
    assert not verdict["ok"] and len(verdict["violations"]) == 1


def test_a_declared_word_outside_the_set_is_refused_by_name():
    with pytest.raises(pl.PlacementRefusal) as caught:
        pl.parse_placement("0.5 0.5 30 at 2")
    assert caught.value.cause == "not-a-word"


def test_a_declared_placement_needs_a_side():
    with pytest.raises(pl.PlacementRefusal) as caught:
        pl.parse_placement("0.5 0.5 axis")
    assert caught.value.cause == "side"


def test_the_bracket_decides_a_rotated_row():
    row = st.read_table()[5]
    verdict = pl.certify_bracket(row.squares, row.side)
    assert verdict["verdict"] == "ok"
    assert verdict["violations"] == 0 and verdict["ambiguous"] == 0
    low, high = verdict["clearance"]
    assert 0 < low <= high


def test_the_bracket_refuses_an_overlap():
    quarter = Fraction("0.785398163397")
    items = ((Fraction(1, 2), Fraction(1, 2), quarter),
             (Fraction(1, 2), Fraction(1, 2), quarter))
    verdict = pl.certify_bracket(items, Fraction(2))
    assert verdict["verdict"] == "overlap" and verdict["violations"] == 1


def test_the_bracket_is_a_rational_interval_of_the_declared_width():
    cosine, sine = pl.bracket_spinor(Fraction("0.785398163397"), 40)
    assert cosine.lo <= cosine.hi and sine.lo <= sine.hi
    assert cosine.hi - cosine.lo == Fraction(2, 2 ** 40)
    assert cosine.lo > 0 and sine.lo > 0


def test_the_bracket_measures_the_gap_to_the_stored_side():
    row = st.read_table()[5]
    verdict = pl.certify_bracket(row.squares, row.side)
    assert verdict["extent"][0] <= verdict["extent"][1]
    assert verdict["side_gap"] == row.side - verdict["extent"][1]
    assert abs(verdict["side_gap"]) < Fraction(1, 10 ** 8)
