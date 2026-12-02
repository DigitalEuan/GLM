#!/usr/bin/env python3
"""
validated_intervals.py — outward-rounded (directed-rounding) decimal interval
arithmetic to certify, not just measure, the Henon findings.

Each interval op is computed twice under decimal contexts with explicit
ROUND_FLOOR / ROUND_CEILING, so every enclosure is rigorous at 100 significant
digits. For each test IC we record:

  * certified divergence step: first step where the float64 point leaves the
    enclosure (rigorous: the two semantics provably disagree from here on);
  * certified escape event (min |x| over enclosure > 100) with its step;
  * certified-not-escaped steps (max |x| < 100);
  * the decision horizon: step at which the enclosure becomes vacuous
    (width > 1) — beyond it, nothing can be certified at this precision.

Test ICs: the three minimal flip ICs, 10 f64-escape-only flip ICs from the fate
map, 5 agreeing (control) ICs.

Output: results/controls/certified_henon.json
"""

import json
import os
import sys
from decimal import Decimal, Context, ROUND_FLOOR, ROUND_CEILING

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "controls")
PREC = 100

DOWN = Context(prec=PREC, rounding=ROUND_FLOOR)
UP = Context(prec=PREC, rounding=ROUND_CEILING)


class I:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        self.lo = lo
        self.hi = lo if hi is None else hi

    @staticmethod
    def pt(s):
        v = Context(prec=PREC).create_decimal(s)
        return I(v, v)

    def width(self):
        return self.hi - self.lo

    def add(self, o):
        return I(DOWN.add(self.lo, o.lo), UP.add(self.hi, o.hi))

    def sub(self, o):
        return I(DOWN.subtract(self.lo, o.hi), UP.subtract(self.hi, o.lo))

    def mul(self, o):
        prods = [(a, b) for a in (self.lo, self.hi) for b in (o.lo, o.hi)]
        lo = min(DOWN.multiply(a, b) for a, b in prods)
        hi = max(UP.multiply(a, b) for a, b in prods)
        return I(lo, hi)

    def abs_i(self):
        az = Context(prec=PREC).create_decimal(0)
        if self.lo > az:
            return I(self.lo, self.hi)
        if self.hi < az:
            return I(-self.hi, -self.lo)
        return I(az, max(-self.lo, self.hi))

    def contains(self, v):
        return self.lo <= v <= self.hi

    def as_head(self):
        return [str(self.lo)[:22], str(self.hi)[:22]]


def henon_interval_step(x, y, a, b):
    # x' = 1 - a x^2 + y ; y' = b x   (all ops outward-rounded)
    xx = x.mul(x)
    axx = a.mul(xx)
    one = I.pt("1")
    nx = one.sub(axx).add(y)
    ny = b.mul(x)
    return nx, ny


def henon_f64_step(x, y, a, b):
    nx = 1.0 - a * x * x + y
    ny = b * x
    return nx, ny


def certify(x0s, y0s, horizon=2000):
    a = I.pt("1.427")
    b = I.pt("0.3")
    x = I.pt(x0s)
    y = I.pt(y0s)
    xf, yf = float(x0s), float(y0s)
    af, bf = 1.427, 0.3

    div_step = None
    esc_cert_step = None
    last_not_escaped = 0
    vacuous = None
    f64_esc = None
    f64_esc_certified_premature = False

    for t in range(1, horizon + 1):
        x, y = henon_interval_step(x, y, a, b)
        xf, yf = henon_f64_step(xf, yf, af, bf)

        if div_step is None and not x.contains(Decimal(repr(xf))):
            div_step = t

        absx = x.abs_i()
        lo = absx.lo
        hi = absx.hi
        hundred = Context(prec=PREC).create_decimal(100)
        if esc_cert_step is None and lo > hundred:
            esc_cert_step = t
            break
        if hi < hundred:
            last_not_escaped = t
        if f64_esc is None and abs(xf) > 100:
            f64_esc = t
        if x.width() > 1:
            vacuous = t
            break

    if f64_esc is not None and last_not_escaped >= f64_esc:
        f64_esc_certified_premature = True  # true state was still inside at f64's step
    return {
        "x0": x0s, "y0": y0s,
        "certified_divergence_step": div_step,
        "certified_escape_step": esc_cert_step,
        "certified_not_escaped_through": last_not_escaped,
        "vacuous_step": vacuous,
        "f64_escape_step": f64_esc,
        "f64_escape_certified_premature": f64_esc_certified_premature,
    }


def main():
    rows = json.load(open(os.path.join(OUT, "henon_fate_map.json")))["rows"]
    tests = []
    # the three named minimal ICs
    tests += [("0.26", "-0.3"), ("0.26", "-0.26"), ("-0.46", "-0.29")]
    # 10 f64-escape-only flips
    fl = [r for r in rows if r["f64_escape"] is not None and r["dec60_escape"] is None]
    for r in fl[:10]:
        tests.append((repr(r["x0"]), repr(r["y0"])))
    # 5 agreeing controls
    ag = [r for r in rows if r["agree"] and r["f64_escape"] is not None]
    for r in ag[:5]:
        tests.append((repr(r["x0"]), repr(r["y0"])))

    out = {"precision_digits": PREC, "ic_count": len(tests), "records": []}
    for x0s, y0s in tests:
        rec = certify(x0s, y0s)
        out["records"].append(rec)
        print(json.dumps(rec))

    divs = [r["certified_divergence_step"] for r in out["records"]
            if r["certified_divergence_step"]]
    vacs = [r["vacuous_step"] for r in out["records"] if r["vacuous_step"]]
    prem = [r for r in out["records"] if r["f64_escape_certified_premature"]]
    esc = [r for r in out["records"] if r["certified_escape_step"]]
    out["summary"] = {
        "certified_divergence_steps": {"min": min(divs) if divs else None,
                                       "median": sorted(divs)[len(divs) // 2] if divs else None,
                                       "max": max(divs) if divs else None},
        "decision_horizon_vacuous_steps": {"min": min(vacs) if vacs else None,
                                           "median": sorted(vacs)[len(vacs) // 2] if vacs else None,
                                           "max": max(vacs) if vacs else None},
        "f64_escape_certified_premature_count": len(prem),
        "certified_escape_count": len(esc),
        "note": "vacuous step ~ digits / (Lyapunov/ln10) = 100 / 0.18 ~ 550 predicted",
    }
    with open(os.path.join(OUT, "certified_henon.json"), "w") as fh:
        json.dump(out, fh, indent=1, default=str)
    print(json.dumps(out["summary"], indent=1))


if __name__ == "__main__":
    main()
