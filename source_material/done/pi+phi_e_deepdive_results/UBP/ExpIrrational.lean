import Mathlib

set_option autoImplicit false

/-!
# Irrationality of the exponential seed `e`

The pinned Mathlib carries `irrational_pi` (Lindemann's corollary for `π`) and
`Real.goldenRatio_irrational`, but nothing about `e`.  Two of the three seeds of
the study were therefore classified unconditionally, and the third only under a
hypothesis.  This file removes that gap by proving Euler's 1737 theorem

  `Irrational (Real.exp 1)`

from scratch, by the standard factorial argument: if `e = a/b` then `b! · e`
would be an integer lying strictly between the integer `b! · sₙ` (a partial sum
of `∑ 1/i!`) and that integer plus one.

Nothing here is specific to UBP; the transcendence of `e` (Hermite) is still not
available and remains a hypothesis in `UBP/OpenClaims.lean`.
-/

namespace UBP

open Finset

/-- The partial sums of the exponential series at `1`, i.e. `∑_{i<n} 1/i!`. -/
noncomputable def expPartial (n : ℕ) : ℝ := ∑ i ∈ range n, (1 : ℝ) ^ i / (i.factorial : ℝ)

/-- `n! · ∑_{i ≤ n} 1/i!` is a natural number. -/
theorem factorial_mul_expPartial_isNat (n : ℕ) :
    ∃ k : ℕ, (n.factorial : ℝ) * expPartial (n + 1) = k := by
  refine ⟨∑ i ∈ range (n + 1), n.factorial / i.factorial, ?_⟩
  rw [expPartial, Finset.mul_sum, Nat.cast_sum]
  refine Finset.sum_congr rfl ?_
  intro i hi
  have hle : i ≤ n := Nat.lt_succ_iff.mp (Finset.mem_range.mp hi)
  have hdvd : i.factorial ∣ n.factorial := Nat.factorial_dvd_factorial hle
  have hipos : (0 : ℝ) < (i.factorial : ℝ) := by
    exact_mod_cast i.factorial_pos
  rw [Nat.cast_div hdvd (by positivity)]
  field_simp
  simp

/-- The tail of the exponential series is strictly positive. -/
theorem expPartial_lt_exp (n : ℕ) : expPartial (n + 1) < Real.exp 1 := by
  have h : expPartial (n + 1) + (1 : ℝ) / ((n + 1).factorial : ℝ) ≤ Real.exp 1 := by
    have := Real.sum_le_exp_of_nonneg (x := (1 : ℝ)) zero_le_one (n + 2)
    calc expPartial (n + 1) + (1 : ℝ) / ((n + 1).factorial : ℝ)
        = ∑ i ∈ range (n + 2), (1 : ℝ) ^ i / (i.factorial : ℝ) := by
          rw [Finset.sum_range_succ]; simp [expPartial]
      _ ≤ Real.exp 1 := this
  have hpos : (0 : ℝ) < 1 / ((n + 1).factorial : ℝ) := by
    have : (0 : ℝ) < ((n + 1).factorial : ℝ) := by exact_mod_cast (n + 1).factorial_pos
    positivity
  linarith

/-- The scaled tail `n! (e − s_{n+1})` is smaller than `1` for every `n ≥ 1`. -/
theorem factorial_mul_tail_lt_one {n : ℕ} (hn : 1 ≤ n) :
    (n.factorial : ℝ) * (Real.exp 1 - expPartial (n + 1)) < 1 := by
  have hb := Real.exp_bound (x := 1) (by norm_num) (n := n + 1) (Nat.succ_pos n)
  have hb' : Real.exp 1 - expPartial (n + 1)
      ≤ ((n : ℝ) + 1 + 1) / (((n + 1).factorial : ℝ) * ((n : ℝ) + 1)) := by
    have := (abs_le.mp hb).2
    simpa [expPartial, Nat.succ_eq_add_one] using this
  have hfac : ((n + 1).factorial : ℝ) = ((n + 1 : ℕ) : ℝ) * (n.factorial : ℝ) := by
    rw [Nat.factorial_succ]; push_cast; ring
  have hfacpos : (0 : ℝ) < (n.factorial : ℝ) := by exact_mod_cast n.factorial_pos
  have hn1 : (0 : ℝ) < ((n + 1 : ℕ) : ℝ) := by positivity
  have key : (n.factorial : ℝ) * (Real.exp 1 - expPartial (n + 1))
      ≤ ((n : ℝ) + 1 + 1) / (((n : ℝ) + 1) * ((n : ℝ) + 1)) := by
    have := mul_le_mul_of_nonneg_left hb' (le_of_lt hfacpos)
    refine this.trans (le_of_eq ?_)
    rw [hfac]
    push_cast
    field_simp
  refine lt_of_le_of_lt key ?_
  rw [div_lt_one (by positivity)]
  have hnR : (1 : ℝ) ≤ (n : ℝ) := by exact_mod_cast hn
  nlinarith

/-- **Euler (1737).**  `e` is irrational. -/
theorem exp_one_irrational : Irrational (Real.exp 1) := by
  rintro ⟨q, hq⟩
  set n : ℕ := q.den with hn
  have hnpos : 0 < n := q.pos
  -- `n! · e` is an integer
  have hdvd : (n : ℕ) ∣ n.factorial := Nat.dvd_factorial hnpos le_rfl
  obtain ⟨c, hc⟩ := hdvd
  have hint : ∃ z : ℤ, (n.factorial : ℝ) * Real.exp 1 = z := by
    refine ⟨c * q.num, ?_⟩
    rw [← hq]
    have : (n.factorial : ℚ) * q = (c : ℚ) * q.num := by
      rw [hc]
      push_cast
      rw [mul_comm ((q.den : ℚ)) (c : ℚ), mul_assoc, Rat.den_mul_eq_num]
    calc ((n.factorial : ℝ)) * (q : ℝ) = (((n.factorial : ℚ) * q : ℚ) : ℝ) := by push_cast; ring
      _ = (((c : ℚ) * q.num : ℚ) : ℝ) := by rw [this]
      _ = ((c * q.num : ℤ) : ℝ) := by push_cast; ring
  obtain ⟨z, hz⟩ := hint
  obtain ⟨k, hk⟩ := factorial_mul_expPartial_isNat n
  -- the difference is an integer strictly between 0 and 1
  set d : ℤ := z - k with hd
  have hval : (n.factorial : ℝ) * (Real.exp 1 - expPartial (n + 1)) = (d : ℝ) := by
    rw [hd]
    push_cast
    rw [← hz, ← hk]
    ring
  have hfacpos : (0 : ℝ) < (n.factorial : ℝ) := by exact_mod_cast n.factorial_pos
  have hpos : (0 : ℝ) < (d : ℝ) := by
    rw [← hval]
    have := expPartial_lt_exp n
    have : (0 : ℝ) < Real.exp 1 - expPartial (n + 1) := by linarith
    positivity
  have hlt : (d : ℝ) < 1 := by
    rw [← hval]
    exact factorial_mul_tail_lt_one hnpos
  have h1 : (0 : ℤ) < d := by exact_mod_cast hpos
  have h2 : d < 1 := by exact_mod_cast hlt
  omega

end UBP
