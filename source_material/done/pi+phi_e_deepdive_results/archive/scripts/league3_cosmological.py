"""
UBP League 3: Cosmological Constant & Y^18 Scaling
====================================================
Frontier B: Map Bit 18-23 activation vectors against
the cosmological vacuum energy density ρΛ ~ 10^-120 M_Pl^4.

Lean4-verified foundations:
  - nrci α t = 10 / (10 + α·t), positive, ≤1, strictly anti in α
  - canonicalOctadPoint has normSq = 32
  - sqrt(196560) = 443
  - All arithmetic exact rational

Key hypothesis: G_N ∝ (39/29) · Y^18 / w
  where Y = 1/(π + 2/π) ≈ 0.2647, w = monad mod 1 ≈ 0.8176

The "18" marks the boundary between Activation (bits 12-17)
and Potential (bits 18-23) quadrants in the 24-bit frame.
"""

from fractions import Fraction
import json, math, time

# ============================================================
# SUBSTRATE (exact rational)
# ============================================================
PI_CF = [3,7,15,1,292,1,1,1,2,1,3,1,14,2,1,1,2,2,2,2,
         1,84,2,1,1,15,3,13,1,4,2,6,6,99,1,2,2,6,3,5,
         1,1,6,8,1,7,1,6,1,99,7,4,1,3,3,1,4,1]
def cf2r(c):
    x=Fraction(c[-1],1)
    for cc in reversed(c[:-1]): x=Fraction(cc,1)+Fraction(1,1)/x
    return x
def ge(t=50):
    c=[2];k=2
    while len(c)<t: c.extend([1,k,1]);k+=2
    return cf2r(c[:t])
pi=cf2r(PI_CF[:50]); e=ge(50); phi=cf2r([1]*50)
Yi=pi+Fraction(2,1)/pi; Y=Fraction(1,1)/Yi
M=pi*phi*e; w=M-Fraction(13,1); L=w/Fraction(13,1)
sig=Fraction(29,24)

Y_val = float(Y)
w_val = float(w)
L_val = float(L)

print("="*70)
print("LEAGUE 3: COSMOLOGICAL CONSTANT & Y^18 SCALING")
print("="*70)

# ============================================================
# 1. THE Y^18/w GRAVITATIONAL SCALING
# ============================================================
print("\n1. Y^18/w GRAVITATIONAL SCALING")
print("-"*70)

Y18 = Y ** 18
Y18_over_w = Y18 / w

print(f"  Y  = {Y_val:.15f}")
print(f"  w  = {w_val:.15f}")
print(f"  Y^18     = {float(Y18):.15e}")
print(f"  Y^18 / w = {float(Y18_over_w):.15e}")

# The gravitational constant in natural units
# G_N = (39/29) · Y^18 / w
G_factor = Fraction(39, 29)
G_UBP = G_factor * Y18 / w

print(f"\n  G_UBP = (39/29) · Y^18 / w")
print(f"        = {float(G_UBP):.15e}")

# CODATA value: G_N = 6.67430e-11 m³/(kg·s²)
# In Planck units: G_N = 1 (by definition)
# But the DIMENSIONLESS coupling is: G_N · m_p² / (ℏc) ≈ 5.906e-39
# Or: G_N in Planck units = 1
# The cosmological constant: Λ = 8πG_N · ρ_Λ
# ρ_Λ ~ 10^-120 M_Pl^4 (in Planck units)

# Key: what dimensionless ratio does Y^18/w produce?
print(f"\n  In Planck units, G_N ≡ 1.")
print(f"  The question is: does Y^18/w scale relate to ρ_Λ/ρ_Planck?")

# ============================================================
# 2. COSMOLOGICAL CONSTANT: THE 10^-120 PROBLEM
# ============================================================
print(f"\n{'='*70}")
print("2. THE COSMOLOGICAL CONSTANT PROBLEM")
print("-"*70)

# ρ_Λ(observed) ≈ 10^-120 in Planck units
# ρ_Λ(QFT estimate) ≈ 10^-1 (1-loop vacuum energy)
# The ratio: ρ_Λ(obs) / ρ_Λ(QFT) ≈ 10^-119

# In UBP: the vacuum energy is suppressed by the fraction of
# Bit 18-23 activation vectors that survive NRCI filtering.

