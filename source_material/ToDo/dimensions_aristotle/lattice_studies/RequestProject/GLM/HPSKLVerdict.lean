import RequestProject.GLM.HPSKLLeech
import RequestProject.GLM.QuantumDiscrimination

/-!
# HPSKL, part 3: the concrete five-qubit verdicts

Instantiates the general bounds of `QuantumDiscrimination.lean` for the HPSKL v0 testbed
(5 qubits, `ℂ³²`, the real 24-dimensional subspace, depolarizing noise) and for the GLM's own
Golay codewords used as real-amplitude states.

* `GLM.five_qubit_success_le` : for any codebook of pure 5-qubit states and any measurement,
  summed success after depolarizing noise is at most `32 - 31p`.  So the average success
  probability for `M` equally likely messages is at most `(32 - 31p)/M`.
* `GLM.five_qubit_glm_symbol` : one GLM symbol (4096 messages) sent as one 5-qubit state is read
  correctly with probability at most `1/128`, whatever the codebook (Leech or otherwise).
* `GLM.real24_success_le` : codebooks inside the real 24-dimensional subspace used by HPSKL v0
  (amplitude zero on 8 of the 32 basis states) are capped at `24 - 23p`; the restriction costs a
  quarter of the attainable success.
* `GLM.golay_phase_frame` / `GLM.glm_phase_codebook_optimal` : the 4096 GLM symbols as real
  phase states form a tight frame in `ℝ²⁴`, so a pretty-good measurement attains the summed
  success `24` (average `3/512`), the maximum allowed by `QD.success_sum_le`.
-/

open Matrix Finset
open scoped ComplexOrder

namespace GLM

/-- **Five-qubit discrimination bound.**  For any family of pure states of 5 qubits
(`ℂ³²`), any POVM, and depolarizing noise of strength `0 ≤ p ≤ 1`, the summed success
probability is at most `32 - 31p`. -/
theorem five_qubit_success_le {ι : Type*} [Fintype ι] (E : ι → Matrix (Fin 32) (Fin 32) ℂ)
    (hE : ∀ i, (E i).PosSemidef) (hsum : ∑ i, E i = 1) (ψ : ι → Fin 32 → ℂ)
    (hψ : ∀ i, star (ψ i) ⬝ᵥ ψ i = 1) {p : ℝ} (hp0 : 0 ≤ p) (hp1 : p ≤ 1) :
    ∑ i, RCLike.re (E i * QD.depolarize p (vecMulVec (ψ i) (star (ψ i)))).trace ≤ 32 - 31 * p := by
  have h := QD.success_sum_le_depolarized (1 : Matrix (Fin 32) (Fin 32) ℂ) (by simp) (by simp)
    E hE hsum ψ hψ (fun i => by simp) hp0 hp1
  have htr : RCLike.re (1 : Matrix (Fin 32) (Fin 32) ℂ).trace = 32 := by
    simp [trace_one]
  rw [htr] at h
  linarith

/-- **One GLM symbol does not fit in one 5-qubit state.**  If the 4096 GLM symbols are encoded
as pure 5-qubit states (by any codebook, Leech-derived or not), every measurement identifies the
symbol with average probability at most `32/4096 = 1/128`, even without noise. -/
theorem five_qubit_glm_symbol {ι : Type*} [Fintype ι] (hcard : Fintype.card ι = 4096)
    (E : ι → Matrix (Fin 32) (Fin 32) ℂ) (hE : ∀ i, (E i).PosSemidef) (hsum : ∑ i, E i = 1)
    (ψ : ι → Fin 32 → ℂ) (hψ : ∀ i, star (ψ i) ⬝ᵥ ψ i = 1) {p : ℝ} (hp0 : 0 ≤ p) (hp1 : p ≤ 1) :
    (∑ i, RCLike.re (E i * QD.depolarize p (vecMulVec (ψ i) (star (ψ i)))).trace) /
      Fintype.card ι ≤ 1 / 128 := by
  have h := five_qubit_success_le E hE hsum ψ hψ hp0 hp1
  rw [hcard, div_le_iff₀ (by norm_num)]
  push_cast
  linarith

/-- Projector onto the first 24 basis states of `ℂ³²` (the real-amplitude subspace of HPSKL v0
is contained in its range). -/
def real24Proj : Matrix (Fin 32) (Fin 32) ℂ := diagonal (fun i => if (i : ℕ) < 24 then 1 else 0)

