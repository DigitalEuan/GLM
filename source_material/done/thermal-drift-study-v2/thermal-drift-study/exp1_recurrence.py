#!/usr/bin/env python3
"""exp1_recurrence.py -- the X(n) probe, measured against an exact rational
reference, with a cool-vs-loaded determinism (silent-data-corruption) check.

Pre-registered design (stated before running, recorded in the study):

  Recurrence (as proposed by Faysal, made deterministic):
      X(0)   = 1/2
      X(n)   = ((p + s)/p) * X(n-1) + eps(n)
      s      in {+1, -1}          (two variants, "plus" and "minus")
      eps(n) = (-1)^n / p         (deterministic choice from {-1/p, +1/p})
      N      = 250 steps          (same length as the reported 250-step sweep)

  p values:
      12 primes : 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 1009, 2039
                  (includes every p with a published figure: 3, 5, 11, 1009, 2039)
      dyadic controls     : 4, 8, 16, 1024
                  ((p+/-1)/p and +/-1/p are exactly representable in binary
                   when p is a power of 2 -- the model should be near-exact;
                   this control separates "float can't represent the model"
                   from "float can't represent these particular numbers")
      non-dyadic controls : 10, 100, 1000

  Layers measured:
      L1 exact   : fractions.Fraction (same exact-arithmetic discipline as GLM,
                   which runs on int/Fraction with no float on any result path)
      L2 float64 : IEEE 754 binary64, correctly rounded float(exact) as ground
                   truth; drift reported in ULPs
      L3 float32 : IEEE 754 binary32, drift reported as relative error

  SDC / determinism check:
      Every (p, variant) float64 stream is run R=5 times while the machine is
      otherwise idle ("cool") and R=5 times while all cores are saturated with
      busy-loop load generators ("loaded"). Each run is reduced to a bitwise
      SHA-256 checksum of the raw float64 bytes. Any checksum difference
      between identical deterministic runs would be a silent data corruption
      (bit-flip) candidate. Count is reported; expectation stated in advance:
      0 divergences at stock settings, because heat shifts timing margins, it
      does not change deterministic rounding.

Writes results/exp1_recurrence.json
"""
import json, hashlib, struct, math, os, time, multiprocessing
from fractions import Fraction

N = 250
R_RUNS = 5
PRIMES   = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 1009, 2039]
DYADIC   = [4, 8, 16, 1024]
OTHER    = [10, 100, 1000]
ALL_P    = PRIMES + DYADIC + OTHER


def eps_sign(n):          # deterministic alternating sequence in {-1, +1}
    return -1 if n % 2 else 1


def run_exact(p, s):
    x = Fraction(1, 2)
    for n in range(1, N + 1):
        x = Fraction(p + s, p) * x + Fraction(eps_sign(n), p)
    return x


def run_float(p, s, dtype):
    one = dtype(1.0)
    pdt = dtype(p)
    x = dtype(0.5)
    a = (pdt + dtype(s)) / pdt          # ((p+s)/p) rounded once, as compiled code would
    for n in range(1, N + 1):
        x = a * x + dtype(eps_sign(n)) / pdt
    return x


def f64_to_ordered_int(x):
    """Map float64 to an order-preserving integer (standard ULP distance trick)."""
    i = struct.unpack("<q", struct.pack("<d", x))[0]
    if i < 0:
        i = -(i & 0x7FFFFFFFFFFFFFFF)
    return i


def ulp_distance(a, b):
    return abs(f64_to_ordered_int(a) - f64_to_ordered_int(b))


def checksum_stream(p, s):
    """Run the float64 recurrence and return SHA-256 of the raw 8-byte states."""
    h = hashlib.sha256()
    x = 0.5
    a = (float(p) + float(s)) / float(p)
    for n in range(1, N + 1):
        x = a * x + float(eps_sign(n)) / float(p)
        h.update(struct.pack("<d", x))
    return h.hexdigest()


def burn(stop):
    x = 1.000001
    while not stop.is_set():
        x = math.sqrt(x * 1.0000001) + 1.0   # keep an ALU/FPU busy


