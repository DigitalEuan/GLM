import UBP.Alpha
import UBP.Masses

set_option autoImplicit false

/-!
# The League-1 "open questions" report

The follow-up report `archive/docs/league1_open_questions_report.md` answers four
questions about the `α⁻¹` refinements.  Its answers rest on numerical claims and
on searches; this file settles the numerical claims and says precisely which
parts are searches and therefore outside what a proof can confirm.

**Q1 — can the residual be closed by a third term?**  The report's arithmetic is
verified: the rank-2 formula overshoots by `2.5193×10⁻⁸`, and dividing by `L³`
gives the "implied `c₃`" `1.01280×10⁻⁴` (`rank2_residual_enc`, `rank2_c3_enc`).
The *answer* — "no third term improves this" — comes from an exhaustive search
over 51 unlisted substrate primitives and 120 weight ratios.  A search over an
enumerated list is not a mathematical statement about all possible correction
terms, and nothing here confirms or refutes it.

**Q2 — do the same corrections apply to the muon?**  The report says the alpha
correction factor "applied multiplicatively to the muon gives 22.9 % error".
That figure is not reproducible: the two muon analogues actually computed by the
report's own script are `(169/w)[1 − 2L/(3π)]` and `(169/w)[1 − L²/(2π)]`, whose
errors are `1.36357 %` and `0.0923070 %` (`muonAnalog1_relErr`,
`muonAnalog2_relErr`).  Both are *worse* than the uncorrected `169/w`
(`0.0293757 %`), which does support the report's qualitative conclusion that the
alpha correction structure does not port to the muon
(`alpha_correction_does_not_port`) — but by a factor of 46 and 3, not 780.

**Q3 — is there a generating function?**  The three candidate forms in the
report are written in terms of coefficients `a₁, a₂` that the report does not
define, so its three error figures cannot be reproduced from the document.  No
claim of Q3 is formalised here.

**Q4 — is `31/11` an approximation of `e`?**  The report's answer (no) is
confirmed and strengthened:

* `31/11 = 2 + 9/11` exactly, with `31 = 2⁵ − 1` a Mersenne prime
  (`UBP/Structural.lean`);
* substituting `e` for `31/11` makes the deviation from the measured `α⁻¹`
  larger by a factor above `18861` (`e_substitution_much_worse`), matching the
  report's "18,861× worse";
* substituting the closest substrate expression `w + 2` makes it worse by a
  factor between `112` and `113` (`wobblePlusTwo_substitution_worse`), matching
  the report's "112.6× worse";
* `9/11 − w = 6.01591×10⁻⁴` (`nine_elevenths_sub_wobble_enc`);
* **`31/11` is optimal, and for a far wider range than the report checked.**
  The report verifies by brute force that `31/11` minimises the deviation among
  rationals of denominator `≤ 200`.  Here it is *proved* that no rational with
  denominator `≤ 8000` does better (`alphaR3_coefficient_optimal`).  The reason
  is structural, not computational: the rank-3 formula is affine in the
  coefficient, so the deviation is `L·Y·|c − c*|` for a fixed real `c*`, and
  `|31/11 − c*| = 5.2961×10⁻⁶` is smaller than half the spacing `1/(11q)` of
  the rationals with denominator `q ≤ 8000`.

**What none of this shows.**  That `31/11` means anything.  A one-parameter
family fitted to one measured number has an optimal parameter by construction;
that the optimum happens to have a small denominator is the only content of
Q4's answer, and small-denominator optima are common.
-/

namespace UBP

open Real

/-! ## The rank-3 formula as a function of its coefficient -/

/-- The rank-3 formula with the coefficient `31/11` replaced by an arbitrary
`c`: `137 + L + L/π − L·Y·c`. -/
noncomputable def alphaR3c (c : ℝ) : ℝ := 137 + leak + leak / Real.pi - leak * Yobs * c

theorem alphaR3_eq_alphaR3c : alphaR3 = alphaR3c (31/11) := rfl

/-- `L·Y`, the sensitivity of the rank-3 formula to its coefficient. -/
theorem leak_mul_Y_enc : Enc (leak * Yobs) 0.016645646039859197 0.016645646039859202 :=
  (leak_enc.mul Y_enc (by norm_num) (by norm_num)).mono (by norm_num) (by norm_num)

theorem leak_mul_Y_pos : 0 < leak * Yobs := leak_mul_Y_enc.pos (by norm_num)

/-- The constant part `137 + L + L/π` of the rank-3 family. -/
theorem alphaR3_head_enc :
    Enc (137 + leak + leak / Real.pi) 137.082909545864243234 137.08290954586424326 :=
  (((Enc.of_eq (x := (137:ℝ)) (a := 137) (by norm_num)).add leak_enc).add
    leak_div_pi_enc).mono (by norm_num) (by norm_num)

