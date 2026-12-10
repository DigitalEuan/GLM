"""``glm_universal.reasoning.physical_compiler`` -- the cent compiler on the answering path.

Where this comes from
---------------------
The intake item ``cent_compiler_v12`` is a cross-domain physical compiler: it
takes one relation (the item calls it a GBP, ``pound``), decomposes it into
atomic steps (``cent``), enumerates physical implementations (``delta``),
escalates them through five fidelity layers and emits a SPICE netlist.  Its
fifteen formula wheels were absorbed earlier and answer through ``tool derive``;
the *compiler* itself was not on the answering path.

This module puts it there, as one question: **compile this formula**.  The
answer is the compiler's own payload, read out -- the atomic steps in order,
how many implementations exist and how many are delta-sigma, the cheapest one
with its components and cost, the fidelity layers it passes, the netlist, and
the certificate's checks.

What it does not do
-------------------
It does not fabricate, simulate or measure a device, and it does not claim to.
Every ranked implementation is a *declared proposal*; the compiler's own
boundary block says so, and this module repeats it in every answer rather than
letting a ranked list look like a built circuit.  The compiler runs as the
supplied program it is: nothing here re-implements it, and nothing in the
package imports its internals.

*Created 10 December 2026 (the cent round: the compiler promoted onto the
answering path, with the bar of ``studies/CENT_COMPILER_STUDY.md`` §2 declared
before any measurement).*
"""
from __future__ import annotations

import re
from typing import Any, Dict, List, Sequence, Tuple

from .. import cent_bridge

__all__ = ["CompilerRefusal", "FORMULAS", "explain", "compile_report",
           "unknown_symbols"]

#: The names a formula may use besides the GLM's own quantities.
_FUNCTIONS = frozenset({"sqrt", "abs", "exp", "log", "sin", "cos", "tan",
                        "min", "max", "pow"})

_IDENT = re.compile(r"[A-Za-z_][A-Za-z_0-9]*")

#: The formulas the report compiles: five declared relations, fixed here so the
#: figure is the same every time it is recomputed.  They span one atomic step
#: and three, and one that is delta-sigma implementable.
FORMULAS: Tuple[str, ...] = (
    "velocity = (2 * energy / mass)^(1/2)",
    "y = sqrt(5)",
    "force = mass * acceleration",
    "pressure = force / area",
    "resistance = voltage / current",
)

#: The two inputs the report must see refused.
REFUSALS: Tuple[str, ...] = ("not a formula", "velocity = (2 * energy / nonsense)^(1/2)")


class CompilerRefusal(Exception):
    """The compiler could not be asked, or refused the formula, and says why."""


def unknown_symbols(formula: str) -> Tuple[str, ...]:
    """The input names of a formula that are not quantities the GLM knows.

    The compiler accepts any name on the right-hand side -- it compiled
    ``nonsense`` as a quantity -- so the guard is the GLM's own register of
    quantities, and the target name is not checked (``y = sqrt(5)`` is a
    legitimate formula with a made-up target).
    """
    from ..wheels import derive_query
    if "=" not in formula:
        return ()
    _, _, expression = formula.partition("=")
    known = set(derive_query.known_quantities())
    names = {name for name in _IDENT.findall(expression)}
    return tuple(sorted(name for name in names
                        if name not in known and name not in _FUNCTIONS))


def _payload(formula: str, top: int = 6) -> Dict[str, Any]:
    unknown = unknown_symbols(formula)
    if unknown:
        raise CompilerRefusal(
            "the formula names " + ", ".join(unknown) + ", which is not a "
            "quantity the GLM knows; the compiler would take it as one, so it "
            "is refused here")
    try:
        return cent_bridge.compile_formula(formula, top=top)
    except cent_bridge.CentUnavailable as exc:
        raise CompilerRefusal(str(exc)) from exc
    except cent_bridge.CentError as exc:
        raise CompilerRefusal(str(exc)) from exc


def _chain(dag: Sequence[Dict[str, Any]]) -> str:
    """The atomic steps as one arrow chain, in the compiler's own order."""
    parts: List[str] = []
    for node in dag:
        inputs = ", ".join(str(name) for name in node.get("inputs") or ())
        const = node.get("const")
        if const:
            inputs = f"{inputs}, {const.get('num')}/{const.get('den')}"
        parts.append(f"{node.get('op')}({inputs}) -> {node.get('output')}")
    return " ; ".join(parts)


def explain(formula: str, top: int = 6) -> Dict[str, Any]:
    """One compilation, read out: the steps, the implementations, the netlist.

    Every figure is the compiler's; nothing is recomputed here, and nothing is
    rounded.  The boundary block travels with the answer.
    """
    payload = _payload(formula, top=top)
    dag = payload.get("dag") or []
    summary = payload.get("summary") or {}
    proposals = payload.get("proposals") or []
    spice = payload.get("spice") or {}
    netlist = str(spice.get("netlist") or "")
    lines = [line for line in netlist.splitlines() if line.strip()]
    elements = [line for line in lines
                if line[:1] in "RCLVIGEDQMFHK" and not line.startswith("*")]
    certificate = payload.get("output_certificate") or {}
    checks = certificate.get("checks") or []
    fidelity = payload.get("fidelity") or []
    top_proposal = proposals[0] if proposals else {}
    layers = (fidelity[0].get("layers") if fidelity else []) or []
    return {
        "relation": payload.get("relation"),
        "target": payload.get("target"),
        "steps": _chain(dag),
        "step_count": len(dag),
        "primitives": dict(summary.get("primitives") or {}),
        "atomic": summary.get("atomic"),
        "composite": summary.get("composite"),
        "implementations": summary.get("implementations"),
        "delta_sigma": summary.get("delta_sigma"),
        "top": {
            "rank": top_proposal.get("rank"),
            "domain": top_proposal.get("domain"),
            "carrier": top_proposal.get("carrier"),
            "delta_sigma": top_proposal.get("delta_sigma"),
            "components": list(top_proposal.get("components") or []),
            "cost": (top_proposal.get("cost") or {}).get("total"),
        },
        "fidelity": [(layer.get("layer"), layer.get("status")) for layer in layers],
        "netlist": {
            "template": spice.get("template"),
            "status": spice.get("status"),
            "detail": spice.get("detail"),
            "lines": len(lines),
            "elements": len(elements),
            "ends_with_end": bool(lines) and lines[-1].strip().upper() == ".END",
            "text": netlist,
        },
        "certificate": {
            "status": certificate.get("status"),
            "checks": [(check.get("name"), check.get("status"))
                       for check in checks],
            "gaps": [check.get("name") for check in checks
                     if check.get("status") != "pass"],
        },
        "boundary": payload.get("boundary") or {},
    }


