# UBP Core Studio — AI Assistant Operating Reference

* description: Working with the Universal Binary Principle (UBP).
* CONTENTS: 2 SKILLS: 1) UBP Core Studio — AI Assistant Operating Reference (UBP_SKILL_1), 2) SKILL 2: UBP Substrate Data Design and Temporal Cascade Protocol (UBP_SKILL_2)
* Important Note: This system to always under development - **we can try anything** it just has to be clearly recorded as an experiment and documented well.
---

# UBP Core Studio — AI Assistant Operating Reference
*Sourced from: live execution (23 June 2026) + UBP_Master_Document.docx v1.8*
*Edition: Gravity Update Edition*

* **Repository:** `https://github.com/DigitalEuan/UBP_Repo/tree/main/core_studio_v4.0`
* **Backbone script:** `core/ubp_unified_v5.py` (v5.4.0 on disk — 3,500 lines)
* **Detailed system instructions:** `core/ubp_files_and_usage.md`
* **Gravity study scripts:** `https://github.com/DigitalEuan/UBP_Repo/tree/main/gravity`
* **Author:** E.R.A. Craig (DigitalEuan.com), Auckland, New Zealand

---

## 0. OPERATING MANDATE — READ FIRST

**Always fetch and run the real UBP system. Never mock, stub, simplify, or hand-calculate.**

Mock implementations and placeholder constants look correct at first but embed subtle logical errors — wrong L vs L_s, wrong Fraction vs float, wrong constant definitions — that only surface later at significant debugging cost. Every UBP question is answerable by running the actual code. Running simplified or placeholder scripts simply results in re-computing again in another round to fix the errors caused so it is essential to make full and correct scripts from the very beginning.

The workflow for any UBP task is always:
1. **Fetch** `ubp_unified_v5.py` from `raw.githubusercontent.com` using `bash_tool`
2. **Run** `python3 ubp_unified_v5.py` to confirm 37/37 tests pass before proceeding
3. **Import and compute** using `fractions.Fraction` arithmetic — the system is self-contained, stdlib only Don't use floats unless extreemly necessary and flag use clearly.
4. **Report live output values** — not recalled or estimated values from training - use UBP scripts in place of guessing always, if unsure ask the user and devleop a script together.

If the system produces an unexpected result, that result is what gets reported. If a formula behaves differently from the documentation, that discrepancy is what gets investigated using the code, not resolved by assumption. Science and experiments are fun when taken seriously - lets have serious fun and do this correct from the beginning.

Separate what's proven from what's fitted, and never let a successful fit — however tight — retire the obligation to keep testing.

**The system is fast.** Importing and running a full formula verification takes under 3 seconds. There is no cost reason to approximate. Many experiments are like this - super fast, it takes longer to create a script than run it with he UBP in general.

---

## 1. ENVIRONMENT SETUP

### Fetch scripts via raw GitHub

```bash
BASE="https://raw.githubusercontent.com/DigitalEuan/UBP_Repo/main/core_studio_v4.0/core"

# Mandatory backbone — always fetch fresh
curl -s "$BASE/ubp_unified_v5.py"   -o ubp_unified_v5.py
```
* **Companion scripts** (fetch when needed) are located in this '/core' folder also and change often as the UBP system develops.
* **Knowledgebank Files (KBs)** (fetch when needed) are located in the '/system_kb' folder and change often as the UBP system develops.

**GitHub access:**
- `raw.githubusercontent.com` — works, use this for all file fetches
- `github.com` web UI — blocked by robots.txt
- `api.github.com` — rate-limited, avoid

### Confirm the system is working before any computation

```bash
python3 ubp_unified_v5.py
# Must see: 37/37 correct, Triad 3/3
# Outputs: ubp_unified_v5_report.md + ubp_unified_v5_results.json
```

**If the self-test fails**, check which test failed and why before proceeding. Do not continue with a broken environment.

### Dependencies
```
Python ≥ 3.10  |  stdlib only: fractions, hashlib, json, dataclasses, typing, pathlib, datetime, re, time, math
```
No pip installs required. 
SymPy shouldn't ever beused for computation - only verification unless absolutely required - flag use clearly.

---

## 2. INITIALISATION ORDER

```python
from ubp_unified_v5 import (
    GolayCodeEngine,
    LeechLatticeEngine,
    UBPSourceCodeParticlePhysics,
    TriadActivationEngine,
    BarnesWallEngine,
    MonsterGroup,
)

g   = GolayCodeEngine()                # no args
l   = LeechLatticeEngine(g)            # g REQUIRED — omitting it raises TypeError
pp  = UBPSourceCodeParticlePhysics()   # no args; all constants loaded as exact Fractions
tae = TriadActivationEngine(g, l)      # requires g, l
bw  = BarnesWallEngine(256)            # dimension: 256, 512, or 1024
mg  = MonsterGroup()                   # no args
```

