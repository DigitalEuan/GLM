import RequestProject.GLM.HPSKLLeech

/-!
# Using the ambiguous space for free, properly: soft-decision certificates

The triggered mirror (`TriggeredMirror.lean`) showed that per-position reliabilities rank the six
candidates of a triggered event.  This file turns that into a protocol with a guarantee the
receiver can check by itself, using the real-valued (soft) received vector `r ∈ ℝ²⁴`.  A codeword
`c` is sent as its `±1` vector `phase c` (the same embedding as the HPSKL "phase" states).

* `GLM.sqDist_phase` : `‖phase c - phase c'‖² = 4·d(c, c')`, so distinct Golay codewords are at
  squared Euclidean distance `≥ 32` (`golay_phase_sqDist_ge`).
* `GLM.soft_certificate` : **the free-resolution gate.**  If `‖r - phase c‖² < 8` for a Golay
  codeword `c`, then `c` is strictly closer to `r` than every other codeword.  So the receiver
  may accept `c` without any label whenever its own computed distance is below 8, and can never
  be talked into a different codeword by such a certificate.
* `GLM.soft_certificate_sharp` : the radius 8 cannot be enlarged: the midpoint of two codewords
  at Hamming distance 8 is at squared distance exactly 8 from both.
* `GLM.soft_noise_flips_le_seven` : noise of squared energy `< 8` causes at most 7 hard bit flips;
  `GLM.soft_beats_hard_example` exhibits a received vector with 7 hard flips (far beyond the
  4-flip mirror threshold) that the certificate still resolves correctly.
* `GLM.sqDist_flip_tetrad` : for the hard decision `y` of `r`, flipping a set `t` of positions
  costs exactly `4 ∑_{i ∈ t} |r i|` in squared distance.  For a triggered event the nearest of the
  six candidates `y + t_k` is therefore the tetrad of least total reliability, which is the
  Euclidean form of `posLik_le_iff`.
* `GLM.posterior_gate_silent_error_le` : the calibrated alternative.  If the free answer is
  accepted only when its posterior probability is at least `1 - ε`, then the probability of a
  silent error is at most `ε` times the probability of accepting (for any finite, e.g. quantised,
  observation alphabet and any prior).
-/

open Finset

namespace GLM

/-- Squared Euclidean distance on `ℝ²⁴`. -/
def sqDist (x y : Fin 24 → ℝ) : ℝ := ∑ i, (x i - y i) ^ 2

/-- The `±1` vector of a word, over `ℝ`. -/
noncomputable def bpsk (c : Word 24) : Fin 24 → ℝ := fun i => (phase c i : ℝ)

lemma bpsk_sq (c : Word 24) (i : Fin 24) : bpsk c i ^ 2 = 1 := by
  unfold bpsk; have := phase_sq c i; exact_mod_cast this

