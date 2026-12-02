import RequestProject.GLM.Mirror5

/-!
# How often must the mirror be consulted?  (exact rational arithmetic)

The worst-case label count is not the only cost of a mirror: the receiver must also ask for a
label every time its candidate list has more than one entry.  On the binary symmetric channel
with crossover probability `p` (a rational number here), the probability that a transmitted
codeword `c` suffers a corruption `e` of weight `≤ 4` that leaves the receiver with an
ambiguous list is `consultProb C c p`.

* `golay_consultProb` : for `G₂₄` this is exactly `10626 p⁴ (1-p)²⁰`.
* `mirror5_consultProb` : for the five-label substrate it is exactly
  `24 p (1-p)²³ + 258 p² (1-p)²² + 1910 p³ (1-p)²¹ + 10446 p⁴ (1-p)²⁰`.
* `golay_consult_lt_mirror5` : for every `0 < p ≤ 1/2` the five-label substrate needs the
  mirror strictly more often than Golay.
* `mirror5_consult_at_one_percent` : at `p = 1/100` it needs it more than 2000 times as
  often.
* `mirror5_list_histogram` : the exact distribution of list sizes over the 4096 syndromes.
-/

open Finset

namespace GLM

/-- Probability (on the binary symmetric channel with crossover probability `p`) that the
transmitted codeword `c` suffers a corruption of weight `≤ 4` after which at least two
codewords lie within distance 4 of the received word. -/
def consultProb (C : Finset (Word 24)) (c : Word 24) (p : ℚ) : ℚ :=
  ∑ e ∈ univ.filter (fun e : Word 24 => hammingNorm e ≤ 4 ∧ AmbiguousAt C (c + e)),
    p ^ hammingNorm e * (1 - p) ^ (24 - hammingNorm e)

/-! ### Golay -/

lemma golay_unambiguous_le3 {c e : Word 24} (hc : c ∈ golayCode) (he : hammingNorm e ≤ 3) :
    ¬ AmbiguousAt golayCode (c + e) := by
  unfold AmbiguousAt
  push_neg
  apply Nat.lt_succ_of_le
  apply card_le_one.2
  have key : ∀ c' ∈ golayCode.filter (fun c' => hammingDist (c + e) c' ≤ 4), c' = c := by
    intro c' hc'
    simp only [mem_filter] at hc'
    by_contra hne
    have hmem := add_mem_golayCode hc hc'.1
    have h0 : c + c' ≠ 0 := fun h => hne (add_eq_zero_iff_eq.1 h).symm
    have h8 := golay_min_weight hmem h0
    have htri := hammingDist_triangle c (c + e) c'
    have h1 : hammingDist c (c + e) = hammingNorm e := by
      rw [hammingDist_eq_hammingNorm, word_sub_eq_add, ← add_assoc, word_add_self, zero_add]
    have h2 : hammingDist c c' = hammingNorm (c + c') := by
      rw [hammingDist_eq_hammingNorm, word_sub_eq_add]
    omega
  intro a ha b hb
  rw [key a ha, key b hb]

lemma golay_ambiguous_4 {c e : Word 24} (hc : c ∈ golayCode) (he : hammingNorm e = 4) :
    AmbiguousAt golayCode (c + e) := by
  unfold AmbiguousAt
  rw [golay_candidates_card hc he]
  norm_num

/-- **Golay consults its mirror exactly on the weight-4 corruptions.** -/
theorem golay_consultProb {c : Word 24} (hc : c ∈ golayCode) (p : ℚ) :
    consultProb golayCode c p = 10626 * p ^ 4 * (1 - p) ^ 20 := by
  unfold consultProb
  have hset : univ.filter (fun e : Word 24 => hammingNorm e ≤ 4 ∧ AmbiguousAt golayCode (c + e))
      = univ.filter (fun e : Word 24 => hammingNorm e = 4) := by
    ext e
    simp only [mem_filter, mem_univ, true_and]
    constructor
    · rintro ⟨h4, hamb⟩
      by_contra hne
      exact golay_unambiguous_le3 hc (by omega) hamb
    · intro h4
      exact ⟨by omega, golay_ambiguous_4 hc h4⟩
  rw [hset, sum_congr rfl (g := fun _ => p ^ 4 * (1 - p) ^ 20), sum_const, card_weight4]
  · simp only [nsmul_eq_mul]; push_cast; ring
  · intro e he
    simp only [mem_filter, mem_univ, true_and] at he
    rw [he]

/-! ### The five-label substrate -/

