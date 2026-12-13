"""The item's log-domain device binding, read exactly: an eight-term error budget.

The ``device.py`` layer of the supplied ``cent_compiler_v12`` package binds a
normalized route to a declared reference design -- here the log-domain square
root: ``V_in -> R_in -> logging junction -> 1/2 divider -> antilog junction ->
R_out -> V_out``.  It checks the declared device laws and reports a
**conservative worst-case error budget**: a sum of declared tolerances plus two
terms the exact core builds, the junction mismatch
``exp(delta log(I_ref/I_s)) - 1`` and the log-stage offset referred to the input.

This module takes that budget and computes it here, on the machine's own
enclosures (:mod:`reasoning.exact_interval`), with the item's declared numbers:
the reference design ``V_ref = R_in = R_out = 1`` (with ``R_in`` in 1000 ohm),
``I_s = 1 nA``, ``T = 300 K``, a route tolerance of ``1/10000``, and the eight
tolerance terms of ``bind_log_domain_sqrt``.  Nothing else is taken: the route
simulation, the eight device-law checks and the other two bindings stand on
``assembly.py`` and are the next round.

**The finding.** The budget reproduces the item's own printed totals, exactly,
to the ten places it prints: ``0.0081720858`` at 8 bits and ``0.0081498410`` at
20, with the input-offset term moving the total by ``1/20000`` when the input
halves.  So the design solver of §8 can compute its errors instead of replaying
them, and the recorded table is confirmed rather than assumed.

Created 13 December 2026 (Phase 263, D23: the first device binding of the
`cent_compiler` folder taken, on the enclosures of §9).
"""

from fractions import Fraction
from typing import Dict, List, Tuple

from .exact_interval import Interval, exp_q, log_q

__all__ = [
    "BOLTZMANN", "ELEMENTARY_CHARGE", "LIMIT", "TOLERANCES", "thermal_voltage",
    "log_domain_terms", "log_domain_total", "decimal", "ITEM_TOTALS", "check",
]

#: The exact SI constants the binding declares (its own decimals, exact).
BOLTZMANN = Fraction("1.380649e-23")
ELEMENTARY_CHARGE = Fraction("1.602176634e-19")

#: The declared accuracy limit of every route (``DEFAULT_ERROR_LIMIT``).
LIMIT = Fraction(1, 100)

#: The declared tolerances of ``bind_log_domain_sqrt``: the reference design.
TOLERANCES: Dict[str, Fraction] = {
    "v_ref": Fraction(1, 10_000),
    "r_in": Fraction(1, 10_000),
    "r_out": Fraction(1, 10_000),
    "i_s": Fraction(1, 1_000),
    "gain_absolute": Fraction(1, 20_000),
    "temperature_gradient": Fraction(1, 10),
    "ideality_mismatch": Fraction(1, 10_000),
    "v_offset_log": Fraction(1, 10_000),
    "v_offset_out": Fraction(1, 10_000),
    "route": Fraction(1, 10_000),
}


def thermal_voltage(temperature: Fraction = Fraction(300)) -> Fraction:
    """``V_T = k_B T / q``, exact, at the declared temperature."""
    return BOLTZMANN * Fraction(temperature) / ELEMENTARY_CHARGE


