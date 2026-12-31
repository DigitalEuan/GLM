"""Tests for the quoted guard of the remaining answer measurements (Phase 553).

*Created 31 December 2026 (Phase 553).*
"""
from __future__ import annotations

from pathlib import Path

from glm_universal import quoted_measurements as qm
from glm_universal.reasoning import exactness
from glm_universal.runtime import quoted_guard as qg

_REPORT = None


def _report():
    global _REPORT
    if _REPORT is None:
        _REPORT = qg.quoted_guard_report()
    return _REPORT


def test_the_four_measurements_are_present_and_fresh():
    report = _report()
    assert report["measurements"] == [
        "query_escalation", "lattice_frozen_path", "budget_guard_frozen",
        "ties_ladder_frozen"]
    for name in report["measurements"]:
        assert report["states"][name] in ("fresh", "current"), name
    assert report["checks"]["fresh_ok"] is True


def test_each_guard_covers_the_pattern_and_excludes_downstream():
    report = _report()
    assert report["stores"]["non_answer"] > 0
    for name in report["measurements"]:
        row = report["guards"][name]
        assert row["stores"] > 0, name
        assert row["own_excluded"] is True, name
        assert row["downstream_excluded"] is True, name
        assert row["covers_non_answer"] is True, name
        assert "reasoning/_data/evidence_model_study.json" not in \
            qm.store_digest(_mod(name).DATA_PATH)
        assert "reasoning/_data/evidence_in_use_study.json" not in \
            qm.store_digest(_mod(name).DATA_PATH)
        assert "reasoning/_data/machine_reading_baseline.json" not in \
            qm.store_digest(_mod(name).DATA_PATH)
    assert report["checks"]["pattern_ok"] is True


def _mod(name):
    return qg._module(name)


def test_the_guards_are_ordered_so_no_two_quote_each_other():
    report = _report()
    expected = {
        "query_escalation": [],
        "lattice_frozen_path": ["reasoning/_data/query_escalation.json"],
        "budget_guard_frozen": [
            "reasoning/_data/query_escalation.json",
            "reasoning/_data/lattice_frozen_path.json"],
        "ties_ladder_frozen": [
            "reasoning/_data/query_escalation.json",
            "reasoning/_data/lattice_frozen_path.json",
            "reasoning/_data/budget_guard_frozen.json"],
    }
    for name in report["measurements"]:
        row = report["guards"][name]
        assert row["earlier_answer_records"] == expected[name], name
        assert row["later_answer_records"], name
        stores = qm.store_digest(_mod(name).DATA_PATH)
        for rec in row["later_answer_records"]:
            assert rec not in stores, (name, rec)
    assert report["checks"]["ordered_ok"] is True


def test_a_quoted_store_write_makes_all_four_stale_and_removal_fresh():
    report = _report()
    assert report["probe"]["stale_when_present"] is True
    assert report["probe"]["fresh_when_removed"] is True
    assert report["checks"]["probe_ok"] is True
    root = Path(qm.__file__).resolve().parent
    for name in qg._SOURCES:
        assert exactness.module_float_sites(root / name) == {}, name
        assert not exactness.module_certain_float_divisions(root / name), name
    assert report["checks"]["exact_path_ok"] is True
    assert report["marks"] == {
        "marks": 4, "met": 4,
        "met_names": ["P1", "P2", "P3", "P4"], "missed": [],
    }
    for name, statement, held in qg.marks(report):
        assert statement == dict(qg.MARKS)[name]
        assert held is True
