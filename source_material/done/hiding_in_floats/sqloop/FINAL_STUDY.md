# Squares in Squares: final study record

## Result

The final canonical pool has score `22.20511073830447` over rows `n=1..1000`. Lower is better. It contains 37 exact certificates, has zero closure changes, and has maximum reconstructed side error `3.552713678800501e-15`.

The last improvement came from a real geometric realization of the `(9,18,+6)` rectangle family. Its measured bloat was `f=0.7168974811842261`. The live usefulness threshold was `0.725725102020769`, so the candidate crossed the exact propagation gate by `0.008827620836542871`.

The candidate was tested in an isolated replay before promotion. It improved the P7 score from `22.205572145065386` to `22.20511073830447`. The changed rows were 796, 854, and 913. Exact certificates increased from 35 to 37.

The promoted canonical replay found zero further improvements. The canonical gadget store contains 90 validated gadgets and has zero containment violation.

## Method

The project searches for rectangular patches containing `w*h+d` unit squares inside a `(w+f) x (h+f)` frame. A chain of patches is composed across a square grid. The chain side is controlled by the largest `f` in the chain.

The loop has four stages:

1. Search real rectangle geometry with the optimizer.
2. Build exact donor libraries and re-chain records.
3. Compose candidate chains and certify them with exact arithmetic.
4. Replay the deterministic pool, apply closure, export certificates, and verify all 1,000 rows.

The usefulness threshold is the key filter. A candidate can be geometrically smaller than its starting state and still be useless to the global score if it does not cross the threshold imposed by the current donor library. This gate prevented approximate candidates from being counted as improvements.

## Score-led findings

The early active families near `F≈0.608713` and `F≈0.637029` were already close to saturation under the tested topology. Repeated pilots found local tightening but no useful propagation for several neighboring shapes.

The successful path was to search neighboring surplus families and then inspect how they re-chained. Phase P4 found `(9,16,+4)`. Phase P5 found `(9,17,+4)`. Phase P6 found the first useful `(9,18,+6)` realization and added row 854. Phase P7 found a separate `(11,16,+7)` realization that improved row 495. P8 was a negative threshold-aware pilot. P9 retook the active family and did not find a replay-eligible donor.

The bridge realization then reduced the limiting bloat of the `(9,18,+6)` family enough to affect three rows. The exact chains were:

- Row 796: two `(9,18,+6)` gadgets.
- Row 854: `(19,11,+7)+(9,18,+6)`.
- Row 913: two `(9,18,+6)` gadgets plus `(2,2,+1)`.

The result shows that the useful search unit is not an isolated rectangle alone. It is a geometric state together with its threshold, Pareto position, re-chain coverage, and exact composition behavior.

## What did not work

Several searches produced lower isolated `f` values without useful global propagation. The active-family retake and the P8 fourth-order pilot stopped at the threshold gate. Whole-row squeezing produced changes below the meaningful promotion scale. Public packings and flush-corner variants did not produce a score improvement.

These negative results are part of the study. They define the current search wall and prevent repeated work based only on local geometric improvement.

## Verification and promotion

The bridge candidate was added to a temporary P7-derived donor store. Exact preparation produced 1,006 donors, 103,091 library entries, and 514 re-chain records. The isolated replay exported and verified 37 certificate rows.

After explicit authorization, only the bridge candidate was promoted. The five historical P7 temporary candidates were not merged into the canonical gadget store. The verified bridge pool replaced `data/best_pool.pkl`.

Pre-promotion backups are retained in `out/bridge_replay_20261211/canonical_backup_20261211T163200NZ/`. The promotion manifest records the before and after hashes. No GitHub submission-table promotion was performed; this project-level promotion updated only the sqloop canonical pool and gadget store.

## Reproduce the final state

From this directory, with the project virtual environment active:

```bash
python3 -I src/verify_gadgets.py data/gadgets.jsonl
python3 -I src/loop.py --rounds 12 --name canonical_regression \
  --extra data/best_pool.pkl --gadgets data/gadgets.jsonl
python3 -I src/export.py out/canonical_regression/pool.pkl \
  --to out/canonical_regression/export
```

The regression should report zero improved targets, zero closure changes, score `22.20511073830447`, and an export of 37 exact certificates.

The complete bridge replay, promotion, certificates, backups, logs, manifests, and verification files are in [`out/bridge_replay_20261211.zip`](out/bridge_replay_20261211.zip). The detailed living records are [`DEVELOPMENT_PLAN.md`](DEVELOPMENT_PLAN.md), [`WHITEBOARD.md`](WHITEBOARD.md), and [`out/bridge_replay_20261211/REPORT.md`](out/bridge_replay_20261211/REPORT.md).

## Scope and provenance

The work was performed in a separate takeover copy of the GLM repository. The implementation is an independent sqloop pipeline using exact certificate checks and deterministic donor ordering. The chain idea follows the multi-gadget fault-line construction associated with Chris Deotte's Kaggle work, as documented in the project README.

The final state is a reproducible endpoint for this GLM study. Future work should begin from the promoted canonical pool and gadget store, use the usefulness threshold as the first gate, and retain exact replay and certificate verification for every claimed score change.
