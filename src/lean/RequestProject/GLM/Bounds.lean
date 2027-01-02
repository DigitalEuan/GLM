module

public import Mathlib

/-!
# Universal limits for binary substrates (any code, any decoder)

*Created 31 December 2026 (installed into the build tree from `source_material/ToDo/dimensions_aristotle/RequestProject/GLM/Bounds.lean`; the supplied copy is unchanged, directive D22).*

This file contains the parameter-free part of the study: statements that hold for
*every* binary substrate `C ⊆ 𝔽₂ⁿ` and *every* decoding rule `D`, not just for the
Golay code.  They are the "boundaries" against which the Golay–Leech substrate is
measured in `RequestProject/GLM/GolayOptimal.lean`.

* `GLM.card_sphere` : the Hamming sphere of radius `i` in `𝔽₂ⁿ` has `n.choose i` points.
* `GLM.successProb_le_qpBound` : on the binary symmetric channel with crossover
  probability `p ≤ 1/2`, the probability of correct decoding of *any* code with any
  decoder is at most the "quasi-perfect bound" `qpBound`.
* `GLM.card_mul_ballVol_le_of_corrects` : (sphere packing) a substrate that uniquely
  corrects every corruption of weight `≤ t` satisfies `|C| · V(n,t) ≤ 2ⁿ`.
* `GLM.card_near_le` : (negative-space floor) at most `|C| · V(n,t)` received words
  can be decoded to a codeword at distance `≤ t`.
* `GLM.card_corrected_next_shell_le` : if all corruptions of weight `≤ t` are corrected,
  then at most `2ⁿ - |C| V(n,t)` (codeword, weight-`(t+1)` corruption) pairs can be
  corrected.
* `GLM.card_mul_ballVol_le_side_info` : (clarification floor) a receiver that gets the
  corrupted word plus one of `K` possible side observations about the corruption
  can correct all corruptions of weight `≤ r` only if `|C| · V(n,r) ≤ 2ⁿ · K`.
-/

@[expose] public section

open Finset

namespace GLM

/-- Binary words of length `n`. -/
abbrev Word (n : ℕ) := Fin n → ZMod 2

/-- Volume of the Hamming ball of radius `t` in `𝔽₂ⁿ`. -/
def ballVol (n t : ℕ) : ℕ := ∑ i ∈ range (t + 1), n.choose i

/-- Probability that the binary symmetric channel with crossover probability `p`
produces one *specific* error pattern of weight `i` on `n` bits. -/
noncomputable def bscWeight (n : ℕ) (p : ℝ) (i : ℕ) : ℝ := p ^ i * (1 - p) ^ (n - i)

/-- Probability of correct decoding for the code `C` with decoder `D` on the binary
symmetric channel with crossover probability `p`, when the transmitted codeword is
uniformly distributed on `C`. -/
noncomputable def successProb {n : ℕ} (C : Finset (Word n)) (D : Word n → Word n) (p : ℝ) :
    ℝ :=
  (∑ c ∈ C, ∑ y ∈ univ.filter (fun y => D y = c), bscWeight n p (hammingDist y c)) / C.card

/-- The quasi-perfect bound for `M` codewords in `𝔽₂ⁿ` at threshold `t`:
fill every decoding region with the full radius-`t` ball and put all remaining
received words at distance exactly `t + 1`. -/
noncomputable def qpBound (n M t : ℕ) (p : ℝ) : ℝ :=
  ((M : ℝ) * ∑ i ∈ range (t + 1), (n.choose i : ℝ) * (bscWeight n p i - bscWeight n p (t + 1))
    + (2 : ℝ) ^ n * bscWeight n p (t + 1)) / M

lemma card_word (n : ℕ) : Fintype.card (Word n) = 2 ^ n := by
  simp [Word, ZMod.card]

lemma zmod2_ne_iff (a b : ZMod 2) : a ≠ b ↔ a = b + 1 := by
  revert a b; decide

