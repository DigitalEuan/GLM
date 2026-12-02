"""
UBP League 1 — Open Questions Investigation
=============================================
Q1: Can the ~10⁻⁸% residual be closed with a third correction term?
Q2: Do the same correction structures apply to the muon ratio?
Q3: Is there a generating function / recurrence for all correction orders?
Q4: Is 31/11 ≈ e exact in some limit?

All arithmetic: exact Fraction from 50-term continued fractions.
"""

from fractions import Fraction
import json
import math

# ============================================================
# SUBSTRATE CONSTRUCTION
# ============================================================

PI_CF = [
    3,7,15,1,292,1,1,1,2,1,3,1,14,2,1,1,2,2,2,2,
    1,84,2,1,1,15,3,13,1,4,2,6,6,99,1,2,2,6,3,5,
    1,1,6,8,1,7,1,6,1,99,7,4,1,3,3,1,4,1
]

def cf2r(c):
    x = Fraction(c[-1], 1)
    for cc in reversed(c[:-1]):
        x = Fraction(cc, 1) + Fraction(1, 1) / x
    return x

def get_e(t=50):
    c = [2]; k = 2
    while len(c) < t: c.extend([1, k, 1]); k += 2
    return cf2r(c[:t])

pi   = cf2r(PI_CF[:50])
e    = get_e(50)
phi  = cf2r([1]*50)
Yi   = pi + Fraction(2,1)/pi
Y    = Fraction(1,1)/Yi
M    = pi * phi * e
w    = M - Fraction(13,1)   # wobble
L    = w / Fraction(13,1)   # leakage
sig  = Fraction(29, 24)
Ls   = L * sig

CODATA_ALPHA = Fraction(137035999177, 1000000000)
CODATA_MUON  = Fraction(2067682827, 10000000)   # 206.7682827

BASE_ALPHA = Fraction(137, 1) + L
BASE_MUON  = Fraction(169, 1) / w

# ============================================================
# Q1: THIRD CORRECTION TERM TO CLOSE THE RESIDUAL
# ============================================================

print("=" * 80)
print("Q1: CAN THE ~10⁻⁸% RESIDUAL BE CLOSED WITH A THIRD TERM?")
print("=" * 80)

# Current best (Rank 2): 137 + L - L²/(2π) - 38L²/(7w)
# Let's compute the exact residual, then search for a third term

rank2_correction = L*L/(Fraction(2,1)*pi) + Fraction(38,7)*L*L/w
rank2_result = BASE_ALPHA - rank2_correction
rank2_residual = rank2_result - CODATA_ALPHA
rank2_err_pct = abs(float(rank2_residual)) / float(CODATA_ALPHA) * 100

print(f"\nRank 2 baseline:")
print(f"  Formula: 137 + L - L²/(2π) - 38L²/(7w)")
print(f"  Result:   {float(rank2_result):.15f}")
print(f"  CODATA:   {float(CODATA_ALPHA):.15f}")
print(f"  Residual: {float(rank2_residual):+.15e}")
print(f"  Error:    {rank2_err_pct:.10f}%")
print(f"  Sign:     {'OVERSHOOT' if rank2_residual > 0 else 'UNDERSHOOT'}")

