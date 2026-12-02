#!/usr/bin/env python3
"""ph_isolate.py -- exact real-root isolation by Vincent's method (sortie 6).

Topological root isolation: Descartes' rule of signs on Mobius-transformed
polynomials, recursively composed.  No grids, no dyadic ladders, no floats:
every real root is pinned inside an ISOLATING INTERVAL with exact rational
endpoints, disjoint from every other root's interval.

This module replaces the sortie-4 dyadic sign-bracket ladder
(`ph_exact.sign_bracket_cuts`), whose fixed resolution could not see tightly
clustered dual root pairs (< 0.1 apart) -- the exact failure mode recorded as
the sortie-4 walls "d8 m13: W has 2 distinct roots" and "d23 m15: G-side 2
distinct roots".  Isolation intervals are complete: no root can hide between
two ladder rungs, because the (0,oo) half-line is split topologically, not
sampled.

Method (Vincent--Collins--Akritas, continued-fraction form):
  invariant: p square-free; the positive roots of the current integer
  polynomial correspond, under the Mobius map M(t) = (a t + b)/(c t + d),
  to the original roots inside M((0, oo)).
  - Descartes variations V of p:  V = 0 -> no roots;  V = 1 -> the single
    root is isolated in the whole current image M((0,oo));
  - V >= 2 -> split (0,oo) topologically at t = 1:
        (0,oo) = (0,1) u (1,oo),
    via the Mobius substitutions
        t -> t + 1          (right branch, image (1,oo))
        t -> t/(t + 1)      (left branch,  image (0,1))
    composed into M.  An integer root-lower-bound (Cauchy bound on the
    reversed polynomial) jumps the descent past root-free stretches.
Termination for square-free p is Vincent's theorem (1836).

Every operation is integer or rational arithmetic.  No floats, no RNG,
no hashing.
"""
import sys as _sys
try:
    _sys.set_int_max_str_digits(200000)
except AttributeError:
    pass
from fractions import Fraction as F
from math import gcd

_sys.setrecursionlimit(20000)

from ph_core import _trim, pdivmod, psqfree


# ---------------------------------------------------------------- int polys

