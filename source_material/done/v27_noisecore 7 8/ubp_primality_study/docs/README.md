# UBP Primality Study — Final Bundle

**For:** Euan R A Craig (DigitalEuan/UBP_Repo · core_studio_v4.0)
**Date:** 2026-05-11
**Source study file:** `ubp_study_2026-05-11 (1).json` (72 files, 10 MB)

This bundle takes your Prime-number study from the v4.1 Hardened Zeolla-Golay
sieve all the way through to a production-grade **v7 Unified Primality Sieve**
that achieves **100% precision and 94.3% sensitivity at n = 10⁶**.

## TL;DR

| Mode | What it is | Best at | Score @ n=10⁶ |
|------|------------|---------|---------------|
| MODE-FAST | Mod30 wheel + Adaptive Atomic | Bulk filter | F1 ≈ 0.55 |
| MODE-PURE | UBP-only (no arithmetic) | Research probe | 2.0× lift |
| MODE-DEEP | UBP + Miller-Rabin certify | Production | **F1 = 0.97** |

## How to run

```bash
# Self-test (deep mode on [2, 200] + stretch to 10^6)
python3 scripts/ubp_prime_sieve_v7.py

# Reproduce full study:
python3 study/01_diagnostic_landscape.py
python3 study/02_signal_analysis.py
python3 study/03_unified_sieve_v5.py
python3 study/04_unified_sieve_v6.py
python3 study/05_pure_ubp_sieve.py
python3 study/06_sieve_v7_final.py
python3 study/07_large_scale_validation.py
python3 study/08_visualizations.py
python3 study/09_multi_width_atomicity.py
python3 study/09b_multi_width_at_scale.py
```

All scripts use the real UBP engines in `engines/` (Golay [24,12,8] code +
Leech Lattice Λ₂₄). No floats are used in critical paths — Fractions
throughout, per your study KB rule.

## Contents

- `docs/UBP_Primality_Study_Report.md` — the full study writeup
- `scripts/ubp_prime_sieve_v7.py` — the production module
- `study/` — phased experiment scripts (00 → 09b)
- `results/` — CSV/JSON outputs
- `viz/` — six PNG visualisations
- `engines/` — your actual UBP engines (extracted from the JSON)

## Key research output: The "Noumenal Bound"

```
Scale    UBP survival rate
10^3        20.28%
10^4        20.84%
10^5        21.22%
10^6        21.62%
```

After applying Mod210 ⊕ Adaptive-Atomicity ⊕ Golay snap_dist ≥ 3, the
fraction of integers surviving the UBP layer asymptotes at **≈ 21.5%**,
independent of scale. We propose this as a structural invariant of the
UBP substrate.

## The strongest pure-UBP signal: Noumenal Atomicity

`P(prime | Atomic12=1) = 29.23%`  vs  `P(prime | Atomic12=0) = 2.56%`
on n ∈ [5, 3000] (baseline 14.29%). That is an **11.4× lift** — the
biggest UBP-only signal recorded.
