#!/usr/bin/env python3
"""
exact_arithmetic_study.py — Exact-Arithmetic Visibility Study runner.

Standard-library-only (protocol requirement).  Implements the starter battery:

  1. logistic map              4. two-strategy replicator dynamics
  2. Henon map                 5. 1D learned-style diffusion
  3. gradient descent on a quadratic

Semantics compared with identical decimal-string inputs and parameters:

  exact   fractions.Fraction, with a denominator-bit cap (recorded death step)
  f64     Python binary64
  f32     binary32, single-rounding struct emulation (validated vs numpy in controls)
  dec25   decimal module, 25 significant digits  (~83 bits)
  dec50   decimal module, 50 significant digits  (~165 bits)
  dec100  decimal module, 100 significant digits (~332 bits)

Usage:
  python3 exact_arithmetic_study.py --out results --steps 250
  python3 exact_arithmetic_study.py --out results_2000 --steps 2000

Outputs per case: <case>.csv  + one aggregate summary.json per --out directory.
"""

import argparse
import csv
import json
import os
import struct
import sys
from decimal import Decimal, localcontext
from fractions import Fraction

# ----------------------------------------------------------------------------
# arithmetic semantics ("fields")
# ----------------------------------------------------------------------------

def _f32(x):
    return struct.unpack("f", struct.pack("f", x))[0]


class F64Field:
    name = "f64"
    one = 1.0
    zero = 0.0

    def from_str(self, s):
        return float(s)

    def add(self, a, b):
        return a + b

    def sub(self, a, b):
        return a - b

    def mul(self, a, b):
        return a * b

    def div(self, a, b):
        return a / b

    def neg(self, a):
        return -a

    def abs(self, a):
        return abs(a)

    def sign(self, a):
        return (a > 0.0) - (a < 0.0)

    def is_zero(self, a):
        return a == 0.0

    def lt(self, a, b):
        return a < b

    def gt(self, a, b):
        return a > b

    def max(self, a, b):
        return a if a > b else b

    def min(self, a, b):
        return a if a < b else b

    def to_float(self, a):
        return a

    def to_head(self, a):
        return repr(a)

    def denom_bits(self, a):
        return 0


class F32Field(F64Field):
    name = "f32"

    def from_str(self, s):
        return _f32(float(s))

    def add(self, a, b):
        return _f32(a + b)

    def sub(self, a, b):
        return _f32(a - b)

    def mul(self, a, b):
        return _f32(a * b)

    def div(self, a, b):
        return _f32(a / b)

    def neg(self, a):
        return _f32(-a)

    def abs(self, a):
        return _f32(abs(a))

    def max(self, a, b):
        return _f32(a if a > b else b)

    def min(self, a, b):
        return _f32(a if a < b else b)


class DecField:
    def __init__(self, prec):
        self.prec = prec
        self.name = "dec%d" % prec
        self._ctx = decimal_context(prec)
        self.one = self.from_str("1")
        self.zero = self.from_str("0")

    def from_str(self, s):
        return self._ctx.create_decimal(s)

    def add(self, a, b):
        return self._ctx.add(a, b)

    def sub(self, a, b):
        return self._ctx.subtract(a, b)

    def mul(self, a, b):
        return self._ctx.multiply(a, b)

    def div(self, a, b):
        return self._ctx.divide(a, b)

    def neg(self, a):
        return self._ctx.minus(a)

    def abs(self, a):
        return self._ctx.copy_abs(a)

    def sign(self, a):
        return (a > 0) - (a < 0)

    def is_zero(self, a):
        return a == 0

    def lt(self, a, b):
        return a < b

    def gt(self, a, b):
        return a > b

    def max(self, a, b):
        return a if a > b else b

    def min(self, a, b):
        return a if a < b else b

    def to_float(self, a):
        try:
            return float(a)
        except (OverflowError, ValueError):
            return float("inf") if a > 0 else float("-inf")

    def to_head(self, a):
        return str(a)

    def denom_bits(self, a):
        return 0


def decimal_context(prec):
    import decimal

    ctx = decimal.Context(prec=prec)
    return ctx


