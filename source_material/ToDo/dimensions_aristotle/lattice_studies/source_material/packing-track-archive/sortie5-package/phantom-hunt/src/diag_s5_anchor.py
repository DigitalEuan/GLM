#!/usr/bin/env python3
"""diag_s5_anchor.py -- why does the six-contact anchor scout LP fail?"""
import os, sys, math, time
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ph_s5
import ph_core as pc
from ph_core import padd, pmul, pscale, pneg, pderiv, peval, pdivmod, pdivexact, make_grid, _trim
from ph_lp import StructuredCert, FAR_FACTORS, _floats
from ph_s5 import condition_rows_fast, bareiss_affine_basis, peval_fast, _grid_vals
from sortie5_sixcontact import ANCHOR_B, CE_Z6, omega_list, tp_down

def diag(m, zf=1.0, beta=ANCHOR_B, t_p=None, verb=True):
    t_p = t_p or tp_down(beta)
    omegas = omega_list(zf)
    cert = StructuredCert(23, beta, t_p, m, omegas, kappa=2)
    n = m - 1
    eq_rows, curv = condition_rows_fast(cert)
    try:
        g_part, basis0 = bareiss_affine_basis([r for r, _ in eq_rows],
                                              [b for _, b in eq_rows], n)
    except RuntimeError as e:
        print(f"m={m} z={zf}: structure INCONSISTENT: {e}")
        return
    nk = len(basis0)
    K = F(1)
    for om in omegas: K *= om*om
    print(f"m={m} z={zf}: nk={nk}  K~1e{math.log10(float(K)):.1f}")
    if verb:
        # curvature of the affine part at each omega (touch from above?)
        for i, om in enumerate(omegas):
            U = cert.U_of(g_part)
            V, _ = cert.V_of(U)
            V2 = pneg(pderiv(pderiv(V)))
            print(f"   affine part V''({float(om):.2f}) = {float(peval(pderiv(pderiv(V)), om)):.3e}")
    om_max = max(float(o) for o in omegas)
    Vmax_ex = max(F(math.ceil(1.7*float(t_p)*100),100), F(55), F(math.ceil(1.15*om_max*100),100))
    Vmax = float(Vmax_ex)
    degc = m - 2
    far_ex = [Vmax_ex*F(int(f*10),10) for f in FAR_FACTORS]
    far = [float(x) for x in far_ex]
    far_norm = np.array(far)**degc

    def W_of(v):
        U = cert.U_of(v); V, a = cert.V_of(U); W = V
        for om in omegas:
            W, rem = pdivmod(W, pmul([F(-om),F(1)],[F(-om),F(1)]))
            if _trim(rem): return None
        return [K*c for c in W]

    baseG = set(make_grid(t_p, Vmax_ex, 46, 150))
    gridG = np.array([float(x) for x in sorted(baseG)])
    gridW = np.array([Vmax*i/1100 for i in range(1101)])
    # column scaling
    Gc, Wc, obj = [], [], []
    okb = True
    for v in basis0:
        W = W_of(v)
        if W is None: okb = False; break
        U = cert.U_of(v); V, _ = cert.V_of(U)
        obj.append(float(peval(V, F(0)))/float(K))
        Gc.append(_floats(v)); Wc.append(_floats(W))
    if not okb:
        print(f"m={m} z={zf}: basis violates omega structure"); return
    scales = []
    for k in range(nk):
        g1 = np.abs(np.polyval(Gc[k][::-1], gridG)).max()
        w1 = np.abs(np.polyval(Wc[k][::-1], gridW)).max()
        s = max(float(g1), float(w1), 1.0)*1.01
        scales.append(F(int(math.ceil(s*10)),10))
    Gc = [Gc[k]/float(scales[k]) for k in range(nk)]
    Wc = [Wc[k]/float(scales[k]) for k in range(nk)]
    obj = [obj[k]/float(scales[k]) for k in range(nk)]
    Gm = np.column_stack([np.polyval(Gc[k][::-1], gridG) for k in range(nk)])
    Wm = np.column_stack([np.polyval(Wc[k][::-1], gridW) for k in range(nk)])
    gp_f = _floats(g_part); Wp = W_of(g_part)
    Gp_v = _grid_vals(gp_f, gridG)
    Wp_v = _grid_vals(_floats(Wp), gridW)
    lcG = [c[-1] if (c:=_trim(v)) else F(0) for v in basis0]
    lcW = [c[-1] if (c:=_trim(W_of(v))) else F(0) for v in basis0]
    lcG_p = _trim(g_part)[-1] if _trim(g_part) else F(0)
    lcW_p = _trim(Wp)[-1] if _trim(Wp) else F(0)
    scG = max([abs(float(v)) for v in lcG]+[abs(float(lcG_p)),1e-12])
    scW = max([abs(float(v)) for v in lcW]+[abs(float(lcW_p)),1e-12])

    def lp(lc=True, gside=True, wside=True):
        blocks = []
        if gside:
            A = -Gm; b = Gp_v
            s = np.abs(A).max(axis=1); s[s==0]=1.0
            blocks.append((A/s[:,None], b/s))
        if wside:
            A = -Wm; b = Wp_v
            s = np.abs(A).max(axis=1); s[s==0]=1.0
            blocks.append((A/s[:,None], b/s))
        if lc:
            blocks.append((-np.array([float(v) for v in lcG])[None,:], np.array([float(lcG_p)-1e-4*scG])))
            blocks.append((-np.array([float(v) for v in lcW])[None,:], np.array([float(lcW_p)-1e-4*scW])))
        Aub = np.vstack([A for A,_ in blocks]); bub = np.concatenate([b for _,b in blocks])
        return linprog([-o for o in obj], A_ub=Aub, b_ub=bub, bounds=[(-1e7,1e7)]*nk, method="highs")

    for tag, kw in (("full", {}), ("no-lc", {"lc": False}),
                    ("G-only", {"lc": False, "wside": False}),
                    ("W-only", {"lc": False, "gside": False})):
        r = lp(**kw)
        st = "OK obj=%.4g" % (-r.fun) if (r.success and r.fun is not None) else f"status={r.status} ({r.message[:40]})"
        print(f"   pass-1 [{tag:7s}]: {st}")
    # where does G dip on the grid for the max-V0 G-only solution?
    r = lp(lc=False, wside=False)
    if r.success:
        c0 = r.x
        Gv = Gp_v + Gm @ c0
        j = int(np.argmin(Gv))
        print(f"   G-only: min G on grid = {Gv[j]:.4g} at t={gridG[j]:.3f} (T_p={float(t_p):.3f}); V0 obj = {-r.fun:.6g}")
    r = lp(lc=False)
    if r.success:
        c0 = r.x
        Wv = Wp_v + Wm @ c0
        j = int(np.argmin(Wv))
        print(f"   G+W:   min W on grid = {Wv[j]:.4g} at t={gridW[j]:.3f}; obj = {-r.fun:.6g}")

if __name__ == "__main__":
    for m in (25, 27):
        diag(m)
    print("--- z arms at m=27 ---")
    for zf in (0.94, 0.97, 1.03, 1.06):
        diag(27, zf=zf, verb=False)
