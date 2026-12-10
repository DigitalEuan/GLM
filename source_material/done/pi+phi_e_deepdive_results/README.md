This project was edited by [Aristotle](https://aristotle.harmonic.fun).

To cite Aristotle:
- Tag @Aristotle-Harmonic on GitHub PRs/issues
- Add as co-author to commits:
```
Co-authored-by: Aristotle (Harmonic) <aristotle-harmonic@harmonic.fun>
```

# UBP Constants Study — a machine-checked audit

A formal, Lean 4 audit of the Universal Binary Principle (UBP) constants study:
the claim that **π, φ, e** act as geometric "seeds" from which the physical
constants of the framework are projected.

Every numerical claim of the study has been restated in Lean and either
**proved**, **corrected**, or **classified as unprovable**.  The whole
development compiles with no `sorry`, no new `axiom`, and depends only on Lean's
three standard axioms (`propext`, `Classical.choice`, `Quot.sound`).

The single most important document here is **[`docs/VERDICTS.md`](docs/VERDICTS.md)**:
a claim-by-claim ledger with four groups —

* **A. Verified** — the machine agrees with the study (all quoted accuracies for
  `α⁻¹`, the mass ratios, `ρ_Λ`, the redundancy table, the League-2
  perturbation results, the monodromy identity, the structural arithmetic);
* **B. Corrected** — ten specific errors in the source documents, each with a
  proved correction;
* **C. Open** — statements that are genuine mathematics but that nobody can
  prove today (chiefly the algebraic independence of `π` and `e`, on which the
  study's minimality argument rests), plus two classical theorems the pinned
  Mathlib does not carry;
* **D. Not mathematics** — the physical interpretation, which a proof assistant
  can neither support nor refute.

The audit is also available **from code**: `scripts/ubp_unified_v5.py` (version
5.5.0) is a refined edition of the study's own unified script — same file name,
same public API, same command-line interface — with a new audit layer that
recomputes every certified number in exact rational arithmetic and checks it
against the interval its Lean proof certifies.  `--audit` prints the ledger,
`--evidence` prints the bit-score table, and `--test` runs 196 checks.  See
[`scripts/README.md`](scripts/README.md) and, for everything that could *not* be
carried over, [`docs/V5_EXCLUSIONS.md`](docs/V5_EXCLUSIONS.md).

There is also a **first-principles sub-study** in
**[`FirstPrinciples/`](FirstPrinciples/)**, which asks a different question:
starting from "there is a binary distinction and it can be toggled", what is
*forced*, what is *chosen*, and what has to be brought in from outside?  Its
ordered list of 37 machine-checked findings is
[`FirstPrinciples/FINDINGS.md`](FirstPrinciples/FINDINGS.md).

A third sub-study, **[`Projection/`](Projection/)**, asks *where each seed is
allowed to enter*.  Its headline is a constraint rather than a computation: a
linear map of finite order has only roots of unity as eigenvalues, so **no finite
symmetry group — Golay, Leech, `M₂₄`, `Co₀` — can produce a transcendental
invariant**, and for a lattice the exclusion of `π` and `e` is unconditional.
`φ`, by contrast, *is* a character value of a finite symmetry (the trace of a
rotation of order 10) and lies in a cyclotomic field.  The sub-study also proves
that the two projections the framework relies on — the trace on `SL(2,ℤ)` and
the hull `⌊·⌋` over 13 — are lossy, that `φ` is the smallest *quadratic* Pisot
number but not the smallest Pisot number (the plastic number is smaller), that
the coherence quantum `Q` is a gauge choice rather than an observable, and it
scores the numerical fits in bits.  Its ordered list of findings is
[`Projection/FINDINGS.md`](Projection/FINDINGS.md).

---

## Headline outcome

**What survives.**  The arithmetic of the study is sound.  `⌊πφe⌋ = 13` is
correct; every accuracy figure quoted for `α⁻¹`, `m_μ/m_e`, `m_p/m_e`,
`m_τ/m_e`, `ρ_Λ` and the seed-replacement table is confirmed to the digits
quoted, from rigorous 18-digit interval enclosures of `π, φ, e`.  The
sensitivity conclusion of the redundancy test holds: the muon formula collapses
(51 %, 391 %, 320 % errors) when `φ`, `e` or `π` is replaced, while `α⁻¹` barely
moves because the integer 137 dominates.  The League-2 coding-theory results are
not merely reproduced but strengthened: vacuum stability under ≤ 3 bit flips and
the 12-bit matter threshold are proved for **all** error patterns, where the
report sampled.

**What breaks.**  Ten concrete errors (B1–B10 in the verdicts document),
including a misprinted factorisation in League 1, a "second-order" term that is
actually linear because `w = 13L`, a League-3 error figure off by a factor 2.3
(a dex residual printed as a percentage), a wrong claim that replacing `π` by 3
shifts the hull, `√196560 = 443` for a number that is not a square, and an
unreproducible "22.9 %" in the follow-up report, and a monodromy increment that
is a function of the base point rather than the quoted constant.

One claim was strengthened rather than corrected: the follow-up report checks by
brute force that `31/11` is the best coefficient in the rank-3 `α⁻¹` formula
among rationals of denominator up to 200.  Because the formula is affine in that
coefficient, this is proved here for **all** denominators up to 8000.

**What cannot be settled.**  The framework's *necessity* argument.  "`e` cannot
be derived from `π` or `φ`" is the algebraic independence of `π` and `e` over
`ℚ` — an open problem; it is not even known whether `πe` is irrational, so the
irrationality of the central number `ℳ = πφe` (and hence of `w` and `L`) is
open too.  Two of the three rows of the study's irreducibility table *are*
proved here; the third is not, and cannot be with current mathematics.

**What was never a mathematical claim.**  "Structural, not fitted"; "zero free
parameters" (true of the baseline `137 + L`, false of the refinements, whose
rational coefficients were selected by fitting); and the entire physical
vocabulary — hull, wobble, leakage, observer, coherence horizon.

---

## Repository layout

```
.
├── README.md                     ← this file
├── docs/
│   ├── VERDICTS.md               ← the claim-by-claim ledger (start here)
│   └── V5_EXCLUSIONS.md          ← what did not fit into the refined script, and why
├── scripts/
│   ├── README.md                 ← usage guide for the refined script
│   └── ubp_unified_v5.py         ← v5.5.0, audit-aligned (same API as the original)
├── FirstPrinciples/              ← the first-principles sub-study (own README + FINDINGS)
├── Projection/                   ← the projection / layer sub-study (own README + FINDINGS)
├── UBP/                          ← the audit itself
│   ├── Enclosure.lean            verified interval arithmetic (Enc x l u)
│   ├── Seeds.lean                π, φ, e, ℳ, w, L, Y and their enclosures; ⌊ℳ⌋ = 13
│   ├── ExpIrrational.lean        Euler's theorem: e is irrational (proved from scratch)
│   ├── Alpha.lean                League 1 — α⁻¹, the four formulas, the misprint
│   ├── Masses.lean               muon / proton / tau mass ratios
│   ├── OpenQuestions.lean        the League-1 follow-up report; optimality of 31/11
│   ├── League2.lean              League 2 — Golay perturbation, thresholds, NRCI horizon
│   ├── Cosmology.lean            League 3 — ρ_Λ = 36·Y¹⁸/K²¹ and the error-figure correction
│   ├── Monodromy.lean            League 4 — ΔM = 2i·ℳ, ∮dz/z = 2πi, and genericity
│   ├── Redundancy.lean           the seed-replacement table, row by row
│   ├── SeedClasses.lean          algebraic vs transcendental: the irreducibility table
│   ├── Structural.lean           the structural integers 13, 137, 169, 196560, …
│   ├── OpenClaims.lean           the ledger of open / unavailable claims (stated, not asserted)
│   ├── Bridge.lean               identification with the vendored developments
│   ├── All.lean                  aggregate import + #print axioms audit
│   └── Vendor/                   earlier Lean developments supplied with the study,
│                                 lightly adapted so they compile and can be cited
├── archive/
│   ├── ORIGINAL_README.md        the study's own README, unmodified
│   ├── docs/                     the League 1–4 reports and the League-1
│                                 follow-up, unmodified
│   ├── scripts/                  the study's Python scripts, unmodified
│   └── data/                     the original `data/` folder: Lean files, Python,
│                                 JSON results and the deepdive text
├── RequestProject/Main.lean       project scaffolding (shared Lean options)
├── lakefile.toml, lean-toolchain, lake-manifest.json
└── ubp-constants-study.zip       the original upload, untouched
```

### The vendored modules (`UBP/Vendor/`)

These come from the Lean files supplied in the study's `data/` folder.  They are
kept because the audit builds on them rather than duplicating them:

| module | content |
|---|---|
| `GrayCode.lean` | bit/popcount toolkit used throughout |
| `Golay.lean` | the extended binary Golay code `[24,12,8]` as 24-bit words; GF(2) linearity |
| `GolayWeights.lean` | exhaustive weight enumerator `{0:1, 8:759, 12:2576, 16:759, 24:1}`, minimum distance 8 |
| `Decoder.lean` | complete syndrome decoder, covering radius 4; why the substrate's weight-≤3 corrector fails |
| `Leech.lean` | Leech-lattice vectors from Golay codewords, minimal norm, kissing-sphere steps |
| `Lightspeed.lean`, `SubstrateConstants.lean` | the "alignment points" P1–P8 and the SI dimensional analysis |
| `ObserverY.lean` | the observer quantum `Y`, symmetry tax, NRCI ladder, and a calibrated budget that makes the ladder informative |
| `GLM.lean`, `GLM2.lean`, `GLM3.lean` | the Geometric Language Machine developments; GLM-3 carries the `Λ/2Λ` quadratic-space count, the extraspecial group `2^(1+24)`, the class census and the Griess ledger used by `Structural.lean` |
| `Main.lean` | the study's original verified core (NRCI, octad norm, kissing number).  This is the one module that uses `native_decide` (compiler-trusted evaluation); nothing in the audit depends on it |

`UBP/Bridge.lean` proves that the constants defined in `UBP/Seeds.lean` are
*definitionally the same numbers* as the vendored developments use, so the two
sets of results compose instead of merely agreeing.

---

## Building and reproducing

Requirements: [`elan`](https://github.com/leanprover/elan) (the toolchain is
pinned in `lean-toolchain`; Mathlib is pinned in `lake-manifest.json`).

```bash
lake exe cache get      # fetch prebuilt Mathlib artifacts (recommended)
lake build              # builds UBP and RequestProject
```

A successful build **is** the verification: the numerical claims are theorems,
so if a digit were wrong the build would fail.

To see the axiom audit, build `UBP.All`; it ends with `#print axioms` for every
headline result and prints, for each, only

```
'UBP.…' depends on axioms: [propext, Classical.choice, Quot.sound]
```

To confirm nothing is assumed or postponed:

```bash
grep -rn "sorry\|admit\|^axiom " UBP/     # only prose mentions, no declarations
```

---

## How the numerical claims are checked

Nothing is evaluated in floating point.  `UBP/Enclosure.lean` defines

```lean
def Enc (x : ℝ) (l u : ℚ) : Prop := (l : ℝ) ≤ x ∧ x ≤ (u : ℝ)
```

and provides addition, subtraction, multiplication, division, inversion and
powers of enclosures, with all endpoint arithmetic in `ℚ`, where `norm_num`
decides everything.  Starting from 18-digit rational enclosures of `π` and `e`
(Mathlib's `Real.pi_gt_d20`, `Real.pi_lt_d20` and `Real.exp_one_near_20`) and a
proved enclosure of `√5`, every quantity in the study — `ℳ`, `w`, `L`, `Y`, each
`α⁻¹` variant, each mass ratio, `ρ_Λ` — is enclosed, and each quoted accuracy is
stated as an enclosure of the relative error

```lean
noncomputable def relErr (pred : ℝ) (target : ℚ) : ℝ := |pred - (target:ℝ)| / (target:ℝ)
```

against the CODATA-2022 benchmark the study itself uses.

The combinatorial claims (League 2, the Golay/Leech structure) are decided by
exhaustive kernel computation over the 4096 codewords and the 4096 syndromes,
with no `native_decide` anywhere in `UBP/` outside the vendored `Vendor/Main.lean`, which the audit does not import.

---

## Reading guide

* Want the verdicts?  `docs/VERDICTS.md`.
* Want the numbers?  `UBP/Alpha.lean`, `UBP/Masses.lean`, `UBP/Cosmology.lean`,
  `UBP/Redundancy.lean` — each has a module docstring stating what is proved and
  what is *not* established by proving it.
* Want the honest limits?  `UBP/OpenClaims.lean`.
* Want the original material?  `archive/` is unmodified.

---

## Credits and provenance

* **UBP framework and the constants study**, including the League 1–4 reports,
  the Python scripts and the Lean files in `archive/data/`: the study's author.
* **The `S ↔ (P(S), F(S))` verser/fibre framework**: credited in the original
  README to Angelo Kapantais, Soul Hash.
* **This audit** (`UBP/`, `docs/VERDICTS.md`): formalisation, corrections and
  classification, built on the vendored Lean files supplied with the study.

Original licensing note, retained from the study: *for academic research
purposes.*

This project was edited by [Aristotle](https://aristotle.harmonic.fun).
To cite Aristotle: tag @Aristotle-Harmonic on GitHub PRs/issues, or add as a
commit co-author:

```
Co-authored-by: Aristotle (Harmonic) <aristotle-harmonic@harmonic.fun>
```