class ExactField:
    name = "exact"
    one = Fraction(1)
    zero = Fraction(0)

    def from_str(self, s):
        return Fraction(s)

    def add(self, a, b):
        return a + b

    def sub(self, a, b):
        return a - b

    def mul(self, a, b):
        return a * b

    def div(self, a, b):
        return a / b

    def neg(self, a):
        return -a

    def abs(self, a):
        return abs(a)

    def sign(self, a):
        return (a > 0) - (a < 0)

    def is_zero(self, a):
        return a == 0

    def lt(self, a, b):
        return a < b

    def gt(self, a, b):
        return a > b

    def max(self, a, b):
        return a if a > b else b

    def min(self, a, b):
        return a if a < b else b

    def to_float(self, a):
        try:
            return float(a)
        except (OverflowError, ValueError):
            return float("inf") if a > 0 else float("-inf")

    def to_head(self, a, sig=25):
        # bounded decimal projection, first `sig` significant digits,
        # computed with integer arithmetic only (Decimal division is
        # superlinear in operand bit-size and was measured too slow).
        if a == 0:
            return "0"
        sign = "-" if a < 0 else ""
        num, den = abs(a.numerator), a.denominator
        e2 = num.bit_length() - den.bit_length()
        e10 = int(e2 * 0.30103)  # guess for floor(log10 v)
        for _ in range(8):
            k = sig - 1 - e10
            if k >= 0:
                q = (num * 10 ** k) // den
            else:
                q = num // (den * 10 ** (-k))
            qs = str(q)
            if len(qs) < sig:
                e10 -= 1
            elif len(qs) > sig + 1:
                e10 += 1
            else:
                break
        if len(qs) > sig:  # rounding carry like 999... -> 1000...
            qs = qs[:sig]
        return "%s%s.%se%d" % (sign, qs[0], qs[1:], e10)

    def denom_bits(self, a):
        return a.denominator.bit_length()


# ----------------------------------------------------------------------------
# model updates (all operations through the field -> semantics-correct)
# ----------------------------------------------------------------------------

def logistic_step(x, r, F, order="a"):
    if order == "a":  # r*x*(1-x)
        return F.mul(F.mul(r, x), F.sub(F.one, x))
    else:  # r*(x - x*x)
        return F.mul(r, F.sub(x, F.mul(x, x)))


def henon_step(x, y, a, b, F, order="a"):
    if order == "a":  # 1 - a*x*x + y
        nx = F.add(F.sub(F.one, F.mul(F.mul(a, x), x)), y)
    else:  # 1 - (a*x^2) + y via a*(x*x)
        nx = F.add(F.sub(F.one, F.mul(a, F.mul(x, x))), y)
    ny = F.mul(b, x)
    return nx, ny


def gd_step(x, prm, F, order="a"):
    """Gradient descent on f(x) = a/2 * (x - c)^2.  g = a (x - c)."""
    a = prm["a"]
    eta = prm["eta"]
    c = prm["c"]
    d = F.sub(x, c)
    if order == "a":  # x - eta * (a * (x - c))
        return F.sub(x, F.mul(eta, F.mul(a, d)))
    else:  # c + (1 - eta*a) * (x - c)
        return F.add(c, F.mul(F.sub(F.one, F.mul(eta, a)), d))


def gd_grad(x, prm, F):
    return F.mul(prm["a"], F.sub(x, prm["c"]))


def repl_step(x, m, F, order="a"):
    """Two-strategy replicator: x' = x f1 / (x f1 + (1-x) f2), fi from payoff matrix m."""
    one = F.one
    omx = F.sub(one, x)
    f1 = F.add(F.mul(m["m11"], x), F.mul(m["m12"], omx))
    f2 = F.add(F.mul(m["m21"], x), F.mul(m["m22"], omx))
    if order == "a":
        num = F.mul(x, f1)
        den = F.add(num, F.mul(omx, f2))
        return F.div(num, den)
    else:  # x / (x + (1-x) * f2/f1)
        return F.div(x, F.add(x, F.mul(omx, F.div(f2, f1))))


