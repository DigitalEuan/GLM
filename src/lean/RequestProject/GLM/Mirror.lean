module

public import RequestProject.GLM.GolayOptimal

/-!
# The negative space of `G₂₄`: sextets and the clarification ("mirror") layer

*Created 31 December 2026 (installed into the build tree from `source_material/ToDo/dimensions_aristotle/RequestProject/GLM/Mirror.lean`; the supplied copy is unchanged, directive D22).*

The *negative space* of the Golay substrate is the set of 1771 cosets whose minimum
weight is `4`.  This file proves the structure that the source study's "Sextet Mirror"
relies on, and the exact information cost of resolving it.

* `GLM.golaySextet s` : the weight-4 words with syndrome `s`.
* `GLM.card_golaySextet` : every negative-space coset contains exactly six weight-4 words,
  `GLM.golaySextet_disjoint` : with pairwise disjoint supports, and
  `GLM.golaySextet_cover` : covering all 24 coordinates — a sextet.
  The proof is a counting argument (10626 weight-4 words, at most 6 per coset, 1771
  cosets) and does not enumerate sextets.
* `GLM.golay_candidates_card` : a weight-4 corruption of any codeword leaves exactly six
  codewords within distance 4 of the received word.
* `GLM.side_info_floor_universal` : any 4096-word substrate in `𝔽₂²⁴` that corrects every
  corruption of weight `≤ 4` with the help of a side observation of the corruption needs
  at least 4 possible observation values (2 bits).
* `GLM.golay_side_info_needs_six` / `GLM.golay_side_info_six_suffice` : for `G₂₄` exactly 6
  observation values are necessary and sufficient (3 bits).
* `GLM.dot_golayEncode` : a parity question along a codeword is a function of the
  syndrome, so it cannot separate the six branches (generalised "Lemma EIO").
-/

@[expose] public section

open Finset

namespace GLM

/-- The weight-4 words with a given syndrome. -/
def golaySextet (s : Word 12) : Finset (Word 24) :=
  univ.filter (fun e => hammingNorm e = 4 ∧ golaySyndrome e = s)

/-- Support of a word. -/
def supp {n : ℕ} (x : Word n) : Finset (Fin n) := univ.filter (fun j => x j ≠ 0)

lemma card_supp {n : ℕ} (x : Word n) : (supp x).card = hammingNorm x := rfl

