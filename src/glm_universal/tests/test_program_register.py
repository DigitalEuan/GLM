"""The program-text register: the source index, its file claims, and its marks.

*Created 11 December 2026 (the roadmap's P6; ``PROGRAM_REGISTER_STUDY``).*

The tests read the tree's own source, so they are slower than the arithmetic
tests: the index is built once for the module and the measurement once.
"""
from __future__ import annotations

import pytest

from glm_universal.reasoning import program_register as pr
from glm_universal.runtime import toolbox


@pytest.fixture(scope="module")
def register():
    return pr.index()


@pytest.fixture(scope="module")
def measured():
    return pr.measure()


def test_the_register_covers_the_source(register, measured):
    assert measured["declared"] == measured["entries"] == len(register["entries"])
    assert measured["missing_fields"] == 0
    assert measured["sample"] == [pr.SAMPLE, pr.SAMPLE]


def test_every_entry_carries_its_facts(register):
    for entry in (register["entries"][0], register["entries"][-1]):
        assert set(pr.FIELDS) <= set(entry)
        assert entry["span"][0] in register["files"]
        assert entry["span"][1] <= entry["span"][2]
        assert entry["module"].startswith("glm_universal.")
        assert pr.agree(entry)


def test_a_unique_name_is_answered_with_its_file(register, measured):
    row = [r for r in measured["queries"] if r["kind"] == "unique"][0]
    found = pr.locate(register, row["name"])
    assert found["answer"] == row["expected"]
    assert found["span"][0] == row["expected"]


def test_a_shared_name_is_resolved_through_the_import_graph(register, measured):
    row = [r for r in measured["queries"] if r["kind"] == "shared"][0]
    found = pr.locate(register, row["name"], row["module"])
    assert found["answer"] == row["expected"]
    assert row["module"] in found["evidence"]
    assert len(row["lexical"]) > 1


def test_an_ambiguous_name_is_refused_by_naming_the_files(register):
    found = pr.locate(register, "Interval")
    assert found["answer"] is None
    assert "ambiguous" in found["reason"]
    assert "reasoning/intervals.py" in found["reason"]
    assert pr.render(found).startswith("source: refused")


def test_a_register_that_disagrees_with_the_source_is_refused(register):
    altered = pr.mutations(register)[0]
    broken = {"entries": [altered], "files": register["files"],
              "modules": register["modules"]}
    found = pr.locate(broken, altered["name"])
    assert found["answer"] is None
    assert found["reason"].startswith("the register and the source disagree")


def test_the_six_marks_hold(measured):
    assert measured["failed"] == []
    assert measured["unique"]["of"] == pr.UNIQUE
    assert measured["unique"]["wrong"] == measured["shared"]["wrong"] == 0
    assert measured["shared"]["lexical_single"] == 0
    assert measured["mutations"]["refused"] == measured["mutations"]["of"] == pr.MUTATIONS


def test_the_tool_answers_and_the_phrase_reaches_it(measured):
    row = [r for r in measured["queries"] if r["kind"] == "unique"][0]
    answered = toolbox.run_tool("tool source " + row["name"])
    assert answered.ok and row["expected"] in answered.text
    census = toolbox.run_tool("tool source")
    assert census.ok and "definitions" in census.text
    assert not toolbox.run_tool("tool source span").ok
    assert toolbox.phrase_tool("which file defines Interval") == "tool source Interval"
