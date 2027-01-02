"""Tests for the read-only Lorentzian query surface (T21).

Created 30 December 2026 (the follow-up from the ``lorentzian-rest``
brainstorm recorded in ``WORK.yaml``).  No rule and no stored measurement
changes; these tests pin the address tie certificate and deep-hole type
figures the query reports, its refusals and its command line.
"""

from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from pathlib import Path

from glm_universal.reasoning import exactness
from glm_universal.reasoning import lorentzian_query as lq


class TestAddressQuery:
    def test_a_tied_address_reports_the_certificate(self):
        ok, text, figures = lq.query("address GLM.Address.Conflates")
        assert ok is True
        assert figures["kind"] == "address"
        assert figures["address"] == "GLM.Address.Conflates"
        assert figures["status"] == "tied"
        assert figures["size"] == 2
        assert figures["listed"] is True
        assert figures["distance2_raw"] == Fraction(12)
        assert figures["distance2"] == Fraction(3, 2)
        assert figures["score"] == Fraction(1, 4)
        assert figures["equal_scores"] is True
        assert figures["score_matches_distance"] is True
        assert figures["roots_norm_two"] is True
        assert figures["lift_null"] is True
        assert len(figures["candidates"]) == 2
        assert "tied between 2" in text
        assert "1/4" in text

    def test_a_unique_address_is_not_a_tie(self):
        ok, text, figures = lq.query("address GLM.Address.InLeech")
        assert ok is True
        assert figures["status"] == "unique"
        assert figures["size"] == 1
        assert figures["distance2_raw"] == Fraction(10)
        assert figures["distance2"] == Fraction(5, 4)
        assert figures["score"] == Fraction(3, 8)
        assert figures["lift_null"] is True
        assert "unique nearest Leech point" in text

    def test_a_class_above_the_cap_is_not_truncated(self):
        figures = lq.address_query("GLM.Address.address_congr", cap=4)
        assert figures["status"] == "tied"
        assert figures["listed"] is False
        assert figures["size"] == 16
        assert figures["candidates"] is None


class TestTypeQuery:
    def test_type_query_reports_the_evidence_figures(self):
        expected = {
            "A_24": (1, 25, 25, 25, 600),
            "A_1^24": (24, 2, 48, 48, 48),
            "D_4^6": (6, 6, 30, 36, 144),
            "A_17 E_7": (2, 18, 26, 36, 432),
        }
        for name, (k, h, vertices, W, roots) in expected.items():
            ok, text, figures = lq.query(f"type {name}")
            assert ok is True
            assert figures["kind"] == "type"
            assert figures["type"] == name
            assert figures["component_count"] == k
            assert figures["coxeter_number"] == h
            assert figures["vertices"] == vertices
            assert figures["roots"] == roots
            assert figures["rank"] == 24
            assert figures["mark_sum_per_component"] == h
            assert figures["weight"] == Fraction(W)
            assert figures["dispersion"] == Fraction(2 * W)
            assert figures["norm"] == Fraction(-2 * W * W)
            assert figures["covering_radius2"] == Fraction(2)
            assert name in text
        ok, text, figures = lq.query("deep-hole A_24")
        assert ok is True
        assert figures["type"] == "A_24"
        assert "weight W = 25" in text


class TestRefusalsAndCommandLine:
    def test_malformed_and_unknown_queries_are_refused(self):
        for text in ("", "nonsense", "address", "type",
                     "address GLM.NotAnAddress"):
            ok, message, figures = lq.query(text)
            assert ok is False
            assert message
            assert figures == {}
        ok, message, figures = lq.query("type (empty)")
        assert ok is False
        assert "deep-hole" in message
        assert figures == {}

    def test_the_command_line_prints_and_sets_the_exit_code(self):
        good = StringIO()
        with redirect_stdout(good):
            code = lq.main(["address", "GLM.Address.Conflates"])
        assert code == 0
        assert "tied between 2" in good.getvalue()
        bad = StringIO()
        with redirect_stdout(bad):
            code = lq.main(["type", "(empty)"])
        assert code == 1
        assert "deep-hole" in bad.getvalue()


class TestExactness:
    def test_no_float_site_on_the_path(self):
        assert exactness.module_float_sites(Path(lq.__file__)) == {}
