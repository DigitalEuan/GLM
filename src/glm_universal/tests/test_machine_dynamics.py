"""The item's time domain, held where it stands (§13 of CENT_WHEELS).

`machine_dynamics.py` reads a route in the time domain with every number a
rational or a closed interval: the loop clock by clock, the square-root
enclosure grade by grade, and no second source for either.  This file holds
marks MB3, MB4 and MB5, declared in §13 before the take.  Created
14 December 2026 (Phase 267).
"""

import argparse
from fractions import Fraction

from glm_universal.reasoning import machine_dynamics as md
from glm_universal import tools


def test_the_loop_trace_is_exact_and_a_tight_limit_fails_by_name():
    """MB3: rational states, the step-law bound, one quantum, and a real failure."""
    run = md.simulate_loop(Fraction(5, 8), 16)
    assert run.status == "pass"
    assert len(run.trace) == 16
    assert all(isinstance(point.state, Fraction) for point in run.trace)
    assert run.metrics["peak"] <= run.metrics["samples"]
    assert run.metrics["mean"] == Fraction(7, 16)
    assert run.metrics["error"] == Fraction(-3, 16)
    assert abs(run.metrics["error"]) <= run.metrics["tolerance"]
    assert {point.level for point in run.trace} == {0, 1}
    bounded = md.simulate_loop(Fraction(3, 4), 16,
                               integrator_limit=Fraction(1, 4))
    assert bounded.status == "fail"
    failed = [check.name for check in bounded.checks if check.status == "fail"]
    assert "declared limit" in failed
    assert bounded.metrics["peak"] > Fraction(1, 4)
    assert any("broke the declared limit" in gap for gap in bounded.gaps)
    assert md.check()["marks"]["MB3"] is True


def test_the_enclosure_is_certified_by_squaring_and_a_corrupt_box_is_refused():
    """MB4: every box proved by squaring, widths falling, the midpoint caught."""
    run = md.simulate_sqrt(Fraction(2), Fraction(1, 1000))
    assert run.status == "pass"
    assert len(run.trace) == len(md.GRADES)
    for point in run.trace:
        assert point.box.lo * point.box.lo <= 2 <= point.box.hi * point.box.hi
    widths = [point.width for point in run.trace]
    assert all(later < earlier for earlier, later in zip(widths, widths[1:]))
    assert widths[-1] <= Fraction(1, 1000)
    planted = next(check for check in run.checks
                   if check.name == "corrupted box refused")
    assert planted.status == "pass" and planted.value is True
    tight = md.simulate_sqrt(Fraction(2), Fraction(1, 10 ** 40))
    assert tight.status == "fail"
    assert md.check()["marks"]["MB4"] is True


def test_the_machine_and_the_model_read_one_run():
    """MB5: the machine's core numbers are the same run's numbers."""
    machine = __import__("glm_universal.reasoning.machine_composition",
                         fromlist=["machine_composition"])
    built = machine.build_route_machine("delta-sigma")
    core = next(stage for stage in built["stages"]
                if stage["role"] == "route primitive")
    run = md.simulate_loop(Fraction(5, 8), 16)
    assert core["value"]["mean"] == "7/16"
    assert core["value"]["peak"] == "5/4"
    assert core["value"]["error"] == "-3/16"
    assert core["value"]["mean"] == (f"{run.metrics['mean'].numerator}/"
                                     f"{run.metrics['mean'].denominator}")
    roots = machine.build_route_machine("sqrt-log",
                                        tolerance=Fraction(1, 1000))
    stage = next(item for item in roots["stages"]
                 if item["role"] == "route primitive")
    assert roots["precision"] == 16 and stage["value"]["passed"] is True
    assert md.check()["marks"]["MB5"] is True


def test_the_tool_reads_the_marks_and_runs_both_routes():
    """The front door: `tools machine-dynamic` measures and reads a route."""
    assert tools._machine_dynamic(argparse.Namespace(
        check=True, json=False, route="loop", input="5/8", samples=16,
        limit="8", tolerance="1/1000")) == 0
    assert tools._machine_dynamic(argparse.Namespace(
        check=False, json=False, route="loop", input="5/8", samples=16,
        limit="8", tolerance="1/1000")) == 0
    assert tools._machine_dynamic(argparse.Namespace(
        check=False, json=False, route="loop", input="3/4", samples=16,
        limit="1/4", tolerance="1/1000")) == 1
    assert tools._machine_dynamic(argparse.Namespace(
        check=False, json=False, route="sqrt", input="2", samples=16,
        limit="8", tolerance="1/1000")) == 0
