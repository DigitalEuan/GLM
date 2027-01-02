module

public import RequestProject.GLM.Bounds

/-!
# The extended binary Golay code `G₂₄` as a GLM substrate

*Created 31 December 2026 (installed into the build tree from `source_material/ToDo/dimensions_aristotle/RequestProject/GLM/Golay.lean`; the supplied copy is unchanged, directive D22).*

All objects are defined over `Word n = Fin n → ZMod 2`.

* `golayRow i` (`i < 12`): the generator rows — the cyclic shifts of the quadratic-residue
  generator polynomial `g(x) = x¹¹ + x⁹ + x⁷ + x⁶ + x⁵ + x + 1` of the `[23,12,7]` Golay
  code, extended by an overall parity bit in coordinate `23` (the same construction as
  `golay_leech_certify.py` / `golay_benchmark.py` in the source material).
* `golayEncode` : the linear encoder `𝔽₂¹² → 𝔽₂²⁴`.
* `golaySyndrome` : `y ↦ (⟨golayRow i, y⟩)ᵢ`.  Since `G₂₄` is self-dual its generator matrix
  is also a parity-check matrix.
* `golayCode` : the code, defined as the image of the encoder.
* `golayLeader` : a coset-leader table (a minimum-weight vector for each syndrome),
  *computed* by a search over the 12,951 words of weight `≤ 4`; every property used is
  re-checked by kernel-external evaluation (`native_decide`), so the search itself need
  not be trusted.
* `golayDecode y = y + golayLeader (golaySyndrome y)` : the syndrome (nearest-codeword)
  decoder.  On a six-way-ambiguous coset it returns one fixed member of the sextet.
-/

@[expose] public section

open Finset

namespace GLM

/-- The QR generator polynomial of the `[23,12,7]` Golay code, as a bit mask. -/
def golayGenPoly : ℕ := 2^11 + 2^9 + 2^7 + 2^6 + 2^5 + 2^1 + 2^0

/-- Generator row `i` of `G₂₄` as a 24-bit mask: `g(x)·xⁱ` plus the parity bit. -/
def golayRowMask (i : ℕ) : ℕ := golayGenPoly * 2 ^ i + 2 ^ 23

/-- The word whose support is the set bits of the mask `m`. -/
def toWord {n : ℕ} (m : ℕ) : Word n := fun j => if m.testBit j then 1 else 0

/-- Generator row `i` of `G₂₄`. -/
def golayRow (i : Fin 12) : Word 24 := toWord (golayRowMask i)

/-- The linear encoder `𝔽₂¹² → 𝔽₂²⁴`. -/
def golayEncode (m : Word 12) : Word 24 := ∑ i, m i • golayRow i

/-- The extended binary Golay code `G₂₄ ⊆ 𝔽₂²⁴`. -/
def golayCode : Finset (Word 24) := univ.image golayEncode

/-- Standard inner product on `𝔽₂ⁿ`. -/
def dot {n : ℕ} (x y : Word n) : ZMod 2 := ∑ j, x j * y j

/-- Syndrome of a received word. -/
def golaySyndrome (y : Word 24) : Word 12 := fun i => dot (golayRow i) y

/-- Mask-level syndrome index (used only to *build* the leader table). -/
def maskSyndromeIdx (v : ℕ) : ℕ :=
  (List.range 12).foldl (fun acc i =>
    if (List.range 24).foldl (fun par j =>
        if (v.testBit j && (golayRowMask i).testBit j) then !par else par) false
    then acc + 2 ^ i else acc) 0

/-- All 24-bit masks of weight `≤ 4`, in order of increasing weight. -/
def lowWeightMasks : List ℕ :=
  [0] ++ (List.range 24).map (fun a => 2^a)
    ++ ((List.range 24).flatMap fun a => (List.range a).map fun b => 2^a + 2^b)
    ++ ((List.range 24).flatMap fun a => (List.range a).flatMap fun b =>
          (List.range b).map fun c => 2^a + 2^b + 2^c)
    ++ ((List.range 24).flatMap fun a => (List.range a).flatMap fun b =>
          (List.range b).flatMap fun c => (List.range c).map fun d => 2^a + 2^b + 2^c + 2^d)

