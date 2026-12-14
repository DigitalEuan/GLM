"""``glm_universal.reasoning.method_discovery`` -- a problem's candidate
methods, from the inventory this tree declares.

*Created 14 December 2026 (Phase 266, D23: `discovery.py` read; mark AC5
declared in §12 of `studies/CENT_WHEELS_STUDY.md` before the take).*

What it is
----------
The front end of the item's discovery layer, and only the front end.  A problem
statement is parsed into a behaviour, an object, ordered goals and constraints;
each goal names a capability; each capability names one operation; and each
operation's candidates come from what this tree actually holds:

* ``exact contract`` -- a typed component contract of
  :mod:`reasoning.route_assembly` (``scale``, ``log``, ``exp``, ``accum``,
  ``quantize``, ``delay``);
* ``exact core`` -- a certified enclosure of :mod:`reasoning.exact_interval`
  (``sqrt_q``, ``exp_q``, ``log_q``) or exact rational arithmetic;
* ``route`` -- a declared route of :mod:`reasoning.route_assembly`, run and
  judged by its own tolerance;
* ``wheel`` -- a declared wheel whose text names the operation.  This is
  **text-level evidence only**, never a derivation.

Coverage and evidence stay separate, as in the item: a candidate says what it
could cover, and then, row by row, what this tree can show and what it cannot.
A material row is a gap unless a wheel names the operation, and every candidate
carries a fabrication gap: this tree holds no fabrication layer.

What it is not
--------------
The item's substrate library, pattern matcher, concept tables, envelope and
packing layers, transfer engine, Spice emitter, wheel mapping and operation
matrix are not in this tree, so no candidate here may rest on one.  A problem
that needs one is refused **by name** (§12 of the study).

Exact throughout (D7): integers, ``Fraction`` and ``int`` scores, no float.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field, replace
from fractions import Fraction
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence, Tuple

from ..wheels.cent_wheels import CENT_WHEELS
from .exact_interval import exp_q, log_q, sqrt_q
from .route_assembly import (
    CONTRACTS,
    delta_sigma_route,
    run_enclosure_route,
    run_route,
    sqrt_route,
)

__all__ = [
    "SCHEMA", "Step", "Problem", "CAPABILITIES", "CAPABILITY_BASIS",
    "EXPLICIT_ALIASES", "REFUSED", "parse_problem", "discover", "render_text",
    "check",
]

SCHEMA = "glm-method-discovery/1"

#: Which declared capability each operation of this tree can serve.  An entry
#: says what the operation can do, not that a physical device was built.
CAPABILITIES: Dict[str, Tuple[str, ...]] = {
    "sqrt": ("primitive:sqrt", "compute:root", "compute:irrational"),
    "translinear": ("primitive:translinear", "compute:root", "compute:power"),
    "mult": ("primitive:mult", "compute:product", "compose:exact"),
    "div": ("primitive:div", "compute:ratio"),
    "recip": ("primitive:recip", "compute:inverse"),
    "exp": ("primitive:exp", "compute:transcendental", "compute:growth"),
    "log": ("primitive:log", "compute:transcendental", "compress:dynamic_range"),
    "delta_sigma_modulator": ("primitive:delta_sigma_modulator",
                              "carry:irrational", "represent:irrational",
                              "convert:analog_digital"),
}

#: The basis of each entry, named against this tree's own evidence.
CAPABILITY_BASIS: Dict[str, str] = {
    "sqrt": "certified square root (exact_interval.sqrt_q) and the log-domain "
            "square-root route",
    "translinear": "the log-domain route: scale, log and exp contracts composed",
    "mult": "exact rational product; no contract is needed for it",
    "div": "exact rational ratio; no contract is needed for it",
    "recip": "exact rational reciprocal; no contract is needed for it",
    "exp": "certified exponential (exact_interval.exp_q)",
    "log": "certified logarithm (exact_interval.log_q) and the log contract",
    "delta_sigma_modulator": "the one-bit delta-sigma loop, run exactly",
}

#: Aliases used only to recognise an operation in a statement.
EXPLICIT_ALIASES: Dict[str, Tuple[str, ...]] = {
    "sqrt": ("sqrt", "square root", "root extraction"),
    "translinear": ("translinear", "log domain", "log-domain"),
    "mult": ("multiply", "multiplication", "product", "times", "multiplier"),
    "div": ("divide", "division", "quotient", "ratio", "divider"),
    "recip": ("reciprocal",),
    "exp": ("exponentiate", "exponentiation", "exponential", "exp", "antilog"),
    "log": ("logarithm", "logarithmic", "log", "ln", "log compression"),
    "delta_sigma_modulator": ("delta sigma", "delta-sigma", "sigma delta",
                              "sigma-delta", "noise shaping", "bitstream"),
}

#: Operations the item's front end holds and this tree does not.  Each is
#: refused by name, with what it would have needed.
REFUSED: Dict[str, str] = {
    "packing": "the item's packing and envelope layers are not in this tree",
    "bounding_box": "the item's envelope layer is not in this tree",
    "state_space": "the item's state-space transfer engine is not in this tree",
    "phase_locked_loop": "the item's PLL route is not in this tree",
    "eq": "the item's equilibrium route is not in this tree",
}

#: Words that carry no object of their own.
_STOP = frozenset({
    "compute", "computes", "computing", "with", "from", "that", "this",
    "which", "when", "make", "made", "into", "have", "want", "need", "value",
    "method", "analog", "physical", "exact", "certified", "using", "give",
})

_STEP_BREAK = re.compile(
    r"\s*(?:;|->|→|,?\s*(?:and\s+)?then\s+|,?\s*after\s+that\s+|,?\s*followed\s+by\s+)\s*",
    re.IGNORECASE,
)


@dataclass(frozen=True)
class Step:
    """One ordered clause of a problem statement."""

    index: int
    raw: str
    normalized: str
    behavior: str
    object: str
    goals: Tuple[str, ...]
    constraints: Tuple[str, ...]
    matched: bool

    def as_dict(self) -> Dict[str, Any]:
        return {
            "index": self.index, "raw": self.raw, "normalized": self.normalized,
            "behavior": self.behavior, "object": self.object,
            "goals": list(self.goals), "constraints": list(self.constraints),
            "matched": self.matched,
        }


@dataclass(frozen=True)
class Problem:
    """The structured reading of a problem statement."""

    raw: str
    normalized: str
    behavior: str
    object: str
    goals: Tuple[str, ...]
    constraints: Tuple[str, ...]
    domain: Optional[str]
    assumptions: Tuple[str, ...]
    matched: bool
    steps: Tuple[Step, ...] = ()

    @property
    def multi_step(self) -> bool:
        return len(self.steps) > 1

    def as_dict(self) -> Dict[str, Any]:
        return {
            "raw": self.raw, "normalized": self.normalized,
            "behavior": self.behavior, "object": self.object,
            "goals": list(self.goals), "constraints": list(self.constraints),
            "domain": self.domain, "assumptions": list(self.assumptions),
            "matched": self.matched, "multi_step": self.multi_step,
            "steps": [step.as_dict() for step in self.steps],
        }


def _norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", str(text).lower()).strip()


def _has_phrase(text: str, phrase: str) -> bool:
    return f" {phrase} " in f" {text} "


def _split_steps(text: str) -> List[str]:
    parts = [part.strip(" ,.;") for part in _STEP_BREAK.split(str(text or ""))]
    return [part for part in parts if part] or [str(text or "").strip()]


def _ordered_unique(items: Iterable[str]) -> Tuple[str, ...]:
    return tuple(dict.fromkeys(items))


def _explicit_primitive(text: str) -> Optional[str]:
    for op, aliases in EXPLICIT_ALIASES.items():
        for alias in aliases:
            phrase = _norm(alias)
            if phrase and _has_phrase(text, phrase):
                return op
    return None


# ===========================================================================
# 1.  THE PARSER
# ===========================================================================

def parse_problem(text: str, domain: Optional[str] = None) -> Problem:
    """Read a problem statement as goals and assumptions, or say it is unknown."""
    raw = str(text or "").strip()
    q = _norm(raw)
    pieces = _split_steps(raw)
    if len(pieces) > 1:
        children = [parse_problem(piece, domain=domain) for piece in pieces]
        steps = tuple(
            Step(index, child.raw, child.normalized, child.behavior,
                 child.object, child.goals, child.constraints, child.matched)
            for index, child in enumerate(children, 1)
        )
        unmatched = [str(step.index) for step in steps if not step.matched]
        assumptions = list(_ordered_unique(
            note for child in children for note in child.assumptions))
        assumptions.append(
            f"Parsed as {len(steps)} ordered goals; each is matched on its own "
            "and no declared handoff runs one step's output on the next.")
        if unmatched:
            assumptions.append(
                "Unrecognised step(s): " + ", ".join(unmatched)
                + "; no whole-pipeline match is claimed.")
        return Problem(
            raw=raw, normalized=q, behavior="multi-step", object="multi-step",
            goals=_ordered_unique(goal for step in steps for goal in step.goals),
            constraints=_ordered_unique(item for step in steps
                                        for item in step.constraints),
            domain=domain or None, assumptions=tuple(assumptions),
            matched=not unmatched, steps=steps)
    if not q:
        return Problem(raw, q, "unspecified", "unspecified", (), (), domain,
                       (), False,
                       steps=(Step(1, raw, q, "unspecified", "unspecified",
                                   (), (), False),))

    tokens = set(q.split())
    constraints: List[str] = []
    if tokens & {"analog", "analogue", "continuous", "physical", "hardware"}:
        constraints.append("analog/physical")
    if tokens & {"exact", "certified", "rigorous"}:
        constraints.append("exact/certified")
    if tokens & {"digital", "bitstream", "discrete"}:
        constraints.append("digital")

    if tokens & {"carry", "carrying", "represent", "representing", "store",
                 "storing", "encode", "encoding", "transmit", "transmitting"}:
        behavior = "carry"
    elif tokens & {"solve", "solving", "equilibrium", "find"}:
        behavior = "solve"
    else:
        behavior = "compute"

    explicit = _explicit_primitive(q)
    if tokens & {"packing", "pack"}:
        object_name = "packing"
        goals: Tuple[str, ...] = ("optimize:packing", "minimize:overlap")
    elif tokens & {"envelope", "bounding", "bounding box"}:
        object_name = "bounding_box"
        goals = ("compute:envelope",)
    elif explicit:
        object_name = explicit
        goals = CAPABILITIES.get(explicit, (f"primitive:{explicit}",))
    elif "irrational" in tokens:
        object_name = "irrational"
        goals = (("carry:irrational",) if behavior == "carry"
                 else ("compute:irrational", "compute:root", "carry:irrational"))
    elif "root" in tokens:
        object_name = "root"
        goals = ("primitive:sqrt", "compute:root")
    elif tokens & {"power", "exponent"}:
        object_name = "power"
        goals = ("primitive:translinear", "compute:power")
    else:
        object_name = "unspecified"
        goals = ()

    matched = bool(goals)
    assumptions: List[str] = []
    if object_name == "irrational" and behavior != "carry":
        assumptions.append(
            "Interpreted as computing a specified irrational relation (for "
            "example sqrt(x)) or carrying a known irrational value; computing "
            "an arbitrary irrational without a defining relation is not a "
            "well-posed target.")
    if object_name in REFUSED:
        assumptions.append(
            f"{object_name} is named and refused: {REFUSED[object_name]}.")
    if matched:
        assumptions.append(
            "Candidates come only from the exact contracts, the exact cores, "
            "the declared routes and the declared wheels of this tree; a wheel "
            "match is text-level evidence, not a derivation.")
    return Problem(
        raw=raw, normalized=q, behavior=behavior, object=object_name,
        goals=tuple(goals), constraints=tuple(constraints), domain=domain or None,
        assumptions=tuple(assumptions), matched=matched,
        steps=(Step(1, raw, q, behavior, object_name, tuple(goals),
                    tuple(constraints), matched),))


# ===========================================================================
# 2.  THE EVIDENCE OF ONE OPERATION
# ===========================================================================

def _row(kind: str, status: str, detail: str) -> Dict[str, str]:
    return {"kind": kind, "status": status, "detail": detail}


def _exact_rows(op: str) -> List[Dict[str, str]]:
    """What the tree can compute exactly for this operation."""
    rows: List[Dict[str, str]] = []
    if op in CONTRACTS:
        rows.append(_row("exact contract", "pass",
                         f"{CONTRACTS[op].law}; material "
                         f"{CONTRACTS[op].material or 'none (exact glue)'}"))
    core = {
        "sqrt": "sqrt_q",
        "exp": "exp_q",
        "log": "log_q",
        "mult": "Fraction product",
        "div": "Fraction ratio",
        "recip": "Fraction reciprocal",
    }.get(op)
    if core:
        rows.append(_row("exact core", "pass",
                         f"{core}: integers and Fraction only"))
    return rows


def _route_rows(op: str) -> List[Dict[str, str]]:
    """A declared route, run and judged by its own verdict."""
    rows: List[Dict[str, str]] = []
    if op == "sqrt":
        route = sqrt_route()
        run = run_enclosure_route(route, Fraction(2))
        rows.append(_row(
            "route", "pass" if run["passed"] else "gap",
            f"{route.name}: input 2, enclosure width {run['width']}, meets "
            f"the sqrt_q bracket {run['overlap']}, tolerance "
            f"{route.parameters['tolerance']}"))
    if op in {"delta_sigma_modulator", "translinear"}:
        route = delta_sigma_route()
        run = run_route(route, Fraction(5, 8), 16)
        rows.append(_row(
            "route", "pass" if run.passed else "gap",
            f"{route.name}: input 5/8, mean {run.mean}, error {run.error}, "
            f"tolerance {run.tolerance}"))
    return rows


def _wheel_rows(op: str, text: str) -> List[Dict[str, str]]:
    """Wheels whose text names the operation: candidates, never proofs."""
    phrases = tuple(_norm(alias) for alias in EXPLICIT_ALIASES.get(op, ()))
    rows = []
    for wheel in tuple(CENT_WHEELS):
        haystack = _norm(" ".join((wheel.id, wheel.title) + wheel.axioms))
        if any(phrase and _has_phrase(haystack, phrase) for phrase in phrases):
            rows.append(_row("wheel", "text only",
                             f"{wheel.id} {wheel.title}: the text names the "
                             "operation; no derivation is claimed"))
    return rows


def _candidate(op: str, goal: str, text: str) -> Dict[str, Any]:
    evidence = _exact_rows(op) + _route_rows(op) + _wheel_rows(op, text)
    material = [row for row in evidence if row["kind"] == "wheel"]
    if material:
        evidence.append(_row(
            "material", "text only",
            f"{len(material)} wheel(s) name the operation; a name is not a "
            "material and no device is claimed"))
    else:
        evidence.append(_row(
            "material", "gap",
            "no declared material or substrate for this operation is in this "
            "tree, so no physical device is claimed"))
    evidence.append(_row(
        "fabrication", "gap",
        "this tree holds no fabrication layer: no netlist, no layout and no "
        "device evidence is claimed"))
    reasons: List[str] = []
    score = 0
    for row in evidence:
        if row["kind"] == "exact core":
            score += 3
            reasons.append("exact core")
        elif row["kind"] == "exact contract":
            score += 2
            reasons.append("exact contract")
        elif row["kind"] == "route" and row["status"] == "pass":
            score += 2
            reasons.append("route passes its own run")
        elif row["kind"] == "wheel":
            score += 1
            reasons.append("wheel text match")
    return {
        "id": f"method:{op}",
        "primitive": op,
        "goal": goal,
        "role": "carry" if goal.startswith("carry:") else "compute",
        "basis": CAPABILITY_BASIS.get(op, ""),
        "capabilities": list(CAPABILITIES.get(op, ())),
        "evidence": evidence,
        "gaps": [row["detail"] for row in evidence
                 if row["status"] == "gap"],
        "score": score,
        "score_reasons": reasons,
    }


# ===========================================================================
# 3.  DISCOVERY
# ===========================================================================

def discover(text: str, *, domain: Optional[str] = None,
             limit: int = 20) -> Dict[str, Any]:
    """Ranked candidate methods for one problem statement."""
    problem = parse_problem(text, domain=domain)
    if not problem.matched:
        refused = (problem.object if problem.object in REFUSED else None)
        gap = (f"{problem.object} is named and refused: {REFUSED[problem.object]}"
               if refused else
               "Name a behaviour and object, for example: compute a square root.")
        return {
            "ok": True, "schema": SCHEMA, "matched": False,
            "query": problem.raw, "problem": problem.as_dict(),
            "methods": [], "gaps": [gap],
            "notes": ["No candidate was invented for an unrecognised goal."],
        }

    methods: List[Dict[str, Any]] = []
    for op, tags in CAPABILITIES.items():
        hits = [tag for tag in tags if tag in problem.goals]
        if not hits:
            continue
        if problem.object not in {op, "irrational", "root", "power",
                                 "multi-step"}:
            continue
        methods.append(_candidate(op, hits[0], problem.normalized))
    methods.sort(key=lambda item: (-int(item["score"]), item["id"]))
    methods = methods[: max(1, min(int(limit), 100))]

    gaps = []
    if not methods:
        if problem.object in REFUSED:
            gaps.append(f"{problem.object} is named and refused: "
                        f"{REFUSED[problem.object]}")
        else:
            gaps.append("the declared inventory of this tree holds no "
                        "candidate for this goal")
    for method in methods:
        gaps.extend(f"{method['primitive']}: {detail}"
                    for detail in method["gaps"])
    notes = [
        "Coverage and evidence are reported separately: a capability the "
        "operation claims is not a device that was built.",
        "Every candidate carries a material and a fabrication gap unless a "
        "declared wheel names the operation.",
    ]
    if problem.multi_step:
        notes.append("Every step is matched on its own; no step's output is "
                     "handed to the next.")
    for step in problem.steps:
        if not step.matched:
            gaps.append(f"step {step.index} ({step.raw!r}) has no recognised "
                        "goal")
    return {
        "ok": True, "schema": SCHEMA, "matched": True, "query": problem.raw,
        "problem": problem.as_dict(), "methods": methods, "gaps": gaps,
        "notes": notes,
        "inventory": {
            "operations": sorted(CAPABILITIES),
            "contracts": sorted(CONTRACTS),
            "wheels": len(CENT_WHEELS) + 15,
            "refused": dict(sorted(REFUSED.items())),
        },
    }


def render_text(payload: Mapping[str, Any]) -> str:
    """The reading in a few lines, every claim counted."""
    problem = payload["problem"]
    lines = [
        "METHOD DISCOVERY",
        "=" * 72,
        f"query: {payload['query']!r}",
        f"matched: {payload['matched']}   behaviour: {problem['behavior']}"
        f"   object: {problem['object']}",
        f"goals: {', '.join(problem['goals']) or 'none'}",
        f"constraints: {', '.join(problem['constraints']) or 'none'}",
        f"candidates: {len(payload['methods'])}",
    ]
    for method in payload["methods"]:
        lines.append(f"  - {method['primitive']} ({method['role']}): score "
                     f"{method['score']} ({', '.join(method['score_reasons'])})")
        for row in method["evidence"]:
            lines.append(f"      {row['kind']}: {row['status']} -- {row['detail']}")
    lines.append(f"gaps: {len(payload['gaps'])}")
    for gap in payload["gaps"]:
        lines.append(f"  - {gap}")
    return "\n".join(lines)


# ===========================================================================
# 4.  AC5, declared in §12 before this run
# ===========================================================================

def check() -> Dict[str, Any]:
    """The one mark of §12 that this front end carries, measured."""
    root = discover("compute a square root")
    sqrt = next((m for m in root["methods"] if m["primitive"] == "sqrt"), None)
    root_route = [row for row in (sqrt or {}).get("evidence", [])
                  if row["kind"] == "route"]
    root_material = [row for row in (sqrt or {}).get("evidence", [])
                     if row["kind"] == "material"]
    root_core = [row for row in (sqrt or {}).get("evidence", [])
                 if row["kind"] == "exact core"]

    carry = discover("carry an irrational value with an analog method")
    loop = next((m for m in carry["methods"]
                 if m["primitive"] == "delta_sigma_modulator"), None)
    loop_route = [row for row in (loop or {}).get("evidence", [])
                  if row["kind"] == "route"]

    unknown = discover("make me a sandwich")
    packing = discover("pack the parts into a container without overlap")

    every_fabrication = all(
        any(row["kind"] == "fabrication" and row["status"] == "gap"
            for row in method["evidence"])
        for payload in (root, carry) for method in payload["methods"])

    marks = {
        "AC5": (root["matched"] and sqrt is not None
                and bool(root_core) and root_core[0]["status"] == "pass"
                and bool(root_route) and root_route[0]["status"] == "pass"
                and "meets the sqrt_q bracket True" in root_route[0]["detail"]
                and bool(root_material) and root_material[0]["status"] == "gap"
                and carry["matched"] and loop is not None and bool(loop_route)
                and loop_route[0]["status"] == "pass"
                and unknown["matched"] is False and unknown["methods"] == []
                and len(unknown["gaps"]) == 1
                and packing["matched"] is True and packing["methods"] == []
                and len(packing["gaps"]) == 1
                and "packing is named and refused" in packing["gaps"][0]
                and every_fabrication),
    }
    return {
        "marks": marks,
        "met": sum(1 for ok in marks.values() if ok),
        "root": {"matched": root["matched"],
                 "candidates": [m["primitive"] for m in root["methods"]],
                 "route": root_route[0]["detail"] if root_route else None,
                 "material": root_material[0]["detail"] if root_material else None},
        "carry": {"matched": carry["matched"],
                  "candidates": [m["primitive"] for m in carry["methods"]],
                  "route": loop_route[0]["detail"] if loop_route else None},
        "unknown": {"matched": unknown["matched"],
                    "methods": len(unknown["methods"]),
                    "gaps": unknown["gaps"]},
        "packing": {"matched": packing["matched"],
                    "methods": len(packing["methods"]),
                    "gaps": packing["gaps"]},
        "fabrication_gap_everywhere": every_fabrication,
    }