# Build extended primitive pool for third-term search
prims = {
    'L':       L,
    'L²':      L*L,
    'L³':      L*L*L,
    'L⁴':      L*L*L*L,
    'w':       w,
    'w²':      w*w,
    'Y':       Y,
    'Y²':      Y*Y,
    'Y³':      Y*Y*Y,
    'Y⁴':      Y*Y*Y*Y,
    'σ':       sig,
    'L·σ':     Ls,
    'L²·σ':    L*L*sig,
    'L/π':     L/pi,
    'L²/π':    L*L/pi,
    'L³/π':    L*L*L/pi,
    'L/2π':    L/(Fraction(2,1)*pi),
    'L²/2π':   L*L/(Fraction(2,1)*pi),
    'L³/2π':   L*L*L/(Fraction(2,1)*pi),
    'L/π²':    L/(pi*pi),
    'L²/π²':   L*L/(pi*pi),
    'L/w':     L/w,          # = 1/13 exactly
    'L²/w':    L*L/w,
    'L³/w':    L*L*L/w,
    'L/w²':    L/(w*w),
    'L²/w²':   L*L/(w*w),
    'L·Y':     L*Y,
    'L²·Y':    L*L*Y,
    'L·Y²':    L*Y*Y,
    'L·w':     L*w,
    'w/π':     w/pi,
    'w²/π':    w*w/pi,
    'Y/π':     Y/pi,
    'Y²/π':    Y*Y/pi,
    '1/π':     Fraction(1,1)/pi,
    '1/π²':    Fraction(1,1)/(pi*pi),
    '1/π³':    Fraction(1,1)/(pi*pi*pi),
    'Y³/π':    Y*Y*Y/pi,
    'L·σ²':    L*sig*sig,
    'L²·σ²':   L*L*sig*sig,
    'L_s²':    Ls*Ls,
    'L_s³':    Ls*Ls*Ls,
    'w·Y':     w*Y,
    'w·σ':     w*sig,
    'w²·Y':    w*w*Y,
    'L³/w²':   L*L*L/(w*w),
    'L⁴/w':    L*L*L*L/w,
    'L⁴/π':    L*L*L*L/pi,
    'L³·Y':    L*L*L*Y,
    'L·Y³':    L*Y*Y*Y,
    'L²·Y²':   L*L*Y*Y,
}

# Rational weight grid
ratios = set()
for p in range(-8, 9):
    for q in range(1, 12):
        if p != 0:
            ratios.add(Fraction(p, q))
ratios = sorted(ratios, key=lambda r: (abs(r.denominator), abs(r.numerator)))

print(f"\nSearching {len(prims)} primitives × {len(ratios)} rational weights...")

best_q1 = []

for name, val in prims.items():
    if float(val) == 0:
        continue
    target_ratio = rank2_residual / val
    # Find nearest simple fractions
    for q in range(1, 50):
        p_f = float(target_ratio) * q
        p = round(p_f)
        if p == 0:
            continue
        r = Fraction(p, q)
        correction3 = r * val
        new_result = rank2_result - correction3
        new_residual = new_result - CODATA_ALPHA
        err_pct = abs(float(new_residual)) / float(CODATA_ALPHA) * 100
        if err_pct < rank2_err_pct * 0.5:  # At least 50% improvement
            complexity = abs(p) + q
            best_q1.append((err_pct, name, r, float(new_result), complexity))

best_q1.sort(key=lambda x: (x[0], x[4]))

print(f"\nTop 20 third-term corrections to Rank 2:")
print(f"{'Formula':<60} {'Error%':<18} {'cx':<6} {'1/α Value'}")
print("-" * 100)

for i, (err, name, r, val, cx) in enumerate(best_q1[:20]):
    stars = "★★★" if err < 1e-12 else ("★★" if err < 1e-10 else "★")
    sign = "+" if r < 0 else "-"  # We subtract the correction, so negative r means adding
    print(f"  Rank2 - ({r})·{name:<20} = {val:.12f}  err: {err:.4e}%  cx={cx} {stars}")

# Also check the Rank 1 formula's residual
rank1_correction = Fraction(2,3)*L/pi + Fraction(14,5)*L*L/w
rank1_result = BASE_ALPHA - rank1_correction
rank1_residual = rank1_result - CODATA_ALPHA
rank1_err_pct = abs(float(rank1_residual)) / float(CODATA_ALPHA) * 100

