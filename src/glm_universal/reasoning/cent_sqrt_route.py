"""``glm_universal.reasoning.cent_sqrt_route`` -- the cent compiler's ``sqrt``
route, a passing adapter unwired in the compile certificate.

*Created 21 December 2026* (Phase 420, `CENT_SQRT_ROUTE_STUDY.md`).

The supplied compiler settles ``sqrt`` as an operation contract: a nonnegative
rational input, a nonnegative rational or certified enclosure output, exact
interval reference ``sqrt_q``, tolerance ``1/10000``, and a declared target
interface at ``glm-reference`` with law ``root = exp((1/2) * log(x))``.  Its
direct transfer validation passes 3/3 fixed vectors through
``log-domain-sqrt`` with 9/9 checks.  Yet the compiled velocity certificate
marks the same ``sqrt`` stage as a gap and leaves the boundary before it
unresolved, because the compile transfer map has no stage interface or adapter
mapping for it.

This module records those facts read-only and compares ``scale`` and ``sqrt``
side by side on ``velocity = (2 * energy / mass)^(1/2)``:

* ``scale``: meaning settled in six compiler declarations; transfer refused as
  an unknown operation contract; derived exactly as ``scale(x, k) = mult(x, k)``;
* ``sqrt``: operation contract and passing direct adapter; compile stage and
  stage interface unwired;
* ``div``: already passes 3/3 fixed vectors at its compile stage.

The exact-boundary summary records all three stages with an exact rational
chain sample (``energy = 3/4``, ``mass = 3/8`` gives ``3/2 -> 4 -> 2``) and a
single handoff for future compiler wiring or the owner-side Lean build.

Every value on the report is an integer, a boolean, a string or ``None``; no
float is built on the path (D7).
"""
from __future__ import annotations

from fractions import Fraction
from functools import lru_cache
from math import isqrt
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from .. import cent_bridge
from . import cent_scale_route as scale_route
from .cent_certificate_gaps import item_snapshot as _shared_snapshot

__all__ = [
    "STUDY", "VELOCITY_FORMULA", "SCALE_RULE", "EXPECTED_SQRT_VECTORS",
    "EXPECTED_TOLERANCE", "HANDOFF_OWNER", "SqrtRouteRefusal",
    "item_snapshot", "report", "marks", "marks_report", "summary_lines",
    "topic_text",
]

STUDY = "CENT_SQRT_ROUTE_STUDY"
VELOCITY_FORMULA = "velocity = (2 * energy / mass)^(1/2)"
SCALE_RULE = "scale(x, k) = mult(x, k)"
EXPECTED_SQRT_VECTORS = ("sqrt-two", "sqrt-half", "sqrt-nine")
EXPECTED_TOLERANCE = Fraction(1, 10000)
HANDOFF_OWNER = ("scripts/rebuild_lean.sh",
                 "intake confirm-build cent_compiler_v12")
HANDOFF_SQRT_CANDIDATE = "sqrt-to-glm-reference-via-log-domain-sqrt"
HANDOFF_SQRT_ADAPTER = "cent_compiler/targets/glm.py:log_domain_sqrt"
EXPECTED_SAMPLE = (Fraction(3, 4), Fraction(3, 8),
                   Fraction(3, 2), Fraction(4), Fraction(2))
EXPECTED_ITEM = {
    "files": 343,
    "bytes": 4824833,
    "sha256": ("71094ca3ba14a000c317bfef30bcb64f"
               "564692c22f13f7b706c294690e3414d2"),
}
EXPECTED_STAGE_ORDER = ("scale", "div", "sqrt")
EXPECTED_STAGE_STATUSES = ("gap", "pass", "gap")
EXPECTED_BOUNDARIES = (
    (1, 2, "_scale1", "no declared stage interface for scale"),
    (2, 3, "_div2", "no declared stage interface for sqrt"),
)


class SqrtRouteRefusal(Exception):
    """The audit could not read a supplied payload or probe, and says why."""


def item_snapshot() -> Dict[str, object]:
    """The shared non-cache digest of the supplied item."""
    try:
        return _shared_snapshot()
    except Exception as exc:
        raise SqrtRouteRefusal(str(exc)) from exc


def _q(value: Any) -> Fraction:
    if isinstance(value, Fraction):
        return value
    if isinstance(value, bool) or not isinstance(value, (str, int)):
        raise SqrtRouteRefusal(f"not an exact rational value: {value!r}")
    return Fraction(value)


