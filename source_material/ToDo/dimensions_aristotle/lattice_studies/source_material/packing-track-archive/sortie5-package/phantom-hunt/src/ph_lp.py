#!/usr/bin/env python3
"""ph_lp.py -- GATE B: prescribed-root structured LP and exact rational
reconstruction (protocol step 1: reproduce published Cohn-Elkies bounds).

THEOREM (Cohn-Elkies, as quoted in Viazovska's d=8 paper, Thm 2 -- verified
against work/refs_src/viaz_d8.txt).  If f is admissible, f(x) <= 0 for
||x|| >= 1 and fhat(y) >= 0 for ALL y, then every sphere packing in R^d has
density  delta <= f(0)/fhat(0) * Vol B_d(1/2).  At the min-distance-2
normalisation (f <= 0 off ||x|| >= 2, radius-one spheres) the centre-density
form reads

    Delta <= f(0)/fhat(0) = beta^{d/2} / V(0),

with f = e^{-pi beta|x|^2} U(2 pi beta|x|^2), U(0) = 1, and
fhat(y) = beta^{-d/2} e^{-pi|y|^2/beta} V(2 pi|y|^2/beta),
V(t) = sum_j (-1)^j a_j L_j^(d/2-1)(t), a = Laguerre coefficients of U.

CERTIFICATE STRUCTURE (protocol step 3 -- even-multiplicity roots):
    U(t) = -(t - T_p)^2 G(t),   G in Q[t],  T_p in Q, T_p <= 8 pi beta,
so the contact with the packing radius is an EXACT double root and
U <= 0 off ||x|| >= r  <=>  G >= 0 on [T_p, oo)  with r^2 = T_p/(2 pi beta) <= 4.
The dual side requires V >= 0 on [0, oo); the sharp-style certificates
additionally have interior DOUBLE ZEROS of V at the dual minimal shell of the
target lattice, t = 2 pi beta * lambda*_min, which we prescribe as exact
rational double-root conditions V(omega) = V'(omega) = 0.

PARITY LAW.  G > 0 on a half-line forces lc(G) > 0; then lc(V) =
(-1)^{m+1} lc(G), so V >= 0 everywhere is possible only for ODD degree m.
(The first sortie's degree ladder silently mixed parities.)

WALL REMEDIES CARRIED OVER: scaled rational bases (no load-bearing dropped
entries), two-pass margins above rationalisation fuzz, far-field sign rows
normalised by t^{m-2}, exact dyadic reconstruction, exact Sturm verdicts.
"""
import os, sys, math, time
from fractions import Fraction as F

import numpy as np
from scipy.optimize import linprog

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ph_core import (padd, psub, pmul, pscale, pneg, pderiv, peval,
                     pdivmod, pdivexact, to_laguerre, from_laguerre,
                     certify_positive_halfline, multiplicity_audit,
                     count_roots_open, bound_square, make_grid, _trim)


def rat_below(x, places=5):
    return F(int(math.floor(x * 10 ** places)), 10 ** places)


def rat_above(x, places=5):
    return F(int(math.ceil(x * 10 ** places)), 10 ** places)


def _floats(poly):
    return np.array([float(c) for c in poly], dtype=float)


def _grid_vals(poly, grid_float):
    c = _floats(poly)
    if len(c) == 0:
        return np.zeros_like(grid_float)
    return np.polyval(c[::-1], grid_float)


def _mpf(q):
    import mpmath as mp
    return mp.mpf(q.numerator) / mp.mpf(q.denominator)


