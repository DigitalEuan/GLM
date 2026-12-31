# The GLM Number-Theoretic Substrate


## Tier 0 — the coarse read

**Question.** What does the number-theoretic substrate actually establish?

**Verdict.** The claim is narrower and testable.

**Deciding figure.** Every Lean statement quoted was read back out of the development rather than retyped.

**Recomputed by.** `glm_universal.reasoning.mantissa.mantissa_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 28 December 2026 (T12: the tier-0 verdict is quoted in the body, so the stronger tier contract holds).*

**The answer, in short.** The claim is narrower and testable.


*Last altered 31 October 2026 (repository check: run commands rewritten to start from the repository root, `PYTHONPATH=src` and `src/GLM.py`; the text is otherwise unchanged.)*

**Author:** Euan R. A. Craig (DigitalEuan), Auckland, New Zealand
**Date:** 3 September 2026, brought up to date 24 September 2026 (Phases 60 and 61) and 27 September 2026 (Phases 62–70)
**Checked against this repository:** every Lean statement quoted below was read
back out of `RequestProject/GLM/` rather than retyped, and every number was
recomputed by one of the scripts named in §0.3.

---

## 0. The claim, stated

### 0.1 What is claimed

The claim made here is the narrower, testable one stated in the Positioning
section of [`PROJECT_DIRECTIVES.md`](../PROJECT_DIRECTIVES.md), which is where
it is stated once for the whole repository: there is an exact substrate — the
Golay code, the Leech lattice, and the arithmetic on them, integer and
`Fraction` exact throughout — and reality maps onto it with unusual fidelity.

Some of what the substrate holds is hidden by the layer it is read at. Every
carrier here is a projection at a stated resolution — the 24-bit word, the
syndrome, the MOG cell, the Leech point, the shell — so a correspondence that is
invisible at one layer can be exact one layer up, and it is worth checking a
claim from several layer and resolution perspectives before calling it absent.
§14 below walks one number down all of those layers so that the loss at each
step can be seen rather than described.

### 0.2 What is *not* claimed

* Not that the constants of physics are derived here. Where a numerical
  coincidence is quoted, the price of the coincidence is measured too
  (`FitCapacity.lean`, and §10.3).
* Not that the optical section (§11) is exact. It is a floating-point
  simulation of a physical measurement, deliberately kept outside the exact
  package, and it is labelled as such wherever its numbers appear.
* Not that every layer is faithful. Several of the results below are negative:
  the code layer *destroys* the wobble of §14, and the layer that carries the
  information there is the syndrome, not the codeword.

### 0.3 How to reproduce every number in this document

```bash
# the exact tables of §1.3, §2.4, §9.2 and §18.3
PYTHONPATH=overlay python3 studies/scripts/number_theory_tables.py

# the worked example of §14 -- one number through every layer
PYTHONPATH=src python3 -m glm_universal.examples.number_pipeline

# the optical null-model control of §11.7 (floating point, outside the package)
python3 studies/scripts/tmm_null_model.py

# the Lean development itself
lake build          # 170 files under RequestProject/GLM/, 0 sorry
```

The Lean development is <!--figure:lean-file-count-->441<!--/figure--> files under `RequestProject/GLM/`, all building
against Mathlib for Lean 4.28.0 with **no `sorry` and no `admit`**, and no
declared axiom anywhere: every proof depends only on `propext`,
`Classical.choice`, `Quot.sound`, and — for the theorems reached through
`native_decide` — `Lean.ofReduceBool` and `Lean.trustCompiler`.

### 0.4 How this document is kept honest

Reproducing a number by hand once is not the same as the document staying true,
so the agreement is now a test:
`glm_universal/tests/test_number_theory_evidence.py` reads this file and

* re-runs `studies/scripts/number_theory_tables.py` and compares the tables of
  §1.3, §2.4, §9.2 and §18.3 **cell by cell** with the ones printed in this
  document, and checks in the last of them that the measured stream period is
  the one Lean predicts and that the walked sub-cycle count is the closed form
  and vanishes exactly at the primes;
* re-runs `glm_universal.examples.number_pipeline` and compares the §14
  transcript **line for line**, and separately checks each reading §14 draws
  out of it;
* requires every theorem named in Appendix A to exist, in the file the appendix
  puts it in;
* requires the Lean file count quoted here to be the tree's;
* requires the modules this document computes from — the coherence constants,
  the wobble, the Golay code and its decoder, the pipeline example — and the
  generator script itself to contain no float site at all, which is directive
  D7 checked by parsing rather than by assertion.

That test found two things when it was first run, and both are repaired above:
the file count had aged from 89 to 95, and the generator's prime sieve bounded
itself with `limit ** 0.5`, which is a float in a script whose whole point is
that it does not construct one. It is `math.isqrt` now. It found a third in
Phase 60: the repository tree held one more file than the overlay mirror that
the figures read, because the Phase 59 file had not been copied across. The
mirror was resynced then, and Phase 61 copied its three retrieved files into
both trees in the same step.

### 0.5 What this document covers

| part | sections | subject |
|---|---|---|
| the value layer | §1–§5 | the constants, the wobble as a Sturmian word, the mantissa wall, the irrational tower, the circle of fifths |
| the code layer | §6–§8 | the coset census, the reversible channel, tax conservation |
| the census and its use | §9–§12 | the binary period as a fingerprint, the three barriers and three freedoms, the spectroscopic analogy and its null model |
| the synthesis | §13–§14 | what the substrate holds, and one number walked down every layer |
| the arithmetic of the code | §15–§16 | why 23 and why 24, as arithmetic; the Golay code's own numbers, all proved |
| arithmetic the machine now uses | §17–§20 | the polygon and the totient, the periods of a stream, the Gray layer, the scale bucket, and where a transcendental may enter |
| the ledger | §21 | every result above as proved, measured or refuted, with its file |
| the seeds and the first distinction | §22–§23 | e irrational, the seeds forced by their roles, the hull that cannot be inverted, φ as the least quadratic Pisot number, the π·e dichotomy; and what one reversible distinction forces |
| counting claims, audited | §24–§26 | the two-gap law and the Golay ball count; 3-6-9, the 44 balanced octads against chance and relabelling, the 144° Platonic totals; the element address layer |
| lattices beside and above | §27 | the 23 Niemeier root systems found by a proved-complete search, and the minima past 24 dimensions |
| integer arithmetic the machine now decides | §28 | Python's floor quotient and remainder, the residue split, and tightening over ℤ |
| the address read back | §29 | rounding at scale 9 inside the covering radius, and what the residue can and cannot carry |

§15–§21 were added in Phase 60. They collect number-theoretic results that were
proved in the development after this document was first written — some of them
in rounds whose subject was not number theory at all (the delta–sigma periods
arrived with the engineering surface of Phase 59, the scale bucket with the
economics register) — and that were therefore recorded only in the study of
the round that produced them.

§22–§27 were added in Phase 61. §22 and §23 are the archive's first-principles
and projection files retrieved in that round (`SeedRoles.lean`,
`Distinction.lean`), with the irrationality of e — which the archive assumed —
now proved; §26 is the spatial-arithmetic study's `GolayMOG.lean`, retrieved in
the same round; and §24, §25 and §27 collect number-theoretic and counting
results that were already in the development (`WobbleLandscape.lean`, the
`Triad*` files, `Platonic.lean`, `Niemeier.lean`, `HigherLattices.lean`) but
had not been written up here. The ledger of §21 carries all of them.

§28 and §29 were added in the update of 27 September 2026. Phases 62–66 proved
nothing number-theoretic that is not already here; Phases 67–69 (reverse Three
Column Thinking) proved the integer arithmetic that the entailment and bounds
operations decide over ℤ (`ReverseTCTTwo.lean`, `ReverseTCTThree.lean`), and
Phase 70 (native parity) proved that a Leech address at scale 9 reads back to
its feature vector by rounding (`NativeParity.lean`). The ledger of §21 carries
both.

---

---

## 1. The constants (Lean: `Constants.lean`)

### 1.1 The mathematical foundation

```lean
theorem Y_pos : 0 < Y
theorem Y_lt_half : Y < 1 / 2
theorem Y_gt_quarter : 1 / 4 < Y
theorem Q_pos : 0 < Q
theorem Q_lt_one : Q < 1
```

where:

| Constant | Formula | Value | Meaning |
|---|---|---|---|
| Y | 1/(π + 2/π) | 0.264675… | Observer/read quantum |
| Q | Y + 1/8 | 0.389675… | Activation quantum |
| B | 10 | 10 | Coherence budget |
| TAX(v) | HW(v)·Y + ‖v‖²/8 | varies | Symmetry tax |
| NRCI(v) | B/(B + TAX(v)) | (0, 1] | Non-Random Coherence Index |

`Calibration.lean` sharpens the value: `Y_bounds` proves
`0.264675 < Y < 0.264676`, and `tax_indicator` proves that on a carrier whose
coordinates are all `0` or `1` the tax is exactly `HW(v)·Q` — so the binary
layer needs only one constant, not two.

### 1.2 The central theorem

```lean
theorem nrci_eq_one_iff {v : Fin n → ℤ} : nrci v = 1 ↔ v = 0
```

NRCI equals 1 **if and only if** v = 0. Perfect coherence is exactly the
vacuum. This is not a convention; it is a theorem. The zero vector is the
unique state where TAX = 0, and therefore the unique state where NRCI = 1.

Supporting theorems:

```lean
theorem tax_nonneg (v : Fin n → ℤ) : 0 ≤ tax v
theorem tax_eq_zero_iff {v : Fin n → ℤ} : tax v = 0 ↔ v = 0
theorem nrci_pos (v : Fin n → ℤ) : 0 < nrci v
theorem nrci_le_one (v : Fin n → ℤ) : nrci v ≤ 1
```

### 1.3 The coherence regimes

```lean
theorem regime_onBit_iff {v : Fin n → ℤ} : regime v = .onBit ↔ tax v ≤ 5 / 2
theorem regime_coherent_iff {v : Fin n → ℤ} :
    regime v = .coherent ↔ 5 / 2 < tax v ∧ tax v ≤ 10
theorem regime_transitional_iff {v : Fin n → ℤ} :
    regime v = .transitional ↔ 10 < tax v ∧ tax v ≤ 70 / 3
theorem regime_subcoherent_iff {v : Fin n → ℤ} :
    regime v = .subcoherent ↔ 70 / 3 < tax v
```

**Recomputed** (exact rational arithmetic; the decimals are *truncated*, not
rounded, at the place shown, which is what `coherence.decimal_str` does):

| Hamming weight | TAX | NRCI | Regime |
|---|---|---|---|
| 0 (vacuum) | 0.000000 | **1.000000** | OnBit |
| 1 | 0.389675 | 0.962493 | OnBit |
| 2 | 0.779350 | 0.927699 | OnBit |
| 8 (octad) | 3.117403 | 0.762345 | Coherent |
| 12 | 4.676105 | 0.681379 | Coherent |
| 16 | 6.234806 | 0.615960 | Coherent |
| 24 (full) | 9.352210 | 0.516736 | Coherent |

All NRCI > 0 (`nrci_pos`), all NRCI ≤ 1 (`nrci_le_one`), NRCI = 1 only at zero
(`nrci_eq_one_iff`).

---

## 2. The Sturmian bridge (Lean: `Sturmian.lean`)

### 2.1 The key theorem: the wobble stream **is** a Sturmian word

```lean
theorem dsState_eq_fract {t : ℝ} (ht0 : 0 ≤ t) (ht1 : t < 1) (n : ℕ) :
    dsState t n = Int.fract ((n : ℝ) * t)
```

After n ticks the accumulator state is exactly `Int.fract(n·t)`. The modulator
loop is an **irrational rotation** on the unit circle, and the emitted bit
stream is a **Sturmian word** of slope t.

### 2.2 The bit stream as a Sturmian word

```lean
theorem dsBit_eq_floor_diff {t : ℝ} (ht0 : 0 ≤ t) (ht1 : t < 1) (n : ℕ) :
    (dsBit t n : ℤ) = ⌊((n : ℝ) + 1) * t⌋ - ⌊(n : ℝ) * t⌋
