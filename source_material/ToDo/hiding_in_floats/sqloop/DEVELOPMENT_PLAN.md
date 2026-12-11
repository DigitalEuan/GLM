# sqloop development plan

**Plan owner:** Euan Craig
**Working area:** `source_material/ToDo/hiding_in_floats/sqloop`
**Plan date:** 2026-12-11
**Baseline:** verified 1,000-row pool with score `22.205663765882246` and 34 exact certificates

## Aim

Improve the weighted score while increasing understanding of which geometric families can propagate through exact donor chains. An isolated rectangle improvement counts as progress only when its bloat crosses the current usefulness boundary or explains a Pareto obstruction.

The primary objective is the exact score:

\[
S = \sum_{n=1}^{1000}\left(\frac{L(n)}{\sqrt n}-1\right),
\]

with lower values better. Certificate count is a secondary objective. Structural learning is required for every accepted or rejected campaign.

## Baseline and score leverage

The final pool is frozen before every campaign. The current verification record is `out/final_verification.json`.

| Measurement | Current value |
|---|---:|
| Rows | 1,000 |
| Score | 22.205663765882246 |
| Exact certificates | 34 |
| Closure changes | 0 |
| Baseline repeat changes | 0 |
| Maximum side reconstruction error | 3.552713678800501e-15 |
| n=692 side | 26.799583446309523 |

The `F≈0.608713` plateau has five rows and weight sum `0.182706526839344`. The `F≈0.637029` plateau has eight rows and weight sum `0.302129027075769`. A side reduction of `0.001` across those plateaus would therefore be worth approximately `0.000182707` and `0.000302129` score points.

The current exact export shows a difference in saturation. The eight certificate-bearing rows using the `F≈0.608713` family contributed `0.000765419` weighted score gain. The seven certificate-bearing rows using the `F≈0.637029` family contributed only `0.00000003633`. The first family is the primary score target. The second family remains a useful structural and topology target.

## Phase 0 — keep the measurement loop current

**Status:** specified; baseline already verified.

Create a deterministic threshold report from the frozen final pool before each campaign. It must include, for every candidate type:

- best library bloat;
- current useful bloat threshold;
- threshold gap;
- number and weight of rows helped;
- Pareto clearance values;
- exact certificate yield after replay;
- weighted score change.

**Acceptance gate:** the regenerated report agrees with the frozen score, certificate count, closure fixed point, canonical gadget-store hash, and baseline-repeat result.

**Reason:** the failed `(9,15,+4)` and `(11,16,+5)` experiment used valid isolated improvements, but the useful thresholds had moved below the candidate values. The plan must expose that mismatch before another long search.

## Phase 1 — attack the active `F≈0.608713` family

**Target types:** `(9,15,+3)` and `(15,9,+3)`.
**Observed exact rows:** 631, 632, 682, 683, 735, 736, 790, 968.
**Observed repeated template:** `(15,9,+3)+(9,15,+3)` at rows 631, 682, 735, 790.

### Method

1. Rebuild keystones from the frozen pool.
2. Select active donors for both orientations.
3. Search the current geometry basin and neighbouring rectangle shapes.
4. Set the pilot target below the current usefulness threshold, not merely below the donor's old isolated bloat.
5. Preserve every approximate state and its target threshold.
6. Run exact chain enumeration and export.

### Success criteria

- Any exact score reduction; or
- a new donor entry below the usefulness threshold that changes the Pareto library; or
- a certificate-template expansion with a measured score opportunity.

### Stop criteria

Stop a pilot if it produces only states above the usefulness boundary. Do not launch a large replay for those states.

## Phase 2 — audit and polish the `F≈0.637029` family

**Target types:** `(11,16,+4)` and `(16,11,+4)`.
**Observed exact rows:** 490, 683, 736, 791, 792, 849, 908.
**Observed repeated template:** `(16,11,+4)+(11,16,+4)` at rows 791, 792, 849, 908.

### Method

Use the same threshold-aware process as Phase 1. Prioritize candidates that improve the active template's worst bloat or corner-clearance coordinates. Treat certificate yield as secondary because this family already has seven certificates but very little remaining weighted score leverage in the current export.

### Success criteria

- A lower exact side on any current family row; or
- a Pareto-boundary change that permits a new chain; or
- evidence that the family is saturated under the tested topology, recorded with the limiting clearance and threshold.

