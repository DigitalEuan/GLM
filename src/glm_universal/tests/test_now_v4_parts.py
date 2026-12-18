"""Tests for the self-contained parts of HISTORY_RECORDED_NOW_V4_STUDY.

*Created 18 December 2026 (Phase 334, owner direction D-009). Last altered
18 December 2026 (Phase 335 review): recovery bounds and DeltaSigma parity.*
"""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path

import pytest

from glm_universal import constants
from glm_universal.reasoning import exact_real as xr
from glm_universal.reasoning import exactness
from glm_universal.reasoning import now_receipt as nr
from glm_universal.reasoning import now_v4_parts as parts
from glm_universal.runtime.toolbox import phrase_tool, run_tool, tool_named


def test_six_marks_are_declared_stated_and_met():
    assert [name for name, _ in parts.MARKS] == [
        "V1", "V2", "V3", "V4", "V5", "V6"]
    report = parts.v4_parts_report()
    for name, statement, held in parts.marks(report):
        assert statement == dict(parts.MARKS)[name]
        assert held is True
    assert parts.marks_report(report) == {
        "marks": 6, "met": 6, "missed": []}


def test_level_64_target_reproduces_the_supplied_phase_five_states():
    got = parts.rollback_report()
    assert parts.TARGET_LEVEL == 64
    assert got["ticks"] == 256 and got["rollback_tick"] == 100
    assert got["supplied_final_state_matches"] is True
    assert Fraction(got["final_state"]) == parts.SUPPLIED_FINAL_STATE
    assert got["final_emitted"] == 181
    assert got["supplied_final_emitted_matches"] is True
    assert got["supplied_tick100_state_matches"] is True
    assert Fraction(got["rollback_state"]) == parts.SUPPLIED_TICK100_STATE
    assert got["rollback_emitted"] == 70
    assert got["supplied_tick100_emitted_matches"] is True


def test_recovery_and_audit_are_exact_and_refuse_a_bad_state():
    got = parts.rollback_report()
    target_value = parts.rollback_target()
    state = Fraction(got["final_state"])
    assert parts.recover_count(target_value, 256, state) == 181
    assert got["recovered_emitted"] == 181
    assert got["audit_state_matches"] is True
    assert got["audit_emitted_matches"] is True
    assert got["audit_matches"] is True
    with pytest.raises(ValueError, match="not an accumulator"):
        parts.recover_count(target_value, 256, state + Fraction(1, 7))
    with pytest.raises(ValueError, match="target"):
        parts.recover_count(Fraction(1), 256, state)
    with pytest.raises(ValueError, match="ticks"):
        parts.recover_count(target_value, -1, state)
    with pytest.raises(ValueError, match="state"):
        parts.recover_count(target_value, 256, Fraction(-1, 2))
    modulator = xr.DeltaSigma(target_value)
    modulator.run(256)
    assert modulator.state == state
    assert modulator.emitted == 181
    partial = xr.DeltaSigma(target_value)
    partial.run(100)
    assert str(partial.state) == got["rollback_state"]
    assert partial.emitted == 70


def test_zero_storage_replay_matches_and_controls_separate():
    got = parts.rollback_report()
    target_value = parts.rollback_target()
    state, emitted = parts.replay_loop(target_value, 100)
    assert str(state) == got["rollback_state"]
    assert emitted == got["rollback_emitted"] == 70
    assert got["rollback_steps"] == 100 and got["stored_ticks"] == 0
    assert got["tick_state_equals_closed_form"] is True
    assert got["tick_emitted_equals_closed_count"] is True
    assert got["rollback_matches"] is True
    assert got["wrong_tick_state_differs"] is True
    assert got["wrong_target_final_state_differs"] is True
    bits, closed_final = nr.trajectory([target_value] * 256)
    assert closed_final == Fraction(got["final_state"])
    assert sum(bits) == 181


def test_replay_loop_refuses_invalid_target_and_negative_ticks():
    with pytest.raises(ValueError, match="target"):
        parts.replay_loop(Fraction(1), 10)
    with pytest.raises(ValueError, match="ticks"):
        parts.replay_loop(Fraction(1, 2), -1)


def test_phase_three_graph_is_the_supplied_one():
    assert parts.NODE_NAMES == ("A", "B", "C", "D")
    assert parts.EDGES == (
        ("A", "B", Fraction(1, 10)),
        ("B", "C", Fraction(1, 10)),
        ("C", "D", Fraction(1, 10)),
        ("A", "D", Fraction(1, 20)),
    )
    nodes = {name: tuple(values)
             for name, values in parts.NETWORK_SEEDS.items()}
    nxt = parts.network_step(nodes)
    assert nxt["A"] == nodes["A"]
    assert nxt["B"] == tuple(
        a + Fraction(1, 10) * b for a, b in zip(nodes["B"], nodes["A"]))
    assert nxt["D"] == tuple(
        a + Fraction(1, 10) * b + Fraction(1, 20) * c
        for a, b, c in zip(nodes["D"], nodes["C"], nodes["A"]))


def test_phase_three_total_tax_is_strictly_increasing_over_three_steps():
    got = parts.network_report()
    rows = got["rows"]
    assert len(rows) == 4
    assert got["steps"] == 3
    assert got["non_decreasing"] is True
    assert got["strictly_increasing"] is True
    assert got["topology_unchanged"] is True
    totals = [Fraction(row["total"]) for row in rows]
    assert all(a < b for a, b in zip(totals, totals[1:]))
    assert totals[0] == Fraction(4127542935, 268435456)
    assert totals[-1] == Fraction(68561797758543, 4194304000000)


def test_phase_three_zero_seed_control_is_flat():
    zero = parts.network_report(zero=True)
    assert zero["all_zero"] is True
    assert zero["non_decreasing"] is True
    assert zero["strictly_increasing"] is False
    assert set(zero["total_by_step"]) == {"0"}


def test_tool_answers_and_routes():
    for phrase in ("nowmoment v4", "run the nowmoment v4 parts",
                   "run the nowmoment v4 study"):
        assert phrase_tool(phrase) == "tool nowmoment v4"
    assert phrase_tool("run the nowmoment v4 network") == (
        "tool nowmoment v4 network")
    assert phrase_tool("run the nowmoment v4 rollback") == (
        "tool nowmoment v4 rollback")
    assert phrase_tool("run the zero-storage rollback") == (
        "tool nowmoment v4 rollback")
    got = run_tool("tool nowmoment v4")
    assert got.ok, got.text
    assert "6/6" in got.text and "181" in got.text and "100" in got.text
    assert got.figures["marks met"] == "6/6"
    assert got.figures["rollback_emitted"] == 70
    network = run_tool("tool nowmoment v4 network")
    assert network.ok and "strictly increasing" in network.text
    assert network.figures["non_decreasing"] is True
    rollback = run_tool("tool nowmoment v4 rollback")
    assert rollback.ok and "audit" in rollback.text
    assert rollback.figures["audit_matches"] is True
    refused = run_tool("tool nowmoment v4 extra")
    assert not refused.ok and "refused" in refused.text
    assert tool_named("nowmoment v4") is not None


def test_exact_and_supplied_item_unchanged():
    assert exactness.module_float_sites(Path(parts.__file__)) == {}
    assert not exactness.module_certain_float_divisions(Path(parts.__file__))
    source = constants.source_material_item("HISTORY_RECORDED_NOW_V4_STUDY.md")
    before = source.read_bytes()
    parts.v4_parts_report()
    assert source.read_bytes() == before
    assert "v4 CANNOT claim" in before.decode("utf-8")
