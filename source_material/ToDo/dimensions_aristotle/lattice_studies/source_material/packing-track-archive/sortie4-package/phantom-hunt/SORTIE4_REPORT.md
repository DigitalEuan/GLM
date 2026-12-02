# Sortie 4 — The All-Exact Engine (run report)

Doctrine (referee directive): **no floats, no randomness, no SHA-256, nothing
non-deterministic anywhere** — not in the search, not in the witnesses, not in
the printed decimals. Every retired link was replaced by exact algebra:

| Retired | Replacement |
|---|---|
| float64 HiGHS scout (`scipy.optimize.linprog`) | exact rational simplex over Q (structured active-set form, Sherman–Morrison row-swap inverse updates, Dantzig pricing with Bland fallback, warm-seeded phase 1 from the sortie-3 certified polynomial, active-set carry across cutting rounds) |
| `np.roots` cut generator | exact rational sign-change brackets by bisection on a fixed dyadic ladder (fine ladder required: violating duals sprout root *pairs* < 0.1 apart) |
| mpmath dps-40 float witnesses (Gate C) | **Gate C′**: rigorous rational intervals — π via π/4 = atan(1/2)+atan(1/3) with alternating-series remainders; exp(−πr) via halving–squaring with outward significant-digit rounding; theta tails via coordinate-counting majorants with geometric end-games |
| dyadic reconstruction of the vertex | eliminated — the simplex vertex *is* exact |
| 2-million-word **randomised** Golay audit | exhaustive deterministic classification of **all 2^24 = 16,777,216** received words (`golay_exhaustive.py`) |

RNS/CRT audit added: every candidate vertex re-checked against all ~360 master
rows exactly over Q (feasibility) and on the tight rows modulo three primes
(equality); the final active system re-solved independently by modular Gaussian
elimination + CRT + rational reconstruction.

## Certified (all-exact, strict Sturm arbiter)

| d | m | sortie-3 | sortie-4 (all-exact) | Δ | time | Gate C′ |
|---|---|----------|----------------------|---|------|---------|
| 1 | 9  | 0.593362 | 0.596512 | +0.5% | 21 s | — |
| 1 | 11 | 0.539906 | **0.538432** | **−0.3%** | 200 s | PASS |
| 2 | 9  | 0.440431 | 0.444679 | +1.0% | 21 s | PASS |
| 4 | 9  | 0.371141 | 0.375418 | +1.2% | 6 s | PASS |
| 8 | 11 | 0.271338 | 0.350827 | +29.3% | 31 s | PASS |
| 23 | 13 | (28.515 @ m=9) | 32.362625 | — | 10 s | — |

- **New pipeline record at d=1**: 0.538432 @ m=11 — the all-exact optimum *beats*
  the float-scouted engine (0.539906).
- **d=23 certified at m=13** with the published CE contact structure (3 dual
  contacts) in ten seconds; the m=9 smoke bound 28.515043 remains the pipeline's
  best d=23 value (the contact structure does not yet pay at reachable degrees).
- Gate C′ closes the Poisson identity with both sides as rigorous rational
  intervals (relative widths 1e-12 … 1e-20+).

## Gate F (Fejér–Riesz / exact rational SOS Gram) — mechanism + honest negative

Markov–Lucas half-line Gram reconstruction over Q (affine coefficient system +
exact-simplex PSD search + exact LDLᵀ pivot proof), plus the classical
norm two-squares route C·(P² + DQ²) over Q(√−D). Certifies model polynomials
end to end (s²−s+1, (s+1)², and (s²+1)(s+2)² via the ℚ(√−1) norm route); on the
sortie's actual odd-degree certificates the deterministic objectives did not yet
land in the PSD cone — recorded as an honest negative; Sturm remains the arbiter
of record. Corollary of the parity law worth print: the norm route can *never*
fire on this family (odd degrees are never ℝ-nonnegative).

## Honest walls (measured, not guessed)

- d=1: phase-1 repair exhausts budget past m ≈ 11 (m=13,15,17,19 fail);
- d=2 m=11 / d=8 m=13: persistent dual root pairs survive the cutting loop;
- d=8 m=15, CE-contact m=25/27, d4 m=11: pass-1/2 budget;
- d=23 m=15: G-side root pair.

## The Golay exhaustive audit (replaces the randomised audit in §6)

- [A] QR generator self-certified by the weight enumerator 1 + 759 w⁸ + 2576 w¹² + 759 w¹⁶ + w²⁴;
- [B] 2325 weight-≤3 leaders (1+24+276+2024);
- [C] every undecodable coset carries EXACTLY six weight-4 candidates:
  6 × 1771 = 10,626 = C(24,4) — the six-way tie is a theorem of the coset geometry;
- [D] all 2^24 words classified: decode 9,523,200 (56.7627%), certificate
  7,254,016 (43.2373%); coset arithmetic 2325·4096 + 1771·4096 = 2^24, incidence by incidence.

## Files

- `src/ph_exact.py` — exact simplex, sign-bracket cuts, rational interval oracle, RNS/CRT audit
- `src/ph_gates.py` — Gate C′ (interval Poisson) + Gate F (Markov–Lucas Gram, norm two-squares)
- `src/sortie4_engine.py` — the all-exact search + lenient (even-multiplicity) arbiter + exact-interval reporting
- `src/sortie4_run.py` — idempotent queue runner (deadline-disciplined)
- `src/golay_exhaustive.py` + `golay_exhaustive.json` — the 2^24-word deterministic audit
- `certs/sortie4/*.json` — exact certificates (full rational U, V, g, V0, bound_square)
- `sortie4_ledger.jsonl` — the run ledger (certified + honest failures)
