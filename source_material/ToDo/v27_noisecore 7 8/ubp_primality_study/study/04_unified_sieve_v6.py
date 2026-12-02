"""
PHASE 4 — UBP UNIFIED PRIMALITY SIEVE v6 (Scale-Adaptive, FAST)
===============================================================
Phase 3 revealed that 12-bit Noumenal Atomicity SATURATES at scale.

v6 changes:
 (a) ADAPTIVE WIDTH: seed_bits = max(12, ceil(log2(n)) + 4)
 (b) FAST atomicity using restricted XOR-check (top-K seeds)
 (c) lazy UBP shadow features (only on candidates that pass cascade)
 (d) timing per range
"""
import sys, os, csv, math, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'engines'))
from core import GOLAY_ENGINE, LEECH_ENGINE
from fractions import Fraction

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

def seed_width_for(N):
    return max(12, int(math.ceil(math.log2(max(N,2)))) + 4)

def to_seed(n, w):
    nc = int(n) & ((1<<w)-1)
    return nc ^ (nc >> 1)

# ---------- Fast adaptive atomicity ----------
# Strategy: instead of iterating all prime seeds each step, we
# maintain a sorted list and for each candidate s test only against the
# subset of prime seeds with smaller value than s (true noumenal order).
# To stay O(p_seen) we cap the check at the K smallest prime seeds — this
# matches "atomic with respect to the noumenal foundations."

def build_adaptive_atomic_fast(N, K=None):
    w = seed_width_for(N)
    primes_list = []   # ordered insertion order
    primes_set = set()
    atomic = {}
    for k in range(2, N+1):
        s = to_seed(k, w)
        if s == 0:
            atomic[k] = False
        else:
            red = False
            scan = primes_list if K is None else primes_list[:K]
            for a in scan:
                b = s ^ a
                if b and b != a and b in primes_set:
                    red = True; break
            atomic[k] = (not red)
        if is_prime_truth(k):
            if s not in primes_set:
                primes_set.add(s); primes_list.append(s)
    return atomic, w

# ---------- UBP shadow features ----------
def to_gray24(n):
    nc = int(n) & 0xFFFFFF
    g = nc ^ (nc>>1)
    return [(g>>i)&1 for i in range(23,-1,-1)]
def hamming(a,b): return sum(1 for x,y in zip(a,b) if x!=y)

_snap_cache={}
def snap_features(n):
    if n in _snap_cache: return _snap_cache[n]
    b = to_gray24(n)
    cw,_ = GOLAY_ENGINE.snap_to_codeword(b)
    w_ = sum(cw); d = hamming(b,cw)
    _snap_cache[n] = (w_,d)
    return w_,d

# ---------- Sieve v6 ----------
COPRIME30 = {1,7,11,13,17,19,23,29}

def cascade_v6(n, atomic):
    if n < 2: return False
    if n in (2,3,5): return True
    if (n%30) not in COPRIME30: return False
    return atomic.get(n, False)

def cascade_v6_plus(n, atomic):
    """Lazy shadow check only on cascade-pass candidates."""
    if not cascade_v6(n, atomic): return False
    if n in (2,3,5): return True
    _, d = snap_features(n)
    return d >= 3

# ---------- Eval ----------
def confusion(rows, pred_fn):
    tp=fp=tn=fn=0
    for n, truth in rows:
        p = pred_fn(n)
        if p and truth: tp+=1
        elif p and not truth: fp+=1
        elif not p and truth: fn+=1
        else: tn+=1
    return tp,fp,tn,fn

def fmt(name, t, total):
    tp,fp,tn,fn = t
    acc=(tp+tn)/total; prec=tp/(tp+fp) if tp+fp else 0
    sens=tp/(tp+fn) if tp+fn else 0; spec=tn/(tn+fp) if tn+fp else 0
    f1=2*prec*sens/(prec+sens) if prec+sens else 0
    return (f"  {name:<48} acc={acc:.4f} prec={prec:.4f} sens={sens:.4f} "
            f"spec={spec:.4f} F1={f1:.4f}  TP/FP/TN/FN={tp}/{fp}/{tn}/{fn}")

def evaluate_range(lo, hi, K_atomic_scan=400):
    t0 = time.time()
    rows = [(n, is_prime_truth(n)) for n in range(lo, hi+1)]
    primes_count = sum(1 for _,t in rows if t)
    # build atomic only up to hi (incremental from 2)
    atomic, seed_w = build_adaptive_atomic_fast(hi+1, K=K_atomic_scan)
    total = len(rows)
    print(f"\n=== RANGE [{lo}, {hi}] | {total} nums | primes={primes_count} | "
          f"seed_width={seed_w} | K_scan={K_atomic_scan} ===")
    print(fmt("Mod30 coprime gate only",
              confusion(rows, lambda n: n in (2,3,5) or (n%30) in COPRIME30), total))
    print(fmt("UBP v6 Cascade  (Mod30 + Adaptive Atomic)",
              confusion(rows, lambda n: cascade_v6(n, atomic)), total))
    print(fmt("UBP v6+ Cascade (Mod30 + Atomic + snap_d>=3)",
              confusion(rows, lambda n: cascade_v6_plus(n, atomic)), total))
    print(f"  range time: {time.time()-t0:.2f}s")
    return atomic, seed_w

if __name__=='__main__':
    t0=time.time()
    for (lo,hi) in [(5, 1000), (5, 5000), (5, 10000),
                    (10000, 11000), (100000, 101000)]:
        evaluate_range(lo, hi)
    print(f"\nTOTAL: {time.time()-t0:.1f}s")