theorem alphaR3c_enc {c : ℝ} {a b : ℚ} (hc : Enc c a b) (ha : 0 ≤ a) :
    Enc (alphaR3c c) (137.082909545864243234 - 0.016645646039859202 * b)
      (137.08290954586424326 - 0.016645646039859197 * a) := by
  have hmul := leak_mul_Y_enc.mul hc (by norm_num) ha
  have h := alphaR3_head_enc.sub hmul
  exact h.congr (y := alphaR3c c) rfl

/-! ## Q1: the rank-2 residual and the implied `c₃` -/

/-- The rank-2 formula overshoots the measured value by `2.5193408…×10⁻⁸`. -/
theorem rank2_residual_enc :
    Enc (alphaR2 - (alphaInvTarget:ℝ)) 0.000000025193408 0.000000025193409 := by
  have h := alphaR2_enc.sub (Enc.of_eq (x := ((alphaInvTarget:ℚ):ℝ))
    (a := alphaInvTarget) rfl)
  exact h.mono (by norm_num [alphaInvTarget]) (by norm_num [alphaInvTarget])

theorem leak_cubed_enc : Enc (leak ^ 3) 0.00024874885031005924 0.00024874885031005944 :=
  (leak_enc.pow (by norm_num) 3).mono (by norm_num) (by norm_num)

/-- The report's "implied `c₃ ≈ 0.000101`": the rank-2 residual divided by `L³`
is `1.0128050…×10⁻⁴`. -/
theorem rank2_c3_enc :
    Enc ((alphaR2 - (alphaInvTarget:ℝ)) / leak ^ 3) 0.00010128050026 0.00010128050429 :=
  (rank2_residual_enc.div leak_cubed_enc (by norm_num) (by norm_num)).mono
    (by norm_num) (by norm_num)

/-! ## Q2: the alpha correction structure does not port to the muon -/

/-- `(169/w)·[1 − 2L/(3π)]`, the first muon analogue of the report's script. -/
noncomputable def muonAnalog1 : ℝ := muonPred * (1 - leak / Real.pi * (2/3))

/-- `(169/w)·[1 − L²/(2π)]`, the second muon analogue. -/
noncomputable def muonAnalog2 : ℝ := muonPred * (1 - leak ^ 2 / Real.pi * (1/2))

theorem muonAnalog1_enc : Enc muonAnalog1 203.9488573625069 203.94885736250696 := by
  have hq := (leak_div_pi_enc.mul_const (2/3) (by norm_num)).mono
    (a' := 0.013345839438906033) (b' := 0.01334583943890604) (by norm_num) (by norm_num)
  have hfac := (Enc.of_eq (x := (1:ℝ)) (a := 1) (by norm_num)).sub hq
  have h := muonPred_enc.mul hfac (by norm_num) (by norm_num)
  refine (h.congr (y := muonAnalog1) ?_).mono (by norm_num) (by norm_num)
  rw [muonAnalog1]; push_cast; ring

theorem muonAnalog2_enc : Enc muonAnalog2 206.57742110823709 206.57742110823714 := by
  have hq := ((leakSq_enc.div pi_enc (by norm_num) (by norm_num)).mul_const (1/2)
    (by norm_num)).mono (a' := 0.00062949775617241229) (b' := 0.00062949775617241264)
    (by norm_num) (by norm_num)
  have hfac := (Enc.of_eq (x := (1:ℝ)) (a := 1) (by norm_num)).sub hq
  have h := muonPred_enc.mul hfac (by norm_num) (by norm_num)
  refine (h.congr (y := muonAnalog2) ?_).mono (by norm_num) (by norm_num)
  rw [muonAnalog2]; push_cast; ring

/-- The first analogue is off by `1.36357 %`. -/
theorem muonAnalog1_relErr :
    Enc (relErr muonAnalog1 muonRatioTarget) 0.013635676133 0.013635676134 :=
  (relErr_of_le muonAnalog1_enc (by norm_num [muonRatioTarget])
    (by norm_num [muonRatioTarget])).mono (by norm_num [muonRatioTarget])
    (by norm_num [muonRatioTarget])

/-- The second analogue is off by `0.0923070 %`. -/
theorem muonAnalog2_relErr :
    Enc (relErr muonAnalog2 muonRatioTarget) 0.00092306996639 0.00092306996640 :=
  (relErr_of_le muonAnalog2_enc (by norm_num [muonRatioTarget])
    (by norm_num [muonRatioTarget])).mono (by norm_num [muonRatioTarget])
    (by norm_num [muonRatioTarget])

