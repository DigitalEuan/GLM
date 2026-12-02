import RequestProject.GLM.Tag

/-!
# Two classical facts behind the Golay carrier (`golay_leech_certify.py`, Parts 2 and 6)

* `GLM.steiner_5_8_24` : every 5-subset of the 24 coordinates lies in **exactly one** octad
  (weight-8 codeword) — the octads form the Steiner system `S(5,8,24)`.  The certifier
  checked this by enumerating all 42,504 five-subsets; here it is proved by counting:
  two octads through the same 5 points would be at distance `≤ 6`, and
  `759 · C(8,5) = C(24,5)`.
* `GLM.golay23_perfect` : deleting the last coordinate gives the perfect `[23,12,7]` Golay
  code — every word of `𝔽₂²³` is within distance 3 of exactly one punctured codeword.
-/

open Finset

namespace GLM

/-- Distance and overlap of supports (over `𝔽₂`). -/
lemma hammingDist_add_two_mul_inter {n : ℕ} (x y : Word n) :
    hammingDist x y + 2 * (supp x ∩ supp y).card = hammingNorm x + hammingNorm y := by
  classical
  unfold hammingDist hammingNorm supp
  rw [← filter_and]
  simp only [card_filter]
  rw [mul_sum, ← sum_add_distrib, ← sum_add_distrib]
  apply sum_congr rfl
  intro j _
  have : ∀ a b : ZMod 2, ((if a ≠ b then 1 else 0) + 2 * (if a ≠ 0 ∧ b ≠ 0 then 1 else 0) : ℕ)
      = (if a ≠ 0 then 1 else 0) + (if b ≠ 0 then 1 else 0) := by decide
  exact this _ _

/-- The 759 octads. -/
def golayOctads : Finset (Word 24) := golayCode.filter (fun c => hammingNorm c = 8)

lemma card_golayOctads : golayOctads.card = 759 := golay_weight_enumerator.2.1

