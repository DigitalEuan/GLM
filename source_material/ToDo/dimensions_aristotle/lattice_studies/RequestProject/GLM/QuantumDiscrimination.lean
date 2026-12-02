module

public import Mathlib

/-!
# HPSKL, part 2: what any finite quantum codebook can and cannot do

General facts used to evaluate Module I of the HPSKL v0 brief, valid over `ℝ` and `ℂ`
(`RCLike 𝕜`) and for any finite dimension.

* `GLM.QD.re_quad_le_trace` : `⟨v, A v⟩ ≤ Tr A` for positive semidefinite `A` and a unit
  vector `v`.
* `GLM.QD.success_sum_le` : **discrimination bound.**  If `M` pure states all lie in the range
  of a projector `P`, then for every POVM `E₁,…,E_M` the summed success probability
  `∑ᵢ ⟨ψᵢ, Eᵢ ψᵢ⟩` is at most `Tr P` (the dimension of the subspace).  The average success
  probability is therefore at most `dim/M`, whatever the geometry of the codebook.
* `GLM.QD.success_sum_le_depolarized` : the same after the depolarizing channel
  `ρ ↦ (1-p)ρ + p·I/D`: summed success `≤ (1-p)·Tr P + p`.
* `GLM.QD.tight_frame_success` : the bound is attained by every *tight frame*
  (`∑ᵢ ψᵢψᵢ* = (M/d)·P`) with the pretty-good measurement.  So for average success all tight
  frames tie, whatever their minimum distance.
* `GLM.QD.depolarize_sub` / `GLM.QD.contact_iff` : the depolarizing channel shrinks every
  difference of states by exactly the factor `1-p`.  For any absolutely homogeneous
  distinguishability measure (trace distance, any norm) the post-noise contact graph at
  threshold `τ` is the pre-noise contact graph at threshold `τ/(1-p)`: the noise adds no
  structure of its own.
-/

@[expose] public section

open Matrix
open scoped ComplexOrder

namespace GLM.QD

variable {𝕜 : Type*} [RCLike 𝕜] {n : Type*} [Fintype n] {ι : Type*} [Fintype ι]

/-- `Tr (A ⬝ vv*) = ⟨v, A v⟩`. -/
lemma trace_mul_vecMulVec (A : Matrix n n 𝕜) (v : n → 𝕜) :
    (A * vecMulVec v (star v)).trace = star v ⬝ᵥ (A *ᵥ v) := by
  simp only [trace, diag, mul_apply, vecMulVec_apply, dotProduct, mulVec, Pi.star_apply,
    Finset.mul_sum]
  exact Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => by ring))

lemma re_star_dot_self (w : n → 𝕜) : RCLike.re (star w ⬝ᵥ w) = ∑ k, ‖w k‖ ^ 2 := by
  simp only [dotProduct, Pi.star_apply, map_sum]
  refine Finset.sum_congr rfl (fun k _ => ?_)
  rw [RCLike.star_def, mul_comm, RCLike.mul_conj]
  norm_cast

lemma re_trace_conjTranspose_mul_self (B : Matrix n n 𝕜) :
    RCLike.re (Bᴴ * B).trace = ∑ j, ∑ k, ‖B k j‖ ^ 2 := by
  simp only [trace, diag, mul_apply, conjTranspose_apply, map_sum]
  refine Finset.sum_congr rfl (fun j _ => Finset.sum_congr rfl (fun k _ => ?_))
  rw [RCLike.star_def, mul_comm, RCLike.mul_conj]
  norm_cast

