import UBP.Enclosure

set_option autoImplicit false

/-!
# The three seeds and the substrate numbers they generate

This file fixes, once and for all, the objects the UBP constants study is about:

```
  φ       = (1+√5)/2                 the golden ratio            (Mathlib: `Real.goldenRatio`)
  ℳ       = π · φ · e                the "triadic monad"
  H       = ⌊ℳ⌋ = 13                 the "hull"
  w       = ℳ − 13                   the "wobble" (fractional part of ℳ)
  L       = w / 13                   the "sink leakage"
  Y       = 1 / (π + 2/π)            the "observer constant"
```

Everything downstream (League 1–4 formulas, the mass ratios, the cosmological
constant) is a rational expression in `π, φ, e` through these.  The results
proved here are:

* rigorous 18-digit rational enclosures of `√5, φ, ℳ, w, L, Y`
  (`sqrt5_enc`, `phi_enc`, `monad_enc`, `wobble_enc`, `leak_enc`, `Y_enc`);
* `⌊ℳ⌋ = 13` — the hull really is the integer part of `π φ e` (`monad_floor`);
* the two identities the study calls "exact": `13 L = w` and `ℳ/13 = 1 + L`
  (`leak_thirteen`, `monad_div_thirteen`).  Both are trivial consequences of the
  *definition* of `L`, so they carry no information beyond it — this is recorded
  here because the study's League-1 report lists `L/w = 1/13` as a *discovered*
  identity.
* `Y = π/(π²+2)` (`Y_eq`), the form used for the numerics.

Nothing in this file is a claim about physics; it is the arithmetic spine.
-/

namespace UBP

open Real

/-! ## The seeds -/

/-- The golden ratio seed, `φ = (1+√5)/2`. -/
noncomputable def phi : ℝ := Real.goldenRatio

/-- The exponential seed, `e = exp 1`. -/
noncomputable def eSeed : ℝ := Real.exp 1

theorem phi_eq : phi = (1 + Real.sqrt 5) / 2 := rfl

/-! ## Enclosures of the seeds -/

theorem pi_enc : Enc Real.pi 3.141592653589793238 3.141592653589793239 :=
  ⟨le_of_lt (by have := Real.pi_gt_d20; norm_num at this ⊢; linarith),
   le_of_lt (by have := Real.pi_lt_d20; norm_num at this ⊢; linarith)⟩

theorem eSeed_enc : Enc eSeed 2.718281828459045235 2.718281828459045236 := by
  have h := Real.exp_one_near_20
  rw [abs_sub_le_iff] at h
  obtain ⟨h1, h2⟩ := h
  constructor
  · show ((2.718281828459045235 : ℚ) : ℝ) ≤ eSeed
    norm_num [eSeed]; linarith
  · show eSeed ≤ ((2.718281828459045236 : ℚ) : ℝ)
    norm_num [eSeed]; linarith

theorem sqrt5_enc : Enc (Real.sqrt 5) 2.236067977499789696 2.236067977499789697 := by
  have h5 : Real.sqrt 5 ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  have hp : 0 < Real.sqrt 5 := Real.sqrt_pos.mpr (by norm_num)
  constructor
  · show ((2.236067977499789696 : ℚ) : ℝ) ≤ Real.sqrt 5
    norm_num; nlinarith [h5, hp]
  · show Real.sqrt 5 ≤ ((2.236067977499789697 : ℚ) : ℝ)
    norm_num; nlinarith [h5, hp]

theorem phi_enc : Enc phi 1.618033988749894848 1.6180339887498948485 := by
  have h := (Enc.of_eq (x := (1:ℝ)) (a := 1) (by norm_num)).add sqrt5_enc
  have h2 := h.div_const 2 (by norm_num)
  rw [phi_eq]
  exact h2.mono (by norm_num) (by norm_num)

/-! ## The monad, the hull, the wobble and the leakage -/

/-- The triadic monad `ℳ = π · φ · e`. -/
noncomputable def monad : ℝ := Real.pi * phi * eSeed

