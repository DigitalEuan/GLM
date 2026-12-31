import Mathlib

/-!
# Attention simulator: finite head counts, feasibility and the coverage boundary

*Created 31 December 2026 (Phase 544: the Lean obligations of the supplied
item `attention`, recorded in `source_material/INTAKE.yaml` and
`studies/ATTENTION_SIMULATOR_STUDY.md`).*

The Python port in `glm_universal/sandbox/attention_simulator.py` measures
three finite groups of facts about the paper's construction. This file proves
the counts and inequalities behind them.

* **Head counts.** A transposition uses one attention head, a softmax on `r`
  rows uses `r` heads, a matrix product of an `r x k` by `k x c` matrix uses
  `r + c + r * c` heads, and the `3 x 3` inverse uses six heads (`4 + 1 + 1`).
  The report's concrete values are `transpose_heads = 1`,
  `softmax_heads = 3`, `matmul_heads = 19` for `3 x 4` by `4 x 4`,
  `matmul_heads_2x12_12x2 = 8`, and `inverse_heads = 6`.
* **Feasibility of `Y2 = X A X^T`.** For `n` rows and representation width
  `d`, Lemma 5's literal condition for the product `(n x d) * (d x n)` is
  `n * n <= d * (n + n)`, which for `n > 0` is exactly `n <= 2 * d`. At
  `d = 24` this allows `n <= 48`; the paper's Theorem 6 states the stronger
  sufficient bound `n <= min(d, dv) = 24`.
* **Coverage boundary at `d = 3`.** The same condition gives `n <= 6`; `n = 6`
  passes and `n = 7` is refused.
-/

namespace GLM.Attention

/-- Attention heads used by the transposition construction. -/
def transposeHeads : ℕ := 1

/-- Attention heads used by the row-wise softmax construction on `rows` rows. -/
def softmaxHeads (rows : ℕ) : ℕ := rows

/-- Attention heads used by the matrix-product construction for an `r x k`
matrix times a `k x c` matrix: `r + c` positional draws plus `r * c`
output contractions. -/
def matmulHeads (r c : ℕ) : ℕ := r + c + r * c

/-- Attention heads used by the `3 x 3` inverse construction: four minor
gathers, one determinant span and one final transpose. -/
def inverse3Heads : ℕ := 4 + 1 + 1

/-- A transposition uses one head, at every carrier width. -/
theorem transpose_heads : transposeHeads = 1 := rfl

/-- A softmax on three rows uses three heads. -/
theorem softmax_heads_three : softmaxHeads 3 = 3 := rfl

/-- The `3 x 4` by `4 x 4` product uses `3 + 4 + 3 * 4 = 19` heads. -/
theorem matmul_heads_3_4 : matmulHeads 3 4 = 19 := by
  norm_num [matmulHeads]

/-- The `2 x 12` by `12 x 2` product uses `2 + 2 + 2 * 2 = 8` heads. -/
theorem matmul_heads_2_2 : matmulHeads 2 2 = 8 := by
  norm_num [matmulHeads]

/-- The `3 x 3` inverse uses six heads: four minor gathers, one determinant
head and one final transpose head. -/
theorem inverse_heads : inverse3Heads = 6 := by
  norm_num [inverse3Heads]

/-- The report's five concrete head counts, together. -/
theorem construction_head_counts :
    transposeHeads = 1 ∧ softmaxHeads 3 = 3 ∧
      matmulHeads 3 4 = 19 ∧ matmulHeads 2 2 = 8 ∧ inverse3Heads = 6 :=
  ⟨transpose_heads, softmax_heads_three, matmul_heads_3_4,
    matmul_heads_2_2, inverse_heads⟩

/-- Lemma 5's literal feasibility condition for an `r x k` by `k x c`
matrix product: the padded input length `k * (r + c)` must cover the
`r * c` output positions. -/
def matmulFeasible (r k c : ℕ) : Prop :=
  r * c ≤ k * (r + c)

/-- The `Y2 = X A X^T` stage is the product of an `n x d` matrix and a
`d x n` matrix, so its feasibility condition has `r = n`, `k = d`, `c = n`. -/
def y2Feasible (n d : ℕ) : Prop :=
  matmulFeasible n d n

/-- For `n > 0`, the `Y2` stage is feasible exactly when `n <= 2 * d`. -/
theorem y2_feasible_iff (n d : ℕ) (hn : 0 < n) :
    y2Feasible n d ↔ n ≤ 2 * d := by
  unfold y2Feasible matmulFeasible
  have h : d * (n + n) = n * (2 * d) := by ring
  rw [h]
  constructor
  · intro hle
    exact Nat.le_of_mul_le_mul_left hle hn
  · intro hle
    exact Nat.mul_le_mul (le_refl n) hle

/-- At `d = 24`, the literal maximum is `n <= 48`. -/
theorem y2_cap_d24 (n : ℕ) (hn : 0 < n) :
    y2Feasible n 24 ↔ n ≤ 48 := by
  rw [y2_feasible_iff n 24 hn]
  have h : (2 : ℕ) * 24 = 48 := by norm_num
  rw [h]

/-- `n = 48` passes the literal `Y2` condition at `d = 24`. -/
theorem coverage_d24_passed : y2Feasible 48 24 :=
  (y2_cap_d24 48 (by norm_num)).2 (by norm_num)

/-- `n = 49` is refused by the literal `Y2` condition at `d = 24`. -/
theorem coverage_d24_refused : ¬ y2Feasible 49 24 := by
  rw [y2_cap_d24 49 (by norm_num)]
  norm_num

/-- At `d = 3`, the `Y2` stage is feasible exactly when `n <= 6`. -/
theorem coverage_d3_iff (n : ℕ) (hn : 0 < n) :
    y2Feasible n 3 ↔ n ≤ 6 := by
  rw [y2_feasible_iff n 3 hn]
  have h : (2 : ℕ) * 3 = 6 := by norm_num
  rw [h]

/-- The coverage boundary at `d = 3`: `n = 6` passes. -/
theorem coverage_d3_passed : y2Feasible 6 3 :=
  (coverage_d3_iff 6 (by norm_num)).2 (by norm_num)

/-- The coverage boundary at `d = 3`: `n = 7` is refused. -/
theorem coverage_d3_refused : ¬ y2Feasible 7 3 := by
  rw [coverage_d3_iff 7 (by norm_num)]
  norm_num

end GLM.Attention
