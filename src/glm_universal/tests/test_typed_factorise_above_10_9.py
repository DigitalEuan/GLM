"""Tests for the factorise bound raised to 10^12 with Pratt certificates
above 10^9 (Phase 392).

*Created 20 December 2026.*

These tests pin the marks of ``studies/CARRIED_READ_STUDY.md`` §7.36:

* the six declared factorise questions are said with the literal read from
  the question, the certificate step computed and no carried step, and the
  plan's own value;
* a lie at the last step of each said plan is refused at its step;
* no answer moves with the gate on and off;
* plans outside the slice return no chain;
* a wrong factor witness on the trial-division path and a wrong Pratt
  certificate base stop the run at exit 2;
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
    ("factorise 1000000007", "1000000007^1"),
    ("factorise 2000000014", "2^1,1000000007^1"),
    ("factorise 10000000019", "10000000019^1"),
    ("factorise 999999999989", "999999999989^1"),
    ("factorise 4294967297", "641^1,6700417^1"),
    ("factorise 1000000000000", "2^12,5^12"),
)
UNSAID = (
    "factorise 2199023255552",
    "what is the probability that the golay decoder is right at a "
    "bit-flip rate of 1/5",
    "how likely is a golay decoding at distance 1 to be right at a "
    "bit-flip rate of 1/5",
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


def test_every_declared_factorise_question_is_computed(checked):
    # T1, T2 and P1.
    assert len(checked) == 6
    for text, expected, o, r in checked:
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
    # T3.
    for text, _expected, _o, r in checked:
        chain = r["chain"]
        lie = tl.typed_lie(chain)
        assert lie is not None, text
        lc = pl.check_chain(lie, say=False, read=True)
        assert not lc["admitted"], text
        assert lc["first_drift"] == 2, text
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
    assert len(on) == 6
    assert on == off


def test_the_plans_outside_the_slice_return_no_chain(session):
    # C1.
    for text in UNSAID:
        p = SP.plan_question(session, text)
        assert p.verdict == "answered", text
        assert p.chosen.plan.compute in ("factorise", "substrate"), text
        assert tl.plan_chain(p, session=session) is None, text
        assert tl.plan_check(p, session=session) is None, text


def test_a_wrong_witness_is_refused(session):
    # C2: a composite factor on the trial-division path, and a wrong Pratt
    # certificate base on the certificate path.
    p = SP.plan_question(session, "factorise 1000000000000")
    chain = tl.plan_chain(p, session=session)
    last = chain.steps[-1]
    detail = dict(last.detail)
    detail["factors"] = ((10, 12),)
    bad = Chain(chain.question, tuple(
        replace(s, detail=detail) if s.index == last.index else s
        for s in chain.steps), chain.kind, chain.notes)
    c = pl.check_chain(bad, say=False, read=True)
    assert c["status"] == "halted", c["status"]
    assert c["exit"] == 2, c["exit"]
    assert not c["admitted"]

    p = SP.plan_question(session, "factorise 1000000007")
    chain = tl.plan_chain(p, session=session)
    last = chain.steps[-1]
    detail = dict(last.detail)
    proofs = list(detail["proofs"])
    assert len(proofs) == 1 and proofs[0][0] == 1000000007
    entries = list(proofs[0][1])
    ip, _base, fs = entries[-1]
    entries[-1] = (ip, 1, fs)
    proofs[0] = (proofs[0][0], tuple(entries))
    detail["proofs"] = tuple(proofs)
    bad = Chain(chain.question, tuple(
        replace(s, detail=detail) if s.index == last.index else s
        for s in chain.steps), chain.kind, chain.notes)
    c = pl.check_chain(bad, say=False, read=True)
    assert c["status"] == "halted", c["status"]
    assert c["exit"] == 2, c["exit"]
    assert not c["admitted"]