/-- Two octads sharing at least five points coincide. -/
lemma octad_eq_of_five {c c' : Word 24} (hc : c ∈ golayOctads) (hc' : c' ∈ golayOctads)
    (h : 5 ≤ (supp c ∩ supp c').card) : c = c' := by
  simp only [golayOctads, mem_filter] at hc hc'
  have h1 := hammingDist_add_two_mul_inter c c'
  have h2 := golay_dist_mem hc.1 hc'.1
  rw [hc.2, hc'.2] at h1
  have h0 : hammingDist c c' = 0 := by omega
  exact hammingDist_eq_zero.1 h0

/-- **Steiner system `S(5,8,24)`.**  Every 5-subset of the coordinates is contained in the
support of exactly one octad. -/
theorem steiner_5_8_24 (S : Finset (Fin 24)) (hS : S.card = 5) :
    ∃! c, c ∈ golayOctads ∧ S ⊆ supp c := by
  classical
  set P := golayOctads.sigma (fun c => (supp c).powersetCard 5)
  have hPcard : P.card = 42504 := by
    rw [card_sigma, sum_congr rfl (g := fun _ => 56), sum_const, card_golayOctads, smul_eq_mul]
    intro c hc
    simp only [golayOctads, mem_filter] at hc
    rw [card_powersetCard, card_supp, hc.2]; rfl
  have hinj : Set.InjOn (fun p : (_ : Word 24) × Finset (Fin 24) => p.2) ↑P := by
    rintro ⟨c, T⟩ hp ⟨c', T'⟩ hp' (hT : T = T')
    subst hT
    simp only [P, coe_sigma, Set.mem_sigma_iff, mem_coe, mem_powersetCard] at hp hp'
    have : c = c' := octad_eq_of_five hp.1 hp'.1 (by
      rw [← hp.2.2]; exact card_le_card (subset_inter hp.2.1 hp'.2.1))
    subst this; rfl
  have himg : P.image (fun p => p.2) = (univ : Finset (Fin 24)).powersetCard 5 := by
    apply eq_of_subset_of_card_le
    · intro T hT
      obtain ⟨p, hp, rfl⟩ := mem_image.1 hT
      simp only [P, mem_sigma, mem_powersetCard] at hp
      simp only [mem_powersetCard, subset_univ, true_and]; exact hp.2.2
    · rw [card_image_of_injOn hinj, hPcard, card_powersetCard, card_univ, Fintype.card_fin]
      rfl
  have hSmem : S ∈ P.image (fun p => p.2) := by
    rw [himg]; simp [mem_powersetCard, hS]
  obtain ⟨⟨c, T⟩, hp, hT⟩ := mem_image.1 hSmem
  simp only at hT
  subst hT
  simp only [P, mem_sigma, mem_powersetCard] at hp
  refine ⟨c, ⟨hp.1, hp.2.1⟩, fun c' hc' => ?_⟩
  exact (octad_eq_of_five hp.1 hc'.1 (by
    rw [← hS]; exact card_le_card (subset_inter hp.2.1 hc'.2))).symm

/-- Delete the last coordinate. -/
def puncture (x : Word 24) : Word 23 := fun j => x j.castSucc

/-- The punctured Golay code `G₂₃`. -/
def golay23 : Finset (Word 23) := golayCode.image puncture

lemma hammingDist_le_puncture (x y : Word 24) :
    hammingDist x y ≤ hammingDist (puncture x) (puncture y) + 1 := by
  classical
  unfold hammingDist puncture
  simp only [card_filter]
  rw [Fin.sum_univ_castSucc]
  gcongr
  split_ifs <;> simp

/-- `G₂₃` still has 4096 words and minimum distance at least 7. -/
theorem card_golay23 : golay23.card = 4096 := by
  rw [golay23, card_image_of_injOn, card_golayCode]
  intro c hc c' hc' h
  have h1 := hammingDist_le_puncture c c'
  rw [h, hammingDist_self] at h1
  have h2 := golay_dist_mem hc hc'
  exact hammingDist_eq_zero.1 (by omega)

theorem golay23_dist {c c' : Word 23} (hc : c ∈ golay23) (hc' : c' ∈ golay23) (hne : c ≠ c') :
    7 ≤ hammingDist c c' := by
  obtain ⟨a, ha, rfl⟩ := mem_image.1 hc
  obtain ⟨b, hb, rfl⟩ := mem_image.1 hc'
  have hab : a ≠ b := by rintro rfl; exact hne rfl
  have h1 := hammingDist_le_puncture a b
  have h2 := golay_dist_mem ha hb
  have h0 : hammingDist a b ≠ 0 := fun h => hab (hammingDist_eq_zero.1 h)
  omega

theorem ballVol_23_3 : ballVol 23 3 = 2048 := by decide

/-- **`G₂₃` is perfect.**  Every word of `𝔽₂²³` is within distance 3 of exactly one word of
the punctured Golay code (`4096 · 2048 = 2²³`). -/
theorem golay23_perfect (y : Word 23) : ∃! c, c ∈ golay23 ∧ hammingDist y c ≤ 3 := by
  classical
  set U := golay23.biUnion (fun c => univ.filter (fun z : Word 23 => hammingDist z c ≤ 3))
  have hU : U.card = 2 ^ 23 := by
    rw [card_biUnion]
    · rw [sum_congr rfl (fun c _ => card_ball c 3), sum_const, card_golay23, ballVol_23_3]
      rfl
    · intro c hc c' hc' hne
      rw [Function.onFun, disjoint_left]
      intro z hz hz'
      simp only [mem_filter, mem_univ, true_and] at hz hz'
      have := golay23_dist hc hc' hne
      have := hammingDist_triangle c z c'
      rw [hammingDist_comm c z] at this
      omega
  have hall : U = univ := eq_univ_of_card U (by rw [hU, card_word])
  have hy : y ∈ U := hall ▸ mem_univ y
  obtain ⟨c, hc, hyc⟩ := mem_biUnion.1 hy
  simp only [mem_filter, mem_univ, true_and] at hyc
  refine ⟨c, ⟨hc, hyc⟩, fun c' hc' => ?_⟩
  by_contra hne
  have := golay23_dist hc'.1 hc hne
  have := hammingDist_triangle c' y c
  rw [hammingDist_comm c' y] at this
  omega

end GLM
