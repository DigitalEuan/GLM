"""Tests for ``glm_universal.session`` -- the round's brief.

*Created 4 December 2026 (the agent-development round).*

*Last altered 2 January 2027 (Phase 621: the repository's active row is now
`supplied-items`, so the card pin follows the live register).*

*Last altered 1 January 2027 (Phase 591: the repository's active row was then
`frame-operators`, so the card pin followed the live register).*

*Last altered 28 December 2026 (T12: the repository's active row was then
`rule-induction`, and Q-003 is the open question the card names).*

*Last altered 17 December 2026 (Phase 317: the structured task card, decisions
and open questions in the work register, and the brief's CURRENT TASK CARD).*

*Last altered 17 December 2026 (Phase 318 review: the repository card test checks
the open question Q-004 now that Q-001 is answered).*

*Last altered 12 December 2026 (the owner's hold: a held tree makes the hold the
brief's next action, and no gate command is printed with a line to take).*

Every test injects what it reads: a small ``STATUS.md``, a small register and a
small set of manifests.  No test depends on the real To-Do list, the real
register or the corpus growing or shrinking, except the last, which asks the
repository's own register to hold against its own ``STATUS.md`` -- that is the
invariant the round has to keep true.
"""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from glm_universal import session as ss
from glm_universal.corpus import study_index as si

STATUS = """# Status

## 1. Where the work stands

Section one is not the To-Do list.

## 2. To Do

### 2.1 The next rounds

1. **Alpha line** (left by Phase 1; the body runs on
   for two lines and is prose, not a field).
2. **Beta line** left by Phase 2.

**0a. The platform plan** The owner's instruction.

### 2.2 Smaller follow-ups

* **Gamma small one** left by a closed study.

### 2.3 Waiting on the owner

* **Run the build** on a machine with Lean.

## 3. Closing a run

1. **Not an item** outside section two.
"""


def _manifest(sid, title, status="closed", faculty="derivation",
              missed=(), met=("M1",), lean_missing=(), lean_held=()):
    return {
        "schema": "glm-study-manifest/v1", "id": sid, "phase": 1,
        "title": title, "status": status, "question": title, "verdict": "Yes.",
        "faculty": faculty,
        "marks": {"declared": ["M1", "M2"], "met": list(met),
                  "missed": list(missed), "amended": []},
        "follow_ups": [], "predecessors": [], "successors": [],
        "file_refs": {
            "prose": sid + ".md", "code": [], "test": [], "lean": [],
            "lean_held": list(lean_held), "lean_missing": list(lean_missing),
            "missing": [], "wheel": [],
        },
    }


MANIFESTS = {
    "ALPHA_STUDY": _manifest("ALPHA_STUDY", "The alpha reading",
                             missed=("M2",), lean_missing=("AlphaLean",)),
    "BETA_STUDY": _manifest("BETA_STUDY", "The beta reading"),
    "GAMMA_STUDY": _manifest("GAMMA_STUDY", "The gamma reading",
                             status="negative", lean_held=("GammaLean",)),
}
INDEX = si.StudyIndex(MANIFESTS)

ENV = {"python": "3.12.3", "interpreter": "/usr/bin/python3", "yaml": True,
       "pytest": True, "lean": False, "venv": True,
       "venv_python": ".venv/bin/python"}

TREE = {"corpus": {"state": "unchanged", "at": "2026-12-04T00:00:00Z"},
        "signoff": {"schema": 6, "units": 184, "statuses": {"passed": 184},
                    "last_signed": "2026-12-04T00:00:00Z"}}


def _row(row_id, title, stage="ready", studies=("ALPHA_STUDY",),
         marker="1", section="2.1", next_step="the next step"):
    return {"id": row_id, "marker": marker, "title": title,
            "section": section, "stage": stage, "studies": list(studies),
            "read": "STATUS.md §2.1 item 1", "next": next_step, "way": ""}


def _register(items=None, waiting=None):
    return {
        "schema": "glm-work/v1",
        "last_altered": "4 December 2026",
        "items": items if items is not None else [
            _row("alpha", "Alpha line"),
            _row("beta", "Beta line", marker="2", studies=("BETA_STUDY",)),
        ],
        "waiting": waiting if waiting is not None else [
            {"id": "build", "title": "Run the build", "section": "2.3",
             "way": "owner", "studies": [], "next": "then send the log"},
        ],
    }


