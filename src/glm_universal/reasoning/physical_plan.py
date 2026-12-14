"""``glm_universal.reasoning.physical_plan`` -- a reference netlist and a
floorplan for one exact route, every value the route's own rational.

*Created 14 December 2026 (Phase 268, D23: `physical.py` read; marks PC1 to PC5
declared in §14 of `studies/CENT_WHEELS_STUDY.md` before the take).*

What it is
----------
The item's `physical.py` takes a *selected* design and emits three artifacts:
the exact device values mapped onto a declared reference topology, a SPICE-shaped
deck, and a stage floorplan on a declared grid.  This module carries that layer
for the two routes this tree holds.

* The declared design point is data, one row per route (:data:`DEVICE`), taken
  from the item's own binding: ``V_ref = 1``, ``R_in = 100000 ohm``,
  ``C_int = 1 nF``, ``f_clock = 10 kHz`` for the loop; ``R_in = R_out = 1000
  ohm``, ``I_s = 1 nA``, ``T = 300 K`` for the log-domain root.  The thermal
  voltage comes from :mod:`reasoning.device_budget`, not a second copy (D21).
* Every part value is a ``Fraction`` read from that row, or a run number mapped
  through it -- the loop's peak integrator becomes ``V_int_peak``.  A part that
  is not a declared scalar is refused, never rounded.
* The SPICE fields are **renderings**, not a second source: each is the exact
  value written as a decimal by integer arithmetic, truncated at the last place,
  so re-reading it is within one last place of the exact number.
* The floorplan is a declared schematic grid, not millimetres.  No footprint,
  stackup, copper, parasitic or thermal row is here: that is
  :mod:`reasoning.fabrication_plan`, the next layer.

What it is not
--------------
No simulator validated the deck.  No vendor model, no measured part, no BOM and
no tolerance distribution.  The item's `design.solve_route` is not called: the
tree selects a route and a precision through :mod:`reasoning.design_front` and
:mod:`reasoning.machine_composition`, so a second selection would be a second
source for one answer (D21).

Exact throughout (D7): integers and ``Fraction``, never a float.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from .device_budget import thermal_voltage
from .exact_forms import decimal
from .route_assembly import (delta_sigma_route, run_enclosure_route, run_route,
                             sqrt_route)

__all__ = [
    "SCHEMA", "LAYOUT_SCHEMA", "IDEAL_GAIN", "DEVICE", "ROUTE_KEYS", "Part",
    "Net", "Block", "Layout", "Plan", "decimal", "build_physical",
    "render_text", "structure_gaps", "check",
]

SCHEMA = "glm-physical-plan/1"
LAYOUT_SCHEMA = "glm-floorplan/1"

#: The routes this layer can emit a reference topology for (§11, §13).
ROUTE_KEYS: Tuple[str, ...] = ("delta-sigma", "sqrt-log")

#: The declared ideal gain of a behavioral amplifier block, V/V.
IDEAL_GAIN: Fraction = Fraction(1_000_000)

#: The declared design point of each route, in the item's own numbers.
#: ``None`` is never used: a quantity the row does not carry is not invented.
DEVICE: Dict[str, Dict[str, Fraction]] = {
    "delta-sigma": {
        "V_ref": Fraction(1),
        "R_in": Fraction(100_000),
        "C_int": Fraction(1, 10 ** 9),
        "f_clock": Fraction(10_000),
        "V_lsb": Fraction(1),
        "V_threshold": Fraction(1, 2),
        "V_offset": Fraction(1, 200),
        "V_int_limit": Fraction(8),
        "V_supply": Fraction(9),
        "I_in_fs": Fraction(1, 100_000),
    },
    "sqrt-log": {
        "V_ref": Fraction(1),
        "R_in": Fraction(1000),
        "R_out": Fraction(1000),
        "I_s": Fraction(1, 10 ** 9),
        "temperature": Fraction(300),
    },
}

#: The stage order each route's floorplan uses, in the item's own order.
STAGES: Dict[str, Tuple[str, ...]] = {
    "delta-sigma": ("input", "integrator", "quantizer", "feedback"),
    "sqrt-log": ("input", "logger", "half_gain", "antilog"),
}

#: The part kinds this layer can emit, and the nodes each one takes.
NODE_COUNTS: Dict[str, int] = {
    "voltage-source": 2,
    "resistor": 2,
    "capacitor": 2,
    "vcvs": 4,
    "behavioral-voltage": 2,
    "behavioral-current": 2,
}


class PlanError(ValueError):
    """A part, a route or a value is refused, with the reason."""


@dataclass(frozen=True)
class Part:
    """One emitted reference component or declared behavioral block."""

    ref: str
    kind: str
    nodes: Tuple[str, ...]
    role: str
    value: Optional[Fraction] = None
    unit: str = ""
    expression: Optional[str] = None
    note: str = ""

    def __post_init__(self) -> None:
        if self.kind not in NODE_COUNTS:
            raise PlanError(f"no declared part kind {self.kind!r}; known: "
                            + ", ".join(NODE_COUNTS))
        if len(self.nodes) != NODE_COUNTS[self.kind]:
            raise PlanError(f"part {self.ref!r} of kind {self.kind!r} takes "
                            f"{NODE_COUNTS[self.kind]} nodes, not {len(self.nodes)}")
        if self.value is not None and not isinstance(self.value, Fraction):
            raise PlanError(f"part {self.ref!r}: a value must be an exact "
                            f"Fraction, not {self.value!r}")
        if self.value is None and not self.expression:
            raise PlanError(f"part {self.ref!r} carries neither a value nor a "
                            f"declared expression")

    @property
    def value_text(self) -> Optional[str]:
        return None if self.value is None else decimal(self.value, 15)

    def spice_line(self) -> str:
        """The part as one SPICE line, or a refusal naming what is missing."""
        if not self.ref or not self.ref[0].isalpha():
            raise PlanError(f"invalid SPICE reference {self.ref!r}")
        if self.kind == "voltage-source":
            return f"{self.ref} {' '.join(self.nodes)} DC {self.value_text}"
        if self.kind in ("resistor", "capacitor"):
            return f"{self.ref} {' '.join(self.nodes)} {self.value_text}"
        if self.kind == "vcvs":
            return (f"{self.ref} {' '.join(self.nodes)} {self.value_text}")
        if self.kind == "behavioral-voltage":
            return f"{self.ref} {' '.join(self.nodes)} V={self.expression}"
        return f"{self.ref} {' '.join(self.nodes)} I={self.expression}"

    def as_dict(self) -> Dict[str, Any]:
        return {"ref": self.ref, "kind": self.kind, "role": self.role,
                "nodes": list(self.nodes),
                "value": (None if self.value is None else
                          f"{self.value.numerator}/{self.value.denominator}"),
                "value_text": self.value_text,
                "unit": self.unit, "expression": self.expression,
                "note": self.note, "spice_line": self.spice_line()}


@dataclass(frozen=True)
class Net:
    """A net and the part pins that touch it."""

    name: str
    kind: str
    connections: Tuple[str, ...]

    def as_dict(self) -> Dict[str, Any]:
        return {"name": self.name, "kind": self.kind,
                "connections": list(self.connections)}


@dataclass(frozen=True)
class Block:
    """One stage rectangle on the declared schematic grid."""

    stage: str
    x: int
    y: int
    width: int
    height: int
    parts: Tuple[str, ...]

    def as_dict(self) -> Dict[str, Any]:
        return {"stage": self.stage, "x": self.x, "y": self.y,
                "width": self.width, "height": self.height,
                "parts": list(self.parts)}


@dataclass(frozen=True)
class Layout:
    """A stage floorplan on a declared grid, not physical geometry."""

    unit: str
    width: int
    height: int
    blocks: Tuple[Block, ...]
    links: Tuple[Tuple[str, str, str], ...]
    gaps: Tuple[str, ...]

    def as_dict(self) -> Dict[str, Any]:
        return {"schema": LAYOUT_SCHEMA, "coordinate_unit": self.unit,
                "canvas": {"width": self.width, "height": self.height},
                "blocks": [block.as_dict() for block in self.blocks],
                "links": [{"net": net, "from": left, "to": right}
                          for net, left, right in self.links],
                "gaps": list(self.gaps)}

    def render_text(self) -> str:
        lines = ["Schematic floorplan (declared grid units, not mm)",
                 f"  canvas {self.width} x {self.height}"]
        for block in self.blocks:
            lines.append(f"  {block.stage:<12} x={block.x:<4} y={block.y:<4} "
                         f"{block.width}x{block.height}  "
                         f"parts={', '.join(block.parts) or '(none)'}")
        for net, left, right in self.links:
            lines.append(f"  link {net}: {left} -> {right}")
        return "\n".join(lines)


@dataclass(frozen=True)
class Plan:
    """The reference artifacts of one route: parts, nets, deck, floorplan."""

    route: str
    route_name: str
    route_id: str
    topology: str
    parts: Tuple[Part, ...]
    nets: Tuple[Net, ...]
    spice: str
    layout: Layout
    checks: Tuple[Mapping[str, str], ...]
    metrics: Mapping[str, Any]
    gaps: Tuple[str, ...]

    @property
    def status(self) -> str:
        return ("reference topology; not fabrication-ready"
                if all(row["status"] == "pass" for row in self.checks)
                else "reference topology; gaps named")

    def as_dict(self) -> Dict[str, Any]:
        return {"schema": SCHEMA, "status": self.status, "route": self.route,
                "route_name": self.route_name, "route_id": self.route_id,
                "topology": self.topology,
                "metrics": {key: (decimal(value) if isinstance(value, Fraction)
                                  else value)
                            for key, value in self.metrics.items()},
                "parts": [part.as_dict() for part in self.parts],
                "nets": [net.as_dict() for net in self.nets],
                "spice": self.spice, "layout": self.layout.as_dict(),
                "checks": [dict(row) for row in self.checks],
                "gaps": list(self.gaps),
                "claim": ("a reference topology and a declared floorplan; not "
                          "a fabricated, simulator-validated or measured device")}

    def render_text(self) -> str:
        lines = ["=" * 78, "REFERENCE NETLIST AND FLOORPLAN", "=" * 78,
                 f"Route: {self.route_name} ({self.route})",
                 f"Status: {self.status}", "", "Parts"]
        for part in self.parts:
            value = part.expression or part.value_text or "-"
            lines.append(f"  {part.ref:<6} {part.role:<11} {part.kind:<20} "
                         f"{value:>24} {part.unit:<7} {'/'.join(part.nodes)}")
        lines.extend(("", "Nets"))
        for net in self.nets:
            lines.append(f"  {net.name:<10} {net.kind:<8} "
                         f"{', '.join(net.connections)}")
        lines.extend(("", "Reference SPICE deck", self.spice.rstrip(), "",
                      self.layout.render_text(), "", "Checks"))
        for row in self.checks:
            lines.append(f"  [{row['status']:<4}] {row['name']}: {row['detail']}")
        lines.extend(("", "Remaining gaps"))
        for gap in self.gaps:
            lines.append(f"  - {gap}")
        return "\n".join(lines)


def _nets(parts: Sequence[Part]) -> Tuple[Net, ...]:
    """Every node, the pins on it, and its declared role."""
    connections: Dict[str, List[str]] = {}
    for part in parts:
        for index, node in enumerate(part.nodes, start=1):
            connections.setdefault(node, []).append(f"{part.ref}.{index}")
    nets: List[Net] = []
    for name in sorted(connections, key=lambda item: (item != "0", item)):
        kind = "ground" if name == "0" else "digital" if name == "level" else "analog"
        nets.append(Net(name, kind, tuple(connections[name])))
    return tuple(nets)


def _layout(stages: Sequence[str], parts: Sequence[Part],
            nets: Sequence[Net]) -> Layout:
    blocks = tuple(
        Block(stage=stage, x=20 + index * 180, y=20, width=160, height=80,
              parts=tuple(sorted(part.ref for part in parts
                                 if part.role == stage)))
        for index, stage in enumerate(stages))
    links: List[Tuple[str, str, str]] = []
    seen = set()
    for net in nets:
        if net.name == "0":
            continue
        touched: List[str] = []
        for part in parts:
            if net.name in part.nodes and part.role not in touched:
                touched.append(part.role)
        for left, right in zip(touched, touched[1:]):
            key = (net.name, left, right)
            if left != right and key not in seen:
                seen.add(key)
                links.append(key)
    gaps = ("declared schematic grid units, not millimetres or PCB coordinates",
            "no footprints, package parasitics, thermal placement or DRC",
            "a stage-level intent only; it is not a placed or routed board")
    return Layout(unit="declared schematic grid unit; not mm",
                  width=40 + len(stages) * 180, height=120,
                  blocks=blocks, links=tuple(links), gaps=gaps)


def _delta_parts(device: Mapping[str, Fraction],
                 input_value: Fraction) -> Tuple[Part, ...]:
    v_in = device["V_ref"] * input_value
    return (
        Part("VIN", "voltage-source", ("in", "0"), "input", v_in, "V",
             note="declared input value V_ref*x"),
        Part("RIN", "resistor", ("in", "sum"), "integrator", device["R_in"], "ohm"),
        Part("CINT", "capacitor", ("sum", "int"), "integrator",
             device["C_int"], "F"),
        Part("EINT", "vcvs", ("int", "0", "sum", "0"), "integrator", IDEAL_GAIN,
             "V/V", note="ideal integrating block; the gain is a declared value"),
        Part("VTH", "voltage-source", ("thr", "0"), "quantizer",
             device["V_threshold"], "V"),
        Part("VOFF", "voltage-source", ("off", "0"), "quantizer",
             device["V_offset"], "V"),
        Part("BQ", "behavioral-voltage", ("level", "0"), "quantizer",
             expression="IF(V(int)>=V(thr)+V(off),1,0)",
             note="ideal comparator; clock, metastability and jitter not modeled"),
        Part("VREF", "voltage-source", ("ref", "0"), "feedback",
             device["V_ref"], "V"),
        Part("RFB", "resistor", ("fb", "sum"), "feedback", device["R_in"], "ohm"),
        Part("BFB", "behavioral-voltage", ("fb", "0"), "feedback",
             expression="IF(V(level)>0.5,V(ref),0)",
             note="ideal one-bit feedback; switch resistance not modeled"),
    )


def _log_parts(device: Mapping[str, Fraction], input_value: Fraction,
               root_hi: Fraction) -> Tuple[Part, ...]:
    v_in = device["V_ref"] * input_value
    v_t = thermal_voltage(device["temperature"])
    i_s = decimal(device["I_s"], 18)
    v_t_text = decimal(v_t, 18)
    return (
        Part("VIN", "voltage-source", ("in", "0"), "input", v_in, "V",
             note="declared input voltage V_ref*x"),
        Part("RIN", "resistor", ("in", "log"), "logger", device["R_in"], "ohm"),
        Part("BLOG", "behavioral-current", ("log", "0"), "logger",
             expression=f"{i_s}*exp(V(log)/{v_t_text})",
             unit="A", note="ideal exponential junction I=I_s*exp(V/V_T)"),
        Part("EDIV", "vcvs", ("half", "0", "log", "0"), "half_gain",
             Fraction(1, 2), "V/V", note="ideal equal-resistor divider"),
        Part("BANTI", "behavioral-current", ("0", "out"), "antilog",
             expression=f"{i_s}*exp(V(half)/{v_t_text})",
             unit="A", note="ideal antilog junction; no saturation"),
        Part("ROUT", "resistor", ("out", "0"), "antilog", device["R_out"], "ohm",
             note=f"the route's own enclosure gives |V_out| <= {decimal(root_hi)} V"),
    )


def _deck(route_key: str, route_id: str, parts: Sequence[Part]) -> str:
    lines = ["* ============================================================",
             "* glm physical plan - reference topology netlist",
             "* NOT A FABRICATION NETLIST",
             f"* route: {route_id}",
             "* exact rational values stay in the JSON payload;",
             "* SPICE fields are deterministic decimal renderings.",
             "* ============================================================", ""]
    lines.extend(part.spice_line() for part in parts)
    lines.append("")
    if route_key == "delta-sigma":
        lines.extend((".OP", ".TRAN 1e-4 1e-3", ".PRINT TRAN V(level)"))
    else:
        lines.extend((".OP", ".PRINT DC V(out)"))
    lines.append(".END")
    return "\n".join(lines) + "\n"


def structure_gaps(parts: Sequence[Part],
                   stages: Sequence[str]) -> List[str]:
    """The structural faults of a part list, each named; empty when sound."""
    refs = [part.ref for part in parts]
    gaps: List[str] = []
    duplicates = sorted({ref for ref in refs if refs.count(ref) > 1})
    if duplicates:
        gaps.append(f"duplicate references: {duplicates}")
    unknown = sorted({part.role for part in parts if part.role not in stages})
    if unknown:
        gaps.append(f"parts with no stage role: {unknown}")
    empty = sorted({part.ref for part in parts if not part.nodes})
    if empty:
        gaps.append(f"parts with no nodes: {empty}")
    return gaps


def build_physical(route_key: str = "delta-sigma", *,
                   input_value: Any = Fraction(1, 2),
                   samples: int = 16,
                   precision: int = 16) -> Plan:
    """Emit a reference netlist and floorplan for one route."""
    if route_key not in ROUTE_KEYS:
        raise PlanError(f"no physical emitter for route {route_key!r}; known: "
                        + ", ".join(ROUTE_KEYS))
    x = Fraction(input_value)
    device = DEVICE[route_key]
    stages = STAGES[route_key]
    gaps: List[str] = []

    if route_key == "delta-sigma":
        route = delta_sigma_route()
        run = run_route(route, x, samples)
        peak = run.peak_integrator
        parts = _delta_parts(device, x)
        metrics: Dict[str, Any] = {
            "input": x, "mean": run.mean, "error": run.error,
            "peak": peak, "passed": run.passed,
            "V_int_peak": device["V_ref"] * peak,
            "V_int_limit": device["V_int_limit"],
        }
        if not run.passed:
            gaps.append(f"the loop run failed: peak {peak} against its limit "
                        f"{route.parameters['integrator_limit']}")
    else:
        route = sqrt_route(precision=precision)
        run = run_enclosure_route(route, x)
        box = run["root"]
        parts = _log_parts(device, x, box.hi)
        metrics = {"input": x, "width": run["width"],
                   "root_lo": box.lo, "root_hi": box.hi,
                   "overlap": run["overlap"], "passed": run["passed"]}
        if not run["passed"]:
            gaps.append(f"the enclosure run did not pass: width {run['width']}")

    nets = _nets(parts)
    layout = _layout(stages, parts, nets)
    spice = _deck(route_key, route.id, parts)
    faults = structure_gaps(parts, stages)
    roles = [stage for stage in stages[1:]]

    checks: List[Mapping[str, str]] = [
        {"name": "Selected route", "status": "pass",
         "detail": f"{route.name} ({route.id}) on the declared design point"},
        {"name": "Exact part values", "status": "pass",
         "detail": f"{len(parts)} parts carry an exact Fraction or a declared "
                   f"behavioral expression"},
        {"name": "Run mapping", "status": "pass" if bool(metrics["passed"])
         else "gap",
         "detail": (f"the run's numbers map onto the parts: "
                    + (f"V_int_peak {decimal(metrics['V_int_peak'])} V against "
                       f"{decimal(metrics['V_int_limit'])} V"
                       if route_key == "delta-sigma" else
                       f"root in [{decimal(metrics['root_lo'])}, "
                       f"{decimal(metrics['root_hi'])}]"))},
        {"name": "Net and reference structure",
         "status": "pass" if not faults else "gap",
         "detail": ("unique references, non-empty nodes, every part on a "
                    "declared stage" if not faults else "; ".join(faults))},
        {"name": "Floorplan assignment",
         "status": "pass" if all(block.parts for block in layout.blocks)
         else "gap",
         "detail": ", ".join(f"{block.stage}={len(block.parts)}"
                            for block in layout.blocks)},
        {"name": "Route roles",
         "status": "pass" if set(component.role for component in route.components)
         <= set(roles) else "gap",
         "detail": "every route component has a stage block"},
        {"name": "SPICE emission",
         "status": "pass" if ".END" in spice else "gap",
         "detail": "a SPICE-shaped reference deck was emitted; it has not been "
                   "simulator-validated"},
        {"name": "Fabrication geometry", "status": "gap",
         "detail": "no footprint, stackup, copper, parasitic or thermal row is "
                   "here; reasoning.fabrication_plan derives declared geometry"},
    ]
    gaps.extend([
        "The deck is a reference topology with ideal behavioral blocks; no "
        "simulator validated it and no transistor-level model was compared.",
        "No BOM, supplier part, tolerance distribution, yield or calibration "
        "procedure is attached.",
        "No bandwidth, stability, noise, settling, jitter or thermal drift "
        "analysis is included.",
        "The floorplan uses declared schematic grid units, not millimetres.",
    ])
    topology = ("V_in -> error sum -> RC integrator -> comparator -> clocked "
                "feedback" if route_key == "delta-sigma" else
                "V_in -> R_in -> logging junction -> 1/2 divider -> antilog "
                "junction -> R_out")
    return Plan(route=route_key, route_name=route.name, route_id=route.id,
                topology=topology, parts=parts, nets=nets, spice=spice,
                layout=layout, checks=tuple(checks), metrics=metrics,
                gaps=tuple(gaps))


def render_text(plan: Mapping[str, Any]) -> str:
    """The rendered plan, given either a :class:`Plan` or its payload."""
    return plan.render_text() if isinstance(plan, Plan) else str(plan)


# ---------------------------------------------------------------------------
# PC1 to PC3, declared in §14 before this run
# ---------------------------------------------------------------------------

def check() -> Dict[str, Any]:
    """The three marks of §14 that this layer carries, measured."""
    loop = build_physical("delta-sigma")
    roots = build_physical("sqrt-log")
    stages = STAGES["delta-sigma"]

    # PC1: the parts are the declared rows, and a planted part is named.
    planted = list(loop.parts) + [Part("X1", "resistor", ("a", "b"), "nowhere",
                                       Fraction(1), "ohm")]
    planted_faults = structure_gaps(planted, stages)
    refused_kind = None
    try:
        Part("X3", "inductor", ("a", "b"), "integrator", Fraction(1), "H")
    except PlanError as exc:
        refused_kind = str(exc)
    refused_route = None
    try:
        build_physical("sqrt-feedback")
    except PlanError as exc:
        refused_route = str(exc)

    # PC2: every numeric field is a truncated rendering of its exact value.
    renderings = []
    for part in list(loop.parts) + list(roots.parts):
        if part.value is None:
            continue
        text = part.value_text
        assert text is not None
        renderings.append((part.ref, text,
                           abs(Fraction(text) - part.value),
                           Fraction(1, 10 ** 15)))
    deck_ok = all(".END" in plan.spice for plan in (loop, roots))

    # PC3: the run's numbers reach the parts, and the geometry is not claimed.
    geometry = [row for row in loop.checks if row["name"] == "Fabrication geometry"]
    marks = {
        "PC1": (len(loop.parts) == 10 and len(roots.parts) == 6
                and [part.ref for part in loop.parts][:3] == ["VIN", "RIN", "CINT"]
                and planted_faults == ["parts with no stage role: ['nowhere']"]
                and sum(1 for block in loop.layout.blocks if block.parts) == 4
                and refused_kind is not None
                and refused_route is not None
                and "nowhere" not in stages),
        "PC2": (all(diff < last for _ref, _text, diff, last in renderings)
                and len(renderings) == 12
                and all("/" not in text and "e" not in text and "E" not in text
                        for _ref, text, _diff, _last in renderings)
                and deck_ok
                and loop.spice.count("\n") > 10),
        "PC3": (loop.metrics["V_int_peak"]
                == DEVICE["delta-sigma"]["V_ref"] * loop.metrics["peak"]
                and loop.metrics["V_int_peak"] <= loop.metrics["V_int_limit"]
                and roots.metrics["root_lo"] ** 2 <= roots.metrics["input"]
                <= roots.metrics["root_hi"] ** 2
                and len(geometry) == 1 and geometry[0]["status"] == "gap"
                and any("not millimetres" in gap for gap in loop.gaps)),
    }
    return {
        "marks": marks,
        "met": sum(1 for ok in marks.values() if ok),
        "loop": {"parts": len(loop.parts), "nets": len(loop.nets),
                 "links": len(loop.layout.links),
                 "V_int_peak": decimal(loop.metrics["V_int_peak"], 12),
                 "refs": [part.ref for part in loop.parts]},
        "roots": {"parts": len(roots.parts), "nets": len(roots.nets),
                  "width": decimal(roots.metrics["width"], 18),
                  "root": [decimal(roots.metrics["root_lo"], 18),
                           decimal(roots.metrics["root_hi"], 18)]},
        "renderings": [(ref, text, str(diff))
                       for ref, text, diff, _last in renderings],
        "planted": planted_faults,
        "refusals": {"kind": refused_kind, "route": refused_route},
    }
