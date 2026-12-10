/-
# WobbleBits: the bit-reversibility claims, in the tree's own terms

*Created 9 December 2026* (the `wobble` round, mark L1 to L4 of
`studies/WOBBLE_BIT_REVERSIBILITY_STUDY.md` §5).

The supplied item `source_material/ToDo/wobble` measures one narrow thing and
measures it sharply: counting in positional binary costs about two bit flips
per step where counting in the reflected Gray code costs one, and a first-order
delta-sigma accumulator's error is bounded at every step rather than merely
observed to fall.  Three of those four statements are already in the tree, at
every width, in `Reversible.lean`; this file states the item's own four claims
against them, so that the study's marks are read in one place, and adds the
cliff bound that `Reversible.lean` does not carry.

* `gray_step_one` -- consecutive Gray codes differ in exactly one bit position;
* `gray_distance_one` -- the same fact in the jump metric `d²`, `1` at every
  step of a 24-bit walk;
* `binary_cycle_total` -- over one full `w`-bit cycle positional counting flips
  `2^(w+1) − 1` bits, a mean of `2 − 2^(1−w)` per step;
* `binary_cliff_inside` -- no step inside the window flips more than `w` bits;
* `binary_cliff_end` -- the step that leaves the window flips `w + 1`;
* `delta_sigma_residue`, `delta_sigma_bound` -- the integer modulator carries
  `⌊n·p/q⌋` ones after `n` ticks and its residue is below `q` at every step.

`flipCount n` is `Reversible.lean`'s own count of the bits that change in the
step `n → n + 1`; the study writes the same sum as `Σ popcount (n ⊕ (n + 1))`.
Everything here is finite or arithmetical, and nothing is sampled: the only
closed forms used are `Nat.div_add_mod` and `Nat.mod_lt`.

The static check (`python3 -m glm_universal.lean_check`) is not a build.  The
build of `scripts/rebuild_lean.sh` on the owner's machine is what confirms
these proofs, and until it does this file is written and statically checked,
never Lean verified.
-/
import RequestProject.GLM.Reversible
import RequestProject.GLM.GrayJump

namespace GLM.WobbleBits

open Finset

/-! ## L1. One bit per step, in the Gray ordering -/

/-- **`gray_step_one`.**  Consecutive Gray codes differ at exactly one position:
for every `n` there is an `i` such that a position changes if and only if it is
`i`. -/
theorem gray_step_one (n : ℕ) :
    ∃ i, ∀ j, ((GLM.Reversible.gray n).testBit j ≠
      (GLM.Reversible.gray (n + 1)).testBit j) ↔ j = i :=
  GLM.Reversible.gray_single_bit n

/-- **`gray_distance_one`.**  The same step in the jump metric of
`GrayJump.lean`: `d²(n, n+1) = 1` across a 24-bit walk, so Gray counting is at
distance one at every step and never at a "geodesic jump". -/
theorem gray_distance_one (n : ℕ) (h : n + 1 < 2 ^ 24) :
    GLM.GrayJump.d2 n (n + 1) = 1 :=
  GLM.GrayJump.d2_succ n h

/-! ## L2. What a full cycle of positional counting costs -/

/-- **`binary_cycle_total`.**  Over the `2^w` steps of a `w`-bit counter,
positional counting flips `2^(w+1) − 1` bits.  The mean is therefore
`2 − 2^(1−w)`, and at `w = 24` it is `33,554,431 / 16,777,216`. -/
theorem binary_cycle_total (w : ℕ) :
    ∑ n ∈ Finset.range (2 ^ w), GLM.Reversible.flipCount n = 2 ^ (w + 1) - 1 :=
  GLM.Reversible.sum_flipCount w

/-- The item's own window: the full 24-bit cycle costs `2^25 − 1` bit flips. -/
theorem binary_cycle_total_24 :
    ∑ n ∈ Finset.range (2 ^ 24), GLM.Reversible.flipCount n = 2 ^ 25 - 1 :=
  binary_cycle_total 24

/-! ## L3. The cliff: `w` inside the window, `w + 1` at its end -/

/-- **`binary_cliff_inside`.**  No step that stays inside the `w`-bit window
flips more than `w` bits. -/
theorem binary_cliff_inside (w n : ℕ) (h : n + 1 < 2 ^ w) :
    GLM.Reversible.flipCount n ≤ w := by
  induction w generalizing n with
  | zero => omega
  | succ w ih =>
      rcases Nat.even_or_odd n with he | ho
      · obtain ⟨m, rfl⟩ : ∃ m, n = m + m := he
        rw [show m + m = 2 * m by ring, GLM.Reversible.flipCount_even]
        omega
      · obtain ⟨m, rfl⟩ : ∃ m, n = 2 * m + 1 := ho
        rw [GLM.Reversible.flipCount_odd]
        have hpow : (2 : ℕ) ^ (w + 1) = 2 * 2 ^ w := by ring
        have hm : m + 1 < 2 ^ w := by omega
        have := ih m hm
        omega

/-- **`binary_cliff_end`.**  The step that leaves the window flips every bit:
`w + 1`.  With `binary_cliff_inside` this is the whole cliff: the worst step
inside the cycle is `w`, and it is taken at the boundary. -/
theorem binary_cliff_end (w : ℕ) :
    GLM.Reversible.flipCount (2 ^ w - 1) = w + 1 :=
  GLM.Reversible.flipCount_allones w

/-! ## L4. The integer modulator's residue is below `q` -/

/-- How many ones the integer modulator has emitted after `n` ticks of the
target `p/q`: one per time the accumulator reaches `q`. -/
def carryCount (p q n : ℕ) : ℕ := (n * p) / q

/-- The accumulator after `n` ticks: what the emitted ones have not spent,
which is the residue of `n·p` modulo `q`. -/
def residue (p q n : ℕ) : ℕ := (n * p) % q

/-- **The accumulator is bounded.**  The residue never reaches `q`, at any step,
for any target: the repair is a homeostasis, not a drift. -/
theorem residue_lt (p q n : ℕ) (hq : 0 < q) : residue p q n < q :=
  Nat.mod_lt _ hq

/-- **`delta_sigma_residue`.**  The ones emitted carry the target exactly: after
`n` ticks, `q·carryCount + residue = n·p`. -/
theorem delta_sigma_residue (p q n : ℕ) :
    q * carryCount p q n + residue p q n = n * p := by
  unfold carryCount residue
  exact Nat.div_add_mod (n * p) q

/-- **`delta_sigma_bound`.**  The error `n·p − q·A_n` is the accumulator itself,
and it is below `q` at every step, so the relative error is below `q/(n·p)` —
the item's `O(1/N)` claim in its exact form. -/
theorem delta_sigma_bound (p q n : ℕ) (hq : 0 < q) :
    n * p - q * carryCount p q n = residue p q n ∧ residue p q n < q := by
  have h := delta_sigma_residue p q n
  constructor
  · omega
  · exact residue_lt p q n hq

end GLM.WobbleBits
