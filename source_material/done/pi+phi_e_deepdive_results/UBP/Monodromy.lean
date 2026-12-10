import UBP.Seeds

set_option autoImplicit false

/-!
# League 4: the EML branch cut and the monodromy constant

The League-4 report studies `M(z) = exp(z) · ln(z) · φ` continued once around the
unit circle and concludes

```
  ΔM = 2πi · e · φ = 2i · ℳ ,      |ΔM| = 2ℳ ,      winding number = 1 .
```

**Proved here.**

* `monodromy_eq_two_I_monad` : `2πi·e·φ = 2i·ℳ` — an exact identity in `ℂ`.
* `abs_monodromy` : `|2πi·e·φ| = 2ℳ`.
* `eml_monodromy` : for `eml(z,z) = exp z − ln z` the increment is `−2πi`.
* `winding_one` : `∮_{|z|=1} dz/z = 2πi`, the analytic content of "the branch
  cut of `ln` contributes winding number one" (Mathlib's Cauchy theory).
* `winding_n` : `∮_{|z|=1} n/z dz = 2πi·n`, the `n`-fold version.
* `pi_eq_abs_im_log_neg_one` : the report's `π = |Im(log(−1))|`.

**A second over-reading.**  The increment is not a constant.  Continuing `log`
once around the origin adds `2πi`, so `M` gains `2πi·φ·exp z`
(`monodromy_increment`), which depends on the base point: the quoted
`ΔM = 2πi·e·φ` is its value at `z = 1` (`monodromy_increment_at_one`), and at
`z = 0` it is `2πi·φ`, a different number (`monodromy_increment_at_zero_ne`).
The seed `e` enters through the choice of base point, not through the branch
cut.

**What the identity does and does not say.**  `2πi·e·φ = 2i·(πφe)` is true by
commutativity of multiplication: it holds for *any* three numbers in place of
`π, φ, e` — `2πi·a·b = 2i·(π a b)`.  So the appearance of "all three generators"
in the monodromy constant, and its equality with "twice the triadic monad", is
an artefact of writing `ℳ` for the product `π·φ·e` and of the `2π` in Cauchy's
formula; it is not evidence that the monad governs the branch structure
(`monodromy_identity_is_generic`).

**Not formalised.**  The report's table "winding number = α for `M(z)=exp(z)zᵅφ`,
α = 0,…,13" is not a theorem for non-integer `α`, and for integer `α = n` the
winding number is `n` for the trivial reason that `zⁿ` winds `n` times; the
identification of `n = 13` with `⌊πφe⌋` is a numerological pairing, not a
derivation.
-/

namespace UBP

open Complex

/-- The monodromy increment of `exp(z)·ln(z)·φ` at the base point `z = 1`. -/
noncomputable def emlMonodromy : ℂ := 2 * (Real.pi : ℂ) * I * (eSeed : ℂ) * (phi : ℂ)

/-- **`ΔM = 2i·ℳ`.** -/
theorem monodromy_eq_two_I_monad : emlMonodromy = 2 * I * (monad : ℂ) := by
  rw [emlMonodromy, monad]
  push_cast
  ring

/-- **`|ΔM| = 2ℳ`.** -/
theorem abs_monodromy : ‖emlMonodromy‖ = 2 * monad := by
  have hmonad : (0:ℝ) ≤ monad := le_of_lt (monad_enc.pos (by norm_num))
  rw [monodromy_eq_two_I_monad]
  simp [abs_of_nonneg hmonad]

/-- The identity `2πi·e·φ = 2i·(πφe)` holds for arbitrary numbers in the roles of
`e` and `φ`: it is commutativity of multiplication, not a fact about the seeds. -/
theorem monodromy_identity_is_generic (a b : ℂ) :
    2 * (Real.pi : ℂ) * I * a * b = 2 * I * ((Real.pi : ℂ) * b * a) := by ring

