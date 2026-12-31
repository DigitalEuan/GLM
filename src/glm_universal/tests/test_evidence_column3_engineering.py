"""Tests for the engineering surface's column 3 (Phase 552).

*Created 31 December 2026 (Phase 552).*
"""
from __future__ import annotations

from pathlib import Path

from glm_universal.reasoning import exactness
from glm_universal.runtime import evidence as evm
from glm_universal.runtime import evidence_column3_engineering as ec

_REPORT = None


def _report():
    global _REPORT
    if _REPORT is None:
        _REPORT = ec.engineering_column3_report()
    return _REPORT


def test_engineering_payloads_carry_column2_and_column3():
    report = _report()
    for name, _ in ec.QUESTIONS:
        row = report["carries"][name]
        assert row["surface"] == "engineering", name
        assert row["kind"].startswith("engineering-"), name
        assert row["answered"] is True, name
        assert row["column2"] is True, name
        assert row["script_chars"] > 0, name
    assert report["checks"]["carries_ok"] is True


def test_plain_results_are_checkable_and_answers_do_not_move():
    report = _report()
    for name, _ in ec.QUESTIONS:
        row = report["plain"][name]
        assert row["status"] == "answered", name
        assert row["boundary"] == "checkable", name
        assert row["replayed"] is None, name
    refused = report["plain"]["refused"]
    assert refused["status"] == "refused"
    assert refused["boundary"] == "refused"
    assert refused["replayed"] is None
    assert report["checks"]["plain_ok"] is True


def test_replayed_results_verify_and_certify():
    report = _report()
    for name, _ in ec.QUESTIONS:
        row = report["replays"][name]
        assert row["replayed"] is True, name
        assert row["boundary"] == "certified", name
        assert row["answer"] == report["plain"][name]["answer"], name
    assert report["checks"]["replays_ok"] is True


def test_mutant_fails_old_check_holds_and_exact_path():
    report = _report()
    assert report["mutant"]["engineering_mutated_verdict"] is False
    assert report["mutant"]["broken_script_verdict"] is False
    root = Path(evm.__file__).resolve().parent.parent
    for name in ec._SOURCES:
        assert exactness.module_float_sites(root / name) == {}, name
        assert not exactness.module_certain_float_divisions(root / name), name
    assert report["checks"]["exact_path_ok"] is True
    assert report["marks"] == {
        "marks": 4, "met": 4,
        "met_names": ["G1", "G2", "G3", "G4"], "missed": [],
    }
    for name, statement, held in ec.marks(report):
        assert statement == dict(ec.MARKS)[name]
        assert held is True
