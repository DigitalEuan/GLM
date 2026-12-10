"""
UBP League 1: Higher-Order Radiative Corrections to 1/α
========================================================
Goal: Close the +0.0196% gap between UBP baseline (137 + L = 137.062891)
and CODATA 2022 (137.035999177) using ONLY substrate-derived terms
(L, w, Y, σ, π) — zero free parameters.

All arithmetic is exact Fraction. Exhaustive search over correction
candidates built from the monadic substrate.
"""

from fractions import Fraction
import json
import math
import itertools

# ============================================================
# 1. EXACT SUBSTRATE CONSTRUCTION
# ============================================================

PI_CF = [
    3, 7, 15, 1, 292, 1, 1, 1, 2, 1, 3, 1, 14, 2, 1, 1, 2, 2, 2, 2,
    1, 84, 2, 1, 1, 15, 3, 13, 1, 4, 2, 6, 6, 99, 1, 2, 2, 6, 3, 5,
    1, 1, 6, 8, 1, 7, 1, 6, 1, 99, 7, 4, 1, 3, 3, 1, 4, 1
]

def cf_to_rational(coeffs):
    """Convert continued fraction coefficients to exact Fraction."""
    if not coeffs:
        return Fraction(0, 1)
    x = Fraction(coeffs[-1], 1)
    for c in reversed(coeffs[:-1]):
        x = Fraction(c, 1) + Fraction(1, 1) / x
    return x

def get_pi(terms=50):
    return cf_to_rational(PI_CF[:terms])

def get_e(terms=50):
    coeffs = [2]
    k = 2
    while len(coeffs) < terms:
        coeffs.extend([1, k, 1])
        k += 2
    return cf_to_rational(coeffs[:terms])

def get_phi(terms=50):
    return cf_to_rational([1] * terms)

# Build exact substrate
pi = get_pi(50)
e  = get_e(50)
phi = get_phi(50)

Y_inv = pi + Fraction(2, 1) / pi
Y = Fraction(1, 1) / Y_inv

monad = pi * phi * e
H = int(monad)  # 13
w = monad - Fraction(H, 1)
L = w / Fraction(13, 1)
sigma = Fraction(29, 24)
L_s = L * sigma

# CODATA 2022 target
ALPHA_INV_CODATA = Fraction(137035999177, 1000000000)  # 137.035999177

# UBP baseline
ALPHA_INV_BASELINE = Fraction(137, 1) + L

# The gap we need to close
GAP = ALPHA_INV_BASELINE - ALPHA_INV_CODATA  # positive = overshoot

print("=" * 80)
print("UBP LEAGUE 1: RADIATIVE CORRECTION SEARCH FOR 1/α")
print("=" * 80)
print(f"Substrate (exact Fractions):")
print(f"  π  = {float(pi):.15f}")
print(f"  e  = {float(e):.15f}")
print(f"  φ  = {float(phi):.15f}")
print(f"  Y  = {float(Y):.15f}")
print(f"  L  = {float(L):.15f}")
print(f"  w  = {float(w):.15f}")
print(f"  σ  = {float(sigma):.15f}")
print(f"  Ls = {float(L_s):.15f}")
print(f"Baseline 1/α = 137 + L = {float(ALPHA_INV_BASELINE):.10f}")
print(f"CODATA 2022   = {float(ALPHA_INV_CODATA):.10f}")
print(f"GAP (baseline - CODATA) = {float(GAP):.10f} ({float(GAP)/float(ALPHA_INV_CODATA)*100:.6f}%)")
print()

# ============================================================
# 2. DEFINE CORRECTION CANDIDATE SPACE
# ============================================================
# Each candidate is a correction term SUBTRACTED from the baseline:
#   1/α = 137 + L - correction
# We want correction ≈ GAP