def _structured_register():
    register = _register()
    register["last_altered"] = "17 December 2026"
    register["active_task"] = {
        "row": "alpha",
        "phase": 317,
        "focus": "Build the task card",
        "next_action": "Run the focused check",
        "files": ["WORK.yaml", "src/glm_universal/session.py"],
        "checks": ["pytest src/glm_universal/tests/test_session.py"],
    }
    register["decisions"] = [
        {"id": "D-1", "date": "17 December 2026", "row": "alpha",
         "decision": "Use structured fields", "why": "one place"},
    ]
    register["open_questions"] = [
        {"id": "Q-1", "date": "17 December 2026", "row": "alpha",
         "question": "Which row comes next?", "needs": "session",
         "status": "open"},
        {"id": "Q-2", "date": "17 December 2026", "row": "alpha",
         "question": "An answered question", "needs": "owner",
         "status": "answered"},
    ]
    return register


class StatusTodoTest(unittest.TestCase):
    def test_reads_only_section_two(self):
        doc = ss.status_todo(STATUS)
        titles = [item["title"] for item in doc["items"]]
        self.assertIn("Alpha line", titles)
        self.assertIn("Beta line", titles)
        self.assertIn("The platform plan", titles)
        self.assertIn("Gamma small one", titles)
        self.assertIn("Run the build", titles)
        self.assertNotIn("Not an item", titles)

    def test_marks_the_subsections_and_the_markers(self):
        doc = ss.status_todo(STATUS)
        by_title = {item["title"]: item for item in doc["items"]}
        self.assertEqual(by_title["Alpha line"]["section"], "2.1")
        self.assertEqual(by_title["Alpha line"]["marker"], "1")
        self.assertEqual(by_title["The platform plan"]["marker"], "0a")
        self.assertEqual(by_title["Run the build"]["section"], "2.3")
        self.assertEqual(doc["counts"]["2.1"], 3)
        self.assertEqual(len(doc["questions"]), 3)
        self.assertEqual(len(doc["waiting"]), 1)

    def test_a_wrapped_title_is_read_whole_and_points_at_its_line(self):
        doc = ss.status_todo(STATUS)
        item = [i for i in doc["items"] if i["title"] == "Alpha line"][0]
        self.assertIn("left by Phase 1", item["lead"])
        self.assertGreater(item["line"], 0)


class RegisterTest(unittest.TestCase):
    def test_a_clean_register_has_no_problems(self):
        self.assertEqual(ss.validate_register(_register()), [])

    def test_a_bad_stage_is_named(self):
        register = _register([_row("alpha", "Alpha line", stage="soon")])
        problems = ss.validate_register(register)
        self.assertTrue(any("stage 'soon'" in p for p in problems), problems)

    def test_a_duplicate_id_is_named(self):
        register = _register([_row("alpha", "Alpha line"),
                              _row("alpha", "Beta line")])
        problems = ss.validate_register(register)
        self.assertTrue(any("'alpha' is used 2 times" in p for p in problems),
                        problems)

    def test_a_row_with_no_next_step_is_named(self):
        register = _register([_row("alpha", "Alpha line", next_step="")])
        problems = ss.validate_register(register)
        self.assertTrue(any("nothing about what is next" in p for p in problems),
                        problems)

    def test_an_unknown_schema_is_named(self):
        register = _register()
        register["schema"] = "glm-work/v0"
        self.assertTrue(any("not 'glm-work/v1'" in p
                            for p in ss.validate_register(register)))


class TheJoinTest(unittest.TestCase):
    def test_a_status_item_with_no_row_is_named(self):
        doc = ss.status_todo(STATUS)
        problems = ss.register_problems(
            _register([_row("alpha", "Alpha line")]), status=doc)
        self.assertTrue(any("Beta line" in p and "has no register row" in p
                            for p in problems), problems)

    def test_a_row_with_no_status_item_is_named(self):
        doc = ss.status_todo(STATUS)
        register = _register([
            _row("alpha", "Alpha line"),
            _row("beta", "Beta line", marker="2"),
            _row("platform", "The platform plan", marker="0a"),
            _row("gone", "A line the status closed"),
        ])
        problems = ss.register_problems(register, status=doc)
        self.assertTrue(any("'gone' is not an item" in p or
                            "gone is not an item" in p for p in problems),
                        problems)

    def test_a_study_with_no_manifest_is_named(self):
        doc = ss.status_todo(STATUS)
        register = _register([
            _row("alpha", "Alpha line"),
            _row("beta", "Beta line", marker="2", studies=("NO_SUCH_STUDY",)),
            _row("platform", "The platform plan", marker="0a"),
        ])
        problems = ss.register_problems(register, status=doc, index=INDEX)
        self.assertTrue(any("NO_SUCH_STUDY" in p for p in problems), problems)

    def test_matching_ignores_case_and_punctuation(self):
        doc = ss.status_todo(STATUS)
        register = _register([
            _row("alpha", "ALPHA line,"),
            _row("beta", "Beta line", marker="2"),
            _row("platform", "The platform plan", marker="0a"),
        ])
        self.assertEqual(ss.register_problems(register, status=doc), [])


