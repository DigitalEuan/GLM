# `scripts/` — the refined UBP unified script

## `ubp_unified_v5.py` (version 5.5.0, "audit-aligned")

Same file name, same public API and same command-line interface as the version
shipped with the study (v5.4.0, preserved unmodified in
[`../archive/data/ubp_unified_v5.py`](../archive/data/ubp_unified_v5.py)).
Nothing that existed was removed; the new material is additive and carries the
results of the Lean 4 audit into the code.

Standard library only — no dependencies.  Python 3.9+.

### Quick start

```bash
cd scripts
python3 ubp_unified_v5.py --test        # full test suite (196 checks); non-zero exit on failure
python3 ubp_unified_v5.py --audit       # verdict ledger + every certified interval re-checked
python3 ubp_unified_v5.py --evidence    # the bit-score ledger
python3 ubp_unified_v5.py --physics     # particle atlas, now with the evidence ledger below it
python3 ubp_unified_v5.py               # default: full problem-set run + JSON and markdown report
```

All the v5.4.0 flags (`--run`, `--calibrate`, `--leech`, `--monster`, `--bw N`,
`--triad`, `--demo`, `--output`) behave exactly as before.

### What is new in 5.5.0

A new **audit layer** (Part 2B of the file).  Every number in it is recomputed in
exact rational arithmetic and checked against the interval that the Lean proof
certifies, so the script and the proofs cannot drift apart silently:

| object | what it gives you |
|---|---|
| `AuditLedger` | the claim-by-claim verdict ledger — `by_id`, `by_group`, `corrections`, `summary`, `as_markdown` |
| `VerifiedSeeds` | `PI`, `PHI`, `E`, `MONAD`, `HULL`, `WOBBLE`, `LEAK`, `Y` as exact `Fraction`s; `check()` verifies each against its certified interval; `alternative_hulls()` shows that reading 13 out of the seeds is a choice of monomial |
| `LeagueFormulas` | the League 1–4 formulas, `table()` of relative errors vs certified intervals, the corrections `factorisation_check`, `second_order_is_linear`, `rho_lambda_error_report`, `muon_analogues`, the optimality search `alpha_r3_optimal_coefficient`, and `substitution_table` |
| `EvidenceLedger` | `generic_guarantee`, `bits`, `table()`, `capacity_bits` — how much each numerical agreement is worth over the accuracy a lattice of candidate values gives away for free |
| `PackingAnalysis` | `ball`, `perfect_lengths` (returns `[7, 23]`), `golay_report` — why 23 is forced and 24 is a parity extension |
| `SeedProvenance` | which layer each seed can come from, `phi_is_two_cos_pi_over_five`, `plastic_number`, `cheapest_report`, `badly_approximable` |
| `GolayStability` | the League-2 results in their audited form: all 2325 patterns of weight ≤ 3 corrected, the weight-4 decoding boundary, the 12-flip Class-B threshold |
| `audit_report()` | one call returning all of the above |

Other changes:

* `GolayCodeEngine` gains `is_codeword`, `nearest_codeword`, `decode_complete`
  and the constants `MIN_DISTANCE`, `CORRECTION_RADIUS`, `COVERING_RADIUS`.
  `snap_to_codeword` is unchanged in behaviour and now documented as what it is:
  a bounded-distance corrector for weight ≤ 3.
* `LeechLatticeEngine.kissing_sqrt_report()` — 196560 is not a perfect square.
* `get_ultimate_predictions()` returns an extra `evidence` block; use
  `NON_PARTICLE_KEYS` when iterating over the result.
* A duplicated block of assignments in the particle-physics constructor was
  removed.
* Test suite section `[P]` adds 53 checks covering the whole audit layer.

### What did not fit in

See [`../docs/V5_EXCLUSIONS.md`](../docs/V5_EXCLUSIONS.md): the claims that are
wrong (and how the script handles the corrected version), the ones that are open
mathematics, the ones that are interpretation rather than mathematics, the
figures in the source material that cannot be reproduced at all, and the code
paths that are kept for compatibility but are not part of the verified core.

### Where the numbers come from

Every certified interval quoted in the audit layer names the Lean theorem that
established it, in [`../UBP/`](../UBP), [`../FirstPrinciples/`](../FirstPrinciples)
or [`../Projection/`](../Projection); the ledger is
[`../docs/VERDICTS.md`](../docs/VERDICTS.md).
