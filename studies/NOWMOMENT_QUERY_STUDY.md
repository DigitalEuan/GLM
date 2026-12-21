# History recorded in the now v4 — Phase 1: the query loop read over carriers

## Tier 0 — the coarse read

**Question.** Does Phase 1 of the supplied `HISTORY_RECORDED_NOW_V4_STUDY` work — is the Construction Ladder query loop a query resolver on the GLM's own carriers, do the item's six rows, accumulator states and tax values stand, and is a nonsense string refused as a real query is?

**Verdict.** To be measured under marks Q1-Q8.

**Deciding figure.** To be measured under marks Q1-Q8.

**Recomputed by.** `glm_universal.reasoning.nowmoment_query.report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 21 December 2026 by the intake round of Phase 435 (directives D7 and D13): the pre-registration of the open Phase 1 part of `HISTORY_RECORDED_NOW_V4_STUDY`, written before the module of the round exists.*

## 0. What this document is

A **pre-registration** for one intake study. The supplied item [`HISTORY_RECORDED_NOW_V4_STUDY.md`](../source_material/ToDo/HISTORY_RECORDED_NOW_V4_STUDY.md) is at *study drafted* in [`source_material/INTAKE.yaml`](../source_material/INTAKE.yaml).

Four parts of the item are already taken: [`NOW_RECEIPT_STUDY.md`](NOW_RECEIPT_STUDY.md) settled the receipt and differential-tax claims, [`NOWMOMENT_V4_STUDY.md`](NOWMOMENT_V4_STUDY.md) audited Phase 1's rule against its own table (the rule yields 1 of 6 rows, not 6), [`NOWMOMENT_V4_PARTS_STUDY.md`](NOWMOMENT_V4_PARTS_STUDY.md) re-implemented Phase 3's four-node network and Phase 5's zero-storage rollback, and [`NOWMOMENT_ESCALATION_STUDY.md`](NOWMOMENT_ESCALATION_STUDY.md) audited Phase 2's 32D/48D escalation. The record still holds one open part: **the query-loop integration** ("6 of 6 resolved"), with the note *"no control: nothing shows a nonsense string would not resolve at the same rung"*. This round takes that open part.

The earlier audit read the item's rule against the item's table. This round asks the next two questions: do the rest of the six rows' figures (the accumulator states and the TAX values) stand in exact arithmetic, and does the loop itself work when it is given a carrier the package holds — and does it tell a real query from a nonsense string?

## 1. What the item offers, and what is taken

**The item's Phase 1 table (§3.3)** gives six test queries, each with the rung that resolved it, an accumulator state and an integer TAX:

| # | query | resolving rung | accumulator state | TAX |
|---|---|---|---|---:|
| 1 | What is the velocity of cell (1,1,0)? | D | `4928643813/536870912` | 2575340270 |
| 2 | Retrieve the silicon atom | Z | `5539696561/536870912` | 2916369249 |
| 3 | What is the coset weight of sqrt(2)? | Z | `6249871159/536870912` | 3570350724 |
| 4 | Find the nearest codeword to 0xBB67AE | Z | `6498408105/536870912` | 3715599857 |
| 5 | Compute TAX of the Taylor-Green field | C | `7436554593/536870912` | 4551007043 |
| 6 | Resolve the deep hole superposition | D | `5872732273/536870912` | 3215413503 |

The item states the rule — *"the first rung with ambiguity ≤ 1 (a unique resolution) resolves the query"* — and the rung table `Z` 4,096 cosets, `D` "medium" (no number), `A` "low" (no number), `C` 0 to 1, `B` 0. The item supplies no code, no carrier, no mask or coordinate for any query, and no map from a question string to a carrier.

**What is taken this round** is the exact, checkable content:

* the six rows read exactly: the resolving-rung counts, the rule's own rate, the six accumulator states as fractions over `536870912 = 2**29`, and the six integer TAX values;
* whether the package can recompute the accumulator states under the item's own accumulator interval `[0,1)` (§2 of the item: `target × ticks − emitted`), and whether the package's exact TAX (`reasoning/now_receipt.tax_of`) reproduces the six integers from any declared carrier;
* the one query whose subject the package can decide from its own carrier: the nearest codeword to `0xBB67AE`, decoded by `substrate/golay_decode.decode_complete`;
* **the query loop built over carriers**: the item's five rungs in the item's order `Z, D, A, C, B`, the package's exact quantisers, a declared carrier set and a declared reading of ambiguity (§4), giving the first rung that names exactly one carrier, with the exact `NowMoment` state (coordinate mask, coset weight, codeword status, candidates) and exact TAX;
* **the missing control**: nonsense strings with no carrier, and nonsense strings given a real query's carrier;
* the loop's measurement on the declared carriers and the six questions, made reachable through `tool nowmoment query`, `tools nowmoment-query` and English routes.

**Left open (not taken):** a text-to-carrier map (the item gives none, and this round does not invent one to claim a resolution); the other phases (already settled); any Lean file (no Lean verification is claimed); any held check; any edit of the supplied item.

## 2. The questions

* **Q1.** Do the item's six rows follow its own rule — a rung resolves when its ambiguity is a number at most 1?
* **Q2.** Do the six accumulator states lie in the item's own accumulator interval `[0,1)` and share the stated denominator `2**29`?
* **Q3.** Can the item's exact TAX formula reproduce the six integer TAX values from any declared carrier, or any declared carrier's exact TAX equal one of them?
* **Q4.** Does the query "Find the nearest codeword to 0xBB67AE" have a unique nearest codeword, as resolving at `Z` implies?
* **Q5.** Does the carrier loop, in the item's order and with the declared reading of ambiguity, resolve the item's six questions as queries?
* **Q6.** Does the loop refuse a nonsense string at the same rung as a real query — the control the record says is missing?
* **Q7.** Does the loop work over carriers: on the declared 142 carriers does it name the right carrier at the first singleton cell with no wrong answer?
* **Q8.** Is the working loop reachable by a tool and an English question, exact, tested, with the supplied item unchanged and no held check?

## 3. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **Q1** | the six rows follow the item's own rule | every row's resolving rung is the first rung whose stated ambiguity is a number at most 1 | not measured yet |
| **Q2** | the accumulator states lie in the item's own interval | all six states lie in `[0,1)` and share denominator `2**29` | not measured yet |
| **Q3** | the TAX column is recomputed from a declared carrier | the item's formula reproduces the six integer TAX values on declared carriers, or a declared carrier's exact TAX equals one of them | not measured yet |
| **Q4** | the nearest-codeword query is unique | the exact Golay decode of `0xBB67AE` returns one nearest codeword | not measured yet |
| **Q5** | the loop resolves the six questions as queries | all six questions resolve to a named carrier through the loop | not measured yet |
| **Q6** | the loop refuses a nonsense string as a real query is refused | a nonsense string with no carrier, and one given a real query's carrier, is refused where the real query is refused or refused before the loop | not measured yet |
| **Q7** | the loop works over carriers | on the 142 declared carriers the loop names the carrier itself at the first singleton cell, with 0 wrong and a recorded refusal count | not measured yet |
| **Q8** | reachability, exactness and integrity | `reasoning/nowmoment_query.py`, `tool nowmoment query` with English routes, `tools nowmoment-query`, focused tests; the new module has 0 float sites; the supplied item's bytes are unchanged; no held check ran, no stored measurement was retaken and no Lean verification is claimed | not measured yet |

A missed mark is the finding, not a fault of the line. Q1 to Q6 may miss; the audit reports them as the item's findings.

## 4. Exact protocol

### 4.1 The declared reading of ambiguity

The loop resolves at the first rung whose quantised cell holds **exactly one** of the declared carriers. An empty cell (0 carriers) names nothing and does not resolve; a shared cell (more than one carrier) does not resolve. This reads the item's "ambiguity ≤ 1" as "exactly one candidate", and it is the stopping rule of the earlier Construction Ladder study (`reasoning/ladder_escalation.py`). The item's quoted ambiguities (4,096 cosets at `Z`; no numbers at `D` and `A`) are not cell occupancy and are reported beside it as the item's words.

### 4.2 The rungs, order and quantisers

The five rungs are those of the item's table — `Z`, `D`, `A`, `C`, `B` — and the visiting order is the item's order `("Z", "D", "A", "C", "B")`. Each query carrier is quantised by the package's own exact quantiser `ladder_escalation.quantise(carrier, rung)`; the rung's cell is looked up in the rung index built from the declared carrier set; the ambiguity is the number of declared carriers in that cell. The loop records each visited rung, its ambiguity and the named carrier when one is named. If no rung names exactly one carrier, the loop refuses.

### 4.3 The declared carrier set and the named carriers

The loop's carrier set is the 142-carrier declared sample of the earlier Construction Ladder study, `ladder_escalation.sample_carriers()`: the first 24 named objects of each of the six registers (`physics`, `chemistry`, `molecules`, `mathematics`, `harmonics`, `lexicon`). The named carriers used by the question map come from all 1,094 register carriers, `escalation.register_carriers()`.

### 4.4 The six-row audit

For each of the six rows, in the item's order:

* the resolving rung and the rule count, from `nowmoment_ladder.audit()`;
* the accumulator state as an exact `Fraction` with denominator `536870912`, whether `0 <= state < 1`, and its fractional part;
* the TAX integer; and, for each of the 142 declared carriers, the exact TAX `now_receipt.tax_of(carrier)` (with the package's declared quantum, the dyadic level-32 surrogate of `1/(pi + 2/pi)`), counting integer TAX values, integer TAX values at least 1, and any TAX equal to one of the six integers;
* the exact Golay decode of `0xBB67AE` by `golay_decode.decode_complete`: its Hamming weight, coset weight, status and number of nearest codewords.

### 4.5 The declared question-to-carrier map

The item gives no map from a question string to a carrier. This round declares one, from the item's own words, before the loop runs:

| # | question | declared subject | declared carrier | status |
|---|---|---|---|---|
| 1 | velocity of cell (1,1,0) | the name `velocity` | two named register carriers hold `velocity` (`physics:velocity`, `lexicon:velocity`) | ambiguous subject, no unique carrier |
| 2 | Retrieve the silicon atom | element silicon (`Si`) | `chemistry:Si` | carrier |
| 3 | coset weight of sqrt(2) | `sqrt(2)` | no register carrier is named for `sqrt(2)` | no carrier |
| 4 | nearest codeword to 0xBB67AE | the 24-bit word `0xBB67AE` | the 24-coordinate 0/1 carrier from its bits | carrier |
| 5 | TAX of the Taylor-Green field | the Taylor-Green field / cell `(1,1,0)` | no register carrier is named for it | no carrier |
| 6 | Resolve the deep hole superposition | the canonical deep hole | the center carrier of `deep_holes.octad_pair_hole()` | carrier |

The declared nonsense strings are six strings that name none of those subjects: "Wibble the quux before Tuesday", "Retrieve the unicorn atom", "What is the coset weight of a teapot?", "Find the nearest codeword to 0xZZZZZZ", "Compute TAX of the purple dream" and "Resolve the wobbling superposition". Each maps to no carrier.

### 4.6 The clean-carrier loop

The loop is run on each of the 142 declared carriers themselves. For each carrier it records the resolving rung, whether the named carrier is the carrier itself, and whether the loop refused. A resolution naming another carrier would be counted as wrong, apart from the correctness count.

## 5. Controls and refusals

* **Known carrier control.** `chemistry:Si` is in the declared set and must resolve, naming itself.
* **Empty-cell control.** A carrier the declared set does not hold must not resolve through an empty cell: an empty cell has ambiguity 0 and names nothing.
* **Shared-cell control.** A cell holding more than one carrier does not resolve; only a cell holding exactly one does.
* **Nonsense control.** A declared nonsense string has no carrier and is refused before the loop. Given a real query's carrier, it must return the identical trace to the real query with that carrier.
* **Decoder control.** The zero mask decodes as a codeword with one candidate; `0xBB67AE` decodes at coset weight 4 with six candidates.
* **Refusals.** Three malformed inputs are refused: a hex word that is not six hex digits, a coordinate list that is not 24 coordinates, and an unknown register name. The tool refuses an unknown topic.

## 6. Lean obligations

No Lean file is written this round. The finite claims are exact integer and rational computations, verified by execution. No Lean verification is claimed; `lake build` remains the owner's task.

## 7. Files

* `source_material/ToDo/HISTORY_RECORDED_NOW_V4_STUDY.md` — the supplied item, read only (bytes unchanged).
* `studies/NOWMOMENT_QUERY_STUDY.md` — this study; `studies/NOWMOMENT_QUERY_STUDY.yaml` — its manifest.
* `src/glm_universal/reasoning/nowmoment_query.py` — the six-row audit, the carrier loop, the question map and the marks.
* `src/glm_universal/runtime/toolbox.py` — `tool nowmoment query` and its English routes.
* `src/glm_universal/tools.py` — `tools nowmoment-query`.
* `src/glm_universal/tests/test_nowmoment_query.py` — the focused tests; `src/glm_universal/tests/README.md` — its row; `src/glm_universal/tests/test_connected_machine.py` — its tool-module set gains `nowmoment_query`.
* `source_material/INTAKE.yaml` — the `HISTORY_RECORDED_NOW_V4_STUDY` record: the Phase 1 part closed, evidence and next step.
* `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md` — the round's record.

## 8. The result

To be written after the measurement.