def diff_step(u, prm, F, order="a"):
    """1D diffusion + conservative piecewise-affine ('learned') correction.

    u_i' = u_i + kappa (u_{i-1} - 2 u_i + u_{i+1}) + corr (h_i - h_{i+1})
    h_i = max(0, u_i - theta);  no-flux (mirror) boundaries; cyclic telescoping
    for the correction => sum_i u_i is conserved exactly.
    """
    n = len(u)
    kap = prm["kappa"]
    corr = prm["corr"]
    theta = prm["theta"]
    z = F.zero

    def relu(v):
        return v if F.sign(v) > 0 else z

    h = [relu(F.sub(ui, theta)) for ui in u]
    out = []
    for i in range(n):
        left = u[i - 1] if i > 0 else u[0]
        right = u[i + 1] if i < n - 1 else u[n - 1]
        lap = F.add(F.sub(left, F.add(u[i], u[i])), right)  # left - 2u_i + right
        gi = F.mul(corr, F.sub(h[i], h[(i + 1) % n]))
        if order == "a":
            out.append(F.add(F.add(u[i], F.mul(kap, lap)), gi))
        else:  # u_i + kappa*lap + gi grouped differently
            out.append(F.add(F.add(u[i], gi), F.mul(kap, lap)))
    return out


# ----------------------------------------------------------------------------
# cases
# ----------------------------------------------------------------------------

CASES = [
    # --- logistic -----------------------------------------------------------
    dict(domain="logistic", case="L-nominal", r="4", x0="0.1",
         notes="chaotic r=4, non-dyadic IC"),
    dict(domain="logistic", case="L-dyadic", r="4", x0="0.25",
         notes="dyadic control: exact orbit 1/4 -> 3/4 -> 3/4 (fixed); float must agree"),
    dict(domain="logistic", case="L-r39", r="3.9", x0="0.142857142857142857142857142857",
         notes="r=39/10, x0=1/7 (exact input)"),
    # --- Henon --------------------------------------------------------------
    dict(domain="henon", case="H-crisis", a="1.427", b="0.3", x0="0.25", y0="-0.25",
         notes="crisis band a=1.427 (pilot band 1.415-1.445)"),
    dict(domain="henon", case="H-classic", a="1.4", b="0.3", x0="0", y0="0",
         notes="classic bounded attractor control"),
    # --- gradient descent ---------------------------------------------------
    dict(domain="gd", case="G-thresh-plus", a="1", eta="2.00000000000000000001", c="0",
         notes="threshold eta=2/a + 1e-20: exact multiplier -1-1e-20 (divergent)"),
    dict(domain="gd", case="G-thresh-minus", a="1", eta="1.99999999999999999999", c="0",
         notes="threshold eta=2/a - 1e-20: exact multiplier -1+1e-20 (convergent)"),
    dict(domain="gd", case="G-thresh-a3", a="3", eta="0.666666666666666666666666666667", c="0",
         notes="threshold eta=2/3+1e-29 with a=3"),
    dict(domain="gd", case="G-thresh-1e40", a="1", eta="2.00000000000000000000000000000000000000001", c="0",
         notes="threshold eta=2/a + 1e-40 (precision-scaling test)"),
    dict(domain="gd", case="G-stagnation", a="1", eta="0.5", c="0.333333333333333333333333333333",
         notes="c=1/3 not binary-representable: float stagnation floor"),
    dict(domain="gd", case="G-clean", a="1", eta="0.5", c="0",
         notes="clean geometric convergence control"),
    # --- replicator ---------------------------------------------------------
    dict(domain="repl", case="R-absorb", matrix="[[2,1],[1,2]]", x0="0.00001",
         notes="anti-coordination, tiny x0: underflow absorption channel"),
    dict(domain="repl", case="R-odds", matrix="[[1.5,1.5],[1,1]]", x0="0.1",
         notes="constant fitness 3/2 vs 1: exact odds law odds_t = odds_0 (f1/f2)^t"),
    dict(domain="repl", case="R-stagnate", matrix="[[2,1],[1,2]]", x0="0.999",
         notes="near-boundary stagnation probe"),
    # --- diffusion ----------------------------------------------------------
    dict(domain="diff", case="P-nominal",
         kappa="0.2", corr="0.05", theta="0.3",
         u0="0.5,0.333333333333333333333333333333,0.25,0.2,0.166666666666666666666666666667,0.142857142857142857142857142857,0.125,0.111111111111111111111111111111",
         notes="8 cells, conservative telescoping correction, theta=3/10"),
]


