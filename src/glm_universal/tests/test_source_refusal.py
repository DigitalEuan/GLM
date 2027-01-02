"""Tests for the source-grounded reach refusal frame (Phase 480).

*Created 23 December 2026.*

These tests pin the marks of ``studies/CARRIED_READ_STUDY.md`` §7.48 part B:

* the five declared why-shaped sky wordings are refused by the typed
  planner's ``source-refusal`` frame as a named refusal whose message names
  the four declared source tables, their 184 rows and the question's
  content words;
* a grounded why question gets no plan from the frame and the answered
  control is unchanged;
* the refusal names a declared cause word (``no register``) of the held-out
  questions, so the held-out cause stays matched;
* the reach probe keeps 33 of 34 correct, 0 wrong and 1 refused on both
  sides, 34 of 34 stable, with the refusal read by the typed planner under
  plan ``source-refusal`` and empty faculty, and the grammar-alone probe
  stays at 2 of 34 correct, 1 wrong and 31 refused canonical (2 correct,
  0 wrong and 32 refused paraphrased; 31 stable).

*Last altered 2 January 2027 (Phase 619, GROUP_BLOCK_DERIVATION_STUDY: the
`group-block` derive plan moves `chem-group` from table to derive on both
sides, so `by_faculty` is derive 26 / table 4 on both sides while the reader
split stays typed planner 30 correct / 1 refused, nl composition 2, grammar 1
on both sides, `plans_named` stays 31 and 31, and the reach totals and the
named sky refusal are unchanged).*

*Last altered 2 January 2027 (Phase 618, RETURNS_DERIVATION_STUDY: the
`returns-derive` derive plan moves `prog-behaviour` from table to derive on
both sides, so `by_faculty` is derive 25 / table 5 on both sides while the
reader split stays typed planner 30 correct / 1 refused, nl composition 2,
grammar 1 on both sides, `plans_named` stays 31 and 31, and the reach totals
and the named sky refusal are unchanged).*

*Last altered 2 January 2027 (Phase 617, RUNG_COUNT_DERIVATION_STUDY: the
`rung-count` derive plan moves `prog-count` from table to derive on both
sides, so `by_faculty` is derive 24 / table 6 on both sides while the reader
split stays typed planner 30 correct / 1 refused, nl composition 2, grammar 1
on both sides, `plans_named` stays 31 and 31, and the reach totals and the
named sky refusal are unchanged).*

*Last altered 2 January 2027 (Phase 616, DIMENSION_DERIVATION_STUDY: the
`dimension-derive` plan moves the canonical `phys-dimension` answer from
nl composition to the typed planner, so canonical typed planner reads 30
correct / 1 refused and nl composition 2, paraphrased typed planner stays 30
correct / 1 refused and nl composition 2, `by_faculty` is derive 23 / table
7 on both sides, and `plans_named` is 31 and 31; the reach totals and the
named sky refusal are unchanged).*

*Last altered 2 January 2027 (Phase 615, TYPED_PLANNER_ORDINARY_STUDY: the
`prime-limit` and `law-derivation` plans move one ordinary field question and
the seven derivation-law answers to the typed planner with `derive` faculty,
so typed planner reads 29 and 30, `by_faculty` is derive 22 / table 7 and
8, and `plans_named` is 30 and 31, while the reach totals and the named sky
refusal are unchanged).*

*Last altered 30 December 2026 (T12: the `prog-python` probe now reaches the
program register through `tool source`, so its two wordings are counted under
`grammar` by `derive_dashboard.reader_of` -- a routed answer with no typed
plan -- which gives typed planner 22 and 23, grammar 1 on both sides,
`by_faculty` table 8 and `plans_named` 23 and 24).*
"""

from __future__ import annotations

import pytest

from glm_universal.evaluation.scored_sets import CAUSE_WORDS, EXPECTED_CAUSE
from glm_universal.reasoning import blockers as BL
from glm_universal.reasoning import derive_dashboard as DD
from glm_universal.runtime import semantic_plan as SP
from glm_universal.runtime.session import GeometricSession

WORDINGS = (
    ("why is the sky blue?", "sky, blue"),
    ("what makes the sky look blue?", "sky, blue"),
    ("what causes the blue colour of the sky?", "blue, colour, sky"),
    ("explain why the sky is blue", "sky, blue"),
    ("why does the sky appear blue during the day?", "sky, blue, day"),
)
SOURCES = ("4 declared source tables (184 rows: element, molecule, "
           "fixed_point, substance_point)")
GROUNDED = (
    "explain why Zr and Hf are so hard to separate chemically.",
    "why is water a liquid at room temperature?",
)


