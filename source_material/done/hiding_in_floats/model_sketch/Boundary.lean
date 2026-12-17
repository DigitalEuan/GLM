import Mathlib.Data.Rat.Defs
import Mathlib.Data.Real.Basic
import Mathlib.Computability.Primrec
import Mathlib.Tactic.Linarith

namespace GLM.Boundary

/--
  A discrete-tick rational process (`TickProcess`).
  At each tick `t : ℕ`, it emits an exact rational approximation `val t : ℚ`
  and an explicit rational error bound `bound t : ℚ` (computed using only +, -, *, /).
  Both functions are required to be `Computable` (no classical choice oracle).
-/
structure TickProcess where
  val        : ℕ → ℚ
  bound      : ℕ → ℚ
  val_comp   : Computable val
  bound_comp : Computable bound
  bound_pos  : ∀ t, 0 < bound t

/--
  A `TickProcess` **certifies** a target real number `x : ℝ` if:
  1. At every tick `t`, `x` is guaranteed to lie within `bound t` of `val t`.
  2. The error bound `bound t` shrinks arbitrarily close to zero over ticks.
-/
def Certifies (P : TickProcess) (x : ℝ) : Prop :=
  (∀ t : ℕ, |(val P t : ℝ) - x| ≤ (bound P t : ℝ)) ∧
  (∀ ε : ℚ, 0 < ε → ∃ t : ℕ, bound P t < ε)

/--
  **Core Definition (Certifiably Reachable Numbers):**
  A real number `x` is certifiably reachable by the GLM iff there exists
  a computable rational `TickProcess` that certifies `x`.
-/
def CertifiablyReachable (x : ℝ) : Prop :=
  ∃ P : TickProcess, Certifies P x

/--
  **Catching Classical Impossibility #1: Higher-Degree Algebraic Roots (e.g., ∛2, cos 20°)**
  Exact rational bisection over `[1, 2]` (or any valid bracket) shrinks the enclosure
  interval by `2⁻¹` at every discrete tick `t`.
-/
def BisectionStep (f : ℚ → ℚ) : ℕ → ℚ × ℚ
  | 0 => (1, 2)
  | t + 1 =>
    let (lo, hi) := BisectionStep f t
    let mid := (lo + hi) / 2
    if f mid ≤ 0 then (mid, hi) else (lo, mid)

theorem bisection_width (f : ℚ → ℚ) (t : ℕ) :
    (BisectionStep f t).2 - (BisectionStep f t).1 = 1 / (2 ^ t : ℚ) := by
  induction t with
  | zero => simp [BisectionStep]
  | succ t ih =>
    simp only [BisectionStep]
    split_ifs <;> linarith

/--
  **Catching Classical Impossibility #2: Computable Transcendentals (e.g., π, e)**
  Any real number enclosed by a computable rational series with shrinking remainder
  (such as Machin's arctangent loop in `PiMachine.lean`) is `CertifiablyReachable`.
-/
theorem enclosed_series_reachable {x : ℝ}
    (v b : ℕ → ℚ)
    (hv : Computable v) (hb : Computable b)
    (hb_pos : ∀ t, 0 < b t)
    (h_enclose : ∀ t, |(v t : ℝ) - x| ≤ (b t : ℝ))
    (h_shrink : ∀ ε : ℚ, 0 < ε → ∃ t, b t < ε) :
    CertifiablyReachable x :=
  ⟨{ val := v, bound := b, val_comp := hv, bound_comp := hb, bound_pos := hb_pos },
   h_enclose, h_shrink⟩

/--
  **Theorem 1 (Rational Reachability):**
  Every rational number `q : ℚ` is certifiably reachable with shrinking bounds.
-/
theorem rat_certifiablyReachable (q : ℚ) : CertifiablyReachable (q : ℝ) := by
  refine ⟨{
    val := fun _ => q
    bound := fun t => 1 / ((t : ℚ) + 1)
    val_comp := Computable.const q
    bound_comp := by
      have h1 : Computable (fun _ : ℕ => (1 : ℚ)) := Computable.const 1
      have h2 : Computable (fun t : ℕ => ((t : ℚ) + 1)) :=
        Computable.add (Computable.natCast) (Computable.const 1)
      exact Computable.div h1 h2
    bound_pos := fun t => by positivity
  }, ?_, ?_⟩
  · intro t
    simp only [sub_self, abs_zero]
    positivity
  · intro ε hε
    obtain ⟨t, ht⟩ := exists_nat_gt (1 / ε)
    use t
    rw [div_lt_iff₀ (by positivity), ← div_lt_iff₀ hε]
    linarith

/--
  **Theorem 2 (Uniqueness of Certified Targets):**
  If a single `TickProcess` certifies two real numbers `x` and `y`, they must be equal.
-/
theorem certifies_unique {P : TickProcess} {x y : ℝ}
    (hx : Certifies P x) (hy : Certifies P y) : x = y := by
  by_contra hne
  have hdist : 0 < |x - y| := abs_pos.mpr (sub_ne_zero.mpr hne)
  obtain ⟨δ, hδ_pos, hδ_lt⟩ := exists_rat_btwn hdist
  have hδ2 : 0 < δ / 2 := half_pos hδ_pos
  obtain ⟨t, ht⟩ := hx.2 (δ / 2) hδ2
  have h1 := hx.1 t
  have h2 := hy.1 t
  have h_tri : |x - y| ≤ |(P.val t : ℝ) - x| + |(P.val t : ℝ) - y| := by
    calc |x - y| = |(x - P.val t) + (P.val t - y)| := by ring_nf
      _ ≤ |x - P.val t| + |P.val t - y| := abs_add_le _ _
      _ = |(P.val t : ℝ) - x| + |(P.val t : ℝ) - y| := by rw [abs_sub_comm]
  have ht_real : (P.bound t : ℝ) < (δ : ℝ) / 2 := by exact_mod_cast ht
  linarith

/--
  **Definition (The Single Remaining Wall — Uncomputable Reals, e.g., Chaitin's Ω):**
  A real number `x` lies beyond the computable wall if no *computable* rational
  sequence can both trap `x` within a known rational radius and shrink that radius to 0.
-/
def BeyondComputableWall (x : ℝ) : Prop :=
  ∀ (v b : ℕ → ℚ), Computable v → Computable b →
    (∀ t, 0 < b t) → (∀ t, |(v t : ℝ) - x| ≤ (b t : ℝ)) →
    ∃ ε : ℚ, 0 < ε ∧ ∀ t : ℕ, ε ≤ b t

/--
  **Theorem 3 (The Final Refusal Wall):**
  Any real number satisfying `BeyondComputableWall` (such as Chaitin's Ω)
  lies outside `CertifiablyReachable` and forces a formal refusal (`¬ CertifiablyReachable x`).
-/
theorem final_refusal_wall {x : ℝ} (h_wall : BeyondComputableWall x) :
    ¬ CertifiablyReachable x := by
  rintro ⟨P, h_enclose, h_shrink⟩
  obtain ⟨ε, hε_pos, h_stuck⟩ :=
    h_wall P.val P.bound P.val_comp P.bound_comp P.bound_pos h_enclose
  obtain ⟨t, ht⟩ := h_shrink ε hε_pos
  linarith [h_stuck t]

end GLM.Boundary
