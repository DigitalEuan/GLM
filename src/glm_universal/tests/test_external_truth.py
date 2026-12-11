"""Tests of ``reasoning.external_truth`` -- the marks of EXTERNAL_TRUTH_STUDY §2.

*Created 11 December 2026* (the roadmap round, P5).  The marks were declared in
``studies/EXTERNAL_TRUTH_STUDY.md`` §2 before the module was written; these
tests pin the five of them, and one of them proves that a register digit
outside its standard interval is named rather than passed.
"""

from __future__ import annotations

import pathlib
from fractions import Fraction
from unittest import mock

from glm_universal.reasoning import external_truth as et
from glm_universal.semantics import reference


class TestTheMarks:
    def test_the_summary_holds_all_five(self):
        measured = et.summary()
        assert measured["holds"], [m for m in measured["marks"] if not m["holds"]]
        assert measured["held"] == 5 and measured["of"] == 5

    def test_the_ledger_is_forty_one_records_in_three_domains(self):
        result = et.report()
        assert result["of"] == 41
        assert result["by_domain"] == {"SI": 7, "chemistry": 30, "physics": 4}

    def test_every_record_carries_its_source_and_its_read_date(self):
        rows = et.report()["rows"]
        for row in rows:
            assert row["read"] == et.READ_DATE
            assert row["status"] in ("definition", "measurement", "derived")
            assert row["source"].strip() and row["held_by"].strip()
            assert row["class"] in et.CLASSES

    def test_the_report_writes_nothing(self):
        result = et.report()
        assert result["digests_match"]
        assert result["written"] is False
        assert len(result["digests_before"]) == len(et.FILES_READ) == 4


class TestTheSiConstants:
    def test_the_seven_values_are_the_brochures(self):
        held = reference.SI_DEFINING_CONSTANTS
        assert len(et.SI_LEDGER) == 7
        for key, value, _unit, _dimension in et.SI_LEDGER:
            assert held[key][1] == value, key

    def test_a_wrong_dimension_would_be_reported(self):
        rows = [r for r in et.report()["rows"] if r["domain"] == "SI"]
        assert all(r["class"] == et.SUPPORTED for r in rows)
        assert any("value_agrees" in r["detail"] for r in rows)


class TestTheChemistryRecords:
    def test_a_digit_outside_its_interval_is_named_not_passed(self):
        real = et._register_weights()
        broken = dict(real)
        #  The standard is [79.901, 79.907]; 79.5 is outside it at any precision.
        broken["Br"] = Fraction("79.5")
        with mock.patch("glm_universal.reasoning.external_truth._register_weights",
                        lambda: broken):
            measured = et.summary()
        mark = {m["mark"]: m for m in measured["marks"]}["E3"]
        #  E3 claims coverage, not agreement: the disagreement is named, and
        #  the mark still holds because the record was judged.
        assert mark["holds"]
        assert mark["inconsistent"] == ["chemistry:Br"]
        row = {r["id"]: r for r in measured["report"]["rows"]}["chemistry:Br"]
        assert row["class"] == et.INCONSISTENT
        assert row["held"] == "159/2 u"
        assert "79901/1000" in row["external"] and "79907/1000" in row["external"]

    def test_a_value_outside_the_registers_is_counted_unvalidated(self):
        result = et.report()
        assert result["held_symbols"] == 118
        assert len(result["unvalidated_symbols"]) == 118 - 30
        assert "Ac" in result["unvalidated_symbols"]
        assert result["classes"][et.UNVALIDATED] == 118 - 30


class TestThePhysicsIdentities:
    def test_the_identity_uses_the_registers_own_vectors(self):
        vectors = et._register_vectors()
        combined = [Fraction(0)] * len(et.AXES)
        for name, sign in et.PHYSICS_LEDGER[0][2]:      # speed = length / time
            for index, exponent in enumerate(vectors[name]):
                combined[index] += sign * exponent
        assert tuple(combined) == vectors["speed"]

    def test_every_identity_names_its_derived_unit(self):
        units = [row[3] for row in et.PHYSICS_LEDGER]
        assert units == ["m/s", "N", "J", "Pa"]


class TestTheRule:
    def test_no_float_on_the_path(self):
        from glm_universal.reasoning import exactness
        assert not exactness.module_float_sites(pathlib.Path(et.__file__))
