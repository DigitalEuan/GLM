"""Tests for the Phase 599 first real material-data record and the
pre-registered A-T1 reading, and the Phase 600 taken reading result
(TAX_READING_STUDY, marks H1-H5 met, W1 missed).

*Created 1 January 2027 (Phase 599). Last altered 1 January 2027 (Phase 600:
the taken water reading fails the fixed prediction and mark W1 is missed).*
"""

from fractions import Fraction
from pathlib import Path

from glm_universal.data_objects.molecules import molecule_by_name
from glm_universal.data_objects.substance_points import (
    load_substance_point_register,
)
from glm_universal.reasoning import exactness
from glm_universal.reasoning import tax_medium as tm


def test_first_record_valid_and_independent():
    record = tm.FIRST_RECORD
    assert set(record) == set(tm.REQUIRED_FIELDS)
    assert len(record) == 10
    checked = tm.validate_record(record)
    assert checked["status"] == "valid"
    assert checked["method"] == "A-T1"
    assert record["medium_formula"] == "H2O"
    assert record["valence"] == 8
    assert record["phase"] == "liquid"
    assert record["conditions"] == {
        "temperature_K": Fraction(29315, 100),
        "pressure_kPa": Fraction(101325, 1000),
    }
    assert "589 nm" in record["probe"]
    assert record["method"] == "A-T1"
    assert record["uncertainty"] == Fraction(1, 1000)
    assert record["fail_line"] == tm.INDEX_FAIL_LINE
    assert record["non_circularity"] == tm.NON_CIRCULARITY
    assert molecule_by_name("water").formula == "H2O"
    boiling = load_substance_point_register()[0]
    assert boiling.key == "water" and boiling.formula == "H2O"
    assert boiling.boiling_point_K == Fraction(37315, 100)
    assert boiling.pressure_kPa == Fraction(101325, 1000)
    assert record["conditions"]["temperature_K"] < boiling.boiling_point_K
    assert not any("index" in key.lower() for key in record)


def test_prediction_is_exact_one():
    prediction = tm.prediction_for_record(tm.FIRST_RECORD)
    assert prediction["status"] == "predicted"
    assert prediction["method"] == "A-T1"
    assert prediction["formula"] == "H2O"
    assert prediction["weight"] == 8
    assert prediction["tax"] == 8 * tm.Q
    assert prediction["predicted_index"] == 1
    assert prediction["predicted_index"] == (24 + 8 * tm.Q) / tm.BUDGET
    assert prediction["fail_line"] == tm.INDEX_FAIL_LINE
    assert prediction["measured"] is False


def test_non_circular_refusals():
    for extra_key in ("measured_index", "refractive_index", "n_meas"):
        bad = dict(tm.FIRST_RECORD)
        bad[extra_key] = Fraction(1333, 1000)
        got = tm.validate_record(bad)
        assert got["status"] == "refused"
        assert got["reason"] == "circular_assignment"
    circ = tm.medium_assignment("H2O", measured_index=Fraction(1333, 1000))
    assert circ["status"] == "refused"
    assert circ["reason"] == "circular_assignment"
    missing = dict(tm.FIRST_RECORD)
    missing.pop("conditions")
    assert tm.validate_record(missing)["reason"] == "material_data_missing"
    float_record = dict(tm.FIRST_RECORD,
                        conditions={"temperature_K": 293.15})
    assert tm.validate_record(float_record)["reason"] == "float_not_allowed"
    bad_line = dict(tm.FIRST_RECORD, fail_line="n_meas > 2")
    assert tm.validate_record(bad_line)["reason"] == "fail_line_mismatch"
    wide = dict(tm.FIRST_RECORD, uncertainty=Fraction(1, 100))
    assert tm.validate_record(wide)["reason"] == "uncertainty_too_wide"


def test_reading_not_run():
    report = tm.first_reading_report()
    assert report["reading_run"] is False
    assert report["readings_run"] == 0
    assert report["records_filled"] == 1
    assert report["measured_index"] is None
    assert report["prediction"]["measured"] is False
    assert all(report["marks"].values())
    assert report["wrong"] == 0
    assert report["exactness"]["passed"] is True
    assert report["cases"]["U4"]["measured"] is False
    assert report["cases"]["U5"]["reading_run"] is False


def test_report_cases_and_exactness():
    report = tm.first_reading_report()
    assert report["cases"]["U1"]["validation"] == "valid"
    assert report["cases"]["U1"]["fields"] == 10
    assert report["cases"]["U1"]["independent"] is True
    assert report["cases"]["U2"]["status"] == "predicted"
    assert report["cases"]["U2"]["weight"] == 8
    assert report["cases"]["U2"]["tax_is_8Q"] is True
    assert report["cases"]["U2"]["index"] == "1.000000"
    assert report["cases"]["U2"]["exact_one"] is True
    assert report["cases"]["U3"]["fail_line"] == tm.INDEX_FAIL_LINE
    assert report["cases"]["U3"]["limit"] == "1/1000"
    assert report["cases"]["U4"]["index_record"] == "circular_assignment"
    assert report["cases"]["U4"]["index_assignment"] == "circular_assignment"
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
    assert tm.medium_report()["wrong"] == 0


def test_reading_result_failed():
    result = tm.first_reading_result()
    reading = result["reading"]
    assert result["reading_run"] is True
    assert result["readings_run"] == 1
    assert result["measured_index"] == Fraction(26667, 20000)
    assert result["uncertainty"] == Fraction(3, 200000)
    assert result["day"] == "1 January 2027"
    assert "IAPWS R9-97" in result["source"]
    assert result["prediction"]["predicted_index"] == 1
    assert result["record"]["uncertainty"] == Fraction(1, 1000)
    assert reading["difference"] == Fraction(33335, 100000)
    assert reading["difference"] > Fraction(1, 200)
    assert reading["fails"] is True
    assert reading["inconclusive"] is False
    assert reading["exceeds_ceiling"] is True
    assert reading["measured"] > reading["ceiling"]
    assert result["outcome"] == "failed"
    assert result["marks"]["W1"] is False
    for mark in ("H1", "H2", "H3", "H4", "H5"):
        assert result["marks"][mark] is True
    assert result["wrong"] == 0
    assert result["exactness"]["passed"] is True

    def has_float(value):
        if isinstance(value, float):
            return True
        if isinstance(value, dict):
            return any(has_float(v) for v in value.values())
        if isinstance(value, (list, tuple)):
            return any(has_float(v) for v in value)
        return False

    assert has_float(result) is False
