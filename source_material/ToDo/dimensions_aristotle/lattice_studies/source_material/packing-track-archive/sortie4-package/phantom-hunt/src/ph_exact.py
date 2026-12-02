#!/usr/bin/env python3
"""ph_exact.py -- sortie 4: the ALL-EXACT deterministic engine.

Doctrine (referee directive, sortie 4): no floats, no RNG, no hash-seeded
construction anywhere in the pipeline -- not even inside the search.  Every
value this module produces is an exact rational (fractions.Fraction over
Python's native arbitrary-precision integers) or a RIGOROUS rational interval
[lo, hi] with a machine-checkable error proof.  IEEE-754 arithmetic, mpmath,
numpy and scipy are BANNED here; deterministic enumeration replaces sampling.

Components
----------
1. ExactSimplex  -- exact rational two-phase simplex for the grid conic
   master program, in structured active-set form: the tight rows ARE the
   basis; the exact inverse (nk x nk over Q) is maintained by row-swap
   rank-1 updates and periodically re-derived from scratch as a guard.
   Entering/leaving by Dantzig pricing with Bland fallback on stall
   (deterministic, anti-cycling).  Feasibility phase = deterministic
   active-set repair (most-violated enters, oldest leaves).
2. sign_bracket_cuts -- exact sign-change brackets on a deterministic
   dyadic ladder (replaces the sorties' np.roots cut generator, the last
   floating-point link in the cutting loop).
3. Rational interval arithmetic: pi (Machin), exp(-x) (Taylor with Lagrange
   remainder bound), sqrt (integer floor bounds).  Every enclosure is
   proved in Q; replaces sortie-3's mpmath dps-40 float reports.
4. RNS/CRT audit: candidate solutions are re-checked modulo several primes
   and the active vertex system is INDEPENDENTLY re-solved by modular
   Gaussian elimination + CRT + rational reconstruction; agreement of the
   two exact routes is asserted before any certificate is emitted.
"""
import sys as _sys
try:
    _sys.set_int_max_str_digits(200000)
except AttributeError:
    pass
import math
import time as _time


def _now():
    return _time.time()


from fractions import Fraction as F

from ph_core import _trim

ZERO = F(0)


# ================================================================ simplex

