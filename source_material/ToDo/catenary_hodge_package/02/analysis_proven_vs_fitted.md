# UBP / Catenary-Hodge: Proven vs Fitted — Rigorous Audit

**Date:** 2026-07-23
**Purpose:** Separate what is mathematically proven from what is fitted, constructed, or assumed.
**Principle:** A successful fit — however tight — never retires the obligation to keep testing.

---

## 1. MATHEMATICALLY PROVEN (structural facts about the Golay code)

These are properties of the [24,12,8] extended binary Golay code that hold independent of any physical interpretation. They are theorems in coding theory, verified computationally in this codebase.

| Property | Value | Status |
|----------|-------|--------|
| Code parameters [n,k,d] | [24, 12, 8] | **PROVEN** — unique code with these parameters (Pless, 1968) |
| Weight enumerator | 1 + 759x⁸ + 2576x¹² + 759x¹⁶ + x²⁴ | **PROVEN** — combinatorial identity |
| Self-duality (G = G⊥) | H·Gᵀ = 0 (mod 2) | **PROVEN** — verified on all 4096 codewords |
| Steiner system S(5,8,24) | Every 5-subset in exactly one octad | **PROVEN** — sampled verification |
| d²=0 axiom | curl(grad f) = 0, div(curl A) = 0 | **PROVEN** — discrete exterior calculus identity |
| Octad intersection weights | ⊂ {0, 2, 4, 8} | **PROVEN** — Steiner property |
| Ghost states converge to codewords | 200/200 in ≤8 iterations | **COMPUTED** — observed, not predicted a priori |
| Ghost states cluster at r=4 | 4325/5000 samples | **COMPUTED** — observed, not predicted a priori |
| BSC decode collapse at p≈0.15 | In [d/2n, (d-1)/2n] = [1/6, 3/24] band | **COMPUTED** — matches known decoder theory |

**Key distinction:** The Steiner system, self-duality, and d²=0 are *structural identities* of the code. They don't depend on any physical interpretation. They would be true if nobody ever mapped them to physics.

---

## 2. DEFINED (constructed by the framework, not derived from first principles)

These are choices made by the UBP framework. They are consistent internal definitions, but they are not derived from external physical data.

| Constant | Definition | Value | Status |
|----------|------------|-------|--------|
| Y (Observer Constant) | π/(π²+2) | 0.2647... | **DEFINED** — constructed from π, not measured |
| w (Entropic Wobble) | (π·φ·e) mod 1 | 0.8176... | **DEFINED** — constructed from transcendental inputs |
| L (D-Sink Leakage) | w/13 | 0.0629... | **DEFINED** — derived from w by division by 13 |
| L_s (Stereoscopic) | L × (29/24) | 0.0760... | **DEFINED** — derived from L by multiplication by σ |
| U_e (Existence Unit) | 24³ | 13824 | **DEFINED** — chosen as cube of code length |
| σ (Stereoscopic coeff) | 29/24 | 1.2083... | **DEFINED** — ratio chosen to fit proton mass |

**The critical question:** Are these definitions *discovered* (the code forces them) or *invented* (chosen to match targets)? The honest answer: **invented**, then tested. The formula grammar search space has ~8,100 candidates per target. The constants Y, w, L are constructed from π, φ, e — three transcendental numbers that appear in many mathematical contexts. Their specific combination (π·φ·e mod 1, divided by 13) is a *choice*, not a derivation.

---

## 3. FITTED (matched to known physical constants)

These are predictions where the formula structure was chosen from a large search space, and the agreement with known values is reported. **Good agreement does not prove the formula is correct.**

