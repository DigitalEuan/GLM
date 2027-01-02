import Mathlib

/-!
# Hidden memory: the benchmark's four finite claims

*Created 31 December 2026 (Phase 544: the Lean obligations L1-L4 of
`studies/HIDDEN_MEMORY_STUDY.md` §5, for the supplied item `hidden_memory`).*

The Python benchmark in `glm_universal/reasoning/hidden_memory.py` uses a
three-bit visible state `X : Fin 8`, a two-bit hidden state `Y : Fin 4`, and
one action bit `a : Fin 2`. Every hidden-family rule has the visible update

  `X' = (X + a + 5 * Y) mod 8`,

and the Markov control has `X' = (X + a + 1) mod 8`, with no hidden value in
it. This file states and proves the four finite facts the study declares:

* `memory_separates` (L1) -- a witness in the declared family with one `X`,
  one action and two hidden states whose next `X` differs;
* `markov_sufficient` (L2) -- in the Markov control the next `X` is fixed by
  `X` and `a` alone, so no memory can help there;
* `oracle_exact` (L3) -- every `(X, Y, a)` fixes exactly one next `X`;
* `memory_states`, `predictor_table_entries` (L4) -- a `k`-bit register has
  exactly `2^k` states and the predictor table over `(X, H, a)` has
  `8 * 2^k * 2` entries.
-/

namespace GLM.HiddenMemory

/-- Visible state: three bits, eight values. -/
abbrev Visible := Fin 8

/-- Hidden state: two bits, four values. -/
abbrev Hidden := Fin 4

/-- One action bit. -/
abbrev Action := Fin 2

/-- The visible-state update shared by every hidden-family rule:
`X' = (X + a + 5 * Y) mod 8`. -/
def hiddenXNext (x : Visible) (y : Hidden) (a : Action) : Visible :=
  ⟨(x.val + a.val + 5 * y.val) % 8, Nat.mod_lt _ (by norm_num)⟩

/-- The Markov control's visible-state update:
`X' = (X + a + 1) mod 8`, with no `Y` in it. -/
def markovXNext (x : Visible) (a : Action) : Visible :=
  ⟨(x.val + a.val + 1) % 8, Nat.mod_lt _ (by norm_num)⟩

/-- The control's full next state, including its moving hidden component. -/
def markovNext (x : Visible) (y : Hidden) (a : Action) : Visible × Hidden :=
  (markovXNext x a, ⟨(x.val + a.val) % 4, Nat.mod_lt _ (by norm_num)⟩)

/-- A `k`-bit memory register. -/
abbrev MemoryState (k : ℕ) := Fin k → Bool

/-- **L1 (`memory_separates`).** Inside the declared family, the first
witness of the benchmark is rule `[0, 0, 0, 0]`, `X = 0`, action `0`:
`Y = 0` gives next `X = 0`, while `Y = 2` gives next `X = 2`. -/
theorem memory_separates :
    ∃ (x : Visible) (y1 y2 : Hidden) (a : Action),
      y1 ≠ y2 ∧ hiddenXNext x y1 a ≠ hiddenXNext x y2 a := by
  refine ⟨0, 0, 2, 0, ?_, ?_⟩
  · decide
  · decide

/-- **L2 (`markov_sufficient`).** In the Markov control two configurations
with the same visible state and the same action have the same next visible
state, whatever their hidden states are. -/
theorem markov_sufficient (x : Visible) (y1 y2 : Hidden) (a : Action) :
    (markovNext x y1 a).1 = (markovNext x y2 a).1 := by
  rfl

/-- **L3 (`oracle_exact`).** In the declared family every `(X, Y, a)` has
exactly one next visible state, so an oracle given `(X, Y, a)` has no tie. -/
theorem oracle_exact (x : Visible) (y : Hidden) (a : Action) :
    ∃! x' : Visible, x' = hiddenXNext x y a := by
  refine ⟨hiddenXNext x y a, rfl, ?_⟩
  intro x' hx'
  exact hx'.symm

/-- **L4 (`memory_states`).** A `k`-bit register has exactly `2^k` states. -/
theorem memory_states (k : ℕ) :
    Fintype.card (MemoryState k) = 2 ^ k := by
  simp [MemoryState]

/-- **L4 (`predictor_table_entries`).** The predictor's table over
`(X, H, a)` has `8 * 2^k * 2` entries. -/
theorem predictor_table_entries (k : ℕ) :
    Fintype.card (Visible × MemoryState k × Action) = 8 * 2 ^ k * 2 := by
  simp [Visible, Action, MemoryState, Fintype.card_prod, Fintype.card_fun,
    Nat.mul_assoc]

end GLM.HiddenMemory