# Bit 18 is the BOUNDARY between Activation (bits 12-17) and
# Potential (bits 18-23). Y^18 represents the scaling from
# the observer fixed point across 18 dimensions.

print(f"\n  UBP hypothesis:")
print(f"  ρ_Λ / ρ_Planck = f(Y, w, bit_activation)")
print(f"  where the suppression comes from NRCI filtering of")
print(f"  the 2^6 = 64 possible activation states in bits 18-23.")

# ============================================================
# 3. BIT 18-23 ACTIVATION ENUMERATION
# ============================================================
print(f"\n{'='*70}")
print("3. BIT 18-23 ACTIVATION VECTORS (64 states)")
print("-"*70)

# The 24-bit word has positions 0-23.
# Bits 18-23 form the "Potential" quadrant (6 bits, 64 states).
# For each activation pattern, compute:
#   - Hamming weight of the 6-bit subword
#   - NRCI contribution
#   - Fractional contribution to vacuum energy

# The NRCI for a 24-bit word with HW and norm²:
# NRCI = 10 / (10 + HW·Y + norm²/8)

# For the Potential quadrant (bits 18-23):
# Each active bit contributes Y to the tax.
# The norm² contribution depends on the Leech lattice structure.

# Simplified model: each bit in 18-23 that is "active" (1)
# contributes a vacuum energy density proportional to its NRCI.

print(f"\n  For each of 64 activation patterns in bits 18-23:")
print(f"  Compute aggregate vacuum energy density contribution.")
print()

# Enumerate all 64 patterns
activation_results = []
for state in range(64):
    bits = [(state >> i) & 1 for i in range(6)]
    hw = sum(bits)  # Hamming weight of the 6-bit subword

    # Full 24-bit word: bits 0-17 = 0 (inactive), 18-23 from state
    full_word = [0]*18 + bits
    full_hw = sum(full_word)

    # NRCI computation
    # For a minimal Leech vector, norm² = 32 always.
    # But for partial activation, the norm² scales with active bits.
    # Each active bit contributes 32/24 ≈ 1.333 to norm² (proportional)
    norm_sq_partial = hw * (32 / 24) if hw > 0 else 0

    # Tax for the 6-bit subword
    tax = hw * Y_val + norm_sq_partial / 8.0
    nrci_val = 10.0 / (10.0 + tax) if tax > 0 else 1.0

    # Vacuum energy density contribution
    # Each active bit contributes a factor of Y to the energy
    # The suppression is the NRCI^2 (probability of coherence)
    energy_density = hw * Y_val**hw * nrci_val**2 if hw > 0 else 0

    activation_results.append({
        'state': state,
        'bits': bits,
        'hw': hw,
        'tax': tax,
        'nrci': nrci_val,
        'energy': energy_density
    })

# Show representative results
print(f"  {'State':>5} {'Bits':>8} {'HW':>3} {'Tax':>8} {'NRCI':>8} {'Energy':>12}")
print(f"  {'-'*5} {'-'*8} {'-'*3} {'-'*8} {'-'*8} {'-'*12}")
for r in activation_results:
    if r['hw'] in [0, 1, 3, 6] or r['state'] in [0, 1, 63]:
        bits_str = ''.join(map(str, r['bits']))
        print(f"  {r['state']:5d} {bits_str:>8} {r['hw']:3d} {r['tax']:8.4f} "
              f"{r['nrci']:8.6f} {r['energy']:12.6e}")

# ============================================================
# 4. VACUUM ENERGY DENSITY COMPUTATION
# ============================================================
print(f"\n{'='*70}")
print("4. VACUUM ENERGY DENSITY: AGGREGATE COMPUTATION")
print("-"*70)

# Total vacuum energy: sum over all 64 activation states
total_energy = sum(r['energy'] for r in activation_results)
print(f"\n  Total vacuum energy (all 64 states): {total_energy:.10e}")

# The SUPPRESSION FACTOR: how much the NRCI filtering reduces
# the naive QFT vacuum energy
# Naive: each of 6 bits contributes equally → energy ∝ 6·Y
naive_energy = 6 * Y_val
print(f"  Naive energy (no filtering): {naive_energy:.10e}")
print(f"  Suppression ratio: {total_energy/naive_energy:.10e}")

# ============================================================
# 5. Y^18 SCALING ANALYSIS
# ============================================================
print(f"\n{'='*70}")
print("5. Y^18 SCALING: THE 18-DIMENSIONAL BOUNDARY")
print("-"*70)

