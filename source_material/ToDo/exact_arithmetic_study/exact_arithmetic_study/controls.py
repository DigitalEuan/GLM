#!/usr/bin/env python3
"""
controls.py — required-control battery for the exact-arithmetic visibility study.

Parts (run selectively):
  --part f32val    validate struct-emulated float32 against true numpy float32
  --part mpmath    mpmath binary 80/160/320-bit vs decimal 25/50/100 controls
  --part caps      denominator-cap control: exact death step vs cap bits
  --part perturb   100 perturbed ICs per model family + bootstrap CIs
  --part longrun   float32 logistic structure (collapse/cycles) + density checks
  --part intervals rational interval arithmetic feasibility/width explosion

Uses the same model definitions as exact_arithmetic_study.py (imports it).
"""

import argparse
import json
import math
import os
import random
import struct
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import exact_arithmetic_study as E  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "controls")
SEED = 20261202


def f32(x):
    return struct.unpack("f", struct.pack("f", x))[0]


def jwrite(name, obj):
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, name)
    with open(p, "w") as fh:
        json.dump(obj, fh, indent=1, default=str)
    print("wrote", p)


def bootstrap_ci(vals, n=2000, alpha=0.05, seed=SEED):
    if not vals:
        return None, None
    rng = random.Random(seed)
    m = len(vals)
    means = []
    for _ in range(n):
        s = sum(vals[rng.randrange(m)] for _ in range(m)) / m
        means.append(s)
    means.sort()
    return means[int(n * alpha / 2)], means[int(n * (1 - alpha / 2))]


# ----------------------------------------------------------------------------
# f32 emulation validation (numpy float32 = true binary32 semantics)
# ----------------------------------------------------------------------------

def part_f32val():
    import numpy as np

    report = {}

    # logistic: 40 ICs, 5000 steps, struct-emulation vs numpy float32
    rng = random.Random(SEED)
    diffs = 0
    collapse_agree = 0
    tested = 0
    for i in range(40):
        x0 = rng.random()
        a = f32(x0)
        b = np.float32(x0)
        r_a, r_b = 4.0, np.float32(4.0)
        ca = cb = None
        for t in range(1, 5001):
            a = f32(r_a * a * f32(1.0 - a))
            b = np.float32(r_b * b * np.float32(np.float32(1.0) - b))
            if ca is None and (a == 0.0 or a == 1.0):
                ca = t
            if cb is None and (b == 0.0 or b == 1.0):
                cb = t
            if float(b) != a:
                diffs += 1
                break
        tested += 1
        if ca == cb:
            collapse_agree += 1
    report["logistic_5000_steps"] = {
        "orbits": tested,
        "trajectories_identical": tested - diffs,
        "collapse_step_agreement": collapse_agree,
    }

    # gd + replicator + diffusion spot checks (200 steps each, 10 ICs)
    mism = 0
    for i in range(10):
        x = rng.random()
        eta = f32(0.5)
        c = f32(1.0 / 3.0)
        xa, xb = f32(x), np.float32(x)
        for t in range(200):
            xa = f32(xa - f32(eta * f32(xa - c)))
            xb = np.float32(xb - np.float32(eta * np.float32(xb - c)))
            if float(xb) != xa:
                mism += 1
                break
    report["gd_stagnation_200_steps"] = {"orbits": 10, "mismatches": mism}

    mism = 0
    for i in range(10):
        x = rng.random()
        xa, xb = f32(x), np.float32(x)
        for t in range(200):
            f1a = f32(f32(2.0 * xa) + f32(1.0 - xa))
            f2a = f32(xa + f32(2.0 * f32(1.0 - xa)))
            numa = f32(xa * f1a)
            xa = f32(numa / f32(numa + f32(f32(1.0 - xa) * f2a)))
            one = np.float32(1.0)
            omx = np.float32(one - xb)
            f1 = np.float32(np.float32(2.0) * xb + omx)
            f2 = np.float32(xb + np.float32(2.0) * omx)
            num = np.float32(xb * f1)
            xb = np.float32(num / np.float32(num + np.float32(omx * f2)))
            if float(xb) != xa:
                mism += 1
                break
    report["replicator_200_steps"] = {"orbits": 10, "mismatches": mism}

    jwrite("f32_validation.json", report)


# ----------------------------------------------------------------------------
# mpmath binary 80/160/320-bit controls
# ----------------------------------------------------------------------------

