import RequestProject.GLM.Tag

/-!
# A Delsarte linear-programming bound, certified exactly: every sender tag needs 8 labels

The phase-2 report quoted a *floating-point* linear-programming estimate: every 4096-word
length-24 design needs at least 8 labels for a sender-side tag.  This file turns that into a
theorem, with integer arithmetic only.

* `chi T x` : the character `(-1)^{|T ∩ supp x|}` of `𝔽₂ⁿ`, and `kraw a b k` the Krawtchouk
  number `∑ⱼ (-1)ʲ C(a,j) C(b,k-j)`.
* `sum_chi_powersetCard` : summing the characters of all `k`-sets at a word of weight `w`
  gives `kraw w (n - w) k`.
* `delsarte_nonneg` : for every set `S` of words and every `k`,
  `∑_{x,y ∈ S} kraw (d(x,y)) (n - d(x,y)) k ≥ 0` (Delsarte's inequalities).
* `card_le_551_of_dist_ge_9` : an explicit dual certificate (integer coefficients
  `65, 53, 19, 7, 1` and `1, 7, 19, 53`) shows that at most 551 words of `𝔽₂²⁴` can be pairwise
  at distance `≥ 9`.
* `tag_needs_eight_labels` : hence any sender-side tag that lets the receiver correct every
  corruption of weight `≤ 4`, for any 4096-word substrate of length 24, takes at least 8
  values (3 bits).  For Golay the floor is 86 (`golay_tag_lower`).
-/

open Finset

namespace GLM

/-- The sign `(-1)^a` of an element of `𝔽₂`. -/
def sgn2 (a : ZMod 2) : ℤ := if a = 0 then 1 else -1

lemma sgn2_add (a b : ZMod 2) : sgn2 (a + b) = sgn2 a * sgn2 b := by
  revert a b; decide

lemma sgn2_mul_self (a : ZMod 2) : sgn2 a * sgn2 a = 1 := by
  revert a; decide

/-- The character of `𝔽₂ⁿ` attached to a coordinate set `T`. -/
def chi {n : ℕ} (T : Finset (Fin n)) (x : Word n) : ℤ := ∏ j ∈ T, sgn2 (x j)

lemma chi_add {n : ℕ} (T : Finset (Fin n)) (x y : Word n) :
    chi T (x + y) = chi T x * chi T y := by
  simp only [chi, Pi.add_apply, sgn2_add, prod_mul_distrib]

/-- Krawtchouk number `K_k` at a word with `a` ones and `b` zeros. -/
def kraw (a b k : ℕ) : ℤ :=
  ∑ j ∈ range (k + 1), (-1) ^ j * (a.choose j : ℤ) * (b.choose (k - j) : ℤ)

lemma kraw_zero (a b : ℕ) : kraw a b 0 = 1 := by simp [kraw]

lemma kraw_nil (k : ℕ) : kraw 0 0 (k + 1) = 0 := by
  unfold kraw
  apply sum_eq_zero
  intro j hj
  rcases Nat.eq_zero_or_pos j with rfl | hj0
  · simp
  · simp [Nat.choose_eq_zero_of_lt hj0]

lemma kraw_succ_right (a b k : ℕ) : kraw a (b + 1) (k + 1) = kraw a b (k + 1) + kraw a b k := by
  unfold kraw
  rw [sum_range_succ, sum_range_succ (n := k + 1)]
  simp only [Nat.sub_self, Nat.choose_zero_right]
  have : ∑ j ∈ range (k + 1), (-1 : ℤ) ^ j * (a.choose j : ℤ) * ((b + 1).choose (k + 1 - j) : ℤ) =
      ∑ j ∈ range (k + 1), (-1 : ℤ) ^ j * (a.choose j : ℤ) * (b.choose (k + 1 - j) : ℤ) +
      ∑ j ∈ range (k + 1), (-1 : ℤ) ^ j * (a.choose j : ℤ) * (b.choose (k - j) : ℤ) := by
    rw [← sum_add_distrib]
    apply sum_congr rfl
    intro j hj
    rw [mem_range] at hj
    have : k + 1 - j = (k - j) + 1 := by omega
    rw [this, Nat.choose_succ_succ', Nat.cast_add]
    ring
  rw [this]
  ring

lemma kraw_succ_left (a b k : ℕ) : kraw (a + 1) b (k + 1) = kraw a b (k + 1) - kraw a b k := by
  unfold kraw
  rw [sum_range_succ', sum_range_succ' (n := k + 1)]
  simp only [pow_zero, Nat.choose_zero_right, Nat.cast_one, one_mul, Nat.sub_zero]
  have : ∑ i ∈ range (k + 1), (-1 : ℤ) ^ (i + 1) * ((a + 1).choose (i + 1) : ℤ) *
        (b.choose (k + 1 - (i + 1)) : ℤ) =
      ∑ i ∈ range (k + 1), (-1 : ℤ) ^ (i + 1) * (a.choose (i + 1) : ℤ) *
        (b.choose (k + 1 - (i + 1)) : ℤ) -
      ∑ i ∈ range (k + 1), (-1 : ℤ) ^ i * (a.choose i : ℤ) * (b.choose (k - i) : ℤ) := by
    rw [← sum_sub_distrib]
    apply sum_congr rfl
    intro i _
    rw [Nat.choose_succ_succ', Nat.cast_add, show k + 1 - (i + 1) = k - i by omega]
    ring
  rw [this]
  ring

/-- **Character sums are Krawtchouk numbers.**  For a coordinate set `s` and a word `z`,
the sum of the characters of all `k`-subsets of `s` at `z` is `kraw a b k`, where `a` and `b`
count the ones and zeros of `z` inside `s`. -/
theorem sum_chi_powersetCard {n : ℕ} (z : Word n) (s : Finset (Fin n)) (k : ℕ) :
    ∑ T ∈ powersetCard k s, chi T z =
      kraw (s.filter (fun j => z j ≠ 0)).card (s.filter (fun j => z j = 0)).card k := by
  induction s using Finset.induction_on generalizing k with
  | empty =>
    rcases k with _ | k
    · simp [chi, kraw_zero]
    · rw [powersetCard_eq_empty.2 (by simp)]
      simp [kraw_nil]
  | insert x s hx ih =>
    rcases k with _ | k
    · simp [chi, kraw_zero]
    · rw [powersetCard_succ_insert hx, sum_union]
      · rw [sum_image]
        · have hins : ∀ T ∈ powersetCard k s, chi (insert x T) z = sgn2 (z x) * chi T z := by
            intro T hT
            have hxT : x ∉ T := fun h => hx (mem_powersetCard.1 hT |>.1 h)
            simp only [chi, prod_insert hxT]
          rw [sum_congr rfl hins, ← mul_sum, ih, ih]
          by_cases hz : z x = 0
          · rw [filter_insert, filter_insert, if_neg (by simp [hz]), if_pos hz,
              card_insert_of_notMem (by simp [hx]), kraw_succ_right]
            simp [sgn2, hz]
          · rw [filter_insert, filter_insert, if_pos hz, if_neg hz,
              card_insert_of_notMem (by simp [hx]), kraw_succ_left]
            simp [sgn2, hz]
            ring
        · intro T hT T' hT' h
          have hxT : x ∉ T := fun h' => hx (mem_powersetCard.1 hT |>.1 h')
          have hxT' : x ∉ T' := fun h' => hx (mem_powersetCard.1 hT' |>.1 h')
          rw [← erase_insert hxT, h, erase_insert hxT']
      · rw [disjoint_left]
        intro T hT hT'
        obtain ⟨U, hU, rfl⟩ := mem_image.1 hT'
        exact hx ((mem_powersetCard.1 hT).1 (mem_insert_self x U))

lemma card_filter_eq_zero_word {n : ℕ} (z : Word n) :
    (univ.filter (fun j => z j = 0)).card = n - hammingNorm z := by
  have h := card_filter_add_card_filter_not (s := (univ : Finset (Fin n))) (fun j => z j = 0)
  simp only [card_univ, Fintype.card_fin] at h
  have : (univ.filter (fun j => ¬ z j = 0)).card = hammingNorm z := rfl
  omega

/-- The Krawtchouk number at the distance between two words is a sum of characters. -/
lemma kraw_dist_eq {n : ℕ} (x y : Word n) (k : ℕ) :
    kraw (hammingDist x y) (n - hammingDist x y) k =
      ∑ T ∈ powersetCard k univ, chi T x * chi T y := by
  have hd : hammingDist x y = hammingNorm (x + y) := by
    rw [hammingDist_eq_hammingNorm, sub_eq_add_neg]
    congr 1; funext j
    have : ∀ a : ZMod 2, -a = a := by decide
    exact congrArg (x j + ·) (this _)
  rw [hd, ← card_filter_eq_zero_word]
  rw [show hammingNorm (x + y) = (univ.filter (fun j => (x + y) j ≠ 0)).card from rfl,
    ← sum_chi_powersetCard]
  exact sum_congr rfl (fun T _ => chi_add T x y)

lemma sum3_swap {α β : Type*} (S : Finset α) (U : Finset β) (f : α → α → β → ℤ) :
    ∑ x ∈ S, ∑ y ∈ S, ∑ T ∈ U, f x y T = ∑ T ∈ U, ∑ x ∈ S, ∑ y ∈ S, f x y T := by
  rw [sum_comm]
  refine Eq.trans (sum_congr rfl (fun y _ => sum_comm)) ?_
  rw [sum_comm]
  exact sum_congr rfl (fun T _ => sum_comm)

/-- **Delsarte's inequalities.**  For every set of words and every `k`, the Krawtchouk
transform of its distance distribution is nonnegative. -/
theorem delsarte_nonneg {n : ℕ} (S : Finset (Word n)) (k : ℕ) :
    0 ≤ ∑ x ∈ S, ∑ y ∈ S, kraw (hammingDist x y) (n - hammingDist x y) k := by
  have : ∑ x ∈ S, ∑ y ∈ S, kraw (hammingDist x y) (n - hammingDist x y) k =
      ∑ T ∈ powersetCard k univ, (∑ x ∈ S, chi T x) ^ 2 := by
    simp only [kraw_dist_eq]
    rw [sum3_swap]
    simp only [sq, sum_mul_sum]
  rw [this]
  exact sum_nonneg (fun T _ => sq_nonneg _)

/-! ### The dual certificate for distance 9 in length 24 -/

/-- Coefficients of the dual certificate (scaled by 65). -/
def delsarteCoeff (k : ℕ) : ℤ :=
  [65, 53, 19, 7, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 7, 19, 53].getD k 0

/-- The certificate polynomial, as a function of the distance. -/
def delsarteCert (w : ℕ) : ℤ := ∑ k ∈ range 25, delsarteCoeff k * kraw w (24 - w) k

lemma delsarteCoeff_nonneg (k : ℕ) : 0 ≤ delsarteCoeff k := by
  unfold delsarteCoeff
  rcases lt_or_ge k 25 with h | h
  · interval_cases k <;> simp
  · rw [List.getD_eq_default _ _ (by simp; omega)]

lemma delsarteCert_zero : delsarteCert 0 = 35840 := by native_decide

lemma delsarteCert_nonpos : ∀ w : Fin 16, delsarteCert (w + 9) ≤ 0 := by native_decide

/-- **At most 551 words of `𝔽₂²⁴` are pairwise at distance `≥ 9`** (Delsarte LP bound,
certified with integer arithmetic). -/
theorem card_le_551_of_dist_ge_9 (S : Finset (Word 24))
    (h : ∀ x ∈ S, ∀ y ∈ S, x ≠ y → 9 ≤ hammingDist x y) : S.card ≤ 551 := by
  set tot := ∑ x ∈ S, ∑ y ∈ S, delsarteCert (hammingDist x y)
  have hswap : tot = ∑ k ∈ range 25, delsarteCoeff k *
      ∑ x ∈ S, ∑ y ∈ S, kraw (hammingDist x y) (24 - hammingDist x y) k := by
    simp only [tot, delsarteCert, mul_sum]
    rw [sum3_swap]
  have hlow : 65 * (S.card : ℤ) ^ 2 ≤ tot := by
    rw [hswap]
    have h0 : delsarteCoeff 0 * ∑ x ∈ S, ∑ y ∈ S,
        kraw (hammingDist x y) (24 - hammingDist x y) 0 = 65 * (S.card : ℤ) ^ 2 := by
      simp [kraw_zero, delsarteCoeff, sq]
    rw [← h0]
    exact single_le_sum (f := fun k => delsarteCoeff k * ∑ x ∈ S, ∑ y ∈ S,
        kraw (hammingDist x y) (24 - hammingDist x y) k)
      (fun k _ => mul_nonneg (delsarteCoeff_nonneg k) (delsarte_nonneg S k))
      (mem_range.2 (by norm_num))
  have hup : tot ≤ 35840 * S.card := by
    have hrow : ∀ x ∈ S, ∑ y ∈ S, delsarteCert (hammingDist x y) ≤ 35840 := by
      intro x hx
      rw [← add_sum_erase S _ hx, hammingDist_self, delsarteCert_zero]
      have : ∑ y ∈ S.erase x, delsarteCert (hammingDist x y) ≤ 0 := by
        apply sum_nonpos
        intro y hy
        have hne : y ≠ x := ne_of_mem_erase hy
        have h9 := h x hx y (mem_of_mem_erase hy) (Ne.symm hne)
        have h24 : hammingDist x y ≤ 24 := by
          have := hammingDist_le_card_fintype (x := x) (y := y)
          simpa using this
        have := delsarteCert_nonpos ⟨hammingDist x y - 9, by omega⟩
        simpa [show hammingDist x y - 9 + 9 = hammingDist x y by omega] using this
      linarith
    calc tot ≤ ∑ _x ∈ S, (35840 : ℤ) := sum_le_sum hrow
      _ = 35840 * S.card := by rw [sum_const, nsmul_eq_mul, mul_comm]
  have : 65 * (S.card : ℤ) ^ 2 ≤ 35840 * S.card := hlow.trans hup
  have hc : (65 * S.card : ℤ) ≤ 35840 := by
    rcases Nat.eq_zero_or_pos S.card with h0 | hpos
    · rw [h0]; norm_num
    · have hp : (0 : ℤ) < S.card := by exact_mod_cast hpos
      nlinarith
  omega

/-- **Every sender-side tag needs at least 8 labels.**  For any 4096-word substrate of length
24, a tag computed from the codeword alone that lets the receiver correct every corruption of
weight `≤ 4` takes at least 8 values, i.e. at least 3 bits. -/
theorem tag_needs_eight_labels (C : Finset (Word 24)) (hC : C.card = 4096) {α : Type*}
    [Fintype α] (τ : Word 24 → α) (h : TagCorrects C τ 4) : 8 ≤ Fintype.card α := by
  classical
  rw [tagCorrects_iff] at h
  have hfib : ∀ k : α, (C.filter (fun c => τ c = k)).card ≤ 551 := by
    intro k
    apply card_le_551_of_dist_ge_9
    intro x hx y hy hne
    simp only [mem_filter] at hx hy
    by_contra hlt
    exact h x hx.1 y hy.1 hne (by omega) (hx.2.trans hy.2.symm)
  have htot : C.card = ∑ k : α, (C.filter (fun c => τ c = k)).card :=
    card_eq_sum_card_fiberwise (fun _ _ => by simp)
  rw [hC] at htot
  have : ∑ k : α, (C.filter (fun c => τ c = k)).card ≤ ∑ _k : α, 551 :=
    sum_le_sum fun k _ => hfib k
  rw [sum_const, card_univ, smul_eq_mul] at this
  omega

end GLM
