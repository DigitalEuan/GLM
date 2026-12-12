"""Tests for the definition grade (Phase 208,
``studies/DEFINITION_GRADE_STUDY.md``): :mod:`glm_universal.knowledge.definition_grade`.

Fast and synthetic: the four parts and the bands are read off hand-made
descriptions, the marks off a hand-made band table.  The real corpus is never
loaded and nothing is written.

*Created 12 December 2026 (the definition-grade round).*
"""
from __future__ import annotations

import unittest
from fractions import Fraction
from pathlib import Path
import tempfile

from glm_universal.knowledge import definition_grade as dg


def _quality(strength=0, source="state document", support=6):
    return {"strength": strength, "source": source, "support": support}


class TestParts(unittest.TestCase):

    def test_the_four_parts(self):
        self.assertEqual(dg.parts_of(_quality()), {"strongest": True, "written": True,
                                                  "two": True, "half": True})
        self.assertEqual(dg.parts_of(_quality(strength=3, source="docstring", support=1)),
                         {"strongest": False, "written": False,
                          "two": False, "half": False})

    def test_the_written_tier_only(self):
        for source in ("tier-0", "state document"):
            self.assertTrue(dg.parts_of(_quality(source=source))["written"], source)
        for source in ("Lean doc comment", "docstring", "archive or supplied",
                       "data file"):
            self.assertFalse(dg.parts_of(_quality(source=source))["written"], source)

    def test_the_score_adds_the_parts(self):
        self.assertEqual(dg.score_of(_quality()), 4)
        self.assertEqual(dg.score_of(_quality(strength=1)), 3)
        self.assertEqual(dg.score_of(_quality(strength=1, support=5)), 2)
        self.assertEqual(dg.score_of(_quality(strength=2, source="docstring",
                                             support=2)), 1)
        self.assertEqual(dg.score_of(_quality(strength=2, source="docstring",
                                             support=1)), 0)

    def test_the_bands(self):
        self.assertEqual([dg.band_of(s) for s in (0, 1)], ["low", "low"])
        self.assertEqual(dg.band_of(2), "middle")
        self.assertEqual([dg.band_of(s) for s in (3, 4)], ["top", "top"])


class TestMarks(unittest.TestCase):

    def _scored(self, top, middle, low, control=(1, 3, 1), answered=12):
        def band(agree, terms):
            return {"terms": terms, "agree": agree,
                    "rate": Fraction(agree, terms) if terms else Fraction(0)}
        return {"answered": answered, "described": answered,
                "bands": {"top": band(*top), "middle": band(*middle),
                          "low": band(*low)},
                "control": {"top": band(control[0], 4), "middle": band(control[1], 4),
                            "low": band(control[2], 4)}}

    def test_a_predicting_grade_holds_every_mark(self):
        scored = self._scored((6, 7), (3, 7), (1, 7))
        self.assertEqual(dg._marks(scored),
                         {"G1": True, "G2": True, "G3": True, "G4": True, "G5": True})

    def test_a_flat_grade_holds_none_of_the_order(self):
        scored = self._scored((2, 7), (2, 7), (2, 7), control=(2, 2, 2))
        marks = dg._marks(scored)
        self.assertFalse(marks["G1"])
        self.assertFalse(marks["G2"])
        self.assertFalse(marks["G3"])

    def test_the_control_can_fail_alone(self):
        scored = self._scored((6, 7), (3, 7), (1, 7), control=(3, 1, 0))
        marks = dg._marks(scored)
        self.assertTrue(marks["G1"])
        self.assertFalse(marks["G5"])

    def test_a_band_below_three_terms_is_not_judged(self):
        scored = self._scored((2, 2), (3, 7), (1, 7))
        self.assertFalse(dg._marks(scored)["G2"])

    def test_an_undescribed_answer_misses_g4(self):
        scored = self._scored((6, 7), (3, 7), (1, 7), answered=12)
        scored["described"] = 11
        self.assertFalse(dg._marks(scored)["G4"])


class TestStore(unittest.TestCase):

    def test_an_absent_store_says_so(self):
        missing = Path(tempfile.mkdtemp()) / "nothing.json"
        original = dg.DATA_PATH
        dg.DATA_PATH = missing
        try:
            dg._cache = None
            report = dg.definition_grade_report()
        finally:
            dg.DATA_PATH = original
            dg._cache = None
        self.assertFalse(report["available"])
        self.assertEqual(report["verdict"], "absent")
        self.assertIn("--write", report["reason"])


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
