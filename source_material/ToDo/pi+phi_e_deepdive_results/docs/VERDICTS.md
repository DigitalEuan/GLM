# Verdicts: every claim of the UBP constants study, classified

This is the ledger the Lean development is organised around.  Each claim of the
study (`archive/ORIGINAL_README.md` and the League reports in `archive/docs/`)
appears in exactly one of four groups:

| group | meaning |
|---|---|
| **A — Verified** | stated in Lean and proved; the machine agrees with the study |
| **B — Corrected** | the study's version is wrong; the corrected version is proved |
| **C — Open** | a genuine mathematical statement that nobody can prove today, or a classical theorem this Mathlib does not carry |
| **D — Not mathematics** | interpretation, naming, or physical reading; nothing to prove |

Every entry in groups A and B names the Lean theorem that settles it.  Group C
items are *stated* in `UBP/OpenClaims.lean` as `Prop`-valued definitions, never
asserted; no `axiom` is introduced anywhere in the project, and no result is
`sorry`-ed.

A blanket caveat applies to all of group A: **verifying a number is not
verifying a derivation.**  Where the study says "the formula gives 137.0359992,
an error of 4.6×10⁻⁸ %", group A confirms the arithmetic exactly and says
nothing about whether the formula was derived or fitted.  Where a formula was in
fact fitted, that is recorded under group D.

---

## A — Verified claims

### A1 The substrate numbers (`UBP/Seeds.lean`)

| claim | verdict | theorem |
|---|---|---|
| `ℳ = πφe = 13.8175…` | ✔ enclosed to 18 digits | `monad_enc` |
| the hull is `⌊ℳ⌋ = 13` | ✔ | `monad_floor` |
| `w = ℳ − 13` is the fractional part of `ℳ` | ✔ | `wobble_eq_fract` |
| `L = w/13`, and `13L = w` "exactly" | ✔ (see D1) | `leak_thirteen` |
| `ℳ/13 = 1 + L` ("alignment point P6") | ✔ (see D1) | `monad_div_thirteen` |
| `Y = 1/(π + 2/π) = π/(π²+2) = 0.264675…` | ✔ | `Y_eq`, `Y_enc` |

### A2 League 1 — the fine-structure constant (`UBP/Alpha.lean`)

Benchmark: CODATA-2022 `α⁻¹ = 137.035999177`.

| formula | quoted error | verified error | theorem |
|---|---|---|---|
| `137 + L` | 0.0196 % | `1.9623755×10⁻⁴` | `alphaBaseline_relErr` |
| `137 + L − 2L/(3π) − 14L²/(5w)` | 4.55×10⁻⁸ % | `4.5507×10⁻¹⁰` | `alphaR1_relErr` |
| `137 + L − L²/(2π) − 38L²/(7w)` | 1.84×10⁻⁸ % | `1.83845×10⁻¹⁰` | `alphaR2_relErr` |
| `137 + L + L/π − 31LY/11` | 6.43×10⁻⁸ % | `6.43314×10⁻¹⁰` | `alphaR3_relErr` |

### A3 Mass ratios (`UBP/Masses.lean`)

| formula | verified relative error | theorem |
|---|---|---|
| `m_μ/m_e = 169/w` | `2.93757×10⁻⁴` | `muonPred_relErr` |
| `(169/w)(1 + (11/15)L²/π²)` | `4.0400×10⁻⁸` | `muonPredR1_relErr` |
| `169/(w − (3/5)L²/π²)` | `3.4308×10⁻⁷` | `muonPredR2_relErr` |
| `m_p/m_e = 1836 + 2L(29/24)` | `3.7435×10⁻⁷` | `protonPred_relErr` |
| `m_τ/m_e = 169·127·3/(23w)` | `1.52635×10⁻²` | `tauPred_relErr` |
| tau = muon × `127/8` × `24/23` | exact identity | `tau_eq_muon_scaled` |

### A4 League 2 — the kissing-sphere perturbation (`UBP/League2.lean`)

