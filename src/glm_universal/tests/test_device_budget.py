"""The item's first device binding, held where it stands (§10).

``bind_log_domain_sqrt`` binds the log-domain square-root route to a declared
reference design and reports a conservative eight-term error budget.  This file
holds the budget computed here, on the machine's own certified enclosures, and
checks it against the item's own printed totals, to the ten places it prints.
Created 13 December 2026 (Phase 263).
"""

import argparse
from fractions import Fraction

from glm_universal.reasoning import device_budget as db
from glm_universal import tools


def test_the_eight_totals_reproduce_the_items_printed_decimals():
    """AA1: eight cases, the item's own ten-place figures, no mismatch."""
    for (x, precision), want in db.ITEM_TOTALS.items():
        computed = db.decimal(db.log_domain_total(x, precision))
        assert computed == want, f"x={x} p={precision}: {computed} vs {want}"
    assert db.check()["marks"]["AA1"] is True


def test_a_wider_budget_narrows_the_error_and_the_offset_carries_the_input():
    """AA2: 8 bits is the widest; halving the input moves the total by 1/20000."""
    got = db.check()
    assert got["totals_default"][0] == "0.0081720858"
    assert got["offset"] == Fraction(1, 20_000)
    one = db.log_domain_total(Fraction(1), 20)
    half = db.log_domain_total(Fraction(1, 2), 20)
    assert half - one == Fraction(1, 20_000)


def test_the_total_is_the_exact_sum_of_eight_declared_terms():
    """AA3: eight named terms, each positive, summing exactly to the total."""
    terms = db.log_domain_terms(Fraction(1), 20)
    assert len(terms) == 8
    assert [name for name, _ in terms] == [
        "input resistor tolerance", "output resistor tolerance",
        "reference voltage tolerance", "junction saturation mismatch",
        "gain / temperature / ideality mismatch", "log-stage input offset",
        "output offset", "route enclosure tolerance"]
    assert all(bound > 0 for _, bound in terms)
    assert sum((b for _, b in terms), Fraction(0)) == \
           db.log_domain_total(Fraction(1), 20)


def test_the_solver_of_section_eight_runs_on_computed_errors():
    """AA4: 1/100 selects precision-8; 1/500 refuses all four with reasons."""
    got = db.check()
    assert got["pick"] == "precision-8"
    assert got["tight"] == "gap"


def test_the_constants_and_the_guards_are_exact():
    """The SI constants, the thermal voltage, and the (0, 1] input guard."""
    assert db.thermal_voltage() == db.BOLTZMANN * 300 / db.ELEMENTARY_CHARGE
    assert db.decimal(Fraction(1, 3)) == "0.3333333333"
    for bad in (Fraction(0), Fraction(2), Fraction(-1, 2)):
        try:
            db.log_domain_terms(bad, 8)
        except ValueError:
            continue
        raise AssertionError(f"input {bad} was accepted outside (0, 1]")


def test_the_tool_reports_the_marks_before_its_figures():
    """The front door: `tools device-budget` reads the marks and exits 0."""
    assert tools._device_budget(argparse.Namespace(json=False)) == 0