class StructuredCert:
    """U(t) = -(t-T_p)^2 G(t); V = alternating dual with prescribed double
    zeros at omegas (possibly empty)."""

    def __init__(self, d, beta, T_p, m, omegas=(), kappa=2):
        self.d = d
        self.beta, self.T_p = F(beta), F(T_p)
        self.m = m
        self.omegas = [F(o) for o in omegas]
        self.kappa = kappa                 # contact multiplicity at T_p (1 or 2)
        self.alpha = F(d, 2) - 1
        self.sq = pmul([F(-self.T_p), F(1)], [F(-self.T_p), F(1)])   # (t-T_p)^2
        self.neg_sq = pneg(self.sq)
        self.lin = [F(-self.T_p), F(1)]                              # (t-T_p)

    def U_of(self, g):
        if self.kappa == 2:
            return pmul(self.neg_sq, g)      # -(t-T_p)^2 g
        return pmul(self.lin, g)             # (t-T_p) g

    def V_of(self, U):
        a = to_laguerre(U, self.alpha)
        V = from_laguerre([((-1) ** j) * a[j] for j in range(len(a))], self.alpha)
        return V, a

    def condition_rows(self):
        """exact rows on g (len m-1):  g_0 = -1/T_p^2 ; V(om)=V'(om)=0.
        Returns (eq_rows, eq_rhs, ineq_rows) with ineq_rows the curvature
        conditions V''(om) >= 0 (touch from above, enforced with margin in LP)."""
        n = self.m - 1
        rows = []
        r0 = [F(0)] * n
        r0[0] = F(1)
        # U(0) = 1:  kappa=2 -> U(0) = -T_p^2 g_0 ;  kappa=1 -> U(0) = -T_p g_0
        if self.kappa == 2:
            rows.append((r0, -F(1) / (self.T_p ** 2)))
        else:
            rows.append((r0, -F(1) / self.T_p))
        curv = []
        for om in self.omegas:
            for deriv in (False, True):
                row = []
                for k in range(n):
                    e = [F(0)] * n
                    e[k] = F(1)
                    U = self.U_of(e)
                    V, _ = self.V_of(U)
                    if deriv:
                        V = pderiv(V)
                    row.append(peval(V, om))
                rows.append((row, F(0)))
            row2 = []
            for k in range(n):
                e = [F(0)] * n
                e[k] = F(1)
                U = self.U_of(e)
                V, _ = self.V_of(U)
                V2 = pderiv(pderiv(V))
                row2.append(peval(V2, om))
            curv.append(row2)
        return rows, curv


def solve_affine_basis(rows, rhs, n):
    """exact particular solution + nullspace basis of rows*g == rhs."""
    A = [list(r) for r in rows]
    b = list(rhs)
    m_rows = len(A)
    M = [A[i] + [b[i]] for i in range(m_rows)]
    piv = []
    row = 0
    for col in range(n):
        sel = None
        for i in range(row, m_rows):
            if M[i][col] != 0:
                sel = i
                break
        if sel is None:
            continue
        M[row], M[sel] = M[sel], M[row]
        pv = M[row][col]
        M[row] = [v / pv for v in M[row]]
        for i in range(m_rows):
            if i != row and M[i][col] != 0:
                f = M[i][col]
                M[i] = [a - f * bb for a, bb in zip(M[i], M[row])]
        piv.append(col)
        row += 1
        if row == m_rows:
            break
    for i in range(row, m_rows):
        if all(v == 0 for v in M[i][:n]) and M[i][n] != 0:
            raise RuntimeError("structural conditions inconsistent")
    free = [c for c in range(n) if c not in piv]
    g_part = [F(0)] * n
    for i, col in enumerate(piv):
        g_part[col] = M[i][n]
    basis = []
    for fc in free:
        v = [F(0)] * n
        v[fc] = F(1)
        for i, col in enumerate(piv):
            v[col] = -M[i][fc]
        basis.append(v)
    return g_part, basis


# ---------------------------------------------------------------- certification

