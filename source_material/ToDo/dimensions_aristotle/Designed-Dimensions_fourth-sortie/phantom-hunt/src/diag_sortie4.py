#!/usr/bin/env python3
"""diag_sortie4.py -- diagnostic: G(T_p) sign behaviour across the exact
z-scan at the control dimensions; locates the contact-flip loci."""
import os, sys, math
from fractions import Fraction as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ph_core as pc
from ph_core import peval, pdivmod, pneg, pdivexact, multiplicity_audit, _trim
from ph_lp import rat_below
import ph_cecon as ce

CE_TP8 = F(1256674, 100000)
CE_OM8 = [F(z, 100) for z in (2514, 3774, 5050, 6408, 7903, 9937)]

def ce_beta(tp):
    import mpmath as mp
    mp.mp.dps = 40
    x = mp.mpf(tp.numerator) / mp.mpf(tp.denominator) / (8 * mp.pi)
    return F(int(mp.ceil(x * mp.mpf(10**6))) + 1, 10**6)

def probe(d, tp, oms, beta, label):
    """rebuild the construction and report G(T_p) sign without certifying."""
    mU = 27
    alpha = F(d, 2) - 1
    basis = [pc.laguerre_coeffs(j, alpha) for j in range(mU + 1)]
    odd_idx = list(range(1, mU + 1, 2))
    even_idx = list(range(0, mU + 1, 2))
    orows = []
    orows.append([((-1) ** j) * peval(basis[j], F(0)) for j in odd_idx])
    for om in oms:
        orows.append([((-1) ** j) * peval(basis[j], om) for j in odd_idx])
        orows.append([((-1) ** j) * peval(pderiv_om(basis[j]), om) for j in odd_idx])
    ns = ce._nullspace(orows, len(odd_idx))
    if len(ns) != 1:
        print(f"  {label}: odd nullspace dim {len(ns)} (degenerate)")
        return
    a_odd = ns[0]
    g_lag = [F(0)] * (mU + 1)
    for k, j in enumerate(odd_idx):
        g_lag[j] = a_odd[k]
    g_poly = pc.from_laguerre(g_lag, alpha)
    erows, erhs = [], []
    for om in oms:
        erows.append([peval(basis[j], om) for j in even_idx]); erhs.append(F(0))
        erows.append([peval(pc.pderiv(basis[j]), om) for j in even_idx]); erhs.append(F(0))
    erows.append([peval(basis[j], tp) for j in even_idx]); erhs.append(-peval(g_poly, tp))
    erows.append([peval(pc.pderiv(basis[j]), tp) for j in even_idx]); erhs.append(-peval(pc.pderiv(g_poly), tp))
    b_even = ce._solve_square(erows, erhs, len(even_idx))
    if b_even is None:
        print(f"  {label}: even system singular"); return
    h_lag = [F(0)] * (mU + 1)
    for k, j in enumerate(even_idx):
        h_lag[j] = b_even[k]
    h_poly = pc.from_laguerre(h_lag, alpha)
    U = pc.padd(g_poly, h_poly)
    U0 = peval(U, F(0))
    U = pc.pscale(U, 1 / U0)
    sq = pc.pmul([F(-tp), F(1)], [F(-tp), F(1)])
    rem = pdivmod(U, sq)[1]
    if _trim(rem):
        print(f"  {label}: no double contact at T_p?!"); return
    G = pdivexact(U, pneg(sq))
    Gt = peval(G, tp)
    mtp, tay = multiplicity_audit(U, tp)
    print(f"  {label}: G(T_p)={float(Gt):+.4e}  mult(T_p)={mtp}  tay={float(tay):+.4e}")

def pderiv_om(p):
    return pc.pderiv(p)

print("== d=8 anchor (tp=12.56674, omegas exact 2dp) ==")
tp8 = rat_below(float(CE_TP8), 5)
b8 = ce_beta(CE_TP8)

for z in (F(9,10), F(96,100), F(98,100), F(1), F(102,100), F(104,100), F(11,10)):
    probe(8, tp8, [om * z for om in CE_OM8], b8, f"z={z}")

print("== d=23 anchor ==")
import sortie4_pinned as s4
tp23 = rat_below(float(s4.CE_TP[23]), 5)
b23 = ce_beta(s4.CE_TP[23])
for z in (F(9,10), F(95,100), F(98,100), F(1), F(102,100), F(105,100), F(11,10)):
    probe(23, tp23, [om * z for om in s4.CE_OM[23]], b23, f"z={z}")

print("== d=24 anchor ==")
tp24 = rat_below(float(s4.CE_TP[24]), 5)
b24 = ce_beta(s4.CE_TP[24])
for z in (F(9,10), F(95,100), F(98,100), F(1), F(102,100), F(105,100), F(11,10)):
    probe(24, tp24, [om * z for om in s4.CE_OM[24]], b24, f"z={z}")
