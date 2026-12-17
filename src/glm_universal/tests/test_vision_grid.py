"""Tests for the grid half at scale of ``glm_vision_experiments_v14``.

*Created 17 December 2026 (Phase 313; declared in
``studies/VISION_INSPECTION_STUDY.md`` §8 before code).*
"""

from __future__ import annotations

import json
import unittest
from fractions import Fraction
from pathlib import Path

from glm_universal.reasoning import exactness
from glm_universal.reasoning import vision_faculties as vf
from glm_universal.reasoning import vision_grid as vg
from glm_universal.reasoning import vision_grid_tasks as T
from glm_universal.runtime import toolbox


class GridCensusTest(unittest.TestCase):
    def test_v1_all_50_tasks_are_read(self) -> None:
        measured = vg.measure_vision_grid()
        self.assertEqual(measured["files"], T.TASKS)
        self.assertEqual(measured["tasks"], 50)
        self.assertEqual(measured["errors"], [])
        self.assertEqual(measured["test_pairs"], T.TEST_PAIRS)
        self.assertEqual(measured["train_pairs"], 167)
        self.assertTrue(all(row["train_pairs"] >= 1 and row["test_pairs"] >= 1
                            for row in measured["rows"]))

    def test_v2_candidates_and_looks_are_complete(self) -> None:
        measured = vg.measure_vision_grid()
        self.assertEqual(measured["proposed"], 600)
        self.assertEqual(measured["kept"], 52)
        self.assertEqual(measured["cut"], 548)
        self.assertTrue(measured["looks_ok"])
        self.assertTrue(all(row["proposed"] >= 1
                            and row["kept"] + row["cut"] == row["proposed"]
                            for row in measured["rows"]))

    def test_v3_and_v4_filter_soundness_and_replay(self) -> None:
        measured = vg.measure_vision_grid()
        self.assertEqual(measured["cut_without_reason"], 0)
        self.assertEqual(measured["false_cuts"], 0)
        self.assertEqual(measured["false_cut_tasks"], [])
        self.assertEqual(measured["replay_mismatches"], 0)
        self.assertEqual(measured["verified_tasks"], ["1e0a9b12"])
        self.assertEqual(measured["kept_verified_tasks"], ["1e0a9b12"])
        self.assertEqual(measured["test_solved"], ["1e0a9b12"])
        self.assertEqual(measured["test_wrong_tasks"], [])
        self.assertEqual(measured["test_ambiguous_tasks"], [])
        self.assertEqual(measured["test_correct"], 1)
        self.assertEqual(measured["test_wrong"], 0)
        self.assertEqual(measured["test_refused"], 52)

    def test_v5_filter_cuts_more_than_half(self) -> None:
        measured = vg.measure_vision_grid()
        share = Fraction(measured["cut_share"])
        self.assertEqual(share, Fraction(137, 150))
        self.assertGreater(share, T.CUT_BAR)
        self.assertEqual(measured["cut"], measured["proposed"]
                         - measured["kept"])


class GridReportTest(unittest.TestCase):
    def test_v6_report_tool_route_and_store(self) -> None:
        report = vg.vision_grid_report()
        self.assertTrue(report["holds"])
        self.assertEqual((report["held"], report["of"]), (6, 6))
        self.assertEqual([m["mark"] for m in report["marks"]], list(T.MARKS))
        self.assertTrue(report["stored_current"])
        stored = json.loads(vg.DATA_PATH.read_text(encoding="utf-8"))
        self.assertEqual(stored, json.loads(json.dumps(
            vg.measure_vision_grid())))
        self.assertEqual(toolbox.phrase_tool(T.PHRASE), "tool vision grid")
        result = toolbox.run_tool("tool vision grid")
        self.assertTrue(result.ok)
        self.assertIn("50 of 50", result.text)
        self.assertIn("548", result.text)
        self.assertEqual(result.figures.get("tasks"), 50)
        self.assertEqual(result.figures.get("cut_share"), "137/150")
        self.assertEqual((result.figures.get("held"),
                          result.figures.get("of")), (6, 6))
        self.assertFalse(toolbox.run_tool("tool vision nonsense").ok)

    def test_v6_no_float_site_or_certain_float_division(self) -> None:
        for path in (Path(vf.__file__), Path(vg.__file__), Path(T.__file__)):
            self.assertEqual(exactness.module_float_sites(path), {},
                             str(path))
            self.assertEqual(
                exactness.module_certain_float_divisions(path), (),
                str(path))

    def test_existing_quarter_turn_report_is_unchanged(self) -> None:
        text = vf.report()
        for word in ("understand", "filter", "verify", "cross-domain"):
            self.assertIn(word, text)
        kept, cut = vf.filter_candidates(vf.PUZZLE)
        self.assertEqual(len(kept), 12)
        self.assertEqual(len(cut), 1)


if __name__ == "__main__":
    unittest.main()