print(f"\n--- Cross-check: Rank 1 residual ---")
print(f"  Rank 1: 137 + L - 2L/(3π) - 14L²/(5w)")
print(f"  Result:   {float(rank1_result):.15f}")
print(f"  Residual: {float(rank1_residual):+.15e}")
print(f"  Error:    {rank1_err_pct:.10f}%")

# Can Rank 1 be improved similarly?
print(f"\nSearching third term for Rank 1...")
best_q1_r1 = []
for name, val in prims.items():
    if float(val) == 0:
        continue
    target_ratio = rank1_residual / val
    for q in range(1, 50):
        p = round(float(target_ratio) * q)
        if p == 0:
            continue
        r = Fraction(p, q)
        new_result = rank1_result - r * val
        err_pct = abs(float(new_result - CODATA_ALPHA)) / float(CODATA_ALPHA) * 100
        if err_pct < rank1_err_pct * 0.5:
            best_q1_r1.append((err_pct, name, r, float(new_result), abs(p)+q))

best_q1_r1.sort(key=lambda x: (x[0], x[4]))
print(f"\nTop 10 third-term corrections to Rank 1:")
for err, name, r, val, cx in best_q1_r1[:10]:
    print(f"  Rank1 - ({r})·{name:<20} = {val:.12f}  err: {err:.4e}%  cx={cx}")

# ============================================================
# Q2: DO THE SAME CORRECTIONS APPLY TO THE MUON RATIO?
# ============================================================

print("\n" + "=" * 80)
print("Q2: DO THE SAME CORRECTION STRUCTURES APPLY TO THE MUON RATIO?")
print("=" * 80)

MUON_BASELINE = Fraction(169, 1) / w
muon_gap = MUON_BASELINE - CODATA_MUON
muon_err_pct = abs(float(muon_gap)) / float(CODATA_MUON) * 100

print(f"\nMuon baseline:")
print(f"  m_μ/m_e = 169/w = {float(MUON_BASELINE):.10f}")
print(f"  CODATA  = {float(CODATA_MUON):.10f}")
print(f"  Gap     = {float(muon_gap):+.10f}")
print(f"  Error   = {muon_err_pct:.6f}%")

# The muon formula is: 169/w
# What if we add/subtract similar correction structures?
# Hypothesis: m_μ/m_e = 169/w + f(L, w, Y, σ, π)

print(f"\nSearching muon corrections (single term, small rational coefficients)...")

muon_corrections = []

for name, val in prims.items():
    if float(val) == 0:
        continue
    target_ratio = -muon_gap / val  # We want: 169/w + correction = CODATA
    for q in range(1, 50):
        p = round(float(target_ratio) * q)
        if p == 0:
            continue
        r = Fraction(p, q)
        result = MUON_BASELINE + r * val
        err_pct = abs(float(result - CODATA_MUON)) / float(CODATA_MUON) * 100
        if err_pct < muon_err_pct * 0.1:  # At least 10x improvement
            muon_corrections.append((err_pct, f"169/w + ({r})·{name}", float(result), abs(p)+q))

muon_corrections.sort(key=lambda x: (x[0], x[3]))
print(f"\nTop 15 muon corrections:")
print(f"{'Formula':<60} {'Error%':<18} {'cx':<6} {'mμ/me Value'}")
print("-" * 100)
for err, formula, val, cx in muon_corrections[:15]:
    stars = "★★★" if err < 1e-6 else ("★★" if err < 1e-4 else "★")
    print(f"  {formula:<60} {err:<18.10f} {cx:<6} {val:.10f} {stars}")

# Now test: does the ALPHA correction structure map onto MUON?
# Alpha correction was roughly: subtract terms involving L, L², π
# For muon: 169/w is already the base. Let's try analogous forms.

print(f"\n--- Testing structural analogs from alpha corrections ---")

