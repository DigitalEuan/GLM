# Preliminary graft-topology exploration

## Result

The exact P7-augmented donor library already contains useful cross-family evidence. The `(11,16,+7)` family reaches row 495 with companion `(6,10,+4)`. The normalized `(11,19,+7)` family reaches six re-chain rows and bridges to `(9,18,+6)` at row 854. This supports a graft-first next phase, but it does not yet establish a new score improvement.

## Exact library and re-chain scan

The scan used `src/keystones.py` outputs from the P7 candidate-augmented library. It did not synthesize chains or alter the pool.

| Family | Best library `f` | Re-chain rows | Main companions | Limiting observations |
|---|---:|---|---|---|
| `(11,16,+7)` | `0.761329683666563` | `495` | `(6,10,+4)` | `(11,16,+7)` limits row 495 |
| `(11,19,+7)` | `0.721540003440051` | `687, 796, 854, 913, 975, 976` | `(6,15,+4)`, `(8,17,+5)`, `(9,18,+6)`, `(11,18,+6)`, `(11,20,+8)` | limits four of six records; `(9,18,+6)` limits row 854 |
| `(9,18,+6)` | `0.725725122017899` | `854` | `(11,19,+7)` | limits row 854 |

The analyzer normalizes dimension transposes, so `(19,11,+7)` is reported as `(11,19,+7)`.

The `(11,19,+7)` library has a close Pareto pair at `f=0.721540003440051` with clearance coordinates `(brc,tlc)=(0.000152306503285,0.000269902406737)` and its transpose. The row-854 pair uses `(11,19,+7)+(9,18,+6)`, with `(9,18,+6)` as the limiting donor at the P6/P7 value.

## Alternative active-family objective

`src/alternative_topology_objective.py` was drafted and tested on the real P9 `(15,9,+3)` candidate. Its threshold-first objective is:

`f + 1000*max(f - useful_threshold, 0) + measured_topology_tiebreak`.

The candidate has `f=0.8910621309244373`, a fresh useful threshold of `0.606601701628003`, and a gap of `0.28446042929643434`. The resulting objective is `285.35152051201663`, so the candidate is correctly classified as non-promotable despite being lower than its starting `f=0.999`.

The topology tie-break records order-independent measured features: x/y extents, z-span, angular spread, tilted-square fractions, and related geometry descriptors. It is a triage objective only. Exact usefulness thresholds, donor enumeration, certificate construction, and replay remain the acceptance tests.

## Next use

The next graft pilot should focus on the existing bridge `(11,19,+7)+(9,18,+6)` and test whether a new realization lowers the limiting `0.725725122...` donor or opens a new companion around row 854. The `(11,16,+7)` branch remains a separate score target around row 495. P9's rejected active-family state should not be replayed without a new objective that approaches `0.606601701628003`.