def _qt(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def _qpair(value: Mapping[str, Any]) -> Fraction:
    return Fraction(int(value["num"]), int(value["den"]))


def _exact_sqrt(value: Fraction) -> Optional[Fraction]:
    """Return the exact rational square root, or None when no rational root."""
    if value < 0:
        return None
    num_root = isqrt(value.numerator)
    den_root = isqrt(value.denominator)
    if num_root * num_root == value.numerator \
            and den_root * den_root == value.denominator:
        return Fraction(num_root, den_root)
    return None


def _contract_view(payload: Mapping[str, Any],
                   capabilities: Mapping[str, Any]) -> Dict[str, object]:
    operation = payload.get("operation") or {}
    signature = operation.get("signature") or {}
    inputs = signature.get("inputs") or {}
    outputs = signature.get("outputs") or {}
    reference = operation.get("reference") or {}
    tests = [row for row in (operation.get("tests") or [])
             if isinstance(row, Mapping)]
    test0 = tests[0] if tests else {}
    test_inputs = test0.get("inputs") or {}
    target = payload.get("target") or {}
    interface = target.get("interface") or {}
    declared_operations = [str(name) for name in (interface.get("operations") or [])]
    target_sqrt = (interface.get("interfaces") or {}).get("sqrt") or {}
    target_inputs = target_sqrt.get("inputs") or {}
    target_outputs = target_sqrt.get("outputs") or {}
    registry = (capabilities.get("contracts") or {}).get("sqrt") or {}
    view = {
        "operation": {
            "id": str(operation.get("id") or ""),
            "name": str(operation.get("name") or ""),
            "input_x": str(inputs.get("x") or ""),
            "output_root": str(outputs.get("root") or ""),
            "semantics": str(operation.get("semantics") or ""),
            "reference_kind": str(reference.get("kind") or ""),
            "reference_expression": str(reference.get("expression") or ""),
            "reference_path": str(reference.get("path") or ""),
            "tolerance": str(operation.get("tolerance") or ""),
            "test_id": str(test0.get("id") or ""),
            "test_input_x": str(test_inputs.get("x") or ""),
            "test_expected": str(test0.get("expected") or ""),
            "test_tolerance": str(test0.get("tolerance") or ""),
        },
        "target_interface": {
            "declares_sqrt": "sqrt" in declared_operations,
            "operations_count": len(declared_operations),
            "input_x": str(target_inputs.get("x") or ""),
            "input_precision": str(target_inputs.get("precision") or ""),
            "input_tolerance": str(target_inputs.get("tolerance") or ""),
            "output_root": str(target_outputs.get("root") or ""),
            "output_checker": str(target_outputs.get("checker") or ""),
            "output_passed": str(target_outputs.get("passed") or ""),
            "law": str(target_sqrt.get("law") or ""),
            "state": str(target_sqrt.get("state") or ""),
            "feedback": str(target_sqrt.get("feedback") or ""),
        },
        "registry": {
            "status": str(registry.get("status") or ""),
            "kind": str(registry.get("kind") or ""),
            "tier": str(registry.get("tier") or ""),
            "domain": str(registry.get("domain") or ""),
            "inputs": str(registry.get("inputs") or ""),
            "output": str(registry.get("output") or ""),
            "params": str(registry.get("params") or ""),
            "notes": str(registry.get("notes") or ""),
        },
    }
    checks = {
        "operation_id_name": (
            view["operation"]["id"] == "sqrt"
            and view["operation"]["name"] == "square root"),
        "operation_signature": (
            view["operation"]["input_x"] == "nonnegative rational"
            and view["operation"]["output_root"]
            == "nonnegative rational or certified enclosure"),
        "operation_semantics": (
            view["operation"]["semantics"]
            == "root is the nonnegative value whose square is x."),
        "operation_reference": (
            view["operation"]["reference_kind"] == "exact-interval"
            and view["operation"]["reference_expression"] == "sqrt_q(x)"
            and view["operation"]["reference_path"]
            == "cent_compiler/interval.py"),
        "operation_tolerance": view["operation"]["tolerance"] == "1/10000",
        "operation_test": (
            view["operation"]["test_id"] == "sqrt-four"
            and view["operation"]["test_input_x"] == "4"
            and view["operation"]["test_expected"] == "2"
            and view["operation"]["test_tolerance"] == "0"),
        "target_declares_sqrt": (
            view["target_interface"]["declares_sqrt"]
            and view["target_interface"]["operations_count"] == 10),
        "target_inputs": (
            view["target_interface"]["input_x"] == "positive exact rational"
            and view["target_interface"]["input_precision"]
            == "integer in 1..64"
            and view["target_interface"]["input_tolerance"]
            == "positive exact rational"),
        "target_outputs": (
            view["target_interface"]["output_root"]
            == "certified rational enclosure"
            and view["target_interface"]["output_checker"]
            == "independent sqrt_q enclosure"
            and view["target_interface"]["output_passed"]
            == "boolean for overlap and declared width"),
        "target_law": (
            view["target_interface"]["law"]
            == "root = exp((1/2) * log(x))"
            and view["target_interface"]["state"] == "none"
            and view["target_interface"]["feedback"] == "none"),
        "registry_status_kind": (
            view["registry"]["status"] == "implemented_tested"
            and view["registry"]["kind"] == "composite"
            and view["registry"]["tier"] == "composite"),
        "registry_interface": (
            view["registry"]["domain"] == "x >= 0"
            and view["registry"]["inputs"] == "numeric"
            and view["registry"]["output"] == "interval"
            and view["registry"]["params"] == "precision: int = 64"),
        "registry_notes": (
            view["registry"]["notes"]
            == "exact point interval for rational roots, otherwise certified"),
    }
    view["checks"] = checks
    view["all_checks"] = all(checks.values())
    return view


def _sqrt_vector(vector: Mapping[str, Any]) -> Dict[str, object]:
    x = _qpair(vector.get("input") or {})
    tolerance = _qpair(vector.get("tolerance") or {})
    precision = int(vector.get("precision") or 0)
    source_root = ((vector.get("source") or {}).get("root") or {})
    target_root = ((vector.get("target") or {}).get("root") or {})
    source_lo = _qpair(source_root.get("lo") or {})
    source_hi = _qpair(source_root.get("hi") or {})
    target_lo = _qpair(target_root.get("lo") or {})
    target_hi = _qpair(target_root.get("hi") or {})
    source_width = source_hi - source_lo
    target_width = target_hi - target_lo
    overlap = max(source_lo, target_lo) <= min(source_hi, target_hi)
    bracket = (target_lo >= 0
               and target_lo * target_lo <= x <= target_hi * target_hi)
    passed = bool(vector.get("passed"))
    exact = (
        passed
        and precision == 20
        and tolerance == EXPECTED_TOLERANCE
        and source_lo <= source_hi
        and target_lo <= target_hi
        and source_width <= tolerance
        and target_width <= tolerance
        and overlap
        and bracket
    )
    return {
        "id": str(vector.get("id") or ""),
        "input": _qt(x),
        "precision": precision,
        "tolerance": _qt(tolerance),
        "passed": passed,
        "source": {
            "lo": _qt(source_lo),
            "hi": _qt(source_hi),
            "width": _qt(source_width),
        },
        "target": {
            "lo": _qt(target_lo),
            "hi": _qt(target_hi),
            "width": _qt(target_width),
        },
        "overlap": overlap,
        "brackets_sqrt": bracket,
        "exact": exact,
    }


def _probe_view(payload: Mapping[str, Any]) -> Dict[str, object]:
    metrics = payload.get("metrics") or {}
    candidate = payload.get("validated_candidate") or {}
    artifact = payload.get("artifact") or {}
    checks = [row for row in (payload.get("checks") or [])
              if isinstance(row, Mapping)]
    certificate = payload.get("output_certificate") or {}
    vectors = [_sqrt_vector(row) for row in (payload.get("vectors") or [])
               if isinstance(row, Mapping)]
    path = str(artifact.get("path") or "")
    entrypoint = str(artifact.get("entrypoint") or "")
    adapter = f"{path}:{entrypoint}" if path and entrypoint else ""
    return {
        "status": str(payload.get("status") or ""),
        "ok": bool(payload.get("ok")),
        "vectors": int(metrics.get("vectors") or 0),
        "passed": int(metrics.get("passed") or 0),
        "mechanism": str(artifact.get("mechanism") or ""),
        "candidate_id": str(candidate.get("id") or ""),
        "candidate_mechanism": str(candidate.get("mechanism") or ""),
        "candidate_status": str(candidate.get("status") or ""),
        "adapter_path": path,
        "entrypoint": entrypoint,
        "adapter": adapter,
        "operation_kind": str(artifact.get("operation_kind") or ""),
        "precision": str(artifact.get("precision") or ""),
        "description": str(artifact.get("description") or ""),
        "checks_total": len(checks),
        "checks_passed": sum(1 for row in checks
                             if row.get("status") == "pass"),
        "check_names": [str(row.get("name") or "") for row in checks],
        "certificate_status": str(certificate.get("status") or ""),
        "fixed_vectors": vectors,
    }


def _transfer_view(auto_payload: Mapping[str, Any]) -> Dict[str, object]:
    try:
        named_payload = cent_bridge.transfer_validate(
            "sqrt", target="glm-reference", mechanism="log-domain-sqrt")
    except cent_bridge.CentUnavailable as exc:
        raise SqrtRouteRefusal(str(exc)) from exc
    except cent_bridge.CentError as exc:
        raise SqrtRouteRefusal(str(exc)) from exc
    auto = _probe_view(auto_payload)
    named = _probe_view(named_payload)
    vector_ids = [str(row["id"]) for row in auto["fixed_vectors"]]
    checks = {
        "auto_pass": (
            auto["status"] == "pass"
            and auto["ok"]
            and auto["vectors"] == 3
            and auto["passed"] == 3),
        "auto_mechanism_candidate": (
            auto["mechanism"] == "log-domain-sqrt"
            and auto["candidate_mechanism"] == "log-domain-sqrt"
            and auto["candidate_id"] == HANDOFF_SQRT_CANDIDATE
            and auto["candidate_status"] == "validated"),
        "auto_adapter": (
            auto["adapter"] == HANDOFF_SQRT_ADAPTER
            and auto["entrypoint"] == "log_domain_sqrt"
            and auto["operation_kind"] == "certified_enclosure"
            and auto["precision"] == "exact rational; no binary floats"),
        "auto_checks": (
            auto["checks_total"] == 9 and auto["checks_passed"] == 9),
        "auto_certificate_partial": auto["certificate_status"] == "partial",
        "fixed_vector_ids": vector_ids == list(EXPECTED_SQRT_VECTORS),
        "fixed_vectors_passed": (
            len(auto["fixed_vectors"]) == 3
            and all(row["passed"] for row in auto["fixed_vectors"])),
        "fixed_vectors_exact": (
            len(auto["fixed_vectors"]) == 3
            and all(row["exact"] for row in auto["fixed_vectors"])),
        "named_pass": (
            named["status"] == "pass"
            and named["ok"]
            and named["vectors"] == 3
            and named["passed"] == 3
            and named["mechanism"] == "log-domain-sqrt"
            and named["candidate_id"] == HANDOFF_SQRT_CANDIDATE
            and named["checks_total"] == 9
            and named["checks_passed"] == 9),
        "auto_named_agree": (
            auto["mechanism"] == named["mechanism"]
            and auto["candidate_id"] == named["candidate_id"]
            and auto["adapter"] == named["adapter"]),
    }
    result_checks = {
        "transfer_checks": all(checks.values()),
        "result_pass_3_of_3": (
            auto["status"] == "pass" and auto["passed"] == 3
            and auto["vectors"] == 3),
        "result_mechanism": auto["mechanism"] == "log-domain-sqrt",
        "result_checks_9_of_9": (
            auto["checks_passed"] == 9 and auto["checks_total"] == 9),
        "result_adapter": auto["adapter"] == HANDOFF_SQRT_ADAPTER,
        "result_certificate_partial": auto["certificate_status"] == "partial",
        "result_named_agrees": (
            named["status"] == "pass" and named["passed"] == 3
            and named["mechanism"] == auto["mechanism"]),
    }
    return {
        "auto": auto,
        "named": named,
        "checks": checks,
        "all_checks": all(checks.values()),
        "result_checks": result_checks,
        "result_all_checks": all(result_checks.values()),
    }


def _interface_summary(raw_interface: Any) -> Optional[Dict[str, object]]:
    if not isinstance(raw_interface, Mapping):
        return None
    inputs = [row for row in (raw_interface.get("inputs") or [])
              if isinstance(row, Mapping)]
    output = raw_interface.get("output") or {}
    return {
        "schema": str(raw_interface.get("schema") or ""),
        "operation": str(raw_interface.get("operation") or ""),
        "inputs": [
            {
                "name": str(row.get("name") or ""),
                "kind": str(row.get("kind") or ""),
                "domain": str(row.get("domain") or ""),
                "representation": str(row.get("representation") or ""),
            }
            for row in inputs
        ],
        "output": {
            "name": str(output.get("name") or ""),
            "kind": str(output.get("kind") or ""),
            "domain": str(output.get("domain") or ""),
            "representation": str(output.get("representation") or ""),
        },
    }


def _stage_view(raw_stage: Mapping[str, Any]) -> Dict[str, object]:
    metrics = raw_stage.get("metrics") or {}
    certificate = raw_stage.get("certificate") or {}
    inputs = [str(value) for value in (raw_stage.get("inputs") or [])]
    reason = raw_stage.get("reason")
    operation = raw_stage.get("operation")
    mechanism = raw_stage.get("mechanism")
    return {
        "index": int(raw_stage.get("index") or 0),
        "primitive": str(raw_stage.get("primitive") or ""),
        "inputs": inputs,
        "output": (None if raw_stage.get("output") is None
                   else str(raw_stage.get("output"))),
        "interface": _interface_summary(raw_stage.get("interface")),
        "status": str(raw_stage.get("status") or ""),
        "operation": None if operation is None else str(operation),
        "mechanism": None if mechanism is None else str(mechanism),
        "reason": None if reason is None else str(reason),
        "vectors": int(metrics.get("vectors") or 0),
        "passed": int(metrics.get("passed") or 0),
        "certificate_status": str(certificate.get("status") or "") or None,
    }


def _boundary_view(raw_boundary: Mapping[str, Any]) -> Dict[str, object]:
    return {
        "from_stage": int(raw_boundary.get("from_stage") or 0),
        "to_stage": int(raw_boundary.get("to_stage") or 0),
        "wire": str(raw_boundary.get("wire") or ""),
        "status": str(raw_boundary.get("status") or ""),
        "reason": str(raw_boundary.get("reason") or ""),
    }


def _compile_view() -> Dict[str, object]:
    try:
        payload = cent_bridge.compile_formula(VELOCITY_FORMULA)
    except cent_bridge.CentUnavailable as exc:
        raise SqrtRouteRefusal(str(exc)) from exc
    except cent_bridge.CentError as exc:
        raise SqrtRouteRefusal(str(exc)) from exc
    transfer = payload.get("transfer") or {}
    raw_stages = [row for row in (transfer.get("stages") or [])
                  if isinstance(row, Mapping)]
    stages = [_stage_view(row) for row in raw_stages]
    by_primitive = {str(row["primitive"]): row for row in stages}
    scale_stage = by_primitive.get("scale")
    div_stage = by_primitive.get("div")
    sqrt_stage = by_primitive.get("sqrt")
    if not stages or scale_stage is None or div_stage is None \
            or sqrt_stage is None:
        raise SqrtRouteRefusal("the velocity formula lacks one of its three stages")
    composition = transfer.get("composition") or {}
    raw_boundaries = [row for row in (composition.get("boundaries") or [])
                      if isinstance(row, Mapping)]
    boundaries = [_boundary_view(row) for row in raw_boundaries]
    boundary_metrics = composition.get("boundary_metrics") or {}
    output_certificate = payload.get("output_certificate") or {}
    failed_checks = [
        str(row.get("name") or "")
        for row in (output_certificate.get("checks") or [])
        if isinstance(row, Mapping) and row.get("status") == "gap"
    ]
    stage_pass = sum(
        1 for row in stages
        if row["status"] == "pass"
        and row["vectors"] >= 1
        and row["vectors"] == row["passed"]
    )
    factor_pair = {}
    dag = payload.get("dag") or []
    for node in dag:
        if isinstance(node, Mapping) and node.get("op") == "scale":
            factor_pair = node.get("const") or {}
            break
    scale_factor = _qt(_qpair(factor_pair)) if factor_pair else ""
    view = {
        "formula": VELOCITY_FORMULA,
        "compile_transfer_status": str(transfer.get("status") or ""),
        "output_certificate_status": str(
            output_certificate.get("status") or ""),
        "failed_checks": failed_checks,
        "stages_total": len(stages),
        "stages_order": [str(row["primitive"]) for row in stages],
        "stages_statuses": [str(row["status"]) for row in stages],
        "stages_passed": stage_pass,
        "stages": stages,
        "stage_scale": dict(scale_stage, factor=scale_factor),
        "stage_div": dict(div_stage),
        "stage_sqrt": dict(sqrt_stage),
        "boundaries": boundaries,
        "boundaries_total": len(boundaries),
        "boundaries_unresolved": int(
            boundary_metrics.get("unresolved") or 0),
        "boundaries_compatible": int(
            boundary_metrics.get("compatible") or 0),
        "boundaries_incompatible": int(
            boundary_metrics.get("incompatible") or 0),
        "composition_validated": bool(composition.get("validated")),
        "composition_reason": str(composition.get("reason") or ""),
        "composition_claim": str(composition.get("claim") or ""),
    }
    checks = {
        "partial_status": view["compile_transfer_status"] == "partial",
        "three_stage_order": (
            view["stages_order"] == list(EXPECTED_STAGE_ORDER)
            and view["stages_total"] == 3),
        "one_stage_passes": view["stages_passed"] == 1,
        "scale_stage_gap": (
            scale_stage["index"] == 1
            and scale_stage["primitive"] == "scale"
            and scale_stage["inputs"] == ["energy"]
            and scale_stage["output"] == "_scale1"
            and scale_stage["interface"] is None
            and scale_stage["status"] == "gap"
            and scale_stage["operation"] is None
            and scale_stage["reason"]
            == "no declared log-domain transfer adapter for primitive 'scale'"
            and scale_factor == "2/1"),
        "div_stage_pass": (
            div_stage["index"] == 2
            and div_stage["primitive"] == "div"
            and div_stage["inputs"] == ["_scale1", "mass"]
            and div_stage["output"] == "_div2"
            and div_stage["status"] == "pass"
            and div_stage["operation"] == "div"
            and div_stage["mechanism"] == "log-domain-arithmetic"
            and div_stage["vectors"] == 3
            and div_stage["passed"] == 3
            and div_stage["certificate_status"] == "pass"
            and isinstance(div_stage["interface"], Mapping)
            and div_stage["interface"].get("operation") == "div"),
        "sqrt_stage_gap": (
            sqrt_stage["index"] == 3
            and sqrt_stage["primitive"] == "sqrt"
            and sqrt_stage["inputs"] == ["_div2"]
            and sqrt_stage["output"] == "velocity"
            and sqrt_stage["interface"] is None
            and sqrt_stage["status"] == "gap"
            and sqrt_stage["operation"] is None
            and sqrt_stage["reason"]
            == "no declared log-domain transfer adapter for primitive 'sqrt'"),
        "boundaries_two_unresolved": (
            view["boundaries_total"] == 2
            and view["boundaries_unresolved"] == 2
            and view["boundaries_compatible"] == 0
            and view["boundaries_incompatible"] == 0
            and all(row["status"] == "unresolved" for row in boundaries)),
        "boundary_facts": (
            len(boundaries) == 2
            and (boundaries[0]["from_stage"], boundaries[0]["to_stage"],
                 boundaries[0]["wire"], boundaries[0]["reason"])
            == EXPECTED_BOUNDARIES[0]
            and (boundaries[1]["from_stage"], boundaries[1]["to_stage"],
                 boundaries[1]["wire"], boundaries[1]["reason"])
            == EXPECTED_BOUNDARIES[1]),
        "composition_not_certified": (
            not view["composition_validated"]
            and view["composition_reason"]
            == "1/3 stage(s) have validated handoffs; composition is not certified"),
        "certificate_gaps": (
            view["output_certificate_status"] == "partial"
            and "validated transfer handoff" in failed_checks
            and "stage boundary contracts" in failed_checks),
    }
    result_checks = {
        "compile_checks": all(checks.values()),
        "result_stage_order": (
            view["stages_order"] == list(EXPECTED_STAGE_ORDER)),
        "result_stage_statuses": (
            view["stages_statuses"] == list(EXPECTED_STAGE_STATUSES)),
        "result_div_3_of_3": (
            div_stage["vectors"] == 3 and div_stage["passed"] == 3),
        "result_sqrt_gap_reason": (
            sqrt_stage["status"] == "gap"
            and sqrt_stage["reason"]
            == "no declared log-domain transfer adapter for primitive 'sqrt'"),
        "result_boundary_sqrt_reason": (
            boundaries[1]["status"] == "unresolved"
            and boundaries[1]["reason"]
            == "no declared stage interface for sqrt"),
        "result_compile_partial": (
            view["compile_transfer_status"] == "partial"
            and view["stages_passed"] == 1),
    }
    view["checks"] = checks
    view["all_checks"] = all(checks.values())
    view["result_checks"] = result_checks
    view["result_all_checks"] = all(result_checks.values())
    return view


def _scale_view() -> Dict[str, object]:
    try:
        report = scale_route.report()
    except Exception as exc:
        raise SqrtRouteRefusal(str(exc)) from exc
    declarations = report["declarations"]
    transfer = report["transfer"]
    route = report["route"]
    limits = report["limits"]
    vectors = [row for row in route["vectors"] if isinstance(row, Mapping)]
    return {
        "rule": str(report["rule"]),
        "declaration_files": int(declarations["files_checked"]),
        "declaration_checks": dict(declarations["checks"]),
        "declarations_all_checks": bool(declarations["all_checks"]),
        "registry_status": str(transfer["registry_scale_status"]),
        "transfer_refused": bool(transfer["scale_refused"]),
        "transfer_reason": str(transfer["scale_reason"]),
        "known_transfer_count": int(transfer["known_transfer_count"]),
        "has_adapter": bool(transfer["target_has_scale_adapter"]),
        "fixed_vectors": len(vectors),
        "fixed_vectors_passed": sum(
            1 for row in vectors if row.get("passed")),
        "all_exact": bool(route["all_exact"]),
        "negative_zero_fraction_covered": bool(
            route["checks"]["negative_zero_fraction_covered"]),
        "velocity_sample": dict(route["velocity_sample"]),
        "compile_stage_status": str(
            transfer["velocity"]["scale_stage"]["status"]),
        "compile_stage_factor": str(
            transfer["velocity"]["scale_stage"]["factor"]),
        "compile_stage_reason": str(
            transfer["velocity"]["scale_stage"]["reason"]),
        "no_manual_contract": not bool(limits["manual_contract_added"]),
        "supplied_unchanged": bool(limits["supplied_unchanged"]),
    }


def _side_by_side_view(scale: Mapping[str, object],
                       contract: Mapping[str, object],
                       transfer: Mapping[str, object],
                       compile_view: Mapping[str, object]) -> Dict[str, object]:
    auto = transfer["auto"]
    sqrt_stage = compile_view["stage_sqrt"]
    boundaries = compile_view["boundaries"]
    sqrt_boundary = boundaries[1] if len(boundaries) > 1 else {}
    checks = {
        "scale_meaning_settled": (
            scale["declaration_files"] == 6
            and scale["declarations_all_checks"]
            and scale["registry_status"] == "implemented_tested"),
        "scale_transfer_refused": (
            scale["transfer_refused"]
            and "unknown operation contract 'scale'" in scale["transfer_reason"]
            and scale["known_transfer_count"] == 10
            and not scale["has_adapter"]),
        "scale_derived_route_exact": (
            scale["rule"] == SCALE_RULE
            and scale["fixed_vectors"] == 5
            and scale["fixed_vectors_passed"] == 5
            and scale["all_exact"]
            and scale["negative_zero_fraction_covered"]
            and scale["velocity_sample"].get("result") == "3/2"),
        "sqrt_contract_settled": bool(contract["all_checks"]),
        "sqrt_transfer_passes": (
            auto["status"] == "pass"
            and auto["vectors"] == 3
            and auto["passed"] == 3
            and auto["mechanism"] == "log-domain-sqrt"
            and auto["checks_passed"] == 9
            and auto["checks_total"] == 9),
        "sqrt_compile_unwired": (
            sqrt_stage["status"] == "gap"
            and sqrt_stage["reason"]
            == "no declared log-domain transfer adapter for primitive 'sqrt'"
            and sqrt_boundary.get("status") == "unresolved"
            and sqrt_boundary.get("reason")
            == "no declared stage interface for sqrt"),
        "div_passes": (
            compile_view["stage_div"]["status"] == "pass"
            and compile_view["stage_div"]["vectors"] == 3
            and compile_view["stage_div"]["passed"] == 3
            and compile_view["stage_div"]["mechanism"]
            == "log-domain-arithmetic"),
    }
    return {
        "scale": dict(scale),
        "sqrt": {
            "contract_settled": bool(contract["all_checks"]),
            "operation_domain": contract["operation"]["input_x"],
            "target_input": contract["target_interface"]["input_x"],
            "tolerance": contract["operation"]["tolerance"],
            "transfer_status": auto["status"],
            "fixed_vectors": auto["vectors"],
            "fixed_vectors_passed": auto["passed"],
            "mechanism": auto["mechanism"],
            "candidate_id": auto["candidate_id"],
            "adapter": auto["adapter"],
            "checks_passed": auto["checks_passed"],
            "checks_total": auto["checks_total"],
            "certificate_status": auto["certificate_status"],
            "compile_stage_status": sqrt_stage["status"],
            "compile_stage_reason": sqrt_stage["reason"],
            "boundary_status": str(sqrt_boundary.get("status") or ""),
            "boundary_reason": str(sqrt_boundary.get("reason") or ""),
        },
        "barriers": [
            ("scale: meaning settled in 6 declarations; transfer refused as "
             "an unknown operation contract; no adapter; derived exact rule "
             "scale(x, k) = mult(x, k)"),
            ("sqrt: operation contract and log-domain-sqrt adapter present; "
             "direct transfer passes 3/3; compile stage and stage interface "
             "unwired"),
        ],
        "checks": checks,
        "all_checks": all(checks.values()),
    }


def _boundaries_view(compile_view: Mapping[str, object],
                     scale: Mapping[str, object],
                     transfer: Mapping[str, object]) -> Dict[str, object]:
    stage_scale = compile_view["stage_scale"]
    stage_div = compile_view["stage_div"]
    stage_sqrt = compile_view["stage_sqrt"]
    boundaries = compile_view["boundaries"]
    auto = transfer["auto"]
    energy, mass, expected_scale, expected_div, expected_sqrt = EXPECTED_SAMPLE
    factor = _q(stage_scale["factor"]) if stage_scale.get("factor") else Fraction(0)
    scale_value = energy * factor
    try:
        div_value = scale_value / mass
    except ZeroDivisionError as exc:
        raise SqrtRouteRefusal("the sample mass is zero") from exc
    sqrt_value = _exact_sqrt(div_value)
    sample = {
        "energy": _qt(energy),
        "mass": _qt(mass),
        "scale_factor": _qt(factor),
        "scale_route": SCALE_RULE,
        "after_scale": _qt(scale_value),
        "after_scale_expected": _qt(expected_scale),
        "div_operation": "scale_value / mass",
        "after_div": _qt(div_value),
        "after_div_expected": _qt(expected_div),
        "sqrt_operation": "exact rational square root of after_div",
        "after_sqrt": None if sqrt_value is None else _qt(sqrt_value),
        "after_sqrt_expected": _qt(expected_sqrt),
        "note": ("exact rational boundary sample, not a composed compiler "
                 "execution"),
    }
    stages = [
        {
            "stage": "scale",
            "index": stage_scale["index"],
            "inputs": stage_scale["inputs"],
            "output": stage_scale["output"],
            "status": stage_scale["status"],
            "operation": stage_scale["operation"],
            "mechanism": stage_scale["mechanism"],
            "vectors": stage_scale["vectors"],
            "passed": stage_scale["passed"],
            "factor": stage_scale["factor"],
            "reason": stage_scale["reason"],
            "route": SCALE_RULE,
            "exact_sample": (
                f"{_qt(energy)} * {_qt(factor)} = {_qt(scale_value)}"),
            "compiler_wiring": ("needs a stage interface at boundary 1 -> 2; "
                                "route is derived via mult"),
        },
        {
            "stage": "div",
            "index": stage_div["index"],
            "inputs": stage_div["inputs"],
            "output": stage_div["output"],
            "status": stage_div["status"],
            "operation": stage_div["operation"],
            "mechanism": stage_div["mechanism"],
            "vectors": stage_div["vectors"],
            "passed": stage_div["passed"],
            "factor": None,
            "reason": stage_div["reason"],
            "route": "declared compiler div transfer",
            "exact_sample": (
                f"{_qt(scale_value)} / {_qt(mass)} = {_qt(div_value)}"),
            "compiler_wiring": ("already passes; needs declared stage "
                                "interfaces at boundaries 1 -> 2 and 2 -> 3"),
        },
        {
            "stage": "sqrt",
            "index": stage_sqrt["index"],
            "inputs": stage_sqrt["inputs"],
            "output": stage_sqrt["output"],
            "status": stage_sqrt["status"],
            "operation": stage_sqrt["operation"],
            "mechanism": stage_sqrt["mechanism"],
            "vectors": stage_sqrt["vectors"],
            "passed": stage_sqrt["passed"],
            "factor": None,
            "reason": stage_sqrt["reason"],
            "route": "existing validated direct log-domain-sqrt adapter",
            "exact_sample": (
                f"sqrt({_qt(div_value)}) = "
                + ("no exact rational root"
                   if sqrt_value is None else _qt(sqrt_value))),
            "compiler_wiring": (
                "map compile sqrt to the existing validated "
                "log-domain-sqrt adapter and declare its stage interface"),
        },
    ]
    handoff = {
        "owner": {
            "commands": list(HANDOFF_OWNER),
            "note": ("run scripts/rebuild_lean.sh on the owner machine, then "
                     "intake confirm-build cent_compiler_v12; no Lean "
                     "verification is claimed here"),
        },
        "compiler_wiring": {
            "optional": True,
            "tasks": [
                ("declare a stage interface for scale at boundary 1 -> 2 "
                 "(wire _scale1) and for sqrt at boundary 2 -> 3 (wire _div2)"),
                ("map compile primitive sqrt to the existing validated "
                 "candidate sqrt-to-glm-reference-via-log-domain-sqrt via "
                 "mechanism log-domain-sqrt and adapter "
                 "cent_compiler/targets/glm.py:log_domain_sqrt"),
                ("choose the scale route for compiler wiring: the derived "
                 "exact rule scale(x, k) = mult(x, k) from "
                 "CENT_SCALE_ROUTE_STUDY (owner direction D-016) or another "
                 "declared contract; no supplied edit is made here"),
            ],
            "expected_result": (
                "the compile transfer can move from partial 1/3 to clean if "
                "both stages and both boundaries validate; not claimed here"),
        },
        "supplied_edit": False,
        "new_lean_obligations": 0,
        "item_stage": "lean_written",
    }
    checks = {
        "three_stage_rows": (
            len(stages) == 3
            and [(row["stage"], row["status"]) for row in stages]
            == [("scale", "gap"), ("div", "pass"), ("sqrt", "gap")]),
        "scale_row_exact": (
            stages[0]["index"] == 1
            and stages[0]["inputs"] == ["energy"]
            and stages[0]["output"] == "_scale1"
            and stages[0]["factor"] == "2/1"
            and scale_value == expected_scale),
        "div_row_exact": (
            stages[1]["index"] == 2
            and stages[1]["inputs"] == ["_scale1", "mass"]
            and stages[1]["output"] == "_div2"
            and stages[1]["vectors"] == 3
            and stages[1]["passed"] == 3
            and div_value == expected_div),
        "sqrt_row_exact": (
            stages[2]["index"] == 3
            and stages[2]["inputs"] == ["_div2"]
            and stages[2]["output"] == "velocity"
            and stages[2]["status"] == "gap"
            and sqrt_value == expected_sqrt
            and sqrt_value is not None
            and sqrt_value * sqrt_value == div_value),
        "sample_values": (
            sample["after_scale"] == _qt(expected_scale)
            and sample["after_div"] == _qt(expected_div)
            and sample["after_sqrt"] == _qt(expected_sqrt)),
        "sample_exact_chain": (
            scale_value == expected_scale
            and div_value == expected_div
            and sqrt_value == expected_sqrt),
        "boundaries_link_stages": (
            len(boundaries) == 2
            and all(row["status"] == "unresolved" for row in boundaries)
            and boundaries[0]["from_stage"] == 1
            and boundaries[0]["to_stage"] == 2
            and boundaries[0]["wire"] == "_scale1"
            and boundaries[1]["from_stage"] == 2
            and boundaries[1]["to_stage"] == 3
            and boundaries[1]["wire"] == "_div2"),
        "handoff_owner_commands": (
            handoff["owner"]["commands"] == list(HANDOFF_OWNER)),
        "handoff_compiler_wiring": (
            handoff["compiler_wiring"]["optional"] is True
            and len(handoff["compiler_wiring"]["tasks"]) == 3
            and HANDOFF_SQRT_CANDIDATE in handoff["compiler_wiring"]["tasks"][1]
            and HANDOFF_SQRT_ADAPTER in handoff["compiler_wiring"]["tasks"][1]
            and "stage interface" in handoff["compiler_wiring"]["tasks"][0]
            and "scale(x, k) = mult(x, k)"
            in handoff["compiler_wiring"]["tasks"][2]),
        "handoff_no_edit_no_lean": (
            handoff["supplied_edit"] is False
            and handoff["new_lean_obligations"] == 0
            and handoff["item_stage"] == "lean_written"),
        "sqrt_direct_adapter_named": (
            auto["mechanism"] == "log-domain-sqrt"
            and auto["candidate_id"] == HANDOFF_SQRT_CANDIDATE
            and auto["adapter"] == HANDOFF_SQRT_ADAPTER),
    }
    result_checks = {
        "boundary_checks": all(checks.values()),
        "result_exact_chain": (
            sample["after_scale"] == "3/2"
            and sample["after_div"] == "4/1"
            and sample["after_sqrt"] == "2/1"),
        "result_side_by_side": (
            scale["fixed_vectors_passed"] == 5
            and auto["passed"] == 3
            and compile_view["stage_div"]["passed"] == 3),
        "result_handoff_owner": (
            "scripts/rebuild_lean.sh" in handoff["owner"]["commands"]
            and "intake confirm-build cent_compiler_v12"
            in handoff["owner"]["commands"]),
        "result_no_supplied_edit": handoff["supplied_edit"] is False,
    }
    return {
        "stages": stages,
        "sample": sample,
        "handoff": handoff,
        "checks": checks,
        "all_checks": all(checks.values()),
        "result_checks": result_checks,
        "result_all_checks": all(result_checks.values()),
    }


def _limits_view(supplied_unchanged: bool,
                 item: Mapping[str, object],
                 transfer: Mapping[str, object],
                 compile_view: Mapping[str, object],
                 scale: Mapping[str, object],
                 contract: Mapping[str, object]) -> Dict[str, object]:
    auto = transfer["auto"]
    item_matches = (
        int(item["files"]) == EXPECTED_ITEM["files"]
        and int(item["bytes"]) == EXPECTED_ITEM["bytes"]
        and str(item["sha256"]) == EXPECTED_ITEM["sha256"]
    )
    clean_certificate = (
        compile_view["compile_transfer_status"] == "clean"
        and compile_view["stages_passed"] == compile_view["stages_total"]
        and compile_view["composition_validated"]
    )
    target_positive = contract["target_interface"]["input_x"] == "positive exact rational"
    operation_nonnegative = contract["operation"]["input_x"] == "nonnegative rational"
    vector_tolerances = {
        row["tolerance"] for row in auto["fixed_vectors"]
    }
    checks = {
        "supplied_unchanged": bool(supplied_unchanged),
        "item_snapshot_expected": item_matches,
        "compile_transfer_partial": (
            compile_view["compile_transfer_status"] == "partial"),
        "compile_certificate_not_clean": not clean_certificate,
        "sqrt_target_positive_only": target_positive,
        "sqrt_operation_nonnegative": operation_nonnegative,
        "sqrt_domain_gap_recorded": target_positive and operation_nonnegative,
        "sqrt_tolerance_recorded": (
            contract["operation"]["tolerance"] == "1/10000"
            and vector_tolerances == {"1/10000"}
            and len(auto["fixed_vectors"]) == 3
            and all(row["exact"] for row in auto["fixed_vectors"])),
        "sqrt_output_certificate_partial": (
            auto["certificate_status"] == "partial"),
        "scale_still_refused": bool(scale["transfer_refused"]),
        "scale_covers_negative_zero": bool(
            scale["negative_zero_fraction_covered"]),
        "sqrt_positive_fixed_vectors": (
            all(_q(row["input"]) > 0 for row in auto["fixed_vectors"])
            and auto["passed"] == 3),
    }
    return {
        "supplied_unchanged": bool(supplied_unchanged),
        "item_matches_expected": item_matches,
        "no_supplied_edit": True,
        "compile_transfer_status": compile_view["compile_transfer_status"],
        "compile_certificate_clean": clean_certificate,
        "sqrt_operation_domain": contract["operation"]["input_x"],
        "sqrt_target_input": contract["target_interface"]["input_x"],
        "sqrt_positive_vs_nonnegative_gap": target_positive and operation_nonnegative,
        "sqrt_tolerance": contract["operation"]["tolerance"],
        "sqrt_irrational_roots": (
            "certified rational enclosures within tolerance 1/10000; "
            "not exact point values"),
        "sqrt_output_certificate_status": auto["certificate_status"],
        "scale_still_refused": bool(scale["transfer_refused"]),
        "scale_derived_covers_negative_zero": bool(
            scale["negative_zero_fraction_covered"]),
        "no_new_lean_obligations": 0,
        "lean_verification_claimed": False,
        "held_check_run": False,
        "measurement_retaken": False,
        "item_stage": "lean_written",
        "parked": (
            "waiting only on the owner-side Lean build (scripts/rebuild_lean.sh "
            "+ intake confirm-build cent_compiler_v12) and optional "
            "compiler-side wiring"),
        "checks": checks,
        "all_checks": all(checks.values()),
    }


@lru_cache(maxsize=1)
def _build() -> Dict[str, object]:
    if not cent_bridge.available():
        raise SqrtRouteRefusal("the cent compiler is not in this checkout")
    before = item_snapshot()
    item = {
        "files": int(before["files"]),
        "bytes": int(before["bytes"]),
        "sha256": str(before["sha256"]),
    }
    try:
        capabilities = cent_bridge.capability_registry()
    except cent_bridge.CentUnavailable as exc:
        raise SqrtRouteRefusal(str(exc)) from exc
    except cent_bridge.CentError as exc:
        raise SqrtRouteRefusal(str(exc)) from exc
    try:
        auto_payload = cent_bridge.transfer_validate(
            "sqrt", target="glm-reference")
    except cent_bridge.CentUnavailable as exc:
        raise SqrtRouteRefusal(str(exc)) from exc
    except cent_bridge.CentError as exc:
        raise SqrtRouteRefusal(str(exc)) from exc
    contract = _contract_view(auto_payload, capabilities)
    transfer = _transfer_view(auto_payload)
    compile_view = _compile_view()
    scale = _scale_view()
    side_by_side = _side_by_side_view(scale, contract, transfer, compile_view)
    boundaries = _boundaries_view(compile_view, scale, transfer)
    after = item_snapshot()
    supplied_unchanged = before == after
    limits = _limits_view(
        supplied_unchanged, item, transfer, compile_view, scale, contract)
    return {
        "study": STUDY,
        "item": item,
        "supplied_unchanged": supplied_unchanged,
        "contract": contract,
        "transfer": transfer,
        "compile": compile_view,
        "scale": scale,
        "side_by_side": side_by_side,
        "boundaries": boundaries,
        "limits": limits,
    }


def _marks_from(data: Mapping[str, object]) -> List[Tuple[str, str, bool]]:
    contract = data["contract"]
    transfer = data["transfer"]
    compile_view = data["compile"]
    side = data["side_by_side"]
    boundaries = data["boundaries"]
    limits = data["limits"]
    return [
        ("Q1", "the supplied sqrt contract is settled: operation signature "
               "nonnegative rational -> certified enclosure, sqrt_q reference "
               "with tolerance 1/10000 and sqrt-four 4 -> 2; target glm-reference "
               "interface with law root = exp((1/2) * log(x)); registry "
               "implemented_tested composite, domain x >= 0",
         bool(contract["all_checks"])),
        ("Q2", "direct sqrt transfer passes exactly: cent transfer sqrt --validate "
               "3/3 fixed vectors via log-domain-sqrt with 9/9 checks, candidate "
               "sqrt-to-glm-reference-via-log-domain-sqrt, adapter "
               "cent_compiler/targets/glm.py:log_domain_sqrt, output certificate "
               "partial; the named-mechanism call also passes 3/3 and agrees; "
               "each exact enclosure overlaps, stays within tolerance 1/10000 "
               "and brackets sqrt(x)",
         bool(transfer["all_checks"])),
        ("Q3", "the compile sqrt gap is missing wiring only: velocity certificate "
               "partial with 3 stages scale/div/sqrt and 1/3 passing; sqrt stage "
               "3 input _div2 output velocity interface null status gap operation "
               "null; reason no declared log-domain transfer adapter for primitive "
               "'sqrt'; both boundaries unresolved (1 -> 2 _scale1, no declared "
               "stage interface for scale; 2 -> 3 _div2, no declared stage "
               "interface for sqrt); composition not certified",
         bool(compile_view["all_checks"])),
        ("Q4", "side-by-side comparison and exact-boundary handoff: scale has 6 "
               "declaration files, registry implemented_tested, transfer refused "
               "as unknown operation contract (10 names), no adapter and derived "
               "route scale(x, k) = mult(x, k) with 5/5 exact vectors; sqrt has "
               "a passing direct contract/adapter but unwired compile stage; the "
               "three-stage exact-boundary summary and handoff name owner "
               "commands and optional compiler wiring",
         bool(side["all_checks"] and boundaries["all_checks"])),
        ("R1", "sqrt direct transfer result: status pass, 3/3 fixed vectors, "
               "9/9 checks, mechanism log-domain-sqrt, candidate and adapter as "
               "declared, automatic and named calls agree, output certificate "
               "partial",
         bool(transfer["result_all_checks"])),
        ("R2", "compile sqrt wiring result: stage order scale/div/sqrt, statuses "
               "gap/pass/gap, div 3/3 vectors passed, sqrt stage gap reason "
               "recorded, boundary 2 -> 3 unresolved reason 'no declared stage "
               "interface for sqrt', compile transfer partial 1/3",
         bool(compile_view["result_all_checks"])),
        ("R3", "side-by-side exact-boundary result: scale 5/5 derived and "
               "sqrt/div 3/3 direct; sample chain energy 3/4 and mass 3/8 gives "
               "_scale1 = 3/2, _div2 = 4/1, velocity = 2/1 in exact rational "
               "arithmetic; barriers distinguish scale (meaning settled, transfer "
               "refused, derived route) from sqrt (contract/adapter pass, compile "
               "unwired); owner commands and optional wiring named without a "
               "supplied edit",
         bool(boundaries["result_all_checks"])),
        ("R4", "limits, integrity and parked state: supplied snapshot unchanged "
               "(343 non-cache files, 4,824,833 bytes, SHA-256 71094ca3ba14...), "
               "no supplied edit, compile transfer stays partial with no clean "
               "certificate; sqrt target accepts positive exact rationals while "
               "operation declares x >= 0 (zero gap), irrational roots are "
               "certified enclosures within 1/10000, output certificate partial; "
               "scale still refuses and covers negative/zero; no new Lean "
               "obligation, no held check, no retake, item stays lean_written "
               "parked on owner Lean build and optional compiler wiring",
         bool(limits["all_checks"])),
    ]


def _report_from_id() -> Dict[str, object]:
    data = _build()
    got = _marks_from(data)
    out = dict(data)
    out["marks"] = {
        "marks": len(got),
        "met": [name for name, _, ok in got if ok],
        "missed": [name for name, _, ok in got if not ok],
    }
    out["marks_detail"] = [
        {"mark": name, "statement": statement, "held": ok}
        for name, statement, ok in got
    ]
    return out


def marks() -> List[Tuple[str, str, bool]]:
    """The eight module marks Q1-Q4 and R1-R4, before the figures."""
    return _marks_from(_build())


def marks_report() -> Dict[str, object]:
    got = marks()
    return {
        "marks": len(got),
        "met": [name for name, _, ok in got if ok],
        "missed": [name for name, _, ok in got if not ok],
    }


def report() -> Dict[str, object]:
    """The whole exact read-only report, JSON-serialisable and cached."""
    return _report_from_id()


def topic_text(topic: str = "sqrt") -> str:
    """One plain-English answer about the sqrt route and handoff."""
    if topic != "sqrt":
        raise SqrtRouteRefusal(f"unknown topic {topic!r}; use sqrt")
    r = report()
    c = r["contract"]
    t = r["transfer"]["auto"]
    compile_view = r["compile"]
    side = r["side_by_side"]["scale"]
    boundaries = r["boundaries"]
    sample = boundaries["sample"]
    handoff = boundaries["handoff"]
    return (
        f"sqrt has a settled compiler operation contract "
        f"({c['operation']['input_x']} to {c['operation']['output_root']}, "
        f"reference {c['operation']['reference_expression']}, tolerance "
        f"{c['operation']['tolerance']}; registry {c['registry']['status']}), "
        f"and cent transfer sqrt passes {t['passed']}/{t['vectors']} fixed "
        f"vectors via {t['mechanism']} ({t['checks_passed']}/{t['checks_total']} "
        f"checks, adapter {t['adapter']}, output certificate "
        f"{t['certificate_status']}), both with no mechanism named and with "
        f"log-domain-sqrt named; yet the velocity compile certificate is "
        f"{compile_view['compile_transfer_status']} with "
        f"{compile_view['stages_passed']}/{compile_view['stages_total']} stages "
        f"passing, the sqrt stage is a gap ({compile_view['stage_sqrt']['reason']}), "
        f"the boundary 2 -> 3 is {compile_view['boundaries'][1]['status']} "
        f"({compile_view['boundaries'][1]['reason']}), and composition is not "
        f"certified. Side by side, scale has {side['declaration_files']} "
        f"declaration files and a refused transfer as an unknown operation "
        f"contract, and is derived as {side['rule']} on "
        f"{side['fixed_vectors_passed']}/{side['fixed_vectors']} exact vectors; "
        f"div passes {compile_view['stage_div']['passed']}/"
        f"{compile_view['stage_div']['vectors']} fixed vectors. The exact "
        f"boundary sample energy {sample['energy']}, mass {sample['mass']} gives "
        f"{sample['after_scale']} -> {sample['after_div']} -> "
        f"{sample['after_sqrt']}. Handoff: the owner runs "
        f"{handoff['owner']['commands'][0]} and {handoff['owner']['commands'][1]}; "
        f"optional compiler wiring adds stage interfaces and maps sqrt to the "
        f"existing log-domain-sqrt adapter; no supplied edit or new Lean "
        f"obligation is made and the item stays {handoff['item_stage']}"
    )


def summary_lines() -> Tuple[str, ...]:
    """Short plain lines for CLI and study."""
    r = report()
    c = r["contract"]
    t = r["transfer"]
    auto = t["auto"]
    named = t["named"]
    compile_view = r["compile"]
    side = r["side_by_side"]
    scale = side["scale"]
    boundaries = r["boundaries"]
    sample = boundaries["sample"]
    handoff = boundaries["handoff"]
    item = r["item"]
    return (
        f"contract: registry {c['registry']['status']} {c['registry']['kind']} "
        f"domain {c['registry']['domain']}; operation "
        f"{c['operation']['input_x']} -> {c['operation']['output_root']}; "
        f"reference {c['operation']['reference_expression']} tolerance "
        f"{c['operation']['tolerance']}; target {c['target_interface']['input_x']} "
        f"law {c['target_interface']['law']}; "
        f"{sum(1 for ok in c['checks'].values() if ok)}/"
        f"{len(c['checks'])} contract checks",
        f"sqrt transfer: {auto['status']} {auto['passed']}/{auto['vectors']} "
        f"fixed vectors via {auto['mechanism']}, "
        f"{auto['checks_passed']}/{auto['checks_total']} checks, candidate "
        f"{auto['candidate_id']}, adapter {auto['adapter']}; output certificate "
        f"{auto['certificate_status']}; named mechanism call {named['status']} "
        f"{named['passed']}/{named['vectors']} ({named['mechanism']})",
        f"compile velocity: {compile_view['compile_transfer_status']} with "
        f"{compile_view['stages_passed']}/"
        f"{compile_view['stages_total']} stages passing; stages "
        f"{', '.join(compile_view['stages_order'])}; scale gap factor "
        f"{compile_view['stage_scale']['factor']}, div "
        f"{compile_view['stage_div']['passed']}/{compile_view['stage_div']['vectors']} "
        f"({compile_view['stage_div']['mechanism']}), sqrt gap "
        f"({compile_view['stage_sqrt']['reason']}); boundaries "
        f"{compile_view['boundaries_unresolved']} unresolved of "
        f"{compile_view['boundaries_total']}; composition validated "
        f"{compile_view['composition_validated']}",
        f"side by side: scale {scale['declaration_files']} declarations, "
        f"transfer refused {scale['transfer_refused']} "
        f"({scale['transfer_reason']}), derived {scale['rule']} "
        f"{scale['fixed_vectors_passed']}/{scale['fixed_vectors']} exact; "
        f"sqrt contract settled {side['sqrt']['contract_settled']}, transfer "
        f"{side['sqrt']['fixed_vectors_passed']}/{side['sqrt']['fixed_vectors']} "
        f"via {side['sqrt']['mechanism']}, compile stage "
        f"{side['sqrt']['compile_stage_status']}, boundary "
        f"{side['sqrt']['boundary_status']}",
        f"exact boundaries: energy {sample['energy']}, mass {sample['mass']} -> "
        f"_scale1 {sample['after_scale']} -> _div2 {sample['after_div']} -> "
        f"velocity {sample['after_sqrt']}; sample note: {sample['note']}",
        f"handoff: owner commands {handoff['owner']['commands'][0]} and "
        f"{handoff['owner']['commands'][1]}; optional compiler wiring "
        f"{handoff['compiler_wiring']['optional']} with "
        f"{len(handoff['compiler_wiring']['tasks'])} tasks; supplied edit "
        f"{handoff['supplied_edit']}; new Lean obligations "
        f"{handoff['new_lean_obligations']}; item stage {handoff['item_stage']}",
        f"limits: sqrt target {r['limits']['sqrt_target_input']} vs operation "
        f"{r['limits']['sqrt_operation_domain']} (zero gap "
        f"{r['limits']['sqrt_positive_vs_nonnegative_gap']}), irrational roots "
        f"{r['limits']['sqrt_irrational_roots']}, output certificate "
        f"{r['limits']['sqrt_output_certificate_status']}; compile certificate "
        f"clean {r['limits']['compile_certificate_clean']}; scale still refused "
        f"{r['limits']['scale_still_refused']}",
        f"supplied item unchanged: {r['supplied_unchanged']} "
        f"({item['files']} non-cache files, {item['bytes']} bytes, "
        f"sha256 {item['sha256'][:12]}...)",
    )
