"""Typed component contracts and an exact route assembly, taken from the item.

The supplied ``cent_compiler_v12`` package has an assembly layer: a route is a
small program of typed instructions over declared component contracts, run on
exact rationals, audited for topology, and lowered to a typed graph with one
node per instruction.  This module takes that layer for the two routes whose
ingredients this tree can hold: the first-order delta-sigma loop (the item's
own first route) and the log-domain square-root extractor, which stands on the
enclosures of :mod:`reasoning.exact_interval`.

The item's division of labour is kept exactly.  ``accum``, ``quantize``,
``delay``, ``scale``, ``log`` and ``exp`` are physical ingredients with a
declared law, material, failure modes and source.  ``neg``, ``sum`` and ``sat``
are exact arithmetic glue: no material and no device are claimed for them.

Nothing here computes a float, and no route claims device or fabrication
evidence.  The sixteen other routes of the item's ``assembly.py``, its
voltage/current mapping and its netlist are named as future work in §11 and are
not taken.

Created 13 December 2026 (Phase 265, D23: `assembly.py` and `typed_graph.py`
read; marks AB1 to AB5 declared in §11 before the take).
"""

from dataclasses import dataclass, field
from fractions import Fraction
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from .exact_interval import Interval, exp_q, log_q, sqrt_q

__all__ = [
    "Q", "RouteError", "Port", "Contract", "CONTRACTS", "GLUE_OPS",
    "Component", "Instruction", "Route", "Run",     "delta_sigma_route",
    "sqrt_route", "run_route", "run_enclosure_route", "audit", "typed_graph",
    "check",
]

Q = Fraction


class RouteError(ValueError):
    """A route, an instruction or an input is refused, with the reason."""


@dataclass(frozen=True)
class Port:
    """A typed port of a component or of a route."""

    name: str
    direction: str
    kind: str
    domain: str


@dataclass(frozen=True)
class Contract:
    """One physical ingredient: its law, its material and its failure modes."""

    op: str
    name: str
    inputs: Tuple[str, ...]
    outputs: Tuple[str, ...]
    parameters: Tuple[str, ...]
    law: str
    material: str
    domain: str
    failure_modes: Tuple[str, ...]
    source: str


CONTRACTS: Dict[str, Contract] = {
    "accum": Contract(
        op="accum",
        name="Exact temporal integrator",
        inputs=("x",), outputs=("y",), parameters=(),
        law="y_t = y_{t-1} + x_t; y_0 = 0",
        material="capacitor integrator (switched-capacitor or op-amp)",
        domain="electrical",
        failure_modes=("capacitor leakage", "op-amp offset and finite gain",
                       "clock feedthrough"),
        source="DELTA_SUBSTRATE: accum / capacitor",
    ),
    "quantize": Contract(
        op="quantize",
        name="Uniform nearest-level quantizer",
        inputs=("signal",), outputs=("level",),
        parameters=("quantum", "full_scale"),
        law="level = clamp(quantum * round(signal / quantum), 0, full_scale), "
            "ties away from zero",
        material="flash ADC / comparator bank",
        domain="electrical",
        failure_modes=("comparator offset", "metastability near a threshold",
                       "reference-ladder mismatch"),
        source="DELTA_SUBSTRATE: quantize / flash ADC",
    ),
    "delay": Contract(
        op="delay",
        name="Clocked one-sample delay",
        inputs=("x",), outputs=("y",), parameters=("ticks", "initial"),
        law="y_t = x_{t-1}; y_0 = initial",
        material="clocked register / sample-and-hold",
        domain="digital / mixed-signal",
        failure_modes=("clock feedthrough", "aperture jitter", "metastability"),
        source="DELTA_SUBSTRATE: delay / clocked register",
    ),
    "scale": Contract(
        op="scale",
        name="Exact gain stage",
        inputs=("x",), outputs=("y",), parameters=("factor",),
        law="y = factor * x",
        material="resistor divider / op-amp gain stage",
        domain="electrical",
        failure_modes=("gain error", "input offset", "finite gain-bandwidth"),
        source="DELTA_SUBSTRATE: scale / resistor divider, op-amp gain",
    ),
    "log": Contract(
        op="log",
        name="Logarithmic junction stage",
        inputs=("x",), outputs=("y",), parameters=("precision",),
        law="y = ln(x); certified rational enclosure, exact only at x = 1",
        material="diode / BJT logging stage",
        domain="electrical",
        failure_modes=("thermal-voltage drift", "junction ideality mismatch",
                       "offset"),
        source="DELTA_SUBSTRATE: sqrt / diode (log/antilog)",
    ),
    "exp": Contract(
        op="exp",
        name="Exponential junction stage",
        inputs=("x",), outputs=("y",), parameters=("precision",),
        law="y = exp(x); certified rational enclosure, exact only at x = 0",
        material="diode / BJT antilog stage",
        domain="electrical",
        failure_modes=("thermal-voltage drift", "junction ideality",
                       "saturation"),
        source="DELTA_SUBSTRATE: sqrt / diode (log/antilog)",
    ),
}

