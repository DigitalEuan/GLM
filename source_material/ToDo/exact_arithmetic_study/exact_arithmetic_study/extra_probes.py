#!/usr/bin/env python3
"""
extra_probes.py — two focused follow-ups prompted by the confirmatory runs:

 1. henon_scatter: per-IC fate map (x0,y0) for f64 vs decimal-60 at a=1.427,
    for plotting the basin-decision flip structure.
 2. henon_horizon: flip rate vs horizon (precision-must-scale-with-horizon law),
    comparing dec50 vs mpmath-320-bit at horizons 500/1000/2000/6000.
"""

import json
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import exact_arithmetic_study as E  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "controls")
SEED = 20261202


def henon_scatter():
    from decimal import Decimal

    rng = random.Random(SEED + 1)
    ctx60 = E.decimal_context(60)
    rows = []
    for i in range(120):
        x0s = Decimal(rng.randrange(-125, 125)) / 100
        y0s = Decimal(rng.randrange(-40, 40)) / 100

        def run_float():
            x, y, a, b = float(x0s), float(y0s), 1.427, 0.3
            for t in range(1, 6001):
                x, y = 1 - a * x * x + y, b * x
                if abs(x) > 100:
                    return t
            return None

        def run_dec():
            x = ctx60.create_decimal(str(x0s))
            y = ctx60.create_decimal(str(y0s))
            a = ctx60.create_decimal("1.427")
            b = ctx60.create_decimal("0.3")
            for t in range(1, 6001):
                x = ctx60.add(ctx60.subtract(1, ctx60.multiply(ctx60.multiply(a, x), x)), y)
                y = ctx60.multiply(b, x)
                if abs(x) > 100:
                    return t
            return None

        tf, td = run_float(), run_dec()
        rows.append({"x0": float(x0s), "y0": float(y0s),
                     "f64_escape": tf, "dec60_escape": td,
                     "agree": int((tf is None) == (td is None))})
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "henon_fate_map.json"), "w") as fh:
        json.dump({"a": 1.427, "b": 0.3, "horizon": 6000, "n": 120, "rows": rows}, fh)
    flips = sum(1 for r in rows if not r["agree"])
    print("henon_scatter: %d/%d flips" % (flips, len(rows)))


def henon_horizon():
    import mpmath as mp

    rng = random.Random(SEED + 2)
    from decimal import Decimal
    out = {}
    for horizon in (500, 1000, 2000, 6000):
        flips = 0
        n = 60
        for i in range(n):
            x0 = rng.randrange(-125, 125) / 100
            y0 = rng.randrange(-40, 40) / 100
            # mpmath 320-bit
            mp.mp.prec = 320
            x, y = mp.mpf(str(x0)), mp.mpf(str(y0))
            a, b = mp.mpf("1.427"), mp.mpf("0.3")
            esc_mp = None
            for t in range(1, horizon + 1):
                x, y = 1 - a * x * x + y, b * x
                if abs(x) > 100:
                    esc_mp = t
                    break
            # decimal 50
            ctx = E.decimal_context(50)
            x, y = ctx.create_decimal(str(x0)), ctx.create_decimal(str(y0))
            a, b = ctx.create_decimal("1.427"), ctx.create_decimal("0.3")
            esc_d = None
            for t in range(1, horizon + 1):
                x = ctx.add(ctx.subtract(1, ctx.multiply(ctx.multiply(a, x), x)), y)
                y = ctx.multiply(b, x)
                if abs(x) > 100:
                    esc_d = t
                    break
            if (esc_mp is None) != (esc_d is None):
                flips += 1
        out["horizon_%d" % horizon] = {"n": n, "flips_dec50_vs_mp320": flips,
                                       "rate": flips / n}
    with open(os.path.join(OUT, "henon_horizon_law.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    print("henon_horizon:", out)


if __name__ == "__main__":
    henon_scatter()
    henon_horizon()