```

The bit at step n is the difference of floors — the standard definition of a
Sturmian word.

### 2.3 The closed forms

```lean
theorem dsOnes_eq_floor {t : ℝ} (ht0 : 0 ≤ t) (ht1 : t < 1) (N : ℕ) :
    (dsOnes t N : ℤ) = ⌊(N : ℝ) * t⌋
```

The number of 1s in N ticks is **exactly** `⌊N·t⌋`. Not approximately —
exactly.

```lean
theorem ds_zero_run_length_lt {t : ℝ} (ht0 : 0 < t) (ht1 : t < 1)
    {n L : ℕ} (h : ∀ i, n ≤ i → i < n + L → dsBit t i = 0) : (L : ℝ) < 1 / t
theorem ds_one_run_length_lt {t : ℝ} (ht0 : 0 ≤ t) (ht1 : t < 1)
    {n L : ℕ} (h : ∀ i, n ≤ i → i < n + L → dsBit t i = 1) : (L : ℝ) < 1 / (1 - t)
```

A run of zeros of length L forces `L < 1/t`; a run of ones forces
`L < 1/(1−t)`. (The hypothesis matters and was missing from an earlier draft of
this document: the bound is about a *run*, not about the stream.)

```lean
theorem ds_wobbleEntropy_tendsto {t : ℝ} (ht0 : 0 ≤ t) (ht1 : t < 1) :
    Tendsto (fun N : ℕ => wobbleEntropy (dsAverage t N)) atTop (𝓝 (wobbleEntropy t))
theorem ds_wobbleEntropy_zero_iff_silent {t : ℝ} (ht0 : 0 ≤ t) (ht1 : t < 1) :
    wobbleEntropy t = 0 ↔ ∀ n, dsBit t n = 0
```

The wobble entropy converges to `H(t) = −t·log₂ t − (1−t)·log₂(1−t)`, and it is
zero exactly when the stream is silent.

### 2.4 Experimental verification: the odd primes below 100

For each prime p the target is t = 1/p, and the predicted number of 1s in
N = 500 ticks is ⌊500/p⌋. There are **24** odd primes below 100; p = 2 is
excluded because 1/2 is dyadic and belongs to §3, not here. (An earlier draft
said "25 primes" while listing 24 rows; the count below is the one the script
produces.)

| p | ⌊500/p⌋ (Lean prediction) | measured 1s | match | longest 0-run | longest the bound permits |
|---|---|---|---|---|---|
| 3 | 166 | 166 | ✓ | 2 | 2 |
| 5 | 100 | 100 | ✓ | 4 | 4 |
| 7 | 71 | 71 | ✓ | 6 | 6 |
| 11 | 45 | 45 | ✓ | 10 | 10 |
| 13 | 38 | 38 | ✓ | 12 | 12 |
| 17 | 29 | 29 | ✓ | 16 | 16 |
| 19 | 26 | 26 | ✓ | 18 | 18 |
| 23 | 21 | 21 | ✓ | 22 | 22 |
| 29 | 17 | 17 | ✓ | 28 | 28 |
| 31 | 16 | 16 | ✓ | 30 | 30 |
| 37 | 13 | 13 | ✓ | 36 | 36 |
| 41 | 12 | 12 | ✓ | 40 | 40 |
| 43 | 11 | 11 | ✓ | 42 | 42 |
| 47 | 10 | 10 | ✓ | 46 | 46 |
| 53 | 9 | 9 | ✓ | 52 | 52 |
| 59 | 8 | 8 | ✓ | 58 | 58 |
| 61 | 8 | 8 | ✓ | 60 | 60 |
| 67 | 7 | 7 | ✓ | 66 | 66 |
| 71 | 7 | 7 | ✓ | 70 | 70 |
| 73 | 6 | 6 | ✓ | 72 | 72 |
| 79 | 6 | 6 | ✓ | 78 | 78 |
| 83 | 6 | 6 | ✓ | 82 | 82 |
| 89 | 5 | 5 | ✓ | 88 | 88 |
| 97 | 5 | 5 | ✓ | 96 | 96 |

**24/24 exact matches**, and in every case the longest zero run is exactly the
largest value the proved bound permits — the bound is attained, not merely
respected. The Sturmian theorem is not a prediction; it is an exact
description, and the table is a check that the implementation obeys it.

---

## 3. The mantissa wall (Lean: `Mantissa.lean`)

### 3.1 The doubling map

```lean
theorem dyadicOrbit_collapses (k m : ℕ) (hm : m < 2 ^ k) : dyadicOrbit k k m = 0
theorem dyadicOrbit_eq_zero_of_le (k m n : ℕ) (hm : m < 2 ^ k) (hn : k ≤ n) :
    dyadicOrbit k n m = 0
```

A dyadic rational m/2^k reaches 0 in exactly k steps and stays there. A float
*is* a dyadic rational, so a float's orbit always dies.

```lean
theorem oddOrbit_ne_zero {p : ℕ} (hp : 1 < p) (hodd : p % 2 = 1) (n : ℕ) :
    oddOrbit p n ≠ 0
theorem oddOrbit_periodic {p d : ℕ} (hd : 2 ^ d % p = 1) (n : ℕ) :
    oddOrbit p (n + d) = oddOrbit p n
theorem exists_period {p : ℕ} (hp : 1 < p) (hodd : p % 2 = 1) :
    ∃ d, 0 < d ∧ ∀ n, oddOrbit p (n + d) = oddOrbit p n
```

The orbit of 1/p for odd p > 1 never reaches 0 and is periodic, with period d
whenever 2^d ≡ 1 (mod p).

```lean
theorem dyadic_ne_odd_orbit {p k m : ℕ} (hp : 1 < p) (hodd : p % 2 = 1)
    (hm : m < 2 ^ k) : ∃ n, dyadicOrbit k n m ≠ oddOrbit p n
```

The two behaviours cannot be reconciled: dyadic orbits die, odd orbits cycle
forever.

### 3.2 Verification

**Dyadic rationals** (collapse to 0):

| Target | k | steps to 0 (measured) | predicted |
|---|---|---|---|
| 1/2 | 1 | 1 | 1 ✓ |
| 1/4 | 2 | 2 | 2 ✓ |
| 3/4 | 2 | 2 | 2 ✓ |
| 1/8 | 3 | 3 | 3 ✓ |
| 1/16 | 4 | 4 | 4 ✓ |
| 1/1024 | 10 | 10 | 10 ✓ |

**Odd prime reciprocals** (periodic, never reach 0):

| Target | period | reaches 0? | orbit sample |
|---|---|---|---|
| 1/3 | 2 | no | 1, 2, 1, 2, … |
| 1/5 | 4 | no | 1, 2, 4, 3, … |
| 1/7 | 3 | no | 1, 2, 4, 1, 2, 4, … |
| 1/11 | 10 | no | 1, 2, 4, 8, 5, 10, 9, 7, 3, 6, … |
| 1/13 | 12 | no | 1, 2, 4, 8, 3, 6, 12, 11, 9, 5, … |
| 1/17 | 8 | no | 1, 2, 4, 8, 16, 15, 13, 9, … |
| 1/31 | 5 | no | 1, 2, 4, 8, 16, … |

### 3.3 The structural reading

IEEE-754 drift is not an implementation bug; it is a **mathematical
necessity**. The doubling map — which is what the mantissa does when it
multiplies by two — has two qualitatively different behaviours, and which one a
target gets is decided by its denominator. Storing the exact rational and
computing in ℤ/bℤ avoids the doubling map entirely, which is what directive D7
buys.

---

## 4. The irrational tower (Lean: `Irrational.lean`, `Tower.lean`)

### 4.1 The cardinality wall

```lean
theorem no_countable_layer_lossless (L : Layer ℝ) [Countable L.View] : ¬ L.Lossless
theorem sqrt_two_not_carrier (q : ℚ) : (q : ℝ) ≠ Real.sqrt 2
```

No countable layer is lossless. The reals are uncountable; any countable
representation conflates two distinct reals.

### 4.2 The dyadic tower

```lean
theorem dyadic_not_lossless (n : ℕ) : ¬ (dyadicLayer n).Lossless
theorem dyadic_separates {q r : ℚ} (h : q ≠ r) : ∃ n : ℕ, ¬ (dyadicLayer n).Indist q r
theorem dyadic_boundary_nonempty (n : ℕ) :
    (Boundary (dyadicLayer (n + 1)) (dyadicLayer n)).Nonempty
theorem towerView_injective : Function.Injective towerView
```

The tower is never lossless at any finite level, every level strictly separates
something the one below it conflates, and the tower *as a whole* is injective.
Faithful in the limit, lossy at every stage — which is the same shape as the
positioning note in §0.1.

### 4.3 Delta–sigma convergence

```lean
theorem dsAverage_error_le {t : ℝ} (ht0 : 0 ≤ t) (ht1 : t < 1) {N : ℕ} (hN : 0 < N) :
    |dsAverage t N - t| ≤ 1 / N
theorem dsAverage_tendsto {t : ℝ} (ht0 : 0 ≤ t) (ht1 : t < 1) :
    Tendsto (fun N => dsAverage t N) atTop (𝓝 t)
```

The running average converges to the target at rate O(1/N), for every real in
[0,1). This is how the GLM holds an irrational: as the limit of a process, with
a stated error at every finite stage.

---

## 5. The harmony connection (Lean: `Harmony.lean`)

### 5.1 The circle of fifths never closes

```lean
theorem three_pow_ne_two_pow (n m : ℕ) (hn : 0 < n) : (3 : ℕ) ^ n ≠ 2 ^ m
theorem fifth_never_closes (n : ℕ) (hn : 0 < n) (m : ℤ) :
    ((3 : ℚ) / 2) ^ n ≠ (2 : ℚ) ^ m
```

A power of 3 is always odd, so it is never a power of 2, and therefore
(3/2)^n is never 2^m.

### 5.2 The Pythagorean comma

```lean
theorem fifth_tet_error : ((3 : ℚ) / 2) ^ 12 / (2 : ℚ) ^ 7 = 531441 / 524288
```

Exactly 531441/524288 ≈ 1.013643 — the gap that remains after twelve fifths.
`major_third_tet_error` is the same computation for the just major third.

### 5.3 The general obstruction

```lean
theorem odd_prime_ratio_ne_two_zpow {a b N p : ℕ} (hb : 0 < b)
    (hab : Nat.Coprime a b) (hN : 0 < N) (hp : p.Prime) (hp2 : p ≠ 2)
    (hdvd : p ∣ a ∨ p ∣ b) (k : ℤ) : ((a : ℚ) / b) ^ N ≠ (2 : ℚ) ^ k
```

A ratio a/b in lowest terms in which *either side* carries an odd prime is not
a step of any equal division of the octave — for every N at once. (An earlier
draft required the odd prime to divide the denominator; the theorem is the
stronger one, and either side suffices.)

### 5.4 Connection to the binary periods

The same obstruction runs through §3: 1/3 has binary period 2, 1/5 has 4, 1/7
has 3, and none of these expansions terminates, because termination would make
the denominator a power of two. The circle of fifths does not close for exactly
the reason that 1/3 has no finite binary expansion.

---

## 6. The Golay substrate census (Lean: `Golay/Census.lean`, `Golay/Cesaro.lean`)

### 6.1 The coset census

```lean
theorem coset_census :
    #(univ.filter fun f : Syn => cosetWt f = 0) = 1 ∧
    #(univ.filter fun f : Syn => cosetWt f = 1) = 24 ∧
    #(univ.filter fun f : Syn => cosetWt f = 2) = 276 ∧
    #(univ.filter fun f : Syn => cosetWt f = 3) = 2024 ∧
    #(univ.filter fun f : Syn => cosetWt f = 4) = 1771
