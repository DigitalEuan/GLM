"""Tests for ``reasoning.dynamic_plan`` -- the item's continuous models, run.

*Created 14 December 2026 (Phase 269, marks DY1 to DY6 of §15).*
"""

from fractions import Fraction

import pytest

from glm_universal.reasoning import dynamic_plan as dp


@pytest.fixture(scope="module")
def log_run():
    return dp.run_dynamic("sqrt-log", samples=8)


@pytest.fixture(scope="module")
def feedback_run():
    return dp.run_dynamic("sqrt-feedback", samples=8)


def test_the_rows_are_data_and_a_symbol_is_refused():
    """DY1: the declared rows carry the item's numbers, and nothing is invented."""
    q = dp.quantities("sqrt-log")
    assert q["V_T"] == dp.thermal_voltage(Fraction(300))
    assert q["I_in"] == Fraction(1, 1000)
    assert q["tau_out"] == Fraction(1, 100000)
    assert q["V_supply"] == 2

    with pytest.raises(dp.DynamicError, match="C_load"):
        dp.quantity(q, "C_load")
    with pytest.raises(dp.DynamicError, match="sqrt-quadratic"):
        dp.run_dynamic("sqrt-quadratic", samples=2)


def test_the_controller_accepts_inside_budget_and_refuses_when_it_cannot(
        log_run, feedback_run):
    """DY2: every accepted trial is inside the budget, and the floor error fires."""
    for run in (log_run, feedback_run):
        assert run.steps.accepted > 0
        assert run.steps.max_local_error_ratio <= 1
        assert 0 < run.steps.min_step <= run.steps.max_step

    with pytest.raises(dp.DynamicError, match="floor"):
        dp.adaptive_integrate(
            lambda state, h: (state[0] + h,),
            (dp.Interval.point(Fraction(0)),),
            t_final=Fraction(1), samples=4,
            error=lambda fine, coarse: Fraction(2),
            h0=Fraction(1, 4), h_max=Fraction(1))


def test_the_log_route_settles_and_a_small_box_fails(log_run):
    """DY3: the two-node flow settles, and a planted box is a named gap."""
    assert log_run.status == "partial"
    assert log_run.metrics["final_relative_error"] <= Fraction(1, 100)
    assert log_run.certificates["bounded_state"]["status"] == "pass"
    assert log_run.certificates["stability"]["status"] == "pass"
    assert all(point.output.lo <= point.output.hi for point in log_run.trace)

    q = dp.quantities("sqrt-log")
    small = dp.log_bounded_state_certificate(
        q, log_run.trace,
        box={"v_log_hi": Fraction(1, 1000), "v_out_hi": Fraction(1, 1000)})
    assert small["status"] == "gap"
    assert "box not certified" in small["detail"]


def test_the_feedback_step_brackets_the_physical_root(feedback_run):
    """DY4: every closed-form root brackets its quadratic's sign change."""
    assert feedback_run.status == "partial"
    assert feedback_run.metrics["final_relative_error"] <= Fraction(1, 100)

    q = dp.quantities("sqrt-feedback")
    state = dp.Interval.point(Fraction(0))
    for _ in range(6):
        root = dp.feedback_step(q, (state,), q["tau_cl"])[0]
        a, b, c = dp.feedback_coefficients(q, state.midpoint, q["tau_cl"])
        assert a * root.lo * root.lo + b * root.lo - c <= 0
        assert a * root.hi * root.hi + b * root.hi - c >= 0
        state = root

    with pytest.raises(dp.DynamicError, match="discriminant"):
        dp.feedback_step(dict(q, V_in=Fraction(-1)), (state,), q["tau_cl"])


def test_the_lipschitz_bounds_and_the_conditional_path():
    """DY5 and DY6: the bounds are computed, and the fallback gap is named."""
    q = dp.quantities("sqrt-log")
    box = dp.log_state_box(q)
    lipschitz = dp.log_lipschitz(q, box)
    cross = dp.log_cross_lipschitz(q, box)
    decay = 1 / (q["R_out"] * q["C_out"])
    assert lipschitz >= cross + decay > 0

    feedback = dp.quantities("sqrt-feedback")
    assert dp.feedback_derivative_negative(
        feedback, dp.feedback_state_box(feedback))

    run = dp.run_dynamic("sqrt-log", samples=8)
    wide = dict(box, v_log_hi=Fraction(1))
    withheld = dp.global_error_envelope("sqrt-log", q, wide, run.steps,
                                        local_sums=(), widths=())
    assert withheld["status"] == "gap"
    assert withheld["certified"] is False
    assert withheld["envelope"] is None
    assert "envelope limit" in withheld["detail"]

    assert "not a formal global ODE error bound" in " ".join(run.gaps)
    assert run.status in ("partial", "gap")