# Analog 1: 169/w - 169·(2/3)·L/(w·π) = 169/w · [1 - 2L/(3π)]
# This is the muon analog of "subtract 2L/(3π)"
muon_analog1 = Fraction(169,1)/w * (Fraction(1,1) - Fraction(2,3)*L/pi)
err_ma1 = abs(float(muon_analog1 - CODATA_MUON))/float(CODATA_MUON)*100
print(f"  169/w · [1 - 2L/(3π)] = {float(muon_analog1):.10f}  err: {err_ma1:.6f}%")

# Analog 2: 169/w - 169·L²/(2π·w) = 169/w · [1 - L²/(2π)]
muon_analog2 = Fraction(169,1)/w * (Fraction(1,1) - L*L/(Fraction(2,1)*pi))
err_ma2 = abs(float(muon_analog2 - CODATA_MUON))/float(CODATA_MUON)*100
print(f"  169/w · [1 - L²/(2π)]  = {float(muon_analog2):.10f}  err: {err_ma2:.6f}%")

# Analog 3: multiplicative correction: 169/w · (1 - a·L) for various a
print(f"\n  Multiplicative corrections: 169/w · (1 - a·L):")
for p in range(1, 20):
    for q in range(1, 20):
        a = Fraction(p, q)
        result = Fraction(169,1)/w * (Fraction(1,1) - a*L)
        err = abs(float(result - CODATA_MUON))/float(CODATA_MUON)*100
        if err < 0.001:
            print(f"    a = {p}/{q}: result = {float(result):.10f}  err: {err:.8f}%")

# Analog 4: 169/(w + δ) for various δ
print(f"\n  Denominator corrections: 169/(w + δ):")
for name, val in prims.items():
    if float(val) == 0 or abs(float(val)) > 1:
        continue
    for p in range(-5, 6):
        if p == 0: continue
        for q in range(1, 8):
            r = Fraction(p, q)
            delta = r * val
            if w + delta <= 0:
                continue
            result = Fraction(169,1) / (w + delta)
            err = abs(float(result - CODATA_MUON))/float(CODATA_MUON)*100
            if err < 0.001:
                print(f"    169/(w + ({r})·{name}) = {float(result):.10f}  err: {err:.8f}%")

# ============================================================
# Q3: GENERATING FUNCTION / RECURRENCE
# ============================================================

print("\n" + "=" * 80)
print("Q3: IS THERE A GENERATING FUNCTION OR RECURRENCE?")
print("=" * 80)

# The correction series for alpha:
# Order 0: 137 (bare)
# Order 1: + L (first leakage)
# Order 2: - L²/(2π) - 38L²/(7w)  [or equivalently - 2L/(3π) - 14L²/(5w)]
# Let's extract the coefficients and look for patterns

# Approach: Express corrections as a power series in L (the natural expansion parameter)
# α⁻¹ = 137 + c₁L + c₂L² + c₃L³ + ...
# where c₁, c₂, c₃ are rational functions of π, w, Y, σ

print("\nPower series in L: α⁻¹ = 137 + c₁·L + c₂·L² + c₃·L³ + ...")
print()

# From Rank 2: 137 + L - L²/(2π) - 38L²/(7w)
# = 137 + 1·L + [-1/(2π) - 38/(7w)]·L²
c1 = Fraction(1, 1)
c2 = -Fraction(1,1)/(Fraction(2,1)*pi) - Fraction(38,7)/w

print(f"  c₁ = 1  (exact)")
print(f"  c₂ = -1/(2π) - 38/(7w)")
print(f"     = {float(c2):.15f}")
print(f"     = -1/(2π) - 38/(7w)")

# What is 38/(7w) numerically?
val_38_7w = Fraction(38,7)/w
print(f"\n  38/(7w) = {float(val_38_7w):.15f}")
print(f"  1/(2π)  = {float(Fraction(1,1)/(Fraction(2,1)*pi)):.15f}")
print(f"  Sum     = {float(c2):.15f}")

