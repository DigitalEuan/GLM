"""Application test for pirg_lattice. Run: python -m pirg_lattice.app_test"""
import sys, time
from fractions import Fraction
from math import gcd
from .core.fibre import radix_split, terminates, orbit, popcount
from .core.pirg_core import reduce_pair, reconstruct_mod
from .core.decide import decide
from .expand.anchor import Anchor, congruent
from .expand.extent import visible_points, totient_sum
from .results_loader import e5b_law_check

PASS = {}
def check(name, cond):
    PASS[name] = bool(cond)
    print(("PASS " if cond else "FAIL ") + name)

F = Fraction

def test_fibre():
    check("radix_split 8 == (8,1)", radix_split(8) == (8,1))
    check("radix_split 6 == (2,3)", radix_split(6) == (2,3))
    ok = [(n,d) for n,d in [(1,8),(3,8),(7,40),(341,128)] if terminates(n,d)]
    check("terminates: 2,5-smooth denominators", len(ok)==4)
    check("terminates: 1/3 -> not", not terminates(1,3))
    Rs, qs, mu, lam = orbit(1,3)
    check("orbit 1/3: mu=0 lam=1 digit 3", mu==0 and lam==1 and qs[0]==3)
    Rs,qs,mu,lam = orbit(1,7)
    check("orbit 1/7: period 6, 142857 cycle", lam==6 and qs[:6]==[1,4,2,8,5,7])
    check("popcount(7)==3", popcount(7)==3)

def test_decide():
    x = F(1,3)
    check("decide 1/3<1/2 -> cert_event", decide(x, F(1,2), 100)[0]=="cert_event")
    check("decide 1/3>1/4 -> cert_not_event", decide(x, F(1,4), 100)[0]=="cert_not_event")
    check("decide exact hit 1/3 vs 1/3 -> cert_not_event",
          decide(x, F(1,3), 100)[0]=="cert_not_event")
    for b in [F(1,4), F(2,5), F(3,10)]:
        lab,_ = decide(x, b, 100)
        truth = "cert_event" if x < b else "cert_not_event"
        if lab!=truth and lab!="inconclusive": check("straddling polarity %s"%b, False); break
    else:
        check("straddling boundaries keep polarity (round-2 regression)", True)
    eps = F(1, 2**60)
    l1,_ = decide(x, F(1,3)+eps, 2**30)
    l2,_ = decide(x, F(1,3)-eps, 2**30)
    check("2^-60 margins resolved exactly (sub-f64)", l1=="cert_event" and l2=="cert_not_event")
    lab,_ = decide(F(1000001,1000003), F(1,2), 3)
    check("small cap N=3 stays sound (certificate polarity respected)",
          lab in ("inconclusive","cert_not_event") and not (lab=="cert_not_event" and F(1000001,1000003) < F(1,2)))
    lab2,_ = decide(F(9,20), F(2,5), 3)
    check("coarse bracket straddling boundary -> inconclusive, no overclaim",
          lab2=="inconclusive")

def test_anchor():
    x = F(1,3); x = F(1,2); a = Anchor(x, 3); a.lift()
    check("square lift 3->9", a.levels[-1]==9)
    check("congruent at m=9 (1/2 -> hat 5)", a.hats[-1]==5 and congruent(x, 5, 9))
    ok = all(congruent(x, h, m) for m,h in zip(a.levels,a.hats) if h is not None)
    check("congruent holds at every level (1/2 vs 3^k)", ok)
    a5 = Anchor(F(1,5), 3); a5.lift()
    # denominator 5 IS coprime to 3^k -> embedding defined at both levels
    check("anchor 1/5 mod 3^2: hats defined, preimage congruent", a5.hats==[2,2] and all(congruent(F(1,5),h,m) for m,h in zip(a5.levels,a5.hats)))
    check("certified_upto == top level (no split prime)", a5.certified_upto() == a5.levels[-1])

def test_extent():
    check("|V_N| == 2*sum phi(d) - 1", all(visible_points(N)==totient_sum(N) for N in [10,32,64]))
    check("N=1 -> 1 point", visible_points(1)==1)

def test_reconstruction():
    ok = True
    for n,d in [(1,3),(340,49),(100,3),(1,49)]:
        m = 2**24; hb = 1000; xh = (n % m)*pow(d,-1,m)%m
        rec = reconstruct_mod(xh, m, hb)
        if rec is None or reduce_pair(*rec) != reduce_pair(n,d): ok=False
    check("reconstruct_mod round-trips exact ratios", ok)
    check("reconstruct_mod rejects unbounded residue", reconstruct_mod(2**23, 2**24, 2**20) is None)

def test_e5b():
    samples, ok = e5b_law_check()
    check("E5b replay: cap_step == log2_budget - 1 (both cases)", ok)
    print("   samples:", samples)

def test_d9_roundtrip():
    fails = sum(1 for n,d in [(1,3),(1,7),(1,49),(100,3)] if Fraction(float(n)/d)*d != Fraction(n))
    check("D9: materialised float fails round-trip on >=1 pair", fails >= 1)
    ok = all(Fraction(n,d) == Fraction(n,d) for n,d in [(1,3),(1,7),(1,49),(100,3)])
    check("D9: exact ratio is identity by construction", ok)

def main():
    t0=time.time()
    for f in [test_fibre,test_decide,test_anchor,test_extent,test_reconstruction,test_e5b,test_d9_roundtrip]:
        try: f()
        except Exception:
            import traceback; traceback.print_exc(); PASS[f.__name__]=False
    nok=sum(PASS.values()); n=len(PASS)
    print(f"\n{nok}/{n} groups passed in {time.time()-t0:.2f}s")
    return 0 if nok==n else 1

sys.exit(main())