# Build the primitive term pool
terms = {
    'L':      L,
    'L²':     L * L,
    'L³':     L * L * L,
    'w':      w,
    'w²':     w * w,
    'Y':      Y,
    'Y²':     Y * Y,
    'σ':      sigma,
    'L·σ':    L * sigma,
    'L²·σ':   L * L * sigma,
    'L·Y':    L * Y,
    'L/w':    L / w,
    'w/Y':    w / Y,
    'L·w':    L * w,
    '1/π':    Fraction(1, 1) / pi,
    '1/π²':   Fraction(1, 1) / (pi * pi),
    'L/π':    L / pi,
    'L²/π':   L * L / pi,
    'L/2π':   L / (Fraction(2, 1) * pi),
    'L²/2π':  L * L / (Fraction(2, 1) * pi),
    'w/π':    w / pi,
    'w/13':   w / Fraction(13, 1),  # = L (redundant, verify)
    'Y/π':    Y / pi,
    'L·σ²':   L * sigma * sigma,
    'σ²':     sigma * sigma,
    'L³/π':   L * L * L / pi,
    'L²/w':   L * L / w,
    'L³/w':   L * L * L / w,
    'L/w²':   L / (w * w),
    'Y³':     Y * Y * Y,
    'L·Y²':   L * Y * Y,
    'w·Y':    w * Y,
    'w·σ':    w * sigma,
}

print("Primitive term pool:")
for name, val in terms.items():
    print(f"  {name:<12} = {float(val):.15f}")
print()

# ============================================================
# 3. SINGLE-TERM CORRECTION SEARCH
# ============================================================

print("-" * 80)
print("PHASE 1: Single-term corrections (137 + L - term)")
print("-" * 80)

single_results = []
for name, val in terms.items():
    result = ALPHA_INV_BASELINE - val
    error = result - ALPHA_INV_CODATA
    error_pct = abs(float(error)) / float(ALPHA_INV_CODATA) * 100
    single_results.append({
        'formula': f"137 + L - {name}",
        'value': float(result),
        'error': float(error),
        'error_pct': error_pct,
        'term_name': name,
    })

single_results.sort(key=lambda x: x['error_pct'])
for r in single_results[:10]:
    marker = " ★" if r['error_pct'] < 0.001 else ""
    print(f"  {r['formula']:<28} = {r['value']:.10f}  err: {r['error_pct']:.8f}%{marker}")
print()

# ============================================================
# 4. TWO-TERM CORRECTION SEARCH
# ============================================================

print("-" * 80)
print("PHASE 2: Two-term corrections (137 + L - (a + b))")
print("-" * 80)

term_names = list(terms.keys())
two_results = []

for i in range(len(term_names)):
    for j in range(i, len(term_names)):
        a_name, b_name = term_names[i], term_names[j]
        a_val, b_val = terms[a_name], terms[b_name]
        # Try both + and - combinations
        for op_name, op_fn in [('+', lambda a,b: a+b), ('-', lambda a,b: a-b)]:
            correction = op_fn(a_val, b_val)
            result = ALPHA_INV_BASELINE - correction
            error = result - ALPHA_INV_CODATA
            error_pct = abs(float(error)) / float(ALPHA_INV_CODATA) * 100
            two_results.append({
                'formula': f"137 + L - ({a_name} {op_name} {b_name})",
                'value': float(result),
                'error': float(error),
                'error_pct': error_pct,
            })
        # Also try: 137 + L - a + b (i.e. correction = a - b)
        # Already covered by the '-' case above when we swap

two_results.sort(key=lambda x: x['error_pct'])
for r in two_results[:15]:
    marker = " ★★" if r['error_pct'] < 0.0001 else (" ★" if r['error_pct'] < 0.001 else "")
    print(f"  {r['formula']:<45} = {r['value']:.10f}  err: {r['error_pct']:.10f}%{marker}")
print()

# ============================================================
# 5. WEIGHTED SINGLE-TERM SEARCH (rational coefficients)
# ============================================================

print("-" * 80)
print("PHASE 3: Rational-weighted single terms (137 + L - (p/q)·term)")
print("  Testing small integer ratios p/q ∈ {1/2, 1/3, 2/3, 1/4, 3/4, 1/5, 2/5, 3/5, 4/5, ...}")
print("-" * 80)

weighted_results = []
small_ratios = []
for p in range(1, 20):
    for q in range(1, 20):
        r = Fraction(p, q)
        if r not in small_ratios:
            small_ratios.append(r)

