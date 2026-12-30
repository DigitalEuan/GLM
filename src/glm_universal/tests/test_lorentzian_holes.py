"""Tests for the Lorentzian evidence space on address ties and deep-hole types
(T18).

Created 30 December 2026 (the last line left open by
``studies/LORENTZIAN_LIFT_STUDY.md`` section 7,
``studies/LORENTZIAN_EVIDENCE_STUDY.md`` section 8 and ``WORK.yaml`` item
``lorentzian-rest``).  No rule and no stored measurement changes; these tests
pin the tie certificate on Leech-level address ties and the evidence figures
for all 23 deep-hole types.
"""

from fractions import Fraction
from pathlib import Path

from glm_universal.reasoning import exactness
from glm_universal.reasoning import lean_address as la
from glm_universal.reasoning import lorentzian_holes as lh
from glm_universal.reasoning import lorentzian_lift as ll


def _feature_vector(name):
    table = la.feature_table()
    return tuple(Fraction(v * la.SCALE) for v in table[name])


class TestLeechLevelAddressTies:
    def test_a_tied_address_scores_all_nearest_points_equally(self):
        vector = _feature_vector("GLM.Address.Conflates")
        got = lh.address_tie_certificate(vector)
        assert got["status"] == "tied"
        assert got["listed"] is True
        assert got["size"] == 2
        assert len(got["candidates"]) == 2
        assert got["distance2_raw"] == Fraction(12)
        assert got["distance2"] == Fraction(3, 2)
        assert got["score"] == Fraction(1, 4)
        assert got["equal_scores"] is True
        assert got["score_matches_distance"] is True
        assert got["roots_norm_two"] is True
        assert got["lift_null"] is True
        assert set(got["scores"]) == {Fraction(1, 4)}

    def test_a_unique_address_is_not_a_tie(self):
        vector = _feature_vector("GLM.Address.InLeech")
        got = lh.address_tie_certificate(vector)
        assert got["status"] == "unique"
        assert got["size"] == 1
        assert got["listed"] is True
        assert len(got["candidates"]) == 1
        assert got["distance2"] == Fraction(5, 4)
        assert got["score"] == Fraction(1 - Fraction(5, 4) / 2)
        assert got["equal_scores"] is True
        assert got["score_matches_distance"] is True
        assert got["lift_null"] is True

    def test_a_class_above_the_cap_is_not_truncated(self):
        vector = _feature_vector("GLM.Address.address_congr")
        got = lh.address_tie_certificate(vector, cap=4)
        assert got["status"] == "tied"
        assert got["listed"] is False
        assert got["size"] == 16
        assert got["candidates"] is None
        assert got["scores"] is None
        assert got["lift_null"] is True
        assert got["distance2"] == Fraction(15, 8)

    def test_the_evidence_space_holds_on_an_address_tie_class(self):
        vector = _feature_vector("GLM.Address.Quantiser")
        cert = lh.address_tie_certificate(vector)
        assert cert["size"] == 4
        points = cert["candidates"]
        got = lh.address_evidence(points)
        assert got["decomposition_holds"] is True
        assert got["norm_equals_minus_wd"] is True
        assert got["weight"] == Fraction(4)
        assert got["dispersion"] >= 0
        assert got["norm"] == -got["weight"] * got["dispersion"]
        midpoint = tuple(
            Fraction(sum(p[i] for p in points), len(points))
            for i in range(24))
        assert got["consensus"] == midpoint


class TestDeepHoleEvidenceSpace:
    def test_the_golay_hole_fills_the_A1_24_evidence_space(self):
        mask = 15
        vertices = ll.hole_vertices(mask)
        assert len(vertices) == 48
        centre = tuple(Fraction(x) for x in ll.doubled(mask))
        got = lh.address_evidence(vertices)
        assert got["decomposition_holds"] is True
        assert got["norm_equals_minus_wd"] is True
        assert got["weight"] == Fraction(48)
        assert got["dispersion"] == Fraction(96)
        assert got["dispersion"] == 2 * got["weight"]
        assert got["consensus"] == centre
        assert got["norm"] == Fraction(-48 * 96)
        summary = lh.type_evidence(lh.GOLAY_TYPE)
        assert summary["vertices"] == 48
        assert summary["weight"] == Fraction(48)
        assert summary["dispersion"] == Fraction(96)

    def test_the_catalogue_names_23_types_and_22_other_types(self):
        assert len(lh.DEEP_HOLE_TYPES) == 23
        assert len(lh.OTHER_TYPES) == 22
        assert lh.GOLAY_TYPE == "A_1^24"
        assert lh.GOLAY_TYPE in lh.DEEP_HOLE_TYPES
        assert lh.GOLAY_TYPE not in lh.OTHER_TYPES
        assert set(lh.OTHER_TYPES) | {lh.GOLAY_TYPE} == set(lh.DEEP_HOLE_TYPES)
        assert set(lh.DEEP_HOLE_TYPES) == {
            name for name, _rank, _h in lh.niemeier.NIEMEIER_ROOT_SYSTEMS}

    def test_every_other_type_gives_the_evidence_figures(self):
        for name in lh.OTHER_TYPES:
            got = lh.type_evidence(name)
            k = got["component_count"]
            h = got["coxeter_number"]
            W = got["weight"]
            assert got["type"] == name
            assert got["rank"] == 24
            assert got["vertices"] == 24 + k
            assert got["roots"] == 24 * h
            assert got["mark_sum_per_component"] == h
            assert W == Fraction(k * h)
            assert got["dispersion"] == 2 * W
            assert got["norm"] == -W * got["dispersion"]
            assert got["covering_radius2"] == Fraction(2)

    def test_named_types_have_the_expected_derived_figures(self):
        expected = {
            "A_1^24": (24, 2, 48, 48, 96),
            "A_2^12": (12, 3, 36, 36, 72),
            "D_24": (1, 46, 25, 46, 92),
            "D_8^3": (3, 14, 27, 42, 84),
            "E_8^3": (3, 30, 27, 90, 180),
            "D_16 E_8": (2, 30, 26, 60, 120),
        }
        for name, (k, h, vertices, W, D) in expected.items():
            got = lh.type_evidence(name)
            assert got["component_count"] == k
            assert got["coxeter_number"] == h
            assert got["vertices"] == vertices
            assert got["weight"] == Fraction(W)
            assert got["dispersion"] == Fraction(D)
            assert got["norm"] == Fraction(-W * D)

    def test_a_rootless_or_unknown_name_is_refused(self):
        for name in (lh.niemeier.LEECH_ROOT_SYSTEM, "not a root system"):
            try:
                lh.type_evidence(name)
            except ValueError as exc:
                assert "deep-hole" in str(exc)
            else:                                  # pragma: no cover
                raise AssertionError("a non-deep-hole type was accepted")


class TestExactness:
    def test_no_float_site_on_the_path(self):
        assert exactness.module_float_sites(Path(lh.__file__)) == {}
