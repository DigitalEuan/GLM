"""Tests for the stored-energy reading in words (``CONTEXT_READING_STUDY.md``).

*Created 18 December 2026 (Phase 340).*

*Last altered 2 January 2027 (Phase 607: the three joins now have their own
readings, so all ten contexts carry a distinct reading; the stored-energy
reading stays only on the capacitor).*

*Last altered 31 December 2026 (Phase 550: the two oscillator pins,
`oscillator-spring` and `oscillator-lc`, now have their own readings, so all
seven pin contexts carry a reading; the stored-energy reading stays only on
the capacitor).*

*Last altered 31 December 2026 (Phase 549: the two remaining energy pins,
`energy-delivered` and `energy-stored-inductor`, now have their own readings,
so five contexts carry a reading; the stored-energy reading stays only on the
capacitor).*

*Last altered 31 December 2026 (Phase 548: the stored-energy reading stays
only on the capacitor; the two new energy contexts have their own readings).*
"""
from __future__ import annotations

from pathlib import Path

from glm_universal.engineering import context_frames as cf
from glm_universal.engineering import context_frames_study as cfs
from glm_universal.engineering import context_reading as cr
from glm_universal.engineering import domains as dmn
from glm_universal.reasoning import exactness


def test_only_capacitor_declares_reading_in_words():
    cap = cf.CONTEXTS["energy-stored-capacitor"]
    assert cap.reading == cr.READING
    assert cap.says() == f"energy pinned to W3; reading: {cr.READING}"
    for key, ctx in cf.CONTEXTS.items():
        if key != "energy-stored-capacitor":
            assert ctx.reading != cr.READING, key
            assert f"reading: {cr.READING}" not in ctx.says(), key
    assert cf.CONTEXTS["energy-kinetic"].reading == cf.KINETIC_ENERGY_READING
    assert cf.CONTEXTS["energy-thermal"].reading == cf.THERMAL_ENERGY_READING
    assert cf.CONTEXTS["energy-delivered"].reading == cf.DELIVERED_ENERGY_READING
    assert (cf.CONTEXTS["energy-stored-inductor"].reading
            == cf.INDUCTOR_ENERGY_READING)
    assert (cf.CONTEXTS["oscillator-spring"].reading
            == cf.OSCILLATOR_SPRING_READING)
    assert cf.CONTEXTS["oscillator-lc"].reading == cf.OSCILLATOR_LC_READING
    assert (cf.CONTEXTS["rotating-drive"].reading
            == cf.ROTATING_DRIVE_READING)
    assert cf.CONTEXTS["wave-drive"].reading == cf.WAVE_DRIVE_READING
    assert (cf.CONTEXTS["generator-lc"].reading
            == cf.GENERATOR_LC_READING)
    assert len({c.reading for c in cf.CONTEXTS.values() if c.reading}) == 10
    assert cr.reading_report()["checks"]["reading_ok"] is True


def test_stored_answers_say_reading_and_delivered_does_not():
    stored = cf.derive_in_context(
        "energy", ("power", "time"), "the energy is stored in a capacitor")
    source = cf.derive_in_context(
        "energy", ("charge", "voltage"), "the energy is stored in a capacitor")
    delivered = cf.derive_in_context(
        "energy", ("power", "time"), "the energy is delivered over a time")
    assert stored.equation == "energy = 1/2 * power * time"
    assert cr.READING in stored.text()
    assert source.equation == "energy = 1/2 * charge * voltage"
    assert cr.READING in source.text()
    assert delivered.equation == "energy = power * time"
    assert cr.READING not in delivered.text()
    assert cr.reading_report()["checks"]["answers_ok"] is True


def test_old_probes_and_coupling_marks_hold():
    written = {p["key"]: p["grade"] for p in cfs.probes(False)}
    amended = {p["key"]: p["grade"] for p in cfs.probes(True)}
    assert written["x5b"] == "wrong"
    assert all(g in ("correct", "correct refusal")
               for g in amended.values())
    report = cr.reading_report()
    assert report["checks"]["old_ok"] is True
    before = dmn.union_junctions()
    pins, table = cf.frame_of(
        [cf.CONTEXTS["energy-stored-capacitor"]],
        "energy", ("power", "time"))
    assert pins == {"energy": "W3"}
    assert table == before
    assert dmn.union_junctions() == before


def test_marks_exact_path_and_no_held_claim():
    report = cr.reading_report()
    assert report["marks"] == {
        "marks": 4, "met": 4,
        "met_names": ["R1", "R2", "R3", "R4"], "missed": [],
    }
    for name, statement, held in cr.marks(report):
        assert statement == dict(cr.MARKS)[name]
        assert held is True
    root = Path(cf.__file__).resolve().parent
    for name in cr._SOURCES:
        assert exactness.module_float_sites(root / name) == {}, name
        assert not exactness.module_certain_float_divisions(root / name), name
    assert report["checks"]["exact_path_ok"] is True