for name, val in terms.items():
    for r in small_ratios:
        if r == 0:
            continue
        correction = r * val
        result = ALPHA_INV_BASELINE - correction
        error = result - ALPHA_INV_CODATA
        error_pct = abs(float(error)) / float(ALPHA_INV_CODATA) * 100
        if error_pct < 0.01:  # Only keep near-misses
            weighted_results.append({
                'formula': f"137 + L - ({r})*{name}",
                'value': float(result),
                'error': float(error),
                'error_pct': error_pct,
                'ratio': str(r),
                'term': name,
            })

weighted_results.sort(key=lambda x: x['error_pct'])
for r in weighted_results[:20]:
    marker = " ★★" if r['error_pct'] < 0.0001 else (" ★" if r['error_pct'] < 0.001 else "")
    print(f"  {r['formula']:<45} = {r['value']:.10f}  err: {r['error_pct']:.10f}%{marker}")
print()

# ============================================================
# 6. STRUCTURED QED-INSPIRED CORRECTIONS
# ============================================================

print("-" * 80)
print("PHASE 4: QED-inspired structured corrections")
print("  Testing forms: L - L²/(2π), L·(1 - L/(2π)), etc.")
print("-" * 80)

qed_candidates = [
    # Classic QED vacuum polarization analog
    ("L - L²/(2π)",         L - L*L / (Fraction(2,1) * pi)),
    ("L - L²/(2π) + L³/(3π²)", L - L*L/(Fraction(2,1)*pi) + L*L*L/(Fraction(3,1)*pi*pi)),
    ("L·(1 - L/(2π))",     L * (Fraction(1,1) - L/(Fraction(2,1)*pi))),
    ("L·(1 - L/(2π))²",    L * (Fraction(1,1) - L/(Fraction(2,1)*pi))**2),

    # Leech shear variants
    ("L - L·σ/13",         L - L_s / Fraction(13,1)),
    ("L - L_s/13²",        L_s / Fraction(169,1)),
    ("L - L²·σ",           L - L*L*sigma),
    ("L - L_s²",           L - L_s*L_s),
    ("L·(1 - σ/13)",       L * (Fraction(1,1) - sigma/Fraction(13,1))),
    ("L - L_s·Y",          L - L_s * Y),
    ("L - L_s/π",          L - L_s / pi),
    ("L - L_s²/π",         L - L_s*L_s/pi),

    # Wobble-based
    ("L - w/13²",          L - w / Fraction(169,1)),
    ("L - w²/13",          L - w*w / Fraction(13,1)),
    ("L - L·w",            L - L*w),
    ("L - L·w/π",          L - L*w/pi),
    ("L - w·Y/13",         L - w*Y/Fraction(13,1)),

    # Cross-term combinations
    ("L - L·Y·σ",          L - L*Y*sigma),
    ("L - L²·Y",           L - L*L*Y),
    ("L - Y²/13",          L - Y*Y/Fraction(13,1)),
    ("L - (L²+L_s²)/π",    L - (L*L + L_s*L_s)/pi),
    ("L - L·(σ-1)/13",     L - L*(sigma-Fraction(1,1))/Fraction(13,1)),

    # Dimensional ratios
    ("L - L/(13·π)",       L - L/(Fraction(13,1)*pi)),
    ("L - L²/(13·π)",      L - L*L/(Fraction(13,1)*pi)),
    ("L - L/(w·π)",        L - L/(w*pi)),
    ("L - w/(13·π·σ)",     L - w/(Fraction(13,1)*pi*sigma)),

    # 2-loop QED analog with substrate
    ("L - L²/(2π) - L_s/π²", L - L*L/(Fraction(2,1)*pi) - L_s/(pi*pi)),
    ("L - L²/(2π) + L·Y/π",  L - L*L/(Fraction(2,1)*pi) + L*Y/pi),
    ("L - L²/(2π) - Y²/π",   L - L*L/(Fraction(2,1)*pi) - Y*Y/pi),
    ("L - L²/(2π) - w/13²",  L - L*L/(Fraction(2,1)*pi) - w/Fraction(169,1)),

    # Exact match search: what correction = GAP exactly?
    # GAP ≈ 0.02689... Let's see what term combinations hit this
    ("L·σ",                L_s),  # = 0.07599...
    ("L·σ²",               L * sigma * sigma),
    ("L·(σ-1)",            L * (sigma - Fraction(1,1))),
    ("L·(σ-1)/σ",          L * (sigma - Fraction(1,1)) / sigma),
    ("L·σ/(σ+1)",          L_s / (sigma + Fraction(1,1))),
    ("L·(σ²-1)",           L * (sigma*sigma - Fraction(1,1))),
    ("w - L",              w - L),  # = 12*L, check
    ("(w-13L)/13",         (w - Fraction(13,1)*L)/Fraction(13,1)),
]

