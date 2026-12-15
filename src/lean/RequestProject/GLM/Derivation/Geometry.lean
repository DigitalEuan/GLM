/-!
# GLM.Derivation.Geometry -- the squared-distance certificate

The typed derivation planner's **squared distance** law answers, exactly over
`ℚ`, the squared Euclidean distance of two rational points in any dimension.
This file states and proves the three facts that law rests on:

* `sqDist_nonneg`: the squared distance is never negative;
* `sqDist_comm`: it is symmetric in the two points;
* `sqDist_eq_zero_iff`: it is zero exactly when the two points are equal.

The definitions and proofs are exact rational arithmetic: no float and every
proof is complete by hand.

Created 15 December 2026 (Phase 294; `BUILD_ORDER.md` #4 -- Lean-checked
derivation certificates for substrate-touching derives).
-/

import Mathlib

namespace GLM.Derivation

open Finset

/-- The squared Euclidean distance of two rational points in `Fin n`. -/
def sqDist {n : Nat} (p q : Fin n → ℚ) : ℚ :=
  ∑ i : Fin n, (p i - q i) * (p i - q i)

/-- The squared distance is never negative. -/
theorem sqDist_nonneg {n : Nat} (p q : Fin n → ℚ) : 0 ≤ sqDist p q := by
  unfold sqDist
  exact Finset.sum_nonneg fun i _ => mul_self_nonneg (p i - q i)

/-- The squared distance is symmetric in its two points. -/
theorem sqDist_comm {n : Nat} (p q : Fin n → ℚ) : sqDist p q = sqDist q p := by
  unfold sqDist
  apply Finset.sum_congr rfl
  intro i _
  ring

/-- The squared distance is zero if and only if the two points are equal. -/
theorem sqDist_eq_zero_iff {n : Nat} (p q : Fin n → ℚ) :
    sqDist p q = 0 ↔ p = q := by
  constructor
  · intro h
    funext i
    have hterm : (p i - q i) * (p i - q i) = 0 := by
      have hnonneg : ∀ j ∈ (Finset.univ : Finset (Fin n)),
          (0 : ℚ) ≤ (p j - q j) * (p j - q j) :=
        fun j _ => mul_self_nonneg (p j - q j)
      exact (Finset.sum_eq_zero_iff_of_nonneg hnonneg).1
        (by simpa [sqDist] using h) i (Finset.mem_univ i)
    exact sub_eq_zero.mp (mul_self_eq_zero.mp hterm)
  · intro h
    rw [h]
    simp [sqDist]

end GLM.Derivation
