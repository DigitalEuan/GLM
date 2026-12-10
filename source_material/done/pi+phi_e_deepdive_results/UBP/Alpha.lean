import UBP.Seeds

set_option autoImplicit false

/-!
# League 1: the fine-structure constant

The study proposes

```
  baseline :  α⁻¹ = 137 + L                                    (0.0196 %)
  rank 1   :  α⁻¹ = 137 + L − 2L/(3π) − 14L²/(5w)              (4.55×10⁻⁸ %)
  rank 2   :  α⁻¹ = 137 + L − L²/(2π) − 38L²/(7w)              (1.84×10⁻⁸ %)
  rank 3   :  α⁻¹ = 137 + L + L/π − 31LY/11                    (6.43×10⁻⁸ %)
```

benchmarked against the CODATA-2022 value `α⁻¹ = 137.035999177`.

**What is proved here.**  Each formula is evaluated with rigorous enclosures and
each quoted accuracy is confirmed to the digits quoted (`alphaBaseline_relErr`,
`alphaR1_relErr`, `alphaR2_relErr`, `alphaR3_relErr`).  The two algebraic
collapses the report describes are also proved: because `w = 13L`, the "second
order" terms are in fact linear, `14L²/(5w) = 14L/65` and `38L²/(7w) = 38L/91`
(`r1_second_term_linear`, `r2_second_term_linear`).

**What is *not* established by any of this.**  Confirming a numerical claim is
not confirming its interpretation.  The rank-1/2/3 formulas were produced by a
search over rational coefficients ranked by agreement with the measured value,
so the coefficients `2/3, 14/5, 1/2, 38/7, 31/11` are *fitted parameters*, and
the "zero free parameters" description applies only to the baseline `137 + L`.
Three fitted rationals reproducing one measured number to eight digits is not
evidence of structure; see `docs/VERDICTS.md`.

**A misprint corrected.**  The League-1 report gives the "factored form" of
rank 1 as `137 + 2L[1/(3π) + 7/65]`.  That expression is *not* equal to the
rank-1 formula: it equals `137.0268915…`.  The correct factorisation carries the
leading `L` and a minus sign, `137 + L − 2L[1/(3π) + 7/65]`; both facts are
proved below (`r1_factored`, `report_factored_form_is_wrong`).
-/

namespace UBP

open Real

/-- CODATA 2022 benchmark used by the League-1 report. -/
def alphaInvTarget : ℚ := 137.035999177

/-- The zero-parameter baseline `α⁻¹ = 137 + L`. -/
noncomputable def alphaBaseline : ℝ := 137 + leak

/-- League-1 rank 1: `137 + L − 2L/(3π) − 14L²/(5w)`. -/
noncomputable def alphaR1 : ℝ := 137 + leak - leak / Real.pi * (2/3) - leak ^ 2 / wobble * (14/5)

/-- League-1 rank 2: `137 + L − L²/(2π) − 38L²/(7w)`. -/
noncomputable def alphaR2 : ℝ :=
  137 + leak - leak ^ 2 / Real.pi * (1/2) - leak ^ 2 / wobble * (38/7)

/-- League-1 rank 3: `137 + L + L/π − 31LY/11`. -/
noncomputable def alphaR3 : ℝ := 137 + leak + leak / Real.pi - leak * Yobs * (31/11)

/-! ## Enclosures -/

theorem invPi_enc : Enc (Real.pi)⁻¹ 0.31830988618379067 0.31830988618379068 :=
  (pi_enc.inv (by norm_num)).mono (by norm_num) (by norm_num)

theorem leak_div_pi_enc : Enc (leak / Real.pi) 0.02001875915835905 0.02001875915835906 :=
  ((leak_enc.div pi_enc (by norm_num) (by norm_num)).mono (by norm_num) (by norm_num))

theorem leakSq_enc : Enc (leak ^ 2) 0.0039552510524850188 0.0039552510524850209 :=
  ((leak_enc.pow (by norm_num) 2).mono (by norm_num) (by norm_num))

