#!/usr/bin/env python3
"""
henon_battery_1000.py — 1000-IC paired battery for the crisis fate flips.

One f64 run and one decimal-60 run per IC (6 000 steps), then the flip rate is
tabulated at every horizon T in {500, 1000, 2000, 4000, 6000} from the PAIRED
escape steps (McNemar-style), which removes between-horizon sampling noise.

Output: results/controls/henon_battery_1000.json
"""

import json
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import exact_arithmetic_study as E  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "controls")
SEED = 20261202 + 3
N = 1000
HORIZONS = (500, 1000, 2000, 4000, 6000)


def wilson(k, n, z=1.96):
    if n == 0:
        return [None, None]
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    r = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return [(c - r) / d, (c + r) / d]


def main():
    from decimal import Decimal

    rng = random.Random(SEED)
    ctx = E.decimal_context(60)
    pairs = []
    for i in range(N):
        x0 = rng.randrange(-125, 125) / 100
        y0 = rng.randrange(-40, 40) / 100

        x, y, a, b = x0, y0, 1.427, 0.3
        tf = None
        for t in range(1, 6001):
            x, y = 1 - a * x * x + y, b * x
            if abs(x) > 100:
                tf = t
                break

        x = ctx.create_decimal(repr(x0))
        y = ctx.create_decimal(repr(y0))
        a = ctx.create_decimal("1.427")
        b = ctx.create_decimal("0.3")
        td = None
        for t in range(1, 6001):
            x = ctx.add(ctx.subtract(1, ctx.multiply(ctx.multiply(a, x), x)), y)
            y = ctx.multiply(b, x)
            if abs(x) > 100:
                td = t
                break

        pairs.append((tf, td))
        if (i + 1) % 100 == 0:
            print("... %d/%d" % (i + 1, N), flush=True)

    out = {"n": N, "seed": SEED, "horizon_law": {}, "steps_paired": True}
    for T in HORIZONS:
        flips = 0
        f64_only = 0
        dec_only = 0
        for tf, td in pairs:
            fe = tf is not None and tf <= T
            de = td is not None and td <= T
            if fe != de:
                flips += 1
                if fe:
                    f64_only += 1
                else:
                    dec_only += 1
        out["horizon_law"]["T_%d" % T] = {
            "flips": flips, "rate": flips / N, "wilson_95ci": wilson(flips, N),
            "f64_escapes_only": f64_only, "dec60_escapes_only": dec_only,
        }
    both = [(tf, td) for tf, td in pairs if tf and td]
    diffs = [abs(tf - td) for tf, td in both]
    out["when_both_escape"] = {
        "count": len(both),
        "step_diff": {"mean": sum(diffs) / len(diffs) if diffs else None,
                      "max": max(diffs) if diffs else None},
    }
    with open(os.path.join(OUT, "henon_battery_1000.json"), "w") as fh:
        json.dump(out, fh, indent=1, default=str)
    print(json.dumps(out["horizon_law"], indent=1))
    print("wrote results/controls/henon_battery_1000.json")


if __name__ == "__main__":
    main()