/-- For `eml(z, z) = exp z − ln z` the increment around the loop is `−2πi`. -/
theorem eml_monodromy (u : ℂ) : (Complex.exp u - (Complex.log u + 2 * (Real.pi : ℂ) * I))
    - (Complex.exp u - Complex.log u) = -(2 * (Real.pi : ℂ) * I) := by ring

/-- **Winding number one.**  The analytic statement behind "the `ln` factor
contributes a single turn": the integral of `1/z` around the unit circle is
`2πi`. -/
theorem winding_one : (∮ z in C(0, 1), z⁻¹) = 2 * (Real.pi : ℂ) * I := by
  have h := circleIntegral.integral_sub_inv_of_mem_ball
    (c := (0:ℂ)) (w := (0:ℂ)) (R := 1) (by simp)
  simpa using h

/-- The `n`-fold winding: `∮ n/z dz = 2πi n`. -/
theorem winding_n (n : ℕ) :
    (∮ z in C(0, 1), (n : ℂ) * z⁻¹) = (n : ℂ) * (2 * (Real.pi : ℂ) * I) := by
  rw [circleIntegral.integral_const_mul, winding_one]

/-- The report's identity `π = |Im(log(−1))|`: the branch cut of the complex
logarithm at `−1`. -/
theorem pi_eq_abs_im_log_neg_one : |(Complex.log (-1)).im| = Real.pi := by
  rw [Complex.log_neg_one]
  simp [abs_of_nonneg Real.pi_nonneg]

/-- **The monodromy increment is not a constant.**  Continuing `log` once around
the origin adds `2πi`, so `M(z) = exp z · log z · φ` gains `2πi·φ·exp z`, which
depends on the base point. -/
theorem monodromy_increment (z l : ℂ) :
    Complex.exp z * (l + 2 * (Real.pi : ℂ) * I) * (phi : ℂ) - Complex.exp z * l * (phi : ℂ)
      = 2 * (Real.pi : ℂ) * I * (phi : ℂ) * Complex.exp z := by ring

/-- The quoted value `ΔM = 2πi·e·φ` is the increment **at the base point `z = 1`**,
where `exp z = e`. -/
theorem monodromy_increment_at_one :
    2 * (Real.pi : ℂ) * I * (phi : ℂ) * Complex.exp 1 = emlMonodromy := by
  have he : ((Real.exp 1 : ℝ) : ℂ) = Complex.exp 1 := by
    rw [Complex.ofReal_exp]; norm_num
  rw [emlMonodromy, eSeed, he]
  ring

/-- At the base point `z = 0` the increment is `2πi·φ`, different from the
quoted `2πi·e·φ`: the appearance of the seed `e` in the monodromy constant is a
choice of base point, not a feature of the branch cut. -/
theorem monodromy_increment_at_zero_ne :
    2 * (Real.pi : ℂ) * I * (phi : ℂ) * Complex.exp 0 ≠ emlMonodromy := by
  have hphiR : (0:ℝ) < phi := by
    have := phi_enc.1; norm_num at this ⊢; linarith
  have hne : (2 * (Real.pi : ℂ) * I * (phi : ℂ)) ≠ 0 := by
    have h1 : ((Real.pi : ℂ)) ≠ 0 := by
      simpa using Real.pi_ne_zero
    have h2 : ((phi : ℂ)) ≠ 0 := by
      simpa using ne_of_gt hphiR
    simp [h1, h2, Complex.I_ne_zero]
  have he : ((Real.exp 1 : ℝ) : ℂ) = Complex.exp 1 := by
    rw [Complex.ofReal_exp]; norm_num
  rw [← monodromy_increment_at_one, Complex.exp_zero, mul_one]
  intro h
  have h1 : (1 : ℂ) = Complex.exp 1 := mul_left_cancel₀ hne (by rw [mul_one]; exact h)
  rw [← he] at h1
  have h2 : (1:ℝ) = Real.exp 1 := by exact_mod_cast h1
  have hlt : (1:ℝ) < Real.exp 1 := by
    have := Real.add_one_le_exp (1:ℝ); linarith
  linarith

end UBP
