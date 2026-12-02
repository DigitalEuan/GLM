import RequestProject.GLM.Mirror

/-!
# Partial mirrors on Golay: what fewer than six labels buy

Golay needs six labels to resolve *every* 4-bit corruption (`golay_side_info_needs_six`).
With a cheaper mirror of `K < 6` labels, the exact trade is:

* `golay_partial_mirror_upper` : for any `K`-valued side observation and any decoding rule,
  at most `K · 1771 · 4096` of the `6 · 1771 · 4096` (codeword, 4-bit corruption) pairs are
  decoded correctly, i.e. at most a fraction `K/6`.
* `golay_partial_mirror_achieves` : for every `1 ≤ K ≤ 6` some `K`-label mirror reaches that
  bound exactly.

So two bits (four labels) resolve exactly two thirds of the 4-bit corruptions, and every
further label buys exactly one sixth.
-/

open Finset

namespace GLM

/-- The received words at distance `≥ 4` from every Golay codeword. -/
def golayFar : Finset (Word 24) :=
  univ.filter (fun y => ∀ c ∈ golayCode, 4 ≤ hammingDist y c)

lemma card_golayFar : golayFar.card = 4096 * 1771 := by
  set Near := golayCode.biUnion (fun c => univ.filter (fun y : Word 24 => hammingDist y c ≤ 3))
  have hNear : Near.card = 4096 * 2325 := by
    rw [card_biUnion]
    · rw [sum_congr rfl (fun c _ => card_ball c 3), sum_const, card_golayCode, smul_eq_mul,
        ballVol_24_3]
    · intro c hc c' hc' hne
      rw [Function.onFun, disjoint_left]
      intro y hy hy'
      simp only [mem_filter, mem_univ, true_and] at hy hy'
      have h8 := golay_min_weight (add_mem_golayCode hc hc')
        (fun h => hne (add_eq_zero_iff_eq.1 h))
      have := hammingDist_triangle c y c'
      rw [hammingDist_comm c y] at this
      have : hammingDist c c' = hammingNorm (c + c') := by
        rw [hammingDist_eq_hammingNorm, sub_eq_add_neg]
        congr 1; funext j
        have : ∀ a b : ZMod 2, a + -b = a + b := by decide
        exact this _ _
      omega
  have hFar : golayFar = univ \ Near := by
    ext y
    simp only [golayFar, mem_filter, mem_univ, true_and, mem_sdiff, Near, mem_biUnion, not_exists,
      not_and]
    constructor
    · intro h c hc h3; have := h c hc; omega
    · intro h c hc; have := h c hc; omega
  rw [hFar, card_sdiff_of_subset (subset_univ _), card_univ, card_word, hNear]
  norm_num

/-- **Upper bound.**  A `K`-label mirror on Golay resolves at most `K · 1771 · 4096`
(codeword, weight-4 corruption) pairs — a fraction `K/6` of all of them. -/
theorem golay_partial_mirror_upper {K : ℕ} (σ : Word 24 → Fin K)
    (D : Word 24 → Fin K → Word 24) :
    ((golayCode ×ˢ (univ : Finset (Word 24))).filter
        (fun ce => hammingNorm ce.2 = 4 ∧ D (ce.1 + ce.2) (σ ce.2) = ce.1)).card
      ≤ K * (4096 * 1771) := by
  have hinj : Set.InjOn (fun ce : Word 24 × Word 24 => (ce.1 + ce.2, σ ce.2))
      ↑((golayCode ×ˢ (univ : Finset (Word 24))).filter
        (fun ce => hammingNorm ce.2 = 4 ∧ D (ce.1 + ce.2) (σ ce.2) = ce.1)) := by
    rintro ⟨c, e⟩ hce ⟨c', e'⟩ hce' h
    simp only [coe_filter, mem_product, mem_univ, and_true, Set.mem_setOf_eq] at hce hce'
    simp only [Prod.mk.injEq] at h
    have hcc : c = c' := by rw [← hce.2.2, ← hce'.2.2, h.1, h.2]
    subst hcc
    have : e = e' := by
      have h1 := congrArg (c + ·) h.1
      simp only [← add_assoc, word_add_self, zero_add] at h1
      exact h1
    rw [this]
  have hmaps : Set.MapsTo (fun ce : Word 24 × Word 24 => (ce.1 + ce.2, σ ce.2))
      ↑((golayCode ×ˢ (univ : Finset (Word 24))).filter
        (fun ce => hammingNorm ce.2 = 4 ∧ D (ce.1 + ce.2) (σ ce.2) = ce.1))
      ↑(golayFar ×ˢ (univ : Finset (Fin K))) := by
    rintro ⟨c, e⟩ hce
    simp only [coe_filter, mem_product, mem_univ, and_true, Set.mem_setOf_eq] at hce
    rw [mem_coe]
    simp only [mem_product, mem_univ, and_true, golayFar, mem_filter, true_and]
    intro c' hc'
    exact golay_no_silent_weight4 hce.1 hce.2.1 hc'
  have := card_le_card_of_injOn _ hmaps hinj
  rw [card_product, card_golayFar, card_univ, Fintype.card_fin] at this
  rw [mul_comm K]; exact this

