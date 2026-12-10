"""
PHASE 8 — VISUALIZATIONS
========================
Produces:
  viz/01_signal_landscape.png      — NRCI / weight / atomicity across n
  viz/02_atomicity_lift.png        — P(prime | atomic) vs baseline
  viz/03_mode_deep_scaling.png     — Precision/Sens/F1 vs scale
  viz/04_pre_filter_survival.png   — UBP survival rate (Noumenal Bound)
  viz/05_signal_correlation.png    — bar chart of all signal correlations
  viz/06_seed_saturation.png       — why 12-bit fails, 18-bit holds
"""
import os, csv, json, math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

os.makedirs('viz', exist_ok=True)

# ---------- Load data ----------
rows=[]
with open('results/diagnostic_landscape.csv') as f:
    for r in csv.DictReader(f):
        rows.append({k:(float(v) if '.' in v or 'e' in v.lower() else int(v))
                     if k not in ('n',) else int(v) for k,v in r.items()})

# Fix typing: nrci24, curvature, sov_ratio are floats; others int
for r in rows:
    for k in ('nrci24','curvature','sov_ratio'):
        r[k] = float(r[k])
    for k in ('n','is_prime','mod30','snap_weight','snap_dist','atomic12','tpe','tpe5','zeolla_band','sovereign'):
        r[k] = int(r[k])

with open('results/signal_analysis.json') as f:
    sig = json.load(f)

scale_rows=[]
with open('results/large_scale_validation.csv') as f:
    for r in csv.DictReader(f):
        scale_rows.append(r)

primes_rows = [r for r in rows if r['is_prime']==1]
comp_rows   = [r for r in rows if r['is_prime']==0]

# ============================================================
# 1. Signal landscape: NRCI24 scatter (prime vs composite) over n
# ============================================================
fig, axes = plt.subplots(2, 2, figsize=(13, 9))
fig.suptitle('UBP Prime Signal Landscape (n = 2 .. 3000)', fontsize=14, fontweight='bold')

ax = axes[0,0]
ax.scatter([r['n'] for r in comp_rows], [r['nrci24'] for r in comp_rows],
           s=3, c='lightgray', alpha=0.5, label='composite')
ax.scatter([r['n'] for r in primes_rows], [r['nrci24'] for r in primes_rows],
           s=8, c='crimson', alpha=0.8, label='prime')
ax.set_xlabel('n'); ax.set_ylabel('NRCI24 (Gray-Golay-Leech)')
ax.set_title('NRCI24 — the "Shadow" measurement')
ax.legend(loc='lower right'); ax.grid(alpha=0.3)

ax = axes[0,1]
ax.scatter([r['n'] for r in comp_rows], [r['snap_dist'] for r in comp_rows],
           s=3, c='lightgray', alpha=0.5, label='composite')
ax.scatter([r['n'] for r in primes_rows], [r['snap_dist'] for r in primes_rows],
           s=8, c='crimson', alpha=0.8, label='prime')
ax.set_xlabel('n'); ax.set_ylabel('Hamming distance to nearest Golay codeword')
ax.set_title('Snap distance — UBP "correction work"')
ax.legend(loc='upper right'); ax.grid(alpha=0.3)

ax = axes[1,0]
ax.scatter([r['n'] for r in comp_rows], [r['tpe'] for r in comp_rows],
           s=3, c='lightgray', alpha=0.5, label='composite')
ax.scatter([r['n'] for r in primes_rows], [r['tpe'] for r in primes_rows],
           s=8, c='crimson', alpha=0.8, label='prime')
ax.set_xlabel('n'); ax.set_ylabel('TPE: Hamming(v(n), v(n-1) XOR v(n+1))')
ax.set_title('Topological Parity Error — "noise calculation"')
ax.legend(loc='upper right'); ax.grid(alpha=0.3)

ax = axes[1,1]
# Atomicity histogram by primality
atomic_p = sum(1 for r in primes_rows if r['atomic12']==1)
non_atomic_p = len(primes_rows) - atomic_p
atomic_c = sum(1 for r in comp_rows if r['atomic12']==1)
non_atomic_c = len(comp_rows) - atomic_c
labels = ['Atomic12=1', 'Atomic12=0']
prime_pct = [atomic_p/(atomic_p+atomic_c)*100,
             non_atomic_p/(non_atomic_p+non_atomic_c)*100]
ax.bar(labels, prime_pct, color=['crimson','lightgray'], edgecolor='black')
for i,v in enumerate(prime_pct):
    ax.text(i, v+0.5, f'{v:.1f}%', ha='center', fontweight='bold')
ax.set_ylabel('P(prime | feature)  %')
ax.set_title('Noumenal Atomicity: the strongest UBP signal')
ax.axhline(y=sig['baseline']*100, color='blue', linestyle='--',
           label=f'baseline {sig["baseline"]*100:.2f}%')
