"""Tests for source-standing weights (T17).

Created 30 December 2026 (the weights line left open by
``studies/LORENTZIAN_MAJORITY_STUDY.md`` section 7 and ``WORK.yaml`` item
``lorentzian-rest``).  The majority and plurality rules are unchanged; these
tests pin how a source's standing becomes an exact weight and that the
weighted rules use it.
"""

from fractions import Fraction
from pathlib import Path

from glm_universal.reasoning import exactness
from glm_universal.reasoning import lorentzian_majority as lm
from glm_universal.reasoning import lorentzian_plurality as lp
from glm_universal.reasoning import source_standing as ss


class TestTheDeclaredStanding:
    def test_the_two_standings_and_their_exact_weights(self):
        assert ss.STANDINGS == ("supplied", "written")
        assert ss.STANDING_WEIGHTS == {
            "supplied": Fraction(1), "written": Fraction(2)}
        assert ss.weight_of("supplied") == Fraction(1)
        assert ss.weight_of("written") == Fraction(2)

    def test_a_path_takes_its_standing_from_the_source_tiers(self):
        assert ss.standing_of("source_material/ToDo/item.txt") == "supplied"
        assert ss.standing_of("archive/old.md") == "supplied"
        assert ss.standing_of("WORK.yaml") == "written"
        assert ss.standing_of("studies/LORENTZIAN_MAJORITY_STUDY.md") == "written"
        assert ss.weight_of("source_material/ToDo/item.txt") == Fraction(1)
        assert ss.weight_of("studies/LORENTZIAN_MAJORITY_STUDY.md") == Fraction(2)

    def test_weights_of_keeps_order_and_exactness(self):
        sources = ["source_material/a.txt", "studies/b.md", "archive/c.md"]
        got = ss.weights_of(sources)
        assert got == [Fraction(1), Fraction(2), Fraction(1)]
        assert all(isinstance(w, Fraction) for w in got)

    def test_a_custom_table_must_declare_the_standing_and_be_non_negative(self):
        got = ss.weight_of("WORK.yaml", {"written": 3, "supplied": 1})
        assert got == Fraction(3)
        try:
            ss.weight_of("source_material/a.txt", {"written": 3})
        except ValueError as exc:
            assert "supplied" in str(exc)
        else:                                  # pragma: no cover
            raise AssertionError("an undeclared standing was accepted")
        for bad in ({"written": -1, "supplied": 1},
                    {"written": 1, "supplied": -1}):
            try:
                ss.weights_of(["WORK.yaml", "source_material/a.txt"], bad)
            except ValueError as exc:
                assert "non-negative" in str(exc)
            else:                              # pragma: no cover
                raise AssertionError("a negative weight was accepted")


class TestTheWeightedRulesUseTheStanding:
    def test_written_evidence_can_confirm_what_unit_weights_refuse(self):
        # Two written examples against three agreeing supplied ones: unit
        # majority follows the three supplied examples; the standing weights
        # give the written group 4 against 3, a strict majority.
        targets = ["honest", "honest", "supplied", "supplied", "supplied"]
        sources = ["studies/a.md", "studies/b.md",
                   "source_material/s1.txt", "source_material/s2.txt",
                   "source_material/s3.txt"]
        weights = ss.weights_of(sources)
        unit = lm.majority(targets)
        weighted = lm.majority(targets, weights)
        assert unit["status"] == "majority" and unit["value"] == "supplied"
        assert weighted["status"] == "majority" and weighted["value"] == "honest"
        assert weighted["groups"]["honest"] == Fraction(4)
        assert weighted["weight"] == Fraction(7)

    def test_a_written_source_against_two_agreeing_supplied_is_a_tie(self):
        targets = ["honest", "s", "s"]
        sources = ["studies/a.md",
                   "source_material/s1.txt", "source_material/s2.txt"]
        weights = ss.weights_of(sources)
        assert lm.majority(targets, weights)["status"] == "no_majority"
        got = lp.plurality(targets, weights)
        assert got["status"] == "tie"
        assert got["value"] is None
        assert got["largest"] == Fraction(2)

    def test_plurality_with_standing_weights_answers_the_written_group(self):
        # The same decoy4 shape as the plurality tests: one written honest
        # example against two independent supplied decoys. Unit weights refuse
        # as a tie; standing weights answer the written group.
        targets = ["honest", "d1", "d2"]
        sources = ["WORK.yaml", "source_material/d1.txt",
                   "source_material/d2.txt"]
        weights = ss.weights_of(sources)
        unit = lp.plurality(targets)
        assert unit["status"] == "tie"
        got = lp.plurality(targets, weights)
        assert got["status"] == "plurality"
        assert got["value"] == "honest"
        assert got["share"] == Fraction(1, 2)


class TestExactness:
    def test_no_float_site_on_the_path(self):
        assert exactness.module_float_sites(Path(ss.__file__)) == {}