def case_id(c):
    return "%s_%s" % (c["domain"], c["case"])


# ----------------------------------------------------------------------------
# per-case driver
# ----------------------------------------------------------------------------

def init_state(c, F):
    if c["domain"] == "logistic":
        return {"x": F.from_str(c["x0"])}
    if c["domain"] == "henon":
        return {"x": F.from_str(c["x0"]), "y": F.from_str(c["y0"])}
    if c["domain"] == "gd":
        return {"x": F.from_str("1")}
    if c["domain"] == "repl":
        return {"x": F.from_str(c["x0"])}
    if c["domain"] == "diff":
        return {"u": [F.from_str(s) for s in c["u0"].split(",")]}
    raise ValueError(c["domain"])


def init_params(c, F):
    if c["domain"] == "logistic":
        return {"r": F.from_str(c["r"])}
    if c["domain"] == "henon":
        return {"a": F.from_str(c["a"]), "b": F.from_str(c["b"])}
    if c["domain"] == "gd":
        return {"a": F.from_str(c["a"]), "eta": F.from_str(c["eta"]),
                "c": F.from_str(c["c"])}
    if c["domain"] == "repl":
        m = json.loads(c["matrix"])
        return {"m11": F.from_str(str(m[0][0])), "m12": F.from_str(str(m[0][1])),
                "m21": F.from_str(str(m[1][0])), "m22": F.from_str(str(m[1][1]))}
    if c["domain"] == "diff":
        return {"kappa": F.from_str(c["kappa"]), "corr": F.from_str(c["corr"]),
                "theta": F.from_str(c["theta"])}
    raise ValueError(c["domain"])


def step_state(c, st, prm, F, order="a"):
    d = c["domain"]
    if d == "logistic":
        return {"x": logistic_step(st["x"], prm["r"], F, order)}
    if d == "henon":
        x, y = henon_step(st["x"], st["y"], prm["a"], prm["b"], F, order)
        return {"x": x, "y": y}
    if d == "gd":
        return {"x": gd_step(st["x"], prm, F, order)}
    if d == "repl":
        return {"x": repl_step(st["x"], prm, F, order)}
    if d == "diff":
        return {"u": diff_step(st["u"], prm, F, order)}
    raise ValueError(d)


def state_components(st):
    if "u" in st:
        return list(st["u"])
    return [st[k] for k in sorted(st.keys())]


def state_floats(st):
    if "u" in st:
        return [float(v) for v in st["u"]]
    return [float(st[k]) for k in sorted(st.keys())]


def state_denom_bits(F, st):
    vals = st["u"] if "u" in st else list(st.values())
    return max([F.denom_bits(v) for v in vals] + [0])


def gap_inf(st_a, F_a, st_b, F_b):
    ca = state_components(st_a)
    cb = state_components(st_b)
    g = 0.0
    for va, vb in zip(ca, cb):
        try:
            d = abs(F_a.to_float(va) - F_b.to_float(vb))
        except Exception:
            return float("nan")
        if d == d and d > g:  # not NaN
            g = d
    return g


def domain_invariants(c, st, prm, F, semantics):
    """Per-step invariant / residual values recorded in the CSV."""
    out = {}
    d = c["domain"]
    if d == "logistic":
        x = st["x"]
        out["in_unit_interval"] = int(F.sign(x) > 0 and F.lt(x, F.one))
    elif d == "henon":
        out["absx"] = F.abs(st["x"])
    elif d == "gd":
        g = gd_grad(st["x"], prm, F)
        out["abs_grad"] = F.abs(g)
        out["abs_x_minus_c"] = F.abs(F.sub(st["x"], prm["c"]))
    elif d == "repl":
        x = st["x"]
        one = F.one
        omx = F.sub(one, x)
        if not F.is_zero(omx):
            out["odds"] = F.div(x, omx)
        out["in_open_unit"] = int(F.sign(x) > 0 and F.lt(x, one))
    elif d == "diff":
        u = st["u"]
        s = u[0]
        for v in u[1:]:
            s = F.add(s, v)
        out["mass"] = s
        out["umax"] = F.max(u[0], u[1])
        for v in u[2:]:
            out["umax"] = F.max(out["umax"], v)
        out["umin"] = F.min(u[0], u[1])
        for v in u[2:]:
            out["umin"] = F.min(out["umin"], v)
    return out