lemma mem_golayCode_add_of_syndrome_eq {e e' : Word 24}
    (h : golaySyndrome e = golaySyndrome e') : e + e' ∈ golayCode := by
  rw [mem_golayCode_iff, golaySyndrome_add, h, word_add_self]

lemma add_eq_zero_iff_eq {n : ℕ} {x y : Word n} : x + y = 0 ↔ x = y := by
  constructor
  · intro h
    calc x = x + (y + y) := by rw [word_add_self, add_zero]
      _ = (x + y) + y := by rw [add_assoc]
      _ = y := by rw [h, zero_add]
  · rintro rfl; exact word_add_self x

/-- Two words of weight `≤ 4` (resp. `≤ 3`) in the same coset are equal unless the sum of
their weights is at least `8`. -/
lemma eq_of_syndrome_eq_of_wt {e e' : Word 24} (h : golaySyndrome e = golaySyndrome e')
    (hw : hammingNorm e + hammingNorm e' < 8) : e = e' := by
  by_contra hne
  have hc := mem_golayCode_add_of_syndrome_eq h
  have h0 : e + e' ≠ 0 := fun h0 => hne (add_eq_zero_iff_eq.1 h0)
  have := golay_min_weight hc h0
  have := hammingNorm_add_le e e'
  omega

/-- A weight-4 word lies in a coset of minimum weight exactly 4. -/
lemma golayLeader_wt_of_wt4 {e : Word 24} (he : hammingNorm e = 4) :
    hammingNorm (golayLeader (golaySyndrome e)) = 4 := by
  have h4 := golayLeader_wt_le (golaySyndrome e)
  by_contra hne
  have h := eq_of_syndrome_eq_of_wt (e := e) (e' := golayLeader (golaySyndrome e))
    (golaySyndrome_golayLeader _).symm (by omega)
  rw [← h] at hne
  exact hne he

/-- Distinct members of a sextet have disjoint supports. -/
theorem golaySextet_disjoint {s : Word 12} {e e' : Word 24} (he : e ∈ golaySextet s)
    (he' : e' ∈ golaySextet s) (hne : e ≠ e') : Disjoint (supp e) (supp e') := by
  simp only [golaySextet, mem_filter, mem_univ, true_and] at he he'
  have hc := mem_golayCode_add_of_syndrome_eq (he.2.trans he'.2.symm)
  have h0 : e + e' ≠ 0 := fun h0 => hne (add_eq_zero_iff_eq.1 h0)
  have h8 := golay_min_weight hc h0
  have hsub : supp (e + e') ⊆ (supp e ∪ supp e') \ (supp e ∩ supp e') := by
    intro j hj
    simp only [supp, mem_filter, mem_univ, true_and, Pi.add_apply, mem_sdiff, mem_union,
      mem_inter] at hj ⊢
    have key : ∀ a b : ZMod 2, a + b ≠ 0 → (a ≠ 0 ∨ b ≠ 0) ∧ ¬ (a ≠ 0 ∧ b ≠ 0) := by decide
    exact key _ _ hj
  have h1 := card_le_card hsub
  rw [card_sdiff_of_subset inter_subset_union] at h1
  have h2 := card_union_add_card_inter (supp e) (supp e')
  rw [card_supp, card_supp, he.1, he'.1] at h2
  rw [card_supp] at h1
  rw [Finset.disjoint_iff_inter_eq_empty, ← card_eq_zero]
  omega

/-- A sextet has at most six members (disjoint 4-sets inside 24 coordinates). -/
lemma card_golaySextet_le (s : Word 12) : (golaySextet s).card ≤ 6 := by
  have hdisj : (golaySextet s : Set (Word 24)).PairwiseDisjoint supp :=
    fun e he e' he' hne => golaySextet_disjoint he he' hne
  have h := card_biUnion hdisj
  have hle : ((golaySextet s).biUnion supp).card ≤ 24 := by
    simpa using card_le_univ ((golaySextet s).biUnion supp)
  have hsum : ∑ e ∈ golaySextet s, (supp e).card = (golaySextet s).card * 4 := by
    rw [sum_congr rfl (g := fun _ => 4), sum_const, smul_eq_mul]
    intro e he
    simp only [golaySextet, mem_filter] at he
    rw [card_supp, he.2.1]
  omega

lemma golaySextet_eq_empty {s : Word 12} (hs : hammingNorm (golayLeader s) ≠ 4) :
    golaySextet s = ∅ := by
  rw [eq_empty_iff_forall_notMem]
  intro e he
  simp only [golaySextet, mem_filter, mem_univ, true_and] at he
  apply hs
  rw [← he.2]
  exact golayLeader_wt_of_wt4 he.1

/-- **Every negative-space coset contains exactly six weight-4 words.** -/
theorem card_golaySextet {s : Word 12} (hs : hammingNorm (golayLeader s) = 4) :
    (golaySextet s).card = 6 := by
  set A := univ.filter (fun s : Word 12 => hammingNorm (golayLeader s) = 4)
  have hA : A.card = 1771 := golayLeader_wt_count.2.2.2.2
  have h1 : ∑ s, (golaySextet s).card = 10626 := by
    rw [← card_weight4, card_eq_sum_card_fiberwise (f := golaySyndrome) (t := univ)
      (fun _ _ => by simp)]
    apply sum_congr rfl; intro s _; simp only [golaySextet, filter_filter]
  have htot : ∑ s ∈ A, (golaySextet s).card = 10626 := by
    rw [← h1]
    apply sum_subset (subset_univ _)
    intro s _ hs
    have : ¬ hammingNorm (golayLeader s) = 4 := fun h => hs (mem_filter.2 ⟨mem_univ _, h⟩)
    rw [golaySextet_eq_empty this, card_empty]
  by_contra hne
  have hlt : (golaySextet s).card < 6 := lt_of_le_of_ne (card_golaySextet_le s) hne
  have : ∑ s ∈ A, (golaySextet s).card < ∑ _s ∈ A, 6 :=
    sum_lt_sum (fun s _ => card_golaySextet_le s)
      ⟨s, mem_filter.2 ⟨mem_univ _, hs⟩, hlt⟩
  rw [sum_const, smul_eq_mul, hA, htot] at this
  omega

/-- **The six tetrads of a sextet cover all 24 coordinates.** -/
theorem golaySextet_cover {s : Word 12} (hs : hammingNorm (golayLeader s) = 4) (j : Fin 24) :
    ∃ e ∈ golaySextet s, e j ≠ 0 := by
  have hdisj : (golaySextet s : Set (Word 24)).PairwiseDisjoint supp :=
    fun e he e' he' hne => golaySextet_disjoint he he' hne
  have hcard : ((golaySextet s).biUnion supp).card = 24 := by
    rw [card_biUnion hdisj, sum_congr rfl (g := fun _ => 4), sum_const, smul_eq_mul,
      card_golaySextet hs]
    intro e he
    simp only [golaySextet, mem_filter] at he
    rw [card_supp, he.2.1]
  have huniv : (golaySextet s).biUnion supp = univ := by
    apply eq_univ_of_card; simpa using hcard
  have hj : j ∈ (golaySextet s).biUnion supp := by rw [huniv]; exact mem_univ _
  obtain ⟨e, he, hje⟩ := mem_biUnion.1 hj
  exact ⟨e, he, by simpa [supp] using hje⟩

/-- The words of weight `≤ 4` in a coset: either the unique leader of weight `≤ 3`, or a
sextet. In all cases at most six. -/
def golayLowWords (s : Word 12) : Finset (Word 24) :=
  univ.filter (fun e => hammingNorm e ≤ 4 ∧ golaySyndrome e = s)

lemma card_golayLowWords_le (s : Word 12) : (golayLowWords s).card ≤ 6 := by
  by_cases hs : hammingNorm (golayLeader s) = 4
  · have : golayLowWords s = golaySextet s := by
      ext e
      simp only [golayLowWords, golaySextet, mem_filter, mem_univ, true_and]
      constructor
      · rintro ⟨h4, rfl⟩
        refine ⟨?_, rfl⟩
        by_contra h3
        have := golayLeader_of_wt_le3 (e := e) (by omega)
        rw [this] at hs
        exact h3 hs
      · rintro ⟨h4, rfl⟩; exact ⟨by omega, rfl⟩
    rw [this]; exact card_golaySextet_le s
  · have h3 : hammingNorm (golayLeader s) ≤ 3 := by
      have := golayLeader_wt_le s; omega
    have : golayLowWords s ⊆ {golayLeader s} := by
      intro e he
      simp only [golayLowWords, mem_filter, mem_univ, true_and] at he
      rw [mem_singleton]
      exact eq_of_syndrome_eq_of_wt (he.2.trans (golaySyndrome_golayLeader s).symm)
        (by omega)
    have := card_le_card this
    rw [card_singleton] at this
    omega

/-- **The candidate list.**  If a codeword `c` suffers a weight-4 corruption `e`, exactly
six codewords lie within Hamming distance 4 of the received word `c + e`. -/
theorem golay_candidates_card {c e : Word 24} (hc : c ∈ golayCode) (he : hammingNorm e = 4) :
    (golayCode.filter (fun c' => hammingDist (c + e) c' ≤ 4)).card = 6 := by
  rw [← card_golaySextet (golayLeader_wt_of_wt4 he)]
  refine card_bij' (fun c' _ => c + e + c') (fun e' _ => c + e + e') ?_ ?_ ?_ ?_
  · intro c' hc'
    simp only [mem_filter] at hc'
    simp only [golaySextet, mem_filter, mem_univ, true_and]
    have hd : hammingNorm (c + e + c') ≤ 4 := by
      rw [hammingDist_eq_hammingNorm] at hc'
      have : c + e - c' = c + e + c' := by
        rw [sub_eq_add_neg]; congr 1; funext j
        have : ∀ a : ZMod 2, -a = a := by decide
        exact this _
      rw [this] at hc'; exact hc'.2
    have hsyn : golaySyndrome (c + e + c') = golaySyndrome e := by
      rw [golaySyndrome_add, golaySyndrome_add, golaySyndrome_of_mem hc,
        golaySyndrome_of_mem hc'.1, zero_add, add_zero]
    refine ⟨?_, hsyn⟩
    have hw := golayLeader_wt_of_wt4 he
    by_contra h4
    have := golayLeader_of_wt_le3 (e := c + e + c') (by omega)
    rw [hsyn] at this
    rw [this] at hw
    exact h4 hw
  · intro e' he'
    simp only [golaySextet, mem_filter, mem_univ, true_and] at he'
    simp only [mem_filter]
    refine ⟨?_, ?_⟩
    · have := mem_golayCode_add_of_syndrome_eq he'.2
      have h2 := add_mem_golayCode hc this
      rwa [add_comm e' e, ← add_assoc] at h2
    · rw [hammingDist_eq_hammingNorm]
      have : c + e - (c + e + e') = e' := by
        rw [sub_eq_add_neg]
        funext j
        simp only [Pi.add_apply, Pi.neg_apply]
        have : ∀ a b : ZMod 2, a + -(a + b) = b := by decide
        exact this _ _
      rw [this, he'.1]
  · intro c' _
    show c + e + (c + e + c') = c'
    rw [← add_assoc, word_add_self, zero_add]
  · intro e' _
    show c + e + (c + e + e') = e'
    rw [← add_assoc, word_add_self, zero_add]

/-! ### The clarification layer: exact information cost -/

/-- **Universal clarification floor.**  For *any* 4096-word substrate in `𝔽₂²⁴`, a receiver
that sees the corrupted word plus a side observation `σ e ∈ Fin K` of the corruption can
correct every corruption of weight `≤ 4` only if `K ≥ 4` (at least 2 bits). -/
theorem side_info_floor_universal {K : ℕ} (C : Finset (Word 24)) (hC : C.card = 4096)
    (σ : Word 24 → Fin K) (D : Word 24 → Fin K → Word 24)
    (hD : ∀ c ∈ C, ∀ e : Word 24, hammingNorm e ≤ 4 → D (c + e) (σ e) = c) : 4 ≤ K := by
  have := card_mul_ballVol_le_side_info C σ D 4 hD
  rw [hC, ballVol_24_4] at this
  omega

/-- **Golay needs six labels.**  For `G₂₄`, any side observation that lets the receiver
correct all corruptions of weight `≤ 4` takes at least 6 values (3 bits). -/
theorem golay_side_info_needs_six {K : ℕ} (σ : Word 24 → Fin K)
    (D : Word 24 → Fin K → Word 24)
    (hD : ∀ c ∈ golayCode, ∀ e : Word 24, hammingNorm e ≤ 4 → D (c + e) (σ e) = c) :
    6 ≤ K := by
  obtain ⟨s, hs⟩ : ∃ s : Word 12, hammingNorm (golayLeader s) = 4 := by
    have h := golayLeader_wt_count.2.2.2.2
    obtain ⟨s, hs⟩ := card_pos.1 (by rw [h]; norm_num :
      0 < (univ.filter (fun s : Word 12 => hammingNorm (golayLeader s) = 4)).card)
    exact ⟨s, (mem_filter.1 hs).2⟩
  have hinj : Set.InjOn σ (golaySextet s : Set (Word 24)) := by
    intro e he e' he' hσ
    simp only [golaySextet, coe_filter, mem_univ, true_and, Set.mem_setOf_eq] at he he'
    have hc : e + e' ∈ golayCode := mem_golayCode_add_of_syndrome_eq (he.2.trans he'.2.symm)
    have h1 := hD 0 (by rw [mem_golayCode_iff]; funext i; simp [golaySyndrome, dot]) e
      (by omega)
    have h2 := hD (e + e') hc e' (by omega)
    rw [zero_add] at h1
    rw [add_assoc, word_add_self, add_zero, ← hσ, h1] at h2
    exact (add_eq_zero_iff_eq.1 h2.symm)
  have := card_le_card_of_injOn σ (fun _ _ => mem_univ _) hinj
  rw [card_golaySextet hs, card_univ, Fintype.card_fin] at this
  exact this

/-- **Six labels suffice for Golay.**  There is a side observation with 6 values (3 bits)
and a decoding rule that recovers the codeword for every corruption of weight `≤ 4`. -/
theorem golay_side_info_six_suffice :
    ∃ (σ : Word 24 → Fin 6) (D : Word 24 → Fin 6 → Word 24),
      ∀ c ∈ golayCode, ∀ e : Word 24, hammingNorm e ≤ 4 → D (c + e) (σ e) = c := by
  classical
  have emb : ∀ s : Word 12, golayLowWords s ↪ Fin 6 := fun s =>
    (Fintype.equivFin (golayLowWords s)).toEmbedding.trans
      (Fin.castLEEmb (by simpa using card_golayLowWords_le s))
  let σ : Word 24 → Fin 6 := fun e =>
    if h : hammingNorm e ≤ 4 then emb (golaySyndrome e) ⟨e, by simp [golayLowWords, h]⟩ else 0
  let back : Word 12 → Fin 6 → Word 24 := fun s k =>
    if h : ∃ x : golayLowWords s, emb s x = k then (Classical.choose h).1 else 0
  refine ⟨σ, fun y k => y + back (golaySyndrome y) k, ?_⟩
  intro c hc e he
  have hsyn : golaySyndrome (c + e) = golaySyndrome e := by
    rw [golaySyndrome_add, golaySyndrome_of_mem hc, zero_add]
  simp only [hsyn, σ, dif_pos he, back]
  have hex : ∃ x : golayLowWords (golaySyndrome e),
      emb (golaySyndrome e) x = emb (golaySyndrome e) ⟨e, by simp [golayLowWords, he]⟩ :=
    ⟨_, rfl⟩
  rw [dif_pos hex]
  have := (emb (golaySyndrome e)).injective (Classical.choose_spec hex)
  rw [this, add_assoc, word_add_self, add_zero]

/-- **Codeword parity questions are syndrome functions** (generalised "Lemma EIO"):
the parity of a corruption along any codeword is determined by the syndrome, so it is the
same for all six members of a sextet and carries no branch information. -/
theorem dot_golayEncode (m : Word 12) (y : Word 24) :
    dot (golayEncode m) y = ∑ i, m i * golaySyndrome y i := by
  simp only [dot, golayEncode, golaySyndrome, Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
  simp_rw [Finset.sum_mul]
  rw [Finset.sum_comm]
  apply sum_congr rfl; intro i _
  rw [Finset.mul_sum]
  apply sum_congr rfl; intro j _
  ring

theorem codeword_parity_constant_on_coset {q e e' : Word 24} (hq : q ∈ golayCode)
    (h : golaySyndrome e = golaySyndrome e') : dot q e = dot q e' := by
  obtain ⟨m, rfl⟩ := mem_golayCode.1 hq
  rw [dot_golayEncode, dot_golayEncode, h]

/-- **No silent miscorrection at weight 4.**  After a weight-4 corruption of a Golay
codeword, every codeword is at distance at least 4 from the received word, so a decoder
that only accepts codewords within distance 3 never silently outputs a wrong codeword:
the failure is always *flagged* (handed to the negative-space layer). -/
theorem golay_no_silent_weight4 {c e c' : Word 24} (hc : c ∈ golayCode)
    (he : hammingNorm e = 4) (hc' : c' ∈ golayCode) : 4 ≤ hammingDist (c + e) c' := by
  rw [hammingDist_eq_hammingNorm]
  have hsub : c + e - c' = c + e + c' := by
    rw [sub_eq_add_neg]; congr 1; funext j
    have : ∀ a : ZMod 2, -a = a := by decide
    exact this _
  rw [hsub]
  by_cases hcc : c = c'
  · subst hcc
    rw [add_comm c e, add_assoc, word_add_self, add_zero, he]
  · have hmem := add_mem_golayCode hc hc'
    have h0 : c + c' ≠ 0 := fun h => hcc (add_eq_zero_iff_eq.1 h)
    have h8 := golay_min_weight hmem h0
    have hle := hammingNorm_add_le (c + e + c') e
    have : c + e + c' + e = c + c' := by
      rw [show c + e + c' + e = c + c' + (e + e) by abel, word_add_self, add_zero]
    rw [this] at hle
    omega

/-- With side information of `K` values, the candidate list at any received word has at
most `K` members (any code, any length). -/
lemma card_candidates_le_side_info {n K : ℕ} (C : Finset (Word n)) (σ : Word n → Fin K)
    (D : Word n → Fin K → Word n) (r : ℕ)
    (hD : ∀ c ∈ C, ∀ e : Word n, hammingNorm e ≤ r → D (c + e) (σ e) = c) (y : Word n) :
    (C.filter (fun c => hammingDist y c ≤ r)).card ≤ K := by
  have hinj : Set.InjOn (fun c => σ (y - c)) ↑(C.filter (fun c => hammingDist y c ≤ r)) := by
    intro c hc c' hc' h
    simp only [coe_filter, Set.mem_setOf_eq] at hc hc'
    have e1 := hD c hc.1 (y - c) (by rw [← hammingDist_eq_hammingNorm]; exact hc.2)
    have e2 := hD c' hc'.1 (y - c') (by rw [← hammingDist_eq_hammingNorm]; exact hc'.2)
    simp only [add_sub_cancel] at e1 e2
    simp only at h
    rw [← e1, ← e2, h]
  have := card_le_card_of_injOn _ (fun _ _ => mem_univ _) hinj
  simpa using this

/-- **Six labels are forced by minimum distance 8.**  For *every* 4096-word length-24
substrate (linear or not) with minimum distance at least 8, any side observation that lets
the receiver correct all corruptions of weight `≤ 4` takes at least 6 values.  Hence a
design with a cheaper clarification layer than Golay must have two codewords at distance
`≤ 7`, i.e. it must give up Golay's guarantee that weight-4 failures are never silent. -/
theorem side_info_needs_six_of_dist8 {K : ℕ} (C : Finset (Word 24)) (hC : C.card = 4096)
    (hd : ∀ c ∈ C, ∀ c' ∈ C, c ≠ c' → 8 ≤ hammingDist c c')
    (σ : Word 24 → Fin K) (D : Word 24 → Fin K → Word 24)
    (hD : ∀ c ∈ C, ∀ e : Word 24, hammingNorm e ≤ 4 → D (c + e) (σ e) = c) : 6 ≤ K := by
  by_contra hK
  push_neg at hK
  set L : Word 24 → ℕ := fun y => (C.filter (fun c => hammingDist y c ≤ 4)).card
  have htot : ∑ y, L y = 4096 * 12951 := by
    simp only [L, card_eq_sum_ones, sum_filter]
    rw [sum_comm]
    rw [sum_congr rfl (g := fun _ => 12951)]
    · rw [sum_const, hC, smul_eq_mul]
    · intro c _
      rw [← sum_filter, ← card_eq_sum_ones, card_ball, ballVol_24_4]
  set Near := C.biUnion (fun c => univ.filter (fun y : Word 24 => hammingDist y c ≤ 3))
  have hNear : Near.card = 4096 * 2325 := by
    rw [card_biUnion]
    · rw [sum_congr rfl (fun c _ => card_ball c 3), sum_const, hC, smul_eq_mul]
      rfl
    · intro c hc c' hc' hne
      rw [Function.onFun, disjoint_left]
      intro y hy hy'
      simp only [mem_filter, mem_univ, true_and] at hy hy'
      have := hd c hc c' hc' hne
      have := hammingDist_triangle c y c'
      rw [hammingDist_comm c y] at this
      omega
  have hLnear : ∀ y ∈ Near, L y ≤ 1 := by
    intro y hy
    obtain ⟨c0, hc0, hy0⟩ := mem_biUnion.1 hy
    simp only [mem_filter, mem_univ, true_and] at hy0
    apply card_le_one.2
    intro a ha b hb
    simp only [mem_filter] at ha hb
    have ha0 : a = c0 := by
      by_contra hne
      have := hd a ha.1 c0 hc0 hne
      have := hammingDist_triangle a y c0
      rw [hammingDist_comm a y] at this
      omega
    have hb0 : b = c0 := by
      by_contra hne
      have := hd b hb.1 c0 hc0 hne
      have := hammingDist_triangle b y c0
      rw [hammingDist_comm b y] at this
      omega
    rw [ha0, hb0]
  have hLall : ∀ y, L y ≤ K := fun y => card_candidates_le_side_info C σ D 4 hD y
  have hsplit : ∑ y, L y = ∑ y ∈ Near, L y + ∑ y ∈ univ \ Near, L y := by
    rw [← sum_union disjoint_sdiff, union_sdiff_of_subset (subset_univ _)]
  have h1 : ∑ y ∈ Near, L y ≤ Near.card * 1 := by
    rw [mul_one, card_eq_sum_ones]; exact sum_le_sum hLnear
  have h2 : ∑ y ∈ univ \ Near, L y ≤ (univ \ Near).card * K := by
    rw [card_eq_sum_ones, sum_mul, one_mul]; exact sum_le_sum (fun y _ => hLall y)
  have h3 : (univ \ Near).card = 7254016 := by
    rw [card_sdiff_of_subset (subset_univ _), card_univ, card_word, hNear]
    norm_num
  rw [h3] at h2
  rw [hNear] at h1
  rw [hsplit] at htot
  omega

/-- Moving from `x` towards `y` along `k` of the coordinates where they differ. -/
lemma exists_split {n : ℕ} (x y : Word n) (k : ℕ) (hk : k ≤ hammingDist x y) :
    ∃ e : Word n, hammingNorm e = k ∧ hammingDist (x + e) y = hammingDist x y - k := by
  set S := univ.filter (fun j => x j ≠ y j)
  have hS : S.card = hammingDist x y := rfl
  obtain ⟨T, hTS, hT⟩ := exists_subset_card_eq (s := S) (n := k) (by omega)
  refine ⟨fun j => if j ∈ T then y j - x j else 0, ?_, ?_⟩
  · unfold hammingNorm
    rw [← hT]
    congr 1
    ext j
    simp only [mem_filter, mem_univ, true_and]
    by_cases hj : j ∈ T
    · simp only [hj, if_true, iff_true]
      have := hTS hj
      simp only [S, mem_filter, mem_univ, true_and] at this
      exact sub_ne_zero.2 (Ne.symm this)
    · simp [hj]
  · have : univ.filter (fun j => (x + fun j => if j ∈ T then y j - x j else 0) j ≠ y j)
        = S \ T := by
      ext j
      simp only [mem_filter, mem_univ, true_and, Pi.add_apply, mem_sdiff, S]
      by_cases hj : j ∈ T
      · simp [hj]
      · simp [hj]
    unfold hammingDist
    rw [this, card_sdiff_of_subset hTS, hT]

/-- **Trade-off theorem (silent errors vs. clarification cost).**  For every 4096-word
length-24 substrate whose decoder corrects all corruptions of weight `≤ 3`, either some
weight-4 corruption is silently decoded to a *different codeword*, or every side-information
layer that resolves all corruptions of weight `≤ 4` needs at least 6 labels.  Golay sits in
the second case, with exactly 6 labels. -/
theorem silent_or_six_labels (C : Finset (Word 24)) (hC : C.card = 4096)
    (D : Word 24 → Word 24) (hD : ∀ c ∈ C, ∀ e : Word 24, hammingNorm e ≤ 3 → D (c + e) = c) :
    (∃ c ∈ C, ∃ e : Word 24, hammingNorm e = 4 ∧ D (c + e) ∈ C ∧ D (c + e) ≠ c) ∨
    (∀ (K : ℕ) (σ : Word 24 → Fin K) (D' : Word 24 → Fin K → Word 24),
      (∀ c ∈ C, ∀ e : Word 24, hammingNorm e ≤ 4 → D' (c + e) (σ e) = c) → 6 ≤ K) := by
  by_cases hd : ∀ c ∈ C, ∀ c' ∈ C, c ≠ c' → 8 ≤ hammingDist c c'
  · exact Or.inr fun K σ D' hD' => side_info_needs_six_of_dist8 C hC hd σ D' hD'
  · left
    push_neg at hd
    obtain ⟨c, hc, c', hc', hne, hlt⟩ := hd
    have hdec : ∀ y : Word 24, ∀ a ∈ C, hammingDist y a ≤ 3 → D y = a := by
      intro y a ha hy
      have := hD a ha (y - a) (by rwa [← hammingDist_eq_hammingNorm])
      simpa using this
    by_cases h7 : hammingDist c c' = 7
    · obtain ⟨e, he, hdist⟩ := exists_split c c' 4 (by omega)
      refine ⟨c, hc, e, he, ?_, ?_⟩
      · rw [hdec (c + e) c' hc' (by omega)]; exact hc'
      · rw [hdec (c + e) c' hc' (by omega)]; exact Ne.symm hne
    · exfalso
      obtain ⟨e, he, hdist⟩ := exists_split c c' (min 3 (hammingDist c c')) (min_le_right _ _)
      have h1 := hD c hc e (by rw [he]; exact min_le_left _ _)
      have h2 := hdec (c + e) c' hc' (by rw [hdist]; omega)
      exact hne (h1.symm.trans h2)

end GLM
