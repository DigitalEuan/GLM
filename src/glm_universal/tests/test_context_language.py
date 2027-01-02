"""Tests for reading the declared contexts through the language descriptions.

*Created 18 December 2026 (Phase 341).*

*Last altered 31 December 2026 (Phase 548: the two energy contexts are read
through the described shape with the other eight).*

*Last altered 18 December 2026 (Phase 342 review: every declared phrase is
checked, the single-article boundary is tested, and the report field is read).*
"""
from __future__ import annotations

from pathlib import Path

from glm_universal.engineering import context_frames as cf
from glm_universal.engineering import context_frames_study as cfs
from glm_universal.engineering import context_language as cl
from glm_universal.engineering import domains as dmn
from glm_universal.language import build as lb
from glm_universal.language import descriptions as ld
from glm_universal.language import question as q
from glm_universal.reasoning import exactness


def test_domains_shape_is_described_with_a_context_slot():
    spec = ld.DOMAINS_QUESTION
    assert spec.kind == "domains"
    assert tuple(s.name for s in spec.slots) == (
        "target", "inputs", "context")
    assert "context" in q.ROLES
    assert [s.name for s in spec.slots if s.optional] == ["context"]
    assert spec.render().endswith("across domains where? <context>?")
    assert ld.ENGINEERING_QUESTIONS == (spec,)
    assert spec not in ld.QUESTIONS
    assert cl.context_language_report()["checks"]["described_ok"] is True


def test_all_ten_contexts_are_read_through_the_description():
    spec = ld.DOMAINS_QUESTION
    assert len(cf.CONTEXTS) == 10
    for key, ctx in cf.CONTEXTS.items():
        for phrase in ctx.phrases:
            question = ("derive energy from power and time across domains "
                        "where " + phrase)
            out = lb.match(spec, question)
            assert isinstance(out, lb.Match), key
            assert out.fills["context"] == phrase, key
            assert dmn.read_question(question) == (
                "energy", ("power", "time"), phrase), key
    both = ("derive energy from power and time across domains where "
            "the energy is delivered over a time and the energy is stored "
            "in a capacitor")
    assert dmn.read_question(both)[2] == (
        "the energy is delivered over a time and the energy is stored in "
        "a capacitor")
    warm = cfs.ask(
        "derive energy from power and time across domains where "
        "the energy is warm")
    assert warm is not None and not warm.answered
    assert "is not declared" in warm.reason
    assert cl.context_language_report()["checks"]["contexts_ok"] is True


def test_old_answers_probes_and_marks_hold():
    stored = dmn.frame_domains(
        "derive energy from power and time across domains where the energy "
        "is stored in a capacitor")
    delivered = dmn.frame_domains(
        "derive energy from power and time across domains where the energy "
        "is delivered over a time")
    assert stored.values["formula"] == "1/2 * power * time"
    assert delivered.values["formula"] == "power * time"
    report = cl.context_language_report()
    assert report["checks"]["old_ok"] is True
    assert report["slots"] == ("target", "inputs", "context")


def test_old_boundaries_inputs_and_no_context_are_unchanged():
    assert dmn.read_question(
        "Derive the energy from power, time and charge across domains?") == (
        "energy", ("power", "time", "charge"), None)
    assert dmn.read_question(
        "derive energy from the power and the time across domains") == (
        "energy", ("power", "time"), None)
    assert dmn.read_question(
        "express power in terms of energy and time across domains") == (
        "power", ("energy", "time"), None)
    assert dmn.read_question(
        "derive the a energy from the power across domains") == (
        "a_energy", ("power",), None)
    assert dmn.read_question(
        "derive energy from power across domains") == (
        "energy", ("power",), None)
    assert dmn.read_question(
        "derive energy from power and time across domains extra") is None
    assert dmn.read_question(
        "derive energy from power and time across domains where") is None
    assert dmn.read_question(
        "derive energy from power and time and torque and mass across "
        "domains") is None
    assert dmn.read_question("derive density from mass") is None
    assert dmn.read_question("what is the energy") is None
    assert dmn.frame_domains("derive density from mass") is None
    assert cl.context_language_report()["checks"]["boundaries_ok"] is True


def test_marks_exact_path_and_no_held_claim():
    report = cl.context_language_report()
    assert report["marks"] == {
        "marks": 5, "met": 5,
        "met_names": ["L1", "L2", "L3", "L4", "L5"], "missed": [],
    }
    for name, statement, held in cl.marks(report):
        assert statement == dict(cl.MARKS)[name]
        assert held is True
    root = Path(cf.__file__).resolve().parent.parent
    for name in cl._SOURCES:
        assert exactness.module_float_sites(root / name) == {}, name
        assert not exactness.module_certain_float_divisions(root / name), name
    assert report["checks"]["exact_path_ok"] is True