/-- **The alpha correction structure does not port.**  Both muon analogues of
the League-1 corrections are strictly worse than the uncorrected `169/w`. -/
theorem alpha_correction_does_not_port :
    relErr muonPred muonRatioTarget < relErr muonAnalog1 muonRatioTarget ∧
      relErr muonPred muonRatioTarget < relErr muonAnalog2 muonRatioTarget := by
  have hb := muonPred_relErr.2
  have h1 := muonAnalog1_relErr.1
  have h2 := muonAnalog2_relErr.1
  norm_num at hb h1 h2
  exact ⟨by linarith, by linarith⟩

/-! ## Q4: the coefficient `31/11` -/

theorem thirtyOne_elevenths : (31:ℝ)/11 = 2 + 9/11 := by norm_num

/-- `9/11 − w = 6.0159100532×10⁻⁴`: the coefficient's fractional part is close
to, but not equal to, the wobble. -/
theorem nine_elevenths_sub_wobble_enc :
    Enc (9/11 - wobble) 0.00060159100532368 0.00060159100532379 := by
  have h := (Enc.of_eq (x := ((9:ℝ)/11)) (a := 9/11) (by norm_num)).sub wobble_enc
  exact h.mono (by norm_num) (by norm_num)

/-- The rank-3 deviation from the measured value, `8.8157178×10⁻⁸`. -/
theorem alphaR3_abs_dev_enc :
    Enc |alphaR3 - (alphaInvTarget:ℝ)| 0.00000008815717811 0.00000008815717816 :=
  (alphaR3_enc.abs_sub_of_le alphaInvTarget (by norm_num [alphaInvTarget])).mono
    (by norm_num [alphaInvTarget]) (by norm_num [alphaInvTarget])

/-- The measured benchmark as a real numeral. -/
theorem alphaInvTarget_cast : ((alphaInvTarget : ℚ) : ℝ) = 137.035999177 := by
  norm_num [alphaInvTarget]

/-- **Substituting `e` for `31/11` is 18861 times worse.** -/
theorem e_substitution_much_worse :
    18861 * |alphaR3 - (alphaInvTarget:ℝ)| < |alphaR3c eSeed - (alphaInvTarget:ℝ)| := by
  have hR := alphaR3c_enc eSeed_enc (by norm_num)
  have hlow : (137.037661988711132 : ℝ) ≤ alphaR3c eSeed := by
    have := hR.1; norm_num at this ⊢; linarith
  have habs : (0.0016628117111 : ℝ) ≤ |alphaR3c eSeed - (alphaInvTarget:ℝ)| := by
    refine le_trans ?_ (le_abs_self _)
    rw [alphaInvTarget_cast]
    linarith
  have hup := alphaR3_abs_dev_enc.2
  norm_num at hup
  linarith

/-- **Substituting the closest substrate expression `w + 2` is between 112 and
113 times worse.** -/
theorem wobblePlusTwo_substitution_worse :
    112 * |alphaR3 - (alphaInvTarget:ℝ)| < |alphaR3c (wobble + 2) - (alphaInvTarget:ℝ)| ∧
      |alphaR3c (wobble + 2) - (alphaInvTarget:ℝ)| <
        113 * |alphaR3 - (alphaInvTarget:ℝ)| := by
  have hw2 : Enc (wobble + 2) 2.8175802271764944 2.8175802271764945 :=
    (wobble_enc.add (Enc.of_eq (x := (2:ℝ)) (a := 2) (by norm_num))).mono
      (by norm_num) (by norm_num)
  have hR := alphaR3c_enc hw2 (by norm_num)
  have hlow : (137.03600910271375 : ℝ) ≤ alphaR3c (wobble + 2) := by
    have := hR.1; norm_num at this ⊢; linarith
  have hhigh : alphaR3c (wobble + 2) ≤ (137.03600910271376 : ℝ) := by
    have := hR.2; norm_num at this ⊢; linarith
  have habs : |alphaR3c (wobble + 2) - (alphaInvTarget:ℝ)| =
      alphaR3c (wobble + 2) - (alphaInvTarget:ℝ) := by
    rw [alphaInvTarget_cast]
    exact abs_of_nonneg (by linarith)
  have hlo := alphaR3_abs_dev_enc.1
  have hup := alphaR3_abs_dev_enc.2
  rw [alphaInvTarget_cast] at hlo hup habs ⊢
  norm_num at hlo hup
  rw [habs]
  constructor <;> linarith

/-! ### Optimality of the coefficient

