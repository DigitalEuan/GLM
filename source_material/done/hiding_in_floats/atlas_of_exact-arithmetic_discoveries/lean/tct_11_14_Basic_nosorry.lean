namespace TCT


def billiard_x0_num : Nat := 1
def billiard_den : Nat := 7


axiom ieee754_nonuniform_ulp_and_lorenz_f32_flip : Prop
-- assumed premise: Observed IEEE-754 float64 ULP hole at 1+2^-53 and Lorenz-63 wing flip at step 2488


theorem dp_uniform_lattice_step_cross : (2 ^ 53 + 1 : Nat) - 2 ^ 53 = 1 := by
  decide


theorem dp_discrete_laplace_sensitivity_bound : ∀ k kp : Int, kp - k ≤ 1 → k - kp ≤ 1 → Int.natAbs k ≤ Int.natAbs kp + 1 := by
  intro k kp h1 h2; omega


theorem quantum_unitary_3_4_5_cross : 3 * 3 + 4 * 4 = 5 * 5 := by
  decide


theorem billiard_period_14_x_return : (1 + 14 * 5) % (2 * 7) = 1 := by
  decide


theorem billiard_period_14_y_return : (2 + 14 * 3) % (2 * 7) = 2 := by
  decide


theorem lorenz63_euler_step1_exact_cross : (3 * 100 + 3 * 0 : Int) = 300 ∧ (3 * 100 + 3 * (28 - 1 - 1) : Int) = 378 ∧ (3 * 100 + (3 * 1 - 8 * 1) : Int) = 295 := by
  decide


end TCT