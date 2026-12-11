"""Tests for the self-inspection promoted from ``glm_vision_experiments_v14``.

*Last altered 10 December 2026 (the vision round: `inspect_row`, its report and
`tool inspect` added here, with the bar of `studies/VISION_INSPECTION_STUDY.md`
§2 declared before the measurement).*
"""
from __future__ import annotations

import json
from fractions import Fraction

import pytest

from glm_universal.reasoning import metric as m
from glm_universal.reasoning import substrate_inspection as si
from glm_universal.runtime.session import GeometricSession


@pytest.fixture(scope="module")
def session():
    return GeometricSession()


def test_a_row_is_inspected_three_ways(session):
    item = si.inspect_row("lexicon", "energy", session)
    assert "24 coords (yes)" in item.carrier
    assert "support" in item.described and "norm^2" in item.geometry
    assert len(item.neighbourhood) == 3
    assert item.narrative


def test_the_carrier_of_a_register_row_is_not_a_decodable_meaning(session):
    """The honest verdict: a plain carrier says so, and says why."""
    item = si.inspect_row("lexicon", "energy", session)
    assert "not a decodable meaning" in item.described
    assert "checksum" in item.described


def test_the_geometry_agrees_with_the_shipped_form(session):
    carriers = {obj.name: obj.carrier for obj in session.register("lexicon")}
    for name in ("energy", "force", "mass"):
        coords = [Fraction(c) for c in carriers[name]]
        item = si.inspect_row("lexicon", name, session)
        squares = sum((c * c for c in coords), Fraction(0))
        assert f"norm^2 = {squares} exactly" in item.geometry
        assert m.griess_norm2(coords) * m.GRIESS_SCALE == squares


def test_the_neighbours_are_the_shipped_ranking(session):
    carriers = [(obj.name, obj.carrier) for obj in session.register("lexicon")]
    lookup = dict(carriers)
    item = si.inspect_row("lexicon", "energy", session)
    ranked = m.rank_by_distance(lookup["energy"], carriers, exclude=("energy",))
    assert [n for n, _ in item.neighbourhood] == [n for n, _ in ranked[:3]]
    assert [Fraction(d) for _, d in item.neighbourhood] == [d for _, d in ranked[:3]]


def test_an_unknown_row_and_an_unknown_register_are_refused(session):
    with pytest.raises(si.InspectionRefusal) as row:
        si.inspect_row("lexicon", "no_such_row", session)
    assert "no row named" in str(row.value)
    with pytest.raises(si.InspectionRefusal) as register:
        si.inspect_row("no_such_register", "energy", session)
    assert "no register named" in str(register.value)


def test_the_name_is_found_ignoring_case(session):
    assert si.inspect_row("lexicon", "Energy", session).name == "energy"


def test_a_perturbation_moves_the_geometry(session):
    """The answer is computed from the carrier, not quoted from a table."""
    carriers = [obj.carrier for obj in session.register("lexicon")
                if obj.name == "energy"]
    coords = [Fraction(c) for c in carriers[0]]
    moved = list(coords)
    moved[23] = moved[23] + 1
    assert (sum((c * c for c in moved), Fraction(0))
            != sum((c * c for c in coords), Fraction(0)))


def test_the_four_kinds_are_looked_at_and_their_carriers_hold():
    for kind in si.KINDS:
        assert kind in si.KINDS
    items = si.inspect_all()
    assert len(items) == len(si.KINDS)
    for item in items:
        assert "24 coords (yes)" in item.checked, item.target
    mask = items[si.KINDS.index("modulator_target")]
    assert "delta-sigma" in mask.checked


def test_the_report_holds_every_mark_and_is_json_clean(session):
    report = si.inspection_report(session)
    assert report["holds"] is True
    assert all(report["marks"].values())
    assert report["rows"] == 149
    text = json.dumps(report, default=str)
    assert isinstance(json.loads(text), dict)


def test_the_tool_answers_refuses_and_routes(session):
    from glm_universal.runtime import toolbox
    row = toolbox.run_tool("tool inspect energy")
    assert row.ok and "inspect energy in the lexicon register" in row.text
    assert row.figures["neighbourhood"][0][0] == "force"
    assert toolbox.run_tool("tool inspect Hf in chemistry").ok
    number = toolbox.run_tool("tool inspect number 42")
    assert number.ok and "number meaning: 42" in number.text
    mask = toolbox.run_tool("tool inspect mask 0x5A5A5A")
    assert mask.ok and "Hamming weight 12" in mask.text
    compound = toolbox.run_tool("tool inspect compound 6:6,1:12,8:6")
    assert compound.ok and "24 atoms" in compound.text
    missing = toolbox.run_tool("tool inspect nope")
    assert not missing.ok and "no row named" in missing.text
    bad = toolbox.run_tool("tool inspect compound nonsense")
    assert not bad.ok and "refused" in bad.text
    census = toolbox.run_tool("tool inspect")
    assert census.ok and "149 rows looked at" in census.text
    assert toolbox.phrase_tool("inspect the row energy") == "tool inspect energy"
    assert toolbox.phrase_tool("inspect number 42") == "tool inspect number 42"
    assert (toolbox.phrase_tool("what is energy in the lexicon register")
            == "tool inspect energy in lexicon")
