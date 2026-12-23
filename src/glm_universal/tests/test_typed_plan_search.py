"""Tests for the plan search's licence rule said as GLM-BAT (Phase 393).

*Created 20 December 2026.*

*Last altered 23 December 2026 (Phase 480: the sky question now carries the
`source-refusal` plan and is named as a refusal, so the fallthrough control is
`how tall is mount everest?`).*

*Last altered 22 December 2026 (Phase 458, STALE_PLAN_SEARCH_STUDY): the
`STILL` list named the substrate probability question at rate 1/5, which
is now said as one admitted certificate step; `STILL` keeps only
`factorise 2199023255552` (above the 10^12 factorise chain bound) and the
probability question and its value are pinned in the same test.*

These tests pin the marks of ``studies/CARRIED_READ_STUDY.md`` §7.37:

* the six declared questions (two answered, one ambiguous and three
  refused) are said with one certificate step computed at step 1 and no
  carried step, and the plan search's own verdict;
* a lie at the last step of each said question is refused at step 1;
* no answer moves with the gate on and off;
* a fallthrough and a value GLM-BAT cannot say have no search chain, the
  one plan still outside the slice (`factorise 2199023255552`) returns no
  plan chain, and the substrate probability question at rate 1/5 has an
  admitted one-step certificate chain;
* a wrong record (only one licensed value for an ambiguous verdict, two
  different licensed values for an answered verdict, one licensed value
  for a refused verdict) halts at exit 2;
* every said program fits the stage budget.
"""

from __future__ import annotations

from dataclasses import replace

import pytest

from glm_universal.reasoning import planner_ladder as pl
from glm_universal.reasoning import typed_ladder as tl
from glm_universal.reasoning.stepwise_script import Chain
from glm_universal.runtime import semantic_plan as SP
from glm_universal.runtime.session import GeometricSession

QUESTIONS = (
    ("does energy have the same dimensions as torque?",
     "answered", "True"),
    ("what is 7 divided by 0?", "refused", "refused"),
    ("is 3/2 prime?", "refused", "refused"),
    ("convert 3 metres to kilograms", "refused", "refused"),
    ("what is the atomic weight of carbon?",
     "answered", "12011/1000 (= 12.011)"),
    ("describe speed_of_light", "answered", "describe=speed_of_light"),
)
UNSAID = (
    "how tall is mount everest?",
    "what does velocity mean?",
)
STILL = (
    "factorise 2199023255552",  # above the 10^12 factorise chain bound
)
SAID = (
    ("what is the probability that the golay decoder is right at a "
     "bit-flip rate of 1/5",
     "15727414323707904/59604644775390625"),
)


@pytest.fixture(scope="module")
def session():
    return GeometricSession()


@pytest.fixture(scope="module")
def checked(session):
    out = []
    for text, verdict, value in QUESTIONS:
        p = SP.plan_question(session, text)
        assert p.verdict == verdict, text
        out.append((text, verdict, value, p, tl.search_check(p)))
    return out


def test_every_declared_verdict_is_computed(checked):
    # T1, T2 and P1.
    assert len(checked) == 6
    for text, _verdict, value, _p, r in checked:
        assert r is not None, text
        assert r["admitted"], (text, r["drift"], r["exit"], r["error"])
        assert r["carried"] == [], text
        assert r["computed"] == [1], text
        assert r["last_computed"], text
        assert [s.op for s in r["chain"].steps] == ["certificate"], text
        assert r["chain"].steps[-1].value == value, text
        assert r["machine_steps"] <= pl.BUDGET, text


def test_a_lie_at_the_last_step_is_refused_at_step_one(checked):
    # T3.
    for text, _verdict, _value, _p, r in checked:
        lie = tl.typed_lie(r["chain"])
        assert lie is not None, text
        lc = pl.check_chain(lie, say=False, read=True)
        assert not lc["admitted"], text
        assert lc["first_drift"] == 1, text
        assert not lc["promoted"], text


def test_no_answer_moves_with_the_gate_on_or_off(session):
    # T4.
    def run():
        out = []
        for text, _verdict, _value in QUESTIONS:
            sol = SP.ask_planned(session, text)
            out.append((text, sol.ok, sol.answer, sol.error,
                        tuple(sorted((sol.expected or {}).items()))))
        return out

    tl.ON = True
    try:
        on = run()
        tl.ON = False
        off = run()
    finally:
        tl.ON = True
    assert len(on) == 6
    assert on == off


def test_the_questions_outside_the_slice_have_no_search_chain(session):
    # C1.
    for text in UNSAID:
        p = SP.plan_question(session, text)
        assert tl.search_chain(p) is None, text
        assert tl.search_check(p) is None, text
    for text in STILL:
        p = SP.plan_question(session, text)
        assert tl.plan_chain(p, session=session) is None, text
        assert tl.plan_check(p, session=session) is None, text
    # The probability question left STILL in Phase 458: the plan search now
    # says it as one admitted certificate step.
    for text, value in SAID:
        p = SP.plan_question(session, text)
        assert p.verdict == "answered", text
        r = tl.plan_check(p, session=session)
        assert r is not None, text
        assert r["admitted"], (text, r["exit"], r["drift"])
        assert [s.op for s in r["chain"].steps] == ["certificate"], text
        assert r["chain"].steps[-1].value == value, text


def test_a_wrong_record_is_refused(session):
    # C2: an ambiguous verdict with one licensed value, an answered verdict
    # with two different licensed values, and a refused verdict with one.
    def bad(text, change):
        p = SP.plan_question(session, text)
        chain = tl.search_chain(p)
        last = chain.steps[-1]
        detail = dict(last.detail)
        change(detail)
        bad_chain = Chain(chain.question, tuple(
            replace(s, detail=detail) if s.index == last.index else s
            for s in chain.steps), chain.kind, chain.notes)
        c = pl.check_chain(bad_chain, say=False, read=True)
        assert c["status"] == "halted", (text, c["status"])
        assert c["exit"] == 2, (text, c["exit"])
        assert not c["admitted"], text

    bad("does energy have the same dimensions as torque?",
        lambda d: d.update(licensed=("True", "False")))
    bad("what is the atomic weight of carbon?",
        lambda d: d.update(licensed=("12011/1000 (= 12.011)", "1")))
    bad("what is 7 divided by 0?",
        lambda d: d.update(licensed=("True",)))
