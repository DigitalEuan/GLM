import RequestProject.GLM.Steiner

/-!
# The Leech lattice built on the Golay carrier (`golay_leech_certify.py`, Part 7)

We use the standard Golay-code construction in the integral `×√8` scaling, in which the
minimal norm is `32` (norm 4 after dividing by `8`):

`x ∈ ℤ²⁴` is a Leech vector iff for `m = 0` or `m = 1`
* every coordinate satisfies `x i ≡ m (mod 2)`,
* the set `{ i | x i ≡ m (mod 4) }` is (the support of) a Golay codeword,
* `∑ i, x i ≡ 4m (mod 8)`.

This is the same definition as in the GLM repository (`GLM/Shortcut/Leech.lean`), restated
for the Golay code `golayCode` of this project; the minimal-norm proof is adapted from
there.

* `GLM.leech_min_norm` : every nonzero Leech vector has `‖x‖² ≥ 32`.
* `GLM.leechLattice` : the Leech vectors form an additive subgroup of `ℤ²⁴`.
* `GLM.leech_kissing` (in `LeechKissing.lean`) : there are exactly `196560` Leech vectors of norm `32`
  (`1104 + 97152 + 98304`), the kissing number of the Leech lattice.
-/

open Finset

namespace GLM

/-- The `𝔽₂`-word whose support is the set of coordinates satisfying `p`. -/
def indWord (p : Fin 24 → Prop) [DecidablePred p] : Word 24 := fun i => if p i then 1 else 0

lemma hammingNorm_indWord (p : Fin 24 → Prop) [DecidablePred p] :
    hammingNorm (indWord p) = (univ.filter p).card := by
  unfold hammingNorm indWord
  congr 1
  ext i
  by_cases h : p i <;> simp [h]

/-- Squared Euclidean norm of an integer vector. -/
def normSq24 (x : Fin 24 → ℤ) : ℤ := ∑ i, (x i) ^ 2

/-- Membership in the Leech lattice (integral `×√8` scaling). -/
def IsLeech (x : Fin 24 → ℤ) : Prop :=
  ∃ m : ℤ, (m = 0 ∨ m = 1) ∧ (∀ i, (2 : ℤ) ∣ (x i - m)) ∧
    indWord (fun i => (4 : ℤ) ∣ (x i - m)) ∈ golayCode ∧
    (8 : ℤ) ∣ ((∑ i, x i) - 4 * m)

/-- Weights of Golay codewords. -/
lemma golay_wt_mem {c : Word 24} (hc : c ∈ golayCode) :
    hammingNorm c = 0 ∨ hammingNorm c = 8 ∨ hammingNorm c = 12 ∨ hammingNorm c = 16 ∨
      hammingNorm c = 24 := by
  obtain ⟨m, rfl⟩ := mem_golayCode.1 hc
  exact golayEncode_wt_mem m

private theorem sq_ge_of_mul {a k : ℤ} (c : ℤ) (hk0 : k ≠ 0) (h : a = c * k) :
    c ^ 2 ≤ a ^ 2 := by
  have h1 : 1 ≤ |k| := Int.one_le_abs hk0
  have h2 : 1 ≤ k ^ 2 := by have := abs_mul_abs_self k; nlinarith
  rw [h]; nlinarith [sq_nonneg c]

