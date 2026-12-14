"""Tests for ``reasoning.derive_tasks`` -- the planner's thirty tasks under the
derive rule (D24), one record apiece.

*Created 14 December 2026 (Phase 272, step 2 of `studies/GLM_PATCH_REVIEW.md`).*
"""

import dataclasses
from fractions import Fraction

from glm_universal.reasoning import derive_rule as rule
from glm_universal.reasoning import derive_tasks as tasks
from glm_universal.reasoning.derivation_tasks import TASKS


def test_there_is_one_record_for_each_of_the_thirty_tasks():
    got = tasks.records()
    assert len(got) == len(TASKS) == 30
    assert [row.id for row in got] == [f"task-{task.id}" for task in TASKS]


def test_the_six_solvable_tasks_are_re_derived_as_values():
    checked = {item.id: item for item in tasks.checked()}
    keys = {"task-S1": Fraction(6), "task-S2": Fraction(8),
            "task-S3": Fraction(2500), "task-S4": Fraction(8, 5),
            "task-S5": Fraction(18), "task-S6": Fraction(8, 9)}
    for task_id, value in keys.items():
        item = checked[task_id]
        assert item.status == "derived", item.detail
        assert item.value == value
        assert item.rederived == value
        assert item.counts


def test_the_twenty_four_controls_are_held_as_refusals():
    from glm_universal.reasoning.derivation_planner import KIND_TO_PRECONDITION

    checked = {item.id: item for item in tasks.checked()}
    for task in TASKS:
        if task.kind == "solvable":
            continue
        item = checked[f"task-{task.id}"]
        assert item.status == "held", item.detail
        assert item.precondition == KIND_TO_PRECONDITION[task.kind]
        assert item.value is None
        #  A held refusal is not a derive, and it never enters the ledger.
        assert not item.counts


def test_the_tally_names_all_three_verdicts():
    assert tasks.tally() == {"derived": 6, "held": 24, "refused": 0, "of": 30}


def test_a_changed_premise_is_refused_with_both_values_named():
    """The rule can fail on a task too: S1 at 125 m is 5 m/s, not 6."""
    row = next(item for item in tasks.records() if item.id == "task-S1")
    tampered = dataclasses.replace(
        row, premises={"distance": "125 m", "time": "25 s"})
    got = rule.verify(tampered)
    assert got.status == "refused"
    assert got.rederived == Fraction(5)
    assert got.value == Fraction(6)
    assert "disagrees" in got.detail


def test_a_control_that_names_another_precondition_is_refused():
    """A refusal claim is checked against the precondition the script names."""
    row = next(item for item in tasks.records() if item.id == "task-M2")
    moved = dataclasses.replace(row, refuses="unit")
    got = rule.verify(moved)
    assert got.status == "refused"
    assert "names data first" in got.detail


def test_a_control_whose_premise_stops_being_a_hole_is_refused():
    """M2 with a volume instead of a hole gives a value, so the record fails."""
    row = next(item for item in tasks.records() if item.id == "task-M2")
    filled = dataclasses.replace(
        row, premises={"mass": "2400 g", "volume": "300 cm^3"})
    got = rule.verify(filled)
    assert got.status == "refused"
    assert "failed" in got.detail


def test_the_report_names_every_task_and_the_count():
    text = tasks.report()
    assert text.startswith(
        "DERIVE TASKS (D24)  6 of 30 re-derived as values; 24 of 24 "
        "refusals held; 0 refused")
    for task in TASKS:
        assert f"task-{task.id}" in text
    assert text.count("[derived]") == 6
    assert text.count("[held   ]") == 24
    assert tasks.main() == 0
