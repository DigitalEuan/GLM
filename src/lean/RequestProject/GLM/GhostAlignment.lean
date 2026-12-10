/-
# Which codewords NOISE=0 aligns, on the tree's MOG and on the item's identity

*Created 9 December 2026* (the `catenary_hodge_package` round, mark L3 of
`studies/CATENARY_HODGE_PACKAGE_STUDY.md` §5, as §9 corrected it).

§5's L3 was pre-registered with 4,096 aligned codewords and 258,048 ghosts.
The census of §9 did not reproduce it: it read 2,048 codewords and 260,096
ghosts on the tree's MOG alignment.  So this file proves the counts the census
read, not the pre-registered ones, which are false for this code:

* `codeMasks_nodup` -- the twelve generator rows of `Golay/Code.lean` span
  4,096 distinct codewords;
* `codeMasks_are_codewords` -- every one of them satisfies `IsCodeword`, so the
  mask representation is the code of `Golay/Code.lean` and not another one;
* `no_weight_four` -- the code has no word of weight 4, which is why 4,096
  codewords cannot align: each column parity is a linear functional, and no
  weight-4 word means none of them vanishes on the whole code;
* `tree_aligned` -- 2,048 codewords satisfy NOISE=0 on the tree's alignment;
* `identity_aligned` -- 128 on the item's identity labelling;
* `tree_ghost_count`, `identity_ghost_count` -- 260,096 and 262,016 ghosts, out
  of the 262,144 of `noiseZero_card`.

The code is carried as 24-bit masks over `ℕ`, so that a codeword's column
parities are six reads of four bits rather than a search over the cube.  Every
mask fact here is decided by evaluation of `Nat` arithmetic; the only link
assumed is the table `Brows` that `Bmat` also reads, and the span's agreement
with `IsCodeword` is checked rather than assumed.
-/
import RequestProject.GLM.GhostCensusCount

namespace GLM.GhostCensus

open Finset
open GLM.Golay24

/-- Row `i` of the systematic generator `G = [I₁₂ | B]` of `Golay/Code.lean`, as
a 24-bit mask: bit `i` for the identity block and bit `12 + j` where the table
`Brows` (the table `Bmat` reads) has a `1` at `(i, j)`. -/
def rowMask (i : ℕ) : ℕ :=
  2 ^ i + ∑ j : Fin 12, if (Brows.getD i []).getD (j : ℕ) 0 = 1 then 2 ^ (12 + (j : ℕ)) else 0

/-- The span of the twelve generator rows: the 4,096 codewords, as masks. -/
def codeMasks : List ℕ :=
  (List.finRange 4096).map fun x =>
    (List.finRange 12).foldl (fun acc i => if x.testBit i then acc ^^^ rowMask i else acc) 0

/-- The weight of a 24-bit mask. -/
def maskWeight (m : ℕ) : ℕ :=
  ((univ : Finset (Fin 24)).filter fun k => m.testBit k.val = true).card

/-- The weight of one column of a mask under a labelling. -/
def columnWeightMask (lab : Fin 6 → Fin 4 → ℕ) (c : Fin 6) (m : ℕ) : ℕ :=
  ((univ : Finset (Fin 4)).filter fun r => m.testBit (lab c r) = true).card

/-- NOISE=0 on masks: every column of the labelling has even weight. -/
def columnsEven (lab : Fin 6 → Fin 4 → ℕ) (m : ℕ) : Bool :=
  decide (∀ c : Fin 6, columnWeightMask lab c m % 2 = 0)

/-- The tree's MOG alignment, in masks: the columns of `columnCells`. -/
def treeColumns : Fin 6 → Fin 4 → ℕ := fun c r => (columnCells c r : ℕ)

/-- The item's identity labelling: column `c` holds `c, 6 + c, …, 18 + c`. -/
def identityColumns : Fin 6 → Fin 4 → ℕ := fun c r => 6 * (r : ℕ) + (c : ℕ)

/-- The codewords that satisfy NOISE=0 under a labelling. -/
def alignedCodewords (lab : Fin 6 → Fin 4 → ℕ) : ℕ :=
  (codeMasks.filter fun m => columnsEven lab m).length

/-- The word a mask names. -/
def wordOfMask (m : ℕ) : Word := univ.filter fun k => m.testBit k.val = true

theorem codeMasks_nodup : codeMasks.eraseDups.length = 4096 := by
  native_decide

/-- The mask span is the code of `Golay/Code.lean`, checked word by word. -/
theorem codeMasks_are_codewords :
    codeMasks.all (fun m => decide (IsCodeword (wordOfMask m))) = true := by
  native_decide

/-- The code has no word of weight 4. -/
theorem no_weight_four : (codeMasks.filter fun m => maskWeight m == 4).length = 0 := by
  native_decide

/-- Both labellings put four different coordinates in each column, so a column
weight counts four bits and not a repeated one. -/
theorem treeColumns_ok : ∀ c : Fin 6, (univ.image (treeColumns c)).card = 4 := by
  decide

theorem identityColumns_ok : ∀ c : Fin 6, (univ.image (identityColumns c)).card = 4 := by
  decide

/-- 2,048 codewords satisfy NOISE=0 on the tree's own MOG alignment. -/
theorem tree_aligned : alignedCodewords treeColumns = 2048 := by
  native_decide

/-- 128 codewords satisfy NOISE=0 on the item's identity labelling. -/
theorem identity_aligned : alignedCodewords identityColumns = 128 := by
  native_decide

/-- The ghosts on the tree's alignment: the `noiseZero_card` count less the
2,048 aligned codewords. -/
theorem tree_ghost_count : (262144 : ℕ) - alignedCodewords treeColumns = 260096 := by
  rw [tree_aligned]
  norm_num

/-- The ghosts on the item's identity labelling: 262,016, the item's own
figure. -/
theorem identity_ghost_count : (262144 : ℕ) - alignedCodewords identityColumns = 262016 := by
  rw [identity_aligned]
  norm_num

end GLM.GhostCensus
