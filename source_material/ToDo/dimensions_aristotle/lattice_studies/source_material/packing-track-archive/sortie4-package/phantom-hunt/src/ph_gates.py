#!/usr/bin/env python3
"""ph_gates.py -- sortie 4 gates: all-exact, deterministic, float-free.

Gate C'  (Poisson by rigorous rational intervals)
    Replaces sortie-2's mpmath dps-40 float check.  The Poisson summation
    identity  sum_L f = (1/covol) * sum_{L*} fhat  is verified with BOTH
    sides as RIGOROUS rational intervals: pi via Machin (exact remainder
    bounds), exp(-pi r) via monotone composition of exact exp enclosures,
    powers by exact interval arithmetic; infinite theta tails bounded by
    coordinate-counting majorants (deterministic, provable in Q).  No
    IEEE-754 anywhere in the check.

Gate F  (exact rational SOS Gram reconstruction, Markov-Lucas half-line form)
    For R(s) >= 0 on [0, oo) the Markov-Lucas theorem gives
        R(s) = v0^T Q0 v0 + s * v1^T Q1 v1,   Q0, Q1 >= 0,
    with v_i monomial vectors.  We reconstruct EXACT RATIONAL Gram matrices
    (Q0, Q1 in Q) by: (i) exact affine solution of the coefficient system;
    (ii) an exact-simplex search (min-L1 / min-trace objectives) for a PSD
    candidate; (iii) an exact LDL^T with symmetric pivoting proving Q >= 0
    (all pivots >= 0 in Q).  The emitted certificate is independent of the
    Sturm arbiter: expanding v0^T Q0 v0 + s v1^T Q1 v1 over Q IS the proof.
    This is the study's realisation of "exact rational SOS Gram matrix
    reconstruction" and the half-line (Markov-Lucas) sibling of Fejer-Riesz
    spectral factorization -- no SDP, no floats.
"""
import sys as _sys
try:
    _sys.set_int_max_str_digits(200000)
except AttributeError:
    pass
import math
from fractions import Fraction as F

import ph_exact as px
from ph_core import _trim, pdivmod, pmul, pneg

# ---------------------------------------------------- interval arithmetic

def iadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def isub(x, y):
    return (x[0] - y[1], x[1] - y[0])


def imul(x, y):
    v = [x[0] * y[0], x[0] * y[1], x[1] * y[0], x[1] * y[1]]
    return (min(v), max(v))


def iscale(x, c):
    c = F(c)
    if c >= 0:
        return (x[0] * c, x[1] * c)
    return (x[1] * c, x[0] * c)


def idiv(x, y):
    assert y[0] > 0 or y[1] < 0, "division by interval containing 0"
    v = [x[0] / y[0], x[0] / y[1], x[1] / y[0], x[1] / y[1]]
    return (min(v), max(v))


def ipow(x, n):
    out = (F(1), F(1))
    for _ in range(n):
        out = imul(out, x)
    return out


_PI_CHEAP = None


def exp_neg_pi_times(r, pi_iv, digits=30):
    """exp(-pi * r) for rational r >= 0, rigorous: monotone in the argument,
    composed with exact rational exp enclosures.

    The pi enclosure used for the ARGUMENT is a cheap 16-digit one (its
    width ~1e-24 contributes negligibly against the 1e-20 pass threshold);
    this keeps the exp series' integer denominators small.  The precise
    pi interval still enters the polynomial-argument powers."""
    global _PI_CHEAP
    r = F(r)
    if r == 0:
        return (F(1), F(1))
    if _PI_CHEAP is None:
        _PI_CHEAP = px.pi_interval_small(digits=20)
    e_hi = px.exp_neg_interval(_PI_CHEAP[0] * r, digits=digits)[1]
    e_lo = px.exp_neg_interval(_PI_CHEAP[1] * r, digits=digits)[0]
    return (e_lo, e_hi)


# ================================================================ Gate C'

