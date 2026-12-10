/-
# No ghost is a codeword, and every ghost sits at even distance at least two

*Created 9 December 2026* (the `catenary_hodge_package` round, mark L4 of
`studies/CATENARY_HODGE_PACKAGE_STUDY.md` §5).

Q5's bar rests on this statement, and §9 measured it: every ghost is at an even
distance from the code, at least 2.  The file proves it:

* `col_sum_one` -- every column of the parity check matrix `H = [B | I₁₂]` has
  odd weight, decided on the table itself;
* `sum_syn_eq` -- summing a word's twelve syndrome bits gives its weight in
  `ZMod 2`, so the syndrome sees parity;
* `codeword_parity` -- a codeword therefore has even weight;
* `hdist_parity` -- the syndrome of a symmetric difference is the sum of the two
  syndromes, so the distance between a ghost and a codeword has even weight:
  both weights are even, and parity is additive there;
* `ghost_distance_statement` -- **L4**: a ghost is not a codeword, its distance
  to every codeword is even, and it is at least 2.

The parity is carried through `ZMod 2` rather than through cardinal arithmetic,
so no subtraction and no `omega` chain is needed: the only arithmetic step is
that a nonzero even number is at least 2.  The distance being *lower* than a
random set's is a measured reading (§9's `substrate/ghost_census.py`), not a
theorem, and is not claimed here.
-/
import RequestProject.GLM.GhostCensusCount

namespace GLM.GhostCensus

open Finset
open GLM.Golay24

/-- A ghost: a NOISE=0 word that is not a codeword. -/
def Ghost (v : Word) : Prop := NoiseZero v ∧ ¬ IsCodeword v

instance (v : Word) : Decidable (Ghost v) := by
  unfold Ghost
  infer_instance

/-! ## The parity that the syndrome carries -/

/-- Every column of `H = [B | I₁₂]` has odd weight. -/
theorem col_sum_one : ∀ k : Fin 24, (∑ i : Fin 12, col k i) = 1 := by
  decide

/-- The sum of a word's syndrome bits is its weight, in `ZMod 2`. -/
theorem sum_syn_eq (c : Word) : (∑ i : Fin 12, syn c i) = (c.card : ZMod 2) := by
  have h1 : ∀ i : Fin 12, syn c i = ∑ k ∈ c, col k i := by
    intro i
    simp only [syn, Finset.sum_apply]
  rw [Finset.sum_congr rfl (fun i _ => h1 i), Finset.sum_comm,
    Finset.sum_congr rfl (fun k _ => col_sum_one k), Finset.sum_const, nsmul_eq_mul, mul_one]

/-- An even number is zero in `ZMod 2`. -/
theorem cast_eq_zero_of_parity {n : ℕ} (h : n % 2 = 0) : (n : ZMod 2) = 0 := by
  have h' : (n : ZMod 2) = ((0 : ℕ) : ZMod 2) :=
    (ZMod.natCast_eq_natCast_iff' n 0 2).2 (by simpa using h)
  simpa using h'

/-- A codeword has even weight: it is doubly even. -/
theorem codeword_parity {c : Word} (hc : IsCodeword c) : c.card % 2 = 0 := by
  have h0 : (c.card : ZMod 2) = 0 := by
    rw [← sum_syn_eq c, hc]
    simp
  have h' : (c.card : ZMod 2) = ((0 : ℕ) : ZMod 2) := by simpa using h0
  simpa using (ZMod.natCast_eq_natCast_iff' c.card 0 2).1 h'

/-- A codeword has even weight. -/
theorem codeword_even {c : Word} (hc : IsCodeword c) : Even c.card :=
  Nat.even_iff.2 (codeword_parity hc)

/-- The distance from a ghost to a codeword has even weight: the syndrome is
additive over symmetric difference, so both even weights add to zero. -/
theorem hdist_parity {v c : Word} (hg : Ghost v) (hc : IsCodeword c) :
    hdist v c % 2 = 0 := by
  have h1 : ((symmDiff v c).card : ZMod 2) = (v.card : ZMod 2) + (c.card : ZMod 2) := by
    rw [← sum_syn_eq (symmDiff v c), syn_symmDiff, Finset.sum_add_distrib, sum_syn_eq v,
      sum_syn_eq c]
  have h2 : ((symmDiff v c).card : ZMod 2) = 0 := by
    rw [h1, cast_eq_zero_of_parity (noiseZero_parity v hg.1),
      cast_eq_zero_of_parity (codeword_parity hc), add_zero]
  have h3 : ((symmDiff v c).card : ZMod 2) = ((0 : ℕ) : ZMod 2) := by simpa using h2
  have h4 := (ZMod.natCast_eq_natCast_iff' ((symmDiff v c).card) 0 2).1 h3
  show (symmDiff v c).card % 2 = 0
  simpa using h4

/-! ## L4 -/

theorem ghost_not_codeword {v : Word} (hg : Ghost v) : ¬ IsCodeword v := hg.2

theorem ghost_distance_even {v c : Word} (hg : Ghost v) (hc : IsCodeword c) :
    Even (hdist v c) :=
  Nat.even_iff.2 (hdist_parity hg hc)

theorem ghost_distance_ne_zero {v c : Word} (hg : Ghost v) (hc : IsCodeword c) :
    hdist v c ≠ 0 := by
  intro h
  rw [hdist_eq_zero_iff] at h
  exact hg.2 (h ▸ hc)

/-- A nonzero even number is at least two: `2 = 1 + 1` is the first even
count, and only `0` is even and below it. -/
theorem ghost_distance_at_least_two {v c : Word} (hg : Ghost v) (hc : IsCodeword c) :
    2 ≤ hdist v c := by
  obtain ⟨k, hk⟩ := ghost_distance_even hg hc
  have hn := ghost_distance_ne_zero hg hc
  omega

/-- **L4.**  No ghost is a codeword, and every ghost's distance to the code is
even and at least two. -/
theorem ghost_distance_statement {v c : Word} (hg : Ghost v) (hc : IsCodeword c) :
    ¬ IsCodeword v ∧ Even (hdist v c) ∧ 2 ≤ hdist v c :=
  ⟨ghost_not_codeword hg, ghost_distance_even hg hc, ghost_distance_at_least_two hg hc⟩

end GLM.GhostCensus
