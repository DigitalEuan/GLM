#!/usr/bin/env python3
"""ph_s5.py -- sortie 5 engine: the six-contact pinned construction at
degrees 25-40.

Three upgrades over ph_conic.solve_cert_refined, each aimed at a measured
wall of sorties 3-4:

  W1  phase-1 coefficient explosion (Fraction RRE past m~11)
      -> Bareiss fraction-free elimination over GMP integers for BOTH the
         equality system (affine basis) and the exact active-set vertex;
         intermediate entries are minors (Hadamard-bounded) instead of
         unbounded Fraction normalisation.  Rows are integerised per-row
         (LCM) and primitive-divided before elimination.

  W2  twin roots escape the fixed grid (pairs closer than the W-grid
      spacing ~0.1 are skipped by single-point cuts)
      -> pair-bracketed cuts: every numeric root of a failing polynomial
         contributes dyadic cuts at x-h, x, x+h (h=1/16, grid 1/128), so
         tight pairs are bracketed from both sides; the W-grid is seeded
         at the omega midpoints/quarters where the near-double roots of W
         live; prescribed loci are NEVER cut (structure, not noise).

  W3  six-fold ties (the approved instruction: ties are geometric signals,
         not degeneracies to be removed)
      -> the tie audit: after each scout pass, count how many of the six
         prescribed dual loci have a grid row pressed to its margin
         (relative slack < 1e-5) within +-2.0 of the locus.  tie_signal is
         recorded on every row; tied rows enter the exact active set
         naturally (slack-sorted) and are never cut away.

Everything downstream of the scout LP is the unchanged, certified
machinery: exact rational active-set vertex, dyadic reconstruction, exact
Sturm arbiter (certify_structured), finish_cert bookkeeping.  A fast exact
condition-rows builder (shared Laguerre/monomial transform instead of
per-basis-vector dual round-trips) replaces StructuredCert.condition_rows;
the selftest asserts EXACT equality of the two.
"""
import os, sys, math, time
from fractions import Fraction as F
from math import gcd

import numpy as np
from scipy.optimize import linprog

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ph_core as pc
from ph_core import (padd, pmul, pscale, pneg, pderiv, peval, pdivmod,
                     pdivexact, make_grid, _trim)
from ph_lp import (StructuredCert, certify_structured, finish_cert,
                   rat_below, rat_above, FAR_FACTORS, _floats, _mpf)
from ph_core import count_roots_open, multiplicity_audit, \
    certify_positive_halfline


def cert_Uof(T_p, kappa):
    if kappa == 2:
        neg_sq = pmul([F(-T_p), F(1)], [F(-T_p), F(1)])
        return lambda g: pmul(pneg(neg_sq), g)
    lin = [F(-T_p), F(1)]
    return lambda g: pmul(lin, g)


# ------------------------------------------------- exact fast peval (int Horner)

def _grid_vals(poly, grid_float):
    if len(poly) == 0:
        return np.zeros_like(grid_float)
    return np.polyval(poly[::-1], grid_float)


def peval_fast(p, x):
    """p(x) over Q via integer Horner: one LCM per call, no Fraction churn."""
    p = [c for c in p]
    while p and p[-1] == 0:
        p.pop()
    if not p:
        return F(0)
    L = x.denominator
    for c in p:
        L = L * c.denominator // gcd(L, c.denominator)
    deg = len(p) - 1
    X = int(x * L)
    # p(x) = S / L^{deg+1};  S = sum_i (p_i * L) * X^i * L^{deg-i}
    S = 0
    Xp = 1
    for i in range(deg + 1):
        ci = int(p[i] * L)
        if ci:
            S += ci * Xp * (L ** (deg - i))
        Xp *= X
    return F(S, L ** (deg + 1))


# ------------------------------------------------- W1: Bareiss fraction-free

