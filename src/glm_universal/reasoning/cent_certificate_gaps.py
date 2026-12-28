"""``glm_universal.reasoning.cent_certificate_gaps`` -- why the cent compile
certificate is partial on the square-root formula.

*Created 20 December 2026* (Phase 416, `CENT_CERTIFICATE_GAPS_STUDY.md`).

The supplied `cent_compiler_v12` item is on the answering path through
`reasoning/physical_compiler.py`.  Its five-formula report records one partial
certificate: `velocity = (2 * energy / mass)^(1/2)` has the two gaps
`validated transfer handoff` and `stage boundary contracts`.  This module
locates those gaps with the compiler's own output and its own single-operation
transfer validation, without editing the supplied item.

It distinguishes three facts that the generic gap names hide:

* `div` has a compile handoff and passes 3 of 3 fixed vectors;
* `sqrt` has no compile stage adapter mapping, but the compiler's own
  `cent transfer sqrt --validate` passes 3 of 3 vectors through
  `log-domain-sqrt`;
* `scale` has no operation contract at all, so its transfer request is refused.

Both stage boundaries are `unresolved` because those two stages carry no
declared stage interface in the compile output -- not because two declared
domains disagree.  A clean certificate cannot be claimed for the formula
without a compiler-side change, which this round does not make.

Every value on the report is an integer, a boolean, a string or ``None``; no
float is built on the path (D7).
"""
from __future__ import annotations

from .. import integrity_stream  # Last altered 28 December 2026 (T12: sha256 comes from integrity_stream)
from functools import lru_cache
from typing import Any, Dict, List, Mapping, Optional, Tuple

from .. import cent_bridge
from . import physical_compiler as pc

__all__ = [
    "TARGET_FORMULA", "CLEAN_CONTROL_FORMULA", "EXPECTED_GAPS",
    "PROBE_OPERATIONS", "CompilerGapRefusal", "item_snapshot",
    "formula_audit", "probes", "marks", "marks_report", "report",
    "summary_lines",
]

#: The one declared formula whose certificate has failed checks.
TARGET_FORMULA = "velocity = (2 * energy / mass)^(1/2)"
#: A declared formula with a clean check list, used as the empty-gap control.
CLEAN_CONTROL_FORMULA = "force = mass * acceleration"
#: The two failed check names on the square-root formula.
EXPECTED_GAPS = ("validated transfer handoff", "stage boundary contracts")
#: The single-operation transfer probes this audit runs.
PROBE_OPERATIONS = ("div", "sqrt", "scale")


class CompilerGapRefusal(Exception):
    """The compiler could not be asked, or refused the formula, and says why."""


def item_snapshot() -> Dict[str, object]:
    """Digest every non-cache supplied file under the item folder.

    The supplied item is read only.  Cache files and directories
    (``__pycache__`` and ``*.pyc``) are skipped because they are existing
    build artefacts, not supplied bytes.
    """
    root = cent_bridge.cent_directory()
    if not root.is_dir():
        raise CompilerGapRefusal(
            f"the cent compiler item is not in this checkout: {root}")
    digest = integrity_stream.sha256()
    files = 0
    total = 0
    for path in sorted(root.rglob("*")):
        if path.is_dir():
            continue
        rel = path.relative_to(root).as_posix()
        if "__pycache__" in rel.split("/") or path.suffix == ".pyc":
            continue
        data = path.read_bytes()
        files += 1
        total += len(data)
        digest.update(rel.encode("utf-8"))
        digest.update(b"\0")
        digest.update(integrity_stream.sha256(data).digest())
    return {"files": files, "bytes": total, "sha256": digest.hexdigest()}


def _raw(formula: str) -> Dict[str, Any]:
    """Compile one formula through the supplied program, guarded like `tool compile`."""
    if not cent_bridge.available():
        raise CompilerGapRefusal(
            f"the cent compiler is not in this checkout: {cent_bridge.cent_directory()}")
    unknown = pc.unknown_symbols(formula)
    if unknown:
        raise CompilerGapRefusal(
            "the formula names " + ", ".join(unknown) + ", which is not a "
            "quantity the GLM knows; the compiler would take it as one, so it "
            "is refused here")
    try:
        return cent_bridge.compile_formula(formula, top=6)
    except cent_bridge.CentUnavailable as exc:
        raise CompilerGapRefusal(str(exc)) from exc
    except cent_bridge.CentError as exc:
        raise CompilerGapRefusal(str(exc)) from exc


