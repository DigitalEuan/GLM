"""``glm_universal.reasoning.machine_composition`` -- a whole machine around an
exact route, and which of its stages actually run.

*Created 14 December 2026 (Phase 267, D23: `machine.py` read; marks MB1 to MB5
declared in §13 of `studies/CENT_WHEELS_STUDY.md` before the take).*

What it is
----------
A **machine** is a declared tree of stages around one exact route.  This module
carries the item's template and its honesty rule: a stage is either *executed*
-- the route run or the enclosure run really happened, and its exact numbers
are here -- or *declared*, with the gap named.  Coverage counts both, so a
machine never reads as more than it is.

The item's `select_core_part` chooses the core from reviewed transfer
candidates.  This tree holds no transfer engine, so the selection here is
decided by the tree's own enclosure widths: the smallest precision whose
square-root enclosure meets a declared tolerance.  A tolerance no grade meets
is refused with a gap, never weakened.

What it is not
--------------
No netlist, no fabrication, no measured device, no load is simulated.  The
item's load transducers, Spice emitter, output certificate and the four other
route machines are named in §13 as not taken.

Exact throughout (D7): integers and ``Fraction``, never a float.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from fractions import Fraction
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from .exact_interval import sqrt_q
from .route_assembly import delta_sigma_route, run_enclosure_route, run_route, sqrt_route

__all__ = [
    "SCHEMA", "GRADES", "ROUTE_KINDS", "Stage", "required_roles", "select_grade",
    "coverage", "build_route_machine", "render_text", "check",
]

SCHEMA = "glm-machine/1"

#: The precisions a core may be built at, in bits.  Declared, not searched.
GRADES: Tuple[int, ...] = (8, 16, 32, 48, 64)

#: The two routes whose machines this tree can build (§11).
ROUTE_KINDS: Tuple[str, ...] = ("delta-sigma", "sqrt-log")

#: The load boundary: which last two roles a machine carries.
_LOAD_ROLES: Dict[str, Tuple[Tuple[str, str], ...]] = {
    "electrical": (("reconstruction filter", "analog-filter"),
                   ("power buffer", "output-buffer")),
    "mechanical": (("load transducer", "load-transducer"),
                   ("load / actuator", "output-buffer")),
}

_LOAD_ALIASES = {"analog": "electrical", "electrical": "electrical",
                 "mechanical": "mechanical", "fluid": "mechanical",
                 "fluidics": "mechanical"}

#: The roles every route machine carries, route roles in the middle.
_BASE_ROLES: Tuple[Tuple[str, str], ...] = (
    ("source", "source"),
    ("anti-alias filter", "filter"),
    ("reference scaling", "constraint"),
    ("route primitive", "route-primitive"),
    ("route output", "route-output"),
    ("master clock", "timing"),
    ("supply rejection", "energy"),
)

#: The roles that the route run itself executes.
_EXECUTED = ("route primitive", "route output")


@dataclass(frozen=True)
class Stage:
    """One declared stage of a machine: executed, or declared and named."""

    role: str
    kind: str
    status: str
    detail: str = ""
    value: Any = None

    def as_dict(self) -> Dict[str, Any]:
        return {"role": self.role, "kind": self.kind, "status": self.status,
                "detail": self.detail,
                "value": _plain(self.value) if self.value is not None else None}


def _plain(value: Any) -> Any:
    """A rational, a list or a mapping as text, so nothing hides a float."""
    if isinstance(value, Fraction):
        return f"{value.numerator}/{value.denominator}"
    if isinstance(value, Mapping):
        return {str(k): _plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_plain(item) for item in value]
    return value


def required_roles(load_domain: str = "analog") -> Tuple[Tuple[str, str], ...]:
    """The roles a route machine must carry, in the item's own order."""
    load = _LOAD_ALIASES.get(str(load_domain or "").strip().lower())
    if load is None:
        raise ValueError(
            f"unknown load domain {load_domain!r}; known: "
            + ", ".join(sorted(_LOAD_ALIASES)))
    return _BASE_ROLES + _LOAD_ROLES[load]


def select_grade(tolerance: Any = Fraction(1, 1000),
                 x: Any = Fraction(2)) -> Dict[str, Any]:
    """The smallest declared precision whose square-root box meets a tolerance."""
    limit = Fraction(tolerance)
    if limit <= 0:
        raise ValueError("tolerance must be positive")
    widths = []
    for precision in GRADES:
        box = sqrt_q(Fraction(x), precision)
        widths.append((precision, box.width))
    chosen = next((precision for precision, width in widths if width <= limit),
                  None)
    return {
        "selected": chosen,
        "refused": chosen is None,
        "tolerance": limit,
        "widths": widths,
        "reason": (f"precision-{chosen} is the smallest grade whose box is "
                   f"within {limit}" if chosen is not None else
                   f"no declared grade gives a box within {limit}; the smallest "
                   f"is {widths[-1][1]} at precision-{GRADES[-1]}"),
    }


