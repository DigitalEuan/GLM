"""Tests for the Phase 596 TAX index law (TAX_INDEX_LAW_STUDY, marks H1-H5).

*Created 1 January 2027 (Phase 596).*
"""

from fractions import Fraction
from pathlib import Path

from glm_universal.reasoning import exactness
from glm_universal.reasoning import tax_index as ti


def test_codeword_spectrum_and_vacuum():
    assert ti.BUDGET == 24 + 8 * ti.Q
    assert ti.CODEWORD_WEIGHTS == (8, 12, 16, 24)
    for w in ti.CODEWORD_WEIGHTS:
        assert ti.code_tax(w) == w * ti.Q
    assert ti.code_tax(8) == 8 * ti.Q
    assert ti.index_for_weight(8) == 1
    assert ti.index_of(8 * ti.Q) == 1


def test_law_values_increase_with_weight():
    n8 = ti.index_for_weight(8)
    n12 = ti.index_for_weight(12)
    n16 = ti.index_for_weight(16)
    n24 = ti.index_for_weight(24)
    assert ti.decimal_str(n12, 6) == "1.057479"
    assert ti.decimal_str(n16, 6) == "1.114959"
    assert n12 == (24 + 12 * ti.Q) / ti.BUDGET
    assert n16 == (24 + 16 * ti.Q) / ti.BUDGET
    assert n8 < n12 < n16 < n24


def test_ceiling_and_retired_integer_contrast():
    assert ti.ceiling() == ti.index_for_weight(24)
    assert ti.decimal_str(ti.ceiling(), 6) == "1.229919"
    assert ti.decimal_str(ti.retired_integer_ceiling(), 6) == "1.770080"
    assert ti.ceiling() < ti.retired_integer_ceiling() < 2


def test_refusals_of_weights_spectrum_and_material_reading():
    for w in (0, 4, 20):
        try:
            ti.code_tax(w)
        except ValueError as exc:
            assert "not a nonzero Golay codeword weight" in str(exc)
        else:
            raise AssertionError(f"weight {w} was not refused")
    try:
        ti.index_of(ti.Q, spectrum="integer")
    except ValueError as exc:
        assert "integer TAX is retired" in str(exc)
    else:
        raise AssertionError("the retired integer spectrum was not refused")
    try:
        ti.index_of(Fraction(8))
    except ValueError as exc:
        assert "not a codeword tax" in str(exc)
    else:
        raise AssertionError("a non-codeword tax was not refused")
    reading = ti.medium_reading("diamond")
    assert reading["status"] == "refused"
    assert reading["reason"] == "material_data_missing"
    assert reading["answer"] is None


def test_report_marks_and_exactness():
    report = ti.tax_index_report()
    assert all(report["marks"].values())
    assert report["wrong"] == 0
    assert report["exactness"]["passed"] is True
    assert report["cases"]["C4"]["index"] == "1.229919"
    assert report["cases"]["C4"]["retired_integer"] == "1.770080"
    path = Path(ti.__file__).resolve()
    assert exactness.module_float_sites(path) == {}
    assert not list(exactness.module_certain_float_divisions(path))
    def has_float(value):
        if isinstance(value, float):
            return True
        if isinstance(value, dict):
            return any(has_float(v) for v in value.values())
        if isinstance(value, (list, tuple)):
            return any(has_float(v) for v in value)
        return False
    assert has_float(report) is False
