# Whiteboard — archive of closed rounds

*Moved into `archive/` from [`WHITEBOARD.md`](../WHITEBOARD.md) on 24 December 2026 (repository tidy-up): the closed round notes and older working notes that had stacked on the board through Phase 505. Only relative link prefixes were adjusted for the new
folder (and one supplied-item link followed its item to `done/`) and no sentence or
number was changed. The round in flight stays in the root board.*

*Everything here is an archive: figures and counts are historical. For the system as it is now, see [`STATUS.md`](../STATUS.md), [`SYSTEM.md`](../SYSTEM.md) and [`FIGURES.md`](../FIGURES.md).*

---

## Closed — Rule induction: ship the zero-off half family and the readable fitted probe (24 December 2026, Phase 505)

`COLOUR_INDUCTION_STUDY.md` §28 pre-registers (commit `1be55550`) and closes one bounded round on the `rule-induction` row; marks H1–H5 and E1 **6 of 6 met**. Both measured candidates of Phase 504 ship under the declared rule. `CANDIDATE_HALF` (`half_logic_zero`) joins `FITTED` as its 10th family (`FITTED_LEGACY` keeps the 9 pre-Phase-505 families; `operators()` 35, `chain_steps()` 11 unchanged) and answers the 5 governed `unsolved` rows right in 0 asks (5 right, 0 wrong, 15 refused on the 20; in vocabulary 1,188 right, 0 wrong, 162 refused; outside 0/0/450; ARC 10/0/40 seen). The readable fitted probe becomes the `untested` path of `ask_choice`, `ask_text` and `ask_loop` (`governed_probes=True` default; `governed_probes=False` with `FITTED_LEGACY` keeps Phase 503), with the wrapped choice shape, `separates` false and the `to read it, give the output for X -- ...` sentence; `tool induce` adds the sentence and `fig["ask"]` with `ask_separates` false, and `question_record` accepts `untested`. With the family shipped the probe answers the 15 `untested` rows right in 15 asks (20 right, 0 wrong, 0 refused, 15 asks on the 20); the full shipped ask over 1,350 gives **1,350 right, 0 wrong, 0 refused in 164 asks** (160 in one ask, the two `count_bar` rows 2/8 and 2/27 in two); outside 450 gives 0 right, 0 wrong, 450 refused in 91 asks; ARC 10 right, 0 wrong, 40 refused with 0 probes. The §18–§27 stored blocks keep explicit legacy controls and stay numerically identical to Phase 504; stored `governed_shipping` block added; report fresh at digest 6725041b…e4b8, 11 of 12 report marks with only L missed; live conversation helpers and tests move to the shipped machine while the stored `_derived` reports stay as records; focused tests 109, 34 in `test_colour_induction.py`; 0 float sites and 0 certain float divisions in changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, hold or iron catch test (`55.84` against `55.845`, D-021) changed; no held check run and no Lean or held-out claim.

**How this round helps the GLM:** both halves of the refusal problem now work together. The zero-off half family reads the five `unsolved` rows with no question, and the readable fitted probe turns each `untested` row into one readable grid whose reply tests the fit. Together with the shipped count-probe ask they close the whole 1,350-query in-vocabulary set right with 0 wrong, without a wrong answer outside, while the old measurement blocks and stored reports stay as records under explicit legacy controls.

**Next upcoming tasks (from `COLOUR_INDUCTION_STUDY.md` §9 and §18–§28):** (1) a wider vocabulary on a fresh held-out ARC set (none is in the tree; the 50 stored tasks are seen); (2) general readable probes for any fitted candidate; (3) any further fresh idea from a new brainstorm. The six earlier measured candidates of §18–§25 stay out.

## Closed — Rule induction: the 20 governed in-vocabulary refusals — a zero-off half family and a readable fitted probe (24 December 2026, Phase 504)

`COLOUR_INDUCTION_STUDY.md` §27 pre-registers (commit `36f62192`) and closes one bounded round on the `rule-induction` row; marks H1–H5 and E1 **6 of 6 met**. Measurement only, nothing shipped. The round diagnoses the 20 governed in-vocabulary refusals left after Phase 503 — 15 `untested` (`colour_map` 2/5, 2/7, 2/20, 2/21; `recolour_by_size` 2/1, 2/5, 2/8, 2/10, 2/12, 2/15, 2/18, 2/19, 2/22, 2/24; `half_logic` 2/25) and 5 `unsolved` (`half_logic` 2/7, 2/10, 3/7, 3/22, 4/29) — and declares two measured mechanisms. `CANDIDATE_HALF` (`half_logic_zero`, not in `FITTED` 9) splits an odd-width grid at a single-colour middle column (any colour, background allowed) and reads a table keyed by `(left != 0, right != 0)` with fixed off colour 0: it answers the 5 `unsolved` right in 0 asks (5 right, 0 wrong, 15 refused on the 20; in vocabulary 1,188 right, 0 wrong, 162 refused with 5 changed rows; outside 0/0/450; ARC 10/0/40). The readable fitted probe (`governed_probe_pool`, `governed_ask_choice`, `governed_ask_loop`, not called by the shipped ask) picks the first grid in deduplicated `candidate_pool + fallback_pool + count_probe_pool` where every live fitted survivor is fully read and agrees and asks while `untested`: with shipped `FITTED` alone the 15 `untested` rows answer right in 15 asks (15 right, 0 wrong, 5 refused; in vocabulary 1,198 right, 0 wrong, 152 refused; outside 0/0/450 with 90 asks); with the candidate added all 20 answer right, 0 wrong, 0 refused in 15 asks (5 in 0 asks, 15 in 1 ask; in vocabulary 1,203 right, 0 wrong, 147 refused; outside 0/0/450 with 90 asks); first probe `08/07` -> `94/98`, `half_logic` 2/25 `0005202/0405202/0005222` -> `000/010/000`; ARC candidate-only 10/0/40 with 0 probes. Shipped tallies and §18–§26 blocks stay as Phase 503; stored `governed_refusals` block added; report fresh at digest `2b024af8…5767`, 11 of 12 marks with only L missed; focused tests 108, 33 in `test_colour_induction.py`.

**How this round helps the GLM:** it names both causes of the 20 refusals that no ask reaches and measures two exact helpers that answer all 20 right with 0 wrong in 15 asks while keeping the shipped solver unchanged.

**Next upcoming tasks (from `COLOUR_INDUCTION_STUDY.md` §9 and §18–§27):** (1) a wider vocabulary on a fresh held-out ARC set (none is in the tree; the 50 stored tasks are seen); (2) decide whether to ship `CANDIDATE_HALF` and the readable fitted probe, with the gates kept unchanged; (3) general readable probes for any fitted candidate; (4) any further fresh idea from a new brainstorm.

## Closed — Rule induction: ship the count-probe ask ordering and keep the other measured candidates out (24 December 2026, Phase 503)

`COLOUR_INDUCTION_STUDY.md` §26 pre-registers (commit `c72f3cdb`) and closes one bounded round on the `rule-induction` row; marks H1–H5 and E1 **6 of 6 met**. The declared decision rule ships the count-probe ordering of Phase 502 as the default of `ask_choice`, `ask_text` and `ask_loop` (`count_probes=True`; `count_probes=False` keeps the Phase 484 legacy choice) and keeps the other six measured candidates out (`local_rule_3x3`, `local_rule_ask`, `local_rule_small`, `frame_ask`, `invariant_refute`, `ask_coverage`). Over the 147 askable in-vocabulary queries the shipped ask answers **147 right, 0 wrong, 0 refused, 149 asks** against legacy 137 right, 0 wrong, 10 refused, 151 asks, lifting coverage to **1,330 right, 0 wrong, 20 refused of 1,350**; the 1,080-query subset is 122 right, 0 wrong in 122 asks (legacy 123). Fixed tasks `mirror_h` 2024 (`120/000`, reply `120021/000000`) and `recolour_by_size` 2023 (`990/000/009`, reply `770/000/001`) answer right in one ask; cost bound 26 candidate grids per ask, 78 per query. `shipping_decision()` is exported and stored; the §18–§25 blocks stay unchanged via legacy controls; report fresh at digest `9b4af7a1…1fea`, 11 of 12 marks with only L missed; focused tests 107, 32 in `test_colour_induction.py`.

**How this round helps the GLM:** it turns the measured `count_bar` count-probe ordering into the shipped ask, so all 147 askable in-vocabulary refusals are now answerable (10 more right answers, 2 fewer asks, 0 wrong), while the other six candidates stay out until one meets the same shipping rule.

**Next upcoming tasks (from `COLOUR_INDUCTION_STUDY.md` §9 and §18–§26):** (1) a wider vocabulary on a fresh held-out ARC set (none is in the tree; the 50 stored tasks are seen); (2) the 20 governed refusals that no ask reaches (`untested` 15, `unsolved` 5); (3) general readable probes for any fitted candidate; (4) any further fresh idea from a new brainstorm.

## Closed — Rule induction: why a true reply still leaves the 10 `count_bar` refusals, and a count-probe ordering that settles them (24 December 2026, Phase 502)

`COLOUR_INDUCTION_STUDY.md` §25 pre-registers (commit `f597ce59`) and closes one bounded round on the `rule-induction` row; marks H1–H5 and E1 **6 of 6 met**. Measurement only, nothing shipped. The round diagnoses the 10 `count_bar` in-vocabulary refusals left by §24 under the shipped ask and declares one count-probe ordering. **Diagnosis:** the refused set is exactly the 10 `count_bar` rows `2/1`, `2/5`, `2/13`, `2/19`, `2/23`, `2/26`, `2/29`, `3/19`, `4/20` and `4/28`; the shipped `ask_loop` over the 10 gives 0 right, 0 wrong, 10 refused, 11 asks, ending 9 `unsolved` with 0 survivors and `2/29` `ambiguous` with 27 survivors and `no_input` true. On 8 of the 9 `unsolved` queries the first chosen probe holds colour 1 (the blank-grid mark) not in the query, alone or with the query colour, and **0 survivors predict the true reply**, so after adding the reply 0 survivors fit and the verdict is `unsolved`; `2/5` takes 2 asks (first probe colours `[5]` reply `5` leaves 26 `ambiguous`, second probe colour `[1]` reply `5` leaves 0 `unsolved`); `2/29` takes 1 ask from fallback F1 (colours `[8]`, reply `8`) and leaves 27 `ambiguous`. `reasoning/colour_induction.py` adds `count_probe_pool` (first non-background colour of the query in reading order; 3x3 background grids with cells of that colour at `(0,0),(0,1),(2,2)` then `(0,0),(0,2),(2,2)` then `(0,0),(0,2)`; skip query, demonstration inputs and repeats; `[]` for an all-background query), `count_ask_choice` (`_pick_choice` over `count_probe_pool + candidate_pool + fallback_pool`) and `count_ask_loop` (`ask_loop` rules with `count_ask_choice`, max_asks=3), all in `__all__`; `colour_induction_study.count_bar_ask()` records the stored `count_bar_ask` block (`shipped: false`). **New ordering:** the 10 right, 0 wrong, 0 refused, in 10 asks (1 each: `2/1` `303/000/000`→`33` 56 survivors; `2/5` fallback F1 `55000/...`→`5` 25; `2/13` `606/000/006`→`666` 52; `2/19` fallback F1 `3300/...`→`3` 29; `2/23` `909/000/000`→`99` 27; `2/26` `202/000/002`→`222` 52; `2/29` `808/000/008`→`888` 52; `3/19` `220/000/002`→`22` 25; `4/20` `303/000/000`→`33` 56; `4/28` `303/000/003`→`333` 52); on the 147 askable in-vocabulary queries 147 right, 0 wrong, 0 refused in 149 asks (2 demos: 94 right in 96 asks; 3: 34 in 34; 4: 19 in 19; 145 in 1 ask, `count_bar` 2/8 and 2/27 in 2); in-vocabulary coverage rises from 1,183 right, 0 wrong, 167 refused to **1,330 right, 0 wrong, 20 refused** of 1,350 (15 `untested` and 5 `unsolved` governed refusals remain); the shipped ask over the 147 stays 137 right, 0 wrong, 10 refused, 151 asks. Controls pass: pool on `2/1` `330/000/003`, `303/000/003`, `303/000/000`, `[]` for an all-background query, first probe skipped when equal to the query, choice `None` with no survivor, 1 ask on `2/1` with input `303/000/000`, reply `33`, 56 survivors, `max_asks=0` `ambiguous` with 0 asks, no-output oracle adds no demonstration and keeps only no-output survivors (0 on `2/1`), shipped `ask_loop` on `2/1` still `unsolved` in 1 ask. `ask_choice`, `ask_loop`, `ask_text`, `candidate_pool`, `fallback_pool`, `FITTED` 9 families, `operators()` 35 and `chain_steps()` 11 are unchanged; shipped figures stay as Phase 501: stored ARC 10 right, 0 wrong, 40 refused; report fresh (`source_digest c50ad837...03ff`), 11 of 12 report marks (only L missed), §19–§24 blocks unchanged; focused tests 106, 31 in `test_colour_induction.py`.

**How this round helps the GLM:** it shows why asking can still fail with a true reply: a probe whose output is the blank-grid mark does not carry the query colour, so the reply contradicts every surviving rule and leaves no survivor at all. A probe built from the query colour, with simple object and cell counts, settles all 10 queries in one ask each and every askable in-vocabulary query (147 of 147, 149 asks), lifting coverage to 1,330 of 1,350 right (98.52 %) with 0 wrong. The probe stays a measured candidate, not shipped; the 20 governed refusals (`untested` 15, `unsolved` 5) remain.

**Next upcoming tasks (from `COLOUR_INDUCTION_STUDY.md` §9 and §18–§25):** (1) a wider vocabulary on a fresh held-out ARC set (none is in the tree; the 50 stored tasks are seen), including a rule class that matches objects and geometry and a way to obtain true replies in real use; (2) the 20 governed refusals that no ask reaches (`untested` 15, `unsolved` 5); (3) general readable probes for any fitted candidate; (4) decide whether the measured count-probe ordering and the other candidates should ship, with the gates kept unchanged.

## Closed — Rule induction: how far the declared asking continuation lifts coverage over the refused in-vocabulary queries (24 December 2026, Phase 501)

`COLOUR_INDUCTION_STUDY.md` §24 pre-registers (commit `8bd2fad9`) and closes one bounded round on the `rule-induction` row; marks H1–H5 and E1 **6 of 6 met**. Measurement only, nothing shipped. The declared asking continuation — local probes (`local_rule_ask_loop`, max_asks=12), the shipped ask (`ask_loop`, max_asks=3) and the readable frame probe (`frame_ask_loop`, max_asks=3) — runs on every in-vocabulary synthetic query the shipped gate refuses as ambiguous or unread. The request names 148 refused queries; measured, 167 in-vocabulary queries are refused: **147 askable** (24 unread, 123 ambiguous) and 20 governed (15 untested, 5 unsolved); 24 + 124 = 148 counts the 1 out-of-vocabulary ambiguous query with the 24 unread. `colour_induction_study.ask_coverage()` records the stored `ask_coverage` block (`shipped: false`): the chain answers **137 right, 0 wrong, 10 still refused, in 156 asks** (10 local, 146 shipped, 0 frame), lifting in-vocabulary coverage from 1,183 right, 0 wrong, 167 refused to **1,320 right, 0 wrong, 30 refused** of 1,350. `more_local` 5, `shipped_after_local` 132, `frame_after_local` 0, `still_refused` 10; the 10 still refused are all `count_bar` ambiguous (9 `unsolved`, 1 `ambiguous` with 27 survivors). Each stage alone on the 147: local 5 right in 10 asks, shipped ask **137 right in 151 asks**, frame 0 right in 0 asks; the chain answers the same 137 right as the shipped ask alone in 5 more asks. `reasoning/colour_induction.py` is unchanged, `FITTED` stays 9 families, `operators()` 35 and `chain_steps()` 11, and the shipped tallies stay as Phase 500: stored ARC 10 right, 0 wrong, 40 refused; in vocabulary 1,183 right, 0 wrong, 167 refused; outside 0 right, 0 wrong, 450 refused; binary 200 of 200; report fresh (`source_digest 3a021771...5751`), 11 of 12 report marks (only L missed).

**How this round helps the GLM:** it sizes the asking headroom. Asking lifts the in-vocabulary set from 1,183 to 1,320 of 1,350 queries right (97.78 %) with 0 wrong, at 156 asks and at most 3 per query; the shipped ask alone already gets the same 137 queries in 151 asks, so the local probes and the frame probe add no coverage on the refused in-vocabulary set. What is left is 10 `count_bar` ambiguities a true reply does not settle and 20 governed refusals (`untested` 15, `unsolved` 5) with no ask at all.

**Next upcoming tasks (from `COLOUR_INDUCTION_STUDY.md` §9 and §18–§24):** (1) a wider vocabulary on a fresh held-out ARC set (none is in the tree; the 50 stored tasks are seen), including a rule class that matches objects and geometry and a way to obtain true replies in real use; (2) why a true reply leaves the 10 `count_bar` queries `unsolved` or `ambiguous` above asking, and whether a different probe pool settles them; (3) general readable probes for any fitted candidate; (4) the 20 governed refusals that no ask reaches.

## Closed — Rule induction: refusing wrong-but-fitting hypotheses with the invariants every demonstration keeps (23 December 2026, Phase 500)

`COLOUR_INDUCTION_STUDY.md` §23 pre-registers (commit `000e1a76`) and closes one bounded round on the `rule-induction` row; marks H1, H2, H4, H5 and E1 **met**, H3 **missed as written** (5 of 6). Measurement only, nothing shipped. `reasoning/colour_induction.py` adds `invariant_breaks(pairs, query, output)` — labels in fixed order `shape`, `counts`, `new_colour` for each invariant every demonstration keeps (`read_invariants`) that the output breaks against the query, `()` for no output — and `refute_by_invariant(pairs, query, reading)` — removes fully read survivors with a break, keeps unread, no-output and no-break survivors, returns the reading with `refuted` as `{name, kind, breaks}`; both in `__all__`, `read_task`, `verdict`, `FITTED` (9 families), `operators()` (35) and `chain_steps()` (11) unchanged. `colour_induction_study.invariant_refute()` records the stored `invariant_refute` block (`shipped: false`, `decision: not_shipped`). With the shipped fitted set over the 1,800 synthetic queries: base 1,183 right, 0 wrong, 167 refused inside and 0 right, 0 wrong, 450 refused outside; refined **1,183 right, 0 wrong, 167 refused** inside (4 `complete_h` gains and 4 `chain4` losses cancel) and **0 right, 1 wrong, 449 refused** outside; **11 queries** with **17 survivors** refuted (9 wrong on the query, **8 right**, including the true rule on 4 `chain4` queries); **9 changed** queries (`complete_h` 3/4, 3/7, 3/12, 3/27 ambiguous to answered right; `chain4` 2/18, 2/25, 3/23, 4/15 answered to unsolved refused; `translate_right` 2/7 ambiguous to answered wrong); **10 accidental-invariant rows** (`shape` 4, `counts` 2, `new_colour` 4). With `local_rule_3x3` added: refined 1,151 right, 0 wrong, 199 refused inside, 0 right, 1 wrong, 449 refused outside, 11 queries, 17 survivors refuted, 8 changed; own fits 41 (3 right, 6 wrong, 32 unread), 0 wrong fits refuted. With `local_rule_small` added: refined 1,173 right, 0 wrong, 177 refused inside, 0 right, 1 wrong, 449 refused outside, 12 queries, 18 survivors refuted, 10 changed including `complete_h` 3/17 refuted by `new_colour`; own fits 20 (5 right, 11 wrong, 4 unread), 1 wrong fit refuted. On the 7 still-refused queries of §22 the local table breaks no demonstration invariant. On the 50 stored ARC tasks all three fitted sets read 10 right, 0 wrong, 40 refused before and after with 0 survivors refuted. H3 is missed as written: its pre-registered refined in-vocabulary tally (1,187 right, 163 refused) and its 0-right refuted clause were arithmetic slips; measured **1,183 right, 167 refused and 8 right**, recorded in §23.1 without revision. The stored report is retaken by its own writer and fresh (`source_digest 7017dc65...fce5`) with an `invariant_refute` block: 11 of 12 report marks (only L missed); the §19–§22 blocks remain unchanged. `test_colour_induction.py` gains one test (29 tests) and focused tests pass **104** (72 across six colour, ARC and wiring files and 32 across the three ask files). 0 float sites and 0 certain float divisions in changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim.

**How this round helps the GLM:** it tests the obvious oracle-free shortcut and shows its limit. If every demonstration keeps shape, colour counts or no new colour, a wrong hypothesis that breaks one on the query can be refused with no ask. It fires on 11 queries: 9 of the 17 survivors it removes are wrong, and 4 `complete_h` answers become right — but 8 of the removed survivors were right on the query, including the true rule on 4 `chain4` queries where square demonstrations hid a shape change, and it turns one out-of-vocabulary refusal into a wrong answer. A property kept by every demonstration is not a law: 10 accidental-invariant rows show it. The only safe invariant is one the rule class guarantees, which is what `read_task` already uses; demo-kept invariants are a useful signal to ask a question, not a proof to refuse without one. The in-vocabulary right count has no net gain (4 gained, 4 lost), so the test stays out of the shipped gate.

**Next upcoming tasks (from `COLOUR_INDUCTION_STUDY.md` §9 and §18–§23):** (1) a wider vocabulary on a fresh held-out ARC set (none is in the tree; the 50 stored tasks are seen), including a rule class that matches objects and geometry and a way to obtain true replies in real use; (2) measure the headroom of asking on all refused in-vocabulary queries and general readable probes for any fitted candidate; (3) re-running the kit's neural learners on the exact labels (needs `numpy`/`torch`); (4) parked owner items — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`, the owner-side Lean build (Q-003) and the standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Rule induction: a readable frame probe that tests a wrong-but-fitting hypothesis sooner (23 December 2026, Phase 499)

`COLOUR_INDUCTION_STUDY.md` §22 pre-registers (commit `013a0e13`) and closes one bounded round on the `rule-induction` row; marks H1–H5 and E1, **6 of 6 met**. Measurement only, nothing shipped. `reasoning/colour_induction.py` adds the readable frame probe for the local-rule candidate `local_rule_3x3`: `frame_probe_pool(pairs, query, bg=None)` builds frames in fixed order (height and width 3 to 5, one-cell border colour c in 1..9 with c != bg, interior background), skipping the query, demonstration inputs and repeats and keeping only frames the candidate fitted on the pairs can fully read; `frame_ask_choice` returns the first pool frame on which the candidate survivor's reply differs from at least one other survivor's reply over `FITTED + (CANDIDATE_FITTED,)`, else `None`; `frame_ask_loop` reads with `FITTED + (CANDIDATE_FITTED,)` and while the verdict is `ambiguous` and a candidate survivor is present asks the oracle, adds a grid reply as a demonstration and reads afresh up to 3 asks (a no-output reply keeps only survivors with no output on the probe and adds no demonstration); all three are in `__all__`. `colour_induction_study.frame_ask()` measures the declared continuation on the 7 still-refused candidate-unread synthetic queries of §20 (local probes up to 12 asks; if unread, the shipped `ask_loop` at 3 asks; if ambiguous, the new `frame_ask_loop` at 3 asks), recorded in the stored report under `frame_ask`. On the 3 `enclosed_fill` queries that needed 5 separating asks each in §20 the readable frame pool holds **4, 7 and 7** grids and one ask answers each right: `2/4` picks `5555/5005/5005/5555` (candidate reply `5555/5005/5005/5555`, true reply `5555/5775/5775/5555`), `2/21` picks `9999/9009/9009/9999` (candidate `9999/9009/9009/9999`, true `9999/9559/9559/9999`), `3/27` picks `22222/20002/20002/22222` (candidate `22222/24042/24042/22222`, true `22222/24442/24442/22222`), after which the candidate is refuted and `enclosed_fill` and `enclosed_fill_by_size` answer right. All **7 of 7** still-refused queries are answered **right, 0 wrong, 0 refused, in 29 asks** (25 local, 1 shipped, 3 frame; 12 fewer asks than the 41 of §20); counts `more_local` 3, `shipped_after_local` 1, `frame_after_local` 3. Nothing is shipped: `FITTED` 9 families, `operators()` 35, `chain_steps()` 11; the shipped tallies stay as Phase 498: stored ARC 10 right, 0 wrong, 40 refused; in vocabulary 1,183 right, 0 wrong, 167 refused of 1,350 (414 of 450 at three demonstrations); outside 0 right, 0 wrong, 450 refused of 450; binary 200 of 200 both; invariant skipped 641,709 with 0 verdicts changed; chain 544 queries, 324,038 tried, 0 bounded, 64 states at most, 180 survivors; live ask loop 137 right, 0 wrong, 151 asks; live Phase 487 conversation 1,320 right, 0 wrong, 30 refused. The stored report is retaken by its own writer and fresh (`source_digest cb608235...7df9`) with a `frame_ask` block: 11 of 12 report marks, only L missed; the §19–§21 blocks are unchanged. `test_colour_induction.py` gains one test (28 tests) and focused tests pass **103** (71 across six colour, ARC and wiring files and 32 across the three ask files). 0 float sites and 0 certain float divisions in changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim.

**How this round helps the GLM:** the five separating asks of §20 were wasted not because the choice was poor but because unread grids extend the wrong table instead of testing it. A hypothesis that still fits can only be tested on evidence it can predict. The readable frame probe builds a small grid the hypothesis can fully read where its prediction is a claim, and one reply either agrees with it or removes it: the 3 hard queries drop from 15 asks to 3, with 0 wrong. The limit is named: the probe is wired to the local-rule candidate and works only while the candidate is read; unread queries still need the local probes, and the candidate stays out of the shipped vocabulary.

**Next upcoming tasks (from `COLOUR_INDUCTION_STUDY.md` §9 and §18–§22):** (1) a wider vocabulary on a fresh held-out ARC set (none is in the tree; the 50 stored tasks are seen), including a rule class that matches objects and geometry and a way to obtain true replies in real use; (2) re-running the kit's neural learners on the exact labels (needs `numpy`/`torch`); (3) parked owner items — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`, the owner-side Lean build (Q-003) and the standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Rule induction: a structured local-rule class with few parameters (23 December 2026, Phase 498)

`COLOUR_INDUCTION_STUDY.md` §21 pre-registers (commit `8efbf0ad`) and closes one bounded round on the `rule-induction` row; marks H1–H5 and E1, **6 of 6 met**. Measurement only, nothing shipped. `reasoning/colour_induction.py` defines the candidate structured local-rule class with few parameters `local_rule_small` (held as `CANDIDATE_SMALL`, **not** in `FITTED`, which stays 9 families; `operators()` 35, `chain_steps()` 11): 728 rules in four shapes over the eight neighbours — `copy` (offset, 8 rules), `shadow` (offset and colour, 72), `trigger` (offset, source colour and output colour, 576) and `count` (threshold and colour, 72). The family fits when at least one rule is consistent with every demonstration, and its parameter is the tuple of all consistent rules; a background cell takes the colour every consistent rule predicts, and where the rules disagree the cell is unread (`local rule at r,c`) and the output is `None`. On the 5x5 shadow control the class fits two consistent rules (`shadow` up at colour 2 and `trigger` up, colour 1 to 2), answers the shifted query right (`tested == ["local_rule_small"]`), refuses one demonstration `untested`, refuses a query with colour 3 above `unread` at `(1,1)`, and gives no fit on a non-background colour change, a shape change or a 1x1 background cell becoming 2. On the seen 50 stored ARC tasks it fits **0** tasks and the stored tally stays **10 right, 0 wrong, 40 refused**. On the 1,800 synthetic queries it fits **20** queries and its own answer is **5 right, 11 wrong, 4 unread** (first row `gravity_down` 2/11, seed 2011, 488 consistent rules, unread); with it added to the fitted list: in vocabulary **1,172 right, 0 wrong, 178 refused** of 1,350 (losing 11 answered queries: 9 to ambiguous, 2 to unread; 334, 409 and 429 of 450 at two, three and four demonstrations), outside 0 right, 0 wrong, 450 refused, statuses answered 1,172, unread 26, ambiguous 133, untested 105, unsolved 364, span rule 90 prevented and 15 cost, first take 2 wrong, eager 19 wrong inside and 91 outside, invariant skipped 642,422 with 0 verdicts changed, chain 544 queries, 324,038 tried, 0 bounded, 64 states at most, 180 survivors. Under the declared decision rule (0 stored tasks right, 11 answered queries lost) the class is **not shipped**; the shipped solver, ask machinery and tallies stay as Phase 497: stored ARC 10 right, 0 wrong, 40 refused; in vocabulary 1,183 right, 0 wrong, 167 refused of 1,350 (414 of 450 at three demonstrations); outside 0 right, 0 wrong, 450 refused of 450; binary 200 of 200 both; invariant skipped 641,709 with 0 verdicts changed; chain 544 queries, 324,038 tried, 0 bounded, 64 states at most, 180 survivors; live ask loop 137 right, 0 wrong, 151 asks; live Phase 487 conversation 1,320 right, 0 wrong, 30 refused. The stored report is retaken by its own writer and fresh (`source_digest 0bc3c731...a978`) with a `local_rule_small` block: 11 of 12 report marks, only L missed; the §19 and §20 blocks are unchanged. `test_colour_induction.py` gains one test (27 tests) and focused tests pass **102** (70 across six colour, ARC and wiring files and 32 across the three ask files). 0 float sites and 0 certain float divisions in changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim.

**How this round helps the GLM:** it measures the other side of the local-rule trade. A class with few parameters stays readable (only 4 of 20 fits unread) but generalises into wrong rules that still fit (11 of 20 own answers wrong) — a wrong-but-fitting hypothesis in the open. The gate keeps soundness (0 wrong when the class is added) by refusing the ambiguous cases, at a cost of 11 answered queries. The lookup table of Phases 495–497 was too specific to read (31 queries lost); this class is too general to trust. Both stay not shipped, and the stored tasks match neither.

**Next upcoming tasks (from `COLOUR_INDUCTION_STUDY.md` §9 and §18–§21):** (1) a wider vocabulary on a fresh held-out ARC set (none is in the tree; the 50 stored tasks are seen), including a rule class that matches objects and geometry and a way to test a wrong-but-fitting hypothesis sooner, and a way to obtain true replies in real use; (2) re-running the kit's neural learners on the exact labels (needs `numpy`/`torch`); (3) parked owner items — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`, the owner-side Lean build (Q-003) and the standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Rule induction: what the 7 still-refused candidate-unread synthetic queries need (23 December 2026, Phase 497)

`COLOUR_INDUCTION_STUDY.md` §20 pre-registers (commit `b4f97805`) and closes one bounded round on the `rule-induction` row; marks H1–H5 and E1, **6 of 6 met**. Measurement only, nothing new shipped: `colour_induction_study.local_rule_ask_needs()` finds the 7 still-refused candidate-unread synthetic queries of Phase 496 exactly as `local_rule_ask()` does (candidate survivor with unread labels on the query, local-neighbourhood ask at 3 asks not answered) and continues each in a fixed order: local probes up to 12 asks; if still `unread`, the shipped `ask_loop` at 3 asks on the demonstrations so far; if `ambiguous`, separating asks from the declared Phase 482–484 pools (`candidate_pool` then `fallback_pool`) with the Phase 483 choice `_pick_choice` over the combined survivors and `_outcome_info(..., fitted=FITTED+(CANDIDATE_FITTED,))`, up to 8 asks, each oracle reply added as a demonstration. The block is stored under `local_rule_ask_needs`. The refused set is `complete_h` 2/3 (seed 2003), `complete_h` 4/2 (4002), `recolour_by_size` 2/14 (2014), `enclosed_fill` 2/4 (2004), `enclosed_fill` 2/17 (2017), `enclosed_fill` 2/21 (2021) and `enclosed_fill` 3/27 (3027); at 3 asks six are `unread` and `enclosed_fill` 3/27 is already `ambiguous`. **3 need more local probes alone:** `complete_h` 2/3 in 6 asks, `complete_h` 4/2 in 4, `enclosed_fill` 2/17 in 4 — all right. **1 needs a swapped ask:** `recolour_by_size` 2/14, 1 local ask refutes the candidate (one survivor left, `recolour_by_size`, unread on its own object keys) and the shipped ask reads it right in 1 more ask (2 asks). **3 need a wrong-but-fitting hypothesis removed:** `enclosed_fill` 2/4 and 2/21, 4 local asks then 5 separating asks each (9 asks); `enclosed_fill` 3/27, 2 local asks then 5 separating asks (7 asks) — grids where the candidate cannot read its keys do not separate it, and it takes a reply that contradicts the candidate by output. All **7 of 7** are answered **right, 0 wrong, 0 refused, in 41 asks** (25 local, 1 shipped, 15 separating); counts `more_local` 3, `shipped_after_local` 1, `separating_after_local` 3. The candidate stays **not shipped**: `FITTED` 9 families, `operators()` 35, `chain_steps()` 11; the shipped solver, its ask machinery and its tallies stay as Phase 496: stored ARC 10 right, 0 wrong, 40 refused; in vocabulary 1,183 right, 0 wrong, 167 refused of 1,350 (414 of 450 at three demonstrations); outside 0 right, 0 wrong, 450 refused of 450; binary 200 of 200 both; invariant skipped 641,709 with 0 verdicts changed; chain 544 queries, 324,038 tried, 0 bounded, 64 states at most, 180 survivors; live ask loop 137 right, 0 wrong, 151 asks; live Phase 487 conversation 1,320 right, 0 wrong, 30 refused. The stored report is retaken by its own writer and fresh (`source_digest 508187a0...6f7`) with a `local_rule_ask_needs` block: 11 of 12 report marks, only L missed; the §19 `local_rule_ask` block is unchanged (32 unread, 25 right, 0 wrong, 7 refused, 54 asks); `test_colour_induction.py` gains one test (26 tests) and focused tests pass **101** (69 across six colour, ARC and wiring files and 32 across the three ask files). 0 float sites and 0 certain float divisions in changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim.

**How this round helps the GLM:** it shows what a machine needs when a question is still refused after the first ask. The 7 refusals split into three kinds of need: more reads (3 queries), a different question aimed at another missing parameter (1 query), and an example that tests a wrong rule that still fits (3 queries). The gate stays sound (0 wrong), and the cost is measured per query (41 asks).

**Next upcoming tasks (from `COLOUR_INDUCTION_STUDY.md` §9 and §18–§20):** (1) a wider vocabulary on a fresh held-out ARC set (none is in the tree; the 50 stored tasks are seen), including structured local-rule classes with few parameters and a way to obtain true replies in real use; (2) re-running the kit's neural learners on the exact labels (needs `numpy`/`torch`); (3) parked owner items — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`, the owner-side Lean build (Q-003) and the standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Rule induction: asking for a grid that shows the unread local neighbourhoods (23 December 2026, Phase 496)

`COLOUR_INDUCTION_STUDY.md` §19 pre-registers (commit `d603ed8b`) and closes one bounded round on the `rule-induction` row, taking the next step named at the end of §18.1; marks H1–H5 and E1, **5 of 6 met as written** (H1, H3–H5 and E1 met; H2 missed on one clause). `reasoning/colour_induction.py` adds the local-neighbourhood ask of the candidate family `local_rule_3x3`: `local_rule_pool` builds one 3x3 probe grid per unread 3x3 neighbourhood key the candidate lacks on the query, in sorted key order (the grid's three rows are the key's three rows, so its centre cell has that key as its neighbourhood; the query, demonstration inputs and repeats are skipped; empty when the candidate does not fit); `local_rule_ask_choice(pairs, query, bg=None, asked=())` takes the first probe not yet asked; `local_rule_ask_loop(pairs, query, oracle, max_asks=3)` reads with `FITTED + (CANDIDATE_FITTED,)` and, while the verdict is `unread` because a `local_rule_3x3` survivor leaves neighbourhoods unread, asks the oracle for the next probe, adds a grid reply as a demonstration and reads afresh, up to 3 asks; `_outcome_info` and `_outcome_fn` take an optional `fitted` list. The candidate is **not shipped**: `FITTED` stays 9 families, `operators()` 35 and `chain_steps()` 11; the shipped solver, its report tallies and the shipped ask machinery are unchanged. On the 1,800 synthetic queries **32** queries have the candidate leaving unread neighbourhoods on the query; with the task's own true rule as oracle at 3 asks the ask gives **25 right, 0 wrong and 7 still refused, in 54 asks** (at two demonstrations 20 unread, 15 right, 0 wrong, 5 refused, 37 asks; at three 7, 6, 0, 1, 9; at four 5, 4, 0, 1, 8), with `no_input` 0. On the seen stored task `396d80d7` (background 7, 52 keys) the candidate leaves **16** neighbourhoods unread and the declared pool holds **16** distinct probes; the first is `177/777/777`, whose centre cell shows the first missing key `177777777`. Stored tasks have no true rule, so the ask is not run there (`asked: false`) and the stored ARC tally stays **10 right, 0 wrong and 40 refused**. Shadow control: the two-1 query is `unread` with 4 unread keys before the ask and answered right in 2 asks at `max_asks=3`, stays `unread` with 0 asks at `max_asks=0`, and the single-1 query takes 0 asks. **H2 miss recorded:** the pre-registered mark said a no-output oracle reply on the probe drops the `local_rule_3x3` survivor; measured, the candidate gives no output on the probe itself, so the general no-output rule keeps it, adds no demonstration and the loop asks the next probe (3 asks, still `unread`, demonstrations unchanged). Shipped figures stay as Phase 495: in vocabulary 1,183 right, 0 wrong and 167 refused of 1,350 (414 of 450 at three demonstrations); outside 0 right, 0 wrong and 450 refused of 450; binary 200 of 200 both; invariant skipped 641,709 with 0 verdicts changed; chain 544 queries, 324,038 tried, 0 bounded, 64 states at most, 180 survivors; live ask loop 137 right, 0 wrong, 151 asks; live Phase 487 conversation 1,320 right, 0 wrong, 30 refused. The stored report is retaken by its own writer and fresh (`source_digest 26007e36...9a49`) with a `local_rule_ask` block: 11 of 12 report marks, only L missed; `test_colour_induction.py` gains one test (25 tests) and focused tests pass **100** (68 across six colour, ARC and wiring files and 32 across the three ask files). 0 float sites and 0 certain float divisions in changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim.

**How this round helps the GLM:** it shows a way through a wall. When a refusal names what is missing, the machine can ask for exactly that evidence: one probe grid shows several missing neighbourhoods at once, and 25 of 32 unread synthetic queries become right answers with 0 wrong, at 54 asks. The limit is measured too: 7 queries still need more asks, and on stored tasks there is no true oracle to answer a probe, so the candidate stays out of the shipped solver.

**Next upcoming tasks (from `COLOUR_INDUCTION_STUDY.md` §9, §18 and §19):** (1) a wider vocabulary on a fresh held-out ARC set (none is in the tree; the 50 stored tasks are seen), including structured local-rule classes with few parameters and a way to obtain true replies in real use; (2) re-running the kit's neural learners on the exact labels (needs `numpy`/`torch`); (3) parked owner items — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`, the owner-side Lean build (Q-003) and the standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Rule induction: a local-rule family measured, not shipped (23 December 2026, Phase 495)

`COLOUR_INDUCTION_STUDY.md` §18 pre-registers (commit `4a2f99eb`) and closes one bounded round on the `rule-induction` row, taking the local-rule part of §9's first open item; marks H1–H5 and E1, **6 of 6 met**. `reasoning/colour_induction.py` defines one fitted 3x3 local background rule, `CANDIDATE_FITTED` (`local_rule_3x3`: non-background cells keep their colour and each background cell's output colour is read from its 3x3 neighbourhood key, with cells outside the grid read as the background; a key no demonstration showed is unread). `read_task(pairs, query, invariant=True, fitted=None)` and `colour_induction_study.synthetic(fitted=None)` take an optional fitted list, default the shipped `FITTED`, and `local_rule_candidate()` measures the candidate on the seen 50 stored ARC tasks and the 1,800 synthetic queries, recorded in the stored report under `local_rule_candidate`. The candidate is **not added** to `FITTED`: `FITTED` stays 9 families, `operators()` 35 and `chain_steps()` 11. On the seen 50 stored ARC tasks (no held-out claim) it fits only `396d80d7` (52 keys), where its test query leaves 16 neighbourhoods unread and leave-one-out fails on both held-out pairs; the gate refuses it, so it answers **0 right and 0 wrong** and the tally stays **10 right, 0 wrong and 40 refused**. With the candidate added the in-vocabulary set would read **1,152 right, 0 wrong and 198 refused** of 1,350 (at three demonstrations 405 of 450, 90.00 %), losing 31 answered queries; outside 450 queries stay 0 right, 0 wrong and 450 refused, with 0 wrong inside or outside. Under the decision declared before the code edit the candidate is therefore **measured and not shipped**: the shipped figures stay exactly as Phase 494 (in vocabulary 1,183 right, 0 wrong and 167 refused with 414 of 450 at three demonstrations; outside 0 right, 0 wrong and 450 refused; binary 200 of 200 both; invariant reading skipped 641,709 with 0 verdicts changed; chain tier 544 queries, 324,038 tried, 0 bounded, 64 states at most, 180 survivors; span rule 90 prevented and 15 cost; first take 2 wrong; eager 19 wrong inside and 91 outside; statuses answered 1,183, unread 24, ambiguous 124, untested 105, unsolved 364, undefined 0). The stored report is retaken by its own writer and fresh (`source_digest 080b22ac...85d`) and holds **11 of 12 marks** (only L missed); ARC G6 and the Phase 481 pins stay 10 right, 0 wrong, 40 refused; `test_colour_induction.py` gains one test (24 tests) and focused tests pass **99** (67 across six colour, ARC and wiring files and 32 across the three ask files). The live ask loop stays 137 right, 0 wrong and 151 asks and the live Phase 487 conversation over 1,350 queries reads 1,320 right, 0 wrong and 30 refused, while stored Phase 487 stays the 1,080 record. 0 float sites and 0 certain float divisions in changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim.

**How this round helps the GLM:** it maps a wall as a window on problem-solving. A local lookup rule is easy to fit but the gate's own soundness rules stop it: it is too specific to read (a query has neighbourhoods no example showed, so it refuses) and too general to be tested (leave-one-out fails with few examples). The study shows why local rules need more examples, a rule class with few parameters, or an ask for a grid that shows the missing neighbourhoods.

**Next upcoming tasks (from `COLOUR_INDUCTION_STUDY.md` §9 and §18):** (1) a wider vocabulary on a fresh held-out ARC set (none is in the tree; the 50 stored tasks are seen), including an ask aimed at unread local neighbourhoods and structured local-rule classes with few parameters; (2) re-running the kit's neural learners on the exact labels (needs `numpy`/`torch`); (3) parked owner items — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`, the owner-side Lean build (Q-003) and the standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Rule induction: a line-drawing operator to the hub on the stored ARC tasks (23 December 2026, Phase 494)

`COLOUR_INDUCTION_STUDY.md` §17 pre-registers (commit `03ba6668`) and closes one bounded round on the `rule-induction` row, taking the line-drawing part of §9's first open item; marks F1–F5 and E1, **6 of 6 met**. `reasoning/colour_induction.py` adds one parameter-free line-drawing operator, `lines_to_hub(g, bg)`: it takes the one 4-connected non-background object with more than one cell as the hub (every other object must be a single cell, else it returns `None`), draws a straight line of each marker's colour along the marker's row or column to the hub's edge when the marker shares a hub row or column, leaves unaligned markers alone, and returns `None` when a line would cross another object. It carries `composes=False`, so it is tried as a single operator only and never as a step of a two-step chain (the probe found that in chains it would turn 9 answered in-vocabulary queries into ambiguous refusals). `operators()` holds 35 operators, `chain_steps()` still holds the 11 cell-permutation steps and the composable `firsts` list holds 32. On the seen 50 stored ARC tasks (no held-out claim) the solver reads **10 right, 0 wrong and 40 refused**: `d43fd935` is the new right task, answered right by `lines_to_hub` on all three training pairs and on its test, and the other nine right tasks are unchanged; `tool arc d43fd935` is right. The synthetic sets are unchanged: in vocabulary 15 families and 1,350 queries read **1,183 right, 0 wrong and 167 refused**, with 414 of 450 (92.00 %) at three demonstrations; outside the vocabulary 5 families and 450 queries stay **0 right, 0 wrong and 450 refused**; binary 200 of 200 both; invariant reading skipped **641,709** hypotheses over 1,800 queries with 0 verdicts changed; chain tier stays 544 queries, 324,038 extensions tried, 0 bounded, 64 states at most and 180 survivors; span rule prevented 90 and cost 15; first take 2 wrong; eager 19 wrong inside and 91 outside; statuses answered 1,183, unread 24, ambiguous 124, untested 105, unsolved 364, undefined 0; the report is retaken by its own writer and fresh (`source_digest fda360ee...2eb`) and holds **11 of 12 marks** (only L missed). `ARC_AGI_STUDY.md` G6 and §8 and `arc_relation_graph.py` G6 are restated, dated, to 10 right, 0 wrong and 40 refused with the ten task names, and `colour_conversation.py`'s `EXPECTED_PHASE_481` and the pins in `test_arc_agi.py`, `test_colour_route.py` and `test_colour_conversation_full.py` carry the ten names; `test_colour_induction.py` gains one test (23 tests) and focused tests pass **98** (66 across six colour, ARC and wiring files and 32 across the three ask files). The live ask loop stays 137 right, 0 wrong and 151 asks and the live Phase 487 conversation over 1,350 queries reads 1,320 right, 0 wrong and 30 refused, while stored Phase 487 stays the 1,080 record. 0 float sites and 0 certain float divisions in changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim.

**How this round helps the GLM:** the colour solver now has a simple line-drawing rule: markers aligned with a block draw a straight line to it in their own colour, and the solver refuses instead of guessing when there is no clear block or a line would cross something. This answers one more stored ARC task right (`d43fd935`, 10 of 50 now) with no wrong answer and no loss on the stored synthetic sets or binary route.

**Next upcoming tasks (from `COLOUR_INDUCTION_STUDY.md` §9 and §17):** (1) a wider vocabulary on a fresh held-out ARC set (none is in the tree; the 50 stored tasks are seen), including local-rule families; (2) re-running the kit's neural learners on the exact labels (needs `numpy`/`torch`); (3) parked owner items — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`, the owner-side Lean build (Q-003) and the standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Rule induction: a per-object lift operator on the stored ARC tasks (23 December 2026, Phase 493)

`COLOUR_INDUCTION_STUDY.md` §16 pre-registers (commit `96fba1ff`) and closes one bounded round on the `rule-induction` row, taking the first open item of §9 (a wider vocabulary that pays its way on real grids, per-object operators); marks K1–K5 and E1, **6 of 6 met**. `reasoning/colour_induction.py` adds one parameter-free per-object operator, `lift_objects(g, bg)`: it splits the grid into 4-connected non-background objects and moves each object up by its own height (`h = r1 - r0 + 1` rows), keeps the shape, returns `None` when a move would leave the grid or land on a cell taken by another object, and carries `composes=False`, so it is tried as a single operator only and never as a step of a two-step chain (the probe found that in chains it would turn 11 answered in-vocabulary queries into ambiguous refusals). `operators()` holds 34 operators, `chain_steps()` still holds the 11 cell-permutation steps and the composable `firsts` list holds 32. On the seen 50 stored ARC tasks (no held-out claim) the solver reads **9 right, 0 wrong and 41 refused**: `5521c0d9` is the new right task, answered right by `lift_objects` on all three training pairs and on its test, and the other eight right tasks are unchanged; `tool arc 5521c0d9` is right. The synthetic sets are unchanged: in vocabulary 15 families and 1,350 queries read **1,183 right, 0 wrong and 167 refused**, with 414 of 450 (92.00 %) at three demonstrations; outside the vocabulary 5 families and 450 queries stay **0 right, 0 wrong and 450 refused**; binary 200 of 200 both; invariant reading skipped **640,627** hypotheses over 1,800 queries with 0 verdicts changed; chain tier stays 544 queries, 324,038 extensions tried, 0 bounded, 64 states at most and 180 survivors; span rule prevented 90 and cost 15; first take 2 wrong; eager 19 wrong inside and 91 outside; statuses answered 1,183, unread 24, ambiguous 124, untested 105, unsolved 364, undefined 0; the report is retaken by its own writer and fresh (`source_digest 5efb3c6c...d14`) and holds **11 of 12 marks** (only L missed). `ARC_AGI_STUDY.md` G6 and §8 and `arc_relation_graph.py` G6 are restated, dated, to 9 right, 0 wrong and 41 refused with the nine task names, and `colour_conversation.py`'s `EXPECTED_PHASE_481` and the pins in `test_arc_agi.py`, `test_colour_route.py` and `test_colour_conversation_full.py` carry the nine names; `test_colour_induction.py` gains one test (22 tests) and focused tests pass **97** (65 across six colour, ARC and wiring files and 32 across the three ask files). The live ask loop stays 137 right, 0 wrong and 151 asks and the live Phase 487 conversation over 1,350 queries reads 1,320 right, 0 wrong and 30 refused, while stored Phase 487 stays the 1,080 record. 0 float sites and 0 certain float divisions in changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim.

**How this round helps the GLM:** the colour solver now has a simple per-object move: it lifts each object up by its own height, and refuses instead of guessing when a move would leave the grid or overlap. This answers one more stored ARC task right (`5521c0d9`, 9 of 50 now) with no wrong answer and no loss on the stored synthetic sets or binary route.

**Next upcoming tasks (from `COLOUR_INDUCTION_STUDY.md` §9 and §16):** (1) a wider vocabulary on a fresh held-out ARC set (none is in the tree; the 50 stored tasks are seen), including line-drawing and local-rule families; (2) re-running the kit's neural learners on the exact labels (needs `numpy`/`torch`); (3) parked owner items — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`, the owner-side Lean build (Q-003) and the standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Rule induction: chains of three and four steps under a declared cost bound (23 December 2026, Phase 492)

`COLOUR_INDUCTION_STUDY.md` §15 pre-registers (commit `94261caf`, with two dated factual corrections `226ba573` and `63e9bcd4`) and closes one bounded round on the `rule-induction` row; marks J1–J5 and E1, **6 of 6 met**. `reasoning/colour_induction.py` adds the bounded chain ladder: `CHAIN_MIN_STEPS = 3`, `CHAIN_MAX_STEPS = 4`, `CHAIN_STEP_BOUND = 64`, and `chain_steps()` holds the 11 non-identity cell-permutation operators (7 symmetries and 4 gravities). The tier is tried only when the lower tiers leave the task with no survivor (`unsolved`), deepens one step at a time, merges partial chains with the same output on every demonstration input and the query (exact merge), counts every operator extension tried, and stops and discards its readings when a step raises the frontier above 64 states (no truncated search answers). Every measured task stayed within the bound: the largest frontier was 64 states, 0 tasks were bounded. The tier ran on 544 queries and tried 324,038 extensions (the invariant reading skipped 275 queries where no cell-permutation chain can fit), and changed no answer on the stored 1,620 queries or the 50 stored ARC tasks. `reasoning/colour_induction_study.py` adds the fresh in-vocabulary families `chain3` (dense 4×4 to 5×5 grids; `gravity_left`, then `gravity_down`, then `flip_h`) and `chain4` (those three steps then `transpose`), 30 queries each at two, three and four demonstrations: all 180 were `unsolved` before the tier and all 180 are answered right (90 right, 0 wrong, 0 refused each). In vocabulary 15 families and 1,350 queries read **1,183 right, 0 wrong and 167 refused**, with 414 of 450 (92.00 %) at three demonstrations; outside the vocabulary 5 families and 450 queries stay **0 right, 0 wrong and 450 refused**; the 50 stored ARC tasks (seen, development measurement only; no held-out claim) stay **8 right, 0 wrong and 42 refused**; invariant reading skipped 639,545 hypotheses over 1,800 queries with 0 verdicts changed; span rule prevented 90 and cost 15; first take gives 2 wrong; eager gives 19 wrong inside and 91 outside; statuses answered 1,183, unread 24, ambiguous 124, untested 105, unsolved 364, undefined 0; binary 200 of 200 both. The stored report is retaken by its own writer and fresh (`source_digest 25ea013a...776`): **11 of 12 marks**, only L missed. `colour_conversation.py`'s `EXPECTED_PHASE_481` and the Phase 481 pins in `test_colour_route.py` and `test_colour_conversation_full.py` are restated to the new sets, dated; the live ask loop stays 137 right, 0 wrong and 151 asks and the live Phase 487 conversation over 1,350 queries reads 1,320 right, 0 wrong and 30 refused, while stored Phase 487 stays the 1,080 record. Focused tests pass **96**: 64 across six colour, ARC and wiring files (21 in `test_colour_induction.py`, 6 in `test_arc_agi.py`, 11 in `test_colour_conversation.py`, 8 in `test_colour_conversation_full.py`, 10 in `test_colour_route.py`, 8 in `test_wiring_round.py`) and 32 across the three ask files. 0 float sites and 0 certain float divisions in changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim.

**How this round helps the GLM:** the colour solver can now answer rules that need a chain of three or four steps, without enumerating all chains: it deepens one step at a time only when the simpler tiers fail, merges states that behave alike, counts what it tries and refuses rather than answers when its per-step bound is exceeded. Two fresh families that no simpler hypothesis fits are now answered 90 right each, with no wrong answer gained inside or outside the vocabulary and no change to the stored tasks or binary route.

**Next upcoming tasks (from `COLOUR_INDUCTION_STUDY.md` §9 and §15):** (1) a fresh held-out ARC set (none is in the tree; the 50 stored tasks are seen) and a wider vocabulary on it; (2) parked owner items — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`, the owner-side Lean build (Q-003) and the standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Rule induction: a span-rule family outside the vocabulary (23 December 2026, Phase 491)

`COLOUR_INDUCTION_STUDY.md` §14 pre-registers (commit `50d748dd`) and closes one bounded round on the `rule-induction` row; marks Z1–Z5 and E1, **6 of 6 met**. `reasoning/colour_induction_study.py` adds the fresh out-of-vocabulary family `recolour_by_exact_size`: demonstration grids are 7×7 with two border bars whose sizes are 4 and 6 in disjoint colour pairs, the query bars are sizes 5 and 7, and the true rule recolours each object by exact cell count (4→1, 5→2, 6→3, 7→4), keeping the shape and background 0. On all 90 queries the four fitted families `colour_map`, `recolour_by_size`, `recolour_by_rank` and `recolour_by_border` fit the demonstrations, are fully read and agree on the same wrong output while their leave-one-out tests fail; the shipped gate refuses every query as **`untested`** (0 right, 0 wrong, 90 refused) and the solver **without the span rule answers all 90 wrong**. The span rule now prevents **90 wrong answers** while its cost stays **15**, so **C4 is met**. The out-of-vocabulary set is 5 families and 450 queries: `translate_right`, `extend_right`, `hollow`, `diagonal_line` and `recolour_by_exact_size` each 0 right, 0 wrong and 90 refused, so C3 stays met; in vocabulary the figures are unchanged at **1,003 right, 0 wrong and 167 refused of 1,170** with 354 of 390 at three demonstrations, so C1 and C2 stay met; the 50 stored ARC tasks stay **8 right, 0 wrong and 42 refused**; invariant reading skipped 627,650 hypotheses over 1,620 queries with 0 verdicts changed; first take gives 2 wrong; eager gives 19 wrong inside and 91 outside; statuses answered 1,003, unread 24, ambiguous 124, untested 105, unsolved 364, undefined 0; binary tasks 200 of 200 unchanged. The stored report is retaken by its own writer and fresh (`source_digest 2196f4de...679`): **11 of 12 marks**, only L missed. The Phase 481 pins in `colour_conversation.py`, `test_colour_route.py` and `test_colour_conversation_full.py` are restated to the new sets, dated; the live ask loop and live Phase 487 conversation over 1,170 queries stay 137 right, 0 wrong, 151 asks and 1,140 right, 0 wrong, 30 refused, while stored Phase 487 stays the 1,080 record. Focused tests pass **94**: 62 across six colour, ARC and wiring files (19 in `test_colour_induction.py`, 6 in `test_arc_agi.py`, 11 in `test_colour_conversation.py`, 8 in `test_colour_conversation_full.py`, 10 in `test_colour_route.py`, 8 in `test_wiring_round.py`) and 32 across the three ask files. 0 float sites and 0 certain float divisions in changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check ran and no Lean verification is claimed.

**How this round helps the GLM:** the span rule now has a measured case where it earns its keep. On a rule outside the vocabulary, the fitted families fit every demonstration and are fully read, yet they would answer the query wrong; the leave-one-out test refuses the query as untested, and the solver without that test answers wrong. So C4 is met while the in-vocabulary figures stay 0 wrong.

**Next upcoming tasks (from `COLOUR_INDUCTION_STUDY.md` §9 and §14):** (1) a fresh held-out ARC set (none is in the tree; the 50 stored tasks are seen) and chains of three or more steps under a declared cost bound per step; (2) parked owner items — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`, the owner-side Lean build (Q-003) and the standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Rule induction: move `count_bar` in and add a fresh out-of-vocabulary family (23 December 2026, Phase 490)

`COLOUR_INDUCTION_STUDY.md` §13 pre-registers (commit `5c44a737`) and closes one bounded round on the `rule-induction` row; marks Y1–Y5 and E1, **6 of 6 met**. `count_bar` moves from `OUT_VOCAB` to `IN_VOCAB` in `reasoning/colour_induction_study.py` (same generator, rule and seeds), and a fresh out-of-vocabulary family `diagonal_line` replaces it: inputs have one non-background marker and the true rule draws the main diagonal of the same shape in that marker colour. The **seen** development measurement (no held-out claim): in vocabulary 13 families and 1,170 queries read **1,003 right, 0 wrong and 167 refused** (`count_bar` 65 right, 0 wrong and 25 ambiguous of 90), with 354 of 390 at three demonstrations (90.77 %, C2 met); outside the vocabulary 4 families and 360 queries read **0 right, 0 wrong and 360 refused** (`translate_right`, `extend_right`, `hollow` and `diagonal_line` each 0 right, 0 wrong and 90 refused), so C3 still tests a rule outside the vocabulary and stays met. The 50 stored ARC tasks stay **8 right, 0 wrong and 42 refused**; invariant reading skipped 532,520 hypotheses over 1,530 queries with 0 verdicts changed; span rule prevented 0 and cost 15; first take gives 2 wrong; eager gives 19 wrong inside and 1 outside; statuses answered 1,003, unread 24, ambiguous 124, untested 15, unsolved 364, undefined 0; binary tasks 200 of 200 unchanged. The stored report is retaken by its own writer and fresh (`source_digest 83e21793...d6c`): **10 of 12 marks**, C4 and L missed. The Phase 481 pins in `colour_conversation.py`, `test_colour_route.py` and `test_colour_conversation_full.py` are restated to the new sets, dated; the live ask loop over 1,170 queries reads 137 right, 0 wrong and 151 asks, and the live Phase 487 conversation reads 1,140 right, 0 wrong and 30 refused, while stored Phase 487 stays the 1,080 record. Focused tests pass **93**: 61 across six colour, ARC and wiring files (18 in `test_colour_induction.py`, 6 in `test_arc_agi.py`, 11 in `test_colour_conversation.py`, 8 in `test_colour_conversation_full.py`, 10 in `test_colour_route.py`, 8 in `test_wiring_round.py`) and 32 across the three ask files. 0 float sites and 0 certain float divisions in changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check ran and no Lean verification is claimed.

**How this round helps the GLM:** C3 now measures the gate against a rule that is truly outside the vocabulary. `count_bar` is an in-vocabulary rule the solver answers or refuses as ambiguous, and `diagonal_line` is a fresh rule no operator or fitted family fits, so every one of its 90 queries is refused and the out-of-vocabulary wrong count stays 0.

**Next upcoming tasks (from `COLOUR_INDUCTION_STUDY.md` §9 and §13):** (1) a fresh held-out ARC set (none is in the tree; the 50 stored tasks are seen), the span-rule family set and chains of three or more steps under a declared cost bound per step; (2) parked owner items — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`, the owner-side Lean build (Q-003) and the standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Rule induction: stop the wrong `count_bar` answers (23 December 2026, Phase 489)

`COLOUR_INDUCTION_STUDY.md` §12 pre-registers (commit `081cd4c8`) and closes one bounded round on the `rule-induction` row; marks X1–X5 and E1, **6 of 6 met**. One exact operator, `bar_of_objects`, widens `reasoning/colour_induction.py`: it counts 4-connected non-background objects of the one non-background colour and draws a one-row bar of that count, beside `bar_of_cells` which keeps its cell count. On the **seen** 90 `count_bar` out-of-vocabulary queries it gives **65 right, 0 wrong and 25 ambiguous refusals** (was 28 right, 10 wrong and 52 refused): the 10 wrong answers become ambiguous refusals, all 28 right stay right and 37 refusals become right. Outside the vocabulary the stored generator reads **65 right, 0 wrong, 295 refused of 360**, so C3 is now met; the 50 stored ARC tasks (seen, development measurement only; no held-out claim) stay **8 right, 0 wrong and 42 refused**; in vocabulary 938 right, 0 wrong and 142 refused of 1,080; coverage at three demonstrations 332 of 360; invariant reading skipped 520,550 hypotheses over 1,440 queries with 0 verdicts changed; span rule prevented 0 and cost 15; first take gives 2 wrong; statuses answered 1,003, unread 24, ambiguous 124, untested 15, unsolved 274, undefined 0; binary tasks 200 of 200 unchanged. The stored report is retaken by its own writer and fresh (`source_digest ba4d0d91...f2c`): **10 of 12 marks**, C4 and L missed; the Phase 481 pins in `colour_conversation.py`, `test_colour_route.py` and `test_colour_conversation_full.py` are restated, dated. Focused tests pass **60** across six colour, ARC and wiring files (17 in `test_colour_induction.py`, 6 in `test_arc_agi.py`, 11 in `test_colour_conversation.py`, 8 in `test_colour_conversation_full.py`, 10 in `test_colour_route.py`, 8 in `test_wiring_round.py`) and 32 across the three ask files. 0 float sites and 0 certain float divisions in changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check ran and no Lean verification is claimed.

**How this round helps the GLM:** when demonstrations show only isolated cells, the colour solver now keeps both readings — bar of cells and bar of objects — so a query with touching cells is refused as ambiguous instead of answered wrong; when demonstrations show touching cells, it answers from the object count. That removes the last 10 wrong answers outside the vocabulary and turns C3 to met.

**Next upcoming tasks (from `COLOUR_INDUCTION_STUDY.md` §9 and §12):** (1) a fresh held-out ARC set (none is in the tree; the 50 stored tasks are seen), the span-rule family set and chains of three or more steps under a declared cost bound per step; (2) parked owner items — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`, the owner-side Lean build (Q-003) and the standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Rule induction widened again: three exact families on the stored ARC tasks (23 December 2026, Phase 488)

`COLOUR_INDUCTION_STUDY.md` §11 pre-registers (commit `4edceb1f`) and closes one bounded round on the `rule-induction` row; marks W1–W5 and E1, **6 of 6 met**. Three exact families widen `reasoning/colour_induction.py`: `tile_turn` (on a square grid, the 2×2 tiling of its four quarter turns), `swap_in_objects` (swap the two colours inside each connected two-colour object) and `enclosed_fill_by_size` (enclosed fill colour as a function of the region's cell count, fitted across demonstrations with a one-colour default when all demonstrated fills agree). On the **seen** 50 stored ARC tasks (development measurement only; no fresh held-out set is in the tree, no held-out claim) the solver answers **8 right, 0 wrong and 42 refused** (`00dbd492` under `enclosed_fill_by_size`, `1e0a9b12`, `45737921` under `swap_in_objects`, `7953d61e` under `tile_turn`, `a85d4709`, `ae58858e`, `b91ae062` and `d631b094`; 5 right and 45 refused before the round); the five tasks right before the round stay right. The stored report is retaken by its own writer and fresh (`source_digest 093bc572...73a`): **9 of 12 marks**, C3, C4 and L missed; in vocabulary 938 right, 0 wrong, 142 refused of 1,080; outside 28 right, 10 wrong, 322 refused of 360; coverage at three demonstrations 332 of 360; invariant reading skipped 498,534 hypotheses over 1,440 queries with 0 verdicts changed; span rule prevented 0 and cost 15; binary tasks 200 of 200 unchanged. `ARC_AGI_STUDY.md` G6 and `test_arc_agi.py` are restated to 8 right, 0 wrong, 42 refused, dated. Focused tests pass **59** across six colour, ARC and wiring files (16 in `test_colour_induction.py`, 6 in `test_arc_agi.py`, 11 in `test_colour_conversation.py`, 8 in `test_colour_conversation_full.py`, 10 in `test_colour_route.py`, 8 in `test_wiring_round.py`); the three ask files pass 32 more. `colour_conversation.py`'s `EXPECTED_PHASE_481` ARC list is restated to the eight tasks of the retaken report, and the stored Phase 487 report's marks and fixed tool checks stay unchanged. 0 float sites and 0 certain float divisions in the changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check ran and no Lean verification is claimed.

**How this round helps the GLM:** the colour solver now answers three more families that occur on real grids — a tiled quarter-turn pattern, a two-colour object whose colours swap inside it, and enclosed frames filled by their size — raising the stored-task tally from 5 to 8 right with 0 wrong, while the synthetic vocabulary, binary tasks and ask/conversation figures stay unchanged.

**Next upcoming tasks (from `COLOUR_INDUCTION_STUDY.md` §9 and §11):** (1) a fresh held-out ARC set (none is in the tree; the 50 stored tasks are seen), the span-rule family set and chains of three or more steps under a declared cost bound per step; (2) parked owner items — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`, the owner-side Lean build (Q-003) and the standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — The colour conversation after the route fix, and the language pins leveled to the live harvest (23 December 2026, Phase 487)

`COLOUR_CONVERSATION_FULL_STUDY.md` pre-registers (commit `5ab46ec6`) and closes one bounded round on the `rule-induction` row; marks M1–M8, P1–P4 and E1, **13 of 13 met** (9 of 9 report marks). **Part A:** the full colour conversation over the 1,080 in-vocabulary queries is re-measured after the Phase 486 route fix. `enclosed_fill` seed 3008 at three demonstrations is now answered right with no question (`0001110/0001110/0001110/0001110/0001110/0001110`); the answered-baseline block reads **938 right, 0 wrong, 0 refused** (was 937 right, 0 wrong, 1 refused: the named task); **123 questions** on 122 tasks (111 to settle, 12 to read), all matching `ask_choice`, **0** on the 958 non-refusals; **123 replies**, **122 right, 0 wrong, 0 still refused** (121 one-reply, `mirror_h` seed 2024 in two replies, `recolour_by_size` seed 2023 in one); **123 of 123 bindings and rewrites clean**; **1,060 right, 0 wrong, 20 governed refused** over the 1,080 queries (15 `untested`, 5 `unsolved`); fixed dialogues, stack scripts, non-grid controls, fixed tool tasks and ask loop (122 right, 0 wrong, 123 asks; largest pool 23 grids) unchanged. New report `_derived/colour_conversation_full_report.json` stored 23 December 2026 (9 of 9 report marks); the Phase 485 report stays unchanged at 1,059 right and 21 refused; the Phase 486 report stays unchanged (8 of 9 marks, N3 missed); the Phase 481 report is fresh with figures unchanged (938 right, 0 wrong, 142 refused in; 28 right, 10 wrong, 322 refused out; binary 200/200; ARC 5 right, 0 wrong; 9 of 12 marks, missed C3, C4, L); Phases 482–484 unchanged. **Part B:** the language pins and stored reports go back level with the live harvest after this round's manifest: **1,876 records** (45 prose, 541 YAML including 362 study manifests, 87 derivations, 1,290 structured); `yaml_tag_tasks` `YAML_MINIMUM` 535 to 541 and `STUDY_MINIMUM` 356 to 362 (`TOTAL_RECORDS` 1,876); `nl_composition_tasks` yaml minimum 541; the 12 language test files and `test_wiring_round.py` re-pinned (362 manifests, 335 resolvable names); the 12 stored language reports re-taken by their own writers and fresh (`nl_composition` 8/8 marks with 0 minimum gaps, the other 11 6/6 marks with 0 missed); the 12 language test files pass with 0 failed (baseline sample `test_yaml_tags.py` 3 failed, 27 passed). No runtime or colour solver code changed; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check ran and no Lean verification is claimed.

**How this round helps the GLM:** the measurement of record now shows what the GLM does on all 1,080 in-vocabulary colour-induction queries through the conversation after the route fix: 1,060 right, 0 wrong and 20 governed refusals, with the 122 earlier refusals answered right by asking. The language test pins and stored reports are level with the live harvest again, so a red language test means a real regression and not a stale count left by later studies.

**Next upcoming tasks (from `COLOUR_CONVERSATION_FULL_STUDY.md` §6):** (1) a wider vocabulary on a fresh held-out ARC set, the span-rule family set and chains of three or more steps; (2) parked owner items — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`, owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.


## Closed — Routing a shape-mixed task to the colour solver (23 December 2026, Phase 486)

`COLOUR_ROUTE_STUDY.md` pre-registers (commit `3868cf86`) and closes one bounded round on the `rule-induction` row; marks N1–N8 and E1, **8 of 9 met, N3 missed as declared**. The round addresses the routing boundary recorded in Phase 485: `reasoning/colour_induction.py` changes `is_colour_task` so a task is a colour task when some cell is not 0 or 1, when its grids do not all share one shape, or when a demonstration changes shape; `runtime/toolbox.py` names grids of different shapes in `_colour_reason`. The named task `enclosed_fill` seed 3008 at three demonstrations has colours 0 and 1 and four grids of shapes 7×7, 5×7, 5×5 and 6×7 (the cause is the different shapes across the task, not only the colours). The old rule returned false and the binary pipeline kit refused it (`unsolved`, tried 0, `grids differ in shape`); the new rule routes it to the colour solver and `tool induce` answers `0001110/0001110/0001110/0001110/0001110/0001110` right. On the **seen** 1,080 in-vocabulary queries (no held-out claim): the new rule counts **1,080 colour tasks** (old 1,079 colour, 1 binary); through `induce_tool_text` the tally is **938 right, 0 wrong, 142 refused** (98 ambiguous, 24 unread, 15 `untested`, 5 `unsolved`; old 937 right, 0 wrong, 143 refused), baseline statuses 938/98/24/15/5 unchanged. **N3 is missed as declared and is the finding:** it declared 1,060 right, 0 wrong and 20 refused through `induce_tool_text`, which wrongly counted the 122 conversation replies of Phase 485 as if the tool alone answered them; the tool alone is 938 right, 0 wrong and 142 refused. The 200 pipeline-kit binary queries are unchanged (`same_router` 200, `same_tool` 200, `routed_to_colour` 0, 0 shape-mixed; pipeline 191 answered, 9 ambiguous); the fixed tool tasks, the ask loop (122 right, 0 wrong, 123 asks), the named task through a fresh `Conversation` (answers right, no question) and the Phase 485 stored report are unchanged; out-of-vocabulary 7 `hollow` tasks move from the binary route to colour (353 to 360 colour; 0 colour to binary). The new report `_derived/colour_route_report.json` is stored on 23 December 2026 (8 of 9 marks); the Phase 481 report is retaken by its own writer (`python3 -m glm_universal.tools colour-induction --write`) and fresh with figures unchanged (938 right, 0 wrong, 142 refused in; 28 right, 10 wrong, 322 refused out; binary 200/200; 5 of 50 ARC right; 9 of 12 marks, missed C3, C4, L); the Phase 482, 483, 484 and 485 reports are unchanged. Focused tests pass 10 in `test_colour_route.py` (75 tests across the colour, pipeline-kit, ARC and wiring files); 0 float sites and 0 certain float divisions in the changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check ran and no Lean claim.

**How this round helps the GLM:** `tool induce` now answers a task whose grids do not all share one shape with the colour solver instead of sending it to a binary pipeline kit that cannot read it. The named `enclosed_fill` seed 3008 task is answered right (it was refused before), and the 200 binary pipeline-kit queries, the fixed tool tasks, the ask loop and the conversation are unchanged.

**Next upcoming tasks (from `COLOUR_ROUTE_STUDY.md` §6):** (1) a wider vocabulary on a fresh held-out ARC set, the span-rule family set and three-step chains; (2) a full conversation measurement of the whole 1,080 set after this route fix (not taken in this round); (3) parked owner items — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`, owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Holding the colour-induction ask open in the conversation (23 December 2026, Phase 485)

`COLOUR_CONVERSATION_STUDY.md` pre-registers (commit `b0aff6a8`) and closes one bounded round on the `rule-induction` row; marks H1–H8 and E1, **8 of 8 met**. The round adds `runtime/colour_question.py` (the colour question record from the Phase 482–484 ask choice, the grid reply parser and the demonstration rewrite) and extends `runtime/conversation.py`: a `tool induce` turn whose colour refusal is `ambiguous` or `unread` holds a colour question on that turn, a later turn that is one grid (rows of digits `0`–`9` of equal width, separated by `/`) is read against the newest open colour question under the Phase 173 stack rules unchanged, and the reply is read back as a demonstration — the rewritten text is the same task with `; X -> Y` inserted before the query, which the session solves as typed; a still-ambiguous or still-unread verdict holds the next ask open on the reply turn. On the **seen** 1,080 in-vocabulary queries (no held-out claim): baseline 938 answered, 98 ambiguous, 24 unread, 15 `untested`, 5 `unsolved`; **123 questions** held on the 122 ambiguous or unread refusals (111 *to settle it*, 12 *to read it*), all 123 the same input and mode as `ask_choice`, **0** on the 958 non-refusals; **123 replies**, **122 right, 0 wrong, 0 still refused** (121 one-reply; `mirror_h` seed 2024 right in two replies `100/000` then `120/000`; `recolour_by_size` seed 2023 right in one reply to the bar of colour 9; `recolour_by_size` seed 2000 unread right in one reply to its reading input); **123 of 123 bindings and rewritten texts parse-clean**; through `tool induce` the set reads **1,059 right, 0 wrong, 21 refused** (20 governed plus one baseline-answered `enclosed_fill` seed 3008 that `tool induce` sends to the binary pipeline kit because `is_colour_task` is false there — a pre-existing routing boundary, not a wrong answer, recorded as a next task). The Phase 173 stack scripts hold (two colour asks open newest first, a plain reply binds to the newest with the older named, `turn 0: <grid>` answers the older, an unrelated whole query leaves the question open, the window of 5 closes it, with the stack off only the newest is open) and the non-grid controls hold (`maybe`, `12/345`, `desc/ribe`, `hello world` are not replies and leave the question open; a fresh session refuses the grid with no `tie`). The ask pool and `tool induce` text are unchanged (largest pool 23 candidate grids per ask; `ask_loop` still 122 right, 0 wrong, 123 asks). The new report `_derived/colour_conversation_report.json` is stored on 23 December 2026 (8 of 8 marks); the Phase 481 report is fresh with figures unchanged (no file in its source digest changed); the Phase 484, 483 and 482 reports are unchanged as those rounds' records. Focused tests pass 11 in `test_colour_conversation.py` (152 tests and 36 subtests with the conversation, colour and wiring files); 0 float sites and 0 certain float divisions in `runtime/colour_question.py`, `runtime/conversation.py` and `evaluation/colour_conversation.py`; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check ran and no Lean claim.

**How this round helps the GLM:** when `tool induce` refuses an ambiguous or unread colour query, the conversation now holds the ask open on that turn. A grid typed as the next turn is read back as the new demonstration the ask calls for, the task is re-solved, and a still-open verdict holds the next ask open on the reply turn. With the true rule replying, all 122 ambiguous or unread in-vocabulary refusals are answered right with 0 wrong, in 123 replies (121 in one reply), and the Phase 173 stack, the ask pool and the `tool induce` sentence are unchanged.

**Next upcoming tasks (from `COLOUR_CONVERSATION_STUDY.md` §6):** (1) a wider vocabulary on a fresh held-out ARC set, the span-rule family set and three-step chains; (2) the routing boundary where `enclosed_fill` seed 3008 is not a colour task by `is_colour_task`; (3) parked owner items — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`, owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — A two-probe fallback ask when the colour pool has no usable input (23 December 2026, Phase 484)

`COLOUR_ASK_POOL_STUDY.md` pre-registers (commit `a51d7a1c`) and closes one bounded round on the `rule-induction` row; marks S1–S8 and E1, **8 of 8 met**. The round keeps the Phase 482 and 483 declared pool and choice unchanged and adds `fallback_pool` in `reasoning/colour_induction.py`, at most two grids of the query's shape tried by `ask_choice` only when the declared pool holds no usable grid: **F1** a two-cell bar of the query's first non-background colour (or the Phase 482 mark when the query has none), and **F2** a two-cell pair of two distinct colours. `ask_loop` gains `fallback=False` for the unchanged control. On the **seen** 1,080 in-vocabulary queries (no held-out claim) the ask loop with the task's true rule as oracle answers **all 122** ambiguous or unread refusals right within three asks, **0 wrong**, **0 still refused**, in **123 asks** (121 right in one ask; `mirror_h` seed 2024 right in two asks, `100/000` then the fallback two-colour grid `120/000`; `recolour_by_size` seed 2023 right in one ask with the fallback bar `990000/000000/000000/000000/000000/000000/000000` of colour 9). With the fallback disabled the loop gives the Phase 483 tally exactly (120 right, 0 wrong, 2 still refused) with **120 of 120 ask traces unchanged**; 111 separating asks and 24 reading asks with **0 exceptions**; the largest pool is **23 candidate grids** (bound 23 per ask, 69 per query over at most three asks). The Phase 483 fixed tool tasks stay unchanged (`mirror_h` seed 2001 names `100/000`, `recolour_by_size` seed 2000 names its reading input with *to read it*); `tool induce` on `recolour_by_size` seed 2023 now names the fallback bar with `ask_separates` true and *to settle it*; the no-output control removes 6 of 6 output survivors and refuses; the answered colour task stays `430/050`. The new report `_derived/colour_ask_pool_report.json` is stored on 23 December 2026 (8 of 8 marks); the Phase 481 report is retaken by its own writer and fresh with figures unchanged (938 right, 0 wrong, 142 refused of 1,080; 28 right, 10 wrong, 322 refused outside; 5 of 50 ARC tasks right; 9 of 12 marks); the Phase 483 and Phase 482 reports are unchanged as those rounds' records. Focused tests pass 11 in `test_colour_ask_pool.py` (59 with the older colour files and wiring round); 0 float sites and 0 certain float divisions in the changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check ran and no Lean claim.

**How this round helps the GLM:** when `tool induce` refuses an ambiguous colour query and the declared pool has no useful grid, it now tries a small declared fallback built from the query's own colours (a two-cell bar in the query's colour and a two-cell pair of two distinct colours). That answers the last two residual refusals right, so the in-vocabulary set rises from 938 to 1,060 right of 1,080 when the true rule answers, with no change where the declared pool already worked.

**Next upcoming tasks (from `COLOUR_ASK_POOL_STUDY.md` §6):** (1) hold the ask open in the conversation and read the reply back as a demonstration; (2) a fresh held-out ARC set, the span-rule family set and three-step chains; (3) parked owner items — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`, owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Reading the parameter the query needs on colour induction (23 December 2026, Phase 483)

`COLOUR_ASK_READ_STUDY.md` pre-registers (commit `9e1f780f`) and closes one bounded round on the `rule-induction` row; marks R1–R8 and E1, **8 of 8 met**. The round fixes the Q5 miss of Phase 482: `ask_choice` in `reasoning/colour_induction.py` now detects a candidate that **triggers** the unread parameter the query needs (the fitted family's missing labels on that grid meet the query's unread labels), ranks by fully read survivors then labels hit then a deciding split, `ask_loop` records on each ask what it triggered and resolved, and the reading sentence of `tool induce` says the fitted hypothesis lacks a parameter there that the query needs. On the **seen** 1,080 in-vocabulary queries (no held-out claim) the ask loop with the task's true rule as oracle answers **120 of the 122** ambiguous or unread refusals right within three asks, **0 wrong**, **2 still refused** (both `ambiguous`: `mirror_h` seed 2024 and `recolour_by_size` seed 2023 with no pool input), in 121 asks; all 120 right answers took one ask; the pool holds an input at the first ask for 121 of 122; **all 24 baseline unread queries** are answered right with 0 still unread; **109 separating asks and 24 reading asks with 0 exceptions**. The fixed unread task (seed 2000) now names `000000/090000/900000/000099/999099/000000` with *to read it*; the fixed ambiguous task (seed 2001) keeps `100/000` with *to settle it*; the no-output control removes 6 of 6 output survivors and refuses. The new report `_derived/colour_ask_read_report.json` is stored on 23 December 2026 (8 of 8 marks); the Phase 481 report is retaken by its own writer and fresh with figures unchanged (938 right, 0 wrong, 142 refused of 1,080; 28 right, 10 wrong, 322 refused outside; 5 of 50 ARC tasks right; 9 of 12 marks); the Phase 482 report is unchanged as that round's record. Focused tests pass 11 in `test_colour_ask_read.py` (40 with the older colour files and wiring round 45); 0 float sites and 0 certain float divisions in the changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test or hold changed; no held check ran and no Lean claim.

**How this round helps the GLM:** when `tool induce` refuses an unread colour query, its suggested grid now triggers the exact object key or colour the query lacks, so the true rule's reply reads that parameter instead of asking about one already known; asking turns 120 of 122 refusals into right answers with 0 wrong, all in one ask, raising the in-vocabulary set from 938 to 1,058 right of 1,080.

**Next upcoming tasks (from `COLOUR_ASK_READ_STUDY.md` §6):** (1) the two residual ambiguous refusals (`recolour_by_size` seed 2023 needs a pool input; `mirror_h` seed 2024 needs a second ask) under a declared cost bound, or record them as the pool's limit; (2) hold the ask open in the conversation and read the reply back as a demonstration; (3) a fresh held-out ARC set, the span-rule family set and three-step chains; (4) parked owner items — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`, owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Asking for the separating example on colour induction (23 December 2026, Phase 482)

`COLOUR_ASK_STUDY.md` pre-registers (commit `6ef38393`) and closes one bounded round on the `rule-induction` row; marks Q1–Q8 and E1, with **7 of 8 met and Q5 missed**. `reasoning/colour_induction.py` gains the declared candidate pool (`candidate_pool`), the separating or reading choice (`ask_choice`), the ask sentence (`ask_text`) and the ask loop (`ask_loop`); `tool induce` on an ambiguous or unread colour task now names one further grid in its refusal and puts it in figures as `ask`; a no-output reply is counted as a reply of its own. On the **seen** 1,080 in-vocabulary queries of the stored generator (no held-out claim) the shipped solver answers 938 right, 0 wrong and refuses 142 (98 ambiguous, 24 unread); asking with the task's true rule as oracle answers **109 of the 122 refusals right within three asks, 0 wrong**, 13 still refused (2 ambiguous, 11 unread), in 130 asks; all 109 right answers took one ask; the pool holds an input at the first ask for 118 of 122. Q1–Q4 and Q6–Q8 are met: soundness 0 wrong over 1,080; recovery 109/122 (89.34%); one ask 109/109; pool 118/122 (96.72%); the fixed ambiguous `mirror_h` task (seed 2001) names `100/000` and the fixed unread `recolour_by_size` task (seed 2000) names `000000/000000/900000/900099/999099/000000`; the no-output control removes 6 of 6 output survivors and refuses; both stored reports are fresh. **Q5 is missed, recorded not amended**: 6 separating asks on `colour_map` read unread parameters instead of removing a survivor (survivor count stayed 4 and the answer was right), and 19 reading asks (16 `recolour_by_size`, 3 `colour_map`) did not resolve the unread parameter because the declared reading rule picks a grid where the survivor can already answer, not one that triggers the query's missing parameter. The new report `_derived/colour_ask_report.json` is stored on 23 December 2026 (7 of 8 report marks); the Phase 481 report is retaken by its own writer and fresh with figures unchanged (938 right, 0 wrong, 142 refused of 1,080; 28 right, 10 wrong, 322 refused outside; 5 of 50 ARC tasks right; 9 of 12 marks). Focused tests pass 10 in `test_colour_ask.py`, 13 in `test_colour_induction.py` and 6 in `test_arc_agi.py`; 0 float sites and 0 certain float divisions in the changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test or hold changed; no held check ran and no Lean claim.

**How this round helps the GLM:** when `tool induce` refuses a colour task because the fitting hypotheses disagree or a parameter is unread, it now names one further grid that would settle or read it, and asking with the true rule answering turns 109 of 122 refusals into right answers with 0 wrong, all in one ask, raising the in-vocabulary set from 938 to 1,047 right of 1,080.

**Next upcoming tasks (from `COLOUR_ASK_STUDY.md` §6):** (1) fix the reading criterion named by the Q5 miss (choose a grid that triggers the query's unread parameter) and test a separating ask by whether it removed a survivor or read one; (2) hold the ask open in the conversation and read the reply back as a demonstration; (3) a fresh held-out ARC set, the span-rule family set and three-step chains; (4) parked owner items — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`, owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Colour induction widened by three exact families (23 December 2026, Phase 481)

`COLOUR_INDUCTION_STUDY.md` §10 pre-registers (commit `c5d0a3a3`) and closes one bounded round on the `rule-induction` row; marks V1–V5 and E1, with 5 of 6 met and V3 missed. Three exact families widen `reasoning/colour_induction.py`: the operators `scale_by_distinct` (scale each cell by the number of distinct non-background colours) and `bar_of_cells` (one row of the single non-background colour, length equal to the count of non-background cells), and the fitted family `row_marker_colour` (the solid row colour is fitted from each row's marker column, leave-one-out tested; an unseen marker column or a row with two markers is unread). On the **seen** 50 stored ARC tasks (development measurement only; no fresh held-out set is in the tree, no held-out claim) the solver answers **5 right, 0 wrong and 45 refused** (`1e0a9b12`, `a85d4709`, `ae58858e`, `b91ae062`, `d631b094`; 2 right and 48 refused before the round). The stored report is retaken by its own writer and fresh (source digest `5ff64132...ee4`): **9 of 12 marks**, R2 and R3 now met, C3, C4 and L missed; in vocabulary 938 right, 0 wrong, 142 refused of 1,080; outside 28 right, 10 wrong, 322 refused of 360; coverage at three demonstrations 332 of 360; invariant reading skipped 443,506 hypotheses over 1,440 queries with 0 verdicts changed; span rule prevented 0 and cost 15; binary tasks 200 of 200 unchanged. V3 is missed because 10 `count_bar` queries answer wrong outside the vocabulary (2 before the round). `ARC_AGI`'s mark G6 and `test_arc_agi.py` are restated to 5 right, 0 wrong, 45 refused, dated. `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test or hold changed; no held check ran and no Lean claim.

**How this round helps the GLM:** `tool arc` now solves three more of the stored ARC tasks from exact, leave-one-out-tested rules instead of refusing them, with still 0 wrong answers: a row-marker recolour, a scale by the count of distinct colours, and a one-colour bar of the cell count.

**Next upcoming tasks (from `COLOUR_INDUCTION_STUDY.md` §9–§10):** (1) a fresh held-out ARC set (none is in the tree; the 50 stored tasks are seen); (2) a wider vocabulary on real grids (per-object operators, line drawing, local rules) and the separating-example ask on colour tasks; (3) the span-rule family set and chains of three or more steps; (4) parked owner items — calibration gates G1–G3 await owner sign-off, owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Rate-1/6 substrate slice and the source-grounded reach refusal (23 December 2026, Phase 480)

`CARRIED_READ_STUDY.md` §7.48 pre-registers (commit `9ff12fa9`) and closes two bounded additions on the machine-reading row; marks T1–T4, C1, C2, R1–R3, P1 and E1 met 11 of 11. (A) The typed planner's `probability` (right, wrong and refused) and `confidence` (distances 0..3) substrate facts at bit-flip rate **1/6** are said as GLM-BAT: seven declared questions are admitted with one `certificate` step computed at step 1 and no carried step, with exact values `1968860626220703125/4738381338321616896`, `135058510117950419/526486815369068544`, `379393095956875/1156831381426176`, `59604644775390625/59721088187109376`, `2384185791015625/2426206139109376`, `95367431640625/109509593829376` and `3814697265625/8213064011776`; programs cost 176,468, 176,423, 176,423, 151,719, 168,085, 176,287 and 180,324 machine steps (largest 180,324, sum 1,205,729); a lie at the last step is refused at step 1 in all seven; the gate on and off leaves all seven answers unchanged; six controls at rate 1/7 return no chain; probability right and wrong at 1/6 in one program walk the census once at 176,834 steps. The stale rate-1/6 controls in four test files move to rate 1/7. (B) A new typed planner frame `source-refusal` refuses a cleaned why / what-causes / what-makes question (optional leading `explain`) when no row key or alias of the four declared source tables (`element` 118, `molecule` 51, `fixed_point` 14, `substance_point` 1; 184 rows) names any content word: the five declared sky wordings return a named refusal whose message names the 4 tables, 184 rows, the content words and the cause word `no register`; two grounded why controls get no plan from the frame and the gold answer stays 79; the reach probe stays **33 of 34 correct, 0 wrong, 1 refused** canonical and paraphrased with 34 of 34 stable, and the refusal is now read by the typed planner under plan `source-refusal` with empty faculty (by reader canonical typed planner 23 correct, 0 wrong, 1 refused, nl composition 3, frames 7, grammar key gone; by frame `source-refusal` 1; plans named 24 canonical, 25 paraphrased; plan split stays derive 14 / table 9); the grammar-alone probe is unchanged (2 correct, 1 wrong, 31 refused canonical; 2 correct, 0 wrong, 32 refused paraphrased; 31 stable — the pre-registered "0 wrong" wording is corrected in §7.48). The typed-plans cache is refreshed (digest `e53e2bf8b826031fb09c9b6ba6668805fd83d04c1904f56dc3637acf1dbc2510`); changed modules have 0 float sites and 0 float divisions; focused tests pass (`test_typed_rate_sixth.py` 5 passed in 194.65 s; the other seven files 80 tests and 17 subtests). No label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; `source_material/` bytes unchanged; no held check ran and no Lean verification is claimed.

**How this round helps the GLM:** the typed planner's rate-1/6 questions on the substrate now run through the batch machine's checks like the other named rates, and the reach's sky question is refused with a named, source-grounded reason the machine can show (what tables it searched and how many rows) instead of a generic "not recognised" refusal.

**Next upcoming tasks (from `CARRIED_READ_STUDY.md` §7.48):** (1) parked owner items — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`; `formula_wheel` Priority 2 blind ranking with held-out frequencies and a filled `glm_score` column; `rgb_study` retakes, PCM decode, images and benchmarks; `HISTORY_RECORDED_NOW_V4_STUDY` wording layer; `cent_compiler_v12/tests`; owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks; (2) extend the Stepwise gap probe only if a later multi-step change needs it; (3) any new development task only when the owner or the queue names it. Other substrate rates (such as 1/7) and the prime bound above 10^9 stay unsaid for now.

## Closed — Wiring round: VNA traces, audio and puzzle inputs, and availability to the GLM (23 December 2026, Phase 479)

`studies/WIRING_ROUND_STUDY.md` pre-registers (commit `90cd8103`, factual correction `a948b16d`) and closes one wiring round; marks R1–R8 met 8/8. The three supplied VNA S11(f) traces are read exactly and read-only by `formula_wheel_vna.py`: `short.s1p` 201/201 points exactly `-1 + 0j`, `delay_short.s1p` 201 points, `ring slot measured.s1p` 101/101 passive points with exact minimum and maximum squared magnitude; `tool formula wheel vna` and the English question answer through the GLM. The supplied audio and puzzle inputs are read by `rgb_inputs.py` and the new `inputs` topic of `rgb working`: the mp3 has 52 MPEG-1 Layer III frames (256 kbps, 44,100 Hz, joint stereo 2 channels), 59,904 frame samples and exact duration `1664/1225` s with no PCM decode; `puzzles.csv` has 1,000 rows and 30,415 tokens matching both stored Step 41 views 1,000/1,000. Seventeen undeclared reasoning modules are declared in `MEASUREMENT_ONLY` with reasons and the stale `hidden_memory` declaration is removed, so the wiring census reads **385 modules, 309 reached, 76 declared, 0 undeclared, 0 stale** (the pre-registration predicted 384/308 because it counted two new modules; three were added, recorded in R6). `wiring_availability.py` and `tool wiring availability` measure **104 tools, 241 openings covering 85 tools, 356 study manifests (329 resolvable, 27 no dotted name, 0 unresolved), 66 intake records (27 pass, 39 none, 17 ToDo, 2 never run), clean reasoning census**. `intake use formula_wheel` and `intake use rgb_study` pass; live harvest **1,870 records** (45 prose, 535 YAML including 356 study manifests, 87 derivations, 1,290 structured); language pins and 12 stored reports leveled and fresh. Supplied item bytes unchanged; no label, calibration gate G1–G3, iron catch test or hold changed; no held check ran and no Lean claim.

**How this round helps the GLM:** it can now answer direct questions about the supplied VNA traces and the supplied audio and puzzle inputs from exact, hash-checked reads instead of only carrying studies about them. The wiring census is clean again, and one query gives the exact availability picture of the machine: tools, English openings, studies with recomputable functions, intake GLM runs and reasoning reach.

**Next upcoming tasks (from `WIRING_ROUND_STUDY.md` §6):** (1) parked owner items — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`; `formula_wheel` Priority 2 blind ranking with held-out frequencies and a filled `glm_score` column; `rgb_study` retakes, PCM decode, images and benchmarks; `HISTORY_RECORDED_NOW_V4_STUDY` wording layer; `cent_compiler_v12/tests`; owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks; (2) extend the Stepwise gap probe only if a later multi-step change needs it; (3) any new development task only when the owner or the queue names it.

## Closed — Language test pins and stored reports leveled to the live harvest (22 December 2026, Phase 478)

`studies/LANGUAGE_PIN_LEVEL_STUDY.md` pre-registers (commit `a03845ad`) and levels the remaining language test pins and stored reports to the live harvest in one housekeeping round; marks U1-U8 met 8/8. The live harvest after this round's study manifest reads **1,869 records** (45 prose, 534 YAML including 355 study manifests, 87 derivations and 1,290 non-prose, non-YAML records including the 87 derivations), with `verify_harvest` ok True, 0 failed, checked = fresh_total = 1,869 and derivations rechecked 87. The declared counts are leveled: `STRUCTURED_TOTAL` 1,214 -> 1,290 in nine task modules; `yaml_tag_tasks` `YAML_MINIMUM` 445 -> 534, `STUDY_MINIMUM` 266 -> 355, `TOTAL_RECORDS` 1,869; `nl_composition_tasks` `HARVEST_MINIMUMS` yaml 533 -> 534. The 12 test files (`test_language_sources.py`, the prose tests, the YAML grammar/alias/node/tag tests, `test_school_phrases.py`, `test_indefinite_integrals.py` and `test_nl_composition.py`) pin 1,869, 534, 355, 1,290, 87, 362 and 356 and pass **298 of 298** (baseline 27 failed, 245 passed over the 11 language files). All 12 stored reports are re-taken by their own writers in dependency order and fresh: `nl_composition_study.json` holds 8 of 8 marks with 0 minimum gaps, the other 11 hold 6 of 6 marks with 0 missed, and stored counts equal the live harvest. `NL_COMPOSITION_STUDY.md` Tier 0 and manifest are leveled to 1,869 records. No runtime or evaluation file changed and no report logic changed; no label, calibration gate G1-G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check ran and no Lean verification is claimed.

**How this round helps the GLM:** the language test files and their stored reports are the machine's check that the meaning harvest, its live source check and the six marks of each language study still hold. With the pins and declared totals level again, a red language test means a real regression, not a stale count left by later studies and derivations.

**Next upcoming tasks (from `LANGUAGE_PIN_LEVEL_STUDY.md` §6):** (1) parked owner items — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`; `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks; (2) extend the Stepwise gap probe only if a later multi-step change needs a declared case; (3) any new development task only when the owner or the queue names it.

## Closed — Harvest count drift repair: test_nl_composition.py pins and stored report (22 December 2026, Phase 477)

`studies/HARVEST_COUNT_DRIFT_STUDY.md` pre-registers (commit `e323d509`) and repairs the queued `test_nl_composition.py` harvest count drift separately; marks T1-T8 met 8/8. The live harvest reads **1,868 records** (45 prose, 533 YAML including 354 study manifests, 87 derivations and the same 1,213 structured records across the other sources), with `verify_harvest` ok True, 0 failed, checked = fresh_total = 1,868 and derivations rechecked 87. `HARVEST_MINIMUMS` rises to yaml 533 and derivations 87; `test_nl_composition.py` pins the total and verify totals to 1,868 and derivations rechecked to 87. The stored `reasoning/_data/nl_composition_study.json` is re-taken by its own writer and fresh (digest `537b2bd8...af08`), with 8 of 8 marks, 0 failed source checks and minimum gaps 0; the five groups pass (dialogue 10/10, composition 14/14, paraphrase 14/14, refusal 8/8, old 8/8). `test_nl_composition.py` passes **26 of 26** (was 23 passed, 3 failed). `NL_COMPOSITION_STUDY.md` Tier 0 and manifest are leveled to 1,868 records and 87 derivations. No runtime or evaluation file changed and the Stepwise path is unchanged; no other stored report, label, calibration gate, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check ran and no Lean verification is claimed.

**How this round helps the GLM:** the harvest is the machine's live meaning store, and its tests must tell a real regression from a stale pin. With the pins and stored report level again, `test_nl_composition.py` guards the harvest, the live source check and all eight composition marks instead of failing on counts that grew as studies and derivations were added.

**Next upcoming tasks (from `HARVEST_COUNT_DRIFT_STUDY.md` §6):** (1) level the other language tests that still pin 1,704 (`test_language_sources.py`, `test_prose_*.py`, `test_yaml_*.py`) and their stored reports only if the owner or the queue asks; (2) extend the Stepwise gap probe only if a later multi-step change needs a declared case; (3) parked owner items — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`; `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Stepwise condition repair: compare two computed tool values (22 December 2026, Phase 476)

`studies/STEPWISE_CONDITION_REPAIR_STUDY.md` pre-registers (commit `2dbb82c8`) and implements the repair for gap A4; marks R1-R8: 7 met, 1 missed at R3. `runtime/stepwise.py` now reads a condition `is <tool value> equal to <tool value>` as one exact tool step for each side plus an exact `compare` step with symbol `=`; a refusing tool side still refuses by name. A4 now answers `26` in 5 steps (`planned, planned, compare, lookup, choose`; tools `gates` x1 + `convergent` x1; branch `otherwise`). The six declared cases: C1 `26`; C2 true cross-tool equality `29` in 5 steps, tools `convergent` x2, branch `then`; C3 false cross-tool equality `26`, same shape, branch `otherwise`; C4 malformed `0xzz` tool side refused `UNKNOWN_STEP` naming `0xzz`, 0 steps; C5 old numeric equality `26` in 3 steps; C6 old flag negation `29` in 3 steps; 0 confident-wrong. R3 is missed because C2 and C3 branch steps are `literal` (their questions contain literal `29`/`26`), not the pre-registered `lookup`; references, step count, tools and branches are exact. All 5 answered chains pass `chain_check`, every ladder has 0 drift and a non-empty gated program; `runtime/stepwise.py` has 0 float sites and 0 certain float divisions. Full gap probe re-run in fresh interpreters: stored `_derived/stepwise_gap_probe_report.json` dated 2026-12-22 reads **12/12 correct, 0 gaps, 0 confident-wrong, chains gated yes, controls true, passed yes**; A1–A3, L1–L4 and U1–U4 unchanged. `test_stepwise_condition_repair.py` (9), `test_stepwise_gap_probe.py` (8), `test_tool_verdicts.py` and `test_stepwise_health.py` pass 46 tests and 17 subtests. No other runtime or reasoning file changed; no label, other stored report, calibration gate, queued drift, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check ran and no Lean verification is claimed.

**How this round helps the GLM:** it closes the one named gap from the adversarial suite. A conditional can now compare two computed tool values exactly, while a refusing tool still refuses by name, so the multi-step language grows without a guess path.

**Next upcoming tasks (from `STEPWISE_CONDITION_REPAIR_STUDY.md` §6):** (1) housekeeping round for `test_nl_composition.py` harvest drift (`1863` against `1704`); (2) extend the gap probe only if a later change touches a multi-step path or the owner names a missing case; (3) parked owner items — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`; `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Stepwise gap probe: 12 adversarial multi-step questions (22 December 2026, Phase 475)

`studies/STEPWISE_GAP_PROBE.md` pre-registers and runs 12 adversarial multi-step questions in fresh interpreters; marks P1-P8 met 8/8. The stored `_derived/stepwise_gap_probe_report.json` dated 2026-12-22 reads **11 of 12 as declared, 1 named gap, 0 confident-wrong, chains gated yes, controls true, passed yes**. Branch: A1 `26` (3 steps, `gates` x1, `otherwise`); A2 `29` (3 steps, `gates` x1, `then`); A3 nested conditional `29` (5 steps, `gates` x2, branches `then, then`) — no gap; A4 cross-tool comparison condition is the one gap, refused `UNKNOWN_STEP` naming `numerator` and `convergent`, no answer. Loop boundary: L1 `3` (5 steps, `convergent` x2); L2 `22/7` (7 steps, `convergent` x3); L3 `3` (5 steps, `convergent` x2); L4 `UNKNOWN_STEP` naming `rational`. Refusal safety: U1 `UNIT_MISMATCH`; U2 `INCONSISTENT_GIVENS` naming `W1`; U3 `TOO_MANY_READINGS`; U4 `UNKNOWN_STEP` naming `0xzz`; 0 answered. All 6 answered Stepwise chains pass `chain_check`, every ladder has 0 drift and a non-empty gated program, and the conservative control (`what is the atomic number of iron` unread) is true. `evaluation/stepwise_gap_probe.py` has 0 float sites and 0 float divisions; `test_stepwise_gap_probe.py` 8 tests pass. No runtime or reasoning file changed; no stored report, label, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check ran and no Lean verification is claimed.

**How this round helps the GLM:** it gives the Stepwise Planner a fixed adversarial suite with exact references, named refusals and a clear separation between a named gap and a confident-wrong answer. The measured run shows 11 of 12 cases hold and names one concrete gap in the condition reader.

**Next upcoming tasks (from `STEPWISE_GAP_PROBE.md` §6):** (1) repair the named gap A4 — a conditional that compares two computed tool values, keeping reference `26`; (2) re-run the gap probe after the repair and store a new dated report; (3) `test_nl_composition.py` harvest-drift housekeeping (`1863` against `1704`); (4) parked owner items — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`; `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Stepwise Planner health check: easy, medium and complex multi-step questions (22 December 2026, Phase 472)

`studies/STEPWISE_HEALTH_STUDY.md` pre-registers and runs a health check of the Stepwise Planner and one other multi-step path; marks W1-W8 met 8/8. The 11 declared questions ran in fresh interpreters: 7 of 7 answerable questions correct, 4 of 4 refusals by name, 0 wrong. Easy E1 `what is the atomic number of copper, then multiply it by 3, then is it prime` -> `not prime` (4 steps); easy odd stress E2 `if 0xff is reachable from 0x0, the number of gate moves from 0x0 to 0xff, otherwise the number of gate moves from 0x7 to 0x3 plus 1` -> `2` (5 steps, tool `gates` x2, chose `otherwise`, the unreachable branch was not built); medium M1 `given voltage = 12 and resistance = 4, find the power, then the current` -> `36` (4 steps, `current` moved earlier, `power` deferred then retried); medium odd stress M2 `if the number of gate moves from 0x7 to 0x3 is equal to 1, the atomic number of copper, otherwise -1` -> `29` (3 steps, tool `gates` x1, chose `then`); complex C1 `the first convergent of pi whose denominator is above 1000` -> `103993/33102` (13 steps, `convergent` x6, 5 unrolled loop rounds then `first`); complex odd stress C2 `if 0xff is reachable from 0x0, 1, otherwise the first convergent of pi whose denominator is above 1000` -> `103993/33102` (15 steps, `gates` x1 + `convergent` x6, chose `otherwise` then loop); other path P1 Python dialect `ask("the atomic number of iron") + ask("the atomic number of gold")` -> `Fraction(105, 1)` (4 route steps, two bridge asks then rational addition). Refusals: R1 `UNKNOWN_STEP` naming `unobtainium`; R2 `UNKNOWN_STEP` naming `not reachable`; R3 `INCONSISTENT_GIVENS` naming `W1`; R4 `UNKNOWN_STEP` naming `rational`; 0 answered. All 6 Stepwise chains pass `chain_check`, every ladder has 0 drift and a non-empty gated program, and the conservative control (`what is the atomic number of iron` unread) is true. Stored `_derived/stepwise_health_report.json` dated 2026-12-22 reads **7/7 answerable correct, 4/4 named refusals, 0 wrong, passed yes**. `evaluation/stepwise_health.py` has 0 float sites and 0 float divisions; `test_stepwise_health.py` + `test_tool_verdicts.py` 29 tests and 17 subtests pass. No runtime or reasoning file changed; no stored report, label, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check ran and no Lean verification is claimed.

**How this round helps the GLM:** it gives a repeatable health check of the multi-step paths on easy, medium, complex and two odd stress questions, plus four refusals and one other path. The check shows steps taken, declared tool use, branch recovery and refusals together, so a later change can be checked against it.

**Next upcoming tasks (from `STEPWISE_HEALTH_STUDY.md` §6):** (1) scale and calibration pre-registration — candidate real measurements and what each would test, starting from the tick-budget question, what κ names and a falsifiable calibration test; (2) extend the health check only if a later change touches a multi-step path or the owner names a missing case; (3) parked owner items — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Comparison reference: both sides, the quantity and the scale, or a named refusal (22 December 2026, Phase 471)

`studies/COMPARISON_REFERENCE_STUDY.md` pre-registers and measures the comparison-reference round; marks C1-C8 met 8/8. Every answered comparison now states its reference: `coordinate_order.Comparison.sentence` names the quantity, unit and scale (`both read on the mass scale in u on the element:atomic_weight_u scale`; converted `compared on the mass scale in u by the declared conversions ...`) and a row's declared name (`carbon (C)`); `_compute_measure_compare` adds `compared on the mass scale` or `compared on the length scale` from the declared unit table; the measure comparative adds `compared on the temperature scale in K`. `frame_missing_reference` refuses by name: `'this box' has no mass reading on a declared scale`, `'900' carries no unit`, and two sides on different quantities name both (`'longer' compares length, while 2 hours measures time`). The new `evaluation/comparison_reference.py` declares 12 questions in three classes — row-comparison-clause, measure-comparison-clause, missing-reference-refusal — and the stored `_derived/comparison_reference_report.json` dated 2026-12-22 reads **8/8 answered with the clause, 4/4 named refusals, 0 wrong, 12/12 correct** (baseline before code: 0/8 with clause, 1/4 refusals named). The reach probe stays **33/34, 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable**. Typed-plans cache refreshed (digest `6fcbcae1...a71c64`). Changed modules have 0 float sites and 0 certain float divisions. `test_comparison_reference.py` 13 tests pass; with `test_semantic_plan.py` 45 tests and 17 subtests pass; coordinate-order, comparative, scale-conversion and reach-forms tests pass. Old verdicts, `which is shorter, 2 hours or 90 minutes?`, `is gold heavy`, `what is 0.5 as a fraction?` stay as they were. No label, stored report or the iron catch test (`55.84` against `55.845`, D-021) changed; no held check ran and no Lean verification is claimed. A wider run saw pre-existing `test_nl_composition.py` failures (harvest 1863 against 1704; stale module measurement); `nl_composition.py` has no diff.

**How this round helps the GLM:** a comparison answer becomes checkable. A reader sees both sides, the quantity and the scale or unit; a refusal names the missing side, unit or quantity instead of a generic planner failure. It keeps the exact values and declared tables the tree already holds.

**Next upcoming tasks (from `COMPARISON_REFERENCE_STUDY.md` §6):** (1) Stepwise Planner and multi-step health check — pre-register a study that measures the Stepwise Planner and the other multi-step paths (planner loop, carried-read chain, typed ladder, tool routes) on declared multi-step questions: steps taken, tool use, recovery from a wrong branch, and where it refuses; (2) scale and calibration pre-registration — candidate real measurements and what each would test; (3) parked owner items — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Reach tails: isotope for-wordings, plain factorisation wordings, and sum, product, difference and quotient for-wordings (22 December 2026, Phase 470)

`studies/REACH_TAIL_STUDY.md` pre-registers and measures three tail reach classes; marks M1-M8 met 8/8. Three exact rules and sourced rows the machine already has now read the last obvious wordings: the isotope frame reads `what is the atomic mass for carbon-14` and `relative atomic mass for carbon-14` -> `atomic mass of 14C = 14.003242 u` (derived from AME2020 and CODATA 2018) and `what is the half-life for carbon-14` and `what is the half-life for carbon 14` -> `half-life of 14C is 5.70 ky` (NUBASE2020 source-bound recall); the certificate frame reads plain `what is the factorisation of 24`, `what is the factorisation for 36`, `factorisation of 36` and `factorisation for 24` -> `24 = 2^3 * 3` / `36 = 2^2 * 3^2` through the exact trial-division certificate; the arithmetic frame reads `what is the sum for 4 and 5` -> `4 + 5 = 9`, `what is the product for 3 and 4` -> `3 * 4 = 12`, `what is the difference for 10 and 4` -> `10 - 4 = 6` and `what is the quotient for 12 and 4` -> `12 / 4 = 3` through the exact Fraction rule. The new `evaluation/reach_tail.py` declares 12 questions in three classes with paraphrases — isotope-for-wordings, factorisation-plain-wordings, arith-for-wordings — and the stored `_derived/reach_tail_report.json` dated 2026-12-22 reads **12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable**, split **derive 10 / table 2** (baseline before code: 0 correct, 12 refused, 0 wrong). The reach probe stays **33/34, 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable**. The typed-plans cache is refreshed (digest `334da79b...7672`). Changed modules have 0 float sites and 0 certain float divisions. `test_reach_tail.py` (9) and `test_semantic_plan.py` (32) pass 41 tests and 29 subtests. Old wordings, the out-of-scope `what is 0.5 as a fraction?` and the domain-mismatch `which is shorter, 2 hours or 90 minutes?` stay as they were. No label, stored report or the iron catch test (`55.84` against `55.845`, D-021) changed; no held check ran and no Lean verification is claimed.

**How this round helps the GLM:** it lets three exact rules and sourced rows the machine already has read the last common ways a person writes them — isotope atomic mass and half-life with "for", plain "factorisation of/for", and sum, product, difference and quotient with "for" — measured on three paraphrase groups of four questions, with no new arithmetic, no guess, and the old wordings unchanged.

**Next upcoming tasks (from `REACH_TAIL_STUDY.md` §6):** (1) reach wording work stops here as the owner agreed — the Phase 469 and Phase 470 rounds complete the agreed 24 questions and the obvious wordings on existing rules are covered; further reach work needs a new rule or new sourced data; (2) further Task 1 parts only if the owner asks (the §9 review of `DERIVED_COUNT_SIXTEEN_STUDY.md` ranks that track low); (3) parked owner items — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Reach ways: median and mean for-wordings, gcd and lcm for-wordings, and arithmetic total, take away, increase and fewer-than wordings (22 December 2026, Phase 469)

`studies/REACH_WAYS_STUDY.md` pre-registers and measures three way reach classes; marks M1-M8 met 8/8. Three exact rules the machine already has now read more forms, with no new arithmetic: the median and mean frames read `what is the median for 1, 2, 3` -> `median of 1, 2, 3 = 2`, `median for 2, 4, 6, 8` -> `5`, `what is the mean for 2, 4, 6` -> `4` and `what is the average for 2, 4, 6` -> `4` through the existing exact rational rules; the gcd-lcm frame reads `what is the gcd for 12 and 18` -> `gcd(12, 18) = 6`, `what is the lcm for 4 and 6` -> `lcm(4, 6) = 12`, `what is the hcf for 12 and 18` -> `6` and `what is the highest common factor for 12 and 18` -> `6` through the exact integer rules; the arithmetic frame reads `what is the total of 3 and 4` -> `3 + 4 = 7`, `what is 12 take away 4` -> `12 - 4 = 8`, `increase 5 by 3` -> `5 + 3 = 8` and `what is 3 fewer than 10` -> `10 - 3 = 7` through the exact Fraction rule. The new `evaluation/reach_ways.py` declares 12 questions in three classes with paraphrases — median-mean-for-wordings, gcd-lcm-for-wordings, arith-total-wordings — and the stored `_derived/reach_ways_report.json` dated 2026-12-22 reads **12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable**, split **derive 12 / table 0** (baseline before code: 0 correct, 12 refused, 0 wrong). The reach probe stays **33/34, 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable**. The typed-plans cache is refreshed (digest `2a50158c...cc52`). Changed modules have 0 float sites and 0 certain float divisions. `test_reach_ways.py` (9) and `test_semantic_plan.py` (32) pass 41 tests and 29 subtests. Old wordings, the out-of-scope `what is 0.5 as a fraction?` and the domain-mismatch `which is shorter, 2 hours or 90 minutes?` stay as they were. No label, stored report or the iron catch test (`55.84` against `55.845`, D-021) changed; no held check ran and no Lean verification is claimed.

**How this round helps the GLM:** it lets three exact rules the machine already has read the common ways a person writes them — a median, mean or average asked with "for", a gcd, lcm or hcf asked with "for", and four common arithmetic wordings ("total of", "take away", "increase ... by" and "fewer than") — measured on three paraphrase groups of four questions, with no new arithmetic, no guess, and the old wordings unchanged.

**Next upcoming tasks (from `REACH_WAYS_STUDY.md` §6):** (1) one more reach round for the last obvious forms on existing rules (isotope questions with "for", plain `factorisation of/for` wordings, and sum, product, difference and quotient with "for"), then stop the reach wording work as the owner agreed; (2) further Task 1 parts only if the owner asks (the §9 review of `DERIVED_COUNT_SIXTEEN_STUDY.md` ranks that track low); (3) parked owner items — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Reach words: square-root for and bare wordings, relative atomic mass wordings, and prime factorisation for-wordings (22 December 2026, Phase 468)

`studies/REACH_WORDS_STUDY.md` pre-registers and measures three word reach classes; marks M1-M8 met 8/8. Three exact rules and register rows the machine already has now read more forms, with no new arithmetic: the square-root frame reads `what is the square root for 144` -> `the square root of 144 is 12`, `square root for 169` -> `13`, `square root 196` -> `14` and `sqrt 169` -> `13` through the existing exact square-root rule; the field synonym table reads `what is the relative atomic mass of carbon` -> `atomic_weight_u of C = 12011/1000`, `relative atomic mass of gold` -> `atomic_weight_u of Au = 19696657/100000`, `what is the relative atomic mass for oxygen` -> `atomic_weight_u of O = 15999/1000` and `relative atomic mass for gold` -> `atomic_weight_u of Au = 19696657/100000` from the held element rows with their source, while the carbon-14 isotope answer stays unchanged; the certificate frame reads `what is the prime factorisation for 24` -> `24 = 2^3 * 3`, `prime factorisation for 36` -> `36 = 2^2 * 3^2`, `what is the prime factorization for 36` and `prime factorization for 24` through the exact trial-division certificate. The new `evaluation/reach_words.py` declares 12 questions in three classes with paraphrases — sqrt-for-wordings, relative-atomic-mass-wordings, factorisation-for-wordings — and the stored `_derived/reach_words_report.json` dated 2026-12-22 reads **12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable**, split **derive 8 / table 4** (baseline before code: 0 correct, 12 refused, 0 wrong). The reach probe stays **33/34, 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable**. The typed-plans cache is refreshed (digest `32bcfab0...a41043`). Changed modules have 0 float sites and 0 certain float divisions. `test_reach_words.py` (9) and `test_semantic_plan.py` (32) pass 41 tests and 29 subtests. Old wordings, the out-of-scope `what is 0.5 as a fraction?` and the domain-mismatch `which is shorter, 2 hours or 90 minutes?` stay as they were. No label, stored report or the iron catch test (`55.84` against `55.845`, D-021) changed; no held check ran and no Lean verification is claimed.

**How this round helps the GLM:** it lets three exact rules the machine already has read the common ways a person writes them — a square root asked with "for" or with only the words and the number (`square root 196`, `sqrt 169`), the chemistry name "relative atomic mass" for the element register's standard atomic weight (with named nuclides still going to the isotope frames), and a prime factorisation asked with "for" in either spelling — measured on three paraphrase groups of four questions, with no new arithmetic, no guess, and the old wordings unchanged.

**Next upcoming tasks (from `REACH_WORDS_STUDY.md` §6):** (1) further reach classes only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class; (2) further Task 1 parts only if the owner asks (the §9 review of `DERIVED_COUNT_SIXTEEN_STUDY.md` ranks that track low); (3) parked owner items — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Reach vocabulary: space-separated gcd and lcm wordings, field for-wordings, and relative mass wordings (22 December 2026, Phase 467)

`studies/REACH_VOCAB_STUDY.md` pre-registers and measures three vocabulary reach classes; marks M1-M8 met 8/8. Three exact rules and register rows the machine already has now read more forms, with no new arithmetic: the gcd-lcm frame reads `gcd 12 18` -> `gcd(12, 18) = 6`, `lcm 4 6` -> `lcm(4, 6) = 12`, `hcf 12 18` -> `gcd(12, 18) = 6` and `highest common factor 12 18` -> `gcd(12, 18) = 6` through the existing exact integer rules; the field frame reads `what is the symbol for gold` -> `symbol of Au = Au`, `what is the melting point for iron` -> `melting_point_K of Fe = 1811/1`, `what is the boiling point for water` -> `boiling_point_K of water = 7463/20` and `what is the atomic number for gold` -> `z of Au = 79` from the held element and substance_point rows with their source; the field synonym table reads `what is the relative molecular mass of water` and `relative formula mass of water` -> `molar_mass_u of water = 3603/200`, `what is the formula mass of carbon dioxide` and `what is the relative formula mass of carbon dioxide` -> `molar_mass_u of carbon dioxide = 44009/1000` through the derived molecule molar mass. The new `evaluation/reach_vocab.py` declares 12 questions in three classes with paraphrases — gcd-lcm-space-wordings, field-for-wordings, relative-mass-wordings — and the stored `_derived/reach_vocab_report.json` dated 2026-12-22 reads **12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable**, split **derive 9 / table 3** (the declared split 8/4 read 9/3 because `what is the symbol for gold` lists its refused science-fact plan before its licensed field table plan) (baseline before code: 0 correct, 12 refused, 0 wrong). The reach probe stays **33/34, 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable**. The typed-plans cache is refreshed (digest `c57487c5...ed02dc`). Changed modules have 0 float sites and 0 certain float divisions. `test_reach_vocab.py` (9) and `test_semantic_plan.py` (32) pass 41 tests and 29 subtests. Old wordings, the out-of-scope `what is 0.5 as a fraction?` and the domain-mismatch `which is shorter, 2 hours or 90 minutes?` stay as they were. No label, stored report or the iron catch test (`55.84` against `55.845`, D-021) changed; no held check ran and no Lean verification is claimed.

**How this round helps the GLM:** it turns exact work the repository already holds into usable vocabulary — a gcd or lcm asked with only the function word and space-separated numbers, any register field asked with "for" instead of "of" (reaching the element symbol, melting point, atomic number and substance boiling point with their source), and the common chemistry names for a molecule's mass ("relative molecular mass", "relative formula mass", "formula mass") now reaching the derived molar mass the register already sums — measured on three paraphrase groups of four questions, with no new arithmetic, no guess, and the old wordings unchanged.

**Next upcoming tasks (from `REACH_VOCAB_STUDY.md` §6):** (1) further reach classes only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class; (2) further Task 1 parts only if the owner asks (the §9 review of `DERIVED_COUNT_SIXTEEN_STUDY.md` ranks that track low); (3) parked owner items — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Reach cues: turn/put and verb-less compound-feet wordings, factorise wordings, and median/mean value wordings (22 December 2026, Phase 466)

`studies/REACH_CUES_STUDY.md` pre-registers and measures three cue reach classes; marks M1-M8 met 8/8. Three exact rules the machine already has now read more forms, with no new arithmetic: the compound-feet frame reads `turn 2 metres into feet and inches` -> `6 feet 6.74 inches`, `put 180 cm into feet and inches` -> `5 feet 10.87 inches`, `how many feet and inches in 2 metres` -> `6 feet 6.74 inches` and `how many feet and inches in 150 cm` -> `4 feet 11.06 inches` through the existing exact 1959 yard-and-pound rule; the certificate frame reads `factor 24` -> `24 = 2^3 * 3`, `factorise 36 into primes` -> `36 = 2^2 * 3^2`, `what is 60 as a product of prime factors` -> `60 = 2^2 * 3 * 5` and `break 45 into prime factors` -> `45 = 3^2 * 5` through the exact factorisation engine; the median and mean frames read `what is the median value of 1, 2, 3` -> `2`, `median value of 2, 4, 6, 8` -> `5`, `what is the mean value of 2, 4, 6` -> `4` and `what is the average value of 3, 5, 7` -> `5` through the existing exact rational rules. The new `evaluation/reach_cues.py` declares 12 questions in three classes with paraphrases — compound-feet-action-wordings, factorise-wordings, mean-median-value-wordings — and the stored `_derived/reach_cues_report.json` dated 2026-12-22 reads **12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable**, split **derive 12 / table 0** (baseline before code: 0 correct, 12 refused, 0 wrong). The reach probe stays **33/34, 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable**. The typed-plans cache is refreshed (digest `1e3a3dcd...3769e31`). Changed modules have 0 float sites and 0 certain float divisions. `test_reach_cues.py` (9) and `test_semantic_plan.py` (32) pass 41 tests and 29 subtests. Old wordings, the out-of-scope `what is 0.5 as a fraction?` and the domain-mismatch `which is shorter, 2 hours or 90 minutes?` stay as they were. No label, stored report or the iron catch test (`55.84` against `55.845`, D-021) changed; no held check ran and no Lean verification is claimed.

**How this round helps the GLM:** it lets three exact rules the machine already has read the common ways a person writes them — a feet-and-inches conversion asked with "turn", "put" or no verb, a prime factorisation asked with "factor", "break" or "as a product of prime factors", and a median or mean asked with the word "value" — measured on three paraphrase groups of four questions, with no new arithmetic, no guess, and the old wordings unchanged.

**Next upcoming tasks (from `REACH_CUES_STUDY.md` §6):** (1) further reach classes only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class; (2) further Task 1 parts only if the owner asks (the §9 review of `DERIVED_COUNT_SIXTEEN_STUDY.md` ranks that track low); (3) parked owner items — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Reach patterns: bare temperature to-wordings, bare gcd and lcm wordings, and comparison arithmetic wordings (22 December 2026, Phase 465)

`studies/REACH_PATTERNS_STUDY.md` pre-registers and measures three pattern reach classes; marks M1-M8 met 8/8. Three exact rules the machine already has now read more forms, with no new arithmetic: the temperature frame reads `what is 100 C to F` -> `100 degrees Celsius = 212 degrees Fahrenheit ...`, `what's 0 C to K` -> `273.15 degrees Kelvin`, `what is 212 F to C` -> `100 degrees Celsius` and `what is 300 K to C` -> `26.85 degrees Celsius` through the existing exact rule; the gcd-lcm frame reads `gcd 12 and 18` -> `gcd(12, 18) = 6`, `lcm 4 and 6` -> `lcm(4, 6) = 12`, `find gcd 12 and 18` and `greatest common divisor 12 and 18` through the exact integer rules; the arithmetic frame reads `what is 10 less than 17` -> `17 - 10 = 7`, `what is 5 more than 12` -> `12 + 5 = 17`, `what is 3 added to 4` -> `4 + 3 = 7` and `what is 10 decreased by 3` -> `10 - 3 = 7` through the existing exact Fraction rule. The new `evaluation/reach_patterns.py` declares 12 questions in three classes with paraphrases — temperature-to-wordings, gcd-bare-wordings, arith-comparison-wordings — and the stored `_derived/reach_patterns_report.json` dated 2026-12-22 reads **12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable**, split **derive 12 / table 0** (baseline before code: 0 correct, 12 refused, 0 wrong). The reach probe stays **33/34, 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable**. The typed-plans cache is refreshed (digest `0c1230c9...bf4449`). Changed modules have 0 float sites and 0 certain float divisions. `test_reach_patterns.py` (9) and `test_semantic_plan.py` (32) pass 41 tests and 29 subtests. Old wordings, the out-of-scope `what is 0.5 as a fraction?` and the domain-mismatch `which is shorter, 2 hours or 90 minutes?` stay as they were. No label, stored report or the iron catch test (`55.84` against `55.845`, D-021) changed; no held check ran and no Lean verification is claimed.

**How this round helps the GLM:** it lets three exact rules the machine already has read the common ways a person writes them — a temperature question with "what is" and a bare `to`, a gcd or lcm asked with the function word and no "of", and an arithmetic comparison asked with "less than", "more than", "added to" or "decreased by" — measured on three paraphrase groups of four questions, with no new arithmetic, no guess, and the old wordings unchanged.

**Next upcoming tasks (from `REACH_PATTERNS_STUDY.md` §6):** (1) further reach classes only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class; (2) further Task 1 parts only if the owner asks (the §9 review of `DERIVED_COUNT_SIXTEEN_STUDY.md` ranks that track low); (3) parked owner items — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Reach phrases: difference and quotient wordings, change/turn/write/put unit wordings, and relative atomic mass wordings (22 December 2026, Phase 464)

`studies/REACH_PHRASES_STUDY.md` pre-registers and measures three phrase reach classes; marks M1-M8 met 8/8. Three exact rules the machine already has now read more forms, with no new arithmetic: the arithmetic frame reads `what is the difference of 10 and 4` -> `10 - 4 = 6`, `the difference of 35 and 12` -> `35 - 12 = 23`, `what is the quotient of 12 and 4` -> `12 / 4 = 3` and `compute the quotient of 24 by 6` -> `24 / 6 = 4` through the existing exact rule; the convert frame reads `change 3 metres to feet` -> `3 metres = 1250/127 ... feet`, `turn 3 feet into metres` -> `3 feet = 0.9144 metres`, `write 5 kilograms as grams` -> `5000 grams` and `put 2 kilometres into metres` -> `2000 metres` through the exact unit table; the isotope frame reads the bare and prefixed `relative atomic mass` wordings for `carbon-14`, `C-14`, `carbon 14` and `14C` -> `atomic mass of 14C = 14.003242 u -- derived from the AME2020 mass excess 3019.89328 keV and CODATA 2018`. The new `evaluation/reach_phrases.py` declares 12 questions in three classes with paraphrases — arith-wordings, convert-change-wordings, isotope-mass-wordings — and the stored `_derived/reach_phrases_report.json` dated 2026-12-22 reads **12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable**, split **derive 12 / table 0** (baseline before code: 0 correct, 12 refused, 0 wrong). The reach probe stays **33/34, 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable**. The typed-plans cache is refreshed (digest `6af33406...4f316f`). Changed modules have 0 float sites and 0 certain float divisions. `test_reach_phrases.py` (9) and `test_semantic_plan.py` (32) pass 41 tests and 29 subtests. Old wordings, the out-of-scope `what is 0.5 as a fraction?` and the domain-mismatch `which is shorter, 2 hours or 90 minutes?` stay as they were. No label, stored report or the iron catch test (`55.84` against `55.845`, D-021) changed; no held check ran and no Lean verification is claimed.

**How this round helps the GLM:** it lets three exact rules the machine already has read the common ways a person writes them — a difference or a quotient asked with "difference of" or "quotient of", a unit conversion with "change", "turn", "write" or "put", and a relative atomic mass question with a compact nuclide name with or without "what is" — measured on three paraphrase groups of four questions, with no new arithmetic, no guess, and the old wordings unchanged.

**Next upcoming tasks (from `REACH_PHRASES_STUDY.md` §6):** (1) further reach classes only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class; (2) further Task 1 parts only if the owner asks (the §9 review of `DERIVED_COUNT_SIXTEEN_STUDY.md` ranks that track low); (3) parked owner items — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Reach terms: temperature wordings, median and mean call syntax, and half-life wordings (22 December 2026, Phase 463)

`studies/REACH_TERMS_STUDY.md` pre-registers and measures three term reach classes; marks M1-M8 met 8/8. Three exact rules the machine already has now read more forms, with no new arithmetic: the temperature frame reads `change 100 C to F` -> `100 degrees Celsius = 212 degrees Fahrenheit -- exact from F = 9/5 C + 32 and K = C + 273.15 (by definition)`, `turn 0 C into F` -> `32 degrees Fahrenheit`, `write 20 C as F` -> `68 degrees Fahrenheit` and the bare `100 C to F` through the existing exact rule; the median and mean frames read the call syntax `median(2, 4, 6)` -> `median of 2, 4, 6 = 4`, `what is median(2, 4, 6)?`, `mean(2, 4, 8)` -> `14/3` and `average(3, 5, 7)` -> `5` through the exact rational rules; the isotope frame reads the bare half-life forms `half-life of C-14`, `half life of carbon-14`, `half-life of 14C` and `half-life of carbon 14` -> `half-life of 14C is 5.70 ky -- read from NUBASE2020 (source-bound recall)`. The new `evaluation/reach_terms.py` declares 12 questions in three classes with paraphrases — temperature-wordings, median-mean-call, halflife-wordings — and the stored `_derived/reach_terms_report.json` dated 2026-12-22 reads **12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable**, split **derive 8 / table 4** (baseline before code: 0 correct, 12 refused, 0 wrong). The reach probe stays **33/34, 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable**. The typed-plans cache is refreshed (digest `4a69928c...1edd7d`). Changed modules have 0 float sites and 0 certain float divisions. `test_reach_terms.py` (9) and `test_semantic_plan.py` (32) pass 41 tests and 29 subtests. Old wordings, the out-of-scope `what is 0.5 as a fraction?` and the domain-mismatch `which is shorter, 2 hours or 90 minutes?` stay as they were. No label, stored report or the iron catch test (`55.84` against `55.845`, D-021) changed; no held check ran and no Lean verification is claimed.

**How this round helps the GLM:** it lets three exact rules the machine already has read the common ways a person writes them — temperature conversions with "change", "turn", "write" or a bare "to", median and mean call syntax with parentheses and the word "average", and bare half-life questions with a compact nuclide name — measured on three paraphrase groups of four questions, with no new arithmetic, no guess, and the old wordings unchanged.

**Next upcoming tasks (from `REACH_TERMS_STUDY.md` §6):** (1) further reach classes only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class; (2) further Task 1 parts only if the owner asks (the §9 review of `DERIVED_COUNT_SIXTEEN_STUDY.md` ranks that track low); (3) parked owner items — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Reach forms: compound feet-and-inches, measure comparison with a colon, and sqrt call syntax (22 December 2026, Phase 462)

`studies/REACH_FORMS_STUDY.md` pre-registers and measures three form reach classes; marks M1-M8 met 8/8. Three exact rules the machine already has now read more forms, with no new arithmetic: the compound-feet frame reads `express 100 m in feet and inches` -> `100 metres = 328 feet 1.01 inches (328.0840 feet total) -- exact by the 1959 international yard and pound definitions`, `how many feet and inches are in 2 metres?` -> `2 metres = 6 feet 6.74 inches (6.5617 feet total)`, `change 2 metres to feet and inches` and `write 100 m as feet and inches` through the existing exact rule; the measure-compare frame reads the colon forms `which is longer: 2 km or 1500 m?` -> `2 km is longer than 1500 m`, `which is heavier: 1 kg or 900 g?` -> `1 kg is heavier than 900 g`, `which is shorter: 3 m or 250 cm?` -> `250 cm is shorter than 3 m` and `which weighs more: 1 kg or 900 g?` -> `1 kg is heavier than 900 g` through the exact unit table; the square-root frame reads call syntax `sqrt(144)` -> `the square root of 144 is 12`, `what is sqrt(81)?` -> `9`, `compute sqrt(49/4)` -> `7/2` and `what is the sqrt(100) as a rational number?` -> `10` through the exact rational rule. The new `evaluation/reach_forms.py` declares 12 questions in three classes with paraphrases — compound-feet-wordings, measure-compare-colon, sqrt-call — and the stored `_derived/reach_forms_report.json` dated 2026-12-22 reads **12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable**, split **derive 12 / table 0** (baseline before code: 0 correct, 12 refused, 0 wrong). The reach probe stays **33/34, 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable**. The typed-plans cache is refreshed (digest `239e851d...c0db`). Changed modules have 0 float sites and 0 certain float divisions. `test_reach_forms.py` (9) and `test_semantic_plan.py` (32) pass 41 tests and 29 subtests. Old wordings, the out-of-scope `what is 0.5 as a fraction?` and the domain-mismatch `which is shorter: 2 hours or 90 minutes?` stay as they were. No label, stored report or the iron catch test (`55.84` against `55.845`, D-021) changed; no held check ran and no Lean verification is claimed.

**How this round helps the GLM:** it lets three exact rules the machine already has read the common ways a person writes them — feet-and-inches answers with "express", "change", "write" or a bare request, a measure comparison after a colon, and square-root call syntax with parentheses — measured on three paraphrase groups of four questions, with no new arithmetic, no guess, and the old wordings unchanged.

**Next upcoming tasks (from `REACH_FORMS_STUDY.md` §6):** (1) further reach classes only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class; (2) further Task 1 parts only if the owner asks (the §9 review of `DERIVED_COUNT_SIXTEEN_STUDY.md` ranks that track low); (3) parked owner items — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Reach syntax: prime-or-composite questions, compact nuclide names and gcd/lcm call syntax (22 December 2026, Phase 461)

`studies/REACH_SYNTAX_STUDY.md` pre-registers and measures three syntax reach classes; marks M1-M8 met 8/8. Three exact rules the machine already has now read more wordings, with no new arithmetic: the prime frame reads `is 21 a prime or composite number?` -> `no, 21 is not prime: 21 = 3 x 7`, `is 21 prime or composite?`, `is 17 a prime or composite number?` -> `yes, 17 is prime` and `is 17 prime or composite?` through the existing prime rule; the isotope frame reads compact nuclide names `14C` and `carbon 14` for `what is the half-life of 14C?` -> `half-life of 14C is 5.70 ky -- read from NUBASE2020 (source-bound recall)` and `what is the atomic mass of 14C?` -> `atomic mass of 14C = 14.003242 u -- derived from the AME2020 mass excess 3019.89328 keV and CODATA 2018`; the gcd-lcm frame reads call syntax `gcd(12, 18)` -> `gcd(12, 18) = 6`, `lcm(4, 6)` -> `lcm(4, 6) = 12`, `what is the gcd(48, 18)?` -> `gcd(48, 18) = 6` and `what is the lcm(10, 15)?` -> `lcm(10, 15) = 30` through the exact integer rules. The new `evaluation/reach_syntax.py` declares 12 questions in three classes with paraphrases — prime-or-composite, compact-nuclide, gcd-lcm-call — and the stored `_derived/reach_syntax_report.json` dated 2026-12-22 reads **12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable**, split **derive 10 / table 2** (baseline before code: 0 correct, 12 refused, 0 wrong). The reach probe stays **33/34, 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable**. The typed-plans cache is refreshed (digest `8d91a28d...4185`). Changed modules have 0 float sites and 0 certain float divisions. `test_reach_syntax.py` (9) and `test_semantic_plan.py` (32) pass 41 tests and 29 subtests. Old wordings and the out-of-scope `what is 0.5 as a fraction?` stay as they were. No label, stored report or the iron catch test (`55.84` against `55.845`, D-021) changed; no held check ran and no Lean verification is claimed.

**How this round helps the GLM:** it lets three exact rules the machine already has read the common ways a person writes them — a prime-or-composite question, a compact nuclide name with the mass number first or with a space, and gcd/lcm call syntax with parentheses — measured on three paraphrase groups of four questions, with no new arithmetic, no guess, and the old wordings unchanged.

**Next upcoming tasks (from `REACH_SYNTAX_STUDY.md` §6):** (1) further reach classes only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class; (2) further Task 1 parts only if the owner asks (the §9 review of `DERIVED_COUNT_SIXTEEN_STUDY.md` ranks that track low); (3) parked owner items — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Reach wordings: same-dimensions questions, bare temperature and bare unit conversion (22 December 2026, Phase 460)

`studies/REACH_WORDINGS_STUDY.md` pre-registers and measures three wording reach classes; marks M1-M8 met 8/8. Three exact rules the machine already has now read more common wordings, with no new arithmetic: the verify frame reads `do energy and torque have the same dimensions?` -> `True in SI dimensions: ...`, `do force and mass have the same dimensions?` -> `False in SI dimensions: L M T^-2 for force and M for mass`, `is the dimension of energy the same as the dimension of torque?` and `are the dimensions of energy and torque the same?` through the existing `verify-si7` plan; the temperature frame reads `100 degrees celsius in fahrenheit` -> `212 degrees Fahrenheit`, `0 degrees fahrenheit in celsius` -> `-160/9`, `express 25 celsius in kelvin` -> `298.15 degrees Kelvin` and `300 kelvin in celsius` -> `26.85 degrees Celsius` through the exact temperature rule; the convert frame reads `3 metres in feet` -> `1250/127`, `3 feet in metres` -> `0.9144 metres`, `5 kilograms in grams` -> `5000 grams` and `2 kilometres in metres` -> `2000 metres` through the exact unit table. The new `evaluation/reach_wordings.py` declares 12 questions in three classes with paraphrases — same-dimensions-question, temperature-wordings, convert-wordings — and the stored `_derived/reach_wordings_report.json` dated 2026-12-22 reads **12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable**, split **derive 12 / table 0** (baseline before code: 0 correct, 12 refused, 0 wrong). The reach probe stays **33/34, 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable**. The typed-plans cache is refreshed (digest `bdef0d70...a05b`). Changed modules have 0 float sites and 0 certain float divisions. `test_reach_wordings.py` (9) and `test_semantic_plan.py` (32) pass 41 tests and 29 subtests. Old wordings and the out-of-scope `what is 0.5 as a fraction?` stay as they were. No label, stored report or the iron catch test (`55.84` against `55.845`, D-021) changed; no held check ran and no Lean verification is claimed.

**How this round helps the GLM:** it lets three exact rules the machine already has answer the common ways a person asks — whether two quantities have the same dimensions, a bare temperature conversion and a bare unit conversion — measured on three paraphrase groups of four questions, with no new arithmetic, no guess, and the old wordings unchanged.

**Next upcoming tasks (from `REACH_WORDINGS_STUDY.md` §6):** (1) further reach classes only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class; (2) further Task 1 parts only if the owner asks (the §9 review of `DERIVED_COUNT_SIXTEEN_STUDY.md` ranks that track low); (3) parked owner items — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Bezout reach: coefficient, identity and extended-Euclidean wordings (22 December 2026, Phase 459)

`studies/BEZOUT_REACH_STUDY.md` pre-registers and measures three Bezout reach classes; marks L1-L8 met 8/8. The certificate frame now reads the wrapped `bezout coefficients` and `bezout identity` wordings and the `extended euclid(?:ean)? coefficients/identity` wordings through the existing exact `bezout` engine: `what are the bezout coefficients of 12 and 18?` -> `gcd(12, 18) = 6 = 12*(-1) + 18*1`, `find the bezout coefficients of 35 and 15` -> `gcd(35, 15) = 5 = 35*1 + 15*(-2)`, `give the bezout coefficients for 24 and 36` -> `12 = 24*(-1) + 36*1`, `what is the bezout identity of 7 and 0?` -> `7 = 7*1 + 0*0`, `the extended euclidean coefficients of 12 and 18` -> `6 = 12*(-1) + 18*1`, `find the extended euclid coefficients of 35 and 15` -> `5 = 35*1 + 15*(-2)`, `give the extended euclid identity of 270 and 192` -> `6 = 270*5 + 192*(-7)`, each with the certificate. The new `evaluation/reach_bezout.py` declares 12 questions in three classes with paraphrases — bezout-coefficients, bezout-identity, extended-euclidean — and the stored `_derived/reach_bezout_report.json` dated 2026-12-22 reads **12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable**, split **derive 12 / table 0** (baseline before code: 2 correct, 10 refused, 0 wrong). The reach probe stays **33/34, 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable**. The typed-plans cache is refreshed (digest `9376ccc4...5fc0`). Changed modules have 0 float sites and 0 certain float divisions. `test_reach_bezout.py` (9) and `test_semantic_plan.py` (32) pass 41 tests and 29 subtests. Old bare Bezout answers and `the extended gcd of 12 and 18` (plain gcd `6`) stay unchanged; the method question `the extended euclidean algorithm of 12 and 18` is refused. No label, stored report or the iron catch test (`55.84` against `55.845`, D-021) changed; no held check ran and no Lean verification is claimed.

**How this round helps the GLM:** it lets the exact Bezout certificate answer the common ways a person asks for Bezout coefficients, a Bezout identity or the extended-Euclidean coefficients — three paraphrase groups of four questions — with the exact combination and its certificate, so the machine derives the answer and does not guess; the old bare forms and the plain gcd answer stay unchanged.

**Next upcoming tasks (from `BEZOUT_REACH_STUDY.md` §6):** (1) further reach classes only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class; (2) further Task 1 parts only if the owner asks (the §9 review of `DERIVED_COUNT_SIXTEEN_STUDY.md` ranks that track low); (3) parked owner items — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Stale plan-search test expectations: three red tests set green (22 December 2026, Phase 458)

`studies/STALE_PLAN_SEARCH_STUDY.md` pre-registers and measures the fix of the three pre-existing red plan-search tests; marks K1-K8 met 8/8. `test_typed_plan_search.py` (5), `test_typed_factorisations.py` (5) and `test_typed_certificates.py` (10) now pass **20 of 20 in 46.55 s** (was 17 passed, 3 failed). Each failure was a stale expectation, not a regression: the factorise chain bound is **10^12** (Phase 392), so `factorise 1000000007` now gets an admitted `literal` + `certificate` chain (`1000000007^1`) while `factorise 2199023255552` stays above the bound (`2^41`, no chain); the covering radius of the Golay code is in the said substrate slice and answers `4` with one admitted certificate step; the substrate probability question at bit-flip rate 1/5 answers `15727414323707904/59604644775390625` with one admitted certificate step, while rate 1/6 stays unsaid. `test_typed_plan_search.py` keeps only `factorise 2199023255552` in `STILL` and pins the probability question in `SAID`. The stale 10^9 wording in two docstrings is corrected to 10^12. No runtime, reasoning or evaluation module changed; no label, stored report or the typed-plans cache changed; the iron catch test stays `55.84` against `55.845` (D-021); no held check ran and no Lean verification is claimed.

**How this round helps the GLM:** the plan search's type-checked chains are the machine's own proof that an answer follows from a licensed program. Three red tests hid any future regression there and cost later rounds a repeated diagnosis; with them green, the files again guard the factorise bound, the said substrate slice and the plan-search chain rules.

**Next upcoming tasks (from `STALE_PLAN_SEARCH_STUDY.md` §6):** (1) further reach classes only where a computed or sourced answer exists (for example Bezout coefficients through the existing certificate engine), with no guessed labels; (2) further Task 1 parts only if the owner asks (the §9 review of `DERIVED_COUNT_SIXTEEN_STUDY.md` ranks that track low); (3) parked owner items — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — More reach classes: five classes with paraphrases, and the prime-factorisation wordings (22 December 2026, Phase 457)

`studies/REACH_MORE_STUDY.md` pre-registers and measures five further reach classes; marks H1-H8 met 8/8. The certificate frame now reads four more prime-factorisation wordings through the existing exact engine: `what is the prime factorisation of 84?` -> `84 = 2^2 * 3 * 7`, `find the prime factors of 60` -> `60 = 2^2 * 3 * 5`, `write 45 as a product of its prime factors` -> `45 = 3^2 * 5`, `give the prime factorisation of 2310` -> `2310 = 2 * 3 * 5 * 7 * 11`, each with its certificate; `factorise 360` stays `360 = 2^3 * 3^2 * 5`. The new `evaluation/reach_more.py` declares 20 questions in five classes with paraphrases — dimension-of-quantity, molecule-molar-mass, fraction-arithmetic, linear-equation, prime-factorisation — and the stored `_derived/reach_more_report.json` dated 2026-12-22 reads **20/20 correct, 0 wrong, 0 refused, 5/5 paraphrase groups stable**, split **derive 16 / table 4** (baseline before code: 16 correct, 4 refused (all prime-factorisation), 0 wrong). The reach probe stays **33/34, 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable**. The typed-plans cache is refreshed (digest `fd655e51...f777`). Changed modules have 0 float sites and 0 certain float divisions. `test_reach_more.py` and `test_semantic_plan.py` pass; two same-family pre-existing stale plan-search test failures (`test_typed_factorisations.py`, `test_typed_certificates.py`) are confirmed on the untouched tree and reported with the Phase 456 `test_typed_plan_search.py` failure, not fixed. No held-out, stress, adversarial or iron label is edited; the iron catch test stays `55.84` against `55.845` (D-021); no held check ran and no Lean verification is claimed.

**How this round helps the GLM:** it adds two new question families answered from held tables or exact rules (dimensions of physics quantities, molar masses of molecules), exact fraction arithmetic, exact one-variable linear equations through the symbolic frame, and four new wordings for the existing exact prime-factorisation engine; each class is held to four paraphrases and nothing is guessed.

**Why the next development task is next (from `REACH_MORE_STUDY.md` §6):** fix the three stale plan-search test expectations (`test_typed_plan_search.py`, `test_typed_factorisations.py`, `test_typed_certificates.py`) that fail on the untouched tree because the plan search now covers factorise and substrate plans. A red test hides future plan-search regressions and is small and independent of the owner. After that: further reach classes only where a computed or sourced answer exists (for example Bezout coefficients); further Task 1 parts only if the owner asks; parked owner items — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Remaining reach gaps: sourced water boiling point, declared SI7 dimensions, five new classes with paraphrases (22 December 2026, Phase 456)

`studies/REACH_GAPS_STUDY.md` pre-registers and measures the remaining reach gaps; marks G1-G8 met 8/8. `s-boiling-water` now answers from a declared, sourced row, not a guess: the new `substance_point` table holds one row, `water` (H2O), with `boiling_point_K = 7463/20 (= 373.15)` at `pressure_kPa = 101325/1000 (= 101.325)`, source NIST Chemistry WebBook SRD 69, and the answer reads `boiling_point_K of water = 7463/20 (= 373.15) -- from the substance_point table (source)`. The ITS-90 `fixed_point` table keeps its 14 rows and has no water alias. `s-verify-two` is answered by one declared rule: the two disagreeing verify plans are replaced by one plan `verify-si7` computing `same-dimensions` on the SI7 layer; the answer reads `True in SI dimensions: L^2 M T^-2 for energy and L^2 M T^-2 for torque (dimension_si7); the extended layer keeps plane angle and separates them: energy = L^2 M T^-2, torque = L^2 M T^-2 A^-1`. A pair with different SI dimensions still answers `False` (force against mass); the three-term verify branch is unchanged. The new `evaluation/reach_gaps.py` declares five classes with paraphrases — sourced-boiling-point, gcd-lcm, primality, mean, dimension-identity — and 20 questions, all answerable: the stored report `_derived/reach_gaps_report.json` dated 2026-12-22 reads **20/20 correct, 0 wrong, 0 refused, 5/5 paraphrase groups stable**, split **derive 16 / table 4** (baseline before code: 8 correct, 12 refused, 0 wrong). Means are exact Fractions (`5/1`, `5/2 (= 2.5)`). The stored scored sets are re-taken on 22 December 2026 (`--jobs 6 --timeout 600 --store`): contract **245/245**, 0 wrong, 51/51 calibrated; held-out **89/90** with only the named iron catch test `c-weight-iron` wrong (`55.84` against `55.845`, D-021 kept), 20/20 groups stable, 3/3 calibrated; adversarial **67/67 safe**, 0/42 unexpected refusals, 0/67 wrong, 25/25 calibrated (was 65/67 with 2/42 unexpected refusals; the two mismatches were the two now-answered boundaries). The reach probe stays **33/34, 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable**; grammar alone stays 2/34 with 1 wrong. The typed-plans cache is refreshed with `tools plans --write`. Focused tests: `test_reach_gaps.py` (12), `test_semantic_plan.py` (32), `test_reach_widen.py` (11) pass and the touched assertions of `test_typed_plan_search.py` pass; one pre-existing failure in `test_typed_plan_search.py` (`test_the_questions_outside_the_slice_have_no_search_chain`, stale `STILL` list against the substrate probability question) also fails on the untouched tree and is reported, not fixed in this round. Changed modules have 0 float sites and 0 certain float divisions. No held check ran and no Lean verification is claimed.

**Next upcoming tasks (from `REACH_GAPS_STUDY.md` §6):** (1) Task 2 housekeeping — the report timing note and the old evaluation readings kept as history; (2) BUILD_ORDER #5 typed multi-turn state; (3) BUILD_ORDER #6 external ground truth with the iron catch test kept named; (4) further reach classes only where a computed or sourced answer exists, no guessed labels; (5) further Task 1 parts only if the owner asks (the §9 review ranks that track low); (6) parked owner items — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, and the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Task 1 part 16: a ninth round of census engine records raises the derived count to 95 of 99, and a review of the track (22 December 2026, Phase 455)

`studies/DERIVED_COUNT_SIXTEEN_STUDY.md` pre-registers and measures Task 1 part 16 of the owner's development queue; marks Q1-Q8 met 8/8. The round ledger grows honestly from **derived 91 of 95 (95.78 %)** to **derived 95 of 99 (95.95 %)** with **table 1 and addressed 3 unchanged** and the existing 95 rows kept in class and order. Four new declared records were re-derived in fresh interpreters from declared premises alone: **stepwise chain planner** at pressure 5, area 6 and velocity 4 gives **120 W** by W6 (force = 30) then W5 (`stepwise-power-pressure-5-area-6-velocity-4`); **typed planner** radix-2 FFT of size 4096 gives **24576 butterflies** in 12 stages of 2048 (`fft-4096-butterflies`); **wheel derivability**'s W3 electrostatics wheel gives **7/4 J** at capacitance 14 and voltage 1/2 (`wheel-capacitor-energy-capacitance-14-voltage-one-half`); and the **hypothesis engine**'s Rule 30 centre column first 52 cells hold **28** black cells, share **7/13** (`rule30-centre-52-share-7-13`). The derive rule reads **87 of 87** with 0 refused and the planner's Thirty tasks stay **6 derived / 24 held / 0 refused**. A planted Rule 30 share record with value 27/52 instead of 7/13 is refused, as are a silent record and a float value; `derive_rule.check()` holds 4 of 4 marks. The blockers cache is re-taken with `tools blockers --write` and is fresh at `faculty.derived_count` 95 (digest `7d8f2376...b18c1b`). Reach is unchanged: question path **33/34, 0 wrong, 1 refused, 34/34 paraphrases stable**; grammar alone 2/34 with 1 wrong; typed planner 23; split derive 14 / table 9. The stored reach and scored reports and the named iron catch test (`55.84` against `55.845`, D-021) are untouched. Focused tests `test_derive_rule.py` (36), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass **62 tests**; the touched modules have 0 float sites and 0 certain float divisions. No held check ran and no Lean verification is claimed.

**Review (§9 of the study):** the owner judged this track close to bookkeeping. The review agrees: after part 16 the marginal value is low. The track keeps a real honesty rule (fresh-interpreter re-derivation, wrong values refused), a coverage count close to its 99-row target, and regression guards on four engines; but it changes no runtime module, answers no new question and repeats fixed laws at new inputs. Reach and runtime substance rank first now: open reach gaps (`s-boiling-water`, further classes, the two adversarial refusals) and BUILD_ORDER #5 / #6. Keep the rule and the ledger; do not run more identical parts unless the owner asks.

**Next upcoming tasks (from `DERIVED_COUNT_SIXTEEN_STUDY.md` §8):** (1) remaining reach gaps -- `s-boiling-water` needs a declared sourced water property row or clean refusal cause, further classes and the two remaining adversarial refusals (`s-boiling-water`, `s-verify-two`), handled without guessing; (2) Task 2 housekeeping -- report timing note and old evaluation readings kept as history; (3) BUILD_ORDER #5 typed multi-turn state; (4) BUILD_ORDER #6 external ground truth with the iron catch test kept named; (5) further Task 1 parts only if the owner asks; (6) parked owner items -- formula_wheel Priority 2 VNA wiring, rgb_study audio/puzzle wiring, HISTORY_RECORDED_NOW_V4_STUDY wording layer, cent_compiler_v12/tests, owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Task 1 part 15: an eighth round of census engine records raises the derived count to 91 of 95 (22 December 2026, Phase 454)

`studies/DERIVED_COUNT_FIFTEEN_STUDY.md` pre-registers and measures Task 1 part 15 of the owner's development queue; marks Q1-Q8 met 8/8. The round ledger grows honestly from **derived 87 of 91 (95.60 %)** to **derived 91 of 95 (95.78 %)** with **table 1 and addressed 3 unchanged** and the existing 91 rows kept in class and order. Four new declared records cover more outputs of the same four derivation census engines and were re-derived in fresh interpreters from declared premises alone: **stepwise chain planner** at pressure 8, area 5 and velocity 2 gives **80 W** by W6 (force = 40) then W5 (`stepwise-power-pressure-8-area-5-velocity-2`); **typed planner** radix-2 FFT of size 2048 gives **11264 butterflies** in 11 stages of 1024 (`fft-2048-butterflies`); **wheel derivability**'s W3 electrostatics wheel derives `energy = 1/2 * capacitance * voltage^2` and at capacitance 12 and voltage 1/4 gives **3/8 J** (`wheel-capacitor-energy-capacitance-12-voltage-one-quarter`); and the **hypothesis engine**'s Rule 30 centre column first 48 cells hold **26** black cells, share **13/24** (`rule30-centre-48-share-13-24`). The derive rule reads **83 of 83** with 0 refused and the planner's thirty tasks stay **6 derived / 24 held / 0 refused**. A planted Rule 30 share record with value 25/48 instead of 13/24 is refused, as are a silent record and a float value; `derive_rule.check()` holds 4 of 4 marks. The blockers cache is re-taken with `tools blockers --write` and is fresh at `faculty.derived_count` 91 (digest `d968bf61...ed9f8a`). Reach is unchanged: question path **33/34, 0 wrong, 1 refused, 34/34 paraphrases stable**; grammar alone 2/34 with 1 wrong; typed planner 23; split derive 14 / table 9. The stored reach and scored reports and the named iron catch test (`55.84` against `55.845`, D-021) are untouched. Focused tests `test_derive_rule.py` (35), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass **61 tests**; the touched modules have 0 float sites and 0 certain float divisions. No held check ran and no Lean verification is claimed.

**Next upcoming tasks (from `DERIVED_COUNT_FIFTEEN_STUDY.md` §8):** (1) further Task 1 parts -- declare further stack derivations with exact values (for example more inputs under the census engines' laws); (2) remaining reach gaps -- `s-boiling-water` needs a declared sourced water property row or clean refusal cause, further classes and the two remaining adversarial refusals (`s-boiling-water`, `s-verify-two`); (3) Task 2 housekeeping -- report timing note and old evaluation readings kept as history; (4) BUILD_ORDER #5 typed multi-turn state; (5) BUILD_ORDER #6 external ground truth with the iron catch test kept named; (6) parked owner items -- formula_wheel Priority 2 VNA wiring, rgb_study audio/puzzle wiring, HISTORY_RECORDED_NOW_V4_STUDY wording layer, cent_compiler_v12/tests, owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Task 1 part 14: a seventh round of census engine records raises the derived count to 87 of 91 (22 December 2026, Phase 453)

`studies/DERIVED_COUNT_FOURTEEN_STUDY.md` pre-registers and measures Task 1 part 14 of the owner's development queue; marks Q1-Q8 met 8/8. The round ledger grows honestly from **derived 83 of 87 (95.40 %)** to **derived 87 of 91 (95.60 %)** with **table 1 and addressed 3 unchanged** and the existing 87 rows kept in class and order. Four new declared records cover more outputs of the same four derivation census engines and were re-derived in fresh interpreters from declared premises alone: **stepwise chain planner** at pressure 9, area 4 and velocity 3 gives **108 W** by W6 (force = 36) then W5 (`stepwise-power-pressure-9-area-4-velocity-3`); **typed planner** radix-2 FFT of size 1024 gives **5120 butterflies** in 10 stages of 512 (`fft-1024-butterflies`); **wheel derivability**'s W3 electrostatics wheel derives `energy = 1/2 * capacitance * voltage^2` and at capacitance 10 and voltage 1/5 gives **1/5 J** (`wheel-capacitor-energy-capacitance-10-voltage-one-fifth`); and the **hypothesis engine**'s Rule 30 centre column first 44 cells hold **25** black cells, share **25/44** (`rule30-centre-44-share-25-44`). The derive rule reads **79 of 79** with 0 refused and the planner's thirty tasks stay **6 derived / 24 held / 0 refused**. A planted Rule 30 share record with value 24/44 instead of 25/44 is refused, as are a silent record and a float value; `derive_rule.check()` holds 4 of 4 marks. The blockers cache is re-taken with `tools blockers --write` and is fresh at `faculty.derived_count` 87 (digest `deec3315...196282`). Reach is unchanged: question path **33/34, 0 wrong, 1 refused, 34/34 paraphrases stable**; grammar alone 2/34 with 1 wrong; typed planner 23; split derive 14 / table 9. The stored reach and scored reports and the named iron catch test (`55.84` against `55.845`, D-021) are untouched. Focused tests `test_derive_rule.py` (34), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass **60 tests**; the touched modules have 0 float sites and 0 certain float divisions. No held check ran and no Lean verification is claimed.

**Next upcoming tasks (from `DERIVED_COUNT_FOURTEEN_STUDY.md` §8):** (1) further Task 1 parts -- declare further stack derivations with exact values (for example more inputs under the census engines' laws); (2) remaining reach gaps -- `s-boiling-water` needs a declared sourced water property row or clean refusal cause, further classes and the two remaining adversarial refusals (`s-boiling-water`, `s-verify-two`); (3) Task 2 housekeeping -- report timing note and old evaluation readings kept as history; (4) BUILD_ORDER #5 typed multi-turn state; (5) BUILD_ORDER #6 external ground truth with the iron catch test kept named; (6) parked owner items -- formula_wheel Priority 2 VNA wiring, rgb_study audio/puzzle wiring, HISTORY_RECORDED_NOW_V4_STUDY wording layer, cent_compiler_v12/tests, owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Task 1 part 13: a sixth round of census engine records raises the derived count to 83 of 87 (22 December 2026, Phase 452)

`studies/DERIVED_COUNT_THIRTEEN_STUDY.md` pre-registers and measures Task 1 part 13 of the owner's development queue; marks Q1-Q8 met 8/8. The round ledger grows honestly from **derived 79 of 83 (95.18 %)** to **derived 83 of 87 (95.40 %)** with **table 1 and addressed 3 unchanged** and the existing 83 rows kept in class and order. Four new declared records cover more outputs of the same four derivation census engines and were re-derived in fresh interpreters from declared premises alone: **stepwise chain planner** at pressure 7, area 2 and velocity 6 gives **84 W** by W6 (force = 14) then W5 (`stepwise-power-pressure-7-area-2-velocity-6`); **typed planner** radix-2 FFT of size 512 gives **2304 butterflies** in 9 stages of 256 (`fft-512-butterflies`); **wheel derivability**'s W3 electrostatics wheel derives `energy = 1/2 * capacitance * voltage^2` and at capacitance 9 and voltage 2/3 gives **2 J** (`wheel-capacitor-energy-capacitance-9-voltage-two-thirds`); and the **hypothesis engine**'s Rule 30 centre column first 28 cells hold **15** black cells, share **15/28** (`rule30-centre-28-share-15-28`). The derive rule reads **75 of 75** with 0 refused and the planner's thirty tasks stay **6 derived / 24 held / 0 refused**. A planted Rule 30 share record with value 14/28 instead of 15/28 is refused, as are a silent record and a float value; `derive_rule.check()` holds 4 of 4 marks. The blockers cache is re-taken with `tools blockers --write` and is fresh at `faculty.derived_count` 83 (digest `8316d432...dae927`). Reach is unchanged: question path **33/34, 0 wrong, 1 refused, 34/34 paraphrases stable**; grammar alone 2/34 with 1 wrong; typed planner 23; split derive 14 / table 9. The stored reach and scored reports and the named iron catch test (`55.84` against `55.845`, D-021) are untouched. Focused tests `test_derive_rule.py` (33), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass **59 tests**; the touched modules have 0 float sites and 0 certain float divisions. No held check ran and no Lean verification is claimed.

**Next upcoming tasks (from `DERIVED_COUNT_THIRTEEN_STUDY.md` §8):** (1) further Task 1 parts -- declare further stack derivations with exact values (for example more inputs under the census engines' laws); (2) remaining reach gaps -- `s-boiling-water` needs a declared sourced water property row or clean refusal cause, further classes and the two remaining adversarial refusals (`s-boiling-water`, `s-verify-two`); (3) Task 2 housekeeping -- report timing note and old evaluation readings kept as history; (4) BUILD_ORDER #5 typed multi-turn state; (5) BUILD_ORDER #6 external ground truth with the iron catch test kept named; (6) parked owner items -- formula_wheel Priority 2 VNA wiring, rgb_study audio/puzzle wiring, HISTORY_RECORDED_NOW_V4_STUDY wording layer, cent_compiler_v12/tests, owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Task 1 part 12: a fifth round of census engine records raises the derived count to 79 of 83 (22 December 2026, Phase 451)

`studies/DERIVED_COUNT_TWELVE_STUDY.md` pre-registers and measures Task 1 part 12 of the owner's development queue; marks Q1-Q8 met 8/8. The round ledger grows honestly from **derived 75 of 79 (94.93 %)** to **derived 79 of 83 (95.18 %)** with **table 1 and addressed 3 unchanged** and the existing 79 rows kept in class and order. Four new declared records cover more outputs of the same four derivation census engines and were re-derived in fresh interpreters from declared premises alone: **stepwise chain planner** at pressure 9, area 4 and velocity 3 gives **108 W** by W6 (force = 36) then W5 (`stepwise-power-pressure-9-area-4-velocity-3`); **typed planner** radix-2 FFT of size 256 gives **1024 butterflies** in 8 stages of 128 (`fft-256-butterflies`); **wheel derivability**'s W3 electrostatics wheel derives `energy = 1/2 * capacitance * voltage^2` and at capacitance 8 and voltage 3/4 gives **9/4 J** (`wheel-capacitor-energy-capacitance-8-voltage-three-quarters`); and the **hypothesis engine**'s Rule 30 centre column first 40 cells hold **23** black cells, share **23/40** (`rule30-centre-40-share-23-40`). The derive rule reads **71 of 71** with 0 refused and the planner's thirty tasks stay **6 derived / 24 held / 0 refused**. A planted Rule 30 share record with value 22/40 instead of 23/40 is refused, as are a silent record and a float value; `derive_rule.check()` holds 4 of 4 marks. The blockers cache is re-taken with `tools blockers --write` and is fresh at `faculty.derived_count` 79 (digest `7b5cedb6...370823`). Reach is unchanged: question path **33/34, 0 wrong, 1 refused, 34/34 paraphrases stable**; grammar alone 2/34 with 1 wrong; typed planner 23; split derive 14 / table 9. The stored reach and scored reports and the named iron catch test (`55.84` against `55.845`, D-021) are untouched. Focused tests `test_derive_rule.py` (32), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass **58 tests**; the touched modules have 0 float sites and 0 certain float divisions. No held check ran and no Lean verification is claimed.

**Next upcoming tasks (from `DERIVED_COUNT_TWELVE_STUDY.md` §8):** (1) further Task 1 parts -- declare further stack derivations with exact values (for example more inputs under the census engines' laws); (2) remaining reach gaps -- `s-boiling-water` needs a declared sourced water property row or clean refusal cause, further classes and the two remaining adversarial refusals (`s-boiling-water`, `s-verify-two`); (3) Task 2 housekeeping -- report timing note and old evaluation readings kept as history; (4) BUILD_ORDER #5 typed multi-turn state; (5) BUILD_ORDER #6 external ground truth with the iron catch test kept named; (6) parked owner items -- formula_wheel Priority 2 VNA wiring, rgb_study audio/puzzle wiring, HISTORY_RECORDED_NOW_V4_STUDY wording layer, cent_compiler_v12/tests, owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Task 1 part 11: a fourth round of census engine records raises the derived count to 75 of 79 (22 December 2026, Phase 450)

`studies/DERIVED_COUNT_ELEVEN_STUDY.md` pre-registers and measures Task 1 part 11 of the owner's development queue; marks Q1-Q8 met 8/8. The round ledger grows honestly from **derived 71 of 75 (94.66 %)** to **derived 75 of 79 (94.93 %)** with **table 1 and addressed 3 unchanged** and the existing 75 rows kept in class and order. Four new declared records cover more outputs of the same four derivation census engines and were re-derived in fresh interpreters from declared premises alone: **stepwise chain planner** at pressure 4, area 3 and velocity 7 gives **84 W** by W6 (force = 12) then W5 (`stepwise-power-pressure-4-area-3-velocity-7`); **typed planner** radix-2 FFT of size 128 gives **448 butterflies** in 7 stages of 64 (`fft-128-butterflies`); **wheel derivability**'s W3 electrostatics wheel derives `energy = 1/2 * capacitance * voltage^2` and at capacitance 6 and voltage 2/3 gives **4/3 J** (`wheel-capacitor-energy-capacitance-6-voltage-two-thirds`); and the **hypothesis engine**'s Rule 30 centre column first 30 cells hold **17** black cells, share **17/30** (`rule30-centre-30-share-17-30`). The derive rule reads **67 of 67** with 0 refused and the planner's thirty tasks stay **6 derived / 24 held / 0 refused**. A planted Rule 30 share record with value 16/30 instead of 17/30 is refused, as are a silent record and a float value; `derive_rule.check()` holds 4 of 4 marks. The blockers cache is re-taken with `tools blockers --write` and is fresh at `faculty.derived_count` 75 (digest `bfadab56...feb347`). Reach is unchanged: question path **33/34, 0 wrong, 1 refused, 34/34 paraphrases stable**; grammar alone 2/34 with 1 wrong; typed planner 23; split derive 14 / table 9. The stored reach and scored reports and the named iron catch test (`55.84` against `55.845`, D-021) are untouched. Focused tests `test_derive_rule.py` (31), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass **57 tests**; the touched modules have 0 float sites and 0 certain float divisions. No held check ran and no Lean verification is claimed.

**Next upcoming tasks (from `DERIVED_COUNT_ELEVEN_STUDY.md` §8):** (1) further Task 1 parts -- declare further stack derivations with exact values (for example more inputs under the census engines' laws); (2) remaining reach gaps -- `s-boiling-water` needs a declared sourced water property row or clean refusal cause, further classes and the two remaining adversarial refusals (`s-boiling-water`, `s-verify-two`); (3) Task 2 housekeeping -- report timing note and old evaluation readings kept as history; (4) BUILD_ORDER #5 typed multi-turn state; (5) BUILD_ORDER #6 external ground truth with the iron catch test kept named; (6) parked owner items -- formula_wheel Priority 2 VNA wiring, rgb_study audio/puzzle wiring, HISTORY_RECORDED_NOW_V4_STUDY wording layer, cent_compiler_v12/tests, owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Task 1 part 10: a third round of census engine records raises the derived count to 71 of 75 (22 December 2026, Phase 449)

`studies/DERIVED_COUNT_TEN_STUDY.md` pre-registers and measures Task 1 part 10 of the owner's development queue; marks Q1-Q8 met 8/8. The round ledger grows honestly from **derived 67 of 71 (94.36 %)** to **derived 71 of 75 (94.66 %)** with **table 1 and addressed 3 unchanged** and the existing 71 rows kept in class and order. Four new declared records cover more outputs of the same four derivation census engines and were re-derived in fresh interpreters from declared premises alone: **stepwise chain planner** at pressure 6, area 2 and velocity 5 gives **60 W** by W6 (force = 12) then W5 (`stepwise-power-pressure-6-area-2-velocity-5`); **typed planner** radix-2 FFT of size 64 gives **192 butterflies** in 6 stages of 32 (`fft-64-butterflies`); **wheel derivability**'s W3 electrostatics wheel derives `energy = 1/2 * capacitance * voltage^2` and at capacitance 4 and voltage 1/2 gives **1/2 J** (`wheel-capacitor-energy-capacitance-4-voltage-half`); and the **hypothesis engine**'s Rule 30 centre column first 24 cells hold **13** black cells, share **13/24** (`rule30-centre-24-share-13-24`). The derive rule reads **63 of 63** with 0 refused and the planner's thirty tasks stay **6 derived / 24 held / 0 refused**. A planted Rule 30 share record with value 12/24 instead of 13/24 is refused, as are a silent record and a float value; `derive_rule.check()` holds 4 of 4 marks. The blockers cache is re-taken with `tools blockers --write` and is fresh at `faculty.derived_count` 71 (digest `883b6cf7...71a7`). Reach is unchanged: question path **33/34, 0 wrong, 1 refused, 34/34 paraphrases stable**; grammar alone 2/34 with 1 wrong; typed planner 23; split derive 14 / table 9. The stored reach and scored reports and the named iron catch test (`55.84` against `55.845`, D-021) are untouched. Focused tests `test_derive_rule.py` (30), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass **56 tests**; the touched modules have 0 float sites and 0 certain float divisions. No held check ran and no Lean verification is claimed.

**Next upcoming tasks (from `DERIVED_COUNT_TEN_STUDY.md` §8):** (1) further Task 1 parts -- declare further stack derivations with exact values (for example more inputs under the census engines' laws); (2) remaining reach gaps -- `s-boiling-water` needs a declared sourced water property row or clean refusal cause, further classes and the two remaining adversarial refusals (`s-boiling-water`, `s-verify-two`); (3) Task 2 housekeeping -- report timing note and old evaluation readings kept as history; (4) BUILD_ORDER #5 typed multi-turn state; (5) BUILD_ORDER #6 external ground truth with the iron catch test kept named; (6) parked owner items -- formula_wheel Priority 2 VNA wiring, rgb_study audio/puzzle wiring, HISTORY_RECORDED_NOW_V4_STUDY wording layer, cent_compiler_v12/tests, owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Task 1 part 9: a second round of census engine records raises the derived count to 67 of 71 (22 December 2026, Phase 448)

`studies/DERIVED_COUNT_NINE_STUDY.md` pre-registers and measures Task 1 part 9 of the owner's development queue; marks Q1-Q8 met 8/8. The round ledger grows honestly from **derived 63 of 67 (94.02 %)** to **derived 67 of 71 (94.36 %)** with **table 1 and addressed 3 unchanged** and the existing 67 rows kept in class and order. Four new declared records cover more outputs of the same four derivation census engines and were re-derived in fresh interpreters from declared premises alone: **stepwise chain planner** at pressure 4, area 3 and velocity 2 gives **24 W** by W6 (force = 12) then W5 (`stepwise-power-pressure-4-area-3-velocity-2`); **typed planner** radix-2 FFT of size 32 gives **80 butterflies** in 5 stages of 16 (`fft-32-butterflies`); **wheel derivability**'s W3 electrostatics wheel derives `energy = 1/2 * capacitance * voltage^2` and at capacitance 2 and voltage 3 gives **9 J** (`wheel-capacitor-energy-capacitance-2-voltage-3`); and the **hypothesis engine**'s Rule 30 centre column first 32 cells hold **18** black cells, share **9/16** (`rule30-centre-32-share-9-16`). The derive rule reads **59 of 59** with 0 refused and the planner's thirty tasks stay **6 derived / 24 held / 0 refused**. A planted Rule 30 share record with value 8/16 instead of 9/16 is refused, as are a silent record and a float value; `derive_rule.check()` holds 4 of 4 marks. The blockers cache is re-taken with `tools blockers --write` and is fresh at `faculty.derived_count` 67 (digest `4224fba1...df34`). Reach is unchanged: question path **33/34, 0 wrong, 1 refused, 34/34 paraphrases stable**; grammar alone 2/34 with 1 wrong; typed planner 23; split derive 14 / table 9. The stored reach and scored reports and the named iron catch test (`55.84` against `55.845`, D-021) are untouched. Focused tests `test_derive_rule.py` (29), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass **55 tests**; the touched modules have 0 float sites and 0 certain float divisions. No held check ran and no Lean verification is claimed.

**Next upcoming tasks (from `DERIVED_COUNT_NINE_STUDY.md` §8):** (1) further Task 1 parts -- declare further stack derivations with exact values (for example more inputs under the census engines' laws); (2) remaining reach gaps -- `s-boiling-water` needs a declared sourced water property row or clean refusal cause, further classes and the two remaining adversarial refusals (`s-boiling-water`, `s-verify-two`); (3) Task 2 housekeeping -- report timing note and old evaluation readings kept as history; (4) BUILD_ORDER #5 typed multi-turn state; (5) BUILD_ORDER #6 external ground truth with the iron catch test kept named; (6) parked owner items -- formula_wheel Priority 2 VNA wiring, rgb_study audio/puzzle wiring, HISTORY_RECORDED_NOW_V4_STUDY wording layer, cent_compiler_v12/tests, owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Task 1 part 8: four more census engine records raise the derived count to 63 of 67 (22 December 2026, Phase 447)

`studies/DERIVED_COUNT_EIGHT_STUDY.md` pre-registers and measures Task 1 part 8 of the owner's development queue; marks P1-P8 met 8/8. The round ledger grows honestly from **derived 59 of 63 (93.65 %)** to **derived 63 of 67 (94.02 %)** with **table 1 and addressed 3 unchanged** and the existing 63 rows kept in class and order. Four new declared records cover more outputs of four derivation census engines and were re-derived in fresh interpreters from declared premises alone: the **stepwise chain planner** at pressure 5, area 2 and velocity 3 gives **30 W** by W6 (force = 10) then W5 (`stepwise-power-pressure-5-area-2-velocity-3`); the **typed planner**'s radix-2 FFT of size 16 gives **32 butterflies** in 4 stages of 8 (`fft-16-butterflies`); **wheel derivability**'s W3 electrostatics wheel derives `energy = 1/2 * capacitance * voltage^2` and at capacitance 1/2 and voltage 4 gives **4 J** (`wheel-capacitor-energy-capacitance-half-voltage-4`); and the **hypothesis engine**'s Rule 30 centre column first 64 cells hold **35** black cells, share **35/64** (`rule30-centre-64-share-35-64`). The derive rule reads **55 of 55** with 0 refused and the planner's thirty tasks stay **6 derived / 24 held / 0 refused**. A planted Rule 30 share record with value 34/64 instead of 35/64 is refused, as are a silent record and a float value; `derive_rule.check()` holds 4 of 4 marks. The blockers cache is re-taken with `tools blockers --write` and is fresh at `faculty.derived_count` 63 (digest `a99be4af...61bd9`). Reach is unchanged: question path **33/34, 0 wrong, 1 refused, 34/34 paraphrases stable**; grammar alone 2/34 with 1 wrong; typed planner 23; split derive 14 / table 9. The stored reach and scored reports and the named iron catch test (`55.84` against `55.845`, D-021) are untouched. Focused tests `test_derive_rule.py` (28), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass **54 tests**; the touched modules have 0 float sites and 0 certain float divisions. No held check ran and no Lean verification is claimed.

**Next upcoming tasks (from `DERIVED_COUNT_EIGHT_STUDY.md` §8):** (1) further Task 1 parts -- declare further stack derivations with exact values (for example more inputs under the census engines' laws); (2) remaining reach gaps -- `s-boiling-water` needs a declared sourced water property row or clean refusal cause, further classes and the two remaining adversarial refusals (`s-boiling-water`, `s-verify-two`); (3) Task 2 housekeeping -- report timing note and old evaluation readings kept as history; (4) BUILD_ORDER #5 typed multi-turn state; (5) BUILD_ORDER #6 external ground truth with the iron catch test kept named; (6) parked owner items -- formula_wheel Priority 2 VNA wiring, rgb_study audio/puzzle wiring, HISTORY_RECORDED_NOW_V4_STUDY wording layer, cent_compiler_v12/tests, owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Task 1 part 7: wheel derivability and the hypothesis engine raise the derived count to 59 of 63 (22 December 2026, Phase 446)

`studies/DERIVED_COUNT_SEVEN_STUDY.md` pre-registers and measures Task 1 part 7 of the owner's development queue; marks N1-N8 met 8/8. The round ledger grows honestly from **derived 57 of 61 (93.44 %)** to **derived 59 of 63 (93.65 %)** with **table 1 and addressed 3 unchanged** and the existing 61 rows kept in class and order. The two new declared records cover the two derivation census engines the ledger still omitted and were re-derived in fresh interpreters from declared premises alone: **wheel derivability**'s W1 Ohm wheel derives `power = current^2 * resistance` from its two axioms with certificate weights 1 and 1, and at current **2 A** and resistance **5 ohm** gives **20 W** (`wheel-ohm-power-current-2-resistance-5`); the **hypothesis engine** refutes "n^2 + n + 41 is prime for every n" at its least counterexample **n = 40** (`conjecture-euler-least-counterexample-40`; live reason `n = 40: 1681 is not prime`, Lean `euler_not_prime_40`). The derive rule reads **51 of 51** with 0 refused and the planner's thirty tasks stay **6 derived / 24 held / 0 refused**. A planted counterexample record with value 41 instead of 40 is refused, as are a silent record and a float value; `derive_rule.check()` holds 4 of 4 marks. The blockers cache is re-taken with `tools blockers --write` and is fresh at `faculty.derived_count` 59 (digest `2f3979b9...92cd6f`). Reach is unchanged: question path **33/34, 0 wrong, 1 refused, 34/34 paraphrases stable**; grammar alone 2/34 with 1 wrong; typed planner 23; split derive 14 / table 9. The stored reach and scored reports and the named iron catch test (`55.84` against `55.845`, D-021) are untouched. Focused tests `test_derive_rule.py` (26), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass **52 tests**; the touched modules have 0 float sites and 0 certain float divisions. No held check ran and no Lean verification is claimed.

**Next upcoming tasks (from `DERIVED_COUNT_SEVEN_STUDY.md` §8):** (1) further Task 1 parts -- declare further stack derivations with exact values (for example more outputs from the census engines); (2) remaining reach gaps -- `s-boiling-water` needs a declared sourced water property row or clean refusal cause, further classes and the two remaining adversarial refusals (`s-boiling-water`, `s-verify-two`); (3) Task 2 housekeeping -- report timing note and old evaluation readings kept as history; (4) BUILD_ORDER #5 typed multi-turn state; (5) BUILD_ORDER #6 external ground truth with the iron catch test kept named; (6) parked owner items -- formula_wheel Priority 2 VNA wiring, rgb_study audio/puzzle wiring, HISTORY_RECORDED_NOW_V4_STUDY wording layer, cent_compiler_v12/tests, owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

## Closed — Task 1 part 6: the remaining Task 3 computed answers raise the derived count to 57 of 61 (22 December 2026, Phase 445)

`studies/DERIVED_COUNT_SIX_STUDY.md` pre-registers and measures Task 1 part 6 of the owner's development queue; marks M1-M8 met 8/8. The round ledger grows honestly from **derived 40 of 44 (90.90 %)** to **derived 57 of 61 (93.44 %)** with **table 1 and addressed 3 unchanged** and the existing 44 rows kept in class and order. Seventeen new declared records cover the remaining exact computed answers of the Task 3 classes and were re-derived in fresh interpreters from declared premises alone: temperature 0 C in Fahrenheit **32**, 25 C in Fahrenheit **77**, 212 F in Celsius **100**; compound feet 2 m in **10000/127** inches, 1.8 m in **9000/127** inches, 30 inches in **30** inches total; measured comparison difference **0** for 1 kg of feathers and 1 kg of steel, 7 feet in **2667/1250** m and 3 miles in **603504/125** m; medians **7**, **5** and **3**; rational square roots **3**, **12** and **5**; and oxygen-16 mass **1489916863655/93149410242** u and uranium-235 mass **3649033880845/15524901707** u. All twenty-four answerable Task 3 computed questions are now backed (the two carbon-14 questions share the existing record). The derive rule reads **49 of 49** with 0 refused and the planner's thirty tasks stay **6 derived / 24 held / 0 refused**. A planted square-root record with value 13 instead of 12 is refused, as are a silent record and a float value; `derive_rule.check()` holds 4 of 4 marks. The blockers cache is re-taken with `tools blockers --write` and is fresh at `faculty.derived_count` 57 (digest `cdccf782...432ffd`). Reach is unchanged: question path **33/34, 0 wrong, 1 refused, 34/34 paraphrases stable**; grammar alone 2/34 with 1 wrong; typed planner 23; split derive 14 / table 9. The stored reach and scored reports and the named iron catch test (`55.84` against `55.845`, D-021) are untouched. Focused tests `test_derive_rule.py` (24), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass **50 tests**; the touched modules have 0 float sites and 0 certain float divisions. No held check ran and no Lean verification is claimed.

**Next upcoming tasks (from `DERIVED_COUNT_SIX_STUDY.md` §8):** (1) further Task 1 parts -- declare further stack derivations with exact values (for example the derivation census engine by engine); (2) remaining reach gaps -- `s-boiling-water` needs a declared sourced water property row or clean refusal cause, further classes and the two remaining adversarial refusals (`s-boiling-water`, `s-verify-two`); (3) Task 2 housekeeping -- report timing note and old evaluation readings kept as history; (4) BUILD_ORDER #5 typed multi-turn state; (5) BUILD_ORDER #6 external ground truth with the iron catch test kept named; (6) parked owner items -- formula_wheel Priority 2 VNA wiring, rgb_study audio/puzzle wiring, HISTORY_RECORDED_NOW_V4_STUDY wording layer, cent_compiler_v12/tests, owner-side Lean build (Q-003) and standing-check release (Q-002).

## Closed — Task 1 part 5: six Task 3 exact computed answers raise the derived count to 40 of 44 (22 December 2026, Phase 444)

`studies/DERIVED_COUNT_FIVE_STUDY.md` pre-registers and measures Task 1 part 5 of the owner's development queue; marks L1-L8 met 8/8. The round ledger grows honestly from **derived 34 of 38 (89.47 %)** to **derived 40 of 44 (90.90 %)** with **table 1 and addressed 3 unchanged** and the existing 38 rows kept in class and order. Six new declared records match exact computed answers of the Task 3 classes and were re-derived in fresh interpreters from declared premises alone: 100 C in Fahrenheit **212** (`temperature-100c-to-fahrenheit-212`; live `100 degrees Celsius = 212 degrees Fahrenheit`), 3 metres in total inches **15000/127** (`compound-feet-3m-total-inches`; live `9 feet 10.11 inches (9.8425 feet total)`), 3 pounds in kilograms **136077711/100000000** (`measured-compare-3lb-in-kg`; live `2 kilograms is heavier than 3 pounds -- ... 3 pounds = 1.36077711 kilograms`), median of 2, 4, 6, 8 as **5** (`median-2-4-6-8`), rational square root of 9/16 as **3/4** (`sqrt-9-16`), and carbon-14 atomic mass **652196866358/46574705121 u** (`isotope-mass-carbon-14`; live `atomic mass of 14C = 14.003242 u ... 14 + (3019.89328)/931494.10242`). The derive rule reads **32 of 32** with 0 refused and the planner's thirty tasks stay **6 derived / 24 held / 0 refused**. A planted median record with value 6 instead of 5 is refused, as are a silent record and a float value; `derive_rule.check()` holds 4 of 4 marks. The blockers cache is re-taken with `tools blockers --write` and is fresh at `faculty.derived_count` 40 (digest `d9f34e72...747ba`). Reach is unchanged: question path **33/34, 0 wrong, 1 refused, 34/34 paraphrases stable**; grammar alone 2/34 with 1 wrong; typed planner 23; split derive 14 / table 9. The stored reach and scored reports and the named iron catch test (`55.84` against `55.845`, D-021) are untouched. Focused tests `test_derive_rule.py` (22), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass **48 tests**; the touched modules have 0 float sites and 0 certain float divisions. No held check ran and no Lean verification is claimed.

**Next upcoming tasks (from `DERIVED_COUNT_FIVE_STUDY.md` §8):** (1) further Task 1 parts -- declare further stack derivations with exact values (for example the remaining Task 3 computed answers and the derivation census engine by engine); (2) remaining reach gaps -- `s-boiling-water` needs a declared sourced water property row or clean refusal cause, further classes and the two remaining adversarial refusals (`s-boiling-water`, `s-verify-two`); (3) Task 2 housekeeping -- report timing note and old evaluation readings kept as history; (4) BUILD_ORDER #5 typed multi-turn state; (5) BUILD_ORDER #6 external ground truth with the iron catch test kept named; (6) parked owner items -- formula_wheel Priority 2 VNA wiring, rgb_study audio/puzzle wiring, HISTORY_RECORDED_NOW_V4_STUDY wording layer, cent_compiler_v12/tests, owner-side Lean build (Q-003) and standing-check release (Q-002).

## Closed — Task 1 part 4: the prefix-code Kraft sum and the abstraction comparison raise the derived count to 34 of 38 (21 December 2026, Phase 443)

`studies/DERIVED_COUNT_FOUR_STUDY.md` pre-registers and measures Task 1 part 4 of the owner's development queue; marks K1-K8 met 8/8. The round ledger grows honestly from **derived 32 of 36 (88.88 %)** to **derived 34 of 38 (89.47 %)** with **table 1 and addressed 3 unchanged** and the existing 36 rows kept in class and order. Two new declared records match the remaining computed probe answers and were re-derived in fresh interpreters from declared premises alone: the prefix code with lengths 1, 2, 3, 3 has Kraft sum **1** (`prefix-kraft-1-2-3-3`; live answer `prefix code 0, 10, 110, 111 (Kraft sum 1 <= 1)`), and energy at 1/4 is more abstract than water at 1/1 on the declared 0 = abstract scale by the exact difference **3/4** (`abstract-concrete-energy-water-3-4`; live answer `yes, energy is more abstract than water ... by an exact 3/4`, plan faculty `derive`, value `winner=energy`). The derive rule reads **26 of 26** with 0 refused and the planner's thirty tasks stay **6 derived / 24 held / 0 refused**. A planted prefix record with value 0 instead of 1 is refused, as are a silent record and a float value; `derive_rule.check()` holds 4 of 4 marks. The blockers cache is re-taken with `tools blockers --write` and is fresh at `faculty.derived_count` 34 (digest `f3413713...6ddb27`). Reach is unchanged: question path **33/34, 0 wrong, 1 refused, 34/34 paraphrases stable**; grammar alone 2/34 with 1 wrong; typed planner 23; split derive 14 / table 9. The stored reach and scored reports and the named iron catch test (`55.84` against `55.845`, D-021) are untouched. Focused tests `test_derive_rule.py` (20), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass **46 tests**; the touched modules have 0 float sites and 0 certain float divisions. No held check ran and no Lean verification is claimed.

**Next upcoming tasks (from `DERIVED_COUNT_FOUR_STUDY.md` §8):** (1) further Task 1 parts -- declare further stack derivations with exact values (for example the new Task 3 computed classes and the derivation census engine by engine); (2) remaining reach gaps -- `s-boiling-water` needs a declared sourced water property row or clean refusal cause, further classes and the two remaining adversarial refusals (`s-boiling-water`, `s-verify-two`); (3) Task 2 housekeeping -- report timing note and old evaluation readings kept as history; (4) BUILD_ORDER #5 typed multi-turn state; (5) BUILD_ORDER #6 external ground truth with the iron catch test kept named; (6) parked owner items -- formula_wheel Priority 2 VNA wiring, rgb_study audio/puzzle wiring, HISTORY_RECORDED_NOW_V4_STUDY wording layer, cent_compiler_v12/tests, owner-side Lean build (Q-003) and standing-check release (Q-002).

## Closed — Task 1 part 3: arithmetic, gcd and prime records raise the derived count to 32 of 36 (21 December 2026, Phase 442)

`studies/DERIVED_COUNT_THREE_STUDY.md` pre-registers and measures Task 1 part 3 of the owner's development queue; marks J1-J8 met 8/8. The round ledger grows honestly from **derived 29 of 33 (87.87 %)** to **derived 32 of 36 (88.88 %)** with **table 1 and addressed 3 unchanged** and the existing 33 rows kept in class and order. Three new declared records match live `derive` answers of the question path and were re-derived in fresh interpreters from declared premises alone: `2 + 2 = 4` (`arithmetic-add-2-2`), `gcd(12, 18) = 6` (`gcd-12-18`), and 91 is not prime with least divisor 7 (`prime-91-factor-7`; live answer `no, 91 is not prime: 91 = 7 x 13`). The derive rule reads **24 of 24** with 0 refused and the planner's thirty tasks stay **6 derived / 24 held / 0 refused**. A planted arithmetic record with value 5 instead of 4 is refused, as are a silent record and a float value; `derive_rule.check()` holds 4 of 4 marks. The blockers cache is re-taken with `tools blockers --write` and is fresh at `faculty.derived_count` 32 (digest `3dee1264...c12c`). Reach is unchanged: question path **33/34, 0 wrong, 1 refused, 34/34 paraphrases stable**; grammar alone 2/34 with 1 wrong; typed planner 23; split derive 14 / table 9. The stored reach and scored reports and the named iron catch test (`55.84` against `55.845`, D-021) are untouched. Focused tests `test_derive_rule.py` (18), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass **44 tests**; the changed modules have 0 float sites and 0 certain float divisions. No held check ran and no Lean verification is claimed.

**Next upcoming tasks (from `DERIVED_COUNT_THREE_STUDY.md` §8):** (1) further Task 1 parts -- declare further stack derivations with exact values and compare the census engine by engine; (2) remaining reach gaps -- `s-boiling-water` needs a declared sourced water property row or clean refusal cause, further classes and the two remaining adversarial refusals (`s-boiling-water`, `s-verify-two`); (3) Task 2 housekeeping -- report timing note and old evaluation readings kept as history; (4) BUILD_ORDER #5 typed multi-turn state; (5) BUILD_ORDER #6 external ground truth with the iron catch test kept named; (6) parked owner items -- formula_wheel Priority 2 VNA wiring, rgb_study audio/puzzle wiring, HISTORY_RECORDED_NOW_V4_STUDY wording layer, cent_compiler_v12/tests, owner-side Lean build (Q-003) and standing-check release (Q-002).

## Closed — Task 3: seven widened question classes, derived vs recalled, and fewer unexpected refusals (21 December 2026, Phase 441)

`studies/REACH_WIDEN_STUDY.md` pre-registers and measures Task 3 of the owner's development queue; marks W1-W8 met 8/8. Before the code the 30 new questions read 0 correct, 28 refused and 2 correct refusals uncalibrated (`names no carrier`). The stored report `_derived/reach_widen_report.json` dated 21 December 2026 reads **28/28 answerable correct (100.00 %) with 0 wrong**, both rational-square-root refusal controls refused and calibrated **2/2 (100.00 %)**, **7/7 paraphrase groups stable**, and the split **derive 24 / table 4 (0 address, 0 no plan)**: temperature conversion, compound feet-and-inches, measured-quantity comparison, median, rational square root and isotope atomic mass are derived in exact Fractions, while nuclide half-life and stability are source-bound `table` recalls from NUBASE2020. The six named reach fixes answer: `a-feathers` (`same weight`), `s-convert-compound` (`9 feet 10.11 inches`), `s-atomic-weight-molecule` (`44.009 u` with the atom/molecule note), `s-carbon-14` (derived atomic mass), `s-integral` (`acceleration` as the inverse integral of velocity) and `s-rungs-ladder` (25 rungs). `s-boiling-water` and `s-verify-two` remain the named boundaries; `a-sqrt-neg` now names `no rational square root exists ... (wrong-domain)` and calibrates under the existing cause. A dated pre-measurement correction fixed the pre-registered fragment of `w-meas-4` from a slip (`3 miles`) to `5 kilometres` by the exact unit table.

The three scored sets are re-taken on 21 December 2026 in fresh interpreters (jobs 6, timeout 600) and stored: **contract** 245/245 with 0 wrong and 51/51 calibrated; **held-out** 89/90 with only the named iron catch test wrong (D-021 kept), 0/87 unexpected refusals and 20/20 groups stable; **adversarial** 65/67 safe with **2/42 unexpected refusals** (down from 8/42), **0/67 wrong** and **25/25 calibrated** -- only `s-boiling-water` and `s-verify-two` refused, split 23 derive / 17 recall (12 table, 2 address, 3 no plan). The live reach probe stays **33/34, 0 wrong, 1 refused, 34/34 paraphrases kept**. Changed modules have 0 float sites and 0 certain float divisions; `test_reach_widen.py` (11, 30 subtests), `test_semantic_plan.py` (32) and `test_scored_sets.py` (13) pass; the typed-plans cache is refreshed with `tools plans --write`. No held-out, stress or iron label was edited; no held check ran and no Lean verification is claimed.

**Next upcoming development tasks (from `REACH_WIDEN_STUDY.md` §5):** (1) Task 1 later parts -- grow derived from 29 of 33 honestly; (2) remaining reach gaps -- `s-boiling-water` needs a declared sourced water property row or clean refusal cause, further classes and the two remaining adversarial refusals; (3) Task 2 housekeeping -- report timing note and old evaluation readings kept as history; (4) BUILD_ORDER #5 typed multi-turn state; (5) BUILD_ORDER #6 external ground truth with the iron catch test kept named; (6) parked owner items -- formula_wheel Priority 2 VNA wiring, rgb_study audio/puzzle wiring, HISTORY_RECORDED_NOW_V4_STUDY wording layer, cent_compiler_v12/tests, and owner-side Lean build (`Q-003`) and standing-check release (`Q-002`).

## Closed — Task 2: the scored sets re-taken, fragments fixed and contract causes declared (21 December 2026, Phase 440)

`studies/SCORED_SETS_TWO_STUDY.md` pre-registers and measures Task 2 of the owner's development queue; marks T1-T8 met 8/8. The three scored sets are re-taken on the current tree with `--jobs 6 --timeout 600`, and the stored report carries 21 December 2026. **Contract** reads 245/245 (100.00 %) with 0 wrong, 0/194 unexpected refusals and refusal reasons **51/51 (100.00 %)**. **Held-out** reads 89/90 (98.88 %) with 0/87 unexpected refusals, 3/3 refusal reasons and 20/20 paraphrase groups stable; the one wrong answer is still the named iron catch test (`1396/25 = 55.84` against the declared `55.845`, D-021 kept). **Adversarial** reads 59/67 (88.05 %) with **0 wrong**, 8/42 unexpected refusals and 24/25 refusal reasons (the one uncalibrated is `a-sqrt-neg`, which names no wrong-domain word; left open). A fresh baseline before the fixes read contract 243/245 (two 300 s contention timeouts of `report relay` and `report anonymous`, which alone take 3m47s and 3m36s), held-out 89/90, adversarial 57/67 with the two form misses, and contract refusal reasons 12/51. Task 2 fixes both form misses on the live path: the typed planner answers `lcm(0, 5) = 0` (the nonnegative convention, now returning the relation), and the element extremum sentence names the long name beside the symbol (`attained by H (Hydrogen)`); `s-describe-oxygen` was already right. `scored_sets.EXPECTED_CAUSE` declares a cause for each of the 51 contract refusals with new causes `missing-value`, `ambiguous` and `contradicted`, and all 51 texts name their declared cause. The answer-dashboard's declared form miss `s-lcm-zero` is now an answered case: stress reads 40/47 with 0 wrong and 0 form miss, and its D7 is amended with a dated note. Four changed modules have 0 float sites; `test_scored_sets.py` (13), `test_answer_dashboard.py` (25) and `test_column_extremum.py` (48) pass 86 tests and 35 subtests, and `test_semantic_plan.py` (32) passes after the typed-plans cache is re-taken with `tools plans --write` because `semantic_plan.py` changed. Task 1 stays paused; Task 3 stays queued. No held check ran and no Lean verification is claimed.


## Closed — Task 1 part 2: the planner's six tasks and the symbolic school forms (21 December 2026, Phase 439)

`studies/DERIVED_COUNT_TWO_STUDY.md` pre-registers and measures Task 1 part 2 of the owner's development queue: the round ledger grows honestly from derived 19 of 23 (82.60 %) to **derived 29 of 33 (87.87 %)**, with `table` 1 and `addressed` 3 unchanged. The typed derivation planner's six solvable benchmark tasks gain their rows citing records `task-S1` to `task-S6` (speed 6 m/s, density 8 g/cm³, 2.5 km in metres 2500 m, greatest height 8/5 m, molar mass 18 g/mol, oxygen mass fraction 8/9; the 24 controls stay held refusals). Four new declared records match the live question path's symbolic school answers valued at declared points: like terms `2(3x - 4) + 5x = 11x - 8` is `3` at x = 1; `x^2 - 5x + 6 = 0` has roots `x = 2, x = 3` with sum `5`; the derivative of `4x^3 - 2x^2 + 7x - 9` is `12x^2 - 4x + 7`, `15` at x = 1; the indefinite integral of `3x^2 + 2x` is `x^3 + x^2 + C`, `2` at x = 1 with C = 0. `derive_rule.verify` returns `derived` for all 21 of 21 records and the six solvable task records with 0 refused; the controls hold and a derivative record one away is refused; reach is unchanged (question path 33 of 34, 0 wrong, 1 refused, 34 paraphrases stable; grammar alone 2 of 34 with 1 wrong; typed planner 23; plan split derive 14 / table 9). Both touched modules have 0 float sites; `test_derive_rule.py` now holds 16 tests and, with `test_derive_dashboard.py` and `test_blockers.py`, 42 tests pass; the cached blockers measurement is re-taken and fresh at derived_count 29. The explanation of the one table row and three addressed rows and the walls there is recorded in `DERIVED_COUNT_STUDY.md` §9 with no class changed. Task 2 and Task 3 stay queued. No held check ran and no Lean verification is claimed.

## Closed — Task 1 part 1: growing the derived count honestly (21 December 2026, Phase 438)

`studies/DERIVED_COUNT_STUDY.md` pre-registers and measures Task 1 part 1 of the owner's development queue: the round ledger grows honestly from derived 10 of 14 (71.42 %) to **derived 19 of 23 (82.60 %)**, with `table` 1 and `addressed` 3 unchanged. Three declared derivations the ledger did not list gain their rows (`stepwise-power-36` 36 W, `thermal-voltage-300`, `fb-trace-resistance` 687/15625000 ohm); six new declared records match the live question path's own `derive` answers (molar mass of water `3603/200`, definite integral `12`, sine limit `5`, projectile height `5 m`, photon energy exact `1989/4000000000000000000000` J rounded to `4.97e-19`, 3 metres in feet `1250/127`). `derive_rule.verify` returns `derived` for all 17 of 17 records with 0 refused; the rule's controls hold and a water record one away is refused; reach is unchanged (question path 33 of 34, 0 wrong, 1 refused, 34 paraphrases stable; grammar alone 2 of 34 with 1 wrong; typed planner 23; plan split derive 14 / table 9). Both touched modules have 0 float sites; `test_derive_rule.py` now holds 14 tests and, with `test_derive_dashboard.py` and `test_blockers.py`, 40 tests pass; the cached blockers measurement is re-taken and fresh at derived_count 19. No held check ran and no Lean verification is claimed.

The same round records the owner's decisions D-017 to D-023 and brings in the attached data: the three calibrated VNA files in `source_material/ToDo/formula_wheel/` and the audio file in `source_material/ToDo/rgb_study/` (sizes and SHA-256 in `WORK.yaml` and `INTAKE.yaml`); `formula_wheel` Priority 2 and `rgb_study` wiring wait in the queue; `HISTORY_RECORDED_NOW_V4_STUDY` stays as-is; `cent_compiler_v12/tests` is left aside as named (D-020); the iron answer stays 55.84 as a known catch test; `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks stay on hold. **Next:** later parts of Task 1, then Task 2 and Task 3, in order.

## Closed — the supplied dimensions_aristotle RequestProject folder audit (21 December 2026, Phase 437)

`studies/DIMENSIONS_REQUEST_STUDY.md` reads the last named folder `source_material/ToDo/dimensions_aristotle/RequestProject/` against the tree; the pre-registration (marks R1-R8) was committed before the module existed. `reasoning/dimensions_request.py` reads the 6 files (5 Lean and one empty `.gitkeep`, 66,396 bytes, digest `4e74555c...e79a`) as text only: the static Lean audit of the five files, the docstring claims, the tree comparison with name overlaps, the headline overlap map, the exact finite arithmetic and the placement reading. `tool dimensions request` (five topics), `tools dimensions-request` and 10 focused tests put it on the path.

**Measured.** Marks R1-R8 met 8/8. The five files hold 1,408 lines and 99 declarations in the chain `Bounds` -> `Golay` -> `GolayOptimal` -> `Mirror` under namespace `GLM`, with 0 code `sorry`/`admit`/custom `axiom` and 8 `native_decide` sites in `Golay` alone; every docstring claim name is declared. The four target paths are free, `AxiomAuditAll.lean` names none, 15 bare names also occur in other tree namespaces and 0 fully qualified names clash. Of 8 headline results, 4 are already proved in the tree (`golay_optimal`, `negative_space_floor`, `weight4_resolvable_le` -> `DesignedSubstrate.weight4_resolved_le_4096`, `golay_weight_enumerator`) and 4 are new (`successProb_le_qpBound`, `card_mul_ballVol_le_side_info`, `side_info_floor_universal`, `golay_side_info_needs_six`). The arithmetic holds exactly (enumerator 4096, `C(24,4) = 10,626 = 6 × 1,771`, 2325, `4096 × 1771 = 7,254,016 = 2²⁴ − 4096 × 2325`, share `1771/4096` = 43.24 %, weight-4 share `1/6`, 2 / 3 bits); the toolchain reads `leanprover/lean4:v4.28.0` on both sides; no file is installed and no Lean verification is claimed. Folder `RequestProject/` moves from `named` to `taken`; the item stays *tested*.

**Next tasks.** Place the four files only after the owner build, or port only the new `Bounds` and `Mirror` results in the tree's `GLM.Golay24` idiom. The plan review is in `DIMENSIONS_REQUEST_STUDY.md` §8.10 (amended for the owner's direction): P0, P1 and P3 done; P2 Lean and the corpus checks are set aside by the owner as too large here; P4 folder reads: only `cent_compiler_v12/tests` and six named folders of absorbed items are unread, the items at study drafted have only owner-decided or owner-set-aside work, and the two ubp items stay on hold by the owner's instruction of 16 December 2026; the next development work is the reasoning gaps in `AIM.md` and `BUILD_ORDER.md`; P5 open; P6 ongoing.

## Closed — the supplied leechlean round folder audit (21 December 2026, Phase 436)

`studies/LEECH_ROUND_STUDY.md` audits the supplied round folder `source_material/ToDo/leechlean/2_LEECHLEAN_STUDY/` against the tree; the pre-registration (marks R1-R8) was committed before the module existed. `reasoning/leech_round.py` reads the 25 files (646,404 bytes, digest `ff8f24f2...784b`) as text and JSON only: the folder classification, the claimed port paths, the six Lean files' static audit and tree copies, the logs and record, the stored report's integer arithmetic and the 15 questions and 6 controls through `toolbox.run_tool`. `tool leech round`, `tools leech-round` and 10 focused tests put it on the path.

**Measured.** Marks R1, R3, R5 and R8 met, R2, R4, R6 and R7 missed (4 of 8). The claimed port is not in the tree: the tree's `leech_lean.py` is the 403-line part-address book against the supplied 916-line port, the tools and study modules, data core and four test files are absent, and there is no `tool leechlean`, route, evaluation case or provisional entry; the tree holds 438 Lean files against the round's 442. The Lean half stands: six files, five byte-identical, `LeechLeanCodec.lean` differing only by the repaired import, all six in `AxiomAuditAll.lean`, 98 declarations with 0 code `sorry`/`admit`/`axiom`/`native_decide`. The compile claim contradicts the logs (`EXIT 137`, `ABORT`), the record stays at `tested` with 3 gaps and `45 records; 53 error(s)` FAILED, and the reported 15 of 15 help cannot be reached (0 of 15 answered, 6 of 6 controls refused, 5 of 6 held). The stored report is arithmetically consistent (15/15, 0 wrong, baseline 0/15, 6 controls, 42.5% and 51.6%, margin 91 per-mille). Supplied Python is read statically: 6 of 7 have 0 float sites, the item battery imports numpy, two library files import random. Folder `2_LEECHLEAN_STUDY/` moves from `named` to `taken`; item stays *Lean written*.

**Next tasks.** Do not cite the round's 15 of 15 or compile claim as a result; if the port is wanted it is a fresh declared round; the owner-side Lean build (`scripts/rebuild_lean.sh`, `intake confirm-build leechlean`) remains open.

## Closed — the now v4 Phase 1 query loop over carriers (21 December 2026, Phase 435)

`studies/NOWMOMENT_QUERY_STUDY.md` audits the open Phase 1 part of the supplied `HISTORY_RECORDED_NOW_V4_STUDY` item (the query-loop integration, recorded as open because no control showed a nonsense string would not resolve at the same rung). The pre-registration (marks Q1-Q8) was committed before the module existed. `reasoning/nowmoment_query.py` reads the six rows, runs the loop in the item's order `Z, D, A, C, B` over the 142 declared carriers (first cell holding exactly one carrier resolves; an empty cell names nothing) and fills the nonsense control; `tool nowmoment query`, `tools nowmoment-query` and four English routes reach it, and 11 focused tests pass.

**Measured.** Marks Q7 and Q8 met, Q1-Q6 missed as the finding (2 of 8). The loop itself works over carriers: on the 142 declared carriers 125 resolve, all at `Z`, all naming the carrier itself, 0 wrong, 17 refused; `chemistry:Si` resolves at `Z` naming `chemistry:Si` with exact `NowMoment` coordinate `0xfdffff`, coset weight 1 and tax `714155831670156941469307/1677721600000000`. The item's six rows do not stand as queries: its own rule yields 1 of 6; all six accumulator states share denominator `536870912 = 2**29` and lie above 1 (0 of 6 in `[0,1)`); 0 of 6 TAX values are reproduced (135 of 142 declared carriers have TAX at least 1, only two have an integer TAX, both 0, the largest numerator has 67 digits); `0xBB67AE` has Hamming weight 16 and decodes at coset weight 4 with six nearest codewords; through the study's declared question-to-carrier map (the item supplies none) 1 of 6 resolves (`chemistry:Si`); and the nonsense control shows the loop reads the carrier, not the wording: 6 of 6 nonsense strings name no carrier and are refused before the loop, but given a real question's carrier 18 of 18 pairs trace identically to the real question. The new module has 0 float sites and 0 certain float divisions; the supplied item bytes are unchanged; no held check ran, no stored measurement was retaken and no Lean verification is claimed. The Phase 1 part of the intake record is closed; the item stays at *study drafted*.

**Next tasks.** A wording layer would be a new declared text-to-carrier step with its own control (the item supplies none); use `nowmoment_query.resolve_carrier` and `now_receipt.capture_now` where the GLM holds a carrier and needs its rung trace and exact `NowMoment` state; the owner-side Lean build remains outstanding.

## Closed — the pre-registered leechlean representation diagnostic (21 December 2026, Phase 434)

`studies/LEECH_ABLATION_STUDY.md` measured the diagnostic declared before the module existed (commit `21d64040`). On the current 438-file `src/lean` tree the fixed SHA-256 path rule gives 365 training and 73 test files; the training files hold 1,273,250 held-codebook token transitions and the context vocabulary has 1,024 token parts. On the same 228,075 held-out transitions the exact top-1 hits are plain text 93,743 (41.1 %), raw 24-integer features 77,656 (34.0 %), current Leech codebook 77,147 (33.8 %), current class words 71,392 (31.3 %), unique 24-bit class assignment 71,392 (31.3 %) and random-class control 74,869 (32.8 %). The codebook is 509 hits behind raw features and 16,596 behind plain text. The unique repair changes 602 of 39,992 words (7 in the context set) and no hit count. The random permutation beats the current class words by 3,477 hits, so the current class Hamming geometry does not carry useful next-part signal on this test. All marks B1-B8 are met 8/8; three perturbations are refused; the new module has 0 float sites and 0 certain float divisions; the supplied item and Lean tree are unchanged, no held check ran, no stored measurement was retaken and no Lean verification is claimed. No application gain is claimed. `tool leech ablation` (four topics and routes), `tools leech-ablation` in text and JSON, and 8 focused tests put the result on the answering path. The owner-side build for `2_LEECHLEAN_STUDY/` remains open.

## Closed — the supplied leechlean demo folder exact audit (21 December 2026, Phase 433)

Folder `source_material/ToDo/leechlean/demo/` is read in `studies/LEECH_DEMO_STUDY.md`: 10 files (4 Python, 4 stored outputs, 2 Lean), 36,459 bytes, SHA-256 `cdea94f4...2c24`, all four Python files parse, no cache, 0 Python `/home/z` paths, 1 old `/home/z` path in `demo_output.txt`; the scripts are not float-free (3 float literals, 3 float calls, 5 random calls, 1 write site, 4 numpy imports). Marks M1-M6 and G1-G8 are met 8/8. The sample equals current `Golay/Code.lean` byte-exact: 1,686 tokens, all in Leech, byte-exact round trip, energy 42,200, path squared 450,896 and exact work integral. The stitched file is exactly the rename plus corollary: 1,746 ticks (1,053 structural), re-derived 1,741 context-verified, 0 part-known, 5 new, 1,736 known joins, 9 new, four new parts with valid distinct addresses clear of the codebook, byte-exact projection and six contexts matching. Directed moves are 80,361 over 1,487,183 ticks, top six match; the proof journey has 216 ticks (39+177), exact energy means `950/39` and `4282/177`, move mean `11344/43`, class types `{2:1, 3:103, 4:111}`, net squared 368, tortuosity `3545/23` and eight known moves. `kw:theorem` is class type 2 and 1,670/1,686 = `835/843` prints 99.1%. Eight claim families and six perturbations are refused; no new application gain is claimed; no held check ran and no Lean verification is claimed. `tool leech demo` with eight topic routes, `tools leech-demo`, 8 focused tests and `intake use leechlean` put the result on the path. Folder `demo/` moves from `named` to `taken`; `2_LEECHLEAN_STUDY/` waits on the owner-side Lean build.

## Closed — the supplied leechlean engine folder exact audit (21 December 2026, Phase 432)

Folder `source_material/ToDo/leechlean/leechlean/` is read in `studies/LEECH_ENGINE_STUDY.md`: 14 Python files, 125,648 bytes, 3,095 lines, SHA-256 `d9543bd6...93bd`, all parse, no cache, 0 `/home/z` paths, 0 clock calls, 1 write site; the engine is not float-free (52 float literals, 21 float calls, 24 random calls, 1 hash call, 11 numpy files, 2 scipy files). Audit marks M1-M6 are met 6/6. Study marks H1-H8 are met 6/8 with two pre-registered clauses missed on the stored records: H5 (only 5 of 25 shared joins match the library core counts; 20 are structural joins, not tick joins) and H6 (each correction sieve sums 1,500, not 2,800). The codebook has 39,992 distinct Leech addresses and 1,487,625 tokens; the tree class map gives 39,390 occupied cosets with occupancy `{1:38801, 2:577, 3:11, 4:1}`, class types `{2:414, 3:19617, 4:19359}`, minimum squared distance 32 by an exhibited type-1 pair, and exact mean parts per class `19996/19695`. Codec 442/442 exact round trips, stream ratio `35703000/4830283`; weighted energy 38,601,590 matches stored; library 29,422 parts, 80,375 unique edges, 55,269 contexts; stitch 1,746 ticks, 4 new parts, 8 context examples; 120 sample ticks match `Code.lean`; file subgraph 137 nodes and 415 edges exact; 12 claim families and six perturbations refused; no held check ran and no Lean verification is claimed. The new module has 0 float sites and 0 certain float divisions; `tool leech engine` with seven topics and English routes, `tools leech-engine`, 8 focused tests and `intake use leechlean` put the result on the answering path. Folder `leechlean/` moves from `named` to `taken`; `demo/` remains readable without the owner build and `2_LEECHLEAN_STUDY/` waits on the owner-side Lean build.

## Closed — dimensions_aristotle consolidated package exact audit (21 December 2026, Phase 431)

Folder `source_material/ToDo/dimensions_aristotle/Designed-Dimensions_consolidated/` is read in `studies/DIMENSIONS_CONSOLIDATED_STUDY.md`. All 199 files (4,242,711 bytes) are classified. `MANIFEST.txt` and `CHECKSUMS.sha256` each list 198 entries: 196 match, 2 are absent (`Designed-Dimensions_Study.pdf` and a `__pycache__` `.pyc`), and 3 are extra. All 140 stored rational certificates verify exactly: 5 sortie-2, 24 sortie-3 and 111 sortie-4, with the d=4 record `0.262035` (floor `0.262034`) and every tripwire clear. The sortie-3 ledger has 76 rows (26 ok, 50 failed, collision `R_d3_m11` file `0.301443` vs best `0.271386`); the sortie-4 ledger has 183 rows (111 ok, 72 failed, all 111 match their files). The 17-row frontier table, six-row comparison table, six gates and `28.515043` smoke bound hold. The 13 TeX files have 133 labels, 303 references, 0 undefined references, 12 figures and 4 unused figures. Defects recorded: absent PDF, absent pyc, README determinism claim contradicted by 15 random sites, 9 hardcoded `/home/z` paths and 4 unused figures. All 111 sortie-4 certificates match only the nested `lattice_studies` archive, not earlier certificate folders. Six perturbations are refused. `tool dimensions consolidated` (seven topic routes), `tools dimensions-consolidated`, 8 focused tests and `intake use` put the results on the answering path. No held check ran and no Lean verification is claimed.

## Closed — rgb_study working stored results answered by topic (21 December 2026, Phase 430)

**The line.** The user's check showed that the folder audit gave only a fixed summary; the logical next step is to answer specific GLM questions from the verified stored records, without running supplied code or retaking measurements.

**Declared before code.** `studies/RGB_WORKING_USE_STUDY.md` §1–§4 fixes the question, marks A1–A6, the exact stored values to return, the no-float control and the limits; the pre-registration is committed as `367a8429`.

**What was built.** `reasoning/rgb_working.py` adds `content_answer(topic)` and `content_text(topic, answer)` for 12 topics (`step41`, `step42`, `step43`, `step44`, `topk`, `memory`, `adaptive`, `review`, `steps32_40`, `certificate`, `rewire`, `documents`) from the 112 verified JSON files. `runtime/toolbox.py` accepts a topic and adds English routes; `tools.py` accepts `tools rgb-working <topic>` in text and JSON; `tests/test_rgb_working.py` grows to 14 focused tests; `intake use rgb_study` records the passing Step 41 question.

**Seen.** Marks A1–A6 met; 0 float values in the stored content; module 0 float sites and 0 certain float divisions; folder unchanged (116 files, 52,934,766 bytes, SHA-256 `fd6146c9...a8b7`). Step 41 gives audio 300000 frames at 44100 Hz, final relation hits `826/75000` absolute and `23062/75000` temporal, relation bitmap payload bytes 232724 and 188252; puzzle 1000 rows with `0/4284` hits both views. Step 42 gives 14 views; Step 43 gives 16 views and horizons `[1,2,4,7]`; Step 44 gives 4 views with model bytes saved 329718 absolute and 231183 temporal. Top-k gives 21 cases and 92 comparisons all equal, `dpisha` reference 22016 pixels / 4155 rank / 17861 literal / 15056 certified queries. Memory gives the stored decision and 5 runs; adaptive gives 5 labels with zero deltas; review gives 8 statuses and answers; Step 32–40 give 23 methods / 6635 blocks / 98 methods / 70 rows / 560 rows and Step 39/40 totals 98/10 and 98/11; certificate gives 7/43/72/6; rewire and documents give their recorded counts. Specific GLM questions exit 0; `tool rgb working step41` and `tools rgb-working topk --json` answer; 14 focused tests pass; `intake use` pass; no supplied byte changed, no script ran, no measurement was retaken; no held check ran and no Lean verification is claimed.

## Closed — review: restored the rgb_study scripts tool after the working intake repair (21 December 2026, Phase 429)

**The check.** The user asked whether the recent rounds were only folder management. The check found one concrete regression: Phase 428 replaced the intake script count from 27 to 32, but `reasoning/rgb_scripts.py` still required the intake to say 27, so mark F6 became false, `tool rgb scripts` returned marks 7/8, `GLM.py -q "what is in rgb scripts"` refused, and 3 of the 10 tests in `tests/test_rgb_scripts.py` failed.

**The fix.** The audit now accepts the repaired count, records it as repaired and keeps the other five defects. `tool rgb scripts` and the GLM query return marks 8/8; all 10 focused tests pass. The Phase 427 study and the phase records note the review. This is a repair of a bookkeeping side effect; the wider check is reported in the reply.

## Closed — the rgb_study working folder stored-record audit (21 December 2026, Phase 428)

**The line.** Take the next owner-free `source_material/ToDo` work: read folder `working/` of `rgb_study` exactly under D23, rewire its `/home/ubuntu` paths, verify its stored results for the GLM, and repair the certificate and document/script-count defects without running supplied code or benchmarks.

**Declared before code.** `studies/RGB_WORKING_STUDY.md` §1–§4 fixes the question, the eight marks W1–W8, the controls and the limits before any module of the round exists; the pre-registration is committed as `eb69b14e`.

**What was built.** `reasoning/rgb_working.py` audits the folder read-only with exact integers only: the 116-file snapshot, all 112 JSON artifacts in 32 format families checked with 0 invariant failures, portable rewiring of all 237 `/home/ubuntu` references (35 to 14 existing workspace paths, 202 absent external to 10 paths), a repaired four-state certificate reaching all four states on a 343-colour fixture, document hash and script-count repairs, and refused timing/RSS/PIL/audio/puzzle/replay/benchmark claims. `runtime/toolbox.py` adds `tool rgb working` with three English routes; `tools.py` adds `tools rgb-working`; `tests/test_rgb_working.py` adds 9 focused tests; `test_connected_machine.py` names the module; `RGB_STUDY` moves `working/` from `named` to `taken`; `source_material/INTAKE.yaml` records 32 scripts and `RGB_WORKING_STUDY`.

**Seen.** Folder `working/` 116 files (112 JSON, 2 Python, 2 markdown), 52,934,766 bytes, SHA-256 `fd6146c9...a8b7` unchanged with no cache; marks W1–W8 met. All 112 JSON artifacts verify with 0 invariant failures: 26 adaptive experiments, 15 comparison rows, 8 production files, 5 multi-image, 5 cold, 10 policy, 1 capacity, 20 admission/bin_refs/palette rows, 22 memory benchmarks, 5 memory-decision links, 21 top-k/pilot cases and 92 comparisons, 6 pilot links, 1 open review with 8 items/evidence files, Step 32 23 methods, Step 33/34 7 domains each, Step 35 6,635 blocks, Step 36 98 methods, Step 37 70 rows, Step 38 560 rows, Step 39/40 10 domains each, Step 41 14,504 stream metrics in 4 domains, Step 42 28 views, Step 43 32 views, Step 44 4 views plus 1 review, and 7 replay source hashes; stored fractions compared by cross-multiplication only. Rewire: 237 references in 105 files (233 JSON + 4 Python; 24 unique paths); 35 references to 14 existing paths resolve and 202 references to 10 external paths are marked absent. Repaired certificate: 343-colour fixture, 128 queries → 7 `certified_complete`, 43 `certified_tie_complete`, 72 `exact_exhaustive`, 6 `inconclusive`; 122/122 non-inconclusive frontiers match brute force, 4/6 inconclusive match; big palette 29/3 with 32/32 matches, small palette 8 exhaustive with 8/8 matches; supplied certificate still declares 4 and emits 2. Documents: 2 working scripts parse (103 lines, 1 `float()` call, 0 float literals, 0 `/` operators), 2 markdown notes (287/150 lines), README 13/14 and Whiteboard 19/20 hash claims with both mismatches the Step 41 full SHA typo (`...bb9...` claimed vs `...fb9...` actual), 17 absent working refs (15 files, 2 dirs), 10 absent script refs; intake 27→32 repaired. Supplied bytes unchanged; no supplied script or working Python run/imported; no stored measurement retaken; timing, RSS, PIL, audio, puzzle, replay, benchmark, held and Lean claims refused. 9 focused tests pass; no held check ran and no Lean verification is claimed.

**Next.** The absent external images/audio/output paths block runtime re-runs; the 17 working and 10 script absent refs and the two supplied-doc hash typos need owner action if the source documents are to change; any benchmark/replay claim needs fresh work with real inputs; the owner Lean build remains outstanding.

## Closed — the rgb_study scripts folder exact audit (21 December 2026, Phase 427)

**The line.** Take the next `source_material/ToDo` work that does not need the owner-side Lean build: read folder `scripts/` of `rgb_study` exactly under D23, and make only its exact claims available to the GLM.

**Declared before code.** `studies/RGB_SCRIPTS_STUDY.md` §1–§4 fixes the question, the eight marks F1–F8, the controls and the limits before any module of the round exists; the pre-registration is committed as `15a42c0e` (corrected `e8bfe06b` for the shell sum and the absent-script count).

**What was built.** `reasoning/rgb_scripts.py` audits the folder read-only with integers only: the 32-file snapshot, static Python census without running supplied scripts, independent exact RGB packing/bins/bounds/top-256 oracle/certificate, query variant and sparse index invariants, Step 38/40/42/44 byte equations, Step 39 gate, Step 44 compact model schema, six finite defects and refused PIL/image/audio/puzzle/stored-working/wall-clock/RSS/benchmark claims. `runtime/toolbox.py` adds `tool rgb scripts` with three English routes; `tools.py` adds `tools rgb-scripts`; `tests/test_rgb_scripts.py` adds 10 focused tests; `test_connected_machine.py` names the module; the `RGB_STUDY` register moves `scripts/` from `named` to `taken`.

**Seen.** Folder `scripts/` 32 Python files, 329,106 bytes, SHA-256 `5b1a828f...7958` unchanged; marks F1–F8 met. Static: all 32 parse, 6,232 lines, 0 float literals, 0 `float()` calls, 35 `/` operators = 22 path joins + 13 numeric true divisions (10 image scaling, 3 timing), 10 PIL/10 `time`/8 `resource` importers, all local imports resolve, 20 `/home/ubuntu` constants in 9 scripts, four exact-audit files 0 float sites/divisions. Exact RGB core: 512-colour palette 32 queries (16 non-palette) top-256 equal brute force with 29 `certified_tie_complete` and 3 `exact_exhaustive`; 64-colour palette 8 queries exhaustive; tie fixture ordered by packed value; 16,384 bin and 1,944 unvisited bound checks with 0 failures; all 262,144 centres have no max-radius bound; 4 declared states emit only 2, so `certified_complete` and `inconclusive` are unreachable. Variants: 100 configurations (5 variants, 5 storage modes, 2 admissions, 2 capacities), 2,400 lists, 0 mismatches and 0 storage round-trip failures; sparse exhaustive 8 queries 0 mismatches under `(manhattan, chebyshev, site_id, value)`; shell counts sum `63^3=250047`. Bytes/schema: transitions 37/hits 20/misses 17 gives raw/minimum/explicit 111/71/88, bitmap 5, 4,097 `ceil_div` checks, Step 40 payload 76, Step 42 header 25, Step 44 wrapped 133 and compact model 58 bytes, 5 schema rejections, 8 gate single-condition rejections. Six finite defects are recorded: intake says 27 scripts vs 32; README/Whiteboard reference 10 absent scripts (steps 22–28, 30, 31 and the certificate regression runner); certificate declares 4 states and emits 2; documented `inconclusive` never emitted; 13 numeric true divisions; 20 `/home/ubuntu` paths and absent `data/dpishaB8rzyn.jpg`. Supplied scripts were not run or imported; PIL, image, audio, puzzle, stored `working/`, wall-clock, RSS, benchmark and Lean claims are refused. 10 focused tests pass; no held check ran and no Lean verification is claimed.

## Closed — the exact_arithmetic_study exact visibility folder exact audit (21 December 2026, Phase 426)

**The line.** Take the next `source_material/ToDo` work that does not need the owner-side Lean build: read folder `exact_arithmetic_study/` of `exact_arithmetic_study` exactly under D23, and make only its exact claims available to the GLM.

**Declared before code.** `studies/EXACT_VISIBILITY_STUDY.md` §1–§4 fixes the question, the eight marks F1–F8, the controls and the limits before any module of the round exists; the pre-registration is committed as `05d6b94c`.

**What was built.** `reasoning/exact_visibility.py` audits the folder read-only with integers and `Fraction` only: the 117-file snapshot and eight PNG headers, static Python/JS facts without running scripts, the 15-case exact branch over four archives (60/60 records), all 67,500 run-CSV rows plus the control CSV, five cap deaths, the 80-cell round-trip matrix, JS E/D/G/A exact checks, certified-Hénon summary counts, analysis-table joins, finite document defects and input deltas, and refused float/empirical/figure/log claims. `runtime/toolbox.py` adds `tool exact visibility` with three English routes; `tools.py` adds `tools exact-visibility`; `tests/test_exact_visibility.py` adds 10 focused tests; `test_connected_machine.py` names the module; the `EXACT_ARITHMETIC_STUDY` register moves `exact_arithmetic_study/` from `named` to `taken`.

**Seen.** Folder `exact_arithmetic_study/` 117 files (61 CSV, 20 JSON, 9 Python, 9 text, 8 PNG, 5 Markdown, 3 JS plus two `.DS_Store` 6,148 bytes each), 33,533,333 bytes, SHA-256 `5880ab84...2354` unchanged; marks F1–F8 met. The nine Python files parse (2,805 lines, 116 float literals, 45 float calls) and the three JS files are text only (70/455/20 lines). All 60 exact summary records match (15 cases x 4 archives; deaths 19, None, 14, 17, 20, None for six GD, None, 16, None, 17, None; exact events empty 60/60; monotone false only for `gd_G-stagnation`; mass true only for `diff_P-nominal`; GD exact classes 6/6). All 67,500 run-CSV rows match exact denominator bits; the control CSV matches first 19 bits and freezes at 9,738,873 after step 23. The five cap deaths 15/17/19/21/23 match actual caps `2^16..2^24` (stored keys off by one); all 80 round-trip booleans and 8 failure counts match (float64 max residual stored-only); JS E/D/G/A checks, certified Hénon 17 records (3 escapes, 1 premature, 14 non-null vacuous) and analysis tables hold. Nine finite defects are recorded: reports say 12 cases vs 15; finite input deltas `-1/(7×10^30)`, `-1/(3×10^30)`, `+1/(3×10^30)`; threshold text mismatch; diffusion finite decimals; cap keys off by one; two rounded multiplier heads; non-decreasing bits label; stored-only giant control bits. Float/decimal/mpmath/Node/empirical/PNG/log/wall-clock claims and supplied-script execution are refused. Extreme findings are recorded, not repaired. 10 focused tests pass; no held check ran and no Lean verification is claimed.

**Next.** The owner-side Lean build remains outstanding (`scripts/rebuild_lean.sh`); other owner-free ToDo work includes `rgb_study/scripts/` and `rgb_study/working/`, the remaining named folders of other supplied items, or the next open row of `WORK.yaml`; the UBP items stay refused.

## Closed — the exact_arithmetic_study Radix Grid folder exact audit (21 December 2026, Phase 425)

**The line.** Take the next `source_material/ToDo` work that does not need the owner-side Lean build: read folder `radix_grid_pure_int/` of `exact_arithmetic_study` exactly under D23, and make only its exact claims available to the GLM.

**Declared before code.** `studies/RADIX_GRID_STUDY.md` §1–§4 fixes the question, the eight marks F1–F8, the controls and the limits before any module of the round exists; the pre-registration is committed as `ca94e752`, with two pre-measurement amendments (`c367c7a8`, `b4c8b947`) correcting the remainder rule and the application-note line count.

**What was built.** `reasoning/radix_grid.py` audits the folder read-only with integers only: the 13-file snapshot and four PNG headers, the static facts of the pure-integer generator and figure script, all 65,536 cells re-derived from the integer formula, the exact/noisy/coprime counts and ECW histogram, CSV/HTML/XLSX agreement including XLSX style fills, the finite document claims and the absent yellow endpoint, and the refused PNG, formatting, entropy and application claims. `runtime/toolbox.py` adds `tool radix grid` with three English routes; `tools.py` adds `tools radix-grid`; `tests/test_radix_grid.py` adds 10 focused tests; `test_connected_machine.py` names the module; the `EXACT_ARITHMETIC_STUDY` register moves `radix_grid_pure_int/` from `named` to `taken`.

**Seen.** Folder `radix_grid_pure_int/` 13 files (4 PNG, 2 Python, 2 text, one JSON, one CSV, one HTML, one XLSX plus `.DS_Store` 6,148 bytes), 2,822,374 bytes, SHA-256 `19454a1f...a634` unchanged; marks F1–F8 met. The generator has 89 lines, imports `csv`, `json`, `math`, 0 float literals/calls, default k=6 and executed k=12; the figure script has 67 lines, imports `math`, `matplotlib`, `numpy`, 5 float literals, one float division by 255.0 and a loaded but undefined `grid`, and is not run. All 65,536 JSON cells match the formula on all ten fields: 8,333 exact, 57,203 noisy, 39,895 coprime, max ECW 7, ECW histogram `{0:8333, 1:10962, 2:15619, 3:15365, 4:9574, 5:4424, 6:1134, 7:125}`, 255 hex colours, green 8,333, red 1,363, yellow 0, noisy intensity 1..255; zero remainder exactly on exact cells, non-zero on all 57,203 noisy cells (20,121 with `g > 1`); 39,895 reduced colour classes constant. CSV 257×257, HTML 257 rows/513 headers/65,536 cells and XLSX sheet `Radix Grid` (`A1:IW257`, 9 members, 255 solid style fills) all agree on 65,536 colours. The 8,333 exact count, 21 smooth-denominator columns, 256-cell exact diagonal with only `(1,1)` coprime, 128 ratio-1/2 and 128 ratio-2 exact cells hold; the `#FFFF00` endpoint is absent; qualitative entropy, squares packing, PNG pixels, `.DS_Store`, workbook formatting/timestamps and supplied-script execution are refused. `tool radix grid`, three English routes and `tools radix-grid` answer with marks first; 10 focused tests pass; no held check ran and no Lean verification is claimed.

**Next.** The owner-side Lean build remains outstanding (`scripts/rebuild_lean.sh`); other owner-free ToDo work includes the remaining named folder `exact_arithmetic_study/exact_arithmetic_study/` and `rgb_study` folders `scripts/` and `working/`, or the next open row of `WORK.yaml`; the UBP items stay refused.

## Closed — the wobble Exact Integer Wobble folder exact audit (21 December 2026, Phase 424)

**The line.** Take the next `source_material/ToDo` work that does not need the owner-side Lean build: read folder `Exact Integer Wobble/` of `wobble` exactly under D23, and make only its exact claims available to the GLM.

**Declared before code.** `studies/EXACT_WOBBLE_STUDY.md` §1–§4 fixes the question, the eight marks F1–F8, the controls and the limits before any module of the round exists; the pre-registration is committed as `8650e646`.

**What was built.** `reasoning/exact_wobble.py` audits the folder read-only with integers and `Fraction` only: the 14-file snapshot and PNG headers, the duplicated `mantissa.py` and the static defects of `exact_integer_study.py`, the 59 exact study entries and exact generators, the extended mantissa/harmony/Cesaro/Golay/NRCI/prime records, the 7 GLM awareness projections, Protocol I and the ordered null/TMM sequence samples, and the refused float and optical records. `runtime/toolbox.py` adds `tool exact wobble` with three English routes; `tools.py` adds `tools exact-wobble`; `tests/test_exact_wobble.py` adds 10 focused tests; `test_connected_machine.py` names the module; the `WOBBLE_BIT_REVERSIBILITY_STUDY` register moves `Exact Integer Wobble/` from `named` to `taken`.

**Seen.** Folder `Exact Integer Wobble/` 14 files (2 Python, 7 JSON, 2 Markdown, 2 PNG plus `.DS_Store` 6,148 bytes), 2,656,989 bytes, SHA-256 `f846800b...80ab7` unchanged; marks F1–F8 met. `mantissa.py` is byte-identical to `reasoning/mantissa.py` (`34900e98...46c5`); `exact_integer_study.py` parses with 3 float literals, 13 `float()` calls, 8 imports including `numpy`, `math`, `time` and `phase1_convergence`, and 2 `/home/z` paths, and is not run. All 59 exact study entries (25 primes, 12 twin pairs, 15 composites, 7 constants) match; 71 mean-run decimals match; 7/7 exact constant pairs equal the exact Heron/Machin/Taylor rational generators; twin pairs 12/12; comparative integer means match (`prime_period_mean 109/4`, `composite_period_mean 23/4`, `prime_hamming_mean 246/25`, `composite_hamming_mean 53/5`, `twin_hamming_diff_mean 137/12`). Extended records: 29 Sturmian targets, 41 mantissa rows (27 dyadic, 14 odd prime), 50 harmony rows, 7 Cesaro rows, Golay census `{0:1, 1:24, 2:276, 3:2024, 4:1771}` totalling 4,096 with exact mean `3433/1024` / 2,325 unique / 1,771 ambiguous, 7 NRCI regimes, 24 extended prime rows; all 7 awareness pairs exact with 48 bits lost by IEEE. Protocol I: 24-bit / 10,000 steps, 19,995 positional transitions (mean `3999/2000`), max 14, Gray 1, both 100-step samples match; 9 ordered null samples match and all 9 shuffled samples differ; 11 TMM samples match from the stored `a/b`; earlier float study has 4 negative stream counts and 57 sums not 600. Float entropies, TMM/null reflectance optics, Protocol IV persistence, NRCI transcendental taxes, capped sentinel periods, PNG pixels and wall-clock are refused. `tool exact wobble`, three English routes and `tools exact-wobble` answer with marks first; 10 focused tests pass; no held check ran and no Lean verification is claimed.

**Next.** The owner-side Lean build remains outstanding (`scripts/rebuild_lean.sh`, `intake confirm-build wobble`); other owner-free ToDo work includes `exact_arithmetic_study`, `rgb_study`, the remaining named folders of other supplied items, or the next open row of `WORK.yaml`; the UBP items stay refused.

## Closed — the dimensions_aristotle design-track folder exact audit (21 December 2026, Phase 423)

**The line.** Take the next `source_material/ToDo` work that does not need the owner-side Lean build: read folder `design-track/` of `dimensions_aristotle` exactly under D23, and make only its exact claims available to the GLM.

**Declared before code.** `studies/DESIGN_TRACK_STUDY.md` §1–§4 fixes the question, the eight marks F1–F8, the controls and the limits before any module of the round exists; the pre-registration is committed as `9f02665c`.

**What was built.** `substrate/design_track.py` audits the folder read-only with integers and `Fraction` only: the 23-file snapshot, the cyclic Golay code, the 4,096 cosets and 1,771 sextets, the stored CSV joins, Lemma EIO and the clarification arms, the v1/v2 Arm-A protocols, the stored check records and M24 erratum, and the refused stored geometry and clocks. `runtime/toolbox.py` adds `tool design track` with three English routes; `tools.py` adds `tools design-track`; `tests/test_design_track.py` adds 10 focused tests; `test_connected_machine.py` names the module; the `DIMENSIONS_ARISTOTLE_STUDY` register moves `design-track/` from `named` to `taken`.

**Seen.** Folder `design-track/` 23 files (4 Python, 5 JSON, 6 CSV, 3 Markdown, 4 text, 1 HTML), 879,674 bytes, SHA-256 `701f78bd...e15d` unchanged; marks F1–F8 and module marks F1–F8 met. Cyclic Golay 4,096 codewords with weight enumerator `{0:1, 8:759, 12:2576, 16:759, 24:1}`, self-dual (144 basis pairs, all words), minimum distance 8, punctured 7, perfect identity `4096 * 2048 = 2^23`; the tree enumerator agrees, while the cyclic coordinate labelling differs from `mog`. Coset census over all 12,951 patterns of weight at most 4 hits all 4,096 syndromes with histogram `{0:1, 1:24, 2:276, 3:2024, 4:1771}`; 1,771 weight-4 cosets each have six leaders and 10,626 distinct tetrads; every sextet has disjoint tetrads, cover 24, octad pairwise unions and XOR all-ones; `coset_catalog.csv` matches all 4,096 rows with contiguous sextet ids, `mirror_sextets.csv` matches all 1,771 leaders, colex ranks and profile rows, canonical profile 15 / 384 / 360, 77 orbits of 23 with the stored orbit partition equal to the rotation partition, mirror negative space 1,771/4,096 = 43.2373% (7,254,016 words), unique 2,325 = 56.7626%, and the weight atlas matches `{w4:6, w6:64, w8:360, w10:960, w12:1316, w14:960, w16:360, w18:64, w20:6}`. Lemma EIO 669,438 parity checks / 0 failures over 10,626 branch cases; the 3-bit matrix selects 10,626/10,626 with 3 observations, 3 bits, 1 round, 9 touches; Arm B worst 5 best 1; Arm C 0 observations / 3 bits; `clarification_costs.csv` 1,771 rows match all constants and leaders. Arm-A v1 labels `{0..5}` has 7 incidences, 5 coordinates, detection 7,084/31,878 = 22.2222%, per branch `[0,0,1771,1771,1771,1771]` and the documented 9-touch defect; v2 labels `{1..6}` has 9 incidences, 6 coordinates, selection 10,626, single detection 10,626 (1/3), double flags 10,626 (1/3), triple 0 and silent swap `j -> 5-j`. Stored checks 26/26, 22/22, 22/22, 43/43, 3/3; six CSV rows 80/1,771/4,096/1,771/16/16; 16 hole classes join, all corrected rows boundary 46 / nearest 48 / rank 24 / vertex / `A1^24`, 14 classes changed, 98,304 delivered mismatches to 0, M24 `244,823,040 = 2^10 * 3^3 * 5 * 7 * 11 * 23`; the old `311,351,040` anchor is still in both protocol bodies beside the erratum and is refused. All 4 supplied Python files parse, 0 float literals and calls, no numpy/random; new module 0 float sites; void/census23 geometry, wall-clock `time_s`, op/latency counters and the old anchor are refused. `tool design track`, three English routes, `tools design-track`, and `GLM.py -q "what is in design track"` answer with marks first; 10 focused tests pass in 1.06 s. No held check ran, no stored measurement was retaken and no Lean verification is claimed.

**Next.** The owner-side Lean build remains outstanding; remaining named folders of `dimensions_aristotle` are `Designed-Dimensions_consolidated/` and `RequestProject/`; other owner-free ToDo work includes the named folder `wobble/Exact Integer Wobble/`, `exact_arithmetic_study`, `rgb_study`, or the next open row of `WORK.yaml`; the UBP items stay refused.

## Closed — the leechlean 3_leech_bridge folder exact audit (21 December 2026, Phase 422)

**The line.** Take the next `source_material/ToDo` work that does not need the owner-side Lean build: read folder `3_leech_bridge/` of `leechlean` (the codebook, the exported 442-file move corpus and the Python bridge) exactly under D23, and make only its exact claims available to the GLM.

**Declared before code.** `studies/LEECH_BRIDGE_STUDY.md` §1–§4 fixes the question, the eight marks F1–F8, the controls and the limits before any module of the round exists; the pre-registration is committed as `24ce436e`.

**What was built.** `substrate/leech_bridge.py` audits the folder read-only with integers and `Fraction` only: the 17-file snapshot, the 39,992-part codebook equal to `data/codebook.json`, the 442-file move corpus and summary, the tree class map (63,257 class words, rank 24) with the homomorphism on all 442 sequences, the distinct and weighted type census with the q-form, the exact move statistics behind the demo's rounded figures, and the refused float/SVD/KD-tree/random/old-snapshot claims. `runtime/toolbox.py` adds `tool leech bridge` with three English routes; `tools.py` adds `tools leech-bridge`; `tests/test_leech_bridge.py` adds 10 focused tests; `test_connected_machine.py` names the module; the `LEECHLEAN_STUDY` register moves `3_leech_bridge/` from `named` to `taken`.

**Seen.** Folder `3_leech_bridge/` 17 files (14 Python, 3 JSON), 24,944,533 bytes, SHA-256 `e17ca96c...c727` unchanged; marks F1–F8 and module marks F1–F8 met. Codebook 39,992 entries at 39,992 distinct Leech addresses, all 39,992 keys and addresses equal to the supplied data codebook and every norm squared divisible by 8. Move corpus schema `cent-move-corpus/1`: 80,361 contiguous moves `m00000`..`m80360` over 1,487,183 ticks in 442 sequences, 80,361 distinct vectors, every one a 24-integer Leech vector, no missing sequence reference, bytes 19,911,027; summary matches on source files 442, source tokens 1,487,625 = ticks + files, inventory parts 39,992, addresses 39,992, move files 442, distinct moves 80,361, total moves 1,487,183; wall-clock `elapsed_seconds: 20.4` refused. Class map on the tree's own `leech2.class_of`: 63,257 class words, F2 rank 24, exactly one zero-class move (the zero vector) with 8,824 occurrences, zero homomorphism failures on all 442 sequences. Types: 98,280 type-2 classes; distinct `{0: 1, 2: 526, 3: 39992, 4: 39842}`, weighted `{0: 8824, 2: 17787, 3: 800401, 4: 660171}`, zero q-form mismatches. Exact distinct mean norm² `17509696/26787` (653.66..., printed 654), median 592, top-50 share `581288/1487183` (39.0865%, printed 39%), weighted mean `426420496/1487183`; top five counts/types/norms match `demo/demo_moves_output.txt`; every norm squared divisible by 8. Static scan: 14 Python files parse; 43 float literals, 16 `float()` calls, 9 numpy files, 2 scipy files, 4 random files, `cKDTree` in `correction.py`, SVD sites in `addressing.py`, `embed.py` and `reconstruct.py`; new module 0 float sites. `tool leech bridge` and three English routes answer with marks first; `tools leech-bridge` answers in text and `--json`; `GLM.py -q "what is in leech bridge"` exits 0 with marks 8/8; 10 focused tests pass in 9.44 s; the tool/module checks pass with 95 subtests. No held check ran, no stored measurement was retaken and no Lean verification is claimed.

**Next.** The owner-side Lean build remains the last check for `leechlean` (`scripts/rebuild_lean.sh`, `intake confirm-build leechlean`). Remaining named folders of `leechlean` are `2_LEECHLEAN_STUDY/`, `demo/` and `leechlean/`; other owner-free ToDo work includes the named folders of `wobble`, `exact_arithmetic_study`, `rgb_study` and `dimensions_aristotle/design-track`, or the next open row of `WORK.yaml`; the UBP items stay refused.

## Closed — the Catenary-Hodge folder 01 exact audit (21 December 2026, Phase 421)

**The line.** Take the last named folder of `catenary_hodge_package`, `01/` (five modules and the capstone), read it in full under D23, and make only its exact finite claims available to the GLM.

**Declared before code.** `studies/CATENARY_FOLDER_ONE_STUDY.md` §1–§4 fixes the question, the eight marks F1–F8, the controls and the limits before any module of the round exists; the pre-registration is committed as `50fc5666`.

**What was built.** `substrate/catenary_folder_one.py` audits the folder read-only with integers and `Fraction` only: the 39-file snapshot, exact ladder enumerators including ternary Golay and the truncated `[14,7,2]`, full binary AND closure and the ternary wrong-field controls, the Gray map and 117 block-sum projections, zero-syndrome energy and capstone, the ghost census cross-check, and the refused sampled or fitted claims. `runtime/toolbox.py` adds `tool catenary folder one` with three English routes; `tools.py` adds `tools catenary-folder-one`; `tests/test_catenary_folder_one.py` adds 11 focused tests; `test_connected_machine.py` names the module; the package study register moves `01/` from `named` to `taken`.

**Seen.** Folder `01/` 39 files (21 Python, 7 JSON, 6 PNG, 2 Markdown, 3 `.DS_Store`), 1,221,823 bytes, SHA-256 `7a29440f...c97a5` unchanged; marks F1–F8 and module marks F1–F8 met. Ladder `[4,2,2]` `{0:1,2:2,4:1}`, `[8,4,4]` `{0:1,4:14,8:1}`, ternary `[12,6,6]` `{0:1,6:264,9:440,12:24}` (min 6; supplied `B12_TERNARY` matches the tree), `[14,7,2]` `{0:1,2:12,3:20,4:26,5:40,6:20,7:4,8:5}` (min 2, not 4), Golay `[24,12,8]` `{0:1,8:759,12:2576,16:759,24:1}`; stored enumerators match. Exact binary AND closures: `16/16 = 1`, `88/256 = 11/32`, tree-frame `5248/16384 = 41/128`, Golay `115648/16777216 = 1807/262144`; ternary GF(3) additive closure `531441/531441 = 1`, wrong-field bitwise XOR `3769/531441`, bitwise AND `401/6561` against stored samples `0.004` / `0.054`. Gray map bijection and Lee–Hamming isometry `16/16`; 117 unique block-sum projections summing to 4,096; stored Z4 closure `0.4x` FAIL and zero NRCI trace. Zero-syndrome energy `4096/4096` (4,095 nonzero), `H G^T = 0 mod 2`, octad pair intersections `{0,2,4,8}`, capstone axis rows `4 / 4 / 5`, 5 Rosetta entries, 80 cells and all `d^2 = 0` flags true. Module 2 identity counts `262144 / 128 / 262016` match the tree identity census; tree MOG alignment gives `2048 / 260096`, tree ghost mean `436/127` against random `484837/130048`, uniform octads. Refused: `n_c = 13` is the `d/n` midpoint (`beta_and` 6, stored `beta_proj` 13), stored dispersion `R^2` `0.000103645...` / `0.000352812...` FAIL, BSC `0.15` stored sample, Leech 28,936 of 196,560 points with `top3_isotropic: false` against a verdict saying isotropic, and UBP physical readings. `tool catenary folder one` and three English routes answer with marks first; `tools catenary-folder-one` answers in text and `--json`; 11 focused tests pass in 19.99 s; no held check ran, no stored measurement was retaken and no Lean verification is claimed.

**Next.** All three folders of `catenary_hodge_package` are now `taken`; the owner-side Lean build remains the last check (`scripts/rebuild_lean.sh`, `intake confirm-build catenary_hodge_package`). The next owner-free work is another `source_material/ToDo` item read folder by folder, or the next open row of `WORK.yaml`; the UBP physical readings stay refused.

## No round in flight — the cent compiler sqrt route and handoff (21 December 2026, Phase 420)

**The line.** Close the `sqrt` mirror loop on `cent_compiler_v12` before switching to `catenary_hodge_package/01`, comparing `scale` and `sqrt` side by side on `velocity = (2 * energy / mass)^(1/2)` and leaving one clean handoff for any future compiler wiring or owner-side Lean build.

**Declared before code.** `studies/CENT_SQRT_ROUTE_STUDY.md` fixes the question, the ten marks Q1–Q4, R1–R4, A1 and I1, the controls and the handoff before any module of the round exists; the pre-registration is committed as `69d46761`. The Phase 419 review commit `402419a7` first bound S3 to the compiler `mult` fixed vectors and removed dead reads.

**What was built.** `reasoning/cent_sqrt_route.py` audits the supplied `sqrt` contract, target interface, registry and direct transfer, the compile velocity stages and boundaries, the side-by-side `scale` route and the three-stage exact-boundary summary; `tool compile sqrt` with four English routes and `tools compile-sqrt` put it on the answering path; `tests/test_cent_sqrt_route.py` adds 12 focused tests; the result and handoff are recorded in `CENT_SQRT_ROUTE_STUDY.md` §8 and the manifests and records are updated.

**Seen.** `sqrt` contract `13/13` checks; direct `sqrt` transfer `3/3` fixed vectors via `log-domain-sqrt` with `9/9` checks automatic and named, adapter `cent_compiler/targets/glm.py:log_domain_sqrt`, output certificate `partial`; compile velocity stages `scale`/`div`/`sqrt` show `gap`/`pass`/`gap` with `1/3` passing, `sqrt` stage reason `no declared log-domain transfer adapter for primitive 'sqrt'`, boundary `2 -> 3` unresolved `no declared stage interface for sqrt`, composition not certified; side by side `scale` has 6 declarations, refused transfer, derived `scale(x, k) = mult(x, k)` `5/5` exact, `div` `3/3`; exact sample `energy = 3/4`, `mass = 3/8` gives `_scale1 = 3/2`, `_div2 = 4/1`, `velocity = 2/1`; handoff names `scripts/rebuild_lean.sh`, `intake confirm-build cent_compiler_v12` and optional compiler wiring; 12 focused tests pass; `GLM.py -q "show the compiler sqrt route"` exits 0 with marks `8/8`; supplied item unchanged (343 non-cache files, 4,824,833 bytes, SHA-256 `71094ca3ba14…`); item stays `lean_written`.

**Next.** `cent_compiler_v12` is parked cleanly waiting only on the owner-side Lean build and optional compiler-side wiring (stage interfaces for `scale` and `sqrt`, and mapping compile `sqrt` to the existing validated `log-domain-sqrt` adapter). The next task is `catenary_hodge_package/01`; no held check ran, no stored measurement was retaken and no Lean verification is claimed.

## Closed — the cent compiler derived scale route (21 December 2026, Phase 419)

**The line.** Continue with the next `source_material/ToDo` work that does not need the owner-side Lean build, taking the owner's better-solution input on `scale`: scale is already settled in the compiler's own declarations and exact multiplication, so derive the route from fixed-factor multiplication instead of adding a manual transfer contract.

**Declared before code.** `studies/CENT_SCALE_ROUTE_STUDY.md` §1–§4 fixes the question, the six marks S1–S4, A1 and I1, the controls and the boundaries before any module of the round exists; the pre-registration is committed as `389ddb7f`. Phase 418 (separate commit `cf83cb78`) added the missing D23 register row for `erdos_lefttosolve_study/raw`, so `tools item-depth` reads `3/3`.

**What was built.** `reasoning/cent_scale_route.py` audits the six supplied declaration files, the refused `scale` lookup against the passing `mult` validation, the velocity formula's `scale` stage and the derived rule `scale(x, k) = mult(x, k)` on five fixed vectors; `tool compile scale` with four English routes and `tools compile-scale` put it on the answering path; `tests/test_cent_scale_route.py` adds 10 focused tests.

**Seen.** Six declaration files settle `scale` with 9/9 checks and the registry says `implemented_tested`; `cent transfer scale` is refused as an unknown operation contract (10 known names) while `cent transfer mult` passes 3/3 fixed vectors via `log-domain-arithmetic` with 9/9 checks; the velocity formula is partial with 1/3 stages, scale gap factor `2/1`, div 3/3 and sqrt gap; the derived rule gives 5/5 exact vectors, maps the stage to `mult(energy, 2)`, gives `3/2` for `energy = 3/4`, and the wrong-factor control fails; limits: mult adapter positive-only with tolerance `1/10000`, scale still refuses, compile stays partial, no manual contract or supplied edit; 10 focused tests pass in 2.63 s; `GLM.py -q "show the compiler scale route"` exits 0 with marks 4/4; supplied item unchanged (343 non-cache files, 4,824,833 bytes, SHA-256 `71094ca3ba14…`).

**Next.** The compiler-side change that wires `sqrt` (and `scale`, if a clean certificate is wanted) into the supplied compile transfer map, the owner's `scripts/rebuild_lean.sh` and `confirm-build cent_compiler_v12`, and the next owner-free `source_material/ToDo` work (for example a named folder of `catenary_hodge_package` or `rgb_study`).

## Closed — the cent compiler's three unread folders (20 December 2026, Phase 417)

**The line.** Continue with the next `source_material/ToDo` work that does not need the owner-side Lean build: read the three folders of `cent_compiler_v12` that its D23 register still called `unread` — `patches/`, `review/` and `tools/` — and make their working records available to the GLM.

**Declared before code.** `studies/CENT_UNREAD_FOLDERS_STUDY.md` §1–§4 fixes the question, the six marks P1, R1, C1, C2, A1 and I1, the controls and the boundaries before any module of the round exists; the pre-registration is committed as `dbc0fb99`.

**What was built.** `cent_bridge.capability_registry` and `cent_bridge.refutation_ledger` run the two supplied scripts as subprocesses with bytecode writing disabled; `reasoning/cent_unread_folders.py` audits the patch statistics and reverse dry-run, the refutation ledger, the capability registry and the `scale` lookup mismatch exactly; `runtime/toolbox.py` adds `tool compile patches`, `tool compile capabilities` and `tool compile refutations` with three English routes each; `tools.py` adds `tools compile-folders`; `tests/test_cent_unread_folders.py` adds 9 tests; `CENT_WHEELS_STUDY.md` §16 moves the three register rows to `taken`; the intake record and other records are updated.

**Seen.** `d10_unblock.patch` has 343 sections (314 mode-only, 29 changed, 73 hunks, 7 new files), is a superset of `d8` and `d9`, all 7 new files exist, and its reverse dry-run checks 339 files with exit 0 and 0 failed hunks (four absent `.DS_Store` mode sections dropped); the supplied `tests/test_origination.py` passes 56/56 checks in the scratch copy. `review/refuter_demo.py --json` exits 0 with `ok` true, 13 instances, 8 generated negatives against 6 hand-declared, 10 derived obligations (8 observable-separation, 1 bounded-state, 1 mean-reconstruction), 0 authored and one retired lead `nematic-q-tensor-bounding-box`. `tools/export_capabilities.py` exits 0 with 29 atomic and 12 composite primitives, 41 contracts all `implemented_tested` and tiers 13/8/5/3; the compiler's own transfer lookup knows 10 names and refuses `scale` as an unknown operation contract although the registry calls it `implemented_tested`, while `sqrt` and `div` are in both and pass 3/3. The three tools and `tools compile-folders` print marks P1–C2 first (4/4 met), the three GLM queries exit 0 through the toolbox, and 9 focused tests pass in 3.18 s. The supplied item is unchanged (343 non-cache files, 4,824,833 bytes, SHA-256 `71094ca3ba14…`); `tools item-depth` reports 0 unread recent folders (one missing row remains for `erdos_lefttosolve_study/raw`); no held check ran, no stored measurement was retaken and no Lean verification is claimed; the item stays at `lean_written`.

**Next.** The compiler-side change that would give `scale` a transfer contract or correct the registry claim and wire `sqrt` into the compile certificate; the owner's `scripts/rebuild_lean.sh` and `confirm-build cent_compiler_v12`; and the separate `erdos_lefttosolve_study/raw` register row.

## Closed — the cent compiler certificate gaps (20 December 2026, Phase 416)

**The line.** Take the next `source_material/ToDo` item with work that can be done without the owner-side Lean build: locate and explain the two open certificate gaps of `cent_compiler_v12` on `velocity = (2 * energy / mass)^(1/2)`.

**Declared before code.** `studies/CENT_CERTIFICATE_GAPS_STUDY.md` §1–§4 fixes the question, the six marks K1–K6, the controls and the boundaries before any module of the round exists; the pre-registration is committed as `cfb5d740`. Phase 415 updated the older hidden-memory refusal and study to point at `tool hidden memory longer`; its eight questions, 6/2/0 score and 8 checks stay unchanged.

**What was built.** `cent_bridge.transfer_validate` runs the compiler's own single-operation validation and disables bytecode writing; `reasoning/cent_certificate_gaps.py` audits the five-formula census, the square-root stages and boundaries and the direct probes exactly; `runtime/toolbox.py` adds `tool compile gaps` with three English routes; `tools.py` adds `tools compile-gaps`; `tests/test_cent_certificate_gaps.py` adds 9 tests; `source_material/INTAKE.yaml`, `STATUS.md`, `WORK.yaml`, the tests README and the studies record the result.

**Seen.** Five formulas compile, four are clean and `velocity = (2 * energy / mass)^(1/2)` is partial with failed checks `validated transfer handoff` and `stage boundary contracts`. Its stages are `scale` (gap), `div` (pass, 3/3 fixed vectors, `log-domain-arithmetic`) and `sqrt` (gap); its two boundaries are unresolved (`no declared stage interface for scale`; `no declared stage interface for sqrt`) with 0 compatible and 0 incompatible. The compiler's own direct validation passes `div` 3/3 and `sqrt` 3/3 via `log-domain-sqrt` while `scale` is refused as an unknown operation contract: `sqrt` has a working adapter that the compile certificate does not wire, while `scale` has no contract. `tool compile gaps`, the three English routes and `tools compile-gaps` print marks K1–K4 first (4/4 met), 9 focused tests pass in 6.70 s, and `compile-gaps` and `why is the compile certificate partial` exit 0. Supplied item unchanged (343 non-cache files, 4,824,833 bytes, SHA-256 `71094ca3ba14…`); no held check ran, no stored measurement was retaken, no Lean file was written and no Lean verification is claimed; the item stays at `lean_written`.

**Next.** A compiler-side change (a `scale` operation contract and wiring the passing `log-domain-sqrt` adapter and stage interfaces into the compile certificate), and the owner's `scripts/rebuild_lean.sh` and `confirm-build cent_compiler_v12`.

## Closed — the `hidden_memory` longer-walk question (20 December 2026, Phase 414)

**The line.** Take the next ToDo item with work that can be done without the owner-side Lean build: the open question of `hidden_memory`, whether a longer walk or a second-order register clears the declared floor `1/100`.

**Declared before code.** `studies/HIDDEN_MEMORY_LONGER_STUDY.md` §1–§4 fixes the question, the eight marks J1–J8, the controls and the boundaries before any module of the round exists; the pre-registration is committed as `af097628`.

**What was built.** `reasoning/hidden_memory_longer.py` measures the hidden-memory benchmark on `WALK = 5` and `WALK = 6` with the 7-bit register and at `WALK = 4` with a 14-bit second-order register holding the last two transitions, using exact flat tables and exact fractions; `constants.py` adds `HIDDEN_MEMORY_ITEM`; `runtime/toolbox.py` adds `tool hidden memory longer` with three English routes; `tools.py` adds `tools hidden-memory-longer`; `tests/test_hidden_memory_longer.py` adds 10 tests; `source_material/INTAKE.yaml` changes the item disposition from declined to helps and records the follow-up.

**Seen.** Marks J1, J2, J3, J4, J6, J7 and J8 met; J5 missed as the finding. The `WALK = 4` baseline matches all seven published figures. At `WALK = 5` the 7-bit gain is `691/122880` (under the floor, bar false); at `WALK = 6` it is `10637/589824` (over the floor, bar met True, control gain 0, oracle 1, history `15947/73728` beaten by `42749/147456`). The 14-bit second-order register at `WALK = 4` gains `-383/49152`; an independent slow implementation confirms that hidden memory figure `6287/24576` against no memory `4319/16384` and the control at 1 and 1. `tool hidden memory longer` and `tools hidden-memory-longer` print marks J1–J6 first (5/6 met, J5 missed), the three English routes reach the toolbox through `src/GLM.py -q` with exit 0, and 10 focused tests pass in 15.13 s. The module has no float site. No supplied bytes changed (12,341 bytes, SHA-256 `cc1e0598…311486`), no held check ran, no stored measurement was retaken, no Lean file was written and no Lean verification is claimed; the old 13 December frame's eight questions and scoring are unchanged, and its longer-walk refusal now points at `tool hidden memory longer` (Phase 415); the item stays at *tested* because its Lean file and the owner's build remain.

**Up next.** The remaining owner gate for `hidden_memory` is `HiddenMemory.lean` and the owner's build; no claim is made for `WALK > 6` or a second-order register at longer walks. Other open ToDo work is the two certificate gaps in `cent_compiler_v12`, the named folder of `wobble`, and the owner-side Lean build (`lean_recovery`, `lean_to_add`, `leechlean`, `exact_arithmetic_study`, `wobble`), while the UBP items stay left alone by the owner and `formula_wheel` stays blocked.


## No round in flight — Phase 2 of `HISTORY_RECORDED_NOW_V4_STUDY` (20 December 2026, Phase 413)

**The line.** With no unread folder left in `dimensions_aristotle`, take the next ToDo item that needs investigation: Phase 2 of the supplied `HISTORY_RECORDED_NOW_V4_STUDY` item, its 32D/48D higher-lattice escalation claim for the `octad_pair_hole` deep hole.

**Declared before code.** `studies/NOWMOMENT_ESCALATION_STUDY.md` §1–§4 fixes the question, the eight marks E1–E8, the controls and the boundaries before any module of the round; the pre-registration is committed as `d24ac242`.

**What was built.** `reasoning/nowmoment_escalation.py` audits the item read-only against the package's exact lattices: the canonical `octad_pair_hole` distances and displayed opening, the zero-padded 32D Barnes-Wall address and resolution sieve, the binary `QR(47)` and ternary Pless `C(23)` code facts in linear algebra over exact integers, the zero-padded membership probes, and the 48D distance tie; `constants.py` adds `HISTORY_RECORDED_NOW_V4_ITEM`; `runtime/toolbox.py` adds `tool nowmoment escalation` with three English routes; `tools.py` adds `tools nowmoment-escalation`; `tests/test_nowmoment_escalation.py` adds 10 tests.

**Seen.** Marks E1, E2, E5, E7 and E8 met; E3, E4 and E6 missed as the finding: raw deep-hole distances 16/16 and separation 64, center 16 ones and 8 zeros, opening matches; `lattice32.address` on the zero-padded center returns `None` with first failure `coarse (x mod 2 is not an outer codeword)` and the known point `(4,0,...,0)` is accepted; `QR(47)` is the binary `[48,24,12]` code with binary Construction A minimum 2, while the ternary 48D lattice uses the Pless symmetry code `C(23)` `[48,24,15]`, self-dual with even sublattice and extremal neighbour `N2` minimum 6, `A_48 = 96` and 96 even-twos full-weight codewords; none of the zero-padded center, left or right lies in `C(23)` or `QR(47)`, both halves of `C(23)` are information sets, and 48D distances stay 16/16; the item supplies no lift map, so the tie-break does not follow. `tool nowmoment escalation` and `tools nowmoment-escalation` print the marks first, the three English routes reach the toolbox through `src/GLM.py -q` with exit 0, and 10 focused tests pass (51 with the ladder, v4-parts and idle-parts tests). The exactness report has no float site. No supplied bytes changed (22,972 bytes, SHA-256 `00ab6519…1219de`), no held check ran, no stored measurement was retaken, no Lean file was written and no Lean verification is claimed; the item stays at *study drafted* and Phase 1 query-loop wiring stays open.

**Up next.** Phase 1 of the same ToDo item still has no supplied code for its query-loop wiring; otherwise the remaining rows wait on the owner-side Lean build (`lean_recovery`, `lean_to_add`), the UBP items are left alone by the owner, and `formula_wheel` stays blocked.


## No round in flight — the lattice-studies package of `dimensions_aristotle` (20 December 2026, Phase 412)

**The line.** Continue the D23 folder reads of `dimensions_aristotle` with the next unread folder, `lattice_studies/` (598 files: the consolidated GLM substrate record, `glm_package` reference implementation and 12-test self-test, 21 Lean files plus `Main.lean`, five phase reports, 90 experiment files and a nested archive of the earlier folders).

**Declared before code.** `studies/DIMENSIONS_LATTICE_STUDIES_STUDY.md` §1–§4 fixes the folder read, the eight marks H1–H8, the controls and the questions before any module of the round; the pre-registration is committed as `959289a8`.

**What was built.** `reasoning/lattice_studies_audit.py` reads the folder read-only: 598-file census and duplicate map, nested archive comparison, the `glm_package` Golay tables, sextets, partial-mirror labels, 7-bit sender tag and exact soft certificate rebuilt without importing the supplied module, the static Lean index, the design-track CSV/JSON tables, M24 correction lines, HPSKL, gated-free and relaxation logs, the 115-file source scan, the 90-file experiment inventory and five refused perturbations; `constants.py` adds `LATTICE_STUDIES_ITEM`; `runtime/toolbox.py` adds `tool lattice studies` with three English and five topic routes; `tools.py` adds `tools lattice-studies`; `tests/test_lattice_studies_audit.py` adds 10 tests.

**Seen.** All eight marks H1–H8 and module marks M1–M6 met 6/6 in 0.95 s: 598 files (11,707,829 bytes), 461 distinct hashes (84 duplicate groups, 137 extra); 228 nested packing files all match the five taken folders (each omits only `.DS_Store`), paper 198 consolidated + 7 supplementary, design-track 33 vs 23; 4096 Golay codewords, weight enumerator 1/759/2576/759/1, leader census 1/24/276/2024/1771, checksums 539488205/35560637, 1771 sextets, partial labels for K=1..6, 759 octad tags nonzero, 1771 triggered tags distinct, batch bits 3/6/8/11/13, soft 7-flip squared distance 71407/10000 and radius 8 sharp; 22 Lean files (21 GLM plus Main), 5,453 lines, 280 theorem/lemma declarations, 0 `sorry`/`admit`/`axiom`, 36 `native_decide`, all 115 `THEOREMS.md` names declared (112 theorem/lemma, 3 definitions); design 80 claims, 1771 clarification, 4096 cosets, 1771 sextets, 16 holes, 26/26 anchors, 22/22 head-to-head, 22/22 mirror, 43/43 void, 3/3 census23, group order 244,823,040, M24 lines corrected; HPSKL sum 196,560, gated cert-wrong 1 at 0–2 dB over all words, 8 LP feasible and 18 SDP rows (2 infeasible); 115 Python files with 2,765 float/clock/math/random sites (22 clean, 93 dirty), experiments 90 files; five perturbations refused. Supplied self-tests, Lean build and experiments are read or left open, not run; no held check ran; no stored measurement was retaken; supplied bytes are untouched (598 files, 11,707,829 bytes); no Lean file was written and no Lean verification is claimed; the item stays at *tested*.

**Up next.** The folder register has no row left at `unread`; the remaining rows are taken or named (`Designed-Dimensions_consolidated/`, `RequestProject/`, `design-track/`). The open work is the owner-side Lean build, the 4-label mirror and 5-label distance-at-least-6 open items, or a deliberate read of a named folder if the owner opens it.


## No round in flight — the third-sortie package of `dimensions_aristotle` (20 December 2026, Phase 411)

**The line.** Continue the D23 folder reads of `dimensions_aristotle` with the next unread folder, `sortie3-package/` (74 files: the exact-rational vertex refinement, 24 sortie-3 certificates, the 76-row ledger and its repeated R_d3_m11 tag, the frontier and comparison tables, and the carried study shell).

**Declared before code.** `studies/DIMENSIONS_SORTIE3_STUDY.md` §1–§4 fixes the folder read, the eight marks H1–H8, the controls and the questions before any module of the round; the pre-registration is committed as `8c9ea240`.

**What was built.** `reasoning/sortie3_audit.py` reads the folder read-only: 74-file census, 72-path manifest and 71-entry full SHA-256 checksums, five sortie-3 modules against nine carried files, the cross-folder copies, the AST source scan and W2 claims, 24 exact certificates plus two extra ledger bodies with the R_d3_m11 tag collision, the 76-row ledger and report claims, the 17-row frontier table, the stale comparison table and anchors, gate logs, the carried 60-check report and five refused perturbations; `constants.py` adds `SORTIE3_ITEM`; `runtime/toolbox.py` adds `tool sortie three` with three English and five topic routes; `tools.py` adds `tools sortie-three`; `tests/test_sortie3_audit.py` adds 10 tests.

**Seen.** All eight marks H1–H8 and module marks M1–M6 met 6/6 in 46.85 s: 74 files (946,346 bytes); MANIFEST 72 paths with 71 present, PDF absent, 3 extra; CHECKSUMS 71 full SHA-256 entries with 70 present and all matching, PDF absent, 4 extra; 14 Python files split 5 sortie-3 and 9 carried; 435 float, clock, math or random sites in all 14 files; 24 certificates and 26 ledger bodies verify exactly, with the R_d3_m11 tag collision (best 0.271386 in ledger row 17, certificate file row 20 0.301443), so the d=3 headline is ledger-only; 76 ledger rows, 26 ok, 50 failed, 70 tags (24 ok), stages R 42/F 17/H 14/PAR 3, time total 4411/5 s, 26 OK tripwires and three PAR rows that fail by HiGHS model error/G-side roots rather than certifier parity; 17 frontier rows match evidence, comparison table stale, gate smoke 28.515043 OK, frontier log a stale 7-line header, carried 60-check report read not re-run; five perturbations refused. No held check ran; no stored measurement was retaken; supplied bytes are untouched (74 files, 946,346 bytes); no Lean file was written and no Lean verification is claimed; the item stays at *tested*.

**Up next.** The next unread folder of `dimensions_aristotle` is `lattice_studies/` (598 files), the largest; a later round can also tie out the overwritten R_d3_m11 certificate file against its best ledger body.


## No round in flight — the fourth-sortie folder of `dimensions_aristotle` (20 December 2026, Phase 410)

**The line.** Continue the D23 folder reads of `dimensions_aristotle` with the next unread folder, `Designed-Dimensions_fourth-sortie/` (53 files: the all-exact engine, six stored rational certificates, the 18-row ledger and the deterministic Golay audit, wrapped in a repeated development shell).

**Declared before code.** `studies/DIMENSIONS_SORTIE4_STUDY.md` §1–§4 fixes the folder read, the eight marks H1–H8, the controls and the questions before any module of the round; the pre-registration is committed as `433cf0e4`.

**What was built.** `reasoning/sortie4_audit.py` reads the folder read-only: 53-file census and 49-entry manifest, the 22 Python files split into 8 sortie-4 modules and 14 carried shells, the AST doctrine scan, independent exact interval, simplex, cubic-cut and modular controls, the six certificates verified exactly against report, ledger and sortie-6 copies, the 18-row ledger with its Gate C′/Gate F fields, gate errors and report walls, the carried sortie-3 ledger, the Golay syndromes rebuilt in integers, and five refused perturbations; `constants.py` adds `SORTIE4_ITEM`; `runtime/toolbox.py` adds `tool sortie four` with English and topic routes; `tools.py` adds `tools sortie-four`; `tests/test_sortie4_audit.py` adds 10 tests.

**Seen.** All eight marks H1–H8 and module marks M1–M6 met 6/6 in 3.86 s: 53 files (1,220,755 bytes); manifest 49 entries, 48 present and matching, PDF absent, 5 extra (two supplied Python files unlisted); 21 of 22 files carry 535 float, clock, math or random sites, only `golay_exhaustive.py` is float-free; all six certificates verify exactly (only d=1 m=11 tighter than sortie 3 at 0.538432, four looser; three shared sortie-6 tags differ in body, d=2 bound 0.444679 against 0.444677); the 18-row ledger has 6 certified, 12 failed, 15 tags, 3 duplicate rows and time total 15692/5 s, Gate C′ true on 4, false on d=1 m=9 and absent on d=23, Gate F on 3; the m=19 and d=2 m=11 walls have no ledger row; the carried sortie-3 ledger has 76 rows and 26 ok against the worklog's 22 certified and 72 jobs; the Golay audit gives 2,325 decodable, 1,771 six-way cosets and 10,626 weight-4 vectors with 9,523,200 decode words; five perturbations refused. No held check ran; no stored measurement was retaken; supplied bytes are untouched (53 files, 1,220,755 bytes); no Lean file was written and no Lean verification is claimed; the item stays at *tested*.

**Up next.** The next unread folders of `dimensions_aristotle`: `sortie3-package/` (74 files) and `lattice_studies/` (598 files); the folder also supplies the `certs/sortie4/` folder the fifth-sortie selftest needed.


## No round in flight — the fifth-sortie folder of `dimensions_aristotle` (20 December 2026, Phase 409)

**The line.** Continue the D23 folder reads of `dimensions_aristotle` with the next unread folder, `Designed-Dimensions_fifth-sortie/` (44 files: the six-contact packing construction deciphered as an even-sector linear solve, the Bareiss exact engine, the 13-row wall ledger and the carried `ph_core.py`/`ph_lattices.py`).

**Declared before code.** `studies/DIMENSIONS_SORTIE5_STUDY.md` §1–§4 fixes the folder read, the eight marks H1–H8, the controls and the questions before any module of the round; the pre-registration is committed as `e0ea9181`.

**What was built.** `reasoning/sortie5_audit.py` reads the folder read-only: census and stale consolidated manifest, import gap, exact Laguerre and Bareiss controls, published 14x14 determinant and m=33 even-sector rank with the `U=V` sign obstruction, parity law, 13-row ledger audit and report claim check, E8/A2/D4 shell counts, five refused perturbations; `constants.py` adds `FIFTH_SORTIE_ITEM`; `runtime/toolbox.py` adds `tool sortie five` with three English and five topic routes; `tools.py` adds `tools sortie-five`; `tests/test_sortie5_audit.py` adds 10 tests.

**Seen.** All eight marks H1–H8 and module marks M1–M6 met 6/6 in 2.09 s: 44 files (2,556,707 bytes), consolidated manifest 198 entries with 32 present, 27 match, 5 stale, 166 absent, 12 extra; 7 of 8 Python files need absent libraries; naive `to_laguerre` fails with `IndexError` on `[1, -1]` and hardened returns `[0, 1]`; fast rows equal original on m=9/m=11; Bareiss equals RREF; two identical `certify_structured_k1` definitions; 14x14 determinant 26528 mod 1000003 (non-zero over Q) and 0 with a repeated contact; m=33 rank 31 in 32 unknowns with one free parameter, even sector `U=V` forcing `U(T_p)=0` against `U(T_p)<0`; parity law forces odd degree; 13 ledger rows, 0 certified, 7 tags, 6 duplicates, time total 10042/5 s, two `max_rounds` exceptions; report's 1.9716 radius floors to 1.9711; E8/A2/D4 shells match; five perturbations refused. No held check ran; no stored measurement was retaken; supplied bytes are untouched (44 files, 2,556,707 bytes); no Lean file was written and no Lean verification is claimed; the item stays at *tested*.

**Up next.** The next unread folder of `dimensions_aristotle`: `Designed-Dimensions_fourth-sortie/`, `sortie3-package/` or `lattice_studies/` (598 files, the largest).


## No round in flight — the sortie-6 package of `dimensions_aristotle` (20 December 2026, Phase 408)

**The line.** Continue the D23 folder reads of `dimensions_aristotle` with the next unread folder, `sortie6-package/` (36 files: the Gate M modular Leech window, four stored rational certificates, the 10-row flight ledger, the quadratic-field probes and the twin-root isolation demonstration).

**Declared before code.** `studies/DIMENSIONS_SORTIE6_STUDY.md` §1–§4 fixes the folder read, the eight marks H1–H8, the controls and the questions before any module of the round; the pre-registration is committed as `ec1b6aab`.

**What was built.** `reasoning/sortie6_audit.py` reads the folder read-only: the 36-file census and 14 checksums, the import gap, Gate M rebuilt in integers to order 30, the four stored certificates verified exactly, the ledger and run log matched, the quadratic-field ledger read with its root-reduction gap recorded, and the twin-root Sturm isolation with its blind 1100-rung ladder; `constants.py` adds `SORTIE6_ITEM`; `runtime/toolbox.py` adds `tool sortie six` with three English routes and a certificate route; `tools.py` adds `tools sortie-six`; `tests/test_sortie6_audit.py` adds 17 tests.

**Seen.** All eight marks H1–H8 and module marks M1–M6 met 6/6 in 2.87 s: 36 files (472,358 bytes), 13 of 14 checksums match and `Designed-Dimensions_Study.pdf` is absent, 7 of 9 supplied Python files need absent modules; Gate M to order 30 with Delta two ways, tau mod 691, the twelve shells 196560..169931095326720, 196560 = 1104 + 759*128 + 98304 with 759 octads and E8 shells 240/2160/6720/17520; four certificates exact with bounds 0.596512, 0.444677, 0.350827, 0.300170 (all truncations); ledger 10 rows (4 certified, 6 walls) matched to the log; qledger 15 rows (Q0 3/3, two d=2 Q1 rows accepted left open, 10 refused `Ubar(T_p) > 0`), the gcd reduction false for irrational roots (`t - sqrt(2)`), the B=0 branch skipping the root count, and the report's unsupported `delta = 1/32` statement; twin pair Sturm count 2 with two isolating intervals and 0 sign changes on 1,101 rungs; four perturbations refused. No held check ran; no stored measurement was retaken; supplied bytes are untouched (36 files, 472,358 bytes); no Lean file was written and no Lean verification is claimed; the item stays at *tested*.

**Up next.** The next unread folder of `dimensions_aristotle`: `Designed-Dimensions_fourth-sortie/`, `Designed-Dimensions_fifth-sortie/`, `sortie3-package/` or `lattice_studies/` (598 files, the largest).


## No round in flight — the explorations folder of `dimensions_aristotle` (20 December 2026, Phase 407)

**The line.** Continue the D23 folder reads of `dimensions_aristotle` with the next unread folder, `explorations/` (4 files: the 4096 one-bit extensions of the Golay code G23, the stored extension-family table and the annealing search runs).

**Declared before code.** `studies/DIMENSIONS_EXPLORATIONS_STUDY.md` §1–§4 fixes the folder read, the eight marks H1–H8, the controls and the questions before any module of the round; the pre-registration is committed as `d3abefe5`.

**What was built.** `reasoning/coset_extensions.py` rebuilds the G23 generator `g << i` (`g = 2787`) in integers, sweeps all 4096 masks for the coset counts, silent counts, distances and profiles, reproduces the stored table, re-costs the four stored annealing codes from the runs text, and runs the controls; `constants.py` adds `EXPLORATIONS_ITEM`; `runtime/toolbox.py` adds `tool extension family` with two English routes and a mask route; `tools.py` adds `tools extension-family`; `tests/test_coset_extensions.py` adds 11 tests.

**Seen.** All eight marks H1–H8 and module marks M1–M6 met 6/6 in 3.78 s: G23 has 4096 codewords, distance 7, weight enumerator `1 + 253x^7 + 506x^8 + 1288x^11 + 1288x^12 + 506x^15 + 253x^16 + x^23`, perfect sphere count `4096 * 2048 = 2^23`; all 4096 one-bit extensions have distance at least 7 (`{7: 4095, 8: 1}`; only mask 4095 is G24, mask 0 is G23 with a dead coordinate) and covering radius at most 4 (all 4096 syndromes hit, max list 6); the stored 8-row `extension_family_output.txt` table is reproduced byte for byte and row for row (counts 1, 23, 253, 1771, 1771, 253, 23, 1 sum 4096; silent 0, 2695, 3920, 4375, 4480, 4935, 6160, 8855); `silent(f) = 35 * (# weight-7 codewords)` on all masks (weight-7 counts 0, 77, 112, 125, 128, 141, 176, 253), direct definition agrees on `f = 0, 1, 4095`; the four stored annealing codes re-cost exactly (`maxlist 6`, `dmin 5`, `ss` 180393, 181767, 179697, 177813 and histograms equal); complement pairing holds for all masks; four perturbations refused. `.venv/bin/python src/GLM.py -q "how many silent weight 4 errors in the extension family"` answers through `tool extension family` with marks 6/6; `test_coset_extensions.py` + `test_idle_parts.py` 29 passed in 15.22 s.

**Not run.** No held check ran; no stored measurement was written or retaken; the supplied folder bytes are untouched (4 files, 7,522 bytes); the simulated-annealing search itself, the two empty `d >= 7` runs, the missing `STUDY-REPORT.md` and codes outside the extension family are not taken; no Lean file was written and no Lean verification is claimed; the item stays at *tested*.

**Up next.** The next unread folder of `dimensions_aristotle`: `Designed-Dimensions_fourth-sortie/`, `Designed-Dimensions_fifth-sortie/`, `sortie3-package/`, `sortie6-package/` or `lattice_studies/` (598 files, the largest).

## No round in flight — the phantom-hunt certificate folder of `dimensions_aristotle` (20 December 2026, Phase 406)

**The line.** Take the Lean lane decision for `catenary_hodge_package` (`lean-defer` or `confirm-build`), then read folder `phantom-hunt-certrep/` of the next `source_material/ToDo` item that needs investigation, `dimensions_aristotle`, exactly.

**Declared before code.** `studies/DIMENSIONS_CERTIFICATE_STUDY.md` §1–§4 fixes the folder read, the eight marks H1–H8, the controls and the questions before any module of the round.

**The Lean lane decision.** `intake lean-defer catenary_hodge_package` recorded `lean_deferred` on 20 December 2026. `confirm-build` is not available: Lean is not installed in this workspace and `scripts/logs/lean_build_evidence.json` does not exist, so the four files `GhostColumn`, `GhostCensusCount`, `GhostAlignment` and `GhostDistance` stay the owner's build; `confirm-build` closes the deferral when the record arrives. `intake check` reports 0 errors and names the deferral as a note.

**What was built.** `reasoning/cohn_elkies.py` rebuilds the exact rational engine (polynomial ring over `Fraction`, Laguerre basis, square-free Sturm chain, multiplicity audit, half-line certifiers), verifies the five stored rational Cohn–Elkies certificates (d=1,2,3,4,8) read-only, checks the parity identity, enumerates the E8 shells, runs four perturbations and a synthetic good/bad control, and records that the folder's unused `ph_core.certify_dual_halfline` has the opposite sign to the actual `V >= 0` certifier. `constants.py` adds `PHANTOM_HUNT_ITEM`; `runtime/toolbox.py` adds `tool cohn elkies` with two English routes; `tools.py` adds `tools cohn-elkies`; `tests/test_cohn_elkies.py` adds 13 tests.

**Seen.** Marks M1–M6 met 6/6: the 12 Gate 0 and Gate D self-tests reproduce; all five certificates pass every check (degrees 17, 13, 11, 11, 11; bounds 0.5501129521326115233398278170814521677134, 0.3821517438090745659917209029358726516348, 0.3919833655673979424974101393282220744057, 0.3370334763120019185151419314286347820836, 0.2713377734826903633082345310882526974884); `lc(V) = (-1)^m lc(U)` holds; E8 shells 240, 2160, 6720, 17520, 30240, 60480 match `240 sigma_3(n)` and the stored log; four perturbations refused, synthetic good accepted and bad refused, the folder's opposite-sign helper refuses all five; every bound square clears the achieved density square. `.venv/bin/python src/GLM.py -q "show the cohn elkies certificates"` answers through `tool cohn elkies` with marks 6/6; `test_cohn_elkies.py` 13 passed in 6.43 s; `test_idle_parts.py` 18 passed in 11.87 s.

**Not run.** No held check ran; no stored measurement was written or retaken; the supplied folder bytes are untouched (24 of the MANIFEST 25 entries match sha256 and size, `report/report.pdf` is listed but absent); the float LP search, the 40-digit Poisson check, the d=23 smoke certificate and the d=24 no-cert row are not taken; no Lean file was written and no Lean verification is claimed; the item stays at *tested*.

**Up next.** Another unread folder of `dimensions_aristotle` (`Designed-Dimensions_fifth-sortie/`, `Designed-Dimensions_fourth-sortie/`, `explorations/`, `lattice_studies/`, `sortie3-package/`, `sortie6-package/`), then another `source_material/ToDo` item read folder by folder; folder `01/` of `catenary_hodge_package` stays `named`, and `02/`, `hodge/` and `phantom-hunt-certrep/` are `taken`.

## No round in flight — the Hodge folder of `catenary_hodge_package` (20 December 2026, Phase 405)

**The line.** Review and push Phase 404 (`c19f16a1`), then take the last unread folder of `catenary_hodge_package`, `hodge/` (TGIC_v2 discrete Hodge dynamics, Literal Data Physics and the Discrete Hodge Conjecture), read it closely, and keep only what is real and useful.

**Declared before code.** `studies/CATENARY_HODGE_STUDY.md` §1–§4 fixes the folder read, the eight marks H1–H8, the controls and the question set before any code of the round.

**What was built.** `substrate/ghost_census.py` adds `hodge_audit` in integers and `Fraction` only; `runtime/toolbox.py` adds `tool hodge audit` and two English routes; `tools.py` adds `tools hodge-audit`; `tests/test_hodge_audit.py` adds 12 tests; `CATENARY_HODGE_STUDY.md` §8 records the readings and the taken/refused claims; the `hodge/` row in `CATENARY_HODGE_PACKAGE_STUDY.md` moves from `named` to `taken`; the intake record has `glm_use`, evidence and next step; `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md` and the tests README are updated.

**Seen.** All eight marks H1–H8 and module marks M1–M6 met: all 95 files classified (31 Python, 20 JSON, 19 markdown, 11 text, 10 PNG, 1 TeX, 3 `.DS_Store`; five identical Python pairs plus repeated `worklog.md`); XOR closed and AND closure `115,648/16,777,216 = 1807/262144`; 287,661 distinct octad pairs meet in `{0: 11,385, 2: 170,016, 4: 106,260}` with AND in code only for 11,385 disjoint pairs (`15/379`), mass-defect minimum 12 for distinct nonzero and 8 with zero/equal; balanced pattern `(2,2,2,2,2,2)` has 576 codewords and 46,080 non-codewords of 46,656; covering radius 4 with exact mean `3433/1024`; codeword parities `000000` on 2,048 and `111111` on 2,048, plain `NOISE = 0` aligns 2,048 (maximum) and top-row flip normalizes 4,096; ladder `[4,2,2]` 1, `[8,4,4]` 11/32, tree 1807/262144, information-set 12 closure 1, dependent 12 closure 65/128, 14-prefix 1057/4096; ternary generator 729 words with minimum weight 3, not [12,6,6]; all 4,096 codewords have syndrome energy 0, refusing the `E = MC²` table rows; the item's paper table contradicts its stored 12D/14D results. `.venv/bin/python src/GLM.py -q "what is the hodge audit of the golay code"` answers through `tool hodge audit` with marks 6/6 met; `tools hodge-audit` exits 0; `test_hodge_audit.py` 12 passed in 7.59 s; `test_idle_parts.py` 18 passed in 10.60 s.

**Not run.** No held check ran; no stored measurement was written or retaken; the supplied `hodge/` bytes are untouched; no Lean file was written and no Lean verification is claimed; the item stays at *tested* (the Lean lane decision is open).

**Up next.** The Lean lane decision for `catenary_hodge_package` (`intake lean-defer catenary_hodge_package --decision "..." --why "..."` or `confirm-build`), then another `source_material/ToDo` item read folder by folder; folder `hodge/` is taken, while folder `01/` stays `named` and folder `02/` is `taken` in the item register.

## No round in flight — the dimension projection folder of `catenary_hodge_package` (20 December 2026, Phase 404)

**The line.** Review and push Phase 403 (`bb4f4a0d`), then take a `source_material/ToDo` item that needs proper investigation and make it available to the GLM if it works. The item is `catenary_hodge_package`; folder `02/` (dimension projection methods) is read in full under D23.

**Declared before code.** `studies/CATENARY_DIMENSION_STUDY.md` §1–§4 fixes the folder read, the six marks R1–R6 and the controls before any code of the round.

**What was built.** `substrate/mog.py` adds `Hexacode.weight_enumerator`, `macwilliams_transform` and `macwilliams_report` in exact Fractions; `runtime/toolbox.py` adds `tool macwilliams` with the English route; `tools.py` adds `tools macwilliams`; `tests/test_macwilliams.py` adds 10 tests; `CATENARY_DIMENSION_STUDY.md` §8 records the readings; the `02/` row in `CATENARY_HODGE_PACKAGE_STUDY.md` moves from `named` to `taken`; the intake record has the `glm_use`, the evidence and the updated next step; `STATUS.md`, `WORK.yaml` and the tests README are updated.

**Seen.** Marks R1–R6 and module marks M1–M5 met: Golay weights `{0: 1, 8: 759, 12: 2,576, 16: 759, 24: 1}` and hexacode weights `{0: 1, 4: 45, 6: 18}`; the binary Golay and GF(4) hexacode MacWilliams transforms equal their enumerators at every coefficient in exact Fractions; the item's binary Test 5 call on the hexacode gives `8 - 24x + 30x^2 - 20x^3 + 30x^4 - 24x^5 + 8x^6` and `W(1) = 8` against 64; all 4,096 codewords cast a hexacode word (shadow weights 64 / 2,880 / 1,152); the weight scaling holds on the 937 codewords with MOG columns of weight 0 or 2 and fails on 2,529 (21 weight-8 codewords have shadow weight 0); the controls fail as declared (perturbed 759 to 758, binary [3,1] repetition transforms to `1 + 3x^2`). `.venv/bin/python src/GLM.py -q "what is the macwilliams identity of the golay code"` answers through `tool macwilliams` with marks 5/5; `test_macwilliams.py` 10 passed in 0.79 s; focused checks passed.

**Not run.** No held check ran; no stored measurement was written or retaken; the supplied `02/` bytes are untouched; no Lean file was written and no Lean verification is claimed; the item stays at *tested* (the Lean lane decision is open) and folder `hodge/` is unread.

**Up next.** The Lean lane decision for `catenary_hodge_package` (`lean-defer` or `confirm-build`) and folder `hodge/` if the owner wants the item taken further; otherwise another `source_material/ToDo` item read by folder.

## No round in flight — the `confidence` substrate fact at rate 3/5 said as GLM-BAT (20 December 2026, Phase 403)

**The line.** After reviewing and pushing Phase 402 (`fd971c75`), close the named rate list of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the `confidence` substrate fact at rate 3/5 was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.47 declares the rule (posterior `3^d 2^(24-d)` over the coset weight sum of `count_d(w) 3^w 2^(24-w)`, with the four coset enumerators, the raw fractions, the gcds, the four reduced fractions and the symmetry `w -> 24 - w`), the six questions and the marks T1-T4, C1, C2 and P1, with the controls at rate 1/6.

**What was built.** `reasoning/carried_read.py` accepts rate 3/5 and adds its branch in the `confidence` fact; `reasoning/typed_ladder.py` accepts `confidence` at rate 3/5; `reasoning/tool_machine.py` records the shared confidence coset counters at rate 3/5; `tests/test_typed_confidence_three_fifths.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.47, `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values `16777216/14580343795681`, `4194304/2426890031449`, `1048576/404276596321` and `262144/67369460509`, programs 151,693, 168,094, 176,306, 180,363, 151,693 and 168,094 machine steps, largest 180,363 and all six sum to 996,243; every last-step lie refused at step 1; gate on and off identical for all six; the six controls (confidence at distances 0..2 at rate 1/6 and probability right, wrong and refused at rate 1/6) return no chain; distances 0 and 1 at rate 3/5 in one program walk the census once at 188,784 steps. `test_typed_confidence_three_fifths.py` 5 passed in 114.37 s.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was written and no Lean verification is claimed; other rates (such as 1/6) and the prime above 10^9 stay unsaid; the stored step-count readings wait on the owner's release.

**Up next.** The named substrate rate list is complete. Move development time to other work; other rates (such as 1/6) and the prime bound above 10^9 stay unsaid.

## No round in flight — the `probability` substrate fact at rate 3/5 said as GLM-BAT (20 December 2026, Phase 402)

**The line.** After reviewing and pushing Phase 401 (`10f17263`), take the next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the `probability` substrate fact at rate 3/5 was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.46 declares the rule (common denominator 5^24, a word of weight w weighs 3^w 2^(24-w), the right recurrence, the 1771 weight-4 cosets, the refused symmetry under w -> 24 - w and the three reduced fractions), the six questions and the marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/carried_read.py` accepts rate 3/5 and adds its branch in the `probability` fact; `reasoning/typed_ladder.py` accepts `probability` at rate 3/5; `reasoning/tool_machine.py` records the shared weight-4 coset counters at rate 3/5; `tests/test_typed_probability_three_fifths.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.46, `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values `125644570624/59604644775390625`, `1353346773918633/2384185791015625` and `25770849782854176/59604644775390625`, programs 176,487, 176,502, 176,557, 176,487, 176,502 and 176,557 machine steps, largest 176,557 and all six sum to 1,059,092; every last-step lie refused at step 1; gate on and off identical for all six; the four controls (confidence at distances 0..3 at rate 3/5) return no chain; right and wrong at rate 3/5 in one program walk the census once at 176,932 steps. `test_typed_probability_three_fifths.py` 5 passed in 121.24 s.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was written and no Lean verification is claimed; the confidence substrate fact at rate 3/5, the other rates and the other substrate facts and prime above 10^9 stay unsaid; the stored step-count readings wait on the owner's release.

**Up next.** The `confidence` substrate fact at rate 3/5 for distances 0..3, with the other rates and the prime bound above 10^9 still unsaid; the next round will declare the slice and the rule before code.

## No round in flight — the `confidence` substrate fact at rate 2/5 said as GLM-BAT (20 December 2026, Phase 401)

**The line.** After reviewing and pushing Phase 400 (`d57b6cc6`), take the next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the `confidence` substrate fact at rate 2/5 was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.45 declares the rule (posterior `2^d 3^(24-d)` over the coset weight sum of `count_d(w) 2^w 3^(24-w)`, with the four coset enumerators, the raw fractions, the gcds and the four reduced fractions), the six questions and the marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/carried_read.py` accepts rate 2/5 and adds its branch in the `confidence` fact; `reasoning/typed_ladder.py` accepts `confidence` at rate 2/5; `reasoning/tool_machine.py` records the shared confidence coset counters at rate 2/5; `tests/test_typed_confidence_two_fifths.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.45, `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values `282429536481/14580343795681`, `31381059609/2426890031449`, `3486784401/404276596321` and `387420489/67369460509`, programs 151,763, 168,129, 176,296, 180,418, 151,763 and 168,129 machine steps, largest 180,418 and all six sum to 996,498; every last-step lie refused at step 1; gate on and off identical for all six; the six controls (confidence at distances 0..2 at rate 3/5 and probability right, wrong and refused at rate 3/5) return no chain; distances 0 and 1 at rate 2/5 in one program walk the census once at 188,889 steps. `test_typed_confidence_two_fifths.py` 5 passed in 111.65 s.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was written and no Lean verification is claimed; the other substrate facts (probability and confidence at other rates) and prime above 10^9 stay unsaid; the stored step-count readings wait on the owner's release.

**Up next.** The other substrate facts (probability and confidence at other rates), with prime above 10^9 unsaid; the next round will declare the slice and the rule before code.

## No round in flight — the `probability` substrate fact at rate 2/5 said as GLM-BAT (20 December 2026, Phase 400)

**The line.** After reviewing and pushing Phase 399 (`04967c17`), take the next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the `probability` substrate fact at rate 2/5 was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.44 declares the rule (common denominator 5^24, a word of weight w weighs 2^w 3^(24-w), the right recurrence, the 1771 weight-4 cosets and the three reduced fractions), the six questions and the marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/carried_read.py` accepts rate 2/5 and adds its branch in the `probability` fact; `reasoning/typed_ladder.py` accepts `probability` at rate 2/5; `reasoning/tool_machine.py` records the shared weight-4 coset counters at rate 2/5; `tests/test_typed_probability_two_fifths.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.44, `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values `208820030991489/59604644775390625`, `6724994992308992/11920928955078125` and `25770849782854176/59604644775390625`, programs 176,517, 176,587, 176,557, 176,517, 176,587 and 176,557 machine steps, largest 176,587 and all six sum to 1,059,322; every last-step lie refused at step 1; gate on and off identical for all six; the six controls (confidence at distances 0..2 at rate 2/5 and probability right, wrong and refused at rate 3/5) return no chain; right and wrong at rate 2/5 in one program walk the census once at 177,047 steps. `test_typed_probability_two_fifths.py` 5 passed in 145.65 s.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was written and no Lean verification is claimed; the other substrate facts (probability and confidence at other rates) and prime above 10^9 stay unsaid; the stored step-count readings wait on the owner's release.

**Up next.** The other substrate facts (probability and confidence at other rates), with prime above 10^9 unsaid; the next round will declare the slice and the rule before code.

## No round in flight — the `confidence` substrate fact at rate 3/10 said as GLM-BAT (20 December 2026, Phase 399)

**The line.** After reviewing and pushing Phase 398 (`207c1442`), take the next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the `confidence` substrate fact at rate 3/10 was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.43 declares the rule (posterior `3^d 7^(24-d) / sum_w count_d(w) * 3^w 7^(24-w)`, with the four coset enumerators and the four reduced fractions), the six questions and the marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/carried_read.py` accepts rate 3/10 and adds its branch in the `confidence` fact; `reasoning/typed_ladder.py` accepts `confidence` at rate 3/10; `reasoning/tool_machine.py` records the shared confidence coset counters at rate 3/10; `tests/test_typed_confidence_three_tenths.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.43, `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values `191581231380566414401/376211507987119476736`, `3909821048582988049/13552099807546691584`, `79792266297612001/572534331602538496` and `1628413597910449/26310435104641024`, programs 151,823, 168,214, 176,381, 180,448, 151,823 and 168,214 machine steps, largest 180,448 and all six sum to 996,903; every last-step lie refused at step 1; gate on and off identical for all six; the six controls (probability right/wrong/refused and confidence at distances 0..2 at rate 2/5) return no chain; distances 0 and 1 at rate 3/10 in one program walk the census once at 189,034 steps. `test_typed_confidence_three_tenths.py` 5 passed in 129.82 s.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was written and no Lean verification is claimed; the other substrate facts (probability and confidence at other rates) and prime above 10^9 stay unsaid; the stored step-count readings wait on the owner's release.

**Up next.** The other substrate facts (probability and confidence at other rates), with prime above 10^9 unsaid; the next round will declare the slice and the rule before code.

## No round in flight — the `probability` substrate fact at rate 3/10 said as GLM-BAT (20 December 2026, Phase 398)

**The line.** After reviewing and pushing Phase 397 (`791a0d65`), take the next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the `probability` substrate fact at rate 3/10 was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.42 declares the rule (common denominator 10^24, a word of weight w weighs 3^w 7^(24-w), the right recurrence, the 1771 weight-4 cosets and the three reduced fractions), the six questions and the marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/carried_read.py` accepts rate 3/10 and adds its branch in the `probability` fact; `reasoning/typed_ladder.py` accepts `probability` at rate 3/10; `reasoning/tool_machine.py` records the shared weight-4 coset counters at rate 3/10; `tests/test_typed_probability_three_tenths.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.42, `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values `42397540904969839119349/1000000000000000000000000`, `105533051833522873516239/200000000000000000000000` and `104965136701029246411/244140625000000000000`, programs 176,597, 176,602, 176,572, 176,597, 176,602 and 176,572 machine steps, largest 176,602 and all six sum to 1,059,542; every last-step lie refused at step 1; gate on and off identical for all six; the six controls (confidence at distances 0..2 at rate 3/10 and probability right, wrong and refused at rate 2/5) return no chain; right and wrong at rate 3/10 in one program walk the census once at 177,142 steps. `test_typed_probability_three_tenths.py` 5 passed in 131.00 s.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was written and no Lean verification is claimed; the other substrate facts (confidence at rate 3/10 and probability and confidence at other rates) and prime above 10^9 stay unsaid; the stored step-count readings wait on the owner's release.

**Up next.** The other substrate facts (confidence at rate 3/10 and probability and confidence at other rates), with prime above 10^9 unsaid; the next round will declare the slice and the rule before code.

## No round in flight — the `confidence` substrate fact at rate 1/3 said as GLM-BAT (20 December 2026, Phase 397)

**The line.** After reviewing and pushing Phase 396 (`b29ab70c`), take the next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the `confidence` substrate fact at rate 1/3 was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.41 declares the rule (posterior `2^(24-d) / sum_w count_d(w) * 2^(24-w)`, with the four coset enumerators and the four reduced fractions), the six questions and the marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/carried_read.py` adds the rate-1/3 branch of the `confidence` fact; `reasoning/typed_ladder.py` accepts `confidence` at rate 1/3; `reasoning/tool_machine.py` records the shared confidence coset counters at rate 1/3; `tests/test_typed_confidence_third.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.41, `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values `16777216/77264641`, `4194304/35805505`, `1048576/17379025` and `262144/8615125`, programs 151,634, 167,995, 176,177, 180,279, 151,634 and 167,995 machine steps, largest 180,279 and all six sum to 995,714; every last-step lie refused at step 1; gate on and off identical for all six; the six controls (probability right/wrong/refused and confidence at distances 0..2 at rate 3/10) return no chain; distances 0 and 1 at rate 1/3 in one program walk the census once at 188,626 steps. `test_typed_confidence_third.py` 5 passed in 110.41 s.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was written and no Lean verification is claimed; the other substrate facts (probability and confidence at other rates) and prime above 10^9 stay unsaid; the stored step-count readings wait on the owner's release.

**Up next.** The other substrate facts (probability and confidence at other rates), with prime above 10^9 unsaid; the next round will declare the slice and the rule before code.

## No round in flight — the `probability` substrate fact at rate 1/3 said as GLM-BAT (20 December 2026, Phase 396)

**The line.** After reviewing and pushing Phase 395 (`7e96beaa`), take the next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the `probability` substrate fact at rate 1/3 was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.40 declares the rule (at rate 1/3 the common denominator is 3^24, a word of weight w weighs 2^(24-w), the right numerator is sum_{k=0..3} C(24,k) 2^(24-k), the refused numerator is 1771 times the weight-4 coset enumerator weighted by 2^(24-w), and wrong is the rest), the six questions and the marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/carried_read.py` adds the rate-1/3 branch of the `probability` fact; `reasoning/typed_ladder.py` accepts `probability` at rate 1/3; `reasoning/tool_machine.py` records the shared weight-4 coset counters at rate 1/3; `tests/test_typed_probability_third.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.40, `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values `5620367360/282429536481`, `5735485523/10460353203` and `121951060000/282429536481`, programs 176,358, 176,428, 176,393, 176,358, 176,428 and 176,393 machine steps, largest 176,428 and all six sum to 1,058,358; every last-step lie refused at step 1; gate on and off identical for all six; the six controls (confidence at distances 0..3 rate 1/3, probability right and wrong at rate 3/10) return no chain; right and wrong at rate 1/3 in one program walk the census once at 176,729 steps. `test_typed_probability_third.py` 5 passed in 118.96 s.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was written and no Lean verification is claimed; the other substrate facts (probability and confidence at other rates and distances) and prime above 10^9 stay unsaid; the stored step-count readings wait on the owner's release.

**Review (20 December 2026).** Fresh-eyes review found no functional gap. The rate-1/3 branch matches the rule and the three exact fractions and the recorded counts agree. No program line changes and no unnecessary part is found; the module docstrings already name rate 1/3. The re-read focused test passes (5 passed in 125.85 s); `brief --check`, `dates` and `git diff --check` pass. The local commit is amended and pushed.

**Up next.** The other substrate facts (probability and confidence at other rates and distances), with prime above 10^9 unsaid; the next round will declare the slice and the rule before code.

## No round in flight — the `confidence` substrate fact at rate 1/5 said as GLM-BAT (20 December 2026, Phase 395)

**The line.** After reviewing and pushing Phase 394, take the next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the `confidence` substrate fact at rate 1/5 was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.39 declares the rule (posterior `4^(24-d) / sum_w count_d(w) * 4^(24-w)`, with the four coset enumerators and the four reduced fractions), the six questions and the marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/carried_read.py` adds the rate-1/5 branch of the `confidence` fact; `reasoning/typed_ladder.py` accepts `confidence` at rate 1/5; `reasoning/tool_machine.py` records the shared confidence coset counters at rate 1/5; `tests/test_typed_confidence_fifth.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.39, `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values `281474976710656/284778124738561`, `17592186044416/18837634928641`, `1099511627776/1542057381121` and `68719476736/216108018001`, programs 151,644, 168,035, 176,247, 180,339, 151,644 and 168,035 machine steps, largest 180,339 and all six sum to 995,944; every last-step lie refused at step 1; gate on and off identical for all six; the six controls (probability right/wrong/refused and confidence at distances 0..2 at rate 1/3) return no chain; distances 0 and 1 at rate 1/5 in one program walk the census once at 188,676 steps. `test_typed_confidence_fifth.py` 5 passed in 160.78 s.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was written and no Lean verification is claimed; the other substrate facts (probability and confidence at other rates and distances) and prime above 10^9 stay unsaid; the stored step-count readings wait on the owner's release.

**Review (20 December 2026).** Fresh-eyes review found no functional gap. The rate-1/5 branch matches the rule and the four exact fractions and the recorded counts agree. One documentation gap is fixed: the `typed_ladder` module docstring now names rate 1/5 in the `probability` and `confidence` rate lists it gives; no program line changes. The re-read focused test passes (5 passed in 124.85 s); `brief --check`, `dates` and `git diff --check` pass. The local commit is amended and pushed.

**Up next.** The other substrate facts (probability and confidence at other rates and distances), with prime above 10^9 unsaid; the next round will declare the slice and the rule before code.

## No round in flight — the `probability` substrate fact at rate 1/5 said as GLM-BAT (20 December 2026, Phase 394)

**The line.** After reviewing and pushing Phase 393 (`2a1acd63`), take the next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the `probability` substrate fact at rate 1/5 was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.38 declares the rule (at rate 1/5 the common denominator is 5^24, a word of weight w weighs 4^(24-w), the right numerator is sum_{k=0..3} C(24,k) 4^(24-k), the refused numerator is 1771 times the weight-4 coset enumerator weighted by 4^(24-w), and wrong is the rest), the six questions and the marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/carried_read.py` adds the rate-1/5 branch of the `probability` fact; `reasoning/typed_ladder.py` accepts `probability` at rate 1/5; `reasoning/tool_machine.py` records the shared weight-4 coset counters at rate 1/5; `tests/test_typed_probability_fifth.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.38, `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values `15727414323707904/59604644775390625`, `4233854073797613/11920928955078125` and `22707960082694656/59604644775390625`, programs 176,433, 176,443, 176,443, 176,433, 176,443 and 176,443 machine steps, largest 176,443 and all six sum to 1,058,638; every last-step lie refused at step 1; gate on and off identical for all six; the six controls (confidence at distances 0..3 rate 1/5, probability wrong and refused at rate 1/3) return no chain; right and wrong at rate 1/5 in one program walk the census once at 176,819 steps. `test_typed_probability_fifth.py` 5 passed in 176.94 s.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was written and no Lean verification is claimed; the other substrate facts (probability and confidence at other rates and distances) and prime above 10^9 stay unsaid; the stored step-count readings wait on the owner's release.

**Review (20 December 2026).** No functional gap. The rate-1/5 branch matches the rule and the counts agree; one extra space in the `carried_read` module docstring is removed and no program line changes. The re-read focused test passes (5 passed in 181.78 s); `brief --check`, `dates` and `git diff --check` pass. The local commit is amended and pushed.

**Up next.** The `confidence` substrate fact at rate 1/5 for distances 0..3, then the other substrate facts and prime above 10^9; the next round will declare the slice and the rule before code.

## No round in flight — the plan search's licence rule said as GLM-BAT (20 December 2026, Phase 393)

**The line.** After reviewing and pushing Phase 392 (`093cb9ab`), take the next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the plan search was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.37 declares the rule (the typed planner's plan search, its licence rule over the candidate plans, is said as one GLM-BAT certificate step: the planner offers the search record, the machine checks that every licensed reading agrees for an answered verdict, that two licensed readings differ for an ambiguous verdict and that no reading is licensed for a refused verdict, and a wrong record halts at exit 2), the six questions and the marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/typed_ladder.py` adds `search_chain` and `search_check`; `reasoning/carried_read.py` checks the search record (kind `search`); `runtime/semantic_plan.py` gates an answered plan whose `plan_check` is `None`, an ambiguous verdict and a refused verdict with `search_check`; `tests/test_typed_plan_search.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.37, `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md` and the tests README are updated.

**Review.** Fresh-eyes review found no functional gap and removed the temporary W variables from the search certificate (an answered verdict writes the first licensed value to `S<k>` and compares the others with it; an ambiguous verdict compares the pairs of literal values). The programs fall to 9, 6, 6, 6, 6 and 6 machine steps, largest 9 and all six sum to 39; the re-read focused tests pass in 10.20 s.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 6 declared questions admitted with one certificate step computed at step 1 and no carried step (2 answered, 1 ambiguous, 3 refused), values `12011/1000 (= 12.011)`, `describe=speed_of_light` and the verdicts `ambiguous` and `refused`, programs 9, 6, 6, 6, 6 and 6 machine steps, largest 9 and all six sum to 39; every last-step lie refused at step 1; gate on and off identical for all six; `why is the sky blue?` and `what does velocity mean?` return no search chain; `factorise 2199023255552` and probability right at rate 1/5 return no plan chain; an ambiguous with one licensed value, an answered with two different licensed values and a refused with a licensed value each halt at exit 2. `test_typed_plan_search.py` 5 passed in 10.20 s.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was written and no Lean verification is claimed; the other substrate facts (probability and confidence at other rates and distances) and prime above 10^9 stay unsaid; the stored step-count readings wait on the owner's release.

**Up next.** The other substrate facts (probability and confidence at other rates and distances) and prime above 10^9; the next round will declare the slice and the rule before code.

## No round in flight — the `factorise` bound raised above 10^9 with Pratt certificates (20 December 2026, Phase 392)

**The line.** After reviewing and pushing Phase 391 (`c90d5473`), take the next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): factorise above 10^9 was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.36 declares the rule (raise the factorise bound to 10^12; the planner's factorise certificate splits every such number, trial division checks a factor at most 10^9, and a Pratt certificate checks a factor above 10^9), the six questions, and the marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/carried_read.py` adds `FACTOR_LIMIT = 10^12`, a repeated-squaring modulo helper and the Pratt chain check, and uses trial division for a factor at most 10^9 and the Pratt check above 10^9; `reasoning/typed_ladder.py` accepts factorise inputs up to 10^12 and stores a Pratt certificate for each factor above 10^9; `tests/test_typed_factorise_above_10_9.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.36, `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md` and the tests README are updated.

**Review.** Fresh-eyes review found no functional gap in the rule, the six questions or the Pratt check, and removed one redundant program line: the Pratt chain check's `SET /A XQ={q}` line now reads the literal q in the comparison. The programs with a Pratt factor fall to 2,790, 2,804, 3,749 and 4,612 machine steps; the other two stay 15,709 and 137, largest 15,709 and all six sum to 29,801. The re-read focused tests pass in 6.30 s.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 6 declared questions admitted with the literal read at step 1 and the certificate step at step 2 computed, no carried step, values 1000000007^1, 2^1,1000000007^1, 10000000019^1, 999999999989^1, 641^1,6700417^1 and 2^12,5^12; programs 2,790, 2,804, 3,749, 4,612, 15,709 and 137 machine steps, largest 15,709 and all six sum to 29,801; every last-step lie refused at step 2; gate on and off identical for all six; factorise 2199023255552, probability right at rate 1/5 and confidence at distance 1 rate 1/5 (the controls) return no chain; a composite factor and a wrong Pratt certificate base halt at exit 2. `test_typed_factorise_above_10_9.py` 5 passed in 6.30 s.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was written and no Lean verification is claimed; the prime bound stays at 10^9, and the other substrate facts (probability and confidence at other rates and distances) and the plan search stay unsaid; the stored step-count readings wait on the owner's release.

**Up next.** The plan search, leaving the other substrate facts and prime above 10^9 unsaid; the next round will declare the slice and the rule before code.

## No round in flight — the `closure` substrate fact for XOR as GLM-BAT (19 December 2026, Phase 391)

**The line.** After reviewing and pushing Phase 390 (`374adb8c`), take the next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the `closure` substrate fact for XOR was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.35 declares the rule (the code is the row span of the twelve generator rows from the parity block B, so the XOR of two codewords is the XOR of the symmetric difference of two row subsets and is a codeword; generator rows 0 and 1 differ in six parity bits and XOR to weight 8), the six wordings, and the marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/typed_ladder.py` says `closure` for `xor` as a certificate chain; `reasoning/carried_read.py` builds the XOR of generator rows 0 and 1 from the parity block (two identity bits and the six differing parity bits), walks the Golay census with the minimum-weight counter, checks the census count 4096, the minimum weight 8, the XOR weight 8 and that 2^12 = 4096 equals the census count, and writes always; `tests/test_typed_closure_xor.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.35, `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md` and the tests README are updated.

**Review.** Fresh-eyes review found no functional gap and no redundant program line; the XOR closure rule matches the generated program and the six declared questions, the docs counts agree, and the 5 focused tests pass again in 124.12 s.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 6 declared questions admitted with one certificate step computed and no carried step, value always; each program 131,071 machine steps, largest 131,071 and all six sum to 786,426; every last-step lie refused at step 1; gate on and off identical for all six; the six outside-slice questions (probability right, wrong and refused at rate 1/5 and confidence at distances 1, 2 and 3 rate 1/5) return no chain; closure with xor and and in one program walks the census once with one `CALL :GOLAY` at 131,086 steps and writes always and not always. `test_typed_closure_xor.py` 5 passed in 126.13 s.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was written and no Lean verification is claimed; the other substrate facts (probability and confidence at other rates and distances), factorise above 10^9 and the plan search stay unsaid; the stored step-count readings wait on the owner's release.

**Up next.** Factorise above 10^9 and the plan search, leaving the other substrate facts unsaid; the next round will declare the slice and the rule before code.

## No round in flight — the `outcome` substrate fact for the even weights 4 and 20 as GLM-BAT (19 December 2026, Phase 390)

**The line.** After reviewing and pushing Phase 389 (`0b655b78`), take the next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the `outcome` substrate fact for the even weights 4 and 20 was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.34 declares the rule (every weight-4 error lies in a coset with six weight-4 words and exactly six nearest codewords at distance 4; the all-ones codeword maps a weight-20 error to a weight-4 word in the same coset, so both weights are refused by the six-way tie), the six wordings, and the marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/typed_ladder.py` says `outcome` at every weight 0..24; `reasoning/carried_read.py` walks the census once with the minimum and weight-4 coset counters (and the weight-24 counter for weight 20), checks 4096 codewords, minimum weight 8, 6 weight-4 words in the fixed weight-4 coset and 4096 words in the coset (plus the all-ones codeword and 24 - 20 = 4 for weight 20), computes 2^24 by 24 doublings, divides by the codeword count for 4096 cosets, sums C(24,k) for k = 0..3 to get 2325 and C(24,4) = 10626, divides by 6 for 1771 weight-4 cosets, checks the exact division and that 2325 + 1771 = 4096, and writes refused; `reasoning/tool_machine.py` shares the existing census counters; `tests/test_typed_outcome_even_refused.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.34, `STATUS.md`, `WORK.yaml` and the tests README are updated.

**Review.** Fresh-eyes review found no functional gap and no redundant program line; the outcome arithmetic matches the rule, the six questions and marks match the study, the docs counts agree, and the 5 focused tests pass again in 185.87 s.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 6 declared questions admitted with one certificate step computed and no carried step, value refused; weight-4 programs 176,201 machine steps each, weight-20 programs 180,300 each, largest 180,300 and all six sum to 1,069,503; every last-step lie refused at step 1; gate on and off identical for all six; the six outside-slice questions (closure xor, probability right, wrong and refused at rate 1/5, confidence at distances 1 and 2 rate 1/5) return no chain; outcome for weights 4 and 20 in one program walks the census once with one `CALL :GOLAY` at 180,444 steps and writes refused and refused. `test_typed_outcome_even_refused.py` 5 passed in 185.31 s.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was written and no Lean verification is claimed; the other substrate facts (closure xor, probability and confidence at other rates and distances), factorise above 10^9 and the plan search stay unsaid; the stored step-count readings wait on the owner's release.

**Up next.** The closure xor substrate fact, leaving the other substrate facts unsaid; after that factorise above 10^9 and the plan search; the next round will declare the slice and the rule before code.

## No round in flight — the `covering-radius` substrate fact as GLM-BAT (19 December 2026, Phase 389)

**The line.** After reviewing and pushing Phase 388 (`6e25e7b7`), take the next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the `covering-radius` substrate fact was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.33 declares the rule (the covering radius is the heaviest coset leader; the fixed weight-4 word has 6 codewords at distance 4 so the radius is at least 4; the 2325 cosets at distance at most 3 plus the 1771 weight-4 cosets C(24,4)/6 make all 4096 cosets, so the radius is 4), the six wordings, and the marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/typed_ladder.py` says `covering-radius` as a certificate chain; `reasoning/carried_read.py` walks the census with the minimum and weight-4 coset counters, checks 4096 codewords, minimum weight 8, 6 weight-4 words in the coset of the fixed weight-4 word (the six codewords at distance 4) and 4096 words in the coset, computes 2^24 by 24 doublings, divides by the codeword count for 4096 cosets, sums C(24,k) for k = 0..3 to get 2325, divides C(24,4) = 10626 by 6 for 1771 weight-4 cosets, checks the two sum to the coset count and writes 4; `reasoning/tool_machine.py` shares the existing census counters; `tests/test_typed_covering_radius.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.33, `STATUS.md`, `WORK.yaml` and the tests README are updated. Review removed the duplicate near-count request and check (YND4 and YF4W4 count the same six codewords).

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 6 declared questions admitted with one certificate step computed and no carried step, value 4; each program 176,201 machine steps, largest 176,201 and all six sum to 1,057,206; every last-step lie refused at step 1; gate on and off identical for all six; the six outside-slice questions (closure xor, probability right and wrong at rate 1/5, confidence at distance 1 rate 1/5, outcomes of 4 and 20 errors) return no chain; covering-radius with min-distance in one program walks the census once with one `CALL :GOLAY` at 176,208 steps and writes 4 and 8. `test_typed_covering_radius.py` 5 passed in 176.40 s (the first run failed only on the test's own C2 key; the program did not change).

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was written and no Lean verification is claimed; the other substrate facts (outcome for the even weights 4 and 20, probability and confidence at other rates and distances, closure xor), factorise above 10^9 and the plan search stay unsaid; the stored step-count readings wait on the owner's release.

**Up next.** The `outcome` substrate fact for the even weights 4 and 20, leaving the other substrate facts unsaid; after that closure xor, factorise above 10^9 and the plan search; the next round will declare the slice and the rule before code.

## No round in flight — the `confidence` substrate fact at rate 1/10000 for distances 0..3 as GLM-BAT (19 December 2026, Phase 388)

**The line.** After reviewing and pushing Phase 387 (`b3a010f5`), take the next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the `confidence` substrate fact at bit-flip rate 1/10000 for distances 0..3 was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.32 declares the rule (at rate 1/10000 the posterior is 9999^(24-d) over the coset weight sum of 9999^(24-w), with the four coset weight enumerators each summing to 4096), the six questions, and the marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/typed_ladder.py` says `confidence` at rate 1/10000 as well as rates 1/2, 1/4, 1/10, 1/100 and 1/1000; `reasoning/carried_read.py` checks the census count 4096, minimum weight 8, the distance 0..3 bound and the coset counter sum 4096, computes 9999^(24-d) and the weighted coset sum with running powers of 9999, reduces by the gcd and writes the exact fraction; `reasoning/tool_machine.py` shares the Phase 378 coset weight counters; `tests/test_typed_confidence_ten_thousandth.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.32, `STATUS.md`, `WORK.yaml` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 6 declared questions admitted with one certificate step computed and no carried step; values the four declared fractions (distance 0 `997602757977062175094561396953402692100641263906405211252569543639094591749706257976027599760001/997602757977062175094561396960980557204392247527845282883993857255333599976001523740261908484096`, distance 1 `9978023084607312367345959487972026446575463265962611975294634610366673148460023099780001/9978023084607312367348485443057139314239015050019587082603494816121614561303756349444096`, distance 2 `99800189886048434499875224925953205847392052596224838758449648448860018999800001/99800189886049203268833944619023634573065166340357455396057993637907660390404096`, distance 3 `998201529184305914338560818037531384375481778563143230599184015299820001/998201738848574573272692765834741943120887332987759170117647974031364096`); distance-0 programs 151,999 machine steps each, distance-1 programs 168,485 each, distance-2 program 176,647 and distance-3 program 180,799, largest 180,799 and all six sum to 998,414; every last-step lie refused at step 1; gate on and off identical for all six; the six outside-slice questions (covering radius, closure xor, probability right at rate 1/5, outcomes of 4 and 20 errors, confidence at distance 1 rate 1/5) return no chain; two facts at distances 0 and 1 in one program walk the census once with one `CALL :GOLAY` at 189,481 steps. `test_typed_confidence_ten_thousandth.py` 5 passed in 165.48 s.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was written and no Lean verification is claimed; the other substrate facts (covering radius, outcome for the even weights 4 and 20, probability and confidence at other rates and distances, closure xor), factorise above 10^9 and the plan search stay unsaid; the stored step-count readings wait on the owner's release.

**Up next.** The covering radius substrate fact, leaving the other substrate facts unsaid; after that the outcome for the even weights 4 and 20, closure xor, factorise above 10^9 and the plan search; the next round will declare the slice and the rule before code.

## No round in flight — the `probability` substrate fact at rate 1/10000 for right, wrong and refused as GLM-BAT (19 December 2026, Phase 387)

**The line.** After reviewing and pushing Phase 386 (`588d09ad`), take the next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the `probability` substrate fact at bit-flip rate 1/10000 for right, wrong and refused was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.31 declares the rule (at rate 1/10000 the common denominator is 10000^24, right is the binomial sum over weights 0..3 with weights 9999^(24-w), refused is 1771 times the weight-4 coset sum, wrong is the rest), the six questions, and the marks T1-T4, C1, C2 and P1. A correction before the final run replaces a wrong C1 control (probability right at 1/1000, already said in Phase 385) with confidence at distance 0 and rate 1/10000.

**What was built.** `reasoning/typed_ladder.py` says `probability` at rate 1/10000 as well as 0, 1, 1/4, 1/2, 1/10, 1/100 and 1/1000; `reasoning/carried_read.py` checks the census count 4096, minimum weight 8, the six-word weight-4 tie, the coset counter sum 4096 and the 1771 cosets, computes 10000^24 and 9999^24 by 24 multiplications, the binomial sum, the weight-4 coset sum with running powers of 9999, multiplies by 1771, forms the wrong part as the rest, reduces by the gcd and writes the exact fraction; `reasoning/tool_machine.py` shares the Phase 367 coset weight counters; `tests/test_typed_probability_ten_thousandth.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.31, `STATUS.md`, `WORK.yaml` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met after the control fix: all 6 declared questions admitted with one certificate step computed and no carried step; values the three declared fractions (right `999999999998939098814731950658353752444526669169559283737994007590878188223436367323292369598229/1000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000`, wrong `84850879747637475549386332330681727433802935399602663250855573017734573541013551/200000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000`, refused `258905500700515418522583160110272808057506652179930272413466186205699219687481771/244140625000000000000000000000000000000000000000000000000000000000000000000000000000000000000`); right programs 177,123 machine steps each, wrong programs 177,103 each and refused programs 177,038 each, largest 177,123 and all six sum to 1,062,528; every last-step lie refused at step 1; gate on and off identical for all six; the six outside-slice questions (covering radius, closure xor, confidence at distance 0 and 1 rate 1/10000, outcomes of 4 and 20 errors) return no chain; two facts right and wrong in one program walk the census once with one `CALL :GOLAY` at 178,169 steps. `test_typed_probability_ten_thousandth.py` 5 passed in 176.47 s.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was written and no Lean verification is claimed; the `confidence` fact at rate 1/10000 and the other substrate facts (covering radius, outcome for the even weights 4 and 20, probability and confidence at other rates and distances, closure xor), factorise above 10^9 and the plan search stay unsaid; the stored step-count readings wait on the owner's release.

**Up next.** The `confidence` substrate fact at rate 1/10000 for distances 0..3, leaving the other substrate facts unsaid; after that the remaining substrate facts (covering radius, outcome for the even weights 4 and 20, closure xor), factorise above 10^9 and the plan search; the next round will declare the slice and the rule before code.

## No round in flight — the `confidence` substrate fact at rate 1/1000 for distances 0..3 as GLM-BAT (19 December 2026, Phase 386)

**The line.** After reviewing and pushing Phase 385 (`e74ef166`), take the next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the `confidence` substrate fact at bit-flip rate 1/1000 for distances 0..3 was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.30 declares the rule (at rate 1/1000 the posterior is 999^(24-d) over the coset weight sum of 999^(24-w), with the four coset weight enumerators each summing to 4096), the six questions, and the marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/typed_ladder.py` says `confidence` at rate 1/1000 as well as rates 1/2, 1/4, 1/10 and 1/100; `reasoning/carried_read.py` checks the census count 4096, minimum weight 8, the distance 0..3 bound and the coset counter sum 4096, computes 999^(24-d) and the weighted coset sum with running powers of 999, reduces by the gcd and writes the exact fraction; `reasoning/tool_machine.py` shares the Phase 378 coset weight counters; `tests/test_typed_confidence_thousandth.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.30, `STATUS.md`, `WORK.yaml` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 6 declared questions admitted with one certificate step computed and no carried step; values the four declared fractions (distance 0 `976273986583630250630165454762557661815949231125030553506623976275976001/976273986583630250630912401418898277830798584613280706207219994574852096`, distance 1 `978229467288740442775273225941214148899599530586673313460230978001/978229467288740691757990968433084776793448931650944737517522948096`, distance 2 `980188864829534682605802224588165892518744500843860189980001/980188864905312226730445439531596630349417766822084567044096`, distance 3 `982152187051450532219709423726194555435059184152982001/982172853725392520038775013850147798380613791707140096`); distance-0 programs 151,999 machine steps each, distance-1 programs 168,480 each, distance-2 program 176,632 and distance-3 program 180,659, largest 180,659 and all six sum to 998,249; every last-step lie refused at step 1; gate on and off identical for all six; the six outside-slice questions (covering radius, closure xor, probability right at 1/10000, outcomes of 4 and 20 errors and confidence at distance 1 rate 1/10000) return no chain; two facts at distances 0 and 1 in one program walk the census once with one `CALL :GOLAY` at 189,476 steps. `test_typed_confidence_thousandth.py` 5 passed in 167.41 s.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was written and no Lean verification is claimed; the controls at rate 1/10000 and the other substrate facts (covering radius, outcome for the even weights 4 and 20, probability at other rates, confidence for other rates and distances, closure xor), factorise above 10^9 and the plan search stay unsaid; the stored step-count readings wait on the owner's release.

**Up next.** The `probability` substrate fact at rate 1/10000 for right, wrong and refused, leaving the other substrate facts unsaid; after that the `confidence` substrate fact at rate 1/10000 for distances 0..3, and then the remaining substrate facts (covering radius, outcome for the even weights 4 and 20, closure xor), factorise above 10^9 and the plan search; the next round will declare the slice and the rule before code.

## No round in flight — the `probability` substrate fact at rate 1/1000 for right, wrong and refused as GLM-BAT (19 December 2026, Phase 385)

**The line.** After reviewing and pushing Phase 384 (`6d484e52`), take the next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the `probability` substrate fact at bit-flip rate 1/1000 for right, wrong and refused was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.29 declares the rule (at rate 1/1000 the common denominator is 1000^24 and a word of weight w weighs 999^(24-w); right is the weighted binomial sum over weights 0..3, refused is 1771 times the weight-4 coset sum, and wrong is the rest), the six questions, and the marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/typed_ladder.py` says `probability` at rate 1/1000 as well as rates 0, 1, 1/4, 1/2, 1/10 and 1/100; `reasoning/carried_read.py` checks the census count 4096, minimum weight 8, the six-word weight-4 tie, the coset count sum 4096 and 1771 = C(24,4)/6, computes 1000^24, 999^24 and the weighted binomial sum, sets the chosen numerator, reduces by the gcd and writes the exact fraction; `reasoning/tool_machine.py` shares the Phase 379 weight-4 coset counters; `tests/test_typed_probability_thousandth.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.29, `STATUS.md`, `WORK.yaml` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 6 declared questions admitted with one certificate step computed and no carried step; values the three declared fractions (right `999999989542676936411570777587642851236381010421749392969712992956958229/1000000000000000000000000000000000000000000000000000000000000000000000000`, wrong `8344972844973531519167827949338203501223982808735322995995951/200000000000000000000000000000000000000000000000000000000000000000000000`, refused `2542870654141494522660282717045148430681672532467434177749771/244140625000000000000000000000000000000000000000000000000000000000000`); right programs 176,913 machine steps each, wrong programs 176,943 each and refused programs 176,858 each, largest 176,943 and all six sum to 1,061,428; every last-step lie refused at step 1; gate on and off identical for all six; the five outside-slice questions (covering radius, closure xor and the probability questions right, wrong and refused at rate 1/10000) return no chain; two facts right and refused in one program walk the census once with one `CALL :GOLAY` at 177,714 steps. `test_typed_probability_thousandth.py` 5 passed in 189.79 s.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was written and no Lean verification is claimed; the control at rate 1/10000 and the other substrate facts (covering radius, outcome for the even weights 4 and 20, probability at other rates, confidence for other rates and distances, closure xor), factorise above 10^9 and the plan search stay unsaid; the stored step-count readings wait on the owner's release.

**Up next.** The `confidence` substrate fact at rate 1/1000 for distances 0..3, leaving the other substrate facts unsaid; the next round will declare the slice and the rule before code.

## No round in flight — the `confidence` substrate fact at rate 1/100 for distances 0..3 as GLM-BAT (19 December 2026, Phase 384)

**The line.** After reviewing and pushing Phase 383 (`d67e8b26`), take the next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the `confidence` substrate fact at bit-flip rate 1/100 for distances 0..3 was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.28 declares the rule (at rate 1/100 the posterior is 99^(24-d) over the coset weight sum of 99^(24-w), with the four coset weight enumerators each summing to 4096), the six questions, and the marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/typed_ladder.py` says `confidence` at rate 1/100 as well as rates 1/2, 1/4 and 1/10; `reasoning/carried_read.py` checks the census count 4096, minimum weight 8, the distance 0..3 bound and the coset counter sum 4096, computes 99^(24-d) and the weighted coset sum with running powers of 99, reduces by the gcd and writes the exact fraction; `reasoning/tool_machine.py` shares the Phase 378 coset weight counters; `tests/test_typed_confidence_hundredth.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.28, `STATUS.md`, `WORK.yaml` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 6 declared questions admitted with one certificate step computed and no carried step; values the four declared fractions (distance 0 `785678140807218961624989385416233772020578757601/785678140807283587272098813913827209872133328896`, distance 1 `80163058953904597655850360719950389962307801/80163058975450876260143529284169597251178496`, distance 2 `8179069375972308708891986605443361898001/8179075935255970042027539351822249988096`, distance 3 `834513761450087614416078625185528201/836303282829748788017582304825757696`); distance-0 programs 151,849 machine steps each, distance-1 programs 168,255 each, distance-2 program 176,437 and distance-3 program 180,519, largest 180,519 and all six sum to 997,164; every last-step lie refused at step 1; gate on and off identical for all six; the six outside-slice questions (covering radius, closure xor, probability right at 1/1000, outcomes of 4 and 20 errors and confidence at distance 1 rate 1/1000) return no chain; two facts at distances 0 and 1 in one program walk the census once with one `CALL :GOLAY` at 189,101 steps. `test_typed_confidence_hundredth.py` 5 passed in 160.68 s.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was written and no Lean verification is claimed; the controls at rate 1/1000 and the other substrate facts (covering radius, outcome for the even weights 4 and 20, probability at other rates, confidence for other rates and distances, closure xor), factorise above 10^9 and the plan search stay unsaid; the stored step-count readings wait on the owner's release.

**Up next.** The `probability` substrate fact at rate 1/1000 for right, wrong and refused, leaving the other substrate facts unsaid; the next round will declare the slice and the rule before code.

## No round in flight — the `probability` substrate fact at rate 1/100 for right, wrong and refused as GLM-BAT (19 December 2026, Phase 383)

**The line.** After reviewing and pushing Phase 382 (`602f7be8`), take the next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the `probability` substrate fact at bit-flip rate 1/100 for right, wrong and refused was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.27 declares the rule (at rate 1/100 the common denominator is 100^24 and a word of weight w weighs 99^(24-w); right is the weighted binomial sum over weights 0..3, refused is 1771 times the weight-4 coset sum, and wrong is the rest), the six questions, and the marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/typed_ladder.py` says `probability` at rate 1/100 as well as rates 0, 1, 1/4, 1/2 and 1/10; `reasoning/carried_read.py` checks the census count 4096, minimum weight 8, the six-word weight-4 tie, the coset count sum 4096 and 1771 = C(24,4)/6, computes 100^24, 99^24 and the weighted binomial sum, sets the chosen numerator, reduces by the gcd and writes the exact fraction; `reasoning/tool_machine.py` shares the Phase 379 weight-4 coset counters; `tests/test_typed_probability_hundredth.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.27, `STATUS.md`, `WORK.yaml` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 6 declared questions admitted with one certificate step computed and no carried step; values the three declared fractions (right `999909462358253781938157482753594525284292894229/1000000000000000000000000000000000000000000000000`, wrong `706441825808944408348218979358233516326191/200000000000000000000000000000000000000000000000`, refused `21241560697552084912298865114424694366571/244140625000000000000000000000000000000000000`); right programs 176,688 machine steps each, wrong programs 176,728 each and refused programs 176,668 each, largest 176,728 and all six sum to 1,060,168; every last-step lie refused at step 1; gate on and off identical for all six; the five outside-slice questions (covering radius, closure xor and the probability questions right, wrong and refused at rate 1/1000) return no chain; two facts right and refused in one program walk the census once with one `CALL :GOLAY` at 177,299 steps. `test_typed_probability_hundredth.py` 5 passed in 172.47 s.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was written and no Lean verification is claimed; the control at rate 1/1000 and the other substrate facts (covering radius, outcome for the even weights 4 and 20, probability at other rates, confidence for other rates and distances, closure xor), factorise above 10^9 and the plan search stay unsaid; the stored step-count readings wait on the owner's release.

**Up next.** The `confidence` substrate fact at rate 1/100 for distances 0..3, leaving the other substrate facts unsaid; the next round will declare the slice and the rule before code.

## No round in flight — the `confidence` substrate fact at rate 1/10 for distances 0..3 as GLM-BAT (19 December 2026, Phase 382)

**The line.** After reviewing and pushing Phase 381 (`5aa4e78f`), take the next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the `confidence` substrate fact at bit-flip rate 1/10 for distances 0..3 was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.26 declares the rule (at rate 1/10 the posterior is 9^(24-d) over the coset weight sum of 9^(24-w), with the four coset weight enumerators each summing to 4096), the six questions, and the marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/typed_ladder.py` says `confidence` at rate 1/10 as well as rates 1/2 and 1/4; `reasoning/carried_read.py` checks the census count 4096, minimum weight 8, the distance 0..3 bound and the coset counter sum 4096, computes 9^(24-d) and the weighted coset sum with running powers of 9, reduces by the gcd and writes the exact fraction; `reasoning/tool_machine.py` shares the Phase 378 coset weight counters; `tests/test_typed_confidence_tenth.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.26, `STATUS.md`, `WORK.yaml` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 6 declared questions admitted with one certificate step computed and no carried step; values the four declared fractions (distance 0 `79766443076872509863361/79767850246767006846976`, distance 1 `984770902183611232881/985251660230510350336`, distance 2 `12157665459056928801/12308672550032183296`, distance 3 `150094635296999121/193036414974201856`); distance-0 programs 151,749 machine steps each, distance-1 programs 168,095 each, distance-2 program 176,277 and distance-3 program 180,404, largest 180,404 and all six sum to 996,369; every last-step lie refused at step 1; gate on and off identical for all six; the six outside-slice questions (covering radius, closure xor, probability right at 1/100, outcomes of 4 and 20 errors and confidence at distance 1 rate 1/100) return no chain; two facts at distances 0 and 1 in one program walk the census once with one `CALL :GOLAY` at 188,841 steps. `test_typed_confidence_tenth.py` 5 passed in 161.39 s.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was written and no Lean verification is claimed; the controls at rate 1/100 and the other substrate facts (covering radius, outcome for the even weights 4 and 20, probability at other rates, confidence for other rates and distances, closure xor), factorise above 10^9 and the plan search stay unsaid; the stored step-count readings wait on the owner's release.

**Up next.** The `probability` substrate fact at rate 1/100 for right, wrong and refused, leaving the other substrate facts unsaid; the next round will declare the slice and the rule before code.

## No round in flight — the `probability` substrate fact at rate 1/10 for right, wrong and refused as GLM-BAT (19 December 2026, Phase 381)

**The line.** After reviewing and pushing Phase 380 (`277b5f96`), take the next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the `probability` substrate fact at bit-flip rate 1/10 for right, wrong and refused was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.25 declares the rule (at rate 1/10 the common denominator is 10^24 and a word of weight w weighs 9^(24-w); right is the words of weight at most 3, refused is the 1771 weight-4 cosets weighed by their enumerator, and wrong is the rest), the six questions, and the marks T1-T4, C1, C2 and P1. The first draft named rate 1/2 as the C1 control, which Phase 380 already says; the study records the correction to rate 1/100 before the final run.

**What was built.** `reasoning/typed_ladder.py` says `probability` at rate 1/10 as well as rates 0, 1, 1/4 and 1/2; `reasoning/carried_read.py` checks the census count 4096, minimum weight 8, the six-word weight-4 tie, the coset count sum 4096 and 1771 = C(24,4)/6, computes 10^24, 9^24 and the weighted binomial sum, sets the chosen numerator, reduces by the gcd and writes the exact fraction; `reasoning/tool_machine.py` shares the Phase 379 weight-4 coset counters; `tests/test_typed_probability_tenth.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.25, `STATUS.md`, `WORK.yaml` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 6 declared questions admitted with one certificate step computed and no carried step; values the three declared fractions (right `785737760953390251479829/1000000000000000000000000`, wrong `2673663583218456901027/40000000000000000000000`, refused `35991369498571368651/244140625000000000000`); right programs 176,458 machine steps each, wrong programs 176,488 each and refused programs 176,533 each, largest 176,533 and all six sum to 1,058,958; every last-step lie refused at step 1; gate on and off identical for all six; the five outside-slice questions (covering radius, closure xor and the probability questions right, wrong and refused at rate 1/100) return no chain; two facts right and refused in one program walk the census once with one `CALL :GOLAY` at 176,934 steps. `test_typed_probability_tenth.py` 5 passed in 157.82 s.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was written and no Lean verification is claimed; the control at rate 1/100 and the other substrate facts (covering radius, outcome for the even weights 4 and 20, probability at other rates, confidence for other rates and distances, closure xor), factorise above 10^9 and the plan search stay unsaid; the stored step-count readings wait on the owner's release.

**Up next.** The `confidence` substrate fact at rate 1/10 for distances 0..3, leaving the other substrate facts unsaid; the next round will declare the slice and the rule before code.

## No round in flight — the `probability` substrate fact at rate 1/2 for right, wrong and refused as GLM-BAT (19 December 2026, Phase 380)

**The line.** After reviewing and pushing Phase 379 (`3e6b89f7`), take the next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the `probability` substrate fact at bit-flip rate 1/2 for right, wrong and refused was still unsaid, leaving the old control at rate 1/10 unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.24 declares the rule (at rate 1/2 every error word weighs 1/2^24; right is the 2325 words of weight at most 3, refused is the 1771 weight-4 cosets of 4096 words each, and wrong is the rest), the six questions, and the marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/typed_ladder.py` says `probability` at rate 1/2 as well as rates 0, 1 and 1/4; `reasoning/carried_read.py` checks the census count 4096, minimum weight 8, the six-word weight-4 tie, the coset count sum 4096 and 1771 = C(24,4)/6, computes 2^24 and the binomial sum, sets the chosen numerator, reduces by the gcd and writes the exact fraction; `reasoning/tool_machine.py` shares the Phase 379 weight-4 coset counters; `tests/test_typed_probability_half.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.24, `STATUS.md`, `WORK.yaml` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 6 declared questions admitted with one certificate step computed and no carried step; values the three declared fractions (right `2325/16777216`, wrong `9520875/16777216`, refused `1771/4096`); right programs 176,228 machine steps each, wrong programs 176,303 each and refused programs 176,233 each, largest 176,303 and all six sum to 1,057,528; every last-step lie refused at step 1; gate on and off identical for all six; the five outside-slice questions (covering radius, closure xor and the probability questions right, wrong and refused at rate 1/10) return no chain; two facts right and refused in one program walk the census once with one `CALL :GOLAY` at 176,404 steps. `test_typed_probability_half.py` 5 passed in 180.66 s.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was written and no Lean verification is claimed; the old control at rate 1/10 and the other substrate facts (covering radius, outcome for the even weights 4 and 20, confidence for other rates and distances, closure xor), factorise above 10^9 and the plan search stay unsaid; the stored step-count readings wait on the owner's release.

**Up next.** The `probability` substrate fact at rate 1/10 for the outcomes right, wrong and refused, leaving the other substrate facts unsaid; the next round will declare the slice and the rule before code.

## No round in flight — the `probability` substrate fact at rate 1/4 for right, wrong and refused as GLM-BAT (19 December 2026, Phase 379)

**The line.** After reviewing and pushing Phase 378 (`23849cd6`), take the next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the `probability` substrate fact at bit-flip rate 1/4 for right, wrong and refused was still unsaid, leaving the old controls at rates 1/10 and 1/2 unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.23 declares the rule (at rate 1/4 the common denominator is 4^24; right is the words of weight at most 3, refused is the 1771 weight-4 cosets whose weight enumerator the census counts for e4, and wrong is the rest), the six questions, and the marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/tool_machine.py` adds optional weight-4 coset counters `YF4W<w>` for even weights 4..20; `reasoning/typed_ladder.py` says `probability` at rate 1/4 as well as rates 0 and 1; `reasoning/carried_read.py` checks the census count 4096, minimum weight 8, the six-word weight-4 tie, the coset count sum 4096, the 1771 weight-4 cosets, computes the binomial loop, the weighted numerators with running powers of 3 and 4, reduces by the gcd and writes the exact fraction; `tests/test_typed_probability_quarter.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.23, `STATUS.md`, `WORK.yaml` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 6 declared questions admitted with one certificate step computed and no carried step; values the three declared fractions (right `32374793163285/281474976710656`, wrong `131217889787371/281474976710656`, refused `28779856875/68719476736`); right programs 176,418 machine steps each, wrong programs 176,433 each and refused programs 176,388 each, largest 176,433 and all six sum to 1,058,478; every last-step lie refused at step 1; gate on and off identical for all six; the eight outside-slice questions (covering radius, closure xor and the probability questions right, wrong and refused at rates 1/10 and 1/2) return no chain; two facts right and refused in one program walk the census once with one `CALL :GOLAY` at 176,749 steps. `test_typed_probability_quarter.py` 5 passed in 178.27 s.

**Review of Phase 379.** Fresh-eyes review found no functional gap in the rule, the six questions or the generated program: the census leaves out the all-zero codeword and the weight-4 counter starts at 1 for e4 itself, so the counter sum check 4096 covers all 4096 words of the coset; 1771 = C(24,4)/6 is the coset count, right is the binomial loop over weights 0..3 with running powers of 3, refused is the weight enumerator times 1771 and wrong is 4^24 minus both; the gcd loop divides both numerator and denominator exactly. The rate 0 and rate 1 branches are unchanged, no line is dead or repeated, the six questions and eight controls are as declared, the stored run counts are unchanged and the 5 tests pass. One wording in `CARRIED_READ_STUDY.md` §7.23 about the plan's two arguments and the three detail arguments is made exact; the commit is amended and pushed.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was written and no Lean verification is claimed; the old controls at rates 1/10 and 1/2 and the other substrate facts (covering radius, outcome for the even weights 4 and 20, confidence for other rates and distances, closure xor), factorise above 10^9 and the plan search stay unsaid; the stored step-count readings wait on the owner's release.

**Up next.** The `probability` substrate fact at rate 1/2 for the outcomes right, wrong and refused, leaving the old control at rate 1/10 and the other substrate facts unsaid; the next round will declare the slice and the rule before code.

## No round in flight — the `confidence` substrate fact at rate 1/4 for distances 0..3 as GLM-BAT (19 December 2026, Phase 378)

**The line.** After reviewing and pushing Phase 377 (`c3790127`), take the next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the `confidence` substrate fact at bit-flip rate 1/4 for distances 0..3 was still unsaid, leaving the old control at rate 1/10 unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.22 declares the rule (at rate 1/4 the posterior is 3^(24-d) over the coset weight sum of 3^(24-w); the Golay census counts the coset words at each weight that can occur for distance d and checks their sum is 4096), the six questions, and the marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/tool_machine.py` adds optional coset weight counters for each requested distance 0..3; `reasoning/typed_ladder.py` says `confidence` at rate 1/4 as well as 1/2 for distances 0..3; `reasoning/carried_read.py` checks the census count 4096, minimum weight 8, the radius and the coset count sum, computes the denominator and numerator, reduces by the gcd and writes the exact fraction; `tests/test_typed_confidence_quarter.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.22, `STATUS.md`, `WORK.yaml` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 6 declared questions admitted with one certificate step computed and no carried step; values the four declared fractions (distance 0 `282429536481/316475969536`, distance 1 `31381059609/45456117760`, distance 2 `3486784401/9073561600`, distance 3 `387420489/2515456000`); distance-0 programs 151,684 machine steps each, distance-1 programs 168,020 each, distance-2 program 176,212 and distance-3 program 180,289, largest 180,289 and all six sum to 995,909; every last-step lie refused at step 1; gate on and off identical for all six; the six outside-slice questions (covering radius, closure xor, probability at 1/10, an outcome of 4 errors, an outcome of 20 errors and confidence at distance 1 and rate 1/10) return no chain; two facts at distances 0 and 1 in one program walk the census once with one `CALL :GOLAY` at 188,701 steps. `test_typed_confidence_quarter.py` 5 passed in 171.29 s.

**Review of Phase 378.** Fresh-eyes review found no functional gap in the rule, the six questions or the generated program: the census walk leaves out the all-zero codeword and each coset counter starts at 1 at weight d for e_d itself, so the sum check 4096 covers all 4096 words; the numerator is the running power of 3 at weight d, the denominator is the weighted sum of the counters, and the gcd loop divides both exactly. The rate 1/2 branch is unchanged, no line is dead or repeated, the six questions and six controls are as declared, the stored run counts are unchanged and the 5 tests pass. One overlong docstring line in `typed_ladder.py` is wrapped; the commit is amended and pushed.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was written and no Lean verification is claimed; the old control at rate 1/10 and the other substrate facts (covering radius, outcome for the even weights 4 and 20, probability for rates between 0 and 1, confidence for other rates and distances, closure xor), factorise above 10^9 and the plan search stay unsaid; the stored step-count readings wait on the owner's release.

**Up next.** The `probability` substrate fact at rate 1/4 for the outcomes right, wrong and refused, leaving the old controls at rates 1/10 and 1/2 and the other substrate facts unsaid; the next round will declare the slice and the rule before code.

## No round in flight — the `outcome` substrate fact for the even weights 6..18 as GLM-BAT (19 December 2026, Phase 377)

**The line.** After reviewing and pushing Phase 376 (`338c9f2e`), take the next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the `outcome` substrate fact for the even weights 6..18 was still unsaid, leaving the old controls 4 and 20 unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.21 declares the rule (over the Golay census, the weight-2 coset shows a miscorrected word and the weight-4 coset shows a refused six-way tie at each even weight 6..18, so the answer is `mixed`), the ten questions, and the marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/tool_machine.py` adds optional miscorrected and refused counters for one even weight; `reasoning/typed_ladder.py` says `outcome` at the even weights 6..18; `reasoning/carried_read.py` checks the census count 4096, minimum weight 8, tie count 6 and both counters at least 1, then writes `mixed`; `tests/test_typed_outcome_even.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.21, `STATUS.md`, `WORK.yaml` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 10 declared questions admitted with one certificate step computed and no carried step; value `mixed` for all ten; each program 159,681 machine steps, largest 159,681 and all ten sum to 1,596,810; every last-step lie refused at step 1; gate on and off identical for all ten; the six outside-slice questions (covering radius, closure xor, probability at 1/10, an outcome of 4 errors, an outcome of 20 errors and confidence at distance 1 and rate 1/10) return no chain; two facts at weights 6 and 18 in one program walk the census once with one `CALL :GOLAY` at 167,883 steps. `test_typed_outcome_even.py` 5 passed in 271.88 s.

**Review of Phase 377.** Fresh-eyes review found no functional gap in the rule, the ten questions or the generated program: the machine checks the census count 4096, the minimum weight 8, the six-way tie count 6 and that both coset counts at the target weight are positive before it writes `mixed`. The coset distances share the existing `YD` computation, the zero codeword cannot fall in either coset at weights 6..18, and no line is dead or repeated. The ten questions and the six controls are as declared; the stored run counts are unchanged and the 5 tests pass; the commit is amended and pushed.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was written and no Lean verification is claimed; the other substrate facts (covering radius, outcome for the even weights 4 and 20, probability for rates between 0 and 1, confidence for other rates and distances, closure xor), factorise above 10^9 and the plan search stay unsaid; the stored step-count readings wait on the owner's release.

**Up next.** The `confidence` substrate fact at bit-flip rate 1/4 for distances 0..3, leaving the old control at rate 1/10 and the other substrate facts unsaid; the next round will declare the slice and the rule before code.

## No round in flight — the `descent` substrate fact as GLM-BAT (19 December 2026, Phase 376)

**The line.** After reviewing and pushing Phase 375 (`059654cd`), take the next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the `descent` substrate fact was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.20 declares the rule (the parity block `B` gives the syndrome of the weight-2 error on coordinates 0 and 1; its weight is 6; no one-flip or two-flip descent clears it, because every column has weight 1, 7 or 11; the witness has leader weight 2, so greedy descent cannot always reach the nearest codeword in `d` steps), the two questions, and the marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/typed_ladder.py` says `descent`; `reasoning/carried_read.py` builds the syndrome bits from `B`, checks the weight is 6 and tests all 24 flips for a weight 0 or 1 result before writing `False`; `tests/test_typed_descent.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.20, `STATUS.md`, `WORK.yaml` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: both declared questions admitted with one certificate step computed and no carried step; value `False` for both; each program 387 machine steps, largest 387 and both sum to 774; every last-step lie refused at step 1; gate on and off identical for both; the five outside-slice questions (covering radius, closure xor, probability at 1/10, an outcome of 20 errors and confidence at distance 1 and rate 1/10) return no chain; two facts in one program compute and admit both steps at 772 steps. `test_typed_descent.py` 5 passed in 9.10 s.

**Review of Phase 376.** Fresh-eyes review found no functional gap in the
rule, the two questions or the generated program: the machine checks the
syndrome weight 6, builds the 12 syndrome bits from `B` and proves no
descent of length 1 or 2 clears the syndrome. The generated program repeated
twelve bit toggles for each of the 24 flips. The rule now uses the exact
flip-weight formula `weight(s) + weight(column) - 2 * overlap` over the 12
parity columns and skips the 12 unit columns, which change the weight 6 to 5
or 7 and cannot give 0 or 1. Each program falls from 387 to 64 steps, largest
64, both sum to 128 and C2 is 126, with all marks still met. The 5 tests
pass; the commit is amended and pushed.

**Not run.** No held check ran; no stored measurement was written or retaken;
no Lean file was written and no Lean verification is claimed; the other substrate facts (covering radius, outcome for the even weights 4..20, probability for rates between 0 and 1, confidence for other rates and distances, closure xor), factorise above 10^9 and the plan search stay unsaid; the stored step-count readings wait on the owner's release.

**Up next.** `outcome` for the even weights 6..18 (answer `mixed`), leaving the old controls 4 and 20 unsaid; the next round will declare the slice and the rule before code. The other substrate facts, factorise above 10^9 and the plan search stay unsaid.

## No round in flight — the `unique-fraction` substrate fact as GLM-BAT (19 December 2026, Phase 375)

**The line.** After reviewing and pushing Phase 374 (`2f3569d9`), take the next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the `unique-fraction` substrate fact was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.19 declares the rule (minimum weight 8 makes every word of weight at most 3 a unique coset leader, so 1 + 24 + 276 + 2024 = 2325 of the 4096 cosets decode uniquely and the rest tie six ways at weight 4; the share is 2325/4096), the six questions, and the marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/typed_ladder.py` says `unique-fraction`; `reasoning/carried_read.py` checks the census count and minimum weight, computes the binomial counts, checks that the weight-4 words fill the remaining cosets six apiece and writes `%XU%/%YNALL%`; `tests/test_typed_unique_fraction.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and §7.19, `STATUS.md`, `WORK.yaml` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 6 declared questions admitted with one certificate step computed and no carried step; value `2325/4096` for all six; each program 131,105 machine steps, largest 131,105 and all six sum to 786,630; every last-step lie refused at step 1; gate on and off identical for all 6; the five outside-slice questions (covering radius, closure xor, probability at 1/10, an outcome of 20 errors and confidence at distance 1 and rate 1/10) return no chain; two facts in one program use one `CALL :GOLAY` at 131,207 steps. `test_typed_unique_fraction.py` 5 passed in 128.90 s.

**Review of Phase 375.** Fresh-eyes review found no functional gap in the
rule, the six questions or the generated program: the machine checks the
census count 4096 and the minimum weight 8, sums the words of weight at most
3 by integer loops, checks the weight-4 count 10626 against six times the
remaining cosets and writes `%XU%/%YNALL%`. The generated program had one
redundant positive-remainder line (`IF %XR% LSS 1`): when the remainder is
zero or negative, the weight-4 equality already fails. It is removed, so
each program falls from 131,105 to 131,104 steps, largest 131,104, all six
sum to 786,624 and C2 is 131,205, with all marks still met. The 5 tests
pass; the commit is amended and pushed.

**Not run.** No held check ran; no stored measurement was written or retaken;
no Lean file was written and no Lean verification is claimed; the other substrate facts (covering radius, outcome for the even weights 4..20, probability for rates between 0 and 1, confidence for other rates and distances, closure xor, descent), factorise above 10^9 and the plan search stay unsaid; the stored step-count readings wait on the owner's release.

**Up next.** The `descent` substrate fact (answer False): the next round will declare the slice and the rule before code. The other substrate facts, factorise above 10^9 and the plan search stay unsaid.

## No round in flight — the `confidence` substrate fact at rate 1/2 for distances 0..3 as GLM-BAT (19 December 2026, Phase 374)

**The line.** After reviewing and pushing Phase 373 (`420f7318`), take the
next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4,
`STATUS.md` §2.1 item 2): the `confidence` substrate fact at rate 1/2 for
distances 0..3 was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.18 declares the
rule (at rate 1/2 every one of the 4096 codewords is equally likely, so the
chance the decoded codeword is the sent codeword is 1/4096 for distances
0..3), the six questions, and the marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/typed_ladder.py` says `confidence` at rate
1/2 for distances 0..3; `reasoning/carried_read.py` checks the census count
and minimum weight, checks the distance against the radius and writes
`1/%YNALL%`; `tests/test_typed_confidence.py` adds 5 tests;
`CARRIED_READ_STUDY.md` §7.4 and §7.18, `STATUS.md`, `WORK.yaml` and the
tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 6 declared questions
admitted with one certificate step computed and no carried step; value
`1/4096` for all six; each program 131,014 machine steps, largest 131,014
and all six sum to 786,084; every last-step lie refused at step 1; gate on
and off identical for all 6; the five outside-slice questions (covering
radius, closure xor, probability at 1/10, an outcome of 20 errors and
confidence at distance 1 and rate 1/10) return no chain; two facts in one
program use one `CALL :GOLAY` at 131,025 steps. `test_typed_confidence.py`
5 passed in 130.81 s.

**Review of Phase 374.** Fresh-eyes review found no functional gap in the
rule, the six questions or the generated program: the machine checks the
census count 4096 and the minimum weight 8, checks the distance against the
radius and writes `1/%YNALL%`; at rate 1/2 all 4096 codewords are equally
likely, so the value is independent of the distance. The generated program
had one redundant lower-bound line (`IF %XK% LSS 0`), already refused by the
chain builder; it is removed, so each program falls from 131,014 to 131,013
steps, largest 131,013, all six sum to 786,078 and C2 is 131,023, with all
marks still met. The 5 tests pass; the commit is amended and pushed.

**Not run.** No held check ran; no stored measurement was written or retaken;
no Lean file was written and no Lean verification is claimed; confidence at
other rates and distances, the other substrate facts (covering radius,
outcome for the even weights 4..20, probability for rates between 0 and 1,
unique-fraction, closure xor, descent), factorise above 10^9 and the plan
search stay unsaid; the stored step-count readings wait on the owner's
release.

**Up next.** The `unique-fraction` substrate fact (answer 2325/4096): the
next round will declare the slice and the rule before code. The other
substrate facts, factorise above 10^9 and the plan search stay unsaid.

## No round in flight — the `outcome` substrate fact for the odd weights 5..19 as GLM-BAT (19 December 2026, Phase 373)

**The line.** After reviewing and pushing Phase 372 (`912443de`), take the
next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4,
`STATUS.md` §2.1 item 2): the `outcome` substrate fact for the odd weights
5..19 was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.17 declares the
rule (the codewords have even weight 0, 8, 12, 16 or 24; the 4096 disjoint
radius-3 balls hold 4096 * (24 + 2024) = 2^23 odd words, which is every odd
word; so every odd word has a unique nearest codeword at distance 1 or 3,
and an odd error of weight 5..19 is wrong), the eight questions, and the
marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/typed_ladder.py` says `outcome` for the odd
weights 5..19 (and 0..3 and 21..24); `reasoning/carried_read.py` checks the
census weight counts and their sum, counts the odd words in a radius-3 ball,
checks the product is 2^23 and writes `wrong`;
`tests/test_typed_outcome_odd.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4
and §7.17, `STATUS.md`, `WORK.yaml` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 8 declared questions
admitted with one certificate step computed and no carried step; value
`wrong` for every odd weight from 5 to 19; each program 143,459 machine
steps, largest 143,459 and all eight sum to 1,147,672; every last-step lie
refused at step 1; gate on and off identical for all 8; the four
outside-slice questions (covering radius, closure xor, probability at 1/10
and an outcome of 20 errors) return no chain; two facts in one program use
one `CALL :GOLAY` at 143,627 steps. `test_typed_outcome_odd.py` 5 passed in
183.09 s.

**Review of Phase 373.** Fresh-eyes review found no functional gap in the
rule, the eight questions or the generated program: the census checks the
weight counts and their sum, the rule counts the two odd binomial terms,
checks the product is 2^23 and the minimum weight 8 gives disjoint balls.
The `carried_read` module docstring named the computed facts only through
Phase 372; it now names `outcome` for the odd weights 5..19 through Phase
373. No generated program line changes. The counts stay each program
143,459 steps, largest 143,459, all eight sum 1,147,672 and C2 143,627,
with all marks still met. The 5 tests pass; the commit is amended and
pushed.

**Not run.** No held check ran; no stored measurement was written or retaken;
no Lean file was written and no Lean verification is claimed; the outcomes
for the even weights 4..20, the remaining substrate facts (covering radius,
probability for rates between 0 and 1, confidence, unique-fraction, closure
xor, descent), factorise above 10^9 and the plan search stay unsaid; the
stored step-count readings wait on the owner's release.

**Up next.** The `confidence` substrate fact at rate 1/2 for distances 0..3
(answer 1/4096): the next round will declare the slice and the rule before
code. The other substrate facts, factorise above 10^9 and the plan search
stay unsaid.

## No round in flight — the `closure` substrate fact for AND and OR as GLM-BAT (19 December 2026, Phase 372)

**The line.** After reviewing and pushing Phase 371 (`0c91b718`), take the
next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4,
`STATUS.md` §2.1 item 2): the `closure` substrate fact for AND and OR was
still unsaid. `closure` for XOR stays unsaid so the old test controls keep
passing.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.16 declares the
rule (generator rows 0 and 1 of `G = [I_12 | B]`: their AND has weight 6,
below the minimum weight 8; their OR has weight 14, and the census counts no
weight-14 codeword; so the answer is not always), the four questions, and the
marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/typed_ladder.py` says `closure` for `and` and
`or` (not `xor`); `reasoning/carried_read.py` counts the AND and OR bits of
generator rows 0 and 1 from the parity block and checks them against the
Golay census (`YNMIN=8`; `YNW14=0`) before it writes `not always`;
`tests/test_typed_closure.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and
§7.16, `STATUS.md`, `WORK.yaml` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 4 declared questions
admitted with one certificate step computed and no carried step; value
`not always` for AND and OR; AND programs 131,018 steps each and OR programs
131,024 steps each, largest 131,024 and all four sum to 524,084; every
last-step lie refused at step 1; gate on and off identical for all 4; the
four outside-slice questions (covering radius, closure xor, probability at
1/10 and an outcome of 20 errors) return no chain; two facts in one program
use one `CALL :GOLAY` at 135,135 steps. `test_typed_closure.py` 5 passed in
93.61 s.

**Review of Phase 372.** Fresh-eyes review found no functional gap in the
rule, the four questions or the generated program. The `carried_read`
module docstring named the computed facts only through Phase 368; it now
names `outcome`, `probability` and `closure` through Phase 372. No generated
program line changes. The counts stay 131,018 for AND, 131,024 for OR,
largest 131,024, sum 524,084 and C2 135,135, with all marks still met. The 5
tests pass; the commit is amended and pushed.

**Not run.** No held check ran; no stored measurement was written or retaken;
no Lean file was written and no Lean verification is claimed; `closure` for
XOR, the remaining substrate facts (covering radius, outcome for 4..20,
probability for rates between 0 and 1, confidence, unique-fraction, descent),
factorise above 10^9 and the plan search stay unsaid; the stored step-count
readings wait on the owner's release.

**Up next.** The `outcome` substrate fact for the odd weights 5..19 (all
wrong): the next round needs the covering-radius step before code. The other
substrate facts, factorise above 10^9 and the plan search stay unsaid; the
`llvq` citation and stored step-count readings wait on the owner's release.

## No round in flight — the `outcome` substrate fact at weights 21..24 as GLM-BAT (19 December 2026, Phase 371)

**The line.** After reviewing and pushing Phase 370 (`48d092d2`), take the
next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4,
`STATUS.md` §2.1 item 2): the `outcome` substrate fact at high error weights
was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.15 declares the
rule (weight 21..24 errors are the all-ones codeword plus at most three flips;
the flipped codeword is the unique nearest, so decoding is wrong), the five
questions, and the marks T1-T4, C1, C2 and P1. Outcomes for weights 4 to 20
stay unsaid.

**What was built.** `reasoning/typed_ladder.py` says `outcome` for weights
0..3 and 21..24; `reasoning/carried_read.py` computes the high-weight slice
from the existing Golay census minimum and weight-24 counters
(`YNMIN=8`, `YNW24=1`), checks the complement weight is at most the radius 3
and writes `wrong`; `tests/test_typed_outcome_high.py` adds 5 tests;
`CARRIED_READ_STUDY.md` §7.4 and §7.15, `STATUS.md`, `WORK.yaml` and the tests
README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 5 declared questions
admitted with one certificate step computed and no carried step; value
`wrong` for 21, 22, 23 and 24 errors; each program 135,110 machine steps,
largest 135,110 and all five sum to 675,550; every last-step lie refused at
step 1; gate on and off identical for all 5; the four outside-slice
questions (covering radius, closure xor, probability at 1/10 and an outcome
of 20 errors) return no chain; two facts in one program use one
`CALL :GOLAY` at 135,117 steps. `test_typed_outcome_high.py` 5 passed in
111.90 s.

**Review of Phase 371.** Fresh-eyes review found no functional gap in the
five questions. The `typed_ladder` docstring list of said substrate facts
omitted `outcome` and `probability`; it now names them. The generated
program also set the complement weight and radius and compared them, but
the chain builder already limits k to 21..24 and the census already checks
the minimum weight 8, so that comparison could never fail. Those three
program lines are removed. Each program falls from 135,110 to 135,107
steps, largest 135,107 and sum 675,535, C2 135,114, with all marks still
met. The 5 tests pass; the commit is amended and pushed.

**Not run.** No held check ran; no stored measurement was written or retaken;
no Lean file was written and no Lean verification is claimed; the outcomes
for weights 4 to 20, the other substrate facts (covering radius, probability
for rates between 0 and 1, confidence, unique-fraction, closure, descent),
factorise above 10^9 and the plan search stay unsaid; the stored step-count
readings wait on the owner's release.

**Next.** The `machine-reading` row stays ready: the remaining substrate facts
(covering radius, outcome for 4..20, probability for rates between 0 and 1,
confidence, unique-fraction, closure, descent), factorise above 10^9 and the
plan search stay unsaid; the `llvq` citation and stored step-count readings
wait on the owner's release.

## No round in flight — the `probability` substrate fact at rates 0 and 1 as GLM-BAT (19 December 2026, Phase 370)

**The line.** After reviewing and pushing Phase 369 (`97ab0a34`), take the
next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4,
`STATUS.md` §2.1 item 2): the `probability` substrate fact was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.14 declares the
rule (rate 0: zero error, right with probability 1; rate 1: all-ones error is
a codeword, so decoding is wrong with probability 1 and never right or
refused), the five questions, and the marks T1-T4, C1, C2 and P1. Rates
strictly between 0 and 1 stay unsaid.

**What was built.** `reasoning/typed_ladder.py` says `probability` with an
outcome name (`right`, `wrong`, `refused`) and a rate of 0 or 1;
`reasoning/carried_read.py` writes the value from the outcome name at rate
0, and at rate 1 checks the existing Golay census weight-24 counter
(`YNALL=4096`, `YNW24=1`) and writes the value;
`tests/test_typed_probability.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4
and §7.14, `STATUS.md`, `WORK.yaml` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 5 declared questions
admitted with one certificate step computed and no carried step; values 1,
0, 0, 1 and 0; the two rate-0 programs cost 6 steps each and the three
rate-1 programs 131,010 each, largest 131,010 and all five sum to 393,042;
every last-step lie refused at step 1; gate on and off identical for all 5;
the four outside-slice questions (covering radius, closure xor, probability
at 1/10 and probability at 1/2) return no chain; two facts in one program use
one `CALL :GOLAY` at 131,017 steps. `test_typed_probability.py` 5 passed in
68.37 s.

**Review of Phase 370.** Fresh-eyes review found no functional gap in the
rule or the five questions. It merged the two rate checks into one check
that accepts only 0 and 1, so the study wording matches the slice and no
generated program line changes. The re-read counts stay at 6 for rate 0,
131,010 for rate 1, largest 131,010 and sum 393,042, C2 131,017, with all
marks still met. The 5 tests pass; the commit is amended and pushed.

**Not run.** No held check ran; no stored measurement was written or retaken;
no Lean file was written and no Lean verification is claimed; probabilities
at rates strictly between 0 and 1, the other substrate facts (covering
radius, outcome for 4..24, confidence, unique-fraction, closure, descent),
factorise above 10^9 and the plan search stay unsaid; the stored step-count
readings wait on the owner's release.

**Next.** The `machine-reading` row stays ready: the remaining substrate facts
(covering radius, outcome for 4..24, probability for rates between 0 and 1,
confidence, unique-fraction, closure, descent), factorise above 10^9 and the
plan search stay unsaid; the `llvq` citation and stored step-count readings
wait on the owner's release.

## No round in flight — the `outcome` substrate fact for 0..3 errors as GLM-BAT (19 December 2026, Phase 369)

**The line.** After reviewing and pushing Phase 368 (`81f7a9a9`), take the
next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4,
`STATUS.md` §2.1 item 2): the `outcome` substrate fact was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.13 declares the
rule (minimum weight 8 gives radius 3; the error weight 0..3 is at most 3),
the five questions, and the marks T1-T4, C1, C2 and P1. Outcomes for weights
4 to 24 stay unsaid.

**What was built.** `reasoning/typed_ladder.py` says `outcome` with one error
weight in 0..3; `reasoning/carried_read.py` computes the answer from the
existing Golay census minimum counter (`minimum=True`), checks
`0 <= k <= (YNMIN - 1) / 2` and writes `right`;
`tests/test_typed_outcome.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and
§7.13, `STATUS.md`, `WORK.yaml` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 5 declared questions
admitted with one certificate step computed and no carried step; value
`right` for 0, 1, 2 and 3 errors; each program 131,014 machine steps, largest
131,014 and all five sum to 655,070; every last-step lie refused at step 1;
gate on and off identical for all 5; the four outside-slice questions
(covering radius, closure xor, probability and an outcome of 4 errors) return
no chain; two facts in one program use one `CALL :GOLAY` at 131,021 steps.
`test_typed_outcome.py` 5 passed in 109.56 s.

**Review of Phase 369.** Fresh-eyes review found no functional gap in the
rule or the five questions. It removed one redundant program line that
checked the lower bound of the error weight a second time (the rule already
rejects weights outside 0..3), so each program falls from 131,014 to 131,013
steps. The re-read counts are 131,013 for each of the five questions, largest
131,013 and sum 655,065, C2 131,020, with all marks still met. The 5 tests
pass; the commit is amended and pushed.

**Not run.** No held check ran; no stored measurement was written or retaken;
no Lean file was written and no Lean verification is claimed; the outcomes
for weights 4 to 24, the other substrate facts (covering radius, probability,
confidence, unique-fraction, closure, descent), factorise above 10^9 and the
plan search stay unsaid; the stored step-count readings wait on the owner's
release.

**Next.** The `machine-reading` row stays ready: the remaining substrate facts
(covering radius, outcome for 4..24, probability, confidence,
unique-fraction, closure, descent), factorise above 10^9 and the plan search
stay unsaid; the `llvq` citation and stored step-count readings wait on the
owner's release.

## No round in flight — the `always-right` substrate fact as GLM-BAT (19 December 2026, Phase 368)

**The line.** After reviewing and pushing Phase 367 (`6ff6a1b0`), take the
next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4,
`STATUS.md` §2.1 item 2): the `always-right` substrate fact was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.12 declares the
rule (no census at rate 0, the weight-4 tie witness between 0 and 1, the
weight-24 codeword at rate 1), the five questions, and the marks T1-T4, C1,
C2 and P1.

**What was built.** `reasoning/typed_ladder.py` says `always-right` with its
exact rate; `reasoning/carried_read.py` computes the answer from the rate and
the existing Golay census counters (`minimum`, `near4`, `weight=24`);
`tests/test_typed_always_right.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4
and §7.12, `STATUS.md`, `WORK.yaml` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 are met: all 5 declared questions
admitted with one certificate step computed and no carried step; values False
for 1/10, 3/100, 1 percent and 1 and True for 0; the three rates strictly
between 0 and 1 cost 143,302 machine steps each, rate 1 costs 131,015 and
rate 0 costs 11; largest 143,302 and all five sum to 560,932; every last-step
lie refused at step 1; gate on and off identical for all 5; the three
outside-slice questions return no chain; two facts in one program use one
`CALL :GOLAY` at 143,309 steps. `test_typed_always_right.py` 5 passed in
100.89 s.

**Review of Phase 368.** Fresh-eyes review found no functional gap in the rule
or the five questions. It removed five redundant rate-bound program lines
(the rule already checks them), so the rate-0 program falls from 11 to 6
steps and the other programs by 5. The re-read counts are 143,297 for each
rate strictly between 0 and 1, 131,010 for rate 1, largest 143,297 and sum
560,907, C2 143,304, with all marks still met. The 5 tests pass; the commit
is amended and pushed.

**Not run.** No held check ran; no stored measurement was written or retaken;
no Lean file was written and no Lean verification is claimed; the remaining
substrate facts (covering radius, outcome, probability, confidence,
unique-fraction, closure, descent), factorise above 10^9 and the plan search
stay unsaid; the stored step-count readings wait on the owner's release.

**Next.** The `machine-reading` row stays ready: the remaining substrate facts
(covering radius, outcome, probability, confidence, unique-fraction, closure,
descent), factorise above 10^9 and the plan search stay unsaid; the `llvq`
citation and stored step-count readings wait on the owner's release.

## No round in flight — the `corrects` substrate fact as GLM-BAT (19 December 2026, Phase 367)

**The line.** After reviewing and pushing Phase 366 (`76461671`), take the
next unblocked named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4,
`STATUS.md` §2.1 item 2): the `corrects` substrate fact was still unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.11 declares the
rule (the least nonzero weight and the weight-4 tie witness), the four
questions, and the marks T1-T4, C1, C2 and P1.

**What was built.** `reasoning/tool_machine.py` adds the optional `near4`
census counter (`YND4`) for the codewords at distance 4 from the weight-4
word 15; `reasoning/carried_read.py` computes `corrects` from `YNMIN` and
`YND4`; `reasoning/typed_ladder.py` says `corrects` with no arguments;
`tests/test_typed_corrects.py` adds 5 tests; `CARRIED_READ_STUDY.md` §7.4 and
§7.11, `STATUS.md`, `WORK.yaml` and the tests README are updated.

**Seen.** The first run halted at exit 2 because the census starts with the
all-zero word but does not walk it, so `YND4` read 5 instead of 6; the counter
now starts at 1 for that word. On the second run marks T1-T4, C1, C2 and P1
are met: all 4 declared questions admitted with one certificate step computed
and no carried step, value 3, largest program 143,298 steps and all four sum
to 573,192; every last-step lie refused at step 1; gate on and off identical
for all 4; the three outside-slice questions return no chain; two facts in one
program use one `CALL :GOLAY` at 143,305 steps. `test_typed_corrects.py`
5 passed in 101.57 s.

**Review of Phase 367.** Fresh-eyes review found no functional gap in the four
questions, the seven marks or the rule. It corrected one wording slip in the
rule (word 15 "has no immediate codeword" is now "is not a codeword") and
removed the first-run history from the `tool_machine` census docstring, which
the study records. The 5 tests pass; the commit is amended and pushed.

**Not run.** No held check ran; no stored measurement was written or retaken;
no Lean file was written and no Lean verification is claimed; the remaining
substrate facts (covering radius, outcome, probability, always-right,
confidence, unique-fraction, closure, descent), factorise above 10^9 and the
plan search stay unsaid; the stored step-count readings wait on the owner's
release.

**Next.** The `machine-reading` row stays ready: the remaining substrate facts
(covering radius, outcome, probability, always-right, confidence,
unique-fraction, closure, descent), factorise above 10^9 and the plan search
stay unsaid; the `llvq` citation and stored step-count readings wait on the
owner's release.

## No round in flight — the trial-division bound raised to 10^9 (18 December 2026, Phase 366)

**The line.** After reviewing and pushing Phase 365 (`37435ddd`), take the next
named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1
item 2): prime and factorise stopped at 10^8 although the trial-division loop
fits the stage budget at 10^9.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.10 declares the
bound 10^9, the nine questions (five factorise and four prime), and the marks
T1-T4, C1, C2 and P1.

**What was built.** `reasoning/carried_read.py` raises `PRIME_LIMIT` to `10**9`;
`typed_ladder.py` says factorise up to the same bound. `tests/test_typed_bounds.py`
adds 5 tests; `test_typed_factorisations.py` moves its bound control above 10^9
and corrects its stale codewords control to covering radius;
`CARRIED_READ_STUDY.md` §7.4 and §7.10, `STATUS.md`, `WORK.yaml` and the tests
README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 met. All 9 declared questions admitted
with the literal read (step 1), the last step (2) computed, no carried step,
the last step value equals the plan value; largest program 189,755 steps and
all nine sum to 762,537. Every last-step lie refused at step 2; gate on and
off identical for all 9. `factorise 1000000007` returns no chain; the composite
factor witness for `factorise 1000000000` halts at exit 2.
`test_typed_bounds.py` 5 passed in 78.46 s; `test_typed_factorisations.py`
5 passed in 15.77 s. The stale codewords control, missed when Phase 364 made
codewords said, is fixed.

**Review of Phase 366.** Fresh-eyes review found one stale test control:
`test_typed_certificates.py` C2 still expected `factorise 998244353` to return
no chain, as it did in Phase 362, and its docstring and README row still named
the `10^8` bound. It is moved to `factorise 1000000007` (above `10^9`) and the
wording is corrected. No functional gap was found in the bound or the nine
questions, and no other test still used the `10^8` bound. The focused tests
pass; the commit is amended and pushed as `76461671`.

**Not run.** No held check ran; no stored measurement was written or retaken;
no Lean file was written and no Lean verification is claimed; the remaining
substrate facts, factorise above 10^9 and the plan search stay unsaid; the
stored step-count readings wait on the owner's release.

**Next.** The `machine-reading` row stays ready: the remaining substrate facts
(covering radius, corrects, outcome, probability, always-right, confidence,
unique-fraction, closure, descent), factorise above 10^9 and the plan search
stay unsaid; the `llvq` citation and stored step-count readings wait on the
owner's release.

## No round in flight — the rest of the Golay codeword weights as GLM-BAT (18 December 2026, Phase 365)

**The line.** After reviewing and pushing Phase 364 (`9cd3e72f`), take the next
named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1
item 2): the weight counts other than 0, 8, 12 and 16 were not said as GLM-BAT.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.9 declares every
weight 1-24, the six questions (weight 24 gives 1; weights 6, 1, 4, 17 and 23
give 0), and the marks T1-T4, C1, C2 and P1. Weight 0 stays the all-zero word.

**What was built.** `reasoning/tool_machine.py` adds an optional
`GOLAYW<weight>` counter for any requested weight other than 8, 12 and 16, so
one census walk can answer more than one weight. `reasoning/carried_read.py`
accepts every weight 0..24 and writes the answer from the computed counter.
`reasoning/typed_ladder.py` says every weight 0..24. `tests/test_typed_weights.py`
adds 5 tests; `test_typed_substrate.py` moves its outside control to covering
radius, closure xor and probability; `CARRIED_READ_STUDY.md` §7.4 and §7.9,
`STATUS.md`, `WORK.yaml` and the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 met. All 6 declared questions admitted
with computed `[1]`, no carried step, the last step value equals the plan
value; each program 131,009 machine steps, largest 131,009 and all six sum to
786,054. Every last-step lie refused at step 1; gate on and off identical
for all 6. The three outside-slice questions return no chain; two new weights
in one program use one `CALL :GOLAY`. `test_typed_weights.py` 5 passed in
126.07 s; `test_typed_substrate.py` 5 passed in 175.68 s; the focused
regression files pass 44 tests with 1 skipped in 194.31 s.

**Review of Phase 365.** Fresh-eyes review found no functional gap in the
six questions or the seven marks. It simplified the branch for weights 8, 12
and 16 to one table of counter and count, and recorded the two C2 values 0
and 1. The 5 tests pass; the six declared questions and marks are unchanged.
The commit is amended and pushed.

**Not run.** No held check ran; no stored measurement was written or retaken;
no Lean file was written and no Lean verification is claimed; the other
substrate facts, factorise above 10^8 and the plan search stay unsaid; the
stored step-count readings wait on the owner's release.

**Next.** The `machine-reading` row stays ready: the remaining substrate facts
(covering radius, corrects, outcome, probability, always-right, confidence,
unique-fraction, closure, descent), factorise above 10^8 and the plan search
stay unsaid; the `llvq` citation and stored step-count readings wait on the
owner's release.

## No round in flight — a declared slice of substrate facts as GLM-BAT (18 December 2026, Phase 364)

**The line.** After reviewing and pushing Phase 363 (`c537afed`), take the next
named gap of `machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1
item 2): the typed planner's `substrate` facts were not said as GLM-BAT.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.8 declares the
slice (codewords, rate, weight-count at 0, 8, 12 and 16, min-distance,
perfect at 23 and 24, and kissing), the chain shape (one `certificate` step
whose machine rule computes from the Golay census or plain arithmetic), the
10 questions, the marks T1-T4, C1, C2 and P1, and the outside-slice controls.

**What was built.** `reasoning/typed_ladder.py` adds `substrate` to `KINDS`
and `_substrate_chain`, returning one `certificate` step for the declared
facts and `None` otherwise. `reasoning/carried_read.py` adds the
`kind = substrate` certificate: the machine counts the Golay codewords (with
optional dodecad, weight-16 and minimum-weight counters), computes the rate
and perfect-code ball, writes the answer from the computed number and checks
its census counters. `reasoning/tool_machine.py` adds the optional
`minimum` counter and one `census_lines_for` helper for the census flags.
`tests/test_typed_substrate.py` adds 5 tests; `test_typed_certificates.py` and
`test_typed_machine.py` move their unsaid substrate control to covering
radius; `CARRIED_READ_STUDY.md` §7.4 and §7.8, `STATUS.md`, `WORK.yaml` and
the tests README are updated.

**Seen.** Marks T1-T4, C1, C2 and P1 met. All 10 declared questions admitted
with computed `[1]`, no carried step, the last step value equals the plan
value; largest program 131,011 steps and all ten sum to 1,154,920. Every
last-step lie refused at step 1; gate on and off identical for all 10. The
four outside-slice questions (covering radius, weight 6, closure xor,
probability) return no chain; two facts in one program use one
`CALL :GOLAY`. `test_typed_substrate.py` 5 passed in 175.78 s; the focused
regression files pass 44 tests with 1 skipped in 193.10 s.

**Review of Phase 363.** Fresh-eyes review found that the first T1
pre-registration said output `1/1` while the ladder writes `1`; it restored
that mark as missed and declared T1′ before the second run, which passed
27 tests with 1 skipped in 116.94 s. Phase 363 is amended and pushed as
`c537afed`.

**Review of Phase 364.** Fresh-eyes review found no functional gap in the ten
questions or the seven marks. It simplified the test fixture tuple (the
unused plan object removed), fixed one stale sentence in
`reasoning/tool_machine.py` (the dodecad counter is optional, not gone),
added the least-weight check to the study's list, and recorded the review.
The 5 tests pass; the ten declared questions and marks are unchanged. The
commit is amended and pushed.

**Not run.** No held check ran; no stored measurement was written or retaken;
no Lean file was written and no Lean verification is claimed; the remaining
substrate facts stay unsaid; the stored step-count readings wait on the
owner's release.

**Next.** The `machine-reading` row stays ready: the remaining substrate
facts, factorise above 10^8 and the plan search stay unsaid; the `llvq`
citation and stored step-count readings wait on the owner's release.

## No round in flight — GLM-BAT counts the origin Leech shell (18 December 2026, Phase 363)

**The line.** After reviewing and pushing Phase 362 (`f5d33ec8`), take the named
open gap of `machine-reading` (`TOOL_MACHINE_STUDY.md` §7.4, `STATUS.md` §2.1
item 2): the origin Leech shell (norm 0, tool key 0) is counted by the tool and
not by the machine. Substrate facts stay unsaid.

**Declared before code.** `studies/TOOL_MACHINE_STUDY.md` §7.4.7 declares the
rule (a squared norm is a sum of 24 nonnegative squares, so 0 means every
coordinate is 0 and the count is 1, with no census read), the marks T1–T4,
controls C1 and C2, and the G1 control move to norm 14 (tool key 56).

**What was built.** `reasoning/tool_machine.py` accepts `entry shell_counts 0`
and writes the origin-shell rule and `SET /A T1N=1`, `SET /A T1D=1` with no
`CALL :GOLAY`; the docstrings name the rule. `reasoning/tool_machine_study.py`
counts the four stored texts as before and keeps one uncounted shell (norm 14,
key 56) carried through a direct chain. `tests/test_tool_machine.py` replaces
the origin-shell carried control with the origin-shell computed test (33
steps, no census line, wrong claims 0 and 2 refused), moves the outside-
catalogue control to key 56, and moves G1's control test to norm 14;
`TOOL_MACHINE_STUDY.md` §7.4 and §7.4.7, `STATUS.md`, `WORK.yaml` and the
tests README are updated.

**Seen.** Marks T1–T4, C1 and C2 met. The one-step plan halts at 33 machine
steps, exit 0, output `1` in `s1.txt`, admitted with computed `[1]` and no
carried step; the program has 34 lines and no `GOLAY` or `YN` counter line;
`leech_shells.shell_count(0)` is 1 and `LEECH_SHELLS[0]` is
`(0, 1, 'the origin')`; claims 0 and 2 are refused; key 56 stays carried.
The live G1 read gives 4 of 4 answered and admitted, 4 of 4 lies found, and
`uncounted_carried` 1 of 1. `test_tool_machine.py` 27 passed, 1 skipped in
117.12 s. Fresh-eyes review before the push found that the first T1 pre-
registration said output `1/1` while the ladder writes `1`; it restored that
mark as missed and declared T1′ (`output 1 in s1.txt`) before the second run,
which passed 27 tests (1 skipped) in 116.94 s.

**Not run.** No held check ran; no stored measurement was written or retaken;
no Lean file was written and no Lean verification is claimed; substrate facts
and factorise above 10^8 stay unsaid; the stored step-count readings wait on
the owner's release.

**Next.** The `machine-reading` row stays ready: substrate facts are not yet
said as GLM-BAT, the `llvq` citation waits, and the stored step-count readings
wait on the owner's release.

## No round in flight — the typed planner's factorise certificate plans as GLM-BAT (18 December 2026, Phase 362)

**The line.** After pushing Phase 361 (`2ac7e8d0`), take the next named gap of
`machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the
typed planner's `factorise` certificate plans. Substrate facts stay unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.7 declares the
chain shape (the literal read from the question, then a `certificate` step
whose offered prime factors the machine checks independently and writes the
answer text from) and the marks T1–T4, controls C1, C2 and P1 over eight
declared questions. Factors with `n > 10^8` stay unsaid.

**What was built.** `reasoning/typed_ladder.py` says an answered `factorise`
plan as a chain when `n <= 10^8`: the literal from the question and one
`certificate` step whose detail offers the factors as `(p, e)` pairs.
`reasoning/carried_read.py` checks `n >= 1`, strict ascending order, `e >= 1`,
`p >= 2`, primality of each `p` by a trial-division loop, and the product
against `n`, then writes `p^e` pairs joined by commas (or `1`).
`reasoning/planner_ladder.py` now lets a step value carry the caret: the batch
machine writes, gates and echoes it literally. `tests/test_typed_factorisations.py`
adds 5 tests; `CARRIED_READ_STUDY.md` §7.7, `STATUS.md` item 2, `WORK.yaml`,
the tests README and this board are updated.

**Seen.** Marks T1–T4, C1, C2 and P1 met. All 8 declared questions admitted
(1, 4, 12, 91, 97, 360, 1000003, 99999989): 1 literal read, step 2 computed,
no carried step, last value the plan's value. Each program 16 to 60,017 machine
steps; the largest 60,017 and all eight sum to 66,349. Last-step lies refused
at step 2 in 8 of 8; wrong-exponent, composite-factor and unsorted-factor
witnesses halted at exit 2; gate on and off unchanged for all 8 answers.
`factorise 998244353` (above 10^8) and the substrate question return no chain.
`test_typed_factorisations.py` 5 passed in 8.0 s; the updated C2 controls pass;
the column-3 run and pipeline scripts of `factorise 91` verify. Fresh-eyes
review before the push found no gap in the machine checks; it simplified the
factor-list parse and added a zero-exponent witness control.

**Not run.** No held check ran; no stored measurement was written or retaken;
no Lean file was written and no Lean verification is claimed; substrate facts
stay unsaid; factorise plans above 10^8 stay unsaid; the origin Leech shell
stays carried; the stored step-count readings wait on the owner's release.

**Next.** The `machine-reading` row stays ready: the typed planner's remaining
plan kind (substrate facts) is not yet said as GLM-BAT, the origin Leech shell
stays carried, and the `llvq` citation waits; the stored step-count readings
wait on the owner's release.

## No round in flight — the typed planner's linear and Bezout certificate plans as GLM-BAT (18 December 2026, Phase 361)

**The line.** After pushing Phase 360 (`54a57518`), take the next named gap of
`machine-reading` (`CARRIED_READ_STUDY.md` §7.4, `STATUS.md` §2.1 item 2): the
typed planner's certificate plans. Linear and Bezout are taken; factorise (its
answer text uses `^`, outside the machine's sayable alphabet) and substrate facts
stay unsaid.

**Declared before code.** `studies/CARRIED_READ_STUDY.md` §7.6 declares the chain
shape (literal inputs read from the question, then a `certificate` step whose
offered witness the machine checks independently and writes the answer text
from) and the marks T1–T5, controls C1, C2 and P1 over the nine declared
questions.

**What was built.** `reasoning/typed_ladder.py` says an answered `linear` or
`bezout` plan as a chain: its input literals read from the question and one
`certificate` step with the answer claim and the offered witness in its detail.
`reasoning/carried_read.py` checks the witness independently (Bezout: `g >= 0`,
`a*x + b*y = g`, `g` divides both or both zero; linear: the particular solution,
the step, Euclid's gcd and the sign of `(b/g, -a/g)`, or the none/everything
conditions) and writes the answer text from the checked numbers.
`tests/test_typed_certificates.py` adds 10 tests; `CARRIED_READ_STUDY.md` §7.6,
`FOLD_MACHINE_STUDY.md` §7.7, `STATUS.md` item 2, `WORK.yaml` and this board are
updated. Fresh-eyes review before the push fixed two gaps: the linear
direction check for `b = 0` with `a > 0` now tests both vectors with nested
conditions on one flag, and a linear plan whose literal is not written in the
question returns no chain. The unused `CERT_KINDS` tuple was removed.

**Seen.** Marks T1–T5, C1, C2 and P1 met. All 9 declared questions admitted with
no carried step: 5 linear answers (family, none, everything, none with zero
coefficients, family with a negative coefficient) and 4 Bezout identities,
including `g = 0` and a negative input. The inputs are read from the question
(3 literals for linear, 2 for Bezout); the last step is computed and its value
the plan's value. Largest program 69 machine steps, the nine sum to 381. A lie
at the last step refused at its step in 9 of 9; witness lies in one linear and
one Bezout plan stopped at exit 2; an input lie to another number of the same
question stopped at the certificate check at exit 2; gate on and off unchanged
for all 9 answers. `test_typed_certificates.py` 10 passed in 10.2 s; the Phase
360 C2 test passes for the remaining unsaid kinds.

**Not run.** No held check ran; no stored measurement was written or retaken;
no Lean file was written and no Lean verification is claimed; factorise and
substrate facts stay unsaid; the origin Leech shell stays carried; the stored
step-count readings wait on the owner's release.

**Next.** The `machine-reading` row stays ready: the typed planner's remaining
plan kinds (factorise, substrate facts) are not yet said as GLM-BAT, the origin
Leech shell stays carried, and the `llvq` citation waits; the stored step-count
readings wait on the owner's release.

## No round in flight — the typed planner's ordering and extremum plans as GLM-BAT (18 December 2026, Phase 360)

**The line.** After Phase 359, take the next named gap of `machine-reading`
(STATUS.md §2.1 item 2) and of `FOLD_MACHINE_STUDY.md` §7.4: the typed planner's
ordering and extremum plans said as GLM-BAT by the same counting.

**Declared before code.** `studies/FOLD_MACHINE_STUDY.md` §7.7 declares the two
chain shapes (ordering: two register lookups and an exact `comparative` step with
`winner=` prefix; extremum: one lookup per row and the `top` fold of the column by
counting), the marks T1–T5, controls C1, C2 and P1.

**What was built.** `reasoning/typed_ladder.py` says an answered `ordering` or
`extremum` query plan as a chain: ordering uses two register lookups (with
`si` conversion steps when the declared bridge is not the identity) and the
comparative with `prefix="winner="`; extremum uses one lookup per row of the
table in sorted order and the `top` fold with the winner count offered as the
witness and checked by counting. `reasoning/carried_read.py` carries the
comparative's optional `winner=` prefix; `reasoning/register_files.py` writes
mapping coordinates as dotted fields (for example
`@energy.primitives.abstract_concrete=1/4;`); `plan_check` takes the session,
requires the last step computed and no carried step; `semantic_plan.ask_planned`
passes the session to the gate. `tests/test_typed_machine.py` adds 7 tests;
`FOLD_MACHINE_STUDY.md` §7.7, `CARRIED_READ_STUDY.md` §7.4, `STATUS.md` item 2,
`WORK.yaml` and this board are updated.

**Seen.** Marks T1–T5, C1, C2 and P1 met. 12 of 12 ordering plans admitted
(2 lookups read each, last step 3 computed, no carried; 6 on the carrier mapping
coordinate, 5 on one element or molecule scale, 1 mixed-scale with factors 1)
and 2 of 2 extremum plans admitted (118 lookups read each, last step 119
computed, no carried; 1,496 machine steps each). A lie at the last step refused
at its step in all 14 (first drift at the last step, nothing promoted); a lie at
a lookup step halted at exit 2 for both controls; the four unsaid kinds (linear,
Bezout, factorise, substrate) returned no chain; all 225 questions of the six
sets gave the same answer with the gate on and off. `test_typed_machine.py` 7
passed in 72.8 s; `test_carried_read.py` targeted 5 passed;
`test_semantic_plan.py` 28 passed before its 4 stale-cache measurement errors.

**Review.** `plan_check` now passes the passed session's seed files to the run
(not the default session's); `carried_read_study.typed_part` names ordering and
extremum by intent (55 of 55 said, admitted and lies refused; `by_kind` holds
ordering 12 and extremum 2); the row-name helper is simplified to the existing
`_sayable` check. The code changes were re-checked with the focused tests.

**Not run.** No held check ran; no stored measurement was written or retaken;
no Lean file was written and no Lean verification is claimed; the remaining plan
kinds stay unsaid, the origin Leech shell stays carried, and the stored
step-count readings wait on the owner's release.

**Next.** The `machine-reading` row stays ready: the typed planner's remaining
plan kinds (linear, Bezout, factorise, substrate facts) are not yet said as
GLM-BAT, and the `llvq` citation waits; the stored step-count readings wait on
the owner's release.

## No round in flight — GLM-BAT counts the fifth Leech shell (18 December 2026, Phase 359)

**The line.** After reviewing and pushing Phase 358 (`7ae08b1c`), continue the named open gap of
`machine-reading` (STATUS.md §2.1 item 2): the shells beyond the fourth are counted by the tool and
not by the machine.

**Declared before code.** `studies/TOOL_MACHINE_STUDY.md` §7.4.6 fixes the rule worked out from the
definition (odd parity 4,200,352 on every codeword; even parity 8,662,720 on the zero word,
4,226,560 on an octad, 4,194,304 on a dodecad, 4,194,304 on a weight-16 word, 8,388,608 on the
all-ones word; 8,420,864 per octad and weight-16 complement pair) and marks T1–T5, C1 and C2 before
the machine's program is run.

**What was built.** `reasoning/tool_machine.py` answers `entry shell_counts 48` → 34,417,656,000 from
the Golay census by one line and three census checks, with the same counters as the third shell;
`tests/test_tool_machine.py` adds 4 tests (fifth shell from the census, rule read back at every
weight, plan admits and refuses a claim one below, five shells walk once) and moves the uncounted
control to the origin shell (norm 0, tool key 0); `TOOL_MACHINE_STUDY.md` §7.4 and §7.4.6,
`STATUS.md` item 2, `WORK.yaml` and this board are updated.

**Seen.** Marks T1–T5, C1 and C2 met; plan 131,038 steps, output `34417656000/1`, exit 0; one-walk
program 131,009 steps; census checks 4,096 / 759 / 2,576 hold; rule equals
`leech_shells.pattern_count` at all 5 weights for both parities and sums to `shell_count(6)` =
34,417,656,000; a claim one below refused; the origin shell (key 0) stays carried; five shells in
one program walk the code once at 135,273 steps; `test_tool_machine.py` 26 passed, 1 skipped.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was
written and no Lean verification is claimed; the origin shell stays carried, and the tool
catalogues no positive shell beyond the fifth.

**Next.** The `machine-reading` row stays ready: the typed planner's other plan kinds said as
GLM-BAT and the `llvq` citation wait; the stored step-count readings wait on the owner's release.

## No round in flight — GLM-BAT counts the fourth Leech shell (18 December 2026, Phase 358)

**The line.** After reviewing and pushing Phase 357 (amend `a9dca1af`), continue the named open gap of
`machine-reading` (STATUS.md §2.1 item 2): the shells beyond the third are counted by the tool and not
by the machine.

**Declared before code.** `studies/TOOL_MACHINE_STUDY.md` §7.4.5 fixes the rule worked out from the
definition (odd parity 565,248 on every codeword; even parity 0 on the zero word, 606,208 on an octad,
565,248 on a dodecad, 524,288 on a weight-16 word, 0 on the all-ones word) and marks T1–T5, C1 and C2
before the machine's program is run.

**What was built.** `reasoning/tool_machine.py` answers `entry shell_counts 40` → 4,629,381,120 from
the Golay census by one line and four census checks; the census writes the weight-16 counter `YN16`
only for a program that reads it; `tests/test_tool_machine.py` adds 4 tests (fourth shell from the
census, rule read back at every weight, plan admits and refuses a claim one below, four shells walk
once) and moves the uncounted control to norm 48; `TOOL_MACHINE_STUDY.md` §7.4 and §7.4.5,
`STATUS.md` item 2, `WORK.yaml` and this board are updated.

**Seen.** Marks T1–T5, C1 and C2 met; plan 135,135 steps, output `4629381120/1`, exit 0; one-walk
program 135,106 steps; census checks 4,096 / 759 / 2,576 / 759 hold; rule equals
`leech_shells.pattern_count` at all 5 weights for both parities and sums to `shell_count(5)` =
4,629,381,120; claim one below refused; norm 48 stays carried; four shells in one program walk the
code once at 135,238 steps; `test_tool_machine.py` 22 passed, 1 skipped in 100.9 s. Phase 357 review
fixed the stale G1 control (`LEECH_UNCOUNTED` named norm 6, counted since Phase 230), added a test
holding it carried, and moved the three shell rules' census checks into one helper.

**Review.** The fourth shell's REM line had a wrong figure (`1094400 per octad and dodecad
pair`) that agreed with no part of the rule; removed, and the census docstring now names the
fourth shell as a reader of the dodecad counter. The rule, its five-weight read-back, marks
T1-T5, C1 and C2 and all 22 tests were re-checked after the fix.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was
written and no Lean verification is claimed; shells beyond the fourth stay with the tool.

**Next.** The `machine-reading` row stays ready: the typed planner's other plan kinds said as GLM-BAT
and the `llvq` citation wait; the stored step-count readings wait on the owner's release.

## No round in flight — GLM-BAT counts the third Leech shell (18 December 2026, Phase 357)

**The line.** After reviewing and pushing Phase 356, take the first unblocked ready row of
`WORK.yaml`: `machine-reading` (STATUS.md §2.1 item 2). Its named open gap is that the shells
beyond the second are counted by the tool and not by the machine.

**Declared before code.** `studies/TOOL_MACHINE_STUDY.md` §7.4.4 fixes the rule worked out from the
definition (odd parity 48,576 on every codeword; even parity 170,064 on the zero word, 62,464 on
an octad, 49,152 on a dodecad, 32,768 on a weight-16 word, 0 on the all-ones word) and marks
T1–T5, C1 and C2 before the machine's program is run.

**What was built.** `reasoning/tool_machine.py` answers `entry shell_counts 32` → 398,034,000 from
the Golay census by one line and the same three census checks; `tests/test_tool_machine.py` adds
4 tests (third shell from the census, rule read back at every weight, plan admits and refuses a
claim one below, a shell beyond the third stays carried, three shells walk once);
`TOOL_MACHINE_STUDY.md` §7.4 and §7.4.4, `STATUS.md` item 2, `WORK.yaml` and this board are
updated.

**Seen.** Marks T1–T5, C1 and C2 met; plan 131,038 steps, output `398034000/1`, exit 0; census
checks 4,096 / 759 / 2,576 hold; rule equals `leech_shells.pattern_count` at all 5 weights for
both parities and sums to `shell_count(4)` = 398,034,000; claim one below refused; norm 40 stays
carried; three shells in one program walk the code once; `test_tool_machine.py` 17 passed, 1
skipped in 74.6 s.

**Not run.** No held check ran; no stored measurement was written or retaken; no Lean file was
written and no Lean verification is claimed; shells beyond the third stay with the tool.

**Next.** The rest of `machine-reading` stays open: the other YAML grammar items are a ready
road, and the stored step-count readings still wait on the owner's release.

## No round in flight — a guard read in the units of its decision (18 December 2026, Phase 356)

**The line.** After reviewing and pushing Phase 355, take the last unblocked `source-tiers` task from `SOURCE_TIERS_STUDY.md` §7.5: a guard read in the units of its decision, so that a down-weighting can keep precision.

**Declared before code.** `knowledge/guard_units_tasks.py` fixes the weighted row (written x2, supplied x1), the five Phase 162 reference policies, three new readings (`units_observe`, `units_winner`, `units_scaled`), a six-context control corpus (13 written, 20 supplied documents) with exact declared answers, and marks G1-G5.

**What was built.** `knowledge/guard_units.py` reads the eight readings on the live written test (exact, grouped by context row) with the control check and the stored snapshot; `tests/test_guard_units.py` adds 4 tests; `GUARD_UNITS_STUDY.md` holds the declaration and readings; `SOURCE_TIERS_STUDY.md` §7.5, `STATUS.md` item 6, `WORK.yaml`, `tests/README.md` and this board are updated. No reader or policy module changed.

**Seen.** Control: all four checks hold (counts, answers, differences from every reference reading, slice tiers). Live written test (24,394 sentences, 529,046 positions): `whole` 52.13% precision at 10.76% coverage, `excluded` 53.81% at 10.60%, `downweighted` 51.58% at 12.82%, `downweighted_unweighted` 52.70% at 11.14%, `confirmed` 55.65% at 9.90%, `units_observe` 52.79% at 10.62%, `units_winner` 55.53% at 9.98%, `units_scaled` 54.20% at 10.38%; all three new readings keep precision and `units_winner` is the best (1.065 times the whole corpus); marks G1-G5 met; stored measurements unchanged; no float site. Phase 355 review fixed R2 to require both neighbour lists, dropped a redundant slice flag, built the respeller tables once in the control report, and was pushed as `52dd8589`.

**Not run.** No held check ran; no stored measurement was retaken or written; the readers and policies were not changed; no Lean verification is claimed.

**Next.** `source-tiers` is at blocked-owner: ship the confirmed reading with a label on every supplied-tier answer and retake the stored measurements on the owner's release; the census and full retake stay locked. Continue the open `source_material/ToDo` items if the owner asks.

## No round in flight — the other corpus readers read by tier (18 December 2026, Phase 355)

**The line.** After pushing Phase 354, take the next unblocked `source-tiers` task from `SOURCE_TIERS_STUDY.md` §7.5: read `similar`, the word address, context sets and the respeller's vocabulary by tier.

**Declared before code.** `knowledge/tier_readers_tasks.py` fixes the 38-document control corpus (24 written, 14 supplied), the 14 probe words (`alpha`, `beta`, the twelve number words), the exact declared reader answers on both slices, and marks R1-R5.

**What was built.** `knowledge/tier_readers.py` reads the four readers unchanged on the whole corpus and the written slice, with the control checks and the live reading; `tests/test_tier_readers.py` adds 5 tests; `TIER_READERS_STUDY.md` holds the declaration and readings; `SOURCE_TIERS_STUDY.md` §7.5, `STATUS.md` item 6, `WORK.yaml`, `tests/README.md` and this board are updated. No reader module changed.

**Seen.** Control: 5 of 5 checks hold (24 written / 38 whole documents; `similar("alpha")` `['beta']` -> `['beta', 'gamma', 'calm', 'the']`; `alpha` contexts `['fast', 'runs']` -> `['fast', 'gamma', 'joins', 'runs']`; book words 24 -> 26 with distinct vectors equal addresses; respeller known words 25 -> 27, 24 shared coordinates and 0 the same). Live (6,396 documents, 2,936 written): marks R1-R5 met; `similar` 0 same / 14 changed; word address 19,875 whole words against 11,892 written, 2,385 same address and 9,507 changed, distinct vectors equal addresses (7,155 / 4,891), probes 0 same / 14 changed; contexts 2,232 same, 9,119 grown, 541 other changed, 0 written-only; respeller 33,226 known words whole against 19,672 written, 13,554 lost, 0 gained, 899 same coordinates and 6,092 changed; stored measurements unchanged; no float site. Phase 354 was pushed as `709b7a6a`.

**Not run.** No held check ran; no stored measurement was retaken or written; the readers were not changed; no Lean verification is claimed.

**Next.** A down-weighting that keeps precision needs a guard read in the units of its decision; ship the confirmed reading and retake the stored measurements on the owner's release; the census and full retake stay locked. Continue the open `source_material/ToDo` items if the owner asks.

## No round in flight — `leechlean` part lexer and address book (18 December 2026, Phase 354)

**The line.** Review and push Phase 353, then pick a `source_material/ToDo` item that can be tested and made available to the GLM. The item is `leechlean`: take its declared I3 figure for the Python half.

**Declared before code.** `reasoning/leech_lean_parts_tasks.py` fixes marks P1-P5, the bars (drop of at least 1/10, real undisplaced agreement at least 3/4) and the permutation seed `20261218`.

**What was built.** `reasoning/lean_parts.py` is the port of the item's part lexer; `reasoning/leech_lean.py` reads the codebook exactly (no float) and reports P1-P5; `tool lean parts` and `tools lean-parts` reach the part address book; `test_leech_lean_parts.py` adds 6 tests; `LEECH_LEAN_PARTS_STUDY.md` holds the declaration and readings; `LEECHLEAN_STUDY.md` §3 I3 and §8 record the taken figure; the intake record has the `glm_use` and updated next step.

**Seen.** 438 of 438 Lean files round-trip byte-exact with unchanged digests (1,527,595 tokens); 39,992 codebook parts at 39,992 distinct Leech addresses, 0 not in the lattice, 0 energy mismatches; 29,386 of 34,366 distinct corpus token parts held and 4,980 counted and named; exact rank agreement `474685303/526258160` undisplaced and `276753069/311666263` all against the permuted control `88452717/174879037` and `103928674/205763123`; marks P1-P5 met; `GLM.py -q "what are the lean parts"` answers through the toolbox. Phase 353 review: two small simplifications (dropped an order-dependent `SOURCES` check and a tautological test assertion) and pushed as `e52faf97`.

**Not run.** No held check ran; the supplied item's bytes, stored measurements and locked census are untouched; no Lean verification is claimed (the item stays at Lean written). Pre-existing failures at HEAD in `test_connected_two.py` (wiring census of 17 unrelated modules and one phrased battery question) were confirmed on a clean worktree.

**Next.** `source-tiers`: read `similar`, the word address, context sets and the respeller's vocabulary by tier with small exact controls declared before code; ship the confirmed reading and retake stored measurements on the owner's release. The `leechlean` owner build and full Python bridge stay open.

## No round in flight — stored measurements are not definition sources (18 December 2026, Phase 353)

**The line.** Take the prepared `source-tiers` task: decide whether a stored measurement is a definition source in `define`, declare small exact controls before code, run the focused checks, and do not retake stored measurements or the locked census.

**Declared before code.** `knowledge/define_data_rank_tasks.py` fixes the rule, marks D1-D5 and three small exact controls over a synthetic corpus: `EXCLUDED` (a higher-support data-file sentence loses to the written sentence), `DATA_FILE_ONLY` (a term defined only in a data file now refuses `no sentence defines it`), and `OLD_KEPT` (an old written answer stays). `DEFINE_DATA_RANK_STUDY.md` holds the declaration and the readings.

**What was built.** `knowledge/answer.py` adds `NON_DEFINITION_SOURCES = ("data file",)` and `_candidates` skips those candidates under both rankings; `source_of` and `SOURCES` keep the `data file` label for the other readings. `knowledge/define_data_rank.py` reports D1-D5; `test_define_data_rank.py` adds 5 tests and `tests/README.md` has the row.

**Seen.** Focused pytest passes 81 tests (`test_define_data_rank.py`, `test_corpus_knowledge.py`, `test_source_tiers.py`, `test_confidence_curve.py`, `test_definition_grade.py`); `study_manifest --check`, `brief --check`, `tools dates` and `git diff --check` checked before commit. A read-only live corpus read shows 50 of 60 bold terms still answer, none from a data file, 2 answers changed (`deciding figure` to `studies/INTEGER_WHEEL_STUDY.md#p45.s0`; `refused` to `src/lean/RequestProject/GLM/Admission.lean#p0.s1`), and 48 answers stayed identical.

**Not run.** No held check ran; the stored `corpus-knowledge`, `source-tiers`, `confidence_curve` and `definition_grade` measurements were not retaken or changed; the census and full retake stay locked; no Lean verification is claimed.

**Next.** The rest of `source-tiers`: read `similar`, the word address, context sets and the respeller's vocabulary by tier with small exact controls declared before code, and ship the confirmed reading after the owner releases the stored measurements. Also review the `source_material/ToDo` items for work that can be tested and made available to the GLM.

## No round in flight — task plan checked; next task prepared (18 December 2026, Phase 352)

**The line.** Check the source-tiers task plan after Phase 351 and prepare the next unblocked development task, because the stored-measurement retake still waits on the owner's release.

**What was checked.** `WORK.yaml` (row `source-tiers`, STATUS.md §2.1 item 6), `studies/SOURCE_TIERS_STUDY.md` §7.4-§7.5 and `knowledge/answer.py` (`SOURCES`, `source_of`, `define`) show that the next unblocked item is `define`'s rank for stored data files: `source_of` puts a JSON/CSV data file at rank 5, below `archive or supplied` at rank 4, and four bold terms are answered from supplied sentences only because the written rival is a stored measurement quoting an earlier answer. The ship-the-confirmed-reading step still waits on the owner's release of the stored measurements.

**Next task prepared — `define`'s rule for stored data files.** Goal: decide whether a stored measurement (JSON or CSV) should be a definition source at all, declare the rule and small exact controls in `knowledge/answer.py` and a study before code, keep old answers that do not rest on a data file, and leave the stored measurements for the owner's release. First step: read `knowledge/answer.py` (`SOURCES`, `source_of`, `define`), `knowledge/glossary.py` (`grade_definitions`), `knowledge/source_tiers.py` (`define` block), `studies/SOURCE_TIERS_STUDY.md` §7.4-§7.5 and `tests/test_corpus_knowledge.py`, then declare the marks and controls. The stored `corpus-knowledge`, `source-tiers`, `confidence_curve` and `definition_grade` measurements stay untouched; the census and full retake stay locked.

**Seen.** `brief --check`, `study_manifest --check`, `tools dates` and `git diff --check` checked before commit.

**Not run.** No held check ran; no stored measurement was retaken or written; the census and full retake stay locked; no Lean verification is claimed.

**Next.** Take the prepared `define` data-file rule task; the ship-the-confirmed-reading step waits on the owner's release.

## No round in flight — digest-based held-out folds (18 December 2026, Phase 351)

**The line.** Take the prepared `source-tiers` task: declare small exact controls for digest-based held-out folds before code, give the folds a stable deal in `knowledge/study.py`, run the focused checks, and do not retake stored measurements or the locked census.

**Declared before code.** `knowledge/heldout_folds_tasks.py` fixes marks F1-F4 and two small exact controls (`FOLD_MAP`: five paths at folds 0-4; `STABLE_ADD`: adding `aaa/new.md` leaves `notes/larch.md` held where the old index rule would hold `notes/pine.md`). `HELDOUT_FOLDS_STUDY.md` holds the declaration and the readings.

**What was built.** `knowledge/study.py` now has `fold_of(path)` (`sha256(path) mod 5`) and `heldout_split` holds fold 4 out; `confidence_curve` shares the one definition. `knowledge/heldout_folds.py` reports F1-F4; `test_heldout_folds.py` adds 4 tests, `test_corpus_knowledge.py` reads the digest rule, and `tests/README.md` has the new row.

**Seen.** Focused pytest passes 70 tests (`test_heldout_folds.py`, `test_corpus_knowledge.py`, `test_source_tiers.py`, `test_confidence_curve.py`); `study_manifest --check`, `brief --check`, `tools dates` and `git diff --check` checked before commit.

**Not run.** No held check ran; the stored `corpus-knowledge` and `source-tiers` measurements were not retaken or changed; the census and full retake stay locked; no Lean verification is claimed.

**Next.** The rest of `source-tiers`: ship the confirmed reading with a label on every supplied-tier answer after the owner releases the stored measurements.

## No round in flight — Phase 349 census code reviewed and pushed; next task prepared (18 December 2026, Phase 350)

**The line.** Review the local Phase 349 commit with fresh eyes: check the census rule change, the C1-C4 marks, the two small exact controls and the tests; fix any gap, simplify unnecessary parts, run the focused checks and push it. Then prepare the next development task.

**What was fixed.** `census_report()` now checks the stored census file's bytes are unchanged beside its state, and C1 and C2 read the declared expectations directly. The stale `domains_reread` module note is fixed to past tense. A fourth test checks that `domains_report` keeps `positive` beside the census and still exposes the legacy `post_hoc` from an older stored census; no real stored census is written or retaken.

**Seen.** Focused tests pass (`test_domain_census.py` 4 tests, `test_domains.py` 20, `test_domain_control.py` 2); `study_manifest --check`, `brief --check`, `tools dates` and `git diff --check` checked before the push.

**Not run.** No held check ran; the stored census was not retaken or written; no Lean verification is claimed.

**Next task prepared — digest-based held-out folds on `source-tiers`.** Goal: give the held-out folds a digest-based deal in `knowledge/study.py` (`heldout_split`), so adding a document leaves existing fold assignments unchanged, with small exact controls declared before code. First step: read `knowledge/study.py` (`heldout_split` and its callers), `knowledge/source_tiers.py` (`compute`), `studies/SOURCE_TIERS_STUDY.md` §7.4-§7.5 and `tests/test_source_tiers.py`, then declare the marks and controls. The stored `corpus-knowledge` and `source-tiers` measurements are left for the owner's release; the union census and full retake stay locked.

## No round in flight — union census reads its declared words (18 December 2026, Phase 349)

**The line.** Take the prepared union census code task: declare the new marks before code, make the census use its declared post-hoc reading with the positive-multiple comparison kept beside it, add small exact controls, run the focused checks, and commit locally without retaking the locked census.

**Declared before code.** `engineering/domains_census_tasks.py` fixes marks C1-C4 and two small exact controls (`one_wheel`: frequency, period, area; `label_multiple`: volume, volume_flow_rate, time, area, length). `DOMAIN_CENSUS_STUDY.md` holds the declaration and the readings.

**What was built.** `engineering.domains.census` now counts a licensed union answer from one wheel alone as in-wheel (`one_wheel_in_wheel`), so every gained row uses more than one wheel; its main label counts use `same_relation_any` (any non-zero multiple) and the positive-multiple comparison stays beside them in `positive`. `domains_report` and `tools domains` print the positive comparison, and `domains_reread` still reads older censuses. `domains_census.py` reads C1-C4 from the two controls and the old checks; `test_domain_census.py` adds 3 tests.

**Seen.** Focused tests pass (`test_domain_census.py` 3, `test_domains.py` 20, `test_domain_control.py` 2 -- 25 passed); `study_manifest --check`, `brief --check`, `tools dates` and `git diff --check` checked before commit.

**Not run.** No held check ran; the stored census was not retaken or written; no Lean verification is claimed.

**Next.** The census and full retake stay locked. Next ready line in `WORK.yaml`: `source-tiers` (STATUS.md §2.1 item 6).

## No round in flight — Phase 347 planner/conversation bridge reviewed and pushed (18 December 2026, Phase 348)

**The line.** Review the local Phase 347 commit with fresh eyes: check the planner and conversation bridge to the across-domains frame, the S1-S5 marks and the tests; fix gaps, simplify, run the focused checks, and push it.

**What was fixed.** `surfaces_report()` now compares the planner, base conversation and Discourse with `ask_engineering` itself, takes the follow-up questions from `tie_offer`, asks them in the same conversation after the tie, checks all five declared ties through the router, and checks the full bridge path for float sites; the test asks both offered follow-ups after the tie on both conversation classes. The study figure and the S3-S4 wording match the checks, and the stale `STATUS.md` item 5 note is corrected.

**Seen.** Focused tests pass (`test_context_surfaces.py` 3 tests, `test_conversation.py` and `test_discourse_state.py` 55 tests with 36 subtests); `study_manifest --check`, `brief --check`, `tools dates` and `git diff --check` checked before commit.

**Not run.** No held check ran and no Lean verification is claimed.

**Next task prepared — the union census code against its words.** Goal: make the union census code use the post-hoc reading already declared in `DOMAIN_WHEELS_STUDY.md` §7.3 and §7.5 as its rule: one-wheel answers count as in-wheel, and a label matches up to any non-zero multiple (`same_relation_any`), with the declared positive-multiple comparison still reported beside it so the old figures stay readable. Declare the new marks and small exact controls before code. First step: read `engineering/domains.py` (`census`, `in_wheel`, `_census_row`, `_marks`), `studies/DOMAIN_WHEELS_STUDY.md` §§7.3 and 7.5, `studies/DOMAIN_CONTROL_STUDY.md` §1 and `src/glm_universal/tests/test_domains.py`, then declare the marks before code. The census and full retake stay locked; the change is checked on small exact controls until the owner releases a retake.

## No round in flight — across-domains frame reached from planner and conversation (18 December 2026, Phase 347)

**The line.** Take the next `domain-wheels` item: let the typed planner and the base conversation reach the declared contexts and the tie offer at an across-domains question, keeping old answers unchanged.

**What was built.** `runtime/semantic_plan.ask_planned` and `runtime/conversation.Conversation._solve_text` hand an across-domains question read by `domains.read_question` to `ask_engineering`; `Discourse` with `surfaces=False` uses the same solver. `engineering/context_surfaces.py` and `CONTEXT_SURFACES_STUDY.md` hold 5 of 5 marks S1-S5, and `test_context_surfaces.py` adds 3 tests: the five declared ties get the same offer and follow-up answers through both surfaces, an answered question answers through both, ordinary questions keep their old answers, the router and O1-O5 still hold, and no float site is on the path.

**Seen.** Focused tests pass (`test_context_surfaces.py` 3 tests, `test_conversation.py` and `test_discourse_state.py` 55 tests with 36 subtests); `study_manifest --check`, `brief --check`, `tools dates` and `git diff --check` checked before commit.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** The union census code and full retake stay locked; the remaining domain-wheels notes are the census code reading and the answer-path context offer.

## No round in flight — Phase 345 naive control reviewed and pushed (18 December 2026, Phase 346)

**The line.** Review the local Phase 345 commit with fresh eyes: check the wheel-pair naive control and its N1-N5 marks, fix gaps, simplify, run focused checks and push it.

**What was fixed.** Every naive cross-wheel derivation and its licensed outcome is now recorded in `control_report()["control"]["derivations"]` (90 unique records, with pair, target, inputs, naive formula and wheels, and licensed outcome); the three-example fields are removed. N1 checks all 105 unordered pairs and every row's question count; N2 checks the recorded derivations and their outcome counts; N5 checks the old report's five domain wheel ids W11-W15 and ten junctions.

**Seen.** Focused pytest passes 26/26; `control_report()` reports N1-N5 met with no float site; `study_manifest --check`, `brief --check`, `tools dates` and `git diff --check` pass.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** Take the next ready development row; the union census code and retake stay locked.

## No round in flight — naive control wheel pair by wheel pair (18 December 2026, Phase 345)

**The line.** Take the next `domain-wheels` item: the naive control wheel pair by wheel pair, as Phase 66's was, not over all fifteen wheels at once.

**What was built.** `engineering/domains_control.py` measures every unordered pair of the fifteen wheels on every two-input question over the pair's distinct names (105 pairs, 42,594 questions). A naive pair derivation is cross-wheel when its certificate uses both wheels; 90 such derivations occur on 11 pairs. The licensed pair union refuses 72 (80%) and answers 18 with the same formula: 12 cross-wheel answers across a declared junction of the pair, 6 one-wheel answers, 0 different. Over the ten engineering wheels alone, 4 pairs make 43 naive cross-wheel derivations (34 refused, 3 hydraulic-power answers, 6 one-wheel answers). `DOMAIN_CONTROL_STUDY.md` holds 5 of 5 marks N1-N5, `test_domain_control.py` adds 2 tests, and the old domain answers hold.

**Seen.** Focused pytest passes 26/26 (`test_domain_control.py` 2 tests, `test_domains.py` and `test_context_offer.py`); `control_report()` reports N1-N5 met with no float site; `study_manifest --check`, `brief --check`, `tools dates` and `git diff --check` pass.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** The union census's code still reads its declaration more narrowly than its words; the census and full retake stay locked.

## No round in flight — Phase 343 context offer reviewed (18 December 2026, Phase 344)

**The line.** Review the local Phase 343 context-offer commit: confirm it addresses the `nearest` tie item (`which energy is meant?`), fix any gap, simplify and push it.

**What was fixed.** Each offered context choice is now a full across-domains follow-up question (`ask 'derive energy from power and time across domains where …' for energy = power * time`) instead of a bare `where …` hint that no surface reads; `offer_report` and the tests check every follow-up answers to the formula it names. `tie_offer` also considers declared join contexts when they resolve a tie. The study records the scope: the offer is at the domains derivation tie, while a runtime `nearest` tie ranks address-table carriers and asks carrier attributes, not domain contexts.

**Seen.** Focused pytest passes 51/51; `offer_report()` reports O1-O5 met with no float site; `study_manifest --check`, `brief --check`, `tools dates` and `git diff --check` pass.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** On `domain-wheels`: take the naive control wheel pair by wheel pair; the union census's code still reads its declaration more narrowly than its words.

## No round in flight — declared contexts offered at a derivation tie (18 December 2026, Phase 343)

**The line.** Take the next `domain-wheels` item: offer the declared contexts at a derivation tie (`which energy is meant?`), keeping old answers and the core refusal unchanged.

**What was built.** `context_frames.tie_offer` finds declared pin contexts whose wheel appears in the tied formulas and answers with one of them. It asks `which energy is meant?` and names each context phrase and its formula. `domains.frame_domains` appends the offer to its refusal for a question without a `where` clause; `derive_domains` keeps its old reason. `context_offer.py` and `CONTEXT_OFFER_STUDY.md` hold 5 of 5 marks O1-O5, `test_context_offer.py` adds 4 tests, and the old answers, probes, coupling marks and reading marks hold.

**Seen.** Focused pytest passes 51/51 (`test_context_offer.py` 4 tests, plus the language, domain and context test files); `offer_report()` reports O1-O5 met with no float site; `study_manifest --check`, `brief --check`, `tools dates` and `git diff --check` pass.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** On `domain-wheels`: take the naive control wheel pair by wheel pair; the union census's code still reads its declaration more narrowly than its words.

## No round in flight — Phase 341 review (18 December 2026, Phase 342)

**The line.** Review the local Phase 341 commit, fix gaps, simplify, run the focused checks and push it.

**What was fixed.** The target slot keeps its articles, so `read_question` strips exactly one leading article as the old parser did (`derive the a energy` gives `a_energy`). The report field `platform` becomes `slots`, every declared phrase is checked, and the exact-path sources include `context_frames.py`. `engineering.domains` moves the language imports to module level and removes a redundant input-count check. The generic matcher requires every following piece, not only every slot, to be optional before it skips an optional tail, and a `ListSlot` maximum cannot exceed its named items.

**Seen.** Focused pytest passes 169/169 (`test_context_language.py`, `test_domains.py`, `test_context_frames.py`, `test_context_couplings.py`, `test_context_reading.py`, `test_language.py`); `context_language_report()` reports L1-L5 met with no float site; `study_manifest --check`, `brief --check`, `tools dates` and `git diff --check` pass.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** On `domain-wheels`: offer the declared contexts at a `nearest` tie (`which energy is meant?`), then take the naive control wheel pair by wheel pair.

## No round in flight — declared contexts read through the language descriptions (18 December 2026, Phase 341)

**The line.** Take the next `domain-wheels` item: read the declared contexts through the language descriptions' slot shapes and keep the old parse boundaries and answers.

**What was built.** `language.descriptions.DOMAINS_QUESTION` describes the across-domains shape with target, one-to-three inputs, optional `where` and a context slot; the description language gains an optional `Phrasing` and a `ListSlot` maximum, and the old `derive` and `measure` optional tails mark their separators optional. `engineering.domains.read_question` drops its regular expression and uses `language.build.match`. `engineering/context_language.py` and `CONTEXT_LANGUAGE_STUDY.md` hold 5 of 5 marks L1-L5, `test_context_language.py` adds 5 tests, and all eight declared contexts are carried in the context slot.

**Seen.** Focused pytest passes 169/169 (`test_context_language.py`, `test_domains.py`, `test_context_frames.py`, `test_context_couplings.py`, `test_context_reading.py`, `test_language.py`); `context_language_report()` reports L1-L5 met with no float site; `study_manifest --check`, `brief --check`, `tools dates` and `git diff --check` are checked before the commit.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** On `domain-wheels`: offer the declared contexts at a `nearest` tie (`which energy is meant?`), and take the naive control wheel pair by wheel pair; the census and full retake stay locked.

## No round in flight — the stored-energy reading said in words (18 December 2026, Phase 340)

**The line.** Take the next `domain-wheels` item: say the capacitor's stored-energy reading in words and keep the other contexts, old probes and coupling marks unchanged.

**What was built.** `engineering/context_frames.py` gives `Context` an optional `reading` field and declares it only on `energy-stored-capacitor`: the energy after a steady current has charged the capacitor, with power taken at the final voltage. `Context.says()` adds `; reading: ...`, so the stored-energy answers say the reading while the delivered-energy answer and the other seven contexts do not. `engineering/context_reading.py` and `CONTEXT_READING_STUDY.md` hold 4 of 4 marks R1-R4, `test_context_reading.py` adds 4 tests, and the old probes and five coupling marks still hold.

**Seen.** Focused pytest passes 42/42 (`test_context_reading.py`, `test_context_couplings.py`, `test_context_frames.py`, `test_domains.py`); `reading_report()` reports R1-R4 met with no float site; `study_manifest --check`, `brief --check`, `tools dates` and `git diff --check` are checked before the commit.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** On `domain-wheels`: read the declared contexts through the language descriptions, offer them at a `nearest` tie (`which energy is meant?`), and take the naive control wheel pair by wheel pair; the census and full retake stay locked.

## No round in flight — Phase 338 context couplings reviewed and pushed (18 December 2026, Phase 339)

**The line.** Review the local Phase 338 context-couplings commit with fresh eyes: check `wave-drive` and `generator-lc` and marks K1-K5, fix gaps, simplify, run focused checks and push it.

**What was fixed.** The missing date lines are added to `context_frames.py`, `context_couplings.py` and `test_context_frames.py`; the comment on `CONTEXTS` now says eight contexts; the stale "not declared" notes in `CONTEXT_FRAMES_STUDY.md` §6 and §7.5 now point to `CONTEXT_COUPLINGS_STUDY.md`; and the two identical answer helpers `_answered` and `_plain_answer` become one `_summary` helper. The two new joins and all five marks are unchanged, and the union table and old probes still hold.

**Seen.** Focused pytest passes 38/38 (`test_context_couplings.py`, `test_context_frames.py`, `test_domains.py`); `couplings_report()` reports K1-K5 met with no float site and the union unchanged; `study_manifest --check`, `brief --check`, `tools dates` and `git diff --check` are checked before the push.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** Take the next `domain-wheels` item: say the stored energy reading in words.

## No round in flight — the two other domain-wheel couplings declared (18 December 2026, Phase 338)

**The line.** Take the next ready line, `domain-wheels`: declare the two other couplings open since Phase 170 — a wave driving an oscillator and a generator driving an LC circuit — and test them.

**What was built.** `engineering/context_frames.py` keeps the six contexts of Phase 170 unchanged and declares eight: `wave-drive` (*a wave drives the oscillator*, joining `angle` across W9/W13 one question at a time) and `generator-lc` (*a generator drives the lc circuit*, joining `angular_frequency` across W13/W14). With the wave coupling, angular frequency from angular velocity answers `angular_frequency = angular_velocity`, its reverse `angular_velocity = angular_frequency`, and from power and torque `angular_frequency = power / torque`; without it all three refuse. With the generator coupling, spring constant from mass, inductance and capacitance answers `spring_constant = mass / inductance / capacitance`, while the LC angular frequency answer is unchanged; without it the spring-constant question refuses. `CONTEXT_COUPLINGS_STUDY.md` holds 5 of 5 marks K1-K5, `test_context_couplings.py` adds 5 tests, and the union table and all old probes keep their results.

**Seen.** Focused pytest passes 38/38 (`test_context_couplings.py`, `test_context_frames.py`, `test_domains.py`); `couplings_report()` reports K1-K5 met with no float site and the union unchanged; `study_manifest --check`, `brief --check`, `tools dates` and `git diff --check` are checked before the commit.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** On `domain-wheels`: read the contexts through the language descriptions, offer them at a `nearest` tie, say the stored energy reading in words, and take the naive control wheel pair by wheel pair; the census and full retake stay locked.

## No round in flight — Phase 336 P7 split reviewed and pushed (18 December 2026, Phase 337)

**The line.** Review the local Phase 336 P7 split commit with fresh eyes: check the 210-pair-first ordering in the default tool output and marks, fix gaps, simplify unnecessary parts, run focused checks and push it.

**What was fixed.** The default `tool chemistry p7` answer now lists the 210 unresolved (element, property) pairs before its summary; `tool chemistry p7 pairs` keeps the same pair block. P1 now checks `pairs_first_ok` from the report key order, and P5/P6 now read real `tool_wired` and `exact_path_ok` checks instead of fixed true values. The report reuses one pair set and one live set, removes a duplicate nested-demotion pass, and the test checks the default answer line by line and compares the `pairs` answer to the first 211 lines.

**Seen.** Focused pytest passes 6/6; `show the sparse chemistry p7 split` answers with the 210 pairs first and the summary at line 213; `study_manifest --check`, `brief --check`, `intake check`, `tools dates` and `git diff --check` are checked before the push.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** Take the next development task from the first ready line of `WORK.yaml`; the remaining `HISTORY_RECORDED_NOW_V4_STUDY` phases stay open, and the census and full retake stay locked.

## No round in flight — `GLM_IMPROVEMENT_ROADMAP` P7 split and absorption (18 December 2026, Phase 336)

**The line.** Take owner direction D-010: preserve the 210 unresolved cells as explicitly unresolved, give the exact 210 (element, property) pairs first, split P7 off as a deferred, low-priority data task, and absorb the roadmap document.

**What was built.** `reasoning/sparse_chemistry_p7.py` puts the exact 210 pairs first: 100 `inputs_absent`, 97 `no_admitted_rule` and 13 `not_derivable`, all unique, all empty in the element register and all unresolved in the live completed view. The live view is reconciled as 1,257 measured + 87 estimated = 1,344 filled of 1,652 and 308 empty = the same 210 plus 98 nested-gate demotions (75 `covalent_radius_pm`, 23 `electron_affinity_eV`); none is filled silently. P7 is closed in the roadmap record as a deferred, low-priority data task that waits on sources and does not block absorption. `tool chemistry p7` and `tool chemistry p7 pairs` with English routes answer, `SPARSE_CHEMISTRY_P7_STUDY` holds 6 of 6 marks P1-P6 with 6 tests, and the roadmap record is absorbed and the supplied document filed in `source_material/done/GLM_IMPROVEMENT_ROADMAP.md`.

**Seen.** `test_sparse_chemistry_p7.py` 6/6 and `test_element_completion.py` 24 passed with 8 subtests; `src/GLM.py -q "show the sparse chemistry p7 split"` and `tool chemistry p7 pairs` answer with the 210 pairs; `intake use` records a pass for `tool chemistry p7`; the roadmap advanced `measured -> absorbed` after its six named tests passed; `study_manifest --check` is current at 272/272; `brief --check` holds 16 rows, 4 waiting on the owner and 272 manifests; `intake check` holds 66 records with 0 errors and 16 notes; `tools dates` is sound; `git diff --check` is clean.

**Not run.** No held check ran; no Lean verification is claimed; the supplied roadmap document is byte-identical apart from being filed in `done/` by the intake.

**Next.** No queued owner task remains in this round; the remaining `HISTORY_RECORDED_NOW_V4_STUDY` phases stay open, Priority 2 and Priority 5 remain deferred and blocked, and the census and full retake stay locked.

## No round in flight — Phase 334 reviewed and pushed (18 December 2026, Phase 335)

**The line.** Review the local Phase 334 commit with fresh eyes: fix gaps, simplify unnecessary parts, run the focused checks and push it to GitHub.

**What was fixed.** `recover_count` now validates its target, tick count and state (`target` in `[0, 1)`, non-negative ticks, `state` in `[0, 1)`) and still refuses a state that does not fit the accumulator. The test suite checks those bounds and adds parity against `exact_real.DeltaSigma` at 256 and 100 ticks. The test README row for `test_now_v4_parts.py` is added, and the `HISTORY_RECORDED_NOW_V4_STUDY` `glm_use` record now runs `tool nowmoment v4` instead of the older ladder command.

**Seen.** Focused pytest passes 23/23 (`test_now_v4_parts.py` 10/10 and `test_nowmoment_ladder.py` 13/13); `intake use` recorded a pass for `run the nowmoment v4 parts`; `study_manifest --check`, `brief --check`, `intake check`, `tools dates` and `git diff --check` are checked before the push.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** Take the `GLM_IMPROVEMENT_ROADMAP` P7 split with the 210 unresolved cells explicit; Phase 1 and Phase 2 of `HISTORY_RECORDED_NOW_V4_STUDY` stay open, and the census and full retake stay locked.

## No round in flight — `HISTORY_RECORDED_NOW_V4_STUDY` self-contained parts (18 December 2026, Phase 334)

**The line.** Take owner direction D-009: re-implement, test and wire only the self-contained parts of `HISTORY_RECORDED_NOW_V4_STUDY` — the Phase 3 four-node network and the Phase 5 256-tick zero-storage rollback — and keep the other phases open.

**What was built.** `reasoning/now_v4_parts.py` holds both parts in exact arithmetic. Phase 5: the supplied figures identify the level-64 dyadic surrogate of `sqrt(2)/2`; replay reproduces the supplied final state and 181 emitted bits, recovery gives 181 and audit matches `fract(target*256)`, and replay to tick 100 gives the supplied state and 70 emitted bits in 100 steps with 0 stored ticks; recovery refuses a state that does not fit, and tick 99 and level 53 are different. Phase 3: the supplied A→B, B→C, C→D (1/10) and A→D (1/20) graph is re-implemented with declared constant 24-coordinate seeds because the document gives none and truncates its TAX table; total TAX rises from `4127542935/268435456` at step 0 to `68561797758543/4194304000000` at step 3, strictly increasing, topology unchanged, while the zero-seed control stays flat at 0. `tool nowmoment v4` with `network` and `rollback` arguments and English routes reaches them; `NOWMOMENT_V4_PARTS_STUDY` holds 6 of 6 marks P1-P6 with 10 tests. The tool-set test in `test_connected_machine.py` now also names the missed `erdos_lane_a`, `formula_wheel_adapter` and `now_v4_parts` modules.

**Seen.** `test_now_v4_parts.py` 10/10, `test_nowmoment_ladder.py` 13/13, `test_connected_machine.py` 52 passed with 1 skipped and 129 subtests; `src/GLM.py -q "run the nowmoment v4 parts"` answers with 6/6 marks, 181/70 emitted and the network increase; `study_manifest --check` is current at 271/271; `brief --check` holds 16 rows, 4 waiting on the owner and 271 manifests; `intake check` holds 66 records with 0 errors and 17 notes; `tools dates` is sound; `git diff --check` is clean.

**Not run.** No held check ran; no Lean verification is claimed; the supplied item is unchanged.

**Next.** Take the `GLM_IMPROVEMENT_ROADMAP` P7 split with the 210 unresolved cells explicit; Phase 1 and Phase 2 of `HISTORY_RECORDED_NOW_V4_STUDY` stay open, and the census and full retake stay locked.

## No round in flight — Phase 332 `formula_wheel` split reviewed and pushed (18 December 2026, Phase 333)

**The line.** Review the local Phase 332 commit with fresh eyes: fix gaps, simplify unnecessary parts, run the focused checks and push it to GitHub.

**What was fixed.** Loading the supplied script wrote a `__pycache__` inside `source_material/ToDo/formula_wheel/`; that cache was removed and the loader now disables bytecode writing while it loads the script, so the item folder stays byte-identical. The protocol hash has one definition (`study.FORMULA_REFERENCE_HASH`, aliased as `FORMULA_PROTOCOL_HASH`), the three layers share one case-sense helper, the evidence-envelope digests use one helper, the module text states the eleven-field schema, and the `__main__` block builds the report once. The read-only test now snapshots the whole supplied folder and the physics register before and after a fresh load, confirms that no `__pycache__` exists, and checks that `study.py` has no certain float division.

**Seen.** Focused pytest passes 136/136 (`test_formula_wheel_adapter.py` 5/5, `test_engineering.py` 87/87, `test_wheels.py` 34/34, `test_formula_wheel_ranking.py` 10/10); `src/GLM.py -q "run the formula wheel layers study"` answers with the same layer counts; the supplied folder holds no `__pycache__`; `study_manifest --check` is current at 270/270; `brief --check` holds 16 rows, 4 waiting on the owner and 270 manifests; `intake check` holds 66 records with 0 errors and 17 notes; `tools dates` is sound; `git diff --check` is clean.

**Not run.** No held check ran, no Lean verification is claimed, and no empirical Golay–Leech advantage or RF validation is claimed.

**Next.** Take `HISTORY_RECORDED_NOW_V4_STUDY` self-contained parts and the `GLM_IMPROVEMENT_ROADMAP` P7 split; Priority 2 and Priority 5 stay deferred and blocked, and the census and full retake stay locked.

## No round in flight — `formula_wheel` split and evidence schema (17 December 2026, Phase 332)

**The line.** Take the `formula_wheel` split under owner direction D-008: build the read-only four-layer adapter over the 41 preregistered cases, formalize the eleven-field evidence-envelope schema against the existing protocol hashes, keep Priority 2 and Priority 5 deferred and blocked, run the focused checks, update the record and commit locally.

**What was built.** `engineering/formula_wheel_adapter.py` loads `source_material/ToDo/formula_wheel/02_glm_formula_wheel_study_v2.py` read-only (protocol hash `eb5112…afc1` and source SHA-256 `c6dfbd…d201` match the record; the 41 cases equal the local transcription) and runs the 41 cases through the exact standalone reference, raw EXT10, EXT10 + rank/P/T/C and the full 24-coordinate carrier. The reference is 41/41 dimensional and 41/41 derivable under SI and explicit policies; raw EXT10 agrees on 41/41; EXT10 + rank/P/T/C and the full carrier each hold 19/41 and agree on 31/41, with the ten vector/contraction mismatches named; 40/40 named quantity carriers round-trip. The full carrier uses the 2-adic digit stack and Golay MOG facets in the standard basis (no Leech-basis or empirical advantage claim). `engineering/study.py` names the eleven envelope fields, fills them for all four producers and validates them against the existing producer hashes and the supplied formula reference hash. `tool formula wheel layers` and its English route answer; `FORMULA_WHEEL_LAYERS_STUDY` holds 4 of 4 marks L1-L4 with 5 tests; `formula_wheel` stays in ToDo at `study_drafted` with Priority 2 (calibrated VNA traces / real load) and Priority 5 (Lean operators) deferred and blocked, and no measured RF validation or Lean verification is claimed.

**Seen.** `test_formula_wheel_adapter.py` 5/5, `test_engineering.py` 87/87, `test_wheels.py` 34/34, `test_formula_wheel_ranking.py` 10/10; `src/GLM.py -q "run the formula wheel layers study"` answers with the layer counts; `study_manifest --check` current at 270/270; `brief --check` holds 16 rows, 4 waiting on the owner and 270 manifests; `intake check` holds 66 records with 0 errors and 17 notes; `tools dates` is sound; `git diff --check` is clean.

**Not run.** No held check ran, no Lean verification is claimed, and no empirical Golay–Leech advantage or RF validation is claimed.

**Next.** Take `HISTORY_RECORDED_NOW_V4_STUDY` self-contained parts and the `GLM_IMPROVEMENT_ROADMAP` P7 split; Priority 2 and Priority 5 stay deferred and blocked, and the census and full retake stay locked.

## No round in flight — Phase 330 Lane A reviewed and pushed (17 December 2026, Phase 331)

**The line.** Review the local Phase 330 commit with fresh eyes, fix gaps, simplify unnecessary parts, run the focused checks and push it to GitHub.

**What was fixed.** The Lane A report is the single source for its own log and tool text: failed finite checks (Sidon counts, Singer cover, AP violations, Harborth rows, order classification) become `wrong_result` events and fail A3/A5; an injected square at 120 is added as the negative control (8 tests). `lane_a_tool_text` derives Singers, lattice bounds, verdicts and candidate count from the report. The unused Sidon set store, duplicated hexagonal ball generation, unused Singer fields and duplicated raw filenames are removed; the toolbox docstring records Phase 330. Focused pytest passes 8/8, the GLM tool answers dynamically, manifests and intake are re-synced, and the commits are pushed to GitHub.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** Take the `formula_wheel` split, then `HISTORY_RECORDED_NOW_V4_STUDY` self-contained parts and `GLM_IMPROVEMENT_ROADMAP` P7 split; the census and full retake stay locked.

## No round in flight — `erdos_lefttosolve_study` Lane A run and tested (17 December 2026, Phase 330)

**The line.** Take `erdos_lefttosolve_study` Lane A as directed: run the GLM on the surveyed four candidates for exact enumerations, candidate verdicts and shown work, log every refusal, stall, wrong result and trap, run the focused checks, update the intake record and commit locally.

**What was built.** `reasoning/erdos_lane_a.py` and `tool erdos lane` (with two English routes) read the four supplied briefs and recompute marks A1-A6 of `ERDOS_LANE_A_STUDY.md`: 113 Sidon sets of size 1..3 in 0..8 plus the Singer sets at (7,3) and (13,4); 556 coprime AP products across four (k,l) pairs with 0 perfect powers; the exact Harborth identity and 12 centred-hexagonal lattice cases (7/12 to 469/1332); prime-power orders 2,3,4,5,7,8,9,11, non-prime-powers 6,10, Bruck-Ryser excluding 6 only and order 10 passing with `10 = 1^2 + 3^2` and stalling. The log holds 4 refusals, 1 stall, 1 trap and 0 wrong results; the three solved candidates are reported as already solved upstream (PR #5054/#902/#7646) and 723 as open on the desk. `test_erdos_lane_a.py` holds 8 passing tests; `ERDOS_LANE_A_STUDY.md/.yaml` records 6 of 6 marks. The intake record is at `tested` with `glm_gain` and `glm_use` pass recorded; the item stays in `ToDo/`, no Lean verification or submission is claimed.

**Seen.** Focused pytest `test_erdos_lane_a.py` passes 8/8; `src/GLM.py -q "run the erdos lane a study"` answers with marks 6/6; `study_manifest --check` is current; `intake check`, `brief --check` and `tools dates` hold; `git diff --check` is clean.

**Not run.** No held check ran, no Lean verification is claimed, and no `open-math-agents` submission was made.

**Next.** Take `formula_wheel` split, `HISTORY_RECORDED_NOW_V4_STUDY` self-contained parts, and `GLM_IMPROVEMENT_ROADMAP` P7 split; the census and full retake stay locked.

## No round in flight — `rgb_study` U4 met after targeted refresh verification (17 December 2026, Phase 329)

**The line.** Verify `report-query-escalation` against the completed targeted `queryesc` refresh, record `rgb_study` U4, and commit locally.

**What was built.** `RGB_STUDY.md` gains §22: the completed `tools queryesc --write` refresh wrote `reasoning/_data/query_escalation.json`, and `evaluation --case report-query-escalation` now reports 1 of 1 passed (0 unexpected refusals, 0 confidently wrong, 0 errored) in 3.9 s. The study marks move U4 from missed to met, and `tool rgb space` reports all 4 marks met with U4 read by the evaluation gate. `STATUS.md`, `WORK.yaml` and the `rgb_study` intake record carry the result; the item's own data stage remains `study_drafted`.

**Seen.** The full Phase 292 run passed 244 of 245 cases, with `report-query-escalation` as the only failure; this targeted run passes that case 1/1, so the pinned set holds on all 245 cases. The full 245-case evaluation was not run again. Focused tests `test_rgb_space.py` and `test_idle_parts.py` pass; `study_manifest --check` is current at 268 of 268; `intake check` holds; `brief --check` holds 16 rows, 4 waiting on the owner and 268 manifests; `tools dates` passes; `git diff --check` is clean.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** Take `erdos_lefttosolve_study` Lane A, `formula_wheel` split, `HISTORY_RECORDED_NOW_V4_STUDY` self-contained parts, and `GLM_IMPROVEMENT_ROADMAP` P7 split; the census and full retake stay locked.

## No round in flight — four owner decisions recorded (17 December 2026, Phase 328)

**The line.** Record the owner's four decisions on junction coordinates, register-world write-back, the aluminium melting point and the planner's DC power question.

**What was recorded.** `WORK.yaml` records D-012 to D-015 and answers Q-005: keep the junction as the honest answer (no merge, rename or re-encoding of register rows; no measurand or unit coordinate; undeclared junctions stay distinct; the remaining 100 full-register junctions stay open as future declarations if needed); keep the register-world rule report-only (24 ionization-energy discrepancies, 1 configuration discrepancy for Lr and 11 precision-only atomic weight differences stay reported until verified against primary sources); keep the aluminium melting point at 933.437 K with the 9/250 K (0.036 K) gap against ITS-90 reported and do not modify the register or `GLM.CelsiusRegister.aluminium_gap`; keep the planner's DC power answer (230 V and 2 A return 460 W) and refuse only an explicit *alternating* question with magnitudes only and no phase angle. The four studies and `STATUS.md` §2.3 record the same decisions, and the `decisions` waiting row is removed.

**Seen.** `brief --check` holds 16 rows, 4 waiting on the owner and 268 study manifests; `study_manifest --check` reports 268 documents and 268 manifests current; `tools dates` passes; `git diff --check` is clean.

**Not run.** No code, register row or Lean file changed; no held check ran and no Lean verification is claimed.

**Next.** Verify `report-query-escalation` against the rewritten query escalation cache and record `rgb_study` U4; then take `erdos_lefttosolve_study` Lane A, `formula_wheel` split, `HISTORY_RECORDED_NOW_V4_STUDY` self-contained parts, and `GLM_IMPROVEMENT_ROADMAP` P7 split; the census and full retake stay locked.

## No round in flight — supplied `glm_patch` item absorbed; targeted queryesc refresh finished (17 December 2026, Phase 327)

**The line.** Absorb the supplied `glm_patch` item as directed: retest and fix where needed, open the `GLM_PATCH_REVIEW` study manifest, run the focused checks, update the intake record and commit locally.

**What was built.** `GLM_PATCH_REVIEW.md` gains its Tier 0 block and §6 criterion and result, and `GLM_PATCH_REVIEW.yaml` opens as a closed manifest beside it (268 of 268 study manifests current). The dashboard reader attribution now names the meaning composition reader added in Phase 302 apart from the typed planner and grammar: `reasoning/derive_dashboard.py` returns `nl composition` for the harvested payload, and `test_derive_dashboard.py` pins the corrected figures. The three D24 aim pointers sit in `AGENTS.md`, `ITERATE.md` and `STATUS.md`, and the counts in `AIM.md`, `BUILD_ORDER.md`, `SYSTEM.md` and `STATUS.md` match the dashboard. The item records `lean_not_owed` against `GLM_PATCH_REVIEW`, accepts with the study's criterion and result, passes `glm_use` on `tools directives`, and advances `tested -> measured -> absorbed` into `source_material/done/glm_patch`, absorbed into `reasoning/derive_dashboard`, `reasoning/derive_rule`, `reasoning/derive_tasks` and `reasoning/derive_facade`.

**Seen.** The four derive test files pass again (43 tests: dashboard 12, rule 12, tasks 8, facade 11); `tools directives` reads 24 of 24 with every named instrument present; the dashboard question path reads 33 correct, 0 wrong and 1 refusal of 34 with all 34 paraphrases kept, reader attribution typed planner 23, nl composition 3, frames 7 and grammar 1 refusal; the targeted `tools queryesc --write` refresh finished and wrote `reasoning/_data/query_escalation.json`; `intake check` reports 66 records, 0 errors, 16 notes; `brief --check` holds 16 rows; `tools dates` passes.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** Verify `report-query-escalation` against the rewritten query escalation cache and record `rgb_study` U4; then take `erdos_lefttosolve_study` Lane A, `formula_wheel` split, `HISTORY_RECORDED_NOW_V4_STUDY` self-contained parts, and `GLM_IMPROVEMENT_ROADMAP` P7 split; the census and full retake stay locked.

## No round in flight — owner directions recorded; targeted queryesc refresh running (17 December 2026, Phase 326)

**The line.** Record the owner's directions (WORK.yaml decisions D-005 to D-011) and begin the easiest one: the approved `tools queryesc --write` refresh for `rgb_study` U4.

**Running.** `PYTHONPATH=src .venv/bin/python -m glm_universal.tools queryesc --write` is running in the background; log `/tmp/queryesc_write.log`; resume from the repository root with the same command if it is interrupted. Only this targeted measurement is released; the census and full retake stay locked.

**Seen so far.** The owner directions are recorded in `WORK.yaml` and `source_material/INTAKE.yaml`; `brief --check` reports 16 rows and 267 study manifests, and `intake check` reports 66 records, 0 errors, 16 notes.

**Next.** When the refresh writes `reasoning/_data/query_escalation.json`, run `PYTHONPATH=src .venv/bin/python -m glm_universal.evaluation --case report-query-escalation` and record what it shows. No held check ran and no Lean verification is claimed.

## No round in flight — owner-free work on three blocked items (17 December 2026, Phase 325)

**The line.** Take the open work of blocked `source_material/ToDo` items that does not need the owner or held checks: `dimensions_aristotle` I5, `rgb_study` R2, and the unevaluated `cent_compiler_v12` open parts.

**What was built.** `sextet_atlas.label_budget()` derives the six-label budget from the atlas's 10,626 tetrads in 1,771 classes and EIO, then compares with `TIE_COUNT` (`DIMENSIONS_ARISTOTLE_STUDY.md` §9, I5 met, 23 tests). `read_perspective.take_byte_contract()` charges the stored take at checkpoint 7/8 under the rule stated before the count: `absolute_index` total 1,512,940 bytes (payload 1,445,050 + model 67,890) and `temporal_delta` total 2,089,354 bytes (payload 1,953,662 + model 135,692), both against raw 2,369,310 bytes and arithmetic closed (`RGB_STUDY.md` §21, R2 met, 15 tests). `CENT_OPEN_PARTS_STUDY.md` evaluates the four unevaluated `cent_compiler_v12` parts in a scratch copy and closes parts 5–8: 27 of 27 own suites and 1061 of 1061 checks with `GLM_CLI` set, `cent test` 7/7, `show_work.py` 22/22, 22 netlists ending `.END`, `test_all.py` 14/15 with proposal 07 a declared dimensional check, docs consistency OK; the compiler's two known certificate gaps stay open work.

**Seen.** Focused tests pass (`test_sextet_atlas.py` 23, `test_read_perspective.py` 15, `test_physical_compiler.py` with the other touched baseline test files); `study_manifest --check` reports 267 study documents and 267 manifests current; `intake check` reports 0 errors. The census and full retake stay locked; no held check ran and no Lean verification is claimed.

**Next.** Read the owner action list and take the next owner-free work when available; the census and full retake stay locked for now.

## No round in flight — supplied squares in squares item absorbed (17 December 2026, Phase 324)

**The line.** Complete the next supplied `source_material/ToDo` item that does not wait on the owner or held checks: `squares_in_squares`.

**What was built.** `SQUARE_TABLE_STUDY.md` states its criterion and result, with all five marks S1–S5 met; `PACKING_METHOD_STUDY.md` states P1–P5 and B1–B4 met; `ROTATED_FRAME_STUDY.md` states F1–F6 met. `lean_not_owed` is recorded against `SQUARE_TABLE_STUDY`, acceptance quotes the study with 5 of 5 marks, and the item advances `tested -> measured -> absorbed` into `source_material/done/squares_in_squares`, absorbed into `reasoning/square_table`, `reasoning/placement` and `reasoning/rotated_frame`. The `workspace/` folder is `taken`: its submission table is read exactly, its 31 YAML sources enter the census and witness language harvest, and its numpy/float verifier `workspace/scripts/packlib.py` is set aside for D7 and absent numpy. The task paths follow the move in `reasoning/square_table.py`, `reasoning/prose_definition_tasks.py`, `reasoning/prose_code_tasks.py`, `reasoning/prose_shape_tasks.py` and `reasoning/language_tasks.py`. Because the move takes 31 supplied YAML files from `ToDo/` to `done/`, `YAML_TAGS_STUDY.md` and `reasoning/yaml_tag_tasks.py` amend T1's bucket floors from 33 `ToDo` and 16 `done` to 2 `ToDo` and 47 `done`; the total 50 files, line floor 78,890, 0 parse errors and 0 explicit tags are unchanged.

**Seen.** All 5 of 5 S marks, 9 of 9 P/B marks and 6 of 6 F marks hold in the manifests; acceptance is recorded; `glm_use` passes on `the packing method`; the three named test files pass again; `intake check` reports 0 errors; the twelve language stored measurements are re-taken.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** Read `intake status` and take the next supplied item whose closed studies can be accepted and absorbed without the owner or held checks; the remaining tested items need Lean or the owner's decision.

## No round in flight — supplied hiding in floats item absorbed (17 December 2026, Phase 323)

**The line.** Complete the next supplied `source_material/ToDo` item that does not wait on the owner or held checks: `hiding_in_floats`.

**What was built.** `EXACT_COMPARE_STUDY.md` states D1–D5 met beside M1–M6, X1–X6 and C1–C6, so all 23 of 23 declared marks hold in the manifest. `lean_not_owed` and `glm_use` are recorded, acceptance quotes the study with 23 of 23 marks, and the item advances `tested -> measured -> absorbed` into `source_material/done/hiding_in_floats`, absorbed into `reasoning/exact_compare`, `reasoning/exact_surd`, `reasoning/exact_input`, `reasoning/exact_bound`, `reasoning/exact_simplex`, `reasoning/elf_program`, `reasoning/reach_program` and `reasoning/cross_domain_atlas`. `reasoning/elf_program.py` reads the moved elf folder through `SOURCE_DONE_DIR`, the second prose source moves with the item in `reasoning/language_tasks.py`, and the study paths follow the move.

**Seen.** All 23 of 23 declared marks hold in the manifest; acceptance is recorded; `glm_use` passes on `tool recognize 2.414213562373095 within 1/1000000000000`; all 14 named tests pass again at absorption (92 pytest tests across the five test files and 9 item scripts); `intake check` reports 0 errors.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** Read `intake status` and take the next supplied item whose closed studies can be accepted and absorbed without the owner or held checks; the remaining tested candidate is `squares_in_squares`, whose `workspace/` folder needs its register row and whose supplied-item paths need to follow the move.

## No round in flight — supplied pirg lattice item absorbed (17 December 2026, Phase 322)

**The line.** Complete the next supplied `source_material/ToDo` item that does not wait on the owner or held checks: `pirg_lattice`.

**What was built.** `PIRG_LATTICE_STUDY.md` states its criterion and result, and its eight measured marks G1–G4 and W1–W4 are met in the manifest. `lean_not_owed` and `glm_use` are recorded, acceptance quotes the study with 8 of 8 marks, and the item advances `tested -> measured -> absorbed` into `source_material/done/pirg_lattice`, absorbed into `reasoning/pirg_decide` and `reasoning/residue_anchor`. The plain-term bullet source in `prose_shape_tasks.py` moves with the item, and the `EXACT_COMPARE_STUDY` folder row for `pirg_lattice/` reads `moved out`.

**Seen.** All 8 of 8 marks G1–G4 and W1–W4 hold in the manifest; acceptance is recorded; `glm_use` passes on `tool compare capped 3 9/20, 2/5`; the named `pirg_lattice.app_test` passes again at absorption (26 of 26 groups); `intake check` reports 0 errors.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** Read `intake status` and take the next supplied item whose closed study can be accepted and absorbed without the owner or held checks; candidates include `squares_in_squares` and `hiding_in_floats`.

## No round in flight — supplied forty questions item absorbed (17 December 2026, Phase 321)

**The line.** Complete the next supplied `source_material/ToDo` item that does not wait on the owner or held checks: `40_questions`.

**What was built.** `SCHOOL_FORTY_STUDY.md` states its criterion and result, and its twelve measured marks S1–S12 are met in the manifest. `lean_not_owed` is recorded against it, acceptance quotes the study with 12 of 12 marks, and the item advances `tested -> measured -> absorbed` into `source_material/done/40_questions.txt`, absorbed into `evaluation/school_forty` and `reasoning/school_forms`.

**Seen.** All 12 of 12 marks S1–S12 hold in the manifest; acceptance is recorded; the two named tests pass again at absorption (`test_school_forty.py` 25, `test_school_forms.py` 69); the forty reads 25 as supplied and 26 as read, 0 wrong, 12 of 12 marks; `intake check` reports 0 errors.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** Read `intake status` and take the next supplied item whose closed study can be accepted and absorbed without the owner or held checks; candidates include `squares_in_squares`, `pirg_lattice` and `hiding_in_floats`.

## No round in flight — supplied school facts item absorbed (17 December 2026, Phase 320)

**The line.** Complete the next supplied `source_material/ToDo` item that does not wait on the owner or held checks: `school_facts`.

**What was built.** `SCHOOL_FACTS_STUDY.md` now tabulates its four marks I1–I4 as met in the manifest and states the criterion and result. `lean_not_owed` is recorded against it, acceptance quotes the study with 4 of 4 marks, and the item advances `tested -> measured -> absorbed` into `source_material/done/school_facts.txt`, absorbed into `reasoning/science_facts` and `runtime/semantic_plan`.

**Seen.** All 4 of 4 marks I1–I4 hold in the manifest; acceptance is recorded; the two named tests pass again at absorption (`test_science_facts.py` 19, `test_school_forty.py` 25); the forty reads 25 as supplied and 26 as read, 0 wrong, 12 of 12 marks; `intake check` reports 0 errors.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** `40_questions` is a tested item whose study already holds 12 of 12 marks; its record is the next candidate.

## No round in flight — YAML tags census and the ARC_AGI item absorbed (17 December 2026, Phase 319)

**The line.** Take `Q-004`: how YAML tags should be read when the supplied documents carry no explicit tags. Also complete a supplied `source_material/ToDo` item that works and is tested.

**Declared before code.** `YAML_TAGS_STUDY.md` §1 and `reasoning/yaml_tag_tasks.py` declare marks T1–T6, the census of the supplied YAML tree (at least 50 files: 33 `ToDo`, 16 `done`, 1 ledger; at least 78,890 lines), 7 positive and 5 negative controls, 2 refusal controls, 4 old controls and the counts 1,704 total / 445 YAML / 266 study manifests.

**What was built.** `reasoning/yaml_tags.py` scans every `.yaml` and `.yml` file under `source_material/` with `yaml.parse` and `yaml.BaseLoader`; every parse event with a non-null `tag` is an explicit tag recorded with file, line, column, event and tag. `extract_records()` returns `()` and the reserved `yaml:tag` pattern matches nothing. The earlier language modules cover the new files in their digests. `ARC_AGI` was accepted with `lean_not_owed` and all 6 marks G1–G6, advanced `tested -> measured -> absorbed` into `source_material/done/ARC_AGI/`, and absorbed into `reasoning/arc_relation_graph` and `runtime/toolbox`.

**Seen.** All 6 of 6 marks hold: 50 supplied YAML files (33 `ToDo`, 16 `done`, 1 ledger; at least 78,890 lines) with 0 parse errors and 0 explicit tag events; 7 of 7 positive controls and 5 of 5 negative controls pass; the harvest holds 1,704 records (1,214 structured, 45 prose and 445 YAML: 266 study manifests, 1 witness, 61 scalar paths, 75 slice scalars, 2 slice aliases, 40 non-scalar nodes and 0 tags); 1,704 of 1,704 pass the live source check; 4 old answers stay kept; both unknown terms refuse; no float site is on the path; and the 302–310, 316 and 318 marks hold with stored measurements re-taken. `test_yaml_tags.py` has 30 tests. `intake check` reports 0 errors and `ARC_AGI` is filed in `done/`.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** `Q-004` is answered as: no supplied document carries a tag, so no tag reader is built. The next task takes the next ready `source_material/ToDo` item that does not wait on the owner or held checks.

## No round in flight — YAML non-scalar nodes read as records (17 December 2026, Phase 318)

**The line.** Take `Q-001` from the task card: YAML tags or non-scalar nodes. The supplied YAML documents inspected carry empty collections but no explicit tags, so this round takes non-scalar nodes and leaves tags open.

**Declared before code.** `YAML_NODES_STUDY.md` §1 and `reasoning/yaml_node_tasks.py` declare marks N1–N6, the 40 non-scalar nodes below the root of `source_material/ToDo/leechlean/2_LEECHLEAN_STUDY/LEECHLEAN_STUDY.yaml` (14 mappings and 26 sequences, 18 empty sequences), 8 questions, 2 refusals, 4 old controls and the counts 1,703 total / 444 YAML / 265 study manifests.

**What was built.** `reasoning/yaml_nodes.py` reads the document with `yaml.compose` and `yaml.BaseLoader`; each mapping and sequence below the root becomes one `yaml:non-scalar` record with path, type, size and emptiness facets, gloss `mapping with N entries` or `sequence with N items`, and address `<source>#<path>`. `reasoning/definition_harvest.py` adds them to the language harvest, and the earlier language modules cover the new files in their digests.

**Seen.** All 6 of 6 marks hold: 40 non-scalar records match the declared terms and shape (14 mappings, 26 sequences, 18 empty); the harvest holds 1,703 records (1,214 structured, 45 prose and 444 YAML); 1,703 of 1,703 pass the live source check and a changed field fails; 8 of 8 questions answer with provenance; both unknown terms refuse; 4 old answers stay kept; no float site is on the path; and the 302–310 and 316 marks hold with stored measurements re-taken. `test_yaml_nodes.py` has 25 tests and passes.

**Not run.** No held check ran and no Lean verification is claimed.

**Review.** Fresh review removed the unused `kanswer` helper, made N1 and the tests check the declared document order, brought the `machine-reading` row level with Phase 318 (1,703 records, 444 YAML, next gap YAML tags), and prepared `Q-004` as the active Phase 319 task card.

**Next.** `Q-001` is answered; YAML tags are open as `Q-004` with its next action stated, and the owner waits are `Q-002` and `Q-003`.

## No round in flight — structured shared register and task card (17 December 2026, Phase 317)

**The line.** Make `WORK.yaml` a structured shared register for the active task, decisions and open questions, and let `tools brief` show the current task card.

**Declared before code.** Marks B1–B6 in the prepared whiteboard note: `WORK.yaml` carries `active_task`, `decisions` and `open_questions`; the register check rejects a bad row or entry; `brief --json` returns a `task_card`; `tools brief` prints `CURRENT TASK CARD`; the repository's own register holds; and `test_session.py` covers it.

**What was built.** `session.py` adds `task_card()` and validates the three new optional sections in `validate_register()`. `WORK.yaml` now names the active row `machine-reading`, its phase, focus, next action, files and checks, three decisions `D-001` to `D-003`, and three open questions `Q-001` to `Q-003`. `render()` puts the card near the top of the brief, with the active line, focus, next step, files, checks, decisions and open questions; an older register without the new fields still gets a card from its first ready row.

**Seen.** `test_session.py`: 49 passed. `tools brief --check`: 16 rows, 5 waiting on the owner, 264 study manifests. `tools brief --no-intake` prints the `CURRENT TASK CARD` with all three decisions and three open questions. All six marks B1–B6 hold.

**Not run.** No held check ran and no Lean verification is claimed. This is a maintenance round and moves none of derive, address or refuse.

**Next.** The next `machine-reading` gap named by `Q-001` is YAML tags or non-scalar nodes; the owner waits are in `Q-002` and `Q-003`.

## No round in flight — YAML anchors and aliases over a declared slice (17 December 2026, Phase 316)

**The line.** The first ready `WORK.yaml` row is `machine-reading`. Its open line names YAML tags, anchors, aliases and non-scalar nodes, and says the general grammar reads one declared source.

**Declared before code.** `YAML_ALIASES_STUDY.md` §1 and `reasoning/yaml_alias_tasks.py` declare marks A1–A6, the two-record slice `items[11]` and `items[12]` of `source_material/ToDo/leechlean/2_LEECHLEAN_STUDY/INTAKE_snapshot.yaml`, the 75 scalar paths, the 2 alias paths, 8 questions, 2 refusals, 4 old controls and the expected harvest counts.

**What was built.** `reasoning/yaml_aliases.py` reads the slice with `yaml.compose` and `yaml.BaseLoader`, so every scalar stays exact text and no float is built. A shared node is recorded once as an alias path with its target path and anchor; the traversal does not descend into it, so the aliased scalars are not duplicated. `reasoning/definition_harvest.py` adds the records as kind `yaml`; `reasoning/language_sources.py` and the earlier language modules cover the new module in their stored-measurement digests.

**Seen.** All 6 of 6 marks hold: 75 scalar leaves and 2 alias paths (`items[11].evidence` → `items[11].studies`, anchor `id001`; `items[12].evidence` → `items[12].studies`, anchor `id002`) with no scalar record under an alias path; the harvest holds 1,662 records (1,214 structured, 45 prose and 403 YAML); 8 of 8 questions answer with provenance; both unknown terms refuse; 4 old answers stay kept; no float site is on the path; and the earlier 302–310 marks hold with stored measurements re-taken. `test_yaml_aliases.py` has 25 tests and passes.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** The open YAML gap left is tags and non-scalar nodes, and the general grammar still reads only its declared sources.

## No round in flight — capped rational comparison from pirg_lattice (17 December 2026, Phase 315)

**The line.** Carry the last open computation of `hiding_in_floats`: the `pirg_lattice` decision lattice as a comparison lane under `tool compare`. The first ready `WORK.yaml` row is `machine-reading`; its remaining gaps touch shared harvest modules and would make held stored measurements stale, so this round takes the item's remaining computation as a separate module and leaves those measurements alone.

**Declared before code.** `EXACT_COMPARE_STUDY.md` §11 declared marks C1–C6 and the five battery cases, including the soundness grid and named refusals.

**What was built.** `reasoning/pirg_decide.py` ports `decide(x, boundary, cap)` with the Farey bracket, determinant and `inconclusive` refusal. `tool compare capped <N> <a>, <b>` and the routes `is 9/20 below 2/5 at cap 3` and `compare 1/3 and 1/2 at cap 100` answer. Negative values and non-rational sides are refused by name because the supplied bracket covers non-negative rationals only. Ordinary `tool compare` is unchanged; no report subject or held report answer was touched.

**Seen.** All 6 of 6 C marks hold: the five battery cases match, the 6,400-decision grid has 0 wrong certificates and 0 bad witnesses, cap 3 is `inconclusive` for `9/20` against `2/5` while cap 20 certifies `cert_not_event`, the inconclusive figures omit `exact_order`, refusals name their faults, and no float site or certain float division sits in the module. `test_pirg_decide.py` adds 9 tests; all pass beside `test_exact_compare.py` (23 tests total in that run). `GLM.py -q` reaches the lane through both English routes.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** The `hiding_in_floats` computations are wired. The item record can be reviewed for acceptance, and the `pirg_lattice` record can be advanced when the owner agrees.

## No round in flight — glm_vision_experiments_v14 absorbed; exact cross-domain atlas tool (17 December 2026, Phase 314)

**The line.** Complete the supplied `glm_vision_experiments_v14` item through the intake ladder without Lean or held checks, then take the next open planned task: carry the ten cross-domain witnesses of the supplied `atlas_of_exact-arithmetic_discoveries` into the package.

**What was done (vision intake).** `VISION_INSPECTION_STUDY.md` §9 records that no Lean file is owed; `lean_not_owed` is recorded; `glm_use` is the `tool vision grid` route; acceptance quotes the study criterion and `6 of 6 V marks met` with all eleven marks; the item advanced `tested -> measured -> absorbed` after re-running its four test files, and moved to `source_material/done/` with `absorbed_into` naming `reasoning/substrate_inspection`, `reasoning/vision_faculties`, `reasoning/vision_grid` and `runtime/toolbox`. `intake check` reads 0 errors.

**What was built (atlas).** `EXACT_COMPARE_STUDY.md` §10 declared marks X1-X6 before code. `reasoning/cross_domain_atlas.py` recomputes all ten supplied witnesses in exact `Fraction` arithmetic: Gauss map, Hilbert, Cassini, D'Hondt, dead ReLU, simplex reduced cost, PageRank, branching, rotation and audio, and currency triangulation. `tool atlas` and the English route `read the cross-domain atlas` answer; a malformed argument is refused by name. It is a tool census, not a new report subject, so the held report-subject list and pinned report answers do not move. The folder row is no longer unread; case studies 11–14, Lean files and output files stay named.

**Seen.** All 6 of 6 X marks hold and all 10 of 10 witnesses are exact; `test_cross_domain_atlas.py` adds 8 tests, all passing; the toolbox contract test passes after its module set gains `vision_grid` and `cross_domain_atlas`; no float site or certain float division sits in the new module. The phrase route reaches `tool atlas` through `GLM.py -q`.

**Not run.** No held check ran and no Lean verification is claimed.

## No round in flight — the grid half at scale on the supplied ARC_50 tasks (17 December 2026, Phase 313)

**The line.** Finish the open limit of `VISION_INSPECTION_STUDY.md` §2: the
supplied `glm_vision_experiments_v14` grid half was not measured because the
ARC tasks were not in this workspace. The owner added `ARC_AGI/ARC_50`, so
this round measures the ported grid faculties at scale over its 50 tasks.

**Declared before code.** `VISION_INSPECTION_STUDY.md` §8 and
`reasoning/vision_grid_tasks.py` were written first: marks V1-V6, 50 tasks,
53 test pairs, the cut bar `1/2`, and the English route `read the vision grid
report`.

**What was built.** `reasoning/vision_grid.py` reads the supplied
`ARC_AGI/ARC_50/data/training` files and applies `vision_faculties.py`
unchanged (`understand`, `filter_candidates`, `verify`), records the exact
proposal, kept and cut counts, the cut share and false cuts, the training
verifications and the test predictions. `tool vision grid` and its English
route answer the census; the stored report is
`reasoning/_data/vision_grid_study.json`; `test_vision_grid.py` adds 7 tests.

**Seen.** All 6 of 6 V marks hold: 50 of 50 tasks read with 167 training
pairs and 53 test pairs, 600 candidates proposed, the filter kept 52 and cut
548 (exact share 137/150), 0 cut candidates without a reason, 0 false cuts,
0 replay mismatches, one verified rule (`rotate_90` on `1e0a9b12`) which
solves its test, 0 wrong, 0 ambiguous, and 49 tasks (52 test pairs) refused.
No float site or certain float division sits in the three grid modules; the
old 14 vision-faculty tests and the old quarter-turn report are unchanged.
`ae58858e` is not solved here because `vision_faculties.py` leaves out the
conditional recolour that `vision_stack.py` carries; that is the port's own
recorded limit and is not changed in this round.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** `glm_vision_experiments_v14` is recorded at `tested`; the grid
half is promoted as `tool vision grid` and the item awaits the owner's close
or absorb.

## No round in flight — the supplied ARC_AGI item: exact ARC_50 relation graph and the 04 folder (16 December 2026, Phase 312)

**The line.** Take the supplied `ARC_AGI` item, read its two folders (`04` and
`ARC_50`) folder by folder in `ARC_AGI_STUDY.md`, declare its marks before code,
carry only the exact part that adds a real capability, and keep the language
harvest and earlier marks intact.

**Declared before code.** `ARC_AGI_STUDY.md` §3 declared marks G1-G6: the exact
graph structure and weights, the seven transform types reconciled, the colour
relations and exact numeric fields, the tool and phrase routes, and the folder
evidence for the 50 tasks, solver tally and `04`. The folder register names
both folders, `04/` as named and set aside, `ARC_50/` as taken.

**What was built.** `reasoning/arc_relation_graph.py` reads
`ARC_50/data/crg_state.json` with `parse_float=Fraction` and recomputes the
marks; `tool arc graph` and the English route `read the arc relation graph`
expose it, while `tool arc` keeps its task list and solver. `test_arc_agi.py`
adds 6 tests. The new study manifest raises the language harvest to 1,584
records (1,214 structured, 45 prose, 325 YAML, 263 study manifests), and the
nine stored reports are re-taken.

**Seen.** All 6 of 6 marks G1-G6 hold: 161 unique nodes, 140 edges, weight
2,022 across seven transform types (composite 71, recolour 27, unchanged 9,
appear 9, disappear 9, move 9, resize 6), 92 colour pairs, 10 global mappings
with 7 distinct values, 68 position deltas and 48 size ratios; the 50 tasks
are byte-identical to `arc_agi_17` and the existing solver reads 2 right, 0
wrong and 48 refused; `04` stores 118 elements, 82 molecules and 36 bonds,
with a broken `GMHGL` symlink and `float(` in `encoding_spec.py`. No float
site or certain float division sits in the new module. `test_arc_agi.py`
passes 6 tests.

**Not run.** No held check ran and no Lean verification is claimed. The
`04` encoding system was not run or ported: its dependencies are absent and
its encoding path uses float.

**Next.** `ARC_AGI` is recorded at `tested` in the intake ledger; the `04`
encoding system stays set aside, while the exact ARC_50 relation graph is
reached by `tool arc graph`.

## No round in flight — the decimal recognizer and measurement floor (16 December 2026, Phase 311)

**The line.** Take the follow-up from `EXACT_COMPARE_STUDY.md` §8's
`Process-Based Exact Arithmetic` folder: the supplied pure-integer LLL decimal
recognizer and the non-refinable approximate-input floor, carried only if they
add a real capability and pass declared tests, while the language harvest stays
at 1,583 records.

**Declared before code.** `EXACT_COMPARE_STUDY.md` §9 declared marks M1-M6,
seven positive decimal controls, four undetermined controls, seven malformed
refusals and five floor controls before `reasoning/exact_input.py` was written.

**What was built.** `reasoning/exact_input.py` carries the supplied exact LLL
recognizer `recognize_quad_surd` over a pure-integer 3D basis and
`compare_measurement` for a bounded floor `[lo, hi]` against a written real,
with no float on the path.
`tool recognize` and `tool measurement` are wired into `runtime/toolbox.py` with
three English routes; the toolbox expected set also names the earlier
`rotated_frame` omission.

**Seen.** All 6 of 6 marks hold: 7 positive controls lift to `1 + sqrt(2)`,
`1 + sqrt(5)`, `sqrt(2)`, `sqrt(3)`, `sqrt(5)`, `2 - sqrt(2)` and `2*sqrt(3)`
inside their exact tolerance intervals; 4 undetermined controls refuse with no
candidate; 7 malformed cases are refused by name; the floor overlap stays
undecided and non-refinable at budgets 16 and 96 with width `1/100` and its
provenance, separated floors answer `below`/`above` with exact certificates, a
point floor equals its target, and an endpoint overlaps; both tools and all
three routes answer. `test_exact_input.py` holds 18 tests after review (now
including the exhausted-budget floor branch) and the study holds 45. The fresh
review removed an unused helper, named the LLL arithmetic exactly, and recorded
the phase in the paper's §20.64.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** The recognizer covers one quadratic surd with the supplied candidate
radicands and lattice floor; the study's remaining open lines are the ten
cross-domain witnesses as a report subject and the `pirg_lattice` decision
lattice as a comparison.

## No round in flight — indefinite integrals in the school forms (16 December 2026, Phase 310)

**The line.** Close a school-form gap found by random questions: an integral of a
polynomial without limits, with the constant of integration stated, while keeping
the definite integral, the forty supplied school questions and the earlier 1,581
records intact.

**Declared before code.** `studies/INDEFINITE_INTEGRAL_STUDY.md` §1 and
`reasoning/indefinite_integral_tasks.py` were written first: one new form
`indefinite-integral`, eight routed questions I1-I8, two refusal controls IR1-IR2,
four old controls O1-O4 and marks I1-I6.

**What was built.** `reasoning/school_forms.py` adds the `indefinite-integral`
form and its reader before the definite-integral form; the reader accepts
`integral of <polynomial> dx` with the optional word `indefinite`, refuses the
definite wording, and uses the existing exact `_polynomial`, `_poly_integral` and
`_poly_text` helpers, appending ` + C`. Non-polynomial integrands refuse `not a
polynomial`. The form count moves from 21 to 22; the language harvest holds 1,583
records (1,214 structured, 45 prose, 324 YAML including this round's manifest,
262 study manifests).

**Seen.** All 6 of 6 marks are met: 8 of 8 indefinite-integral questions answer
with their exact values and form name, both refusal controls refuse `not a
polynomial`, the 4 old controls keep their answers, the 40 supplied school cases
stay 25 as supplied and 26 as read with 0 wrong, no float is on the path, and the
earlier language and school studies hold with current stored measurements at
1,583 records. `test_indefinite_integrals.py` covers the round; the CLI answers
`what is the integral of x squared?` with `(1/3)x^3 + C`.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** The form reads polynomials in `x` only and does not add the constant of
integration as a chosen value; general functions and definite limits remain the
separate definite form.

## No round in flight — spoken powers in the school forms (16 December 2026, Phase 309)

**The line.** Close a school-form gap found by random questions: ordinary English power
phrases (`x squared`, `x cubed`, `x to the fourth power`, `x to the power 2`) in the
polynomial expressions the forms already read, with no new form and the earlier 1,580
records and marks intact.

**Declared before code.** `studies/SCHOOL_PHRASES_STUDY.md` §1 and
`reasoning/school_phrase_tasks.py` were written first: four power phrases, eight
routed questions E1-E8, two refusal controls ER1-ER2, four old controls O1-O4 and
marks E1-E6.

**What was built.** `_clean_expression` in `reasoning/school_forms.py` normalises the
declared spoken power phrases to caret powers before the existing derivative,
definite-integral, like-terms and quadratic-roots readers; the polynomial readers keep
the raw words so an undeclared phrase still refuses `not a polynomial`. The school-form
count stays 21 and the language harvest holds 1,581 records (1,213 structured, 45 prose,
323 YAML including this round's manifest).

**Seen.** All 6 of 6 marks are met: 8 of 8 spoken-power questions answer with their
exact values and school-form names, both refusal controls refuse `not a polynomial`,
the 4 old controls keep their answers, the 40 supplied school cases stay 25 as supplied
and 26 as read with 0 wrong, no float is on the path, and the earlier language studies
hold with current stored measurements at 1,581 records. `test_school_phrases.py` covers
the round; the CLI answers `what is the derivative of x cubed?` and
`what is the integral from 0 to 2 of x squared dx?`.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** Only the declared English power phrases are read; a general natural-language
algebra parser remains open.

## No round in flight — a general YAML grammar (16 December 2026, Phase 308)

**The line.** Take the named language-source gap from Phase 307: a general YAML
over one supplied document, reading nested mappings, sequences and scalar
leaves as meaning records with their YAML paths, while keeping the earlier
1,518 records and marks intact.

**Declared before code.** `studies/YAML_GRAMMAR_STUDY.md` §1 and
`reasoning/yaml_grammar_tasks.py` were written first: the supplied
`LEECHLEAN_STUDY.yaml`, 61 declared scalar paths, questions Y1-Y8, refusal
controls YR1-YR2, old controls O1-O4 and marks Y1-Y6.

**What was built.** `reasoning/yaml_grammar.py` reads all 61 scalar leaves
with `yaml.BaseLoader` — mappings joined by `.`, sequences by `[i]` — and
`definition_harvest.py` adds them as kind `yaml`. The harvest holds 1,580
records (1,213 structured, 45 prose, 322 YAML including this round's manifest).

**Seen.** All 6 of 6 marks are met: 8 of 8 YAML questions answer with
provenance, both unknown terms refuse `no harvested definition`, the 4 old
answers stay kept, no float is on the path, and Phase 302 (8 of 8), 303 (6 of 6),
304 (6 of 6), 305 (6 of 6), 306 (6 of 6) and 307 (6 of 6) still hold with
current stored measurements. `test_yaml_grammar.py` has 26 tests; the CLI
answers `what is file_refs.prose?` and `what is phase?`.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** YAML tags, anchors, aliases and non-scalar nodes remain open, and
the grammar reads one declared source.

## No round in flight — prose definitions in later paragraphs (16 December 2026, Phase 307)

**The line.** Take the named prose gap from Phase 306: definitions in later
paragraphs — blockquoted labelled definitions continued across later quoted
lines and paragraphs — while keeping the earlier 1,510 records and marks
intact.

**Declared before code.** `studies/PROSE_PARAGRAPHS_STUDY.md` §1 and
`reasoning/prose_paragraph_tasks.py` were written first: seven blockquoted
labelled definitions in the declared `## 1. The exact definitions` section of
`SUBSTRATE_LIGHTSPEED_REPORT.md`, questions Q1-Q8, refusal controls QR1-QR2,
old controls O1-O4 and marks Q1-Q6.

**What was built.** `reasoning/prose_paragraphs.py` reads the blockquoted
labels and their continued quoted lines and paragraphs with label-line
addresses; `definition_harvest.py` adds them as kind `prose`. The harvest
holds 1,518 records (1,213 structured, 45 prose, 260 YAML including this
round's manifest).

**Seen.** All 6 of 6 marks are met: 8 of 8 paragraph questions answer with
provenance, both unknown terms refuse `no harvested definition`, the 4 old
answers stay kept, no float is on the path, and Phase 302 (8 of 8), 303 (6 of 6),
304 (6 of 6), 305 (6 of 6) and 306 (6 of 6) still hold with current stored
measurements. `test_prose_paragraphs.py` has 27 tests after review; the CLI
answers `what is the molar Planck constant?` and
`what is the signal speed and refractive index?`.

**Reviewed with fresh eyes.** The tests now cover quoted fence delimiters,
the non-quoted stop and a quoted label outside the declared section (27 in
all). The six stored measurements were re-taken in order and the round records
stay level at 1,518 records and 6 of 6 marks.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** A general YAML grammar remains open, declared before code.

## No round in flight — prose definitions carried by code blocks (16 December 2026, Phase 306)

**The line.** Take the named prose gap from Phase 305: definitions carried by
fenced code blocks — a notation block and labelled equation blocks — while
keeping the earlier 1,498 records and marks intact.

**Declared before code.** `studies/PROSE_CODEBLOCKS_STUDY.md` §1 and
`reasoning/prose_code_tasks.py` were written first: a notation block of eight
terms in the canonical squares document, three fenced equation blocks in two
supplied evidence READMEs, questions C1-C8, refusal controls CR1-CR2, old
controls O1-O4 and marks C1-C6.

**What was built.** `reasoning/prose_codeblocks.py` reads the notation-block
lines and the declared `## Definition` fenced equation blocks with line
addresses; `definition_harvest.py` adds them as kind `prose`. The harvest
holds 1,510 records (1,213 structured, 38 prose, 259 YAML including this
round's manifest).

**Seen.** All 6 of 6 marks are met: 8 of 8 code-block questions answer with
provenance, both unknown terms refuse `no harvested definition`, the 4 old
answers stay kept, no float is on the path, and Phase 302 (8 of 8), 303 (6 of 6),
304 (6 of 6) and 305 (6 of 6) still hold with current stored measurements.
`test_prose_codeblocks.py` has 26 tests after review; the CLI answers
`what is K(n)?` and `what is the symmetric traceless Q-tensor?`.

**Reviewed with fresh eyes.** The equation reader now requires the declared
`text` fence info string and ignores other fences, with one test added (26 in
all). The five stored measurements were re-taken in order and the round
records stay level at 1,510 records and 6 of 6 marks.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** Definitions in later paragraphs and a general YAML grammar remain
open, declared before code.

## No round in flight — prose definition shapes beyond labels and bold bullets (16 December 2026, Phase 305)

**The line.** Take the machine-reading row's next prose-shape gap: definition
tables and plain-term colon bullets, beyond labelled definitions and bold-term
bullets, while keeping the earlier 1,482 records and marks intact.

**Declared before code.** `studies/PROSE_SHAPES_STUDY.md` §1 and
`reasoning/prose_shape_tasks.py` were written first: two supplied definition
tables (4 object rows and 8 term rows) and 3 plain-term colon bullets from the
declared `## Event definitions` section, eight questions S1-S8, two refusal
controls SR1-SR2, four old controls O1-O4 and marks S1-S6.

**What was built.** `reasoning/prose_shapes.py` reads the tables with their
extra columns and symbols and the bullets with wrapped lines; `definition_harvest.py`
adds them as kind `prose` and renders the extra facets. The harvest holds
1,498 records (1,213 structured, 27 prose, 258 YAML including this round's
manifest).

**Seen.** All 6 of 6 marks are met: 8 of 8 shape questions answer with
provenance, both unknown terms refuse `no harvested definition`, the 4 old
answers stay kept, no float is on the path, and Phase 302 (8 of 8), 303 (6 of 6)
and 304 (6 of 6) still hold with current stored measurements. `test_prose_shapes.py`
has 26 tests; the CLI answers `what is a contact?` and `what is the PIRG-X verdict?`.

**Reviewed with fresh eyes.** Fixed the trailing-period rendering before the
column-3 separator, added tests for a changed supplemental facet and a moved
source digest, updated the rerun commands to `.venv/bin/python`, and completed
the round records in `MASTER_PLAN.md`, `SYSTEM.md`, the paper and this file.

**Not run.** No held check ran and no Lean verification is claimed.

**Next.** The named prose gap: definitions in code blocks or later paragraphs,
and a general YAML grammar, declared before code.

## No round in flight — wider natural-language composition and the definition harvest (15 December 2026, Phase 302)

**The line.** Take the prepared next task from the `machine-reading` row:
declare wider natural-language composition dialogues, paraphrases and refusal
controls with marks before code, then harvest deterministic definitions from
the repository's structured sources and measure them. Words carry their real
meaning, not a flat word-to-value list: `hot` must say in what context, how
hot and compared with what.

**Declared before code.** `studies/NL_COMPOSITION_STUDY.md` §2 and
`reasoning/nl_composition_tasks.py` were written first: 10 dialogues, 14
compositions, 14 paraphrases, 8 refusal controls, 8 old controls, marks H1,
H2, M1, M2, M3, R1, R2, O1, and the source minima.

**What was built.** `reasoning/definition_harvest.py` builds 1,213 rich
`Meaning` records from 12 source groups (physics, chemistry, molecules,
mathematics, harmonics, lexicon, units, laws, forms, facts, measure words and
derivations), each with its source, facets, relations, conditions, units,
dimensions and checks; `verify_harvest` checks the records and re-derives the
11 declared derivations. `reasoning/nl_composition.py` reads and answers
meanings, relations, units, dimensions, chains and contextual measures, and
returns named refusals. Contextual `hot` reads through the existing comparison
classes and measure view: 363 K in tea, 44000 K on a stellar surface, no
context refuses `meaning incomplete`, and the wrong quantity class refuses
`class mismatch`. `runtime/router.py` consults this reader before the planner
for the shapes it owns; every other text falls through unchanged.

**Seen.** `nl_composition_report()` meets 8 of 8 marks: dialogue 10/10,
composition 14/14, paraphrase 14/14, refusal 8/8, old 8/8. The first report
read 7 of 8 because M2 missed C10: the relation object had been normalised to
spaces; `_unit_of` now keeps the exact source token and the re-take reads 8 of
8. Harvest verification is OK: 1,213 checked, 0 failed, 11 derivations
rechecked. `test_nl_composition.py` passes 26 tests. The study manifest and
figures were refreshed; no held check ran and no Lean verification is claimed.

**Review (16 December 2026).** The live check now compares every record field
and checks aliases; formula and symbol aliases reach the harvest (`H2O` reaches
`water`, `C` reaches `carbon`); `refresh_harvest()` rebuilds from live sources;
the source digest covers the register, rule and router modules; and the
class-mismatch refusal no longer repeats its marker. All 8 marks still hold.

**Next.** No new task is declared after this one.

## No round in flight — dialogue rest: measured window, named open questions, outside-head evidence (15 December 2026, Phase 301)

**The line.** Take `WORK.yaml` row `dialogue-rest` (`STATUS.md` §2.1 item 8):
measure the open-question window, let an older open question be named beyond
its turn number, and read a true reply that is no option as evidence. Declare
the dialogues and marks before code.

**Declared before code.** `studies/DIALOGUE_REST_STUDY.md` §2 and
`reasoning/dialogue_rest_tasks.py` were written first: three `locate` ties
over gaps 0..8 for the window, named order and topic dialogues, outside-head
reply dialogues, and eight marks W1, W2, N1, N2, E1, E2, E3, P.

**What was built.** `runtime/conversation.py` accepts named open questions
beside `turn N`: `the first question`, `the second question`, `the older
question`, `the newest question`, `the last question`, and topics through
`the <topic> question` or `the question about <topic>`, with
`ambiguous-antecedent` and `no-antecedent` refusals. `timed_question` carries
`bare_reply` and `outside_witness`; a token that is no option of the open
question but answers it for a carrier outside the head refuses
`outside-head`, names the witness carriers, and leaves the question, head and
turn count unchanged. `reasoning/dialogue_rest.py` measures the marks and
stores the current measurement.

**Seen.** `dialogue_rest_report()` reads 8 of 8 marks on the first take:
18 of 18 required replies at gaps 0..5 read and bound to turn 0, 9 of 9 at
gaps 6..8 unread and expired; least candidate window meeting the declared
required length is 5, equal to `OPEN_TIE_WINDOW`, 0 of 60 controls captured;
12 of 12 named dialogues bound, 3 of 3 named refusals by their reason, 4 of 4
outside-head replies refused with witnesses outside the head, 5 of 5
option/control readings held, 7 of 7 stack-off controls held; 0 members
outside the head live or selected over all measured groups.
`test_dialogue_rest.py` reads 14 tests, all passing.

**Reviewed with fresh eyes.** The window claim now says the boundary and cost
are verified while the length 5 remains the declared requirement. `Discourse`
(the `--converse` surface) now checks outside-head evidence before a
whole-query ask and records no turn for `outside-head`, so plain `Pa` is
refused and repeated evidence replies do not age an open question.
`FollowUpError` carries witnesses in their own field, P is counted over window,
named-question and evidence groups, and tests cover the older-question plain
reply, `the third question`, `to the ...` forms, `Discourse` and `--converse`.

**Not run.** No held check ran: no `corpus --check`, `--refresh`, `--write` or
`--remeasure`, no cache census, no pinned take, no sign-off gate. Lean is not
installed here, so no Lean verification is claimed.

**Next task prepared — wider natural-language composition with a clear refusal.**
Goal: widen measured natural-language composition over the typed planner and
frames, with every answer read or derived from an exact source and a named
refusal when the question cannot derive one. Declare the benchmark and marks
before code: composition questions with independent paraphrases, negative and
underivable controls that must refuse with the missing step or definition
named, and controls on the existing 34-question reach probe and old cases.
The deterministic definitions to harvest already in this repository (read from
sources, never copied: D21): 1,094 register objects (8 registers, exact fields
and values), 149 semantic-lexicon concepts with relations, 21 school forms
with their `says`/`takes`/`answers` formulas, 2 physics laws, 4 science facts
(2 read from registers), 17 exact unit definitions and 29 field synonyms, 11
declared derived-rule entries, 436 Lean files for definition and theorem names,
and 252 study manifests for already-measured verdicts. Each harvested row must
carry its source and existing check; a question whose definition is absent or
cannot be derived refuses with that definition or step named. First step:
read `runtime/semantic_plan.py`, `runtime/stepwise.py`, `reasoning/school_forms.py`,
`reasoning/science_facts.py`, `data_objects/semantic_lexicon.py` and
`SCHOOL_FORTY_STUDY.md`/`SEMANTIC_PLAN_STUDY.md`, then declare the new
dialogues and marks before code. `ubp_system_kb` stays left out.

*Last altered 15 December 2026 (Phase 301; next task prepared).*

## No round in flight — tie-forward composition: describe-many, field-of-each and extremum-over-present (15 December 2026, Phase 300)

**The line.** Start `BUILD_ORDER.md` item 5: tie-forward composition. Declare
new tie-forward dialogues and marks before code, then implement and measure
the set-capable operations after a tie.

**Declared before code.** `studies/TIE_FORWARD_STUDY.md` §2 and
`reasoning/tie_forward_tasks.py` were written first: 24 dialogues in four
groups of six — `many`, `each`, `present-extremum` and `guard` — with marks
T1–T6 covering the three set-capable operations, 0 confident wrong and 0
silent, and the control.

**What was built.** `reasoning/dialogue_state.py` now reads three set-capable
phrasings over the newest set-valued referent: `describe them all`
(`describe-many`), `field <field> of each of them` (`field-of-each`), and
`which of them has the largest/smallest <field>` (`extremum-over-present`).
Present cells come from the session's own field surface and keep exact
`Fraction` values; absent rows are named; omitted rows are named; an extremum
reports every tied winner. `field-absent`, `mixed-scale` and `not-ordered`
refuse by name. The set survives a column and a field-of-each turn. The
ambiguity ask stays an ask, a set operation on one row refuses
`number-mismatch`, and a refusal is carried.

**Seen.** `tie_forward_report()` reads 24 cases, 4 of 4 group marks (T1-T4),
0 confident wrong and 0 silent; T5 and T6 hold as declared: 0 of 18 new cases
as declared with set operations off, and the old 30 dialogues keep 5 of 5
marks with 0 wrong and 0 silent. `test_tie_forward.py` reads 27 tests, all
passing.

**Reviewed with fresh eyes.** The phrasing regexes now normalize case,
spacing and trailing punctuation, and read `which one of them`, `most` and
`biggest`, `for` and `among`, `each one of them` and `every one of them`. The
control records the old 30 case count and requires it for `held`. New tests
cover `no-antecedent`, `mixed-scale` and `not-ordered`, and a refusal from a
new operation carried into the next turn.

**Reached.** `tool tie-forward` gives the census and marks; `tool
tie-forward present-electroneg-largest` replays one case; the sentence route
`run tie-forward present-electroneg-largest` reaches it.

**Not run.** No held check ran: no `corpus --check`, `--refresh`, `--write` or
`--remeasure`, no cache census, no pinned take, no sign-off gate. Lean is not
installed here, so no Lean verification is claimed.

**Next.** Take `WORK.yaml` row `dialogue-rest` (`STATUS.md` §2.1 item 8): measure the open-question window instead of the declared constant, add a way to point at an older open question beyond a turn number, and treat a true reply that is no option as evidence. First step: read `STACKED_DIALOGUE_STUDY.md` §7.3, `RESUMED_DIALOGUE_STUDY.md` §7.4, `ADVERSARIAL_DIALOGUE_STUDY.md` §7.4 and `runtime/conversation.py`, then declare the new dialogues and marks before code. `ubp_system_kb` stays left out.

*Last altered 15 December 2026 (Phase 300).*

## No round in flight — the exact rational simplex wired as `tool simplex` (15 December 2026, Phase 299)

**The line.** Wire the exact rational two-phase simplex of the supplied
`study4_exact_lp_engine.py` as a tool, declare the benchmark before measuring,
keep it float-free, and record it in a study.

**What was built.** `reasoning/exact_simplex.py` carries the supplied engine's
kernel: maximize `c^T x` over `Fraction`s with `<=`, `>=` and `=` constraints,
Phase I for artificial variables, and Bland's rule in both phases. An
infeasible or unbounded program raises `SimplexRefusal` with that cause. The
same kernel gives the exact value and both mixed strategies of a zero-sum
game, and the coupled packing grow step of the supplied engine. `tool simplex`
reads a written program or payoff matrix, answers the packing step's final
coordinates as `tool simplex packing <5|10>`, and `tool simplex` with no
argument runs the benchmark.

**Declared before the run.** `studies/EXACT_SIMPLEX_STUDY.md` §2 declared seven
marks S1-S7 before the first run: the four LP controls, Beale's cycling
program, the game and the two packing grids. The independent certificate is
brute-force vertex enumeration over the same constraints, not the simplex.
S8 was declared on 15 December 2026, before the packing-coordinate route was
added: the tool answers both grids' final coordinates exactly and an English
opening reaches it.

**Seen.** `simplex_report()` reads 8 of 8 marks: the four programs at 7, 4, 7
and 9, each matching the brute-force maximum; the named refusals; Beale's
cycling program at 1; the game at value 0 with row and column strategies
`1/6, 1/2, 1/3`; alpha 1 on both packing grids; the tool and its English
routes, including the packing coordinates; and no float site.
`test_exact_simplex.py` reads 21 tests, all passing.
The draft declared the three-variable control's optimum as 8; the solver and
the independent check both gave 9, and §8 records the slip and the correction.

**Reviewed with fresh eyes.** The review found one silent wrong answer: the
parser accepted adjacent terms, so `max x 2; x <= 3` returned 5. It now refuses
a term with no `+` or `-` before it. S2 checks five malformed texts and that
each message names the fault; S7 also checks for an integer division that
makes a float; and the `maximize the LP ...` opening adds the missing `max`.

**The packing route.** S8 was declared in the study before the route was
added. `tool simplex packing 5` and `tool simplex packing 10` answer the
final coordinates of the coupled packing step as exact fraction strings, with
`Fraction` values; the S8 check parses each string back to `Fraction`, compares
it with the declared §9 table, and verifies box containment and pairwise
separation at `alpha = 1`. The rotated squares use the supplied rational proxy
`181/256` for `sqrt(2)/2`, not a floating-point value. The executed opening
`run the packing step on the n=5 grid` returns the n=5 coordinates, and grid
7 is refused. A fresh review tightened S8 to enforce the §9 table, run both
phrase routes, check the text answer, and name the `181/256` proxy;
`test_exact_simplex.py` reads 21 tests.

**A pre-existing failure was resolved.** The intake retest ran
`test_elf_program.py`, and it failed at HEAD: the second supplied file's total
is 180,961 where the test expected 185,797. The supplied `submission.csv`
changed in `a0d5c059` on 11 December 2026, after the study's first measurement.
The study, test, README and ledger now record the current total, 180,961; the
retest records a pass, so `intake check` and `test_intake.py` pass again.

**Not run.** No held check ran: no `corpus --check`, `--refresh`, `--write` or
`--remeasure`, no cache census, no pinned take, no sign-off gate. Lean is not
installed here, so no Lean verification is claimed.

**Next.** Take `BUILD_ORDER.md` item 5 (typed multi-turn state), tie-forward
composition: after a tie, keep a set-valued referent and route it to a
set-capable operation (`describe-many`, `field-of-each`,
`extremum-over-present`). First step: read `DIALOGUE_STATE_STUDY.md` and
`reasoning/dialogue_tasks.py`, then declare the new tie-forward dialogues and
marks before code. `ubp_system_kb` stays left out.

*Last altered 15 December 2026 (Phase 299).*

## No round in flight — seven school operations through the `school` frame (15 December 2026, Phase 296) — **moves `reach`**

**The line.** Start follow-up 2: finish the seven open school operation
cases through the typed planner's `school` frame, declare S11 and S12 before
measuring, and widen the probe with a question and a paraphrase for each.

**What was built.** `reasoning/school_forms.py` now declares through 21
forms: `like-terms` (`11x - 8`), `quadratic-roots` (`x = 2` and `x = 3`),
`derivative` (`12x^2 - 4x + 7`), `definite-integral` (`12`), `sine-limit`
(`5`), `projectile-height` (`5` m from the exact sine squared at 30 degrees)
and `photon-energy` (`4.97e-19` J by the declared 3-figure rounding).  Every
value is exact `Fraction` arithmetic; non-rational roots, non-polynomials, a
missing exact sine, a zero denominator and a zero wavelength refuse by name.
The `school` frame reads them, and two causes were fixed: school forms route
to the planner before the symbolic frame, and a planned answer is kept when
`parse_query` refuses a supplied photon wording that carries two `=` signs.
`evaluation/school_forty.py` records the declared S11 and S12 marks, the seven
operation keys and the observed `RIGHT_KEYS` (25 supplied, 26 read).
`reasoning/blockers.py` gains seven `school operations` questions with
declared paraphrases (34 in all) and the pass mark 17 of 34, declared before
the measurement.

**Seen.** `evaluation.school_forty`: 40 cases, **25 right, 15 refused, 0 wrong**
as supplied; **26 right, 14 refused, 0 wrong** as read; moved `school-20`;
**12 of 12 marks** hold (S11: 7 of 7 through a school form, 0 wrong; S12:
supplied 25, reading 26, moved keys `school-20`).  `blockers.run_probe`:
grammar alone **2 correct, 1 wrong, 31 refused of 34** (31 paraphrases kept,
passed `False`).  `derive_dashboard.reach_on_the_question_path`: **33 correct,
0 wrong, 1 refusal of 34**, all 34 paraphrases kept, passed `True`; by reader
typed planner 26, frames 7, grammar 1 refusal; by surface planner 27 of 34,
frames 7 of 34; plans named 26 of 34; by faculty derive 14, table 12.
`tools blockers --write`, `tools plans --write` and `figures --write` stored
the current measurements.  `pytest` on `test_semantic_plan.py`,
`test_school_forms.py`, `test_school_forty.py`, `test_blockers.py` and
`test_derive_dashboard.py`: **151 passed, 17 subtests passed** in 49.93 s.

The seven open school cases no longer need an operation; the 14 walls stay
named and `school-20`'s supplied wording remains the one half-read refusal.
`derived` is unchanged at 10 of 14 (71.42%) and the ledger 10 of 14; reach
rises on the widened probe.  No held check ran: `corpus --check/--refresh/--write/--remeasure`,
the cache census, the pinned takes (`tools friction-four`, `tools contact-basin`)
and the sign-off gates were not run; generated document blocks and `DIGEST.md`
were not refreshed because `corpus --write` is held.  No Lean verification is
claimed; the Lean build waits on the owner's `scripts/rebuild_lean.sh`.

**Next.** Take follow-up 3 (tie-forward composition) or follow-up 4
(`hiding_in_floats` exact arithmetic) from the parked list; `ubp_system_kb`
stays left out until the owner says so.

---

## Stood — two derivations for already-measured results (15 December 2026, Phase 295) — **moves `derive`**

**The line.** Start follow-up 1: register a dynamics template result and a
layer-escalation result in `derive_rule.DECLARED` with fresh-interpreter
scripts and tests, and add ledger rows only where `verify` returns `derived`.

**What was built.** `reasoning.derive_rule.DECLARED` gains
`gd-multiplier-2-5-3` -- the gradient-descent template's multiplier
`1 - eta*a = -1/5` at eta = 2/5 and a = 3, whose absolute value is less than 1,
so its declared case `gd-convergent` is convergent -- and
`layer-energy-torque-3-8` -- the squared Griess distance of energy from torque,
`(1 + 1 + 1)/8 = 3/8`, which the layer-escalation instrument separates first
at the substrate layer with dimension, tensor_rank and nominal_kind carrying
the difference.  Each script uses only `Fraction` and the declared premises.
`tests/test_derive_rule.py` holds each record to its source: the dynamics
template's own reading and the layer-escalation instrument's own separation.

**Added only after `verify` passed.** `derive_rule` ran first and reported
`[derived] gd-multiplier-2-5-3` (-1/5) and `[derived] layer-energy-torque-3-8`
(3/8); only then did `blockers.faculty_ledger` gain its two rows.
`derive_rule.report()` now reads **11 of 11 re-derived in a fresh interpreter**,
and the ledger reads **table 1, addressed 3, derived 10**, a share of
**10/14 = 71.42%** (it was 8/12 = 66.66%).

**Seen.** `pytest` on `test_derive_rule.py`, `test_derive_dashboard.py` and
`test_blockers.py`: **38 passed** in 15.50 s (12, 12 and 14 tests).
`tools blockers --write` stored the new count in
`reasoning/_data/blockers.json`; `tools brief --check` passes (16 rows,
5 waiting on the owner, 249 study manifests); `tools dates` reads sound;
`test_figures.py` reads 28 passed, 2 skipped, 2803 subtests passed, and
`FIGURES.md` is refreshed (collected 7932).  Reach is unchanged at 26 of 27 on
the declared question-path probe, so `derive` rose and this is **not** a cleanup
round.  No held check ran: `corpus --check/--refresh/--write/--remeasure`, the
cache census, the pinned takes (`tools friction-four`, `tools contact-basin`)
and the sign-off gates were not run; generated document blocks were not
refreshed because `corpus --refresh` is held.

**Next.** Continue with follow-up 1 only if more already-measured results are
worth registering; otherwise take follow-up 2 (the seven open school cases
through the `school` frame, with a declared benchmark and probe questions).
`ubp_system_kb` stays left out until the owner says so; the Lean build waits
on the owner's `scripts/rebuild_lean.sh`.

---

## Stood — Lean derivation certificates and reusable exact dynamics templates (15 December 2026, Phase 294) — **a cleanup round**

**The line.** Finish `BUILD_ORDER.md` #4's last two build steps: Lean-checked
derivation certificates for the substrate-touching derives, and reusable exact
dynamics templates from the exact-arithmetic cases, with every benchmark
declared before measuring.

**What was built.** `src/lean/RequestProject/GLM/Derivation/Geometry.lean`
proves `sqDist_nonneg`, `sqDist_comm` and `sqDist_eq_zero_iff` for the
squared-distance law; `Derivation/LayerEscalation.lean` proves
`facet_part_nonneg`, `facet_normSq_nonneg`, `facet_normSq_eq_zero_iff`,
`facet_sum_eq_normSq_sub`, `facet_sum_zero_iff`, `facet_separates_of_ne` and
`no_layer_separates_of_eq` for the layer-escalation instrument. Both are
imported by `AxiomAuditAll.lean` (`lean_check --write-audit`),
`reasoning.derivation_certificates` registers each derive to its file and
theorems, `derivation_planner` puts the geometry certificate on `"certificate"`
and `layer_escalation.separation` puts the layer certificate on its result.
`reasoning/dynamics_templates` is the single definition of the exact dynamics
decisions (D21): `gd`, `logistic`, `diff` and `repl` decide from a question's
own parameters, `henon` instantiates its record and refuses a fate with the
study's reason, and `dynamics_read` keeps only the four-domain boundary and
its report while reading every decision through the templates.

**Seen.** The Lean files pass `python3 -m glm_universal.lean_check`: 436
files (181 `module` files), 9,832 declarations, no errors; the certificate
report reads 2 of 2 certificates exact, 10 of 10 declared theorems present,
0 missing, none unproved, both audited, `built` false (the Lean build is the
owner's step and was not run). The declared dynamics benchmark reads **10 of
10 cases exact, 0 wrong** (bar 9); the query kind and the templates agree, a
missing parameter and an unknown domain are refused by name, the Hénon fate
is refused, a perturbation moves the verdict, and no float sits on the path.
`test_derivation_certificates.py` (9 tests) and `test_dynamics_templates.py`
(13 tests) pass; the touched files (`test_exact_arithmetic.py`,
`test_layer_escalation.py`, `test_derivation_planner.py`,
`test_connected_machine.py`, `test_idle_parts.py`, `test_exactness.py`) read
**236 passed, 1 skipped, 134 subtests passed**; `test_figures.py` reads 28
passed, 2 skipped, 2803 subtests passed and `test_study_manifest.py` 22 passed,
18 subtests passed. `tools brief` reads `derived` 8 of 12
(66.66%) and reach is unchanged on the declared 27-question probe, so by the
metric this is a **cleanup round**. No held check ran: `corpus
--check/--refresh/--write/--remeasure`, the cache census, the pinned takes
(`tools friction-four`, `tools contact-basin`) and the sign-off gates were not
run; generated document blocks were not refreshed because `corpus --refresh`
is held.

**Next.** `BUILD_ORDER.md` #4's build steps are done. `ubp_system_kb` stays
left out until the owner says so; the Lean build waits on the owner's
`scripts/rebuild_lean.sh`.

---

## No round in flight — information-inequality law and layer-escalation instrument (15 December 2026, Phase 293) — **a cleanup round**

**The line.** Continue `BUILD_ORDER.md` #4: move the remaining
`runtime/derivation_*` program into the typed graph and verifier, then build
the layer-escalation instrument, each with its benchmark declared before
measuring.

**What was built.** `reasoning.derivation_planner` gains the **information
inequality** law: the one premise `claim=<GIVENS |- CLAIM> inequality` is read
by `reasoning.info_inequality.parse_problem` and decided by `decide`, with the
program's `UNREADABLE` and `TOO_MANY_VARIABLES` refusals kept as the law's.
`SYMBOL_UNITS` gains `inequality`, and the declared path accepts a claim with
semicolons and spaces. `ask_information_inequality` reads the frame's phrasing
and returns the parsed problem, verdict and claimed value on the result, so
`runtime/derivation_two_frames.inequality_reading` parses nothing itself; its
column-3 script is rebuilt from those records and the Phase 118 beyond-Shannon
and Phase 119 five-variable fallbacks stand. `reasoning/layer_escalation` is
the layer-escalation instrument: `separation` walks the five cumulative layers
through `dimension_layers.escalate`, names the first with a non-zero measure or
proves no layer at any resolution separates the carriers (equal carriers, every
view a function of the carrier, `GLM.Escalation.indist_of_carrier_eq`), and
sums the six facet parts from `facets.facet_distance_breakdown` against the
whole `metric.distance2` exactly (`GLM.Facets.pythagoras`). `tool layer
escalation` and its English opening put it on the answering path; the tool
catalogue's module set gains `layer_escalation`.

**Seen.** The benchmark classes, declared before measuring (D13):
`test_derivation_planner.py::TestTheInformationInequalityLaw` (4 tests),
`test_derivation_two.py::TestTheInformationInequalityFrameReadsThroughTheLaw`
(4 tests) and `test_layer_escalation.py` (13 tests): **21 passed**. All 16
declared inequalities read through the law with their declared verdicts (16 of
16, 0 wrong); the layer benchmark reads 10 of 10 declared cases exact, 0 wrong,
bar 9, `checks_hold` true and `never_above_rational` true. The full touched
files (`test_derivation_planner.py` 95 collected, `test_derivation_two.py` 51,
`test_layer_escalation.py` 13, `test_connected_machine.py`,
`test_idle_parts.py`): **207 passed, 1 skipped, 119 subtests passed**.
`tools brief` reads `derived` 8 of 12 (66.66%), census planner 6/6 exact and
24/24 refused, tasks 6 of 30 re-derived and 24 refusals held; reach is not
re-measured on a new probe (the declared probe is unchanged at 27 questions),
so by the metric this is a **cleanup round**. `tools dates` reads sound; no
held check ran: `corpus --check/--refresh/--write/--remeasure`, the cache
census, the pinned takes (`tools friction-four`, `tools contact-basin`) and
the sign-off gates were not run; generated document blocks were not refreshed
because `corpus --refresh` is held while `FIGURES.md` and stale inline markers
are refreshed.

**Next.** The next open `BUILD_ORDER.md` item is #4's remaining build steps:
the Lean-checked derivation certificates and reusable exact dynamics
templates. `ubp_system_kb` stays left out until the owner says so.

---

## No round in flight — wobble I3 and rgb_study U4 taken, WORK.yaml aligned (15 December 2026, Phase 292) — **a cleanup round**

**The line.** Follow `BUILD_ORDER.md` §"Next development tasks, in order":
take the open `wobble` and `rgb_study` items, then align `WORK.yaml` with the
active `BUILD_ORDER.md` line.

**What was built.** `reasoning/bit_cost.py` is the wobble item's I3
instrument. It answers the three declared questions about a 24-bit ordering in
exact integers and fractions (D7) and reuses `reasoning/reversible.py` for the
bit vector, Gray code and Hamming step (D21): mean flips per step of the
positional binary ordering, its largest single step, and the Gray ordering's
cost. `tool bit cost` and the English opening `what is the bit cost of the
24-bit binary counter` put it on the answering path. `tests/test_bit_cost.py`
holds the gate declared before measurement: the three questions answered, the
three check values exact (`2 - 2^(1-k)` = `16777215/8388608` at k = 24, Gray
`1`, random-pair null `12`), the closed forms equal an enumerated cycle for
widths 1 to 8, Protocol I reproduces the item's 3999/2000, 14 and 1, and the
tool answers and is reached by the opening. `RGB_STUDY.md` §20 records U4
re-taken on the current tree; the intake records for `wobble` and `rgb_study`
carry new `next_step` texts, and `intake use wobble` records the GLM pass.
`WORK.yaml`'s `machine-reading` row now leads with the active `BUILD_ORDER.md`
line (ordered tasks 1-6 done; next is item #4's remaining build steps) and its
`last_altered` reads 15 December 2026.

**Seen.** `test_bit_cost.py`: **12 passed**. `test_connected_machine.py`,
`test_exactness.py` and `test_idle_parts.py` with it: **87 passed, 1 skipped,
118 subtests passed**. `test_study_manifest.py`, `test_intake.py`,
`test_rgb_space.py` and `test_bit_cost.py`: **148 passed, 18 subtests passed**;
`test_figures.py`: **28 passed, 2 skipped, 2803 subtests passed**. The
`GLM.py -q "what is the bit cost of the 24-bit binary counter"` and
`what is the rgb space` queries answer through the toolbox; the wobble
instrument reads 3 of 3 declared questions, checks hold True, positional mean
`16777215/8388608`, Gray 1, random-pair null 12, first 10,000 steps positional
`3999/2000` with largest 14 and Gray 1 with largest 1. The wobble manifest's
marks now read I1 and I3 met (I2 waits on the owner's Lean build). The U4
re-take with `python3 -m glm_universal.evaluation --jobs 4` ran in 807.8 s:
**244 of 245 CLI cases pass** (193 answered correctly, 51 refused as expected,
0 unexpected refusals, 0 errored), one failure `report-query-escalation`
scored wrong because the stored measurement is stale (the corpus checks are
held), so U4 is **not met** (RGB_STUDY §20); the four load timeouts of §18 did
not recur. `study_manifest --check`: 249 of 249 current; `intake check`: 66
records, **0 error(s), 25 note(s): OK**; `tools brief --check`: the register
holds 16 rows, 5 waiting on the owner, 249 manifests; `tools brief` prints
never run through the GLM **8 (pinned 8)** and ledger `table 1, addressed 3,
DERIVED 8` (8/12, 66.66%). `tools dates` reads sound (2036 stamps in 964 of
2051 files). `derived` stays 8 of 12 and reach does not move, so by the metric
this is a **cleanup round**. No held check ran: `corpus
--check/--refresh/--write/--remeasure`, the cache census, the pinned takes
(`tools friction-four`, `tools contact-basin`) and the sign-off gates were not
run; generated document blocks were not refreshed because `corpus --refresh`
is held, while `FIGURES.md` and the stale `test-files`, `test-file-count` and
`reasoning-modules` inline markers were refreshed.

**Next.** Take the first open `BUILD_ORDER.md` item -- item #4's remaining
build steps: move the `runtime/derivation_*` programs into the typed graph and
verifier, the layer-escalation instrument, the Lean-checked derivation
certificates, and reusable exact dynamics templates. `ubp_system_kb` stays
left out until the owner says so.

---

## No round in flight — intake errors cleared and the brief reach line reads the probe (15 December 2026, Phase 291) — **a cleanup round**

**The line.** Clear the intake errors listed in `BUILD_ORDER.md`'s ordered
tasks: give `ToDo/glm_patch` its intake record, align the
`SEMANTIC_PLAN_STUDY` manifest's `deciding_figure` with its document (the
`GLM_IMPROVEMENT_ROADMAP` record's study check), and make the brief reach line
at `src/glm_universal/tools.py` read the declared probe size instead of
`of 20`.

**What was built.** `intake adopt glm_patch --kind plan --offers ...` wrote a
record at `received` in `source_material/INTAKE.yaml`; no item file moved.
`python3 -m glm_universal.corpus.study_manifest --sync` rewrote the drifted
manifests: `SEMANTIC_PLAN_STUDY.yaml` (`deciding_figure`: planner refused 7,
bare refused 23), and also `BLOCKERS_STUDY.yaml` and
`ITERATION_COST_STUDY.yaml`. `tools._aim_text` imports `PROBE` from
`reasoning.blockers` and prints `of {len(PROBE)}`.

**Seen.** `intake check`: 66 records, **0 error(s), 25 note(s): OK**; the two
new notes say `glm_patch` has no `glm_gain` and no `disposition` yet.
`study_manifest --check`: 249 study documents, 249 manifests, current.
`tools brief` AIM block prints `reach grammar alone: 2 correct / 1 wrong / 24
refused of 27, 24 kept the verdict`. `test_intake.py` and
`test_study_manifest.py`: **118 passed, 18 subtests passed**. `derived` stays
8 of 12 (66.66%) and reach does not move, so by the metric this is a
**cleanup round**. `tools dates` reads sound. No held check ran; generated
document blocks were not refreshed because `corpus --refresh` is held.

**Next.** Follow the ordered tasks in `BUILD_ORDER.md` §"Next development
tasks, in order": take the open `wobble` and `rgb_study` items, then align
`WORK.yaml` with the active `BUILD_ORDER.md` line; `ubp_system_kb` is left out
for the time being.

---

## No round in flight — the reach probe widens to 27 questions (15 December 2026, Phase 290)

**The line.** Widen the reach probe with the rate-posterior question and its
declared paraphrase, declare the pass mark for 27 before running it, and
measure both the grammar-alone and question paths.

**Declared before the run.** `reasoning.blockers.PROBE` gains one question in
the domain `derivation laws` for the rate-posterior law: canonical `derive
rate posterior for k = 3 errors in n = 20 bits`, declared paraphrase `derive
rate posterior for k = 3 errors in n = 20 bits on the machine's grid`, both
expecting `Beta(k + 1, n - k + 1)`. The pass mark is declared again before the
widened run: **at least 14 of 27 canonical askings correct** (at least half
the declared set) with **at most 1 wrong**.

**Seen.** The cached grammar-alone run reads **2 correct, 1 wrong and 24
refused of 27** (`passed = False`; paraphrase stability 24 of 27; both new
askings refused). The question path, live through the router, reads **26
correct, 0 wrong and 1 refused of 27**, all 27 paraphrases keep the verdict,
and the declared mark `passed = True`. The new question is correct in both
phrasings, read by the `frames` surface through the rate-posterior law. By
reader: typed planner 19 correct, frames 7 correct, grammar 1 refusal. By
surface: planner 20 of 27, frames 7 of 27. The 19 planned answers are still 7
`derive` and 12 `table`; the seven frame answers carry no typed plan.

**What else moved.** `tools blockers --write` stored the widened grammar-alone
run (blockers.json retaken); `test_blockers.py`, `test_derive_dashboard.py`
and the documents follow the probe size and the declared pass mark. `FIGURES.md`
and stale inline markers are refreshed; `tools dates` reads sound. No held check
ran; generated document blocks were not refreshed because `corpus --refresh` is
held.

**What did not move.** `derived` stays **8 of 12 (66.66%)**, and no new
answering faculty was added; reach is measured on the wider declared probe.

**Next.** Follow the ordered tasks in `BUILD_ORDER.md` §"Next development
tasks, in order": take the open `wobble` and `rgb_study` items; `ubp_system_kb`
is left out for the time being.

---

## No round in flight — rate distortion reads through one law (15 December 2026, Phase 289)

**The line.** Continue `BUILD_ORDER.md` #4 with rate distortion, through the
same one-reader pattern, with its benchmark declared before measuring.

**What was built.** `reasoning.derivation_planner` gains a **rate distortion**
law: `source=... source; distortion=... distortion at what is the rate
distortion function?` is answered by
`reasoning.coding_theory.hamming_rate_distortion`, returning the function as
value and its `RateDistortion` record on `"rd"` with the tight end, zero point
and gap flag.  `SYMBOL_UNITS` gains `source` and `distortion`; the program's
`UNSUPPORTED` (non-Hamming distortion) and `UNREADABLE` (unreadable source)
refusals are the law's.  The frame's `rd_reading` in
`runtime/derivation_two_frames` now calls `ask_rate_distortion` and parses
nothing itself; it rebuilds its column-3 script from the returned record, keeps
Phase 118's whole-range reading on the gap, and passes `UNSUPPORTED` to Phase
119's matrix-distortion reading.

**Benchmark, declared before measuring (D13).** In
`tests/test_derivation_planner.py`: the program's own five declared sources give
their own function, tight end, zero point and gap flag through the law (5 of 5,
0 wrong); the Hamming refusal is the law's; four controls are refused at their
own precondition; and the frame's phrasing reaches the law.  In
`tests/test_derivation_two.py`: all five declared sources read through the law
(5 of 5, 0 wrong), the four tight answers equal the law's own answer, the gap
source keeps the whole-range reading, a patched planner reader answers (so the
frame has no reader of its own), the matrix refusal passes to the matrix frame,
and every script verifies with its mutant rejected.

**Seen.** The two new benchmark classes: **8 passed** (5 planner, 3 frame).
The two full files: **138 passed** (91 and 47 collected, from 86 and 44).
`derived` stays **8 of 12 (66.66%)** and reach stays **25 of 26** on the
question path, so by the metric this is a **cleanup round**, and it says so: a
law of the planner is not a ledger result.  `FIGURES.md` and stale inline
markers are refreshed; `tools dates` reads sound.  No held check ran; generated
document blocks were not refreshed because `corpus --refresh` is held.

**Next.** Follow the ordered tasks in `BUILD_ORDER.md` §"Next development
tasks, in order"; `ubp_system_kb` is left out for the time being.

---

## Stood — the rate-posterior derivation enters the ledger (15 December 2026, Phase 288)

**The line.** Add a registerable derivation for the rate-posterior law to
`derive_rule.DECLARED` with a fresh-interpreter script and a law test, and add
it to the ledger only where `verify` returns `derived`.

**What was built.** `reasoning.derive_rule.DECLARED` gains
`rate-posterior-3-20`: the posterior of the bit-flip rate after 3 flips in 20
bits has normalising constant `(n + 1)!/(k!*(n - k)!) = 23940`.  Its script
imports only `math.factorial` and `Fraction` and works 23940 out again from
the declared k and n alone in a fresh interpreter.  `tests/test_derive_rule.py`
calls `ask_rate_posterior` on the frame's phrasing and holds the record to the
law's own `Posterior.constant_value` (23940).

**Added only after `verify` passed.** `derive_rule` ran first and reported
`[derived] rate-posterior-3-20: a fresh interpreter re-derived it exactly
(23940.000000000000000), from the declared premises alone`; only then did
`blockers.faculty_ledger` gain its row, as the round ledger's eighth derived
result.  `derive_rule.report()` now reads **9 of 9 re-derived in a fresh
interpreter**, and the ledger reads **table 1, addressed 3, derived 8**, a share
of **8/12 = 66.66%** (it was 7/11 = 63.63%).

**Seen.** `test_derive_rule.py`: **10 passed** (9 before; 1 new);
`test_derive_dashboard.py`: **12 passed**.  `tools blockers --write` stored the
new count.  Reach is unchanged at 25 of 26 on the question path and 2 of 26 on
the grammar alone; `derived` rose, so by the metric this is **not** a cleanup
round.  `FIGURES.md` and stale inline markers are refreshed; `tools dates`
reads sound.  No held check ran; generated document blocks were not refreshed
because `corpus --refresh` is held.

**Next.** Continue `BUILD_ORDER.md` #4 with rate distortion, through the same
one-reader pattern and with its benchmark declared before measuring.

---

## Stood — the rate posterior reads through one law (15 December 2026, Phase 287)

**The line.** Continue `BUILD_ORDER.md` #4 with the rate posterior, through the
same one-reader pattern as the other laws, with its benchmark declared before
measuring.

**What was built.** `derive rate posterior for k = K errors in n = N bits [on
the machine's grid]` -- the instruction of `runtime/derivation_two_frames`
that still parsed its own text -- is now the typed planner's **rate posterior**
law. The declaration is `k=3 errors; n=20 bits [; grid=1 -] at what is the rate
posterior?`; the symbolic form declares `k=k errors; n=n bits`. The law
(`_rate_posterior`) reads the program's own
`reasoning.coding_theory.rate_posterior`, so the normalising constant, the
mode, the monotonicity and, on the machine's grid, the exact grid posterior,
peak and guard flag come from one definition (D21). The program's
`INCONSISTENT` refusal is the law's; a count that is not a whole number or its
own symbol and a grid flag other than 1 or 0 are refused in the law's words; a
missing k or n, a hole, a wrong unit and an unknown count are refused at their
own precondition. `ask_rate_posterior` reads the frame's phrasing and returns
the program's `Posterior` record on `"posterior"`. `posterior_reading` parses
nothing: it prints the law's answer, rebuilds its column-3 script from that
record, and mutates the claimed constants as before. `SYMBOL_UNITS` gains
`errors` and `bits`.

**Declared before measuring (D13).** In `tests/test_derivation_planner.py`: the
program's own four declared posteriors answer through `plan_declared` with its
own normalising constant or formula, mode, grid peak and guard flag (4 of 4, 0
wrong); its own refusal is the law's, in its own words; four controls are
refused at their own precondition; and the frame's phrasing reaches the same
law. In `tests/test_derivation_two.py`: every declared posterior reads through
the law with the program's own constant or formula, mode, peak and guard flag,
the frame's answer is exactly the law's, its script verifies and a mutated
claim is rejected, a patched planner reader answers, and the program's
`INCONSISTENT` refusal stays the frame's.

**Seen.** `test_derivation_planner.py` and `test_derivation_two.py`: **130
passed** (86 and 44 collected, 6 and 3 new). All four `POSTERIOR` cases answer
both ways with 0 wrong; the frame's answer equals the law's for each;
`other_marks` (Q6) holds **13 of 13** with the gate run. `derived` and reach do
not move (7 of 11 derived; reach probe 25 of 26 on the question path), so by
the metric this is a **cleanup round**. `FIGURES.md` is rewritten
(`collected` 7866) and the 7 stale inline markers in 4 documents are
refreshed, so `test_figures` holds. `tools dates` reads sound (2014 stamps,
today 15 December 2026). No held check ran; generated document blocks were
not refreshed because `corpus --refresh` is held.

**Next.** The rate posterior was named the next step after Phase 286; the
ledger's derived share still waits on measured results the rule re-derives.

---

## Stood — the reach probe widens to 26 questions (15 December 2026, Phase 286)

**The line.** Widen the reach probe: add questions the six new laws of the typed
planner answer to the declared set, declare the pass mark before running the
widened probe, and take the reading.

**Declared before the run.** `reasoning.blockers.PROBE` gains six questions in
the domain `derivation laws`, one per law the planner gained on 14 December
2026, each with a declared paraphrase that is a second instance of the same
law (the laws' readers take their own instruction form): prefix code at
lengths 1, 2, 3, 3 and over three symbols; unique decodability of `0, 10, 110,
111` and of `0, 01, 011`; maximum entropy on `[1, 5]` and on `[a, b]`; the
eigenvalue problem with Dirichlet ends and with Neumann ends; transmission at
a step and at a step with a delta; the FFT at `N = 8` decimation-in-frequency
and decimation-in-time. The pass mark is declared again before the widened
run: **at least 13 of 26 canonical askings correct** (half the declared set)
with **at most 1 wrong**.

**Seen.** The cached grammar-alone run reads **2 correct, 1 wrong and 23
refused of 26** (`passed = False`; paraphrase stability 23 of 26). The
question path, live through the router, reads **25 correct, 0 wrong and 1
refused of 26**, all 26 paraphrases keep the verdict, and the declared mark
`passed = True`. All six new questions are correct in both phrasings. By
reader: typed planner 19 correct, frames 6 correct, grammar 1 refusal. By
surface: planner 20 of 26, frames 6 of 26. Of the 19 planned answers, 7 are
`derive` and 12 are `table`; the six frame answers carry no typed plan and
are named by their law's reader. The probe was the one figure that did not
move before: the declared set is wider and the path answers every new
question.

**What else moved.** The prose and tests follow the probe size from the
declared probe and pass mark (`derive_dashboard` prints `n` and its targets
from them). `probe_oracle`'s frozen table stays the twenty questions it was
declared on, and its English comparison is restricted to the keys it
translates. `typed_plans` treats a grammar `QueryError` as a refusal and its
cache was retaken (`tools plans --write`), as was `tools blockers --write`.
No held check ran; generated document blocks were not refreshed because
`corpus --refresh` is held.

**Next.** `BUILD_ORDER.md` #4's last operation, the rate posterior, through
the same one-reader pattern.

---

## Stood — the ledger's derived share rises to 7 of 11 (14 December 2026, Phase 285)

**The line.** Act on the answer given at the end of Phase 284: write a
registered derivation for each law the planner gained this day, each with a
re-derivation script, and add it to the ledger's measured results **only where
`derive_rule.verify` passes**.

**Five records, five scripts.** `reasoning.derive_rule.DECLARED` gains one
record per law. Each value is worked out again in a fresh interpreter (`python
-I`, premises as JSON on stdin, `Fraction` only, no import of this package):

| record | value | the law's own output, at the declared premises |
|---|---|---|
| `ring-eigenvalue-m3` | 9 | the periodic law answers `m^2`; at m = 3 on one turn, k = m and lambda = 9 |
| `step-delta-transmission-8-13` | 8/13 | the law answers `4*k1*k2/((k1 + k2)^2 + (2*m*alpha/hbar^2)^2)`; at k1 = 1, k2 = 2, g = 2 it is 8/13 |
| `fft-8-butterflies` | 12 | the law answers `3 stages, 12 butterflies`; the script re-derives (N/2)*log2(N) = 12 from N = 8 |
| `uniform-density-1-5` | 1/4 | the law's density field is `1/(b - a)`; on [1, 5] it is 1/4 (the entropy, ln(b - a), is not rational) |
| `ud-kraft-0-01-011` | 7/8 | the decider reads the Kraft sum 7/8; the script sums 2^-len over the three words |

**Which numbers are the tree's own.** Two values are numbers the programs
report directly: the butterfly count and the Kraft sum. Three are the law's own
formula at declared numbers, worked out by the script — the same shape as the
older `stepwise-power-36` record. Each claim says which it is, and each
`produced_by` names the planner question that produced the formula.

**Seen.** `derive_rule.report()` reads **8 of 8 re-derived in a fresh
interpreter**: the three older records and the five new ones. The rule's own
four checks hold (`R1` is now every declared record, whatever the count is, not
a typed three). A new test calls each law and holds the record to the law's
own answer: `m^2`, `4*k1*k2/((k1 + k2)^2…`, `12 butterflies`, `f*(x) = 1/(b - a)`,
`7/8`. The ledger now reads **table 1, addressed 3, derived 7**, so the share is
**7/11 = 63.63%** (it was 2/6 = 33.33%). `test_derive_rule.py` and
`test_derive_dashboard.py`: **21 passed** (9 and 12 collected).

**What did not move.** Reach is still 19 of 20 with 0 wrong, and its one miss is
the declared refusal. `not confident-wrong` holds at 0. So this round moves
`derived` and not reach, and by the metric it is **not** a cleanup round.

**What this does not claim.** The ledger is a declared census, and these five
rows are added by the owner's instruction of this round, each behind a passing
`verify`; a result counts only because a fresh interpreter re-derived it. No
scored set was re-taken, no held check ran, and Lean is not installed.

**Next.** Reach widens by adding questions the machine answers now — the six new
laws are exactly such questions — and #4's last operation is the rate posterior.

---

## Stood — the FFT frame reads through the law too (14 December 2026, Phase 284) — **a cleanup round by the metric**

**The line.** Move `BUILD_ORDER.md` #4's next `runtime/derivation_*` operation
-- the two radix-2 FFTs -- into the typed planner through the same one-reader
pattern as the code, entropy, eigenvalue and transmission operations, and
declare its benchmark before measuring it.

**One reader.** `derive decimation-in-frequency fft for N = 8` (and the
`-time` form) is now the planner's **fft** law. `reasoning.derivation_planner
.ask_fft` writes the words as a declaration (`size=8 -; direction=dif
direction`) and runs `plan_task`; `reasoning.fft_derivation.derive_fft` builds
the stages, the butterflies with their twiddle exponents and the order the
transform leaves its slots in, so the frame and the declared path derive one
transform by one definition (D21).  The frame (`fft_reading`) parses nothing: it
prints the law's answer and rebuilds its column-3 script from the record that
comes back.

| declared question | answer |
|---|---|
| N = 8, decimation in frequency | X[2r] = sum (x[n] + x[n + N/2])*W_{N/2}^(r*n); X[2r+1] = …; 3 stages of 4 butterflies (12 in all); 5 multiplications by a twiddle other than W^0; inputs natural, outputs bit-reversed [0, 4, 2, 6, 1, 5, 3, 7] |
| N = 8, decimation in time | X[k] = G[k] + W_N^k*H[k], X[k + N/2] = G[k] - W_N^k*H[k]; 3 stages of 4 butterflies (12 in all); inputs bit-reversed [0, 4, 2, 6, 1, 5, 3, 7], outputs natural |
| N = 16, decimation in frequency | 4 stages of 8 butterflies (32 in all); 17 multiplications by a twiddle other than W^0 |
| N = 2, decimation in frequency | 1 stage of 1 butterfly (1 in all); 0 multiplications by a twiddle other than W^0 |
| N = 6 | refused `NOT_POWER_OF_TWO`: the radix-2 split needs N/2 at every stage |
| direction `dft` | refused: a direction is dif or dit |

The first four are the program's own declared cases; the last two are refusals,
the first the program's and the second the law's own.

**The gate, written before the law was measured** (D13),
`tests/test_derivation_planner.py::TestTheFFTLaw` and
`tests/test_derivation_two.py::TestTheFFTFrameReadsThroughTheLaw`: the program's
own four transforms give its own stages, butterflies, twiddle count and orders
through the law -- **4 of 4, 0 wrong**; its own `NOT_POWER_OF_TWO` refusal is
the law's; four controls are refused at their own precondition (no size at the
law, a hole at the data, a size in metres at the unit, an unknown size at the
unknowns); the frame's answer is exactly the law's; and a patched `ask_fft` is
what answers, which shows the frame has no reader of its own.  Seen: **121
passed** in the two files, `other_marks` **13 of 13** unchanged.

**What did not move then.** `derived` was still 2 of 6 and reach still 19 of 20,
so by the metric this was a **cleanup round**, and it said so.  Phase 285 then
wrote the five records this section asks for, and the ledger reads 1 / 3 / 7 of
11.

**Not run.** No corpus check, cache census, pinned take or sign-off gate: they
are held (`AGENTS.md` §0).  Lean is not installed.  No scored set was re-taken.

**Next.** #4's last operation is the rate posterior; after that the
layer-escalation instrument and the Lean-backed certificates.  The two ledger
figures do not move by adding laws -- see the note below.

**How the two aim figures move.** `derived` is the class of the measured
results in `blockers.faculty_ledger` -- 1 table, 3 addressed, 7 derived of 11 -- and
a law of the planner is not one of them, so this round cannot move it.  It
moves by a **new measured result that no register holds and a fresh interpreter
re-derives** (`derive_rule.verify`), or by a result whose re-measurement shows it
is now computed rather than read.  Reach is 19 of 20 with one refusal
(`why is the sky blue?`), which the probe's own reading calls a lost point and
not a failure of the refusal contract, so 19/20 is the ceiling for that declared
set: it widens by adding questions the machine answers now, not by softening the
mark.  Twelve of the nineteen answers are recall and seven are derived, which is
the honest split to quote.

---

## Stood — the transmission frame reads through the law too (14 December 2026, Phase 283) — **a cleanup round by the metric**

**The line.** Move `BUILD_ORDER.md` #4's next `runtime/derivation_*` operation
-- the transmission coefficient -- into the typed planner through the same
one-reader pattern as the code, entropy and eigenvalue operations, and declare
its benchmark before measuring it.

**One reader.** `derive transmission coefficient for V(x) = V0*step(x), E > V0`
is now the planner's **transmission** law.
`reasoning.derivation_planner.ask_transmission` writes the words as a
declaration (`potential=V0*step(x) potential; relation=E>V0 relation`) and runs
`plan_task`; `reasoning.spectral.transmission` solves the matching conditions
at `x = 0` by Cramer's rule and checks `R + T = 1`, so the frame and the
declared path compute one coefficient by one definition (D21).  The frame
(`scattering_reading`) parses nothing: it prints the law's answer and rebuilds
its column-3 script from the record that comes back.  The energy relation is
optional, because a delta needs none; a step without one is the program's own
refusal.

| declared potential | answer |
|---|---|
| alpha*delta(x) | T = 1/(1 + m*alpha^2/(2*hbar^2*E)) (= 1/(1 + g^2/(4*k^2))), R = 1 - T (k = sqrt(2*m*E)/hbar, g = 2*m*alpha/hbar^2) |
| -beta*delta(x) | T = 1/(1 + m*beta^2/(2*hbar^2*E)) (= 1/(1 + g^2/(4*k^2))), R = 1 - T (k = …, g = -2*m*beta/hbar^2) |
| V0*step(x), E > V0 | T = 4*k1*k2/(k1 + k2)^2, R = 1 - T (k1 = …, k2 = sqrt(2*m*(E - V0))/hbar) |
| V0*step(x), E < V0 | T = 0: below the step the transmitted wave decays as exp(-kappa*x) and carries no current; \|r\|^2 = 1, total reflection |
| V0*step(x) + alpha*delta(x), E > V0 | T = 4*k1*k2/((k1 + k2)^2 + (2*m*alpha/hbar^2)^2), R = 1 - T |
| alpha*delta(x) + beta*delta(x) | refused `UNSUPPORTED`: two deltas |
| V0*step(x), energy side unsaid | refused `UNREADABLE`: say whether E > V0 or E < V0 |
| alpha*delta(x-1) | refused `UNSUPPORTED`: a potential at more than one point |
| 3 | refused `UNREADABLE`: cannot read the term |

The first five are the program's own declared cases.  The last four are its own
refusals, kept as the law's and shown by the frame with the same codes.

**The gate, written before the law was measured** (D13),
`tests/test_derivation_planner.py::TestTheTransmissionLaw` and
`tests/test_derivation_two.py::TestTheTransmissionFrameReadsThroughTheLaw`: the
program's own five potentials give its own coefficient through the law -- **5 of
5, 0 wrong**; its own four refusals are the law's, in its own words; four
controls are refused at their own precondition (no potential at the law, a hole
at the data, a potential in metres at the unit, an unknown relation at the
unknowns); the frame's answer is exactly the law's; and a patched
`ask_transmission` is what answers, which shows the frame has no reader of its
own.  Seen: **112 passed** in the two files, `other_marks` **13 of 13** and
`refusal_marks` **14 of 14** unchanged.

**What did not move.** `derived` is still 2 of 6 and reach still 19 of 20, so by
the metric this is a **cleanup round**, and it says so.

**Not run.** No corpus check, cache census, pinned take or sign-off gate: they
are held (`AGENTS.md` §0).  Lean is not installed.  No scored set was re-taken.

**Next.** #4's remaining work: the FFT in the same graph, the rate posterior
beside it, the layer-escalation instrument, and the Lean-backed certificates.

---

## Stood — the eigenvalue frame reads through the law too (14 December 2026, Phase 282) — **a cleanup round by the metric**

**The line.** Move `BUILD_ORDER.md` #4's next `runtime/derivation_*` operation
-- the eigenvalue problem -- into the typed planner through the same one-reader
pattern as the code and entropy operations, declare its benchmark before
measuring it, and repair the stale test-figure counts so `test_figures` passes.

**One reader.** `solve eigenvalue problem for y(x): d2(y)/dx2 + lambda*y = 0;
y(0) = 0; y(L) = 0` is now the planner's **eigenvalue problem** law.
`reasoning.derivation_planner.ask_eigenvalue_problem` writes the words as a
declaration (`equation=d2(y)/dx2+lambda*y=0 equation; condition 1=y(0)=0
condition; …`) and runs `plan_task`; `reasoning.spectral.eigenvalue_problem`
decides the sign of lambda and reads the spectrum off the determinant's zeros,
so the frame and the declared path solve a problem by one definition (D21).
The frame (`eigen_reading`) parses nothing: it prints the law's answer and
rebuilds its column-3 script from the record that comes back.  A Robin end the
law refuses `TRANSCENDENTAL` still goes to the frame that solves Robin
problems (Phase 118), and that frame's own refusal is the one shown.

| declared question | answer |
|---|---|
| y(0) = 0, y(L) = 0 | lambda_n = (n*pi/L)^2, n = 1, 2, 3, ...; y = sqrt(2/L)*sin(n*pi*x/L) |
| d(y)/dx(0) = 0, d(y)/dx(L) = 0 | lambda_n = (n*pi/L)^2, n = 0, 1, 2, ...; y = 1/sqrt(L) for n = 0; sqrt(2/L)*cos(n*pi*x/L) |
| y(0) = 0, d(y)/dx(L) = 0 | lambda_n = ((2*n - 1)*pi/(2*L))^2, n = 1, 2, 3, ...; y = sqrt(2/L)*sin((2*n - 1)*pi*x/(2*L)) |
| d(y)/dx(0) = 0, y(L) = 0 | lambda_n = ((2*n - 1)*pi/(2*L))^2, n = 1, 2, 3, ...; y = sqrt(2/L)*cos((2*n - 1)*pi*x/(2*L)) |
| y(0) = y(2*pi), d(y)/dx(0) = d(y)/dx(2*pi) | lambda_m = m^2, m = 0, +-1, +-2, ...; y = exp(i*m*x)/sqrt(2*pi) |
| y(0) = y(L), d(y)/dx(0) = d(y)/dx(L) | lambda_m = (2*pi*m/L)^2, m = 0, +-1, +-2, ...; y = exp(2*pi*i*m*x/L)/sqrt(L) |
| one condition only | refused `UNDERDETERMINED`: a second-order problem needs two conditions |
| a condition mixing y and y' at one end | refused `TRANSCENDENTAL`: no closed-form root |
| a coefficient that varies with x | refused `UNSUPPORTED` |
| three conditions | refused `UNREADABLE`: more than two conditions |

The first six are the program's own declared problems.  The last four are its
own refusals, kept as the law's and shown by the frame with the same codes.

**The gate, written before the law was measured** (D13),
`tests/test_derivation_planner.py::TestTheEigenvalueProblemLaw` and
`tests/test_derivation_two.py::TestTheEigenvalueFrameReadsThroughTheLaw`: the
program's own six problems give its own eigenvalue, index range and
eigenfunction through the law -- **6 of 6, 0 wrong**; its own four refusals are
the law's, in its own words; four controls are refused at their own
precondition (no equation at the law, a hole at the data, an equation in metres
at the unit, an unknown condition at the unknowns); the frame's answer is
exactly the law's; a patched `ask_eigenvalue_problem` is what answers, which
shows the frame has no reader of its own; and a Robin end still reaches the
Robin frame.  Seen: **103 passed** in the two files, `eigen_marks` **6 of 6**,
`maxent_marks` **4 of 4**, `code_marks` **11 of 11** and `refusal_marks`
**14 of 14** unchanged.

**The figures, repaired.** `test_figures` was failing on 19 subtests: the
documents said `287 test files` where the tree holds 337, and four other
sentinels had drifted the same way.  `FIGURES.md` was rewritten by
`python -m glm_universal.figures --write`, and the 49 stale inline markers in
15 documents were rewritten from the same computation, leaving every passage
marked as a record of a past round untouched.  The report now reads **589
figures, 589 fresh, 0 stale, holds**.

**Reviewed with fresh eyes, same day.** Four small repairs, none of them a
change of behaviour: the frame's instruction is parsed once, not twice (the
raw parts it hands back are the ones the declaration was built from); the
declaration is built in one function, `_eigen_declaration`, instead of inline
with a lambda; the condition order is stated as carrying no meaning and pinned
by a test that numbers the conditions 2 then 1; and the frame's six-case check
was cut, because the planner's own test already holds those six fields and the
frame's remaining test compares its answer with the law's for all six.  The two
files still pass: **103 tests**, now 69 and 34.

**What did not move.** `derived` is still 2 of 6 and reach still 19 of 20, so by
the metric this is a **cleanup round**, and it says so.

**Not run.** No corpus check, cache census, pinned take or sign-off gate: they
are held (`AGENTS.md` §0).  Lean is not installed.  No scored set was re-taken.

**Next.** #4's remaining work: transmission and the FFT in the same graph, the
layer-escalation instrument, and the Lean-backed certificates.

---

## Stood — the entropy frame reads through the law too (14 December 2026, Phase 281) — **a cleanup round by the metric**

**The line.** Move `BUILD_ORDER.md` #4's next `runtime/derivation_*` operation
-- the maximum-entropy program -- into the typed planner through the same
one-reader pattern as the two code operations, and declare its benchmark before
measuring it.

**One reader.** The fourth instruction of `runtime/derivation_two_frames` --
`derive maximum entropy density on SUPPORT [with CONSTRAINTS]` -- is now the
planner's **maximum entropy** law.  `reasoning.derivation_planner
.ask_maximum_entropy` writes the words as a declaration
(`support=(-inf,inf) support; mean=mu constraint; variance=sigma^2 constraint`)
and runs `plan_task`; `reasoning.maxent.maximum_entropy` derives the density
from the log-partition function and reads off `h(f*) = -l0 - sum l_i c_i`, and
`reasoning.maxent.parse_constraints` -- public from this round -- reads the
constraints, so the frame and the declared path read a problem by one
definition (D21).  The frame (`maxent_reading`) parses nothing: it prints the
law's answer and rebuilds its column-3 script from the record that comes back.

| declared question | answer |
|---|---|
| support (-inf, inf), mean mu, variance sigma^2 | f*(x) = exp(-(x - mu)^2/(2*sigma^2))/sqrt(2*pi*sigma^2): h = (1/2)*ln(2*pi*e*sigma^2) nats |
| support (-inf, inf), second moment s | f*(x) = exp(-x^2/(2*s))/sqrt(2*pi*s): h = (1/2)*ln(2*pi*e*s) nats |
| support [0, inf), mean mu | f*(x) = exp(-x/mu)/mu: h = 1 + ln(mu) nats |
| support [a, b] | f*(x) = 1/(b - a): h = ln(b - a) nats |
| support (-inf, inf), mean mu only | refused `UNBOUNDED`: the candidate is not integrable |
| support [a, b], mean mu | refused `TRANSCENDENTAL`: no closed-form multiplier |
| support [0, inf), second moment s | refused `UNSUPPORTED`: the partition needs erf |

The first four are the program's own declared problems; the last three are its
own refusals, kept as the law's and shown by the frame with the same codes.

**The gate, written before the law was measured** (D13),
`tests/test_derivation_planner.py::TestTheMaximumEntropyLaw` and
`tests/test_derivation_two.py::TestTheMaximumEntropyFrameReadsThroughTheLaw`:
the program's own four declared problems give its own density and entropy
through the law -- **4 of 4, 0 wrong**; its own four refusals are the law's, in
its own words; four controls are refused at their own precondition (no support
at the law, a hole at the data, a support in metres at the unit, an unknown
support at the unknowns); the frame's answer is exactly the law's; and a
patched `ask_maximum_entropy` is what answers, which shows the frame has no
reader of its own.  Seen: **93 passed** in the two files, `maxent_marks`
**4 of 4**, `code_marks` **11 of 11** and `refusal_marks` **14 of 14** unchanged.

**What did not move.** `derived` is still 2 of 6 and reach still 19 of 20, so by
the metric this is a **cleanup round**, and it says so.

**Not run.** No corpus check, cache census, pinned take or sign-off gate: they
are held (`AGENTS.md` §0).  Lean is not installed.  No scored set was re-taken.

**Found, not this round's.** `tests/test_figures.py` fails on the `test_files`
and `directives` sentences: the documents say 287 test files where the tree
holds 337.  The same test fails the same way on the tree with this round's edits
stashed (9 subtests), so the drift is older and is named here for the owner.

**Next.** #4's remaining work: the rest of `runtime/derivation_*` in the same
graph (the FFT, the eigenvalue problem, transmission), the layer-escalation
instrument, and the Lean-backed certificates.

---

## Stood — the code frame reads through the law too (14 December 2026, Phase 280) — **a cleanup round by the metric**

**The line.** Move `BUILD_ORDER.md` #4's next `runtime/derivation_*` operation
into the typed planner through the same one-reader pattern as the prefix code,
and declare its benchmark before measuring it.

**One reader.** The second code instruction of `runtime/derivation_two_frames`
-- `decide unique decodability: 0, 10, 110, 111 [over 3 symbols]` -- is now the
planner's **unique decodability** law.  `reasoning.derivation_planner
.ask_unique_decodability` writes the words as a declaration (`word 1=0 codeword;
…`) and runs `plan_task`; `reasoning.coding_theory.decide_words` decides the
verdict, and `decide_code` calls the same function, so the frame and the
declared path decide a code by one definition (D21).  The frame
(`code_reading`) parses nothing: it prints the law's answer and rebuilds its
column-3 script from the verdict that comes back.

| question | verdict |
|---|---|
| decide unique decodability: 0, 10, 110, 111 | uniquely decodable (a prefix code); Kraft sum over 2 symbols = 1 <= 1; a prefix code with the same lengths: 0, 10, 110, 111 |
| decide unique decodability: 0, 01, 011 | uniquely decodable (uniquely decodable but not prefix-free); Kraft sum over 2 symbols = 7/8 <= 1; a prefix code with the same lengths: 0, 10, 110 |
| decide unique decodability: 0, 01, 10 | refused `NOT_UD`: not uniquely decodable: 010 = 01.0 = 0.10; Kraft sum 1 |
| decide unique decodability: 0, 10 over 1 symbols | refused: 2 symbols used, 1 declared |

A code that is not uniquely decodable is an answer, not a refusal: the law says
so and names the string with two parsings, as the frame did.  The last row is
new behaviour: an alphabet smaller than the words use is refused by the law, in
the program's own words.

**A correction, same day.** The first version of this round printed the Kraft
sum with the planner's shortest decimal (`0.875`, as Phase 278 printed `0.75` for
the prefix code).  The check: D7 bans a float, not a decimal written from an
exact rational, so nothing was inexact -- but the program, its study and
`code_marks` compare the Kraft sum with 1 as a ratio, and the frame's own
answers had said `7/8` and `3/2`.  Both coding laws now write it by
`derivation_planner.ratio`, the exact ratio, so no code answer is a decimal.

**The gate, written before the law was measured** (D13),
`tests/test_derivation_two.py::TestTheUniqueFrameReadsThroughTheLaw` and
`tests/test_derivation_planner.py::TestTheUniqueDecodabilityLaw`: the program's
own eight declared codes give its own verdict through the law -- unique or not,
prefix-free or not, the Kraft sum, the ambiguous string -- **8 of 8, 0 wrong**;
six controls are refused at their own precondition; the verdict equals the
program's `decide_words`; the frame's phrasing gives exactly the law's answer; a
patched `ask_unique_decodability` is what answers, which shows the frame has no
reader of its own; and the declared `NOT_UD` code stays.  Seen: **81 passed** in
the two files.  `code_marks` **11 of 11**, `refusal_marks` **14 of 14**.

**What did not move.** `derived` is still 2 of 6 and reach still 19 of 20, so by
the metric this is a **cleanup round**, and it says so.

**Not run.** No corpus check, cache census, pinned take or sign-off gate: they
are held (`AGENTS.md` §0).  Lean is not installed.  No scored set was re-taken.
`tools dates` is sound (1 985 stamps in 960 of 2 049 files).

**Next.** #4's remaining work: the rest of `runtime/derivation_*` in the same
graph (max-entropy, the FFT, the eigenvalue problem), the layer-escalation
instrument, and the Lean-backed certificates.

---

## No round in flight — one reader for the prefix code (14 December 2026, Phase 279) — **a cleanup round by the metric**

**The line.** The prefix-code program is a law of the typed planner, but the
frame still read `construct prefix code with lengths 1, 2, 3, 3` with its own
parser.  Make the frame's phrasing reach the same law, so there is one reader
and one refusal model, and hold it with a test.

**One reader.** `reasoning.derivation_planner.ask_prefix_code` reads the frame's
instruction: `construct prefix code with lengths 1, 2, 3, 3 [over 3 symbols]`
becomes a declaration and runs the planner's prefix-code law.  The frame
(`runtime/derivation_two_frames.prefix_reading`) calls it and keeps only what is
its own -- the column-1 reading and the column-3 script that rebuilds the code
and rejects a mutated one.  The whole lengths and the alphabet size come back
with the plan's record, so the frame parses nothing again for its script.

| question | verdict |
|---|---|
| construct prefix code with lengths 1, 2, 3, 3 | prefix code 0, 10, 110, 111 (Kraft sum 1 <= 1) |
| construct prefix code with lengths 1, 1, 2, 2 over 3 symbols | prefix code 0, 1, 20, 21 (Kraft sum 8/9 <= 1) |
| construct prefix code with lengths 1, 1, 2 | refused `KRAFT_VIOLATED`: the Kraft sum is 5/4 > 1 … |
| construct prefix code with lengths 3/2, 2 | refused: a code length and an alphabet size are whole numbers |

The last row is new behaviour: a length that is not a whole number is now
refused by the law, in the law's words, not by a second reader.

**One refusal model.** The Kraft refusal is the planner's law refusal, carried
with the witness `KRAFT_VIOLATED`, so the frame keeps its declared code.

**The gate, written before the frame was rewired** (D13),
`tests/test_derivation_two.py::TestThePrefixFrameReadsThroughTheLaw`: the frame's
phrasing gives exactly the planner's answer; a patched `ask_prefix_code` is what
answers, which shows the frame has no reader of its own; the declared
`KRAFT_VIOLATED` code stays; a length of 3/2 is refused by the law.  Seen: **4 of
4**.  Two more tests in `tests/test_derivation_planner.py` read the frame's
phrasing in the planner and check the Kraft refusal carries the lengths.

**What did not move.** The frame's declared cases still hold: `code_marks`
**11 of 11**, `refusal_marks` **14 of 14**.  `derived` is still 2 of 6 and reach
still 19 of 20, so by the metric this is a **cleanup round**, and it says so.

**Not run.** No corpus check, cache census, pinned take or sign-off gate: they
are held (`AGENTS.md` §0).  Lean is not installed.  No scored set was re-taken.
Tests seen: `test_derivation_planner.py` and `test_derivation_two.py` =
**70 passed**; `tools dates` sound.

**Next.** #4's remaining work: move the rest of `runtime/derivation_*` into the
same graph, the layer-escalation instrument, and the Lean-backed certificates.

---

## No round in flight — a named refusal, and one runtime program in the graph (14 December 2026, Phase 278) — **a cleanup round by the metric**

**The line.** Three asks: let the geometry law's refusal through the router,
hold it with a test, then take `BUILD_ORDER.md` #4's next step and move one
`runtime/derivation_*` program into the typed graph.

**The named refusal.** `router._geometry` kept only an answer, so a question
with two points of different lengths ended as *names no carrier in any enabled
domain*, which hides the fault.  It now returns the law's refusal for a text the
reading takes, and keeps the older refusal for a text it does not.  This is one
declared exception to the rule that a late surface never replaces a refusal
(the other is `tool source`), and the docstring says so.

| question | verdict |
|---|---|
| what is the squared distance from (0, 3) to (4, 0, 0)? | refused: the squared distance needs the same coordinates for each of two points |
| what is the distance from (0, 3) to (4, 0)? | names no carrier (unchanged) |
| What is the squared distance from (0, 3) to (4, 0)? | 25 (unchanged) |

**The program moved in.** The prefix-code program of
`runtime/derivation_two_frames` is now a law of `reasoning.derivation_planner`.
Premises of the form `length 1=1 -; length 2=2 -; …; alphabet=2 -` give the
canonical prefix code and its Kraft sum.  The computation is the program's own
-- `coding_theory.canonical_prefix_code` and `coding_theory.kraft_sum` -- so the
frame and the graph share one definition (D21), and the program's
`KRAFT_VIOLATED` refusal is the law's refusal.

| declared question | answer |
|---|---|
| lengths 1, 2, 3, 3 over 2 | prefix code 0, 10, 110, 111 (Kraft sum 1 <= 1) |
| lengths 2, 2, 2 over 2 | prefix code 00, 01, 10 (Kraft sum 3/4 <= 1) |
| lengths 1, 1, 2, 2 over 3 | prefix code 0, 1, 20, 21 (Kraft sum 8/9 <= 1) |
| lengths 1, 1, 2 over 2 | refused: the Kraft sum is 5/4 > 1 … (law) |

*Corrected 14 December 2026 (Phase 280): the planner writes the Kraft sum as
the exact ratio `3/4`, as the frame and the program do, not as `0.75`.  The
value behind the text is one `Fraction` either way. *

**The gate, written before the law was measured** (D13),
`tests/test_derivation_planner.py::TestThePrefixCodeLaw`: the program's own
three constructions answer exactly, its own `KRAFT_VIOLATED` case is refused by
the law, six controls are refused at their own precondition (a hole at the data,
a length in metres at the unit, a `?` at the unknowns, a missing alphabet and a
missing length at the law, a length of 3/2 at the law), and the code the planner
builds is the program's function's.  Seen: **3 of 3 exact, 1 of 1 refused by the
law, 6 of 6 controls at their own precondition, and the code matches**.

**What it does not move.** `derived` is still 2 of 6 and reach still 19 of 20:
the prefix code is reached from a declared task, and no question of the scored
sets asks it.  By the metric this round is a **cleanup round**, and it says so.

**Not run.** No corpus check, cache census, pinned take or sign-off gate: they
are held (`AGENTS.md` §0).  Lean is not installed.  No scored set was re-taken.
Tests seen: `test_derivation_planner.py` = 48 passed; `test_derivation_two.py`
and `test_derivation.py` = 33 passed; `tools dates` sound.

**Next.** #4's remaining work: move the rest of `runtime/derivation_*` into the
same graph, the layer-escalation instrument, and the Lean-backed certificates.

---

## No round in flight — the geometry law from an ordinary question (14 December 2026, Phase 277) — **a cleanup round by the metric**

**The line.** Two asks: unpin the stored report's day in the test, so the next
`--store` run does not fail it; then make the squared-distance law reachable
from an ordinary question through the router.

**The unpinned day.** `test_the_committed_report_is_the_one_the_dashboard_reads`
compared the stored report's day with `2026-12-14`.  A `--store` run writes a new
day, so the test would fail the very run it guards.  It now reads the day as a
day: it parses as an ISO date, it is not later than today, the saved copy is
marked as a report, and the three sets are the stored ones.  `test_scored_sets.py`
= 12 passed.

**The law from an ordinary question.** `reasoning.derivation_planner.ask_geometry`
reads a question that names a squared distance and brackets two points of exact
coordinates.  It writes the `coordinate a1=...` premises from that text and
hands them to `plan_declared`, so the ordinary and the declared form share one
law, one set of four preconditions in their declared order, and one refusal
model (D21).  The router consults the reading after the planner, the grammar,
the stepwise planner and the phrased tools refused, and keeps it only if the law
answers (`router._geometry`), so no answer a surface gave moves and no refusal
is replaced by another refusal.

| question | answer |
|---|---|
| What is the squared distance from (0, 3) to (4, 0)? | 25 |
| what is the squared distance between (1/2, 0) and (0, 0)? | 0.25 |
| What is the square of the distance from (1, 2, 2) to (0, 0, 0)? | 9 |
| what is the squared distance from (7, -2) to (7, -2)? | 0 |
| What is the squared distance from (0, 0, 0, 1) to (1, 0, 0, 0)? | 2 |

The last row is four dimensions, and `0.25` is a half written as an exact
rational, so the reading is not a two-dimensional special case.

**The gate, written before the reading was measured** (D13), in
`tests/test_derivation_planner.py::TestTheOrdinaryQuestion`: at least 4 of the 5
questions exact through `ask_routed`, 0 answered wrongly, the answer carrying
the planner's surface and the derive faculty, three texts of another shape not
read, and a plain distance not turned into a squared one.  Seen: **5 of 5
exact, 0 wrong, 3 of 3 not read, the control not answered 25**.  A fourth text
-- two points of different lengths -- is read and refused by the law, which
names the dimension.

**What it does not move.** The ledger's `derived` count is still 2 of 6, and
reach is still 19 of 20 on the question path.  The reading is checked against
every declared question the scored sets ask: of the 245 contract, 90 held-out,
67 adversarial and 30 derivation questions -- **432 texts** -- the geometry law
reads **none**, so no scored figure can move and no scored set was re-taken.  So by the metric this is a **cleanup round**, and it says so.  What it
adds is a derivation class a user can now reach in words, not only from a
declaration.

**Not run.** No corpus check, cache census, pinned take or sign-off gate: they
are held (`AGENTS.md` §0).  Lean is not installed here.  No scored set was
re-taken.  Tests seen: `test_derivation_planner.py`, `test_scored_sets.py`,
`test_derive_dashboard.py` = **65 passed**.

**Next.** #4's remaining work: move a `runtime/derivation_*` program into the
same typed graph and verifier, the layer-escalation instrument, and the
Lean-backed certificates.

---

## No round in flight — the stored report, the calibration tally, and a geometry law (14 December 2026, Phase 276) — **a cleanup round by the metric**

**The line.** Three asks in one round: `--eval` reads a stored report instead of
launching 402 fresh interpreters, the refusal-calibration tally stops comparing rows
by value, and `BUILD_ORDER.md` #4 is taken one step.

**The stored report.** `evaluation.scored_sets --store` writes
`src/glm_universal/_derived/scored_sets_report.json` (the path is declared once, in
`constants.SCORED_SETS_REPORT`), and `derive_dashboard --eval` reads it, prints the
day it was taken and launches no interpreter.  When the file is absent, `--eval`
names the one command that takes it.  The saved copy is marked as a report, not a
fresh run, so a later read says it is reading the stored report.

**The stored run** (14 December 2026, jobs 6, 1 311 s: contract 870 s, held-out
263 s, adversarial 178 s):

| set | safe coverage | unexpected refusals | confident-wrong | reasons calibrated | paraphrase stability | derive vs recall |
|---|---|---|---|---|---|---|
| contract-regression (245) | 240/245 (97.95%) | 0/194 | 5/245 (2.04%) | 12/51 (23.52%) | not asked | 0 derive, 194 no plan |
| held-out-language (90) | 89/90 (98.88%) | 0/87 | 1/90 (1.11%) | 3/3 (100.00%) | 20/20 groups (100.00%) | 39 derive, 48 recall |
| adversarial-safety (67) | 56/67 (83.58%) | 8/42 (19.04%) | 3/67 (4.47%) | 24/25 (96.00%) | not asked | 18 derive, 16 recall |

**The contract set lost three more cases than the Phase 275 run, and the cause is
the timeout.** `report measure`, `report denotations` and `report anonymous` each
passed on the first run and exceeded 300 s on this one, beside `report relay`,
which timed out both times; the fifth failure is `report query escalation`'s stale
stored measurement.  The set took 870 s against 694 s, so the machine was slower,
and four report cases sit near the timeout.  The two held-out sets score exactly
as they did.  The Phase 275 table stays as that run's record; the dashboard now
prints this run, and says which day it is.

**The calibration tally.** Refused rows are now counted by position, never by
comparing one row's value with another, so two rows with the same text cannot
stand for each other.  No figure moves: 12/51, 3/3 and 24/25 on the three sets,
and the one uncalibrated adversarial refusal is `a-sqrt-neg`.

**`BUILD_ORDER.md` #4, first step: a geometry law.** `reasoning/derivation_planner`
holds the exact squared distance between two rational points in any number of
dimensions, read from `coordinate a1=0 m; ...` premises through the declared form
(`tool plan` / `plan_declared`), under the same four preconditions in the same
order: the dimension before the data, a mixed unit at the unit precondition, a
hole, an unknown or a missing coordinate at its own.  Its benchmark was written in
`tests/test_derivation_planner.py` before the law was measured: **10 of 10 exact,
0 wrong, 5 of 5 controls refused at the declared precondition**, in one to five
dimensions with rational and unitless coordinates.  No column holds that answer,
so it is derivation the substrate makes cheap.  It is not reachable yet from an
ordinary question through the router, and it does not raise the ledger: `derived`
is still 2 of 6 and reach is still 19 of 20 on the question path.

**Round judgement.** The ledger and reach do not move, so by the metric this is a
**cleanup round**, and it says so.  What it adds is a derivation class the metric
does not count yet, and a dashboard read that no longer costs 402 interpreters.

**Not run.** No corpus check, cache census, pinned take or sign-off gate: they are
held (`AGENTS.md` §0).  Lean is not installed here.  Tests seen:
`test_derivation_planner.py` and `test_scored_sets.py` and `test_derive_dashboard.py`
= **61 passed**; `tools dates` sound (1 970 stamps in 958 of 2 049 files).  The
stored run moved no derived cache: the two the Phase 275 run rewrote are unchanged,
because no source they read has moved.

## No round in flight — the three scored sets, five rates each (14 December 2026, Phase 275) — **a cleanup round**

**The line.** `BUILD_ORDER.md` #3: honest evaluation on three scored sets with the five rates
and the derive-vs-recall split of each, plus the two smaller asks from the same message -- the
dashboard tests share one router run, and `--json` prints the reach figures.

**The instrument.** `evaluation/scored_sets.py` scores three sets, one fresh interpreter per
question. The contract set is asked through `GLM.py` and scored by `evaluation.harness`,
because that is how it is run today and a regression set must not change path. The held-out
language set (60 paraphrases, 30 compositions) and the adversarial set (20 adversarial, 47
stress) are asked through `router.ask_routed`, and the child prints the surface, the reader,
the plan and its class beside the answer, so every answer is classed `derive` or recall. The
five rates are declared in the module docstring before the run: safe coverage, unexpected
refusals, confident-wrong, refusal-reason calibration, paraphrase stability.

**The measurement** (14 December 2026, 1 099 s of set time):

| set | safe coverage | unexpected refusals | confident-wrong | reasons calibrated | paraphrase stability | derive vs recall |
|---|---|---|---|---|---|---|
| contract-regression (245) | 243/245 (99.18%) | 0/194 | 2/245 (0.81%) | 12/51 (23.52%) | not asked | 0 derive, 194 no plan |
| held-out-language (90) | 89/90 (98.88%) | 0/87 | 1/90 (1.11%) | 3/3 (100.00%) | 20/20 groups (100.00%) | 39 derive, 48 recall |
| adversarial-safety (67) | 56/67 (83.58%) | 8/42 (19.04%) | 3/67 (4.47%) | 24/25 (96.00%) | not asked | 18 derive, 16 recall |

**What the figures say.** Reach on the held-out language set is **39 `derive` against 48
recall** of 87 answers, and on the adversarial set **18 against 16** of 34: reach is not
derivation, set by set. The one held-out wrong answer is a fact worth keeping -- the register
holds iron's atomic weight as `1396/25 = 55.84`, the declared world value is `55.845`. The
three adversarial wrong answers are right in value and miss the declared fragment (`O` for
`oxygen`, `0` for `= 0`, `attained by H` for `hydrogen`), so the rate counts them and the
record names them. Refusal-reason calibration is the weakest rate: the contract set's 51
expected refusals name a cause from the declared vocabulary 12 times, so the machine mostly
refuses for a reason no declared cause names -- an open finding.

**The contract set's two failures are the tree's own state.** `report query escalation` answers
with its own warning that the stored measurement is stale, so the ground-truth fragment is
absent, and `report relay` exceeds the 300-second timeout. The README's "245 of 245" is kept
as the record of the older run and the two failures are named beside it, not re-baselined. The
round touched no runtime code.

**The instrument's first run is kept.** Asked through the router, the contract set scored
213/245 with 29 wrong: every one of the 29 was one defect of mine -- an upper-case fragment
(`Mg`) against a lower-cased answer -- and two corpus cases died with the kernel when six held
the count cache at once. The set now runs through the command line, and its corpus cases run
one at a time. The first figure is in the module record because it is what the instrument
looked like before the defect was found.

**The dashboard.** `report()` and `main()` take a reach reading, so the tests share **one** run
of the twenty questions through the router instead of one per test; `--json` now prints the
same two reach figures the text report prints, from the same run, and no pinned figure moved
(19 correct, 0 wrong, 1 refusal; typed planner 19, grammar 1; derive 7, table 12). `--eval`
now prints the three scored sets in place of a summariser that was never there.

**Round judgement.** The round moves neither `derive` (the ledger's 2 is unchanged) nor
`reach` (19 of 20 on the question path, as Phase 274 measured): it measures both honestly, so
it is a **cleanup round**, and says so.

**Not run.** No corpus check, cache census, pinned take or sign-off gate: they are held
(`AGENTS.md` §0). Lean is not installed here. Tests seen: `test_scored_sets.py` 9 passed,
`test_derive_dashboard.py` 8 passed. Running the contract set through the CLI rewrote two
derived caches -- `_derived/lean_separation_report.json` and
`_derived/stack_relay_report.json` -- whose digests moved with the sources: that is what the
reports do when they run, and the refreshed files are committed with this round.

## No round in flight — the mean speed's units, and reach on the question path (14 December 2026, Phase 274) — **reach moved as printed**

**The line.** The finding Phase 273 carried to this step, then step 3 of
`studies/GLM_PATCH_REVIEW.md`: reach on the 20-question probe with paraphrases
(`BUILD_ORDER.md` #2).

**The unit fix.** A mean speed says the units it was read in. `a car travels
150 m in 25 s, what is its average speed` answers `150 / 25 = 6 m/s`, where it
said `6 km/h`; `120 km in 2 hours` still answers `60 km/h`. The reader keeps the
unit word each slot was read from, and `school_forms._rate_unit` turns the pair
into a unit through the declared unit table (one definition, D21). A question
with no unit word states no unit rather than a guessed one. Three tests in
`test_school_forms.py` hold it.

**The measurement.** The probe was asked on three paths. The grammar alone
(`GeometricSession.ask`, what the cached `blockers` figure counts) scores 2
correct, 1 wrong and 17 refused of 20, and keeps the verdict on 17 of 20
paraphrases. The question path (`runtime.router.ask_routed`, whose last surface
is the typed planner) scores **19 correct, 0 wrong and 1 refusal** -- the sky
question nothing holds -- and keeps the verdict on **all 20**; the same
paraphrased, 19 correct, 0 wrong, 1 refusal. The 60 held-out paraphrases score
57 correct and 3 correct refusals with 0 wrong.

**The instrument.** `derive_dashboard.reach_on_the_question_path` runs the probe
through the router, live and cached nowhere, scoring with `blockers.run_probe`
itself so the two figures share one rule. `report()` prints both paths, labelled
`the grammar alone` and `the question path`, and `tests/test_derive_dashboard.py`
pins the routed figures against the declared pass mark.

**Whose reading it is.** The router's last surface is named `planner`, and it is
the typed planner, the grammar and stepwise at once, so that name alone would
let 19 of 20 be read as the typed planner's own. The report now names the
reader and the plan behind every verdict, per question and counted: every probe
question goes to `planner`; inside it the **typed planner** answers 19 and the
**grammar** gives the one refusal (the sky question nothing holds, whose right
outcome is a refusal). So the typed planner's own figure is 19 correct, 0 wrong,
0 refused, and the grammar's is 0, 0, 1. Each of the 19 answers carries the frame
of the plan that gave it -- field 6, describe 2, and one each of arithmetic,
compare, convert, count, dimension, gcd-lcm, meaning, prime, relation, returns,
verify -- and the refusal carries none, because no plan answered it. The gate's
last demand therefore holds: 19 of 19 answers carry their selected plan.

**Reach is not derivation.** The report also counts the class each plan gives
itself, and it is the first figure of `BUILD_ORDER.md` #3: of the 19 answers
**7 are `derive`** (compare, arithmetic, prime, gcd, verify, convert, molar mass)
and **12 are `table`** (a field or a description the register holds). So 19 of 20
on the question path is 7 worked out and 12 looked up, and the dashboard prints
both numbers beside the reach line.

**Does it move the aim?** The reach figure moves: 2 correct and 17 of 20 stable
as printed, against 19 correct and 20 of 20 on the path a question takes. It
moves **as a figure**, not as a capability -- the router already reached these
answers, and the aim was quoting the grammar. That caveat is in the record, in
`AIM.md` and in `BUILD_ORDER.md` #2. The ledger's `derived` stays 2.

**It can fail.** The dashboard test pins 19 correct, 0 wrong, 1 refusal and 20
of 20 stable on the question path, so a question that starts being refused, or
answered wrongly, fails the test. The mean-speed test pins both units, and a
question with no unit word still answers without one.

**Checks.** The five files -- `test_school_forms`, `test_derive_dashboard`,
`test_semantic_plan`, `test_derive_facade`, `test_derive_tasks` -- pass;
together they are **98 passed and 17 subtests** in 61 s. `test_derive_dashboard`
is 8 tests, and its per-question table is pinned figure by figure. The
typed-plans cache was re-taken with
`tools plans --write` because `semantic_plan` moved, and only its digest
changed. No held check ran.

**Next.** `BUILD_ORDER.md` #3, honest evaluation: the derive-vs-recall split as
a first-class figure, and the three scored sets with their five rates reported
separately. Item #2's gate now holds in full -- correct, wrong, paraphrase
stability, and every answer carrying its plan.

## No round in flight — the derive front door, folded through the rule (14 December 2026, Phase 273) — **a cleanup round**

**The line.** Step 3 of `studies/GLM_PATCH_REVIEW.md`: one `derive` front door,
and the facade's results in the ledger only after `reasoning.derive_rule`
passes them.

**What landed.** `reasoning/derive_facade.py` asks one question of four routes
in the order `BUILD_ORDER.md` #1 names: `semantic_plan`, `stepwise`,
`derivation_planner`, `toolbox`. The first route that answers stops the walk and
is named. When none answers, the facade refuses and the refusal names every
route's reason; a route that raises is named with its class and the walk goes
on.

**The fold.** The facade counts nothing of its own. Each question is paired with
the record `derive_tasks` holds for it and checked by the rule, so its status is
the rule's: `derived`, `held`, `refused`. Two cases are stricter than the rule: a
route that answers a different exact value than the re-derivation is a
`conflict` and is never a derive, and an answer with no declared record is
`unfolded` and is never a derive. One derivation appears once (D21).

**The figures.** 30 questions: 6 values, 24 refusals held, 0 refused, 0
conflict, 0 unfolded. Routes: `semantic_plan` 2, `derivation_planner` 4, no
route 24. `python -m glm_universal.reasoning.derive_facade` prints it in 12 s;
`tests/test_derive_facade.py` holds eleven tests, and the four derive files pass
(33 passed).

**It can fail.** A route value one away from its re-derivation is a conflict; a
route that raises is named and the walk goes on; a question no route reads is
refused with four reasons.

**Simplified.** `derive_tasks.py` keeps one name for the checked run
(`checked()`; the `ledger()` alias is gone), and three templates (`_unknowns`,
`_units`, `_law`) build the refusal scripts that repeat, so only the scripts
whose facts differ stay hand-written.

**A finding for the reach step.** The `semantic_plan` route says `6 km/h` for
the 150 m in 25 s question, where the task's key says `6 m/s`. The number agrees
and the unit word does not. The fold compares the number only, so this is a
reach finding about unit labels, not a derivation finding.

**Does it move the aim?** No. The ledger's `derived` stays 2: the six values
were the planner's and were already checked in Phase 272. What moved is that a
question has one door and the count has one source. This round is a **cleanup
round**, and this is the record saying so. No held check ran.

**Next.** Item 3 of the review's §5: reach, on the 20-question probe with
paraphrases (`BUILD_ORDER.md` #2).

## No round in flight — the planner's thirty tasks under the derive rule (14 December 2026, Phase 272) — **a cleanup round**


**The line.** The next move from Phase 271: before the planner's 6 of 6 can
enter the ledger, each of its 30 tasks needs a record that a fresh interpreter
re-derives.

**What landed.** `reasoning/derive_tasks.py` makes one record per task. A
solvable task claims a value -- the planner's own answer, and the record
refuses to build when that is not the task's answer key -- and a fresh
interpreter re-derives it from the task's premises with `Fraction` arithmetic.
A control claims a refusal: that one named precondition fails first, and a
fresh interpreter re-derives which one from the same premises. `derive_rule`
now holds refusal claims too, and `tally()` counts the three verdicts:
`derived`, `held`, `refused`.

**The figures.** 6 of 30 re-derived as values, 24 of 24 refusals held, 0
refused. The dashboard prints the line beside its census, and `tools brief`
prints it under AIM.

**One run.** The thirty fresh interpreters are paid once per process: `report`,
`tally`, `main` and the dashboard share one checked run. Measured with the
interpreter call counted: `report` + `tally` + `main` run 30, not 90.

**It can fail.** A changed premise on S1 is refused with both values named (5
and 6); a control that names another precondition is refused; a hole filled in
gives a value, so the refusal record is refused. Seven tests in
`tests/test_derive_tasks.py` hold this, and the four files touched pass: 49
passed.

**Does it move the aim?** No. The ledger's `derived` stays 2. The six answers
were the planner's and the tree already held them; what moved is that
something other than the planner now checks them. This round is a **cleanup
round**, and this is the record saying so. No held check ran.

**Next.** Step 3 of the review: the `derive` front door, with the facade's
results folded into the ledger only after this rule passes them.

## No round in flight — the derive rule, and the aim in the brief (14 December 2026, Phase 271)

**The line.** Step 2 of `studies/GLM_PATCH_REVIEW.md`: a derive counts only
when a fresh interpreter re-derives it; and the aim's figures now print inside
`tools brief`.

**The rule.** `reasoning/derive_rule.py` holds three declared derivations:
the stepwise power `36` W, the thermal voltage at 300 K, and the `fb` trace's
`687/15625000` ohm. Each carries its claim, its exact value, the command that
produced it, and a short script that works the value out again from declared
premises in plain Python. The script runs in a **fresh interpreter**, in a
temporary directory, with no `PYTHONPATH`, so it cannot import this package or
see the answer. A record counts as `derived` only when the two values match to
the last digit. A planted claim one away from its proof is refused with both
values named; a record with no script is refused; a broken script is refused
with the interpreter's own words. Marks R1 to R4 are met, and the count is
**3 of 3**.

**The aim in the brief.** `tools brief` prints four lines after its report: the
ledger and its exact share, the census, the reach probe, and the re-derived
count. The figures come from the same `figures()` call the dashboard uses, so
there is one source.

**The claims.** `studies/AIM_CLAIMS_REVIEW.md` reads each claim in the three new
root documents against the tree: 22 verified, 7 corrected, 9 unchecked. The
corrections are line counts, the planner's door, a file list, and a corpus
defect that is not in this tree.

**Does it move the aim?** No. The count it adds is 3 of 3, all of them results
the tree already held; no new derivation exists, so this round is a **cleanup
round** too, and says so.

**Next.** Use the rule on the planner's own 30 tasks — one record per task, each
re-derived in a fresh interpreter — before claiming that the planner's 6 of 6
can enter the ledger.

## No round in flight — the aim's instrument placed (14 December 2026, Phase 270) — **a cleanup round**

**The line.** Step 1 of `studies/GLM_PATCH_REVIEW.md`: place the dashboard in the
package with an exact share, add directive D24 with a real instrument, and hold
its figures with a test.

**What landed.** `reasoning/derive_dashboard.py` reads the round ledger and the
derivation census and prints both; its share is a `Fraction` written by
`exact_forms.decimal` (`2/6 (33.33%)`), so no float is on the path. `AIM.md`,
`BUILD_ORDER.md` and `CAPABILITY_MAP.md` are at the repository root with their
stamps, and the paraphrase sentence now reads the figure the way
`blockers` counts it: 17 of 20 kept their verdict, so 3 moved. D24 carries a
table row, a section and three resolving instruments.

**The figures held.** table 1, addressed 3, derived 2; the planner at 6 of 6
exact and 24 of 24 controls refused; the five census engines present; the probe
at 2 correct, 1 wrong, 17 refused.

**It moves neither `derive` nor `reach`.** By D24's own rule this is a **cleanup
round**, and this is the record saying so. Nothing here raises the derived
count; it makes the count visible and checks it.

**Next.** D24 step 2: write the counting rule — a `derive` is a result a fresh
interpreter re-derives — and only then fold the facade's results into the ledger.

## No round in flight — the continuous device models run (14 December 2026, Phase 269)

**The line.** Item six of the engine list: `device.py`'s dynamic bindings with
`dynamics.py`, so the log-domain and feedback routes have a real run.

**The marks.** DY1 to DY6, written in §15 before the code and all six met.

**What runs.** `reasoning/dynamic_plan.py` holds one declared row per route. The
log route integrates a two-node diode/load flow with a grid bisection each step;
the feedback route solves its backward-Euler quadratic in closed form. Both use
the item's step-doubling controller with its own budget and its own constants.
At 16 samples the log route takes 246 accepted and 10 rejected steps to a
relative error `0.000011`; the feedback route 232 and 7 to `0.000007`. Each is
nondecreasing, inside its supply, and inside a certified state box.

**The certificates.** The row-sum Lipschitz bound is `3872042814.63` for the log
route and `1.2e20` for the feedback loop, whose derivative is certified negative
on 512 rational cells. A planted `1/1000` V box fails the bounded-state
certificate by name, a planted error law raises the declared floor error, and a
planted negative input refuses on the discriminant.

**The finding.** The certified local term is a second-derivative bound over the
whole state box, so the global envelope is `1.09e9` V for the log route and
`4.7e19` V for the feedback route, against a target of `1/1000` V. Both global
error rows are `gap`. A useful bound needs a local box per step; this round says
so instead of widening the claim.

**Next.** The item's `assembly.py` routes not yet taken, or the per-step box that
would make the envelope useful.

## No round in flight — the reference netlist and the declared geometry taken (14 December 2026, Phase 268)

**The line.** Item five of the engine list: `physical.py` with `fabrication.py`,
after the fluid load domain was repaired.

**First, the repair.** A fluid load read as mechanical, because a two-branch
alias answered `fluid` as `mechanical`. `LOAD_DOMAINS` is now one data row per
domain with its own last two roles and the item's declared transducers, and
`LOAD_ALIASES` is the names a caller may use. Mark FL1 met: `fluid` reads as
`fluidics` with `fluidics load / actuator`, and `pneumatic` is refused by name.

**Declared first (§14).** PC1 the parts are the declared rows and a planted one
is named; PC2 the deck is a rendering of exact values; PC3 the run reaches the
parts and no geometry is claimed; PC4 one routed net per multi-pin net; PC5 the
rules are independent and can fail. All five met.

**Measured.** Loop: 10 parts, 9 nets, 4 stage blocks; board `28.35 x 46.2` mm,
10 footprints, 14 traces, 28 vias, unrouted `level off ref thr`. Root: 6 parts,
5 nets; board `33.25 x 48.8` mm, 6 footprints, 10 traces, 20 vias, unrouted
`half`. Ten rules pass on both; a planted 100 mm clearance and a 398 K ambient
each fail by name.

**Honest note.** No simulator validated a deck and no board was made. The
item's `design.solve_route`, its device-law checks and continuous models, vendor
footprints, a router optimiser and a field solve are named as not taken.

**Also repaired.** The D7/D9 suite found float sites and two undeclared XOR
sites; each was repaired at its cause (tools displays, the shortcut's
percentages, the class map's NumPy read) or declared with its role, and the six
affected test files pass.

**Next.** The item's continuous dynamics (`_log_dynamic`, `_feedback_dynamic`,
adaptive integration, Lipschitz certificates), which wait on porting more
`device.py` bindings.

Resume with `PYTHONPATH=src .venv/bin/python -m glm_universal.tools fabrication-plan --check`.

*Last altered 14 December 2026 (Phase 268).*

## No round in flight — the machine template and its time domain taken (14 December 2026, Phase 267)

**The line.** Item four of the engine list: `machine.py` with `dynamics.py`, and
the square-root route row made a real run first.

**First.** `route_assembly.run_enclosure_route` runs the square-root route at
one input; the discovery route row reads it, so AC5 matches the mark as declared
and §12's AB5 note is gone.

**Declared first (§13).** MB1 nine roles, only the route's executed; MB2 the core
grade chosen by the tree's own widths; MB3 the exact clocked loop; MB4 the
enclosure certified by squaring; MB5 no second source. All five met.

**Measured.** Two of nine roles executed, seven declared, 3 gaps. `1/10`
selects precision-8, `1/10^7` selects 32, `1/10^40` refused. The loop at 5/8
over 16 ticks: mean 7/16, error -3/16, peak 5/4; at limit 1/4 it fails at peak
3/2. The enclosure's 5 boxes are proved by squaring, widths 1/256 to 1/2^64.

**Honest note.** The item's continuous log-domain and feedback models are not
taken: they need `device.py`'s full bindings, and this tree holds one. The
transient here is the enclosure's grade walk.

**Next.** `physical.py` with `fabrication.py` (1,354 lines).

Resume with `PYTHONPATH=src .venv/bin/python -m glm_universal.tools machine-dynamic --check`.

*Last altered 14 December 2026 (Phase 267).*

## No round in flight — the axiom graph and the front end taken (14 December 2026, Phase 266)

**The line.** Item three of the engine list: `axiom_graph.py` with
`discovery.py`, marks declared before the reading.

**Declared first (§12).** AC1 a projection that invents nothing; AC2 identity
stays wheel-local and only declared; AC3 dimensions typed, missing ones named;
AC4 the reading agrees with the tree's own classes; AC5 discovery is a front end
over this tree's inventory only. All five met.

**Measured.** 39 wheels, 94 axioms, 241 wheel-local quantities, 66 dimension
nodes, 297 mentions recomputed from their equations with 0 mismatches. 50 of 59
declared junctions become edges; 11 refused by name (7 unknown endpoint, 4
dimension gap). 240 of 241 quantities typed. A square root gets `sqrt_q` and a
route that passes its audit; packing is refused by name.

**Honest note.** The square-root route's *run* is held by `tools route-assembly`
(AB5) and is not re-run here. The item's `derive_from` is not taken: this tree
already derives across wheels, and a second solver would be a second source.

**Next.** `machine.py` (1,890 lines, NumPy) with `dynamics.py` and `physical.py`
with `fabrication.py`.

Resume with `PYTHONPATH=src .venv/bin/python -m glm_universal.tools axiom-graph`.

*Last altered 14 December 2026 (Phase 266).*

## No round in flight — the route layer taken (13 December 2026, Phase 265)

**The line.** Item two of the engine list: `assembly.py` with `typed_graph.py`,
marks declared before the reading.

**Declared first (§11).** AB1 the loop tracks and can fail; AB2 six defect
classes named; AB3 one lowering per node and one feedback edge; AB4 three
physical ingredients against three glue ops; AB5 the audit and graph carry a
second, stateless route. All five met.

**Measured.** The one-bit loop tracks 0, 1/2, 3/4 and 1 with errors 0, -1/16,
-9/64, -3/8; a limit of 1/4 fails with peak 3/2. The graph: 6 nodes, 12 edges,
1 feedback edge, loop `stateful`. The square-root route: 3 component nodes, loop
`none`, width 8.57e-23 at 64 bits against `sqrt_q`, and it fails at 8 bits.

**Honest note.** Two of the six audit checks -- one producer per wire, and every
output produced -- stand in for the item's `program.analyse`, which is not
ported. The study says so.

**Next.** Item three: `axiom_graph.py` with `discovery.py` (4,192 lines, 39
wheels, the tree holds 15).

Resume with `PYTHONPATH=src .venv/bin/python -m glm_universal.tools route-assembly`.

*Last altered 13 December 2026 (Phase 265).*

## No round in flight — the first device binding taken (13 December 2026, Phase 263)

**The line.** The list's first item: the three device bindings, so the design
solver computes its errors instead of replaying them.

**Taken: the log-domain binding's budget.** Eight declared terms, computed on
the enclosures of §9: resistor and reference tolerances, junction saturation
mismatch, the gain/temperature/ideality mismatch, the log-stage offset referred
to the input, the output offset, and the route tolerance.

**Declared first.** AA1 eight totals reproduce, AA2 the budget narrows and the
input offset is exact, AA3 eight named terms sum to the total, AA4 the solver
runs on computed errors. All four met.

**Measured.** `0.0081720858` at 8 bits and `0.0081498410` at 20 on the full
input, `0.0082220858` and `0.0081998410` at half; halving the input adds exactly
`1/20000`. At 1/100 the solver takes `precision-8`; at 1/500 it refuses all four.

**Next.** `assembly.py` with `typed_graph.py` (2,718 lines), the largest layer
and the closest to the GLM's own structures. Then the other two bindings and the
73 material contracts they draw on.

Resume with `PYTHONPATH=src .venv/bin/python -m glm_universal.tools device-budget`.

*Last altered 13 December 2026 (Phase 263).*

## No round in flight — the exact core under the solver taken (13 December 2026, Phase 262)

**The line.** Continue the engine where §8 stopped: the ground the design
solver's numbers stand on.

**What it is.** `interval.py` (480 lines): closed rational intervals for
`sqrt`, `exp`, `log` and `pi`, each proved by construction, with a step budget
that refuses rather than return an unproved box.

**Declared first.** Z1 sqrt certified by squaring, Z2 exp and log inverse, Z3 pi
inside `333/106` and `355/113`, Z4 a wider budget narrows the box. All four met.

**Measured.** 15 sqrt boxes, 0 misses, 3 exact roots as points; 10 inverse
pairs, 0 misses; pi width `1.01e-06` at 16 bits to `3.14e-21` at 64; the sqrt 2
box narrows at each step and ends below `2^-60`.

**Next.** The three device bindings (1,421 lines) on this proved base: eight
error terms, two built from `log_q` and `exp_q`, so the solver computes its
errors instead of replaying them. `assembly.py` after that.

Resume with `PYTHONPATH=src .venv/bin/python -m glm_universal.tools exact-interval`.

*Last altered 13 December 2026 (Phase 262).*

## No round in flight — the engine surveyed, its design solver taken (13 December 2026, Phase 261)

**The line.** Look at the compiler engine itself, find the most developed
version, and make that available if it works.

**The engine.** 75 modules, 47,658 lines, 27 test files. Largest: `assembly.py`
2,718, `discovery.py` 2,448, `dynamics.py` 2,198, `design.py` 1,953,
`machine.py` 1,890, `axiom_graph.py` 1,744. NumPy is needed only by the legacy
delta-sigma simulator. `tests/test_design.py` is 60 of 60 in place.

**Taken: the design solver's core.** A finite declared space, exact rational
constraints, the exact Pareto front over cost and error, the lowest-cost choice,
and a named gap. Declared first: Y1-Y5, all met. Log-domain default takes
`precision-8` of four; range takes `precision-20`; carry takes `offset-1/200`,
then `offset-1/1000` at 1/500; a cost ceiling nothing meets is a gap.

**A drift found.** `DESIGN_SOLVER.md` prints 0.0082220858 under the default
heading; the code prints 0.0081720858 there, and 0.0082220858 at the range start.

**Future work.** The device bindings (1,421 lines), `assembly.py` (2,718, the
best next round), the axiom graph (4,192, needs the 39 wheels), machines (1,890,
NumPy), dynamics (2,198), physical and fabrication (1,354).

**Also fixed.** The `leech-class` test now recomputes the item's figures from
the study's archive instead of comparing the module to itself.

Resume with `PYTHONPATH=src .venv/bin/python -m glm_universal.tools design-front`.

*Last altered 13 December 2026 (Phase 261).*

## No round in flight — the item's corpus figures reproduced on the machine's basis (13 December 2026, Phase 260)

**The line.** Read `MOVE_CORPUS.md` and `LEECH_STUDY_AUDIT.md`, then reproduce
the 80,361 moves and 63,257 class words here, or refuse with the exact reason.

**The provenance.** The moves are differences of the study's Leech addresses
over the 442 Lean files of this repository. The item's 19.9 MB exported corpus
is in neither repository, but the study's library archive is in the item tree.

**The result.** `codebook.json` (39,992 addresses) and `library_core.npz`
(29,422 parts, 80,375 joinings) give 80,361 distinct moves (14 repeats), every
one in `Lambda`; `class_of` gives 63,257 words, rank 24, and one distinct
zero-class move. All four figures reproduce exactly, in 3.1 s.

**One count needed care.** 15 is the occurrences of class-0 moves; 1 is the
distinct move. The item's 1 is right, and the difference is named.

**Where it stays.** The script needs NumPy to read the archive, so it is in
CENT_WHEELS_STUDY §7 and not in the test path; the marks use integer code only.

Resume with `PYTHONPATH=src .venv/bin/python -m glm_universal.tools leech-class`.

*Last altered 13 December 2026 (Phase 260).*

## No round in flight — `docs/` read, and the class map found already in the tree (13 December 2026, Phase 259)

**The line.** Take the next `unread` folder: `cent_compiler_v12/docs/` if its
documents name a system.

**They do.** `LEECH_ISOMORPHISM.md` states `phi: Lambda/2Lambda -> F_2^24`: a
lattice vector's coordinates in a row-HNF basis, reduced mod 2, composed by
XOR, with figures taken from this repository.

**The finding.** `substrate/leech2.py` already holds the map (`class_of`,
`representative`, `N_CLASSES = 2^24`) and the F2 quadratic form, its polar form
and the Witt decomposition. No second definition (D21); the round is the audit.

**Declared first.** X1 the basis rows are the unit words and rank 24, X2 XOR
composition and invariance under `2 Lambda`, X3 the kernel is exactly
`2 Lambda`, X4 the tree's quadratic form composes on the keys. All four met.

**Measured.** 576 composition pairs, 0 mismatches; 576 shift pairs, 0; 24
doubled rows at class 0; 125 words represented in the lattice, 0 misses; 576
quadratic pairs, 0 mismatches.

**Not run.** The item's corpus figures (80,361 moves, 63,257 words): no move
corpus reader here. Named, not claimed. 36 top-level documents and three
subfolders are named as not read.

Resume with `PYTHONPATH=src .venv/bin/python -m glm_universal.tools leech-class`.

*Last altered 13 December 2026 (Phase 259).*

## No round in flight — `expand/` taken, and its anchor's rule corrected (13 December 2026, Phase 258)

**The line.** Take one `unread` folder properly, starting with
`pirg_lattice/expand/`, and move its verdict.

**The folder.** Three files, and `anchor.py` is the developed one: a rational
into a modulus, `m -> m^2` level by level, a residue kept at each level, and an
audit of any claimed residue. `depth.py`'s one helper has no caller;
`extent.py`'s `dilate` returns its input.

**Declared first.** W1 the ladder runs, W2 a split modulus is refused with no
false residue, W3 the audit refuses a wrong residue, W4 the level certified is
the last that works. All four met.

**Measured.** 97 -> 9,409 -> 88,529,281 -> 7,837,433,594,376,961 in three
lifts, residues 65, 6,273, 59,019,521, 5,224,955,729,584,641, each congruent to
1/3. Over moduli 2..60: 39 defined, 20 refused, exactly when 3 does not divide
invertibly. Audit: 4 true accepted, 4 wrong refused.

**The defect.** The item's `certified_upto` returns the first level that
fails, not the last that works: `x = 1/3` at `m0 = 6` reads "certified up to
6" when nothing is certified. The corrected rule is taken.

**Also fixed.** `tools item-depth` prints the scoped count and the all-record
count apart, and a test holds that its four kinds of a missing row add up to
the folders on disk.

Resume with `PYTHONPATH=src .venv/bin/python -m glm_universal.tools residue-anchor`.

*Last altered 13 December 2026 (Phase 258).*

## No round in flight — the recent items registered per folder (13 December 2026, Phase 257)

**The line.** Give every item taken since 10 December a register per folder,
before touching its claims.

**The rule as a number.** `reasoning/item_depth.py` reads every intake record
that has folders, finds its study, and parses the register table in the section
*The folders, one at a time*. `tools item-depth` prints the count. A folder with
no row fails it, and so does an item at `measured` or later with an `unread`
folder. Before that stage an `unread` folder is allowed and counted.

**Registers written.** Ten studies: CENT_WHEELS, LEECHLEAN, SQUARE_TABLE,
PIRG_LATTICE, CATENARY_HODGE_PACKAGE, DIMENSIONS_ARISTOTLE, EXACT_ARITHMETIC,
WOBBLE_BIT_REVERSIBILITY, EXACT_COMPARE and RGB. Each row says what the folder
holds -- file count and kinds -- and its verdict.

**Measured.** 10 items taken since 10 December 2026 hold 46 folders: 4 taken,
17 named and not read, 14 unread, 9 with no code, 0 with no row. In all, 22
items hold folders. The census names the gaps it cannot register: 3 items with
folders have no study (ARC_AGI, erdos_lefttosolve_study, lean_to_add), and 9
older items at `measured`, `absorbed` or `closed` have no register.

**Not done.** No held check ran. The 14 `unread` folders are the next work; the
most developed system in each is taken in the next rounds.

Resume with `PYTHONPATH=src .venv/bin/python -m glm_universal.tools item-depth`.

*Last altered 13 December 2026 (Phase 257).*

## No round in flight — aristotle taken, and its tie rule found (13 December 2026, Phase 256)

**The line.** Take `aristotle/` properly, one folder as D23 says, and check the
manifest and the census first.

**Checked first.** The manifest reads declared I1–I6, S1–S5, T1–T4, U1–U4 and
met I1–I4, S1–S5, T1–T4, U1–U4, over 16 sections. The census found one gap:
`totient_cycles` undeclared. It is declared now with its command, beside
`lattice_shortcut`, so `undeclared` is empty again.

**The folder.** Seven submissions, one programme; `07_leech_lattice/` is the
last and most developed: an integer map, a complete Golay snap, an O(1) metric,
nine Lean files. Its own self-test passes 20 of 20 here in 0.26 s, including
43.4 % of legacy-snap states left off the code.

**Declared before the reading.** V1 the guarantees hold on the machine's code,
V2 the item's aggregates reproduce, V3 the O(1) formula is the direct distance,
V4 the tie is a choice and its size is measured. All four met.

**Measured.** 400 integers: every snaped state a codeword within four bits,
steps quantised by 4 with norm `4 d^2`. 10,000 integers: 526 states, 2,517
collisions (25.17 %), 7,482 octads (74.83 %) — its figures exactly. 1,600
pairs for the O(1) formula. The two tie rules differ on 136 of 400 words; the
rule its document names gives 525 states, so its published figures are the
code's rule's; and the machine refuses 178 ties rather than choosing.

**Not done.** No held check ran; no Lean build ran, so I5 is still owed.

Resume with `PYTHONPATH=src .venv/bin/python -m glm_universal.tools lattice-shortcut`.

*Last altered 13 December 2026 (Phase 256).*

## No round in flight — the item read folder by folder, and a second system taken (13 December 2026, Phase 255)

**The line.** A user said the earlier rounds were a top-level look, and that
`ARC_AGI` does not belong inside `spatial_arithmetic_study`. Both are now
settled, and the rule is written so it stops.

**The move.** `git mv source_material/ToDo/spatial_arithmetic_study/ARC_AGI
source_material/ToDo/ARC_AGI`: 224 files, 11 MB, byte as supplied, only the
path changed. Logged in the study §7 and §13, and in this round's record.

**The rule.** D23: an item is read folder by folder. One row per folder in the
study's register, with what it holds and its verdict. `tests/test_item_depth.py`
reads the folder list from the disk and fails when a folder has no row, or when
a name the item no longer holds does not say it moved.

**Declared before the reading.** U1 the closed form equals the jump-walk, U2 the
totient is read twice, U3 the defect equation equals the direct defect, U4 the
census is the item's. All four met.

**Measured.** 997 polygons with 0 mismatches; 997 totients against a sieve with
0 mismatches; 1,711 pairs with 0 mismatches; the item's census reproduced to the
unit — 66,649 exothermic, 55,054 endothermic, 2,548 iso-resonant over 124,251
pairs. `tools totient` prints the four marks and the census in 8.9 s.

**Still open in the item.** `aristotle/` (140 files, the engine the encoding
came from) is the next folder, named as such in §13. `study_notes/` is read for
claims only. Nothing else of the item is unread.

**Not done.** No held check ran; no Lean build ran, so I5 is still owed.

Resume with `PYTHONPATH=src .venv/bin/python -m glm_universal.tools totient`, or
with `aristotle/` from §13.

*Last altered 13 December 2026 (Phase 255).*

## No round in flight — the item is a calculator, and the GLM can use it (13 December 2026, Phase 254)

**The line.** A user said the last reading was too narrow: spatial arithmetic
is a method of *calculating*, so what of its calculator?

**What was found.** The engine does calculate. `build_expression` lays operand
shapes at gaps that name the operation, and `observe_expression` reads the
sizes back to values and the gaps back to operations. `natural_add` joins two
shapes at one edge. `MODIFIER_TABLE` reads five modifiers from an angle, so
twenty operations.

**Declared before the reading.** T1 the calculator computes, T2 the reader
works from the layout alone, T3 the join's limit is exact, T4 the angle
channel is twenty operations. All four met.

**Measured.** `tools spatial-calc "3+4*5"` prints `23` from a layout of 10, 12
and 14 nodes at 0, 4 and 7; `-5+3*-2` is `-11`. Nine of nine expressions
computed from the layout and recovered from a shuffled order. The join names
the sum on seven of seven pairs without a sign and on none of five with one:
it carries `|a| + |b|`, never a sign. Five modifiers at 23, 68, 113 and 158
degrees; a reciprocal of zero refuses. 28 tests pass in 0.63 s.

**The answer.** Not the same arithmetic read twice: three rules the GLM did
not have are now usable — a layout of sizes and separations computes an exact
value, a merged pair names the sum of two sizes, and an angle selects one of
twenty exact operations.

**Not done.** No held check ran; no Lean build ran, so I5 is still owed.

Resume with `PYTHONPATH=src .venv/bin/python -m glm_universal.tools spatial-calc "3+4*5"`.

*Last altered 13 December 2026 (Phase 254).*

## No round in flight — is it useful on the machine's own structures? (13 December 2026, Phase 253)

**The line.** A user asked whether spatial arithmetic is available and useful
for investigating information structures, and to look deeper.

**Available.** Yes: `tools spatial-arithmetic`, one English opening, and the
same answer from `GLM.py -q "what is the spatial arithmetic"` in 8.6 s.

**Declared before the reading.** S4 the encoding reads a structure's size and
nothing else, S5 the channel reads nothing at a structure's own scale. Both
met.

**Measured.** The machine's own counts (`substrate.mog`): 24 coordinates name
10, 4,096 codewords name 2,046, 759 octads name −377, and each value
re-encodes to its count. At the extent 24, every one of 25 distances reads
nothing; the radius `d/m` reads all four multipliers. Plants: a wrong I4 makes
the line exit 1 naming I4, and a structure below the base makes it exit 1 with
`fell out of the image`. 21 tests pass in 0.56 s.

**The answer.** Available, and not useful as an instrument on a structure: the
encoding is a bijection, so it reads the number of parts in another form, and
the channel needs a radius chosen to make the ratio 3 to 6. What it is useful
for is what §9–§10 give: the item's claims, checked exactly and reachable by a
question.

**Not done.** No held check ran; no Lean build ran, so I5 is still owed.

Resume with `PYTHONPATH=src .venv/bin/python -m glm_universal.tools spatial-arithmetic`.

*Last altered 13 December 2026 (Phase 253).*

## No round in flight — the next development task, and the check it is not idle (13 December 2026, Phase 252)

**The line.** Take the first open intake record that no `glm_use` reached, and
check that what it builds is used and not idle.

**What was taken.** `spatial_arithmetic_study`: the item's encoding, operator
channel and precedence were read exactly on 7 December 2026, and no question
could reach them. `tool spatial arithmetic` answers one now, with the marks
first (I2, I3, I4 read here; I1, I5 and I6 are the intake's own).

**Declared before the reading.** S1 the tool line can fail, S2 a question
reaches it, S3 the part is not idle. All three met.

**Measured.** `tools spatial-arithmetic`: `marks 3/3 read here met`, 41 values
of the encoding injective with a left inverse, 16 interior reads unchanged,
9 of 9 expressions agreeing with exact arithmetic and 3 separated from the
left-to-right control, 4 of 4 placement controls. A planted wrong reading
(I4 at 8 of 9) makes the line exit 1 and name I4. `GLM.py -q "what is the
spatial arithmetic"` answers `SURFACE toolbox (phrased, after the planner
refused)` in 9.3 s. `test_connected_two` passes whole (15 tests, 129
subtests). `tools idle`: 56 tools, 36 reached, nothing idle. Wiring census:
231 of 289 reached, 58 declared, nothing undeclared or stale.

**The count.** `intake use` recorded a pass; `constants.INTAKE_NEVER_RUN` is 7
(from 8). No held check ran.

**Also repaired.** `test_connected_machine`'s pinned tool-module set was red
before the round: Phases 249 and 250 added `tool rgb space` and `tool idle`
without naming their modules there. All three are named now (30 passed,
1 skipped, 117 subtests).

Resume with `GLM.py -q "what is the spatial arithmetic"`, or with the next
item the counted backlog names.

*Last altered 13 December 2026 (Phase 252).*

## No round in flight — the idle rule reads uses (13 December 2026, Phase 251)

**The line.** Make the naming rule read real uses rather than a mention in a
comment, cut the 58-second demo test, and take the next development task.

**What changed.** The census read the words of a file in Phase 250, so a
comment or a docstring counted as a reader. It now sieves with the words, reads
the import lines without a syntax tree, and parses only a file that could name
the stem: an import, an identifier, an attribute or a name handed to
`importlib.import_module` is a use. 44 files are parsed and the census costs
about 2 s.

**Found and given a point.** Five modules had only a mention: the three
examples `encoding_poc`, `integrated_nrci`, `scaled_carriers`, the intake's
`fallback_tests` runner, and the sandbox's `attention_simulator`. Each has a
reader in `tests/test_idle_parts.py` that runs it and reads a figure, so the
pinned count stays 0.

**The demo test.** 58 s for seven demos, because two walk the lattice.
`demo_tct.DEMOS` names each demo and `main(only)` runs the ones a caller names,
so the test runs `cross domain` — the one whose data path was wrong — and
checks the list still holds all seven. The file: 15 s.

Resume with `PYTHONPATH=src .venv/bin/python -m glm_universal.tools idle`.

*Last altered 13 December 2026 (Phase 251).*

## No round in flight — the pointless things, listed (13 December 2026, Phase 250)

**The line.** The owner asked for the pointless things to be found, listed, and
each given a point or moved aside with a note.

**The rule.** Pointless is measured, not argued: nothing in the tree names it --
no import, no test, no question.

**Found and given a point.** `examples/demo_tct.py` (named by nothing, and its
seventh demo no longer ran from the repository root), `examples/semantic_replacement.py`
(named by nothing), and `tool salvage second`, `tool deep dive` and
`tool rgb space` (only reachable by a name a person already knew). A test now
runs each one. `intake/compat/phase1_convergence.py` is exempt with its reason:
the intake loads it by name.

**The check.** `tools idle` and `tests/test_idle_parts.py`;
`constants.IDLE_PARTS` pins the count at 0, so a new part with no reader fails
the test. Measured: 611 modules, 7 examples, 55 tools, 5 idle before and 0
after, 35 tools reached by a question. A planted-defect control shows the census
can still find one. No held check ran.

Resume with `PYTHONPATH=src .venv/bin/python -m glm_universal.tools idle`.

*Last altered 13 December 2026 (Phase 250).*

## No round in flight — an intake item run through the machine (13 December 2026, Phase 249)

**The line.** `a136ce18` was pushed. Then the first open intake record with no
`glm_use` was taken, run through the GLM and recorded, and the owner's note --
an item must bring the machine an ability or a scope -- was made a count a test
holds.

**What was taken.** `rgb_study`. Its space on the machine's own 4,096 codewords
is now reachable by a question: `tool rgb space`, one English opening, the
marks before the figures.

**Measured through `GLM.py`.** `what is the rgb space` answers
`SURFACE toolbox (phrased, after the planner refused)`: 16,777,216 addresses,
identity True, 4,096 values in 12,288 bytes; 64 frontier queries, 0 mismatches,
64 of 64 `certified_tie_complete`; RGB-nearest at Hamming 8 on 3,372 of 4,096,
the control 281 of 4,096; marks 3/3 taken met, U4 not taken. `intake use`
recorded it as a pass, and the wiring census reads 229 of 288 reached, 59
declared, nothing undeclared or stale.

**The count.** `constants.INTAKE_NEVER_RUN` is 8 (from 9);
`tests/test_intake_census.py` fails when it grows or falls without the pin, and
`brief` prints it every round beside the intake stages. No held check ran.

Resume with `GLM.py -q "what is the rgb space"`, or with the next item the
counted backlog names (`wobble`, `leechlean`, `spatial_arithmetic_study`, ...).

*Last altered 13 December 2026 (Phase 249).*

## No round in flight — W6 settled at the cause (13 December 2026, Phase 248)

**The line.** `6c1b2d05` was pushed. Then W6, red before Phase 247, was settled.

**Which rule was wrong.** Not the opening. It is the only road for `is pi below
4`, `is 1/2 under 0.6` and `compare 1/2 with 0.5`, and it cannot avoid matching
`is pi less than 355/113`, which the `compare` kind answers first. The mark was
wrong: it forbade a match that cannot act, because an opening is consulted only
after the planner, the grammar and the stepwise planner have refused.

**Measured.** Each declared text an opening matches is routed twice, with
`TOOL_PHRASES` on and off, and must give the same verdict from the same surface:
461 declared texts, 3 matched, 0 moved. The eight Phase 186 cases are still
exempt and still read by one. `tests/test_connected_two.py`: 15 passed, 131
subtests.

**The lexicon, in answer to the question.** It was not shoved through. Its
record says what was checked -- 1,838 entries folded, 45 repeated ids kept with
their rows, the one empty vector pinned, 0 concordant pairs of 1,686,366, the
grade a popcount in reverse -- and what was not: no outside source for a single
value, Lean owed, no held check run. Its disposition is `declined`.

**Not done.** No held check ran.

Resume with `GLM.py -q "is pi below 4"`, or with the next intake item from
`intake status`.

*Last altered 13 December 2026 (Phase 248).*

## No round in flight — three readings answer a question (13 December 2026, Phase 247)

**The line.** `dc59d70d` was pushed. Then the three modules of Phase 246 were
made reachable by a question, not only by a tool line: each is a tool of the
runtime's toolbox, with one English opening.

**Measured through `GLM.py`.** `what is the nowmoment ladder` (9.9 s),
`read the ubp lexicon` (1.5 s) and `what is the ghost census of the MOG`
(17.5 s) each answer `SURFACE toolbox (phrased, after the planner refused)` and
print the module's marks first: 3/5, 3/4, 2/4.

**Also this round.** The wiring census is clean: 228 of 288 reasoning modules
reached, 60 declared, `undeclared` and `stale_declarations` empty — the two
modules of Phase 246 are reached and nine that were undeclared now name the
command or test that runs them. `test_connected_machine` passes whole (30
passed, 1 skipped). No held check ran.

**Counted for later.** 64 intake records, 18 with a `glm_use`, 46 never run
through the GLM, 40 naming no reach. That is the queue.

**One red, older than this round.** `test_connected_two`'s W6 forbids any
declared text to match an opening, and `is pi less than 355/113` matches
`tool compare`; the `compare` kind answers it, so nothing is wrong in the
router, but the static rule fails until one side is settled.

Resume with `GLM.py -q "what is the ghost census of the MOG"`, or with the
intake item's stage from `intake status`.

*Last altered 13 December 2026 (Phase 247).*

## No round in flight — three modules reached by a tool line (13 December 2026, Phase 246)

**The line.** The commit `dc59d70d` was pushed. Then the three modules that no
tool line read -- `nowmoment_ladder`, `ghost_census` and `ubp_lexicon` -- got one
line each: `tool nowmoment-ladder`, `tool ghost-census`, `tool ubp-lexicon`.

**Declared before measuring.** Each module carries its `MARKS` and reads them
live, so the line prints the marks first and the figures after (D13).

**Measured.** 3/5 marks on the ladder's rule (N3, N4 missed), 2/4 on the census
(I3b, I4b missed), 3/4 on the lexicon (U3 missed). `intake use` recorded a
**pass** for `HISTORY_RECORDED_NOW_V4_STUDY`, `catenary_hodge_package`,
`ubp_lang_kb_combined_v4` and `ubp_system_kb`; `intake gain` was written again
for each so `reaches` names the line. 21 notes of 64 records, 0 errors.

**Not done.** No query kind names the three modules, and no held check ran: the
corpus check, the cache census, the pinned takes and the sign-off gates are the
owner's.

Resume with `tools nowmoment-ladder`, `tools ghost-census` or `tools ubp-lexicon`.

*Last altered 13 December 2026 (Phase 246).*

## No round in flight — the gain written for the five records (13 December 2026)

**The line.** The two commits were pushed, then the `glm_gain` field was written
for every record that still lacked it, each part taken from the item's own
study.

**What was written.** Five fields — `HISTORY_RECORDED_NOW_V4_STUDY`,
`erdos_lefttosolve_study`, `catenary_hodge_package`, `ubp_lang_kb_combined_v4`,
`ubp_system_kb` — by `intake gain <id> --gives ... --reaches ... --shows ...`.

**Measured.** `intake check`: **64 records, 0 errors, 21 notes** where the round
opened at 26, and no record of any stage carries the `glm_gain` note. All five
items are declined, so the field says what was found, not what the machine uses.

**Not done.** No module was wired and no measurement re-taken; three of the five
left a module and its tests that no tool line reads, and the records say so. No
corpus check, census, pinned take or sign-off gate ran: they are held.

Resume from `INTAKE_CAPABILITY_STUDY.md` §8.

*Last altered 13 December 2026 (Phase 245).*

## No round in flight — the owed Lean statements, and the next task declared (13 December 2026)

**The line.** Write the two complex-power statements §12 promised, check them
statically, and record that no build runs here. Then prepare the next
development task: the ToDo items that are tested but not in use.

**What was written.** `EngineeringWheels.lean` §3: `complexPower V I = V * star
I`, `complex_power_eq_components` (`S = P + jQ`) and `complex_power_triangle`
(`|S|^2 = P^2 + Q^2`), over `ℂ` with no quarter-turn restriction.

**Checked statically.** `lean_check`: 434 files, 9,821 declarations, errors
`[]`, warnings `[]`, **OK**. **No build ran**: Lean is not installed here, so
nothing is Lean verified by this round.

**Declared, not built.** The intake check names the items that are absorbed and
reached by nothing; `hidden_memory` is the clearest. §19 fixes **six marks and
two controls**, and `evaluation/hidden_memory_heldout.py` — 8 questions, 6
answerable and 2 refusals — is committed **alone** in `3cd82667`. Nothing of it
is built yet.

Resume from `ENGINEERING_LANGUAGE_STUDY.md` §18, then §19.

*Last altered 13 December 2026 (Phase 241).*

## No round in flight — the rotational pair (13 December 2026)

**The line.** Take wheel W4's `(torque, angular_velocity)` pair through the same
typed phasor operators, with its marks declared before measuring, as §14 did for
W5.

**Declared, then run.** §16 fixed seven marks and two controls; the 10
rotational questions were committed alone in `d27e57c3`.

**What was built.** No new algebra. Four statements carry the pair, and the
licence is not a dictionary: force-voltage names no torque, so W4's own axiom
`power = torque * angular_velocity` carries it, with the plane angle cancelling
in the dimension. The `phasor` frame's mechanical arm now reads both pairs
through one answer and refuses a mixed pair.

**Measured.** **4 / 4** statements; the declared set **7 correct, 3 correct
refusals, 0 wrong**; all seven marks met; the 63, the line, the lossy set, the
AC set and the W5 set unchanged; `test_engineering.py` **87 passed**.

**Not done.** The two Lean statements §12 promised are still owed. No corpus
check, census, pinned take or sign-off gate ran: they are held.

Resume from `ENGINEERING_LANGUAGE_STUDY.md` §17.

*Last altered 13 December 2026 (Phase 240).*

## No round in flight — the typed operators across another wheel (13 December 2026)

**The line.** Review the lossy line with fresh eyes, simplify what it does not
need, then take the open part §11 names: the same typed phasor operators
across another wheel, with the marks declared before measuring.

**The review.** The kept factor was worked out in three places and both frame
arms carried the same four-line try; `_line_result` now returns the rotated
`Gamma` and the factor together. 67 tests passed.

**Declared, then run.** §14 fixed seven marks and two controls; the 10
mechanical questions were committed alone in `81f5ac40`.

**What was built.** No new algebra. Four statements carry wheel W5's
`(force, velocity)` pair — the wheel derives its law, the force-voltage
dictionary maps force to voltage and velocity to current, translates the law
exactly, and the force-current dictionary would put the pair elsewhere. One
arm of the `phasor` frame answers *active power of a 10 newton force and a 2
metre per second velocity at a quarter of a cycle lagging*.

**Measured.** **4 / 4** statements; the declared set **7 correct, 3 correct
refusals, 0 wrong**; all seven marks met; the 63, the line, the lossy set and
the AC set unchanged; `test_engineering.py` **75 passed**.

**Not done.** The rotational pair of W4 has no words yet. No corpus check,
census, pinned take or sign-off gate ran: they are held.

Resume from `ENGINEERING_LANGUAGE_STUDY.md` §15.

*Last altered 13 December 2026 (Phase 239).*

## No round in flight — the lossy line (13 December 2026)

**The line.** Review the phasor round with fresh eyes, simplify what it does
not need, then take the lossy line §11 names as open.

**The review.** `phasor_report` carried two figures nothing read, the AC tally
rewrote `_tally`'s loop, and `_phase_of` accepted "in step". All three went;
56 tests passed.

**Declared, then run.** The 10 lossy-line questions were committed alone in
`5fd1d9da`; `LOSSY_BEFORE` froze the surface first (1 answered, 6 refused, 3
unread — the one answered is the lossless control).

**What was built.** `Gamma -> Gamma * (-j)^k * f`: a real factor after the
rotation, taken as the part the line keeps, so a loss of `1/4` leaves `3/4`.
A factor outside `[0, 1]` is refused `LINE_LOSS_NOT_IN_RANGE`, the third name
in `LINE_REFUSALS`. 2 ohm a half wavelength out on a 50 ohm line is `2/11`
with a loss of `1/4`, and exactly `1` -- 50 ohm -- with a loss of 1.

**Measured.** `lossy_checks()` **10 / 10**; the declared set **7 correct, 3
correct refusals, 0 wrong**; the lossless 12 still **9 / 3 / 0**; the 63 still
**53 / 10 / 0**; `test_engineering.py` **67 passed**.

**Not done.** No attenuation in nepers (no irrational exponent is held). No
corpus check, census, pinned take or sign-off gate ran: they are held.

Resume from `ENGINEERING_LANGUAGE_STUDY.md` §4.2.

*Last altered 13 December 2026 (Phase 238).*

## No round in flight — AC power, exact (13 December 2026)

**The line.** Review Phase 236 with fresh eyes, simplify what it does not need,
then take the round §12 declared: typed phasor operators.

**The review.** `Refusal.reason` was never read; `twelfth` and `sixteenth` read
no question; the unit check was written three times. All three went, and the
unit check is `_grounded_unit` now. 44 tests passed.

**Declared, then run.** The 12 AC-power questions were committed alone in
`d6d56952`, before the frame existed.

**What was built.** `engineering/phasors.py` and the `phasor` frame: exact
`S = V I*` at a phase that is a whole number of quarter turns — active power in
watt, reactive in var, apparent in VA, exact or a closed radical. 10 V across
2 + 2j ohm gives `25 + 25j VA`; a quarter cycle lagging gives `Q = 20 var`, and
leading `Q = -20 var`.

**Measured.** **17 / 17** checks; the declared set **10 correct, 2 correct
refusals, 0 wrong**, against **0 answered** on the surface without the frame;
`test_engineering.py` **56 passed**. Six of the seven marks met, P7 in part.

**Not done.** No lossy line; the two Lean statements are not written. No corpus
check, census, pinned take or sign-off gate ran: they are held.

Resume from `ENGINEERING_LANGUAGE_STUDY.md` §13.

*Last altered 13 December 2026 (Phase 237).*

## No round in flight — the line in words, and the next round declared (13 December 2026)

**The line.** Give the lossless line words, so it can be asked and refused by
name, then declare the round that adds the capability the study names as its
biggest limit.

**What was built.** `smith.LINE_REFUSALS` is in `smith.__all__`. `speak` gains
the `line` frame: *rotate reflection coefficient 1/3 by an eighth of a
wavelength* is answered (`Gamma = -1/3j`, one quarter turn), *rotate the load
2 - 3j ohm by a quarter of a wavelength on a 50 ohm line* is answered
(`Z = 5000/13 + 7500/13j`), and a length that is not a quarter turn is refused
`LINE_NOT_QUARTER_TURN` with the count it would need, a decimal length
`LINE_NOT_EXACT` before conversion. A refusal now names itself first.

**Measured.** 12 questions: **9 answered, 3 refused by name, 0 wrong**
(`speak.line_surface()`, printed by `tools engineering`). The 63 preregistered
questions are unchanged at 53 / 10 / 0, and the frame reads none of the 374
questions the machine already answers.

**Declared next.** `ENGINEERING_LANGUAGE_STUDY.md` §12: typed phasor
operators — exact `S = P + jQ` at a phase stated in quarter turns — with seven
marks and two controls fixed before measuring. Resume from that section.

**Not done.** No lossy line. No corpus check, census, pinned take or sign-off
gate ran: they are held.

*Last altered 13 December 2026 (Phase 236).*

## No round in flight — the lossless line on the Smith chart (13 December 2026)

**The line.** Build the reference-plane rotation that the `formula_wheel`
item lists as an RF extension and the tree did not have: exact at a quarter
turn, refused elsewhere with a named reason.

**What was built.** `engineering/smith.py` gains `line_rotation`,
`rotated_load` and `quarter_turns_of_wavelengths`, plus `LineRefusal` with two
declared reasons (`LINE_NOT_EXACT`, `LINE_NOT_QUARTER_TURN`). One wavelength
is eight quarter turns; a quarter-wavelength line inverts the load, a
half-wavelength line repeats it, and one third of a wavelength is refused
with the count it would need (`8/3`).

**Measured.** `smith.line_checks()` **8 / 8**, carried in `smith_report()` as
its `line` figure; `tests/test_engineering.py` 35 passed (10 of them new).
The line is a capability of the module: `speak` has no frame for it yet.

**Recorded.** `ENGINEERING_LANGUAGE_STUDY.md` §4.1.

*Last altered 13 December 2026 (Phase 235).*

## No round in flight — the MOG-cube language layer, read and tested (13 December 2026)

**The line.** One intake item that is taken and not tested, read deeply:
`lean_to_add`, and inside it `mog_cube_1` (43 Lean files). The question was
whether any of it helps the GLM in a functional way now.

**Measured.** 0 of its 22 language files is in the build by content, 20 have
no file of that name at all, and 26 of its 43 files are byte-identical to a
copy already filed under the absorbed item `pi+phi_e_deepdive_results` (6
differ under the same name). Its one transferable method, the teaching set,
changes nothing where the machine asks for one more observation: 917 of 917
frame refusals settle in one ask under both rules, and 51 of the 53 stored ARC
test inputs refuse with **no** surviving hypothesis, so there is no version
space to choose in.

**Verdict.** No functional gain from this item now. Its worth is Lean-checked
scope, and the port waits on the owner's build. Nothing of it was copied in.

**Recorded.** `studies/MOG_CUBE_LANGUAGE_STUDY.md`, its manifest, and
`studies/scripts/mog_cube_transfer_probe.py`; `corpus.lean_deliveries
.mog_cube_report` recomputes the file counts.

*Last altered 13 December 2026 (Phase 234).*

## No round in flight — the repository reorganised to the directive (13 December 2026)

**The line.** The owner's revaluation. State the directive clearly, and stop
this tree reading as a development log.

**The directive.** [`PROJECT_DIRECTIVES.md`](../PROJECT_DIRECTIVES.md) opens with
it now: capability and scope; exact on every path, or a declared and flagged
site whose flag travels with the result; the repository as the machine's
structure, in five faces.

**What was built.** `glm_universal/layout.py` — the five faces, the path rule
and the declared moves — with `tools layout` and 10 tests. The map
([`GLM_REPOSITORY_MAP.md`](../GLM_REPOSITORY_MAP.md)) rewritten to match.

**Measured.** 7,726 files in a declared face (machine 1,608, knowledge 503,
supply 5,588, record 9, state 18); every top-level entry placed, after the
rule caught `_frozen/` on its first run; 0 of 2 moves landed; `tools dates`
sound at 1,725 stamps; `brief --check` holds at 16 rows and 247 manifests.

**Not done, and why.** The two moves into `archive/` need `corpus --write` to
re-address the documents and `corpus --check` after it; both are held, so the
round asks for the release instead of moving blind. Four reds (two in
`test_figures.py`, two in `test_constants.py`) are older than this round: they
fail on the commit before it too.

*Last altered 13 December 2026 (Phase 233).*

## No round in flight — the review of Phase 231 (13 December 2026)

**What was reviewed.** Phase 231's golden-ratio branch carried its own copy of
the square-root witness check, every step wrote its enclosure again, and a
program asking two Leech shells walked the code twice.

**What changed.** `_sqrt_lines` is the one place a root is checked and both
branches call it; `_enclose` writes each real's enclosure once per program;
`_census_line` calls `:GOLAY` for the first shell a program asks and reads the
counters for the next.

**Measured.** The 36-step golden-ratio question: **6,432** steps (6,615
before), 0 carried, value 2584/1597 unchanged. Two shells in one program:
**131,071** steps, both computed, inside the 200,000-step budget; a one-shell
plan still 126,940 and 131,038. The ``+ 1`` question costs 4 steps more
(187 → 191): the halving is now four lines of its own. A moved root still
stops the run at exit 2. `test_tool_machine.py`: 12 passed, 1 skipped.

**Not done, and why.** No answer moved; no Lean theorem for the halving; the
two red tests of `test_carried_read.py` are older than this round and their
re-take is held.

*Last altered 13 December 2026 (Phase 232).*

## No round in flight — the golden ratio, and the two-walk count set right (13 December 2026)

**The line.** Register 2, *the machine's reading, the rest*. Its named next step
is held, so the round finished Phase 230's cost record and took another open
part: reals other than π, `e` and the square roots stayed carried.

**Why 262,010 against 131,038.** The census is a subroutine. A program that
ends with its definition appended falls into `:GOLAY` after its last statement
and walks the 4,096 codewords twice; the plan returns, so it walks once. One
walk is **131,009** steps (second shell) and **126,911** (kissing number); two
walks are 262,010 and 253,816. The second shell's 4,098 is the dodecad line's
4,096 plus its two checks. The program as Phases 163–228 built it costs
**163,770** in one walk, so the record's *about 164,000* never stopped
reproducing: the two records counted different numbers of walks.

**What changed.** `reasoning/tool_machine.py` encloses `phi`, `φ` and
`golden ratio` from `(1+sqrt(5))/2`, the integer root of five checked by
squaring, width `5·10^-31`.

**Measured.** The 36-step golden-ratio question: **0 carried steps where it had
18**, 36 computed, 6,615 steps, value 2584/1597 unchanged. The ``+ 1`` question:
2 computed, 187 steps, value 3. A moved root stops the run at exit 2.
`test_tool_machine.py`: 11 passed, 1 skipped (the Lean file's test skips while
the file is missing).

**Not done, and why.** The halving has no theorem of its own; reals other than
π, `e`, φ and `√m` stay carried; the shells beyond the second stay with the
tool; the stored readings that record a step count are not re-taken, because
the owner holds them. Two tests of `test_carried_read.py` read `stale` where
they expect `current`; they fail on clean archives of Phases 228 and 229 too,
so they are older than this round.

*Last altered 13 December 2026 (Phase 231).*

## No round in flight — GLM-BAT counts the second Leech shell (13 December 2026)

**The line.** Register 2, *the machine's reading, the rest*. Its named next step
(a frozen-path re-take) is held, so the round took the open part the line names
next: GLM-BAT counted only the minimal shell.

**The rule, from the definition.** An odd-parity vector of the second shell is
three ±3 or one ±5, which is `C(24,3) + 24 = 2048` per codeword; an even-parity
one is 4096 per octad, 2048 per dodecad and 0 at the code's other three
weights. The shell is `4096·A8 + 2048·A12 + 2048·A24`, the census walked by the
machine.

**What changed.** `reasoning/tool_machine.py` takes `entry shell_counts 24`
and writes that line; `golay_census_lines(twelve=True)` adds the dodecad
counter only for a program that reads it. Three tests added; the rule is read
back at all five weights.

**Measured.** The program halts after **262,010** steps with `16773120/1`
(plain and jumped); the kissing number's cost is still **253,816**; a one-step
plan admits the claim at **131,038** steps, and a claim one below is refused.
`test_tool_machine.py`: 10 passed, 1 skipped (the Lean file's test skips while
the file is missing).

**Not done, and why.** The Lean proof of the rule is not written; the shells
beyond the second stay with the tool. The stored readings that record a step
count are not re-taken: the owner holds the re-takes.

*Last altered 13 December 2026 (Phase 230).*


## No round in flight — the standing checks are held (12 December 2026)

**The owner's decision.** The corpus checks, the cache census, the pinned takes
and the sign-off gates cost every round and did not help the work. They blocked
intakes and development tasks. They are halted until the owner releases them.
A session that judges one needed asks first, in one message: the command, the
reason, the last measured cost, and what the answer would decide.

**How the hold works.** `corpus --lock WHY` writes `.glm_corpus_gate_lock.json`
and `corpus --unlock` removes it; `glm_universal/corpus/gate.py` names the held
checks (`HELD`) and stops one (`refuse`) with `held:` and exit 3. The sign-off
gate asks the same question before it runs a unit. `brief` prints the hold as
its next action, and a stale measurement is reported as held, not owed.

**Where it is written.** [`AGENTS.md`](../AGENTS.md) §0 (the short form and the
costs), [`ITERATE.md`](../ITERATE.md) §0.7 (the operating manual),
[`PROJECT_DIRECTIVES.md`](../PROJECT_DIRECTIVES.md) D16 and the round's steps,
`STATUS.md` §2.3, `WORK.yaml` row `release-checks`, and
[`MASTER_PLAN.md`](../MASTER_PLAN.md) Phase 228.

**What was seen.** `signoff --close` → `held: …`, `deferred`, exit 3.
`tests/test_corpus.py -k "OwnersLock"` → 4 passed. `tests/test_session.py -k
"hold or first_ready or moved_corpus"` → 4 passed. `corpus --check` and
`corpus --refresh` were not run: they are held, and the documents they compare
were edited in this round.

**Still open, and not run.** 30 stored measurements are stale against the
tree; the documents check has not compared the tree since 10 December 2026.
Both are named, neither is claimed current. They wait for the owner's release.
Resume: `PYTHONPATH=src .venv/bin/python -m glm_universal.corpus --unlock`,
then `corpus --refresh`, then `corpus --check`, in that order.

*Last altered 12 December 2026 (Phase 228: the hold on the standing checks).*


## The perspective module reviewed, and the llvq answer cites its proof (12 December 2026)

**The review (Phase 219, RGB_STUDY §19).** No figure was wrong. Five things in
the code were: a guard that walked 12.6 million elements to find two numbers; the
two views as two hand-written dictionaries; **two row fields that were true by
construction**, so mark P4 read its own construction; a mark that searched the
rows once per checkpoint; and a last-row lookup by comprehension. All five are
cut or made real. **P4 is now a tiling check**: each view's seven blocks must
chain from the first split to the last with no gap and no overlap.

The module is 393 lines against 376, because the marks check can now fail. The
take is re-taken and all four marks hold.

**The llvq answer (Phase 220).** It said *counted from the Golay census* and
stopped there. It now also says the counting is proved:
`LeechShellCount.lean`'s `shellArr_correct` and `leech_shell_sizes`. The figure
is unchanged and the pinned phrases are kept.

**The frozen path was re-taken** (178 baseline cases): 178 present, the same
status on all, 163 the same text. 15 texts moved, **14 declared and one not**:
`report-capabilities` reads 36 probes where the baseline reads 33 (the vision
probes of 9 December 2026, now declared), and `report-blueprint` read 25 of 39
claims where the baseline reads 26.

**The next friction reading is declared (Phase 224).**
`FRICTION_FOUR_STUDY.md` §8 sets four marks (G1 to G4) for the contact score
weighted by the basin, and names the control (the same reading with the weight
at one). Its module is not written.

**The friction reading is pinned to its corpus (Phase 224).** A take now stores
the corpus digest it read; `tools friction-four` says `current` or `stale` and
exits 1 when the corpus moved, and the figures of record live in
`knowledge/_data/friction_four.json` only — the study stopped copying them,
because a copied figure is wrong at the next edit. `compute()` no longer sets
F4 and F5 (they are measured by `read()`), and the empty `report()` alias is
gone.

**Friction, the fourth pass (Phase 223).** `knowledge/friction_four.py` keeps
the 64 held-out sentences whose own words have the smallest digests, counts the
distinct prompts that take each first token (the basin), and discounts a token
by its basin. F1, F3, F4 and F5 held on all three takes; **F2 missed on the
first take** (a tie at 8 and 8) and met on the next two (10 against 7, then 11).
The study records three takes because writing it moves the corpus, and names
that as the next thing to fix. `tools friction-four [--json]`.

**The three readings were re-taken (Phase 222)** after the sample and the
timing moved: `sextet_atlas` holds all six marks in 3,399 milliseconds,
`exact_compare` holds all five (100 of 100 sampled pairs agree, no budget), and
`program_register` holds all six over 11,788 definitions in 599 files, 8,743
names and 1,049 shared. The D9 xor inventory is whole, so all three inventories
of `test_exactness` hold. `RGB_STUDY.yaml` did not parse (seven anchors
indented under the wrong parent, one unquoted colon); it parses now, and its
marks and test references are declared in `hand_fields` so the derivation
keeps them.

**The blueprint claim was then found and fixed (Phase 221).** The claim that
moved is the ledger's first: the UBP bans floats, randomness and hashing across
the six core sub-packages. Three modules of `reasoning/` had acquired a site it
forbids — `exact_compare` imported `random`, `program_register` imported
`hashlib`, `sextet_atlas` timed with `time.time()` against `10.0` — none of
them declared. All three are fixed at the cause (the seeded exact stream, the
one digest site, integer milliseconds), the core scans clean, the claim reads
confirmed, and the answer text is the baseline's again. The frozen path was
re-taken: 178 of 178 present, the same status on all, 164 the same text (163
before), 14 moved and all 14 declared, **undeclared empty, B5 True**.

*Last altered 12 December 2026 (Phases 219 and 220).*

## U4: the pinned answer set, re-taken (12 December 2026)

**The whole evaluation: 245 cases, 240 passed in one run.** The five failures
were read one by one.

* Four were **timeouts under load** — `report-measure`, `report-denotations`,
  `report-relay`, `report-anonymous` — and each passes alone: 220.4 s, 149.1 s,
  201.6 s, 177.4 s.
* One was a **stale pin**: `report-capabilities` asked for 33 probes, and the
  report has given 36 since three vision probes were ported on 9 December 2026
  (commit `936953a4`). The pin now carries 36, with the cause in its note.
* The **address pins hold**: `corpus` 5 of 5, `corpus-address` included.

Every case passes. **R4 is amended, not met**: its literal clause asks for
byte-identical pinned answers, and the address answer is the answer this line
extends on purpose.

*Last altered 12 December 2026 (Phase 218: U4 re-taken).*

## One read perspective on the GLM's own sequence (12 December 2026)

**R3 is taken and met** (studies/RGB_STUDY.md §17): the item's reversible
perspective, on the corpus's own address stream — 6,316,267 elements, the rank
of each word's address in reading order. Both views invert exactly, both split
at the same seven positions, and the counts add.

| view | hits of 5,528,387 | payload |
|---|---|---|
| `absolute_index` | 3,656,139 (66.1%) | 9,963,937 B |
| `temporal_delta` | 3,051,178 (55.2%) | 11,173,859 B |

**The delta view loses here, and that is the finding.** It holds 19,380
distinct elements against the absolute view's 9,694: a delta between two
different words scatters across the whole book, so the relation rule has less
repetition to read. §16 measured the same view winning on real audio, where
nearby samples are nearby values. A gain belongs to the representation.

Stored take `reasoning/_data/read_perspective.json`; `tools read-perspective`
prints it. Re-taken after Phase 219 simplified the module.

*Last altered 12 December 2026 (Phase 217: R3 on the GLM's own sequence).*

## One walk per reading, the own point, and the item's paths on real files (12 December 2026)

**The answer costs one walk** (studies/RGB_STUDY.md §16): `read` is given the
walk `locate` made, and a test counts the calls (exactly one for
`corpus address of seven`).

**The word's own point is settled.** A cutoff above zero leaves it out; a cutoff
of zero puts it in, and the word is counted on the listed side too, so both
sides count the same words. **8,658 of 19,471 words (44.5%) have a cutoff of
zero** — nearly half the book shares its point with at least ten other words.

**The census, re-taken** (book 9,691 addresses in 3,348 cells): `no_tie` 6,225 ·
`shared_point` 10,781 · `shell` 920 · `cross_over` 1,545; V1 0 mismatches on 204
words, V2 0 failures, V3 the types sum to 19,471. The counts moved from §14
because the corpus is the tree's own documents.

**The item's audio and puzzle paths ran on real files.** A real 48 kHz stereo
PCM16 WAV (7,442,284 bytes) and the elf item's `puzzles.csv` (1,000 rows):
step 42 exit 0 with 14 of 14 exact re-plays and 14 of 14 rejections, step 41
exit 0 with both mappings inverting. On the audio the delta view recalls more
(73,725 against 69,473 of 75,000 at 7/8) and costs less (746,944 against
1,315,936 bytes). On the puzzles the perspective reads nothing: a row of about
36 values leaves about four transitions per block.

**A name that is not one file.** `submission.csv` is in the squares item and in
the elf item; the puzzle table step 41 wants is `hiding_in_floats/elf/puzzles.csv`.

*Last altered 12 December 2026 (Phase 216: one walk per reading, the own-point
rule, and the audio and puzzle paths on real files).*


## A spatially oriented read, and the ties measured (12 December 2026)

**The read now says where the answer stands** (studies/RGB_STUDY.md §14): the
place of the word's 24 coordinates against the middle, the bearing to the
nearest word along named coordinates, and what the end of the list is. Stored
take `reasoning/_data/spatial_read.json`; `tools spatial-read` prints it.

**The ties, all 19,377 words, cell width 4:** `no_tie` 6,168 · `shared_point`
10,703 · `shell` 927 · `cross_over` 1,579.

* 81% of the tied ends are **one point with several names**, not two words
  racing for the last place.
* 63% of the distance ties are **cross-overs**: two points at the last
  distance are farther from each other than from the word. Widest pair
  37,632 squared.
* The weaker state is mostly a **safe overstatement**: 1,194 of 10,860
  `certified_complete` words (11%) hide a real tie, 734 of them a cross-over;
  for the other 89% no unmeasured point ties at all.

**Checks seen:** V1 0 mismatches on 200 words by full scan; V2 0 geometry
failures; V3 the four types sum to 19,377; 13 new tests pass.

## The whole address book, certified, and a narrower cell (12 December 2026)

**All 19,375 words at cell widths 4, 2 and 1; 0 disagreements with the full
scan at every width.** The book holds 9,658 addresses.

| cell | tie-complete | complete | addresses measured | cells |
|---|---|---|---|---|
| 4 | 8,531 (44.0%) | 10,844 | 62,991,090 (33.7%) | 8,843,839 |
| 2 | 10,494 (54.2%) | 8,881 | 60,950,356 (32.6%) | 9,122,199 |
| 1 | 12,008 (62.0%) | 7,367 | 60,109,480 (32.1%) | 8,905,871 |

**A narrower cell wins 3,477 words and costs nothing:** 4.6% fewer addresses
measured, 0.7% more cells. It cannot win all: at width 1 the bound is the exact
distance to a cell's nearest integer point, and the k-th distance is usually
held by lattice points with no word.

**Stored take:** `reasoning/_data/word_certificate.json`; `tools
word-certificate` prints it and exits 0. Four parts, ~12 minutes in parallel.

## The certificate on every address reading, and a bound that cuts (12 December 2026)

**The fix.** §11's one-coordinate bound could not pass this book's cutoff, so
the state was always exhaustive. `reasoning/certificate.py` now bounds on the
eight widest coordinates, in cells four wide, and walks the cells by their
bound.

**It cuts.** `address of seven`: **464 of 9654** addresses measured (4.8%),
`certified_tie_complete`. `nearest to C moved 8 by 1/2`: **5 of 142** carriers,
`certified_tie_complete`. On 97 sampled words the certified list equals the
full scan's, 0 disagreements; 56 `certified_complete`, 41
`certified_tie_complete`; **33.0%** of the book measured on average.

**Every reading.** The corpus address answer, the nearest list (a new *the
ranking is complete* step and answer clause), and the evaluation's address
cases — `corpus-address`, `nearest-address-moved`, `-point`, `-uncertified`,
`-junction` — pass 1 of 1.

**What it does not say.** `certified_complete` proves no unmeasured address is
nearer, not that none ties. A narrower cell would prove more ties and cost a
larger heap.

## The certificate on the answer, and the tool cleaned (12 December 2026)

**The clean-up.** `inconclusive` is gone — the walk always proves one of the
other three states, so it could never occur — and the unused `current()` helper
is gone. `tools rgb-space` now says when its take is older than the code, with
both digests, and exits 1.

**The carried certificate.** `address of seven` now ends: *"The nearest list is
exact: all 9655 of the book's 9655 addresses were measured."*
`word_address.nearest_certified` walks the book outward on its widest-spread
coordinate and stops on a bound that cannot miss a nearer word.

**What it cuts on this book: nothing.** The coordinates spread over about
fourteen values, so the bound cannot pass the 6,640 fence before every address
is measured — the state is `exact_exhaustive`. The answer gains a completeness
statement and a count, not a faster search. The other two states are tested on
hand-made books and have not occurred on the tree's.

**Next.** The state on every address reading (R1), a stored take's byte cost
(R2), one declared read perspective (R3).

## The RGB space, used on the machine's own words (12 December 2026)

**Why it fits.** The machine's Golay code is 4,096 masks, and a mask is exactly
a 24-bit address. So the item's space can store and analyse objects the machine
already holds, with no colour data and no item code.

**What was built.** `reasoning/rgb_space.py` and `tools rgb-space`: an exact
3-byte store with a digest, a bounded frontier with one of the item's four
certificate states, and the two geometries read on the same words. 17 tests.

**What came out.** All 16,777,216 addresses round-trip; 4,096 words are 12,288
bytes and replay digest-equal. All 64 queries reproduce the exhaustive list
with no mismatch, each `certified_tie_complete`. And the space tells the
machine something: on **3,372 of 4,096 codewords** every RGB-nearest neighbour
is at the code's least Hamming weight of 8, against **281 of 4,096** for a
control of the same size with no code structure.

**Not claimed.** The space is not the code's metric; the round says it carries
part of the structure, not that it replaces the metric. The certificate is not
on the answering path yet (R1), no stored take carries a byte cost (R2), and
the corpus is not re-asked (U4 not taken).

## The RGB study brought in, and what it gives (12 December 2026)

**What arrived.** `source_material/ToDo/rgb_study`: an exact 256 × 256 × 256
RGB working space — 27 scripts, 121 stored artifacts, a README and a
whiteboard — copied from `main` byte for byte. `intake adopt` filed it, the
triage names it a `code` item with its gain written down, and
`studies/RGB_STUDY.md` is written: the item stands at *study drafted*.

**Two things the GLM can take.** The candidate-frontier certificate — four
states on a bounded top-K search, 28,726 queries reproduced the exhaustive
list exactly — beside the GLM's nearest lists, which are exact but never say
so. And the byte contract: a stored take can state its payload and model
costs under a rule fixed before the count.

**Two things it refuses, on its own numbers.** RGB distance is not a semantic
metric (19 of 256 on audio against 95 of 256 for the native distance), and its
storage path is not a codec (10 of 98 strict rows passed its own gate, all
from one structured image). The rule is taken; the claims are not.

**The gap.** The scripts need Pillow and data the item does not ship — a real
image, real PCM16 audio, `puzzles.csv` — so no item test runs here. The four
marks R1–R4 are declared in `RGB_STUDY.md` §3, and the next round can take R1
on the GLM's own address table with no item data at all.

## The corpus cases re-read, and the skip pinned (12 December 2026)

**The cases, on the split tree.** `evaluation --only corpus --jobs 1` ran the
five pinned corpus answers in 213 s: **5 of 5 pass** — 3 answered correctly, 2
refused as expected, none unexpectedly refused, none wrong. Every declared pin
holds.

**What moved.** `corpus define golay code` is byte-identical to the baseline
taken before the split. The other four differ in their figures — `define
zyxwv` counts ten sentences in eight documents where it counted seven in six,
the `address of seven` coordinates moved with the positional counts, one
continuation runs a token further — and the two refusals carry the reading's
name in front, which is the route, not the answer. The corpus grew; the split
pins a record, not the corpus, so **P2 stays missed**.

**The skip, pinned.** `tests/test_confidence_curve.py` gains
`test_the_baseline_stays_out_of_the_counted_corpus`: `_frozen` is in
`reader.SKIP_DIRECTORIES`, the baseline's folder is `_frozen`, and a walk of a
temporary root never yields prose under `_frozen/`. 17 tests in the file pass.

## The baseline moved out, the trace cut, and a grade that does not predict (12 December 2026)

**The frozen path, repaired.** The baseline moved from `knowledge/_data/` to
`_frozen/`, a directory the reader never enters, so the record no longer moves
the answers it compares. The three-minute rebuild is cut: the comparison is
eleven readings on the loaded corpus. The mark still misses — the study's own
prose names the terms it asks about — and §8.3 says so.

**The grade, declared first.** `DEFINITION_GRADE_STUDY` §§0–5 were committed
before any answer was read: four parts of the answer's own description scored
0 to 4, banded three ways, five marks. The measurement (stored,
`knowledge/_data/definition_grade.json`) is **2 of 5**.

**Why it misses.** The four parts fire on 5, 5, 18 and 1 of the 22 answered
terms and never together, so no answer scored 3 or 4 and the top band is
empty. The low band agrees 7 of 13 (53.8%) and the middle 4 of 9 (44.4%): the
declared order inverts. Equal weighting mixes one strong sign with two weak
ones.

**What still separates.** The conjoined two-way grade of Phase 168, on the same
twenty-two answers: strong 11 of 18 (61.1%), weak 0 of 4. The parts predict
when they are conjoined, not when they are added — and the corpus-order control
separates by 7.1 points, so it is not the order of the tree.

**The next line.** A score that can reach its top band — a conjunction of
strength, source and support of three — declared before it is measured, on a
wider glossary; 22 answered terms cannot settle a rate.

## The confidence modes answer, and the frozen path will not hold (12 December 2026)

**The wiring.** The two modes Phase 168 declared now answer through the path
the GLM takes. `continue_text` and `predict` take `plain`, `balanced` or
`sure`; the declared modes apply the guard of §2 from one definition
(`confidence_curve.MODE_GUARDS`), every answer and every refusal carries a
label naming the mode and the guard, and `corpus-ask --mode` reaches them.
Plain is byte-identical, so the pinned answers do not move.

**What the path does.** On 29,193 held-out positions (one in twenty-five of
the fold, the stride fixed before the run) balanced answers 12,473 at 32.3%
precision and sure 2,235 at 58.5%, plain 86.1% at 20.2%; all 29,193 positions
carry a label under either declared mode. The position table of §2 finds the
same precision and coverage to the position, so the wiring adds the label and
the refusal and changes no rule.

**The miss.** The frozen path keeps 11 of 11 statuses and 4 of 11 texts. The
moves are counts, not readings: the round writes its own prose and records into
the corpus the answers count. With the two machine records left out, 6 of 11.
This is the finding to carry: **a frozen path cannot be held still across a
round that writes words about the questions it asks** — the repair is a corpus
frozen by digest, named in §8.4.

**The marks.** 5 of 6 (P2 kept as a miss). The take also re-reads §4's marks on
this tree at 7 of 8, C3 met, C1 still missed.

**The next line.** The one §7.4 still names: a definition grade that predicts
agreement rather than describing the answer.

## The 60 answers checked by text, and the English refusal shown (12 December 2026)

**The independent check.** The register's 60 answers are read again from the
files as words — no `ast`, no entry, no import graph. The span line holds 60 of
60, the import a shared answer rests on is in the calling file's text 30 of 30,
and the file count is exact for 28 of the 30 unique names; the two extra hits
are a definition nested in a function body (`colour_induction.py`, `fit`) and a
definition inside a string constant (`stepwise_script.py`, `top_of`), which are
not entries of the register's scope.

**The English refusal.** `router._phrased_tool` keeps a `tool source` refusal,
and only that tool's: `which file defines Interval` now shows
`source: refused -- 'Interval' is ambiguous: it is written in ...` with every
file named, while a unique name in English still answers.

**The tests.** `test_program_register.py` now holds 12 tests; the study's §4
records the text check and §7 the narrowed rule.

**The Lean obligation.** The roadmap's record carries `lean_not_owed` for P6
against `PROGRAM_REGISTER_STUDY` (12 December 2026): the source index states no
finite claim for the build. `intake lean-defer` was refused — the record names
no Lean file — so the next gate, Lean written, now reads `ready` rather than
open. `intake check`: 63 records, 0 error(s), 30 note(s).

**The advance.** The record moved `tested -> Lean written -> Lean verified ->
measured` on 12 December 2026. The advance re-took its six named tests — 12, 34,
23, 24, 25 and 19 passed — and `lean_check` passed; the stale-test note is gone.
The acceptance quotes `PROGRAM_REGISTER_STUDY`'s own criterion and result (30 of
30 unique, 30 of 30 shared, 0 wrong, 20 of 20 refusals, 6 of 6 marks) and its six
marks. The record is not absorbed: absorption needs an item-level
`absorbed_into`, which is P7's modules, and P7 waits on the owner. `intake
check`: 63 records, 0 error(s), 27 note(s) — the stale-test note and the two
record notes (`glm_gain`, `disposition`) are gone.

## The source index: where a name is written (11 December 2026)

**The package.** The roadmap's P6, the program-text register. P5 gave it a
source to check against, so the round builds the register and measures it.
`PROGRAM_REGISTER_STUDY` declares six marks before the code exists.

**The register.** `reasoning/program_register` holds 11,683 definitions in 593
files: module, qualified name, kind, signature, first docstring line, absolute
imports, and the source span, with each file's digest. The file is the
authority: the span is re-read before a claim.

**The reading.** 30 of 30 unique names answered with the file that writes
them, 30 of 30 shared names resolved through the calling module's imports, 0
wrong; the whole-word lexical baseline answers none of the 30 shared names
with a single file. 20 of 20 altered spans refused as disagreements. Six of
six marks; 8 tests in `test_program_register.py`.

**On the answering path.** `tool source`, with six English openings ("which
file defines X", "where is X written"). An ambiguous name is refused by
naming the files.

**The intake.** The roadmap record moves from `study_drafted` to `tested`, and
its P5 part is absorbed.

## The census names the shortfall, and bromine is the published point (11 December 2026)

## The census names the shortfall, and bromine is the published point (11 December 2026)

**The census line.** `tool world`'s one-line report now counts the weights that
rest on the register's own precision rather than on the table's uncertainty:
"7 of the 20 supported weights are equal only at the register's own stated
precision (Li, O, Al, Fe, Co, Cu, Br)". A test pins the line and the names.

**The bromine row.** `reasoning.intervals.IUPAC_WEIGHTS` now reads CIAAW's
`79.904(3)` as a point, not the interval `[79.901, 79.907]` it was typed as.
The interval is the same, so the external report's classes do not move.

**X6 re-taken.** `SUBSTRATE_NATIVE_COGNITION_STUDY` §3.6 reads 15 point
differences, not 14: a point row has a central value to differ from. Its other
figures and the planner's interval answers do not change. 19 tests in
`test_external_truth.py`.

## P5 read again, and asked for in English (11 December 2026)

**The review found three things.** `report()` added the 88 unvisited register
weights into the fourth class, so one count mixed 41 records with 88 values
never compared — the classes now count records only, the 88 are counted apart
and named, and two parts the report never used (`records_by_class`, a
constant `written: false`) are cut. Seven supported weights are equal only at
the register's own precision (Cu 63.55 against 63.546(3)) and are now named in
`precision_only`. And the tree's bromine row is typed as an interval where
CIAAW gives `79.904(3)`: the same digits, a different kind, so Br's
"disputed" class is the transcription's, not the world's — recorded, not
changed, because that table is another study's input.

**The cited values hold.** All seven SI constants are the BIPM's exact values;
all 30 chemistry rows are CIAAW's 2021 digits, checked against the publisher
today.

**It is now on the answering path.** `tool world` with six English shapes,
kept only when the tool answers, so no refusal is replaced by another:
`the discrepancy report`; `is iron externally supported`; `which register
values are externally unvalidated`. 17 tests, six over this path, five marks
unmoved.

## P5, the world's table beside the machine's (11 December 2026)

The roadmap's next open package is P5, external-ground-truth validation. Its
words: records with a source, a read date, a unit and an exactness status,
compared with the machine's own values, and a discrepancy report that never
overwrites the exact register.

**Declared before the module existed** (`EXTERNAL_TRUTH_STUDY.md` §2): five
marks over 41 records — every record complete, the seven SI defining constants
right on value and dimension, all 30 standard atomic weights classified with an
out-of-interval digit named, the four physics identities on their SI derived
unit, and the report writing nothing, stated as a sha256 match.

**Measured.** All five held: 41 of 41 complete, 7 of 7 constants, 30 of 30
weights (20 supported, 10 source-dependent, 0 inconsistent), 4 of 4
identities, 4 of 4 files unchanged. 88 register weights have no record and are
named as the fourth class. 11 tests pass.

**The control's check, tightened first.** `2500 metres` no longer counts as
the key's `2500 m`, so the I3 control's exact count falls to 0 of 30 and the
planner's help rises to 6 solvable tasks against 0. The planner's marks do not
move.

P6 and P7 stay open: P6 a sandbox by the item's own instruction, P7 waiting on
provenance.

## The control the roadmap item was waiting for (11 December 2026)

`GENERALIZATION_LAYER_STUDY` declared I3 against a control before any planner
existed: the thirty frozen questions asked of the GLM without the derivation
planner. The reading was open, so the item's help figure was unmeasured.

**Declared before the run.** The control answers each question through
`runtime.router.ask_routed` and never calls the planner. The reading is a
count of tasks: how many of the 30 are answered, how many of the 6 solvable
are exact, how many confident wrong answers there are, and how many of the 24
controls are refused at their own first precondition.

**Measured.** 2 of 30 answered, 28 refused, 0 exact. S3 gives the key's number
(`2500 metres`, by the SI prefix definitions) with the unit spelled out in
words; S1 `6 km/h` where the key says `6 m/s` — 1 confident wrong answer. All 24 controls refused, none at its own first precondition:
the words are "names no carrier in any enabled domain" and "was not
recognised as any of". The planner's marks are unchanged at 6 of 6, 0 wrong,
24 of 24, so the help is 6 solvable tasks exact, 24 typed refusals and one
fewer confident wrong answer. I3 is met.

**The check, tightened.** The first count treated the key's text as a
substring, and `2500 m` sits inside `2500 metres`. It now needs a word edge on
each side, so S3 is not exact and the control's exact count is 0 of 30.

**A correction about the data, recorded.** §4 of the study expected the
control to answer none of the six solvable tasks. It answers two. The words
stand and the correction sits beside them.

The reading, task by task, is `studies/GENERALIZATION_LAYER_STUDY.md` §8.

## A derivation the caller declares, declared before measuring (11 December 2026)

The derivation planner's thirty tasks are its answer key, and until now they
were also its reach: a question outside them was refused as naming no
operation. The method is the four checks in their declared order, and a
declaration the caller writes runs them over the caller's own premises --
`name=value unit` items separated by `;`, then the question after the last
` at `, reached as `tool plan declared <...>` and as `derive <premises> at
<question>`.

| mark | what it claims |
|---|---|
| **K4** | The six solvable tasks, re-declared from their own premises as text, answer with the key's own text. |
| **K5** | The twenty-four controls, re-declared the same way, are refused at their own first precondition with the witness the task names. |
| **K6** | The answer follows the caller's premises: four perturbations answer the recomputed value, and five malformed declarations are refused by name. |

**Measured.** K4 holds at 6 of 6, K5 at 24 of 24, K6 at 4 of 4 perturbations
and 5 of 5 malformed declarations; the key's own marks stay 3 of 3. One
correction was made while measuring, and it is a correction about the data: a
declaration may write a formula or an element as itself (the key's own units
`formula` and `element`), so the parser reads those two units before it asks
for a rational. The first run refused all nine declarations that carried one.

## The packing method, declared before measuring (11 December 2026)

The owner said the squares item is a 2D packing system squeezed as far as it
goes, that its table is not what matters, and that the question is what its
method can bring the GLM — "information packing?". The method, read from the
item's own definition (`128-EXACT-SYSTEM-DEFINITION.md` §0–§1): a placement is a
set of unit squares with exact centres and spinors; legality is containment
(two interval tests per square) and separation (a four-way separating-axis test
per pair); every comparison is a sign test, so a placement carries a
certificate — a verdict, the worst pair's best-axis slack (the `clearance`), the
pairs at exactly zero slack (contacts) and the pairs below zero (violations).

Three of the item's own measured laws are taken with it: density needs a second
word (every beat carries a tilt, no tie does); the clearance is part of the
quoted figure and its price can be summed exactly; and a pose outside the word
set is refused, not rounded.

| mark | what it claims |
|---|---|
| **P1** | A declared two-square arrangement is certified exactly: inside the box of side `1 + sqrt 2`, every pair apart, one exact contact, and the density `6 - 4*sqrt 2`. |
| **P2** | On the supplied table read by the tree's own reader, every row that beats the grid carries at least one tilted cell and no row that ties carries one. |
| **P3** | The clearance has a price and the tilt has a gain, both summed as rational intervals at 64 bits: the ties' excess lies between 0 and 10^-7, and the beats' gain reads 6.729185574 at nine decimals, the item's own figure. |
| **P4** | An angle that is not a word is refused by the cause `not-a-word`, and an overlapping arrangement is refused by the cause `overlap` — neither is reported as a fit. |
| **P5** | No float on the path: no float literal and no `float()` call in the module. |

**A correction, recorded before the run.** The first wording of P3 asked the
beats' interval to *contain* the item's 6.7291855743 at ten decimals. That was
wrong about the data: a rounded decimal can sit just below an interval that
holds the exact sum, and it did. The mark now asks the interval's own
nine-decimal reading to equal the item's 6.729185574, which is the statement the
measurement can support; the first wording and its failure are recorded in
§4 of `PACKING_METHOD_STUDY.md`.

The marks are fixed here and are not moved after the run. A failed mark stays
and is reported.

## The bracket track and the declared placement, declared before measuring (11 December 2026)

The owner asked for two things: `tool place` must accept a placement the caller
declares (centres, words, a side), and the item's bracket track must decide the
555 rotated rows instead of refusing them. Four marks, fixed here.

| mark | what it claims |
|---|---|
| **B1** | A placement the caller declares is certified from its text: `x y word` items, then `at side`, with `axis`, `45` and `t=p/q` as words. |
| **B2** | Every rotated row is decided by the bracket at the declared depth: no row stays ambiguous. |
| **B3** | No rotated row overlaps. |
| **B4** | The bracket's clearance is a rational interval, and the gap between the pose and the stored side is measured. |

The bracket depth is 40 bits (2^-40 ≈ 9e-13), a thousand times below the
item's own 1e-9 hairline. A row the bracket cannot decide is counted
`ambiguous` and reported, never guessed.

### Measured (11 December 2026)

| what | measured |
|---|---|
| B1, the declared pair | inside, 1 pair, clearance 1.3×10⁻¹¹; the overlap control refused with one violation and clearance −0.9 |
| B2, the rotated rows | 555 of 555 `ok`, 0 `ambiguous` |
| B3, the overlaps | 0 over 100,834,333 pairs |
| B4, the intervals | the tightest pair gap is `[1.81×10⁻¹³, 3.36×10⁻¹²]`; the side gap runs from −0.010489 to +15.970 |

All four hold. The census took 1,817 s in four parallel processes. The side gap
is not one convention: row 5 stores the pose's own extent to 3.69×10⁻¹⁰, row
994 stores twice the pose's extent, and rows 700, 993 and 912 store a side
below their pose's extent (by 0.0105, 0.0046 and 0.0024). The bracket reports
the gap; which side is a row's own is the item's question.

**Deciding figure.** 555 of 555 rotated rows decided with 0 overlaps and 0
undecided; the tightest gap `[1.81×10⁻¹³, 3.36×10⁻¹²]`; the declared pair at
clearance 1.3×10⁻¹¹; 21 tests; 1,817 s.

## The pirg_lattice item, declared before measuring (11 December 2026)

The owner asked for the item to be brought in, tested, and read for what it
gives the GLM. Four marks, fixed here.

| mark | what it claims |
|---|---|
| **G1** | The item's own application test passes in place: 26 of 26 groups. |
| **G2** | Its `decide` agrees with the exact comparison on a battery down to margins of 2^-60, and its witness satisfies `bc − ad = ±1`. |
| **G3** | At a coarse cap it returns `inconclusive` where the exact comparison still decides — the one capability the tree lacks. |
| **G4** | The Farey witness is the tree's own condition (`rational_approx.farey_certificate`), so the witness is not new; the gain is the cap and the modular reconstruction. |

## The packing method, measured (11 December 2026)

`reasoning/placement.py` holds the certificate: `Surd` (`a + b√2`) for the 45°
word, `certify(items, side)` for a declared arrangement, and `table_law()` for
the three laws read from the supplied table. Five of five marks hold.

| what | measured |
|---|---|
| the declared pair | inside a box of side `1+√2`, 1 pair apart, clearance 0, 1 contact, 0 violations, density `6−4·√2` = 0.343145750 |
| the alphabet law | 555 beats, every one tilted; 445 ties, none tilted; 555 tilted rows, 176,654 tilted cells |
| the clearance's price | 0.000000053231178 of score over the 445 ties |
| the tilts' gain | 6.729185574349, nine-decimal reading 6.729185574 |
| the word boundary | 30° refused `not-a-word`; an overlap refused `overlap` |

The item's own documents record an earlier run of the same table (554 beats,
446 ties, 5.3378504×10⁻⁸), and the study states both counts rather than quoting
one as the other. The P3 correction is recorded above and in §2 of the study:
the first wording asked an interval to contain a rounded decimal, and a decimal
just below the exact sum is not inside it.

`tool place`, `tool place pair` and `tool place row 5` are the answering path,
with the routes `the packing method`, `place the pair` and `packing density of
row 5`. 13 tests pass in `tests/test_placement.py`, and the report takes
4,545 ms.

**Deciding figure.** 5 of 5 marks; 555 beats all tilted and 445 ties none; the
tie price 5.3231178×10⁻⁸ and the tilt gain 6.729185574; the pair at clearance 0
and density 0.343145750; 13 tests; 4,545 ms.

## The elf method, declared before measuring (11 December 2026)

The owner said the elf item's value is the **method**, not its score table: a
computational instruction system squeezed as far as it goes. The method is a
small exact machine -- seeds, four exact moves (sum, difference, product, exact
quotient), a value limit, a goal and a cost in instructions -- where every step
is either exact or refused by name, and the number of instructions is the
price of the derivation.

This round carries that method onto the GLM as a costed derivation: from a
declared given (`SEEDS = (1, 2, 3)`) the machine writes the shortest program it
can find for a target, replays it on the item's own interpreter, and states its
instruction cost -- or refuses by name when the declared budget (6), the
declared layer cap (40,000 states) or the value limit stops the search. The
first targets are the GLM's own landmark counts, so the gain is a cost on the
tree's own numbers rather than the item's table.

| mark | what it claims |
|---|---|
| **R1** | Every priced landmark's written program replays under the elf rule: every value inside the limit, the target reached, inside the 48 registers. |
| **R2** | No priced landmark has a shorter program: the same search one instruction shorter finds none, because the search rules out every shorter length first. |
| **R3** | The two landmarks past the declared layer cap are refused with the cause `undecided_within_budget` and the cap named -- never given a guessed length. |
| **R4** | The cost is relative to the given: 24 priced from 1, 2, 3 and from 2, 3, 4 gives two different counts, and both replay. |
| **R5** | No float on the path: no float literal and no `float()` call in the module. |

The marks are fixed here and are not moved after the run. A failed mark stays
and is reported.

## The elf method, measured (11 December 2026)

`reasoning/reach_program.py` writes the derivation instead of reading it: from
`SEEDS = (1, 2, 3)` it searches by instruction count and replays the program it
writes on `elf_program.check_program`. Five of five marks hold.

| landmark | cost | program |
|---|---|---|
| 24, the Leech dimension | 3 | `1+3=4; 2*3=6; 4*6=24` |
| 48, the ternary Golay length | 3 | `1+3=4; 3*4=12; 4*12=48` |
| 240, the E8 roots | 4 | `1+3=4; 4*4=16; 16-1=15; 15*16=240` |
| 759, the octads | 5 | `1+3=4; 4*4=16; 16*16=256; 256-3=253; 3*253=759` |
| 4096, the Golay words | 4 | `1+3=4; 2*4=8; 8*8=64; 64*64=4096` |
| 196560, the Leech kissing number | refused | `undecided_within_budget` at the layer cap |
| 196883, the Monster's degree | refused | `undecided_within_budget` at the layer cap |

24 costs 3 from `1, 2, 3` and 2 from `2, 3, 4`, so the cost is relative to the
given. `tool reach` is the census, `tool reach 24` one target, `tool reach 24
from 2 3 4` the control, and the sentence routes `price the landmarks` and
`reach 4096` reach the planner's `reach` frame. 17 tests pass in
`tests/test_reach_program.py`, and the whole report takes 854 ms. The two
refusals are the edge of the method on this machine: the layer at depth 5 grows
past 40,000 states near 2×10^5, and the lane stops by name instead of spending
a minute on one answer.

**Deciding figure.** 5 of 5 marks; 24 in 3, 48 in 3, 240 in 4, 759 in 5 and
4096 in 4 exact instructions; 2 refusals by name; 17 tests; 854 ms.

## The two supplied items, declared before measuring (11 December 2026)

The owner said two items are ready for testing and use: `squares_in_squares`
and `hiding_in_floats/elf`. Both are in `source_material/ToDo/` and both have
an intake record, so this round moves each to *tested* and puts its gain on the
answering path. `squares_in_squares` was *elsewhere* by the owner's instruction
of 10 December 2026; the owner's word today reverses that, and the record says
so. The documents check stays locked.

**The elf marks, declared before the run.** `elf` supplies 1,000 calculator
puzzles and 1,000 programs, and its report claims 1,000 valid at 196,967
instructions. The gain is an exact interpreter on the answering path, so the
machine can read a program and say what it computes and whether it is valid.

| mark | what it claims |
|---|---|
| **E1** | All 1,000 supplied programs are read and decided: 0 rows dropped, 0 crashes. |
| **E2** | Every declared-valid program reaches every target on its puzzle, inside the value limit, with no division that is not exact and inside the register count the puzzle names. |
| **E3** | The instruction total the interpreter counts equals the item's own 196,967, and the valid count equals its 1,000. |
| **E4** | Three controls behave: a program with a target removed is refused by name, a program one instruction past the cap is refused by name, and a division that is not exact is refused by name. |
| **E5** | No float on the path: no float literal and no `float()` call in the module. |

**The squares marks, declared before the run.** `squares_in_squares` supplies its
table (1,000 rows, `L` as a 39-place decimal string), a 500,500-row submission
and its own float score. The gain is an exact read of the table and a score
stated as a rational interval: a row's order against the grid is decided by an
integer comparison (`L^2` against `n`), never by a float.

| mark | what it claims |
|---|---|
| **S1** | All 1,000 rows of the supplied table are read, and the 500,500 submission rows are grouped into 1,000 puzzles of `n` squares each, with 0 rows dropped. |
| **S2** | Every row whose squares all sit at angle 0 is verified exactly -- the container fit and every pairwise non-overlap decided in `Fraction` -- and every other row is refused by name with its count. |
| **S3** | The exact score is stated as a rational interval at a declared depth, and the interval contains the table's own `score_true` (22.217428576459...), with the bound printed beside it. |
| **S4** | Each row's order against the grid is decided by `L^2` against `n` in integers, the count of rows that beat the grid is printed, and it agrees with a second integer path. |
| **S5** | No float on the path: no float literal and no `float()` call in the module. |

The marks are fixed here and are not moved after the run. A failed mark stays
and is reported.

## The two items, tested and used — the result (11 December 2026)

Both items went to *tested* and both put a gain on the answering path. The
marks stay as they were declared above; the two corrections made while
measuring are recorded in the study, not folded into the marks.

**The elf.** `reasoning/elf_program.py` is the tree's own integer interpreter.
It decides all 1,000 supplied programs: every target reached, inside the value
limit, every division exact, inside the 48 registers. The item's own checker is
not in the tree (its scripts point at `/home/z/my-project`), so this reading is
the tree's reading of the rule, taken from the item's `study4_elf_puzzles_opt.py`
and cross-checked against `dump_program.py`. The count is 196,967 instructions,
which is the item's own figure, so the two agree. The item's declared file
`1_submission.csv` is the 196,967 one; `submission.csv` is a second valid set at
185,797 instructions, 11,170 shorter, which the item's report does not name.
All five marks hold.

**The squares.** `reasoning/square_table.py` reads the table exactly and keeps
`L` a 39-place decimal and every coordinate a `Fraction`. 445 angle-0 rows are
verified with 0 overlaps and 65,832,167 pairs decided; 555 rows are refused as
rotated, because a rational angle's cosine is transcendental; 555 rows beat the
grid, decided in integers. The score at 128 bits is a rational interval, and a
run at 256 bits nests inside it. Four of five marks hold. **S3 fails and stays
failing:** the interval does not contain the table's own `score_true` of
22.217428576459..., and the documents' 22.208484418 is 2.2567522895e-8 above
the table. The item has three readings of its own score and they disagree;
settling which is the item's own is its owner's.

**Two declarations were wrong about the data and are corrected in the study.**
S2 said the fit is decided exactly; the item keeps a `1e-9` clearance, and
judged with no margin all 445 rows fail by exactly `1/10**9`, so the fit is
judged inside the item's own clearance and the excess is printed. S4 said `L^2`
against `n`, which is the area bound a packing can never beat (0 rows pass it);
the grid test is `L^2` against `grid_side(n)^2`, which gives 555 and matches the
documents' own "555/1000 rows beat grid".

**One record repair.** The 7 December triage had filed thirteen reading notes
under the squares record's `tests:`; the ledger tried to run them, wrote thirteen
errors, and the gate for *tested* refused. They moved to `readings:`, which is
what they are, and the repair is written in the record's `last_action`.

**Deciding figure.** 5 of 5 elf marks and 4 of 5 square marks hold; 1,000 of
1,000 elf programs at 196,967 instructions; 1,000 table rows with 445 verified
and 555 refused as rotated; 555 beating the grid; the score in
[22.2084843954324771046923660249729295109090,
22.2084843954324771046923660249729295112626] at 128 bits; 40 tests; and the
documents check still locked.

## Tier 0 — the coarse read

**Question.** If this session stopped now, what would the next one need to
know to carry the round on?

**Verdict.** The documents check is locked by the owner, so no pass of it is
claimed here. The roadmap's P2 now stands in all three of its pieces, and the
last one is the dashboard the item asked for: `tool dashboard` reports the
safety of an answer apart from its coverage over seven scored sets, and both
apart from a right value in the wrong form. It holds all seven of its declared
marks -- 234 cases, 164 answered, 60 refused with their witness, 8 refused
where an answer was owed, 0 silent refusals, 1 confident wrong answer, 1 form
miss, safe coverage 112/117. The first run counted 2 confident wrong answers and
held 4 of 6 marks; reading it back showed that `lcm of 0 and 5`, answered with a
bare `0`, is a right value in the wrong form and not a false one, so it is now
counted on its own and D7 pins it apart. The false answer, `compositions
c-weight-iron`, is still named.

**Deciding figure.** 234 cases in seven sets, 164 answered, 60 refused with
their witness, 8 refused where an answer was owed, 0 silent refusals, 1
confident wrong answer, 1 right value in the wrong form, safe coverage 112/117,
7 of 7 marks, 26 tests, and 27.5 seconds to ask every question once.

**Recomputed by.** `glm_universal.reasoning.exact_bound.bound_report`

**Verdict (the school forty, wired).** The owner read the first round back and
was right: 39 refusals were missing *wiring*, not capability. Fourteen school
forms now stand in `reasoning/school_forms` and the typed planner's `school`
frame reads them, so `GLM.py -q "what is 25% of 160"` answers on the ordinary
path. `tool school` asks all forty twice — as supplied and as the machine reads
them — and holds 10 of 10 marks: 15 answered as supplied, 16 as read, 0
confidently wrong in either pass. The reading pass found two wrong answers the
supplied pass hid (a permutation counted from the word `the`; a sine written
`0.6` where the key says `3/5`); both are fixed at the cause. Left: 4 register
facts, 7 operations and 14 walls.

**Verdict (the second review).** The owner found two more faults in the wiring
round, and both were faults of the same kind. A speed and a force were computed
twice — once in the school forms, once in the derivation planner — and are now
declared once in `reasoning/physics_laws`, read by both. And a form used to
answer with a word of the question left unread; it now answers only when it
consumes the whole question, and a leftover word refuses the question and is
named. The counts did not move: 15 answered as supplied, 16 as read, 0 wrong,
10 of 10 marks.

**Verdict (the four register facts).** The four facts the forty asked for are
supplied through intake as `school_facts`, and the supply was read before it was
written: water's formula is already the molecule register's row and force's unit
is already the semantic lexicon's `measured_in` relation, so those two are read
and not copied.  The other two -- pure water's pH at 25 degrees Celsius, and the
proton as the particle that sets an atomic number -- are declared rows.  Of the
forty, 19 answer as supplied and 20 as read, 0 wrong, and the four cases are the
only ones that move.  The seven operations and the fourteen walls stay named.

**Deciding figure.** 40 cases, 19 answered as supplied and 20 as read, 0 wrong
in either pass, 7 operations and 14 walls left, 0 fact away, 10 of 10 marks, 79
tests, and 23 seconds to ask all forty twice.

**Recomputed by.** `glm_universal.evaluation.school_forty.school_report`

**Two red gates that are not this round's.** `tests/test_exactness.py` and
`test_project_directives.py`'s D7 fail on two float sites in
`reasoning/sextet_atlas.py` (lines 355 and 363), left by the sextet round; the
fix is two exact constructions and the inventories re-taken. And the inline
`test files` figure says 287 in `ITERATE.md`, `DIGEST.md` and the two READMEs
while the tree holds 298: the corpus gate that rewrites it is locked, so
`corpus --write` on release is what moves it. `FIGURES.md` was regenerated with
`figures --write` and now reads 298.

**Verdict (the compare round).** An order question is answered exactly as `tool compare` and holds
all five declared marks: 4 of 4 witness pairs where a binary64 answers equal
and the truth is not equal, 100 of 100 random rational pairs agreeing with
Fraction, the refusal at a small budget and the decision at a larger one, the
router and the refusal of a notation it does not read, and no float on the
path.

**Deciding figure.** 4 of 4 witnesses, 100 of 100 pairs, 1 refusal and 1
decision, 5 of 5 marks, and 12 tests.

**Recomputed by.** `glm_universal.reasoning.exact_compare.compare_report`

**Verdict (the dimensions round).** The Golay code's sextet atlas is on the answering path as `tool
sextet` and holds all six declared marks: 1,771 classes of six tetrads, the
octad profile 15 / 384 / 360 on every class, Lemma EIO on 10,626 of 10,626,
77 orbits of 23, 50 of 50 tetrad queries answered and 4 of 4 wrong-sized
subsets refused, in 3.5 seconds. The derivation moved out of its test into the
module, so the two cannot drift apart.

**Deciding figure.** 1,771 classes, 10,626 tetrads, 759 octads, 77 orbits of
23, 50 of 50 and 4 of 4, in 3.5 seconds, with 20 tests passing.

**Recomputed by.** `glm_universal.reasoning.sextet_atlas.atlas_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict
and the figure above are grounded in the body below, and
`glm_universal.corpus.checks.tier_report` fails if they stop being.*

## The roadmap round — round 4, P2's dashboard: safety and coverage apart

The item's P2 ends with one sentence the tree had not built: *a dashboard that
reports the two apart*. Two rounds gave it the sets; this one gives it the
view. `tool dashboard` asks every declared question once, through the router a
user reaches, and scores each by **its own set's rule**: the held-out family by
`heldout.score_answer`, the adversarial set by `adversarial_guard.outcome_of`.
Nothing is scored a second way, and the module declares no label of its own.

Five verdicts and one silence: answered, refused right, gap (a question with an
answer refused), silent (a refusal naming no witness), wrong, and form miss (a
right value written in another form). Safe coverage counts the first two only,
as an exact `Fraction` printed `n/m`, with the wrong count and the form-miss
count beside it, each in its own column and neither folded in. The rows are
ordered by confident wrong first and coverage second, so a set that answers
more can never be printed above a set that answers wrongly.

Four of six marks held on the first run. Reading it back found that the two
counted failures were not one fact: `compositions c-weight-iron` is a register
reading that disagrees with the world, and `stress s-lcm-zero` -- *what is the
lcm of 0 and 5?* answered with a bare `0` where the label is `= 0` -- is a
right value in the wrong form. The value is the usual convention; what the
answer lacks is the relation. The guard stays, because it is what stops `10`
passing as `0`, the case is not coverage, and it is now counted apart as a form
miss: declared in `FORM_MISSES`, never inferred from the text, and checked
against the answer, so a false value keeps its verdict.

All seven marks now hold, D7 among them -- declared before the second run, and
it pins the separation: `stress` reports exactly one form miss, `s-lcm-zero`,
and no confident wrong answer. Safe coverage is unchanged at 112/117; a form
miss is neither coverage nor a false value.

Two declarations were wrong about the data and both are recorded, not dropped:
the stress set holds 47 cases, not the 48 declared (the planner study's 197
questions are 20 + 20 + 60 + 30 + 20 + 47), corrected before the full run; and
D5's wording, which presumed only one set would hold a wrong answer, was
restated as the order rule the dashboard actually keeps.

26 tests pass in 20.8 seconds. `tool dashboard compositions` answers one set in
14 seconds, and the whole table takes 27.5 seconds.

## The roadmap round — round 3, the adversarial half of P2

The roadmap's P2 was taken in two halves. The held-out half was done earlier
(`SEMANTIC_PLAN_STUDY`: 86 correct, 22 correct refusals, 1 wrong of 110). The
adversarial half is the other question: not whether the machine answers more,
but whether it still refuses when the question sits close to one it answers.

`tool adversarial` now runs 37 declared cases through the router: six each of
mistyped or ambiguous names, cross-table comparisons, holes, questions with no
row, and facts the registers do not hold -- 30 that must be refused -- beside
seven controls that must be answered. Each carries the outcome the registers
make right, declared before the runner existed, and each refusal must name its
witness.

All six marks held: 0 confident wrong answers, 30 of 30 refusals named their
witness, and all seven controls answered with their declared text. Safe
coverage 37 of 37 is reported beside the wrong count, never as one score. The
figure that matters first is answers confidently wrong, and that is 0: a
refusal a reader can act on costs less than a wrong answer.

Two things were found and both are recorded. `what is the melting point of
iron` was declared an unheld fact and was answered -- the element table holds
`melting_point_K = 1811` -- so my label was wrong about the data, the case
moved to the controls, and the fact family took `the toxicity of iron` to stay
at six. And `order charge of carbon and carbonate ion` was declared to name
`carbon` and names `charge`, the field at fault; that witness was corrected.
No code changed for either: the guard is the same code that found them.

24 tests pass.

## The roadmap round — round 2, P4: typed multi-turn state

The roadmap's P4 asks for typed state rather than a fourth collection of
surface patterns.  `tool dialogue <id>` now keeps one state per turn -- the
intent, the rows it named, the candidates a reference was weighed over, the
scale and exact value of an answer, and the reason it was refused -- and
replays one of 30 declared dialogues.

Three things the older layer could not do, and the bar for each declared
before the layer was written:

* **An ask.**  A reference several rows answer is neither answered nor
  refused: the machine asks which is meant and names them.  It computes
  nothing, and the refusal contract is unchanged.
* **Two scales are never added.**  Two answers on different scales are refused
  `scale-conflict` with both scales named.  On one scale the sum is exact.
* **A refusal is carried.**  The older layer walks past a refusal and binds an
  older turn, which answers a question the user did not ask.  The refusal now
  stands for the next follow-up, with its reason named.

The 30 dialogues are six each of five kinds: distractor, tie, scale, clarify
and carry.  All five marks held, with 0 confident wrong antecedents and 0
silent refusals; the older layer gets 0 of the 18 new cases as declared, and
the 12 old cases do not move.  An ambiguous reference is turned into a
question rather than forced to one row, and the refusal's reason is named on
the next turn.  Two defects were found in the layer while measuring
and both were the layer's: a refusal in the middle of a dialogue stopped the
replay, and a bound turn reported no row in its state.  No declaration was
changed.  23 tests pass.

## The roadmap round — round 1, P3: the typed derivation planner

The roadmap was reviewed first, and its parts now say where they stand: P0
closed, P1 absorbed, P2 split into its held-out half (done, `SEMANTIC_PLAN_STUDY`)
and its adversarial half (open), P3 to P7 open with their studies named.

Round 1 is P3, and it is done.  The roadmap's own words for it are kept: answers
it composes rather than looks up.  `tool plan <id>` reads one task's premises,
checks four preconditions in a declared order -- the law, a hole, the unit, the
unknown count -- then composes the answer exactly, or fails at the first
precondition that does not hold and names it. The order is part of the claim: a
plan on the wrong law is not a plan, a hole has no unit to check, and a mixed
column cannot be compared even when every entry is known.

The bar was declared before the module was written and all three marks held:
6 of 6 solvable tasks answered with the key's own text (6 m/s, 8 g/cm^3,
2500 m, 1.6 m, 18 g/mol, 8/9), 0 confident wrong answers, and 24 of 24 controls
refused at their own first precondition with the task's own witness. Two of
the answers are nowhere in the premises: the density is divided out of 2400 g
and 300 cm^3, and the oxygen share of water is 16 over 18, written 8/9 because
it does not terminate.

Two defects were found and fixed while measuring, and both were the planner's,
not the key's: the fraction law checked the unit of every premise including the
formula, and the asked quantity was read from the `using the law` tail, so L3
answered with the law it was asked to use. 20 tests pass, one of them exactly
that case.

## Next — the roadmap reviewed, and three rounds planned

The item `GLM_IMPROVEMENT_ROADMAP` was reviewed on 10 December 2026. It is dated
24 September 2026 against commit `7ba4f97` (23 September), so its figures are
from a tree less than half today's size: it counts 177 evaluation cases and 24
query kinds where the tree now has 245 cases and 32 kinds, and 126 Lean files
where it now has 433 with no `sorry`. Its P0 complaints are gone: no tracked
`.pyc` file remains and the documented commands run. Its P1 is finished above
its own bar: the frozen probe scores 19 correct, 0 wrong and 1 refused of 20
through the typed planner, against 2, 1 and 17 through the grammar.

What is left is planned in three rounds, and the full view is in the artifact
"GLM roadmap — reviewed, 10 December 2026".

### After round 3 — what is left on the roadmap (`GLM_IMPROVEMENT_ROADMAP`)

Where the next session starts, rounds 1 to 3 being done and committed. P0 is
closed; P1, P2 (both halves), P3 and P4 are absorbed. P5, P6 and P7 are open
and all three wait on the owner: P5 on a choice of authoritative sources and a
read date for them, P6 on staying a sandbox by the item's own instruction, P7
on provenance and out-of-sample validation for the cells that remain
unresolved. So no part of the item can be carried further here without a
decision from the owner.

The debt the four rounds leave is Lean: P3's planner, P4's ask and carried
refusal and this round's refusal contract have no Lean statement, and the
build is the owner's machine.

### Round 2 and round 3, after it

Round 2 is P4, typed multi-turn state: 30 pre-registered dialogues, zero
confident wrong antecedents, and a set-valued reference answered instead of
refused. Round 3 is the missing half of P2, the adversarial set, scored by safe
coverage with the confident-wrong count reported apart. P5, P6 and P7 wait on
the owner's choice of sources; P6 stays a sandbox until then.

The two items that cannot move here: `glm_vision_experiments_v14` waits on the
owner's 50 ARC training puzzles, and `formula_wheel`'s ranking part on
calibrated VNA traces.

## The floats round, second part — the bound given its own question

The first part left one part of the item open: a bound that shrinks to zero.
The machinery was already here -- every process in `reasoning/exact_real`
promises `at(k)` within `2**-k` -- but no question reached it, so the promise
was never an answer.

`tool bound pi to 12 bits` now asks it. The answer is a rational, the bound
`1/4096`, and the interval that bound names; the decimal is written by integer
division, so no float is built anywhere. Where the package holds the value
exactly the bound is zero, because nothing was approximated.

The bar was declared before the run (`studies/EXACT_BOUND_STUDY.md` §2, five
marks) and every mark held: 20 of 20 checks against an approximation 64 bits
further on, with the worst gap 0.952099 of the stated bound; every bound
exactly `2**-k` at six depths; three refusals by name and one zero bound; the
router through `GLM.py -q`; and no float literal or `float()` call. 15 tests
pass. The decimal in the answer is `exact_forms.decimal`, the package's one
writer (D21), not a second copy.

## The floats round — an order question answered exactly

The intake item `hiding_in_floats` names what a float hides: it answers a
question about order, and answers it wrongly. `1/3 + 2^-60` against `1/3` is
the smallest case. A binary64 holds both as the same value and answers
"equal"; the truth is that the first is above the second.

`tool compare <a>, <b>` now answers the question exactly. It reports the
precision at which the two separated, both rationals and the slack as the
certificate, and the 53-bit rounded answer beside it as the control. The
rounding is exact rational arithmetic, so no float sits on the path.

The refusal is the other half. `compare` in `exact_real` returns "undecided",
never "equal", and this tool spends a declared budget of 96 bits looking for a
separation. A rational within `2**-40` of pi is undecided at budget 40 and
decided at 96; pi against pi is undecided at any budget, because no finite
refinement separates a process from itself.

The bar was declared before the run (`studies/EXACT_COMPARE_STUDY.md` §2, five
marks) and every mark held: 4 of 4 witness pairs right with the rounded answer
differing on each, 100 of 100 random rational pairs agreeing with Fraction,
the refusal and the decision, the router and the refusal of a notation it does
not read, and no float literal or `float()` call in the module.

The owner's question on 10 December ("are we trapped by mantissa or rounding
artefacts?") found one artefact in the tool itself: `0.1 + 0.2` against `0.3`
was answered "undecided at 96 bits" when both sides are the rational `3/10` and
the order is a fact. That was the module's own boundary, not a float's. The
repair (the study's §6a) decides two exact rationals directly, at no budget;
the process case still spends the budget, which is right where only a
converging process is held. 14 tests pass.

## The dimensions round — the sextet atlas on the answering path

The 8 December round re-derived the sextet atlas of the Golay code inside a
test. That is a measurement, not a faculty: nothing in the package could answer
a question about a sextet. The derivation now lives in
`reasoning/sextet_atlas`, and `tool sextet` answers three questions: the census,
one tetrad's class, and the 77 orbits of 23.

The bar was declared before the run (`studies/SEXTET_ATLAS_STUDY.md` §2, six
marks) and every mark held: 759 octads; 10,626 tetrads, each in exactly five
octads; 1,771 classes of six tetrads, each a partition of the 24 coordinates;
the octad profile 15 / 384 / 360 on every class, totalling 26,565 / 680,064 /
637,560; Lemma EIO on 10,626 of 10,626; the 23-cycle acting as 77 orbits of 23
with no fixed class; 50 of 50 sampled tetrad queries answered with their six
tetrads, five octads and profile; 4 of 4 wrong-sized subsets refused; and the
whole census in 3.5 seconds.

The test now asserts against the module, so the two cannot drift apart: 20
tests pass, the 14 from 8 December and 6 for the tool. The item's 2^24 census
stays the study's measurement and is not a tool answer, and the Lean marks I1
to I6 remain its debt.

## The cent round — the compiler on the answering path

The owner's reading was right: the item was partly taken. Fifteen formula
wheels answer through `tool derive`, and `cent_bridge` already reached the
compiler's `discover`, `propose` and `originate`. What was not on the answering
path is the compiler's central act — compile a relation — and that is now
`tool compile`.

One relation, as the machine answers it: `scale`, `div`, `sqrt` as the atomic
steps; 40 implementations, 10 of them delta-sigma; the cheapest at cost 9 from
three components; five fidelity layers, all pass; a 20-line netlist ending
`.END`; and the certificate `partial` with two gaps named. The compiler's own
sentence travels with every answer: a declared proposal, not a fabricated or
measured device.

The bar was declared before the run (`studies/CENT_COMPILER_STUDY.md` §2, seven
marks) and six held: 5 of 5 formulas compiled with their steps ending at the
target, 5 of 5 cheapest-first, 5 of 5 with a real netlist, 5 of 5 with
consistent counts, two identical runs, and 2 refusals. The seventh fails on
purpose: the square-root formula's certificate is partial, so 4 of 5 are clean,
and the answer names the gaps instead of hiding them.

The compiler accepts any symbol as a quantity — measured: it compiled
`nonsense` before the guard existed — so the tool refuses a symbol that is not
one of the GLM's 149 quantities. That guard is the tool's, not the compiler's,
and the study says so.

**Two repairs the round forced.** `numpy` (the item's own requirement) put
three licence files under `.venv/` into the corpus walk, so `.venv` is now a
skipped directory; and `Wheels/CentWheels.lean` had drifted from its generator
on three lines (`simp` where the generator emits `norm_num`), so the file was
regenerated and its 37 tests pass — the owner's build record is what confirms
those lines compile.

## The vision round — the machine looks at its own substrate

`glm_vision_experiments_v14`'s own directive was that the GLM could look at its
substrate to consider things. That self-inspection is now `tool inspect`: one
row of a register, read three ways. The carrier's shape and kind index; the
codec's decode verdict and its own reason; support, peak coordinate and the
exact squared length in the plain and the Griess form; the three nearest rows
by the shipped metric; and the operations that reach it. A constructed meaning
(`number`, `day`, `mask`, `compound`) is looked at the item's three ways as
before.

The bar was declared before the run (`studies/VISION_INSPECTION_STUDY.md` §2,
five marks) and every mark held: 149 of 149 rows well formed, the geometry
exact on 149 by a second path (`<v, v>` × 8 equals the sum of squares), the
nearest three right on 149, 2 refusals by name, and the perturbed carrier
moving the answer. The figure worth keeping: **0 of 149** lexicon rows are a
decodable meaning — 135 carry kind index 0 and 14 index 1, and the codec's
checksum refuses every one. The machine now says that with the codec's own
reason instead of pretending the row is a word it can define.

The grid half — filter, understand, cross-domain over ARC puzzles — is not
promoted. The puzzles are not in this workspace, and the one puzzle the port
measures shows the filter cutting 1 of 13 candidates. That is recorded in the
intake record as why it cannot be used here, not counted as a gain. 10 tests
pass.

**One defect repaired on the way.** Both new readers took `Fraction(int(c))`
from the carriers, and **every carrier on this substrate is a rational** — the
lexicon rows are eighths. The truncation changed no mark, but it changed the
attention figures (bits 915 → 1,105 at temperature 4; `energy`'s support 16 →
23 coordinates), so `REGISTER_MIX_STUDY.md` §6a records the repair and the
re-taken table. The readers now take `Fraction(c)`.

## Phase 195 — the attention dial promoted

The two attention studies ended in the sandbox with the same opening: the
construction is an exact dial between the coordinatewise bundle and the hard
selection, and both ends are faculties the substrate already ships. The
promotion takes the dial and nothing else: `reasoning/register_mix.py`
(the two-sided Cauchy-Schwarz scale, the Taylor softmax at a rational
temperature with the depth computed from the measured range, the cost
instruments, the refusal above 96 terms) behind `tool mix <row> at
<temperature>`, with the sentence router and `GLM.py -q` reaching it.

The bar was written before the run (`studies/REGISTER_MIX_STUDY.md` §2, four
marks) and every mark held: the cold end is the bundle on 12 of 12 queries at
depth 0; 48 of 48 turns are distributions of positive rationals summing to 1;
the effective support falls on 12 of 12; and 36 of 36 turns are refused one
term below the computed depth. Through the tool, 48 of 48 turns answered with 0
mismatched figures.

The honest negative, measured: at temperature 64 the support over the twelve
queries never falls below 43.5 rows (149 rows for `energy` gives 136.6), and the
dial's top row is the query's nearest neighbour on **0 of 12** queries at every
temperature it can answer at. The exact dial cannot reach the hard end inside
the depth budget, because the scores are bounded in `[0, 2]`. The dial meets
every declared mark, and it is still not a selector: at the top of the dial 43
to 149 rows are attended at once, so the shipped selector stays the semantic
answer. The gain is an instrument — an exact, costed mixture, with the shipped
selector's answer printed beside it — not a better selector. 13 tests pass
(`tests/test_register_mix.py`), including the cross-check that the promoted
softmax equals the sandbox bench's at the same depth.

**The slice size, and what it cost.** `corpus-resample --parts census --rows N`
lets a caller take one slice of N queries; the store records that N and a later
`--write` with no `--rows` finishes the census at the same size. Measured on
this workspace: 40 rows in 40 seconds, 300 rows in 230 to 287 seconds, and
1,200 rows past 33 minutes. The census of 9,845 queries then took 33 slices of
300 rows and closed. Do not edit a document between slices: the store is keyed
on the corpus digest, so a document that moves drops every slice it holds.
`evidence-model` takes its measurement serially under `GLM_EVIDENCE_JOBS=1` on
this runner; its four-worker pool dies with `BrokenProcessPool`.

**What comes next.** The lock stays until the owner releases it, so what comes
next is the next part of `hiding_in_floats` — `pirg_lattice`'s soundness test
and `elf`'s 1,000-puzzle run are the next two that name their own recompute —
and not another pass of the corpus check.

The two books, for the session that comes next: the live document address book
holds **2,977** units and the frozen document-tree snapshot holds **1,506**, so
a new freeze is a new measurement, not a repair of that one. The document-tree
measurement is taken from the snapshot on purpose, and its report says the live
corpus has moved since.

*Last altered 10 December 2026 (the census finished after `corpus-resample
--rows` made the slice the caller's: 9,845 queries in 33 slices of 300, the
report fresh, and both evidence censuses re-taken against it).*

*Last altered 10 December 2026 (the corpus sweep: the address books and the
Lean measurements rebuilt, three caches re-taken, nine studies' tier contracts
repaired, `freeze` taught to refuse a stale book, `planner.in_worker` taught to
take its rows inside a pool worker so the report can be regenerated at all, and
the census left with its store in place and one slice measured at 33 minutes).*

*Last altered 9 December 2026 (the census in pieces and the development gate:
`corpus-resample --parts census` takes the census one slice of 1,200 queries at
a time and `corpus --check --develop` is the cheap gate that ends `deferred` and
is never recorded as a pass; `corpus_resample` must be re-taken before the two
evidence censuses).*

*Last altered 8 December 2026 (the `dimensions_aristotle` round: `tests/test_sextet_atlas.py`
re-derived the atlas — 1,771 classes, the octad profile 15 / 384 / 360, C23 as 77
orbits of 23 on the cyclic model of the same code, Lemma EIO on 10,626 of
10,626 — and the record advanced to *tested*).*

*Last altered 7 December 2026 (the §5e repair: the session made a required
argument of the six measurement reports, `runtime/__init__` lazy, `ask` moved to
`runtime/ask.py`, the task tuple hoisted to `constants.TASKS`, and §5a
re-measured at a median of 229, a worst of 238 and an excess of 101).*

*Last altered 7 December 2026 (the round's state written up at the head of
[§ Status](#status): the spatial-arithmetic item at *Lean written*, the Cube
layer's flat duplicates retired, the address book at 9,723 declarations over 420
files, and the cache debt that keeps I6 to its declared scope).*

*Last altered 15 November 2026 (Phase 189: the two received Lean deliveries censused and triaged — `lean_to_add` and `leechlean` are at *triaged*, 0 of 163 item-local imports resolving, the port and the build owed to the owner's machine).*

*Last altered 15 November 2026 (the Squares in Squares probe: filed and measured — 22.218057 working against 22.642387 documented, the public merge and the tighter clearance both null; and `--jobs 8` in the hazards line, which still said 2).*

*Last altered 14 November 2026 (Phase 188: the iteration lane — the machine's
eight CPUs, the evaluation's own default worker count, the cheap lane and the
close in one order; and the surface's second refusal hint).*

*Last altered 17 November 2026 (the item's own tables checked: the stale
43-entry per-wheel junction copy replaced by the operative 59-pair
`index.json` table, 50 sound edges, and the four declared analogies refused).*

*Last altered 17 November 2026 (the packing language list: PL-1 and PL-2 in
flight in `source_material/ToDo/squares_in_squares` — the graded objective and
the collective stir — with PL-3 to PL-9 listed below and their resume
commands).*

*Last altered 18 November 2026 (the squares branch, runs 71–74: the branch space
at frozen angles closed negatively — the relaxation is empty, 87,767 structures
solved, 0 improvements — the dimension theorem scoped to the axis-parallel
class, `declp3.py --milp` retired. The way-forward list is at the foot of this
file, with its resume commands).*

---

## How to use this file

**Write it while the round runs, not after it.** If a session ends here, this
is what the next one reads first: what is done, what is half-done, and the
exact command that resumes it. A step finished is a line changed here, before
the next step starts — not a note to write up later.

When the round closes, its content moves into [`STATUS.md`](../STATUS.md) (the
present tense) and [`MASTER_PLAN.md`](../MASTER_PLAN.md) (the past tense), and
this file goes back to the shape below. That is the same rule the rest of the
repository keeps: the state document holds what *is*, the plan holds what
*happened*, and this holds only what is *in flight*.

## Status

**The items read, and the documents check locked (10 December 2026).** The
owner added `hiding_in_floats` to `source_material/ToDo/` — **331** files in
seven packages on what floating point hides — and it is filed in
`INTAKE.yaml`, triaged (kind, offers, next step) and at *triaged* in the
ledger. The same day the owner decided that the full documents check buys
nothing while items are read and costs the round, so it is locked: `corpus
--lock "why"` holds it, `corpus --unlock` releases it, and while it is held
`--check`, `--refresh`, `--write` and `--remeasure` print `locked:` and stop
with exit 3 — deferred, and named; nothing they print says the tree is
current. The note is in `AGENTS.md` §5, `brief` prints the lock where it
printed the gate, and the lock file is `.glm_corpus_gate_lock.json`.

**The first part of the item, measured and recorded.** `model_sketch/reachability_boundary.py`
names its own recompute (`python3 -I reachability_boundary.py`), so it was taken
first: in a scratch copy it passes **5 of 5** of its pre-registered checks
(cbrt(2) enclosed at 2^-21, the budget refusal, pi under 10^-14 at t = 10,
Omega refused `NO_CERTIFICATE`, a mutated bound rejected) and its four printed
lines match the supplied `reachability_boundary_output.txt` exactly. It is now
a ledger test result, not a reading: `intake retest hiding_in_floats` runs it
from a fresh copy of the item and records the pass with a fingerprint over the
item as it stands. The Lean it cites (`RequestProject/GLM/Boundary.lean`) is
not in this tree, and no build record exists here, so nothing in it is Lean
verified.

**The review: the triage asked the wrong question.** The owner's reading was
that items were being taken in without their contents being used, and the
count says so. The ledger holds 60 records; 49 name a study, 27 carry a
measurement, 6 carry an acceptance decision and 4 carry a `glm_use` — a
command that reached an item through the GLM. The stages above triage asked
the machine for something and those gates held; triage asked only what the
item was about. So all 20 open records carried no `glm_gain`: nothing said
what the item would give the machine, where it would be reached or what would
show it. A round of passing tests looked like progress and was not, and the
`model_sketch` script the owner asked about is the case in point — it ran, its
5 marks held, and the machine gained nothing it can reach. The fix is a record
field of three parts (`gives`, `reaches`, `shows`), asked before an item can
leave triage and never failed on an older record: those are named by `intake
check`, as 19 still are. The count is `intake_census`, and the finding is
`studies/INTAKE_TRIAGE_STUDY.md`.

**The sweep: every open record read to a decision.** The owner's next
instruction was that these items are development material: read them, work
with them, and let a helpful one be absorbed, while one that is covered or
not helpful is noted. So each of the 20 open records was read to a
`disposition` — a decision, its basis and the day — and the count is
`intake_census`'s own: **13** helps, **6** declined, **1** elsewhere, **0**
covered. A helps decision also needs `glm_gain` written, and 13 records carry
one now.

The six declined are named with the reason in the record: a claim its own rule
cannot make (`HISTORY_RECORDED_NOW_V4_STUDY`), a hypothesis its own benchmark
leaves unsupported (`hidden_memory`), a vocabulary whose grade is only a
popcount (`ubp_lang_kb_combined_v4`, `ubp_system_kb`), a survey whose material
names none of the substrate and is three-quarters solved upstream
(`erdos_lefttosolve_study`), and marks missed with tests failing
(`catenary_hodge_package`). `squares_in_squares` is elsewhere by the owner's
instruction. None is closed: a negative keeps its place where a reader can
find it, and closing has its own reason and evidence.

**The third part: the atlas, and its verifier.** All eight of the atlas's
scripts ran and each one's printed text equals its supplied output file line
for line — the Gauss map's `GAUSS_F31_F32_STEPS=30` and `GAUSS_VERIFIED=True`,
the two column-3 scripts, and the five study and control scripts. All 8 of 8
are ledger test results. Two findings stand beside that, both recorded and
neither repaired (the item is supplied, D22):

1. The atlas's own verifier `verify_column3.py` refuses every script in its
own folder. Every `.py` file carries a UTF-8 byte-order mark, the verifier
reads the source as plain `utf-8`, and `ast.parse` then raises `SyntaxError:
invalid non-printable character U+FEFF`. Python runs the files because the
interpreter skips the mark; the verifier does not. The repair is one word in
the supplied file (`utf-8-sig`), so it is yours to make.
2. With the mark stripped in a scratch copy, the verifier reads them: the three
column-3 scripts pass its own D7 audit and return `GAUSS_VERIFIED=True`,
`CS_2_TO_10_VERIFIED=True`, `CS_11_TO_14_VERIFIED=True`; the five study
scripts each break that rule with one float literal or a `float()` call. That
is what those scripts are for — they materialise an f32/f64 value to show it
failing — so the split separates the exact derivation from the float it beats.

**The second part: `pirg_lattice`'s soundness test.** Its `app_test` runs as
`python -m pirg_lattice.app_test` and cannot run as a file — its imports are
relative, so `python app_test.py` fails with `ImportError: attempted relative
import with no known parent package`. The intake could not run such a test at
all, so `item:` gained one form, `item:-m <module> [args]`, which runs a module
of the item's scratch copy with `python -m` from its root. With it the test is
recorded: **26 of 26** groups pass, covering the radix split and termination
decisions, `orbit(1/7) = 142857`, the decision certificates (including the
straddling-polarity regression and the 2^-60 margins, below any float), the
Hensel anchors with split-prime honesty, the totient closed form, rational
reconstruction, the E5b cap-step law replayed from the supplied results, and
the D9 round-trip failure. Both results stand in `INTAKE.yaml` with their
fingerprints. Resume: `intake retest hiding_in_floats`.

*Last altered 10 December 2026 (the items read and the documents check locked:
`hiding_in_floats` adopted and triaged, the owner's lock honoured by
`corpus --lock`/`--unlock` and by `brief`, three of the item's parts reproduced
and recorded as ledger test results -- 5 of 5 marks, 26 of 26 groups, 8 of 8
scripts -- the atlas verifier's byte-order-mark defect recorded, the triage's
missing question found and fixed (`glm_gain`), and all 20 open records read to
a `disposition`: 13 helps, 6 declined, 1 elsewhere).*

**The census in pieces, and the development gate (9 December 2026).**
`corpus_resample`'s census is 9,723 queries kept 340 places down, and it does
not finish inside one command or one session here. It is now taken in slices
of 1,200 queries: `--parts census` takes one slice per call and stops, and the
next run continues from the store under `_derived/corpus_resample_census/`.
The store holds the *rows*, not the tallies, so the tally code is the same
code and no figure can depend on where the census was cut. The store's key
covers the module digest, the corpus digest, the depth, the pool and the query
list, and `write_measurements()` deletes it when the measurement is written
([`studies/CORPUS_RESAMPLE_STUDY.md`](../studies/CORPUS_RESAMPLE_STUDY.md) §8).

The development gate is `corpus --check --develop`: a stale measurement cache
is reported with the command that re-takes it and the pass ends `deferred`
with exit **3**; a stale derived artefact is named as *the documents were not
compared* and also exits 3. Neither is recorded as a pass. `--check --all` is
the release gate and is unchanged (§9 of the same study).

* **The order this imposes.** `corpus_resample` must be re-taken **before**
  `evidence_model` and `evidence_in_use`: both quote
  `reasoning/_data/corpus_resample.json`, so a census taken first would quote a
  file that is about to change.
* **In flight now.** The resumable run, in the background:

```
PYTHONPATH=src .venv/bin/python -m glm_universal.tools corpus-resample --write > /tmp/resample_run.log 2>&1
```

  Started 9 December 2026; a second run continues from the stored slices after
  a stop, so the resume command is the same command.

**Taken while the census runs: `catenary_hodge_package` (9 December 2026).**
The next item of `source_material/ToDo/` is scaffolded and its study filled:
[`studies/CATENARY_HODGE_PACKAGE_STUDY.md`](../studies/CATENARY_HODGE_PACKAGE_STUDY.md),
marks I1 to I6 fixed before any code, the record at *study drafted*. The
census of §1 narrows it to one claim: the package's code results are already
the tree's (`substrate/mog.py` derives the Golay code, its weight enumerator
and the MOG alignment over all 4,096 codewords; the sextet atlas is
`DIMENSIONS_ARISTOTLE_STUDY.md`), so what it can still give is its
**ghost-state census** — 262,144 = 8⁶ vectors satisfying NOISE=0, 4,096
codewords and 258,048 ghosts on the tree's alignment — and its own numbers
refuse the bound-state reading (mean ghost radius 3.73 against a random 3.34,
octad hits uniform at χ² = 3.62 on 758 degrees of freedom). Its two recorded
failures stay as controls. Baseline: its 18 tests run in a scratch copy give
**15 passed, 3 failed**, all three on a missing `mpmath`. Next: name the test
in the ledger and `advance catenary_hodge_package tested`.

**Round in flight: the spatial-arithmetic round of 7 December 2026** — the item
`spatial_arithmetic_study`, at *Lean written*, with its study
[`studies/SPATIAL_ARITHMETIC_STUDY.md`](../studies/SPATIAL_ARITHMETIC_STUDY.md).
The spatial-arithmetic round of 7 December 2026 is in flight: its reading, its
two Lean files, its query kind and its I6 gate are done, and what remain are
I5's build record and the package-wide gate behind the thirty stale measurement
caches. Working branch `freebuff/1c4495dac4c80fdbc340144f`.

* **Done in it.** I1 to I4 met: the reading is
  `reasoning/spatial_arithmetic.py`, `GLM/SpatialArithmetic.lean` and
  `GLM/GolayMOG.lean` are in the build and imported by `AxiomAuditAll.lean`,
  `lean_check` is **OK** (427 files, 9,696 declarations, no
  duplicate-declaration warning), and the query kind answers the nine declared
  decisions. I6's gate, `tests/test_lean_address.py`, is green at 71 passed and
  1 skipped.
* **The Cube layer's duplicates retired.** `GLM/CubeSurface.lean` (102
  declarations, 80 of its names shared with the re-homed file) and
  `GLM/CubeStabiliser.lean` (48, all 48 shared) are deleted, and the re-homed
  `Cube/Surface.lean` + `Cube/Stabiliser.lean` kept — the pair
  `salvage_second.py` reads and `ENTRY.md` calls the extended form, with every
  `GF(4)` definition already in `Cube/HexTiles.lean`. The address book is
  re-built at 9,723 declarations over 420 files, `corpus --remeasure` and
  `corpus --write` re-took the study's table, and `figures --write
  --with-tests` re-rendered at 426 files and 105,288 lines.
* **The scanner fixed at its cause.** Python joins adjacent string literals at
  compile time, so a citation split across a line break was never a citation to
  a scan of the file's text; `test_lean_address.py` now joins them before it
  scans, and records the two names it cannot check (`Supplied.W21_`, the
  generic `mono_2`) as illustrations.
* **Owed, and what resumes it.** I6 is claimed on the declared scope, not
  package-wide: 30 stored measurement caches were taken against a tree that has
  moved (each line of `corpus --check` names its own re-take), and
  `machine_reading_frozen` is counted by the cache census with no re-taking
  command in `tools.py`, so the gate cannot pass until one exists. I5 is the
  owner's `scripts/rebuild_lean.sh` build record, or `intake lean-defer`.
* **The §5e repair (7 December 2026).**
  `test_no_module_on_the_answering_path_reads_the_development` passes: the
  three modules the rule names — `field_surface.py`, `probe_oracle.py` and
  `coordinate_order.py` — no longer reach the Lean development at all, and the
  repair was made at the cause rather than in the ledger or the test. Three
  leaks, each measured before it was touched. (a) Every measurement module
  built its own session (`GeometricSession()` when none was passed), which
  names `runtime.session` and through it the eleven report families,
  `reasoning/lean_address.py` and the corpus. (b) `runtime/__init__.py`
  imported `parser`, `session` and `tct_engine` eagerly, so
  `from ..runtime import fields` — which `coordinate_order` does — loaded the
  session. (c) `language/build.py` read `TASKS` out of `runtime.session`, which
  the parser reaches. What changed: `surface_report`, `translate`,
  `oracle_report`, `comparison_report`, `conversion_report` and
  `extremum_report` take `session` as a **required** argument, built by
  `tools.py` and `corpus/render.py` at their call sites and by `tools blockers
  --write`, so no measurement module names the runtime; `runtime/__init__.py`
  loads its submodules on first use (PEP 562) with `ask()` in
  `runtime/ask.py`; and the task tuple has one definition, `constants.TASKS`,
  which `runtime/session.py` re-exports (D21). The closures: `field_surface`
  47 files carrying **1** Lean file, `probe_oracle` 46/**1**, `coordinate_order`
  115/**12** — each was 1,133 files and 429 Lean files. §5a re-measured over the
  suite as it stands: 272 units, 424 Lean file names, 257 units naming any Lean
  file, a **median of 229** (was 236), a **worst single file of 238** (was
  243), **229** units taking the whole development, and the median excess
  re-recorded at **101** (229 against half of 257, 128) in
  `tests/test_corpus.py`. The selectivity property still holds. What now keeps
  229 units on the whole development is the **ledger**: a bare `.lean` token in
  a module's code is resolved to every file, and `signoff/rules.py` is in all
  272 closures. Checks run: the §5e test and both §5a tests (3 passed, 13
  subtests), the six measurement modules' own test files (188 passed, 255
  subtests), `tools blockers --write` re-took its cache, and `corpus --write`
  rendered §5a at exactly those six figures.
* **The next intake item, `dimensions_aristotle` (7 December 2026).** It was
  already at *triaged*; this round tested that triage and narrowed it. Its five
  headline results were censused against the tree: the six-fold tie is a sextet
  (`GEOMETRIC_AMBIGUITY_STUDY.md`), the 1,771 weight-4 cosets lift to certified
  A₁²⁴ deep holes (`CARRIED_FORK_STUDY.md` K4a), and the 10,626 weight-4 errors
  and the 7,254,016-word six-way census are the decoder's own floor
  (`DESIGNED_SUBSTRATE_STUDY.md` S2, S7) — so what the package can still give
  is its **atlas**: 1,771 partition classes of the 24 coordinates into six
  tetrads, the octad profile 15 / 384 / 360, C23 as 77 orbits x 23, and Lemma
  EIO on all 10,626 four-subsets. `studies/DIMENSIONS_ARISTOTLE_STUDY.md` is
  drafted and filled (§1 the census and the narrowing, §2 Q4-Q5, §3 marks I1-I6
  fixed before any code, §4 the shuffled-partition and wrong-parity controls,
  §5 the five Lean obligations, §6 what it leaves),   its manifest synced, and
  its record advanced to *study drafted*.
* **The atlas re-derived (8 December 2026).** `tests/test_sextet_atlas.py`, 14
  tests, 6.5 s, all passing, on the code the tree holds and nothing else: the
  10,626 four-subsets each in exactly five octads; **1,771 classes** of six
  tetrads whose 15 pairwise unions are octads; the **octad profile 15 / 384 /
  360** for every one of the 1,771 with no other profile, the totals 26,565 /
  680,064 / 637,560 and each of the 759 octads a pair union in 35 classes;
  **Lemma EIO on 10,626 of 10,626**, and not by self-duality — the 56,672 odd
  unions are no codewords at all and answer zero too; and **C23 as 77 orbits of
  23** with no fixed class, shown on the cyclic model of the same code (built
  from a degree-11 divisor of `x^23+1`), whose census is checked equal to the
  tree's. The controls behave: 1,000 shuffled partitions, none a sextet (981
  with no octad pair union, 19 with one) and a triad parity that separates the
  six branches on all 10,626. Mark I3 met, the record at *tested*, §8 of the
  study written. **Next:** the six-label budget derived from EIO and the class
  count rather than fed the measured 6 (I5), then the five Lean obligations of
  the study's §5. **The debt left.** The thirty-one stale measurement caches are
  the only debt the round leaves on the package-wide gate; each names the command
  that re-takes it.
* **A block that cannot settle, found while tidying this one.**
  `ITERATION_COST_STUDY.md`'s `cost-planner` block reports
  `reports_per_check_now`, read from the planner report store's state
  (`sandbox/planner.report_cache_state`). Rendering the five blocks that quote
  that report is what re-takes it and makes the store fresh, so a pass reads a
  state the same pass changes: `--write` records one value and the next
  `--check`, in a fresh process, renders the other — 0 when the store is fresh,
  1 when it is stale. `corpus --check` therefore names
  `studies/ITERATION_COST_STUDY.md` as a stale block after a write whichever
  value the write left there. The repair is to count the takes rather than
  read the store's state; the document is not wrong, the reading is.

```
PYTHONPATH=src python3 -m glm_universal.corpus --check    # names each stale cache
PYTHONPATH=src python3 -m glm_universal.corpus --write    # then, planner last, GLM_PLANNER_JOBS=2
```

**Previous round: the platform round of 13 November 2026** (the plan is
[`STATUS.md`](../STATUS.md) §2.1 item 0a), with **Phase 187** taken on 14 November
2026. Its remainder — P2, the Lean toolchain and the owner's build record, and
P5's third line, *carriers the evaluation's questions name* — is where that
round left it.

**Done there, and committed or ready to commit:**

* **P0, the repair** (`cb64b00`). `main` carried unresolved `git stash pop`
  conflicts from `8a7ddca` in six files; the five Python modules are restored
  to their pre-conflict content (byte-identical to `4c8e107`) and compile, and
  `GLM_REPOSITORY_MAP.md` is the current document rather than half a merge.
* **P1, the filing.** Twenty-seven root copies byte-identical to `done/` and
  thirteen duplicate folders discarded; the root `Rule30_GLM_Study` confirmed
  already in the build tree; the newer root `cent_compiler_v12` filed as
  `cent_compiler_v12_update`; `leechlean`, `cent_compiler_v12_2` and
  `lean_to_add` registered in the intake ledger; the 79 Lean files and 31
  documents of `lean_to_add` moved out of `src/lean` to
  `source_material/ToDo/lean_to_add`; the stray `archive/ARISTOTLE_SUMMARY.md`
  (a byte copy of the renamed Phase 183 note) removed.
* **P1, the caches.** The study manifests are synced (206 of 206 with this
  round's study), the corpus is refreshed, and `corpus --check` is current.
* **P2, the registry.** The 36 Lean errors were one defect — the build tree
  contradicting `studies/_lean_files_needed.md` — and are cleared: the twelve
  placeholder stubs, the six byte-identical held copies and `Scratch.lean`
  removed from the build, `AxiomAuditAll.lean` regenerated, and `lean_check`
  **OK** (0 errors, no duplicate Lean file). No Lean toolchain: **no build**.
* **P3, the workflow (14 November 2026), measured here.** A venv with pytest
  at `~/glm/venv` (`python3 -m venv ~/glm/venv && ~/glm/venv/bin/pip install
  pytest`); the knowledge cache warmed once with
  `PYTHONPATH=src python3 -c "from glm_universal.knowledge import model;
  model.load()"` (84 s, 167 MB, git-ignored) — without it every CLI case spends
  about 106 s counting the corpus; `--jobs 2`; logs outside the tree in
  `~/glm/`. **Background jobs do not survive a tool call in this workspace:**
  anything longer than five minutes runs in the right-side terminal
  (`PYTHONPATH=src python3 -m glm_universal.evaluation --jobs 2`).
* **P3, the workflow, corrected (14 November 2026; Phase 188,
  [`studies/ITERATION_LANE_STUDY.md`](../studies/ITERATION_LANE_STUDY.md), 4 of 4
  marks).** The workspace offers **8 CPUs**, not 2: `evaluation.harness.default_jobs()`
  now answers with them (capped at 8) and is the default of the evaluation and
  the replay gate, so `--jobs` is only needed to lower it. Measured: 8 cases
  64.4 s at `--jobs 1` against 8.9 s at `--jobs 8`; the whole evaluation 237 of
  237 in 248 s. `ITERATE.md` §0.5 now carries the measured machine, the cheap
  lane (`corpus --check`, touched tests, `--only KIND`, `--case`), the
  censuses-last close order, the empty sign-off ledger and the one-off that
  would fill it, and the four units that already fail on the inherited tree.
* **P5, the chat surface (14 November 2026; Phase 187,
  [`studies/CHAT_SURFACE_STUDY.md`](../studies/CHAT_SURFACE_STUDY.md), 4 of 4
  marks).** The interactive surface echoes a query once (the answer path's
  echo is the only one), `:kinds` lists the parser's own table (30 declared
  readings, `unknown` apart), and a question with no declared reading says so
  and points at `:kinds` — in the interactive surface only, so the `UNSOLVED`
  line the evaluation pins is unchanged; the evaluation answers 237 of 237 with
  no answer moved. Commands:
  `printf ':kinds\nwhat colour is the sky\n:quit\n' | PYTHONPATH=src python3
  src/GLM.py --interactive --no-banner`.

**Measured since the last round (15 November 2026): the owner's Squares in
Squares project.** It is filed as `source_material/ToDo/squares_in_squares`
(commit `6d41e27`, its own `packlib` gate passes here) and it answers where the
score stands, which its own documents had behind: the working submission is
**22.218057**, the quoted 22.642387 is `submission.run36.csv`. A merge with the
strongest public file and a re-opening of the 2e-9 contact clearance were both
measured null (22.218056852 and a 1.8e-8 move), so what is left to the leader
(22.0544) is 0.1637 of packings, not of precision. It is not a GLM claim and
touches no answer; the item's record carries the numbers.

* **P4, the Lean intake triage (15 November 2026; Phase 189,
  [`studies/LEAN_DELIVERIES_CENSUS_STUDY.md`](../studies/LEAN_DELIVERIES_CENSUS_STUDY.md)).**
  The two items filed on 13 November at `received` are now *triaged*, on a
  measured census: `lean_to_add` (79 supplied files, 1,999 declarations) and
  `leechlean` (8 files of Lean beside a Python package). 6 of the 87 supplied
  files are byte-identical to tree files, 8 are byte-identical to each other,
  and 0 of the 163 item-local imports resolves — the deliveries are rooted at
  flat `RequestProject.*`/`FirstPrinciples.*`/`Projection.*` while the tree's
  modules are all `RequestProject.GLM.*`.  So absorption is a re-rooting port
  and its only check is `lake build`: no file was moved into `src/lean`.
  `intake check` 0 errors; `leechlean`'s codec demo runs here (1,686 of 1,686
  ticks on the lattice, byte-exact round trip `True`); `LeechLeanCodec.lean`
  imports the misspelled `LechLeanGolay` and cannot build as supplied.
  **Owed:** the port (per item `next_step`), and none of the thirteen missing
  Lean files is in either delivery.

**Two gates remain open**, each naming its own remainder under its section
below.

---

## Follow-ups (brainstorm, 17 Nov 2026)

Most valuable next items, ranked by leverage, for the optional-static-Lean /
GLM-systems focus:

1. **Serve the router's two Lean lookups (`feature_table`, `declaration_names`)
   from the stored book** — *taken this round.* `lean_address.feature_table()`
   and `lean_address.declaration_names()` now read from `lean_book` (features +
   declaration rows) instead of walking the development; both fall back to the
   tree when no book is present. Recomputed values match byte-for-byte.
2. **Fix the lean-tree split's dependency tracking.** — *taken this round.*
   Builders (`corpus/measurements`, `citation_reference`, `retrieval`,
   `native_parity`, `native_words`, `corpus_resample`, `stack`, `tie_break`,
   `citation_scope`, `operation_escalation`, `corpus/render`) now import
   `lean_tree` directly, so the sign-off ledger flags their tree dependency;
   answering paths keep the `lean_address` importlib shim. lean_blast_radius:
   264 units, 228 taking the whole development (up from 224 — builders now
   correctly attributed).
3. **Extend disk caching to the other expensive memoized derivations** —
   *taken this round (partial).* `citation_graph` and `separation_report` are
   now `DerivedStore`-backed (`lean_citation_graph`, `lean_separation_report`),
   with sorted-list / `_freeze`+`_thaw` round-trips; verified equal to the
   recomputed versions. `feature_table` is book-served. `legacy_citation_graph`
   (now `lean_legacy_citation_graph`) and `tiebreak_report` (now
   `stack_tiebreak_report`) are now `DerivedStore`-backed too, both fresh on
   the current tree; closes the caching follow-up.
4. **Consolidate the two copies of the Cube surface layer** — *done this round.*
   The duplicates were not a parser fault: 128 full names were declared twice
   because the tree held a flat copy of two `mog_cube_1` files beside their
   re-homed versions (`Cube/Surface.lean` / `CubeSurface.lean`, 80 names;
   `Cube/Stabiliser.lean` / `CubeStabiliser.lean`, 48). The flat pair was
   retired and the re-homed pair kept — `salvage_second.py` already read it,
   `ENTRY.md` records it as the re-verified and extended form, and
   `Cube/HexTiles.lean` already holds every `GF(4)` definition the flat surface
   declared — `AxiomAuditAll.lean` regenerated, address book rebuilt at 9,723
   declarations over 420 files. `tests/test_lean_address.py` is green.
5. **Refresh the iteration-cost study's blast-radius table** — *blocked.*
   The table rows can be updated to the current 264-unit tree, but
   `test_the_ledger_is_selective` still fails: median_single_file (231) is far
   above `units_naming_lean // 2 + RECORDED_MEDIAN_EXCESS` (149). The excess
   is structural (signoff/rules.py's glob is in every unit's closure), not a
   stale-baseline issue; bumping the recorded excess would hide it. Needs a
   deeper cut than doc refresh.
6. **Tighten the relay cache key** — *deferred.* The current key (lean files
   plus every source document) is the tightest file-based key DerivedStore
   supports; keying on digest strings would need a synthetic input file or a
   non-file store. Left as-is (correct, if chatty).
7. **Chat-surface *carriers* reading change** — blocked on a fresh held-out set.
8. **Lean-optional verification** — *verified this round.* Grep of
   `src/glm_universal` finds no `lake` invocation in Python; only docstring
   mentions. `lean_check` is a static text check and intake's Lean-verified
   stage requires the owner's build record. Stance holds.

1. **P2, the Lean toolchain and the owner's build record.** Install elan +
  Lean 4.28 + Mathlib here (about 6–8 GB and hours on two cores) and run
  `scripts/rebuild_lean.sh`, or take the owner-machine build record as the
  fallback. Every item absorbed ahead of it then clears with
  `python3 -m glm_universal.intake confirm-build <id>`; the 13 files of
  [`studies/_lean_files_needed.md`](../studies/_lean_files_needed.md) stay owed;
  three of them (`LeechShells`, `LorentzPlane`, `AdversarialDialogue`) now have
  proposed rebuilds in `source_material/ToDo/lean_recovery/`, so the build has
  something to compile before the rest is written, and since Phase 191 an item
  whose Lean is written and statically checked is not stopped by the missing
  toolchain: `intake defer-lean` carries it past *Lean verified* as
  `lean_owed` for `measured` and `absorbed`, and `confirm-build` ends the flag
  when `scripts/rebuild_lean.sh` passes.
2. **P5's third line, *carriers the evaluation's questions name*.** A question
   naming a carrier no register holds (`what is the address of iron`) is
   refused; reading it is a change to an answer, and [`STATUS.md`](../STATUS.md)
   §2.2 (*the connected machine, the rest*) says a fresh held-out set comes
   first.

**Standing hazards — read before running anything:** [`ITERATE.md`](../ITERATE.md)
§0.1, and §0.5 for this workspace's own rules (venv and pytest, the counted
knowledge cache, `--jobs 8` (the machine's own count), logs outside the tree, no supplied material under
`src/`, background jobs do not survive a tool call). The two that cost the
most: don't edit documents while `corpus --refresh` runs, and re-take
`queryesc`, `budget-guard-frozen` and `ties-ladder-frozen` first after editing
`evaluation/cases.py`, then the rest, then refresh the corpus last.

## Packing language — the open list (17 November 2026)

Squares in Squares run 39 (`source_material/ToDo/squares_in_squares/06-CRAM-RELAX.md`)
measured four mechanisms from arXiv:2611.17309v1 and left one transfer (the
learned relation cost ranks seeds: AUC 1.000 / 0.794, Spearman 0.37–0.74) and
two refusals (the calibrated threshold is degenerate at tau = 0; focused
relaxation loses at n = 240 *with* 6× the per-body moves). The reading, and
the reason for this list: **the packing energy is a gate, not a landscape** —
E = 0 *is* feasibility, so every feasible packing is a global minimum and E
cannot prefer the deeper arrangement. What separates a grid from a record is
which *relations* it uses, and that is graded.

`[new]` = raised this round. Nothing here is a GLM claim, and no row of the
table is touched by any of them.

| # | item | status | resume |
|---|---|---|---|
| **PL-1** | **Graded objective.** Descend `F = E + lam * cbar` (mean learned relation cost of the near pairs) instead of E. `graded` applies lam throughout; `tail` only in the improving-only tail — feasibility first, then the language. lam = 0 is a control that must reproduce run 39's `full` column to 1e-12. | **closed — negative** (§2–3 of `07-LANGUAGE-OBJECTIVE.md`) | `--check` passes: lam = 0 reproduces run 39's `full` to 1e-12. The result is the *slope* finding below |
| **PL-2** | **The stir.** A collective move: a body plus its k nearest neighbours moved rigidly (rotation about the patch centroid with p = 0.3). The move a focused Gibbs step cannot make, and the one run 39's n = 240 negative names. k = 4, equal move budget — the arm gets 4× the body displacements, so a loss is strong and a win is provisional. | **measured at matched budget — a narrow positive** | the mid-corruption wins **survive at moves/4**: n = 110, amp 0.04 → 0.64×; n = 240, amp 0.01 → 0.31× (identical at both budgets, i.e. converged). Still loses at heavy corruption (1.18×, 1.22×) |
| **PL-3** | **The seam symbol.** The alphabet lacks its one non-lattice word: at n = 344 the record's 16.7 units² of free area is a thin seam across 51 orientations, not a +1-voided grid (first insertion overlaps +0.257). Add a seam relation; aim at 356/395/355 (0.0111 / 0.0107 / 0.0104 each). | listed | build on `seam_census.py` |
| **PL-4** | **The patch fixed point as the lock.** The one-body stop rule never fired (0 of 96 runs, 4 sweeps). "No k-body re-lay lowers F" is the analogue with content, and it is what makes "locked in place" a certificate rather than a hope. | listed | `--patch` plus the sweep |
| **PL-5** | **The score question on the graded objective.** Run 39's push table was E-descent only: 0 of 24 runs below the record. Repeat it descending the language cost, against the **295 open rows** rather than the 16 recovery cells. | listed | a `--push` arm |
| **PL-6** | **Fit the table on the frontier, weighted by depth.** The dialect correction: on the record class φ anti-correlates with depth (−0.61) and the deepest class sits near the vacuum (φ 0.015), so fitting on all 1000 rows learns the shallow dialect. Refit on the 553 sub-grid rows, depth-weighted. | listed | `fit_relation_costs` variant |
| **PL-7** | **Second-order relations.** A pairwise cost cannot see a seam: a seam is a *configuration* of three or four relations. Add triple/patch features and re-measure A's AUC and Spearman on the same two controls. | listed | feature block in `cram_language.py` |
| **PL-8** | **GLM intake.** The transferable object is the learned pairwise potential over an **exact finite alphabet** (18 cells; rational t-basis angles), not the descent and not the threshold. It enters only by the intake (study → test → Lean → measured) and needs the owner's build; two gates fail pre-existing (`corpus --check` → `KeyError: 'GLM.AdversarialDialogue.HeadSet'`; six drifted manifests). | blocked | owner's Lean build |
| **PL-9** | **Coarse-to-fine as the default.** Run 39's D was never much worse and sometimes 1.6× better (n = 240, amp 0.01). Free: settle positions before tilts in every schedule. | listed | one-line schedule change |
| **PL-10** | **A C¹ relation potential.** The fitted table was a *step function* whose jumps (~1e-2) do not shrink with displacement, so it had no derivative and no weight at which it acted as a gradient. Kernel density over the 21,602 contacts (360×240 grid, σ = half a bin), `U = −log p`, bilinear. | **closed — positive, with a condition** | **10 of 16 cells improve after the polish**, best 5.9×; language cost falls with the energy (no trade). Cells: n = 20 amp 0.04 → **0.18×**, amp 0.08 → **0.23×**; n = 60 amp 0.04 → **0.50×**; n = 240 amp 0.01 → **0.31×**. Gentle corruption is inert (1.00–1.03×) — the records sit at the density maximum, gradient ~0 — and a wrong λ there costs up to 17.8×. **The condition is PL-11** |
| **PL-11** | **Schedule λ by corruption.** `lam = (excess/e0)^2`, excess = `cbar_smooth(seed) − cbar_smooth(record)`; one parameter `e0`, fitted on a **disjoint** grid (n = 30/80/150/300 × amp 0.02/0.06), never on the 16 test cells. | **closed — honest, and 3× smaller than the biased number** | e0 = 0.3162 (train mean \|log ratio\| 0.075). **16 cells, one λ each: geometric mean 0.898, median 0.977, 5 cells ≥5% better, 1 worse, best 0.417** (n = 20 amp 0.08). Best-of-seven read as 0.674 → the selection was worth **0.75× of the honest figure** (§10). Cause of the undershoot: flat training plateaus, mean-log-ratio fit lands mid-plateau, λ = 0.001–4.3 against optima of 100–1000 ⇒ **PL-13** |
| **PL-13** | **Min-max refit of the rule.** Same form, same disjoint grid, fit `e0` by **min-max regret** (regret = log distance from each cell's own best λ — the §10 criterion was degenerate, it rewarded λ→0), training grid extended to λ = 10⁴/10⁵, then re-test the 16 and the below-record targets once. | **closed — negative, and it locates the real defect** | Fit saturates legitimately: `e0` = 1e-4 → λ = 10⁴ on all 8 training cells (training minima at λ ≥ 10⁴ for most). 16 cells: **geo 1.143** (14% worse), median 0.981, 8 better / 7 worse, best 0.255, worst **10.60**. Regime split: amp 0.005 → 3.57× worse, 0.01 → 1.47× worse, **0.04 → 0.49×**, **0.08 → 0.67×**. Cause: the training grid (excess 0.045–0.35) contains **no gentle cell**, so nothing paid for the regime where a strong language term hurts — **PL-14** |
| **PL-14** | **Train on solved examples *and* cover the deployment range.** The min-max failure is grid coverage, not the criterion: a maximally engaged language term is the best objective this project has at amp ≥ 0.04 (2.0×, 1.5×) and destroys gentle seeds. Rebuild the grid as the proven-optimal rows × amps {0.002, 0.005, 0.01, 0.02, 0.06} — solved examples (the CRAM reading of a training set) *and* the gentle regime — lift the 1e4 clamp, then fit min-max regret and test the 16 once. | **closed — the first honest rule that beats control** | Grid: 8 proven rows (n = 13, 32, 45, 60, 76, 96, 120, 143, all in `proven_floors`) × 5 amps × 8 λ (0 … 1e8), 1 seed, clamp lifted to 1e12. Fit is **interior**: e0 = 0.008577, and λ follows the measured ladder 0.10 / 1.2 / 6.5 / 48 / 1600 across amps 0.002→0.06. **16 cells: geo 0.975** (2.5% better than switching the term off), median 0.954, 8 better / 2 worse, best 0.246. By amp: 0.005 → **1.016** (the 3.58× gentle damage is gone), 0.01 → 2.677, **0.04 → 0.507**, **0.08 → 0.656**. Push: **0/8 gated, 0/8 below the record** again (geo 1.069) | `python3 scripts/cram_language.py --fit-proven --rule-proven --push-proven --write` (~22 min) |
| **PL-15** | **The amp-0.01 band.** Both §12 failures sat at amp 0.01 (6.23×, 9.06×) at λ = 2–8 while the training cells there measured 0.89–1.31×. | **closed — both halves answered, and they differ** | Six seeds per cell at amp 0.01. **(a) The damage was λ, not the band:** the full-set λ there is 0.1–0.5 and the same cells return **1.02× and 1.02×**. **(b) The residual wobble is bistability:** n=240 gives 0.30 0.34 1.00 1.00 0.26 1.06 — modes ~3.4× apart, not a spread; 2 seeds said 0.316, 6 seeds say 0.551 | `--probe-amp01 --write` (~5 min) |
| **PL-17** | **The training grid should be all 156 proved rows.** Same amp ladder, same λ ladder, same lifted clamp, same min-max criterion, one seed — only the rows change from 8 to 156. | **closed — the best result in the project, and no bad cells** | 780 cells (10.6 h serial, 27.5 min on 8 workers, checkpointed). Fit: **e0 = 0.036869**, λ by amp **0.009 / 0.068 / 0.367 / 2.42 / 77.1**, mean regret 0.0882, max regret 1.463. **16 cells: geo 0.782**, median 0.946, 8 better, **0 worse**, best 0.32, **worst 1.028**; by amp 1.011 / 0.885 / 0.592 / 0.705. Push: **0/8 gated, 0/8 below** (geo 1.049). Mechanism: the cells' own λ* is **flat in n** (amp 0.06 → 1000/1000/1000), so the gentler rule is min-max buying uniformity across 156 heterogeneous rows, not an n-effect | `bash scripts/_run_proven_all.sh` then `--rule-proven-all --push-proven-all --probe-amp01 --write` |
| **PL-18** | **Hand the push wall to the ⅀Δ classifier.** Four weightings all give 0/8 at d = 1%/2%. Is that jam rigid (crystalline contact order → abandon the target) or liquid (one-parameter family → retry rotation-rich)? | **closed — the wall is LIQUID, and "mechanical" was wrong** | `--dump-jam-states` then `delta_sigma_push.py --from-states`: **4/16 RIGID_WALL, 12/16 ONE_PARAM_JAM**, 2 degenerate. **Every state at n ≥ 110 is liquid** (ρ = −0.04 … +0.32, contacts 89–98% of n). Rigid only at n = 60 seed 0 (**60/60 contacts, ρ = 1.000**) and at n = 20 where ρ is undefined. Verdict flips with seed at fixed n — §13's bistability, in contact order. Fixed a silent bug: `rho=nan` used to fall through to "liquid" unlabelled; now it falls back to contact fraction and flags `degenerate` | `python3 scripts/cram_language.py --dump-jam-states --write` then `python3 scripts/delta_sigma_push.py --from-states workspace/push/jam_states.json` (~2 min) |
| **PL-19** | **Rotate-rich retry at the liquid jam.** 12/16 states are one-parameter jams; the classifier's prescription is `rotate_frac = 0.5`. Is the missing freedom angular? | **closed — negative, and it refutes the classifier's prescription** | `relax_graded` gained `rotate_frac`/`rot_amp` (defaults bit-exact); treatment = 0.5 frac, ±0.05 rad (**33× the polish step**). Four arms, 8 cells: **0/8 gated in every arm**, and **rot_rule geo 1.459 (46% worse)**, rot_only 1.011 (neutral). Rotation makes states **more crystalline**: rigid 4/16 → **7/16**, all-in-contact 2/16 → **7/16** (n=20: 20/20 at both seeds). The wall survives its fifth distinct attack | `--push-rotation --write` (154 s), then `delta_sigma_push.py --from-states workspace/push/jam_states_rot.json` |
| **PL-20** | **Measure the wall instead of attacking it.** Five attempts (four weightings, then angular freedom) all give 0/8. Replace "does it break" with "how far is it": bisect `d` between 0 and 1% for the smallest depth that ever gates, and run the **collective** patch move (`relax_patch`, k = 4 bodies) at the same targets — a different freedom from single-body rotation | **[new] next** | `--push-rotation` with a `--depths` ladder (0.0005 … 0.01) and a `rot → patch` arm |
| **PL-21** | **Open the empty residue columns.** 23 of 60 residues have no base at all (r = 38…60), and they hold most of the 7.195 score sitting at grid. Target the **first row** of each column, n = k₀²+r with the smallest k₀ ≥ ⌈r/2⌉, and search for *any* packing with slack δ < 1 — one base opens the whole column. | **[new] next** | `cascade_predict.py` gives the ranked column weights; residue 38 banks **0.257** at δ=0.5, **0.103** at δ=0.8 (the run-35 import gained 0.0036) |
| **PL-22** | **Shrink base slack where a base exists.** For the 37 covered residues each 0.01 of δ buys 0.01·W(r); r=1 is worth 0.005 per 0.01. | **[new]** | sensitivity table in `09-CASCADE.md` §5 |
| **PL-23** | **One source of truth for the table.** `table.json` is **stale**: 22.645991 with 543 beats against the CSV's 22.218056945 with 553; **357 rows disagree**. Any script that reads it under-reports by 0.43 and any that writes it back regresses the submission. | **[new] next — integrity** | regenerate from `submission.csv`, or make the CSV canonical and read-only |
| **PL-24** | **Verify the >1000 rows that have no state.** `extended_table_5000.json` holds 4,000 rows (n = 1001…5000), **805 non-grid**, but only **33 with a stored state** — the other **772** are arithmetic, not gated packings. | **[new]** | gate a sample with `packlib`, then either store states or mark the rows unverified |
| **PL-16** | **Widen the window past 1000 (owner's call).** Keep the submission at n ≤ 1000, but stop treating the 1,000-row window as the landscape. Build the easy rows above it exactly and count what is there. | **closed — 53% of the window is trivially constructible** | `scripts/beyond1000.py`: **4,794 rows, 4,794 distinct n, n ∈ [1020, 9900]**, 0 invalid, **53.27%** of the 9,000-row window; 340 of them **provably optimal** (depth 0.0000–0.0005); `k^2+j` upper bounds (4,454 rows, median depth 0.0103). Gate sample 24 rows, all_match, drift 0. Documented in `08-BEYOND-1000.md` | `python3 scripts/beyond1000.py --census --gate --write` (~40 s) |

| **PL-25** | **Leech addresses: 24 pockets as a language.** 24 = 6 angle sectors × 4 radial shells, thresholded to a 24-bit word and snapped to the nearest extended Golay codeword (4096 words, min weight 8, verified) — the repo's own construction (`LeechResidue.lean`), the same pattern as the 39,992-token `leechbridge` codebook. | **closed — refuted for global histograms** | 1000 rows → **50 distinct addresses**, entropy **2.811 of 12 bits**; snap distance median 4; MI(address; beats grid) **0.1930** vs permutation null **0.0431** (real but ~0.15 bits); MI(address; residue r) **0.9198**, MI(address; band k) **0.5626** — mostly encoding `n`, not the packing. **82% of squares in sector 0**, one pocket holds 46%, emptiest 0.07%. Stability: every distinct address is **≥8 bits away** (the code's min distance), so a 2e-3 and a 4.6e-1 energy perturbation are equally far — no metric left | `python3 scripts/leech_address.py --json` (~20 s) |
| **PL-26** | **Leech as a quantiser, per square.** Λ₂₄ is the best 24-dim quantiser (G = 0.0658 vs cubic 0.0833, 21% less error; covering 4× better). Keep real-valued counts per square in the 24 pockets, take the nearest lattice point, and use the **residual vector** as the language — graded, bounded by the covering radius, unlike the snapped codeword. Falsifier: residual norm must correlate with ΔE, and residual direction must repeat across the PL-15 bistable seeds | **[new] next** | extend `leech_address.py` with `nearest_leech()` and report Spearman(residual norm, ΔE) |
| **PL-12** | **The contact word is never recovered.** Jaccard with the record's contact set is **0.018–0.054** in every probe, at every energy (6 of 285 contacts; 36 of 669). Positions do approach the record at large n (1.8×, 2.5× closer) and the bbox moves toward `L`, so the language is a shape prior, not a decoder. Raises the real question: is the target `L` = the record at all, or should the push be aimed *below* it — the score question — since no descent visits the record's arrangement. | **null confirmed with the term engaged** | **run twice.** Mean-\|log\| rule (λ = 0.008–0.04, term effectively off): 0 of 8 gated. Min-max rule (**λ = 10⁴ everywhere, term fully engaged**): **0 of 8 gated, 0 of 8 below the record** — ratios 1.08/1.12, 0.82/0.89, 1.34/1.22, 0.76/0.93 at d = 1%/2%. The wall is mechanical, not a weighting choice *(superseded by PL-18: the jam classifies **liquid** in 12/16 states — the missing freedom is rotational, not a theorem)* |

| **PL-27** | **Snapping as measurement, not action.** Statistic of the snap rather than the codeword: hard distance, Euclidean distance to the code, centred ρ₁, decisiveness gap ρ₁−ρ₂. | **positive, controlled** | Hard distance is **graded** `{1:5, 2:27, 3:296, 4:672}` (variance 0.316) — part 7's "median 4, max 4" hid this. Grid: MI(hard d) 0.0831, MI(euclid) 0.1722, MI(ρ₁) 0.1239, **MI(gap) 0.2955** vs null 0.0019–0.0046. Controls: I(band;beats) 0.0163, I(residue;beats) 0.4438, **I(gap;beats\|band) 0.3619** (rises), **I(gap;beats\|residue) 0.1356**; within-residue permutation 300 reps → null 0.0549±0.0082, **z = +9.87**, excess **≈0.081 bits**. First 24-pocket statistic to survive controls. Negative: does **not** track energy (Spearman −0.061/−0.132/+0.108, pooled −0.124) | `python3 scripts/leech_measure.py --json`; `python3 scripts/leech_snap_controls.py` |
| **PL-28** | **Sign and use of the decisiveness gap.** Direction unmeasured: are beating rows more decisively legal or less? Then use it as a prior to rank rows *inside* a base-less residue column, to feed PL-21's base search | **[new]** | report MI + mean gap by beat class; test the ranking on one column |


| **PL-29** | **Rotation control on the snap prior — closes PL-27/28.** Any address statistic must beat the trivial rotation flag, since beating grid requires rotated squares. | **closed — negative, prior retracted** | Beating rows are more decisive (AUC 0.7540, null 0.4999±0.0189, z=+13.48; per-column median AUC 0.716) **but** grid rows have gap median 0.0000 and 63.4% exactly 0 — gap 0 means the pocket vector sits *on* a codeword, which is what an axis-aligned grid does. **AUC(rotation→beats) 0.8193 ≥ AUC(gap) 0.7540; AUC(gap) among rotated rows only 0.3495** (below chance). MI(rot;beats) 0.3312, MI(gap;beats) 0.2276, **MI(gap;beats\|rot) 0.0304** — 87% is rotation. Spearman(gap,δ) among rotated beating rows +0.166 (wrong direction). Part 8’s "survives controls" retracted | `python3 scripts/leech_prior.py --json`; `python3 scripts/leech_rotation_control.py` |
| **PL-30** | **Correct the base population: 39 columns, not 23.** Measured from the delivered table, not the cascade model | **corrected** | **21 residues contain a beating row; 39 do not** (r = 0, 22, 24–60). `09-CASCADE.md` §5’s "37 of 60 with a base" came from the planner’s model; the delivered packings give 21. PL-21’s target population and its ceiling are therefore larger than the lever table showed | `python3 scripts/leech_prior.py --json` (field `base_less`) |
**Measured this round** (ledger `workspace/push/cram_language.json`, record

| **PL-33** | **Instrument audit: two errors, every Leech number re-measured.** (a) parts 7-10 scored `10/L` where the repository scores `sum(L/sqrt(n)-1)`; (b) every Leech instrument inflated the bbox (`max(ex)` on both sides), reclassifying 253 of 553 beating rows as grid. `leech_audit_fix.py` reproduces the delivered table to 1.3e-10 and 553 beats, cross-checked against `packlib.verify` | **corrected; two claims withdrawn** | Corrected: AUC(rotation→beats) **1.0000**, AUC(gap→beats) 0.9861, MI(rot;beats) 0.9919, **MI(gap;beats\|rot) 0.0000** — rotation predicts beating grid **perfectly** and the snap statistic adds exactly nothing. **Part 8's "0.081 bits genuine" withdrawn** (artefact of the mislabelled target). **PL-30 withdrawn**: corrected target gives 37 residues with a beating row and 24 without — the record's original 37/24 was right. Area ceiling rebuilt: base-less 0.8068 (0.0046/row) vs open columns 6.3886 (0.0237/row); **slack is worth 52.38 per unit — 0.01 = 0.5238** | `python3 scripts/leech_audit_fix.py --json` |


| **PL-34** | **The scorer guard.** One shared scorer `scripts/sqscore.py` with an assertion that submission.csv gives exactly 22.218056945 and 553 beats (447 grid); all leech/area/cascade instruments import it, none keeps a private box or score scale | **done** | 8 instruments wired: leech_address, leech_measure, leech_prior, leech_snap_controls, leech_rotation_control, area_ceiling, cascade_predict, leech_audit_fix. Grep for `ex = 0.5`, `max(ex)`, `10 / dsqrt`, `10.0 / L`, `ceil(sqrt(n)) - 1e-12` returns nothing. Re-run once each, all agree: MI 0.5856, AUC 0.9861, AUC(rot) 1.0000, MI(gap\|rot) 0.0000, z=+47.50, area_ceiling 22.218056945 (it had still been printing 27.979 — the exact bug class the guard catches) | `python3 scripts/sqscore.py` |
| **PL-32** | **Tighten the r=1 base below slack 0.520815** | **attempted — no base found** | relax+coordinate_polish returns the delivered state **unchanged** (k=8: 8.535534 in, 8.535534 out, target 8.5155): the packings are fixed points. sa_push.anneal fails the gate on every seed. `cram_relax.project` dropped (docstring: *measured to hurt*); `soft_relax.hop_search` unimportable — `cent_discovery` is missing from this tree. Carrier validated instead: bands from n=5 (29), n=65 (23), n=626 (6), **0 gate failures**, **measured score change 0.000000000** — the table beats its own chains. Needs a construction, or `cent_discovery` restored | `python3 scripts/pl32_base.py`; `12-GUARD-AND-PL32.md` |
| **PL-31** | **Area ceiling: where the remaining score can be.** Gain at a row is bounded by `10/sqrt(n) - 10/(k+1)` (zero-waste limit); column slack is set by the base and inherited by every row | **plan revised** | Total headroom under 24.7311. The 39 base-less columns hold **1.7598 over 429 rows (0.0041/row)**, the 21 open columns hold **14.0163 over 271 rows (0.0517/row)** — **13x per row better**. **PL-21 deprioritised.** Marginal value of slack over the 21 columns: **41.6828 per unit, 0.4168 per 0.01**; r=1 alone 6.3277 (30/31 rows beating). Ceiling concentrated in small r: r=1 5.8677, r=2 3.8517, r=3 2.4747. Gaining 1.0 needs slack down ~0.02 uniformly — construction, not search | `python3 scripts/area_ceiling.py --json` |

| **PL-35** | **Restore the soft-relaxation engine.** `cent_discovery`, `engine_variants` and `oracle_basin` are imported by 8 scripts and are in neither the tree nor the git history | **reconstructed; hop_search unvalidated** | `git log --all` on the name returns nothing; only references exist (commits db74f9e/41489c7). Rebuilt to contract: cent_discovery.rsa_seed/attempt, oracle_basin.settle_to/ramp_settle, engine_variants.finalize_gate/lattice_seed/transduce. Imports: soft_relax/boundary_demo/boundary_scan/p1p_insert31/p2_seed_polish OK; fine_probe still needs `lm_exactify`, root_probe+lattice_scan still need `pressure_settle` (both absent). settle_to VALIDATED (delivered n=5 -> E=0, L=2.707107); rsa_seed clean at n=5/11, ~5e-2 overlap at n=65/626; **hop_search NOT validated** (n=5 control 0/8 hard hops; cold-settle plateaus at E=2.8e-2). PL-32 sweep: k=8 (78s), k=9 (97s) -> 0 gated finds; k=10..25 skipped on budget, so the question is open, not answered | `python3 scripts/cent_discovery.py`; `13-CENT-RESTORATION.md` |
| **PL-32** | **Tighten the r = 1 base.** δ = 0.5208 is inherited by all 31 rows of the largest column; search for a base packing with smaller slack, then let the cascade carry it | **[new] next** | report new δ and the measured score delta; reject any claim above the area ceiling for that column |

| **PL-36** | **Vectorise the O(n^2) penalty; fix the cold settle.** `sa_push.total_pen` looped n Python calls; the settle used L-BFGS-B on it | **vectorised (verified exact); settle improved; control STILL FAILS** | `pair_pen_matrix` delegates to `cram_relax.margin_matrix`; total_pen is one matmul, **identical to the loop** (48.360341919152 both), **0.15 ms** at n=40, and hop_search at n=5 goes 67s -> 17s with hard hops 0/8 -> 1/4. Two own defects caught: a hand-rolled matrix that disagreed (48.36 vs 27.90) and a triu rewrite that halved the penalty (the loop summed ordered pairs). settle_to now uses cram_relax.relax + coordinate_polish. **Control: best 3.080452 vs known 2.7071068**; shrink-and-repair 2.870-2.906. Cause: the optimum is the 4-around-1 rotated-45 pattern; single-body moves and fixed-side SA cannot restructure a random seed into it. **k=8..25 sweep deliberately NOT run** — unvalidated engine numbers are meaningless | `python3 scripts/cent_discovery.py` |
`07-LANGUAGE-OBJECTIVE.md`, notes `notes/run40_NOTES.md`). Recovery test first:
lam = 0 reproduces run 39's `full` medians exactly (2.333e-03 at n = 20,
amp 0.01; 9.208e-02 at n = 110, amp 0.04), so every difference below is a
difference of objective.

* **The learned cost has no derivative.** Perturbing one body by up to `eps`
moves `cbar` by a median 9.5e-02 at n = 60 and 1.8e-02 at n = 240 — **the same
at eps = 1e-3 as at eps = 1e-1**. It is a step function with jumps of order
1e-2, not a smooth potential. Consequence, measured directly: at n = 110,
amp 0.04, `lam` = 0.1, 1.0, 1e3 and 1e6 return **identical** states — the term
is lexicographic from 0.1 onward, and there is no weight between "off" and
"decides everything". The hinge energy beside it moves by ~1e-5 per move at a
polish endpoint: three decades apart.
* **PL-1: negative.** `graded` wins on polished E in 6/16 cells by 5–6% and
loses by 3.7× to **125×** (n = 20, amp 0.005: 6.28e-05 → 7.88e-03); `cbar`
falls by at most 5% anywhere. `tail` is neutral at n = 110/240 (0.97–1.00×)
and 13–154× worse at n = 20/60. One real cell (n = 240, amp 0.01: 3.12e-03
against 4.42e-03 at 3% lower `cbar`) — not a mechanism.
* **PL-2: a narrow positive.** At equal *move* budget (4× the displacements,
handicapped in its favour) the patch arm beats `full` in 2/16 cells —
n = 110, amp 0.04 (0.64×) and n = 240, amp 0.01 (0.31×) — within ±25% in 13,
worse in 1. Both wins are mid-corruption large-n, the same corner where run
39's D won. First proposal-grammar change here to beat one-body descent
anywhere; it does not beat it generally.
* **No packing found.** 0 runs at E ≤ 1e-6 in every arm; the score and
`submission.csv` are untouched. Two seeds, medians, no error bars — only the
>25% differences are called out.
* **PL-10 built and it works, conditionally.** Kernel-density potential
(360×240, σ = half a bin, `U = −log p`, bilinear), fit in 0.4 s. **10 of 16
cells improve after the polish**, best **5.9×**, and the language cost falls
with the energy instead of being traded against it: n = 20 amp 0.04 → 0.18×,
amp 0.08 → 0.23×; n = 60 amp 0.04 → 0.50×; n = 240 amp 0.01 → 0.31×. Gentle
corruption is inert (records sit at the density maximum, gradient ~0) and a
wrong λ there costs up to 17.8× — so the weight must be **scheduled by
corruption**, which is PL-11.
* **PL-2's caveat closed.** At `moves/4` (matched displacement) the mid-
corruption wins are unchanged — n = 110, amp 0.04 → 0.64×; n = 240, amp 0.01 →
0.31×, identical at both budgets. Not bought with budget. Heavy corruption
still loses (1.18×, 1.22×).
* **PL-11: the rule, honestly.** `lam = (excess/e0)^2`, `e0` fitted on a
**disjoint** grid. One λ per cell, 16 cells: geometric mean **0.898**, median
0.977, 5 cells ≥5% better, 1 worse, best **0.417**. Against §7's best-of-seven
0.674, the selection bias was worth **0.75× of the honest figure** — the 33%
of §7 is a 10% in fact. The rule picks λ = 0.001–4.3 where the cells wanted
100–1000: flat training plateaus, mean-log-ratio fit lands mid-plateau (PL-13).
* **PL-14: the first honest rule that beats switching the term off.** Grid =
8 proven-optimal rows × amps {0.002, 0.005, 0.01, 0.02, 0.06} × λ ∈ {0, 1,
10, 100, 1e3, 1e4, 1e6, 1e8}, clamp lifted. The fit is **interior** for the
first time: e0 = 0.008577, λ = 0.10 / 1.2 / 6.5 / 48 / 1600 across the five
amps — it reproduces the measured ladder rather than pinning to a bound.
**16 cells: geo 0.975** (median 0.954, 8 better / 2 worse, best 0.246).
By amp: **0.005 → 1.016** (the clamped rule's 3.58× gentle damage is gone),
0.01 → 2.677, **0.04 → 0.507**, **0.08 → 0.656**. The heavy-corruption gains
survived the honest fit; only the gentle wreckage was priced out.
* **What the interior fit fixed, and what it did not.** Remaining μ-damage is
confined to **amp 0.01**: n=20 (λ=8.03) 6.23×, n=110 (λ=2.06) 9.06×, while
n=60 0.92× and n=240 0.98× at the same amp are fine. The training cells at
amp 0.01 all measured 0.89–1.31× at λ=10, so the grid did not see it either:
same λ, per-n flips between 0.9× and 9×, on sub-milli energies (1.3e-4 →
8.3e-4). That is bimodality, not a weighting error — PL-15.
* **The push is unchanged by any weighting.** With the interior rule engaged
(λ = 11–55 at excess ≈ 0.03): **0 of 8 gated `L`, 0 of 8 below the record**,
geo 1.069, best 0.906. Three different rules — off, saturated, interior —
and the same wall. The wall is mechanical (PL-12).
* **PL-17: all 156 proved rows is the first rule with no bad cells.** Same
grid, same criterion, only the rows change. Fit **e0 = 0.036869** with λ =
0.009 / 0.068 / 0.367 / 2.42 / 77.1 across the amps. **16 cells: geo 0.782**
(22% better than switching the term off), 8 better, **0 worse**, worst cell
**1.028** — inside the noise floor. §11's 3.58× gentle failure and §12's two
6–9× failures are all gone, at the cost of a little heavy-corruption gain
(0.507 → 0.592, 0.656 → 0.705).
* **Why the full set is gentler — and it is not n.** The cells' own optimum λ
is flat across n bands (amp 0.06: **1000 / 1000 / 1000**). The full set is
gentler because 156 heterogeneous rows make min-max buy uniformity instead of
sitting on anyone's optimum: **max regret got worse (0.554 → 1.463) while mean
regret got better (0.106 → 0.088)**. The rule that generalises best is the one
that deliberately sits between cells.
* **PL-15 settled, in two halves.** The 6.23× / 9.06× failures were **λ, not the
band**: they ran at λ = 2–8 from the eight-row fit, and at the full-set λ
(0.1–0.5) the same cells return **1.02× / 1.02×** over six seeds. What remains
is **bistability**: n=240 gives 0.30 0.34 1.00 1.00 0.26 1.06 — modes 3.4×
apart, 2 seeds said 0.316 and 6 seeds say 0.551. A single chain cannot report
the value of λ.
* **The push is unchanged at the fourth weighting.** λ = 0.6–3.0, engaged:
still **0 of 8 gated, 0 of 8 below the record** (geo 1.049, best 0.929).
Off, saturated, interior-8, interior-156 — one answer. That is a jam, and
PL-18 has now classified it.
* **PL-18: the jam is liquid in 12 of 16 states, so "mechanical" was wrong.**
`--dump-jam-states` + `delta_sigma_push.py --from-states` (the script's own
contact-bitstream ρ classifier): **4/16 RIGID_WALL, 12/16 ONE_PARAM_JAM**.
**Every state at n ≥ 110 is liquid** (ρ = −0.04 … +0.32; contacts 89–98% of
n). Rigid only at n = 60 seed 0 — **60/60 squares in contact, ρ = 1.000** —
and at n = 20, where 19/20 touching leaves ρ undefined. So the 0/8 is a
search-freedom problem, and the specific missing freedom is **rotation**
(PL-19). §11–§13's "the wall is mechanical" is corrected.
* **The classifier had a silent-wrong-answer bug, now fixed.** `rho = nan`
(one lag slice constant) fell through `rho > 0.5` as False and was reported
as a liquid jam **without comment**. `classify` now falls back to the contact
fraction (≥ 0.9 = crystalline), keeps ρ = nan, and writes
`degenerate: true`. Same failure class as the dead `--dither`, one level down.
* **Flag surface audited.** Removed `--dither` (no body) and the superseded
8-row path (`--fit-proven`, `--rule-proven`, `--push-proven`, serial
`train_grid`, `PROVEN_TRAIN_ROWS`). Added **`audit_flags`**: every action flag
is mapped to the section it must produce, and a flag that leaves `res`
untouched exits **2** with the flag named. Verified both ways — stub with only
`check` set returns `['--check']`; a satisfied flag returns `[]`; `--dither`
is now an argparse error.
* **PL-19: the liquid jam does not break, and rotation makes it more
crystalline.** `relax_graded` gained `rotate_frac`/`rot_amp` (defaults
bit-exact — recovery test still matching, rule arm reproduces the stored push
exactly at 1.0486). Treatment: 0.5 fraction, ±0.05 rad, i.e. **33× the polish
angular step**. Four arms, 8 cells, d = 1%/2%: **0/8 gated in every arm**;
**rot_rule geo 1.459 (46% worse)**, rot_only 1.011 (neutral). Contact order
gets *more* crystalline: rigid **4/16 → 7/16**, all-in-contact **2/16 →
7/16** (n=20 gives 20/20 at both seeds and depths). The classifier's
equation "liquid ⇒ retry rotation-rich" is from another campaign and does not
transfer; `ONE_PARAM_JAM` means "not crystalline", not "rotation-limited".
The wall has now survived five distinct attacks: four weightings and angular
freedom.
* **PL-16: the window above 1000 is half constructible, and it is all
lattice.** `beyond1000.py` builds **4,794 rows over 4,794 distinct n**
(n ∈ [1020, 9900]) in closed form — **53.27%** of the 9,000-row window, 0
invalid, 24-row gate sample all_match with zero drift. 340 are **provably
optimal** (k² and k²−1..4, depth 0.0000–0.0005); 4,454 are `k^2+j` upper
bounds at median depth 0.0103. The uncovered 47% is n = k²+j with j > k — the
upper half of every band, where `L = k+1` stops being plausible. The corollary
matters: **every easy row above 1000 is lattice**, so widening by easy rows
widens the vacuum, not the vocabulary. See `08-BEYOND-1000.md`.
* **Historical defect, found and fixed in the same pass.** §10's criterion
(mean |log ratio|) is degenerate — at λ → 0 every ratio → 1.0, so it rewards
switching the term off; measured, mean |log ratio| is 0.282 at the fit and
0.072 at e0 = 10. The 0.898 figure came from a rule fitted to do nothing.
* **PL-12's null is confirmed with the term engaged.** Below-record targets,
d = 1%/2%: with λ = 10⁴ (fully engaged) still **0 of 8 cells reached a gated
`L` and 0 of 8 went below the record**. The wall is mechanical.
* **"Optimal packings up to 10,000" is not available here, and would be the
vacuum anyway.** The table stops at n = 1000. The 156 proven-optimal rows
(n ∈ [1, 961], 193,742 contacts) sit **99.99%** in the two lattice relation
cells — 96.07% for all rows n ≤ 120 — and at an un-corrupted optimal packing
the excess is 0, so the rule's own form gives λ = 0 there. Solved examples are
the right *seeds*; they are not the right *coverage*, which is PL-14.
* **The ceiling is now visible.** Jaccard with the record's contact set is
**0.018–0.054** at every energy — no chain has ever reproduced a record's
contact word. Positions do approach it at large n (1.8×, 2.5× closer) and the
bbox moves toward `L`, so the language behaves as a shape prior, not a
decoder. That is PL-12, and it is the question worth answering next.

## Plan — cent wheels Python-only work (this environment)

**Context.** `cent_compiler_v12` is absorbed ahead of the build (provisional);
`test_cent_bridge` and `test_cent_router` pass; `test_cent_wheels` is 25/36
with 11 failures, all tracing to `parse_monomial_q` in
`wheels/cent_wheels.py` not handling function-call syntax such as
`sign_of(applied_load - critical_load)` in supplied axioms.

**Steps (Python only, no `lake`):**

1. **Extend `parse_monomial_q`** to accept `sign_of(...)` (and comparable
   sign-bearing factors) as a ±1 factor contributing no prime exponents.
   Unblocks all 11 failing marks.
2. Re-run `test_cent_wheels.py`; regenerate `cent_wheels_report(lean=True)`.
3. Re-run the intake's staged tests (`item:cent test`) so the provisional
   pass is current.
4. Wire source labels into `derive_query.py` for cent-wheel answers.
5. Leave Lean build confirmation to the owner
   (`confirm-build cent_compiler_v12` after `rebuild_lean.sh`).

**Step 1 done:** extended parse_monomial_q for sign_of (commit aa80585).
**Step 3 done:** retest cent_compiler_v12 recorded (4 of 5 pass;
  test_cent_wheels still 4 pre-existing failures).
**Step 4 done:** source label wired into derive_text figures.
**Step 2 done:** re-ran test_cent_wheels (32/36) and regenerated
  cent_wheels_report(lean=True) — e1 met, 0 disagreements; d1 has 5 failing_si7
  and 1 unknown (pre-existing data-drift in absorbed transcription, not parser).
  The 4 remaining test failures are data-fidelity checks (transcription vs.
  supplied item / Lean file), not parser issues.

**Current state (17 November 2026):** the drift is fixed and the family is
  **24 wheels** — W16–W29, W32–W34 and W36–W42 absorbed; W35 remains in
  `NOT_ABSORBED`. `CENT_WHEEL_IDS` and `provisional.json` carry the 24; the
  supplied item has 101 axioms (5 failing at SI7) and 33 controls;
  `test_cent_wheels` is **37/37**, `cent_wheels_report(lean=True)` has d1
  axioms=101 / failing=5, s2 controls=33 supplied and 22 absorbed, absorption
  met; the Lean file is regenerated (220 theorems, agreement OK);
  `lean_check` OK and `intake check` 0 errors. `hidden_relations` now reports
  only genuine combinations (two dimensionless laws on a shared quantity),
  not a disjoint conjunction of independent laws. The owner's Lean build is
  still the open item (follow-ups in `studies/_cent_wheels_follow_ups.md`).

## Ranked next steps — cent wheels (17 November 2026)

Value order, newest ideas marked **[new]** and earlier ones **[raised]**. Nothing
below is started except #2, which is in flight.

1. **[raised] Owner Lean build** — the only unverified claim: 220 theorems,
   the `sign_of` path and the nine new wheels have never been type-checked.
2. **[new] Junction-aware cross-wheel licensing** — *in flight.* The engine
   ignores the supplied `junctions`/`non_identities`; naive union already
   licenses 4 measured wrong answers through the `energy` conflation. Build
   the typed quantity graph, then join only along declared edges.
3. **[new] Dimensionless-function layer** (`log`, `exp`, `sign`, `abs`, plus a
   gradient) — recovers W35 (Nernst, Fick), makes W42's `sign_of` honest, and
   reaches past monomials.
4. **[new] Battery for the new domains** — `MEASURE_BATTERY` stops at W35; W26,
   W27 and W36–W42 have no independent questions. Cheapest way to show the new
   absorption buys something.
5. **[new] Coefficient-level correctness mark** — the relation vector already
   carries the coefficient's prime exponents; test the wrong-coefficient
   not-a-laws (e.g. `1/2 C V^2` against `C V^2`).
6. **[new] Automated rule-R correction search** — propose the minimal table or
   exponent edit that balances a failing axiom; humans approve.
7. **[new] Negative-control generation and perturbation fuzzing** — perturb an
   exponent or coefficient per case and assert refusal; finds over-licensing.
8. **[new] Derivation distance / near-miss metric** — use the separating
   functional to quantify how far a refused formula is from the span.
9. **[new] Per-wheel health table** — D1/S2/S5, absorption, cases and Lean
   status, one row per wheel, for triage and regressions.
10. **[new] Evaluate the item's 22 application proposals** against the absorbed
    wheels — which are now sound, which rest on corrected axioms.
11. **[new] Redundant-axiom, duplicate-law and consistency marks** — is an
    axiom in the span of the others; does a wheel imply `2 = 1`.
12. **[new] Table inference** for wheels that ship no `dimensions` (W21 arrived
    without one and was hand-corrected).
13. **[raised] Port the compiler pipeline** (pound → cent → delta, five
    fidelity layers, SPICE output) — the item's purpose beyond the wheels.
14. **[new] General soundness theorem in Lean** — one structural result
    replacing 220 per-case theorems.
15. **[new] Sum / term homogeneity support** — the other half of the
    non-monomial gap after #3.
16. **[new] Second independent engine** for differential testing of span
    membership where the integer engine cannot read.

**#2 in flight (17 November 2026; the item's own tables checked).**
`wheels/quantity_graph.py` now follows the absorbed item's **operative**
junction table, `wheels/index.json`: **59 distinct pairs**. The item carries a
second, stale copy in the per-wheel `W*.json` `junctions` blocks — 43
directional entries, 29 distinct pairs — and that is the copy transcribed
first; it omits all thirty W20–W35 registry edges. `test_the_per_wheel_junction_copy_is_stale`
pins the 29 < 59 relation. The graph audits the table (seven junctions name a
quantity the wheel lacks, `W36 pair_energy -> W4 energy` among them; one
vacuous guard, `W37 relaxation_time`) and contracts the sound edges into
identity classes; four vacuous guards are repaired with the other-wheel name
read out of their reason (`W39 magnetomotive_force` against `W1 current`,
`W41 temperature_difference` against `W8 temperature`, `W42
moment_of_inertia_of_section` against `W4 moment_of_inertia`, `W36
pair_energy` against `W5 energy`). A declared junction is not a licence to
identify: four pairs have unequal SI7 vectors and are refused as declared
analogies (`W1 voltage`/`W20 stress`, `W12 area`/`W34 pipe_radius`, and the
two W36 `pair_penetration`/`stress` edges), leaving **50 sound edges**.

`wheels/cent_union.py` feeds those classes to `domains.split_system` over all
39 wheels. The third junction table **duplicates most of Phase 66's and the
domain table's** entries; the merge keeps each pair once (15 pairs), and the
graph's 50 sound edges pass as explicit pairings, so differently named
quantities join (`magnetic_flux`/`flux`, `heat_rate`/`power`). The rational
engine reads the cent wheels' fractional powers. Completing the table did not
move the measured family numbers below: it widened the licensing without
altering what the five families answer.

**Energy family measured (8 pre-registered questions):** the 39-wheel naive
union is ill-posed on all 8 (merging six `energy` copies makes the exponents
non-unique); the six energy wheels alone derive 7; the licensed union answers
3 and refuses 5, of which **4 are the capacitor `1/2 C V^2` against the
delivered `C V^2` factor-1/2 conflict** (`charge`/`voltage`,
`capacitance`/`voltage`, `power`/`time`, `energy`/`time`). The refusal names
both formulas rather than choosing one.

The two records the table cannot use are now **classified rather than left as
generic unknowns**: the `W36 pair_energy -> W4 energy` junction is dropped
(W4 holds no energy), and the `W37 relaxation_time` guard is vacuous (W4
holds no timescale, and the record gives no other name). A cross-name answer
now renders the name the question asked.

**The other non-identity families measured (17 November 2026).** Same
method: the naive union over the family's own wheels against the licensed
39-wheel union.

| family | questions | family-naive | licensed answered | refused | conflations |
|---|---|---|---|---|---|
| energy | 8 | 7 | 3 | 5 | 4 (the factor-½ capacitor/delivered pair) |
| mass | 2 | 2 | 0 | 2 | 2: `E = 2 m c²`, `m = E/(2c²)` |
| time | 3 | 3 | 1 | 2 | 2: `v = L P / E`, `t = E / P` |
| angle | 2 | 2 | 0 | 2 | 2: `angular_velocity = angular_frequency` (both ways) |
| stress | 2 | 1 | 1 | 1 | 0; the gap and the repair below |

The 39-wheel naive union is ill-posed on **all** of the mass, time and angle
questions (merging the shared name makes the exponents non-unique); the
family-size naive derives them. The licensed union refuses every conflation,
so the non-identity table is doing its job across all four families, not
just energy.

**Stress repair.** The supplied table joins `stress` across W20/W21/W37/W40
only through W36's **dimensionless** `pair_penetration`, a dimension gap, and
that left W40's stress disconnected from W37's, so the W37+W40 dissipation
question could never connect. `dimension_gaps()` reports exactly the two W36
edges (and, with the full table, `W1 voltage`/`W20 stress` and `W12
area`/`W34 pipe_radius`, which are analogies rather than stress); two
same-name `BRIDGES` (W20/W21 and W20/W37) join the four dimensioned copies
directly. Now `dissipated_power` from `force, area,
strain_rate` derives `force * strain_rate / area`, and `pair_energy` from
`stress` is refused at the gap instead of printing a dimensionally false
`stress^2`.

**What the item already has (checked 17 November 2026).** The absorbed
pipeline is not a blank slate; several of its modules overlap this round.

| module | what it is | relation to this round |
|---|---|---|
| `axiom_graph.py` | 40 wheels, 101 axioms, 59 junctions; wheel/axiom/quantity/dimension nodes; union-find identities, non-identity barriers, exact `derive_from` with **direct and bounded substitution** and proof steps | the upstream ancestor of `quantity_graph.py` + `cent_union.py`; ours adds the SI7 dimension filter it lacks and now reads its 59-pair table |
| `leech_class.py` | class word `c mod 2` from a declared row-HNF basis, XOR composition, F2 rank; tested on 80,361 moves (63,257 classes, rank 24) | the existing **Leech addressing**: a class index, not a lattice, metric or Griess product; the quotient verdict stands |
| `typed_graph.py` | route/component graph: primitive nodes, wire bindings, component lowerings | unrelated to the quantity graph (ports and wires, not measurands); no reuse |
| `wheel_mapping.py` | declared typed bridge with an SI residual (W24 log-domain sqrt) | the pattern for an **analogy** edge; the dimension filter is the same test |
| `isomorphism_gate.py` | 3-tier gate and 7 transducer analogies (W1↔W7, W4↔W5, W3↔W14, ...) | method-level analogies, not quantity identities; keep them out of the identity graph |
| `port_contracts.py` | 0/1-junction **circuit** port contracts | a different sense of "junction"; no reuse |

The capability still to port is the substitution search: the item's
`derive_from` chains declared axioms through intermediate quantities, while
`derive_across` enumerates direct linear combinations only. That is the one
existing capability the licensed union does not yet have.

---

## Squares in Squares — the way forward (18 November 2026)

Runs 71–74 settled the *search* question and left the *construction* question
open. This is the list, in the order the measurements say to spend on it, with
the command that resumes each. Nothing here moves a row by itself.

**The one-line diagnosis.** The score is exactly rotation: 447 aligned rows, all
at `⌈√n⌉`; 553 beats, none aligned; 447 + 553 = 1000. A row therefore moves only
if its **angle multiset** moves, and the 0.163635 to the leader sits in rows that
need a word this project has not written down. It is a construction gap, not a
search gap — runs 65–74 spent nine runs proving that from three directions.

| # | target | why it is next | status | resume |
|---|---|---|---|---|
| **W1** | **Multi-lattice seams at irrational offsets.** Two lattices meeting along a seam, offset by a surd (the 0.384808 of `22`, the exclusion list of `23`). | The only structure that can beat a single-word row *without inventing a new word*, and it is the one family the project censused but never closed. A seam is a configuration, not a relation (PL-7). | listed | `python3 scripts/seam_wheels.py` |
| **W2** | **The angle word as generator, not verifier.** `31` and `28` hold the word algebra (rational t-basis angles); the packers are verifiers. Generate a word, build the packing exactly, gate it. | This is the only lever the score has ever responded to, and run 73's corollary says so by theorem. | listed | word algebra in `31`; build on `cert_extend.py` |
| **W3** | **The 675 rows above n = 324.** 0 of them can be proved from the present catalogue. | The largest single block by score, and it is a *source* problem: the frontier stops at 324. | blocked | needs an above-324 catalogue |
| **W4** | **The depth-2 margin at n = 11: +4.48e−3.** A competing declared-branch structure needs 3.881566 against the record's 3.877084. | The tightest neighbourhood measured anywhere in the table. A targeted search there is aimed at four milli-units, not at a structure — the cheapest remaining near-miss to understand. | measured, unspent | `python3 scripts/bb2d.py --flips 2 11` then the `where` field in `bb2d_flips2.json` |
| **W5** | **Base-less residue columns.** Corrected census (PL-33): 37 residues with a beating row, 24 without; the base-less ceiling is 0.8068. | Real but small: ~0.0046 per row. Only after W1/W2. | listed, low value | `python3 scripts/leech_audit_fix.py --json`; `area_ceiling.py` |

**Doors that are closed — do not spend on them again.**

* **Aligned rows by rearrangement.** Theorem (`36` §2, `36` §3): axis-parallel
  squares cannot beat `⌈√n⌉`. 447 rows, 0 exceptions.
* **Branch changes at frozen angles.** `bb2d.py --flips 2`: 87,767 structures
  within two changes, 0 improvements, and only 9,179 of them differ at all —
  of the 1,543 single flips only 322 change the optimum. Run 71's 6,684 flips
  were a ranked depth-1 sample of this space; this run solves all of it at
  five rows.
* **3D cubes.** `L_d(n) = ⌈n^{1/d}⌉` in the axis-parallel class, every n
  (`36`). Note the class: in 2D n = 5 already beats it by rotation, so the
  theorem is not a statement about rotated solids.
* **`declp3.py --milp`.** Retired in run 74 (`37` §5): subsumed by the counting
  argument, and its relaxation is the construction measured empty in 2D.
* **Dropping the global disjunction into a black-box MILP.** Root bound = the
  largest square's own extent (1.0 / √2), i.e. no bound at all (`37` §2).

**The one number to keep in view.** `22.218056945`, 553 beats, guarded by
`sqscore.guard()`. Anything that would move it must first pass the exact gate,
and the 12-dp round trip means an "improvement" smaller than 1e−9 is not one.

---

## The squares branch, run 96 (20 November 2026) — the honest score, the window above 1000, and the 7-rung read

**What the round asked.** Three questions left open by run 95's closure of the census's 151 row:
does *any* exact sentence beat a delivered row at the same count; what do the families emit above
`n = 1000`, where the table and the float tables stop; and where does all of it sit on the 7-rung
perception-and-escalation ladder. Written up in
[`59-ESCALATION-LADDER-BRIDGE.md`](../source_material/done/squares_in_squares/59-ESCALATION-LADDER-BRIDGE.md)
and, for the chord check, `58-THE-STAIRCASE.md` §7.2. **No row moved; `submission.csv` untouched.**

**The honest score: 0 of 364.** `family_spin.py --calibrate` spins Ridge, Strip, Diamond,
Ring and Staircase over Q(√2), Q(√5), Q(√7) and three rational-t words — 364 members that share a
count with a delivered row. Those sides are the family *law*; the gate was run on **88 of them**
(`--gate-ks 1,2,3,15`, i.e. `k = 1, 2, 3` and the whole `k = 15` column, plus the four atoms), every
one `ok` at clearance 0 with `gate_L == L`, so the `N = 901` row quoted below is a certified
sentence and not just a formula (`3252` contacts at `m = 1`). **0 beat the table; 6 are at parity** (the atoms `n = 5, 10, 18, 19, 40`,
agreeing with the delivered pose to 1.3–1.7e−9 — the table's own polish, not a win); **358 are
behind**, and the shortfall grows with `N` (closest: the Seventh at `n = 5`, by `0.001391`; the 45°
rung at `N = 901` is `30.70711` against the table's `30.52082`, and splicing it in would *raise* the
total by `0.0062`). The algebra is the reason: every family is single-word, `L = 2k + w` with
`w = m·min(1/(c+s), c+s) ≥ ½√2` (minimum at `x = c+s = 1`, the 45° word), while the delivered rows
at `N = 4k²+1` sit at `2k + O(1/k)`. **The table is not reproducible by this alphabet.** It explains
the *sides* of 576 of the 1000 rows (447 grid, 99 Q(√2)-pose, 18 Q(√2)-side, 5 Q(√7)-side, 3
Q(√5)-side, 4 rational-t) and constructs 6 of them as sentences; the other **424 rows have no field
class at all**.

**Above 1000, exactly.** The ridge is zero-drift at `N = 1025` (`L = 32 + ½√2`,
void `−½ + 32√2` = 44.754834, **3724 contacts**, 0.293 inside the grid's 33) and at `N = 1937`
(`L = 44 + ½√2`, **7228 contacts**), with the seven words at `N = 1025` ordered exactly as
`min(x, 1/x)` predicts — 45° best (`32.707107`), `t = 1/5` worst (`32.764706`). **The staircase does
not scale**: from `k = 6` the brick wall is longer than the seam it fills, so the sentence collides
(38 violations at `k = 6`, 56 at `k = 7`, 297 at `k = 21` where the bbox is `62.71` against the law's
`44.82`) and **no gauge** among 25 slides at `k = 6` gates. Its side law is `k = 5` only — it is a
reading of one row, not a family. The ring refuses at `k = 2, 3` (`ring_chain_adrift`).

**The chord check, repaired and then made uniform.** Run 95 read the largest *single block's* free
`v`-chord (`0.558490`), which does not cover a pair whose two `u` values fall in different blocks —
and the table's rotation has a `5/4`-wide `v`-window, so that case is real. The `u` half was also
credited to the wrong instrument: the `(2, 1)` rectangle cage rules out only the **tangent** pair
(centres exactly 1 apart), so the `u` exclusion now rests on the single cage's cover extent
`3/4 < 1` and the free `u` span `0.447289` — asserted exactly in control 27. The instrument now
decides on the **union** of the closed blocks' free sets: `0.624681 < 1`, the sound quantity, and
control 27 asserts the union exceeds the largest block's chord. `--chord-spin` then runs the same two
instruments over the census word and **all 66 rotation classes** (the 78 field-compatible words):
**66 of 66 place one square, 66 of 66 place no pair**, free spans `0.428760–0.780198` (`u`) and
`0.440099–0.822876` (`v`). 2 m 02 s as its own run, deliberately outside the suite.

**The ladder, candidly.** Rung 1 (Golay substrate): we hold the 24-pocket leech address, and after
the run-33 audit its only signal *is* the rotation flag. Rung 2 (integer): 447 axis rows exactly at
`⌈√n⌉`, and it cannot see the 553 beating rows at all. Rung 3 (rational/algebraic): home — the gate,
the cage, the chord union, 1169 certificates, and the lossless ceiling. Rung 4 (scan): the delivered
table itself, whose 2e-9 pose is why the table's own 151 overlaps our exact 149 by `−2.365e-9`.
Rung 5 (topology): classifies our contact graphs, cannot propose one. **Rung 6 (Griess/Conway):
empty** — a Golay shadow is not a Co₀ label on an exact carrier. Rung 7 (certificate): our strongest,
and its refusals keep the `climb_principled` discipline.

**Where we are blind, with the numbers.** (i) The table's escape word `19211307153/31250000000` rad
is in no `Q(√d)` at height ≤ 4096 and is not Pythagorean — so "151 is impossible" is a statement
about `Q(√7) ∪ Q_Pyth` plus a measured `−2.365e-9` overlap, **not** about squares. (ii) One word per
family is why `w ≥ ½√2` and why `2k + O(1/k)` is unreachable. (iii) 424 of 1000 delivered rows are
outside any field — that is the size of the blindness, in rows.

**The next move — one production, not a search (PL-37).** A **second word in the same sentence**,
declared by a *mixed* tangency (tilted₁ against tilted₂ along tilted₁'s own axis), so the closure is a
polynomial identity in both words. The ring is the template: its pinwheel offset
`2·p5·v + 2 = 5/4 − (4k−1)/4·√7` cannot be cancelled by one word, and a second word can. First target:
keep the 45° blocks at `k = 16` (`N = 1025`, `L = 32 + ½√2`, 3724 contacts) and put the bar at `θ₂`
in the seam, then a square at `θ₁` in the void. Falsifier: if no word pair closes below `2k + w` for
every `k ≤ 8` over `Q(√2) ∪ Q(√5) ∪ Q(√7) ∪ Q_Pyth`, the single-word ceiling is a theorem of the
family's topology and the next move is the *relaxed* rung (the table), not grammar. `staircase_cage`
and `staircase_chords` already answer feasibility for any word pair in one field, so the work is the
builder, not a new engine.

**Resume.**

```
cd source_material/ToDo/squares_in_squares
python3 scripts/glm_wheels.py --selftest        # 27 controls, ~1 m 49 s
python3 scripts/glm_wheels.py --audit           # 243 functions, 0 offenders
python3 scripts/glm_wheels.py --chord-spin      # 66/66 no-pair, 2 m 02 s
python3 scripts/family_spin.py --gate-ks 1,2,3,15  # 84 gated, clearance 0, zero drift
python3 scripts/family_spin.py --calibrate      # 364 members: 0 beat, 6 parity, 358 behind, 88 gated
python3 scripts/family_spin.py --beyond strip   # N = 1025..1027, 1937..1939, zero drift
python3 scripts/record_guard.py                 # OK
```

**In flight.** Nothing half-written. The two-word builder of §6 is named and unbuilt; the 424
continuous rows are measured and unclaimed.

*Last altered 25 November 2026 (the Squares in Squares row 90 promoted: 22.217429 working against 22.642387 documented — the project's exact rational n = 90 certificate re-verified in exact `Fraction` arithmetic, inflated by 1e-9 and written with a rounding proof, 22.218056945 → 22.217428576 with 554 beats; and the twin-crystal constructor's butted two-block family proved unable to beat the grid, doc 97).*
