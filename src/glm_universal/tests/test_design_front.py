"""The item's design solver core, held where it stands (§8 of CENT_WHEELS).

``cent solve`` searches a small declared design space, ranks the survivors on an
exact Pareto front over cost and maximum relative error, selects the lowest-cost
member and refuses with a gap when nothing passes.  ``reasoning/design_front``
takes that decision core with the item's own declared readings, and this file
holds the five outcomes its own CLI reports, plus the controls that show the
front is a front.  Created 13 December 2026 (Phase 261).
"""

import argparse
from fractions import Fraction

from glm_universal.reasoning import design_front as df
from glm_universal import tools


def test_the_log_domain_errors_are_computed_and_the_item_table_is_a_check():
    """Y6: the four errors come from the device budget and match the item's print."""
    got = df.check()
    assert got["marks"]["Y6"] is True
    space = df.log_domain_space(Fraction(1))
    assert [c.name for c in space] == ["precision-8", "precision-20",
                                       "precision-32", "precision-64"]
    assert [c.cost for c in space] == [Fraction(1), Fraction(2),
                                       Fraction(3), Fraction(4)]
    assert got["log_default_errors"][0] == "0.0081720858"
    moved = Fraction(817208581348629439032416100769,
                     100000000000000000000000000000000) + Fraction(1, 10 ** 10)
    assert not df.table_agrees((("precision-8", 1, moved, ""),), space)
    assert df.table_agrees((("precision-8", 1, moved - Fraction(1, 10 ** 10), ""),),
                           space)
    narrow = df.log_domain_space(Fraction(1, 2), gaps={"precision-8": "no"})
    assert [c.gap for c in narrow] == ["no", "", "", ""]


def test_the_log_domain_default_takes_the_cheapest_of_four():
    """Y1: four non-dominated candidates, precision-8 selected."""
    got = df.check()
    assert got["marks"]["Y1"] is True
    assert got["log_default"]["selected"] == "precision-8"
    assert got["log_default"]["rejected"] == []


def test_the_range_request_removes_the_eight_bit_enclosure():
    """Y2: precision-8 is refused at 1/2, precision-20 is chosen."""
    got = df.check()
    assert got["log_range"]["selected"] == "precision-20"
    assert [name for name, _ in got["log_range"]["rejected"]] == ["precision-8"]
    assert "1/2" in got["log_range"]["rejected"][0][1]


def test_a_tighter_accuracy_moves_the_carry_grade():
    """Y3: 1/100 selects offset-1/200; 1/500 rejects two and selects 1/1000."""
    got = df.check()
    assert got["carry_default"]["selected"] == "offset-1/200"
    assert got["carry_tight"]["selected"] == "offset-1/1000"
    assert [name for name, _ in got["carry_tight"]["rejected"]] == \
           ["offset-1/200", "offset-1/500"]


def test_a_cost_ceiling_that_nothing_meets_is_a_gap_not_a_weaker_answer():
    """Y4: max cost 1 leaves no design; the status is gap and every reason shows."""
    got = df.check()
    assert got["feedback"]["status"] == "gap"
    assert got["feedback"]["selected"] is None
    assert len(got["feedback"]["rejected"]) == 3


def test_the_front_drops_a_dominated_candidate_and_keeps_a_trade_off():
    """Y5: dominance removes a candidate; a cheap coarse option stays."""
    best = df.Candidate("best", Fraction(1), Fraction(1, 100))
    same = df.Candidate("same-cost-worse", Fraction(1), Fraction(2, 100))
    dear = df.Candidate("dearer-worse", Fraction(2), Fraction(5, 100))
    assert df.front([best, same, dear]) == [best]

    cheap = df.Candidate("cheap-coarse", Fraction(1), Fraction(5, 100))
    fine = df.Candidate("dear-fine", Fraction(2), Fraction(1, 100))
    assert df.front([cheap, fine]) == [cheap, fine]
    assert df.select([cheap, fine])["selected"] == "cheap-coarse"


def test_the_constraints_use_exact_rationals_and_name_the_breach():
    """A candidate at the limit passes; one just over it is named with both numbers."""
    at = df.Candidate("at", Fraction(1, 3), Fraction(1, 100))
    over = df.Candidate("over", Fraction(2, 3), Fraction(1, 1000))
    got = df.select([at, over], accuracy=Fraction(1, 100), max_cost=Fraction(1, 2))
    assert got["selected"] == "at"
    assert got["rejected"] == [("over", "cost 2/3 exceeds the ceiling 1/2")]


def test_the_tool_reports_the_marks_before_its_figures():
    """The front door: `tools design-front` reads the marks and exits 0."""
    assert tools._design_front(argparse.Namespace(json=False)) == 0