def _certificate_view(payload: Mapping[str, Any]) -> Dict[str, object]:
    certificate = payload.get("output_certificate") or {}
    checks = certificate.get("checks") or []
    rows = [
        {"name": str(item.get("name") or ""),
         "status": str(item.get("status") or "")}
        for item in checks
    ]
    failed = tuple(row["name"] for row in rows if row["status"] != "pass")
    return {
        "certificate_status": str(certificate.get("status") or ""),
        "certificate_clean": bool(rows) and not failed,
        "checks": rows,
        "failed_checks": list(failed),
        "gaps": list(failed),
    }


def _stage_view(payload: Mapping[str, Any]) -> Dict[str, object]:
    transfer = payload.get("transfer")
    if not isinstance(transfer, Mapping):
        return {
            "transfer_status": None,
            "transfer_reason": "",
            "operations": [],
            "transfer_operations": [],
            "stages": [],
            "composition": {
                "validated": False,
                "chain": None,
                "reason": "",
                "boundaries": [],
                "boundary_metrics": {},
            },
        }
    stages: List[Dict[str, object]] = []
    for stage in transfer.get("stages") or []:
        metrics = stage.get("metrics") or {}
        stages.append({
            "index": int(stage.get("index") or 0),
            "primitive": stage.get("primitive"),
            "operation": stage.get("operation"),
            "status": str(stage.get("status") or ""),
            "mechanism": stage.get("mechanism"),
            "target": stage.get("target"),
            "reason": str(stage.get("reason") or ""),
            "vectors": int(metrics.get("vectors") or 0),
            "passed": int(metrics.get("passed") or 0),
            "has_interface": stage.get("interface") is not None,
        })
    composition = transfer.get("composition")
    if not isinstance(composition, Mapping):
        composition = {}
    boundaries: List[Dict[str, object]] = []
    for boundary in composition.get("boundaries") or []:
        producer = boundary.get("producer") or {}
        consumer = boundary.get("consumer") or {}
        boundaries.append({
            "from_stage": int(boundary.get("from_stage") or 0),
            "to_stage": int(boundary.get("to_stage") or 0),
            "wire": boundary.get("wire"),
            "status": str(boundary.get("status") or ""),
            "validated": bool(boundary.get("validated")),
            "reason": str(boundary.get("reason") or ""),
            "producer_operation": producer.get("operation"),
            "consumer_operation": consumer.get("operation"),
            "producer_domain": producer.get("domain"),
            "consumer_domain": consumer.get("domain"),
            "checks": {str(k): bool(v)
                       for k, v in (boundary.get("checks") or {}).items()},
        })
    raw_metrics = composition.get("boundary_metrics") or {}
    boundary_metrics = {str(k): int(v) for k, v in raw_metrics.items()
                        if isinstance(v, (int, bool))}
    transfer_metrics = {str(k): int(v)
                        for k, v in (transfer.get("metrics") or {}).items()
                        if isinstance(v, (int, bool))}
    return {
        "transfer_status": transfer.get("status"),
        "transfer_reason": str(transfer.get("reason") or ""),
        "operations": [str(op) for op in (transfer.get("operations") or [])],
        "transfer_operations": [str(op) for op in
                                (transfer.get("transfer_operations") or [])],
        "transfer_metrics": transfer_metrics,
        "stages": stages,
        "composition": {
            "validated": bool(composition.get("validated")),
            "chain": composition.get("chain"),
            "reason": str(composition.get("reason") or ""),
            "boundaries": boundaries,
            "boundary_metrics": boundary_metrics,
        },
    }


def _formula_view(formula: str, payload: Mapping[str, Any]) -> Dict[str, object]:
    certificate = _certificate_view(payload)
    stage_view = _stage_view(payload)
    return {
        "formula": formula,
        "relation": payload.get("relation"),
        "target": payload.get("target"),
        **certificate,
        **stage_view,
    }


