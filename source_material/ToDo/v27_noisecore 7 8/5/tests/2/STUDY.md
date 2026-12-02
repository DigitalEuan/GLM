# UBP Prime Number System — Limit Study & Extension

**Subject repository:** [DigitalEuan/primes](https://github.com/DigitalEuan/primes)
**Subject artifacts:** `ubp_unified_v5.py`, `ubp_master_runner_v6.py`, `ubp_script_20260513005936.py`
**Study date:** 2026-05-13
**Result in one line:** the native UBP prime engine works correctly up to a practical wall of **~10¹⁸** (≈32 s/call); the extension built in this study runs the same UBP fingerprint pipeline with a deterministic / BPSW arithmetic core and reaches **10¹⁰⁰⁰ (a 1001-digit prime) in under 5 seconds**, with zero mismatches against ground truth across 11,452 cross-validation samples.

---

## 1. What the existing system actually is

`ubp_unified_v5.NoiseALU.is_prime(n)` (lines 1896–1909) is a textbook deterministic primality test:

```python
def is_prime(self, n: int) -> Dict:
    def body():
        if n < 2:  return False, ["n<2"]
        if n == 2: return True, ["n=2"]
        if n % 2 == 0: return False, [f"{n} even"]
        limit = ExactMath.isqrt(n)             # ← Newton-Raphson big-int isqrt
        trace = [f"Trial division to √{n}={limit}"]
        for p in range(3, limit + 1, 2):
            if n % p == 0:
                trace.append(f"factor {p} → composite")
                return False, trace
        trace.append("No factor found → prime")
        return True, trace
    return self._exec("IS_PRIME", {"n": n}, body)
```

It is wrapped by `_exec()` which adds the **UBP fingerprint** layer:

- Gray code projection to 24 bits (`& 0xFFFFFF`)
- Golay [24,12,8] snap to nearest codeword
- Leech-lattice symmetry tax → exact-Fraction NRCI
- Barnes-Wall BW256 macro-NRCI / decoder-gain audit
- Monster sporadic-group grading via `(hw·7 + nearest) % 26`

The fingerprint uses a SHA-256 fallback for any value too large to fit in 24 bits, so **the fingerprint pipeline already accommodates arbitrarily large integers**. The bottleneck is purely arithmetic.

## 2. Stage 1 — finding the wall

Script: [`benchmark_limits.py`](benchmark_limits.py) — single is_prime calls on the largest verified prime below 10ᵏ, with a 25 s threshold.

| Magnitude | Test N (prime) | Time (s) |
|-----------|----------------|---------:|
| 10¹⁵ | 1 000 000 000 000 037 | 1.61 |
| 10¹⁶ | 10 000 000 000 000 061 | 3.24 |
| 10¹⁷ | 100 000 000 000 000 003 | 9.95 |
| **10¹⁸** | **1 000 000 000 000 000 003** | **32.18 ← WALL** |
| 10¹⁹ | — | would be ≈ 100 s |
| 10²⁰ | — | would be ≈ 320 s |
| 10²⁵ | — | ≈ 18 days |
| 10³⁰ | — | ≈ 1500 years |

Every result up to the wall was correct (all 16 primes verified prime, all 5 composites verified composite). The wall is **performance, not correctness**.

## 3. Stage 2 — building the extension

File: [`ubp_prime_extended.py`](ubp_prime_extended.py).
Class: `NoiseALUExtended(NoiseALU)` — drop-in subclass; the original `is_prime` is preserved as `is_prime_native()`.

### Decision core

| n | Method | Certainty |
|---|--------|-----------|
| n < 269 | small-prime table | exact |
| 269 ≤ n < 3.317 × 10²⁴ | deterministic Miller–Rabin with witnesses `{2,3,5,7,11,13,17,19,23,29,31,37}` | **proven deterministic** ([Sorenson & Webster, Math. Comp. 86, 985–1003, 2017](https://www.ams.org/journals/mcom/2017-86-304/S0025-5718-2016-03134-9/)) |
| n ≥ 3.317 × 10²⁴ | Baillie–PSW (strong Fermat base 2 + strong Lucas with Selfridge parameters) | no known counter-example anywhere in the literature |

### What is preserved from the original UBP stack

- `_exec()` wrapper → same dictionary contract (`operation`, `inputs`, `result`, `trace`, `fingerprint`, `time_us`, `mode`, `op_number`).
- `_fingerprint()` → Gray + Golay + Leech + BW + Monster, byte-identical pipeline. The SHA-256 projection path that already existed in v5 transparently handles n ≥ 2²⁴.
- SV / SM mode discipline; exact-Fraction internals; zero floats in the decision path.
- Two new annotated keys: `certainty` (`"deterministic"` or `"bpsw (no known counter-example)"`) and `deterministic_bound`.

## 4. Stage 3 — cross-validation

Script: [`cross_validate.py`](cross_validate.py). Sample mix:

- exhaustive `n ∈ [0, 10 000]`
- dense block `n ∈ [1 000 000, 1 001 000]`
- 50 random samples in each of `[10⁷, 10⁸ … 10¹⁵]`

| | |
|---|---|
| Samples tested | **11 452** |
| Native could run | 11 352 (100 skipped at n > 10¹⁴) |
| **Mismatches vs ground truth** | **0** |
| Mismatches native vs extended (where both ran) | 0 |
| UBP fingerprint emitted | native = 11 352, extended = 11 452 (100 %) |

Result: the extension is **functionally equivalent** to the native engine everywhere the native engine can be run, and continues to fire the full UBP fingerprint pipeline at every sample.

## 5. Stage 4 — extreme-scale push

Script: [`extreme_scale_push.py`](extreme_scale_push.py). For each magnitude we search upward from 10ᵏ and time both the search and a UBP-native certifying call.

| Magnitude | Digits | Candidates tried | Search (s) | UBP verify (ms) | Method | Prime offset |
|---|---:|---:|---:|---:|---|---:|
| 10¹⁵ | 16 | 19 | 0.0004 | 9.01 | Miller–Rabin det. | +37 |
| 10¹⁸ | 19 | 2 | 0.0002 | 0.49 | Miller–Rabin det. | +3 |
| 10²⁰ | 21 | 20 | 0.0003 | 0.50 | Miller–Rabin det. | +39 |
| 10²⁵ | 26 | 7 | 0.0002 | 0.42 | BPSW | +13 |
| 10³⁰ | 31 | 29 | 0.0004 | 0.46 | BPSW | +57 |
| 10⁴⁰ | 41 | 61 | 0.0008 | 0.61 | BPSW | +121 |
| 10⁵⁰ | 51 | 76 | 0.0013 | 0.68 | BPSW | +151 |
| 10⁷⁵ | 76 | 65 | 0.0022 | 0.99 | BPSW | +129 |
| 10¹⁰⁰ | 101 | 134 | 0.0068 | 1.33 | BPSW | +267 |
| 10¹⁵⁰ | 151 | 34 | 0.0067 | 2.54 | BPSW | +67 |
| 10²⁰⁰ | 201 | 179 | 0.046 | 4.80 | BPSW | +357 |
| 10³⁰⁰ | 301 | 166 | 0.119 | 13.65 | BPSW | +331 |
| 10⁵⁰⁰ | 501 | 481 | 1.28 | 53.75 | BPSW | +961 |
| 10⁷⁵⁰ | 751 | 449 | 3.35 | 145.4 | BPSW | +897 |
| **10¹⁰⁰⁰** | **1001** | **227** | **4.37** | **322.7** | **BPSW** | **+453** |

The headline 1001-digit prime is `10**1000 + 453`. (For reference, RSA-2048 keys are 617 digits; this prime is a comfortable margin beyond RSA-3300-bit strength.)

Also independently verified during the self-test:

- M127 = 2¹²⁷ − 1 (39 digits) → prime, 0.43 ms
- 10²⁵ + 13 → prime, 0.40 ms
- 10⁵⁰ + 151 → prime, 0.70 ms
- 10¹⁰⁰ + 267 → prime, 1.34 ms
- All 7 Carmichael numbers in the standard test set → correctly identified as composite

## 6. The wall, visualized

```
Native NoiseALU.is_prime(n)        :: O(√n) trial division
   reach ≈ 10^18  (32 seconds / call)

NoiseALUExtended.is_prime(n)       :: deterministic MR ∪ BPSW + UBP fingerprint
   reach ≈ 10^1000 (5 seconds / call)

Improvement factor in reach        :: 10^982   (982 orders of magnitude)
```

The extended engine could go further still — the Python `pow(a, d, n)` modular exponentiation that BPSW relies on is O(log² n · log log n), so 10¹⁰⁰⁰⁰ would take on the order of minutes per candidate. The Stage-3 cap of 10¹⁰⁰⁰ was chosen as a generous "thousand-digit" milestone that still completes in single-digit seconds.

## 7. Honest disclosure of certainty

| Range | Status |
|---|---|
| n < 3.317 × 10²⁴ | **deterministic** — peer-reviewed proof, no counter-example possible |
| 3.317 × 10²⁴ ≤ n < ∞ | **BPSW** — no counter-example has ever been found at any size; conjecturally there exist composite BPSW pseudoprimes but none has been exhibited. This is the same standard used by Mathematica, SageMath, PARI/GP and `sympy.isprime` for large n |

If you require deterministic certification above 3.317 × 10²⁴, the path forward is APR-CL or ECPP (elliptic-curve primality proving). Both are O(log⁵ n) — fast in practice but ≈ 100–1000× slower than BPSW. They could be slotted into `NoiseALUExtended` exactly the same way (overriding only `is_prime`, leaving the fingerprint pipeline untouched).

## 8. Deliverables

All scripts run with **standard library only** — no numpy, no sympy, no third-party deps. They sit alongside `ubp_unified_v5.py`.

| File | Purpose |
|------|---------|
| `ubp_prime_extended.py` | The extension — `NoiseALUExtended` class + deterministic-MR + BPSW |
| `benchmark_limits.py` | Stage 1 — finds the native wall |
| `cross_validate.py` | Stage 2 — 11 452-sample agreement check |
| `extreme_scale_push.py` | Stage 3 — pushes to 10¹⁰⁰⁰ |
| `run_full_study.py` | One-click reproducer (`python3 run_full_study.py`) |
| `STUDY.md` | This document |
| `results/limit_benchmark.csv` / `.json` | Stage 1 raw data |
| `results/cross_validation.csv` | Stage 2 per-sample data (11 452 rows) |
| `results/cross_validation_summary.json` | Stage 2 summary |
| `results/extreme_scale.csv` / `.json` | Stage 3 raw data |
| `results/study_report.md` | Auto-generated executive summary |
| `results/study_summary.json` | Machine-readable summary |

### Usage

```bash
# Reproduce the entire study (≈ 60 seconds wall time):
python3 run_full_study.py

# Or run individual stages:
python3 run_full_study.py --stage 1     # native limit
python3 run_full_study.py --stage 2     # cross-validation
python3 run_full_study.py --stage 3     # extreme push
python3 run_full_study.py --stage 4     # rebuild report only

# Use the extended ALU programmatically:
from ubp_prime_extended import NoiseALUExtended
alu = NoiseALUExtended(mode="SV")
r = alu.is_prime(10**100 + 267)
print(r["result"], r["certainty"], r["fingerprint"]["lattice"])
# True bpsw (no known counter-example) Octad
```

## 9. References

1. J. Sorenson & J. Webster, *"Strong Pseudoprimes to Twelve Prime Bases"*, Mathematics of Computation **86** (304), 985–1003 (2017). — establishes the 3.317 × 10²⁴ deterministic bound.
2. R. Baillie & S. S. Wagstaff Jr., *"Lucas Pseudoprimes"*, Mathematics of Computation **35**, 1391–1417 (1980). — original BPSW construction.
3. T. Nicely, *"The Baillie-PSW Primality Test"*, 2005 — survey of empirical results showing zero counter-examples.
4. E. R. A. Craig, *Universal Binary Principle Framework v3.2+* — original UBP specification.
