import RequestProject.GLM.CheapMirror

/-!
# A substrate whose mirror needs only five labels

`mirror5Code` is a binary linear `[24,12]` code with parity-check matrix `H = [A | I₁₂]`,
where the twelve columns of `A` are the 12-bit masks in `mirror5Col`.  (`A` is a 2 × 2 block
matrix of 6 × 6 circulants with first columns `29, 9, 7, 5`; it was found by an exhaustive
enumeration of that family, see `experiments/mirror5/`.  Nothing below depends on how it was
found: every property is re-checked here.)

* `mirror5_five_labels_suffice` : a mirror with five labels resolves every corruption of
  weight `≤ 4` (Golay needs six, `golay_side_info_needs_six`).
* `mirror5_needs_five` : five is exactly what this code needs.
* `mirror5_min_weight`, `mirror5_has_weight5` : its minimum distance is `5`, so by
  `cheap_mirror_forces_early_ambiguity` the price is early ambiguity, and in fact
* `mirror5_single_flip_ambiguous` : *every* single-bit corruption leaves at least four
  codewords within distance 4, so the mirror must be consulted even after one bit flip.
-/

open Finset

namespace GLM

/-- The twelve columns of `A` in `H = [A | I₁₂]`, as 12-bit masks. -/
def mirror5Col : List ℕ := [477, 954, 1845, 3627, 3159, 2286, 329, 658, 1316, 2569, 1106, 2212]

/-- The rows of `H = [A | I₁₂]` as 24-bit masks (bit `j` is column `j`); row `i` has the
bits of `mirror5Col` in position `i` on the left and the unit vector `eᵢ` on the right. -/
def mirror5RowMasks : List ℕ :=
  [4701, 9402, 18741, 33387, 66711, 133422, 263281, 526499, 1048903, 2097806, 4195612, 8391224]

/-- Row `i` of the parity-check matrix. -/
def mirror5Row (i : Fin 12) : Word 24 := toWord (mirror5RowMasks.getD i 0)

/-- Syndrome with respect to `H`. -/
def mirror5Syndrome (y : Word 24) : Word 12 := fun i => dot (mirror5Row i) y

/-- The rows of the systematic generator matrix `[I₁₂ | Aᵀ]` as 24-bit masks:
row `j` is `2ʲ + mirror5Col[j] · 2¹²`. -/
def mirror5GenMasks : List ℕ :=
  [1953793, 3907586, 7557124, 14856200, 12939280, 9363488, 1347648, 2695296, 5390592,
    10523136, 4531200, 9062400]

/-- Generator row `j`. -/
def mirror5Gen (j : Fin 12) : Word 24 := toWord (mirror5GenMasks.getD j 0)

/-- The systematic encoder `𝔽₂¹² → 𝔽₂²⁴`. -/
def mirror5Encode (m : Word 12) : Word 24 := ∑ j, m j • mirror5Gen j

/-- The five-label substrate. -/
def mirror5Code : Finset (Word 24) := univ.image mirror5Encode

/-! ### Computed objects (used only to organise the finite checks) -/

/-- Mask-level syndrome index. -/
def mirror5MaskSyn (v : ℕ) : ℕ :=
  ((List.range 12).foldl (fun a j => if v.testBit j then a ^^^ mirror5Col.getD j 0 else a) 0)
    ^^^ (v >>> 12)

/-- The low-weight masks bucketed by syndrome index. -/
def mirror5Table : Array (List ℕ) :=
  lowWeightMasks.foldl (fun acc v => acc.modify (mirror5MaskSyn v) (v :: ·))
    (Array.replicate 4096 [])

/-- The bucket of a syndrome, as a list of masks. -/
def mirror5Bucket (s : Word 12) : List ℕ := mirror5Table[synIdx s]!

/-- The bucket of a syndrome, as a set of words. -/
def mirror5Fiber (s : Word 12) : Finset (Word 24) := ((mirror5Bucket s).map toWord).toFinset

/-! ### Finite checks -/

theorem mirror5Bucket_syndrome :
    ∀ s : Word 12, ∀ v ∈ mirror5Bucket s, mirror5Syndrome (toWord v) = s := by
  native_decide

theorem mirror5Bucket_weight :
    ∀ s : Word 12, ∀ v ∈ mirror5Bucket s, hammingNorm (toWord v : Word 24) ≤ 4 := by
  native_decide

theorem mirror5Fiber_card_le : ∀ s : Word 12, (mirror5Fiber s).card ≤ 5 := by
  native_decide

theorem mirror5Fiber_card_sum : ∑ s : Word 12, (mirror5Fiber s).card = 12951 := by
  native_decide

theorem mirror5Fiber_card_five : ∃ s : Word 12, (mirror5Fiber s).card = 5 := by
  native_decide