def formula_audit(formula: str = TARGET_FORMULA) -> Dict[str, object]:
    """The certificate and transfer audit for one formula, read only."""
    if not str(formula).strip():
        raise CompilerGapRefusal("give one formula to audit")
    return _formula_view(formula, _raw(formula))


def _probe(operation: str, mechanism: Optional[str] = None) -> Dict[str, object]:
    requested = mechanism
    try:
        payload = cent_bridge.transfer_validate(
            operation, target="glm-reference", mechanism=mechanism)
    except cent_bridge.CentUnavailable as exc:
        raise CompilerGapRefusal(str(exc)) from exc
    except cent_bridge.CentError as exc:
        message = str(exc)
        if "failed with exit" in message and ": " in message:
            message = message.split(": ", 1)[1]
        return {
            "operation": operation,
            "requested_mechanism": requested,
            "status": "refused",
            "ok": False,
            "mechanism": None,
            "target": None,
            "vectors": 0,
            "passed": 0,
            "reason": message,
            "certificate_status": None,
        }
    artifact = payload.get("artifact") or {}
    metrics = payload.get("metrics") or {}
    certificate = payload.get("certificate") or {}
    return {
        "operation": operation,
        "requested_mechanism": requested,
        "status": "pass" if payload.get("ok") else "fail",
        "ok": bool(payload.get("ok")),
        "mechanism": artifact.get("mechanism"),
        "target": artifact.get("target"),
        "vectors": int(metrics.get("vectors") or 0),
        "passed": int(metrics.get("passed") or 0),
        "reason": "",
        "certificate_status": certificate.get("status"),
    }


def probes() -> Dict[str, Dict[str, object]]:
    """The compiler's own direct transfer validation for the three stages."""
    return {
        "div": _probe("div", "log-domain-arithmetic"),
        "sqrt_auto": _probe("sqrt"),
        "sqrt_named": _probe("sqrt", "log-domain-sqrt"),
        "scale": _probe("scale"),
    }


@lru_cache(maxsize=1)
def _build() -> Dict[str, object]:
    if not cent_bridge.available():
        raise CompilerGapRefusal(
            f"the cent compiler is not in this checkout: {cent_bridge.cent_directory()}")
    before = item_snapshot()
    views: Dict[str, Dict[str, object]] = {}
    rows: List[Dict[str, object]] = []
    for formula in pc.FORMULAS:
        payload = _raw(formula)
        view = _formula_view(formula, payload)
        views[formula] = view
        rows.append({
            "formula": formula,
            "certificate_clean": view["certificate_clean"],
            "certificate_status": view["certificate_status"],
            "failed_checks": view["failed_checks"],
            "transfer_status": view["transfer_status"],
        })
    clean = sum(1 for row in rows if row["certificate_clean"])
    partial = [row["formula"] for row in rows if not row["certificate_clean"]]
    target = views[TARGET_FORMULA]
    control = views[CLEAN_CONTROL_FORMULA]
    probe_rows = probes()
    after = item_snapshot()
    boundaries = (target["composition"]["boundaries"]
                  if isinstance(target["composition"], Mapping) else [])
    boundary_metrics = (target["composition"]["boundary_metrics"]
                        if isinstance(target["composition"], Mapping) else {})
    stages = target["stages"]
    unmapped = [str(stage["primitive"]) for stage in stages
                if stage["operation"] is None]
    passed_stages = [str(stage["primitive"]) for stage in stages
                     if stage["status"] == "pass"]
    gap_stages = [str(stage["primitive"]) for stage in stages
                  if stage["status"] != "pass"]
    root = {
        "adapter_without_compile_mapping": (
            "sqrt" if probe_rows["sqrt_named"]["ok"]
            and "sqrt" in unmapped else None),
        "unsupported_operation": (
            "scale" if probe_rows["scale"]["status"] == "refused"
            and "scale" in unmapped else None),
        "unmapped_compile_stages": unmapped,
        "boundary_failure": (
            "the two boundaries are unresolved because the scale and sqrt "
            "stages have no declared compile stage interface; no boundary is "
            "incompatible and no domain mismatch is reported"
            if len(boundaries) == 2
            and all(boundary["status"] == "unresolved" for boundary in boundaries)
            and boundary_metrics.get("incompatible") == 0 else
            "the boundaries do not match the expected unresolved pattern"),
        "statement": (
            "the compile certificate wires only div; sqrt has a direct "
            "log-domain-sqrt adapter that passes 3 of 3 fixed vectors but no "
            "compile stage mapping, and scale has no operation contract; both "
            "stage boundaries are unresolved rather than domain mismatches, so "
            "the certificate stays partial and a clean one needs a "
            "compiler-side change"),
    }
    base: Dict[str, object] = {
        "study": "CENT_CERTIFICATE_GAPS_STUDY",
        "formula": TARGET_FORMULA,
        "clean_control_formula": CLEAN_CONTROL_FORMULA,
        "item": {"files": before["files"], "bytes": before["bytes"],
                 "sha256": before["sha256"]},
        "supplied_unchanged": before == after,
        "census": {
            "formulas": len(rows),
            "compiled": len(rows),
            "clean": clean,
            "partial": partial,
            "rows": rows,
        },
        "target": target,
        "control": {
            "formula": CLEAN_CONTROL_FORMULA,
            "certificate_clean": control["certificate_clean"],
            "failed_checks": control["failed_checks"],
            "transfer_status": control["transfer_status"],
            "boundary_count": len((control["composition"]["boundaries"]
                                   if isinstance(control["composition"], Mapping)
                                   else [])),
        },
        "stages": {
            "order": [str(stage["primitive"]) for stage in stages],
            "passed": passed_stages,
            "gaps": gap_stages,
            "count": len(stages),
        },
        "boundaries": {
            "count": len(boundaries),
            "compatible": int(boundary_metrics.get("compatible") or 0),
            "unresolved": int(boundary_metrics.get("unresolved") or 0),
            "incompatible": int(boundary_metrics.get("incompatible") or 0),
            "reasons": [str(boundary["reason"]) for boundary in boundaries],
        },
        "probes": probe_rows,
        "root_cause": root,
    }
    return base


