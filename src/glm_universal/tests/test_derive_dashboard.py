"""Tests for ``reasoning.derive_dashboard`` -- the aim's instrument.

*Created 14 December 2026 (Phase 270, directive D24).*

*Last altered 14 December 2026 (Phase 272: the planner's thirty tasks are
counted under the same rule).*

The figures below are this tree's figures on the day the instrument was placed.
A change in any of them is a change in the machine, so the test names each one
rather than comparing a printed block.
"""

import io
from contextlib import redirect_stdout
from fractions import Fraction

from glm_universal.reasoning import derive_dashboard as dash


def test_the_round_ledger_is_the_tree_s_ledger():
    """The three classes, and the exact share of the ledger."""
    ledger = dash.declare_ledger()
    assert ledger == {"table": 1, "addressed": 3, "derived": 2}
    ratio = dash.share(ledger)
    assert ratio["fraction"] == "2/6"
    assert ratio["percent"] == "33.33"
    assert Fraction(ratio["percent"]) <= Fraction(2, 6) * 100


def test_a_zero_ledger_has_a_declared_share_and_no_division():
    assert dash.share({"table": 0, "addressed": 0, "derived": 0}) == {
        "fraction": "0/0", "percent": "0.00"}


def test_the_census_holds_every_engine_the_aim_names():
    """Each engine the aim lists is present, and the planner still passes."""
    got = dash.census()
    assert len(got) == 5
    assert set(got) == {
        "derivation_planner (tool derivation)",
        "stepwise chain planner",
        "typed planner (semantic_plan)",
        "wheel derivability (is_derivable)",
        "hypothesis engine (tool conjecture/rule30)"}
    planner = got["derivation_planner (tool derivation)"]
    assert "6/6 solvable exact" in planner
    assert "24/24 controls refused" in planner
    assert planner.endswith("PASSES")
    assert all("unavailable" not in state for state in got.values())


def test_the_probe_is_read_the_right_way_round():
    """``probe.stable`` counts what kept its verdict, so 3 of 20 moved."""
    reach = dash.probe()
    assert reach is not None
    assert reach["correct"] == 2
    assert reach["wrong"] == 1
    assert reach["refused"] == 17
    assert reach["paraphrase_same"] == 17
    assert 20 - reach["paraphrase_same"] == 3


def test_the_report_prints_the_figures_and_writes_nothing():
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        assert dash.main([]) == 0
    text = buffer.getvalue()
    assert "2/6 (33.33%)" in text
    assert "DERIVED (works it out)" in text
    assert "3 of 3" in text
    assert "6 of 30 as values; 24 refusals held; 0 refused" in text
    assert "3. Language reach" in text
    assert "probe correct" in text and "2 / 20" in text
    assert "cleanup round" in text


def test_the_json_form_is_the_same_figures():
    got = dash.figures()
    assert got["ledger"]["derived"] == 2
    assert got["share"]["percent"] == "33.33"
    assert got["targets"]["confident_wrong"] == "0, always"
    assert got["rule"] == {"derived": 3, "of": 3}
    assert got["tasks"] == {"derived": 6, "held": 24, "refused": 0,
                           "of": 30}
