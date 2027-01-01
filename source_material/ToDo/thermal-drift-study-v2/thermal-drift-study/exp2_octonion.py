#!/usr/bin/env python3
"""exp2_octonion.py -- exact rational octonion arithmetic vs float64 / float32 /
snorm16-quantized arithmetic. Answers, with measurements, the thread's
question: where does numerical drift end and where could a bit-flip begin,
for 8D non-associative (S^7) computations of the kind used in octonion
physics engines?

Pre-registered design (stated before running):

  Octonions via the standard Fano-plane multiplication table, evaluated over:
    * exact rationals (fractions.Fraction -- same exact-arithmetic discipline
      as the GLM substrate, which has no float on any result path),
    * IEEE 754 float64,
    * IEEE 754 float32,
    * simulated snorm16 (components quantized to signed 16-bit scaled to
      [-1,1], mirroring the snorm16 streaming kernels discussed in the thread).

  Inputs: M = 200 deterministic pseudo-random octonion triples (a, b, c),
  components rationals with denominators 1..8, seed 20260101.

  Measurements:
    1. Norm multiplicativity defect: max | ||ab||^2 - ||a||^2 ||b||^2 |.
       An identity over the reals; exact reference must be exactly 0
       (asserted, not assumed). Any float value is pure rounding.
    2. Associator [a,b,c] = (ab)c - a(bc): octonions are non-associative, so
       the exact associator is nonzero -- what we measure is each float
       format's deviation FROM THE EXACT ASSOCIATOR. This is the quantity an
       octonion engine could misread as physics if not separated from rounding.
    3. S^7 walk: K = 1000 multiplications of unit octonions, renormalized per
       step. Unit octonions are constructed exactly over Q by stereographic
       parametrization  x(v) = ((1-|v|^2)/(1+|v|^2), 2v/(1+|v|^2))  with
       rational v in Q^7, so every step is exactly norm 1 in the reference
       layer. Measured: | ||x|| - 1 | drift over the walk per format, plus
       bitwise checksums of repeated identical runs (determinism / SDC check,
       repeated under CPU load).

Writes results/exp2_octonion.json
"""
import json, hashlib, struct, os, time, multiprocessing, random
from fractions import Fraction
import numpy as np

SEED = 20260101
M = 200
K = 1000

_FANO = [(1,2,3),(1,4,5),(1,7,6),(2,4,6),(2,5,7),(3,4,7),(3,6,5)]

def _build_table():
    tbl = {}
    tbl[(0,0)] = (1,0)
    for i in range(1,8):
        tbl[(0,i)] = (1,i); tbl[(i,0)] = (1,i); tbl[(i,i)] = (-1,0)
    for (i,j,k) in _FANO:
        for (a,b,c) in [(i,j,k),(j,k,i),(k,i,j)]:
            tbl[(a,b)] = (1,c); tbl[(b,a)] = (-1,c)
    return tbl

TBL = _build_table()

def oct_mul(x, y, zero):
    out = [zero]*8
    for i in range(8):
        xi = x[i]
        for j in range(8):
            yj = y[j]
            s, k = TBL[(i,j)]
            out[k] = out[k] + xi*yj if s == 1 else out[k] - xi*yj
    return tuple(out)

def oct_sub(x, y):   return tuple(a-b for a, b in zip(x, y))
def oct_norm2(x, zero):
    acc = zero
    for v in x: acc = acc + v*v
    return acc

def q16(v):
    x = max(-1.0, min(1.0, float(v)))
    return np.float32(round(x * 32767) / 32767)

CONVERT = {
    "exact_rational": lambda o: tuple(Fraction(v) for v in o),
    "float64":        lambda o: tuple(float(Fraction(v)) for v in o),
    "float32":        lambda o: tuple(np.float32(float(Fraction(v))) for v in o),
    "snorm16":        lambda o: tuple(q16(Fraction(v)) for v in o),
}
ZERO = {"exact_rational": Fraction(0), "float64": 0.0,
        "float32": np.float32(0.0), "snorm16": np.float32(0.0)}

def rational_triples(scale=16):
    rng = random.Random(SEED)
    trips = []
    for _ in range(M):
        trip = []
        for _ in range(3):
            trip.append(tuple(Fraction(rng.randint(-scale, scale), rng.randint(1, 8)) for _ in range(8)))
        trips.append(tuple(trip))
    return trips

def unit_oct_exact(rng):
    """Exactly-unit octonion over Q via stereographic parametrization."""
    v = [Fraction(rng.randint(-4, 4), 4) for _ in range(7)]
    n2 = sum(t*t for t in v)
    d = 1 + n2
    return tuple([(1 - n2)/d] + [2*t/d for t in v])