# Try to express c₂ in terms of substrate constants
# c₂ = -1/(2π) - 38/(7w)
# Can we find this as a single expression?
# -1/(2π) - 38/(7w) = -(7w + 76π)/(14πw)
c2_num = -(Fraction(7,1)*w + Fraction(76,1)*pi)
c2_den = Fraction(14,1)*pi*w
c2_check = c2_num / c2_den
print(f"\n  c₂ = -(7w + 76π)/(14πw)")
print(f"     = {float(c2_check):.15f}")
print(f"  Match: {c2 == c2_check}")

# Let's also look at Rank 1: 137 + L - 2L/(3π) - 14L²/(5w)
# = 137 + [1 - 2/(3π)]·L + [-14/(5w)]·L²
c1_r1 = Fraction(1,1) - Fraction(2,3)/pi
c2_r1 = -Fraction(14,5)/w

print(f"\n  Rank 1 decomposition:")
print(f"  c₁ = 1 - 2/(3π) = {float(c1_r1):.15f}")
print(f"  c₂ = -14/(5w)   = {float(c2_r1):.15f}")

# Now: can we find c₃ by doing a best-fit with the CODATA value?
# α⁻¹ = 137 + c₁·L + c₂·L² + c₃·L³
# c₃ = (CODATA - 137 - c₁·L - c₂·L²) / L³

# Using Rank 2 coefficients:
residual_after_c2 = CODATA_ALPHA - Fraction(137,1) - c1*L - c2*L*L
c3_from_data = residual_after_c2 / (L*L*L)
print(f"\n  Implied c₃ (from CODATA, Rank 2 c₁,c₂):")
print(f"  c₃ = {float(c3_from_data):.15f}")

# Try to express c₃ as a rational function of substrate constants
# Search for c₃ ≈ a/(π^k · w^j · Y^m · σ^n) for small integers
print(f"\n  Searching for structural form of c₃...")

best_c3 = []
# Try forms: rational × 1/(π^a · w^b · Y^c · σ^d)
for a in range(0, 4):
    for b in range(0, 4):
        for c in range(0, 3):
            for d in range(0, 3):
                base = (pi**a) * (w**b) * (Y**c) * (sig**d)
                if float(base) == 0:
                    continue
                target = c3_from_data * base
                for q in range(1, 30):
                    p = round(float(target) * q)
                    if p == 0:
                        continue
                    r = Fraction(p, q)
                    err = abs(float(r - target)/float(target)) if float(target)!=0 else float('inf')
                    if err < 0.001:
                        complexity = abs(p) + q + a + b + c + d
                        best_c3.append((err, f"({p}/{q})/(π^{a}·w^{b}·Y^{c}·σ^{d})", r, complexity))

best_c3.sort(key=lambda x: (x[0], x[3]))
print(f"  Top 10 structural forms for c₃:")
for err, form, val, cx in best_c3[:10]:
    print(f"    c₃ ≈ {form:<40} = {float(val):.12f}  rel_err: {err:.6e}  cx={cx}")

# Also try: c₃ as rational combination of 1/(π^a · w^b)
print(f"\n  Focused search: c₃ = p/(q · π^a · w^b):")
best_c3_focused = []
for a in range(0, 5):
    for b in range(0, 5):
        base = pi**a * w**b
        target = c3_from_data * base
        for q in range(1, 50):
            p = round(float(target) * q)
            if p == 0: continue
            err = abs(float(Fraction(p,q) - target)/float(target)) if float(target)!=0 else 999
            if err < 0.0001:
                best_c3_focused.append((err, a, b, p, q, float(Fraction(p,q)/base)))

best_c3_focused.sort()
for err, a, b, p, q, val in best_c3_focused[:10]:
    print(f"    c₃ ≈ {p}/{q} / (π^{a}·w^{b}) = {val:.12f}  rel_err: {err:.6e}")

# Now: check the recurrence pattern
# c₁ = 1
# c₂ = -14/(5w)  [Rank 1]  or  -1/(2π) - 38/(7w) [Rank 2]
# c₃ = ?