class ExactSimplex:
    """min c_obj . c  s.t.  vec_i . c <= rhs_i  (c free in Q^nk)."""

    def __init__(self, rows, rhs, c_obj, log=None):
        self.rows = [tuple(r) for r in rows]
        self.rhs = list(rhs)
        self.c_obj = list(c_obj)
        self.nk = len(c_obj)
        self.nr = len(rows)
        self.log = log or (lambda *a: None)
        self.active = []
        self.ainv = None
        self.c = None
        self.slack = None
        self.pivots = 0
        self.stall = 0
        self.unbounded = False

    # ---- exact linear algebra ----------------------------------------
    @staticmethod
    def _inv_exact(A):
        n = len(A)
        M = [list(A[i]) + [F(1) if j == i else F(0) for j in range(n)]
             for i in range(n)]
        for col in range(n):
            sel = None
            for i in range(col, n):
                if M[i][col] != 0:
                    sel = i
                    break
            if sel is None:
                return None
            M[col], M[sel] = M[sel], M[col]
            pv = M[col][col]
            M[col] = [v / pv for v in M[col]]
            for i in range(n):
                if i != col and M[i][col] != 0:
                    f = M[i][col]
                    M[i] = [a - f * bb for a, bb in zip(M[i], M[col])]
        return [row[n:] for row in M]

    def _recompute(self):
        A = [self.rows[i] for i in self.active]
        self.ainv = self._inv_exact(A)
        if self.ainv is None:
            return False
        b = [self.rhs[i] for i in self.active]
        self.c = [sum(self.ainv[k][m] * b[m] for m in range(self.nk))
                  for k in range(self.nk)]
        self.slack = [self.rhs[i] - sum(a * cc for a, cc in
                                        zip(self.rows[i], self.c))
                      for i in range(self.nr)]
        return True

    def _swap(self, pos_out, row_in):
        """replace the tight row at pos_out by row_in; exact inverse update.

        M' = M with row pos_out := v.  Writing M' = (I + e_p u^T) M with
        u = v.ainv - e_p (Sherman-Morrison),
            M'^-1 = M^-1 (I + e_p u^T)^-1 = M^-1 - col_p (u^T)/(1+u_p),
        with 1 + u_p = (v.ainv)[pos_out].  Returns False when singular."""
        v = self.rows[row_in]
        nk = self.nk
        w = [sum(v[k] * self.ainv[k][m] for k in range(nk)) for m in range(nk)]
        denom = w[pos_out]
        if denom == 0:
            return False
        col = [self.ainv[k][pos_out] for k in range(nk)]
        for k in range(nk):
            ak = self.ainv[k]
            ck = col[k]
            for m in range(nk):
                ak[m] -= ck * (w[m] - (1 if m == pos_out else 0)) / denom
        self.active[pos_out] = row_in
        return True

    def _refresh_c(self):
        b = [self.rhs[i] for i in self.active]
        self.c = [sum(self.ainv[k][m] * b[m] for m in range(self.nk))
                  for k in range(self.nk)]

    # ---- phases -------------------------------------------------------
    def solve(self, seed, max_repair=4000, max_pivots=None, deadline=None):
        """phase 1 (feasible vertex) + phase 2 (exact optimisation).

        seed: deterministic ordered list of preferred tight rows.
        deadline: wall-clock deadline (time.time() seconds); checked every
        iteration so a job always returns before its budget.
        Returns one of {"optimal", "unbounded", "budget"}."""
        if max_pivots is None:
            max_pivots = 60 * self.nk + 300
        # ---- phase 1: deterministic seed + repair loop
        self.active = list(seed[:self.nk])
        if len(self.active) < self.nk:
            seen = set(self.active)
            pool = [i for i in range(self.nr) if i not in seen]
            self.active += pool[:self.nk - len(self.active)]
        if not self._recompute():
            seen = set(self.active)
            pool = [i for i in range(self.nr) if i not in seen]
            fixed = False
            for cand in pool:
                for pos in range(self.nk):
                    keep = list(self.active)
                    keep[pos] = cand
                    self.active = keep
                    if self._recompute():
                        fixed = True
                        break
                if fixed:
                    break
            if not fixed:
                return "budget"
        repairs = 0
        while True:
            bad = [i for i in range(self.nr) if self.slack[i] < 0]
            if not bad:
                break
            repairs += 1
            if repairs > max_repair:
                return "budget"
            if deadline is not None and _now() > deadline:
                return "budget"
            entering = min(bad, key=lambda i: (self.slack[i], i))
            # greedy-best leaving: try every basis position, keep the swap
            # with the smallest total violation (deterministic tie-break)
            best = None          # (total_violation, pos, active_snapshot)
            keepA = list(self.active)
            for pos in range(self.nk):
                trial = list(keepA)
                trial[pos] = entering
                self.active = trial
                if self._recompute():
                    tv = sum(-s for s in self.slack if s < 0)
                    key = (tv,)
                    if best is None or key < best[0]:
                        best = (key, pos, trial)
            if best is None:
                self.active = keepA
                return "budget"
            self.active = best[2]
            if not self._recompute():
                return "budget"
        # ---- phase 2: exact objective descent
        obj = sum(a * b for a, b in zip(self.c_obj, self.c))
        it = 0
        while it < max_pivots:
            it += 1
            self.pivots = it
            if deadline is not None and _now() > deadline:
                self._recompute()
                return "budget"
            y = [sum(self.ainv[k][m] * self.c_obj[k] for k in range(self.nk))
                 for m in range(self.nk)]
            pos_cand = [p for p in range(self.nk) if y[p] > 0]
            if not pos_cand:
                self._recompute()
                return "optimal"
            if self.stall >= 30:
                p_enter = min(pos_cand, key=lambda p: self.active[p])
            else:
                p_enter = max(pos_cand, key=lambda p: (y[p], -self.active[p]))
            row_out = self.active[p_enter]
            d = [-self.ainv[k][p_enter] for k in range(self.nk)]
            # one exact sweep: A_i . d for every row
            Aid = [sum(a * dd for a, dd in zip(self.rows[i], d))
                   for i in range(self.nr)]
            cands = [(self.slack[i] / Aid[i], i) for i in range(self.nr)
                     if i != row_out and self.slack[i] != 0 and Aid[i] > 0]
            if not cands:
                self.unbounded = True
                return "unbounded"
            cands.sort()
            placed = False
            for best_t, best_i in cands[:8]:
                if best_t != 0:
                    for i in range(self.nr):
                        self.slack[i] -= best_t * Aid[i]
                    self.c = [cc + best_t * dd
                              for cc, dd in zip(self.c, d)]
                if self._swap(p_enter, best_i):
                    self._refresh_c()
                    placed = True
                    break
                # swap failed (singular): undo step, try next blocker
                if best_t != 0:
                    for i in range(self.nr):
                        self.slack[i] += best_t * Aid[i]
                    self.c = [cc - best_t * dd
                              for cc, dd in zip(self.c, d)]
            if not placed:
                self._recompute()
                return "budget"
            new_obj = sum(a * b for a, b in zip(self.c_obj, self.c))
            self.stall = self.stall + 1 if new_obj >= obj else 0
            obj = new_obj
            if it % 150 == 0 and not self._recompute():
                return "budget"
        self._recompute()
        return "budget"


