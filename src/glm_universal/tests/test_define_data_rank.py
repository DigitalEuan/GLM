"""Tests for ``define``'s data-file rule (Phase 353).

*Created 18 December 2026 (Phase 353).*
"""
from __future__ import annotations

from pathlib import Path

from glm_universal.knowledge import answer as ans
from glm_universal.knowledge import define_data_rank as ddr
from glm_universal.knowledge import define_data_rank_tasks as tasks
from glm_universal.knowledge import reader as rd
from glm_universal.reasoning import exactness


def test_report_meets_marks_and_has_no_float_site():
    report = ddr.data_rank_report()
    assert report["marks"] == {
        "marks": 5, "met": 5,
        "met_names": ["D1", "D2", "D3", "D4", "D5"], "missed": [],
    }
    assert report["checks"]["stored_measurements_unchanged"] is True
    assert report["checks"]["exact_path_ok"] is True
    assert all(held for _, _, held in ddr.marks(report))
    root = Path(ddr.__file__).resolve().parent.parent
    for name in ddr._SOURCES:
        assert exactness.module_float_sites(root / name) == {}, name
        assert not exactness.module_certain_float_divisions(root / name), name


def test_source_of_still_names_a_data_file():
    written, data = ddr._documents()
    assert ans.source_of(written.sentences[0]) == (1, "state document")
    assert ans.source_of(data.sentences[0]) == (5, "data file")
    assert "data file" in ans.SOURCES
    assert ans.NON_DEFINITION_SOURCES == ("data file",)


def test_higher_support_data_file_is_excluded_for_written_answer():
    declared = tasks.EXCLUDED
    knowledge = ddr._knowledge()
    assert declared["old_address"] in ddr._data_candidates(declared["term"], knowledge)
    got = ans.define(declared["term"], knowledge)
    assert got["ok"] is True
    assert got["address"] == declared["new_address"]
    assert got["source"] == declared["new_source"]
    assert got["support"] == declared["new_support"]
    assert got["text"] == declared["new_text"]
    assert declared["old_address"] not in [r["address"] for r in got["answers"]]
    assert all(r["source"] != "data file" for r in got["answers"])
    assert len(got["answers"]) == 1
    pattern = ans.define(declared["term"], knowledge, ranking="pattern")
    assert pattern["address"] == declared["new_address"]


def test_data_file_only_term_refuses_and_old_answer_is_kept():
    knowledge = ddr._knowledge()
    only = tasks.DATA_FILE_ONLY
    assert only["old_address"] in ddr._data_candidates(only["term"], knowledge)
    for ranking in ("context", "pattern"):
        got = ans.define(only["term"], knowledge, ranking=ranking)
        assert got["ok"] is False
        assert only["refusal_has"] in got["refusal"]
    kept = tasks.OLD_KEPT
    assert kept["data_address"] in ddr._data_candidates(kept["term"], knowledge)
    for ranking in ("context", "pattern"):
        got = ans.define(kept["term"], knowledge, ranking=ranking)
        assert got["ok"] is True
        assert got["address"] == kept["address"]
        assert got["source"] == kept["source"]
        assert got["text"] == kept["text"]


def test_control_corpus_is_declared_and_not_the_real_corpus():
    written, data = ddr._documents()
    assert written.path == tasks.WRITTEN_PATH
    assert data.path == tasks.DATA_PATH
    assert [s.text for s in written.sentences] == list(tasks.WRITTEN_PARAGRAPHS)
    assert all(isinstance(k, str) and isinstance(v, str)
               for k, v in tasks.DATA_STRINGS.items())
    assert isinstance(written, rd.Document) and isinstance(data, rd.Document)
