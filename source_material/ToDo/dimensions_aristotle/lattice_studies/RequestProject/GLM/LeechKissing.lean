import RequestProject.GLM.Leech

/-!
# The kissing number of the Leech lattice: exactly 196,560 minimal vectors

`golay_leech_certify.py` (Part 7) exhibits 196,560 distinct norm-4 vectors and then appeals
to the theta series and the uniqueness of the Leech lattice to conclude that there are no
others.  Here the count is proved directly: the Leech vectors of (integral-scale) norm 32
are **exactly** the three classical shape families

* type A: `(±4, ±4, 0²²)` — `C(24,2) · 4 = 1104` vectors,
* type B: `(±2)⁸` on an octad, with an even number of minus signs — `759 · 128 = 97152`,
* type C: `(∓3, ±1²³)` built from a coordinate and a Golay codeword — `24 · 4096 = 98304`,

and they are pairwise distinct, so there are `1104 + 97152 + 98304 = 196560` of them
(`GLM.leech_kissing`).  Together with `GLM.leech_min_norm` this says: every lattice point
has exactly 196,560 nearest neighbours.
-/

open Finset

namespace GLM

set_option maxRecDepth 20000

/-! ### Small arithmetic helpers -/

lemma zmod2_cases (a : ZMod 2) : a = 0 ∨ a = 1 := by fin_cases a <;> simp

lemma zmod2_val_cases (a : ZMod 2) :
    ((a.val : ℤ) = 0 ∧ a = 0) ∨ ((a.val : ℤ) = 1 ∧ a = 1) := by
  rcases zmod2_cases a with h | h
  · simp [h]
  · right; exact ⟨by simp [h, ZMod.val_one], h⟩

lemma sum_val_eq_hammingNorm (c : Word 24) : (∑ k, ((c k).val : ℤ)) = hammingNorm c := by
  unfold hammingNorm
  rw [card_filter]; push_cast
  apply sum_congr rfl; intro k _
  rcases zmod2_cases (c k) with h | h <;> simp [h]; rfl

