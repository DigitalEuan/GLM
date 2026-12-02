import RequestProject.GLM.Mirror

/-!
# The cyclic shift of `DesignSpec_v1.pdf` §4

`golayRho` rotates the 23 cyclic coordinates `0, …, 22` by one place and fixes the parity
coordinate `23`.

(Position `j < 23` of `ρ y` holds position `j - 1 mod 23` of `y`.)

* `golayRho_mem` : it maps `G₂₄` into itself (claim (i) of §4).
* `golayRho_image` : hence it permutes the 4096 codewords.
* `golayRho_wt` : it preserves Hamming weight.
-/

open Finset

namespace GLM

/-- Rotate coordinates `0, …, 22` cyclically by one place; fix coordinate `23`. -/
def golayRhoIdx (j : Fin 24) : Fin 24 :=
  if h : (j : ℕ) < 23 then ⟨((j : ℕ) + 22) % 23, by omega⟩ else j

/-- The cyclic shift `ρ`. -/
def golayRho (y : Word 24) : Word 24 := fun j => y (golayRhoIdx j)

theorem golayRhoIdx_bijective : Function.Bijective golayRhoIdx := by decide

theorem golayRho_encode : ∀ m : Word 12, golaySyndrome (golayRho (golayEncode m)) = 0 := by
  native_decide

/-- **§4 (i): `ρ(G₂₄) ⊆ G₂₄`.** -/
theorem golayRho_mem {c : Word 24} (hc : c ∈ golayCode) : golayRho c ∈ golayCode := by
  obtain ⟨m, rfl⟩ := mem_golayCode.1 hc
  rw [mem_golayCode_iff]
  exact golayRho_encode m

lemma golayRho_injective : Function.Injective golayRho := by
  intro x y h
  funext j
  obtain ⟨i, rfl⟩ := golayRhoIdx_bijective.2 j
  exact congrFun h i

/-- **`ρ` permutes the 4096 codewords.** -/
theorem golayRho_image : golayCode.image golayRho = golayCode := by
  apply eq_of_subset_of_card_le
  · intro y hy
    obtain ⟨c, hc, rfl⟩ := mem_image.1 hy
    exact golayRho_mem hc
  · rw [card_image_of_injective _ golayRho_injective]

/-- `ρ` preserves Hamming weight. -/
theorem golayRho_wt (y : Word 24) : hammingNorm (golayRho y) = hammingNorm y := by
  unfold hammingNorm golayRho
  rw [← card_map ⟨golayRhoIdx, golayRhoIdx_bijective.1⟩]
  congr 1
  ext j
  simp only [mem_map, mem_filter, mem_univ, true_and, Function.Embedding.coeFn_mk]
  constructor
  · rintro ⟨i, hi, rfl⟩; exact hi
  · intro hj
    obtain ⟨i, rfl⟩ := golayRhoIdx_bijective.2 j
    exact ⟨i, hj, rfl⟩

end GLM