print(f"\n  Recurrence pattern analysis:")
print(f"  c₁ = 1")
print(f"  c₂ (Rank 1) = -14/(5w) = {float(c2_r1):.15f}")
print(f"  c₂ (Rank 2) = -1/(2π) - 38/(7w) = {float(c2):.15f}")

# Ratio c₂/c₁
ratio_21_r1 = c2_r1 / c1
print(f"\n  c₂/c₁ (Rank 1) = {float(ratio_21_r1):.15f}")
ratio_21 = c2 / c1
print(f"  c₂/c₁ (Rank 2) = {float(ratio_21):.15f}")

# If there's a recurrence c_n = f(n) · c_{n-1}, what is f(2)?
print(f"\n  If c_n = r · c_{{n-1}}, then r = c₂/c₁:")
print(f"    Rank 1: r = {float(ratio_21_r1):.15f}")
print(f"    Rank 2: r = {float(ratio_21):.15f}")

# Check if r relates to -1/(πw) or similar
print(f"\n  -1/(πw) = {float(-Fraction(1,1)/(pi*w)):.15f}")
print(f"  -1/(2πw) = {float(-Fraction(1,1)/(Fraction(2,1)*pi*w)):.15f}")
print(f"  -1/(3πw) = {float(-Fraction(1,1)/(Fraction(3,1)*pi*w)):.15f}")

# ============================================================
# Q4: IS 31/11 ≈ e EXACT IN SOME LIMIT?
# ============================================================

print("\n" + "=" * 80)
print("Q4: IS 31/11 ≈ e EXACT IN SOME LIMIT?")
print("=" * 80)

r31_11 = Fraction(31, 11)
e_val = float(e)
r31_11_val = float(r31_11)

print(f"\n  31/11    = {r31_11_val:.15f}")
print(f"  e        = {e_val:.15f}")
print(f"  |diff|   = {abs(r31_11_val - e_val):.15f}")
print(f"  diff/e   = {abs(r31_11_val - e_val)/e_val*100:.10f}%")

# Is 31/11 a convergent of e's continued fraction?
# e = [2; 1, 2, 1, 1, 4, 1, 1, 6, 1, 1, 8, ...]
print(f"\n  Continued fraction convergents of e:")
e_cf_convergents = []
for n in range(1, 20):
    c = [2]
    k = 2
    while len(c) < n:
        c.extend([1, k, 1])
        k += 2
    conv = cf2r(c[:n])
    e_cf_convergents.append((n, conv, float(conv), abs(float(conv) - e_val)/e_val*100))
    if float(conv) > 2.5 and float(conv) < 3.0:
        print(f"    [{n} terms] = {float(conv):.15f}  err: {abs(float(conv)-e_val)/e_val*100:.10f}%  {'← MATCH!' if conv == r31_11 else ''}")

# Check if 31/11 appears as any convergent
print(f"\n  Is 31/11 a convergent of e? {any(c == r31_11 for _, c, _, _ in e_cf_convergents)}")

# What about: is 31/11 a Padé approximant of e?
# Padé [m/n] of e^x at x=1
# The [2/1] Padé of e^x at x=1: (1 + x/2 + x²/12) / (1 - x/6) evaluated at x=1
# = (1 + 1/2 + 1/12) / (1 - 1/6) = (19/12) / (5/6) = 19/12 * 6/5 = 114/60 = 19/10

# Let's compute several Padé approximants of e^x at x=1
print(f"\n  Padé approximants of e at x=1:")
# [m/n] Padé of e^x: P_m(x)/Q_n(x)
# General formula is complex, let's compute numerically
from fractions import Fraction

