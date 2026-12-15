"""The item's certified rational enclosures, held where they stand (§9).

The exact core of the ``cent_compiler_v12`` engine answers ``sqrt``, ``exp``,
``log`` and ``pi`` with closed rational intervals whose endpoints are proved,
not measured.  ``reasoning/exact_interval`` takes those four functions; this
file holds the proofs by their own invariants -- squaring the sqrt endpoints,
composing exp with log, and keeping pi inside its classical rational bounds.
Created 13 December 2026 (Phase 262).
"""

import argparse
from fractions import Fraction

from glm_universal.reasoning import exact_interval as ei
from glm_universal import tools


def test_sqrt_is_certified_by_squaring():
    """Z1: lo^2 <= x <= hi^2 for 15 boxes, and a rational root is a point."""
    got = ei.check()
    assert got["squared"] == 15 and got["square_misses"] == 0
    box = ei.sqrt_q(Fraction(2), 32)
    assert box.lo * box.lo <= 2 <= box.hi * box.hi
    assert box.hi * box.hi > 2          # not the exact root
    assert ei.sqrt_q(Fraction(9, 4), 32).is_point


def test_exp_and_log_are_inverses_on_the_enclosures():
    """Z2: five exp arguments and five log arguments, no miss."""
    got = ei.check()
    assert got["inverses"] == 10 and got["inverse_misses"] == 0
    assert ei.exp_q(Fraction(0), 32).is_point
    assert ei.log_q(Fraction(1), 32).is_point


def test_pi_is_inside_its_classical_bounds():
    """Z3: 333/106 < lo and hi < 355/113 at 64 bits, by Machin's formula."""
    got = ei.check()
    assert ei.PI_LOW < got["pi_low"] and got["pi_high"] < ei.PI_HIGH
    assert got["marks"]["Z3"] is True


def test_a_wider_budget_narrows_the_box():
    """Z4: sqrt 2 and pi shrink with every step, and reach 2^-60 at 64 bits."""
    got = ei.check()
    widths = got["sqrt_widths"]
    assert all(a > b for a, b in zip(widths, widths[1:]))
    assert widths[-1] <= Fraction(1, 1 << 60)
    assert got["pi_widths"][-1] <= Fraction(1, 1 << 60)


def test_the_domain_is_guarded_and_a_budget_can_run_out():
    """A negative sqrt, a zero log and a tiny budget are refused, not guessed."""
    for bad in (lambda: ei.sqrt_q(Fraction(-1)),
                lambda: ei.log_q(Fraction(0)),
                lambda: ei.sqrt_q(Fraction(2), 0)):
        try:
            bad()
        except ei.IntervalError:
            continue
        raise AssertionError("the enclosure was not refused")


def test_an_interval_is_an_interval():
    """Arithmetic is outward: a negative scale swaps the endpoints."""
    box = ei.Interval.of(Fraction(3), Fraction(4))
    assert box.width == 1 and box.midpoint == Fraction(7, 2)
    assert box.scale(Fraction(-2)) == ei.Interval.of(Fraction(-8), Fraction(-6))
    try:
        ei.Interval.of(Fraction(4), Fraction(3))
    except ei.IntervalError:
        pass
    else:
        raise AssertionError("an inverted interval was accepted")


def test_the_tool_reports_the_marks_before_its_figures():
    """The front door: `tools exact-interval` reads the marks and exits 0."""
    assert tools._exact_interval(argparse.Namespace(json=False)) == 0
