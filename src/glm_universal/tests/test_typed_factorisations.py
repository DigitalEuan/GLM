"""Tests for the typed planner's factorise certificate plans (Phase 362).

*Created 18 December 2026.*

These tests pin the marks of ``studies/CARRIED_READ_STUDY.md`` §7.7:

* the eight declared factorise questions are said as chains: the literal read
  from the question, one ``certificate`` step computed with no carried step;
* the machine's value is the plan's own answer value;
* a lie at the last step of each said plan is refused at its step;
* a lie in the offered factors (wrong exponent, composite factor with the
  right product, or unsorted factors) stops the run at exit code 2;
* no answer moves with the gate on and off;
* factorise above 10^9 and an unsaid substrate fact still return no chain.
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
    ("factorise 1", "1"),
    ("factorise 4", "2^2"),
    ("factorise 12", "2^2,3^1"),
    ("factorise 91", "7^1,13^1"),
    ("factorise 97", "97^1"),
    ("factorise 360", "2^3,3^2,5^1"),
    ("factorise 1000003", "1000003^1"),
    ("factorise 99999989", "99999989^1"),
)


@pytest.fixture(scope="module")
def session():
    return GeometricSession()


@pytest.fixture(scope="module")
def checked(session):
    out = []
    for text, expected in QUESTIONS:
        p = SP.plan_question(session, text)
        assert p.verdict == "answered", text
        out.append((text, expected, p, p.chosen, tl.plan_check(p, session=session)))
    return out


def test_every_factorise_question_is_computed(checked):
    # T1, T4 and P1.
    assert len(checked) == 8
    for text, expected, _p, o, r in checked:
        assert r is not None, text
        assert r["admitted"], (text, r["drift"], r["exit"], r["error"])
        assert r["carried"] == [], text
        assert r["read_question"] == [1], text
        assert r["computed"] == [2], text
        assert r["last_computed"], text
        assert r["chain"].steps[-1].value == expected == o.value, text
        assert [s.op for s in r["chain"].steps] == \
            ["literal", "certificate"], text
        assert r["machine_steps"] <= pl.BUDGET, text


def test_a_lie_at_the_last_step_is_refused_at_its_step(checked):
    # T2.
    for text, _expected, _p, _o, r in checked:
        chain = r["chain"]
        lie = tl.typed_lie(chain)
        assert lie is not None, text
        lc = pl.check_chain(lie, say=False, read=True)
        assert not lc["admitted"], text
        assert lc["first_drift"] == len(chain.steps), text
        assert not lc["promoted"], text


def test_no_answer_moves_with_the_gate_on_or_off(session):
    # T3.
    def run():
        out = []
        for text, _expected in QUESTIONS:
            sol = SP.ask_planned(session, text)
            out.append((text, sol.ok, sol.answer,
                        tuple(sorted((sol.expected or {}).items()))))
        return out

    tl.ON = True
    try:
        on = run()
        tl.ON = False
        off = run()
    finally:
        tl.ON = True
    assert len(on) == 8
    assert on == off


def test_a_lie_in_the_offered_factors_stops_the_run(session):
    # C1.
    cases = (
        ("factorise 91", ((7, 2), (13, 1))),   # wrong exponent and product
        ("factorise 12", ((4, 1), (3, 1))),    # composite factor, product 12
        ("factorise 12", ((3, 1), (2, 2))),    # right product, unsorted
        ("factorise 1", ((2, 0),)),            # zero exponent
    )
    for text, factors in cases:
        p = SP.plan_question(session, text)
        chain = tl.plan_chain(p, session=session)
        last = chain.steps[-1]
        detail = dict(last.detail)
        detail["factors"] = factors
        bad = Chain(chain.question, tuple(
            replace(s, detail=detail) if s.index == last.index else s
            for s in chain.steps), chain.kind, chain.notes)
        c = pl.check_chain(bad, say=False, read=True)
        assert c["status"] == "halted", (text, factors)
        assert c["exit"] == 2, (text, factors, c["exit"])
        assert not c["admitted"], (text, factors)


def test_the_kinds_not_said_return_no_chain(session):
    # C2: above the trial-division bound, and an unsaid substrate fact.
    for text, kind in (
            ("factorise 1000000007", "factorise"),
            ("what is the covering radius of the golay code", "substrate")):
        p = SP.plan_question(session, text)
        assert p.verdict == "answered", text
        assert p.chosen.plan.compute == kind, text
        assert tl.plan_chain(p, session=session) is None, text
        assert tl.plan_check(p, session=session) is None, text