#: The item's glue set: exact arithmetic that claims no separate device.
GLUE_OPS = frozenset({"neg", "sum", "sat"})


@dataclass(frozen=True)
class Component:
    """One component instance in a route, with its wires and parameters."""

    role: str
    op: str
    inputs: Tuple[str, ...]
    outputs: Tuple[str, ...]
    parameters: Mapping[str, Any] = field(default_factory=dict)

    @property
    def contract(self) -> Contract:
        try:
            return CONTRACTS[self.op]
        except KeyError as exc:
            raise RouteError(f"no typed contract for component op {self.op!r}") from exc


@dataclass(frozen=True)
class Instruction:
    """One program step: an op, its input wires, its output wire, parameters."""

    op: str
    inputs: Tuple[str, ...]
    out: str
    params: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class Route:
    """A checked exact route: its components, its ports, its program, its gaps."""

    id: str
    name: str
    description: str
    components: Tuple[Component, ...]
    ports: Tuple[Port, ...]
    inputs: Tuple[str, ...]
    outputs: Mapping[str, str]
    instructions: Tuple[Instruction, ...]
    parameters: Mapping[str, Any]
    gaps: Tuple[str, ...]


@dataclass(frozen=True)
class Run:
    """One exact route simulation: its trace, its mean, its error, its verdict."""

    route_id: str
    input_value: Q
    samples: int
    mean: Q
    error: Q
    tolerance: Q
    peak_integrator: Q
    range_ok: bool
    passed: bool
    trace: Tuple[Mapping[str, Any], ...]

    @property
    def bitstream(self) -> Tuple[int, ...]:
        """0/1 codes, only when every level is a 0/1 multiple of one quantum."""
        codes = []
        for item in self.trace:
            level = item["level"]
            if not isinstance(level, Q) or level.denominator != 1:
                return ()
            codes.append(int(level))
        return tuple(codes)


def _as_q(value: Any, name: str) -> Q:
    if isinstance(value, bool):
        raise RouteError(f"{name}: a boolean is not an exact rational")
    try:
        return Fraction(value)
    except (TypeError, ValueError) as exc:
        raise RouteError(f"{name}: not an exact rational: {value!r}") from exc


# ---------------------------------------------------------------------------
# The two routes this tree can hold
# ---------------------------------------------------------------------------

