# sqloop whiteboard

**Updated:** 2026-12-11 — P6 found an alternate-surplus donor; isolated replay verified

## Current verified state

- Pool size: 1,000 rows.
- Score: `22.205663765882246`; lower is better.
- Exact certificates: `34`.
- Chain lengths: 32 two-gadget, 1 three-gadget (`n=968`), and 1 four-gadget (`n=450`).
- Closure changes at the final pool: `0`.
- Baseline-repeat changed rows: `0`.
- Maximum stored-side/recomputed-side error: `3.552713678800501e-15`.
- `n=692` side: `26.799583446309523`.
- Canonical gadget-store SHA-256: `7e6dd608a2724c29d987d45bbe1eeebf719347bc34da1c6a3ea6e2eec40de3ce`.
- Phase 0 donor count: `1,089`; phase 0 library entries: `103,248`.
- Phase 0 re-chain count: `515`; plain-grid rows: `445`; unexplained rows: `40`.

## What the distribution teaches us

- The `F≈0.608713` plateau occurs at rows `631, 682, 735, 790, 968`. Its row-weight sum is `0.182706526839344`.
- The `F≈0.637029` plateau occurs at rows `490, 535, 683, 736, 791, 792, 849, 908`. Its row-weight sum is `0.302129027075769`.
- A uniform side reduction of `0.001` across those plateau rows would be worth approximately `0.000182707` and `0.000302129` score points respectively.
- The lower `F≈0.608713` family has the stronger demonstrated certificate gains. Its eight certificate-bearing rows contributed `0.000765419` of weighted score gain in the current export.
- The `F≈0.637029` family is broader, but its seven certificate-bearing rows contributed only `0.00000003633` of weighted score gain in the current export. The family is structurally repeated but nearly saturated.

## Propagation diagnosis

The isolated candidates do not currently propagate:

| Type | Candidate `f` | Current useful threshold | Gap |
|---|---:|---:|---:|
| `(9,15,+4)` | `0.707106781190689` | `0.686999155494556` | `0.020107625696133` |
| `(11,16,+5)` | `0.707106781190976` | `0.692388139204000` | `0.014718641986976` |

Both candidates are present in the replay donor library. The replay emitted zero target chains because each candidate remains above the largest bloat that can improve any current row for its type.

## Phase 0 live thresholds

- `(9,15,+3)` and `(15,9,+3)`: best library `f=0.608712578455327`; useful threshold `f=0.606601701628003`; gap `0.002110876827324`.
- `(11,16,+4)` and `(16,11,+4)`: best library `f=0.637029420867055`; useful threshold `f=0.637029401461108`; gap `0.000000019406`.
- `(9,15,+4)`: best phase 0 library `f=0.723968265808784`; useful threshold `f=0.686999155494556`.
- `(11,16,+5)`: best phase 0 library `f=0.741951300888999`; useful threshold `f=0.692388139204000`.
- Phase 0 donor SHA-256: `c1a1cca932831688d5b4b86f4c63276b05173fad639cefd0472c71971b8f4663`.
- P1 pilot on the canonical `(9,15,+3)` orientation produced zero tightened candidates in 25 seconds; no full replay was run.
- P2 pilot on the canonical `(11,16,+4)` orientation produced zero tightened candidates in 30 seconds; no full replay was run.
- P2 therefore found no Pareto-boundary change under the tested hop topology. Its measured useful-threshold gap remains `1.9405947e-8`.
- P3 tested the two failed neighbouring families for 30 seconds. `(9,15,+4)` did not tighten; `(11,16,+5)` tightened to `0.7398742829165137`, still `0.047486143712513695` above its useful floor `0.692388139204000`. No replay was run.
- P4 searched six real neighboring dimension/surplus families for 20 seconds each with seed `20261211`. Three tightened. The `(9,16,+4)` candidate reached `0.6427775235262843`, below its useful threshold `0.642777790874186` by `2.6734790170568346e-7`.
- The accepted candidate entered the temporary donor library and produced `514` exact re-chain records. The isolated full replay changed rows `632` and `684`, reducing each side by `2.8734534041063853e-7`.
- Isolated replay score: `22.205663743465337`, gain `2.2416909217781722e-8`; closure changes `0`; maximum side error `3.552713678800501e-15`; exact certificate count remained `34` and all certificates verified.
- Re-chain inspection showed the P4 donor replaced the limiting `(16,9,+4)` gadget in both rows: row `632` used `(9,16,+4)+(9,15,+3)`, while row `684` used two `(9,16,+4)` gadgets.
- P5 searched six neighbors using the P4-augmented library. `(9,17,+4)` reached `0.6425707025506604`, below its live threshold `0.642777790874186` by `0.0002070883235255616`.
- The P5 donor produced `515` re-chain records and replaced the P4 donor as the limiting gadget in both rows. Row `632` used `(9,17,+4)+(9,15,+3)`; row `684` used two `(9,17,+4)` gadgets.
- P5 isolated replay score: `22.20564760856827`, gain `0.00001615731397563991` versus baseline and `0.000016134897066422127` versus P4. Rows `632` and `684` each improved by `0.00020710835600112887`.
- P6 searched eight second-order or alternate-surplus families using the P5-augmented library. `(9,18,+6)` reached `0.7257251220178986`, below its live threshold `0.727922043291107` by `0.002196921273208363`.
- The P6 donor entered two Pareto library entries and produced `514` re-chain records. Its isolated replay added row `854`, using `(19,11,+7)+(9,18,+6)` with the `(9,18,+6)` gadget limiting at `0.725725122017899`.
- P6 isolated replay score: `22.205572430785654`, gain `0.00009133509659164929` versus baseline and `0.00007517778261938` versus P5. Rows `632`, `684`, and `854` improved. Exact certificates rose to `35`; all verified.

