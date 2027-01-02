"""Tests for the ``closure`` substrate fact for AND and OR as GLM-BAT
(Phase 372).

*Created 19 December 2026.*

*Last altered 28 December 2026 (T12: the outside-slice control asks a question still outside the typed slice after covering radius and decoder probability became chains).*

These tests pin the marks of ``studies/CARRIED_READ_STUDY.md`` §7.16:

* the four declared questions are said as one certificate step, admitted
  with no carried step, the last step computed and its value the plan's
  value (not always for AND and OR);
* a lie at the last step of each said plan is refused at its step;
* no answer moves with the gate on and off;
* the substrate facts outside the slice, including closure xor, return no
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

QUESTIONS = (
    ("is the and of two golay codewords a codeword", "not always"),
    ("is the and of 2 golay codewords a codeword", "not always"),
    ("is the or of two golay codewords a codeword", "not always"),
    ("is the or of 2 golay codewords a codeword", "not always"),
)
UNSAID = (
    "what is the probability that the golay decoder is right at a "
    "bit-flip rate of 1/7",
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


def test_every_declared_closure_question_is_computed(checked):
    # T1, T2 and P1.
    assert len(checked) == 4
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
    assert len(on) == 4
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
        Step(1, "certificate", (), "not always", "closure substrate fact",
             {"kind": "substrate", "fact": "closure", "args": ("and",)},
             "asked"),
        Step(2, "certificate", (), "not always", "closure substrate fact",
             {"kind": "substrate", "fact": "closure", "args": ("or",)},
             "asked"),
    )
    chain = Chain("two substrate facts", steps, "typed")
    c = pl.check_chain(chain, say=False, read=True, ladder=True)
    assert c["computed"] == [1, 2] and c["carried"] == []
    assert c["admitted"], (c["drift"], c["exit"], c["error"])
    lines = c["ladder"].lines
    assert sum(1 for line in lines if line == "CALL :GOLAY") == 1
    assert c["machine_steps"] <= pl.BUDGET