/-- Coset-leader table indexed by syndrome index (first minimum-weight hit wins). -/
def leaderTable : Array ℕ :=
  (lowWeightMasks.foldl (fun (acc : Array ℕ × Array Bool) v =>
      let s := maskSyndromeIdx v
      if acc.2[s]! then acc else (acc.1.set! s v, acc.2.set! s true))
    (Array.replicate 4096 0, Array.replicate 4096 false)).1

/-- Index of a syndrome. -/
def synIdx (s : Word 12) : ℕ := ∑ i, (s i).val * 2 ^ (i : ℕ)

/-- Coset leader for each syndrome. -/
def golayLeader (s : Word 12) : Word 24 := toWord (leaderTable[synIdx s]!)

/-- The syndrome decoder for `G₂₄`. -/
def golayDecode (y : Word 24) : Word 24 := y + golayLeader (golaySyndrome y)

/-! ### Machine-checked finite facts -/

/-- The generator rows are pairwise orthogonal (self-orthogonality of `G₂₄`). -/
theorem golayRow_dot_golayRow : ∀ i j : Fin 12, dot (golayRow i) (golayRow j) = 0 := by
  native_decide

/-- The leader table really is a section of the syndrome map. -/
theorem golaySyndrome_golayLeader : ∀ s : Word 12, golaySyndrome (golayLeader s) = s := by
  native_decide

/-- All coset leaders have weight at most `4` (covering radius `4`). -/
theorem golayLeader_wt_le : ∀ s : Word 12, hammingNorm (golayLeader s) ≤ 4 := by
  native_decide

/-- Coset-leader weight distribution of `G₂₄`: `1, 24, 276, 2024, 1771`. -/
theorem golayLeader_wt_count :
    (univ.filter (fun s : Word 12 => hammingNorm (golayLeader s) = 0)).card = 1 ∧
    (univ.filter (fun s : Word 12 => hammingNorm (golayLeader s) = 1)).card = 24 ∧
    (univ.filter (fun s : Word 12 => hammingNorm (golayLeader s) = 2)).card = 276 ∧
    (univ.filter (fun s : Word 12 => hammingNorm (golayLeader s) = 3)).card = 2024 ∧
    (univ.filter (fun s : Word 12 => hammingNorm (golayLeader s) = 4)).card = 1771 := by
  native_decide

/-- The encoder has trivial kernel. -/
theorem golayEncode_eq_zero : ∀ m : Word 12, golayEncode m = 0 → m = 0 := by
  native_decide

theorem mem_golayCode {c : Word 24} : c ∈ golayCode ↔ ∃ m, golayEncode m = c := by
  simp [golayCode]

/- Prevent the large computed objects from being unfolded by unification. -/
attribute [irreducible] golayCode leaderTable golayLeader

theorem golayLeader_zero : golayLeader 0 = 0 := by native_decide

/-- Every nonzero message encodes to a word of weight at least `8`. -/
theorem golayEncode_wt_ge : ∀ m : Word 12, m ≠ 0 → 8 ≤ hammingNorm (golayEncode m) := by
  native_decide

/-- Weight distribution of the encoded messages. -/
theorem golayEncode_wt_count :
    (univ.filter (fun m : Word 12 => hammingNorm (golayEncode m) = 0)).card = 1 ∧
    (univ.filter (fun m : Word 12 => hammingNorm (golayEncode m) = 8)).card = 759 ∧
    (univ.filter (fun m : Word 12 => hammingNorm (golayEncode m) = 12)).card = 2576 ∧
    (univ.filter (fun m : Word 12 => hammingNorm (golayEncode m) = 16)).card = 759 ∧
    (univ.filter (fun m : Word 12 => hammingNorm (golayEncode m) = 24)).card = 1 := by
  native_decide

end GLM
