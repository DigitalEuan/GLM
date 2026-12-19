"""Tests for the ``confidence`` substrate fact at bit-flip rate 1/100 for
distances 0..3 as GLM-BAT (Phase 384).

*Created 19 December 2026.*

These tests pin the marks of ``studies/CARRIED_READ_STUDY.md`` §7.28:

* the six declared questions are said as one certificate step, admitted
  with no carried step, the last step computed and its value the plan's
  value (the four exact fractions at distances 0..3);
* a lie at the last step of each said plan is refused at its step;
* no answer moves with the gate on and off;
* the substrate facts outside the slice, including the control at rate
  1/1000, return no chain;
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

D0 = ("785678140807218961624989385416233772020578757601/"
      "785678140807283587272098813913827209872133328896")
D1 = ("80163058953904597655850360719950389962307801/"
      "80163058975450876260143529284169597251178496")
D2 = ("8179069375972308708891986605443361898001/"
      "8179075935255970042027539351822249988096")
D3 = ("834513761450087614416078625185528201/"
      "836303282829748788017582304825757696")
QUESTIONS = (
    ("how likely is a golay decoding at distance 0 to be right at a "
     "bit-flip rate of 1/100", D0),
    ("how likely is a golay decoding at distance 1 to be right at a "
     "bit-flip rate of 1/100", D1),
    ("how sure is a golay decoding at distance 2 at a bit-flip rate of "
     "1/100", D2),
    ("how sure is a golay decoding at distance 3 to be right at a bit-flip "
     "rate of 1/100", D3),
    ("how confident is a golay decoding at distance 0 at a bit-flip rate "
     "of 1/100", D0),
    ("how confident is a golay decoding at distance 1 to be right at a "
     "bit-flip rate of 1/100", D1),
)
UNSAID = (
    "what is the covering radius of the golay code",
    "is the xor of two golay codewords a codeword",
    "what is the probability that the golay decoder is right at a "
    "bit-flip rate of 1/1000",
    "what happens when a golay codeword has 4 errors",
    "what happens when a golay codeword has 20 errors",
    "how likely is a golay decoding at distance 1 to be right at a "
    "bit-flip rate of 1/1000",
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


def test_every_declared_confidence_question_is_computed(checked):
    # T1, T2 and P1.
    assert len(checked) == 6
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
    assert len(on) == 6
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
        Step(1, "certificate", (), D0,
             "confidence substrate fact",
             {"kind": "substrate", "fact": "confidence",
              "args": (0, 1, 100)}, "asked"),
        Step(2, "certificate", (), D1,
             "confidence substrate fact",
             {"kind": "substrate", "fact": "confidence",
              "args": (1, 1, 100)}, "asked"),
    )
    chain = Chain("two substrate facts", steps, "typed")
    c = pl.check_chain(chain, say=False, read=True, ladder=True)
    assert c["computed"] == [1, 2] and c["carried"] == []
    assert c["admitted"], (c["drift"], c["exit"], c["error"])
    lines = c["ladder"].lines
    assert sum(1 for line in lines if line == "CALL :GOLAY") == 1
    assert c["machine_steps"] <= pl.BUDGET
