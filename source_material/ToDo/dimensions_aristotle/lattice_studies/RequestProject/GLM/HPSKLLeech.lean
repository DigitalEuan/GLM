import RequestProject.GLM.LeechKissing

/-!
# HPSKL, part 1: the geometry of the Leech-derived state codebook

The HPSKL v0 brief (`HPSKL.txt`) proposes the quantum codebook
`|ψ_x⟩ = x / ‖x‖`, one state per antipodal pair `±x` of minimal Leech vectors.
This file pins down, exactly, which overlaps `|⟨ψ_x|ψ_y⟩|` occur, and compares the GLM's own
Golay codewords used as real-amplitude ("phase") states.

We work in the integral `×√8` scaling of `Leech.lean`, where minimal vectors have
`‖x‖² = 32`, so `⟨ψ_x|ψ_y⟩ = ⟪x, y⟫ / 32`.

* `GLM.leech_normSq_mod16` : every Leech vector has `‖x‖² ≡ 0 (mod 16)`.
* `GLM.leech_inner_dvd8` : inner products of Leech vectors are multiples of `8`.
* `GLM.leech_min_inner_cases` : for two minimal vectors, `⟪x, y⟫ ∈ {±32, ±16, ±8, 0}`, with
  `±32` exactly when `y = ±x`.  Hence the 98,280 HPSKL states have pairwise overlaps in
  `{0, 1/4, 1/2}` and pairwise fidelities `|⟨ψ_x|ψ_y⟩|² ≤ 1/4`.
* `GLM.leech_codebook_large_overlap` : any HPSKL sub-codebook with more than 24 states has two
  states with overlap at least `1/4`.
* `GLM.phase_inner` / `GLM.golay_phase_inner_cases` : the GLM's Golay codewords as `±1`
  amplitude vectors have overlaps in `{±1, ±1/3, 0}`.
* `GLM.phase_add_one` : the complement `c + 1` of a codeword has the opposite amplitude vector,
  so as a quantum state (a ray) it is *the same state*: a real-amplitude encoding of the GLM
  symbols loses one bit.
-/

open Finset

namespace GLM

set_option maxRecDepth 20000

/-- Euclidean inner product of integer vectors. -/
def inner24 (x y : Fin 24 → ℤ) : ℤ := ∑ i, x i * y i

lemma normSq24_sub (x y : Fin 24 → ℤ) :
    normSq24 (x - y) = normSq24 x + normSq24 y - 2 * inner24 x y := by
  unfold normSq24 inner24
  simp only [Pi.sub_apply]
  rw [show (∑ i, x i ^ 2) + (∑ i, y i ^ 2) - 2 * ∑ i, x i * y i =
      ∑ i, (x i ^ 2 + y i ^ 2 - 2 * (x i * y i)) by
    rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, Finset.mul_sum]]
  exact Finset.sum_congr rfl (fun i _ => by ring)

lemma normSq24_add (x y : Fin 24 → ℤ) :
    normSq24 (x + y) = normSq24 x + normSq24 y + 2 * inner24 x y := by
  have h := normSq24_sub x (-y)
  have h1 : normSq24 (-y) = normSq24 y := by unfold normSq24; simp
  have h2 : inner24 x (-y) = - inner24 x y := by unfold inner24; simp
  rw [sub_neg_eq_add] at h
  rw [h, h1, h2]; ring

lemma inner24_comm (x y : Fin 24 → ℤ) : inner24 x y = inner24 y x := by
  unfold inner24; exact Finset.sum_congr rfl (fun i _ => mul_comm _ _)

lemma inner24_self (x : Fin 24 → ℤ) : inner24 x x = normSq24 x := by
  unfold inner24 normSq24; exact Finset.sum_congr rfl (fun i _ => by ring)

/-- The size of the complement of a Golay codeword's support is a multiple of 4. -/
lemma four_dvd_card_compl_golay {p : Fin 24 → Prop} [DecidablePred p]
    (h : indWord p ∈ golayCode) : 4 ∣ (univ.filter (fun i => ¬ p i)).card := by
  have hw := golay_wt_mem h
  rw [hammingNorm_indWord] at hw
  have hc := Finset.card_filter_add_card_filter_not (s := (univ : Finset (Fin 24))) p
  rw [card_univ, Fintype.card_fin] at hc
  omega