qed_results = []
for name, val in qed_candidates:
    # Try as direct correction AND as the entire formula
    result_direct = ALPHA_INV_BASELINE - val
    error_direct = result_direct - ALPHA_INV_CODATA
    error_pct_direct = abs(float(error_direct)) / float(ALPHA_INV_CODATA) * 100

    qed_results.append({
        'formula': f"137 + L - ({name})",
        'value': float(result_direct),
        'error': float(error_direct),
        'error_pct': error_pct_direct,
    })

qed_results.sort(key=lambda x: x['error_pct'])
for r in qed_results[:20]:
    marker = " ★★★" if r['error_pct'] < 0.00001 else (" ★★" if r['error_pct'] < 0.0001 else (" ★" if r['error_pct'] < 0.001 else ""))
    print(f"  {r['formula']:<50} = {r['value']:.10f}  err: {r['error_pct']:.10f}%{marker}")
print()

# ============================================================
# 7. EXACT GAP ANALYSIS
# ============================================================

print("-" * 80)
print("PHASE 5: Exact gap decomposition")
print("  GAP = baseline - CODATA. What substrate expression equals GAP?")
print("-" * 80)

gap_float = float(GAP)
print(f"  GAP (exact Fraction) = {GAP}")
print(f"  GAP (float)          = {gap_float:.15f}")
print()

# Factor the gap against primitives
print("  GAP / primitive ratios:")
ratios = []
for name, val in terms.items():
    if float(val) != 0:
        ratio = GAP / val
        ratios.append((name, float(ratio), ratio))
ratios.sort(key=lambda x: abs(x[1] - round(x[1])))  # Closest to integer first

for name, ratio_f, ratio_exact in ratios[:15]:
    nearest_int = round(ratio_f)
    residual = ratio_f - nearest_int
    print(f"    GAP / {name:<12} = {ratio_f:.10f}  (nearest int: {nearest_int}, residual: {residual:.10f})")

print()

# Try: GAP = a*L + b*L² + c*L_s + d*w + e*Y for small integer a,b,c,d,e
print("  Integer-coefficient linear combination search:")
print("  GAP = a·L + b·L² + c·Ls + d·w + e·Y  (a,b,c,d,e ∈ {-5..5})")

best_linear = None
best_linear_err = float('inf')

basis_names = ['L', 'L²', 'Ls', 'w', 'Y']
basis_vals  = [L, L*L, L_s, w, Y]

for a in range(-5, 6):
    for b in range(-5, 6):
        for c in range(-5, 6):
            for d in range(-5, 6):
                for e in range(-5, 6):
                    candidate = a*L + b*L*L + c*L_s + d*w + e*Y
                    err = abs(float(candidate - GAP))
                    if err < best_linear_err:
                        best_linear_err = err
                        best_linear = (a, b, c, d, e, err)

if best_linear:
    a, b, c, d, e, err = best_linear
    print(f"  Best: {a}·L + {b}·L² + {c}·Ls + {d}·w + {e}·Y")
    reconstructed = a*L + b*L*L + c*L_s + d*w + e*Y
    print(f"  Value:  {float(reconstructed):.15f}")
    print(f"  GAP:    {gap_float:.15f}")
    print(f"  Error:  {err:.15e}")
    final_alpha = ALPHA_INV_BASELINE - reconstructed
    print(f"  Resulting 1/α = {float(final_alpha):.10f}")
    print(f"  vs CODATA     = {float(ALPHA_INV_CODATA):.10f}")
    final_err_pct = abs(float(final_alpha - ALPHA_INV_CODATA)) / float(ALPHA_INV_CODATA) * 100
    print(f"  Final error: {final_err_pct:.10f}%")

print()

# ============================================================
# 8. GENERALIZED CORRECTION: 137 + f(L, w, Y, σ, π)
# ============================================================

