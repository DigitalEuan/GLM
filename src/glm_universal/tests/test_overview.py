"""Focused tests for ``glm_universal.corpus.overview`` (T13).

The overview is read-only: it reads the manifests and the ``WORK.yaml`` item
rows, partitions every manifest once by area and once by theme, computes
totals, gaps and overlaps, and writes a file only when ``--write`` is given.

*Created 29 December 2026 (T13: a read-only YAML overview of the whole
system).  Last altered 29 December 2026 (T15: tests for the five T14
named defects).*
"""
from __future__ import annotations

import contextlib
import io
import json
import os
import tempfile
import unittest
from pathlib import Path

from glm_universal.corpus import overview as ov
from glm_universal.corpus.study_manifest import load_manifests


def _manifest(sid, phase, title, code=(), test=(), lean=(), status="closed",
              marks=None, question=""):
    return {
        "schema": "glm-study-manifest/v1",
        "id": sid,
        "phase": phase,
        "title": title,
        "status": status,
        "question": question or f"What does {title} show?",
        "verdict": "Yes.",
        "deciding_figure": "",
        "recomputed_by": "",
        "faculty": "unknown",
        "predecessors": [],
        "related": [],
        "successors": [],
        "directives": [],
        "marks": marks or {"declared": [], "met": [], "missed": [],
                           "amended": []},
        "sections": [],
        "file_refs": {
            "prose": sid + ".md",
            "code": list(code),
            "test": list(test),
            "lean": list(lean),
            "lean_held": [],
            "lean_missing": [],
            "missing": [],
        },
    }


QUESTION = ("Does the alpha rule hold under the same test and the same "
            "limit, with no guessed answer?")

SMALL = {
    "ALPHA_STUDY": _manifest(
        "ALPHA_STUDY", 10, "The alpha rule", code=["reasoning/a.py"],
        test=["test_alpha.py"], lean=["Alpha"], status="closed",
        marks={"declared": ["A1", "A2"], "met": ["A1"],
               "missed": ["A2"], "amended": []}, question=QUESTION),
    "BETA_STUDY": _manifest(
        "BETA_STUDY", 20, "The beta rule", code=["reasoning/a.py"],
        test=["test_alpha.py"], lean=["Beta"], status="negative",
        marks={"declared": ["B1"], "met": [], "missed": ["B1"],
               "amended": []}, question=QUESTION),
    "GAMMA_STUDY": _manifest(
        "GAMMA_STUDY", 30, "The gamma question", code=["evaluation/g.py"],
        status="open",
        marks={"declared": ["G1"], "met": ["G1"], "missed": [],
               "amended": []}, question="What does the gamma question need?"),
    "DELTA_STUDY": _manifest(
        "DELTA_STUDY", 0, "The delta note", status="closed",
        marks={"declared": [], "met": [], "missed": [], "amended": []},
        question="What is the delta note about?"),
}

WORK_ROWS = [
    {"id": "alpha-row", "title": "The alpha row", "stage": "ready",
     "studies": ["ALPHA_STUDY", "GAMMA_STUDY"]},
]


