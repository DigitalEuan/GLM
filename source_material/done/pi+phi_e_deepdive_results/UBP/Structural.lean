import UBP.Vendor.GLM3

set_option autoImplicit false

/-!
# The structural integers of the study

The study's pipeline uses a fixed list of integers — `13, 137, 169, 220, 83,
1836, 29/24, 6, 18, 21, 24, 36, 127, 196560, 196884, 759, 4096, 244823040` — and
describes them as "structural constants of the Golay/Leech architecture, not
fitted parameters".  This file records, as machine-checked arithmetic, exactly
those integer relations that the documents assert.  They are all trivial; the
point of writing them down is to separate *arithmetic that is true* from
*interpretation that is asserted*.

Nothing here shows that any of these integers is forced to appear where it does.
`137 = 220 − 83` is true of many pairs, and `21 = 24 − 3` is true whatever the
"3" is taken to mean; the claim that these particular decompositions are the
right ones is not a mathematical claim and is not proved anywhere in the source
material.
-/

namespace UBP

/-! ## The hull and its square -/

theorem hull_sq : 13 ^ 2 = 169 := by norm_num

theorem alpha_integer_decomposition : 220 - 83 = 137 := by norm_num

/-! ## The 24-bit frame -/

theorem frame_split : 18 + 6 = 24 := by norm_num
theorem potential_quadrant_sq : 6 ^ 2 = 36 := by norm_num

/-- Golay minimum distance `d = 8` gives correction radius `⌊(d−1)/2⌋ = 3`. -/
theorem golay_correction_radius : (8 - 1) / 2 = 3 := by norm_num

/-- The League-3 exponent `21 = 24 − 3`. -/
theorem cosmological_exponent : 24 - 3 = 21 := by norm_num

/-! ## Golay and Leech counts -/

/-- The extended binary Golay code has `2¹² = 4096` codewords, and the quoted
weight distribution accounts for all of them. -/
theorem golay_weight_distribution_total : 1 + 759 + 2576 + 759 + 1 = 4096 := by norm_num

theorem golay_dimension : 2 ^ 12 = 4096 := by norm_num

/-- The Leech kissing number, factored. -/
theorem kissing_factorisation : 196560 = 2 ^ 4 * 3 ^ 3 * 5 * 7 * 13 := by norm_num

/-- The `M₂₄` orbit–stabiliser count `759 · |AGL(4,2)| = |M₂₄|`, the `Λ/2Λ` class
census `1 + 98280 + 8386560 + 8292375 = 2²⁴` and the Griess ledger
`300 + 98280 + 24·4096 = 196884` are not restated here: they are already proved
in the vendored GLM-3 development as `GLM3.m24_orbit_stabiliser`,
`GLM3.class_census` and `GLM3.griess_ledger`, which this file imports. -/
theorem structural_counts_are_vendored :
    (759 * 322560 = 244823040) ∧ (1 + 98280 + 8386560 + 8292375 = 2 ^ 24) ∧
      (300 + 98280 + 24 * 4096 = 196884) :=
  ⟨GLM3.m24_orbit_stabiliser, GLM3.class_census.1, GLM3.griess_ledger.2.2⟩

/-! ## The moonshine coincidence quoted in the README -/

/-- `196884 − 196560 = 324 = 18²`, the arithmetic behind the study's "Monster
connection" remark.  The identity is exact; the inference from it is not a
theorem of anything. -/
theorem moonshine_difference : 196884 - 196560 = 18 ^ 2 := by norm_num

/-! ## Mersenne numbers used in the tau formula -/

theorem mersenne_seven : 2 ^ 7 - 1 = 127 := by norm_num
theorem mersenne_seven_prime : Nat.Prime 127 := by norm_num
theorem mersenne_five : 2 ^ 5 - 1 = 31 := by norm_num
theorem mersenne_five_prime : Nat.Prime 31 := by norm_num

/-! ## A correction to the League-3 report

The report states "`sqrt(196560) = 443`".  That is false: `196560` is not a
perfect square.  What is true is that its integer square root is `443`. -/

theorem kissing_sqrt : Nat.sqrt 196560 = 443 := by norm_num

theorem kissing_not_square : ∀ n : ℕ, n ^ 2 ≠ 196560 := by
  intro n hn
  have h : Nat.sqrt (n ^ 2) = n := by simp [Nat.pow_two, Nat.sqrt_eq]
  rw [hn, kissing_sqrt] at h
  subst h
  norm_num at hn

theorem kissing_sqrt_bounds : 443 ^ 2 < 196560 ∧ 196560 < 444 ^ 2 := by norm_num

end UBP