class NextActionTest(unittest.TestCase):
    def test_missing_pyyaml_comes_before_everything(self):
        env = dict(ENV, yaml=False)
        actions = ss._actions(env, TREE, [_row("alpha", "Alpha line")],
                              _register()["waiting"], {})
        self.assertEqual([a["kind"] for a in actions], ["setup"])
        self.assertTrue(any("pip install" in c
                            for c in actions[0]["commands"]))

    def test_a_moved_corpus_comes_before_taking_a_line(self):
        tree = {"corpus": {"state": "moved", "at": "2026-11-16T00:00:00Z"},
                "signoff": {}}
        actions = ss._actions(ENV, tree, [_row("alpha", "Alpha line")], [], {})
        self.assertEqual(actions[0]["kind"], "gate")
        self.assertIn("--refresh", actions[0]["commands"][0])
        self.assertEqual(actions[1]["kind"], "take")

    def test_a_held_tree_makes_the_hold_the_next_action(self):
        tree = {"corpus": {"state": "locked", "at": "2026-12-12T00:00:00Z",
                           "by": "the owner",
                           "why": "the standing checks cost the round"},
                "signoff": {}}
        actions = ss._actions(ENV, tree, [_row("alpha", "Alpha line")], [],
                              {}, caches=["stale: `x --write`"])
        self.assertEqual(actions[0]["kind"], "held")
        self.assertIn("ask before running one",
                      actions[0]["why"].lower())
        self.assertNotIn("gate", [a["kind"] for a in actions])
        self.assertNotIn("caches", [a["kind"] for a in actions])
        take = [a for a in actions if a["kind"] == "take"][0]
        self.assertNotIn("--check", " ".join(take["commands"]))

    def test_the_first_ready_row_is_taken(self):
        rows = [_row("alpha", "Alpha line"),
                _row("beta", "Beta line", marker="2")]
        actions = ss._actions(ENV, TREE, rows, [], {})
        take = [a for a in actions if a["kind"] == "take"][0]
        self.assertEqual(take["id"], "alpha")
        self.assertIn("navigate", " ".join(take["commands"]))
        self.assertIn("brief --check", " ".join(take["commands"]))

    def test_a_parked_or_owner_row_is_not_taken(self):
        rows = [_row("ties", "Ties", stage="parked"),
                _row("build", "Build", stage="blocked-owner")]
        actions = ss._actions(ENV, TREE, rows, _register()["waiting"], {})
        kinds = [a["kind"] for a in actions]
        self.assertNotIn("take", kinds)
        self.assertIn("owner", kinds)

    def test_the_lean_limit_and_the_debt_are_stated(self):
        studies = {"available": True, "lean_owed": 55,
                   "lean_files": {"AlphaLean": [["ALPHA_STUDY", "missing"]]}}
        actions = ss._actions(ENV, TREE, [_row("alpha", "Alpha line")], [],
                              studies)
        kinds = [a["kind"] for a in actions]
        self.assertIn("limit", kinds)
        self.assertIn("debt", kinds)


