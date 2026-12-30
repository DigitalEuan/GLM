"""Tests for source-standing weights measured on the real benchmarks (T19).

Created 30 December 2026 (first follow-up to ``lorentzian-rest``).  The rules
are unchanged; these tests pin the source weights used by the measurement,
the mixed-role control, and the equality of standing weights with unit
weights on small real benchmark samples.
"""

from fractions import Fraction
from pathlib import Path

from glm_universal.reasoning import exactness
from glm_universal.reasoning import lorentzian_majority as lm
from glm_universal.reasoning import lorentzian_standing_measure as m


class TestTheWeights:
    def test_the_two_benchmark_sources_are_written(self):
        assert m.source_weight(m.PHYSICS_SOURCE) == Fraction(2)
        assert m.source_weight(m.SEMANTIC_SOURCE) == Fraction(2)
        assert m.standing_weights(3) == [Fraction(2)] * 3
        assert m.standing_weights(2, m.SEMANTIC_SOURCE) == [Fraction(2)] * 2

    def test_the_mixed_role_control_uses_written_two_and_supplied_one(self):
        got = m.mixed_role_weights(["honest", "decoy", "honest"])
        assert got == [Fraction(2), Fraction(1), Fraction(2)]
        try:
            m.mixed_role_weights(["unknown"])
        except ValueError as exc:
            assert "honest or decoy" in str(exc)
        else:                                  # pragma: no cover
            raise AssertionError("an unknown role was accepted")
        # On a truth against one decoy, unit weights refuse and the declared
        # mixed weights answer the written truth.
        assert lm.majority(["truth", "decoy"])["status"] == "no_majority"
        assert lm.majority(["truth", "decoy"],
                           m.mixed_role_weights(["honest", "decoy"])
                           )["value"] == "truth"


class TestThePhysicsMeasurement:
    def test_standing_weights_equal_unit_weights_on_real_queries(self):
        got = m.physics_measure(queries=3,
                                conditions=("clean1", "decoy2", "collude3"))
        assert got["standing_weight"] == Fraction(2)
        assert got["queries"] == 3
        for name, row in got["conditions"].items():
            assert row["present"] + row["absent"] == 3
            assert all(row["standing_equals_unit"].values()), name
            assert set(row["modes"]) == {"unit", "standing", "mixed"}
            for mode in ("unit", "standing", "mixed"):
                assert set(row["modes"][mode]) == set(m.PHYSICS_RULES)
        # The declared role control can change an answer on a decoy query.
        assert any(any(row["mixed_changed_from_unit"].values())
                   for row in got["conditions"].values())

    def test_the_measurement_keeps_all_five_evidence_conditions(self):
        got = m.measure(queries=2, semantic_limit=4)
        assert set(got["physics"]["conditions"]) == {
            "clean1", "clean2", "clean3", "decoy2", "decoy3"}
        assert got["all_standing_equal_unit"] is True
        assert got["physics_source_weight"] == Fraction(2)
        assert got["semantic_source_weight"] == Fraction(2)


class TestTheSemanticMeasurement:
    def test_standing_weights_equal_unit_weights_on_a_real_sample(self):
        standing = m.semantic_measure(limit=25)
        unit = m.semantic_measure(limit=25, weights_mode="unit")
        assert standing["standing_weight"] == Fraction(2)
        assert unit["standing_weight"] == Fraction(1)
        assert standing["queries"] == unit["queries"] == 25
        assert sum(standing["by_k"][k]["queries"] for k in (1, 2, 3)) == 25
        for k in (1, 2, 3):
            for rule in m.SEMANTIC_RULES:
                assert standing["by_k"][k][rule] == unit["by_k"][k][rule]


class TestExactness:
    def test_no_float_site_on_the_path(self):
        assert exactness.module_float_sites(Path(m.__file__)) == {}
