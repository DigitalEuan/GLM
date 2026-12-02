import RequestProject.GLM.GolayExtWitness

/-!
# Open item "five labels with minimum distance ≥ 6": the Golay-extension family is closed

The natural way to look for a distance-`≥ 6` design with a cheaper mirror is to keep the perfect
`[23,12,7]` Golay code (Golay punctured at coordinate 23) and choose the 24th bit differently:
any linear parity `f · m` of the message.  There are 4096 such codes; all have minimum distance
`≥ 7` (`ext23Encode_wt_ge`), and `f = (1,…,1)` gives back the extended Golay code itself.

* `GLM.ext23_needs_six` : **every one of the 4096 codes needs at least six mirror labels.**
  So no code of this family gives a five-label mirror; a five-label design with distance `≥ 6`,
  if it exists at all, must look different.

The proof checks one explicit received word per code (from a list of 75 witnesses) with six
distinct codewords within distance 4 (`native_decide`), then applies
`card_candidates_le_side_info`.
-/

open Finset

namespace GLM

/-- The `[24,12]` code with the punctured Golay code on coordinates `0..22` and the linear parity
`f · m` on coordinate 23. -/
def ext23Encode (f m : Word 12) : Word 24 := fun i =>
  if (i : ℕ) < 23 then golayEncode m i else dot f m

/-- The code of `ext23Encode f`. -/
def ext23Code (f : Word 12) : Finset (Word 24) := univ.image (ext23Encode f)

/-- The six codewords and the received word certified for `f`. -/
def extOK (f : Word 12) (w : ℕ × List ℕ) : Prop :=
  w.2.length = 6 ∧ (w.2.map (fun m => ext23Encode f (toWord m))).Nodup ∧
    ∀ m ∈ w.2, hammingDist (toWord w.1 : Word 24) (ext23Encode f (toWord m)) ≤ 4

instance (f : Word 12) (w : ℕ × List ℕ) : Decidable (extOK f w) := by
  unfold extOK; infer_instance

/-- The witness assigned to `f`. -/
def extWit (f : Word 12) : ℕ × List ℕ := extWitness.getD (extWitnessIdx.getD (synIdx f) 0) (0, [])

theorem extWit_ok : ∀ f : Word 12, extOK f (extWit f) := by
  native_decide

/-- **No five-label mirror in the Golay-extension family.**  For every linear parity functional
`f`, every mirror (label `σ` of the corruption, decoder `D`) that resolves all corruptions of
weight `≤ 4` for the code `ext23Code f` has at least six labels. -/
theorem ext23_needs_six (f : Word 12) {K : ℕ} (σ : Word 24 → Fin K) (D : Word 24 → Fin K → Word 24)
    (hD : ∀ c ∈ ext23Code f, ∀ e : Word 24, hammingNorm e ≤ 4 → D (c + e) (σ e) = c) : 6 ≤ K := by
  obtain ⟨hlen, hnd, hdist⟩ := extWit_ok f
  set w := extWit f
  set S := (w.2.map (fun m => ext23Encode f (toWord m))).toFinset
  have hS : S.card = 6 := by
    rw [List.toFinset_card_of_nodup hnd, List.length_map, hlen]
  have hsub : S ⊆ (ext23Code f).filter (fun c => hammingDist (toWord w.1 : Word 24) c ≤ 4) := by
    intro c hc
    rw [List.mem_toFinset, List.mem_map] at hc
    obtain ⟨m, hm, rfl⟩ := hc
    rw [mem_filter]
    exact ⟨mem_image.2 ⟨toWord m, mem_univ _, rfl⟩, hdist m hm⟩
  have h1 := card_le_card hsub
  have h2 := card_candidates_le_side_info (ext23Code f) σ D 4 hD (toWord w.1)
  have h3 := h1.trans h2
  rw [hS] at h3
  exact h3

/-- The codes of the family have minimum weight at least 7 (they agree with Golay on 23 of the
24 coordinates). -/
theorem ext23Encode_wt_ge (f m : Word 12) (hm : m ≠ 0) : 7 ≤ hammingNorm (ext23Encode f m) := by
  have h8 := golayEncode_wt_ge m hm
  have hsub : (univ.filter fun i : Fin 24 => golayEncode m i ≠ 0) ⊆
      insert (⟨23, by norm_num⟩ : Fin 24) (univ.filter fun i : Fin 24 => ext23Encode f m i ≠ 0) := by
    intro i hi
    rw [mem_insert, mem_filter]
    rw [mem_filter] at hi
    by_cases h : (i : ℕ) < 23
    · right; refine ⟨mem_univ _, ?_⟩
      simp only [ext23Encode, if_pos h]; exact hi.2
    · left; ext; simp; omega
  have := card_le_card hsub
  have h2 := card_insert_le (⟨23, by norm_num⟩ : Fin 24)
    (univ.filter fun i : Fin 24 => ext23Encode f m i ≠ 0)
  unfold hammingNorm at h8 ⊢
  omega

end GLM
