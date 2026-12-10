import UBP.Seeds

set_option autoImplicit false

/-!
# League 3: the cosmological-constant formula

The study proposes

```
  ρ_Λ = n² · Y^18 / K^21 ,   n = 6 ,  Y = 1/(π + 2/π) ,  K = 196560
```

and reports `ρ_Λ = 1.004 × 10⁻¹²⁰`, `log₁₀ ρ_Λ = −119.998`, "residual 0.002 dex
(0.17 %)", against a target of `10⁻¹²⁰`.

**Proved here.**

* `rhoLambda_scaled_enc` : `ρ_Λ · 10¹²⁰ = 1.0040371715052641…`, so the quoted
  value `1.004 × 10⁻¹²⁰` is correct to the digits given.
* `rhoLambda_relErr` : the relative deviation from `10⁻¹²⁰` is `0.4037 %`.

**A correction.**  The League-3 report's "0.17 %" is not the relative error of
`ρ_Λ`: it is the base-10 log residual `log₁₀(1.00403…) = 0.00175` — a *dex*
figure — printed as a percentage.  The relative error is `0.404 %`, larger by a
factor of about 2.3 (`rhoLambda_error_exceeds_quoted`).

**Not established (and not formalisable here).**  That `10⁻¹²⁰` is the value of
anything measured.  The number `10⁻¹²⁰` is the traditional order-of-magnitude
placeholder for the vacuum-energy discrepancy, not a measured constant with
three-digit precision; the dark-energy density in Planck units is of order
`10⁻¹²³`.  Agreement to `0.4 %` with a one-significant-figure placeholder is not
a physical prediction, and the report's claim that this is "within the
observational uncertainty" has no content.  The exponents `18` and `21`, and the
factor `36`, are choices, not derivations.
-/

namespace UBP

/-- The Leech-lattice kissing number, used as the suppression base. -/
def kissingNumber : ℕ := 196560

/-- `ρ_Λ = 36 · Y^18 / K^21`. -/
noncomputable def rhoLambda : ℝ := 36 * Yobs ^ 18 / (kissingNumber : ℝ) ^ 21

theorem Ypow18_enc : Enc (Yobs ^ 18) 0.0000000000406298579284904764 0.0000000000406298579284904793 :=
  (Y_enc.pow (by norm_num) 18).mono (by norm_num) (by norm_num)

/-- `ρ_Λ · 10¹²⁰ = 1.00403717150526…`; i.e. `ρ_Λ = 1.004 × 10⁻¹²⁰` as reported. -/
theorem rhoLambda_scaled_enc :
    Enc (rhoLambda * 10 ^ 120) 1.0040371715052641 1.0040371715052642 := by
  have hnum := (Ypow18_enc.mul_const 36 (by norm_num)).mono
    (a' := 0.00000000146267488542565715) (b' := 0.00000000146267488542565726)
    (by norm_num) (by norm_num)
  have hK : ((kissingNumber : ℝ)) ^ 21 = ((196560 ^ 21 : ℚ) : ℝ) := by
    norm_num [kissingNumber]
  have hden : Enc (((kissingNumber : ℝ)) ^ 21) (196560 ^ 21) (196560 ^ 21) :=
    Enc.of_eq hK
  have h := (hnum.div hden (by norm_num) (by positivity)).mul_const (10 ^ 120) (by norm_num)
  refine (h.congr (y := rhoLambda * 10 ^ 120) ?_).mono ?_ ?_
  · rw [rhoLambda]; push_cast; ring
  · norm_num
  · norm_num

/-- The relative deviation of `ρ_Λ` from the quoted target `10⁻¹²⁰`. -/
theorem rhoLambda_relErr :
    Enc (relErr (rhoLambda * 10 ^ 120) 1) 0.0040371715052641 0.0040371715052642 :=
  (relErr_of_ge rhoLambda_scaled_enc (by norm_num) (by norm_num)).mono
    (by norm_num) (by norm_num)

/-- **The quoted `0.17 %` understates the error.**  The relative error of `ρ_Λ`
against `10⁻¹²⁰` exceeds `0.4 %`, more than twice the figure printed in the
League-3 report (which is in fact the log₁₀ residual `0.00175 dex`). -/
theorem rhoLambda_error_exceeds_quoted :
    (4:ℝ)/1000 < relErr (rhoLambda * 10 ^ 120) 1 := by
  have h := rhoLambda_relErr.gt_of_lower (c := 4/1000) (by norm_num)
  push_cast at h
  linarith

end UBP
