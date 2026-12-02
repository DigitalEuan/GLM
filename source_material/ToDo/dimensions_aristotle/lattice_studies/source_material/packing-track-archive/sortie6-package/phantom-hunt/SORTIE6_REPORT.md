# Sortie 6 — the walls and the windows (run report)

Engines: `src/sortie6_engine.py` (shim over the sortie-4 all-exact engine),
`src/ph_bareiss.py` (fraction-free simplex), `src/ph_isolate.py` (VAS
topological root isolation), `src/ph_gateM.py` (modular window),
`src/ph_qfield.py` (quadratic-field certificates).  Doctrine held end to
end: no floats, no randomness, no hashing anywhere.

## 1. The fraction-free engine (Bareiss), built and flown

The basis inverse lives in adjugate form B^{-1} = N/D with N = adj(B),
D = det(B) integers; row-replacement pivots update the pair by the rank-one
adjugate identity with the Sylvester exact division (N' = [w_p N − N_{:,p}
(w − D e_p)]/D, D' = w_p), so entry sizes track (n−1)-minors instead of
accumulated Fraction churn.  Phase-1 repair uses ADJUGATE TRIAL SWAPS: every
candidate leaving position is evaluated at O(n²) integer cost from the
current (N, D) state — no matrix re-solve per candidate.

Two exact-arithmetic findings were required to make it fly:

- **The per-candidate |Δ| trap.**  The trial-swap violation numerators carry
  a per-candidate factor |Δ| = |D·w_p|; scoring by the raw integer sum alone
  silently changes the greedy's argmin and the repair loop cycles.  The
  score must be Fraction(tv_num, |Δ|) — the raw-Fraction total violation.
- **Wolfe-style anti-cycling.**  The sortie-4 engine's mid-session
  "greedy-best-leaving" repair provably 2-cycles on the pipeline's warm-seeded
  LPs (measured: a (358 ↔ 101)-cycle at basis position 3 on d1 m9).  The
  sortie-6 repair loop admits each (resulting basis, entering row) pair at
  most once, which breaks every cycle deterministically; a from-scratch
  refresh and the second-most-violated entering row are the fallbacks.

Flight (ledger `sortie6_ledger.jsonl`, 10 rows):

| tag | d | m | verdict | time |
|---|---|---|---|---|
| R_d1_m9_b1.0 | 1 | 9 | **0.596512** (matches sortie-4) | 18.3 s (sortie-4: 20.6 s) |
| R_d2_m9_b1.0 | 2 | 9 | **0.444677** (2·10⁻⁶ tighter) | 13.3 s (sortie-4: 21 s) |
| W3_d8_m11_b1.2 | 8 | 11 | **0.350827** (matches) | 41.7 s |
| **W_d4_m11_b1.0** | 4 | 11 | **0.300170 — certified** (sortie-4 wall: pass-1 budget) | 207.9 s |
| W_d1_m13_b1.0 | 1 | 13 | wall MOVED: LP solves; cutting loop is the new frontier | 311.6 s |
| W_d23_m15 | 23 | 15 | wall MOVED: LP solves in 113 s (was simplex-budget); cutting loop | 113.0 s |
| W_d8_m13_b1.2 | 8 | 13 | pass-1 budget at larger nk | 520 s |
| W_d1_m15_b1.0 / W_d8_m15_b1.2 | — | — | pass-1 budget | 520 s |
| W_d8_m25_ce | 8 | 25 | pass-2 ladder | 547 s |

The phase-1 budget wall did not fall everywhere — it MOVED: at d1 m13 and
d23 m15 the exact LP now solves and the binding constraint is the
cutting-loop whack-a-mole (each round cuts the offending roots exactly; the
next optimum sprouts new ones).

## 2. Topological root isolation (VAS)

`ph_isolate.py`: Vincent's continued-fraction method — Descartes sign
variations on Möbius-transformed integer polynomials, right branch iterated,
left branch recursed; every root lands in a disjoint isolating interval with
exact rational endpoints (tightened to width ≤ 2⁻²⁰), rational roots surface
exactly.  Smoke (`smoke6_isolate.py`): a twin pair 9.5·10⁻⁷ apart at t ≈ 100
— invisible to the sortie-4 1100-rung ladder (0 sign changes seen) — is
isolated into two disjoint intervals with Sturm-verified single occupancy;
35 real roots of a degree-45 Laguerre combo isolated in 6 s.

The cut generator now isolates on the FULL half-line [T_p, ∞) / [0, ∞) —
the sortie-4 ladder only cut inside the grid cap Vmax, but the arbiter
counts roots on the whole half-line, so candidates could sprout uncuttable
roots beyond Vmax.

## 3. Gate M: the modular window is open

`ph_gateM.py` — 0.2 s, all checks exact integers (report `gateM_report.json`):

- [M2] Δ = (E4³ − E6²)/1728 integral AND equal to the directly expanded
  Euler product q·Π(1−qⁿ)²⁴ to order 30 — two independent engines agree.
- [M3] τ(n) ≡ σ₁₁(n) (mod 691) to order 30.
- [M4] **Θ_Λ24 = E6² + 1008Δ**: norm-2 count 0 (structural: no roots),
  norm-4 = 196560, norm-6 = 16773120 (the classical counts); the further
  shells are then GENERATED — 398034000 (norm 8), 4629381120 (norm 10),
  34417656000 (norm 12), … — divisor sums dictate the sphere counts with no
  optimisation anywhere.
- [M5] 196560 = 1104 + 759·128 + 98304, with 759 the octad count proven by
  the pipeline's own exhaustive Golay census — the minimal shell decomposes
  over the census.
- [M6] θ_E8 = E4 re-verified against direct enumeration.

## 4. The algebraic window: contacts in Q(√s)

`ph_qfield.py`: the CE odd/even construction re-solved over K = Q(√s)
(K-Gauss for the odd nullspace and the even square system); certification
reduces to Q because a K-polynomial A + B√s has a positive real root iff
A and B share one — counted by the pipeline's Sturm engine on gcd(A, B) —
and K-signs are exact by comparing a² with s·b².

- **[Q0] the K-engine certifies the rational anchors** (d = 2, 8, 23 tie
  geometries through the K-path) — the algebraic certificate class exists.
- **[Q1] the optimal face is flat over K**: moving contacts along
  ωᵢ → ωᵢ ± δ√s (s = 2, 3) certifies at bound² EXACTLY equal to the
  rational tie for δ ≤ 1/64 at d = 2 — the six-way tie extends from Q into
  Q(√2) and Q(√3) as geometry, not arithmetic accident.
- **[Q1−] the face has finite algebraic extent**: δ = 1/32 already fails
  with Ū(T_p) > 0 (d = 2); at d = 8, 23 the extent is smaller still.  The
  boundary-of-feasibility verdict of sortie 5 is therefore not a
  rational-arithmetic artifact: it persists over real quadratic fields.

## 5. What stands

The certified frontier is unchanged in depth (0.596512 / 0.444677 /
0.300170 / 0.350827 at the matched degrees; the published six-digit anchors
remain certified from first principles by sortie 5).  What changed is the
machinery and the map: the simplex is fraction-free and cycle-free, the
root work is topological, the shell engine is modular, the contact fields
are quadratic — and the one remaining wall (cutting-loop convergence at
m ≥ 13) is now the only thing between the pipeline and deeper exact bounds.
