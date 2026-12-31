"""The exact scalar plus sparse cyclic wedge wheel, pinned.

*Created 31 December 2026 (Phase 555: implementation of SCALAR_WEDGE_STUDY).*
"""

from __future__ import annotations

from fractions import Fraction

from glm_universal.reasoning import exactness
from glm_universal.runtime import scalar_wedge_report as R
from glm_universal.wheels import scalar_wedge as W


def _basis(i: int):
    v = [0] * W.DIM
    v[i] = 1
    return tuple(v)


def test_wheel_shape_and_declared_sparse_shifts():
    assert W.DIM == 24
    assert W.SHIFTS == (1, 2, 4, 8)
    assert W.COMPONENT_COUNT == 96
    s, components, norm2 = W.scalar_wedge(_basis(0), _basis(1))
    assert len(components) == 96
    assert s == 0
    assert norm2 == 1
    assert components[0] == 1
    assert all(c == 0 for c in components[1:])


def test_readout_refuses_zero_denominator_and_scales():
    zero = (Fraction(0),) * W.DIM
    u = tuple(Fraction(i + 1, 3) for i in range(W.DIM))
    v = tuple(Fraction((i % 5) - 2, 7) for i in range(W.DIM))
    try:
        W.wheel_readout(zero, u)
        raise AssertionError("zero denominator was accepted")
    except ValueError as exc:
        assert "zero denominator" in str(exc)
    q = W.wheel_readout(u, v)
    assert W.wheel_readout(tuple(Fraction(5, 3) * x for x in u), v) == q
    assert W.wheel_readout(u, tuple(Fraction(5, 3) * x for x in v)) == q
    assert all(isinstance(x, (int, Fraction)) for x in
               (s for s in W.scalar_wedge(u, v)[0:3:2]))


def test_checks_are_exact_and_pass():
    report = R.checks_report()
    assert report["all_passed"] is True
    for key in ("A1", "A2", "A3", "A4", "A5", "A6", "A7"):
        assert report[key]["passed"] is True, key
    assert report["A2"]["components"] == 96
    assert report["A7"]["float_sites"] == {
        "wheels/scalar_wedge.py": {},
        "runtime/scalar_wedge_report.py": {},
    }


def test_report_controls_and_marks_are_measured():
    report = R.scalar_wedge_report()
    assert report["scope"]["cold_wheel"] is True
    assert report["scope"]["answer_path_changed"] is False
    assert report["checks"]["all_passed"] is True
    assert report["controls"]["baselines_same_35_items"] is True
    assert report["controls"]["giant_decoy"]["passed"] is True
    assert report["controls"]["parallel_orthogonal_zero"]["passed"] is True
    assert report["controls"]["scaling"]["passed"] is True
    assert report["controls"]["rotation"]["passed"] is True
    assert report["controls"]["candidate_permutation"]["passed"] is True
    assert report["controls"]["candidate_order"]["passed"] is True
    totals = report["comparison"]["totals"]
    assert all(totals[s]["total"] == 35 for s in R.SELECTORS)
    for totals_s in totals.values():
        assert (totals_s["correct"] + totals_s["refused"]
                + totals_s["wrong"] == totals_s["total"])
    verdict = report["comparison"]["verdict"]
    assert verdict in ("gain", "tie", "miss")
    assert report["marks"]["W1"] is True
    assert report["marks"]["W2"] is True
    assert report["marks"]["W3"] is True
    assert report["marks"]["W4"] is True
    assert report["marks"]["W5"] is True
    assert report["marks"]["W6"] is True
    assert report["marks"]["W8"] is True
    assert (report["marks"]["W7"]
            == (verdict == "gain"))


def test_exactness_instrument_is_clean_on_new_modules():
    from pathlib import Path
    wheel = Path(W.__file__).resolve()
    report = Path(R.__file__).resolve()
    for path in (wheel, report):
        assert exactness.module_float_sites(path) == {}
        assert exactness.module_certain_float_divisions(path) == ()