/-- **Minimal norm of the Leech lattice.**  Every nonzero Leech vector has `‖x‖² ≥ 32`. -/
theorem leech_min_norm {x : Fin 24 → ℤ} (hx : IsLeech x) (hne : x ≠ 0) :
    32 ≤ normSq24 x := by
  obtain ⟨m, hm, hpar, hgol, hsum⟩ := hx
  have hw := golay_wt_mem hgol
  rw [hammingNorm_indWord] at hw
  have subset_bound : ∀ (T : Finset (Fin 24)) (k : ℤ), (∀ i ∈ T, k ≤ (x i) ^ 2) →
      k * T.card ≤ normSq24 x := by
    intro T k h
    calc k * T.card = ∑ _i ∈ T, k := by rw [Finset.sum_const, nsmul_eq_mul]; ring
    _ ≤ ∑ i ∈ T, (x i) ^ 2 := Finset.sum_le_sum h
    _ ≤ normSq24 x :=
        Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ T) (fun i _ _ => sq_nonneg _)
  rcases hm with rfl | rfl
  · -- all coordinates even
    simp only [sub_zero, mul_zero] at hpar hw hsum
    set S := Finset.univ.filter (fun i : Fin 24 => (4 : ℤ) ∣ x i) with hS
    have hcompl : (Sᶜ.card : ℤ) = 24 - S.card := by
      have h := Finset.card_add_card_compl S
      have h24 : Fintype.card (Fin 24) = 24 := Fintype.card_fin 24
      omega
    by_cases hfull : S.card = 24
    · have hall : ∀ i, (4 : ℤ) ∣ x i := by
        intro i
        have hSu : S = Finset.univ := Finset.eq_univ_of_card S (by simpa using hfull)
        have hi : i ∈ S := hSu ▸ Finset.mem_univ i
        simpa [hS] using (Finset.mem_filter.1 hi).2
      obtain ⟨j, hj⟩ : ∃ j, x j ≠ 0 := by
        by_contra hc
        push_neg at hc
        exact hne (funext fun i => by simpa using hc i)
      have hsq : ∀ i, x i ≠ 0 → 16 ≤ (x i) ^ 2 := by
        intro i hi
        obtain ⟨k, hk⟩ := hall i
        have hk0 : k ≠ 0 := by rintro rfl; rw [mul_zero] at hk; exact hi hk
        simpa using sq_ge_of_mul 4 hk0 hk
      by_cases hother : ∃ k, k ≠ j ∧ x k ≠ 0
      · obtain ⟨k, hkj, hk⟩ := hother
        have hpair : ({j, k} : Finset (Fin 24)).card = 2 := Finset.card_pair (Ne.symm hkj)
        have hb := subset_bound {j, k} 16 (by
          intro i hi
          rcases Finset.mem_insert.1 hi with rfl | hi'
          · exact hsq i hj
          · rw [Finset.mem_singleton] at hi'; subst hi'; exact hsq i hk)
        rw [hpair] at hb
        push_cast at hb
        linarith
      · push_neg at hother
        have hsingle : (∑ i : Fin 24, x i) = x j :=
          Finset.sum_eq_single j (fun i _ hij => hother i hij)
            (fun h => absurd (Finset.mem_univ j) h)
        rw [hsingle] at hsum
        obtain ⟨k, hk⟩ := hsum
        have hk0 : k ≠ 0 := by rintro rfl; rw [mul_zero] at hk; exact hj hk
        have h64 : 64 ≤ (x j) ^ 2 := by simpa using sq_ge_of_mul 8 hk0 hk
        have hb := subset_bound {j} 64 (fun i hi => by
          rw [Finset.mem_singleton] at hi; subst hi; exact h64)
        simp at hb
        linarith
    · have hcard8 : 8 ≤ (Sᶜ.card : ℤ) := by
        rcases hw with h | h | h | h | h
        · rw [h] at hcompl; omega
        · rw [h] at hcompl; omega
        · rw [h] at hcompl; omega
        · rw [h] at hcompl; omega
        · exact absurd h hfull
      have hsq : ∀ i ∈ Sᶜ, (4 : ℤ) ≤ (x i) ^ 2 := by
        intro i hi
        have hnd : ¬ ((4 : ℤ) ∣ x i) := by
          have hm := Finset.mem_compl.1 hi
          simpa [hS] using hm
        obtain ⟨k, hk⟩ := hpar i
        have hk0 : k ≠ 0 := by
          rintro rfl; rw [mul_zero] at hk; rw [hk] at hnd; simp at hnd
        simpa using sq_ge_of_mul 2 hk0 hk
      have hb := subset_bound Sᶜ 4 hsq
      linarith
  · -- all coordinates odd
    have hodd : ∀ i, x i % 2 = 1 := by
      intro i; obtain ⟨k, hk⟩ := hpar i; omega
    have hone : ∀ i, 1 ≤ (x i) ^ 2 := by
      intro i
      have h := hodd i
      have hne0 : x i ≠ 0 := by intro h0; rw [h0] at h; simp at h
      have h1 := Int.one_le_abs hne0
      nlinarith [sq_abs (x i)]
    by_cases hbig : ∃ j, 9 ≤ (x j) ^ 2
    · obtain ⟨j, hj⟩ := hbig
      have hrest : (1 : ℤ) * ((Finset.univ.erase j).card) ≤
          ∑ i ∈ Finset.univ.erase j, (x i) ^ 2 := by
        calc (1 : ℤ) * ((Finset.univ.erase j).card) = ∑ _i ∈ Finset.univ.erase j, (1 : ℤ) := by
              rw [Finset.sum_const, nsmul_eq_mul]; ring
        _ ≤ _ := Finset.sum_le_sum fun i _ => hone i
      have hcard : (Finset.univ.erase j).card = 23 := by
        rw [Finset.card_erase_of_mem (Finset.mem_univ j)]; simp
      rw [hcard] at hrest
      have hsplit : normSq24 x = (x j) ^ 2 + ∑ i ∈ Finset.univ.erase j, (x i) ^ 2 := by
        rw [normSq24, ← Finset.add_sum_erase _ _ (Finset.mem_univ j)]
      rw [hsplit]
      push_cast at hrest
      linarith
    · push_neg at hbig
      have hpm : ∀ i, x i = 1 ∨ x i = -1 := by
        intro i
        have h1 := hodd i
        have h2 := hbig i
        have hb : -3 < x i ∧ x i < 3 := by constructor <;> nlinarith
        omega
      have hset : (Finset.univ.filter fun i : Fin 24 => (4 : ℤ) ∣ (x i - 1))
          = (Finset.univ.filter fun i : Fin 24 => x i = 1) := by
        apply Finset.filter_congr
        intro i _
        rcases hpm i with h | h <;> simp [h]
      rw [hset] at hw
      set S := Finset.univ.filter (fun i : Fin 24 => x i = 1) with hS
      have hsumS : (∑ i : Fin 24, x i) = 2 * (S.card : ℤ) - 24 := by
        rw [← Finset.sum_add_sum_compl S]
        have h1 : ∑ i ∈ S, x i = (S.card : ℤ) := by
          rw [Finset.sum_congr rfl (fun i hi => (Finset.mem_filter.1 hi).2)]
          simp [hS]
        have h2 : ∑ i ∈ Sᶜ, x i = -(Sᶜ.card : ℤ) := by
          rw [Finset.sum_congr rfl (fun i hi => by
            have hni : ¬ (x i = 1) := by
              have hc := Finset.mem_compl.1 hi
              simpa [hS] using hc
            rcases hpm i with h | h
            · exact absurd h hni
            · exact h)]
          simp [hS]
        have h3 : (Sᶜ.card : ℤ) = 24 - S.card := by
          have h := Finset.card_add_card_compl S
          have h24 : Fintype.card (Fin 24) = 24 := Fintype.card_fin 24
          omega
        rw [h1, h2, h3]; ring
      rw [hsumS] at hsum
      exfalso
      rcases hw with h | h | h | h | h <;> rw [h] at hsum <;> omega