/-- **Leech norms are multiples of 16** (in the `×√8` scaling; the lattice is even). -/
theorem leech_normSq_mod16 {x : Fin 24 → ℤ} (hx : IsLeech x) : 16 ∣ normSq24 x := by
  obtain ⟨m, hm, hpar, hgol, hsum⟩ := hx
  have h4 := four_dvd_card_compl_golay hgol
  rcases hm with rfl | rfl
  · -- even type: x i ≡ 0 or 2 (mod 4)
    simp only [sub_zero] at hpar h4
    let g : Fin 24 → ℤ := fun i => if (4 : ℤ) ∣ x i then 0 else 4
    have hg : ∀ i, (16 : ℤ) ∣ x i ^ 2 - g i := by
      intro i
      obtain ⟨z, hz⟩ := hpar i
      by_cases h : (4 : ℤ) ∣ x i
      · obtain ⟨w, hw⟩ := h
        simp only [g, if_pos (show (4:ℤ) ∣ x i from ⟨w, hw⟩)]
        exact ⟨w ^ 2, by rw [hw]; ring⟩
      · simp only [g, if_neg h]
        have hzodd : ¬ (2 : ℤ) ∣ z := by
          rintro ⟨w, rfl⟩; exact h ⟨w, by linarith⟩
        obtain ⟨w, hw⟩ : ∃ w, z = 2 * w + 1 := by
          rcases Int.emod_two_eq_zero_or_one z with h0 | h1
          · exact absurd (Int.dvd_of_emod_eq_zero h0) hzodd
          · exact ⟨z / 2, by omega⟩
        exact ⟨w ^ 2 + w, by rw [hz, hw]; ring⟩
    have hsumg : ∑ i, g i = 4 * ((univ.filter (fun i => ¬ (4 : ℤ) ∣ x i)).card : ℤ) := by
      simp only [g]
      rw [Finset.sum_ite, Finset.sum_const_zero, zero_add, Finset.sum_const, nsmul_eq_mul]
      ring
    have hd : (16 : ℤ) ∣ normSq24 x - ∑ i, g i := by
      unfold normSq24; rw [← Finset.sum_sub_distrib]; exact Finset.dvd_sum (fun i _ => hg i)
    obtain ⟨k, hk⟩ := h4
    have : (16 : ℤ) ∣ ∑ i, g i := ⟨k, by rw [hsumg, hk]; push_cast; ring⟩
    have := dvd_add hd this
    simpa using this
  · -- odd type
    let g : Fin 24 → ℤ := fun i => if (4 : ℤ) ∣ x i - 1 then 2 * x i - 1 else -2 * x i - 1
    have hg : ∀ i, (16 : ℤ) ∣ x i ^ 2 - g i := by
      intro i
      by_cases h : (4 : ℤ) ∣ x i - 1
      · obtain ⟨w, hw⟩ := h
        simp only [g, if_pos (show (4:ℤ) ∣ x i - 1 from ⟨w, hw⟩)]
        exact ⟨w ^ 2, by
          have : x i = 4 * w + 1 := by linarith
          rw [this]; ring⟩
      · simp only [g, if_neg h]
        obtain ⟨z, hz⟩ := hpar i
        have h' : (4 : ℤ) ∣ x i + 1 := by
          have : ¬ (2 : ℤ) ∣ z := by rintro ⟨w, rfl⟩; exact h ⟨w, by linarith⟩
          obtain ⟨w, hw⟩ : ∃ w, z = 2 * w + 1 := by
            rcases Int.emod_two_eq_zero_or_one z with h0 | h1
            · exact absurd (Int.dvd_of_emod_eq_zero h0) this
            · exact ⟨z / 2, by omega⟩
          exact ⟨w + 1, by linarith⟩
        obtain ⟨w, hw⟩ := h'
        exact ⟨w ^ 2, by
          have : x i = 4 * w - 1 := by linarith
          rw [this]; ring⟩
    have hd : (16 : ℤ) ∣ normSq24 x - ∑ i, g i := by
      unfold normSq24; rw [← Finset.sum_sub_distrib]; exact Finset.dvd_sum (fun i _ => hg i)
    -- ∑ g = 2 ∑ x - 4 ∑_{Sᶜ} x - 24
    set Sc := univ.filter (fun i : Fin 24 => ¬ (4 : ℤ) ∣ x i - 1) with hSc
    have hsplit : ∑ i, g i = 2 * (∑ i, x i) - 4 * (∑ i ∈ Sc, (x i + 1)) + 4 * (Sc.card : ℤ) - 24 := by
      have e1 : ∑ i, g i = ∑ i, (2 * x i - 1) - ∑ i ∈ Sc, 4 * x i := by
        have : ∀ i, g i = (2 * x i - 1) - (if ¬ (4 : ℤ) ∣ x i - 1 then 4 * x i else 0) := by
          intro i; simp only [g]; split_ifs <;> ring
        rw [Finset.sum_congr rfl (fun i _ => this i), Finset.sum_sub_distrib, ← Finset.sum_filter]
      rw [e1, Finset.sum_sub_distrib, ← Finset.mul_sum, Finset.sum_const, card_univ,
        Fintype.card_fin, Finset.sum_add_distrib, Finset.sum_const, ← Finset.mul_sum]
      simp; ring
    have hc1 : (4 : ℤ) ∣ ∑ i ∈ Sc, (x i + 1) := by
      apply Finset.dvd_sum
      intro i hi
      rw [hSc, mem_filter] at hi
      obtain ⟨z, hz⟩ := hpar i
      have : ¬ (2 : ℤ) ∣ z := by rintro ⟨w, rfl⟩; exact hi.2 ⟨w, by linarith⟩
      obtain ⟨w, hw⟩ : ∃ w, z = 2 * w + 1 := by
        rcases Int.emod_two_eq_zero_or_one z with h0 | h1
        · exact absurd (Int.dvd_of_emod_eq_zero h0) this
        · exact ⟨z / 2, by omega⟩
      exact ⟨w + 1, by linarith⟩
    obtain ⟨a, ha⟩ := hc1
    obtain ⟨b, hb⟩ := hsum
    obtain ⟨k, hk⟩ := h4
    have : (16 : ℤ) ∣ ∑ i, g i := ⟨b - a + k - 1, by
      rw [hsplit, ha, hk]; push_cast; linarith⟩
    have := dvd_add hd this
    simpa using this