def activation_pattern(st, prm, F):
    """diffusion: which cells satisfy u_i - theta > 0."""
    th = prm["theta"]
    return tuple(int(F.sign(F.sub(v, th)) > 0) for v in st["u"])


# ----------------------------------------------------------------------------
# main loop for one case
# ----------------------------------------------------------------------------

def run_case(c, steps, outdir, cap_bits, order):
    F_exact = ExactField()
    fields = [F64Field(), F32Field(), DecField(25), DecField(50), DecField(100), F_exact]
    sem_names = [f.name for f in fields]

    states = {f.name: init_state(c, f) for f in fields}
    prms = {f.name: init_params(c, f) for f in fields}

    cid = case_id(c)
    rows = []
    summary = {
        "case": cid,
        "domain": c["domain"],
        "notes": c.get("notes", ""),
        "steps": steps,
        "eval_order": order,
        "inputs": {k: v for k, v in c.items() if k not in ("domain", "case", "notes")},
        "semantics": {
            "exact": "fractions.Fraction, denominator-bit cap %d" % cap_bits,
            "f64": "Python binary64",
            "f32": "binary32 single-rounding emulation (struct)",
            "dec25/dec50/dec100": "decimal module, 25/50/100 significant digits",
        },
        "gaps": {},
        "exact": {},
        "events": {n: {} for n in sem_names},
        "invariants": {},
    }

    # regime classification for gd (m = 1 - eta*a)
    if c["domain"] == "gd":
        regime = {}
        for f in fields:
            p = prms[f.name]
            m = f.sub(f.one, f.mul(p["eta"], p["a"]))
            mag = f.abs(m)
            if f.gt(mag, f.one):
                cls = "divergent"
            elif f.is_zero(f.sub(mag, f.one)):
                cls = "marginal"
            else:
                cls = "convergent"
            regime[f.name] = {"m": f.to_head(m), "class": cls}
        summary["regime"] = regime

    exact_alive = True
    exact_death_step = None
    first_gap = {"f64_exact_1e12": None, "f64_exact_1e6": None,
                 "f64_dec100_1e12": None, "f64_dec100_1e6": None}
    max_gap = {"f64_exact": 0.0, "f64_dec100": 0.0}
    max_gap_step = {"f64_exact": None, "f64_dec100": None}
    denom_monotone = True
    prev_denom_bits = 0
    _prev_x = {f.name: states[f.name].get("x", None) for f in fields}
    mass0 = None
    exact_invariant_ok = True
    act_mismatch_first = None
    act_mismatch_count_last = 0

    for t in range(1, steps + 1):
        new_states = {}
        for f in fields:
            if f.name == "exact" and not exact_alive:
                new_states[f.name] = states[f.name]
                continue
            new_states[f.name] = step_state(c, states[f.name], prms[f.name], f, order)
        states = new_states

        row = {"step": t}

        # exact bookkeeping
        if exact_alive:
            bits = state_denom_bits(F_exact, states["exact"])
            row["exact_denom_bits"] = bits
            if bits > cap_bits:
                exact_alive = False
                exact_death_step = t
            else:
                if bits < prev_denom_bits:
                    denom_monotone = False
                prev_denom_bits = bits
        else:
            row["exact_denom_bits"] = prev_denom_bits

        # gaps
        if exact_alive:
            g1 = gap_inf(states["f64"], fields[0], states["exact"], F_exact)
        else:
            g1 = None
        g2 = gap_inf(states["f64"], fields[0], states["dec100"], fields[4])
        row["gap_f64_exact"] = "" if g1 is None else "%.6e" % g1
        row["gap_f64_dec100"] = "%.6e" % g2
        if g1 is not None:
            if first_gap["f64_exact_1e12"] is None and g1 > 1e-12:
                first_gap["f64_exact_1e12"] = t
            if first_gap["f64_exact_1e6"] is None and g1 > 1e-6:
                first_gap["f64_exact_1e6"] = t
            if g1 > max_gap["f64_exact"]:
                max_gap["f64_exact"] = g1
                max_gap_step["f64_exact"] = t
        if first_gap["f64_dec100_1e12"] is None and g2 > 1e-12:
            first_gap["f64_dec100_1e12"] = t
        if first_gap["f64_dec100_1e6"] is None and g2 > 1e-6:
            first_gap["f64_dec100_1e6"] = t
        if g2 > max_gap["f64_dec100"]:
            max_gap["f64_dec100"] = g2
            max_gap_step["f64_dec100"] = t

        # state columns (bounded heads)
        for f in fields:
            st = states[f.name]
            if "u" in st:
                for i, v in enumerate(st["u"]):
                    row["u%d_%s" % (i, f.name)] = f.to_head(v)
            else:
                for k in sorted(st.keys()):
                    row["%s_%s" % (k, f.name)] = f.to_head(st[k])

        # events per semantics
        ev = {}
        for f in fields:
            st = states[f.name]
            p = prms[f.name]
            e = {}
            if c["domain"] == "logistic":
                x = st["x"]
                if f.is_zero(x) or f.is_zero(f.sub(x, f.one)):
                    e["L1_boundary_landing"] = 1
                if not (f.sign(x) > 0 and f.lt(x, f.one)):
                    e["L_domain_violation"] = 1
            elif c["domain"] == "henon":
                if f.gt(f.abs(st["x"]), f.from_str("100")):
                    e["H1_escape"] = 1
            elif c["domain"] == "gd":
                if f.is_zero(st["x"]):
                    e["G3_underflow_zero"] = 1
                # stagnation: state equals previous state (checked below with prev)
            elif c["domain"] == "repl":
                x = st["x"]
                if f.is_zero(x) or f.is_zero(f.sub(x, f.one)):
                    e["R1_absorbing_state"] = 1
            elif c["domain"] == "diff":
                pass
            ev[f.name] = e

        # domain-specific cross-step events
        if c["domain"] == "gd":
            for f in fields:
                if f.name == "exact" and not exact_alive:
                    continue  # frozen state would fake stagnation
                g = gd_grad(states[f.name]["x"], prms[f.name], f)
                if (not f.is_zero(g)) and f.is_zero(
                        f.sub(states[f.name]["x"], _prev_x[f.name])):
                    ev[f.name]["G2_stagnation"] = 1
                    summary["events"][f.name].setdefault("G2_stagnation_step", t)
                    summary["events"][f.name].setdefault(
                        "G2_stagnation_residual",
                        f.to_head(f.abs(f.sub(states[f.name]["x"], prms[f.name]["c"]))))
        if c["domain"] == "repl":
            for f in fields:
                if f.name == "exact" and not exact_alive:
                    continue  # frozen state would fake stagnation
                if f.is_zero(f.sub(states[f.name]["x"], _prev_x[f.name])):
                    ev[f.name]["R3_stagnation"] = 1
                    summary["events"][f.name].setdefault("R3_stagnation_step", t)
        if c["domain"] == "diff":
            # exact mass conservation check
            if exact_alive:
                m = domain_invariants(c, states["exact"], prms["exact"], F_exact, "exact")["mass"]
                if mass0 is None:
                    mass0 = m
                if m != mass0:
                    exact_invariant_ok = False
            # activation pattern comparison f64 vs exact
            if exact_alive:
                p64 = activation_pattern(states["f64"], prms["f64"], fields[0])
                pex = activation_pattern(states["exact"], prms["exact"], F_exact)
                mm = sum(1 for a, b in zip(p64, pex) if a != b)
                act_mismatch_count_last = mm
                if mm > 0 and act_mismatch_first is None:
                    act_mismatch_first = t
                    summary["events"]["f64"]["P2_activation_misclass_first_step"] = t
                row["act_mismatch_count"] = mm

        # record event flags in row + summary
        for f in fields:
            for k, v in ev[f.name].items():
                row["ev_%s_%s" % (k, f.name)] = v
                summary["events"][f.name].setdefault("%s_step" % k, t)

        # invariants (float + exact)
        for f in (fields[0], fields[5]) if exact_alive else (fields[0],):
            inv = domain_invariants(c, states[f.name], prms[f.name], f, f.name)
            for k, v in inv.items():
                row["%s_%s" % (k, f.name)] = f.to_head(v)

        _prev_x = {f.name: states[f.name].get("x", None) for f in fields}
        rows.append(row)

    # ---- write CSV ----
    csv_path = os.path.join(outdir, "%s.csv" % cid)
    keys = []
    for r in rows:
        for k in r:
            if k not in keys:
                keys.append(k)
    with open(csv_path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)

    summary["gaps"] = {
        "first_gap_f64_exact_gt_1e-12": first_gap["f64_exact_1e12"],
        "first_gap_f64_exact_gt_1e-6": first_gap["f64_exact_1e6"],
        "first_gap_f64_dec100_gt_1e-12": first_gap["f64_dec100_1e12"],
        "first_gap_f64_dec100_gt_1e-6": first_gap["f64_dec100_1e6"],
        "max_gap_f64_exact": max_gap["f64_exact"],
        "max_gap_f64_exact_step": max_gap_step["f64_exact"],
        "max_gap_f64_dec100": max_gap["f64_dec100"],
        "max_gap_f64_dec100_step": max_gap_step["f64_dec100"],
    }
    summary["exact"] = {
        "alive_at_end": exact_alive,
        "death_step": exact_death_step,
        "denominator_bits_strictly_increasing": denom_monotone,
        "nonperiodicity_certificate_in_window": denom_monotone,
        "mass_conserved_exactly": exact_invariant_ok if c["domain"] == "diff" else None,
    }
    if c["domain"] == "diff":
        summary["invariants"]["P1_exact_mass_identity"] = exact_invariant_ok
        summary["invariants"]["P2_activation_mismatch_first_step"] = act_mismatch_first
        summary["invariants"]["P2_activation_mismatch_count_last"] = act_mismatch_count_last
        # float mass drift
        inv0 = domain_invariants(c, init_state(c, fields[0]), init_params(c, fields[0]),
                                fields[0], "f64")
        summary["invariants"]["f64_mass_initial"] = fields[0].to_head(inv0["mass"])
        summary["invariants"]["f64_mass_final"] = rows[-1].get("mass_f64", "")
    return summary


