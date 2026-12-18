"""Tests for the P7 split of ``GLM_IMPROVEMENT_ROADMAP`` (D-010).

*Created 18 December 2026 (Phase 336). Last altered 18 December 2026 (Phase
337 review): check the default tool pairs-first output and the real marks.*
"""

from __future__ import annotations

from pathlib import Path

from glm_universal import constants
from glm_universal.data_objects import elements as el
from glm_universal.reasoning import element_completion as ecp
from glm_universal.reasoning import exactness
from glm_universal.reasoning import sparse_chemistry_p7 as p7
from glm_universal.runtime.toolbox import phrase_tool, run_tool, tool_named


def test_the_exact_210_pairs_come_first_and_have_the_stated_counts():
    report = p7.p7_report()
    assert next(iter(report)) == "unresolved_pairs"
    assert report["checks"]["pairs_first_ok"] is True
    pairs = report["unresolved_pairs"]
    assert isinstance(pairs, tuple)
    assert len(pairs) == p7.UNRESOLVED_COUNT == 210
    assert len(set(pairs)) == 210
    assert report["unresolved_counts"] == p7.UNRESOLVED_COUNTS == {
        "inputs_absent": 100, "no_admitted_rule": 97, "not_derivable": 13,
    }
    assert [cell["symbol"] for cell in report["unresolved"]] == [
        symbol for symbol, _ in pairs]
    assert [cell["field"] for cell in report["unresolved"]] == [
        field for _, field in pairs]


def test_all_210_are_empty_in_the_register_and_unresolved_now():
    report = p7.p7_report()
    register = {e.symbol: e for e in el.load_element_register()}
    live = set(report["current_unresolved_pairs"])
    for symbol, field in report["unresolved_pairs"]:
        assert getattr(register[symbol], field, None) is None
        assert (symbol, field) in live
        for cell in ecp.completed_table():
            if (cell.symbol, cell.field) == (symbol, field):
                assert cell.provenance == ""
                assert cell.value is None
                break
    assert report["checks"]["holds"] is True


def test_live_reconciliation_keeps_the_210_plus_98_nested_demotions():
    report = p7.p7_report()
    recount = report["recount"]
    assert recount["measured"] == 1257
    assert recount["estimated"] == 87
    assert recount["filled"] == 1344
    assert recount["empty"] == 308
    assert recount["p7_count"] == 210
    assert recount["nested_demoted_count"] == 98
    assert recount["current_unresolved_count"] == 308
    assert report["nested_demoted_counts"] == {
        "covalent_radius_pm": 75, "electron_affinity_eV": 23,
    }
    assert report["current_unresolved_counts"] == {
        "inputs_absent": 62, "no_admitted_rule": 233, "not_derivable": 13,
    }
    p7_pairs = set(report["unresolved_pairs"])
    demoted_pairs = set(report["nested_demoted_pairs"])
    live_pairs = set(report["current_unresolved_pairs"])
    assert live_pairs == p7_pairs | demoted_pairs
    assert not (p7_pairs & demoted_pairs)


def test_p7_is_deferred_low_priority_and_does_not_block_absorption():
    report = p7.p7_report()
    assert report["status"] == "deferred"
    assert report["priority"] == "low"
    assert "sources" in report["waits_on"]
    assert report["blocks_roadmap_absorption"] is False
    assert report["checks"]["tool_wired"] is True
    assert report["checks"]["exact_path_ok"] is True
    counts = p7.marks_report(report)
    assert counts == {"marks": 6, "met": 6, "missed": []}
    for name, statement, held in p7.marks(report):
        assert statement == dict(p7.MARKS)[name]
        assert held is True


def test_tool_answers_with_the_pairs_first_and_routes():
    for phrase in ("chemistry p7", "sparse chemistry p7",
                   "run the sparse chemistry p7 split",
                   "show the sparse chemistry p7 split"):
        assert phrase_tool(phrase) == "tool chemistry p7"
    for phrase in ("list the 210 unresolved chemistry cells",
                   "show the 210 unresolved chemistry pairs"):
        assert phrase_tool(phrase) == "tool chemistry p7 pairs"
    got = run_tool("tool chemistry p7")
    assert got.ok, got.text
    got_lines = got.text.splitlines()
    assert got_lines[0] == (
        "the 210 unresolved chemistry (element, property) pairs:")
    pair_lines = got_lines[1:211]
    assert len(pair_lines) == 210
    assert all(line.startswith("- ") for line in pair_lines)
    first = p7.unresolved_cells()[0]
    assert pair_lines[0] == (
        f"- {first['symbol']} {first['field']} ({first['disposition']})")
    assert sum(1 for line in got_lines if line.startswith("- ")) == 210
    assert "sparse chemistry P7 split" in got_lines[212]
    assert "308 empty" in got.text and "Marks 6/6 met" in got.text
    assert got.figures["p7 pairs"] == 210
    assert got.figures["current unresolved"] == 308
    assert got.figures["marks met"] == "6/6"
    listed = run_tool("tool chemistry p7 pairs")
    assert listed.ok
    assert listed.text == "\n".join(got_lines[:211])
    assert tool_named("chemistry p7") is not None


def test_exact_integer_path_and_supplied_roadmap_unchanged():
    assert exactness.module_float_sites(Path(p7.__file__)) == {}
    assert not exactness.module_certain_float_divisions(Path(p7.__file__))
    source = constants.source_material_item("GLM_IMPROVEMENT_ROADMAP.md")
    before = source.read_bytes()
    p7.p7_report()
    assert source.read_bytes() == before