def _round_outward(value: Interval, places: int = 12) -> Interval:
    """The item's outward decimal rounding, which bounds long rational growth."""
    scale = 10 ** places
    lo_scaled = value.lo * scale
    hi_scaled = value.hi * scale
    lo = lo_scaled.numerator // lo_scaled.denominator
    hi = -((-hi_scaled.numerator) // hi_scaled.denominator)
    return Interval(Fraction(lo, scale), Fraction(hi, scale))


def log_domain_terms(x: Fraction, precision: int, *,
                     v_ref: Fraction = Fraction(1),
                     r_in: Fraction = Fraction(1000),
                     i_s: Fraction = Fraction(1, 10 ** 9),
                     temperature: Fraction = Fraction(300),
                     v_out_ref: Fraction = Fraction(1)) -> List[Tuple[str, Fraction]]:
    """The eight conservative error terms, in the item's own order."""
    if not (Fraction(0) < x <= 1):
        raise ValueError("the log-domain input must be in (0, 1]")
    t = TOLERANCES
    i_ref = v_ref / r_in
    ln_fs = _round_outward(log_q(i_ref / i_s, precision))
    exponent_error = (t["gain_absolute"] + t["temperature_gradient"] / temperature
                      + t["ideality_mismatch"])
    mismatch = exp_q(exponent_error * ln_fs.hi, precision).hi - 1
    return [
        ("input resistor tolerance", t["r_in"] / 2),
        ("output resistor tolerance", t["r_out"]),
        ("reference voltage tolerance", t["v_ref"] / 2),
        ("junction saturation mismatch", t["i_s"]),
        ("gain / temperature / ideality mismatch", mismatch),
        ("log-stage input offset", t["v_offset_log"] / (v_ref * x) / 2),
        ("output offset", t["v_offset_out"] / v_out_ref),
        ("route enclosure tolerance", t["route"]),
    ]


def log_domain_total(x: Fraction, precision: int, **kwargs) -> Fraction:
    """The conservative total: the exact sum of the eight terms."""
    return sum((bound for _, bound in log_domain_terms(x, precision, **kwargs)),
               Fraction(0))


def decimal(value: Fraction, places: int = 10) -> str:
    """The item's deterministic decimal truncation, by integer arithmetic."""
    sign = "-" if value < 0 else ""
    value = abs(value)
    scale = 10 ** places
    scaled = value.numerator * scale // value.denominator
    return f"{sign}{scaled // scale}.{scaled % scale:0{places}d}"


#: The item's own printed totals (``cent solve --json``, its ``max_error``):
#: (input, precision) -> the ten-place decimal the item prints.
ITEM_TOTALS: Dict[Tuple[Fraction, int], str] = {
    (Fraction(1), 8): "0.0081720858",
    (Fraction(1), 20): "0.0081498410",
    (Fraction(1), 32): "0.0081498409",
    (Fraction(1), 64): "0.0081498409",
    (Fraction(1, 2), 8): "0.0082220858",
    (Fraction(1, 2), 20): "0.0081998410",
    (Fraction(1, 2), 32): "0.0081998409",
    (Fraction(1, 2), 64): "0.0081998409",
}


def check() -> Dict[str, object]:
    """The four marks, measured on the machine's own enclosures."""
    reproduced = {}
    for (x, precision), want in ITEM_TOTALS.items():
        got = decimal(log_domain_total(x, precision))
        reproduced[f"{x}@{precision}"] = (got, want, got == want)

    totals_default = [log_domain_total(Fraction(1), p)
                      for p in (8, 20, 32, 64)]
    totals_half = [log_domain_total(Fraction(1, 2), p)
                   for p in (8, 20, 32, 64)]
    offset = [round(half - one, 12) for one, half in zip(totals_default, totals_half)]

    # AA4: run the design solver of §8 on computed errors.
    from .design_front import Candidate, select
    computed = [Candidate(f"precision-{p}", Fraction(c),
                          log_domain_total(Fraction(1), p))
                for c, p in zip((1, 2, 3, 4), (8, 20, 32, 64))]
    pick = select(computed, accuracy=LIMIT)
    tight = select(computed, accuracy=Fraction(1, 500))

    marks = {
        "AA1": all(ok for _, _, ok in reproduced.values()),
        "AA2": all(a > b >= c >= d for a, b, c, d in [totals_default])
               and all(a > b >= c >= d for a, b, c, d in [totals_half])
               and all(o == Fraction(1, 20_000) for o in offset),
        "AA3": all(term > 0 for _, term in log_domain_terms(Fraction(1), 20))
               and len(log_domain_terms(Fraction(1), 20)) == 8
               and log_domain_total(Fraction(1), 20)
               == sum((t for _, t in log_domain_terms(Fraction(1), 20)),
                      Fraction(0)),
        "AA4": pick["selected"] == "precision-8"
               and tight["status"] == "gap" and tight["selected"] is None
               and len(tight["rejected"]) == 4,
    }
    return {
        "marks": marks,
        "met": sum(1 for ok in marks.values() if ok),
        "reproduced": reproduced,
        "totals_default": [decimal(t) for t in totals_default],
        "totals_half": [decimal(t) for t in totals_half],
        "offset": offset[0],
        "thermal_voltage": thermal_voltage(),
        "pick": pick["selected"],
        "tight": tight["status"],
    }
