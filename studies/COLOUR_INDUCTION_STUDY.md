# Colour induction and the frame plane — `tool induce` on colour grids and objects, `tool arc`, and `tool frame` in 1+2 dimensions

## Tier 0 — the coarse read

**Question.** Can the agreement gate of `tool induce` be carried from 0/1 grids to colour grids whose shape may change — and onto the 50 stored ARC tasks — without a wrong answer (part A), and can `tool frame` be widened to states `(E, px, py)` in 1+2 dimensions, reading the Thomas–Wigner rotation exactly (part B)?

**Verdict.** Partly. On colour grids the gate gives 0 wrong answers in its vocabulary but falls short of the declared coverage, and on the stored ARC tasks it answers only the 2 the vision stack solves, with 0 wrong — the vocabulary binds, not the gate; `tool frame` in 1+2 dimensions gives 0 wrong answers inside and outside its families and reads all 60 Thomas–Wigner queries with their exact Wigner rotation. A Phase 481 development measurement on the seen 50 stored ARC tasks (no held-out claim) widens the vocabulary by three exact families: 5 of 50 right, 0 wrong, 45 refused, and the retaken report holds 9 of 12 marks (R2 and R3 now met; C3, C4 and L missed). A Phase 488 development measurement on the same seen 50 stored ARC tasks (no held-out claim) widens the vocabulary by three further exact families: 8 of 50 right, 0 wrong, 42 refused, and the retaken report still holds 9 of 12 marks (C3, C4 and L missed; the 200 binary tasks and synthetic figures are unchanged). A Phase 489 development measurement on the same seen 50 stored ARC tasks (no held-out claim) adds one exact operator, `bar_of_objects`: the 50 stored tasks stay 8 of 50 right, 0 wrong, 42 refused; outside the vocabulary 65 right, 0 wrong, 295 refused of 360; and the retaken report holds 10 of 12 marks (C3 now met; C4 and L missed; the 200 binary tasks and in-vocabulary figures are unchanged). A Phase 490 development measurement on the same seen 50 stored ARC tasks (no held-out claim) moves `count_bar` into the in-vocabulary set and adds the fresh out-of-vocabulary family `diagonal_line`: the 50 stored tasks stay 8 of 50 right, 0 wrong, 42 refused; in vocabulary 1,003 right, 0 wrong, 167 refused of 1,170; outside the vocabulary 0 right, 0 wrong, 360 refused of 360; and the retaken report holds 10 of 12 marks (C3 now tests a rule outside the vocabulary; C4 and L missed; the 200 binary tasks are unchanged). A Phase 491 development measurement on the same seen 50 stored ARC tasks (no held-out claim) adds the fresh out-of-vocabulary span-rule family `recolour_by_exact_size`: the 50 stored tasks stay 8 of 50 right, 0 wrong, 42 refused; in vocabulary 1,003 right, 0 wrong, 167 refused of 1,170; outside the vocabulary 0 right, 0 wrong, 450 refused of 450; the span rule prevents 90 wrong answers at a cost of 15, so C4 is now met; and the retaken report holds 11 of 12 marks (only L missed; the 200 binary tasks are unchanged). A Phase 492 development measurement on the same seen 50 stored ARC tasks (no held-out claim) adds a bounded chain ladder of three and four steps over the 11 cell-permutation operators and the fresh in-vocabulary families `chain3` and `chain4`: the 50 stored tasks stay 8 of 50 right, 0 wrong, 42 refused; in vocabulary 1,183 right, 0 wrong, 167 refused of 1,350; outside the vocabulary 0 right, 0 wrong, 450 refused of 450; the chain tier answers both fresh families 90 right each with 0 wrong, tries 324,038 extensions over 544 queries and stays within its 64-state bound on every measured task; and the retaken report holds 11 of 12 marks (only L missed; the 200 binary tasks are unchanged). A Phase 493 development measurement on the same seen 50 stored ARC tasks (no held-out claim) adds one per-object operator `lift_objects`, which moves each 4-connected object up by its own height: the 50 stored tasks read 9 of 50 right, 0 wrong, 41 refused (`5521c0d9` is the new right task); in vocabulary 1,183 right, 0 wrong, 167 refused of 1,350; outside the vocabulary 0 right, 0 wrong, 450 refused of 450; the invariant reading skips 640,627 hypotheses over 1,800 queries with 0 verdicts changed; and the retaken report holds 11 of 12 marks (only L missed; the 200 binary tasks are unchanged). A Phase 494 development measurement on the same seen 50 stored ARC tasks (no held-out claim) adds one exact line-drawing operator, `lines_to_hub`, which draws a straight line from each single-cell marker aligned with the one multi-cell object (the hub) to the hub's edge: the 50 stored tasks read 10 of 50 right, 0 wrong, 40 refused (`d43fd935` is the new right task); in vocabulary 1,183 right, 0 wrong, 167 refused of 1,350; outside the vocabulary 0 right, 0 wrong, 450 refused of 450; the invariant reading skips 641,709 hypotheses over 1,800 queries with 0 verdicts changed; and the retaken report holds 11 of 12 marks (only L missed; the 200 binary tasks are unchanged). A Phase 495 development measurement on the same seen 50 stored ARC tasks (no held-out claim) measures one fitted 3x3 local background rule as a candidate family, kept out of the shipped vocabulary under a declared decision rule: the candidate fits 1 stored task (`396d80d7`) and answers 0 stored tasks right and 0 wrong, so the stored tally stays 10 of 50 right, 0 wrong, 40 refused; with the candidate added it would lose 31 answered in-vocabulary queries (1,183 to 1,152), so it is not shipped and the shipped tallies stay as Phase 494. A Phase 496 development measurement on the same seen 50 stored ARC tasks (no held-out claim) adds the ask for a grid that shows the unread 3x3 neighbourhoods of the Phase 495 candidate: on the 1,800 synthetic queries 32 queries have the candidate leaving local neighbourhoods unread on the query and, with the task's true rule as oracle at 3 asks, the ask loop answers 25 right, 0 wrong and 7 still refused in 54 asks; on `396d80d7` the declared probe pool holds 16 grids and the first shows the first missing key at its centre; the stored tally stays 10 right, 0 wrong, 40 refused, the candidate stays not shipped, and 5 of 6 marks are met as written (H2 missed on its no-output clause, recorded in §19). A Phase 497 development measurement on the same seen 50 stored ARC tasks (no held-out claim) works out what the 7 still-refused candidate-unread synthetic queries of Phase 496 need, using only the declared machinery: 3 are answered right by more local probes alone (6, 4 and 4 asks), 1 needs 1 local ask that refutes the candidate and then 1 shipped ask, and 3 need 4, 4 and 2 local asks and then 5 separating asks from the declared pools each; all 7 are answered right, 0 wrong, in 41 asks, the candidate stays not shipped and the shipped tallies stay as Phase 496, with all 6 marks met. A Phase 498 development measurement on the same seen 50 stored ARC tasks (no held-out claim) defines a candidate structured local-rule class with few parameters, `local_rule_small` (728 rules in four shapes): it fits 0 stored tasks and answers 0 stored tasks right, and with it added the synthetic set would lose 11 answered queries, so it is measured and not shipped; the shipped tallies stay as Phase 497 and the retaken report holds 11 of 12 marks. A Phase 499 development measurement on the seen tasks (no held-out claim) adds a readable frame probe for the wrong-but-fitting local table `local_rule_3x3`: on the 3 `enclosed_fill` queries that needed 5 separating asks each in §20, one readable frame contradicts the candidate by output in 1 ask each, so all 7 still-refused queries are answered right, 0 wrong, in 29 asks (12 fewer); nothing is shipped and the shipped tallies stay as Phase 498. A Phase 500 development measurement on the seen tasks tests a demonstration-invariant refutation of wrong-but-fitting survivors: 11 queries and 17 survivors are refuted (9 wrong on the query, 8 right), 4 `complete_h` right answers are gained, 4 `chain4` right answers are lost and 1 wrong `translate_right` answer appears outside, so it is measured and not shipped (marks H1, H2, H4, H5 and E1 met, H3 missed on an arithmetic slip; 10 accidental-invariant rows). A Phase 501 development measurement on the seen tasks measures the declared asking continuation over the 147 in-vocabulary askable refusals: 137 right, 0 wrong, 10 still refused, in 156 asks, lifting in-vocabulary coverage from 1,183 right, 0 wrong, 167 refused to 1,320 right, 0 wrong, 30 refused of 1,350; the shipped ask alone answers the same 137 right in 151 asks and the frame probe asks 0; nothing is shipped. A Phase 503 development measurement on the seen tasks applies a fixed shipping rule to the seven measured candidates of Phases 495–502: the count-probe ordering of Phase 502 ships as the default of `ask_choice`, `ask_text` and `ask_loop` (147 right, 0 wrong, 0 refused, 149 asks on the 147 askable in-vocabulary queries against the legacy 137 right, 0 wrong, 10 refused, 151 asks; coverage 1,330 right, 0 wrong, 20 refused of 1,350; cost bound 26 candidate grids per ask, 78 per query), and the other six candidates stay out (both local-rule families, the local-rule ask, the frame probe, invariant refutation and the asking continuation); the stored §18–§25 blocks stay as the record with explicit legacy controls. A Phase 504 development measurement on the seen tasks diagnoses and measures the 20 governed in-vocabulary refusals left after Phase 503 (15 `untested`, 5 `unsolved`): the candidate family `half_logic_zero` answers the 5 `unsolved` right in 0 asks and a readable fitted probe answers the 15 `untested` right in 15 asks; alone 5 right or 15 right, together 20 right, 0 wrong, 0 refused in 15 asks (5 in 0 asks); nothing is shipped (shipped solver 1,183 right, 0 wrong, 167 refused; shipped ask coverage 1,330 right, 20 refused; report 11 of 12 marks with only L missed; marks H1–H5 and E1 all 6 met; combined in vocabulary 1,203 right, 0 wrong, 147 refused; outside combined 0 right, 0 wrong, 450 refused with 90 asks; candidate-only ARC 10 right, 0 wrong, 40 refused; focused tests 108).

**Deciding figure.** Part A 8 of 12 marks (C2, C4, R2, R3 missed): 683 right, 0 wrong, 397 refused of 1,080 in-vocabulary queries; 302 of 360 at three demonstrations; ARC 2 of 50 right, 0 wrong. Phase 481 development measurement (seen tasks): 5 of 50 right, 0 wrong, 45 refused; 938 right, 0 wrong, 142 refused of 1,080 in vocabulary; 9 of 12 marks. Phase 488 development measurement (seen tasks): 8 of 50 right, 0 wrong, 42 refused; 938 right, 0 wrong, 142 refused of 1,080 in vocabulary; 28 right, 10 wrong, 322 refused of 360 outside; binary 200 of 200; 9 of 12 marks. Phase 489 development measurement (seen tasks): 8 of 50 right, 0 wrong, 42 refused; 938 right, 0 wrong, 142 refused of 1,080 in vocabulary; 65 right, 0 wrong, 295 refused of 360 outside; binary 200 of 200; 10 of 12 marks. Phase 490 development measurement (seen tasks): 8 of 50 right, 0 wrong, 42 refused; 1,003 right, 0 wrong, 167 refused of 1,170 in vocabulary; 0 right, 0 wrong, 360 refused of 360 outside; binary 200 of 200; 10 of 12 marks. Phase 491 development measurement (seen tasks): 8 of 50 right, 0 wrong, 42 refused; 1,003 right, 0 wrong, 167 refused of 1,170 in vocabulary; 0 right, 0 wrong, 450 refused of 450 outside; binary 200 of 200; 11 of 12 marks (only L missed); the span rule prevents 90 wrong answers at a cost of 15. Phase 492 development measurement (seen tasks): 8 of 50 right, 0 wrong, 42 refused; 1,183 right, 0 wrong, 167 refused of 1,350 in vocabulary; 0 right, 0 wrong, 450 refused of 450 outside; binary 200 of 200; 11 of 12 marks (only L missed); the bounded chain ladder answers `chain3` and `chain4` 90 right each, tries 324,038 extensions over 544 queries and stays within 64 states after a step. Phase 493 development measurement (seen tasks): 9 of 50 right, 0 wrong, 41 refused; 1,183 right, 0 wrong, 167 refused of 1,350 in vocabulary; 0 right, 0 wrong, 450 refused of 450 outside; binary 200 of 200; 11 of 12 marks (only L missed); the per-object lift operator answers `5521c0d9` right and leaves the stored synthetic figures unchanged. Phase 494 development measurement (seen tasks): 10 of 50 right, 0 wrong, 40 refused; 1,183 right, 0 wrong, 167 refused of 1,350 in vocabulary; 0 right, 0 wrong, 450 refused of 450 outside; binary 200 of 200; 11 of 12 marks (only L missed); the line-drawing operator answers `d43fd935` right and leaves the stored synthetic figures unchanged. Phase 495 development measurement (seen tasks): 10 of 50 right, 0 wrong, 40 refused; 1,183 right, 0 wrong, 167 refused of 1,350 in vocabulary; 0 right, 0 wrong, 450 refused of 450 outside; binary 200 of 200; 11 of 12 marks (only L missed); the fitted 3x3 local-rule candidate fits 1 stored task (`396d80d7`), answers 0 stored tasks right, and would cost 31 answered in-vocabulary queries (1,152 right, 0 wrong, 198 refused with it added), so it is measured and not shipped. Phase 496 development measurement (seen tasks): 10 of 50 right, 0 wrong, 40 refused; 1,183 right, 0 wrong, 167 refused of 1,350 in vocabulary; 0 right, 0 wrong, 450 refused of 450 outside; binary 200 of 200; 11 of 12 marks (only L missed); the local-neighbourhood ask answers 25 of 32 candidate-unread synthetic queries right, 0 wrong, 7 still refused, in 54 asks at 3 asks; 5 of 6 marks met as written (H2 missed on its no-output clause). Phase 497 development measurement (seen tasks): 10 of 50 right, 0 wrong, 40 refused; 1,183 right, 0 wrong, 167 refused of 1,350 in vocabulary; 0 right, 0 wrong, 450 refused of 450 outside; binary 200 of 200; report 11 of 12 marks (only L missed); all 7 still-refused candidate-unread synthetic queries are answered right, 0 wrong, in 41 asks by the declared continuation (3 need more local probes, 1 the shipped ask, 3 separating asks); 6 of 6 marks met. Phase 498 development measurement (seen tasks): stored ARC 10 right, 0 wrong, 40 refused; 1,183 right, 0 wrong, 167 refused of 1,350 in vocabulary; the structured local-rule class `local_rule_small` fits 0 stored tasks and 20 synthetic queries (own 5 right, 11 wrong, 4 unread), with it added 1,172 right, 0 wrong, 178 refused, so it is measured and not shipped; 11 of 12 marks (only L missed); 6 of 6 study marks met. Phase 499 development measurement (seen tasks): stored ARC 10 right, 0 wrong, 40 refused; 1,183 right, 0 wrong, 167 refused of 1,350 in vocabulary; the readable frame probe tests the wrong-but-fitting local table in 1 ask on each of the 3 `enclosed_fill` queries (5 separating asks each in §20), so all 7 still-refused queries are answered right, 0 wrong, in 29 asks (25 local, 1 shipped, 3 frame); nothing is shipped; 11 of 12 marks (only L missed); 6 of 6 study marks met. Part B 8 of 8 marks at the second take: 536 right, 0 wrong of 1,080 inside the families, 0 wrong of 360 outside; Thomas–Wigner 60 of 60. Phase 500 development measurement (seen tasks): demonstration-invariant refutation measured and not shipped; 11 queries and 17 survivors refuted (9 wrong, 8 right); in vocabulary 1,183 right, 0 wrong, 167 refused (unchanged: 4 gained and 4 lost); outside 0 right, 1 wrong, 449 refused; 9 changed queries; 10 accidental-invariant rows; stored ARC 10 right, 0 wrong, 40 refused; binary 200 of 200; report 11 of 12 marks (only L missed); 5 of 6 study marks met (H3 missed). Phase 501 development measurement (seen tasks): the declared asking continuation on 147 in-vocabulary askable refusals answers 137 right, 0 wrong, 10 still refused, 156 asks; coverage 1,183 to 1,320 right of 1,350 (0 wrong, refused 167 to 30); the shipped ask alone 137 right, 151 asks; frame probe 0 asks; nothing shipped; stored ARC 10 right, 0 wrong, 40 refused; binary 200 of 200; report 11 of 12 marks (only L missed); 6 of 6 study marks met. Phase 502 development measurement (seen tasks): the 10 `count_bar` in-vocabulary refusals diagnosed (8 of the 9 `unsolved` end on a first probe holding colour 1 not in the query with 0 survivors predicting the reply; `2/5` second probe colour 1 leaves 0 survivors; `2/29` 27 survivors `no_input`) and a declared count-probe ordering (measured, not shipped) answers all 10 right in 10 asks and all 147 askable right in 149 asks; coverage 1,183 to 1,330 right of 1,350 (0 wrong, refused 167 to 20); nothing shipped; stored ARC 10 right, 0 wrong, 40 refused; binary 200 of 200; report 11 of 12 marks (only L missed); 6 of 6 study marks met. Phase 503 development measurement (seen tasks): the count-probe ask ordering is shipped as the default of `ask_choice`, `ask_text` and `ask_loop` (legacy with `count_probes=False`); 147 right, 0 wrong, 0 refused, 149 asks over the 147 askable in-vocabulary queries (legacy 137 right, 10 refused, 151 asks); coverage 1,330 right, 0 wrong, 20 refused of 1,350; fixed tasks `mirror_h` 2024 `120/000` and `recolour_by_size` 2023 `990/000/009` right in 1 ask; the other six measured candidates stay not shipped; stored ARC 10 right, 0 wrong, 40 refused; binary 200 of 200; report 11 of 12 marks (only L missed); 6 of 6 study marks met; focused tests 107, 32 in `test_colour_induction.py`. Phase 504 development measurement (seen tasks): the 20 governed refusals (15 `untested`, 5 `unsolved`); `half_logic_zero` alone 5 right in 0 asks, probe alone 15 right in 15 asks, together 20 right, 0 wrong, 15 asks (5 in 0 asks); combined in vocabulary 1,203 right, 0 wrong, 147 refused of 1,350; outside combined 0 right, 0 wrong, 450 refused with 90 asks; candidate-only ARC 10 right, 0 wrong, 40 refused; nothing shipped; report 11 of 12 marks (only L missed); 6 of 6 study marks met; focused tests 108, 33 in `test_colour_induction.py`.

**Recomputed by.** (hand-written argument; nothing to recompute)

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Last altered 24 December 2026 (Phase 501 measured: §24 records the measured figures, marks H1–H5 and E1 all 6 met; the declared asking continuation (local probes, shipped ask, readable frame probe) over the 147 in-vocabulary askable refusals — 24 unread and 123 ambiguous; the request's 148 is 24 unread plus 124 ambiguous over both sets, the extra ambiguous out of vocabulary — answers 137 right, 0 wrong, 10 still refused in 156 asks (10 local, 146 shipped, 0 frame), lifting in-vocabulary coverage from 1,183 right, 0 wrong, 167 refused to 1,320 right, 0 wrong, 30 refused of 1,350; the 10 still refused are all `count_bar` ambiguous (9 `unsolved`, 1 `ambiguous` with 27 survivors); the shipped ask alone answers the same 137 right in 151 asks, local probes alone 5 right in 10 asks and the frame probe alone 0 right in 0 asks; nothing is shipped and the shipped tallies stay as Phase 500; report fresh (`source_digest 3a021771…5751`), 11 of 12 report marks with only L missed).*

*Last altered 24 December 2026 (Phase 502 measured: §25 records the measured figures, marks H1–H5 and E1 all 6 met; the 10 `count_bar` in-vocabulary refusals of §24 are diagnosed under the shipped ask — 9 `unsolved` with 0 survivors and `count_bar` 2/29 `ambiguous` with 27 survivors and `no_input` true, 8 of the 9 `unsolved` ending on a first probe that holds colour 1 not in the query with 0 survivors predicting the true reply — and the declared count-probe ordering (`count_probe_pool`, `count_ask_choice`, `count_ask_loop`; 3x3 single-colour probes ahead of the existing declared pools with the Phase 483 choice rule) answers all 10 right, 0 wrong, 0 refused in 10 asks (1 each) and all 147 askable in-vocabulary queries right, 0 wrong, 0 refused in 149 asks (145 in 1 ask, `count_bar` 2/8 and 2/27 in 2); in-vocabulary coverage rises from 1,183 right, 0 wrong, 167 refused to 1,330 right, 0 wrong, 20 refused of 1,350 (the 15 `untested` and 5 `unsolved` governed refusals remain); the shipped ask over the 147 stays 137 right, 0 wrong, 10 refused, 151 asks; nothing is shipped, `FITTED` 9 families, `operators()` 35 and `chain_steps()` 11; report retaken fresh (`source_digest c50ad837...03ff`), 11 of 12 marks (only L missed), §19–§24 blocks unchanged; focused tests 106 and 31 in `test_colour_induction.py`; no hold changed).*

*Last altered 24 December 2026 (Phase 503 measured: §26 records the measured figures, marks H1–H5 and E1 all 6 met; the declared shipping rule ships the count-probe ordering of §25 as the default of `ask_choice`, `ask_text` and `ask_loop` (`count_probes=True`; `count_probes=False` keeps Phase 484 legacy) and keeps the other six measured candidates out (`local_rule_3x3`, `local_rule_ask`, `local_rule_small`, `frame_ask`, `invariant_refute`, `ask_coverage`). Shipped ask over the 147 askable in-vocabulary queries: 147 right, 0 wrong, 0 refused, 149 asks against legacy 137 right, 0 wrong, 10 refused, 151 asks; coverage 1,330 right, 0 wrong, 20 refused of 1,350; the 1,080-query subset 122 right in 122 asks against legacy 123 asks; fixed tasks `mirror_h` 2024 `120/000` and `recolour_by_size` 2023 `990/000/009` right in 1 ask; cost bound 26/78; `shipping_decision` stored; §18–§25 blocks unchanged with legacy controls; report fresh (`source_digest 9b4af7a1…1fea`), 11 of 12 report marks (only L missed); live conversation 147 right, 0 wrong, 0 refused, 149 replies, total 1,330 right, 20 refused; live evaluation helpers/tests moved, stored `_derived` reports unchanged; focused tests 107, 32 in `test_colour_induction.py`; `FITTED` 9, operators 35, chain steps 11; iron catch test and holds unchanged).*

*Last altered 24 December 2026 (Phase 505 measured: §28.1 records the measured figures, marks H1–H5 and E1 all 6 met; both §27 candidates ship — `half_logic_zero` joins `FITTED` as its 10th family (`FITTED_LEGACY` 9 exported) and the readable fitted probe becomes the `untested` path of `ask_choice`, `ask_text` and `ask_loop` (`governed_probes=True` default; `governed_probes=False` keeps Phase 503); the shipped solver reads 1,188 right, 0 wrong, 162 refused of 1,350 in vocabulary, outside 0/0/450, ARC 10/0/40 seen; the full shipped ask over 1,350 reads 1,350 right, 0 wrong, 0 refused in 164 asks and outside 0/0/450 in 91 asks; §18–§27 blocks stay unchanged with legacy controls; the report is fresh at digest 6725041b…e4b8, 11 of 12 marks with only L missed).*

*Last altered 24 December 2026 (Phase 504 measured: §27.1 records the measured figures, marks H1–H5 and E1 all 6 met; the 20 governed in-vocabulary refusals left after Phase 503 are 15 `untested` (`colour_map` 2/5, 2/7, 2/20, 2/21; `recolour_by_size` 2/1, 2/5, 2/8, 2/10, 2/12, 2/15, 2/18, 2/19, 2/22, 2/24; `half_logic` 2/25) and 5 `unsolved` (`half_logic` 2/7, 2/10, 3/7, 3/22, 4/29); the candidate family `CANDIDATE_HALF` (`half_logic_zero`) answers the 5 `unsolved` right in 0 asks (5 right, 0 wrong, 15 refused on the 20; in vocabulary 1,188 right, 0 wrong, 162 refused; outside 0/0/450; ARC 10/0/40), the readable fitted probe (`governed_probe_pool`, `governed_ask_choice`, `governed_ask_loop`) with shipped `FITTED` answers the 15 `untested` right in 15 asks (15 right, 0 wrong, 5 refused; in vocabulary 1,198 right, 0 wrong, 152 refused; outside 0/0/450 with 90 asks), and together they answer all 20 right, 0 wrong, 0 refused in 15 asks (5 in 0 asks, 15 in 1 ask; in vocabulary 1,203 right, 0 wrong, 147 refused; outside 0/0/450 with 90 asks; first probe `08/07 -> 94/98`, `half_logic` 2/25 `0005202/0405202/0005222 -> 000/010/000`); nothing is shipped and the shipped tallies stay as Phase 503; stored `governed_refusals` block added; report fresh at `source_digest 2b024af8…5767`, 11 of 12 marks (only L missed), §18–§26 blocks unchanged; focused tests 108, 33 in `test_colour_induction.py`; `FITTED` 9, operators 35, chain steps 11; holds, calibration gates and iron catch test unchanged).*

*Pre-registration 24 December 2026 (Phase 505: §28 fixes a shipping decision rule for the two measured candidates of §27 — the zero-off half family `half_logic_zero` (`CANDIDATE_HALF`) and the readable fitted probe (`governed_probe_pool`, `governed_ask_choice`, `governed_ask_loop`) — declares that both ship when they pass: `FITTED` grows from 9 to 10 families with `half_logic_zero`, `FITTED_LEGACY` keeps the nine-family control, and `ask_choice`, `ask_text` and `ask_loop` take `governed_probes=True` default with a `governed_probes=False` legacy control so the stored §18–§27 blocks stay unchanged; records the decision in a `governed_shipping` block; and fixes marks H1–H5 and E1 before any code edit or wider solver run).*

*Pre-registration 24 December 2026 (Phase 504: §27 takes the 20 governed in-vocabulary refusals left after Phase 503 — 15 `untested` and 5 `unsolved` that the shipped ask never reaches — declares the measured candidate family `half_logic_zero` (held as `CANDIDATE_HALF`) and a readable fitted probe loop (`governed_probe_pool`, `governed_ask_choice`, `governed_ask_loop`), measures each mechanism alone and together on the 20, the 1,350 in-vocabulary queries, the 450 outside queries and the 50 stored ARC tasks, ships nothing, records a `governed_refusals` block, and fixes marks H1–H5 and E1 before any code edit or wider solver run).*

*Pre-registration 24 December 2026 (Phase 503: §26 fixes a shipping decision rule for the measured and unshipped candidates of §18–§25, declares the count-probe ask ordering of §25 shipped into `ask_choice`, `ask_text` and `ask_loop` with an explicit legacy control, keeps the other six measured candidates out, measures the decision in a `shipping_decision` block, and fixes marks H1–H5 and E1 before any code edit or wider solver run).*

*Pre-registration 24 December 2026 (Phase 502: §25 works out why a true reply still leaves the 10 `count_bar` in-vocabulary refusals `unsolved` or `ambiguous` in §24, declares a single-colour 3x3 count-probe pool put ahead of the existing declared pools with the Phase 483 choice rule, measures the diagnosis and the new probe and ask ordering on the 10 and the 147 askable queries, ships nothing, and fixes marks H1–H5 and E1 before any code edit or wider solver run).*

*Pre-registration 24 December 2026 (Phase 501: §24 takes the asking question left by §19–§22 — how far the declared asking continuation (local probes, the shipped ask and the readable frame probe) lifts coverage over the refused in-vocabulary synthetic queries, and at what ask cost — measures the fixed chain on every in-vocabulary askable refusal (147 measured: 24 unread and 123 ambiguous; the request's 148 counts the 1 out-of-vocabulary ambiguous query with the 24 unread), measures each stage alone as a control, ships nothing, and fixes marks H1–H5 and E1 before any code edit or wider solver run).*

*Pre-registration 23 December 2026 (Phase 500: §23 takes the first fresh idea at rank 2 of the Phase 499 brainstorm — test a wrong-but-fitting hypothesis with the invariants every demonstration keeps, shape, colour counts and no new colour, so a candidate can be refused without asking anyone — and declares `invariant_breaks` and `refute_by_invariant` on the survivors of a reading, measures the refined gate against the shipped gate over the 1,800 synthetic queries and the 50 stored ARC tasks with the shipped fitted set and with each local-rule candidate added, counts accidental invariants, ships only under a declared decision rule, and fixes marks H1–H5 and E1 before any code edit or wider solver run).*

*Last altered 23 December 2026 (Phase 500 measured: §23 records the measured figures; marks H1, H2, H4, H5 and E1 met and **H3 missed** as written (5 of 6 met), because the pre-registered mark stated the refined in-vocabulary tally as 1,187 right, 163 refused and 0 refuted survivors right; measured, the 4 `complete_h` right gains and 4 `chain4` right losses cancel so the inside tally stays 1,183 right, 0 wrong, 167 refused, and 8 of the 17 refuted survivors were right on the query, recorded without revision). The demonstration-invariant test (`invariant_breaks`, `refute_by_invariant`) with the shipped fitted set refutes 11 queries and 17 survivors (9 wrong on the query, 8 right), gains 4 `complete_h` right answers, loses 4 `chain4` right answers and adds 1 wrong `translate_right` answer outside; 10 accidental-invariant rows show why demo-kept invariants are not laws; the decision rule refuses it: measured and not shipped, stored ARC 10 right of 50, report 11 of 12 marks with only L missed).*

*Last altered 23 December 2026 (Phase 499 measured: §22 records the measured figures, marks H1–H5 and E1 all 6 met; the readable frame probe (`frame_probe_pool`, `frame_ask_choice`, `frame_ask_loop`) tests the wrong-but-fitting local table `local_rule_3x3` in 1 ask on each of the 3 `enclosed_fill` queries that needed 5 separating asks each in §20 (`2/4` in 1 ask after 4 local asks, `2/21` in 1 ask after 4, `3/27` in 1 ask after 2), so all 7 still-refused queries of §20 are answered right, 0 wrong, in 29 asks (25 local, 1 shipped, 3 frame, 12 fewer than §20); nothing is shipped and the shipped tallies stay as Phase 498, report 11 of 12 marks with only L missed).*

*Pre-registration 23 December 2026 (Phase 499: §22 takes the open item named at the end of §20 and §21 — a way to test a wrong-but-fitting hypothesis sooner than the Phase 497 five separating asks — and declares a readable frame probe for the local-rule candidate `local_rule_3x3`: frames of height and width 3 to 5 whose one-cell border is one colour and whose interior is background, kept only when the candidate can fully read them, and asked only when its reply differs from another survivor's reply, with marks H1–H5 and E1 fixed before any code edit or wider solver run).*

*Last altered 23 December 2026 (Phase 498 measured: §21 records the measured figures, marks H1–H5 and E1 all 6 met; the structured local-rule class `local_rule_small` (held as `CANDIDATE_SMALL`, not in `FITTED`) holds 728 rules in four shapes and fits 0 of the 50 stored tasks, so the stored tally stays 10 right, 0 wrong, 40 refused; on the 1,800 synthetic queries it fits 20 queries and its own answer is 5 right, 11 wrong, 4 unread, and with it added the in-vocabulary set would read 1,172 right, 0 wrong, 178 refused (losing 11 answered queries), so it is measured and not shipped; the shipped tallies stay as Phase 497, report 11 of 12 marks with only L missed).*

*Pre-registration 23 December 2026 (Phase 498: §21 takes the first open option named at the end of §18.1 and repeated in §20 — a structured local-rule class with only a few parameters — and defines the candidate family `local_rule_small` (held as `CANDIDATE_SMALL`) with four small rule shapes over the eight neighbours, measures it on the seen 50 stored ARC tasks and the 1,800 synthetic queries, keeps it out of the shipped vocabulary under a declared decision rule, and fixes marks H1–H5 and E1 before any code edit or wider solver run).*

*Last altered 23 December 2026 (Phase 497 measured: §20 records the measured figures, marks H1–H5 and E1 all 6 met; the 7 still-refused candidate-unread synthetic queries of §19 are `complete_h` 2/3 and 4/2, `recolour_by_size` 2/14 and `enclosed_fill` 2/4, 2/17, 2/21 and 3/27; 3 are answered right by more local probes alone (6, 4 and 4 asks), 1 by 1 local ask that refutes the candidate and 1 shipped ask, and 3 by 4, 4 and 2 local asks and then 5 separating asks from the declared pools each; all 7 of 7 are answered right, 0 wrong, in 41 asks (25 local, 1 shipped, 15 separating); the candidate stays not shipped and the shipped tallies stay as Phase 496: stored ARC 10 right, 0 wrong, 40 refused, in vocabulary 1,183 right, 0 wrong, 167 refused of 1,350, outside 0 right, 0 wrong, 450 refused of 450, invariant skipped 641,709 with 0 verdicts changed, report 11 of 12 marks with only L missed).*

*Pre-registration 23 December 2026 (Phase 497: §20 takes the 7 still-refused candidate-unread synthetic queries of §19, works out what each one needs — more local probes, the shipped ask after a refuted candidate, or separating asks from the declared pools — by measurement only, ships nothing new, and fixes marks H1–H5 and E1 before any code edit or wider solver run).*

*Last altered 23 December 2026 (Phase 496 measured: §19 records the measured figures, marks H1, H3–H5 and E1 met and H2 met in part — its no-output clause was mis-stated and is recorded as missed, so 5 of 6 marks as written; the local-neighbourhood ask of the candidate family `local_rule_3x3` answers 25 of 32 candidate-unread synthetic queries right with 0 wrong, 7 still refused, in 54 asks at 3 asks, and on `396d80d7` the declared pool holds 16 probes whose first shows the first missing key at its centre; the candidate stays not shipped and the shipped tallies stay as Phase 495: stored ARC 10 right, 0 wrong, 40 refused, in vocabulary 1,183 right, 0 wrong, 167 refused of 1,350, outside 0 right, 0 wrong, 450 refused of 450, invariant skipped 641,709 with 0 verdicts changed, report 11 of 12 marks with only L missed).*

*Pre-registration 23 December 2026 (Phase 496: §19 takes the next step named in §18, adding an ask for a grid that shows the unread 3x3 local neighbourhoods of the Phase 495 candidate family `local_rule_3x3`, measuring the ask with the true rule as oracle on the synthetic sets and structurally on the stored task `396d80d7`, keeping the candidate not shipped and the shipped ask loop unchanged, and fixes marks H1–H5 and E1 before any code edit or wider solver run).*

*Last altered 23 December 2026 (Phase 495 measured: §18 records the measured figures, marks H1–H5 and E1 all met, and the evidence that the 50 stored tasks are seen, not held out; the fitted 3x3 local background rule fits 1 stored task (`396d80d7`, 52 keys, 16 unread on its query, leave-one-out failing), answers 0 stored tasks right and would cost 31 answered in-vocabulary queries, so it is measured and not shipped; the shipped tallies stay as Phase 494: stored ARC 10 right, 0 wrong, 40 refused, in vocabulary 1,183 right, 0 wrong, 167 refused of 1,350, outside 0 right, 0 wrong, 450 refused of 450, invariant skipped 641,709 with 0 verdicts changed, report 11 of 12 marks with only L missed).*

*Pre-registration 23 December 2026 (Phase 496: §19 takes the next step named at the end of §18.1, adding an ask for a grid that shows the unread 3x3 local neighbourhoods of the Phase 495 candidate family `local_rule_3x3`, measuring the ask with the true rule as oracle on the synthetic sets and structurally on the stored task `396d80d7`, keeping the candidate not shipped and the shipped ask machinery unchanged, and fixes marks H1–H5 and E1 before any code edit or wider solver run).*

*Pre-registration 23 December 2026 (Phase 495: §18 takes the local-rule part of §9, measures one fitted 3x3 local background rule as a candidate family on the seen stored ARC tasks and the synthetic sets, keeps it out of the shipped vocabulary under a declared decision rule, and fixes marks H1–H5 and E1 before any code edit or wider solver run).*

*Last altered 23 December 2026 (Phase 494 measured: §17 records the measured figures, marks F1–F5 and E1 all met, and the evidence that the 50 stored tasks are seen, not held out; the line-drawing operator `lines_to_hub` answers `d43fd935` right so the stored ARC tally is 10 right, 0 wrong, 40 refused, in vocabulary stays 1,183 right, 0 wrong, 167 refused of 1,350, outside stays 0 right, 0 wrong, 450 refused of 450, invariant skipped is 641,709 with 0 verdicts changed, and the report holds 11 of 12 marks with only L missed).*

*Pre-registration 23 December 2026 (Phase 494: §17 takes the line-drawing part of the first open item of §9, with one parameter-free line-drawing operator `lines_to_hub` and marks F1–F5 and E1 fixed before any code edit or wider solver run).*

*Created 31 October 2026. Reconstructed 31 October 2026 from the round records; the original was lost in the October 2026 reorganisation.* The original was written on 22 October 2026 (the date of the Phase 178 record); the marks of each part were committed before that part's first measurement.

*Correction 23 December 2026 (Phase 492 pre-registration: §15's invariant skip of the chain tier checks colour counts and new colours only, not shape, because a turn or transpose changes shape; the boundary probe found the `chain4` rule's `transpose` changes a non-square shape; marks J1–J5 and E1 unchanged).*

*Correction 23 December 2026 (Phase 492 pre-registration: §15's mark J4 and expected paragraph said 414 of 420 at three demonstrations by an arithmetic slip; 15 families hold 450 queries at three demonstrations, so the condition is 414 of 450 (92.00 %); marks J1–J5 and E1 unchanged).*

*Last altered 23 December 2026 (Phase 493 measured: §16 records the measured figures, marks K1–K5 and E1 all met, and the evidence that the 50 stored tasks are seen, not held out; the per-object operator `lift_objects` answers `5521c0d9` right so the stored ARC tally is 9 right, 0 wrong, 41 refused, in vocabulary stays 1,183 right, 0 wrong, 167 refused of 1,350, outside stays 0 right, 0 wrong, 450 refused of 450, invariant skipped is 640,627 with 0 verdicts changed, and the report holds 11 of 12 marks with only L missed).*

*Last altered 23 December 2026 (Phase 493 pre-registration: §16 declares one parameter-free per-object operator `lift_objects` that moves each 4-connected object up by its own height, tried as a single operator only and not as a step of a two-step chain, with marks K1–K5 and E1 fixed before any code edit or wider solver run).*

*Pre-registration 23 December 2026 (Phase 493: §16 takes the first open item of §9, a wider vocabulary that pays its way on real grids, with one per-object operator `lift_objects` and marks K1–K5 and E1).*

*Last altered 23 December 2026 (Phase 492 measured: §15 records the measured figures, marks J1–J5 and E1 all met, and the evidence that the 50 stored tasks are seen, not held out; the bounded chain ladder answers the fresh in-vocabulary families `chain3` and `chain4` 90 right each with 0 wrong, in vocabulary reads 1,183 right, 0 wrong, 167 refused of 1,350, outside the vocabulary stays 0 right, 0 wrong, 450 refused of 450, and the report holds 11 of 12 marks with only L missed).*

*Last altered 23 December 2026 (Phase 492 pre-registration: §15 declares the bounded chain ladder in `reasoning/colour_induction.py` -- three- and four-step chains over the 11 cell-permutation operators, deepened only on failure, states merged by their output on every demonstration and the query, a declared bound of 64 states per step, every extension counted -- and the two fresh in-vocabulary families `chain3` and `chain4`, with marks J1–J5 and E1 fixed before any code edit or wider solver run).*

*Pre-registration 23 December 2026 (Phase 492: §15 declares chains of three and four steps under a declared cost bound per step, replacing enumeration by a stepwise ladder that deepens only on failure with merged states and a 64-state bound per step, and adds the in-vocabulary families `chain3` and `chain4`, with marks J1–J5 and E1 fixed before any code edit or wider solver run).*

*Last altered 23 December 2026 (Phase 491 measured: §14 records the measured figures, marks Z1–Z5 and E1 all met, and the evidence that the 50 stored tasks are seen, not held out; the fresh out-of-vocabulary span-rule family `recolour_by_exact_size` makes C4 met with the span rule preventing 90 wrong answers, and the report holds 11 of 12 marks with only L missed).*

*Last altered 23 December 2026 (Phase 491 pre-registration: §14 adds the fresh out-of-vocabulary family `recolour_by_exact_size`, a span-rule family whose demonstrations four fitted families fit but whose leave-one-out test fails, so the shipped gate refuses and the solver without the span rule answers wrong; marks Z1–Z5 and E1 fixed before any code edit or wider solver run).*

*Pre-registration 23 December 2026 (Phase 491: §14 adds the fresh out-of-vocabulary family `recolour_by_exact_size` so the span rule prevents a wrong answer the unread rule does not, so C4 can be met without breaking C1, with marks Z1–Z5 and E1 fixed before any code edit or wider solver run).*

*Last altered 23 December 2026 (Phase 490 measured: §13 records the measured figures, marks Y1–Y5 and E1 all met, and the evidence that the 50 stored tasks are seen, not held out; `count_bar` is in vocabulary, `diagonal_line` tests C3 outside it with 0 wrong, and the report holds 10 of 12 marks).*

*Last altered 23 December 2026 (Phase 490 pre-registration: §13 moves `count_bar` into the in-vocabulary set and adds the fresh out-of-vocabulary family `diagonal_line`, with marks Y1–Y5 and E1 fixed before any code edit or wider solver run).*

*Pre-registration 23 December 2026 (Phase 490: §13 moves `count_bar` into the in-vocabulary set and adds the fresh out-of-vocabulary family `diagonal_line` so C3 still tests a rule outside the vocabulary after `bar_of_objects`, with marks Y1–Y5 and E1 fixed before any code edit or wider solver run).*

*Last altered 23 December 2026 (Phase 489 measured: §12 records the measured figures, marks X1–X5 and E1 all met, and the evidence that the 50 stored tasks are seen, not held out; C3 is now met, the report holds 10 of 12 marks, and outside the vocabulary reads 65 right, 0 wrong and 295 refused).*

*Last altered 23 December 2026 (Phase 489 pre-registration: §12 declares one exact operator `bar_of_objects` to stop the 10 wrong `count_bar` out-of-vocabulary answers, with marks X1–X5 and E1 fixed before any code edit or wider solver run).*

*Pre-registration 23 December 2026 (Phase 489: §12 declares one exact operator `bar_of_objects` on the seen 50 stored ARC tasks and the synthetic generator, with marks X1–X5 and E1 fixed before any code edit or wider solver run).*

*Last altered 23 December 2026 (Phase 488 measured: §11 records the measured figures, marks W1–W5 and E1 all met, and the evidence that the 50 stored tasks are seen, not held out; the solver answers 8 of 50 right, 0 wrong and 42 refused).*

*Pre-registration 23 December 2026 (Phase 488: §11 declares three exact families on the seen 50 stored ARC tasks, with marks W1–W5 and E1 fixed before any code edit or wider solver run).*

*Last altered 23 December 2026 (Phase 486: §9 notes the routing rule in COLOUR_ROUTE_STUDY.md -- `is_colour_task` also counts a task whose grids do not all share one shape, so `enclosed_fill` seed 3008 is answered right through `tool induce`; 200 of 200 binary pipeline-kit queries unchanged; 8 of 9 marks met, N3 missed as declared).*

*Last altered 23 December 2026 (Phase 485: §9 notes the conversation-held ask in COLOUR_CONVERSATION_STUDY.md -- a refused `tool induce` colour turn holds the ask open and a grid reply is read back as a demonstration, all 122 ambiguous or unread in-vocabulary refusals right with 0 wrong in 123 replies, 8 of 8 marks).*

*Last altered 23 December 2026 (Phase 484: §9 notes the two-probe fallback pool in COLOUR_ASK_POOL_STUDY.md -- the last two residual ambiguous refusals answered right, all 122 ambiguous or unread in-vocabulary refusals right after asking, 0 wrong, 0 still refused, 123 asks, 8 of 8 marks; the conversation-held ask stays open).*

*Last altered 23 December 2026 (Phase 483: §9 notes that the reading criterion is fixed in COLOUR_ASK_READ_STUDY.md -- 120 of 122 ambiguous or unread in-vocabulary refusals answered right after asking, 0 wrong, 2 still refused, all 24 baseline unread queries right, 8 of 8 marks; the conversation-held ask stays open).*

*Last altered 23 December 2026 (Phase 482: §9 notes that the separating-example ask is taken in part in COLOUR_ASK_STUDY.md -- 109 of 122 ambiguous or unread in-vocabulary refusals answered right after asking, 0 wrong, Q5 missed on the reading criterion; the conversation-held ask stays open).*

*Last altered 23 December 2026 (Phase 481 measured: §10 records the measured figures, the marks V1–V5 and E1 (5 of 6 met, V3 missed by its literal 0-wrong-outside condition) and the evidence that the 50 stored tasks are seen, not held out).*

*Pre-registration 23 December 2026 (Phase 481: §10 declares one bounded round on the `rule-induction` row — three exact families added to `reasoning/colour_induction.py`, the parameter-free operators `scale_by_distinct` and `bar_of_cells` and the fitted family `row_marker_colour`, with marks V1–V5 and E1 fixed before any code edit or wider solver run; the 50 stored tasks are declared seen, not held out, and no fresh held-out ARC set is in the tree).*

> **How this reconstruction was made.** From the Phase 178 record of
> [`MASTER_PLAN.md`](../MASTER_PLAN.md), the "colour induction" and "frame
> plane" rows and the paragraph "Colour grids, objects and the frame plane" of
> [`SYSTEM.md`](../SYSTEM.md), §20.52 of
> [`GLM_ACADEMIC_PAPER.md`](GLM_ACADEMIC_PAPER.md), To-Do items 9 and 10 of
> [`STATUS.md`](../STATUS.md), the rows of `tests/README.md` for
> `test_colour_induction.py` and `test_frame_plane.py`, and §0 of
> [`IMPROPER_FRAME_STUDY.md`](IMPROPER_FRAME_STUDY.md). The records name the
> missed marks and give the figures; the wording of each mark was not recorded
> anywhere that survived. No figure appears that the records do not give.

## 0. What this document is

A study for Phase 178, taken from the To-Do list (`STATUS.md` §2.1 items 9
and 10), at the owner's request of 22 October 2026, which also asked for §2.0
of `STATUS.md` to be condensed and for a watch on wiring as the round goes.

**Part A** carries the agreement gate of `tool induce`
([`PIPELINE_KIT_STUDY.md`](PIPELINE_KIT_STUDY.md), Phase 175;
[`PIPELINE_ASK_STUDY.md`](PIPELINE_ASK_STUDY.md), Phase 176) from 0/1 grids of
one shape to colour grids whose shape may change, with the two rules the
frame-operator study ([`FRAME_OPERATOR_STUDY.md`](FRAME_OPERATOR_STUDY.md),
Phase 177) left: **read the invariant first**, and **count evidence by span**.
**Part B** widens `tool frame` from `(E, p)` to `(E, px, py)`.

## 1. Part A — what was built

* **`reasoning/colour_induction.py`**: the gate of `tool induce` on colour
  grids whose shape may change. The vocabulary holds whole-grid operators
  (the eight symmetries, gravity, crops, scaling, tiling, mirrors, halves,
  symmetry completion), their two-step compositions, and fitted families (a
  colour map, object recolouring by size, rank or border contact, enclosed
  fill, half logic across a divider). Each pair is read first for what it
  keeps (shape, colour counts, colour set). A colour map fits a pair exactly
  when the output is a function of the input cell by cell
  (`fit_iff_functional`), so a fit is no evidence: a fitted family counts as
  tested only when leave-one-out reproduces the pair left out. The query is
  answered only when every survivor agrees and one is tested, and a fitted
  survivor whose parameter the query needs but the demonstrations never showed
  forces a refusal (`unread_fitted_refuses`).
* **`tool arc NAME`** runs it on a stored ARC task and grades every test
  answer.
* **`reasoning/colour_induction_study.py`**, `tools colour-induction`: the
  marks of part A.

## 2. Part A — the marks

C1–C6 (the synthetic colour families), R1–R3 (the stored ARC tasks), B, L
(`ColourInduction.lean`) and T. The records name the four that were missed and
what each missed by; their wording is lost.

| mark | what the records attach to it |
|---|---|
| **C1** | not attached by the records |
| **C2** | coverage at three demonstrations against the declared 90 % |
| **C3** | not attached by the records |
| **C4** | the span rule preventing a wrong answer the shipped gate would otherwise give |
| **C5** | not attached by the records |
| **C6** | not attached by the records |
| **R1** | not attached by the records |
| **R2** | the stored ARC tasks (missed on 2 of 50 right, the vision stack's 2) |
| **R3** | the stored ARC tasks (missed on 2 of 50 right, 48 unsolved) |
| **B** | not attached by the records (the round recorded binary tasks unchanged, 200 of 200) |
| **L** | not attached by the records (`ColourInduction.lean`, 12 theorems) |
| **T** | not attached by the records |

## 3. Part A — what came out

### 3.1 The marks (second take, the measurement of record)

| mark | recorded result | outcome |
|---|---|---|
| **C1** | — | met |
| **C2** | 302 of 360 at three demonstrations, below the declared 90 % | missed |
| **C3** | — | met |
| **C4** | the span rule prevented no wrong answer and cost 83 right answers | missed |
| **C5** | — | met |
| **C6** | — | met |
| **R1** | — | met |
| **R2** | ARC 2 of 50 right — the vision stack's 2 | missed |
| **R3** | ARC 2 of 50 right, 48 unsolved | missed |
| **B** | — | met |
| **L** | — | met |
| **T** | — | met |

**8 of 12 marks**, at each of the two takes. The outcomes of the marks the
records do not attach a result to follow from the count: four are named as
missed, and twelve less four is eight. Which recorded figure each of them was
read from (the ARC tasks' 0 wrong, the binary tasks' 200 of 200, the Lean
build) is not recorded.

### 3.2 The two takes

**Take 1:** 10 wrong in-vocabulary answers — a set-aside fitted survivor was
the rule, and a generator background artefact. **Take 2**, after the unread
rule (a fitted survivor whose parameter the query needs but the demonstrations
never showed forces a refusal) and one background per task: 683 right, 0
wrong, 397 refused of 1,080 in-vocabulary queries. Coverage at three
demonstrations 302 of 360 (C2 missed); of the refusals, 192 are disagreements
and 122 unread parameters, refusals an ask could resolve. Once unread
survivors refuse, the span rule prevented no wrong answer and cost 83 (C4
missed). On the 50 stored ARC tasks the solver answered the same 2 tasks the
vision stack solves, with 0 wrong; 48 tasks lie outside the vocabulary (R2, R3
missed). Partly, then: on colour grids the gate gives 0 wrong answers in its vocabulary but
falls short of the declared coverage, and on the stored ARC tasks it answers
only the 2 the vision stack solves, with 0 wrong — the vocabulary binds, not
the gate.

## 4. Part B — what was built

* **`reasoning/frame_plane.py`**: `tool frame` on `(E, px, py)`, with the Gram
  matrix invariant layer, completion from pairs, leave-one-out testing, the
  Wigner decomposition and the span guard. Six families: identity, units,
  rotation, pure boost, proper orthochronous Lorentz, Lorentz times units. A
  Lorentz answer is split into a pure boost times its Wigner rotation
  (`GLM.LorentzPlane.thomas_wigner`).
* **The span guard**: a query outside the span of the demonstrations is
  answered only when they span all three dimensions.
* **`reasoning/frame_plane_study.py`**, `tools frame-plane`: the marks of
  part B.

## 5. Part B — the marks

P1–P6, L (`LorentzPlane.lean`) and T. The wording of each is lost; the records
give the figures of §6 and the outcome of every mark at each take.

| mark | what the records attach to it |
|---|---|
| **P1** | not attached by the records |
| **P2** | not attached by the records |
| **P3** | not attached by the records |
| **P4** | not attached by the records |
| **P5** | not attached by the records |
| **P6** | not attached by the records |
| **L** | not attached by the records (`LorentzPlane.lean`, 13 theorems) |
| **T** | not attached by the records |

## 6. Part B — what came out

| mark | outcome (second take) |
|---|---|
| **P1** | met |
| **P2** | met |
| **P3** | met |
| **P4** | met |
| **P5** | met |
| **P6** | met |
| **L** | met |
| **T** | met |

**Take 1: 7 of 8** — 6 wrong answers outside the families, from
rank-deficient demonstrations. **Take 2**, with the span guard: **8 of 8** —
536 right, 0 wrong of 1,080 queries inside the families, 0 wrong of 360
outside; Thomas–Wigner 60 of 60, every one with the exact Wigner rotation;
2-component tasks unchanged, 200 of 200. The reflection `py -> -py` and time
reversal `E -> -E` were measured as outside families: refused, every one of 240
queries (as [`IMPROPER_FRAME_STUDY.md`](IMPROPER_FRAME_STUDY.md) §0 records).
`tool frame` in 1+2 dimensions gives 0 wrong answers inside and outside its
families and reads all 60 Thomas–Wigner queries with their exact Wigner
rotation.

## 7. The Lean files and the wiring

* **`ColourInduction.lean`** (12 theorems): every cell permutation keeps the
  colour counts (`count_perm`), a colour map fits a pair exactly when the
  output is a function of the input cell by cell (`fit_iff_functional`), the
  gate is sound (`gate_sound`), never answers untested
  (`untested_never_answers`) and refuses when a fitted survivor's parameter is
  unread (`unread_fitted_refuses`).
* **`LorentzPlane.lean`** (13 theorems): boosts along both axes and rotations
  are Lorentz, the Minkowski form is kept, and `B_x(1/2) B_y(1/2)` is the pure
  boost to `(25/9, −20/9, −4/3)` times the rotation `(15/17, −8/17)`
  (`thomas_wigner`), not itself a boost.
* Both were in `AxiomAuditAll.lean` (9,757 theorems, standard axioms only);
  `lake build` succeeded, 0 `sorry`.
* **Wiring.** `tool induce` sends colour or shape-changing tasks to the colour
  solver (binary tasks unchanged, 200 of 200); `tool arc NAME` is new; `tool
  frame` sends 3-component states to the frame plane (2-component unchanged,
  200 of 200); English routes were added for `tool arc` (*solve the ARC task
  …*), `tool frame` (*which operator maps …*) and `tool kappa` (*what is the
  anchor kappa*), which had none. `tests/test_connected_machine.py`'s module
  set names `colour_induction`. Both studies are `tools` subcommands
  (`colour-induction`, `frame-plane`), declared measurement-only in the wiring
  census. `.gitignore` was restored (it was missing) and the tracked Python
  bytecode untracked.
* Tests: `tests/test_colour_induction.py` (10) and `tests/test_frame_plane.py`
  (7), run by hand: all passed (pytest was not installed).

## 8. Disclosed, and the state of the files

**Disclosed by the round.** `tool arc 1e0a9b12` was run once before the marks
were committed; a post-hoc probe of local-rule families gave 0 new ARC solves
and was reverted.

**At this reconstruction (31 October 2026).** `reasoning/colour_induction.py`,
`reasoning/colour_induction_study.py`, `reasoning/frame_plane.py` and
`reasoning/frame_plane_study.py` are in the tree, but the two study modules
(and `colour_induction.py`) were themselves reconstructed on 31 October 2026:
their docstrings say that the marks' wording, the task families and the
generators are the reconstruction's, not the lost originals, and that the
figures they give are their own. A measurement they store is therefore not
this round's: §8.1 gives it apart from the record, and nothing above is
changed by it. The two test files of §7 are in the tree
(`src/glm_universal/tests/`), also reconstructed on 31 October 2026 against the
reconstructed modules. `ColourInduction.lean` and `LorentzPlane.lean` are not in
the tree (recorded missing in [`_lean_files_needed.md`](_lean_files_needed.md);
`LorentzImproper.lean` is held until `LorentzPlane.lean` returns); until they
return, the tests' Lean checks only confirm that each file is recorded missing
and that the study reads it as absent, and mark L of each part is not met.

### 8.1 The reconstructed modules re-measured (31 October 2026)

*Added 31 October 2026 (repository check).* The two reconstructed study
modules were re-measured on 31 October 2026, in the same repository check; the
measurements are stored in `reasoning/_data/colour_induction_study.json` and
`reasoning/_data/frame_plane_study.json`, and the figures below are read from
those files. They are **the reconstruction's figures, not the round's**: the
generators, the task families and the wording of every mark are the
reconstruction's (each module's docstring gives them), so they neither replace
the record of §§3 and 6 nor enter the tier-0 block. They are given here because
they differ from the record, and where they differ is said.

**Part A.** The reconstruction's generator: twelve in-vocabulary families
(`flip_h`, `gravity_down`, `crop`, `scale2`, `tile2x2`, `mirror_h`,
`complete_h`, `flip_v_then_scale2`, `colour_map`, `recolour_by_size`,
`enclosed_fill`, `half_logic`), thirty queries each at two, three and four
demonstrations (1,080 queries), and four families outside the vocabulary
(`translate_right`, `extend_right`, `hollow`, `count_bar`; 360 queries). The
solvers are the shipped gate, the gate without the span rule, the first take
(an unread survivor set aside rather than refused) and an eager control (the
first survivor answers).

| mark | the reconstruction's figure | outcome | the round's record (§3.1) |
|---|---|---|---|
| **C1** | 942 right, 0 wrong, 138 refused of 1,080 in-vocabulary queries | met | met |
| **C2** | 333 of 360 at three demonstrations, against the declared 90 % | met | missed (302 of 360) |
| **C3** | outside the vocabulary 7 right, 2 wrong, 351 refused of 360 (the re-measurement names the rules that answered: `translate_right` by `gravity_right`, `count_bar` by gravity then crop) | missed | met |
| **C4** | the span rule prevented no wrong answer and cost 15 right answers | missed | missed (cost 83) |
| **C5** | the invariant reading skipped 403,660 hypotheses over 1,440 queries and changed no verdict and no answer | met | met |
| **C6** | the eager control gives 5 wrong in-vocabulary answers (the first take 2) | met | met |
| **R1** | ARC: 0 wrong of the 50 stored tasks | met | met |
| **R2** | ARC: 2 right (`1e0a9b12`, `ae58858e`), the same 2 the vision stack solves | missed | missed |
| **R3** | ARC: 2 of 50 right, 48 refused | missed | missed |
| **B** | binary tasks unchanged, 200 of 200 | met | met |
| **L** | `ColourInduction.lean` is not in the tree | missed | met |
| **T** | a colour task answered through the colour solver; `tool arc 1e0a9b12` graded right | met | met |

**7 of 12 marks**, where the record gives 8 of 12: C2 is met here and missed
in the record, and C3 and L are missed here and met in the record (L because
the Lean file was lost). The in-vocabulary counts differ from the record's
683 right, 0 wrong and 397 refused because the generator differs; both give 0
wrong in the vocabulary.

**Part B.** The reconstruction's generator: nine families inside those of
Phase 178 (`identity`, `units`, `rotation`, `boost_x`, `boost_y`, `boost`,
`lorentz`, `thomas`, `lorentz_units`) and three outside (`reflect`,
`time_reverse`, `shear`; the first two are declared families since Phase 179),
thirty queries each at one to four demonstrations (1,080 queries inside, 360
outside). The solvers are the shipped gate, the same gate over the six families
of Phase 178 and a first-fit control.

| mark | the reconstruction's figure | outcome | the round's record (§6) |
|---|---|---|---|
| **P1** | inside: 533 right, 0 wrong, 547 refused of 1,080 | met | met |
| **P2** | 263 of 270 at three demonstrations, against the declared 95 % | met | met |
| **P3** | outside: 118 right, 0 wrong, 242 refused of 360 | met | met |
| **P4** | Thomas–Wigner 59 of 60, each of the 59 with the exact Wigner rotation; the one miss is a refusal (by the re-measurement's account, two proportional demonstration inputs span only two dimensions) | missed | met (60 of 60) |
| **P5** | the first-fit control gives 69 wrong answers (5 inside, 64 outside) | met | met |
| **P6** | 2-component tasks unchanged, 200 of 200 | met | met |
| **L** | `LorentzPlane.lean` is not in the tree | missed | met |
| **T** | the three-pair task of `B_x(1/2) B_y(1/2)` answered with the Wigner rotation `15/17, −8/17`, its one-pair version refused | met | met |

**6 of 8 marks**, where the record gives 8 of 8: P4 and L are missed here. The
record's figures inside the families (536 right, 0 wrong of 1,080) and for
Thomas–Wigner (60 of 60) are not reproduced by the reconstruction's generator;
both give 0 wrong inside and outside the families.

## 9. What is left

**Rule induction** (`STATUS.md` §2.1 item 9):

* a wider vocabulary that pays its way on real grids (per-object operators,
  line drawing, local rules — a first try at local rules gave 0 new solves and
  was not shipped), measured on a **fresh held-out ARC set**: the 50 stored
  tasks are no longer held out for this solver;
* asking for the separating example on colour tasks (C2 missed: 302 of 360 at
  three demonstrations; 192 disagreements and 122 unread parameters are
  refusals an ask could resolve) — **taken in part by Phase 482**
  ([`COLOUR_ASK_STUDY.md`](COLOUR_ASK_STUDY.md)): the ask loop answers 109 of
  the 122 ambiguous or unread in-vocabulary refusals right with 0 wrong, 13
  still refused, 130 asks, and `tool induce` names the input; Q5 is missed
  (reading asks do not yet resolve the query's unread parameter, and 6
  separating asks on `colour_map` read instead of removing a survivor);
  **Phase 483 fixed that criterion**
  ([`COLOUR_ASK_READ_STUDY.md`](COLOUR_ASK_READ_STUDY.md)): 120 of 122
  refusals right, 0 wrong, 2 still refused, all 24 baseline unread queries
  right, 0 exceptions, 8 of 8 marks; **Phase 484 added a two-probe
  fallback pool** ([`COLOUR_ASK_POOL_STUDY.md`](COLOUR_ASK_POOL_STUDY.md)):
  tried only when the declared pool has no usable grid, it answers the last
  two residual refusals right, so all 122 ambiguous or unread in-vocabulary
  refusals are right with 0 wrong and 0 still refused in 123 asks, at most
  23 candidate grids per ask, 8 of 8 marks; **Phase 485 carried the ask
  into the conversation**
  ([`COLOUR_CONVERSATION_STUDY.md`](COLOUR_CONVERSATION_STUDY.md)): a refused
  `tool induce` turn holds a colour question open, a grid reply is read back
  as a new demonstration and the task is re-solved, all 122 refusals right
  with 0 wrong in 123 replies (121 in one reply, `mirror_h` seed 2024 in
  two), the ask pool and tool text unchanged, 8 of 8 marks; **Phase 486 fixed
  the shape-mixed routing boundary**
  ([`COLOUR_ROUTE_STUDY.md`](COLOUR_ROUTE_STUDY.md)): `is_colour_task` now
  also counts a task whose grids do not all share one shape (the cause for
  `enclosed_fill` seed 3008 is shapes 7×7, 5×7, 5×5 and 6×7), so
  `tool induce` answers it right, 1,080 of 1,080 in-vocabulary queries count
  as colour tasks, 938 right and 0 wrong through `induce_tool_text`, the 200
  binary pipeline-kit queries unchanged, 8 of 9 marks (N3 missed as
  declared);
* a family set on which the span rule prevents an error the unread rule does
  not (C4 missed at the second take: the span rule cost 83 right answers and
  prevented none);
* chains of three or more steps under a declared cost bound per step (D13)
  rather than enumeration;
* when choosing the example, count *no output* as a reply of its own (done in
  Phases 482–484); hold the ask open in the conversation and read the reply
  back as a demonstration (done in Phase 485, `COLOUR_CONVERSATION_STUDY.md`);
* re-running the kit's neural learners on the exact labels (needs
  `numpy`/`torch`).

**Frame operators** (`STATUS.md` §2.1 item 10): improper maps (reflections,
time reversal) as declared families rather than refusals — taken by Phase 179
([`IMPROPER_FRAME_STUDY.md`](IMPROPER_FRAME_STUDY.md)), whose theorem
`plane_partner` is the reason for this round's span guard, which had been
argued from a measurement; 3+1 dimensions; holding `tool frame`'s ask open in
the conversation.

## 10. Rule induction widened: three exact families on the stored ARC tasks (Phase 481)

*Added 23 December 2026 (Phase 481). Written before any code edit and before
any wider solver run.*

**The row and the hold-out.** `WORK.yaml` row `rule-induction` (`STATUS.md`
§2.1 item 9; §9 above). No fresh held-out ARC set is in the tree. The 50
stored tasks, `source_material/done/arc_agi_17/data/training` (byte-identical
to the supplied `ARC_AGI/ARC_50`), were seen in Phase 178 and again in Phases
312 and 480. So every figure here is a **development measurement on seen
tasks**, not a held-out result, and no held-out claim is made. This round
answers §9's first bullet in part ("a wider vocabulary that pays its way on
real grids").

**What is added.** Three exact families to the vocabulary of
`reasoning/colour_induction.py`, and nothing else:

1. operator `scale_by_distinct`: scale each cell by `k` by `k`, where `k` is
   the number of distinct non-background colours of the input (`k ≥ 1`);
2. operator `bar_of_cells`: if the grid has at least one non-background cell
   and all non-background cells have one colour `c`, output one row of `k`
   copies of `c`, where `k` is the number of non-background cells; otherwise
   no output;
3. fitted family `row_marker_colour`: every row has exactly one
   non-background cell (its marker) and the output has the input's shape with
   each row one colour; the row's colour is a function of the marker's
   column, fitted across the demonstrations. It is tested by leave-one-out
   like the other fitted families of `FITTED`; a query row whose marker
   column no demonstration showed is unread and refuses.

**The marks, fixed now.**

| mark | what is measured | met when |
|---|---|---|
| **V1** | the widened solver on the 50 stored ARC tasks (seen tasks; development measurement only) | at least 5 right and 0 wrong |
| **V2** | the two tasks right before the round: `1e0a9b12`, `ae58858e` | both stay right |
| **V3** | the stored synthetic generator, the invariant reading and the binary tasks: retaken report marks C1, C5, C6 and B | C1, C5, C6 and B true, with 0 wrong in vocabulary and 0 wrong outside |
| **V4** | each new family has a positive control on its declared task and a negative control that refuses: an unseen marker column for `row_marker_colour`, a grid with two non-background colours for `bar_of_cells`, a row with two markers for `row_marker_colour` | the focused tests hold |
| **V5** | the stored report `reasoning/_data/colour_induction_study.json` is retaken by its own writer (`python3 -m glm_universal.tools colour-induction --write`) and fresh; §10 records its figures and marks; the Phase 178 record in §3 and the reconstruction's §8.1 stay as written; `ARC_AGI`'s mark G6 recomputes the solver tally live through `reasoning/colour_induction.arc_solve`, so G6's recorded tally and `test_arc_agi.py`'s pin are restated to the new exact tally, dated | report fresh, figures match, G6 restated |
| **E1** | exactness and the holds | exact integers, tuples and strings only; 0 float sites and 0 float divisions in changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim |

**Expected, if the families fit as a first probe showed.** The 5 right tasks
would be `1e0a9b12`, `ae58858e`, `a85d4709` (`row_marker_colour`),
`b91ae062` (`scale_by_distinct`) and `d631b094` (`bar_of_cells`), with 0 wrong
and 45 refused. The first probe ran on those two candidate rules before this
declaration and is disclosed here.

**What this does not do.** It makes no held-out claim; it does not widen the
vocabulary beyond the three families; it does not take the separating-example
ask, the span-rule family set or three-step chains of §9; it does not change
`source_material/`.

### 10.1 Measured (23 December 2026, after the code edit and the retake)

| mark | measured | outcome |
|---|---|---|
| **V1** | 5 of the 50 stored ARC tasks right, 0 wrong, 45 refused (seen tasks; development measurement only) | met |
| **V2** | `1e0a9b12` and `ae58858e` stay right | met |
| **V3** | retaken report: C1, C5, C6 and B true, 0 wrong in vocabulary; 10 wrong outside the vocabulary (all `count_bar`; C3 false) | missed |
| **V4** | focused tests hold: `row_marker_colour` answers its stored task and refuses an unseen marker column and a row with two markers; `bar_of_cells` answers its stored task and gives no output on two non-background colours; `scale_by_distinct` answers its stored task | met |
| **V5** | report retaken by its own writer and fresh (`source_digest 5ff641326667532767ff7c5cb3a137c1aaf9ccc51f7ff6b8d28793b8fb238ee4`); G6 tally restated to 5 right, 0 wrong, 45 refused, dated | met |
| **E1** | 0 float sites and 0 certain float divisions in the four changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim | met |

**5 of 6 marks met; V3 missed.** V3's literal condition asked for 0 wrong
outside the vocabulary. The widened vocabulary changes the outside control:
28 queries are now right where 351 were refused before, and 10 `count_bar`
queries answer wrong (2 before the round), so C3 stays false and V3 is
recorded as missed, not amended. The four marks C1, C5, C6 and B hold and the
in-vocabulary wrong count is 0.

**The solver on the 50 stored tasks.** 5 right: `1e0a9b12`, `a85d4709`
(`row_marker_colour`), `ae58858e`, `b91ae062` (`scale_by_distinct`),
`d631b094` (`bar_of_cells`); 0 wrong; 45 refused; the vision stack solves 2.
The list matches the expected list fixed above.

**The retaken report** (`reasoning/_data/colour_induction_study.json`) holds
**9 of 12 marks** (7 of 12 before the round). B, C1, C2, C5, C6, R1, R2, R3
and T are met; C3, C4 and L are missed. R2 and R3 turn from missed to met
(ARC 5 right against the vision stack's 2; 5 of 50 right, 45 refused). With
the shipped gate: in vocabulary 938 right, 0 wrong, 142 refused of 1,080;
outside 28 right, 10 wrong, 322 refused of 360 (7 right, 2 wrong, 351 refused
before the round); coverage at three demonstrations 332 of 360 (C2 met); the
invariant reading skipped 443,506 hypotheses over 1,440 queries with 0
verdicts changed (C5 met); the span rule prevented 0 wrong answers and cost
15 right answers (C4 missed); the first take gives 2 wrong inside and 10
outside; the eager control gives 5 wrong inside and 15 outside; statuses are
answered 976, unread 24, ambiguous 105, untested 15, unsolved 319, undefined
1; the binary tasks are unchanged at 200 of 200 through the router and 200
through `tool induce` (B met); `tool induce` gives `430/050` and `tool arc
1e0a9b12` is right (T met); the Lean file is missing (L missed).

**Records.** The Phase 178 record in §3 and the reconstruction's §8.1 stay as
written; §10 supersedes their count on the seen tasks. `ARC_AGI_STUDY.md`
G6 is restated to 5 right, 0 wrong, 45 refused with a dated note. No held
check ran.

## 11. Rule induction widened again: three exact families on the stored ARC tasks (Phase 488)

*Added 23 December 2026 (Phase 488). Written before any code edit and before
any wider solver run.*

**The row and the hold-out.** `WORK.yaml` row `rule-induction` (`STATUS.md`
§2.1 item 9; §9 above). No fresh held-out ARC set is in the tree. The 50
stored tasks, `source_material/done/arc_agi_17/data/training` (byte-identical
to the supplied `ARC_AGI/ARC_50`), were seen in Phase 178 and again in Phases
312, 480 and 481. So every figure here is a **development measurement on seen
tasks**, not a held-out result, and no held-out claim is made. This round
continues §9's first bullet ("a wider vocabulary that pays its way on real
grids") and §10's three families, which left 45 of the 50 stored tasks refused.

**What is added.** Three exact families to the vocabulary of
`reasoning/colour_induction.py`, and nothing else:

1. operator `tile_turn`: on a square grid, the 2×2 tiling of its four quarter
   turns in reading order: rows `g | rotate270(g)` on top and
   `rotate180(g) | rotate90(g)` below; a non-square grid gives no output;
2. operator `swap_in_objects`: partition the non-background cells into
   4-connected objects through any non-background colour; when every object
   holds exactly two colours, swap those two colours inside each object;
   an object with fewer or more than two colours gives no output; it keeps
   the shape;
3. fitted family `enclosed_fill_by_size`: for each 4-connected enclosed
   background region (a background cell not 4-connected to the border
   through background), the fill colour is a function of the region's number
   of cells, fitted across the demonstrations; all cells outside the enclosed
   regions stay unchanged; when every demonstrated fill has one colour, that
   colour is the default for any region size the demonstrations did not show;
   otherwise a query region whose size no demonstration showed is unread and
   refuses. It is tested by leave-one-out like the other fitted families of
   `FITTED`.

**The marks, fixed now.**

| mark | what is measured | met when |
|---|---|---|
| **W1** | the widened solver on the 50 stored ARC tasks (seen tasks; development measurement only) | at least 8 right and 0 wrong: the five right of §10 plus one task for each new family (`00dbd492` under `enclosed_fill_by_size`, `45737921` under `swap_in_objects`, `7953d61e` under `tile_turn`), 0 wrong and 42 refused |
| **W2** | the five tasks right before the round: `1e0a9b12`, `a85d4709`, `ae58858e`, `b91ae062`, `d631b094` | all five stay right |
| **W3** | each new family has a positive control on its declared task and a negative control that refuses: `tile_turn` answers `7953d61e` and gives no output on a non-square grid; `swap_in_objects` answers `45737921` and gives no output on an object with one colour or three colours; `enclosed_fill_by_size` answers `00dbd492`, refuses with unread when the demonstrated fills differ and the query has an unseen enclosed-region size, and fills an unseen size with the one demonstrated fill colour when all demonstrated fills share one colour | the focused tests hold |
| **W4** | the stored synthetic generator, the invariant reading and the binary tasks: retaken report marks C1, C5, C6 and B; in vocabulary 938 right, 0 wrong, 142 refused of 1,080; outside 28 right, 10 wrong, 322 refused of 360 (C3 stays false on the 10 `count_bar` wrong as before the round); binary 200 of 200 through the router and 200 through `tool induce` | C1, C5, C6 and B true, with 0 wrong in vocabulary and no more than 10 wrong outside |
| **W5** | the stored report `reasoning/_data/colour_induction_study.json` is retaken by its own writer (`python3 -m glm_universal.tools colour-induction --write`) and fresh; §11 records its figures and marks; the Phase 178 record in §3 and the §10 record stay as written; `ARC_AGI`'s mark G6 recomputes the solver tally live through `reasoning/colour_induction.arc_solve`, so G6's recorded tally and `test_arc_agi.py`'s pin are restated to the new exact tally, dated | report fresh, figures match, G6 restated |
| **E1** | exactness and the holds | exact integers, tuples and strings only; 0 float sites and 0 certain float divisions in changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim |

**Expected, if the families fit as a first probe showed.** The 8 right
tasks would be `00dbd492`, `1e0a9b12`, `45737921`, `7953d61e`, `a85d4709`,
`ae58858e`, `b91ae062` and `d631b094`, with 0 wrong and 42 refused. The first
probe ran on those three candidate rules before this declaration and is
disclosed here. An earlier probe of an exact-size enclosed fill without the
one-colour default broke 69 in-vocabulary synthetic answers (869 right and
211 refused instead of 938 right and 142 refused); that version was rejected,
and the declared family adds the one-colour default so the synthetic figures
stay at 938 right, 0 wrong, 142 refused in vocabulary and 28 right, 10 wrong,
322 refused outside; the invariant reading skips 498,534 hypotheses over
1,440 queries with 0 verdicts changed; the binary tasks stay 200 of 200.

**What this does not do.** It makes no held-out claim; it does not widen the
vocabulary beyond the three families; it does not take the separating-example
ask, the span-rule family set or three-step chains of §9; it does not change
`is_colour_task`, the ask choice, the conversation, the binary pipeline kit or
`source_material/`.

### 11.1 Measured (23 December 2026, after the code edit and the retake)

| mark | measured | outcome |
|---|---|---|
| **W1** | 8 of the 50 stored ARC tasks right, 0 wrong, 42 refused (seen tasks; development measurement only) | met |
| **W2** | `1e0a9b12`, `a85d4709`, `ae58858e`, `b91ae062` and `d631b094` all stay right | met |
| **W3** | focused tests hold: 3 tests added in `test_colour_induction.py`; `tile_turn` answers `7953d61e` and refuses a non-square grid; `swap_in_objects` answers `45737921` and refuses one-colour and three-colour objects; `enclosed_fill_by_size` answers `00dbd492`, refuses an unseen size when demonstrated fills differ and uses the one-colour default; 59 tests pass across `test_colour_induction.py` (16), `test_arc_agi.py` (6), `test_colour_conversation.py` (11), `test_colour_conversation_full.py` (8), `test_colour_route.py` (10) and `test_wiring_round.py` (8); the three ask files pass 32 more | met |
| **W4** | retaken report: C1, C5, C6 and B true, 0 wrong in vocabulary; in vocabulary 938 right, 0 wrong, 142 refused of 1,080; outside 28 right, 10 wrong, 322 refused of 360 (C3 false on the 10 `count_bar` wrong); binary 200 of 200 through the router and 200 through `tool induce` | met |
| **W5** | report retaken by its own writer and fresh (`source_digest 093bc572fd85cef5274099eb16858a9c1012b71120da87ab18bcedc54167e73a`); G6 tally restated live to 8 right, 0 wrong, 42 refused, dated | met |
| **E1** | 0 float sites and 0 certain float divisions in the four changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim | met |

**6 of 6 marks met: W1–W5 and E1.** The Phase 488 round adds three
further exact families to the vocabulary: `tile_turn`, `swap_in_objects` and
`enclosed_fill_by_size`. The 200 binary tasks and synthetic figures are
unchanged, with the invariant reading skipping 498,534 hypotheses over 1,440
queries with 0 verdicts changed.

**The solver on the 50 stored tasks.** 8 right: `00dbd492`
(`enclosed_fill_by_size`), `1e0a9b12`, `45737921` (`swap_in_objects`),
`7953d61e` (`tile_turn`), `a85d4709` (`row_marker_colour`), `ae58858e`,
`b91ae062` (`scale_by_distinct`) and `d631b094` (`bar_of_cells`); 0 wrong;
42 refused; the vision stack solves 2. The five tasks right before the round
stay right. The three new families each answer their declared task and pass
their declared negative controls.

**The retaken report** (`reasoning/_data/colour_induction_study.json`) is
fresh and holds **9 of 12 marks**, as before the round: B, C1, C2, C5, C6,
R1, R2, R3 and T are met; C3, C4 and L are missed. With the shipped gate: in
vocabulary 938 right, 0 wrong, 142 refused of 1,080; outside 28 right, 10
wrong, 322 refused of 360; coverage at three demonstrations 332 of 360 (C2
met); the invariant reading skipped 498,534 hypotheses over 1,440 queries
with 0 verdicts changed (C5 met); the span rule prevented 0 wrong answers and
cost 15 right answers (C4 missed); the first take gives 12 wrong; statuses are
answered 976, unread 24, ambiguous 105, untested 15, unsolved 319, undefined
1; the binary tasks are unchanged at 200 of 200 through the router and 200
through `tool induce` (B met); `tool induce` gives `430/050` by the colour
solver and `tool arc 1e0a9b12` is right (T met); the Lean file is missing (L
missed).

**Records.** The Phase 178 record in §3 and the Phase 481 record in §10 stay
as written; §11 supersedes their count on the seen tasks. `ARC_AGI_STUDY.md`
G6 is restated to 8 right, 0 wrong, 42 refused with a dated note, and
`test_arc_agi.py`'s pin matches. No held check ran.

## 12. Rule induction: stop the wrong `count_bar` answers outside the vocabulary (Phase 489)

*Added 23 December 2026 (Phase 489). Written before any code edit and before
any wider solver run.*

**The row and the hold-out.** `WORK.yaml` row `rule-induction` (`STATUS.md`
§2.1 item 9; §9 above). No fresh held-out ARC set is in the tree. The 50
stored tasks, `source_material/done/arc_agi_17/data/training` (byte-identical
to the supplied `ARC_AGI/ARC_50`), were seen in Phase 178 and again in Phases
312, 480, 481 and 488. So every figure here is a **development measurement on
seen tasks**, not a held-out result, and no held-out claim is made. This
round continues §9's second bullet ("the span-rule family set") and §11's
recorded miss: the stored report misses C3 (0 wrong outside the vocabulary)
on 10 wrong `count_bar` queries of 360 out-of-vocabulary queries. In each of
those 10 queries, the demonstrations show only isolated cells, so
`bar_of_cells` fits the count of cells, while the query has two or more
4-adjacent cells and the true rule (`count_bar`) draws a bar as long as the
number of 4-connected objects, not the number of cells.

**What is added.** One exact operator to the vocabulary of
`reasoning/colour_induction.py`, and nothing else:

1. operator `bar_of_objects`: when every non-background cell has the same
   colour, draw one row of that colour as long as the number of 4-connected
   non-background objects (:func:`components`); an empty grid or a grid with
   more than one non-background colour gives no output. This is a separate
   operator; `bar_of_cells` keeps its cell-count meaning and its Phase 481
   direct control.

**The marks, fixed now.**

| mark | what is measured | met when |
|---|---|---|
| **X1** | the new operator `bar_of_objects` on direct controls: two adjacent non-background cells of one colour give a one-cell bar, two separated cells give a two-cell bar, an empty grid gives no output, and two non-background colours give no output; `bar_of_cells` answers two adjacent cells with a two-cell bar as before; `operators()` includes both | the focused tests hold |
| **X2** | the 90 `count_bar` out-of-vocabulary queries at two, three and four demonstrations | 0 wrong (10 before the round), exactly 65 right and 25 refused (the 25 refused are ambiguous): the 10 wrong queries of §11 now refuse; all 28 right of §11 stay right; 37 of the 52 refusals of §11 become right |
| **X3** | C3 in the retaken stored report on all 360 out-of-vocabulary queries | C3 true with 0 wrong; outside the vocabulary 65 right, 0 wrong, 295 refused (the other three out-of-vocabulary families still 0 right and 90 refused each); the report holds 10 of 12 marks with only C4 and L missed |
| **X4** | no regression in the stored synthetic generator, the ARC solver, the binary tasks and the tool: in vocabulary 938 right, 0 wrong, 142 refused of 1,080; at three demonstrations 332 of 360; the 50 stored ARC tasks 8 right, 0 wrong, 42 refused with the same 8 right tasks as §11; binary 200 of 200 through the router and 200 through `tool induce`; `tool induce` gives `430/050` by the colour solver and `tool arc 1e0a9b12` is right; the invariant reading changes no verdict or answer; the span rule still prevents 0 wrong and costs 15 right | those figures match, with C1, C2, C5, C6, R1, R2, R3, B and T true |
| **X5** | the stored report `reasoning/_data/colour_induction_study.json` is retaken by its own writer (`python3 -m glm_universal.tools colour-induction --write`) and fresh; §12 records its figures and marks; the Phase 178 record in §3, the Phase 481 record in §10 and the Phase 488 record in §11 stay as written; vocabulary counts, tests and docs carry dated notes; the ARC G6 tally stays at 8 right, 0 wrong, 42 refused and needs no restatement | report fresh, figures match, records dated |
| **E1** | exactness and the holds | exact integers, tuples and strings only; 0 float sites and 0 certain float divisions in changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim |

**Expected, if the operator fits as a first probe showed.** The first probe
added `bar_of_objects` in memory before this declaration and is disclosed
here. It gave on the 90 `count_bar` queries 65 right, 0 wrong and 25
ambiguous refusals; outside the vocabulary 65 right, 0 wrong and 295 refused
of 360; in vocabulary 938 right, 0 wrong and 142 refused of 1,080, with 332
of 360 at three demonstrations; 8 of 50 stored ARC tasks right, 0 wrong and
42 refused; binary 200 of 200 through the router and through `tool induce`;
the invariant reading skipped 520,550 hypotheses over 1,440 queries with 0
verdicts changed; the span rule prevented 0 wrong answers and cost 15 right
answers; the first take gives 2 wrong (both in-vocabulary `recolour_by_size`)
instead of 12; statuses are answered 1,003, unread 24, ambiguous 124,
untested 15, unsolved 274 and undefined 0; and the report holds 10 of 12
marks (C4 and L missed).

**What this does not do.** It makes no held-out claim; it does not change
`bar_of_cells` or any other existing operator; it does not take the
separating-example ask, other span-rule families or three-step chains of §9;
it does not change `is_colour_task`, the ask choice, the conversation, the
binary pipeline kit or `source_material/`.

### 12.1 Measured (23 December 2026, after the code edit and the retake)

| mark | measured | outcome |
|---|---|---|
| **X1** | focused tests hold: one test added in `test_colour_induction.py`; `bar_of_objects` gives a one-cell bar on two adjacent cells, a two-cell bar on two separated cells, and no output on an empty grid or two colours; `bar_of_cells` keeps its cell count on adjacent cells; both are in `operators()` | met |
| **X2** | `count_bar` outside the vocabulary: 65 right, 0 wrong, 25 refused of 90 (all 25 ambiguous); the 10 wrong queries of §11 now refuse; all 28 right of §11 stay right; 37 of the 52 refusals of §11 become right | met |
| **X3** | retaken report: C3 true, outside the vocabulary 65 right, 0 wrong, 295 refused of 360; `translate_right`, `extend_right` and `hollow` stay 0 right and 90 refused each; 10 of 12 marks with C4 and L missed | met |
| **X4** | in vocabulary 938 right, 0 wrong, 142 refused of 1,080; at three demonstrations 332 of 360; the 50 stored ARC tasks 8 right, 0 wrong, 42 refused with the same 8 right tasks; binary 200 of 200 through the router and 200 through `tool induce`; `tool induce` gives `430/050` by the colour solver and `tool arc 1e0a9b12` is right; invariant reading skipped 520,550 hypotheses over 1,440 queries with 0 verdicts changed; span rule prevented 0 and cost 15; C1, C2, C5, C6, R1, R2, R3, B and T true | met |
| **X5** | report retaken by its own writer and fresh (`source_digest ba4d0d919b7bcf6523d1be94f7a6ce73b061868d0c896c7edddc714e3f40df2c`); §3, §10 and §11 stay as written; tests and docs dated; G6 stays 8 right, 0 wrong, 42 refused | met |
| **E1** | 0 float sites and 0 certain float divisions in the changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim | met |

**6 of 6 marks met: X1–X5 and E1.** The Phase 489 round adds one
exact operator, `bar_of_objects`, beside `bar_of_cells`: it counts 4-connected
non-background objects instead of cells. On the 90 `count_bar` queries it
gives 65 right, 0 wrong and 25 ambiguous refusals (was 28 right, 10 wrong and
52 refused); the 10 wrong answers of §11 become ambiguous refusals. The
out-of-vocabulary set reads 65 right, 0 wrong, 295 refused of 360. The retaken report holds **10 of 12 marks**: B, C1, C2, C3, C5, C6, R1,
R2, R3 and T are met; C4 and L are missed. C3 is now met.

**The rest of the report.** In vocabulary 938 right, 0 wrong, 142 refused
of 1,080, with 332 of 360 at three demonstrations; the 50 stored ARC tasks
stay 8 right (`00dbd492`, `1e0a9b12`, `45737921`, `7953d61e`, `a85d4709`,
`ae58858e`, `b91ae062`, `d631b094`), 0 wrong and 42 refused; the invariant
reading skipped 520,550 hypotheses over 1,440 queries with 0 verdicts
changed; the span rule prevented 0 wrong answers and cost 15 right answers;
the first take gives 2 wrong (both in-vocabulary `recolour_by_size`) instead
of 12; statuses are answered 1,003, unread 24, ambiguous 124, untested 15,
unsolved 274 and undefined 0; the binary tasks are unchanged at 200 of 200
through the router and 200 through `tool induce`; `tool induce` gives
`430/050` by the colour solver and `tool arc 1e0a9b12` is right; the Lean
file is missing (L missed). Focused tests pass **92**: 60 across
`test_colour_induction.py` (17), `test_arc_agi.py` (6),
`test_colour_conversation.py` (11), `test_colour_conversation_full.py` (8),
`test_colour_route.py` (10) and `test_wiring_round.py` (8), and 32 across the
three ask files.

**Records.** The Phase 178 record in §3, the Phase 481 record in §10 and the
Phase 488 record in §11 stay as written; §12 supersedes their count on the
seen tasks. `ARC_AGI_STUDY.md` G6 stays 8 right, 0 wrong, 42 refused and
needs no restatement. `colour_conversation.py`'s `EXPECTED_PHASE_481` and
the Phase 481 pins in `test_colour_route.py` and
`test_colour_conversation_full.py` are restated to the retaken report, dated.
No held check ran.

## 13. Rule induction: move `count_bar` in and add a fresh out-of-vocabulary family (Phase 490)

*Added 23 December 2026 (Phase 490). Written before any code edit and before
any wider solver run.*

**The row and the hold-out.** `WORK.yaml` row `rule-induction` (`STATUS.md`
§2.1 item 9; §9 above). No fresh held-out ARC set is in the tree. The 50
stored tasks, `source_material/done/arc_agi_17/data/training` (byte-identical
to the supplied `ARC_AGI/ARC_50`), were seen in Phase 178 and again in Phases
312, 480, 481, 488 and 489. So every figure here is a **development
measurement on seen tasks**, not a held-out result, and no held-out claim is
made. This round follows §12: `bar_of_objects` now matches `count_bar`, so
`count_bar` is no longer a rule outside the vocabulary and C3 needs a fresh
out-of-vocabulary family to keep testing the gate against one.

**What is changed.** In `reasoning/colour_induction_study.py`, and nothing
else:

1. `count_bar` moves from `OUT_VOCAB` to `IN_VOCAB`, with the same generator,
   rule and seeds; the in-vocabulary set becomes 13 families (1,170 queries at
   two, three and four demonstrations).
2. a fresh out-of-vocabulary family `diagonal_line` replaces it: its
   demonstration inputs are grids with a single non-background marker of one
   colour, and its true rule draws the main diagonal of the same shape in that
   marker colour; its 90 queries are drawn by the same integer recurrence.

**The marks, fixed now.**

| mark | what is measured | met when |
|---|---|---|
| **Y1** | `colour_induction_study.py`: family membership and counts | `count_bar` is in `IN_VOCAB` and not in `OUT_VOCAB`; `diagonal_line` is in `OUT_VOCAB` and not in `IN_VOCAB`; `IN_VOCAB` holds 13 families (1,170 queries) and `OUT_VOCAB` holds 4 families (360 queries); the `count_bar` generator and `diagonal_line` generator are exact and deterministic |
| **Y2** | the fresh family `diagonal_line` on its direct control and its 90 queries | the rule gives a same-shape grid with the main diagonal in the marker colour and no other non-background cell; all 90 queries at two, three and four demonstrations are refused by the shipped gate with 0 right and 0 wrong |
| **Y3** | the in-vocabulary set after the move (1,170 queries) | `count_bar` reads 65 right, 0 wrong and 25 refused of 90 (all 25 ambiguous); in vocabulary 1,003 right, 0 wrong and 167 refused of 1,170; at three demonstrations 354 of 390 (90.77 %), so C1 and C2 stay true |
| **Y4** | the out-of-vocabulary set after the replacement (360 queries) and the retaken report marks | outside the vocabulary 0 right, 0 wrong and 360 refused of 360 (`translate_right`, `extend_right`, `hollow` and `diagonal_line` each 0 right, 0 wrong and 90 refused), so C3 stays true testing a rule outside the vocabulary; the report holds 10 of 12 marks with C4 and L missed; the 50 stored ARC tasks stay 8 right, 0 wrong and 42 refused; binary 200 of 200 through the router and 200 through `tool induce`; `tool induce` gives `430/050` by the colour solver and `tool arc 1e0a9b12` is right; the invariant reading changes no verdict or answer; the span rule still prevents 0 wrong and costs 15 right | those figures match, with C1, C2, C3, C5, C6, R1, R2, R3, B and T true |
| **Y5** | the stored report `reasoning/_data/colour_induction_study.json` is retaken by its own writer (`python3 -m glm_universal.tools colour-induction --write`) and fresh; §13 records its figures and marks; the Phase 178 record in §3 and the Phase 481, 488 and 489 records in §10–§12 stay as written; vocabulary counts, tests and docs carry dated notes; the ARC G6 tally stays at 8 right, 0 wrong, 42 refused and needs no restatement | report fresh, figures match, records dated |
| **E1** | exactness and the holds | exact integers, tuples and strings only; 0 float sites and 0 certain float divisions in changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim |

**Expected, if the changes fit as the first probes showed.** The probes ran
in memory before this declaration and are disclosed here: `count_bar` already
reads 65 right, 0 wrong and 25 ambiguous of 90 (17, 22 and 26 right at two,
three and four demonstrations); a candidate `diagonal_line` gives 90
unsolved refusals with 0 wrong; a candidate `shift_down` also gives 90
refusals and was rejected as too close to `translate_right`, leaving the
fresher diagonal rule. The expected figures are therefore: in vocabulary
1,003 right, 0 wrong and 167 refused of 1,170, with 354 of 390 at three
demonstrations; outside the vocabulary 0 right, 0 wrong and 360 refused of
360; the 50 stored ARC tasks 8 right, 0 wrong and 42 refused; binary 200 of
200; statuses with 90 more `unsolved` (1,003 answered, 24 unread, 124
ambiguous, 15 untested, 364 unsolved, 0 undefined); the span rule prevented 0
and cost 15; the first take gives 2 wrong (both in-vocabulary
`recolour_by_size`); and the report holds 10 of 12 marks (C4 and L missed).

**What this does not do.** It makes no held-out claim; it does not change the
`count_bar` rule, the vocabulary of `colour_induction.py`, the ARC solver,
`is_colour_task`, the ask choice, the conversation, the binary pipeline kit
or `source_material/`.

### 13.1 Measured (23 December 2026, after the code edit and the retake)

| mark | measured | outcome |
|---|---|---|
| **Y1** | `count_bar` is in `IN_VOCAB` (13 families, 1,170 queries at 2, 3 and 4 demonstrations) and not in `OUT_VOCAB`; `diagonal_line` is in `OUT_VOCAB` (4 families, 360 queries) and not in `IN_VOCAB`; both generators are exact and deterministic | met |
| **Y2** | `diagonal_line` draws the main diagonal in the marker colour on a same-shape grid with no other non-background cell; all 90 queries are refused: 0 right, 0 wrong, 90 refused (all `unsolved`) | met |
| **Y3** | in vocabulary 1,003 right, 0 wrong, 167 refused of 1,170; `count_bar` 65 right, 0 wrong, 25 refused of 90 (all 25 ambiguous); at three demonstrations 354 of 390 (90.77 %); C1 and C2 true | met |
| **Y4** | outside the vocabulary 0 right, 0 wrong, 360 refused of 360 (`translate_right`, `extend_right`, `hollow` and `diagonal_line` each 0 right, 0 wrong, 90 refused); C3 true; report 10 of 12 marks with C4 and L missed; the 50 stored ARC tasks 8 right, 0 wrong, 42 refused; binary 200 of 200 both; `tool induce` gives `430/050` by the colour solver and `tool arc 1e0a9b12` is right; invariant reading skipped 532,520 hypotheses over 1,530 queries with 0 verdicts changed; span rule prevented 0 and cost 15; C1, C2, C3, C5, C6, R1, R2, R3, B and T true | met |
| **Y5** | report retaken by its own writer and fresh (`source_digest 83e21793fdb71d23acfd9b58a6b266ba10f32486f95ce48b78eee0ecbb66dd6c`); §3 and §10–§12 stay as written; tests and docs dated; G6 stays 8 right, 0 wrong, 42 refused | met |
| **E1** | 0 float sites and 0 certain float divisions in the changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim | met |

**6 of 6 marks met: Y1–Y5 and E1.** The Phase 490 round moves
`count_bar` into the in-vocabulary set and adds `diagonal_line` outside it.
The in-vocabulary set now holds 13 families and 1,170 queries: 1,003 right,
0 wrong and 167 refused, with 354 of 390 at three demonstrations (C2 met at
90.77 %). `count_bar` itself reads 65 right, 0 wrong and 25 ambiguous
refusals of 90. Outside the vocabulary the four families all read 0 right,
0 wrong and 90 refused each (360 refused of 360), so C3 still tests a rule
outside the vocabulary and stays met.

**The rest of the report.** The 50 stored ARC tasks stay 8 right
(`00dbd492`, `1e0a9b12`, `45737921`, `7953d61e`, `a85d4709`, `ae58858e`,
`b91ae062`, `d631b094`), 0 wrong and 42 refused; the invariant reading
skipped 532,520 hypotheses over 1,530 queries with 0 verdicts changed; the
span rule prevented 0 wrong answers and cost 15 right answers; the first take
gives 2 wrong (both in-vocabulary `recolour_by_size`); the eager control gives
19 wrong in vocabulary and 1 wrong outside (C6 met); statuses are answered
1,003, unread 24, ambiguous 124, untested 15, unsolved 364 and undefined 0;
the binary tasks are unchanged at 200 of 200 through the router and 200
through `tool induce`; `tool induce` gives `430/050` by the colour solver and
`tool arc 1e0a9b12` is right; the Lean file is missing (L missed). Focused
tests pass **93**: 61 across `test_colour_induction.py` (18), `test_arc_agi.py`
(6), `test_colour_conversation.py` (11), `test_colour_conversation_full.py`
(8), `test_colour_route.py` (10) and `test_wiring_round.py` (8), and 32 across
the three ask files.

**Records.** The Phase 178 record in §3 and the Phase 481, 488 and 489
records in §10–§12 stay as written; §13 supersedes their counts on the
synthetic sets. `ARC_AGI_STUDY.md` G6 stays 8 right, 0 wrong, 42 refused.
The live Phase 487 conversation over the expanded 1,170 queries gives 1,140
right, 0 wrong and 30 refused after 151 replies (137 right, 10 still refused),
and the live ask loop gives 137 right, 0 wrong and 151 asks; the stored Phase
487 report stays the record of 1,080 queries. `colour_conversation.py`'s
`EXPECTED_PHASE_481` and the Phase 481 pins in `test_colour_route.py` and
`test_colour_conversation_full.py` are restated, dated. No held check ran.

## 14. Rule induction: a span-rule family outside the vocabulary (Phase 491)

*Added 23 December 2026 (Phase 491). Written before any code edit and before
any wider solver run.*

**The row and the hold-out.** `WORK.yaml` row `rule-induction` (`STATUS.md`
§2.1 item 9; §9 above). No fresh held-out ARC set is in the tree. The 50
stored tasks, `source_material/done/arc_agi_17/data/training` (byte-identical
to the supplied `ARC_AGI/ARC_50`), were seen in Phase 178 and again in Phases
312, 480, 481, 488, 489 and 490. So every figure here is a **development
measurement on seen tasks**, not a held-out result, and no held-out claim is
made. This round answers §9's span-rule bullet ("a family set on which the
span rule prevents an error the unread rule does not"): the stored report
misses C4 because the span rule prevented 0 wrong answers and cost 15 right
answers, and the unread rule already blocks wrong answers from fitted
families. The round adds one out-of-vocabulary family whose true rule is
outside the vocabulary, whose demonstrations four fitted families fit, and
whose leave-one-out test fails, so the shipped gate refuses while the solver
without the span rule answers wrong.

**What is changed.** In `reasoning/colour_induction_study.py`, and nothing
else:

1. a fresh out-of-vocabulary family `recolour_by_exact_size` joins
   `OUT_VOCAB`: its demonstrations are 7×7 grids with two single-colour bars
   on the top and bottom borders (sizes 4 and 6, each demonstration using a
   disjoint pair of colours from 1–9), and its query has bars of sizes 5 and
   7 reusing colours 1 and 2 from the first demonstration; its true rule
   recolours each 4-connected non-background object by its exact cell count
   (4→1, 5→2, 6→3, 7→4; any other size keeps its colour) and leaves the
   background 0 unchanged; the generator is exact and deterministic;
   `task_with_rule` passes the demonstration count to the generator so the
   query grid knows which bars to draw;
2. the out-of-vocabulary set becomes 5 families (450 queries at two, three
   and four demonstrations).

On each of the 90 queries the fitted families `colour_map`,
`recolour_by_size`, `recolour_by_rank` and `recolour_by_border` all fit the
demonstrations, are fully read on the query, and give the same wrong output
(they carry the demonstrated colour map, not the exact-size map), while
their leave-one-out test fails because every demonstration has a colour pair
no other demonstration shows. The shipped gate therefore refuses each query
as untested; the solver without the span rule answers each query wrong. The
unread rule does not refuse these queries; the invariant reading skips 1,057
hypotheses on each because a demonstration brings in a colour, and the 9
fitted families are tried.

**The marks, fixed now.**

| mark | what is measured | met when |
|---|---|---|
| **Z1** | `colour_induction_study.py`: family membership and the new family's direct control | `recolour_by_exact_size` is in `OUT_VOCAB` and not in `IN_VOCAB`; `IN_VOCAB` stays 13 families (1,170 queries) and `OUT_VOCAB` holds 5 families (450 queries); the generator is exact and deterministic; the rule recolours a size-4 bar to colour 1, a size-5 bar to colour 2, a size-6 bar to colour 3 and a size-7 bar to colour 4 on the same shape and leaves background 0 unchanged |
| **Z2** | the new family's 90 queries at two, three and four demonstrations under the four declared solvers | shipped: 0 right, 0 wrong, 90 refused, every refusal `untested` (all four fitted survivors untested); no span rule: 90 wrong answers (all differ from truth); first take: 0 right, 0 wrong, 90 refused; eager: 90 wrong; the reading without the invariant gives the same verdict and answer on every query; C4 becomes true with the span rule preventing 90 wrong answers and its cost staying 15 |
| **Z3** | the out-of-vocabulary set (450 queries) and the retaken report marks | outside the vocabulary shipped 0 right, 0 wrong, 450 refused of 450 (`translate_right`, `extend_right`, `hollow`, `diagonal_line` and `recolour_by_exact_size` each 0 right, 0 wrong, 90 refused), so C3 stays true; no span rule outside 90 wrong; the report holds 11 of 12 marks with only L missed (C1, C2, C3, C4, C5, C6, R1, R2, R3, B and T true) |
| **Z4** | no regression in the stored generator, the ARC solver, the binary tasks and the tool | in vocabulary 1,170 queries: 1,003 right, 0 wrong, 167 refused; at three demonstrations 354 of 390; the 50 stored ARC tasks 8 right, 0 wrong, 42 refused with the same 8 right tasks as §13; binary 200 of 200 through the router and 200 through `tool induce`; `tool induce` gives `430/050` by the colour solver and `tool arc 1e0a9b12` is right; invariant reading skips 627,650 hypotheses over 1,620 queries with 0 verdicts changed; first take gives 2 wrong (both in-vocabulary `recolour_by_size`); eager gives 19 wrong inside and 91 outside; statuses are answered 1,003, unread 24, ambiguous 124, untested 105, unsolved 364, undefined 0; the live ask loop and the live Phase 487 conversation over the 1,170 in-vocabulary queries stay 137 right, 0 wrong, 151 asks and 1,140 right, 0 wrong, 30 refused | those figures match |
| **Z5** | the stored report `reasoning/_data/colour_induction_study.json` is retaken by its own writer (`python3 -m glm_universal.tools colour-induction --write`) and fresh; §14 records its figures and marks; the Phase 178 record in §3 and the Phase 481 and 488–490 records in §10–§13 stay as written; vocabulary counts, tests and docs carry dated notes; the ARC G6 tally stays at 8 right, 0 wrong, 42 refused and needs no restatement; `colour_conversation.py`'s `EXPECTED_PHASE_481` and the Phase 481 pins in `test_colour_route.py` and `test_colour_conversation_full.py` are restated to the retaken report | report fresh, figures match, records dated |
| **E1** | exactness and the holds | exact integers, tuples and strings only; 0 float sites and 0 certain float divisions in changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim |

**Expected, if the family fits as the first probe showed.** The probe ran in
memory before this declaration and is disclosed here: with the new family,
shipped outside reads 0 right, 0 wrong and 450 refused of 450 (each family 0
right, 0 wrong, 90 refused), and the no-span solver reads 0 right, 90 wrong
and 360 refused outside (90 prevented and cost unchanged at 15); in
vocabulary 1,003 right, 0 wrong and 167 refused of 1,170 with 354 of 390 at
three demonstrations; invariant reading skips 627,650 hypotheses over 1,620
queries with 0 verdicts changed; statuses are answered 1,003, unread 24,
ambiguous 124, untested 105, unsolved 364 and undefined 0; first take gives 2
wrong inside and 0 outside; eager gives 19 wrong inside and 91 outside; the
50 stored ARC tasks stay 8 right, 0 wrong and 42 refused; binary 200 of 200
both; and the report holds 11 of 12 marks (C4 now met; only L missed).

**What this does not do.** It makes no held-out claim; it does not change
`reasoning/colour_induction.py` or its vocabulary; it does not change any
existing family, generator or rule; it does not retake the stored Phase 486
`colour_route` report; it does not change `is_colour_task`, the ask choice,
the conversation, the binary pipeline kit or `source_material/`.

### 14.1 Measured (23 December 2026, after the code edit and the retake)

| mark | measured | outcome |
|---|---|---|
| **Z1** | `recolour_by_exact_size` is in `OUT_VOCAB` and not in `IN_VOCAB`; `IN_VOCAB` holds 13 families (1,170 queries) and `OUT_VOCAB` holds 5 families (450 queries); the generator is exact and deterministic at two, three and four demonstrations; the rule recolours objects by exact cell count (4→1, 5→2, 6→3, 7→4), keeps the shape and leaves background 0 unchanged | met |
| **Z2** | on the 90 `recolour_by_exact_size` queries the shipped gate gives 0 right, 0 wrong, 90 refused (every refusal `untested`); the no-span solver gives 90 wrong answers; first take gives 0 right, 0 wrong, 90 refused; eager gives 90 wrong; the reading without the invariant gives the same verdict and answer on every query; C4 is true with 90 wrong answers prevented and cost 15 | met |
| **Z3** | outside the vocabulary 0 right, 0 wrong, 450 refused of 450 (`translate_right`, `extend_right`, `hollow`, `diagonal_line` and `recolour_by_exact_size` each 0 right, 0 wrong, 90 refused), so C3 stays true; no span rule outside 90 wrong; the report holds 11 of 12 marks with only L missed (C1, C2, C3, C4, C5, C6, R1, R2, R3, B and T true) | met |
| **Z4** | in vocabulary 1,170 queries: 1,003 right, 0 wrong, 167 refused; at three demonstrations 354 of 390 (90.77 %); the 50 stored ARC tasks 8 right, 0 wrong, 42 refused with the same 8 right tasks; binary 200 of 200 through the router and 200 through `tool induce`; `tool induce` gives `430/050` by the colour solver and `tool arc 1e0a9b12` is right; invariant reading skipped 627,650 hypotheses over 1,620 queries with 0 verdicts changed; first take gives 2 wrong (both in-vocabulary `recolour_by_size`); eager gives 19 wrong inside and 91 outside; statuses answered 1,003, unread 24, ambiguous 124, untested 105, unsolved 364, undefined 0; the live ask loop and the live Phase 487 conversation over the 1,170 in-vocabulary queries stay 137 right, 0 wrong, 151 asks and 1,140 right, 0 wrong, 30 refused | met |
| **Z5** | report retaken by its own writer and fresh (`source_digest 2196f4de1e5be7bf0954b3d5b6a7b16fee64d2e3c4aee926965a4235890ce679`); §3 and §10–§13 stay as written; tests and docs dated; G6 stays 8 right, 0 wrong, 42 refused; `colour_conversation.py`'s `EXPECTED_PHASE_481` and the Phase 481 pins in `test_colour_route.py` and `test_colour_conversation_full.py` are restated to the retaken report | met |
| **E1** | 0 float sites and 0 certain float divisions in the changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim | met |

**6 of 6 marks met: Z1–Z5 and E1.** The Phase 491 round adds the fresh
out-of-vocabulary family `recolour_by_exact_size` so the span rule earns its
keep. On all 90 of its queries the four fitted families `colour_map`,
`recolour_by_size`, `recolour_by_rank` and `recolour_by_border` fit the
demonstrations, are fully read on the query and agree on the same wrong
output, while each fails its leave-one-out test; the shipped gate refuses
every query as `untested` (0 right, 0 wrong, 90 refused) and the solver
without the span rule answers all 90 wrong. The unread rule does not refuse
these queries. The span rule now prevents 90 wrong answers while its cost
stays 15, so **C4 is met**. The retaken report holds **11 of 12 marks**: B,
C1, C2, C3, C4, C5, C6, R1, R2, R3 and T are met, and only L is missed.

**The rest of the report.** The out-of-vocabulary set is 5 families and 450
queries: `translate_right`, `extend_right`, `hollow`, `diagonal_line` and
`recolour_by_exact_size` each read 0 right, 0 wrong and 90 refused under the
shipped gate, so C3 stays true. In vocabulary the figures are unchanged:
1,003 right, 0 wrong and 167 refused of 1,170, with 354 of 390 (90.77 %) at
three demonstrations, so C1 and C2 stay true. The 50 stored ARC tasks stay 8
right (`00dbd492`, `1e0a9b12`, `45737921`, `7953d61e`, `a85d4709`,
`ae58858e`, `b91ae062`, `d631b094`), 0 wrong and 42 refused; the invariant
reading skipped 627,650 hypotheses over 1,620 queries with 0 verdicts changed;
the first take gives 2 wrong (both in-vocabulary `recolour_by_size`); the
eager control gives 19 wrong in vocabulary and 91 wrong outside; statuses are
answered 1,003, unread 24, ambiguous 124, untested 105, unsolved 364 and
undefined 0; the binary tasks are unchanged at 200 of 200 through the router
and 200 through `tool induce`; `tool induce` gives `430/050` by the colour
solver and `tool arc 1e0a9b12` is right; the Lean file is missing (L missed).
Focused tests pass **94**: 62 across `test_colour_induction.py` (19),
`test_arc_agi.py` (6), `test_colour_conversation.py` (11),
`test_colour_conversation_full.py` (8), `test_colour_route.py` (10) and
`test_wiring_round.py` (8), and 32 across the three ask files.

**Records.** The Phase 178 record in §3 and the Phase 481 and 488–490 records
in §10–§13 stay as written; §14 supersedes their counts on the synthetic sets.
`ARC_AGI_STUDY.md` G6 stays 8 right, 0 wrong, 42 refused. The live ask loop
and the live Phase 487 conversation over the 1,170 in-vocabulary queries stay
137 right, 0 wrong, 151 asks and 1,140 right, 0 wrong, 30 refused; the stored
Phase 487 report stays the record of 1,080 queries. The stored Phase 486
`colour_route` report is not retaken and stays the record of its round.
`colour_conversation.py`'s `EXPECTED_PHASE_481` and the Phase 481 pins in
`test_colour_route.py` and `test_colour_conversation_full.py` are restated,
dated. No held check ran.

## 15. Rule induction: chains of three and four steps under a declared cost bound (Phase 492)

*Added 23 December 2026 (Phase 492). Written before any code edit and before
any wider solver run.*

**The row and the hold-out.** `WORK.yaml` row `rule-induction` (`STATUS.md`
§2.1 item 9; §9 above). No fresh held-out ARC set is in the tree. The 50
stored tasks, `source_material/done/arc_agi_17/data/training` (byte-identical
to the supplied `ARC_AGI/ARC_50`), were seen in Phase 178 and again in Phases
312, 480, 481, 488, 489, 490 and 491. So every figure here is a **development
measurement on seen tasks**, not a held-out result, and no held-out claim is
made. This round answers §9's third bullet ("chains of three or more steps
under a declared cost bound per step (D13) rather than enumeration"): the
vocabulary holds single operators and two-step compositions only, and no
family needs three or more steps.

**What is changed.** In `reasoning/colour_induction.py` and
`reasoning/colour_induction_study.py`, and nothing else:

1. a **bounded chain ladder** joins the vocabulary of
   `reasoning/colour_induction.py`:
   * the declared constants are `CHAIN_MIN_STEPS = 3`, `CHAIN_MAX_STEPS = 4`
     and `CHAIN_STEP_BOUND = 64`; `chain_steps()` returns the 11 costed
     steps, the non-identity cell-permutation operators (the seven
     non-identity symmetries plus the four gravities), each step costing one
     application on every demonstration input and the query;
   * the ladder is tried only when the lower tiers (single operators,
     two-step chains, fitted families) leave the task with no survivor, so
     the lower refusal is always `unsolved` and stays on record in the
     reading's `chain` figures;
   * it deepens one step at a time from depth 1 to `CHAIN_MAX_STEPS`; a
     partial chain is merged with another when both have the same output on
     every demonstration input and on the query (an exact merge: no future
     extension can tell them apart); a chain of depth 3 or 4 that reproduces
     every demonstration output is a survivor, tested by its fit;
   * the frontier after any step is bounded by `CHAIN_STEP_BOUND = 64`
     distinct states, so a step costs at most 64 x 11 = 704 operator
     applications; if a step raises the frontier above the bound the tier
     stops and discards its readings, so the task stays `unsolved` and a
     truncated search never answers;
   * every operator extension tried at every step is counted and reported in
     the reading's `chain` figures, with the number of distinct states kept
     per step;
   * the invariant reading skips the whole chain tier when a demonstration
     changes the colour counts or shows a new colour (a cell-permutation
     chain keeps the colour counts and adds no colour); shape does not skip
     the tier because a turn or transpose changes a shape, and the count is
     one skipped hypothesis in `skipped_by_invariant`, as a fitted family
     counts one (corrected 23 December 2026 before the measurement: a first
     probe found the `chain4` rule's `transpose` step changes a non-square
     shape);
2. two fresh in-vocabulary families join `IN_VOCAB` in
   `reasoning/colour_induction_study.py`: `chain3` and `chain4`, thirty
   queries each at two, three and four demonstrations, drawn by the same
   integer recurrence. Both sample dense 4x4, 4x5, 5x4 or 5x5 grids with
   about half the cells coloured (colours 1-5 on background 0). The true rule
   of `chain3` is `gravity_left`, then `gravity_down`, then `flip_h`; the
   true rule of `chain4` is those three steps then `transpose`. Every step
   keeps the shape and the colour counts. `IN_VOCAB` becomes 15 families
   (1,350 queries) and `OUT_VOCAB` stays 5 families (450 queries).

On both fresh families no single operator, no two-step chain and no fitted
family fits the demonstrations, so every query reaches the chain tier; the
tier's cost is bounded per step and its answer is checked against truth like
every other family.

**The marks, fixed now.**

| mark | what is measured | met when |
|---|---|---|
| **J1** | the bounded chain ladder in `reasoning/colour_induction.py`: its constants and step vocabulary, its exact merge, its per-step bound, its counted cost and its deepening only on failure | `CHAIN_MIN_STEPS = 3`, `CHAIN_MAX_STEPS = 4`, `CHAIN_STEP_BOUND = 64`; `chain_steps()` holds the 11 non-identity cell-permutation operators; a direct three-step control is answered right by the tier with its chain survivor, a direct four-step control is answered right, a lower-tier-survivor control runs no chain tier, and a truncation control with a bound of 1 state refuses without a chain survivor; the focused tests hold |
| **J2** | the fresh families in `reasoning/colour_induction_study.py` | `chain3` and `chain4` are in `IN_VOCAB` and not in `OUT_VOCAB`; `IN_VOCAB` holds 15 families (1,350 queries) and `OUT_VOCAB` holds 5 families (450 queries); both generators are exact and deterministic; every demonstration and query keeps the shape and the colour counts; the direct rules of `chain3` (three steps) and `chain4` (four steps) hold |
| **J3** | the 90 queries of `chain3` and the 90 queries of `chain4` under the shipped solver | every one of the 180 queries is `unsolved` before the round and answered right by the chain tier: 90 right, 0 wrong, 0 refused each; no measured task exceeds the bound of 64 distinct states after a step; the chain extensions tried are counted |
| **J4** | no regression in the stored sets, the ARC solver, the binary tasks, the tool and the report marks | in vocabulary 1,350 queries: 1,183 right, 0 wrong, 167 refused; at three demonstrations 414 of 450 (92.00 %), so C1 and C2 stay true; outside the vocabulary 450 queries: 0 right, 0 wrong, 450 refused, so C3 stays true; the 50 stored ARC tasks stay 8 right, 0 wrong, 42 refused with the same 8 right tasks; binary 200 of 200 through the router and 200 through `tool induce`; `tool induce` gives `430/050` by the colour solver and `tool arc 1e0a9b12` is right; the invariant reading changes no verdict or answer over 1,800 queries; the span rule prevents 90 wrong answers at a cost of 15 (C4 stays met); statuses are answered 1,183, unread 24, ambiguous 124, untested 105, unsolved 364, undefined 0; the report holds 11 of 12 marks with only L missed; the live ask loop stays 137 right, 0 wrong, 151 asks and the live Phase 487 conversation over 1,350 queries reads 1,320 right, 0 wrong, 30 refused | those figures match |
| **J5** | the stored report `reasoning/_data/colour_induction_study.json` is retaken by its own writer (`python3 -m glm_universal.tools colour-induction --write`) and fresh; §15 records its figures and marks; the Phase 178 record in §3 and the Phase 481 and 488-491 records in §10-§14 stay as written; vocabulary counts, tests and docs carry dated notes; the ARC G6 tally stays 8 right, 0 wrong, 42 refused and needs no restatement; `colour_conversation.py`'s `EXPECTED_PHASE_481` and the Phase 481 pins in `test_colour_route.py` and `test_colour_conversation_full.py` are restated to the retaken report | report fresh, figures match, records dated |
| **E1** | exactness and the holds | exact integers, tuples and strings only; 0 float sites and 0 certain float divisions in changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1-G3 unchanged; no held check run; no Lean claim |

**Expected, if the changes fit as the first probes showed.** (Corrected 23
December 2026 before the measurement: the probes below ran the ladder on
every `unsolved` query; the shipped tier also skips the queries the invariant
reading rules out, so the measured extension count is lower and is recorded
in §15.1; marks J1–J5 and E1 are unchanged.) The probes ran
in memory before this declaration and are disclosed here: over the stored
1,620 synthetic queries the ladder ran on the 364 `unsolved` queries, tried
236,940 operator extensions, merged states to a frontier of at most 64
distinct states after a step, changed no verdict and gave no new answer; over
the 50 stored ARC tasks it tried 43,296 extensions with no change; on the
fresh families all 90 queries of `chain3` and all 90 of `chain4` were
`unsolved` before the tier and every one is answered right by the tier
(trying 111,870 extensions per family), so over the stored synthetic set the
ladder tries 460,680 extensions. The expected figures are therefore: in
vocabulary 1,350 queries 1,183 right, 0 wrong, 167 refused, with 414 of 450 at
three demonstrations; outside the vocabulary 0 right, 0 wrong, 450 refused;
the 50 stored ARC tasks 8 right, 0 wrong, 42 refused; binary 200 of 200 both;
statuses answered 1,183, unread 24, ambiguous 124, untested 105, unsolved 364,
undefined 0; the invariant reading skips more hypotheses than the 627,650 of
Phase 491 over 1,620 queries and changes no verdict or answer over 1,800
queries; the span rule prevents 90 and costs 15; the first take gives 2 wrong;
the eager control gives 19 wrong inside and 91 outside; the live ask loop
stays 137 right, 0 wrong, 151 asks; the live Phase 487 conversation gives
1,320 right, 0 wrong, 30 refused; and the report holds 11 of 12 marks (only L
missed).

**What this does not do.** It makes no held-out claim; it does not widen the
chain step vocabulary beyond the 11 cell-permutation operators; it does not
raise the ladder above four steps; it does not change any operator, fitted
family or existing family generator; it does not retake the stored Phase 486
`colour_route` or Phase 487 `colour_conversation_full` reports; it does not
change `is_colour_task`, the ask choice, the conversation, the binary
pipeline kit or `source_material/`.

### 15.1 Measured (23 December 2026, after the code edit and the retake)

| mark | measured | outcome |
|---|---|---|
| **J1** | focused tests hold: `CHAIN_MIN_STEPS = 3`, `CHAIN_MAX_STEPS = 4` and `CHAIN_STEP_BOUND = 64`; `chain_steps()` holds the 11 non-identity cell-permutation operators (7 symmetries and 4 gravities); a direct three-step control and a direct four-step control are answered right with their chain survivors; a lower-tier survivor (`flip_h`) leaves the chain tier off (`ran` false); a truncation control with a bound of 1 state refuses without a chain survivor (`bounded` true, 0 survivors); and the invariant reading skips the whole tier when colour counts change (1 skipped, 0 tried) | met |
| **J2** | `chain3` and `chain4` are in `IN_VOCAB` and not in `OUT_VOCAB`; `IN_VOCAB` holds 15 families (1,350 queries) and `OUT_VOCAB` holds 5 families (450 queries); both generators are exact and deterministic; every demonstration and query keeps the shape and the colour counts; the direct rules hold: `chain3` is `gravity_left`, then `gravity_down`, then `flip_h`; `chain4` is those three then `transpose` | met |
| **J3** | on the 90 queries of `chain3` and the 90 queries of `chain4` the shipped solver answers 90 right, 0 wrong and 0 refused each (180 right of 180); all 180 were `unsolved` before the tier; the chain tier ran on 544 queries (364 existing `unsolved` plus the 180 fresh), tried 324,038 operator extensions, skipped 275 queries by the invariant reading, had 0 bounded tasks, and its largest frontier after a step was 64 states (at the bound, never over) | met |
| **J4** | in vocabulary 1,350 queries: 1,183 right, 0 wrong, 167 refused; at three demonstrations 414 of 450 (92.00 %), so C1 and C2 stay true; outside the vocabulary 450 queries: 0 right, 0 wrong, 450 refused, so C3 stays true; the 50 stored ARC tasks stay 8 right (`00dbd492`, `1e0a9b12`, `45737921`, `7953d61e`, `a85d4709`, `ae58858e`, `b91ae062`, `d631b094`), 0 wrong, 42 refused; binary 200 of 200 through the router and 200 through `tool induce`; `tool induce` gives `430/050` by the colour solver and `tool arc 1e0a9b12` is right; invariant reading skipped 639,545 hypotheses over 1,800 queries with 0 verdicts changed; span rule prevented 90 wrong answers and cost 15 right answers (C4 stays met); first take gives 2 wrong (both in-vocabulary `recolour_by_size`); eager control gives 19 wrong inside and 91 outside; statuses answered 1,183, unread 24, ambiguous 124, untested 105, unsolved 364, undefined 0; the report holds 11 of 12 marks with only L missed; the live ask loop stays 137 right, 0 wrong, 151 asks and the live Phase 487 conversation over 1,350 queries reads 1,320 right, 0 wrong, 30 refused | met |
| **J5** | report retaken by its own writer and fresh (`source_digest 25ea013a3fcf7f8186f49b312de4dbd4c7a1db145729ab36a19059b067afe776`); §3 and §10–§14 stay as written; tests and docs dated; G6 stays 8 right, 0 wrong, 42 refused; `colour_conversation.py`'s `EXPECTED_PHASE_481` and the Phase 481 pins in `test_colour_route.py` and `test_colour_conversation_full.py` are restated to the retaken report | met |
| **E1** | 0 float sites and 0 certain float divisions in the changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim | met |

**6 of 6 marks met: J1–J5 and E1.** The Phase 492 round adds the bounded
chain ladder of three and four steps to `reasoning/colour_induction.py` and
the fresh in-vocabulary families `chain3` and `chain4` to
`reasoning/colour_induction_study.py`. Both fresh families are answered 90
right each with 0 wrong and 0 refused, so the in-vocabulary set grows to 15
families and 1,350 queries: 1,183 right, 0 wrong and 167 refused, with 414 of
450 (92.00 %) at three demonstrations, so C1 and C2 stay met. Outside the
vocabulary the 450 queries stay 0 right, 0 wrong and 450 refused, so no chain
answer appears outside and C3 stays met. The 50 stored ARC tasks stay 8 right,
0 wrong and 42 refused; binary tasks 200 of 200 both; the span rule prevents
90 wrong answers at a cost of 15 so C4 stays met; the invariant reading skips
639,545 hypotheses over 1,800 queries with 0 verdicts changed; the first take
gives 2 wrong; the eager control gives 19 wrong inside and 91 outside;
statuses are answered 1,183, unread 24, ambiguous 124, untested 105, unsolved
364 and undefined 0; the report holds **11 of 12 marks** with only L missed.

**The chain ladder's cost and the two declaration corrections.** The chain
tier ran on 544 queries (the 364 `unsolved` queries of the stored set and the
180 fresh queries) and tried 324,038 operator extensions; the invariant
reading skipped the tier on 275 of those 544 queries (no cell-permutation
chain can fit when colour counts change or a colour is new), so the measured
extension count is lower than the 460,680 of the pre-registration's probe
(which ran the ladder on every `unsolved` query; the correction note in §15
records this). No measured task was bounded: the largest frontier after a step
was 64 distinct states, at the declared bound and never over. Mark J4's
three-demonstration condition was corrected before the measurement from 414
of 420 to 414 of 450 by an arithmetic slip in the declaration (15 families
hold 450 queries at three demonstrations); the measured figure is 414 of 450
(92.00 %), at or above the declared 90 % of C2.

**The two fresh families.** `chain3` (dense 4×4 to 5×5 grids, rule
`gravity_left` then `gravity_down` then `flip_h`) and `chain4` (those three
steps then `transpose`) each sample grids with colours 1–5 on background 0,
about half coloured. Every one of their 180 queries was `unsolved` before the
round; the chain tier answered all 180 right, with 90 right, 0 wrong and 0
refused each. A direct three-step control and a direct four-step control pass,
and the truncation control with a bound of 1 state refuses without a chain
survivor. Focused tests pass **96**: 64 across `test_colour_induction.py`
(21), `test_arc_agi.py` (6), `test_colour_conversation.py` (11),
`test_colour_conversation_full.py` (8), `test_colour_route.py` (10) and
`test_wiring_round.py` (8), and 32 across the three ask files.

**Records.** The Phase 178 record in §3 and the Phase 481 and 488–491 records
in §10–§14 stay as written; §15 supersedes their counts on the synthetic
sets. `ARC_AGI_STUDY.md` G6 stays 8 right, 0 wrong, 42 refused. The live ask
loop stays 137 right, 0 wrong, 151 asks and the live Phase 487 conversation
over 1,350 queries reads 1,320 right, 0 wrong, 30 refused; the stored Phase
487 report stays the record of 1,080 queries. The stored Phase 486
`colour_route` report is not retaken and stays the record of its round.
`colour_conversation.py`'s `EXPECTED_PHASE_481` and the Phase 481 pins in
`test_colour_route.py` and `test_colour_conversation_full.py` are restated,
dated. No held check ran.

## 16. Rule induction: a per-object lift operator on the stored ARC tasks (Phase 493)

*Added 23 December 2026 (Phase 493). Written before any code edit and before
any wider solver run.*

**The row and the hold-out.** `WORK.yaml` row `rule-induction` (`STATUS.md`
§2.1 item 9). This round takes the first open item of §9: "a wider vocabulary
that pays its way on real grids (per-object operators, line drawing, local
rules — a first try at local rules gave 0 new solves and was not shipped),
measured on a **fresh held-out ARC set**: the 50 stored tasks are no longer
held out for this solver". No fresh held-out ARC set is in the tree. The 50
stored tasks, `source_material/done/arc_agi_17/data/training` (byte-identical
to the supplied `ARC_AGI/ARC_50`), were seen in Phase 178 and again in Phases
312, 480, 481, 488, 489, 490, 491 and 492. So every figure here is a
**development measurement on seen tasks**, not a held-out result, and no
held-out claim is made. The round takes the **per-object operators** part of
the open item: one new exact operator that moves objects, with no new family
generator and no change to any set count.

**What is changed.** In `reasoning/colour_induction.py` and the records, and
nothing else:

1. one parameter-free **per-object operator** joins the vocabulary of
   `reasoning/colour_induction.py`: `lift_objects(g, bg)`.
   * It splits the grid into its 4-connected non-background objects
     (`components(g, bg)`) and moves each object up by its own height: an
     object whose top row is `r0` and bottom row is `r1` has height
     `h = r1 - r0 + 1`, and each of its cells `(r, c)` goes to `(r - h, c)`.
     The grid shape is kept, and every colour count is kept when the move is
     defined.
   * It returns `None` (no output, so the operator does not fit) when any
     moved cell would leave the grid or land on a cell already taken by
     another object. It never moves part of an object.
   * It has `shape_keep=True` and `count_keep=False`, so it is skipped by the
     invariant reading when a demonstration breaks shape or brings a new
     colour; it is not in `chain_steps()`, which stays the 11
     cell-permutation steps (7 symmetries and 4 gravities); the operator
     count in `operators()` grows from 33 to 34.
   * It carries `composes=False`: the two-step reading takes only operators
     with `composes=True`, so `lift_objects` is tried as a single operator
     only. The declaration fixes this because a probe in memory found that
     if it joins the two-step chains, 11 in-vocabulary queries that are
     answered right become ambiguous (`lift_objects then gravity_down` twice,
     `lift_objects then crop` five times and `lift_objects then bar_of_cells`
     or `lift_objects then bar_of_objects` four times); the operator is kept
     out of chains so the stored synthetic tallies stay as they are.
2. no task family, no set count, no fitted family and no other operator is
   changed: `IN_VOCAB` stays 15 families (1,350 queries), `OUT_VOCAB` stays
   5 families (450 queries), and `reasoning/colour_induction_study.py` only
   gains dated notes.

**The marks, fixed now.**

| mark | what is measured | met when |
|---|---|---|
| **K1** | the new per-object operator in `reasoning/colour_induction.py` | `lift_objects` is in `operators()` with `shape_keep=True`, `count_keep=False` and `composes=False`; `operators()` holds 34 operators and `chain_steps()` still holds the 11 cell-permutation steps; a direct rectangle control moves each object up by its own height; an object touching the top row, and two objects whose moves would overlap, return `None`; a two-step reading never names `lift_objects` (the `firsts` list holds 32 operators, not 33); the focused tests hold |
| **K2** | the 50 stored ARC tasks (seen, development only) and `tool arc` | the stored tasks read **9 right, 0 wrong, 41 refused**; the new right task is `5521c0d9`, answered right by `lift_objects` on all its training pairs and on its test; the other 8 right tasks are the same 8 (`00dbd492`, `1e0a9b12`, `45737921`, `7953d61e`, `a85d4709`, `ae58858e`, `b91ae062`, `d631b094`); no task becomes wrong; `tool arc 5521c0d9` is right; the ARC graph G6 tally is restated to 9 right, 0 wrong and 41 refused |
| **K3** | no regression on the in-vocabulary set, the tool and the report marks | in vocabulary 1,350 queries: 1,183 right, 0 wrong, 167 refused; at three demonstrations 414 of 450 (92.00 %), so C1 and C2 stay true; statuses answered 1,183, unread 24, ambiguous 124, untested 105, unsolved 364, undefined 0; span rule prevents 90 wrong answers at a cost of 15 (C4 stays met); first take gives 2 wrong; eager gives 19 wrong inside; `tool induce` gives `430/050` by the colour solver; the report holds 11 of 12 marks with only L missed; the live ask loop stays 137 right, 0 wrong, 151 asks and the live Phase 487 conversation over 1,350 queries reads 1,320 right, 0 wrong, 30 refused | those figures match |
| **K4** | no regression outside, binary tasks, chain tier and invariant reading | outside the vocabulary 450 queries: 0 right, 0 wrong, 450 refused, so C3 stays true; binary 200 of 200 through the router and 200 through `tool induce`; eager gives 91 wrong outside; invariant reading skips 640,627 hypotheses over 1,800 queries with 0 verdicts changed (639,545 plus 1,082 queries where `lift_objects` is skipped); the chain tier figures stay 544 queries, 324,038 extensions tried, 0 bounded, 64 states at most and 180 survivors; `tool arc 1e0a9b12` is right; no task moves from right to refused except the stored tally above | those figures match |
| **K5** | the stored report, records, pins and docs | `reasoning/_data/colour_induction_study.json` is retaken by its own writer (`python3 -m glm_universal.tools colour-induction --write`) and fresh; §16 records its figures and marks; §3 and §10–§15 stay as written; `ARC_AGI_STUDY.md` G6 and §8 and `reasoning/arc_relation_graph.py` G6 are restated, dated, to 9 right, 0 wrong, 41 refused with the nine task names; `colour_conversation.py`'s `EXPECTED_PHASE_481` and the pins in `test_arc_agi.py`, `test_colour_route.py` and `test_colour_conversation_full.py` carry the nine names; `test_colour_induction.py` gains one test for `lift_objects` and `5521c0d9` (22 tests); vocabulary counts, tests and docs carry dated notes | report fresh, figures match, records dated |
| **E1** | exactness and the holds | exact integers, tuples and strings only; 0 float sites and 0 certain float divisions in changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1-G3 unchanged; no held check run; no Lean claim |

**Expected, if the changes fit as the probes showed.** The probes ran in
memory before this declaration and are disclosed here: `lift_objects` fits all
three training pairs and the test answer of `5521c0d9` (9 right, 0 wrong, 41
refused over the 50 stored tasks: the old 8 right plus `5521c0d9`), and no
other stored task fits it; tried as a single operator only (not in two-step
chains), it changes no synthetic verdict or answer, keeps the chain figures
at 544 queries, 324,038 extensions, 0 bounded and 64 states at most, and adds
one skipped hypothesis on 1,082 of the 1,800 queries (invariant skipped
640,627, up from 639,545, with 0 verdicts changed); kept in two-step chains
it would turn 11 answered in-vocabulary queries into ambiguous refusals, so
`composes=False` is declared. The expected figures are therefore: stored ARC
9 right, 0 wrong, 41 refused; in vocabulary 1,350 queries 1,183 right, 0
wrong, 167 refused with 414 of 450 at three demonstrations; outside the
vocabulary 450 queries 0 right, 0 wrong, 450 refused; binary 200 of 200 both;
statuses answered 1,183, unread 24, ambiguous 124, untested 105, unsolved
364, undefined 0; invariant skipped 640,627 with 0 verdicts changed; span rule
prevents 90 and costs 15; first take gives 2 wrong; eager gives 19 wrong
inside and 91 outside; the live ask loop stays 137 right, 0 wrong, 151 asks;
the live Phase 487 conversation gives 1,320 right, 0 wrong, 30 refused; and
the report holds 11 of 12 marks (only L missed).

**What this does not do.** It makes no held-out claim; it adds no other
operator, no line-drawing or local-rule family and no new task family; it
does not change any operator, fitted family, chain step, task generator or
set count; it does not compose `lift_objects` in two-step chains or in the
chain ladder; it does not retake the stored Phase 486 `colour_route` or Phase
487 `colour_conversation_full` reports; it does not change `is_colour_task`,
the ask choice, the conversation, the binary pipeline kit or
`source_material/`.

### 16.1 Measured (23 December 2026, after the code edit and the retake)

| mark | measured | outcome |
|---|---|---|
| **K1** | focused tests hold: `lift_objects` is in `operators()` with `shape_keep=True`, `count_keep=False` and `composes=False`; `operators()` holds 34 operators, `chain_steps()` still holds the 11 cell-permutation steps (7 symmetries and 4 gravities), and the composable `firsts` list holds 32 operators, not 33; a direct rectangle control moves each object up by its own height; an object on the top row returns `None`; two objects whose moves land on the same cell return `None`; `test_colour_induction.py` holds 22 tests | met |
| **K2** | the 50 stored ARC tasks (seen, development measurement only) read 9 right, 0 wrong, 41 refused; the new right task is `5521c0d9`, answered right by `lift_objects` on all three training pairs and on its test; the other eight right tasks are `00dbd492`, `1e0a9b12`, `45737921`, `7953d61e`, `a85d4709`, `ae58858e`, `b91ae062` and `d631b094`; no task is wrong; `tool arc 5521c0d9` is right; `ARC_AGI_STUDY.md` G6 and §8 and `reasoning/arc_relation_graph.py` G6 are restated, dated, to 9 right, 0 wrong, 41 refused with the nine task names | met |
| **K3** | in vocabulary 1,350 queries: 1,183 right, 0 wrong, 167 refused; at three demonstrations 414 of 450 (92.00 %), so C1 and C2 stay true; statuses answered 1,183, unread 24, ambiguous 124, untested 105, unsolved 364, undefined 0; span rule prevents 90 wrong answers and costs 15 (C4 stays met); first take gives 2 wrong; eager gives 19 wrong inside; `tool induce` gives `430/050` by the colour solver; the report holds 11 of 12 marks with only L missed; the live ask loop stays 137 right, 0 wrong, 151 asks and the live Phase 487 conversation over 1,350 queries reads 1,320 right, 0 wrong, 30 refused | met |
| **K4** | outside the vocabulary 450 queries: 0 right, 0 wrong, 450 refused, so C3 stays true; binary 200 of 200 through the router and 200 through `tool induce`; eager gives 91 wrong outside; invariant reading skipped 640,627 hypotheses over 1,800 queries with 0 verdicts changed (639,545 plus the 1,082 queries where `lift_objects` is skipped); the chain tier figures stay 544 queries, 324,038 extensions tried, 0 bounded, 64 states at most and 180 survivors; `tool arc 1e0a9b12` is right; no stored ARC task became wrong or lost its right answer (8 right remain and `5521c0d9` joins them) | met |
| **K5** | the stored report is retaken by its own writer and fresh (`source_digest 5efb3c6c7efee6680863270502b174c1f8d4a37a129b07b1c2ba0e24fd357d14`); §3 and §10–§15 stay as written; `ARC_AGI_STUDY.md` G6 and §8 and `arc_relation_graph.py` G6 are restated, dated; `colour_conversation.py`'s `EXPECTED_PHASE_481` and the pins in `test_arc_agi.py`, `test_colour_route.py` and `test_colour_conversation_full.py` carry the nine names; `test_colour_induction.py` gains one test (22 tests); vocabulary counts, tests and docs carry dated notes | met |
| **E1** | 0 float sites and 0 certain float divisions in the changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim | met |

**6 of 6 marks met: K1–K5 and E1.** The Phase 493 round adds one
parameter-free per-object operator, `lift_objects`, to
`reasoning/colour_induction.py`. It moves each 4-connected non-background
object up by its own height, keeps the grid shape, refuses (returns `None`)
when a move would leave the grid or overlap another object, and is tried as a
single operator only (`composes=False`): the composable list holds 32
operators, so a two-step reading never names it. The probe's finding is
confirmed: kept in two-step chains it would turn 11 answered in-vocabulary
queries into ambiguous refusals, so it is kept out of chains and the stored
synthetic tallies stay exactly as they were.

**The new stored right task and the unchanged sets.** On the seen 50 stored
ARC tasks (no held-out claim), the solver now answers **9 right, 0 wrong and
41 refused**: `5521c0d9` is answered right by `lift_objects` on all three
training pairs and on its test, and the other eight right tasks are unchanged.
The in-vocabulary set stays 15 families and 1,350 queries with 1,183 right, 0
wrong and 167 refused, and 414 of 450 (92.00 %) at three demonstrations; the
out-of-vocabulary set stays 5 families and 450 queries with 0 right, 0 wrong
and 450 refused; binary 200 of 200 both; statuses answered 1,183, unread 24,
ambiguous 124, untested 105, unsolved 364, undefined 0; invariant skipped
640,627 over 1,800 queries with 0 verdicts changed; span rule 90 prevented and
15 cost; first take 2 wrong; eager 19 wrong inside and 91 outside; chain tier
544 queries, 324,038 tried, 0 bounded, 64 states at most, 180 survivors; the
live ask loop 137 right, 0 wrong, 151 asks; the live Phase 487 conversation
1,320 right, 0 wrong, 30 refused; and the report holds **11 of 12 marks**
with only L missed.

**Checks and records.** Focused tests pass **97**: 65 across six colour, ARC
and wiring files (`test_colour_induction.py` 22, `test_arc_agi.py` 6,
`test_colour_conversation.py` 11, `test_colour_conversation_full.py` 8,
`test_colour_route.py` 10, `test_wiring_round.py` 8) and 32 across the three
ask files. Changed modules have 0 float sites and 0 certain float divisions;
`source_material/` is unchanged; no label, calibration gate G1–G3, iron catch
test or hold changed; no held check ran and no Lean claim is made. The stored
report is fresh with digest
`5efb3c6c7efee6680863270502b174c1f8d4a37a129b07b1c2ba0e24fd357d14`;
`ARC_AGI_STUDY.md` G6 and §8 and `reasoning/arc_relation_graph.py` G6 are
restated, dated; the `EXPECTED_PHASE_481` and test pins carry the nine ARC
names; the stored Phase 486 `colour_route` and Phase 487
`colour_conversation_full` reports are not retaken and stay as the records of their rounds.

## 17. Rule induction: a line-drawing operator to the hub on the stored ARC tasks (Phase 494)

*Added 23 December 2026 (Phase 494). Written before any code edit and before
any wider solver run.*

**The row and the hold-out.** `WORK.yaml` row `rule-induction` (`STATUS.md`
§2.1 item 9). This round takes the **line-drawing** part of the first open
item of §9: "a wider vocabulary that pays its way on real grids (per-object
operators, line drawing, local rules — a first try at local rules gave 0 new
solves and was not shipped), measured on a **fresh held-out ARC set**: the 50
stored tasks are no longer held out for this solver". The per-object operators
part was taken by Phase 493 (§16); a first try at local rules gave 0 new
solves and is not retaken. No fresh held-out ARC set is in the tree. The 50
stored tasks, `source_material/done/arc_agi_17/data/training` (byte-identical
to the supplied `ARC_AGI/ARC_50`), were seen in Phase 178 and again in Phases
312, 480, 481, 488, 489, 490, 491, 492 and 493. So every figure here is a
**development measurement on seen tasks**, not a held-out result, and no
held-out claim is made. The round adds one exact line-drawing operator, with
no new family generator and no change to any set count.

**What is changed.** In `reasoning/colour_induction.py` and the records, and
nothing else:

1. one parameter-free **line-drawing operator** joins the vocabulary of
   `reasoning/colour_induction.py`: `lines_to_hub(g, bg)`, placed after
   `lift_objects`.
   * **The hub and the markers.** It splits the grid into its 4-connected
     non-background objects (`components(g, bg)`). It returns `None` (no
     output, so the operator does not fit) unless exactly one object has more
     than one cell (the **hub**) and every other object is a single cell (a
     **marker**).
   * **The lines.** Let the hub's row span be `h0..h1` and its column span
     `c0..c1`. For each marker of colour `c` at `(r, k)`: if `h0 <= r <= h1`
     and `k < c0`, it writes `c` along row `r` from column `k + 1` to
     `c0 - 1`; if `h0 <= r <= h1` and `k > c1`, it writes `c` along row `r`
     from column `c1 + 1` to `k - 1`; if `c0 <= k <= c1` and `r < h0`, it
     writes `c` along column `k` from row `r + 1` to `h0 - 1`; if
     `c0 <= k <= c1` and `r > h1`, it writes `c` along column `k` from row
     `h1 + 1` to `r - 1`. A marker that shares neither a hub row nor a hub
     column is left alone. Each line runs from the marker to the edge of the
     hub, in the marker's own colour.
   * **Refusals.** It returns `None` when any line would write over a cell
     that is not background (so overlapping lines or a line through another
     object are refused, never painted over). The grid shape is kept.
   * It has `shape_keep=True` and `count_keep=False`, so it is skipped by the
     invariant reading when a demonstration breaks shape or brings a new
     colour; it is not in `chain_steps()`, which stays the 11
     cell-permutation steps (7 symmetries and 4 gravities); the operator
     count in `operators()` grows from 34 to 35.
   * It carries `composes=False`: the two-step reading takes only operators
     with `composes=True`, so `lines_to_hub` is tried as a single operator
     only. The declaration fixes this because a probe in memory found that if
     it joins the two-step chains, 9 in-vocabulary queries that are answered
     right become ambiguous (`lines_to_hub` then a later step or an earlier
     step then `lines_to_hub`); the operator is kept out of chains so the
     stored synthetic tallies stay as they are. The composable `firsts` list
     therefore stays at 32 operators.
2. no task family, no set count, no fitted family and no other operator is
   changed: `IN_VOCAB` stays 15 families (1,350 queries), `OUT_VOCAB` stays
   5 families (450 queries), and `reasoning/colour_induction_study.py` only
   gains dated notes.

**The marks, fixed now.**

| mark | what is measured | met when |
|---|---|---|
| **F1** | the new line-drawing operator in `reasoning/colour_induction.py` | `lines_to_hub` is in `operators()` with `shape_keep=True`, `count_keep=False` and `composes=False`; `operators()` holds 35 operators, `chain_steps()` still holds the 11 cell-permutation steps and the composable `firsts` list holds 32 operators, not 33; a direct control with one 2x2 hub and aligned markers draws the horizontal and vertical lines to the hub and leaves unaligned markers alone; a grid with two multi-cell objects, a grid with no multi-cell object and a line that would cross another object return `None`; a two-step reading never names `lines_to_hub`; the focused tests hold |
| **F2** | the 50 stored ARC tasks (seen, development only) and `tool arc` | the stored tasks read **10 right, 0 wrong, 40 refused**; the new right task is `d43fd935`, answered right by `lines_to_hub` on all three of its training pairs and on its test; the other 9 right tasks are the same 9 (`00dbd492`, `1e0a9b12`, `45737921`, `5521c0d9`, `7953d61e`, `a85d4709`, `ae58858e`, `b91ae062`, `d631b094`); no task becomes wrong; `tool arc d43fd935` is right; the ARC graph G6 tally is restated to 10 right, 0 wrong and 40 refused |
| **F3** | no regression on the in-vocabulary set, the tool and the report marks | in vocabulary 1,350 queries: 1,183 right, 0 wrong, 167 refused; at three demonstrations 414 of 450 (92.00 %), so C1 and C2 stay true; statuses answered 1,183, unread 24, ambiguous 124, untested 105, unsolved 364, undefined 0; span rule prevents 90 wrong answers at a cost of 15 (C4 stays met); first take gives 2 wrong; eager gives 19 wrong inside; `tool induce` gives `430/050` by the colour solver; the report holds 11 of 12 marks with only L missed; the live ask loop stays 137 right, 0 wrong, 151 asks and the live Phase 487 conversation over 1,350 queries reads 1,320 right, 0 wrong, 30 refused | those figures match |
| **F4** | no regression outside, binary tasks, chain tier and invariant reading | outside the vocabulary 450 queries: 0 right, 0 wrong, 450 refused, so C3 stays true; binary 200 of 200 through the router and 200 through `tool induce`; eager gives 91 wrong outside; invariant reading skips 641,709 hypotheses over 1,800 queries with 0 verdicts changed (640,627 plus 1,082 queries where `lines_to_hub` is skipped); the chain tier figures stay 544 queries, 324,038 extensions tried, 0 bounded, 64 states at most and 180 survivors; `tool arc 1e0a9b12` is right; no task moves from right to refused except the stored tally above | those figures match |
| **F5** | the stored report, records, pins and docs | `reasoning/_data/colour_induction_study.json` is retaken by its own writer (`python3 -m glm_universal.tools colour-induction --write`) and fresh; §17 records its figures and marks; §3 and §10–§16 stay as written; `ARC_AGI_STUDY.md` G6 and §8 and `reasoning/arc_relation_graph.py` G6 are restated, dated, to 10 right, 0 wrong, 40 refused with the ten task names; `colour_conversation.py`'s `EXPECTED_PHASE_481` and the pins in `test_arc_agi.py`, `test_colour_route.py` and `test_colour_conversation_full.py` carry the ten names; `test_colour_induction.py` gains one test for `lines_to_hub` and `d43fd935` (23 tests); vocabulary counts, tests and docs carry dated notes | report fresh, figures match, records dated |
| **E1** | exactness and the holds | exact integers, tuples and strings only; 0 float sites and 0 certain float divisions in changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1-G3 unchanged; no held check run; no Lean claim |

**Expected, if the changes fit as the probes showed.** The probes ran in
memory before this declaration and are disclosed here: `lines_to_hub` fits
all three training pairs and the test answer of `d43fd935` (10 right, 0
wrong, 40 refused over the 50 stored tasks: the old 9 right plus `d43fd935`),
and no other stored task fits it; tried as a single operator only (not in
two-step chains), it changes no synthetic verdict or answer, keeps the chain
figures at 544 queries, 324,038 extensions, 0 bounded and 64 states at most,
adds one skipped hypothesis on 1,082 of the 1,800 queries (invariant skipped
641,709, up from 640,627, with 0 verdicts changed), and leaves the live ask
loop (137 right, 0 wrong, 151 asks) and the live Phase 487 conversation
(1,320 right, 0 wrong, 30 refused) unchanged; kept in two-step chains it
would turn 9 answered in-vocabulary queries into ambiguous refusals, so
`composes=False` is declared. The expected figures are therefore: stored ARC
10 right, 0 wrong, 40 refused; in vocabulary 1,350 queries 1,183 right, 0
wrong, 167 refused with 414 of 450 at three demonstrations; outside the
vocabulary 450 queries 0 right, 0 wrong, 450 refused; binary 200 of 200 both;
statuses answered 1,183, unread 24, ambiguous 124, untested 105, unsolved
364, undefined 0; invariant skipped 641,709 with 0 verdicts changed; span rule
prevents 90 and costs 15; first take gives 2 wrong; eager gives 19 wrong
inside and 91 outside; the live ask loop stays 137 right, 0 wrong, 151 asks;
the live Phase 487 conversation gives 1,320 right, 0 wrong, 30 refused; and
the report holds 11 of 12 marks (only L missed).

**What this does not do.** It makes no held-out claim; it adds no other
operator, no local-rule family and no new task family; it does not change any
operator, fitted family, chain step, task generator or set count; it does not
compose `lines_to_hub` in two-step chains or in the chain ladder; it does not
retake the stored Phase 486 `colour_route` or Phase 487
`colour_conversation_full` reports; it does not change `is_colour_task`,
the ask choice, the conversation, the binary pipeline kit or
`source_material/`.

### 17.1 Measured (23 December 2026, after the code edit and the retake)

| mark | measured | outcome |
|---|---|---|
| **F1** | focused tests hold: `lines_to_hub` is in `operators()` with `shape_keep=True`, `count_keep=False` and `composes=False`; `operators()` holds 35 operators, `chain_steps()` still holds the 11 cell-permutation steps (7 symmetries and 4 gravities), and the composable `firsts` list holds 32 operators, not 33; a direct control with one 2x2 hub at rows 2-3 and columns 2-3 draws colour 2 down its column and colour 1 right along its row to the hub and leaves the unaligned markers 6 and 5 alone; a grid with no multi-cell object returns `None`; a grid with two multi-cell objects returns `None`; a line that would cross another object returns `None`; `test_colour_induction.py` holds 23 tests | met |
| **F2** | the 50 stored ARC tasks (seen, development measurement only) read 10 right, 0 wrong, 40 refused; the new right task is `d43fd935`, answered right by `lines_to_hub` on all three training pairs and on its test; the other nine right tasks are `00dbd492`, `1e0a9b12`, `45737921`, `5521c0d9`, `7953d61e`, `a85d4709`, `ae58858e`, `b91ae062` and `d631b094`; no task is wrong; `tool arc d43fd935` is right; `ARC_AGI_STUDY.md` G6 and §8 and `reasoning/arc_relation_graph.py` G6 are restated, dated, to 10 right, 0 wrong, 40 refused with the ten task names | met |
| **F3** | in vocabulary 1,350 queries: 1,183 right, 0 wrong, 167 refused; at three demonstrations 414 of 450 (92.00 %), so C1 and C2 stay true; statuses answered 1,183, unread 24, ambiguous 124, untested 105, unsolved 364, undefined 0; span rule prevents 90 wrong answers and costs 15 (C4 stays met); first take gives 2 wrong; eager gives 19 wrong inside; `tool induce` gives `430/050` by the colour solver; the report holds 11 of 12 marks with only L missed; the live ask loop stays 137 right, 0 wrong, 151 asks and the live Phase 487 conversation over 1,350 queries reads 1,320 right, 0 wrong, 30 refused | met |
| **F4** | outside the vocabulary 450 queries: 0 right, 0 wrong, 450 refused, so C3 stays true; binary 200 of 200 through the router and 200 through `tool induce`; eager gives 91 wrong outside; invariant reading skipped 641,709 hypotheses over 1,800 queries with 0 verdicts changed (640,627 plus 1,082 queries where `lines_to_hub` is skipped); the chain tier figures stay 544 queries, 324,038 extensions tried, 0 bounded, 64 states at most and 180 survivors; `tool arc 1e0a9b12` is right; no stored ARC task became wrong or lost its right answer (9 right remain and `d43fd935` joins them) | met |
| **F5** | the stored report is retaken by its own writer and fresh (`source_digest fda360ee9174b17d13fcbd94cd10d7ef10ce375bb001d722be5a0df94381b2eb`); §3 and §10–§16 stay as written; `ARC_AGI_STUDY.md` G6 and §8 and `arc_relation_graph.py` G6 are restated, dated; `colour_conversation.py`'s `EXPECTED_PHASE_481` and the pins in `test_arc_agi.py`, `test_colour_route.py` and `test_colour_conversation_full.py` carry the ten names; `test_colour_induction.py` gains one test (23 tests); vocabulary counts, tests and docs carry dated notes | met |
| **E1** | 0 float sites and 0 certain float divisions in the changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim | met |

**6 of 6 marks met: F1–F5 and E1.** The Phase 494 round adds one
parameter-free line-drawing operator, `lines_to_hub`, to
`reasoning/colour_induction.py`. It takes the one 4-connected non-background
object with more than one cell as the hub (every other object must be a
single-cell marker), draws a straight line of each marker's colour from the
marker to the edge of the hub along the marker's row or column when it shares
a hub row or column, leaves unaligned markers alone, and refuses (returns
`None`) when a line would cross another object or when there is not exactly
one hub. It is tried as a single operator only (`composes=False`): the
composable list holds 32 operators, so a two-step reading never names it. The
probe's finding is confirmed: kept in two-step chains it would turn 9 answered
in-vocabulary queries into ambiguous refusals, so it is kept out of chains
and the stored synthetic tallies stay exactly as they were.

**The new stored right task and the unchanged sets.** On the seen 50 stored
ARC tasks (no held-out claim), the solver now answers **10 right, 0 wrong and
40 refused**: `d43fd935` is answered right by `lines_to_hub` on all three
training pairs and on its test, and the other nine right tasks are unchanged.
The in-vocabulary set stays 15 families and 1,350 queries with 1,183 right, 0
wrong and 167 refused, and 414 of 450 (92.00 %) at three demonstrations; the
out-of-vocabulary set stays 5 families and 450 queries with 0 right, 0 wrong
and 450 refused; binary 200 of 200 both; statuses answered 1,183, unread 24,
ambiguous 124, untested 105, unsolved 364, undefined 0; invariant skipped
641,709 over 1,800 queries with 0 verdicts changed; span rule 90 prevented and
15 cost; first take 2 wrong; eager 19 wrong inside and 91 outside; chain tier
544 queries, 324,038 tried, 0 bounded, 64 states at most, 180 survivors; the
live ask loop 137 right, 0 wrong, 151 asks; the live Phase 487 conversation
1,320 right, 0 wrong, 30 refused; and the report holds **11 of 12 marks**
with only L missed.

**Checks and records.** Focused tests pass **98**: 66 across six colour, ARC
and wiring files (`test_colour_induction.py` 23, `test_arc_agi.py` 6,
`test_colour_conversation.py` 11, `test_colour_conversation_full.py` 8,
`test_colour_route.py` 10, `test_wiring_round.py` 8) and 32 across the three
ask files. Changed modules have 0 float sites and 0 certain float divisions;
`source_material/` is unchanged; no label, calibration gate G1–G3, iron catch
test or hold changed; no held check ran and no Lean claim is made. The stored
report is fresh with digest
`fda360ee9174b17d13fcbd94cd10d7ef10ce375bb001d722be5a0df94381b2eb`;
`ARC_AGI_STUDY.md` G6 and §8 and `reasoning/arc_relation_graph.py` G6 are
restated, dated; the `EXPECTED_PHASE_481` and test pins carry the ten ARC
names; the stored Phase 486 `colour_route` and Phase 487
`colour_conversation_full` reports are not retaken and stay as the records of
their rounds.

## 18. Rule induction: a local-rule family measured, not shipped, on the stored ARC tasks (Phase 495)

*Added 23 December 2026 (Phase 495). Written before any code edit and before
any wider solver run.*

**The row and the hold-out.** `WORK.yaml` row `rule-induction` (`STATUS.md`
§2.1 item 9). This round takes the **local-rule** part of the first open item
of §9: "a wider vocabulary that pays its way on real grids (per-object
operators, line drawing, local rules — a first try at local rules gave 0 new
solves and was not shipped), measured on a **fresh held-out ARC set**: the 50
stored tasks are no longer held out for this solver". Per-object operators
were taken by Phase 493 (§16) and line drawing by Phase 494 (§17). No fresh
held-out ARC set is in the tree. The 50 stored tasks,
`source_material/done/arc_agi_17/data/training` (byte-identical to the
supplied `ARC_AGI/ARC_50`), were seen in Phase 178 and again in Phases 312,
480, 481, 488, 489, 490, 491, 492, 493 and 494. So every figure here is a
**development measurement on seen tasks**, not a held-out result, and no
held-out claim is made.

**What the round tests.** A local rule reads each output cell from a small
neighbourhood of that cell. The round builds one exact local-rule candidate,
measures it as a window on how far such a rule can go under the gate, and
follows a decision rule fixed now: it joins the shipped vocabulary only if it
answers at least one stored ARC task right, gives 0 wrong answers and loses
no answered query on the 1,800 synthetic queries; otherwise it stays out of
the shipped vocabulary and the round records the measurement.

**What is changed.** In `reasoning/colour_induction.py`,
`reasoning/colour_induction_study.py` and the records, and nothing else:

1. one exact fitted **local-rule candidate** is defined in
   `reasoning/colour_induction.py` as `CANDIDATE_FITTED`, a fitted family
   named `local_rule_3x3` with `shape_keep=True`:
   * It requires every demonstration input and output to have the same
     shape. Every non-background input cell must keep its colour (otherwise
     the family does not fit).
   * Each background cell's **key** is its 3x3 neighbourhood, read in row
     order as nine colours with cells outside the grid read as the
     background. The fitted table maps each key to the output colour the
     demonstrations gave it; two cells with the same key and different
     output colours mean the family does not fit.
   * On a query, a background cell whose key the table holds takes the
     mapped colour; a background cell whose key it lacks is **unread** and
     the whole output is `None` with that neighbourhood named. Non-background
     cells stay as they are. It is tested by leave-one-out like the other
     fitted families of `FITTED`.
2. `read_task(pairs, query, invariant=True, fitted=None)` and
   `colour_induction_study.synthetic(fitted=None)` accept an optional
   sequence of fitted families; when it is `None` they use `FITTED` exactly
   as before, so the shipped reading is unchanged by construction.
3. `colour_induction_study.local_rule_candidate()` measures the candidate
   with `synthetic(fitted=FITTED + (CANDIDATE_FITTED,))` and on the 50
   stored tasks, and `compute()` records it in the stored report under
   `local_rule_candidate`. `CANDIDATE_FITTED` is **not** added to `FITTED`:
   `FITTED` holds 9 families and `operators()` holds 35 operators before and
   after.
4. no task family, no set count, no shipped operator and no other fitted
   family is changed: `IN_VOCAB` stays 15 families (1,350 queries),
   `OUT_VOCAB` stays 5 families (450 queries).

**The marks, fixed now.**

| mark | what is measured | met when |
|---|---|---|
| **H1** | the candidate family, the fitted argument and the controls in `reasoning/colour_induction.py` | `CANDIDATE_FITTED.name == "local_rule_3x3"` with `shape_keep=True` and `CANDIDATE_FITTED` is not in `FITTED`; `FITTED` holds 9 families, `operators()` holds 35 and `chain_steps()` holds 11; `read_task(..., fitted=...)` and `synthetic(fitted=...)` take the optional fitted list and default to the shipped reading; a positive control on a 5x5 shadow rule (a background cell becomes 2 when colour 1 is directly above it; three identical demonstrations and a shifted query) is answered right by the candidate alone and tested by leave-one-out; a single demonstration is refused `untested` (the span rule); a query with an unseen 3x3 neighbourhood is refused `unread`; a grid whose non-background cell changes colour is not fitted (`unsolved`); the focused tests hold (`test_colour_induction.py` 24 tests) |
| **H2** | the candidate on the 50 stored ARC tasks (seen, development only) | the candidate fits **1** stored task, `396d80d7`, with 52 keys; on its test query it leaves 16 neighbourhoods unread and its leave-one-out test fails on both held-out pairs; on the 50 stored tasks with the candidate as a survivor it answers **0 right, 0 wrong**, so the stored tally stays **10 right, 0 wrong, 40 refused**; the shipped tally is unchanged and no task is lost or made wrong |
| **H3** | the candidate on the 1,800 synthetic queries | with the candidate added to the fitted list: in vocabulary 1,350 queries **1,152 right, 0 wrong, 198 refused**; at two demonstrations 323 of 450, at three 405 of 450 (90.00 %), at four 424 of 450; outside the vocabulary 450 queries 0 right, 0 wrong, 450 refused; statuses answered 1,152, unread 53, ambiguous 126, untested 106, unsolved 363, undefined 0; span rule prevents 91 wrong answers at a cost of 15; first take gives 2 wrong; eager gives 19 wrong inside and 92 wrong outside; invariant reading skips 642,421 hypotheses with 0 verdicts changed; chain tier runs on 543 queries, tries 324,038 extensions, 0 bounded, 64 states at most and 180 survivors; 0 wrong answers appear inside or outside the vocabulary |
| **H4** | the declared decision and the shipped no-regression | under the decision rule the candidate is **not added** to `FITTED` (it answers no stored task right and would cost 31 answered in-vocabulary queries); `FITTED` stays 9 families and `operators()` 35; the shipped figures stay exactly as Phase 494: in vocabulary 1,183 right, 0 wrong, 167 refused; at three demonstrations 414 of 450 (92.00 %); statuses answered 1,183, unread 24, ambiguous 124, untested 105, unsolved 364, undefined 0; outside 450 queries 0 right, 0 wrong, 450 refused; binary 200 of 200 through the router and 200 through `tool induce`; span rule 90 prevented and 15 cost; first take 2 wrong; eager 19 wrong inside and 91 outside; invariant skipped 641,709 with 0 verdicts changed; chain tier 544 queries, 324,038 tried, 0 bounded, 64 states at most, 180 survivors; live ask loop 137 right, 0 wrong, 151 asks; live Phase 487 conversation 1,320 right, 0 wrong, 30 refused; report 11 of 12 marks with only L missed |
| **H5** | the stored report, records, pins and docs | `reasoning/_data/colour_induction_study.json` is retaken by its own writer (`python3 -m glm_universal.tools colour-induction --write`) and fresh, with a `local_rule_candidate` block carrying the candidate's stored-task and synthetic figures; §18 records its figures and marks; §3 and §10–§17 stay as written; the ARC G6 tally stays 10 right, 0 wrong, 40 refused and `colour_conversation.py`'s `EXPECTED_PHASE_481` and the test pins need no restatement; `test_colour_induction.py` gains one test (24 tests); vocabulary counts, tests and docs carry dated notes |
| **E1** | exactness and the holds | exact integers, tuples and strings only; 0 float sites and 0 certain float divisions in changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1-G3 unchanged; no held check run; no Lean claim |

**Expected, because the probes showed it.** The probes ran in memory before
this declaration and are disclosed here: the candidate fits one stored task,
`396d80d7` (52 keys, 16 unread neighbourhoods on its test query, leave-one-out
failing on both held-out pairs), answers no stored task right, and as a
shipped family would cost 31 answered in-vocabulary queries (1,183 to 1,152)
and move coverage at three demonstrations from 414 to 405 of 450 (90.00 %);
so the expected outcome is that it is measured and **not shipped**, and the
shipped tallies stay as Phase 494. The candidate's own expected synthetic
figures are: in vocabulary 1,152 right, 0 wrong, 198 refused; two, three and
four demonstrations 323, 405 and 424 of 450; outside 0 right, 0 wrong, 450
refused; statuses answered 1,152, unread 53, ambiguous 126, untested 106,
unsolved 363; span 91 prevented and 15 cost; first take 2 wrong; eager 19
wrong inside and 92 outside; invariant skipped 642,421 with 0 verdicts
changed; chain 543 queries, 324,038 tried, 0 bounded, 64 states at most, 180
survivors. A probe also tried a parameter-free local majority operator (each
cell takes the most frequent colour among itself and its four neighbours); it
fits no stored task and changes no shipped synthetic answer, so it is
disclosed here but not monitored in the measurement.

**What this does not do.** It makes no held-out claim; it adds no family to
the shipped vocabulary; it adds no new task family, no new operator and no
change to the generator or set counts; it does not try structured local-rule
classes beyond the declared candidate; it does not retake the stored Phase
486 `colour_route` or Phase 487 `colour_conversation_full` reports; it does
not change `is_colour_task`, the ask choice, the conversation, the binary
pipeline kit or `source_material/`.

### 18.1 Measured (23 December 2026, after the code edit and the retake)

| mark | measured | outcome |
|---|---|---|
| **H1** | focused tests hold: `CANDIDATE_FITTED.name == "local_rule_3x3"` with `shape_keep=True` and `CANDIDATE_FITTED` is not in `FITTED`; `FITTED` holds 9 families, `operators()` holds 35 and `chain_steps()` holds 11; `read_task(..., fitted=...)` and `synthetic(fitted=...)` take the optional fitted list and default to the shipped reading; the 5x5 shadow control with three identical demonstrations and a shifted query is answered right by the candidate alone with `tested == ["local_rule_3x3"]`; one demonstration is refused `untested`; a query with two adjacent 1s (unseen 3x3 neighbourhoods) is refused `unread`; a grid whose non-background cell changes colour gives no fit (`unsolved`); `test_colour_induction.py` holds 24 tests | met |
| **H2** | the 50 stored ARC tasks (seen, development measurement only): the candidate fits 1 task, `396d80d7`, with 52 keys; its test query leaves 16 neighbourhoods unread and its leave-one-out test fails on both held-out pairs (`tested` false, `test` refused); with the candidate as a survivor the tally stays **10 right, 0 wrong, 40 refused** with the same ten right names; no task is lost or made wrong | met |
| **H3** | with the candidate added to the fitted list on the 1,800 synthetic queries: in vocabulary 1,350 queries **1,152 right, 0 wrong, 198 refused**; by demonstrations 2: 323 of 450, 3: 405 of 450 (90.00 %), 4: 424 of 450; outside 450 queries 0 right, 0 wrong, 450 refused; statuses answered 1,152, unread 53, ambiguous 126, untested 106, unsolved 363, undefined 0; span rule prevents 91 and costs 15; first take gives 2 wrong; eager gives 19 wrong inside and 92 wrong outside; invariant reading skips 642,421 with 0 verdicts changed; chain tier 543 queries, 324,038 tried, 0 bounded, 64 states at most, 180 survivors; 0 wrong answers inside or outside | met |
| **H4** | under the declared decision rule the candidate is **not added** to `FITTED` (0 stored tasks answered right, 31 answered in-vocabulary queries lost); `FITTED` stays 9 and `operators()` 35; shipped figures stay exactly as Phase 494: in 1,183 right, 0 wrong, 167 refused at 3 demonstrations 414 of 450 (92.00 %), statuses answered 1,183, unread 24, ambiguous 124, untested 105, unsolved 364, undefined 0; outside 0 right, 0 wrong, 450 refused; binary 200 of 200 both; span 90 prevented and 15 cost; first take 2 wrong; eager 19 wrong inside and 91 outside; invariant skipped 641,709 with 0 verdicts changed; chain 544 queries, 324,038 tried, 0 bounded, 64 states at most, 180 survivors; live ask loop 137 right, 0 wrong, 151 asks; live Phase 487 conversation 1,320 right, 0 wrong, 30 refused; report 11 of 12 marks with only L missed | met |
| **H5** | the stored report is retaken by its own writer and fresh (`source_digest 080b22ac91267c8348b35d1173113a9eb8291ef14a2d2c8861b415aef6fc785d`), with a `local_rule_candidate` block carrying the candidate's stored-task and synthetic figures; §3 and §10–§17 stay as written; the ARC G6 tally stays 10 right, 0 wrong, 40 refused and `colour_conversation.py`'s `EXPECTED_PHASE_481` and the test pins need no restatement; `test_colour_induction.py` gains one test (24 tests); vocabulary counts, tests and docs carry dated notes | met |
| **E1** | 0 float sites and 0 certain float divisions in the changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim | met |

**6 of 6 marks met: H1–H5 and E1.** The Phase 495 round measures a local-rule
hypothesis and does not ship it. One fitted 3x3 local background rule
(`local_rule_3x3`, held as `CANDIDATE_FITTED`) reads each background cell's
output colour from its 3x3 neighbourhood key; non-background cells keep
their colour, and a key no demonstration showed is unread. On the seen 50
stored ARC tasks (no held-out claim) it fits only `396d80d7` (52 keys), where
the test query leaves 16 neighbourhoods unread and leave-one-out fails on
both held-out pairs; the gate refuses it, so it answers **0 right and 0
wrong** and the stored tally stays **10 right, 0 wrong, 40 refused**. On the
1,800 synthetic queries with the candidate added it would lose 31 answered
in-vocabulary queries (**1,152 right, 0 wrong, 198 refused**; at three
demonstrations 405 of 450, 90.00 %) and change no wrong count inside or
outside. Under the decision fixed before the code edit it is therefore
**measured and not shipped**: `FITTED` stays 9 families, `operators()` stays
35 and the shipped tallies stay exactly as Phase 494.

**What the measurement is a window on.** A universal local lookup is pulled
in two directions by the gate's own soundness rules. It is **too specific to
read**: each demonstration covers only the neighbourhoods it contains, and a
query usually contains some neighbourhood no demonstration showed (16 on
`396d80d7`; 24 more queries turned unread in vocabulary), so the unread rule
refuses instead of guessing. And it is **too general to be tested**: with two
to four demonstrations the leave-one-out test fails, because leaving one pair
out loses keys the held-out pair needs, so the span rule never counts a local
lookup as tested. The fit is easy; sound evidence from few examples is the
hard part. So the wall here is not the size of the pattern table but the
demonstrations: a machine that wants to use local rules needs more examples,
or a local rule class with only a few parameters (as symmetry, gravity and
count already are), or a question that asks for a grid showing the missing
neighbourhoods — the ask machinery of Phases 482–484 already chooses an input
that reads missing fitted parameters, so an ask aimed at unread
neighbourhoods is the natural next step. The disclosed probe of a
parameter-free local majority operator (self plus four neighbours) agrees:
it fits no stored task and changes no shipped synthetic answer.

**Checks and records.** Focused tests pass **99**: 67 across six colour, ARC
and wiring files (`test_colour_induction.py` 24, `test_arc_agi.py` 6,
`test_colour_conversation.py` 11, `test_colour_conversation_full.py` 8,
`test_colour_route.py` 10, `test_wiring_round.py` 8) and 32 across the three
ask files. Changed modules have 0 float sites and 0 certain float divisions;
`source_material/` is unchanged; no label, calibration gate G1–G3, iron catch
test or hold changed; no held check ran and no Lean claim is made. The stored
report is fresh with digest
`080b22ac91267c8348b35d1173113a9eb8291ef14a2d2c8861b415aef6fc785d`;
`ARC_AGI_STUDY.md` G6 and `reasoning/arc_relation_graph.py` G6 stay 10 right,
0 wrong, 40 refused; the `EXPECTED_PHASE_481` and test pins are unchanged;
the stored Phase 486 `colour_route` and Phase 487 `colour_conversation_full`
reports are not retaken and stay as the records of their rounds.

## 19. Rule induction: asking for a grid that shows the unread local neighbourhoods (Phase 496)

*Added 23 December 2026 (Phase 496). Written before any code edit and before
any wider solver run.*

**The row and the hold-out.** `WORK.yaml` row `rule-induction` (`STATUS.md`
§2.1 item 9). This round takes the next step named at the end of §18.1: a
question that asks for a grid showing the unread 3x3 local neighbourhoods of
the Phase 495 candidate family `local_rule_3x3`. No fresh held-out ARC set is
in the tree. The 50 stored tasks,
`source_material/done/arc_agi_17/data/training` (byte-identical to the
supplied `ARC_AGI/ARC_50`), were seen in Phase 178 and again in Phases 312
and 480–495. So every figure here is a **development measurement on seen
tasks**, not a held-out result, and no held-out claim is made.

**What the round tests.** A local lookup refuses a query as `unread` when
some background cell's 3x3 neighbourhood key is not in the fitted table. The
natural question is a grid that shows that neighbourhood. The round builds
that ask for the candidate family, measures what it does with the true rule
as oracle, and keeps the candidate **out of the shipped vocabulary**:
`FITTED` stays 9 families, `operators()` 35, `chain_steps()` 11, and the
shipped solver, its report tallies and the shipped ask machinery stay
exactly as Phase 495.

**What is changed.** In `reasoning/colour_induction.py`,
`reasoning/colour_induction_study.py` and the records, and nothing else:

1. `reasoning/colour_induction.py` gains the local-neighbourhood ask for the
   candidate family (all exact integers, tuples and strings):
   * `local_rule_pool(pairs, query, bg=None)` builds the declared probe grid
     for each unread neighbourhood key of the candidate on the query, in
     sorted key order: the 3x3 grid whose three rows are the key's three
     rows. Its centre cell is background (every key of a background cell has
     the background at its centre), so the centre cell's 3x3 neighbourhood,
     with cells outside the 3x3 grid read as the background, is exactly that
     key. The query, a demonstration input and a repeat grid are skipped. The
     pool is empty when the candidate does not fit the demonstrations.
   * `local_rule_ask_choice(pairs, query, bg=None, asked=())` is the first
     grid of that pool that is not in `asked` (the probes already asked), or
     `None`.
   * `local_rule_ask_loop(pairs, query, oracle, max_asks=3)` reads with the
     combined fitted list `FITTED + (CANDIDATE_FITTED,)`; while the verdict
     is `unread` and a `local_rule_3x3` survivor has unread labels on the
     query, it asks the oracle for the chosen probe's output, adds a grid
     reply as a new demonstration and reads afresh, up to `max_asks` times.
     A no-output reply keeps only the survivors that also give no output on
     the probe, as `ask_loop` does. When no probe is left or no candidate
     survivor is unread, the loop stops with `no_input` set on a missing
     probe.
   * `_outcome_info(reading, pairs, bg, fitted=None)` and
     `_outcome_fn(reading, pairs, bg, fitted=None)` accept an optional
     fitted family list, default the shipped `FITTED`, so a survivor of the
     candidate family can be asked about a grid.
2. `colour_induction_study.local_rule_ask()` measures the ask and `compute()`
   records it in the stored report under `local_rule_ask`:
   * on the 1,800 synthetic queries (`IN_VOCAB` 1,350 and `OUT_VOCAB` 450,
     30 queries each at 2,3 and 4 demonstrations): every query where the
     combined reading has a `local_rule_3x3` survivor with unread labels on
     the query goes to `local_rule_ask_loop` with the task's own true rule as
     oracle at `max_asks=3`; the block records `queries`, `unread` (how many
     queries those are), `right`, `wrong`, `refused`, `asks`, `no_input` and
     the same tallies by demonstration count;
   * on the stored task `396d80d7` the block records the number of unread
     neighbourhoods on its test query, the size of the declared probe pool,
     the first probe grid and its key, and a check that the first probe's
     centre cell has that key as its neighbourhood. Stored tasks carry no
     true rule, so the ask is not run there and no stored answer changes.
3. no task family, no set count, no label, no shipped operator and no other
   fitted family is changed; `IN_VOCAB` stays 15 families (1,350 queries) and
   `OUT_VOCAB` stays 5 families (450 queries).

**Probes (disclosed).** Before this study was written I probed the planned
functions: on the 1,800 synthetic queries 32 queries had a candidate survivor
with unread local labels on the query; the ask loop with the true rule as
oracle at 3 asks gave 25 right, 0 wrong, 7 still refused, in 54 asks. On
`396d80d7` the candidate leaves 16 neighbourhoods unread on its test query,
the pool holds 16 distinct probe grids, and the first probe is rows
`(1,7,7)`, `(7,7,7)`, `(7,7,7)` (key `(1,7,7,7,7,7,7,7,7)`, background 7).
On the 5x5 shadow control with three one-1 demonstrations and a two-1 query
the candidate is unread with 4 missing keys; the ask loop answers it right in
2 asks at `max_asks=3`, stays unread at `max_asks=0`, and a single-1 query is
answered right with 0 asks.

**The marks, fixed now.**

| mark | what is measured | met when |
|---|---|---|
| **H1** | the probe pool, the choice and the optional fitted argument in `reasoning/colour_induction.py` | `local_rule_pool(pairs, query, bg=None)` gives, in sorted key order, one 3x3 probe grid per unread 3x3 neighbourhood key of the candidate on the query, skipping the query, demonstration inputs and repeats; the centre cell of each probe has that key as its 3x3 neighbourhood; the pool is empty when the candidate does not fit; `local_rule_ask_choice(..., asked=())` gives the first pool grid not in `asked`, else `None`; `_outcome_info` and `_outcome_fn` take an optional fitted list and default to the shipped `FITTED`; `local_rule_pool`, `local_rule_ask_choice` and `local_rule_ask_loop` are in `__all__` |
| **H2** | the ask loop on the shadow-rule controls in `reasoning/colour_induction.py` | on a 5x5 shadow rule (a background cell becomes 2 when colour 1 is directly above it) with three one-1 demonstrations, a two-1 query is refused `unread` with 4 unread keys before the ask and answered **right with 0 wrong in 2 asks** at `max_asks=3`; at `max_asks=0` it stays `unread` with 0 asks; a single-1 query is answered right with 0 asks; a no-output oracle reply on the probe drops the `local_rule_3x3` survivor and adds no demonstration; the loop asks only while the verdict is `unread` and a `local_rule_3x3` survivor has unread labels, up to `max_asks` times; `ask_choice`, `ask_loop` and `ask_text` on their fixed tasks and the shipped `read_task` are unchanged |
| **H3** | the stored task `396d80d7` (seen, development only) | the candidate leaves **16** neighbourhoods unread on its test query; the declared probe pool holds **16** distinct 3x3 grids; the first probe is rows `(1,7,7)`, `(7,7,7)`, `(7,7,7)` and its centre cell has the first missing key `(1,7,7,7,7,7,7,7,7)` as its 3x3 neighbourhood with background 7; no true oracle exists for stored tasks, so the ask is not run there and the stored ARC tally stays **10 right, 0 wrong, 40 refused**; `CANDIDATE_FITTED` stays out of `FITTED` (`FITTED` 9 families, `operators()` 35, `chain_steps()` 11) |
| **H4** | the ask on the 1,800 synthetic queries and the shipped no-regression | on the 1,800 queries, **32** queries have a `local_rule_3x3` survivor with unread neighbourhood labels on the query; the ask loop with the task's true rule as oracle at `max_asks=3` gives **25 right, 0 wrong, 7 still refused, 54 asks**, with no wrong answer; the tallies by demonstration count are recorded; the shipped figures stay exactly as Phase 495: stored ARC 10 right, 0 wrong, 40 refused; in vocabulary 1,183 right, 0 wrong, 167 refused of 1,350 (three demonstrations 414 of 450, 92.00 %); statuses answered 1,183, unread 24, ambiguous 124, untested 105, unsolved 364, undefined 0; outside 450 queries 0 right, 0 wrong, 450 refused; binary 200 of 200 both; span 90 prevented and 15 cost; first take 2 wrong; eager 19 wrong inside and 91 outside; invariant skipped 641,709 with 0 verdicts changed; chain 544 queries, 324,038 tried, 0 bounded, 64 states at most, 180 survivors; live ask loop 137 right, 0 wrong, 151 asks; live Phase 487 conversation 1,320 right, 0 wrong, 30 refused; report 11 of 12 marks with only L missed |
| **H5** | the stored report, test, records and docs | `reasoning/_data/colour_induction_study.json` is retaken by its own writer (`python3 -m glm_universal.tools colour-induction --write`) and fresh, with a `local_rule_ask` block carrying the synthetic and stored-task figures above; §3 and §10–§18 stay as written; the ARC G6 tally stays 10 right, 0 wrong, 40 refused and `colour_conversation.py`'s `EXPECTED_PHASE_481` and the test pins need no restatement; `test_colour_induction.py` gains one test (25 tests); vocabulary counts, tests and docs carry dated notes |
| **E1** | the hold-still checks | 0 float sites and 0 certain float divisions in the changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim |

**Measured 23 December 2026. 5 of 6 marks met as written: H1, H3, H4, H5 and E1; H2 met in part.**

The Phase 496 round adds the ask for a grid that shows the unread local
neighbourhoods of the Phase 495 candidate family `local_rule_3x3`, and the
candidate stays **not shipped**: `FITTED` stays 9 families, `operators()` 35,
`chain_steps()` 11, and the shipped solver, its report tallies and the
shipped ask machinery stay exactly as Phase 495. `local_rule_pool` builds one
3x3 probe grid per unread neighbourhood key the candidate lacks on the
query, in sorted key order (the grid's three rows are the key's three rows,
so its centre cell has that key as its neighbourhood);
`local_rule_ask_choice` takes the first probe not yet asked;
`local_rule_ask_loop` reads with `FITTED + (CANDIDATE_FITTED,)` and, while
the verdict is `unread` because a `local_rule_3x3` survivor leaves
neighbourhoods unread, asks the oracle, adds a grid reply as a demonstration
and reads afresh, up to 3 asks.

- **H1 met.** The pool, the choice and the optional fitted argument are in
  `reasoning/colour_induction.py`, exported in `__all__`. On the shadow
  control the two-1 query has 4 declared probes in sorted key order:
  `000/000/011`, `000/000/110`, `011/000/000`, `110/000/000`; each probe's
  centre cell has its missing key as its 3x3 neighbourhood; an asked pool
  gives no choice; the pool is empty when the candidate does not fit.
- **H2 met in part; one clause is missed.** The shadow-rule two-1 query is
  `unread` with 4 unread keys before the ask and the loop answers it right
  with 0 wrong in 2 asks at `max_asks=3` (the first reply leaves the query
  `unread` with 2 reads and the second decides it); at `max_asks=0` it stays
  `unread` with 0 asks; the single-1 query is answered right with 0 asks;
  the loop asks only while the verdict is `unread` and a candidate survivor
  has unread labels, up to `max_asks` times; `ask_choice`, `ask_loop`,
  `ask_text` on their fixed tasks and the shipped `read_task` are unchanged
  (the three ask files pass 32 tests). **Missed clause:** the pre-registered
  mark said that a no-output oracle reply on the probe drops the
  `local_rule_3x3` survivor. Measured, it does not: the candidate itself
  gives no output on the probe (its key is unread there), so under the
  general no-output rule the shape keeps it, no demonstration is added, and
  the loop asks the next probe (3 asks, still `unread`, still one survivor,
  demonstrations unchanged at 3). The clause was a mis-statement in the
  pre-registration; the code follows the general rule, and H2 is counted as
  not met as written.
- **H3 met.** On the seen stored task `396d80d7` (background 7, 52 keys) the
  candidate leaves **16** neighbourhoods unread on its test query and the
  declared pool holds **16** distinct probe grids; the first probe is
  `177/777/777` and its centre cell has the first missing key
  `177777777` as its 3x3 neighbourhood. Stored tasks carry no true rule, so
  the ask is not run there (`asked: false`); the stored ARC tally stays
  **10 right, 0 wrong, 40 refused**, and the candidate stays out of `FITTED`.
- **H4 met.** On the 1,800 synthetic queries **32** queries have a
  `local_rule_3x3` survivor with unread neighbourhood labels on the query;
  with the task's own true rule as oracle at `max_asks=3` the ask loop gives
  **25 right, 0 wrong and 7 still refused, in 54 asks**, with no wrong
  answer. By demonstrations: at two, 20 unread, 15 right, 0 wrong, 5
  refused, 37 asks; at three, 7 unread, 6 right, 0 wrong, 1 refused, 9 asks;
  at four, 5 unread, 4 right, 0 wrong, 1 refused, 8 asks; `no_input` 0. The
  shipped tallies are exactly as Phase 495: stored ARC 10 right, 0 wrong,
  40 refused; in vocabulary 1,183 right, 0 wrong, 167 refused of 1,350 (414
  of 450 at three demonstrations); outside 0 right, 0 wrong, 450 refused of
  450; binary 200 of 200 both; invariant skipped 641,709 with 0 verdicts
  changed; chain 544 queries, 324,038 tried, 0 bounded, 64 states at most,
  180 survivors; report 11 of 12 marks with only L missed.
- **H5 met.** The stored report is retaken by its own writer and fresh
  (`source_digest 26007e360bf3040adda1bda614b87629abf1669055f3f71f169501ead4459a49`),
  with a `local_rule_ask` block carrying the figures above; §3 and §10–§18
  stay as written; the ARC G6 tally stays 10 right, 0 wrong, 40 refused and
  the `EXPECTED_PHASE_481` and test pins need no restatement;
  `test_colour_induction.py` gains one test (25 tests) and focused tests
  pass **100** (68 across six colour, ARC and wiring files and 32 across the
  three ask files); vocabulary counts, tests and docs carry dated notes.
- **E1 met.** 0 float sites and 0 certain float divisions in the three
  changed modules; `source_material/` unchanged; no label, calibration gate
  G1–G3, iron catch test or hold changed; no held check run and no Lean
  claim.

**What the measurement is a window on.** Asking works when the refusal names
what is missing. The unread rule says which neighbourhoods the table lacks,
and one probe grid that shows such a neighbourhood gives the oracle's reply
for every cell of a small grid, so one reply can read several missing
neighbourhoods at once (on the shadow control two replies read all 4). On
the synthetic set the ask turns 25 of 32 candidate-unread queries into right
answers with 0 wrong, at 54 asks; the remaining 7 stay refused after 3 asks
because more probes are needed or the query is still unread elsewhere. The
ask is bounded and sound, but it does not make the candidate pay its way on
the stored tasks (no true rule there to answer a probe), so the candidate
stays out of the shipped vocabulary. The wider lesson for the machine: a
gate that can name the evidence it lacks can ask for exactly that evidence
and stay sound; what it costs is measured in asks, and what it still needs
is a way to obtain true replies in real use.

**Checks and records.** Focused tests pass **100**: 68 across six colour, ARC
and wiring files (`test_colour_induction.py` 25, `test_arc_agi.py` 6,
`test_colour_conversation.py` 11, `test_colour_conversation_full.py` 8,
`test_colour_route.py` 10, `test_wiring_round.py` 8) and 32 across the three
ask files. Changed modules have 0 float sites and 0 certain float divisions;
`source_material/` is unchanged; no label, calibration gate G1–G3, iron catch
test or hold changed; no held check ran and no Lean claim is made. The stored
report is fresh with digest
`26007e360bf3040adda1bda614b87629abf1669055f3f71f169501ead4459a49`;
`ARC_AGI_STUDY.md` G6 and `reasoning/arc_relation_graph.py` G6 stay 10 right,
0 wrong, 40 refused; the stored Phase 486 `colour_route` and Phase 487
`colour_conversation_full` reports are not retaken and stay as the records
of their rounds.

## 20. Rule induction: what the 7 still-refused candidate-unread synthetic queries need (Phase 497)

*Added 23 December 2026 (Phase 497). Written before any code edit and before
any wider solver run.*

**The row and the hold-out.** `WORK.yaml` row `rule-induction` (`STATUS.md`
§2.1 item 9). This round takes the open question left by §19: of the 32
candidate-unread synthetic queries, 25 were answered right by the
local-neighbourhood ask at 3 asks, 0 wrong, and 7 were still refused. No
fresh held-out ARC set is in the tree. The 50 stored tasks were seen in
Phase 178 and again in Phases 312 and 480–496, so every figure here is a
**development measurement on seen tasks**, not a held-out result, and no
held-out claim is made.

**What the round tests.** The round works out by measurement what each of
the 7 refused queries needs, using the declared machinery already in the
repo and adding no new solver rule: the local-neighbourhood ask of Phase
496 continued past 3 asks, the shipped ask of Phases 482–484 once the
candidate is gone or the query is unread for another reason, and the
declared Phase 482–484 pools (`candidate_pool`, then the two-grid
`fallback_pool`) with the Phase 483 choice rule (`_pick_choice`) applied to
the combined survivors once the query is `ambiguous`. It ships nothing new:
`FITTED` stays 9 families, `operators()` 35, `chain_steps()` 11, the
candidate stays out of `FITTED`, and the shipped solver, its ask machinery
and its report tallies stay exactly as Phase 496.

**What is changed.** In `reasoning/colour_induction_study.py` and the
records, and nothing else:

1. `colour_induction_study.local_rule_ask_needs()` measures the 7 refused
   queries and `compute()` records it in the stored report under
   `local_rule_ask_needs`:
   * it finds the refused set the same way `local_rule_ask()` does: on the
     1,800 synthetic queries (`IN_VOCAB` 1,350 and `OUT_VOCAB` 450),
     every query where a `local_rule_3x3` survivor has unread labels on the
     query goes to `ci.local_rule_ask_loop(pairs, qx, rule, max_asks=3)`;
     the queries not answered at 3 asks are the refused set;
   * for each refused query it continues in a fixed order:
     1. local probes, `ci.local_rule_ask_loop(pairs, qx, rule,
        max_asks=12)`; if that answers, the need is `more_local` and the
        local asks are counted;
     2. if the verdict is `unread`, the shipped
        `ci.ask_loop(demos_so_far, qx, rule, max_asks=3)` on the
        demonstrations so far; the need is `shipped_after_local` and the
        shipped asks are counted;
     3. if the verdict is `ambiguous`, separating asks up to 8 times: read
        with `FITTED + (CANDIDATE_FITTED,)`, compute each survivor's reply
        on the query and each grid of `ci.candidate_pool(demos, qx, bg) +
        ci.fallback_pool(demos, qx, bg)` with `ci._outcome_info(...,
        fitted=FITTED + (CANDIDATE_FITTED,))`, take the Phase 483 choice
        `ci._pick_choice`, ask the oracle for that grid, add the reply as a
        demonstration and read afresh; the need is `separating_after_local`
        and the separating asks are counted;
   * each query record holds `family`, `demos`, `query`, `seed`,
     `status_at_3`, `need`, `local_asks`, `shipped_asks`,
     `separating_asks`, `status`, `grade` (`right`, `wrong` or `refused`)
     and `survivors` (the final survivor names); the block holds the totals
     `queries`, `right`, `wrong`, `refused`, `asks`, `local_asks`,
     `shipped_asks`, `separating_asks`, the counts `more_local`,
     `shipped_after_local` and `separating_after_local`, `max_local_asks`
     (12), `max_shipped_asks` (3), `max_separating_asks` (8), `family` and
     `shipped: false`;
2. no new solver rule, no new ask pool, no task family, no set count, no
   label, no shipped operator and no other fitted family is changed;
   `IN_VOCAB` stays 15 families (1,350 queries) and `OUT_VOCAB` stays 5
   families (450 queries).

**Probes (disclosed).** Before this study was written I probed the planned
measurement with the declared machinery: the refused set is exactly 7
queries; 3 are answered right by more local probes alone (6, 4 and 4 asks);
1 needs 1 local ask to refute the candidate and then the shipped ask answers
it right in 1 more ask; 3 need 4, 4 and 2 local asks to read the query keys
and then 5 separating asks from the declared pools each, answered right in
all three cases; all 7 are answered right, 0 wrong, in 41 asks (25 local,
1 shipped, 15 separating).

**The marks, fixed now.**

| mark | what is measured | met when |
|---|---|---|
| **H1** | the instrument `local_rule_ask_needs()` and `compute()` in `reasoning/colour_induction_study.py` | the function is exported in `__all__`, finds the refused set on the 1,800 synthetic queries exactly as `local_rule_ask()` does (candidate survivor with unread labels on the query and `local_rule_ask_loop` at 3 asks not answered), continues each query in the fixed order (local probes up to `max_asks=12`; if `unread`, shipped `ask_loop` at 3 asks; if `ambiguous`, separating asks from `candidate_pool` then `fallback_pool` with `_pick_choice` and `_outcome_info(..., fitted=...)` up to 8 asks), records the per-query and total fields declared above, and the report holds the block under `local_rule_ask_needs`; `FITTED` stays 9 families, `operators()` 35, `chain_steps()` 11, and no solver, pool, family or shipped ask code changes |
| **H2** | the refused set | the refused set is **7** queries: `complete_h` 2 demos query 3 (seed 2003), `complete_h` 4 demos query 2 (seed 4002), `recolour_by_size` 2 demos query 14 (seed 2014), `enclosed_fill` 2 demos query 4 (seed 2004), `enclosed_fill` 2 demos query 17 (seed 2017), `enclosed_fill` 2 demos query 21 (seed 2021), `enclosed_fill` 3 demos query 27 (seed 3027) |
| **H3** | more local probes alone | 3 of the 7 are answered right by local probes alone: `complete_h` 2/3 in 6 asks, `complete_h` 4/2 in 4 asks, `enclosed_fill` 2/17 in 4 asks; `need` is `more_local`, `shipped_asks` 0, `separating_asks` 0 and `grade` `right` for each |
| **H4** | the swapped machinery and the totals | `recolour_by_size` 2/14 needs 1 local ask (the candidate is refuted) and then the shipped ask answers it right in 1 more ask (`shipped_after_local`, 2 asks in all); `enclosed_fill` 2/4 and 2/21 need 4 local asks and then 5 separating asks (`separating_after_local`, 9 asks in all); `enclosed_fill` 3/27 needs 2 local asks and then 5 separating asks (7 asks in all); all **7 of 7** are answered **right, 0 wrong, 0 refused, in 41 asks** (25 local, 1 shipped, 15 separating); the counts are `more_local` 3, `shipped_after_local` 1, `separating_after_local` 3 |
| **H5** | the stored report, test, records and docs | `reasoning/_data/colour_induction_study.json` is retaken by its own writer (`python3 -m glm_universal.tools colour-induction --write`) and fresh, with a `local_rule_ask_needs` block carrying the figures above; §3 and §10–§19 stay as written; the ARC G6 tally stays 10 right, 0 wrong, 40 refused; the shipped figures stay exactly as Phase 496: in vocabulary 1,183 right, 0 wrong, 167 refused of 1,350 (three demonstrations 414 of 450, 92.00 %); statuses answered 1,183, unread 24, ambiguous 124, untested 105, unsolved 364, undefined 0; outside 450 queries 0 right, 0 wrong, 450 refused; binary 200 of 200 both; span 90 prevented and 15 cost; first take 2 wrong; eager 19 wrong inside and 91 outside; invariant skipped 641,709 with 0 verdicts changed; chain 544 queries, 324,038 tried, 0 bounded, 64 states at most, 180 survivors; live ask loop 137 right, 0 wrong, 151 asks; live Phase 487 conversation 1,320 right, 0 wrong, 30 refused; report 11 of 12 marks with only L missed; the `local_rule_ask` block of §19 is unchanged; `test_colour_induction.py` gains one test (26 tests); vocabulary counts, tests and docs carry dated notes |
| **E1** | the hold-still checks | 0 float sites and 0 certain float divisions in the changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim |

**Measured 23 December 2026. 6 of 6 marks met: H1–H5 and E1.**

The Phase 497 round works out by measurement what the 7 still-refused
candidate-unread synthetic queries of Phase 496 need, and ships nothing new:
`FITTED` stays 9 families, `operators()` 35, `chain_steps()` 11, the
candidate stays out of `FITTED`, and the shipped solver, its ask machinery
and its report tallies stay exactly as Phase 496.
`colour_induction_study.local_rule_ask_needs()` finds the refused set as
`local_rule_ask()` does and continues each query in a fixed order: local
probes up to 12 asks; if still `unread`, the shipped `ask_loop` at 3 asks on
the demonstrations so far; if `ambiguous`, separating asks from the declared
Phase 482–484 pools with the Phase 483 choice over the combined survivors, up
to 8 asks. The block is stored under `local_rule_ask_needs`.

- **H1 met.** `local_rule_ask_needs` is exported in `__all__` and recorded in
  the report; it finds the refused set on the 1,800 synthetic queries by the
  same rule as `local_rule_ask()` and continues each in the fixed order; no
  solver, pool, family, operator or shipped ask code changes.
- **H2 met.** The refused set is exactly **7** queries: `complete_h` 2 demos
  query 3 (seed 2003), `complete_h` 4/2 (4002), `recolour_by_size` 2/14
  (2014), `enclosed_fill` 2/4 (2004), `enclosed_fill` 2/17 (2017),
  `enclosed_fill` 2/21 (2021) and `enclosed_fill` 3/27 (3027). At 3 asks
  six of them are `unread` and `enclosed_fill` 3/27 is already `ambiguous`.
- **H3 met.** 3 of the 7 are answered right by more local probes alone:
  `complete_h` 2/3 in 6 asks, `complete_h` 4/2 in 4 asks and `enclosed_fill`
  2/17 in 4 asks (`need` `more_local`, 0 shipped and 0 separating asks,
  `grade` `right`). At 6 and 4 asks the candidate is refuted and `complete_h`
  with `complete_h then complete_h` answer right; for `enclosed_fill` 2/17
  the candidate still fits at 4 asks but agrees with the fill family on the
  query output.
- **H4 met.** `recolour_by_size` 2/14 needs 1 local ask, which refutes the
  candidate (the one survivor left is `recolour_by_size`, unread on its own
  object keys), and the shipped ask then answers it right in 1 more ask
  (2 asks in all). `enclosed_fill` 2/4 and 2/21 need 4 local asks to read the
  query keys and then 5 separating asks each (9 asks in all); `enclosed_fill`
  3/27 needs 2 local asks and 5 separating asks (7 asks in all). In all
  **7 of 7** are answered **right, 0 wrong, 0 refused, in 41 asks** (25
  local, 1 shipped, 15 separating); the counts are `more_local` 3,
  `shipped_after_local` 1 and `separating_after_local` 3.
- **H5 met.** The stored report is retaken by its own writer and fresh
  (`source_digest 508187a0f02c7968f2a94de544ead6fd1af1d1983df826ed589a6ec91e5fa6f7`),
  with the `local_rule_ask_needs` block carrying the figures above; §3 and
  §10–§19 stay as written; the ARC G6 tally stays 10 right, 0 wrong, 40
  refused; the shipped figures stay exactly as Phase 496 (in vocabulary
  1,183 right, 0 wrong, 167 refused of 1,350; outside 0 right, 0 wrong, 450
  refused; report 11 of 12 marks, only L missed; the §19 `local_rule_ask`
  block unchanged: 32 unread, 25 right, 0 wrong, 7 refused, 54 asks);
  `test_colour_induction.py` gains one test (26 tests) and focused tests
  pass **101** (69 across six colour, ARC and wiring files and 32 across the
  three ask files); vocabulary counts, tests and docs carry dated notes.
- **E1 met.** 0 float sites and 0 certain float divisions in the two changed
  modules; `source_material/` unchanged; no label, calibration gate G1–G3,
  iron catch test or hold changed; no held check run and no Lean claim.

**What the measurement is a window on.** The 7 refused queries split into
three kinds of need, and each kind names a different limit of the gate. Three
are only **short of reads**: with 6 or 4 local probes the candidate is read or
refuted and the true symmetry family answers right. One is a **refuted
hypothesis**: a single local probe shows the candidate is not a function of
the 3x3 neighbourhood, and the remaining unread object-size parameter is read
by the shipped ask in one more ask. Three are **a wrong hypothesis that still
fits**: the local candidate fits every demonstration and agrees with nothing
on the query, yet it is not unread any more; grids where the candidate cannot
read its keys do not separate it, even though a naively counted reply
splits, and it takes 5 separating grids from the declared pool until one
reply contradicts the candidate by output and removes it, after which the
fill families answer right. So the machine can name not only missing data
but also a wrong rule that fits, and only an example whose true output
differs from that rule removes it. Across all 7 the soundness holds (0
wrong) and the cost is 41 asks, measured per query.

**Checks and records.** Focused tests pass **101**: 69 across six colour, ARC
and wiring files (`test_colour_induction.py` 26, `test_arc_agi.py` 6,
`test_colour_conversation.py` 11, `test_colour_conversation_full.py` 8,
`test_colour_route.py` 10, `test_wiring_round.py` 8) and 32 across the three
ask files. Changed modules have 0 float sites and 0 certain float divisions;
`source_material/` is unchanged; no label, calibration gate G1–G3, iron catch
test or hold changed; no held check ran and no Lean claim is made. The stored
report is fresh with digest
`508187a0f02c7968f2a94de544ead6fd1af1d1983df826ed589a6ec91e5fa6f7`;
`ARC_AGI_STUDY.md` G6 and `reasoning/arc_relation_graph.py` G6 stay 10 right,
0 wrong, 40 refused; the stored Phase 486 `colour_route` and Phase 487
`colour_conversation_full` reports are not retaken and stay as the records
of their rounds.

## 21. Rule induction: a structured local-rule class with few parameters, measured and not shipped (Phase 498)

*Added 23 December 2026 (Phase 498). Written before any code edit and before
any wider solver run.*

**The row and the hold-out.** `WORK.yaml` row `rule-induction` (`STATUS.md`
§2.1 item 9). This round takes the first open option named at the end of
§18.1 and repeated in §20: "a local rule class with only a few parameters (as
symmetry, gravity and count already are)". The Phase 495 lookup table
(`local_rule_3x3`) was too specific to read (unread labels) and too general
to be tested; the structured class here has few parameters, so it should read
a query without unread labels more often, at the risk of generalising to a
wrong rule that still fits. No fresh held-out ARC set is in the tree. The 50
stored tasks, `source_material/done/arc_agi_17/data/training` (byte-identical
to the supplied `ARC_AGI/ARC_50`), were seen in Phase 178 and again in Phases
312 and 480–497. So every figure here is a **development measurement on seen
tasks**, not a held-out result, and no held-out claim is made.

**What the round tests.** The round builds one exact candidate fitted family
`local_rule_small` (held as `CANDIDATE_SMALL`), a structured local-rule class
with at most three parameters per rule, measures it as a window on how far
such a rule can go under the gate, and follows a decision rule fixed now: it
joins the shipped vocabulary only if it answers at least one stored ARC task
right, gives 0 wrong answers and loses no answered query on the 1,800
synthetic queries; otherwise it stays out of the shipped vocabulary and the
round records the measurement.

**What is changed.** In `reasoning/colour_induction.py`,
`reasoning/colour_induction_study.py` and the records, and nothing else:

1. one exact fitted **structured local-rule candidate** is defined in
   `reasoning/colour_induction.py` as `CANDIDATE_SMALL`, a fitted family
   named `local_rule_small` with `shape_keep=True`:
   * It requires every demonstration input and output to have the same
     shape. Every non-background input cell must keep its colour (otherwise
     the family does not fit).
   * A **structured rule** is one of four shapes over the eight neighbour
     offsets `(-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0), (1,1)`
     and colours 1..9, with a cell outside the grid read as the background:
     * `copy`: a background cell takes the colour of its neighbour at the
       offset (1 parameter: the offset) — 8 rules;
     * `shadow`: a background cell becomes colour `c` when its neighbour at
       the offset is non-background, else stays background (2 parameters:
       offset, `c`) — 72 rules;
     * `trigger`: a background cell becomes colour `c` when its neighbour at
       the offset has colour `a`, else stays background (3 parameters:
       offset, `a`, `c`, with `a != c`) — 576 rules;
     * `count`: a background cell becomes colour `c` when at least `k` of
       its eight neighbours are non-background, else stays background
       (2 parameters: `k` in 1..8, `c`) — 72 rules.
     The class holds 728 rules in the fixed order `copy`, `shadow`,
     `trigger`, `count`. Non-background cells stay as they are.
   * The family fits when at least one rule is consistent with every
     demonstration: its fitted parameter is the tuple of all consistent rules
     in that fixed order, and `None` when none is consistent or a shape or
     non-background cell breaks. On a query each background cell is predicted
     by every consistent rule; when all rules agree the cell takes that
     colour, and when they disagree the cell is **unread** with the label
     `local rule at r,c` (row order) and the whole output is `None`. It is
     tested by leave-one-out like the other fitted families of `FITTED`.
2. `colour_induction_study.local_rule_small()` measures the candidate on the
   seen 50 stored ARC tasks and the 1,800 synthetic queries, and `compute()`
   records it in the stored report under `local_rule_small`:
   * `arc` holds the 50 stored tasks with the candidate added to the fitted
     list: the tasks it fits, the right, wrong and refused counts and the
     right and wrong task names;
   * `own` holds the class's own fits on the 1,800 synthetic queries: `fits`,
     its own query grade `right`, `wrong` or `unread` (consistent rules
     disagree), and a per-query list `{family, demos, query, seed, rules,
     grade}` in loop order;
   * `synthetic` holds `synthetic(fitted=FITTED + (CANDIDATE_SMALL,))`:
     totals inside and outside the vocabulary, by demonstrations, statuses,
     invariant reading, span rule, first take, eager, first-take wrong names
     and the chain tier;
   * the block holds `family`, `shipped: false`, the four rule shapes and
     the rule counts (8, 72, 576, 72; total 728);
   * `local_rule_small` is exported in `__all__` and `CANDIDATE_SMALL` in
     `reasoning/colour_induction.py`'s `__all__`.
3. `CANDIDATE_SMALL` is **not** added to `FITTED`: `FITTED` stays 9 families,
   `operators()` 35 operators and `chain_steps()` 11; no task family, no set
   count, no label and no other fitted family is changed; `IN_VOCAB` stays
   15 families (1,350 queries) and `OUT_VOCAB` stays 5 families (450 queries).

**Probes (disclosed).** Before this study was written I probed the planned
family with the declared machinery: the class fits **0** of the 50 stored
tasks, and with it added to the fitted list the stored tally stays **10
right, 0 wrong, 40 refused**. On the 1,800 synthetic queries the class fits
**20** queries; on those queries its own answer is **5 right, 11 wrong, 4
unread** (the wrong-but-fitting risk is real). With the class added to the
fitted list: in vocabulary **1,172 right, 0 wrong, 178 refused**; by
demonstrations 2: 334 of 450, 3: 409 of 450, 4: 429 of 450; outside 450
queries 0 right, 0 wrong, 450 refused; statuses answered 1,172, unread 26,
ambiguous 133, untested 105, unsolved 364, undefined 0; span rule prevents 90
and costs 15; first take gives 2 wrong; eager gives 19 wrong inside and 91
outside; invariant skipped 642,422 with 0 verdicts changed; chain 544
queries, 324,038 tried, 0 bounded, 64 states at most, 180 survivors. The 11
answered in-vocabulary queries the class costs are `complete_h` 2/14, 2/15
and 3/17 (to ambiguous), `enclosed_fill` 2/0, 3/9, 3/11, 3/20, 3/27 and 4/2
(to ambiguous), and `enclosed_fill` 2/4 and 2/21 (to unread). On a 5x5 shadow
control (a background cell becomes 2 when colour 1 is directly above it;
three identical demonstrations and a shifted query) the class fits two
consistent rules (`shadow` up at colour 2 and `trigger` up, colour 1 to 2),
answers the query right, is tested by leave-one-out, refuses one
demonstration `untested`, and refuses a query with colour 3 above `unread`
at cell `(1,1)`; a non-background colour change, a shape change and a
demonstration with no consistent rule give no fit. So the expected outcome is
that the class is measured and **not shipped**, and the shipped tallies stay
as Phase 497.

**The marks, fixed now.**

| mark | what is measured | met when |
|---|---|---|
| **H1** | the candidate family, the rule shapes and the controls in `reasoning/colour_induction.py` | `CANDIDATE_SMALL.name == "local_rule_small"` with `shape_keep=True` and `CANDIDATE_SMALL` is not in `FITTED`; `FITTED` holds 9 families, `operators()` 35 and `chain_steps()` 11; the class holds 728 rules (8 `copy`, 72 `shadow`, 576 `trigger`, 72 `count`) in the fixed order; `fit` returns the tuple of consistent rules or `None`; `apply` outputs a cell where all consistent rules agree and marks the cell unread (`local rule at r,c`, row order) where they disagree, with output `None`; a 5x5 shadow control (background cell becomes 2 when colour 1 is directly above; three identical demonstrations and a shifted query) is answered right by the class alone and tested by leave-one-out (`tested == ["local_rule_small"]`); one demonstration is refused `untested`; a query with colour 3 above is refused `unread` with one label `local rule at 1,1`; a non-background colour change, a shape change and a demonstration with no consistent rule give no fit; `CANDIDATE_SMALL` is in `__all__`; the focused tests hold (`test_colour_induction.py` 27 tests) |
| **H2** | the candidate on the 50 stored ARC tasks (seen, development only) | the class fits **0** stored tasks; with the candidate added to the fitted list the stored tally stays **10 right, 0 wrong, 40 refused** with the same right names; `CANDIDATE_SMALL` is not in `FITTED` |
| **H3** | the candidate on the 1,800 synthetic queries | the class fits **20** of the 1,800 queries and its own query grade is **5 right, 11 wrong, 4 unread**; with the candidate added to the fitted list: in vocabulary 1,350 queries **1,172 right, 0 wrong, 178 refused**; by demonstrations 2: 334 of 450, 3: 409 of 450, 4: 429 of 450; outside 450 queries 0 right, 0 wrong, 450 refused; statuses answered 1,172, unread 26, ambiguous 133, untested 105, unsolved 364, undefined 0; span rule prevents 90 and costs 15; first take gives 2 wrong; eager gives 19 wrong inside and 91 outside; invariant reading skips 642,422 with 0 verdicts changed; chain tier 544 queries, 324,038 tried, 0 bounded, 64 states at most, 180 survivors; 0 wrong answers appear inside or outside the vocabulary |
| **H4** | the declared decision and the shipped no-regression | under the decision rule the candidate is **not added** to `FITTED` (it answers 0 stored tasks right and would cost 11 answered in-vocabulary queries: 1,183 to 1,172); the shipped figures stay exactly as Phase 497: stored ARC 10 right, 0 wrong, 40 refused; in vocabulary 1,183 right, 0 wrong, 167 refused of 1,350; at three demonstrations 414 of 450 (92.00 %); statuses answered 1,183, unread 24, ambiguous 124, untested 105, unsolved 364, undefined 0; outside 450 queries 0 right, 0 wrong, 450 refused; binary 200 of 200 through the router and 200 through `tool induce`; span rule 90 prevented and 15 cost; first take 2 wrong; eager 19 wrong inside and 91 outside; invariant skipped 641,709 with 0 verdicts changed; chain 544 queries, 324,038 tried, 0 bounded, 64 states at most, 180 survivors; live ask loop 137 right, 0 wrong, 151 asks; live Phase 487 conversation 1,320 right, 0 wrong, 30 refused; report 11 of 12 marks with only L missed; the `local_rule_ask` and `local_rule_ask_needs` blocks of §19 and §20 are unchanged |
| **H5** | the stored report, test, records and docs | `reasoning/_data/colour_induction_study.json` is retaken by its own writer (`python3 -m glm_universal.tools colour-induction --write`) and fresh, with a `local_rule_small` block carrying the figures above; §3 and §10–§20 stay as written; the ARC G6 tally stays 10 right, 0 wrong, 40 refused and `colour_conversation.py`'s `EXPECTED_PHASE_481` and the test pins need no restatement; `test_colour_induction.py` gains one test (27 tests); vocabulary counts, tests and docs carry dated notes |
| **E1** | the hold-still checks | 0 float sites and 0 certain float divisions in the changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim |

### 21.1 Measured (23 December 2026, after the code edit and the retake)

| mark | measured | outcome |
|---|---|---|
| **H1** | `CANDIDATE_SMALL` in `__all__`, `local_rule_small` in `__all__`; `CANDIDATE_SMALL.name == "local_rule_small"` with `shape_keep=True` and not in `FITTED`; `FITTED` 9 families, `operators()` 35, `chain_steps()` 11; the class holds 728 rules in the fixed order (8 `copy`, 72 `shadow`, 576 `trigger`, 72 `count`); `fit` returns the tuple of consistent rules or `None`; `apply` outputs a cell where all consistent rules agree and marks `local rule at r,c` in row order where they disagree, with output `None`; on the 5x5 shadow control `fit([(a, b)], 0)` returns `(("shadow", -1, 0, 2), ("trigger", -1, 0, 1, 2))`, the three-demonstration shifted query is answered right by the class alone with `tested == ["local_rule_small"]`, one demonstration is refused `untested`, the query with colour 3 above is refused `unread` with `unread["local_rule_small"] == ["local rule at 1,1"]`, and a non-background colour change, a shape change and a 1x1 background cell becoming 2 give no fit; `test_colour_induction.py` holds 27 tests | met |
| **H2** | the 50 stored ARC tasks (seen, development measurement only): the class fits **0** tasks; with it added the tally stays **10 right, 0 wrong, 40 refused** with the same ten right names (`00dbd492`, `1e0a9b12`, `45737921`, `5521c0d9`, `7953d61e`, `a85d4709`, `ae58858e`, `b91ae062`, `d43fd935`, `d631b094`) | met |
| **H3** | on the 1,800 synthetic queries the class fits **20** queries and its own answer is **5 right, 11 wrong, 4 unread** (first row: `gravity_down` 2/11, seed 2011, 488 consistent rules, unread); with it added to the fitted list: in vocabulary 1,350 queries **1,172 right, 0 wrong, 178 refused**; by demonstrations 2: 334 of 450, 3: 409 of 450, 4: 429 of 450; outside 450 queries 0 right, 0 wrong, 450 refused; statuses answered 1,172, unread 26, ambiguous 133, untested 105, unsolved 364, undefined 0; span rule prevents 90 and costs 15; first take gives 2 wrong; eager gives 19 wrong inside and 91 outside; invariant reading skips 642,422 with 0 verdicts changed; chain tier 544 queries, 324,038 tried, 0 bounded, 64 states at most, 180 survivors; 0 wrong answers inside or outside; the 11 answered queries lost are `complete_h` 2/14, 2/15 and 3/17, `enclosed_fill` 2/0, 3/9, 3/11, 3/20, 3/27 and 4/2 (to ambiguous) and `enclosed_fill` 2/4 and 2/21 (to unread) | met |
| **H4** | under the declared decision rule the candidate is **not added** to `FITTED` (0 stored tasks right, 11 answered in-vocabulary queries lost: 1,183 to 1,172); `FITTED` stays 9 and `operators()` 35; the shipped figures stay exactly as Phase 497: in vocabulary 1,183 right, 0 wrong, 167 refused of 1,350 (414 of 450 at three demonstrations, 92.00 %), statuses answered 1,183, unread 24, ambiguous 124, untested 105, unsolved 364, undefined 0; outside 0 right, 0 wrong, 450 refused of 450; binary 200 of 200 both; span 90 prevented and 15 cost; first take 2 wrong; eager 19 wrong inside and 91 outside; invariant skipped 641,709 with 0 verdicts changed; chain 544 queries, 324,038 tried, 0 bounded, 64 states at most, 180 survivors; live ask loop 137 right, 0 wrong, 151 asks; live Phase 487 conversation 1,320 right, 0 wrong, 30 refused; report 11 of 12 marks with only L missed; the §19 `local_rule_ask` block (32, 25, 0, 7, 54) and the §20 `local_rule_ask_needs` block (7, 7, 0, 0, 41) are unchanged | met |
| **H5** | the stored report is retaken by its own writer and fresh (`source_digest 0bc3c7315c9e122c4016eaa072dac06bc570aa3252a0d1e381fbcc6a46a978aa`), with a `local_rule_small` block carrying the figures above; §3 and §10–§20 stay as written; the ARC G6 tally stays 10 right, 0 wrong, 40 refused and `EXPECTED_PHASE_481` and the test pins need no restatement; `test_colour_induction.py` gains one test (27 tests) and focused tests pass **102** (70 across six colour, ARC and wiring files and 32 across the three ask files); vocabulary counts, tests and docs carry dated notes | met |
| **E1** | 0 float sites and 0 certain float divisions in the two changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim | met |

**6 of 6 marks met: H1–H5 and E1.** The Phase 498 round defines and
measures one **structured local-rule class with few parameters**
(`local_rule_small`, held as `CANDIDATE_SMALL`) and does not ship it. The
class holds 728 rules in four shapes over the eight neighbours: `copy` (one
parameter, 8 rules), `shadow` (two parameters, 72), `trigger` (three
parameters, 576) and `count` (two parameters, 72). The family fits to the
tuple of all consistent rules, and a background cell takes the colour every
consistent rule predicts; where the rules disagree the cell is unread
(`local rule at r,c`), so the class refuses rather than guesses between its
own rules. On the seen 50 stored ARC tasks it fits **0** tasks and the stored
tally stays **10 right, 0 wrong, 40 refused**. On the 1,800 synthetic queries
it fits **20** queries and its own answer is **5 right, 11 wrong, 4 unread**;
with it added the in-vocabulary set would read **1,172 right, 0 wrong, 178
refused** (losing 11 answered queries: 9 to ambiguous and 2 to unread) and
outside stays 0 right, 0 wrong, 450 refused. Under the declared decision rule
it is therefore **measured and not shipped**: `FITTED` stays 9 families,
`operators()` 35 and the shipped tallies stay exactly as Phase 497.

**What the measurement is a window on.** A class with few parameters behaves
the other way round from the Phase 495 lookup table. The lookup table is
**too specific to read** (16 unread keys on the one stored task it fits, 31
answered queries lost) but almost never gives a confident wrong answer; the
structured class is **readable** (only 4 of its 20 fits are unread) and
**generalises**, so it fits rules that are not there — 11 of its 20 own
answers are wrong. That is exactly a wrong-but-fitting hypothesis. The gate
keeps soundness (0 wrong when the class is added) because an ambiguous wrong
survivor is refused, or the span rule sets it aside; the cost is 11 answered
queries. The two candidates together set the trade: soundness survives both,
the stored tasks match neither, and the open need stays the same — a rule
class that matches the grid's objects and geometry, and a way to test a
wrong-but-fitting hypothesis sooner than the Phase 497 five separating asks.
What the class costs and what it saves is measured, not claimed.

**Checks and records.** Focused tests pass **102**: 70 across six colour, ARC
and wiring files (`test_colour_induction.py` 27, `test_arc_agi.py` 6,
`test_colour_conversation.py` 11, `test_colour_conversation_full.py` 8,
`test_colour_route.py` 10, `test_wiring_round.py` 8) and 32 across the three
ask files. Changed modules have 0 float sites and 0 certain float divisions;
`source_material/` is unchanged; no label, calibration gate G1–G3, iron
catch test or hold changed; no held check ran and no Lean claim is made. The
stored report is fresh with digest
`0bc3c7315c9e122c4016eaa072dac06bc570aa3252a0d1e381fbcc6a46a978aa`;
`ARC_AGI_STUDY.md` G6 and `reasoning/arc_relation_graph.py` G6 stay 10 right,
0 wrong, 40 refused; the stored Phase 486 `colour_route` and Phase 487
`colour_conversation_full` reports are not retaken and stay as the records
of their rounds.

## 22. Rule induction: a readable frame probe that tests a wrong-but-fitting hypothesis sooner (Phase 499)

*Added 23 December 2026 (Phase 499). Written before any code edit and before
any wider solver run.*

**The row and the hold-out.** `WORK.yaml` row `rule-induction` (`STATUS.md`
§2.1 item 9). This round takes the second open option named at the end of
§20 and repeated in §21: "a way to test a wrong-but-fitting hypothesis
sooner than the Phase 497 five separating asks". In §20, on the three
`enclosed_fill` queries `2/4`, `2/21` and `3/27`, the wrong-but-fitting local
table `local_rule_3x3` survived the Phase 483 separating choice for five asks
each, because grids where the candidate cannot read its keys do not refute
it: it extends its table instead. No fresh held-out ARC set is in the tree.
The 50 stored tasks were seen in Phase 178 and again in Phases 312 and
480–498, so every figure here is a **development measurement on seen
tasks**, not a held-out result, and no held-out claim is made.

**What the round tests.** The round builds a declared probe aimed at a
wrong-but-fitting hypothesis: a **readable frame** — a small rectangular
frame of one colour with a background interior that the candidate can fully
read, where its predicted output differs from another survivor's predicted
output. One oracle reply then contradicts the candidate by output and removes
it in one ask. The round measures the declared continuation on the 7
still-refused candidate-unread synthetic queries of §20 and ships nothing:
`FITTED` stays 9 families, `operators()` 35, `chain_steps()` 11, the candidate
stays out of `FITTED`, and the shipped solver, its ask machinery and its
report tallies stay exactly as Phase 498.

**What is changed.** In `reasoning/colour_induction.py`,
`reasoning/colour_induction_study.py` and the records, and nothing else:

1. `reasoning/colour_induction.py` gains the readable frame probe for the
   local-rule candidate `local_rule_3x3` (all exact integers, tuples and
   strings), and the three functions are in `__all__`:
   * `frame_probe_pool(pairs, query, bg=None)` builds the declared frame
     pool in fixed order: height `h` in `(3, 4, 5)`, width `w` in
     `(3, 4, 5)`, border colour `c` in 1..9 with `c != bg`; the grid is `h`
     by `w` of the background with a one-cell border of colour `c` and the
     interior still background. The query, a demonstration input and a repeat
     grid are skipped. A frame is kept only when the candidate fitted on
     `pairs` (the demonstrations) can fully read it: `_apply_local_rule_3x3`
     on the frame gives no unread label. The pool is empty when the candidate
     does not fit the demonstrations.
   * `frame_ask_choice(pairs, query, reading=None, bg=None)` reads with
     `FITTED + (CANDIDATE_FITTED,)` when `reading` is `None`, and returns the
     first frame of that pool on which the candidate survivor's reply differs
     from at least one other survivor's reply (no output counted as a reply),
     or `None` when no candidate survivor is present or no frame splits it
     that way.
   * `frame_ask_loop(pairs, query, oracle, max_asks=3)` reads with
     `FITTED + (CANDIDATE_FITTED,)`; while the verdict is `ambiguous` and a
     `local_rule_3x3` survivor is present, it asks the oracle for the grid of
     `frame_ask_choice`, adds a grid reply as a new demonstration and reads
     afresh, up to `max_asks` times. A no-output reply keeps only the
     survivors that also give no output on the probe and adds no
     demonstration, as `ask_loop` does; when the choice is `None`, `no_input`
     is set and the loop stops.
2. `colour_induction_study.frame_ask()` measures the declared continuation
   on the 7 still-refused candidate-unread synthetic queries of §20 and
   `compute()` records it in the stored report under `frame_ask`:
   * it finds the refused set as `local_rule_ask_needs()` does: a
     `local_rule_3x3` survivor with unread labels on the query and
     `local_rule_ask_loop` at 3 asks not answered;
   * for each refused query it continues in a fixed order: local probes,
     `local_rule_ask_loop` up to `max_asks=12` (need `more_local` if
     answered); if `unread`, the shipped `ask_loop` at 3 asks on the
     demonstrations so far (need `shipped_after_local`); if `ambiguous`, the
     new `frame_ask_loop` up to 3 asks on the demonstrations so far (need
     `frame_after_local`);
   * each query record holds `family`, `demos`, `query`, `seed`, `need`,
     `local_asks`, `shipped_asks`, `frame_asks`, `frame_pool` (the size of
     the readable frame pool at the `ambiguous` point, 0 otherwise),
     `status`, `grade` (`right`, `wrong` or `refused`), `survivors` and
     `frames` (each frame ask's `input`, `candidate`, `reply`, `refutes`,
     `status`);
   * the block holds `family`, `shipped: false`, `max_local_asks` (12),
     `max_shipped_asks` (3), `max_frame_asks` (3), `queries`, `right`,
     `wrong`, `refused`, `asks`, `local_asks`, `shipped_asks`, `frame_asks`,
     `more_local`, `shipped_after_local`, `frame_after_local`, and `list`;
   * `frame_ask` is exported in `colour_induction_study.py`'s `__all__`.
3. no new solver rule, no new shipped ask, no task family, no set count, no
   label, no shipped operator and no other fitted family is changed;
   `IN_VOCAB` stays 15 families (1,350 queries) and `OUT_VOCAB` stays 5
   families (450 queries).

**Probes (disclosed).** Before this study was written I probed the planned
probe with the declared machinery on the 3 queries that needed 5 separating
asks each in §20. After the local probes (4 asks on `2/4`, 4 on `2/21`
and 2 on `3/27`) the candidate is read on the query and wrong on it; the
readable frame pool holds 4, 7 and 7 grids respectively, and the first
splitting frame in the declared order answers each query right in **1 ask**:
`enclosed_fill` 2/4 picks `5555/5005/5005/5555` with candidate reply
`5555/5005/5005/5555` and true reply `5555/5775/5775/5555`; `enclosed_fill`
2/21 picks `9999/9009/9009/9999` with candidate reply
`9999/9009/9009/9999` and true reply `9999/9559/9559/9999`; `enclosed_fill`
3/27 picks `22222/20002/20002/22222` with candidate reply
`22222/24042/24042/22222` and true reply `22222/24442/24442/22222`; after
each reply the candidate is refuted and `enclosed_fill` and
`enclosed_fill_by_size` answer right. Over all 7 refused queries the declared
continuation gives **7 of 7 right, 0 wrong, 0 refused, in 29 asks** (25
local, 1 shipped, 3 frame), with `more_local` 3, `shipped_after_local` 1 and
`frame_after_local` 3; the frame asks are 3 instead of the 15 separating asks
of §20 (12 fewer asks). So the expected outcome is that the probe is
measured and **not shipped**, and the shipped tallies stay as Phase 498.

**The marks, fixed now.**

| mark | what is measured | met when |
|---|---|---|
| **H1** | the probe, the choice and the loop in `reasoning/colour_induction.py` | `frame_probe_pool`, `frame_ask_choice` and `frame_ask_loop` are in `__all__`; `frame_probe_pool(pairs, query, bg=None)` gives, in the fixed order `h` in `(3, 4, 5)`, `w` in `(3, 4, 5)`, border colour `c` in 1..9 with `c != bg`, the `h` by `w` background grids with a one-cell border of colour `c`, skipping the query, demonstration inputs and repeats, keeping only frames the candidate `local_rule_3x3` fitted on `pairs` fully reads (no unread), and gives `[]` when the candidate does not fit; `frame_ask_choice` gives the first pool frame on which the candidate survivor's reply differs from at least one other survivor's reply over `FITTED + (CANDIDATE_FITTED,)`, else `None`; `frame_ask_loop(pairs, query, oracle, max_asks=3)` reads with `FITTED + (CANDIDATE_FITTED,)`, asks while the verdict is `ambiguous` and a `local_rule_3x3` survivor is present, adds a grid reply as a newly added demonstration, keeps only survivors with no output on a no-output reply and adds no demonstration then, and sets `no_input` when no frame splits the candidate; `FITTED` stays 9 families, `operators()` 35, `chain_steps()` 11, `CANDIDATE_FITTED` and `CANDIDATE_SMALL` stay out of `FITTED`; the focused tests hold (`test_colour_induction.py` 28 tests) |
| **H2** | the controls on the 3 `enclosed_fill` states and the span and no-output controls | after the local probes of §20, on `enclosed_fill` 2/4 (4 local asks) the readable frame pool holds **4** grids and the choice is `5555/5005/5005/5555` with candidate reply `5555/5005/5005/5555` and true reply `5555/5775/5775/5555`, answering right in **1 ask** with survivors `enclosed_fill` and `enclosed_fill_by_size`; on `enclosed_fill` 2/21 (4 local asks) the pool holds **7** grids and the choice is `9999/9009/9009/9999` with candidate reply `9999/9009/9009/9999` and true reply `9999/9559/9559/9999`, right in **1 ask**; on `enclosed_fill` 3/27 (2 local asks) the pool holds **7** grids and the choice is `22222/20002/20002/22222` with candidate reply `22222/24042/24042/22222` and true reply `22222/24442/24442/22222`, right in **1 ask** with survivors `enclosed_fill` and `enclosed_fill_by_size`; `max_asks=0` on the 2/4 state stays `ambiguous` with 0 asks; a no-output oracle reply on the first probe adds no demonstration and leaves status `unsolved` in 1 ask; the pool is empty when the candidate does not fit and never holds a frame the candidate cannot fully read; `ask_choice`, `ask_loop`, `ask_text`, `local_rule_pool`, `local_rule_ask_choice`, `local_rule_ask_loop` and the shipped `read_task` are unchanged |
| **H3** | the 7 still-refused queries of §20 under the declared continuation | all **7 of 7** are answered **right, 0 wrong, 0 refused, in 29 asks** (25 local, 1 shipped, 3 frame), with `more_local` 3, `shipped_after_local` 1 and `frame_after_local` 3; the 3 frame asks are 1 ask each instead of the 5 separating asks each of §20 (3 instead of 15, 12 fewer asks), and their first frames, candidate replies and true replies are the ones in H2; the other 4 queries are unchanged: `complete_h` 2/3 right in 6 local asks, `complete_h` 4/2 right in 4 local asks, `recolour_by_size` 2/14 right in 1 local ask and 1 shipped ask, `enclosed_fill` 2/17 right in 4 local asks; the pool sizes at the `ambiguous` point are 4, 7 and 7; the stored `frame_ask` block records the totals, counts and list above |
| **H4** | the shipped no-regression | nothing is shipped: `FITTED` stays 9 families, `operators()` 35, `chain_steps()` 11; the shipped figures stay exactly as Phase 498: stored ARC 10 right, 0 wrong, 40 refused; in vocabulary 1,183 right, 0 wrong, 167 refused of 1,350 (three demonstrations 414 of 450, 92.00 %); statuses answered 1,183, unread 24, ambiguous 124, untested 105, unsolved 364, undefined 0; outside 450 queries 0 right, 0 wrong, 450 refused; binary 200 of 200 through the router and 200 through `tool induce`; span rule 90 prevented and 15 cost; first take 2 wrong; eager 19 wrong inside and 91 outside; invariant skipped 641,709 with 0 verdicts changed; chain 544 queries, 324,038 tried, 0 bounded, 64 states at most, 180 survivors; live ask loop 137 right, 0 wrong, 151 asks; live Phase 487 conversation 1,320 right, 0 wrong, 30 refused; report 11 of 12 marks with only L missed; the `local_rule_ask`, `local_rule_ask_needs` and `local_rule_small` blocks of §19–§21 are unchanged |
| **H5** | the stored report, test, records and docs | `reasoning/_data/colour_induction_study.json` is retaken by its own writer (`python3 -m glm_universal.tools colour-induction --write`) and fresh, with a `frame_ask` block carrying the figures above; §3 and §10–§21 stay as written; the ARC G6 tally stays 10 right, 0 wrong, 40 refused and `colour_conversation.py`'s `EXPECTED_PHASE_481` and the test pins need no restatement; `test_colour_induction.py` gains one test (28 tests) and focused tests pass **103** (71 across six colour, ARC and wiring files and 32 across the three ask files); vocabulary counts, tests and docs carry dated notes |
| **E1** | the hold-still checks | 0 float sites and 0 certain float divisions in the changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim |

### 22.1 Measured (23 December 2026, after the code edit and the retake)

| mark | measured | outcome |
|---|---|---|
| **H1** | `frame_probe_pool`, `frame_ask_choice` and `frame_ask_loop` in `colour_induction.py`'s `__all__`; `frame_probe_pool` gives frames in the fixed order `h` in `(3, 4, 5)`, `w` in `(3, 4, 5)`, border colour `c` in 1..9 with `c != bg`, skips the query, demonstration inputs and repeats, keeps only frames the candidate fitted on the pairs fully reads (no unread), and gives `[]` when the candidate does not fit; `frame_ask_choice` gives the first pool frame on which the candidate's reply differs from at least one other survivor's reply, else `None`; `frame_ask_loop` reads with `FITTED + (CANDIDATE_FITTED,)`, asks while `ambiguous` and a candidate survivor is present, adds a grid reply as a demonstration, keeps only survivors with no output on a no-output reply and adds no demonstration then, and sets `no_input` when no frame splits the candidate; `FITTED` 9 families, `operators()` 35, `chain_steps()` 11, `CANDIDATE_FITTED` and `CANDIDATE_SMALL` out of `FITTED`; `test_colour_induction.py` holds 28 tests | met |
| **H2** | on `enclosed_fill` 2/4 (4 local asks) the readable frame pool holds **4** grids and the choice is `5555/5005/5005/5555` with candidate reply `5555/5005/5005/5555` and true reply `5555/5775/5775/5555`, answering right in **1 ask** with survivors `enclosed_fill` and `enclosed_fill_by_size`; on `enclosed_fill` 2/21 (4 local asks) the pool holds **7** grids and the choice is `9999/9009/9009/9999` with candidate reply `9999/9009/9009/9999` and true reply `9999/9559/9559/9999`, right in **1 ask**; on `enclosed_fill` 3/27 (2 local asks) the pool holds **7** grids and the choice is `22222/20002/20002/22222` with candidate reply `22222/24042/24042/22222` and true reply `22222/24442/24442/22222`, right in **1 ask** with survivors `enclosed_fill` and `enclosed_fill_by_size`; `max_asks=0` on the 2/4 state stays `ambiguous` with 0 asks; a no-output oracle reply gives status `unsolved` in 1 ask with the demonstrations unchanged (6); the pool is empty when the candidate does not fit (a non-background colour change) and for a single 3x3 ring demonstration (the one readable frame is the demonstration and query itself, so it is skipped); `ask_choice`, `ask_loop`, `ask_text`, `local_rule_pool`, `local_rule_ask_choice`, `local_rule_ask_loop` and the shipped `read_task` are unchanged (the three ask files pass 32 tests) | met |
| **H3** | the 7 still-refused queries of §20 under the declared continuation: all **7 of 7** answered **right, 0 wrong, 0 refused, in 29 asks** (25 local, 1 shipped, 3 frame); `more_local` 3, `shipped_after_local` 1, `frame_after_local` 3; the 3 frame asks are **1 ask each** instead of the 5 separating asks each of §20 (3 instead of 15, 12 fewer asks); the other 4 are unchanged (`complete_h` 2/3 right in 6 local asks, `complete_h` 4/2 in 4, `recolour_by_size` 2/14 in 1 local and 1 shipped ask, `enclosed_fill` 2/17 in 4); the pool sizes at the `ambiguous` point are 4, 7 and 7; the stored `frame_ask` block records the totals, counts and list | met |
| **H4** | nothing is shipped: `FITTED` stays 9 families, `operators()` 35, `chain_steps()` 11; the shipped figures stay exactly as Phase 498: stored ARC 10 right, 0 wrong, 40 refused; in vocabulary 1,183 right, 0 wrong, 167 refused of 1,350 (414 of 450 at three demonstrations, 92.00 %), statuses answered 1,183, unread 24, ambiguous 124, untested 105, unsolved 364, undefined 0; outside 0 right, 0 wrong, 450 refused of 450; binary 200 of 200 both; span 90 prevented and 15 cost; first take 2 wrong; eager 19 wrong inside and 91 outside; invariant skipped 641,709 with 0 verdicts changed; chain 544 queries, 324,038 tried, 0 bounded, 64 states at most, 180 survivors; live ask loop 137 right, 0 wrong, 151 asks; live Phase 487 conversation 1,320 right, 0 wrong, 30 refused; report 11 of 12 marks with only L missed; the §19 `local_rule_ask` block (54 asks), the §20 `local_rule_ask_needs` block (41 asks) and the §21 `local_rule_small` block (20 own fits) are unchanged | met |
| **H5** | the stored report is retaken by its own writer and fresh (`source_digest cb60823579316b42c077b4ec6f3d5f0deaf070d2c307d640fd1776519f417df9`), with a `frame_ask` block carrying the figures above; §3 and §10–§21 stay as written; the ARC G6 tally stays 10 right, 0 wrong, 40 refused and `EXPECTED_PHASE_481` and the test pins need no restatement; `test_colour_induction.py` gains one test (28 tests) and focused tests pass **103** (71 across six colour, ARC and wiring files and 32 across the three ask files); vocabulary counts, tests and docs carry dated notes | met |
| **E1** | 0 float sites and 0 certain float divisions in the two changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim | met |

**6 of 6 marks met: H1–H5 and E1.** The Phase 499 round adds a
**readable frame probe** (`frame_probe_pool`, `frame_ask_choice`,
`frame_ask_loop` in `reasoning/colour_induction.py`) and measures it on the 7
still-refused candidate-unread synthetic queries of §20. The pool holds
small frames (height and width 3 to 5, one-cell border of one colour, interior
background) that the local-rule candidate `local_rule_3x3` can **fully read**
on the demonstrations; the choice is the first frame where the candidate's
predicted output differs from another survivor's, so one oracle reply
contradicts the candidate by output. On the 3 `enclosed_fill` queries that
needed 5 separating asks each in §20, one frame ask removes the
wrong-but-fitting candidate in **1 ask** each (`2/4` pool 4 with
`5555/5005/5005/5555`, `2/21` pool 7 with `9999/9009/9009/9999`, `3/27` pool
7 with `22222/20002/20002/22222`). All **7 of 7** refused queries are
answered **right, 0 wrong, 0 refused, in 29 asks** (25 local, 1 shipped, 3
frame), 12 fewer asks than the 41 of §20. Nothing is shipped: `FITTED`
stays 9 families, `operators()` 35 and the shipped tallies stay exactly as
Phase 498.

**What the measurement is a window on.** The five separating asks of §20
were not wasted because the machine picked badly: they were wasted because
the grids were ones the wrong table could not read, and adding an unread
grid as a demonstration *extends* the table instead of testing it. A
hypothesis that still fits can only be tested on evidence it can predict. The
frame probe makes that explicit: build a small grid the hypothesis can fully
read, and where its prediction is a claim about the world, and ask for that
one grid. One reply then either agrees with the hypothesis or removes it. The
measurement shows the gain on the 3 hard queries (15 asks to 3), soundness
(0 wrong) and the limit: it is wired to the local-rule candidate's own table
and works only while the candidate is read; unread queries still need the
Phase 496 local probes, and the candidate stays out of the shipped
vocabulary.

**Checks and records.** Focused tests pass **103**: 71 across six colour, ARC
and wiring files (`test_colour_induction.py` 28, `test_arc_agi.py` 6,
`test_colour_conversation.py` 11, `test_colour_conversation_full.py` 8,
`test_colour_route.py` 10, `test_wiring_round.py` 8) and 32 across the three
ask files. Changed modules have 0 float sites and 0 certain float divisions;
`source_material/` is unchanged; no label, calibration gate G1–G3, iron
catch test or hold changed; no held check ran and no Lean claim is made. The
stored report is fresh with digest
`cb60823579316b42c077b4ec6f3d5f0deaf070d2c307d640fd1776519f417df9`;
`ARC_AGI_STUDY.md` G6 and `reasoning/arc_relation_graph.py` G6 stay 10 right,
0 wrong, 40 refused; the stored Phase 486 `colour_route` and Phase 487
`colour_conversation_full` reports are not retaken and stay as the records
of their rounds.

## 23. Rule induction: refusing wrong-but-fitting hypotheses with the invariants every demonstration keeps (Phase 500)

*Added 23 December 2026 (Phase 500). Written before any code edit and before
any wider solver run.*

**The row and the hold-out.** `WORK.yaml` row `rule-induction` (`STATUS.md`
§2.1 item 9). This round takes the first fresh idea at rank 2 of the Phase 499
brainstorm: test a wrong-but-fitting hypothesis with the invariants every
demonstration keeps — shape, colour counts, no new colour — so a candidate
can be refused without asking anyone. The asks of Phases 482–499 all use the
task's true rule as the answer source (the oracle), which real use does not
have. No fresh held-out ARC set is in the tree. The 50 stored tasks were seen
in Phase 178 and again in Phases 312 and 480–499, so every figure here is a
**development measurement on seen tasks**, not a held-out result, and no
held-out claim is made.

**What the round tests.** The round adds a read-only test on the survivors of
a reading: take the invariants every demonstration keeps with the existing
`read_invariants` (`counts_kept`, `no_new_colour`, `shape_kept`), and remove a
survivor whose fully read output on the query breaks one of them. A survivor
with an unread label or no output is kept, because it makes no complete
claim. The round measures the refined gate against the shipped gate on the
1,800 synthetic queries (`IN_VOCAB` 15 families, `OUT_VOCAB` 5 families) and
the 50 stored ARC tasks, with the shipped `FITTED`, with `CANDIDATE_FITTED`
(`local_rule_3x3`) added and with `CANDIDATE_SMALL` (`local_rule_small`)
added. It also counts **accidental invariants**: queries where every
demonstration keeps an invariant but the true output on the query breaks it.
The round ships the refutation into the gate only under the declared decision
rule below; the expected outcome is that it is measured and **not shipped**.

**What is changed.** In `reasoning/colour_induction.py`,
`reasoning/colour_induction_study.py` and the records, and nothing else:

1. `reasoning/colour_induction.py` gains two exact functions (integers,
tuples and strings only), both in `__all__`:
   * `invariant_breaks(pairs, query, output)` returns a tuple of labels in the
     fixed order `shape`, `counts`, `new_colour`, naming each invariant of
     the demonstrations that the output breaks against the query input. It
     returns `()` when `output` is `None`. A label is used only when every
     demonstration keeps that invariant (`shape_kept`, `counts_kept`,
     `no_new_colour` from `read_invariants(pairs)`): `shape` when the output
     shape differs from the query shape, `counts` when the output colour
     counts differ from the query counts, `new_colour` when the output holds
     a colour the query lacks.
   * `refute_by_invariant(pairs, query, reading)` returns a dict copy of the
     reading with `survivors` filtered: a survivor with an unread label, a
     survivor with no output, and a survivor with no break are kept; a fully
     read survivor with a break is removed. It adds `refuted`, the removed
     survivors in survivor order as `{name, kind, breaks}`. `read_task`,
     `verdict`, every family and every operator stay unchanged.
2. `colour_induction_study.invariant_refute()` measures the declared
   comparison and `compute()` records it in the stored report under
   `invariant_refute`:
   * for the three fitted sets (`shipped`: `FITTED`; `local_rule_3x3`:
     `FITTED + (CANDIDATE_FITTED,)`; `local_rule_small`:
     `FITTED + (CANDIDATE_SMALL,)`) it reads each of the 1,800 synthetic
     queries once and takes the base verdict and the refined verdict of
     `refute_by_invariant`; each block holds `base` and `refined` (each side
     `in` and `out` with `right`, `wrong`, `refused`), `statuses_refined`,
     `refuted_queries`, `refuted_survivors`, `refuted_wrong` (removed
     survivors whose output on the query is wrong against the truth),
     `refuted_right`, `changed` and `list` (one row per changed query with
     `family`, `demos`, `query`, `seed`, `from_status`, `to_status`,
     `from_grade`, `to_grade`, `refuted`);
   * it counts accidental invariants over the 1,800 queries in `accidental`
     (`shape`, `counts`, `new_colour`) and lists them in `accidental_list`
     (`family`, `demos`, `query`, `invariant`);
   * for each of the three fitted sets it measures the 50 stored ARC tasks in
     `arc`: `tasks`, `base`, `refined` (`right`, `wrong`, `refused`),
     `refuted_queries`, `refuted_survivors`, `changed` and `list`;
   * the block holds `shipped` and `decision` (`shipped` or `not_shipped` by
     the decision rule below), and `invariant_refute` is exported in
     `colour_induction_study.py`'s `__all__`;
   * the report's other blocks, `_marks`, `synthetic`, `arc`, `binary`,
     `local_rule_candidate`, `local_rule_ask`, `local_rule_ask_needs`,
     `local_rule_small` and `frame_ask` stay as Phase 499.
3. no new solver rule, no new shipped ask, no task family, no set count, no
   label, no shipped operator and no fitted family is changed; `IN_VOCAB`
   stays 15 families (1,350 queries) and `OUT_VOCAB` stays 5 families (450
   queries); nothing is shipped unless the decision rule is met.

**Probes (disclosed).** Before this study was written I probed the planned
test with the declared machinery on the 1,800 synthetic queries and the 50
stored tasks. With the shipped fitted set the base gate reads 1,183 right, 0
wrong, 167 refused in vocabulary and 0 right, 0 wrong, 450 refused outside;
the refined gate reads 1,187 right, 0 wrong, 163 refused inside and 0 right, 1
wrong, 449 refused outside. 11 queries have at least one survivor refuted (17
survivors, 9 of them wrong on the query): 4 `complete_h` queries of the 3
demonstrations set (`3/4`, `3/7`, `3/12`, `3/27`) turn from ambiguous to
answered right; 4 `chain4` queries (`2/18`, `2/25`, `3/23`, `4/15`) turn from
answered right to refused (their shape-keeping demos hide that the true rule
changes a non-square shape on the query); `translate_right` `2/7` turns from
ambiguous to answered wrong. There are 10 accidental-invariant rows: `shape`
4 (`chain4` 2/18, 2/25, 3/23, 4/15), `counts` 2 (`complete_h` 2/0,
`recolour_by_size` 2/14) and `new_colour` 4 (`recolour_by_size` 2/14, `hollow`
3/0, 3/11, 4/7). With `local_rule_3x3` added the base gate reads 1,152 right,
0 wrong, 198 refused inside; the refined gate reads 1,151 right, 0 wrong, 199
refused inside and 0 right, 1 wrong, 449 refused outside, with 11 queries,
17 survivors (9 wrong) refuted and 8 changed; the candidate's own fits are 41
(6 wrong, 32 unread) and none of the 6 wrong fits is refuted. With
`local_rule_small` added the base gate reads 1,172 right, 0 wrong, 178 refused
inside; the refined gate reads 1,173 right, 0 wrong, 177 refused inside and 0
right, 1 wrong, 449 refused outside, with 12 queries, 18 survivors (10 wrong)
refuted and 10 changed including `complete_h` 3/17 refuted by `new_colour`;
the candidate's own fits are 20 (11 wrong, 4 unread) and 1 of the 11 wrong
fits is refuted (`complete_h` 3/17, `new_colour`). On the 7 still-refused
queries of §20 no output of the local table breaks a demonstration invariant,
so the invariant test cannot replace those asks. On the 50 stored ARC tasks
all three fitted sets read 10 right, 0 wrong, 40 refused before and after,
with 0 survivors refuted. So the expected outcome is that the refutation is
measured and **not shipped**, and the shipped tallies stay as Phase 499.

**The decision rule, fixed now.** Ship the refutation into the shipped gate
only if all of these hold: (a) with the shipped fitted set on the 1,800
synthetic queries, the refined gate answers at least as many right, answers 0
wrong and loses no right answer; (b) with each candidate fitted set added,
the refined gate answers more right, answers 0 wrong and loses no right
answer; (c) on the 50 stored ARC tasks, the refined gate answers at least 1
more task right, answers 0 wrong and loses no right task; (d) no stored test
pin changes except a new test. Otherwise nothing is shipped: `read_task`,
`verdict`, `FITTED`, `operators()`, `chain_steps()` and every shipped tally
stay as Phase 499, and the record states the finding.

**The marks, fixed now.**

| mark | what is measured | met when |
|---|---|---|
| **H1** | the two functions in `reasoning/colour_induction.py` | `invariant_breaks` and `refute_by_invariant` are in `__all__`; `invariant_breaks(pairs, query, output)` returns `()` for `output` `None` and otherwise the labels in fixed order `shape`, `counts`, `new_colour`, only for invariants every demonstration keeps, checking the output against the query input; `refute_by_invariant(pairs, query, reading)` keeps unread survivors, no-output survivors and survivors with no break, removes fully read survivors with a break, returns the reading's other fields unchanged plus `refuted` as `{name, kind, breaks}` in survivor order; `read_task`, `verdict`, `FITTED` (9 families), `operators()` (35), `chain_steps()` (11) are unchanged and `CANDIDATE_FITTED` and `CANDIDATE_SMALL` stay out of `FITTED`; `test_colour_induction.py` holds 29 tests and the focused tests pass **104** |
| **H2** | the controls | a survivor whose output breaks shape when demos keep shape is refuted `("shape",)`, one whose output changes colour counts when demos keep counts is refuted `("counts",)`, one adding a colour the query lacks when demos add none is refuted `("new_colour",)`, and a survivor breaking two invariants lists both in order; a survivor whose output is `None` or has an unread label is kept; an invariant the demos do not keep is not tested (shape changes on the query give no `shape` break when demos change shape); on `complete_h` 3/17 with `local_rule_small` added the candidate is refuted `("new_colour",)` and the query turns from ambiguous to answered right; on `enclosed_fill` 2/4 the local-rule table outputs no break; `ask_choice`, `ask_loop`, `ask_text`, `local_rule_pool`, `local_rule_ask_choice`, `local_rule_ask_loop`, `frame_probe_pool`, `frame_ask_choice` and `frame_ask_loop` are unchanged |
| **H3** | the shipped fitted-set measurement and accidental invariants | over the 1,800 synthetic queries with `FITTED`: base in vocabulary 1,183 right, 0 wrong, 167 refused and outside 0 right, 0 wrong, 450 refused; refined in vocabulary **1,187** right, 0 wrong, **163** refused and outside 0 right, **1** wrong, **449** refused; 11 queries with at least one survivor refuted, 17 survivors refuted, 9 of them wrong on the query, 0 right; the changed `list` holds 9 queries: `complete_h` 3/4, 3/7, 3/12, 3/27 (`ambiguous` to `answered` right), `chain4` 2/18, 2/25, 3/23, 4/15 (`answered` right to `unsolved` refused), `translate_right` 2/7 (`ambiguous` to `answered` wrong); `accidental` holds shape 4, counts 2, new_colour 4 and `accidental_list` the 10 rows named in the probe paragraph |
| **H4** | the candidate fitted sets, their wrong fits, the 7 refused queries and the stored ARC tasks | with `local_rule_3x3` added: base 1,152 right, 0 wrong, 198 refused inside; refined **1,151** right, 0 wrong, **199** refused inside and 0 right, **1** wrong, **449** refused outside; 11 queries, 17 survivors (9 wrong) refuted; 8 changed; its 41 own fits (6 wrong, 32 unread) refute 0 wrong fits. With `local_rule_small` added: base 1,172 right, 0 wrong, 178 refused inside; refined **1,173** right, 0 wrong, **177** refused inside and 0 right, **1** wrong, **449** refused outside; 12 queries, 18 survivors (10 wrong) refuted; 10 changed including `complete_h` 3/17 refuted as `("new_colour",)`; its 20 own fits (11 wrong, 4 unread) refute **1** wrong fit (`complete_h` 3/17). On the 7 still-refused queries of §20 every local-table output breaks no invariant. On the 50 stored ARC tasks all three fitted sets read **10 right, 0 wrong, 40 refused** before and after, with 0 survivors refuted and `changed` 0. The decision rule gives `not_shipped` and `shipped: false`; every shipped figure stays exactly as Phase 499 |
| **H5** | the stored report, test, records and docs | `reasoning/_data/colour_induction_study.json` is retaken by its own writer (`python3 -m glm_universal.tools colour-induction --write`) and fresh, with an `invariant_refute` block carrying the figures above; §3 and §10–§22 stay as written; the ARC G6 tally stays 10 right, 0 wrong, 40 refused and `colour_conversation.py`'s `EXPECTED_PHASE_481` and the test pins need no restatement; `test_colour_induction.py` gains one test (29 tests) and focused tests pass **104** (72 across six colour, ARC and wiring files and 32 across the three ask files); vocabulary counts, tests and docs carry dated notes |
| **E1** | the hold-still checks | 0 float sites and 0 certain float divisions in the changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim |

### 23.1 Measured (23 December 2026, after the code edit and the retake)

| mark | measured | outcome |
|---|---|---|
| **H1** | `invariant_breaks` and `refute_by_invariant` in `colour_induction.py`'s `__all__`; `invariant_breaks` returns `()` for `output` `None` and labels in fixed order `shape`, `counts`, `new_colour` only for invariants every demonstration keeps (`read_invariants`), checking the output against the query input; `refute_by_invariant` keeps unread, no-output and no-break survivors, removes fully read survivors with a break, returns the reading's other fields unchanged plus `refuted` as `{name, kind, breaks}` in survivor order; `read_task`, `verdict`, `FITTED` (9 families), `operators()` (35) and `chain_steps()` (11) unchanged and `CANDIDATE_FITTED` and `CANDIDATE_SMALL` out of `FITTED`; `test_colour_induction.py` holds 29 tests and the focused tests pass **104** | met |
| **H2** | the controls: a shape break when demos keep shape gives `("shape",)`; a counts break when demos keep counts gives `("counts",)`; a new colour when demos add none gives `("new_colour",)`; two breaks list both in order (`("shape", "counts")`); `None` output and unread survivors are kept; an invariant the demos do not keep is not tested (shape not listed when the demos change shape); the reading is copied (the original keeps 5 survivors, the copy 3); on `complete_h` 3/17 with `local_rule_small` added the candidate is refuted as `("new_colour",)` and the query turns from ambiguous to answered right; on `enclosed_fill` 2/4 the local table's output breaks no invariant (`()`); `ask_choice`, `ask_loop`, `ask_text`, `local_rule_pool`, `local_rule_ask_choice`, `local_rule_ask_loop`, `frame_probe_pool`, `frame_ask_choice` and `frame_ask_loop` are unchanged (the three ask files pass 32 tests) | met |
| **H3** | measured with the shipped fitted set over 1,800 synthetic queries: base inside 1,183 right, 0 wrong, 167 refused and outside 0 right, 0 wrong, 450 refused; refined inside **1,183 right, 0 wrong, 167 refused** and outside **0 right, 1 wrong, 449 refused**; 11 queries with at least one survivor refuted, 17 survivors refuted, 9 of them wrong on the query and **8 right**; changed `list` 9 queries: `complete_h` 3/4, 3/7, 3/12, 3/27 (`ambiguous` to `answered` right), `chain4` 2/18, 2/25, 3/23, 4/15 (`answered` right to `unsolved` refused), `translate_right` 2/7 (`ambiguous` to `answered` wrong); `accidental` shape 4, counts 2, new_colour 4 with the 10 `accidental_list` rows (`complete_h` 2/0 counts; `recolour_by_size` 2/14 counts and new_colour; `chain4` 2/18, 2/25, 3/23, 4/15 shape; `hollow` 3/0, 3/11, 4/7 new_colour). **Missed as written**: the pre-registered mark stated the refined inside tally as 1,187 right, 0 wrong, 163 refused and `refuted_right` 0; the measured figures are 1,183 right, 0 wrong, 167 refused and 8 right (4 `complete_h` right gains and 4 `chain4` right losses cancel; the true rule is among the 8 right survivors refuted). The probe paragraph of §23 carried the same arithmetic slip; the mark is recorded as missed and not revised | missed |
| **H4** | with `local_rule_3x3` added: base 1,152 right, 0 wrong, 198 refused inside; refined **1,151 right, 0 wrong, 199 refused** inside and 0 right, **1** wrong, **449** refused outside; 11 queries and 17 survivors (9 wrong, 8 right) refuted; 8 changed; its 41 own fits (3 right, 6 wrong, 32 unread) refute 0 wrong fits. With `local_rule_small` added: base 1,172 right, 0 wrong, 178 refused inside; refined **1,173 right, 0 wrong, 177 refused** inside and 0 right, **1** wrong, **449** refused outside; 12 queries and 18 survivors (10 wrong, 8 right) refuted; 10 changed including `complete_h` 3/17 refuted as `("new_colour",)`; its 20 own fits (5 right, 11 wrong, 4 unread) refute **1** wrong fit (`complete_h` 3/17, seed 3017, `new_colour`). On the 7 still-refused queries of §22 the `local_rule_3x3` survivor breaks no demonstration invariant (7 queries, 0 refuted, every `breaks` list empty). On the 50 stored ARC tasks all three fitted sets read **10 right, 0 wrong, 40 refused** before and after, with 0 survivors refuted and 0 changed. The decision rule gives `not_shipped` and `shipped: false`; every shipped figure stays exactly as Phase 499 | met |
| **H5** | the stored report is retaken by its own writer and fresh (`source_digest 7017dc6521c28bdabdcf4c9438717f94259c08bd6fc0b212eafdd896bc8f5ce5`), with an `invariant_refute` block carrying the figures above; §3 and §10–§22 stay as written; ARC G6 stays 10 right, 0 wrong, 40 refused and `colour_conversation.py`'s `EXPECTED_PHASE_481` and the test pins need no restatement; `test_colour_induction.py` gains one test (29 tests) and focused tests pass **104** (72 across six colour, ARC and wiring files and 32 across the three ask files); vocabulary counts, tests and docs carry dated notes | met |
| **E1** | 0 float sites and 0 certain float divisions in the two changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim | met |

**5 of 6 marks met: H1, H2, H4, H5 and E1; H3 missed as written.** The
Phase 500 round builds a **read-only test on the survivors of a reading**
(`invariant_breaks` and `refute_by_invariant` in `reasoning/colour_induction.py`):
take the invariants every demonstration keeps — shape, colour counts, no new
colour — and remove a fully read survivor whose output on the query breaks one
of them. That refuses a wrong-but-fitting hypothesis with **no ask and no
oracle**. The round measures the refined gate against the shipped gate over
the 1,800 synthetic queries and the 50 stored ARC tasks, with the shipped
fitted set and with each local-rule candidate added. The **decision rule
refuses it**: it is measured and **not shipped**, and every shipped figure
stays as Phase 499.

With the shipped fitted set the test fires on **11 queries** and refutes **17
survivors**: 9 of those survivors were wrong on the query, and 4 `complete_h`
queries of the three-demonstration set (`3/4`, `3/7`, `3/12`, `3/27`) turn
from ambiguous to answered right. But **8 of the 17 refuted survivors were
right on the query**: on four `chain4` queries (`2/18`, `2/25`, `3/23`,
`4/15`) the true rule is refuted and the query moves from answered right to
`unsolved` refused, and on the four `complete_h` queries the crop chains were
right too. Outside the vocabulary `translate_right` `2/7` turns from ambiguous
to answered **wrong**. The four gains and four losses cancel, so the
in-vocabulary tally stays **1,183 right, 0 wrong, 167 refused** of 1,350,
while outside reads **0 right, 1 wrong, 449 refused** of 450 (up from 0 wrong
and 450 refused). **10 accidental-invariant rows** show the cause: a property
kept by every demonstration need not be kept by the true rule on the query
(shape 4, counts 2, new_colour 4). With `local_rule_3x3` added the refined
gate reads 1,151 right, 0 wrong, 199 refused inside (base 1,152 right, 198
refused) and 0 right, 1 wrong, 449 refused outside, refuting 17 survivors and
changing 8 queries; its own 41 fits give 3 right, 6 wrong and 32 unread, and
none of its 6 wrong fits is refuted. With `local_rule_small` added the refined
gate reads 1,173 right, 0 wrong, 177 refused inside (base 1,172 right, 178
refused) and 0 right, 1 wrong, 449 refused outside, refuting 18 survivors and
changing 10 queries, including `complete_h` 3/17 where the candidate is
refuted by `new_colour` and the query turns right; its own 20 fits give 5
right, 11 wrong and 4 unread, and 1 of its 11 wrong fits is refuted. On the
**7 still-refused queries of §22** the local table breaks no demonstration
invariant, so the readable frame probe is still needed there. On the **50
stored ARC tasks** all three fitted sets read **10 right, 0 wrong, 40 refused**
before and after, with 0 survivors refuted.

**H3 missed: the record.** The mark H3 fixed before the code edit said the
refined gate read 1,187 right, 0 wrong, 163 refused inside and that 0 refuted
survivors were right on the query; the probe paragraph carried the same two
arithmetic slips. Measured, the 4 gained and 4 lost right answers cancel
(1,183 right, 167 refused) and 8 of the 17 refuted survivors were right. The
mark stays as pre-registered and is recorded as **missed**; nothing above
revises it.

**What the measurement is a window on.** The most obvious oracle-free way to
refuse a wrong-but-fitting hypothesis is to use what every demonstration
keeps. This round tests that shortcut and measures its limit. When an
invariant is accidental — true on the examples by chance, as shape on square
`chain4` demonstrations — a wrong hypothesis that keeps it is indicted while
the true rule that breaks it is removed. Invariants are safe only when the
rule class *guarantees* them, which is what the existing invariant reading in
`read_task` uses to skip operators; an invariant merely observed on the
demonstrations is a good reason to **ask a question** about a candidate, not a
proof to refuse it without one. That is the same lesson as §22 from the other
side: the frame probe and the asking fields work because a reply can
contradict a hypothesis; the invariants alone cannot stand in for that reply.

**Checks and records.** Focused tests pass **104**: 72 across six colour, ARC
and wiring files (`test_colour_induction.py` 29, `test_arc_agi.py` 6,
`test_colour_conversation.py` 11, `test_colour_conversation_full.py` 8,
`test_colour_route.py` 10, `test_wiring_round.py` 8) and 32 across the three
ask files. Changed modules have 0 float sites and 0 certain float divisions;
`source_material/` is unchanged; no label, calibration gate G1–G3, iron catch
test or hold changed; no held check ran and no Lean claim is made. The stored
report is fresh with digest
`7017dc6521c28bdabdcf4c9438717f94259c08bd6fc0b212eafdd896bc8f5ce5`; ARC G6
and `arc_relation_graph.py` G6 stay 10 right, 0 wrong, 40 refused; the stored
Phase 486 `colour_route` and Phase 487 `colour_conversation_full` reports are
not retaken and stay as the records of their rounds.

## 24. Rule induction: how far the declared asking continuation lifts coverage over the refused in-vocabulary queries (Phase 501)

*Added 24 December 2026 (Phase 501). Written before any code edit and before
any wider solver run.*

**The row and the hold-out.** `WORK.yaml` row `rule-induction` (`STATUS.md`
§2.1 item 9). This round takes the asking question left by §19–§22: how far
the declared asking continuation — local probes, the shipped ask and the
readable frame probe — lifts coverage over the refused in-vocabulary
synthetic queries, and at what ask cost. No fresh held-out ARC set is in the
tree. The 50 stored tasks were seen in Phase 178 and again in Phases 312 and
480–500, so every figure here is a **development measurement on seen tasks**,
not a held-out result, and no held-out claim is made.

**What the round tests.** The round measures the declared asking continuation
on every in-vocabulary synthetic query that the shipped gate refuses as
`ambiguous` or `unread` (the askable refusals), with the task's own true rule
as oracle, and measures each stage alone on the same set as a control. It
ships nothing: no solver rule, no ask function, no task family, no set count,
no label and no shipped operator changes; `FITTED` stays 9 families,
`operators()` 35, `chain_steps()` 11, `CANDIDATE_FITTED` and
`CANDIDATE_SMALL` stay out of `FITTED`, and the shipped solver, its ask
machinery and its report tallies stay exactly as Phase 500.

The round request names 148 refused in-vocabulary queries. Measured, 167
in-vocabulary queries are refused: **147 askable** (`unread` 24, `ambiguous`
123) and 20 governed (`untested` 15, `unsolved` 5) for which no ask is
declared. The stored `statuses` over all 1,800 queries sum to 24 + 124 = 148
only when the 1 out-of-vocabulary `ambiguous` query is counted with the 24
in-vocabulary unread queries. This round measures the 147 in-vocabulary
askable refusals; the 20 governed refusals stay refused.

**The declared continuation, fixed now.** On each askable query, in this
fixed order, each stage on the demonstrations so far (a grid reply is added
as a new demonstration):

1. local probes: `ci.local_rule_ask_loop(demos, qx, rule, max_asks=12)`;
2. if not answered, the shipped ask: `ci.ask_loop(demos, qx, rule,
   max_asks=3)`;
3. if still not answered, the readable frame probe:
   `ci.frame_ask_loop(demos, qx, rule, max_asks=3)`.

The need is `more_local` when stage 1 answers, `shipped_after_local` when
stage 2 answers, `frame_after_local` when stage 3 answers, and `still_refused`
otherwise.

**What is changed.** In `reasoning/colour_induction_study.py` and the
records, and nothing else:

1. `colour_induction_study.ask_coverage()` measures the declared continuation
   and the three standalone controls, and `compute()` records it in the
   stored report under `ask_coverage`:
   * it reads all 1,350 in-vocabulary synthetic queries once with the shipped
     `ci.read_task(pairs, qx)` and counts the baseline `verdict` statuses; the
     askable set is the queries whose shipped status is `ambiguous` or
     `unread`;
   * for each askable query it runs the fixed three-stage chain above,
     recording `family`, `demos`, `query`, `seed`, `start_status`, `need`,
     `local_asks`, `shipped_asks`, `frame_asks`, `status`, `grade` (`right`,
     `wrong` or `refused`) and `survivors` (the final survivor names);
   * on the same askable set it measures each stage alone from the original
     demonstrations: local probes at `max_asks=12`, shipped ask at
     `max_asks=3`, readable frame probe at `max_asks=3`, each with `right`,
     `wrong`, `refused` and `asks`;
   * the block holds `family`, `shipped: false`, `max_local_asks` (12),
     `max_shipped_asks` (3), `max_frame_asks` (3), `queries` (the askable
     set), `baseline` (the in-vocabulary statuses), `refused_before`,
     `askable`, `right`, `wrong`, `refused`, `asks`, `local_asks`,
     `shipped_asks`, `frame_asks`, `more_local`, `shipped_after_local`,
     `frame_after_local`, `still_refused`, `by_demos` (per demonstration
     count: `queries`, `right`, `wrong`, `refused`, `asks`, `local_asks`,
     `shipped_asks`, `frame_asks`), `ask_histogram` (queries by total asks),
     `coverage` (`of`, `before` and `after`, each `right`, `wrong`,
     `refused` over the 1,350 in-vocabulary queries), `stages` (the three
     standalone controls) and `list` (the per-query rows);
   * `ask_coverage` is exported in `colour_induction_study.py`'s `__all__`.
2. no solver rule, no ask function, no pool, no task family, no set count, no
   label and no shipped operator is changed; `IN_VOCAB` stays 15 families
   (1,350 queries) and `OUT_VOCAB` stays 5 families (450 queries).

**Probes (disclosed).** Before this study was written I probed the planned
measurement with the declared machinery. The shipped baseline over the 1,350
in-vocabulary queries is **1,183 answered, 24 unread, 123 ambiguous, 15
untested, 5 unsolved** (167 refused); the askable set is **147** (24 unread,
123 ambiguous). The declared continuation answers **137 right, 0 wrong, 10
still refused, in 156 asks** (10 local, 146 shipped, 0 frame): `more_local`
5, `shipped_after_local` 132, `frame_after_local` 0, `still_refused` 10. The
in-vocabulary coverage rises from 1,183 right, 0 wrong, 167 refused to
**1,320 right, 0 wrong, 30 refused** of 1,350 (137 more right, 137 fewer
refused). By demonstrations: at two, 94 askable, 87 right, 0 wrong, 7 refused,
103 asks (9 local, 94 shipped); at three, 34 askable, 33 right, 0 wrong, 1
refused, 34 asks (1 local, 33 shipped); at four, 19 askable, 17 right, 0
wrong, 2 refused, 19 asks (0 local, 19 shipped). By total asks per query:
140 queries take 1 ask, 5 take 2 asks (`mirror_h` 2/24, `recolour_by_size`
2/14 with 1 local and 1 shipped, `count_bar` 2/5, 2/8 and 2/27), and 2 take 3
asks (`gravity_down` 2/11 and `complete_h` 2/25, both 3 local asks); the
maximum is 3 asks per query. The 5 `more_local` queries are `gravity_down`
2/11 (seed 2011, 3 asks), `complete_h` 2/0 (2000, 1), `complete_h` 2/7
(2007, 1), `complete_h` 2/25 (2025, 3) and `complete_h` 3/4 (3004, 1). The 10
still-refused queries are all `count_bar` ambiguous at baseline: two
demonstrations queries 1, 5, 13, 19, 23, 26 and 29; three demonstrations query
19; four demonstrations queries 20 and 28. Nine end `unsolved` with 0
survivors and one (`count_bar` 2/29, seed 2029) stays `ambiguous` with 27
survivors. Each stage alone on the 147: local probes give **5 right, 0 wrong,
142 refused, 10 asks**; the shipped ask gives **137 right, 0 wrong, 10
refused, 151 asks**; the readable frame probe gives **0 right, 0 wrong, 147
refused, 0 asks**. The combined chain answers the same 137 right queries as
the shipped ask alone (the shipped ask alone matches the stored live ask
loop figure of 137 right, 0 wrong, 151 asks) and costs 5 more asks (156
against 151): the local probes spend 10 local asks on 5 queries the shipped
ask also answers and cut the shipped asks from 151 to 146. The frame probe
asks 0 because no local-rule candidate survivor reaches an ambiguous state on
these 147. So the expected outcome is that the continuation is measured and
**not shipped**, and the shipped tallies stay as Phase 500.

**The marks, fixed now.**

| mark | what is measured | met when |
|---|---|---|
| **H1** | the instrument `ask_coverage()` and `compute()` in `reasoning/colour_induction_study.py` | `ask_coverage` is exported in `__all__` and recorded in the stored report under `ask_coverage`; it reads the 1,350 in-vocabulary queries once with the shipped `read_task`, selects the queries whose shipped status is `ambiguous` or `unread`, runs the fixed chain local (`max_asks=12`), then shipped (`max_asks=3`), then frame (`max_asks=3`) on the demonstrations so far, measures each stage alone from the original demonstrations on the same set, records the per-query and total fields declared above, and reports `shipped: false`; `reasoning/colour_induction.py` is unchanged, `FITTED` stays 9 families, `operators()` 35, `chain_steps()` 11, `CANDIDATE_FITTED` and `CANDIDATE_SMALL` stay out of `FITTED`, and the focused tests hold (`test_colour_induction.py` 30 tests) |
| **H2** | the baseline and the askable set | over the 1,350 in-vocabulary synthetic queries the shipped statuses are **answered 1,183, unread 24, ambiguous 123, untested 15, unsolved 5**; refused 167; the askable set is **147** (24 unread, 123 ambiguous); the 20 governed refusals (15 untested, 5 unsolved) are not asked; the block records `queries` 147, `refused_before` 167 and `askable` 147; the request's 148 is the 24 unread and 124 ambiguous over both sets, the extra ambiguous being out of vocabulary |
| **H3** | the declared continuation and the coverage lift | the continuation answers **137 right, 0 wrong, 10 still refused, in 156 asks** (10 local, 146 shipped, 0 frame); `more_local` 5, `shipped_after_local` 132, `frame_after_local` 0, `still_refused` 10; the in-vocabulary coverage moves from 1,183 right, 0 wrong, 167 refused to **1,320 right, 0 wrong, 30 refused** of 1,350; by demonstrations: two 94 askable, 87 right, 0 wrong, 7 refused, 103 asks (9 local, 94 shipped); three 34 askable, 33 right, 0 wrong, 1 refused, 34 asks (1 local, 33 shipped); four 19 askable, 17 right, 0 wrong, 2 refused, 19 asks (0 local, 19 shipped); `ask_histogram` is 1 ask 140, 2 asks 5, 3 asks 2, and the maximum is 3 asks per query |
| **H4** | the stage controls, the per-query details and the shipped no-regression | each stage alone on the 147: local **5 right, 0 wrong, 142 refused, 10 asks**; shipped ask **137 right, 0 wrong, 10 refused, 151 asks**; frame **0 right, 0 wrong, 147 refused, 0 asks**; the chain answers the same 137 right queries as the shipped ask alone in 5 more asks (156 against 151), the local probes spending 10 local asks and cutting shipped asks from 151 to 146; the 5 `more_local` queries are `gravity_down` 2/11 (seed 2011, 3 asks), `complete_h` 2/0 (2000, 1), `complete_h` 2/7 (2007, 1), `complete_h` 2/25 (2025, 3) and `complete_h` 3/4 (3004, 1); the 5 two-ask queries are `mirror_h` 2/24, `recolour_by_size` 2/14 (1 local and 1 shipped), `count_bar` 2/5, 2/8 and 2/27; the 10 still refused are all `count_bar` ambiguous baseline (`2/1`, `2/5`, `2/13`, `2/19`, `2/23`, `2/26`, `2/29`, `3/19`, `4/20`, `4/28`), 9 ending `unsolved` with 0 survivors and `count_bar` 2/29 (seed 2029) `ambiguous` with 27 survivors; frame asks 0 because no local-rule candidate survivor reaches an ambiguous state on these 147; no ask function changes; the shipped figures stay exactly as Phase 500: stored ARC 10 right, 0 wrong, 40 refused; in vocabulary 1,183 right, 0 wrong, 167 refused of 1,350 (three demonstrations 414 of 450, 92.00 %); outside 450 queries 0 right, 0 wrong, 450 refused; binary 200 of 200 both; span rule 90 prevented and 15 cost; first take 2 wrong; eager 19 wrong inside and 91 outside; invariant skipped 641,709 with 0 verdicts changed; chain 544 queries, 324,038 tried, 0 bounded, 64 states at most, 180 survivors; live ask loop 137 right, 0 wrong, 151 asks; live Phase 487 conversation 1,320 right, 0 wrong, 30 refused; report 11 of 12 marks with only L missed; the §19–§23 blocks unchanged |
| **H5** | the stored report, test, records and docs | `reasoning/_data/colour_induction_study.json` is retaken by its own writer (`python3 -m glm_universal.tools colour-induction --write`) and fresh, with an `ask_coverage` block carrying the figures above; §3 and §10–§23 stay as written; the ARC G6 tally stays 10 right, 0 wrong, 40 refused and `colour_conversation.py`'s `EXPECTED_PHASE_481` and the test pins need no restatement; `test_colour_induction.py` gains one test (30 tests) and focused tests pass **105** (73 across six colour, ARC and wiring files and 32 across the three ask files); vocabulary counts, tests and docs carry dated notes |
| **E1** | the hold-still checks | 0 float sites and 0 certain float divisions in the changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim |

### 24.1 Measured (24 December 2026, after the code edit and the retake)

| mark | measured | outcome |
|---|---|---|
| **H1** | `ask_coverage` in `colour_induction_study.py`'s `__all__` and recorded in the stored report under `ask_coverage`; it reads the 1,350 in-vocabulary queries once with the shipped `read_task`, selects the queries whose shipped status is `ambiguous` or `unread` (147), runs the fixed chain local (`local_rule_ask_loop`, `max_asks=12`), then shipped (`ask_loop`, `max_asks=3`), then frame (`frame_ask_loop`, `max_asks=3`) on the demonstrations so far, measures each stage alone from the original demonstrations on the same set, records the per-query and total fields declared above, and reports `shipped: false`; `reasoning/colour_induction.py` is unchanged, `FITTED` 9 families, `operators()` 35, `chain_steps()` 11, `CANDIDATE_FITTED` and `CANDIDATE_SMALL` out of `FITTED`; `test_colour_induction.py` holds 30 tests | met |
| **H2** | over the 1,350 in-vocabulary synthetic queries the shipped statuses are **answered 1,183, unread 24, ambiguous 123, untested 15, unsolved 5**; refused 167; the askable set is **147** (24 unread, 123 ambiguous); the 20 governed refusals (15 untested, 5 unsolved) are not asked; the block records `queries` 147, `refused_before` 167 and `askable` 147; the request's 148 is 24 unread and 124 ambiguous over both sets, the extra ambiguous query being out of vocabulary | met |
| **H3** | the declared continuation answers **137 right, 0 wrong, 10 still refused, in 156 asks** (10 local, 146 shipped, 0 frame); `more_local` 5, `shipped_after_local` 132, `frame_after_local` 0, `still_refused` 10; in-vocabulary coverage moves from 1,183 right, 0 wrong, 167 refused to **1,320 right, 0 wrong, 30 refused** of 1,350; by demonstrations: two 94 askable, 87 right, 0 wrong, 7 refused, 103 asks (9 local, 94 shipped); three 34 askable, 33 right, 0 wrong, 1 refused, 34 asks (1 local, 33 shipped); four 19 askable, 17 right, 0 wrong, 2 refused, 19 asks (0 local, 19 shipped); `ask_histogram` 1 ask 140, 2 asks 5, 3 asks 2; maximum 3 asks per query | met |
| **H4** | each stage alone on the 147: local **5 right, 0 wrong, 142 refused, 10 asks**; shipped ask **137 right, 0 wrong, 10 refused, 151 asks**; frame **0 right, 0 wrong, 147 refused, 0 asks**; the chain answers the same 137 right queries as the shipped ask alone in 5 more asks (156 against 151), the local probes spending 10 local asks and cutting shipped asks from 151 to 146; the 5 `more_local` queries are `gravity_down` 2/11 (seed 2011, 3 asks), `complete_h` 2/0 (2000, 1), `complete_h` 2/7 (2007, 1), `complete_h` 2/25 (2025, 3) and `complete_h` 3/4 (3004, 1); the 5 two-ask queries are `mirror_h` 2/24, `recolour_by_size` 2/14 (1 local and 1 shipped), `count_bar` 2/5, 2/8 and 2/27; the 10 still refused are all `count_bar` ambiguous baseline (`2/1`, `2/5`, `2/13`, `2/19`, `2/23`, `2/26`, `2/29`, `3/19`, `4/20`, `4/28`), 9 ending `unsolved` with 0 survivors and `count_bar` 2/29 (seed 2029) `ambiguous` with 27 survivors; frame asks 0 because no local-rule candidate survivor reaches an ambiguous state on these 147; no ask function changes; the shipped figures stay exactly as Phase 500: stored ARC 10 right, 0 wrong, 40 refused; in vocabulary 1,183 right, 0 wrong, 167 refused of 1,350 (414 of 450 at three demonstrations, 92.00 %); outside 0 right, 0 wrong, 450 refused of 450; binary 200 of 200 both; span 90 prevented and 15 cost; first take 2 wrong; eager 19 wrong inside and 91 outside; invariant skipped 641,709 with 0 verdicts changed; chain 544 queries, 324,038 tried, 0 bounded, 64 states at most, 180 survivors; live ask loop 137 right, 0 wrong, 151 asks; live Phase 487 conversation 1,320 right, 0 wrong, 30 refused; report 11 of 12 marks with only L missed; the §19–§23 blocks unchanged | met |
| **H5** | the stored report is retaken by its own writer and fresh (`source_digest 3a0217711da9ce25ac896f6a572dea038c6b5ee436a519c6527bc37f05875751`), with an `ask_coverage` block carrying the figures above; §3 and §10–§23 stay as written; ARC G6 stays 10 right, 0 wrong, 40 refused and `colour_conversation.py`'s `EXPECTED_PHASE_481` and the test pins need no restatement; `test_colour_induction.py` gains one test (30 tests) and focused tests pass **105** (73 across six colour, ARC and wiring files and 32 across the three ask files); vocabulary counts, tests and docs carry dated notes | met |
| **E1** | 0 float sites and 0 certain float divisions in the changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim | met |

**6 of 6 marks met: H1–H5 and E1.** The Phase 501 round measures the
**declared asking continuation** — local probes (`local_rule_ask_loop`,
`max_asks=12`), the shipped ask (`ask_loop`, `max_asks=3`) and the readable
frame probe (`frame_ask_loop`, `max_asks=3`) — on every in-vocabulary
synthetic query the shipped gate refuses as `ambiguous` or `unread`, and
ships nothing: `reasoning/colour_induction.py` is unchanged, `FITTED` stays 9
families, `operators()` 35, `chain_steps()` 11, and every shipped tally stays
as Phase 500. The round request names 148 refused in-vocabulary queries;
measured, 167 in-vocabulary queries are refused: **147 askable** (24 unread,
123 ambiguous) and 20 governed (15 untested, 5 unsolved) with no ask. The
extra count to 148 is the 1 out-of-vocabulary ambiguous query added to the 24
in-vocabulary unread queries in the whole-set status figure. The instrument
is `colour_induction_study.ask_coverage()`, recorded under `ask_coverage`
(`shipped: false`).

The continuation answers **137 right, 0 wrong, 10 still refused, in 156 asks**
(10 local, 146 shipped, 0 frame): `more_local` 5, `shipped_after_local` 132,
`frame_after_local` 0 and `still_refused` 10. The in-vocabulary coverage
rises from **1,183 right, 0 wrong, 167 refused to 1,320 right, 0 wrong, 30
refused** of 1,350 (137 more right, 137 fewer refused; 97.78 % right). By
demonstrations: at two, 94 askable, 87 right, 0 wrong, 7 refused, 103 asks (9
local, 94 shipped); at three, 34 askable, 33 right, 0 wrong, 1 refused, 34
asks (1 local, 33 shipped); at four, 19 askable, 17 right, 0 wrong, 2
refused, 19 asks (0 local, 19 shipped). By total asks per query, 140 queries
take 1 ask, 5 take 2 asks and 2 take 3 asks; the maximum is 3 asks per query.
The 5 `more_local` queries are `gravity_down` 2/11 (seed 2011, 3 asks) and
`complete_h` 2/0 (2000, 1), 2/7 (2007, 1), 2/25 (2025, 3), 3/4 (3004, 1); the
5 two-ask queries are `mirror_h` 2/24, `recolour_by_size` 2/14 (1 local and 1
shipped), `count_bar` 2/5, `2/8` and `2/27`. The 10 still refused are all
`count_bar` ambiguous baseline (`2/1`, `2/5`, `2/13`, `2/19`, `2/23`, `2/26`,
`2/29`, `3/19`, `4/20`, `4/28`): 9 end `unsolved` with 0 survivors and
`count_bar` 2/29 (seed 2029) stays `ambiguous` with 27 survivors.

Each stage alone on the 147 is the control: local probes give **5 right, 0
wrong, 142 refused, 10 asks**; the shipped ask gives **137 right, 0 wrong, 10
refused, 151 asks**; the readable frame probe gives **0 right, 0 wrong, 147
refused, 0 asks**. So the shipped ask alone recovers the same 137 right
queries as the full chain (it matches the stored live ask loop figure of 137
right, 0 wrong, 151 asks), and the chain costs 5 more asks (156 against 151):
the local probes answer 5 queries the shipped ask also answers, spend 10
local asks and cut the shipped asks from 151 to 146. The frame probe asks 0
because no local-rule candidate survivor reaches an ambiguous state on these
147. The 20 governed refusals (`untested` 15, `unsolved` 5) stay refused.

**What the measurement is a window on.** Asking lifts in-vocabulary coverage
to 1,320 of 1,350 (97.78 %) with 0 wrong, at 156 asks and at most 3 per
query; every askable refusal is answered within the declared budgets except
10 `count_bar` ambiguities, which stay refused after a true reply. The
control is the finding: on the refused in-vocabulary set the shipped ask
alone already lifts the same 137 queries in 151 asks, so the local probes add
10 asks and no coverage, and the readable frame probe adds 0 asks and no
coverage because the local-rule candidate only fits queries the shipped gate
already answers. Asking is bounded and sound, and the remaining headroom is
not in asking order but in the 10 `count_bar` questions a true reply does not
settle, and in the 20 governed refusals with no ask at all.

**Checks and records.** Focused tests pass **105**: 73 across six colour, ARC
and wiring files (`test_colour_induction.py` 30, `test_arc_agi.py` 6,
`test_colour_conversation.py` 11, `test_colour_conversation_full.py` 8,
`test_colour_route.py` 10, `test_wiring_round.py` 8) and 32 across the three
ask files. Changed modules have 0 float sites and 0 certain float divisions;
`source_material/` is unchanged; no label, calibration gate G1–G3, iron catch
test or hold changed; no held check ran and no Lean claim is made. The stored
report is fresh with digest
`3a0217711da9ce25ac896f6a572dea038c6b5ee436a519c6527bc37f05875751`; ARC G6
and `arc_relation_graph.py` G6 stay 10 right, 0 wrong, 40 refused; the stored
Phase 486 `colour_route` and Phase 487 `colour_conversation_full` reports are
not retaken and stay as the records of their rounds.

## 25. Rule induction: why a true reply still leaves the 10 `count_bar` refusals, and a count-probe ordering that settles them (Phase 502)

*Added 24 December 2026 (Phase 502). Written before any code edit and before
any wider solver run.*

**The row and the hold-out.** `WORK.yaml` row `rule-induction` (`STATUS.md`
§2.1 item 9). This round takes the open question left by §24: why a true
reply still leaves the 10 `count_bar` in-vocabulary refusals `unsolved` or
`ambiguous`, and whether another declared probe or ask ordering can settle
them. No fresh held-out ARC set is in the tree. The 50 stored tasks were seen
in Phase 178 and again in Phases 312 and 480–501, so every figure here is a
**development measurement on seen tasks**, not a held-out result, and no
held-out claim is made.

**What the round tests.** The round first diagnoses the 10 refusals of §24
with the shipped machinery: the chosen probe from `candidate_pool` or
`fallback_pool`, its colours, the true reply, how many survivors predict that
reply, and the verdict after it. It then declares one new probe pool and one
new ask ordering and measures them with the task's own true rule as oracle on
the 10, with the 147 askable in-vocabulary queries as control. It ships
nothing: `ask_choice`, `ask_loop`, `ask_text`, `candidate_pool`,
`fallback_pool` and `FITTED` stay as Phase 501, the new probe and loop are a
candidate measured in the study, and every shipped tally is unchanged.

**The declared probe and ordering, fixed now.** In
`reasoning/colour_induction.py`:

1. `count_probe_pool(pairs, query, bg=None)` returns the declared count
   probes in fixed order. Let `c` be the first non-background colour of the
   query in reading order; when the query has no non-background cell the pool
   is `[]`. The grids are 3x3 of the background with cells of colour `c` at
   three fixed position sets, in this order:
   1. `(0,0), (0,1), (2,2)` — 2 objects, 3 cells (one adjacent pair and one
      separate cell);
   2. `(0,0), (0,2), (2,2)` — 3 objects, 3 cells (pairwise non-adjacent);
   3. `(0,0), (0,2)` — 2 objects, 2 cells (non-adjacent).
   The query, a demonstration input and a repeat grid are skipped.
2. `count_ask_choice(pairs, query, reading=None, bg=None)` reads with the
   shipped `read_task(pairs, query)` when `reading` is `None`, and applies the
   Phase 483 choice rule `_pick_choice` to the declared candidate list
   **`count_probe_pool(pairs, query, bg) + candidate_pool(pairs, query, bg) +
   fallback_pool(pairs, query, bg)`**: the new count probes come first in the
   pool order, the existing pools follow, and the existing ranking key of
   `_pick_choice` picks the grid (pool order breaks ties). It returns
   `dict(chosen, input=x, survivors=len(surv))` or `None`, the shape
   `ask_choice` returns.
3. `count_ask_loop(pairs, query, oracle, max_asks=3)` follows the rules of
   `ask_loop` while the verdict is `ambiguous` or `unread`: it asks
   `count_ask_choice`, adds a grid reply as a new demonstration and reads
   afresh; a no-output reply keeps only the survivors that also give no
   output on the probe and adds no demonstration; when no choice is left it
   sets `no_input` and stops; up to `max_asks` asks. It returns `status`,
   `answer`, `asks`, `no_input`, `survivors` and `demonstrations`.

In `reasoning/colour_induction_study.py`:

4. `count_bar_ask()` measures the diagnosis and the new candidate and
   `compute()` records it in the stored report under `count_bar_ask`:
   * it reads all 1,350 in-vocabulary queries with the shipped `read_task`
     and tallies the baseline statuses; for each query whose baseline status
     is `ambiguous` or `unread` (147) it runs the shipped
     `ci.ask_loop(pairs, qx, rule, max_asks=3)` and tallies the old result;
     the queries not answered by the shipped ask are the refused set;
   * for each refused query it records `family`, `demos`, `query`, `seed`,
     `old_status`, `old_asks` (each `input`, `reply`, `before`, `after`,
     `status`), `old_survivors`, `old_no_input`, the first shipped choice
     (`first_pool`, `first_input`, `first_reply`, `first_probe_colours`,
     `query_colours`, `first_predicting` = how many survivors predict the
     first true reply on the first probe, `first_after` = verdict status
     after the first shipped ask, `first_after_survivors`), and the new
     candidate's asks, status, grade and survivors;
   * the block holds `queries` (1,350), `baseline`, `askable` (147),
     `refused` (the refused set, its count and its per-query rows), `old`
     (the shipped ask over the 147 and its refused set), `new` (the
     `count_ask_loop` over the 147: `right`, `wrong`, `refused`, `asks`,
     `by_demos`, `ask_histogram`, the two-ask rows, and over the refused set
     its `right`, `wrong`, `refused`, `asks`), `coverage` (`of`, `before`
     and `after`, each `right`, `wrong`, `refused` over the 1,350
     in-vocabulary queries), `family` and `shipped: false`;
   * `count_bar_ask` is exported in `colour_induction_study.py`'s `__all__`.
5. no shipped ask function, pool, solver rule, task family, set count, label
   or operator changes; `IN_VOCAB` stays 15 families (1,350 queries) and
   `OUT_VOCAB` stays 5 families (450 queries).

**Probes (disclosed).** Before this study was written I probed the diagnosis
and the new probe with the declared machinery. The refused set is exactly the
10 of §24: `count_bar` 2/1 (seed 2001), 2/5 (2005), 2/13 (2013), 2/19
(2019), 2/23 (2023), 2/26 (2026), 2/29 (2029), 3/19 (3019), 4/20 (4020) and
4/28 (4028). The shipped `ask_loop` over the 147 askable queries gives **137
right, 0 wrong, 10 refused, 151 asks**; over the 10 it gives **0 right, 0
wrong, 10 refused, 11 asks**, ending 9 `unsolved` with 0 survivors and 1
(`count_bar` 2/29) `ambiguous` with 27 survivors and `no_input` true. On 8 of
the 9 `unsolved` queries the first chosen probe holds colour 1 (the
blank-grid mark), alone or with the query colour: 2/1 (`10000/00303/...`,
colours `[1, 3]`, reply `333`), 2/13 (`10000/...`, colours `[1]`, reply
`6`), 2/19 (`1000/...`, colours `[1]`, reply `3`), 2/23 (`100000/.../000900`,
colours `[1, 9]`, reply `99`), 2/26 (`1000/...`, colours `[1]`, reply `2`),
3/19 (`1000/...`, colours `[1]`, reply `2`), 4/20 (`10000/.../30003`,
colours `[1, 3]`, reply `333`) and 4/28 (`10030/.../00030/...`, colours
`[1, 3]`, reply `333`); **0 survivors predict the true reply on that probe**,
so after adding the reply 0 survivors fit and the verdict is `unsolved`. On
`count_bar` 2/5 the first probe is the query with one cell removed
(`00000/00000/55000/...`, colours `[5]`, reply `5`), which leaves 26
survivors `ambiguous`; the second probe is the blank-grid mark
(`10000/...`, colours `[1]`, reply `5`), which 0 survivors predict, leaving
0 survivors `unsolved`. On `count_bar` 2/29 the first probe is fallback F1
(`880000/...`, colours `[8]`, reply `8`), which 27 survivors predict; it
leaves 27 survivors `ambiguous` and no choice left (`no_input` true).

The declared count-probe pool on `count_bar` 2/1 is `330/000/003`,
`303/000/003`, `303/000/000`; it is `[]` for an all-background query, and a
query equal to the first probe skips it (pool `303/000/003`, `303/000/000`).
With the count probes ahead of the existing pools and the Phase 483 choice
rule, the new `count_ask_loop` answers **all 10 right, 0 wrong, 0 refused, in
10 asks (1 ask each)**: 2/1 `303/000/000` reply `33` (56 survivors); 2/5
fallback F1 `55000/00000/...` reply `5` (25); 2/13 `606/000/006` reply `666`
(52); 2/19 fallback F1 `3300/0000/...` reply `3` (29); 2/23 `909/000/000`
reply `99` (27); 2/26 `202/000/002` reply `222` (52); 2/29 `808/000/008`
reply `888` (52); 3/19 `220/000/002` reply `22` (25); 4/20 `303/000/000`
reply `33` (56); 4/28 `303/000/003` reply `333` (52). On the 147 askable
in-vocabulary queries the new loop gives **147 right, 0 wrong, 0 refused, in
149 asks**: at two demonstrations 94 right in 96 asks, at three 34 right in
34 asks, at four 19 right in 19 asks; 145 queries take 1 ask and 2 take 2
asks (`count_bar` 2/8 and 2/27). The in-vocabulary coverage rises from 1,183
right, 0 wrong, 167 refused to **1,330 right, 0 wrong, 20 refused** of 1,350
(only the 20 governed refusals, 15 `untested` and 5 `unsolved`, remain). So
the expected outcome is that the diagnosis and the new probe are measured
and **not shipped**, and the shipped tallies stay as Phase 501.

**The marks, fixed now.**

| mark | what is measured | met when |
|---|---|---|
| **H1** | the probe, the choice and the loop in `reasoning/colour_induction.py` | `count_probe_pool`, `count_ask_choice` and `count_ask_loop` are in `__all__`; `count_probe_pool(pairs, query, bg=None)` uses the first non-background colour in reading order and gives 3x3 background grids with cells at `(0,0),(0,1),(2,2)` then `(0,0),(0,2),(2,2)` then `(0,0),(0,2)`, skipping the query, demonstration inputs and repeats, and `[]` when the query has no non-background cell; `count_ask_choice(pairs, query, reading=None, bg=None)` applies `_pick_choice` to `count_probe_pool + candidate_pool + fallback_pool` and returns the `ask_choice` shape or `None`; `count_ask_loop(pairs, query, oracle, max_asks=3)` follows `ask_loop`'s rules with `count_ask_choice`; `ask_choice`, `ask_loop`, `ask_text`, `candidate_pool`, `fallback_pool`, `FITTED` (9 families), `operators()` (35) and `chain_steps()` (11) are unchanged and `CANDIDATE_FITTED`/`CANDIDATE_SMALL` stay out of `FITTED`; `test_colour_induction.py` holds 31 tests |
| **H2** | the controls for the new probe and loop | `count_probe_pool` on `count_bar` 2/1 (seed 2001) gives `330/000/003`, `303/000/003`, `303/000/000`; an all-background query gives `[]`; a query equal to the first probe skips it (pool `303/000/003`, `303/000/000`); `count_ask_choice` returns the choice dict with `input` and `survivors` and `None` when no survivor is present; `count_ask_loop` on `count_bar` 2/1 answers right in 1 ask with input `303/000/000`, reply `33` and 56 survivors; at `max_asks=0` it stays `ambiguous` with 0 asks; a no-output oracle on the first probe adds no demonstration and keeps only survivors with no output; when the count probes do not decide, the choice falls back to the existing pools (`count_bar` 2/5 and 2/19 use fallback F1 in 1 ask); the shipped `ask_loop` on `count_bar` 2/1 still ends `unsolved` in 1 ask |
| **H3** | the diagnosis of the 10 refused queries | the refused set is exactly the 10 `count_bar` queries `2/1`, `2/5`, `2/13`, `2/19`, `2/23`, `2/26`, `2/29`, `3/19`, `4/20`, `4/28` (seeds 2001, 2005, 2013, 2019, 2023, 2026, 2029, 3019, 4020, 4028); the shipped `ask_loop` over the 10 gives 0 right, 0 wrong, 10 refused, 11 asks, ending 9 `unsolved` with 0 survivors and `count_bar` 2/29 `ambiguous` with 27 survivors and `no_input` true; 8 of the 9 `unsolved` queries end `unsolved` on the first ask, the chosen probe holds colour 1 not in the query alone or with the query colour, and 0 survivors predict the true reply on it (per-query rows in the block); `count_bar` 2/5 takes 2 asks: the first probe (colours `[5]`, reply `5`) leaves 26 survivors `ambiguous` and the second (colour `[1]`, reply `5`) leaves 0 survivors `unsolved`; `count_bar` 2/29 takes 1 ask from fallback F1 (colours `[8]`, reply `8`) and leaves 27 survivors `ambiguous` with `no_input` true |
| **H4** | the new probe and ask ordering, and the shipped no-regression | on the 10 the new `count_ask_loop` answers **10 right, 0 wrong, 0 refused, in 10 asks** (1 ask each), with the inputs, replies and survivors listed in the probe paragraph; on the 147 askable in-vocabulary queries it gives **147 right, 0 wrong, 0 refused, in 149 asks**: at two 94 right in 96 asks, at three 34 right in 34 asks, at four 19 right in 19 asks; 145 queries take 1 ask and 2 take 2 asks (`count_bar` 2/8 and 2/27); in-vocabulary coverage rises from 1,183 right, 0 wrong, 167 refused to **1,330 right, 0 wrong, 20 refused** of 1,350 (the 15 `untested` and 5 `unsolved` remain); the shipped ask over the 147 stays 137 right, 0 wrong, 10 refused, 151 asks; nothing is shipped (`shipped: false`); the shipped figures stay exactly as Phase 501: stored ARC 10 right, 0 wrong, 40 refused; in vocabulary 1,183 right, 0 wrong, 167 refused of 1,350 (414 of 450 at three demonstrations, 92.00 %); outside 450 queries 0 right, 0 wrong, 450 refused; binary 200 of 200 both; span 90 prevented and 15 cost; first take 2 wrong; eager 19 wrong inside and 91 outside; invariant skipped 641,709 with 0 verdicts changed; chain 544 queries, 324,038 tried, 0 bounded, 64 states at most, 180 survivors; live ask loop 137 right, 0 wrong, 151 asks; live Phase 487 conversation 1,320 right, 0 wrong, 30 refused; report 11 of 12 marks with only L missed; the §19–§24 blocks unchanged |
| **H5** | the stored report, test, records and docs | `reasoning/_data/colour_induction_study.json` is retaken by its own writer (`python3 -m glm_universal.tools colour-induction --write`) and fresh, with a `count_bar_ask` block carrying the figures above; §3 and §10–§24 stay as written; the ARC G6 tally stays 10 right, 0 wrong, 40 refused and `colour_conversation.py`'s `EXPECTED_PHASE_481` and the test pins need no restatement; `test_colour_induction.py` gains one test (31 tests) and focused tests pass **106** (74 across six colour, ARC and wiring files and 32 across the three ask files); vocabulary counts, tests and docs carry dated notes |
| **E1** | the hold-still checks | 0 float sites and 0 certain float divisions in the changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim |

### 25.1 Measured (Phase 502)

*Measured 24 December 2026. Development measurement on seen tasks; no
held-out claim. All figures are in the stored `count_bar_ask` block of
`reasoning/_data/colour_induction_study.json` (fresh, `source_digest
c50ad8373afdc8f0ab0f5cd95e9647844c8332aa26d09756694e65ddb8de03ff`).*

**Diagnosis of the 10 refusals under the shipped ask.** The refused set is
exactly the 10 `count_bar` queries of §24: `2/1` (seed 2001), `2/5` (2005),
`2/13` (2013), `2/19` (2019), `2/23` (2023), `2/26` (2026), `2/29` (2029),
`3/19` (3019), `4/20` (4020), `4/28` (4028). The shipped `ask_loop` over the
10 gives **0 right, 0 wrong, 10 refused, 11 asks**: 9 `unsolved` with 0
survivors and `count_bar` 2/29 `ambiguous` with 27 survivors and `no_input`
true. On 8 of the 9 `unsolved` queries the first chosen probe holds colour 1
(the blank-grid mark), alone or with the query colour, and **0 survivors
predict the true reply**: `2/1` candidate `10000/00303/00000/00000/00000/00000`
(colours `[1, 3]`, query `[3]`, reply `333`); `2/13` candidate
`10000/00000/00000/00000` (`[1]`, query `[6]`, reply `6`); `2/19` candidate
`1000/0000/0000/0000` (`[1]`, query `[3]`, reply `3`); `2/23` candidate
`100000/000000/000000/000000/000000/000900` (`[1, 9]`, query `[9]`, reply
`99`); `2/26` candidate `1000/0000/0000/0000/0000` (`[1]`, query `[2]`,
reply `2`); `3/19` candidate `1000/0000/0000/0000` (`[2]` query, `[1]` probe,
reply `2`); `4/20` candidate
`10000/00000/00000/00000/00000/30003` (`[1, 3]`, query `[3]`, reply `333`);
`4/28` candidate `10030/00000/00000/00030/00000/00000` (`[1, 3]`, query
`[3]`, reply `333`). Each ends `unsolved` after 1 ask with 0 survivors. On
`2/5` the first probe is candidate `00000/00000/55000/00000/00000` (`[5]`,
query `[5]`, reply `5`), which 26 survivors predict and which leaves 26
survivors `ambiguous`; the second probe is candidate
`10000/00000/00000/00000/00000` (`[1]`, reply `5`), which 0 survivors
predict, ending `unsolved` with 0 survivors after 2 asks. On `2/29` the first
probe is fallback F1 `880000/000000/000000/000000/000000` (`[8]`, query
`[8]`, reply `8`), which 27 survivors predict and which leaves 27 survivors
`ambiguous` with `no_input` true.

**The declared count-probe ordering.** The new `count_ask_loop` answers the
**10 right, 0 wrong, 0 refused, in 10 asks (1 each)**:

| query | new probe | reply | survivors |
|---|---|---|---|
| `2/1` | `303/000/000` | `33` | 56 |
| `2/5` | fallback F1 `55000/00000/00000/00000/00000` | `5` | 25 |
| `2/13` | `606/000/006` | `666` | 52 |
| `2/19` | fallback F1 `3300/0000/0000/0000` | `3` | 29 |
| `2/23` | `909/000/000` | `99` | 27 |
| `2/26` | `202/000/002` | `222` | 52 |
| `2/29` | `808/000/008` | `888` | 52 |
| `3/19` | `220/000/002` | `22` | 25 |
| `4/20` | `303/000/000` | `33` | 56 |
| `4/28` | `303/000/003` | `333` | 52 |

On the 147 askable in-vocabulary queries the new loop gives **147 right, 0
wrong, 0 refused, in 149 asks**: at two demonstrations 94 right in 96 asks,
at three 34 right in 34 asks, at four 19 right in 19 asks; 145 queries take
1 ask and 2 take 2 asks (`count_bar` 2/8 seed 2008 and 2/27 seed 2027). The
shipped ask over the 147 is **137 right, 0 wrong, 10 refused, 151 asks**
(ask histogram 1 ask 143, 2 asks 4). In-vocabulary coverage rises from 1,183
right, 0 wrong, 167 refused to **1,330 right, 0 wrong, 20 refused** of 1,350;
the 20 remaining are the governed refusals (15 `untested`, 5 `unsolved`).
Baseline statuses are unchanged: answered 1,183, unread 24, ambiguous 123,
untested 15, unsolved 5.

**Controls.** `count_probe_pool` on `count_bar` 2/1 gives `330/000/003`,
`303/000/003`, `303/000/000`; an all-background query gives `[]`; a query
equal to the first probe skips it (pool `303/000/003`, `303/000/000`).
`count_ask_choice` on 2/1 returns input `303/000/000`, `survivors` 99,
`separates` true, `splits` 8, `worst_answers` 1, `worst_survivors` 56,
`decides` true; with no survivor it returns `None`. `count_ask_loop` on 2/1
answers right in 1 ask (input `303/000/000`, reply `33`, after 56, 56
survivors, 3 demonstrations); at `max_asks=0` it stays `ambiguous` with 0
asks and 99 survivors; with a no-output oracle on the first probe it adds no
demonstration (2 demonstrations), keeps only survivors with no output (0
here) and ends `unsolved` in 1 ask; the shipped `ask_loop` on 2/1 still ends
`unsolved` in 1 ask. When the count probes do not decide, the choice falls
back to the existing pools (`count_bar` 2/5 and 2/19 use fallback F1 in 1
ask).

**The marks, as measured.** H1–H5 and E1 are **met, 6 of 6**: the three
functions are in `colour_induction.py`'s `__all__` as declared; all controls
pass; the diagnosis and the new probe figures match the pre-registration
exactly; nothing is shipped (`FITTED` 9 families, `operators()` 35,
`chain_steps()` 11, `ask_choice`, `ask_loop`, `ask_text`, `candidate_pool`,
`fallback_pool` unchanged; `CANDIDATE_FITTED`/`CANDIDATE_SMALL` out of
`FITTED`); the stored report is retaken by its own writer and fresh with a
`count_bar_ask` block (`shipped: false`), 11 of 12 report marks (only L
missed), and the §19–§24 blocks are unchanged; `test_colour_induction.py`
holds 31 tests and the focused tests pass **106** (74 across six colour, ARC
and wiring files and 32 across the three ask files); 0 float sites and 0
certain float divisions in the changed modules; `source_material/`
unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against
`55.845`, D-021) or hold changed; no held check run and no Lean claim.
Shipped figures stay as Phase 501: stored ARC 10 right, 0 wrong, 40 refused;
in vocabulary 1,183 right, 0 wrong, 167 refused of 1,350; outside 0 right,
0 wrong, 450 refused of 450; binary 200 of 200; invariant skipped 641,709
with 0 verdicts changed; live ask loop 137 right, 0 wrong, 151 asks; live
Phase 487 conversation 1,320 right, 0 wrong, 30 refused. The count probes
remain a measured candidate, not part of the shipped ask.

## 26. Rule induction: ship the count-probe ask ordering and keep the other measured candidates out (Phase 503)

*Added 24 December 2026 (Phase 503). Written before any code edit and before
any wider solver run.*

**The row and the hold-out.** `WORK.yaml` row `rule-induction` (`STATUS.md`
§2.1 item 9). This round takes the decision left by §18–§25: whether the
measured count-probe ordering of Phase 502, and the other measured
candidates, should ship. No fresh held-out ARC set is in the tree. The 50
stored tasks were seen in Phase 178 and again in Phases 312 and 480–502, so
every figure here is a **development measurement on seen tasks**, not a
held-out result, and no held-out claim is made.

**What the round tests.** The round applies one fixed decision rule to every
measured, unshipped candidate of §18–§25 and records the decision for
each in a new `shipping_decision` block. A candidate that passes the rule
ships into the shipped code; a candidate that fails stays a measured helper
only. The expected outcome, from the probes below, is that the count-probe
ordering of §25 ships and the other six candidates stay out. The round
changes no task family, set count, label, operator, fitted family, chain step,
calibration gate, hold or iron catch test, and no stored `_derived` report is
retaken.

**The decision rule, fixed now.** For each measured candidate of §18–§25, in
its declared measurement set, ship it into the shipped code only if all of
these hold:

1. it adds at least one right answer with 0 wrong answers and loses no right
   answer against the current shipped mechanism on that set; for an ask or
   probe ordering the set is the 147 in-vocabulary askable queries with the
   task's true rule as oracle, and the candidate's total asks on that set are
   no more than the shipped ask's total asks;
2. it needs no candidate family or mechanism that fails clause 1 or is not
   itself shipped;
3. on the 50 stored ARC tasks it changes no right answer and adds no wrong
   answer, and on the 1,800 synthetic queries with the shipped fitted set it
   changes no solver-right answer and adds no wrong answer;
4. it changes no task family, set count, label, operator, `FITTED` family
   count (9), `operators()` count (35), `chain_steps()` count (11),
   calibration gate G1–G3, hold or iron catch test (`55.84` against `55.845`,
   D-021), and the stored reports and §18–§25 measurement blocks stay as
   the record; where a historical block used the old shipped ask, its function
   keeps an explicit legacy control (`count_probes=False`) so the block stays
   unchanged.

Otherwise the candidate stays out of shipped code, and the round records its
measured figures and why.

**The measured candidates, fixed now.** Seven measured candidates are in
scope; the instruments that only measure them (`ask_coverage`,
`local_rule_ask_needs`, `count_bar_ask`) are not candidates.

| id | candidate | phase | measured figures (seen tasks) | expected decision |
|---|---|---|---|---|
| `count_probe_ordering` | single-colour 3x3 count probes ahead of the declared pools | 502 (§25) | on 147 askable in-vocabulary queries: 147 right, 0 wrong, 0 refused, 149 asks against the shipped ask's 137 right, 0 wrong, 10 refused, 151 asks; coverage 1,330 right, 0 wrong, 20 refused of 1,350; on the 1,080-query subset 122 right, 0 wrong, 122 asks against 122 right in 123 asks | **shipped** |
| `local_rule_3x3` | fitted 3x3 local table family `CANDIDATE_FITTED` | 495 (§18) | fits 1 stored task `396d80d7` and answers 0 stored tasks right; with it added in vocabulary 1,152 right, 0 wrong, 198 refused (loses 31 answered queries) | not shipped |
| `local_rule_ask` | unread-neighbourhood local-rule ask (`local_rule_pool`, `local_rule_ask_choice`, `local_rule_ask_loop`) | 496 (§19) | 25 right, 0 wrong, 7 refused, 54 asks over 32 candidate-unread synthetic queries; needs `local_rule_3x3`; over the 147 askable in-vocabulary queries the local stage alone gives 5 right in 10 asks | not shipped |
| `local_rule_small` | fitted structured local-rule class `CANDIDATE_SMALL` | 498 (§21) | fits 0 stored tasks; own fits 20: 5 right, 11 wrong, 4 unread; with it added in vocabulary 1,172 right, 0 wrong, 178 refused (loses 11 answered queries) | not shipped |
| `frame_ask` | readable frame probe (`frame_probe_pool`, `frame_ask_choice`, `frame_ask_loop`) | 499 (§22) | 7 of 7 right, 0 wrong, 29 asks on the 7 candidate-unread queries; needs `local_rule_3x3`; on the 147 askable in-vocabulary queries the frame stage gives 0 right in 0 asks | not shipped |
| `invariant_refute` | demonstration-invariant refutation (`invariant_breaks`, `refute_by_invariant`) | 500 (§23) | with the shipped fitted set: in vocabulary 1,183 right, 0 wrong, 167 refused (unchanged); outside 0 right, 1 wrong, 449 refused (turns one refusal into a wrong answer); 9 changed queries; stored ARC 10 right, 0 wrong, 40 refused; `decision: not_shipped` | not shipped |
| `ask_coverage` | asking continuation: local probes, then shipped ask, then frame probe | 501 (§24) | 137 right, 0 wrong, 10 still refused, 156 asks over the 147 askable in-vocabulary queries against the shipped ask alone at 137 right, 0 wrong, 10 refused, 151 asks; same 137 right in 5 more asks | not shipped |

**What is changed.** In `reasoning/colour_induction.py`,
`reasoning/colour_induction_study.py`, the evaluation live helpers and tests,
and the records, and nothing else:

1. `reasoning/colour_induction.py` ships the count-probe ordering:
   * `ask_choice(pairs, query, reading=None, fallback=True, count_probes=True)`
     with `count_probes=True` (the shipped default) applies `_pick_choice`
     once over the combined pool `count_probe_pool(pairs, query, bg) +
     candidate_pool(pairs, query, bg) + fallback_pool(pairs, query, bg)` when
     `fallback` is true, and over `count_probe_pool + candidate_pool` when
     `fallback` is false, returning the `ask_choice` shape or `None`. This is
     the §25 `count_ask_choice` choice when `fallback` is true.
   * `count_probes=False` is the explicit legacy control and reproduces the
     Phase 484 choice exactly: `_pick_choice` over `candidate_pool`; only when
     that gives no choice and `fallback` is true, `_pick_choice` over
     `fallback_pool`.
   * `ask_text(pairs, query, reading=None, count_probes=True)` and
     `ask_loop(pairs, query, oracle, max_asks=3, fallback=True,
     count_probes=True)` take and pass the same flag; default calls use the
     shipped count-probe ordering, so `tool induce` and the colour question
     use it. `count_ask_choice` and `count_ask_loop` stay exported with their
     §25 behaviour and are controls.
   * `read_task`, `verdict`, `solve`, `FITTED` (9 families), `operators()` (35),
     `chain_steps()` (11), `candidate_pool`, `fallback_pool`,
     `local_rule_pool`/`local_rule_ask_choice`/`local_rule_ask_loop`,
     `frame_probe_pool`/`frame_ask_choice`/`frame_ask_loop`,
     `invariant_breaks`/`refute_by_invariant`, `induce_colour_text` and
     `induce_tool_text` are otherwise unchanged; `CANDIDATE_FITTED` and
     `CANDIDATE_SMALL` stay out of `FITTED`; no other measured candidate is
     shipped.
2. `reasoning/colour_induction_study.py`:
   * adds `shipping_decision(report=None)`, exported in `__all__` and called
     at the end of `compute()` with the other blocks passed in, recorded in
     the stored report under `shipping_decision`. The block holds `rule`
     (the decision rule above), `candidates` 7, `shipped`
     (`["count_probe_ordering"]`), `not_shipped` (the other six ids),
     `decisions` (one row per candidate with `decision`, `why` and its
     measured fields), `shipped_ask` (the default shipped tallies, legacy
     control tallies, by-demonstration counts, ask histogram, the two-ask
     rows, coverage, the 1,080-query subset control, fixed-task rows,
     no-output, `max_asks=0` and `fallback=False` controls, and the cost
     bounds 26 per ask and 78 per query against the legacy 23 and 69), and
     `controls` (`FITTED` 9, `operators()` 35, `chain_steps()` 11,
     `CANDIDATE_FITTED`/`CANDIDATE_SMALL` out of `FITTED`, stored ARC 10
     right, 0 wrong, 40 refused, report marks 11 of 12 with only L missed).
   * `ask_coverage()`, `count_bar_ask()`, `frame_ask()` and
     `local_rule_ask_needs()` pass `count_probes=False` for their historical
     shipped-ask stages and controls, so the §18–§25 stored blocks stay
     exactly as Phase 502 recorded them; their `shipped: false` and decision
     fields stay as the record of those rounds.
3. evaluation live helpers and tests move to the shipped ask where they test
   the live tool or conversation: `colour_conversation.py` updates the fixed
   `mirror_h` 2024 dialogue to input `120/000` and reply `120021/000000` (one
   reply), the `recolour_by_size` 2023 dialogue to input `990/000/009` and
   reply `770/000/001`, the stack reply for that task to `770/000/001`, and
   the live tool checks to the new inputs; its live cost bound and
   `colour_conversation_full.py`'s live cost bound include
   `count_probe_pool` and become 26 candidate grids per ask and 78 per query;
   `colour_route.py`'s fixed tool checks move `mirror_h` 2024 to `120/000`
   and `recolour_by_size` 2023 to `990/000/009`; focused tests that pinned
   the old ask choices on those fixed tasks move to the shipped behaviour
   where they test the live tool, and keep the old stored reports checked as
   the record. The stored `_derived` reports (`colour_ask_report.json`,
   `colour_ask_read_report.json`, `colour_ask_pool_report.json`,
   `colour_conversation_report.json`, `colour_conversation_full_report.json`,
   `colour_route_report.json`) are not retaken and stay as the records of
   Phases 482–487.
4. `test_colour_induction.py` gains one test (32 tests) for §26; focused tests
   pass **107** (75 across six colour, ARC and wiring files and 32 across the
   three ask files). Vocabulary counts, tests and docs carry dated notes.
5. no task family, set count, label, shipped operator, fitted family, chain
   step, calibration gate G1–G3, hold or iron catch test changes; `IN_VOCAB`
   stays 15 families (1,350 queries) and `OUT_VOCAB` stays 5 families (450
   queries).

**Probes (disclosed).** Before this study was written I probed the planned
shipped ask with the §25 machinery in memory. The shipped default equals
`count_ask_loop` on the askable sets: over the 147 in-vocabulary askable
queries it answers **147 right, 0 wrong, 0 refused, 149 asks** (at two
demonstrations 94 right in 96 asks, at three 34 in 34, at four 19 in 19; 145
queries in 1 ask and `count_bar` 2/8 seed 2008 and 2/27 seed 2027 in 2),
against the legacy ask of **137 right, 0 wrong, 10 refused, 151 asks**; over
the 1,080 queries of the 12 families of Phases 481–484 the default answers
**122 right, 0 wrong, in 122 asks** against the legacy 122 right in 123 asks
(`mirror_h` 2024 now right in one ask instead of two). On the fixed tasks:
`mirror_h` 2001 keeps input `100/000` in 1 ask; `mirror_h` 2024 changes from
two asks `100/000`, `120/000` to one ask `120/000` (reply `120021/000000`,
answered right); `recolour_by_size` 2023 changes from `990000/000000/...`
(`_BAR9`) to `990/000/009` (reply `770/000/001`, answered right); and
`recolour_by_size` 2000 keeps the reading input
`000000/090000/900000/000099/999099/000000` in 1 ask; `fallback=False` on
`recolour_by_size` 2023 returns `990/000/009` under the shipped default and
`None` under the legacy control. A live conversation simulation over the
1,350 in-vocabulary queries with the shipped default gives 147 right, 0 wrong,
0 still refused, 149 replies (145 in one reply, 2 in two: `count_bar` 2/8 and
2/27), 149 questions (137 settle, 12 read) all matching the choice, 149
bindings and 149 rewrites, total 1,330 right, 0 wrong, 20 refused; the live
largest ask pool is 26 candidate grids per ask and 78 per query. On the
50 stored ARC tasks the tally stays 10 right, 0 wrong, 40 refused, and the
shipped solver synthetic and binary tallies are unchanged. So the expected
outcome is that the count-probe ordering **ships**, the other six candidates
stay measured and not shipped, the §18–§25 stored blocks stay unchanged, and
the stored report is retaken fresh with the `shipping_decision` block.

**The marks, fixed now.**

| mark | what is measured | met when |
|---|---|---|
| **H1** | the decision instrument `shipping_decision()` and `compute()` in `reasoning/colour_induction_study.py` | `shipping_decision` is exported in `__all__` and recorded in the stored report under `shipping_decision`; the block holds `rule` (the decision rule above), `candidates` 7, `shipped` `["count_probe_ordering"]`, `not_shipped` the six other ids (`local_rule_3x3`, `local_rule_ask`, `local_rule_small`, `frame_ask`, `invariant_refute`, `ask_coverage`), `decisions` with one row per candidate carrying `decision`, `why` and its measured fields, `shipped_ask` with the tallies, controls and cost bounds below, and `controls`; `test_colour_induction.py` holds 32 tests |
| **H2** | the shipped count-probe interface and its controls in `reasoning/colour_induction.py` | `ask_choice`, `ask_text` and `ask_loop` take `count_probes: bool = True`, default shipped; default `ask_choice` applies `_pick_choice` once over `count_probe_pool + candidate_pool + fallback_pool` (over `count_probe_pool + candidate_pool` when `fallback=False`) and matches `count_ask_choice`; `count_probes=False` reproduces the Phase 484 choice (candidate pool, then fallback pool only when no usable candidate); `count_ask_choice` and `count_ask_loop` stay exported with §25 behaviour; on `count_bar` 2/1 default chooses `303/000/000`, legacy chooses `10000/00303/00000/00000/00000/00000`; fixed tasks: `mirror_h` 2001 default and legacy `100/000` in 1 ask; `mirror_h` 2024 default `120/000` in 1 ask and legacy two asks `100/000`, `120/000`; `recolour_by_size` 2023 default `990/000/009` in 1 ask and legacy `_BAR9` in 1 ask; `recolour_by_size` 2000 default and legacy `000000/090000/900000/000099/999099/000000` in 1 ask; `fallback=False` on `recolour_by_size` 2023 gives `990/000/009` by default and `None` legacy; default `ask_loop` on `count_bar` 2/1 answers right in 1 ask (`303/000/000` -> `33`), `max_asks=0` stays `ambiguous` with 0 asks, a no-output oracle adds no demonstration and ends `unsolved` in 1 ask; `FITTED` 9 families, `operators()` 35, `chain_steps()` 11, `CANDIDATE_FITTED`/`CANDIDATE_SMALL` out of `FITTED` |
| **H3** | the shipped ask tallies, fixed dialogues and live conversation controls | default `ask_loop` over the 147 askable in-vocabulary queries gives **147 right, 0 wrong, 0 refused, 149 asks** against the legacy **137 right, 0 wrong, 10 refused, 151 asks**; by demonstrations 2: 94 right in 96 asks, 3: 34 in 34, 4: 19 in 19; ask histogram `{"1": 145, "2": 2}` with two-ask rows `count_bar` 2/8 and 2/27; coverage 1,330 right, 0 wrong, 20 refused of 1,350; the 1,080-query subset default **122 right, 0 wrong, 122 asks** against legacy 122 right in 123 asks; fixed dialogue `mirror_h` 2024 right in 1 ask input `120/000` reply `120021/000000`, `recolour_by_size` 2023 right in 1 ask input `990/000/009` reply `770/000/001`, `mirror_h` 2001 and `recolour_by_size` 2000 unchanged; stored ARC 10 right, 0 wrong, 40 refused; shipped solver synthetic and binary tallies unchanged; live cost bound 26 candidate grids per ask and 78 per query (legacy 23 and 69); live conversation over 1,350: 147 right, 0 wrong, 0 still refused, 149 replies (145 one reply, 2 two-reply `count_bar` 2/8 and 2/27), 149 questions (137 settle, 12 read) all matching choice, 149 bindings and 149 rewrites, total 1,330 right, 0 wrong, 20 refused (15 `untested`, 5 `unsolved`), fixed dialogues, tool checks and stack scripts all true |
| **H4** | the other six measured candidates stay out and the stored lower blocks stay unchanged | `FITTED` 9 families, `operators()` 35, `chain_steps()` 11; `CANDIDATE_FITTED` and `CANDIDATE_SMALL` not in `FITTED`; `read_task` and `verdict` unchanged; `refute_by_invariant` is not called by the shipped gate; the local-rule ask, frame probe, both local-rule families, invariant refutation and asking continuation remain measured helpers only; the stored §18–§25 blocks stay exactly as Phase 502: `local_rule_candidate` fits 1 stored task and in vocabulary 1,152 right, 0 wrong, 198 refused; `local_rule_ask` 1,800 queries, 32 unread, 25 right, 0 wrong, 7 refused, 54 asks; `local_rule_ask_needs` 7 of 7 right, 0 wrong, 41 asks; `local_rule_small` 0 stored fits, own 20 fits (5 right, 11 wrong, 4 unread), in vocabulary 1,172 right, 0 wrong, 178 refused; `frame_ask` 7 of 7 right, 0 wrong, 29 asks (3 frame asks); `invariant_refute` decision `not_shipped`, refined in 1,183 right, 0 wrong, 167 refused and out 0 right, 1 wrong, 449 refused; `ask_coverage` 137 right, 0 wrong, 10 refused, 156 asks, coverage 1,320 right, 30 refused; `count_bar_ask` old 137 right, 10 refused, 151 asks and new 147 right, 0 refused, 149 asks, coverage 1,330 right, 20 refused; stored ARC 10 right, 0 wrong, 40 refused; report 11 of 12 marks with only L missed |
| **H5** | the stored report, tests, live reports and docs | `reasoning/_data/colour_induction_study.json` is retaken by its own writer (`python3 -m glm_universal.tools colour-induction --write`) and fresh, with a `shipping_decision` block and all §18–§25 blocks unchanged; `test_colour_induction.py` gains one test (32 tests) and focused tests pass **107** (75 across six colour, ARC and wiring files and 32 across the three ask files); the stored `_derived` reports stay as the records of Phases 482–487 while the live evaluation helpers and tests reflect the shipped ask; §3 and §10–§25 stay as written; vocabulary counts, tests and docs carry dated notes |
| **E1** | the hold-still checks | 0 float sites and 0 certain float divisions in the changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim |

### 26.1 Measured (24 December 2026)

*Measured 24 December 2026, after the pre-registration commit `c72f3cdb` and
the code edit. Marks H1–H5 and E1 are all 6 met; the stored report holds 11 of
12 report marks (only L missed, as before because the owner Lean build is
absent).*

**The decision, applied as declared.** Seven candidates were decided.
`count_probe_ordering` **ships**: it adds 10 right answers with 0 wrong,
loses none, uses 149 asks against 151 on the 147 askable in-vocabulary
queries, needs no unshipped candidate, changes no solver, ARC, family,
operator, chain, gate, hold or iron catch test, and keeps the stored blocks.
The other six stay out: `local_rule_3x3` fits 1 stored task and answers 0
stored tasks right while losing 31 answered in-vocabulary queries; its
`local_rule_ask` needs the unshipped family and its local stage gives 5 right
in 10 asks against 137 in 151; `local_rule_small` fits 0 stored tasks, loses
11 answered queries and its own fits are 5 right, 11 wrong, 4 unread;
`frame_ask` needs the unshipped family and its stage gives 0 right in 0 asks;
`invariant_refute` keeps in-vocabulary right at 1,183 and turns 1
out-of-vocabulary refusal into 1 wrong answer; `ask_coverage` answers the same
137 right in 5 more asks (156 against 151) and is superseded by the shipped
ordering. The stored `shipping_decision` block records `candidates` 7,
`shipped` `["count_probe_ordering"]`, the six `not_shipped` ids, one
`decisions` row with `decision`, `why` and measured fields per candidate,
`shipped_ask` and `controls`.

**Shipped count-probe ordering.** On the 147 askable in-vocabulary queries the
default `ask_loop` answers **147 right, 0 wrong, 0 refused, 149 asks** against
the legacy control `count_probes=False` at **137 right, 0 wrong, 10 refused,
151 asks**; by demonstrations the shipped ask reads 2: 94 right in 96 asks,
3: 34 in 34, 4: 19 in 19; 145 queries need 1 ask and the two 2-ask rows are
`count_bar` 2/8 and 2/27. In-vocabulary coverage is **1,330 right, 0 wrong, 20
refused of 1,350** (refused 167 before, 20 after). On the 1,080-query subset
of the original 12 families the default answers **122 right, 0 wrong, 122 asks**
against legacy 122 right in 123 asks. On the fixed tasks `mirror_h` 2001 keeps
`100/000` in 1 ask, `mirror_h` 2024 now asks `120/000` and answers right in 1
ask (legacy 2 asks `100/000`, `120/000`), `recolour_by_size` 2023 now asks
`990/000/009` and answers right in 1 ask (legacy `_BAR9` in 1 ask), and
`recolour_by_size` 2000 keeps the reading input in 1 ask; `fallback=False` on
`recolour_by_size` 2023 returns `990/000/009` by default and `None` legacy. On
`count_bar` 2/1 the default choice is `303/000/000` (`33` reply, right in 1
ask) and the legacy choice is `10000/00303/00000/00000/00000/00000`
(`unsolved` in 1 ask); `max_asks=0` stays `ambiguous` with 0 asks, and a
no-output oracle adds no demonstration and ends `unsolved` in 1 ask. The live
cost bound is **26 candidate grids per ask and 78 per query** (legacy 23 and
69).

**Controls.** The stored ARC tally stays 10 right, 0 wrong, 40 refused; the
200 binary queries stay 200 of 200 through the router and through
`tool induce`; the shipped synthetic tally stays 1,183 right, 0 wrong, 167
refused inside and 0 right, 0 wrong, 450 refused outside; `FITTED` stays 9
families, `operators()` 35, `chain_steps()` 11, with `CANDIDATE_FITTED` and
`CANDIDATE_SMALL` out; the stored §18–§25 blocks (`local_rule_candidate`,
`local_rule_ask`, `local_rule_ask_needs`, `local_rule_small`, `frame_ask`,
`invariant_refute`, `ask_coverage`, `count_bar_ask`) are unchanged from Phase
502. The report is retaken fresh by its own writer with source digest
`9b4af7a1744653111df1f623eafef651efdceb7e0fd41efab6413039ee041fea`; 11 of 12 report marks are met with only L missed.

**Live evaluation and tests.** The live fixed dialogues, stack script, fixed
tool checks and cost bound follow the shipped ask: `mirror_h` 2024 asks
`120/000` and answers right in one reply `120021/000000`,
`recolour_by_size` 2023 asks `990/000/009` and replies `770/000/001`, the
stack reply uses `770/000/001`, and the live conversation over 1,350
in-vocabulary queries gives **147 right, 0 wrong, 0 still refused, 149 replies**
(145 one-reply, 2 two-reply `count_bar` 2/8 and 2/27), 149 questions (137
settle, 12 read) all matching the choice, 149 bindings and 149 rewrites, total
**1,330 right, 0 wrong, 20 refused** (15 `untested`, 5 `unsolved`); the stored
`_derived` reports stay as the records of Phases 482–487. `test_colour_induction.py`
holds 32 tests (one added for §26) and the focused tests pass **107** (75
across the six colour, ARC and wiring files and 32 across the three ask
files); the specified float checks remain zero; no hold was run.

| mark | outcome | evidence |
|---|---|---|
| **H1** | met | `shipping_decision` in `__all__` and stored; `candidates` 7, `shipped` `["count_probe_ordering"]`, six `not_shipped` ids, seven `decisions` rows, `shipped_ask` and `controls`; `test_colour_induction.py` has 32 tests |
| **H2** | met | `ask_choice`/`ask_text`/`ask_loop` `count_probes=True` default, combined pool equals `count_ask_choice`, legacy `count_probes=False` restores Phase 484; `count_bar` 2/1 and fixed-task controls as above; `max_asks=0` and no-output controls hold; `FITTED` 9, `operators()` 35, `chain_steps()` 11, both candidate families out |
| **H3** | met | 147 right, 0 wrong, 0 refused, 149 asks against legacy 137/0/10/151; 2: 94 right in 96, 3: 34 in 34, 4: 19 in 19; histogram `{"1": 145, "2": 2}`; coverage 1,330/0/20 of 1,350; 1,080 subset 122 right in 122 asks against legacy 123; fixed dialogues/tool checks/stack true; cost bound 26/78; live conversation 147 right, 0 wrong, 0 refused, 149 replies, total 1,330 right, 20 refused |
| **H4** | met | six candidates stay out; §18–§25 blocks unchanged from Phase 502; `FITTED` 9, `operators()` 35, `chain_steps()` 11; stored ARC 10/0/40 and binary 200/200; report 11 of 12 with only L missed |
| **H5** | met | stored report fresh at `9b4af7a1744653111df1f623eafef651efdceb7e0fd41efab6413039ee041fea` with `shipping_decision` and unchanged §18–§25 blocks; 32 tests in `test_colour_induction.py`, focused tests 107; stored `_derived` reports unchanged records; live evaluation helpers/tests moved to the shipped ask; docs, READMEs and manifest dated |
| **E1** | met | 0 float sites and 0 certain float divisions in the changed code modules; `source_material/` unchanged; no label edited; iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim |

## 27. Rule induction: the 20 governed in-vocabulary refusals — a zero-off half family and a readable fitted probe (Phase 504)

**The state after Phase 503.** The shipped count-probe ask of §26 answers
every askable in-vocabulary query; 20 of 1,350 in-vocabulary queries remain
refused because the shipped ask never reaches them. The 20 governed refusals
are fixed before the code edit:

- **15 `untested`**: `colour_map` 2/5, 2/7, 2/20, 2/21; `recolour_by_size`
  2/1, 2/5, 2/8, 2/10, 2/12, 2/15, 2/18, 2/19, 2/22, 2/24; `half_logic`
  2/25. Each holds one fitted survivor with the right output whose
  leave-one-out test is false (the demonstration set has too few mapping keys
  for the family parameter to be read from all but one pair), so `verdict`
  returns `untested`. The shipped ask handles only `unread` and `ambiguous`,
  so it asks nothing.
- **5 `unsolved`**: `half_logic` 2/7, 2/10, 3/7, 3/22, 4/29. On each the
  background is colour 5, the same as the divider colour; `_split` rejects a
  divider equal to the background, and `half_logic_lr` uses the background as
  its logical off colour instead of 0, so no fitted survivor remains.

**What this round does.** Measurement only: nothing new is shipped. This
round declares one candidate family and one readable fitted probe loop, adds
them as exported helpers in `reasoning/colour_induction.py`, records a
`governed_refusals` block in `reasoning/colour_induction_study.py`, and adds
one test. It does not change `FITTED` (9 families), `operators()` (35),
`chain_steps()` (11), `read_task`, `verdict`, `solve`, `ask_choice`,
`ask_text`, `ask_loop` or their defaults, the shipped gate, the 50 stored ARC
tasks, labels, calibration gates G1–G3, holds or the iron catch test. All
stored report blocks from §18–§26 must stay unchanged; the stored report is
retaken fresh by its own writer because module source changes.

**Candidate family `half_logic_zero`.** Held as the exported
`CANDIDATE_HALF` (`Family("half_logic_zero", _fit_half_zero,
_apply_half_zero, False)`) and not in `FITTED`. A grid splits when its width
is odd and at least 3, the middle column has one colour only (any colour,
including the background), and the left and right parts are non-empty with
equal width. Fit requires every demonstration to split and each half's shape
to match the output shape; it reads a table mapping the key `(va != 0, vb !=
0)` of each left/right cell pair (fixed logical off colour 0, not the
background) to the output colour, returning `None` on any conflicting key.
Apply splits the query, returns `(None, ["half cells (a, b)", ...])` sorted
by key for every key absent from the table, and otherwise returns the table
output with no unread labels. On each of the five `unsolved` rows the fit
table holds all four keys `(False, False)`, `(False, True)`, `(True, False)`
and `(True, True)` and predicts the stored true output. On `half_logic` 2/25
with the candidate added both `half_logic_lr` and `half_logic_zero` fit and
both are `untested` before any probe.

**Readable fitted probe.** Exported helpers, not called by the shipped ask:

- `governed_probe_pool(pairs, query, bg=None)` returns the ordered probe
  pool: the concatenation `candidate_pool(pairs, query, bg) + fallback_pool(
  pairs, query, bg) + count_probe_pool(pairs, query, bg)` in that fixed order,
  duplicates removed keeping the first. `bg` defaults to
  `background(pairs, query)`.
- `governed_ask_choice(pairs, query, reading=None, fitted=None)` uses
  `fitted = FITTED` when `None`, reads fresh with `read_task(pairs, query,
  fitted=fitted)` when `reading` is `None`, and returns `None` unless
  `verdict(reading)["status"] == "untested"`. It takes the live survivors
  (not unread), requires a non-empty list, every live survivor output
  non-`None`, and every survivor name in the family names of `fitted`. For
  each grid in `governed_probe_pool` in order, it fits each live survivor's
  family on the current demonstrations and applies it to the grid; the first
  grid where every live survivor is fully read (output non-`None`, unread
  empty) and all outputs agree is chosen. It returns `{"input": grid,
  "survivors": len(survivors), "reads": len(live)}`, else `None`.
- `governed_ask_loop(pairs, query, oracle, max_asks=3, fitted=None)` uses
  `fitted = FITTED` when `None`, starts from `read_task(pairs, query,
  fitted=fitted)` and records `start_status = verdict(...)["status"]`. While
  the status is `untested` and `len(asks) < max_asks`, it asks
  `governed_ask_choice`; if no choice exists it stops with `no_input = True`
  and no ask. For a choice `x` it records `before = len(survivors)`, calls
  `oracle(x)`, and (a) when the reply is `None`, appends `{"input":
  grid_text(x), "reply": None, "before": before, "after": 0, "status":
  "no_output"}`, removes all survivors (all are fully read and predicted an
  output, so all are refuted), re-reads the verdict to `unsolved`, and stops;
  (b) otherwise appends the demonstration `(x, reply)`, re-reads with the same
  fitted families, and appends `{"input": grid_text(x), "reply":
  grid_text(reply), "before": before, "after": len(survivors), "status":
  new_status}`. It returns `{"status", "answer", "start_status", "asks",
  "no_input", "survivors", "tested", "demonstrations"}` where `survivors`
  is the list of survivor names, `tested` is `verdict(...)["tested"]`, and
  `demonstrations` is the final count of demonstrations. On the synthetic
  sets the true rule is the oracle; the stored ARC tasks have no oracle for
  an arbitrary probe input, so the probe is measured on the synthetic sets
  and the candidate-only tally is measured on ARC.

**Expected figures.** Measured probes show: candidate alone on the 20 gives
5 right, 0 wrong, 15 refused, 0 asks (5 `unsolved` right in 0 asks); probe
alone on the 20 gives 15 right, 0 wrong, 5 refused, 15 asks (one ask each,
including `half_logic` 2/25); together they give 20 right, 0 wrong, 0 refused,
15 asks (5 in 0 asks, 15 in 1 ask). On the 1,350 in-vocabulary queries:
candidate alone 1,188 right, 0 wrong, 162 refused; probe alone 1,198 right,
0 wrong, 152 refused, 15 asks; together 1,203 right, 0 wrong, 147 refused,
15 asks, against the shipped 1,183 right, 0 wrong, 167 refused. On the 450
outside queries: candidate alone stays 0 right, 0 wrong, 450 refused; probe
alone and together stay 0 right, 0 wrong, 450 refused with 90 asks (the 90
`untested` outside queries each asked once and refuted, no wrong answer). On
the 50 seen stored ARC tasks (no held-out claim) candidate plus shipped stays
10 right, 0 wrong, 40 refused. The first governed probe is `colour_map` 2/5
input `08/07` with reply `94/98` (one live survivor, `reads` 1), answered
right in one ask. With the candidate added, `half_logic` 2/25 chooses
`0005202/0405202/0005222` (`reads` 2, two survivors) and its true reply is
`000/010/000`. The default shipped `ask_loop` over the 20 still gives 0
right, 0 wrong, 20 refused, 0 asks; `max_asks=0` on the first untested row
stays `untested` with 0 asks; a no-output oracle on it ends `unsolved` in
1 ask with `reply` `None` and demonstrations 2.

**Expected report block.** `governed_refusals()` in
`reasoning/colour_induction_study.py` is exported in `__all__` and called by
`compute()`; the stored report records it under `governed_refusals` with:

- top level: `shipped` false, `candidate` `"half_logic_zero"`, `fitted` 9,
  `operators` 35, `chain_steps` 11;
- `governed`: `queries` 20, `untested` 15, `unsolved` 5, `by_family`
  (`colour_map`: 4 untested, `recolour_by_size`: 10 untested, `half_logic`:
  1 untested and 5 unsolved), and `rows` of
  `{family, demos, query, seed, status, survivors}` in family, demonstration,
  query order;
- `candidate_only`: `on_governed` (`queries` 20, `right` 5, `wrong` 0,
  `refused` 15, `asks` 0), `on_unsolved` (`queries` 5, `right` 5, `wrong` 0,
  `refused` 0, rows with `family`, `demos`, `query`, `seed`, `survivors`,
  `tested`), `on_untested` (`queries` 15, `right` 0, `wrong` 0, `refused`
  15, `asks` 0), `in_vocab` (`queries` 1,350, `right` 1,188, `wrong` 0,
  `refused` 162), `outside` (`queries` 450, `right` 0, `wrong` 0, `refused`
  450), `arc` (`queries` 50, `right` 10, `wrong` 0, `refused` 40),
  `changed_rows` 5;
- `probe_only`: `on_governed` (`queries` 20, `right` 15, `wrong` 0,
  `refused` 5, `asks` 15), `on_untested` (`queries` 15, `right` 15, `wrong`
  0, `refused` 0, `asks` 15), `on_unsolved` (`queries` 5, `right` 0, `wrong`
  0, `refused` 5, `asks` 0), `in_vocab` (`queries` 1,350, `right` 1,198,
  `wrong` 0, `refused` 152, `asks` 15), `outside` (`queries` 450, `right` 0,
  `wrong` 0, `refused` 450, `asks` 90), and `rows` of 20 row records with
  `family`, `demos`, `query`, `seed`, `start_status`, `status`, `grade`,
  `asks` and `probes` (each `{input, reply, before, after, status}`);
- `combined`: `on_governed` (`queries` 20, `right` 20, `wrong` 0, `refused`
  0, `asks` 15, same 20 `rows` schema), `in_vocab` (`queries` 1,350,
  `right` 1,203, `wrong` 0, `refused` 147, `asks` 15), `outside` (`queries`
  450, `right` 0, `wrong` 0, `refused` 450, `asks` 90), `arc` (`queries` 50,
  `right` 10, `wrong` 0, `refused` 40, `probes` 0);
- `controls`: `first_probe` (`family` `colour_map`, `demos` 2, `query` 5,
  `choice` `{input: "08/07", survivors: 1, reads: 1}`, `input` `"08/07"`,
  `reply` `"94/98"`, `status` `"answered"`, `asks` 1), `half_logic_2_25`
  (`survivors` `["half_logic_lr", "half_logic_zero"]`, `start_status`
  `"untested"`, `choice` `{input:
  "0005202/0405202/0005222", survivors: 2, reads: 2}`, `reply`
  `"000/010/000"`), `max_asks_0` (`status` `"untested"`, `asks` 0,
  `no_input` false), `no_output` (`status` `"unsolved"`, `asks` 1, `reply`
  `None`, `demonstrations` 2), `default_ask_loop` (`right` 0, `wrong` 0,
  `refused` 20, `asks` 0), `shipped_in_vocab` (`right` 1,183, `wrong` 0,
  `refused` 167), `shipped_outside` (`right` 0, `wrong` 0, `refused` 450),
  `shipped_arc` (`right` 10, `wrong` 0, `refused` 40), and `candidate_math`
  (`names` list of fitted family names, `keys` list of four table keys on the
  five unsolved rows, `even_split` false, `nonuniform_split` false,
  `missing_unread` `"half cells (False, True)"` on a crafted grid whose table
  omits that key).

**The marks, fixed now.**

| mark | what is measured | met when |
|---|---|---|
| **H1** | the candidate interface in `reasoning/colour_induction.py` | `CANDIDATE_HALF` is exported with name `half_logic_zero`, not in `FITTED`; `FITTED` 9 families, `operators()` 35, `chain_steps()` 11; it splits odd width ≥3 with one-colour middle column (background allowed), rejects even width, non-uniform middle column and shape mismatch, fits a table keyed by `(left != 0, right != 0)` with all four keys on each of the five `unsolved` rows and predicts their true outputs, returns `(None, ["half cells (False, True)"])` when a key is missing; with it added, the five `unsolved` rows read answered right and tested `half_logic_zero`, `half_logic` 2/25 reads `untested` with both `half_logic_lr` and `half_logic_zero`, and `read_task`/`verdict` are unchanged |
| **H2** | the readable fitted probe interface and its fixed controls | `governed_probe_pool`, `governed_ask_choice` and `governed_ask_loop` are exported, default to shipped `FITTED`, pick the first grid in deduplicated `candidate_pool + fallback_pool + count_probe_pool` where every live fitted survivor is fully read and agrees, and return the declared keys; first `colour_map` 2/5 choice is `{"input": "08/07", "survivors": 1, "reads": 1}`, true reply `94/98`, answered right in 1 ask; `half_logic` 2/25 with candidate added chooses `0005202/0405202/0005222` with `reads` 2 and reply `000/010/000`; `max_asks=0` stays `untested` with 0 asks; a no-output oracle adds no demonstration and ends `unsolved` in 1 ask; default `ask_choice`, `ask_text`, `ask_loop` and their `count_probes=True` path are unchanged and default `ask_loop` over the 20 gives 0 asks |
| **H3** | candidate alone on the governed rows and controls | with `FITTED + (CANDIDATE_HALF,)` and no probe: on the 20 governed rows 5 right, 0 wrong, 15 refused, 0 asks (all five `unsolved` right and tested, all 15 `untested` still refused); in vocabulary 1,188 right, 0 wrong, 162 refused with exactly 5 changed rows (the five `unsolved`); outside 0 right, 0 wrong, 450 refused; ARC 10 right, 0 wrong, 40 refused; shipped controls unchanged: 1,183 right, 0 wrong, 167 refused inside, 0 right, 0 wrong, 450 refused outside, 10 right, 0 wrong, 40 refused ARC |
| **H4** | probe-only and combined tallies and controls | probe-only with shipped `FITTED` on the 20: 15 right, 0 wrong, 5 refused, 15 asks (one per `untested`, 0 asks on the five `unsolved`), in vocabulary 1,198 right, 0 wrong, 152 refused, 15 asks, outside 0 right, 0 wrong, 450 refused, 90 asks (90 untested outside asked once, refuted, 0 wrong); combined with candidate: on the 20 20 right, 0 wrong, 0 refused, 15 asks (histogram `{"0": 5, "1": 15}`), including first probe `08/07` -> `94/98` and `half_logic` 2/25 `0005202/0405202/0005222` -> `000/010/000`, five `unsolved` right in 0 asks; in vocabulary 1,203 right, 0 wrong, 147 refused, 15 asks; outside 0 right, 0 wrong, 450 refused, 90 asks; ARC candidate-only 10 right, 0 wrong, 40 refused with 0 probes |
| **H5** | the stored block, report, tests and docs | `governed_refusals` exported and stored with the declared schema and values; all §18–§26 stored blocks (`local_rule_candidate`, `local_rule_ask`, `local_rule_ask_needs`, `local_rule_small`, `frame_ask`, `invariant_refute`, `ask_coverage`, `count_bar_ask`, `shipping_decision`) unchanged from Phase 503; stored report retaken fresh by its own writer with 11 of 12 report marks (only L missed); `test_colour_induction.py` gains one test (33 tests) and focused tests pass **108** (76 across six colour, ARC and wiring files and 32 across three ask files); vocabulary counts, tests and docs carry dated notes; nothing new is shipped |
| **E1** | the hold-still checks | 0 float sites and 0 certain float divisions in the changed code modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim; no held-out claim (the 50 stored ARC tasks are seen) |

### 27.1 Measured (24 December 2026)

*Measured 24 December 2026, after the pre-registration commit `36f62192`
and the code edit. Marks H1–H5 and E1 are all 6 met; the stored report holds
11 of 12 report marks (only L missed, as before because the owner Lean build
is absent).*

**The 20 governed refusals.** Measured over the 1,350 in-vocabulary queries
with the shipped solver, the refused set is exactly the declared 20:

- **15 `untested`**: `colour_map` 2/5, 2/7, 2/20, 2/21; `recolour_by_size`
  2/1, 2/5, 2/8, 2/10, 2/12, 2/15, 2/18, 2/19, 2/22, 2/24; `half_logic`
  2/25. Each holds one fitted survivor with the right output and a false
  leave-one-out test; no query reaches the shipped ask.
- **5 `unsolved`**: `half_logic` 2/7, 2/10, 3/7, 3/22, 4/29. Each has
  background 5 (the divider colour), so the old split rejects it and
  `half_logic_lr` uses colour 5 as the logical off colour.

**Candidate family `half_logic_zero`.** `CANDIDATE_HALF` is exported with
name `half_logic_zero` and stays out of `FITTED` (9 families, `operators()`
35, `chain_steps()` 11). It splits an odd-width grid of width at least 3 at a
single-colour middle column (any colour, including the background) and reads
the table keyed by `(left != 0, right != 0)` with the fixed logical off colour
0. On the 20 governed rows it gives **5 right, 0 wrong, 15 refused, 0 asks**:
all 5 `unsolved` rows become `answered` right and tested `half_logic_zero`
in 0 asks, while all 15 `untested` rows stay refused. In vocabulary with the
candidate added: **1,188 right, 0 wrong, 162 refused of 1,350** (5 changed
rows, the five `unsolved`); outside: **0 right, 0 wrong, 450 refused of 450**;
the 50 seen stored ARC tasks (no held-out claim): **10 right, 0 wrong, 40
refused**. On each of the five `unsolved` rows the fit table holds all four
keys `(False, False)`, `(False, True)`, `(True, False)` and `(True, True)` and
predicts the true output. With the candidate added, `half_logic` 2/25 has two
survivors, `half_logic_lr` and `half_logic_zero`, both `untested` before any
probe. Controls: even width, a non-uniform middle column and a shape mismatch
return no fit; a missing key returns `(None, ["half cells (False, True)"])`.

**Readable fitted probe.** `governed_probe_pool`, `governed_ask_choice` and
`governed_ask_loop` are exported, default to shipped `FITTED` and are not
called by the shipped ask. The pool is the deduplicated order
`candidate_pool + fallback_pool + count_probe_pool`; the choice is the first
grid where every live fitted survivor is fully read and agrees; the loop asks
while the verdict is `untested`, adds a grid reply as a demonstration and
re-reads, up to `max_asks=3`. The first governed probe is `colour_map` 2/5
`08/07` -> `94/98` (one survivor, `reads` 1), answered right in 1 ask. With
the candidate added, `half_logic` 2/25 chooses `0005202/0405202/0005222`
(`survivors` 2, `reads` 2) with reply `000/010/000`. `max_asks=0` on the
first untested row stays `untested` with 0 asks and `no_input` false; a
no-output oracle ends `unsolved` in 1 ask with reply `None` and no new
demonstration (2 demonstrations); the default shipped `ask_loop` over the 20
still gives **0 right, 0 wrong, 20 refused, 0 asks**. Probe-only with the
shipped `FITTED`: on the 20 **15 right, 0 wrong, 5 refused, 15 asks** (one ask
per `untested` row; the five `unsolved` take 0 asks); in vocabulary **1,198
right, 0 wrong, 152 refused of 1,350, 15 asks**; outside **0 right, 0 wrong,
450 refused of 450, 90 asks** (the 90 `untested` outside queries each asked
once and refuted, no wrong answer). Combined with the candidate: on the 20
**20 right, 0 wrong, 0 refused, 15 asks** (ask histogram `{"0": 5, "1": 15}`;
the five `unsolved` right in 0 asks and the other 15 right in 1 ask each); in
vocabulary **1,203 right, 0 wrong, 147 refused of 1,350, 15 asks**; outside
**0 right, 0 wrong, 450 refused of 450, 90 asks**; the candidate-only ARC
tally is **10 right, 0 wrong, 40 refused** with 0 probes (the stored tasks
are seen; no probe is run on ARC because no true rule oracle is stored for an
arbitrary probe input).

**Stored block and controls.** `governed_refusals()` is exported and stored
under `governed_refusals` (`shipped: false`, `candidate: "half_logic_zero"`,
`fitted` 9, `operators` 35, `chain_steps` 11) with `governed`, `candidate_only`,
`probe_only`, `combined` and `controls`. The shipped controls are unchanged:
in vocabulary 1,183 right, 0 wrong, 167 refused; outside 0 right, 0 wrong,
450 refused; ARC 10 right, 0 wrong, 40 refused. All stored blocks from §18–§26,
the synthetic, ARC, binary, Lean and tool blocks stay numerically unchanged
from Phase 503; the report is retaken fresh by its own writer with source
digest `2b024af8f36ca21dbe8a8c9d38cdf2abd809e44e02aae33b57ddab9579335767` and
holds 11 of 12 report marks (only L missed). `test_colour_induction.py` holds
33 tests (one added for §27) and the focused tests pass **108** (76 across
six colour, ARC and wiring files and 32 across the three ask files); the
specified float checks remain zero; `source_material/` bytes, labels,
calibration gates G1–G3, holds and the iron catch test (`55.84` against
`55.845`, D-021) are unchanged; no held check was run and no Lean or held-out
claim is made.

| mark | outcome | evidence |
|---|---|---|
| **H1** | met | `CANDIDATE_HALF` exported, name `half_logic_zero`, not in `FITTED`; split, four-key fit, unread message and shape/non-uniform/even controls as above; five `unsolved` rows answer right and tested in 0 asks; `half_logic` 2/25 has both survivors `untested`; `FITTED` 9, `operators()` 35, `chain_steps()` 11 |
| **H2** | met | `governed_probe_pool`, `governed_ask_choice` and `governed_ask_loop` exported; first `colour_map` 2/5 choice `{"input": "08/07", "survivors": 1, "reads": 1}`, reply `94/98`, answered right in 1 ask; `half_logic` 2/25 choice `0005202/0405202/0005222` with `reads` 2 and reply `000/010/000`; `max_asks=0` and no-output controls hold; default shipped ask functions unchanged and default `ask_loop` over the 20 gives 0 asks |
| **H3** | met | candidate alone: governed 5 right, 0 wrong, 15 refused, 0 asks; in vocabulary 1,188 right, 0 wrong, 162 refused with 5 changed rows; outside 0/0/450; ARC 10/0/40; shipped controls unchanged 1,183/0/167, 0/0/450, 10/0/40 |
| **H4** | met | probe-only governed 15 right, 0 wrong, 5 refused, 15 asks; in vocabulary 1,198/0/152/15 asks; outside 0/0/450 with 90 asks; combined governed 20 right, 0 wrong, 0 refused, 15 asks, histogram `{"0": 5, "1": 15}`, both fixed probes right; in vocabulary 1,203/0/147/15 asks; outside 0/0/450 with 90 asks; ARC candidate-only 10/0/40 with 0 probes |
| **H5** | met | `governed_refusals` exported and stored with the declared schema; all old blocks unchanged from Phase 503; report fresh at `2b024af8f36ca21dbe8a8c9d38cdf2abd809e44e02aae33b57ddab9579335767`, 11 of 12 marks with only L missed; 33 tests in `test_colour_induction.py`, focused tests 108; nothing new shipped |
| **E1** | met | 0 float sites and 0 certain float divisions in the changed code modules; `source_material/` unchanged; no label edited; iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim; no held-out claim |

## 28. Rule induction: ship the zero-off half family and the readable fitted probe — decide whether both can ship (Phase 505)

*Added 24 December 2026 (Phase 505). Written before any code edit and before
any wider solver run.*

**The row and the hold-out.** `WORK.yaml` row `rule-induction` (`STATUS.md`
§2.1 item 9). This round takes the decision left by §27: whether to ship
the candidate family `CANDIDATE_HALF` (`half_logic_zero`) and the readable
fitted probe (`governed_probe_pool`, `governed_ask_choice`,
`governed_ask_loop`). No fresh held-out ARC set is in the tree. The 50
stored tasks were seen in Phase 178 and again in Phases 312 and 480–504, so
every figure here is a **development measurement on seen tasks**, not a
held-out result, and no held-out claim is made.

**What the round tests.** The question from the owner is: what works the
best, and can the machine have both? The round applies one fixed decision
rule, adapted from §26, to the two measured candidates of §27 and records
the decision for each in a new `governed_shipping` block. A candidate that
passes the rule ships into the shipped code; a candidate that fails stays a
measured helper only. The expected outcome, from the probes below, is that
**both ship**: the family adds the 5 `unsolved` rows right in 0 asks, the
probe adds the 15 `untested` rows right in 15 asks, and together with the
shipped count-probe ask of §26 they answer **all 1,350 in-vocabulary
queries right, 0 wrong, 0 refused**, in **164 asks** (160 in one ask and the
two `count_bar` rows 2/8 and 2/27 in two asks). Outside the vocabulary the
full shipped ask gives 0 right, 0 wrong, 450 refused in 91 asks (the 90
`recolour_by_exact_size` untested rows and one `translate_right` row). On
the 50 seen stored ARC tasks the tally stays 10 right, 0 wrong, 40 refused.
The round changes no task family, set count, label, operator, chain step,
calibration gate G1–G3, hold or iron catch test (`55.84` against `55.845`,
D-021), and no stored `_derived` report is retaken.

**The decision rule, fixed now.** For each of the two measured candidates
of §27, in its declared measurement set (the 20 governed in-vocabulary
refusals, the 1,350 in-vocabulary queries, the 450 outside queries and the
50 seen stored ARC tasks), ship it into the shipped code only if all of
these hold:

1. it adds at least one right answer with 0 wrong answers and loses no right
   answer against the current shipped mechanism on its set; for the probe
   the full shipped ask over the 1,350 in-vocabulary queries answers every
   query right with 0 wrong, 0 refused and no more total asks than the
   number of refusals times three;
2. it needs no candidate family or mechanism that fails clause 1 or is not
   itself shipped (the probe needs the shipped `half_logic_zero` family);
3. on the 50 stored ARC tasks it changes no right answer and adds no wrong
   answer; on the 450 outside queries it stays 0 right, 0 wrong, 450 refused
   (0 wrong on the full ask loop too); on the 1,800 synthetic queries with
   the shipped fitted set it changes no solver-right answer and adds no
   wrong answer;
4. it changes no task family, set count, label, operator, `operators()`
   count (35), `chain_steps()` count (11), calibration gate G1–G3, hold or
   iron catch test; `FITTED` may grow from 9 to 10 families only by the
   shipped family, and the pre-Phase-505 nine-family tuple stays exported as
   `FITTED_LEGACY`; the stored reports and §18–§27 measurement blocks stay
   as the record, so their functions pass explicit legacy controls
   (`fitted=FITTED_LEGACY`, `governed_probes=False`, `count_probes=False`
   where they already did).

Otherwise the candidate stays out of shipped code, and the round records its
measured figures and why.

**The measured candidates, fixed now.** Two measured candidates are in
scope; the earlier six candidates of §18–§25 stay out as §26 decided and
are not re-decided.

| id | candidate | phase | measured figures (seen tasks) | expected decision |
|---|---|---|---|---|
| `half_logic_zero` | fitted zero-off half family `CANDIDATE_HALF` | 504 (§27) | on the 20 governed rows 5 right, 0 wrong, 15 refused, 0 asks (all 5 `unsolved` right in 0 asks); in vocabulary 1,188 right, 0 wrong, 162 refused (5 changed rows); outside 0 right, 0 wrong, 450 refused; ARC 10 right, 0 wrong, 40 refused | **shipped** (10th `FITTED` family) |
| `readable_fitted_probe` | `governed_probe_pool`, `governed_ask_choice`, `governed_ask_loop` as the `untested` path of `ask_choice`, `ask_text`, `ask_loop` | 504 (§27) | with the family shipped: on the 20 governed rows 20 right, 0 wrong, 0 refused, 15 asks (5 in 0 asks, 15 in 1 ask); full shipped ask over 1,350: 1,350 right, 0 wrong, 0 refused, 164 asks; outside 450: 0 right, 0 wrong, 450 refused, 91 asks; ARC 10 right, 0 wrong, 40 refused with 0 probes | **shipped** (`governed_probes=True` default; `False` keeps Phase 503) |

**What is changed.** In `reasoning/colour_induction.py`,
`reasoning/colour_induction_study.py`, `runtime/colour_question.py`, the
live evaluation helpers and tests, and the records, and nothing else:

1. `reasoning/colour_induction.py`:
   * the current nine-family tuple becomes the exported `FITTED_LEGACY`
     (the same nine families in the same order); `CANDIDATE_HALF`
     (`half_logic_zero`) is defined as §27 states and `FITTED` becomes
     `FITTED_LEGACY + (CANDIDATE_HALF,)` — **10 families**; `CANDIDATE_HALF`
     stays exported under its Phase 504 name and is now in `FITTED`;
     `CANDIDATE_FITTED` (`local_rule_3x3`) and `CANDIDATE_SMALL`
     (`local_rule_small`) stay out; `operators()` 35 and `chain_steps()` 11
     stay unchanged.
   * `ask_choice(pairs, query, reading=None, fallback=True,
     count_probes=True, governed_probes=True, fitted=None)`,
     `ask_text(pairs, query, reading=None, count_probes=True,
     governed_probes=True, fitted=None)` and `ask_loop(pairs, query, oracle,
     max_asks=3, fallback=True, count_probes=True, governed_probes=True,
     fitted=None)` take the shipped `FITTED` when `fitted` is `None` and
     pass it to `read_task`, `_outcome_info` and the governed helpers. With
     `governed_probes=True` (the shipped default), when
     `verdict(reading)["status"] == "untested"`:
     - `ask_choice` calls `governed_ask_choice` with the same `fitted` and
       wraps its result as `{"input", "survivors", "reads", "separates":
       False, "splits": 0, "hits": 0, "decides": False, "governed": True}`
       (or returns `None` when the governed choice is `None`);
     - `ask_text` returns the sentence `to read it, give the output for X --
       the fitting hypotheses are untested by their demonstrations and
       agree there, so the reply tests the fit` and the wrapped choice;
     - `ask_loop` loops while the status is `ambiguous`, `unread` or
       `untested`, asks the choice, adds a grid reply as a demonstration and
       re-reads with the same `fitted` families; a no-output reply keeps the
       survivors that also give no output on the asked grid (on an
       `untested` choice every live survivor predicted an output, so all are
       removed and the verdict becomes `unsolved`), adds no demonstration and
       stops; the ask record keeps the existing keys (`input`, `reply`,
       `separates`, `splits`, `reads`, `hits`, `triggered`, `resolved`,
       `before`, `after`, `status`).
     With `governed_probes=False` the Phase 503 behaviour is reproduced: the
     loop handles only `ambiguous` and `unread`, and `ask_choice`/`ask_text`
     use only the declared pools, `count_probes` and `fallback` as §26
     shipped. `count_probes=False` keeps the Phase 484 legacy ask. The §27
     helpers `governed_probe_pool`, `governed_ask_choice` and
     `governed_ask_loop` stay exported with their §27 behaviour; their own
     formulas are unchanged.
   * the measured candidates of §19–§24 (`local_rule_ask_loop`,
     `frame_ask_choice`, `frame_ask_loop`) keep their Phase 499–504
     behaviour with the legacy fitted list `FITTED_LEGACY + (family,)`, so
     their historical blocks stay as the record.
   * `induce_colour_text` on an `untested` reading calls `ask_text` and adds
     the ask sentence to the refusal text, with `fig["ask"]` the input and
     `fig["ask_separates"]` `False` when a choice exists; the refusal keeps
     the words `one more demonstration would test it`. The `answered`,
     `ambiguous` and `unread` branches and `induce_tool_text` routing are
     unchanged; `read_task`, `verdict` and `solve` are unchanged except that
     their default fitted list is the shipped 10-family `FITTED`.
2. `reasoning/colour_induction_study.py`:
   * adds `governed_shipping(report=None)`, exported in `__all__` and called
     in `compute()` with the other blocks passed in, recorded in the stored
     report under `governed_shipping`. The block holds the rule, `taken`
     `"2026-12-24"`, `candidates` 2, `shipped` `["half_logic_zero",
     "readable_fitted_probe"]`, `not_shipped` `[]`, one `decisions` row per
     candidate, `shipped_read` and `controls` (schema below).
   * the historical block functions of §18–§27 pass `FITTED_LEGACY` for
     their fitted lists and `governed_probes=False` (with their existing
     `count_probes=False` legacy controls) so every stored block from §18
     to §27 stays numerically identical to Phase 504; their `controls`
     `fitted_families` values stay 9; `synthetic()` keeps the default live
     `FITTED` (now 10) so the top `synthetic` block and the stored report
     marks describe the shipped machine.
3. `runtime/colour_question.py`: `question_record` accepts status
   `"untested"` beside `"ambiguous"` and `"unread"`; it builds the record
   from `ask_text`, which now returns the governed choice, with `separates`
   `False` and the `to read it, ...` sentence, so the live conversation can
   hold a question open for an `untested` turn. `question_from_text`
   inherits this through `question_record`.
4. live evaluation helpers and tests move to the shipped machine while the
   stored `_derived` reports stay as the records of Phases 482–487:
   * `evaluation/colour_conversation.py` and
     `evaluation/colour_conversation_full.py` treat `"untested"` as a
     refused status that is asked in the conversation, count the governed
     read questions and keep the cost bound 26/78; `colour_conversation.py`
     rests `EXPECTED_PHASE_481` to the new shipped in-vocabulary 1,188
     right, 0 wrong, 162 refused (out 0/0/450, ARC list and 11 of 12 marks
     with only L missed unchanged).
   * `evaluation/colour_route.py`'s live `_ask_loop()` includes the
     `untested` rows and read 162 right, 0 wrong, 164 asks; its fixed tool
     checks stay unchanged.
   * `test_colour_induction.py` gains one test (34 tests): the existing
     tests that pin the live shipped fitted count, `CANDIDATE_HALF`
     membership and the top `synthetic` shipped tally move to 10 families /
     1,188 right / 162 refused, while the legacy controls and the stored
     §18–§27 block assertions stay at 9 / 1,183 / 167. `test_colour_route.py`
     and `test_colour_conversation_full.py` move their live shipped pins to
     the new figures (live `_ask_loop` 162/0/164, live conversation 1,350
     right, 0 wrong, 0 refused; the stored report pins stay). The stored
     `_derived` reports (`colour_ask_report.json`,
     `colour_ask_read_report.json`, `colour_ask_pool_report.json`,
     `colour_conversation_report.json`,
     `colour_conversation_full_report.json`, `colour_route_report.json`)
     are not retaken.
5. no task family, set count, label, calibration gate G1–G3, hold or iron
   catch test changes; `IN_VOCAB` stays 15 families (1,350 queries) and
   `OUT_VOCAB` stays 5 families (450 queries); vocabulary counts, tests and
   docs carry dated notes.

**Probes (disclosed).** Before this study was written I probed the planned
shipped machine in memory with no code edit, using the §27 family as a
10th fitted family and the §27 governed helpers on `untested`. With the 10
families the shipped solver reads: in vocabulary **1,188 right, 0 wrong, 162
refused** of 1,350 (by demonstrations 2: 341 right, 3: 416, 4: 431);
outside **0 right, 0 wrong, 450 refused** of 450; over the 1,800 synthetic
queries the statuses are answered 1,188, ambiguous 124, unread 24, untested
105, unsolved 359; span rule prevented 90 at a cost of 15; invariant skipped
641,704 with 0 changed; first-take wrong 2; chain 539 queries, 324,038
tried, 0 bounded, 270 skipped, 64 max states, 180 survivors; no-span-rule
1,203 right / 0 wrong / 147 refused inside and 0 right / 90 wrong / 360
refused outside; first-take 1,195 right / 2 wrong / 153 refused inside and
0/0/450 outside; eager 1,319 right / 19 wrong / 12 refused inside and 0
right / 91 wrong / 359 refused outside; the 50 seen stored ARC tasks stay
10 right, 0 wrong, 40 refused. The full shipped ask loop over the 1,350
in-vocabulary queries gives **1,350 right, 0 wrong, 0 refused, 164 asks**
(histogram `{"1": 160, "2": 2}`; the two two-ask rows are `count_bar` 2/8
seed 2008 and 2/27 seed 2027); over the 147 askable queries it stays 147
right, 0 wrong, 0 refused, 149 asks; over the 450 outside queries it gives
**0 right, 0 wrong, 450 refused, 91 asks** (the 90
`recolour_by_exact_size` untested rows and one `translate_right` row). On
the fixed rows: `colour_map` 2/5 is `untested` and its governed choice is
`08/07` (`survivors` 1, `reads` 1), reply `94/98`, answered right in 1 ask;
`half_logic` 2/7 is `answered` right in 0 asks with `tested`
`half_logic_zero`; `half_logic` 2/25 has both survivors `half_logic_lr` and
`half_logic_zero`, is `untested`, and its governed choice is
`0005202/0405202/0005222` (`survivors` 2, `reads` 2), reply `000/010/000`,
answered right in 1 ask. So the expected outcome is that **both candidates
ship**, the stored §18–§27 blocks stay unchanged with explicit legacy
controls, and the stored report is retaken fresh with a `governed_shipping`
block. The answer to the owner's question is yes: the family answers the
five `unsolved` rows in 0 asks, the probe answers the fifteen `untested`
rows in 15 asks, and both together close the whole in-vocabulary set.

**Expected report block.** `governed_shipping()` is exported in `__all__`
and called by `compute()`; the stored report records it under
`governed_shipping` with:

- top level: `taken` `"2026-12-24"`, `rule` (the decision rule above),
  `candidates` 2, `shipped` `["half_logic_zero",
  "readable_fitted_probe"]`, `not_shipped` `[]`, `decisions`, `shipped_read`,
  `controls`;
- `decisions["half_logic_zero"]`: `decision` `"shipped"`, `why`, `family`
  `"half_logic_zero"`, `fitted_families` `{"legacy": 9, "shipped": 10}`,
  `governed` (`unsolved_queries` 5, `unsolved_right` 5, `untested_queries`
  15, `untested_right` 0, `asks` 0), `changed_rows` 5, `in_vocab` with
  `legacy` `{queries: 1350, right: 1183, wrong: 0, refused: 167}` and
  `shipped` `{queries: 1350, right: 1188, wrong: 0, refused: 162}`,
  `outside` legacy and shipped each `{queries: 450, right: 0, wrong: 0,
  refused: 450}`, `arc` legacy and shipped each `{queries: 50, right: 10,
  wrong: 0, refused: 40}`;
- `decisions["readable_fitted_probe"]`: `decision` `"shipped"`, `why`,
  `needs_candidate` `"half_logic_zero"`, `on_governed_untested` `{queries:
  15, right: 15, wrong: 0, refused: 0, asks: 15}`, `on_governed_unsolved`
  `{queries: 5, right: 5, wrong: 0, refused: 0, asks: 0}`, `full_ask_in`
  `{queries: 1350, right: 1350, wrong: 0, refused: 0, asks: 164}`,
  `full_ask_out` `{queries: 450, right: 0, wrong: 0, refused: 450, asks:
  91}`;
- `shipped_read`: `fitted_families` 10, `fitted_legacy` 9, `operators` 35,
  `chain_steps` 11, `in_vocab`, `outside`, and the synthetic block values
  `by_demos`, `statuses`, `span_rule`, `invariant`, `first_take_wrong`,
  `chain`, `no_span_rule`, `first_take`, `eager`; `full_ask_in` (with
  `ask_histogram` `{"1": 160, "2": 2}`), `full_ask_out` (histogram `{"1":
  91}`), `askable_147` `{queries: 147, right: 147, wrong: 0, refused: 0,
  asks: 149}`, `two_ask` (the two `count_bar` rows 2/8 seed 2008 and 2/27
  seed 2027), `legacy_505` (fitted 9, in 1,183/0/167, out 0/0/450,
  askable_147 147/0/0/149, governed 20 rows 0 right, 20 refused, 0 asks),
  `arc`, `old_blocks_unchanged` true, and `report_marks` `{"met": 11,
  "taken": 12, "missed": ["L"]}`;
- `controls`: `colour_map_2_5`, `half_logic_2_7`, `half_logic_2_25`,
  `max_asks_0`, `no_output`, `default_solver_in`, `legacy_solver_in`,
  `default_solver_out`, `default_arc`, `candidate_half_in_fitted` true,
  `candidate_fitted_out` true, `candidate_small_out` true, `operators` 35,
  `chain_steps` 11, `tool_untested`, and `question_record_untested` as in
  the probes: `colour_map_2_5` `{status: "untested", choice: {input:
  "08/07", survivors: 1, reads: 1}, separates: false, governed: true,
  grade: "right", asks: 1, input: "08/07", reply: "94/98"}`;
  `half_logic_2_7` `{status: "answered", tested: ["half_logic_zero"],
  grade: "right", asks: 0}`; `half_logic_2_25` `{survivors:
  ["half_logic_lr", "half_logic_zero"], status: "untested", choice:
  {input: "0005202/0405202/0005222", survivors: 2, reads: 2}, separates:
  false, governed: true, grade: "right", asks: 1, input:
  "0005202/0405202/0005222", reply: "000/010/000"}`; `max_asks_0`
  `{status: "untested", asks: 0, no_input: false}`; `no_output`
  `{status: "unsolved", asks: 1, reply: null, demonstrations: 2}`;
  `default_solver_in` `{right: 1188, wrong: 0, refused: 162}`;
  `legacy_solver_in` `{right: 1183, wrong: 0, refused: 167}`;
  `default_solver_out` `{right: 0, wrong: 0, refused: 450}`;
  `default_arc` `{right: 10, wrong: 0, refused: 40}`; `tool_untested`
  `{family: "colour_map", demos: 2, query: 5, status: "untested", ask:
  "08/07", ask_separates: false, names_input: true}`;
  `question_record_untested` `{kind: "colour_grid", separates: false,
  input: "08/07", mode: "read"}`.

**The marks, fixed now.**

| mark | what is measured | met when |
|---|---|---|
| **H1** | the decision instrument `governed_shipping()` and `compute()` in `reasoning/colour_induction_study.py` | `governed_shipping` is exported in `__all__` and recorded in the stored report under `governed_shipping`; the block holds `taken` `"2026-12-24"`, `rule`, `candidates` 2, `shipped` `["half_logic_zero", "readable_fitted_probe"]`, `not_shipped` `[]`, `decisions` with both rows and their fields, `shipped_read` and `controls` as declared above; `test_colour_induction.py` holds 34 tests |
| **H2** | the shipped family and solver interface in `reasoning/colour_induction.py` | `FITTED` has 10 families with `CANDIDATE_HALF` (`half_logic_zero`) in it; `FITTED_LEGACY` is exported with the nine pre-505 families; `CANDIDATE_FITTED` and `CANDIDATE_SMALL` stay out; `operators()` 35 and `chain_steps()` 11; default `read_task`/`solve` give in vocabulary **1,188 right, 0 wrong, 162 refused** of 1,350, outside **0 right, 0 wrong, 450 refused** of 450, ARC **10 right, 0 wrong, 40 refused** of 50; `FITTED_LEGACY` gives in vocabulary 1,183 right, 0 wrong, 167 refused and outside 0/0/450; the stored report top `synthetic` block has the declared by-demonstration, status, span-rule, invariant, first-take-wrong, chain and control-solver values; report marks stay 11 of 12 with only L missed |
| **H3** | the shipped readable probe, ask interface, tool text and live conversation | `ask_choice`, `ask_text` and `ask_loop` take `governed_probes: bool = True` and `fitted=None`; default on an `untested` reading uses the governed choice with the declared wrapped shape and the `to read it, give the output for X -- ...` sentence; `governed_probes=False` with `fitted=FITTED_LEGACY` reproduces Phase 503 (147 askable 147 right, 0 wrong, 0 refused, 149 asks; 20 governed 0 right, 0 wrong, 20 refused, 0 asks; full 1,350: 1,330 right, 0 wrong, 20 refused, 149 asks); shipped default over the 20 governed gives **20 right, 0 wrong, 0 refused, 15 asks** (histogram `{"0": 5, "1": 15}`); full over 1,350 gives **1,350 right, 0 wrong, 0 refused, 164 asks** (histogram `{"1": 160, "2": 2}`; the two `count_bar` 2/8 and 2/27); outside 450 gives **0 right, 0 wrong, 450 refused, 91 asks**; fixed controls `colour_map` 2/5 `08/07` -> `94/98` right in 1 ask, `half_logic` 2/7 answered right in 0 asks tested `half_logic_zero`, `half_logic` 2/25 `0005202/0405202/0005222` -> `000/010/000` right in 1 ask; `max_asks=0` stays `untested` with 0 asks and `no_input` false; a no-output oracle ends `unsolved` in 1 ask with reply `None` and demonstrations 2; `induce_colour_text` on an untested row names the input with `ask_separates` false; `question_record` on an untested row gives a `colour_grid` record with `separates` false and read mode; live conversation over 1,350 gives **1,350 right, 0 wrong, 0 refused, 164 replies**, with 164 questions on 162 tasks (settle 137, read 27), 164 matches, 160 one-reply and the two `count_bar` two-reply rows, 164 bindings and 164 rewrites; fixed dialogues, stack scripts and tool checks stay true |
| **H4** | the stored lower blocks, legacy controls, stored `_derived` reports and live helper pins stay true | all stored blocks §18–§27 (`local_rule_candidate`, `local_rule_ask`, `local_rule_ask_needs`, `local_rule_small`, `frame_ask`, `invariant_refute`, `ask_coverage`, `count_bar_ask`, `shipping_decision`, `governed_refusals`) are numerically identical to Phase 504 (their fitted lists and controls use `FITTED_LEGACY` 9, `governed_probes=False` and their existing `count_probes=False`); `shipping_decision.controls.fitted_families` 9 and `governed_refusals.fitted` 9 stay; the stored `_derived` reports stay as the records of Phases 482–487 and their tests still pass; `colour_conversation.EXPECTED_PHASE_481` rests to the new shipped in 1,188/0/162 and out 0/0/450 with 11 of 12 marks and only L missed; the earlier six candidates of §18–§25 stay out as §26 decided; ARC 10 right, 0 wrong, 40 refused |
| **H5** | the stored report, tests and docs | `reasoning/_data/colour_induction_study.json` is retaken by its own writer (`python3 -m glm_universal.tools colour-induction --write`) and fresh, with a `governed_shipping` block, the new top `synthetic` figures and all §18–§27 blocks unchanged; `test_colour_induction.py` gains one test (34 tests) and focused tests pass **109** (77 across six colour, ARC and wiring files and 32 across the three ask files); `test_colour_route.py` and `test_colour_conversation_full.py` live pins move to the shipped machine; vocabulary counts, tests and docs carry dated notes |
| **E1** | the hold-still checks | 0 float sites and 0 certain float divisions in the changed code modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim; no held-out claim (the 50 stored ARC tasks are seen) |

### 28.1 Measured (24 December 2026)

*Measured 24 December 2026, after the pre-registration commit `1be55550`
and the code edit. Marks H1–H5 and E1 are all 6 met; the stored report
holds 11 of 12 report marks (only L missed, as before because the owner Lean
build is absent).*

**The decision: both candidates ship.** `governed_shipping()` is exported in
`__all__` and called by `compute()`; the stored block records `taken`
`"2026-12-24"`, `candidates` 2, `shipped` `["half_logic_zero",
"readable_fitted_probe"]`, `not_shipped` `[]`, `decisions`, `shipped_read`
and `controls`. The answer to the owner's question is yes: the family answers
the five `unsolved` rows in 0 asks, the probe answers the fifteen `untested`
rows in 15 asks, and together with the shipped count-probe ask they close the
whole in-vocabulary set.

**Candidate `half_logic_zero` (shipped, 10th `FITTED` family).**
`CANDIDATE_HALF` joins `FITTED` (10 families) and `FITTED_LEGACY` keeps the
9 pre-Phase-505 families; `operators()` stays 35 and `chain_steps()` 11. On
the 20 governed rows it gives **5 right, 0 wrong, 15 refused, 0 asks**: the
five `unsolved` rows (`half_logic` 2/7, 2/10, 3/7, 3/22, 4/29) become
`answered` right in 0 asks tested `half_logic_zero`, and the fifteen
`untested` rows stay refused. In vocabulary with the shipped 10 families:
**1,188 right, 0 wrong, 162 refused of 1,350** (5 changed rows, the five
`unsolved`; by demonstrations 2: 341 right, 3: 416, 4: 431); statuses over
the 1,800 synthetic queries: answered 1,188, ambiguous 124, unread 24,
untested 105, unsolved 359; outside **0 right, 0 wrong, 450 refused of 450**;
the 50 seen stored ARC tasks (no held-out claim): **10 right, 0 wrong, 40
refused**. Unchanged controls: span rule prevented 90 at a cost of 15;
invariant skipped 641,704 with 0 changed; first-take wrong 2; chain 539
queries, 324,038 tried, 0 bounded, 270 skipped, 64 max states, 180
survivors; no-span-rule 1,203 right / 0 wrong / 147 refused inside and 0
right / 90 wrong / 360 refused outside; first-take 1,195 right / 2 wrong /
153 refused inside and 0/0/450 outside; eager 1,319 right / 19 wrong / 12
refused inside and 0 right / 91 wrong / 359 refused outside.

**Candidate `readable_fitted_probe` (shipped, `untested` path).**
`ask_choice`, `ask_text` and `ask_loop` take `governed_probes=True` default
and `fitted=None`; on an `untested` reading they use the §27 governed probe
with the wrapped choice
`{input, survivors, reads, separates: False, splits: 0, hits: 0, decides:
False, governed: True}` and the sentence starting `to read it, give the
output for X -- the fitting hypotheses are untested by their demonstrations
and agree there, so the reply tests the fit`. `governed_probes=False` with
`fitted=FITTED_LEGACY` reproduces Phase 503: 147 askable right in 149 asks,
the 20 governed 0 right, 0 wrong, 20 refused, 0 asks, the full 1,350 1,330
right, 0 wrong, 20 refused, 149 asks. With the shipped defaults: on the 20
governed rows **20 right, 0 wrong, 0 refused, 15 asks** (5 in 0 asks, 15 in
1 ask each); over the 147 askable rows 147 right, 0 wrong, 0 refused, 149
asks; over the full 1,350 **1,350 right, 0 wrong, 0 refused, 164 asks**
(histogram `{"1": 160, "2": 2}`; the two two-ask rows are `count_bar` 2/8
seed 2008 and 2/27 seed 2027); over the 450 outside queries **0 right, 0
wrong, 450 refused, 91 asks** (histogram `{"1": 91}`, the 90
`recolour_by_exact_size` untested rows and one `translate_right` row).
Fixed controls: `colour_map` 2/5 is `untested`, its governed choice is
`08/07` (`survivors` 1, `reads` 1), reply `94/98`, answered right in 1 ask;
`half_logic` 2/7 is `answered` right in 0 asks with `tested`
`half_logic_zero`; `half_logic` 2/25 has both survivors `half_logic_lr` and
`half_logic_zero`, is `untested`, and its governed choice is
`0005202/0405202/0005222` (`survivors` 2, `reads` 2), reply `000/010/000`,
answered right in 1 ask; `max_asks=0` on `colour_map` 2/5 stays `untested`
with 0 asks and `no_input` false; a no-output oracle ends `unsolved` in 1
ask with reply `None` and 2 demonstrations. `induce_colour_text` on
`colour_map` 2/5 adds the ask sentence and `fig["ask"]` with
`ask_separates` false and the input named; `question_record` accepts
`untested` and reads `{kind: colour_grid, separates: False, input: 08/07,
mode: read}`. The 50 seen stored ARC tasks stay **10 right, 0 wrong, 40
refused** with 0 probes.

**Legacy controls, stored blocks and live helpers.** All stored blocks from
§18 to §27 (`local_rule_candidate`, `local_rule_ask`, `local_rule_ask_needs`,
`local_rule_small`, `frame_ask`, `invariant_refute`, `ask_coverage`,
`count_bar_ask`, `shipping_decision`, `governed_refusals`) keep their legacy
controls (`FITTED_LEGACY`, `governed_probes=False` and the existing
`count_probes=False`) and are numerically identical to Phase 504;
`shipping_decision.controls.fitted_families` stays 9 and
`governed_refusals.fitted` stays 9 with `shipped` false. The stored
`_derived` reports of Phases 482–487 stay unchanged as the records. Live
helpers and tests move to the shipped machine: live conversation over 1,350
queries reads 1,350 right, 0 wrong, 0 refused in 164 replies (162 questions on
162 tasks: 137 settle, 27 read; 160 one-reply, 2 two-reply; 164 bindings and
rewrites clean); live `EXPECTED_PHASE_481` and Phase 481 pins rest to in
1,188 right, 0 wrong, 162 refused, out 0/0/450, 11 of 12 marks with only L
missed; live `_ask_loop` reads 162 right, 0 wrong, 164 asks. The stored
report `reasoning/_data/colour_induction_study.json` is retaken by its own
writer and fresh with digest `6725041b…e4b8` (source digest `6725041bbfea9e25f626f203d3d5400b2a1a0c54b5232ee55cfdea22a88ae4b8`);
`test_colour_induction.py` holds 34 tests (one added for §28) and focused
tests pass **109** (77 across six colour, ARC and wiring files and 32 across
the three ask files). The float checks on the changed modules are zero;
`source_material/` bytes, labels, calibration gates G1–G3, holds and the
iron catch test (`55.84` against `55.845`, D-021) are unchanged; no held
check was run and no Lean or held-out claim is made (the 50 stored tasks are
seen).

| mark | outcome | evidence |
|---|---|---|
| **H1** | met | `half_logic_zero` shipped as the 10th `FITTED` family, `FITTED_LEGACY` 9 exported; governed 5 right, 0 wrong, 15 refused, 0 asks (all 5 `unsolved` right in 0 asks); vocabulary 1,188 right, 0 wrong, 162 refused; outside 0/0/450; ARC 10/0/40; `operators()` 35, `chain_steps()` 11 |
| **H2** | met | probe shipped as the `untested` path of `ask_choice`, `ask_text` and `ask_loop` (`governed_probes=True` default, `fitted=None`); wrapped choice shape and read sentence; governed 20 right, 0 wrong, 0 refused, 15 asks (5 in 0 asks, 15 in 1 ask); full 1,350 right, 0 wrong, 0 refused, 164 asks; outside 0/0/450 in 91 asks; ARC 10/0/40 with 0 probes; `governed_probes=False` with `FITTED_LEGACY` keeps 147 askable in 149 asks and 20 governed 0 asks |
| **H3** | met | tool/solver interface: `colour_map` 2/5 `untested` governed choice `08/07` (`survivors` 1, `reads` 1), reply `94/98` right in 1 ask; `half_logic` 2/25 choice `0005202/0405202/0005222` (`survivors` 2, `reads` 2), reply `000/010/000` right in 1 ask; `half_logic` 2/7 right in 0 asks; `max_asks=0` and no-output controls hold; `tool induce` adds the sentence and `fig["ask"]` with `ask_separates` false; `question_record` accepts `untested` |
| **H4** | met | all §18–§27 stored blocks numerically identical to Phase 504 with `FITTED_LEGACY` 9, `governed_probes=False`, existing `count_probes=False`; `shipping_decision.controls.fitted_families` 9 and `governed_refusals.fitted` 9 with `shipped` false; stored `_derived` reports unchanged as records; live helpers and pins rest to the shipped machine (live conversation 1,350 right, 0 wrong, 0 refused, 164 replies; live `_ask_loop` 162/0/164); earlier six candidates stay out |
| **H5** | met | stored report retaken fresh at digest `6725041b…e4b8` with `governed_shipping`, new top `synthetic` figures and old blocks unchanged; 11 of 12 report marks with only L missed; `test_colour_induction.py` 34 tests and focused tests 109; route and conversation live pins moved; docs and tests dated |
| **E1** | met | 0 float sites and 0 certain float divisions in changed code modules; `source_material/` bytes unchanged; no label edited; iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim; no held-out claim |

## 29. Rule induction: two candidate families against the outside-of-vocabulary set (Phase 506)

*Added 30 December 2026 (Phase 506). The measurement was declared from
read-only probes before the code edit; the probes are disclosed below.*

**The row and the hold-out.** `WORK.yaml` row `rule-induction` (`STATUS.md`
§2.1 item 9). The next open step of the row is a wider vocabulary. No fresh
held-out ARC set is in the tree; the 50 stored tasks were seen before, so
every figure here is a **development measurement on seen tasks**, not a
held-out result, and no held-out claim is made.

**What the round tests.** Two out-of-vocabulary generator families,
`translate_right` and `extend_right`, were not answered by the shipped solver
(0 right, 0 wrong, 90 refused each). This round measures one candidate
fitted family for each:

| id | candidate family | rule | outside family | expected |
|---|---|---|---|---|
| `shift_right` | `CANDIDATE_SHIFT` | each row shifts one cell right; the first cell becomes the background | `translate_right` | answers the outside family right; no in-vocabulary loss |
| `carry_right` | `CANDIDATE_CARRY` | each row carries its last non-background colour to the right; cells before the first non-background cell stay the background | `extend_right` | answers the outside family right; may lose an in-vocabulary answer where the two rules agree on the demonstrations and differ on the query |

Both candidate families are exported and measured with `FITTED + candidate`
on the 1,800 synthetic queries and the 50 stored ARC tasks. This is a
**measurement-only** round: neither candidate joins `FITTED`, `operators()`
or `chain_steps()`, and no stored block of §18–§28 changes.

**The declared bar, fixed now.** A candidate that loses an in-vocabulary
right answer fails the no-loss bar and is not shipped. A candidate that
passes the no-loss bar is recorded as measured and not shipped this round,
because moving its outside family into the vocabulary changes every stored
§18–§28 block value and needs its own shipping round. The round keeps
`FITTED` at 10 families, `operators()` at 35, `chain_steps()` at 11, and
changes no task family, label, calibration gate G1–G3, hold, iron catch test
(`55.84` against `55.845`, D-021) or stored `_derived` report.

**Probes disclosed.** The probes used the shipped synthetic generator and
`ci.verdict(ci.read_task(pairs, qx, fitted=ci.FITTED + (cand,)))` before the
code edit. They gave: `shift_right` in vocabulary 1,188 right, 0 wrong, 162
refused and outside 89 right, 0 wrong, 361 refused (only `translate_right`
answered: 89 of 90 right, 1 refused; the refused row is `translate_right`
2/7 seed 2007, which is `ambiguous` before and after); `carry_right` outside
90 right, 0 wrong, 360 refused (all 90 `extend_right` right) and in
vocabulary 1,187 right, 0 wrong, 163 refused (one loss: `enclosed_fill` 2/17
seed 2017 becomes `ambiguous` among `enclosed_fill`, `enclosed_fill_by_size`
and `carry_right`); ARC 10 right, 0 wrong, 40 refused for both.

**Marks.** H1: code and exports (two candidate families, not in `FITTED`,
operators 35, chain steps 11, rule/fit/loo/mismatch controls). H2:
`outside_candidates` block exported and stored with tallies, by-family
outside counts, changed rows, the no-span-rule tally on the shipped solver
and the candidate, and the ARC tally. H3: fixed rows and controls as declared
above. H4: shipped
tallies, sets and all §18–§28 stored blocks unchanged; report marks still 11
of 12 with only L missed. H5: stored report retaken fresh at digest
`e3bacbba6be88efdc750eb122b26abf1f7f3e0ee7163a901c7b9538e04e0e776`; one test added and focused `test_colour_induction.py` tests
pass. E1: no float site or certain float division in changed code modules;
`source_material/` unchanged; no label, gate, hold or iron catch test
changed; no held check run; no Lean claim; no held-out claim.

### Measured (30 December 2026)

**Code and exports.** `reasoning/colour_induction.py` adds `shift_right` and
`carry_right`, the helpers `_direct_fit` and `_direct_apply`, and the
exported candidate families `CANDIDATE_SHIFT` (`shift_right`) and
`CANDIDATE_CARRY` (`carry_right`), all in `__all__`; neither is in `FITTED`
(10 families, `FITTED_LEGACY` 9), `operators()` (35) or `chain_steps()`
(11). `reasoning/colour_induction_study.py` adds `outside_candidates()`,
exported and called by `compute()`; the stored report holds the
`outside_candidates` block (`taken` `"2026-12-30"`, `candidates` 2,
`shipped` `[]`, `not_shipped` `["shift_right", "carry_right"]`).

**Candidate `shift_right` (measured, not shipped).** In vocabulary with
`FITTED + CANDIDATE_SHIFT`: **1,188 right, 0 wrong, 162 refused of 1,350**
(unchanged); outside: **89 right, 0 wrong, 361 refused of 450** (by family:
`translate_right` 89 right, 0 wrong, 1 refused; the other four outside
families 0 right, 0 wrong, 90 refused each); 89 changed rows, all
`translate_right` rows that were `unsolved` and become `answered` right; 0
wrong. No-span-rule control: in vocabulary 1,203
right, 0 wrong, 147 refused; outside 89 right, 90 wrong, 271 refused. On the
50 seen stored ARC tasks: **10 right, 0 wrong, 40 refused**, 0 changed. It
meets the no-loss bar and is recorded as measured only; shipping it needs a
later round that moves `translate_right` into the vocabulary and adds a
fresh outside family.

**Candidate `carry_right` (measured, not shipped).** In vocabulary with
`FITTED + CANDIDATE_CARRY`: **1,187 right, 0 wrong, 163 refused of 1,350**
(one loss); outside: **90 right, 0 wrong, 360 refused of 450** (by family:
`extend_right` 90 right, 0 wrong, 0 refused; the other four outside families
0 right, 0 wrong, 90 refused each); 91 changed rows: 90 `extend_right` rows
become `answered` right and one in-vocabulary row `enclosed_fill` 2/17 seed
2017 becomes `ambiguous` (before `answered`) among `enclosed_fill`,
`enclosed_fill_by_size` and `carry_right`. By demonstrations in vocabulary:
2: 340 right, 3: 416, 4: 431. On the 50 seen stored ARC tasks:
**10 right, 0 wrong, 40 refused**, 0 changed. It fails the no-loss bar (one
in-vocabulary right lost at two demonstrations), so it is not shipped.

**Fixed rows and controls.** Direct rules: `shift_right` on `120/034` gives
`012/003`; `carry_right` on `0202/3000` gives `0222/3333`. Candidate fit and
leave-one-out are tested on their fitting tasks; both refuse a mismatching
pair. Fixed rows (shipped status -> candidate status): `translate_right`
2000 `unsolved` -> `answered` right (survivor `shift_right`);
`translate_right` 2007 `ambiguous` -> `ambiguous` (the one refused
`translate_right` row); `extend_right` 2000 `unsolved` -> `answered` right
(survivor `carry_right`); `enclosed_fill` 2017 `answered` -> `ambiguous`
(survivors `enclosed_fill`, `enclosed_fill_by_size`, `carry_right`).

**Old blocks and report.** The shipped top tallies stay 1,188 right, 0
wrong, 162 refused in vocabulary, 0 right, 0 wrong, 450 refused outside and
ARC 10 right, 0 wrong, 40 refused; `governed_shipping` still ships
`half_logic_zero` and `readable_fitted_probe`; all §18–§28 stored blocks
pass their legacy controls and stay numerically unchanged. The stored report
is retaken by its own writer and fresh at source digest `e3bacbba6be88efdc750eb122b26abf1f7f3e0ee7163a901c7b9538e04e0e776`; it
holds 11 of 12 marks with only L missed. `test_colour_induction.py` holds 35
tests (one added for §29) and the focused test file passes. The float checks
on the changed modules are zero; `source_material/` bytes, labels,
calibration gates G1–G3, holds and the iron catch test (`55.84` against
`55.845`, D-021) are unchanged; no held check was run and no Lean or
held-out claim is made.

| mark | outcome | evidence |
|---|---|---|
| **H1** | met | `shift_right`, `carry_right`, `CANDIDATE_SHIFT`, `CANDIDATE_CARRY` exported; neither candidate in `FITTED` (10 families), operators 35, chain steps 11; direct rules, fit, leave-one-out and mismatch controls hold |
| **H2** | met | `outside_candidates` exported and stored; `shift_right` 1,188/0/162 in and 89/0/361 out, 89 changed rows, ARC 10/0/40, no-span 1,203/0/147 in and 89/90/271 out; `carry_right` 1,187/0/163 in, 90/0/360 out, 91 changed rows, ARC 10/0/40, the lost row `enclosed_fill` 2/17 |
| **H3** | met | fixed rows `translate_right` 2000 `unsolved` -> `answered` right, 2007 `ambiguous` -> `ambiguous`, `extend_right` 2000 `unsolved` -> `answered` right, `enclosed_fill` 2017 `answered` -> `ambiguous` with `enclosed_fill`, `enclosed_fill_by_size` and `carry_right`; rule outputs `012/003` and `0222/3333` |
| **H4** | met | shipped tallies 1,188/0/162 in, 0/0/450 out, ARC 10/0/40; `governed_shipping` still ships both §28 candidates; §18–§28 stored blocks unchanged at legacy controls; report 11 of 12 marks with only L missed; stored `_derived` reports unchanged |
| **H5** | met | stored report retaken fresh at source digest `e3bacbba6be88efdc750eb122b26abf1f7f3e0ee7163a901c7b9538e04e0e776` with the `outside_candidates` block; `test_colour_induction.py` 35 tests pass; docs and tests dated 30 December 2026 |
| **E1** | met | 0 float sites and 0 certain float divisions in changed code modules; `source_material/` unchanged; no label, gate, hold or iron catch test changed; no held check run; no Lean claim; no held-out claim |

## In one paragraph

Phase 178 carries the agreement gate of `tool induce` from 0/1 grids to colour
grids whose shape may change, reading the invariant first and counting
evidence by span; a fitted family counts as tested only when leave-one-out
reproduces the pair left out, and an unread fitted parameter forces a refusal.
On 1,080 in-vocabulary queries the second take gave 683 right, 0 wrong and 397
refusals, but coverage at three demonstrations was 302 of 360, below the
declared 90 %, and the span rule prevented no error once unread survivors
refuse; on the 50 stored ARC tasks the solver answered the vision stack's 2,
with 0 wrong. The same round widened `tool frame` to 1+2 dimensions: after the
span guard, 536 right and 0 wrong inside its families, 0 wrong outside, and all
60 Thomas–Wigner queries read with their exact Wigner rotation. Part A 8 of 12
marks, part B 8 of 8.
