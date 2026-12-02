#!/usr/bin/env python3
"""
roundtrip_battery.py — formalises the user's observation:

    "1 / 3 = 0.333... , then * 3 never gives 1.0 again. Increased precision
     doesn't help; only a method change (keep the value as a process/function)
     solves it."

We test the round-trip identity (n/d)*d == n across every arithmetic semantics
in the study, on 10 rational pairs, and contrast "value-as-artifact" (any
materialised expansion: float16..float64, decimal 25/50/100) with
"value-as-process" (exact rational keeps the ratio as its generating data).

Outputs results/controls/roundtrip_battery.json and prints the matrix.
"""

import json
import os
import struct
import sys
from decimal import Decimal
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import exact_arithmetic_study as E  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "controls")


def f16(x):
    return struct.unpack("e", struct.pack("e", x))[0]


def bf16(x):
    """round-to-nearest-even bfloat16 of a python float."""
    import struct as st
    b = st.unpack("I", st.pack("f", x))[0]
    b += 0x7FFF + ((b >> 16) & 1)  # round half to even
    b &= 0xFFFF0000
    return st.unpack("f", st.pack("I", b))[0]


PAIRS = [(1, 3), (2, 3), (1, 7), (2, 7), (100, 3), (1000, 3),
         (1, 49), (1, 11), (7, 11), (22, 7)]


def sem_f16(n, d):
    q = f16(n / d)
    r = f16(q * d)
    return r == float(n), r


def sem_bf16(n, d):
    q = bf16(n / d)
    r = bf16(q * d)
    return r == float(n), r


def sem_f32(n, d):
    q = struct.unpack("f", struct.pack("f", n / d))[0]
    r = struct.unpack("f", struct.pack("f", q * d))[0]
    return r == float(n), r


def sem_f64(n, d):
    q = n / d
    r = q * d
    return r == float(n), r


def sem_dec(prec):
    ctx = E.decimal_context(prec)

    def run(n, d):
        q = ctx.divide(ctx.create_decimal(n), ctx.create_decimal(d))
        r = ctx.multiply(q, ctx.create_decimal(d))
        return r == n, r

    return run


def sem_exact(n, d):
    q = Fraction(n, d)
    r = q * d
    return r == n, r


def main():
    semantics = [
        ("float16 (p=11)", sem_f16),
        ("bfloat16 (p=8)", sem_bf16),
        ("float32 (p=24)", sem_f32),
        ("float64 (p=53)", sem_f64),
        ("decimal-25", sem_dec(25)),
        ("decimal-50", sem_dec(50)),
        ("decimal-100", sem_dec(100)),
        ("exact rational (process)", sem_exact),
    ]
    matrix = {}
    print("%-14s" % "n/d", "".join("%22s" % s for s, _ in semantics))
    for n, d in PAIRS:
        row = {}
        cells = []
        for sname, fn in semantics:
            ok, r = fn(n, d)
            row[sname] = {"roundtrip_exact": ok, "result": str(r)}
            cells.append("%22s" % ("n  (exact)" if ok else str(r)[:20]))
        matrix["%d/%d" % (n, d)] = row
        print("%-14s" % ("%d/%d" % (n, d)), "".join(cells))

    # summary: per-semantics failure counts over the 10 pairs
    summary = {}
    for sname, _ in semantics:
        fails = sum(1 for p in matrix.values() if not p[sname]["roundtrip_exact"])
        summary[sname] = {"failures_of_10": fails}

    # exact residue |(q*d) - n| measured in exact rational arithmetic on the
    # materialised result (floats/decimals converted exactly to Fraction)
    resid = {}
    for sname, fn in semantics:
        m = Fraction(0)
        worst = None
        for n, d in PAIRS:
            ok, r = fn(n, d)
            if isinstance(r, Fraction):
                rf = r
            elif isinstance(r, Decimal):
                rf = Fraction(r)  # exact
            else:
                rf = Fraction(r)  # exact for binary floats
            res = abs(rf - n)
            if res > m:
                m = res
                worst = "%d/%d" % (n, d)
        resid[sname] = {"max_exact_residual": str(m), "worst_pair": worst}

    out = {
        "user_observation": "1/3 then *3 never returns 1.0; precision does not fix "
                            "it; only keeping the value as a process/function does",
        "pairs": ["%d/%d" % p for p in PAIRS],
        "matrix": matrix,
        "failure_counts": summary,
        "max_abs_residual": resid,
        "process_representation": "exact rational stores the ratio (numerator, "
                                  "denominator): (n/d)*d == n is an identity, at "
                                  "every step, for every pair - no expansion exists",
        "nuance": "a finite expansion sometimes accidentally round-trips "
                  "(e.g. float64 (1/3)*3 == 1.0) because two roundings cancel; "
                  "that is worse than failing: it hides the error. The failure "
                  "set differs per representation; only the process "
                  "representation is identically exact.",
    }
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "roundtrip_battery.json"), "w") as fh:
        json.dump(out, fh, indent=1, default=str)
    print()
    print("failure counts:", json.dumps(summary))
    print("max exact residue:", json.dumps(resid))
    print("wrote results/controls/roundtrip_battery.json")


if __name__ == "__main__":
    main()