/-- **Leech inner products are multiples of 8** (in the `×√8` scaling). -/
theorem leech_inner_dvd8 {x y : Fin 24 → ℤ} (hx : IsLeech x) (hy : IsLeech y) :
    8 ∣ inner24 x y := by
  have hxy : IsLeech (x - y) := by
    rw [sub_eq_add_neg]; exact leech_add hx (leech_neg hy)
  obtain ⟨a, ha⟩ := leech_normSq_mod16 hx
  obtain ⟨b, hb⟩ := leech_normSq_mod16 hy
  obtain ⟨c, hc⟩ := leech_normSq_mod16 hxy
  have := normSq24_sub x y
  exact ⟨a + b - c, by linarith⟩

/-- **Overlaps of the HPSKL Leech codebook.**  For two minimal Leech vectors `x, y`
(`‖x‖² = ‖y‖² = 32`), the inner product is one of `-32, -16, -8, 0, 8, 16, 32`; it equals
`32` exactly when `y = x` and `-32` exactly when `y = -x`.  Dividing by 32: two different
HPSKL states have overlap `|⟨ψ_x|ψ_y⟩| ∈ {0, 1/4, 1/2}`. -/
theorem leech_min_inner_cases {x y : Fin 24 → ℤ} (hx : x ∈ leechMinimal) (hy : y ∈ leechMinimal) :
    inner24 x y ∈ ({-32, -16, -8, 0, 8, 16, 32} : Finset ℤ) ∧
    (inner24 x y = 32 ↔ y = x) ∧ (inner24 x y = -32 ↔ y = -x) := by
  rw [mem_leechMinimal_iff] at hx hy
  obtain ⟨hxL, hxn⟩ := hx
  obtain ⟨hyL, hyn⟩ := hy
  have h8 := leech_inner_dvd8 hxL hyL
  have hsub := normSq24_sub x y
  have hadd := normSq24_add x y
  have hneq : y ≠ x → inner24 x y ≤ 16 := by
    intro hne
    have hL : IsLeech (x - y) := by rw [sub_eq_add_neg]; exact leech_add hxL (leech_neg hyL)
    have := leech_min_norm hL (sub_ne_zero.2 (Ne.symm hne))
    linarith
  have hneg : y ≠ -x → -16 ≤ inner24 x y := by
    intro hne
    have hL : IsLeech (x + y) := leech_add hxL hyL
    have hne' : x + y ≠ 0 := by
      intro h; apply hne; rw [eq_neg_iff_add_eq_zero, add_comm]; exact h
    have := leech_min_norm hL hne'
    linarith
  have hself : inner24 x x = 32 := by rw [inner24_self]; exact hxn
  have hnself : inner24 x (-x) = -32 := by unfold inner24 at hself ⊢; simp [hself]
  have hx0 : x ≠ 0 := by rintro rfl; simp [normSq24] at hxn
  have hxnx : x ≠ -x := by
    intro h; apply hx0; funext i; have := congrFun h i; simp only [Pi.neg_apply] at this
    simp only [Pi.zero_apply]; omega
  refine ⟨?_, ⟨fun h => ?_, fun h => by rw [h]; exact hself⟩,
    ⟨fun h => ?_, fun h => by rw [h]; exact hnself⟩⟩
  · by_cases e1 : y = x
    · rw [e1, hself]; simp
    by_cases e2 : y = -x
    · rw [e2, hnself]; simp
    have a1 := hneq e1
    have a2 := hneg e2
    obtain ⟨k, hk⟩ := h8
    have : k = -2 ∨ k = -1 ∨ k = 0 ∨ k = 1 ∨ k = 2 := by omega
    rcases this with rfl | rfl | rfl | rfl | rfl <;> rw [hk] <;> simp
  · by_contra hne; have := hneq hne; omega
  · by_contra hne; have := hneg hne; omega

