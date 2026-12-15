"""Tests for the corpus confidence curve (Phase 168,
``studies/CONFIDENCE_CURVE_STUDY.md``): :mod:`glm_universal.knowledge.confidence_curve`.

Fast and synthetic: the guards are scored on a hand-made position table, the
position table on a hand-counted model, the quality description on a define
answer of a corpus built in memory, and the measurement's compute runs once on
a few invented documents, so the real corpus is never loaded, no measurement
is re-taken and nothing is written.

*Created 31 October 2026 (repository check).*

*Reconstructed 31 October 2026 (repository check): the original
tests/test_confidence_curve.py (named by MASTER_PLAN.md Phase 168) was lost in
the October 2026 reorganisation; rebuilt from
studies/CONFIDENCE_CURVE_STUDY.md (§§1-4) and the reconstructed module.*

*Last altered 12 December 2026 (the frozen path's baseline is out of the
counted corpus: the skip is pinned, so the baseline cannot slip back in).*
"""
from __future__ import annotations

import tempfile
import unittest
from collections import Counter
from fractions import Fraction
from pathlib import Path

from glm_universal import integrity
from glm_universal.knowledge import answer as ans
from glm_universal.knowledge import confidence_curve as ccv
from glm_universal.knowledge import model as mdl
from glm_universal.knowledge import reader as rd


def _md(path: str, paragraphs) -> rd.Document:
    doc = rd.read_bytes(path, "\n\n".join(paragraphs).encode("utf-8"))
    assert doc is not None, path
    return doc


#: A position table by hand: ``(total, top, right)`` -> positions, 40 positions.
TABLE = {"positions": 40,
         "guarded": Counter({(5, 4, True): 10, (5, 4, False): 2, (1, 1, True): 3,
                             (10, 3, False): 5})}


class TestConfidenceCurve(unittest.TestCase):

    def test_folds_by_path_digest(self):
        for path in ("STATUS.md", "studies/A.md", "src/x.py"):
            fold = ccv.fold_of(path)
            self.assertIn(fold, range(ccv.FOLDS))
            self.assertEqual(fold, int(integrity.sha256_hex(path.encode("utf-8")), 16) % 5)
        self.assertEqual((ccv.HELD_FOLD, ccv.CALIBRATION_FOLD), (4, 3))

    def test_guard_grid(self):
        self.assertEqual(len(ccv.GUARDS), 143)
        self.assertIn((2, Fraction(0)), ccv.GUARDS)          # Phase 154's guarded reading
        self.assertIn((3, Fraction(1, 2)), ccv.GUARDS)       # its majority guard
        self.assertTrue(all(isinstance(s, Fraction) for _, s in ccv.GUARDS))

    def test_guard_score(self):
        everything = ccv.guard_score(TABLE, (1, Fraction(0)))
        self.assertEqual((everything["answered"], everything["right"]), (20, 13))
        half = ccv.guard_score(TABLE, (2, Fraction(1, 2)))
        self.assertEqual((half["answered"], half["right"]), (12, 10))
        self.assertEqual((half["precision"], half["coverage"]), (Fraction(5, 6), Fraction(3, 10)))
        # the winner must hold MORE than the share: 4 of 5 is not more than 4/5
        self.assertEqual(ccv.guard_score(TABLE, (5, Fraction(4, 5)))["answered"], 0)

    def test_choose(self):
        # greatest coverage at the bar; ties to the higher precision, then the
        # smaller c, then the smaller s
        self.assertEqual(ccv.choose(TABLE, Fraction(5, 6)), (1, Fraction(1, 3)))
        self.assertEqual(ccv.choose(TABLE, Fraction(1)), (1, Fraction(4, 5)))
        self.assertIsNone(ccv.choose(TABLE, Fraction(2)))

    def test_position_table(self):
        model = mdl.Model()
        for toks in (("a", "b", "c"), ("a", "b", "c"), ("a", "b", "d")):
            model.add_sentence(toks, with_window=False)
        table = ccv.position_table(model, [("a", "b", "c"), ("a", "x")])
        self.assertEqual(table["positions"], 4 + 3)
        # a b c </s> all right; a right, x wrong, </s> after x unseen
        self.assertEqual(table["unguarded_right"], 5)
        self.assertEqual(table["candidate_covered"], 6)
        self.assertEqual(table["candidate_hits"], 5)
        self.assertEqual(sum(table["guarded"].values()), 6)
        self.assertEqual(table["guarded"][(3, 2, True)], 1)     # c after "a b": 2 of 3
        self.assertEqual(table["guarded"][(3, 3, False)], 1)    # x after "<s> a"

    def test_quality(self):
        docs = (_md("notes/a.md", ["The widget frame is a steel box for gears.",
                                   "A widget frame holds steel gears.",
                                   "Each widget frame keeps steel gears apart."]),)
        knowledge = mdl.build(docs, digest="synthetic-confidence-curve")
        got = ccv.quality(ans.define("widget frame", knowledge))
        self.assertTrue(got["described"])
        for field in ("witness", "address", "pattern", "strength", "source", "support",
                      "grade"):
            self.assertIn(field, got)
        self.assertEqual(got["grade"], ans.grade_of(got["strength"], got["support"]))
        self.assertEqual(ccv.quality(ans.define("zyxwv", knowledge)), {"described": False})

    def test_compute_shape(self):
        trees = ("oak", "pine", "elm", "ash", "birch", "maple", "cedar", "larch")
        docs = tuple(_md(f"notes/{t}.md", [f"There are {n} gears in the {t} box."
                                          for n in ("one", "two", "three", "four")])
                     for t in trees)
        got = ccv.compute(mdl.build(docs, digest="synthetic-confidence-curve-folds"),
                          frozen=False)
        self.assertEqual(sorted(got["marks"]), ["C1", "C2", "C3", "C4", "C5", "C6", "D1", "D2"])
        self.assertEqual(sum(got["folds"]["sizes"]), len(docs))
        self.assertEqual(got["met"], sum(got["marks"].values()))
        for name in ("sure", "balanced"):
            mode = got["modes"][name]
            if not mode["chosen"]:
                self.assertFalse(got["marks"]["C5"])

    def test_report_is_honest(self):
        report = ccv.confidence_curve_report()
        state = ccv.state()
        if report.get("available"):
            self.assertTrue(state["fresh"])
        else:
            self.assertIn(state["verdict"], ("absent", "stale"))
            self.assertIn("--write", report["reason"])


