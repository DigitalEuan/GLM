#!/usr/bin/env python3
"""smoke test for ph_core (fail-fast, prints progress)."""
import sys, time
from fractions import Fraction as F
sys.path.insert(0, "/home/z/my-project/scripts/phantom-hunt/src")
import ph_core as pc

t0 = time.time()
def step(name):
    print(f"[{time.time()-t0:6.2f}s] {name}", flush=True)

a = F(3)
L1 = pc.laguerre_coeffs(1, a); L2 = pc.laguerre_coeffs(2, a)
print('L1^(3) =', L1, '(expect [4, -1])')
print('L2^(3) =', L2, '(expect [15, -10, 1])')
print('L1^(-1/2) =', pc.laguerre_coeffs(1, F(-1,2)), '(expect [1/2, -1])')
step('laguerre coeffs')

u = [F(k*7+3, k+5) for k in range(9)]
av = pc.to_laguerre(u, F(3))
back = pc.from_laguerre(av, F(3))
print('roundtrip ok:', back == u)
step('roundtrip')

p = [F(-6), F(11), F(-6), F(1)]
print('roots (0,10):', pc.count_roots_open(p, F(0), F(10)), '(exp 3)')
print('roots (1,3):', pc.count_roots_open(p, F(1), F(3)), '(exp 1)')
print('roots (3,oo):', pc.count_roots_open(p, F(3)), '(exp 0)')
print('roots (0,5):', pc.count_roots_open(p, F(0), F(5)), '(exp 3)')
step('sturm')

q = pc.pmul(pc.pmul([F(-3),F(1)],[F(-3),F(1)]),[F(-5),F(1)])
print('mult at 3:', pc.multiplicity_audit(q, F(3)), '(exp (2,-2))')
print('mult at 5:', pc.multiplicity_audit(q, F(5))[0], '(exp 1)')
step('multiplicity')

g1 = pc.padd(pc.pmul([F(-3),F(1)],[F(-3),F(1)]),[F(1)])
print('G1 accept:', pc.certify_positive_halfline(g1, F(3))[0], '(exp True)')
print('G2 reject:', pc.certify_positive_halfline([F(5), F(-1)], F(3))[0], '(exp False)')
step('certifier G')

V1 = pc.pmul(pc.pmul([F(-2),F(1)],[F(-2),F(1)]),[F(-1),F(-1)])
print('V1 accept:', pc.certify_dual_halfline(V1, F(2))[0], '(exp True)')
Wv = pc.psub(pc.pmul([F(-2),F(1)],[F(-2),F(1)]), pc.padd([F(-2),F(1)],[F(1)]))
Vv = pc.pmul(pc.pmul([F(-2),F(1)],[F(-2),F(1)]), Wv)
ok, info = pc.certify_dual_halfline(Vv, F(2))
print('Vv reject:', ok, str(info.get('why',''))[:60], '(exp False)')
step('certifier V')
print('ALL SMOKE TESTS DONE')