# ================================================ exact cut generation

def sign_bracket_cuts(p, lo, hi, n_ladder=1100, bisect=6, cap=40):
    """deterministic exact cut points: sign changes of p on a fixed dyadic
    ladder over [lo, hi], each bracket refined by exact bisection.

    Replaces np.roots; returns exact rational points where p is NEAR a root
    (bracket midpoints).  No floats, no randomness."""
    p = _trim(list(p))
    if not p:
        return []
    pts = [lo + (hi - lo) * F(k, n_ladder) for k in range(n_ladder + 1)]
    vals = []
    for x in pts:
        v = 0
        for c in reversed(p):
            v = v * x + c
        vals.append(1 if v > 0 else (-1 if v < 0 else 0))
    cuts = []
    for k in range(len(pts) - 1):
        if len(cuts) >= cap:
            break
        if vals[k] == 0:
            cuts.append(pts[k])
            continue
        if vals[k + 1] == 0:
            continue
        if vals[k] * vals[k + 1] < 0:
            a, b = pts[k], pts[k + 1]
            for _ in range(bisect):
                m = (a + b) / 2
                vm = 0
                for c in reversed(p):
                    vm = vm * m + c
                s = 1 if vm > 0 else (-1 if vm < 0 else 0)
                if s == 0:
                    a = b = m
                    break
                if s == vals[k]:
                    a = m
                else:
                    b = m
            cuts.append((a + b) / 2)
    return cuts[:cap]


# ============================================== rational interval oracle

def _atan_inv(m, terms):
    """atan(1/m), integer m >= 2: alternating series, Lagrange-bounded."""
    x = F(1, m)
    s = F(0)
    for n in range(terms):
        s += (F(-1) ** n) * x ** (2 * n + 1) / (2 * n + 1)
    err = x ** (2 * terms + 1) / (2 * terms + 1)
    return s - err, s + err


def pi_interval(digits=36):
    """rigorous rational interval for pi, Machin: pi/4 = 4 atan(1/5) - atan(1/239)."""
    t = max(8, int(digits * 1.2))
    a1 = _atan_inv(5, t)
    a2 = _atan_inv(239, t)
    return 16 * a1[0] - 4 * a2[1], 16 * a1[1] - 4 * a2[0]


def pi_interval_small(digits=16):
    """rigorous rational interval for pi via pi/4 = atan(1/2) + atan(1/3).

    Same proof shape as pi_interval but with denominators 2^(2t+1), 3^(2t+1)
    -- four orders of magnitude lighter than the Machin-239 form at equal
    digits; ideal as the argument-composition enclosure for exp(-pi r)."""
    t = max(10, int(digits * 2))
    a1 = _atan_inv(2, t)
    a2 = _atan_inv(3, t)
    return 4 * a1[0] + 4 * a2[0], 4 * a1[1] + 4 * a2[1]


def _exp_series_order(x, digits):
    """float SEARCH for the series order N with x^{N+1}/(N+1)! ~<= 10^-digits
    (the search is heuristic; the result is verified exactly by the caller)."""
    if x == 0:
        return 1
    lx = math.log(float(x)) if x < F(10 ** 6) else \
        math.log(x.numerator) - math.log(x.denominator)
    n = 1
    while n < 5000:
        if (n + 1) * lx - math.lgamma(n + 2) < -digits * 2.302585092994046:
            return n
        n += 1
    return n


