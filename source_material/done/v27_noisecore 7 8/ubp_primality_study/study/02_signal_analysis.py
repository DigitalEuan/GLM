"""
PHASE 2 — SIGNAL ANALYSIS
=========================
Read the landscape CSV and compute per-signal predictive power vs primality:
  - Pearson correlation
  - Mutual information (point-biserial)
  - Conditional probabilities P(prime | signal)
  - Best single-feature accuracy (with threshold scan)
  - Combined logistic-style score (no sklearn — pure Python)
"""
import csv, math, os, json
from collections import defaultdict

INP = 'results/diagnostic_landscape.csv'
OUT = 'results/signal_analysis.json'

rows = []
with open(INP) as f:
    for r in csv.DictReader(f):
        rows.append({
            'n':           int(r['n']),
            'is_prime':    int(r['is_prime']),
            'mod30':       int(r['mod30']),
            'nrci24':      float(r['nrci24']),
            'snap_weight': int(r['snap_weight']),
            'snap_dist':   int(r['snap_dist']),
            'atomic12':    int(r['atomic12']),
            'tpe':         int(r['tpe']),
            'tpe5':        int(r['tpe5']),
            'zeolla_band': int(r['zeolla_band']),
            'curvature':   float(r['curvature']),
            'sovereign':   int(r['sovereign']),
            'sov_ratio':   float(r['sov_ratio']),
        })

# Restrict to n >= 5 (exclude tiny edge cases)
rows = [r for r in rows if r['n'] >= 5]

N = len(rows)
P = sum(r['is_prime'] for r in rows)
print(f"n in [5, {rows[-1]['n']}]: total={N}, primes={P} ({P/N*100:.2f}%)")

def corr_point_biserial(rows, key):
    # Continuous feature vs binary outcome
    xs = [r[key] for r in rows]
    ys = [r['is_prime'] for r in rows]
    mx = sum(xs)/len(xs); my = sum(ys)/len(ys)
    num = sum((x-mx)*(y-my) for x,y in zip(xs,ys))
    dx = math.sqrt(sum((x-mx)**2 for x in xs))
    dy = math.sqrt(sum((y-my)**2 for y in ys))
    return num/(dx*dy) if dx*dy>0 else 0.0

def cond_prob_binary(rows, key):
    # P(prime|signal=1) and P(prime|signal=0)
    n1=p1=n0=p0=0
    for r in rows:
        if r[key]==1:
            n1+=1; p1+=r['is_prime']
        else:
            n0+=1; p0+=r['is_prime']
    return {
        'n_pos':n1, 'p_prime_given_pos': p1/n1 if n1 else 0,
        'n_neg':n0, 'p_prime_given_neg': p0/n0 if n0 else 0,
    }

def best_threshold(rows, key, direction='ge'):
    """Find threshold maximising balanced accuracy."""
    vals = sorted(set(r[key] for r in rows))
    best=(None, 0.0, 0.0, 0.0)
    for t in vals:
        tp=fp=tn=fn=0
        for r in rows:
            pred = (r[key]>=t) if direction=='ge' else (r[key]<=t)
            if pred and r['is_prime']: tp+=1
            elif pred and not r['is_prime']: fp+=1
            elif not pred and r['is_prime']: fn+=1
            else: tn+=1
        if tp+fn==0 or tn+fp==0: continue
        sens = tp/(tp+fn); spec = tn/(tn+fp)
        bal = (sens+spec)/2
        if bal>best[1]: best=(t, bal, sens, spec)
    return best

results = {'N':N, 'P':P, 'baseline':P/N}

# Continuous features
for key in ['nrci24','snap_weight','snap_dist','tpe','tpe5','curvature','sov_ratio']:
    c = corr_point_biserial(rows, key)
    # Try both directions
    bg = best_threshold(rows, key, 'ge')
    bl = best_threshold(rows, key, 'le')
    best = bg if bg[1]>=bl[1] else bl
    direction = 'ge' if bg[1]>=bl[1] else 'le'
    results[key] = {
        'correlation_with_prime': c,
        'best_threshold': best[0],
        'direction':      direction,
        'balanced_acc':   best[1],
        'sensitivity':    best[2],
        'specificity':    best[3],
    }

# Binary features
for key in ['atomic12','sovereign']:
    results[key] = cond_prob_binary(rows, key)

