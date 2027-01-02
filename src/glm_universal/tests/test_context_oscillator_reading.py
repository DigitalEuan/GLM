"""Tests for the spring and LC oscillator readings (Phase 550).

*Created 31 December 2026 (Phase 550).*

*Last altered 2 January 2027 (Phase 607: the three joins now carry readings,
so all ten contexts read and ten distinct readings exist).*
"""
from __future__ import annotations

from pathlib import Path

from glm_universal.engineering import context_frames as cf
from glm_universal.engineering import context_oscillator_reading as co
from glm_universal.engineering import domains as dmn
from glm_universal.reasoning import exactness


def test_spring_and_lc_contexts_declare_readings():
    s = cf.CONTEXTS["oscillator-spring"]
    l = cf.CONTEXTS["oscillator-lc"]
    assert s.phrases == (co.SPRING,) and l.phrases == (co.LC,)
    assert s.pin == ("angular_frequency", "W13")
    assert l.pin == ("angular_frequency", "W14")
    assert s.reading == cf.OSCILLATOR_SPRING_READING
    assert l.reading == cf.OSCILLATOR_LC_READING
    assert s.says() == (
        f"angular_frequency pinned to W13; reading: {co.SPRING_READING}")
    assert l.says() == (
        f"angular_frequency pinned to W14; reading: {co.LC_READING}")
    assert s.reading != l.reading
    assert [c.key for c in cf.read_where(co.SPRING)] == ["oscillator-spring"]
    assert [c.key for c in cf.read_where(co.LC)] == ["oscillator-lc"]
    for key in cf.CONTEXTS:
        if key not in co.JOIN_CONTEXTS:
            assert cf.CONTEXTS[key].reading, key
    for key in co.JOIN_CONTEXTS:
        assert cf.CONTEXTS[key].reading, key
        assert "reading:" in cf.CONTEXTS[key].says(), key
    assert len({c.reading for c in cf.CONTEXTS.values() if c.reading}) == 10
    assert len(cf.CONTEXTS) == 10
    assert co.oscillator_reading_report()["checks"]["declared_ok"] is True


def test_spring_and_lc_answers_and_cross_refusals():
    s = cf.derive_in_context(
        "angular_frequency", ("spring_constant", "mass"), co.SPRING)
    assert s.answered
    assert s.equation == "angular_frequency = (spring_constant / mass)^(1/2)"
    assert s.wheels == ("W13",)
    assert cf.OSCILLATOR_SPRING_READING in s.text()

    l = cf.derive_in_context(
        "angular_frequency", ("inductance", "capacitance"), co.LC)
    assert l.answered
    assert l.equation == "angular_frequency = (1 / inductance / capacitance)^(1/2)"
    assert l.wheels == ("W14",)
    assert cf.OSCILLATOR_LC_READING in l.text()
    r = cf.derive_in_context(
        "angular_frequency", ("reactance", "inductance"), co.LC)
    assert r.answered
    assert r.equation == "angular_frequency = reactance / inductance"
    assert r.wheels == ("W14",)
    assert cf.OSCILLATOR_LC_READING in r.text()

    for inputs, phrase in (
            (("inductance", "capacitance"), co.SPRING),
            (("spring_constant", "mass"), co.LC)):
        bad = cf.derive_in_context("angular_frequency", inputs, phrase)
        assert not bad.answered and "no derivation remains" in bad.reason
    assert co.oscillator_reading_report()["checks"]["answers_ok"] is True


def test_old_marks_and_union_hold():
    before = dmn.union_junctions()
    report = co.oscillator_reading_report()
    assert dmn.union_junctions() == before
    assert report["checks"]["union_unchanged"] is True
    assert report["checks"]["old_ok"] is True
    assert report["marks"] == {
        "marks": 4, "met": 4,
        "met_names": ["O1", "O2", "O3", "O4"], "missed": [],
    }
    for name, statement, held in co.marks(report):
        assert statement == dict(co.MARKS)[name]
        assert held is True


def test_exact_path_and_no_held_claim():
    report = co.oscillator_reading_report()
    root = Path(cf.__file__).resolve().parent
    for name in co._SOURCES:
        assert exactness.module_float_sites(root / name) == {}, name
        assert not exactness.module_certain_float_divisions(root / name), name
    assert report["checks"]["model_float_sites"] == {}
    assert report["checks"]["certain_float_divisions"] == ()
    assert report["checks"]["exact_path_ok"] is True