def _marks_from(data: Mapping[str, object]) -> List[Tuple[str, str, bool]]:
    census = data["census"]
    rows = census["rows"]
    target = data["target"]
    stages = target["stages"]
    composition = target["composition"]
    boundaries = composition["boundaries"]
    metrics = composition["boundary_metrics"]
    probes = data["probes"]
    control = data["control"]
    root = data["root_cause"]
    k1 = (
        census["compiled"] == len(pc.FORMULAS) == 5
        and census["clean"] == 4
        and census["partial"] == [TARGET_FORMULA]
        and tuple(target["failed_checks"]) == EXPECTED_GAPS
    )
    k2 = (
        [stage["primitive"] for stage in stages] == ["scale", "div", "sqrt"]
        and [stage["status"] for stage in stages] == ["gap", "pass", "gap"]
        and target["transfer_status"] == "partial"
        and target["transfer_metrics"] == {"stages": 3, "passed": 1}
        and stages[1]["passed"] == 3 and stages[1]["vectors"] == 3
        and stages[1]["mechanism"] == "log-domain-arithmetic"
        and len(boundaries) == 2
        and metrics.get("compatible") == 0
        and metrics.get("unresolved") == 2
        and metrics.get("incompatible") == 0
        and all("no declared stage interface" in str(boundary["reason"])
                for boundary in boundaries)
        and all(stage["has_interface"] is False
                for stage in (stages[0], stages[2]))
    )
    k3 = (
        probes["div"]["ok"] and probes["div"]["passed"] == 3
        and probes["div"]["vectors"] == 3
        and probes["div"]["mechanism"] == "log-domain-arithmetic"
        and probes["sqrt_auto"]["ok"] and probes["sqrt_auto"]["passed"] == 3
        and probes["sqrt_auto"]["vectors"] == 3
        and probes["sqrt_auto"]["mechanism"] == "log-domain-sqrt"
        and probes["sqrt_named"]["ok"] and probes["sqrt_named"]["passed"] == 3
        and probes["sqrt_named"]["mechanism"] == "log-domain-sqrt"
        and probes["scale"]["status"] == "refused"
        and "unknown operation contract" in str(probes["scale"]["reason"])
    )
    k4 = (
        k1 and k2 and k3
        and root["adapter_without_compile_mapping"] == "sqrt"
        and root["unsupported_operation"] == "scale"
        and root["unmapped_compile_stages"] == ["scale", "sqrt"]
        and composition["validated"] is False
        and control["certificate_clean"] is True
        and control["failed_checks"] == []
        and control["transfer_status"] == "pass"
        and len(control["formula"]) > 0
    )
    return [
        ("K1", "five formulas: 4 clean, 1 partial on the square-root formula "
               "with the two named failed checks", k1),
        ("K2", "three stages (scale, div, sqrt), 1 pass and 2 gaps; 2 "
               "boundaries, 0 compatible, 2 unresolved", k2),
        ("K3", "direct transfer validation: div and sqrt pass 3/3; scale "
               "refused as an unknown operation contract", k3),
        ("K4", "root cause: sqrt has an adapter without a compile mapping, "
               "scale has no contract; boundaries are unresolved; the "
               "certificate stays partial", k4),
    ]