## Phase 3 — revisit the failed neighbouring candidates only with a new objective

**Candidate types:** `(9,15,+4)` and `(11,16,+5)`.
**Current candidate values:** approximately `0.70710678119`.
**Current useful thresholds:** `0.68699915549` and `0.69238813920`.

The previous experiment proved that the current candidate states cannot improve any current target. A future search is justified only if it directly targets below those thresholds. The pilot must report the threshold gap before the replay starts.

A candidate above the threshold is retained as a negative result and is not donated to a full replay. A candidate below the threshold must be checked for both bloat and corner clearances before it is accepted as a donor.

## Phase 4 — expand topology if active-family polishing stalls

If Phases 1–3 produce no exact score change, search for new topology rather than repeating the same basin-hopping moves. Candidate directions are:

- alternate surplus values near the two active families;
- neighbouring dimensions that preserve the tilted-block/frame structure;
- donor combinations that alter the Pareto clearance pair `(brc, tlc)`;
- three-gadget compositions that reach a target F plateau without using the current two-gadget template.

A topology experiment is successful only if it creates a new exact chain or changes the Pareto library in a way that lowers a current usefulness threshold.

## Phase 5 — exact promotion and regression lock

For every accepted candidate set:

1. replay from the frozen pool with canonical donor ordering;
2. compare row states and sides against the baseline;
3. exact-certify every changed row;
4. export all certificates;
5. run the full 1,000-row verification script;
6. regenerate distribution and certificate-structure reports;
7. update `WHITEBOARD.md` with the score, yield, threshold changes, and next decision.

No candidate is promoted to the canonical data store before all seven checks pass.

## Three-column verification ledger

| Claim | Plain-English test | Mathematical test | Executable witness | Status |
|---|---|---|---|---|
| Baseline is fixed | The frozen pool reproduces itself | `closure(pool)=pool` | `out/verify_final_pool.py` | Verified |
| Candidate is an isolated improvement | Candidate bloat is below its old bloat | `f_new < f_old` | `analyze_candidate_propagation.py` | Verified |
| Candidate can propagate | Candidate bloat crosses its current usefulness bound | `f_candidate < f_useful` | threshold report plus replay | Refuted for current two candidates |
| Replay improves exact score | At least one row has a lower exact side | `S_new < S_old` | `src/loop.py` + `src/export.py` | No improvement in family replay |
| Certificate yield expands | More exact certificates verify | `|C_new| > |C_old|` | exact export and verifier | Not achieved |

## Update protocol

Every campaign updates the whiteboard before the next campaign begins. The update must include:

- frozen baseline hash and score;
- target family and threshold;
- pilot duration and seed;
- raw candidate path;
- candidate-to-threshold gaps;
- replay result;
- exact score and certificate delta;
- structural interpretation;
- next phase decision.

The plan is re-read after each phase. A phase may not be marked complete from approximate geometry alone.

## Current phase status

Phase 1 pilot stopped after 25 seconds with zero tightened candidates for the canonical `(9,15,+3)` orientation. The candidate threshold was `0.606601701628003`; no replay was launched.

Phase 2 pilot stopped after 30 seconds with zero tightened candidates for the canonical `(11,16,+4)` orientation. The useful threshold was `0.637029401461108`; no replay was launched. This is evidence of saturation under the tested hop topology, not an exhaustive geometric impossibility result.

Phase 3 tested `(9,15,+4)` and `(11,16,+5)` for 30 seconds. The first family did not tighten. The second tightened from `0.741951300888999` to `0.7398742829165137`, which remains `0.047486143712513695` above its useful threshold `0.692388139204000`. No replay was launched.

Phase 4 searched six neighboring dimension/surplus families for 20 seconds each. The `(9,16,+4)` candidate reached `0.6427775235262843`, crossing its useful threshold `0.642777790874186` by `2.6734790170568346e-7`. The temporary donor enumeration accepted it and produced `514` re-chain records.

The isolated Phase 5 replay changed rows `632` and `684`. Each side decreased by `2.8734534041063853e-7`. The score changed from `22.205663765882246` to `22.205663743465337`. Closure remained fixed, side reconstruction error remained `3.552713678800501e-15`, and all `34` certificates verified. The canonical gadget store and frozen pool remain unchanged pending promotion review.