/-- **Fidelity bound for the HPSKL codebook.**  Two HPSKL states coming from minimal vectors
`x ≠ ±y` have fidelity `|⟨ψ_x|ψ_y⟩|² = ⟪x,y⟫²/32² ≤ 1/4` (equivalently Bures distance
`√(2(1-|⟨ψ_x|ψ_y⟩|)) ≥ 1`), and the fidelity takes only the values `0, 1/16, 1/4`. -/
theorem leech_codebook_fidelity {x y : Fin 24 → ℤ} (hx : x ∈ leechMinimal) (hy : y ∈ leechMinimal)
    (h1 : y ≠ x) (h2 : y ≠ -x) :
    ((inner24 x y : ℚ) / 32) ^ 2 ∈ ({0, 1/16, 1/4} : Finset ℚ) := by
  obtain ⟨hmem, hp, hn⟩ := leech_min_inner_cases hx hy
  have a : inner24 x y ≠ 32 := fun h => h1 (hp.1 h)
  have b : inner24 x y ≠ -32 := fun h => h2 (hn.1 h)
  simp only [mem_insert, mem_singleton] at hmem
  rcases hmem with h | h | h | h | h | h | h <;> first | exact absurd h a | exact absurd h b |
    (rw [h]; norm_num)

/-- **More than 24 HPSKL states force overlap `≥ 1/4`.**  If `S` is a set of minimal Leech
vectors containing no antipodal pair and `|S| > 24`, then two members of `S` have
`|⟪x, y⟫| ≥ 8`, i.e. overlap `|⟨ψ_x|ψ_y⟩| ≥ 1/4` (fidelity `≥ 1/16`).  (Pairwise
orthogonal nonzero vectors in `ℝ²⁴` number at most 24.) -/
theorem leech_codebook_large_overlap (S : Finset (Fin 24 → ℤ)) (hS : S ⊆ leechMinimal)
    (hcard : 24 < S.card) :
    ∃ x ∈ S, ∃ y ∈ S, x ≠ y ∧ inner24 x y ≠ 0 := by
  by_contra hcon
  push_neg at hcon
  let v : S → EuclideanSpace ℝ (Fin 24) := fun x => WithLp.toLp 2 (fun i => ((x.1 i : ℤ) : ℝ))
  have hv0 : ∀ i, v i ≠ 0 := by
    intro x hx
    have hm := (mem_leechMinimal_iff _).1 (hS x.2)
    have h0 : x.1 = 0 := by
      funext i
      have := congrArg (fun w : EuclideanSpace ℝ (Fin 24) => w i) hx
      simp [v] at this
      simpa using this
    rw [h0] at hm; simp [normSq24] at hm
  have horth : Pairwise fun i j => inner ℝ (v i) (v j) = 0 := by
    intro x y hxy
    have hne : x.1 ≠ y.1 := fun h => hxy (Subtype.ext h)
    have := hcon x.1 x.2 y.1 y.2 hne
    simp only [v, EuclideanSpace.inner_eq_star_dotProduct]
    unfold inner24 at this
    simp only [dotProduct, star_trivial]
    have : ((∑ i, x.1 i * y.1 i : ℤ) : ℝ) = 0 := by rw [this]; simp
    push_cast at this
    rw [← this]
    exact Finset.sum_congr rfl (fun i _ => by simp [mul_comm])
  have hli := linearIndependent_of_ne_zero_of_inner_eq_zero hv0 horth
  have := hli.fintype_card_le_finrank
  simp only [Fintype.card_coe, finrank_euclideanSpace, Fintype.card_fin] at this
  omega

/-! ### The GLM symbols as real-amplitude ("phase") states -/