theorem leakSq_div_wobble_enc :
    Enc (leak ^ 2 / wobble) 0.00483775282352955 0.00483775282352956 :=
  ((leakSq_enc.div wobble_enc (by norm_num) (by norm_num)).mono (by norm_num) (by norm_num))

theorem alphaBaseline_enc : Enc alphaBaseline 137.062890786705884184 137.06289078670588420 :=
  ((Enc.of_eq (x := (137:ℝ)) (a := 137) (by norm_num)).add leak_enc).mono
    (by norm_num) (by norm_num)

theorem alphaR1_enc : Enc alphaR1 137.03599923936109536 137.03599923936109543 := by
  have h1 := (leak_div_pi_enc.mul_const (2/3) (by norm_num)).mono
    (a' := 0.013345839438906033) (b' := 0.01334583943890604) (by norm_num) (by norm_num)
  have h2 := (leakSq_div_wobble_enc.mul_const (14/5) (by norm_num)).mono
    (a' := 0.01354570790588274) (b' := 0.013545707905882768) (by norm_num) (by norm_num)
  have h := (alphaBaseline_enc.sub h1).sub h2
  refine (h.congr (y := alphaR1) ?_).mono (by norm_num) (by norm_num)
  rw [alphaR1, alphaBaseline]; push_cast; ring