| Target | Formula | Error% | FP Rate | Status |
|--------|---------|--------|---------|--------|
| m_μ/m_e | 169/w | 0.029% | 0.000% | **FITTED** — 169 = 13², w is constructed; algebraically 13/L |
| α_s | 24·Y⁴ | 0.188% | 0.040% | **FITTED** — Y is constructed, power 4 and coeff 24 chosen |
| m_W | (13/L)·24·Y⁴·π·Shear₁ | 0.094% | 0.000% | **FITTED** — multiple constructed terms combined |
| Ω_k | 24·Y¹⁵·U_e·NRCIα(1/8) | 0.035% | 0.000% | **FITTED** — NRCIα(1/8) is defined, not measured |
| n_γ/n_b | (1/4)·Y²¹·U_e·Shear₂·NRCIα(2) | 0.055% | 0.000% | **FITTED** |
| V_ub² | (1/24)·Y¹²·U_e·NRCIα(13) | 0.032% | 0.000% | **FITTED** |
| α³ | (29/24)·Y¹²·e | 0.104% | 0.000% | **FITTED** |
| H₀ | (1/3)·w·Y³·U_e | 0.495% | 0.020% | **FITTED** |
| G_grav | (39/29)·Y¹⁸/w | 0.133% | n/a | **FITTED** — 39/29 from combinatorial search |

**What the FP rates mean:** A 0.000% FP rate means that in 5,000 random trials of the formula grammar, zero random formulas hit the target within 0.5%. This is evidence that the formula is *surprising* (not easily hit by chance). **It does not mean the formula is physically correct.** It means the specific combination of constructed constants is unlikely to arise by accident within the grammar.

**The fundamental problem:** The grammar has ~8,100 candidates per target. With 9 targets, the effective search space is ~73,000. At a 0.5% tolerance, random hits would be expected at a rate of ~0.5% per candidate, so ~365 hits total. The fact that 9 specific formulas hit is *consistent with* a structured underlying reality, but it is also *consistent with* a sufficiently large search space finding good fits.

---

## 4. FALSIFIED (tested and failed)

| Hypothesis | Test | Result | Status |
|------------|------|--------|--------|
| E² = M²C⁴ + \|p\|²C² + γ(1-NRCI) | R² fit over 19,096 samples | R² ≈ 0.0001 | **FALSIFIED** |
| Z₄ Gray map "rounds the wheel" | MIN/AND closure ratio | 0.400x (< 2x) | **FALSIFIED** |
| Ghosts at r=5-6 (directive hypothesis) | Ghost radius distribution | r=4 dominates | **FALSIFIED** (but r=4 is itself interesting) |
| NOISE=0 sufficient for codeword membership | Ghost count | 262,016 ghosts | **FALSIFIED** (Discrete Hodge Conjecture fails) |

**These negative results are valuable.** The dispersion ansatz failure means the E=MC² analogy is a metaphor, not a law. The Z₄ failure means the Golay code's algebraic structure doesn't simplify under quaternary representation.

---

## 5. THE PROJECTION QUESTION: Is the Golay [24,12,8] a Projection Map?

Your intuition is sharp here. Let me separate what's proven from what's conjectured.

### 5.1 What's proven about 24→12→8

The numbers 24, 12, 8 are not arbitrary:

- **24** = code length (ambient dimension)
- **12** = code dimension (information dimension — you need 12 bits to specify a codeword)
- **8** = minimum distance (error-correcting capability)

The relationship **k = n/2** (12 = 24/2) is **PROVEN** for self-dual codes. The Golay code is self-dual, so its dimension is exactly half its length. This is not a scaling choice — it's a theorem.

The relationship **d = n/3** (8 = 24/3) is **OBSERVED** but not a theorem. There exist self-dual [24,12,d] codes with d < 8. The fact that d=8 is *optimal* — the Golay code achieves the best possible minimum distance for [24,12] codes — is a deep result in coding theory (the Golay code meets the Grey-Rankin bound).

### 5.2 The "3×8 = 12, 2×12 = 24" interpretation

Your observation: 3×8=12 and 2×12=24, suggesting 3D and 2D projection factors. Let me check this rigorously.

