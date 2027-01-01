"""Report for the evidence kind read from the computation (EVIDENCE_KIND_STUDY).

This module measures exactly what ``studies/EVIDENCE_KIND_STUDY.md`` declares:
for 33 fixed cases (the first case of each of the 32 evaluation kinds and
``address of golay``), the primary evidence kind of answered planner and
grammar results read from the computation that ran, compared against the
query-kind baseline.  It is cold: no answering path calls it.

*Created 1 January 2027 (Phase 569: implementation of EVIDENCE_KIND_STUDY,
declared before this module existed; committed as 1b967648).*
"""

from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Mapping, Optional, Sequence

from ..reasoning import exactness as _exactness
from . import evidence as _evm
from .router import route as _route
from .session import GeometricSession as _GeometricSession

__all__ = [
    "CASES", "ALL_KEYS", "measure_cases", "coverage_report",
    "baseline_moves", "model_check", "exactness_report", "scope_report",
    "marks", "evidence_kind_report",
]

#: Every key a result row carries: the eleven fields plus the five auxiliary.
ALL_KEYS = tuple(sorted(
    set(_evm.FIELDS)
    | {"question", "status", "surface", "kind", "theorems_declared"}))

#: The declared cases of the study, fixed before this report ran.
CASES: Sequence[Dict[str, str]] = (
    {"name": "analogy-alkali", "question": "Li : Na :: Be : ?",
     "kind": "analogy", "evidence": "register", "source": "template:analogy_model"},
    {"name": "angle-carbon-oxygen", "question": "angle carbon oxygen",
     "kind": "angle", "evidence": "lattice", "source": "template:angle"},
    {"name": "carrier-clean", "question": "carrier 0x8ad5a3",
     "kind": "carrier", "evidence": "register", "source": "template:carrier"},
    {"name": "cluster-cno", "question": "cluster C, N, O into 2",
     "kind": "cluster", "evidence": "lattice", "source": "template:cluster"},
    {"name": "coherence-carbon", "question": "coherence carbon",
     "kind": "coherence", "evidence": "lattice", "source": "template:coherence"},
    {"name": "comparative-cold-star-hotter-than-hot-tea",
     "question": "is cold in stellar_surface hotter than hot in tea",
     "kind": "comparative", "evidence": "register",
     "source": "template:comparative"},
    {"name": "compare-pi-355", "question": "is pi less than 355/113",
     "kind": "compare", "evidence": "computation", "source": "template:compare"},
    {"name": "corpus-define", "question": "corpus define golay code",
     "kind": "corpus", "evidence": "corpus", "source": "template:corpus"},
    {"name": "derive-span-ratio-tea", "question": "derive span_ratio of tea",
     "kind": "derive", "evidence": "computation", "source": "template:derive"},
    {"name": "describe-carbon", "question": "describe carbon",
     "kind": "describe", "evidence": "register", "source": "faculty:table"},
    {"name": "dynamics-regime-above",
     "question": "is the gradient descent with eta = 2.5 and a = 1 "
                 "convergent, divergent or marginal?",
     "kind": "dynamics", "evidence": "computation", "source": "fallback"},
    {"name": "extremum-heaviest", "question": "largest atomic_weight_u in element",
     "kind": "extremum", "evidence": "register", "source": "template:extremum"},
    {"name": "field-atomic-weight-carbon",
     "question": "field atomic_weight_u of carbon",
     "kind": "field", "evidence": "register", "source": "template:field"},
    {"name": "hole-walk", "question": "hole walk 1",
     "kind": "hole", "evidence": "lattice", "source": "template:hole"},
    {"name": "locate-clean", "question": "locate C",
     "kind": "locate", "evidence": "lattice", "source": "template:locate"},
    {"name": "meaning-water", "question": "meaning of water",
     "kind": "meaning", "evidence": "register", "source": "template:meaning"},
    {"name": "measure-hot-tea", "question": "measure hot in tea",
     "kind": "measure", "evidence": "register", "source": "template:measure"},
    {"name": "nearest-molecule", "question": "nearest to H2O",
     "kind": "nearest", "evidence": "lattice", "source": "template:nearest"},
    {"name": "ordering-abstractness",
     "question": "order abstract_concrete of energy and water",
     "kind": "ordering", "evidence": "register", "source": "template:ordering"},
    {"name": "pi-groups-force",
     "question": "pi groups force, mass, acceleration, length, time",
     "kind": "pi_groups", "evidence": "computation",
     "source": "template:pi_groups"},
    {"name": "product-sakuma", "question": "sakuma product",
     "kind": "product", "evidence": "register", "source": "template:product"},
    {"name": "project-carbon-oxygen", "question": "project carbon oxygen",
     "kind": "project", "evidence": "lattice", "source": "template:project"},
    {"name": "real-sqrt2", "question": "approximate sqrt(2) to 20 places",
     "kind": "real", "evidence": "computation", "source": "template:real"},
    {"name": "report-relations", "question": "report relations",
     "kind": "report", "evidence": "self-report",
     "source": "template:report_relations"},
    {"name": "sequence-fibonacci",
     "question": "what sequence is 1, 1, 2, 3, 5, 8",
     "kind": "sequence", "evidence": "computation",
     "source": "template:sequence"},
    {"name": "spatial-oxygen", "question": "mog grid of oxygen",
     "kind": "spatial", "evidence": "lattice", "source": "template:spatial"},
    {"name": "study-card", "question": "study LEECH_SHELLS_STUDY",
     "kind": "study", "evidence": "corpus", "source": "template:study"},
    {"name": "task-grid", "question": "task grid",
     "kind": "task", "evidence": "computation", "source": "template:task_grid"},
    {"name": "tool-leech-norm-12",
     "question": "the number of vectors of norm 12 in the leech lattice",
     "kind": "tool", "evidence": "tool", "source": "surface:toolbox"},
    {"name": "trilinear-triple", "question": "trilinear 127 432 463",
     "kind": "trilinear", "evidence": "lattice", "source": "template:trilinear"},
    {"name": "unknown-nonsense",
     "question": "please compute the square root of a banana",
     "kind": "unknown", "evidence": "computation",
     "source": "refused-query-kind"},
    {"name": "verify-newton", "question": "verify force = mass * acceleration",
     "kind": "verify", "evidence": "computation", "source": "template:verify"},
    {"name": "address-golay", "question": "address of golay",
     "kind": "describe", "evidence": "lattice",
     "source": "payload:lattice_projection"},
)

