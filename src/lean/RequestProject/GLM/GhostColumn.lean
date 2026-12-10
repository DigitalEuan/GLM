/-
# The NOISE=0 column: which weights a MOG column admits

*Created 9 December 2026* (the `catenary_hodge_package` round, mark L1 of
`studies/CATENARY_HODGE_PACKAGE_STUDY.md` §5).

The census of `substrate/ghost_census.py` reads NOISE=0 as a condition on the
six MOG columns of the tree's own alignment: a vector satisfies it when every
column has weight 0, 2 or 4.  This file fixes that frame and proves the column
half of the argument:

* `column_card` -- each frame column has four cells;
* `columnPatterns_card` -- exactly eight words sit inside a column with even
  size, so one column admits eight patterns;
* `columnPattern_sizes` -- those eight have sizes 0, 2 and 4 only, so 0, 2 and
  4 are the only weights NOISE=0 admits;
* `columnPattern_parity`, `columnPattern_even` -- each pattern has even size;
* `columnPattern_subset`, `columnPattern_inj` -- each pattern is a subset of
  its column, and the eight are distinct;
* `eight_to_the_six` -- `8 ^ 6 = 262144`, the count L2 states.

Everything specific to this frame is settled by computation over finsets of at
most eight elements; the only named facts used are `Finset.mem_image` and
`norm_num`.  Parity is stated as `n % 2 = 0` where it is computed, because that
is decidable by evaluation, and `columnPattern_even` reads it back as `Even`
through `Nat.even_iff`.

The frame is the transpose of `substrate.mog.ALIGNED_BITS`: `columnCells c r`
is the coordinate in row `c`'s column at row `r`.  `columnOf` is the inverse
reading, which L2 uses to prove the six columns are disjoint.
-/
import RequestProject.GLM.Golay.Code

namespace GLM.GhostCensus

open Finset
open GLM.Golay24

/-- The four cells of frame column `c`, in row order: the transpose of
`substrate.mog.ALIGNED_BITS`. -/
def columnCells : Fin 6 → Fin 4 → Fin 24 :=
  ![![0, 1, 3, 2],
    ![4, 17, 21, 23],
    ![6, 15, 20, 14],
    ![19, 5, 8, 12],
    ![16, 9, 10, 7],
    ![11, 13, 22, 18]]

/-- The column a coordinate belongs to: the inverse of `columnCells`. -/
def columnOf : Fin 24 → Fin 6 :=
  ![0, 0, 0, 0, 1, 3, 2, 4, 3, 4, 4, 5, 3, 5, 2, 2, 4, 1, 5, 3, 2, 1, 5, 1]

/-- The four coordinates of frame column `c`, as a word. -/
def column (c : Fin 6) : Word := univ.image (columnCells c)

/-- The eight even-size row sets of a column, as four-bit masks:
`0, 3, 5, 6, 9, 10, 12, 15`. -/
def evenMasks : Fin 8 → Fin 16 := ![0, 3, 5, 6, 9, 10, 12, 15]

/-- The rows that pattern `i` selects in a column. -/
def rowSet (i : Fin 8) : Finset (Fin 4) :=
  univ.filter fun r => (evenMasks i).val.testBit r.val = true

/-- The `i`-th admissible pattern of column `c`. -/
def columnPattern (c : Fin 6) (i : Fin 8) : Word := (rowSet i).image (columnCells c)

/-- The admissible patterns of column `c`. -/
def columnPatterns (c : Fin 6) : Finset Word := univ.image (columnPattern c)

theorem column_card : ∀ c : Fin 6, (column c).card = 4 := by
  decide

theorem columnPatterns_card : ∀ c : Fin 6, (columnPatterns c).card = 8 := by
  decide

theorem columnPattern_sizes : ∀ (c : Fin 6) (i : Fin 8),
    (columnPattern c i).card = 0 ∨ (columnPattern c i).card = 2 ∨
      (columnPattern c i).card = 4 := by
  decide

/-- The patterns have even size, stated so that it is decided by evaluation. -/
theorem columnPattern_parity : ∀ (c : Fin 6) (i : Fin 8),
    (columnPattern c i).card % 2 = 0 := by
  decide

/-- The patterns have even size. -/
theorem columnPattern_even : ∀ (c : Fin 6) (i : Fin 8), Even (columnPattern c i).card :=
  fun c i => Nat.even_iff.2 (columnPattern_parity c i)

theorem columnPattern_inj : ∀ (c : Fin 6) (i j : Fin 8),
    columnPattern c i = columnPattern c j → i = j := by
  decide

theorem columnCells_inj : ∀ (c : Fin 6) (r r' : Fin 4),
    columnCells c r = columnCells c r' → r = r' := by
  decide

/-- `columnOf` reads back the column of a cell. -/
theorem columnOf_cell : ∀ (c : Fin 6) (r : Fin 4), columnOf (columnCells c r) = c := by
  decide

/-- Two cells of different columns differ. -/
theorem columnCells_ne {c c' : Fin 6} (h : c ≠ c') :
    ∀ r r' : Fin 4, columnCells c r ≠ columnCells c' r' := by
  intro r r' he
  exact h ((columnOf_cell c r).symm.trans ((congrArg columnOf he).trans (columnOf_cell c' r')))

theorem columnPattern_subset (c : Fin 6) (i : Fin 8) : columnPattern c i ⊆ column c := by
  intro k hk
  obtain ⟨r, -, hr⟩ := Finset.mem_image.1 hk
  exact Finset.mem_image.2 ⟨r, Finset.mem_univ r, hr⟩

/-- `8 ^ 6`: the NOISE=0 count of L2, from L1's eight patterns per column. -/
theorem eight_to_the_six : 8 ^ 6 = 262144 := by
  norm_num

end GLM.GhostCensus