/-- The Hamming sphere of radius `i` around any word has `n.choose i` points. -/
theorem card_sphere {n : ℕ} (c : Word n) (i : ℕ) :
    (univ.filter (fun y : Word n => hammingDist y c = i)).card = n.choose i := by
  have h : (univ.filter (fun y : Word n => hammingDist y c = i)).card
      = (powersetCard i (univ : Finset (Fin n))).card := by
    refine Finset.card_bij' (fun y _ => univ.filter (fun j => y j ≠ c j))
      (fun S _ => fun j => if j ∈ S then c j + 1 else c j) ?_ ?_ ?_ ?_
    · intro y hy
      simp only [mem_filter, mem_univ, true_and] at hy
      simp only [mem_powersetCard, subset_univ, true_and]
      exact hy
    · intro S hS
      simp only [mem_powersetCard, subset_univ, true_and] at hS
      simp only [mem_filter, mem_univ, true_and]
      unfold hammingDist
      convert hS using 2
      ext j
      by_cases hj : j ∈ S <;> simp [hj]
    · intro y hy
      funext j
      by_cases hj : y j = c j
      · simp [hj]
      · simp [(zmod2_ne_iff _ _).1 hj]
    · intro S hS
      ext j
      by_cases hj : j ∈ S <;> simp [hj]
  rw [h, card_powersetCard, card_univ, Fintype.card_fin]

/-- Sum of a function of the distance over a Hamming ball. -/
theorem sum_ball {n : ℕ} (c : Word n) (t : ℕ) (g : ℕ → ℝ) :
    ∑ y ∈ univ.filter (fun y : Word n => hammingDist y c ≤ t), g (hammingDist y c)
      = ∑ i ∈ range (t + 1), (n.choose i : ℝ) * g i := by
  rw [← Finset.sum_fiberwise_of_maps_to (g := fun y => hammingDist y c) (t := range (t+1))]
  · apply Finset.sum_congr rfl
    intro i hi
    rw [Finset.sum_congr rfl (g := fun _ => g i)]
    · rw [Finset.sum_const, nsmul_eq_mul]
      congr 1
      rw [Finset.filter_filter]
      have : (univ.filter (fun y : Word n => hammingDist y c ≤ t ∧ hammingDist y c = i))
          = univ.filter (fun y : Word n => hammingDist y c = i) := by
        ext y; simp only [mem_filter, mem_univ, true_and]
        constructor
        · exact fun h => h.2
        · intro h; refine ⟨?_, h⟩; have := mem_range.1 hi; omega
      rw [this, card_sphere]
    · intro y hy; simp only [mem_filter] at hy; rw [hy.2]
  · intro y hy; simp only [mem_filter, mem_univ, true_and] at hy; exact mem_range.2 (by omega)

/-- The Hamming ball of radius `t` has `V(n,t)` points. -/
theorem card_ball {n : ℕ} (c : Word n) (t : ℕ) :
    (univ.filter (fun y : Word n => hammingDist y c ≤ t)).card = ballVol n t := by
  rw [Finset.card_eq_sum_card_fiberwise (f := fun y => hammingDist y c) (t := range (t+1))]
  · unfold ballVol
    apply Finset.sum_congr rfl
    intro i hi
    rw [Finset.filter_filter, ← card_sphere c i]
    congr 1
    ext y; simp only [mem_filter, mem_univ, true_and]
    constructor
    · exact fun h => h.2
    · intro h; refine ⟨?_, h⟩; have := mem_range.1 hi; omega
  · intro y hy; simp only [coe_filter, mem_univ, true_and, Set.mem_setOf_eq] at hy
    simp only [coe_range, Set.mem_Iio]; omega

lemma card_wt_le {n : ℕ} (t : ℕ) :
    (univ.filter (fun e : Word n => hammingNorm e ≤ t)).card = ballVol n t := by
  rw [← card_ball (0 : Word n) t]
  simp [hammingDist_zero_right]

