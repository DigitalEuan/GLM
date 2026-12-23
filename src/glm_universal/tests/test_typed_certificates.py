"""Tests for the typed planner's linear and Bezout certificate plans (Phase 361).

*Created 18 December 2026.*

*Last altered 23 December 2026 (Phase 480: the substrate control outside the
slice moves from bit-flip rate 1/6 to rate 1/7, because rate 1/6 is now said
in `CARRIED_READ_STUDY.md` §7.48).*

*Last altered 22 December 2026 (Phase 458, STALE_PLAN_SEARCH_STUDY): the
stale expectation that `factorise 1000000007` and the covering-radius
substrate question return no chain is set right.  The factorise chain bound
is 10^12 (Phase 392), so `factorise 2199023255552` is the case above the
bound; the covering radius is in the said substrate slice and answers `4`.*

These tests pin the marks of ``studies/CARRIED_READ_STUDY.md`` §7.6:

* the five declared linear questions and four declared Bezout questions are
  said as chains, admitted with no carried step, their literals read from the
  question, the last ``certificate`` step computed and its value the plan's
  value;
* a lie at the last step of each said plan is refused at its step;
* a lie in an offered witness stops the run at exit code 2;
* a lie in an input number that is another number of the question stops at
  the certificate check;
* a family with a zero second coefficient (or zero first coefficient) is
  admitted, and a scaled direction in the witness is refused;
* a linear plan whose literal is not written in the question returns no
  chain;
* no answer moves with the gate on and off;
* factorise above the 10^12 chain bound and a substrate rate outside the
  said slice return no chain, while `factorise 1000000007` and the covering
  radius are said as admitted chains.
"""

from __future__ import annotations

from dataclasses import replace

import pytest

from glm_universal.reasoning import planner_ladder as pl
from glm_universal.reasoning import typed_ladder as tl
from glm_universal.reasoning.stepwise_script import Chain
from glm_universal.runtime import semantic_plan as SP
from glm_universal.runtime.session import GeometricSession

LINEAR = (
    ("solve 2x + 3y = 5 in integers", "x=1+3k,y=1+-2k"),
    ("solve 2x + 4y = 5 in integers", "none"),
    ("solve 0x + 0y = 0 in integers", "everything"),
    ("solve 0x + 0y = 1 in integers", "none"),
    ("solve -2x + 3y = 1 in integers", "x=1+3k,y=1+2k"),
)
BEZOUT = (
    ("the bezout coefficients of 12 and 18", "6=-1,1"),
    ("the bezout coefficients of 0 and 0", "0=1,0"),
    ("the bezout coefficients of -12 and 18", "6=1,1"),
    ("the bezout identity of 7 and 0", "7=1,0"),
)
ALL = LINEAR + BEZOUT


@pytest.fixture(scope="module")
def session():
    return GeometricSession()


@pytest.fixture(scope="module")
def checked(session):
    out = []
    for text, expected in ALL:
        p = SP.plan_question(session, text)
        assert p.verdict == "answered", text
        out.append((text, expected, p, p.chosen, tl.plan_check(p, session=session)))
    return out


def test_every_linear_question_is_computed(checked):
    # T1, T5 (linear) and P1.
    rows = checked[:len(LINEAR)]
    assert len(rows) == 5
    assert {expected for _text, expected, _p, _o, _r in rows} == \
        {"x=1+3k,y=1+-2k", "none", "everything", "x=1+3k,y=1+2k"}
    for text, expected, _p, o, r in rows:
        assert r is not None, text
        assert r["admitted"], (text, r["drift"], r["exit"], r["error"])
        assert r["carried"] == [], text
        assert r["read_question"] == [1, 2, 3], text
        assert r["computed"] == [4], text
        assert r["last_computed"], text
        assert r["chain"].steps[-1].value == expected == o.value, text
        assert [s.op for s in r["chain"].steps] == \
            ["literal", "literal", "literal", "certificate"], text
        assert r["machine_steps"] <= pl.BUDGET, text


def test_every_bezout_question_is_computed(checked):
    # T2, T5 (Bezout) and P1.
    rows = checked[len(LINEAR):]
    assert len(rows) == 4
    for text, expected, _p, o, r in rows:
        assert r is not None, text
        assert r["admitted"], (text, r["drift"], r["exit"], r["error"])
        assert r["carried"] == [], text
        assert r["read_question"] == [1, 2], text
        assert r["computed"] == [3], text
        assert r["last_computed"], text
        assert r["chain"].steps[-1].value == expected == o.value, text
        assert [s.op for s in r["chain"].steps] == \
            ["literal", "literal", "certificate"], text
        assert r["machine_steps"] <= pl.BUDGET, text


def test_a_lie_at_the_last_step_is_refused_at_its_step(checked):
    # T3.
    assert len(checked) == 9
    for text, _expected, _p, _o, r in checked:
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
        for text, _expected in ALL:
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


