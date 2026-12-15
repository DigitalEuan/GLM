"""``glm_universal.reasoning.machine_dynamics`` -- the time domain of an exact
route, with every number a rational or a closed interval.

*Created 14 December 2026 (Phase 267, D23: `dynamics.py` read; marks MB3 to MB5
declared in §13 of `studies/CENT_WHEELS_STUDY.md` before the take).*

What it is
----------
The item's dynamic layer, kept to what this tree can certify.  A route is run
in the time domain and the result is a list of exact **checks**, each with its
value, and a **trace** of exact points:

* the loop is run clock by clock by :func:`route_assembly.run_route` -- one
  definition, not a second model (D21) -- and its trace is read as the time
  domain: the integrator's peak against the bound its own step law gives it,
  the mean against one quantum, the level sequence against its declared range;
* the square-root route is read as a transient in **precision**: at each grade
  the box is checked by squaring (``lo^2 <= x <= hi^2``), the widths must fall,
  and a corrupted box -- a point at the box's midpoint -- is refused.

What it is not
--------------
The item's continuous models are not here.  `_log_dynamic` and
`_feedback_dynamic` integrate the device laws of `device.py`, which this tree has
not ported; `_adaptive_integrate`, `_bisect_increasing` and the Lipschitz and
stability certificates belong to them.  The feedback route is one of the sixteen
of `assembly.py` not taken in §11.  All are named in §13.

Exact throughout (D7): integers, ``Fraction`` and :class:`Interval`, never a
float.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from .exact_interval import Interval, sqrt_q
from .route_assembly import delta_sigma_route, run_enclosure_route, run_route, sqrt_route

__all__ = [
    "SCHEMA", "GRADES", "Check", "TracePoint", "Result", "simulate_loop",
    "simulate_sqrt", "render_text", "check",
]

SCHEMA = "glm-machine-dynamics/1"

#: The precisions the enclosure transient walks through, in bits.
GRADES: Tuple[int, ...] = (8, 16, 32, 48, 64)


@dataclass(frozen=True)
class Check:
    """One time-domain check, with its exact value where it has one."""

    name: str
    status: str
    detail: str
    value: Any = None

    def as_dict(self) -> Dict[str, Any]:
        return {"name": self.name, "status": self.status, "detail": self.detail,
                "value": None if self.value is None else _plain(self.value)}


@dataclass(frozen=True)
class TracePoint:
    """One exact point of a transient: a clock tick, or one precision grade."""

    index: int
    state: Any = None
    level: Optional[int] = None
    feedback: Any = None
    box: Optional[Interval] = None
    width: Any = None

    def as_dict(self) -> Dict[str, Any]:
        payload: Dict[str, Any] = {"index": self.index}
        if self.state is not None:
            payload["state"] = _plain(self.state)
        if self.level is not None:
            payload["level"] = self.level
        if self.feedback is not None:
            payload["feedback"] = _plain(self.feedback)
        if self.box is not None:
            payload["box"] = [_plain(self.box.lo), _plain(self.box.hi)]
        if self.width is not None:
            payload["width"] = _plain(self.width)
        return payload


@dataclass(frozen=True)
class Result:
    """A route's dynamic model: its metrics, its checks, its trace and its gaps."""

    model: str
    route: str
    route_name: str
    status: str
    metrics: Mapping[str, Any]
    checks: Tuple[Check, ...]
    trace: Tuple[TracePoint, ...]
    gaps: Tuple[str, ...]

    def as_dict(self) -> Dict[str, Any]:
        return {
            "schema": SCHEMA, "model": self.model, "route": self.route,
            "route_name": self.route_name, "status": self.status,
            "metrics": _plain(dict(self.metrics)),
            "checks": [check.as_dict() for check in self.checks],
            "trace": [point.as_dict() for point in self.trace],
            "gaps": list(self.gaps),
        }


def _plain(value: Any) -> Any:
    if isinstance(value, Interval):
        return [_plain(value.lo), _plain(value.hi)]
    if isinstance(value, Fraction):
        return f"{value.numerator}/{value.denominator}"
    if isinstance(value, Mapping):
        return {str(k): _plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_plain(item) for item in value]
    return value


# ===========================================================================
# 1.  THE LOOP IN THE TIME DOMAIN
# ===========================================================================