/-- **The 24-dimensional restriction caps success at `24 - 23p`.**  For states with zero
amplitude on the last 8 basis states, any POVM, and depolarizing noise `0 ≤ p ≤ 1` on all
5 qubits, the summed success probability is at most `24 - 23p`. -/
theorem real24_success_le {ι : Type*} [Fintype ι] (E : ι → Matrix (Fin 32) (Fin 32) ℂ)
    (hE : ∀ i, (E i).PosSemidef) (hsum : ∑ i, E i = 1) (ψ : ι → Fin 32 → ℂ)
    (hψ : ∀ i, star (ψ i) ⬝ᵥ ψ i = 1) (hsupp : ∀ i (j : Fin 32), 24 ≤ (j : ℕ) → ψ i j = 0)
    {p : ℝ} (hp0 : 0 ≤ p) (hp1 : p ≤ 1) :
    ∑ i, RCLike.re (E i * QD.depolarize p (vecMulVec (ψ i) (star (ψ i)))).trace ≤ 24 - 23 * p := by
  have hPh : real24Projᴴ = real24Proj := by
    unfold real24Proj; rw [diagonal_conjTranspose]; congr 1; funext i
    by_cases h : (i : ℕ) < 24 <;> simp [h]
  have hPP : real24Proj * real24Proj = real24Proj := by
    unfold real24Proj; rw [diagonal_mul_diagonal]; congr 1; funext i
    by_cases h : (i : ℕ) < 24 <;> simp [h]
  have hPψ : ∀ i, real24Proj *ᵥ ψ i = ψ i := by
    intro i; funext j
    unfold real24Proj; rw [mulVec_diagonal]
    split_ifs with h
    · simp
    · rw [hsupp i j (by omega)]; simp
  have htr : RCLike.re real24Proj.trace = 24 := by
    unfold real24Proj
    rw [trace_diagonal]
    have : (∑ i : Fin 32, (if (i : ℕ) < 24 then (1 : ℂ) else 0)) =
        ((univ.filter (fun i : Fin 32 => (i : ℕ) < 24)).card : ℂ) := by
      rw [Finset.sum_ite, Finset.sum_const_zero, add_zero, Finset.sum_const, nsmul_eq_mul, mul_one]
    rw [this]
    have hc : (univ.filter (fun i : Fin 32 => (i : ℕ) < 24)).card = 24 := by decide
    rw [hc]; simp
  have h := QD.success_sum_le_depolarized real24Proj hPh hPP E hE hsum ψ hψ hPψ hp0 hp1
  rw [htr] at h
  linarith

/-! ### The GLM phase codebook is a tight frame -/

/-- Distinct coordinates are separated by some generator row (the dual distance exceeds 2). -/
theorem golayRow_separates : ∀ i j : Fin 24, i ≠ j → ∃ k : Fin 12, golayRow k i ≠ golayRow k j := by
  native_decide

lemma golayEncode_single (k : Fin 12) : golayEncode (Pi.single k 1) = golayRow k := by
  unfold golayEncode
  rw [Finset.sum_eq_single k]
  · simp
  · intro b _ hb; simp [hb]
  · simp

/-- **Tight frame identity for the GLM symbols.**  Summed over all 4096 messages,
`∑_m phase(c_m)ᵢ phase(c_m)ⱼ = 4096·δᵢⱼ`, where `c_m` is the Golay codeword of `m`. -/
theorem golay_phase_frame (i j : Fin 24) :
    ∑ m : Word 12, phase (golayEncode m) i * phase (golayEncode m) j =
      if i = j then 4096 else 0 := by
  split_ifs with hij
  · subst hij
    have : ∀ m : Word 12, phase (golayEncode m) i * phase (golayEncode m) i = 1 := by
      intro m; rw [← sq]; exact phase_sq _ _
    simp only [this, Finset.sum_const, Finset.card_univ]
    simp [ZMod.card]
  · obtain ⟨k, hk⟩ := golayRow_separates i j hij
    set f : Word 12 → ℤ := fun m => phase (golayEncode m) i * phase (golayEncode m) j
    have hflip : ∀ m, f (m + Pi.single k 1) = - f m := by
      intro m
      simp only [f, golayEncode_add, golayEncode_single, phase_add]
      have : phase (golayRow k) i * phase (golayRow k) j = -1 := by
        have key : ∀ a b : ZMod 2, a ≠ b →
            (1 - 2 * (a.val : ℤ)) * (1 - 2 * (b.val : ℤ)) = -1 := by decide
        exact key _ _ hk
      linear_combination (phase (golayEncode m) i * phase (golayEncode m) j) * this
    have hs : ∑ m, f m = ∑ m, f (m + Pi.single k 1) :=
      (Fintype.sum_equiv (Equiv.addRight (Pi.single k 1)) _ _ (fun m => rfl)).symm
    simp only [hflip, Finset.sum_neg_distrib] at hs
    show ∑ m, f m = 0
    linarith