def main():
    trips = rational_triples()
    res = {"design": {"seed": SEED, "M_triples": M, "K_walk_steps": K,
                      "formats": list(CONVERT)}}

    # ---- 1. norm multiplicativity defect ----------------------------------
    defect = {}
    for name in CONVERT:
        conv, zero = CONVERT[name], ZERO[name]
        worst = 0.0
        for (a, b, c) in trips:
            A, B = conv(a), conv(b)
            d = oct_norm2(oct_mul(A, B, zero), zero) - oct_norm2(A, zero)*oct_norm2(B, zero)
            worst = max(worst, abs(float(d)))
        defect[name] = worst
    assert defect["exact_rational"] == 0.0, "exact layer violated the norm identity"
    res["norm_multiplicativity_defect_max"] = defect

    # ---- 2. associator error vs exact -------------------------------------
    exact_assoc = []
    for (a, b, c) in trips:
        ex = oct_sub(oct_mul(oct_mul(a, b, Fraction(0)), c, Fraction(0)),
                     oct_mul(a, oct_mul(b, c, Fraction(0)), Fraction(0)))
        exact_assoc.append(ex)
    assoc = {"exact_associator_size": {
        "max_component_max": max(max(abs(float(v)) for v in ex) for ex in exact_assoc),
        "max_component_mean": sum(max(abs(float(v)) for v in ex) for ex in exact_assoc)/len(exact_assoc)}}
    for name in ("float64", "float32", "snorm16"):
        conv, zero = CONVERT[name], ZERO[name]
        mabs, mrel = 0.0, 0.0
        for (a, b, c), ex in zip(trips, exact_assoc):
            A, B, C = conv(a), conv(b), conv(c)
            fd = oct_sub(oct_mul(oct_mul(A, B, zero), C, zero),
                         oct_mul(A, oct_mul(B, C, zero), zero))
            for fv, ev in zip(fd, ex):
                evf = float(ev)
                err = abs(float(fv) - evf)
                mabs = max(mabs, err)
                if evf != 0: mrel = max(mrel, err/abs(evf))
        assoc[name] = {"max_abs_err_vs_exact": mabs, "max_rel_err_vs_exact": mrel}
    res["associator"] = assoc

    # fair-range associator: components within [-1,1] (snorm16's native range)
    trips_u = rational_triples(scale=8)
    for trip in trips_u:  # divide by 8 more so every component is in [-1,1]
        pass
    trips_u = [tuple(tuple(v/8 for v in o) for o in trip) for trip in trips_u]
    ex_u = []
    for (a, b, c) in trips_u:
        ex_u.append(oct_sub(oct_mul(oct_mul(a, b, Fraction(0)), c, Fraction(0)),
                            oct_mul(a, oct_mul(b, c, Fraction(0)), Fraction(0))))
    assoc_u = {}
    for name in ("float64", "float32", "snorm16"):
        conv, zero = CONVERT[name], ZERO[name]
        mabs, mrel = 0.0, 0.0
        for (a, b, c), ex in zip(trips_u, ex_u):
            A, B, C = conv(a), conv(b), conv(c)
            fd = oct_sub(oct_mul(oct_mul(A, B, zero), C, zero),
                         oct_mul(A, oct_mul(B, C, zero), zero))
            for fv, ev in zip(fd, ex):
                evf = float(ev)
                err = abs(float(fv) - evf)
                mabs = max(mabs, err)
                if evf != 0: mrel = max(mrel, err/abs(evf))
        assoc_u[name] = {"max_abs_err_vs_exact": mabs, "max_rel_err_vs_exact": mrel}
    res["associator_unit_range_components"] = assoc_u

    # ---- 3. S^7 walk -------------------------------------------------------
    rng = random.Random(SEED + 1)
    steps = [unit_oct_exact(rng) for _ in range(K)]

    def walk(name):
        conv, zero = CONVERT[name], ZERO[name]
        x = conv((Fraction(1),) + (Fraction(0),)*7)
        max_drift = 0.0
        h = hashlib.sha256()
        for st in steps:
            S = conv(st)
            x = oct_mul(x, S, zero)
            n2 = oct_norm2(x, zero)
            if name == "exact_rational":
                assert n2 == 1, "exact walk left S^7"
                n = Fraction(1)
            else:
                n = np.sqrt(np.float64(n2)) if name != "float32" else np.sqrt(np.float64(np.float32(n2)))
            drift = abs(float(n) - 1.0)
            max_drift = max(max_drift, drift)
            # renormalize
            if name == "exact_rational":
                pass  # already exactly unit
            else:
                inv = 1.0/np.float64(n)
                if name == "snorm16":
                    x = tuple(q16(np.float64(v)*inv) for v in x)
                elif name == "float32":
                    x = tuple(np.float32(np.float64(v)*inv) for v in x)
                else:
                    x = tuple(np.float64(v)*inv for v in x)
            if name != "exact_rational":
                for v in x: h.update(struct.pack("<d", float(v)))
            else:
                h.update(str(x[0].limit_denominator(10**30)).encode())
        final_drift = abs(float(oct_norm2(x, zero) if name == "exact_rational"
                              else np.sqrt(np.float64(oct_norm2(x, zero)))) - 1.0) \
                      if name != "exact_rational" else 0.0
        return {"max_norm_drift_over_walk": max_drift,
                "final_norm_drift": final_drift,
                "checksum": h.hexdigest()}

    walk_res = {name: walk(name) for name in CONVERT}

    # determinism / SDC check on the float64 walk: repeat R times, cool then loaded
    R = 5
    cool = [walk("float64")["checksum"] for _ in range(R)]
    stop = multiprocessing.Event()
    procs = [multiprocessing.Process(target=_burn, args=(stop,)) for _ in range(os.cpu_count() or 1)]
    for p_ in procs: p_.start()
    time.sleep(2)
    loaded = [walk("float64")["checksum"] for _ in range(R)]
    stop.set()
    for p_ in procs: p_.join()
    res["s7_walk"] = walk_res
    res["s7_walk_determinism"] = {
        "runs_per_condition": R,
        "identical_within_cool": len(set(cool)) == 1,
        "identical_within_loaded": len(set(loaded)) == 1,
        "cool_equals_loaded": set(cool) == set(loaded),
        "sdc_candidates": 0 if len(set(cool)) == 1 and set(cool) == set(loaded) else 1,
    }

    os.makedirs("results", exist_ok=True)
    with open("results/exp2_octonion.json", "w") as f:
        json.dump(res, f, indent=2)
    print(json.dumps(res, indent=2))

def _burn(stop):
    x = 1.000001
    while not stop.is_set():
        x = (x * 1.0000001) ** 0.5 + 1.0

if __name__ == "__main__":
    main()