def certify_structured(cert, g):
    """exact certification.
    U-side: U = -(t-T_p)^2 G (structural), G > 0 on [T_p, oo).
    V-side: V = prod (t-omega)^2 * W (structural for prescribed zeros),
            W >= 0 on [0, oo)  <=>  W(0) > 0 and no distinct roots in (0,oo)
            and lc(W) > 0.  For omegas=[]: W := V."""
    info = {}
    U = cert.U_of(g)
    V, a = cert.V_of(U)
    U0 = peval(U, F(0))
    V0 = peval(V, F(0))
    if U0 != 1:
        return False, {"why": f"U(0) = {float(U0)} != 1"}
    if V0 <= 0:
        return False, {"why": f"V(0) = {float(V0)} <= 0"}
    info["U0"], info["V0"] = str(U0), str(V0)
    # ---- U side: U = (t-T_p)^kappa * g;  need U <= 0 on [T_p, oo)
    #      kappa=2: g > 0 there (double contact);  kappa=1: g < 0 (crossing)
    mult, tay = multiplicity_audit(U, cert.T_p)
    if mult != cert.kappa:
        return False, {"why": f"U contact at T_p: mult={mult} != kappa={cert.kappa}"}
    if cert.kappa == 2 and tay >= 0:
        return False, {"why": f"U double contact touches from above (tay={float(tay):.3e})"}
    if cert.kappa == 1 and tay >= 0:
        return False, {"why": f"U crossing slope wrong (g(T_p)={float(tay):.3e} >= 0)"}
    info["U_contact"] = {"mult": mult, "taylor_sign": "neg"}
    if cert.kappa == 2:
        G = pdivexact(pneg(U), cert.sq)       # = g
    else:
        G = pneg(g)
    okG, iG = certify_positive_halfline(G, cert.T_p)
    if not okG:
        return False, {"why": f"G-side: {iG['why']}"}
    info["G"] = iG
    # ---- V side: structural factorisation
    W = V
    for om in cert.omegas:
        sq_om = pmul([F(-om), F(1)], [F(-om), F(1)])
        W, rem = pdivmod(W, sq_om)
        if _trim(rem):
            return False, {"why": f"V does not vanish to order 2 at omega={float(om)}"}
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


# ---------------------------------------------------------------- LP solve

FAR_FACTORS = (1.5, 2.2, 3.2, 4.7, 7.0, 10.5, 16.0, 24.0)