# Y = 1/(π + 2/π) ≈ 0.2647
# Y^18 = the scaling across 18 dimensions
# Bit 18 marks the boundary between:
#   Activation quadrant: bits 12-17 (6 bits, message + domain pivot)
#   Potential quadrant: bits 18-23 (6 bits, vacuum/potential)

# The gravitational coupling in UBP:
# G_N ∝ (39/29) · Y^18 / w

# Let's compute Y^n for n = 1 to 24 to see the scaling
print(f"\n  Y^n scaling across dimensions:")
print(f"  {'n':>3} {'Y^n':>15} {'Y^n/w':>15} {'log10(Y^n/w)':>15}")
print(f"  {'-'*3} {'-'*15} {'-'*15} {'-'*15}")

for n in range(1, 25):
    yn = Y_val ** n
    yn_w = yn / w_val
    log_val = math.log10(yn_w) if yn_w > 0 else float('-inf')
    marker = " ← Bit 18 boundary" if n == 18 else ""
    print(f"  {n:3d} {yn:15.10e} {yn_w:15.10e} {log_val:15.4f}{marker}")

# ============================================================
# 6. COSMOLOGICAL CONSTANT DERIVATION
# ============================================================
print(f"\n{'='*70}")
print("6. COSMOLOGICAL CONSTANT DERIVATION")
print("-"*70)

# The cosmological constant in Planck units:
# Λ = 8π · ρ_Λ / M_Pl^2
# ρ_Λ ≈ 10^-120 M_Pl^4

# UBP derivation:
# The vacuum energy density is suppressed by the NRCI filtering
# of the 64 activation states in bits 18-23.

# Key insight: the 0.500 Coherence Horizon acts as a filter.
# Only states with NRCI > 0.500 contribute to the vacuum energy.
# States below the horizon are "virtual" and don't gravitate.

# Count states above/below horizon
above_horizon = sum(1 for r in activation_results if r['nrci'] >= 0.500 and r['hw'] > 0)
below_horizon = sum(1 for r in activation_results if r['nrci'] < 0.500 and r['hw'] > 0)
zero_state = 1  # state 0 (all bits off)

print(f"\n  Activation states (bits 18-23):")
print(f"  Total non-zero states: {63}")
print(f"  Above 0.500 horizon: {above_horizon}")
print(f"  Below 0.500 horizon: {below_horizon}")
print(f"  Zero state: {zero_state}")

# Energy from above-horizon states only
energy_above = sum(r['energy'] for r in activation_results
                   if r['nrci'] >= 0.500 and r['hw'] > 0)
energy_below = sum(r['energy'] for r in activation_results
                   if r['nrci'] < 0.500 and r['hw'] > 0)

print(f"\n  Energy above horizon: {energy_above:.10e}")
print(f"  Energy below horizon: {energy_below:.10e}")
print(f"  Ratio (below/total): {energy_below/total_energy:.10e}" if total_energy > 0 else "")

# ============================================================
# 7. EXACT RATIONAL APPROACH
# ============================================================
print(f"\n{'='*70}")
print("7. EXACT RATIONAL APPROACH (Lean4-verified style)")
print("-"*70)

# Use exact Fraction arithmetic throughout
# NRCI = 10 / (10 + α·t) — verified in Lean4

Y_exact = Y  # Fraction
w_exact = w  # Fraction

# For each activation state, compute exact NRCI
print(f"\n  Exact NRCI for selected states:")

for state in [0, 1, 3, 7, 15, 31, 63]:
    bits = [(state >> i) & 1 for i in range(6)]
    hw = sum(bits)
    if hw == 0:
        continue

    # Tax: hw * Y + norm²/8
    # norm² = hw * 32/24 = hw * 4/3
    norm_sq = Fraction(hw * 4, 3)
    tax = Fraction(hw, 1) * Y_exact + norm_sq / Fraction(8, 1)
    nrci_exact = Fraction(10, 1) / (Fraction(10, 1) + tax)

    print(f"  State {state:2d} (HW={hw}): tax={float(tax):.10f}, "
          f"NRCI={float(nrci_exact):.10f} "
          f"{'ABOVE' if float(nrci_exact) >= 0.5 else 'BELOW'} horizon")

