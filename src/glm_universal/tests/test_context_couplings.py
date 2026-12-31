"""Tests for the Phase 338 context couplings (``CONTEXT_COUPLINGS_STUDY.md``).

*Created 18 December 2026 (Phase 338).*

*Last altered 31 December 2026 (Phase 548: the ten declared contexts add the
kinetic and thermal energy contexts; the old eight are unchanged).*
"""
from __future__ import annotations

from pathlib import Path

from glm_universal.engineering import context_couplings as cc
from glm_universal.engineering import context_frames as cf
from glm_universal.engineering import domains as dmn
from glm_universal.reasoning import exactness


def test_ten_contexts_declared_with_the_two_new_joins():
    got = cc.couplings_report()
    assert len(cf.CONTEXTS) == 10
    assert {
        "energy-delivered", "energy-stored-capacitor",
        "energy-stored-inductor", "oscillator-spring", "oscillator-lc",
        "rotating-drive", "wave-drive", "generator-lc",
    } <= set(cf.CONTEXTS)
    assert cf.CONTEXTS["wave-drive"].join == (("W9", "W13"), ("angle",))
    assert cf.CONTEXTS["generator-lc"].join == (
        ("W13", "W14"), ("angular_frequency",))
    assert [c.key for c in cf.read_where("a wave drives the oscillator")] \
        == ["wave-drive"]
    assert [c.key for c in cf.read_where("a generator drives the lc circuit")] \
        == ["generator-lc"]
    assert got["checks"]["declared_ok"] is True


def test_wave_drive_answers_and_without_context_refuses():
    assert cf.derive_in_context(
        "angular_frequency", ("angular_velocity",),
        "a wave drives the oscillator").equation \
        == "angular_frequency = angular_velocity"
    assert cf.derive_in_context(
        "angular_velocity", ("angular_frequency",),
        "a wave drives the oscillator").equation \
        == "angular_velocity = angular_frequency"
    assert cf.derive_in_context(
        "angular_frequency", ("power", "torque"),
        "a wave drives the oscillator").equation \
        == "angular_frequency = power / torque"
    for target, inputs in (
            ("angular_frequency", ("angular_velocity",)),
            ("angular_velocity", ("angular_frequency",)),
            ("angular_frequency", ("power", "torque"))):
        assert not dmn.derive_domains(target, inputs).answered
    assert cc.couplings_report()["checks"]["wave_ok"] is True


def test_generator_lc_answers_cross_wheel_and_keeps_lc_answer():
    got = cf.derive_in_context(
        "spring_constant", ("mass", "inductance", "capacitance"),
        "a generator drives the lc circuit")
    assert got.equation == "spring_constant = mass / inductance / capacitance"
    lc = cf.derive_in_context(
        "angular_frequency", ("inductance", "capacitance"),
        "a generator drives the lc circuit")
    plain = dmn.derive_domains(
        "angular_frequency", ("inductance", "capacitance"))
    assert lc.equation == plain.equation \
        == "angular_frequency = (1 / inductance / capacitance)^(1/2)"
    assert not dmn.derive_domains(
        "spring_constant", ("mass", "inductance", "capacitance")).answered
    assert cc.couplings_report()["checks"]["generator_ok"] is True


def test_union_is_unchanged_and_old_probes_hold():
    before = dmn.union_junctions()
    pins, table = cf.frame_of(
        [cf.CONTEXTS["wave-drive"], cf.CONTEXTS["generator-lc"]],
        "spring_constant", ("mass", "inductance", "capacitance"))
    assert pins == {}
    assert dmn.union_junctions() == before
    assert table[("W9", "W13")] == ("frequency", "angle")
    assert table[("W13", "W14")] == ("angular_frequency",)
    report = cc.couplings_report()
    assert report["checks"]["union_unchanged"] is True
    assert report["checks"]["old_probes_ok"] is True


def test_marks_exact_path_and_no_held_claim():
    report = cc.couplings_report()
    assert report["marks"] == {
        "marks": 5, "met": 5,
        "met_names": ["K1", "K2", "K3", "K4", "K5"], "missed": [],
    }
    for name, statement, held in cc.marks(report):
        assert statement == dict(cc.MARKS)[name]
        assert held is True
    root = Path(cc.__file__).resolve().parent
    assert exactness.module_float_sites(Path(cc.__file__)) == {}
    assert exactness.module_float_sites(root / "context_frames.py") == {}
    assert not exactness.module_certain_float_divisions(Path(cc.__file__))
    assert report["checks"]["exact_path_ok"] is True
