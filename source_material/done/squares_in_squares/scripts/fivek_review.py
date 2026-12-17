#!/usr/bin/env python3
"""fivek_review.py — the 5,000-row review instrument (run 167, doc 121).

Reads the delivered table (n = 1..1000, `workspace/submission/table.json`)
and the extended construction census (n = 1001..5000,
`workspace/push/extended_table_5000.json`), and prints the groupings doc 121
uses. Writes `workspace/push/fivek_review.json`.

Exactness contract
------------------
* beat / tie is decided in `Fraction`: the recorded side (a decimal string,
  read exactly) against the integer grid side minus the study's 1e-8 margin.
  No float decides a status.
* axis / tilted is decided by `theta == 0.0`, an exact comparison of the
  recorded decimal (the CSV writes 0 for every axis square).
* the score split is a 40-digit `Decimal` sum with `Decimal.sqrt()`; it is a
  decimal rendering of an irrational quantity, labelled as such.
* depth figures, class counts, log10 M and log10 F are descriptive floats.
  The direction-class census clusters the CSV's decimal angles at 1e-9 (the
  resolution every other instrument uses) and is a *screen*; the exact
  statement it supports (c = 1 iff axis iff tie) is proved in doc 121 §8,
  not read off the screen.

Usage:  python3 scripts/fivek_review.py [--write]
"""

import json
import math
import statistics
import sys
from collections import Counter, defaultdict
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 40
ROOT = "."
DELIVERED = f"{ROOT}/workspace/submission/table.json"
EXTENDED = f"{ROOT}/workspace/push/extended_table_5000.json"
OUT = f"{ROOT}/workspace/push/fivek_review.json"
MARGIN = Fraction(1, 10**8)          # the study's beat margin (doc 121 §2)
ANGLE_TOL = 1e-9                     # screen only


def grid_side(n: int) -> int:
    k = math.isqrt(n)
    return k if k * k == n else k + 1


def side_of(v) -> Fraction:
    return Fraction(Decimal(str(v["L"])))


def dec(x) -> Decimal:
    F = Fraction(x)
    return Decimal(F.numerator) / Decimal(F.denominator)


def depth(L: Fraction, n: int) -> float:
    """Descriptive only: the score's depth L/sqrt(n) - 1."""
    return float(L) / math.sqrt(n) - 1.0


def census(state):
    """Direction-class multiplicities of a recorded pose (SCREEN).

    A square rotated by pi/2 is the same direction, so angles are reduced
    mod pi/2 and clustered at ANGLE_TOL. Returns the exponents sorted
    descending: the pose's class census e.
    """
    half_pi = math.pi / 2.0
    thetas = sorted((s[2] % half_pi) for s in state)
    clusters = []
    cur = [thetas[0]]
    for t in thetas[1:]:
        if t - cur[-1] <= ANGLE_TOL:
            cur.append(t)
        else:
            clusters.append(cur)
            cur = [t]
    clusters.append(cur)
    return sorted((len(c) for c in clusters), reverse=True)


def log10_factorial(n: int) -> float:
    return math.lgamma(n + 1) / math.log(10.0)


def log10_multinomial(e, n: int) -> float:
    return log10_factorial(n) - sum(log10_factorial(x) for x in e)


def edges(e, n: int) -> int:
    """The doc's edge law E = (M/n) * sum_{i<j} e_i e_j, exact integer."""
    # M is the multinomial; compute exactly, then divide by n (the law is exact).
    from math import factorial
    c = len(e)
    if c < 2:
        return 0
    denom = 1
    for x in e:
        denom *= factorial(x)
    M = factorial(sum(e)) // denom
    pair = sum(e[i] * e[j] for i in range(c) for j in range(i + 1, c))
    assert (M * pair) % n == 0, "edge law is not integral"
    return M * pair // n


def pearson(xs, ys) -> float:
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    vx = sum((x - mx) ** 2 for x in xs)
    vy = sum((y - my) ** 2 for y in ys)
    return cov / math.sqrt(vx * vy)