def to_int_poly(p):
    """Fraction coeff list -> primitive integer coeff list (same signs)."""
    p = _trim(list(p))
    if not p:
        return []
    L = 1
    for c in p:
        L = L * c.denominator // gcd(L, c.denominator)
    ints = [c.numerator * (L // c.denominator) for c in p]
    g = 0
    for a in ints:
        g = gcd(g, a)
    if g > 1:
        ints = [a // g for a in ints]
    return ints


def ieval(p, x):
    """Horner at integer x (exact int)."""
    v = 0
    for c in reversed(p):
        v = v * x + c
    return v


def ivariations(p):
    """Descartes sign variations (positive-root bound, zeros ignored)."""
    v = 0
    last = 0
    for c in p:
        s = (c > 0) - (c < 0)
        if s == 0:
            continue
        if last and s != last:
            v += 1
        last = s
    return v


def itaylor_shift(p, c):
    """p(t + c) for integer c, integer coeffs (binomial Horner, O(n^2))."""
    p = list(p)
    n = len(p) - 1
    if n <= 0 or c == 0:
        return p
    # ascending Horner shift: for each power, accumulate downward
    for i in range(n):
        for j in range(n - 1, i - 1, -1):
            p[j] += c * p[j + 1]
    return p


def imul(p, q):
    if not p or not q:
        return []
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                if b:
                    out[i + j] += a * b
    return out


def ipderiv(p):
    return _trim_i([i * p[i] for i in range(1, len(p))])


def _trim_i(p):
    q = list(p)
    while q and q[-1] == 0:
        q.pop()
    return q


def mobius_apply(p, M):
    """(c t + d)^n * p((a t + b)/(c t + d)) as an integer polynomial.

    M = (a, b, c, d) integers; all coefficients stay integers exactly."""
    a, b, c, d = M
    p = _trim_i(list(p))
    n = len(p) - 1
    if n < 0:
        return []
    # power tables: A[i] = (a t + b)^i, C[i] = (c t + d)^i
    A = [[1]]
    Cc = [[1]]
    linA = [b, a]
    linC = [d, c]
    for i in range(1, n + 1):
        A.append(imul(A[-1], linA))
        Cc.append(imul(Cc[-1], linC))
    out = [0] * (n + 1)
    for i, coef in enumerate(p):
        if coef == 0:
            continue
        term = imul(A[i], Cc[n - i])
        for k, v in enumerate(term):
            out[k] += coef * v
    return _trim_i(out)


def mobius_compose(M, S):
    """M after S:  t -> M(S(t));  matrices as (a, b, c, d) rows."""
    a, b, c, d = M
    s, u, v, w = S
    return (a * s + b * v, a * u + b * w, c * s + d * v, c * u + d * w)


def mobius_point(M, x):
    """M(x) as an exact Fraction (x rational >= 0)."""
    a, b, c, d = M
    num = F(a) * x + F(b)
    den = F(c) * x + F(d)
    if den == 0:
        return None
    return num / den


def mobius_image(M):
    """image of (0, oo) under M, as an open interval (lo, hi) of the original
    line; endpoints exact Fractions, hi None means +oo.  Returns (lo, hi)."""
    a, b, c, d = M
    lo = None if (c == 0 and d == 0) else (F(b) / F(d) if d != 0 else None)
    hi = None if c == 0 else F(a) / F(c)
    if d == 0:
        lo = None            # M(0) = b/0 -> infinity (comes in as the low end)
        lo, hi = hi, None
    if lo is not None and hi is not None and lo > hi:
        lo, hi = hi, lo
    return lo, hi


# ------------------------------------------------------------- the recursion

def _lower_bound_int(p):
    """integer B >= 1 with NO positive root in (0, B], or 0 if p has no
    positive-root-free stretch (i.e. B = 1 fallback).  Cauchy bound on the
    reversed polynomial: every positive root rho of p satisfies
        rho >= |p0| / (|p0| + max_{j>=1} |p_j|)  >  B = floor(...).
    """
    p = _trim_i(p)
    if len(p) < 2 or p[0] == 0:
        return 1
    m = max(abs(a) for a in p[1:])
    L = F(abs(p[0]), abs(p[0]) + m)
    B = L.numerator // L.denominator          # floor
    return max(1, B)


def _intify_M(M):
    """scale a rational Mobius tuple to integer entries (same function)."""
    L = 1
    for v in M:
        L = L * v.denominator // gcd(L, v.denominator)
    return tuple(int(v * L) for v in M)


def _image_width(img):
    lo, hi = img
    if lo is None or hi is None:
        return None
    return hi - lo


def _vas(p, M, out, depth, tight=F(1, 2 ** 20)):
    """core recursion; appends isolating intervals (lo, hi) to out.

    Every emitted interval is TIGHTENED to width <= `tight` (exact rational
    bisection in the current coordinates: each unit split halves the current
    (0,oo) and the Mobius composition tracks the original-line image), so
    intervals from different deflation stages are mutually disjoint whenever
    the roots themselves are further apart than ~2*tight."""
    while True:
        p = _trim_i(p)
        if not p:
            return
        V = ivariations(p)
        if V == 0:
            return
        if V == 1:
            img = mobius_image(M)
            w = _image_width(img)
            steps = 0
            while (w is None or w > tight) and steps < 64:
                # one topological split in CURRENT coordinates; the single
                # root lives on exactly one side (p square-free)
                if ieval(p, 1) == 0:
                    ex = mobius_point(M, F(1))
                    out.append((ex, ex))
                    p = _int_div_lin(p, 1)
                    break
                pR = itaylor_shift(p, 1)
                pL = mobius_apply(p, (1, 0, 1, 1))
                vR, vL = ivariations(pR), ivariations(pL)
                if vR >= 1:
                    p, M = pR, mobius_compose(M, (1, 1, 0, 1))
                elif vL >= 1:
                    p, M = pL, mobius_compose(M, (1, 0, 1, 1))
                else:
                    raise RuntimeError("VAS: root lost during tightening")
                img = mobius_image(M)
                w = _image_width(img)
                steps += 1
            else:
                out.append(img)
                return
            # if we broke out via an exact root, the root was emitted; done
            # with this branch -- but the deflated polynomial may still have
            # no further positive roots (it had exactly one)
            p = _trim_i(p)
            if ivariations(p) == 0:
                return
            continue
        if depth > 4000:
            raise RuntimeError("VAS depth runaway")
        # exact root at t = 1 of the current coordinate?
        if ieval(p, 1) == 0:
            q = _int_div_lin(p, 1)
            ex = mobius_point(M, F(1))
            out.append((ex, ex))
            p = q
            continue
        B = _lower_bound_int(p)
        if B > 1:
            p = itaylor_shift(p, B)
            M = mobius_compose(M, (1, B, 0, 1))
            continue
        # unit split: (0,oo) = (0,1) u (1,oo).  The LEFT branch recurses
        # (depth bounded by the continued-fraction length of the root); the
        # RIGHT branch is handled ITERATIVELY by the enclosing while-loop,
        # so long unit marches towards far-away roots cost no stack depth.
        pL = mobius_apply(p, (1, 0, 1, 1))
        _vas(pL, mobius_compose(M, (1, 0, 1, 1)), out, depth + 1, tight)
        p = itaylor_shift(p, 1)
        M = mobius_compose(M, (1, 1, 0, 1))
        depth += 1


def _int_div_lin(p, r):
    """exact division of int poly p by (t - r); asserts exactness."""
    n = len(p) - 1
    q = [0] * n
    acc = 0
    for j in range(n, 0, -1):
        q[j - 1] = p[j] + acc
        acc = q[j - 1] * r
    # now acc should equal -p[0] * ... verify: p(r) == 0
    assert ieval(p, r) == 0, "division by (t - r) not exact"
    return _trim_i(q)


def isolate_positive(p_frac):
    """isolate all positive real roots of the rational polynomial p.

    Returns a sorted list of disjoint isolating intervals (lo, hi): exact
    Fractions with lo < hi (a single root inside), or lo == hi (an exact
    rational root).  Complete: no root is missed (Vincent's theorem)."""
    p = psqfree([F(c) for c in _trim(list(p_frac))])
    pi = to_int_poly(p)
    if not pi or len(pi) == 1:
        return []
    out = []
    _vas(pi, (1, 0, 0, 1), out, 0)
    norm = []
    for lo, hi in out:
        if lo is None:
            lo = F(0)
        norm.append((lo, hi))
    norm.sort(key=lambda t: (t[0], t[1] is None, t[1] if t[1] is not None else 0))
    return norm


def isolate(p_frac, lo=None, hi=None):
    """isolate real roots of p in [lo, hi] (hi None => +oo).

    Endpoint roots are reported as exact (a == b) intervals.  Intervals may
    extend past hi only when hi is None (the last interval can be unbounded).
    """
    lo = F(lo) if lo is not None else F(0)
    p = [F(c) for c in _trim(list(p_frac))]
    # peel off exact endpoint roots so the open-interval machinery is clean
    endpoint_roots = []
    for x in (lo, hi):
        if x is None:
            continue
        while True:
            v = 0
            for c in reversed(p):
                v = v * x + c
            if v != 0:
                break
            endpoint_roots.append(x)
            p, r = pdivmod(p, [F(-x), F(1)])
            assert not _trim(r), "endpoint root division failed"
            p = _trim(p)
            if len(p) <= 1:
                break
    if len(p) <= 1:
        res = [(x, x) for x in sorted(set(endpoint_roots))]
        return res
    # map [lo, oo) or [lo, hi] onto the positive half-line:
    #   t -> lo + (hi - lo) u/(u + 1)   (u in (0,oo))
    if hi is None:
        M = _intify_M((F(1), lo, F(0), F(1)))
    else:
        hi = F(hi)
        M = _intify_M((hi, lo, F(1), F(1)))
    pi = to_int_poly(psqfree(p))
    out = []
    _vas(pi, M, out, 0)
    ivs = []
    for a, b in out:
        if a is None:
            a = F(0)
        ivs.append((a, b))
    ivs.sort(key=lambda t: (t[0], t[1] is None, t[1] if t[1] is not None else 0))
    res = ivs + [(x, x) for x in sorted(set(endpoint_roots))]
    res.sort(key=lambda t: (t[0], t[1] is None, t[1] if t[1] is not None else 0))
    return res


# ------------------------------------------------------------------ cut API

def vas_cuts(p, lo, hi, n_ladder=None, bisect=None, cap=40):
    """drop-in replacement for ph_exact.sign_bracket_cuts.

    Returns up to `cap` exact rational cut points: one per isolated real
    root of p in [lo, hi] (interval midpoint, or the root itself when
    rational).  Complete: every sign change of p on [lo, hi] produces a cut,
    no matter how tightly roots cluster."""
    lo = F(lo)
    ivs = isolate(p, lo, hi)
    pts = []
    for a, b in ivs:
        if a == b:
            pts.append(a)
        elif b is None:
            pts.append(a + 1)          # deterministic point in the tail
        else:
            pts.append((a + b) / 2)
    pts = sorted(set(pts))
    return pts[:cap]


def twin_report(p, lo, hi, gap):
    """exact audit of tightly clustered distinct roots.

    Returns a list of records (lo1, hi1, lo2, hi2, sep) for every pair of
    CONSECUTIVE isolating intervals in [lo, hi] whose separation is < gap.
    Disjoint intervals are a certificate that the two roots are DISTINCT
    despite the tiny separation -- the sortie-4 dyadic ladder's blind spot."""
    ivs = isolate(p, lo, hi)
    rep = []
    for k in range(len(ivs) - 1):
        a1, b1 = ivs[k]
        a2, b2 = ivs[k + 1]
        if b1 is None:
            continue
        sep = a2 - b1
        if sep < gap:
            rep.append({"i1": (a1, b1), "i2": (a2, b2), "sep": sep})
    return rep
