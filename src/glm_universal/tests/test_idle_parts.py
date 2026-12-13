"""Tests for the idle-parts census and the parts it found (Phase 250).

The owner asked on 13 December 2026 for the pointless things to be listed, and
for each to be given a point or moved aside.  The census is
:mod:`glm_universal.reasoning.idle_parts`; this file holds it to zero and runs
every part that was found idle, so "a point" here means a check that fails if
the point goes away.

*Created 13 December 2026 (Phase 250: the idle-parts census).*
"""
from __future__ import annotations

import contextlib
import io
import unittest

from glm_universal import constants as C
from glm_universal.examples import demo_tct, semantic_replacement
from glm_universal.reasoning import idle_parts as ip
from glm_universal.runtime import toolbox as tb

#: The tools the census found with no test and no question on 13 December
#: 2026.  Each answers, and this file is the reader that keeps it that way.
#: `rgb space` arrived the same day and `idle` is the census itself.
TOOLS_WITH_A_POINT = ("salvage second", "deep dive", "rgb space", "idle")


class TestTheCensus(unittest.TestCase):
    """Nothing is named by nothing, and the count is the pinned figure."""

    def test_no_module_is_named_by_nothing(self):
        data = ip.report()
        self.assertEqual([], data["idle_modules"],
                         "these modules are named by no other file: "
                         f"{data['idle_modules']}")

    def test_no_tool_is_without_a_test_and_a_question(self):
        data = ip.report()
        self.assertEqual([], data["idle_tools"],
                         "these tools are named by no test and reached by no "
                         f"question: {data['idle_tools']}")

    def test_the_count_is_pinned(self):
        data = ip.report()
        self.assertEqual(C.IDLE_PARTS, data["idle_count"],
                         f"the idle parts are {data['idle']}; give each a "
                         "point or move it aside, then set "
                         "constants.IDLE_PARTS")

    def test_the_marks_are_declared_before_the_figures(self):
        counts = ip.marks_report()
        self.assertEqual(3, len(counts["marks"]))
        self.assertEqual([], counts["missed"], counts)

    def test_the_tool_line_prints_its_marks_first(self):
        got = tb.run_tool("tool idle")
        self.assertTrue(got.ok, got.text)
        self.assertTrue(got.text.startswith("idle: marks 3/3"), got.text)


class TestTheControl(unittest.TestCase):
    """A census that finds nothing must be able to find something."""

    def test_the_census_finds_a_planted_idle_module(self):
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            package = base / "src" / "glm_universal"
            package.mkdir(parents=True)
            (package / "named.py").write_text("X = 1\n")
            (package / "unread.py").write_text("Y = 2\n")
            #  A script outside the package is the root: it names `named`, so
            #  `unread` is the only module with no reader.
            scripts = base / "scripts"
            scripts.mkdir()
            (scripts / "run.py").write_text(
                "from glm_universal import named\n")
            found = ip.idle_modules(base)
            self.assertEqual(["src/glm_universal/unread.py"], found)


class TestThePartsGivenAPoint(unittest.TestCase):
    """Each part the census found idle now has a reader that runs it."""

    def test_the_three_column_demo_runs_every_demo(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            demo_tct.main()
        self.assertIn("ALL DEMOS VERIFIED", out.getvalue())

    def test_the_semantic_replacement_shows_the_grounded_graph(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            semantic_replacement.show_legacy()
            semantic_replacement.show_synonyms()
            semantic_replacement.show_replacement()
        text = out.getvalue()
        self.assertIn("THE GROUNDED GRAPH", text)
        self.assertIn("all edges re-derived from the meanings they join", text)

    def test_every_listed_tool_still_answers(self):
        for name in TOOLS_WITH_A_POINT:
            got = tb.run_tool("tool " + name)
            self.assertTrue(got.ok, f"tool {name}: {got.text}")

    def test_a_question_reaches_the_rgb_space(self):
        self.assertEqual("tool rgb space",
                         tb.phrase_tool("what is the rgb space"))


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