theorem mirror5Bucket_weight1 :
    ∀ s : Word 12, ∀ v ∈ mirror5Bucket s, hammingNorm (toWord v : Word 24) = 1 →
      4 ≤ (mirror5Fiber s).card := by
  native_decide

theorem mirror5Row_dot_gen : ∀ i j : Fin 12, dot (mirror5Row i) (mirror5Gen j) = 0 := by
  native_decide

/-- The columns listed in `mirror5Col` are the left half of `H` (documentation check). -/
theorem mirror5RowMasks_spec : ∀ i j : Fin 12,
    (mirror5RowMasks.getD i 0).testBit j = (mirror5Col.getD j 0).testBit i ∧
    (mirror5GenMasks.getD j 0) = 2 ^ (j : ℕ) + mirror5Col.getD j 0 * 2 ^ 12 := by
  native_decide

theorem mirror5Encode_eq_zero : ∀ m : Word 12, mirror5Encode m = 0 → m = 0 := by
  native_decide

theorem mirror5Encode_info :
    ∀ m : Word 12, ∀ j : Fin 12, mirror5Encode m ⟨j, by omega⟩ = m j := by
  native_decide

theorem mirror5Row_check :
    ∀ i k : Fin 12, mirror5Row i ⟨12 + k, by omega⟩ = if i = k then 1 else 0 := by
  native_decide

/-- Every nonzero codeword has weight at least `5`. -/
theorem mirror5_min_weight :
    ∀ m : Word 12, m ≠ 0 → 5 ≤ hammingNorm (mirror5Encode m) := by
  native_decide

theorem mirror5_has_weight5_msg : ∃ m : Word 12, hammingNorm (mirror5Encode m) = 5 := by
  native_decide

attribute [irreducible] mirror5Table mirror5Code

lemma mem_mirror5Fiber_iff {s : Word 12} {e : Word 24} :
    e ∈ mirror5Fiber s ↔ ∃ v ∈ mirror5Bucket s, toWord v = e := by
  simp [mirror5Fiber]

lemma mirror5Fiber_spec (s : Word 12) (e : Word 24) (he : e ∈ mirror5Fiber s) :
    mirror5Syndrome e = s ∧ hammingNorm e ≤ 4 := by
  obtain ⟨v, hv, rfl⟩ := mem_mirror5Fiber_iff.1 he
  exact ⟨mirror5Bucket_syndrome s v hv, mirror5Bucket_weight s v hv⟩

lemma mirror5Fiber_weight1 (s : Word 12) (e : Word 24) (he : e ∈ mirror5Fiber s)
    (h1 : hammingNorm e = 1) : 4 ≤ (mirror5Fiber s).card := by
  obtain ⟨v, hv, rfl⟩ := mem_mirror5Fiber_iff.1 he
  exact mirror5Bucket_weight1 s v hv h1

attribute [irreducible] mirror5Fiber

/-! ### Linear-algebra bookkeeping -/

lemma mirror5Syndrome_add (x y : Word 24) :
    mirror5Syndrome (x + y) = mirror5Syndrome x + mirror5Syndrome y := by
  funext i; simp [mirror5Syndrome, dot_add_right]

