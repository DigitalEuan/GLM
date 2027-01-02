"""The common result model on the remaining command-line modes, pinned.

*Created 1 January 2027 (Phase 566: implementation of
EVIDENCE_CLI_RESULT_STUDY, declared before this module existed).*
"""

from __future__ import annotations

import io
import json
from functools import lru_cache
from pathlib import Path

from glm_universal.reasoning import exactness
from glm_universal.runtime import evidence_cli as E
from glm_universal.runtime import evidence_cli_result as R


@lru_cache(maxsize=1)
def _report():
    return R.evidence_cli_result_report()


def _run(argv):
    import GLM
    out = io.StringIO()
    code = GLM.main(list(argv), out=out)
    return code, out.getvalue()


def test_cli_result_reading_on_python_and_refusal():
    code, text = _run(["--python", "2 + 2", "--result"])
    assert code == 0
    rows = json.loads(text)
    assert len(rows) == 1
    assert all(key in rows[0] for key in R.ALL_KEYS)
    assert rows[0]["status"] == "answered"
    assert rows[0]["surface"] == "python"
    assert rows[0]["answer"] == "4"

    code, plain = _run(["--python", "2 + 2"])
    assert code == 0
    assert "Result: 4." in plain
    assert not plain.lstrip().startswith("[")

    code, text = _run(["--converse", "why?", "--result"])
    row = json.loads(text)[0]
    assert code == 1
    assert row["status"] == "refused"
    assert "no-antecedent" in row["refusal"]
    assert row["boundary"] == "refused" and row["replayed"] is None


def test_report_measures_declared_reading():
    report = _report()
    assert report["preregistration"]["preregistration_commit"] == "63fa28f1"
    assert report["marks"] == {
        "C1": True, "C2": True, "C3": True, "C4": True}
    coverage = report["coverage"]
    assert set(coverage) == {"ask", "converse", "steps", "python", "reverse"}
    assert {mode: (data["cases"], data["rows"], data["inputs"])
            for mode, data in coverage.items()} == {
        "ask": (4, 4, 4), "converse": (2, 3, 3), "steps": (2, 2, 2),
        "python": (2, 2, 2), "reverse": (2, 2, 2)}
    assert all(data["keys_ok"] and data["rows_present"]
               for data in coverage.values())
    for case in report["cases"]:
        assert all(case["checks"].values()), case["name"]
    refused = [case for case in report["cases"]
               if case["result_code"] == 1]
    assert len(refused) == 5
    for case in refused:
        assert case["checks"]["refusal_ok"] is True
        assert case["rows"][0]["refusal"]
    assert report["q_result"] == {
        "code": 0, "row_count": 1, "equal": True, "keys_ok": True}
    assert report["exactness"]["passed"] is True
    assert report["scope"] == {
        "cold_report": True, "answer_path_changed": False,
        "default_output_changed": False, "stored_measurement_edited": False,
        "evaluation_case_edited": False, "held_check_run": False,
        "stored_retake_run": False, "lean_verification_claim": False}


def test_exactness_instrument_is_clean_on_new_modules():
    for module in (E, R):
        path = Path(module.__file__).resolve()
        assert exactness.module_float_sites(path) == {}
        assert exactness.module_certain_float_divisions(path) == ()
    report = R.exactness_report()
    assert report["passed"] is True
    assert all(not sites for sites in report["float_sites"].values())
    assert all(not values for values in
               report["certain_float_divisions"].values())