def coverage(stages: Sequence[Stage],
             required: Sequence[Tuple[str, str]]) -> Dict[str, Any]:
    """Which required roles are present, which ran, and which are missing."""
    roles = [stage.role for stage in stages]
    present = [role for role, _kind in required if role in roles]
    missing = [role for role, _kind in required if role not in roles]
    executed = [stage.role for stage in stages if stage.status == "executed"]
    declared = [stage.role for stage in stages if stage.status == "declared"]
    duplicates = sorted({role for role in roles if roles.count(role) > 1})
    return {
        "required_roles": [role for role, _kind in required],
        "present_roles": present,
        "missing_roles": missing,
        "duplicate_roles": duplicates,
        "executed_roles": executed,
        "declared_roles": declared,
        "executed": len(executed),
        "declared": len(declared),
        "total": len(required),
        "complete": not missing and not duplicates,
    }


def build_route_machine(
    route_id: str = "delta-sigma",
    *,
    load_domain: str = "analog",
    precision: Optional[int] = None,
    tolerance: Any = Fraction(1, 1000),
    samples: int = 16,
    input_value: Any = Fraction(5, 8),
) -> Dict[str, Any]:
    """Wrap one exact route in the machine template and run its core."""
    if route_id not in ROUTE_KINDS:
        raise ValueError(f"unknown route machine {route_id!r}; known: "
                         + ", ".join(ROUTE_KINDS))
    limit = Fraction(tolerance)
    gaps: List[str] = []
    core: Optional[Stage] = None
    selection: Optional[Dict[str, Any]] = None

    if route_id == "delta-sigma":
        route = delta_sigma_route()
        run = run_route(route, input_value, samples)
        core = Stage(
            "route primitive", "route-primitive",
            "executed" if run.passed else "declared",
            f"{route.name}: mean {run.mean}, error {run.error}, peak "
            f"{run.peak_integrator} against a limit of "
            f"{route.parameters['integrator_limit']}",
            {"route": route.id, "mean": run.mean, "error": run.error,
             "peak": run.peak_integrator, "tolerance": run.tolerance,
             "passed": run.passed})
        if not run.passed:
            gaps.append(f"the loop run failed: peak {run.peak_integrator} "
                        f"against the declared limit "
                        f"{route.parameters['integrator_limit']}")
    else:
        if precision is None:
            selection = select_grade(limit)
            if selection["refused"]:
                gaps.append(selection["reason"])
                precision = None
            else:
                precision = selection["selected"]
        if precision is None:
            core = Stage("route primitive", "route-primitive", "declared",
                         "no grade meets the declared tolerance", None)
        else:
            if precision not in GRADES:
                raise ValueError(f"precision must be one of {GRADES}")
            route = sqrt_route(precision=precision, tolerance=limit)
            run = run_enclosure_route(route, Fraction(2))
            core = Stage(
                "route primitive", "route-primitive",
                "executed" if run["passed"] else "declared",
                f"{route.name}: input {run['input']}, width {run['width']}, "
                f"meets the sqrt_q bracket {run['overlap']}, tolerance {limit}",
                {"route": route.id, "input": run["input"],
                 "width": run["width"], "overlap": run["overlap"],
                 "tolerance": limit, "passed": run["passed"]})
            if not run["passed"]:
                gaps.append(f"the enclosure run did not meet its bracket or its "
                            f"tolerance: width {run['width']} at precision-"
                            f"{precision}")

    stages: List[Stage] = []
    for role, kind in required_roles(load_domain):
        if role in _EXECUTED and core is not None:
            stages.append(Stage(role, kind, core.status, core.detail,
                                core.value if role == "route primitive" else None))
        elif role in _EXECUTED:
            stages.append(Stage(role, kind, "declared",
                                "the route core has no executed run", None))
        else:
            stages.append(Stage(
                role, kind, "declared",
                "declared boundary stage: this tree models no such stage and "
                "measures no load", None))

    cover = coverage(stages, required_roles(load_domain))
    ok = (cover["complete"] and (core is not None)
          and core.status == "executed")
    gaps.extend([
        "every stage outside the route is declared, not simulated: source, "
        "filters, reference scaling, clock, supply and the load boundary",
        "no load is measured and no measured device is claimed",
        "no fabrication netlist is emitted: this tree holds no fabrication "
        "layer",
    ])
    return {
        "ok": ok,
        "schema": SCHEMA,
        "id": f"machine:{route_id}",
        "route": route_id,
        "load_domain": _LOAD_ALIASES[str(load_domain).strip().lower()],
        "status": "executable-route-core" if ok else "partial",
        "precision": precision,
        "selection": selection,
        "stages": [stage.as_dict() for stage in stages],
        "coverage": cover,
        "checks": [
            {"name": "complete machine roles",
             "status": "pass" if cover["complete"] else "fail",
             "detail": f"{len(cover['present_roles'])}/"
                       f"{len(cover['required_roles'])} required roles present"},
            {"name": "executable route core",
             "status": "pass" if ok else "fail",
             "detail": ("the route ran and its own verdict passed" if ok
                        else "the route did not run or did not pass")},
            {"name": "declared load boundary",
             "status": "pass",
             "detail": f"load domain {_LOAD_ALIASES[str(load_domain).strip().lower()]} "
                       "is declared; no load is measured"},
        ],
        "gaps": list(dict.fromkeys(gaps)),
        "claim": ("a declared machine template around one executed exact route; "
                  "not a fabricated device, not a measured device, and not a "
                  "model of the declared stages"),
    }