The P5 neighboring-family pilot used the P4-augmented library. `(9,17,+4)` improved to `0.6425707025506604`, crossing its usefulness threshold `0.642777790874186` by `0.0002070883235255616`. The temporary combined library produced `515` re-chain records.

The P5 replay replaced the P4 donor as the limiting gadget in both changed rows. Row `632` used `(9,17,+4)+(9,15,+3)`. Row `684` used two `(9,17,+4)` gadgets. The replay score was `22.20564760856827`, an improvement of `0.00001615731397563991` against baseline. Rows `632` and `684` each improved by `0.00020710835600112887`. The 1,000-row verification, closure check, side reconstruction check, exact certificate checks, and export all passed.

The P6 pilot widened the search to eight second-order dimension and alternate-surplus families using the P5-augmented library. `(9,18,+6)` improved to `0.7257251220178986`, crossing its live threshold `0.727922043291107` by `0.002196921273208363`. The combined donor library produced `514` re-chain records.

The P6 replay added row `854` through `(19,11,+7)+(9,18,+6)`. The new donor was limiting at `0.725725122017899`. The isolated score became `22.205572430785654`, a gain of `0.00009133509659164929` against baseline and `0.00007517778261938` against P5. Exact certificate count increased to `35`, and all certificates verified.

## Current next action

The next action is promotion review. Compare the isolated P6 replay against the frozen baseline, then decide whether to update the canonical gadget store and pool. Do not commit or push without explicit authorization.

## Phase P7 status

P7 ran a bounded 20-second pilot on eight previously untested third-order or alternate-surplus families with seed `20261211`. The P6 candidate-check report supplied the live thresholds. `(11,16,+7)` reached `0.7613296836665633`, below its threshold `0.761336020543362` by `0.000006336876798740398`. `(9,20,+7)` reached `0.7406112980311548`, above its threshold `0.733979850362102` by `0.00663144766905277`; it was excluded from replay.

The accepted candidate was added to the temporary P6/P7 donor store. The resulting library had `1,005` donors, `103,348` gadget entries, and `515` re-chain records. One Pareto entry and one target were associated with the P7 family.

The isolated replay started from the verified P6 pool and found one new exact row. Row `495` improved from `22.761336040543362` to `22.761329683668738` through `(16,11,+7)+(6,10,+4)`. The score became `22.205572145065386`, improving P6 by `0.00000028572026877782264`. Exact certificate count stayed at `35`. Closure changes stayed at `0`, and maximum side error stayed at `3.552713678800501e-15`.

The P7 full verifier passed all 1,000-row shape, side, closure, export, and exact-certificate checks. The canonical gadget store and canonical pool remain frozen. P7 is complete as an isolated verified experiment and awaits promotion review. No commit or push was made.

## Phase P8 status

P8 ran a bounded 20-second pilot on eight fourth-order or cross-family families with seed `20261211`, using the P7 candidate-check library. Three candidates tightened: `(10,18,+6)` reached `0.7190687823874953`, `(12,16,+7)` reached `0.7613287949591445`, and `(11,18,+6)` reached `0.7158328620672059`. Their live threshold gaps were `0.01507230942838833`, `0.011095486057039472`, and `0.01623657700410286`. None crossed threshold.

The P8 stop rule was applied. No donor enumeration, isolated replay, exact export, or full verification was launched. The raw states and threshold analysis remain available in `out/p8_fourth_order_pilot_20261211`. Row 495 analysis showed that the P7 score gain used the same two-gadget chain signature as P6 while changing the geometric realization and reducing the bounding-box side by `6.356874624913189e-6`.

P8 is complete as a negative threshold-aware pilot. The P7 pool remains the latest verified isolated result. The canonical pool and gadget store remain frozen. No commit or push was made.

## Roadmap reconciliation and next score-led phases

P1 through P8 have now been worked through as pilots or isolated replays. P4, P5, P6, and P7 produced accepted temporary donors or exact isolated score gains. P8 produced no threshold-crossing donor and correctly stopped before donor enumeration and replay.

The next phase is a fresh P9 retake of the active `F≈0.608713` family. Keystones and usefulness thresholds must be rebuilt from the latest verified P7 isolated pool before searching `(9,15,+3)` and `(15,9,+3)`. The candidate objective is below the regenerated usefulness boundary, not merely below the previous isolated bloat. This family is first because it has the strongest demonstrated weighted score leverage.