@pytest.fixture(scope="module")
def session():
    return GeometricSession()


def test_the_reach_refusal_is_source_grounded(session):
    # R1.
    sol = SP.ask_planned(session, "why is the sky blue?")
    assert not sol.ok
    assert sol.answer.startswith("refused: no register source explains")
    assert sol.error.startswith("no register source explains the question")
    payload = sol.payload
    assert payload["verdict"] == "refused"
    assert payload["named_refusal"] is True
    trace = payload["plan"]
    assert len(trace) == 1
    assert trace[0]["frame"] == "source-refusal"
    assert trace[0]["compute"] == "source-refusal"
    assert trace[0]["licensed"] is False
    assert trace[0]["faculty"] == ""
    assert SOURCES in sol.error
    assert "no row key or alias names any of the words sky, blue" in sol.error


def test_every_declared_why_wording_is_refused_with_the_source_census(
        session):
    # R1.
    for text, words in WORDINGS:
        sol = SP.ask_planned(session, text)
        assert not sol.ok, text
        assert sol.answer.startswith("refused: no register source "
                                     "explains the question"), text
        assert sol.payload["named_refusal"] is True, text
        assert sol.payload["verdict"] == "refused", text
        assert SOURCES in sol.error, text
        assert f"names any of the words {words}" in sol.error, text
        trace = sol.payload["plan"]
        assert [p["frame"] for p in trace] == ["source-refusal"], text
        assert trace[0]["faculty"] == "", text


def test_grounded_why_questions_are_not_read_by_the_frame(session):
    # R2.
    grounder = SP._grounder(session)
    for text in GROUNDED:
        plans = SP.candidate_plans(text, grounder)
        assert not any(p.compute == "source-refusal" for p in plans), text
        planned = SP.plan_question(session, text)
        assert not any(o.plan.compute == "source-refusal"
                       for o in planned.outcomes), text
    answered = SP.ask_planned(session, "what is the atomic number of gold?")
    assert answered.ok
    assert answered.expected["value"] == "79"
    assert "79" in answered.answer


def test_the_refusal_names_a_declared_cause(session):
    # R3.
    text = SP.ask_planned(session, "why is the sky blue?").answer.lower()
    assert "no register" in CAUSE_WORDS["no-register"]
    assert any(word in text for word in CAUSE_WORDS["no-register"])
    for key in ("p-nl-unknown-1", "p-nl-unknown-2", "p-nl-unknown-3"):
        assert EXPECTED_CAUSE[key] == "no-register"


def test_the_reach_figures_hold_with_the_named_refusal(session):
    # R2.
    got = DD.reach_on_the_question_path(session)
    assert got["canonical"] == {"correct": 33, "wrong": 0, "refused": 1}
    assert got["paraphrased"] == {"correct": 33, "wrong": 0, "refused": 1}
    assert got["stable"] == 34
    answers = got["answers"]
    assert answers["nl-unknown"] == {
        "canonical": {"surface": "planner", "reader": "typed planner",
                      "plan": "source-refusal", "faculty": ""},
        "paraphrased": {"surface": "planner", "reader": "typed planner",
                        "plan": "source-refusal", "faculty": ""}}
    assert got["by_reader"]["canonical"] == {
        "typed planner": {"correct": 30, "wrong": 0, "refused": 1},
        "nl composition": {"correct": 2, "wrong": 0, "refused": 0},
        "grammar": {"correct": 1, "wrong": 0, "refused": 0}}
    assert got["by_reader"]["paraphrased"] == {
        "typed planner": {"correct": 30, "wrong": 0, "refused": 1},
        "nl composition": {"correct": 2, "wrong": 0, "refused": 0},
        "grammar": {"correct": 1, "wrong": 0, "refused": 0}}
    assert got["by_frame"]["canonical"].get("source-refusal") == 1
    assert got["by_frame"]["paraphrased"].get("source-refusal") == 1
    assert got["by_faculty"]["canonical"] == {"derive": 26, "table": 4}
    assert got["by_faculty"]["paraphrased"] == {"derive": 26, "table": 4}
    assert got["plans_named"] == {"canonical": 31, "paraphrased": 31}


def test_the_grammar_alone_probe_is_unchanged(session):
    # R2: the frame lives in the typed planner, so the grammar alone moves
    # nothing.
    report = BL.run_probe(session)
    assert report["canonical"] == {"correct": 2, "wrong": 1, "refused": 31}
    assert report["paraphrased"] == {"correct": 2, "wrong": 0, "refused": 32}
    assert report["stable"] == 31
