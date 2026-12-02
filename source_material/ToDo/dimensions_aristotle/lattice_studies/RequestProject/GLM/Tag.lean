import RequestProject.GLM.Mirror

/-!
# Non-interactive mirror tags

In `Mirror.lean` the clarification layer was a side observation `σ e` *of the corruption*.
In a real GLM exchange the sender does not know the corruption.  What it can do is attach a
short **tag** `τ c` computed from the codeword alone (always, or only when the receiver
reports an ambiguity).  This file settles what such tags cost.

* `GLM.tagCorrects_iff` : (any code, any length, any radius) a tag lets the receiver
  correct every corruption of weight `≤ r` **iff** it separates every two codewords at
  distance `≤ 2r`.
* `GLM.plotkin_on` : a Plotkin-type counting bound (used for the next item).
* `GLM.card_le_48_of_dist_ge_12` : at most 48 words of `𝔽₂²⁴` are pairwise at distance `≥ 12`.
* `GLM.golay_tag_lower` : for `G₂₄`, every tag that resolves all weight-`≤ 4` corruptions
  takes at least **86** values (more than 6 bits).
* `GLM.golay_tag_upper` : an explicit linear **7-bit** tag does resolve them.
* `GLM.golay_on_demand` : the "tag on demand" protocol for `G₂₄` — decode; if the decoded
  word is within distance 3 accept it (this is never wrong), otherwise ask for the 7-bit
  tag — recovers the sent codeword for every corruption of weight `≤ 4`.
-/

open Finset

namespace GLM

/-! ### Tags in general -/

/-- A tag `τ` (computed by the sender from the codeword) lets the receiver correct every
corruption of weight `≤ r`. -/
def TagCorrects {n : ℕ} {α : Type*} (C : Finset (Word n)) (τ : Word n → α) (r : ℕ) : Prop :=
  ∃ D : Word n → α → Word n, ∀ c ∈ C, ∀ e : Word n, hammingNorm e ≤ r → D (c + e) (τ c) = c

/-- **Characterisation of correcting tags.**  A tag resolves all corruptions of weight
`≤ r` exactly when it gives different labels to any two codewords at distance `≤ 2r`. -/
theorem tagCorrects_iff {n : ℕ} {α : Type*} (C : Finset (Word n)) (τ : Word n → α) (r : ℕ) :
    TagCorrects C τ r ↔
      ∀ c ∈ C, ∀ c' ∈ C, c ≠ c' → hammingDist c c' ≤ 2 * r → τ c ≠ τ c' := by
  classical
  constructor
  · rintro ⟨D, hD⟩ c hc c' hc' hne hdist hτ
    obtain ⟨e, he, hde⟩ := exists_split c c' (min r (hammingDist c c')) (min_le_right _ _)
    have h1 := hD c hc e (by rw [he]; exact min_le_left _ _)
    have h2 := hD c' hc' (c + e - c') (by
      rw [← hammingDist_eq_hammingNorm, hde]; omega)
    rw [add_sub_cancel, ← hτ, h1] at h2
    exact hne h2
  · intro hsep
    refine ⟨fun y k => if h : ∃ c ∈ C, hammingDist y c ≤ r ∧ τ c = k then h.choose else y, ?_⟩
    intro c hc e he
    have hce : hammingDist (c + e) c = hammingNorm e := by
      rw [hammingDist_eq_hammingNorm, add_sub_cancel_left]
    have hex : ∃ c' ∈ C, hammingDist (c + e) c' ≤ r ∧ τ c' = τ c :=
      ⟨c, hc, by rw [hce]; exact he, rfl⟩
    simp only [dif_pos hex]
    obtain ⟨h1, h2, h3⟩ := hex.choose_spec
    by_contra hne
    apply hsep c hc _ h1 (Ne.symm hne) _ h3.symm
    have := hammingDist_triangle c (c + e) hex.choose
    rw [hammingDist_comm c (c + e), hce] at this
    omega

/-! ### A Plotkin-type bound -/