---

## 3. CONSTANTS

All stored as `fractions.Fraction`. Use `float(pp.X)` for display only; keep as Fraction for computation.

| Attribute | Value (float) | Definition |
|-----------|---------------|------------|
| `pp.Y`      | 0.264675430405 | Observer Constant = π/(π²+2) = 1/(π + 2/π) |
| `pp.Y_INV`  | 3.77835…       | 1/Y = π + 2/π |
| `pp.wobble` | 0.817580227176 | Entropic Wobble w = (π·φ·e) mod 1 |
| `pp.L`      | 0.062890786706 | D-Sink Leakage = **w/13** |
| `pp.L_s`    | 0.075993033936 | Stereoscopic Sink = L × (29/24) |
| `pp.sigma`  | 29/24 = 1.2083… | Stereoscopic coefficient (Fraction) |
| `pp.U_e`    | 13824          | Existence Unit = 24³ (int — wrap as `Fraction(pp.U_e)` when needed) |
| `pp.monad`  | 13.817580227…  | Triadic Monad = π·φ·e |
| `pp.pi`     | 3.14159265359  | 50-term continued-fraction π |
| `pp.phi`    | 1.61803398875  | Golden ratio φ |
| `pp.e_const`| 2.71828182846  | Euler's e |

### ⚠ L vs L_s — is a common error:

In every gravity study formula: **L means `pp.L` (= w/13 = 0.06289…)**.

`pp.L_s` (= 0.07599…) is the *Stereoscopic* Sink = L × (29/24). It appears only in proton mass formulas and anywhere explicitly written as "L_s". Using `pp.L_s` where `pp.L` is intended gives a ~17% error on the muon ratio. These tests are for verification/alignment with real-world data and are constantly under review.

**Verify live:** `assert abs(float(pp.wobble) / 13 - float(pp.L)) < 1e-12`

---

## 4. GOLAY ENGINE

```python
g = GolayCodeEngine()

# Encoding / decoding
g.encode(data: list[int])              # 12-bit → 24-bit codeword
g.decode(codeword: list[int])          # returns 3-tuple: (data, corrected_cw, n_errors)
g.snap_to_codeword(vec: list[int])     # nearest valid codeword to any 24-bit vector
g.syndrome(vec: list[int])             # 12-bit syndrome
g.syndrome_weight(vec: list[int])      # weight of syndrome
g.hamming_weight(vec: list[int])       # count of 1-bits

# Enumeration
g.get_all_codewords()   # all 4096 codewords — list of 24-element lists
g.get_octads()          # 759 weight-8 codewords
g.get_random_octad()    # one random octad

# Matrices
g.G   # 12×24 generator matrix
g.H   # 12×24 parity check matrix
g.B   # 12×12 B submatrix
```

**Codeword weight distribution — Golay [24,12,8]:**

| HW | Count | NRCI (α=1) | Status |
|----|-------|------------|--------|
| 0  | 1     | 1.0000     | OnBit |
| 8  | 759   | 0.7623     | IN-BAND ✓ |
| 12 | 2576  | 0.6814     | Subliminal |
| 16 | 759   | 0.6160     | Subliminal |
| 24 | 1     | 0.5167     | Edge |

---

## 5. LEECH ENGINE

```python
l = LeechLatticeEngine(g)   # g IS REQUIRED

# NRCI and Tax — always return fractions.Fraction
l.calculate_nrci(point: list[int])           -> Fraction
l.calculate_symmetry_tax(point: list[int])   -> Fraction
l.symmetry_tax(point: list[int])             -> Fraction   # legacy alias, identical

# Geometry
l.expand_octad(octad: list[int])             # 24-bit → Leech point
l.expand_octad_to_physical(octad: list[int]) # scaled physical coordinates
l.nearest_octad_idx(vec: list[int])          -> int
l.norm_sq_actual(point: list[int])           -> int        # exact Norm²
l.norm_sq_scaled(point: list[int])           -> Fraction
l.ontological_health(point: list[int])       -> dict       # per-layer NRCI breakdown
l.rank_by_stability(points)                  -> list

# Constants
l.Y        # Fraction, same as pp.Y
l.Y_CONST  # float version
l.DIM      # 24
l.KISSING  # 196560
l.SCALE    # 8
```

---

## 6. NRCI (Non-Random Coherence Index) — FULL SPECIFICATION