class BriefTest(unittest.TestCase):
    def _brief(self, **kwargs):
        return ss.brief(index=INDEX, register=_register(),
                        status=ss.status_todo(STATUS), tree=TREE, env=ENV,
                        intake=False, **kwargs)

    def test_the_brief_carries_every_face(self):
        data = self._brief()
        self.assertEqual(data["schema"], ss.WORK_SCHEMA)
        self.assertEqual(len(data["work"]["rows"]), 2)
        self.assertEqual(data["work"]["counts"]["ready"], 2)
        self.assertEqual(data["studies"]["studies"], 3)
        self.assertEqual(data["studies"]["with_missed_marks"], 1)
        self.assertEqual(data["studies"]["lean_owed"], 2)
        self.assertIn("NEXT ACTION", ss.render(data))
        self.assertIn("Alpha line", ss.render(data))

    def test_the_brief_is_json_serialisable(self):
        json.dumps(self._brief())

    def test_missed_marks_and_lean_citations_are_reported(self):
        data = self._brief()
        self.assertEqual(data["studies"]["missed"][0][0], "ALPHA_STUDY")
        self.assertIn("AlphaLean", data["studies"]["lean_files"])
        text = ss.render(data)
        self.assertIn("ALPHA_STUDY", text)
        self.assertIn("Lean owed", text)


def _filed_manifest(sid, title, *, code=(), test=(), lean=(),
                    lean_missing=(), lean_held=()):
    manifest = _manifest(sid, title, lean_missing=lean_missing,
                         lean_held=lean_held)
    manifest["file_refs"].update({"code": list(code), "test": list(test),
                                  "lean": list(lean)})
    return manifest


FILED = {
    "LEECH_STUDY": _filed_manifest(
        "LEECH_STUDY", "The Leech lattice rungs",
        code=("reasoning/higher_lattices.py",),
        test=("tests/test_higher_lattices.py",),
        lean=("RequestProject/GLM/HigherLattices.lean",),
        lean_missing=("RequestProject/GLM/BW32.lean",)),
    "SPECTRUM_STUDY": _filed_manifest(
        "SPECTRUM_STUDY", "The Leech spectrum control"),
}
FILED_INDEX = si.StudyIndex(FILED)


class _Decl:
    """The three fields of ``lean_address.Declaration`` a context reads."""

    def __init__(self, name, file="RequestProject/GLM/X.lean", line=1,
                 kind="theorem", statement="statement"):
        self.name = name
        self.file = file
        self.line = line
        self.kind = kind
        self.statement = statement


DECLS = [
    _Decl("GLM.Lattice.leech_spanning", line=40,
          statement="the minimal vectors span the Leech lattice"),
    _Decl("GLM.Lattice.leech_kissing", line=88,
          statement="the kissing number is 196560"),
    _Decl("GLM.AdversarialDialogue.head_set"),
    _Decl("GLM.Golay.design"),
]

NAV = {
    "question": "leech lattice",
    "content_words": ["leech", "lattice"],
    "studies": [
        {"id": "LEECH_STUDY", "title": "The Leech lattice rungs",
         "status": "measured", "verdict": "Every rung built.",
         "question": "leech lattice", "matched": ["leech", "lattice"],
         "shared": "1", "shared_words": 2, "covering": True,
         "files": {"lean": ["RequestProject/GLM/HigherLattices.lean"],
                   "lean_missing": ["RequestProject/GLM/BW32.lean"],
                   "code": ["reasoning/higher_lattices.py"],
                   "test": ["tests/test_higher_lattices.py"]},
         "marks": {"met": ["M1"], "missed": ["M2"]}},
    ],
    "studies_matched": 1,
    "sections": [{"address": "SYSTEM.md#The lattice rungs",
                  "document": "SYSTEM.md", "heading": "The lattice rungs",
                  "overlap": "3", "squared_distance": 4}],
    "sections_matched": 12,
    "sections_shared": 12,
    "sections_complete": True,
    "reuse": {"lean": ["RequestProject/GLM/HigherLattices.lean"]},
    "covering": ["LEECH_STUDY"],
    "gaps": [{"study": "LEECH_STUDY", "lean": "RequestProject/GLM/BW32.lean",
              "kind": "lean_missing"}],
}


