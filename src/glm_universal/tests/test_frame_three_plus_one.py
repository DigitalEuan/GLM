"""Focused tests for `tool frame` in 3+1 dimensions.

*Created 1 January 2027 (Phase 590: implementation of
FRAME_THREE_PLUS_ONE_STUDY, declared before this module existed).*
"""

from __future__ import annotations

from functools import lru_cache
from fractions import Fraction as F

from glm_universal.reasoning import frame_three_plus_one as f31
from glm_universal.runtime.toolbox import run_tool


@lru_cache(maxsize=1)
def _report():
    return f31.three_plus_one_report()


def test_families_answer_exact_boosts_rotations_and_composition():
    report = _report()
    assert report["marks"]["G1"], report["cases"]
    assert report["wrong"] == 0
    assert report["cases"]["A"]["answer"] == "14/3,13/3,0,0"
    assert report["cases"]["B"]["answer"] == "0,6/5,8/5,0"
    assert report["cases"]["C"]["answer"] == "14/3,9/5,61/15,0"


def test_gate_refuses_unfit_outside_span_and_undetermined():
    report = _report()
    assert report["marks"]["G2"], report["cases"]
    assert report["cases"]["D"]["refused"]
    assert report["cases"]["E"]["refused"] and report["cases"]["E"]["ask"]
    assert report["cases"]["F"]["refused"] and report["cases"]["F"]["ask"]
    # the ask input settles the outside-span refusal when supplied as a pair
    pairs = [(f31.parse_state4(a), f31.parse_state4(b)) for a, b in (
        ("1,0,0,0", "5/3,4/3,0,0"), ("0,1,0,0", "4/3,5/3,0,0"),
        ("2,0,1,0", "10/3,8/3,1,0"))]
    got = f31.solve(pairs, f31.parse_state4("0,0,1,0"))
    assert got["status"] == "answered" and f31.state_text(got["answer"]) == "0,0,1,0"


def test_tool_frame_routes_by_component_count():
    report = _report()
    assert report["marks"]["G3"], report["cases"]["G"]
    r3 = run_tool("tool frame 1,0,0 -> 1,0,0 ; 0,1,0 -> 0,1,0 ; 0,0,1 -> 0,0,-1 ? 1,1,1")
    assert r3.ok and "1,1,-1" in r3.text and "(1+2)" in r3.text
    r2 = run_tool("tool frame 1,0 -> 0,1 ; 0,1 -> -1,0 ? 1,1")
    assert r2.ok and "-1,1" in r2.text
    r4 = run_tool("tool frame 1,0,0,0 -> 5/3,4/3,0,0 ; 0,1,0,0 -> 4/3,5/3,0,0 ? 2,1,0,0")
    assert r4.ok and "(3+1)" in r4.text and r4.figures["dimensions"] == "3+1"
    assert r4.figures["answer"] == "14/3,13/3,0,0"
    bad = run_tool("tool frame 1,0,0,0 -> 1,0,0,0 ; 0,1,0,0 -> 0,-1,0,0 ? 2,1,0,0")
    assert not bad.ok and "(3+1)" in bad.text and "refused" in bad.text


def test_exactness_and_report():
    report = _report()
    assert report["marks"]["G4"] and report["exactness"]["passed"]
    assert not report["exactness"]["float_sites"]
    m = f31.cayley({"b1": F(1, 2)})
    assert m is not None and f31.is_lorentz(m)
    x = f31.parse_state4("2,1,0,0")
    y = f31.matvec(m, x)
    assert f31.mink(y, y) == f31.mink(x, x) == 3


def test_integrity_marks_and_no_new_tool():
    report = _report()
    assert all(report["marks"].values()), report["marks"]
    assert report["marks"]["G5"]