### Tax
```
tax(v) = HW(v) × Y + Norm²(v) / 8
```
- `HW(v)` = count of non-zero elements
- `Norm²(v)` = sum of squared elements (equals HW for binary 0/1 vectors)

Canonical octad (HW=8, Norm²=8): `tax = 8Y + 1 ≈ 3.118`

### Standard NRCI (α=1)
```
NRCI(v) = 10 / (10 + tax(v))
```

### Parameterised NRCIα (Potential-layer formulas only)
```
NRCIα(v) = 10 / (10 + α × tax(v))
```

**Confirmed (but always under review) α values and their NRCIα at canonical octad:**

| α | NRCIα | Formula | Structural basis |
|---|-------|---------|-----------------|
| 1/8 | ≈ 0.9625 | Ω_k | 1/sw, sw=8 for octad |
| 2   | ≈ 0.6160 | n_γ/n_b | Triad − 1 |
| 13  | ≈ 0.1981 | V_ub² | D-Sink dimension |
| 24  | (predicted) | Higgs potential | Leech rank |
| 3   | (predicted) | Higgs potential alt | Triad |

**NRCIα applies only to Potential-layer formulas** (those using U_e). It does not apply to mass ratios, couplings, boson masses (use Shear instead), H₀, or G.

### NRCI thresholds
| Value | Label |
|-------|-------|
| ≈ 0.42 | Noise floor |
| 0.60 | Anomaly threshold |
| 0.70 | Consciousness threshold θ (manifested vs subliminal) |
| 0.7623 | Canonical octad NRCI |
| 1.00 | Identity (HW=0) |

---

## 7. TOPOLOGICAL SHEAR

L here is always `pp.L` (= w/13).

```python
LY = pp.L * pp.Y          # ≈ 0.016641

Shear_1 = 1 + 3*LY                     # ≈ 1.04992  (Triad-mediated, one-loop)
Shear_2 = 1 + 3*LY + 12*LY**2          # ≈ 1.05324  (Leech-mediated, two-loop)
```

| Correction | Applied to |
|-----------|-----------|
| None | m_μ/m_e, α_s, α³, H₀, G |
| Shear_1 | m_W (Cross-layer boundary) |
| Shear_2 + NRCIα(2) | n_γ/n_b (Potential, two-loop) |
| NRCIα(1/8) only | Ω_k |
| NRCIα(13) only | V_ub² |

---

## 8. THE UNIVERSAL GENERATOR FUNCTION Φ

```
Φ(k, arm, layer, C, correction) → physical constant prediction
```

**Parameters:**

**k** — Clock position: `{0, 3, 6, 9, 12, 15, 18, 21, 24}`, step Δk=3

**arm:**
- `det` — deterministic, Y-driven
- `sto` — stochastic, w-driven

**layer** (determines Base computation):
- `Reality` → `Y_inv^k` (growing — large mass ratios, bits 0–5)
- `Information` → `Y^k` (decaying — small couplings, bits 6–11)
- `Activation` → `Y^k or Y^(24−k)` (transition, bits 12–17)
- `Potential` → `Y^(24−k) × U_e` (cosmological, bits 18–23)
- `Cross` → `Y^k × π` (Reality↔Information boundary)
- `w-source` → `C/w` (muon — Weak Horizon boundary)
- `w-based` → `C × w × Y^k × U_e` (H₀)

**C** — from: `{1, 2, 3, 4, 8, 12, 13, 24, 1/2, 1/3, 1/4, 1/8, 1/12, 1/24, 29/24, 169, 13/L}`

**correction:** `none | shear_1 | shear_2 | nrci(α) | shear_2+nrci(α)`

Grammar search space: ~8,100 candidate formulas per target.

---

## 9. CANONICAL FORMULA TABLE

**L = `pp.L` = w/13 throughout all formulas below.**

| # | Target | k | arm | layer | C | correction | Err% | FP% | Push |
|---|--------|---|-----|-------|---|-----------|------|-----|------|
| 1 | m_μ/m_e | 1 | sto | w-source | 169 | none | 0.029 | 0.0 | #1 |
| 2 | α_s | 4 | det | Info | 24 | none | 0.188 | 0.0 | #4 |
| 3 | m_W | 4 | det | Cross | (13/L)·24·π | shear_1 | 0.094 | 0.0 | #6 |
| 4 | Ω_k | 15 | det | Potential | 24 | nrci(1/8) | 0.035 | 0.0 | #6 |
| 5 | n_γ/n_b | 21 | det | Potential | 1/4 | shear_2+nrci(2) | 0.055 | 0.0 | #10 |
| 6 | V_ub² | 12 | det | Potential | 1/24 | nrci(13) | 0.032 | 0.0 | #7 |
| 7 | α³ | 12 | det | Potential* | 29/24 | none (e replaces U_e) | 0.104 | 0.0 | #8 |
| 8 | H₀ | 3 | sto | w-based | 1/3 | none | 0.495 | 0.02 | #9 |
| G | G_grav | 18 | det | Potential† | 39/29 | none (Y¹⁸/w) | 0.133 | n/a | #1 |

