"""Tests for ``glm_universal.reasoning.register_mix``, the promoted dial.

*Created 10 December 2026 (the attention round: the simulator and the bench
promoted out of the sandbox, with the bar of ``studies/REGISTER_MIX_STUDY.md``
§2 declared before any measurement).*
"""
from __future__ import annotations

import json
from fractions import Fraction

import pytest

from glm_universal.reasoning import register_mix as rm

#: A small exact register: one giant row, three ordinary ones, one duplicate
#: direction.  The giant is what the bench's inner-product families were
#: captured by, so the scale has to hold here.
ROWS = (
    ("tiny", (Fraction(1), Fraction(0), Fraction(0))),
    ("small", (Fraction(0), Fraction(3), Fraction(4))),
    ("giant", (Fraction(600), Fraction(-800), Fraction(0))),
    ("peak", (Fraction(5), Fraction(5), Fraction(5))),
)
QUERY = (Fraction(1), Fraction(2), Fraction(3))


def test_the_cold_end_is_the_bundle_exactly():
    answer = rm.mix(ROWS, QUERY, Fraction(0))
    assert answer["mixture"] == rm.bundle(ROWS)
    assert answer["depth"] == 0
    assert set(answer["weights"].values()) == {Fraction(1, 4)}


def test_every_turn_is_a_distribution():
    for temperature in rm.DIAL:
        answer = rm.mix(ROWS, QUERY, temperature)
        assert sum(answer["weights"].values(), Fraction(0)) == 1
        assert all(w > 0 for w in answer["weights"].values())
        assert len(answer["weights"]) == len(ROWS)


def test_the_scores_are_bounded_by_the_two_sided_scale():
    score_map = rm.scores(QUERY, ROWS)
    assert all(Fraction(0) <= s <= Fraction(2) for s in score_map.values())


def test_the_dial_turns_one_way():
    supports = [rm.mix(ROWS, QUERY, t)["participation"] for t in rm.DIAL]
    assert all(a > b for a, b in zip(supports, supports[1:]))
    depths = [rm.mix(ROWS, QUERY, t)["depth"] for t in rm.DIAL[1:]]
    assert depths == sorted(depths)


def test_a_positive_scale_cannot_reorder():
    top = {rm.mix(ROWS, QUERY, t)["top1"] for t in rm.DIAL[1:]}
    assert len(top) == 1


def test_the_depth_budget_is_enforced_by_name():
    need = rm.mix(ROWS, QUERY, Fraction(64))["depth"]
    assert need > 2
    with pytest.raises(rm.MixRefusal) as refusal:
        rm.mix(ROWS, QUERY, Fraction(64), max_depth=need - 1)
    assert "depth budget" in str(refusal.value)


def test_the_depth_bound_holds_on_the_truncation():
    x = Fraction(-7, 2)
    for depth in (4, 8, 12):
        assert abs(rm.taylor_exp(x, depth) - rm.taylor_exp(x, 60)) <= rm.exp_bound(x, depth)


def test_no_direction_is_refused():
    with pytest.raises(rm.MixRefusal):
        rm.scores((Fraction(0), Fraction(0), Fraction(0)),
                  (("zero", (Fraction(0), Fraction(0), Fraction(0))),))
    with pytest.raises(rm.MixRefusal):
        rm.mix(ROWS, QUERY, Fraction(-1))


def test_the_decimal_form_constructs_no_float():
    assert rm.as_decimal(Fraction(1, 3)) == "0.333333"
    assert rm.as_decimal(Fraction(7, 2), 2) == "3.50"
    assert not isinstance(rm.as_decimal(Fraction(2, 3)), float)


def test_it_agrees_with_the_sandbox_bench():
    """The promoted code and the bench it came from must not drift apart."""
    from glm_universal.sandbox import aggregation_bench as bench
    score_map = rm.scores(QUERY, ROWS)
    shifted = {n: s - max(score_map.values()) for n, s in score_map.items()}
    depth = rm.depth_needed(max(shifted.values()) - min(shifted.values()))
    ours, _ = rm.weights(score_map, Fraction(1))
    theirs = bench.softmax_exact(score_map, Fraction(1), depth=depth)
    assert ours == theirs


def test_the_report_holds_and_builds_no_float():
    report = rm.mix_report()
    assert report["holds"] is True
    assert all(report["marks"].values())
    text = json.dumps(report, default=str)
    assert isinstance(json.loads(text), dict)
    for bad in ("nan", "inf"):
        assert bad not in text.lower()


def test_the_tool_answers_refuses_and_routes():
    from glm_universal.runtime import toolbox
    answer = toolbox.run_tool("tool mix energy at 1/4")
    assert answer.ok and "top row is" in answer.text
    assert answer.figures["top1"] != "energy"
    assert toolbox.run_tool("tool mix energy").ok
    missing = toolbox.run_tool("tool mix not_a_row")
    assert not missing.ok and "no row named" in missing.text
    bad_temp = toolbox.run_tool("tool mix energy at banana")
    assert not bad_temp.ok and "temperature" in bad_temp.text
    assert toolbox.phrase_tool("mix energy at 4") == "tool mix energy at 4"
    assert toolbox.phrase_tool("mix energy") == "tool mix energy"


def test_the_tool_prints_the_shipped_answer_beside_the_dial():
    from glm_universal.reasoning import metric as m
    from glm_universal.runtime import toolbox
    from glm_universal.runtime.session import GeometricSession
    rows = rm.register_rows(GeometricSession())
    lookup = dict(rows)
    nearest = min(rows, key=lambda nv: (m.distance2(lookup["energy"], nv[1]), nv[0]))[0]
    answer = toolbox.run_tool("tool mix energy at 4")
    assert f"the nearest by the shipped distance is {nearest}" in answer.text