def _counted(sentences) -> mdl.Knowledge:
    """A knowledge over sentences counted in memory: no reader, no corpus."""
    model = mdl.Model()
    for toks in sentences:
        model.add_sentence(tuple(toks.split()), with_window=False)
    return mdl.Knowledge(digest="", documents=(), model=model, contexts={},
                         positions={}, postings={}, sentences=())


class TestModes(unittest.TestCase):
    """§8: the declared modes on the answering path."""

    def test_the_guards_are_one_definition(self):
        self.assertEqual(ccv.MODES, ("plain", "balanced", "sure"))
        self.assertIsNone(ccv.mode_guard("plain"))
        self.assertEqual(ccv.mode_guard("balanced"), (1, Fraction(1, 5)))
        self.assertEqual(ccv.mode_guard("sure"), (2, Fraction(2, 3)))
        for guard in ccv.MODE_GUARDS.values():
            self.assertIn(guard, ccv.GUARDS)
        with self.assertRaises(ValueError):
            ccv.mode_guard("candidate")
        self.assertEqual(ccv.guard_text((2, Fraction(2, 3))), "(2, 2/3)")

    def test_the_guard_rule(self):
        self.assertTrue(ccv.guard_holds((1, Fraction(1, 5)), 5, 2))
        self.assertFalse(ccv.guard_holds((1, Fraction(1, 5)), 5, 1))
        self.assertFalse(ccv.guard_holds((2, Fraction(2, 3)), 5, 3))
        self.assertTrue(ccv.guard_holds((2, Fraction(2, 3)), 3, 3))

    def test_predict_carries_the_label(self):
        knowledge = _counted(["the cage holds the box", "the cage holds the lid",
                              "the cage holds the mat"])
        plain = ans.predict("the cage", knowledge)
        self.assertTrue(plain["ok"])
        self.assertNotIn("label", plain)
        for mode, text in (("balanced", "(1, 1/5)"), ("sure", "(2, 2/3)")):
            got = ans.predict("the cage", knowledge, mode=mode)
            self.assertTrue(got["ok"], mode)
            self.assertEqual(got["label"], {"mode": mode, "guard": text})
            self.assertEqual(got["word"], plain["word"])

    def test_predict_refuses_under_the_guard_with_its_reason(self):
        knowledge = _counted(["the cage holds the box", "the cage holds the lid",
                              "the cage holds the mat", "the cage sits on the floor",
                              "the cage sits by the door"])
        got = ans.predict("the cage", knowledge, mode="sure")
        self.assertFalse(got["ok"])
        self.assertEqual(got["label"], {"mode": "sure", "guard": "(2, 2/3)"})
        self.assertIn("mode sure", got["refusal"])
        self.assertIn("(2, 2/3)", got["refusal"])
        self.assertIn("holds 3 of them", got["refusal"])
        self.assertTrue(ans.predict("the cage", knowledge, mode="balanced")["ok"])

    def test_predict_refuses_a_one_token_context_under_a_mode(self):
        knowledge = _counted(["the cage holds the box", "a cage holds the lid"])
        got = ans.predict("holds", knowledge, mode="balanced")
        self.assertFalse(got["ok"])
        self.assertIn("one-token", got["refusal"])
        self.assertTrue(ans.predict("holds", knowledge)["ok"])

    def test_continue_carries_the_label_and_stops_at_the_guard(self):
        knowledge = _counted(["a digest addresses the file",
                              "a digest addresses the tree",
                              "a digest never means the file"])
        plain = ans.continue_text("a digest", knowledge, max_tokens=3)
        self.assertTrue(plain["ok"])
        self.assertNotIn("label", plain)
        self.assertNotIn("[mode:", plain["answer"])
        got = ans.continue_text("a digest", knowledge, max_tokens=3, mode="balanced")
        self.assertTrue(got["ok"])
        self.assertEqual(got["label"], {"mode": "balanced", "guard": "(1, 1/5)"})
        self.assertIn("[mode: balanced, guard (1, 1/5)", got["answer"])
        stopped = ans.continue_text("a digest", knowledge, max_tokens=3, mode="sure")
        self.assertFalse(stopped["ok"])
        self.assertEqual(stopped["stop"], "mode")
        self.assertIn("(2, 2/3)", stopped["refusal"])

    def test_the_path_labels_every_outcome(self):
        sentences = [("the", "cage", "holds", "the", "box"),
                     ("the", "cage", "holds", "the", "lid"),
                     ("the", "cage", "sits", "by", "the", "door")]
        model = mdl.Model()
        for toks in sentences:
            model.add_sentence(toks, with_window=False)
        got = ccv.path_readout(model, (), sentences, stride=1, prefixes=2)
        self.assertGreater(got["positions"], 0)
        self.assertEqual(got["modes"]["plain"]["labelled"], 0)
        for mode in ("balanced", "sure"):
            m = got["modes"][mode]
            self.assertEqual(m["labelled"], m["labelled_of"])
            self.assertEqual(got["continue"][mode]["labelled"],
                             got["continue"][mode]["outcomes"])
        self.assertIn("balanced", got["table"])

    def test_the_baseline_stays_out_of_the_counted_corpus(self):
        # The recorded answers live under `_frozen/`, which the walk never
        # enters.  If the baseline moved back into a counted folder, its own
        # words would move the answers it compares.
        self.assertIn("_frozen", rd.SKIP_DIRECTORIES)
        self.assertEqual(ccv.BASELINE_PATH.parent.name, "_frozen")
        root = Path(tempfile.mkdtemp())
        (root / "_frozen").mkdir()
        (root / "_frozen" / "baseline.json").write_text(
            '{"corpus define golay code": "a record of what the corpus said"}',
            encoding="utf-8")
        (root / "kept.md").write_text("A sentence the corpus counts.\n",
                                      encoding="utf-8")
        walked = [rel for rel, _ in rd.iter_sources(root)]
        self.assertEqual(walked, ["kept.md"])

    def test_the_frozen_path_says_when_it_is_absent(self):
        missing = Path(tempfile.mkdtemp()) / "nothing.json"
        original = ccv.BASELINE_PATH
        ccv.BASELINE_PATH = missing
        try:
            got = ccv.frozen_path()
        finally:
            ccv.BASELINE_PATH = original
        self.assertEqual((got["present"], got["questions"], got["moved"]),
                         (False, 0, []))


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