class WhatAlreadyExistsTest(unittest.TestCase):
    """The brief must say what the tree already holds, not only what is open."""

    def test_the_shelf_names_the_files_a_row_already_wrote(self):
        shelf = ss.shelf([_row("leech", "The Leech lattice rungs",
                               studies=("LEECH_STUDY",))], FILED_INDEX)
        self.assertEqual(len(shelf), 1)
        study = shelf[0]["studies"][0]
        self.assertEqual(study["id"], "LEECH_STUDY")
        self.assertEqual(study["files"]["lean"], 1)
        self.assertEqual(study["files"]["code"], 1)
        self.assertEqual(study["files"]["test"], 1)
        self.assertEqual(study["lean_owed"], ["RequestProject/GLM/BW32.lean"])
        self.assertEqual(study["marks"], "1/2")
        self.assertIn("RequestProject/GLM/HigherLattices.lean",
                      study["in_place"]["lean"])

    def test_a_finished_row_is_not_on_the_shelf(self):
        rows = [_row("leech", "The Leech lattice rungs", stage="done"),
                _row("leech2", "Another", stage="measured")]
        self.assertEqual(ss.shelf(rows, FILED_INDEX), [])

    def test_a_manifest_with_nothing_named_is_still_listed(self):
        shelf = ss.shelf([_row("spectrum", "The spectrum",
                               studies=("NO_SUCH_STUDY",))], FILED_INDEX)
        self.assertEqual(shelf, [])  # no study of that row has a manifest

    def test_a_declaration_whose_name_carries_the_words_is_named(self):
        found, total = ss.lean_matches("leech lattice", declarations=DECLS)
        self.assertEqual(total, 2)
        self.assertEqual([d["name"] for d in found],
                         ["GLM.Lattice.leech_kissing",
                          "GLM.Lattice.leech_spanning"])
        self.assertEqual(found[0]["file"], "RequestProject/GLM/X.lean")
        self.assertEqual(found[0]["line"], 88)

    def test_a_name_is_split_on_dots_and_capitals(self):
        found, _ = ss.lean_matches("head set", declarations=DECLS)
        self.assertEqual([d["name"] for d in found],
                         ["GLM.AdversarialDialogue.head_set"])

    def test_a_question_of_stop_words_matches_nothing(self):
        found, total = ss.lean_matches("the of and", declarations=DECLS)
        self.assertEqual((found, total), ([], 0))

    def test_the_context_brings_forward_studies_sections_lean_and_the_row(self):
        about = ss.context("leech lattice", index=FILED_INDEX, nav=NAV,
                           register=_register([_row("leech", "The Leech "
                                                    "lattice rungs",
                                                    studies=("LEECH_STUDY",))]),
                           declarations=DECLS, intake=False)
        self.assertEqual([s["id"] for s in about["studies"]], ["LEECH_STUDY"])
        self.assertEqual(about["covering"], ["LEECH_STUDY"])
        self.assertEqual(about["sections"][0]["address"],
                         "SYSTEM.md#The lattice rungs")
        self.assertEqual([d["name"] for d in about["lean"]],
                         ["GLM.Lattice.leech_kissing",
                          "GLM.Lattice.leech_spanning"])
        self.assertEqual([r["id"] for r in about["register"]], ["leech"])
        self.assertEqual(about["register"][0]["named"], ["LEECH_STUDY"])
        self.assertEqual(about["gaps"][0]["lean"], "RequestProject/GLM/BW32.lean")

    def test_a_row_is_matched_by_its_title_when_no_study_is_named(self):
        about = ss.context("leech lattice", index=FILED_INDEX, nav=NAV,
                           register=_register([_row("lattices",
                                                    "The Leech lattice work",
                                                    studies=("BETA_STUDY",))]),
                           declarations=[], intake=False)
        self.assertEqual([r["id"] for r in about["register"]], ["lattices"])
        self.assertEqual(about["register"][0]["named"], [])

    def test_the_context_text_states_what_is_in_place(self):
        about = ss.context("leech lattice", index=FILED_INDEX, nav=NAV,
                           register=_register(), declarations=DECLS, intake=False)
        text = ss.render_context(about)
        self.assertIn("WHAT ALREADY EXISTS  leech lattice", text)
        self.assertIn("studies    1 bear on it", text)
        self.assertIn("in place: lean RequestProject/GLM/HigherLattices.lean", text)
        self.assertIn("Lean owed: RequestProject/GLM/BW32.lean", text)
        self.assertIn("documents  12 sections share a word", text)
        self.assertIn("SYSTEM.md#The lattice rungs", text)
        self.assertIn("Lean       2 declarations carry the words", text)

    def test_a_radius_with_no_shared_word_says_so(self):
        #  The shortlist is by address distance, so a section within the
        #  radius need not contain the question's words; the text must not
        #  claim a word overlap the measurement did not find.
        nav = dict(NAV)
        nav["sections_shared"] = 0
        about = ss.context("leech lattice", index=FILED_INDEX, nav=nav,
                           register=_register(), declarations=[], intake=False)
        text = ss.render_context(about)
        self.assertIn("no section shares a word with it; 12 sections", text)
        self.assertNotIn("12 sections share a word", text)

    def test_brief_about_carries_the_context_and_renders_it(self):
        register = _register([_row("leech", "The Leech lattice rungs",
                                   studies=("LEECH_STUDY",))])
        data = ss.brief(index=FILED_INDEX, register=register,
                        status=ss.status_todo(STATUS), tree=TREE, env=ENV,
                        intake=False, about="leech lattice", nav=NAV,
                        declarations=DECLS)
        self.assertEqual(data["about"]["studies"][0]["id"], "LEECH_STUDY")
        text = ss.render(data)
        self.assertIn("WHAT ALREADY EXISTS", text)
        self.assertIn("ALREADY IN PLACE", text)
        json.dumps(data)

    def test_the_take_action_asks_for_the_context_first(self):
        data = ss.brief(index=INDEX, register=_register(),
                        status=ss.status_todo(STATUS), tree=TREE, env=ENV,
                        intake=False)
        take = [a for a in data["actions"] if a["kind"] == "take"]
        self.assertEqual(len(take), 1)
        self.assertIn("brief --about", take[0]["commands"][0])
        self.assertIn("Alpha line", take[0]["commands"][0])

    def test_the_shelf_reaches_the_text_brief(self):
        register = _register([_row("leech", "The Leech lattice rungs",
                                   studies=("LEECH_STUDY",))])
        data = ss.brief(index=FILED_INDEX, register=register,
                        status=ss.status_todo(STATUS), tree=TREE, env=ENV,
                        intake=False)
        text = ss.render(data)
        self.assertIn("ALREADY IN PLACE", text)
        self.assertIn("files:", text)

    def test_the_parser_takes_about(self):
        args = ss._parser().parse_args(["--about", "the leech lattice"])
        self.assertEqual(args.about, "the leech lattice")