def render_text(payload: Mapping[str, Any]) -> str:
    """The machine in a few lines, every stage counted."""
    cover = payload["coverage"]
    lines = [
        "MACHINE", "=" * 72,
        f"{payload['id']}   status: {payload['status']}   "
        f"load: {payload['load_domain']}",
        f"roles: {len(cover['present_roles'])}/{cover['total']} present, "
        f"{cover['executed']} executed, {cover['declared']} declared, "
        f"{len(cover['missing_roles'])} missing",
        f"precision: {payload['precision']}",
    ]
    for stage in payload["stages"]:
        lines.append(f"  [{stage['status']:<8}] {stage['role']}: {stage['detail']}")
    for check in payload["checks"]:
        lines.append(f"  [{check['status']:<4}] {check['name']}: {check['detail']}")
    lines.append(f"gaps: {len(payload['gaps'])}")
    for gap in payload["gaps"]:
        lines.append(f"  - {gap}")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# MB1 and MB2, declared in §13 before this run
# ---------------------------------------------------------------------------

def check() -> Dict[str, Any]:
    """The two marks of §13 that this layer carries, measured."""
    analog = build_route_machine("delta-sigma")
    mechanical = build_route_machine("delta-sigma", load_domain="mechanical")
    roots = build_route_machine("sqrt-log", tolerance=Fraction(1, 10 ** 7))
    tight = build_route_machine("sqrt-log", tolerance=Fraction(1, 10 ** 40))
    loose = select_grade(Fraction(1, 10))
    strict = select_grade(Fraction(1, 10 ** 40))

    # A planted missing role must be named, not counted.
    dropped = [stage for stage in
               [Stage(role, kind, "declared") for role, kind in
                required_roles("analog")] if stage.role != "master clock"]
    planted = coverage(dropped, required_roles("analog"))
    duplicated = coverage(
        [Stage(role, kind, "declared") for role, kind in required_roles("analog")]
        + [Stage("source", "source", "declared")], required_roles("analog"))

    executions = [stage for stage in analog["stages"]
                  if stage["status"] == "executed"]
    marks = {
        "MB1": (analog["coverage"]["complete"]
                and analog["coverage"]["total"] == 9
                and len(executions) == 2
                and {stage["role"] for stage in executions}
                == set(_EXECUTED)
                and len(mechanical["coverage"]["required_roles"]) == 9
                and mechanical["coverage"]["complete"]
                and mechanical["coverage"]["required_roles"]
                != analog["coverage"]["required_roles"]
                and planted["missing_roles"] == ["master clock"]
                and planted["complete"] is False
                and duplicated["duplicate_roles"] == ["source"]
                and duplicated["complete"] is False
                and len(analog["gaps"]) >= 3),
        "MB2": (loose["selected"] == 8 and loose["refused"] is False
                and strict["refused"] is True and strict["selected"] is None
                and strict["widths"][-1][1] > Fraction(1, 10 ** 40)
                and roots["precision"] == 32
                and roots["ok"] is True
                and tight["ok"] is False and tight["precision"] is None
                and any("no declared grade" in gap for gap in tight["gaps"])),
    }
    return {
        "marks": marks,
        "met": sum(1 for ok in marks.values() if ok),
        "analog": {"roles": analog["coverage"]["total"],
                   "executed": analog["coverage"]["executed"],
                   "declared": analog["coverage"]["declared"],
                   "executed_roles": analog["coverage"]["executed_roles"],
                   "gaps": len(analog["gaps"])},
        "mechanical_roles": mechanical["coverage"]["required_roles"],
        "selection": {"loose": loose["selected"], "strict_refused":
                      strict["refused"], "roots": roots["precision"],
                      "tight_precision": tight["precision"]},
        "planted": {"missing": planted["missing_roles"],
                    "duplicates": duplicated["duplicate_roles"]},
    }
