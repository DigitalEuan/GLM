"""
PHASE 9b — Multi-Width Atomicity at scale (n >= 10^5)
=====================================================
Phase 9 showed identical atomicity at small range. The width differences
only appear when small widths saturate. So we test on a high-range window.
"""
import sys, os, math, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__),'..','engines'))
from core import GOLAY_ENGINE, LEECH_ENGINE

def is_prime_truth(n):
    if n<2: return False
    if n<4: return True
    if n%2==0: return False
    if n%3==0: return n==3
    i=5
    while i*i<=n:
        if n%i==0 or n%(i+2)==0: return False
        i+=6
    return True

def to_seed(n, w):
    nc = int(n)&((1<<w)-1); return nc ^ (nc>>1)

def stream_atomic_at_w(lo, hi, w, K=400):
    primes_list=[]; primes_set=set()
    for k in range(2, hi+1):
        s = to_seed(k, w)
        if s == 0: a = False
        else:
            a = True
            for x in primes_list[:K]:
                b = s^x
                if b and b!=x and b in primes_set:
                    a=False; break
        if is_prime_truth(k):
            if s not in primes_set:
                primes_set.add(s); primes_list.append(s)
        if k >= lo:
            yield k, a

def evaluate(lo, hi, widths):
    print(f"\n=== Range [{lo}, {hi}] | widths {widths} ===")
    primes = [n for n in range(lo,hi+1) if is_prime_truth(n)]
    comps  = [n for n in range(lo,hi+1) if not is_prime_truth(n)]
    print(f"  primes={len(primes)} comps={len(comps)}")
    tables = {}
    for w in widths:
        t = time.time()
        atomic = {n:a for n,a in stream_atomic_at_w(lo,hi,w)}
        tables[w] = atomic
        print(f"  width {w}: built in {time.time()-t:.1f}s")

    print(f"\n{'width':>6}{'TP':>6}{'FP':>6}{'FN':>6}{'sens':>8}{'prec':>8}")
    for w in widths:
        a = tables[w]
        tp = sum(1 for p in primes if a[p])
        fp = sum(1 for c in comps  if a[c])
        fn = len(primes)-tp
        prec = tp/(tp+fp) if tp+fp else 0
        sens = tp/(tp+fn) if tp+fn else 0
        print(f"{w:>6}{tp:>6}{fp:>6}{fn:>6}{sens:>8.4f}{prec:>8.4f}")

    # Combination strategies
    def make(strat):
        if strat == 'UNION':
            return lambda n: any(tables[w][n] for w in widths)
        if strat == 'INTERSECT':
            return lambda n: all(tables[w][n] for w in widths)
        if strat == 'MAJORITY':
            half = len(widths)/2
            return lambda n: sum(1 for w in widths if tables[w][n]) > half
        if strat == 'TWO':
            return lambda n: sum(1 for w in widths if tables[w][n]) >= 2
    for name in ['UNION','INTERSECT','MAJORITY','TWO']:
        fn = make(name)
        tp = sum(1 for p in primes if fn(p))
        fp = sum(1 for c in comps  if fn(c))
        f_n  = len(primes)-tp
        prec = tp/(tp+fp) if tp+fp else 0
        sens = tp/(tp+f_n) if tp+f_n else 0
        f1 = 2*prec*sens/(prec+sens) if prec+sens else 0
        print(f"  {name:<10} TP={tp:>4} FP={fp:>4} FN={f_n:>4}  sens={sens:.4f}  prec={prec:.4f}  F1={f1:.4f}")

if __name__=='__main__':
    evaluate(100000, 101000, [12, 16, 20, 24])