## Working hypotheses

1. **Score hypothesis:** the next search should attack the repeated active chain types `(9,15,+3)` and `(11,16,+4)` before spending a large budget on the currently non-propagating `d=4` and `d=5` neighbours.
2. **Threshold hypothesis:** any search for `(9,15,+4)` must target `f < 0.686999155494556`; any search for `(11,16,+5)` must target `f < 0.692388139204000`. A result above these values is an isolated diagnostic, not a donor candidate.
3. **Certificate hypothesis:** lower-bloat improvements to the `F≈0.608713` active family are more likely to improve the score than certificate-count expansion using the already-saturated `F≈0.637029` family.
4. **Topology hypothesis:** if active-family polishing stalls, the useful next move is a new chain topology that changes the Pareto boundary, not another replay of the same candidate shapes.

## Decisions

- Keep the verified 34-certificate pool frozen as the comparison baseline.
- Regenerate keystone and usefulness-threshold artifacts from the frozen final pool before each new search campaign.
- Record isolated candidate bloat, usefulness threshold, target coverage, exact acceptance, weighted score gain, and certificate-yield change together.
- Do not promote approximate states into the canonical gadget store until exact chain construction and certificate export accept them.
- Rank experiments by expected weighted score gain, with certificate yield as a secondary objective and structural learning as a required output.

## Active experiment queue

| Priority | Experiment | Entry criterion | Success criterion | Stop rule |
|---|---|---|---|---|
| P0 | Rebuild current keystones/threshold report from the frozen pool | Baseline verification passes | Deterministic threshold table with row-weight coverage | Complete: baseline gate passed |
| P1 | Polish `(9,15,+3)` and its transpose around the `0.608713` basin | Target rows and active donors identified | Exact score gain or a lower-bloat donor below `0.606601701628003` | Complete pilot stop: no threshold crossing |
| P2 | Polish `(11,16,+4)` and transpose around `0.637029` | Active-family targets identified | Exact score gain, or a measured Pareto-boundary change | Complete pilot stop: no tightening or boundary change |
| P3 | Re-search `(9,15,+4)` and `(11,16,+5)` with threshold-aware objectives | Candidate target is below `0.687`/`0.692` respectively | Exact donor entry appears and propagates to at least one row | Complete: all candidates remain above threshold |
| P4 | Search new topologies or surplus values near the two basins | P1/P2/P3 fail to change the exact pool | New Pareto family or exact certificate | Complete: `(9,16,+4)` crossed threshold |
| P5 | Full deterministic replay and exact export | Any accepted candidate exists | Score, 1,000-row verification, and certificate export all pass | Complete: P4/P5 replay verified; canonical promotion pending review |
| P6 | Broader second-order neighborhoods and alternate surplus values | P5 candidate store exists | New threshold-crossing donor or new exact row | Complete: `(9,18,+6)` added row 854 in isolation |

## Required loop for every experiment

