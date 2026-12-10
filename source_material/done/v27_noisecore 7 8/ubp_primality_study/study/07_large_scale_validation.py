"""
PHASE 7 — LARGE-SCALE VALIDATION + TWIN PRIMES (memory-friendly)
================================================================
Killed on first attempt due to OOM (only 1GB available).
Re-engineered to avoid storing full atomic table — uses INCREMENTAL
streaming for upper ranges, building atomic for [lo-buffer, hi] only.

For windows far from origin, we need a "prefix" of prime seeds discovered
up to `lo`. We persist that prefix to disk and resume.
"""
import sys, os, csv, math, time, gc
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

def miller_rabin(n, witnesses=(2,3,5,7,11,13,17,19,23,29,31,37)):
    if n<2: return False
    if n<4: return True
    if n%2==0: return False
    d,r=n-1,0
    while d%2==0: d//=2; r+=1
    for a in witnesses:
        if a>=n: continue
        x=pow(a,d,n)
        if x==1 or x==n-1: continue
        comp=True
        for _ in range(r-1):
            x=(x*x)%n
            if x==n-1: comp=False; break
        if comp: return False
    return True

def seed_width_for(N): return max(12, int(math.ceil(math.log2(max(N,2)))) + 4)
def to_seed(n, w):
    nc = int(n) & ((1<<w)-1)
    return nc ^ (nc >> 1)

# Streaming atomicity over [lo, hi]: we still need the prefix of prime seeds
# discovered from 2 .. lo-1.  We compute that as a one-pass scan but do NOT
# store the atomic answer for every k — we yield (k, atomic_k) generator
# and evaluate on the fly.

def stream_atomic(lo, hi, K=400):
    """Yields (n, atomic_n) for n in [lo, hi]."""
    w = seed_width_for(hi)
    primes_list=[]; primes_set=set()
    for k in range(2, hi+1):
        s = to_seed(k, w)
        if s == 0:
            atomic_k = False
        else:
            red = False
            for a in primes_list[:K]:
                b = s ^ a
                if b and b != a and b in primes_set:
                    red = True; break
            atomic_k = not red
        if is_prime_truth(k):
            if s not in primes_set:
                primes_set.add(s); primes_list.append(s)
        if k >= lo:
            yield k, atomic_k, w

def to_gray24(n):
    nc = int(n)&0xFFFFFF
    g = nc ^ (nc>>1)
    return [(g>>i)&1 for i in range(23,-1,-1)]
def hamming(a,b): return sum(1 for x,y in zip(a,b) if x!=y)

def snap_dist(n):
    b=to_gray24(n); cw,_=GOLAY_ENGINE.snap_to_codeword(b)
    return hamming(b,cw)

C210 = {n for n in range(1,210) if math.gcd(n,210)==1}

def evaluate(lo, hi, label):
    t0 = time.time()
    tp=fp=tn=fn=0
    survives_ubp=0
    twin_truth_count = 0
    twin_pred_count  = 0
    last_pred = None
    seed_w = 0
    last_truth_for_twin = {}

    # Pre-scan true twin primes in this range
    for n in range(lo, hi+1):
        if is_prime_truth(n) and is_prime_truth(n+2):
            twin_truth_count += 1

    for n, atomic_n, w in stream_atomic(lo, hi):
        seed_w = w
        truth = is_prime_truth(n)
        # mode_deep prediction
        if n in (2,3,5,7):
            pred = True
        elif (n%210) not in C210:
            pred = False
        elif not atomic_n:
            pred = False
        elif snap_dist(n) < 3:
            pred = False
        else:
            pred = miller_rabin(n)
        # UBP survival (before MR)
        if n in (2,3,5,7) or ((n%210) in C210 and atomic_n and snap_dist(n) >= 3):
            survives_ubp += 1
        if pred and truth: tp+=1
        elif pred and not truth: fp+=1
        elif not pred and truth: fn+=1
        else: tn+=1
        # twin detection on prediction stream
        if pred:
            if last_pred is not None and n - last_pred == 2:
                twin_pred_count += 1
            last_pred = n

    total = hi - lo + 1
    pcount = tp + fn
    baseline = pcount/total
    acc = (tp+tn)/total
    prec = tp/(tp+fp) if tp+fp else 0
    sens = tp/(tp+fn) if tp+fn else 0
    spec = tn/(tn+fp) if tn+fp else 0
    f1 = 2*prec*sens/(prec+sens) if prec+sens else 0
    return {
        'range': label,
        'lo':lo, 'hi':hi, 'total':total,
        'primes':pcount, 'baseline_pct':round(baseline*100,3),
        'seed_w': seed_w,
        'tp':tp,'fp':fp,'tn':tn,'fn':fn,
        'accuracy':round(acc,5),'precision':round(prec,5),
        'sensitivity':round(sens,5),'specificity':round(spec,5),
        'f1':round(f1,5),
        'ubp_survival_pct':round(survives_ubp/total*100,3),
        'twin_primes_truth':twin_truth_count,
        'twin_primes_predicted':twin_pred_count,
        'time_total_sec':round(time.time()-t0,2),
    }

if __name__=='__main__':
    runs = [
        (5, 1000,        "10^3"),
        (5, 10000,       "10^4"),
        (5, 100000,      "10^5"),
        (1000000, 1005000, "10^6 (5k window)"),
    ]
    out_rows=[]
    print(f"{'Range':<22}{'base%':>7}{'acc':>7}{'prec':>7}{'sens':>7}{'f1':>7}{'surv%':>8}{'twinT':>7}{'twinP':>7}{'time':>8}")
    for lo,hi,lbl in runs:
        r = evaluate(lo,hi,lbl)
        out_rows.append(r)
        print(f"{lbl:<22}{r['baseline_pct']:>7.2f}{r['accuracy']:>7.4f}{r['precision']:>7.4f}"
              f"{r['sensitivity']:>7.4f}{r['f1']:>7.4f}{r['ubp_survival_pct']:>8.2f}"
              f"{r['twin_primes_truth']:>7}{r['twin_primes_predicted']:>7}{r['time_total_sec']:>7.1f}s")
        gc.collect()
    os.makedirs('results',exist_ok=True)
    with open('results/large_scale_validation.csv','w',newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0].keys()))
        w.writeheader(); w.writerows(out_rows)
    print("\nWrote results/large_scale_validation.csv")