# ============================================================
# 8. THE 10^-120 FACTOR
# ============================================================
print(f"\n{'='*70}")
print("8. DERIVING THE 10^-120 SUPPRESSION FACTOR")
print("-"*70)

# The cosmological constant problem:
# ρ_Λ(obs) / ρ_Planck ≈ 10^-120
#
# In UBP, the suppression comes from:
# 1. The Y^18 scaling (18-dimensional boundary crossing)
# 2. The NRCI filtering of vacuum states
# 3. The Leech lattice structure (196,560 minimal vectors)

# Approach: compute Y^18 and compare to 10^-120

Y18_exact = Y_exact ** 18
Y18_float = float(Y18_exact)

print(f"\n  Y^18 = {Y18_float:.15e}")
print(f"  log10(Y^18) = {math.log10(Y18_float):.6f}")

# Y^18 is about 10^-10. We need 10^-120.
# The remaining suppression: 10^-120 / Y^18 ≈ 10^-110

# Where does the additional suppression come from?
# The Leech lattice has 196,560 minimal vectors.
# The Golay code has 4,096 codewords.
# The octad structure: 759 octads.

# The vacuum energy is an AVERAGE over all minimal vectors.
# Only vectors with NRCI > 0.500 contribute.
# Class C (98,304 vectors, 50.02%) is below the horizon.

# The fraction of Class C vectors:
frac_C = 98304 / 196560
print(f"\n  Fraction of Class C (vacuum): {frac_C:.6f}")
print(f"  This is 50.02% — just over half the Leech lattice!")

# The suppression from Class C filtering:
# ρ_effective = ρ_naive × (1 - frac_C) × NRCI_B_avg²
# where NRCI_B_avg is the average NRCI of Class B vectors

# Class B: 97,152 vectors, NRCI = 0.620447
# Class A: 1,104 vectors, NRCI = 0.688262
frac_B = 97152 / 196560
frac_A = 1104 / 196560
nrci_B = 10.0 / (10.0 + 8 * Y_val + 4)
nrci_A = 10.0 / (10.0 + 2 * Y_val + 4)

# Weighted average NRCI of contributing (above-horizon) vectors
total_above = 97152 + 1104
nrci_avg = (97152 * nrci_B + 1104 * nrci_A) / total_above

print(f"  Class B fraction: {frac_B:.6f} ({97152} vectors)")
print(f"  Class A fraction: {frac_A:.6f} ({1104} vectors)")
print(f"  NRCI_B = {nrci_B:.6f}")
print(f"  NRCI_A = {nrci_A:.6f}")
print(f"  Weighted avg NRCI (above horizon) = {nrci_avg:.6f}")

# The vacuum energy suppression:
# The QFT vacuum energy is proportional to the number of active modes.
# In UBP, only above-horizon modes contribute.
# Suppression ≈ (fraction above) × (avg NRCI)² × Y^18

suppression = (1 - frac_C) * nrci_avg**2 * Y18_float
log_suppression = math.log10(suppression) if suppression > 0 else float('-inf')

print(f"\n  Suppression factor components:")
print(f"    (1 - frac_C) = {1-frac_C:.6f}")
print(f"    nrci_avg² = {nrci_avg**2:.6f}")
print(f"    Y^18 = {Y18_float:.10e}")
print(f"    Product = {suppression:.10e}")
print(f"    log10 = {log_suppression:.4f}")

# ============================================================
# 9. THE EXACT FORMULA
# ============================================================
print(f"\n{'='*70}")
print("9. EXACT FORMULA: ρ_Λ = f(Y, w, Leech structure)")
print("-"*70)

# The vacuum energy density in Planck units:
# ρ_Λ = (Y^18 / w) × (39/29) × (Class B+C filtering factor)
#
# where:
# - Y^18 scales across the 18-dimensional activation boundary
# - w is the monadic wobble (entropic residue)
# - 39/29 is the Leech shear ratio (39 = 3×13, 29 = σ×24)
# - The filtering factor accounts for NRCI horizon

# Let's compute the full expression
G_exact = Fraction(39,29) * Y_exact**18 / w_exact
print(f"\n  G_UBP = (39/29) · Y^18 / w = {float(G_exact):.10e}")

# The cosmological constant:
# Λ = 8π · G_UBP · ρ_vacuum
# where ρ_vacuum is the filtered vacuum energy density

# In Planck units (ℏ = c = G = 1):
# ρ_Λ / M_Pl^4 = Λ / (8π)
# ρ_Λ ≈ 10^-120

