import UBP.Alpha
import UBP.Masses

set_option autoImplicit false

/-!
# The redundancy test: replacing one seed at a time

The study's headline table replaces one factor of `ℳ = π·φ·e` at a time and
records what happens to `α⁻¹ = 137 + L` and to `m_μ/m_e = 169/w`:

| replacement | quoted `α⁻¹` error | quoted `m_μ/m_e` error |
|---|---|---|
| `π·φ·e` | 0.020 % | 0.029 % |
| `3·φ·e` | 0.015 % | *"Hull shifts to different shell"* |
| `π·1·e` | 0.004 % | 51.4 % |
| `π·φ·2` | 0.017 % | 391.2 % |
| `3·(8/5)·2` | 0.007 % | 36.2 % |

**Proved here.**  Each entry, with the substituted wobble taken to be the
fractional part of the substituted product, exactly as the study's script does:

* `sub3phie_*` : `⌊3φe⌋ = 13`, `α⁻¹` error `0.01533 %`, muon error `319.5 %`;
* `subPi1e_*` : `⌊πe⌋ = 8`, `α⁻¹` error `0.004027 %`, muon error `51.43 %`;
* `subPiPhi2_*` : `⌊2πφ⌋ = 10`, `α⁻¹` error `0.016929 %`, muon error `391.2 %`;
* `subRational_*` : `3·(8/5)·2 = 48/5`, `α⁻¹` error `0.007410 %`, muon error
  `36.22 %`.

**A correction.**  The table's entry for `3·φ·e` says the hull "shifts to a
different shell".  It does not: `⌊3φe⌋ = 13`, the same hull as the genuine monad
(`hull_unchanged_when_pi_replaced_by_three`).  What actually happens is that the
*wobble* drops from `0.8176` to `0.1948`, and with it the muon prediction blows
up to a `319.5 %` error — a larger failure than any row in the published table.
The corrected row is proved below.

**A methodological caveat.**  In the rows `π·1·e`, `π·φ·2` and `3·(8/5)·2` the
hull is no longer 13 (it is 8, 10 and 9), so the constants `13` in `L = w/13`
and `169 = 13²` in `169/w` are no longer the ones the framework's own reasoning
would supply.  The comparison therefore mixes a changed seed with unchanged
downstream integers; it shows sensitivity of the *formula*, not of a
consistently re-derived pipeline.  This is a limitation of the test as
performed, and it cannot be repaired by any theorem — see `docs/VERDICTS.md`.
-/

namespace UBP

open Real

/-- The wobble of an arbitrary "monad" value: its fractional part. -/
noncomputable def wobbleOf (x : ℝ) : ℝ := Int.fract x

/-- The `α⁻¹` prediction from a substituted monad. -/
noncomputable def alphaOf (x : ℝ) : ℝ := 137 + wobbleOf x / 13

/-- The muon-ratio prediction from a substituted monad. -/
noncomputable def muonOf (x : ℝ) : ℝ := 169 / wobbleOf x

theorem wobbleOf_eq {x : ℝ} {k : ℤ} (h : ⌊x⌋ = k) : wobbleOf x = x - k := by
  rw [wobbleOf, Int.fract, h]

/-! ## Row 1 : `π → 3` -/

