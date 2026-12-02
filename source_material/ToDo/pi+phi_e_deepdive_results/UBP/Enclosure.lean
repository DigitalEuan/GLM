import Mathlib

set_option autoImplicit false

/-!
# Rational enclosures: a tiny verified interval-arithmetic layer

Every numerical claim in the UBP constants study is of the shape

> the real number `x` built from `π, φ, e` lies within such-and-such distance of
> a measured (rational) value.

To check such claims by machine we need rigorous bounds on real numbers, and we
need them to compose.  `Enc x l u` says that the real number `x` lies in the
closed rational interval `[l, u]`; the lemmas below let enclosures be added,
subtracted, multiplied, divided and raised to powers, with all the *endpoint*
arithmetic happening in `ℚ`, where `norm_num` decides everything.

This file contains no UBP content; it is pure infrastructure.
-/

namespace UBP

/-- `Enc x l u` : the real number `x` lies in the rational interval `[l, u]`. -/
def Enc (x : ℝ) (l u : ℚ) : Prop := (l : ℝ) ≤ x ∧ x ≤ (u : ℝ)

namespace Enc

variable {x y : ℝ} {a b c d : ℚ}

theorem lower (h : Enc x a b) : (a : ℝ) ≤ x := h.1
theorem upper (h : Enc x a b) : x ≤ (b : ℝ) := h.2

/-- Widening an enclosure. -/
theorem mono (h : Enc x a b) {a' b' : ℚ} (hl : a' ≤ a) (hu : b ≤ b') : Enc x a' b' :=
  ⟨le_trans (by exact_mod_cast hl) h.1, le_trans h.2 (by exact_mod_cast hu)⟩

theorem of_eq (h : x = (a : ℝ)) : Enc x a a := ⟨le_of_eq h.symm, le_of_eq h⟩

/-- Transport an enclosure along an equality of real numbers. -/
theorem congr (hx : Enc x a b) {y : ℝ} (h : x = y) : Enc y a b := h ▸ hx

theorem pos (h : Enc x a b) (ha : 0 < a) : 0 < x :=
  lt_of_lt_of_le (by exact_mod_cast ha) h.1

theorem nonneg (h : Enc x a b) (ha : 0 ≤ a) : 0 ≤ x :=
  le_trans (by exact_mod_cast ha) h.1

theorem lt_of_upper (h : Enc x a b) {c : ℚ} (hc : b < c) : x < (c : ℝ) :=
  lt_of_le_of_lt h.2 (by exact_mod_cast hc)

theorem gt_of_lower (h : Enc x a b) {c : ℚ} (hc : c < a) : (c : ℝ) < x :=
  lt_of_lt_of_le (by exact_mod_cast hc) h.1

theorem add (hx : Enc x a b) (hy : Enc y c d) : Enc (x + y) (a + c) (b + d) := by
  constructor
  · push_cast; exact add_le_add hx.1 hy.1
  · push_cast; exact add_le_add hx.2 hy.2

theorem sub (hx : Enc x a b) (hy : Enc y c d) : Enc (x - y) (a - d) (b - c) := by
  constructor
  · push_cast; exact sub_le_sub hx.1 hy.2
  · push_cast; exact sub_le_sub hx.2 hy.1

theorem neg (hx : Enc x a b) : Enc (-x) (-b) (-a) := by
  constructor
  · push_cast; exact neg_le_neg hx.2
  · push_cast; exact neg_le_neg hx.1

/-- Product of two enclosures of nonnegative numbers. -/
theorem mul (hx : Enc x a b) (hy : Enc y c d) (ha : 0 ≤ a) (hc : 0 ≤ c) :
    Enc (x * y) (a * c) (b * d) := by
  have ha' : (0:ℝ) ≤ (a:ℝ) := by exact_mod_cast ha
  have hc' : (0:ℝ) ≤ (c:ℝ) := by exact_mod_cast hc
  have hx0 : (0:ℝ) ≤ x := le_trans ha' hx.1
  have hy0 : (0:ℝ) ≤ y := le_trans hc' hy.1
  constructor
  · push_cast; exact mul_le_mul hx.1 hy.1 hc' hx0
  · push_cast; exact mul_le_mul hx.2 hy.2 hy0 (le_trans hx0 hx.2)

/-- Multiplying an enclosure by a nonnegative rational constant. -/
theorem mul_const (hx : Enc x a b) (k : ℚ) (hk : 0 ≤ k) :
    Enc (x * (k:ℝ)) (a * k) (b * k) := by
  have hk' : (0:ℝ) ≤ (k:ℝ) := by exact_mod_cast hk
  constructor
  · push_cast; exact mul_le_mul_of_nonneg_right hx.1 hk'
  · push_cast; exact mul_le_mul_of_nonneg_right hx.2 hk'

