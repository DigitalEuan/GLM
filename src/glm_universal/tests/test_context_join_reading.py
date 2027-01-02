"""Tests for the three context join readings (Phase 607).

*Created 2 January 2027 (Phase 607).*
"""
from __future__ import annotations

from pathlib import Path

import pytest

from glm_universal.engineering import context_frames as cf
from glm_universal.engineering import context_join_reading as cj
from glm_universal.engineering import domains as dmn
from glm_universal.reasoning import exactness


@pytest.fixture(scope="module")
def report():
    return cj.join_reading_report()


def test_three_joins_declare_readings_and_all_ten_contexts_read(report):
    r = cf.CONTEXTS["rotating-drive"]
    w = cf.CONTEXTS["wave-drive"]
    g = cf.CONTEXTS["generator-lc"]
    assert r.phrases == (cj.ROTATING,) and w.phrases == (cj.WAVE,)
    assert g.phrases == (cj.GENERATOR,)
    assert r.join == (("W9", "W13"), ("angle",))
    assert w.join == (("W9", "W13"), ("angle",))
    assert g.join == (("W13", "W14"), ("angular_frequency",))
    assert r.reading == cf.ROTATING_DRIVE_READING
    assert w.reading == cf.WAVE_DRIVE_READING
    assert g.reading == cf.GENERATOR_LC_READING
    assert r.says() == (
        f"angle joined across W9/W13 for this question; "
        f"reading: {cj.ROTATING_READING}")
    assert w.says() == (
        f"angle joined across W9/W13 for this question; "
        f"reading: {cj.WAVE_READING}")
    assert g.says() == (
        f"angular_frequency joined across W13/W14 for this question; "
        f"reading: {cj.GENERATOR_READING}")
    assert len({r.reading, w.reading, g.reading}) == 3
    for key in cf.CONTEXTS:
        assert cf.CONTEXTS[key].reading, key
    assert len({c.reading for c in cf.CONTEXTS.values() if c.reading}) == 10
    assert len(cf.CONTEXTS) == 10
    assert report["checks"]["declared_ok"] is True


def test_join_answers_with_reading_and_without_context_is_refused(report):
    r = cf.derive_in_context("angular_frequency", ("angular_velocity",),
                             cj.ROTATING)
    assert r.answered and r.equation == "angular_frequency = angular_velocity"
    assert bool(r.wheels)
    assert any(j.startswith("angle (W9=W13)") for j in r.junctions)
    assert cf.ROTATING_DRIVE_READING in r.text()

    w = cf.derive_in_context("angular_frequency", ("angular_velocity",),
                             cj.WAVE)
    assert w.answered and w.equation == "angular_frequency = angular_velocity"
    assert cf.WAVE_DRIVE_READING in w.text()
    wr = cf.derive_in_context("angular_velocity", ("angular_frequency",),
                              cj.WAVE)
    assert wr.answered and wr.equation == "angular_velocity = angular_frequency"
    assert cf.WAVE_DRIVE_READING in wr.text()

    g = cf.derive_in_context(
        "spring_constant", ("mass", "inductance", "capacitance"), cj.GENERATOR)
    assert g.answered
    assert g.equation == "spring_constant = mass / inductance / capacitance"
    assert bool(g.wheels)
    assert any(j.startswith("angular_frequency (W13=W14)")
               for j in g.junctions)
    assert cf.GENERATOR_LC_READING in g.text()

    assert not dmn.derive_domains(
        "angular_frequency", ("angular_velocity",)).answered
    assert not dmn.derive_domains(
        "angular_velocity", ("angular_frequency",)).answered
    assert not dmn.derive_domains(
        "spring_constant", ("mass", "inductance", "capacitance")).answered
    assert report["checks"]["answers_ok"] is True


def test_old_marks_and_union_hold(report):
    before = dmn.union_junctions()
    assert dmn.union_junctions() == before
    assert report["checks"]["union_unchanged"] is True
    assert report["checks"]["old_ok"] is True
    assert report["marks"] == {
        "marks": 4, "met": 4,
        "met_names": ["J1", "J2", "J3", "J4"], "missed": [],
    }
    for name, statement, held in cj.marks(report):
        assert statement == dict(cj.MARKS)[name]
        assert held is True


def test_exact_path_and_no_held_claim(report):
    root = Path(cf.__file__).resolve().parent
    for name in cj._SOURCES:
        assert exactness.module_float_sites(root / name) == {}, name
        assert not exactness.module_certain_float_divisions(root / name), name
    assert report["checks"]["model_float_sites"] == {}
    assert report["checks"]["certain_float_divisions"] == ()
    assert report["checks"]["exact_path_ok"] is True