/-- **Plotkin-type bound.**  Let `S` be a set of words that pairwise differ in at least `d`
coordinates and that all agree outside a coordinate set `T`.  Then
`|S| · 2d ≤ |S| · |T| + 2d`; in particular `|S| ≤ 2d / (2d - |T|)` when `2d > |T|`. -/
theorem plotkin_on {n : ℕ} (S : Finset (Word n)) (T : Finset (Fin n)) (d : ℕ)
    (hagree : ∀ x ∈ S, ∀ y ∈ S, ∀ j ∉ T, x j = y j)
    (hd : ∀ x ∈ S, ∀ y ∈ S, x ≠ y → d ≤ hammingDist x y) :
    S.card * (2 * d) ≤ S.card * T.card + 2 * d := by
  classical
  set m := S.card with hm
  have hA : ∀ x ∈ S, (m - 1) * d ≤ ∑ y ∈ S, hammingDist x y := by
    intro x hx
    rw [← add_sum_erase S _ hx, hammingDist_self, zero_add]
    calc (m - 1) * d = ∑ _y ∈ S.erase x, d := by
          rw [sum_const, card_erase_of_mem hx, smul_eq_mul]
      _ ≤ _ := sum_le_sum fun y hy =>
          hd x hx y (mem_of_mem_erase hy) (Ne.symm (ne_of_mem_erase hy))
  have hlow : m * ((m - 1) * d) ≤ ∑ x ∈ S, ∑ y ∈ S, hammingDist x y := by
    calc m * ((m - 1) * d) = ∑ _x ∈ S, (m - 1) * d := by rw [sum_const, smul_eq_mul]
      _ ≤ _ := sum_le_sum hA
  have hdistT : ∀ x ∈ S, ∀ y ∈ S,
      hammingDist x y = ∑ j ∈ T, if x j ≠ y j then 1 else 0 := by
    intro x hx y hy
    rw [hammingDist, card_filter]
    symm
    apply sum_subset (subset_univ T)
    intro j _ hj
    simp [hagree x hx y hy j hj]
  have hcoord : ∀ j : Fin n, 2 * ∑ x ∈ S, ∑ y ∈ S, (if x j ≠ y j then 1 else 0) ≤ m * m := by
    intro j
    set a := (S.filter (fun x : Word n => x j = 0)).card
    set b := (S.filter (fun x : Word n => ¬ x j = 0)).card
    have hab : a + b = m := card_filter_add_card_filter_not _
    have hinner : ∀ x ∈ S, (∑ y ∈ S, if x j ≠ y j then 1 else 0) = if x j = 0 then b else a := by
      intro x _
      rw [← card_filter]
      by_cases h0 : x j = 0
      · rw [if_pos h0]; congr 1; apply filter_congr; intro y _; rw [h0]; exact ne_comm
      · rw [if_neg h0]; congr 1; apply filter_congr; intro y _
        have : ∀ u v : ZMod 2, ¬ u = 0 → (u ≠ v ↔ v = 0) := by decide
        exact this _ _ h0
    rw [sum_congr rfl hinner, sum_ite, sum_const, sum_const, smul_eq_mul, smul_eq_mul]
    rw [← hab]
    nlinarith [sq_nonneg ((a : ℤ) - b)]
  have hup : 2 * ∑ x ∈ S, ∑ y ∈ S, hammingDist x y ≤ T.card * (m * m) := by
    rw [sum_congr rfl (fun x hx => sum_congr rfl (fun y hy => hdistT x hx y hy))]
    simp_rw [sum_comm (s := S) (t := T)]
    rw [mul_sum]
    calc ∑ j ∈ T, 2 * ∑ x ∈ S, ∑ y ∈ S, (if x j ≠ y j then 1 else 0)
        ≤ ∑ _j ∈ T, m * m := sum_le_sum fun j _ => hcoord j
      _ = _ := by rw [sum_const, smul_eq_mul]
  rcases Nat.eq_zero_or_pos m with h0 | hpos
  · rw [h0]; simp
  · have key : m * (2 * ((m - 1) * d)) ≤ m * (T.card * m) := by nlinarith
    have key2 := Nat.le_of_mul_le_mul_left key hpos
    obtain ⟨k, hk⟩ : ∃ k, m = k + 1 := ⟨m - 1, by omega⟩
    rw [hk] at key2 ⊢
    simp only [Nat.add_sub_cancel] at key2
    nlinarith

