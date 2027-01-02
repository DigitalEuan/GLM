"""Focused tests for the full 3+1 frame family set (Phase 593).

*Created 1 January 2027 (Phase 593: implementation of
FRAME_THREE_PLUS_ONE_FULL_STUDY, declared before the code).*
"""

from __future__ import annotations

from functools import lru_cache

from glm_universal.reasoning import frame_three_plus_one as f31
from glm_universal.runtime.toolbox import run_tool


@lru_cache(maxsize=1)
def _report():
    return f31.full_report()


def test_improper_families_answer_all_components_and_reflection():
    report = _report()
    assert report["marks"]["H1"], report["cases"]
    assert report["wrong"] == 0
    assert report["cases"]["H1a"]["answer"] == "2,1,-1,-1"
    assert report["cases"]["H1b"]["answer"] == "-2,1,1,1"
    assert report["cases"]["H1c"]["answer"] == "-2,-1,-1,-1"
    assert report["cases"]["H1d"]["answer"] == "2,1,1,-1"
    got = run_tool("tool frame 1,0,0,0 -> -1,0,0,0 ; 0,1,0,0 -> 0,1,0,0 ; "
                   "0,0,1,0 -> 0,0,1,0 ; 0,0,0,1 -> 0,0,0,1 ? 2,1,1,1")
    assert got.ok and got.figures["dimensions"] == "3+1"
    assert got.figures["answer"] == "-2,1,1,1"


def test_units_families_scale_norms_and_irrational_scale_refused():
    report = _report()
    assert report["marks"]["H2"], report["cases"]
    assert report["cases"]["H2a"]["answer"] == "28/3,26/3,0,0"
    assert report["cases"]["H2b"]["answer"] == "4,-2,-2,0"
    assert report["cases"]["H2c"]["refused"]
    got = run_tool("tool frame 1,0,0,0 -> 10/3,8/3,0,0 ; "
                   "0,1,0,0 -> 8/3,10/3,0,0 ; 0,0,1,0 -> 0,0,2,0 ? 2,1,0,0")
    assert got.ok and got.figures["answer"] == "28/3,26/3,0,0"


def test_eigenvalue_minus_one_maps_answer_and_two_pair_set_refused():
    report = _report()
    assert report["marks"]["H3"], report["cases"]
    assert report["cases"]["H3a"]["answer"] == "2,-1,-1,0"
    assert report["cases"]["H3b"]["answer"] == "2,1,-1,1"
    assert report["cases"]["H3c"]["refused"]
    got = run_tool("tool frame 1,0,0,0 -> 1,0,0,0 ; 0,1,0,0 -> 0,-1,0,0 ; "
                   "0,0,1,0 -> 0,0,-1,0 ? 2,1,1,0")
    assert got.ok and got.figures["answer"] == "2,-1,-1,0"
    refused = run_tool("tool frame 1,0,0,0 -> 1,0,0,0 ; "
                       "0,1,0,0 -> 0,-1,0,0 ? 2,1,0,0")
    assert not refused.ok and "refused" in refused.text


def test_refusals_shear_outside_span_and_one_pair():
    report = _report()
    assert report["marks"]["H4"], report["cases"]
    assert report["cases"]["H4a"]["unfit"]
    assert report["cases"]["H4b"]["outside_span"]
    assert report["cases"]["H4c"]["refused"]
    bad = run_tool("tool frame 1,0,0,0 -> 1,0,0,0 ; 0,1,0,0 -> 0,1,0,0 ; "
                   "0,0,1,0 -> 0,1,1,0 ; 0,0,0,1 -> 0,0,0,1 ? 2,1,1,0")
    assert not bad.ok and "no declared family fits" in bad.text


def test_legacy_report_unchanged_and_exactness():
    report = _report()
    old = f31.three_plus_one_report()
    assert report["marks"]["H5"]
    assert all(old["marks"].values()), old["marks"]
    assert old["cases"]["A"]["answer"] == "14/3,13/3,0,0"
    assert old["cases"]["B"]["answer"] == "0,6/5,8/5,0"
    assert old["cases"]["C"]["answer"] == "14/3,9/5,61/15,0"
    assert old["cases"]["D"]["refused"]
    assert report["exactness"]["passed"]
    assert not report["exactness"]["float_sites"]
    assert f31.is_lorentz(f31.cayley({"b1": f31.F(1, 2)}))
    assert f31.is_rotation(f31.J_Z) and f31.det4(f31.PARITY) == -1