class TaskCardTest(unittest.TestCase):
    def test_the_structured_register_has_no_problems(self):
        self.assertEqual(ss.validate_register(_structured_register()), [])

    def test_the_card_carries_the_active_task_and_its_entries(self):
        data = ss.brief(index=INDEX, register=_structured_register(),
                        status=ss.status_todo(STATUS), tree=TREE, env=ENV,
                        intake=False)
        card = data["task_card"]
        self.assertEqual(card["row"], "alpha")
        self.assertEqual(card["phase"], 317)
        self.assertEqual(card["focus"], "Build the task card")
        self.assertEqual(card["next_action"], "Run the focused check")
        self.assertEqual(card["files"],
                         ["WORK.yaml", "src/glm_universal/session.py"])
        self.assertEqual(card["checks"],
                         ["pytest src/glm_universal/tests/test_session.py"])
        self.assertEqual([d["id"] for d in card["decisions"]], ["D-1"])
        self.assertEqual([q["id"] for q in card["open_questions"]],
                         ["Q-1"])
        text = ss.render(data)
        self.assertIn("CURRENT TASK CARD", text)
        self.assertIn("phase: 317", text)
        self.assertIn("focus: Build the task card", text)
        self.assertIn("D-1", text)
        self.assertIn("Q-1", text)
        self.assertNotIn("Q-2", text)

    def test_an_older_register_still_gets_a_card_from_its_first_ready_row(self):
        data = ss.brief(index=INDEX, register=_register(),
                        status=ss.status_todo(STATUS), tree=TREE, env=ENV,
                        intake=False)
        card = data["task_card"]
        self.assertEqual(card["row"], "alpha")
        self.assertEqual(card["focus"], "")
        self.assertEqual(card["decisions"], [])
        self.assertEqual(card["open_questions"], [])
        self.assertIn("CURRENT TASK CARD", ss.render(data))

    def test_an_unknown_active_row_is_named(self):
        register = _structured_register()
        register["active_task"]["row"] = "gone"
        problems = ss.validate_register(register)
        self.assertTrue(any("active_task row 'gone'" in p
                            for p in problems), problems)

    def test_missing_focus_and_next_action_are_named(self):
        register = _structured_register()
        register["active_task"] = {"row": "alpha", "phase": 317}
        problems = ss.validate_register(register)
        self.assertTrue(any("has no focus" in p for p in problems), problems)
        self.assertTrue(any("has no next_action" in p for p in problems), problems)

    def test_duplicate_decision_and_question_ids_are_named(self):
        register = _structured_register()
        register["decisions"].append(dict(register["decisions"][0]))
        register["open_questions"].append(dict(register["open_questions"][0]))
        problems = ss.validate_register(register)
        self.assertTrue(any("decisions id 'D-1' is used 2 times" in p
                            for p in problems), problems)
        self.assertTrue(any("open_questions id 'Q-1' is used 2 times" in p
                            for p in problems), problems)

    def test_question_fields_and_status_are_checked(self):
        register = _structured_register()
        entry = register["open_questions"][0]
        entry.pop("question")
        entry["status"] = "later"
        entry["needs"] = ""
        problems = ss.validate_register(register)
        self.assertTrue(any("has no question" in p for p in problems), problems)
        self.assertTrue(any("status 'later'" in p for p in problems), problems)
        self.assertTrue(any("has no needs" in p for p in problems), problems)

    def test_a_decision_must_have_its_text_and_date(self):
        register = _structured_register()
        register["decisions"][0].pop("decision")
        register["decisions"][0].pop("date")
        problems = ss.validate_register(register)
        self.assertTrue(any("has no decision" in p for p in problems), problems)
        self.assertTrue(any("has no date" in p for p in problems), problems)


