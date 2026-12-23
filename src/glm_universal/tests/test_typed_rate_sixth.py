"""Tests for the ``probability`` and ``confidence`` substrate facts at
bit-flip rate 1/6 as GLM-BAT (Phase 480).

*Created 23 December 2026.*

These tests pin the marks of ``studies/CARRIED_READ_STUDY.md`` §7.48:

* the seven declared questions are said as one certificate step, admitted
  with no carried step, the last step computed and its value the plan's
  value (the three probability outcomes and the four confidence distances
  at rate 1/6);
* a lie at the last step of each said plan is refused at its step;
* no answer moves with the gate on and off;
* the substrate facts outside the slice (probability right, wrong and
  refused and confidence at distances 0, 1 and 2 at rate 1/7) return no
  chain;
* two said facts in one program walk the Golay census once;
* every said program fits the stage budget.
"""

from __future__ import annotations

import pytest

from glm_universal.reasoning import planner_ladder as pl
from glm_universal.reasoning import typed_ladder as tl
from glm_universal.reasoning.stepwise_script import Chain, Step
from glm_universal.runtime import semantic_plan as SP
from glm_universal.runtime.session import GeometricSession

P_RIGHT = "1968860626220703125/4738381338321616896"
P_WRONG = "135058510117950419/526486815369068544"
P_REFUSED = "379393095956875/1156831381426176"
D0 = "59604644775390625/59721088187109376"
D1 = "2384185791015625/2426206139109376"
D2 = "95367431640625/109509593829376"
D3 = "3814697265625/8213064011776"
QUESTIONS = (
    ("what is the probability that the golay decoder is right at a "
     "bit-flip rate of 1/6", P_RIGHT),
    ("what is the probability that the golay decoder is wrong at a "
     "bit-flip rate of 1/6", P_WRONG),
    ("what is the probability that the golay decoder refuses at a "
     "bit-flip rate of 1/6", P_REFUSED),
    ("how likely is a golay decoding at distance 0 to be right at a "
     "bit-flip rate of 1/6", D0),
    ("how sure is a golay decoding at distance 1 at a bit-flip rate of "
     "1/6", D1),
    ("how likely is a golay decoding at distance 2 with a bit-flip rate "
     "of 1/6", D2),
    ("how confident is a golay decoding at distance 3 at a bit-flip rate "
     "of 1/6", D3),
)
UNSAID = (
    "what is the probability that the golay decoder is right at a "
    "bit-flip rate of 1/7",
    "what is the probability that the golay decoder is wrong at a "
    "bit-flip rate of 1/7",
    "what is the probability that the golay decoder refuses at a "
    "bit-flip rate of 1/7",
    "how likely is a golay decoding at distance 0 to be right at a "
    "bit-flip rate of 1/7",
    "how sure is a golay decoding at distance 1 at a bit-flip rate of "
    "1/7",
    "how likely is a golay decoding at distance 2 with a bit-flip rate "
    "of 1/7",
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


def test_every_declared_rate_sixth_question_is_computed(checked):
    # T1, T2 and P1.
    assert len(checked) == 7
    for text, expected, o, r in checked:
        assert r is not None, text
        assert r["admitted"], (text, r["drift"], r["exit"], r["error"])
        assert r["carried"] == [], text
        assert r["computed"] == [1], text
        assert r["last_computed"], text
        assert r["chain"].steps[-1].value == expected == o.value, text
        assert [s.op for s in r["chain"].steps] == ["certificate"], text
        assert r["machine_steps"] <= pl.BUDGET, text


def test_a_lie_at_the_last_step_is_refused_at_its_step(checked):
    # T3.
    for text, _expected, _o, r in checked:
        chain = r["chain"]
        lie = tl.typed_lie(chain)
        assert lie is not None, text
        lc = pl.check_chain(lie, say=False, read=True)
        assert not lc["admitted"], text
        assert lc["first_drift"] == 1, text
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
    assert len(on) == 7
    assert on == off


def test_the_substrate_facts_outside_the_slice_return_no_chain(session):
    # C1.
    for text in UNSAID:
        p = SP.plan_question(session, text)
        assert p.verdict == "answered", text
        assert p.chosen.plan.compute == "substrate", text
        assert tl.plan_chain(p, session=session) is None, text
        assert tl.plan_check(p, session=session) is None, text


def test_two_said_facts_in_one_program_walk_the_census_once():
    # C2.
    steps = (
        Step(1, "certificate", (), P_RIGHT,
             "probability substrate fact",
             {"kind": "substrate", "fact": "probability",
              "args": ("right", 1, 6)}, "asked"),
        Step(2, "certificate", (), P_WRONG,
             "probability substrate fact",
             {"kind": "substrate", "fact": "probability",
              "args": ("wrong", 1, 6)}, "asked"),
    )
    chain = Chain("two substrate facts", steps, "typed")
    c = pl.check_chain(chain, say=False, read=True, ladder=True)
    assert c["computed"] == [1, 2] and c["carried"] == []
    assert c["admitted"], (c["drift"], c["exit"], c["error"])
    lines = c["ladder"].lines
    assert sum(1 for line in lines if line == "CALL :GOLAY") == 1
    assert c["machine_steps"] <= pl.BUDGET
