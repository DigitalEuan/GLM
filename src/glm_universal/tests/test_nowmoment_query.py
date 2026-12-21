"""Tests for the Phase 1 query-loop study of HISTORY_RECORDED_NOW_V4_STUDY.

The audit reads the remaining figures of the item's six rows against the
package's exact arithmetic and runs the Construction Ladder query loop over
the 142 declared carriers, with the nonsense control the study record says is
missing.  The marks Q1-Q8 are declared in ``NOWMOMENT_QUERY_STUDY`` section 3
before the module exists.

*Created 21 December 2026 (Phase 435).*
"""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from pathlib import Path

import pytest

from glm_universal.reasoning import exactness
from glm_universal.reasoning import idle_parts as ip
from glm_universal.reasoning import nowmoment_query as NQ
from glm_universal.reasoning import ladder_escalation as LE
from glm_universal.runtime.toolbox import phrase_tool, run_tool, tool_named
from glm_universal.substrate import golay_decode


@pytest.fixture(scope="module")
def report():
    return NQ.report()


def test_marks_declared_before_the_figures(report):
    assert [name for name, _ in NQ.MARKS] == [
        "Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7", "Q8"]
    assert report["marks"] == {"marks": 8, "met": 2,
                               "missed": ["Q1", "Q2", "Q3", "Q4", "Q5", "Q6"]}
    got = NQ.marks(report)
    assert [name for name, _, _ in got] == [
        "Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7", "Q8"]
    assert dict((name, held) for name, _, held in got) == {
        "Q1": False, "Q2": False, "Q3": False, "Q4": False,
        "Q5": False, "Q6": False, "Q7": True, "Q8": True}
    for name, statement, _held in got:
        assert statement == dict(NQ.MARKS)[name]


def test_six_rows_read_against_the_item_rule(report):
    rows = report["rows"]
    audit = rows["audit"]
    assert audit["queries"] == 6
    assert audit["the item's rate"] == "6/6"
    assert audit["resolved at Z"] == 3
    assert audit["resolved at D"] == 2
    assert audit["resolved at C"] == 1
    assert audit["resolved at A"] == 0 and audit["resolved at B"] == 0
    assert audit["consistent with the rule"] == 1
    assert audit["impossible under the rule"] == 3
    assert audit["unquantified rung"] == 2
    assert audit["the rule's own rate"] == "1/6"
    assert [row["rung"] for row in rows["rows"]] == ["D", "Z", "Z", "Z", "C", "D"]
    assert [row["state"] for row in rows["rows"]] == [
        "4928643813/536870912", "5539696561/536870912",
        "6249871159/536870912", "6498408105/536870912",
        "7436554593/536870912", "5872732273/536870912"]


def test_accumulator_states_lie_outside_the_unit_interval(report):
    acc = report["rows"]["accumulator"]
    rows = report["rows"]["rows"]
    assert acc["stated_denominator"] == 536870912 == 2 ** 29
    assert acc["denominator_bits"] == 29
    assert acc["all_share_denominator"] is True
    assert acc["in_unit_interval"] == 0
    assert acc["above_one"] == 6
    assert acc["distinct_fractional_parts"] == 6
    for row in rows:
        state = Fraction(row["state"])
        assert state.denominator == 536870912
        assert state > 1
        assert row["in_unit_interval"] is False
        assert Fraction(row["exceeds_one_by"]) == state - 1
        assert Fraction(row["fractional_part"]) == state - int(state)
    assert len({row["fractional_part"] for row in rows}) == 6


def test_tax_column_is_not_reproduced_from_declared_carriers(report):
    tax = report["rows"]["tax"]
    assert tax["carriers"] == 142
    assert tax["integer_tax"] == 2
    assert tax["integer_tax_values"] == [0, 0]
    assert sorted(tax["integer_tax_names"]) == [
        "mathematics:golay_codeword_0", "mathematics:hexacode_word_0"]
    assert tax["integer_tax_at_least_1"] == 0
    assert tax["carriers_with_tax_at_least_1"] == 135
    assert tax["item_tax_matches"] == 0
    assert tax["reproduced"] == 0
    assert tax["item_supplies_carrier_or_scale"] is False
    assert tax["max_tax_numerator_digits"] >= 60
    assert [row["tax"] for row in report["rows"]["rows"]] == [
        2575340270, 2916369249, 3570350724, 3715599857, 4551007043, 3215413503]