_ANSWERED_PLANNER = ("planner", "grammar")


def _planned(result: _evm.Result) -> bool:
    return result.surface in _ANSWERED_PLANNER and result.answered


def _source(solution: object, result: _evm.Result) -> str:
    """The declared rule that read the primary evidence kind."""
    if result.surface not in _ANSWERED_PLANNER or solution is None:
        return f"surface:{result.surface}"
    if not result.answered:
        return "refused-query-kind"
    payload = getattr(solution, "payload", None) or {}
    if isinstance(payload, Mapping) and payload.get("lattice_projection"):
        return "payload:lattice_projection"
    spec = getattr(solution, "script_spec", None) or {}
    template = spec.get("template") if isinstance(spec, Mapping) else None
    if isinstance(template, str) and template:
        if (template in _evm._KIND_TO_EVIDENCE
                or template.split("_", 1)[0] in _evm._KIND_TO_EVIDENCE):
            return "template:" + template
    expected = getattr(solution, "expected", None) or {}
    faculty = expected.get("faculty") if isinstance(expected, Mapping) else None
    if isinstance(faculty, str) and faculty in _evm._FACULTY_EVIDENCE:
        return "faculty:" + faculty
    return "fallback"


def _baseline_row(result: _evm.Result, solution: object) -> Dict[str, object]:
    """The same row with the old query-kind primary evidence."""
    row = result.as_dict()
    if result.surface in _ANSWERED_PLANNER and solution is not None:
        old_primary = _evm._evidence_for_kind(result.kind)
        row["evidence"] = list(
            _evm._evidence_tuple(old_primary, solution, result.history))
    else:
        row["evidence"] = list(result.evidence)
    return row


