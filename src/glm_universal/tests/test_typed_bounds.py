"""Tests for the trial-division bound raised to 10^9 (Phase 366).

*Created 18 December 2026.*

*Last altered 28 December 2026 (T12: the outside-slice control now tests a
factorise value above the raised 10^12 bound, not 10^9).*

These tests pin the marks of ``studies/CARRIED_READ_STUDY.md`` §7.10:

* the nine declared questions (five factorise and four prime) are said with
  the literal read from the question, the last step computed, no carried
  step and the plan's own value;
* a lie at the last step of each said plan is refused at its step;
* no answer moves with the gate on and off;
* factorise above 10^12 returns no chain;
* a wrong factor witness above the old bound still halts at exit 2;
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
    ("factorise 998244353", "998244353^1"),
    ("factorise 999999937", "999999937^1"),
    ("factorise 1000000000", "2^9,5^9"),
    ("factorise 536870912", "2^29"),
    ("factorise 999999999", "3^4,37^1,333667^1"),
    ("is 998244353 prime", "prime"),
    ("is 999999937 prime", "prime"),
    ("is 1000000000 prime", "not prime"),
    ("is 999999999 prime", "not prime"),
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
        out.append((text, expected, p.chosen,
                    tl.plan_check(p, session=session)))
    return out


def test_every_declared_bound_question_is_computed(checked):
    # T1, T2 and P1.
    assert len(checked) == 9
    for text, expected, o, r in checked:
        assert r is not None, text
        assert r["admitted"], (text, r["drift"], r["exit"], r["error"])
        assert r["carried"] == [], text
        assert r["read_question"] == [1], text
        assert r["computed"] == [2], text
        assert r["last_computed"], text
        assert r["chain"].steps[-1].value == expected == o.value, text
        assert r["machine_steps"] <= pl.BUDGET, text


def test_a_lie_at_the_last_step_is_refused_at_its_step(checked):
    # T3.
    for text, _expected, _o, r in checked:
        chain = r["chain"]
        lie = tl.typed_lie(chain)
        assert lie is not None, text
        lc = pl.check_chain(lie, say=False, read=True)
        assert not lc["admitted"], text
        assert lc["first_drift"] == len(chain.steps), text
        assert not lc["promoted"], text


def test_no_answer_moves_with_the_gate_on_or_off(session):
    # T4.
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
    assert len(on) == 9
    assert on == off


def test_factorise_above_the_new_bound_returns_no_chain(session):
    # C1.
    text = "factorise 2199023255552"
    p = SP.plan_question(session, text)
    assert p.verdict == "answered", text
    assert p.chosen.plan.compute == "factorise", text
    assert tl.plan_chain(p, session=session) is None, text
    assert tl.plan_check(p, session=session) is None, text


def test_a_wrong_factor_witness_above_the_old_bound_stops_the_run(session):
    # C2.
    p = SP.plan_question(session, "factorise 1000000000")
    chain = tl.plan_chain(p, session=session)
    last = chain.steps[-1]
    detail = dict(last.detail)
    detail["factors"] = ((10, 9),)   # composite factor, product 10^9
    bad = Chain(chain.question, tuple(
        replace(s, detail=detail) if s.index == last.index else s
        for s in chain.steps), chain.kind, chain.notes)
    c = pl.check_chain(bad, say=False, read=True)
    assert c["status"] == "halted", c["status"]
    assert c["exit"] == 2, c["exit"]
    assert not c["admitted"]
