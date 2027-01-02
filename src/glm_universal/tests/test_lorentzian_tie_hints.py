"""Tests for settling a Leech-level address tie with address hints (T23).

Created 30 December 2026 (the follow-up from the ``lorentzian-rest``
brainstorm recorded in ``WORK.yaml``).  No rule and no stored measurement
changes; these tests pin the summed-score settlement, the still-tied and
conflicting refusals, the unique and uncut cases and the exactness check.
"""

from fractions import Fraction
from pathlib import Path

from glm_universal.reasoning import exactness
from glm_universal.reasoning import lean_address as la
from glm_universal.reasoning import lorentzian_tie_hints as lth

F = Fraction


def _conflates_vector():
    return lth.declaration_hint("GLM.Address.Conflates")


class TestSettling:
    def test_one_leaning_hint_settles_the_tie(self):
        vector = _conflates_vector()
        hint = lth.hint_with(vector, {4: -1})
        figures = lth.settle_tie(vector, [hint])
        assert figures["size"] == 2
        assert figures["status"] == "settled"
        candidates = figures["candidates"]
        assert figures["value"] == candidates[0]
        assert candidates[0] != candidates[1]
        assert figures["scores"] == (F(7, 16), F(-1, 16))
        assert figures["identity_scores"] == figures["scores"]
        assert figures["identity_holds"] is True
        assert figures["top"] == F(7, 16)
        assert figures["margin"] == F(1, 2)
        assert figures["weight"] == F(1)
        assert figures["dispersion"] == F(0)
        assert figures["norm"] == F(0)
        assert figures["decomposition_holds"] is True
        assert figures["norm_equals_minus_wd"] is True
        assert figures["lift_null"] is True
        assert "settled" in lth.settle_text(figures)

    def test_several_agreeing_hints_add_their_scores(self):
        vector = _conflates_vector()
        one = lth.settle_tie(vector, [lth.hint_with(vector, {4: -1})])
        two = lth.settle_tie(vector, [lth.hint_with(vector, {4: -1}),
                                      lth.hint_with(vector, {9: 1})])
        assert two["status"] == "settled"
        assert two["value"] == one["value"]
        assert two["hint_count"] == 2
        assert two["scores"] == (F(7, 8), F(-1, 8))
        assert two["margin"] == F(1)
        assert two["margin"] > one["margin"]
        assert two["weight"] == F(2)
        assert two["dispersion"] == F(1, 8)
        assert two["norm"] == F(-1, 4)
        assert two["decomposition_holds"] is True
        assert two["norm_equals_minus_wd"] is True

    def test_opposite_hints_keep_the_tie_and_refuse(self):
        vector = _conflates_vector()
        figures = lth.settle_tie(vector, [lth.hint_with(vector, {4: -1}),
                                          lth.hint_with(vector, {4: 1})])
        assert figures["status"] == "tied"
        assert figures["value"] is None
        assert len(figures["tied"]) == 2
        assert figures["scores"] == (F(3, 8), F(3, 8))
        assert figures["margin"] is None
        assert figures["dispersion"] == F(1, 4)
        assert figures["norm"] == F(-1, 2)
        assert figures["identity_holds"] is True
        assert "refused" in lth.settle_text(figures)
        assert "tied" in figures["reason"]

    def test_disagreeing_hints_are_refused_by_the_budget(self):
        vector = _conflates_vector()
        opposite = [lth.hint_with(vector, {4: -1}),
                    lth.hint_with(vector, {4: 1})]
        refused = lth.settle_tie(vector, opposite, budget=F(1, 8))
        assert refused["status"] == "conflicting"
        assert refused["value"] is None
        assert refused["dispersion"] == F(1, 4)
        assert "disagree" in refused["reason"]
        assert "refused" in lth.settle_text(refused)
        agreeing = [lth.hint_with(vector, {4: -1}),
                    lth.hint_with(vector, {9: 1})]
        allowed = lth.settle_tie(vector, agreeing, budget=F(1, 8))
        assert allowed["status"] == "settled"
        assert allowed["value"] is not None
        assert allowed["dispersion"] == F(1, 8)


class TestOtherStatuses:
    def test_a_unique_address_is_not_moved_by_hints(self):
        vector = lth.declaration_hint("GLM.Address.InLeech")
        figures = lth.settle_tie(vector, [lth.hint_with(vector, {4: 1})])
        assert figures["size"] == 1
        assert figures["status"] == "unique"
        assert figures["value"] is not None
        assert figures["tied"] == ()
        assert figures["lift_null"] is True

    def test_a_class_above_the_cap_is_refused_not_cut(self):
        vector = _conflates_vector()
        hint = lth.hint_with(vector, {4: -1})
        figures = lth.settle_tie(vector, [hint], cap=1)
        assert figures["status"] == "uncut"
        assert figures["value"] is None
        assert figures["size"] == 2
        assert "cap 1" in figures["reason"]

    def test_bad_input_is_refused(self):
        vector = _conflates_vector()
        hint = lth.hint_with(vector, {4: -1})
        for bad in (lambda: lth.settle_tie(vector, []),
                    lambda: lth.settle_tie(vector[:23], [hint]),
                    lambda: lth.settle_tie(vector, [hint[:23]]),
                    lambda: lth.settle_tie(vector, [hint], budget=F(-1)),
                    lambda: lth.hint_with(vector, {24: 1}),
                    lambda: lth.hint_with(vector, {4: F(1, 2)}),
                    lambda: lth.declaration_hint("GLM.NotAnAddress"),
                    lambda: lth.declaration_hint("")):
            try:
                bad()
            except ValueError as exc:
                assert str(exc)
            else:                                   # pragma: no cover
                raise AssertionError("a bad hint input was accepted")
        assert la.SCALE == 9


class TestExactness:
    def test_no_float_site_on_the_path(self):
        assert exactness.module_float_sites(Path(lth.__file__)) == {}
