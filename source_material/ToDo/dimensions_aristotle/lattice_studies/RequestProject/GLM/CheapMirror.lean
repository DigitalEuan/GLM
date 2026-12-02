module

public import RequestProject.GLM.Mirror

/-!
# Cheaper mirrors: general facts

This file collects code-independent facts used in the "cheaper mirror (fewer than six
labels)" study.

* `GLM.side_info_of_fiber_bound` : for a code described by a syndrome map, if every
  syndrome class holds at most `K` corruptions of weight `≤ r`, then `K` labels suffice.
* `GLM.candidates_card_eq_lowFiber` : for a code that is exactly the kernel of an additive
  syndrome map, the candidate list at a received word `c + e` is in bijection with the
  low-weight words of the syndrome class of `e`.
* `GLM.dist_ge_of_unambiguous` / `GLM.six_labels_of_unambiguous_le3` : a design in which
  no corruption of weight `≤ 3` ever produces an ambiguous candidate list has minimum
  distance at least `8`, hence needs at least six labels.
  Equivalently (`GLM.cheap_mirror_forces_early_ambiguity`), any design whose mirror uses
  at most five labels must already ask for clarification on some corruption of weight
  `≤ 3`.
-/

@[expose] public section

open Finset

namespace GLM

lemma word_sub_eq_add {n : ℕ} (x y : Word n) : x - y = x + y := by
  rw [sub_eq_add_neg]; congr 1; funext j
  have : ∀ a : ZMod 2, -a = a := by decide
  exact this _

/-- The words of weight `≤ r` with syndrome `s`. -/
def lowFiber {n : ℕ} {β : Type*} [DecidableEq β] (syn : Word n → β) (r : ℕ) (s : β) :
    Finset (Word n) :=
  univ.filter (fun e => hammingNorm e ≤ r ∧ syn e = s)

/-- **Labels from a syndrome bound.**  If a code is a union of fibres of a syndrome map
`syn` (in the sense that `syn (c + e) = syn e` for codewords `c`), and every syndrome class
contains at most `K` words of weight `≤ r`, then a side observation with `K` values lets
the receiver correct every corruption of weight `≤ r`. -/
theorem side_info_of_fiber_bound {n K r : ℕ} {β : Type*} [DecidableEq β]
    (C : Finset (Word n)) (syn : Word n → β)
    (hsyn : ∀ c ∈ C, ∀ e : Word n, syn (c + e) = syn e)
    (hK : ∀ s, (lowFiber syn r s).card ≤ K) :
    ∃ (σ : Word n → Fin K) (D : Word n → Fin K → Word n),
      ∀ c ∈ C, ∀ e : Word n, hammingNorm e ≤ r → D (c + e) (σ e) = c := by
  classical
  have emb : ∀ s : β, lowFiber syn r s ↪ Fin K := fun s =>
    (Fintype.equivFin (lowFiber syn r s)).toEmbedding.trans
      (Fin.castLEEmb (by simpa using hK s))
  let σ : Word n → Fin K := fun e =>
    if h : hammingNorm e ≤ r then emb (syn e) ⟨e, by simp [lowFiber, h]⟩
    else ⟨0, by
      by_contra hk
      have h0 := hK (syn 0)
      have : (0 : Word n) ∈ lowFiber syn r (syn 0) := by simp [lowFiber]
      have := card_pos.2 ⟨_, this⟩
      omega⟩
  let back : β → Fin K → Word n := fun s k =>
    if h : ∃ x : lowFiber syn r s, emb s x = k then (Classical.choose h).1 else 0
  refine ⟨σ, fun y k => y + back (syn y) k, ?_⟩
  intro c hc e he
  simp only [hsyn c hc e, σ, dif_pos he, back]
  have hex : ∃ x : lowFiber syn r (syn e),
      emb (syn e) x = emb (syn e) ⟨e, by simp [lowFiber, he]⟩ := ⟨_, rfl⟩
  rw [dif_pos hex]
  have := (emb (syn e)).injective (Classical.choose_spec hex)
  rw [this, add_assoc, word_add_self, add_zero]

