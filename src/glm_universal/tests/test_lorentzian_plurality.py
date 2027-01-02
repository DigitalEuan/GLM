"""Tests for the plurality rule with independent wrong examples (T16).

Created 30 December 2026 (the plurality line left open by
``studies/LORENTZIAN_MAJORITY_STUDY.md`` section 7 and ``WORK.yaml`` item
``lorentzian-rest``).  The majority rule is not changed; these tests pin the
plurality policy and its explicit source condition.
"""

from fractions import Fraction
from pathlib import Path

from glm_universal.reasoning import exactness
from glm_universal.reasoning import lorentzian_majority as lm
from glm_universal.reasoning import lorentzian_plurality as lp


class TestThePluralityRule:
    def test_the_plurality_rule_answers_the_largest_group(self):
        # decoy4's shape: two honest examples against four independent decoys.
        targets = ["honest", "honest", "d1", "d2", "d3", "d4"]
        got = lp.plurality(targets)
        assert got["status"] == "plurality"
        assert got["value"] == "honest"
        assert got["largest"] == Fraction(2)
        assert got["runner_up"] == Fraction(1)
        assert got["lead"] == Fraction(1)
        assert got["share"] == Fraction(1, 3)
        # The majority rule refuses the same set: no strict majority.
        assert lm.majority(targets)["status"] == "no_majority"

    def test_a_tie_for_the_largest_group_is_refused(self):
        got = lp.plurality(["a", "a", "b", "b"])
        assert got["status"] == "tie"
        assert got["value"] is None
        assert got["tied"] == ("a", "b")
        assert got["lead"] == Fraction(0)

    def test_weights_are_exact_fractions_and_move_the_winner(self):
        targets = ["a", "a", "b"]
        weights = [Fraction(1, 2), Fraction(1, 2), Fraction(3, 2)]
        got = lp.plurality(targets, weights)
        assert got["status"] == "plurality"
        assert got["value"] == "b"
        assert got["largest"] == Fraction(3, 2)
        assert got["runner_up"] == Fraction(1)
        assert got["lead"] == Fraction(1, 2)
        assert got["share"] == Fraction(3, 5)

    def test_zero_weight_targets_do_not_win(self):
        got = lp.plurality(["a", "a", "b"], [1, 1, 0])
        assert got["value"] == "a"
        assert got["largest"] == Fraction(2)
        assert got["runner_up"] == Fraction(0)
        none = lp.plurality(["a", "b"], [0, 0])
        assert none["status"] == "no_weight"
        assert none["value"] is None
        empty = lp.plurality([])
        assert empty["status"] == "empty"
        assert empty["value"] is None

    def test_bad_weights_are_refused(self):
        for weights in ([1], [1, -1]):
            try:
                lp.plurality(["a", "b"], weights)
            except ValueError as exc:
                assert "weight" in str(exc)
            else:                                  # pragma: no cover
                raise AssertionError("bad weights were accepted")

    def test_any_hashable_target_is_allowed(self):
        got = lp.plurality([(1, 0), (2, 0), (1, 0)])
        assert got["status"] == "plurality"
        assert got["value"] == (1, 0)


class TestTheSourceCondition:
    def test_without_the_source_claim_the_rule_refuses(self):
        targets = ["honest", "honest", "d1", "d2", "d3", "d4"]
        got = lp.independent_plurality(targets)
        assert got["status"] == "source_unverified"
        assert got["value"] is None
        assert got["source"] == "unverified"
        assert "independent" in got["condition"]
        explicit_off = lp.independent_plurality(targets, independent=False)
        assert explicit_off["status"] == "source_unverified"

    def test_with_the_source_claim_decoy4_answers_where_majority_refuses(self):
        targets = ["honest", "honest", "d1", "d2", "d3", "d4"]
        got = lp.independent_plurality(targets, independent=True)
        assert got["status"] == "plurality"
        assert got["value"] == "honest"
        assert got["source"] == "independent"
        assert got["condition"] == lp.SOURCE_CONDITION
        assert lm.majority(targets)["status"] == "no_majority"

    def test_colluding_decoys_can_break_the_condition(self):
        # The condition is not checked from the targets: three colluding
        # decoys outweigh two honest examples, so plurality names the decoys.
        targets = ["honest", "honest", "decoy", "decoy", "decoy"]
        got = lp.independent_plurality(targets, independent=True)
        assert got["status"] == "plurality"
        assert got["value"] == "decoy"
        assert got["lead"] == Fraction(1)
        assert got["decoys_needed"] == Fraction(3)


class TestExactness:
    def test_no_float_site_on_the_path(self):
        assert exactness.module_float_sites(Path(lp.__file__)) == {}