theorem mirror5_weight_counts :
    (∑ s : Word 12, ((mirror5Fiber s).filter
        (fun e => 2 ≤ (mirror5Fiber s).card ∧ hammingNorm e = 0)).card) = 0 ∧
    (∑ s : Word 12, ((mirror5Fiber s).filter
        (fun e => 2 ≤ (mirror5Fiber s).card ∧ hammingNorm e = 1)).card) = 24 ∧
    (∑ s : Word 12, ((mirror5Fiber s).filter
        (fun e => 2 ≤ (mirror5Fiber s).card ∧ hammingNorm e = 2)).card) = 258 ∧
    (∑ s : Word 12, ((mirror5Fiber s).filter
        (fun e => 2 ≤ (mirror5Fiber s).card ∧ hammingNorm e = 3)).card) = 1910 ∧
    (∑ s : Word 12, ((mirror5Fiber s).filter
        (fun e => 2 ≤ (mirror5Fiber s).card ∧ hammingNorm e = 4)).card) = 10446 := by
  unfold mirror5Fiber
  native_decide

/-- **List-size histogram of the five-label substrate**: the number of syndromes whose
class contains exactly `k` words of weight `≤ 4`, for `k = 0, …, 5`.  (Golay: 2325 classes
with one word and 1771 with six.) -/
theorem mirror5_list_histogram :
    (univ.filter (fun s : Word 12 => (mirror5Fiber s).card = 0)).card = 18 ∧
    (univ.filter (fun s : Word 12 => (mirror5Fiber s).card = 1)).card = 313 ∧
    (univ.filter (fun s : Word 12 => (mirror5Fiber s).card = 2)).card = 346 ∧
    (univ.filter (fun s : Word 12 => (mirror5Fiber s).card = 3)).card = 2000 ∧
    (univ.filter (fun s : Word 12 => (mirror5Fiber s).card = 4)).card = 1149 ∧
    (univ.filter (fun s : Word 12 => (mirror5Fiber s).card = 5)).card = 270 := by
  unfold mirror5Fiber
  native_decide

lemma mirror5_ambiguous_iff {c e : Word 24} (hc : c ∈ mirror5Code) :
    AmbiguousAt mirror5Code (c + e) ↔ 2 ≤ (mirror5Fiber (mirror5Syndrome e)).card := by
  unfold AmbiguousAt
  rw [mirror5_candidates_card hc]

/-- **Exact consultation probability of the five-label substrate.** -/
theorem mirror5_consultProb {c : Word 24} (hc : c ∈ mirror5Code) (p : ℚ) :
    consultProb mirror5Code c p =
      24 * p * (1 - p) ^ 23 + 258 * p ^ 2 * (1 - p) ^ 22 + 1910 * p ^ 3 * (1 - p) ^ 21
        + 10446 * p ^ 4 * (1 - p) ^ 20 := by
  set Y : Word 12 → Finset (Word 24) := fun s =>
    (mirror5Fiber s).filter (fun _ => 2 ≤ (mirror5Fiber s).card)
  have hset : univ.filter (fun e : Word 24 => hammingNorm e ≤ 4 ∧ AmbiguousAt mirror5Code (c + e))
      = univ.biUnion Y := by
    ext e
    simp only [mem_filter, mem_univ, true_and, mem_biUnion, Y]
    rw [mirror5_ambiguous_iff hc]
    constructor
    · rintro ⟨h4, h2⟩
      exact ⟨_, mem_mirror5Fiber h4, h2⟩
    · rintro ⟨s, hs, h2⟩
      obtain ⟨hsyn, h4⟩ := mirror5Fiber_spec s e hs
      rw [hsyn]
      exact ⟨h4, h2⟩
  have hdisj : (↑(univ : Finset (Word 12)) : Set (Word 12)).PairwiseDisjoint Y := by
    intro s _ s' _ hne
    rw [Function.onFun, disjoint_left]
    intro x hx hx'
    simp only [Y, mem_filter] at hx hx'
    exact hne ((mirror5Fiber_spec s x hx.1).1.symm.trans (mirror5Fiber_spec s' x hx'.1).1)
  have hfib : ∀ s, ∑ e ∈ Y s, p ^ hammingNorm e * (1 - p) ^ (24 - hammingNorm e) =
      ∑ w ∈ range 5, ((Y s).filter (fun e => hammingNorm e = w)).card *
        (p ^ w * (1 - p) ^ (24 - w)) := by
    intro s
    rw [← sum_fiberwise_of_maps_to (s := Y s) (t := range 5) (g := fun e => hammingNorm e)]
    · apply sum_congr rfl
      intro w _
      rw [sum_congr rfl (g := fun _ => p ^ w * (1 - p) ^ (24 - w)), sum_const, nsmul_eq_mul]
      intro e he
      simp only [mem_filter] at he
      rw [he.2]
    · intro e he
      simp only [Y, mem_filter] at he
      exact mem_range.2 (by have := (mirror5Fiber_spec s e he.1).2; omega)
  have hcount : ∀ w, (∑ s : Word 12, ((Y s).filter (fun e => hammingNorm e = w)).card) =
      ∑ s : Word 12, ((mirror5Fiber s).filter
        (fun e => 2 ≤ (mirror5Fiber s).card ∧ hammingNorm e = w)).card := by
    intro w
    apply sum_congr rfl
    intro s _
    simp only [Y, filter_filter]
  obtain ⟨h0, h1, h2, h3, h4⟩ := mirror5_weight_counts
  unfold consultProb
  rw [hset, sum_biUnion hdisj]
  rw [sum_congr rfl (fun s _ => hfib s), sum_comm]
  simp only [← sum_mul]
  rw [sum_range_succ, sum_range_succ, sum_range_succ, sum_range_succ, sum_range_succ,
    sum_range_zero]
  have e : ∀ w, (∑ s : Word 12, (((Y s).filter (fun e => hammingNorm e = w)).card : ℚ)) =
      ((∑ s : Word 12, ((mirror5Fiber s).filter
        (fun e => 2 ≤ (mirror5Fiber s).card ∧ hammingNorm e = w)).card : ℕ) : ℚ) := by
    intro w
    rw [← hcount w]
    push_cast
    rfl
  rw [e 0, e 1, e 2, e 3, e 4, h0, h1, h2, h3, h4]
  push_cast
  ring