lemma sum_mul_ite_special (f : Fin 24 → ℤ) (i0 : Fin 24) (a : ℤ) :
    ∑ k, f k * (if k = i0 then a else 1) = ∑ k, f k + (a - 1) * f i0 := by
  have : ∀ k, f k * (if k = i0 then a else 1) = f k + (if k = i0 then (a - 1) * f k else 0) := by
    intro k; split_ifs <;> ring
  simp only [this, sum_add_distrib, sum_ite_eq', mem_univ, if_true]

lemma sq_ge_of_dvd_ne {d x : ℤ} (h : d ∣ x) (hx : x ≠ 0) : d ^ 2 ≤ x ^ 2 := by
  obtain ⟨k, rfl⟩ := h
  have hk : k ≠ 0 := by rintro rfl; simp at hx
  have : 1 ≤ k ^ 2 := by
    have := Int.one_le_abs hk; nlinarith [sq_abs k]
  nlinarith [sq_nonneg d]

lemma sq_ge_nine_of_odd {x : ℤ} (h : (2 : ℤ) ∣ (x - 1)) (h1 : x ^ 2 ≠ 1) : 9 ≤ x ^ 2 := by
  have : x ≠ 1 := by rintro rfl; simp at h1
  have : x ≠ -1 := by rintro rfl; simp at h1
  have : x ≤ -3 ∨ 3 ≤ x := by omega
  rcases this with h | h <;> nlinarith

/-! ### The three shape families -/

/-- `±4` according to a sign bit. -/
def sgn4 (s : Bool) : ℤ := if s then 4 else -4

/-- Type A: `±4` at coordinates `i` and `j`, zero elsewhere. -/
def minA (q : (Fin 24 × Fin 24) × (Bool × Bool)) : Fin 24 → ℤ := fun k =>
  (if k = q.1.1 then sgn4 q.2.1 else 0) + (if k = q.1.2 then sgn4 q.2.2 else 0)

/-- Type B: `±2` on the support of the octad `c`, minus exactly on `T`. -/
def minB (p : (_ : Word 24) × Finset (Fin 24)) : Fin 24 → ℤ := fun k =>
  (if k ∈ p.2 then -2 else 2) * ((p.1 k).val : ℤ)

/-- Type C: `(∓3, ±1²³)` — special coordinate `i0`, Golay word `c`. -/
def minC (p : Fin 24 × Word 24) : Fin 24 → ℤ := fun k =>
  (2 * ((p.2 k).val : ℤ) - 1) * (if k = p.1 then -3 else 1)

/-- Parameters of type A (unordered pairs, written `i < j`). -/
def parA : Finset ((Fin 24 × Fin 24) × (Bool × Bool)) :=
  (univ.filter (fun ij : Fin 24 × Fin 24 => ij.1 < ij.2)) ×ˢ univ

/-- Parameters of type B (octad, even subset of its support). -/
def parB : Finset ((_ : Word 24) × Finset (Fin 24)) :=
  golayOctads.sigma (fun c => (supp c).powerset.filter (fun T => Even T.card))

/-- Parameters of type C (coordinate, Golay codeword). -/
def parC : Finset (Fin 24 × Word 24) := univ ×ˢ golayCode

/-- The 196,560 minimal vectors. -/
noncomputable def leechMinimal : Finset (Fin 24 → ℤ) :=
  parA.image minA ∪ parB.image minB ∪ parC.image minC

/-! ### Every family member is a Leech vector of norm 32 -/

lemma minA_isLeech {q : (Fin 24 × Fin 24) × (Bool × Bool)} (hq : q.1.1 ≠ q.1.2) :
    IsLeech (minA q) ∧ normSq24 (minA q) = 32 := by
  obtain ⟨⟨i, j⟩, s, t⟩ := q
  simp only at hq
  have hs : ∀ b : Bool, sgn4 b = 4 ∨ sgn4 b = -4 := by intro b; cases b <;> simp [sgn4]
  refine ⟨⟨0, Or.inl rfl, ?_, ?_, ?_⟩, ?_⟩
  · intro k; unfold minA; simp only [sub_zero]
    rcases hs s with h1 | h1 <;> rcases hs t with h2 | h2 <;> rw [h1, h2] <;> split_ifs <;> decide
  · have : indWord (fun k => (4 : ℤ) ∣ (minA ((i, j), s, t) k - 0)) = 1 := by
      funext k; unfold indWord minA; simp only [sub_zero]
      rw [if_pos]; · rfl
      rcases hs s with h1 | h1 <;> rcases hs t with h2 | h2 <;> rw [h1, h2] <;> split_ifs <;> decide
    rw [this]; exact one_mem_golayCode
  · unfold minA
    simp only [sum_add_distrib, sum_ite_eq', mem_univ, if_true, mul_zero, sub_zero]
    rcases hs s with h1 | h1 <;> rcases hs t with h2 | h2 <;> rw [h1, h2] <;> decide
  · unfold normSq24 minA
    have : ∀ k : Fin 24, ((if k = i then sgn4 s else 0) + (if k = j then sgn4 t else 0)) ^ 2
        = (if k = i then 16 else 0) + (if k = j then 16 else 0) := by
      intro k
      by_cases hi : k = i <;> by_cases hj : k = j
      · exact absurd (hi.symm.trans hj) hq
      · subst hi; simp only [hq, if_true, if_false, add_zero]
        rcases hs s with h | h <;> rw [h] <;> norm_num
      · subst hj; simp only [Ne.symm hq, if_true, if_false, zero_add]
        rcases hs t with h | h <;> rw [h] <;> norm_num
      · simp [hi, hj]
    simp only [this, sum_add_distrib, sum_ite_eq', mem_univ, if_true]
    norm_num

lemma sum_minB {p : (_ : Word 24) × Finset (Fin 24)} (hc : p.1 ∈ golayOctads)
    (hT : p.2 ⊆ supp p.1) : ∑ k, minB p k = 16 - 4 * p.2.card := by
  obtain ⟨c, T⟩ := p
  simp only at hc hT ⊢
  have h8 : hammingNorm c = 8 := (mem_filter.1 hc).2
  have hsum := sum_val_eq_hammingNorm c
  have : ∀ k, minB ⟨c, T⟩ k = 2 * ((c k).val : ℤ) - (if k ∈ T then 4 * ((c k).val : ℤ) else 0) := by
    intro k; unfold minB; simp only; split_ifs <;> ring
  simp only [this, sum_sub_distrib, ← mul_sum, hsum, h8]
  rw [← sum_filter, filter_mem_eq_inter, univ_inter]
  have h1 : ∀ k ∈ T, 4 * ((c k).val : ℤ) = 4 := by
    intro k hk
    have := hT hk
    simp only [supp, mem_filter, mem_univ, true_and] at this
    rcases zmod2_val_cases (c k) with ⟨h, h'⟩ | ⟨h, h'⟩
    · exact absurd h' this
    · rw [h]; ring
  rw [sum_congr rfl h1, sum_const, nsmul_eq_mul]
  push_cast; ring

lemma minB_isLeech {p : (_ : Word 24) × Finset (Fin 24)} (hc : p.1 ∈ golayOctads)
    (hT : p.2 ⊆ supp p.1) (he : Even p.2.card) :
    IsLeech (minB p) ∧ normSq24 (minB p) = 32 := by
  have hs := sum_minB hc hT
  obtain ⟨c, T⟩ := p
  simp only at hc hT he hs ⊢
  have hcg : c ∈ golayCode := (mem_filter.1 hc).1
  have h8 : hammingNorm c = 8 := (mem_filter.1 hc).2
  have hv := fun k => zmod2_val_cases (c k)
  refine ⟨⟨0, Or.inl rfl, ?_, ?_, ?_⟩, ?_⟩
  · intro k; unfold minB; simp only [sub_zero]
    exact Dvd.dvd.mul_right (by split_ifs <;> decide) _
  · have : indWord (fun k => (4 : ℤ) ∣ (minB ⟨c, T⟩ k - 0)) = c + 1 := by
      funext k; unfold indWord minB; simp only [sub_zero, Pi.add_apply, Pi.one_apply]
      rcases hv k with ⟨h, h'⟩ | ⟨h, h'⟩ <;> rw [h, h'] <;> split_ifs <;>
        first | rfl | (exfalso; revert ‹_›; decide)
    rw [this]; exact add_mem_golayCode hcg one_mem_golayCode
  · rw [hs]; obtain ⟨r, hr⟩ := he; rw [hr]; push_cast; omega
  · unfold normSq24 minB
    have : ∀ k, ((if k ∈ T then -2 else 2) * ((c k).val : ℤ)) ^ 2 = 4 * ((c k).val : ℤ) := by
      intro k; rcases hv k with ⟨h, _⟩ | ⟨h, _⟩ <;> rw [h] <;> split_ifs <;> norm_num
    simp only [this, ← mul_sum, sum_val_eq_hammingNorm, h8]; norm_num

lemma minC_isLeech {p : Fin 24 × Word 24} (hc : p.2 ∈ golayCode) :
    IsLeech (minC p) ∧ normSq24 (minC p) = 32 := by
  have hw := golay_wt_mem hc
  have hsum := sum_val_eq_hammingNorm p.2
  have hv := fun k => zmod2_val_cases (p.2 k)
  refine ⟨⟨1, Or.inr rfl, ?_, ?_, ?_⟩, ?_⟩
  · intro k; unfold minC
    rcases hv k with ⟨h, _⟩ | ⟨h, _⟩ <;> rw [h] <;> split_ifs <;> decide
  · have : indWord (fun k => (4 : ℤ) ∣ (minC p k - 1)) = p.2 := by
      funext k; unfold indWord minC; dsimp only
      rcases hv k with ⟨h, h'⟩ | ⟨h, h'⟩ <;> rw [h, h'] <;> by_cases hk : k = p.1 <;>
        simp only [hk, if_true, if_false] <;> decide
    rw [this]; exact hc
  · unfold minC
    rw [sum_mul_ite_special]
    simp only [sum_sub_distrib, ← mul_sum, sum_const, card_univ, Fintype.card_fin, hsum]
    rcases hv p.1 with ⟨h, _⟩ | ⟨h, _⟩ <;> rw [h] <;>
      rcases hw with h' | h' | h' | h' | h' <;> rw [h'] <;> decide
  · unfold normSq24 minC
    have : ∀ k, ((2 * ((p.2 k).val : ℤ) - 1) * (if k = p.1 then -3 else 1)) ^ 2
        = 1 * (if k = p.1 then 9 else 1) := by
      intro k; rcases hv k with ⟨h, _⟩ | ⟨h, _⟩ <;> rw [h] <;> split_ifs <;> decide
    simp only [this]
    rw [sum_mul_ite_special]; simp

/-! ### Every Leech vector of norm 32 is in one of the families -/

lemma leech_norm32_odd {x : Fin 24 → ℤ} (hpar : ∀ i, (2 : ℤ) ∣ (x i - 1))
    (hgol : indWord (fun i => (4 : ℤ) ∣ (x i - 1)) ∈ golayCode) (hn : normSq24 x = 32) :
    x ∈ parC.image minC := by
  classical
  set f : Fin 24 → ℤ := fun i => x i ^ 2 - 1 with hf
  have hf0 : ∀ i, 0 ≤ f i := by
    intro i
    have : x i ≠ 0 := by have := hpar i; omega
    have := sq_ge_of_dvd_ne (d := 1) (one_dvd _) this
    simp only [hf]; linarith
  have hsumf : ∑ i, f i = 8 := by
    simp only [hf, sum_sub_distrib, sum_const, card_univ, Fintype.card_fin]
    unfold normSq24 at hn; rw [hn]; norm_num
  obtain ⟨i0, hi0⟩ : ∃ i0, f i0 ≠ 0 := by
    by_contra h; push_neg at h
    rw [sum_eq_zero (fun i _ => h i)] at hsumf; norm_num at hsumf
  have hbig : ∀ i, f i ≠ 0 → 8 ≤ f i := by
    intro i hi
    have : x i ^ 2 ≠ 1 := by intro h; apply hi; simp [hf, h]
    have := sq_ge_nine_of_odd (hpar i) this
    simp only [hf]; linarith
  have hother : ∀ k, k ≠ i0 → f k = 0 := by
    intro k hk
    by_contra hne
    have h2 := sum_le_sum_of_subset_of_nonneg (subset_univ {i0, k}) (fun i _ _ => hf0 i)
    rw [sum_pair (Ne.symm hk)] at h2
    have := hbig i0 hi0; have := hbig k hne
    linarith
  have hfi0 : f i0 = 8 := by
    rw [← hsumf, sum_eq_single i0 (fun k _ hk => hother k hk) (by simp)]
  have hx0 : x i0 = 3 ∨ x i0 = -3 := by
    have : (x i0 - 3) * (x i0 + 3) = 0 := by simp only [hf] at hfi0; nlinarith
    rcases mul_eq_zero.1 this with h | h
    · left; linarith
    · right; linarith
  have hxk : ∀ k, k ≠ i0 → x k = 1 ∨ x k = -1 := by
    intro k hk
    have h := hother k hk
    have : (x k - 1) * (x k + 1) = 0 := by simp only [hf] at h; nlinarith
    rcases mul_eq_zero.1 this with h | h
    · left; linarith
    · right; linarith
  refine mem_image.2 ⟨(i0, indWord (fun i => (4 : ℤ) ∣ (x i - 1))),
    mem_product.2 ⟨mem_univ _, hgol⟩, ?_⟩
  funext k
  unfold minC indWord
  dsimp only
  by_cases hk : k = i0
  · subst hk
    rcases hx0 with h | h <;> (rw [h]; simp <;> decide)
  · rcases hxk k hk with h | h <;> (rw [h]; simp [hk] <;> decide)

lemma minA_mem_of_pair {x : Fin 24 → ℤ} {a b : Fin 24} (hab : a < b)
    (ha : x a = 4 ∨ x a = -4) (hb : x b = 4 ∨ x b = -4) (hz : ∀ k, k ≠ a → k ≠ b → x k = 0) :
    x ∈ parA.image minA := by
  refine mem_image.2 ⟨((a, b), (decide (0 < x a), decide (0 < x b))), ?_, ?_⟩
  · simp [parA, hab]
  · funext k
    unfold minA sgn4
    dsimp only
    by_cases hka : k = a
    · subst hka
      simp only [if_true, ne_of_lt hab, if_false, add_zero]
      rcases ha with h | h <;> rw [h] <;> decide
    · by_cases hkb : k = b
      · subst hkb
        simp only [hka, if_true, if_false, zero_add]
        rcases hb with h | h <;> rw [h] <;> decide
      · simp [hka, hkb, hz k hka hkb]

lemma leech_norm32_div4 {x : Fin 24 → ℤ} (h4 : ∀ i, (4 : ℤ) ∣ x i) (hn : normSq24 x = 32) :
    x ∈ parA.image minA := by
  classical
  set N := univ.filter (fun i => x i ≠ 0) with hN
  have hbig : ∀ i ∈ N, 16 ≤ x i ^ 2 := by
    intro i hi
    have := sq_ge_of_dvd_ne (d := 4) (h4 i) (mem_filter.1 hi).2
    linarith
  have hsumN : ∑ i ∈ N, x i ^ 2 = 32 := by
    rw [← hn, normSq24]
    apply sum_subset (subset_univ N)
    intro i _ hi
    simp only [hN, mem_filter, mem_univ, true_and, not_not] at hi
    simp [hi]
  have hcard : N.card ≤ 2 := by
    have : ∑ i ∈ N, (16 : ℤ) ≤ ∑ i ∈ N, x i ^ 2 := sum_le_sum hbig
    rw [sum_const, hsumN, nsmul_eq_mul] at this
    have : (N.card : ℤ) ≤ 2 := by linarith
    omega
  have hzero : ∀ k, k ∉ N → x k = 0 := by
    intro k hk; simpa [hN] using hk
  interval_cases hc : N.card
  · rw [card_eq_zero.1 hc, sum_empty] at hsumN; norm_num at hsumN
  · obtain ⟨a, ha⟩ := card_eq_one.1 hc
    rw [ha, sum_singleton] at hsumN
    obtain ⟨k, hk⟩ := h4 a
    rw [hk] at hsumN
    have : k ^ 2 = 2 := by nlinarith
    have : k ≤ 1 ∨ 2 ≤ k := by omega
    rcases this with h | h
    · have : -1 ≤ k ∨ k ≤ -2 := by omega
      rcases this with h' | h' <;> nlinarith
    · nlinarith
  · obtain ⟨a, b, hab, hNab⟩ := card_eq_two.1 hc
    rw [hNab, sum_pair hab] at hsumN
    have ha16 := hbig a (by rw [hNab]; simp)
    have hb16 := hbig b (by rw [hNab]; simp)
    have hsq : ∀ v : ℤ, v ^ 2 = 16 → v = 4 ∨ v = -4 := by
      intro v hv
      have : (v - 4) * (v + 4) = 0 := by nlinarith
      rcases mul_eq_zero.1 this with h | h
      · left; linarith
      · right; linarith
    have ha := hsq (x a) (by linarith)
    have hb := hsq (x b) (by linarith)
    have hz : ∀ k, k ≠ a → k ≠ b → x k = 0 := by
      intro k hka hkb; apply hzero; rw [hNab]; simp [hka, hkb]
    rcases lt_or_gt_of_ne hab with h | h
    · exact minA_mem_of_pair h ha hb hz
    · exact minA_mem_of_pair h hb ha (fun k h1 h2 => hz k h2 h1)

lemma leech_norm32_octad {x : Fin 24 → ℤ} (hpar : ∀ i, (2 : ℤ) ∣ x i)
    (hgol : indWord (fun i => (4 : ℤ) ∣ x i) ∈ golayCode) (hsum : (8 : ℤ) ∣ ∑ i, x i)
    (hn : normSq24 x = 32) (h4 : ¬ ∀ i, (4 : ℤ) ∣ x i) :
    x ∈ parB.image minB := by
  classical
  set T' := univ.filter (fun i => ¬ (4 : ℤ) ∣ x i) with hT'
  have hw := golay_wt_mem hgol
  rw [hammingNorm_indWord] at hw
  have hsplit := card_filter_add_card_filter_not (s := (univ : Finset (Fin 24)))
    (fun i => (4 : ℤ) ∣ x i)
  rw [card_univ, Fintype.card_fin] at hsplit
  have hbig : ∀ i ∈ T', 4 ≤ x i ^ 2 := by
    intro i hi
    have hne : x i ≠ 0 := by
      intro h0; simp only [hT', mem_filter, mem_univ, true_and] at hi; rw [h0] at hi; simp at hi
    have := sq_ge_of_dvd_ne (d := 2) (hpar i) hne
    linarith
  have hnorm := hn
  unfold normSq24 at hnorm
  rw [← sum_filter_add_sum_filter_not univ (fun i => ¬ (4 : ℤ) ∣ x i)] at hnorm
  simp only [not_not] at hnorm
  have hrest : 0 ≤ ∑ i ∈ univ.filter (fun i => (4 : ℤ) ∣ x i), x i ^ 2 :=
    sum_nonneg (fun i _ => sq_nonneg _)
  have hT'sum : 4 * (T'.card : ℤ) ≤ ∑ i ∈ T', x i ^ 2 := by
    have := sum_le_sum hbig; rw [sum_const, nsmul_eq_mul] at this; linarith
  have hT'8 : T'.card = 8 := by
    have hpos : T'.card ≠ 0 := by
      intro h0; apply h4; intro i
      by_contra hi
      have : i ∈ T' := by simp [hT', hi]
      rw [card_eq_zero.1 h0] at this; simp at this
    have hle : (T'.card : ℤ) ≤ 8 := by linarith
    have : T'.card = 24 - (univ.filter (fun i => (4 : ℤ) ∣ x i)).card := by
      simp only [hT']; omega
    rcases hw with h | h | h | h | h <;> omega
  have hsT' : ∑ i ∈ T', x i ^ 2 = 32 := by rw [hT'8] at hT'sum; push_cast at hT'sum; linarith
  have hoff : ∀ i, (4 : ℤ) ∣ x i → x i = 0 := by
    have h0 : ∑ i ∈ univ.filter (fun i => (4 : ℤ) ∣ x i), x i ^ 2 = 0 := by linarith
    intro i hi
    have := (sum_eq_zero_iff_of_nonneg (fun i _ => sq_nonneg (x i))).1 h0 i (by simp [hi])
    exact pow_eq_zero_iff (n := 2) (by norm_num) |>.1 this
  have hon : ∀ i ∈ T', x i = 2 ∨ x i = -2 := by
    have h0 : ∑ i ∈ T', (x i ^ 2 - 4) = 0 := by
      rw [sum_sub_distrib, hsT', sum_const, hT'8]; norm_num
    intro i hi
    have := (sum_eq_zero_iff_of_nonneg (fun i hi => by linarith [hbig i hi])).1 h0 i hi
    have : (x i - 2) * (x i + 2) = 0 := by nlinarith
    rcases mul_eq_zero.1 this with h | h
    · left; linarith
    · right; linarith
  set c : Word 24 := indWord (fun i => ¬ (4 : ℤ) ∣ x i) with hc
  have hc1 : c = indWord (fun i => (4 : ℤ) ∣ x i) + 1 := by
    funext i; simp only [hc, indWord, Pi.add_apply, Pi.one_apply]
    split_ifs <;> rfl
  have hcg : c ∈ golayCode := by rw [hc1]; exact add_mem_golayCode hgol one_mem_golayCode
  have hsupp : supp c = T' := by
    ext i; simp only [supp, hc, indWord, hT', mem_filter, mem_univ, true_and]
    split_ifs with h <;> simp [h]
  have hco : c ∈ golayOctads := by
    refine mem_filter.2 ⟨hcg, ?_⟩
    rw [← card_supp, hsupp, hT'8]
  set T := univ.filter (fun i => x i = -2) with hT
  have hTs : T ⊆ supp c := by
    intro i hi
    rw [hsupp]
    simp only [hT, mem_filter, mem_univ, true_and] at hi
    simp only [hT', mem_filter, mem_univ, true_and, hi]
    decide
  have hxeq : minB ⟨c, T⟩ = x := by
    funext i
    unfold minB
    dsimp only
    by_cases hi : (4 : ℤ) ∣ x i
    · have hci : c i = 0 := by simp [hc, indWord, hi]
      rw [hci, hoff i hi]; simp
    · have hci : c i = 1 := by simp [hc, indWord, hi]
      have hiT' : i ∈ T' := by simp [hT', hi]
      rw [hci]
      rcases hon i hiT' with h | h
      · have : i ∉ T := by simp [hT, h]
        rw [if_neg this, h]; rfl
      · have : i ∈ T := by simp [hT, h]
        rw [if_pos this, h]; rfl
  have heven : Even T.card := by
    have hs := sum_minB (p := ⟨c, T⟩) hco hTs
    simp only at hs
    rw [hxeq] at hs
    rw [hs] at hsum
    refine ⟨T.card / 2, ?_⟩
    omega
  exact mem_image.2 ⟨⟨c, T⟩, mem_sigma.2 ⟨hco, mem_filter.2 ⟨mem_powerset.2 hTs, heven⟩⟩, hxeq⟩

lemma leech_norm32_even {x : Fin 24 → ℤ} (hpar : ∀ i, (2 : ℤ) ∣ x i)
    (hgol : indWord (fun i => (4 : ℤ) ∣ x i) ∈ golayCode) (hsum : (8 : ℤ) ∣ ∑ i, x i)
    (hn : normSq24 x = 32) :
    x ∈ parA.image minA ∪ parB.image minB := by
  by_cases h4 : ∀ i, (4 : ℤ) ∣ x i
  · exact mem_union_left _ (leech_norm32_div4 h4 hn)
  · exact mem_union_right _ (leech_norm32_octad hpar hgol hsum hn h4)

/-- **The minimal vectors of the Leech lattice.**  A vector is a Leech vector of norm 32
(norm 4 after rescaling) exactly when it belongs to one of the three shape families. -/
theorem mem_leechMinimal_iff (x : Fin 24 → ℤ) :
    x ∈ leechMinimal ↔ IsLeech x ∧ normSq24 x = 32 := by
  constructor
  · intro hx
    simp only [leechMinimal, mem_union, mem_image] at hx
    rcases hx with (⟨q, hq, rfl⟩ | ⟨p, hp, rfl⟩) | ⟨p, hp, rfl⟩
    · simp only [parA, mem_product, mem_filter, mem_univ, true_and, and_true] at hq
      exact minA_isLeech (ne_of_lt hq)
    · obtain ⟨hc, hT⟩ := mem_sigma.1 hp
      obtain ⟨hT1, hT2⟩ := mem_filter.1 hT
      exact minB_isLeech hc (mem_powerset.1 hT1) hT2
    · exact minC_isLeech (mem_product.1 hp).2
  · rintro ⟨⟨m, hm, hpar, hgol, hsum⟩, hn⟩
    rcases hm with rfl | rfl
    · have hgol' : indWord (fun i => (4 : ℤ) ∣ x i) ∈ golayCode := by
        convert hgol using 3; simp
      simp only [sub_zero, mul_zero] at hpar hsum
      exact mem_union_left _ (leech_norm32_even hpar hgol' hsum hn)
    · exact mem_union_right _ (leech_norm32_odd hpar hgol hn)

/-! ### Counting -/

theorem card_parA_image : (parA.image minA).card = 1104 := by
  native_decide

lemma card_even_subsets_eight {α : Type*} [DecidableEq α] (s : Finset α) (h : s.card = 8) :
    (s.powerset.filter (fun T => Even T.card)).card = 128 := by
  have hset : s.powerset.filter (fun T => Even T.card)
      = ((range 9).filter Even).biUnion (fun k => powersetCard k s) := by
    ext T
    simp only [mem_filter, mem_powerset, mem_biUnion, mem_range, mem_powersetCard]
    constructor
    · rintro ⟨hT, he⟩
      exact ⟨T.card, ⟨by have := card_le_card hT; omega, he⟩, hT, rfl⟩
    · rintro ⟨k, ⟨_, hk⟩, hT, rfl⟩
      exact ⟨hT, hk⟩
  rw [hset, card_biUnion]
  · simp only [card_powersetCard, h]
    decide
  · intro i _ j _ hij
    rw [Function.onFun, disjoint_left]
    intro T hi hj
    exact hij ((mem_powersetCard.1 hi).2.symm.trans (mem_powersetCard.1 hj).2)

lemma card_parB : parB.card = 97152 := by
  rw [parB, card_sigma, sum_congr rfl (fun c hc => card_even_subsets_eight (supp c)
    (by rw [card_supp]; exact (mem_filter.1 hc).2)), sum_const, card_golayOctads, smul_eq_mul]

lemma card_parC : parC.card = 98304 := by
  rw [parC, card_product, card_univ, Fintype.card_fin, card_golayCode]

lemma minB_injOn : Set.InjOn minB parB := by
  intro p hp p' hp' h
  obtain ⟨hc, hT⟩ := mem_sigma.1 (mem_coe.1 hp)
  obtain ⟨hc', hT'⟩ := mem_sigma.1 (mem_coe.1 hp')
  have hTs := mem_powerset.1 (mem_filter.1 hT).1
  have hTs' := mem_powerset.1 (mem_filter.1 hT').1
  obtain ⟨c, T⟩ := p
  obtain ⟨c', T'⟩ := p'
  simp only at hc hc' hTs hTs' h ⊢
  have key : ∀ (c : Word 24) (T : Finset (Fin 24)), T ⊆ supp c → ∀ k,
      (c k = 1 ↔ minB ⟨c, T⟩ k ≠ 0) ∧ (k ∈ T ↔ minB ⟨c, T⟩ k = -2) := by
    intro c T hTs k
    unfold minB
    have hsk : k ∈ T → c k = 1 := by
      intro hk; have := hTs hk
      simp only [supp, mem_filter, mem_univ, true_and] at this
      rcases zmod2_cases (c k) with h | h
      · exact absurd h this
      · exact h
    rcases zmod2_val_cases (c k) with ⟨h, h'⟩ | ⟨h, h'⟩ <;> rw [h, h'] <;>
      by_cases hk : k ∈ T <;> simp [hk]
    all_goals first | decide | exact absurd (hsk hk) (by rw [h']; decide)
  have hcc : c = c' := by
    funext k
    have h1 := (key c T hTs k).1
    have h2 := (key c' T' hTs' k).1
    rw [h] at h1
    rcases zmod2_cases (c k) with e | e <;> rcases zmod2_cases (c' k) with e' | e' <;>
      simp_all
  have hTT : T = T' := by
    ext k
    rw [(key c T hTs k).2, (key c' T' hTs' k).2, h]
  subst hcc; subst hTT; rfl

lemma minC_injOn : Set.InjOn minC parC := by
  intro p hp p' hp' h
  have hcode : ∀ q : Fin 24 × Word 24, indWord (fun k => (4 : ℤ) ∣ (minC q k - 1)) = q.2 := by
    intro q
    funext k; unfold indWord minC; dsimp only
    rcases zmod2_val_cases (q.2 k) with ⟨h, h'⟩ | ⟨h, h'⟩ <;> rw [h, h'] <;> by_cases hk : k = q.1 <;>
      simp only [hk, if_true, if_false] <;> decide
  have hsq : ∀ (q : Fin 24 × Word 24) k, minC q k ^ 2 = 9 ↔ k = q.1 := by
    intro q k
    unfold minC
    rcases zmod2_val_cases (q.2 k) with ⟨h, _⟩ | ⟨h, _⟩ <;> rw [h] <;> by_cases hk : k = q.1 <;>
      simp [hk]
  have h2 : p.2 = p'.2 := by rw [← hcode p, ← hcode p', h]
  have h1 : p.1 = p'.1 := by
    have := (hsq p p.1).2 rfl
    rw [h] at this
    exact (hsq p' p.1).1 this
  exact Prod.ext h1 h2

theorem card_parB_image : (parB.image minB).card = 97152 := by
  rw [card_image_of_injOn minB_injOn, card_parB]

theorem card_parC_image : (parC.image minC).card = 98304 := by
  rw [card_image_of_injOn minC_injOn, card_parC]

lemma minA_dvd4 {x : Fin 24 → ℤ} (hx : x ∈ parA.image minA) : ∀ k, (4 : ℤ) ∣ x k := by
  obtain ⟨q, _, rfl⟩ := mem_image.1 hx
  intro k; unfold minA
  have hs : ∀ b : Bool, (4 : ℤ) ∣ sgn4 b := by intro b; cases b <;> decide
  exact dvd_add (by split_ifs; exacts [hs _, dvd_zero _]) (by split_ifs; exacts [hs _, dvd_zero _])

lemma minB_not_dvd4 {x : Fin 24 → ℤ} (hx : x ∈ parB.image minB) : ∃ k, ¬ (4 : ℤ) ∣ x k := by
  obtain ⟨⟨c, T⟩, hp, rfl⟩ := mem_image.1 hx
  obtain ⟨hc, _⟩ := mem_sigma.1 hp
  have h8 : (supp c).card = 8 := (mem_filter.1 hc).2
  obtain ⟨k, hk⟩ : (supp c).Nonempty := by rw [← card_pos, h8]; norm_num
  simp only [supp, mem_filter, mem_univ, true_and] at hk
  have hk1 : c k = 1 := by rcases zmod2_cases (c k) with h | h; exacts [absurd h hk, h]
  refine ⟨k, ?_⟩
  show ¬ (4 : ℤ) ∣ (if k ∈ T then -2 else 2) * ((c k).val : ℤ)
  rw [hk1]; split_ifs <;> decide

lemma even_of_mem_AB {x : Fin 24 → ℤ} (hx : x ∈ parA.image minA ∪ parB.image minB) :
    (2 : ℤ) ∣ x 0 := by
  rcases mem_union.1 hx with h | h
  · exact dvd_trans (by norm_num) (minA_dvd4 h 0)
  · obtain ⟨⟨c, T⟩, hp, rfl⟩ := mem_image.1 h
    unfold minB
    exact Dvd.dvd.mul_right (by split_ifs <;> decide) _

lemma odd_of_mem_C {x : Fin 24 → ℤ} (hx : x ∈ parC.image minC) : ¬ (2 : ℤ) ∣ x 0 := by
  obtain ⟨p, _, rfl⟩ := mem_image.1 hx
  unfold minC
  rcases zmod2_val_cases (p.2 0) with ⟨h, _⟩ | ⟨h, _⟩ <;> rw [h] <;> split_ifs <;> decide

/-- **Kissing number of the Leech lattice.**  There are exactly 196,560 Leech vectors of
minimal norm. -/
theorem leech_kissing : leechMinimal.card = 196560 := by
  have hAB : Disjoint (parA.image minA) (parB.image minB) := by
    rw [disjoint_left]; intro x hA hB
    obtain ⟨k, hk⟩ := minB_not_dvd4 hB
    exact hk (minA_dvd4 hA k)
  have hABC : Disjoint (parA.image minA ∪ parB.image minB) (parC.image minC) := by
    rw [disjoint_left]; intro x hAB hC
    exact odd_of_mem_C hC (even_of_mem_AB hAB)
  rw [leechMinimal, card_union_of_disjoint hABC, card_union_of_disjoint hAB,
    card_parA_image, card_parB_image, card_parC_image]

/-- **Kissing number, stated directly.**  The set of Leech vectors of norm 32 (norm 4 in the
usual scaling) is finite and has exactly 196,560 elements. -/
theorem leech_kissing_number :
    {x : Fin 24 → ℤ | IsLeech x ∧ normSq24 x = 32}.ncard = 196560 := by
  have : {x : Fin 24 → ℤ | IsLeech x ∧ normSq24 x = 32} = (leechMinimal : Set (Fin 24 → ℤ)) := by
    ext x; rw [Set.mem_setOf_eq, mem_coe, mem_leechMinimal_iff]
  rw [this, Set.ncard_coe_finset, leech_kissing]

end GLM