def solve_cert(d, beta_f, m, omegas=(), kappa=2, mgn=1e-7, bits=30,
               n_fine=46, n_coarse=150, vmax_factor=1.7, max_escalate=3,
               max_rounds=12, log=None, t_p=None, nW_uni=900):
    """one structured certificate search (with cutting-plane refinement).

    Structure: U = -(t-T_p)^2 G  (T_p = largest 5-dec rational <= 8*pi*beta);
               V = prod(t-omega)^2 * W  (W := V when omegas=[]).
    LP:        maximise V(0) s.t. G >= mgn on its grid, W >= mgn on its grid,
               leading-coefficient signs; exact reconstruction; exact Sturm.
    Cuts:      on certification failure the numeric roots of W (and G) are
               added to the grids as boosted-margin points and the LP is
               re-solved; typically converges in a few rounds.
    Sortie-3 extensions (backward compatible): t_p overrides the contact
    T_p (Fraction or float, must satisfy T_p <= 8*pi*beta for validity);
    nW_uni sizes the uniform W-grid.
    """
    t0 = time.time()
    beta = rat_below(beta_f, 6)
    if t_p is not None:
        T_p = t_p if isinstance(t_p, F) else rat_above(float(t_p), 5)
    else:
        T_p = rat_below(8 * math.pi * float(beta), 5)
    omegas = [o if isinstance(o, F) else rat_below(o, 5) for o in omegas]
    cert = StructuredCert(d, beta, T_p, m, omegas, kappa=kappa)
    n = m - 1
    try:
        eq_rows, _curv = cert.condition_rows()
        g_part, basis0 = solve_affine_basis([r for r, _ in eq_rows],
                                            [b for _, b in eq_rows], n)
    except RuntimeError as e:
        return {"ok": False, "why": f"structure: {e}"}
    if not basis0:
        return {"ok": False, "why": "no free parameters"}

    Vmax = max(vmax_factor * float(T_p), 55.0)
    degc = m - 2
    far = np.array([Vmax * f for f in FAR_FACTORS])
    far_norm = far ** degc

    # exact quotient operator: g -> W (V / prod (t-omega)^2)
    def W_of_g(gv):
        U = cert.U_of(gv)
        V, a = cert.V_of(U)
        W = V
        for om in omegas:
            sq_om = pmul([F(-om), F(1)], [F(-om), F(1)])
            W, rem = pdivmod(W, sq_om)
            if _trim(rem):
                return None
        return W

    cuts_G, cuts_V = [], []          # float cut points from failed rounds
    best_fail = None
    for rnd in range(max_rounds):
        gG = [float(x) for x in make_grid(float(T_p), Vmax, n_fine, n_coarse)]
        gV = [Vmax * i / nW_uni for i in range(nW_uni + 1)]
        gG = sorted(set(gG) | set(cuts_G))
        gV = sorted(set(gV) | set(cuts_V))
        grid_G_near = np.array(gG)
        grid_W_near = np.array(gV)
        grid_G_f = np.concatenate([grid_G_near, far])
        grid_W_f = np.concatenate([grid_W_near, far])
        nG, nW = len(grid_G_near), len(grid_W_near)

        U_p = cert.U_of(g_part)
        V_p, _a_p = cert.V_of(U_p)
        W_p = W_of_g(g_part)
        if W_p is None:
            return {"ok": False, "why": "affine part violates the omega structure"}
        obj0 = float(peval(V_p, F(0)))
        Gp_sign = -1.0 if cert.kappa == 1 else 1.0

        G_cols, W_cols, obj_rows, Ht = [], [], [], []
        ok_basis = True
        for v in basis0:
            U = cert.U_of(v)
            V, _ = cert.V_of(U)
            W = W_of_g(v)
            if W is None:
                ok_basis = False
                break
            obj_rows.append(float(peval(V, F(0))))
            Ht.append(v)
            W_cols.append(_floats(W))
            if cert.kappa == 2:
                G_cols.append(_floats(v))          # constraint poly: g  >= mgn
            else:
                G_cols.append(_floats(pneg(v)))    # constraint poly: -g >= mgn
        if not ok_basis:
            return {"ok": False, "why": "basis violates the omega structure"}

        nk = len(Ht)
        scales = []
        for k in range(nk):
            g1 = np.abs(np.polyval(G_cols[k][::-1], grid_G_near)).max()
            w1 = np.abs(np.polyval(W_cols[k][::-1], grid_W_near)).max()
            s = max(g1, w1, 1.0) * 1.01
            scales.append(F(int(math.ceil(s * 10)), 10))
        Ht = [pscale(Ht[k], 1 / scales[k]) for k in range(nk)]
        G_cols = [G_cols[k] / float(scales[k]) for k in range(nk)]
        W_cols = [W_cols[k] / float(scales[k]) for k in range(nk)]
        obj_rows = [obj_rows[k] / float(scales[k]) for k in range(nk)]

        Gm = np.column_stack([np.polyval(G_cols[k][::-1], grid_G_f) for k in range(nk)])
        Wm = np.column_stack([np.polyval(W_cols[k][::-1], grid_W_f) for k in range(nk)])
        Gp_v = Gp_sign * _grid_vals(g_part, grid_G_f)
        Wp_v = _grid_vals(W_p, grid_W_f)

        def lc_of(vec):
            return float(vec[len(vec) - 1]) if len(vec) else 0.0
        # leading coefficients live at index deg: G has deg <= m-2, W <= m-2*len(o)-...
        # use the top of each coefficient array robustly:
        def lc_arr(arr):
            return float(arr[-1]) if len(arr) else 0.0
        lcG_rows = [lc_arr(G_cols[k]) for k in range(nk)]
        lcW_rows = [lc_arr(W_cols[k]) for k in range(nk)]
        lcG_p = lc_arr(_floats(g_part))
        lcW_p = lc_arr(_floats(W_p))
        scG = max([abs(v) for v in lcG_rows] + [abs(lcG_p), 1e-12])
        scW = max([abs(v) for v in lcW_rows] + [abs(lcW_p), 1e-12])

        cutG_mask = np.zeros(nG, dtype=bool)
        cutW_mask = np.zeros(nW, dtype=bool)
        knownG = set(float(x) for x in make_grid(float(T_p), Vmax, n_fine, n_coarse))
        knownW = set(float(x) for x in make_grid(0.0, Vmax, n_fine, n_coarse))
        for i, x in enumerate(gG):
            if x not in knownG:
                cutG_mask[i] = True
        for i, x in enumerate(gV):
            if x not in knownW:
                cutW_mask[i] = True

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
                blocks.append((-np.array(lcG_rows)[None, :],
                               np.array([lcG_p - lc_mgn * scG])))
                blocks.append((-np.array(lcW_rows)[None, :],
                               np.array([lcW_p - lc_mgn * scW])))
            Aub = np.vstack([A for A, _ in blocks])
            bub = np.concatenate([b for _, b in blocks])
            return linprog([-o for o in obj_rows], A_ub=Aub, b_ub=bub,
                           bounds=[(-1e6, 1e6)] * nk, method="highs")

        mgn_far = 1e-7
        res = lp([0.0] * nG, [0.0] * nW)
        if not res.success:
            res = lp([0.0] * nG, [0.0] * nW, use_lc=False)
            if not res.success:
                return {"ok": False, "why": f"pass-1 LP: {res.message}",
                        "round": rnd}
        c0 = res.x
        Gs = np.abs(Gp_v[:nG] + Gm[:nG] @ c0)
        Ws = np.abs(Wp_v[:nW] + Wm[:nW] @ c0)
        v0_scale = max(abs(obj0), 1.0)
        mgnG = np.where(cutG_mask, np.maximum(2e-3 * v0_scale, mgn * Gs),
                        np.maximum(3e-4 * v0_scale, mgn * Gs))
        mgnW = np.where(cutW_mask, np.maximum(2e-2 * v0_scale, mgn * Ws),
                        np.maximum(5e-4 * v0_scale, mgn * Ws))
        res = lp(mgnG, mgnW)
        if not res.success:
            res = lp(mgnG, mgnW, use_lc=False)
            if not res.success:
                return {"ok": False, "why": f"pass-2 LP: {res.message}",
                        "round": rnd}
        cvals = res.x

        for e in range(max_escalate + 1):
            bits_try = bits + 12 * e
            cs = [F(int(round(v * 2 ** bits_try)), 2 ** bits_try) for v in cvals]
            g = list(g_part)
            for k in range(nk):
                g = padd(g, pscale(Ht[k], cs[k]))
            ok, info = certify_structured(cert, g)
            if ok:
                return finish_cert(cert, g, [{"bits": bits_try, "ok": True,
                                              "round": rnd}],
                                   time.time() - t0)
            best_fail = {"why": info.get("why", ""), "round": rnd,
                         "bits": bits_try}
            if e == max_escalate:
                break
        # cutting plane: locate violations numerically on the exact polys
        U = cert.U_of(g)
        V, _ = cert.V_of(U)
        W = W_of_g(g)
        G = pdivexact(pneg(U), cert.sq) if cert.kappa == 2 else pneg(g)
        for poly, store, lo in ((W, cuts_V, 0.0), (G, cuts_G, float(T_p))):
            if poly is None or not _trim(poly):
                continue
            rts = np.roots(_floats(poly)[::-1])
            for z in rts:
                if abs(z.imag) < 1e-6 * max(1.0, abs(z.real)):
                    x = float(z.real)
                    if x > lo + 1e-6 and x < Vmax * 1.2 and np.isfinite(x):
                        store.append(round(x, 4))
        cuts_G, cuts_V = sorted(set(cuts_G))[:40], sorted(set(cuts_V))[:40]
        if log:
            log(f"    round {rnd}: cut -> {best_fail['why'][:52]}"
                f" (+{len(cuts_G)}G/+{len(cuts_V)}W pts)")
    return {"ok": False, "why": best_fail["why"] if best_fail else "no rounds",
            "rounds": max_rounds, "time": time.time() - t0}


def finish_cert(cert, g, attempts, dt):
    import mpmath as mp
    mp.mp.dps = 40
    d, beta, T_p = cert.d, cert.beta, cert.T_p
    U = cert.U_of(g)
    V, a = cert.V_of(U)
    V0 = peval(V, F(0))
    # Delta <= beta^{d/2} / V(0)   =>   Delta^2 <= beta^d / V(0)^2  in Q
    sq = F(beta) ** d / (V0 ** 2)
    delta = mp.sqrt(_mpf(sq))
    two_pi = 2 * mp.pi
    r2 = _mpf(T_p) / (two_pi * _mpf(beta))       # certified r^2 (<= 4)
    return {
        "ok": True, "d": d, "beta": beta, "T_p": T_p, "m": cert.m,
        "kappa": cert.kappa, "omegas": cert.omegas,
        "g": g, "U": U, "V": V, "a_laguerre": a, "V0": V0,
        "bound_square": sq, "bound": delta, "r2": r2,
        "attempts": attempts, "time": dt,
    }
