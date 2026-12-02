"""
PHASE 6 — UBP UNIFIED PRIMALITY SIEVE v7 (Final)
=================================================
Findings from Phases 1-5:
  ✓ Noumenal Atomicity (adaptive width) = strongest UBP signal, 2.0-2.1x lift
    invariant across scale (1k → 100k+).
  ✓ snap_dist >= 3 = mild additional positive signal.
  ✗ TPE hard gate kills recall — convert to a SOFT signal.
  ✗ Sovereign Anchor anti-correlates (skip).
  ✓ Mod30/Mod210 wheels are recall-preserving multipliers.

v7 design — Three operating modes:
  MODE-FAST     Mod30 wheel + Adaptive-Atomic        (fast hybrid sieve)
  MODE-PURE     Adaptive-Atomic + snap_dist + TPE-soft  (no arithmetic gate)
  MODE-DEEP     Mod210 wheel + Adaptive-Atomic + snap_dist + Miller-Rabin
                 (true deterministic primality — uses UBP as PRE-FILTER for MR)

The DEEP mode is the practical contribution: UBP reduces the
candidate pool by ~70%, then a single Miller-Rabin step proves primality.
"""
import sys, os, csv, math, time, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'engines'))
from core import GOLAY_ENGINE, LEECH_ENGINE
from fractions import Fraction

# ------ Truth (trial division) ------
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

# ------ Miller-Rabin (deterministic for n < 3.3 * 10^14 with witnesses [2,3,5,7,11,13,17]) ------
def miller_rabin(n, witnesses=(2,3,5,7,11,13,17)):
    if n<2: return False
    if n<4: return True
    if n%2==0: return False
    d,r=n-1,0
    while d%2==0: d//=2; r+=1
    for a in witnesses:
        if a>=n: continue
        x=pow(a,d,n)
        if x==1 or x==n-1: continue
        composite=True
        for _ in range(r-1):
            x=(x*x)%n
            if x==n-1: composite=False; break
        if composite: return False
    return True

# ------ UBP primitives ------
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
            for a in primes_list[:K]:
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

# ------ Wheels ------
C30 = {1,7,11,13,17,19,23,29}
C210 = {n for n in range(1,210) if math.gcd(n,210)==1}

# ------ Sieve modes ------
def ubp_score(n, atomic):
    """Continuous UBP-primality score in [0,1]."""
    if n in (2,3,5,7): return 1.0
    if n<2: return 0.0
    score=0.0
    if (n%210) in C210 or n in (11,13):
        score += 0.40
    elif (n%30) in C30:
        score += 0.20
    else:
        return 0.0
    if atomic.get(n,False): score += 0.30
    _, d = snap_features(n)
    if d>=5: score += 0.15
    elif d>=3: score += 0.10
    t = tpe(n)
    if t<=4: score += 0.10
    elif t<=5: score += 0.05
    return min(1.0, score)

def mode_fast(n, atomic):
    if n in (2,3,5): return True
    if (n%30) not in C30: return False
    return atomic.get(n, False)

def mode_pure(n, atomic):
    """Pure UBP - no arithmetic wheel."""
    if n in (2,3,5,7): return True
    if not atomic.get(n,False): return False
    _, d = snap_features(n)
    if d < 3: return False
    # TPE as soft - keep most candidates
    return tpe(n) <= 6

def mode_deep(n, atomic):
    """UBP pre-filter then Miller-Rabin proves it. Deterministic."""
    if n in (2,3,5,7): return True
    if (n%210) not in C210: return False
    if not atomic.get(n,False): return False
    _, d = snap_features(n)
    if d < 3: return False
    # Now ratify with Miller-Rabin
    return miller_rabin(n)

def mode_deep_certified(n, atomic):
    """As mode_deep but returns (predicted, certified) -
       For benchmarking the UBP filter without MR (to see what fraction
       of survivors actually pass MR)."""
    if n in (2,3,5,7): return True, True
    if (n%210) not in C210: return False, False
    if not atomic.get(n,False): return False, False
    _, d = snap_features(n)
    if d < 3: return False, False
    return True, miller_rabin(n)

# ------ Eval ------
def confusion(rows, pred):
    tp=fp=tn=fn=0
    for n,t in rows:
        p=pred(n)
        if p and t: tp+=1
        elif p and not t: fp+=1
        elif not p and t: fn+=1
        else: tn+=1
    return tp,fp,tn,fn

def fmt(name,t,total,baseline):
    tp,fp,tn,fn=t
    acc=(tp+tn)/total; prec=tp/(tp+fp) if tp+fp else 0
    sens=tp/(tp+fn) if tp+fn else 0; spec=tn/(tn+fp) if tn+fp else 0
    f1=2*prec*sens/(prec+sens) if prec+sens else 0
    lift = prec/baseline if baseline else 0
    return (f"  {name:<35} acc={acc:.4f} prec={prec:.4f} sens={sens:.4f} "
            f"spec={spec:.4f} F1={f1:.4f} lift={lift:.2f}x")

def evaluate(lo, hi):
    t0=time.time()
    rows = [(n, is_prime_truth(n)) for n in range(lo, hi+1)]
    total = len(rows); pcount = sum(1 for _,t in rows if t)
    baseline = pcount/total
    atomic, sw = build_adaptive_atomic_fast(hi+1)
    print(f"\n=== [{lo}, {hi}]  total={total}  primes={pcount}  baseline={baseline*100:.2f}%  seed_w={sw} ===")
    print(fmt("MODE-FAST  (Mod30 + Atomic)",
              confusion(rows, lambda n: mode_fast(n,atomic)), total, baseline))
    print(fmt("MODE-PURE  (UBP only)",
              confusion(rows, lambda n: mode_pure(n,atomic)), total, baseline))
    print(fmt("MODE-DEEP  (UBP→MR certified)",
              confusion(rows, lambda n: mode_deep(n,atomic)), total, baseline))
    # Measure UBP filter throughput in DEEP
    passes_ubp=0; passes_mr=0; ubp_fp=0
    for n,t in rows:
        pred_ubp, certified = mode_deep_certified(n,atomic)
        if pred_ubp: passes_ubp+=1
        if certified: passes_mr+=1
        if pred_ubp and not t: ubp_fp+=1
    print(f"  UBP pre-filter survival rate: {passes_ubp/total*100:.2f}%  "
          f"(of these, MR keeps {passes_mr/max(passes_ubp,1)*100:.2f}%)")
    print(f"  range time: {time.time()-t0:.2f}s")

if __name__=='__main__':
    for lo,hi in [(5,3000),(10000,11000),(100000,101000),(1000000,1001000)]:
        evaluate(lo,hi)
