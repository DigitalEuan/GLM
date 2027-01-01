"""The primary evidence kind read from the computation, pinned.

*Created 1 January 2027 (Phase 569: implementation of EVIDENCE_KIND_STUDY,
committed as 1b967648 before this module existed).  Last altered 1 January 2027
(Phase 570 review: the float scan loops over modules directly).*
"""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from types import SimpleNamespace

from glm_universal.reasoning import exactness
from glm_universal.runtime import evidence as evm
from glm_universal.runtime import evidence_kind as EK


@lru_cache(maxsize=1)
def _report():
    return EK.evidence_kind_report()


def _solution(kind, *, template=None, faculty=None, payload=None,
              answer="a", ok=True, certified=False):
    expected = {"faculty": faculty} if faculty else {}
    spec = {"template": template} if template else {}
    body = dict(payload or {})
    if certified:
        body["certified"] = True
    return SimpleNamespace(
        kind=kind, answer=answer, ok=ok, error=None, steps=[],
        expected=expected, script_spec=spec, payload=body)


def test_computation_reading_rule_and_fallbacks():
    # template exact and prefix lookup
    assert evm.from_solution(
        "q", _solution("verify", template="verify")).evidence == (
            "computation",)
    assert evm.from_solution(
        "q", _solution("report", template="report_relations")).evidence == (
            "self-report",)
    # plan faculty when no template exists
    assert evm.from_solution(
        "q", _solution("describe", faculty="table")).evidence == ("register",)
    assert evm.from_solution(
        "q", _solution("compute", faculty="derive")).evidence == (
            "computation",)
    # lattice projection product overrides a non-lattice query kind
    assert evm.from_solution(
        "q", _solution("describe", template="describe",
                       payload={"lattice_projection": {"ok": True}})
    ).evidence == ("lattice",)
    # query-kind fallback when no computation artifact exists
    assert evm.from_solution(
        "q", _solution("meaning")).evidence == ("register",)
    # secondary certificate evidence still follows the payload
    assert evm.from_solution(
        "q", _solution("nearest", template="nearest", certified=True)
    ).evidence == ("lattice", "certificate")
    # a refusal keeps the query-kind evidence
    refused = evm.from_solution(
        "q", _solution("describe", faculty="table", ok=False, answer="no"))
    assert refused.status == "refused"
    assert refused.evidence == ("register",)


def test_report_measures_declared_reading():
    report = _report()
    assert report["preregistration"]["preregistration_commit"] == "1b967648"
    assert report["marks"] == {
        "E1": True, "E2": True, "E3": True, "E4": True}
    coverage = report["coverage"]
    assert coverage == {
        "total": 33, "answered_planner": 31, "refused_rows": 1,
        "toolbox_rows": 1, "keys_ok": True, "evidence_nonempty": True,
        "sources_ok": True}
    for case in report["cases"]:
        assert all(case["checks"].values()), case["name"]
    assert report["agreement_count"] == 30
    assert report["baseline_moves"] == [{
        "name": "address-golay", "from": ["register"], "to": ["lattice"],
        "fields_moved": ["evidence"]}]
    assert report["baseline_fields_moved"] == ["evidence"]
    controls = report["controls"]
    assert controls["refused"]["status"] == "refused"
    assert controls["refused"]["evidence"] == ["computation"]
    assert controls["refused"]["boundary"] == "refused"
    assert controls["refused"]["replayed"] is None
    assert controls["faculty"]["evidence"][:1] == ["register"]
    assert controls["faculty"]["source"] == "faculty:table"
    assert controls["disagreement"]["evidence"][:1] == ["lattice"]
    assert controls["disagreement"]["source"] == "payload:lattice_projection"
    assert report["model_check"]["passed"] is True
    assert report["exactness"]["passed"] is True
    assert report["scope"] == {
        "cold_report": True, "answer_changed": False,
        "default_output_changed": False, "stored_measurement_edited": False,
        "evaluation_case_edited": False, "held_check_run": False,
        "stored_retake_run": False, "lean_verification_claim": False}


def test_exactness_instrument_is_clean_on_changed_path():
    for module in (evm, EK):
        path = Path(module.__file__).resolve()
        assert exactness.module_float_sites(path) == {}
        assert exactness.module_certain_float_divisions(path) == ()
    report = EK.exactness_report()
    assert report["passed"] is True
    assert all(not sites for sites in report["float_sites"].values())
    assert all(not values for values in
               report["certain_float_divisions"].values())