/-- At most 48 words of length 24 can pairwise differ in at least 12 coordinates. -/
theorem card_le_48_of_dist_ge_12 (S : Finset (Word 24))
    (hd : ∀ x ∈ S, ∀ y ∈ S, x ≠ y → 12 ≤ hammingDist x y) : S.card ≤ 48 := by
  classical
  have hpart : ∀ b : Bool, (S.filter (fun x => decide (x 0 = 0) = b)).card ≤ 24 := by
    intro b
    have hp := plotkin_on (S.filter (fun x => decide (x 0 = 0) = b)) (univ.erase 0) 12
      (by
        intro x hx y hy j hj
        have hj0 : j = 0 := by simpa using hj
        subst hj0
        simp only [mem_filter] at hx hy
        have : ∀ u v : ZMod 2, decide (u = 0) = decide (v = 0) → u = v := by decide
        exact this _ _ (hx.2.trans hy.2.symm))
      (fun x hx y hy hne => hd x (mem_filter.1 hx).1 y (mem_filter.1 hy).1 hne)
    rw [card_erase_of_mem (mem_univ _), card_univ, Fintype.card_fin] at hp
    omega
  have hsplit : S.card = (S.filter (fun x => decide (x 0 = 0) = true)).card +
      (S.filter (fun x => ¬ decide (x 0 = 0) = true)).card :=
    (card_filter_add_card_filter_not _).symm
  have h1 := hpart true
  have h2 := hpart false
  simp only [Bool.not_eq_true] at hsplit
  omega

/-! ### Tags for the Golay code -/

/-- Every Golay codeword has weight `0, 8, 12, 16` or `24`. -/
theorem golayEncode_wt_mem : ∀ m : Word 12,
    hammingNorm (golayEncode m) = 0 ∨ hammingNorm (golayEncode m) = 8 ∨
    hammingNorm (golayEncode m) = 12 ∨ hammingNorm (golayEncode m) = 16 ∨
    hammingNorm (golayEncode m) = 24 := by
  native_decide