def test_a_lie_in_the_witness_stops_the_run(session):
    # C1.
    for text, key, value in (
            ("solve 2x + 3y = 5 in integers", "x0", 2),
            ("the bezout coefficients of 12 and 18", "x", 0)):
        p = SP.plan_question(session, text)
        chain = tl.plan_chain(p, session=session)
        last = chain.steps[-1]
        detail = dict(last.detail)
        detail[key] = value
        bad = Chain(chain.question, tuple(
            replace(s, detail=detail) if s.index == last.index else s
            for s in chain.steps), chain.kind, chain.notes)
        c = pl.check_chain(bad, say=False, read=True)
        assert c["status"] == "halted", text
        assert c["exit"] == 2, (text, c["exit"])
        assert not c["admitted"], text


def test_a_lie_in_an_input_number_stops_the_run(session):
    # A number changed to another number of the same question passes the
    # question read, then fails the certificate check.
    p = SP.plan_question(session, "solve 2x + 3y = 5 in integers")
    chain = tl.plan_chain(p, session=session)
    bad = pl.lie_chain(chain, 1, chain.steps[0].value + 1)
    c = pl.check_chain(bad, say=False, read=True)
    assert c["exit"] == 2, c["exit"]
    assert not c["admitted"]


def test_a_family_with_a_zero_coefficient_is_admitted(session):
    # Review fix: with b = 0 and a > 0 the two direction branches share
    # their first value; both vectors must be checked.
    for text, expected in (
            ("solve 2x + 0y = 4 in integers", "x=2+0k,y=0+1k"),
            ("solve 0x + 3y = 6 in integers", "x=0+1k,y=2+0k"),
            ("solve 0x - 3y = 6 in integers", None)):
        p = SP.plan_question(session, text)
        r = tl.plan_check(p, session=session)
        if expected is None:
            # "- 3y" writes 3, not -3, in the question's numbers; the plan
            # is not said because its literal is not written in the question.
            assert p.verdict == "answered", text
            assert r is None, text
            continue
        assert r is not None, text
        assert r["admitted"], (text, r["exit"], r["drift"])
        assert r["exit"] == 0, text
        assert r["chain"].steps[-1].value == expected == p.chosen.value, text


def test_a_linear_plan_with_an_unwritten_literal_returns_no_chain(session):
    # "x + y = 5" has coefficient 1 that is not written in the question;
    # "0x - 3y = 6" writes 3, not -3.  Neither is said as a read literal.
    for text in ("solve x + y = 5 in integers",
                 "solve 0x - 3y = 6 in integers"):
        p = SP.plan_question(session, text)
        assert p.verdict == "answered", text
        assert p.chosen.plan.compute == "linear", text
        assert tl.plan_chain(p, session=session) is None, text
        assert tl.plan_check(p, session=session) is None, text


def test_a_scaled_direction_in_the_linear_witness_is_refused(session):
    # 2*(6) + 3*(-4) = 0 but the step is twice (3, -2), not (3, -2) up to
    # sign; the witness check must refuse it.
    p = SP.plan_question(session, "solve 2x + 3y = 5 in integers")
    chain = tl.plan_chain(p, session=session)
    last = chain.steps[-1]
    detail = dict(last.detail)
    detail["sx"], detail["sy"] = 6, -4
    bad = Chain(chain.question, tuple(
        replace(s, detail=detail) if s.index == last.index else s
        for s in chain.steps), chain.kind, chain.notes)
    c = pl.check_chain(bad, say=False, read=True)
    assert c["exit"] == 2, c["exit"]
    assert not c["admitted"]


def test_the_plan_kinds_not_yet_said_return_no_chain(session):
    # C2: above the 10^12 chain bound, and a substrate rate outside the said
    # slice.  Phase 458 set right the stale expectation: `factorise
    # 1000000007` and the covering-radius question are now said.
    for text, kind, value in (
            ("factorise 2199023255552", "factorise", "2^41"),
            ("what is the probability that the golay decoder is right at a "
             "bit-flip rate of 1/7", "substrate",
             "14917126435456942080/27368747340080916343")):
        p = SP.plan_question(session, text)
        assert p.verdict == "answered", text
        assert p.chosen.plan.compute == kind, text
        assert p.chosen.value == value, text
        assert tl.plan_chain(p, session=session) is None, text
        assert tl.plan_check(p, session=session) is None, text
    for text, value in (
            ("factorise 1000000007", "1000000007^1"),
            ("what is the covering radius of the golay code", "4")):
        p = SP.plan_question(session, text)
        r = tl.plan_check(p, session=session)
        assert r is not None, text
        assert r["admitted"], (text, r["exit"], r["drift"])
        assert r["chain"].steps[-1].value == value, text