def main():
    res = {
        "design": {
            "N": N, "runs_per_condition": R_RUNS,
            "primes": PRIMES, "dyadic_controls": DYADIC, "other_controls": OTHER,
            "variants": ["plus (s=+1)", "minus (s=-1)"],
            "epsilon": "(-1)^n / p (deterministic member of {-1/p, +1/p})",
        },
        "rows": [], "determinism": {},
    }

    # ---- drift vs exact ----------------------------------------------------
    for p in ALL_P:
        for s, vname in ((+1, "plus"), (-1, "minus")):
            xq = run_exact(p, s)
            x64 = run_float(p, s, float)
            import numpy as np
            x32 = run_float(p, s, np.float32)
            truth64 = float(xq)                       # correctly rounded exact value
            denom_bits = xq.denominator.bit_length()
            row = {
                "p": p, "class": ("prime" if p in PRIMES else "dyadic" if p in DYADIC else "other"),
                "variant": vname,
                "exact_final": f"{xq.numerator}/{xq.denominator}" if denom_bits < 400 else
                               f"<{xq.numerator.bit_length()}b num / {denom_bits}b den>",
                "exact_denominator_bits": denom_bits,
                "float64_final": x64,
                "float64_ulp_drift_vs_correctly_rounded_exact": ulp_distance(x64, truth64),
                "float64_rel_err": abs(x64 - truth64) / abs(truth64) if truth64 else None,
                "float32_rel_err": abs(float(x32) - truth64) / abs(truth64) if truth64 else None,
            }
            res["rows"].append(row)

    # ---- determinism / SDC check: cool ------------------------------------
    cool = {}
    for p in ALL_P:
        for s in (+1, -1):
            key = f"p{p}_{'plus' if s>0 else 'minus'}"
            cool[key] = [checksum_stream(p, s) for _ in range(R_RUNS)]

    # ---- determinism / SDC check: loaded ----------------------------------
    stop = multiprocessing.Event()
    ncpu = os.cpu_count() or 1
    procs = [multiprocessing.Process(target=burn, args=(stop,)) for _ in range(ncpu)]
    for pr_ in procs: pr_.start()
    time.sleep(2)                                     # let load settle
    loaded = {}
    for p in ALL_P:
        for s in (+1, -1):
            key = f"p{p}_{'plus' if s>0 else 'minus'}"
            loaded[key] = [checksum_stream(p, s) for _ in range(R_RUNS)]
    stop.set()
    for pr_ in procs: pr_.join()

    divergent_cool, divergent_loaded, cool_vs_loaded = 0, 0, 0
    for key in cool:
        if len(set(cool[key])) != 1: divergent_cool += 1
        if len(set(loaded[key])) != 1: divergent_loaded += 1
        if set(cool[key]) != set(loaded[key]): cool_vs_loaded += 1
    res["determinism"] = {
        "streams_tested": len(cool),
        "runs_each_per_condition": R_RUNS,
        "divergent_streams_within_cool_runs": divergent_cool,
        "divergent_streams_within_loaded_runs": divergent_loaded,
        "streams_differing_cool_vs_loaded": cool_vs_loaded,
        "sdc_candidates_total": divergent_cool + divergent_loaded + cool_vs_loaded,
        "note": "0 everywhere => bit-for-bit determinism across identical runs, cool and saturated; no silent data corruption observed at stock settings",
    }

    os.makedirs("results", exist_ok=True)
    with open("results/exp1_recurrence.json", "w") as f:
        json.dump(res, f, indent=2)

    # console summary
    print(f"{'p':>6} {'class':>7} {'var':>5} {'denom_bits':>10} {'f64_ULP_drift':>13} {'f64_relerr':>12} {'f32_relerr':>12}")
    for r in res["rows"]:
        print(f"{r['p']:>6} {r['class']:>7} {r['variant']:>5} {r['exact_denominator_bits']:>10} "
              f"{r['float64_ulp_drift_vs_correctly_rounded_exact']:>13} "
              f"{r['float64_rel_err']:>12.3e} {r['float32_rel_err']:>12.3e}")
    print(json.dumps(res["determinism"], indent=2))


if __name__ == "__main__":
    main()
