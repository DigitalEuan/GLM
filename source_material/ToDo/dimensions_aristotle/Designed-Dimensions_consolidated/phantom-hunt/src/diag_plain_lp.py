#!/usr/bin/env python3
"""Diagnostic: plain unstructured float LP value (no double-contact structure,
no margins, no rounding) vs the structured certified frontier.
Isolates where the gap to the published values comes from:
  (a) finite degree (both LPs converge slowly), or
  (b) the prescribed-root structure, or
  (c) certification margins.
"""
import sys, math, time
sys.path.insert(0, "/home/z/my-project/scripts/phantom-hunt/src")
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
from ph_core import laguerre_basis, from_laguerre, to_laguerre, padd, pscale
import ph_lp

def plain_lp(d, beta, m, ngrid=500, vmax=None):
    alpha = F(d, 2) - 1
    rows = laguerre_basis(m, alpha)                 # monomial coeffs of L_j
    T_p = 8 * math.pi * beta                        # sign region starts here
    Vmax = vmax or max(1.7 * T_p, 55.0)
    tg = np.linspace(T_p, Vmax, ngrid)              # U-side grid (t variable)
    ug = np.linspace(0, Vmax, ngrid)                # V-side grid
    # U(t) = sum a_j L_j(t):  constraint rows U(t_i) <= 0
    # V(t) = sum (-1)^j a_j L_j(t): rows V(u_i) >= 0
    Am = np.array([[float(c) for c in rows[j]] + [0.0] * (m + 1 - len(rows[j]))
                   for j in range(m + 1)])          # (m+1) x (m+1) laguerre vals
    AU = np.column_stack([np.polyval(Am[j][::-1], tg) for j in range(m + 1)])
    AV = np.column_stack([(((-1) ** j)) * np.polyval(Am[j][::-1], ug)
                          for j in range(m + 1)])
    # normalisation U(0) = sum a_j L_j(0) = 1
    w = np.array([float(rows[j][0]) for j in range(m + 1)])
    # column scaling
    sc = np.maximum(np.abs(AU).max(axis=0), np.abs(AV).max(axis=0))
    sc[sc == 0] = 1.0
    AUs, AVs = AU / sc, AV / sc
    Aub = np.vstack([AUs, -AVs])
    bub = np.concatenate([np.zeros(ngrid), np.zeros(ngrid)])
    res = linprog(np.zeros(m + 1), A_ub=Aub, b_ub=bub,
                  A_eq=w / sc[None, :], b_eq=np.array([1.0]),
                  bounds=[(None, None)] * (m + 1), method="highs")
    if not res.success:
        return None
    a = res.x * sc
    V0 = sum(((-1) ** j) * a[j] * float(rows[j][0]) for j in range(m + 1))
    return beta ** (d / 2) / V0, V0

if __name__ == "__main__":
    print("plain float LP frontier (no structure, no margins):")
    for d, betas, target in [(1, (0.75, 1.0, 1.5), 0.5),
                             (2, (0.75, 1.0, 1.4), 0.288675),
                             (4, (1.0, 1.5), 0.125),
                             (8, (0.7, 1.0, 1.5), 0.0625)]:
        for m in (9, 13, 17, 21, 25):
            line = f"d={d} m={m}: "
            for beta in betas:
                t0 = time.time()
                r = plain_lp(d, beta, m)
                if r is None:
                    line += f"b={beta}: infeas  "
                else:
                    v, V0 = r
                    line += f"b={beta}: {v:.5f} (V0={V0:.2f})  "
            print(line + f"target {target}", flush=True)
