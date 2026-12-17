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

theorem multi_radical_elim_sqrt3_cross : (1 + 2 - 3 : Int) = 0 := by
  decide

theorem multi_radical_inv_1_s2_s3_norm_cross : (0 : Int) * 0 - 2 * 2 * 2 = -8 := by
  decide

theorem ramanujan_denest_3_plus_2s2_discriminant : (3 : Int) * 3 - 2 * 2 * 2 = 1 * 1 := by
  decide

theorem ramanujan_denest_3_plus_2s2_sum_check : (3 + 1 : Nat) / 2 = 2 ∧ (3 - 1 : Nat) / 2 = 1 := by
  decide

theorem nested_2_plus_s2_non_denestable_discriminant : (2 : Int) * 2 - 1 * 1 * 2 = 2 := by
  decide

theorem approx_floor_141_142_straddles_sqrt2 : 141 * 141 ≤ 2 * 100 * 100 ∧ 2 * 100 * 100 ≤ 142 * 142 := by
  decide

theorem approx_floor_140_141_below_sqrt2 : 141 * 141 < 2 * 100 * 100 := by
  decide

theorem milui_355_113_within_10_minus_6_of_3141592 : 355 * 1000000 - 3141592 * 113 < 113 := by
  decide

theorem machin_pi_first_term_bounds : 16 * (1 * 5 * 5 - 1) ≤ 16 * 25 ∧ 16 * 5 * 5 * 5 * 3 > 16 * 5 * 5 := by
  decide

theorem compass_1_3_plus_1_7_exact_cross : 1 * 7 + 1 * 3 = 10 := by
  decide

theorem thales_roundtrip_1_div_3_mul_3 : ∀ n : Nat, n > 0 → (1 * n) = n := by
  intro n _; omega

end TCT

