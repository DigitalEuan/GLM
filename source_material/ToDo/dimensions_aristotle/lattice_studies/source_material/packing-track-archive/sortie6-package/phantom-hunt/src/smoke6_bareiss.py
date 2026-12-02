#!/usr/bin/env python3
"""smoke6_bareiss.py -- validation of the fraction-free (Bareiss) simplex.

Cross-checks against the sortie-4 ExactSimplex (a known-good exact engine)
on deterministic LP instances.  Both engines are exact, so optimal vertices
must AGREE exactly.  No floats, no RNG."""
import os, sys, time
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ph_exact import ExactSimplex
from ph_bareiss import BareissSimplex

ok_all = True

def check(name, cond, detail=""):
    global ok_all
    print(("PASS " if cond else "FAIL ") + name + ("  " + detail if detail else ""))
    if not cond:
        ok_all = False


def case(name, rows, rhs, c_obj, nk, seed=None):
    """build and solve with both engines; compare."""
    if seed is None:
        seed = list(range(len(rows) - nk, len(rows)))
    t0 = time.time()
    sx = ExactSimplex(rows, rhs, c_obj)
    st1 = sx.solve(list(seed))
    t1 = time.time()
    bx = BareissSimplex(rows, rhs, c_obj)
    st2 = bx.solve(list(seed))
    t2 = time.time()
    check(f"[{name}] status agrees", st1 == st2, f"exact={st1} bareiss={st2}")
    if st1 == st2 and st1 in ("optimal", "unbounded"):
        agree = all(F(a) == F(b) for a, b in zip(sx.c, bx.c))
        check(f"[{name}] optimal vertex agrees exactly", agree)
        # the engine's own contract: the vertex satisfies its ACTIVE rows
        # exactly (B^{-1} = N/D state invariant)
        tight = all(sum(F(a) * cc for a, cc in zip(rows[i], bx.c)) == F(rhs[i])
                    for i in bx.active)
        check(f"[{name}] active rows exact at vertex", tight)
    return t1 - t0, t2 - t1


# ---- 1. tiny textbook LPs (feasible, bounded)
case("tiny-1",
     [(F(1), F(2)), (F(3), F(1))], [F(4), F(6)], [F(-1), F(-1)], 2)
case("tiny-2",
     [(F(2), F(1), F(0)), (F(1), F(3), F(2)), (F(0), F(1), F(4))],
     [F(10), F(24), F(20)], [F(-3), F(-2), F(-4)], 3)

# ---- 2. big-rational rows (Laguerre-evaluation-like, the explosion regime)
from ph_core import laguerre_coeffs, peval, padd, pscale
alpha = F(3)
bas = [laguerre_coeffs(j, alpha) for j in range(13)]
xs = [F(7 * k + 3, 8) for k in range(14)]
rows_big = [tuple(peval(b, x) for b in bas) for x in xs]
rhs_big = [F(100 + 7 * k, 64) for k in range(14)]
c_big = [F((3 * j + 1) ** 2, 2 ** j) for j in range(13)]
te, tb = case("big-laguerre", rows_big, rhs_big, c_big, 13)
check("[big-laguerre] bareiss not slower than exact Fraction engine",
      tb < max(te * 3.0, 1.0), f"exact {te:.2f}s vs bareiss {tb:.2f}s")

# ---- 3. infeasible-ish seed forces phase-1 repair
rows3 = [(F(1), F(0)), (F(0), F(1)), (F(1), F(1)), (F(2), F(1))]
rhs3 = [F(3), F(3), F(5), F(20)]
case("repair", rows3, rhs3, [F(-1), F(-1)], 2, seed=[0, 1])

# ---- 4. unbounded detection agrees (valid unbounded LP: ray (1,1))
case("unbounded",
     [(F(1), F(-1)), (F(-1), F(0))], [F(2), F(5)], [F(-1), F(0)], 2)

# ---- 5. degenerate vertex (many ties)
rows5 = [(F(1), F(0)), (F(1), F(1)), (F(2), F(1)), (F(1), F(2)), (F(0), F(1))]
rhs5 = [F(2), F(3), F(4), F(5), F(3)]
case("degenerate", rows5, rhs5, [F(-2), F(-3)], 2, seed=[0, 4])

print("SMOKE6_BAREISS:", "ALL PASS" if ok_all else "FAILURES PRESENT")
sys.exit(0 if ok_all else 1)