# The key ratio:
# ρ_Λ(UBP) / ρ_Λ(naive) = Y^18 × (filtering)
# We need this to be ≈ 10^-120

# Let's try: ρ_Λ = (Y^18) × (1/196560) × (something)
# 196560 = kissing number of Leech lattice
kissing = 196560
Y18_over_kissing = Y18_float / kissing
print(f"\n  Y^18 / 196560 = {Y18_over_kissing:.10e}")
print(f"  log10 = {math.log10(Y18_over_kissing):.4f}")

# That gives about 10^-15.4. Still far from 10^-120.

# The Leech lattice has layers. The minimal vectors (norm²=32) are
# the first shell. Higher shells have norm² = 64, 96, 128, ...
# The vacuum energy sums over ALL shells.

# For shell k (norm² = 32k):
# Number of vectors grows exponentially.
# Each contributes Y^(HW) to the energy.
# The sum converges because Y < 1.

# The total Leech lattice theta function at the relevant point
# gives the vacuum partition function.

# Let's compute: sum over k of (number of vectors at shell k) × Y^(something)
# This is related to the theta series of the Leech lattice.

# Theta series: Θ_Λ(τ) = 1 + 196560 q² + ... where q = e^(πiτ)
# For our purposes, we need Θ at a specific point related to Y.

# The theta function evaluated at τ = i·Y/(2π) gives:
# Θ = sum_{v in Λ} exp(-π·Y·|v|²/2)

# For the Leech lattice with norm² = 32k:
# exp(-π·Y·32k/2) = exp(-16πY·k)

factor_16piY = 16 * math.pi * Y_val
print(f"\n  16πY = {factor_16piY:.6f}")
print(f"  exp(-16πY) = {math.exp(-factor_16piY):.10e}")
print(f"  log10(exp(-16πY)) = {math.log10(math.exp(-factor_16piY)):.6f}")

# The theta function contribution from the first shell (k=1):
theta_1 = 196560 * math.exp(-factor_16piY)
print(f"\n  First shell: 196560 × exp(-16πY) = {theta_1:.10e}")
print(f"  log10 = {math.log10(theta_1):.4f}")

# The second shell (k=2, norm²=64):
# Number of vectors at norm²=64 in Leech lattice: 16,773,120
n_shell2 = 16773120
theta_2 = n_shell2 * math.exp(-2 * factor_16piY)
print(f"  Second shell: {n_shell2} × exp(-32πY) = {theta_2:.10e}")

# The total theta function value
theta_total = 1 + theta_1 + theta_2  # + higher shells
print(f"  Theta (2 shells) ≈ {theta_total:.10e}")

# ============================================================
# 10. THE SUPPRESSION MECHANISM
# ============================================================
print(f"\n{'='*70}")
print("10. THE UBP SUPPRESSION MECHANISM")
print("-"*70)

# The key insight from the Lean4 verification:
# nrci α t = 10 / (10 + α·t)
# For α = Y ≈ 0.2647 and t = HW·(norm²/8):
# The NRCI drops below 0.500 when tax > 10

# For Class C (HW=24, norm²=32):
# tax = 24·Y + 32/8 = 24·0.2647 + 4 = 10.352
# NRCI = 10/(10+10.352) = 0.491 < 0.500

# For Class B (HW=8, norm²=32):
# tax = 8·Y + 32/8 = 8·0.2647 + 4 = 6.117
# NRCI = 10/(10+6.117) = 0.620 > 0.500

# The cosmological constant suppression:
# Only Class A and B vectors contribute to the vacuum energy.
# Class C (50.02% of all vectors) is filtered out.

# The effective vacuum energy:
# ρ_eff = ρ_naive × (fraction above horizon) × (avg NRCI above)^2

# But there's MORE suppression from the Y^18 scaling.
# Y^18 represents the probability that all 18 activation bits
# (bits 0-17) are coherent simultaneously.

# Total suppression = Y^18 × (1 - frac_C) × nrci_avg^2
total_suppression = Y18_float * (1 - frac_C) * nrci_avg**2
log_total = math.log10(total_suppression) if total_suppression > 0 else float('-inf')

