module

public import Mathlib

/-!
# Exact arithmetic: the finite laws the exact instruments rest on

The formal half of `studies/EXACT_ARITHMETIC_STUDY.md` §5, written for the
supplied item `exact_arithmetic_study`
(`source_material/ToDo/exact_arithmetic_study`, the owner's Exact-Arithmetic
Visibility Study of 2 December 2026). Every claim is finite and arithmetical:
it is stated over `ℚ`, with no float and no real analysis, so that the exact
route's instruments rest on proofs rather than on digits.

The six claims, in the order §5 states them:

* **The multiplier law.** `multiplier_law`: for `x, a, η : ℚ` and the step
  `x_{t+1} = x_t − η·(a·x_t)`, induction gives `x_t = (1 − η·a)^t · x₀` for
  every `t`.
* **The threshold.** `gd_threshold`: for `a > 0` and `η > 0`,
  `|1 − η·a| < 1 ↔ η·a < 2`; and `boundary_multiplier`: at `η·a = 2` the
  multiplier is exactly `−1`, so the iteration neither converges nor diverges —
  the boundary the float route loses.
* **The replicator odds law.** `replicator_odds`: the odds are multiplied by
  `f₁/f₂` at every step, so `odds_t = odds_0·(f₁/f₂)^t`; `share_between`
  (one step) and `share_no_absorption` (every `t`): with `0 < x₀ < 1` and
  positive fitnesses, `0 < x_t < 1` for every `t`, so no absorbing state
  exists.
* **The telescoping conservation.** `telescoping_zero`: the differences of a
  piecewise-affine correction over a finite cell ring sum to zero;
  `mass_identity`: a step that adds only such differences leaves `Σu`
  unchanged — identically, not approximately.
* **The aperiodicity core.** `aperiodicity_den`: for `x = p/q` in lowest terms
  with `q` odd, `4·x·(1−x)` has denominator `q²` exactly — the arithmetic
  behind the denominator-growth certificate and the +2-bits-per-step cost
  boundary. The statement is taken on `0 < p < q`, the interval `(0,1)` the
  logistic certificate runs on.
* **The clean case.** `half_never_converges`: for `η·a = 1/2` and `x₀ ≠ c`,
  `x_t − c = (1/2)^t·(x₀ − c) ≠ 0` for every `t` — exact non-convergence, the
  third meaning of "converged".

No `sorry`, no `axiom`, no `native_decide`: every statement is proved from
`Mathlib`'s ordered-field, sum and gcd lemmas. `lake build` remains the
owner's check (`scripts/rebuild_lean.sh`); the round checks this file
statically with `python3 -m glm_universal.lean_check`.

Created 6 December 2026 (the Lean obligations of §5 of
`studies/EXACT_ARITHMETIC_STUDY.md`, taken from the supplied item
`exact_arithmetic_study`). Last altered 6 December 2026 (review: the unused
step lemma and two hand-rolled coprime lemmas cut in favour of
`Nat.coprime_two_left`, `Nat.odd_iff`, `Nat.coprime_mul_iff_right` and
`Nat.Coprime.pow_left`; `gd_threshold` reads the lower bound instead of the
upper; the three `rfl` base cases, which do not hold up to definitional
equality on `ℚ`, are `simp`).
-/

@[expose] public section

namespace GLM.ExactArithmetic

/-! ## 1. The multiplier law -/

/-- One step of gradient descent on `a·x²/2`: `x ↦ x − η·(a·x)`. -/
def multiplierStep (η a x : ℚ) : ℚ := x - η * (a * x)

/-- `multiplierRun η a t x₀` is `t` steps of `multiplierStep` from `x₀`. -/
def multiplierRun (η a : ℚ) : ℕ → ℚ → ℚ
  | 0, x => x
  | t + 1, x => multiplierStep η a (multiplierRun η a t x)

/-- **The multiplier law.** `t` steps of the iteration are multiplication by
`(1 − η·a)^t`. -/
theorem multiplier_law (η a x₀ : ℚ) (t : ℕ) :
    multiplierRun η a t x₀ = (1 - η * a) ^ t * x₀ := by
  induction t with
  | zero => simp
  | succ t ih =>
    simp only [multiplierRun, multiplierStep, ih, pow_succ]
    ring

/-! ## 2. The threshold -/

/-- **The threshold.** The multiplier is inside the unit disc exactly while
`η·a < 2`. -/
theorem gd_threshold (a η : ℚ) (ha : 0 < a) (hη : 0 < η) :
    |1 - η * a| < 1 ↔ η * a < 2 := by
  have hm : 0 < η * a := mul_pos hη ha
  rw [abs_lt]
  constructor
  · intro h
    linarith [h.1]
  · intro h
    exact ⟨by linarith, by linarith⟩

/-- **The boundary.** At `η·a = 2` the multiplier is exactly `−1`: the
iteration is a reflection, so it neither converges nor diverges. -/
theorem boundary_multiplier (a η : ℚ) (h : η * a = 2) : 1 - η * a = -1 := by
  linarith