/-- The `±1` amplitude vector of a word: `+1` where the bit is 0, `-1` where it is 1. -/
def phase (c : Word 24) : Fin 24 → ℤ := fun i => 1 - 2 * ((c i).val : ℤ)

lemma phase_mul_phase (a b : ZMod 2) :
    (1 - 2 * (a.val : ℤ)) * (1 - 2 * (b.val : ℤ)) = 1 - 2 * (if a ≠ b then 1 else 0) := by
  fin_cases a <;> fin_cases b <;> decide

/-- **Overlap of phase states.**  `⟪phase c, phase c'⟫ = 24 - 2 d(c, c')`. -/
theorem phase_inner (c c' : Word 24) :
    inner24 (phase c) (phase c') = 24 - 2 * (hammingDist c c' : ℤ) := by
  unfold inner24 phase hammingDist
  simp only [phase_mul_phase, Finset.sum_sub_distrib, Finset.sum_const, card_univ,
    Fintype.card_fin, ← Finset.mul_sum]
  rw [Finset.sum_boole]
  simp

lemma phase_sq (c : Word 24) (i : Fin 24) : (phase c i) ^ 2 = 1 := by
  unfold phase; generalize c i = a; fin_cases a <;> decide

lemma phase_add (c r : Word 24) (i : Fin 24) : phase (c + r) i = phase c i * phase r i := by
  unfold phase; simp only [Pi.add_apply]
  generalize c i = a; generalize r i = b
  fin_cases a <;> fin_cases b <;> decide

/-- **The complement has the opposite phase vector.**  Since `1 ∈ golayCode`, every GLM codeword
`c` has a partner `c + 1` whose amplitude vector is `-phase c`; as quantum states (rays) the two
coincide, so a real-amplitude quantum encoding of the 4096 GLM symbols carries at most 2048
distinguishable rays. -/
theorem phase_add_one (c : Word 24) : phase (c + 1) = - phase c := by
  funext i
  simp only [phase, Pi.add_apply, Pi.one_apply, Pi.neg_apply]
  generalize c i = a
  fin_cases a <;> decide

/-- **Overlaps of the GLM phase codebook.**  For Golay codewords, `⟪phase c, phase c'⟫` is one of
`24, 8, 0, -8, -24`: overlaps `1, 1/3, 0, 1/3, 1`.  The value `±24` occurs only for `c' = c` and
`c' = c + 1`. -/
theorem golay_phase_inner_cases {c c' : Word 24} (hc : c ∈ golayCode) (hc' : c' ∈ golayCode) :
    inner24 (phase c) (phase c') ∈ ({24, 8, 0, -8, -24} : Finset ℤ) ∧
    (c' ≠ c → c' ≠ c + 1 → |inner24 (phase c) (phase c')| ≤ 8) := by
  have hsum : c + c' ∈ golayCode := add_mem_golayCode hc hc'
  have hd : hammingDist c c' = hammingNorm (c + c') := by
    rw [hammingDist_eq_hammingNorm]
    congr 1; funext j
    simp only [Pi.sub_apply, Pi.add_apply]
    generalize c j = a; generalize c' j = b
    fin_cases a <;> fin_cases b <;> decide
  have hw := golay_wt_mem hsum
  rw [phase_inner, hd]
  refine ⟨by rcases hw with h | h | h | h | h <;> rw [h] <;> decide, fun h1 h2 => ?_⟩
  have h0 : hammingNorm (c + c') ≠ 0 := by
    intro h; apply h1
    have := hammingNorm_eq_zero.1 h
    exact (add_eq_zero_iff_eq.1 this).symm
  have h24 : hammingNorm (c + c') ≠ 24 := by
    intro h; apply h2
    have hall : ∀ j, (c + c') j ≠ 0 := by
      intro j hj
      have : hammingNorm (c + c') < 24 := by
        unfold hammingNorm
        calc (univ.filter fun i => (c + c') i ≠ 0).card
            < (univ : Finset (Fin 24)).card := by
              apply Finset.card_lt_card
              refine ⟨Finset.filter_subset _ _, fun hsub => ?_⟩
              have := hsub (mem_univ j); simp only [mem_filter, mem_univ, true_and] at this
              exact this hj
          _ = 24 := by simp
      omega
    funext j
    have := hall j
    simp only [Pi.add_apply, Pi.one_apply] at this ⊢
    have key : ∀ a b : ZMod 2, a + b ≠ 0 → b = a + 1 := by decide
    exact key _ _ this
  rcases hw with h | h | h | h | h
  · exact absurd h h0
  all_goals first | exact absurd h h24 | (rw [h]; norm_num)

end GLM
