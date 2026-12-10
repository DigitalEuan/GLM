"""
PHASE 3 — UBP UNIFIED PRIMALITY SIEVE v5
=========================================
Synthesises the empirical findings of Phase 2:

  POSITIVE SIGNALS (use as gates / additive evidence):
    G1. Mod30 coprimality      → arithmetic floor (99.8% recall)
    G2. Noumenal Atomic12      → strongest UBP signal (P=0.29 vs 0.026)
    G3. snap_dist >= 7         → moderate UBP signal
    G4. TPE <= 4               → weak UBP signal (high precision)

  NEGATIVE SIGNAL (penalise):
    G5. Sovereign Anchor       → INVERTED (sovereign correlates w/ composite)

The sieve produces a probabilistic UBP-score for each n.

We then ALSO build a deterministic gate-cascade for comparison:
   "PrimeProbable" iff Mod30 ∈ {1,7,11,13,17,19,23,29} AND Atomic12==1
"""
import sys, os, csv, json, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'engines'))
from core import GOLAY_ENGINE, LEECH_ENGINE
from fractions import Fraction

# -----------------  Pure-python primitives (re-used)  -----------------
def to_gray_bits(n, w=24):
    nc = int(n) & ((1 << w) - 1)
    g = nc ^ (nc >> 1)
    return [(g >> i) & 1 for i in range(w-1, -1, -1)]

def hamming(a,b): return sum(1 for x,y in zip(a,b) if x!=y)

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

_nrci={}; _w={}; _d={}
def measure_24(n):
    if n in _nrci: return _nrci[n],_w[n],_d[n]
    b = to_gray_bits(n,24)
    cw,_=GOLAY_ENGINE.snap_to_codeword(b)
    tax=LEECH_ENGINE.calculate_symmetry_tax(cw)
    nr=float(Fraction(10,1)/(Fraction(10,1)+tax))
    _nrci[n]=nr; _w[n]=sum(cw); _d[n]=hamming(b,cw)
    return nr,sum(cw),hamming(b,cw)

def tpe(n):
    p=to_gray_bits(n-1); c=to_gray_bits(n); nx=to_gray_bits(n+1)
    pr=[a^b for a,b in zip(p,nx)]
    return hamming(c,pr)

# -----------------  Noumenal Atomicity table  -----------------
def to_seed_12(n): return (int(n)&0xFFF) ^ ((int(n)&0xFFF)>>1)

def build_atomic_table(N):
    primes=set(); atomic={}
    for k in range(2,N+1):
        s=to_seed_12(k)
        if s==0: atomic[k]=False
        else:
            red=False
            for a in primes:
                b=s^a
                if b and b in primes: red=True; break
            atomic[k]=not red
        if is_prime_truth(k): primes.add(s)
    return atomic

# -----------------  Sovereignty (slow) -----------------
def sovereign(n):
    b=to_gray_bits(n)
    nr,_,_=measure_24(n)
    shadows=[]
    for i in range(24):
        sb=list(b); sb[i]^=1
        cw,_=GOLAY_ENGINE.snap_to_codeword(sb)
        tax=LEECH_ENGINE.calculate_symmetry_tax(cw)
        shadows.append(float(Fraction(10,1)/(Fraction(10,1)+tax)))
    avg=sum(shadows)/24
    return nr>avg

# -----------------  UNIFIED SIEVE v5  -----------------
COPRIME30 = {1,7,11,13,17,19,23,29}

def ubp_score(n, atomic_tbl):
    """Returns a float in [0,1] — higher = more "prime-like" per UBP."""
    if n<2: return 0.0
    if n in (2,3,5): return 1.0
    score=0.0
    # G1 Mod30 gate — hard requirement (failing this disqualifies)
    if (n%30) not in COPRIME30 and n not in (2,3,5):
        return 0.0
    score += 0.40  # passed arithmetic gate
    # G2 Noumenal atomicity (strongest UBP signal)
    if atomic_tbl.get(n, False):
        score += 0.30
    # G3 snap_dist (raw bits required correction by Golay)
    nr,w,sd = measure_24(n)
    if sd>=7: score += 0.10
    elif sd>=5: score += 0.05
    # G4 TPE
    t=tpe(n)
    if t<=4: score += 0.10
    elif t<=5: score += 0.05
    # G5 anti-sovereignty (penalise sovereign anchors)
    if sovereign(n): score -= 0.10
    return max(0.0, min(1.0, score))

def predict(n, atomic_tbl, threshold=0.55):
    if n in (2,3,5): return True
    if (n%30) not in COPRIME30: return False
    return ubp_score(n, atomic_tbl) >= threshold

def deterministic_cascade(n, atomic_tbl):
    """Hard 2-gate: Mod30 coprime AND Atomic12."""
    if n in (2,3,5): return True
    if (n%30) not in COPRIME30: return False
    return atomic_tbl.get(n, False)

# -----------------  Evaluate -----------------
def evaluate(lo, hi, threshold=0.55):
    atomic = build_atomic_table(hi+1)
    rows=[]
    tp=fp=tn=fn=0
    tp2=fp2=tn2=fn2=0
    for n in range(lo, hi+1):
        truth = is_prime_truth(n)
        sc    = ubp_score(n, atomic)
        pred  = sc >= threshold
        pred2 = deterministic_cascade(n, atomic)
        if pred and truth: tp+=1
        elif pred and not truth: fp+=1
        elif not pred and truth: fn+=1
        else: tn+=1
        if pred2 and truth: tp2+=1
        elif pred2 and not truth: fp2+=1
        elif not pred2 and truth: fn2+=1
        else: tn2+=1
        rows.append((n, int(truth), round(sc,3), int(pred), int(pred2)))
    return rows, (tp,fp,tn,fn), (tp2,fp2,tn2,fn2)

def report(name,t):
    tp,fp,tn,fn=t
    tot=tp+fp+tn+fn
    sens=tp/(tp+fn) if tp+fn else 0
    spec=tn/(tn+fp) if tn+fp else 0
    prec=tp/(tp+fp) if tp+fp else 0
    acc=(tp+tn)/tot
    f1=2*prec*sens/(prec+sens) if prec+sens else 0
    print(f"  {name}:")
    print(f"    TP={tp}  FP={fp}  TN={tn}  FN={fn}  (total {tot})")
    print(f"    accuracy={acc:.4f}  precision={prec:.4f}  sensitivity={sens:.4f}  "
          f"specificity={spec:.4f}  F1={f1:.4f}")

if __name__=='__main__':
    for (lo,hi) in [(5,1000),(5,3000),(10000,11000),(100000,101000)]:
        print(f"\n=== EVALUATION RANGE {lo}..{hi} ===")
        rows,t1,t2 = evaluate(lo,hi)
        report("UBP Probabilistic Sieve v5 (threshold 0.55)", t1)
        report("UBP Deterministic Cascade (Mod30 + Atomic12)", t2)
        # Save row data for the first range
        if (lo,hi)==(5,3000):
            os.makedirs('results',exist_ok=True)
            with open('results/unified_sieve_v5_predictions.csv','w',newline='') as f:
                w=csv.writer(f)
                w.writerow(['n','is_prime','ubp_score','pred_prob','pred_cascade'])
                w.writerows(rows)
            print("    (saved results/unified_sieve_v5_predictions.csv)")