/-- Reciprocal of an enclosure of a positive number. -/
theorem inv (hx : Enc x a b) (ha : 0 < a) : Enc x⁻¹ b⁻¹ a⁻¹ := by
  have ha0 : (0:ℝ) < (a:ℝ) := by exact_mod_cast ha
  have hx0 : (0:ℝ) < x := lt_of_lt_of_le ha0 hx.1
  have hb0 : (0:ℝ) < (b:ℝ) := lt_of_lt_of_le hx0 hx.2
  constructor
  · rw [Rat.cast_inv, inv_eq_one_div, inv_eq_one_div]
    exact one_div_le_one_div_of_le hx0 hx.2
  · rw [Rat.cast_inv, inv_eq_one_div, inv_eq_one_div]
    exact one_div_le_one_div_of_le ha0 hx.1

/-- Quotient of enclosures: numerator nonnegative, denominator positive. -/
theorem div (hx : Enc x a b) (hy : Enc y c d) (ha : 0 ≤ a) (hc : 0 < c) :
    Enc (x / y) (a / d) (b / c) := by
  have hd : (0:ℚ) < d := lt_of_lt_of_le hc (by exact_mod_cast le_trans hy.1 hy.2)
  have h := hx.mul (hy.inv hc) ha (le_of_lt (inv_pos.mpr hd))
  rw [div_eq_mul_inv x y, div_eq_mul_inv a d, div_eq_mul_inv b c]
  exact h

/-- Dividing an enclosure by a positive rational constant. -/
theorem div_const (hx : Enc x a b) (k : ℚ) (hk : 0 < k) :
    Enc (x / (k:ℝ)) (a / k) (b / k) := by
  have h := hx.mul_const k⁻¹ (le_of_lt (inv_pos.mpr hk))
  rw [div_eq_mul_inv x _, div_eq_mul_inv a k, div_eq_mul_inv b k]
  rw [Rat.cast_inv] at h
  exact h

/-- Powers of an enclosure of a nonnegative number. -/
theorem pow (hx : Enc x a b) (ha : 0 ≤ a) (n : ℕ) : Enc (x ^ n) (a ^ n) (b ^ n) := by
  induction n with
  | zero => exact ⟨by norm_num, by norm_num⟩
  | succ n ih =>
      have h := ih.mul hx (by positivity) ha
      simpa [_root_.pow_succ] using h

/-- If the whole enclosure lies below the rational target `t`, the absolute
deviation from `t` is enclosed by the reflected interval. -/
theorem abs_sub_of_le (hx : Enc x a b) (t : ℚ) (h : b ≤ t) :
    Enc |x - (t:ℝ)| (t - b) (t - a) := by
  have hb : x ≤ (t:ℝ) := le_trans hx.2 (by exact_mod_cast h)
  rw [abs_of_nonpos (by linarith)]
  constructor
  · push_cast; linarith [hx.2]
  · push_cast; linarith [hx.1]

/-- If the whole enclosure lies above the rational target `t`. -/
theorem abs_sub_of_ge (hx : Enc x a b) (t : ℚ) (h : t ≤ a) :
    Enc |x - (t:ℝ)| (a - t) (b - t) := by
  have ha : (t:ℝ) ≤ x := le_trans (by exact_mod_cast h) hx.1
  rw [abs_of_nonneg (by linarith)]
  constructor
  · push_cast; linarith [hx.1]
  · push_cast; linarith [hx.2]

end Enc

/-- The relative deviation of a prediction from a positive rational target. -/
noncomputable def relErr (pred : ℝ) (target : ℚ) : ℝ := |pred - (target:ℝ)| / (target:ℝ)

/-- Relative error of an under-shooting prediction. -/
theorem relErr_of_le {x : ℝ} {a b t : ℚ} (hx : Enc x a b) (h : b ≤ t) (ht : 0 < t) :
    Enc (relErr x t) ((t - b) / t) ((t - a) / t) :=
  (hx.abs_sub_of_le t h).div_const t ht

/-- Relative error of an over-shooting prediction. -/
theorem relErr_of_ge {x : ℝ} {a b t : ℚ} (hx : Enc x a b) (h : t ≤ a) (ht : 0 < t) :
    Enc (relErr x t) ((a - t) / t) ((b - t) / t) :=
  (hx.abs_sub_of_ge t h).div_const t ht

end UBP
