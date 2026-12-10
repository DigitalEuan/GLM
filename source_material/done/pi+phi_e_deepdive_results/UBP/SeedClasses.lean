import UBP.Seeds
import UBP.ExpIrrational

set_option autoImplicit false

/-!
# The "necessity" claim: are the three seeds irreducible to one another?

The study asserts a three-way classification

| seed | class | claim |
|---|---|---|
| `π` | transcendental (circular) | "cannot be derived from algebraic" |
| `e` | transcendental (exponential) | "cannot be derived from `π` or `φ`" |
| `φ` | algebraic (quadratic) | "cannot be derived from transcendentals" |

and concludes that the set `{π, φ, e}` is minimal and irreducible.

**What is proved here, unconditionally.**

* `phi_isAlgebraic`, `phi_sq` : `φ` is algebraic over `ℚ`, a root of `X² − X − 1`.
* `phi_irrational`, `pi_irrational'` : `φ` and `π` are irrational (Mathlib).
* `eSeed_irrational` : `e` is irrational.  Mathlib does not have this, so it is
  proved from scratch in `UBP/ExpIrrational.lean` (Euler's factorial argument).
* `seeds_irrational` : all three seeds are irrational, unconditionally.
* `seeds_distinct` : the three seeds are pairwise different numbers.
* `phi_not_ratFunc_of_transcendental` : **if** `x` is transcendental over `ℚ`
  then `φ` is not a rational function of `x` with rational coefficients.  With
  Lindemann's theorem (`π` transcendental) this gives the third row of the table
  for `x = π`, and with Hermite's theorem (`e` transcendental) for `x = e`.
* `transcendental_not_ratFunc_of_algebraic` : **if** `x` is transcendental over
  `ℚ` then `x` is not a rational function of `φ`; this gives the first row.

**What is only conditional.**  The transcendence of `π` (Lindemann 1882) and of
`e` (Hermite 1873) are classical theorems but are *not* in the Mathlib version
this project builds against, and this project does not add axioms.  They
therefore appear as explicit hypotheses `Transcendental ℚ π`,
`Transcendental ℚ (exp 1)` wherever they are needed, and every statement using
them is flagged conditional.

**What is open, i.e. not provable today by anyone.**  The second row of the
table — "`e` cannot be derived from `π` or `φ`" — is *not known*.  It amounts to
the algebraic independence of `π` and `e` over `ℚ`, one of the standard open
problems of transcendence theory: it is not even known whether `π + e` or `πe`
is irrational.  Consequently the study's "necessity/minimality" argument is not
established mathematics; see `UBP/OpenClaims.lean` and `docs/VERDICTS.md`.
-/

namespace UBP

open Real Polynomial

/-! ## `φ` is algebraic of degree two -/

theorem phi_sq : phi ^ 2 = phi + 1 := Real.goldenRatio_sq

theorem phi_isAlgebraic : IsAlgebraic ℚ phi := by
  refine ⟨X ^ 2 - X - 1, ?_, ?_⟩
  · intro h
    have := congrArg (Polynomial.coeff · 2) h
    simp [Polynomial.coeff_sub, Polynomial.coeff_one, Polynomial.coeff_X] at this
  · simp [phi, Polynomial.aeval_def]

theorem phi_irrational : Irrational phi := Real.goldenRatio_irrational

theorem pi_irrational' : Irrational Real.pi := irrational_pi

/-- The exponential seed is irrational; proved in `UBP/ExpIrrational.lean`. -/
theorem eSeed_irrational : Irrational eSeed := exp_one_irrational

/-- All three seeds are irrational, with no hypotheses. -/
theorem seeds_irrational : Irrational phi ∧ Irrational eSeed ∧ Irrational Real.pi :=
  ⟨phi_irrational, eSeed_irrational, pi_irrational'⟩

/-! ## The three seeds are distinct -/

theorem seeds_distinct : phi < eSeed ∧ eSeed < Real.pi := by
  constructor
  · have h1 := phi_enc.2
    have h2 := eSeed_enc.1
    norm_num at h1 h2
    linarith
  · have h1 := eSeed_enc.2
    have h2 := pi_enc.1
    norm_num at h1 h2
    linarith

/-! ## No rational function of one seed produces another

The two directions below are the precise content of the table's first and third
rows.  Both are stated for an arbitrary transcendental `x`, so they apply to `π`
and to `e` as soon as the classical transcendence theorems are supplied. -/

/-- Evaluating a rational polynomial at an algebraic number gives an algebraic
number. -/
theorem isAlgebraic_aeval_phi (p : Polynomial ℚ) : IsAlgebraic ℚ (aeval phi p) := by
  rw [isAlgebraic_iff_isIntegral]
  have hint : IsIntegral ℚ phi := phi_isAlgebraic.isIntegral
  refine IsIntegral.of_mem_of_fg (Algebra.adjoin ℚ ({phi} : Set ℝ))
    hint.fg_adjoin_singleton _ ?_
  exact Polynomial.aeval_mem_adjoin_singleton ℚ phi

/-- **A transcendental number is not a rational function of `φ`.**  In
particular, granting Lindemann's theorem, `π` is not obtainable from `φ` by
rational arithmetic; likewise for `e`, granting Hermite's. -/
theorem transcendental_not_ratFunc_of_algebraic {x : ℝ} (hx : Transcendental ℚ x)
    (p q : Polynomial ℚ) : x ≠ aeval phi p / aeval phi q := by
  intro hxe
  refine hx ?_
  rw [hxe, div_eq_mul_inv]
  exact (isAlgebraic_aeval_phi p).mul (isAlgebraic_aeval_phi q).inv

/-- If `s : ℚ` satisfies `s² = 5` we have a contradiction: `√5` is irrational. -/
theorem no_rational_sqrt_five (s : ℚ) : s ^ 2 ≠ 5 := by
  intro hs
  have h5 : Irrational (Real.sqrt 5) := (Nat.prime_five).irrational_sqrt
  have : Real.sqrt 5 = |(s : ℝ)| := by
    have : ((s : ℝ)) ^ 2 = 5 := by exact_mod_cast congrArg (fun t : ℚ => (t : ℝ)) hs
    rw [← this, Real.sqrt_sq_eq_abs]
  rw [this] at h5
  exact h5 ⟨|s|, by push_cast; ring⟩

/-- **`φ` is not a rational function of a transcendental number.**  If `x` is
transcendental over `ℚ` then no ratio of rational polynomials in `x` equals `φ`.
Granting Lindemann's theorem this is the study's third row for `x = π`. -/
theorem phi_not_ratFunc_of_transcendental {x : ℝ} (hx : Transcendental ℚ x)
    (p q : Polynomial ℚ) (hq : aeval x q ≠ 0) : phi ≠ aeval x p / aeval x q := by
  intro hphi
  -- `p² − p q − q²` vanishes at the transcendental `x`, hence is the zero polynomial
  have hqne : q ≠ 0 := by
    intro h; apply hq; simp [h]
  have hkey : aeval x (p ^ 2 - p * q - q ^ 2) = 0 := by
    have hp : aeval x p = phi * aeval x q := by
      field_simp at hphi
      linarith [hphi]
    have := phi_sq
    simp only [map_sub, map_mul, map_pow, hp]
    nlinarith [this]
  have hzero : p ^ 2 - p * q - q ^ 2 = 0 := by
    by_contra hne
    exact hx ⟨p ^ 2 - p * q - q ^ 2, hne, hkey⟩
  -- evaluate the polynomial identity at a rational point where `q` does not vanish
  obtain ⟨t, ht⟩ : ∃ t : ℚ, q.eval t ≠ 0 := by
    by_contra hall
    push_neg at hall
    exact hqne (Polynomial.funext (fun t => by simp [hall t]))
  have hval : (p.eval t) ^ 2 - (p.eval t) * (q.eval t) - (q.eval t) ^ 2 = 0 := by
    have := congrArg (Polynomial.eval t) hzero
    simpa using this
  -- so `r = p(t)/q(t)` is a rational root of `X² − X − 1`, which is impossible
  set r : ℚ := p.eval t / q.eval t with hr
  have hr2 : r ^ 2 - r - 1 = 0 := by
    rw [hr]
    field_simp
    linear_combination hval
  have : (2 * r - 1) ^ 2 = 5 := by nlinarith [hr2]
  exact no_rational_sqrt_five (2 * r - 1) this

end UBP
