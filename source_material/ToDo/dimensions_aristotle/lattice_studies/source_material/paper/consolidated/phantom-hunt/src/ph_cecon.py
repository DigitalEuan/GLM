#!/usr/bin/env python3
"""ph_cecon.py -- sortie 3, stage R: direct reconstruction of the published
Cohn-Elkies certificates from their own prescribed-root construction.

Cohn & Elkies (arXiv:math/0110009, Section 7 and Appendix C) build their
auxiliary functions exactly the way our pipeline does -- prescribed double
roots, exact rational arithmetic, Sturm verification -- and publish the
parameters (Table 4: 2*pi*r^2 and the forced double roots 2*pi*z_i^2, with
m = 5 contacts for d <= 7 and m = 6 for d >= 8):

    g :  combination of the ODD-indexed Laguerre-Gaussians g_1, g_3, ...,
         g_{4m+3}, with a root at 0 and double roots at the z_i;
    h :  combination of the EVEN-indexed g_0, g_2, ..., g_{4m+2}, with
         double roots at the z_i, chosen so that f = g + h has a double
         zero at r;
    fhat = ghat + hhat = -g + h  (odd part anti-self-dual, even part
         self-dual), which then has double zeros at the z_i and, verified
         by Sturm in the published run, is nonnegative everywhere; f(0) =
         fhat(0) because g(0) = 0.

At the published (r, z) parameters the whole construction is a pair of
small EXACT linear systems -- no optimiser in sight.  We solve those
systems over Q at rationalised parameters (beta = r^2/4 puts the contact
at the min-distance-2 radius; the dual zeros are invariant under the
scaling, since they live in the variable u = 2 pi |y|^2 / beta), then hand
the result to the unchanged sortie-2 certifier (certify_structured) for the
exact Sturm verdict.  Matching the published six-digit values is then a
statement about the construction itself, not about anybody's floating
point.
"""
import os, sys, math, time
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ph_core as pc
from ph_core import (padd, pmul, pscale, pneg, pderiv, peval, pdivmod,
                     pdivexact, from_laguerre, to_laguerre, _trim)
from ph_lp import (StructuredCert, certify_structured, finish_cert,
                   rat_below, rat_above)


def _nullspace(rows, n):
    """exact nullspace basis of the given rows (list of length-n lists)."""
    part, basis = _affine_solve(rows, [F(0)] * len(rows), n)
    return basis


def _affine_solve(rows, rhs, n):
    """exact particular solution + nullspace basis of rows*x == rhs."""
    M = [list(rows[i]) + [rhs[i]] for i in range(len(rows))]
    piv = []
    row = 0
    for col in range(n):
        sel = None
        for i in range(row, len(M)):
            if M[i][col] != 0:
                sel = i
                break
        if sel is None:
            continue
        M[row], M[sel] = M[sel], M[row]
        pv = M[row][col]
        M[row] = [v / pv for v in M[row]]
        for i in range(len(M)):
            if i != row and M[i][col] != 0:
                f = M[i][col]
                M[i] = [a - f * bb for a, bb in zip(M[i], M[row])]
        piv.append(col)
        row += 1
        if row == len(M):
            break
    for i in range(row, len(M)):
        if all(v == 0 for v in M[i][:n]) and M[i][n] != 0:
            raise RuntimeError("inconsistent conditions")
    free = [c for c in range(n) if c not in piv]
    part = [F(0)] * n
    for i, col in enumerate(piv):
        part[col] = M[i][n]
    basis = []
    for fc in free:
        v = [F(0)] * n
        v[fc] = F(1)
        for i, col in enumerate(piv):
            v[col] = -M[i][fc]
        basis.append(v)
    return part, basis


def _solve_square(rows, rhs, n):
    """exact solution of a square consistent system; None if singular."""
    M = [list(rows[i]) + [rhs[i]] for i in range(len(rows))]
    piv = []
    row = 0
    for col in range(n):
        sel = None
        for i in range(row, n):
            if M[i][col] != 0:
                sel = i
                break
        if sel is None:
            continue
        M[row], M[sel] = M[sel], M[row]
        pv = M[row][col]
        M[row] = [v / pv for v in M[row]]
        for i in range(n):
            if i != row and M[i][col] != 0:
                f = M[i][col]
                M[i] = [a - f * bb for a, bb in zip(M[i], M[row])]
        piv.append(col)
        row += 1
    if len(piv) < n:
        return None
    if any(all(v == 0 for v in M[i][:n]) and M[i][n] != 0 for i in range(n)):
        return None
    x = [F(0)] * n
    for i, col in enumerate(piv):
        x[col] = M[i][n]
    return x