# shell-count majorant: #{lambda : |lambda|^2 <= X} <= (2*sqrt(X/c)+3)^d
#   with c the squared coordinate contraction below (rigorous, loose).
CTAIL = {1: F(4), 2: F(2), 4: F(2), 8: F(2)}
DET_COVOL = {1: F(4), 2: F(12), 4: F(64), 8: F(256)}   # det Gram (covol^2)


def _shell_count_bound(d, X, c):
    Y = F(X) / c
    s = px.sqrt_interval(Y, digits=12)[1]
    n = -((-s.numerator) // s.denominator)      # exact ceiling
    return (2 * n + 3) ** d


_EXP_CACHE = {}


def _exp_neg_pi_cached(r, pi_iv, digits):
    key = (str(r), digits)
    if key not in _EXP_CACHE:
        _EXP_CACHE[key] = exp_neg_pi_times(r, pi_iv, digits=digits)
    return _EXP_CACHE[key]


def theta_all_moments(shells_exact, imax, tau, pi_iv, d, c, digits=30):
    """Rigorous intervals for  sum_lambda |lam|^{2i} e^{-pi tau |lam|^2}
    for ALL i = 0..imax at once (exp enclosures computed once per shell).

    Tail for N > max(shell): with C(N) = (2 sqrt(N/c)+3)^d <= A^d N^{d/2}
    (A = 2/sqrt(c) + 3), the tail of  sum_N C(N) N^i q^N  is bounded by the
    geometric majorant  A^d M^k q^{M+1} / (1 - rho)  with
    rho = q ((M+1)/M)^k, k = d/2 + i, q = q_hi.  One exp call total."""
    total = [(F(0), F(0)) for _ in range(imax + 1)]
    max_a = F(0)
    for a, mult in shells_exact.items():
        a = F(a)
        max_a = max(max_a, a)
        e = _exp_neg_pi_cached(F(tau) * a, pi_iv, digits)
        for i in range(imax + 1):
            term = iscale(ipow((a, a), i) if i else (F(1), F(1)), mult)
            total[i] = iadd(total[i], imul(term, e))
    q_hi = _exp_neg_pi_cached(F(tau), pi_iv, digits)[1]
    if q_hi >= 1:
        for i in range(imax + 1):
            total[i] = iadd(total[i], (F(0), F(10) ** 30))
        return total
    A = F(2) / px.sqrt_interval(F(c), digits=12)[0] + 3   # upper-ish bound
    A = A + F(1, 10 ** 6)                                  # slack for >=
    M = max(max_a + 1, F(16))
    for i in range(imax + 1):
        # k = d/2 + i; use CEILING integer exponent throughout (rigorous,
        # no Fraction**Fraction float leak): for d even k is an integer.
        k_int = (d + 1) // 2 + i
        rho = q_hi * ((M + 1) / M) ** k_int      # exact rational power
        if rho >= 1:
            total[i] = iadd(total[i], (F(0), F(10) ** 30))
            continue
        Mk = ipow((M, M), k_int)                 # M^k_int >= M^{d/2+i}
        qM1 = _exp_neg_pi_cached(F(tau) * (M + 1), pi_iv, digits)[1]
        geom = imul(Mk, (qM1, qM1))
        tail_hi = geom[1] * A ** d / (1 - rho)
        total[i] = iadd(total[i], (F(0), tail_hi))
    return total


def covol_interval(d, digits=30):
    return px.sqrt_interval(DET_COVOL[d], digits=digits)


def gate_cprime(d, cert, lmax_cap=200, digits=30, log=lambda *a: None):
    """Poisson identity for the certified (U, V) pair; both sides rigorous
    rational intervals.  Returns (ok, detail).

        sum_{x in L} f(x)  =  (1/covol) * sum_{y in L*} fhat(y),
        f(x)    = e^{-pi beta |x|^2} U(2 pi beta |x|^2),
        fhat(y) = beta^{-d/2} e^{-pi |y|^2 / beta} V(2 pi |y|^2 / beta).
    """
    import ph_lattices as pl
    name, sh, shd, _ = pl.LATTICES[d]
    beta = cert["beta"]
    U, V = cert["U"], cert["V"]
    # Normalise (U, V) by V(0): the Poisson identity is homogeneous, and the
    # raw exact-rational coefficients carry ~1e160 numerators whose interval
    # widths swamp the cancellations.  After normalisation the coefficients
    # are O(1) rationals and the intervals resolve the identity relatively.
    V0n = cert["V0"]
    U = [c / V0n for c in U]
    V = [c / V0n for c in V]
    pi_iv = px.pi_interval(digits=digits + 6)
    lmax_eff = min(int(75 / (3.1416 * float(beta))) + 40, lmax_cap)
    S = sh(lmax_eff)
    Sd = shd(lmax_eff)
    c = CTAIL[d]

    def poly_side(shells, poly, tau, arg_iv, pref_iv):
        imax = len(poly) - 1
        moms = theta_all_moments(shells, imax, tau, pi_iv, d, c, digits=digits)
        tot = (F(0), F(0))
        for i, u in enumerate(poly):
            if u == 0:
                continue
            coef = iscale(ipow(arg_iv, i), u)
            tot = iadd(tot, imul(coef, moms[i]))
        return imul(tot, pref_iv)

    # f side
    arg_f = iscale(ipow(pi_iv, 1), 2 * beta)            # 2 pi beta
    lhs = poly_side(S, U, beta, arg_f, (F(1), F(1)))
    U0 = U[0] if U and U[0] != 0 else F(0)
    lhs = iadd(lhs, (U0, U0))          # f(0) = U(0)/V0 -- structural 1/V0
    # dual side: tau' = 1/beta, arg = 2 pi / beta, prefactor beta^{-d/2}
    arg_d = iscale(idiv(ipow(pi_iv, 1), (beta, beta)), 2)
    pref = idiv((F(1), F(1)), px.sqrt_interval(F(beta) ** d,
                                               digits=digits + 4))
    rhs = poly_side(Sd, V, F(1) / beta, arg_d, pref)
    rhs = iadd(rhs, imul(pref, iscale((F(1), F(1)), 1)))   # V0/V0 = 1
    rhs = iscale(rhs, 1)  # covol applied below
    cov = covol_interval(d, digits=digits + 4)
    rhs = idiv(rhs, cov)
    diff = isub(lhs, rhs)
    scale = max(F(1), abs(lhs[0]), abs(lhs[1]))
    err_hi = max(abs(diff[0]), abs(diff[1])) / scale
    ok = err_hi <= F(1, 10 ** 15)
    log(f"  [C':{d}] {name}: shells |L|={len(S)} |L*|={len(Sd)} "
        f"(lambda <= {lmax_eff})")
    log(f"      sum_L f   in [{float(lhs[0]):.16e}, {float(lhs[1]):.16e}]")
    log(f"      sum_L* fh in [{float(rhs[0]):.16e}, {float(rhs[1]):.16e}]")
    log(f"      rigorous |diff|/scale <= {float(err_hi):.3e}  "
        f"-> {'PASS' if ok else 'FAIL'}")
    return ok, {"d": d, "err_bound": str(err_hi),
                "shells": [len(S), len(Sd)],
                "lhs": [str(lhs[0]), str(lhs[1])],
                "rhs": [str(rhs[0]), str(rhs[1])]}


# ================================================================= Gate F

def _shift_poly(p, a):
    """coefficients of p(x + a) from p(x), exact (ascending lists)."""
    k = len(p) - 1
    out = [F(0)] * (k + 1)
    binom = [[F(1)]]
    for n in range(1, k + 1):
        binom.append([F(1)] + [binom[-1][i - 1] + binom[-1][i]
                               for i in range(1, n)] + [F(1)])
    apow = [F(1)]
    for _ in range(k):
        apow.append(apow[-1] * a)
    for j in range(k + 1):
        for i in range(j + 1):
            out[i] += p[j] * binom[j][i] * apow[j - i]
    return out


def _affine_solve(eqs, n):
    """exact particular solution + nullspace basis of eqs . x == rhs."""
    M = [list(r) + [b] for r, b in eqs]
    nr = len(M)
    piv = []
    row = 0
    for col in range(n):
        sel = None
        for i in range(row, nr):
            if M[i][col] != 0:
                sel = i
                break
        if sel is None:
            continue
        M[row], M[sel] = M[sel], M[row]
        pv = M[row][col]
        M[row] = [v / pv for v in M[row]]
        for i in range(nr):
            if i != row and M[i][col] != 0:
                f = M[i][col]
                M[i] = [a - f * bb for a, bb in zip(M[i], M[row])]
        piv.append(col)
        row += 1
        if row == nr:
            break
    for i in range(row, nr):
        if all(v == 0 for v in M[i][:n]) and M[i][n] != 0:
            return None
    free = [cc for cc in range(n) if cc not in piv]
    xp = [F(0)] * n
    for i, col in enumerate(piv):
        xp[col] = M[i][n]
    basis = []
    for fc in free:
        v = [F(0)] * n
        v[fc] = F(1)
        for i, col in enumerate(piv):
            v[col] = -M[i][fc]
        basis.append(v)
    return xp, basis


def _ldlt_psd(Q):
    """exact symmetric LDL^T with diagonal pivoting.

    Returns (psd, detail).  psd True iff every pivot >= 0, which PROVES
    Q >= 0 (Q = L D L^T with D >= 0 is a sum of rank-1 terms)."""
    n = len(Q)
    Q = [row[:] for row in Q]
    order = list(range(n))
    pivots = []
    for j in range(n):
        best, bi = None, None
        for i in range(j, n):
            a = abs(Q[i][i])
            if best is None or a > best:
                best, bi = a, i
        if Q[bi][bi] == 0:
            for i in range(j, n):
                for k2 in range(j, n):
                    if Q[i][k2] != 0:
                        return False, {"pivot": F(0),
                                       "why": "nonzero block, zero diagonal"}
            break
        if j != bi:
            Q[j], Q[bi] = Q[bi], Q[j]
            for row in Q:
                row[j], row[bi] = row[bi], row[j]
            order[j], order[bi] = order[bi], order[j]
        dv = Q[j][j]
        pivots.append(dv)
        if dv < 0:
            return False, {"pivot": dv, "why": "negative pivot", "at": j}
        col = [Q[i][j] / dv for i in range(j + 1, n)]
        for i in range(j + 1, n):
            for k2 in range(j + 1, n):
                Q[i][k2] -= col[i - j - 1] * dv * col[k2 - j - 1]
    return True, {"pivots": [str(p) for p in pivots], "order": order}


def markov_lucas_gram(R, log=lambda *a: None):
    """exact rational Gram pair (Q0, Q1) proving R(s) >= 0 on [0, oo)."""
    R = _trim([F(v) for v in R])
    if not R:
        return False, {"why": "zero polynomial"}
    k = len(R) - 1
    n0 = k // 2 + 1
    n1 = (k - 1) // 2 + 1 if k >= 1 else 0
    idx0 = [(i, j) for i in range(n0) for j in range(i, n0)]
    idx1 = [(i, j) for i in range(n1) for j in range(i, n1)]
    nu = len(idx0) + len(idx1)
    if nu == 0:
        return False, {"why": "no gram unknowns"}
    pos0 = {p: t for t, p in enumerate(idx0)}
    pos1 = {p: t for t, p in enumerate(idx1, start=len(idx0))}
    eqs = []
    for j in range(k + 1):
        row = [F(0)] * nu
        for i in range(max(0, j - n0 + 1), min(n0, j // 2 + 1)):
            ip = j - i
            if i <= ip < n0:
                row[pos0[(i, ip)]] += F(1) if i == ip else F(2)
        if j >= 1 and n1:
            for i in range(max(0, j - 1 - n1 + 1), min(n1, (j - 1) // 2 + 1)):
                ip = j - 1 - i
                if i <= ip < n1:
                    row[pos1[(i, ip)]] += F(1) if i == ip else F(2)
        eqs.append((row, R[j]))
    sol = _affine_solve(eqs, nu)
    if sol is None:
        return False, {"why": "gram coefficient system inconsistent"}
    xp, ns = sol
    dim = len(ns)
    log(f"    [F] gram affine space: {nu} unknowns, {dim}-dim free")

    def build(x):
        Q0 = [[F(0)] * n0 for _ in range(n0)]
        for (i, j), t in pos0.items():
            Q0[i][j] = x[t]
            Q0[j][i] = x[t]
        Q1 = [[F(0)] * n1 for _ in range(n1)]
        for (i, j), t in pos1.items():
            Q1[i][j] = x[t]
            Q1[j][i] = x[t]
        return Q0, Q1

    def expand_check(x):
        Q0, Q1 = build(x)
        out = [F(0)] * (k + 1)
        for i in range(n0):
            for j in range(n0):
                if i + j <= k:
                    out[i + j] += Q0[i][j]
        for i in range(n1):
            for j in range(n1):
                if 1 + i + j <= k:
                    out[1 + i + j] += Q1[i][j]
        return out == [F(v) for v in R]

    if not expand_check(xp):
        return False, {"why": "affine solve verification failed"}

    from ph_exact import ExactSimplex
    nk3 = 3 * dim                        # variables: t (dim), p (dim), q (dim)
    rows, rhs = [], []
    for row, b in eqs:
        vec_t = [sum(row[l] * ns[l][t] for l in range(dim)) for t in range(dim)]
        b_t = F(b) - sum(row[l] * xp[l] for l in range(nu))
        vec = tuple(vec_t) + (F(0),) * (2 * dim)
        if all(v == 0 for v in vec_t):
            if b_t != 0:
                return False, {"why": "inconsistent gram equations"}
            continue
        rows.append(vec); rhs.append(b_t)
        rows.append(tuple(-v for v in vec)); rhs.append(-b_t)
    for l in range(dim):                 # t_l - p_l + q_l = 0
        e = [F(0)] * nk3
        e[l] = F(1); e[dim + l] = F(-1); e[2 * dim + l] = F(1)
        rows.append(tuple(e)); rhs.append(F(0))
        rows.append(tuple(-v for v in e)); rhs.append(F(0))
    for l in range(dim):                 # p_l >= 0, q_l >= 0
        ep = [F(0)] * nk3; ep[dim + l] = F(-1)
        rows.append(tuple(ep)); rhs.append(F(0))
        eq_ = [F(0)] * nk3; eq_[2 * dim + l] = F(-1)
        rows.append(tuple(eq_)); rhs.append(F(0))
    # deterministic seed basis: t=p+q rows, then -p rows, then -q rows
    seed = (list(range(len(rows) - 3 * dim + 2 * dim,
                       len(rows) - 3 * dim + 3 * dim)))
    # safer: explicit tail rows (the p/q nonneg rows were appended last)
    seed = list(range(dim, 3 * dim))
    seed += [i for i in range(len(rows)) if i not in set(seed)]
    def trace_grad():
        grad = []
        for l in range(dim):
            g = F(0)
            for (i, j), t in pos0.items():
                if i == j:
                    g += ns[l][t]
            for (i, j), t in pos1.items():
                if i == j:
                    g += ns[l][t]
            grad.append(g)
        return grad

    results = []
    cands = ("L1", "L1>trace", "trace")
    for kind in cands:
        c_obj = [F(0)] * nk3
        rows_k, rhs_k = rows, rhs
        if kind == "L1":
            for l in range(dim):
                c_obj[dim + l] = F(1)
                c_obj[2 * dim + l] = F(1)
        elif kind == "L1>trace":
            # stage 1: min L1 -> L1*;  stage 2: min trace s.t. L1 <= L1*
            c_obj = [F(0)] * nk3
            for l in range(dim):
                c_obj[dim + l] = F(1)
                c_obj[2 * dim + l] = F(1)
            sx1 = ExactSimplex(rows_k, rhs_k, c_obj)
            st1 = sx1.solve(seed)
            if st1 not in ("optimal", "unbounded"):
                results.append((kind, st1))
                continue
            l1star = sum(sx1.c[dim + l] + sx1.c[2 * dim + l]
                         for l in range(dim))
            epi = [F(0)] * nk3
            for l in range(dim):
                epi[dim + l] = F(1)
                epi[2 * dim + l] = F(1)
            rows_k = rows + [tuple(epi)]
            rhs_k = rhs + [l1star]          # L1 <= L1*  (lexicographic)
            tg = trace_grad()
            c_obj = list(tg) + [F(0)] * (2 * dim)
        else:
            tg = trace_grad()
            c_obj = list(tg) + [F(0)] * (2 * dim)
        sx = ExactSimplex(rows_k, rhs_k, c_obj)
        status = sx.solve(seed)
        if status != "optimal" and status != "unbounded":
            results.append((kind, status))
            continue
        tvals = sx.c[:dim]
        x = [xp[t] + sum(tvals[l] * ns[l][t] for l in range(dim))
             for t in range(nu)]
        if not expand_check(x):
            results.append((kind, "expand-fail"))
            continue
        Q0, Q1 = build(x)
        ok0, d0 = _ldlt_psd(Q0)
        ok1, d1 = _ldlt_psd(Q1)
        results.append((kind, f"{ok0}/{ok1}"))
        if ok0 and ok1:
            return True, {"Q0": Q0, "Q1": Q1, "objective": kind,
                          "pivots0": d0["pivots"], "pivots1": d1["pivots"],
                          "order0": d0["order"], "order1": d1["order"]}
    return False, {"why": "no PSD gram found from deterministic objectives",
                   "attempts": results}


def _rat_sqrt(q):
    """exact rational square root if q is a rational square, else None."""
    q = F(q)
    n, d = q.numerator, q.denominator
    sn, sd = math.isqrt(n), math.isqrt(d)
    if sn * sn == n and sd * sd == d:
        return F(sn, sd)
    return None


def _sqfree_int(n):
    """squarefree part of a positive integer, exact."""
    n = abs(int(n))
    out = 1
    p = 2
    while p * p <= n:
        k = 0
        while n % p == 0:
            n //= p
            k += 1
        if k % 2:
            out *= p
        p += 1 if p == 2 else 2
    out *= n
    return out


def norm_two_squares(R):
    """R = C * (P^2 + D*Q^2) with C > 0, D > 0 rationals and P, Q in Q[s],
    built by exact factorisation + norms from Q(sqrt(-D)) -- the classical
    two-squares/Brahmagupta route (Fejer-Riesz's algebraic sibling).

    Applies when every irreducible factor is a linear (even multiplicity) or
    a positive quadratic, all quadratic fields Q(sqrt(-D)) COINCIDING.
    Returns (ok, detail)."""
    try:
        import sympy
    except ImportError:
        return False, {"why": "sympy unavailable"}
    s = sympy.Symbol("s")
    Rs = sum((sympy.Rational(int(R[i].numerator), int(R[i].denominator))
              * s ** i for i in range(len(R))), sympy.Integer(0))
    c0, factors = sympy.factor_list(Rs)
    C = F(int(sympy.numer(c0)), int(sympy.denom(c0)))
    if C < 0:
        return False, {"why": "negative content"}

    def pmul_l(A, B):
        if not A or not B:
            return [F(0)]
        out = [F(0)] * (len(A) + len(B) - 1)
        for i, a in enumerate(A):
            if a == 0:
                continue
            for j, b in enumerate(B):
                out[i + j] += a * b
        return out

    def fmul_l(A, B, Dv):
        # A = (P, Q), B = (P', Q') meaning (P + Q*sqrt(-D)) * (P' + Q'*sqrt(-D))
        p1 = pmul_l(A[0], B[0])
        q1 = pmul_l(A[1], B[1])
        n = max(len(p1), len(q1))
        P = [F(0)] * n
        for i, v in enumerate(p1):
            P[i] += v
        for i, v in enumerate(q1):
            P[i] -= Dv * v
        Q = [F(0)] * max(1, len(pmul_l(A[0], B[1])), len(pmul_l(A[1], B[0])))
        for i, v in enumerate(pmul_l(A[0], B[1])):
            Q[i] += v
        for i, v in enumerate(pmul_l(A[1], B[0])):
            Q[i] += v
        return (P, Q)

    def fpow_l(A, e, Dv):
        out = ([F(1)], [F(0)])
        base = A
        while e:
            if e & 1:
                out = fmul_l(out, base, Dv)
            base = fmul_l(base, base, Dv)
            e >>= 1
        return out

    z_acc = ([F(1)], [F(0)])
    Dcur = None
    for fs, e in factors:
        co = [F(int(sympy.numer(c)), int(sympy.denom(c)))
              for c in sympy.Poly(fs, s).all_coeffs()][::-1]
        deg = len(co) - 1
        if deg == 1:
            a, b = co[1], co[0]
            if e % 2:
                return False, {"why": "odd linear factor (half-line only)"}
            zf = ([b, a], [F(0)])            # as + b, Q = 0
            z_acc = fmul_l(z_acc, fpow_l(zf, e // 2, Dcur or 1), Dcur or 1)
        elif deg == 2:
            a, b, c2 = co
            if a < 0:
                if e % 2:
                    return False, {"why": "odd negative quadratic"}
                a, b, c2 = -a, -b, -c2
            disc = b * b - 4 * a * c2
            if disc >= 0:
                return False, {"why": "reducible/sign-changing quadratic"}
            delta = -disc                     # = 4ac - b^2 > 0
            Df = F(_sqfree_int(delta.numerator * delta.denominator))
            mu = _rat_sqrt(delta / Df)
            if mu is None:
                return False, {"why": "delta squarefree decomposition failed"}
            if Dcur is None:
                Dcur = Df
            elif Dcur != Df:
                return False, {"why": f"mixed quadratic fields "
                                       f"(D={Dcur} vs {Df})"}
            zf = ([b, 2 * a], [mu])          # (2as + b) + mu*sqrt(-D)
            # N(zf) = (2as+b)^2 + D mu^2 = 4a f  ->  f^e = N(zf^e)/(4a)^e
            z_acc = fmul_l(z_acc, fpow_l(zf, e, Dcur), Dcur)
            C *= (4 * a) ** (-e)
        else:
            return False, {"why": f"irreducible factor of degree {deg}"}
    if Dcur is None:
        Dcur = F(1)
    P, Q = z_acc
    P2 = pmul_l(P, P)
    Q2 = pmul_l(Q, Q)
    ln = max(len(P2), len(Q2))
    P2 += [F(0)] * (ln - len(P2))
    Q2 += [F(0)] * (ln - len(Q2))
    rec = [C * (x + Dcur * y) for x, y in zip(P2, Q2)]
    target = list(R) + [F(0)] * max(0, len(rec) - len(R))
    if rec != target:
        return False, {"why": "norm reconstruction mismatch"}
    return True, {"C": C, "D": Dcur, "P": P, "Q": Q,
                  "form": "C*(P^2 + D*Q^2), C>0"}


def _count_roots_all(p):
    """distinct real roots of p over all of R (exact Sturm)."""
    from ph_core import _sturm_chain, _variations
    p = [F(v) for v in p]
    if not _trim(p):
        return 0
    chain = _sturm_chain(p)
    def sgn_inf(pos):
        out = []
        for q in chain:
            lc = q[-1]
            s = 1 if lc > 0 else -1
            if not pos:
                s = -s if (len(q) - 1) % 2 else s
            out.append(s)
        return _variations(out)
    return sgn_inf(False) - sgn_inf(True)


def _r_global_check(R):
    """R >= 0 on all of R (with R(0) > 0): every real root has even
    multiplicity and lc > 0.  Criterion: #real_roots(g) ==
    #real_roots(gcd(g, h)) with g = sqfree(R), h = gcd(R, R')."""
    from ph_core import psqfree, pgcd, pderiv, peval
    R = _trim([F(v) for v in R])
    if not R or R[-1] <= 0:
        return False
    if peval(R, F(0)) <= 0:
        return False
    g = psqfree(R)
    h = pgcd(R, pderiv(R))
    if not _trim(h) or len(_trim(h)) <= 1:
        return _count_roots_all(g) == 0
    gh = pgcd(g, h)
    if not _trim(gh) or len(_trim(gh)) <= 1:
        return _count_roots_all(g) == 0
    return _count_roots_all(g) == _count_roots_all(gh)


def gate_f_side(R, side, d, log=lambda *a: None):
    from ph_core import pp_primitive
    R0 = _trim([F(v) for v in R])
    if not R0:
        return False, {"why": "zero polynomial"}
    scale = F(1)
    if any(v.numerator == 0 or abs(v.numerator) > F(10 ** 24) or
           v.denominator > F(10 ** 24) for v in R0):
        Rp = pp_primitive(R0)                  # primitive integer form
        scale = R0[-1] / Rp[-1] if Rp[-1] != 0 else F(1)
        R = _trim(Rp)
        log(f"  [F:{d}] {side} side: rescaled to primitive integers "
            f"(scale = {float(scale):.3e})")
    else:
        R = R0
    log(f"  [F:{d}] {side} side: deg R = {len(R) - 1}, "
        f"R(0) = {float(R[0]):.6e} > 0")
    ok, det = markov_lucas_gram(R, log=log)
    if ok:
        log(f"    {side} side Markov-Lucas gram: CERTIFIED "
            f"(objective: {det['objective']})")
        return True, {"route": "gram", "det": det, "scale": str(scale)}
    # route 2: global two-squares via Q(sqrt(-D)) norms (needs R >= 0 on R)
    r_global = _r_global_check(R)
    if r_global:
        okN, detN = norm_two_squares(R)
        if okN:
            log(f"    {side} side norm two-squares: CERTIFIED "
                f"(C = {float(detN['C']):.6g}, D = {detN['D']})")
            return True, {"route": "norm", "det": detN, "scale": str(scale)}
        log(f"    {side} side norm two-squares: not applicable "
            f"({detN.get('why', '')})")
    log(f"    {side} side Markov-Lucas gram: not found "
        f"({det.get('why', '')})")
    return False, {"gram": det, "norm": detN if r_global else
                   {"why": "R not nonnegative on all of R"}}


def gate_f(cert, log=lambda *a: None):
    """Gate F on both sides of a structured certificate."""
    import ph_core as pc
    d, T_p = cert["d"], cert["T_p"]
    U = cert["U"]
    G = pc.pdivexact(pneg(U), pmul([F(-T_p), F(1)], [F(-T_p), F(1)]))
    W = cert.get("W")
    if W is None:
        V = cert["V"]
        W = V
        for om in cert["omegas"]:
            W, rem = pdivmod(W, pmul([F(-om), F(1)], [F(-om), F(1)]))
            if _trim(rem):
                return False, {"why": "omega structure broken"}
    R_G = _shift_poly(G, T_p)
    okG, detG = gate_f_side(R_G, "G", d, log=log)
    R_W = _trim(list(W))
    okW, detW = gate_f_side(R_W, "W", d, log=log)
    return okG and okW, {"G": (okG, detG), "W": (okW, detW)}