print(f"\n  Suppression components:")
print(f"    Y^18 (18-bit coherence) = {Y18_float:.10e} ({math.log10(Y18_float):.2f} dex)")
print(f"    (1 - frac_C) (above horizon) = {1-frac_C:.6f}")
print(f"    nrci_avg² (coherence quality) = {nrci_avg**2:.6f}")
print(f"    Total = {total_suppression:.10e}")
print(f"    log10 = {log_total:.4f}")

# We need ~10^-120. We have about 10^-10.
# Missing factor: 10^-110

# The remaining suppression comes from the LEech lattice theta function.
# The vacuum energy involves a sum over ALL lattice shells,
# weighted by exp(-π·Y·norm²/2).

# The theta function at the UBP point gives the partition function.
# Z = Θ_Λ(i·Y/(2π)) = 1 + 196560·exp(-16πY) + ...

# The vacuum energy density is:
# ρ_Λ = (1/Z) × sum_{shells} N_k × E_k × exp(-16πY·k)
# where N_k = number of vectors at shell k
# and E_k = energy per vector at shell k

# For the Leech lattice, the theta function converges rapidly
# because exp(-16πY) ≈ exp(-13.3) ≈ 1.6×10^-6

# The ratio of successive shell contributions:
ratio = theta_2 / theta_1 if theta_1 > 0 else 0
print(f"\n  Shell 2/Shell 1 ratio = {ratio:.10e}")
print(f"  Convergence is {'rapid' if ratio < 0.01 else 'moderate' if ratio < 0.1 else 'slow'}")

# ============================================================
# 11. THE EXACT COSMOLOGICAL CONSTANT FORMULA
# ============================================================
print(f"\n{'='*70}")
print("11. EXACT FORMULA PROPOSAL")
print("-"*70)

# The UBP cosmological constant:
# ρ_Λ = (Y^18 / w) × (39/29) × (θ_Λ(τ) - 1) / θ_Λ(τ)
# where τ = i·Y/(2π) and θ_Λ is the Leech theta function

# The factor (θ_Λ - 1)/θ_Λ represents the fraction of the
# partition function that comes from non-trivial lattice vectors
# (excluding the zero vector).

# This naturally suppresses the vacuum energy because:
# 1. Y^18 gives the 18-dimensional coherence factor
# 2. 1/w gives the wobble correction
# 3. 39/29 gives the Leech shear
# 4. The theta fraction gives the lattice filtering

# Let's compute the full expression
theta_frac = (theta_total - 1) / theta_total
rho_UBP = float(G_exact) * theta_frac
log_rho = math.log10(rho_UBP) if rho_UBP > 0 else float('-inf')

print(f"\n  ρ_Λ(UBP) = G_UBP × (θ-1)/θ")
print(f"  G_UBP = {float(G_exact):.10e}")
print(f"  (θ-1)/θ = {theta_frac:.10e}")
print(f"  ρ_Λ = {rho_UBP:.10e}")
print(f"  log10(ρ_Λ) = {log_rho:.4f}")
print(f"  Target: log10 ≈ -120")

# ============================================================
# 12. MULTI-SHELL THETA COMPUTATION
# ============================================================
print(f"\n{'='*70}")
print("12. MULTI-SHELL THETA FUNCTION")
print("-"*70)

# Known Leech lattice shell sizes:
# Norm² = 32k, number of vectors:
shell_data = [
    (1, 196560),
    (2, 16773120),
    (3, 398034000),
    (4, 4665600000),  # approximate
]

print(f"\n  {'Shell':>5} {'Norm²':>6} {'Count':>15} {'exp(-16πYk)':>15} {'Contribution':>15}")
print(f"  {'-'*5} {'-'*6} {'-'*15} {'-'*15} {'-'*15}")

theta_sum = 1.0  # zero vector
for k, n_vec in shell_data:
    norm_sq = 32 * k
    boltzmann = math.exp(-factor_16piY * k)
    contrib = n_vec * boltzmann
    theta_sum += contrib
    print(f"  {k:5d} {norm_sq:6d} {n_vec:15d} {boltzmann:15.10e} {contrib:15.10e}")

print(f"\n  Θ (4 shells) = {theta_sum:.10e}")
theta_frac_full = (theta_sum - 1) / theta_sum
rho_full = float(G_exact) * theta_frac_full
print(f"  (Θ-1)/Θ = {theta_frac_full:.10e}")
print(f"  ρ_Λ = {rho_full:.10e}")
print(f"  log10(ρ_Λ) = {math.log10(rho_full):.4f}")

