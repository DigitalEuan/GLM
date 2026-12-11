# Phase P7: third-order and alternate-surplus donor search

## Decision

P7 produced one promotable temporary donor and one rejected isolated improvement. The accepted `(11,16,+7)` state crossed its live usefulness threshold and propagated to row 495. The `(9,20,+7)` state improved in isolation but remained above its threshold, so it was not used as evidence for a replay decision.

The isolated P7 pool scores `22.205572145065386`. This improves the frozen baseline by `0.00009162081686712711` and improves the isolated P6 pool by `0.00000028572026877782264`. The P7 result is temporary. The canonical pool and canonical gadget store were not modified.

## Why this phase was run

P6 showed that a new alternate-surplus family, `(9,18,+6)`, could change the exact chain topology and add row 854. P7 therefore tested nearby third-order dimension moves and alternate surplus values against the P6-augmented donor library. The search used real rectangle states from `src/evolve.py`, not a surrogate objective or synthetic candidate.

## Reproducibility

- Search date: 2026-12-11.
- Deterministic seed: `20261211`.
- Pilot budget: 20 seconds per family.
- Families: `(8,19,+7)`, `(10,18,+5)`, `(11,16,+7)`, `(13,16,+4)`, `(11,18,+5)`, `(12,18,+5)`, `(9,20,+7)`, `(10,20,+5)`.
- Search base: P6 candidate-check library.
- Replay base: verified P6 isolated pool.
- Canonical gadget-store SHA-256: `7e6dd608a2724c29d987d45bbe1eeebf719347bc34da1c6a3ea6e2eec40de3ce`.

The raw candidate records, logs, thresholds, temporary donor library, re-chain records, replay pool, exact export, verifier, and hashes are in this phase directory and the accompanying ZIP archive.

## Threshold gate

The live thresholds were read from the P6 candidate-check `need.txt`. Lower `f` is better.

| Family | Candidate `f` | Useful threshold | Gap `f-threshold` | Decision |
|---|---:|---:|---:|---|
| `(11,16,+7)` | `0.7613296836665633` | `0.761336020543362` | `-0.000006336876798740398` | accepted |
| `(9,20,+7)` | `0.7406112980311548` | `0.733979850362102` | `+0.00663144766905277` | rejected before replay |

Six families did not tighten during the pilot. Their unchanged states remain recorded in the run manifest and raw provenance.

The accepted candidate entered the combined temporary library. That library contained 1,005 donors and 103,348 gadget entries. It produced 515 re-chain records and one improved target for the accepted P7 family. The `(11,16,+7)` entry appeared in one Pareto library position with one directly covered row.

## Isolated replay

The replay used canonical donor ordering, the verified P6 pool as its starting pool, and the combined temporary P6/P7 candidate store. It found one improving chain in round 1 and stopped under the existing small-gain rule.

| Measurement | Frozen baseline | P6 isolated | P7 isolated |
|---|---:|---:|---:|
| Score | `22.205663765882246` | `22.205572430785654` | `22.205572145065386` |
| Exact certificates | 34 | 35 | 35 |
| Changed rows versus baseline | — | 632, 684, 854 | 495, 632, 684, 854 |
| New rows versus preceding phase | — | 854 | 495 |
| Closure changes | 0 | 0 | 0 |
| Maximum side/state error | `3.552713678800501e-15` | `3.552713678800501e-15` | `3.552713678800501e-15` |

Row 495 changed from side `22.761336040543362` to `22.761329683668738`. Its P7 chain was `(16,11,+7)` with `f=0.761330`, followed by `(6,10,+4)` with `f=0.757499`. The first gadget is limiting, which matches the threshold analysis for the transposed representation of `(11,16,+7)`.

The score gain from row 495 is approximately `0.000006356874624`, after the exact state is reconstructed and weighted by `1/sqrt(495)`. The P7 replay did not change rows 632, 684, or 854 relative to P6.

## Exact verification

The P7 verifier checked all 1,000 row keys and state shapes, finite values, side reconstruction, closure fixed-point behavior, exact certificate validity in the pool, exact validity of every exported certificate, and agreement between exported certificate row IDs and rows beating the source table by the project minimum-gain rule.

The result is `VERIFIED`. It contains 35 certificate rows. The canonical gadget-store hash remains unchanged. Row 692 remains at side `26.799583446309523`.

## Interpretation

P7 extends the same propagation mechanism seen in P4–P6. A small geometric reduction matters only after it crosses the row-family usefulness boundary. The accepted `(11,16,+7)` state crossed by about `6.3×10^-6`, entered the Pareto library, and replaced the prior limiting gadget in row 495. The rejected `(9,20,+7)` state demonstrates why isolated improvements must remain outside replay until threshold and clearance tests pass.

The new row is a score improvement without a certificate-count increase. This separates the two objectives again: P6 expanded the exact certificate set, while P7 reduced an existing certificate-bearing row's side through a lower-bloat chain. The P7 result supports continued threshold-aware neighborhood search, but it does not justify canonical promotion without the user’s authorization.

## Three-column verification ledger

| Step | Plain-English claim | Exact mathematical test | Executable witness | Status |
|---|---|---|---|---|
| 1 | The accepted candidate crosses its live threshold. | `0.7613296836665633 < 0.761336020543362` | `threshold_gate.json` | verified numerically |
| 2 | Row 495 improves in the isolated replay. | `22.761329683668738 < 22.761336040543362` | `p7_verification.json` | verified numerically |
| 3 | The full P7 pool is internally geometrically consistent. | `shape(state_n)=(n,3)` and `|side(state)-side|<1e-10` | `verify_p7.py` | verified |
| 4 | Closure is a fixed point. | `closure(pool)=pool` | `verify_p7.py` | verified |
| 5 | Exact certificates are valid. | `verify_certificate(cert_n)=True` for all 35 rows | `verify_p7.py` and `export/` | verified |
| 6 | The canonical store remains untouched. | SHA-256 equals the frozen canonical hash | `p7_verification.json` | verified |

The empirical claims about geometric search behavior and propagation are recorded as observed results from the executable campaign. No Lean formalization was attempted because the rectangle optimizer and exact certificate verifier are empirical software components rather than closed mathematical propositions in this phase.

## Files and promotion state

The complete file list is recorded in `FILE_MANIFEST.txt`. The P7 pool, temporary candidate store, and exact exports are review artifacts. No canonical data file was promoted, and no Git commit or push was made.
