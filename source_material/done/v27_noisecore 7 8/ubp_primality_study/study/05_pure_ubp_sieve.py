"""
PHASE 5 — PURE UBP SIEVE (no arithmetic Mod30)
==============================================
The v6 sieve uses Mod30 wheel as a hard gate — that's classical number
theory. The real research question is:

   Can the UBP substrate alone (Noumenal Atomicity + Golay/Leech
   shadow) reproduce a primality lift WITHOUT classical sieves?

This phase isolates pure-UBP performance.

We compare three pure-UBP sieves:
  PU-A: Adaptive Atomic only
  PU-B: Atomic + snap_dist >= 3
  PU-C: Atomic + snap_dist >= 3 + TPE <= 5 (full UBP stack)

Then we layer arithmetic wheels on top for ablation:
  PU-C  ⊕  Mod6 wheel
  PU-C  ⊕  Mod30 wheel
  PU-C  ⊕  Mod210 wheel (next-level)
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

def seed_width_for(N): return max(12, int(math.ceil(math.log2(max(N,2)))) + 4)
def to_seed(n, w):
    nc = int(n) & ((1<<w)-1)
    return nc ^ (nc >> 1)

def build_adaptive_atomic_fast(N, K=400):
    w = seed_width_for(N)
    primes_list=[]; primes_set=set(); atomic={}
    for k in range(2,N+1):
        s = to_seed(k,w)
        if s==0: atomic[k]=False
        else:
            red=False
            scan = primes_list[:K]
            for a in scan:
                b = s^a
                if b and b!=a and b in primes_set:
                    red=True; break
            atomic[k] = not red
        if is_prime_truth(k):
            if s not in primes_set:
                primes_set.add(s); primes_list.append(s)
    return atomic, w

def to_gray24(n):
    nc = int(n)&0xFFFFFF
    g = nc ^ (nc>>1)
    return [(g>>i)&1 for i in range(23,-1,-1)]
def hamming(a,b): return sum(1 for x,y in zip(a,b) if x!=y)

_sc={}
def snap_features(n):
    if n in _sc: return _sc[n]
    b=to_gray24(n); cw,_=GOLAY_ENGINE.snap_to_codeword(b)
    _sc[n]=(sum(cw), hamming(b,cw))
    return _sc[n]
def tpe(n):
    p=to_gray24(n-1); c=to_gray24(n); nx=to_gray24(n+1)
    pr=[a^b for a,b in zip(p,nx)]
    return hamming(c,pr)

C6 = {1,5}
C30 = {1,7,11,13,17,19,23,29}
# Mod210 coprime residues (numbers coprime to 2*3*5*7=210)
C210 = set()
for n in range(1,210):
    if math.gcd(n,210)==1: C210.add(n)

def confusion(rows, pred):
    tp=fp=tn=fn=0
    for n,t in rows:
        p=pred(n)
        if p and t: tp+=1
        elif p and not t: fp+=1
        elif not p and t: fn+=1
        else: tn+=1
    return tp,fp,tn,fn

def fmt(name,t,total):
    tp,fp,tn,fn=t
    acc=(tp+tn)/total; prec=tp/(tp+fp) if tp+fp else 0
    sens=tp/(tp+fn) if tp+fn else 0; spec=tn/(tn+fp) if tn+fp else 0
    f1=2*prec*sens/(prec+sens) if prec+sens else 0
    lift = prec/( (tp+fn)/total ) if (tp+fn) else 0
    return (f"  {name:<45} acc={acc:.4f} prec={prec:.4f} sens={sens:.4f} "
            f"spec={spec:.4f} F1={f1:.4f} lift={lift:.2f}x")

def evaluate(lo, hi):
    rows = [(n, is_prime_truth(n)) for n in range(lo, hi+1)]
    total = len(rows); pcount = sum(1 for _,t in rows if t)
    atomic, sw = build_adaptive_atomic_fast(hi+1)
    print(f"\n=== [{lo}, {hi}]  total={total}  primes={pcount}  baseline={pcount/total*100:.2f}%  seed_w={sw} ===")
    # Pure UBP
    print(fmt("PU-A Atomic only",
              confusion(rows, lambda n: n in (2,3,5) or atomic.get(n,False)), total))
    print(fmt("PU-B Atomic + snap_d>=3",
              confusion(rows, lambda n: n in (2,3,5) or
                                          (atomic.get(n,False) and snap_features(n)[1]>=3)), total))
    print(fmt("PU-C Atomic + snap_d>=3 + tpe<=5",
              confusion(rows, lambda n: n in (2,3,5) or
                  (atomic.get(n,False) and snap_features(n)[1]>=3 and tpe(n)<=5)), total))
    # Hybrid with wheels
    print(fmt("Hybrid: PU-C + Mod6",
              confusion(rows, lambda n: n in (2,3,5) or
                  ((n%6) in C6 and atomic.get(n,False) and snap_features(n)[1]>=3 and tpe(n)<=5)), total))
    print(fmt("Hybrid: PU-C + Mod30",
              confusion(rows, lambda n: n in (2,3,5) or
                  ((n%30) in C30 and atomic.get(n,False) and snap_features(n)[1]>=3 and tpe(n)<=5)), total))
    print(fmt("Hybrid: PU-C + Mod210",
              confusion(rows, lambda n: n in (2,3,5,7) or
                  ((n%210) in C210 and atomic.get(n,False) and snap_features(n)[1]>=3 and tpe(n)<=5)), total))
    # Pure wheels for comparison
    print(fmt("Wheel-only: Mod30",
              confusion(rows, lambda n: n in (2,3,5) or (n%30) in C30), total))
    print(fmt("Wheel-only: Mod210",
              confusion(rows, lambda n: n in (2,3,5,7) or (n%210) in C210), total))

if __name__=='__main__':
    for lo,hi in [(5,3000),(5,10000),(100000,101000)]:
        evaluate(lo,hi)