print("-" * 80)
print("PHASE 6: Free-form rational expression search")
print("  1/α = 137 + L - Σ (p_i/q_i) · T_i  for multi-term combinations")
print("-" * 80)

# Use a greedy approach: find the best single rational-weighted term,
# then the best pair, etc.
from functools import reduce

# Expanded pool with higher powers and cross terms
expanded = {}
for n1, v1 in terms.items():
    expanded[n1] = v1
    # Squares of single terms
    if n1 + '²' not in expanded:
        expanded[n1 + '²'] = v1 * v1
    # Cubes
    if n1 + '³' not in expanded:
        expanded[n1 + '³'] = v1 * v1 * v1

# Add key cross terms
cross_pairs = [
    ('L', 'Y'), ('L', 'σ'), ('L', 'w'), ('L', 'π'),
    ('Y', 'σ'), ('Y', 'w'), ('w', 'σ'),
    ('L²', 'Y'), ('L²', 'σ'), ('L²', 'w'),
    ('L·σ', 'Y'), ('L·σ', 'w'), ('L·Y', 'σ'),
]
for n1, n2 in cross_pairs:
    if n1 in terms and n2 in terms:
        expanded[f"{n1}·{n2}"] = terms[n1] * terms[n2]

# Phase 6a: Best single weighted term
print("\n  6a. Best single weighted correction: 137 + L - (p/q)·T")
best_single_w = None
best_single_w_err = float('inf')

for name, val in expanded.items():
    if float(val) == 0:
        continue
    # Target ratio: GAP / val
    target_ratio = GAP / val
    # Find nearest simple fraction
    for q in range(1, 50):
        p_float = float(target_ratio) * q
        p = round(p_float)
        if p == 0:
            continue
        r = Fraction(p, q)
        correction = r * val
        result = ALPHA_INV_BASELINE - correction
        err_pct = abs(float(result - ALPHA_INV_CODATA)) / float(ALPHA_INV_CODATA) * 100
        if err_pct < best_single_w_err:
            best_single_w_err = err_pct
            best_single_w = (name, p, q, r, err_pct, float(result))

if best_single_w:
    name, p, q, r, err_pct, val = best_single_w
    print(f"  Best: 137 + L - ({p}/{q})·{name} = {val:.10f}  err: {err_pct:.10f}%")

# Phase 6b: Best two-term weighted correction
print("\n  6b. Best two-term weighted: 137 + L - (r1·T1 + r2·T2)")
best_two_w = None
best_two_w_err = float('inf')

exp_names = list(expanded.keys())
exp_vals = list(expanded.values())

# Sample a grid of rational weights
weight_grid = []
for p in range(-6, 7):
    for q in range(1, 8):
        r = Fraction(p, q)
        if r not in weight_grid:
            weight_grid.append(r)

for i in range(len(exp_names)):
    for j in range(i, len(exp_names)):
        n1, v1 = exp_names[i], exp_vals[i]
        n2, v2 = exp_names[j], exp_vals[j]
        if float(v1) == 0 or float(v2) == 0:
            continue
        for r1 in weight_grid:
            if r1 == 0:
                continue
            correction1 = r1 * v1
            residual_gap = GAP - correction1
            # Optimal r2 = residual_gap / v2
            if float(v2) != 0:
                r2_opt = residual_gap / v2
                # Try nearest small fractions
                for q2 in range(1, 12):
                    p2 = round(float(r2_opt) * q2)
                    if p2 == 0 and float(r2_opt) != 0:
                        continue
                    r2 = Fraction(p2, q2)
                    correction = r1 * v1 + r2 * v2
                    result = ALPHA_INV_BASELINE - correction
                    err_pct = abs(float(result - ALPHA_INV_CODATA)) / float(ALPHA_INV_CODATA) * 100
                    if err_pct < best_two_w_err:
                        best_two_w_err = err_pct
                        best_two_w = (n1, n2, r1, r2, err_pct, float(result))

if best_two_w:
    n1, n2, r1, r2, err_pct, val = best_two_w
    print(f"  Best: 137 + L - ({r1}·{n1} + {r2}·{n2}) = {val:.10f}  err: {err_pct:.10f}%")

# Phase 6c: Three-term (limited search)
print("\n  6c. Best three-term weighted (top basis terms only)")