/-- The wobble `w = ℳ − 13`, the fractional part of the monad. -/
noncomputable def wobble : ℝ := monad - 13

/-- The sink leakage `L = w/13`. -/
noncomputable def leak : ℝ := wobble / 13

/-- The observer constant `Y = 1/(π + 2/π)`. -/
noncomputable def Yobs : ℝ := 1 / (Real.pi + 2 / Real.pi)

theorem pi_mul_phi_enc : Enc (Real.pi * phi) 5.08320369231525981 5.08320369231525982 :=
  (pi_enc.mul phi_enc (by norm_num) (by norm_num)).mono (by norm_num) (by norm_num)

theorem monad_enc : Enc monad 13.8175802271764944 13.8175802271764945 :=
  ((pi_mul_phi_enc.mul eSeed_enc (by norm_num) (by norm_num)).mono
    (by norm_num) (by norm_num) : Enc (Real.pi * phi * eSeed) _ _)

/-- **The hull is the integer part of the monad**: `⌊π φ e⌋ = 13`. -/
theorem monad_floor : ⌊monad⌋ = 13 := by
  have h1 : (13 : ℝ) ≤ monad := by
    have := monad_enc.1; norm_num at this; linarith
  have h2 : monad < 14 := by
    have := monad_enc.2; norm_num at this; linarith
  exact Int.floor_eq_iff.mpr ⟨by exact_mod_cast h1, by push_cast; linarith⟩

theorem wobble_enc : Enc wobble 0.8175802271764944 0.8175802271764945 := by
  have h := monad_enc.sub (Enc.of_eq (x := (13:ℝ)) (a := 13) (by norm_num))
  exact h.mono (by norm_num) (by norm_num)

theorem wobble_pos : 0 < wobble := wobble_enc.pos (by norm_num)

/-- The wobble really is the fractional part of the monad. -/
theorem wobble_eq_fract : wobble = Int.fract monad := by
  rw [Int.fract, monad_floor]; norm_num [wobble]

theorem leak_enc : Enc leak 0.062890786705884184 0.06289078670588420 := by
  have h := wobble_enc.div_const 13 (by norm_num)
  rw [show (((13:ℚ)):ℝ) = (13:ℝ) by norm_num] at h
  exact h.mono (by norm_num) (by norm_num)

theorem leak_pos : 0 < leak := leak_enc.pos (by norm_num)

/-- **`13 L = w` exactly.**  This is the definition of `L`, not a discovery. -/
theorem leak_thirteen : 13 * leak = wobble := by
  rw [leak]; ring

/-- **`ℳ/13 = 1 + L` exactly.**  Again a restatement of the definition of `L`;
the study's "alignment point P6" is this identity. -/
theorem monad_div_thirteen : monad / 13 = 1 + leak := by
  rw [leak, wobble]; ring

/-! ## The observer constant -/

theorem Y_eq : Yobs = Real.pi / (Real.pi ^ 2 + 2) := by
  have hpi : Real.pi ≠ 0 := ne_of_gt Real.pi_pos
  rw [Yobs]
  field_simp

theorem Y_enc : Enc Yobs 0.264675430404526942 0.264675430404526943 := by
  have hsq : Enc (Real.pi ^ 2) 9.86960440108935861 9.86960440108935863 :=
    (pi_enc.pow (by norm_num) 2).mono (by norm_num) (by norm_num)
  have hden : Enc (Real.pi ^ 2 + 2) 11.86960440108935861 11.86960440108935863 :=
    (hsq.add (Enc.of_eq (x := (2:ℝ)) (a := 2) (by norm_num))).mono (by norm_num) (by norm_num)
  have h := pi_enc.div hden (by norm_num) (by norm_num)
  rw [Y_eq]
  exact h.mono (by norm_num) (by norm_num)

theorem Y_pos : 0 < Yobs := Y_enc.pos (by norm_num)

end UBP