| claim | verdict | theorem |
|---|---|---|
| `[1]²⁴` is a Golay codeword | ✔ | `allOnes_isGolay` |
| 1-bit flips are always corrected back ("crossing rate 0/24") | ✔, and for **all** patterns of weight ≤ 3, not sampled | `classC_stable`, `classC_stable_one_bit` |
| Class B (matter) first reachable at `k = 12` | ✔ exactly: ≥ 12 bits are necessary, and 12 suffice | `matter_requires_twelve_bits`, `matter_threshold_is_attained` |
| Class C NRCI `0.4913…` is below the 0.5 horizon | ✔ | `classC_nrci_lt_half` |
| Class B NRCI `0.6204…` is above it | ✔ | `classB_nrci_bounds`, `coherence_horizon_separates` |
| Golay code: 4096 words, weight distribution `{0:1, 8:759, 12:2576, 16:759, 24:1}`, minimum distance 8 | ✔ (vendored, exhaustive check over all 4096 codewords) | `LatticeShortcut.golay_weight_distribution`, `LatticeShortcut.golay_min_dist` |

### A4b The League-1 follow-up report (`UBP/OpenQuestions.lean`)

| claim | verdict | theorem |
|---|---|---|
| Q1: rank-2 residual `+2.5193×10⁻⁸`, implied `c₃ ≈ 0.000101` | ✔ (`c₃ = 1.0128050×10⁻⁴`) | `rank2_residual_enc`, `rank2_c3_enc` |
| Q1: "no third correction term improves this" | search over an unlisted finite list — see D8 | — |
| Q2: the alpha correction does not port to the muon | ✔ qualitatively; the quoted percentage is wrong, see B9 | `alpha_correction_does_not_port` |
| Q3: "no generating function" | not reproducible: the candidate forms use undefined coefficients `a₁, a₂` | — |
| Q4: substituting `e` is 18,861× worse | ✔ | `e_substitution_much_worse` |
| Q4: substituting `w + 2` is 112.6× worse | ✔ (between 112 and 113) | `wobblePlusTwo_substitution_worse` |
| Q4: `9/11 − w ≈ 0.000602` | ✔ (`6.0159100532×10⁻⁴`) | `nine_elevenths_sub_wobble_enc` |
| Q4: `31/11` is the optimal coefficient for denominators ≤ 200 | ✔ **and stronger**: proved for all denominators ≤ 8000 | `alphaR3_coefficient_optimal` |

The optimality proof is structural rather than computational: the rank-3 formula
is affine in its coefficient, so its deviation is `L·Y·|c − c*|` for a fixed
real `c*`, and `|31/11 − c*| = 5.2961×10⁻⁶` is below half the spacing `1/(11q)`
of rationals of denominator `q ≤ 8000`.

### A5 League 3 — the cosmological constant (`UBP/Cosmology.lean`)

| claim | verdict | theorem |
|---|---|---|
| `ρ_Λ = 36·Y¹⁸/196560²¹ = 1.004×10⁻¹²⁰` | ✔ (`1.0040371715…×10⁻¹²⁰`) | `rhoLambda_scaled_enc` |
| the quoted accuracy "0.17 %" | ✘ see B3 | `rhoLambda_error_exceeds_quoted` |

### A6 League 4 — monodromy (`UBP/Monodromy.lean`)

| claim | verdict | theorem |
|---|---|---|
| `ΔM = 2πi·e·φ = 2i·ℳ` | ✔ exact identity | `monodromy_eq_two_I_monad` |
| `|ΔM| = 2ℳ` | ✔ | `abs_monodromy` |
| winding number of the unit circle is 1, i.e. `∮dz/z = 2πi` | ✔ | `winding_one`, `winding_n` |
| `π = |Im(log(−1))|` | ✔ | `pi_eq_abs_im_log_neg_one` |
| the identity is evidence about the seeds | ✘ see B4 | `monodromy_identity_is_generic` |
| `ΔM` is a constant equal to `2πi·e·φ` | ✘ see B10 | `monodromy_increment`, `monodromy_increment_at_zero_ne` |

### A7 The redundancy table (`UBP/Redundancy.lean`)

Every row is reproduced exactly, with the substituted wobble taken to be the
fractional part of the substituted product, as in the study's own script:

| replacement | verified `α⁻¹` error | verified muon error | theorems |
|---|---|---|---|
| `3·φ·e` | `1.5334×10⁻⁴` | `3.19542` (319.5 %) | `sub3phie_alpha_relErr`, `sub3phie_muon_relErr` |
| `π·1·e` | `4.027×10⁻⁵` | `0.514338` | `subPi1e_*` |
| `π·φ·2` | `1.6929×10⁻⁴` | `3.911681` | `subPiPhi2_*` |
| `3·(8/5)·2` | `7.410×10⁻⁵` | `0.362233` | `subRational_*` |

The qualitative conclusion the table is used for — the muon formula is extremely
sensitive to replacing `φ` or `e`, the `α⁻¹` formula is not, because the integer
137 dominates — is confirmed by these numbers.