/-- **Quadratic form below the trace.**  For positive semidefinite `A` and a unit vector `v`,
`Re ⟨v, A v⟩ ≤ Re Tr A`. -/
theorem re_quad_le_trace {A : Matrix n n 𝕜} (hA : A.PosSemidef) (v : n → 𝕜)
    (hv : star v ⬝ᵥ v = 1) : RCLike.re (star v ⬝ᵥ (A *ᵥ v)) ≤ RCLike.re A.trace := by
  classical
  obtain ⟨B, rfl⟩ : ∃ B : Matrix n n 𝕜, A = Bᴴ * B := by
    open scoped MatrixOrder Matrix.Norms.L2Operator in
    exact CStarAlgebra.nonneg_iff_eq_star_mul_self.1 hA.nonneg
  have h1 : star v ⬝ᵥ ((Bᴴ * B) *ᵥ v) = star (B *ᵥ v) ⬝ᵥ (B *ᵥ v) := by
    rw [← mulVec_mulVec, dotProduct_mulVec, star_mulVec]
  have hv' : ∑ j, ‖v j‖ ^ 2 = 1 := by
    rw [← re_star_dot_self, hv]; simp
  rw [h1, re_star_dot_self, re_trace_conjTranspose_mul_self, Finset.sum_comm]
  refine Finset.sum_le_sum (fun k _ => ?_)
  have hcs : ‖(B *ᵥ v) k‖ ≤ ∑ j, ‖B k j‖ * ‖v j‖ := by
    simp only [mulVec, dotProduct]
    refine (norm_sum_le _ _).trans (le_of_eq ?_)
    exact Finset.sum_congr rfl (fun j _ => norm_mul _ _)
  have hcs2 := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun j => ‖B k j‖) (fun j => ‖v j‖)
  rw [hv', mul_one] at hcs2
  calc ‖(B *ᵥ v) k‖ ^ 2 ≤ (∑ j, ‖B k j‖ * ‖v j‖) ^ 2 := by
        gcongr
    _ ≤ ∑ j, ‖B k j‖ ^ 2 := hcs2

variable [DecidableEq n]

/-- **Discrimination bound.**  Let `P` be an orthogonal projector, `ψ₁,…,ψ_M` unit vectors in its
range, and `E₁,…,E_M` a POVM.  Then `∑ᵢ Re⟨ψᵢ, Eᵢ ψᵢ⟩ ≤ Re Tr P`.  With equal priors the
success probability of identifying the message is at most `Tr P / M`. -/
theorem success_sum_le (P : Matrix n n 𝕜) (hPh : Pᴴ = P) (hPP : P * P = P)
    (E : ι → Matrix n n 𝕜) (hE : ∀ i, (E i).PosSemidef) (hsum : ∑ i, E i = 1)
    (ψ : ι → n → 𝕜) (hψ : ∀ i, star (ψ i) ⬝ᵥ ψ i = 1) (hPψ : ∀ i, P *ᵥ ψ i = ψ i) :
    ∑ i, RCLike.re (star (ψ i) ⬝ᵥ (E i *ᵥ ψ i)) ≤ RCLike.re P.trace := by
  have hstep : ∀ i, star (ψ i) ⬝ᵥ (E i *ᵥ ψ i) = star (ψ i) ⬝ᵥ ((Pᴴ * E i * P) *ᵥ ψ i) := by
    intro i
    rw [← mulVec_mulVec, ← mulVec_mulVec, hPψ, dotProduct_mulVec (star (ψ i)) Pᴴ, ← star_mulVec, hPψ]
  calc ∑ i, RCLike.re (star (ψ i) ⬝ᵥ (E i *ᵥ ψ i))
      ≤ ∑ i, RCLike.re (Pᴴ * E i * P).trace := by
        refine Finset.sum_le_sum (fun i _ => ?_)
        rw [hstep]
        exact re_quad_le_trace ((hE i).conjTranspose_mul_mul_same P) _ (hψ i)
    _ = RCLike.re P.trace := by
        rw [← map_sum, ← trace_sum, ← Finset.sum_mul, ← Finset.mul_sum, hsum, mul_one, hPh, hPP]

/-- The depolarizing channel on `n`-level states: `ρ ↦ (1-p) ρ + p · I / D`. -/
noncomputable def depolarize (p : ℝ) (ρ : Matrix n n 𝕜) : Matrix n n 𝕜 :=
  ((1 - p : ℝ) : 𝕜) • ρ + ((p / Fintype.card n : ℝ) : 𝕜) • (1 : Matrix n n 𝕜)

/-- Success probability of outcome `E` on the depolarized pure state `ψψ*`. -/
lemma trace_mul_depolarize (E : Matrix n n 𝕜) (p : ℝ) (ψ : n → 𝕜) :
    RCLike.re (E * depolarize p (vecMulVec ψ (star ψ))).trace =
      (1 - p) * RCLike.re (star ψ ⬝ᵥ (E *ᵥ ψ)) + p / Fintype.card n * RCLike.re E.trace := by
  simp only [depolarize, mul_add, mul_smul_comm, mul_one, trace_add, trace_smul,
    trace_mul_vecMulVec, smul_eq_mul, map_add]
  rw [RCLike.re_ofReal_mul, RCLike.re_ofReal_mul]

/-- **Discrimination bound under depolarizing noise.**  With the hypotheses of
`success_sum_le` and `0 ≤ p ≤ 1`, the summed success probability on the depolarized states is at
most `(1-p)·Tr P + p`. -/
theorem success_sum_le_depolarized (P : Matrix n n 𝕜) (hPh : Pᴴ = P) (hPP : P * P = P)
    (E : ι → Matrix n n 𝕜) (hE : ∀ i, (E i).PosSemidef) (hsum : ∑ i, E i = 1)
    (ψ : ι → n → 𝕜) (hψ : ∀ i, star (ψ i) ⬝ᵥ ψ i = 1) (hPψ : ∀ i, P *ᵥ ψ i = ψ i)
    {p : ℝ} (hp0 : 0 ≤ p) (hp1 : p ≤ 1) :
    ∑ i, RCLike.re (E i * depolarize p (vecMulVec (ψ i) (star (ψ i)))).trace ≤
      (1 - p) * RCLike.re P.trace + p := by
  simp only [trace_mul_depolarize, Finset.sum_add_distrib, ← Finset.mul_sum]
  have h1 := success_sum_le P hPh hPP E hE hsum ψ hψ hPψ
  have h2 : ∑ i, RCLike.re (E i).trace = Fintype.card n := by
    rw [← map_sum, ← trace_sum, hsum, trace_one]; simp
  rw [h2]
  have key : p / (Fintype.card n : ℝ) * Fintype.card n ≤ p := by
    rcases Nat.eq_zero_or_pos (Fintype.card n) with h0 | hpos
    · rw [h0]; simp [hp0]
    · rw [div_mul_cancel₀]; exact_mod_cast hpos.ne'
  have := mul_le_mul_of_nonneg_left h1 (show (0:ℝ) ≤ 1 - p by linarith)
  linarith

/-- **Tight frames attain the bound.**  Let `M` be the number of states.  If `∑ᵢ ψᵢψᵢ* = (M/d)·P`
with `d = Tr P`, then the
pretty-good measurement `Eᵢ = (d/M) ψᵢψᵢ* + (1/M)(I - P)` is a POVM with
`∑ᵢ ⟨ψᵢ, Eᵢ ψᵢ⟩ = d`. -/
theorem tight_frame_success {d : ℕ} (hM : 0 < Fintype.card ι) (hd : 0 < d) (P : Matrix n n 𝕜)
    (hPh : Pᴴ = P) (hPP : P * P = P)
    (ψ : ι → n → 𝕜) (hψ : ∀ i, star (ψ i) ⬝ᵥ ψ i = 1) (hPψ : ∀ i, P *ᵥ ψ i = ψ i)
    (hframe : ∑ i, vecMulVec (ψ i) (star (ψ i)) = ((Fintype.card ι : 𝕜) / d) • P) :
    let E : ι → Matrix n n 𝕜 := fun i =>
      ((d / Fintype.card ι : ℝ) : 𝕜) • vecMulVec (ψ i) (star (ψ i)) + ((1 / Fintype.card ι : ℝ) : 𝕜) • (1 - P)
    (∀ i, (E i).PosSemidef) ∧ ∑ i, E i = 1 ∧
      ∑ i, RCLike.re (star (ψ i) ⬝ᵥ (E i *ᵥ ψ i)) = d := by
  intro E
  have hQ : (1 - P).PosSemidef := by
    have : 1 - P = (1 - P)ᴴ * (1 - P) := by
      rw [conjTranspose_sub, conjTranspose_one, hPh, sub_mul, mul_sub, mul_sub, hPP]; simp
    rw [this]; exact posSemidef_conjTranspose_mul_self _
  have hMr : (0 : ℝ) < Fintype.card ι := by exact_mod_cast hM
  have hdr : (0 : ℝ) < d := by exact_mod_cast hd
  refine ⟨fun i => ?_, ?_, ?_⟩
  · refine PosSemidef.add ?_ ?_
    · exact (posSemidef_vecMulVec_self_star (ψ i)).smul (a := ((d / Fintype.card ι : ℝ) : 𝕜))
        (RCLike.ofReal_nonneg.2 (div_nonneg hdr.le hMr.le))
    · exact hQ.smul (a := ((1 / Fintype.card ι : ℝ) : 𝕜)) (RCLike.ofReal_nonneg.2 (by positivity))
  · have e1 : ((d / Fintype.card ι : ℝ) : 𝕜) * ((Fintype.card ι : 𝕜) / d) = 1 := by
      push_cast; field_simp
    have e2 : (Fintype.card ι : 𝕜) * ((1 / Fintype.card ι : ℝ) : 𝕜) = 1 := by push_cast; field_simp
    calc ∑ i, E i
        = ((d / Fintype.card ι : ℝ) : 𝕜) • ∑ i, vecMulVec (ψ i) (star (ψ i)) +
            ∑ _i : ι, ((1 / Fintype.card ι : ℝ) : 𝕜) • (1 - P) := by
          simp only [E, Finset.sum_add_distrib, ← Finset.smul_sum]
      _ = P + (1 - P) := by
          rw [hframe, Finset.sum_const, Finset.card_univ,
            ← Nat.cast_smul_eq_nsmul 𝕜, smul_smul, smul_smul, e1, e2, one_smul, one_smul]
      _ = 1 := by abel
  · have hval : ∀ i, star (ψ i) ⬝ᵥ (E i *ᵥ ψ i) = ((d / Fintype.card ι : ℝ) : 𝕜) := by
      intro i
      have hq : (1 - P) *ᵥ ψ i = 0 := by rw [sub_mulVec, hPψ, one_mulVec, sub_self]
      simp only [E, add_mulVec, smul_mulVec, hq, smul_zero, add_zero, vecMulVec_mulVec,
        dotProduct_smul, smul_eq_mul, hψ]
      simp
    simp only [hval, RCLike.ofReal_re, Finset.sum_const, Finset.card_univ,
      nsmul_eq_mul]
    field_simp

/-- **Depolarizing noise rescales every difference of states.**
`N_p(ρ) - N_p(σ) = (1-p)(ρ - σ)`. -/
theorem depolarize_sub (p : ℝ) (ρ σ : Matrix n n 𝕜) :
    depolarize p ρ - depolarize p σ = ((1 - p : ℝ) : 𝕜) • (ρ - σ) := by
  simp only [depolarize, smul_sub]; abel

/-- **The post-noise contact graph is the pre-noise contact graph.**  For any distinguishability
measure `f` that is absolutely homogeneous (`f (c • A) = ‖c‖ f A`, e.g. the trace norm or any
other norm), and `p < 1`, two states are within `τ` after depolarizing noise exactly when they
were within `τ/(1-p)` before it. -/
theorem contact_iff (f : Matrix n n 𝕜 → ℝ) (hf : ∀ (c : 𝕜) (A : Matrix n n 𝕜), f (c • A) = ‖c‖ * f A)
    {p : ℝ} (hp : p < 1) (τ : ℝ) (ρ σ : Matrix n n 𝕜) :
    f (depolarize p ρ - depolarize p σ) ≤ τ ↔ f (ρ - σ) ≤ τ / (1 - p) := by
  rw [depolarize_sub, hf, RCLike.norm_ofReal, abs_of_pos (by linarith), le_div_iff₀ (by linarith),
    mul_comm]

end GLM.QD
