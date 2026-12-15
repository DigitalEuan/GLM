/-!
# GLM.Derivation.LayerEscalation -- the layer-escalation certificate

The layer-escalation instrument (`reasoning.layer_escalation`) separates two
carriers at the first layer whose exact measure is non-zero, or proves that
no layer separates them because the carriers are equal.  This file states and
proves the geometry behind that instrument over the 24-coordinate rational
carrier of `GLM.Facets`:

* `facet_part_nonneg`: every facet's part of the squared distance is
  non-negative;
* `facet_normSq_nonneg` and `facet_normSq_eq_zero_iff`: the squared norm of a
  carrier is non-negative and vanishes only at the zero carrier;
* `facet_sum_eq_normSq_sub`: the six facet parts sum to the whole squared
  distance, by `GLM.Facets.pythagoras_pair`;
* `facet_sum_zero_iff`: the facet sum is zero exactly when the carriers are
  equal;
* `facet_separates_of_ne`: different carriers have a facet with non-zero
  part;
* `no_layer_separates_of_eq`: equal carriers are indistinguishable at every
  layer of `GLM.Info.Layer`.

Every proof is complete by hand: exact rational arithmetic, with no
unproved step and no decision by computation.

Created 15 December 2026 (Phase 294; `BUILD_ORDER.md` #4 -- Lean-checked
derivation certificates for substrate-touching derives).
-/

import RequestProject.GLM.Facets
import RequestProject.GLM.Layers

namespace GLM.Derivation

open GLM.Facets
open GLM.Info

/-- Every facet's part of a squared distance is non-negative. -/
theorem facet_part_nonneg (u v : Carrier) (f : Facet) :
    0 ≤ normSq (proj f u - proj f v) := by
  unfold normSq inner
  exact Finset.sum_nonneg fun i _ => mul_self_nonneg (proj f u i - proj f v i)

/-- The squared norm of a rational carrier is non-negative. -/
theorem facet_normSq_nonneg (v : Carrier) : 0 ≤ normSq v := by
  unfold normSq inner
  exact Finset.sum_nonneg fun i _ => mul_self_nonneg (v i)

/-- The squared norm of a rational carrier is zero only for the zero carrier. -/
theorem facet_normSq_eq_zero_iff (v : Carrier) : normSq v = 0 ↔ v = 0 := by
  constructor
  · intro h
    funext i
    have hterm : v i * v i = 0 := by
      have hnonneg : ∀ j ∈ (Finset.univ : Finset (Fin 24)),
          (0 : ℚ) ≤ v j * v j :=
        fun j _ => mul_self_nonneg (v j)
      exact (Finset.sum_eq_zero_iff_of_nonneg hnonneg).1
        (by simpa [normSq, inner] using h) i (Finset.mem_univ i)
    exact mul_self_eq_zero.mp hterm
  · intro h
    rw [h]
    simp [normSq, inner]

/-- The six facet parts sum to the whole squared distance of two carriers. -/
theorem facet_sum_eq_normSq_sub (u v : Carrier) :
    (∑ f : Facet, normSq (proj f u - proj f v)) = normSq (u - v) :=
  (pythagoras_pair u v).symm

/-- The facet sum vanishes exactly when the two carriers are equal. -/
theorem facet_sum_zero_iff (u v : Carrier) :
    (∑ f : Facet, normSq (proj f u - proj f v)) = 0 ↔ u = v := by
  rw [facet_sum_eq_normSq_sub, facet_normSq_eq_zero_iff, sub_eq_zero]

/-- Different carriers have at least one facet with a non-zero part. -/
theorem facet_separates_of_ne (u v : Carrier) (h : u ≠ v) :
    ∃ f : Facet, normSq (proj f u - proj f v) ≠ 0 := by
  by_contra hno
  have hzero : ∀ f : Facet, normSq (proj f u - proj f v) = 0 := by
    intro f
    by_contra hf
    exact hno ⟨f, hf⟩
  have hsum : (∑ f : Facet, normSq (proj f u - proj f v)) = 0 :=
    Finset.sum_eq_zero fun f _ => hzero f
  exact h (facet_sum_zero_iff u v).1 hsum

/-- Equal carriers are indistinguishable at every layer. -/
theorem no_layer_separates_of_eq (L : Layer Carrier) {u v : Carrier} (h : u = v) :
    L.Indist u v := by
  rw [h]
  exact Layer.indist_refl L v

end GLM.Derivation