1. Read this whiteboard and the development plan.
2. Freeze and hash the current canonical pool and gadget store.
3. Run a small pilot with a predeclared target threshold.
4. Preserve raw states and provenance.
5. Measure isolated bloat against usefulness threshold.
6. Run the donor-chain enumerator.
7. Exact-certify accepted rows.
8. Recompute score, certificate structure, plateau distribution, and row-level leverage.
9. Update this whiteboard before starting the next phase.
10. Stop for review when the phase acceptance gate is reached.

## Open risks

- The current usefulness report can become stale if it is reused after pool mutation.
- A lower isolated bloat may still lose on corner-clearance Pareto coordinates.
- Certificate count can rise while score barely changes, as seen in the `F≈0.637029` family.
- A full-pool replay can be exact and deterministic while testing a candidate family that is already below the current usefulness boundary.

## Phase P7 result — 2026-12-11

- P7 tested eight new third-order or alternate-surplus families for 20 seconds each with seed `20261211` against the P6 candidate-augmented library.
- `(11,16,+7)` tightened to `0.7613296836665633`, crossing its live usefulness threshold `0.761336020543362` by `0.000006336876798740398`.
- `(9,20,+7)` tightened to `0.7406112980311548` but remained `0.00663144766905277` above its threshold `0.733979850362102`; it was rejected before replay.
- The combined temporary store contained `1,005` donors, `103,348` library entries, and `515` re-chain records. The accepted P7 family entered one Pareto entry and covered one improved target.
- Isolated P7 replay from the verified P6 pool changed row `495`. Its side fell from `22.761336040543362` to `22.761329683668738` through `(16,11,+7)+(6,10,+4)`, with `(16,11,+7)` limiting.
- P7 score: `22.205572145065386`; gain `0.00009162081686712711` versus baseline and `0.00000028572026877782264` versus P6.
- P7 changed rows versus baseline are `495`, `632`, `684`, and `854`. Exact certificates remain `35`; closure changes remain `0`; maximum side error remains `3.552713678800501e-15`.
- The P7 verifier passed all 1,000-row shape, side, closure, export, and exact-certificate checks. The canonical gadget-store hash remains `7e6dd608a2724c29d987d45bbe1eeebf719347bc34da1c6a3ea6e2eec40de3ce`.
- Decision: retain P7 as an isolated, fully verified temporary result. Do not promote it to the canonical pool or gadget store without explicit authorization. The next experiment should be selected after review of the P7 threshold and row-495 chain interaction.

## Phase P8 result — 2026-12-11

- P8 searched eight fourth-order or cross-family candidates for 20 seconds each with seed `20261211`, using the P7 candidate-check library.
- Three families tightened: `(10,18,+6)` to `0.7190687823874953`, `(12,16,+7)` to `0.7613287949591445`, and `(11,18,+6)` to `0.7158328620672059`.
- None crossed its live usefulness threshold. Their gaps were `0.01507230942838833`, `0.011095486057039472`, and `0.01623657700410286`, respectively.
- P8 therefore stopped before donor enumeration and replay under the required threshold gate. No P8 candidate is an accepted donor.
- Row 495 inspection found that P6 and P7 retain the same chain signature `(16,11,+7)+(6,10,+4)` while 255 of 495 same-index coordinates move by more than `1e-9`. P7 reduces the side by `6.356874624913189e-6` through a different geometric realization of the same composition.
- Decision: retain the P7 isolated result as the verified state. Keep P8 as a negative threshold-aware pilot. Canonical pool and gadget store remain frozen.

## Roadmap reconciliation after P8 — 2026-12-11

The experiment queue through P8 has been worked through. P4, P5, P6, and P7 produced accepted temporary donors or exact isolated score gains. P8 produced no threshold-crossing donor and stopped correctly before replay.

The score-led order for further development is now:

1. **P9 retake the active `F≈0.608713` family.** Rebuild keystones and usefulness thresholds from the latest verified P7 isolated pool. Target `(9,15,+3)` and `(15,9,+3)` below the regenerated threshold before any replay. This family has the strongest measured weighted score leverage.
2. **P10 retake the near-boundary `F≈0.637029` family.** Target `(11,16,+4)` and `(16,11,+4)` only if the fresh report shows a reachable threshold or a Pareto-clearance change. Its existing score leverage is much smaller, so it follows P9.
3. **P11 investigate a new graft topology.** Return to the `(11,16,+7)`, `(19,11,+7)`, and `(9,18,+6)` neighborhood only if P9 and P10 fail to lower the exact score. Repeating P8's rejected families is not the next score-leading move.

The older promotion-review wording remains historical. The latest verified isolated result is P7 with score `22.205572145065386` and 35 exact certificates. The canonical pool remains the frozen comparison baseline until explicit promotion authorization.

