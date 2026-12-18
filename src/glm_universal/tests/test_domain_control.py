"""Tests for the pair-wise naive control of the domain wheels (Phase 345).

*Created 18 December 2026 (Phase 345).*
"""
from __future__ import annotations

from pathlib import Path

from glm_universal.engineering import domains as dmn
from glm_universal.engineering import domains_control as dc
from glm_universal.reasoning import exactness
from glm_universal.wheels import wheel_by_id


def test_pair_control_is_wheel_pair_by_wheel_pair():
    report = dc.control_report()
    con = report["control"]
    c = con["counts"]
    assert con["pairs"] == 105
    assert con["pairs_with_naive_cross"] == 11
    assert con["questions"] == 42594
    assert (c["naive_cross"], c["licensed_refused"],
            c["licensed_cross"], c["licensed_one_wheel"],
            c["same_formula"], c["different_formula"]) == (90, 72, 12, 6, 18, 0)
    assert (c["with_junction"], c["without_junction"]) == (12, 0)
    assert con["ten_wheel"]["pairs"] == 4
    assert con["ten_wheel"]["counts"]["naive_cross"] == 43
    assert con["ten_wheel"]["counts"]["licensed_refused"] == 34
    assert report["marks"] == {
        "marks": 5, "met": 5,
        "met_names": ["N1", "N2", "N3", "N4", "N5"], "missed": [],
    }
    for name, statement, held in dc.marks(report):
        assert statement == dict(dc.MARKS)[name]
        assert held is True
    root = Path(dc.__file__).resolve().parent.parent
    for name in dc._SOURCES:
        assert exactness.module_float_sites(root / name) == {}, name
        assert not exactness.module_certain_float_divisions(root / name), name


def test_pair_control_examples_split_naive_from_licensed():
    w1, w2 = wheel_by_id("W1"), wheel_by_id("W2")
    one = dc.pair_control(pairs=[(w1, w2)])["counts"]
    assert (one["naive_cross"], one["licensed_refused"],
            one["licensed_one_wheel"], one["different_formula"]) == (12, 6, 6, 0)
    w5, w10 = wheel_by_id("W5"), wheel_by_id("W10")
    two = dc.pair_control(pairs=[(w5, w10)])["counts"]
    assert (two["naive_cross"], two["licensed_refused"]) == (25, 25)
    w1d, w15 = wheel_by_id("W1"), wheel_by_id("W15")
    three = dc.pair_control(pairs=[(w1d, w15)])["counts"]
    assert (three["naive_cross"], three["licensed_cross"],
            three["with_junction"]) == (3, 3, 3)
    # the old domain answers hold
    assert len(dmn.ALL_WHEELS) == 15
    assert dmn.derive_domains("energy", ("power", "time")).answered is False
    assert dmn.derive_domains("density", ("mass", "volume")).formula == \
        "mass / volume"