theorem bscWeight_succ_le {n : ℕ} {p : ℝ} (hp0 : 0 ≤ p) (hp : p ≤ 1 / 2) {i : ℕ}
    (hi : i + 1 ≤ n) : bscWeight n p (i+1) ≤ bscWeight n p i := by
  unfold bscWeight
  obtain ⟨k, rfl⟩ : ∃ k, n = i + 1 + k := ⟨n - (i+1), by omega⟩
  have h1 : i + 1 + k - (i + 1) = k := by omega
  have h2 : i + 1 + k - i = k + 1 := by omega
  rw [h1, h2, pow_succ, pow_succ]
  have hq : 0 ≤ 1 - p := by linarith
  have : p ^ i * p * (1 - p) ^ k = (p ^ i * (1-p)^k) * p := by ring
  rw [this]
  have : p ^ i * ((1 - p) ^ k * (1 - p)) = (p ^ i * (1-p)^k) * (1 - p) := by ring
  rw [this]
  apply mul_le_mul_of_nonneg_left (by linarith)
  exact mul_nonneg (pow_nonneg hp0 _) (pow_nonneg hq _)

/-- For `p ≤ 1/2` the weight of a single error pattern decreases with its weight. -/
theorem bscWeight_antitone {n : ℕ} {p : ℝ} (hp0 : 0 ≤ p) (hp : p ≤ 1 / 2) {i j : ℕ}
    (hij : i ≤ j) (hj : j ≤ n) : bscWeight n p j ≤ bscWeight n p i := by
  induction j, hij using Nat.le_induction with
  | base => exact le_refl _
  | succ j hij ih => exact (bscWeight_succ_le hp0 hp hj).trans (ih (by omega))

theorem bscWeight_nonneg {n : ℕ} {p : ℝ} (hp0 : 0 ≤ p) (hp1 : p ≤ 1) (i : ℕ) :
    0 ≤ bscWeight n p i := by
  unfold bscWeight
  exact mul_nonneg (pow_nonneg hp0 _) (pow_nonneg (by linarith) _)

/-- **Universal BSC bound.**  For every code `C ⊆ 𝔽₂ⁿ`, every decoder `D`, every
crossover probability `0 ≤ p ≤ 1/2` and every threshold `t < n`, the probability of
correct decoding is at most `qpBound n |C| t p`. -/
theorem successProb_le_qpBound {n : ℕ} (C : Finset (Word n)) (D : Word n → Word n)
    {p : ℝ} (hp0 : 0 ≤ p) (hp : p ≤ 1 / 2) {t : ℕ} (ht : t < n) :
    successProb C D p ≤ qpBound n C.card t p := by
  set w := bscWeight n p with hw
  set W := w (t + 1)
  have hW : 0 ≤ W := bscWeight_nonneg hp0 (by linarith) _
  have key : ∀ c y, (if D y = c then w (hammingDist y c) else 0)
      ≤ (if D y = c then W else 0)
        + (if hammingDist y c ≤ t then w (hammingDist y c) - W else 0) := by
    intro c y
    have hle : hammingDist y c ≤ n := by
      simpa using (hammingDist_le_card_fintype (x := y) (y := c))
    by_cases h1 : D y = c <;> by_cases h2 : hammingDist y c ≤ t <;>
      simp only [h1, h2, if_true, if_false]
    · linarith
    · have := bscWeight_antitone (n := n) hp0 hp (show t + 1 ≤ hammingDist y c by omega) hle
      linarith
    · have := bscWeight_antitone (n := n) hp0 hp (show hammingDist y c ≤ t + 1 by omega)
        (show t + 1 ≤ n by omega)
      linarith
    · simp
  have hN : (∑ c ∈ C, ∑ y ∈ univ.filter (fun y => D y = c), w (hammingDist y c))
      ≤ (C.card : ℝ) * ∑ i ∈ range (t + 1), (n.choose i : ℝ) * (w i - W) + 2 ^ n * W := by
    simp_rw [Finset.sum_filter]
    calc (∑ c ∈ C, ∑ y, if D y = c then w (hammingDist y c) else 0)
        ≤ ∑ c ∈ C, ∑ y, ((if D y = c then W else 0)
            + (if hammingDist y c ≤ t then w (hammingDist y c) - W else 0)) :=
          Finset.sum_le_sum fun c _ => Finset.sum_le_sum fun y _ => key c y
      _ = (∑ c ∈ C, ∑ y, (if D y = c then W else 0))
            + ∑ c ∈ C, ∑ y, (if hammingDist y c ≤ t then w (hammingDist y c) - W else 0) := by
          simp only [Finset.sum_add_distrib]
      _ ≤ 2 ^ n * W + (C.card : ℝ) * ∑ i ∈ range (t + 1), (n.choose i : ℝ) * (w i - W) := by
          apply add_le_add
          · rw [Finset.sum_comm]
            have : ∀ y, (∑ c ∈ C, (if D y = c then W else 0)) ≤ W := by
              intro y
              rw [Finset.sum_ite_eq]
              split_ifs <;> linarith
            calc (∑ y, ∑ c ∈ C, (if D y = c then W else 0)) ≤ ∑ _y : Word n, W :=
                  Finset.sum_le_sum fun y _ => this y
              _ = 2 ^ n * W := by
                  rw [Finset.sum_const, card_univ, card_word, nsmul_eq_mul]; push_cast; ring
          · apply le_of_eq
            simp_rw [← Finset.sum_filter]
            simp_rw [sum_ball _ t (fun i => w i - W)]
            rw [Finset.sum_const, nsmul_eq_mul]
      _ = _ := by ring
  unfold successProb qpBound
  rcases Nat.eq_zero_or_pos C.card with h0 | hpos
  · simp [h0]
  · exact div_le_div_of_nonneg_right hN (by positivity)