def delta_sigma_route(*, quantum: Any = Fraction(1), full_scale: Any = Fraction(1),
                      integrator_limit: Any = Fraction(8)) -> Route:
    """The item's first route: a first-order delta-sigma loop.

    ``error = x - feedback``; ``integrator = accum(error)``;
    ``level = quantize(integrator)``; ``feedback = delay(level, 1)``.  The
    route is one-bit when ``quantum == full_scale``.
    """
    q = _as_q(quantum, "quantum")
    fs = _as_q(full_scale, "full_scale")
    limit = _as_q(integrator_limit, "integrator_limit")
    if q <= 0 or fs <= 0:
        raise RouteError("quantum and full_scale must be positive")
    if q > fs:
        raise RouteError("quantum cannot exceed full_scale")
    if (fs / q).denominator != 1:
        raise RouteError("full_scale must be an integer multiple of quantum")
    if limit <= 0:
        raise RouteError("integrator_limit must be positive")

    components = (
        Component("integrator", "accum", ("error",), ("integrator",)),
        Component("quantizer", "quantize", ("integrator",), ("level",),
                  {"quantum": q, "full_scale": fs}),
        Component("feedback", "delay", ("level",), ("feedback",),
                  {"ticks": 1, "initial": Fraction(0)}),
    )
    instructions = (
        Instruction("neg", ("feedback",), "neg_feedback"),
        Instruction("sum", ("x", "neg_feedback"), "error"),
        Instruction("accum", ("error",), "integrator"),
        Instruction("quantize", ("integrator",), "raw_level", {"quantum": q}),
        Instruction("sat", ("raw_level",), "level",
                    {"lo": Fraction(0), "hi": fs}),
        Instruction("delay", ("level",), "feedback",
                    {"ticks": 1, "initial": Fraction(0)}),
    )
    return Route(
        id="delta-sigma-first-order",
        name="First-order delta-sigma loop",
        description="A switched-capacitor integrator, a uniform quantizer and a "
                    "clocked feedback delay closed around an exact error sum.",
        components=components,
        ports=(
            Port("x", "input", "numeric", f"[0, {fs}]"),
            Port("level", "output", "numeric", f"levels of {q}, up to {fs}"),
        ),
        inputs=("x",),
        outputs={"level": "level", "raw_level": "raw_level", "error": "error",
                 "integrator": "integrator", "feedback": "feedback"},
        instructions=instructions,
        parameters={"quantum": q, "full_scale": fs,
                    "integrator_limit": limit, "levels": int(fs / q) + 1},
        gaps=("exact normalized route only; no voltage/current scaling",
              "comparator metastability, clock jitter and leakage not modeled",
              "no fabrication or measured-device evidence"),
    )


def sqrt_route(*, precision: int = 64, tolerance: Any = Fraction(1, 1000)) -> Route:
    """The item's log-domain square root: ``exp((1/2) ln x)``."""
    if isinstance(precision, bool) or not isinstance(precision, int):
        raise RouteError("precision must be an integer")
    if not 1 <= precision <= 64:
        raise RouteError("precision must be in 1..64 bits")
    tol = _as_q(tolerance, "tolerance")
    if tol <= 0:
        raise RouteError("tolerance must be positive")
    components = (
        Component("logger", "log", ("x",), ("ln_x",), {"precision": precision}),
        Component("half_gain", "scale", ("ln_x",), ("half_ln",),
                  {"factor": Fraction(1, 2)}),
        Component("antilog", "exp", ("half_ln",), ("root",),
                  {"precision": precision}),
    )
    instructions = (
        Instruction("log", ("x",), "ln_x", {"precision": precision}),
        Instruction("scale", ("ln_x",), "half_ln", {"factor": Fraction(1, 2)}),
        Instruction("exp", ("half_ln",), "root", {"precision": precision}),
    )
    return Route(
        id="sqrt-log-domain",
        name="Log-domain square-root extractor",
        description="A logging junction, an exact one-half gain and an antilog "
                    "junction compute exp((1/2) ln x) = sqrt(x).",
        components=components,
        ports=(Port("x", "input", "numeric", "x > 0"),
               Port("root", "output", "interval", "certified enclosure")),
        inputs=("x",),
        outputs={"root": "root", "ln_x": "ln_x", "half_ln": "half_ln"},
        instructions=instructions,
        parameters={"precision": precision, "tolerance": tol,
                    "operation": "exp((1/2) * log(x))"},
        gaps=("certified enclosure only; sqrt(x) is not stored exactly",
              "exact normalized route only; no voltage/current scaling",
              "junction temperature, ideality and offset not modeled",
              "no fabrication or measured-device evidence"),
    )


# ---------------------------------------------------------------------------
# The exact evaluator: one route, one tick at a time
# ---------------------------------------------------------------------------

def _round_away(value: Q) -> int:
    """Round a rational to the nearest integer, ties away from zero."""
    n, d = value.numerator, value.denominator
    whole, rest = divmod(n, d)
    if 2 * rest > d:
        return whole + 1
    if 2 * rest < d:
        return whole
    return whole + 1 if value > 0 else whole


def _log_iv(value: Interval, precision: int) -> Interval:
    """``ln`` on an enclosure, lifted by monotonicity: both endpoints certified."""
    if value.lo <= 0:
        raise RouteError(f"log of a non-positive enclosure {value}")
    return Interval(log_q(value.lo, precision).lo, log_q(value.hi, precision).hi)


