"""Tests for the Phase 598 TAX-to-medium rule and material-data record
(TAX_MEDIUM_ASSIGNMENT_STUDY, marks M1-M5).

*Created 1 January 2027 (Phase 598).*
"""

from fractions import Fraction
from pathlib import Path

from glm_universal.reasoning import exactness
from glm_universal.reasoning import tax_medium as tm


def test_rule_table_and_assignments():
    assert len(tm.MAIN_GROUP_VALENCE) == 44
    assert len(tm.OTHER_ELEMENTS) == 74
    assert tm.CODEWORD_WEIGHT_SET == {8, 12, 16, 24}
    assert tm.valence_count("H2O") == 8
    assert tm.valence_count("O2") == 12
    assert tm.valence_count("CO2") == 16
    assert tm.valence_count("SO3") == 24
    h2o = tm.medium_assignment("H2O")
    assert h2o["status"] == "assigned" and h2o["weight"] == 8
    assert h2o["tax"] == 8 * tm.Q
    assert h2o["predicted_index"] == 1
    assert tm.medium_assignment("O2")["weight"] == 12
    assert tm.medium_assignment("CO2")["weight"] == 16
    so3 = tm.medium_assignment("SO3")
    assert so3["weight"] == 24 and so3["predicted_index"] == tm.CEILING


def test_refusals_by_name():
    for formula in ("N2", "C"):
        got = tm.medium_assignment(formula)
        assert got["status"] == "refused"
        assert got["answer"] is None
        assert got["reason"] == "no_codeword_weight"
    for formula, reason in (
            ("CH4X", "unknown_element"),
            ("N2+O2", "no_formula_unit"),
            ("", "no_formula_unit"),
            ("Fe2O3", "no_valence_rule"),
            ("Co", "no_valence_rule"),
            ("Xx", "unknown_element"),
            ("H2O)", "bad_formula"),
            ("H0", "bad_formula")):
        got = tm.medium_assignment(formula)
        assert got["status"] == "refused", formula
        assert got["reason"] == reason, (formula, got)
    circ = tm.medium_assignment("H2O", measured_index=Fraction(1333, 1000))
    assert circ["status"] == "refused"
    assert circ["reason"] == "circular_assignment"
    assert circ["answer"] is None


def test_record_validation_and_refusals():
    t1 = tm._probe_record("A-T1")
    assert tm.validate_record(t1)["status"] == "valid"
    af2 = tm._probe_record("A-F2")
    assert "valence" not in af2
    checked = tm.validate_record(af2)
    assert checked["status"] == "valid"
    assert "valence" not in checked["required_fields"]
    missing = dict(t1)
    missing.pop("phase")
    assert tm.validate_record(missing)["reason"] == "material_data_missing"
    index_key = dict(t1, measured_index=Fraction(1333, 1000))
    assert tm.validate_record(index_key)["reason"] == "circular_assignment"
    index_field = dict(t1, refractive_index=Fraction(1333, 1000))
    assert tm.validate_record(index_field)["reason"] == "circular_assignment"
    float_record = dict(t1, uncertainty=0.001)
    assert tm.validate_record(float_record)["reason"] == "float_not_allowed"
    wide = dict(t1, uncertainty=Fraction(1, 100))
    assert tm.validate_record(wide)["reason"] == "uncertainty_too_wide"
    assert tm.validate_record(dict(t1, uncertainty=Fraction(0)))["reason"] == "uncertainty_too_wide"
    bad_line = dict(t1, fail_line="n_meas > 2")
    assert tm.validate_record(bad_line)["reason"] == "fail_line_mismatch"
    bad_decl = dict(t1, non_circularity=False)
    assert tm.validate_record(bad_decl)["reason"] == "circular_assignment"
    bad_valence = dict(t1, valence=12)
    assert tm.validate_record(bad_valence)["reason"] == "valence_mismatch"
    bad_method = dict(t1, method="A-F1")
    assert tm.validate_record(bad_method)["reason"] == "unknown_method"
    extra = dict(t1, extra_field="x")
    assert tm.validate_record(extra)["reason"] == "unknown_field"
    a19 = dict(t1, medium_formula="N2", valence=10)
    assert tm.validate_record(a19)["reason"] == "no_codeword_weight"


def test_prediction_from_record_no_measurement():
    t1 = tm._probe_record("A-T1")
    pred = tm.prediction_for_record(t1)
    assert pred["status"] == "predicted"
    assert pred["method"] == "A-T1"
    assert pred["predicted_index"] == 1
    assert pred["fail_line"] == tm.INDEX_FAIL_LINE
    assert pred["measured"] is False
    af2 = tm._probe_record("A-F2")
    pred_ceiling = tm.prediction_for_record(af2)
    assert pred_ceiling["status"] == "predicted"
    assert pred_ceiling["method"] == "A-F2"
    assert pred_ceiling["ceiling"] == tm.CEILING
    assert pred_ceiling["measured"] is False
    refused = dict(t1)
    refused.pop("probe")
    got = tm.prediction_for_record(refused)
    assert got["status"] == "refused"
    assert got["reason"] == "material_data_missing"
    assert got["answer"] is None


def test_report_marks_and_exactness():
    report = tm.medium_report()
    assert all(report["marks"].values())
    assert report["wrong"] == 0
    assert report["exactness"]["passed"] is True
    assert report["records_filled"] == 0
    assert report["readings_run"] == 0
    assert report["cases"]["R2"]["index"] == "1.057479"
    assert report["cases"]["R3"]["index"] == "1.114959"
    assert report["cases"]["R4"]["index"] == "1.229919"
    path = Path(tm.__file__).resolve()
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