def measure_cases() -> List[Dict[str, object]]:
    """Run every declared case through the real router and result model."""
    measured: List[Dict[str, object]] = []
    for spec in CASES:
        session = _GeometricSession()
        routed = _route(session, spec["question"])
        result = _evm.from_routed(spec["question"], routed)
        solution = getattr(routed, "solution", None)
        row = result.as_dict()
        baseline = _baseline_row(result, solution)
        moved = [key for key in sorted(row) if row[key] != baseline.get(key)]
        source = _source(solution, result)
        primary = result.evidence[0] if result.evidence else ""
        checks = {
            "keys_ok": all(key in row for key in ALL_KEYS),
            "evidence_expected": bool(result.evidence)
            and primary == spec["evidence"],
            "source_expected": source == spec["source"],
            "baseline_fields_ok": all(key == "evidence" for key in moved),
        }
        measured.append({
            "name": spec["name"],
            "question": spec["question"],
            "case_kind": spec["kind"],
            "kind": result.kind,
            "surface": result.surface,
            "status": result.status,
            "evidence": list(result.evidence),
            "primary": primary,
            "source": source,
            "expected_evidence": spec["evidence"],
            "expected_source": spec["source"],
            "baseline_evidence": list(baseline["evidence"]),
            "fields_moved": moved,
            "boundary": result.boundary,
            "replayed": result.replayed,
            "checks": checks,
        })
    return measured


def coverage_report(cases: Sequence[Dict[str, object]]
                    ) -> Dict[str, object]:
    """Coverage of the declared cases: planner rows, refusals, toolbox."""
    answered = [case for case in cases
                if case["surface"] in _ANSWERED_PLANNER
                and case["status"] in ("answered", "open")]
    refused = [case for case in cases if case["status"] == "refused"]
    toolbox = [case for case in cases if case["surface"] == "toolbox"]
    return {
        "total": len(cases),
        "answered_planner": len(answered),
        "refused_rows": len(refused),
        "toolbox_rows": len(toolbox),
        "keys_ok": all(bool(case["checks"]["keys_ok"]) for case in cases),
        "evidence_nonempty": all(bool(case["evidence"]) for case in cases),
        "sources_ok": all(bool(case["checks"]["source_expected"])
                          for case in cases),
    }


def baseline_moves(cases: Sequence[Dict[str, object]]
                   ) -> List[Dict[str, object]]:
    """Cases whose row differs from the query-kind baseline."""
    return [{
        "name": case["name"],
        "from": case["baseline_evidence"],
        "to": case["evidence"],
        "fields_moved": case["fields_moved"],
    } for case in cases if case["fields_moved"]]


def model_check() -> Dict[str, object]:
    """The existing result-model check: trilinear column 3 replays."""
    session = _GeometricSession()
    solution = session.ask("trilinear 127 432 463")
    result = _evm.from_solution("trilinear 127 432 463", solution,
                                replay=True)
    row = result.as_dict()
    fields_ok = (len(_evm.FIELDS) == 11
                 and all(name in row for name in _evm.FIELDS))
    return {
        "fields_ok": fields_ok,
        "replayed": result.replayed,
        "boundary": result.boundary,
        "evidence": list(result.evidence),
        "passed": (fields_ok and result.replayed is True
                   and result.boundary == "certified"
                   and result.evidence[:1] == ("lattice",)),
    }


def exactness_report() -> Dict[str, object]:
    """Float-site scan for the changed adapter and the new report."""
    from . import evidence_kind

    paths = {
        "runtime/evidence.py": _evm.__file__,
        "runtime/evidence_kind.py": evidence_kind.__file__,
    }
    float_sites: Dict[str, Dict[str, object]] = {}
    divisions: Dict[str, List[object]] = {}
    for name, path in paths.items():
        resolved = Path(path).resolve()
        float_sites[name] = _exactness.module_float_sites(resolved)
        divisions[name] = list(
            _exactness.module_certain_float_divisions(resolved))
    passed = (all(not sites for sites in float_sites.values())
              and all(not values for values in divisions.values()))
    return {
        "passed": passed,
        "float_sites": float_sites,
        "certain_float_divisions": divisions,
    }


