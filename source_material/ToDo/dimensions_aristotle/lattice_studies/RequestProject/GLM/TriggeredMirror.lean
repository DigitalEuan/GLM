import RequestProject.GLM.GolayPartialMirror
import RequestProject.GLM.MirrorConsult

/-!
# The triggered mirror: use the negative space only when it is needed

Golay decodes every corruption of weight `≤ 3` on its own.  The mirror (negative-space layer)
is only needed when the received word lands in the *negative space*: the words at distance
exactly 4 from the code, i.e. the 1771 sextet cosets, `4096 · 1771 = 7 254 016` words, about
43% of `𝔽₂²⁴`.  This file makes that "trigger" precise and works out what can be done with
the negative space once the trigger fires.

* `golayTrigger y` : the received word lies in the negative space (its coset leader has
  weight 4).  It is computed from the syndrome of `y` alone.
  - `golayTrigger_iff_far` / `card_golayTrigger` : the trigger fires exactly on the words at
    distance `≥ 4` from every codeword, `4096 · 1771` of them.
  - `golayTrigger_off_le3`, `golayTrigger_on_4`, `golayTrigger_iff_ambiguous` : below the
    threshold (`≤ 3` flips) it never fires; at 4 flips it always fires; and for corruptions of
    weight `≤ 4` it fires exactly when the candidate list is ambiguous.
  - `golayTrigger_error_only` : whether it fires, and which sextet it points to, depend only on
    the corruption, not on the transmitted codeword.
* `golay_triggered_candidates` / `golay_triggered_candidates_dist` : when it fires, the
  candidates are the received word plus the six tetrads of one sextet, pairwise at distance 8.
* `golay_triggered_list_mirror` / `golay_triggered_list_lower` : with `K` labels, sent only when
  the trigger fires, the receiver can always output a list of at most `⌈6/K⌉` codewords that
  contains the transmitted one (never a silent error), and no `K`-label scheme does better.
* `golay_batch_labels_lower` / `golay_batch_labels_suffice` : `m` triggered events need exactly
  `6^m` joint label values, so batching brings the cost per event down towards `log₂ 6 ≈ 2.585`
  bits.
* `posLik_shift` / `posLik_le_iff` : with per-position flip probabilities, the likelihood of the
  candidate `y + t` is `∏ⱼ(1-pⱼ) · ∏_{j ∈ t} pⱼ/(1-pⱼ)`, so position reliabilities alone rank the
  six candidates (zero mirror labels).
* `golay_triggered_bits_lt_mirror5` : charging Golay 3 bits per trigger and the five-label
  substrate only 2 bits per consultation, Golay still uses fewer expected label bits for every
  `0 < p ≤ 1/4`.
-/

open Finset

namespace GLM

/-! ### The trigger -/

/-- **The trigger.**  The received word `y` lies in the negative space of `G₂₄`: its coset
leader has weight 4.  It depends on the syndrome of `y` only. -/
def golayTrigger (y : Word 24) : Prop := hammingNorm (golayLeader (golaySyndrome y)) = 4

instance : DecidablePred golayTrigger := fun y =>
  inferInstanceAs (Decidable (hammingNorm (golayLeader (golaySyndrome y)) = 4))

lemma golaySyndrome_code_add {c : Word 24} (hc : c ∈ golayCode) (e : Word 24) :
    golaySyndrome (c + e) = golaySyndrome e := by
  rw [golaySyndrome_add, golaySyndrome_of_mem hc, zero_add]

lemma hammingDist_eq_norm_add {n : ℕ} (x y : Word n) : hammingDist x y = hammingNorm (x + y) := by
  rw [hammingDist_eq_hammingNorm, word_sub_eq_add]

/-- **The trigger depends only on the corruption.**  Both the trigger and the sextet it points
to (the syndrome) are the same for every transmitted codeword. -/
theorem golayTrigger_error_only {c : Word 24} (hc : c ∈ golayCode) (e : Word 24) :
    (golayTrigger (c + e) ↔ golayTrigger e) ∧ golaySyndrome (c + e) = golaySyndrome e := by
  refine ⟨?_, golaySyndrome_code_add hc e⟩
  unfold golayTrigger
  rw [golaySyndrome_code_add hc e]