def _exp_iv(value: Interval, precision: int) -> Interval:
    """``exp`` on an enclosure, lifted by monotonicity: both endpoints certified."""
    return Interval(exp_q(value.lo, precision).lo, exp_q(value.hi, precision).hi)


def _clamp(value: Any, lo: Q, hi: Q) -> Any:
    if isinstance(value, Interval):
        return Interval.of(min(max(value.lo, lo), hi), min(max(value.hi, lo), hi))
    v = _as_q(value, "sat input")
    return min(max(v, lo), hi)


def _step(op: str, args: Sequence[Any], params: Mapping[str, Any],
          state: Dict[str, Any], out: str) -> Any:
    if op == "neg":
        return -args[0]
    if op == "sum":
        total = args[0]
        for value in args[1:]:
            total = total + value
        return total
    if op == "accum":
        previous = state.get(out, Fraction(0))
        return previous + args[0]
    if op == "quantize":
        quantum = _as_q(params["quantum"], "quantum")
        return quantum * _round_away(_as_q(args[0], "quantize input") / quantum)
    if op == "sat":
        return _clamp(args[0], _as_q(params["lo"], "lo"), _as_q(params["hi"], "hi"))
    if op == "delay":
        initial = _as_q(params.get("initial", 0), "initial")
        return state.get(out, initial)
    if op == "scale":
        return args[0] * _as_q(params["factor"], "factor")
    if op == "log":
        precision = int(params["precision"])
        if isinstance(args[0], Interval):
            return _log_iv(args[0], precision)
        return log_q(_as_q(args[0], "log input"), precision)
    if op == "exp":
        precision = int(params["precision"])
        value = args[0] if isinstance(args[0], Interval) else Interval.point(
            _as_q(args[0], "exp input"))
        return _exp_iv(value, precision)
    raise RouteError(f"no exact evaluator for op {op!r}")


def _advance(route: Route, x: Q, ticks: int) -> Tuple[List[Dict[str, Any]], Dict[str, Any]]:
    """Run the route for ``ticks`` ticks; return the trace and the final wires."""
    if "full_scale" in route.parameters and not (
            Fraction(0) <= x <= route.parameters["full_scale"]):
        raise RouteError(f"input {x} is outside [0, {route.parameters['full_scale']}]")
    if ticks < 1:
        raise RouteError("samples must be >= 1")
    state: Dict[str, Any] = {}
    env: Dict[str, Any] = {"x": x}
    for instruction in route.instructions:
        if instruction.op == "delay":
            initial = _as_q(instruction.params.get("initial", 0), "initial")
            env[instruction.out] = state.get(instruction.out, initial)
    trace: List[Dict[str, Any]] = []
    for tick in range(1, ticks + 1):
        env["x"] = x
        for instruction in route.instructions:
            args = [env[wire] for wire in instruction.inputs]
            value = _step(instruction.op, args, instruction.params, state,
                          instruction.out)
            env[instruction.out] = value
            if instruction.op in {"accum", "delay"}:
                state[instruction.out] = args[0]
        row: Dict[str, Any] = {"tick": tick, "input": x}
        row.update({name: env[wire] for name, wire in route.outputs.items()})
        trace.append(row)
    return trace, env


def run_route(route: Route, input_value: Any = Fraction(1, 2),
              samples: int = 16) -> Run:
    """Run one route exactly and report the item's own verdict.

    ``passed`` claims only that the exact loop tracked the input within one
    quantum and stayed inside the declared integrator bound.
    """
    x = _as_q(input_value, "input_value")
    ticks = int(samples)
    trace, env = _advance(route, x, ticks)
    levels = [item["level"] for item in trace]
    total = sum(levels, Fraction(0))
    mean = total / ticks
    error = mean - x
    quantum = route.parameters["quantum"]
    peak = max(abs(item["integrator"]) for item in trace)
    limit = route.parameters["integrator_limit"]
    range_ok = peak <= limit
    return Run(
        route_id=route.id,
        input_value=x,
        samples=ticks,
        mean=mean,
        error=error,
        tolerance=quantum,
        peak_integrator=peak,
        range_ok=range_ok,
        passed=range_ok and abs(error) <= quantum,
        trace=tuple(trace),
    )


