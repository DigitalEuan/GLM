namespace TCT

theorem surd_8_eq_2_sqrt_2_radicand_cross : 8 = 2 * 2 * 2 := by
  decide

theorem surd_9_16_rational_collapse_cross : 9 * 16 = (3 * 4) * (3 * 4) := by
  decide

theorem quad_field_conjugate_norm_1_plus_sqrt2 : (1 : Int) * 1 - 1 * 1 * 2 = -1 := by
  decide

theorem quad_field_inverse_product_real_part : (1 * (-1) + 1 * 1 * 2 : Int) = 1 := by
  decide

theorem quad_field_inverse_product_imag_part : (1 * 1 + 1 * (-1) : Int) = 0 := by
  decide

theorem bracket_width_monotonicity_witness : ∀ r scale : Nat, scale > 0 → (r + 1) - r = 1 := by
  intro r scale _; omega

end TCT