# Use only the top ~12 most promising basis terms
top_basis = ['L', 'L²', 'L³', 'L·σ', 'L²·σ', 'L·Y', 'L/w', 'w/π',
             'Y', 'Y²', '1/π', 'L²/2π', 'L/2π', 'w', 'w²', 'σ', 'L_s²']
top_basis = [n for n in top_basis if n in expanded]

best_three_w = None
best_three_w_err = float('inf')

weight_grid_3 = []
for p in range(-4, 5):
    for q in range(1, 5):
        r = Fraction(p, q)
        if r not in weight_grid_3 and r != 0:
            weight_grid_3.append(r)

for i in range(len(top_basis)):
    for j in range(i, len(top_basis)):
        for k in range(j, len(top_basis)):
            n1, n2, n3 = top_basis[i], top_basis[j], top_basis[k]
            v1, v2, v3 = expanded[n1], expanded[n2], expanded[n3]
            for r1 in weight_grid_3:
                for r2 in weight_grid_3:
                    correction_12 = r1*v1 + r2*v2
                    residual = GAP - correction_12
                    if float(v3) != 0:
                        r3_opt = residual / v3
                        for q3 in range(1, 8):
                            p3 = round(float(r3_opt) * q3)
                            r3 = Fraction(p3, q3)
                            correction = correction_12 + r3*v3
                            result = ALPHA_INV_BASELINE - correction
                            err_pct = abs(float(result - ALPHA_INV_CODATA)) / float(ALPHA_INV_CODATA) * 100
                            if err_pct < best_three_w_err:
                                best_three_w_err = err_pct
                                best_three_w = (n1, n2, n3, r1, r2, r3, err_pct, float(result))

if best_three_w:
    n1, n2, n3, r1, r2, r3, err_pct, val = best_three_w
    print(f"  Best: 137 + L - ({r1}·{n1} + {r2}·{n2} + {r3}·{n3}) = {val:.10f}  err: {err_pct:.10f}%")

print()

# ============================================================
# 9. FINAL SUMMARY & RECOMMENDATIONS
# ============================================================

print("=" * 80)
print("LEAGUE 1 RESULTS SUMMARY")
print("=" * 80)

# Collect all results
all_results = []
for r in single_results:
    all_results.append(('Phase 1', r['formula'], r['error_pct'], r['value']))
for r in two_results[:50]:
    all_results.append(('Phase 2', r['formula'], r['error_pct'], r['value']))
for r in weighted_results[:50]:
    all_results.append(('Phase 3', r['formula'], r['error_pct'], r['value']))
for r in qed_results:
    all_results.append(('Phase 4', r['formula'], r['error_pct'], r['value']))

all_results.sort(key=lambda x: x[2])

print("\nTop 25 corrections across all phases:")
print(f"{'Phase':<10} {'Formula':<55} {'Error%':<15} {'1/α Value'}")
print("-" * 100)
for phase, formula, err_pct, val in all_results[:25]:
    marker = " ★★★" if err_pct < 0.00001 else (" ★★" if err_pct < 0.0001 else (" ★" if err_pct < 0.001 else ""))
    print(f"{phase:<10} {formula:<55} {err_pct:<15.10f} {val:.10f}{marker}")

# Save master report
report = {
    "league": 1,
    "target": "Radiative corrections to 1/α",
    "baseline": {
        "formula": "137 + L",
        "value": float(ALPHA_INV_BASELINE),
        "codata_2022": float(ALPHA_INV_CODATA),
        "gap": float(GAP),
        "error_pct": float(GAP) / float(ALPHA_INV_CODATA) * 100
    },
    "substrate": {
        "pi": float(pi), "e": float(e), "phi": float(phi),
        "Y": float(Y), "L": float(L), "w": float(w),
        "sigma": float(sigma), "L_s": float(L_s)
    },
    "top_corrections": [
        {"rank": i+1, "phase": phase, "formula": formula, "error_pct": err_pct, "value": val}
        for i, (phase, formula, err_pct, val) in enumerate(all_results[:50])
    ]
}

with open("league1_alpha_radiative_results.json", "w") as f:
    json.dump(report, f, indent=2)

print(f"\nFull report: league1_alpha_radiative_results.json")
print("=" * 80)