class TestTheOverview(unittest.TestCase):

    def setUp(self):
        self.payload = ov.build_overview(SMALL, WORK_ROWS)
        self.by_id = {row["id"]: row for row in self.payload["studies"]}

    def test_every_manifest_appears_exactly_once(self):
        ids = sorted(SMALL)
        self.assertEqual(ids,
                         sorted(row["id"]
                                for row in self.payload["studies"]))
        area_ids = [sid for row in self.payload["areas"]
                    for sid in row["study_ids"]]
        self.assertEqual(ids, sorted(area_ids))
        self.assertEqual(len(ids), len(area_ids))
        theme_ids = [sid for row in self.payload["themes"]
                     for sid in row["study_ids"]]
        self.assertEqual(ids, sorted(theme_ids))
        self.assertEqual(len(ids), len(theme_ids))

    def test_totals_match_the_manifests(self):
        totals = self.payload["totals"]
        self.assertEqual(len(SMALL), totals["studies"])
        self.assertEqual(len(SMALL), sum(row["studies"]
                                         for row in self.payload["areas"]))
        self.assertEqual(len(SMALL), sum(row["studies"]
                                         for row in self.payload["themes"]))
        self.assertEqual(2, totals["themed_studies"])
        self.assertEqual(2, totals["unassigned_studies"])
        self.assertEqual({"closed": 2, "open": 1, "negative": 1},
                         totals["status"])
        self.assertEqual(2, totals["marks"]["met"])
        self.assertEqual(2, totals["marks"]["missed"])
        self.assertEqual(4, totals["marks"]["declared"])

    def test_a_known_study_lands_in_its_area_and_theme(self):
        alpha = self.by_id["ALPHA_STUDY"]
        self.assertEqual("reasoning", alpha["area"])
        self.assertEqual("alpha-row", alpha["theme"])
        reasoning = [row for row in self.payload["areas"]
                     if row["area"] == "reasoning"][0]
        self.assertEqual(["ALPHA_STUDY", "BETA_STUDY"],
                         reasoning["study_ids"])
        theme = [row for row in self.payload["themes"]
                 if row["id"] == "alpha-row"][0]
        self.assertEqual(["ALPHA_STUDY", "GAMMA_STUDY"], theme["study_ids"])
        unassigned = [row for row in self.payload["themes"]
                      if row["id"] == "unassigned"][0]
        self.assertEqual(["BETA_STUDY", "DELTA_STUDY"],
                         unassigned["study_ids"])

    def test_gaps_and_overlaps_name_the_repeated_and_missing_work(self):
        gaps = self.payload["gaps"]
        self.assertEqual(["ALPHA_STUDY", "BETA_STUDY"],
                         [row["id"] for row in gaps["missed_marks"]])
        self.assertEqual(["GAMMA_STUDY"],
                         [row["id"] for row in gaps["open"]])
        self.assertEqual(["BETA_STUDY"],
                         [row["id"] for row in gaps["negative"]])
        self.assertEqual(["DELTA_STUDY", "GAMMA_STUDY"],
                         gaps["no_test_ref"])
        self.assertEqual(["DELTA_STUDY"], gaps["no_code_ref"])
        self.assertEqual(["DELTA_STUDY", "GAMMA_STUDY"],
                         gaps["no_lean_ref"])
        overlaps = self.payload["overlaps"]
        self.assertEqual(
            [["ALPHA_STUDY", "BETA_STUDY"]],
            [group["studies"] for group in overlaps["same_code"]])
        self.assertEqual(
            [["ALPHA_STUDY", "BETA_STUDY"]],
            [group["studies"] for group in overlaps["same_test"]])
        pairs = overlaps["close_questions"]
        self.assertEqual(1, len(pairs))
        self.assertEqual(("ALPHA_STUDY", "BETA_STUDY"),
                         (pairs[0]["a"], pairs[0]["b"]))
        self.assertEqual(pairs[0]["shared"], pairs[0]["shorter"])

    def test_the_markdown_has_the_views(self):
        text = ov.render_markdown(self.payload)
        for heading in ("# GLM study overview", "## By area", "## By theme",
                        "## Studies", "## Gaps",
                        "## Repetition and overlap"):
            self.assertIn(heading, text)
        self.assertIn("ALPHA_STUDY", text)
        self.assertIn("alpha-row: The alpha row", text)

    def test_the_area_label_matches_the_rule_and_names_multi_area(self):
        manifests = {
            "MULTI_STUDY": _manifest(
                "MULTI_STUDY", 1, "The multi note",
                code=["reasoning/z.py", "evaluation/a.py"]),
        }
        payload = ov.build_overview(manifests, [])
        self.assertEqual("evaluation", payload["studies"][0]["area"])
        self.assertEqual(1, payload["totals"]["multi_area_studies"])
        text = ov.render_markdown(payload)
        self.assertIn("alphabetically first cited code file", text)
        self.assertIn("1 studies do", text)

    def test_markdown_does_not_claim_identical_questions_are_duplicate_work(self):
        text = ov.render_markdown(self.payload)
        self.assertIn("1 pairs; 1 with identical question text", text)
        self.assertIn("not duplicate work", text)
        self.assertIn("Same text", text)