/-! ### Comparison -/

/-- **The five-label substrate needs its mirror strictly more often than Golay**, at every
crossover probability `0 < p ≤ 1/2`. -/
theorem golay_consult_lt_mirror5 {c c₅ : Word 24} (hc : c ∈ golayCode) (hc₅ : c₅ ∈ mirror5Code)
    {p : ℚ} (hp0 : 0 < p) (hp : p ≤ 1 / 2) :
    consultProb golayCode c p < consultProb mirror5Code c₅ p := by
  rw [golay_consultProb hc, mirror5_consultProb hc₅]
  set q := 1 - p with hq
  have hq0 : 0 < q := by rw [hq]; linarith
  have hpq : p ≤ q := by rw [hq]; linarith
  have hq20 : 0 < q ^ 20 := pow_pos hq0 20
  have : 10626 * p ^ 4 * q ^ 20 < 24 * p * q ^ 23 + 258 * p ^ 2 * q ^ 22 +
      1910 * p ^ 3 * q ^ 21 + 10446 * p ^ 4 * q ^ 20 := by
    have hdiff : 24 * p * q ^ 23 + 258 * p ^ 2 * q ^ 22 + 1910 * p ^ 3 * q ^ 21 +
        10446 * p ^ 4 * q ^ 20 - 10626 * p ^ 4 * q ^ 20 =
        p * q ^ 20 * (24 * q ^ 3 + 258 * p * q ^ 2 + 1910 * p ^ 2 * q - 180 * p ^ 3) := by ring
    have hpos : 0 < p * q ^ 20 * (24 * q ^ 3 + 258 * p * q ^ 2 + 1910 * p ^ 2 * q - 180 * p ^ 3) := by
      apply mul_pos (mul_pos hp0 hq20)
      have h1 : p ^ 3 ≤ p ^ 2 * q := by
        have := mul_le_mul_of_nonneg_left hpq (by positivity : (0 : ℚ) ≤ p ^ 2)
        nlinarith
      have h2 : 0 < 24 * q ^ 3 := by positivity
      have h3 : 0 ≤ 258 * p * q ^ 2 := by positivity
      nlinarith
    linarith
  exact this

/-- **At `p = 1/100`** the five-label substrate consults its mirror more than 2000 times as
often as Golay. -/
theorem mirror5_consult_at_one_percent {c c₅ : Word 24} (hc : c ∈ golayCode)
    (hc₅ : c₅ ∈ mirror5Code) :
    2000 * consultProb golayCode c (1 / 100) < consultProb mirror5Code c₅ (1 / 100) := by
  rw [golay_consultProb hc, mirror5_consultProb hc₅]
  norm_num

end GLM
