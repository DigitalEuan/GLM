"""
PHASE 9 — MULTI-WIDTH ATOMICITY (the "Hidden Primes" extension)
================================================================
Open question from the report: 9-12% of primes are "Hidden" because their
seed at the canonical adaptive width is XOR-reducible to two smaller prime
seeds. Hypothesis: such primes should be atomic at *some other* width.

Test:  A_union(n) = OR over w in {12, 14, 16, 18, 20, 24} of Atomic_w(n).

We measure whether the union recovers Hidden Primes without massively
inflating false positives.
"""
import sys, os, csv, math, time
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
    nc = int(n) & ((1<<w)-1)
    return nc ^ (nc >> 1)

def build_atomic_at_width(N, w, K=400):
    primes_list=[]; primes_set=set(); atomic={}
    for k in range(2, N+1):
        s = to_seed(k, w)
        if s == 0:
            atomic[k] = False
        else:
            red = False
            for a in primes_list[:K]:
                b = s^a
                if b and b!=a and b in primes_set:
                    red=True; break
            atomic[k] = not red
        if is_prime_truth(k):
            if s not in primes_set:
                primes_set.add(s); primes_list.append(s)
    return atomic

def evaluate_multi_width(lo, hi, widths):
    tables = {}
    print(f"Building atomicity tables for widths {widths} up to {hi}…")
    for w in widths:
        tables[w] = build_atomic_at_width(hi+1, w)
    # Stats per width
    print(f"\nRange [{lo}, {hi}]")
    print(f"{'width':>6}{'TP':>6}{'FP':>6}{'FN':>6}{'sens':>8}{'prec':>8}{'P(p|=1)':>10}")
    primes = [n for n in range(lo,hi+1) if is_prime_truth(n)]
    comps  = [n for n in range(lo,hi+1) if not is_prime_truth(n)]
    for w in widths:
        a = tables[w]
        tp = sum(1 for p in primes if a.get(p,False))
        fp = sum(1 for c in comps  if a.get(c,False))
        fn = len(primes)-tp
        n_pos = tp+fp
        prec = tp/n_pos if n_pos else 0
        sens = tp/(tp+fn) if tp+fn else 0
        print(f"{w:>6}{tp:>6}{fp:>6}{fn:>6}{sens:>8.4f}{prec:>8.4f}{prec:>10.4f}")

    # Union & Intersection
    def union(n):  return any(tables[w].get(n,False) for w in widths)
    def inter(n):  return all(tables[w].get(n,False) for w in widths)
    def maj(n):    return sum(1 for w in widths if tables[w].get(n,False))*2 >= len(widths)
    def votes(n): return sum(1 for w in widths if tables[w].get(n,False))

    for name,fn in [("UNION (any w)", union),
                    ("INTERSECTION (all w)", inter),
                    ("MAJORITY (≥half)", maj)]:
        tp = sum(1 for p in primes if fn(p))
        fp = sum(1 for c in comps  if fn(c))
        f_n  = len(primes)-tp
        prec = tp/(tp+fp) if tp+fp else 0
        sens = tp/(tp+f_n) if tp+f_n else 0
        print(f"  {name:<25} TP={tp} FP={fp} FN={f_n}  sens={sens:.4f}  prec={prec:.4f}")
    # Vote histogram for primes vs composites
    p_votes = [votes(p) for p in primes]
    c_votes = [votes(c) for c in comps]
    print("\nVote distribution (primes vs composites):")
    print(f"  {'votes':>6}{'P(prime)':>10}{'P(comp)':>10}{'P(prime|votes)':>16}")
    for v in range(len(widths)+1):
        np = sum(1 for x in p_votes if x==v)
        nc = sum(1 for x in c_votes if x==v)
        total = np+nc
        pp = np/total if total else 0
        print(f"  {v:>6}{np:>10}{nc:>10}{pp:>16.4f}")

if __name__=='__main__':
    evaluate_multi_width(5, 3000, [12,14,16,18,20,24])
