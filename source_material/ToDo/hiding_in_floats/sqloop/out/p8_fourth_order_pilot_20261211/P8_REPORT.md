# Phase P8: fourth-order expansions and cross-family grafting

## Decision

P8 completed its bounded pilot and stopped before donor enumeration. Three of eight families tightened geometrically, but none crossed its live usefulness threshold from the P7-augmented library. The closest candidate was `(12,16,+7)`, which remained `0.011095486057039472` above threshold. No P8 state was replayed and no canonical file was changed.

## Row 495 comparison

P7 improved row 495 from the P6 side `22.761336040543362` to `22.761329683668738`. Both pools use the same recorded two-gadget chain signature:

`(16,11,+7)+(6,10,+4)`

The limiting first gadget has bloat `0.761336` in P6 and `0.761330` in P7. Both rows have shape `(495,3)` and an exact certificate. The P7 state has a bounding-box side reduction of `6.356874624913189×10^-6`. Same-index coordinate comparison is not a valid identity test for the composed packing, but it records the structural change: 255 of 495 indices move by more than `1e-9`, with maximum displacement `17.696909300283355` and mean displacement `0.3175652723405657`. The state hashes are preserved in `row495_comparison.json`.

The chain signature stayed fixed while the composed geometric realization changed. The P7 improvement therefore came from a lower-bloat realization inside an existing donor composition, rather than from a new row-level chain topology.

## P8 design

P8 searched eight previously untested families for 20 seconds each with deterministic seed `20261211`. The set combined a fourth-order surplus expansion `(14,16,+8)` with cross-family candidates near the `(19,11,+7)`, `(9,18,+6)`, and `(11,16,+7)` boundary:

`(11,19,+7)`, `(14,16,+8)`, `(10,17,+5)`, `(11,17,+5)`, `(12,17,+5)`, `(10,18,+6)`, `(11,18,+6)`, `(12,16,+7)`.

The search used the P7 candidate-check library. The P7 replay pool remained reserved as the replay base, but no replay gate was reached.

## Threshold results

| Family | Candidate `f` | Live threshold | Gap `f-threshold` | Decision |
|---|---:|---:|---:|---|
| `(10,18,+6)` | `0.7190687823874953` | `0.703996472959107` | `+0.01507230942838833` | reject |
| `(12,16,+7)` | `0.7613287949591445` | `0.750233308902105` | `+0.011095486057039472` | reject |
| `(11,18,+6)` | `0.7158328620672059` | `0.699596285063103` | `+0.01623657700410286` | reject |

The remaining five families did not tighten during the pilot. Their raw input configuration and search log are retained. Because every tightened candidate remained above its usefulness threshold, the P8 stop rule correctly prevented donor-library construction and full-pool replay.

## Interpretation

P8 did not find a propagating fourth-order or cross-family donor. The result narrows the current search region. Geometric tightening near the P7 family is not sufficient by itself; the candidate must approach the row-specific usefulness floor by at least the Pareto and re-chain margin. The closest P8 state is still more than four orders of magnitude farther from its threshold than the P7 crossing margin.

Row 495 shows a separate structural point. A repeated chain signature can improve through a new realization without changing the chain combinatorics. Future searches should therefore distinguish donor bloat improvement inside an existing composition from genuinely new graft topologies.

## Verification status

The P8 pilot is an approximate-search phase only. No candidate crossed the exact promotion gate, so no P8 replay, certificate export, or 1,000-row pool verification was warranted. The P7 verified pool remains the comparison state. The canonical pool and gadget store remain untouched.