class ReadFieldTest(unittest.TestCase):
    """A row says what to read; a document that moved must not be silent."""

    def test_the_field_is_split_into_file_names(self):
        names = ss._read_paths(
            "STATUS.md §2.1 item 0, §1b; studies/INTAKE_PIPELINE_STUDY.md")
        self.assertEqual(names, ["STATUS.md", "studies/INTAKE_PIPELINE_STUDY.md"])

    def test_a_bare_study_name_resolves_under_studies(self):
        names = ss._read_paths("TOOL_MACHINE_STUDY.md §7.4; FOLD_MACHINE_STUDY.md §7.4")
        self.assertEqual(names, ["TOOL_MACHINE_STUDY.md", "FOLD_MACHINE_STUDY.md"])

    def test_a_missing_document_is_named(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "STATUS.md").write_text("# Status\n", encoding="utf-8")
            (root / "studies").mkdir()
            (root / "studies" / "HERE_STUDY.md").write_text("x\n", encoding="utf-8")
            register = _register([
                _row("here", "Here line", studies=("HERE_STUDY",)),
                _row("gone", "Gone line", marker="2", studies=("HERE_STUDY",)),
            ])
            register["items"][1]["read"] = "GONE_STUDY.md §7.4"
            problems = ss.register_problems(register,
                                            status=ss.status_todo(STATUS),
                                            index=None, root=root)
            self.assertTrue(any("GONE_STUDY.md" in p and "not" in p
                                for p in problems), problems)
            self.assertFalse(any("'STATUS.md'" in p for p in problems), problems)

    def test_the_repository_reads_resolve(self):
        #  The real register's read: fields, against the real tree: the
        #  repository's own gate, not a fixture.
        import os
        if os.environ.get("GLM_SKIP_REPO_REGISTER"):
            self.skipTest("the repository register is not read here")
        missing = []
        from glm_universal import constants as C
        for row in ss.register_rows(ss.load_register()):
            missing.extend(f"{row['id']}: {name}" for name in
                           ss._read_missing(row.get("read") or "", C.REPOSITORY_ROOT))
        self.assertEqual(missing, [])


class TheRepositorysOwnRegisterTest(unittest.TestCase):
    @unittest.skipUnless(ss.environment_state()["yaml"],
                         "PyYAML is not installed")
    def test_the_register_holds_against_status_and_the_manifests(self):
        data = ss.brief(intake=False)
        self.assertEqual(data["problems"], [])
        self.assertGreater(len(data["work"]["rows"]), 0)
        self.assertGreater(data["studies"]["studies"], 0)

    @unittest.skipUnless(ss.environment_state()["yaml"],
                         "PyYAML is not installed")
    def test_the_repository_card_names_the_active_task_and_entries(self):
        data = ss.brief(intake=False)
        card = data["task_card"]
        self.assertEqual(card["row"], "supplied-items")
        self.assertTrue(card["focus"])
        self.assertTrue(card["next_action"])
        self.assertTrue(card["decisions"])
        self.assertTrue(card["open_questions"])
        text = ss.render(data)
        self.assertIn("CURRENT TASK CARD", text)
        self.assertIn("supplied-items", text)
        self.assertIn("D-001", text)
        self.assertIn("Q-003", text)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
