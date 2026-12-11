"""Tests for the intake census and the triage gain gate.

The owner's question of 10 December 2026 -- *what does an item give the GLM,
and what did a passing test hide?* -- is answered by a count of the ledger and
by a gate on triage.  What is pinned here is the gate's own three parts, that a
promotion asks for the field while an inspection does not fail on an older
record, and that the census's counts are the ledger's own.

*Created 10 December 2026 (the intake-triage round;
``studies/INTAKE_TRIAGE_STUDY.md``).*
"""
from __future__ import annotations

import unittest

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