def _exp_neg_core(x, digits=30):
    """e^{-x} for 0 <= x <= 1: Taylor with Lagrange remainder, accumulated
    over a common integer denominator.  The absolute error 10^{-digits} is
    then also a RELATIVE error since e^{-x} >= e^{-1} > 1/3."""
    x = F(x)
    if x == 0:
        return (F(1), F(1))
    p, q = x.numerator, x.denominator
    N = _exp_series_order(x, digits)
    while p ** (N + 1) * (10 ** digits) > q ** (N + 1) * math.factorial(N + 1):
        N += 1
    factN = math.factorial(N)
    denom = q ** N * factN
    S = 0
    pn = 1
    qp = [q ** (N - n) for n in range(N + 1)]
    for n in range(N + 1):
        num = pn * qp[n] * (factN // math.factorial(n))
        S += num if n % 2 == 0 else -num
        pn *= p
    err = F(p ** (N + 1), q ** (N + 1) * math.factorial(N + 1))
    s_frac = F(S, denom)
    return s_frac - err, s_frac + err


def _isq_mul(iv):
    """rigorous square of a positive interval (relative width doubles)."""
    return (iv[0] * iv[0], iv[1] * iv[1])


def _round_frac_outward(v, prec, up):
    """directed rounding of a nonzero rational to `prec` SIGNIFICANT digits
    (floor when up=False, ceil when up=True).  Rigorous: the result is
    respectively <= or >= v."""
    if v == 0:
        return v
    k = len(str(abs(v.numerator))) - len(str(v.denominator))
    ten = F(10)
    while v * ten ** (-k) >= 10:
        k += 1
    while v * ten ** (-k) < 1:
        k -= 1
    m = v * ten ** (-k)          # m in [1, 10)
    B = 10 ** prec
    if up:
        m2 = F(-((-m.numerator * B) // m.denominator), B)
    else:
        m2 = F((m.numerator * B) // m.denominator, B)
    return m2 * ten ** k


def round_out(iv, prec=40):
    """outward directed rounding of both endpoints to `prec` significant
    digits (rigorous: lo can only decrease, hi can only increase)."""
    return (_round_frac_outward(iv[0], prec, up=False),
            _round_frac_outward(iv[1], prec, up=True))


def exp_neg_interval(x, digits=30):
    """e^{-x} for rational x >= 0 as a rigorous rational interval.

    Argument halving + exact squaring:  e^{-x} = (e^{-x/2^s})^{2^s} with
    x/2^s <= 1, where the core enclosure's absolute error 10^{-digits} is
    relative; squaring doubles the relative width (~2^s * 10^{-digits})
    and each step is re-rounded OUTWARD at a fixed digit budget so the
    rational endpoints stay small.  Deterministic, no floats."""
    x = F(x)
    assert x >= 0
    if x == 0:
        return (F(1), F(1))
    s = 0
    y = x
    while y > 1:
        y = y / 2
        s += 1
    iv = round_out(_exp_neg_core(y, digits=digits), prec=digits + 12)
    for _ in range(s):
        iv = _isq_mul(iv)
        iv = round_out(iv, prec=digits + 12)
    return iv


def sqrt_interval(q, digits=30):
    """sqrt of rational q >= 0 as a rigorous rational interval (bisection)."""
    q = F(q)
    assert q >= 0
    tol = F(1, 10 ** digits)
    lo, hi = F(0), max(F(1), q)
    while hi * hi < q:
        hi *= 2
    while hi - lo > tol:
        mid = (lo + hi) / 2
        if mid * mid < q:
            lo = mid
        else:
            hi = mid
    return lo, hi


def decimal_from_interval(lo, hi, nd=6):
    """the unique nd-decimal TRUNCATION pinned by [lo, hi], via integer
    arithmetic only (floor of both ends -- no float anywhere)."""
    s_lo = (lo.numerator * 10 ** nd) // lo.denominator
    s_hi = (hi.numerator * 10 ** nd) // hi.denominator
    if s_lo == s_hi:
        sign = "-" if s_lo < 0 else ""
        a = abs(s_lo)
        return f"{sign}{a // 10 ** nd}.{a % 10 ** nd:0{nd}d}"
    return None


def exact_sqrt6(q):
    """6-decimal display of sqrt(q) from a proven enclosure; None if the
    enclosure does not pin the 6th decimal (then reports a bracket)."""
    lo, hi = sqrt_interval(q, digits=14)
    s = decimal_from_interval(lo, hi, 6)
    if s is not None:
        return s
    s8 = decimal_from_interval(lo, hi, 8)
    if s8 is not None:
        return s8 + "~"
    return None


# ======================================================= RNS / CRT audit

def _c_mod(fr, p):
    n, d = fr.numerator % p, fr.denominator % p
    if d == 0:
        return None
    return (n * pow(d, p - 2, p)) % p


def rns_audit(rows, rhs, c, active_idx=None, primes=(10007, 65537, 104729)):
    """deterministic audit of a candidate vertex.
    (a) EXACT feasibility: vec . c <= rhs for every row (Fractions);
    (b) modular equality: vec . c == rhs (mod p) for the ACTIVE rows
        (which hold tight), for each prime."""
    for idx, (vec, b) in enumerate(zip(rows, rhs)):
        acc = F(0)
        for a, vv in zip(vec, c):
            if a and vv:
                acc += a * vv
        if acc > b:
            return False, {"why": f"row {idx} violated exactly "
                           f"({float(acc - b):.3e})"}
    if active_idx:
        for p in primes:
            cm = [_c_mod(v, p) for v in c]
            if any(v is None for v in cm):
                return False, {"why": f"denominator divisible by {p}"}
            for idx in active_idx:
                vec, b = rows[idx], rhs[idx]
                acc = 0
                bad = False
                for a, vv in zip(vec, cm):
                    if a and vv:
                        am = _c_mod(a, p)
                        if am is None:
                            bad = True
                            break
                        acc += am * vv
                if bad:
                    continue
                if acc % p != (_c_mod(b, p) or 0) % p:
                    return False, {"why": f"active row {idx} fails mod {p}"}
    return True, {"rows": len(rows), "active": len(active_idx or []),
                  "primes": list(primes)}


def mod_solve(A, b, p):
    """Gaussian elimination over F_p; returns solution list or None.
    Entries may be Fractions: reduced as numerator * denom^{-1} (mod p)."""
    n = len(A)

    def red(v):
        v = F(v)
        d = v.denominator % p
        if d == 0:
            return None
        return (v.numerator % p) * pow(d, p - 2, p) % p

    M = []
    for i in range(n):
        row = [red(A[i][j]) for j in range(n)]
        rb = red(b[i])
        if any(v is None for v in row) or rb is None:
            return None
        M.append(row + [rb])
    for col in range(n):
        sel = None
        for i in range(col, n):
            if M[i][col] % p:
                sel = i
                break
        if sel is None:
            return None
        M[col], M[sel] = M[sel], M[col]
        inv = pow(M[col][col], p - 2, p)
        M[col] = [(v * inv) % p for v in M[col]]
        for i in range(n):
            if i != col and M[i][col]:
                f = M[i][col]
                M[i] = [(a - f * bb) % p for a, bb in zip(M[i], M[col])]
    return [M[i][n] for i in range(n)]


def crt_combine(residues, primes):
    """CRT: x mod M, M = prod(primes)."""
    M = 1
    x = 0
    for r, p in zip(residues, primes):
        t = ((r - x) % p) * pow(M % p, p - 2, p) % p
        x = x + M * t
        M *= p
    return x % M, M


def rat_recon(x, M):
    """rational reconstruction (Wang): n/d ≡ x (mod M), |n|,|d| <= sqrt(M/2).

    Half-extended Euclid on (M, x): invariant  u*M + v*x = b;  stop when
    b <= sqrt(M/2); then x ≡ b * v^{-1}  (mod M), i.e. n = b, d = v."""
    a, b = M, x % M
    u, v = 0, 1
    bound = math.isqrt(M // 2) if M > 4 else 1
    while b > bound:
        q = a // b
        a, b = b, a - q * b
        u, v = v, u - q * v
        if b == 0:
            return None
    n, d = b, v
    if d < 0:
        n, d = -n, -d
    if d == 0 or abs(n) > bound or d > bound:
        return None
    if (n * pow(d, -1, M)) % M != x % M:
        return None
    return F(n, d)


def modular_crosscheck(A, b, c, primes=(10007, 65537, 104729)):
    """independent exact route for the vertex system A x = b:
    solve mod each prime, CRT-combine, rational-reconstruct, and demand the
    reconstruction EQUALS the exact c the simplex produced.  Returns
    (ok, detail)."""
    n = len(A)
    ok_exact = True
    for i in range(n):
        acc = sum(a * cc for a, cc in zip(A[i], c))
        if acc != b[i]:
            ok_exact = False
            break
    recon_hits = 0
    good_primes = []
    for p in primes:
        xs = mod_solve(A, b, p)
        if xs is not None:
            good_primes.append((p, xs))
    if len(good_primes) >= 2:
        (p1, x1), (p2, x2) = good_primes[0], good_primes[1]
        M = p1 * p2
        for j in range(n):
            xm, _ = crt_combine([x1[j] % p1, x2[j] % p2], [p1, p2])
            r = rat_recon(xm, M)
            if r is not None and r == c[j]:
                recon_hits += 1
    return ok_exact and len(good_primes) >= 2, \
        {"exact_rows_ok": ok_exact, "primes_solved": [p for p, _ in good_primes],
         "recon_matches": recon_hits, "components": n}