/-- **Achievability.**  For every `1 ≤ K ≤ 6` there is a `K`-label mirror on Golay that
resolves exactly `K · 1771 · 4096` (codeword, weight-4 corruption) pairs. -/
theorem golay_partial_mirror_achieves {K : ℕ} (hK0 : 0 < K) (hK6 : K ≤ 6) :
    ∃ (σ : Word 24 → Fin K) (D : Word 24 → Fin K → Word 24),
      ((golayCode ×ˢ (univ : Finset (Word 24))).filter
        (fun ce => hammingNorm ce.2 = 4 ∧ D (ce.1 + ce.2) (σ ce.2) = ce.1)).card
        = K * (4096 * 1771) := by
  classical
  set Neg := univ.filter (fun s : Word 12 => hammingNorm (golayLeader s) = 4)
  have hNeg : Neg.card = 1771 := golayLeader_wt_count.2.2.2.2
  have hex : ∀ s : Word 12, ∃ T ⊆ golaySextet s, s ∈ Neg → T.card = K := by
    intro s
    by_cases hs : s ∈ Neg
    · have h6 : (golaySextet s).card = 6 := card_golaySextet (mem_filter.1 hs).2
      obtain ⟨T, hT, hTc⟩ := exists_subset_card_eq (s := golaySextet s) (n := K) (by omega)
      exact ⟨T, hT, fun _ => hTc⟩
    · exact ⟨∅, empty_subset _, fun h => absurd h hs⟩
  choose T hTsub hTcard using hex
  have hTle : ∀ s, (T s).card ≤ K := by
    intro s
    by_cases hs : s ∈ Neg
    · rw [hTcard s hs]
    · have : T s = ∅ := by
        rw [eq_empty_iff_forall_notMem]
        intro e he
        have := hTsub s he
        simp only [golaySextet, mem_filter, mem_univ, true_and] at this
        apply hs
        simp only [Neg, mem_filter, mem_univ, true_and]
        rw [← this.2]
        exact golayLeader_wt_of_wt4 this.1
      rw [this, card_empty]; exact Nat.zero_le _
  have emb : ∀ s : Word 12, T s ↪ Fin K := fun s =>
    (Fintype.equivFin (T s)).toEmbedding.trans (Fin.castLEEmb (by simpa using hTle s))
  let σ : Word 24 → Fin K := fun e =>
    if h : e ∈ T (golaySyndrome e) then emb (golaySyndrome e) ⟨e, h⟩ else ⟨0, hK0⟩
  let back : Word 12 → Fin K → Word 24 := fun s k =>
    if h : ∃ x : T s, emb s x = k then (Classical.choose h).1 else 0
  let D : Word 24 → Fin K → Word 24 := fun y k => y + back (golaySyndrome y) k
  have hres : ∀ c ∈ golayCode, ∀ e, e ∈ T (golaySyndrome e) → D (c + e) (σ e) = c := by
    intro c hc e he
    have hsyn : golaySyndrome (c + e) = golaySyndrome e := by
      rw [golaySyndrome_add, golaySyndrome_of_mem hc, zero_add]
    show c + e + back (golaySyndrome (c + e)) (σ e) = c
    rw [hsyn]
    simp only [σ, dif_pos he, back]
    have hx : ∃ x : T (golaySyndrome e),
        emb (golaySyndrome e) x = emb (golaySyndrome e) ⟨e, he⟩ := ⟨_, rfl⟩
    rw [dif_pos hx]
    have := (emb (golaySyndrome e)).injective (Classical.choose_spec hx)
    rw [this, add_assoc, word_add_self, add_zero]
  refine ⟨σ, D, le_antisymm (golay_partial_mirror_upper σ D) ?_⟩
  set E := Neg.biUnion T
  have hdisj : (↑Neg : Set (Word 12)).PairwiseDisjoint T := by
    intro s _ s' _ hne
    rw [Function.onFun, disjoint_left]
    intro e he he'
    have h1 := hTsub s he
    have h2 := hTsub s' he'
    simp only [golaySextet, mem_filter, mem_univ, true_and] at h1 h2
    exact hne (h1.2.symm.trans h2.2)
  have hE : E.card = K * 1771 := by
    rw [card_biUnion hdisj, sum_congr rfl (fun s hs => hTcard s hs), sum_const, hNeg,
      smul_eq_mul, mul_comm]
  have hsub : golayCode ×ˢ E ⊆ (golayCode ×ˢ (univ : Finset (Word 24))).filter
      (fun ce => hammingNorm ce.2 = 4 ∧ D (ce.1 + ce.2) (σ ce.2) = ce.1) := by
    rintro ⟨c, e⟩ hce
    simp only [mem_product, E, mem_biUnion] at hce
    obtain ⟨hc, s, _, hes⟩ := hce
    have h1 := hTsub s hes
    simp only [golaySextet, mem_filter, mem_univ, true_and] at h1
    simp only [mem_filter, mem_product, mem_univ, and_true]
    refine ⟨hc, h1.1, hres c hc e ?_⟩
    rw [h1.2]; exact hes
  have := card_le_card hsub
  rw [card_product, card_golayCode, hE] at this
  linarith

end GLM
