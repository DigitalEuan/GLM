import UBP.Seeds

set_option autoImplicit false

/-!
# Lepton and baryon mass ratios

The study's mass-ratio proposals, all built from the wobble `w = πφe − 13`:

```
  m_μ/m_e = 169/w                                   (169 = 13², "hull surface")
  m_μ/m_e = (169/w)·(1 + (11/15)·L²/π²)             (League-1 Q2 refinement)
  m_μ/m_e = 169/(w − (3/5)·L²/π²)                   (League-1 Q2 refinement)
  m_p/m_e = 1836 + 2·L·(29/24)                      (29/24 = "Leech shear")
  m_τ/m_e = 169·127·3/(23·w) = (169/w)·(127/8)·(24/23)
```

Benchmarks are the CODATA-2022 ratios
`m_μ/m_e = 206.7682827`, `m_p/m_e = 1836.152673426`, `m_τ/m_e = 3477.23`.

**Proved here.**  Rigorous enclosures for each prediction and its relative error:

| formula | verified relative error |
|---|---|
| `169/w` | `2.93757×10⁻⁴` (`0.0294 %`) |
| `(169/w)(1+(11/15)L²/π²)` | `4.0400×10⁻⁸` (`4.04×10⁻⁶ %`) |
| `169/(w−(3/5)L²/π²)` | `3.4308×10⁻⁷` (`3.43×10⁻⁵ %`) |
| `1836 + 2L(29/24)` | `3.7435×10⁻⁷` (`3.74×10⁻⁵ %`) |
| `169·127·3/(23w)` | `1.52635×10⁻²` (`1.53 %`) |

so every accuracy quoted in the study's documents is confirmed at the stated
precision.  The tau identity `169·127·3/(23w) = (169/w)·(127/8)·(24/23)` is also
proved (`tau_eq_muon_scaled`), which is the "each generation adds a structural
layer" reading in algebraic form.

**Not established.**  That the integers `169, 1836, 29/24, 127, 24/23` are
forced by anything: they are chosen.  The proton formula in particular carries
`1836` — the measured ratio to four digits — as an input, so only the last four
digits are being predicted, and the tau formula is a three-factor product fitted
to 1.5 %.  Accuracy statements are verified here; derivations are not, because
none is given in the source material.
-/

namespace UBP

open Real

/-! ## Targets (CODATA 2022) -/

def muonRatioTarget : ℚ := 206.7682827
def protonRatioTarget : ℚ := 1836.152673426
def tauRatioTarget : ℚ := 3477.23

/-! ## The predictions -/

/-- `m_μ/m_e = 169/w`. -/
noncomputable def muonPred : ℝ := 169 / wobble

/-- League-1 Q2 multiplicative refinement `(169/w)(1 + (11/15)L²/π²)`. -/
noncomputable def muonPredR1 : ℝ := muonPred * (1 + leak ^ 2 / Real.pi ^ 2 * (11/15))

/-- League-1 Q2 denominator refinement `169/(w − (3/5)L²/π²)`. -/
noncomputable def muonPredR2 : ℝ := 169 / (wobble - leak ^ 2 / Real.pi ^ 2 * (3/5))

/-- `m_p/m_e = 1836 + 2Lσ` with `σ = 29/24`. -/
noncomputable def protonPred : ℝ := 1836 + 2 * leak * (29/24)

/-- `m_τ/m_e = 169·127·3/(23 w)`. -/
noncomputable def tauPred : ℝ := 169 * 127 * 3 / (wobble * 23)

/-! ## Enclosures -/

theorem muonPred_enc : Enc muonPred 206.70754304276643 206.70754304276647 :=
  (((Enc.of_eq (x := (169:ℝ)) (a := 169) (by norm_num)).div wobble_enc
    (by norm_num) (by norm_num)).congr (y := muonPred) (by rw [muonPred])).mono
    (by norm_num) (by norm_num)

/-- `L²/π²`, the "vacuum polarisation" ratio of the Q2 refinements. -/
theorem leakSq_div_piSq_enc :
    Enc (leak ^ 2 / Real.pi ^ 2) 0.00040075071824038434 0.00040075071824038456 := by
  have hL2 : Enc (leak ^ 2) 0.0039552510524850188 0.0039552510524850209 :=
    (leak_enc.pow (by norm_num) 2).mono (by norm_num) (by norm_num)
  have hp2 : Enc (Real.pi ^ 2) 9.86960440108935861 9.86960440108935863 :=
    (pi_enc.pow (by norm_num) 2).mono (by norm_num) (by norm_num)
  exact (hL2.div hp2 (by norm_num) (by norm_num)).mono (by norm_num) (by norm_num)