def test_hex_word_decode_is_ambiguous_and_zero_mask_is_a_control():
    word = 0xBB67AE
    assert bin(word).count("1") == 16
    dec = golay_decode.decode_complete(word)
    assert dec.weight == 4
    assert dec.status == "ambiguous"
    assert len(dec.candidates) == 6
    assert dec.corrected is None
    zero = golay_decode.decode_complete(0)
    assert zero.status == "codeword" and len(zero.candidates) == 1
    assert zero.corrected == 0


def test_clean_carrier_loop_names_each_carrier_itself(report):
    clean = report["clean"]
    assert clean["carriers"] == 142 == len(LE.sample_carriers())
    assert clean["resolved"] == 125
    assert clean["by_rung"] == {"Z": 125}
    assert clean["named_self"] == 125
    assert clean["wrong"] == 0
    assert clean["refused"] == 17
    assert "physics:absorptance" in clean["refused_names"]
    assert "mathematics:golay_codeword_0" in clean["refused_names"]
    assert clean["resolved"] + clean["refused"] == clean["carriers"]


def test_six_questions_through_the_declared_map(report):
    q = report["questions"]
    assert q["questions"] == 6
    assert q["resolved"] == 1
    assert q["refused"] == 2
    assert q["no_unique_subject"] == 1
    assert q["no_carrier"] == 2
    assert q["resolved_rate"] == "1/6"
    items = q["items"]
    assert [item["kind"] for item in items] == [
        "ambiguous", "carrier", "no_carrier", "carrier", "no_carrier", "carrier"]
    assert items[0]["named_carriers"] == [
        "physics:velocity", "lexicon:velocity"]
    assert items[0]["verdict"] == "no unique carrier"
    silicon = items[1]
    assert silicon["verdict"] == "resolved"
    assert silicon["rung"] == "Z" and silicon["named"] == "chemistry:Si"
    assert silicon["trace"] == [
        {"rung": "Z", "ambiguity": 1, "cell": "singleton",
         "named": "chemistry:Si"}]
    assert silicon["now"]["coset_weight"] == 1
    assert silicon["now"]["tax"] == "714155831670156941469307/1677721600000000"
    hex_item = items[3]
    assert hex_item["verdict"] == "refused" and hex_item["named"] is None
    assert [(e["rung"], e["ambiguity"], e["cell"])
            for e in hex_item["trace"]] == [
        ("Z", 0, "empty"), ("D", 0, "empty"), ("A", 14, "shared"),
        ("C", 0, "empty"), ("B", 14, "shared")]
    hole = items[5]
    assert hole["verdict"] == "refused"
    assert [(e["rung"], e["ambiguity"]) for e in hole["trace"]] == [
        ("Z", 0), ("D", 0), ("A", 14), ("C", 13), ("B", 14)]


def test_nonsense_control_refuses_at_the_door_and_reads_the_carrier(report):
    nonsense = report["nonsense"]
    assert nonsense["strings"] == 6
    assert nonsense["maps_to_no_carrier"] == 6
    assert nonsense["entered_loop"] == 0
    assert nonsense["pair_count"] == 18
    assert nonsense["identical"] == 18
    assert nonsense["all_identical"] is True
    assert nonsense["refused_where_real_resolved"] == 0
    assert nonsense["carriers_paired"] == [
        "Retrieve the silicon atom",
        "Find the nearest codeword to 0xBB67AE",
        "Resolve the deep hole superposition"]
    for entry in nonsense["maps"]:
        assert entry["kind"] == "no_carrier"
    silicon_pairs = [pair for pair in nonsense["pairs"]
                     if pair["question"] == "Retrieve the silicon atom"]
    assert len(silicon_pairs) == 6
    for pair in silicon_pairs:
        assert pair["identical"] is True
        assert pair["resolved"] is True and pair["rung"] == "Z"
        assert pair["named"] == "chemistry:Si"