theorem three_phi_e_enc : Enc (3 * phi * eSeed) 13.194817168343839184 13.194817168343839194 := by
  have h3 := ((Enc.of_eq (x := (3:ℝ)) (a := 3) (by norm_num)).mul phi_enc
    (by norm_num) (by norm_num)).mono (a' := 4.854101966249684544)
    (b' := 4.8541019662496845455) (by norm_num) (by norm_num)
  exact (h3.mul eSeed_enc (by norm_num) (by norm_num)).mono (by norm_num) (by norm_num)

/-- **The hull does not change when `π` is replaced by `3`.**  Contrary to the
study's table, `⌊3φe⌋ = 13 = ⌊πφe⌋`. -/
theorem hull_unchanged_when_pi_replaced_by_three : ⌊3 * phi * eSeed⌋ = 13 := by
  have h1 : (13:ℝ) ≤ 3 * phi * eSeed := by have := three_phi_e_enc.1; norm_num at this; linarith
  have h2 : 3 * phi * eSeed < 14 := by have := three_phi_e_enc.2; norm_num at this; linarith
  exact Int.floor_eq_iff.mpr ⟨by exact_mod_cast h1, by push_cast; linarith⟩

theorem sub3phie_wobble_enc :
    Enc (wobbleOf (3 * phi * eSeed)) 0.194817168343839184 0.194817168343839194 := by
  rw [wobbleOf_eq hull_unchanged_when_pi_replaced_by_three]
  have h := three_phi_e_enc.sub (Enc.of_eq (x := ((13:ℤ):ℝ)) (a := 13) (by norm_num))
  exact h.mono (by norm_num) (by norm_num)

theorem sub3phie_alpha_relErr :
    Enc (relErr (alphaOf (3 * phi * eSeed)) alphaInvTarget) 0.00015334102 0.00015334103 := by
  have h := (sub3phie_wobble_enc.div_const 13 (by norm_num)).mono
    (a' := 0.014985936026449168) (b' := 0.0149859360264491688) (by norm_num) (by norm_num)
  have ha := ((Enc.of_eq (x := (137:ℝ)) (a := 137) (by norm_num)).add h).congr
    (y := alphaOf (3 * phi * eSeed)) (by rw [alphaOf]; push_cast; ring)
  exact (relErr_of_le ha (by norm_num [alphaInvTarget]) (by norm_num [alphaInvTarget])).mono
    (by norm_num [alphaInvTarget]) (by norm_num [alphaInvTarget])

/-- Replacing `π` by `3` multiplies the muon error by more than a thousand: it
becomes `319.5 %`. -/
theorem sub3phie_muon_relErr :
    Enc (relErr (muonOf (3 * phi * eSeed)) muonRatioTarget) 3.1954210 3.1954211 := by
  have h := ((Enc.of_eq (x := (169:ℝ)) (a := 169) (by norm_num)).div sub3phie_wobble_enc
    (by norm_num) (by norm_num)).congr (y := muonOf (3 * phi * eSeed)) (by rw [muonOf])
  have h' := h.mono (a' := 867.4800143985584) (b' := 867.4800143985585)
    (by norm_num) (by norm_num)
  exact (relErr_of_ge h' (by norm_num [muonRatioTarget]) (by norm_num [muonRatioTarget])).mono
    (by norm_num [muonRatioTarget]) (by norm_num [muonRatioTarget])

/-! ## Row 2 : `φ → 1` -/

theorem pi_e_enc : Enc (Real.pi * eSeed) 8.539734222673567063 8.539734222673567069 :=
  (pi_enc.mul eSeed_enc (by norm_num) (by norm_num)).mono (by norm_num) (by norm_num)

theorem hull_of_pi_e : ⌊Real.pi * eSeed⌋ = 8 := by
  have h1 : (8:ℝ) ≤ Real.pi * eSeed := by have := pi_e_enc.1; norm_num at this; linarith
  have h2 : Real.pi * eSeed < 9 := by have := pi_e_enc.2; norm_num at this; linarith
  exact Int.floor_eq_iff.mpr ⟨by exact_mod_cast h1, by push_cast; linarith⟩

theorem subPi1e_wobble_enc :
    Enc (wobbleOf (Real.pi * eSeed)) 0.539734222673567063 0.539734222673567069 := by
  rw [wobbleOf_eq hull_of_pi_e]
  have h := pi_e_enc.sub (Enc.of_eq (x := ((8:ℤ):ℝ)) (a := 8) (by norm_num))
  exact h.mono (by norm_num) (by norm_num)

theorem subPi1e_alpha_relErr :
    Enc (relErr (alphaOf (Real.pi * eSeed)) alphaInvTarget) 0.0000402729221 0.0000402729222 := by
  have h := (subPi1e_wobble_enc.div_const 13 (by norm_num)).mono
    (a' := 0.041518017128735927) (b' := 0.041518017128735929) (by norm_num) (by norm_num)
  have ha := ((Enc.of_eq (x := (137:ℝ)) (a := 137) (by norm_num)).add h).congr
    (y := alphaOf (Real.pi * eSeed)) (by rw [alphaOf]; push_cast; ring)
  exact (relErr_of_ge ha (by norm_num [alphaInvTarget]) (by norm_num [alphaInvTarget])).mono
    (by norm_num [alphaInvTarget]) (by norm_num [alphaInvTarget])

/-- Dropping `φ` costs the muon formula `51.4 %`, as the study reports. -/
theorem subPi1e_muon_relErr :
    Enc (relErr (muonOf (Real.pi * eSeed)) muonRatioTarget) 0.51433802 0.51433803 := by
  have h := ((Enc.of_eq (x := (169:ℝ)) (a := 169) (by norm_num)).div subPi1e_wobble_enc
    (by norm_num) (by norm_num)).congr (y := muonOf (Real.pi * eSeed)) (by rw [muonOf])
  have h' := h.mono (a' := 313.11707299726243) (b' := 313.11707299726245)
    (by norm_num) (by norm_num)
  exact (relErr_of_ge h' (by norm_num [muonRatioTarget]) (by norm_num [muonRatioTarget])).mono
    (by norm_num [muonRatioTarget]) (by norm_num [muonRatioTarget])

/-! ## Row 3 : `e → 2` -/

theorem pi_phi_two_enc :
    Enc (Real.pi * phi * 2) 10.16640738463051962 10.16640738463051964 := by
  have h := pi_mul_phi_enc.mul_const 2 (by norm_num)
  exact (h.congr (y := Real.pi * phi * 2) (by push_cast; ring)).mono
    (by norm_num) (by norm_num)

theorem hull_of_pi_phi_two : ⌊Real.pi * phi * 2⌋ = 10 := by
  have h1 : (10:ℝ) ≤ Real.pi * phi * 2 := by
    have := pi_phi_two_enc.1; norm_num at this; linarith
  have h2 : Real.pi * phi * 2 < 11 := by
    have := pi_phi_two_enc.2; norm_num at this; linarith
  exact Int.floor_eq_iff.mpr ⟨by exact_mod_cast h1, by push_cast; linarith⟩

theorem subPiPhi2_wobble_enc :
    Enc (wobbleOf (Real.pi * phi * 2)) 0.16640738463051962 0.16640738463051964 := by
  rw [wobbleOf_eq hull_of_pi_phi_two]
  have h := pi_phi_two_enc.sub (Enc.of_eq (x := ((10:ℤ):ℝ)) (a := 10) (by norm_num))
  exact h.mono (by norm_num) (by norm_num)

theorem subPiPhi2_alpha_relErr :
    Enc (relErr (alphaOf (Real.pi * phi * 2)) alphaInvTarget) 0.000169288428 0.000169288429 := by
  have h := (subPiPhi2_wobble_enc.div_const 13 (by norm_num)).mono
    (a' := 0.012800568048501509) (b' := 0.012800568048501511) (by norm_num) (by norm_num)
  have ha := ((Enc.of_eq (x := (137:ℝ)) (a := 137) (by norm_num)).add h).congr
    (y := alphaOf (Real.pi * phi * 2)) (by rw [alphaOf]; push_cast; ring)
  exact (relErr_of_le ha (by norm_num [alphaInvTarget]) (by norm_num [alphaInvTarget])).mono
    (by norm_num [alphaInvTarget]) (by norm_num [alphaInvTarget])

/-- Replacing `e` by `2` costs the muon formula `391.2 %`. -/
theorem subPiPhi2_muon_relErr :
    Enc (relErr (muonOf (Real.pi * phi * 2)) muonRatioTarget) 3.9116814 3.9116815 := by
  have h := ((Enc.of_eq (x := (169:ℝ)) (a := 169) (by norm_num)).div subPiPhi2_wobble_enc
    (by norm_num) (by norm_num)).congr (y := muonOf (Real.pi * phi * 2)) (by rw [muonOf])
  have h' := h.mono (a' := 1015.5799297923997) (b' := 1015.5799297923999)
    (by norm_num) (by norm_num)
  exact (relErr_of_ge h' (by norm_num [muonRatioTarget]) (by norm_num [muonRatioTarget])).mono
    (by norm_num [muonRatioTarget]) (by norm_num [muonRatioTarget])

/-! ## Row 4 : all three seeds replaced by rationals, `3 · 8/5 · 2 = 48/5` -/

theorem rational_monad_eq : (3:ℝ) * (8/5) * 2 = 48/5 := by norm_num

theorem hull_of_rational : ⌊(3:ℝ) * (8/5) * 2⌋ = 9 := by
  rw [rational_monad_eq]
  exact Int.floor_eq_iff.mpr (by norm_num)

theorem subRational_wobble : wobbleOf ((3:ℝ) * (8/5) * 2) = 3/5 := by
  rw [wobbleOf_eq hull_of_rational, rational_monad_eq]; norm_num

theorem subRational_alpha_relErr :
    Enc (relErr (alphaOf ((3:ℝ) * (8/5) * 2)) alphaInvTarget) 0.0000741022009 0.0000741022010 := by
  have ha : Enc (alphaOf ((3:ℝ) * (8/5) * 2)) (137 + 3/65) (137 + 3/65) := by
    refine Enc.of_eq ?_
    rw [alphaOf, subRational_wobble]; push_cast; ring
  exact (relErr_of_ge ha (by norm_num [alphaInvTarget]) (by norm_num [alphaInvTarget])).mono
    (by norm_num [alphaInvTarget]) (by norm_num [alphaInvTarget])

/-- All-rational seeds cost the muon formula `36.2 %`. -/
theorem subRational_muon_relErr :
    Enc (relErr (muonOf ((3:ℝ) * (8/5) * 2)) muonRatioTarget) 0.36223342 0.36223343 := by
  have hm : Enc (muonOf ((3:ℝ) * (8/5) * 2)) (845/3) (845/3) := by
    refine Enc.of_eq ?_
    rw [muonOf, subRational_wobble]; push_cast; ring
  exact (relErr_of_ge hm (by norm_num [muonRatioTarget]) (by norm_num [muonRatioTarget])).mono
    (by norm_num [muonRatioTarget]) (by norm_num [muonRatioTarget])

end UBP
