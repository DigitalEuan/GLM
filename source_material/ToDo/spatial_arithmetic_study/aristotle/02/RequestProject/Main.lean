import Mathlib

/-!
# Verified arithmetic identities used by `spatial_arithmetic.py`

The Python implementation performs floating-point geometry, so its tolerance
behaviour is tested in Python.  This file kernel-checks the exact algebraic
claims on which the node-count encoding and EML definition rely.
-/

set_option autoImplicit false

namespace SpatialArithmetic

/-- Number of vertices used for a non-negative integer operand. -/
def nonnegativeNodeCount (n : ℕ) : ℕ := 2 * n + 4

/-- Removing the two four-vertex offsets from two non-negative encodings
recovers the sum of their represented values. -/
theorem nodeCount_addition_identity (a b : ℕ) :
    (nonnegativeNodeCount a + nonnegativeNodeCount b - 8) / 2 = a + b := by
  change ((2 * a + 4) + (2 * b + 4) - 8) / 2 = a + b
  omega

/-- The non-negative vertex-count encoding is injective. -/
theorem nonnegativeNodeCount_injective : Function.Injective nonnegativeNodeCount := by
  intro a b h
  simp [nonnegativeNodeCount] at h
  exact h

/-- The real-valued exp-minus-log operator. -/
noncomputable def eml (x y : ℝ) : ℝ := Real.exp x - Real.log y

/-- EML at `(x, 1)` is the ordinary real exponential. -/
theorem eml_one_right (x : ℝ) : eml x 1 = Real.exp x := by
  simp [eml]

/-- EML at `(0, y)` is `1 - log y`. -/
theorem eml_zero_left (y : ℝ) : eml 0 y = 1 - Real.log y := by
  simp [eml]

end SpatialArithmetic