# ---------------------------------------------------------------------------
# The topology audit: declared defects, each with its own name
# ---------------------------------------------------------------------------

def audit(route: Route) -> Dict[str, Any]:
    """Check the route's structure and name every defect it finds.

    This is a port, role, parameter and wire audit.  It is not a placement, a
    circuit simulator or physical evidence.
    """
    checks: List[Dict[str, str]] = []
    failures: List[str] = []

    def record(name: str, ok: bool, detail: str) -> None:
        checks.append({"name": name, "status": "pass" if ok else "gap",
                       "detail": detail})
        if not ok:
            failures.append(name)

    roles = [component.role for component in route.components]
    duplicates = sorted({role for role in roles if roles.count(role) > 1})
    record("unique component roles", bool(roles) and not duplicates,
           "every component instance has one unique role" if not duplicates
           else "duplicate component roles: " + ", ".join(duplicates))

    arity = True
    parameters = True
    for component in route.components:
        contract = component.contract
        if (len(component.inputs) != len(contract.inputs)
                or len(component.outputs) != len(contract.outputs)
                or not component.inputs or not component.outputs):
            arity = False
        if not set(component.parameters).issubset(set(contract.parameters)):
            parameters = False
    record("contract port coverage", arity,
           "every instance has one wire per typed contract port and an output"
           if arity else "a component instance does not match its contract arity")
    record("contract parameter coverage", parameters,
           "every instance parameter is declared by its contract" if parameters
           else "a component instance has an undeclared parameter")

    produced: Dict[str, int] = {}
    for instruction in route.instructions:
        produced[instruction.out] = produced.get(instruction.out, 0) + 1
    delayed = {instruction.out for instruction in route.instructions
               if instruction.op == "delay"}
    unproduced = sorted(
        wire for instruction in route.instructions for wire in instruction.inputs
        if wire not in produced and wire not in route.inputs and wire not in delayed)
    record("instruction wires", not unproduced,
           "every instruction input is an input port or a produced wire"
           if not unproduced else "wires nothing produces: " + ", ".join(unproduced))

    missing_outputs = sorted(
        name for name, wire in route.outputs.items()
        if wire not in produced and wire not in route.inputs)
    record("output wires", not missing_outputs,
           "every route output is a produced wire" if not missing_outputs
           else "route outputs nothing produces: " + ", ".join(missing_outputs))

    twice = sorted(wire for wire, count in produced.items() if count > 1)
    record("single producer per wire", not twice,
           "every wire has exactly one producer" if not twice
           else "wires with two producers: " + ", ".join(twice))

    names = [port.name for port in route.ports]
    shape = (len(names) == len(set(names))
             and any(port.direction == "input" for port in route.ports)
             and any(port.direction == "output" for port in route.ports))
    record("route port shape", shape,
           "route ports are unique and declare both an input and an output"
           if shape else "route ports are duplicated or miss an input or output")

    return {
        "status": "pass" if not failures else "gap",
        "checked": len(checks),
        "failures": failures,
        "detail": f"{len(route.components)} component(s) passed the structural "
                  f"checks" if not failures
                  else "topology audit failed: " + ", ".join(failures),
        "checks": checks,
    }


# ---------------------------------------------------------------------------
# The typed graph: one node per instruction, one lowering per node
# ---------------------------------------------------------------------------