ax.legend(); ax.grid(alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('viz/01_signal_landscape.png', dpi=140, bbox_inches='tight')
plt.close()
print('Wrote viz/01_signal_landscape.png')

# ============================================================
# 2. Atomicity lift visualization
# ============================================================
fig, ax = plt.subplots(figsize=(9, 6))
features = ['atomic12','sovereign']
p_pos = [sig[f]['p_prime_given_pos']*100 for f in features]
p_neg = [sig[f]['p_prime_given_neg']*100 for f in features]
baseline = sig['baseline']*100
x = np.arange(len(features))
ax.bar(x-0.2, p_pos, 0.4, label='feature = 1', color='crimson')
ax.bar(x+0.2, p_neg, 0.4, label='feature = 0', color='steelblue')
ax.axhline(y=baseline, color='black', linestyle='--', label=f'baseline {baseline:.2f}%')
ax.set_xticks(x); ax.set_xticklabels(['Noumenal Atomic12','Sovereign Anchor'])
ax.set_ylabel('P(prime | feature)  %')
ax.set_title('UBP Binary Signal Lift vs Baseline (n=5..3000)', fontweight='bold')
for i,(pp,pn) in enumerate(zip(p_pos,p_neg)):
    ax.text(i-0.2, pp+0.4, f'{pp:.2f}%', ha='center', fontsize=10, fontweight='bold')
    ax.text(i+0.2, pn+0.4, f'{pn:.2f}%', ha='center', fontsize=10)
ax.legend(); ax.grid(alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('viz/02_atomicity_lift.png', dpi=140, bbox_inches='tight')
plt.close()
print('Wrote viz/02_atomicity_lift.png')

# ============================================================
# 3. MODE-DEEP scaling: precision, sensitivity, F1 vs n
# ============================================================
labels = [r['range'] for r in scale_rows]
xs = list(range(len(labels)))
prec = [float(r['precision']) for r in scale_rows]
sens = [float(r['sensitivity']) for r in scale_rows]
f1   = [float(r['f1'])         for r in scale_rows]
fig, ax = plt.subplots(figsize=(9, 6))
ax.plot(xs, prec, 'o-', label='Precision', color='crimson', lw=2, ms=10)
ax.plot(xs, sens, 's-', label='Sensitivity', color='steelblue', lw=2, ms=10)
ax.plot(xs, f1,   '^-', label='F1', color='darkorange', lw=2, ms=10)
ax.set_xticks(xs); ax.set_xticklabels(labels)
ax.set_ylim(0.85, 1.02)
ax.set_xlabel('Range scale'); ax.set_ylabel('score')
ax.set_title('UBP-Deep Sieve scaling (MODE-DEEP: UBP → Miller-Rabin)', fontweight='bold')
for x,y in zip(xs, prec): ax.annotate(f'{y:.4f}', (x,y), textcoords='offset points', xytext=(0,8), ha='center', fontsize=9, color='crimson')
for x,y in zip(xs, sens): ax.annotate(f'{y:.4f}', (x,y), textcoords='offset points', xytext=(0,-15), ha='center', fontsize=9, color='steelblue')
ax.legend(loc='lower left'); ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig('viz/03_mode_deep_scaling.png', dpi=140, bbox_inches='tight')
plt.close()
print('Wrote viz/03_mode_deep_scaling.png')

# ============================================================
# 4. UBP pre-filter survival rate (the Noumenal Bound)
# ============================================================
surv = [float(r['ubp_survival_pct']) for r in scale_rows]
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(labels, surv, color='teal', edgecolor='black')
for b,v in zip(bars, surv):
    ax.text(b.get_x()+b.get_width()/2, v+0.3, f'{v:.2f}%', ha='center', fontweight='bold')
ax.axhline(y=21.5, color='red', linestyle='--', label='~21.5% Noumenal Bound')
ax.set_ylabel('UBP pre-filter survival rate  %')
ax.set_title('The Noumenal Bound: ~1/5 of candidates survive UBP, invariant across scale',
             fontweight='bold')
ax.set_ylim(0, 30); ax.legend(); ax.grid(alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('viz/04_pre_filter_survival.png', dpi=140, bbox_inches='tight')
plt.close()
print('Wrote viz/04_pre_filter_survival.png')

# ============================================================
# 5. Signal correlations bar chart
# ============================================================
features = ['nrci24','snap_weight','snap_dist','tpe','tpe5','curvature','sov_ratio']
corrs = [sig[f]['correlation_with_prime'] for f in features]
fig, ax = plt.subplots(figsize=(10, 5))
colors = ['crimson' if c>0 else 'steelblue' for c in corrs]
ax.barh(features, corrs, color=colors, edgecolor='black')
ax.axvline(x=0, color='black', linewidth=0.6)
ax.set_xlabel('Point-biserial correlation with primality')
ax.set_title('UBP continuous-feature correlations (n=5..3000)', fontweight='bold')
for i,c in enumerate(corrs):
    ax.text(c+0.001 if c>=0 else c-0.001, i, f'{c:+.4f}',
            va='center', ha='left' if c>=0 else 'right', fontweight='bold')
ax.grid(alpha=0.3, axis='x')
plt.tight_layout()
plt.savefig('viz/05_signal_correlation.png', dpi=140, bbox_inches='tight')
plt.close()
print('Wrote viz/05_signal_correlation.png')

# ============================================================
# 6. Seed-space saturation (why adaptive width matters)
# ============================================================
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
def seed(n,w):
    nc = int(n)&((1<<w)-1); return nc ^ (nc>>1)

widths = [8,12,16,20,24]
xs = np.linspace(2, 50000, 50, dtype=int)
fig, ax = plt.subplots(figsize=(10,6))
for w in widths:
    seen = set(); saturations=[]
    upto = 0
    for x in xs:
        while upto < x:
            upto += 1
            if is_prime_truth(upto):
                seen.add(seed(upto, w))
        saturations.append(len(seen)/(1<<w)*100)
    ax.plot(xs, saturations, lw=2, marker='o', ms=4, label=f'{w}-bit seed')
ax.set_xscale('log')
ax.set_xlabel('n (log scale)'); ax.set_ylabel('Prime-seed space saturation  %')
ax.set_title('Seed-space saturation: why 12-bit Atomicity fails at scale', fontweight='bold')
ax.axhline(y=50, color='red', linestyle='--', alpha=0.5, label='50% (atomicity collapse)')
ax.legend(); ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig('viz/06_seed_saturation.png', dpi=140, bbox_inches='tight')
plt.close()
print('Wrote viz/06_seed_saturation.png')

print('\nAll visualizations complete.')