/-! ## 3. The replicator odds law -/

/-- One step of the odds: multiplied by the fitness ratio `f₁/f₂`. -/
def oddsStep (f₁ f₂ o : ℚ) : ℚ := o * (f₁ / f₂)

/-- `oddsRun f₁ f₂ t o₀` is `t` steps of `oddsStep` from `o₀`. -/
def oddsRun (f₁ f₂ : ℚ) : ℕ → ℚ → ℚ
  | 0, o => o
  | t + 1, o => oddsStep f₁ f₂ (oddsRun f₁ f₂ t o)

/-- **The replicator odds law.** The odds are the initial odds times the
fitness ratio to the power `t`. -/
theorem replicator_odds (f₁ f₂ o₀ : ℚ) (t : ℕ) :
    oddsRun f₁ f₂ t o₀ = o₀ * (f₁ / f₂) ^ t := by
  induction t with
  | zero => simp
  | succ t ih =>
    simp only [oddsRun, oddsStep, ih, pow_succ]
    ring

/-- One step of the share `x = o/(1+o)` under mutation-free selection. -/
def shareStep (f₁ f₂ x : ℚ) : ℚ := x * f₁ / (x * f₁ + (1 - x) * f₂)

/-- `shareRun f₁ f₂ t x₀` is `t` steps of `shareStep` from `x₀`. -/
def shareRun (f₁ f₂ : ℚ) : ℕ → ℚ → ℚ
  | 0, x => x
  | t + 1, x => shareStep f₁ f₂ (shareRun f₁ f₂ t x)

/-- **One step keeps the share strictly inside `(0,1)`.** -/
theorem share_between (f₁ f₂ x : ℚ) (h₁ : 0 < f₁) (h₂ : 0 < f₂)
    (h0 : 0 < x) (h1 : x < 1) :
    0 < shareStep f₁ f₂ x ∧ shareStep f₁ f₂ x < 1 := by
  have ha : 0 < x * f₁ := mul_pos h0 h₁
  have hb : 0 < (1 - x) * f₂ := mul_pos (by linarith) h₂
  have hden : 0 < x * f₁ + (1 - x) * f₂ := add_pos ha hb
  constructor
  · simp only [shareStep]
    exact div_pos ha hden
  · simp only [shareStep]
    rw [div_lt_one hden]
    linarith

/-- **No absorbing state exists.** With positive fitnesses and a share
strictly inside `(0,1)`, every later share is strictly inside `(0,1)`: the
replicator never reaches `0` or `1` in finite time. -/
theorem share_no_absorption (f₁ f₂ x₀ : ℚ) (h₁ : 0 < f₁) (h₂ : 0 < f₂)
    (h0 : 0 < x₀) (h1 : x₀ < 1) (t : ℕ) :
    0 < shareRun f₁ f₂ t x₀ ∧ shareRun f₁ f₂ t x₀ < 1 := by
  induction t with
  | zero => exact ⟨h0, h1⟩
  | succ t ih =>
    exact share_between f₁ f₂ (shareRun f₁ f₂ t x₀) h₁ h₂ ih.1 ih.2

/-! ## 4. The telescoping conservation -/

/-- **The differences around a finite cell ring sum to zero.** The correction
moves mass from cell to cell around a ring `σ`; the differences are a
telescoping sum and vanish identically. -/
theorem telescoping_zero {α : Type*} [Fintype α] (σ : Equiv.Perm α) (u : α → ℚ) :
    ∑ i, (u (σ i) - u i) = 0 := by
  rw [Finset.sum_sub_distrib, Equiv.sum_comp σ u, sub_self]

