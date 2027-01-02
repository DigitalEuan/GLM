"""Tests for column 3 of the frames, reverse and Python surfaces (Phase 551).

*Created 31 December 2026 (Phase 551).*
"""
from __future__ import annotations

from pathlib import Path

from glm_universal.runtime import evidence as evm
from glm_universal.runtime import evidence_column3 as ec
from glm_universal.runtime import router
from glm_universal.runtime.session import GeometricSession

_REPORT = None


def _report():
    global _REPORT
    if _REPORT is None:
        _REPORT = ec.column3_report()
    return _REPORT


def test_three_surfaces_carry_their_column3_script():
    report = _report()
    for name in ec.SURFACES:
        row = report["carries"][name]
        assert row["surface"] == name and row["answered"] is True, name
        assert row["column2"] is True, name
        assert row["script_chars"] > 0, name
    assert report["checks"]["carries_ok"] is True


def test_plain_results_are_checkable_and_answers_do_not_move():
    report = _report()
    for name in ec.SURFACES:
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
    for name in ec.SURFACES:
        row = report["replays"][name]
        assert row["replayed"] is True, name
        assert row["boundary"] == "certified", name
        assert row["answer"] == report["plain"][name]["answer"], name
    assert report["checks"]["replays_ok"] is True


def test_mutant_fails_old_check_holds_and_exact_path():
    report = _report()
    assert report["mutant"]["python_mutated_verdict"] is False
    assert report["mutant"]["broken_script_verdict"] is False
    session = GeometricSession()
    routed = router.route(session, ec.PYTHON_QUESTION)
    r = evm.from_routed(ec.PYTHON_QUESTION, routed, replay=True)
    assert r.replayed is True and r.boundary == "certified"
    assert len(evm.FIELDS) == 11
    root = Path(evm.__file__).resolve().parent
    for name in ec._SOURCES:
        from glm_universal.reasoning import exactness
        assert exactness.module_float_sites(root / name) == {}, name
        assert not exactness.module_certain_float_divisions(root / name), name
    assert report["checks"]["mutant_old_exact_ok"] is True
    assert report["marks"] == {
        "marks": 4, "met": 4,
        "met_names": ["C1", "C2", "C3", "C4"], "missed": [],
    }
    for name, statement, held in ec.marks(report):
        assert statement == dict(ec.MARKS)[name]
        assert held is True