/-- **Sphere packing for decoders.**  If `D` corrects every corruption of weight `≤ t`
of every codeword of `C`, then `|C| · V(n,t) ≤ 2ⁿ`. -/
theorem card_mul_ballVol_le_of_corrects {n : ℕ} (C : Finset (Word n)) (D : Word n → Word n)
    (t : ℕ) (hD : ∀ c ∈ C, ∀ e : Word n, hammingNorm e ≤ t → D (c + e) = c) :
    C.card * ballVol n t ≤ 2 ^ n := by
  have hdec : ∀ c ∈ C, ∀ y : Word n, hammingDist y c ≤ t → D y = c := by
    intro c hc y hy
    have := hD c hc (y - c) (by rwa [← hammingDist_eq_hammingNorm])
    simpa using this
  have hdisj : (C : Set (Word n)).PairwiseDisjoint
      (fun c => univ.filter (fun y : Word n => hammingDist y c ≤ t)) := by
    intro c hc c' hc' hne
    rw [Function.onFun, Finset.disjoint_left]
    intro y hy hy'
    simp only [mem_filter, mem_univ, true_and] at hy hy'
    exact hne ((hdec c hc y hy).symm.trans (hdec c' hc' y hy'))
  calc C.card * ballVol n t
        = ∑ c ∈ C, (univ.filter (fun y : Word n => hammingDist y c ≤ t)).card := by
        rw [Finset.sum_congr rfl (fun c _ => card_ball c t), Finset.sum_const, smul_eq_mul]
    _ = (C.biUnion (fun c => univ.filter (fun y : Word n => hammingDist y c ≤ t))).card :=
        (Finset.card_biUnion hdisj).symm
    _ ≤ (univ : Finset (Word n)).card := Finset.card_le_univ _
    _ = 2 ^ n := by rw [card_univ, card_word]

/-- **Negative-space floor.**  For any code and decoder, at most `|C| · V(n,t)` received
words are decoded to a codeword at distance `≤ t`. -/
theorem card_near_le {n : ℕ} (C : Finset (Word n)) (D : Word n → Word n) (t : ℕ) :
    (univ.filter (fun y => D y ∈ C ∧ hammingDist y (D y) ≤ t)).card ≤ C.card * ballVol n t := by
  calc (univ.filter (fun y => D y ∈ C ∧ hammingDist y (D y) ≤ t)).card
      ≤ (C.biUnion (fun c => univ.filter (fun y : Word n => hammingDist y c ≤ t))).card := by
        apply Finset.card_le_card
        intro y hy
        simp only [mem_filter, mem_univ, true_and] at hy
        simp only [mem_biUnion, mem_filter, mem_univ, true_and]
        exact ⟨D y, hy.1, hy.2⟩
    _ ≤ ∑ c ∈ C, (univ.filter (fun y : Word n => hammingDist y c ≤ t)).card :=
        Finset.card_biUnion_le
    _ = C.card * ballVol n t := by
        rw [Finset.sum_congr rfl (fun c _ => card_ball c t), Finset.sum_const, smul_eq_mul]

/-- **Next-shell resolvability bound.**  If `D` corrects all corruptions of weight `≤ t`,
then the number of (codeword, weight-`(t+1)` corruption) pairs it corrects is at most
`2ⁿ - |C| · V(n,t)`. -/
theorem card_corrected_next_shell_le {n : ℕ} (C : Finset (Word n)) (D : Word n → Word n)
    (t : ℕ) (hD : ∀ c ∈ C, ∀ e : Word n, hammingNorm e ≤ t → D (c + e) = c) :
    ((C ×ˢ (univ : Finset (Word n))).filter
        (fun ce => hammingNorm ce.2 = t + 1 ∧ D (ce.1 + ce.2) = ce.1)).card
      + C.card * ballVol n t ≤ 2 ^ n := by
  set S1 := (C ×ˢ (univ : Finset (Word n))).filter
        (fun ce => hammingNorm ce.2 = t + 1 ∧ D (ce.1 + ce.2) = ce.1)
  set S0 := (C ×ˢ (univ : Finset (Word n))).filter (fun ce => hammingNorm ce.2 ≤ t)
  have h0 : S0.card = C.card * ballVol n t := by
    have : S0 = C ×ˢ (univ.filter (fun e : Word n => hammingNorm e ≤ t)) := by
      ext ⟨c, e⟩; simp [S0]
    rw [this, card_product, card_wt_le]
  have hdisj : Disjoint S1 S0 := by
    rw [Finset.disjoint_left]
    rintro ⟨c, e⟩ h1 h0
    simp only [S1, S0, mem_filter] at h1 h0
    omega
  have hgood : ∀ ce ∈ S1 ∪ S0, D (ce.1 + ce.2) = ce.1 := by
    rintro ⟨c, e⟩ h
    rcases mem_union.1 h with h | h
    · simp only [S1, mem_filter] at h; exact h.2.2
    · simp only [S0, mem_filter, mem_product] at h; exact hD c h.1.1 e h.2
  have hinj : Set.InjOn (fun ce : Word n × Word n => ce.1 + ce.2) ↑(S1 ∪ S0) := by
    rintro ⟨c, e⟩ h ⟨c', e'⟩ h' heq
    simp only at heq
    have hc : c = c' := by
      have a := hgood _ h; have b := hgood _ h'
      simp only at a b; rw [← a, ← b, heq]
    subst hc
    simp only [Prod.mk.injEq, true_and]
    exact add_left_cancel heq
  rw [← h0, ← Finset.card_union_of_disjoint hdisj]
  calc (S1 ∪ S0).card ≤ (univ : Finset (Word n)).card :=
        Finset.card_le_card_of_injOn _ (fun _ _ => mem_univ _) hinj
    _ = 2 ^ n := by rw [card_univ, card_word]

/-- **Clarification (side-information) floor.**  Suppose the receiver sees the corrupted
word `c + e` together with a side observation `σ e ∈ Fin K` about the corruption, and a
rule `D` recovers `c` for every codeword and every corruption of weight `≤ r`.  Then
`|C| · V(n,r) ≤ 2ⁿ · K`. -/
theorem card_mul_ballVol_le_side_info {n K : ℕ} (C : Finset (Word n)) (σ : Word n → Fin K)
    (D : Word n → Fin K → Word n) (r : ℕ)
    (hD : ∀ c ∈ C, ∀ e : Word n, hammingNorm e ≤ r → D (c + e) (σ e) = c) :
    C.card * ballVol n r ≤ 2 ^ n * K := by
  set S0 := C ×ˢ (univ.filter (fun e : Word n => hammingNorm e ≤ r))
  have h0 : S0.card = C.card * ballVol n r := by rw [card_product, card_wt_le]
  have hinj : Set.InjOn (fun ce : Word n × Word n => (ce.1 + ce.2, σ ce.2)) ↑S0 := by
    rintro ⟨c, e⟩ h ⟨c', e'⟩ h' heq
    simp only [S0, coe_product, Set.mem_prod, mem_coe, mem_filter, mem_univ, true_and] at h h'
    simp only [Prod.mk.injEq] at heq
    have hc : c = c' := by
      rw [← hD c h.1 e h.2, ← hD c' h'.1 e' h'.2, heq.1, heq.2]
    subst hc
    simp only [Prod.mk.injEq, true_and]
    exact add_left_cancel heq.1
  rw [← h0]
  calc S0.card ≤ (univ : Finset (Word n × Fin K)).card :=
        Finset.card_le_card_of_injOn _ (fun _ _ => mem_univ _) hinj
    _ = 2 ^ n * K := by rw [card_univ, Fintype.card_prod, card_word, Fintype.card_fin]

/-- **Design criterion (attaining the bound).**  If a decoder always outputs a codeword,
corrects every corruption of weight `≤ t`, and decodes every received word within
distance `t + 1` (a *quasi-perfect* decoder), then its success probability equals
`qpBound n |C| t p` for every `p`; by `successProb_le_qpBound` such a substrate is optimal
among all substrates of the same size and length when `p ≤ 1/2`. -/
theorem successProb_eq_qpBound_of_quasiPerfect {n : ℕ} (C : Finset (Word n))
    (D : Word n → Word n) (p : ℝ) (t : ℕ) (hC : ∀ y, D y ∈ C)
    (hcorr : ∀ c ∈ C, ∀ e : Word n, hammingNorm e ≤ t → D (c + e) = c)
    (hcov : ∀ y, hammingDist y (D y) ≤ t + 1) :
    successProb C D p = qpBound n C.card t p := by
  set w := bscWeight n p
  set W := w (t + 1)
  have hdec : ∀ c ∈ C, ∀ y : Word n, hammingDist y c ≤ t → D y = c := by
    intro c hc y hy
    have := hcorr c hc (y - c) (by rwa [← hammingDist_eq_hammingNorm])
    simpa using this
  have h1 : (∑ c ∈ C, ∑ y ∈ univ.filter (fun y => D y = c), w (hammingDist y c))
      = ∑ y, w (hammingDist y (D y)) := by
    rw [← Finset.sum_fiberwise_of_maps_to (s := univ) (t := C) (g := D)
      (fun y _ => hC y)]
    apply sum_congr rfl; intro c _
    apply sum_congr rfl; intro y hy
    simp only [mem_filter] at hy; rw [hy.2]
  have h2 : ∀ y, w (hammingDist y (D y))
      = W + (if hammingDist y (D y) ≤ t then w (hammingDist y (D y)) - W else 0) := by
    intro y
    split_ifs with h
    · ring
    · have : hammingDist y (D y) = t + 1 := by have := hcov y; omega
      rw [this]; ring
  have h3 : (∑ y, (if hammingDist y (D y) ≤ t then w (hammingDist y (D y)) - W else 0))
      = ∑ c ∈ C, ∑ y ∈ univ.filter (fun y : Word n => hammingDist y c ≤ t),
          (w (hammingDist y c) - W) := by
    rw [← sum_filter]
    rw [← Finset.sum_fiberwise_of_maps_to (s := univ.filter _) (t := C) (g := D)
      (fun y _ => hC y)]
    apply sum_congr rfl; intro c hc
    rw [filter_filter]
    have : univ.filter (fun i => hammingDist i (D i) ≤ t ∧ D i = c)
        = univ.filter (fun y : Word n => hammingDist y c ≤ t) := by
      ext y
      simp only [mem_filter, mem_univ, true_and]
      constructor
      · rintro ⟨h, rfl⟩; exact h
      · intro h
        have := hdec c hc y h
        exact ⟨by rw [this]; exact h, this⟩
    rw [this]
    apply sum_congr rfl; intro y hy
    rw [hdec c hc y (mem_filter.1 hy).2]
  unfold successProb qpBound
  rw [h1, sum_congr rfl (fun y _ => h2 y), sum_add_distrib, h3, sum_const, card_univ,
    card_word]
  simp_rw [sum_ball _ t (fun i => w i - W)]
  rw [sum_const, nsmul_eq_mul, nsmul_eq_mul]
  push_cast
  ring

end GLM