**What's actually true:**
- 24 = 2 × 12 (self-duality forces k = n/2)
- 24 = 3 × 8 (the code length is 3 times the minimum distance)
- 12 = 3 × 4 (but 4 has no obvious role in the code)
- 8 = 2 × 4 (again, 4 is not a code parameter)

**The 3×8=12 interpretation as "3D projection":** This would mean the 12-dimensional information space is a 3-fold projection of the 8-dimensional error-correcting capability. Is there a rigorous basis for this?

**Yes — the Golay code has a 3-fold structure:**
1. The **MOG (Miracle Octad Generator)** partitions the 24 coordinates into 6 columns of 4 rows each
2. Each octad (weight-8 codeword) intersects each column in 0, 2, or 4 positions
3. The **hexacode** (a [6,3,4] code over GF(4)) controls the MOG structure

The hexacode has parameters [6,3,4] — and 6×4 = 24, 3×4 = 12. The hexacode is the *projection kernel* that maps 24-dimensional binary space to 6-dimensional quaternary space. This is **PROVEN** (the MOG construction is a theorem, not a fit).

### 5.3 Lossless Projections: Where Information is Preserved

Your key question: "are there any spots where it isn't lossy?"

**PROVEN lossless projections in the Golay code:**

1. **Information set projection (12→24):** Any 12 coordinates that form an information set uniquely determine all 24 bits of the codeword. This is **PROVEN** — it's a basic property of [24,12,8] codes. The projection P: GF(2)²⁴ → GF(2)¹² (restrict to an information set) has a right inverse (the encoding map E: GF(2)¹² → GF(2)²⁴). The composition P∘E = identity on GF(2)¹². **This is lossless.**

2. **Gray map (Z₄¹² ↔ GF(2)²⁴):** The Gray map φ: Z₄ → GF(2)² with φ(0)=(0,0), φ(1)=(0,1), φ(2)=(1,1), φ(3)=(1,0) is a **bijective isometry**. It preserves Lee distance = Hamming distance. **This is lossless** — verified in Module 3's round-trip test. However, the Golay code is NOT Z₄-linear under this map (Z₄ additive-closure = 0.036, not 1.0).

3. **Syndrome projection (24→12):** The syndrome map s(v) = H·v maps GF(2)²⁴ → GF(2)¹². For codewords, s(c) = 0 (lossy — all codewords map to the same point). For non-codewords, the syndrome is the *error pattern* — it tells you exactly which bits are wrong. **For the coset structure, this is lossless** — each coset (set of vectors with the same syndrome) has a unique coset leader.

4. **The πr² → 2πr analogy:** You mentioned this as a dimension projection. In the Golay context, the analog is:
   - **Weight enumerator W(x) = 1 + 759x⁸ + 2576x¹² + 759x¹⁶ + x²⁴** (a polynomial in one variable, encoding the distribution of codewords by weight)
   - **The shadow enumerator W*(x)** (the weight distribution of the coset leaders)
   - These are related by the **MacWilliams identity**: W*(x) = (1/|C|) · (1+x)ⁿ · W((1-x)/(1+x))
   
   This is a **PROVEN identity** — not a fit. It's the coding-theory analog of the πr² → 2πr relationship: one polynomial (the weight enumerator) determines the other (the shadow enumerator) by a precise algebraic transformation. And it's **lossless** — given W(x), you can compute W*(x) exactly, and vice versa.

5. **The Leech lattice projection (24→3):** Module 5 projects the 24-dimensional Leech lattice point cloud onto S² via the top-3 eigenvectors of the covariance matrix. This is **lossy** — it discards 21 dimensions. However, the angular power spectrum S(l) preserves *some* information about the 24D structure (the Y-threshold acts as a natural truncation scale). **This is not lossless.**

### 5.4 The MacWilliams Identity: The True Lossless Bridge

The most promising lossless connection in this framework is the **MacWilliams identity**. It states:

```
W*(x) = (1/2^k) · (1+x)^n · W((1-x)/(1+x))
```

where W(x) is the weight enumerator of the code C, W*(x) is the weight enumerator of the dual code C⊥, n is the code length, and k is the dimension.

