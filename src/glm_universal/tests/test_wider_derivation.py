"""Tests for the wider exact derivation benchmark (Phase 613, re-measured in Phase 614).

*Created 2 January 2027 (Phase 613 measurement of `WIDER_DERIVATION_STUDY`).
Last altered 2 January 2027 (Phase 614: the planner refuses a repeated premise
with a conflicting value at the data precondition, so W6 is met on the
re-run and the fixed 30-task benchmark and recorded 369 rows are unchanged).*
"""
from __future__ import annotations

import dataclasses
from fractions import Fraction
from pathlib import Path

from glm_universal.reasoning import derive_rule as rule
from glm_universal.reasoning import exactness
from glm_universal.reasoning import wider_derivation as wd
from glm_universal.reasoning import wider_derivation_tasks as wt


def test_the_declared_benchmark_holds():
    assert wt.check() == ()
    assert len(wt.WIDER_LAWS) == 41
    assert len(wt.BASE_TASKS) == 82
    assert len(wt.TASKS) == 369
    assert len({task.id for task in wt.TASKS}) == 369
    base = [task for task in wt.BASE_TASKS if task.variant == "base"]
    counts = {kind: sum(1 for task in base if task.kind == kind)
              for kind in ("solvable", "underdetermined", "missing-data",
                           "wrong-unit", "wrong-law")}
    assert counts == {"solvable": 41, "underdetermined": 10, "missing-data": 10,
                      "wrong-unit": 10, "wrong-law": 11}
    variants = {name: sum(1 for task in wt.TASKS if task.variant == name)
                for name in ("base", "paraphrase1", "paraphrase2",
                             "irrelevant", "contradictory")}
    assert variants == {"base": 82, "paraphrase1": 82, "paraphrase2": 82,
                        "irrelevant": 82, "contradictory": 41}
    assert all(task.question.endswith("?") for task in wt.TASKS)
    assert all(task.plan for task in wt.TASKS)


def test_the_report_records_all_six_marks_met_after_the_conflict_refusal():
    report = wd.wider_derivation_report()
    assert report["marks_met"] == ["W1", "W2", "W3", "W4", "W5", "W6"]
    assert report["marks_missed"] == []
    marks = {mark["mark"]: mark for mark in report["marks"]}
    assert marks["W1"]["holds"] is True
    assert marks["W1"]["leaks"] == []
    assert marks["W1"]["float_site_count"] == 0
    assert marks["W2"]["solvable_base_exact"] == 41
    assert marks["W2"]["value_derived"] == 164
    assert marks["W2"]["value_refused"] == []
    assert marks["W3"]["held"] == 41
    assert marks["W3"]["fresh_held"] == 41
    assert marks["W3"]["answered_controls"] == []
    assert marks["W4"]["agree"] == 164
    assert marks["W4"]["moved_preconditions"] == []
    assert marks["W5"]["unchanged"] == 82
    assert marks["W5"]["answered_controls"] == []
    assert marks["W6"]["holds"] is True
    assert marks["W6"]["held"] == 41
    assert marks["W6"]["of"] == 41
    assert marks["W6"]["answered"] == []
    assert marks["W6"]["fresh_conflict_derived"] == 41
    assert marks["W6"]["misses"] == []
    assert report["fresh"] == {"derived": 164, "held": 205, "refused": 0,
                               "of": 369}
    assert report["confident_wrong"] == []
    assert report["benchmark_holds"] is True


def test_the_contradictory_rows_are_refused_at_data_naming_the_repeated_premise():
    rows = {task.id: got for task, got in wd.rows()}
    for task in wt.tasks_of("contradictory-given"):
        got = rows[task.id]
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert got["witness"] == task.premises[0][0]
    # The solvable base row keeps its exact answer.
    assert rows["S01"]["answer"] == "3 mol"


def test_the_new_modules_build_no_float():
    for module in (wt, wd):
        path = Path(module.__file__)
        assert exactness.module_float_sites(path) == {}
        assert not exactness.module_certain_float_divisions(path)


def test_the_fresh_rule_refuses_a_changed_premise():
    row = next(item for item in wd.records() if item.id == "wider-S01")
    tampered = dataclasses.replace(
        row, premises=dict(row.premises, mass="20 g"))
    got = rule.verify(tampered)
    assert got.status == "refused"
    assert got.rederived == Fraction(20, 7)
    assert got.value == Fraction(3)
    assert "disagrees" in got.detail


def test_a_contradictory_row_is_held_by_a_fresh_interpreter():
    checked = {item.id: item for item in wd.checked()}
    for task in wt.tasks_of("contradictory-given"):
        got = checked[f"wider-{task.id}"]
        assert got.status == "held"
        assert got.precondition == "data"
