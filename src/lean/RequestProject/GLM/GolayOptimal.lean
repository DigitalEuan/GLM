module

public import RequestProject.GLM.Golay

/-!
# The Golay substrate is optimal in its regime

*Created 31 December 2026 (installed into the build tree from `source_material/ToDo/dimensions_aristotle/RequestProject/GLM/GolayOptimal.lean`; the supplied copy is unchanged, directive D22).*

Main results:

* `GLM.golay_successProb` : the exact BSC success probability of `G₂₄` with the syndrome
  decoder, `w₀ + 24 w₁ + 276 w₂ + 2024 w₃ + 1771 w₄` where `wᵢ = pⁱ (1-p)^(24-i)`.
* `GLM.golay_optimal` : **no** substrate of 4096 words in `𝔽₂²⁴` (linear or not), with
  **any** decoder, has a higher probability of correct decoding on any binary symmetric
  channel with `p ≤ 1/2`.
* `GLM.no_substrate_corrects_all_weight4` : no 4096-word substrate in `𝔽₂²⁴` can correct
  every corruption of weight `4` (the six-way ambiguity is not a Golay artefact).
* `GLM.golay_corrects_weight_le3` : the Golay decoder corrects every corruption of
  weight `≤ 3`.
* `GLM.weight4_resolvable_le` : any 4096-word substrate that corrects all corruptions of
  weight `≤ 3` corrects at most `4096 · 1771` of the `4096 · 10626` weight-4 events
  (exactly one sixth); `GLM.golay_weight4_resolved` : Golay meets this ceiling exactly.
* `GLM.negative_space_floor` : for every 4096-word substrate and decoder, at least
  `4096 · 1771` received words (43.24 %) are decoded at distance `≥ 4`;
  `GLM.golay_dist_le_four` : for Golay all of those are at distance exactly `4`.
-/

@[expose] public section

open Finset

namespace GLM

/-! ### Linear-algebra bookkeeping -/

lemma word_add_self {n : ℕ} (x : Word n) : x + x = 0 := by
  funext j
  have : ∀ a : ZMod 2, a + a = 0 := by decide
  simpa using this (x j)

lemma dot_add_right {n : ℕ} (x y z : Word n) : dot x (y + z) = dot x y + dot x z := by
  simp [dot, mul_add, sum_add_distrib]

lemma golaySyndrome_add (x y : Word 24) :
    golaySyndrome (x + y) = golaySyndrome x + golaySyndrome y := by
  funext i; simp [golaySyndrome, dot_add_right]