def ce_certificate(d, beta_f, omegas, mz, t_p=None, log=None):
    """Reconstruct the published Cohn-Elkies certificate at exact rational
    parameters.  omegas: sequence of Fraction dual contacts (2*pi*z_i^2 in
    the published notation).  beta_f: float; beta = rat_below(beta_f, 6) and
    T_p = 8*pi*beta (min-distance-2 contact), unless t_p is given.
    Returns the finish_cert dict on success."""
    t0 = time.time()
    beta = rat_below(beta_f, 6)
    T_p = t_p if isinstance(t_p, F) else \
        (rat_above(float(t_p), 5) if t_p is not None
         else rat_below(8 * math.pi * float(beta), 5))
    omegas = [o if isinstance(o, F) else rat_below(o, 5) for o in omegas]
    mU = 4 * mz + 3                       # degree of f = g + h
    alpha = F(d, 2) - 1
    basis = [pc.laguerre_coeffs(j, alpha) for j in range(mU + 1)]
    odd_idx = list(range(1, mU + 1, 2))   # 1 .. 4mz+3
    even_idx = list(range(0, mU + 1, 2))  # 0 .. 4mz+2

    # --- the odd system: V_g(t) = sum_{odd j} (-1)^j a_j L_j(t) with
    #     V_g(0) = 0 and double zeros at the omegas  (i.e. ghat touches
    #     from above at the dual contacts and dies at the origin)
    orows = []
    orows.append([((-1) ** j) * peval(basis[j], F(0)) for j in odd_idx])
    for om in omegas:
        orows.append([((-1) ** j) * peval(basis[j], om) for j in odd_idx])
        orows.append([((-1) ** j) * peval(pderiv(basis[j]), om)
                      for j in odd_idx])
    try:
        ns = _nullspace(orows, len(odd_idx))
    except RuntimeError as e:
        return {"ok": False, "why": f"odd system: {e}"}
    if len(ns) != 1:
        return {"ok": False, "why": f"odd system nullspace dim {len(ns)} != 1"}
    a_odd = ns[0]
    g_lag = [F(0)] * (mU + 1)
    for k, j in enumerate(odd_idx):
        g_lag[j] = a_odd[k]
    g_poly = from_laguerre(g_lag, alpha)

    # --- the even system: h with double zeros at omegas, and g + h with a
    #     double zero at T_p
    erows, erhs = [], []
    for om in omegas:
        erows.append([peval(basis[j], om) for j in even_idx])
        erhs.append(F(0))
        erows.append([peval(pderiv(basis[j]), om) for j in even_idx])
        erhs.append(F(0))
    erows.append([peval(basis[j], T_p) for j in even_idx])
    erhs.append(-peval(g_poly, T_p))
    erows.append([peval(pderiv(basis[j]), T_p) for j in even_idx])
    erhs.append(-peval(pderiv(g_poly), T_p))
    b_even = _solve_square(erows, erhs, len(even_idx))
    if b_even is None:
        return {"ok": False, "why": "even system singular at these parameters"}
    h_lag = [F(0)] * (mU + 1)
    for k, j in enumerate(even_idx):
        h_lag[j] = b_even[k]
    h_poly = from_laguerre(h_lag, alpha)

    # --- f = g + h, normalised to f(0) = 1; G = f / (-(t-T_p)^2)
    U = padd(g_poly, h_poly)
    U0 = peval(U, F(0))
    if U0 == 0:
        return {"ok": False, "why": "f(0) = 0 (g and h both vanish at origin)"}
    U = pscale(U, 1 / U0)
    sq = pmul([F(-T_p), F(1)], [F(-T_p), F(1)])
    rem_check = pdivmod(U, sq)[1]
    if _trim(rem_check):
        return {"ok": False, "why": "f does not vanish doubly at T_p"}
    G = pdivexact(U, pneg(sq))

    cert = StructuredCert(d, beta, T_p, mU, omegas, kappa=2)
    ok, info = certify_structured(cert, G)
    if not ok:
        return {"ok": False, "why": f"certifier: {info.get('why','')[:80]}",
                "info": info}
    out = finish_cert(cert, G, [{"bits": "exact-construction", "ok": True}],
                      time.time() - t0)
    out["construction"] = "ce-direct"
    return out
