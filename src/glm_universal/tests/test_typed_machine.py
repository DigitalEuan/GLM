"""Tests for the typed planner's ordering and extremum plans as GLM-BAT (Phase 360).

*Created 18 December 2026.*

*Last altered 28 December 2026 (T12: the outside-slice control asks a
question still outside the typed slice after covering radius and decoder
probability became chains).*

These tests pin the marks of ``studies/FOLD_MACHINE_STUDY.md`` §7.7:

* every answered ordering plan over the six typed planner sets is said as a
  chain of two register lookups and an exact ``comparative`` step, admitted
  with no carried step, its last step computed and its value the plan's value;
* every answered extremum plan is said as one lookup per row and the
  ``top`` fold of the column, admitted with no carried step;
* a lie at the last step of each said plan is refused at its step, nothing
  promoted;
* no answer moves: every question of the six sets gives the same verdict,
  answer text and expected values with the gate on and off;
* a lie at a lookup step stops the run with exit code 2;
* the substrate facts outside the declared slice still return no chain;
* a mapping coordinate is written as a dotted register line and read by
  ``FIND``.
"""

from __future__ import annotations

import pytest

from glm_universal.reasoning import planner_ladder as pl
from glm_universal.reasoning import register_files as rf
from glm_universal.reasoning import typed_ladder as tl
from glm_universal.reasoning import typed_plans as TP
from glm_universal.runtime import semantic_plan as SP
from glm_universal.runtime.session import GeometricSession


@pytest.fixture(scope="module")
def session():
    return GeometricSession()


@pytest.fixture(scope="module")
def said(session):
    """Every answered ordering or extremum plan over the six sets."""
    out = []
    for name, items in TP.sets().items():
        for item in items:
            p = SP.plan_question(session, item.question)
            if p.verdict == "answered" and p.chosen is not None and \
                    p.chosen.plan.intent in ("ordering", "extremum"):
                out.append((name, item.question, p, p.chosen))
    return out


@pytest.fixture(scope="module")
def checked(session, said):
    """The machine's verdict on each said plan, once."""
    return [(name, q, p, o, tl.plan_check(p, session=session))
            for name, q, p, o in said]


def test_every_answered_ordering_plan_is_computed(checked):
    # T1, T5 (ordering) and P1.
    rows = [x for x in checked if x[3].plan.intent == "ordering"]
    assert len(rows) == 12
    for _name, q, _p, o, r in rows:
        assert r is not None, q
        assert r["admitted"], (q, r["drift"], r["exit"], r["error"])
        assert r["carried"] == [], q
        assert r["last_computed"], q
        assert r["computed"] == [len(r["chain"].steps)], q
        assert r["chain"].steps[-1].value == o.value, q
        assert r["machine_steps"] <= pl.BUDGET, q
        assert len(r["chain"].steps) == 3, q
        assert [s.op for s in r["chain"].steps] == \
            ["lookup", "lookup", "comparative"], q
        assert r["read_register"] == [1, 2], q


def test_every_answered_extremum_plan_is_computed(checked):
    # T2, T5 (extremum) and P1.
    rows = [x for x in checked if x[3].plan.intent == "extremum"]
    assert len(rows) == 2
    assert {x[3].value for x in rows} == {"Og", "H"}
    for _name, q, _p, o, r in rows:
        assert r is not None, q
        assert r["admitted"], (q, r["drift"], r["exit"], r["error"])
        assert r["carried"] == [], q
        assert r["last_computed"], q
        assert r["computed"] == [len(r["chain"].steps)], q
        assert r["chain"].steps[-1].value == o.value, q
        assert r["machine_steps"] <= pl.BUDGET, q
        assert len(r["chain"].steps) == 119, q
        assert r["chain"].steps[-1].op == "fold", q
        assert r["read_register"] == list(range(1, 119)), q


def test_a_lie_at_the_last_step_is_refused_at_its_step(checked):
    # T3.
    assert len(checked) == 14
    for _name, q, _p, _o, r in checked:
        chain = r["chain"]
        lie = tl.typed_lie(chain)
        assert lie is not None, q
        lc = pl.check_chain(lie, say=False, read=True)
        assert not lc["admitted"], q
        assert lc["first_drift"] == len(chain.steps), q
        assert not lc["promoted"], q


def test_no_answer_moves_with_the_gate_on_or_off(session):
    # T4: every question of the six sets.
    def run():
        out = {}
        for name, items in TP.sets().items():
            for item in items:
                q = item.question
                try:
                    sol = SP.ask_planned(session, q)
                    out[(name, q)] = (sol.ok, sol.answer,
                                      tuple(sorted((sol.expected or {}).items())))
                except Exception as error:
                    out[(name, q)] = ("error", type(error).__name__, str(error))
        return out

    tl.ON = True
    try:
        on = run()
        tl.ON = False
        off = run()
    finally:
        tl.ON = True
    assert len(on) == 225
    assert on == off


def test_a_lie_at_a_lookup_step_stops_the_run(checked):
    # C1.
    for intent in ("ordering", "extremum"):
        _name, q, _p, _o, r = next(x for x in checked
                                   if x[3].plan.intent == intent)
        chain = r["chain"]
        lie = pl.lie_chain(chain, 1, chain.steps[0].value + 1)
        lc = pl.check_chain(lie, say=False, read=True)
        assert lc["exit"] == 2, (q, lc["exit"])
        assert lc["status"] == "halted", q
        assert not lc["admitted"], q


def test_the_plan_kinds_not_yet_said_return_no_chain(session):
    # C2: linear and Bezout are said by Phase 361, factorise by Phase 362,
    # and a slice of substrate facts by Phase 364; the rest stay unsaid.
    for text, kind in (
            ("what is the probability that the golay decoder is right at a "
             "bit-flip rate of 1/7", "substrate"),):
        p = SP.plan_question(session, text)
        assert p.verdict == "answered", text
        assert p.chosen.plan.compute == kind, text
        assert tl.plan_chain(p, session=session) is None, text
        assert tl.plan_check(p, session=session) is None, text


def test_the_mapping_coordinate_is_a_dotted_register_line(session, checked):
    _name, q, _p, _o, r = next(
        x for x in checked
        if x[3].plan.intent == "ordering" and
        x[4]["chain"].steps[0].detail["table"] == "carrier:lexicon")
    first = r["chain"].steps[0]
    assert first.detail["field"] == "primitives.abstract_concrete", q
    files = rf.register_files(session)["files"]
    lines = files[rf.table_path("carrier:lexicon")]
    assert "@energy.primitives.abstract_concrete=1/4;" in lines
    assert "@water.primitives.abstract_concrete=1;" in lines