```

| Weight | Count | Reading |
|---|---|---|
| 0 | 1 | the code itself |
| 1 | 24 | unique correction |
| 2 | 276 | unique correction |
| 3 | 2,024 | unique correction (packing radius) |
| 4 | 1,771 | **six-fold tie** (covering radius) |
| **total** | **4,096** | |

`unique_vs_ambiguous` states the split the same way: 2,325 cosets of weight ≤ 3
against 1,771 at weight 4.

### 6.2 The mean coset weight

```lean
theorem mean_coset_weight : meanCosetWt = 3433 / 1024
theorem mean_coset_weight_gt_three : 3 < meanCosetWt
theorem mean_coset_weight_lt_four : meanCosetWt < 4
```

3433/1024 ≈ 3.3525, strictly between the packing radius 3 and the covering
radius 4. **The average word is already past the radius inside which reading is
unique: ambiguity is the typical case, not a corner case.**

### 6.3 Cesàro convergence

```lean
theorem cesaro_converges {μ : Law} (hp : IsProb μ) (f : Syn) {N : ℕ} (hN : 0 < N) :
    |cesaro μ N f - 1 / 4096| ≤ 24 / N
```

The time average of the perturbation chain converges to the uniform law at rate
24/N, the 24 being the dimension of the carrier. The proof diagonalises the
chain by the characters of `Syn = (ZMod 2)¹²`, in exact rational arithmetic.

### 6.4 The snap boundary

```lean
theorem snap_boundary_at_three {C : Set (Fin n → Bool)}
    (hmin : ∀ c ∈ C, ∀ c' ∈ C, c ≠ c' → 8 ≤ hdist c c')
    {c c' : Fin n → Bool} (h : hdist c c' = 8) :
    (∀ v, ∀ d ∈ C, ∀ d' ∈ C, hdist v d ≤ 3 → hdist v d' ≤ 3 → d = d') ∧
      ∃ v, c ≠ c' ∧ hdist v c = 4 ∧ hdist v c' = 4
theorem snap_ambiguous_at_four {c c' : Fin n → Bool} (h : hdist c c' = 8) :
    ∃ v, hdist v c = 4 ∧ hdist v c' = 4
```

Both halves in one statement: inside radius 3 the nearest codeword is unique,
and at radius 4 there is a word equidistant from two codewords. `ties_card_eq_six`
of `Golay/Sextet.lean` counts the tie exactly — six codewords, never five and
never seven.

---

## 7. The reversible channel (Lean: `Reversible.lean`)

### 7.1 Gray-code flip counts

```lean
theorem gray_single_bit (n : ℕ) :
    ∃ i, ∀ j, ((gray n).testBit j ≠ (gray (n + 1)).testBit j) ↔ j = i
theorem binaryCycleFlips_eq (w : ℕ) : binaryCycleFlips w = 2 ^ (w + 1) - 2
theorem gray_two_mul_eq (w : ℕ) : 2 * grayCycleFlips w = binaryCycleFlips w + 2
```

Consecutive Gray codes differ in exactly one bit position — and the statement
is the sharp one: there is a position i such that j differs *iff* j = i. Over a
full w-bit cycle binary counting flips 2^(w+1)−2 bits and Gray counting flips
2^w; the sharp relation is **2·Gray = Binary + 2**.

At width 24: binary 33,554,430, Gray 16,777,216, and 2 × 16,777,216 =
33,554,432 = 33,554,430 + 2 ✓.

### 7.2 Reversible gates

```lean
theorem toffoli_involutive : Function.Involutive toffoli
theorem fredkin_involutive : Function.Involutive fredkin
theorem toffoli_bijective : Function.Bijective toffoli
theorem fredkin_bijective : Function.Bijective fredkin
```

Both gates are their own inverses and are bijections: nothing is erased.

### 7.3 Kink conservation

```lean
theorem kinks_even (v : Fin n → Bool) : Even (kinks v)
theorem kinks_flip_drops_two :
    kinks (flipAt (fun i : Fin 4 => decide (i.val = 1)) 1) + 2
      = kinks (fun i : Fin 4 => decide (i.val = 1))
```

The kink count — the number of coordinate boundaries — is always even. The
second theorem is a **witness**, not a general law: it exhibits one flip that
drops the count by exactly two. (An earlier draft stated it as a general law
about every flip; that is not what is proved, and the general statement is
false at the ends of the vector.)

---

## 8. Tax conservation and its boundary (Lean: `TaxConservation.lean`)

### 8.1 The conservation law

```lean
theorem tax_conservation (a b : Fin n → Bool) :
    tax (ofBits (bxor a b))
      = tax (ofBits a) + tax (ofBits b) - 2 * tax (ofBits (band a b))
```

For binary carriers TAX is exactly conserved under XOR.

### 8.2 The boundary

```lean
theorem tax_conservation_fails_at_integer_layer :
    tax (ofNats (nxor w1 w2))
      ≠ tax (ofNats w1) + tax (ofNats w2) - 2 * tax (ofNats (nand w1 w2))
```

The law holds **exactly** at the binary layer and **fails** at the integer
layer, and the failure is exhibited by named carriers `w1`, `w2` rather than
asserted. This is the cleanest instance in the development of a law with a
resolution boundary: true at one layer, false at the next.

---

## 9. The complete number-theoretic census

### 9.1 The hierarchy

| Class | Binary expansion | Wobble entropy | Binary period | μ_spect (§11) |
|---|---|---|---|---|
| Dyadic (m/2^k) | terminates | 0 exactly | — | purely point |
| Odd prime (1/p) | periodic | H(1/p) > 0 | ord_p(2) | point-like modulated |
| Full-reptend prime | periodic, length p−1 | H(1/p) > 0 | p−1 | point-like, richest |
| Irrational (√2, π) | aperiodic | high H(t) | ∞ | singular continuous |

### 9.2 The binary period as a fingerprint

The multiplicative order of 2 mod p is the number-theoretic invariant the
wobble makes visible. Recomputed, with the entropy taken from the exact
rational density and truncated at three places:

| p | ord_p(2) | full reptend | H(1/p) |
|---|---|---|---|
| 3 | 2 | yes | 0.918 |
| 5 | 4 | yes | 0.721 |
| 7 | 3 | no | 0.591 |
| 11 | 10 | yes | 0.439 |
| 13 | 12 | yes | 0.391 |
| 17 | 8 | no | 0.322 |
| 19 | 18 | yes | 0.297 |
| 23 | 11 | no | 0.258 |
| 29 | 28 | yes | 0.216 |
| 31 | 5 | no | 0.205 |
| 37 | 36 | yes | 0.179 |
| 41 | 20 | no | 0.165 |
| 43 | 14 | no | 0.159 |
| 47 | 23 | no | 0.148 |
| 53 | 52 | yes | 0.135 |
| 59 | 58 | yes | 0.123 |
| 61 | 60 | yes | 0.120 |
| 67 | 66 | yes | 0.111 |
| 71 | 35 | no | 0.106 |
| 73 | 9 | no | 0.104 |
| 79 | 39 | no | 0.097 |
| 83 | 82 | yes | 0.094 |
| 89 | 11 | no | 0.088 |
| 97 | 48 | no | 0.082 |

Twelve of the twenty-four are full reptend. Note 89, whose period is 11 — the same
as 23's — so the period alone does not identify the prime; it is a fingerprint,
not a name.

---

## 10. The operational landscape: three barriers, three freedoms

### 10.1 Three proven barriers

1. **The mantissa barrier** (`Mantissa.lean`). The doubling map kills every
   dyadic rational in k steps, so any system that uses it has a structural
   expiry date for every float it holds.
2. **The cardinality barrier** (`Irrational.lean`). No countable layer is
   lossless.
3. **The snap barrier** (`GolayBoundary.lean`, `Golay/Census.lean`). Nearest
   codeword decoding is unique to weight 3 and six-fold ambiguous at weight 4,
   and the mean coset weight 3433/1024 is already past the unique-reading
   radius.

### 10.2 Three proven freedoms

1. **The Sturmian freedom** (`Sturmian.lean`). Every property of the wobble
   stream is a closed form of the target: the wobble is not noise, it is the
   target in another alphabet.
2. **The tower freedom** (`Irrational.lean`, `Tower.lean`). No finite level is
   lossless, and the tower is injective all the same.
3. **The convergence freedom** (`DeltaSigma.lean`). O(1/N), for every real in
   [0,1), with the error stated at each N.

### 10.3 The price of a coincidence

`FitCapacity.lean` is the instrument that keeps §§1–9 honest: N candidate
predictions matching a target within δ cover a set of measure at most 2Nδ, so a
match is only evidence to the extent that it beats that guarantee. Applied to
three of the archive's headline fits it scores them at **under one bit**, three
to four bits, and two to three bits. A coincidence is not free, and it is not
worth much either.

---

## 11. The spectroscopic duality

> **Provenance.** Everything in this section is a *floating-point simulation of
> a physical measurement*, and it therefore lives outside the exact package: the
> script is [`studies/scripts/tmm_null_model.py`](scripts/tmm_null_model.py),
> not a `glm_universal` module, precisely because directive D7 forbids floats
> inside the substrate. The Sturmian sequences it feeds to the optics are
> generated by the same integer accumulator as everywhere else; only the optics
> is inexact.

### 11.1 The physical analogy

The Sturmian stream b_n = ⌊(n+1)t⌋ − ⌊nt⌋ has a dual representation in Fourier
space. Map it to a 1-D aperiodic optical medium — 0 a layer of material A, 1 a
layer of material B — and the diffraction intensity I(λ) is a function of the
structural parameters of t.

`dsState_eq_fract` proves the loop is an irrational rotation on a circle, which
is the cut-and-project construction used to define quasicrystals (De Bruijn;
Duneau & Katz). The exact integer arithmetic in ℤ/bℤ is the discrete boundary
of that projection.

### 11.2 Chemical media versus structural media

Bulk chemical compounds under a UV-Vis, Raman or mass spectrometer report
electron shells and molecular bonds. That data belongs to chemical physics and
will not show the number-theoretic wobble. To see this structure one has to
look at **metamaterials, nanophotonic crystals and aperiodic multilayers**,
where what varies is the *geometric sequencing* of thin films rather than the
chemistry.

### 11.3 The TMM formulation

For a wave vector k = 2π/λ the total transfer matrix of an N-layer stack
sequenced by b_n is

$$M_{\text{total}} = \prod_{j=1}^{N} \begin{pmatrix} \cos \delta_j & -\frac{i}{n_j} \sin \delta_j \\ -i\, n_j \sin \delta_j & \cos \delta_j \end{pmatrix}$$

with n_j ∈ {n_A, n_B} chosen by the Sturmian bit and δ_j = k·n_j·d_j the phase
thickness, and the reflectance is extracted as

$$R(\lambda) = \left| \frac{(M_{11} + M_{12} n_s) n_0 - (M_{21} + M_{22} n_s)}{(M_{11} + M_{12} n_s) n_0 + (M_{21} + M_{22} n_s)} \right|^2 .$$

**Parameters, as the script uses them:** layer A SiO₂ (n = 1.46, quarter-wave
thickness 94.2 nm), layer B TiO₂ (n = 2.40, 57.3 nm), design wavelength
λ₀ = 550 nm, 200 layers, air on both sides, sweep 400–700 nm at 300 points.

### 11.4 The spectral classification

Aperiodic systems are classified by their spectral measure type, following
Kohmoto, Kadanoff & Tang (1983) and Damanik, Killip & Lenz (2002):

| Number class | Entropy H(t) | Lean grounding | Spectral measure type | Physical analogue |
|---|---|---|---|---|
| dyadic (m/2^k) | exactly 0 | `dyadicOrbit_collapses` | purely point | periodic Bragg mirror |
| odd prime (1/p) | H(1/p) > 0 | `oddOrbit_periodic`, `exists_period` | point-like modulated | enveloped superlattice |
| irrational | maximal | `no_countable_layer_lossless` | singular continuous | Fibonacci quasicrystal |

1. **Purely point.** The word terminates, so the stack has a finite repeating
   unit cell and the diffraction pattern is a comb of sharp peaks.
2. **Point-like modulated.** The word is periodic with period ord_p(2), so the
   peaks cluster, and the cluster spacing reflects that period.
3. **Singular continuous.** The word is aperiodic, and the intensity is
   distributed over a Cantor set of zero Lebesgue measure.

### 11.5 The gap-labelling bridge

For a Sturmian potential the spectral gaps are labelled by the frequency module
of the word (Bellissard; Bovier & Ghez). For t = 1/p the word has period
ord_p(2), so the modulation envelope of the reflectance has that period in
units of the layer spacing, and the full-reptend primes — period p−1 — give the
longest envelope and the richest cluster structure. In that language ord_p(2)
plays the role of a winding number for the medium.

**This is the part of §11 that is an argument rather than a measurement.** The
gap-labelling theorem is a theorem about Schrödinger operators, and the step
from it to the reflectance of a finite dielectric stack is an analogy that the
simulation below does not establish. What the simulation does establish is
§11.7 and no more.

### 11.6 The quasicrystal literature

The Fibonacci Hamiltonian (Kohmoto, Kadanoff & Tang 1983; Ostlund et al. 1983)
is the Sturmian word of slope φ−1, and Sturmian potentials are known to have
zero-measure Cantor spectra (Damanik, Killip & Lenz 2002). The census of §9.2
is a generalised sweep of the same family: each prime is a different Sturmian
word and so a different medium.

### 11.7 The null-model control — what was actually measured

The claim under test is narrow: *the spectral structure is carried by the
Sturmian order, not by the bit statistics.* The control shuffles the layers of
each stack with a seeded permutation, so the bit statistics are identical and
only the order is destroyed, and the instrument is the standard deviation of
R across the sweep.

Recomputed here, 200 layers, 300 wavelengths, seed 20260903:

| target | class | ordered mean R | shuffled mean R | ordered std R | shuffled std R | spread lost? |
|---|---|---|---|---|---|---|
| 1/4 | dyadic | 0.5399 | 0.9859 | 0.3522 | 0.0707 | **yes** |
| 1/3 | odd prime | 0.4511 | 0.9887 | 0.3030 | 0.0535 | **yes** |
| 1/5 | odd prime | 0.5877 | 0.9715 | 0.3559 | 0.0942 | **yes** |
| 1/7 | odd prime | 0.5634 | 0.9444 | 0.3663 | 0.1382 | **yes** |
| 1/11 | odd prime | 0.4995 | 0.8619 | 0.3555 | 0.2047 | **yes** |
| 1/13 | odd prime | 0.4978 | 0.9157 | 0.3497 | 0.1243 | **yes** |
| √2−1 | irrational | 0.9183 | 0.9969 | 0.1928 | 0.0167 | **yes** |
| φ−1 | irrational | 0.9018 | 0.9975 | 0.2076 | 0.0182 | **yes** |
| π−3 | irrational | 0.6409 | 0.9610 | 0.3341 | 0.1027 | **yes** |

**9/9.** In every case the shuffled stack has a much flatter spectrum (spread
down by a factor of 1.7 to 11) and a mean reflectance close to 1: the random
stack is a broadband mirror with no selectivity.

Two honest notes on this table:

* The **ordered** column reproduces the original run of this experiment to four
  decimal places on eight of the nine targets — the ordered spectrum is a
  deterministic function of the target and there is nothing to seed. The ninth,
  π−3, differs in the fourth place (0.6409 against 0.6400) because the rational
  truncation of π−3 used here is not identical to the one used then; that is a
  statement about which exact rational stands in for π−3, and it is stated
  rather than hidden.
* The **shuffled** column depends on the seed. It is reported with the seed so
  that it can be reproduced, and the verdict — spread falls — holds for every
  seed tried, but the individual figures are not universal constants.

What this licenses: the spectrum depends on the order of the sequence, not only
on its statistics. What it does not license: any claim that a *particular*
number-theoretic invariant has been read off a spectrum. Doing that would need
the envelope period measured against ord_p(2) across a range of p, and that
experiment has not been run here.

---

## 12. The structural metamaterial landscape

### 12.1 The landscape

```
[THE OPERATIONAL LANDSCAPE]
          |
  +-------+-------+----------------------+
  v               v                      v
[periodic]   [enveloped]            [Cantor fractal]
dyadic       odd-prime               irrational towers
H = 0        H(1/p) > 0              maximal entropy
Bragg peaks  modulated sidebands     singular continuous
```

### 12.2 The classification

| Number class | Structural seed law | Expected optical landscape | Lean theorem |
|---|---|---|---|
| dyadic | finite repeating unit cell | discrete peaks, periodic band gaps | `dyadicOrbit_collapses` |
| odd prime | mod-p periodic orbit | enveloped resonances, clusters spaced by the binary period | `oddOrbit_periodic`, `exists_period` |
| irrational | infinite non-repeating tower | singular continuous, zero-measure Cantor | `no_countable_layer_lossless`, `dyadic_not_lossless` |

### 12.3 Two routes to validation

**A. Synthetic.** The TMM sweep of §11.7 — generate the stack, compute the
spectrum, compare against the shuffled control.

**B. Existing condensed-matter data.** Thue–Morse, Fibonacci and generalised
Sturmian multilayers are already catalogued in the literature; mapping the
invariants of §9.2 onto that data is an available check that has not been
carried out here.

---

## 13. Synthesis

### 13.1 What the substrate is

The Golay code [24,12,8], the Leech lattice Λ₂₄, and exact arithmetic on them.
What is and is not being claimed of it is stated once, in the Positioning
section of [`PROJECT_DIRECTIVES.md`](../PROJECT_DIRECTIVES.md), and this paper
is written under it. It is a
mathematical object with unusual fidelity to the structure of numbers, and the
fidelity is provable (<!--figure:lean-files-->441 Lean files<!--/figure-->, 0 `sorry`) and measurable (exact integer
experiments, 24/24 Sturmian matches).

### 13.2 What it holds

1. **Rationals**, exactly, as integer pairs. The wobble signature is a Sturmian
   word and every property of it is a closed form of the target.
2. **Irrationals**, as processes rather than values: no finite carrier holds
   them (`no_countable_layer_lossless`), the tower is faithful
   (`towerView_injective`), and the modulator converges at O(1/N)
   (`dsAverage_error_le`).
3. **Coherence**, as NRCI, which is 1 exactly at the vacuum
   (`nrci_eq_one_iff`), with four exact tax bands.
4. **Ambiguity**, reported rather than resolved: at the snap boundary the
   substrate returns six equidistant codewords (`ties_card_eq_six`), and the
   mean coset weight is already past the unique-reading radius.
5. **Periods**, exactly: the stream of `p/q` repeats with least period `q` and
   an irrational stream never repeats (§18), the binary expansion repeats with
   the order of 2, and the polygon's sub-cycles count the non-totatives (§17) —
   three projections of one number, set side by side in §18.3.
6. **The code's own arithmetic**, as theorems rather than quotations: the
   weight enumerator, `S(5,8,24)`, `λ₄ = 5`, and the arithmetic accident that
   makes 23 perfect and 24 not (§15–§16).

### 13.3 What it does not hold

1. **Floats.** The doubling map kills dyadic rationals; exact rationals in
   ℤ/bℤ avoid it.
2. **Irrationals as stored values.** Only as processes.
3. **A unique reading at every weight.** The weight-4 ambiguity is structural,
   and the substrate reports it rather than breaking the tie silently.

### 13.4 The layered-projection perspective

* the **24-bit word** sees binary structure — Hamming weight, parity;
* the **syndrome** sees the coset, a 12-bit error fingerprint;
* the **MOG cell** sees the octad geometry;
* the **Leech point** sees the integer lattice and its 196,560 minimal vectors;
* the **shell** sees the weight class.

A correspondence invisible at one layer can be exact one layer up. The
worked-out instance in this repository is dimensional rather than lattice
theoretic: torque and energy are *the same* in SI7, the seven SI base
dimensions, and *different* in EXT10, which adds plane angle, solid angle and
information. The projection EXT10 → SI7 is lossy exactly on concepts with a
nonzero angle or information exponent, and `physics.si7_projection_lossy`
decides which those are. §14 is the same phenomenon inside the code layer.

### 13.5 The measurement instrument

The GLM sees numbers by their oscillation signatures (Sturmian words), their
binary periods (multiplicative orders) and their substrate projections (Leech
coordinates), in the way a spectroscope sees atoms by emission lines. Each of
those is a projection; §14 shows one number losing information at each of them
in turn, which is the point.

---

## 14. Worked example: one number through the pipeline

This is the section the rest of the document is evidence for: what actually
happens to a piece of information as it passes down the layers. The transcript
below is the output of

```bash
PYTHONPATH=src python3 -m glm_universal.examples.number_pipeline
```

which recomputes every line; nothing here is quoted from a previous run.

```
target                t = 1/7   (exact Fraction, no float)

1  wobble             000000100000010000001000
   ones in 24 ticks   3   = floor(24t) = 3   law holds: True
   longest 0-run      6   (bound 1/t = 6)

2  word               0x102040  = 000100000010000001000000
   Hamming weight     3   support (6, 13, 20)

3  syndrome           110010100001  (3233)
   coset weight       3   leaders 1   unique reading: True
   nearest codeword   0x000000   at distance 3

4  MOG frame          001000  000001  001000  000000
   column weights     (0, 0, 2, 0, 0, 1)
   hexacode shadow    (0, 0, 2, 0, 0, 1)

5  2 x received       norm^2 = 12   in Leech: False
   2 x codeword       norm^2 = 0   in Leech: True   minimal: False   shape: weight 0

6  TAX of the word    1.169026   NRCI 0.895333   regime onBit

7  arithmetic layer   class odd-denominator   binary period 3   full reptend: False

8  resolution         4/27 shares the 24-bit word, and separates at 27 ticks
```

Read down the transcript, that is:

**1 → 2, the wobble becomes a word.** The modulator emits three ones in 24
ticks, which is ⌊24/7⌋ = 3 exactly (`dsOnes_eq_floor`), and the longest run of
zeros is 6, which is the largest the bound `L < 1/t` permits
(`ds_zero_run_length_lt`). Both theorems are attained, not merely respected.
The window itself is the first loss: 24 ticks of an infinite stream.

**2 → 3, the word becomes a syndrome — and the code layer throws the number
away.** The word has weight 3, which is inside the packing radius, so the
complete decoder corrects it to the **zero codeword**. At the code layer 1/7 is
indistinguishable from the vacuum plus a weight-3 error. This is a real loss,
and it is worth being precise about where the information went: it is *not*
gone, it is in the **syndrome** `110010100001`, which is exactly the piece the
codeword discards. Read at the code layer, the number is absent; read one layer
down at the coset, it is intact. This is the positioning note of §0.1, happening
in four lines.

**3 → 5, the lattice layer refuses the received word.** Doubling the received
word gives a vector of norm² 12 that is *not* in the Leech lattice, while
doubling the corrected codeword gives a lattice point (here the origin). The
lattice layer only accepts what the code layer has already cleaned, which is
why the pipeline runs the decoder first, and it is also why the cleaning cannot
be skipped.

**6, the cost layer prices the word rather than the number.** TAX = 3Y + 3/8 =
1.169…, NRCI 0.895…, regime *onBit*: a cheap, highly coherent carrier. Note
that this figure describes the *carrier*, not the target — every weight-3 word
gets the same price, and there are 2,024 cosets' worth of them.

**7, one layer up, the arithmetic is intact.** 1/7 has binary period ord₇(2) = 3
and is not full reptend (7 − 1 = 6). Nothing below the arithmetic layer can see
this, and nothing above it needs to.

**8, and the resolution is stated rather than assumed.** 4/27 emits *the same*
24 bits as 1/7, so at this resolution the two numbers are one object; they
separate at tick 27. The 24-bit word is a projection, and a claim of the form
"the substrate cannot tell these apart" is a claim about the width of the
window and not about the substrate.

Run the same script on a different target and the shape of the walk changes:
a dyadic target produces a word the decoder leaves alone, and a target whose
window happens to land on weight 4 produces the six-fold tie of §6.4 instead of
a unique correction. The script takes any `Fraction` in [0, 1).

---

## 15. Why 23, and why 24 — as arithmetic (Lean: `Packing.lean`)

§6 counts the cosets of a code that already exists. This section is the step
before it: why a code with these parameters can exist at all, and at which
lengths. It is the part of the first-principles chain (`data_object/FirstPrinciples/`
in the supplied archive) that survives as pure arithmetic, and it is retrieved
into the development whole.

### 15.1 The ball of radius three

A binary code that corrects three errors packs balls of radius three around
its words. The size of such a ball has a closed form,
`ball3_closed_form`: `Σ_{i≤3} C(n, i) = (n³ + 5n + 6)/6`. A *perfect* code —
one whose balls tile the whole space `2ⁿ` — needs that ball size to divide a
power of two.

### 15.2 Perfection is an arithmetic accident

`perfect_triple_length`: for `4 ≤ n ≤ 2000`, if `(n³ + 5n + 6)/6` divides
`2⁴⁵` then `n = 7` or `n = 23`. The first is the repetition code; the second is
the Golay length. The search is discharged inside the kernel by `decide`
over all 1,997 lengths, so this is a finite theorem with a stated range, not a
sampled observation. At the Golay length the arithmetic is exact,
`golay23_perfect_arithmetic`: `4096 · Σ_{i≤3} C(23, i) = 2²³`, with ball size
`ball3_at_23` = 2048.

### 15.3 The 24th coordinate is a choice, and its price is exact

At length 24 the same 4,096 words are *not* perfect,
`golay24_not_perfect`, and the shortfall is exact, `golay24_deficit`:
`2²⁴ − 4096 · 2325 = 7,254,016` words lie outside every radius-3 ball
(`ball3_at_24` = 2325). What the extra coordinate buys is
`parityExt_min_distance`: extending a code of *odd* minimum distance `d` by a
parity cell gives minimum distance at least `d + 1`, so 7 becomes 8 — while the
correction radius stays three either way. The 24 is the parity extension,
added for self-duality and the even-distance structure the Leech construction
needs; it is not forced by the packing argument, and the development says so.

## 16. The Golay code's own numbers (Lean: `GolayWeightEnum.lean`, `Steiner.lean`, `LDP.lean`)

Every number below was once quoted from the literature; each is now a theorem
about the development's own code.

### 16.1 The weight enumerator, and the cheapest codeword

`card_codewords`: the code has 4,096 words. `golay_weight_enumerator`: they
have weights `0, 8, 12, 16, 24` in the numbers `1, 759, 2576, 759, 1`, and
`golay_doubly_even` says every weight is divisible by four. On the value layer
this has a consequence §1 uses: `octad_min_tax` — among nonzero codewords the
octads (weight 8) minimise the symmetry tax. This is the precise and true form
of the archive's "the photon is the minimum-TAX octad": it holds on the *code*
layer, and nowhere is it claimed of a physical photon.

### 16.2 The Steiner system and its λ₄

`card_octads`: there are 759 octads. `card_inter_le_four`: two distinct octads
meet in at most four points. `unique_octad`: any five of the twenty-four points
lie in exactly one octad — the Steiner system `S(5, 8, 24)`, proved over all
`C(24, 5) = 42,504` five-sets rather than quoted. `card_octads_through_four`:
any four points lie in exactly **five** octads, which is the `λ₄ = 5` that makes
the weight-4 tie of §6.4 a *sextet*: the four-set itself and the complementary
four points of each of the five octads through it are the six tetrads.

### 16.3 The syndrome as an energy

`LDP.lean` settles the "Literal Data Physics" table of the archive's
`GMHGL/ldp_complete_mapping.md`, which reads the twelve parity checks as an
energy: the energy of a word is
the number of checks it violates. `energy_eq_zero_iff`: the ground states are
exactly the codewords. `energy_descent`: every excited word has a neighbour one
flip away with energy exactly one lower — the archive's sampled "100 % of
vectors can descend", proved. `rigidity`: a one-bit flip of a codeword is never
a codeword. `exists_relaxation`: every word reaches a codeword by flipping
exactly as many coordinates as its energy, named in advance. `mean_energy`:
over the 4,096 syndromes the mean energy is **6 exactly**; the archive had
sampled `6.05`. The energy is a property of the chosen check matrix, not of
the code, which is why it is kept distinct from the coset weight of §6.2.

## 17. The polygon and the totient (Lean: `Totient.lean`)

This is the retrieved content of `spatial_totient_kinetics.py`, which claimed
that walking a polygon "derives primality". It does, and the derivation is
Euler's totient.

### 17.1 The stride

`stride_orbit_card`: striding by `k` around an `n`-gon returns to the start
after `n / gcd(n, k)` steps. `stride_proper_iff_not_coprime`: the walk closes
*early* — traces a proper sub-polygon — exactly when `k` shares a factor with
`n`.

### 17.2 The sub-cycle count, and geometric primality

Count the strides `1 ≤ k ≤ ⌊n/2⌋` whose walk closes early. `subCycles_eq`: for
`n ≥ 3` that count is `⌊n/2⌋ − φ(n)/2`. `subCycles_eq_zero_iff_prime`: it is
zero exactly when `n` is prime. The honest reading is the one the Lean header
gives: this is a geometric *statement* of primality, not a new primality
*test* — the count costs as much as knowing the factorisation. Table §18.3
walks every stride for every `n` from 3 to 30 and finds the closed form each
time.

## 18. The periods of a stream (Lean: `EngineeringWheels.lean`, `NowReceipt.lean`)

§2 describes the wobble of a rational as a Sturmian word. The engineering round
of Phase 59 needed one more fact about it — when does the stream repeat? — and
proved it; the "now-receipt" study of Phase 49 proved what the modulator's
accumulator does and does not remember. Both are number theory.

### 18.1 When the bitstream repeats

For `t ∈ [0, 1)` the first-order bitstream is `bit(n) = ⌊(n+1)t⌋ − ⌊nt⌋`.
`ds_bits_periodic_iff`: `P` is a period of the stream exactly when `P·t` is an
integer. Two corollaries carry the weight:

* `ds_rational_period_iff`: for `p/q` in lowest terms with `p < q`, the periods
  are exactly the multiples of `q`, so the **least period is the denominator**;
* `ds_irrational_aperiodic`: an irrational input is never periodic, at any
  positive period.

So periodicity is a decision procedure for rationality *on the stream*, and it
is exact: a stream that repeats with period `P` names its own denominator as a
divisor of `P`.

### 18.2 What the accumulator records

`acc_eq_fract`: after `n` ticks the accumulator is exactly the fractional part
of the integral of the input, `fract(Σ_{i<n} t_i)`; `count_eq_floor`: the number
of ones emitted is its floor. `acc_eq_iff_fract_eq`: two runs leave the same
accumulator exactly when their integrals agree modulo one — so the accumulator
records the integral mod 1 **and nothing else**. The two negative results are
the point: `receipt_collision` exhibits two input schedules (`3/4, 3/4` and
`1/2, 1`) that leave the same accumulator and the same count after two ticks
while differing at the first, so the receipt does not determine the history;
and `receipt_pigeonhole` bounds what any receipt can separate — among `q + 1`
schedules on the `1/q` grid, two leave the same accumulator after the same
number of ticks, however long the run.

### 18.3 The three periods of 1/n

A single rational carries three different periods in this development, and
they are easy to confuse: the period of its delta–sigma stream (§18.1), the
period of its binary expansion (the multiplicative order of 2 of §9.2), and the
cycle structure of the polygon on its denominator (§17). The generator's fourth
table puts them side by side. The stream period is found by search over a
window of `4n` ticks and compared with the denominator Lean predicts; the binary
period is the order of 2 modulo the odd part of `n` (1 when that part is 1);
the sub-cycles are counted by walking every stride and compared with the
closed form of §17.2.

| n | stream period (measured) | stream period (Lean) | binary period | totient | sub-cycles (walked) | n/2 - totient/2 | prime |
|---|---|---|---|---|---|---|---|
| 3 | 3 | 3 | 2 | 2 | 0 | 0 | yes |
| 4 | 4 | 4 | 1 | 2 | 1 | 1 | no |
| 5 | 5 | 5 | 4 | 4 | 0 | 0 | yes |
| 6 | 6 | 6 | 2 | 2 | 2 | 2 | no |
| 7 | 7 | 7 | 3 | 6 | 0 | 0 | yes |
| 8 | 8 | 8 | 1 | 4 | 2 | 2 | no |
| 9 | 9 | 9 | 6 | 6 | 1 | 1 | no |
| 10 | 10 | 10 | 4 | 4 | 3 | 3 | no |
| 11 | 11 | 11 | 10 | 10 | 0 | 0 | yes |
| 12 | 12 | 12 | 2 | 4 | 4 | 4 | no |
| 13 | 13 | 13 | 12 | 12 | 0 | 0 | yes |
| 14 | 14 | 14 | 3 | 6 | 4 | 4 | no |
| 15 | 15 | 15 | 4 | 8 | 3 | 3 | no |
| 16 | 16 | 16 | 1 | 8 | 4 | 4 | no |
| 17 | 17 | 17 | 8 | 16 | 0 | 0 | yes |
| 18 | 18 | 18 | 6 | 6 | 6 | 6 | no |
| 19 | 19 | 19 | 18 | 18 | 0 | 0 | yes |
| 20 | 20 | 20 | 4 | 8 | 6 | 6 | no |
| 21 | 21 | 21 | 6 | 12 | 4 | 4 | no |
| 22 | 22 | 22 | 10 | 10 | 6 | 6 | no |
| 23 | 23 | 23 | 11 | 22 | 0 | 0 | yes |
| 24 | 24 | 24 | 2 | 8 | 8 | 8 | no |
| 25 | 25 | 25 | 20 | 20 | 2 | 2 | no |
| 26 | 26 | 26 | 12 | 12 | 7 | 7 | no |
| 27 | 27 | 27 | 18 | 18 | 4 | 4 | no |
| 28 | 28 | 28 | 3 | 12 | 8 | 8 | no |
| 29 | 29 | 29 | 28 | 28 | 0 | 0 | yes |
| 30 | 30 | 30 | 4 | 8 | 11 | 11 | no |

Read across a row, the three periods are three projections of one number.
For `1/7` — the number §14 walks — the stream repeats every 7 ticks, the binary
expansion every 3 digits, and the heptagon has no proper sub-cycle because 7
is prime. The stream sees the denominator, the binary expansion sees the order
of 2, and the polygon sees the factorisation; none of the three is recoverable
from either of the others alone (`1/7` and `1/14` share a binary period and
differ in the other two). The binary period divides the totient whenever `n`
is odd, which the table shows and Fermat–Euler explains; nothing in the table
is new mathematics, and what it adds is that each column is either proved in
the development or measured against a proof.

## 19. The Gray layer and the scale bucket (Lean: `GrayJump.lean`, `LogBucket.lean`)

### 19.1 The Gray layer, exactly

The Leech-lattice "shortcut" of the supplied archive measures the jump between
two 24-bit states. `d2_eq_pop_gray_xor`: that jump depends only on `a XOR b` —
it is the population count of the Gray code of the exclusive-or — so it is
evaluated in a handful of instructions and never walks the integers between
the two states. `d2_succ`: adjacent integers are always at distance exactly 1,
which is the defining property of a Gray code and rules out the archive's
"geodesic jumps" between consecutive integers on this layer. `d2_mod_two`: the
jump is even exactly when `a` and `b` have the same parity; `exists_odd_d2`
refutes the archive's "`d²` is always even" on the raw layer (the witness is
the adjacent pair 1,000,033 and 1,000,034) — evenness belongs to the snapped
states, not to the encoding.

### 19.2 The magnitude bucket, exact

The economics register holds prices as exact rationals and needs their order of
magnitude without a logarithm. `exists_unique_bucket`: for a base `b > 1` and a
positive rational `x` there is exactly one integer `k` with `bᵏ ≤ x < bᵏ⁺¹`, so
the bucket is not a choice; `bucket_mono`: a larger value never has a smaller
bucket; `mantissa_mem_Ico`: the part the bucket throws away is a rational in
`[1, b)`, kept exactly. This is the exact counterpart of §3: the mantissa wall
is what a float does to that remainder, and the bucket is what exact
arithmetic does instead.

## 20. Where a transcendental may enter (Lean: `SeedLayers.lean`, `Transcendental.lean`, `Irrational.lean`)

§4 says a real is held as a process. This section says where the three seeds
the archive multiplies — π, φ, e — can come from at all.

* `transcendental_not_trace_of_finite_order`: no finite-order complex matrix,
  in any dimension, has a transcendental trace — a finite symmetry never
  produces a transcendental number.
* `lattice_character_ne_pi`: unconditionally, no integer matrix — no symmetry
  of a lattice such as Λ₂₄ — has π as its trace; irrationality suffices.
* `phi_is_trace_of_order_ten`: φ *is* the trace of the rotation of order 10,
  so φ is available inside the finite-symmetry layer and π and e are not.
* `no_countable_layer_lossless` (§4.1): no layer with countably many views holds
  every real, which is why the value layer holds processes.
* `pos_iff_witness`: a real is positive exactly when some `1/2ᵐ` lies below it,
  so positivity is witnessed in finitely many steps when it holds — the reason
  the value layer *decides* strict inequalities and *refuses* equality; and
  `exp_error_le`, `log_error_le` bound how an input error propagates through
  the written transcendental functions.

The consequence for the fits the archive reports is §10.3 and `FitCapacity.lean`:
a seed is an input, its placement is a choice, and a coincidence is priced.

## 21. The evidence ledger

Every result of this document, sorted by what kind of claim it is. *Proved*
means a theorem in `RequestProject/GLM/` under the standard axioms; *measured*
means recomputed exactly by a script named in §0.3 and compared by the test of
§0.4; *refuted* means a claim of the supplied material that the development
proves false, kept because a refuted claim is a result.

| result | kind | where |
|---|---|---|
| NRCI is 1 exactly at the vacuum; four exact tax bands | proved | §1, `Constants.lean` |
| the wobble of a rational is a Sturmian word with closed-form counts | proved | §2, `Sturmian.lean` |
| 24/24 odd primes below 100 match the Sturmian count law | measured | §2.4 |
| the doubling map kills dyadic rationals and cycles odd ones | proved | §3, `Mantissa.lean` |
| no countable layer holds every real; the tower is faithful | proved | §4, §20, `Irrational.lean`, `Tower.lean` |
| the circle of fifths never closes | proved | §5, `Harmony.lean` |
| the coset census and the mean coset weight | proved | §6, `Golay/Census.lean` |
| unique repair to distance 3, the six-fold tie at 4 | proved | §6.4, `GolayBoundary.lean`, `Golay/Sextet.lean` |
| Gray codes, reversible gates, kink parity | proved | §7, `Reversible.lean` |
| "a Gray cycle flips exactly half the bits a binary cycle does" | refuted: the sharp relation is 2·Gray = Binary + 2 | §7, `gray_two_mul_eq` |
| tax conservation on binary carriers, and its failure above | proved | §8, `TaxConservation.lean` |
| 12 of the 24 odd primes below 100 are full reptend | measured | §9.2 |
| a coincidence of spacing `s` is worth at most what `2Nδ` allows | proved | §10.3, `FitCapacity.lean` |
| the optical Sturmian stack beats its null model | measured, floating point, outside the package | §11.7 |
| 1/7 is absent at the code layer and intact at the syndrome | measured | §14 |
| perfect 3-error codes only at lengths 7 and 23 (for n ≤ 2000) | proved | §15, `Packing.lean` |
| the 24th coordinate raises distance 7 to 8 and leaves radius 3 | proved | §15.3, `Packing.lean` |
| weight enumerator 1, 759, 2576, 759, 1; `S(5,8,24)`; `λ₄ = 5` | proved | §16, `GolayWeightEnum.lean`, `Steiner.lean` |
| the octad is the cheapest nonzero codeword | proved (code layer only) | §16.1, `octad_min_tax` |
| mean syndrome energy is 6 exactly (archive sampled 6.05) | proved | §16.3, `LDP.lean` |
| sub-cycles `⌊n/2⌋ − φ(n)/2`, zero exactly at primes | proved, and walked for n ≤ 30 | §17, §18.3, `Totient.lean` |
| "walking the polygon is a new primality test" | refuted as stated: it is Euler's totient | §17.2 |
| least stream period of p/q is q; irrationals never repeat | proved, and measured for n ≤ 30 | §18, `EngineeringWheels.lean` |
| the accumulator is the integral mod 1 and nothing else | proved | §18.2, `NowReceipt.lean` |
| "the receipt records the history" | refuted | §18.2, `receipt_collision` |
| the jump is `pop(gray(a XOR b))`; adjacent integers jump 1 | proved | §19.1, `GrayJump.lean` |
| "`d²` is always even" on the raw layer | refuted | §19.1, `exists_odd_d2` |
| the magnitude bucket exists, is unique and monotone | proved | §19.2, `LogBucket.lean` |
| no finite symmetry yields a transcendental; φ is a trace of order 10 | proved | §20, `SeedLayers.lean` |
| e is irrational; no lattice symmetry has e as a character | proved | §22.1, `SeedRoles.lean` |
| no seed is a ratio of counts; each seed is the unique number with its role | proved | §22.1–§22.2, `SeedRoles.lean` |
| ⌊πφe⌋ = 13 but ⌊πe/φ⌋ = 5, ⌊πφ²e⌋ = 22, ⌊πφe²⌋ = 37; three monomials share 13 | proved | §22.3, `SeedRoles.lean` |
| "run 13 backwards to the seeds" | refuted: the fibre is `[13, 14)`, of measure one | §22.3, `thirteen_not_invertible` |
| φ is the least quadratic Pisot number and badly approximable | proved | §22.4, `SeedRoles.lean` |
| "φ is the cheapest self-similarity" | refuted as stated: the plastic number is smaller and Pisot | §22.4, `plastic_lt_phi` |
| π·e is transcendental or algebraic, and each branch has a stated consequence | proved, neither branch asserted | §22.5, `SeedRoles.lean` |
| one reversible distinction forces the toggle, `ZMod 2` and commutativity | proved | §23, `Distinction.lean` |
| a delta–sigma gap takes one of two values; 2325/4096 of words lie within 3 of the code | proved | §24, `WobbleLandscape.lean` |
| "3, 6, 9 is a structural discovery" | refuted: any three-element set produces it | §25.1, `Triad.lean` |
| exactly 44 of the 759 octads are block-balanced | proved | §25.2, `TriadCensus.lean` |
| "the 44 detects the code" | refuted: chance gives 12600/323, a swap gives 49 | §25.2, `TriadChance.lean` |
| "144° is a Platonic constant" | refuted: it is Euler's formula, 360·V − 720 | §25.3, `Platonic.lean` |
| the Gray identity address of the 118 elements is lossless and local | proved | §26, `GolayMOG.lean` |
| binary TAX is a function of weight alone; the NRCI and 70 % thresholds select nothing | proved (negative) | §26, `GolayMOG.lean` |
| exactly 23 Niemeier root systems, and the Leech lattice is none of them | proved | §27, `Niemeier.lean` |
| the 32-dimensional construction has minimum norm 4 and a unique three-level address | proved | §27, `HigherLattices.lean` |
| Python's floor quotient and remainder satisfy `b·(a // b) + a % b = a`, the remainder taking the divisor's sign | proved | §28.1, `ReverseTCTTwo.lean` |
| the residue split of a floor quotient is exact and exhaustive, for either sign of divisor | proved | §28.2, `ReverseTCTThree.lean` |
| strict rows and gcd division with the constant rounded up keep exactly the integer points | proved | §28.3, `ReverseTCTThree.lean` |
| `2x = 1` has a rational and no integer solution | proved | §28.3, `two_x_eq_one` |
| a Leech address at scale 9 reads back to its features by rounding, whenever the residue is within 4 | proved, and measured on 3,976 of 3,976 addresses | §29, `NativeParity.lean` |
| "the Leech residue is extra information about the query" | refuted: the residue is a function of the features | §29, `residue_congr` |

## 22. The seeds as numbers (Lean: `SeedRoles.lean`)

The archive's constants are built from π, φ and e, and §10.3 prices the
coincidences read off them. This section says what the three numbers are,
arithmetically, and what reading 13 out of them does and does not license.
Everything here was retrieved in Phase 61 from the archive's `Seeds`, `Fibre`,
`Cheapest`, `Independence` and `OneParameter` files; the modules those files
imported are not in the supplied archive, so the numerical bounds were
re-derived from `FitCapacity.lean`'s.

### 22.1 The seeds are an input

* `eSeed_irrational`: **e is irrational.** The pinned Mathlib does not carry
  this, and the archive assumed it; the proof here is Fourier's. If e = p/q,
  put n = q + 1: then n!·(e − Σ_{m ≤ n} 1/m!) is an integer, and the tail bound
  puts it strictly between 0 and (n + 2)/(n + 1)² < 1.
* `seeds_irrational`, `seeds_not_ratio_of_counts`: all three seeds are
  irrational, so none is p/q for integers p, q. Everything a binary substrate
  counts is an integer, so no seed is a ratio of counts: the seeds are an input
  to the binary principle, not an output of it.
* `phi_reachable_by_root_extraction`, `phi_isAlgebraic`: φ is a root of
  x² − x − 1, reached from the integers by one square root; π and e are not so
  reached unless they are algebraic, which the classical theorems (not carried
  here) deny.
* `lattice_character_ne_eSeed_unconditional`: so, with no hypothesis, no
  integer matrix — no symmetry of a lattice such as Λ₂₄ — has e as its trace,
  exactly as §20's `lattice_character_ne_pi` says for π.

### 22.2 Each seed is forced by its role

Given the role, the number is not a choice:

| seed | role | theorem |
|---|---|---|
| φ | the unique positive x with x² = x + 1 (one-step self-similarity) | `phi_unique_positive_root` |
| π | the least positive zero of sin (the first closure of a rotation) | `pi_least_positive_zero` |
| e | the unique base a > 0 with d/dx aˣ = 1 at 0 (unit growth) | `e_unique_unit_growth_base` |
| e | the time-one value of any f with f′ = f, f(0) = 1 | `flow_time_one` |

and they are distinct: φ < e < π (`seeds_distinct`).

### 22.3 The combining rule is free, and 13 cannot be inverted

`hull_alternatives` proves four floors side by side:

| monomial | value | floor |
|---|---|---|
| πφe | 13.8175… | 13 |
| πe/φ | 5.27… | 5 |
| πφ²e | 22.3… | 22 |
| πφe² | 37.5… | 37 |

Each monomial is as simple as the others, and only the first gives 13, so reading
13 out of the seeds needs the monomial πφe to be chosen. Conversely, three
different monomials give 13 (`three_monomials_give_thirteen`: πφe, πφ³ = 13.30…,
π⁴/e² = 13.18…), the fibre of ⌊·⌋ over 13 is `[13, 14)` (`floor_fibre_thirteen`)
of Lebesgue measure one (`floor_fibre_measure`), and so the floor cannot be run
backwards (`thirteen_not_invertible`). The trace forgets in the same way: infinitely
many integral motions have trace 2 (`trace_fibre_infinite`), and the shears by
1 and by 2 are not conjugate over ℤ although trace, determinant and
characteristic polynomial agree (`same_trace_not_conjugate`). The period 2π
forgets the winding number (`period_fibre_infinite`) and e as a flow value
forgets the clock (`e_flow_fibre`).

### 22.4 In what sense φ is cheapest

* `phi_isQuadPisot`, `quadratic_pisot_ge_phi`: φ is a quadratic Pisot number
  (a real algebraic integer > 1 whose conjugate lies inside the unit circle),
  and no quadratic Pisot number is smaller. The proof is integer arithmetic on
  the trace p and norm −q of x² − px − q: p ≥ 1, the polynomial is negative at
  1 so p + q ≥ 2, and together these make it non-positive at φ.
* `plastic_lt_phi`, `plastic_conjugates_inside_disc`: the plastic number
  ρ ≈ 1.3247, the real root of x³ = x + 1, is smaller than φ and is Pisot — its
  two complex conjugates have modulus √(ρ² − 1) < 1. So φ is the cheapest
  *quadratic* self-similarity, not the cheapest.
* `norm_form_ne_zero`, `phi_badly_approximable`: the norm form p² − pq − q²
  never vanishes for q > 0 (else √5 would be rational), and from that
  |φ − p/q| ≥ 1/(3q²) for every rational — the exponent 2 with a positive
  constant (the sharp constant is 1/√5).
* `phi_not_liouville`: so φ is at the opposite extreme from the Liouville
  numbers.

### 22.5 The π·e question has two branches

Whether π·e is transcendental is open. `pi_mul_e_dichotomy` records that it is
one or the other. If it is transcendental, the monad, the wobble and the leak are
all irrational (`monad_irrational_of_pi_mul_e_transcendental`,
`wobble_irrational_of_pi_mul_e_transcendental`). If it is algebraic, nothing
forces the monad to be rational — but a rational monad would force π·e to be
algebraic (`pi_mul_e_isAlgebraic_of_monad_rat`), an algebraic relation between π
and e. Neither branch is asserted.

And the motions the three seeds come from are told apart by the trace alone
(`sl2_real_eigenvalue_iff`, `sl2_trichotomy`): a motion of SL(2,ℝ) with trace t
is elliptic (t² < 4, no real eigenvalue — the rotation, π), parabolic (t² = 4,
one repeated eigenvalue — the shear) or hyperbolic (t² > 4, two — the stretch, φ).

## 23. What one distinction forces (Lean: `Distinction.lean`)

§15 starts from a binary substrate and derives 23; this is the step before it,
Stage 0 of the first-principles sub-study, retrieved in Phase 61.

* `no_information_without_distinction`: on a carrier with at most one state
  every observable is constant.
* `bool_card`, `surjects_onto_bool`, `bitfield_card`: two states is the
  minimum, every carrier with two distinguishable states maps onto it, and n
  cells hold exactly 2ⁿ states.
* `perm_bool_card`, `perm_bool_eq`: exactly two reversible operations act on a
  cell — the identity and the toggle.
* `two_element_ring_is_zmod_two`: every ring with two elements is `ZMod 2`, so
  the substrate's arithmetic is forced by its carrier.
* `self_inverse`, `reachable`: every state is its own inverse, and any state
  reaches any other by exactly one toggle pattern.
* `self_inverse_forces_comm`: a group in which every element is its own inverse
  is abelian, so the commutativity of toggling is derived, not assumed.

## 24. The two-gap law and the Golay ball (Lean: `WobbleLandscape.lean`)

§2 proves the wobble stream is a Sturmian word. `WobbleLandscape.lean` proves the
two facts about it that the wobble-landscape study turns into a bit score.

* `gap_lower`, `gap_upper`, `gap_mem_pair`, `gap_image_card_le_two`: the gap
  between consecutive ones of the stream chasing t = 1/s is ⌊s⌋ or ⌊s⌋ + 1, so
  a run shows at most two gap lengths (`gap_image_card_le_three` adds the
  truncated boundary gap of the Three-Distance Theorem). No irrationality is
  needed, which is why the Python module may apply it to exact rational
  surrogates.
* `ball_card`, `ball_disjoint`, `code_ball_card`, `golay_ball_count`,
  `golay_ball_fraction`: balls of radius 3 around 4,096 codewords at distance
  ≥ 7 are disjoint and hold 9,523,200 of the 16,777,216 words — exactly
  2325/4096. So "the nearest codeword is within 3" is the majority case under a
  uniform word, worth less than one bit.
* `bitScore_antitone`, `bitScore_one`: a larger tail probability can only score
  fewer bits, and a tail of one scores zero.

## 25. Three counting claims, audited (Lean: `Triad.lean`, `TriadCensus.lean`, `TriadChance.lean`, `Platonic.lean`)

### 25.1 3, 6, 9

`tgic_counts` proves that 3, 6, 9 is one number: three axes give 6 = 3·2
signed directions and 9 = 3² ordered pairs. `tgic_counts_generic` proves that any
three-element set gives the same counts, so exhibiting them cannot tell the GLM
substrate from any other three-fold structure; `twentyfour_decompositions`
records that 24 has many such decompositions, so matching one is not evidence.

### 25.2 The 44 balanced octads

`axisDev_even` and `axisDev_eq_zero_iff` (`Triad.lean`) show the archive's
three-block deviation is even and zero exactly at the balanced triple (4, 4, 4).
`balanced_octad_count` (`TriadCensus.lean`) proves the archive's count: exactly
44 of the 759 octads are balanced. `TriadChance.lean` then asks what 44 measures.
Over all `C(24, 8) = 735,471` eight-sets (`card_allEight`) the census is
`chance_census`, and 759 sets drawn without regard to the code would hold
`759 · 37800 / 735471 = 12600/323`, just over 39, balanced ones
(`expected_balanced`). Transposing coordinates 0 and 8 gives 49
(`balanced_after_swap`) and an octad at deviation 10, which the runtime's
labelling never shows (`deviation_ten_after_swap`, `no_deviation_ten`). The count
is a property of the code together with its labelling, and close to chance.

### 25.3 The 144° Platonic totals

The archive reported that the face-angle totals of the five Platonic solids
(720°, 2160°, 1440°, 6480°, 3600°) are all multiples of 144°, summing to
14 400° = 80π (`total_eq_eighty_pi`). `faceAngleSum_eq` proves that for any
polyhedron with regular f-gon faces the total is 360·V − 720, by Euler's
formula alone, and `dvd_144_iff_even_vertices` that this is a multiple of 144°
exactly when V is even. The five solids have 4, 8, 6, 20 and 12 vertices. There
is no constant here beyond 360 and the Euler characteristic.

## 26. The element address layer (Lean: `GolayMOG.lean`)

The spatial-arithmetic study encoded the 118 elements as 24-bit data objects.
Its one Lean file, retrieved in Phase 61, proves the discrete arithmetic of the
encoding, independently of any chemistry.

* `decodeIdentity_identityAddress`, `identityAddress_injective`: the reflected
  Gray code n ⊕ (n ≫ 1) of each atomic number 1–118, held in 12 bits, decodes
  back, so the addresses are collision-free.
* `consecutive_identity_oneBitApart`: consecutive atomic numbers get addresses
  one bit apart — §19.1's `d2_succ` on the element table.
* `leechMinimalClass_counts`: C(24,2)·4 = 1104, 759·128 = 97152 and
  24·4096 = 98304, and 1104 + 97152 + 98304 = 196560, the kissing number of
  Λ₂₄; `leechAddress_sqNorm` and `leechMinimalClass_representative_sqNorms`
  check that the stored addresses and one representative of each class have
  integer-scale norm 32.
* `binaryTax_mono`: on a binary vector TAX = w·(Y + 1/8) is a monotone function
  of the weight w alone, so it orders nothing the weight does not.
* `binaryNRCI_above_half`, `element_relativeCoherent_seventy_percent`: two of
  the study's thresholds are automatic — an NRCI above 1/2 below weight 16
  whenever Y < 3/16, and the 70 % relative-coherence rule under the observed
  score bounds (3/5 ≤ subject, peer ≤ 4/5, and 7/10 · 4/5 = 14/25 < 3/5).
* `projection24to3Q_not_injective`: the published 24-to-3 view is lossy.

## 27. Lattices beside and above Λ₂₄ (Lean: `Niemeier.lean`, `HigherLattices.lean`)

* `card_root_systems`: the set of abstract Niemeier root systems — multisets of
  ADE components with one Coxeter number h and total rank 24 — has exactly 23
  elements. The Python module searches rather than stores, because an earlier
  stored table was wrong; `mem_gen` and `gen_sound` prove the search complete
  and sound, `niemeier_names` reads the 23 back as E₈³, …, A₁²⁴, and
  `niemeier_roots` checks the classical identity that each has 24·h roots.
  `leech_not_root_system`: the Leech lattice, with no roots, is the 24th
  Niemeier lattice and none of the 23 root systems.
* `norm_ge_of_ne_zero`, `norm_dvd_eight`, `mk_injective`: the 32-dimensional
  Construction D built from any codes with the Reed–Muller weight properties has
  every nonzero vector of ∑xᵢ² ≥ 16 (norm 4 after scaling), is even, and gives
  each point a unique three-level address; `even_norm_ge_eighteen` gives the
  even part of the 48-dimensional ternary construction ∑xᵢ² ≥ 18, norm 6 after
  scaling, which is extremal there.

## 28. Integer arithmetic the machine now decides (Lean: `ReverseTCTTwo.lean`, `ReverseTCTThree.lean`)

Reverse Three Column Thinking (Phases 67–69) realises an exact statement as
English, reads it back, and decides entailment and bounds on it. Over ℤ that
needs three pieces of elementary number theory, each proved as used.

### 28.1 Python's convention

* `floor_mod_identity`: for rationals, `b * pyFloorDiv a b + pyMod a b = a` —
  the division identity with Python's floor quotient.
* `mod_sign_bounds`, `mod_sign_bounds_neg`: the remainder lies in `[0, b)` for
  a positive divisor and in `(b, 0]` for a negative one — it takes the sign of
  the divisor, which is Python's convention and not C's.
  `py_floor_example`, `py_mod_example`: `−17 // 5 = −4` and `−17 % 5 = 3`.

### 28.2 The residue split

A floor quotient `a // b` of an integer-valued term by a nonzero integer
constant is replaced by a fresh integer `q` and a residue `r`, one case per
residue.

* `residue_split_pos`, `residue_split_neg`: `a // b = q` and `a % b = r`
  exactly when `a = b·q + r` with `0 ≤ r < b` (for `b > 0`), or `b < r ≤ 0`
  (for `b < 0`). The split is exact.
* `residue_exists_pos`, `residue_exists_neg`: some residue case always holds.
  The split is exhaustive, so deciding every case decides the statement.

### 28.3 Tightening over ℤ

* `strict_tighten`: over ℤ, `e < 0` is `e + 1 ≤ 0`.
* `gcd_tighten`: for `g > 0`, `g·t + k ≤ 0` holds exactly when
  `t + ⌈k/g⌉ ≤ 0` — dividing a row by the common factor of its coefficients
  and rounding the constant up keeps exactly its integer points. This is the
  step that makes elimination over ℤ stronger than over ℚ.
* `derivation_sound`, `refuted_no_point`, `rational_refutation_suffices`: a
  derivation of a row with no variables and a positive constant refutes the
  system over ℤ, and a rational refutation is already an integer one.
* `two_x_eq_one`: `2x = 1` has the rational solution `1/2` and no integer
  one; its two rows tighten to `x ≤ 0` and `x ≥ 1`. This is the smallest case
  where the domain changes the answer, and the measured reason the machine
  asks for the domain in the question: over ℚ 20 of the 29 declared integer
  questions are refused and the other 9 answered differently.

## 29. The address read back (Lean: `NativeParity.lean`)

The Lean corpus and the document corpus are addressed by quantising a scaled
integer feature vector `9f` to the Leech lattice. Phase 70 used the fact that
the address `p` carries `f` exactly.

* `round_magnitude`: if `|q − s·m| ≤ ρ` and `2ρ < s`, then
  `(2q + s) / (2s) = m` in integer division — rounding half away from zero
  recovers `m`, with no sign condition.
* `readbackCoord_eq`, `readback_eq`: the signed coordinate-wise rounding of
  `p` is `f` whenever each `|pᵢ − s·fᵢ| ≤ ρ` and `2ρ < s`.
  `readback_eq_leech` is the instance the machine uses: scale 9, and 4 for the
  residue bound in the integer model (`2·4 < 9`). Measured: the read-back is
  exact on 3,976 of 3,976 stored addresses of the Lean corpus and on 102 of
  102 live goal addresses, the largest residue coordinate 3.
  `readback_examples`: `round(31/9) = 3`, `round(−22/9) = −2`,
  `round(3/9) = 0`, by `decide`.
* `residue_congr`: the residue `Q(s·f) − s·f` of a deterministic quantiser is
  a function of `f`. So a tie of the feature distance broken by the Leech
  distance is broken by nothing the features did not already fix — which is
  why, measured, that tie-break wins some queries and loses others.
* `order_agrees_of_gap`: if a quantiser moves every point by at most `ρ`, a
  comparison of distances with a gap of more than `4ρ` survives quantisation.
  The raw address distance can disagree with the feature distance only inside
  that band.

---

## Appendix A: Lean theorem index

| File | Key theorems | Subject |
|---|---|---|
| `Constants.lean` | `nrci_eq_one_iff`, `tax_eq_zero_iff`, `regime_*_iff` | Y, Q, TAX, NRCI, the four regimes |
| `Calibration.lean` | `Y_bounds`, `tax_indicator`, `codewordTax_strictMono` | the sharpened constant, and the binary layer's single quantum |
| `TaxConservation.lean` | `tax_conservation`, `tax_conservation_fails_at_integer_layer` | a conservation law and its resolution boundary |
| `GolayBoundary.lean` | `snap_boundary_at_three`, `snap_ambiguous_at_four` | nearest-codeword decoding, both halves |
| `Golay/Sextet.lean` | `ties_card_eq_six` | the tie is six, exactly |
| `Mantissa.lean` | `dyadicOrbit_collapses`, `oddOrbit_periodic`, `exists_period` | the doubling map, and float drift as a theorem |
| `Sturmian.lean` | `dsState_eq_fract`, `dsOnes_eq_floor`, `ds_wobbleEntropy_tendsto` | the wobble stream as a Sturmian word |
| `DeltaSigma.lean` | `dsAverage_error_le`, `dsAverage_tendsto` | the O(1/N) convergence law |
| `Irrational.lean` | `no_countable_layer_lossless`, `towerView_injective` | the cardinality wall, and a faithful tower |
| `Tower.lean` | `dyadic_not_lossless`, `dyadic_separates`, `dyadic_boundary_nonempty` | the dyadic tower, level by level |
| `Harmony.lean` | `fifth_never_closes`, `odd_prime_ratio_ne_two_zpow` | the circle of fifths, and the general obstruction |
| `Golay/Census.lean` | `coset_census`, `mean_coset_weight`, `unique_vs_ambiguous` | the coset census, exactly |
| `Golay/Cesaro.lean` | `cesaro_converges` | Cesàro convergence at 24/N |
| `Reversible.lean` | `gray_two_mul_eq`, `toffoli_involutive`, `kinks_even` | Gray codes, reversible gates, kink parity |
| `Wobble.lean` | `sextet_cycle_avgVec`, `sextet_cycle_tendsto` | ambiguity as a moving carrier |
| `FitCapacity.lean` | `fit_capacity` | what a numerical coincidence is worth |
| `Shortcut/Leech.lean` | `leech_min_norm`, `golay_step_minimal_iff` | the lattice layer of §14 |
| `Packing.lean` | `ball3_closed_form`, `perfect_triple_length`, `golay23_perfect_arithmetic`, `golay24_not_perfect`, `golay24_deficit`, `parityExt_min_distance` | §15: why 23, why 24 |
| `GolayWeightEnum.lean` | `card_codewords`, `golay_weight_enumerator`, `golay_doubly_even`, `octad_min_tax` | §16: the enumerator, and the octad as the cheapest codeword |
| `Steiner.lean` | `card_octads`, `card_inter_le_four`, `unique_octad`, `card_octads_through_four` | §16: `S(5,8,24)` and `λ₄ = 5` |
| `LDP.lean` | `energy_eq_zero_iff`, `energy_descent`, `rigidity`, `exists_relaxation`, `mean_energy` | §16: the syndrome as an energy, and its mean |
| `Totient.lean` | `stride_orbit_card`, `stride_proper_iff_not_coprime`, `subCycles_eq`, `subCycles_eq_zero_iff_prime` | §17: the polygon, the totient, and geometric primality |
| `EngineeringWheels.lean` | `ds_bits_periodic_iff`, `ds_rational_period_iff`, `ds_irrational_aperiodic` | §18: the periods of the bitstream |
| `NowReceipt.lean` | `acc_eq_fract`, `count_eq_floor`, `acc_eq_iff_fract_eq`, `receipt_collision`, `receipt_pigeonhole` | §18: what the accumulator records, and what it cannot |
| `GrayJump.lean` | `d2_eq_pop_gray_xor`, `d2_succ`, `d2_mod_two`, `exists_odd_d2` | §19: the Gray layer, exactly |
| `LogBucket.lean` | `exists_unique_bucket`, `mantissa_mem_Ico`, `bucket_mono` | §19: the magnitude bucket, exact |
| `SeedLayers.lean` | `transcendental_not_trace_of_finite_order`, `lattice_character_ne_pi`, `phi_is_trace_of_order_ten` | §20: where a transcendental may enter |
| `Transcendental.lean` | `pos_iff_witness`, `exp_error_le`, `log_error_le` | §20: decided inequality, refused equality |
| `Irrational.lean` | `no_countable_layer_lossless` | §20: no finite carrier holds a real |
| `SeedRoles.lean` | `eSeed_irrational`, `seeds_not_ratio_of_counts`, `phi_unique_positive_root`, `pi_least_positive_zero`, `e_unique_unit_growth_base`, `hull_alternatives`, `three_monomials_give_thirteen`, `thirteen_not_invertible`, `quadratic_pisot_ge_phi`, `plastic_lt_phi`, `plastic_conjugates_inside_disc`, `phi_badly_approximable`, `phi_not_liouville`, `pi_mul_e_dichotomy`, `pi_mul_e_isAlgebraic_of_monad_rat`, `sl2_trichotomy`, `lattice_character_ne_eSeed_unconditional` | §22: the seeds as numbers |
| `Distinction.lean` | `no_information_without_distinction`, `perm_bool_eq`, `two_element_ring_is_zmod_two`, `reachable`, `self_inverse_forces_comm` | §23: what one distinction forces |
| `WobbleLandscape.lean` | `gap_mem_pair`, `gap_image_card_le_two`, `golay_ball_count`, `golay_ball_fraction`, `bitScore_antitone` | §24: the two-gap law and the Golay ball |
| `Triad.lean` | `tgic_counts`, `tgic_counts_generic`, `axisDev_even`, `axisDev_eq_zero_iff` | §25.1: 3, 6, 9 |
| `TriadCensus.lean` | `balanced_octad_count` | §25.2: the 44 balanced octads |
| `TriadChance.lean` | `card_allEight`, `chance_census`, `expected_balanced`, `balanced_after_swap`, `no_deviation_ten`, `deviation_ten_after_swap` | §25.2: the 44 against chance and relabelling |
| `Platonic.lean` | `faceAngleSum_eq`, `dvd_144_iff_even_vertices`, `total_eq_eighty_pi` | §25.3: the 144° totals are Euler's formula |
| `GolayMOG.lean` | `decodeIdentity_identityAddress`, `identityAddress_injective`, `consecutive_identity_oneBitApart`, `leechMinimalClass_counts`, `binaryTax_mono`, `binaryNRCI_above_half`, `projection24to3Q_not_injective` | §26: the element address layer |
| `Niemeier.lean` | `card_root_systems`, `mem_gen`, `gen_sound`, `niemeier_names`, `niemeier_roots`, `leech_not_root_system` | §27: the 23 Niemeier root systems |
| `HigherLattices.lean` | `norm_ge_of_ne_zero`, `norm_dvd_eight`, `mk_injective`, `even_norm_ge_eighteen` | §27: past 24 dimensions |
| `ReverseTCTTwo.lean` | `floor_mod_identity`, `mod_sign_bounds`, `mod_sign_bounds_neg`, `py_floor_example`, `py_mod_example` | §28.1: Python's floor quotient and remainder |
| `ReverseTCTThree.lean` | `residue_split_pos`, `residue_split_neg`, `residue_exists_pos`, `residue_exists_neg`, `strict_tighten`, `gcd_tighten`, `derivation_sound`, `refuted_no_point`, `rational_refutation_suffices`, `two_x_eq_one` | §28.2–§28.3: the residue split and tightening over ℤ |
| `NativeParity.lean` | `round_magnitude`, `readbackCoord_eq`, `readback_eq`, `readback_eq_leech`, `readback_examples`, `residue_congr`, `order_agrees_of_gap` | §29: the address read back |

Every name in this table was read out of the tree by
`studies/scripts/` rather than retyped, and every statement quoted in the body
of the document is the statement in the file, not a paraphrase of it.

---

## Appendix B: Methodology

All wobble computations use **exact integer arithmetic**. The delta–sigma
modulator on target a/b is:

```
accumulated = 0
for each step:
    accumulated += a          # integer addition
    if accumulated >= b:      # integer comparison
        bit = 1
        accumulated -= b      # integer subtraction
    else:
        bit = 0
```

No `Fraction` objects in the inner loop, no GCD overhead, no floats: the
accumulator is n·a mod b, always an integer, so the emitted stream is the true
wobble of the exact rational a/b.

For an irrational, the target is the exact rational the generator supplies at a
stated resolution (for example √2 to ten Babylonian steps). The wobble computed
is then the true wobble of that exact rational, and the resolution is part of
the claim rather than a hidden approximation.

The only floating point anywhere in this document is the transfer-matrix
optics of §11, which lives outside the package for exactly that reason.

---

## Appendix C: Where the data is

Everything is in this repository; the earlier draft pointed at paths on the
machine the experiments were first run on, and those are replaced here by the
scripts that regenerate the data on demand.

| what | where |
|---|---|
| the exact tables of §1.3, §2.4, §9.2 | `studies/scripts/number_theory_tables.py` |
| the worked example of §14 | `glm_universal/examples/number_pipeline.py` |
| the TMM sweep and its null model | `studies/scripts/tmm_null_model.py` |
| the Lean development | `RequestProject/GLM/` (<!--figure:lean-file-count-->441<!--/figure--> files) and its mirror `glm_lean/` |
| the three-periods table of §18.3 | `studies/scripts/number_theory_tables.py` (table 4) |
| the delta–sigma periods, in code | `glm_universal/engineering/delta_sigma.py` |
| the scale bucket, in code | `glm_universal/data_objects/economics_register.py` |
| the wobble implementation | `glm_universal/reasoning/wobble.py` |
| the constants | `glm_universal/reasoning/coherence.py` |
| the Golay code and its decoder | `glm_universal/substrate/mog.py`, `.../golay_decode.py` |

---

## References

The classical sources this section leans on. Where I could not confirm a
volume, year and page triple, the entry gives author, title and journal only:
an unverifiable citation is worse than a missing one, and two entries of the
earlier draft carried volume numbers that do not correspond to the papers they
name.

1. De Bruijn, N. G. (1981). "Algebraic theory of Penrose's non-periodic tilings
   of the plane." *Nederl. Akad. Wetensch. Indag. Math.* **43**: 39–66.
2. Duneau, M. & Katz, A. (1985). "Quasiperiodic patterns." *Phys. Rev. Lett.*
   **54**: 2688–2691.
3. Kohmoto, M., Kadanoff, L. P. & Tang, C. (1983). "Localization problem in one
   dimension: mapping and escape." *Phys. Rev. Lett.* **50**: 1870–1872.
4. Ostlund, S., Pandit, R., Rand, D., Schellnhuber, H. & Siggia, E. (1983).
   "One-dimensional Schrödinger equation with an almost periodic potential."
   *Phys. Rev. Lett.* **50**: 1873–1876.
5. Damanik, D., Killip, R. & Lenz, D. "Uniform spectral properties of
   one-dimensional quasicrystals." *Communications in Mathematical Physics* —
   the series in which the zero-measure Cantor spectrum of Sturmian potentials
   is established.
6. Bellissard, J. "Gap labelling theorems for Schrödinger operators." In
   *From Number Theory to Physics*, Springer.
7. Bovier, A. & Ghez, J.-M. "Spectral properties of one-dimensional Schrödinger
   operators with potentials generated by substitutions."
   *Communications in Mathematical Physics*.
8. Sütő, A. "Schrödinger difference equation with deterministic ergodic
   potentials." *Journal of Statistical Physics*.