def pade_e(m, n):
    """Compute Padé [m/n] of e^x at x=1."""
    # Use the fact that e = sum_{k=0}^∞ 1/k!
    # Padé [m/n] satisfies: P_m(1)/Q_n(1) ≈ e
    # We can solve the linear system
    # For simplicity, compute from Taylor coefficients
    # a_k = 1/k!
    a = [Fraction(1, 1)]
    for k in range(1, m+n+2):
        a.append(a[-1] / Fraction(k, 1))
    
    # Build the Padé system
    # Q_n(x) = 1 + q_1 x + ... + q_n x^n
    # P_m(x) = p_0 + p_1 x + ... + p_m x^m
    # P_m(x) - e^x Q_n(x) = O(x^{m+n+1})
    # => sum_{k=0}^{m+n} [p_k - sum_j a_{k-j} q_j] x^k = 0
    # where p_k = 0 for k > m, q_0 = 1, q_j = 0 for j > n
    
    # Solve for q_1, ..., q_n from the equations k = m+1, ..., m+n
    # Then solve for p_0, ..., p_m from k = 0, ..., m
    
    import numpy as np
    
    # Build matrix for q coefficients
    # For k = m+1, ..., m+n: sum_{j=1}^{min(k,n)} a_{k-j} q_j = a_k
    # (since p_k = 0 for k > m)
    
    A = np.zeros((n, n))
    b = np.zeros(n)
    for i, k in enumerate(range(m+1, m+n+1)):
        for j in range(1, n+1):
            if k-j >= 0 and k-j < len(a):
                A[i, j-1] = float(a[k-j])
        if k < len(a):
            b[i] = float(a[k])
    
    try:
        q = np.linalg.solve(A, b)
    except:
        return None, None
    
    q_full = [Fraction(1, 1)] + [Fraction(0, 1)]*n
    for j in range(n):
        # Convert back to Fraction for exactness (approximate)
        pass
    
    # Compute P_m(1)/Q_n(1)
    Q_val = 1.0 + sum(q[j] for j in range(n))
    
    # Now solve for p
    p = np.zeros(m+1)
    for k in range(m+1):
        s = 0.0
        for j in range(min(k, n)+1):
            if j == 0:
                s += float(a[k])
            else:
                s += float(a[k-j]) * q[j-1]
        # Actually: p_k = sum_{j=0}^{min(k,n)} a_{k-j} q_j where q_0=1
        s2 = float(a[k])
        for j in range(1, min(k, n)+1):
            s2 -= float(a[k-j]) * q[j-1]
        p[k] = s2
    
    P_val = sum(p[k] for k in range(m+1))
    
    return P_val / Q_val, P_val / Q_val

# Simpler approach: just compute from the definition
print(f"\n  Padé [m/n] of e^x evaluated at x=1:")
for m in range(0, 6):
    for n in range(0, 6):
        if m + n == 0: continue
        # Use the fact that Padé [m/n](x) = sum approach
        # For e^x, Padé [m/n] at x=1 can be computed from
        # the ratio of two polynomials
        pass

# Actually let's just check: is 31/11 = e - correction?
# In Rank 3: α⁻¹ = 137 + L[1 + 1/π - 31Y/11]
# The coefficient of L·Y is -31/11
# If we replace 31/11 with e, what happens?

coeff_e = e  # exact
rank3_with_e = BASE_ALPHA + L/pi - L*Y*coeff_e
err_e = abs(float(rank3_with_e - CODATA_ALPHA))/float(CODATA_ALPHA)*100

print(f"\n  Rank 3 with 31/11 replaced by e:")
print(f"  α⁻¹ = 137 + L + L/π - e·L·Y")
print(f"       = {float(rank3_with_e):.12f}")
print(f"  CODATA = {float(CODATA_ALPHA):.12f}")
print(f"  Error: {err_e:.10f}%")

rank3_original = BASE_ALPHA + L/pi - Fraction(31,11)*L*Y
err_orig = abs(float(rank3_original - CODATA_ALPHA))/float(CODATA_ALPHA)*100
print(f"\n  Rank 3 with original 31/11:")
print(f"  Error: {err_orig:.10f}%")

