import UBP.SeedClasses

set_option autoImplicit false

/-!
# Claims of the study that are open, unprovable, or not mathematical

This file is the honest ledger of the study.  Everything below is *stated* in
Lean but deliberately **not proved**, because it either

* is an open problem of transcendence theory (§1),
* is a classical theorem that this Mathlib version does not carry, so it is used
  only as an explicit hypothesis elsewhere (§2), or
* is not a mathematical proposition at all — it is an empirical, interpretive,
  or methodological claim (§3), recorded in prose only.

No `axiom` is introduced and nothing here is `sorry`-ed: §1 and §2 items are
`Prop`-valued *definitions*, so they can be referenced, discharged later, or
supplied as hypotheses, without asserting them.

## §1  Open problems

The study's "necessity/minimality" argument requires that no seed is expressible
in terms of the others.  For the pair `(π, e)` this is the open problem of their
algebraic independence over `ℚ`.  It is not known whether `π + e` or `π·e` is
even irrational, so in particular the study's numbers

* `ℳ = π φ e` (is it irrational? unknown),
* `w = ℳ − 13`, `L = w/13` (same),

are not known to be irrational, let alone transcendental.  `Y = 1/(π + 2/π)` is
better behaved: it is irrational as soon as Lindemann's theorem is granted, see
`Y_irrational` below.

## §2  Classical theorems absent from this Mathlib

`Transcendental ℚ π` (Lindemann 1882) and `Transcendental ℚ (exp 1)`
(Hermite 1873) are true, but they are not available in the pinned Mathlib and
this project adds no axioms.  Results depending on them take them as
hypotheses (see `UBP/SeedClasses.lean`).

## §3  Claims that are not mathematical propositions

Recorded in `docs/VERDICTS.md` rather than in Lean:

* that `π`, `φ`, `e` are "seeds" from which physical constants "emerge";
* that the integers `13, 137, 169, 1836, 29/24, 6, 18, 21, 196560` are
  "structural, not fitted" — the arithmetic is checked in `UBP/Structural.lean`,
  the attribution is not a theorem;
* that the pipeline has "zero free parameters" — refuted in practice for the
  refined formulas, whose rational coefficients were selected by fitting to the
  measured values (`UBP/Alpha.lean`);
* that agreement to `0.4 %` with the order-of-magnitude placeholder `10⁻¹²⁰`
  is "within observational uncertainty" (`UBP/Cosmology.lean`);
* every physical interpretation ("hull", "wobble", "observer", "leakage",
  "coherence horizon"): these are namings, not derivations.
-/

namespace UBP

open Real

/-! ## §1 Open problems, stated but not proved -/

/-- **Open.**  Algebraic independence of `π` and `e` over `ℚ`.  This is what the
study's claim "`e` cannot be derived from `π` (or `φ`)" would require.  It is a
famous open problem. -/
def AlgIndep_pi_e : Prop :=
  AlgebraicIndependent ℚ (fun i : Fin 2 => if i = 0 then Real.pi else Real.exp 1)

/-- **Open.**  Irrationality of `π·e`.  Not known. -/
def Irrational_pi_mul_e : Prop := Irrational (Real.pi * Real.exp 1)

/-- **Open.**  Irrationality of the triadic monad `ℳ = π φ e`; equivalent to the
irrationality of `π e` up to the algebraic factor `φ`, and not known. -/
def Irrational_monad : Prop := Irrational monad

/-- **Open.**  Irrationality of the wobble `w = ℳ − 13`; equivalent to
`Irrational_monad`. -/
def Irrational_wobble : Prop := Irrational wobble

theorem irrational_monad_iff_irrational_wobble :
    Irrational_monad ↔ Irrational_wobble := by
  unfold Irrational_monad Irrational_wobble wobble
  rw [show ((13:ℝ)) = ((13:ℕ):ℝ) by norm_num]
  exact irrational_sub_natCast_iff.symm

/-! ## §2 Classical theorems this Mathlib does not provide -/

/-- **Classical (Lindemann 1882), unavailable here.**  Used only as a hypothesis. -/
def Lindemann : Prop := Transcendental ℚ Real.pi

/-- **Classical (Hermite 1873), unavailable here.**  Used only as a hypothesis. -/
def Hermite : Prop := Transcendental ℚ (Real.exp 1)

/-- Granting Lindemann, the monad is transcendental, hence irrational — the
open problem of §1 is a consequence of transcendence results about products,
which is why it is open rather than false. -/
theorem monad_irrational_of_transcendental (h : Transcendental ℚ monad) :
    Irrational monad := h.irrational

/-! ## What is provable about the observer constant

The observer constant `Y = 1/(π + 2/π) = π/(π²+2)` behaves better than `ℳ`.  A
rational value of `Y` would make `π` a root of the nonzero rational quadratic
`r X² − X + 2r`, i.e. algebraic; irrationality of `π` alone does not rule that
out, but Lindemann's theorem does.  So `Y` is irrational conditionally on
Lindemann — a strictly better situation than `ℳ`, `w` and `L`, whose
irrationality is open outright. -/

/-- Granting Lindemann's theorem, `Y = π/(π²+2)` is irrational: otherwise `π`
would satisfy a nonzero rational quadratic. -/
theorem Y_irrational (h : Transcendental ℚ Real.pi) : Irrational Yobs := by
  rintro ⟨r, hr⟩
  have hden : Real.pi ^ 2 + 2 ≠ 0 := by positivity
  have hY : Yobs * (Real.pi ^ 2 + 2) = Real.pi := by
    rw [Y_eq]; field_simp
  rw [← hr] at hY
  -- `r π² − π + 2r = 0`, a nonzero rational polynomial killing `π`
  refine h ⟨Polynomial.C r * Polynomial.X ^ 2 - Polynomial.X + Polynomial.C (2 * r), ?_, ?_⟩
  · intro hzero
    have h1 := congrArg (Polynomial.coeff · 1) hzero
    simp [Polynomial.coeff_add, Polynomial.coeff_sub, Polynomial.coeff_X_one] at h1
  · simp only [map_add, map_sub, map_mul, map_pow, Polynomial.aeval_C, Polynomial.aeval_X,
      eq_ratCast]
    push_cast
    nlinarith [hY]

end UBP