def part_mpmath():
    import mpmath as mp

    report = {}

    # GD threshold regime classification at binary precisions
    cases = {
        "G-thresh-plus": ("1", "2.00000000000000000001"),
        "G-thresh-minus": ("1", "1.99999999999999999999"),
        "G-thresh-a3": ("3", "0.666666666666666666666666666667"),
        "G-thresh-1e40": ("1", "2.00000000000000000000000000000000000000001"),
    }
    regime = {}
    for name, (a_s, eta_s) in cases.items():
        regime[name] = {}
        for bits in (80, 160, 320):
            mp.mp.prec = bits
            a = mp.mpf(a_s)
            eta = mp.mpf(eta_s)
            m = 1 - eta * a
            cls = "divergent" if abs(m) > 1 else ("marginal" if abs(m) == 1 else "convergent")
            regime[name]["mp%d" % bits] = {"m": mp.nstr(m, 12), "class": cls}
        # exact reference
        m_ex = 1 - Fraction(a_s) * Fraction(eta_s)
        regime[name]["exact"] = {
            "class": "divergent" if abs(m_ex) > 1 else "convergent"}
    report["gd_regime_mpmath"] = regime

    # trajectory agreement: logistic at mpmath(320 bits) vs decimal precisions.
    # compares the first step at which the two disagree at 15 significant digits.
    mp.mp.prec = 320
    log_agree = {}
    for prec_name, dec in (("dec25", 25), ("dec50", 50), ("dec100", 100)):
        ctx = E.decimal_context(dec)
        x_mp = mp.mpf("0.1")
        x_d = ctx.create_decimal("0.1")
        first_diff = None
        for t in range(1, 201):
            x_mp = 4 * x_mp * (1 - x_mp)
            x_d = ctx.multiply(ctx.multiply(4, x_d), ctx.subtract(1, x_d))
            if first_diff is None:
                try:
                    x_d_as_mp = mp.mpf(str(x_d))
                    if abs(x_d_as_mp - x_mp) > mp.mpf("1e-15") * abs(x_mp):
                        first_diff = t
                except Exception:
                    first_diff = t
        log_agree[prec_name] = {"first_15digit_disagreement_vs_mpmath320": first_diff}
    report["logistic_mpmath320_vs_decimal"] = log_agree

    # Henon escape decision agreement mpmath(160) vs decimal(50)
    mp.mp.prec = 160
    rng = random.Random(SEED)
    flips = 0
    for i in range(40):
        a_s = "1.427"
        b_s = "0.3"
        x0 = mp.mpf(rng.randrange(-125, 125)) / 100
        y0 = mp.mpf(rng.randrange(-40, 40)) / 100
        x, y, a, b = x0, y0, mp.mpf(a_s), mp.mpf(b_s)
        esc_mp = None
        for t in range(1, 6001):
            x, y = 1 - a * x * x + y, b * x
            if abs(x) > 100:
                esc_mp = t
                break
        ctx = E.decimal_context(50)
        x = ctx.create_decimal(str(x0))
        y = ctx.create_decimal(str(y0))
        a = ctx.create_decimal(a_s)
        b = ctx.create_decimal(b_s)
        esc_d = None
        for t in range(1, 6001):
            x, y = (ctx.add(ctx.subtract(1, ctx.multiply(ctx.multiply(a, x), x)), y),
                    ctx.multiply(b, x))
            if abs(x) > 100:
                esc_d = t
                break
        if (esc_mp is None) != (esc_d is None):
            flips += 1
    report["henon_mpmath160_vs_dec50"] = {"ic": 40, "escape_decision_flips": flips}

    jwrite("mpmath_controls.json", report)


# ----------------------------------------------------------------------------
# denominator-cap control
# ----------------------------------------------------------------------------

def part_caps():
    report = {}
    c = [x for x in E.CASES if E.case_id(x) == "logistic_L-nominal"][0]
    for cap in (2 ** 16, 2 ** 18, 2 ** 20, 2 ** 22, 2 ** 24):
        s = E.run_case(c, 60, OUT, cap, "a")
        report["cap_2^%d" % cap.bit_length()] = {
            "death_step": s["exact"]["death_step"],
            "denom_bits_strictly_increasing": s["exact"][
                "denominator_bits_strictly_increasing"],
        }
    jwrite("denominator_caps.json", report)


# ----------------------------------------------------------------------------
# perturbation battery (>= 100 ICs per family, bootstrap CIs)
# ----------------------------------------------------------------------------