def _intize(fracs):
    """scale a Fraction list to primitive integers; returns int list."""
    L = 1
    for c in fracs:
        L = L * c.denominator // gcd(L, c.denominator)
    ints = [int(c * L) for c in fracs]
    g = 0
    for v in ints:
        g = gcd(g, abs(v))
    if g > 1:
        ints = [v // g for v in ints]
    return ints


def bareiss_affine_basis(rows, rhs, n):
    """Exact particular solution + nullspace basis of rows*g == rhs.

    Fraction-free (Bareiss) elimination: rows start as primitive integer
    vectors, every subsequent update runs over Q with the Bareiss formula
        a_ij <- (a_ij*pivot - a_ik*a_kj) / prev_pivot
    applied UNCONDITIONALLY (rows with a zero at the pivot column still
    need the rescale, or the levels desynchronise), so intermediate entries
    stay at minor level instead of the unbounded Fraction-RRE growth.
    Same contract as ph_lp.solve_affine_basis; raises RuntimeError on
    inconsistency.
    """
    M = []
    for r, b in zip(rows, rhs):
        M.append([F(v) for v in _intize(list(r) + [b])])
    nr = len(M)
    piv = []                       # (row_index, col)
    pvals = []                     # pivot values (Bareiss divisors)
    r0 = 0
    for col in range(n):
        sel = None
        for i in range(r0, nr):
            if M[i][col] != 0:
                sel = i
                break
        if sel is None:
            continue
        if sel != r0:
            M[r0], M[sel] = M[sel], M[r0]
        pv = M[r0][col]
        prev = pvals[-1] if pvals else F(1)
        for i in range(r0 + 1, nr):
            f = M[i][col]
            Mi, Mr = M[i], M[r0]
            for j in range(col, n + 1):
                Mi[j] = (Mi[j] * pv - f * Mr[j]) / prev
            Mi[col] = F(0)
        piv.append((r0, col))
        pvals.append(pv)
        r0 += 1
        if r0 == nr:
            break
    for i in range(r0, nr):
        if M[i][n] != 0 and all(M[i][c] == 0 for c in range(n)):
            raise RuntimeError("structural conditions inconsistent")
    pivcols = set(c for (_r, c) in piv)
    free = [c for c in range(n) if c not in pivcols]

    def backsub(free_assign, homogeneous):
        v = [F(0)] * n
        for fc, val in free_assign.items():
            v[fc] = F(val)
        for r, c in reversed(piv):
            acc = F(0) if homogeneous else F(M[r][n])
            Mr = M[r]
            for j in range(c + 1, n):
                if Mr[j] != 0 and v[j] != 0:
                    acc -= Mr[j] * v[j]
            v[c] = acc / F(Mr[c])
        return v

    g_part = backsub({}, homogeneous=False)
    basis = [backsub({fc: 1}, homogeneous=True) for fc in free]
    return g_part, basis


def bareiss_active_vertex(A_rows, b_rhs, nk):
    """Exact active-set vertex over Q, fraction-free.

    Consumes rows in the given order until rank nk is reached (as
    ph_conic.exact_active_vertex); redundant rows are skipped, an
    inconsistent row aborts.  Bareiss updates over Q (unconditional, with
    the previous pivot as divisor), so a late row is driven through the
    same level sequence it would have had on arrival.
    Returns (c, used_indices) or (None, None).
    """
    M, piv, pvals, used = [], [], [], []
    for idx, (r, b) in enumerate(zip(A_rows, b_rhs)):
        if len(piv) == nk:
            break
        row = [F(c) for c in r] + [F(b)]
        for k, (kr, kc) in enumerate(piv):
            f = row[kc]
            pv = M[kr][kc]
            prev = pvals[k - 1] if k > 0 else F(1)
            for j in range(0, nk + 1):
                row[j] = (row[j] * pv - f * M[kr][j]) / prev
            row[kc] = F(0)
        pcol = None
        for col in range(nk):
            if row[col] != 0:
                pcol = col
                break
        if pcol is None:
            if row[nk] != 0:
                return None, None            # inconsistent active system
            continue                          # redundant row
        M.append(row)
        piv.append((len(M) - 1, pcol))
        pvals.append(row[pcol])
        used.append(idx)
    if len(piv) < nk:
        return None, None
    c = [F(0)] * nk
    for r, col in reversed(piv):
        acc = F(M[r][nk])
        Mr = M[r]
        for j in range(col + 1, nk):
            if Mr[j] != 0 and c[j] != 0:
                acc -= Mr[j] * c[j]
        c[col] = acc / F(Mr[col])
    return c, used


# ------------------------------------------------- fast exact condition rows

def condition_rows_fast(cert):
    """Exact condition rows for kappa in {0, 1, 2}.
    kappa=2: U = -(t-T_p)^2 g (verified equal to the original).
    kappa=0: U = g free, U(0) = 1.
    kappa=1 (S5k1): U = (t-T_p) g, U(0) = -T_p*g_0 = 1, plus the pinned
    PRIMAL contact double roots g(u_i) = g'(u_i) = 0 for cert.ucontacts
    (U touches zero from below at each u_i > T_p), plus the dual omega
    rows.  This is the emerge->pin discipline applied to the primal side:
    the plain-k0 LP optimum touches zero at ~nk points and the cutting
    plane cannot discover them one row at a time."""
    if cert.kappa == 2:
        return _condition_rows_k2(cert)
    if cert.kappa not in (0, 1):
        raise RuntimeError("condition_rows_fast: kappa in {0,1,2} only")
    m, alpha, Tp = cert.m, cert.alpha, cert.T_p
    n = m - 1
    Amon = []
    for i in range(m + 1):
        a = pc.to_laguerre([F(1) if k == i else F(0) for k in range(i + 1)],
                           alpha)
        Amon.append(a + [F(0)] * (m + 1 - len(a)))
    _lc = {}
    def lagval(j, x, deriv):
        key = (j, deriv)
        if key not in _lc:
            c = pc.laguerre_coeffs(j, alpha)
            for _ in range(deriv):
                c = pc.pderiv(c)
            _lc[key] = c
        return peval_fast(_lc[key], x)
    rows = []
    r0 = [F(0)] * n
    r0[0] = F(1)
    if cert.kappa == 0:
        rows.append((r0, F(1)))          # U(0) = 1 with U = g
    else:
        rows.append((r0, F(-1) / Tp))    # U(0) = -T_p*g_0 = 1
    # S5k1: pinned primal contacts (monomial rows -- exact Vandermonde)
    ucs = list(getattr(cert, "ucontacts", ()) or ())
    for u in ucs:
        for deriv in (0, 1):
            row = []
            for k in range(n):
                if k < deriv:
                    row.append(F(0))
                else:
                    c = F(1)
                    for t in range(deriv):
                        c *= F(k - t)
                    row.append(c * u ** (k - deriv))
            rows.append((row, F(0)))
    # S5k0 even sector (CE's span {g_0, g_2, ..., g_4m+2}, the Fourier-
    # self-dual functions at beta = 1): a_j(U) = 0 for odd j.
    if getattr(cert, "even_sector", False):
        for j0 in range(1, m - 1, 2):
            row = [Amon[k][j0] if j0 < len(Amon[k]) else F(0)
                   for k in range(n)]
            rows.append((row, F(0)))
    curv = []
    # curvature rows for the pinned primal contacts: U''(u_i) <= 0
    # (U = (t-T_p) g, (t-T_p) > 0 near u_i  =>  g''(u_i) <= 0)
    for u in ucs:
        row2 = []
        for k in range(n):
            if k < 2:
                row2.append(F(0))
            else:
                row2.append(F(k * (k - 1)) * u ** (k - 2))
        curv.append(row2)
    for om in cert.omegas:
        ell = [[((-1) ** j) * lagval(j, om, dv) for j in range(m + 1)]
               for dv in (0, 1, 2)]
        for dv in (0, 1):
            row = []
            for k in range(n):
                s = F(0)
                if cert.kappa == 0:
                    Ak = Amon[k]
                else:                    # U_k = (t-Tp) t^k = t^{k+1} - Tp t^k
                    Ak = [Amon[k + 1][j] - Tp * Amon[k][j]
                          for j in range(m + 1)]
                for j in range(m + 1):
                    if ell[dv][j] and Ak[j]:
                        s += ell[dv][j] * Ak[j]
                row.append(s)
            rows.append((row, F(0)))
        row2 = []
        for k in range(n):
            s = F(0)
            if cert.kappa == 0:
                Ak = Amon[k]
            else:
                Ak = [Amon[k + 1][j] - Tp * Amon[k][j] for j in range(m + 1)]
            for j in range(m + 1):
                if ell[2][j] and Ak[j]:
                    s += ell[2][j] * Ak[j]
            row2.append(s)
        curv.append(row2)
    return rows, curv


def _condition_rows_k2(cert):
    m, alpha, Tp = cert.m, cert.alpha, cert.T_p
    n = m - 1
    # Laguerre coefficients of monomials t^i, i = 0..m  (a_j(t^i))
    Amon = []
    for i in range(m + 1):
        a = pc.to_laguerre([F(1) if k == i else F(0) for k in range(i + 1)],
                           alpha)
        Amon.append(a + [F(0)] * (m + 1 - len(a)))
    # columns of U_k = -(t-T_p)^2 t^k :  a(U_k) = -(a_{k+2} - 2 Tp a_{k+1} + Tp^2 a_k)
    A = []
    for k in range(n):
        col = [-(Amon[k + 2][j] - 2 * Tp * Amon[k + 1][j]
                 + Tp * Tp * Amon[k][j]) for j in range(m + 1)]
        A.append(col)

    _lc = {}
    def lagval(j, x, deriv):
        key = (j, deriv)
        if key not in _lc:
            c = pc.laguerre_coeffs(j, alpha)
            for _ in range(deriv):
                c = pc.pderiv(c)
            _lc[key] = c
        return peval_fast(_lc[key], x)

    rows = []
    r0 = [F(0)] * n
    r0[0] = F(1)
    rows.append((r0, -F(1) / (Tp ** 2)))
    curv = []
    for om in cert.omegas:
        ell = [[((-1) ** j) * lagval(j, om, dv) for j in range(m + 1)]
               for dv in (0, 1, 2)]
        for dv in (0, 1):
            row = []
            for k in range(n):
                s = F(0)
                Ak = A[k]
                for j in range(m + 1):
                    if ell[dv][j] and Ak[j]:
                        s += ell[dv][j] * Ak[j]
                row.append(s)
            rows.append((row, F(0)))
        row2 = []
        for k in range(n):
            s = F(0)
            Ak = A[k]
            for j in range(m + 1):
                if ell[2][j] and Ak[j]:
                    s += ell[2][j] * Ak[j]
            row2.append(s)
        curv.append(row2)
    return rows, curv


# ------------------------------------------------------------------- solver

def certify_structured_k0(cert, g):
    """S5k0 arbiter (CE's actual d=23 construction): U = g free,
    U(0) = 1, U < 0 STRICTLY on [T_p, oo) (the primal side is an
    inequality with slack at T_p -- no structural root); V = alternating
    dual with the seven prescribed double zeros; W = V/prod (t-omega)^2
    >= 0 on [0, oo) with W(0) > 0 and lc(W) > 0."""
    info = {}
    U = _trim(list(g))
    if not U:
        return False, {"why": "zero polynomial"}
    V, a = cert.V_of(U)
    U0 = peval(U, F(0))
    if U0 != 1:
        return False, {"why": f"U(0) = {float(U0)} != 1"}
    V0 = peval(V, F(0))
    if V0 <= 0:
        return False, {"why": f"V(0) = {float(V0)} <= 0"}
    info["U0"], info["V0"] = str(U0), str(V0)
    UT = peval(U, cert.T_p)
    if UT >= 0:
        return False, {"why": f"U(T_p) = {float(UT):.3e} >= 0"}
    nU = count_roots_open(U, cert.T_p)
    if nU != 0:
        return False, {"why": f"{nU} distinct roots of U in (T_p, oo)"}
    info["U_side"] = {"U_Tp": str(UT), "roots_beyond_Tp": 0}
    W = V
    for om in cert.omegas:
        sq_om = pmul([F(-om), F(1)], [F(-om), F(1)])
        W, rem = pdivmod(W, sq_om)
        if _trim(rem):
            return False, {"why": f"V does not vanish to order 2 at "
                                  f"omega={float(om)}"}
    for om in cert.omegas:
        mult, tay = multiplicity_audit(V, om)
        if mult != 2:
            return False, {"why": f"V zero at omega={float(om)}: mult={mult}"}
    info["V_zeros"] = [str(o) for o in cert.omegas]
    W0 = peval(W, F(0))
    if W0 <= 0:
        return False, {"why": f"W(0) = {float(W0)} <= 0"}
    nroots = count_roots_open(W, F(0))
    if nroots != 0:
        return False, {"why": f"W has {nroots} distinct roots in (0, oo)"}
    lcW = W[-1] if W else F(0)
    if lcW <= 0:
        return False, {"why": f"lc(W) = {float(lcW)} <= 0"}
    info["W"] = {"W0": str(W0), "lc": str(lcW), "roots_beyond_0": 0}
    return True, info


def certify_structured_k1(cert, g):
    """S5k1 arbiter: U = (t-T_p) g (simple crossing at T_p), with the
    pinned primal contacts u_i as structural double roots of U from
    above; Gt = -g / prod (t-u_i)^2 must be > 0 strictly on [T_p, oo);
    dual side as usual.  Bound form identical (T_p <= 8*pi*beta)."""
    info = {}
    U = _trim(cert.U_of(g))
    if not U:
        return False, {"why": "zero polynomial"}
    V, a = cert.V_of(U)
    U0 = peval(U, F(0))
    if U0 != 1:
        return False, {"why": f"U(0) = {float(U0)} != 1"}
    V0 = peval(V, F(0))
    if V0 <= 0:
        return False, {"why": f"V(0) = {float(V0)} <= 0"}
    info["U0"], info["V0"] = str(U0), str(V0)
    mult, tay = multiplicity_audit(U, cert.T_p)
    if mult != 1:
        return False, {"why": f"U contact at T_p: mult={mult} != 1"}
    if tay >= 0:
        return False, {"why": f"U crossing slope wrong (tay={float(tay):.3e})"}
    info["U_contact"] = {"mult": 1, "taylor_sign": "neg"}
    G = pneg(_trim(g))
    for u in cert.ucontacts:
        sq_u = pmul([F(-u), F(1)], [F(-u), F(1)])
        G, rem = pdivmod(G, sq_u)
        if _trim(rem):
            return False, {"why": f"g does not vanish to order 2 at "
                                  f"u={float(u)}"}
    for u in cert.ucontacts:
        mult, tay = multiplicity_audit(pneg(_trim(g)), u)
        if mult != 2:
            return False, {"why": f"U touch at u={float(u)}: mult={mult}"}
    info["U_touches"] = [str(u) for u in cert.ucontacts]
    okG, iG = certify_positive_halfline(G, cert.T_p)
    if not okG:
        return False, {"why": f"Gt-side: {iG['why']}"}
    info["Gt"] = iG
    W = V
    for om in cert.omegas:
        sq_om = pmul([F(-om), F(1)], [F(-om), F(1)])
        W, rem = pdivmod(W, sq_om)
        if _trim(rem):
            return False, {"why": f"V does not vanish to order 2 at "
                                  f"omega={float(om)}"}
    for om in cert.omegas:
        mult, tay = multiplicity_audit(V, om)
        if mult != 2:
            return False, {"why": f"V zero at omega={float(om)}: mult={mult}"}
    info["V_zeros"] = [str(o) for o in cert.omegas]
    W0 = peval(W, F(0))
    if W0 <= 0:
        return False, {"why": f"W(0) = {float(W0)} <= 0"}
    nroots = count_roots_open(W, F(0))
    if nroots != 0:
        return False, {"why": f"W has {nroots} distinct roots in (0, oo)"}
    lcW = W[-1] if W else F(0)
    if lcW <= 0:
        return False, {"why": f"lc(W) = {float(lcW)} <= 0"}
    info["W"] = {"W0": str(W0), "lc": str(lcW), "roots_beyond_0": 0}
    return True, info


def certify_structured_k1(cert, g):
    """S5k1 arbiter: U = (t-T_p) g (simple crossing at T_p), with the
    pinned primal contacts u_i as structural double roots of U from
    above; Gt = -g / prod (t-u_i)^2 must be > 0 strictly on [T_p, oo);
    dual side as usual.  Bound form identical (T_p <= 8*pi*beta)."""
    info = {}
    U = _trim(cert.U_of(g))
    if not U:
        return False, {"why": "zero polynomial"}
    V, a = cert.V_of(U)
    U0 = peval(U, F(0))
    if U0 != 1:
        return False, {"why": f"U(0) = {float(U0)} != 1"}
    V0 = peval(V, F(0))
    if V0 <= 0:
        return False, {"why": f"V(0) = {float(V0)} <= 0"}
    info["U0"], info["V0"] = str(U0), str(V0)
    mult, tay = multiplicity_audit(U, cert.T_p)
    if mult != 1:
        return False, {"why": f"U contact at T_p: mult={mult} != 1"}
    if tay >= 0:
        return False, {"why": f"U crossing slope wrong (tay={float(tay):.3e})"}
    info["U_contact"] = {"mult": 1, "taylor_sign": "neg"}
    G = pneg(_trim(g))
    for u in cert.ucontacts:
        sq_u = pmul([F(-u), F(1)], [F(-u), F(1)])
        G, rem = pdivmod(G, sq_u)
        if _trim(rem):
            return False, {"why": f"g does not vanish to order 2 at "
                                  f"u={float(u)}"}
    for u in cert.ucontacts:
        mult, tay = multiplicity_audit(pneg(_trim(g)), u)
        if mult != 2:
            return False, {"why": f"U touch at u={float(u)}: mult={mult}"}
    info["U_touches"] = [str(u) for u in cert.ucontacts]
    okG, iG = certify_positive_halfline(G, cert.T_p)
    if not okG:
        return False, {"why": f"Gt-side: {iG['why']}"}
    info["Gt"] = iG
    W = V
    for om in cert.omegas:
        sq_om = pmul([F(-om), F(1)], [F(-om), F(1)])
        W, rem = pdivmod(W, sq_om)
        if _trim(rem):
            return False, {"why": f"V does not vanish to order 2 at "
                                  f"omega={float(om)}"}
    for om in cert.omegas:
        mult, tay = multiplicity_audit(V, om)
        if mult != 2:
            return False, {"why": f"V zero at omega={float(om)}: mult={mult}"}
    info["V_zeros"] = [str(o) for o in cert.omegas]
    W0 = peval(W, F(0))
    if W0 <= 0:
        return False, {"why": f"W(0) = {float(W0)} <= 0"}
    nroots = count_roots_open(W, F(0))
    if nroots != 0:
        return False, {"why": f"W has {nroots} distinct roots in (0, oo)"}
    lcW = W[-1] if W else F(0)
    if lcW <= 0:
        return False, {"why": f"lc(W) = {float(lcW)} <= 0"}
    info["W"] = {"W0": str(W0), "lc": str(lcW), "roots_beyond_0": 0}
    return True, info


def finish_cert_k0(cert, g, kappa, attempts, dt):
    """S5k0/k1 bookkeeping: identical bound form Delta^2 <= beta^d / V(0)^2
    (valid for T_p <= 8*pi*beta); kappa recorded."""
    import mpmath as mp
    mp.mp.dps = 40
    d, beta, T_p = cert.d, cert.beta, cert.T_p
    U = uof_poly(cert, g)
    V, a = cert.V_of(U)
    V0 = peval(V, F(0))
    sq = F(beta) ** d / (V0 ** 2)
    delta = mp.sqrt(_mpf(sq))
    two_pi = 2 * mp.pi
    r2 = _mpf(T_p) / (two_pi * _mpf(beta))
    return {
        "ok": True, "d": d, "beta": beta, "T_p": T_p, "m": cert.m,
        "kappa": kappa, "omegas": cert.omegas,
        "g": g, "U": U, "V": V, "a_laguerre": a, "V0": V0,
        "bound_square": sq, "bound": delta, "r2": r2,
        "attempts": attempts, "time": dt,
    }


def uof_poly(cert, g):
    if cert.kappa == 0:
        return _trim(list(g))
    return cert.U_of(g)


# ---------------------------------------------------------------- LP solve

FAR_FACTORS_S5 = FAR_FACTORS


def solve_cert_six(d, m, beta, t_p, omegas=(), kappa=2, mgn=1e-7, bits=40,
                   n_fine=46, n_coarse=150, vmax_factor=1.7,
                   max_escalate=4, max_rounds=8, nW_uni=1100,
                   time_budget=240.0, log=None, even_sector=False,
                   ucontacts=()):
    """Six/seven-contact pinned certificate search (S5).

    beta, t_p, omegas: EXACT Fractions (the driver rationalises upstream).
    Structural guard: t_p <= 8*pi*beta is enforced with an explicit check
    (rat_down upstream).  kappa=2: U = -(t-T_p)^2 g (double packing
    contact, sortie-3/4 family).  kappa=0 (S5k0): U = g free with U(0)=1,
    the primal side is the INEQUALITY U <= 0 beyond T_p (strictly slack
    at T_p), and all prescribed double zeros live on the dual side -- CE
    2003's actual construction at the self-dual width beta = 1."""
    t0 = time.time()
    beta = beta if isinstance(beta, F) else F(beta)
    T_p = t_p if isinstance(t_p, F) else rat_above(float(t_p), 5)
    if T_p > 8 * math.pi * float(beta) * (1 + 1e-12):
        return {"ok": False,
                "why": "invalid structure: T_p > 8*pi*beta (contact beyond "
                       "the min-distance-2 radius)"}
    omegas = [o if isinstance(o, F) else F(o) for o in omegas]
    kappa = 2 if kappa == 2 else (1 if kappa == 1 else 0)
    ucs = [u if isinstance(u, F) else F(u) for u in ucontacts]
    uof = (lambda x: list(x)) if kappa == 0 else cert_Uof(T_p, kappa)
    # pinned primal contact product (kappa=1): G = -g / prod (t-u)^2 = Gt
    sq_u = [F(1)]
    for u in ucs:
        sq_u = pmul(sq_u, pmul([F(-u), F(1)], [F(-u), F(1)]))

    def Gpoly_of(v):
        """the constrained PRIMAL-side polynomial (>= mgn on its grid):
        kappa=2: G = g;  kappa=0: G = -U = -g;  kappa=1: Gt = -g/prod(t-u)^2."""
        if kappa == 2:
            return list(v)
        if kappa == 0:
            return pneg(v)
        return pdivexact(pneg(list(v)), sq_u)

    K = F(1)
    for om in omegas:
        K *= om * om
    cert = StructuredCert(d, beta, T_p, m, omegas, kappa=kappa)
    cert.ucontacts = ucs
    cert.even_sector = bool(even_sector)
    n = m - 1
    try:
        eq_rows, _curv = condition_rows_fast(cert)
        g_part, basis0 = bareiss_affine_basis([r for r, _ in eq_rows],
                                              [b for _, b in eq_rows], n)
    except RuntimeError as e:
        return {"ok": False, "why": f"structure: {e}"}
    if not basis0:
        return {"ok": False, "why": "no free parameters"}

    om_max = max([float(o) for o in omegas], default=0.0)
    Vmax_ex = max(F(math.ceil(vmax_factor * float(T_p) * 100), 100), F(55),
                  F(math.ceil(1.15 * om_max * 100), 100))
    Vmax = float(Vmax_ex)
    degc = m - 2
    far_ex = [Vmax_ex * F(int(f * 10), 10) for f in FAR_FACTORS]
    far = [float(x) for x in far_ex]
    far_norm = np.array(far) ** degc

    def dual_of(v):
        U = uof(v)
        V, a = cert.V_of(U)
        return V

    def W_of(v):
        U = uof(v)
        V, a = cert.V_of(U)
        W = V
        for om in omegas:
            W, rem = pdivmod(W, pmul([F(-om), F(1)], [F(-om), F(1)]))
            if _trim(rem):
                return None
        return None if W is None else [K * c for c in W]

    baseG = set(make_grid(T_p, Vmax_ex, n_fine, n_coarse))
    # S5/W2: seed the W-grid at the prescribed loci and the gaps between
    # consecutive omegas (midpoint + quarter points) -- where the
    # near-double roots of W actually live.
    seedW = set()
    oms_sorted = sorted(omegas)
    for i, om in enumerate(oms_sorted):
        for dlt in (F(1, 2), F(-1, 2), F(1), F(-1)):
            if om + dlt >= 0:
                seedW.add(om + dlt)
        if i:
            prv = oms_sorted[i - 1]
            span = om - prv
            seedW.add(prv + span / 2)
            seedW.add(prv + span / 4)
            seedW.add(prv + 3 * span / 4)
    baseW = set(Vmax_ex * F(i, nW_uni) for i in range(nW_uni + 1)) | seedW
    cuts_G, cuts_V = [], []          # exact dyadic cut points
    best_fail = None
    tie_signal, tie_omegas_f, g_tie_f = 0, [], False

    # exact rational basis scaling (sortie-2/3 discipline, near-grid maxima)
    gridG_0 = np.array([float(x) for x in sorted(baseG)])
    gridW_0 = np.array([float(x) for x in sorted(baseW | set(cuts_V))][::8]
                       or [0.0])
    scales = []
    for v in basis0:
        W = W_of(v)
        if W is None:
            return {"ok": False, "why": "basis violates omega structure"}
        g1 = np.abs(np.polyval(_floats(v)[::-1], gridG_0)).max()
        w1 = np.abs(np.polyval(_floats(W)[::-1], gridW_0)).max()
        s = max(float(g1), float(w1), 1.0) * 1.01
        scales.append(F(int(math.ceil(s * 10)), 10))
    basis0 = [pscale(v, 1 / scales[k]) for k, v in enumerate(basis0)]

    scout_touches_best = []
    for rnd in range(max_rounds):
        if time.time() - t0 > time_budget:
            break
        gG_full = sorted(baseG | set(cuts_G))
        gV_full = sorted(baseW | set(cuts_V))
        cutG_set = set(cuts_G)
        cutV_set = set(cuts_V)

        # S5/W2b: LP retry ladder -- on HiGHS numerical breakdown the grid
        # is thinned (base points only, cuts and seeds always kept).
        pack = None
        for stride in (1, 2, 4):
            if stride == 1:
                gG, gV = gG_full, gV_full
            else:
                gG = [x for i, x in enumerate(gG_full)
                      if i % stride == 0 or x in cutG_set]
                gV = [x for i, x in enumerate(gV_full)
                      if i % stride == 0 or x in cutV_set or x in seedW]
            nG, nW = len(gG), len(gV)

            U_p = uof(g_part)
            V_p, _ = cert.V_of(U_p)
            W_p = W_of(g_part)
            if W_p is None:
                return {"ok": False, "why": "affine part violates omega "
                                            "structure"}
            nk = len(basis0)
            V0_rows, lcG_rows, lcW_rows, Wk, Gk = [], [], [], [], []
            for v in basis0:
                W = W_of(v)
                Wk.append(W)
                Gk.append(Gpoly_of(v))
                V0_rows.append(float(peval(dual_of(v), F(0))) / float(K))
                gpt = _trim(Gk[-1])
                lcG_rows.append(gpt[-1] if gpt else F(0))
                wv = _trim(W)
                lcW_rows.append(wv[-1] if wv else F(0))
            obj_rows = V0_rows
            V0_part = peval(V_p, F(0)) / K
            Gp_part = Gpoly_of(g_part)
            Wp_t = _trim(W_p)
            Gp_part_t = _trim(Gp_part)
            lcG_p = Gp_part_t[-1] if Gp_part_t else F(0)
            lcW_p = Wp_t[-1] if Wp_t else F(0)
            scG = max([abs(float(v)) for v in lcG_rows]
                      + [abs(float(lcG_p)), 1e-12])
            scW = max([abs(float(v)) for v in lcW_rows]
                      + [abs(float(lcW_p)), 1e-12])

            def row_coeffs(kind, x):
                if kind == "G":
                    return [peval_fast(gp, x) for gp in Gk]
                return [peval_fast(W, x) for W in Wk]

            gridG_f = np.array([float(x) for x in gG] + far)
            gridW_f = np.array([float(x) for x in gV] + far)
            G_cols = [_floats(list(gp) + [F(0)]
                              * max(0, degc + 1 - len(gp))) for gp in Gk]
            W_cols = [_floats(list(W) + [F(0)]
                              * max(0, degc + 1 - len(W))) for W in Wk]
            Gm = np.column_stack([np.polyval(G_cols[k][::-1], gridG_f)
                                  for k in range(nk)])
            Wm = np.column_stack([np.polyval(W_cols[k][::-1], gridW_f)
                                  for k in range(nk)])
            Gp_v = _grid_vals(_floats(list(Gp_part) + [F(0)]
                                      * max(0, degc + 1 - len(Gp_part))),
                              gridG_f)
            Wp_v = _grid_vals(_floats(list(W_p) + [F(0)]
                                      * max(0, degc + 1 - len(W_p))),
                              gridW_f)
            lcG_f = np.array([float(v) for v in lcG_rows])
            lcW_f = np.array([float(v) for v in lcW_rows])
            cutG_mask = np.array([x in cutG_set for x in gG])
            cutW_mask = np.array([x in cutV_set and x not in seedW
                                  for x in gV])

            def lp(mgnG, mgnW, use_lc=True, lc_mgn=1e-4):
                blocks = []
                A = -Gm[:nG]; b = Gp_v[:nG] - np.asarray(mgnG[:nG])
                s = np.abs(A).max(axis=1); s[s == 0] = 1.0
                blocks.append((A / s[:, None], b / s))
                A = -Wm[:nW]; b = Wp_v[:nW] - np.asarray(mgnW[:nW])
                s = np.abs(A).max(axis=1); s[s == 0] = 1.0
                blocks.append((A / s[:, None], b / s))
                blocks.append((-Gm[nG:] / far_norm[:, None],
                               (Gp_v[nG:] - mgn_far) / far_norm))
                blocks.append((-Wm[nW:] / far_norm[:, None],
                               (Wp_v[nW:] - mgn_far) / far_norm))
                if use_lc:
                    blocks.append((-lcG_f[None, :],
                                   np.array([float(lcG_p) - lc_mgn * scG])))
                    blocks.append((-lcW_f[None, :],
                                   np.array([float(lcW_p) - lc_mgn * scW])))
                Aub = np.vstack([A for A, _ in blocks])
                bub = np.concatenate([b for _, b in blocks])
                return linprog([-o for o in obj_rows], A_ub=Aub, b_ub=bub,
                               bounds=[(-1e7, 1e7)] * nk, method="highs")

            mgn_far = 1e-9
            res = lp([0.0] * nG, [0.0] * nW)
            if not res.success:
                res = lp([0.0] * nG, [0.0] * nW, use_lc=False)
                if not res.success:
                    continue                     # next stride
            c0 = res.x
            Gs = np.abs(Gp_v[:nG] + Gm[:nG] @ c0)
            Ws = np.abs(Wp_v[:nW] + Wm[:nW] @ c0)
            # S5: kappa=2 keeps the certified sortie-2/3/4 margin scale
            # (|V(0)|-based -- regressions verified empirically); the k0/k1
            # families switch to ROW-magnitude scaling (V(0)/K is huge
            # there and |V0|-based margins detune the vertex's active set).
            v0_scale = max(abs(float(V0_part)), 1.0)
            row_scaleG = max(float(np.median(Gs)) if nG else 1.0, 1e-12)
            row_scaleW = max(float(np.median(Ws)) if nW else 1.0, 1e-12)
            scG_m = v0_scale if kappa == 2 else row_scaleG
            scW_m = v0_scale if kappa == 2 else row_scaleW
            res = None
            # S5: the cut-row margins relax WITH the ladder -- with pinned
            # contact structure the optimum must be allowed to approach
            # zero at the cut points, or the post-cut LP goes infeasible
            # and the round loop aborts after one round.
            for floorG, floorW, cutF in ((3e-4, 5e-4, 2e-3),
                                         (3e-6, 5e-6, 3e-4),
                                         (0.0, 0.0, 0.0)):
                mgnG = np.where(cutG_mask,
                                np.maximum(cutF * scG_m, mgn * Gs),
                                np.maximum(floorG * scG_m, mgn * Gs))
                mgnW = np.where(cutW_mask,
                                np.maximum(cutF * scW_m, mgn * Ws),
                                np.maximum(floorW * scW_m, mgn * Ws))
                res = lp(mgnG, mgnW)
                if res.success:
                    break
                res = lp(mgnG, mgnW, use_lc=False)
                if res.success:
                    break
            if not res.success:
                continue                         # next stride
            cvals = res.x

            # ---- S5/W3: the tie audit (six-fold ties are signals) ----
            valG = Gp_v[:nG] + Gm[:nG] @ cvals
            valW = Wp_v[:nW] + Wm[:nW] @ cvals
            relG = (valG - mgnG[:nG]) / np.maximum(np.abs(valG), 1e-12)
            relW = (valW - mgnW[:nW]) / np.maximum(np.abs(valW), 1e-12)
            # S5k1 harvest: the scout's binding primal rows -- where the
            # LP-optimal U touches zero.  These (not the failed exact
            # candidate's crossings) are the contact positions to pin.
            scout_touches = [float(gG[i]) for i in range(nG)
                             if relG[i] < 1e-6
                             and float(gG[i]) > float(T_p) + 0.05]
            scout_touches.sort()
            tie_omegas = []
            for om in omegas:
                for i, x in enumerate(gV):
                    if abs(float(x) - float(om)) <= 2.0 and relW[i] < 1e-5:
                        tie_omegas.append(om)
                        break
            g_tie = any(abs(float(gG[i]) - float(T_p)) <= 3.0
                        and relG[i] < 1e-5 for i in range(nG))
            tie_signal, tie_omegas_f, g_tie_f = len(tie_omegas), tie_omegas, g_tie

            scout_touches_best = scout_touches

            # ---- EXACT VERTEX REFINE (Bareiss) ----
            cands = ([(relG[i], "G", i) for i in np.argsort(relG)[:2 * nk]]
                     + [(relW[i], "W", i)
                        for i in np.argsort(relW)[:2 * nk]]
                     + [(abs(float(lcG_p) + float(lcG_f @ cvals)
                             - 1e-4 * scG) / max(abs(float(lcG_p)
                             + float(lcG_f @ cvals)), 1e-12), "LC", None),
                        (abs(float(lcW_p) + float(lcW_f @ cvals)
                         - 1e-4 * scW) / max(abs(float(lcW_p)
                         + float(lcW_f @ cvals)), 1e-12), "LW", None)])
            cands.sort(key=lambda t: t[0])

            def mgn_exact(val):
                return F(int(math.ceil(val * 2 ** 24)), 2 ** 24)

            A_rows, b_rhs = [], []
            for _key, kind, i in cands:
                if kind == "G":
                    x = gG[i]
                    coef = row_coeffs("G", x)
                    b = mgn_exact(mgnG[i]) - peval_fast(Gp_part, x)
                elif kind == "W":
                    x = gV[i]
                    coef = row_coeffs("W", x)
                    b = mgn_exact(mgnW[i]) - peval_fast(W_p, x)
                elif kind == "LC":
                    coef = list(lcG_rows)
                    b = F(int(math.ceil(1e-4 * scG * 2 ** 24)), 2 ** 24)
                    if kappa != 2:
                        b = b - lcG_p
                else:
                    coef = list(lcW_rows)
                    b = F(int(math.ceil(1e-4 * scW * 2 ** 24)), 2 ** 24)
                    if kappa != 2:
                        b = b - lcW_p
                A_rows.append(coef)
                b_rhs.append(b)

            c_ex, used = bareiss_active_vertex(A_rows, b_rhs, nk)
            refined = c_ex is not None
            target = c_ex if refined else \
                [F(int(round(v * 2 ** bits)), 2 ** bits) for v in cvals]
            pack = (gG, gV, target, refined, rnd)
            break                                  # stride succeeded

        if pack is None:
            return {"ok": False,
                    "why": best_fail["why"] if best_fail
                    else "scout LP failed at every stride", "round": rnd}
        gG, gV, target, refined, rnd_used = pack

        g = None
        for e in range(max_escalate + 1):
            bits_try = bits + 12 * e
            sc = F(2) ** bits_try
            cs = [F(int(round(v * sc)), sc) for v in target]
            g = list(g_part)
            for k in range(nk):
                g = padd(g, pscale(basis0[k], cs[k]))
            ok, info = (certify_structured_k0(cert, g) if kappa == 0 else
                        certify_structured_k1(cert, g) if kappa == 1 else
                        certify_structured(cert, g))
            if ok:
                out = (finish_cert_k0(cert, g, kappa,
                                      [{"bits": bits_try, "ok": True,
                                        "round": rnd_used,
                                        "refined": refined}],
                                      time.time() - t0) if kappa != 2 else
                       finish_cert(cert, g,
                                   [{"bits": bits_try, "ok": True,
                                     "round": rnd_used, "refined": refined}],
                                   time.time() - t0))
                J_ex = (peval(V_p, F(0)) +
                        sum(cs[k] * peval(dual_of(basis0[k]), F(0))
                            for k in range(nk)))
                out["V0_lp_exact"] = str(J_ex)
                out["round"] = rnd_used
                out["refined"] = refined
                out["tie_signal"] = tie_signal
                out["tie_omegas"] = [str(o) for o in tie_omegas_f]
                out["g_tie"] = bool(g_tie_f)
                return out
            best_fail = {"why": info.get("why", ""), "round": rnd_used,
                         "bits": bits_try}
            if e == max_escalate:
                break
        # cutting plane: S5 pair-bracketed cuts, prescribed loci never cut
        U = uof(g)
        V, _ = cert.V_of(U)
        W = V
        for om in omegas:
            W, rem = pdivmod(W, pmul([F(-om), F(1)], [F(-om), F(1)]))
        if kappa == 2:
            G = pdivexact(pneg(U), cert.sq)
        elif kappa == 1:
            G = pdivexact(pneg(g), sq_u)
        else:
            G = pneg(g)
        h = F(1, 16)
        skip_loci = [float(om) for om in omegas] + [float(u) for u in ucs]
        for poly, store, lo in ((W, cuts_V, F(0)), (G, cuts_G, T_p)):
            if poly is None or not _trim(poly):
                continue
            rts = np.roots(_floats(poly)[::-1])
            for z in rts:
                if abs(z.imag) < 1e-6 * max(1.0, abs(z.real)):
                    x = float(z.real)
                    if not np.isfinite(x):
                        continue
                    if x <= float(lo) + 1e-6 or x >= Vmax * 1.2:
                        continue
                    if any(abs(x - s) < 0.25 for s in skip_loci):
                        continue          # S5: prescribed loci are structure
                    for xx in (x - float(h), x, x + float(h)):
                        if xx <= float(lo) + 1e-6 or xx >= Vmax * 1.2:
                            continue
                        store.append(F(int(round(xx * 128)), 128))
        cuts_G = sorted(set(cuts_G))[:400]
        cuts_V = sorted(set(cuts_V))[:400]
        if log:
            log(f"    round {rnd}: cut -> {best_fail['why'][:52]}"
                f" (+{len(cuts_G)}G/+{len(cuts_V)}W pts, tie={tie_signal})")
    # S5 emerge: cluster the dual side's real roots into twin pairs -- the
    # near-double contacts the optimiser is asking for (six-fold ties are
    # geometric structure, recorded whether or not the row certified).
    emerged, emerged_U = [], []
    try:
        U_f = uof(g) if g is not None else None
        if U_f is not None:
            V_f, _ = cert.V_of(U_f)
            rtsV = sorted(float(z.real) for z in np.roots(_floats(V_f)[::-1])
                          if abs(z.imag) < 1e-6 * max(1.0, abs(z.real))
                          and z.real > 0.5 and z.real < Vmax * 1.2)
            i = 0
            while i + 1 < len(rtsV):
                if rtsV[i + 1] - rtsV[i] < 0.15:
                    emerged.append({"mid": round((rtsV[i] + rtsV[i + 1]) / 2, 4),
                                    "gap": round(rtsV[i + 1] - rtsV[i], 4)})
                    i += 2
                else:
                    i += 1
            # S5k1 harvest: the primal side's interior touching points
            rtsU = sorted(float(z.real) for z in np.roots(_floats(U_f)[::-1])
                          if abs(z.imag) < 1e-6 * max(1.0, abs(z.real))
                          and z.real > float(T_p) + 0.05
                          and z.real < Vmax * 1.2)
            j = 0
            while j < len(rtsU):
                if j + 1 < len(rtsU) and rtsU[j + 1] - rtsU[j] < 0.3:
                    emerged_U.append({"mid": round((rtsU[j] + rtsU[j + 1]) / 2, 4),
                                      "gap": round(rtsU[j + 1] - rtsU[j], 4)})
                    j += 2
                else:
                    emerged_U.append({"mid": round(rtsU[j], 4), "gap": 0.0})
                    j += 1
    except Exception:
        pass
    return {"ok": False,
            "why": best_fail["why"] if best_fail else "no rounds",
            "rounds": max_rounds, "time": time.time() - t0,
            "tie_signal": tie_signal, "tie_omegas":
            [str(o) for o in tie_omegas_f], "g_tie": bool(g_tie_f),
            "emerged": emerged, "emerged_U": emerged_U,
            "scout_touches": scout_touches_best}
