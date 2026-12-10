/-
# The NOISE=0 set has 8⁶ = 262,144 words

*Created 9 December 2026* (the `catenary_hodge_package` round, mark L2 of
`studies/CATENARY_HODGE_PACKAGE_STUDY.md` §5).

`GhostColumn.lean` proves that one MOG column admits eight patterns.  This file
joins six of them and proves the count:

* `columns_cover`, `column_disjoint` -- the six frame columns partition the 24
  coordinates;
* `biUnion_inter_column`, `assemble_inter` -- a choice of one pattern per
  column, read inside the column it came from, is that pattern;
* `noiseZero_iff_assembled` -- a word satisfies NOISE=0 exactly when it is
  assembled from the six column patterns;
* `assemble_injective` -- the 8⁶ choices give 8⁶ different words;
* `noiseZero_card` -- **the count**: `262144` words satisfy NOISE=0.
* `noiseZero_even` -- every such word has even weight, the fact L4 uses.

The count is arithmetic, as the study says: it does not depend on the code,
only on the six columns having four cells each.  Parity is carried as
`n % 2 = 0` where it is computed and as `Even` where it is argued; the two are
joined by `Nat.even_iff`.
-/
import RequestProject.GLM.GhostColumn

namespace GLM.GhostCensus

open Finset
open GLM.Golay24

/-- NOISE=0: every one of the six MOG columns has even weight. -/
def NoiseZero (v : Word) : Prop := ∀ c : Fin 6, (v ∩ column c).card % 2 = 0

instance (v : Word) : Decidable (NoiseZero v) := by
  unfold NoiseZero
  infer_instance

/-- One admissible pattern chosen in each column, read as one word. -/
def assemble (f : Fin 6 → Fin 8) : Word := univ.biUnion fun c => columnPattern c (f c)

theorem columns_cover : (univ : Finset (Fin 6)).biUnion column = univ := by
  decide

theorem column_disjoint : ∀ c c' : Fin 6, c ≠ c' → Disjoint (column c) (column c') := by
  intro c c' hne
  rw [Finset.disjoint_left]
  intro k hk hk'
  obtain ⟨r, -, hr⟩ := Finset.mem_image.1 hk
  obtain ⟨r', -, hr'⟩ := Finset.mem_image.1 hk'
  exact columnCells_ne hne r r' (hr.trans hr'.symm)

