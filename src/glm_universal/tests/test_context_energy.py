"""Tests for the kinetic and thermal energy contexts (Phase 548).

*Created 31 December 2026 (Phase 548).*
"""
from __future__ import annotations

from pathlib import Path

from glm_universal.engineering import context_energy as ce
from glm_universal.engineering import context_frames as cf
from glm_universal.engineering import domains as dmn
from glm_universal.reasoning import exactness


def test_kinetic_and_thermal_contexts_are_declared_with_readings():
    kin = cf.CONTEXTS["energy-kinetic"]
    thm = cf.CONTEXTS["energy-thermal"]
    assert kin.phrases == (ce.KINETIC,)
    assert thm.phrases == (ce.THERMAL,)
    assert kin.pin == ("energy", "W5") and kin.join is None
    assert thm.pin == ("energy", "W8") and thm.join is None
    assert kin.reading == cf.KINETIC_ENERGY_READING
    assert thm.reading == cf.THERMAL_ENERGY_READING
    assert kin.reading != thm.reading
    assert [c.key for c in cf.read_where(ce.KINETIC)] == ["energy-kinetic"]
    assert [c.key for c in cf.read_where(ce.THERMAL)] == ["energy-thermal"]
    assert len(cf.CONTEXTS) == 10
    assert ce.energy_report()["checks"]["declared_ok"] is True


def test_kinetic_and_thermal_answers_and_cross_pin_refusals():
    kin = cf.derive_in_context("energy", ("mass", "velocity"), ce.KINETIC)
    assert kin.answered and kin.equation == "energy = 1/2 * mass * velocity^2"
    assert kin.wheels == ("W5",)
    assert cf.KINETIC_ENERGY_READING in kin.text()
    mom = cf.derive_in_context("energy", ("momentum", "mass"), ce.KINETIC)
    assert mom.answered and mom.equation == "energy = 1/2 * momentum^2 / mass"
    assert mom.wheels == ("W5",)

    thm = cf.derive_in_context(
        "energy", ("mass", "specific_heat_capacity", "temperature"), ce.THERMAL)
    assert thm.answered
    assert thm.equation == "energy = mass * specific_heat_capacity * temperature"
    assert thm.wheels == ("W8",)
    assert cf.THERMAL_ENERGY_READING in thm.text()
    ent = cf.derive_in_context("energy", ("temperature", "entropy"), ce.THERMAL)
    assert ent.answered and ent.equation == "energy = temperature * entropy"
    assert ent.wheels == ("W8",)

    for inputs, phrase in (
            (("mass", "specific_heat_capacity", "temperature"), ce.KINETIC),
            (("mass", "velocity"), ce.THERMAL)):
        bad = cf.derive_in_context("energy", inputs, phrase)
        assert not bad.answered and "no derivation remains" in bad.reason
    assert ce.energy_report()["checks"]["answers_ok"] is True


def test_declared_four_input_tie_resolves_under_each_context():
    inputs = ("mass", "velocity", "specific_heat_capacity", "temperature")
    plain = dmn.derive_domains("energy", inputs)
    assert not plain.answered
    assert "ambiguous" in plain.reason and len(plain.found) == 2
    kin = cf.derive_in_context("energy", inputs, ce.KINETIC)
    thm = cf.derive_in_context("energy", inputs, ce.THERMAL)
    assert kin.answered and kin.equation == "energy = 1/2 * mass * velocity^2"
    assert kin.wheels == ("W5",)
    assert thm.answered
    assert thm.equation == "energy = mass * specific_heat_capacity * temperature"
    assert thm.wheels == ("W8",)
    both = cf.derive_in_context("energy", inputs,
                                 ce.KINETIC + " and " + ce.THERMAL)
    assert not both.answered and "say different things" in both.reason
    assert ce.energy_report()["checks"]["tie_ok"] is True


def test_old_marks_union_and_exact_path_hold():
    before = dmn.union_junctions()
    report = ce.energy_report()
    assert dmn.union_junctions() == before
    assert report["checks"]["union_unchanged"] is True
    assert report["checks"]["old_ok"] is True
    assert report["marks"] == {
        "marks": 4, "met": 4,
        "met_names": ["E1", "E2", "E3", "E4"], "missed": [],
    }
    for name, statement, held in ce.marks(report):
        assert statement == dict(ce.MARKS)[name]
        assert held is True
    root = Path(cf.__file__).resolve().parent
    for name in ce._SOURCES:
        assert exactness.module_float_sites(root / name) == {}, name
        assert not exactness.module_certain_float_divisions(root / name), name
    assert report["checks"]["exact_path_ok"] is True
