#!/usr/bin/env python3
"""smoke4.py -- smoke tests for the all-exact sortie-4 components."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F

import ph_exact as px
import ph_gates as pg

ok_all = True

def check(name, cond, extra=""):
    global ok_all
    print(f"  [{'PASS' if cond else 'FAIL'}] {name} {extra}")
    if not cond:
        ok_all = False

# ---- intervals (bounds with enough digits)
pi = px.pi_interval(digits=36)
check("pi interval", pi[0] < F(3141592653589794, 10**15) and
      pi[1] > F(3141592653589793, 10**15), f"width~{float(pi[1]-pi[0]):.2e}")
e = px.exp_neg_interval(F(1), digits=30)
check("e^-1 interval", e[0] < F(367879441171443, 10**15) and
      e[1] > F(367879441171442, 10**15))
s = px.sqrt_interval(F(2), digits=25)
check("sqrt2 interval", s[0] < F(1414213562373096, 10**15) and
      s[1] > F(1414213562373095, 10**15))
b6 = px.exact_sqrt6(F(2))
check("exact_sqrt6(2)", b6 == "1.414213", f"-> {b6}")
ep = pg.exp_neg_pi_times(F(1), pi, digits=25)
check("e^{-pi} interval", ep[0] < F(432139182638, 10**13) and
      ep[1] > F(432139182637, 10**13), f"[{float(ep[0]):.12f},{float(ep[1]):.12f}]")

# ---- modular route
p = 10007
A = [[F(2, 3), F(1)], [F(1), F(1, 5)]]
b = [F(1), F(2)]
xs = px.mod_solve(A, b, p)
ok = xs is not None and all(
    (int(A[i][0]) * xs[0] + int(A[i][1]) * xs[1] - int(b[i])) % p == 0
    for i in range(2))
check("mod_solve", ok, f"x mod {p} = {xs}")
r = px.rat_recon(px.crt_combine([2, 2], [p, 65537])[0], p * 65537)
check("rat_recon(2) = 2", r == F(2), f"-> {r}")

# ---- simplex: max x+y over x+y<=4, 0<=x,y<=3 -> obj -4 (segment optimum)
rows = [(F(1), F(1)), (F(1), F(0)), (F(0), F(1)),
        (-F(1), F(0)), (F(0), -F(1))]
rhs = [F(4), F(3), F(3), F(0), F(0)]
sx = px.ExactSimplex(rows, rhs, [F(-1), F(-1)])
st = sx.solve(seed=[1, 2, 3, 4, 0])
feas = all(sum(a * cc for a, cc in zip(r, sx.c)) <= bb
           for r, bb in zip(rows, rhs))
check("simplex small LP", st == "optimal" and feas and
      sum(a * b for a, b in zip([F(-1), F(-1)], sx.c)) == F(-4),
      f"status={st} c={sx.c} obj=-4")

# unboundedness: min -x s.t. -x <= 3, y <= 3 (x -> +oo)
rows2 = [(-F(1), F(0)), (F(0), F(1))]
sx2 = px.ExactSimplex(rows2, [F(3), F(3)], [F(-1), F(0)])
st2 = sx2.solve(seed=[0, 1])
check("simplex unbounded", st2 == "unbounded", f"status={st2}")

# degenerate LP with equality rows encoded as pairs: x + y = 2, max y
rows3 = [(F(1), F(1)), (-F(1), -F(1)), (-F(1), F(0)), (F(0), -F(1))]
sx3 = px.ExactSimplex(rows3, [F(2), F(-2), F(5), F(5)], [F(0), F(1)])
st3 = sx3.solve(seed=[2, 3, 0, 1])
check("simplex equality pair", st3 == "optimal" and sx3.c == [F(7), F(-5)],
      f"status={st3} c={sx3.c}")

# ---- sign bracket cuts
pc = [F(-6), F(11), F(-6), F(1)]
cuts = px.sign_bracket_cuts(pc, F(0), F(4), n_ladder=40, bisect=6)
near = all(F(9, 10) < c < F(31, 10) for c in cuts)
check("sign_bracket_cuts", 3 <= len(cuts) <= 4 and near,
      f"cuts={[float(c) for c in cuts]}")

# ---- shift poly
sh = pg._shift_poly([F(0), F(0), F(1)], F(1))
check("_shift_poly", sh == [F(1), F(2), F(1)], f"-> {sh}")

# ---- LDLT PSD
okA, _ = pg._ldlt_psd([[F(2), F(0)], [F(0), F(3)]])
okB, detB = pg._ldlt_psd([[F(1), F(2)], [F(2), F(1)]])
check("_ldlt_psd pos/neg", okA and not okB, f"neg case: {detB.get('why')}")

# ---- Markov-Lucas grams
okML, detML = pg.markov_lucas_gram([F(1), F(-1), F(1)])
check("markov_lucas (s^2-s+1)", okML,
      f"objective={detML.get('objective', detML.get('why'))}")
ok3, det3 = pg.markov_lucas_gram([F(1), F(2), F(1)])
check("markov_lucas ((s+1)^2)", ok3,
      f"objective={det3.get('objective', det3.get('why'))}")
# quartic: (s^2+1)(s+2)^2 = s^4+4s^3+5s^2+4s+4 >= 0 on R (norm route)
ok4, det4 = pg.gate_f_side([F(4), F(4), F(5), F(4), F(1)], "quartic", 0)
check("gate_f (quartic norm two-squares)", ok4,
      f"route={det4.get('route', det4)}")

print("SMOKE:", "ALL PASS" if ok_all else "FAILURES PRESENT")