P10 retakes `(11,16,+4)` and `(16,11,+4)` only if the fresh report shows a reachable threshold or a Pareto-clearance change. Its current family is structurally useful but nearly saturated and has much less demonstrated score leverage.

P11 investigates a genuinely new graft topology around `(11,16,+7)`, `(19,11,+7)`, and `(9,18,+6)` only if P9 and P10 fail to lower the exact score. The P8-rejected families are not repeated without a new objective.

The earlier P6 promotion-review text is historical. The latest verified isolated state is P7 at score `22.205572145065386` with 35 exact certificates. The canonical pool and gadget store remain frozen pending explicit promotion authorization.

## Phase P9 retake status

P9 rebuilt the usefulness report from the verified P7 isolated pool and retook `(9,15,+3)` and `(15,9,+3)` for 25 seconds each with seed `20261211`. The `(9,15,+3)` orientation did not tighten. The transpose tightened from `0.999000` to `0.891062`, but it remained above its freshly regenerated usefulness threshold. The exact gate values are in `out/p9_active_family_retake_20261211/threshold_gate.json`.

P9 produced no replay-eligible donor, so donor enumeration and replay were not launched. The verified P7 score remains unchanged. The active-family retake needs a new objective or topology if it is continued; the rejected state must not be replayed merely because it is geometrically smaller than its starting state.

## Preliminary graft exploration status

The exact P7-augmented donor library was scanned for the `(11,16,+7)`, `(19,11,+7)`, and `(9,18,+6)` graft neighborhoods. `(11,16,+7)` reaches row `495` with `(6,10,+4)` and is limiting there. The normalized `(11,19,+7)` family reaches rows `687, 796, 854, 913, 975, 976`, with companions including `(9,18,+6)` and `(11,18,+6)`. The `(9,18,+6)` family reaches row `854` with `(11,19,+7)` and is limiting at `0.725725122017899`.

Two reproducible scripts now support the next phase: `src/graft_preliminary.py` summarizes exact library and re-chain evidence, while `src/alternative_topology_objective.py` ranks real candidate states using threshold distance and measured topology descriptors. The latter correctly rejects the P9 active-family candidate because its fresh threshold gap is `0.28446042929643434`.

The next development phase should pilot new realizations of the `(11,19,+7)+(9,18,+6)` bridge and the separate `(11,16,+7)+(6,10,+4)` row-495 branch. The preliminary scan itself made no pool or canonical-store changes.

## Bridge realization result

A 30-second real geometry pilot tested `(11,19,+7)` and `(9,18,+6)` with seed `20261211` against the P7-augmented library. `(11,19,+7)` did not tighten. `(9,18,+6)` reached `0.7168974811842261` from `0.725725122017899`, crossing its live usefulness threshold `0.725725102020769` by `0.008827620836542871`. Its alternative-objective value was `0.7169263516906935`.

The realization is replay-eligible but has not yet passed temporary donor-library/re-chain validation. The next exact step is to combine this candidate with the P7 candidate store, inspect Pareto clearance and re-chain coverage, and only then decide on isolated replay. Canonical data remains frozen.

## Bridge replay status

The threshold-crossing `(9,18,+6)` realization was added to a temporary P7-derived store and passed exact donor-library preparation. The library contained `1,006` donors, `103,091` entries, and `514` re-chain records. The isolated replay changed rows `796`, `854`, and `913`.

The score became `22.20511073830447`, improving P7 by `0.00046140676091610544`. Exact certificates increased from `35` to `37`. Closure changes were `0`, maximum state/side error was `3.552713678800501e-15`, and the full temporary replay verifier passed. This is the strongest isolated result so far, but the canonical pool and gadget store remain frozen pending explicit promotion authorization.

## Canonical bridge promotion status

The verified bridge-only result is now canonical. Exactly one `(9,18,+6)` candidate with `f=0.7168974811842261` was appended to `data/gadgets.jsonl`; the historical P7 temporary candidate records were deliberately not merged. The verified bridge replay pool replaced `data/best_pool.pkl`.

Post-promotion regression found zero further improvements, closure changes remained `0`, exact export verified `37` certificates, and the score remained `22.20511073830447`. The canonical gadget validator passed for `90` gadgets with zero containment violation. The next sweep should begin from this promoted canonical pool and store, not from the older frozen baseline. Backups and the promotion manifest are retained; no Git commit or push was made.
