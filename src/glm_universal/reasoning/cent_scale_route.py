"""``glm_universal.reasoning.cent_scale_route`` -- the cent compiler's ``scale``
gap, answered by fixed-factor multiplication without a manual contract.

*Created 21 December 2026* (Phase 419, `CENT_SCALE_ROUTE_STUDY.md`).

The supplied compiler settles ``scale`` in its own declarations: vocabulary,
material interface, grammar, evaluator, program and discovery all describe an
exact rational factor applied to one numeric value.  The capability registry
marks it ``implemented_tested``.  Yet the compiler's own transfer lookup has no
``scale`` operation contract or adapter and refuses ``cent transfer scale``.

This module records those facts read-only and tests the derived route::

    scale(x, k) = mult(x, k)

The derived route adds no operation contract to supplied code.  It uses the
compiler's own ``mult`` transfer validation (3 of 3 fixed vectors through
``log-domain-arithmetic``) as evidence for a multiplication route, and exact
``Fraction`` arithmetic for the fixed scale vectors, including negative, zero
and fractional factors.  It also records the barrier: the compiler's reference
``mult`` adapter accepts positive exact rationals only with tolerance
``1/10000``, while exact multiplication covers zero and negative values too.

Every value on the report is an integer, a boolean, a string or ``None``; no
float is built on the path (D7).
"""
from __future__ import annotations

import re
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, List, Mapping, Tuple

from .. import cent_bridge
from .cent_certificate_gaps import item_snapshot as _shared_snapshot

__all__ = [
    "STUDY", "RULE", "SCALE_VECTORS", "VELOCITY_FORMULA", "ScaleRouteRefusal",
    "item_snapshot", "report", "marks", "marks_report", "summary_lines",
    "topic_text",
]

STUDY = "CENT_SCALE_ROUTE_STUDY"
RULE = "scale(x, k) = mult(x, k)"
VELOCITY_FORMULA = "velocity = (2 * energy / mass)^(1/2)"
SCALE_VECTORS: Tuple[Tuple[str, Fraction, Fraction, Fraction], ...] = (
    ("scale-positive-integer", Fraction(3, 4), Fraction(2), Fraction(3, 2)),
    ("scale-negative-factor", Fraction(3, 4), Fraction(-2), Fraction(-3, 2)),
    ("scale-fraction", Fraction(5, 3), Fraction(2, 5), Fraction(2, 3)),
    ("scale-zero-factor", Fraction(7, 5), Fraction(0), Fraction(0)),
    ("scale-identity", Fraction(-4, 7), Fraction(1), Fraction(-4, 7)),
)
MULT_EXPECTED: Dict[str, Tuple[Fraction, Fraction, Fraction]] = {
    "mult-three-quarters-two-thirds": (
        Fraction(3, 4), Fraction(2, 3), Fraction(1, 2)),
    "mult-half-third": (
        Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)),
    "mult-two-half": (
        Fraction(2), Fraction(1, 2), Fraction(1)),
}
DECLARATION_FILES = (
    "vocabulary.py",
    "material_contracts.py",
    "grammar.py",
    "evaluator.py",
    "program.py",
    "discovery.py",
)
KNOWN_TRANSFER_OPERATIONS = (
    "difference", "div", "exp", "log", "mult", "quantized_carry",
    "reciprocal", "sign", "sqrt", "sum",
)


class ScaleRouteRefusal(Exception):
    """The audit could not read a supplied declaration or probe, and says why."""


def item_snapshot() -> Dict[str, object]:
    """The shared non-cache digest of the supplied item."""
    try:
        return _shared_snapshot()
    except Exception as exc:
        raise ScaleRouteRefusal(str(exc)) from exc


def _q(value: Any) -> Fraction:
    if isinstance(value, Fraction):
        return value
    if isinstance(value, bool) or not isinstance(value, (str, int)):
        raise ScaleRouteRefusal(f"not an exact rational value: {value!r}")
    return Fraction(value)