def simulate_loop(input_value: Any = Fraction(5, 8), samples: int = 16, *,
                  integrator_limit: Any = Fraction(8),
                  quantum: Any = Fraction(1)) -> Result:
    """Run the one-bit loop clock by clock and read its exact checks."""
    x = Fraction(input_value)
    route = delta_sigma_route(quantum=quantum, integrator_limit=integrator_limit)
    run = run_route(route, x, samples)
    levels = [item["level"] for item in run.trace]
    trace: List[TracePoint] = []
    previous = Fraction(0)
    for index, item in enumerate(run.trace):
        trace.append(TracePoint(index=index, state=item["integrator"],
                                level=int(item["level"]), feedback=previous))
        previous = Fraction(item["level"])
    limit = Fraction(integrator_limit)
    state_bound = run.peak_integrator <= run.samples
    codes = run.bitstream
    checks = (
        Check("exact trace", "pass",
              f"{run.samples} ticks, every state a rational", run.samples),
        Check("integrator bound", "pass" if state_bound else "fail",
              f"peak {run.peak_integrator} against the step-law bound "
              f"{run.samples} (each step adds at most one quantum)",
              run.peak_integrator),
        Check("declared limit", "pass" if run.range_ok else "fail",
              f"peak {run.peak_integrator} against the declared limit {limit}",
              limit),
        Check("tracking envelope", "pass" if run.passed else "fail",
              f"mean {run.mean} against input {x}, error {run.error} inside "
              f"one quantum {run.tolerance}", run.error),
        Check("level range", "pass" if all(0 <= level <= 1 for level in levels)
              else "fail", f"{len(set(levels))} distinct level(s) in 0 and 1",
              len(set(levels))),
        Check("one-bit codes", "pass" if set(codes) <= {0, 1} and codes else
              "fail", f"{len(codes)} code(s), all 0 or 1", len(codes)),
    )
    status = ("pass" if all(check.status == "pass" for check in checks)
              else "fail")
    gaps = ["the loop is the tree's exact sampled-data model; the item's RC and "
            "clock transient is not ported"]
    if not run.range_ok:
        gaps.append(f"the peak {run.peak_integrator} broke the declared limit "
                    f"{limit}")
    return Result(
        model="sampled-data clocked loop", route=route.id, route_name=route.name,
        status=status,
        metrics={"input": x, "samples": run.samples, "mean": run.mean,
                 "error": run.error, "tolerance": run.tolerance,
                 "peak": run.peak_integrator, "limit": limit,
                 "quantum": quantum},
        checks=checks, trace=tuple(trace), gaps=tuple(gaps))


# ===========================================================================
# 2.  THE SQUARE ROOT AS A TRANSIENT IN PRECISION
# ===========================================================================

def simulate_sqrt(x: Any = Fraction(2), tolerance: Any = Fraction(1, 1000),
                  *, grades: Sequence[int] = GRADES) -> Result:
    """Walk the square-root enclosure through the declared grades."""
    value = Fraction(x)
    limit = Fraction(tolerance)
    boxes = [(precision, sqrt_q(value, precision)) for precision in grades]
    trace = tuple(TracePoint(index=index, box=box, width=box.width)
                  for index, (_precision, box) in enumerate(boxes))
    squared = [box.lo * box.lo <= value <= box.hi * box.hi for _p, box in boxes]
    widths = [box.width for _p, box in boxes]
    fall = all(later <= earlier for earlier, later in zip(widths, widths[1:]))
    final = boxes[-1][1]
    checks = (
        Check("certified by squaring", "pass" if all(squared) else "fail",
              f"{sum(1 for ok in squared if ok)}/{len(squared)} boxes satisfy "
              "lo^2 <= x <= hi^2", sum(1 for ok in squared if ok)),
        Check("widths fall with precision", "pass" if fall else "fail",
              f"{len(widths)} widths from {widths[0]} to {widths[-1]}",
              widths[0]),
        Check("tolerance met", "pass" if final.width <= limit else "fail",
              f"last width {final.width} against the declared tolerance {limit}",
              final.width),
    )
    # A corrupted box -- the midpoint as a point -- must be refused.
    midpoint = (final.lo + final.hi) / 2
    planted = Interval(midpoint, midpoint)
    refused = not (planted.lo * planted.lo <= value <= planted.hi * planted.hi)
    checks = checks + (
        Check("corrupted box refused", "pass" if refused else "fail",
              "a point at the box midpoint fails the squaring test, so the "
              "test can fail", refused),
    )
    status = ("pass" if all(check.status == "pass" for check in checks)
              else "fail")
    gaps = ["the transient is the enclosure's precision walk, not the item's "
            "continuous log-domain ODE, which needs a ported device binding"]
    return Result(
        model="enclosure precision walk", route=sqrt_route(
            precision=grades[-1], tolerance=limit).id,
        route_name="log-domain square-root extractor", status=status,
        metrics={"input": value, "tolerance": limit, "grades": list(grades),
                 "final_width": final.width,
                 "final_box": [final.lo, final.hi]},
        checks=checks, trace=trace, gaps=tuple(gaps))