def part_perturb():
    rng = random.Random(SEED)
    out = {}

    # ---- Henon: escape-decision flips f64 vs decimal-60 at a = 1.427 --------
    from decimal import Decimal
    ctx60 = E.decimal_context(60)
    a_s, b_s = "1.427", "0.3"
    flips = []
    dirs = {"f64_esc_only": 0, "dec_esc_only": 0}
    tdiffs = []
    for i in range(100):
        x0s = Decimal(rng.randrange(-125, 125)) / 100
        y0s = Decimal(rng.randrange(-40, 40)) / 100

        def run_float():
            x, y, a, b = float(x0s), float(y0s), float(a_s), float(b_s)
            for t in range(1, 6001):
                x, y = 1 - a * x * x + y, b * x
                if abs(x) > 100:
                    return t
            return None

        def run_dec():
            x = ctx60.create_decimal(str(x0s))
            y = ctx60.create_decimal(str(y0s))
            a = ctx60.create_decimal(a_s)
            b = ctx60.create_decimal(b_s)
            for t in range(1, 6001):
                x = ctx60.add(ctx60.subtract(1, ctx60.multiply(ctx60.multiply(a, x), x)), y)
                y = ctx60.multiply(b, x)
                if abs(x) > 100:
                    return t
            return None

        tf, td = run_float(), run_dec()
        f = 0
        if (tf is None) != (td is None):
            f = 1
            if tf is not None:
                dirs["f64_esc_only"] += 1
            else:
                dirs["dec_esc_only"] += 1
        flips.append(f)
        if tf is not None and td is not None:
            tdiffs.append(abs(tf - td))
    lo, hi = bootstrap_ci(flips)
    out["henon_crisis_a1.427"] = {
        "n": 100, "flips": sum(flips), "flip_rate": sum(flips) / 100,
        "bootstrap_95ci": [lo, hi], "directions": dirs,
        "escape_time_absdiff_when_both_escape": {
            "mean": sum(tdiffs) / len(tdiffs) if tdiffs else None,
            "max": max(tdiffs) if tdiffs else None},
    }

    # ---- logistic: f64 near-window hazard + f32 collapse rate -------------
    f32_coll = []
    f64_window_hits = 0
    f64_steps = 0
    for i in range(100):
        x = f32(rng.random())
        t_c = None
        for t in range(1, 20001):
            x = f32(4.0 * x * f32(1.0 - x))
            if x == 0.0 or x == 1.0:
                t_c = t
                break
        f32_coll.append(1 if t_c else 0)
        x = rng.random()
        for t in range(20000):
            x = 4.0 * x * (1.0 - x)
            f64_steps += 1
            if abs(x - 0.5) < 1.67e-8:
                f64_window_hits += 1
    lo, hi = bootstrap_ci(f32_coll)
    out["logistic_r4"] = {
        "f32_collapse_rate_20k": {"n": 100, "rate": sum(f32_coll) / 100,
                                  "bootstrap_95ci": [lo, hi]},
        "f64_window_hits_per_step": f64_window_hits / f64_steps,
        "f64_predicted_hazard": 2 * 1.67e-8 * (2 / math.pi),
    }

    # ---- gd: regime classification error rate over threshold neighbourhood -
    errs = []
    scales = []
    for i in range(100):
        k = rng.randrange(10, 22)          # delta = 1e-k, k in 10..21
        sign = rng.choice([1, -1])
        delta = Fraction(sign, 10 ** k)
        eta = Fraction(2) + delta          # a = 1
        m_ex = 1 - eta
        cls_ex = "divergent" if abs(m_ex) > 1 else "convergent"
        eta_f = float(eta)
        m_f = 1.0 - eta_f
        cls_f = "marginal" if m_f == -1.0 else (
            "divergent" if abs(m_f) > 1 else "convergent")
        errs.append(1 if cls_f != cls_ex else 0)
        scales.append(k)
    lo, hi = bootstrap_ci(errs)
    out["gd_threshold_eta2"] = {
        "n": 100, "classification_errors_f64": sum(errs),
        "error_rate": sum(errs) / 100, "bootstrap_95ci": [lo, hi],
        "delta_exponent_range": [min(scales), max(scales)],
    }

    # ---- gd: stagnation floor vs precision (c = 1/3, eta = 1/2) -----------
    floors = {}
    for name, cast, mk in (
            ("f32", f32, lambda: f32(1.0 / 3.0)),
            ("f64", float, lambda: float("0.333333333333333333333333333333")),
    ):
        c = mk()
        x = cast(1.0)
        for t in range(300):
            xn = cast(x - cast(0.5 * cast(x - c)))
            if xn == x:
                break
            x = xn
        floors[name] = {"step": t, "floor": abs(x - c)}
    from decimal import Decimal as D
    for prec in (25, 50, 100):
        ctx = E.decimal_context(prec)
        c = ctx.create_decimal("0.333333333333333333333333333333")
        x = ctx.create_decimal(1)
        half = ctx.create_decimal("0.5")
        for t in range(1000):
            xn = ctx.subtract(x, ctx.multiply(half, ctx.subtract(x, c)))
            if xn == x:
                break
            x = xn
        floors["dec%d" % prec] = {"step": t, "floor": str(abs(x - c))}
    floors["exact"] = {"floor": "never 0: residual = (1-eta)^t (x0-c) != 0"}
    out["gd_stagnation_floors"] = floors

    # ---- replicator: absorption rate & step (f64) -------------------------
    abs_steps = []
    absorbed = []
    for i in range(100):
        x = rng.uniform(1e-6, 1e-3)
        t_a = None
        for t in range(1, 100001):
            f1 = 2.0 * x + 1.0 * (1.0 - x)
            f2 = 1.0 * x + 2.0 * (1.0 - x)
            xb = x * f1 + (1.0 - x) * f2
            x = x * f1 / xb
            if x == 0.0 or x == 1.0:
                t_a = t
                break
        absorbed.append(1 if t_a else 0)
        abs_steps.append(t_a)
    steps_known = [s for s in abs_steps if s]
    lo, hi = bootstrap_ci(absorbed)
    out["replicator_absorption_f64"] = {
        "n": 100, "absorption_rate": sum(absorbed) / 100,
        "bootstrap_95ci": [lo, hi],
        "absorption_steps": {"min": min(steps_known) if steps_known else None,
                             "median": sorted(steps_known)[len(steps_known) // 2]
                             if steps_known else None,
                             "max": max(steps_known) if steps_known else None},
        "exact_semantics": "0 < x_t < 1 strictly for all t (no absorbing state)",
    }

    # ---- diffusion: mass drift + activation mismatch over perturbed ICs ---
    drifts = []
    act_mm = []
    for i in range(100):
        prm64 = {"kappa": 0.2, "corr": 0.05, "theta": 0.3}
        u = [rng.uniform(0.05, 0.6) for _ in range(8)]
        u0 = list(u)
        m0 = sum(u)
        maxdrift = 0.0
        th = 0.3
        patt0 = tuple(1 if v > th else 0 for v in u)
        mm_first = None
        for t in range(1, 251):
            u = E.diff_step(u, prm64, E.F64Field(), "a")
            maxdrift = max(maxdrift, abs(sum(u) - m0))
            patt = tuple(1 if v > th else 0 for v in u)
            if mm_first is None and patt != patt0:
                mm_first = t
        drifts.append(maxdrift)
        act_mm.append(mm_first)
    drifts_sorted = sorted(drifts)
    out["diffusion_f64"] = {
        "n": 100, "steps": 250,
        "mass_drift_max": {"min": drifts_sorted[0],
                           "median": drifts_sorted[50],
                           "max": drifts_sorted[-1],
                           "mean": sum(drifts) / 100},
        "activation_pattern_change_steps": {
            "count": sum(1 for s in act_mm if s),
            "note": "exact semantics: mass conserved identically; "
                    "pattern change step decidable exactly",
        },
    }

    jwrite("perturbation_battery.json", out)


# ----------------------------------------------------------------------------
# long-run structure probes (float32 logistic; density)
# ----------------------------------------------------------------------------

def part_longrun():
    rng = random.Random(SEED)
    out = {}

    # float32: 200 orbits x 20000 steps, collapse + cycle periods
    periods = {}
    collapses = []
    for i in range(200):
        x = f32(rng.random())
        seen = {}
        t_c = None
        period = None
        for t in range(1, 20001):
            if x in seen:
                period = t - seen[x]
                break
            seen[x] = t
            x = f32(4.0 * x * f32(1.0 - x))
            if x == 0.0 or x == 1.0:
                t_c = t
                break
        collapses.append(t_c)
        if period is not None:
            periods[period] = periods.get(period, 0) + 1
    col = [c for c in collapses if c]
    out["f32_logistic_structure"] = {
        "orbits": 200, "horizon": 20000,
        "collapsed": len(col),
        "collapse_steps": {"min": min(col) if col else None,
                           "median": sorted(col)[len(col) // 2] if col else None,
                           "max": max(col) if col else None},
        "cycle_periods_seen": periods,
        "collapsed_or_no_cycle": 200 - sum(periods.values()),
    }

    # invariant density float64 (1e6 steps) vs arcsine
    x = 0.1
    bins = [0] * 10
    n = 0
    for t in range(1, 1000001):
        x = 4.0 * x * (1.0 - x)
        if t > 1000:
            bins[min(int(x * 10), 9)] += 1
            n += 1
    F = lambda z: (2 / math.pi) * math.asin(math.sqrt(z))
    expected = [round(F((i + 1) / 10) - F(i / 10), 4) for i in range(10)]
    observed = [round(b / n, 4) for b in bins]
    out["f64_invariant_density"] = {"observed": observed, "arcsine_expected": expected,
                                    "mean": round(sum((i + 0.5) * bins[i]
                                                      for i in range(10)) / n, 6)}

    jwrite("longrun_structure.json", out)


# ----------------------------------------------------------------------------
# rational interval arithmetic battery
# ----------------------------------------------------------------------------

class IFrac:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        self.lo = lo
        self.hi = lo if hi is None else hi

    def width(self):
        return self.hi - self.lo

    def __add__(self, o):
        return IFrac(self.lo + o.lo, self.hi + o.hi)

    def __sub__(self, o):
        return IFrac(self.lo - o.hi, self.hi - o.lo)

    def __mul__(self, o):
        c = [self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi]
        return IFrac(min(c), max(c))

    def neg(self):
        return IFrac(-self.hi, -self.lo)

    def mid(self):
        return (self.lo + self.hi) / 2


def part_intervals():
    out = {}
    one = IFrac(Fraction(1))

    # logistic interval width explosion from a thin enclosure
    r = IFrac(Fraction(4))
    x = IFrac(Fraction(1, 10), Fraction(1, 10) + Fraction(1, 10 ** 30))
    widths = []
    vac = None
    bits_last = 0
    feasible_steps = None
    for t in range(1, 400):
        x = r * x * (one - x)
        w = float(x.width())
        widths.append(w)
        bits_last = max(x.lo.denominator.bit_length(), x.hi.denominator.bit_length())
        if w > 1:
            vac = t
            break  # vacuous enclosure
        if bits_last > 2 ** 22:
            feasible_steps = t
            break  # exact-endpoint representation infeasible
    out["logistic_interval"] = {
        "initial_width": "1e-30",
        "steps_to_vacuous_width>1": vac,
        "steps_feasible_exact_endpoints": feasible_steps,
        "denominator_bits_at_stop": bits_last,
        "analytic_extrapolation": "width ~ 1e-30 * 2^t (Lyapunov ln2) -> "
                                  "vacuous near t=100; exact-endpoint rationals "
                                  "become infeasible much earlier (~22 steps)",
        "widths_sampled": [float(widths[i]) for i in range(0, len(widths), 4)],
        "verdict": "interval branch feasible only for a short window; "
                   "wrapping/denominator growth make it vacuous before 250 steps",
    }

    # Henon interval width explosion
    a = IFrac(Fraction(1427, 1000))
    b = IFrac(Fraction(3, 10))
    x = IFrac(Fraction(1, 4))
    y = IFrac(-Fraction(1, 4))
    vac = None
    feasible_steps = None
    bits_last = 0
    for t in range(1, 400):
        nx = one - a * x * x + y
        ny = b * x
        x, y = nx, ny
        w = float(max(x.width(), y.width()))
        bits_last = max(bits_last, x.lo.denominator.bit_length(),
                        x.hi.denominator.bit_length())
        if w > 1:
            vac = t
            break  # vacuous enclosure
        if bits_last > 2 ** 22:
            feasible_steps = t
            break
    out["henon_interval"] = {"steps_to_vacuous_width>1": vac,
                             "steps_feasible_exact_endpoints": feasible_steps,
                             "denominator_bits_at_stop": bits_last}
    out["henon_interval"] = {"steps_to_vacuous_width>1": vac}

    # GD interval: certified sign of (x - c) while informative
    eta = IFrac(Fraction(1, 2))
    a = IFrac(Fraction(1))
    c = IFrac(Fraction(1, 3))
    x = IFrac(Fraction(1), Fraction(1) + Fraction(1, 10 ** 30))
    sign_ok_until = None
    for t in range(1, 300):
        x = x - eta * (a * (x - c))
        if x.lo > c.hi or x.hi < c.lo:
            continue
        if sign_ok_until is None:
            sign_ok_until = t
            break  # informative window over
    out["gd_interval"] = {
        "steps_until_interval_straddles_c": sign_ok_until,
        "verdict": "certified sign of gradient for the early window; "
                   "exact branch already gives the closed form x_t = m^t x_0",
    }

    jwrite("interval_arithmetic.json", out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", required=True,
                    choices=["f32val", "mpmath", "caps", "perturb", "longrun",
                             "intervals", "all"])
    args = ap.parse_args()
    parts = [args.part] if args.part != "all" else [
        "f32val", "mpmath", "caps", "perturb", "longrun", "intervals"]
    for p in parts:
        print("=== part", p)
        globals()["part_" + p]()


if __name__ == "__main__":
    main()
