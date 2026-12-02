# Phantom-Hunt Pipeline — Certificate-Reproduction Sequence (Second Sortie)

This package ships the second sortie of the phantom-hunt pipeline: the
**certificate-reproduction sequence** run end-to-end, per the consolidation
protocol in the study *Designed Dimensions* (sec7-attacks, "reproduce one
published certificate" aside). Before any new bound optimisation in
dimension 23, the pipeline had to reproduce a published Cohn–Elkies
certificate with exact rational arithmetic, prescribed roots, and Sturm sign
verification admitting even-multiplicity contacts. It did. All six gates are
green; the d=23 gate stands **unlocked**, with the hunt itself deferred to
the next rung exactly as the protocol demands.

## Gate map

| Gate | File | Scope | Verdict |
|---|---|---|---|
| 0 | `logs/gate0_engine.log` | exact-engine self-tests (rational Laguerre algebra, Sturm counts, multiplicity audits) | PASS |
| A | `logs/gateA_duality.log` | symbolic Laguerre–Gaussian Fourier duality, basis element by basis element (d = 1,2,3,4,8,24), anchored by numeric Bessel witnesses | PASS |
| B | `logs/gateB_reproduction.log` | certificate reproduction: structured LP, exact rational reconstruction, exact Sturm certification | PASS |
| C | `logs/gateC_poisson.log` | per-lattice Poisson identity at 40 digits (Z, A2, D4, E8, all scaled to min distance 2) + direct E8 shell enumeration vs 240·sigma3(n) | PASS |
| D | `logs/gateD_certifier.log` | certifier self-tests: even-multiplicity admission; rejection of simple crossings, wrong-side touches, non-prescribed roots | PASS |
| E | `logs/gateE_d23gate.log` | the d=23 protocol gate: unlocked + smoke certificate; full hunt deferred | UNLOCKED + SMOKED |

## Headline results

- **Certified frontier** (centre density, min-distance-2 normalisation;
  every value exactly certified, tripwire against achieved densities enforced):
  d=1: 0.550113 (m=17) · d=2: 0.382152 (m=13) · d=3: 0.391983 (m=11) ·
  d=4: 0.337033 (m=11) · d=8: 0.271338 (m=11) · d=23 smoke: 28.515 (m=9).
- **Poisson identities** closed to ≤ 1e-37 on four lattices with the exact
  shell data; E8 shell counts match 240·sigma3(n) by direct enumeration.
- **The cancellation ray exhibited**: the unstructured grid LP is unbounded
  (V(0) → 1.3e19 at d=2, m=13) — the first sortie's wall (ii), as
  re-diagnosed in consolidation, demonstrated empirically.
- **Parity law** (proven here): with the double-contact structure and
  V >= 0 everywhere, the degree m must be odd.
- **Theorem form settled**: the two-radius "(s/r)^d" formulation is a
  phantom; the authoritative positive-definite Cohn–Elkies statement
  (as quoted in Viazovska's d=8 paper) is what the engine implements.

## How to run

```bash
cd src
python3 run_gates.py          # full gate sequence (~1–2 min)
python3 smoke_core.py         # exact-engine smoke test only
python3 diag_plain_lp.py      # the unbounded-plain-LP diagnostic
```

Requirements: Python 3.10+, numpy, scipy (HiGHS), mpmath, sympy.
The orchestrator writes `certs/*.json`, `logs/*.log`, `gate_verdicts.json`,
`gate_report.md`, and `comparison_table.csv` relative to the package root.

## Certificate files

`certs/d{d}_cert.json` holds, per dimension: the exact rational beta, T_p,
prescribed omegas; the polynomial U in monomial and Laguerre bases; the dual
V; the exact bound square (a rational); a 40-digit decimal of the bound; the
certified contact radius r²; and the certification attempt trail. Every
polynomial coefficient is an exact integer pair.

## Provenance ledger

- **Exact (over Q):** every certificate claim — normalisation, contact
  multiplicities, half-line sign conditions, the bound value's square.
- **Numerical (witnesses only):** the float LP search (discarded after
  rounding), the 40-digit Poisson evaluations (agreement <= 1e-37), and the
  Gate-A Bessel witnesses (agreement <= 1e-15).
- **Cited:** the general-packing force of the Cohn–Elkies theorem (checked
  against Viazovska's quotation); the exact optima at d = 8, 24 (Viazovska;
  Cohn–Kumar–Miller–Radchenko–Viazovska) remain future reproduction work.

## Next rung

1. Deepen the certified frontier (degrees 25–40, longer cutting-plane
   budgets, beta refinement) toward the published six-digit LP values.
2. The d=23 hunt under the now-unlocked protocol, with arbitrary-precision
   conic solving (SDPA-GMP class) or an exact rational SOS re-solve behind
   it (remedy W2).
3. Reproduce the magic-function certificates at d = 8, 24 (modular forms;
   Heegner points) — Gate D's even-multiplicity admission is the
   representational prerequisite.