The rank-3 formula is affine in its coefficient, so its deviation from the
measured value is `L·Y·|c − c*|` for a fixed real `c*`.  Two rationals with
denominators at most `q` are at least `1/q²` apart, and more usefully any
rational `p/q ≠ 31/11` satisfies `|p/q − 31/11| ≥ 1/(11q)`.  Since
`|31/11 − c*| = 5.2961×10⁻⁶ < 1/(22·8000)`, no competitor with denominator at
most `8000` can come closer. -/

/-- **`31/11` is the optimal coefficient among all rationals of denominator at
most 8000.**  The report checked denominators up to 200 by brute force; this is
the same statement, proved, for a range forty times wider. -/
theorem alphaR3_coefficient_optimal (p : ℤ) (q : ℕ) (hq : 0 < q) (hq8 : q ≤ 8000)
    (hne : 11 * p ≠ 31 * (q:ℤ)) :
    |alphaR3 - (alphaInvTarget:ℝ)| < |alphaR3c ((p:ℝ)/(q:ℝ)) - (alphaInvTarget:ℝ)| := by
  have hqR : (0:ℝ) < (q:ℝ) := by exact_mod_cast hq
  have hq8R : (q:ℝ) ≤ 8000 := by exact_mod_cast hq8
  -- distance of the competitor to `31/11`
  have hne' : (11 * p - 31 * (q:ℤ)) ≠ 0 := by omega
  have h1 : (1:ℤ) ≤ |11 * p - 31 * (q:ℤ)| := Int.one_le_abs hne'
  have hzabs : (1:ℝ) ≤ |((11 * p - 31 * (q:ℤ) : ℤ) : ℝ)| := by
    rw [← Int.cast_abs]
    exact_mod_cast h1
  have hsplit : (p:ℝ)/(q:ℝ) - 31/11 = ((11 * p - 31 * (q:ℤ) : ℤ) : ℝ) / (11 * (q:ℝ)) := by
    field_simp
    push_cast
    ring
  have hdist : 1 / (11 * (q:ℝ)) ≤ |(p:ℝ)/(q:ℝ) - 31/11| := by
    rw [hsplit, abs_div, abs_of_pos (by positivity : (0:ℝ) < 11 * (q:ℝ))]
    gcongr
  -- the sensitivity `L·Y`
  have hLY : (0.016645646039859197 : ℝ) ≤ leak * Yobs := by
    have := leak_mul_Y_enc.1; norm_num at this ⊢; linarith
  have hgap : 2 * (0.00000008815717816 : ℝ) < leak * Yobs * (1 / (11 * (q:ℝ))) := by
    rw [mul_one_div, lt_div_iff₀ (by positivity)]
    nlinarith
  -- the deviation at `31/11`
  have hA := alphaR3_abs_dev_enc.2
  have hAR : |alphaR3 - (alphaInvTarget:ℝ)| ≤ (0.00000008815717816 : ℝ) := by
    norm_num at hA ⊢; linarith
  -- assemble
  have hkey : alphaR3c ((p:ℝ)/(q:ℝ)) - (alphaInvTarget:ℝ)
      = (alphaR3 - (alphaInvTarget:ℝ)) - leak * Yobs * ((p:ℝ)/(q:ℝ) - 31/11) := by
    rw [alphaR3c, alphaR3]; ring
  have hbig : leak * Yobs * (1 / (11 * (q:ℝ))) ≤ |leak * Yobs * ((p:ℝ)/(q:ℝ) - 31/11)| := by
    rw [abs_mul, abs_of_pos leak_mul_Y_pos]
    exact mul_le_mul_of_nonneg_left hdist (le_of_lt leak_mul_Y_pos)
  have htri : |leak * Yobs * ((p:ℝ)/(q:ℝ) - 31/11)| - |alphaR3 - (alphaInvTarget:ℝ)|
      ≤ |alphaR3c ((p:ℝ)/(q:ℝ)) - (alphaInvTarget:ℝ)| := by
    rw [hkey]
    have := abs_sub_abs_le_abs_sub (leak * Yobs * ((p:ℝ)/(q:ℝ) - 31/11))
      (alphaR3 - (alphaInvTarget:ℝ))
    calc |leak * Yobs * ((p:ℝ)/(q:ℝ) - 31/11)| - |alphaR3 - (alphaInvTarget:ℝ)|
        ≤ |leak * Yobs * ((p:ℝ)/(q:ℝ) - 31/11) - (alphaR3 - (alphaInvTarget:ℝ))| := this
      _ = |(alphaR3 - (alphaInvTarget:ℝ)) - leak * Yobs * ((p:ℝ)/(q:ℝ) - 31/11)| :=
          abs_sub_comm _ _
  linarith

end UBP