class TestTheT14Fixes(unittest.TestCase):
    """One focused test for each T14 named defect."""

    def test_unaccounted_marks_are_totaled_and_listed_in_gaps(self):
        manifests = {
            "OPEN_STUDY": _manifest(
                "OPEN_STUDY", 4, "The open note",
                marks={"declared": ["M1", "M2", "M3"], "met": ["M1"],
                       "missed": ["M3"], "amended": []}),
        }
        payload = ov.build_overview(manifests, [])
        marks = payload["totals"]["marks"]
        self.assertEqual({"declared": 3, "met": 1, "missed": 1,
                          "unaccounted": 1}, marks)
        self.assertEqual(
            [{"id": "OPEN_STUDY", "phase": 4, "marks": ["M2"]}],
            payload["gaps"]["unaccounted_marks"])
        self.assertIn("Unaccounted marks (1 studies)",
                      ov.render_markdown(payload))

    def test_a_stray_manifest_key_is_reported(self):
        manifests = {"STRAY_STUDY": _manifest("STRAY_STUDY", 1, "Stray")}
        manifests["STRAY_STUDY"]["Stray key"] = "text"
        payload = ov.build_overview(manifests, [])
        self.assertEqual(
            [{"id": "STRAY_STUDY", "keys": ["Stray key"]}],
            payload["gaps"]["extra_keys"])
        self.assertIn("Unknown manifest keys (1 studies)",
                      ov.render_markdown(payload))

    def test_shared_lists_keep_every_tie_at_the_cutoff(self):
        manifests = {}
        for index in range(ov.TOP_SHARED + 3):
            sid = f"S{index:02d}_STUDY"
            manifests[sid] = _manifest(
                sid, 1, f"Study {index}", code=[f"reasoning/m{index:02d}.py"])
        payload = ov.build_overview(manifests, [])
        shared = payload["overlaps"]["shared_code"]
        self.assertEqual(ov.TOP_SHARED + 3, len(shared))
        self.assertEqual(1, len({row["studies"] for row in shared}))
        self.assertIn("reasoning/m22.py",
                      [row["ref"] for row in shared])
        text = ov.render_markdown(payload)
        self.assertIn("ties included", text)
        self.assertIn("Every tie at the cutoff is included.", text)

    def test_close_pairs_mark_identical_question_text(self):
        question = ("Does the alpha rule hold always today across test "
                    "limit guessed answer note?")
        manifests = {
            "ONE_STUDY": _manifest("ONE_STUDY", 1, "One", question=question),
            "TWO_STUDY": _manifest("TWO_STUDY", 2, "Two", question=question),
            "THREE_STUDY": _manifest(
                "THREE_STUDY", 3, "Three",
                question=question.replace("alpha", "beta")),
        }
        payload = ov.build_overview(manifests, [])
        pairs = payload["overlaps"]["close_questions"]
        by_pair = {(pair["a"], pair["b"]): pair["identical"]
                   for pair in pairs}
        self.assertTrue(by_pair[("ONE_STUDY", "TWO_STUDY")])
        self.assertFalse(by_pair[("ONE_STUDY", "THREE_STUDY")])


class TestTheCommand(unittest.TestCase):
    """The command reads the real tree and writes nothing unless asked."""

    def test_no_file_is_written_by_default(self):
        out = io.StringIO()
        with tempfile.TemporaryDirectory() as tmp:
            previous = os.getcwd()
            os.chdir(tmp)
            try:
                with contextlib.redirect_stdout(out):
                    code = ov.main(["--json"])
                self.assertEqual([], list(Path(tmp).iterdir()))
            finally:
                os.chdir(previous)
        self.assertEqual(0, code)
        payload = json.loads(out.getvalue())
        self.assertEqual(len(load_manifests()), payload["totals"]["studies"])
        self.assertEqual([], payload["work_unknown_studies"])
        self.assertEqual([], payload["work_theme_overlaps"])
        self.assertEqual([], payload["gaps"]["extra_keys"])

    def test_write_creates_only_the_named_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "overview.md"
            code = ov.main(["--write", str(target)])
            self.assertEqual(0, code)
            self.assertEqual(["overview.md"],
                             sorted(path.name for path in Path(tmp).iterdir()))
            text = target.read_text(encoding="utf-8")
            self.assertTrue(text.startswith("# GLM study overview\n"))
            self.assertIn("## Studies", text)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