### A8 The seed classes (`UBP/SeedClasses.lean`, `UBP/ExpIrrational.lean`)

| claim | verdict | theorem |
|---|---|---|
| `φ` is algebraic, a root of `X² − X − 1` | ✔ | `phi_isAlgebraic`, `phi_sq` |
| `π`, `φ`, `e` are all irrational | ✔ unconditionally (`e` proved from scratch, Euler's argument) | `seeds_irrational`, `exp_one_irrational` |
| "`φ` cannot be derived from a transcendental" | ✔ in the precise sense: `φ` is not a rational function of a transcendental | `phi_not_ratFunc_of_transcendental` |
| "`π` cannot be derived from an algebraic" | ✔ in the precise sense: a transcendental is not a rational function of `φ` | `transcendental_not_ratFunc_of_algebraic` |
| "`e` cannot be derived from `π` or `φ`" | ✘ **open**, see C1 | — |

### A9 The structural integers (`UBP/Structural.lean`)

`137 = 220 − 83`, `169 = 13²`, `18 + 6 = 24`, `6² = 36`, correction radius
`⌊(8−1)/2⌋ = 3`, `21 = 24 − 3`, `1 + 759 + 2576 + 759 + 1 = 2¹²`,
`196560 = 2⁴·3³·5·7·13`, `196884 − 196560 = 18²`, `127` and `31` prime.  All
verified.  What the arithmetic does **not** establish is group D2.

The heavier structural counts — `759·|AGL(4,2)| = |M₂₄| = 244823040`, the `Λ/2Λ`
class census `1 + 98280 + 8386560 + 8292375 = 2²⁴`, and the Griess ledger
`300 + 98280 + 24·4096 = 196884` — are proved in the vendored GLM-3 development
and re-exported (`structural_counts_are_vendored`).

---

## B — Claims that are incorrect, and their corrections

### B1 The League-1 "factored form" is a misprint

The report prints the rank-1 formula factored as `137 + 2L[1/(3π) + 7/65]`.
That is not equal to the rank-1 formula: it evaluates to `137.02689…`, while
rank 1 exceeds `137.035`.  The correct factorisation is

```
  137 + L − 2L[1/(3π) + 7/65] .
```

Both facts proved: `UBP.r1_factored`, `UBP.report_factored_form_is_wrong`.

### B2 The "second-order / two-loop" terms are first order

Because `w = 13L` exactly, the terms the report calls second order collapse:

```
  14L²/(5w) = 14L/65 ,        38L²/(7w) = 38L/91 .
```

So the rank-1 and rank-2 formulas are affine in `L` up to the single genuinely
non-linear term `L/π` resp. `L²/π`; describing them as a two-loop expansion is
not supported.  Proved: `UBP.r1_second_term_linear`, `UBP.r2_second_term_linear`.

### B3 The League-3 error figure is off by a factor ≈ 2.3

`ρ_Λ·10¹²⁰ = 1.00403717…`, so the relative deviation from the `10⁻¹²⁰` target is
`0.4037 %`, not the quoted `0.17 %`.  The `0.17` is the base-10 log residual
`log₁₀(1.00403…) = 0.00175` — a figure in dex — printed as a percentage.
Proved: `UBP.rhoLambda_relErr`, `UBP.rhoLambda_error_exceeds_quoted`.

### B4 The monodromy identity carries no information about the seeds

`2πi·a·b = 2i·(π·b·a)` holds for **any** complex `a, b`.  The appearance of "all
three seeds" in `ΔM = 2i·ℳ`, and the factor 2, are consequences of
commutativity and of the `2π` in Cauchy's integral formula, not of anything
about `π, φ, e`.  Proved: `UBP.monodromy_identity_is_generic`.

The report's further table ("winding number = α for `M(z) = exp(z)zᵅφ`,
α = 0,…,13") is not a theorem for non-integer `α`; for integer `α = n` the
winding number is `n` because `zⁿ` winds `n` times, and pairing `n = 13` with
`⌊πφe⌋` is a coincidence of notation.

### B5 "Replacing π by 3 shifts the hull to a different shell" — it does not

`⌊3φe⌋ = 13`, the same hull as `⌊πφe⌋`.  What changes is the wobble, from
`0.8176` to `0.1948`, and the muon prediction then fails by `319.5 %` — a
*larger* failure than any row printed in the study's table, so the corrected row
strengthens the study's own conclusion.  Proved:
`UBP.hull_unchanged_when_pi_replaced_by_three`, `UBP.sub3phie_muon_relErr`.

### B6 "`sqrt(196560) = 443`" — 196560 is not a perfect square

`443² = 196249 < 196560 < 197136 = 444²`.  The true statement is about the
integer square root.  Proved: `UBP.kissing_not_square`, `UBP.kissing_sqrt`,
`UBP.kissing_sqrt_bounds`.

### B7 "Departure from Class C begins at k = 4" — for some patterns, not all

At `k = 4` the perturbed word can be at distance 4 from a *different* codeword
and be decoded away from `[1]²⁴` (pattern `30`, landing on a weight-16 word),
but a weight-4 pattern that is the coset leader of its own syndrome is still
corrected back (pattern `15`).  Proved: `UBP.League2.weight_four_can_escape`,
`UBP.League2.weight_four_can_still_be_corrected`.

### B8 The substrate's `snap_to_codeword` is not a decoder

The vendored analysis of the substrate code shows its corrector only handles
error patterns of weight ≤ 3, while the covering radius of the Golay code is 4;
words at distance 4 (e.g. `15`) are returned unchanged and are not codewords.
A complete syndrome decoder is supplied and proved correct instead.  Proved:
`LatticeShortcut.substrate_snap_fails`, `LatticeShortcut.golay_covering_radius`,
`LatticeShortcut.decode_isGolay`, `LatticeShortcut.decoding_not_unique`.

### B9 The Q2 figure "22.9 %" is not reproducible

The follow-up report states that the alpha correction factor applied
multiplicatively to the muon gives a 22.9 % error.  No reading of the formulas
reproduces that number, and it does not appear in the accompanying script.  The
two analogues the script does compute, `(169/w)[1 − 2L/(3π)]` and
`(169/w)[1 − L²/(2π)]`, have errors `1.36357 %` and `0.0923070 %`.  Both are
worse than the uncorrected `169/w` (`0.0293757 %`), so the report's conclusion
stands, with the factor 46 and 3 rather than 780.  Proved:
`UBP.muonAnalog1_relErr`, `UBP.muonAnalog2_relErr`,
`UBP.alpha_correction_does_not_port`.

### B10 The monodromy increment is not a constant

For `M(z) = exp z · log z · φ`, continuing `log` once around the origin adds
`2πi`, so `M` gains `2πi·φ·exp z` — a function of the base point.  The quoted
`ΔM = 2πi·e·φ` is its value at `z = 1`; at `z = 0` the increment is `2πi·φ`.
The seed `e` therefore enters through the choice of base point, not through the
branch-cut structure, which reinforces B4.  Proved:
`UBP.monodromy_increment`, `UBP.monodromy_increment_at_one`,
`UBP.monodromy_increment_at_zero_ne`.

---

## C — Open, or classical-but-unavailable

### C1 Algebraic independence of `π` and `e` — **open**

The study's necessity/minimality argument needs "`e` is not derivable from `π`
(or `φ`)".  Over `ℚ` that is the algebraic independence of `π` and `e`, a
standard open problem: it is not even known whether `π + e` or `πe` is
irrational.  Stated as `UBP.AlgIndep_pi_e`, `UBP.Irrational_pi_mul_e`; not
proved, and not provable with current mathematics.

**Consequence for the study.**  The three-way irreducibility table is
established in two of its three rows (A8) and open in the third.  The claim
"the set `{π, φ, e}` is minimal" is therefore not established.

### C2 Irrationality of `ℳ = πφe`, of `w`, and of `L` — **open**

Immediate consequence of C1: nothing is known about the irrationality of the
central number of the whole framework.  Stated as `UBP.Irrational_monad`,
`UBP.Irrational_wobble`; the two are proved equivalent
(`irrational_monad_iff_irrational_wobble`), and transcendence of `ℳ` would
suffice (`monad_irrational_of_transcendental`).

The observer constant is better behaved: `Y` is irrational as soon as
Lindemann's theorem is granted (`UBP.Y_irrational`).

### C3 Lindemann's and Hermite's theorems — true, but not in this Mathlib

`Transcendental ℚ π` (Lindemann 1882) and `Transcendental ℚ (exp 1)`
(Hermite 1873) are classical.  The Mathlib version pinned by this project has
`irrational_pi` but not the transcendence statements, and this project adds no
axioms.  They are therefore carried as explicit hypotheses wherever needed
(`UBP.Lindemann`, `UBP.Hermite`; used in `UBP/SeedClasses.lean` and
`UBP.Y_irrational`).  Any result depending on them is flagged conditional.

---

## D — Claims that are not mathematical propositions

These are recorded here and deliberately not formalised.  They are not
criticised for being informal; they are simply outside what a proof assistant
can settle.

**D1 "Discovered identities" that restate a definition.**  `L/w = 1/13` and
`ℳ/13 = 1 + L` are true (A1) but contentless: `L` is *defined* as `w/13`.  They
are presented in the League-1 material as findings.

**D2 "The integers are structural, not fitted."**  The arithmetic of A9 is
verified; the attribution is not a theorem.  `137 = 220 − 83` is true of
infinitely many pairs, `21 = 24 − 3` holds whatever the 3 is taken to mean, and
nothing in the source material forces any of these decompositions.

**D3 "Zero free parameters."**  True of the baseline `α⁻¹ = 137 + L` and of
`m_μ/m_e = 169/w`.  Not true of the refinements: the rational coefficients
`2/3, 14/5, 1/2, 38/7, 31/11, 11/15, 3/5, 29/24` were selected by searching for
agreement with the measured values, so the 10⁻⁸ accuracies of A2 are fits, not
predictions.  The proton formula additionally carries the measured `1836` as an
input, so only the trailing digits are being produced.

**D4 The `10⁻¹²⁰` benchmark.**  `10⁻¹²⁰` is the traditional order-of-magnitude
placeholder for the vacuum-energy discrepancy, not a measurement with three
significant digits (the dark-energy density in Planck units is of order
`10⁻¹²³`).  Agreement to `0.4 %` with a one-significant-figure placeholder is
not a physical prediction, and "within observational uncertainty" has no
content here.

**D5 The redundancy test mixes changed seeds with unchanged integers.**  In the
rows `π·1·e`, `π·φ·2`, `3·(8/5)·2` the hull is 8, 10, 9 respectively, yet the
downstream constants `13` (in `L = w/13`) and `169 = 13²` are left untouched.
The test therefore measures the sensitivity of a fixed formula, not of a
consistently re-derived pipeline.  This is a limitation of the experiment; no
theorem can repair it.

**D6 The physical vocabulary.**  "Hull", "wobble", "sink leakage", "observer",
"coherence horizon", "matter crystallisation", "vacuum sea", "the seeds are
geometric generators of the substrate", the `S ↔ (P(S), F(S))` verser/fibre
reading, and the six criteria (irreducibility, sufficiency, necessity,
exactness, geometric meaning, minimality) are interpretations attached to
numbers and to code words.  They are namings, not derivations, and none of them
is contradicted or supported by anything in this repository.

**D8 Answers established by search.**  Q1's "no third correction term exists"
and Q4's original "brute-force over `q ≤ 200`" are conclusions of finite
searches over lists the reports do not fully specify (51 substrate primitives,
120 weight ratios).  A search over an enumerated list is not a statement about
all possible terms; the Q4 optimality claim, by contrast, *was* turned into a
theorem (A4b) because the family is affine in the coefficient.  Q3's three
candidate generating forms use coefficients `a₁, a₂` the report does not define,
so its three error figures cannot be checked at all.

**D7 The moonshine remark.**  `196884 − 196560 = 324 = 18²` is exact (A9).  The
inference from it to a "Monster connection" with the exponent 18 of the
League-3 formula is not a mathematical statement.

---

## Summary

* **Proved:** every numerical accuracy the study quotes for `α⁻¹`, the four mass
  ratios, `ρ_Λ` and the redundancy table; the hull `⌊πφe⌋ = 13`; the monodromy
  identity and the winding integral; the Golay/Leech structural arithmetic; the
  League-2 stability and threshold results, in stronger (universally quantified)
  form than the report's sampling; irrationality of all three seeds, with `e`
  proved from scratch; and the algebraic/transcendental separation results in
  two of their three rows.
* **Corrected:** ten specific errors, B1–B10 — a misprinted factorisation, a
  mislabelled "second order", an error figure off by 2.3×, an over-read
  monodromy identity, a wrong hull claim, a non-square square root, an
  over-general `k = 4` statement, a broken corrector, an unreproducible
  muon-correction figure, and a monodromy increment mistaken for a constant.
* **Not provable:** the minimality/necessity argument, which rests on the open
  algebraic independence of `π` and `e`, and with it the irrationality of `ℳ`,
  `w`, `L`.
* **Not mathematics:** the physical interpretation throughout, the "structural,
  not fitted" attribution, and the "zero free parameters" description of the
  fitted refinements.
