"""Tests for the Phase 2 escalation audit of HISTORY_RECORDED_NOW_V4_STUDY.

The audit reads the canonical ``octad_pair_hole`` against the package's exact
32D Barnes-Wall and 48D ternary lattices: the deep-hole tie, the binary QR(47)
code, the ternary Pless C(23) code, the extremal N2 minimum 6, and the missing
lift map.  The marks E1-E6 are declared in ``NOWMOMENT_ESCALATION_STUDY`` §3
before the module exists.

*Created 20 December 2026 (Phase 413).*
"""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from pathlib import Path

import pytest

from glm_universal.reasoning import exactness
from glm_universal.reasoning import idle_parts as ip
from glm_universal.reasoning import nowmoment_escalation as E
from glm_universal.runtime.toolbox import phrase_tool, run_tool, tool_named


def test_marks_declared_before_the_figures():
    report = E.report()
    assert [name for name, _ in E.MARKS] == ["E1", "E2", "E3", "E4", "E5", "E6"]
    assert report["marks"] == {"marks": 6, "met": 3,
                               "missed": ["E3", "E4", "E6"]}
    got = E.marks(report)
    assert [name for name, _, _ in got] == ["E1", "E2", "E3", "E4", "E5", "E6"]
    assert dict((name, held) for name, _, held in got) == {
        "E1": True, "E2": True, "E3": False,
        "E4": False, "E5": True, "E6": False}
    for name, statement, held in got:
        assert statement == dict(E.MARKS)[name]


def test_hole_is_the_canonical_equidistant_midpoint():
    hole = E.hole_report()
    assert hole["construction"] == "midpoint of two orthogonal octads of a MOG trio"
    assert hole["left_in_leech"] is True and hole["right_in_leech"] is True
    assert hole["left_weight"] == 8 and hole["right_weight"] == 8
    assert hole["center_weight"] == 16
    assert hole["distance_left_raw"] == "16"
    assert hole["distance_right_raw"] == "16"
    assert hole["separation_raw"] == "64"
    assert hole["tie_24"] == "tie"
    assert hole["opening_center"] == [1, 1, 1, 1, 1, 1, 1, 1, 0, 1]
    assert hole["opening_left"] == [2, 2, 2, 0, 2, 2, 2, 0, 0, 0]
    assert hole["opening_right"] == [0, 0, 0, 2, 0, 0, 0, 2, 0, 2]
    assert hole["matches_item_opening"] is True
    assert set(hole["left_support"]).isdisjoint(hole["right_support"])


def test_zero_padded_carrier_refused_in_32d_with_a_known_control():
    bw = E.barnes_wall_report()
    assert bw["padded_length"] == 32
    assert bw["center_padded_address_is_none"] is True
    assert bw["center_padded_in_lattice"] is False
    assert bw["coarse_ok"] is False
    assert "coarse" in bw["center_padded_first_failure"]
    assert bw["known_point_accepted"] is True
    assert bw["zero_padded_left_accepted"] is False
    assert bw["zero_padded_right_accepted"] is False


def test_48d_code_facts_and_the_item_claim():
    codes = E.code_report()
    binary = codes["binary"]
    assert binary["field"] == "binary"
    assert "QR(47)" in binary["name"]
    assert (binary["length"], binary["dimension"]) == (48, 24)
    assert binary["self_dual"] is True and binary["doubly_even"] is True
    assert binary["minimum_weight"] == 12
    assert binary["construction_a_minimum"] == 2
    ternary = codes["ternary"]
    assert ternary["field"] == "ternary"
    assert ternary["name"] == "Pless symmetry code C(23)"
    assert (ternary["length"], ternary["dimension"]) == (48, 24)
    assert ternary["self_dual"] is True
    assert ternary["both_halves_information_sets"] is True
    assert ternary["all_weights_divisible_by_3"] is True
    assert ternary["minimum_weight"] == 15
    assert ternary["minimum_weight_enumerator"] == 15
    assert ternary["construction_a_minimum"] == "3"
    assert codes["item_claim_matches"] is False
    assert codes["corrected_binary_statement"] is True
    assert codes["corrected_ternary_statement"] is True
    assert codes["even_sublattice_minimum"] == "6"
    assert codes["N1_minimum"] == "4"
    assert codes["N2_minimum"] == "6"
    assert codes["N2_extremal"] is True
    assert codes["A_48"] == 96
    census = codes["full_weight_census"]
    assert census["total"] == 96
    assert census["even_number_of_twos"] == 96
    assert census["odd_number_of_twos"] == 0
    assert census["cross_check_A_48"] == 96