lemma golaySyndrome_encode (m : Word 12) : golaySyndrome (golayEncode m) = 0 := by
  funext i
  simp only [golaySyndrome, golayEncode, dot, Pi.zero_apply]
  simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
  simp_rw [Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_eq_zero
  intro k _
  have h := golayRow_dot_golayRow i k
  simp only [dot] at h
  calc ∑ j, golayRow i j * (m k * golayRow k j) = m k * ∑ j, golayRow i j * golayRow k j := by
        rw [Finset.mul_sum]; apply Finset.sum_congr rfl; intro j _; ring
    _ = 0 := by rw [h, mul_zero]

lemma golaySyndrome_of_mem {c : Word 24} (hc : c ∈ golayCode) : golaySyndrome c = 0 := by
  obtain ⟨m, rfl⟩ := mem_golayCode.1 hc
  exact golaySyndrome_encode m

lemma golayEncode_add (m m' : Word 12) :
    golayEncode (m + m') = golayEncode m + golayEncode m' := by
  simp [golayEncode, add_smul, sum_add_distrib]

lemma golayEncode_injective : Function.Injective golayEncode := by
  intro m m' h
  have h2 : golayEncode (m + m') = 0 := by rw [golayEncode_add, h, word_add_self]
  have := golayEncode_eq_zero _ h2
  have h3 : m' = m' + (m + m') := by rw [this, add_zero]
  rw [h3, add_comm m m', ← add_assoc, word_add_self, zero_add]

/-- `G₂₄` has exactly `2¹² = 4096` codewords. -/
theorem card_golayCode : golayCode.card = 4096 := by
  rw [golayCode, card_image_of_injective _ golayEncode_injective, card_univ]
  simp [Word, ZMod.card]

lemma golayLeader_injective : Function.Injective golayLeader := by
  intro s s' h
  rw [← golaySyndrome_golayLeader s, ← golaySyndrome_golayLeader s', h]

lemma add_mem_golayCode {c c' : Word 24} (hc : c ∈ golayCode) (hc' : c' ∈ golayCode) :
    c + c' ∈ golayCode := by
  obtain ⟨m, rfl⟩ := mem_golayCode.1 hc
  obtain ⟨m', rfl⟩ := mem_golayCode.1 hc'
  exact mem_golayCode.2 ⟨m + m', golayEncode_add m m'⟩

/-- Every word is `c + golayLeader s` with `c ∈ G₂₄` and `s` its syndrome. -/
lemma exists_code_add_leader (y : Word 24) :
    ∃ c ∈ golayCode, y = c + golayLeader (golaySyndrome y) := by
  have hsurj := Finset.surj_on_of_inj_on_of_card_le
    (s := golayCode ×ˢ (univ : Finset (Word 12))) (t := (univ : Finset (Word 24)))
    (fun cs _ => cs.1 + golayLeader cs.2) (fun _ _ => mem_univ _)
    (by
      rintro ⟨c, s⟩ ⟨c', s'⟩ h h' heq
      simp only [mem_product, mem_univ, and_true] at h h'
      simp only at heq
      have hs : s = s' := by
        have := congrArg golaySyndrome heq
        rwa [golaySyndrome_add, golaySyndrome_add, golaySyndrome_of_mem h,
          golaySyndrome_of_mem h', golaySyndrome_golayLeader, golaySyndrome_golayLeader,
          zero_add, zero_add] at this
      subst hs
      simp only [Prod.mk.injEq, and_true]
      exact add_right_cancel heq)
    (by
      rw [card_product, card_golayCode]
      simp only [card_univ]
      rw [card_word, card_word]; norm_num)
  obtain ⟨⟨c, s⟩, hcs, hy⟩ := hsurj y (mem_univ _)
  simp only [mem_product, mem_univ, and_true] at hcs
  simp only at hy
  refine ⟨c, hcs, ?_⟩
  rw [hy, golaySyndrome_add, golaySyndrome_of_mem hcs, golaySyndrome_golayLeader, zero_add]

/-- `G₂₄` is exactly the kernel of its syndrome map. -/
theorem mem_golayCode_iff (y : Word 24) : y ∈ golayCode ↔ golaySyndrome y = 0 := by
  refine ⟨golaySyndrome_of_mem, fun h => ?_⟩
  obtain ⟨c, hc, hy⟩ := exists_code_add_leader y
  rw [hy, h, golayLeader_zero, add_zero]; exact hc

/-- Minimum distance `8`: every nonzero codeword has weight at least `8`. -/
theorem golay_min_weight {c : Word 24} (hc : c ∈ golayCode) (h0 : c ≠ 0) :
    8 ≤ hammingNorm c := by
  obtain ⟨m, rfl⟩ := mem_golayCode.1 hc
  refine golayEncode_wt_ge m ?_
  rintro rfl
  apply h0
  simp [golayEncode]

/-- Weight enumerator of `G₂₄`: `1 + 759 z⁸ + 2576 z¹² + 759 z¹⁶ + z²⁴`. -/
theorem golay_weight_enumerator :
    (golayCode.filter (fun c => hammingNorm c = 0)).card = 1 ∧
    (golayCode.filter (fun c => hammingNorm c = 8)).card = 759 ∧
    (golayCode.filter (fun c => hammingNorm c = 12)).card = 2576 ∧
    (golayCode.filter (fun c => hammingNorm c = 16)).card = 759 ∧
    (golayCode.filter (fun c => hammingNorm c = 24)).card = 1 := by
  simp only [golayCode, filter_image, card_image_of_injective _ golayEncode_injective]
  exact golayEncode_wt_count

lemma hammingNorm_add_le {n : ℕ} (x y : Word n) :
    hammingNorm (x + y) ≤ hammingNorm x + hammingNorm y := by
  unfold hammingNorm
  calc (univ.filter (fun j => (x + y) j ≠ 0)).card
      ≤ (univ.filter (fun j => x j ≠ 0) ∪ univ.filter (fun j => y j ≠ 0)).card := by
        apply card_le_card
        intro j hj
        simp only [mem_filter, mem_univ, true_and, mem_union, Pi.add_apply] at hj ⊢
        by_contra h
        push_neg at h
        rw [h.1, h.2, add_zero] at hj
        exact hj rfl
    _ ≤ _ := card_union_le _ _

/-! ### Decoding regions and the exact success probability -/

theorem golay_region {c : Word 24} (hc : golaySyndrome c = 0) :
    univ.filter (fun y => golayDecode y = c) = univ.image (fun s => c + golayLeader s) := by
  ext y
  simp only [mem_filter, mem_univ, true_and, mem_image]
  constructor
  · intro h
    refine ⟨golaySyndrome y, ?_⟩
    rw [← h, golayDecode, add_assoc, word_add_self, add_zero]
  · rintro ⟨s, rfl⟩
    rw [golayDecode, golaySyndrome_add, hc, golaySyndrome_golayLeader, zero_add,
      add_assoc, word_add_self, add_zero]

theorem golay_region_sum {c : Word 24} (hc : golaySyndrome c = 0) (g : ℕ → ℝ) :
    ∑ y ∈ univ.filter (fun y => golayDecode y = c), g (hammingDist y c)
      = ∑ s : Word 12, g (hammingNorm (golayLeader s)) := by
  rw [golay_region hc, sum_image]
  · apply sum_congr rfl
    intro s _
    rw [hammingDist_eq_hammingNorm, add_sub_cancel_left]
  · intro s _ s' _ h
    exact golayLeader_injective (add_left_cancel h)

theorem golay_leader_sum (g : ℕ → ℝ) :
    ∑ s : Word 12, g (hammingNorm (golayLeader s))
      = g 0 + 24 * g 1 + 276 * g 2 + 2024 * g 3 + 1771 * g 4 := by
  rw [← Finset.sum_fiberwise_of_maps_to (g := fun s => hammingNorm (golayLeader s))
    (t := range 5)]
  · obtain ⟨h0, h1, h2, h3, h4⟩ := golayLeader_wt_count
    simp only [Finset.sum_range_succ, Finset.sum_range_zero, zero_add]
    have e : ∀ i, ∑ s ∈ univ.filter (fun s : Word 12 => hammingNorm (golayLeader s) = i),
        g (hammingNorm (golayLeader s))
        = ((univ.filter (fun s : Word 12 => hammingNorm (golayLeader s) = i)).card : ℝ)
          * g i := by
      intro i
      rw [Finset.sum_congr rfl (g := fun _ => g i), sum_const, nsmul_eq_mul]
      intro s hs; simp only [mem_filter] at hs; rw [hs.2]
    rw [e 0, e 1, e 2, e 3, e 4, h0, h1, h2, h3, h4]
    push_cast; ring
  · intro s _
    have := golayLeader_wt_le s
    exact mem_range.2 (by omega)

/-- Exact probability of correct decoding of `G₂₄` on the binary symmetric channel. -/
theorem golay_successProb (p : ℝ) :
    successProb golayCode golayDecode p
      = bscWeight 24 p 0 + 24 * bscWeight 24 p 1 + 276 * bscWeight 24 p 2
        + 2024 * bscWeight 24 p 3 + 1771 * bscWeight 24 p 4 := by
  unfold successProb
  rw [Finset.sum_congr rfl
      (fun c hc => golay_region_sum (golaySyndrome_of_mem hc) (bscWeight 24 p)),
    sum_const, card_golayCode, golay_leader_sum, nsmul_eq_mul]
  push_cast
  field_simp

theorem qpBound_golay_params (p : ℝ) :
    qpBound 24 4096 3 p
      = bscWeight 24 p 0 + 24 * bscWeight 24 p 1 + 276 * bscWeight 24 p 2
        + 2024 * bscWeight 24 p 3 + 1771 * bscWeight 24 p 4 := by
  unfold qpBound
  simp only [Finset.sum_range_succ, Finset.sum_range_zero]
  norm_num [Nat.choose]
  ring

/-- **Optimality of the Golay substrate.**  For every substrate `C` of `4096 = 2¹²`
words of length 24 (linear or not) and every decoding rule `D`, on every binary
symmetric channel with crossover probability `0 ≤ p ≤ 1/2`, the probability of correct
decoding is at most that of `G₂₄` with its syndrome decoder. -/
theorem golay_optimal (C : Finset (Word 24)) (hC : C.card = 4096) (D : Word 24 → Word 24)
    {p : ℝ} (hp0 : 0 ≤ p) (hp : p ≤ 1 / 2) :
    successProb C D p ≤ successProb golayCode golayDecode p := by
  have := successProb_le_qpBound C D hp0 hp (t := 3) (by norm_num)
  rw [hC, qpBound_golay_params] at this
  rw [golay_successProb]; exact this

/-! ### Boundaries: what no 24-bit / 12-bit substrate can do -/

theorem ballVol_24_3 : ballVol 24 3 = 2325 := by decide
theorem ballVol_24_4 : ballVol 24 4 = 12951 := by decide

/-- **No substrate corrects all 4-bit corruptions.**  For every 4096-word substrate in
`𝔽₂²⁴` and every decoder there is a codeword and a weight-`≤ 4` corruption that is
decoded wrongly. -/
theorem no_substrate_corrects_all_weight4 (C : Finset (Word 24)) (hC : C.card = 4096)
    (D : Word 24 → Word 24) :
    ¬ ∀ c ∈ C, ∀ e : Word 24, hammingNorm e ≤ 4 → D (c + e) = c := by
  intro h
  have := card_mul_ballVol_le_of_corrects C D 4 h
  rw [hC, ballVol_24_4] at this
  norm_num at this

/-- The leader of the syndrome of a weight-`≤ 3` word is the word itself. -/
lemma golayLeader_of_wt_le3 {e : Word 24} (he : hammingNorm e ≤ 3) :
    golayLeader (golaySyndrome e) = e := by
  by_contra hne
  have hc : e + golayLeader (golaySyndrome e) ∈ golayCode := by
    rw [mem_golayCode_iff, golaySyndrome_add, golaySyndrome_golayLeader, word_add_self]
  have h0 : e + golayLeader (golaySyndrome e) ≠ 0 := by
    intro h
    apply hne
    have : golayLeader (golaySyndrome e) = e + (e + golayLeader (golaySyndrome e)) := by
      rw [← add_assoc, word_add_self, zero_add]
    rw [this, h, add_zero]
  have h8 := golay_min_weight hc h0
  have := hammingNorm_add_le e (golayLeader (golaySyndrome e))
  have := golayLeader_wt_le (golaySyndrome e)
  omega

/-- The Golay decoder corrects every corruption of weight `≤ 3`. -/
theorem golay_corrects_weight_le3 :
    ∀ c ∈ golayCode, ∀ e : Word 24, hammingNorm e ≤ 3 → golayDecode (c + e) = c := by
  intro c hc e he
  rw [golayDecode, golaySyndrome_add, golaySyndrome_of_mem hc, zero_add,
    golayLeader_of_wt_le3 he, add_assoc, word_add_self, add_zero]

/-- **The one-sixth ceiling.**  Any 4096-word substrate whose decoder corrects every
corruption of weight `≤ 3` corrects at most `4096 · 1771` of the `4096 · 10626`
(codeword, weight-4 corruption) events, i.e. at most one sixth of them. -/
theorem weight4_resolvable_le (C : Finset (Word 24)) (hC : C.card = 4096)
    (D : Word 24 → Word 24) (hD : ∀ c ∈ C, ∀ e : Word 24, hammingNorm e ≤ 3 → D (c + e) = c) :
    ((C ×ˢ (univ : Finset (Word 24))).filter
        (fun ce => hammingNorm ce.2 = 4 ∧ D (ce.1 + ce.2) = ce.1)).card ≤ 4096 * 1771 := by
  have := card_corrected_next_shell_le C D 3 hD
  rw [hC, ballVol_24_3] at this
  norm_num at this
  omega

/-- The number of weight-4 corruption patterns is `C(24,4) = 10626 = 6 · 1771`. -/
theorem card_weight4 : (univ.filter (fun e : Word 24 => hammingNorm e = 4)).card = 10626 := by
  have := card_sphere (0 : Word 24) 4
  simp only [hammingDist_zero_right] at this
  rw [this]; decide

/-- The Golay decoder (with its fixed tie-break) meets the one-sixth ceiling exactly. -/
theorem golay_weight4_resolved :
    ((golayCode ×ˢ (univ : Finset (Word 24))).filter
        (fun ce => hammingNorm ce.2 = 4 ∧ golayDecode (ce.1 + ce.2) = ce.1)).card
      = 4096 * 1771 := by
  have key : (golayCode ×ˢ (univ : Finset (Word 24))).filter
        (fun ce => hammingNorm ce.2 = 4 ∧ golayDecode (ce.1 + ce.2) = ce.1)
      = golayCode ×ˢ ((univ.filter (fun s : Word 12 => hammingNorm (golayLeader s) = 4)).image
          golayLeader) := by
    ext ⟨c, e⟩
    simp only [mem_filter, mem_product, mem_univ, and_true, true_and, mem_image]
    constructor
    · rintro ⟨hc, hw, hd⟩
      refine ⟨hc, golaySyndrome e, ?_, ?_⟩
      all_goals
        have h' : golayLeader (golaySyndrome e) = e := by
          rw [golayDecode, golaySyndrome_add, golaySyndrome_of_mem hc, zero_add] at hd
          calc golayLeader (golaySyndrome e)
              = (c + e) + (c + e) + golayLeader (golaySyndrome e) := by
                rw [word_add_self, zero_add]
            _ = (c + e) + c := by rw [add_assoc, hd]
            _ = e := by rw [add_comm c e, add_assoc, word_add_self, add_zero]
      · rw [h', hw]
      · exact h'
    · rintro ⟨hc, s, hs, rfl⟩
      refine ⟨hc, hs, ?_⟩
      rw [golayDecode, golaySyndrome_add, golaySyndrome_of_mem hc, zero_add,
        golaySyndrome_golayLeader, add_assoc, word_add_self, add_zero]
  rw [key, card_product, card_golayCode, card_image_of_injective _ golayLeader_injective,
    golayLeader_wt_count.2.2.2.2]

/-- **Negative-space floor.**  For every 4096-word substrate in `𝔽₂²⁴` and every decoder,
at least `4096 · 1771` of the `2²⁴` received words (a fraction `1771/4096 ≈ 43.24 %`)
are not decoded to a codeword within distance `3`. -/
theorem negative_space_floor (C : Finset (Word 24)) (hC : C.card = 4096)
    (D : Word 24 → Word 24) :
    4096 * 1771 ≤ (univ.filter (fun y => ¬ (D y ∈ C ∧ hammingDist y (D y) ≤ 3))).card := by
  have h1 := card_near_le C D 3
  rw [hC, ballVol_24_3] at h1
  have h2 := Finset.card_filter_add_card_filter_not
    (s := (univ : Finset (Word 24))) (fun y => D y ∈ C ∧ hammingDist y (D y) ≤ 3)
  rw [card_univ, card_word] at h2
  omega

/-- For `G₂₄` every received word is decoded at distance `≤ 4` (covering radius `4`);
together with `golay_corrects_weight_le3` and `negative_space_floor` this says that the
Golay negative space is as small and as shallow as possible. -/
theorem golay_dist_le_four (y : Word 24) : hammingDist y (golayDecode y) ≤ 4 := by
  rw [golayDecode, hammingDist_comm, hammingDist_eq_hammingNorm, add_sub_cancel_left]
  exact golayLeader_wt_le _

/-- **Information boundary for 4-bit correction.**  A length-24 substrate that corrects
every corruption of weight `≤ 4` has at most `1295` words (fewer than `2^10.34`): carrying
11 or 12 bits per 24-bit symbol is incompatible with unique 4-bit correction. -/
theorem card_le_of_corrects_weight4 (C : Finset (Word 24)) (D : Word 24 → Word 24)
    (hD : ∀ c ∈ C, ∀ e : Word 24, hammingNorm e ≤ 4 → D (c + e) = c) : C.card ≤ 1295 := by
  have := card_mul_ballVol_le_of_corrects C D 4 hD
  rw [ballVol_24_4] at this
  omega

/-- A length-24 substrate that corrects every corruption of weight `≤ 3` has at most
`7216` words; `G₂₄` (4096 words) is inside this boundary. -/
theorem card_le_of_corrects_weight3 (C : Finset (Word 24)) (D : Word 24 → Word 24)
    (hD : ∀ c ∈ C, ∀ e : Word 24, hammingNorm e ≤ 3 → D (c + e) = c) : C.card ≤ 7216 := by
  have := card_mul_ballVol_le_of_corrects C D 3 hD
  rw [ballVol_24_3] at this
  omega

/-- **Completion under erasures (task T1).**  Two Golay codewords that agree outside a set
of at most 7 coordinates are equal: any 7 erased coordinates can be completed uniquely. -/
theorem golay_erasure_unique {c c' : Word 24} (hc : c ∈ golayCode) (hc' : c' ∈ golayCode)
    (S : Finset (Fin 24)) (hS : S.card ≤ 7) (hagree : ∀ j ∉ S, c j = c' j) : c = c' := by
  by_contra hne
  have h0 : c + c' ≠ 0 := by
    intro h
    apply hne
    calc c = c + (c' + c') := by rw [word_add_self, add_zero]
      _ = (c + c') + c' := by rw [add_assoc]
      _ = c' := by rw [h, zero_add]
  have h8 := golay_min_weight (add_mem_golayCode hc hc') h0
  have hsub : (univ.filter (fun j => (c + c') j ≠ 0)) ⊆ S := by
    intro j hj
    simp only [mem_filter, mem_univ, true_and, Pi.add_apply] at hj
    by_contra hjS
    rw [hagree j hjS, ← two_mul] at hj
    exact hj (by
      have : (2 : ZMod 2) = 0 := rfl
      rw [this, zero_mul])
  have := card_le_card hsub
  unfold hammingNorm at h8
  omega

end GLM