/-- **Candidate lists of a linear code.**  If `C` is exactly the kernel of an additive
syndrome map, then for every codeword `c` and corruption `e` the codewords within distance
`r` of `c + e` correspond one-to-one to the words of weight `≤ r` in the syndrome class of
`e`. -/
theorem candidates_card_eq_lowFiber {n m : ℕ} (C : Finset (Word n)) (syn : Word n → Word m)
    (hadd : ∀ x y, syn (x + y) = syn x + syn y) (hker : ∀ x, x ∈ C ↔ syn x = 0)
    {c : Word n} (hc : c ∈ C) (e : Word n) (r : ℕ) :
    (C.filter (fun c' => hammingDist (c + e) c' ≤ r)).card = (lowFiber syn r (syn e)).card := by
  have hsc : syn c = 0 := (hker c).1 hc
  refine card_bij' (fun c' _ => c + e + c') (fun e' _ => c + e + e') ?_ ?_ ?_ ?_
  · intro c' hc'
    simp only [mem_filter] at hc'
    simp only [lowFiber, mem_filter, mem_univ, true_and]
    refine ⟨?_, ?_⟩
    · rw [hammingDist_eq_hammingNorm, word_sub_eq_add] at hc'; exact hc'.2
    · rw [hadd, hadd, hsc, (hker c').1 hc'.1, zero_add, add_zero]
  · intro e' he'
    simp only [lowFiber, mem_filter, mem_univ, true_and] at he'
    simp only [mem_filter]
    refine ⟨?_, ?_⟩
    · rw [hker, hadd, hadd, hsc, he'.2, zero_add, word_add_self]
    · rw [hammingDist_eq_hammingNorm, word_sub_eq_add, ← add_assoc, word_add_self, zero_add]
      exact he'.1
  · intro c' _
    show c + e + (c + e + c') = c'
    rw [← add_assoc, word_add_self, zero_add]
  · intro e' _
    show c + e + (c + e + e') = e'
    rw [← add_assoc, word_add_self, zero_add]

/-- A received word is *ambiguous at radius 4* for a code `C` if at least two codewords
lie within Hamming distance 4 of it, so that the receiver cannot decide alone and must
consult the mirror. -/
def AmbiguousAt (C : Finset (Word 24)) (y : Word 24) : Prop :=
  2 ≤ (C.filter (fun c' => hammingDist y c' ≤ 4)).card

instance (C : Finset (Word 24)) : DecidablePred (AmbiguousAt C) := fun y =>
  inferInstanceAs (Decidable (2 ≤ (C.filter (fun c' => hammingDist y c' ≤ 4)).card))

/-- If no corruption of weight `≤ t` is ever ambiguous, then any two distinct
codewords are at distance at least `t + 5`. -/
theorem dist_ge_of_unambiguous (C : Finset (Word 24)) (t : ℕ)
    (hun : ∀ c ∈ C, ∀ e : Word 24, hammingNorm e ≤ t →
      ∀ c' ∈ C, hammingDist (c + e) c' ≤ 4 → c' = c) :
    ∀ c ∈ C, ∀ c' ∈ C, c ≠ c' → t + 5 ≤ hammingDist c c' := by
  intro c hc c' hc' hne
  by_contra hlt
  push_neg at hlt
  obtain ⟨e, he, hdist⟩ := exists_split c c' (min t (hammingDist c c')) (min_le_right _ _)
  have := hun c hc e (by rw [he]; exact min_le_left _ _) c' hc' (by
    rw [hdist]; omega)
  exact hne this.symm

/-- **No early ambiguity forces six labels.**  For every 4096-word length-24 substrate in
which no corruption of weight `≤ 3` produces an ambiguous candidate list, every mirror that
resolves all corruptions of weight `≤ 4` needs at least six labels. -/
theorem six_labels_of_unambiguous_le3 (C : Finset (Word 24)) (hC : C.card = 4096)
    (hun : ∀ c ∈ C, ∀ e : Word 24, hammingNorm e ≤ 3 →
      ∀ c' ∈ C, hammingDist (c + e) c' ≤ 4 → c' = c)
    {K : ℕ} (σ : Word 24 → Fin K) (D : Word 24 → Fin K → Word 24)
    (hD : ∀ c ∈ C, ∀ e : Word 24, hammingNorm e ≤ 4 → D (c + e) (σ e) = c) : 6 ≤ K :=
  side_info_needs_six_of_dist8 C hC (dist_ge_of_unambiguous C 3 hun) σ D hD

/-- **A cheaper mirror forces early ambiguity.**  If a 4096-word length-24 substrate has a
mirror with at most five labels that resolves every corruption of weight `≤ 4`, then some
corruption of weight `≤ 3` already leaves at least two codewords within distance 4 of the
received word, so the mirror must be consulted below weight 4. -/
theorem cheap_mirror_forces_early_ambiguity (C : Finset (Word 24)) (hC : C.card = 4096)
    {K : ℕ} (hK : K ≤ 5) (σ : Word 24 → Fin K) (D : Word 24 → Fin K → Word 24)
    (hD : ∀ c ∈ C, ∀ e : Word 24, hammingNorm e ≤ 4 → D (c + e) (σ e) = c) :
    ∃ c ∈ C, ∃ e : Word 24, hammingNorm e ≤ 3 ∧ AmbiguousAt C (c + e) := by
  by_contra h
  push_neg at h
  have hun : ∀ c ∈ C, ∀ e : Word 24, hammingNorm e ≤ 3 →
      ∀ c' ∈ C, hammingDist (c + e) c' ≤ 4 → c' = c := by
    intro c hc e he c' hc' hd
    have h1 := h c hc e he
    unfold AmbiguousAt at h1
    push_neg at h1
    have hmem : c ∈ C.filter (fun c' => hammingDist (c + e) c' ≤ 4) := by
      simp only [mem_filter]
      refine ⟨hc, ?_⟩
      rw [hammingDist_eq_hammingNorm, word_sub_eq_add, add_comm c e, add_assoc,
        word_add_self, add_zero]
      omega
    have hmem' : c' ∈ C.filter (fun c' => hammingDist (c + e) c' ≤ 4) := by
      simp only [mem_filter]; exact ⟨hc', hd⟩
    exact card_le_one.1 (by omega) _ hmem' _ hmem
  have := six_labels_of_unambiguous_le3 C hC hun σ D hD
  omega

end GLM