## Phase P9 retake status — 2026-12-11

- P9 regenerated the usefulness report from the verified P7 isolated pool and retook `(9,15,+3)` and `(15,9,+3)` for 25 seconds each with seed `20261211`.
- `(9,15,+3)` did not tighten. `(15,9,+3)` tightened from `0.999000` to `0.891062` but remained above its fresh usefulness threshold; the exact candidate-to-threshold gap is recorded in `out/p9_active_family_retake_20261211/threshold_gate.json`.
- P9 therefore produced no replay-eligible donor. No donor enumeration or replay was launched.
- The score-led active-family retake has not yet changed the verified P7 score. The next decision remains a threshold-aware objective change, not replay of the rejected state.

## Preliminary graft exploration — 2026-12-11

- The exact P7-augmented library was scanned for `(11,16,+7)`, normalized `(11,19,+7)` / `(19,11,+7)`, and `(9,18,+6)` companion structures.
- `(11,16,+7)` has best `f=0.761329683666563` and reaches row `495` with companion `(6,10,+4)`; it is the limiting donor there.
- `(11,19,+7)` has best `f=0.721540003440051` and reaches rows `687, 796, 854, 913, 975, 976`. Its companions include `(9,18,+6)` and `(11,18,+6)`.
- `(9,18,+6)` reaches row `854` with `(11,19,+7)` and remains limiting at `f=0.725725122017899`.
- A new `src/alternative_topology_objective.py` ranks real candidate states by threshold gap first, then measured topology descriptors. It classified the rejected P9 candidate with gap `0.28446042929643434` as non-promotable.
- Decision: prepare the next graft pilot around the existing `(11,19,+7)+(9,18,+6)` bridge and separately retain the `(11,16,+7)+(6,10,+4)` row-495 branch. No graft candidate has yet been replayed in this preliminary scan.

## Bridge realization result — 2026-12-11

- A 30-second real geometry pilot tested `(11,19,+7)` and `(9,18,+6)` against the P7-augmented library with seed `20261211`.
- `(11,19,+7)` did not tighten in this run.
- `(9,18,+6)` tightened from `0.725725122017899` to `0.7168974811842261`.
- Its freshly read usefulness threshold was `0.725725102020769`, so the candidate crossed by `0.008827620836542871`. The alternative objective was `0.7169263516906935`.
- This is a replay-eligible realization pending exact donor-library/re-chain validation. No replay or canonical promotion has been performed.

## Bridge replay result — 2026-12-11

- The `(9,18,+6)` realization with `f=0.7168974811842261` was added to a temporary P7-derived store. Its usefulness gap was `-0.008827620836542871` and its alternative-objective value was `0.7169263516906935`.
- Exact preparation produced `1,006` donors, `103,091` library entries, and `514` re-chain records. The target entries covered rows `796`, `854`, and `913` through the `(9,18,+6)` bridge.
- Isolated replay from P7 changed rows `796`, `854`, and `913`. Score became `22.20511073830447`, a gain of `0.00046140676091610544` versus P7.
- Exact certificates increased from `35` to `37`. Closure changes remained `0`; maximum state/side error remained `3.552713678800501e-15`; row 692 remained `26.799583446309523`.
- The full temporary replay verifier passed. The result remains isolated and unpromoted; canonical pool and gadget store remain frozen.

## Canonical bridge promotion — 2026-12-11

- Following explicit authorization, the bridge-only result was promoted. Exactly one `(9,18,+6)` record (`f=0.7168974811842261`) was appended to `data/gadgets.jsonl`; the historical P7 temporary candidates were not merged.
- `data/best_pool.pkl` now contains the verified bridge replay pool: score `22.20511073830447`, 37 exact certificates, closure changes `0`, and maximum state/side error `3.552713678800501e-15`.
- The post-promotion canonical replay found `0` further improvements and reproduced the promoted pool exactly. The canonical gadget file validates with 90 gadgets and zero containment violation.
- Canonical hashes after promotion: gadget store `3c71d4b13f876655983539ec6a30962662eb3536475b30dab4198cece0e6d78e`; pool `7bc0c5ee80cdcb68e0fbb66716b0be45350c13a540fe483f2eb15ae556081639`.
- Timestamped pre-promotion backups and a promotion manifest are retained in `out/bridge_replay_20261211/canonical_backup_20261211T163200NZ` and `promotion_manifest.json`.
