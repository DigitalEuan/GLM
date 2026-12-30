"""Tests for the read-only address tie census (T22).

Created 30 December 2026 (the follow-up from the ``lorentzian-rest``
brainstorm recorded in ``WORK.yaml``).  No rule and no stored measurement
changes; these tests pin the census counts, the equal-score identity, the
weighting of duplicate feature vectors, the unlisted-cap honesty and the
exactness check on a small slice.
"""

from fractions import Fraction
from pathlib import Path

from glm_universal.reasoning import exactness
from glm_universal.reasoning import lean_address as la
from glm_universal.reasoning import lorentzian_address_census as lac


class TestSmallCensus:
    def test_a_small_slice_confirms_the_certificate(self):
        report = lac.address_census(limit=12, jobs=1)
        assert report["declarations"] == 12
        assert report["distinct_feature_vectors"] <= 12
        assert sum(report["tie_size_histogram"].values()) == 12
        assert (report["unique_declarations"]
                + report["tied_declarations"] == 12)
        assert report["certs_checked"] == report["distinct_feature_vectors"]
        assert report["certs_unlisted"] == 0
        assert report["all_equal_scores"] is True
        assert report["all_score_matches_distance"] is True
        assert report["all_roots_norm_two"] is True
        assert report["all_lift_null"] is True
        assert report["score_identity_holds"] is True
        assert report["holds"] is True
        assert report["certs_listed"] == report["certs_checked"]
        assert report["worst_distance2"] >= 0

    def test_duplicate_feature_vectors_are_weighted_by_declaration(self):
        table = la.feature_table()
        tied_vec = table["GLM.Address.Conflates"]
        unique_vec = table["GLM.Address.InLeech"]
        synthetic = {
            "A.tied1": tied_vec,
            "A.tied2": tied_vec,
            "B.unique": unique_vec,
        }
        report = lac.address_census(jobs=1, table=synthetic)
        assert report["declarations"] == 3
        assert report["distinct_feature_vectors"] == 2
        assert report["tied_declarations"] == 2
        assert report["unique_declarations"] == 1
        assert report["tie_size_histogram"] == {1: 1, 2: 2}
        assert report["largest_tie_class"] == 2
        assert report["largest_tie_class_at"] == ("A.tied1", "A.tied2")
        assert report["holds"] is True

    def test_a_class_above_the_cap_is_reported_not_claimed(self):
        table = la.feature_table()
        synthetic = {"A.tied": table["GLM.Address.Conflates"]}
        report = lac.address_census(jobs=1, cap=1, table=synthetic)
        assert report["certs_unlisted"] == 1
        assert report["certs_listed"] == 0
        assert report["all_equal_scores"] is False
        assert report["score_identity_holds"] is False
        assert report["holds"] is False
        assert report["lift_null"] == 1

    def test_the_text_reports_the_figures(self):
        report = lac.address_census(limit=12, jobs=1)
        lines = lac.census_text(report)
        assert any("declarations 12" in line for line in lines)
        assert any("tie size histogram" in line for line in lines)
        assert any("score identity holds: True" in line for line in lines)


class TestExactness:
    def test_no_float_site_on_the_path(self):
        assert exactness.module_float_sites(Path(lac.__file__)) == {}
