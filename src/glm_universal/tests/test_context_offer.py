"""Tests for offering the declared contexts at a derivation tie.

*Created 18 December 2026 (Phase 343).*

*Last altered 18 December 2026 (Phase 344 review: each offered choice is a
full across-domains follow-up question that answers to its formula).*
"""
from __future__ import annotations

from pathlib import Path

from glm_universal.engineering import context_frames as cf
from glm_universal.engineering import context_offer as co
from glm_universal.engineering import domains as dmn
from glm_universal.engineering import speak as sp
from glm_universal.reasoning import exactness


def test_tie_offer_asks_which_energy_is_meant():
    answer = dmn.derive_domains("energy", ("power", "time"))
    offer = cf.tie_offer("energy", ("power", "time"), answer)
    assert offer is not None
    assert offer["question"] == "which energy is meant?"
    assert offer["quantity"] == "energy"
    assert tuple(offer["options"]) == (
        {"context": "energy-delivered",
         "phrase": "the energy is delivered over a time",
         "formula": "power * time",
         "question": "derive energy from power and time across domains "
                     "where the energy is delivered over a time"},
        {"context": "energy-stored-capacitor",
         "phrase": "the energy is stored in a capacitor",
         "formula": "1/2 * power * time",
         "question": "derive energy from power and time across domains "
                     "where the energy is stored in a capacitor"},
    )
    assert offer["text"] == (
        "ambiguous: the licensed union gives energy = power * time (W15); "
        "energy = 1/2 * power * time (W1+W3+W15); which energy is meant? "
        "ask 'derive energy from power and time across domains where the "
        "energy is delivered over a time' for energy = power * time; "
        "ask 'derive energy from power and time across domains where the "
        "energy is stored in a capacitor' for energy = 1/2 * power * time")


def test_each_tie_offer_resolves_to_its_formula():
    for key, question, delivered, stored in co.TIES:
        read = dmn.read_question(question)
        assert read is not None, key
        target, inputs, where = read
        assert where is None, key
        offer = cf.tie_offer(target, inputs)
        assert offer is not None, key
        assert offer["question"] == "which energy is meant?", key
        verdict, got, reason = sp.answer(question)
        assert verdict == "refused" and got is None, key
        assert reason == offer["text"], key
        assert reason.startswith(dmn.derive_domains(target, inputs).reason
                                 + "; "), key
        assert tuple((o["context"], o["formula"])
                     for o in offer["options"]) == (
            ("energy-delivered", delivered),
            ("energy-stored-capacitor", stored)), key
        for option in offer["options"]:
            answered = cf.derive_in_context(target, inputs,
                                            option["phrase"])
            assert answered.answered, key
            assert answered.formula == option["formula"], key
            verdict, got, _reason = sp.answer(option["question"])
            assert verdict == "answered" and got is not None, key
            assert got.values.get("formula") == option["formula"], key


def test_no_offer_outside_a_tie_and_old_boundaries_hold():
    plain = dmn.derive_domains("energy", ("power", "time"))
    assert plain.reason == (
        "ambiguous: the licensed union gives energy = power * time (W15); "
        "energy = 1/2 * power * time (W1+W3+W15)")
    assert cf.tie_offer("density", ("mass", "volume")) is None
    assert cf.tie_offer("angular_frequency", ("power", "torque")) is None
    answered = dmn.frame_domains("derive density from mass and volume "
                                 "across domains")
    assert answered is not None
    assert answered.values["formula"] == "mass / volume"
    verdict, got, reason = sp.answer(
        "derive angular frequency from power and torque across domains")
    assert verdict == "refused" and got is None
    assert "which " not in reason
    warm = sp.answer("derive energy from power and time across domains where "
                     "the energy is warm")
    assert warm[0] == "refused" and "which " not in warm[2]
    context = sp.answer("derive energy from power and time across domains "
                        "where the energy is delivered over a time")
    assert context[0] == "answered"
    assert context[1].values["formula"] == "power * time"


def test_marks_old_answers_and_exact_path():
    report = co.offer_report()
    assert report["marks"] == {
        "marks": 5, "met": 5,
        "met_names": ["O1", "O2", "O3", "O4", "O5"], "missed": [],
    }
    for name, statement, held in co.marks(report):
        assert statement == dict(co.MARKS)[name]
        assert held is True
    root = Path(cf.__file__).resolve().parent.parent
    for name in co._SOURCES:
        path = root / name
        assert exactness.module_float_sites(path) == {}, name
        assert not exactness.module_certain_float_divisions(path), name
    assert report["checks"]["exact_path_ok"] is True
