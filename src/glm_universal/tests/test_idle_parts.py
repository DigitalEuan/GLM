"""Tests for the idle-parts census and the parts it found (Phase 250, 251).

The owner asked on 13 December 2026 for the pointless things to be listed, and
for each to be given a point or moved aside.  The census is
:mod:`glm_universal.reasoning.idle_parts`; this file holds it to zero and runs
every part that was found idle, so "a point" here means a check that fails if
the point goes away.

Phase 251 tightened the rule to read uses from the syntax tree, so a comment or
a docstring no longer counts, and the five modules that only a comment or a
docstring named were found.  Each has a reader below.  The demo test also runs
one demo instead of all seven, which took the file from about a minute to a
few seconds.

*Created 13 December 2026 (Phase 250: the idle-parts census).*
*Last altered 13 December 2026 (Phase 251: the rule reads uses, five more
modules have a reader, and the demo test runs one demo).*
"""
from __future__ import annotations

import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from glm_universal import constants as C
from glm_universal.examples import demo_tct, semantic_replacement
from glm_universal.intake import fallback_tests
from glm_universal.reasoning import idle_parts as ip
from glm_universal.runtime import toolbox as tb

#: The tools the census found with no test and no question on 13 December
#: 2026.  Each answers, and this file is the reader that keeps it that way.
#: `rgb space` arrived the same day and `idle` is the census itself.
TOOLS_WITH_A_POINT = ("salvage second", "deep dive", "rgb space", "idle")


class TestTheCensus(unittest.TestCase):
    """Nothing is used by nothing, and the count is the pinned figure."""

    def test_no_module_is_used_by_nothing(self):
        data = ip.report()
        self.assertEqual([], data["idle_modules"],
                         "these modules are used by no other file: "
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

    def _tree(self, base: Path, script: str) -> None:
        package = base / "src" / "glm_universal"
        package.mkdir(parents=True)
        (package / "named.py").write_text("X = 1\n")
        (package / "unread.py").write_text("Y = 2\n")
        (package / "talked_about.py").write_text("Z = 3\n")
        scripts = base / "scripts"
        scripts.mkdir()
        (scripts / "run.py").write_text(script)

    def test_the_census_finds_a_planted_idle_module(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            #  A script outside the package is the root: it names `named`, so
            #  `unread` and `talked_about` have no reader.
            self._tree(base, "from glm_universal import named\n")
            found = ip.idle_modules(base)
            self.assertEqual(["src/glm_universal/talked_about.py",
                              "src/glm_universal/unread.py"], found)

    def test_a_comment_or_a_docstring_is_not_a_use(self):
        """A mention is not a call: only a use in the syntax tree counts."""
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            self._tree(base, '"""This module uses `talked_about`."""\n'
                              "#  talked_about is mentioned here\n"
                              "from glm_universal import named\n")
            found = ip.idle_modules(base)
            self.assertIn("src/glm_universal/talked_about.py", found)
            self.assertNotIn("src/glm_universal/named.py", found)

    def test_a_name_given_to_an_importer_is_a_use(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            self._tree(base, "import importlib\n"
                              "importlib.import_module('glm_universal.talked_about')\n"
                              "from glm_universal import named\n")
            found = ip.idle_modules(base)
            self.assertNotIn("src/glm_universal/talked_about.py", found)
            self.assertEqual(["src/glm_universal/unread.py"], found)


class TestThePartsGivenAPoint(unittest.TestCase):
    """Each part the census found idle now has a reader that runs it."""

    def test_the_three_column_demo_runs_the_demo_that_broke(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            demo_tct.main(["cross domain"])
        text = out.getvalue()
        self.assertIn("nearest element =", text)
        self.assertIn("1 OF 7 DEMOS VERIFIED: cross domain", text)

    def test_the_demo_lists_every_demo(self):
        names = [name for name, _ in demo_tct.DEMOS]
        self.assertEqual(7, len(names), names)
        self.assertEqual("physics distances", names[0])
        self.assertEqual("cross domain", names[-1])
        with self.assertRaises(SystemExit):
            demo_tct.main(["no such demo"])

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


class TestTheModulesTheTighterRuleFound(unittest.TestCase):
    """The five modules only a comment or a docstring named, run for real."""

    def test_the_encoding_poc_builds_its_carriers(self):
        from glm_universal.examples import encoding_poc
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            encoding_poc.test_elements()
            encoding_poc.test_words()
        text = out.getvalue()
        self.assertIn("Loaded 118 element carriers", text)
        self.assertIn("Loaded 19 word carriers", text)

    def test_the_integrated_nrci_reads_all_three_domains(self):
        from glm_universal.examples import integrated_nrci
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            integrated_nrci.main()
        text = out.getvalue()
        self.assertIn("Physics:  726 carriers", text)
        self.assertIn("Elements: 118 carriers", text)
        self.assertIn("Words:    19 carriers", text)

    def test_the_scaled_carriers_reach_the_integer_grid(self):
        from glm_universal.examples import scaled_carriers
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            scaled_carriers.main()
        text = out.getvalue()
        self.assertIn("SCALE=8", text)
        self.assertIn("Words:    19 carriers", text)

    def test_the_fallback_runner_passes_one_file_and_fails_another(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            good = folder / "test_good.py"
            good.write_text("def test_ok():\n    assert True\n")
            bad = folder / "test_bad.py"
            bad.write_text("def test_bad():\n    assert False\n")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                passed = fallback_tests.main([str(good)])
                failed = fallback_tests.main([str(bad)])
            text = out.getvalue()
        self.assertEqual(fallback_tests.EXIT_OK, passed, text)
        self.assertEqual(fallback_tests.EXIT_FAILED, failed, text)
        self.assertIn("1 passed, 0 failed", text)
        self.assertIn("0 passed, 1 failed", text)

    def test_the_attention_simulator_names_what_it_needs(self):
        from glm_universal.sandbox import attention_simulator as sim
        checks = sim.promotion_checklist()["checks"]
        met = [name for name, ok in checks.items() if ok]
        missed = [name for name, ok in checks.items() if not ok]
        self.assertEqual(6, len(met), missed)
        self.assertEqual(["wired_to_a_query_kind",
                          "lean_specification_compiled",
                          "study_registered_in_corpus"], missed)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