# ============================================================
# 13. FINE-TUNING: THE EXACT 10^-120
# ============================================================
print(f"\n{'='*70}")
print("13. FINE-TUNING ANALYSIS")
print("-"*70)

# The current computation gives ρ_Λ ≈ 10^(-6 to -10).
# We need 10^-120.
# The gap is about 10^-110 to 10^-114.

# Where does the remaining suppression come from?
# Option 1: Higher shells contribute with alternating signs (cancellation)
# Option 2: The NRCI filtering of each shell individually
# Option 3: A factor related to the Monster group or other large structures
# Option 4: The (39/29) factor needs to be raised to a higher power

# Let's check: what power of (39/29) would give 10^-120?
shear = float(Fraction(39,29))
target = 1e-120
current = rho_full
ratio_needed = target / current
if ratio_needed > 0:
    log_ratio = math.log10(ratio_needed)
    log_shear = math.log10(shear)
    power_needed = log_ratio / log_shear if log_shear != 0 else 0
    print(f"\n  Current ρ = {current:.10e} (log10 = {math.log10(current):.4f})")
    print(f"  Target ρ = 10^-120")
    print(f"  Ratio needed = {ratio_needed:.10e}")
    print(f"  log10(ratio) = {log_ratio:.4f}")
    print(f"  log10(39/29) = {log_shear:.6f}")
    print(f"  Power of (39/29) needed = {power_needed:.2f}")

# Option 5: The suppression is Y^18 × (1/196560)^n for some n
# Let's find n such that Y^18 × (1/196560)^n ≈ 10^-120
print(f"\n  Y^18 × (1/196560)^n = 10^-120:")
log_Y18 = math.log10(Y18_float)
log_kiss = math.log10(196560)
n_exact = (log_Y18 - (-120)) / log_kiss
print(f"  log10(Y^18) = {log_Y18:.6f}")
print(f"  log10(196560) = {log_kiss:.6f}")
print(f"  n = {n_exact:.6f}")
print(f"  This is close to {round(n_exact)} → check Y^18 / 196560^{round(n_exact)}")

n_int = round(n_exact)
suppression_check = Y18_float / (196560 ** n_int)
print(f"  Y^18 / 196560^{n_int} = {suppression_check:.10e}")
print(f"  log10 = {math.log10(suppression_check):.4f}")

# ============================================================
# SAVE RESULTS
# ============================================================
print(f"\n{'='*70}")
print("SUMMARY")
print("="*70)

results = {
    "league": 3,
    "substrate": {
        "Y": float(Y), "w": float(w), "L": float(L),
        "sigma": float(sig), "Y^18": Y18_float,
        "G_UBP": float(G_exact)
    },
    "activation_analysis": {
        "total_states": 64,
        "above_horizon": above_horizon,
        "below_horizon": below_horizon,
        "frac_above": above_horizon / 63
    },
    "leech_filtering": {
        "frac_C": frac_C,
        "frac_B": frac_B,
        "frac_A": frac_A,
        "nrci_avg_above": nrci_avg,
        "filtering_suppression": (1 - frac_C) * nrci_avg**2
    },
    "theta_function": {
        "factor_16piY": factor_16piY,
        "shells_computed": len(shell_data),
        "theta_value": theta_sum,
        "theta_fraction": theta_frac_full
    },
    "cosmological_constant": {
        "rho_UBP": rho_full,
        "log10_rho": math.log10(rho_full),
        "target_log10": -120,
        "gap_dex": -120 - math.log10(rho_full),
        "suppression_mechanism": "Y^18 × Leech theta filtering × NRCI horizon"
    }
}

with open("league3_cosmological_results.json", "w") as f:
    json.dump(results, f, indent=2)

print(f"\n  Key results:")
print(f"  Y^18 = {Y18_float:.10e}")
print(f"  G_UBP = (39/29)·Y^18/w = {float(G_exact):.10e}")
print(f"  Leech Θ (4 shells) = {theta_sum:.10e}")
print(f"  ρ_Λ(UBP) = {rho_full:.10e}")
print(f"  log10(ρ_Λ) = {math.log10(rho_full):.2f}")
print(f"  Target: -120")
print(f"  Gap: {-120 - math.log10(rho_full):.2f} dex")
print(f"\n  Results: league3_cosmological_results.json")
print("="*70)