/-- **Euclidean distance between `±1` vectors.**  `‖phase c - phase c'‖² = 4·d(c, c')`. -/
theorem sqDist_phase (c c' : Word 24) : sqDist (bpsk c) (bpsk c') = 4 * hammingDist c c' := by
  have h := phase_inner c c'
  unfold inner24 at h
  have hR : (∑ i, (bpsk c i) * (bpsk c' i)) = 24 - 2 * (hammingDist c c' : ℝ) := by
    unfold bpsk; exact_mod_cast h
  unfold sqDist
  have : ∀ i, (bpsk c i - bpsk c' i) ^ 2 = 2 - 2 * (bpsk c i * bpsk c' i) := by
    intro i; have h1 := bpsk_sq c i; have h2 := bpsk_sq c' i; nlinarith
  rw [Finset.sum_congr rfl (fun i _ => this i), Finset.sum_sub_distrib, ← Finset.mul_sum, hR]
  simp; ring

/-- Distinct Golay codewords are at squared Euclidean distance at least 32. -/
theorem golay_phase_sqDist_ge {c c' : Word 24} (hc : c ∈ golayCode) (hc' : c' ∈ golayCode)
    (hne : c ≠ c') : 32 ≤ sqDist (bpsk c) (bpsk c') := by
  rw [sqDist_phase]
  have hsum := add_mem_golayCode hc hc'
  have hd : hammingDist c c' = hammingNorm (c + c') := by
    rw [hammingDist_eq_hammingNorm]
    congr 1; funext j
    simp only [Pi.sub_apply, Pi.add_apply]
    generalize c j = a; generalize c' j = b
    fin_cases a <;> fin_cases b <;> decide
  have h0 : hammingNorm (c + c') ≠ 0 := by
    intro h; apply hne
    have := hammingNorm_eq_zero.1 h
    exact add_eq_zero_iff_eq.1 this
  have hw := golay_wt_mem hsum
  have : 8 ≤ hammingDist c c' := by rw [hd]; omega
  have : (8 : ℝ) ≤ hammingDist c c' := by exact_mod_cast this
  linarith

lemma sqDist_eq_dist_sq (x y : Fin 24 → ℝ) :
    sqDist x y = dist (WithLp.toLp 2 x : EuclideanSpace ℝ (Fin 24)) (WithLp.toLp 2 y) ^ 2 := by
  rw [EuclideanSpace.dist_eq, Real.sq_sqrt (Finset.sum_nonneg (fun i _ => sq_nonneg _))]
  unfold sqDist
  refine Finset.sum_congr rfl (fun _ _ => ?_)
  rw [Real.dist_eq, sq_abs]

/-- **Free-resolution certificate.**  If the soft received vector `r` is within squared distance
`8` of a Golay codeword `c`, then `c` is strictly closer to `r` than every other Golay codeword.
The receiver computes `‖r - phase ĉ‖²` itself, so it knows when the free answer is safe. -/
theorem soft_certificate {r : Fin 24 → ℝ} {c : Word 24} (hc : c ∈ golayCode)
    (hr : sqDist r (bpsk c) < 8) :
    ∀ c' ∈ golayCode, c' ≠ c → sqDist r (bpsk c) < sqDist r (bpsk c') := by
  intro c' hc' hne
  have hD := golay_phase_sqDist_ge hc hc' (Ne.symm hne)
  rw [sqDist_eq_dist_sq] at hD hr ⊢
  rw [sqDist_eq_dist_sq]
  have htri := dist_triangle (WithLp.toLp 2 (bpsk c) : EuclideanSpace ℝ (Fin 24))
    (WithLp.toLp 2 r) (WithLp.toLp 2 (bpsk c'))
  rw [dist_comm (WithLp.toLp 2 (bpsk c) : EuclideanSpace ℝ (Fin 24)) (WithLp.toLp 2 r)] at htri
  have ha := dist_nonneg (x := (WithLp.toLp 2 r : EuclideanSpace ℝ (Fin 24))) (y := WithLp.toLp 2 (bpsk c))
  have hb := dist_nonneg (x := (WithLp.toLp 2 r : EuclideanSpace ℝ (Fin 24))) (y := WithLp.toLp 2 (bpsk c'))
  have hd0 := dist_nonneg (x := (WithLp.toLp 2 (bpsk c) : EuclideanSpace ℝ (Fin 24)))
    (y := WithLp.toLp 2 (bpsk c'))
  by_contra hcon
  push_neg at hcon
  have hab : dist (WithLp.toLp 2 r : EuclideanSpace ℝ (Fin 24)) (WithLp.toLp 2 (bpsk c')) ≤
      dist (WithLp.toLp 2 r : EuclideanSpace ℝ (Fin 24)) (WithLp.toLp 2 (bpsk c)) := by
    nlinarith
  have h2 : dist (WithLp.toLp 2 (bpsk c) : EuclideanSpace ℝ (Fin 24)) (WithLp.toLp 2 (bpsk c')) ≤
      2 * dist (WithLp.toLp 2 r : EuclideanSpace ℝ (Fin 24)) (WithLp.toLp 2 (bpsk c)) := by linarith
  have h3 := pow_le_pow_left₀ hd0 h2 2
  nlinarith

/-- **The certificate radius is sharp.**  If two words are at Hamming distance 8, their midpoint
is at squared distance exactly 8 from both, so no radius larger than 8 can certify a unique
nearest Golay codeword. -/
theorem soft_certificate_sharp {c c' : Word 24} (h8 : hammingDist c c' = 8) :
    sqDist (fun i => (bpsk c i + bpsk c' i) / 2) (bpsk c) = 8 ∧
    sqDist (fun i => (bpsk c i + bpsk c' i) / 2) (bpsk c') = 8 := by
  have h := sqDist_phase c c'
  rw [h8] at h
  have e1 : sqDist (fun i => (bpsk c i + bpsk c' i) / 2) (bpsk c) = sqDist (bpsk c) (bpsk c') / 4 := by
    unfold sqDist; rw [Finset.sum_div]
    exact Finset.sum_congr rfl (fun i _ => by ring)
  have e2 : sqDist (fun i => (bpsk c i + bpsk c' i) / 2) (bpsk c') = sqDist (bpsk c) (bpsk c') / 4 := by
    unfold sqDist; rw [Finset.sum_div]
    exact Finset.sum_congr rfl (fun i _ => by ring)
  rw [e1, e2, h]; norm_num

/-- **Noise below the certificate radius flips at most 7 bits.**  A hard flip at position `i`
means the sign of `r i` disagrees with `phase c i` (`r i · phase c i ≤ 0`); each such position
contributes at least `1` to `‖r - phase c‖²`. -/
theorem soft_noise_flips_le_seven {r : Fin 24 → ℝ} {c : Word 24} (hr : sqDist r (bpsk c) < 8) :
    (univ.filter (fun i => r i * bpsk c i ≤ 0)).card ≤ 7 := by
  set F := univ.filter (fun i => r i * bpsk c i ≤ 0)
  have hF : (F.card : ℝ) ≤ sqDist r (bpsk c) := by
    unfold sqDist
    calc (F.card : ℝ) = ∑ i ∈ F, (1 : ℝ) := by simp
      _ ≤ ∑ i ∈ F, (r i - bpsk c i) ^ 2 := by
          refine Finset.sum_le_sum (fun i hi => ?_)
          have h1 := (mem_filter.1 hi).2
          have h2 := bpsk_sq c i
          nlinarith [sq_nonneg (r i)]
      _ ≤ ∑ i, (r i - bpsk c i) ^ 2 :=
          Finset.sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun i _ _ => sq_nonneg _)
  have : (F.card : ℝ) < 8 := lt_of_le_of_lt hF hr
  have : F.card < 8 := by exact_mod_cast this
  omega

/-- **Soft information resolves corruptions far beyond the mirror threshold.**  Send the zero
codeword and receive `r` with `r i = -1/100` on the first seven positions and `1` elsewhere.  The
hard decision has 7 flipped bits (beyond the 4-flip threshold where the hard receiver already
needs the mirror), yet `‖r - phase 0‖² = 7·(101/100)² < 8`, so `soft_certificate` resolves it to
the transmitted codeword with no label. -/
theorem soft_beats_hard_example :
    let r : Fin 24 → ℝ := fun i => if (i : ℕ) < 7 then -1/100 else 1
    (univ.filter (fun i => r i * bpsk 0 i ≤ 0)).card = 7 ∧ sqDist r (bpsk 0) < 8 ∧
      ∀ c' ∈ golayCode, c' ≠ 0 → sqDist r (bpsk 0) < sqDist r (bpsk c') := by
  intro r
  have hb : ∀ i, bpsk 0 i = 1 := by intro i; simp [bpsk, phase]
  have hfilt : univ.filter (fun i => r i * bpsk 0 i ≤ 0) = univ.filter (fun i : Fin 24 => (i : ℕ) < 7) := by
    ext i; simp only [mem_filter, mem_univ, true_and, hb, mul_one, r]
    split_ifs with h <;> norm_num [h]
  have hd : sqDist r (bpsk 0) = 7 * (101 / 100) ^ 2 := by
    unfold sqDist
    have e : ∀ i : Fin 24, (r i - bpsk 0 i) ^ 2 = if (i : ℕ) < 7 then (101 / 100 : ℝ) ^ 2 else 0 := by
      intro i; rw [hb]; simp only [r]; split_ifs <;> norm_num
    rw [Finset.sum_congr rfl (fun i _ => e i), Finset.sum_ite, Finset.sum_const, Finset.sum_const_zero,
      add_zero, nsmul_eq_mul]
    have hc : (univ.filter (fun i : Fin 24 => (i : ℕ) < 7)).card = 7 := by decide
    rw [hc]; norm_num
  have h8 : sqDist r (bpsk 0) < 8 := by rw [hd]; norm_num
  refine ⟨?_, h8, soft_certificate zero_word_mem_golayCode h8⟩
  rw [hfilt]; decide

/-- **Least reliable tetrad = nearest candidate.**  Let `y` be the hard decision of `r`, i.e.
`phase y i · r i = |r i|`.  Flipping the positions of `t` raises the squared distance by exactly
`4 ∑_{i ∈ supp t} |r i|`.  Hence, among the six candidates `y + t_k` of a triggered event
(the tetrads `t_k` of a sextet), the nearest one in Euclidean distance is the one whose tetrad has
the smallest total reliability `∑ |r i|`. -/
theorem sqDist_flip_tetrad (r : Fin 24 → ℝ) (y t : Word 24) (hy : ∀ i, bpsk y i * r i = |r i|) :
    sqDist r (bpsk (y + t)) = sqDist r (bpsk y) + 4 * ∑ i ∈ supp t, |r i| := by
  have hZ : ∀ i, phase (y + t) i = if t i ≠ 0 then - phase y i else phase y i := by
    intro i
    unfold phase; simp only [Pi.add_apply]
    have key : ∀ a b : ZMod 2, (1 - 2 * ((a + b).val : ℤ)) =
        if b ≠ 0 then -(1 - 2 * (a.val : ℤ)) else 1 - 2 * (a.val : ℤ) := by decide
    exact key _ _
  have hflip : ∀ i, bpsk (y + t) i = if t i ≠ 0 then - bpsk y i else bpsk y i := by
    intro i
    simp only [bpsk, hZ i]
    split_ifs <;> push_cast <;> rfl
  unfold sqDist supp
  rw [Finset.mul_sum, ← Finset.sum_filter_add_sum_filter_not univ (fun i => t i ≠ 0)
    (fun i => (r i - bpsk (y + t) i) ^ 2),
    ← Finset.sum_filter_add_sum_filter_not univ (fun i => t i ≠ 0) (fun i => (r i - bpsk y i) ^ 2)]
  have e1 : ∑ i ∈ univ.filter (fun i => t i ≠ 0), (r i - bpsk (y + t) i) ^ 2 =
      ∑ i ∈ univ.filter (fun i => t i ≠ 0), ((r i - bpsk y i) ^ 2 + 4 * |r i|) := by
    refine Finset.sum_congr rfl (fun i hi => ?_)
    rw [hflip i, if_pos (mem_filter.1 hi).2, ← hy i]
    ring
  have e2 : ∑ i ∈ univ.filter (fun i => ¬ t i ≠ 0), (r i - bpsk (y + t) i) ^ 2 =
      ∑ i ∈ univ.filter (fun i => ¬ t i ≠ 0), (r i - bpsk y i) ^ 2 := by
    refine Finset.sum_congr rfl (fun i hi => ?_)
    rw [hflip i, if_neg (mem_filter.1 hi).2]
  rw [e1, e2, Finset.sum_add_distrib]
  ring

/-- **Posterior gate: silent errors are at most `ε` of the accepted cases.**  Let `p x y ≥ 0` be
the joint probability of sending `x` and observing `y` (finite alphabets, e.g. quantised soft
values), `dec y` the free decision and `acc` the set of observations on which it is accepted
without a label.  If on every accepted observation the posterior of the decision is at least
`1 - ε`, i.e. `∑_{x ≠ dec y} p x y ≤ ε ∑_x p x y`, then
`P(accepted and wrong) ≤ ε · P(accepted)`. -/
theorem posterior_gate_silent_error_le {X Y : Type*} [Fintype X] [DecidableEq X]
    (p : X → Y → ℝ) (dec : Y → X) (acc : Finset Y) (ε : ℝ)
    (hgate : ∀ y ∈ acc, ∑ x ∈ univ.filter (fun x => x ≠ dec y), p x y ≤ ε * ∑ x, p x y) :
    ∑ y ∈ acc, ∑ x ∈ univ.filter (fun x => x ≠ dec y), p x y ≤ ε * ∑ y ∈ acc, ∑ x, p x y := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum hgate

end GLM
