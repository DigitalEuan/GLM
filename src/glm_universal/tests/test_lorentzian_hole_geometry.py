"""Tests for the Lorentzian lift on the actual geometry of the 23 deep-hole
types (T20).

Created 30 December 2026 (the follow-up from the ``lorentzian-rest``
brainstorm recorded in ``WORK.yaml``).  No rule and no stored measurement
changes; these tests pin the stored reference geometry and the lift and
evidence checks on it for all 22 other deep-hole types and A_1^24.
"""

from fractions import Fraction
from pathlib import Path

from glm_universal.reasoning import exactness
from glm_universal.reasoning import lorentzian_hole_geometry as lg
from glm_universal.reasoning import lorentzian_holes as lh


class TestStoredGeometry:
    def test_three_stored_sources_cover_all_23_types(self):
        geometry = lg.stored_geometry()
        assert set(geometry) == set(lh.DEEP_HOLE_TYPES)
        assert len(geometry) == 23
        assert geometry["D_24"]["source"] == "deep_hole_classifier"
        assert geometry["A_24"]["source"] == "hole_census"
        assert geometry["A_17 E_7"]["source"] == "patience_census"
        for name, record in geometry.items():
            assert record["type"] == name
            assert len(record["center"]) == 24
            assert len(record["vertices"]) >= 25
            assert all(len(v) == 24 for v in record["vertices"])

    def test_a_rootless_or_unknown_name_is_refused(self):
        for name in (lh.niemeier.LEECH_ROOT_SYSTEM, "not a deep-hole type"):
            try:
                lg.stored_geometry(name)
            except ValueError as exc:
                assert "deep-hole" in str(exc)
            else:                                  # pragma: no cover
                raise AssertionError("a non-deep-hole type was accepted")


class TestActualGeometry:
    def test_every_type_holds_and_matches_the_catalogue(self):
        report = lg.geometry_report()
        assert report["types"] == 23
        assert report["other_types"] == 22
        assert report["all_hold"] is True
        assert report["other_types_hold"] is True
        assert report["source_counts"] == {
            "deep_hole_classifier": 10,
            "hole_census": 10,
            "patience_census": 3,
        }
        for row in report["rows"]:
            assert row["holds"] is True
            assert row["all_vertices_leech"] is True
            assert row["all_at_covering_radius"] is True
            assert row["raw_distances"] == (Fraction(16),)
            assert row["scores"] == (Fraction(0),)
            assert row["roots_norm_two"] is True
            assert row["lift_null"] is True
            assert row["consensus_is_centre"] is True
            assert row["marks_sum_to_coxeter"] is True
            assert row["matches_catalogue_figures"] is True
            assert row["certified_complete"] is True
            assert row["diagram_type_matches"] is True

    def test_named_types_show_actual_figures(self):
        expected = {
            "A_1^24": ("deep_hole_classifier", 24, 2, 48, 48, 96, -4608),
            "A_2^12": ("deep_hole_classifier", 12, 3, 36, 36, 72, -2592),
            "D_24": ("deep_hole_classifier", 1, 46, 25, 46, 92, -4232),
            "A_24": ("hole_census", 1, 25, 25, 25, 50, -1250),
            "A_17 E_7": ("patience_census", 2, 18, 26, 36, 72, -2592),
            "D_4^6": ("patience_census", 6, 6, 30, 36, 72, -2592),
        }
        for name, (source, k, h, vertices, W, D, norm) in expected.items():
            got = lg.geometry_evidence(name)
            assert got["source"] == source
            assert got["component_count"] == k
            assert got["coxeter_number"] == h
            assert got["vertex_count"] == vertices
            assert got["weight"] == Fraction(W)
            assert got["dispersion"] == Fraction(D)
            assert got["norm"] == Fraction(norm)
            assert got["catalogue_weight"] == Fraction(W)
            assert got["catalogue_dispersion"] == Fraction(D)
            assert got["catalogue_norm"] == Fraction(norm)
            assert got["holds"] is True


class TestExactness:
    def test_no_float_site_on_the_path(self):
        assert exactness.module_float_sites(Path(lg.__file__)) == {}