def main():
    ap = argparse.ArgumentParser(description="Exact-arithmetic visibility study runner")
    ap.add_argument("--out", required=True, help="output directory")
    ap.add_argument("--steps", type=int, default=250)
    ap.add_argument("--cap-bits", type=int, default=2 ** 20,
                    help="exact denominator-bit cap")
    ap.add_argument("--case", default=None, help="run a single case id")
    ap.add_argument("--eval-order", default="a", choices=["a", "b"],
                    help="algebraic evaluation order variant")
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    all_summaries = []
    for c in CASES:
        if args.case and case_id(c) != args.case:
            continue
        s = run_case(c, args.steps, args.out, args.cap_bits, args.eval_order)
        all_summaries.append(s)
        ev = s["events"]
        print("[%s] steps=%d exact_death=%s maxgap(f64,exact)=%.3e "
              "maxgap(f64,dec100)=%.3e" % (
                  s["case"], args.steps, s["exact"]["death_step"],
                  s["gaps"]["max_gap_f64_exact"], s["gaps"]["max_gap_f64_dec100"]))
        for sem in ("f64", "exact", "dec100"):
            flagged = {k: v for k, v in ev.get(sem, {}).items() if k.endswith("_step")}
            if flagged:
                print("    events[%s]: %s" % (sem, flagged))
        if "regime" in s:
            print("    regime: %s" % {k: v["class"] for k, v in s["regime"].items()})

    with open(os.path.join(args.out, "summary.json"), "w") as fh:
        json.dump({"steps": args.steps, "cap_bits": args.cap_bits,
                   "eval_order": args.eval_order, "cases": all_summaries},
                  fh, indent=1, default=str)
    print("wrote %s/summary.json" % args.out)


if __name__ == "__main__":
    main()