def typed_graph(route: Route) -> Dict[str, Any]:
    """Lower the route to a typed graph: nodes, bindings, edges, loop kind."""
    by_op: Dict[str, List[Component]] = {}
    for component in route.components:
        by_op.setdefault(component.op, []).append(component)
    producer: Dict[str, str] = {}
    order: Dict[str, int] = {}
    nodes: List[Dict[str, Any]] = []
    gaps: List[str] = []

    for index, instruction in enumerate(route.instructions, start=1):
        node_id = f"n{index}"
        component = by_op.get(instruction.op, [])
        used = component.pop(0) if component else None
        if used is not None:
            contract = used.contract
            inputs = tuple(
                {"port": port, "wire": wire, "kind": "numeric",
                 "domain": "exact rational"}
                for port, wire in zip(contract.inputs, instruction.inputs))
            outputs = tuple(
                {"port": port, "wire": wire, "kind": "numeric",
                 "domain": "exact rational"}
                for port, wire in zip(contract.outputs, (instruction.out,)))
            if len(inputs) != len(contract.inputs) or len(outputs) != 1:
                gaps.append(f"{node_id}: port arity does not match its contract")
            lowering = {
                "kind": "component",
                "component_key": f"component:{contract.op}:{contract.domain}",
                "op": instruction.op,
                "law": contract.law,
                "material": contract.material,
                "failure_modes": list(contract.failure_modes),
            }
        else:
            if instruction.op not in GLUE_OPS:
                gaps.append(f"{node_id}: op {instruction.op!r} is neither a "
                            f"declared component nor declared glue")
            inputs = tuple(
                {"port": f"x{position}", "wire": wire,
                 "kind": "numeric or interval", "domain": "exact core"}
                for position, wire in enumerate(instruction.inputs, start=1))
            outputs = ({"port": "y" if instruction.op != "sum" else "sum",
                        "wire": instruction.out,
                        "kind": "numeric or interval", "domain": "exact core"},)
            lowering = {
                "kind": "exact-core",
                "component_key": None,
                "op": instruction.op,
                "law": "exact negation" if instruction.op == "neg"
                       else "exact addition" if instruction.op == "sum"
                       else "clamp with declared exact rails",
                "material": None,
                "failure_modes": [],
            }
        nodes.append({"id": node_id, "op": instruction.op, "inputs": inputs,
                      "outputs": outputs,
                      "parameters": dict(instruction.params),
                      "role": used.role if used is not None else None,
                      "lowering": lowering})
        producer[instruction.out] = node_id
        order[node_id] = index

    edges: List[Dict[str, Any]] = []
    for node in nodes:
        for binding in node["inputs"]:
            source = producer.get(binding["wire"])
            if source is None and binding["wire"] in route.inputs:
                source = f"input:{binding['wire']}"
            if source is None:
                gaps.append(f"{node['id']}: input wire {binding['wire']!r} has no "
                            f"producer")
                continue
            edges.append({"from": source, "to": node["id"],
                          "wire": binding["wire"],
                          "feedback": source in order
                          and order[source] > order[node["id"]]})
    for name, wire in route.outputs.items():
        source = producer.get(wire)
        if source is not None:
            edges.append({"from": source, "to": f"output:{name}",
                          "wire": wire, "feedback": False})
    feedback_edges = [edge for edge in edges if edge["feedback"]]
    bindings = sum(len(node["inputs"]) for node in nodes)
    return {
        "route": route.id,
        "name": route.name,
        "nodes": tuple(nodes),
        "ports": tuple(
            {"name": port.name, "direction": port.direction,
             "kind": port.kind, "domain": port.domain,
             "wire": route.outputs.get(port.name, port.name)}
            for port in route.ports),
        "edges": tuple(edges),
        "feedback_edges": tuple(feedback_edges),
        "loop": "stateful" if feedback_edges else "none",
        "bindings": bindings,
        "gaps": tuple(dict.fromkeys(list(route.gaps) + gaps)),
    }


# ---------------------------------------------------------------------------
# AB1 to AB5, declared in §11 before this run
# ---------------------------------------------------------------------------