/-- The trigger fires exactly on the received words at distance `≥ 4` from every codeword. -/
theorem golayTrigger_iff_far (y : Word 24) : golayTrigger y ↔ y ∈ golayFar := by
  simp only [golayTrigger, golayFar, mem_filter, mem_univ, true_and]
  constructor
  · intro h4 c hc
    by_contra hlt
    push_neg at hlt
    rw [hammingDist_eq_norm_add] at hlt
    have hsyn : golaySyndrome (y + c) = golaySyndrome y := by
      rw [add_comm, golaySyndrome_code_add hc]
    have := golayLeader_of_wt_le3 (e := y + c) (by omega)
    rw [hsyn] at this
    rw [this] at h4
    omega
  · intro hfar
    by_contra hne
    have h3 : hammingNorm (golayLeader (golaySyndrome y)) ≤ 3 := by
      have := golayLeader_wt_le (golaySyndrome y); omega
    have hmem : golayDecode y ∈ golayCode := by
      rw [mem_golayCode_iff, golayDecode, golaySyndrome_add, golaySyndrome_golayLeader,
        word_add_self]
    have := hfar _ hmem
    rw [hammingDist_eq_norm_add, golayDecode, ← add_assoc, word_add_self, zero_add] at this
    omega

/-- **Size of the negative space**: the trigger fires on exactly `4096 · 1771` of the `2²⁴`
received words. -/
theorem card_golayTrigger : (univ.filter golayTrigger).card = 4096 * 1771 := by
  rw [← card_golayFar]
  congr 1
  ext y
  simp [golayTrigger_iff_far]

/-- **Below the threshold the trigger never fires.** -/
theorem golayTrigger_off_le3 {c e : Word 24} (hc : c ∈ golayCode) (he : hammingNorm e ≤ 3) :
    ¬ golayTrigger (c + e) := by
  rw [(golayTrigger_error_only hc e).1, golayTrigger, golayLeader_of_wt_le3 he]
  omega

/-- **At four flips the trigger always fires.** -/
theorem golayTrigger_on_4 {c e : Word 24} (hc : c ∈ golayCode) (he : hammingNorm e = 4) :
    golayTrigger (c + e) := by
  rw [(golayTrigger_error_only hc e).1]
  exact golayLeader_wt_of_wt4 he

/-- For corruptions of weight `≤ 4` the trigger fires exactly when the receiver's candidate
list is ambiguous. -/
theorem golayTrigger_iff_ambiguous {c e : Word 24} (hc : c ∈ golayCode)
    (he : hammingNorm e ≤ 4) : golayTrigger (c + e) ↔ AmbiguousAt golayCode (c + e) := by
  rcases Nat.lt_or_ge (hammingNorm e) 4 with h | h
  · exact iff_of_false (golayTrigger_off_le3 hc (by omega)) (golay_unambiguous_le3 hc (by omega))
  · exact iff_of_true (golayTrigger_on_4 hc (by omega)) (golay_ambiguous_4 hc (by omega))