theorem muonPredR1_enc : Enc muonPredR1 206.7682910534158 206.7682910534159 := by
  have hq := (leakSq_div_piSq_enc.mul_const (11/15) (by norm_num)).mono
    (a' := 0.000293883860042948) (b' := 0.00029388386004295) (by norm_num) (by norm_num)
  have hfac := (Enc.of_eq (x := (1:ℝ)) (a := 1) (by norm_num)).add hq
  have h := muonPred_enc.mul hfac (by norm_num) (by norm_num)
  refine (h.congr (y := muonPredR1) ?_).mono (by norm_num) (by norm_num)
  rw [muonPredR1]; push_cast; ring

theorem muonPredR2_enc : Enc muonPredR2 206.76835363735411 206.76835363735415 := by
  have hq := (leakSq_div_piSq_enc.mul_const (3/5) (by norm_num)).mono
    (a' := 0.00024045043094423060) (b' := 0.00024045043094423074) (by norm_num) (by norm_num)
  have hden := (wobble_enc.sub hq).mono
    (a' := 0.81733977674555016) (b' := 0.81733977674555027) (by norm_num) (by norm_num)
  have h := (Enc.of_eq (x := (169:ℝ)) (a := 169) (by norm_num)).div hden
    (by norm_num) (by norm_num)
  refine (h.congr (y := muonPredR2) ?_).mono (by norm_num) (by norm_num)
  rw [muonPredR2]; push_cast; ring

theorem protonPred_enc : Enc protonPred 1836.15198606787255344 1836.15198606787255349 := by
  have h := (leak_enc.mul_const (29/12) (by norm_num)).mono
    (a' := 0.15198606787255344) (b' := 0.15198606787255349) (by norm_num) (by norm_num)
  have h' := (Enc.of_eq (x := (1836:ℝ)) (a := 1836) (by norm_num)).add h
  refine (h'.congr (y := protonPred) ?_).mono (by norm_num) (by norm_num)
  rw [protonPred]; push_cast; ring

theorem tauPred_enc : Enc tauPred 3424.15538692582665 3424.15538692582708 := by
  have hden := (wobble_enc.mul_const 23 (by norm_num)).mono
    (a' := 18.8043452250593712) (b' := 18.8043452250593735) (by norm_num) (by norm_num)
  have h := (Enc.of_eq (x := ((169*127*3 : ℕ) : ℝ)) (a := 64389) (by norm_num)).div hden
    (by norm_num) (by norm_num)
  refine (h.congr (y := tauPred) ?_).mono (by norm_num) (by norm_num)
  rw [tauPred]; push_cast; ring

/-! ## The quoted accuracies -/

theorem muonPred_relErr :
    Enc (relErr muonPred muonRatioTarget) 0.00029375712 0.00029375713 :=
  (relErr_of_le muonPred_enc (by norm_num [muonRatioTarget])
    (by norm_num [muonRatioTarget])).mono (by norm_num [muonRatioTarget])
    (by norm_num [muonRatioTarget])

theorem muonPredR1_relErr :
    Enc (relErr muonPredR1 muonRatioTarget) 0.0000000403998 0.0000000403999 :=
  (relErr_of_ge muonPredR1_enc (by norm_num [muonRatioTarget])
    (by norm_num [muonRatioTarget])).mono (by norm_num [muonRatioTarget])
    (by norm_num [muonRatioTarget])

theorem muonPredR2_relErr :
    Enc (relErr muonPredR2 muonRatioTarget) 0.000000343076 0.000000343077 :=
  (relErr_of_ge muonPredR2_enc (by norm_num [muonRatioTarget])
    (by norm_num [muonRatioTarget])).mono (by norm_num [muonRatioTarget])
    (by norm_num [muonRatioTarget])

theorem protonPred_relErr :
    Enc (relErr protonPred protonRatioTarget) 0.00000037434 0.00000037435 :=
  (relErr_of_le protonPred_enc (by norm_num [protonRatioTarget])
    (by norm_num [protonRatioTarget])).mono (by norm_num [protonRatioTarget])
    (by norm_num [protonRatioTarget])

/-- The tau formula is off by `1.526 %`, two orders of magnitude worse than the
muon formula it is built from. -/
theorem tauPred_relErr :
    Enc (relErr tauPred tauRatioTarget) 0.015263474 0.015263475 :=
  (relErr_of_le tauPred_enc (by norm_num [tauRatioTarget])
    (by norm_num [tauRatioTarget])).mono (by norm_num [tauRatioTarget])
    (by norm_num [tauRatioTarget])

/-! ## Structure of the tau formula -/

/-- The tau proposal is exactly the muon proposal scaled by `127/8` (Mersenne
`M₇` over the octad) and `24/23` (the "parity–observer" ratio). -/
theorem tau_eq_muon_scaled : tauPred = muonPred * (127/8) * (24/23) := by
  have hw : wobble ≠ 0 := ne_of_gt wobble_pos
  rw [tauPred, muonPred]
  field_simp
  ring

end UBP