lemma mirror5Syndrome_encode (m : Word 12) : mirror5Syndrome (mirror5Encode m) = 0 := by
  funext i
  simp only [mirror5Syndrome, mirror5Encode, dot, Pi.zero_apply, Finset.sum_apply,
    Pi.smul_apply, smul_eq_mul]
  simp_rw [Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_eq_zero
  intro k _
  have h := mirror5Row_dot_gen i k
  simp only [dot] at h
  calc ∑ j, mirror5Row i j * (m k * mirror5Gen k j)
        = m k * ∑ j, mirror5Row i j * mirror5Gen k j := by
          rw [Finset.mul_sum]; apply Finset.sum_congr rfl; intro j _; ring
    _ = 0 := by rw [h, mul_zero]

lemma mirror5Encode_add (m m' : Word 12) :
    mirror5Encode (m + m') = mirror5Encode m + mirror5Encode m' := by
  simp [mirror5Encode, add_smul, sum_add_distrib]

lemma mirror5Encode_injective : Function.Injective mirror5Encode := by
  intro m m' h
  have h2 : mirror5Encode (m + m') = 0 := by rw [mirror5Encode_add, h, word_add_self]
  have := mirror5Encode_eq_zero _ h2
  have h3 : m' = m' + (m + m') := by rw [this, add_zero]
  rw [h3, add_comm m m', ← add_assoc, word_add_self, zero_add]

/-- The substrate has `2¹² = 4096` codewords. -/
theorem card_mirror5Code : mirror5Code.card = 4096 := by
  unfold mirror5Code
  rw [card_image_of_injective _ mirror5Encode_injective, card_univ]
  simp [Word, ZMod.card]

lemma mem_mirror5Code {c : Word 24} : c ∈ mirror5Code ↔ ∃ m, mirror5Encode m = c := by
  unfold mirror5Code; simp

/-- A word vanishing on the information coordinates and with zero syndrome is zero. -/
lemma eq_zero_of_info_zero {z : Word 24} (hz : ∀ j : Fin 12, z ⟨j, by omega⟩ = 0)
    (hs : mirror5Syndrome z = 0) : z = 0 := by
  have key : ∀ i : Fin 12, mirror5Syndrome z i = z ⟨12 + i, by omega⟩ := by
    intro i
    simp only [mirror5Syndrome, dot]
    rw [show (univ : Finset (Fin 24)) = univ from rfl, Fin.sum_univ_add (a := 12) (b := 12)]
    have h1 : ∑ j : Fin 12, mirror5Row i (Fin.castAdd 12 j) * z (Fin.castAdd 12 j) = 0 := by
      apply sum_eq_zero; intro j _
      have := hz j
      simp only [Fin.castAdd] at this ⊢
      rw [show (Fin.castLE (by omega) j : Fin 24) = ⟨j, by omega⟩ from rfl, this, mul_zero]
    rw [h1, zero_add]
    rw [sum_eq_single i]
    · have := mirror5Row_check i i
      simp only [if_true] at this
      simp only [Fin.natAdd]
      rw [this, one_mul]
    · intro k _ hki
      have := mirror5Row_check i k
      rw [if_neg (Ne.symm hki)] at this
      simp only [Fin.natAdd]
      rw [this, zero_mul]
    · intro h; exact absurd (mem_univ i) h
  funext j
  by_cases hj : (j : ℕ) < 12
  · exact hz ⟨j, hj⟩
  · have := key ⟨j - 12, by omega⟩
    rw [hs] at this
    simp only [Pi.zero_apply] at this ⊢
    rw [this]; congr 1; ext; simp; omega

/-- The code is exactly the kernel of the syndrome map. -/
theorem mem_mirror5Code_iff (x : Word 24) : x ∈ mirror5Code ↔ mirror5Syndrome x = 0 := by
  constructor
  · intro hx
    obtain ⟨m, rfl⟩ := mem_mirror5Code.1 hx
    exact mirror5Syndrome_encode m
  · intro hx
    set m : Word 12 := fun j => x ⟨j, by omega⟩
    have hz : x + mirror5Encode m = 0 := by
      apply eq_zero_of_info_zero
      · intro j
        simp only [Pi.add_apply, mirror5Encode_info, m]
        have : ∀ a : ZMod 2, a + a = 0 := by decide
        exact this _
      · rw [mirror5Syndrome_add, hx, mirror5Syndrome_encode, add_zero]
    have : x = mirror5Encode m := by
      have h := congrArg (· + mirror5Encode m) hz
      simp only [add_assoc, word_add_self, add_zero, zero_add] at h
      exact h
    exact mem_mirror5Code.2 ⟨m, this.symm⟩

/-! ### The low-weight syndrome classes -/

/-- Every word of weight `≤ 4` lies in the bucket of its own syndrome. -/
lemma mem_mirror5Fiber {e : Word 24} (he : hammingNorm e ≤ 4) :
    e ∈ mirror5Fiber (mirror5Syndrome e) := by
  have hdisj : (↑(univ : Finset (Word 12)) : Set (Word 12)).PairwiseDisjoint mirror5Fiber := by
    intro s _ s' _ hne
    rw [Function.onFun, disjoint_left]
    intro x hx hx'
    exact hne ((mirror5Fiber_spec s x hx).1.symm.trans (mirror5Fiber_spec s' x hx').1)
  have hU : (univ.biUnion mirror5Fiber).card = 12951 := by rw [card_biUnion hdisj, mirror5Fiber_card_sum]
  have hsub : univ.biUnion mirror5Fiber ⊆ univ.filter (fun e : Word 24 => hammingNorm e ≤ 4) := by
    intro x hx
    obtain ⟨s, _, hs⟩ := mem_biUnion.1 hx
    simpa using (mirror5Fiber_spec s x hs).2
  have heq : univ.biUnion mirror5Fiber = univ.filter (fun e : Word 24 => hammingNorm e ≤ 4) := by
    apply eq_of_subset_of_card_le hsub
    rw [card_wt_le, hU, ballVol_24_4]
  have hx : e ∈ univ.biUnion mirror5Fiber := by rw [heq]; exact mem_filter.2 ⟨mem_univ _, he⟩
  obtain ⟨s, _, hs⟩ := mem_biUnion.1 hx
  rwa [(mirror5Fiber_spec s e hs).1]

lemma lowFiber_mirror5 (s : Word 12) : lowFiber mirror5Syndrome 4 s = mirror5Fiber s := by
  ext e
  simp only [lowFiber, mem_filter, mem_univ, true_and]
  constructor
  · rintro ⟨he, rfl⟩; exact mem_mirror5Fiber he
  · intro h; exact ⟨(mirror5Fiber_spec s e h).2, (mirror5Fiber_spec s e h).1⟩

/-- Candidate lists of `mirror5Code` are the low-weight syndrome buckets. -/
lemma mirror5_candidates_card {c : Word 24} (hc : c ∈ mirror5Code) (e : Word 24) :
    (mirror5Code.filter (fun c' => hammingDist (c + e) c' ≤ 4)).card =
      (mirror5Fiber (mirror5Syndrome e)).card := by
  rw [candidates_card_eq_lowFiber mirror5Code mirror5Syndrome mirror5Syndrome_add
    mem_mirror5Code_iff hc e 4, lowFiber_mirror5]

/-! ### Main results -/

/-- **Five labels suffice.**  There is a five-valued side observation and a decoding rule
that recover the codeword of `mirror5Code` after every corruption of weight `≤ 4`. -/
theorem mirror5_five_labels_suffice :
    ∃ (σ : Word 24 → Fin 5) (D : Word 24 → Fin 5 → Word 24),
      ∀ c ∈ mirror5Code, ∀ e : Word 24, hammingNorm e ≤ 4 → D (c + e) (σ e) = c := by
  apply side_info_of_fiber_bound mirror5Code mirror5Syndrome
  · intro c hc e
    rw [mirror5Syndrome_add, (mem_mirror5Code_iff c).1 hc, zero_add]
  · intro s; rw [lowFiber_mirror5]; exact mirror5Fiber_card_le s

/-- **Five labels are necessary for this code.** -/
theorem mirror5_needs_five {K : ℕ} (σ : Word 24 → Fin K) (D : Word 24 → Fin K → Word 24)
    (hD : ∀ c ∈ mirror5Code, ∀ e : Word 24, hammingNorm e ≤ 4 → D (c + e) (σ e) = c) :
    5 ≤ K := by
  obtain ⟨s, hs⟩ := mirror5Fiber_card_five
  obtain ⟨e, he⟩ := card_pos.1 (by rw [hs]; norm_num : 0 < (mirror5Fiber s).card)
  have h0 : (0 : Word 24) ∈ mirror5Code := by
    rw [mem_mirror5Code_iff]; funext i; simp [mirror5Syndrome, dot]
  have h := card_candidates_le_side_info mirror5Code σ D 4 hD (0 + e)
  rw [mirror5_candidates_card h0, (mirror5Fiber_spec s e he).1, hs] at h
  exact h

/-- The minimum distance of `mirror5Code` is exactly `5`. -/
theorem mirror5_min_dist :
    (∀ c ∈ mirror5Code, ∀ c' ∈ mirror5Code, c ≠ c' → 5 ≤ hammingDist c c') ∧
    ∃ c ∈ mirror5Code, ∃ c' ∈ mirror5Code, hammingDist c c' = 5 := by
  refine ⟨?_, ?_⟩
  · intro c hc c' hc' hne
    obtain ⟨m, rfl⟩ := mem_mirror5Code.1 hc
    obtain ⟨m', rfl⟩ := mem_mirror5Code.1 hc'
    rw [hammingDist_eq_hammingNorm, word_sub_eq_add, ← mirror5Encode_add]
    apply mirror5_min_weight
    intro h0
    apply hne
    have : m' = m := by
      have h3 : m' = m' + (m + m') := by rw [h0, add_zero]
      rw [h3, add_comm m m', ← add_assoc, word_add_self, zero_add]
    rw [this]
  · obtain ⟨m, hm⟩ := mirror5_has_weight5_msg
    refine ⟨mirror5Encode m, mem_mirror5Code.2 ⟨m, rfl⟩, 0, ?_, ?_⟩
    · rw [mem_mirror5Code_iff]; funext i; simp [mirror5Syndrome, dot]
    · rw [hammingDist_zero_right, hm]

/-- **Every single bit flip is ambiguous.**  For every codeword of `mirror5Code` and every
corruption of weight `1`, at least four codewords lie within distance 4 of the received
word. -/
theorem mirror5_single_flip_ambiguous {c e : Word 24} (hc : c ∈ mirror5Code)
    (he : hammingNorm e = 1) :
    4 ≤ (mirror5Code.filter (fun c' => hammingDist (c + e) c' ≤ 4)).card := by
  rw [mirror5_candidates_card hc]
  exact mirror5Fiber_weight1 _ e (mem_mirror5Fiber (by omega)) he

end GLM