def check() -> Dict[str, Any]:
    """The five marks of §11, measured on the two routes."""
    loop = delta_sigma_route()
    runs = [run_route(loop, x, samples) for x, samples in
            ((Fraction(0), 8), (Fraction(1, 2), 16), (Fraction(3, 4), 64),
             (Fraction(1), 32))]
    tracked = all(run.passed and abs(run.error) <= run.tolerance for run in runs)
    tight = run_route(delta_sigma_route(integrator_limit=Fraction(1, 4)),
                      Fraction(3, 4), 16)

    roots = sqrt_route()
    graph_loop = typed_graph(loop)
    graph_root = typed_graph(roots)

    clean = audit(loop)["status"] == "pass" and audit(roots)["status"] == "pass"
    defects = {}

    def planted(**changes: Any) -> Route:
        data = {"id": "planted", "name": "planted", "description": "",
                "components": loop.components, "ports": loop.ports,
                "inputs": loop.inputs, "outputs": loop.outputs,
                "instructions": loop.instructions,
                "parameters": loop.parameters, "gaps": ()}
        data.update(changes)
        return Route(**data)

    defects["duplicate-role"] = audit(
        planted(components=loop.components + (
            Component("integrator", "accum", ("error",), ("y2",)),)))["failures"]
    defects["arity"] = audit(
        planted(components=(Component("integrator", "accum", (), ("i",)),
                            ) + loop.components[1:]))["failures"]
    defects["parameter"] = audit(
        planted(components=(Component("integrator", "accum", ("error",),
                                      ("integrator",), {"nope": 1}),)
                + loop.components[1:]))["failures"]
    defects["unproduced"] = audit(
        planted(instructions=(Instruction("sum", ("x", "ghost"), "error"),)
                + loop.instructions[1:]))["failures"]
    defects["missing-output"] = audit(
        planted(outputs={"level": "level", "ghost": "ghost"}))["failures"]
    defects["two-producers"] = audit(
        planted(instructions=loop.instructions + (
            Instruction("neg", ("x",), "level"),)))["failures"]

    root_run = _root_run(roots)
    coarse = _root_run(sqrt_route(precision=8, tolerance=Fraction(1, 10 ** 12)))

    marks = {
        "AB1": tracked and not tight.passed and not tight.range_ok,
        "AB2": clean and all(found for found in defects.values()),
        "AB3": (graph_loop["bindings"] == len(
                    [edge for edge in graph_loop["edges"]
                     if not edge["to"].startswith("output:")])
                and graph_loop["loop"] == "stateful"
                and len(graph_loop["feedback_edges"]) == 1
                and graph_root["loop"] == "none"
                and all(node["lowering"]["kind"] in {"component", "exact-core"}
                        for node in graph_root["nodes"])
                and all(node["lowering"]["kind"] == "component"
                        for node in graph_root["nodes"])),
        "AB4": ({component.op for component in loop.components}
                == {"accum", "quantize", "delay"}
                and {instruction.op for instruction in loop.instructions
                     if instruction.op in GLUE_OPS} == {"neg", "sum", "sat"}
                and all(node["lowering"]["material"] is None
                        for node in graph_loop["nodes"]
                        if node["lowering"]["kind"] == "exact-core")),
        "AB5": clean and root_run["passed"] and not coarse["passed"]
                and coarse["width"] > root_run["width"],
    }
    return {
        "marks": marks,
        "met": sum(1 for ok in marks.values() if ok),
        "tracked": [(run.input_value, run.mean, run.error, run.peak_integrator,
                     run.passed) for run in runs],
        "tight": (tight.range_ok, tight.peak_integrator, tight.passed),
        "defects": defects,
        "loop": {"nodes": len(graph_loop["nodes"]),
                 "component_nodes": sum(1 for node in graph_loop["nodes"]
                                        if node["lowering"]["kind"] == "component"),
                 "glue_nodes": sum(1 for node in graph_loop["nodes"]
                                   if node["lowering"]["kind"] == "exact-core"),
                 "edges": len(graph_loop["edges"]),
                 "feedback_edges": len(graph_loop["feedback_edges"]),
                 "loop": graph_loop["loop"]},
        "root": {"nodes": len(graph_root["nodes"]),
                 "edges": len(graph_root["edges"]),
                 "loop": graph_root["loop"],
                 "passed": root_run["passed"], "width": root_run["width"]},
        "bitstream": run_route(loop, Fraction(5, 8), 16).bitstream,
    }


def run_enclosure_route(route: Route, x: Any = Fraction(2)) -> Dict[str, Any]:
    """Run one stateless enclosure route at one input and judge its bracket.

    The run is real, not a topology audit: the route is advanced once on exact
    rationals, and its envelope must meet an independently computed ``sqrt_q``
    bracket and stay inside the route's declared tolerance.
    """
    from .exact_interval import sqrt_q

    value = _as_q(x, "x")
    _trace, env = _advance(route, value, 1)
    root = env["root"]
    checker = sqrt_q(value, route.parameters["precision"])
    lo, hi = max(root.lo, checker.lo), min(root.hi, checker.hi)
    overlap = lo <= hi
    return {"input": value, "root": root, "checker": checker,
            "width": root.width, "overlap": overlap,
            "passed": overlap and root.width <= route.parameters["tolerance"]}


def _root_run(route: Route) -> Dict[str, Any]:
    """Evaluate the square-root route once against an independent bracket."""
    return run_enclosure_route(route, Fraction(2))