print(f"\n  Improvement factor: {err_orig/err_e:.2f}×" if err_e < err_orig else f"\n  31/11 is actually better than e by {err_e/err_orig:.2f}×")

# Is there a better rational approximation to e that works even better?
print(f"\n  Searching for optimal coefficient c in: 137 + L + L/π - c·L·Y:")
best_c_for_e = None
best_c_err = float('inf')
for q in range(1, 200):
    for p in range(1, 600):
        c = Fraction(p, q)
        result = BASE_ALPHA + L/pi - c*L*Y
        err = abs(float(result - CODATA_ALPHA))/float(CODATA_ALPHA)*100
        if err < best_c_err:
            best_c_err = err
            best_c_for_e = (p, q, c, err, float(result))

p, q, c, err, val = best_c_for_e
print(f"  Optimal: c = {p}/{q} = {float(c):.15f}")
print(f"  Result:  {val:.12f}")
print(f"  Error:   {err:.10f}%")
print(f"  vs e:    {float(e):.15f}")
print(f"  |c - e|: {abs(float(c) - float(e)):.15f}")

# Check if the optimal c is close to e or to 31/11
print(f"\n  |optimal - e|    = {abs(float(c) - float(e)):.15f}")
print(f"  |optimal - 31/11| = {abs(float(c) - float(Fraction(31,11))):.15f}")
print(f"  |31/11 - e|      = {abs(float(Fraction(31,11)) - float(e)):.15f}")

# ============================================================
# BONUS: Check if L plays the role of fine-structure α itself
# ============================================================

print("\n" + "=" * 80)
print("BONUS: Is L related to α itself?")
print("=" * 80)

alpha_val = float(CODATA_ALPHA)
L_val = float(L)
print(f"  α  = 1/137.036 = {1/alpha_val:.10f}")
print(f"  L  = {L_val:.10f}")
print(f"  L/α = {L_val * alpha_val:.10f}")
print(f"  α/L = {1/(L_val * alpha_val):.10f}")
print(f"  L·α = {L_val/alpha_val:.10f}")

# ============================================================
# FINAL SUMMARY
# ============================================================

print("\n" + "=" * 80)
print("LEAGUE 1 OPEN QUESTIONS — FINAL ANSWERS")
print("=" * 80)

# Save comprehensive report
report = {
    "Q1_third_term": {
        "rank2_residual_pct": rank2_err_pct,
        "top_third_terms": [
            {"formula": f"Rank2 - ({r})·{name}", "error_pct": err, "result": val, "complexity": cx}
            for err, name, r, val, cx in best_q1[:10]
        ]
    },
    "Q2_muon": {
        "baseline_error_pct": muon_err_pct,
        "top_corrections": [
            {"formula": f, "error_pct": err, "result": val, "complexity": cx}
            for err, f, val, cx in muon_corrections[:10]
        ]
    },
    "Q3_recurrence": {
        "c1": float(c1),
        "c2_rank1": float(c2_r1),
        "c2_rank2": float(c2),
        "c3_implied": float(c3_from_data),
        "top_c3_forms": [
            {"form": form, "value": float(val), "rel_err": err, "complexity": cx}
            for err, form, val, cx in best_c3[:10]
        ]
    },
    "Q4_31_11_vs_e": {
        "ratio_31_11": float(r31_11),
        "e_value": float(e),
        "difference_pct": abs(r31_11_val - e_val)/e_val*100,
        "rank3_with_e_error": err_e,
        "rank3_with_31_11_error": err_orig,
        "optimal_coefficient": {"p": p, "q": q, "value": float(c), "error_pct": err}
    }
}

with open("league1_open_questions.json", "w") as f:
    json.dump(report, f, indent=2)

print(f"\nFull data: league1_open_questions.json")
print("=" * 80)