def marks() -> List[Tuple[str, str, bool]]:
    """The four module marks K1-K4, declared before the figures in output."""
    return _marks_from(_build())


def marks_report() -> Dict[str, object]:
    got = marks()
    return {
        "marks": len(got),
        "met": [name for name, _, ok in got if ok],
        "missed": [name for name, _, ok in got if not ok],
    }


@lru_cache(maxsize=1)
def report() -> Dict[str, object]:
    """The whole exact audit, JSON-serialisable and cached."""
    data = _build()
    got = _marks_from(data)
    met = [name for name, _, ok in got if ok]
    missed = [name for name, _, ok in got if not ok]
    out = dict(data)
    out["marks"] = {"marks": len(got), "met": met, "missed": missed}
    out["marks_detail"] = [
        {"mark": name, "statement": statement, "held": ok}
        for name, statement, ok in got
    ]
    return out


def summary_lines() -> Tuple[str, ...]:
    """Short plain lines for the tool, CLI and study."""
    r = report()
    census = r["census"]
    target = r["target"]
    probes = r["probes"]
    boundaries = r["boundaries"]
    control = r["control"]
    lines = [
        (f"five declared formulas: {census['compiled']} compiled, "
         f"{census['clean']} clean, {len(census['partial'])} partial "
         f"({', '.join(census['partial'])}) with failed checks "
         f"{', '.join(target['failed_checks'])}"),
        (f"square-root stages: {r['stages']['count']} "
         f"({', '.join(r['stages']['order'])}); "
         f"{len(r['stages']['passed'])} pass ({', '.join(r['stages']['passed'])}, "
         f"{target['stages'][1]['passed']}/{target['stages'][1]['vectors']} "
         f"fixed vectors, {target['stages'][1]['mechanism']}), "
         f"{len(r['stages']['gaps'])} gaps ({', '.join(r['stages']['gaps'])})"),
        (f"boundaries: {boundaries['count']}, {boundaries['compatible']} "
         f"compatible, {boundaries['unresolved']} unresolved, "
         f"{boundaries['incompatible']} incompatible: "
         + "; ".join(boundaries["reasons"])),
        (f"direct transfer: div {probes['div']['status']} "
         f"{probes['div']['passed']}/{probes['div']['vectors']} "
         f"({probes['div']['mechanism']}); sqrt auto {probes['sqrt_auto']['status']} "
         f"{probes['sqrt_auto']['passed']}/{probes['sqrt_auto']['vectors']} "
         f"({probes['sqrt_auto']['mechanism']}); sqrt named "
         f"{probes['sqrt_named']['mechanism']} "
         f"{probes['sqrt_named']['passed']}/{probes['sqrt_named']['vectors']}; "
         f"scale {probes['scale']['status']} ({probes['scale']['reason']})"),
        (f"clean control {control['formula']} (certificate clean "
         f"{control['certificate_clean']}, {control['transfer_status']}) has no "
         "gaps; supplied item unchanged "
         f"{r['supplied_unchanged']} ({r['item']['files']} files, "
         f"{r['item']['bytes']} bytes, sha256 {str(r['item']['sha256'])[:12]}...)"),
        r["root_cause"]["statement"],
    ]
    return tuple(lines)