# Zeolla band: -1, 0, +1 — break out
zb = defaultdict(lambda: [0,0])
for r in rows:
    zb[r['zeolla_band']][0]+=1
    zb[r['zeolla_band']][1]+=r['is_prime']
results['zeolla_band'] = {str(k):{'count':v[0],'primes':v[1],'p_prime':v[1]/v[0]} for k,v in zb.items()}

# Mod30 wheel — the "ground truth" arithmetic sieve
mod = defaultdict(lambda: [0,0])
for r in rows:
    mod[r['mod30']][0]+=1
    mod[r['mod30']][1]+=r['is_prime']
results['mod30_residues'] = {str(k):{'count':v[0],'primes':v[1],'p_prime':v[1]/v[0]}
                              for k,v in sorted(mod.items())}

# Combined 2-gate sieves
def two_gate(rows, fa, fb, name):
    tp=fp=tn=fn=0
    for r in rows:
        pred = fa(r) and fb(r)
        if pred and r['is_prime']: tp+=1
        elif pred and not r['is_prime']: fp+=1
        elif not pred and r['is_prime']: fn+=1
        else: tn+=1
    sens = tp/(tp+fn) if tp+fn else 0
    spec = tn/(tn+fp) if tn+fp else 0
    prec = tp/(tp+fp) if tp+fp else 0
    return {'name':name,'tp':tp,'fp':fp,'tn':tn,'fn':fn,
            'sensitivity':sens,'specificity':spec,'precision':prec,
            'accuracy':(tp+tn)/(tp+fp+tn+fn)}

results['two_gates'] = [
    two_gate(rows, lambda r:r['zeolla_band']!=0,
                  lambda r:True,
                  'Zeolla band only (n in 6k±1)'),
    two_gate(rows, lambda r:r['zeolla_band']!=0,
                  lambda r:r['atomic12']==1,
                  'Zeolla + Noumenal Atomic12'),
    two_gate(rows, lambda r:r['zeolla_band']!=0,
                  lambda r:r['tpe']<=4,
                  'Zeolla + low TPE (<=4)'),
    two_gate(rows, lambda r:r['mod30'] in (1,7,11,13,17,19,23,29),
                  lambda r:True,
                  'Mod30 coprime residues only'),
    two_gate(rows, lambda r:r['mod30'] in (1,7,11,13,17,19,23,29),
                  lambda r:r['atomic12']==1,
                  'Mod30 coprime + Noumenal Atomic12'),
    two_gate(rows, lambda r:r['mod30'] in (1,7,11,13,17,19,23,29),
                  lambda r:r['tpe']<=4,
                  'Mod30 coprime + low TPE'),
    two_gate(rows, lambda r:r['snap_weight']<=12,
                  lambda r:r['zeolla_band']!=0,
                  'Light Golay codeword (w<=12) + Zeolla'),
]

with open(OUT,'w') as f:
    json.dump(results, f, indent=2, default=str)

# Pretty print
print("\n=== SIGNAL CORRELATIONS WITH PRIMALITY ===")
print(f"Baseline π(N)/N = {results['baseline']*100:.2f}%")
print(f"\n{'Signal':<15}{'corr':>10}{'best_t':>10}{'dir':>5}{'balAcc':>10}{'sens':>8}{'spec':>8}")
for k in ['nrci24','snap_weight','snap_dist','tpe','tpe5','curvature','sov_ratio']:
    v = results[k]
    print(f"{k:<15}{v['correlation_with_prime']:>10.4f}{str(v['best_threshold']):>10}{v['direction']:>5}"
          f"{v['balanced_acc']:>10.4f}{v['sensitivity']:>8.3f}{v['specificity']:>8.3f}")

print("\nBinary features:")
for k in ['atomic12','sovereign']:
    v = results[k]
    print(f"  {k}: P(prime|=1)={v['p_prime_given_pos']:.4f} (n={v['n_pos']}), "
          f"P(prime|=0)={v['p_prime_given_neg']:.4f} (n={v['n_neg']})")

print("\nTwo-gate sieves:")
for g in results['two_gates']:
    print(f"  {g['name']:<55} prec={g['precision']:.4f}  sens={g['sensitivity']:.4f}  acc={g['accuracy']:.4f}")

print("\nMod30 residues (number-theoretic ground truth):")
for r,d in sorted(results['mod30_residues'].items(), key=lambda x:int(x[0])):
    print(f"  mod30 = {r:>3}: {d['count']:>4} numbers, {d['primes']:>3} primes ({d['p_prime']*100:.1f}%)")