/-- **The conservation identity.** A step that adds only a piecewise-affine
correction's differences leaves the total mass unchanged — the `Σu_{t+1} =
Σu_t` of the exact instrument, exactly and not approximately. -/
theorem mass_identity {α : Type*} [Fintype α] (σ : Equiv.Perm α) (u w : α → ℚ) :
    (∑ i, (u i + (w (σ i) - w i))) = ∑ i, u i := by
  rw [Finset.sum_add_distrib, telescoping_zero σ w, add_zero]

/-! ## 5. The aperiodicity core -/

/-- **The aperiodicity core.** For `x = p/q` in lowest terms, `0 < p < q` and
`q` odd, the image `4·x·(1−x)` has denominator `q²` exactly: the reduced
denominator squares at every step, so the denominator's bits double. -/
theorem aperiodicity_den (p q : ℕ) (hp : 0 < p) (hpq : p < q)
    (hodd : q % 2 = 1) (hc : Nat.Coprime p q) :
    ((4 * (p : ℚ) / q) * (1 - (p : ℚ) / q)).den = q * q := by
  have hle : p ≤ q := Nat.le_of_lt hpq
  have hqpos : 0 < q := Nat.lt_trans hp hpq
  have hnum : (((4 * p * (q - p) : ℕ) : ℤ) : ℚ) = 4 * (p : ℚ) * ((q : ℚ) - (p : ℚ)) := by
    push_cast [Nat.cast_sub hle]
    ring
  have hden : (((q * q : ℕ) : ℤ) : ℚ) = (q : ℚ) * (q : ℚ) := by
    push_cast
    ring
  have hval : (4 * (p : ℚ) / q) * (1 - (p : ℚ) / q)
      = (((4 * p * (q - p) : ℕ) : ℤ) : ℚ) / (((q * q : ℕ) : ℤ) : ℚ) := by
    rw [hnum, hden]
    have hq0 : (q : ℚ) ≠ 0 := by
      have hq : (0 : ℚ) < q := by exact_mod_cast hqpos
      exact ne_of_gt hq
    field_simp
    ring
  have hqqpos : (0 : ℤ) < ((q * q : ℕ) : ℤ) := by
    have hq2 : 0 < q * q := Nat.mul_pos hqpos hqpos
    exact_mod_cast hq2
  -- `q` is odd, so `2`, `4` and `q − p` are all coprime with `q`; the product
  -- `4·p·(q−p)` is therefore coprime with `q²`, and the reduction leaves `q²`.
  have h2 : Nat.Coprime 2 q := Nat.coprime_two_left.mpr (Nat.odd_iff.mpr hodd)
  have h4 : Nat.Coprime 4 q := by
    rw [show (4 : ℕ) = 2 ^ 2 by norm_num]
    exact h2.pow_left 2
  have hsub : Nat.Coprime (q - p) q := (Nat.coprime_self_sub_left hle).mpr hc
  have hcopNat : Nat.Coprime (4 * p * (q - p)) (q * q) := by
    have h4q : Nat.Coprime 4 (q * q) := Nat.coprime_mul_iff_right.mpr ⟨h4, h4⟩
    have hpq : Nat.Coprime p (q * q) := Nat.coprime_mul_iff_right.mpr ⟨hc, hc⟩
    have hsq : Nat.Coprime (q - p) (q * q) := Nat.coprime_mul_iff_right.mpr ⟨hsub, hsub⟩
    exact Nat.coprime_mul_iff_left.mpr ⟨Nat.coprime_mul_iff_left.mpr ⟨h4q, hpq⟩, hsq⟩
  have hcop : Nat.Coprime (((4 * p * (q - p) : ℕ) : ℤ)).natAbs
      (((q * q : ℕ) : ℤ)).natAbs := by
    simpa using hcopNat
  have hmain := Rat.den_div_eq_of_coprime
    (a := ((4 * p * (q - p) : ℕ) : ℤ)) (b := ((q * q : ℕ) : ℤ)) hqqpos hcop
  rw [hval]
  exact_mod_cast hmain

/-! ## 6. The clean case -/

/-- One step of the correction toward `c`: `x ↦ x − η·a·(x − c)`. -/
def towardStep (η a c x : ℚ) : ℚ := x - η * a * (x - c)

/-- `towardRun η a c t x₀` is `t` steps of `towardStep` from `x₀`. -/
def towardRun (η a c : ℚ) : ℕ → ℚ → ℚ
  | 0, x => x
  | t + 1, x => towardStep η a c (towardRun η a c t x)

/-- The step multiplies the deviation from `c` by `1 − η·a`. -/
theorem towardStep_deviation (η a c x : ℚ) :
    towardStep η a c x - c = (1 - η * a) * (x - c) := by
  simp only [towardStep]
  ring

/-- **The deviation law.** The deviation from `c` is multiplied by
`(1 − η·a)^t`. -/
theorem toward_deviation (η a c x₀ : ℚ) (t : ℕ) :
    towardRun η a c t x₀ - c = (1 - η * a) ^ t * (x₀ - c) := by
  induction t with
  | zero => simp
  | succ t ih =>
    simp only [towardRun]
    rw [towardStep_deviation, ih, pow_succ]
    ring

/-- **The clean case.** At `η·a = 1/2` the deviation is halved at every step,
so a start away from `c` never reaches `c`: exact non-convergence. -/
theorem half_never_converges (c x₀ : ℚ) (h : x₀ ≠ c) (t : ℕ) :
    towardRun (1 / 2) 1 c t x₀ ≠ c := by
  intro hc
  have hdev := toward_deviation (1 / 2) 1 c x₀ t
  rw [hc, sub_self] at hdev
  have hbase : (1 - 1 / 2 * 1 : ℚ) = 1 / 2 := by norm_num
  rw [hbase] at hdev
  have hpos : (0 : ℚ) < (1 / 2) ^ t := by positivity
  have hzero : (1 / 2 : ℚ) ^ t * (x₀ - c) = 0 := hdev.symm
  have hx : x₀ - c = 0 := (mul_eq_zero.mp hzero).resolve_left (ne_of_gt hpos)
  exact h (sub_eq_zero.mp hx)

end GLM.ExactArithmetic
