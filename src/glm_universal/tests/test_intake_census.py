"""Tests for the intake census and the triage gain gate.

The owner's question of 10 December 2026 -- *what does an item give the GLM,
and what did a passing test hide?* -- is answered by a count of the ledger and
by a gate on triage.  What is pinned here is the gate's own three parts, that a
promotion asks for the field while an inspection does not fail on an older
record, and that the census's counts are the ledger's own.

*Created 10 December 2026 (the intake-triage round;
``studies/INTAKE_TRIAGE_STUDY.md``).*

*Last altered 13 December 2026 (Phase 249): the never-run backlog held to its
pinned figure, and a record that runs the GLM required to say what it gave.*
"""
from __future__ import annotations

import unittest

from glm_universal import constants as C
from glm_universal.intake import gates as ig
from glm_universal.intake import ledger as il
from glm_universal.reasoning import intake_census as ic


class TestTheTriageGain(unittest.TestCase):
    """``glm_gain`` says the capability, where it is reached, and what shows it."""

    def test_a_complete_gain_has_no_problems(self):
        rec = {"glm_gain": {"gives": "a bound", "reaches": "a tool",
                            "shows": "a question it answers"}}
        self.assertEqual([], ig.glm_gain_problems(rec))

    def test_an_empty_part_is_named(self):
        rec = {"glm_gain": {"gives": "a bound", "reaches": "   ",
                            "shows": "a question"}}
        self.assertEqual(["reaches is empty"], ig.glm_gain_problems(rec))

    def test_an_absent_field_is_a_problem(self):
        self.assertEqual(1, len(ig.glm_gain_problems({})))

    def test_an_unknown_key_is_a_problem(self):
        rec = {"glm_gain": {"gives": "a", "reaches": "b", "shows": "c",
                            "sounds": "nice"}}
        self.assertIn("unknown key(s): sounds", ig.glm_gain_problems(rec))

    def test_an_item_cannot_become_triaged_without_it(self):
        rec = {"kind": "code", "offers": "an offer", "next_step": "a step",
               "stage": "received"}
        asked = ig.stage_problems(rec, "triaged", il.Layout.default())
        self.assertTrue(any("glm_gain" in problem for problem in asked))

    def test_a_record_already_past_triage_is_not_failed_on_it(self):
        #  The records triaged before the field existed are named by `check`
        #  as notes; a later promotion must not be blocked by them.
        rec = {"kind": "code", "offers": "an offer", "next_step": "a step",
               "stage": "triaged"}
        self.assertEqual([], ig.stage_problems(rec, "triaged",
                                               il.Layout.default()))
        self.assertEqual([], ig.stage_problems(rec, "triaged",
                                               il.Layout.default(),
                                               current=True))


class TestTheDisposition(unittest.TestCase):
    """Every open item is read to a decision, not only looked at."""

    def test_a_decision_with_a_basis_is_complete(self):
        rec = {"disposition": {"decision": "declined",
                               "basis": "its own study says the claim fails",
                               "date": "10 December 2026"}}
        self.assertEqual([], ig.disposition_problems(rec))

    def test_a_decision_without_a_basis_is_named(self):
        rec = {"disposition": {"decision": "declined", "basis": "  "}}
        self.assertTrue(any("basis" in problem
                            for problem in ig.disposition_problems(rec)))

    def test_an_unknown_decision_is_named(self):
        rec = {"disposition": {"decision": "maybe", "basis": "a hunch"}}
        self.assertTrue(any("maybe" in problem
                            for problem in ig.disposition_problems(rec)))

    def test_helps_also_needs_the_gain(self):
        rec = {"disposition": {"decision": "helps", "basis": "a study"}}
        self.assertTrue(any("glm_gain" in problem
                            for problem in ig.disposition_problems(rec)))
        rec["glm_gain"] = {"gives": "a bound", "reaches": "a tool",
                           "shows": "a question"}
        self.assertEqual([], ig.disposition_problems(rec))

    def test_the_open_records_add_up_to_the_decisions(self):
        data = ic.intake_census()
        decided = sum(data["by_disposition"].values())
        self.assertEqual(data["open"], decided + len(data["no_disposition"]))


class TestTheNeverRunBacklog(unittest.TestCase):
    """An intake item is taken for what it gives the machine.

    The owner's note (10 December 2026): an item must be checked and must
    bring an increase in the machine's ability or scope.  A task taken only
    to move the list is the churn the note refuses.  The open records that no
    ``glm_use`` reaches are counted here, and the count is pinned, so it can
    fall as rounds run items -- and cannot grow, or fall without the pin
    falling with it.
    """

    def test_the_count_is_the_pinned_figure(self):
        data = ic.intake_census()
        self.assertEqual(C.INTAKE_NEVER_RUN, len(data["never_run"]),
                         f"the never-run backlog is "
                         f"{len(data['never_run'])}: never "
                         f"{data['never_run']}; lower "
                         f"constants.INTAKE_NEVER_RUN when a round clears "
                         f"one, or record the run that cleared it")

    def test_a_record_that_runs_the_glm_also_says_what_it_gave(self):
        #  The use is the point: a record with a `glm_use` and no `glm_gain`
        #  would say the machine was run on the item and never say what came
        #  of it.
        #  The open records are the ones a round can still take; a finished
        #  record in `done/` is out of the loop, and `intake check` names any
        #  field it owes.
        for rec in il.load(il.Layout.default()).get("items") or []:
            if rec.get("glm_use") and str(rec.get("stage")) not in il.TERMINAL:
                self.assertEqual([], ig.glm_gain_problems(rec),
                                 f"{rec.get('id')}: "
                                 f"{ig.glm_gain_problems(rec)}")

    def test_the_backlog_is_named_once_and_is_not_the_triage_gap(self):
        data = ic.intake_census()
        self.assertEqual(sorted(set(data["never_run"])), data["never_run"])
        for name in data["never_run"]:
            self.assertNotIn(name, data["no_gain"],
                             "an item that names no gain is the triage gap, "
                             "not the never-run backlog")


class TestTheCensus(unittest.TestCase):
    """The counts are the ledger's, and the gap is named rather than guessed."""

    def test_the_census_counts_the_ledger_it_reads(self):
        records = il.load(il.Layout.default()).get("items") or []
        data = ic.intake_census()
        self.assertEqual(len(records), data["records"])
        self.assertEqual(len(records), sum(data["stages"].values()))

    def test_every_open_record_without_a_gain_is_named(self):
        data = ic.intake_census()
        self.assertEqual(data["holds"], not data["no_gain"])
        self.assertEqual(len(data["no_gain"]), len(set(data["no_gain"])))

    def test_the_parts_are_counted_by_status(self):
        data = ic.intake_census()
        for status in data["parts"]:
            self.assertIn(status, il.PART_STATUSES)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