def compile_report(formulas: Sequence[str] = FORMULAS) -> Dict[str, Any]:
    """Every line of the study's declared bar, recomputed.

    ``C1`` every declared formula compiles and its steps end at the target;
    ``C2`` the implementation counts are the compiler's own and consistent;
    ``C3`` the top proposal is the cheapest of the ranked ones; ``C4`` the
    netlist is real (non-empty, ends with ``.END``, has element lines) and the
    certificate's checks are all ``pass``; ``C5`` two runs of one formula give
    the same answer; ``C6`` a malformed formula and an unknown quantity are
    refused with the compiler's reason.
    """
    rows: List[Dict[str, Any]] = []
    compiled = 0
    ends_at_target = 0
    counts_consistent = 0
    cheapest_first = 0
    netlist_real = 0
    certificate_clean = 0
    for formula in formulas:
        try:
            answer = explain(formula)
        except CompilerRefusal as refusal:
            rows.append({"formula": formula, "refused": str(refusal)})
            continue
        compiled += 1
        payload = _payload(formula)
        dag = payload.get("dag") or []
        if dag and dag[-1].get("output") == payload.get("target"):
            ends_at_target += 1
        summary = payload.get("summary") or {}
        if (summary.get("implementations") or 0) >= 1 and (
                summary.get("delta_sigma") or 0) <= (summary.get("implementations") or 0):
            counts_consistent += 1
        totals = [(proposal.get("cost") or {}).get("total")
                  for proposal in payload.get("proposals") or []]
        if totals and totals[0] == min(totals):
            cheapest_first += 1
        net = answer["netlist"]
        if net["lines"] and net["elements"] and net["ends_with_end"]:
            netlist_real += 1
        if answer["certificate"]["checks"] and all(
                status == "pass" for _, status in answer["certificate"]["checks"]):
            certificate_clean += 1
        rows.append({
            "formula": formula,
            "target": answer["target"],
            "steps": answer["steps"],
            "step_count": answer["step_count"],
            "implementations": answer["implementations"],
            "delta_sigma": answer["delta_sigma"],
            "top": answer["top"],
            "netlist": {key: net[key] for key in
                        ("template", "status", "lines", "elements", "ends_with_end")},
            "certificate": answer["certificate"]["status"],
        })
    deterministic = 0
    if formulas:
        first = _payload(formulas[0])
        second = _payload(formulas[0])
        deterministic = int(first == second)
    refused = 0
    refusal_texts: List[str] = []
    for formula in REFUSALS:
        try:
            _payload(formula)
        except CompilerRefusal as refusal:
            refused += 1
            refusal_texts.append(str(refusal))
    #  C7: the guard the compiler does not have -- a symbol that is not a
    #  quantity the GLM knows is refused here, and the certificate's gaps are
    #  carried into the answer rather than dropped.
    guarded = 0
    for formula in ("velocity = (2 * energy / nonsense)^(1/2)",
                    "force = mass * made_up_thing"):
        try:
            _payload(formula)
        except CompilerRefusal as refusal:
            if "not a quantity the GLM knows" in str(refusal):
                guarded += 1
    gaps_carried = 0
    for formula in formulas:
        try:
            answer = explain(formula)
        except CompilerRefusal:
            continue
        if set(answer["certificate"]["gaps"]) == {
                name for name, status in answer["certificate"]["checks"]
                if status != "pass"}:
            gaps_carried += 1
    total = len(formulas)
    return {
        "formulas": list(formulas),
        "rows": rows,
        "compiled": compiled,
        "ends_at_target": ends_at_target,
        "counts_consistent": counts_consistent,
        "cheapest_first": cheapest_first,
        "netlist_real": netlist_real,
        "certificate_clean": certificate_clean,
        "deterministic": deterministic,
        "refused": refused,
        "refusal_texts": refusal_texts,
        "guarded": guarded,
        "gaps_carried": gaps_carried,
        "marks": {
            "C1": compiled == total and ends_at_target == total,
            "C2": counts_consistent == total,
            "C3": cheapest_first == total,
            "C4": netlist_real == total and certificate_clean == total,
            "C5": deterministic == 1,
            "C6": refused == len(REFUSALS),
            "C7": guarded == 2 and gaps_carried == total,
        },
        "holds": (compiled == total and ends_at_target == total
                  and counts_consistent == total and cheapest_first == total
                  and netlist_real == total and certificate_clean == total
                  and deterministic == 1 and refused == len(REFUSALS)
                  and guarded == 2 and gaps_carried == total),
    }