theorem alphaR2_enc : Enc alphaR2 137.035999202193408 137.035999202193409 := by
  have h1 := (leakSq_enc.div pi_enc (by norm_num) (by norm_num)).mul_const (1/2) (by norm_num)
  have h1' := h1.mono (a' := 0.00062949775617241229) (b' := 0.00062949775617241264)
    (by norm_num) (by norm_num)
  have h2 := (leakSq_div_wobble_enc.mul_const (38/7) (by norm_num)).mono
    (a' := 0.026262086756303271) (b' := 0.026262086756303326) (by norm_num) (by norm_num)
  have h := (alphaBaseline_enc.sub h1').sub h2
  refine (h.congr (y := alphaR2) ?_).mono (by norm_num) (by norm_num)
  rw [alphaR2, alphaBaseline]; push_cast; ring

theorem alphaR3_enc : Enc alphaR3 137.03599908884282184 137.03599908884282189 := by
  have h2 := ((leak_enc.mul Y_enc (by norm_num) (by norm_num)).mul_const (31/11)
    (by norm_num)).mono (a' := 0.046910457021421374) (b' := 0.046910457021421388)
    (by norm_num) (by norm_num)
  have h := (alphaBaseline_enc.add leak_div_pi_enc).sub h2
  refine (h.congr (y := alphaR3) ?_).mono (by norm_num) (by norm_num)
  rw [alphaR3, alphaBaseline]; push_cast; ring

/-! ## The quoted accuracies -/

/-- The baseline overshoots by `0.019623755…%`, i.e. the quoted `0.0196 %`. -/
theorem alphaBaseline_relErr :
    Enc (relErr alphaBaseline alphaInvTarget) 0.00019623755 0.00019623756 :=
  (relErr_of_ge alphaBaseline_enc (by norm_num [alphaInvTarget])
    (by norm_num [alphaInvTarget])).mono (by norm_num [alphaInvTarget])
    (by norm_num [alphaInvTarget])

/-- Rank 1 agrees to `4.5507×10⁻¹⁰` relative, i.e. the quoted `4.55×10⁻⁸ %`. -/
theorem alphaR1_relErr :
    Enc (relErr alphaR1 alphaInvTarget) 0.00000000045507089 0.00000000045507091 :=
  (relErr_of_ge alphaR1_enc (by norm_num [alphaInvTarget])
    (by norm_num [alphaInvTarget])).mono (by norm_num [alphaInvTarget])
    (by norm_num [alphaInvTarget])

/-- Rank 2 agrees to `1.8384×10⁻¹⁰` relative, i.e. the quoted `1.84×10⁻⁸ %`. -/
theorem alphaR2_relErr :
    Enc (relErr alphaR2 alphaInvTarget) 0.00000000018384518 0.00000000018384519 :=
  (relErr_of_ge alphaR2_enc (by norm_num [alphaInvTarget])
    (by norm_num [alphaInvTarget])).mono (by norm_num [alphaInvTarget])
    (by norm_num [alphaInvTarget])

/-- Rank 3 undershoots by `6.4331×10⁻¹⁰` relative, i.e. the quoted `6.43×10⁻⁸ %`. -/
theorem alphaR3_relErr :
    Enc (relErr alphaR3 alphaInvTarget) 0.00000000064331400 0.00000000064331402 :=
  (relErr_of_le alphaR3_enc (by norm_num [alphaInvTarget])
    (by norm_num [alphaInvTarget])).mono (by norm_num [alphaInvTarget])
    (by norm_num [alphaInvTarget])

/-! ## The algebraic collapses

Since `w = 13L`, every "`L²/w`" term is really a multiple of `L`: the rank-1 and
rank-2 formulas are linear in `L`, not quadratic.  This removes the "second
order / two-loop" reading of those terms. -/

theorem r1_second_term_linear : leak ^ 2 / wobble * (14/5) = leak * (14/65) := by
  have hw : wobble = 13 * leak := leak_thirteen.symm
  have hL : leak ≠ 0 := ne_of_gt leak_pos
  rw [hw]; field_simp; ring

theorem r2_second_term_linear : leak ^ 2 / wobble * (38/7) = leak * (38/91) := by
  have hw : wobble = 13 * leak := leak_thirteen.symm
  have hL : leak ≠ 0 := ne_of_gt leak_pos
  rw [hw]; field_simp; ring

/-- The correct factorisation of the rank-1 formula. -/
theorem r1_factored : alphaR1 = 137 + leak - 2 * leak * ((3 * Real.pi)⁻¹ + 7/65) := by
  have hpi : Real.pi ≠ 0 := ne_of_gt Real.pi_pos
  rw [alphaR1, r1_second_term_linear]
  field_simp
  ring

/-- **The report's printed "factored form" is not the rank-1 formula.**  The
expression `137 + 2L[1/(3π) + 7/65]` equals `137.02689…`, which differs from
`α⁻¹` in the third decimal; the leading `L` and the minus sign were dropped. -/
theorem report_factored_form_is_wrong :
    137 + 2 * leak * ((3 * Real.pi)⁻¹ + 7/65) < 137027/1000 ∧ (137035:ℝ)/1000 < alphaR1 := by
  constructor
  · have hinv : Enc (3 * Real.pi)⁻¹ 0.10610329539459689 0.10610329539459690 := by
      have h3 : Enc (3 * Real.pi) 9.424777960769379714 9.424777960769379717 :=
        ((Enc.of_eq (x := (3:ℝ)) (a := 3) (by norm_num)).mul pi_enc
          (by norm_num) (by norm_num)).mono (by norm_num) (by norm_num)
      exact (h3.inv (by norm_num)).mono (by norm_num) (by norm_num)
    have hsum := hinv.add (Enc.of_eq (x := ((7:ℝ)/65)) (a := 7/65) (by norm_num))
    have h2L := (leak_enc.mul_const 2 (by norm_num))
    have hmul := (h2L.mul hsum (by norm_num) (by norm_num))
    have h := ((Enc.of_eq (x := (137:ℝ)) (a := 137) (by norm_num)).add hmul)
    have h' := h.congr (y := 137 + 2 * leak * ((3 * Real.pi)⁻¹ + 7/65)) (by push_cast; ring)
    have hlt := h'.lt_of_upper (c := 137027/1000) (by norm_num)
    push_cast at hlt; linarith
  · have hgt := alphaR1_enc.gt_of_lower (c := 137035/1000) (by norm_num)
    push_cast at hgt; linarith

end UBP
