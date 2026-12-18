"""Tests for the guard read in the units of its decision (Phase 356).

*Created 18 December 2026 (Phase 356).*
"""
from __future__ import annotations

from collections import Counter
from pathlib import Path

from glm_universal.knowledge import guard_units as gu
from glm_universal.knowledge import guard_units_tasks as tw
from glm_universal.knowledge import model as mdl
from glm_universal.knowledge import source_tiers as stt
from glm_universal.reasoning import exactness


def test_control_corpus_meets_declared_counts_and_answers():
    control = gu._control_report()
    assert control["checks"] == {
        "slices_ok": True, "counts_ok": True, "answers_ok": True,
        "differs_ok": True,
    }
    assert control["documents"] == {
        "written": len(tw.WRITTEN_SENTENCES),
        "supplied": len(tw.SUPPLIED_SENTENCES),
    }
    for new in tw.NEW:
        assert sorted(control["different_from"][new]) == sorted(tw.REFERENCE)


def test_row_answers_follow_the_declared_counts():
    for i, ctx in enumerate(tw.CONTEXTS):
        r_dec, s_dec = tw.COUNTS[ctx]
        r_row = Counter(r_dec)
        s_row = Counter(s_dec)
        w_row = r_row + s_row
        for reading in tw.READINGS:
            got = gu.row_answer(reading, w_row, r_row, s_row)
            assert got == tw.CONTROL[reading][i], (ctx, reading)


def test_reference_readings_match_the_stored_policy_machine():
    written_docs, supplied_docs = gu._control_documents()
    models = {
        "written": mdl.train(written_docs, with_window=False),
        "supplied": mdl.train(supplied_docs, with_window=False),
        "whole": mdl.train(written_docs + supplied_docs, with_window=False),
    }
    sentences = [("amber", "boat", "sits"), ("gold", "hill", "jumps")]
    got = gu.guarded_scores_units(models, sentences)
    ref = stt.guarded_scores(models, sentences)
    for policy in tw.REFERENCE:
        assert got[policy] == ref[policy], policy


def test_report_on_control_knowledge_declares_marks_and_no_float_site():
    written_docs, supplied_docs = gu._control_documents()
    whole = mdl.build(written_docs + supplied_docs,
                      digest="control-guard-units-whole")
    report = gu.guard_units_report(knowledge=whole)
    met = set(report["marks"]["met_names"])
    assert {"G1", "G4", "G5"} <= met
    assert report["checks"]["stored_measurements_unchanged"] is True
    assert report["checks"]["exact_path_ok"] is True
    positions = report["reading"]["positions"]
    assert ("G2" in met) == (positions > 0)
    if positions == 0:
        assert "G3" not in met
    rows = report["reading"]["readings"]
    assert sorted(rows) == sorted(tw.READINGS)
    for row in rows.values():
        assert 0 <= row["answered"] <= report["reading"]["positions"]
        assert row["right"] <= row["answered"]
    root = Path(gu.__file__).resolve().parent.parent
    for name in gu._SOURCES:
        assert exactness.module_float_sites(root / name) == {}, name
        assert not exactness.module_certain_float_divisions(root / name), name