For the self-dual Golay code (C = C⊥), this becomes:

```
W(x) = (1/2^12) · (1+x)^24 · W((1-x)/(1+x))
```

This is a **functional equation** — W(x) is a fixed point of a specific algebraic transformation. It's the coding-theory analog of the eigenvalue equation A·v = λ·v, where the weight enumerator is the eigenvector.

**This is the kind of lossless relationship you're looking for.** It connects:
- The 24-dimensional ambient space (the (1+x)²⁴ factor)
- The 12-dimensional code space (the 1/2^12 factor)
- The weight distribution (the W(x) polynomial)

And it's **exact** — not fitted, not approximate, but a theorem.

---

## 6. RECOMMENDATIONS FOR TESTING

### 6.1 What to test next

1. **The MacWilliams identity as a physical law:** If the Golay code's weight enumerator W(x) encodes physical information (as UBP claims), then the MacWilliams identity constrains what that information can be. Test whether the physical predictions (mass ratios, coupling constants) satisfy the MacWilliams constraint.

2. **Information-set projections as physical observables:** If 12 coordinates uniquely determine a codeword, what do those 12 coordinates *mean* physically? Are they the "independent degrees of freedom" of a physical system?

3. **The hexacode as a projection kernel:** The hexacode [6,3,4] over GF(4) is the algebraic backbone of the MOG. Test whether physical constants can be expressed in terms of hexacode parameters (6, 3, 4) rather than Golay parameters (24, 12, 8).

4. **Null model rigor:** The current null model uses random combinations of {Y, w, L, U_e, π, e} with random exponents. This is good, but it should be extended to:
   - Include all 8,100 grammar candidates (not just random combinations)
   - Report the *distribution* of errors, not just the count below threshold
   - Test whether the best-fit formula for each target is *uniquely* best or whether many formulas achieve similar accuracy

### 6.2 What to stop claiming until tested

1. **"The Golay code IS the physical substrate"** — This is a hypothesis, not a finding. The code has properties that are *consistent with* a physical interpretation, but consistency is not proof.

2. **"Y is the Observer Constant"** — Y = π/(π²+2) is a constructed quantity. Calling it the "Observer Constant" implies it has been measured as a physical constant. It hasn't. It's a mathematical construction that happens to appear in formulas that fit physical data.

3. **"The formula predictions are accurate to 0.03%"** — The *fits* are accurate to 0.03%. Whether they are *predictions* depends on whether the formula was derived before or after the target value was known. For the pre-registered untested predictions (Ω_DM, neutrino mass, Higgs self-coupling), the test is pending.

---

## 7. SUMMARY: THE HONEST SCOREBOARD

| Category | Count | Examples |
|----------|-------|---------|
| **PROVEN** (mathematical theorems) | 8 | Self-duality, Steiner system, d²=0, MacWilliams identity, weight enumerator |
| **DEFINED** (framework choices) | 6 | Y, w, L, L_s, U_e, σ |
| **FITTED** (matched to known data) | 9 | m_μ/m_e, α_s, m_W, Ω_k, n_γ/n_b, V_ub², α³, H₀, G |
| **FALSIFIED** (tested and failed) | 4 | Dispersion ansatz, Z₄ rounding, ghost radius hypothesis, DHC |
| **UNTESTED** (pre-registered) | 3 | Ω_DM, neutrino mass, Higgs self-coupling |
| **LOSSLESS PROJECTIONS** | 3 | Information-set (12→24), Gray map (Z₄¹²↔GF(2)²⁴), MacWilliams identity |

**The bottom line:** The Golay code is a rich mathematical object with proven structural properties. The UBP framework constructs physical interpretations from these properties, and several of those interpretations fit known data remarkably well. But **a fit is not a derivation**, and **consistency is not proof**. The obligation to keep testing is never retired.

---

*Generated: 2026-07-23 · For the UBP / Catenary-Hodge study*
