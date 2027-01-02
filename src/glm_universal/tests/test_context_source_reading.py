"""Tests for the delivered-energy and inductor-energy readings (Phase 549).

*Created 31 December 2026 (Phase 549).*

*Last altered 2 January 2027 (Phase 607: the three joins now declare their
readings, so all ten contexts carry one and `NO_READING` is empty).*

*Last altered 31 December 2026 (Phase 550: the two oscillator pins now have
their own readings, so seven contexts carry a reading and only the three joins
carry none).*
"""
from __future__ import annotations

from pathlib import Path

from glm_universal.engineering import context_frames as cf
from glm_universal.engineering import context_source_reading as cs
from glm_universal.engineering import domains as dmn
from glm_universal.reasoning import exactness


def test_delivered_and_inductor_contexts_declare_readings():
    d = cf.CONTEXTS["energy-delivered"]
    i = cf.CONTEXTS["energy-stored-inductor"]
    assert d.phrases == (cs.DELIVERED,)
    assert i.phrases == (cs.INDUCTOR,)
    assert d.pin == ("energy", "W15") and i.pin == ("energy", "W14")
    assert d.reading == cf.DELIVERED_ENERGY_READING
    assert i.reading == cf.INDUCTOR_ENERGY_READING
    assert d.says() == f"energy pinned to W15; reading: {cs.DELIVERED_READING}"
    assert i.says() == f"energy pinned to W14; reading: {cs.INDUCTOR_READING}"
    assert d.reading != i.reading
    assert [c.key for c in cf.read_where(cs.DELIVERED)] == ["energy-delivered"]
    assert [c.key for c in cf.read_where(cs.INDUCTOR)] == [
        "energy-stored-inductor"]
    for key in cs.ENERGY_PINS:
        assert cf.CONTEXTS[key].reading, key
    assert cs.NO_READING == ()
    assert all(cf.CONTEXTS[key].reading for key in cf.CONTEXTS)
    assert len({c.reading for c in cf.CONTEXTS.values() if c.reading}) == 10
    assert len(cf.CONTEXTS) == 10
    assert cs.source_reading_report()["checks"]["declared_ok"] is True


def test_delivered_and_inductor_answers_and_cross_refusals():
    d = cf.derive_in_context("energy", ("power", "time"), cs.DELIVERED)
    assert d.answered and d.equation == "energy = power * time"
    assert d.wheels == ("W15",)
    assert cf.DELIVERED_ENERGY_READING in d.text()
    q = cf.derive_in_context("energy", ("charge", "voltage"), cs.DELIVERED)
    assert q.answered and q.equation == "energy = charge * voltage"
    assert "W15" in q.wheels
    assert cf.DELIVERED_ENERGY_READING in q.text()

    i = cf.derive_in_context("energy", ("inductance", "current"), cs.INDUCTOR)
    assert i.answered and i.equation == "energy = 1/2 * inductance * current^2"
    assert i.wheels == ("W14",)
    assert cf.INDUCTOR_ENERGY_READING in i.text()

    for inputs, phrase in (
            (("inductance", "current"), cs.DELIVERED),
            (("power", "time"), cs.INDUCTOR),
            (("charge", "voltage"), cs.INDUCTOR),
            (("mass", "velocity"), cs.DELIVERED)):
        bad = cf.derive_in_context("energy", inputs, phrase)
        assert not bad.answered and "no derivation remains" in bad.reason
    assert cs.source_reading_report()["checks"]["answers_ok"] is True


def test_old_marks_and_union_hold():
    before = dmn.union_junctions()
    report = cs.source_reading_report()
    assert dmn.union_junctions() == before
    assert report["checks"]["union_unchanged"] is True
    assert report["checks"]["old_ok"] is True
    assert report["marks"] == {
        "marks": 4, "met": 4,
        "met_names": ["S1", "S2", "S3", "S4"], "missed": [],
    }
    for name, statement, held in cs.marks(report):
        assert statement == dict(cs.MARKS)[name]
        assert held is True


def test_exact_path_and_no_held_claim():
    report = cs.source_reading_report()
    root = Path(cf.__file__).resolve().parent
    for name in cs._SOURCES:
        assert exactness.module_float_sites(root / name) == {}, name
        assert not exactness.module_certain_float_divisions(root / name), name
    assert report["checks"]["model_float_sites"] == {}
    assert report["checks"]["certain_float_divisions"] == ()
    assert report["checks"]["exact_path_ok"] is True
