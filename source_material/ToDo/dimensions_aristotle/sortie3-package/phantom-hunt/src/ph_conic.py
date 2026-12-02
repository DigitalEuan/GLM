#!/usr/bin/env python3
"""ph_conic.py -- sortie 3: the W2 rung, arbitrary-precision conic solving.

Realisation.  The SDPA-GMP binary itself is not available in this sandbox;
the rung is flown in-house in the same precision class: EXACT rational
arithmetic over GMP integers (fractions.Fraction; mpmath confirmed on the
gmpy2 backend) carries the vertex solve, while a float64 HiGHS LP serves
only as a warm-start scout -- the same division of labour the pipeline has
used since sortie 2 ("floats appear only inside the search; every claim is
rebuilt exactly"), upgraded so that the search's own optimum is an EXACT
rational vertex of the active system rather than a float approximation:

  1. scout:   the grid conic program -- U(0) = 1 and the omega structure as
              equalities; G >= margin on its grid; What >= margin on its
              grid (W rescaled by the exact positive constant K =
              prod omega^2, so margins keep their meaning when the
              published omega's are large; K = 1 reproduces sortie-2's
              semantics exactly); leading-coefficient signs -- solved by
              HiGHS in float64;
  2. refine:  the active rows at the float vertex are re-solved as an EXACT
              rational linear system over the unscaled basis (GMP integers);
  3. rebuild: the exact vertex is reconstructed dyadically and certified by
              exact Sturm sequences (ph_core certify_structured, which
              re-verifies the W-factorisation and every sign condition
              globally) -- the unchanged arbiter.

The certified bound is whatever survives step 3; the exact vertex objective
is reported alongside as the grid-conic optimum the certificate was steered
to.  On certification failure the cutting-plane discipline of sortie 2
applies unchanged: numeric roots of the offending exact polynomial are added
as boosted-margin grid rows and the program is re-scouted.

Anchors from the published construction (CE 2003, Tables 3/4): their
certificates normalise f(0) = fhat(0), which in our variables reads
V(0) = 1 with bound beta^{d/2} -- so a beta ladder around the published
shape with the certified optimum V(0) >= 1 lands at or below the published
six-digit value.
"""
import os, sys, math, time
from fractions import Fraction as F

import numpy as np
from scipy.optimize import linprog

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ph_core as pc
from ph_core import (padd, pmul, pscale, pneg, pderiv, peval, pdivmod,
                     pdivexact, make_grid, _trim)
from ph_lp import (StructuredCert, solve_affine_basis, certify_structured,
                   finish_cert, rat_below, rat_above, FAR_FACTORS, _floats)


# --------------------------------------------------------------- exact vertex

def exact_active_vertex(A_rows, b_rhs, nk):
    """Solve the active system exactly over Q.

    Incremental row-reduced elimination: rows are consumed in the given
    order until rank nk is reached; redundant rows are skipped, an
    inconsistent row aborts.  Returns (c, used_indices) with c the exact
    solution as Fractions, or (None, None).
    """
    M, piv, used = [], [], []
    for idx, (r, b) in enumerate(zip(A_rows, b_rhs)):
        if len(M) == nk:
            break
        row = list(r) + [b]
        for k, p in enumerate(piv):
            if row[p] != 0:
                f = row[p]
                row = [a - f * bb for a, bb in zip(row, M[k])]
        pcol = None
        for col in range(nk):
            if row[col] != 0:
                pcol = col
                break
        if pcol is None:
            if row[nk] != 0:
                return None, None            # inconsistent active system
            continue                          # redundant row
        row = [v / row[pcol] for v in row]
        for k in range(len(M)):
            if M[k][pcol] != 0:
                f = M[k][pcol]
                M[k] = [a - f * bb for a, bb in zip(M[k], row)]
        M.append(row)
        piv.append(pcol)
        used.append(idx)
    if len(M) < nk:
        return None, None
    c = [F(0)] * nk
    for k, col in enumerate(piv):
        c[col] = M[k][nk]
    return c, used


def _grid_vals(poly, grid_float):
    if len(poly) == 0:
        return np.zeros_like(grid_float)
    return np.polyval(poly[::-1], grid_float)


# --------------------------------------------------------------- refined solve