/-! ### The Leech vectors form a lattice -/

theorem one_mem_golayCode : (1 : Word 24) ∈ golayCode := by
  rw [mem_golayCode_iff]; native_decide

lemma zero_word_mem_golayCode : (0 : Word 24) ∈ golayCode := by
  rw [mem_golayCode_iff]; funext i; simp [golaySyndrome, dot]

lemma leech_zero : IsLeech 0 := by
  refine ⟨0, Or.inl rfl, fun i => by simp, ?_, by simp⟩
  have : indWord (fun i => (4 : ℤ) ∣ ((0 : Fin 24 → ℤ) i - 0)) = 1 := by
    funext i; simp [indWord]
  rw [this]; exact one_mem_golayCode

lemma leech_add {x y : Fin 24 → ℤ} (hx : IsLeech x) (hy : IsLeech y) : IsLeech (x + y) := by
  classical
  obtain ⟨m, hm, hpx, hgx, hsx⟩ := hx
  obtain ⟨m', hm', hpy, hgy, hsy⟩ := hy
  set m'' : ℤ := if m = 1 ∧ m' = 1 then 0 else m + m' with hm''
  have hm''v : m'' = 0 ∨ m'' = 1 := by
    rcases hm with rfl | rfl <;> rcases hm' with rfl | rfl <;> simp [hm'']
  refine ⟨m'', hm''v, ?_, ?_, ?_⟩
  · intro i
    have h1 := hpx i; have h2 := hpy i
    simp only [Pi.add_apply]
    rcases hm with rfl | rfl <;> rcases hm' with rfl | rfl <;> simp [hm''] <;> omega
  · have hw : indWord (fun i => (4 : ℤ) ∣ ((x + y) i - m'')) =
        indWord (fun i => (4 : ℤ) ∣ (x i - m)) + indWord (fun i => (4 : ℤ) ∣ (y i - m')) +
          (if m = 1 ∧ m' = 1 then 0 else 1) := by
      funext i
      have h1 := hpx i; have h2 := hpy i
      simp only [indWord, Pi.add_apply]
      rcases hm with rfl | rfl <;> rcases hm' with rfl | rfl <;>
        simp only [hm'', and_self, if_true] <;>
        split_ifs <;> first | rfl | (exfalso; omega)
    rw [hw]
    apply add_mem_golayCode (add_mem_golayCode hgx hgy)
    split_ifs
    · exact zero_word_mem_golayCode
    · exact one_mem_golayCode
  · simp only [Pi.add_apply, sum_add_distrib]
    rcases hm with rfl | rfl <;> rcases hm' with rfl | rfl <;> simp [hm''] <;> omega

lemma leech_neg {x : Fin 24 → ℤ} (hx : IsLeech x) : IsLeech (-x) := by
  classical
  obtain ⟨m, hm, hpx, hgx, hsx⟩ := hx
  refine ⟨m, hm, ?_, ?_, ?_⟩
  · intro i; have h1 := hpx i; simp only [Pi.neg_apply]; rcases hm with rfl | rfl <;> omega
  · have hw : indWord (fun i => (4 : ℤ) ∣ ((-x) i - m)) =
        indWord (fun i => (4 : ℤ) ∣ (x i - m)) + (if m = 1 then 1 else 0) := by
      funext i
      have h1 := hpx i
      simp only [indWord, Pi.neg_apply, Pi.add_apply]
      rcases hm with rfl | rfl <;> split_ifs <;> first | rfl | (exfalso; omega)
    rw [hw]
    apply add_mem_golayCode hgx
    split_ifs
    · exact one_mem_golayCode
    · exact zero_word_mem_golayCode
  · simp only [Pi.neg_apply, sum_neg_distrib]
    rcases hm with rfl | rfl <;> omega

/-- **The Leech lattice** (integral `×√8` scaling) as an additive subgroup of `ℤ²⁴`. -/
def leechLattice : AddSubgroup (Fin 24 → ℤ) where
  carrier := {x | IsLeech x}
  zero_mem' := leech_zero
  add_mem' := leech_add
  neg_mem' := leech_neg

end GLM