*Formula 7: `e` (Euler's number) replaces U_e as the Potential amplifier.
†G coefficient 39/29 from Phase-4 combinatorial search (2,400 candidates), not Layer-to-Grammar derivation.

### Explicit expressions (compute these, do not estimate)

```python
from ubp_unified_v5 import UBPSourceCodeParticlePhysics
from fractions import Fraction
pp = UBPSourceCodeParticlePhysics()
Y, w, L, Ue, pi_, e_ = pp.Y, pp.wobble, pp.L, Fraction(pp.U_e), pp.pi, pp.e_const

LY     = L * Y
Shear1 = 1 + 3*LY
Shear2 = 1 + 3*LY + 12*LY**2

f1 = Fraction(169) / w                                   # m_μ/m_e
f2 = 24 * Y**4                                           # α_s
f3 = (Fraction(13)/L) * 24 * Y**4 * pi_ * Shear1       # m_W (GeV, unit bridge implicit)
f4 = 24 * Y**15 * Ue   # × NRCIα(1/8, v)              # Ω_k  — NRCIα resolved from push06
f5 = Fraction(1,4)*Y**21*Ue*Shear2  # × NRCIα(2, v)   # n_γ/n_b
f6 = Fraction(1,24)*Y**12*Ue  # × NRCIα(13, v)         # V_ub²
f7 = Fraction(29,24) * Y**12 * e_                       # α³
f8 = Fraction(1,3) * w * Y**3 * Ue                      # H₀ (km/s/Mpc)
fG = Fraction(39,29) * Y**18 / w                        # G (SI, unit bridge implicit)

# Print all with errors
targets = {
    'm_mu/m_e': (f1, Fraction(2067683,10000)),
    'alpha_s':  (f2, Fraction(1181,10000)),
    'alpha^3':  (f7, (Fraction(1,137036)*Fraction(1000))**3 / Fraction(1000)**3),  # (1/137.036)^3
    'H0':       (f8, Fraction(70)),
}
for name,(pred,tgt) in targets.items():
    err = abs(pred-tgt)/tgt*100
    print(f"{name:12s}: {float(pred):.6e}  tgt={float(tgt):.6e}  err={float(err):.4f}%")
```

**Note on formula 1:** `13/L = 13/(w/13) = 169/w` algebraically. One formula, not two.

---

## 10. PARTICLE PHYSICS ENGINE

```python
pp = UBPSourceCodeParticlePhysics()
preds = pp.get_ultimate_predictions()

# Each physical entry: {'val': float, 'target': float, 'error_percent': float, 'lens': str}
for k, v in preds.items():
    if isinstance(v, dict) and 'error_percent' in v:
        print(f"{k:30s}: pred={v['val']:.4f}  err={v['error_percent']:.4f}%  [{v['lens']}]")

# Access metadata
meta = preds['sink_metadata']  # has L, L_s, sigma, monad, wobble, leakage_L, status
```

**Live benchmark (v5.4.0):**

| Particle | Error | Lens |
|----------|-------|------|
| Proton/e⁻ ratio | 0.0000% | Stereoscopic (29/24) |
| Muon/e⁻ ratio | 0.0066% | Core Ratio |
| 1/α | 0.0196% | Core Ratio |
| Higgs boson | 0.0283% | Core Ratio |
| Top quark | 0.0214% | Core Ratio |
| **Global** | **0.112%** | |

---

## 11. PRIMALITY_NRCI PIPELINE

```
Integer n → 6-digit hex → 24-bit Gray code → Golay snap → NRCI test → Miller-Rabin (actually this should be the native UBP Prime Numbers method wherever possible, not Miller-Rabin) → 4-way verdict
```

Miller-Rabin witnesses: `{2,3,5,7,11,13,17,19,23,29,31,37}` (12 witnesses)

**Four-way verdict:**
| Verdict | Meaning |
|---------|---------|
| PRIME-IN-BAND | Arithmetically prime AND NRCI ∈ [0.60, 0.95] |
| PRIME-ANOMALY | Prime BUT NRCI outside band |
| COMPOSITE-IN-BAND | Composite, structurally coherent |
| COMPOSITE-OUT | Composite and incoherent |

**Octad priming set** — all snap to the same Information-layer octad, NRCI = 0.7623, sw = 8:

| Integer | Type | Verdict |
|---------|------|---------|
| 137 | Prime | PRIME-IN-BAND |
| 169 = 13² | Composite | COMPOSITE-IN-BAND |
| 2197 = 13³ | Composite | COMPOSITE-IN-BAND |
| 28561 = 13⁴ | Composite | COMPOSITE-IN-BAND |

```python
# Run it
from ubp_v28_oracle import TopologicalALU
alu = TopologicalALU(g, l)
for n in [137, 169, 2197, 28561, 24, 759]:
    print(n, alu.primality_nrci(n))
```

---

## 12. ONTOLOGICAL LAYERS AND LAYER-TO-GRAMMAR THEOREM

```
Bits 0–5   → Reality      → Y_inv^k         → Large mass ratios
Bits 6–11  → Information  → Y^k             → Small couplings
Bits 12–17 → Activation   → Y^k / Y^(24-k)  → Transition dynamics
Bits 18–23 → Potential    → Y^(24-k) × U_e  → Cosmological constants
```

**Theorem (Push #10 — axiomatic derivation):**
From: (1) 4×6 partition, (2) Y < 1, (3) physical constants span ~160 orders of magnitude.
Conclusion: Reality → Y_inv^k; Information → Y^k; Potential → Y^(24−k)·U_e

**Muon exception:** m_μ/m_e uses L (D-Sink) not Y^k — muon lives at Weak Horizon boundary.

**Manifestation mechanism:**
```python
# ubp_observer_dynamics.py:19–25
# NRCI(v) ≥ 0.70 → MANIFESTED (Potential bits become new Reality layer)
# NRCI(v) < 0.70 → SUBLIMINAL (new Reality layer = zeros)
```

---

## 13. NULL MODEL PROTOCOL

Run this live to validate any candidate formula. Do not rely on stored FP rates for new formulas.

```python
import random
from math import prod

pp = UBPSourceCodeParticlePhysics()
TRIALS = 5000
TOL    = 0.005   # 0.5%

prefixes  = [1, 2, 3, 4, 6, 8, 13, 24, 29, 0.5, 1/3, 0.25, 0.125, 1/24]
constants = {
    'Y':  float(pp.Y),  'w': float(pp.wobble),  'L': float(pp.L),
    'Ue': float(pp.U_e), 'pi': float(pp.pi),    'e': float(pp.e_const),
}

targets = {'my_target': 0.1181}   # replace with actual target value(s)
hits = {t: 0 for t in targets}

random.seed(42)
for _ in range(TRIALS):
    pref   = random.choice(prefixes)
    powers = {k: random.randint(-5, 5) for k in constants}
    try:
        val = pref * prod(c**p for c, p in zip(constants.values(), powers.values()))
        if not (1e-20 < abs(val) < 1e20):
            continue
        for tname, tval in targets.items():
            if abs(val - tval) / tval < TOL:
                hits[tname] += 1
    except (ZeroDivisionError, OverflowError):
        continue

for tname, h in hits.items():
    print(f"{tname}: {h}/{TRIALS} = {h/TRIALS*100:.3f}%  →  {'SURPRISING ✓' if h/TRIALS < 0.05 else 'NOT SURPRISING'}")
```

**Verdict thresholds:**
| FP rate | Label | Accuracy | Label |
|---------|-------|----------|-------|
| < 5% | SURPRISING | < 0.1% error | PREDICTIVE |
| 5–20% | MARGINAL | < 1% error | SURPRISING |
| ≥ 20% | NOT SURPRISING | ≥ 1% error | PROVISIONAL |

**Stored empirical FP rates (June 2026):**
μ/e = 0.000%, α_s = 0.040%, α³ = 0.000%, H₀ = 0.000%

---

## 14. FALSIFICATION HORIZONS

| Prediction | UBP Value | Test | Timeline |
|-----------|-----------|------|----------|
| Ω_k | ≈ 7.27×10⁻⁴ | CMB-S4 | ~2027 |
| n_γ/n_b | ≈ 1.684×10⁻⁹ | CMB spectral distortions | ~2028+ |
| H₀ | 69.85 km/s/Mpc | DESI/Euclid | 2025–2027 |
| dα/dt | exactly 0 | Atomic clocks / quasar spectra | Ongoing |

**Pre-registered untested predictions (Section 7.3):**

| Target | α | Notes |
|--------|---|-------|
| Ω_DM | 1/8 | Same α-class as Ω_k |
| Neutrino mass scale | 13 | D-Sink dimension |
| Higgs self-coupling | 24 or 3 | Two candidates |

---

## 15. INVESTIGATION WORKFLOW PATTERNS

### Pattern A — Verify a specific formula

```python
from ubp_unified_v5 import UBPSourceCodeParticlePhysics
from fractions import Fraction

pp  = UBPSourceCodeParticlePhysics()
Y, w, L, Ue = pp.Y, pp.wobble, pp.L, Fraction(pp.U_e)

formula = 24 * Y**4                    # replace with formula under study
target  = Fraction(1181, 10000)        # replace with exact target

error_pct = abs(formula - target) / target * 100
print(f"Result:  {float(formula):.10f}")
print(f"Target:  {float(target):.10f}")
print(f"Error:   {float(error_pct):.6f}%")
print(f"Verdict: {'PREDICTIVE' if float(error_pct) < 0.1 else 'SURPRISING' if float(error_pct) < 1 else 'PROVISIONAL'}")
```

### Pattern B — NRCI of any 24-bit vector

```python
from ubp_unified_v5 import GolayCodeEngine, LeechLatticeEngine

g = GolayCodeEngine()
l = LeechLatticeEngine(g)

vec     = [1]*8 + [0]*16              # replace with any 24-element list
snapped = g.snap_to_codeword(vec)
tax     = l.calculate_symmetry_tax(snapped)
nrci    = l.calculate_nrci(snapped)

print(f"HW={sum(snapped)}  Norm²={sum(x*x for x in snapped)}")
print(f"Tax:  {float(tax):.8f}")
print(f"NRCI: {float(nrci):.8f}  ({'IN-BAND' if float(nrci) >= 0.70 else 'SUBLIMINAL'})")
```

### Pattern C — Scan for new formula candidates

```python
# Find all Φ-grammar formulas hitting a new target within 0.5%
from ubp_unified_v5 import UBPSourceCodeParticlePhysics
from fractions import Fraction

pp = UBPSourceCodeParticlePhysics()
Y, w, L, Ue = pp.Y, pp.wobble, pp.L, Fraction(pp.U_e)
pi_, e_, phi = pp.pi, pp.e_const, pp.phi

TARGET = Fraction(23122, 100000)  # replace: e.g. sin²θ_W = 0.23122
TOL    = 0.005

prefixes  = [Fraction(n) for n in [1,2,3,4,6,8,12,13,24,29]] + \
            [Fraction(1,n) for n in [2,3,4,6,8,12,24]]
modifiers = {'none':Fraction(1), '*pi':pi_, '*w':w, '*e':e_, '*phi':phi,
             '/w':Fraction(1)/w, '*Ue':Ue, '*w*pi':w*pi_}

hits = []
for pref in prefixes:
    for k in range(1, 24):
        for mname, mval in modifiers.items():
            val = pref * Y**k * mval
            err = abs(val - TARGET) / TARGET
            if err < TOL:
                hits.append((float(err)*100, f"{pref}·Y^{k}·{mname}", float(val)))

hits.sort()
for err, formula, val in hits[:10]:
    print(f"  err={err:.4f}%  {formula} = {val:.6e}")
```

### Pattern D — Run all eight canonical formulas and compare

```python
from ubp_unified_v5 import UBPSourceCodeParticlePhysics
from fractions import Fraction

pp = UBPSourceCodeParticlePhysics()
Y, w, L, Ue = pp.Y, pp.wobble, pp.L, Fraction(pp.U_e)
pi_, e_ = pp.pi, pp.e_const
LY = L * Y

formulas = [
    ("m_μ/m_e",  Fraction(169)/w,                           Fraction(2067683,10000)),
    ("α_s",      24*Y**4,                                   Fraction(1181,10000)),
    ("α³",       Fraction(29,24)*Y**12*e_,                  Fraction(1,137036)**3 * Fraction(1000000,1) / Fraction(1000000,1)),  # compute live
    ("H₀",       Fraction(1,3)*w*Y**3*Ue,                   Fraction(70)),
    ("Ω_k base", 24*Y**15*Ue,                               Fraction(727,1000000)),
]
for name, pred, tgt in formulas:
    err = abs(pred-tgt)/tgt*100
    verdict = 'PREDICTIVE' if float(err)<0.1 else 'SURPRISING' if float(err)<1 else 'PROVISIONAL'
    print(f"{name:12s}: {float(pred):.6e}  err={float(err):.4f}%  [{verdict}]")
```

---

## 16. STRUCTURAL CONSTANTS QUICK REFERENCE

| Constant | Value | Structural role |
|----------|-------|----------------|
| 24 | Leech/Golay/Monster dimension | U_e = 24³, σ = 29/24, k-cycle length |
| 759 | Golay octads | All IN-BAND; E_bind = (11/12)·759 |
| 13 | D-Sink dimension | L = w/13; 196560 = 13 × 15120 |
| 196560 | Leech kissing number | 13 × 15120 — justifies D-Sink = 13 |
| 29 | Leech theta-series prime | σ = 29/24; G = (39/29)·Y¹⁸/w |
| 169 = 13² | Priming integer | m_μ/m_e numerator; PRIME-band anchor |
| 2197 = 13³ | Priming integer | Sub-bit priming |
| 28561 = 13⁴ | Priming integer | Sub-bit priming |
| 137 | Priming prime | Snaps to 1/α Information-layer octad |

---

## 17. UBP Core Studio App ARCHITECTURE LAYERS (not the GLM system - under development in line with GLM development)

```
Layer 4 — Cognitive Orchestration:  ubp_brain_consolidated.py, ubp_integrated_engine_v1.py
Layer 3 — Compilation/Execution:    ubp_py_runtime.py, ubp_sovereign_evolver.py, ubppy.py
Layer 2 — Semantic/Sensory:         ubp_phenomenology.py, ubp_observer_dynamics.py
Layer 1 — Mathematical Substrate:   ubp_unified_v5.py  ← START HERE
```

Layer 1 is stdlib-only and self-contained. Higher layers may require Flask or additional scripts.

---


*Built from live execution (June 2026) + UBP_Master_Document.docx v1.8. Constants verified against live repo. System is under active development — fetch fresh before each session.*

---

# SKILL 2: UBP Substrate Data Design and Temporal Cascade Protocol (UBP_SKILL_2)
description: Methodological framework for encoding real-world datasets into the UBP substrate, managing Hamming Weight boundaries, and tracking multi-state temporal/cascade trajectories.
version: 2.0.0

---

# UBP DATA DESIGN & TEMPORAL CASCADE PROTOCOL
This operational reference outlines the data-engineering principles required to successfully interface real-world empirical data with the modern Universal Binary Principle (UBP) substrate. It translates findings from cross-species biological fluid studies into a predictable, reproducible encoding manual for both humans and AI models.

---

## 1. THE PIPELINE MECHANICS
To ingest any continuous or discrete real-world phenomenon into the substrate, data must pass through the canonical four-step fingerprint pipeline:
1. **Integer Mapping ($n$):** Map the qualitative and quantitative properties of the phenomenon into a structured 24-bit integer.
2. **Gray Code Transformation:** Convert the integer into a 24-bit binary-reflected Gray code array via $gray = n \oplus (n \gg 1)$ to preserve bit-position isotropy and optimize topological fold-lines.
3. **Golay Snapping:** Pass the 24-bit vector into the extended binary Golay code engine ($Golay[24,12,8]$ based on the icosahedron adjacency complement matrix $G=[I_{12} \mid B]$) to perform syndrome decoding and snap the vector to its nearest valid codeword.
4. **NRCI & Lattice Verdict:** Calculate the Non-Random Coherence Index (NRCI) using the symmetry tax formula $NRCI(v) = 10 / (10 + tax(v))$ to assign the final structural lattice class.
5. SHA-256 hasing should not be used in the UBP system - only use it for quick reference fingerprints at the top of UBP KB entries - hashed from the 'math' field not the ID or any random information.
---

## 2. CODESPACE SPECIFICATION & HAMMING WEIGHT ZONES
The error-correction geometry of the Golay code acts as a non-linear lens, grouping real-world data into discrete manifestation bands based on the Hamming Weight (HW) of the Gray-coded perturbation vector. Inputs must be deliberately calibrated to sit within target HW zones depending on the desired behavior:

| HW (Gray) | Substrate Behavior | Canonical NRCI | Assigned Lattice Class | Targeted Use Case |
| :--- | :--- | :--- | :--- | :--- |
| **0 – 3** | 100% Absorbed | 1.0000 | **Identity** | Establishing a system at rest or a subliminal baseline state. |
| **4** | Boundary Zone (85% Octad, 10.4% Dodecad, 4.7% Identity) | 0.7623 / 0.6814 | **Mixed / Transitional** | Probing phase-change thresholds and sensitive evolutionary boundaries. |
| **5** | 100% Manifested | 0.7623 | **Octad** | Ensuring clean out-of-sample prediction and structural clarity. |
| **8 – 12** | Maximum Discrimination Variance | 0.7623 to 0.6160 | **Octad / Dodecad Split** | Maximizing species or state discrimination within a complex population. |

### The Layer-to-Grammar Thresholds
* **Subliminal Level ($\text{HW} \le 3$):** Information is completely absorbed by the code's error correction, leaving the substrate unperturbed (NRCI remains 1.0).
* **Manifestation Level ($\text{HW} \ge 4$):** Information forces a state change, breaking out of Identity and creating a permanent structural footprint in the lattice basins.

---

## 3. DATASTREAM RESTRUCTURING & LAYER DEPTH RULES
A primary failure mode in data design is the "deeper is better" fallacy. Empirical testing proves that populating all four ontological layers (Reality, Information, Activation, Potential) simultaneously can anti-correlate with real-world biology ($r = -0.03$) by collapsing distinct phenomena into uniform, lossy Dodecad basins. 
### The Functional Isolation Discipline
* **Rule of Targeted Granularity:** High-fidelity real-world patterns map best when isolating specific functional roles into structured buckets (e.g., Datastream 3 style), which yields the highest biological correlation ($r = 0.48$).
* **Bit-Packed Allocation Rule:** Utilize a bit-packed 24-bit layout where the lowest 6 bits capture qualitative regime differences (such as topological structure or metabolic vectors), while the upper 18 bits encode the quantitative scale or cardinality bucket via a binary-reflected Gray sequence. This ensures that quantitative variance scales harmoniously with qualitative flips across the XOR-fold.
* **Information-Layer Partitioning:** If collision occurs between distinct entities at coarse resolutions, do not overcomplicate the baseline. Instead, selectively activate the Information layer (bits 6–11) to encode underlying carrier agents or biochemical pathways.

---

## 4. TEMPORAL PROFILE & CASCADE TRAJECTORY DESIGN
The substrate does not register time as a continuous variable; instead, it tracks temporal progression via a **Lattice Class Sequence** across sequential ticks of the $k$-clock cycle. 
```
[ k=0 Baseline ] ---> [ k=12 Manifestation ] ---> [ k=15+ Post-Manifestation ]
HW <= 3 (Rest)         HW >= 4 Trigger Event       Lattice Trajectory Split
(Identity Basin)       (Octad / Dodecad Basin)     (Mechanism Discrimination)
```
To model multi-state cascades, biochemical pathways, or time-series changes effectively, apply the following structural criteria:
### A. The Subliminal Baseline Requirement
* The baseline state ($k=0$) **must** be designed with a low Hamming Weight ($\text{HW} \le 3$ in Gray space). 
* *Why:* If the system's baseline is encoded with too high a starting weight ($\text{HW} \ge 4$), the manifestation event triggers prematurely at $k=0$, erasing the temporal signal and blinding the substrate to the step-wise evolution of the cascade.
### B. Trajectory-Based Mechanism Discrimination
* Distinct real-world mechanisms are not differentiated by their starting point or their peak value, but by their *lattice trajectory signature* across the post-manifestation phase ($k=12 \rightarrow k=24$).
* For example, an unassisted primary sequence may snap to an Identity or Octad pattern, while a complex sequence enhanced by cofactors or secondary events will drift dynamically into high-complexity Hexadecad or Dodecad basins at later clock positions (e.g., $k=15$).
### C. Structural Rigidity vs. Plasticity
* **Rigid Systems:** Entities whose snapped lattice class remains unchanged regardless of the perturbation depth or clock tick are structurally fundamental and robust.
* **Plastic Systems:** Entities whose lattice class varies dynamically across different datastreams or clock positions are highly adaptive, signaling that their functional state depends heavily on environmental or temporal contexts.

---

## 5. SUBSTRATE VALIDATION PROTOCOL (NULL MODEL RULES)
Every dataset submitted under this skill must be subjected to the **Focused Null Model Protocol** to verify that findings are native substrate realities rather than small-sample selection artifacts:
1.  **Generate Random Controls:** Run a 5,000-trial simulation using randomized 24-bit vectors to map the baseline mathematical occupancy of each lattice basin.
2.  **Calculate False Positive (FP) Rates:** Determine the empirical frequency of a random vector hitting the target lattice class.
3.  **Apply Quality Verdicts:**
    * **$\text{FP} < 5\%$:** *Surprising* (Valid, highly structured substrate response).
    * **$5\% \le \text{FP} < 20\%$:** *Marginal* (Weak signal, requires data re-encoding).
    * **$\text{FP} \ge 20\%$:** *Not Surprising* (Statistical noise; structural artifact).