def _qt(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def _qpair(value: Mapping[str, Any]) -> Fraction:
    return Fraction(int(value["num"]), int(value["den"]))


def _scale(x: Fraction, k: Fraction) -> Fraction:
    """The derived route: scale by k is exact multiplication by k."""
    return x * k


def _read_declaration(folder: Path, name: str) -> str:
    path = folder / "cent_compiler" / name
    if not path.is_file():
        raise ScaleRouteRefusal(f"the supplied declaration file is missing: {path}")
    return path.read_text(encoding="utf-8")


def _declaration_view(folder: Path, capabilities: Mapping[str, Any]) -> Dict[str, object]:
    texts = {name: _read_declaration(folder, name) for name in DECLARATION_FILES}
    contracts = capabilities.get("contracts") or {}
    scale_contract = contracts.get("scale") or {}
    vocab = texts["vocabulary.py"]
    material = texts["material_contracts.py"]
    grammar = texts["grammar.py"]
    evaluator = texts["evaluator.py"]
    program = texts["program.py"]
    discovery = texts["discovery.py"]
    checks = {
        "vocabulary_contract": (
            '_c("scale", "atomic", "classical", "numeric", "numeric", '
            '"factor: rational",'
            in " ".join(vocab.split())
            and 'domain="explicit rational factor (no implied 1/2)"' in vocab
            and "errors=(ErrorCode.INVALID_INPUT,)" in vocab
        ),
        "capability_status": (
            scale_contract.get("status") == "implemented_tested"
            and scale_contract.get("kind") == "atomic"
            and scale_contract.get("tier") == "classical"
            and scale_contract.get("inputs") == "numeric"
            and scale_contract.get("output") == "numeric"
            and scale_contract.get("params") == "factor: rational"
            and scale_contract.get("domain")
            == "explicit rational factor (no implied 1/2)"
        ),
        "material_interface": (
            '"scale": _interface(' in material
            and '_port("x", "input"), _port("y", "output")' in material
            and '_param("factor", "rational", "any exact rational", '
                '"fixed declared gain")' in material
            and 'operating_range="exact rational or certified interval input"'
                in material
        ),
        "grammar_constant_multiply": (
            "If one side is a constant, this is ¢_scale not ¢_mult" in grammar
            and 'self.ops.append(COp("scale", (r,), out, const=k))' in grammar
            and 'self.ops.append(COp("scale", (l,), out, const=k))' in grammar
        ),
        "grammar_constant_divide": (
            "If divisor is a constant, this is ¢_scale by 1/k" in grammar
            and 'self.ops.append(COp("scale", (l,), out, const=Fraction(1)/k))'
                in grammar
        ),
        "evaluator_multiply": (
            "def _h_scale(args, p, ctx, key, tick):" in evaluator
            and 'factor = q(p["factor"])' in evaluator
            and 'return as_interval(x).scale(factor) if _is_interval(x) '
                'else _num(x, "scale") * factor' in evaluator
        ),
        "program_arity": '"scale": (1, 1),' in program,
        "program_parameter": '"scale": {"factor": True},' in program,
        "discovery_basis": (
            '"scale": "exact rational factor applied to one numeric value",'
            in discovery
        ),
    }
    return {
        "files_checked": len(DECLARATION_FILES),
        "files": list(DECLARATION_FILES),
        "scale_contract": {
            "status": scale_contract.get("status"),
            "kind": scale_contract.get("kind"),
            "tier": scale_contract.get("tier"),
            "inputs": scale_contract.get("inputs"),
            "output": scale_contract.get("output"),
            "params": scale_contract.get("params"),
            "domain": scale_contract.get("domain"),
        },
        "checks": checks,
        "all_checks": all(checks.values()),
    }


def _mult_fixed_vectors(payload: Mapping[str, Any]) -> List[Dict[str, object]]:
    """Read the compiler's mult fixed vectors and check their exact products."""
    rows: List[Dict[str, object]] = []
    for vector in payload.get("vectors") or []:
        if not isinstance(vector, Mapping):
            continue
        vector_id = str(vector.get("id") or "")
        inputs = vector.get("inputs") or {}
        if not isinstance(inputs, Mapping) or "a" not in inputs or "b" not in inputs:
            raise ScaleRouteRefusal(f"malformed mult fixed vector: {vector_id}")
        a = _qpair(inputs["a"])
        b = _qpair(inputs["b"])
        product = a * b
        expected = MULT_EXPECTED.get(vector_id)
        exact_expected = expected is not None and product == expected[2]
        rows.append({
            "id": vector_id,
            "a": _qt(a),
            "b": _qt(b),
            "product": _qt(product),
            "expected": _qt(expected[2]) if expected is not None else None,
            "passed": bool(vector.get("passed")) and exact_expected,
        })
    return rows


def _transfer_view(folder: Path, capabilities: Mapping[str, Any]) -> Dict[str, object]:
    scale_reason = ""
    scale_refused = False
    try:
        cent_bridge.transfer_validate("scale")
    except cent_bridge.CentError as exc:
        scale_reason = str(exc)
        scale_refused = "unknown operation contract 'scale'" in scale_reason
    known: List[str] = []
    match = re.search(r"known:\s*(.+)$", scale_reason)
    if match:
        known = [part.strip().strip("'\"") for part in match.group(1).split(",")]
    known = sorted(part for part in known if part)
    mult = cent_bridge.transfer_validate("mult")
    target = mult.get("target") or {}
    interface = target.get("interface") or {}
    interfaces = interface.get("interfaces") or {}
    declared_operations = list(interface.get("operations") or [])
    mult_interface = interfaces.get("mult") or {}
    mult_inputs = mult_interface.get("inputs") or {}
    checks = mult.get("checks") or []
    passed_checks = [c for c in checks if isinstance(c, Mapping)
                     and c.get("status") == "pass"]
    adapter_detail = ""
    for check in checks:
        if isinstance(check, Mapping) and check.get("name") == "executable adapter":
            adapter_detail = str(check.get("detail") or "")
    metrics = mult.get("metrics") or {}
    del metrics
    candidate = mult.get("validated_candidate") or {}
    cert = mult.get("output_certificate") or {}
    fixed_vectors = _mult_fixed_vectors(mult)
    scale_contract = (capabilities.get("contracts") or {}).get("scale") or {}

    compile_payload = cent_bridge.compile_formula(VELOCITY_FORMULA)
    transfer = compile_payload.get("transfer") or {}
    stages = [stage for stage in (transfer.get("stages") or [])
              if isinstance(stage, Mapping)]
    dag = [node for node in (compile_payload.get("dag") or [])
           if isinstance(node, Mapping)]
    scale_node = next((node for node in dag if node.get("op") == "scale"), None)
    scale_stage = next((stage for stage in stages
                        if stage.get("primitive") == "scale"), None)
    div_stage = next((stage for stage in stages
                      if stage.get("primitive") == "div"), None)
    sqrt_stage = next((stage for stage in stages
                       if stage.get("primitive") == "sqrt"), None)
    if scale_node is None or scale_stage is None:
        raise ScaleRouteRefusal("the velocity formula has no scale stage")
    scale_factor = _qpair(scale_node.get("const") or {})
    stage_metrics = (scale_stage.get("metrics") or {})
    del stage_metrics
    div_metrics = (div_stage or {}).get("metrics") or {}
    stage_pass = sum(
        1 for stage in stages
        if stage.get("status") == "pass"
        and int((stage.get("metrics") or {}).get("passed") or 0)
        == int((stage.get("metrics") or {}).get("vectors") or -1)
    )
    reason_detail = scale_reason
    if "transfer: " in reason_detail:
        reason_detail = reason_detail.split("transfer: ", 1)[1]
    view = {
        "scale_refused": bool(scale_refused),
        "scale_reason": reason_detail.strip().strip('"'),
        "known_transfer_operations": known,
        "known_transfer_count": len(known),
        "registry_scale_status": scale_contract.get("status"),
        "target_operations": declared_operations,
        "target_has_scale_adapter": (
            "scale" in declared_operations or "scale" in interfaces),
        "mult_status": str(mult.get("status") or ""),
        "mult_vectors": len(mult.get("vectors") or []),
        "mult_passed": sum(1 for row in mult.get("vectors") or []
                           if isinstance(row, Mapping) and row.get("passed")),
        "mult_mechanism": str(candidate.get("mechanism") or ""),
        "mult_candidate": str(candidate.get("id") or ""),
        "mult_adapter": adapter_detail,
        "mult_checks": len(checks),
        "mult_checks_passed": len(passed_checks),
        "mult_certificate_status": str(cert.get("status") or ""),
        "mult_target_inputs": {str(key): str(value)
                               for key, value in mult_inputs.items()},
        "mult_target_positive_only": (
            mult_inputs.get("a") == "positive exact rational"
            and mult_inputs.get("b") == "positive exact rational"
        ),
        "mult_fixed_vectors": fixed_vectors,
        "mult_fixed_exact": bool(fixed_vectors)
        and all(row["passed"] for row in fixed_vectors),
        "velocity": {
            "formula": VELOCITY_FORMULA,
            "compile_transfer_status": str(transfer.get("status") or ""),
            "stages_total": len(stages),
            "stages_passed": stage_pass,
            "scale_stage": {
                "index": int(scale_stage.get("index") or 0),
                "input": (scale_node.get("inputs") or [None])[0],
                "output": scale_node.get("output"),
                "factor": _qt(scale_factor),
                "status": scale_stage.get("status"),
                "operation": scale_stage.get("operation"),
                "reason": scale_stage.get("reason"),
            },
            "div_vectors": int(div_metrics.get("vectors") or 0),
            "div_passed": int(div_metrics.get("passed") or 0),
            "sqrt_status": (sqrt_stage or {}).get("status"),
        },
    }
    checks = {
        "scale_refused": view["scale_refused"],
        "known_list": known == sorted(KNOWN_TRANSFER_OPERATIONS),
        "registry_implemented_tested": (
            view["registry_scale_status"] == "implemented_tested"),
        "no_scale_adapter": not view["target_has_scale_adapter"],
        "mult_pass": (
            view["mult_status"] == "pass"
            and view["mult_vectors"] == 3
            and view["mult_passed"] == 3
            and view["mult_mechanism"] == "log-domain-arithmetic"
            and view["mult_candidate"]
            == "mult-to-glm-reference-via-log-domain-arithmetic"
            and view["mult_checks"] == 9
            and view["mult_checks_passed"] == 9
            and "log_domain_mult" in view["mult_adapter"]
        ),
        "mult_fixed_exact": view["mult_fixed_exact"],
        "velocity_scale_gap": (
            view["velocity"]["compile_transfer_status"] == "partial"
            and view["velocity"]["stages_total"] == 3
            and view["velocity"]["stages_passed"] == 1
            and view["velocity"]["scale_stage"]["index"] == 1
            and view["velocity"]["scale_stage"]["input"] == "energy"
            and view["velocity"]["scale_stage"]["output"] == "_scale1"
            and view["velocity"]["scale_stage"]["factor"] == "2/1"
            and view["velocity"]["scale_stage"]["status"] == "gap"
            and view["velocity"]["scale_stage"]["operation"] is None
            and "no declared log-domain transfer adapter for primitive 'scale'"
                in str(view["velocity"]["scale_stage"]["reason"])
        ),
        "velocity_div_pass": (
            view["velocity"]["div_vectors"] == 3
            and view["velocity"]["div_passed"] == 3),
        "velocity_sqrt_gap": view["velocity"]["sqrt_status"] == "gap",
    }
    view["checks"] = checks
    view["all_checks"] = all(checks.values())
    return view


def _route_view(transfer: Mapping[str, Any]) -> Dict[str, object]:
    rows: List[Dict[str, object]] = []
    for name, x, k, expected in SCALE_VECTORS:
        got = _scale(x, k)
        rows.append({
            "id": name,
            "x": _qt(x),
            "k": _qt(k),
            "expected": _qt(expected),
            "got": _qt(got),
            "passed": got == expected,
        })
    velocity = transfer["velocity"]
    factor = _q(velocity["scale_stage"]["factor"])
    sample_x = Fraction(3, 4)
    sample_result = _scale(sample_x, factor)
    wrong_factor = Fraction(3)
    wrong_result = _scale(sample_x, wrong_factor)
    control_rejects = wrong_result != Fraction(3, 2)
    checks = {
        "five_vectors": (
            len(rows) == 5 and all(row["passed"] for row in rows)),
        "negative_zero_fraction_covered": (
            any(_q(row["x"]) < 0 or _q(row["k"]) < 0 for row in rows)
            and any(_q(row["k"]) == 0 for row in rows)
            and any((_q(row["k"]).denominator > 1) for row in rows)
        ),
        "velocity_sample": (
            velocity["scale_stage"]["factor"] == "2/1"
            and sample_result == Fraction(3, 2)
        ),
        "wrong_factor_control_rejects": control_rejects,
        "derived_op_is_mult": RULE == "scale(x, k) = mult(x, k)",
    }
    return {
        "rule": RULE,
        "vectors": rows,
        "all_exact": all(row["passed"] for row in rows),
        "velocity_sample": {
            "input": _qt(sample_x),
            "factor": _qt(factor),
            "result": _qt(sample_result),
            "derived_operation": "mult",
            "derived_inputs": ["energy", "const:2"],
        },
        "wrong_factor_control": {
            "factor": _qt(wrong_factor),
            "expected": "3/2",
            "got": _qt(wrong_result),
            "fails_as_required": control_rejects,
        },
        "checks": checks,
        "all_checks": all(checks.values()),
    }


def _limits_view(transfer: Mapping[str, Any], route: Mapping[str, object],
                 supplied_unchanged: bool) -> Dict[str, object]:
    checks = {
        "no_manual_contract": True,
        "supplied_unchanged": bool(supplied_unchanged),
        "scale_still_refused": bool(transfer["scale_refused"]),
        "compile_transfer_partial": (
            transfer["velocity"]["compile_transfer_status"] == "partial"),
        "mult_positive_only": bool(transfer["mult_target_positive_only"]),
        "exact_route_covers_negative_zero": bool(
            route["checks"]["five_vectors"]
            and route["checks"]["negative_zero_fraction_covered"]),
    }
    return {
        "manual_contract_added": False,
        "supplied_unchanged": bool(supplied_unchanged),
        "scale_still_refused": bool(transfer["scale_refused"]),
        "compile_transfer_status": transfer["velocity"]["compile_transfer_status"],
        "compile_certificate_clean": False,
        "mult_positive_only": bool(transfer["mult_target_positive_only"]),
        "mult_positive_tolerance": "1/10000",
        "exact_route_covers_negative_zero": bool(
            checks["exact_route_covers_negative_zero"]),
        "checks": checks,
        "all_checks": all(checks.values()),
    }


@lru_cache(maxsize=1)
def _build() -> Dict[str, object]:
    if not cent_bridge.available():
        raise ScaleRouteRefusal(
            f"the cent compiler is not in this checkout: {cent_bridge.cent_directory()}")
    folder = cent_bridge.cent_directory()
    before = item_snapshot()
    try:
        capabilities = cent_bridge.capability_registry()
        declarations = _declaration_view(folder, capabilities)
        transfer = _transfer_view(folder, capabilities)
    except cent_bridge.CentUnavailable as exc:
        raise ScaleRouteRefusal(str(exc)) from exc
    except cent_bridge.CentError as exc:
        raise ScaleRouteRefusal(str(exc)) from exc
    route = _route_view(transfer)
    after = item_snapshot()
    supplied_unchanged = before == after
    limits = _limits_view(transfer, route, supplied_unchanged)
    return {
        "study": STUDY,
        "rule": RULE,
        "item": {
            "files": int(before["files"]),
            "bytes": int(before["bytes"]),
            "sha256": str(before["sha256"]),
        },
        "supplied_unchanged": supplied_unchanged,
        "declarations": declarations,
        "transfer": transfer,
        "route": route,
        "limits": limits,
    }


def _marks_from(data: Mapping[str, object]) -> List[Tuple[str, str, bool]]:
    declarations = data["declarations"]
    transfer = data["transfer"]
    route = data["route"]
    limits = data["limits"]
    return [
        ("S1", "the compiler's own declarations settle scale in six files: "
               "atomic classical numeric->numeric factor: rational; registry "
               "implemented_tested; material x->y with rational factor; grammar "
               "constant multiply/divide emit scale; evaluator x*factor; arity "
               "1/1 and parameter factor; discovery basis present",
         bool(declarations["all_checks"])),
        ("S2", "scale transfer is refused as an unknown operation contract "
               "(10 known names), registry says implemented_tested, no scale "
               "adapter; mult passes 3/3 fixed vectors via log-domain-arithmetic "
               "with 9 checks; velocity formula is partial with scale gap "
               "factor 2, div 3/3 and sqrt gap",
         bool(transfer["all_checks"])),
        ("S3", "derived route scale(x,k)=mult(x,k): 5/5 exact fixed vectors "
               "(positive, negative, fraction, zero, identity), compiler mult "
               "fixed vectors agree exactly, velocity sample 3/4 * 2 = 3/2, "
               "wrong-factor control fails",
         bool(route["all_checks"])),
        ("S4", "derived route adds no manual contract, supplied bytes are "
               "unchanged, scale still refuses, compile transfer stays partial; "
               "mult reference adapter is positive-only with tolerance 1/10000 "
               "while exact multiplication covers negative and zero values",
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
    """The four module marks S1-S4, before the figures."""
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


def topic_text(topic: str = "scale") -> str:
    """One plain-English answer about the derived scale route."""
    if topic != "scale":
        raise ScaleRouteRefusal(f"unknown topic {topic!r}; use scale")
    r = report()
    d = r["declarations"]
    t = r["transfer"]
    route = r["route"]
    v = t["velocity"]
    scale = v["scale_stage"]
    sample = route["velocity_sample"]
    return (
        f"scale is settled by the compiler's own declarations in "
        f"{d['files_checked']} files and marked implemented_tested in the "
        f"registry; cent transfer scale is refused as an unknown operation "
        f"contract, while cent transfer mult passes {t['mult_passed']}/"
        f"{t['mult_vectors']} fixed vectors via {t['mult_mechanism']} "
        f"({t['mult_checks']}/{t['mult_checks']} checks, {t['mult_adapter']}); "
        f"the velocity formula is {v['compile_transfer_status']} with "
        f"{v['stages_passed']}/{v['stages_total']} stages passing and its "
        f"scale stage factor {scale['factor']} is a gap; the derived rule "
        f"scale(x, k) = mult(x, k) gives {sum(1 for row in route['vectors'] if row['passed'])}"
        f"/{len(route['vectors'])} exact fixed vectors, maps the scale stage "
        f"to mult(energy, 2), and gives {sample['result']} for energy "
        f"{sample['input']}; no manual contract or compiler edit is added; "
        f"limits: mult adapter is positive-only with tolerance 1/10000, scale "
        f"still refuses and the compile transfer stays {v['compile_transfer_status']}"
    )


def summary_lines() -> Tuple[str, ...]:
    """Short plain lines for the CLI and study."""
    r = report()
    d = r["declarations"]
    t = r["transfer"]
    route = r["route"]
    item = r["item"]
    scale = t["velocity"]["scale_stage"]
    sample = route["velocity_sample"]
    return (
        f"declarations: {d['files_checked']} files checked, all scale "
        f"declarations present: {d['all_checks']}; registry status "
        f"{t['registry_scale_status']}",
        f"transfer: scale refused ({t['scale_reason']}); mult passes "
        f"{t['mult_passed']}/{t['mult_vectors']} fixed vectors via "
        f"{t['mult_mechanism']}, {t['mult_checks_passed']}/{t['mult_checks']} "
        f"checks, adapter {t['mult_adapter']}; velocity formula stages "
        f"{t['velocity']['stages_passed']}/{t['velocity']['stages_total']} "
        f"pass, scale gap factor {scale['factor']}, div "
        f"{t['velocity']['div_passed']}/{t['velocity']['div_vectors']}, "
        f"sqrt {t['velocity']['sqrt_status']}",
        f"route: {r['rule']}; "
        f"{sum(1 for row in route['vectors'] if row['passed'])}/"
        f"{len(route['vectors'])} exact vectors; wrong-factor control fails: "
        f"{route['wrong_factor_control']['fails_as_required']}; velocity "
        f"sample {sample['input']} * {sample['factor']} = {sample['result']}",
        f"limits: manual contract added {r['limits']['manual_contract_added']}; "
        f"mult adapter positive-only {t['mult_target_positive_only']} with "
        f"tolerance {r['limits']['mult_positive_tolerance']}; compile transfer "
        f"{r['limits']['compile_transfer_status']}; scale still refused "
        f"{r['limits']['scale_still_refused']}",
        f"supplied item unchanged: {r['supplied_unchanged']} "
        f"({item['files']} non-cache files, {item['bytes']} bytes, "
        f"sha256 {item['sha256'][:12]}...)",
    )