/-- **The candidates when the trigger fires.**  After a weight-4 corruption, the codewords
within distance 4 of the received word are exactly the received word plus each of the six
tetrads of the sextet named by the syndrome. -/
theorem golay_triggered_candidates {c e : Word 24} (hc : c ∈ golayCode)
    (he : hammingNorm e = 4) :
    golayCode.filter (fun c' => hammingDist (c + e) c' ≤ 4) =
      (golaySextet (golaySyndrome e)).image (fun t => c + e + t) := by
  ext c'
  simp only [mem_filter, mem_image, golaySextet, mem_univ, true_and]
  constructor
  · rintro ⟨hc', hd⟩
    refine ⟨c + e + c', ⟨?_, ?_⟩, ?_⟩
    · rw [hammingDist_eq_norm_add] at hd
      have := golay_no_silent_weight4 hc he hc'
      rw [hammingDist_eq_norm_add] at this
      omega
    · rw [golaySyndrome_add, golaySyndrome_code_add hc, golaySyndrome_of_mem hc', add_zero]
    · rw [← add_assoc, word_add_self, zero_add]
  · rintro ⟨t, ⟨ht4, hts⟩, rfl⟩
    refine ⟨?_, ?_⟩
    · rw [mem_golayCode_iff, golaySyndrome_add, golaySyndrome_code_add hc, hts, word_add_self]
    · rw [hammingDist_eq_norm_add, ← add_assoc, word_add_self, zero_add, ht4]

/-- **The geometry of a triggered word.**  The six candidates around a triggered received word
are pairwise at distance exactly 8: they form a regular "hexad" of codewords, with the received
word at distance 4 from each (a deep hole of the code). -/
theorem golay_triggered_candidates_dist {c e : Word 24} (hc : c ∈ golayCode)
    (he : hammingNorm e = 4) :
    ∀ a ∈ golayCode.filter (fun c' => hammingDist (c + e) c' ≤ 4),
    ∀ b ∈ golayCode.filter (fun c' => hammingDist (c + e) c' ≤ 4),
      a ≠ b → hammingDist a b = 8 := by
  rw [golay_triggered_candidates hc he]
  intro a ha b hb hab
  obtain ⟨t, ht, rfl⟩ := mem_image.1 ha
  obtain ⟨t', ht', rfl⟩ := mem_image.1 hb
  simp only [golaySextet, mem_filter, mem_univ, true_and] at ht ht'
  rw [hammingDist_eq_norm_add, show c + e + t + (c + e + t') = t + t' by
    rw [add_add_add_comm, word_add_self, zero_add]]
  have hmem : t + t' ∈ golayCode := by
    rw [mem_golayCode_iff, golaySyndrome_add, ht.2, ht'.2, word_add_self]
  have h0 : t + t' ≠ 0 := fun h => hab (by rw [add_eq_zero_iff_eq.1 h])
  have h8 := golay_min_weight hmem h0
  have := hammingNorm_add_le t t'
  omega

/-! ### `K` labels on demand: lists of size `⌈6/K⌉`, never a silent error -/

/-- Position of a low-weight word inside its coset's list of low-weight words. -/
noncomputable def lowIdx (e : Word 24) : ℕ :=
  (golayLowWords (golaySyndrome e)).toList.idxOf e

lemma mem_golayLowWords_self {e : Word 24} (he : hammingNorm e ≤ 4) :
    e ∈ golayLowWords (golaySyndrome e) := by
  simp [golayLowWords, he]

lemma lowIdx_lt_six {e : Word 24} (he : hammingNorm e ≤ 4) : lowIdx e < 6 := by
  have h1 : lowIdx e < (golayLowWords (golaySyndrome e)).toList.length :=
    List.idxOf_lt_length_iff.2 (Finset.mem_toList.2 (mem_golayLowWords_self he))
  rw [Finset.length_toList] at h1
  have := card_golayLowWords_le (golaySyndrome e)
  omega

lemma lowIdx_inj {e e' : Word 24} (he : hammingNorm e ≤ 4)
    (hs : golaySyndrome e = golaySyndrome e') (h : lowIdx e = lowIdx e') : e = e' := by
  unfold lowIdx at h
  rw [hs] at h
  exact (List.idxOf_inj (Finset.mem_toList.2 (hs ▸ mem_golayLowWords_self he))).1 h

/-- The on-demand label: `0` below the threshold (nothing is sent), otherwise the position of
the tetrad in its sextet, reduced mod `K`. -/
noncomputable def trigLabel {K : ℕ} (hK : 0 < K) (e : Word 24) : Fin K :=
  if hammingNorm e ≤ 3 then ⟨0, hK⟩ else ⟨lowIdx e % K, Nat.mod_lt _ hK⟩

/-- The list decoder: below the trigger, the ordinary Golay decision; on the trigger, the
candidates whose tetrad carries the received label. -/
noncomputable def trigList {K : ℕ} (hK : 0 < K) (y : Word 24) (k : Fin K) :
    Finset (Word 24) :=
  if golayTrigger y then
    ((golayLowWords (golaySyndrome y)).filter (fun t => trigLabel hK t = k)).image (y + ·)
  else {golayDecode y}

lemma golayLowWords_wt4_of_trigger {y t : Word 24} (hy : golayTrigger y)
    (ht : t ∈ golayLowWords (golaySyndrome y)) : hammingNorm t = 4 := by
  simp only [golayLowWords, mem_filter, mem_univ, true_and] at ht
  by_contra hne
  have := golayLeader_of_wt_le3 (e := t) (by omega)
  rw [ht.2] at this
  unfold golayTrigger at hy
  rw [this] at hy
  omega

/-- **The triggered list mirror.**  For every number of labels `K ≥ 1` there is a label, sent
only when the trigger fires, and a list decoder such that
* below the threshold (`≤ 3` flips) the label is the constant `0`, i.e. nothing is sent;
* when the trigger is off, the decoder ignores the label and returns the Golay decision;
* every list consists of codewords and has at most `⌈6/K⌉ = (5 + K)/K` members;
* for every corruption of weight `≤ 4` the transmitted codeword is in the list (no silent
  errors).

For `K = 6` the lists are singletons (full resolution); for `K = 5` or `K = 4` they have at
most two members. -/
theorem golay_triggered_list_mirror {K : ℕ} (hK : 0 < K) :
    ∃ (σ : Word 24 → Fin K) (L : Word 24 → Fin K → Finset (Word 24)),
      (∀ e, hammingNorm e ≤ 3 → σ e = ⟨0, hK⟩) ∧
      (∀ y k, ¬ golayTrigger y → L y k = {golayDecode y}) ∧
      (∀ y k, L y k ⊆ golayCode) ∧
      (∀ y k, (L y k).card ≤ (5 + K) / K) ∧
      (∀ c ∈ golayCode, ∀ e, hammingNorm e ≤ 4 → c ∈ L (c + e) (σ e)) := by
  refine ⟨trigLabel hK, trigList hK, ?_, ?_, ?_, ?_, ?_⟩
  · intro e he
    simp [trigLabel, he]
  · intro y k hy
    simp [trigList, hy]
  · intro y k
    unfold trigList
    split_ifs with hy
    · intro c' hc'
      simp only [mem_image, mem_filter, golayLowWords, mem_univ, true_and] at hc'
      obtain ⟨t, ⟨⟨_, hts⟩, _⟩, rfl⟩ := hc'
      rw [mem_golayCode_iff, golaySyndrome_add, hts, word_add_self]
    · intro c' hc'
      rw [mem_singleton] at hc'
      rw [hc', mem_golayCode_iff, golayDecode, golaySyndrome_add, golaySyndrome_golayLeader,
        word_add_self]
  · intro y k
    unfold trigList
    split_ifs with hy
    · refine (card_image_le).trans ?_
      set F := (golayLowWords (golaySyndrome y)).filter (fun t => trigLabel hK t = k)
      have hinj : Set.InjOn (fun t => lowIdx t / K) F := by
        intro t ht t' ht' h
        simp only [F, coe_filter, Set.mem_setOf_eq] at ht ht'
        have h4 := golayLowWords_wt4_of_trigger hy ht.1
        have h4' := golayLowWords_wt4_of_trigger hy ht'.1
        have hl : trigLabel hK t = trigLabel hK t' := ht.2.trans ht'.2.symm
        simp only [trigLabel, show ¬ hammingNorm t ≤ 3 by omega,
          show ¬ hammingNorm t' ≤ 3 by omega, if_false, Fin.mk.injEq] at hl
        simp only at h
        have hs : golaySyndrome t = golaySyndrome t' := by
          simp only [golayLowWords, mem_filter, mem_univ, true_and] at ht ht'
          rw [ht.1.2, ht'.1.2]
        apply lowIdx_inj (by omega) hs
        rw [← Nat.div_add_mod (lowIdx t) K, ← Nat.div_add_mod (lowIdx t') K, h, hl]
      have hmaps : Set.MapsTo (fun t => lowIdx t / K) F (range ((5 + K) / K)) := by
        intro t ht
        simp only [F, coe_filter, Set.mem_setOf_eq] at ht
        have h4 := golayLowWords_wt4_of_trigger hy ht.1
        have h6 := lowIdx_lt_six (e := t) (by omega)
        simp only [coe_range, Set.mem_Iio]
        rw [Nat.add_div_right 5 hK]
        exact Nat.lt_succ_of_le (Nat.div_le_div_right (by omega))
      simpa using card_le_card_of_injOn _ hmaps hinj
    · rw [card_singleton]
      exact (Nat.le_div_iff_mul_le hK).2 (by omega)
  · intro c hc e he
    rcases Nat.lt_or_ge (hammingNorm e) 4 with h3 | h4
    · simp [trigList, golayTrigger_off_le3 hc (by omega : hammingNorm e ≤ 3),
        golay_corrects_weight_le3 c hc e (by omega)]
    · have he4 : hammingNorm e = 4 := by omega
      simp only [trigList, golayTrigger_on_4 hc he4, if_true, mem_image, mem_filter]
      refine ⟨e, ⟨?_, rfl⟩, ?_⟩
      · rw [golaySyndrome_code_add hc]; exact mem_golayLowWords_self he
      · rw [add_assoc, word_add_self, add_zero]

/-- A fixed weight-4 word, used to exhibit a sextet. -/
def tetrad0 : Word 24 := toWord 15

lemma tetrad0_wt : hammingNorm tetrad0 = 4 := by native_decide

lemma card_sextet0 : (golaySextet (golaySyndrome tetrad0)).card = 6 :=
  card_golaySextet (golayLeader_wt_of_wt4 tetrad0_wt)

lemma sextet0_spec {t : Word 24} (ht : t ∈ golaySextet (golaySyndrome tetrad0)) :
    tetrad0 + t ∈ golayCode ∧ hammingNorm t = 4 ∧ tetrad0 + t + t = tetrad0 := by
  simp only [golaySextet, mem_filter, mem_univ, true_and] at ht
  refine ⟨?_, ht.1, ?_⟩
  · rw [mem_golayCode_iff, golaySyndrome_add, ht.2, word_add_self]
  · rw [add_assoc, word_add_self, add_zero]

/-- **No `K`-label scheme beats `⌈6/K⌉`.**  For any label map and any list decoder whose lists
always contain the transmitted codeword after a weight-4 corruption, some list has at least
`6/K` members. -/
theorem golay_triggered_list_lower {K : ℕ} (σ : Word 24 → Fin K)
    (L : Word 24 → Fin K → Finset (Word 24))
    (hL : ∀ c ∈ golayCode, ∀ e, hammingNorm e = 4 → c ∈ L (c + e) (σ e)) :
    ∃ y k, 6 ≤ K * (L y k).card := by
  classical
  set S := golaySextet (golaySyndrome tetrad0)
  have hfib : ∀ k : Fin K, (S.filter (fun t => σ t = k)).card ≤ (L tetrad0 k).card := by
    intro k
    refine card_le_card_of_injOn (fun t => tetrad0 + t) ?_ ?_
    · intro t ht
      simp only [coe_filter, Set.mem_setOf_eq] at ht
      obtain ⟨hc, h4, hy⟩ := sextet0_spec ht.1
      have := hL _ hc t h4
      rw [hy, ht.2] at this
      exact this
    · intro t _ t' _ h
      have := congrArg (tetrad0 + ·) h
      simpa [← add_assoc, word_add_self] using this
  by_contra hcon
  push_neg at hcon
  have hsum : S.card = ∑ k : Fin K, (S.filter (fun t => σ t = k)).card :=
    card_eq_sum_card_fiberwise (fun _ _ => by simp)
  rw [card_sextet0] at hsum
  have h0 : 6 ≤ ∑ k : Fin K, (L tetrad0 k).card := by
    rw [hsum]; exact sum_le_sum (fun k _ => hfib k)
  have h1 : 6 * K ≤ ∑ k : Fin K, K * (L tetrad0 k).card := by
    rw [← mul_sum, mul_comm]
    exact Nat.mul_le_mul_left _ h0
  have h2 : ∑ k : Fin K, K * (L tetrad0 k).card ≤ ∑ _k : Fin K, 5 :=
    sum_le_sum (fun k _ => by have := hcon tetrad0 k; omega)
  rw [sum_const, card_univ, Fintype.card_fin, smul_eq_mul] at h2
  have hK : K = 0 := by omega
  subst hK
  exact (σ tetrad0).elim0

/-! ### Batching: `m` triggered events need exactly `6^m` joint labels -/

/-- **Batch lower bound.**  A single joint label for `m` symbols that resolves every pattern of
weight-4 corruptions (one per symbol) needs at least `6^m` values. -/
theorem golay_batch_labels_lower {m K : ℕ} (σ : (Fin m → Word 24) → Fin K)
    (D : (Fin m → Word 24) → Fin K → (Fin m → Word 24))
    (hD : ∀ c : Fin m → Word 24, (∀ i, c i ∈ golayCode) → ∀ e : Fin m → Word 24,
      (∀ i, hammingNorm (e i) = 4) → D (c + e) (σ e) = c) : 6 ^ m ≤ K := by
  classical
  set S := golaySextet (golaySyndrome tetrad0)
  let Φ : (Fin m → S) → Fin K := fun f => σ (fun i => (f i).1)
  have hinj : Function.Injective Φ := by
    intro f f' h
    have key : ∀ g : Fin m → S, D (fun _ => tetrad0) (Φ g) = fun i => tetrad0 + (g i).1 := by
      intro g
      have := hD (fun i => tetrad0 + (g i).1) (fun i => (sextet0_spec (g i).2).1)
        (fun i => (g i).1) (fun i => (sextet0_spec (g i).2).2.1)
      have hy : ((fun i => tetrad0 + (g i).1) + fun i => (g i).1) = fun _ => tetrad0 := by
        funext i; exact (sextet0_spec (g i).2).2.2
      rw [hy] at this
      exact this
    have h1 := key f
    rw [h, key f'] at h1
    funext i
    apply Subtype.ext
    have := congrFun h1 i
    have := congrArg (tetrad0 + ·) this
    simpa [← add_assoc, word_add_self] using this.symm
  have := Fintype.card_le_of_injective Φ hinj
  simpa [Fintype.card_fun, card_sextet0, S] using this

/-- **Batch achievability.**  `6^m` joint label values resolve every pattern of corruptions of
weight `≤ 4` on `m` symbols (one six-way mirror label per symbol, packed into one number). -/
theorem golay_batch_labels_suffice (m : ℕ) :
    ∃ (σ : (Fin m → Word 24) → Fin (6 ^ m)) (D : (Fin m → Word 24) → Fin (6 ^ m) → (Fin m → Word 24)),
      ∀ c : Fin m → Word 24, (∀ i, c i ∈ golayCode) → ∀ e : Fin m → Word 24,
        (∀ i, hammingNorm (e i) ≤ 4) → D (c + e) (σ e) = c := by
  obtain ⟨σ1, D1, h1⟩ := golay_side_info_six_suffice
  refine ⟨fun e => finFunctionFinEquiv (fun i => σ1 (e i)),
    fun y k i => D1 (y i) (finFunctionFinEquiv.symm k i), ?_⟩
  intro c hc e he
  funext i
  simp only [Equiv.symm_apply_apply, Pi.add_apply]
  exact h1 (c i) (hc i) (e i) (he i)

/-- Packing five six-way labels into 13 bits: `2.6` bits per triggered event instead of `3`. -/
theorem six_pow_five_le_two_pow_thirteen : 6 ^ 5 ≤ 2 ^ 13 := by norm_num

/-! ### Reliabilities resolve the negative space with zero labels -/

/-- Likelihood of receiving `y` when `c` was sent, over a memoryless binary channel that flips
position `j` with probability `p j`. -/
def posLik (p : Fin 24 → ℚ) (c y : Word 24) : ℚ :=
  ∏ j, if y j = c j then 1 - p j else p j

/-- **Likelihood of a candidate.**  `P(y | y + t) · ∏_{j ∈ t}(1 - pⱼ) = ∏ⱼ(1 - pⱼ) · ∏_{j ∈ t} pⱼ`. -/
theorem posLik_shift (p : Fin 24 → ℚ) (y t : Word 24) :
    posLik p (y + t) y * ∏ j ∈ supp t, (1 - p j) = (∏ j, (1 - p j)) * ∏ j ∈ supp t, p j := by
  have hcase : ∀ j, (y j = (y + t) j ↔ j ∉ supp t) := by
    intro j
    simp only [supp, mem_filter, mem_univ, true_and, not_not, Pi.add_apply]
    constructor
    · intro h
      have := congrArg (· - y j) h
      simpa using this.symm
    · intro h; rw [h, add_zero]
  unfold posLik
  rw [← prod_filter_mul_prod_filter_not univ (fun j => j ∈ supp t)]
  rw [← prod_filter_mul_prod_filter_not (univ : Finset (Fin 24)) (fun j => j ∈ supp t)
    (f := fun j => 1 - p j)]
  have hA : ∏ j ∈ univ.filter (fun j => j ∈ supp t),
      (if y j = (y + t) j then 1 - p j else p j) = ∏ j ∈ supp t, p j := by
    rw [filter_mem_eq_inter, univ_inter]
    exact prod_congr rfl (fun j hj => by rw [if_neg (fun h => ((hcase j).1 h) hj)])
  have hB : ∏ j ∈ univ.filter (fun j => j ∉ supp t),
      (if y j = (y + t) j then 1 - p j else p j) =
      ∏ j ∈ univ.filter (fun j => j ∉ supp t), (1 - p j) :=
    prod_congr rfl (fun j hj => by
      simp only [mem_filter, mem_univ, true_and] at hj
      rw [if_pos ((hcase j).2 hj)])
  have hC : ∏ j ∈ univ.filter (fun j => j ∈ supp t), (1 - p j) = ∏ j ∈ supp t, (1 - p j) := by
    rw [filter_mem_eq_inter, univ_inter]
  rw [hA, hB, hC]
  ring

/-- **Ranking the candidates by reliability.**  If every flip probability is below 1, then `y + t` is at most as likely as `y + t'` exactly when
`∏_{j ∈ t} pⱼ · ∏_{j ∈ t'} (1 - pⱼ) ≤ ∏_{j ∈ t'} pⱼ · ∏_{j ∈ t} (1 - pⱼ)`.
For the six candidates of a triggered word, `t` runs over the six disjoint tetrads of a sextet,
so the receiver picks the tetrad whose positions are least reliable, with no label at all. -/
theorem posLik_le_iff (p : Fin 24 → ℚ) (hp1 : ∀ j, p j < 1)
    (y t t' : Word 24) :
    posLik p (y + t) y ≤ posLik p (y + t') y ↔
      (∏ j ∈ supp t, p j) * ∏ j ∈ supp t', (1 - p j) ≤
        (∏ j ∈ supp t', p j) * ∏ j ∈ supp t, (1 - p j) := by
  have hq : ∀ s : Finset (Fin 24), 0 < ∏ j ∈ s, (1 - p j) :=
    fun s => prod_pos (fun j _ => by linarith [hp1 j])
  have hP : 0 < ∏ j, (1 - p j) := hq univ
  have e1 : posLik p (y + t) y = (∏ j, (1 - p j)) * (∏ j ∈ supp t, p j) /
      ∏ j ∈ supp t, (1 - p j) := by
    rw [eq_div_iff (hq _).ne', posLik_shift]
  have e2 : posLik p (y + t') y = (∏ j, (1 - p j)) * (∏ j ∈ supp t', p j) /
      ∏ j ∈ supp t', (1 - p j) := by
    rw [eq_div_iff (hq _).ne', posLik_shift]
  rw [e1, e2, div_le_div_iff₀ (hq _) (hq _), mul_assoc, mul_assoc,
    mul_le_mul_iff_right₀ hP]

/-! ### Expected label cost: triggered Golay against the five-label substrate -/

/-- **Expected label bits.**  Charge Golay a full 3 bits each time its trigger fires, and charge
the five-label substrate only 2 bits each time it must consult its mirror (less than
`⌈log₂ 5⌉ = 3`, and less than `log₂ 5 ≈ 2.32`).  Golay still uses fewer expected bits per symbol
for every crossover probability `0 < p ≤ 1/4`. -/
theorem golay_triggered_bits_lt_mirror5 {c c₅ : Word 24} (hc : c ∈ golayCode)
    (hc₅ : c₅ ∈ mirror5Code) {p : ℚ} (hp0 : 0 < p) (hp : p ≤ 1 / 4) :
    3 * consultProb golayCode c p < 2 * consultProb mirror5Code c₅ p := by
  rw [golay_consultProb hc, mirror5_consultProb hc₅]
  set q := 1 - p with hq
  have hq0 : 0 < q := by rw [hq]; linarith
  have h3pq : 3 * p ≤ q := by rw [hq]; linarith
  have hq20 : 0 < q ^ 20 := pow_pos hq0 20
  have hdiff : 2 * (24 * p * q ^ 23 + 258 * p ^ 2 * q ^ 22 + 1910 * p ^ 3 * q ^ 21 +
      10446 * p ^ 4 * q ^ 20) - 3 * (10626 * p ^ 4 * q ^ 20) =
      p * q ^ 20 * (48 * q ^ 3 + 516 * p * q ^ 2 + (3820 * p ^ 2 * q - 10986 * p ^ 3)) := by
    ring
  have hpos : 0 < p * q ^ 20 * (48 * q ^ 3 + 516 * p * q ^ 2 +
      (3820 * p ^ 2 * q - 10986 * p ^ 3)) := by
    apply mul_pos (mul_pos hp0 hq20)
    have h1 : 3 * p ^ 3 ≤ p ^ 2 * q := by
      have := mul_le_mul_of_nonneg_left h3pq (by positivity : (0 : ℚ) ≤ p ^ 2)
      nlinarith
    have h2 : 0 < 48 * q ^ 3 := by positivity
    have h3 : 0 ≤ 516 * p * q ^ 2 := by positivity
    nlinarith
  linarith

end GLM