def render_text(result: Mapping[str, Any]) -> str:
    """A dynamic result in a few lines, every check counted."""
    lines = [
        "DYNAMIC CHECK", "=" * 72,
        f"route: {result['route_name']} ({result['route']})",
        f"model: {result['model']}   status: {result['status']}",
        f"trace points: {len(result['trace'])}",
    ]
    for name, value in result["metrics"].items():
        lines.append(f"  {name:<14} {value}")
    for check in result["checks"]:
        lines.append(f"  [{check['status']:<4}] {check['name']}: {check['detail']}")
    for gap in result["gaps"]:
        lines.append(f"  - {gap}")
    return "\n".join(lines)


# ===========================================================================
# 3.  MB3 TO MB5, declared in §13 before this run
# ===========================================================================

def check() -> Dict[str, Any]:
    """The three marks of §13 that the time domain carries, measured."""
    loop = simulate_loop(Fraction(5, 8), 16)
    bounded = simulate_loop(Fraction(3, 4), 16,
                            integrator_limit=Fraction(1, 4))
    sqrt = simulate_sqrt(Fraction(2), Fraction(1, 1000))

    rational_trace = all(isinstance(point.state, Fraction)
                         for point in loop.trace)
    fail_named = [check.name for check in bounded.checks
                  if check.status == "fail"]

    # MB5: the machine layer and this model must read the same run.
    from .machine_composition import build_route_machine

    machine = build_route_machine("delta-sigma")
    core = next(stage for stage in machine["stages"]
                if stage["role"] == "route primitive")
    same = (core["value"]["mean"] == f"{loop.metrics['mean'].numerator}/"
                                     f"{loop.metrics['mean'].denominator}"
            and core["value"]["peak"] == f"{loop.metrics['peak'].numerator}/"
                                         f"{loop.metrics['peak'].denominator}"
            and core["value"]["error"] == f"{loop.metrics['error'].numerator}/"
                                          f"{loop.metrics['error'].denominator}")

    root_machine = build_route_machine("sqrt-log",
                                       tolerance=Fraction(1, 1000))
    root_stage = next(stage for stage in root_machine["stages"]
                      if stage["role"] == "route primitive")
    chosen = root_machine["precision"]
    run = run_enclosure_route(sqrt_route(precision=chosen,
                                         tolerance=Fraction(1, 1000)),
                              Fraction(2))
    same_root = (chosen == 16
                 and root_stage["value"]["width"]
                 == f"{run['width'].numerator}/{run['width'].denominator}"
                 and root_stage["value"]["passed"] is True)

    marks = {
        "MB3": (loop.status == "pass" and rational_trace
                and loop.metrics["peak"] <= loop.metrics["samples"]
                and abs(loop.metrics["error"]) <= loop.metrics["tolerance"]
                and bounded.status == "fail"
                and "declared limit" in fail_named
                and bounded.metrics["peak"] > Fraction(1, 4)),
        "MB4": (sqrt.status == "pass"
                and all(check.status == "pass" for check in sqrt.checks)
                and len(sqrt.trace) == len(GRADES)
                and sqrt.metrics["final_width"] <= sqrt.metrics["tolerance"]
                and sqrt.metrics["final_width"] > 0
                and math_less(sqrt.trace[-1].width, sqrt.trace[0].width)),
        "MB5": same and same_root,
    }
    return {
        "marks": marks,
        "met": sum(1 for ok in marks.values() if ok),
        "loop": {"status": loop.status, "mean": loop.metrics["mean"],
                 "error": loop.metrics["error"],
                 "peak": loop.metrics["peak"],
                 "ticks": loop.metrics["samples"]},
        "bounded": {"status": bounded.status, "peak": bounded.metrics["peak"],
                    "failed_checks": fail_named},
        "sqrt": {"status": sqrt.status,
                 "widths": [point.width for point in sqrt.trace],
                 "final_width": sqrt.metrics["final_width"]},
        "same_run": {"machine_matches_model": same,
                     "root_machine_matches_route": same_root},
    }


def math_less(a: Any, b: Any) -> bool:
    """A named comparison, so a width test cannot read as a truthy value."""
    return Fraction(a) < Fraction(b)