/-- The normalised real state of a word: `phase c / √24`. -/
noncomputable def phaseState (c : Word 24) : Fin 24 → ℝ := fun i => (phase c i : ℝ) / Real.sqrt 24

/-- **The GLM symbols as a quantum codebook attain the optimum.**  Encode each of the 4096 GLM
messages `m` as the real 24-dimensional state `phase(c_m)/√24`.  There is a POVM whose summed
success probability is `24`, i.e. average success `24/4096 = 3/512`; by `QD.success_sum_le` no
codebook of 4096 states in `ℝ²⁴` (Leech-derived or not) and no measurement does better.  (Each
ray is used twice, by `m` and by the message of `c_m + 1`; see `phase_add_one`.) -/
theorem glm_phase_codebook_optimal :
    ∃ E : Word 12 → Matrix (Fin 24) (Fin 24) ℝ,
      (∀ m, (E m).PosSemidef) ∧ ∑ m, E m = 1 ∧
      ∑ m, (star (phaseState (golayEncode m)) ⬝ᵥ (E m *ᵥ phaseState (golayEncode m))) = 24 := by
  have hs : Real.sqrt 24 * Real.sqrt 24 = 24 := Real.mul_self_sqrt (by norm_num)
  have hunit : ∀ m : Word 12,
      star (phaseState (golayEncode m)) ⬝ᵥ phaseState (golayEncode m) = 1 := by
    intro m
    simp only [dotProduct, star_trivial, phaseState]
    have : ∀ i, (phase (golayEncode m) i : ℝ) / Real.sqrt 24 *
        ((phase (golayEncode m) i : ℝ) / Real.sqrt 24) = 1 / 24 := by
      intro i
      rw [div_mul_div_comm, hs]
      have h := phase_sq (golayEncode m) i
      have : ((phase (golayEncode m) i : ℝ)) * (phase (golayEncode m) i : ℝ) = 1 := by
        rw [← sq]; exact_mod_cast h
      rw [this]
    rw [Finset.sum_congr rfl (fun i _ => this i)]
    simp
  have hframe : ∑ m : Word 12,
      vecMulVec (phaseState (golayEncode m)) (star (phaseState (golayEncode m))) =
      ((Fintype.card (Word 12) : ℝ) / (24 : ℕ)) • (1 : Matrix (Fin 24) (Fin 24) ℝ) := by
    ext i j
    have h := congrArg (fun z : ℤ => (z : ℝ)) (golay_phase_frame i j)
    simp only at h
    push_cast at h
    simp only [Matrix.sum_apply, vecMulVec_apply, smul_apply, smul_eq_mul, star_trivial,
      phaseState]
    have e : ∀ m : Word 12, (phase (golayEncode m) i : ℝ) / Real.sqrt 24 *
        ((phase (golayEncode m) j : ℝ) / Real.sqrt 24)
        = ((phase (golayEncode m) i : ℝ) * (phase (golayEncode m) j : ℝ)) / 24 := by
      intro m; rw [div_mul_div_comm, hs]
    rw [Finset.sum_congr rfl (fun m _ => e m), ← Finset.sum_div, h]
    have hc : (Fintype.card (Word 12) : ℝ) = 4096 := by
      simp [ZMod.card]
    rw [hc, one_apply]
    split_ifs <;> push_cast <;> ring
  have hM : 0 < Fintype.card (Word 12) := Fintype.card_pos
  obtain ⟨hpsd, hsum, hsucc⟩ := QD.tight_frame_success (𝕜 := ℝ) hM (by norm_num : 0 < 24)
    (1 : Matrix (Fin 24) (Fin 24) ℝ) (by simp) (by simp)
    (fun m => phaseState (golayEncode m)) hunit (fun m => by simp) hframe
  refine ⟨_, hpsd, hsum, ?_⟩
  simpa using hsucc

end GLM