def test_zero_padding_does_not_map_into_codes_or_break_the_tie():
    mapping = E.mapping_report()
    assert mapping["item_supplies_map"] is False
    assert mapping["binary_qr47_membership"] == {
        "center": False, "left": False, "right": False}
    assert mapping["binary_padded_weights"] == {
        "center": 16, "left": 8, "right": 8}
    assert mapping["ternary_c23_membership"] == {
        "center": False, "left": False, "right": False}
    assert mapping["ternary_padded_weights"] == {
        "center": 16, "left": 8, "right": 8}
    assert mapping["right_zero_nonzero_vectors_outside"] is True
    assert mapping["left_zero_nonzero_vectors_outside"] is True
    assert mapping["distance_left_48"] == "16"
    assert mapping["distance_right_48"] == "16"
    assert mapping["tie_48"] == "tie"
    assert mapping["tie_preserved"] is True
    assert mapping["tie_broken_by_lift"] is False


def test_controls_and_three_refused_perturbations():
    assert E.code_fact_matches("ternary", "QR(47)", 12) is False
    assert E.code_fact_matches("binary", "QR(47)", 12) is True
    assert E.code_fact_matches("ternary", "Pless symmetry code C(23)", 15) is True
    assert E.code_fact_matches("binary", "QR(47)", 15) is False
    assert E.code_fact_matches("ternary", "Pless symmetry code C(23)", 12) is False
    assert E.tie_state(Fraction(16), Fraction(16)) == "tie"
    assert E.tie_state(Fraction(16), Fraction(17)) == "broken"
    assert E.distance2_raw((1, 1), (0, 0)) == Fraction(2)


def test_membership_helpers_accept_code_and_refuse_bad_inputs():
    assert E.in_binary_qr47(0) is True
    assert E.in_ternary_c23(tuple([0] * 48)) is True
    assert E.in_binary_qr47(1) is False
    assert E.in_ternary_c23((1,) + tuple([0] * 47)) is False
    with pytest.raises(ValueError, match="48-bit"):
        E.in_binary_qr47(-1)
    with pytest.raises(ValueError, match="48-bit"):
        E.in_binary_qr47(1 << 48)
    with pytest.raises(ValueError, match="48 coordinates"):
        E.in_ternary_c23((1,) * 47)
    with pytest.raises(ValueError, match="not integral"):
        E.in_ternary_c23((Fraction(1, 2),) + tuple([0] * 47))
    with pytest.raises(ValueError, match="equal length"):
        E.distance2_raw((1,), (1, 2))


def test_report_is_exact_json_serialisable_and_item_is_unchanged():
    path = E.item_path()
    before = hashlib.sha256(path.read_bytes()).hexdigest()
    report = E.report()
    after = hashlib.sha256(path.read_bytes()).hexdigest()
    assert before == after
    assert report["item_file"] == {
        "path": "source_material/ToDo/HISTORY_RECORDED_NOW_V4_STUDY.md",
        "bytes": 22972,
        "sha256": "00ab65199b0bdd185dc1109de9069dd004f8503e7b352a8dd778ac997f1219de"}
    assert exactness.module_float_sites(Path(E.__file__)) == {}
    assert len(json.dumps(report)) > 500


def test_tool_answers_marks_first_and_sections():
    assert tool_named("nowmoment escalation") is not None
    tool = tool_named("nowmoment escalation")
    assert tool.module == "reasoning.nowmoment_escalation"
    assert Path(tool.study).exists()
    got = run_tool("tool nowmoment escalation")
    assert got.ok, got.text
    assert got.text.startswith(
        "nowmoment escalation: marks 3/6 met, missed E3, E4, E6")
    assert "Phase 2 answer" in got.text
    assert "QR(47) is binary" in got.text
    got32 = run_tool("tool nowmoment escalation 32d")
    assert got32.ok and "32D Barnes-Wall" in got32.text
    got48 = run_tool("tool nowmoment escalation 48d")
    assert got48.ok and "Pless symmetry code C(23)" in got48.text
    gotclaim = run_tool("tool nowmoment escalation claim")
    assert gotclaim.ok and "tie broken by a lift False" in gotclaim.text
    refused = run_tool("tool nowmoment escalation nonsense")
    assert refused.ok is False and "refused" in refused.text


def test_english_routes_and_idle_parts():
    assert phrase_tool("show the nowmoment escalation") == "tool nowmoment escalation"
    assert phrase_tool("does the 48d lattice break the deep hole tie") == \
        "tool nowmoment escalation"
    assert phrase_tool("what are the 32d and 48d lattices") == \
        "tool nowmoment escalation"
    assert "nowmoment escalation" not in ip.report()["idle_tools"]