/-- Distances between Golay codewords. -/
lemma golay_dist_mem {c c' : Word 24} (hc : c ∈ golayCode) (hc' : c' ∈ golayCode) :
    hammingDist c c' = 0 ∨ hammingDist c c' = 8 ∨ hammingDist c c' = 12 ∨
    hammingDist c c' = 16 ∨ hammingDist c c' = 24 := by
  have hsum := add_mem_golayCode hc hc'
  obtain ⟨m, hm⟩ := mem_golayCode.1 hsum
  have hdist : hammingDist c c' = hammingNorm (golayEncode m) := by
    rw [hm, hammingDist_eq_hammingNorm, sub_eq_add_neg]
    congr 1
    funext j
    simp only [Pi.add_apply, Pi.neg_apply]
    have : ∀ a : ZMod 2, -a = a := by decide
    rw [this]
  rw [hdist]
  exact golayEncode_wt_mem m

/-- **Golay tags need at least 86 labels.**  Any sender-side tag that lets the receiver
correct every corruption of weight `≤ 4` of a Golay codeword takes at least 86 values,
so it needs at least 7 bits when written in binary.  (Compare 6 labels when the side
observation may depend on the corruption, `golay_side_info_needs_six`.) -/
theorem golay_tag_lower {α : Type*} [Fintype α] (τ : Word 24 → α)
    (h : TagCorrects golayCode τ 4) : 86 ≤ Fintype.card α := by
  classical
  rw [tagCorrects_iff] at h
  have hfib : ∀ k : α, (golayCode.filter (fun c => τ c = k)).card ≤ 48 := by
    intro k
    apply card_le_48_of_dist_ge_12
    intro x hx y hy hne
    simp only [mem_filter] at hx hy
    have hsep := h x hx.1 y hy.1 hne
    have hmem := golay_dist_mem hx.1 hy.1
    have h0 : hammingDist x y ≠ 0 := by
      intro h0; exact hne (hammingDist_eq_zero.1 h0)
    by_contra hlt
    exact hsep (by omega) (hx.2.trans hy.2.symm)
  have htot : golayCode.card = ∑ k : α, (golayCode.filter (fun c => τ c = k)).card :=
    card_eq_sum_card_fiberwise (fun _ _ => mem_univ _)
  rw [card_golayCode] at htot
  have : ∑ k : α, (golayCode.filter (fun c => τ c = k)).card ≤ ∑ _k : α, 48 :=
    sum_le_sum fun k _ => hfib k
  rw [sum_const, card_univ, smul_eq_mul] at this
  omega

/-- The seven parity masks of the explicit linear tag. -/
def golayTagMask : Fin 7 → ℕ :=
  ![7869672, 12267227, 14636573, 16216258, 4298017, 4882549, 11591092]

/-- The explicit linear 7-bit tag: seven parities of the codeword. -/
def golayTag (c : Word 24) : Word 7 := fun k => dot (toWord (golayTagMask k)) c

/-- Every octad has odd intersection with one of the seven tag masks. -/
theorem golayTag_octad : ∀ m : Word 12, hammingNorm (golayEncode m) = 8 →
    golayTag (golayEncode m) ≠ 0 := by
  native_decide

/-- **Seven bits suffice for Golay.**  The explicit linear tag `golayTag` (seven parities
of the codeword, `2⁷ = 128` labels) resolves every corruption of weight `≤ 4`. -/
theorem golay_tag_upper : TagCorrects golayCode golayTag 4 := by
  rw [tagCorrects_iff]
  intro c hc c' hc' hne hdist hτ
  have hmem := golay_dist_mem hc hc'
  have h0 : hammingDist c c' ≠ 0 := by
    intro h0; exact hne (hammingDist_eq_zero.1 h0)
  obtain ⟨m, hm⟩ := mem_golayCode.1 (add_mem_golayCode hc hc')
  have h8 : hammingNorm (golayEncode m) = 8 := by
    have : hammingDist c c' = hammingNorm (c + c') := by
      rw [hammingDist_eq_hammingNorm, sub_eq_add_neg]
      congr 1
      funext j
      simp only [Pi.add_apply, Pi.neg_apply]
      have : ∀ a : ZMod 2, -a = a := by decide
      rw [this]
    rw [hm, ← this]; omega
  apply golayTag_octad m h8
  rw [hm]
  funext k
  have := congrFun hτ k
  simp only [golayTag] at this ⊢
  rw [dot_add_right, this, Pi.zero_apply]
  have : ∀ a : ZMod 2, a + a = 0 := by decide
  exact this _

/-- **The tag-on-demand protocol for Golay.**  The receiver decodes with the syndrome
decoder.  If the decoded word is within distance 3 it is accepted, and this is never wrong
for a corruption of weight `≤ 4`; otherwise the receiver asks for the 7-bit tag of the sent
codeword and recovers it exactly. -/
theorem golay_on_demand :
    ∃ D : Word 24 → Word 7 → Word 24, ∀ c ∈ golayCode, ∀ e : Word 24, hammingNorm e ≤ 4 →
      (hammingDist (c + e) (golayDecode (c + e)) ≤ 3 → golayDecode (c + e) = c) ∧
      D (c + e) (golayTag c) = c := by
  obtain ⟨D, hD⟩ := golay_tag_upper
  refine ⟨D, fun c hc e he => ⟨fun h3 => ?_, hD c hc e he⟩⟩
  obtain ⟨c0, hc0, hy⟩ := exists_code_add_leader (c + e)
  have hdec : golayDecode (c + e) = c0 := by
    have h1 : golayDecode (c + e) = c0 + golayLeader (golaySyndrome (c + e)) +
        golayLeader (golaySyndrome (c + e)) := by rw [golayDecode, ← hy]
    rw [h1, add_assoc, word_add_self, add_zero]
  rw [hdec] at h3 ⊢
  by_contra hne
  have hmin := golay_dist_mem hc hc0
  have h0 : hammingDist c c0 ≠ 0 := by
    intro h0; exact hne (hammingDist_eq_zero.1 h0).symm
  have htri := hammingDist_triangle c (c + e) c0
  have hce : hammingDist c (c + e) = hammingNorm e := by
    rw [hammingDist_comm, hammingDist_eq_hammingNorm, add_sub_cancel_left]
  omega

end GLM