def delivered():
    t = json.load(open(DELIVERED))
    rows = []
    for n in range(1, 1001):
        v = t[str(n)]
        L = side_of(v)
        K = grid_side(n)
        state = v["state"]
        axis = all(s[2] == 0.0 for s in state)
        e = census(state)
        rows.append({
            "n": n,
            "L": str(L),
            "grid": K,
            "beat": L < K - MARGIN,
            "axis": axis,
            "c": len(e),
            "census": e,
            "log10M": log10_multinomial(e, n),
            "log10F": sum(log10_factorial(x) for x in e),
            "E": edges(e, n),
            "depth": depth(L, n),
            "src": str(v.get("src", "")),
            "r": K * K - n,
        })
    return rows


def extended():
    x = json.load(open(EXTENDED))
    rows = []
    for n in range(1001, 5001):
        v = x[str(n)]
        L = side_of(v)
        K = grid_side(n)
        rows.append({
            "n": n, "L": str(L), "grid": K,
            "beat": L < K - MARGIN, "src": str(v.get("src", "")),
            "r": K * K - n, "depth": depth(L, n),
        })
    return rows


def main():
    d = delivered()
    x = extended()
    out = {}

    # ---- 1. the delivered window -------------------------------------
    beats = [r for r in d if r["beat"]]
    ties = [r for r in d if not r["beat"]]
    score_beat = sum(dec(r["L"]) / Decimal(r["n"]).sqrt() - 1 for r in beats)
    score_tie = sum(dec(r["L"]) / Decimal(r["n"]).sqrt() - 1 for r in ties)
    axis = [r for r in d if r["axis"]]
    print("== 1. delivered table (scored) ==")
    print(f"rows 1000: beats {len(beats)}, ties {len(ties)}")
    print(f"score {score_beat + score_tie:.12f} = {score_beat:.6f} (beats) + {score_tie:.6f} (ties)")
    print(f"axis-aligned rows {len(axis)}; every axis row a tie: {all(not r['beat'] for r in axis)}; "
          f"every beat non-axis: {all(not r['axis'] for r in beats)}")
    out["delivered"] = {
        "beats": len(beats), "ties": len(ties),
        "score": str(score_beat + score_tie),
        "score_beats": str(score_beat), "score_ties": str(score_tie),
        "axis_rows": len(axis),
        "axis_all_ties": all(not r["beat"] for r in axis),
        "beats_all_tilted": all(not r["axis"] for r in beats),
    }

    # ---- 2. the r-frontier (r = K^2 - n) ------------------------------
    rtab = defaultdict(lambda: [0, 0])
    for r in d:
        rtab[r["r"]][1] += 1
        if r["beat"]:
            rtab[r["r"]][0] += 1
    print("\n== 2. r-frontier, r = K^2 - n (1..1000) ==")
    print("  ".join(f"r={r}:{rtab[r][0]}/{rtab[r][1]}" for r in range(0, 31)))
    hi = [r for r in rtab if r >= 27]
    print(f"r >= 27: {sum(rtab[r][0] for r in hi)}/{sum(rtab[r][1] for r in hi)} beaten")
    out["frontier_r"] = {str(r): rtab[r] for r in sorted(rtab)}

    # ---- 3. per band -------------------------------------------------
    band = defaultdict(lambda: Counter())
    for r in d:
        band[math.isqrt(r["n"])]["beat" if r["beat"] else "tie"] += 1
    print("\n== 3. per band k: beat/tie (1..1000) ==")
    print(" ".join(f"{k}:{band[k]['beat']}/{band[k]['tie']}" for k in sorted(band)))
    out["bands"] = {str(k): dict(band[k]) for k in sorted(band)}

    # ---- 4. the class census -----------------------------------------
    print("\n== 4. direction-class census (screen at 1e-9) ==")
    print("c distribution:", dict(sorted(Counter(min(r["c"], 10) for r in d).items())))
    print("c distribution among beats:", dict(sorted(Counter(min(r["c"], 10) for r in beats).items())))
    cs = [r["c"] for r in beats]
    print(f"beats: c median {statistics.median(cs):.0f}, "
          f"q1 {statistics.quantiles(cs, n=4)[0]:.0f}, q3 {statistics.quantiles(cs, n=4)[2]:.0f}, max {max(cs)}")
    print(f"beats: log10 M median {statistics.median(r['log10M'] for r in beats):.1f} "
          f"(min {min(r['log10M'] for r in beats):.1f}); "
          f"log10 F median {statistics.median(r['log10F'] for r in beats):.1f}")
    print(f"corr(c, depth) over beats = {pearson([r['c'] for r in beats], [r['depth'] for r in beats]):.3f}")
    two = [r for r in beats if r["c"] == 2]
    print(f"c = 2 rows {len(two)}: corr(minority fraction, depth) = "
          f"{pearson([r['census'][1] / r['n'] for r in two], [r['depth'] for r in two]):.3f}")
    out["census"] = {
        "c_all": dict(sorted(Counter(min(r["c"], 10) for r in d).items())),
        "c_beats": dict(sorted(Counter(min(r["c"], 10) for r in beats).items())),
        "beats_c_median": statistics.median(cs),
        "beats_log10M_median": statistics.median(r["log10M"] for r in beats),
        "beats_log10F_median": statistics.median(r["log10F"] for r in beats),
        "corr_c_depth": pearson([r["c"] for r in beats], [r["depth"] for r in beats]),
        "corr_minority_depth": pearson([r["census"][1] / r["n"] for r in two],
                                       [r["depth"] for r in two]),
        "rows": [{k: r[k] for k in ("n", "c", "census", "log10M", "log10F", "E", "depth")}
                 for r in d],
    }

    # ---- 5. the extended window --------------------------------------
    xb = [r for r in x if r["beat"]]
    xt = [r for r in x if not r["beat"]]
    seeds = [r for r in x if r["src"] not in ("grid", "") and not r["src"].startswith("closure:")]
    runs = Counter(int(r["src"].split("-")[1]) for r in x if r["src"].startswith("closure:from-"))
    lower = [r for r in x if r["n"] - math.isqrt(r["n"]) ** 2 <= math.isqrt(r["n"])]
    upper = [r for r in x if r["n"] - math.isqrt(r["n"]) ** 2 > math.isqrt(r["n"])]
    print("\n== 5. extended window (n = 1001..5000, construction census) ==")
    print(f"rows 4000: beats {len(xb)}, ties {len(xt)}; sum depth {sum(r['depth'] for r in x):.4f}")
    print(f"lower half (j <= k): {len(lower)} rows, {sum(1 for r in lower if r['beat'])} beaten; "
          f"upper half: {len(upper)} rows, {sum(1 for r in upper if r['beat'])} beaten")
    print(f"beats r range {min(r['r'] for r in xb)}..{max(r['r'] for r in xb)}; "
          f"beat depth median {statistics.median(r['depth'] for r in xb):.2e}")
    print(f"seeds {len(seeds)}; closure parents {len(runs)}; closure rows {sum(runs.values())}; "
          f"median run {statistics.median(runs.values()):.0f}, max {max(runs.values())}")
    print("seed sources:", dict(Counter(r["src"].split(":")[0] for r in seeds)))
    out["extended"] = {
        "beats": len(xb), "ties": len(xt),
        "sum_depth": sum(r["depth"] for r in x),
        "lower_rows": len(lower), "lower_beats": sum(1 for r in lower if r["beat"]),
        "upper_rows": len(upper), "upper_beats": sum(1 for r in upper if r["beat"]),
        "beat_r_min": min(r["r"] for r in xb), "beat_r_max": max(r["r"] for r in xb),
        "seeds": len(seeds), "closure_parents": len(runs), "closure_rows": sum(runs.values()),
        "seed_sources": dict(Counter(r["src"].split(":")[0] for r in seeds)),
    }

    if "--write" in sys.argv:
        with open(OUT, "w") as fh:
            json.dump(out, fh, indent=1, sort_keys=True)
        print(f"\nwrote {OUT}")
    else:
        print("\n(dry run; pass --write to emit fivek_review.json)")


if __name__ == "__main__":
    main()