def scope_report() -> Dict[str, object]:
    """Declared scope flags of the round."""
    return {
        "cold_report": True,
        "answer_changed": False,
        "default_output_changed": False,
        "stored_measurement_edited": False,
        "evaluation_case_edited": False,
        "held_check_run": False,
        "stored_retake_run": False,
        "lean_verification_claim": False,
    }


def marks(report: Dict[str, object]) -> Dict[str, bool]:
    """Compute marks E1-E4 from the measured report."""
    cases = report["cases"]
    coverage = report["coverage"]
    moves = report["baseline_moves"]
    controls = report["controls"]
    model = report["model_check"]
    exactness = report["exactness"]
    scope = report["scope"]

    answered = [case for case in cases
                if case["surface"] in _ANSWERED_PLANNER
                and case["status"] in ("answered", "open")]
    e1 = (
        int(coverage["total"]) == 33
        and int(coverage["answered_planner"]) == 31
        and int(coverage["refused_rows"]) == 1
        and int(coverage["toolbox_rows"]) == 1
        and bool(coverage["keys_ok"])
        and bool(coverage["evidence_nonempty"])
        and bool(coverage["sources_ok"])
        and all(bool(case["checks"]["evidence_expected"])
                for case in answered)
    )
    e2 = (
        all(bool(case["checks"]["evidence_expected"])
            and bool(case["checks"]["source_expected"])
            for case in answered)
        and int(report["agreement_count"]) == 30
        and len(moves) == 1
        and moves[0]["name"] == "address-golay"
        and moves[0]["from"] == ["register"]
        and moves[0]["to"] == ["lattice"]
        and moves[0]["fields_moved"] == ["evidence"]
    )
    e3 = (
        controls["refused"]["status"] == "refused"
        and controls["refused"]["evidence"] == ["computation"]
        and controls["refused"]["boundary"] == "refused"
        and controls["refused"]["replayed"] is None
        and controls["faculty"]["evidence"][:1] == ["register"]
        and controls["faculty"]["source"] == "faculty:table"
    )
    e4 = (
        report["baseline_fields_moved"] == ["evidence"]
        and all(bool(case["checks"]["baseline_fields_ok"]) for case in cases)
        and bool(model["passed"])
        and bool(exactness["passed"])
        and bool(scope["cold_report"])
        and not any(bool(scope[key]) for key in (
            "answer_changed", "default_output_changed",
            "stored_measurement_edited", "evaluation_case_edited",
            "held_check_run", "stored_retake_run",
            "lean_verification_claim"))
    )
    return {"E1": e1, "E2": e2, "E3": e3, "E4": e4}


def evidence_kind_report() -> Dict[str, object]:
    """Full report: cases, coverage, baseline moves, controls and E1-E4."""
    cases = measure_cases()
    coverage = coverage_report(cases)
    moves = baseline_moves(cases)
    answered = [case for case in cases
                if case["surface"] in _ANSWERED_PLANNER
                and case["status"] in ("answered", "open")]
    agreement = sum(1 for case in answered
                    if case["primary"]
                    == (case["baseline_evidence"][0]
                        if case["baseline_evidence"] else ""))
    by_name = {case["name"]: case for case in cases}

    def _control(name: str) -> Dict[str, object]:
        case = by_name[name]
        return {
            "name": name,
            "status": case["status"],
            "evidence": case["evidence"],
            "source": case["source"],
            "boundary": case["boundary"],
            "replayed": case["replayed"],
        }

    report: Dict[str, object] = {
        "study": "EVIDENCE_KIND_STUDY",
        "preregistration": {
            "declared_before_code": True,
            "preregistration_commit": "1b967648",
            "note": "study manifest committed before the computation reading existed",
        },
        "all_keys": list(ALL_KEYS),
        "cases": cases,
        "coverage": coverage,
        "agreement_count": agreement,
        "baseline_moves": moves,
        "baseline_fields_moved": sorted({
            field for case in cases for field in case["fields_moved"]}),
        "controls": {
            "refused": _control("unknown-nonsense"),
            "faculty": _control("describe-carbon"),
            "disagreement": _control("address-golay"),
        },
        "model_check": model_check(),
        "exactness": exactness_report(),
        "scope": scope_report(),
    }
    report["marks"] = marks(report)
    return report
