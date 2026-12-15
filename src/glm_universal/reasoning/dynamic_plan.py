"""``glm_universal.reasoning.dynamic_plan`` -- the item's continuous device models,
run here on certified enclosures.

*Created 14 December 2026 (Phase 269, D23: `device.py`'s dynamic bindings read
with `dynamics.py`; marks DY1 to DY6 declared in §15 of
`studies/CENT_WHEELS_STUDY.md` before the take).*

What it is
----------
The two compute routes declare timing quantities, so they have a time domain.
This layer carries it:

* :func:`run_dynamic` selects one of the two declared rows and integrates it.
  The log-domain route is a two-node nonlinear diode/load flow, solved each step
  by a grid bisection of the log-node equation and a linear update of the output
  node.  The feedback route is a slope-normalized quadratic loop, solved each
  step in closed form (backward Euler turns it into one quadratic, and the
  physical root is the positive one).
* :func:`adaptive_integrate` is the item's step-doubling controller: one coarse
  step, two half steps, and the enclosed difference compared with
  ``atol + rtol*|state|``.  Only trials inside the budget are accepted.  The
  controller is a declared local estimate, not a global error bound.
* :func:`log_lipschitz`, :func:`feedback_lipschitz` and
  :func:`log_cross_lipschitz` are the item's row-sum derivative bounds over the
  certified state box, and :func:`log_stability_certificate` and
  :func:`feedback_stability_certificate` prove the declared flow has a unique
  attracting equilibrium there.
* :func:`global_error_envelope` reports the item's two certified forms -- local
  truncation with a triangular contraction (log) and local truncation with a
  negative scalar derivative (feedback) -- and its conditional Gronwall fallback,
  which says `certified: false` and returns a gap when the declared exponent
  limit is exceeded.

What it is not
--------------
No measured device, no simulator comparison, no buffer pole, no bias-network
bandwidth, no saturation recovery, no noise and no drift.  The item's
``design.solve_route`` is not called: the run reads a declared row, and a route
whose row does not exist is refused rather than given an invented transient.
There is no formal global ODE error bound, and the layer never says there is.

Exact throughout (D7): integers, ``Fraction`` and :class:`Interval`, never a
float.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence, Tuple

from .device_budget import thermal_voltage
from .exact_forms import decimal
from .exact_interval import Interval, exp_q, log_q, sqrt_q
from .route_assembly import run_enclosure_route, sqrt_route

__all__ = [
    "SCHEMA", "ROUTE_KEYS", "DEFAULT_SAMPLES", "MAX_SAMPLES", "DECLARED",
    "DEFAULT_INPUT", "DERIVED", "NONLINEAR_PRECISION", "NONLINEAR_BISECTION",
    "NONLINEAR_ROUND", "NONLINEAR_GRID", "ADAPTIVE_ATOL_LOG", "ADAPTIVE_ATOL_OUT",
    "ADAPTIVE_RTOL", "ADAPTIVE_MAX_STEPS", "ADAPTIVE_MIN_STEP",
    "ADAPTIVE_STEP_PLACES", "CERTIFICATE_ERROR_TARGET",
    "CERTIFICATE_GRONWALL_LIMIT", "DY6_CLAIM", "DynamicError", "TracePoint",
    "Run", "quantities", "quantity", "adaptive_integrate", "log_state_box",
    "feedback_state_box", "log_lipschitz", "log_cross_lipschitz",
    "feedback_lipschitz", "log_stability_certificate",
    "feedback_stability_certificate", "global_error_envelope", "run_dynamic",
    "render_text", "check",
]

SCHEMA = "glm-dynamic-plan/1"

#: The routes with a declared dynamic row.
ROUTE_KEYS: Tuple[str, ...] = ("sqrt-log", "sqrt-feedback")

DEFAULT_SAMPLES = 64
MAX_SAMPLES = 256

#: The nonlinear enclosure and bisection constants, as the item declares them.
NONLINEAR_PRECISION = 32
NONLINEAR_BISECTION = 36
NONLINEAR_ROUND = 12
NONLINEAR_GRID = 9

#: The declared local error budget and the controller's own limits.
ADAPTIVE_ATOL_LOG = Fraction(1, 10 ** 5)
ADAPTIVE_ATOL_OUT = Fraction(1, 10 ** 4)
ADAPTIVE_RTOL = Fraction(1, 10 ** 6)
ADAPTIVE_MAX_STEPS = 20_000
ADAPTIVE_MIN_STEP = Fraction(1, 10 ** 24)
ADAPTIVE_STEP_PLACES = 21

#: The declared envelope target and the Gronwall exponent limit.
CERTIFICATE_ERROR_TARGET = Fraction(1, 1000)
CERTIFICATE_GRONWALL_LIMIT = Fraction(50)

#: The claim the runs make, and nothing more.
DY6_CLAIM = ("a declared reference model integrated on certified enclosures; "
             "not a measured device, not simulator-validated, and without a "
             "formal global ODE error bound")

#: The item's own declared numbers, one row per route.  ``None`` is never used:
#: a quantity the row does not carry is refused, not invented.
DECLARED: Dict[str, Dict[str, Fraction]] = {
    "sqrt-log": {
        "V_ref": Fraction(1),
        "R_in": Fraction(1_000),
        "R_out": Fraction(1_000_000),
        "C_j": Fraction(1, 10 ** 11),
        "C_out": Fraction(1, 10 ** 11),
        "I_s": Fraction(1, 10 ** 9),
        "T": Fraction(300),
        "G": Fraction(1, 2),
        "V_out_ref": Fraction(1),
    },
    "sqrt-feedback": {
        "V_ref": Fraction(1),
        "V_supply": Fraction(5),
        "A": Fraction(1_000_000),
        "k": Fraction(1),
        "C_out": Fraction(1, 10 ** 11),
        "R_out": Fraction(1_000),
        "tau_cl": Fraction(1, 10 ** 7),
    },
}

#: The item's own default input of each row (its binding default).
DEFAULT_INPUT: Dict[str, Fraction] = {
    "sqrt-log": Fraction(1),
    "sqrt-feedback": Fraction(2),
}

#: The quantities each model derives from its row, so a row that does not carry
#: them cannot be run.
DERIVED: Dict[str, Tuple[str, ...]] = {
    "sqrt-log": ("V_T", "I_ref", "I_in", "V_log", "V_out", "V_supply",
                 "tau_log", "tau_out"),
    "sqrt-feedback": ("V_in", "V_out", "tau_out"),
}


class DynamicError(ValueError):
    """A row, a symbol, a box or a step is refused, with the reason."""


# ---------------------------------------------------------------------------
# exact helpers
# ---------------------------------------------------------------------------

def _round_up(value: Fraction, places: int = 18) -> Fraction:
    """Round a certified upper bound outward on a bounded decimal grid."""
    scale = 10 ** places
    scaled = value * scale
    upper = -((-scaled.numerator) // scaled.denominator)
    return Fraction(upper, scale)


def _round_outward(value: Interval, places: int = 12) -> Interval:
    """Widen an enclosure to a bounded decimal rational grid."""
    scale = 10 ** places
    lo_scaled = value.lo * scale
    hi_scaled = value.hi * scale
    lo = lo_scaled.numerator // lo_scaled.denominator
    hi = -((-hi_scaled.numerator) // hi_scaled.denominator)
    return Interval(Fraction(lo, scale), Fraction(hi, scale))


def _abs_interval(value: Interval) -> Interval:
    """The enclosure of ``|x|`` for ``x`` in ``value``."""
    if value.lo >= 0:
        return value
    if value.hi <= 0:
        return Interval(-value.hi, -value.lo)
    return Interval(Fraction(0), max(-value.lo, value.hi))


def _exp_interval(value: Interval, places: Optional[int] = None) -> Interval:
    """``exp`` of an enclosure: the lower end from the lower end, and so on."""
    return Interval(
        exp_q(value.lo, NONLINEAR_PRECISION, round_places=places).lo,
        exp_q(value.hi, NONLINEAR_PRECISION, round_places=places).hi,
    )


def _max_abs_interval(value: Interval) -> Fraction:
    return max(abs(value.lo), abs(value.hi))


def _round_step(value: Fraction) -> Fraction:
    """Round a step size to a bounded decimal grid (the item's controller grid)."""
    scale = 10 ** ADAPTIVE_STEP_PLACES
    return Fraction(round(value * scale), scale)


def _bisect_increasing(func: Callable[[Fraction], Interval],
                       lo: Fraction, hi: Fraction,
                       *, steps: int = NONLINEAR_BISECTION,
                       places: int = NONLINEAR_GRID) -> Interval:
    """Bisect a monotone increasing function on a fixed decimal grid."""
    scale = 10 ** places
    lo_scaled = lo * scale
    hi_scaled = hi * scale
    lo_index = lo_scaled.numerator // lo_scaled.denominator
    hi_index = -((-hi_scaled.numerator) // hi_scaled.denominator)
    if lo_index > hi_index:
        raise DynamicError("the bisection bracket is inverted")
    for _ in range(steps):
        if hi_index - lo_index <= 1:
            break
        mid = Fraction((lo_index + hi_index) // 2, scale)
        if func(mid).midpoint < 0:
            lo_index = (lo_index + hi_index) // 2
        else:
            hi_index = (lo_index + hi_index) // 2
    return Interval(Fraction(lo_index, scale), Fraction(hi_index, scale))


# ---------------------------------------------------------------------------
# the declared binding rows
# ---------------------------------------------------------------------------

def quantities(route_key: str, input_value: Any = None) -> Dict[str, Any]:
    """The declared row of one route with its derived quantities, exactly."""
    if route_key not in DECLARED:
        raise DynamicError(
            f"no declared dynamic row for route {route_key!r}; known: "
            + ", ".join(ROUTE_KEYS)
            + ". No transient is invented for a route without one.")
    row = DECLARED[route_key]
    x = Fraction(DEFAULT_INPUT[route_key] if input_value is None
                 else input_value)
    if x <= 0:
        raise DynamicError(f"the input must be positive, got {x}")
    q: Dict[str, Any] = dict(row)

    if route_key == "sqrt-log":
        v_t = thermal_voltage(row["T"])
        i_ref = row["V_ref"] / row["R_in"]
        i_in = i_ref * x
        ln_ratio = log_q(i_in / row["I_s"], 20)
        q["V_T"] = v_t
        q["I_ref"] = i_ref
        q["I_in"] = i_in
        q["input"] = x
        q["ln_ratio"] = ln_ratio
        q["V_log"] = Interval(v_t * ln_ratio.lo, v_t * ln_ratio.hi)
        i_out = row["I_s"] * _exp_interval(row["G"] * ln_ratio,
                                           NONLINEAR_ROUND)
        q["V_out"] = Interval(row["R_out"] * i_out.lo, row["R_out"] * i_out.hi)
        q["V_supply"] = 2 * row["V_out_ref"]
        q["tau_log"] = v_t / i_in * row["C_j"]
        q["tau_out"] = row["R_out"] * row["C_out"]
    else:
        q["V_in"] = row["V_ref"] * x
        q["input"] = x
        q["tau_out"] = row["R_out"] * row["C_out"]
        #  The output is the tree's own enclosure of the route's root, not a
        #  second solve (D21).
        run = run_enclosure_route(sqrt_route(precision=20), x)
        root = run["root"]
        q["V_out"] = Interval(row["V_ref"] * root.lo, row["V_ref"] * root.hi)

    for symbol in DERIVED[route_key]:
        if symbol not in q:
            raise DynamicError(
                f"the {route_key} row does not derive the declared quantity "
                f"{symbol!r}")
    return q


def quantity(q: Mapping[str, Any], symbol: str) -> Any:
    """One declared quantity, or a refusal naming it."""
    if symbol not in q:
        raise DynamicError(f"the dynamic model needs the declared quantity "
                           f"{symbol!r}; it is not in the row")
    return q[symbol]


# ---------------------------------------------------------------------------
# the controller
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Steps:
    """What the adaptive controller did, exactly."""

    accepted: int
    rejected: int
    min_step: Fraction
    max_step: Fraction
    max_local_error_ratio: Fraction
    max_rejected_error_ratio: Fraction
    local_defect_sum: Fraction
    local_truncation_sums: Tuple[Fraction, ...]
    max_state_widths: Tuple[Fraction, ...]


def _scaled_step_error(fine: Interval, coarse: Interval,
                       atol: Fraction, rtol: Fraction) -> Fraction:
    """One component's coarse/fine difference, normalized by its local budget."""
    scale = atol + rtol * max(_abs_interval(fine).hi, _abs_interval(coarse).hi)
    return _abs_interval(fine - coarse).hi / scale


def adaptive_integrate(
    step: Callable[[Tuple[Interval, ...], Fraction], Tuple[Interval, ...]],
    initial_state: Tuple[Interval, ...],
    *,
    t_final: Fraction,
    samples: int,
    error: Callable[[Tuple[Interval, ...], Tuple[Interval, ...]], Fraction],
    h0: Fraction,
    h_max: Fraction,
    local_truncation: Optional[
        Callable[[Tuple[Interval, ...], Fraction], Tuple[Fraction, ...]]] = None,
) -> Tuple[List[Tuple[Fraction, Tuple[Interval, ...]]], Steps]:
    """Integrate with exact step doubling and a declared local budget.

    A trial takes one step of size ``h`` and two of size ``h/2``.  The enclosed
    difference is compared with ``atol + rtol*|state|``; only trials inside it
    are accepted.  This controls a local estimate, not a global bound.
    """
    if samples < 1 or samples > MAX_SAMPLES:
        raise DynamicError(f"samples must be in 1..{MAX_SAMPLES}, got {samples}")
    if h_max <= 0 or h0 <= 0:
        raise DynamicError("the declared step sizes must be positive")
    sample_times = [t_final * index / samples for index in range(1, samples + 1)]
    state = initial_state
    time = Fraction(0)
    step_size = _round_step(h0 if h0 < h_max else h_max)
    accepted = 0
    rejected = 0
    max_ratio = Fraction(0)
    max_rejected_ratio = Fraction(0)
    local_defect_sum = Fraction(0)
    local_truncation_sums = [Fraction(0) for _ in initial_state]
    max_state_widths = [Fraction(0) for _ in initial_state]
    min_step: Optional[Fraction] = None
    max_step: Optional[Fraction] = None
    trace: List[Tuple[Fraction, Tuple[Interval, ...]]] = []

    for target in sample_times:
        while time < target:
            remaining = target - time
            if step_size > remaining:
                step_size = _round_step(remaining)

            coarse = step(state, step_size)
            half = step(state, step_size / 2)
            fine = step(half, step_size / 2)
            ratio = error(fine, coarse)

            if ratio <= 1:
                defect = max(_abs_interval(fine[index] - coarse[index]).hi
                             for index in range(len(fine)))
                local_defect_sum += defect
                if local_truncation is not None:
                    bounds = local_truncation(state, step_size)
                    if len(bounds) != len(initial_state):
                        raise DynamicError(
                            "the local truncation callback returned the wrong "
                            "dimension")
                    for index, bound in enumerate(bounds):
                        if bound < 0:
                            raise DynamicError(
                                "a local truncation bound must be nonnegative")
                        local_truncation_sums[index] += bound
                state = fine
                for index, item in enumerate(state):
                    if item.width > max_state_widths[index]:
                        max_state_widths[index] = item.width
                time += step_size
                accepted += 1
                if ratio > max_ratio:
                    max_ratio = ratio
                if min_step is None or step_size < min_step:
                    min_step = step_size
                if max_step is None or step_size > max_step:
                    max_step = step_size
                if ratio <= Fraction(1, 16):
                    factor = Fraction(2)
                elif ratio <= Fraction(1, 4):
                    factor = Fraction(3, 2)
                elif ratio <= Fraction(1, 2):
                    factor = Fraction(6, 5)
                elif ratio <= Fraction(4, 5):
                    factor = Fraction(21, 20)
                else:
                    factor = Fraction(1)
                step_size = _round_step(step_size * factor)
                if step_size > h_max:
                    step_size = h_max
            else:
                rejected += 1
                if ratio > max_rejected_ratio:
                    max_rejected_ratio = ratio
                factor = Fraction(4, 5) / ratio
                if factor < Fraction(1, 10):
                    factor = Fraction(1, 10)
                elif factor > Fraction(1, 2):
                    factor = Fraction(1, 2)
                step_size = _round_step(step_size * factor)
                if step_size < ADAPTIVE_MIN_STEP:
                    raise DynamicError(
                        "the adaptive step fell below the declared floor; the "
                        "local budget cannot be met")
            if accepted + rejected > ADAPTIVE_MAX_STEPS:
                raise DynamicError(
                    "the adaptive step budget is exhausted before the declared "
                    "horizon")
        trace.append((target, state))

    return trace, Steps(
        accepted=accepted, rejected=rejected,
        min_step=min_step if min_step is not None else Fraction(0),
        max_step=max_step if max_step is not None else Fraction(0),
        max_local_error_ratio=max_ratio,
        max_rejected_error_ratio=max_rejected_ratio,
        local_defect_sum=local_defect_sum,
        local_truncation_sums=tuple(local_truncation_sums),
        max_state_widths=tuple(max_state_widths))


# ---------------------------------------------------------------------------
# the continuous rates and the state boxes
# ---------------------------------------------------------------------------

def log_rate(q: Mapping[str, Any], v_log: Fraction) -> Interval:
    """Continuous log-node rate; its sign defines the forward-invariant box."""
    return (Interval.point(q["I_in"])
            - q["I_s"] * _exp_interval(Interval.point(v_log / q["V_T"]))
            ) / q["C_j"]


def log_output_rate(q: Mapping[str, Any], v_log: Fraction,
                    v_out: Fraction) -> Interval:
    """Continuous output-node rate for the same proof."""
    exp_out = _exp_interval(Interval.point(q["G"] * v_log / q["V_T"]))
    return (q["I_s"] * exp_out
            - Interval.point(v_out / q["R_out"])) / q["C_out"]


def feedback_rate(q: Mapping[str, Any], v_out: Fraction) -> Interval:
    """The unnormalized quadratic loop residual; its sign drives the box."""
    return Interval.point(
        q["A"] * (q["V_in"] - q["k"] * v_out * v_out / q["V_ref"]) - v_out)


def log_state_box(q: Mapping[str, Any]) -> Dict[str, Fraction]:
    """A continuous forward-invariant box for the log-domain model, certified."""
    v_open = q["V_T"] * log_q(q["I_in"] / q["I_s"], NONLINEAR_PRECISION)
    log_hi = v_open.hi
    margin = q["V_T"] / 1000
    for _ in range(64):
        f_lo = log_rate(q, Fraction(0))
        f_hi = log_rate(q, log_hi)
        if f_lo.lo >= 0 and f_hi.hi <= 0:
            break
        log_hi += margin
    else:
        raise DynamicError("could not certify a bounded log-node box")

    i_out_hi = (q["I_s"] * _exp_interval(
        Interval.point(q["G"] * log_hi / q["V_T"]))).hi
    out_hi = max(q["R_out"] * i_out_hi, _round_outward(q["V_out"]).hi)
    out_margin = max(abs(out_hi), Fraction(1)) / 10 ** 9
    for _ in range(64):
        f_out_lo = log_output_rate(q, Fraction(0), Fraction(0))
        f_out_hi = log_output_rate(q, log_hi, out_hi)
        if f_out_lo.lo >= 0 and f_out_hi.hi <= 0:
            break
        out_hi += out_margin
        out_margin *= 2
    else:
        raise DynamicError("could not certify a bounded output-node box")

    return {"v_log_lo": Fraction(0), "v_log_hi": log_hi,
            "v_out_lo": Fraction(0), "v_out_hi": out_hi}


def feedback_state_box(q: Mapping[str, Any]) -> Dict[str, Fraction]:
    """A continuous forward-invariant box for the slope-normalized loop."""
    v_hi = _round_outward(q["V_out"]).hi
    margin = max(abs(v_hi), Fraction(1)) / 10 ** 6
    for _ in range(64):
        f_lo = feedback_rate(q, Fraction(0))
        f_hi = feedback_rate(q, v_hi)
        if f_lo.lo >= 0 and f_hi.hi <= 0:
            break
        v_hi += margin
        margin *= 2
    else:
        raise DynamicError("could not certify a bounded feedback box")
    return {"v_lo": Fraction(0), "v_hi": v_hi}


def log_bounded_state_certificate(q: Mapping[str, Any],
                                  trace: Sequence["TracePoint"],
                                  box: Optional[Mapping[str, Fraction]] = None,
                                  ) -> Dict[str, Any]:
    """Prove the continuous log-domain state stays in a declared box.

    A caller-supplied box is checked without widening: the failure path is the
    point of it, so a too-small box returns a gap and is never repaired.
    """
    if box is None:
        state_box = log_state_box(q)
        source = "computed forward-invariant box"
    else:
        state_box = {"v_log_lo": Fraction(0),
                     "v_log_hi": Fraction(box["v_log_hi"]),
                     "v_out_lo": Fraction(0),
                     "v_out_hi": Fraction(box["v_out_hi"])}
        source = "caller-supplied box"

    log_lo, log_hi = state_box["v_log_lo"], state_box["v_log_hi"]
    out_lo, out_hi = state_box["v_out_lo"], state_box["v_out_hi"]
    f_log_lo = log_rate(q, log_lo)
    f_log_hi = log_rate(q, log_hi)
    f_out_lo = log_output_rate(q, log_lo, out_lo)
    f_out_hi = log_output_rate(q, log_hi, out_hi)
    proof_ok = (log_hi > log_lo and out_hi > out_lo
                and f_log_lo.lo >= 0 and f_log_hi.hi <= 0
                and f_out_lo.lo >= 0 and f_out_hi.hi <= 0)

    trace_ok = bool(trace)
    for point in trace:
        if point.aux is None:
            trace_ok = False
            break
        if not (log_lo <= point.aux.lo <= point.aux.hi <= log_hi
                and out_lo <= point.output.lo <= point.output.hi <= out_hi):
            trace_ok = False
            break

    status = "pass" if proof_ok and trace_ok else "gap"
    detail = (
        f"forward-invariant box V_log in [0, {decimal(log_hi)}] V and V_out in "
        f"[0, {decimal(out_hi)}] V: the boundary rates have the required signs "
        f"and every numeric interval is contained"
        if status == "pass" else
        f"box not certified (source: {source}): boundary rates "
        f"f_log(0)={decimal(f_log_lo.lo)}, f_log(hi)={decimal(f_log_hi.hi)}, "
        f"f_out(0)={decimal(f_out_lo.lo)}, f_out(hi)={decimal(f_out_hi.hi)}; "
        f"numeric trace contained={trace_ok}")
    return {"status": status,
            "method": "continuous forward-invariance on a declared state box",
            "source": source, "box": state_box,
            "trace_contained": trace_ok, "detail": detail}


def feedback_bounded_state_certificate(
    q: Mapping[str, Any], trace: Sequence["TracePoint"],
    box: Optional[Mapping[str, Fraction]] = None) -> Dict[str, Any]:
    """Prove the continuous quadratic loop stays between 0 and its box top."""
    if box is None:
        state_box = feedback_state_box(q)
        source = "computed forward-invariant box"
    else:
        state_box = {"v_lo": Fraction(0), "v_hi": Fraction(box["v_hi"])}
        source = "caller-supplied box"

    v_lo, v_hi = state_box["v_lo"], state_box["v_hi"]
    f_lo = feedback_rate(q, v_lo)
    f_hi = feedback_rate(q, v_hi)
    proof_ok = v_hi > v_lo and f_lo.lo >= 0 and f_hi.hi <= 0

    trace_ok = bool(trace)
    for point in trace:
        if not (v_lo <= point.output.lo <= point.output.hi <= v_hi):
            trace_ok = False
            break

    status = "pass" if proof_ok and trace_ok else "gap"
    detail = (
        f"forward-invariant box V_out in [0, {decimal(v_hi)}] V: f(0) >= 0, "
        f"f(hi) <= 0, and every numeric interval is contained"
        if status == "pass" else
        f"box not certified (source: {source}): f(0)={decimal(f_lo.lo)}, "
        f"f(hi)={decimal(f_hi.hi)}; numeric trace contained={trace_ok}")
    return {"status": status,
            "method": "continuous forward-invariance on a declared state box",
            "source": source, "box": state_box,
            "trace_contained": trace_ok, "detail": detail}


# ---------------------------------------------------------------------------
# the derivative bounds and the stability certificates
# ---------------------------------------------------------------------------

def log_cross_lipschitz(q: Mapping[str, Any],
                        box: Mapping[str, Fraction]) -> Fraction:
    """Bound the log-node to output-node coupling over the state box."""
    exp_out = _exp_interval(
        Interval.point(q["G"] * box["v_log_hi"] / q["V_T"]))
    return q["I_s"] * q["G"] * exp_out.hi / (q["V_T"] * q["C_out"])


def log_lipschitz(q: Mapping[str, Any],
                  box: Mapping[str, Fraction]) -> Fraction:
    """Row-sum Lipschitz bound over the certified log-domain box."""
    v_hi = box["v_log_hi"]
    exp_log = _exp_interval(Interval.point(v_hi / q["V_T"]))
    exp_out = _exp_interval(Interval.point(q["G"] * v_hi / q["V_T"]))
    j11 = q["I_s"] * exp_log.hi / (q["V_T"] * q["C_j"])
    j21 = q["I_s"] * q["G"] * exp_out.hi / (q["V_T"] * q["C_out"])
    j22 = 1 / (q["R_out"] * q["C_out"])
    return max(j11, j21 + j22)


def feedback_rate_interval(q: Mapping[str, Any], v: Interval) -> Interval:
    """The slope-normalized rate over an interval of output voltages."""
    residual = (q["A"] * (Interval.point(q["V_in"])
                           - q["k"] * v * v / q["V_ref"]) - v)
    slope = 1 + 2 * q["A"] * q["k"] * v / q["V_ref"]
    return residual / (q["tau_cl"] * slope)


def feedback_derivative_interval(q: Mapping[str, Any],
                                 v: Interval) -> Interval:
    """The derivative of the slope-normalized rate over an interval."""
    residual = (q["A"] * (Interval.point(q["V_in"])
                           - q["k"] * v * v / q["V_ref"]) - v)
    slope = 1 + 2 * q["A"] * q["k"] * v / q["V_ref"]
    residual_prime = -2 * q["A"] * q["k"] * v / q["V_ref"] - 1
    slope_prime = 2 * q["A"] * q["k"] / q["V_ref"]
    return ((residual_prime * slope - residual * slope_prime)
            / (q["tau_cl"] * slope * slope))


def feedback_derivative_negative(q: Mapping[str, Any],
                                 box: Mapping[str, Fraction],
                                 *, cells: int = 2 ** NONLINEAR_GRID) -> bool:
    """Certify a negative scalar derivative by exact interval subdivision.

    The whole-box evaluation overestimates the derivative because numerator and
    denominator are treated independently.  Splitting the box into rational
    cells removes enough of that dependency; any unresolved cell returns
    ``False``.
    """
    lo, hi = box["v_lo"], box["v_hi"]
    for index in range(cells):
        left = lo + (hi - lo) * Fraction(index, cells)
        right = lo + (hi - lo) * Fraction(index + 1, cells)
        if feedback_derivative_interval(q, Interval(left, right)).hi >= 0:
            return False
    return True


def feedback_lipschitz(q: Mapping[str, Any],
                       box: Mapping[str, Fraction]) -> Fraction:
    """Interval derivative bound for the slope-normalized feedback loop."""
    derivative = feedback_derivative_interval(
        q, Interval(Fraction(0), box["v_hi"]))
    return _max_abs_interval(derivative)


def log_second_derivative_bound(q: Mapping[str, Any],
                                box: Mapping[str, Fraction],
                                ) -> Tuple[Fraction, Fraction]:
    """Certified bounds on ``|V_log''|`` and ``|V_out''|`` over a state box."""
    v = Interval(box["v_log_lo"], box["v_log_hi"])
    out = Interval(box["v_out_lo"], box["v_out_hi"])
    exp_log = _exp_interval(v / q["V_T"])
    exp_out = _exp_interval(q["G"] * v / q["V_T"])
    f_log = (Interval.point(q["I_in"]) - q["I_s"] * exp_log) / q["C_j"]
    f_out = (q["I_s"] * exp_out - out / q["R_out"]) / q["C_out"]
    j11 = -q["I_s"] * exp_log / (q["V_T"] * q["C_j"])
    j21 = q["I_s"] * q["G"] * exp_out / (q["V_T"] * q["C_out"])
    j22 = -1 / (q["R_out"] * q["C_out"])
    return (_max_abs_interval(j11 * f_log),
            _max_abs_interval(j21 * f_log + j22 * f_out))


def feedback_second_derivative_bound(q: Mapping[str, Any],
                                     box: Mapping[str, Fraction]) -> Fraction:
    """Certified bound on ``|V_out''|`` over the feedback state box."""
    v = Interval(box["v_lo"], box["v_hi"])
    return _max_abs_interval(
        feedback_derivative_interval(q, v) * feedback_rate_interval(q, v))


def log_stability_certificate(q: Mapping[str, Any],
                              box: Mapping[str, Fraction]) -> Dict[str, Any]:
    """Prove the monotone two-node flow converges inside its state box."""
    f_log_lo = log_rate(q, box["v_log_lo"])
    f_log_hi = log_rate(q, box["v_log_hi"])
    f_out_lo = log_output_rate(q, box["v_log_lo"], box["v_out_lo"])
    f_out_hi = log_output_rate(q, box["v_log_hi"], box["v_out_hi"])
    exp_log = _exp_interval(Interval(box["v_log_lo"], box["v_log_hi"]))
    j11 = -q["I_s"] * exp_log / (q["V_T"] * q["C_j"])
    cross = log_cross_lipschitz(q, box)
    decay = 1 / (q["R_out"] * q["C_out"])
    proof = (f_log_lo.lo >= 0 and f_log_hi.hi <= 0
             and f_out_lo.lo >= 0 and f_out_hi.hi <= 0
             and j11.hi < 0 and cross > 0 and decay > 0)
    return {
        "status": "pass" if proof else "gap",
        "method": "monotone triangular flow on the forward-invariant box",
        "box": dict(box),
        "self_derivative": j11.hi,
        "cross_coupling": cross,
        "output_decay": decay,
        "detail": (
            "log-node and output-node boundary rates point inward; the log-node "
            "self-derivative is negative, the output self-derivative is "
            "negative and the log-to-output coupling is positive, so the "
            "declared triangular flow has a unique attracting equilibrium in "
            "the box" if proof else
            "the monotone triangular stability signs are not all certified"),
    }


def feedback_stability_certificate(q: Mapping[str, Any],
                                   box: Mapping[str, Fraction]) -> Dict[str, Any]:
    """Prove the scalar slope-normalized loop is a stable gradient flow."""
    f_lo = feedback_rate(q, box["v_lo"])
    f_hi = feedback_rate(q, box["v_hi"])
    derivative_negative = feedback_derivative_negative(q, box)
    proof = f_lo.lo >= 0 and f_hi.hi <= 0 and derivative_negative
    return {
        "status": "pass" if proof else "gap",
        "method": "negative scalar derivative on a subdivided invariant box",
        "box": dict(box),
        "derivative_negative": derivative_negative,
        "detail": (
            "f(0) >= 0, f(hi) <= 0 and the derivative is certified negative on "
            "every rational subinterval, so the scalar flow has a unique stable "
            "equilibrium in the box" if proof else
            "the scalar stability signs or the negative derivative are not "
            "certified"),
    }


# ---------------------------------------------------------------------------
# the steps
# ---------------------------------------------------------------------------

def log_step(q: Mapping[str, Any], state: Tuple[Interval, Interval],
             h: Fraction) -> Tuple[Interval, Interval]:
    """One backward-Euler step of the two-node diode/load flow."""
    v_log, v_out = state
    old_log = v_log.midpoint
    c_term = q["C_j"] / h
    v_t = q["V_T"]

    def equation(value: Fraction) -> Interval:
        return (Interval.point(c_term * (value - old_log))
                + q["I_s"] * _exp_interval(Interval.point(value / v_t),
                                           NONLINEAR_ROUND)
                - Interval.point(q["I_in"]))

    lo = old_log
    if equation(lo).midpoint > 0:
        lo -= 2 * v_t
        for _ in range(16):
            if equation(lo).midpoint <= 0:
                break
            lo -= 2 * v_t
        else:
            raise DynamicError("could not bracket the log-node equation below")
    v_open = (v_t * log_q(q["I_in"] / q["I_s"], NONLINEAR_PRECISION)).midpoint
    hi = v_open + 2 * v_t
    if equation(hi).midpoint < 0:
        for _ in range(16):
            hi += 2 * v_t
            if equation(hi).midpoint >= 0:
                break
        else:
            raise DynamicError("could not bracket the log-node equation above")
    new_log = _bisect_increasing(equation, lo, hi)

    i_out = q["I_s"] * _exp_interval(q["G"] * new_log / v_t,
                                     NONLINEAR_ROUND)
    new_out = ((v_out + h * i_out / q["C_out"])
               / (1 + h / (q["R_out"] * q["C_out"])))
    return (_round_outward(new_log), _round_outward(new_out))


def feedback_coefficients(q: Mapping[str, Any], old_out: Fraction,
                          h: Fraction) -> Tuple[Fraction, Fraction, Fraction]:
    """The quadratic ``a V^2 + b V - c`` that backward Euler writes down.

    ``a = A*k*(2 + h/tau)/V_ref``, ``b = 1 + h/tau - 2*A*k*V_old/V_ref`` and
    ``c = V_old + (h/tau)*A*V_in``.  The constant term is negative, so the
    physical root is the unique positive one.
    """
    ratio = h / q["tau_cl"]
    a = q["A"] * q["k"] * (2 + ratio) / q["V_ref"]
    b = 1 + ratio - 2 * q["A"] * q["k"] * old_out / q["V_ref"]
    c = old_out + ratio * q["A"] * q["V_in"]
    return a, b, c


def feedback_step(q: Mapping[str, Any], state: Tuple[Interval, ...],
                  h: Fraction) -> Tuple[Interval, ...]:
    """One exact backward-Euler step of the slope-normalized quadratic loop."""
    old_out = state[0]
    a, b, c = feedback_coefficients(q, old_out.midpoint, h)
    disc = b * b + 4 * a * c
    if disc <= 0:
        raise DynamicError(
            "the backward-Euler discriminant is not positive; the physical "
            "root does not exist")
    root = sqrt_q(disc, NONLINEAR_PRECISION)
    return (_round_outward((root - b) / (2 * a)),)


# ---------------------------------------------------------------------------
# the global error envelope
# ---------------------------------------------------------------------------

def global_error_envelope(
    route_key: str, q: Mapping[str, Any], box: Mapping[str, Fraction],
    steps: Steps, *, proof_box: Optional[Mapping[str, Fraction]] = None,
    local_sums: Optional[Sequence[Fraction]] = None,
    widths: Optional[Sequence[Fraction]] = None,
) -> Dict[str, Any]:
    """Build the item's global error report from the local truncation terms.

    Two forms are certified: the log route's triangular contraction and the
    feedback route's negative scalar derivative.  The Gronwall fallback is
    conditional -- its local term is a step-doubling estimate -- and it returns
    a gap when the declared exponent limit is passed.
    """
    proof = dict(proof_box or box)
    sums = tuple(steps.local_truncation_sums if local_sums is None else local_sums)
    state_widths = tuple(steps.max_state_widths if widths is None else widths)
    local_sum = sum(sums, Fraction(0))

    if (route_key == "sqrt-log" and len(sums) == 2
            and len(state_widths) == 2):
        first = sums[0] + state_widths[0]
        cross = log_cross_lipschitz(q, proof)
        decay = 1 / (q["R_out"] * q["C_out"])
        second = sums[1] + state_widths[1] + (cross / decay) * first
        envelope = _round_up(second)
        within = envelope <= CERTIFICATE_ERROR_TARGET
        return {
            "status": "pass" if within else "gap",
            "method": "certified local truncation + triangular contraction",
            "certified": True,
            "lipschitz_bound": None,
            "time_horizon": 12 * q["tau_out"],
            "exponent": None,
            "local_defect_sum": steps.local_defect_sum,
            "local_truncation_sum": local_sum,
            "local_truncation_components": list(sums),
            "interval_widths": list(state_widths),
            "state_bound": _round_up(first),
            "envelope": envelope,
            "target": CERTIFICATE_ERROR_TARGET,
            "within_target": within,
            "detail": (
                f"certified backward-Euler local truncation h^2 M2/2 with the "
                f"triangular contraction: state bound {decimal(_round_up(first))} V, "
                f"output bound {decimal(envelope)} V; the declared target "
                f"{decimal(CERTIFICATE_ERROR_TARGET)} V is "
                f"{'met' if within else 'exceeded'}"),
        }

    if (route_key == "sqrt-feedback" and len(sums) == 1
            and len(state_widths) == 1):
        if feedback_derivative_negative(q, proof):
            envelope = _round_up(sums[0] + state_widths[0])
            within = envelope <= CERTIFICATE_ERROR_TARGET
            return {
                "status": "pass" if within else "gap",
                "method": "certified local truncation + negative scalar derivative",
                "certified": True,
                "lipschitz_bound": None,
                "time_horizon": 12 * q["tau_cl"],
                "exponent": None,
                "local_defect_sum": steps.local_defect_sum,
                "local_truncation_sum": local_sum,
                "local_truncation_components": list(sums),
                "interval_widths": list(state_widths),
                "state_bound": envelope,
                "envelope": envelope,
                "target": CERTIFICATE_ERROR_TARGET,
                "within_target": within,
                "detail": (
                    f"certified backward-Euler local truncation h^2 M2/2 with a "
                    f"strictly negative scalar derivative over the certified "
                    f"box: output bound {decimal(envelope)} V; the declared "
                    f"target {decimal(CERTIFICATE_ERROR_TARGET)} V is "
                    f"{'met' if within else 'exceeded'}"),
            }

    if route_key == "sqrt-log":
        lipschitz = _round_up(log_lipschitz(q, box))
        horizon = 12 * q["tau_out"]
    elif route_key == "sqrt-feedback":
        lipschitz = _round_up(feedback_lipschitz(q, box))
        horizon = 12 * q["tau_cl"]
    else:
        raise DynamicError(f"no global envelope for route {route_key!r}")

    exponent = _round_up(lipschitz * horizon)
    if exponent > CERTIFICATE_GRONWALL_LIMIT:
        envelope = None
        within = False
        detail = (f"the global error stays conditional: the Gronwall exponent "
                  f"L*T={decimal(exponent)} passes the declared envelope limit "
                  f"{decimal(CERTIFICATE_GRONWALL_LIMIT)}; the local defect sum "
                  f"{decimal(steps.local_defect_sum)} is a step-doubling "
                  f"estimate, not a certified local error bound")
    else:
        envelope = _round_up(
            steps.local_defect_sum
            * _exp_interval(Interval.point(exponent)).hi)
        within = envelope <= CERTIFICATE_ERROR_TARGET
        detail = (f"conditional Gronwall envelope {decimal(envelope)} V from "
                  f"L={decimal(lipschitz)} and the local defect sum "
                  f"{decimal(steps.local_defect_sum)}; the local term is a "
                  f"step-doubling estimate, not a certified local error bound")
    return {
        "status": "gap",
        "method": "Gronwall envelope from the step-doubling defect (conditional)",
        "certified": False,
        "lipschitz_bound": lipschitz,
        "time_horizon": horizon,
        "exponent": exponent,
        "local_defect_sum": steps.local_defect_sum,
        "local_truncation_sum": local_sum if sums else None,
        "local_truncation_components": list(sums) if sums else None,
        "interval_widths": list(state_widths) if state_widths else None,
        "envelope": envelope,
        "target": CERTIFICATE_ERROR_TARGET,
        "within_target": within,
        "detail": detail,
    }


# ---------------------------------------------------------------------------
# a run
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class TracePoint:
    """One sampled state, every field an enclosure."""

    tick: int
    time: Fraction
    output: Interval
    target: Interval
    aux: Optional[Interval] = None

    def as_dict(self) -> Dict[str, Any]:
        payload = {"tick": self.tick,
                   "time": f"{self.time.numerator}/{self.time.denominator}",
                   "output": _iv(self.output),
                   "target": _iv(self.target)}
        if self.aux is not None:
            payload["aux"] = _iv(self.aux)
        return payload


def _iv(value: Interval) -> Dict[str, str]:
    return {"lo": f"{value.lo.numerator}/{value.lo.denominator}",
            "hi": f"{value.hi.numerator}/{value.hi.denominator}",
            "lo_text": decimal(value.lo, 15),
            "hi_text": decimal(value.hi, 15)}


@dataclass(frozen=True)
class Run:
    """One route's continuous run: checks, trace, certificates and gaps."""

    route: str
    model: str
    status: str
    input_value: Fraction
    samples: int
    steps: Steps
    metrics: Mapping[str, Any]
    checks: Tuple[Mapping[str, str], ...]
    trace: Tuple[TracePoint, ...]
    certificates: Mapping[str, Any]
    gaps: Tuple[str, ...]

    def as_dict(self) -> Dict[str, Any]:
        return {
            "schema": SCHEMA, "route": self.route, "model": self.model,
            "status": self.status,
            "input": f"{self.input_value.numerator}/"
                     f"{self.input_value.denominator}",
            "samples": self.samples,
            "steps": {"accepted": self.steps.accepted,
                      "rejected": self.steps.rejected,
                      "min_step": decimal(self.steps.min_step, 21),
                      "max_step": decimal(self.steps.max_step, 21),
                      "max_local_error_ratio":
                          decimal(self.steps.max_local_error_ratio),
                      "local_defect_sum":
                          decimal(self.steps.local_defect_sum)},
            "metrics": {key: (decimal(value, 18) if isinstance(value, Fraction)
                              else value)
                        for key, value in self.metrics.items()},
            "checks": [dict(row) for row in self.checks],
            "trace": [point.as_dict() for point in self.trace],
            "certificates": {
                name: {key: (decimal(value, 18) if isinstance(value, Fraction)
                             else value)
                       for key, value in cert.items() if key != "box"}
                for name, cert in self.certificates.items()},
            "gaps": list(self.gaps),
            "claim": DY6_CLAIM,
        }

    def render_text(self) -> str:
        lines = ["=" * 78, "CONTINUOUS DEVICE MODEL", "=" * 78,
                 f"Route: {self.route}", f"Model: {self.model}",
                 f"Status: {self.status}",
                 f"Input {decimal(self.input_value)} at {self.samples} samples",
                 "",
                 f"Steps: {self.steps.accepted} accepted / "
                 f"{self.steps.rejected} rejected; range "
                 f"{decimal(self.steps.min_step, 21)}.."
                 f"{decimal(self.steps.max_step, 21)} s; max local ratio "
                 f"{decimal(self.steps.max_local_error_ratio)}",
                 "", "Checks"]
        for row in self.checks:
            lines.append(f"  [{row['status']:<4}] {row['name']}: "
                         f"{row['detail']}")
        lines.extend(("", "Trace (selected)"))
        picks = [self.trace[0], self.trace[len(self.trace) // 2],
                 self.trace[-1]] if len(self.trace) > 2 else list(self.trace)
        for point in picks:
            lines.append(f"  t={decimal(point.time, 21):>24} "
                         f"V_out in [{decimal(point.output.lo, 15)}, "
                         f"{decimal(point.output.hi, 15)}]")
        lines.extend(("", "Remaining gaps"))
        for gap in self.gaps:
            lines.append(f"  - {gap}")
        return "\n".join(lines)


def _run_log(q: Mapping[str, Any], samples: int,
             box: Optional[Mapping[str, Fraction]]) -> Run:
    tau_out = q["tau_out"]
    t_final = 12 * tau_out
    target = _round_outward(q["V_out"])

    def error(fine: Tuple[Interval, ...],
              coarse: Tuple[Interval, ...]) -> Fraction:
        return max(
            _scaled_step_error(fine[0], coarse[0], ADAPTIVE_ATOL_LOG,
                               ADAPTIVE_RTOL),
            _scaled_step_error(fine[1], coarse[1], ADAPTIVE_ATOL_OUT,
                               ADAPTIVE_RTOL))

    proof_box = log_state_box(q)
    bound_log, bound_out = log_second_derivative_bound(q, proof_box)

    def truncation(state: Tuple[Interval, ...],
                   h: Fraction) -> Tuple[Fraction, ...]:
        factor = h * h / 2
        return (_round_up(factor * bound_log), _round_up(factor * bound_out))

    h0 = min(t_final / (4 * samples), q["tau_log"] / 8)
    trace, steps = adaptive_integrate(
        lambda state, h: log_step(q, (state[0], state[1]), h),
        (Interval.point(Fraction(0)), Interval.point(Fraction(0))),
        t_final=t_final, samples=samples, error=error, h0=h0,
        h_max=tau_out, local_truncation=truncation)

    points: List[TracePoint] = []
    monotonic = True
    range_ok = True
    final_error = Fraction(1)
    previous: Optional[Interval] = None
    for index, (when, state) in enumerate(trace, 1):
        output = _round_outward(state[1])
        if previous is not None and output.lo + Fraction(1, 10 ** 9) < previous.lo:
            monotonic = False
        if output.hi > q["V_supply"]:
            range_ok = False
        if target.midpoint > 0:
            final_error = _abs_interval(target - output).hi / target.midpoint
        points.append(TracePoint(tick=index, time=when, output=output,
                                 target=target,
                                 aux=_round_outward(state[0])))
        previous = output

    bounded = log_bounded_state_certificate(q, points, box=box)
    envelope = global_error_envelope("sqrt-log", q, bounded["box"], steps,
                                     proof_box=proof_box)
    stability = log_stability_certificate(q, proof_box)
    settling = final_error <= Fraction(1, 100)
    status = ("partial"
              if (settling and monotonic and range_ok
                  and bounded["status"] == "pass"
                  and stability["status"] == "pass") else "gap")
    checks = (
        {"name": "two-node nonlinear ODE", "status": "pass",
         "detail": f"{steps.accepted} accepted step(s); V_log and V_out are "
                   f"integrated as exact interval states through the diode and "
                   f"output-load equations"},
        {"name": "large-signal settling",
         "status": "pass" if settling else "gap",
         "detail": f"final relative error {decimal(final_error)} <= 1/100"},
        {"name": "monotonic output",
         "status": "pass" if monotonic else "gap",
         "detail": "the nonlinear output is nondecreasing at the declared step"},
        {"name": "output range", "status": "pass" if range_ok else "gap",
         "detail": f"output peak {decimal(points[-1].output.hi)} V <= supply "
                   f"{decimal(q['V_supply'])} V"},
        {"name": "adaptive step control", "status": "pass",
         "detail": f"{steps.accepted} accepted / {steps.rejected} rejected; "
                   f"max normalized step-doubling error "
                   f"{decimal(steps.max_local_error_ratio)} <= 1; local "
                   f"estimate only"},
        {"name": "bounded-state certificate", "status": bounded["status"],
         "detail": bounded["detail"]},
        {"name": "large-signal stability", "status": stability["status"],
         "detail": stability["detail"]},
        {"name": "global error envelope", "status": envelope["status"],
         "detail": envelope["detail"]},
    )
    gaps = (
        f"Bounded state: {bounded['detail']}. Global error: "
        f"{envelope['detail']}.",
        "C_j and C_out are declared reference capacitances, not measured diode "
        "or board parasitics; the buffer pole, the bias-network bandwidth and "
        "saturation recovery are absent.",
        "No thermal drift, 1/f noise, measured diode model or fabrication "
        "evidence is attached, and the local truncation term is a declared "
        "second-derivative bound, not a formal global ODE error bound.",
    )
    metrics = {
        "tau_log": q["tau_log"], "tau_out": tau_out,
        "max_local_error_ratio": steps.max_local_error_ratio,
        "local_defect_sum": steps.local_defect_sum,
        "final_relative_error": final_error,
        "target_volts": target.midpoint,
        "v_log_final": points[-1].aux.midpoint if points[-1].aux else None,
        "v_out_final": points[-1].output.midpoint,
        "bounded_state_status": bounded["status"],
        "global_error_status": envelope["status"],
    }
    return Run(route="sqrt-log",
               model="nonlinear large-signal two-node diode/load adaptive "
                     "backward-Euler transient",
               status=status, input_value=q["input"], samples=samples,
               steps=steps, metrics=metrics, checks=checks,
               trace=tuple(points),
               certificates={"bounded_state": bounded,
                             "global_error": envelope,
                             "stability": stability},
               gaps=gaps)


def _run_feedback(q: Mapping[str, Any], samples: int,
                  box: Optional[Mapping[str, Fraction]]) -> Run:
    tau_cl = q["tau_cl"]
    t_final = 12 * tau_cl
    target = _round_outward(q["V_out"])

    def error(fine: Tuple[Interval, ...],
              coarse: Tuple[Interval, ...]) -> Fraction:
        return _scaled_step_error(fine[0], coarse[0], ADAPTIVE_ATOL_OUT,
                                  ADAPTIVE_RTOL)

    proof_box = feedback_state_box(q)
    bound = feedback_second_derivative_bound(q, proof_box)

    def truncation(state: Tuple[Interval, ...],
                   h: Fraction) -> Tuple[Fraction, ...]:
        return (_round_up(h * h * bound / 2),)

    h0 = min(t_final / (4 * samples), tau_cl / 16)
    trace, steps = adaptive_integrate(
        lambda state, h: feedback_step(q, (state[0],), h),
        (Interval.point(Fraction(0)),),
        t_final=t_final, samples=samples, error=error, h0=h0,
        h_max=tau_cl, local_truncation=truncation)

    points: List[TracePoint] = []
    monotonic = True
    range_ok = True
    final_error = Fraction(1)
    previous: Optional[Interval] = None
    for index, (when, state) in enumerate(trace, 1):
        output = _round_outward(state[0])
        if previous is not None and output.lo + Fraction(1, 10 ** 9) < previous.lo:
            monotonic = False
        if output.hi > q["V_supply"]:
            range_ok = False
        if target.midpoint > 0:
            final_error = _abs_interval(target - output).hi / target.midpoint
        points.append(TracePoint(tick=index, time=when, output=output,
                                 target=target))
        previous = output

    bounded = feedback_bounded_state_certificate(q, points, box=box)
    envelope = global_error_envelope("sqrt-feedback", q, bounded["box"], steps,
                                     proof_box=proof_box)
    stability = feedback_stability_certificate(q, proof_box)
    settling = final_error <= Fraction(1, 100)
    status = ("partial"
              if (settling and monotonic and range_ok
                  and bounded["status"] == "pass"
                  and stability["status"] == "pass") else "gap")
    checks = (
        {"name": "nonlinear closed-loop ODE", "status": "pass",
         "detail": f"{steps.accepted} accepted step(s); the quadratic loop is "
                   f"integrated as exact interval states, normalized to the "
                   f"declared small-signal pole tau_cl"},
        {"name": "large-signal settling",
         "status": "pass" if settling else "gap",
         "detail": f"final relative error {decimal(final_error)} <= 1/100"},
        {"name": "monotonic output",
         "status": "pass" if monotonic else "gap",
         "detail": "the nonlinear output is nondecreasing at the declared step"},
        {"name": "output range", "status": "pass" if range_ok else "gap",
         "detail": f"output peak {decimal(points[-1].output.hi)} V <= supply "
                   f"{decimal(q['V_supply'])} V"},
        {"name": "adaptive step control", "status": "pass",
         "detail": f"{steps.accepted} accepted / {steps.rejected} rejected; "
                   f"max normalized step-doubling error "
                   f"{decimal(steps.max_local_error_ratio)} <= 1"},
        {"name": "bounded-state certificate", "status": bounded["status"],
         "detail": bounded["detail"]},
        {"name": "large-signal stability", "status": stability["status"],
         "detail": stability["detail"]},
        {"name": "global error envelope", "status": envelope["status"],
         "detail": envelope["detail"]},
    )
    gaps = (
        f"Bounded state: {bounded['detail']}. Global error: "
        f"{envelope['detail']}.",
        "The declared output-load pole R_out*C_out is reported but the loop "
        "uses tau_cl, a declared reference closed-loop pole and not a measured "
        "op-amp or multiplier pole; slew, noise and offset drift are not "
        "modeled.",
        "No measured device, simulator comparison, bias-network bandwidth or "
        "formal global ODE error bound is attached.",
    )
    metrics = {
        "tau_cl": tau_cl, "tau_out": q["tau_out"],
        "max_local_error_ratio": steps.max_local_error_ratio,
        "local_defect_sum": steps.local_defect_sum,
        "final_relative_error": final_error,
        "target_volts": target.midpoint,
        "v_out_final": points[-1].output.midpoint,
        "bounded_state_status": bounded["status"],
        "global_error_status": envelope["status"],
    }
    return Run(route="sqrt-feedback",
               model="nonlinear large-signal quadratic closed-loop adaptive "
                     "backward-Euler transient with a declared small-signal pole",
               status=status, input_value=q["input"], samples=samples,
               steps=steps, metrics=metrics, checks=checks,
               trace=tuple(points),
               certificates={"bounded_state": bounded,
                             "global_error": envelope,
                             "stability": stability},
               gaps=gaps)


def _box(route_key: str,
         box: Optional[Mapping[str, Any]]) -> Optional[Dict[str, Fraction]]:
    """Validate a caller-supplied state box without widening it."""
    if box is None:
        return None
    keys = {"sqrt-log": ("v_log_hi", "v_out_hi"),
            "sqrt-feedback": ("v_hi",)}[route_key]
    unexpected = sorted(set(box) - set(keys), key=str)
    if unexpected:
        raise DynamicError("the certificate box has unexpected key(s): "
                           + ", ".join(str(key) for key in unexpected))
    missing = [key for key in keys if key not in box]
    if missing:
        raise DynamicError("the certificate box needs " + ", ".join(keys))
    parsed = {key: Fraction(box[key]) for key in keys}
    if any(value <= 0 for value in parsed.values()):
        raise DynamicError("the certificate box bounds must be positive")
    return parsed


def run_dynamic(route_key: str = "sqrt-log", *,
                input_value: Any = None, samples: int = DEFAULT_SAMPLES,
                certificate_box: Optional[Mapping[str, Any]] = None) -> Run:
    """Run one declared continuous model and report what it did."""
    if route_key not in DECLARED:
        raise DynamicError(
            f"no declared dynamic row for route {route_key!r}; known: "
            + ", ".join(ROUTE_KEYS)
            + ". No transient is invented for a route without one.")
    q = quantities(route_key, input_value)
    box = _box(route_key, certificate_box)
    return _run_log(q, samples, box) if route_key == "sqrt-log" \
        else _run_feedback(q, samples, box)


def render_text(run: Any) -> str:
    """The rendered run, given either a :class:`Run` or its payload."""
    return run.render_text() if isinstance(run, Run) else str(run)


# ---------------------------------------------------------------------------
# DY1 to DY6, declared in §15 before this run
# ---------------------------------------------------------------------------

def check() -> Dict[str, Any]:
    """The six marks of §15, measured on the declared rows."""
    log = run_dynamic("sqrt-log", samples=16)
    feedback = run_dynamic("sqrt-feedback", samples=16)
    log_q = quantities("sqrt-log")
    feedback_q = quantities("sqrt-feedback")

    # DY1: the rows are data, and a symbol or a route that is not declared is
    # refused by name.
    refused_symbol = refused_route = None
    try:
        quantity(log_q, "C_load")
    except DynamicError as exc:
        refused_symbol = str(exc)
    try:
        run_dynamic("sqrt-quadratic", samples=4)
    except DynamicError as exc:
        refused_route = str(exc)
    dy1 = (refused_symbol is not None and "C_load" in refused_symbol
           and refused_route is not None and "sqrt-quadratic" in refused_route
           and log_q["V_T"] == thermal_voltage(Fraction(300))
           and log_q["tau_out"] == DECLARED["sqrt-log"]["R_out"]
           * DECLARED["sqrt-log"]["C_out"]
           and log_q["I_in"] == DECLARED["sqrt-log"]["V_ref"]
           / DECLARED["sqrt-log"]["R_in"] * DEFAULT_INPUT["sqrt-log"]
           and feedback_q["tau_out"] == DECLARED["sqrt-feedback"]["R_out"]
           * DECLARED["sqrt-feedback"]["C_out"])

    # DY2: the controller can pass and can fail.  A planted error law that
    # never comes inside the budget must raise the declared floor error.
    planted_error = None
    try:
        adaptive_integrate(
            lambda state, h: (state[0] + h,),
            (Interval.point(Fraction(0)),),
            t_final=Fraction(1), samples=4,
            error=lambda fine, coarse: Fraction(2),
            h0=Fraction(1, 4), h_max=Fraction(1, 1))
    except DynamicError as exc:
        planted_error = str(exc)
    dy2 = (log.steps.accepted > 0
           and log.steps.max_local_error_ratio <= 1
           and feedback.steps.accepted > 0
           and feedback.steps.max_local_error_ratio <= 1
           and 0 < log.steps.min_step <= log.steps.max_step
           and log.steps.max_step <= log_q["tau_out"]
           and planted_error is not None and "floor" in planted_error)

    # DY3: the log route settles, and a planted too-small box fails by name.
    small = log_bounded_state_certificate(
        log_q, log.trace, box={"v_log_hi": Fraction(1, 1000),
                               "v_out_hi": Fraction(1, 1000)})
    dy3 = (log.status == "partial"
           and log.metrics["final_relative_error"] <= Fraction(1, 100)
           and all(row["status"] == "pass" for row in log.checks
                   if row["name"] in ("monotonic output", "output range"))
           and log.certificates["bounded_state"]["status"] == "pass"
           and small["status"] == "gap"
           and "box not certified" in small["detail"])

    # DY4: the feedback route settles, and every closed-form root brackets its
    # own quadratic's sign change.
    root_ok = 0
    old = Interval.point(Fraction(0))
    h = feedback_q["tau_cl"]
    for _ in range(8):
        root = feedback_step(feedback_q, (old,), h)[0]
        a, b, c = feedback_coefficients(feedback_q, old.midpoint, h)
        if a * root.lo * root.lo + b * root.lo - c <= 0 <= \
                a * root.hi * root.hi + b * root.hi - c:
            root_ok += 1
        old = root
    refused_disc = None
    try:
        feedback_step(dict(feedback_q, V_in=Fraction(-1)), (old,), h)
    except DynamicError as exc:
        refused_disc = str(exc)
    dy4 = (feedback.status == "partial"
           and feedback.metrics["final_relative_error"] <= Fraction(1, 100)
           and all(row["status"] == "pass" for row in feedback.checks
                   if row["name"] in ("monotonic output", "output range"))
           and root_ok == 8
           and refused_disc is not None
           and "discriminant" in refused_disc)

    # DY5: the bounds are computed, and the conditional path can fail.
    box = log_state_box(log_q)
    lipschitz = log_lipschitz(log_q, box)
    cross = log_cross_lipschitz(log_q, box)
    decay = 1 / (log_q["R_out"] * log_q["C_out"])
    wide = dict(box, v_log_hi=Fraction(1))
    wide_q = dict(log_q)
    withheld = global_error_envelope("sqrt-log", wide_q, wide, log.steps,
                                     local_sums=(), widths=())
    dy5 = (lipschitz >= cross + decay
           and cross > 0 and decay > 0
           and feedback_derivative_negative(feedback_q, feedback_state_box(feedback_q))
           and wide["v_log_hi"] > box["v_log_hi"]
           and withheld["status"] == "gap"
           and withheld["certified"] is False
           and withheld["envelope"] is None
           and "envelope limit" in withheld["detail"])

    # DY6: the claim is bounded, and the gaps name what is absent.
    dy6 = (log.status in ("partial", "gap")
           and feedback.status in ("partial", "gap")
           and log.certificates["global_error"]["certified"] is True
           and feedback.certificates["global_error"]["certified"] is True
           and withheld["certified"] is False
           and "not a formal global ODE error bound" in " ".join(log.gaps)
           and "No measured device" in " ".join(feedback.gaps))

    marks = {"DY1": dy1, "DY2": dy2, "DY3": dy3, "DY4": dy4, "DY5": dy5,
             "DY6": dy6}
    return {
        "marks": marks,
        "met": sum(1 for ok in marks.values() if ok),
        "log": {"status": log.status,
                "steps": [log.steps.accepted, log.steps.rejected],
                "final_relative_error":
                    decimal(log.metrics["final_relative_error"]),
                "v_out_final": decimal(log.metrics["v_out_final"], 15),
                "bounded": log.certificates["bounded_state"]["status"],
                "stability": log.certificates["stability"]["status"],
                "global_error_status":
                    log.certificates["global_error"]["status"],
                "envelope": (None if log.certificates["global_error"]["envelope"]
                             is None else
                             decimal(log.certificates["global_error"]["envelope"]))},
        "feedback": {"status": feedback.status,
                     "steps": [feedback.steps.accepted, feedback.steps.rejected],
                     "final_relative_error":
                         decimal(feedback.metrics["final_relative_error"]),
                     "v_out_final": decimal(feedback.metrics["v_out_final"], 15),
                     "bounded": feedback.certificates["bounded_state"]["status"],
                     "stability": feedback.certificates["stability"]["status"],
                     "global_error_status":
                         feedback.certificates["global_error"]["status"],
                     "envelope": (
                         None if feedback.certificates["global_error"]["envelope"]
                         is None else decimal(
                             feedback.certificates["global_error"]["envelope"]))},
        "lipschitz": {"log_row_sum": decimal(lipschitz, 18),
                      "cross": decimal(cross, 18),
                      "decay": decimal(decay, 18),
                      "feedback": decimal(
                          feedback_lipschitz(feedback_q,
                                             feedback_state_box(feedback_q)),
                          18)},
        "boxes": {"log": {key: decimal(value, 18) for key, value in box.items()},
                  "feedback": {key: decimal(value, 18) for key, value in
                               feedback_state_box(feedback_q).items()}},
        "refusals": {"symbol": refused_symbol, "route": refused_route,
                     "planted_error": planted_error,
                     "discriminant": refused_disc},
        "withheld": {"exponent": decimal(withheld["exponent"], 18),
                     "status": withheld["status"]},
    }