def solve_cert_refined(d, beta_f, m, omegas=(), kappa=2, mgn=1e-7, bits=40,
                       n_fine=46, n_coarse=150, vmax_factor=1.7,
                       max_escalate=5, max_rounds=10, nW_uni=900, t_p=None,
                       beta=None, log=None, time_budget=540.0):
    """structured certificate search with the exact rational vertex refine.

    beta (Fraction) overrides the rationalised Gaussian width; t_p (Fraction)
    overrides the contact T_p.  For published-parameter reproduction the
    driver sweeps beta as a free parameter with T_p = 8*pi*beta (the
    sortie-2 convention): the bound beta^{d/2}/V(0) is then minimised over
    the ladder and the published values are approached from above."""
    t0 = time.time()
    if beta is not None:
        beta = beta if isinstance(beta, F) else F(beta)
    else:
        beta = rat_below(beta_f, 6)
    if t_p is not None:
        T_p = t_p if isinstance(t_p, F) else rat_above(float(t_p), 5)
    else:
        T_p = rat_below(8 * math.pi * float(beta), 5)
    if T_p > 8 * math.pi * float(beta) * (1 + 1e-12):
        return {"ok": False,
                "why": "invalid structure: T_p > 8*pi*beta (contact beyond "
                       "the min-distance-2 radius)"}
    omegas = [o if isinstance(o, F) else rat_below(o, 5) for o in omegas]
    # K = prod(omega^2): exact positive constant rescaling the W-side so the
    # scout margins keep their meaning when the omega's are large.
    K = F(1)
    for om in omegas:
        K *= om * om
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

    om_max = max([float(o) for o in omegas], default=0.0)
    Vmax_ex = max(F(math.ceil(vmax_factor * float(T_p) * 100), 100), F(55),
                  F(math.ceil(1.15 * om_max * 100), 100))
    Vmax = float(Vmax_ex)
    degc = m - 2
    far_ex = [Vmax_ex * F(int(f * 10), 10) for f in FAR_FACTORS]
    far = [float(x) for x in far_ex]
    far_norm = np.array(far) ** degc

    def dual_of(v):
        U = cert.U_of(v)
        V, a = cert.V_of(U)
        return V

    def W_of(v):
        """K-rescaled quotient W = K * V / prod (t-omega)^2 (exact)."""
        U = cert.U_of(v)
        V, a = cert.V_of(U)
        W = V
        for om in omegas:
            W, rem = pdivmod(W, pmul([F(-om), F(1)], [F(-om), F(1)]))
            if _trim(rem):
                return None
        return None if W is None else [K * c for c in W]

    baseG = set(make_grid(T_p, Vmax_ex, n_fine, n_coarse))
    baseW = set(Vmax_ex * F(i, nW_uni) for i in range(nW_uni + 1))
    cuts_G, cuts_V = [], []
    best_fail = None

    # exact rational basis scaling (sortie-2 discipline): normalise columns
    # by their NEAR-grid maxima (far field excluded -- including it crushes
    # the near rows and makes the scout LP spuriously infeasible).
    gridG_0 = np.array([float(x) for x in sorted(baseG)])
    gridW_0 = np.array([float(Vmax_ex * F(i, nW_uni))
                        for i in range(0, nW_uni + 1, 8)])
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

    for rnd in range(max_rounds):
        if time.time() - t0 > time_budget:
            break
        gG = sorted(baseG | {F(int(x * 100), 100) for x in cuts_G})
        gV = sorted(baseW | {F(int(x * 100), 100) for x in cuts_V})
        nG, nW = len(gG), len(gV)

        U_p = cert.U_of(g_part)
        V_p, _ = cert.V_of(U_p)
        W_p = W_of(g_part)
        if W_p is None:
            return {"ok": False, "why": "affine part violates omega structure"}

        nk = len(basis0)
        V0_rows, lcG_rows, lcW_rows, Wk = [], [], [], []
        for v in basis0:
            W = W_of(v)
            Wk.append(W)
            V0_rows.append(float(peval(dual_of(v), F(0))) / float(K))
            vv = _trim(v)
            lcG_rows.append(vv[-1] if vv else F(0))
            wv = _trim(W)
            lcW_rows.append(wv[-1] if wv else F(0))
        obj_rows = V0_rows
        V0_part = peval(V_p, F(0)) / K
        gp_t, Wp_t = _trim(g_part), _trim(W_p)
        lcG_p = gp_t[-1] if gp_t else F(0)
        lcW_p = Wp_t[-1] if Wp_t else F(0)
        scG = max([abs(float(v)) for v in lcG_rows] + [abs(float(lcG_p)), 1e-12])
        scW = max([abs(float(v)) for v in lcW_rows] + [abs(float(lcW_p)), 1e-12])

        def row_coeffs(kind, x):
            if kind == "G":
                return [peval(v, x) for v in basis0]
            return [peval(W, x) for W in Wk]

        gridG_f = np.array([float(x) for x in gG] + far)
        gridW_f = np.array([float(x) for x in gV] + far)
        G_cols = [_floats(list(v) + [F(0)] * max(0, degc + 1 - len(v)))
                  for v in basis0]
        W_cols = [_floats(list(W) + [F(0)] * max(0, degc + 1 - len(W)))
                  for W in Wk]
        Gm = np.column_stack([np.polyval(G_cols[k][::-1], gridG_f)
                              for k in range(nk)])
        Wm = np.column_stack([np.polyval(W_cols[k][::-1], gridW_f)
                              for k in range(nk)])
        Gp_v = _grid_vals(_floats(list(g_part) + [F(0)] * max(0, degc + 1 - len(g_part))), gridG_f)
        Wp_v = _grid_vals(_floats(list(W_p) + [F(0)] * max(0, degc + 1 - len(W_p))), gridW_f)
        lcG_f = np.array([float(v) for v in lcG_rows])
        lcW_f = np.array([float(v) for v in lcW_rows])

        cutG_mask = np.array([x not in baseG for x in gG])
        cutW_mask = np.array([x not in baseW for x in gV])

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
        # pass-1 (no margins), then pass-2 with the sortie-2 floor ladder.
        res = lp([0.0] * nG, [0.0] * nW)
        if not res.success:
            res = lp([0.0] * nG, [0.0] * nW, use_lc=False)
            if not res.success:
                return {"ok": False, "why": f"pass-1 LP: {res.message}",
                        "round": rnd}
        c0 = res.x
        Gs = np.abs(Gp_v[:nG] + Gm[:nG] @ c0)
        Ws = np.abs(Wp_v[:nW] + Wm[:nW] @ c0)
        v0_scale = max(abs(float(V0_part)), 1.0)
        res = None
        for floorG, floorW in ((3e-4, 5e-4), (3e-6, 5e-6), (0.0, 0.0)):
            mgnG = np.where(cutG_mask, np.maximum(2e-3 * v0_scale, mgn * Gs),
                            np.maximum(floorG * v0_scale, mgn * Gs))
            mgnW = np.where(cutW_mask, np.maximum(2e-2 * v0_scale, mgn * Ws),
                            np.maximum(floorW * v0_scale, mgn * Ws))
            res = lp(mgnG, mgnW)
            if res.success:
                break
            res = lp(mgnG, mgnW, use_lc=False)
            if res.success:
                break
        if not res.success:
            return {"ok": False, "why": f"pass-2 LP: {res.message}",
                    "round": rnd}
        cvals = res.x

        # ---------- EXACT VERTEX REFINE (the W2 rung proper) ----------
        slackG = (Gp_v[:nG] + Gm[:nG] @ cvals) - mgnG[:nG]
        slackW = (Wp_v[:nW] + Wm[:nW] @ cvals) - mgnW[:nW]
        absG = np.maximum(np.abs(Gp_v[:nG] + Gm[:nG] @ cvals), 1e-12)
        absW = np.maximum(np.abs(Wp_v[:nW] + Wm[:nW] @ cvals), 1e-12)
        relG = slackG / absG
        relW = slackW / absW
        lcG_val = float(lcG_p) + float(lcG_f @ cvals)
        lcW_val = float(lcW_p) + float(lcW_f @ cvals)
        cands = ([(relG[i], "G", i) for i in np.argsort(relG)[:2 * nk]] +
                 [(relW[i], "W", i) for i in np.argsort(relW)[:2 * nk]] +
                 [(abs(lcG_val - 1e-4 * scG) / max(abs(lcG_val), 1e-12), "LC", None),
                  (abs(lcW_val - 1e-4 * scW) / max(abs(lcW_val), 1e-12), "LW", None)])
        cands.sort(key=lambda t: t[0])

        def mgn_exact(val):
            return F(int(math.ceil(val * 2 ** 24)), 2 ** 24)

        A_rows, b_rhs = [], []
        for _key, kind, i in cands:
            if kind == "G":
                x = gG[i]
                coef = row_coeffs("G", x)
                b = mgn_exact(mgnG[i]) - peval(g_part, x)
            elif kind == "W":
                x = gV[i]
                coef = row_coeffs("W", x)
                b = mgn_exact(mgnW[i]) - peval(W_p, x)
            elif kind == "LC":
                coef = list(lcG_rows)
                b = F(int(math.ceil(1e-4 * scG * 2 ** 24)), 2 ** 24)
            else:
                coef = list(lcW_rows)
                b = F(int(math.ceil(1e-4 * scW * 2 ** 24)), 2 ** 24)
            A_rows.append(coef)
            b_rhs.append(b)

        c_ex, used = exact_active_vertex(A_rows, b_rhs, nk)
        refined = c_ex is not None
        target = c_ex if refined else \
            [F(int(round(v * 2 ** bits)), 2 ** bits) for v in cvals]

        g = None
        for e in range(max_escalate + 1):
            bits_try = bits + 12 * e
            sc = F(2) ** bits_try
            cs = [F(int(round(v * sc)), sc) for v in target]
            g = list(g_part)
            for k in range(nk):
                g = padd(g, pscale(basis0[k], cs[k]))
            ok, info = certify_structured(cert, g)
            if ok:
                out = finish_cert(cert, g,
                                  [{"bits": bits_try, "ok": True, "round": rnd,
                                    "refined": refined}],
                                  time.time() - t0)
                J_ex = (peval(V_p, F(0)) +
                        sum(cs[k] * peval(dual_of(basis0[k]), F(0))
                            for k in range(nk)))
                out["V0_lp_exact"] = str(J_ex)
                out["round"] = rnd
                out["refined"] = refined
                return out
            best_fail = {"why": info.get("why", ""), "round": rnd,
                         "bits": bits_try}
            if e == max_escalate:
                break
        # cutting plane: numeric roots of the exact polys as new cut points
        U = cert.U_of(g)
        V, _ = cert.V_of(U)
        W = V
        for om in omegas:
            W, rem = pdivmod(W, pmul([F(-om), F(1)], [F(-om), F(1)]))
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