def test_carrier_helpers_controls_and_refusals():
    parsed = NQ.parse_carrier("chemistry:Si")
    assert parsed["kind"] == "register" and parsed["label"] == "chemistry:Si"
    hexed = NQ.parse_carrier("hex 0xBB67AE")
    assert hexed["kind"] == "hex" and hexed["label"] == "hex 0xBB67AE"
    assert sum(hexed["carrier"]) == 16
    listed = NQ.parse_carrier(",".join(["1"] * 24))
    assert listed["kind"] == "coordinates" and len(listed["carrier"]) == 24
    with pytest.raises(ValueError, match="six hex digits"):
        NQ.parse_carrier("hex 0xBB67A")
    with pytest.raises(ValueError, match="unknown register carrier"):
        NQ.parse_carrier("chemistry:Unobtainium")
    with pytest.raises(ValueError, match="24 coordinates"):
        NQ.parse_carrier("1,2,3")
    with pytest.raises(ValueError, match="integer or a fraction"):
        NQ.parse_carrier(",".join(["zero"] * 24))
    with pytest.raises(ValueError, match="24 coordinates"):
        NQ.resolve_carrier((1, 2, 3))
    # shared cell: two identical declared carriers never resolve
    silicon = NQ.parse_carrier("chemistry:Si")["carrier"]
    shared = (("a", "one", silicon), ("b", "two", silicon))
    got = NQ.resolve_carrier(silicon, carriers=shared)
    assert got["resolved"] is False
    assert all(entry["ambiguity"] == 2 and entry["cell"] == "shared"
               for entry in got["trace"])
    # empty cell: a carrier far from a lone declared carrier names nothing
    lone = (("x", "y", (Fraction(0),) * 24),)
    far = (Fraction(30),) * 24
    got_far = NQ.resolve_carrier(far, carriers=lone)
    assert got_far["resolved"] is False
    assert all(entry["named"] is None for entry in got_far["trace"])
    # every nonsense string names no declared subject
    for text in NQ.NONSENSE:
        assert NQ.declared_subject(text)["kind"] == "no_carrier"


def test_report_is_exact_unchanged_and_tool_answers_marks_first(report):
    path = NQ.item_path()
    before = hashlib.sha256(path.read_bytes()).hexdigest()
    assert before == report["item_file"]["sha256"]
    assert report["item_file"] == {
        "path": "source_material/ToDo/HISTORY_RECORDED_NOW_V4_STUDY.md",
        "bytes": 22972,
        "sha256": "00ab65199b0bdd185dc1109de9069dd004f8503e7b352a8dd778ac997f1219de"}
    assert exactness.module_float_sites(Path(NQ.__file__)) == {}
    assert exactness.module_certain_float_divisions(Path(NQ.__file__)) == ()
    assert report["static"]["imports_supplied"] is False
    assert report["static"]["inexact_imports"] == []
    assert report["refusals"] == {
        "held_checks_run": False,
        "stored_measurement_not_retaken": True,
        "lean_verified": False}
    assert hashlib.sha256(path.read_bytes()).hexdigest() == before
    assert len(json.dumps(report, default=str)) > 500
    tool = tool_named("nowmoment query")
    assert tool is not None
    assert tool.module == "reasoning.nowmoment_query"
    assert Path(tool.study).exists()
    got = run_tool("tool nowmoment query")
    assert got.ok, got.text
    assert got.text.startswith(
        "nowmoment query: marks 2/8 met, missed Q1, Q2, Q3, Q4, Q5, Q6")
    assert "Phase 1 loop answer" in got.text
    assert "nonsense control: 6 of 6" in got.text
    carrier = run_tool("tool nowmoment query chemistry:Si")
    assert carrier.ok, carrier.text
    assert "resolves at Z naming chemistry:Si" in carrier.text
    assert "coset weight 1" in carrier.text
    refused = run_tool("tool nowmoment query nonsense")
    assert refused.ok is True
    assert "nonsense control" in refused.text
    bad = run_tool("tool nowmoment query hex 0xZZZZZZ")
    assert bad.ok is False and "refused" in bad.text


def test_english_routes_and_idle_parts():
    assert phrase_tool("show the nowmoment query loop") == "tool nowmoment query"
    assert phrase_tool("does the nowmoment query work") == "tool nowmoment query"
    assert phrase_tool("does the nowmoment query refuse a nonsense string") == \
        "tool nowmoment query nonsense"
    assert phrase_tool("resolve the nowmoment query carrier chemistry:Si") == \
        "tool nowmoment query chemistry:Si"
    assert "nowmoment query" not in ip.report()["idle_tools"]
