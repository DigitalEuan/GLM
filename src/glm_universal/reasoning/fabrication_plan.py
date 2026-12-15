"""``glm_universal.reasoning.fabrication_plan`` -- declared millimetre geometry
from a reference plan, checked against declared rules.

*Created 14 December 2026 (Phase 268, D23: `fabrication.py` read; marks PC4 and
PC5 declared in §14 of `studies/CENT_WHEELS_STUDY.md` before the take).*

What it is
----------
The item's `fabrication.py` derives a declared prototype geometry from the
reference topology: a generic land pattern per part, a four-layer stackup, a
fixed orthogonal escape/bus router, lumped first-order parasitics, a
single-node junction temperature and an independent design-rule check over all
of it.  This module carries that layer for the two routes this tree holds.

* The stackup and every material number are read from
  :mod:`glm_universal.constants` (D21): :data:`~constants.EPSILON_0`,
  :data:`~constants.COPPER_RESISTIVITY`, :data:`~constants.FR4_RELATIVE_PERMITTIVITY`
  and the two thicknesses.  None is typed here.
* The router is one whole declared scheme, not a search: a vertical escape per
  pad on ``in1``, one horizontal bus per net on ``in2``, a via at each bend and
  a plane via per ground pad.  A net with one pad is a declared control label
  and gets no copper; it is named, never quietly routed.
* The design-rule check is **independent of the placement**: it re-measures the
  generated rectangles against the declared rules and can fail.  A tighter
  clearance or a hotter ambient fails a named rule with the pair that broke it.
* Parasitics are the declared lumped formulas, exact: ``R = rho*L/(w*t)``,
  ``C = eps0*eps_r*w*L/h``, ``L = 1 nH/mm``.  No field solve.

What it is not
--------------
No manufacturer drawing, no placement optimiser, no DRC sign-off, no
manufacture, no measurement and no thermal measurement.  Every claim that
stays open is in the plan's ``gaps``, and the layer's own status says
``drc-pass`` or ``drc-gap`` and never "fabricated".

Exact throughout (D7): integers and ``Fraction``, never a float.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from .. import constants as C
from .exact_forms import decimal
from .physical_plan import Plan as PhysicalPlan
from .physical_plan import Part, build_physical

__all__ = [
    "SCHEMA", "UNITS", "SENSITIVE_REFS", "Rules", "Package", "PACKAGES",
    "PACKAGE_BY_KIND", "Layer", "Stackup", "Row", "Pad", "Footprint",
    "TraceSegment", "Via", "Parasitics", "Check", "Fabrication",
    "build_fabrication", "render_text", "check",
]

SCHEMA = "glm-fabrication/1"
UNITS = "mm"

#: Parts whose declared law is temperature-sensitive: the junctions and the
#: analog multiplier.  They are placed in a quiet row away from dissipators.
SENSITIVE_REFS = frozenset({"BLOG", "BANTI", "EMULT"})

PLANE_LAYER = "bottom"
GROUND_NET = "0"
ROW_GAP = Fraction(3)
PART_GAP = Fraction(3, 2)
CHANNEL_GAP = Fraction(2)
QUIET_X_SHIFT = Fraction(2)
#: The horizontal stagger between two rows, mm: one escape-lane pitch, wide
#: enough that two rows' vertical drops keep the declared clearance.
LANE_PITCH = Fraction(3)
COURTYARD_MARGIN = Fraction(1, 2)

Q = Fraction


class FabricationError(ValueError):
    """A part, a rule or a payload is refused, with the reason."""


@dataclass(frozen=True)
class Rules:
    """The declared manufacturing rules, all in mm or K."""

    min_clearance: Q = Fraction(1, 5)
    min_width: Q = Fraction(1, 4)
    trace_width: Q = Fraction(1, 4)
    edge_margin: Q = Fraction(1)
    bus_pitch: Q = Fraction(1)
    thermal_keepout: Q = Fraction(5)
    quiet_row_offset: Q = Fraction(8)
    ambient_temperature: Q = Fraction(298)
    max_junction_temperature: Q = Fraction(398)
    drill: Q = Fraction(3, 10)
    via_pad: Q = Fraction(3, 5)
    min_annular_ring: Q = Fraction(3, 20)

    def __post_init__(self) -> None:
        for name in ("min_clearance", "min_width", "trace_width", "edge_margin",
                     "bus_pitch", "thermal_keepout", "quiet_row_offset",
                     "ambient_temperature", "max_junction_temperature", "drill",
                     "via_pad", "min_annular_ring"):
            value = getattr(self, name)
            if not isinstance(value, Fraction) or value <= 0:
                raise FabricationError(f"rule {name} must be a positive exact "
                                       f"rational, not {value!r}")
        if self.trace_width < self.min_width:
            raise FabricationError("the declared trace width is below the "
                                   "declared minimum width")
        if self.drill >= self.via_pad:
            raise FabricationError("the declared via drill is not smaller than "
                                   "the via pad")

    def as_dict(self) -> Dict[str, str]:
        out: Dict[str, str] = {"units": UNITS}
        for name in ("min_clearance", "min_width", "trace_width", "edge_margin",
                     "bus_pitch", "thermal_keepout", "quiet_row_offset",
                     "ambient_temperature", "max_junction_temperature", "drill",
                     "via_pad", "min_annular_ring"):
            value = getattr(self, name)
            out[name] = f"{value.numerator}/{value.denominator}"
        return out


@dataclass(frozen=True)
class Package:
    """A declared generic land pattern, not a vendor drawing."""

    name: str
    body_width: Q
    body_height: Q
    pad_width: Q
    pad_height: Q
    pad_pitch: Q
    pad_count: int
    theta_ja: Q
    note: str

    @property
    def courtyard_width(self) -> Q:
        return self.body_width + 2 * COURTYARD_MARGIN

    @property
    def courtyard_height(self) -> Q:
        return self.body_height + 2 * COURTYARD_MARGIN

    def as_dict(self) -> Dict[str, Any]:
        return {"name": self.name,
                "body_width": decimal(self.body_width),
                "body_height": decimal(self.body_height),
                "pad_width": decimal(self.pad_width),
                "pad_height": decimal(self.pad_height),
                "pad_pitch": decimal(self.pad_pitch),
                "pad_count": self.pad_count,
                "theta_ja": decimal(self.theta_ja),
                "courtyard_width": decimal(self.courtyard_width),
                "courtyard_height": decimal(self.courtyard_height),
                "note": self.note}


PACKAGES: Mapping[str, Package] = {
    "test-point-2": Package(
        "test-point-2", Fraction(2), Fraction(6, 5), Fraction(3, 5),
        Fraction(3, 5), Fraction(4, 5), 2, Fraction(120),
        "declared two-pad test-point land pattern; not a vendor drawing"),
    "chip-0603": Package(
        "chip-0603", Fraction(8, 5), Fraction(4, 5), Fraction(3, 5),
        Fraction(3, 5), Fraction(4, 5), 2, Fraction(200),
        "declared 0603-style two-pad chip land pattern; not a vendor drawing"),
    "module-2": Package(
        "module-2", Fraction(6), Fraction(4), Fraction(9, 10),
        Fraction(9, 10), Fraction(8, 5), 2, Fraction(120),
        "declared two-pad behavioral-module footprint; no vendor package"),
    "module-4": Package(
        "module-4", Fraction(9), Fraction(5), Fraction(9, 10),
        Fraction(9, 10), Fraction(8, 5), 4, Fraction(120),
        "declared four-pad behavioral-module footprint; no vendor package"),
}

PACKAGE_BY_KIND: Mapping[str, str] = {
    "voltage-source": "test-point-2",
    "resistor": "chip-0603",
    "capacitor": "chip-0603",
    "vcvs": "module-4",
    "behavioral-voltage": "module-2",
    "behavioral-current": "module-2",
}


@dataclass(frozen=True)
class Layer:
    """One declared copper layer."""

    name: str
    kind: str
    copper_thickness: Q
    dielectric_below: Q
    note: str

    def as_dict(self) -> Dict[str, Any]:
        return {"name": self.name, "kind": self.kind,
                "copper_thickness": decimal(self.copper_thickness),
                "dielectric_below": decimal(self.dielectric_below),
                "note": self.note}


@dataclass(frozen=True)
class Stackup:
    """The declared four-layer stackup."""

    layers: Tuple[Layer, ...]
    relative_permittivity: Q

    @property
    def total_thickness(self) -> Q:
        return sum((layer.copper_thickness + layer.dielectric_below
                    for layer in self.layers), Fraction(0))

    def as_dict(self) -> Dict[str, Any]:
        return {"layers": [layer.as_dict() for layer in self.layers],
                "relative_permittivity": decimal(self.relative_permittivity),
                "total_thickness": decimal(self.total_thickness),
                "note": ("declared nominal four-layer FR-4-style stackup; no "
                         "impedance control, tolerance or manufacturer stackup")}


def stackup() -> Stackup:
    """The declared stackup, with every number from :mod:`glm_universal.constants`."""
    copper = C.COPPER_THICKNESS_MM
    dielectric = C.DIELECTRIC_THICKNESS_MM
    return Stackup(
        layers=(Layer("top", "signal", copper, dielectric,
                      "component side: pads and part bodies"),
                Layer("in1", "signal", copper, dielectric, "vertical escapes"),
                Layer("in2", "signal", copper, dielectric, "per-net buses"),
                Layer(PLANE_LAYER, "plane", copper, Fraction(0),
                      "inset ground plane")),
        relative_permittivity=C.FR4_RELATIVE_PERMITTIVITY)


@dataclass(frozen=True)
class Row:
    """One declared placement row: one stage, or the quiet row."""

    stage: str
    kind: str
    y: Q
    height: Q

    def as_dict(self) -> Dict[str, Any]:
        return {"stage": self.stage, "kind": self.kind,
                "y": decimal(self.y), "height": decimal(self.height)}


@dataclass(frozen=True)
class Pad:
    """One footprint pad at an exact millimetre coordinate."""

    pin: int
    net: str
    x: Q
    y: Q
    width: Q
    height: Q

    @property
    def rect(self) -> Tuple[Q, Q, Q, Q]:
        return (self.x - self.width / 2, self.y - self.height / 2,
                self.x + self.width / 2, self.y + self.height / 2)

    def as_dict(self) -> Dict[str, Any]:
        return {"pin": self.pin, "net": self.net, "x": decimal(self.x),
                "y": decimal(self.y), "width": decimal(self.width),
                "height": decimal(self.height)}


@dataclass(frozen=True)
class Footprint:
    """One placed part: its land pattern, its row and its declared heat."""

    ref: str
    role: str
    package: Package
    stage: str
    row: str
    x: Q
    y: Q
    pads: Tuple[Pad, ...]
    dissipation: Q
    dissipation_source: str
    junction_temperature: Q
    note: str

    @property
    def courtyard(self) -> Tuple[Q, Q, Q, Q]:
        return (self.x - self.package.courtyard_width / 2,
                self.y - self.package.courtyard_height / 2,
                self.x + self.package.courtyard_width / 2,
                self.y + self.package.courtyard_height / 2)

    def as_dict(self) -> Dict[str, Any]:
        return {"ref": self.ref, "role": self.role,
                "package": self.package.name, "stage": self.stage,
                "row": self.row, "x": decimal(self.x), "y": decimal(self.y),
                "courtyard": [decimal(item) for item in self.courtyard],
                "pads": [pad.as_dict() for pad in self.pads],
                "dissipation": decimal(self.dissipation),
                "dissipation_source": self.dissipation_source,
                "junction_temperature": decimal(self.junction_temperature),
                "note": self.note}


@dataclass(frozen=True)
class TraceSegment:
    """One axis-aligned copper segment on a declared layer."""

    net: str
    layer: str
    start: Tuple[Q, Q]
    end: Tuple[Q, Q]
    width: Q

    @property
    def length(self) -> Q:
        return abs(self.end[0] - self.start[0]) + abs(self.end[1] - self.start[1])

    @property
    def rect(self) -> Tuple[Q, Q, Q, Q]:
        return (min(self.start[0], self.end[0]) - self.width / 2,
                min(self.start[1], self.end[1]) - self.width / 2,
                max(self.start[0], self.end[0]) + self.width / 2,
                max(self.start[1], self.end[1]) + self.width / 2)

    def as_dict(self) -> Dict[str, Any]:
        return {"net": self.net, "layer": self.layer,
                "start": [decimal(item) for item in self.start],
                "end": [decimal(item) for item in self.end],
                "width": decimal(self.width), "length": decimal(self.length)}


@dataclass(frozen=True)
class Via:
    """One declared through via, with its exact annular ring."""

    net: str
    x: Q
    y: Q
    span: str
    pad_diameter: Q
    drill: Q

    @property
    def annular_ring(self) -> Q:
        return (self.pad_diameter - self.drill) / 2

    @property
    def rect(self) -> Tuple[Q, Q, Q, Q]:
        half = self.pad_diameter / 2
        return (self.x - half, self.y - half, self.x + half, self.y + half)

    def as_dict(self) -> Dict[str, Any]:
        return {"net": self.net, "x": decimal(self.x), "y": decimal(self.y),
                "span": self.span, "pad_diameter": decimal(self.pad_diameter),
                "drill": decimal(self.drill),
                "annular_ring": decimal(self.annular_ring)}


@dataclass(frozen=True)
class Parasitics:
    """Lumped first-order parasitic estimates for one routed net."""

    net: str
    length: Q
    resistance: Q
    capacitance: Q
    inductance: Q
    rule: str

    def as_dict(self) -> Dict[str, Any]:
        return {"net": self.net, "length": decimal(self.length),
                "resistance": decimal(self.resistance),
                "capacitance": decimal(self.capacitance),
                "inductance": decimal(self.inductance), "rule": self.rule}


@dataclass(frozen=True)
class Check:
    """One design-rule result, with the exact value and limit it compared."""

    name: str
    status: str
    rule: str
    value: Optional[Q]
    limit: Optional[Q]
    detail: str

    @property
    def passed(self) -> bool:
        return self.status == "pass"

    def as_dict(self) -> Dict[str, Any]:
        return {"name": self.name, "status": self.status,
                "passed": self.passed, "rule": self.rule,
                "value": None if self.value is None else decimal(self.value),
                "limit": None if self.limit is None else decimal(self.limit),
                "detail": self.detail}


@dataclass(frozen=True)
class Fabrication:
    """Declared geometry, parasitics, thermal rows and DRC for one route."""

    physical: PhysicalPlan
    rules: Rules
    stackup: Stackup
    width: Q
    height: Q
    rows: Tuple[Row, ...]
    footprints: Tuple[Footprint, ...]
    traces: Tuple[TraceSegment, ...]
    vias: Tuple[Via, ...]
    unrouted: Tuple[str, ...]
    parasitics: Tuple[Parasitics, ...]
    ground_plane: Tuple[Q, Q, Q, Q]
    checks: Tuple[Check, ...]
    gaps: Tuple[str, ...]

    @property
    def passed(self) -> bool:
        return all(item.passed for item in self.checks)

    @property
    def status(self) -> str:
        return "drc-pass" if self.passed else "drc-gap"

    def as_dict(self) -> Dict[str, Any]:
        return {"schema": SCHEMA, "units": UNITS, "status": self.status,
                "claim": ("declared geometry checked against declared rules; "
                          "not a fabricated, DRC-signed-off or measured board"),
                "route": self.physical.route,
                "route_name": self.physical.route_name,
                "rules": self.rules.as_dict(),
                "stackup": self.stackup.as_dict(),
                "board": {"width": decimal(self.width),
                          "height": decimal(self.height), "units": UNITS,
                          "ground_plane": [decimal(item)
                                           for item in self.ground_plane]},
                "rows": [row.as_dict() for row in self.rows],
                "footprints": [item.as_dict() for item in self.footprints],
                "traces": [item.as_dict() for item in self.traces],
                "vias": [item.as_dict() for item in self.vias],
                "unrouted_nets": list(self.unrouted),
                "parasitics": [item.as_dict() for item in self.parasitics],
                "checks": [item.as_dict() for item in self.checks],
                "passed": self.passed, "gaps": list(self.gaps)}

    def render_text(self) -> str:
        lines = ["=" * 78, "DECLARED FABRICATION GEOMETRY", "=" * 78,
                 f"Route: {self.physical.route_name} "
                 f"({self.physical.route})",
                 f"Status: {self.status}", "",
                 f"Board: {decimal(self.width)} x {decimal(self.height)} {UNITS}",
                 "", "Stackup"]
        for layer in self.stackup.layers:
            lines.append(f"  {layer.name:<7} {layer.kind:<7} copper "
                         f"{decimal(layer.copper_thickness)} mm  dielectric "
                         f"{decimal(layer.dielectric_below)} mm  {layer.note}")
        lines.extend(("", "Footprints"))
        for item in self.footprints:
            lines.append(f"  {item.ref:<6} {item.package.name:<13} "
                         f"{item.stage:<11} row={item.row:<8} "
                         f"x={decimal(item.x)} y={decimal(item.y)}  "
                         f"P={decimal(item.dissipation)} W  "
                         f"Tj={decimal(item.junction_temperature)} K")
        lines.extend(("", "Parasitics"))
        for item in self.parasitics:
            lines.append(f"  {item.net:<8} len={decimal(item.length)} mm  "
                         f"R={decimal(item.resistance)} ohm  "
                         f"C={decimal(item.capacitance)} F  "
                         f"L={decimal(item.inductance)} H")
        lines.append(f"  vias: {len(self.vias)}")
        if self.unrouted:
            lines.append(f"  unrouted control net(s): {', '.join(self.unrouted)}")
        lines.extend(("", "Design-rule checks"))
        for item in self.checks:
            value = "-" if item.value is None else decimal(item.value)
            limit = "-" if item.limit is None else decimal(item.limit)
            lines.append(f"  [{item.status:<4}] {item.name:<22} "
                         f"value={value:<12} limit={limit:<10} {item.detail}")
        lines.extend(("", "Remaining gaps"))
        for gap in self.gaps:
            lines.append(f"  - {gap}")
        return "\n".join(lines)


def _rect_gap(left: Tuple[Q, Q, Q, Q], right: Tuple[Q, Q, Q, Q]) -> Q:
    """Exact axis-aligned (Chebyshev) free distance between two rectangles."""
    dx = max(left[0] - right[2], right[0] - left[2])
    dy = max(left[1] - right[3], right[1] - left[3])
    return max(Fraction(0), dx, dy)


def _package(part: Part) -> Package:
    name = PACKAGE_BY_KIND.get(part.kind)
    if name is None:
        raise FabricationError(f"no declared footprint for part {part.ref!r} "
                               f"kind {part.kind!r}")
    package = PACKAGES[name]
    if len(part.nodes) != package.pad_count:
        raise FabricationError(f"part {part.ref!r} has {len(part.nodes)} nodes "
                               f"but its footprint has {package.pad_count} pads")
    return package


def _offsets(count: int, package: Package) -> Tuple[Q, ...]:
    pitch = package.pad_pitch
    if count > 1:
        pitch = min(pitch, (package.body_width - Fraction(4, 5)) / (count - 1))
    return tuple((Fraction(index) - Fraction(count - 1, 2)) * pitch
                 for index in range(count))


def _pads(part: Part, package: Package, x: Q, y: Q) -> Tuple[Pad, ...]:
    return tuple(Pad(pin=index + 1, net=net, x=x + offset, y=y,
                     width=package.pad_width, height=package.pad_height)
                 for index, (net, offset) in
                 enumerate(zip(part.nodes, _offsets(len(part.nodes), package))))


def _value(parts: Sequence[Part], ref: str) -> Q:
    for part in parts:
        if part.ref == ref and isinstance(part.value, Fraction):
            return part.value
    raise FabricationError(f"part {ref!r} has no exact scalar value for the "
                           f"thermal model")


def dissipation(plan: PhysicalPlan) -> Dict[str, Tuple[Q, str]]:
    """Declared worst-case dissipation per part; nothing is invented."""
    parts = plan.parts
    result: Dict[str, Tuple[Q, str]] = {}
    if plan.route == "delta-sigma":
        vin = _value(parts, "VIN")
        vref = _value(parts, "VREF")
        rin = _value(parts, "RIN")
        result["RIN"] = (vin * vin / rin,
                         "declared worst case V_in^2/R_in; no temperature "
                         "coefficient")
        result["RFB"] = (vref * vref / rin,
                         "declared worst case V_ref^2/R_in")
    elif plan.route == "sqrt-log":
        vin = _value(parts, "VIN")
        rin = _value(parts, "RIN")
        rout = _value(parts, "ROUT")
        root_hi = Fraction(plan.metrics["root_hi"])
        result["RIN"] = (vin * vin / rin,
                         "declared V_in^2/R_in from the exact input current")
        result["ROUT"] = (root_hi * root_hi / rout,
                          "the route's own enclosure upper bound squared, over "
                          "the declared R_out")
    return result


def place(parts: Sequence[Part], stages: Sequence[str],
          rules: Rules) -> Tuple[Dict[str, Tuple[Q, Q, Package, str, str]],
                                 Tuple[Row, ...], Q]:
    """One row per stage plus one quiet row for the sensitive parts."""
    placement: Dict[str, Tuple[Q, Q, Package, str, str]] = {}
    rows: List[Row] = []
    sensitive = {part.ref for part in parts if part.ref in SENSITIVE_REFS}
    cursor = rules.edge_margin + CHANNEL_GAP

    def place_row(row_parts: Sequence[Part], stage: str, row_kind: str,
                  y: Q, x_offset: Q) -> None:
        x = rules.edge_margin + CHANNEL_GAP + x_offset
        for part in row_parts:
            package = _package(part)
            centre = x + package.courtyard_width / 2
            placement[part.ref] = (centre, y, package, stage, row_kind)
            x = centre + package.courtyard_width / 2 + PART_GAP

    # A row is staggered from the one above by one lane pitch, so two pads in
    # different rows cannot share a vertical-escape column on ``in1``.  The
    # stagger is a declared part of the scheme, not a search.
    for index, stage in enumerate(stages):
        row_parts = [part for part in parts
                     if part.role == stage and part.ref not in sensitive]
        if not row_parts:
            continue
        height = max(_package(part).courtyard_height for part in row_parts)
        y = cursor + height / 2
        place_row(row_parts, stage, stage, y,
                  LANE_PITCH * Fraction(index))
        rows.append(Row(stage, stage, y, height))
        cursor = y + height / 2 + ROW_GAP

    quiet = [part for part in parts if part.ref in sensitive]
    if quiet:
        height = max(_package(part).courtyard_height for part in quiet)
        y = cursor + rules.quiet_row_offset + height / 2
        place_row(quiet, "quiet", "quiet", y,
                  QUIET_X_SHIFT + LANE_PITCH * Fraction(len(stages)))
        rows.append(Row("quiet", "quiet", y, height))
        cursor = y + height / 2
    return placement, tuple(rows), cursor


def route(plan: PhysicalPlan, footprints: Sequence[Footprint], rules: Rules,
          channel_start: Q) -> Tuple[Tuple[TraceSegment, ...],
                                     Tuple[Via, ...],
                                     Tuple[Parasitics, ...], Q,
                                     Tuple[str, ...]]:
    """The declared fixed escape/bus router: one scheme, no search."""
    nets = [net.name for net in plan.nets if net.name != GROUND_NET]
    traces: List[TraceSegment] = []
    vias: List[Via] = []
    parasitics: List[Parasitics] = []
    unrouted: List[str] = []
    last_y = channel_start

    pad_lookup: Dict[str, List[Pad]] = {}
    for footprint in footprints:
        for pad in footprint.pads:
            pad_lookup.setdefault(pad.net, []).append(pad)

    area = rules.trace_width * C.COPPER_THICKNESS_MM
    plate = (C.EPSILON_0 * C.FR4_RELATIVE_PERMITTIVITY * rules.trace_width
             / (1000 * C.DIELECTRIC_THICKNESS_MM))
    for index, net in enumerate(nets):
        bus_y = channel_start + (index + 1) * rules.bus_pitch
        last_y = max(last_y, bus_y)
        pads = sorted(pad_lookup.get(net, []), key=lambda item: (item.x, item.y))
        if len(pads) < 2:
            unrouted.append(net)
            continue
        length = Fraction(0)
        copper_length = Fraction(0)
        for pad in pads:
            drop = TraceSegment(net, "in1", (pad.x, pad.y), (pad.x, bus_y),
                                rules.trace_width)
            traces.append(drop)
            length += drop.length
            copper_length += drop.length
            vias.append(Via(net, pad.x, pad.y, "top-in1", rules.via_pad,
                            rules.drill))
            vias.append(Via(net, pad.x, bus_y, "in1-in2", rules.via_pad,
                            rules.drill))
        bus = TraceSegment(net, "in2", (pads[0].x, bus_y), (pads[-1].x, bus_y),
                           rules.trace_width)
        traces.append(bus)
        length += bus.length
        copper_length += bus.length
        parasitics.append(Parasitics(
            net=net, length=length,
            resistance=C.COPPER_RESISTIVITY * length / area,
            capacitance=plate * copper_length,
            inductance=C.INDUCTANCE_PER_MM * copper_length,
            rule=("R = rho*L/(w*t); C = eps0*eps_r*w*L/h parallel-plate lumped "
                  "estimate; L = 1 nH/mm; no field solve, fringing, skin "
                  "effect or coupling")))

    for footprint in footprints:
        for pad in footprint.pads:
            if pad.net == GROUND_NET:
                vias.append(Via(GROUND_NET, pad.x, pad.y, "top-plane",
                                rules.via_pad, rules.drill))
    return tuple(traces), tuple(vias), tuple(parasitics), last_y, tuple(unrouted)


def _row(name: str, rule: str, value: Optional[Q], limit: Optional[Q],
         passed: bool, detail: str) -> Check:
    return Check(name=name, status="pass" if passed else "gap", rule=rule,
                 value=value, limit=limit, detail=detail)


def drc(plan: PhysicalPlan, footprints: Sequence[Footprint],
        traces: Sequence[TraceSegment], vias: Sequence[Via],
        unrouted: Sequence[str], width: Q, height: Q,
        rules: Rules) -> Tuple[Check, ...]:
    """Re-measure the generated geometry against the declared rules."""
    reference_nets = {net.name for net in plan.nets}
    routed_nets = {pad.net for item in footprints for pad in item.pads}
    missing = sorted(reference_nets - routed_nets)
    extra = sorted(routed_nets - reference_nets)

    pad_counts: Dict[str, int] = {}
    for item in footprints:
        for pad in item.pads:
            pad_counts[pad.net] = pad_counts.get(pad.net, 0) + 1
    expected_multi = sum(1 for net in reference_nets
                         if net != GROUND_NET and pad_counts.get(net, 0) >= 2)
    routed_multi = len({trace.net for trace in traces
                        if trace.net != GROUND_NET})

    def min_spacing(items: Sequence[Tuple[str, Tuple[Q, Q, Q, Q]]]
                    ) -> Tuple[Optional[Q], str]:
        worst: Optional[Q] = None
        pair = "none"
        for left in range(len(items)):
            for right in range(left + 1, len(items)):
                if items[left][0] == items[right][0]:
                    continue
                gap = _rect_gap(items[left][1], items[right][1])
                if worst is None or gap < worst:
                    worst, pair = gap, f"{items[left][0]}/{items[right][0]}"
        return worst, pair

    pad_gap, pad_pair = min_spacing(
        [(pad.net, pad.rect) for item in footprints for pad in item.pads])
    candidates: List[Tuple[Q, str]] = []
    if pad_gap is not None:
        candidates.append((pad_gap, f"pads:{pad_pair}"))
    for layer in ("top", "in1", "in2", PLANE_LAYER):
        gap, pair = min_spacing([(trace.net, trace.rect) for trace in traces
                                 if trace.layer == layer])
        if gap is not None:
            candidates.append((gap, f"{layer}:{pair}"))
    via_gap, via_pair = min_spacing([(via.net, via.rect) for via in vias])
    if via_gap is not None:
        candidates.append((via_gap, f"vias:{via_pair}"))
    clearance, clearance_pair = (min(candidates, key=lambda entry: entry[0])
                                 if candidates else (None, "none"))

    courtyard_gap, courtyard_pair = min_spacing(
        [(item.ref, item.courtyard) for item in footprints])

    copper = [pad.rect for item in footprints for pad in item.pads]
    copper.extend(trace.rect for trace in traces)
    copper.extend(via.rect for via in vias)
    margins = [value for x0, y0, x1, y1 in copper
               for value in (x0, y0, width - x1, height - y1)]
    edge = min(margins) if margins else None

    narrowest = min((trace.width for trace in traces), default=rules.trace_width)
    ring = min((via.annular_ring for via in vias), default=None)

    sensitive = [item for item in footprints if item.ref in SENSITIVE_REFS]
    dissipators = [item for item in footprints if item.dissipation > 0]
    thermal_gap: Optional[Q] = None
    thermal_pair = "none"
    for left in sensitive:
        for right in dissipators:
            gap = _rect_gap(left.courtyard, right.courtyard)
            if thermal_gap is None or gap < thermal_gap:
                thermal_gap, thermal_pair = gap, f"{left.ref}/{right.ref}"

    hottest = max((item.junction_temperature for item in footprints),
                  default=rules.ambient_temperature)
    coat = stackup()
    return (
        _row("Reference coverage",
             "every reference net and pad appears in the geometry",
             Fraction(len(routed_nets)), Fraction(len(reference_nets)),
             not missing and not extra,
             "every reference net and pad appears in the geometry"
             if not missing and not extra
             else f"missing={missing or 'none'}, extra={extra or 'none'}"),
        _row("Net routability", "every non-ground net with two or more pads is routed",
             Fraction(routed_multi), Fraction(expected_multi),
             routed_multi == expected_multi,
             "all multi-pin nets are routed" + (
                 f"; single-pin control label(s) {', '.join(unrouted)} are not "
                 f"copper-routed" if unrouted else "")),
        _row("Board edge", "all copper lies at least the edge margin inside",
             edge, rules.edge_margin,
             edge is not None and edge >= rules.edge_margin,
             "generated copper respects the board outline"
             if edge is not None and edge >= rules.edge_margin
             else "copper violates the declared board edge margin"),
        _row("Trace width", "every trace is at least the minimum width",
             narrowest, rules.min_width, narrowest >= rules.min_width,
             "all routed segments satisfy the declared width rule"
             if narrowest >= rules.min_width
             else "a routed segment is narrower than the declared minimum"),
        _row("Footprint courtyards", "placed courtyards do not overlap",
             courtyard_gap, Fraction(0),
             courtyard_gap is None or courtyard_gap >= 0,
             "no two placed footprints overlap"
             if courtyard_gap is None or courtyard_gap >= 0
             else f"courtyard overlap between {courtyard_pair}"),
        _row("Copper clearance",
             "different nets keep the same-layer clearance", clearance,
             rules.min_clearance,
             clearance is not None and clearance >= rules.min_clearance,
             f"closest same-layer pair: {clearance_pair}"
             if clearance is not None and clearance >= rules.min_clearance
             else f"clearance violation at {clearance_pair}"),
        _row("Via annular ring", "(via pad - drill)/2 is at least the ring",
             ring, rules.min_annular_ring,
             ring is not None and ring >= rules.min_annular_ring,
             "every via meets the declared annular ring"
             if ring is not None and ring >= rules.min_annular_ring
             else "a via has too little copper around the drill"),
        _row("Thermal keep-out",
             "sensitive parts keep the declared distance from dissipators",
             thermal_gap, rules.thermal_keepout,
             thermal_gap is None or thermal_gap >= rules.thermal_keepout,
             "no declared sensitive/dissipator pair is present"
             if thermal_gap is None else
             (f"closest sensitive/dissipator pair: {thermal_pair}"
              if thermal_gap >= rules.thermal_keepout
              else f"thermal keep-out violation at {thermal_pair}")),
        _row("Junction temperature",
             "ambient + dissipation * theta_ja stays below the limit",
             hottest, rules.max_junction_temperature,
             hottest <= rules.max_junction_temperature,
             "every declared junction stays below the temperature limit"
             if hottest <= rules.max_junction_temperature
             else "a declared junction exceeds the temperature limit"),
        _row("Stackup",
             "four declared copper layers with positive thickness",
             Fraction(len(coat.layers)), Fraction(4),
             len(coat.layers) == 4 and coat.total_thickness > 0
             and coat.relative_permittivity > 1,
             "declared stackup is structurally consistent"),
    )


def build_fabrication(plan: PhysicalPlan,
                      rules: Optional[Rules] = None) -> Fabrication:
    """Derive declared geometry, DRC, parasitics and thermal rows from a plan."""
    rules = rules or Rules()
    stages = tuple(block.stage for block in plan.layout.blocks)
    placement, rows, cursor = place(plan.parts, stages, rules)
    power = dissipation(plan)

    footprints: List[Footprint] = []
    for part in plan.parts:
        if part.ref not in placement:
            raise FabricationError(f"part {part.ref!r} was not placed in any "
                                   f"declared row")
        x, y, package, stage, row = placement[part.ref]
        dissipated, source = power.get(
            part.ref, (Fraction(0),
                       "no dissipation declared for this ideal or passive part"))
        footprints.append(Footprint(
            ref=part.ref, role=part.role, package=package, stage=stage,
            row=row, x=x, y=y, pads=_pads(part, package, x, y),
            dissipation=dissipated, dissipation_source=source,
            junction_temperature=rules.ambient_temperature
            + dissipated * package.theta_ja,
            note=package.note))

    channel_start = cursor + CHANNEL_GAP
    traces, vias, parasitics, last_y, unrouted = route(
        plan, tuple(footprints), rules, channel_start)

    max_x = max([pad.x + pad.width / 2 for item in footprints for pad in item.pads]
                + [trace.rect[2] for trace in traces]
                + [via.x + via.pad_diameter / 2 for via in vias]
                + [rules.edge_margin + 4])
    width = max_x + rules.edge_margin + CHANNEL_GAP
    height = max(last_y, cursor) + rules.edge_margin + CHANNEL_GAP
    ground_plane = (rules.edge_margin, rules.edge_margin,
                    width - rules.edge_margin, height - rules.edge_margin)

    checks = drc(plan, tuple(footprints), traces, vias, unrouted, width, height,
                 rules)
    gaps = (
        "Footprints are declared generic land patterns, not manufacturer "
        "drawings; pad, solder-mask and paste geometry are not DFM-verified.",
        "The router is a fixed orthogonal escape/bus scheme on two signal "
        "layers with an inset ground plane; it is not a placement or routing "
        "optimiser and has not been manufactured.",
        "DRC checks the generated copper against only the declared clearance, "
        "width, edge, annular-ring, keep-out and junction-temperature rules.",
        "Parasitics are lumped first-order estimates from declared resistivity "
        "and permittivity; there is no field solve, fringing, skin effect or "
        "coupling.",
        "The thermal model is a single-node junction-to-ambient rise from "
        "declared dissipation and theta_ja; no spreading or transient heating.",
        "Ideal behavioral blocks declare zero dissipation and have no vendor "
        "package, bond wire, ESD, reliability or assembly model.",
        "No panelisation, impedance control, stackup tolerance, yield, EMC or "
        "fabrication sign-off is claimed.",
    )
    return Fabrication(physical=plan, rules=rules, stackup=stackup(),
                       width=width, height=height, rows=rows,
                       footprints=tuple(footprints), traces=traces, vias=vias,
                       unrouted=unrouted, parasitics=parasitics,
                       ground_plane=ground_plane, checks=checks, gaps=gaps)


def render_text(payload: Mapping[str, Any]) -> str:
    """The rendered plan, given a :class:`Fabrication`."""
    return payload.render_text() if isinstance(payload, Fabrication) else str(payload)


# ---------------------------------------------------------------------------
# PC4 and PC5, declared in §14 before this run
# ---------------------------------------------------------------------------

def check() -> Dict[str, Any]:
    """The two marks of §14 that this layer carries, measured."""
    loop = build_fabrication(build_physical("delta-sigma"))
    roots = build_fabrication(build_physical("sqrt-log"))

    def status(board: Fabrication, name: str) -> str:
        return next(item.status for item in board.checks if item.name == name)

    # PC4: one routed net per multi-pin net, and a dropped route is caught.
    dropped = tuple(trace for trace in loop.traces
                    if trace.net != loop.parasitics[0].net)
    broken = drc(loop.physical, loop.footprints, dropped, loop.vias,
                 loop.unrouted, loop.width, loop.height, loop.rules)

    # PC5: the rules are independent and can fail.
    tight = build_fabrication(build_physical("delta-sigma"),
                              Rules(min_clearance=Fraction(100)))
    hot = build_fabrication(build_physical("delta-sigma"),
                            Rules(ambient_temperature=Fraction(398)))
    narrow = None
    try:
        Rules(trace_width=Fraction(1, 10))
    except FabricationError as exc:
        narrow = str(exc)

    first = loop.parasitics[0]
    expected_r = C.COPPER_RESISTIVITY * first.length / (
        loop.rules.trace_width * C.COPPER_THICKNESS_MM)
    marks = {
        "PC4": (status(loop, "Net routability") == "pass"
                and status(roots, "Net routability") == "pass"
                and len(loop.parasitics)
                == len({trace.net for trace in loop.traces})
                and "ref" in loop.unrouted
                and next(item.status for item in broken
                         if item.name == "Net routability") == "gap"
                and all(item.passed for item in loop.checks
                        if item.name in ("Reference coverage", "Board edge",
                                         "Trace width", "Footprint courtyards",
                                         "Copper clearance", "Via annular ring",
                                         "Stackup"))),
        "PC5": (loop.passed and roots.passed
                and status(tight, "Copper clearance") == "gap"
                and status(hot, "Junction temperature") == "gap"
                and first.resistance == expected_r
                and first.capacitance == (C.EPSILON_0 * C.FR4_RELATIVE_PERMITTIVITY
                                          * loop.rules.trace_width
                                          * loop.parasitics[0].length
                                          / (1000 * C.DIELECTRIC_THICKNESS_MM))
                and all(item.annular_ring == loop.rules.min_annular_ring
                        for item in loop.vias)
                and narrow is not None),
    }
    return {
        "marks": marks,
        "met": sum(1 for ok in marks.values() if ok),
        "loop": {"status": loop.status, "footprints": len(loop.footprints),
                 "traces": len(loop.traces), "vias": len(loop.vias),
                 "nets_routed": len(loop.parasitics),
                 "unrouted": list(loop.unrouted),
                 "board": [decimal(loop.width), decimal(loop.height)],
                 "checks": {item.name: item.status for item in loop.checks}},
        "roots": {"status": roots.status, "footprints": len(roots.footprints),
                  "unrouted": list(roots.unrouted),
                  "checks": {item.name: item.status for item in roots.checks}},
        "planted": {"tight_clearance": status(tight, "Copper clearance"),
                    "hot_ambient": status(hot, "Junction temperature"),
                    "dropped_net": next(item.status for item in broken
                                        if item.name == "Net routability")},
        "refusals": {"narrow width": narrow},
        "first_net": {"net": first.net, "length": decimal(first.length),
                      "resistance": f"{first.resistance.numerator}/"
                                    f"{first.resistance.denominator}"},
    }