/-- A choice of one pattern per column, read inside a column, is that column's
pattern: the six columns partition the 24 coordinates. -/
theorem biUnion_inter_column (F : Fin 6 → Word) (hF : ∀ c, F c ⊆ column c) :
    ∀ c : Fin 6, (univ.biUnion F) ∩ column c = F c := by
  intro c
  ext k
  constructor
  · intro hk
    obtain ⟨hkU, hkc⟩ := Finset.mem_inter.1 hk
    obtain ⟨c', -, hk'⟩ := Finset.mem_biUnion.1 hkU
    by_cases hcc : c' = c
    · rw [hcc] at hk'
      exact hk'
    · exact absurd hkc (Finset.disjoint_left.1 (column_disjoint c' c hcc) (hF c' hk'))
  · intro hk
    exact Finset.mem_inter.2 ⟨Finset.mem_biUnion.2 ⟨c, Finset.mem_univ c, hk⟩, hF c hk⟩

theorem assemble_inter (f : Fin 6 → Fin 8) :
    ∀ c : Fin 6, assemble f ∩ column c = columnPattern c (f c) :=
  biUnion_inter_column (fun c => columnPattern c (f c))
    (fun c => columnPattern_subset c (f c))

theorem assemble_noiseZero (f : Fin 6 → Fin 8) : NoiseZero (assemble f) := by
  intro c
  rw [assemble_inter f c]
  exact columnPattern_parity c (f c)

/-- A word is the union of its six column pieces. -/
theorem eq_biUnion_inter_columns (v : Word) :
    v = univ.biUnion (fun c => v ∩ column c) := by
  ext k
  constructor
  · intro hk
    have hmem : k ∈ univ.biUnion column := by
      rw [columns_cover]
      exact Finset.mem_univ k
    obtain ⟨c, -, hkc⟩ := Finset.mem_biUnion.1 hmem
    exact Finset.mem_biUnion.2 ⟨c, Finset.mem_univ c, Finset.mem_inter.2 ⟨hk, hkc⟩⟩
  · intro hk
    obtain ⟨c, -, hkc⟩ := Finset.mem_biUnion.1 hk
    exact (Finset.mem_inter.1 hkc).1

/-- Reading a word inside a column back in row coordinates. -/
def rowsOf (c : Fin 6) (s : Word) : Finset (Fin 4) :=
  univ.filter fun r => columnCells c r ∈ s

/-- A word inside a column is its own row set, read back. -/
theorem image_rowsOf {c : Fin 6} {s : Word} (hs : s ⊆ column c) :
    (rowsOf c s).image (columnCells c) = s := by
  ext k
  constructor
  · intro hk
    obtain ⟨r, hr, rfl⟩ := Finset.mem_image.1 hk
    exact (Finset.mem_filter.1 hr).2
  · intro hk
    have hk' : k ∈ (univ : Finset (Fin 4)).image (columnCells c) := hs hk
    obtain ⟨r, -, rfl⟩ := Finset.mem_image.1 hk'
    exact Finset.mem_image.2 ⟨r, Finset.mem_filter.2 ⟨Finset.mem_univ r, hk⟩, rfl⟩

/-- A word's size is the sum of its six column pieces. -/
theorem card_eq_sum_columns (v : Word) : v.card = ∑ c : Fin 6, (v ∩ column c).card := by
  have hdisj : ∀ c ∈ (univ : Finset (Fin 6)), ∀ c' ∈ (univ : Finset (Fin 6)), c ≠ c' →
      Disjoint (v ∩ column c) (v ∩ column c') := by
    intro c _ c' _ hne
    have hcc := column_disjoint c c' hne
    rw [Finset.disjoint_left] at hcc ⊢
    intro k hk hk'
    exact hcc (Finset.mem_inter.1 hk).2 (Finset.mem_inter.1 hk').2
  rw [eq_biUnion_inter_columns v, Finset.card_biUnion hdisj]
  simp

/-- A sum of even numbers is even. -/
theorem even_sum {ι : Type*} (S : Finset ι) (f : ι → ℕ)
    (h : ∀ i ∈ S, Even (f i)) : Even (∑ i ∈ S, f i) := by
  classical
  have hadd : ∀ a b : ℕ, Even a → Even b → Even (a + b) := by
    intro a b ha hb
    obtain ⟨i, hi⟩ := ha
    obtain ⟨j, hj⟩ := hb
    exact ⟨i + j, by omega⟩
  induction S using Finset.induction with
  | empty => simp
  | insert a s ha ih =>
      rw [Finset.sum_insert ha]
      exact hadd _ _ (h a (Finset.mem_insert_self a s))
        (ih fun i hi => h i (Finset.mem_insert_of_mem hi))

/-- A NOISE=0 word has even weight, since each of its six column pieces has
even size. -/
theorem noiseZero_even (v : Word) (h : NoiseZero v) : Even v.card := by
  rw [card_eq_sum_columns v]
  exact even_sum _ _ fun c _ => Nat.even_iff.2 (h c)

/-- The same fact as `n % 2 = 0`, the form L4's `ZMod 2` argument reads. -/
theorem noiseZero_parity (v : Word) (h : NoiseZero v) : v.card % 2 = 0 :=
  Nat.even_iff.1 (noiseZero_even v h)

/-- The eight row sets are exactly the even-size subsets of the four rows. -/
theorem rowSet_complete :
    ∀ s : Finset (Fin 4), s.card % 2 = 0 ↔ ∃ i : Fin 8, rowSet i = s := by
  decide

/-- Every even-size word inside a column is one of its eight patterns. -/
theorem pattern_complete {c : Fin 6} {s : Word} (hs : s ⊆ column c) (he : s.card % 2 = 0) :
    ∃ i : Fin 8, columnPattern c i = s := by
  have hcard : (rowsOf c s).card = s.card := by
    rw [← image_rowsOf hs]
    exact (Finset.card_image_of_injOn (fun r _ r' _ h => columnCells_inj c r r' h)).symm
  have hEven : (rowsOf c s).card % 2 = 0 := hcard ▸ he
  obtain ⟨i, hi⟩ := (rowSet_complete (rowsOf c s)).1 hEven
  refine ⟨i, ?_⟩
  show (rowSet i).image (columnCells c) = s
  rw [hi]
  exact image_rowsOf hs

/-- A word satisfies NOISE=0 exactly when it is assembled from the six
admissible column patterns. -/
theorem noiseZero_iff_assembled (v : Word) :
    NoiseZero v ↔ ∃ f : Fin 6 → Fin 8, assemble f = v := by
  constructor
  · intro hv
    have hpiece : ∀ c : Fin 6, ∃ i : Fin 8, columnPattern c i = v ∩ column c := fun c =>
      pattern_complete Finset.inter_subset_right (hv c)
    choose f hf using hpiece
    refine ⟨f, ?_⟩
    have hunion : assemble f = univ.biUnion (fun c => v ∩ column c) := by
      show univ.biUnion (fun c => columnPattern c (f c)) = _
      simp only [hf]
    rw [hunion, eq_biUnion_inter_columns v]
  · rintro ⟨f, rfl⟩
    exact assemble_noiseZero f

theorem assemble_injective : Function.Injective assemble := by
  intro f g hfg
  funext c
  have h1 : columnPattern c (f c) = columnPattern c (g c) := by
    rw [← assemble_inter f c, ← assemble_inter g c, hfg]
  exact columnPattern_inj c (f c) (g c) h1

/-- **The count of L2.**  The NOISE=0 set has `262144 = 8 ^ 6` elements. -/
theorem noiseZero_card : (univ.filter NoiseZero).card = 262144 := by
  have hset : (univ.filter NoiseZero : Finset Word) = univ.image assemble := by
    ext v
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image]
    exact noiseZero_iff_assembled v
  rw [hset, Finset.card_image_of_injOn (fun a _ b _ h => assemble_injective h)]
  rw [Finset.card_univ, Fintype.card_fun]
  simp only [Fintype.card_fin]
  norm_num

end GLM.GhostCensus
