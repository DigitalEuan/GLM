# Development notes — archive of completed round notes

*Moved into `archive/` on 24 December 2026 (repository tidy-up): completed development notes that had stacked at the head of [`STATUS.md`](../STATUS.md) and in comment lines of [`WORK.yaml`](../WORK.yaml), plus the old "Just closed" stack. Only relative link prefixes were adjusted for this folder and no sentence or number was changed.*

*Everything here is a record of a closed round or an earlier note: figures are historical. For the system as it is now, see [`STATUS.md`](../STATUS.md), [`SYSTEM.md`](../SYSTEM.md), [`WORK.yaml`](../WORK.yaml) and [`FIGURES.md`](../FIGURES.md).*

---

## Status notes moved from STATUS.md

*The dated "Last altered" notes that had stacked at the head of STATUS.md through Phase 505.*

*Last altered 24 December 2026 (Phase 505, `WORK.yaml` row `rule-induction`, `COLOUR_INDUCTION_STUDY.md` §28, marks H1–H5 and E1: 6 of 6 met. Both §27 candidates ship under the declared rule. `CANDIDATE_HALF` (`half_logic_zero`) joins `FITTED` as its 10th family and `FITTED_LEGACY` keeps the 9 pre-Phase-505 families; it answers the 5 governed `unsolved` rows right in 0 asks (5 right, 0 wrong, 15 refused on the 20; in vocabulary 1,188 right, 0 wrong, 162 refused; outside 0/0/450; ARC 10/0/40 seen). The readable fitted probe becomes the `untested` path of `ask_choice`, `ask_text` and `ask_loop` (`governed_probes=True` default; `governed_probes=False` with `FITTED_LEGACY` keeps Phase 503), with the wrapped choice shape, `separates` false and the `to read it, give the output for X -- ...` sentence; `tool induce` adds the sentence and `fig["ask"]` with `ask_separates` false, and `question_record` accepts `untested`. With the family shipped the probe answers the 15 `untested` rows right in 15 asks (20 right, 0 wrong, 0 refused, 15 asks on the 20); the full shipped ask over 1,350 gives 1,350 right, 0 wrong, 0 refused in 164 asks (160 in one ask, the two `count_bar` rows 2/8 and 2/27 in two); outside 450 gives 0 right, 0 wrong, 450 refused in 91 asks; ARC 10 right, 0 wrong, 40 refused with 0 probes. The §18–§27 stored blocks keep explicit legacy controls and stay numerically identical to Phase 504; stored `governed_shipping` block added; report fresh at digest 6725041b…e4b8, 11 of 12 report marks with only L missed; live conversation helpers and tests move to the shipped machine while the stored `_derived` reports stay as records (live conversation 1,350 right, 0 wrong, 0 refused, 164 replies; live `_ask_loop` 162 right, 0 wrong, 164 asks); focused tests 109, 34 in `test_colour_induction.py`; 0 float sites and 0 certain float divisions in changed modules; operators 35, chain steps 11; `source_material/` unchanged; no label, calibration gate G1–G3, hold or iron catch test (`55.84` against `55.845`, D-021) changed; no held check run and no Lean or held-out claim).*

*Last altered 24 December 2026 (Phase 504, `WORK.yaml` row `rule-induction`, `COLOUR_INDUCTION_STUDY.md` §27, marks H1–H5 and E1: 6 of 6 met. Measurement only, nothing shipped. The 20 governed in-vocabulary refusals left after Phase 503 — 15 `untested` (`colour_map` 2/5, 2/7, 2/20, 2/21; `recolour_by_size` 2/1, 2/5, 2/8, 2/10, 2/12, 2/15, 2/18, 2/19, 2/22, 2/24; `half_logic` 2/25) and 5 `unsolved` (`half_logic` 2/7, 2/10, 3/7, 3/22, 4/29) — are diagnosed and measured. `CANDIDATE_HALF` (`half_logic_zero`, not in `FITTED` 9) splits an odd-width grid at a single-colour middle column (any colour, background allowed) and reads a table keyed by `(left != 0, right != 0)` with fixed off colour 0: 5 right, 0 wrong, 15 refused, 0 asks on the 20 (all 5 `unsolved` right and tested); in vocabulary 1,188 right, 0 wrong, 162 refused with 5 changed rows; outside 0/0/450; ARC 10/0/40. The readable fitted probe (`governed_probe_pool`, `governed_ask_choice`, `governed_ask_loop`, not called by the shipped ask) picks the first grid in deduplicated `candidate_pool + fallback_pool + count_probe_pool` where every live fitted survivor is fully read and agrees and asks while `untested`: with shipped `FITTED` alone 15 right, 0 wrong, 5 refused, 15 asks on the 20 (in vocabulary 1,198 right, 0 wrong, 152 refused; outside 0/0/450 with 90 asks); with the candidate added 20 right, 0 wrong, 0 refused, 15 asks (5 in 0 asks, 15 in 1 ask; in vocabulary 1,203 right, 0 wrong, 147 refused; outside 0/0/450 with 90 asks; first probe `08/07` -> `94/98`, `half_logic` 2/25 `0005202/0405202/0005222` -> `000/010/000`); ARC candidate-only 10/0/40 with 0 probes. Shipped tallies and §18–§26 blocks stay as Phase 503; stored `governed_refusals` block added; report fresh (`source_digest 2b024af8…5767`), 11 of 12 report marks (only L missed); focused tests 108, 33 in `test_colour_induction.py`; `FITTED` 9, operators 35, chain steps 11; 0 float sites and 0 certain float divisions in changed code modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run, no Lean claim and no held-out claim).*

*Last altered 24 December 2026 (Phase 503, `WORK.yaml` row `rule-induction`, `COLOUR_INDUCTION_STUDY.md` §26, marks H1–H5 and E1: 6 of 6 met. The declared shipping rule ships the count-probe ordering of §25 as the default of `ask_choice`, `ask_text` and `ask_loop` (`count_probes=True`; `count_probes=False` keeps Phase 484 legacy), and keeps the six other measured candidates out (`local_rule_3x3`, `local_rule_ask`, `local_rule_small`, `frame_ask`, `invariant_refute`, `ask_coverage`). Shipped ask over the 147 askable in-vocabulary queries: 147 right, 0 wrong, 0 refused, 149 asks against legacy 137 right, 0 wrong, 10 refused, 151 asks; coverage 1,330 right, 0 wrong, 20 refused of 1,350; the 1,080-query subset 122 right in 122 asks against legacy 123 asks; fixed tasks `mirror_h` 2024 `120/000` and `recolour_by_size` 2023 `990/000/009` right in 1 ask; cost bound 26/78; stored `shipping_decision` block added; §18–§25 blocks unchanged with legacy controls; report fresh (`source_digest 9b4af7a1…1fea`), 11 of 12 report marks (only L missed); live conversation 147 right, 0 wrong, 0 refused, 149 replies, total 1,330 right, 20 refused; live evaluation helpers/tests moved to the shipped ask and stored `_derived` reports unchanged as records; focused tests 107, 32 in `test_colour_induction.py`; `FITTED` 9, operators 35, chain steps 11; iron catch test unchanged; no hold run).*

*Last altered 24 December 2026 (Phase 502, `WORK.yaml` row `rule-induction`, `COLOUR_INDUCTION_STUDY.md` §25, marks H1–H5 and E1: 6 of 6 met. The 10 `count_bar` in-vocabulary refusals of §24 are diagnosed under the shipped ask, and a declared count-probe ordering is measured and not shipped. `reasoning/colour_induction.py` adds `count_probe_pool` (first non-background colour of the query in reading order; 3x3 background grids with cells of that colour at `(0,0),(0,1),(2,2)` then `(0,0),(0,2),(2,2)` then `(0,0),(0,2)`; skip the query, demonstration inputs and repeats; `[]` for an all-background query), `count_ask_choice` (`_pick_choice` over `count_probe_pool + candidate_pool + fallback_pool`, `ask_choice` shape or `None`) and `count_ask_loop` (`ask_loop` rules with `count_ask_choice`, `max_asks=3`), all in `__all__`; `ask_choice`, `ask_loop`, `ask_text`, `candidate_pool`, `fallback_pool`, `FITTED` 9 families, `operators()` 35 and `chain_steps()` 11 are unchanged, and `CANDIDATE_FITTED`/`CANDIDATE_SMALL` stay out of `FITTED`. `colour_induction_study.count_bar_ask()` is recorded in the stored report under `count_bar_ask` (`shipped: false`). Diagnosis: the refused set is exactly the 10 `count_bar` queries `2/1`, `2/5`, `2/13`, `2/19`, `2/23`, `2/26`, `2/29`, `3/19`, `4/20`, `4/28`; the shipped `ask_loop` over the 10 gives 0 right, 0 wrong, 10 refused, 11 asks, ending 9 `unsolved` with 0 survivors and `2/29` `ambiguous` with 27 survivors and `no_input` true; 8 of the 9 `unsolved` end on the first ask, the chosen probe holding colour 1 not in the query alone or with the query colour, and 0 survivors predict the true reply; `2/5` first probe colours `[5]` reply `5` leaves 26 `ambiguous` and the second probe colour `[1]` reply `5` leaves 0 `unsolved`; `2/29` first probe fallback F1 colours `[8]` reply `8` leaves 27 `ambiguous` with `no_input` true. With the count probes ahead of the existing pools, the new `count_ask_loop` answers the 10 right, 0 wrong, 0 refused, in 10 asks (1 each: `2/1` `303/000/000`→`33` 56 survivors; `2/5` fallback F1 `55000/...`→`5` 25; `2/13` `606/000/006`→`666` 52; `2/19` fallback F1 `3300/...`→`3` 29; `2/23` `909/000/000`→`99` 27; `2/26` `202/000/002`→`222` 52; `2/29` `808/000/008`→`888` 52; `3/19` `220/000/002`→`22` 25; `4/20` `303/000/000`→`33` 56; `4/28` `303/000/003`→`333` 52). On the 147 askable in-vocabulary queries it gives 147 right, 0 wrong, 0 refused, in 149 asks: at two demonstrations 94 right in 96 asks, at three 34 in 34, at four 19 in 19; 145 in 1 ask, 2 in 2 asks (`count_bar` 2/8 and 2/27); the shipped ask over the 147 stays 137 right, 0 wrong, 10 refused, 151 asks. In-vocabulary coverage rises from 1,183 right, 0 wrong, 167 refused to 1,330 right, 0 wrong, 20 refused of 1,350 (the 15 `untested` and 5 `unsolved` governed refusals remain); baseline tallies stay answered 1,183, unread 24, ambiguous 123, untested 15, unsolved 5. Controls pass: pool on `2/1` `330/000/003`, `303/000/003`, `303/000/000`, `[]` for an all-background query, first probe skipped when equal to the query, choice `None` with no survivor, 1 ask on `2/1` (`303/000/000`→`33`, 56 survivors), `max_asks=0` stays `ambiguous` with 0 asks, a no-output oracle adds no demonstration and keeps only no-output survivors, and the shipped `ask_loop` on `2/1` still ends `unsolved` in 1 ask. Shipped figures stay as Phase 501: stored ARC 10 right, 0 wrong, 40 refused; in vocabulary 1,183 right, 0 wrong, 167 refused of 1,350; outside 0 right, 0 wrong, 450 refused of 450; binary 200 of 200 both; invariant skipped 641,709 with 0 verdicts changed; live ask loop 137 right, 0 wrong, 151 asks; live Phase 487 conversation 1,320 right, 0 wrong, 30 refused. The stored report is retaken by its own writer and fresh (`source_digest c50ad837...03ff`) with a `count_bar_ask` block: 11 of 12 report marks (only L missed); the §19–§24 blocks are unchanged. Focused tests pass 106 (74 across six colour, ARC and wiring files, 31 in `test_colour_induction.py`; 32 across the three ask files). 0 float sites and 0 certain float divisions in changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim).*

*Last altered 24 December 2026 (Phase 501, `WORK.yaml` row `rule-induction`, `COLOUR_INDUCTION_STUDY.md` §24, marks H1–H5 and E1: 6 of 6 met. The declared asking continuation (local probes, the shipped ask and the readable frame probe) is measured on every in-vocabulary synthetic query the shipped gate refuses as ambiguous or unread, and nothing is shipped. The request names 148 refused queries; measured, 167 in-vocabulary queries are refused: 147 askable (24 unread, 123 ambiguous) and 20 governed (15 untested, 5 unsolved); 24 + 124 = 148 counts the 1 out-of-vocabulary ambiguous query with the 24 unread. `colour_induction_study.ask_coverage()` is recorded in the stored report under `ask_coverage` (`shipped: false`): the fixed chain local (`local_rule_ask_loop`, max_asks=12), shipped (`ask_loop`, max_asks=3) and frame (`frame_ask_loop`, max_asks=3) answers 137 right, 0 wrong, 10 still refused in 156 asks (10 local, 146 shipped, 0 frame): `more_local` 5, `shipped_after_local` 132, `frame_after_local` 0, `still_refused` 10. In-vocabulary coverage rises from 1,183 right, 0 wrong, 167 refused to 1,320 right, 0 wrong, 30 refused of 1,350. By demonstrations: 2: 94 askable, 87 right, 7 refused, 103 asks; 3: 34, 33, 1, 34; 4: 19, 17, 2, 19; ask histogram 1 ask 140, 2 asks 5, 3 asks 2. The 5 `more_local` are `gravity_down` 2/11 (3 asks) and `complete_h` 2/0 (1), 2/7 (1), 2/25 (3), 3/4 (1); the 10 still refused are all `count_bar` ambiguous (9 `unsolved`, 1 `ambiguous` with 27 survivors). Each stage alone on the 147: local 5 right, 0 wrong, 142 refused, 10 asks; shipped ask 137 right, 0 wrong, 10 refused, 151 asks; frame 0 right, 0 wrong, 147 refused, 0 asks; the chain answers the same 137 right as the shipped ask alone in 5 more asks. `reasoning/colour_induction.py` is unchanged, `FITTED` 9 families, `operators()` 35 and `chain_steps()` 11; shipped figures stay as Phase 500: stored ARC 10 right, 0 wrong, 40 refused; in vocabulary 1,183 right, 0 wrong, 167 refused of 1,350; outside 0 right, 0 wrong, 450 refused of 450; binary 200 of 200 both; invariant skipped 641,709 with 0 verdicts changed; live ask loop 137 right, 0 wrong, 151 asks; live Phase 487 conversation 1,320 right, 0 wrong, 30 refused. The stored report is retaken by its own writer and fresh (`source_digest 3a021771...5751`) with an `ask_coverage` block: 11 of 12 report marks (only L missed); the §19–§23 blocks are unchanged. Focused tests pass 105 (73 across six colour, ARC and wiring files, 30 in `test_colour_induction.py`; 32 across the three ask files). 0 float sites and 0 certain float divisions in changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim).*

*Last altered 23 December 2026 (Phase 500, `WORK.yaml` row `rule-induction`, `COLOUR_INDUCTION_STUDY.md` §23, marks H1, H2, H4, H5 and E1 met and H3 missed as written: 5 of 6 met. Demonstration-invariant refutation of wrong-but-fitting survivors is measured and not shipped. `reasoning/colour_induction.py` adds `invariant_breaks(pairs, query, output)` (labels in fixed order `shape`, `counts`, `new_colour` for invariants every demonstration keeps that the output breaks against the query; `()` for no output) and `refute_by_invariant(pairs, query, reading)` (removes fully read survivors with a break, keeps unread, no-output and no-break survivors, adds `refuted` as `{name, kind, breaks}`), both exported; `read_task`, `verdict`, `FITTED` 9 families, `operators()` 35 and `chain_steps()` 11 are unchanged. `colour_induction_study.invariant_refute()` is recorded in the stored report under `invariant_refute` (`shipped: false`, `decision: not_shipped`). With the shipped fitted set over the 1,800 synthetic queries: base 1,183 right, 0 wrong, 167 refused in vocabulary and 0 right, 0 wrong, 450 refused outside; refined 1,183 right, 0 wrong, 167 refused inside (the 4 `complete_h` right gains and 4 `chain4` right losses cancel) and 0 right, 1 wrong, 449 refused outside; 11 queries with 17 survivors refuted (9 wrong on the query, 8 right, including the true rule on 4 `chain4` queries), 9 changed queries (`complete_h` 3/4, 3/7, 3/12, 3/27 ambiguous to answered right; `chain4` 2/18, 2/25, 3/23, 4/15 answered to unsolved refused; `translate_right` 2/7 ambiguous to answered wrong); 10 accidental-invariant rows (`shape` 4, `counts` 2, `new_colour` 4). With `local_rule_3x3` added: refined 1,151 right, 0 wrong, 199 refused inside and 0 right, 1 wrong, 449 refused outside; 11 queries, 17 survivors refuted, 8 changed; own fits 41 (3 right, 6 wrong, 32 unread), 0 wrong fits refuted. With `local_rule_small` added: refined 1,173 right, 0 wrong, 177 refused inside and 0 right, 1 wrong, 449 refused outside; 12 queries, 18 survivors refuted, 10 changed including `complete_h` 3/17 refuted by `new_colour`; own fits 20 (5 right, 11 wrong, 4 unread), 1 wrong fit refuted (`complete_h` 3/17). On the 7 still-refused queries of §22 the local table breaks no demonstration invariant; the 50 stored ARC tasks read 10 right, 0 wrong, 40 refused before and after for all three fitted sets with 0 survivors refuted. H3 is missed as written: its pre-registered refined in-vocabulary tally (1,187 right, 163 refused) and its 0-right refuted clause were arithmetic slips (measured 1,183 right, 167 refused and 8 right), recorded in §23.1 without revision. The stored report is retaken by its own writer and fresh (`source_digest 7017dc65...fce5`) with an `invariant_refute` block: 11 of 12 report marks (only L missed); the §19–§22 blocks are unchanged. Focused tests pass 104 (72 across six colour, ARC and wiring files, 29 in `test_colour_induction.py`; 32 across the three ask files). 0 float sites and 0 certain float divisions in changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim).*

*Last altered 23 December 2026 (Phase 499, `WORK.yaml` row `rule-induction`, `COLOUR_INDUCTION_STUDY.md` §22, marks H1–H5 and E1: 6 of 6 met. A readable frame probe tests a wrong-but-fitting hypothesis sooner, and nothing is shipped. `reasoning/colour_induction.py` adds `frame_probe_pool` (frames of height and width 3 to 5 and a one-cell border of one colour 1..9, kept only when the local-rule candidate `local_rule_3x3` can fully read them), `frame_ask_choice` (first frame where the candidate's reply differs from another survivor's reply) and `frame_ask_loop` (asks while `ambiguous` and the candidate is present, adds the reply as a demonstration, drops only survivors with no output on a no-output reply, up to 3 asks); all three are exported and `ask_choice`, `ask_loop`, `ask_text` and the local-rule probe functions are unchanged. On the 3 `enclosed_fill` queries that needed 5 separating asks each in §20 the pool holds 4, 7 and 7 readable frames and one ask each answers right (`2/4` with `5555/5005/5005/5555`, `2/21` with `9999/9009/9009/9999`, `3/27` with `22222/20002/20002/22222`). All 7 still-refused queries of §20 are answered right, 0 wrong, 0 refused, in 29 asks (25 local, 1 shipped, 3 frame; 12 fewer than §20); counts `more_local` 3, `shipped_after_local` 1, `frame_after_local` 3. Nothing is shipped: `FITTED` 9 families, `operators()` 35, `chain_steps()` 11, and the shipped tallies stay as Phase 498: stored ARC 10 right, 0 wrong, 40 refused; in vocabulary 1,183 right, 0 wrong and 167 refused of 1,350 (414 of 450 at three demonstrations); outside 0 right, 0 wrong, 450 refused of 450; binary 200 of 200 both; invariant skipped 641,709 with 0 verdicts changed; chain 544 queries, 324,038 tried, 0 bounded, 64 states at most, 180 survivors; live ask loop 137 right, 0 wrong, 151 asks; live Phase 487 conversation 1,320 right, 0 wrong, 30 refused. The stored report is retaken by its own writer and fresh (`source_digest cb608235...7df9`) with a `frame_ask` block: 11 of 12 report marks (only L missed); the §19–§21 blocks are unchanged. Focused tests pass 103 (71 across six colour, ARC and wiring files, 28 in `test_colour_induction.py`; 32 across the three ask files). 0 float sites and 0 certain float divisions in changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim).*

*Last altered 23 December 2026 (Phase 498, `WORK.yaml` row `rule-induction`, `COLOUR_INDUCTION_STUDY.md` §21, marks H1–H5 and E1: 6 of 6 met. One candidate structured local-rule class with few parameters, `local_rule_small` (held as `CANDIDATE_SMALL`, NOT in the shipped `FITTED`, which stays 9 families; `operators()` 35, `chain_steps()` 11), is measured and not shipped. It holds 728 rules in four shapes over the eight neighbours: `copy` (offset, 8 rules), `shadow` (offset and colour, 72), `trigger` (offset, source colour and output colour, 576) and `count` (threshold and colour, 72); the family fits to the tuple of consistent rules and a background cell is unread (`local rule at r,c`) where the consistent rules disagree. It fits 0 of the 50 stored tasks and the stored tally stays 10 right, 0 wrong and 40 refused; on the 1,800 synthetic queries it fits 20 queries and its own answer is 5 right, 11 wrong and 4 unread, and with it added the in-vocabulary set would read 1,172 right, 0 wrong and 178 refused (losing 11 answered queries; 334, 409 and 429 of 450 at two, three and four demonstrations), so it is measured and NOT shipped. Shipped figures stay as Phase 497: in vocabulary 1,183 right, 0 wrong and 167 refused of 1,350 (414 of 450 at three demonstrations); outside 0 right, 0 wrong, 450 refused of 450; binary 200 of 200 both; invariant skipped 641,709 with 0 verdicts changed; chain 544 queries, 324,038 tried, 0 bounded, 64 states at most, 180 survivors; live ask loop 137 right, 0 wrong, 151 asks; live Phase 487 conversation 1,320 right, 0 wrong, 30 refused. The stored report is retaken by its own writer and fresh (`source_digest 0bc3c731...a978`) with a `local_rule_small` block: 11 of 12 report marks (only L missed); the §19 and §20 blocks are unchanged. Focused tests pass 102 (70 across six colour, ARC and wiring files, 27 in `test_colour_induction.py`; 32 across the three ask files). 0 float sites and 0 certain float divisions in changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim).*

*Last altered 23 December 2026 (Phase 497, `WORK.yaml` row `rule-induction`, `COLOUR_INDUCTION_STUDY.md` §20, marks H1–H5 and E1: 6 of 6 met. Measurement only, nothing shipped: `colour_induction_study.local_rule_ask_needs()` works out what the 7 still-refused candidate-unread synthetic queries of Phase 496 need, using only the declared machinery. The refused set is `complete_h` 2/3 and 4/2, `recolour_by_size` 2/14 and `enclosed_fill` 2/4, 2/17, 2/21 and 3/27. 3 are answered right by more local probes alone (`complete_h` 2/3 in 6 asks, `complete_h` 4/2 in 4, `enclosed_fill` 2/17 in 4); `recolour_by_size` 2/14 needs 1 local ask (the candidate is refuted) and then 1 shipped ask; `enclosed_fill` 2/4 and 2/21 need 4 local asks and then 5 separating asks from the declared Phase 482–484 pools with the Phase 483 choice over the combined survivors, and `enclosed_fill` 3/27 needs 2 local asks and 5 separating asks. All 7 of 7 are answered right, 0 wrong, 0 refused, in 41 asks (25 local, 1 shipped, 15 separating). The candidate stays NOT shipped (`FITTED` 9 families, `operators()` 35, `chain_steps()` 11) and the shipped solver, ask machinery and tallies stay as Phase 496: stored ARC 10 right, 0 wrong, 40 refused; in vocabulary 1,183 right, 0 wrong, 167 refused of 1,350 (414 of 450 at three demonstrations); outside 0 right, 0 wrong, 450 refused of 450; binary 200 of 200 both; invariant skipped 641,709 with 0 verdicts changed; chain 544 queries, 324,038 tried, 0 bounded, 64 states at most, 180 survivors; live ask loop 137 right, 0 wrong, 151 asks; live Phase 487 conversation 1,320 right, 0 wrong, 30 refused. The stored report is retaken by its own writer and fresh (`source_digest 508187a0...6f7`) with a `local_rule_ask_needs` block: 11 of 12 report marks (only L missed); the §19 `local_rule_ask` block is unchanged (32 unread, 25 right, 0 wrong, 7 refused, 54 asks); focused tests pass 101 (69 across six colour, ARC and wiring files, 26 in `test_colour_induction.py`; 32 across the three ask files). 0 float sites and 0 certain float divisions in changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim).*

*Last altered 23 December 2026 (Phase 496, `WORK.yaml` row `rule-induction`, `COLOUR_INDUCTION_STUDY.md` §19, marks H1–H5 and E1: 5 of 6 met as written (H1, H3–H5 and E1 met; H2 missed on its no-output clause, which was mis-stated in the pre-registration and is recorded in §19: the `local_rule_3x3` candidate gives no output on the probe, so a no-output reply keeps it under the general rule and adds no demonstration). The local-neighbourhood ask of the Phase 495 candidate: `reasoning/colour_induction.py` adds `local_rule_pool` (one 3x3 probe grid per unread 3x3 neighbourhood key the candidate lacks on the query, in sorted key order), `local_rule_ask_choice` (first probe not yet asked) and `local_rule_ask_loop` (reads with the shipped families plus the candidate; while the verdict is `unread` because a `local_rule_3x3` survivor leaves neighbourhoods unread, asks the oracle for the first probe, adds a grid reply as a demonstration and reads afresh, up to 3 asks); `_outcome_info` and `_outcome_fn` take an optional `fitted` list; the candidate is NOT shipped (`FITTED` 9 families, `operators()` 35, `chain_steps()` 11) and the shipped ask machinery is unchanged. On the 1,800 synthetic queries 32 queries have the candidate leaving unread neighbourhoods on the query; with the task's own true rule as oracle at `max_asks=3` the ask gives 25 right, 0 wrong and 7 still refused in 54 asks (two demonstrations: 20 unread, 15 right, 0 wrong, 5 refused, 37 asks; three: 7, 6, 0, 1, 9; four: 5, 4, 0, 1, 8); `no_input` 0. On the seen stored task `396d80d7` the candidate leaves 16 neighbourhoods unread, the declared pool holds 16 distinct probes and the first is `177/777/777`, showing key `177777777` at its centre; stored tasks have no true rule so the ask is not run there (`asked: false`) and the stored ARC tally stays 10 right, 0 wrong, 40 refused. Shadow control: the two-1 query is unread with 4 unread keys and answered right in 2 asks at 3 asks, stays unread at `max_asks=0`, and the single-1 query takes 0 asks. Shipped figures stay as Phase 495: in vocabulary 1,183 right, 0 wrong, 167 refused of 1,350 (414 of 450 at three demonstrations); outside 0 right, 0 wrong, 450 refused of 450; binary 200 of 200 both; invariant skipped 641,709 with 0 verdicts changed; chain 544 queries, 324,038 tried, 0 bounded, 64 states at most, 180 survivors; live ask loop 137 right, 0 wrong, 151 asks; live Phase 487 conversation 1,320 right, 0 wrong, 30 refused. The stored report is retaken by its own writer and fresh (`source_digest 26007e36...9a49`) with a `local_rule_ask` block: 11 of 12 report marks (only L missed); focused tests pass 100 (68 across six colour, ARC and wiring files, 25 in `test_colour_induction.py`; 32 across the three ask files). 0 float sites and 0 certain float divisions in changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim).*

*Last altered 23 December 2026 (Phase 495, `WORK.yaml` row `rule-induction`, `COLOUR_INDUCTION_STUDY.md` §18, marks H1–H5 and E1: 6 of 6 met. One fitted 3x3 local background rule, `local_rule_3x3` (held as `CANDIDATE_FITTED`, NOT in the shipped `FITTED`, which stays 9 families; operators 35, chain steps 11), is measured on the seen 50 stored ARC tasks and the 1,800 synthetic queries. It fits only `396d80d7` (52 keys), whose test query leaves 16 neighbourhoods unread and whose leave-one-out test fails on both held-out pairs; the gate refuses it, so it answers 0 stored tasks right and 0 wrong and the stored tally stays 10 right, 0 wrong and 40 refused. With it added the in-vocabulary set would read 1,152 right, 0 wrong and 198 refused (405 of 450, 90.00 %, at three demonstrations), losing 31 answered queries; under the declared decision rule it is measured and NOT shipped. Shipped figures stay as Phase 494: in vocabulary 1,183 right, 0 wrong and 167 refused of 1,350 (414 of 450 at three demonstrations); outside 450 queries 0 right, 0 wrong, 450 refused; binary 200 of 200 both; invariant skipped 641,709 with 0 verdicts changed; chain 544 queries, 324,038 tried, 0 bounded, 64 states at most, 180 survivors; span 90 prevented and 15 cost; first take 2 wrong; eager 19 inside and 91 outside; statuses answered 1,183, unread 24, ambiguous 124, untested 105, unsolved 364, undefined 0. The stored report is retaken by its own writer and fresh (`source_digest 080b22ac...85d`) with a `local_rule_candidate` block: 11 of 12 marks, only L missed; ARC_AGI G6 and `arc_relation_graph.py` G6 stay 10 right, 0 wrong, 40 refused and the pins are unchanged; the live ask loop stays 137 right, 0 wrong, 151 asks and the live Phase 487 conversation over 1,350 queries reads 1,320 right, 0 wrong, 30 refused. Focused tests pass 99: 67 across six colour, ARC and wiring files (24 in `test_colour_induction.py`, 6 in `test_arc_agi.py`, 11 in `test_colour_conversation.py`, 8 in `test_colour_conversation_full.py`, 10 in `test_colour_route.py`, 8 in `test_wiring_round.py`) and 32 across the three ask files. 0 float sites and 0 certain float divisions in changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim).*

*Last altered 23 December 2026 (Phase 494, `WORK.yaml` row `rule-induction`, `COLOUR_INDUCTION_STUDY.md` §17, marks F1–F5 and E1: 6 of 6 met. One parameter-free line-drawing operator, `lines_to_hub`, joins `reasoning/colour_induction.py`: it takes the one 4-connected non-background object with more than one cell as the hub, draws a straight line of each single-cell marker's colour from the marker to the hub edge when the marker shares a hub row or column, leaves unaligned markers alone, and returns no output when there is not exactly one hub or a line would cross another object; it is tried as a single operator only (`composes=False`; operators 35, chain steps 11, composable list 32). On the seen 50 stored ARC tasks (no held-out claim) the solver reads 10 right, 0 wrong and 40 refused: `d43fd935` is the new right task and the other nine right tasks are unchanged; `tool arc d43fd935` is right; `ARC_AGI_STUDY.md` G6 and §8 and `arc_relation_graph.py` G6 are restated, dated. In vocabulary the figures stay 1,183 right, 0 wrong and 167 refused of 1,350, with 414 of 450 (92.00 %) at three demonstrations; outside the vocabulary 450 queries stay 0 right, 0 wrong and 450 refused; binary 200 of 200 both; invariant reading skipped 641,709 hypotheses over 1,800 queries with 0 verdicts changed; chain tier stays 544 queries, 324,038 tried, 0 bounded, 64 states at most and 180 survivors; span rule prevented 90 and cost 15; first take gives 2 wrong; eager gives 19 wrong inside and 91 outside; statuses answered 1,183, unread 24, ambiguous 124, untested 105, unsolved 364, undefined 0. The stored report is retaken by its own writer and fresh (`source_digest fda360ee...2eb`): 11 of 12 marks, only L missed; the Phase 481 pins in `colour_conversation.py`, `test_arc_agi.py`, `test_colour_route.py` and `test_colour_conversation_full.py` carry the ten ARC names; the live ask loop stays 137 right, 0 wrong, 151 asks and the live Phase 487 conversation over 1,350 queries reads 1,320 right, 0 wrong, 30 refused. Focused tests pass 98: 66 across six colour, ARC and wiring files (23 in `test_colour_induction.py`, 6 in `test_arc_agi.py`, 11 in `test_colour_conversation.py`, 8 in `test_colour_conversation_full.py`, 10 in `test_colour_route.py`, 8 in `test_wiring_round.py`) and 32 across the three ask files. 0 float sites and 0 certain float divisions in changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim).*

*Last altered 23 December 2026 (Phase 493, `WORK.yaml` row `rule-induction`, `COLOUR_INDUCTION_STUDY.md` §16, marks K1–K5 and E1: 6 of 6 met. One parameter-free per-object operator, `lift_objects`, joins `reasoning/colour_induction.py`: it moves each 4-connected non-background object up by its own height, keeps the shape, returns no output when a move would leave the grid or overlap another object, and is tried as a single operator only (`composes=False`; operators 34, chain steps 11, composable list 32). On the seen 50 stored ARC tasks (no held-out claim) the solver reads 9 right, 0 wrong and 41 refused: `5521c0d9` is the new right task and the other eight right tasks are unchanged; `tool arc 5521c0d9` is right; `ARC_AGI_STUDY.md` G6 and §8 and `arc_relation_graph.py` G6 are restated, dated. In vocabulary the figures stay 1,183 right, 0 wrong and 167 refused of 1,350, with 414 of 450 (92.00 %) at three demonstrations; outside the vocabulary 450 queries stay 0 right, 0 wrong and 450 refused; binary 200 of 200 both; invariant reading skipped 640,627 hypotheses over 1,800 queries with 0 verdicts changed; chain tier stays 544 queries, 324,038 tried, 0 bounded, 64 states at most and 180 survivors; span rule prevented 90 and cost 15; first take gives 2 wrong; eager gives 19 wrong inside and 91 outside; statuses answered 1,183, unread 24, ambiguous 124, untested 105, unsolved 364, undefined 0. The stored report is retaken by its own writer and fresh (`source_digest 5efb3c6c...d14`): 11 of 12 marks, only L missed; the Phase 481 pins in `colour_conversation.py`, `test_arc_agi.py`, `test_colour_route.py` and `test_colour_conversation_full.py` carry the nine ARC names; the live ask loop stays 137 right, 0 wrong, 151 asks and the live Phase 487 conversation over 1,350 queries reads 1,320 right, 0 wrong, 30 refused. Focused tests pass 97: 65 across six colour, ARC and wiring files (22 in `test_colour_induction.py`, 6 in `test_arc_agi.py`, 11 in `test_colour_conversation.py`, 8 in `test_colour_conversation_full.py`, 10 in `test_colour_route.py`, 8 in `test_wiring_round.py`) and 32 across the three ask files. 0 float sites and 0 certain float divisions in changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim).*

*Last altered 23 December 2026 (Phase 492, `WORK.yaml` row `rule-induction`, `COLOUR_INDUCTION_STUDY.md` §15, marks J1–J5 and E1: 6 of 6 met. The bounded chain ladder of three and four steps joins `reasoning/colour_induction.py`: 11 costed cell-permutation steps, deepened one step at a time only when the lower tiers leave the task with no survivor, states merged by output on every demonstration and the query, every extension counted and a declared bound of 64 distinct states after a step (over the bound the tier stops and discards its readings). The fresh in-vocabulary families `chain3` (three steps) and `chain4` (four steps) join `reasoning/colour_induction_study.py`, each answered 90 right, 0 wrong and 0 refused; in vocabulary 1,350 queries read 1,183 right, 0 wrong and 167 refused, with 414 of 450 (92.00 %) at three demonstrations (C1 and C2 stay true); outside the vocabulary 450 queries stay 0 right, 0 wrong and 450 refused (C3 stays true); the 50 stored ARC tasks stay 8 right, 0 wrong and 42 refused; invariant reading skipped 639,545 hypotheses over 1,800 queries with 0 verdicts changed; span rule prevented 90 and cost 15; chain tier tried 324,038 extensions on 544 queries with 0 bounded and 64 states at most; first take gives 2 wrong; eager gives 19 wrong inside and 91 outside; statuses answered 1,183, unread 24, ambiguous 124, untested 105, unsolved 364, undefined 0; binary 200 of 200. The stored report is retaken by its own writer and fresh (`source_digest 25ea013a...776`): 11 of 12 marks, only L missed; the Phase 481 pins in `colour_conversation.py`, `test_colour_route.py` and `test_colour_conversation_full.py` are restated, dated; the live ask loop stays 137 right, 0 wrong, 151 asks and the live Phase 487 conversation over 1,350 queries reads 1,320 right, 0 wrong, 30 refused. Focused tests pass 96: 64 across six colour, ARC and wiring files (21 in `test_colour_induction.py`, 6 in `test_arc_agi.py`, 11 in `test_colour_conversation.py`, 8 in `test_colour_conversation_full.py`, 10 in `test_colour_route.py`, 8 in `test_wiring_round.py`) and 32 across the three ask files. 0 float sites and 0 certain float divisions in changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim).*

*Last altered 23 December 2026 (Phase 491, `WORK.yaml` row `rule-induction`, `COLOUR_INDUCTION_STUDY.md` §14, marks Z1–Z5 and E1: 6 of 6 met. The fresh out-of-vocabulary span-rule family `recolour_by_exact_size` joins the set: on all 90 of its queries four fitted families fit the demonstrations, are fully read and agree on the same wrong output while their leave-one-out tests fail, so the shipped gate refuses every query as `untested` (0 right, 0 wrong, 90 refused) and the solver without the span rule answers all 90 wrong. The span rule prevents 90 wrong answers while its cost stays 15, so C4 is now met. The out-of-vocabulary set is 5 families and 450 queries: each reads 0 right, 0 wrong and 90 refused, so C3 stays true; in vocabulary the figures are unchanged at 1,003 right, 0 wrong and 167 refused of 1,170, with 354 of 390 at three demonstrations (C1 and C2 stay true); the 50 stored ARC tasks stay 8 right, 0 wrong and 42 refused; invariant reading skipped 627,650 hypotheses over 1,620 queries with 0 verdicts changed; first take gives 2 wrong; eager gives 19 wrong inside and 91 outside; statuses answered 1,003, unread 24, ambiguous 124, untested 105, unsolved 364, undefined 0; binary 200 of 200. The stored report is retaken by its own writer and fresh (`source_digest 2196f4de...679`): 11 of 12 marks, only L missed; the Phase 481 pins in `colour_conversation.py`, `test_colour_route.py` and `test_colour_conversation_full.py` are restated to the new sets, dated; the live ask loop and live Phase 487 conversation over 1,170 queries stay 137 right, 0 wrong, 151 asks and 1,140 right, 0 wrong, 30 refused. Focused tests pass 94: 62 across six colour, ARC and wiring files (19 in `test_colour_induction.py`, 6 in `test_arc_agi.py`, 11 in `test_colour_conversation.py`, 8 in `test_colour_conversation_full.py`, 10 in `test_colour_route.py`, 8 in `test_wiring_round.py`) and 32 across the three ask files. 0 float sites and 0 certain float divisions in changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim).*

*Last altered 23 December 2026 (Phase 490, `WORK.yaml` row `rule-induction`, `COLOUR_INDUCTION_STUDY.md` §13, marks Y1–Y5 and E1: 6 of 6 met. `count_bar` moves into the in-vocabulary set and the fresh out-of-vocabulary family `diagonal_line` replaces it, so C3 still tests a rule outside the vocabulary after `bar_of_objects`. The in-vocabulary set is 13 families and 1,170 queries: 1,003 right, 0 wrong and 167 refused (`count_bar` 65 right, 0 wrong and 25 ambiguous of 90), with 354 of 390 at three demonstrations (90.77 %, C2 met). The out-of-vocabulary set is 4 families and 360 queries: `translate_right`, `extend_right`, `hollow` and `diagonal_line` each 0 right, 0 wrong and 90 refused, so C3 stays met; all 90 `diagonal_line` queries are unsolved refusals. The 50 stored ARC tasks stay 8 right, 0 wrong and 42 refused; invariant reading skipped 532,520 hypotheses over 1,530 queries with 0 verdicts changed; span rule prevented 0 and cost 15; first take gives 2 wrong; eager gives 19 wrong inside and 1 outside; statuses answered 1,003, unread 24, ambiguous 124, untested 15, unsolved 364, undefined 0; binary 200 of 200. The stored report is retaken by its own writer and fresh (`source_digest 83e21793...d6c`): 10 of 12 marks, C4 and L missed; the Phase 481 pins in `colour_conversation.py`, `test_colour_route.py` and `test_colour_conversation_full.py` are restated to the new sets, dated; the live ask loop over 1,170 queries reads 137 right, 0 wrong and 151 asks and the live Phase 487 conversation reads 1,140 right, 0 wrong and 30 refused, while stored Phase 487 stays the 1,080 record. Focused tests pass 93: 61 across six colour, ARC and wiring files (18 in `test_colour_induction.py`, 6 in `test_arc_agi.py`, 11 in `test_colour_conversation.py`, 8 in `test_colour_conversation_full.py`, 10 in `test_colour_route.py`, 8 in `test_wiring_round.py`) and 32 across the three ask files. 0 float sites and 0 certain float divisions in changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim).*

*Last altered 23 December 2026 (Phase 489, `WORK.yaml` row `rule-induction`, `COLOUR_INDUCTION_STUDY.md` §12, marks X1–X5 and E1: 6 of 6 met. One exact operator, `bar_of_objects`, counts 4-connected non-background objects of the one non-background colour and draws a one-row bar of that count; `bar_of_cells` keeps its cell-count meaning. On the 90 `count_bar` out-of-vocabulary queries it gives 65 right, 0 wrong and 25 ambiguous refusals (was 28 right, 10 wrong and 52 refused), so outside the vocabulary reads 65 right, 0 wrong and 295 refused of 360 and C3 is now met. The 50 stored ARC tasks stay 8 right, 0 wrong and 42 refused; in vocabulary 938 right, 0 wrong and 142 refused of 1,080; coverage at three demonstrations 332 of 360; invariant reading skipped 520,550 hypotheses over 1,440 queries with 0 verdicts changed; span rule prevented 0 and cost 15; first take gives 2 wrong; statuses answered 1,003, unread 24, ambiguous 124, untested 15, unsolved 274, undefined 0; binary 200 of 200. The stored report is retaken by its own writer and fresh (`source_digest ba4d0d91...f2c`): 10 of 12 marks, C4 and L missed; the Phase 481 pins in `colour_conversation.py`, `test_colour_route.py` and `test_colour_conversation_full.py` are restated, dated. Focused tests pass 60 across six colour, ARC and wiring files (17 in `test_colour_induction.py`, 6 in `test_arc_agi.py`, 11 in `test_colour_conversation.py`, 8 in `test_colour_conversation_full.py`, 10 in `test_colour_route.py`, 8 in `test_wiring_round.py`) and 32 across the three ask files. 0 float sites and 0 certain float divisions in changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim).*

*Last altered 23 December 2026 (Phase 488, `WORK.yaml` row `rule-induction`, `COLOUR_INDUCTION_STUDY.md` §11, marks W1–W5 and E1: 6 of 6 met. Three exact families widen `reasoning/colour_induction.py`: `tile_turn` (2×2 tiling of the four quarter turns on a square grid), `swap_in_objects` (swap the two colours inside each connected two-colour object) and `enclosed_fill_by_size` (enclosed fill colour as a function of region cell count, with a one-colour default). On the seen 50 stored ARC tasks (development measurement only, no held-out claim) the solver answers 8 right (`00dbd492` under `enclosed_fill_by_size`, `1e0a9b12`, `45737921` under `swap_in_objects`, `7953d61e` under `tile_turn`, `a85d4709`, `ae58858e`, `b91ae062`, `d631b094`), 0 wrong and 42 refused (5 right and 45 refused before the round). The stored report is retaken by its own writer and fresh (`source_digest 093bc572...73a`): 9 of 12 marks, C3, C4 and L missed; in vocabulary 938 right, 0 wrong, 142 refused of 1,080; outside 28 right, 10 wrong, 322 refused of 360; coverage at three demonstrations 332 of 360; invariant reading skipped 498,534 hypotheses over 1,440 queries with 0 verdicts changed; span rule prevented 0 and cost 15; statuses answered 976, unread 24, ambiguous 105, untested 15, unsolved 319, undefined 1; binary tasks 200 of 200 unchanged. `ARC_AGI`'s mark G6 and `test_arc_agi.py` are restated to 8 right, 0 wrong, 42 refused, dated. Focused tests pass 59 across six colour, ARC and wiring files (16 in `test_colour_induction.py`, 6 in `test_arc_agi.py`, 11 in `test_colour_conversation.py`, 8 in `test_colour_conversation_full.py`, 10 in `test_colour_route.py`, 8 in `test_wiring_round.py`); the three ask files pass 32 more; `colour_conversation.py`'s `EXPECTED_PHASE_481` ARC list is restated to the eight tasks of the retaken report, and the stored Phase 487 report's marks and fixed tool checks stay unchanged; 0 float sites and 0 certain float divisions in the changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim).*

*Last altered 23 December 2026 (Phase 484, `WORK.yaml` row `rule-induction`, `COLOUR_ASK_POOL_STUDY.md`, marks S1–S8 and E1: 8 of 8 met. The two-probe fallback ask on colour induction: `reasoning/colour_induction.py` adds `fallback_pool` — a two-cell bar of the query's first non-background colour (or the Phase 482 mark when the query has none) and a two-cell pair of two distinct colours (F1, F2), at most two grids of the query's shape — examined by `ask_choice` only when the declared Phase 482 and 483 pool holds no usable grid; `ask_loop` gains `fallback=False` for the unchanged control. On the 1,080 in-vocabulary queries the ask loop with the true rule as oracle answers all 122 ambiguous or unread refusals right within three asks, 0 wrong, 0 still refused, in 123 asks (121 right in one ask; `mirror_h` seed 2024 right in two asks by the fallback two-colour grid `120/000`; `recolour_by_size` seed 2023 right in one ask by the fallback bar `990000/...` of colour 9); with the fallback disabled the loop gives the Phase 483 tally exactly (120 right, 0 wrong, 2 still refused) with 120 of 120 ask traces unchanged; 111 separating asks and 24 reading asks with 0 exceptions; the largest pool is 23 candidate grids (bound 23 per ask, 69 per query over at most three asks). The new report `_derived/colour_ask_pool_report.json` is stored on 23 December 2026 (8 of 8 marks); the Phase 481 report is retaken by its own writer and fresh with figures unchanged (938 right, 0 wrong, 142 refused of 1,080; 28 right, 10 wrong, 322 refused outside; 5 of 50 ARC tasks right; 9 of 12 marks); the Phase 483 and Phase 482 reports are unchanged as those rounds' records. Focused tests pass 11 in `test_colour_ask_pool.py` (59 with the older colour files and wiring round); 0 float sites and 0 certain float divisions in the changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim).*

*Last altered 23 December 2026 (Phase 487, `WORK.yaml` row `rule-induction`, `COLOUR_CONVERSATION_FULL_STUDY.md`, marks M1–M8, P1–P4 and E1: 13 of 13 met. The colour conversation over the 1,080 in-vocabulary queries after the Phase 486 route fix answers 1,060 right, 0 wrong and 20 governed refused (15 `untested`, 5 `unsolved`); `enclosed_fill` seed 3008 is answered right with no question; the answered-baseline block reads 938 right, 0 wrong, 0 refused (was 937 right, 0 wrong, 1 refused: the named task); 123 questions held on 122 tasks (111 to settle, 12 to read), all matching `ask_choice`, 0 on the 958 non-refusals; 123 replies, 122 right, 0 wrong, 0 still refused (121 one-reply, `mirror_h` seed 2024 in two, `recolour_by_size` seed 2023 in one); 123 of 123 bindings and rewrites clean; fixed dialogues, stack scripts, non-grid controls, fixed tool tasks and ask loop unchanged (122 right, 0 wrong, 123 asks; largest pool 23 grids). The new report `_derived/colour_conversation_full_report.json` is stored on 23 December 2026 (9 of 9 report marks); the Phase 485 report stays unchanged at 1,059 right and 21 refused; the Phase 486 report stays unchanged (8 of 9 marks, N3 missed); the Phase 481 report is fresh with figures unchanged (938 right, 0 wrong, 142 refused in; 28 right, 10 wrong, 322 refused out; binary 200/200; 5 of 50 ARC right; 9 of 12 marks, missed C3, C4, L); Phases 482–484 are unchanged. Part B levels the language pins to the live harvest after this round's manifest: 1,876 records (45 prose, 541 YAML including 362 study manifests, 87 derivations, 1,290 structured); `yaml_tag_tasks` `YAML_MINIMUM` 535 to 541 and `STUDY_MINIMUM` 356 to 362; `nl_composition_tasks` yaml minimum 541; the 12 language test files and `test_wiring_round.py` re-pinned; the 12 stored language reports re-taken by their own writers and fresh; the 12 language test files pass with 0 failed. Focused tests pass 8 in `test_colour_conversation_full.py`; 0 float sites and 0 certain float divisions in the changed code modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim).*

*Last altered 23 December 2026 (Phase 486, `WORK.yaml` row `rule-induction`, `COLOUR_ROUTE_STUDY.md`, marks N1–N8 and E1: 8 of 9 met, N3 missed as declared. Routing a shape-mixed task to the colour solver: `reasoning/colour_induction.py` changes `is_colour_task` so a task is a colour task when some cell is not 0 or 1, when its grids do not all share one shape, or when a demonstration changes shape; `runtime/toolbox.py` names grids of different shapes in `_colour_reason`. The named task `enclosed_fill` seed 3008 at three demonstrations has colours 0 and 1 and four grids of shapes 7×7, 5×7, 5×5 and 6×7; the old rule returned false and the binary pipeline kit refused it (`unsolved`, tried 0, `grids differ in shape`); the new rule routes it to the colour solver and `tool induce` answers `0001110/0001110/0001110/0001110/0001110/0001110` right. Over the 1,080 in-vocabulary queries the new rule counts 1,080 colour tasks (old 1,079); through `induce_tool_text` the measurement reads 938 right, 0 wrong, 142 refused (98 ambiguous, 24 unread, 15 `untested`, 5 `unsolved`; old 937 right, 0 wrong, 143 refused), and the baseline statuses stay 938/98/24/15/5. N3 declared 1,060 right, 0 wrong and 20 refused; that prediction wrongly counted the 122 conversation replies of Phase 485 as tool answers, so N3 is missed and is the finding; the other eight marks are met. The 200 pipeline-kit binary queries are unchanged (`same_router` 200, `same_tool` 200, `routed_to_colour` 0, 0 shape-mixed; pipeline 191 answered, 9 ambiguous); the fixed tool tasks, the ask loop (122 right, 0 wrong, 123 asks), the named task through a fresh `Conversation` and the Phase 485 stored report are unchanged; out-of-vocabulary 7 `hollow` tasks move to colour (353 to 360). The new report `_derived/colour_route_report.json` is stored on 23 December 2026 (8 of 9 marks); the Phase 481 report is retaken by its own writer and fresh with figures unchanged (938 right, 0 wrong, 142 refused in; 28 right, 10 wrong, 322 refused out; binary 200/200; 5 of 50 ARC right; 9 of 12 marks, missed C3, C4, L); the Phase 482, 483, 484 and 485 reports are unchanged. Focused tests pass 10 in `test_colour_route.py` (75 tests with the colour, pipeline-kit, ARC and wiring files); 0 float sites and 0 certain float divisions in the changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim).*

*Last altered 23 December 2026 (Phase 485, `WORK.yaml` row `rule-induction`, `COLOUR_CONVERSATION_STUDY.md`, marks H1–H8 and E1: 8 of 8 met. Holding the colour-induction ask open in the conversation and reading the reply back as a demonstration: `runtime/colour_question.py` builds the colour question record from the Phase 482–484 ask choice, parses one grid reply (rows of digits 0–9 of equal width, separated by `/`) and appends the demonstration before the query; `runtime/conversation.py` holds the colour question on a refused `tool induce` turn, binds a grid reply through the Phase 173 stack rules unchanged and rewrites the reply turn to the same task with `; X -> Y` inserted. Over the 1,080 in-vocabulary queries the conversation holds 123 questions on the 122 ambiguous or unread refusals (111 to settle, 12 to read), all matching `ask_choice` input and mode, 0 on the 958 non-refusals; with the task's true rule replying, 122 of 122 refusals are answered right with 0 wrong, 0 still refused, in 123 replies (121 one-reply; `mirror_h` seed 2024 right in two replies `100/000` then `120/000`; `recolour_by_size` seed 2023 right in one reply); 123 of 123 bindings and rewritten texts are parse-clean; through `tool induce` 1,059 right, 0 wrong, 21 refused (20 governed plus `enclosed_fill` seed 3008 refused by the pre-existing binary route of `tool induce` because `is_colour_task` is false there); the Phase 173 stack scripts and non-grid controls hold; the ask loop stays 122 right, 0 wrong, 123 asks and the largest pool 23 grids. The new report `_derived/colour_conversation_report.json` is stored on 23 December 2026 (8 of 8 report marks); the Phase 481 report is fresh with figures unchanged (no file in its source digest changed); the Phase 484, 483 and 482 reports are unchanged as those rounds' records. Focused tests pass 11 in `test_colour_conversation.py` (152 tests and 36 subtests with the conversation, colour and wiring files); 0 float sites and 0 certain float divisions in the changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim).*

*Last altered 23 December 2026 (Phase 483, `WORK.yaml` row `rule-induction`, `COLOUR_ASK_READ_STUDY.md`, marks R1–R8 and E1: 8 of 8 met. The corrected reading ask on colour induction: `reasoning/colour_induction.py` changes the reading choice of `ask_choice` so a candidate triggers the unread parameter the query needs (the fitted family's missing labels on the candidate meet the query's unread labels), ranks by fully read survivors then labels hit then deciding split, records on each ask what it triggered and resolved, and states the missing parameter in the reading sentence of `tool induce`. On the 1,080 in-vocabulary queries the ask loop with the true rule as oracle answers 120 of the 122 ambiguous or unread refusals right within three asks, 0 wrong, 2 still refused (both ambiguous), in 121 asks; all 120 right answers took one ask; the pool held an input at the first ask for 121 of 122; all 24 baseline unread queries answered right with 0 still unread; 109 separating asks and 24 reading asks with 0 exceptions. The new report `_derived/colour_ask_read_report.json` is stored on 23 December 2026 (8 of 8 marks); the Phase 481 report is retaken by its own writer and fresh with figures unchanged (938 right, 0 wrong, 142 refused of 1,080; 28 right, 10 wrong, 322 refused outside; 5 of 50 ARC tasks right; 9 of 12 marks); the Phase 482 report is unchanged as that round's record. Focused tests pass 11 in `test_colour_ask_read.py` (40 with the older colour files); 0 float sites and 0 certain float divisions in the changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim).*

*Last altered 23 December 2026 (Phase 482, `WORK.yaml` row `rule-induction`, `COLOUR_ASK_STUDY.md`, marks Q1–Q8 and E1: 7 of 8 met, Q5 missed. Asking for the separating example on colour-induction tasks: `reasoning/colour_induction.py` gains `candidate_pool`, `ask_choice`, `ask_text` and `ask_loop`; an ambiguous or unread refusal of `tool induce` names one further grid and puts it in figures as `ask`; a no-output reply is counted as a reply of its own. On the 1,080 in-vocabulary queries of the stored generator the ask loop with the true rule as oracle answers 109 of the 122 ambiguous or unread refusals right within three asks, 0 wrong, 13 still refused, in 130 asks; all 109 right answers took one ask; the pool holds an input at the first ask for 118 of 122. Q1–Q4 and Q6–Q8 are met and Q5 is missed: 6 separating asks on `colour_map` read unread parameters instead of removing a survivor, and 19 reading asks left the query unread. The new report `_derived/colour_ask_report.json` is stored on 23 December 2026 (7 of 8 report marks); the Phase 481 report is retaken by its own writer and fresh with figures unchanged (938 right, 0 wrong, 142 refused of 1,080 in vocabulary; 28 right, 10 wrong, 322 refused outside; 5 of 50 ARC tasks right; 9 of 12 marks). Focused tests pass 10 in `test_colour_ask.py`, 13 in `test_colour_induction.py` and 6 in `test_arc_agi.py`; 0 float sites and 0 certain float divisions in the changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim).*

*Last altered 23 December 2026 (Phase 481, `WORK.yaml` row `rule-induction`, `COLOUR_INDUCTION_STUDY.md` §10, marks V1–V5 and E1: 5 of 6 met, V3 missed. Three exact families widen `reasoning/colour_induction.py`: `scale_by_distinct` scales each cell by the number of distinct non-background colours; `bar_of_cells` gives one row of the single non-background colour with length equal to the count of non-background cells; `row_marker_colour` fits the solid row colour from each row's marker column and leaves an unseen marker column or a row with two markers unread. On the seen 50 stored ARC tasks (development measurement only, no held-out claim) the solver answers 5 right (`1e0a9b12`, `a85d4709`, `ae58858e`, `b91ae062`, `d631b094`), 0 wrong and 45 refused (2 right and 48 refused before the round). The stored report is retaken by its own writer and fresh (source digest `5ff64132...ee4`): 9 of 12 marks, R2 and R3 now met, C3, C4 and L missed; in vocabulary 938 right, 0 wrong, 142 refused of 1,080; outside 28 right, 10 wrong, 322 refused of 360; coverage at three demonstrations 332 of 360; invariant reading skipped 443,506 hypotheses over 1,440 queries with 0 verdicts changed; span rule prevented 0 and cost 15; binary tasks 200 of 200 unchanged. V3 is missed because 10 `count_bar` queries answer wrong outside the vocabulary (2 before the round). `ARC_AGI`'s mark G6 and `test_arc_agi.py` are restated to 5 right, 0 wrong, 45 refused, dated. Focused tests pass 13 in `test_colour_induction.py` and 6 in `test_arc_agi.py`; 0 float sites and 0 certain float divisions in the changed modules; `source_material/` unchanged; no label, calibration gate G1–G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check run and no Lean claim).*

*Last altered 23 December 2026 (Phase 480, `WORK.yaml` row `machine-reading`, `CARRIED_READ_STUDY.md` §7.48, marks T1-T4, C1, C2, R1-R3, P1 and E1 met 11 of 11: the `probability` (right, wrong and refused) and `confidence` (distances 0..3) substrate facts at bit-flip rate 1/6 are said as GLM-BAT certificate chains in seven declared questions, admitted with one certificate step computed at step 1 and no carried step, values 1968860626220703125/4738381338321616896, 135058510117950419/526486815369068544, 379393095956875/1156831381426176, 59604644775390625/59721088187109376, 2384185791015625/2426206139109376, 95367431640625/109509593829376 and 3814697265625/8213064011776, programs 176,468, 176,423, 176,423, 151,719, 168,085, 176,287 and 180,324 machine steps, largest 180,324 and all seven sum to 1,205,729, a lie at the last step refused at step 1, the gate on and off leaves all seven answers unchanged, six rate-1/7 controls return no chain and probability right and wrong at 1/6 in one program walk the census once at 176,834 steps; the new typed planner frame `source-refusal` refuses the five declared why-shaped sky wordings as a named refusal naming the 4 declared source tables (184 rows: element, molecule, fixed_point, substance_point), the content words and the cause word \"no register\"; grounded why controls keep no plan from the frame and the gold answer stays 79; the reach probe stays 33 of 34 correct, 0 wrong and 1 refused canonical and paraphrased, 34 of 34 stable, with `nl-unknown` read by the typed planner under plan `source-refusal` and empty faculty (by reader canonical typed planner 23 correct, 0 wrong, 1 refused, nl composition 3, frames 7, grammar key gone; by frame `source-refusal` 1; plans named 24 canonical, 25 paraphrased); grammar-alone probe unchanged (2 correct, 1 wrong, 31 refused canonical / 2 correct, 0 wrong, 32 refused paraphrased, 31 stable; the pre-registered 0 wrong wording is corrected in §7.48); stale rate-1/6 controls move to 1/7; the typed-plans cache is refreshed (digest e53e2bf8b826031fb09c9b6ba6668805fd83d04c1904f56dc3637acf1dbc2510); changed modules 0 float sites and 0 float divisions; focused tests pass (5 + 80 tests and 17 subtests); no label, calibration gate G1-G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; `source_material/` bytes unchanged; no held check run and no Lean verification is claimed; next tasks: parked owner items only).*

*Last altered 23 December 2026 (Phase 479, `WORK.yaml` row `machine-reading`, `WIRING_ROUND_STUDY.md`, marks R1-R8 met 8/8: one wiring round wires the three supplied VNA S11(f) traces and the supplied RGB audio and puzzle inputs into the GLM as exact, hash-checked answer surfaces, repairs the reasoning wiring census and adds an availability census. `formula_wheel_vna.py` reads `short.s1p` (201/201 points exactly `-1 + 0j`), `delay_short.s1p` (201 points) and `ring slot measured.s1p` (101/101 passive points) read-only; `rgb_inputs.py` reads the supplied mp3 (52 MPEG-1 Layer III frames, 256 kbps, 44,100 Hz, joint stereo, 59,904 frame samples, duration `1664/1225` s, no PCM decode) and `puzzles.csv` (1,000 rows, 30,415 tokens matching both Step 41 stored views 1,000/1,000); `rgb_working` gains the `inputs` topic; 17 undeclared reasoning modules are declared in `MEASUREMENT_ONLY` with reasons and the stale `hidden_memory` declaration is removed; `wiring_availability.py` and `tool wiring availability` measure 104 tools, 104/104 modules import, 91/91 tool study refs exist, 241 openings covering 85 tools, 356 study manifests (329 resolvable, 27 no dotted name, 0 unresolved), 66 intake records (`glm_use` 27 pass, 39 none), 17 ToDo with 2 never run (`lean_recovery`, `lean_to_add`), and the clean reasoning census 385 modules, 309 reached, 76 declared, 0 undeclared, 0 stale (the pre-registration predicted 384 and 308 because it counted two new modules; three were added, recorded in R6). New tools: `formula wheel vna`, `wiring availability`, `rgb working inputs`; English openings added; `intake use formula_wheel` and `intake use rgb_study` pass. Live harvest 1,870 records (45 prose, 535 YAML including 356 study manifests, 87 derivations, 1,290 structured) with `verify_harvest` ok True, 0 failed, checked = fresh_total = 1,870; `yaml_tag_tasks` `YAML_MINIMUM` 535, `STUDY_MINIMUM` 356, `TOTAL_RECORDS` 1,870 and `nl_composition_tasks` yaml minimum 535; 12 language test files and stored reports leveled and fresh. Supplied item bytes unchanged; 0 files changed under labels or calibration gates G1-G3; the iron catch test (`55.84` against `55.845`, D-021) and holds unchanged; no held check run and no Lean verification is claimed; next tasks: parked owner items including G1-G3 sign-off, `formula_wheel` Priority 2 blind ranking, `rgb_study` retakes/PCM decode/images/benchmarks, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, owner-side Lean build (Q-003) and standing-check release (Q-002).*)

*Last altered 22 December 2026 (Phase 478, `WORK.yaml` row `machine-reading`, `LANGUAGE_PIN_LEVEL_STUDY.md`, marks U1-U8 met 8/8: the other language test pins and stored reports are leveled to the live harvest in one housekeeping round (pre-registration commit `a03845ad`). The live harvest after this round's study manifest reads 1,869 records (45 prose, 534 YAML including 355 study manifests, 87 derivations and 1,290 non-prose, non-YAML records including the 87 derivations); `DH.verify_harvest` reads ok True, 0 failed, checked = fresh_total = records_total = 1,869 and derivations_rechecked 87. `STRUCTURED_TOTAL` rises from 1,214 to 1,290 in nine task modules; `yaml_tag_tasks` `YAML_MINIMUM` 445 -> 534, `STUDY_MINIMUM` 266 -> 355 and `TOTAL_RECORDS` 1,869; `nl_composition_tasks` `HARVEST_MINIMUMS` yaml 533 -> 534. The 12 test files (`test_language_sources.py`, `test_prose_definitions.py`, `test_prose_shapes.py`, `test_prose_codeblocks.py`, `test_prose_paragraphs.py`, `test_yaml_grammar.py`, `test_school_phrases.py`, `test_indefinite_integrals.py`, `test_yaml_aliases.py`, `test_yaml_nodes.py`, `test_yaml_tags.py` and `test_nl_composition.py`) pin 1,869, 534, 355, 1,290, 87, 362 and 356 and pass 298 of 298 tests (baseline 27 failed, 245 passed over the 11 language files). All 12 stored reports are re-taken by their own writers and fresh: `nl_composition` 8/8 marks with 0 minimum gaps, the other 11 6/6 marks with 0 missed, stored counts equal the live harvest. `NL_COMPOSITION_STUDY.md` Tier 0 and manifest leveled to 1,869 records; `study_manifest --check` 355 documents and 355 manifests current, `brief --check` 16 rows, 4 waiting on the owner, 355 manifests, `dates` sound, `intake check` 66 records 0 errors 17 notes OK, `git diff --check` clean. 0 files changed under `runtime/` or `evaluation/`; no label, calibration gate G1-G3, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check ran and no Lean verification is claimed; next task list: parked owner items, extend the Stepwise gap probe only if needed, or any new task the owner or the queue names).*

*Last altered 22 December 2026 (Phase 477, `WORK.yaml` row `machine-reading`, `HARVEST_COUNT_DRIFT_STUDY.md`, marks T1-T8 met 8/8: the queued `test_nl_composition.py` harvest count drift is repaired separately in pre-registration commit `e323d509` with no runtime or Stepwise change. The live harvest reads 1,868 records (45 prose, 533 YAML including 354 study manifests, 87 derivations and the same 1,213 structured records across the other sources); `HARVEST_MINIMUMS` yaml 445 -> 533 and derivations 11 -> 87; `test_nl_composition.py` pins total and verify totals 1,704 -> 1,868 and derivations rechecked 11 -> 87; stored `reasoning/_data/nl_composition_study.json` re-taken by its own writer and fresh (digest `537b2bd8...af08`), 8/8 marks, 0 failed source checks, minimum gaps 0, all five groups pass (10/10, 14/14, 14/14, 8/8, 8/8); `test_nl_composition.py` passes 26/26 (was 23 passed, 3 failed); `NL_COMPOSITION_STUDY.md` Tier 0 and manifest leveled to 1,868 records and 87 derivations; 0 files under runtime/ or evaluation/; no other stored report, label, calibration gate, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check ran and no Lean verification is claimed; the other language tests that still pin 1,704 are named for a later round only if the owner or queue asks; next task: level those other language tests only if asked, extend the gap probe only if needed, then parked owner items).*

*Last altered 22 December 2026 (Phase 476, `WORK.yaml` row `machine-reading`, `STEPWISE_CONDITION_REPAIR_STUDY.md`, marks R1-R8: 7 met, 1 missed at R3: the A4 repair is pre-registered (commit `2dbb82c8`) and implemented in `runtime/stepwise.py`: a condition `is <tool value> equal to <tool value>` builds one exact tool step for each side and an exact `compare` step with symbol `=`; tool refusal still refuses by name and never defaults to false. Six declared cases: C1 (A4) `26` in 5 steps `planned, planned, compare, lookup, choose`, tools `gates` x1 + `convergent` x1, branch `otherwise`; C2 true cross-tool equality `29` in 5 steps, `convergent` x2, branch `then`; C3 false cross-tool equality `26`, same shape, `convergent` x2, branch `otherwise`; C4 malformed `0xzz` tool side refused `UNKNOWN_STEP` naming `0xzz`, 0 steps; C5 old numeric equality `26` in 3 steps `planned, lookup, choose`; C6 old flag negation `29` in 3 steps; 0 confident-wrong; all 5 answered chains pass `chain_check` with 0 drift and non-empty gated programs; changed `runtime/stepwise.py` 0 float sites and 0 certain float divisions. R3 is marked missed because C2 and C3 branch steps are `literal` (their questions contain literal `29`/`26`), not the pre-registered `lookup`; the references, step count, tools and branches are exact, so this is a pre-registration shape error, not a repair failure. Full gap probe re-run in fresh interpreters: stored `_derived/stepwise_gap_probe_report.json` dated 2026-12-22 reads 12/12 correct, 0 gaps, 0 confident-wrong, chains gated yes, controls true, passed yes; A4 shape as C1; A1-A3, L1-L4 and U1-U4 unchanged. Focused `test_stepwise_condition_repair.py` (9) + `test_stepwise_gap_probe.py` (8) + `test_tool_verdicts.py` + `test_stepwise_health.py` pass 46 tests and 17 subtests. No other runtime or reasoning file changed; no label, other stored report, calibration gate G1-G3, queued `test_nl_composition.py` drift (`1863` vs `1704`), iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check ran and no Lean verification is claimed; next task is housekeeping for the `test_nl_composition.py` drift, then parked owner items).*

*Last altered 22 December 2026 (Phase 475, `WORK.yaml` row `machine-reading`, `STEPWISE_GAP_PROBE.md`, marks P1-P8 met 8/8: the adversarial multi-step gap probe ran 12 declared questions in fresh interpreters and reads 11/12 as declared, 1 named gap (A4), 0 confident-wrong. Branch cases: A1 `if the number of gate moves from 0x7 to 0x3 is equal to 2, the atomic number of copper, otherwise the atomic number of iron` -> `26` (3 steps, gates x1, `otherwise`); A2 `if 0xff is unreachable from 0x0, the atomic number of copper, otherwise the atomic number of iron` -> `29` (3 steps, gates x1, `then`); A3 nested conditional `if 0xff is unreachable from 0x0, if the number of gate moves from 0x7 to 0x3 is equal to 1, 29, otherwise 26, otherwise 1` -> `29` (5 steps, gates x2, branches `then, then`), so A3 is not a gap; A4 cross-tool condition `if the number of gate moves from 0x7 to 0x3 is equal to the numerator of convergent 1 of pi, the atomic number of copper, otherwise the atomic number of iron` is the one gap: refused `UNKNOWN_STEP` naming `numerator` and `convergent`, 0 steps, no answer. Loop-boundary cases: L1 bound 0 -> `3` (5 steps, convergent x2); L2 bound 1 -> `22/7` (7 steps, convergent x3); L3 rational `22/7` at bound 0 -> `3` (5 steps, convergent x2); L4 rational `355/113` at bound 1000 refused `UNKNOWN_STEP` naming `rational`; 0 wrong. Refusal/safety cases: U1 `UNIT_MISMATCH`; U2 `INCONSISTENT_GIVENS` naming `W1`; U3 `TOO_MANY_READINGS`; U4 malformed hex `0xzz` refused `UNKNOWN_STEP` naming `0xzz`; 0 answered. All 6 answered Stepwise chains pass `chain_check`, every ladder has 0 drift and a non-empty gated program, conservative control single question unread true, stored `_derived/stepwise_gap_probe_report.json` dated 2026-12-22 reads correct 11/12, gaps count 1, confident-wrong 0, chains gated yes, controls true, passed yes; `test_stepwise_gap_probe.py` 8 tests pass; changed module `evaluation/stepwise_gap_probe.py` 0 float sites and 0 float divisions; no runtime or reasoning file changed; no stored report, label, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check ran and no Lean verification is claimed; next task is a repair study for the A4 gap, with the queued `test_nl_composition.py` drift (`1863` vs `1704`) and calibration gates G1-G3 kept separate).*

*Last altered 22 December 2026 (Phase 472, `WORK.yaml` row `machine-reading`, `STEPWISE_HEALTH_STUDY.md`, marks W1-W8 met 8/8: the health check of the Stepwise Planner and one other multi-step path answers 7 of 7 declared multi-step questions and refuses 4 of 4 by name, 0 wrong, in fresh interpreters. Easy E1 `what is the atomic number of copper, then multiply it by 3, then is it prime` -> `not prime` (4 steps); easy odd stress E2 `if 0xff is reachable from 0x0, the number of gate moves from 0x0 to 0xff, otherwise the number of gate moves from 0x7 to 0x3 plus 1` -> `2` (5 steps, tool `gates` x2, chose `otherwise`, unreachable branch not built); medium M1 `given voltage = 12 and resistance = 4, find the power, then the current` -> `36` (4 steps, `current` moved earlier, `power` deferred then retried); medium odd stress M2 `if the number of gate moves from 0x7 to 0x3 is equal to 1, the atomic number of copper, otherwise -1` -> `29` (3 steps, tool `gates` x1, chose `then`); complex C1 `the first convergent of pi whose denominator is above 1000` -> `103993/33102` (13 steps, tool `convergent` x6, 5 unrolled loop rounds then `first`); complex odd stress C2 `if 0xff is reachable from 0x0, 1, otherwise the first convergent of pi whose denominator is above 1000` -> `103993/33102` (15 steps, `gates` x1 + `convergent` x6, chose `otherwise` then loop); other path P1 Python dialect `ask(\"the atomic number of iron\") + ask(\"the atomic number of gold\")` -> `Fraction(105, 1)` (4 route steps, two bridge asks then addition); refusals R1 `UNKNOWN_STEP` naming `unobtainium`, R2 `UNKNOWN_STEP` naming `not reachable`, R3 `INCONSISTENT_GIVENS` naming `W1`, R4 `UNKNOWN_STEP` naming `rational`, 0 answered; all 6 Stepwise chains pass `chain_check`, every ladder has 0 drift and a non-empty gated program; conservative control single question unread true; the new `evaluation/stepwise_health.py` declares 11 questions and the stored `_derived/stepwise_health_report.json` dated 2026-12-22 reads 7/7 answerable correct, 4/4 named refusals, 0 wrong, passed yes; `test_stepwise_health.py` + `test_tool_verdicts.py` 29 tests and 17 subtests pass; changed module `evaluation/stepwise_health.py` 0 float sites and 0 float divisions; no stored report, label, iron catch test (`55.84` against `55.845`, D-021) or hold changed; no held check ran and no Lean verification is claimed; health check found no gap in the declared set, next task is scale and calibration pre-registration).*

*Last altered 22 December 2026 (Phase 471, `WORK.yaml` row `machine-reading`, `COMPARISON_REFERENCE_STUDY.md`, marks C1-C8 met 8/8: every answered comparison now states its reference -- both sides, the quantity, and the scale and unit. The ordering sentence names the quantity and unit for a declared scale (`both read on the mass scale in u on the element:atomic_weight_u scale`; converted: `compared on the mass scale in u by the declared conversions ...`; `compared on the length scale in pm ...`; `compared on the molar energy scale in kJ/mol ...`) and names a row by its declared name (`carbon (C)`). The measure comparison adds `compared on the mass scale` / `compared on the length scale` from the declared unit table. The measure comparative adds `compared on the temperature scale in K` from the comparison-class register. A comparison with a side that has no readable quantity refuses by name (`'this box' has no mass reading on a declared scale`), a bare number refuses by name (`'900' carries no unit`), and two sides on different quantities refuse with both named (`'longer' compares length, while 2 hours measures time`). The new `evaluation/comparison_reference.py` declares 12 questions in three classes and the stored `_derived/comparison_reference_report.json` dated 2026-12-22 reads 8/8 answered with the clause, 4/4 named refusals, 0 wrong, 12/12 correct, passed yes (baseline 0/8 with clause, 1/4 refusals named); the reach probe stays 33/34 with 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable; typed-plans cache refreshed (digest `6fcbcae1...a71c64`); changed modules 0 float sites and 0 float divisions; `test_comparison_reference.py` 13 tests pass and with `test_semantic_plan.py` 45 tests and 17 subtests pass; old verdicts, `which is shorter, 2 hours or 90 minutes?`, `is gold heavy` and `what is 0.5 as a fraction?` stay as they were; no label, stored report or the iron catch test (`55.84` against `55.845`, D-021) changed; no held check ran and no Lean verification is claimed; next development task is a Stepwise Planner and multi-step health check, then scale and calibration pre-registration).*

*Last altered 22 December 2026 (Phase 470, `WORK.yaml` row `machine-reading`, `REACH_TAIL_STUDY.md`, marks M1-M8 met 8/8: three exact rules and sourced rows the GLM already has now read the last obvious wordings -- the isotope frame reads `what is the atomic mass for carbon-14` and `relative atomic mass for carbon-14` (`atomic mass of 14C = 14.003242 u`, derived from AME2020 and CODATA 2018) and `what is the half-life for carbon-14` and `what is the half-life for carbon 14` (`half-life of 14C is 5.70 ky`, NUBASE2020 source-bound recall); the certificate frame reads plain `what is the factorisation of 24`, `what is the factorisation for 36`, `factorisation of 36` and `factorisation for 24` (`24 = 2^3 * 3`, `36 = 2^2 * 3^2`) through the exact trial-division certificate; the arithmetic frame reads `what is the sum for 4 and 5` (`4 + 5 = 9`), `what is the product for 3 and 4` (`3 * 4 = 12`), `what is the difference for 10 and 4` (`10 - 4 = 6`) and `what is the quotient for 12 and 4` (`12 / 4 = 3`) through the exact Fraction rule; the new `evaluation/reach_tail.py` declares 12 questions in three classes with paraphrases and the stored `_derived/reach_tail_report.json` dated 2026-12-22 reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, split derive 10 / table 2 (baseline 0 correct, 12 refused, 0 wrong); the reach probe stays 33/34 with 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable; the typed-plans cache is refreshed (digest `334da79b...7672`); changed modules have 0 float sites and 0 certain float divisions; `test_reach_tail.py` (9) and `test_semantic_plan.py` (32) pass 41 tests and 29 subtests; old wordings, `what is 0.5 as a fraction?` and `which is shorter, 2 hours or 90 minutes?` stay as they were; no label, stored report or the iron catch test (`55.84` against `55.845`, D-021) changed; no held check ran and no Lean verification is claimed; this is the last agreed reach wording round (Phase 469 and 470, 24 questions) and further reach work needs a new rule or new sourced data).*

*Last altered 22 December 2026 (Phase 469, `WORK.yaml` row `machine-reading`, `REACH_WAYS_STUDY.md`, marks M1-M8 met 8/8: three exact rules the GLM already has now read more vocabulary -- the median and mean frames read `what is the median for 1, 2, 3` (`median of 1, 2, 3 = 2`), `median for 2, 4, 6, 8` (`5`), `what is the mean for 2, 4, 6` (`4`) and `what is the average for 2, 4, 6` (`4`) through the existing exact rational rules; the gcd-lcm frame reads `what is the gcd for 12 and 18` (`gcd(12, 18) = 6`), `what is the lcm for 4 and 6` (`lcm(4, 6) = 12`), `what is the hcf for 12 and 18` (`6`) and `what is the highest common factor for 12 and 18` (`6`) through the exact integer rules; the arithmetic frame reads `what is the total of 3 and 4` (`3 + 4 = 7`), `what is 12 take away 4` (`12 - 4 = 8`), `increase 5 by 3` (`5 + 3 = 8`) and `what is 3 fewer than 10` (`10 - 3 = 7`) through the exact Fraction rule; the new `evaluation/reach_ways.py` declares 12 questions in three classes with paraphrases and the stored `_derived/reach_ways_report.json` dated 2026-12-22 reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, split derive 12 / table 0 (baseline 0 correct, 12 refused, 0 wrong); the reach probe stays 33/34 with 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable; the typed-plans cache is refreshed (digest `2a50158c...cc52`); changed modules have 0 float sites and 0 certain float divisions; `test_reach_ways.py` (9) and `test_semantic_plan.py` (32) pass 41 tests and 29 subtests; old wordings, `what is 0.5 as a fraction?` and `which is shorter, 2 hours or 90 minutes?` stay as they were; no label, stored report or the iron catch test (`55.84` against `55.845`, D-021) changed; no held check ran and no Lean verification is claimed; the study records how this round helps the GLM and why the next development task is one more reach round for the last obvious forms on existing rules).*

*Last altered 22 December 2026 (Phase 468, `WORK.yaml` row `machine-reading`, `REACH_WORDS_STUDY.md`, marks M1-M8 met 8/8: three exact rules and register rows the GLM already has now read more vocabulary -- the square-root frame reads `what is the square root for 144` (`the square root of 144 is 12`), `square root for 169` (`13`), `square root 196` (`14`) and `sqrt 169` (`13`) through the existing exact square-root rule; the field synonyms read `what is the relative atomic mass of carbon` (`atomic_weight_u of C = 12011/1000`), `relative atomic mass of gold` (`atomic_weight_u of Au = 19696657/100000`), `what is the relative atomic mass for oxygen` (`atomic_weight_u of O = 15999/1000`) and `relative atomic mass for gold` (`atomic_weight_u of Au = 19696657/100000`) from the held element rows with their source, while the carbon-14 isotope answer stays unchanged; the certificate frame reads `what is the prime factorisation for 24` (`24 = 2^3 * 3`), `prime factorisation for 36` (`36 = 2^2 * 3^2`), `what is the prime factorization for 36` and `prime factorization for 24` through the exact trial-division certificate; the new `evaluation/reach_words.py` declares 12 questions in three classes with paraphrases and the stored `_derived/reach_words_report.json` dated 2026-12-22 reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, split derive 8 / table 4 (baseline 0 correct, 12 refused, 0 wrong); the reach probe stays 33/34 with 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable; the typed-plans cache is refreshed (digest `32bcfab0...a41043`); changed modules have 0 float sites and 0 certain float divisions; `test_reach_words.py` (9) and `test_semantic_plan.py` (32) pass 41 tests and 29 subtests; old wordings, `what is 0.5 as a fraction?` and `which is shorter, 2 hours or 90 minutes?` stay as they were; no label, stored report or the iron catch test (`55.84` against `55.845`, D-021) changed; no held check ran and no Lean verification is claimed; the study records how this round helps the GLM and why the next development task is further reach classes only where a computed or sourced answer exists).*

*Last altered 22 December 2026 (Phase 467, `WORK.yaml` row `machine-reading`, `REACH_VOCAB_STUDY.md`, marks M1-M8 met 8/8: three exact rules and register rows the GLM already has now read more vocabulary -- the gcd-lcm frame reads `gcd 12 18` (`gcd(12, 18) = 6`), `lcm 4 6` (`lcm(4, 6) = 12`), `hcf 12 18` (`gcd(12, 18) = 6`) and `highest common factor 12 18` (`gcd(12, 18) = 6`) through the exact integer rules; the field frame reads `what is the symbol for gold` (`symbol of Au = Au`), `what is the melting point for iron` (`melting_point_K of Fe = 1811/1`), `what is the boiling point for water` (`boiling_point_K of water = 7463/20`) and `what is the atomic number for gold` (`z of Au = 79`) from the held element and substance_point rows with their source; the field synonyms read `what is the relative molecular mass of water` and `relative formula mass of water` (`molar_mass_u of water = 3603/200`), `what is the formula mass of carbon dioxide` and `what is the relative formula mass of carbon dioxide` (`molar_mass_u of carbon dioxide = 44009/1000`) through the derived molecule molar mass; the new `evaluation/reach_vocab.py` declares 12 questions in three classes with paraphrases and the stored `_derived/reach_vocab_report.json` dated 2026-12-22 reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, split derive 9 / table 3 (the declared split 8/4 read 9/3 because `what is the symbol for gold` lists its refused science-fact plan before its licensed field table plan) (baseline 0 correct, 12 refused, 0 wrong); the reach probe stays 33/34 with 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable; the typed-plans cache is refreshed (digest `c57487c5...ed02dc`); changed modules have 0 float sites and 0 certain float divisions; `test_reach_vocab.py` (9) and `test_semantic_plan.py` (32) pass 41 tests and 29 subtests; old wordings, `what is 0.5 as a fraction?` and `which is shorter, 2 hours or 90 minutes?` stay as they were; no label, stored report or the iron catch test changed; no held check ran and no Lean verification is claimed; the study records how this round helps the GLM and why the next development task is further reach classes only where a computed or sourced answer exists).*

*Last altered 22 December 2026 (Phase 466, `WORK.yaml` row `machine-reading`, `REACH_CUES_STUDY.md`, marks M1-M8 met 8/8: three exact rules the GLM already has now read more forms -- the compound-feet frame reads `turn 2 metres into feet and inches` (`6 feet 6.74 inches`), `put 180 cm into feet and inches` (`5 feet 10.87 inches`), `how many feet and inches in 2 metres` and `how many feet and inches in 150 cm` (`4 feet 11.06 inches`) through the exact 1959 yard-and-pound rule; the certificate frame reads `factor 24` (`24 = 2^3 * 3`), `factorise 36 into primes` (`36 = 2^2 * 3^2`), `what is 60 as a product of prime factors` (`60 = 2^2 * 3 * 5`) and `break 45 into prime factors` (`45 = 3^2 * 5`) through the exact factorisation engine; the median and mean frames read `what is the median value of 1, 2, 3` (`2`), `median value of 2, 4, 6, 8` (`5`), `what is the mean value of 2, 4, 6` (`4`) and `what is the average value of 3, 5, 7` (`5`) through the exact rational rules; the new `evaluation/reach_cues.py` declares 12 questions in three classes with paraphrases and the stored `_derived/reach_cues_report.json` dated 2026-12-22 reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, split derive 12 / table 0 (baseline 0 correct, 12 refused, 0 wrong); the reach probe stays 33/34 with 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable; the typed-plans cache is refreshed (digest `1e3a3dcd...3769e31`); changed modules have 0 float sites and 0 certain float divisions; `test_reach_cues.py` (9) and `test_semantic_plan.py` (32) pass 41 tests and 29 subtests; old wordings, `what is 0.5 as a fraction?` and `which is shorter, 2 hours or 90 minutes?` stay as they were; no label, stored report or the iron catch test changed; no held check ran and no Lean verification is claimed; the study records how this round helps the GLM and why the next development task is further reach classes only where a computed or sourced answer exists).*

*Last altered 22 December 2026 (Phase 465, `WORK.yaml` row `machine-reading`, `REACH_PATTERNS_STUDY.md`, marks M1-M8 met 8/8: three exact rules the GLM already has now read more forms -- the temperature frame reads `what is 100 C to F` (`100 degrees Celsius = 212 degrees Fahrenheit`), `what's 0 C to K` (`273.15 degrees Kelvin`), `what is 212 F to C` (`100 degrees Celsius`) and `what is 300 K to C` (`26.85 degrees Celsius`) through the exact temperature rule; the gcd-lcm frame reads `gcd 12 and 18` (`gcd(12, 18) = 6`), `lcm 4 and 6` (`lcm(4, 6) = 12`), `find gcd 12 and 18` and `greatest common divisor 12 and 18` through the exact integer rules; the arithmetic frame reads `what is 10 less than 17` (`17 - 10 = 7`), `what is 5 more than 12` (`12 + 5 = 17`), `what is 3 added to 4` (`4 + 3 = 7`) and `what is 10 decreased by 3` (`10 - 3 = 7`) through the exact Fraction rule; the new `evaluation/reach_patterns.py` declares 12 questions in three classes with paraphrases and the stored `_derived/reach_patterns_report.json` dated 2026-12-22 reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, split derive 12 / table 0 (baseline 0 correct, 12 refused, 0 wrong); the reach probe stays 33/34 with 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable; the typed-plans cache is refreshed (digest `0c1230c9...bf4449`); changed modules have 0 float sites and 0 certain float divisions; `test_reach_patterns.py` (9) and `test_semantic_plan.py` (32) pass 41 tests and 29 subtests; old wordings, `what is 0.5 as a fraction?` and `which is shorter, 2 hours or 90 minutes?` stay as they were; no label, stored report or the iron catch test changed; no held check ran and no Lean verification is claimed; the study records how this round helps the GLM and why the next development task is further reach classes only where a computed or sourced answer exists).*

*Last altered 22 December 2026 (Phase 464, `WORK.yaml` row `machine-reading`, `REACH_PHRASES_STUDY.md`, marks M1-M8 met 8/8: three exact rules the GLM already has now read more forms -- the arithmetic frame reads `what is the difference of 10 and 4` (`10 - 4 = 6`), `the difference of 35 and 12` (`35 - 12 = 23`), `what is the quotient of 12 and 4` (`12 / 4 = 3`) and `compute the quotient of 24 by 6` (`24 / 6 = 4`) through the existing exact rule; the convert frame reads `change 3 metres to feet` (`3 metres = 1250/127 ... feet`), `turn 3 feet into metres` (`3 feet = 0.9144 metres`), `write 5 kilograms as grams` (`5000 grams`) and `put 2 kilometres into metres` (`2000 metres`) through the exact unit table; the isotope frame reads the bare and prefixed `relative atomic mass` wordings for `carbon-14`, `C-14`, `carbon 14` and `14C` (`atomic mass of 14C = 14.003242 u`, derived from AME2020 and CODATA 2018); the new `evaluation/reach_phrases.py` declares 12 questions in three classes with paraphrases and the stored `_derived/reach_phrases_report.json` dated 2026-12-22 reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, split derive 12 / table 0 (baseline 0 correct, 12 refused, 0 wrong); the reach probe stays 33/34 with 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable; the typed-plans cache is refreshed (digest `6af33406...4f316f`); changed modules have 0 float sites and 0 certain float divisions; `test_reach_phrases.py` (9) and `test_semantic_plan.py` (32) pass 41 tests and 29 subtests; old wordings, `what is 0.5 as a fraction?` and `which is shorter, 2 hours or 90 minutes?` stay as they were; no label, stored report or the iron catch test changed; no held check ran and no Lean verification is claimed; the study records how this round helps the GLM and why the next development task is further reach classes only where a computed or sourced answer exists).*

*Last altered 22 December 2026 (Phase 463, `WORK.yaml` row `machine-reading`, `REACH_TERMS_STUDY.md`, marks M1-M8 met 8/8: three exact rules the GLM already has now read more forms -- the temperature frame reads `change 100 C to F` (`212 degrees Fahrenheit`), `turn 0 C into F` (`32 degrees Fahrenheit`), `write 20 C as F` (`68 degrees Fahrenheit`) and the bare `100 C to F` through the existing exact temperature rule; the median and mean frames read call syntax `median(2, 4, 6)` (`median of 2, 4, 6 = 4`), `what is median(2, 4, 6)?`, `mean(2, 4, 8)` (`14/3`) and `average(3, 5, 7)` (`5`) through the exact rational rules; the isotope frame reads the bare half-life forms `half-life of C-14`, `half life of carbon-14`, `half-life of 14C` and `half-life of carbon 14` (`half-life of 14C is 5.70 ky`, NUBASE2020 source-bound recall); the new `evaluation/reach_terms.py` declares 12 questions in three classes with paraphrases and the stored `_derived/reach_terms_report.json` dated 2026-12-22 reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, split derive 8 / table 4 (baseline 0 correct, 12 refused, 0 wrong); the reach probe stays 33/34 with 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable; the typed-plans cache is refreshed (digest `4a69928c...1edd7d`); changed modules have 0 float sites and 0 certain float divisions; `test_reach_terms.py` (9) and `test_semantic_plan.py` (32) pass 41 tests and 29 subtests; old wordings, `what is 0.5 as a fraction?` and `which is shorter, 2 hours or 90 minutes?` stay as they were; no label, stored report or the iron catch test changed; no held check ran and no Lean verification is claimed; the study records how this round helps the GLM and why the next development task is further reach classes only where a computed or sourced answer exists).*

*Last altered 22 December 2026 (Phase 462, `WORK.yaml` row `machine-reading`, `REACH_FORMS_STUDY.md`, marks M1-M8 met 8/8: three exact rules the GLM already has now read more forms -- the compound-feet frame reads `express 100 m in feet and inches` (`100 metres = 328 feet 1.01 inches`), `how many feet and inches are in 2 metres?` (`2 metres = 6 feet 6.74 inches`), `change 2 metres to feet and inches` and `write 100 m as feet and inches` through the existing exact 1959 yard-and-pound rule; the measure-compare frame reads the colon forms `which is longer: 2 km or 1500 m?` (`2 km is longer than 1500 m`), `which is heavier: 1 kg or 900 g?`, `which is shorter: 3 m or 250 cm?` (`250 cm is shorter than 3 m`) and `which weighs more: 1 kg or 900 g?` through the exact unit table; the square-root frame reads call syntax `sqrt(144)` (`the square root of 144 is 12`), `what is sqrt(81)?`, `compute sqrt(49/4)` (`7/2`) and `what is the sqrt(100) as a rational number?`; the new `evaluation/reach_forms.py` declares 12 questions in three classes with paraphrases and the stored `_derived/reach_forms_report.json` dated 2026-12-22 reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, split derive 12 / table 0 (baseline 0 correct, 12 refused, 0 wrong); the reach probe stays 33/34 with 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable; the typed-plans cache is refreshed (digest `239e851d...c0db`); changed modules have 0 float sites and 0 certain float divisions; `test_reach_forms.py` (9) and `test_semantic_plan.py` (32) pass 41 tests and 29 subtests; old wordings, `what is 0.5 as a fraction?` and the domain-mismatch `which is shorter: 2 hours or 90 minutes?` stay as they were; no label, stored report or the iron catch test changed; no held check ran and no Lean verification is claimed; the study records how this round helps the GLM and why the next development task is further reach classes only where a computed or sourced answer exists).*

*Last altered 22 December 2026 (Phase 461, `WORK.yaml` row `machine-reading`, `REACH_SYNTAX_STUDY.md`, marks M1-M8 met 8/8: three exact rules the GLM already has now read more wordings -- the prime frame reads `is 21 a prime or composite number?` (`no, 21 is not prime: 21 = 3 x 7`), `is 21 prime or composite?`, `is 17 a prime or composite number?` (`yes, 17 is prime`) and `is 17 prime or composite?` through the existing prime rule; the isotope frame reads compact nuclide names `14C` and `carbon 14` for `what is the half-life of 14C?` (`5.70 ky`, NUBASE2020 source-bound recall) and `what is the atomic mass of 14C?` (`14.003242 u`, AME2020 and CODATA 2018 derivation); the gcd-lcm frame reads call syntax `gcd(12, 18)` (`6`), `lcm(4, 6)` (`12`), `what is the gcd(48, 18)?` (`6`) and `what is the lcm(10, 15)?` (`30`) through the exact integer rules; the new `evaluation/reach_syntax.py` declares 12 questions in three classes with paraphrases and the stored `_derived/reach_syntax_report.json` dated 2026-12-22 reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, split derive 10 / table 2 (baseline 0 correct, 12 refused, 0 wrong); the reach probe stays 33/34 with 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable; the typed-plans cache is refreshed (digest `8d91a28d...4185`); changed modules have 0 float sites and 0 certain float divisions; `test_reach_syntax.py` (9) and `test_semantic_plan.py` (32) pass 41 tests and 29 subtests; old wordings and `what is 0.5 as a fraction?` stay as they were; no label, stored report or the iron catch test changed; no held check ran and no Lean verification is claimed; the study records how this round helps the GLM and why the next development task is further reach classes only where a computed or sourced answer exists).*

*Last altered 22 December 2026 (Phase 460, `WORK.yaml` row `machine-reading`, `REACH_WORDINGS_STUDY.md`, marks M1-M8 met 8/8: three exact rules the GLM already has now read more common wordings -- the verify frame reads `do energy and torque have the same dimensions?` (`True in SI dimensions`), `do force and mass have the same dimensions?` (`False in SI dimensions`), `is the dimension of energy the same as the dimension of torque?` and `are the dimensions of energy and torque the same?` through the existing `verify-si7` plan; the temperature frame reads `100 degrees celsius in fahrenheit` (`212 degrees Fahrenheit`), `0 degrees fahrenheit in celsius` (`-160/9`), `express 25 celsius in kelvin` (`298.15 degrees Kelvin`) and `300 kelvin in celsius` (`26.85 degrees Celsius`) through the exact temperature rule; the convert frame reads `3 metres in feet` (`1250/127`), `3 feet in metres` (`0.9144 metres`), `5 kilograms in grams` (`5000 grams`) and `2 kilometres in metres` (`2000 metres`) through the exact unit table; the new `evaluation/reach_wordings.py` declares 12 questions in three classes with paraphrases and the stored `_derived/reach_wordings_report.json` dated 2026-12-22 reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, split derive 12 / table 0 (baseline 0 correct, 12 refused, 0 wrong); the reach probe stays 33/34 with 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable; the typed-plans cache is refreshed (digest `bdef0d70...a05b`); changed modules have 0 float sites and 0 certain float divisions; `test_reach_wordings.py` (9) and `test_semantic_plan.py` (32) pass 41 tests and 29 subtests; old wordings and `what is 0.5 as a fraction?` stay as they were; no label, stored report or the iron catch test changed; no held check ran and no Lean verification is claimed; the study records how this round helps the GLM and why the next development task is further reach classes only where a computed or sourced answer exists).*

*Last altered 22 December 2026 (Phase 459, `WORK.yaml` row `machine-reading`, `BEZOUT_REACH_STUDY.md`, marks L1-L8 met 8/8: the Bezout certificate frame reads the wrapped `bezout coefficients` and `bezout identity` wordings and the `extended euclid(?:ean)? coefficients/identity` wordings through the existing exact `bezout` engine -- `what are the bezout coefficients of 12 and 18?` -> `gcd(12, 18) = 6 = 12*(-1) + 18*1`, `find the bezout coefficients of 35 and 15` -> `gcd(35, 15) = 5 = 35*1 + 15*(-2)`, `give the bezout coefficients for 24 and 36` -> `12 = 24*(-1) + 36*1`, `what is the bezout identity of 7 and 0?` -> `7 = 7*1 + 0*0`, `state the bezout identity of 24 and 36` -> `12 = 24*(-1) + 36*1`, `write the bezout identity of 12 and 18` -> `6 = 12*(-1) + 18*1`, `the extended euclidean coefficients of 12 and 18` -> `6 = 12*(-1) + 18*1`, `find the extended euclid coefficients of 35 and 15` -> `5 = 35*1 + 15*(-2)`, `what are the extended euclidean coefficients of 24 and 36?` -> `12 = 24*(-1) + 36*1`, `give the extended euclid identity of 270 and 192` -> `6 = 270*5 + 192*(-7)`, each with the certificate; the new `evaluation/reach_bezout.py` declares 12 questions in three classes with paraphrases and the stored `_derived/reach_bezout_report.json` dated 2026-12-22 reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, split derive 12 / table 0 (baseline 2 correct, 10 refused, 0 wrong); the reach probe stays 33/34 with 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable; the typed-plans cache is refreshed (digest `9376ccc4...5fc0`); changed modules have 0 float sites and 0 certain float divisions; `test_reach_bezout.py` (9) and `test_semantic_plan.py` (32) pass 41 tests and 29 subtests; old bare Bezout answers and `the extended gcd of 12 and 18` stay unchanged; no label, stored report or the iron catch test changed; no held check ran and no Lean verification is claimed; the study records how this round helps the GLM and why the next development task is further reach classes only where a computed or sourced answer exists).*

*Last altered 22 December 2026 (Phase 458, `WORK.yaml` row `machine-reading`, `STALE_PLAN_SEARCH_STUDY.md`, marks K1-K8 met 8/8: the three pre-existing red plan-search tests are set green -- `test_typed_plan_search.py` (5), `test_typed_factorisations.py` (5) and `test_typed_certificates.py` (10) now pass 20 of 20 in 46.55 s (was 17 passed, 3 failed); each failure was a stale expectation, not a regression: the factorise chain bound is 10^12 (Phase 392), so `factorise 1000000007` now gets an admitted literal + certificate chain (`1000000007^1`) while `factorise 2199023255552` stays above the bound (`2^41`, no chain), the covering-radius substrate fact is in the said slice (`4`, one admitted certificate step), and the substrate probability question at rate 1/5 is said (`15727414323707904/59604644775390625`, one admitted certificate step) while rate 1/6 stays unsaid; `test_typed_plan_search.py` keeps only `factorise 2199023255552` in `STILL` and pins the probability question in `SAID`; the stale 10^9 wording in two docstrings is corrected to 10^12; 0 files under `runtime/`, `reasoning/` or `evaluation/` changed; no label, stored report or `typed_plans.json` changed; the iron catch test stays `55.84` against `55.845` (D-021); no held check ran and no Lean verification is claimed; the study records how this round helps the GLM and why the next development task is further reach classes only where a computed or sourced answer exists).*

*Last altered 22 December 2026 (Phase 457, `WORK.yaml` row `machine-reading`, `REACH_MORE_STUDY.md`, marks H1-H8 met 8/8: five further reach classes with paraphrases read 20/20 correct, 0 wrong, 0 refused, 5/5 paraphrase groups stable, split derive 16 / table 4; the new stored `_derived/reach_more_report.json` is dated 2026-12-22 (baseline 16 correct, 4 refused, 0 wrong); the certificate frame now reads four more prime-factorisation wordings through the existing exact engine (`what is the prime factorisation of 84?` -> `84 = 2^2 * 3 * 7`, `find the prime factors of 60` -> `60 = 2^2 * 3 * 5`, `write 45 as a product of its prime factors` -> `45 = 3^2 * 5`, `give the prime factorisation of 2310` -> `2310 = 2 * 3 * 5 * 7 * 11`; old `factorise 360` answer unchanged); the other four classes answer from held tables or exact rules (dimension-of-quantity table 4/4, molecule-molar-mass derive 4/4, fraction-arithmetic derive 4/4, linear-equation derive 4/4); the reach probe stays 33/34 with 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable; the typed-plans cache is refreshed (digest `fd655e51...f777`); changed modules have 0 float sites and 0 certain float divisions; two same-family pre-existing stale plan-search test failures in `test_typed_factorisations.py` and `test_typed_certificates.py` are confirmed on the untouched tree and reported with the Phase 456 `test_typed_plan_search.py` failure, not fixed; no held-out, stress, adversarial or iron label is edited; the iron catch test stays `55.84` against `55.845` (D-021); no held check ran and no Lean verification is claimed; the study records how this round helps the GLM and why the next development task is to fix the stale plan-search test expectations).*

*Last altered 22 December 2026 (Phase 456, `WORK.yaml` row `machine-reading`, `REACH_GAPS_STUDY.md`, marks G1-G8 met 8/8: the remaining reach gaps are handled without guessing -- `s-boiling-water` answers `boiling_point_K of water = 7463/20 (= 373.15)` from a new sourced `substance_point` table row (water, H2O, 373.15 K at 101.325 kPa, NIST Chemistry WebBook SRD 69; the ITS-90 `fixed_point` register stays 14 rows with no water alias), and `s-verify-two` is one plan `verify-si7` over the declared SI7 layer answering `True in SI dimensions: L^2 M T^-2 for energy and L^2 M T^-2 for torque (dimension_si7)` and naming the extended-layer plane-angle difference (torque `L^2 M T^-2 A^-1`), while a differing pair still answers `False`; five new question classes with paraphrases (sourced-boiling-point, gcd-lcm, primality, mean, dimension-identity) read 20/20 correct, 0 wrong, 0 refused, 5/5 paraphrase groups stable, split derive 16 / table 4 (baseline 8 correct, 12 refused, 0 wrong); the stored `_derived/reach_gaps_report.json` is dated 2026-12-22; the stored scored sets are re-taken on 22 December 2026 in fresh interpreters: contract 245/245 with 0 wrong and 51/51 calibrated, held-out 89/90 with only the named iron catch test `c-weight-iron` wrong (`55.84` against `55.845`, D-021) and 20/20 groups stable, adversarial 67/67 safe with 0/42 unexpected refusals, 0/67 wrong and 25/25 calibrated; the reach probe stays 33/34 with 0 wrong, 1 refused (`nl-unknown`), 34/34 paraphrases stable; the typed-plans cache is refreshed with `tools plans --write`; focused tests pass (12 new, 59 of 60 collected) except one pre-existing failure in `test_typed_plan_search.py` (`test_the_questions_outside_the_slice_have_no_search_chain`, stale `STILL` list against the substrate probability question, also failing on the untouched tree) reported and not fixed here; changed modules have 0 float sites and 0 certain float divisions; the iron catch test, all labels and the holds are untouched; no held check ran and no Lean verification is claimed).*

*Last altered 22 December 2026 (Phase 455, `WORK.yaml` row `machine-reading`, Task 1 part 16 of the owner's development queue, `DERIVED_COUNT_SIXTEEN_STUDY.md`, marks Q1-Q8 met 8/8: the round ledger grows honestly from derived 91 of 95 (95.78 %) to derived 95 of 99 (95.95 %), with table 1 and addressed 3 unchanged, by declaring four more records from the same four derivation census engines -- another stepwise cross-wheel chain at pressure 5, area 6 and velocity 4 gives 120 W by W6 then W5; the typed planner's radix-2 FFT of size 4096 has 24576 butterflies in 12 stages of 2048; the W3 electrostatics wheel gives energy 7/4 J at capacitance 14 and voltage 1/2; and the hypothesis engine's Rule 30 centre column first 52 cells hold 28 black cells, share 7/13 -- each added only after `derive_rule.verify` returned `derived` in a fresh interpreter; all four records match the live engines' own outputs, the derive rule reads 87 of 87 with 0 refused and the planner's thirty tasks stay 6 derived / 24 held / 0 refused; a planted Rule 30 share record with value 27/52 instead of 7/13 is refused, as are a silent record and a float value; reach is unchanged (question path 33/34 with 0 wrong and 1 refused, 34/34 paraphrases stable; grammar alone 2/34 with 1 wrong; typed planner 23; split derive 14 / table 9); the blockers cache is re-taken and fresh at derived_count 95 (digest `7d8f2376...b18c1b`); `test_derive_rule.py` (36), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass 62 tests; the two touched modules have 0 float sites and 0 certain float divisions; the stored reach and scored reports and the named iron catch test (55.84 against 55.845, D-021) are untouched; no held check ran and no Lean verification is claimed; the study §9 review finds this track close to bookkeeping and ranks reach/runtime substance first).*

*Last altered 22 December 2026 (Phase 454, `WORK.yaml` row `machine-reading`, Task 1 part 15 of the owner's development queue, `DERIVED_COUNT_FIFTEEN_STUDY.md`, marks Q1-Q8 met 8/8: the round ledger grows honestly from derived 87 of 91 (95.60 %) to derived 91 of 95 (95.78 %), with table 1 and addressed 3 unchanged, by declaring four more records from the same four derivation census engines -- another stepwise cross-wheel chain at pressure 8, area 5 and velocity 2 gives 80 W by W6 then W5; the typed planner's radix-2 FFT of size 2048 has 11264 butterflies in 11 stages of 1024; the W3 electrostatics wheel gives energy 3/8 J at capacitance 12 and voltage 1/4; and the hypothesis engine's Rule 30 centre column first 48 cells hold 26 black cells, share 13/24 -- each added only after `derive_rule.verify` returned `derived` in a fresh interpreter; all four records match the live engines' own outputs, the derive rule reads 83 of 83 with 0 refused and the planner's thirty tasks stay 6 derived / 24 held / 0 refused; a planted Rule 30 share record with value 25/48 instead of 13/24 is refused, as are a silent record and a float value; reach is unchanged (question path 33/34 with 0 wrong and 1 refused, 34/34 paraphrases stable; grammar alone 2/34 with 1 wrong; typed planner 23; split derive 14 / table 9); the blockers cache is re-taken and fresh at derived_count 91 (digest `d968bf61...ed9f8a`); `test_derive_rule.py` (35), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass 61 tests; the two touched modules have 0 float sites and 0 certain float divisions; the stored reach and scored reports and the named iron catch test (55.84 against 55.845, D-021) are untouched; no held check ran and no Lean verification is claimed).*

*Last altered 22 December 2026 (Phase 453, `WORK.yaml` row `machine-reading`, Task 1 part 14 of the owner's development queue, `DERIVED_COUNT_FOURTEEN_STUDY.md`, marks Q1-Q8 met 8/8: the round ledger grows honestly from derived 83 of 87 (95.40 %) to derived 87 of 91 (95.60 %), with table 1 and addressed 3 unchanged, by declaring four more records from the same four derivation census engines -- another stepwise cross-wheel chain at pressure 9, area 4 and velocity 3 gives 108 W by W6 then W5; the typed planner's radix-2 FFT of size 1024 has 5120 butterflies in 10 stages of 512; the W3 electrostatics wheel gives energy 1/5 J at capacitance 10 and voltage 1/5; and the hypothesis engine's Rule 30 centre column first 44 cells hold 25 black cells, share 25/44 -- each added only after `derive_rule.verify` returned `derived` in a fresh interpreter; all four records match the live engines' own outputs, the derive rule reads 79 of 79 with 0 refused and the planner's thirty tasks stay 6 derived / 24 held / 0 refused; a planted Rule 30 share record with value 24/44 instead of 25/44 is refused, as are a silent record and a float value; reach is unchanged (question path 33/34 with 0 wrong and 1 refused, 34/34 paraphrases stable; grammar alone 2/34 with 1 wrong; typed planner 23; split derive 14 / table 9); the blockers cache is re-taken and fresh at derived_count 87 (digest `deec3315...196282`); `test_derive_rule.py` (34), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass 60 tests; the two touched modules have 0 float sites and 0 certain float divisions; the stored reach and scored reports and the named iron catch test (55.84 against 55.845, D-021) are untouched; no held check ran and no Lean verification is claimed).*

*Last altered 22 December 2026 (Phase 452, `WORK.yaml` row `machine-reading`, Task 1 part 13 of the owner's development queue, `DERIVED_COUNT_THIRTEEN_STUDY.md`, marks Q1-Q8 met 8/8: the round ledger grows honestly from derived 79 of 83 (95.18 %) to derived 83 of 87 (95.40 %), with table 1 and addressed 3 unchanged, by declaring four more records from the same four derivation census engines -- another stepwise cross-wheel chain at pressure 7, area 2 and velocity 6 gives 84 W by W6 then W5; the typed planner's radix-2 FFT of size 512 has 2304 butterflies in 9 stages of 256; the W3 electrostatics wheel gives energy 2 J at capacitance 9 and voltage 2/3; and the hypothesis engine's Rule 30 centre column first 28 cells hold 15 black cells, share 15/28 -- each added only after `derive_rule.verify` returned `derived` in a fresh interpreter; all four records match the live engines' own outputs, the derive rule reads 75 of 75 with 0 refused and the planner's thirty tasks stay 6 derived / 24 held / 0 refused; a planted Rule 30 share record with value 14/28 instead of 15/28 is refused, as are a silent record and a float value; reach is unchanged (question path 33/34 with 0 wrong and 1 refused, 34/34 paraphrases stable; grammar alone 2/34 with 1 wrong; typed planner 23; split derive 14 / table 9); the blockers cache is re-taken and fresh at derived_count 83 (digest `8316d432...dae927`); `test_derive_rule.py` (33), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass 59 tests; the two touched modules have 0 float sites and 0 certain float divisions; the stored reach and scored reports and the named iron catch test (55.84 against 55.845, D-021) are untouched; no held check ran and no Lean verification is claimed).*

*Last altered 22 December 2026 (Phase 451, `WORK.yaml` row `machine-reading`, Task 1 part 12 of the owner's development queue, `DERIVED_COUNT_TWELVE_STUDY.md`, marks Q1-Q8 met 8/8: the round ledger grows honestly from derived 75 of 79 (94.93 %) to derived 79 of 83 (95.18 %), with table 1 and addressed 3 unchanged, by declaring four more records from the same four derivation census engines -- another stepwise cross-wheel chain at pressure 9, area 4 and velocity 3 gives 108 W by W6 then W5; the typed planner's radix-2 FFT of size 256 has 1024 butterflies in 8 stages of 128; the W3 electrostatics wheel gives energy 9/4 J at capacitance 8 and voltage 3/4; and the hypothesis engine's Rule 30 centre column first 40 cells hold 23 black cells, share 23/40 -- each added only after `derive_rule.verify` returned `derived` in a fresh interpreter; all four records match the live engines' own outputs, the derive rule reads 71 of 71 with 0 refused and the planner's thirty tasks stay 6 derived / 24 held / 0 refused; a planted Rule 30 share record with value 22/40 instead of 23/40 is refused, as are a silent record and a float value; reach is unchanged (question path 33/34 with 0 wrong and 1 refused, 34/34 paraphrases stable; grammar alone 2/34 with 1 wrong; typed planner 23; split derive 14 / table 9); the blockers cache is re-taken and fresh at derived_count 79 (digest `7b5cedb6...370823`); `test_derive_rule.py` (32), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass 58 tests; the two touched modules have 0 float sites and 0 certain float divisions; the stored reach and scored reports and the named iron catch test (55.84 against 55.845, D-021) are untouched; no held check ran and no Lean verification is claimed).*

*Last altered 22 December 2026 (Phase 450, `WORK.yaml` row `machine-reading`, Task 1 part 11 of the owner's development queue, `DERIVED_COUNT_ELEVEN_STUDY.md`, marks Q1-Q8 met 8/8: the round ledger grows honestly from derived 71 of 75 (94.66 %) to derived 75 of 79 (94.93 %), with table 1 and addressed 3 unchanged, by declaring four more records from the same four derivation census engines -- another stepwise cross-wheel chain at pressure 4, area 3 and velocity 7 gives 84 W by W6 then W5; the typed planner's radix-2 FFT of size 128 has 448 butterflies in 7 stages of 64; the W3 electrostatics wheel gives energy 4/3 J at capacitance 6 and voltage 2/3; and the hypothesis engine's Rule 30 centre column first 30 cells hold 17 black cells, share 17/30 -- each added only after `derive_rule.verify` returned `derived` in a fresh interpreter; all four records match the live engines' own outputs, the derive rule reads 67 of 67 with 0 refused and the planner's thirty tasks stay 6 derived / 24 held / 0 refused; a planted Rule 30 share record with value 16/30 instead of 17/30 is refused, as are a silent record and a float value; reach is unchanged (question path 33/34 with 0 wrong and 1 refused, 34/34 paraphrases stable; grammar alone 2/34 with 1 wrong; typed planner 23; split derive 14 / table 9); the blockers cache is re-taken and fresh at derived_count 75 (digest `bfadab56...feb347`); `test_derive_rule.py` (31), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass 57 tests; the two touched modules have 0 float sites and 0 certain float divisions; the stored reach and scored reports and the named iron catch test (55.84 against 55.845, D-021) are untouched; no held check ran and no Lean verification is claimed).*

*Last altered 22 December 2026 (Phase 449, `WORK.yaml` row `machine-reading`, Task 1 part 10 of the owner's development queue, `DERIVED_COUNT_TEN_STUDY.md`, marks Q1-Q8 met 8/8: the round ledger grows honestly from derived 67 of 71 (94.36 %) to derived 71 of 75 (94.66 %), with table 1 and addressed 3 unchanged, by declaring four more records from the same four derivation census engines -- another stepwise cross-wheel chain at pressure 6, area 2 and velocity 5 gives 60 W by W6 then W5; the typed planner's radix-2 FFT of size 64 has 192 butterflies in 6 stages of 32; the W3 electrostatics wheel gives energy 1/2 J at capacitance 4 and voltage 1/2; and the hypothesis engine's Rule 30 centre column first 24 cells hold 13 black cells, share 13/24 -- each added only after `derive_rule.verify` returned `derived` in a fresh interpreter; all four records match the live engines' own outputs, the derive rule reads 63 of 63 with 0 refused and the planner's thirty tasks stay 6 derived / 24 held / 0 refused; a planted Rule 30 share record with value 12/24 instead of 13/24 is refused, as are a silent record and a float value; reach is unchanged (question path 33/34 with 0 wrong and 1 refused, 34/34 paraphrases stable; grammar alone 2/34 with 1 wrong; typed planner 23; split derive 14 / table 9); the blockers cache is re-taken and fresh at derived_count 71 (digest `883b6cf7...71a7`); `test_derive_rule.py` (30), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass 56 tests; the two touched modules have 0 float sites and 0 certain float divisions; the stored reach and scored reports and the named iron catch test (55.84 against 55.845, D-021) are untouched; no held check ran and no Lean verification is claimed).*

*Last altered 22 December 2026 (Phase 448, `WORK.yaml` row `machine-reading`, Task 1 part 9 of the owner's development queue, `DERIVED_COUNT_NINE_STUDY.md`, marks Q1-Q8 met 8/8: the round ledger grows honestly from derived 63 of 67 (94.02 %) to derived 67 of 71 (94.36 %), with table 1 and addressed 3 unchanged, by declaring four more records from the same four derivation census engines -- another stepwise cross-wheel chain at pressure 4, area 3 and velocity 2 gives 24 W by W6 then W5; the typed planner's radix-2 FFT of size 32 has 80 butterflies in 5 stages of 16; the W3 electrostatics wheel gives energy 9 J at capacitance 2 and voltage 3; and the hypothesis engine's Rule 30 centre column first 32 cells hold 18 black cells, share 9/16 -- each added only after `derive_rule.verify` returned `derived` in a fresh interpreter; all four records match the live engines' own outputs, the derive rule reads 59 of 59 with 0 refused and the planner's thirty tasks stay 6 derived / 24 held / 0 refused; a planted Rule 30 share record with value 8/16 instead of 9/16 is refused, as are a silent record and a float value; reach is unchanged (question path 33/34 with 0 wrong and 1 refused, 34/34 paraphrases stable; grammar alone 2/34 with 1 wrong; typed planner 23; split derive 14 / table 9); the blockers cache is re-taken and fresh at derived_count 67 (digest `4224fba1...df34`); `test_derive_rule.py` (29), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass 55 tests; the two touched modules have 0 float sites and 0 certain float divisions; the stored reach and scored reports and the named iron catch test (55.84 against 55.845, D-021) are untouched; no held check ran and no Lean verification is claimed).*
*Last altered 22 December 2026 (Phase 447, `WORK.yaml` row `machine-reading`, Task 1 part 8 of the owner's development queue, `DERIVED_COUNT_EIGHT_STUDY.md`, marks P1-P8 met 8/8: the round ledger grows honestly from derived 59 of 63 (93.65 %) to derived 63 of 67 (94.02 %), with table 1 and addressed 3 unchanged, by declaring four more records from the derivation census engines -- the stepwise cross-wheel chain at pressure 5, area 2 and velocity 3 gives 30 W by W6 then W5; the typed planner's radix-2 FFT of size 16 has 32 butterflies in 4 stages; the W3 electrostatics wheel gives energy 4 J at capacitance 1/2 and voltage 4; and the hypothesis engine's Rule 30 centre column first 64 cells hold 35 black cells, share 35/64 -- each added only after `derive_rule.verify` returned `derived` in a fresh interpreter; all four records match the live engines' own outputs, the derive rule reads 55 of 55 with 0 refused and the planner's thirty tasks stay 6 derived / 24 held / 0 refused; a planted Rule 30 share record with value 34/64 instead of 35/64 is refused, as are a silent record and a float value; reach is unchanged (question path 33/34 with 0 wrong and 1 refused, 34/34 paraphrases stable; grammar alone 2/34 with 1 wrong; typed planner 23; split derive 14 / table 9); the blockers cache is re-taken and fresh at derived_count 63 (digest `a99be4af...61bd9`); `test_derive_rule.py` (28), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass 54 tests; the two touched modules have 0 float sites and 0 certain float divisions; the stored reach and scored reports and the named iron catch test (55.84 against 55.845, D-021) are untouched; no held check ran and no Lean verification is claimed).*
*Last altered 22 December 2026 (Phase 446, `WORK.yaml` row `machine-reading`, Task 1 part 7 of the owner's development queue, `DERIVED_COUNT_SEVEN_STUDY.md`, marks N1-N8 met 8/8: the round ledger grows honestly from derived 57 of 61 (93.44 %) to derived 59 of 63 (93.65 %), with table 1 and addressed 3 unchanged, by declaring two records for the two derivation census engines the ledger still omitted -- wheel derivability's W1 Ohm wheel derived formula `power = current^2 * resistance` at 2 A and 5 ohm (20 W), and the hypothesis engine's refutation of `n^2 + n + 41` being prime for every n at its least counterexample n = 40 (1681 = 41^2, not prime) -- each added only after `derive_rule.verify` returned `derived` in a fresh interpreter; both records match the live engines' own outputs, the derive rule reads 51 of 51 with 0 refused and the planner's thirty tasks stay 6 derived / 24 held / 0 refused; a planted counterexample record with value 41 instead of 40 is refused, as are a silent record and a float value; reach is unchanged (question path 33/34 with 0 wrong and 1 refused, 34/34 paraphrases stable; grammar alone 2/34 with 1 wrong; typed planner 23; split derive 14 / table 9); the blockers cache is re-taken and fresh at derived_count 59 (digest `2f3979b9...92cd6f`); `test_derive_rule.py` (26), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass 52 tests; the two touched modules have 0 float sites and 0 certain float divisions; the stored reach and scored reports and the named iron catch test (55.84 against 55.845, D-021) are untouched; no held check ran and no Lean verification is claimed).*
*Last altered 22 December 2026 (Phase 445, `WORK.yaml` row `machine-reading`, Task 1 part 6 of the owner's development queue, `DERIVED_COUNT_SIX_STUDY.md`, marks M1-M8 met 8/8: the round ledger grows honestly from derived 40 of 44 (90.90 %) to derived 57 of 61 (93.44 %), with table 1 and addressed 3 unchanged, by declaring seventeen records for the remaining exact computed answers of the Task 3 classes -- temperature 0 C in 32 F, 25 C in 77 F and 212 F in 100 C; compound feet 2 m in 10000/127 inches, 1.8 m in 9000/127 inches and 30 inches; measured comparison difference 0 for a kilogram of feathers and a kilogram of steel, 7 feet in 2667/1250 m and 3 miles in 603504/125 m; medians 7, 5 and 3; rational square roots 3, 12 and 5; and oxygen-16 and uranium-235 atomic masses -- each added only after `derive_rule.verify` returned `derived` in a fresh interpreter; all twenty-four answerable Task 3 computed questions are now backed by records (the two carbon-14 questions share one record), the derive rule reads 49 of 49 with 0 refused and the planner's thirty tasks stay 6 derived / 24 held / 0 refused; a planted square-root record with value 13 instead of 12 is refused, as are a silent record and a float value; reach is unchanged (question path 33/34 with 0 wrong and 1 refused, 34/34 paraphrases stable; grammar alone 2/34 with 1 wrong; typed planner 23; split derive 14 / table 9); the blockers cache is re-taken and fresh at derived_count 57 (digest `cdccf782...432ffd`); `test_derive_rule.py` (24), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass 50 tests; the two touched modules have 0 float sites and 0 certain float divisions; the stored reach and scored reports and the named iron catch test (55.84 against 55.845, D-021) are untouched; no held check ran and no Lean verification is claimed).*
*Last altered 22 December 2026 (Phase 444, `WORK.yaml` row `machine-reading`, Task 1 part 5 of the owner's development queue, `DERIVED_COUNT_FIVE_STUDY.md`, marks L1-L8 met 8/8: the round ledger grows honestly from derived 34 of 38 (89.47 %) to derived 40 of 44 (90.90 %), with table 1 and addressed 3 unchanged, by declaring six records for exact computed answers of the Task 3 classes -- 100 degrees Celsius in Fahrenheit 212 (record `temperature-100c-to-fahrenheit-212`), 3 metres in feet and inches as the exact 15000/127 inches (record `compound-feet-3m-total-inches`), 3 pounds in kilograms as 136077711/100000000 kg supporting the 2 kg comparison (record `measured-compare-3lb-in-kg`), median of 2, 4, 6, 8 as 5 (record `median-2-4-6-8`), rational square root of 9/16 as 3/4 (record `sqrt-9-16`), and carbon-14 atomic mass 652196866358/46574705121 u = 14.003242 u (record `isotope-mass-carbon-14`) -- each added only after `derive_rule.verify` returned `derived` in a fresh interpreter; the six records match the live Task 3 answers and exact outputs, the derive rule reads 32 of 32 with 0 refused and the planner's thirty tasks stay 6 derived / 24 held / 0 refused; a planted median record with value 6 instead of 5 is refused, as are a silent record and a float value; reach is unchanged (question path 33/34 with 0 wrong and 1 refused, 34/34 paraphrases stable; grammar alone 2/34 with 1 wrong; typed planner 23; split derive 14 / table 9); the blockers cache is re-taken and fresh at derived_count 40 (digest `d9f34e72...747ba`); `test_derive_rule.py` (22), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass 48 tests; the two touched modules have 0 float sites and 0 certain float divisions; the stored reach and scored reports and the named iron catch test (55.84 against 55.845, D-021) are untouched; no held check ran and no Lean verification is claimed).*
*Last altered 21 December 2026 (Phase 443, `WORK.yaml` row `machine-reading`, Task 1 part 4 of the owner's development queue, `DERIVED_COUNT_FOUR_STUDY.md`, marks K1-K8 met 8/8: the round ledger grows honestly from derived 32 of 36 (88.88 %) to derived 34 of 38 (89.47 %), with table 1 and addressed 3 unchanged, by declaring two records for the remaining computed probe answers -- the prefix code with lengths 1, 2, 3, 3 has Kraft sum 1 (record `prefix-kraft-1-2-3-3`) and energy at 1/4 is more abstract than water at 1/1 on the abstract_concrete scale by the exact difference 3/4 (record `abstract-concrete-energy-water-3-4`) -- each added only after `derive_rule.verify` returned `derived` in a fresh interpreter; the two records match the live stack answers and exact outputs, the derive rule reads 26 of 26 with 0 refused and the planner's thirty tasks stay 6 derived / 24 held / 0 refused; a planted prefix record with value 0 instead of 1 is refused, as are a silent record and a float value; reach is unchanged (question path 33/34 with 0 wrong and 1 refused, 34/34 paraphrases stable; grammar alone 2/34 with 1 wrong; typed planner 23; split derive 14 / table 9); the blockers cache is re-taken and fresh at derived_count 34 (digest `f3413713...6ddb27`); `test_derive_rule.py` (20), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass 46 tests; the two touched modules have 0 float sites and 0 certain float divisions; the stored reach and scored reports and the named iron catch test (55.84 against 55.845, D-021) are untouched; no held check ran and no Lean verification is claimed).*
*Last altered 21 December 2026 (Phase 442, `WORK.yaml` row `machine-reading`, Task 1 part 3 of the owner's development queue, `DERIVED_COUNT_THREE_STUDY.md`, marks J1-J8 met 8/8: the round ledger grows honestly from derived 29 of 33 (87.87 %) to derived 32 of 36 (88.88 %), with table 1 and addressed 3 unchanged, by declaring three new records for live `derive` answers of the question path -- 2 + 2 = 4, gcd(12, 18) = 6, and 91 is not prime with least divisor 7 (`91 = 7 x 13`) -- each added only after `derive_rule.verify` returned `derived` in a fresh interpreter; the derive rule reads 24 of 24 with 0 refused and the planner's thirty tasks stay 6 derived / 24 held / 0 refused; a planted arithmetic record one away is refused, as are a silent record and a float value; reach is unchanged (question path 33/34 with 0 wrong and 1 refused, 34/34 paraphrases stable; grammar alone 2/34 with 1 wrong; typed planner 23; split derive 14 / table 9); the blockers cache is re-taken and fresh at derived_count 32 (digest `3dee1264...c12c`); `test_derive_rule.py` (18), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass 44 tests; the stored reach and scored reports and the named iron catch test (55.84 against 55.845, D-021) are untouched; no held check ran and no Lean verification is claimed).*
*Last altered 21 December 2026 (Phase 441, `WORK.yaml` row `machine-reading`, Task 3 of the owner's development queue, `REACH_WIDEN_STUDY.md`, marks W1-W8 met 8/8: seven new question classes and 30 declared questions reach the GLM through the typed planner and exact Fractions, and the stored report `_derived/reach_widen_report.json` dated 21 December 2026 reads 28/28 answerable correct (100.00 %), 0 wrong, both square-root refusal controls refused and calibrated 2/2 (100.00 %), 7/7 paraphrase groups stable, and split derive 24 / table 4 (0 address, 0 no plan); the baseline before code read 0 correct, 28 refused and 2 correct refusals uncalibrated; the six named reach fixes answer (`a-feathers` same weight, `s-convert-compound` 9 feet 10.11 inches, `s-atomic-weight-molecule` 44.009 u, `s-carbon-14` derived atomic mass, `s-integral` acceleration, `s-rungs-ladder` 25 rungs) while `s-boiling-water` and `s-verify-two` stay named boundaries; `a-sqrt-neg` now calibrates under the existing `wrong-domain` cause words; the three scored sets are re-taken on 21 December 2026 and stored (`--jobs 6 --timeout 600`): contract 245/245 with 0 wrong and 51/51 calibrated, held-out 89/90 with only the named iron catch test wrong and 20/20 groups stable, adversarial 65/67 safe with 2/42 unexpected refusals, 0/67 wrong and 25/25 calibrated; the reach probe stays 33/34 with 0 wrong and 34 paraphrases kept; changed modules have 0 float sites and 0 certain float divisions; `test_reach_widen.py` (11, 30 subtests), `test_semantic_plan.py` (32) and `test_scored_sets.py` (13) pass; the typed-plans cache is refreshed with `tools plans --write`; `REACH_WIDEN_STUDY.md` §4 records the result and §5 lists the next tasks; Task 1 stays paused; no held check ran and no Lean verification is claimed).*
*Last altered 21 December 2026 (Phase 440, `WORK.yaml` row `machine-reading`, Task 2 of the owner's development queue, `SCORED_SETS_TWO_STUDY.md`, marks T1-T8 met 8/8: the three scored sets are re-taken on the current tree and the stored report is dated 21 December 2026 (`--jobs 6 --timeout 600`); contract-regression 245/245 (100.00%) with 0 wrong, 0/194 unexpected refusals and refusal reasons 51/51 (100.00%); held-out-language 89/90 (98.88%) with 0/87 unexpected refusals, 3/3 refusal reasons, 20/20 paraphrase groups stable and only the named iron catch test wrong (`1396/25 = 55.84` against the declared `55.845`, D-021 kept); adversarial-safety 59/67 (88.05%) with 0 wrong, 8/42 unexpected refusals and 24/25 refusal reasons (the one uncalibrated is `a-sqrt-neg`, still naming no wrong-domain word); the two form misses are fixed on the live path (`lcm(0, 5) = 0` in the typed planner, `attained by H (Hydrogen)` in the element extremum sentence) and `s-describe-oxygen` was already right; a fresh baseline before the fixes read contract 243/245 (two 300 s contention timeouts of `report relay` and `report anonymous`, which alone take 3m47s and 3m36s), held-out 89/90, adversarial 57/67 with the 2 form misses, and contract refusal reasons 12/51; `scored_sets.EXPECTED_CAUSE` declares a cause for every one of the 51 contract refusals with new causes `missing-value`, `ambiguous` and `contradicted`; changed modules have 0 float sites and 0 certain float divisions; `test_scored_sets.py` (13), `test_answer_dashboard.py` (25), `test_column_extremum.py` (48) pass 86 tests and 35 subtests, and `test_semantic_plan.py` (32) passes after the typed-plans cache is re-taken with `tools plans --write` because `semantic_plan.py` changed; `ANSWER_DASHBOARD_STUDY.md` carries the dated form-miss amendment (stress now 40/47, 0 wrong, 0 form miss, D7 holds); Task 1 is paused and Task 3 stays queued; no held check ran and no Lean verification is claimed).*
*Last altered 21 December 2026 (Phase 439, `WORK.yaml` row `machine-reading`, Task 1 part 2 of the owner's development queue, `DERIVED_COUNT_TWO_STUDY.md`, marks H1-H8 met 8/8: the round ledger grows honestly from derived 19 of 23 (82.60%) to derived 29 of 33 (87.87%) with `table` 1 and `addressed` 3 unchanged; the typed derivation planner's six solvable benchmark tasks gain their rows citing records `task-S1` to `task-S6` (speed 6 m/s, density 8 g/cm^3, 2.5 km in metres 2500 m, greatest height 8/5 m, molar mass 18 g/mol, oxygen mass fraction 8/9; the 24 controls stay held refusals); four new declared records match the live question path's symbolic school answers valued at declared points (like terms 11x - 8 and 3 at x = 1, quadratic roots x = 2 and x = 3 with sum 5, derivative 12x^2 - 4x + 7 and 15 at x = 1, indefinite integral x^3 + x^2 + C and 2 at x = 1 with C = 0); `derive_rule.verify` returns derived for all 21 of 21 records and the six task records with 0 refused; the rule's controls hold and a derivative record one away is refused; reach is unchanged (question path 33 of 34, 0 wrong, 1 refused, 34 paraphrases stable; grammar alone 2 of 34 with 1 wrong; typed planner 23; derive 14 / table 9); `derive_rule.py` and `blockers.py` have 0 float sites and 0 certain float divisions; `test_derive_rule.py` (16), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass 42 tests; the cached blockers measurement is re-taken and fresh at derived_count 29; the explanation of the one table row and three addressed rows and the walls there is recorded in `DERIVED_COUNT_STUDY.md` §9 with no class changed; Task 2 and Task 3 stay queued; no held check ran and no Lean verification is claimed).*
*Last altered 21 December 2026 (Phase 438, `WORK.yaml` row `machine-reading`, Task 1 part 1 of the owner's development queue, `DERIVED_COUNT_STUDY.md`, marks G1-G8 met 8/8: the round ledger grows honestly from derived 10 of 14 (71.42%) to derived 19 of 23 (82.60%) with `table` 1 and `addressed` 3 unchanged; three declared records the ledger did not list (`stepwise-power-36` 36 W, `thermal-voltage-300`, `fb-trace-resistance` 687/15625000 ohm) gain their rows; six new declared records match the live question path's own `derive` answers (molar mass of water 3603/200, definite integral 12, sine limit 5, projectile height 5 m, photon energy exact 1989/4000000000000000000000 J rounded to 4.97e-19, 3 metres in feet 1250/127); `derive_rule.verify` returns derived for all 17 of 17 records with 0 refused; the rule's controls hold and a water record one away is refused; reach is unchanged (question path 33 of 34, 0 wrong, 1 refused, 34 paraphrases stable; grammar alone 2 of 34 with 1 wrong; typed planner 23; derive 14 / table 9); `derive_rule.py` and `blockers.py` have 0 float sites and 0 certain float divisions; `test_derive_rule.py` (14), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass 40 tests; the cached blockers measurement is re-taken and fresh at derived_count 19; the prompt's owner decisions D-017 to D-023 are recorded: the three calibrated VNA traces and the audio file are brought into `source_material/ToDo/` with size and SHA-256, formula_wheel and rgb_study wiring is queued, HISTORY_RECORDED_NOW_V4_STUDY stays as-is, cent_compiler_v12/tests is left aside, the iron answer stays 55.84 as a known catch test, and ubp_system_kb, ubp_lang_kb_combined_v4, the owner Lean build and the standing checks stay on hold; no held check ran and no Lean verification is claimed).*
*Last altered 21 December 2026 (Phase 437, `WORK.yaml` row `supplied-items`: `DIMENSIONS_REQUEST_STUDY.md` reads the last named folder `RequestProject/` of the supplied `dimensions_aristotle` item against the tree: 6 files (5 Lean and one empty `.gitkeep`), 66,396 bytes, digest `4e74555c...e79a`; marks R1-R8 met 8/8; the five Lean files parse statically (1,408 lines, 99 declarations, the chain `Bounds` -> `Golay` -> `GolayOptimal` -> `Mirror` under namespace `GLM`, 0 code `sorry`/`admit`/custom `axiom`, 8 `native_decide` sites in `Golay` alone, every docstring claim name declared); the four target paths are free, `AxiomAuditAll.lean` names none, 15 bare names also occur in other tree namespaces and 0 fully qualified names clash; 4 of 8 headline results are already proved in the tree (`golay_optimal`, `negative_space_floor`, `weight4_resolvable_le`, `golay_weight_enumerator`) and 4 are new (parameter-free bounds `successProb_le_qpBound`, `card_mul_ballVol_le_side_info`; side-information `side_info_floor_universal`, `golay_side_info_needs_six`); the finite arithmetic holds exactly (enumerator sum 4096, `C(24,4) = 10,626 = 6 × 1,771`, 2325, `4096 × 1771 = 7,254,016 = 2²⁴ − 4096 × 2325`, share `1771/4096` = 43.24 %, weight-4 share `1/6`, 2 / 3 bits); toolchain `leanprover/lean4:v4.28.0` on both sides, `Main.lean` declares nothing, no file installed and no Lean claim; folder `RequestProject/` moves from `named` to `taken`; `tool dimensions request`, `tools dimensions-request` and 10 focused tests; item stays *tested*; the plan review is in §8.10 of the study).*
*Last altered 21 December 2026 (Phase 436, `WORK.yaml` row `supplied-items`: `LEECH_ROUND_STUDY.md` audits the supplied leechlean round folder `2_LEECHLEAN_STUDY/` against the tree: 25 files, 646,404 bytes, digest `ff8f24f2...784b`; marks R1, R3, R5 and R8 met and R2, R4, R6, R7 missed (4 of 8); the claimed port is absent from the tree (tree `leech_lean.py` 403 lines against the supplied 916; tools, study, data core and four test files absent; no `tool leechlean`, routes, cases or provisional entry; 438 tree Lean files against the round's 442); the Lean half stands (six files, five byte-identical, codec repaired import, 98 declarations, 0 code `sorry`/`admit`/`axiom`/`native_decide`); the logs read `EXIT 137` and `ABORT`, the record is at stage `tested` with 3 gaps and `45 records; 53 error(s)` FAILED, and the reported 15 of 15 help cannot be reached (0 of 15 answered, 6 of 6 controls refused, 5 of 6 held); the stored report is arithmetically consistent (15/15, 0 wrong, baseline 0/15, 6 controls, 42.5% and 51.6%, margin 91 per-mille); supplied Python static exactness 6 of 7 exact (numpy battery); folder `2_LEECHLEAN_STUDY/` moves from `named` to `taken`; `tool leech round`, `tools leech-round` and 10 focused tests; item stays *Lean written*, no held check ran, no stored measurement was retaken and no Lean verification is claimed).*
*Last altered 21 December 2026 (Phase 435, `WORK.yaml` row `supplied-items`: `NOWMOMENT_QUERY_STUDY.md` audits Phase 1 of the supplied `HISTORY_RECORDED_NOW_V4_STUDY` item over the package's own carriers: the loop in the item's order `Z, D, A, C, B` resolves at the first cell holding exactly one of the 142 declared carriers; on the carriers themselves 125 resolve at `Z` naming the carrier itself, 0 wrong, 17 refused, and `chemistry:Si` resolves at `Z` naming itself with exact `NowMoment` coordinate `0xfdffff`, coset weight 1 and tax `714155831670156941469307/1677721600000000`; the item's own rule yields 1 of 6 rows, all six accumulator states share denominator `2**29` and lie above 1 (0 of 6 in `[0,1)`), 0 of 6 TAX values are reproduced (135 of 142 carriers have TAX at least 1 but none has integer TAX at least 1; 2 have integer TAX 0), `0xBB67AE` decodes at coset weight 4 with six nearest codewords and no unique correction, and through the study's declared question-to-carrier map (the item supplies none) 1 of 6 questions resolves; the nonsense control is filled: 6 of 6 nonsense strings name no carrier and are refused before the loop, and given a real query's carrier 18 of 18 pairs trace identically to the real question (the loop reads the carrier, not the wording); marks Q7 and Q8 met, Q1-Q6 missed as the finding (2 of 8); 11 focused tests; `tool nowmoment query`, `tools nowmoment-query` and four English routes reach it; new module 0 float sites; supplied item unchanged (22,972 bytes), no held check ran, no stored measurement was retaken and no Lean verification is claimed).*
*Last altered 21 December 2026 (Phase 434, `WORK.yaml` row `supplied-items`: `LEECH_ABLATION_STUDY.md` measures the pre-registered leechlean held-out next-part diagnostic on the current 438-file `src/lean` tree: 365 train and 73 test files, 1,273,250 training transitions, 228,075 evaluated held-out transitions, 1,024 context parts; marks B1-B8 met 8/8; plain text 93,743 (41.1 %), raw 24-integer features 77,656 (34.0 %), current Leech codebook 77,147 (33.8 %), current class words 71,392 (31.3 %), unique 24-bit class assignment 71,392 (31.3 %), random-class control 74,869 (32.8 %); unique repair changes 602 words (7 in context) and no hits; three perturbations refused; new module 0 float sites; supplied files unchanged, no held check ran, no stored measurement was retaken and no Lean verification is claimed; `tool leech ablation`, `tools leech-ablation` and 8 focused tests).*
*Last altered 21 December 2026 (Phase 433, `WORK.yaml` row `supplied-items`: folder `demo/` of the supplied `leechlean` item is read in `LEECH_DEMO_STUDY.md`: 10 files (4 Python, 4 stored outputs, 2 Lean; 36,459 bytes; SHA-256 `cdea94f4...2c24`) read in full; all four Python files parse (442 lines; 3 float literals, 3 float calls, 5 random calls, 1 write site, 4 numpy imports, 4 leechlean imports); 0 Python `/home/z` paths, 1 old `/home/z` path in `demo_output.txt`; marks M1-M6 and G1-G8 met 8/8; sample equals current `Golay/Code.lean` byte-exact with 1,686 tokens, all in Leech, byte-exact round trip, energy 42,200, path squared 450,896, work integral exact; stitched file exact transform with 1,746 ticks (1,053 structural), 1,741 context, 0 part-known, 5 new, 1,736 known joins, 9 new, 4 new parts and byte-exact projection, six contexts match; directed moves 80,361 over 1,487,183 ticks, top six match, mean `17509696/26787`, median 592, top 50 `581288/1487183`, class census `{0:1, 2:526, 3:39992, 4:39842}`; proof journey 216 ticks (39+177), energy means `950/39` and `4282/177`, move mean `11344/43`, net squared 368, tortuosity `3545/23`; `kw:theorem` type 2 and 1,670/1,686 = `835/843` prints 99.1%; 8 claims and six perturbations refused; no new application gain claimed; `tool leech demo` with eight topics/routes, `tools leech-demo` and 8 focused tests; folder `demo/` moves from `named` to `taken`; item stays *Lean written*, no held check ran, no stored measurement was retaken and no Lean verification is claimed).*
*Last altered 21 December 2026 (Phase 432, `WORK.yaml` row `supplied-items`: folder `leechlean/leechlean/` of the supplied `leechlean` item is read in `LEECH_ENGINE_STUDY.md`: 14 Python files (125,648 bytes, 3,095 lines, SHA-256 `d9543bd6...93bd`) read statically, not imported or run; all parse, no cache, 0 `/home/z` paths, 0 clock calls, 1 write site; engine not float-free (52 float literals, 21 float calls, 24 random calls, 1 hash call, 11 numpy files, 2 scipy files); audit marks M1-M6 met 6/6, study marks H1-H8 6/8 with pre-registered clauses H5 and H6 missed on the stored records (5 of 25 shared joins match, 20 refused as structural joins; correction sieve sums 1,500 not 2,800); codebook 39,992 distinct Leech addresses and 1,487,625 tokens; cosets 39,390 occupied with occupancy `{1:38801, 2:577, 3:11, 4:1}`, class types `{2:414, 3:19617, 4:19359}`, minimum distance squared 32 and mean `19996/19695`; codec 442 exact round trips, ratio `35703000/4830283`; weighted energy 38,601,590; library 29,422 parts, 80,375 edges, 55,269 contexts; stitch 1,746 ticks, 4 new parts; 120 sample ticks match `Code.lean`; file subgraph 137 nodes/415 edges exact; 12 claim families and six perturbations refused; `tool leech engine` with seven topics and English routes, `tools leech-engine` and 8 focused tests; folder `leechlean/` moves from `named` to `taken`; item stays *Lean written*, no held check ran, no stored measurement was retaken and no Lean verification is claimed).*
*Last altered 21 December 2026 (Phase 431, `WORK.yaml` row `supplied-items`: folder `Designed-Dimensions_consolidated/` of the supplied `dimensions_aristotle` item is read in `DIMENSIONS_CONSOLIDATED_STUDY.md`: all 199 files classified (4,242,711 bytes); manifest and checksums 198 entries each with 196 matches, 2 absent (PDF and `__pycache__` pyc) and 3 extra; 21 Python files scanned (12 need absent libraries, 21 carry float/clock/math sites, 9 hardcoded `/home/z` paths, 23 write sites, README determinism claim contradicted); 140 exact rational certificates (5 sortie-2, 24 sortie-3, 111 sortie-4), d=4 record `0.262035` (floor `0.262034`), every tripwire clear; sortie-3 ledger 76 rows (26 ok, 50 failed, `R_d3_m11` collision file `0.301443` vs best `0.271386`), sortie-4 ledger 183 rows (111 ok, 72 failed, all 111 match files); frontier 17 rows, comparison 6 rows, gates 6/6 and smoke `28.515043` hold; 13 TeX files, 133 labels, 303 references, 0 undefined, 12 figures, 4 unused; 111 sortie-4 certificates match only the nested `lattice_studies` archive; 6 perturbations refused; `tool dimensions consolidated` with seven topic routes, `tools dimensions-consolidated` and 8 focused tests; item stays at *tested*, no held check ran, no stored measurement was retaken and no Lean verification is claimed).*
*Last altered 21 December 2026 (Phase 430, `WORK.yaml` row `supplied-items`: stored results of folder `working/` of the supplied `rgb_study` item now answer the GLM by topic in `RGB_WORKING_USE_STUDY.md`; marks A1-A6 met; 12 topics (`step41`, `step42`, `step43`, `step44`, `topk`, `memory`, `adaptive`, `review`, `steps32_40`, `certificate`, `rewire`, `documents`) built exactly from the 112 verified JSON files with 0 float values; Step 41 `826/75000` absolute and `23062/75000` temporal relation hits, audio 300000 frames at 44100 Hz, puzzle 1000 rows `0/4284`; Step 42 14 views; Step 43 16 views and horizons `[1,2,4,7]`; Step 44 4 views with `329718` and `231183` model bytes saved; top-k 21 cases and 92 comparisons with `dpisha` reference 22016 pixels/4155 ranks/17861 literals/15056 certified queries; memory decision and 5 runs; adaptive 5 labels; review 8 statuses and answers; Step 32-40 counts and Step 39/40 totals; certificate 7/43/72/6; rewire and documents; `tool rgb working <topic>` and `tools rgb-working <topic>` answer text and JSON; previously failing specific GLM questions exit 0; 14 focused tests pass; `intake use` records the passing Step 41 run; supplied bytes unchanged, no script run, no measurement retaken, no held check and no Lean verification).*

*Last altered 21 December 2026 (Phase 429 review: Phase 428's intake script-count repair left `rgb_scripts` mark F6 false and broke `tool rgb scripts` and `GLM.py -q "what is in rgb scripts"`; the audit now checks the repaired count, the tool reports marks 8/8, the 10 focused tests in `tests/test_rgb_scripts.py` pass, and the record notes the check found this regression; no held check ran and no Lean verification is claimed).*

*Last altered 21 December 2026 (Phase 428, `WORK.yaml` row `supplied-items`: folder `working/` of the supplied `rgb_study` item is read in `RGB_WORKING_STUDY.md`: 116 files (112 JSON, 2 Python, 2 markdown), 52,934,766 bytes, SHA-256 `fd6146c9...a8b7`; marks W1-W8 met; all 112 JSON artifacts in 32 format families verify with 0 invariant failures (26 adaptive experiments, 15 comparison rows, 8 production files, 5 multi-image, 5 cold, 10 policy, 1 capacity, 20 admission/bin_refs/palette rows, 22 memory benchmarks, 5 decision links, 21 top-k/pilot cases, 92 comparisons, 6 pilot links, 1 open review, Step 32 23 methods, Step 33/34 7 domains each, Step 35 6,635 blocks/7 domains, Step 36 98 methods/7 domains, Step 37 70 rows/10 domains, Step 38 560 rows/10 domains, Step 39/40 10 domains each, Step 41 4 domains/14,504 stream metrics, Step 42 28 views, Step 43 32 views, Step 44 4 views/1 review, 7 replay source hashes); 237 `/home/ubuntu` references in 105 files rewired (35 to 14 existing paths, 202 external to 10 absent paths); repaired certificate reaches all 4 declared states on the 343-colour fixture (7 complete, 43 tie-complete, 72 exhaustive, 6 inconclusive; 122/122 non-inconclusive oracle matches) while supplied emits 2; README 13/14 and Whiteboard 19/20 hash claims with the Step 41 full SHA typo corrected in the record, 17 absent working references (15 files, 2 dirs) and 10 absent script refs recorded, intake script count 27 to 32 repaired; supplied bytes unchanged, supplied scripts and working Python not run/imported, no stored measurement retaken, timing/RSS/PIL/image/audio/puzzle/replay/benchmark/held/Lean claims refused; `tool rgb working` with three English routes and `tools rgb-working` answer with marks first; 9 focused tests pass; folder `working/` moves from `named` to `taken`; item stays *study_drafted*, no held check ran and no Lean verification is claimed).*

*Last altered 21 December 2026 (Phase 427, `WORK.yaml` row `supplied-items`: folder `scripts/` of the supplied `rgb_study` item is read in `RGB_SCRIPTS_STUDY.md`: 32 Python files, 329,106 bytes, SHA-256 `5b1a828f...7958`; marks F1-F8 met; 6,232 lines, 0 float literals, 0 float calls, 22 path joins and 13 numeric true divisions (10 image scaling, 3 timing), 10 PIL files, 20 `/home/ubuntu` refs in 9 scripts; exact RGB packing/bins/bounds/top-256 oracle/certificate verified, 512-colour palette 32 queries with 29 tie-complete and 3 exhaustive states, 64-colour palette 8 exhaustive queries, 16,384 bin and 1,944 unvisited bound checks with 0 failures, 262,144 centre max-radius bounds None, 4 declared states with 2 emitted and 2 unreachable (`certified_complete`, `inconclusive`); 100 variant configurations / 2,400 lists and 8 sparse queries with 0 mismatches; Step 38 raw/minimum/explicit 111/71/88, bitmap 5, Step 40 payload 76, Step 42 header 25, Step 44 wrapped 133 and compact model 58 bytes, 5 schema and 8 gate rejections, 4,097 ceil-div checks; six finite defects recorded (27 vs 32 scripts, 10 absent script refs, 4 declared/2 emitted states, inconclusive documented not emitted, 13 numeric divisions, 20 `/home/ubuntu` paths and absent `data/dpishaB8rzyn.jpg`); PIL/image/audio/puzzle/stored-working/wall-clock/RSS/benchmark/held/Lean claims refused; `tool rgb scripts` with three English routes and `tools rgb-scripts` answer with marks first; 10 focused tests pass; folder `scripts/` moves from `named` to `taken`; item stays *study_drafted*, no held check ran and no Lean verification is claimed).*
*Last altered 21 December 2026 (Phase 426, `WORK.yaml` row `supplied-items`: folder `exact_arithmetic_study/` of the supplied `exact_arithmetic_study` item is read in `EXACT_VISIBILITY_STUDY.md`: 117 files (61 CSV, 20 JSON, 9 Python, 9 text, 8 PNG, 5 Markdown, 3 JS plus two `.DS_Store` 6,148 bytes each), 33,533,333 bytes, SHA-256 `5880ab84...2354`; marks F1-F8 met; all 15 cases in the four archives (60/60 exact summary records) reproduce the exact branch (deaths 19/None/14/17/20/None x6 GD/16/None/17/None; events empty 60/60; GD classes 6/6), all 67,500 run-CSV rows match exact denominator bits, and the control CSV matches its first 19 bits and cap-`2^24` freeze at 9,738,873 after death step 23; five cap deaths 15/17/19/21/23 match actual caps `2^16..2^24` with stored keys off by one, all 80 round-trip booleans and eight failure counts match (float64 max residual stored-only), JS E/D/G/A checks, certified-Hénon 17 records (3 escapes, 1 premature, 14 non-null vacuous steps) and analysis-table joins hold; nine finite defects recorded (12 vs 15 cases, finite decimal inputs `-1/(7×10^30)` / `-1/(3×10^30)` / `+1/(3×10^30)`, threshold text mismatch, diffusion finite decimals, cap keys, two rounded multiplier heads, non-decreasing bits label with constant dyadic bits 3, stored-only giant control bits); float/decimal/mpmath/Node/empirical/PNG/log/wall-clock/qualitative claims refused; `tool exact visibility` with three English routes and `tools exact-visibility` answer with marks first; `tests/test_exact_visibility.py` 10 focused tests pass; folder `exact_arithmetic_study/` moves from `named` to `taken`; item stays *Lean written*, no held check ran and no Lean verification is claimed).*
*Last altered 21 December 2026 (Phase 425, `WORK.yaml` row `supplied-items`: folder `radix_grid_pure_int/` of the supplied `exact_arithmetic_study` item is read in `RADIX_GRID_STUDY.md`: 13 files (4 PNG, 2 Python, 2 text, one JSON, one CSV, one HTML, one XLSX plus `.DS_Store`), 2,822,374 bytes, SHA-256 `19454a1f...a634`; marks F1-F8 met; the pure-integer generator has 0 floats (default k=6, executed k=12) while the figure script is not run (5 float literals, numpy/matplotlib, undefined `grid`); all 65,536 JSON cells equal the integer formula on all ten fields (8,333 exact, 57,203 noisy, 39,895 coprime, max ECW 7, ECW histogram 8333/10962/15619/15365/9574/4424/1134/125, 255 colours, green 8,333, red 1,363, no `#FFFF00`, noisy intensity 1..255); all 65,536 colours agree across CSV, HTML and XLSX with 255 solid style fills; finite document claims hold (8,333 count, 21 smooth-denominator columns, 256-cell exact diagonal with coprime only at (1,1), 128 ratio-1/2 and 128 ratio-2 cells exact, 39,895 reduced colour classes, zero remainder iff exact, non-zero remainder for all 57,203 noisy cells including 20,121 with gcd > 1), while the absent yellow endpoint, PNG pixels/.DS_Store, workbook formatting/timestamps, qualitative entropy and squares packing are refused; `tool radix grid` with three English routes and `tools radix-grid` answer with marks first; `tests/test_radix_grid.py` 10 focused tests pass; folder `radix_grid_pure_int/` moves from `named` to `taken`; item stays *Lean written*, no held check ran and no Lean verification is claimed).*
*Last altered 21 December 2026 (Phase 424, `WORK.yaml` row `supplied-items`: folder `Exact Integer Wobble/` of the supplied `wobble` item is read in `EXACT_WOBBLE_STUDY.md`: 14 files (2 Python, 7 JSON, 2 Markdown, 2 PNG plus `.DS_Store`), 2,656,989 bytes, SHA-256 `f846800b...80ab7`; marks F1-F8 met; `mantissa.py` byte-identical to `reasoning/mantissa.py`, `exact_integer_study.py` static defects (3 float literals, 13 float calls, 2 `/home/z` paths, numpy/time imports, absent `phase1_convergence`) and not run; 59 exact study entries and 71 mean-run decimals match with 7/7 exact constant generators and exact integer comparative means; extended mantissa 41/41 (27 dyadic, 14 odd prime), harmony 50/50, Cesaro 7/7, Golay 4,096 census with mean `3433/1024`, unique 2,325 / ambiguous 1,771, NRCI regimes 7/7, extended primes 24/24, Sturmian targets 29; awareness 7/7 with 48 bits lost; Protocol I 19,995 positional transitions (mean `3999/2000`), max 14, Gray 1; 9 ordered null samples and 11 TMM samples exact; earlier float study defect 4 negative counts and 57 sums not 600; float entropies, reflectance optics, Protocol IV persistence, NRCI transcendental taxes, capped sentinel periods, PNG pixels and wall-clock refused; `tool exact wobble` with three English routes and `tools exact-wobble` answer with marks first; `tests/test_exact_wobble.py` 10 focused tests pass; folder `Exact Integer Wobble/` moves from `named` to `taken`; item stays *Lean written*, no held check ran and no Lean verification is claimed).*
*Last altered 21 December 2026 (Phase 423, `WORK.yaml` row `supplied-items`: folder `design-track/` of the supplied `dimensions_aristotle` item is read in `DESIGN_TRACK_STUDY.md`: all 23 files classified (4 Python, 5 JSON, 6 CSV, 3 Markdown, 4 text, 1 HTML; 879,674 bytes; SHA-256 `701f78bd...e15d`); marks F1–F8 and module marks F1–F8 met; cyclic Golay 4,096 codewords with weight enumerator `{0:1, 8:759, 12:2576, 16:759, 24:1}`, self-dual, minimum distances 8 and 7, perfect identity; 4,096 cosets with leader histogram `{0:1, 1:24, 2:276, 3:2024, 4:1771}`, 1,771 weight-4 cosets with six leaders and 10,626 tetrads, 1,771 sextets with disjoint covering tetrads, octad pairwise unions and XOR all-ones, canonical profile 15 / 384 / 360, 77 orbits of 23 and matching weight atlas; stored `coset_catalog.csv` and `mirror_sextets.csv` match all derived leaders and ranks; Lemma EIO 669,438 parity checks with 0 failures over 10,626 branch cases, 3-bit Arm A selects 10,626/10,626 with 9 touches, Arm B worst 5 best 1, Arm C 0 observations / 3 bits; Arm-A v1 7 incidences, 5 coordinates, detection 7,084/31,878 = 22.2222%, per branch `[0,0,1771,1771,1771,1771]` and the documented 9-touch defect; corrected v2 9 incidences, 6 coordinates, selection 10,626, single 10,626 (1/3), double 10,626 (1/3), triple 0 with silent swap `j -> 5-j`; stored checks 26/26, 22/22, 22/22, 43/43, 3/3; six CSV row counts 80/1,771/4,096/1,771/16/16; 16 hole classes joined, all 16 corrected rows rank-24 `A1^24` at boundary 46 and nearest 48, 14 changed classes (AA and CC0 unchanged), 98,304 delivered mismatches corrected to 0, M24 `244,823,040 = 2^10 * 3^3 * 5 * 7 * 11 * 23`; all 4 supplied Python files parse with 0 float literals and 0 `float()` calls and no numpy or random import; new module 0 float sites; void/census23 geometry, wall-clock `time_s`, op/latency counters and the protocol body's old M24 anchor `311,351,040` are refused; `tool design track` with three English routes and `tools design-track` answer with marks first; `tests/test_design_track.py` 10 focused tests pass in 1.06 s; folder `design-track/` moves from `named` to `taken`; the item stays at *tested*, no held check ran, no stored measurement was retaken and no Lean verification is claimed).*
*Last altered 21 December 2026 (Phase 422, `WORK.yaml` row `supplied-items`: folder `3_leech_bridge/` of the supplied `leechlean` item is read in `LEECH_BRIDGE_STUDY.md`: all 17 files classified (14 Python, 3 JSON; 24,944,533 bytes; SHA-256 `e17ca96c...c727`); marks F1–F8 and module marks F1–F8 met; the 39,992-part codebook equals `data/codebook.json` on every key and address with all addresses in the tree's Leech lattice; the 442-file move corpus has 80,361 distinct moves over 1,487,183 ticks in 442 sequences, all in Leech and summary matching; the tree class map gives 63,257 class words, rank 24, one zero-class move / 8,824 occurrences and zero homomorphism failures on all 442 sequences; the distinct type census is `{0:1, 2:526, 3:39992, 4:39842}` and weighted `{0:8824, 2:17787, 3:800401, 4:660171}` with zero q-form mismatches; exact distinct mean norm² is `17509696/26787` (654), median 592, top-50 share `581288/1487183` (39%), top five counts/types/norms match the demo; all 14 supplied Python files parse, the new module has 0 float sites, and SVD embedding, KD-tree correction, random corruption, closure null, wall-clock elapsed, old 442-file source snapshot and demo percentages are refused; `tool leech bridge` with three English routes and `tools leech-bridge` answer with marks first; `tests/test_leech_bridge.py` 10 focused tests pass; folder `3_leech_bridge/` moves from `named` to `taken`; the item stays at *lean_written*, no held check ran, no stored measurement was retaken and no Lean verification is claimed).*
*Last altered 21 December 2026 (Phase 421, `WORK.yaml` row `supplied-items`: folder `01/` of the supplied `catenary_hodge_package` item is read in `CATENARY_FOLDER_ONE_STUDY.md`: all 39 files classified; marks F1–F8 and module marks F1–F8 met; exact ladder enumerators including the true ternary Golay `{0:1, 6:264, 9:440, 12:24}` and the truncated `[14,7,2]`, full binary AND closure (Golay `115648/16777216 = 1807/262144`) and ternary wrong-field controls `3769/531441` XOR and `401/6561` AND against GF(3) additive closure 1, the Gray map bijection and Lee isometry 16/16, 117 block-sum projections, zero-syndrome energy `4096/4096`, `H G^T = 0`, octad intersections `{0,2,4,8}`, capstone axis rows 4/4/5 and 5 Rosetta entries, and the module-2 identity census `262144/128/262016` against the tree alignment `2048/260096`; the sampled or fitted `n_c = 13` midpoint (`beta_and` 6), stored Z4 `0.4x` FAIL, dispersion `R^2 = 0.0001` FAIL, BSC `0.15` sample, Leech 28,936 of 196,560 points with `top3_isotropic` false against a verdict saying isotropic, and UBP physical readings are refused; `tool catenary folder one` with three English routes and `tools catenary-folder-one` answer with marks first; `tests/test_catenary_folder_one.py` 11 focused tests pass in 19.99 s; folder `01/` moves from `named` to `taken`, so all three folders are taken; supplied bytes unchanged (39 files, 1,221,823 bytes, SHA-256 `7a29440f...c97a5`); the item stays at *tested*, no held check ran, no stored measurement was retaken and no Lean verification is claimed).*
*Last altered 21 December 2026 (Phase 420, `WORK.yaml` row `supplied-items`: after the Phase 419 review bound S3 to the compiler `mult` fixed vectors and removed dead reads (commit `402419a7`), `CENT_SQRT_ROUTE_STUDY.md` closed the `sqrt` mirror loop on `cent_compiler_v12`: `sqrt` has a settled operation contract (`13/13` checks), target interface and registry `implemented_tested`, and `cent transfer sqrt --validate` passes `3/3` fixed vectors via `log-domain-sqrt` with `9/9` checks both automatic and named (adapter `cent_compiler/targets/glm.py:log_domain_sqrt`, output certificate `partial`); the compile velocity certificate stays `partial` with stages `scale`/`div`/`sqrt` at `gap`/`pass`/`gap` and `1/3` passing, `sqrt` stage interface null and reason `no declared log-domain transfer adapter for primitive 'sqrt'`, boundaries both unresolved (`2 -> 3` `no declared stage interface for sqrt`), composition not certified; side by side `scale` has 6 declarations, refused transfer and derived `scale(x, k) = mult(x, k)` `5/5` exact, `div` `3/3`, and exact sample `energy = 3/4`, `mass = 3/8` gives `3/2 -> 4/1 -> 2/1`; handoff names `scripts/rebuild_lean.sh`, `intake confirm-build cent_compiler_v12` and optional compiler wiring; `tool compile sqrt`, its four English routes and `tools compile-sqrt` print marks Q1–Q4 and R1–R4 first (`8/8` met); 12 focused tests pass; `GLM.py -q "show the compiler sqrt route"` exits 0; supplied item unchanged (343 non-cache files, 4,824,833 bytes, SHA-256 `71094ca3ba14…`), item stays at *lean_written* parked only on the owner-side Lean build and optional compiler wiring; no held check ran, no stored measurement was retaken and no Lean verification is claimed).*
*Last altered 21 December 2026 (Phase 419, `WORK.yaml` row `supplied-items`: the cent compiler scale gap is answered without a manual contract in `CENT_SCALE_ROUTE_STUDY.md`: six compiler declaration files settle `scale` (vocabulary, material interface, grammar, evaluator, program, discovery) and the registry says `implemented_tested`; `cent transfer scale` is refused as an unknown operation contract (10 known names) while `cent transfer mult` passes 3/3 fixed vectors via `log-domain-arithmetic` with 9/9 checks; the velocity formula stays partial (1/3 stages) with scale gap factor `2/1`, div 3/3 and sqrt gap; the derived rule `scale(x, k) = mult(x, k)` gives 5/5 exact vectors, maps the stage to `mult(energy, 2)`, gives `3/2` for `energy = 3/4` and the wrong-factor control fails; limits: mult adapter positive-only tolerance `1/10000`, scale still refuses, compile stays partial, no manual contract or supplied edit; `tool compile scale`, its English routes and `tools compile-scale` print marks S1–S4 first (4/4 met); 10 focused tests pass in 2.63 s; `GLM.py -q "show the compiler scale route"` exits 0; supplied item unchanged (343 non-cache files, 4,824,833 bytes, SHA-256 `71094ca3ba14…`), item stays at *lean_written*, no held check ran and no Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 417, `WORK.yaml` row `supplied-items`: the three unread folders of `cent_compiler_v12` are read in `CENT_UNREAD_FOLDERS_STUDY.md`: `patches/` has `d10_unblock.patch` with 343 sections (314 mode-only, 29 changed, 73 hunks, 7 new files), supersets `d8` and `d9`, all 7 new files present, and a reverse dry-run checks 339 files with exit 0; `review/refuter_demo.py` prints a Tier-D ledger with `ok` true, 13 instances, 8 generated negatives, 10 derived obligations (8 observable-separation, 1 bounded-state, 1 mean-reconstruction), 0 authored and one retired lead; `tools/export_capabilities.py` prints 29 atomic and 12 composite primitives, 41 contracts all `implemented_tested` and tiers 13/8/5/3; the transfer lookup knows 10 names and refuses `scale` as an unknown operation contract although the registry says `implemented_tested` (the root-cause mismatch), while `sqrt` and `div` pass 3/3; `tool compile patches`, `tool compile capabilities` and `tool compile refutations` answer with English routes and `tools compile-folders` prints marks P1–C2 first (4/4 met); 9 focused tests pass in 3.18 s; the `CENT_WHEELS_STUDY` register moves the three folders from unread to taken, `tools item-depth` reports 0 unread recent folders with one missing row for `erdos_lefttosolve_study/raw`; all six study marks P1, R1, C1, C2, A1 and I1 are met; supplied item unchanged (343 non-cache files, 4,824,833 bytes, SHA-256 `71094ca3ba14…`), item stays at *lean_written*, no held check ran and no Lean verification is claimed).*
*Last altered 20 December 2026 (Phase 415/416, `WORK.yaml` row `supplied-items`: Phase 415 updated the older hidden-memory frame's longer-walk refusal and the older `HIDDEN_MEMORY_STUDY.md` to point at `tool hidden memory longer` and `HIDDEN_MEMORY_LONGER_STUDY.md` instead of saying no measurement is held; the frame's eight declared questions, 6 correct / 2 correct refusals / 0 wrong score and 8 checks stay unchanged. Phase 416 audited the `cent_compiler_v12` certificate gaps in `CENT_CERTIFICATE_GAPS_STUDY.md`: five declared formulas compile, four have clean check lists and `velocity = (2 * energy / mass)^(1/2)` is partial with failed checks `validated transfer handoff` and `stage boundary contracts`; its stages are `scale` (gap), `div` (pass, 3/3 fixed vectors, `log-domain-arithmetic`) and `sqrt` (gap); its two boundaries are unresolved (`no declared stage interface for scale`; `no declared stage interface for sqrt`) with 0 compatible and 0 incompatible; the compiler's own direct transfer validation passes `div` 3/3 and `sqrt` 3/3 via `log-domain-sqrt` while `scale` is refused as an unknown operation contract; `tool compile gaps` with three English routes and `tools compile-gaps` print marks K1–K4 first; 9 focused tests pass, all six study marks K1–K6 met, the supplied item is unchanged (343 non-cache files, 4,824,833 bytes, SHA-256 `71094ca3ba14…`), the item stays at *lean_written*, no held check ran and no Lean verification is claimed).*
*Last altered 20 December 2026 (Phase 414, `WORK.yaml` row `supplied-items`: the open question of the supplied `hidden_memory` ToDo item is measured in `HIDDEN_MEMORY_LONGER_STUDY.md`: the `WALK = 4` baseline matches all seven published figures; at `WALK = 6` the 7-bit register gains `10637/589824`, clears the floor `1/100`, has control gain 0 and oracle 1, and beats history `15947/73728` with `42749/147456` (bar met True); `WALK = 5` gains `691/122880` under the floor; the 14-bit second-order register at `WALK = 4` loses `383/49152`; marks J1, J2, J3, J4, J6, J7 and J8 met, J5 missed as the finding; `tool hidden memory longer` with three English routes and `tools hidden-memory-longer` print marks J1–J6 first (5/6 met), 10 focused tests pass in 15.13 s; the item's disposition changes from declined to helps, its stage stays *tested* because its Lean file and the owner's build remain, the supplied bytes are unchanged (12,341 bytes, SHA-256 `cc1e0598…311486`), no held check ran and no Lean verification is claimed).*
*Last altered 20 December 2026 (Phase 413, `WORK.yaml` row `supplied-items`: Phase 2 of the supplied `HISTORY_RECORDED_NOW_V4_STUDY` ToDo item is audited in `NOWMOMENT_ESCALATION_STUDY.md`: the canonical `octad_pair_hole` center has 16 ones and 8 zeros, raw squared distances 16/16 to two Leech octad vertices and separation 64, and its opening matches the item's entries; the zero-padded 24D center has no 32D Barnes-Wall address at the coarse resolution (`x mod 2` is not an outer codeword) while the known point `(4,0,...,0)` is accepted; `QR(47)` is the binary `[48,24,12]` code with Construction A minimum 2, while the ternary 48D route is the Pless symmetry code `C(23)` `[48,24,15]` with even sublattice and extremal neighbour `N2` minimum 6, `A_48 = 96` and 96 even-twos full-weight codewords; zero-padding the center or either octad puts no vector in either code, both halves of `C(23)` are information sets, the 48D distances stay 16/16, and the item supplies no lift map, so the stronger minimum distance does not break the tie; marks E1, E2, E5, E7 and E8 met, E3, E4 and E6 missed as the finding; `tool nowmoment escalation` with three English routes and `tools nowmoment-escalation` print the marks first, and 10 focused tests pass (51 with the ladder, v4-parts and idle-parts tests); the item stays at *study drafted*, Phase 1 stays open, no supplied bytes changed, no held check ran and no Lean verification is claimed).*
*Last altered 20 December 2026 (Phase 412, `WORK.yaml` row `supplied-items`: folder `lattice_studies/` of the supplied `dimensions_aristotle` item is read in `DIMENSIONS_LATTICE_STUDIES_STUDY.md`: 598 files (11,707,829 bytes), 461 distinct hashes, 84 duplicate groups and 137 extra files; 228 nested packing files match the five earlier taken folders (each omits only `.DS_Store`), paper 198 consolidated + 7 supplementary, design-track 33 vs 23; the `glm_package` reference objects rebuilt without importing: 4096 Golay codewords, leader census 1/24/276/2024/1771, checksums 539488205/35560637, 1771 sextets, partial labels, 759 octad tags nonzero, 1771 triggered tags distinct, batch bits 3/6/8/11/13, soft radius 8 sharp; static Lean index 22 files, 5,453 lines, 280 theorem/lemma, 0 sorry/admit/axiom, 115 names with 3 definitions; design 4096 cosets, 1771 sextets, M24 244,823,040, HPSKL and gated-free logs and relaxation rows; 115 Python files with 2,765 sites (22 clean, 93 dirty); five perturbations refused; `tool lattice studies` with three English and five topic routes, `tools lattice-studies`, 10 focused tests; folder moves `unread` to `taken`; no unread folder remains; no held check ran and no Lean verification is claimed).*
*Last altered 20 December 2026 (Phase 411, `WORK.yaml` row `supplied-items`: folder `sortie3-package/` of the supplied `dimensions_aristotle` item is read in `DIMENSIONS_SORTIE3_STUDY.md`: 74 files (946,346 bytes), MANIFEST 72 paths and CHECKSUMS 71 full SHA-256 entries (70 matching), 14 Python files split 5 sortie-3 and 9 carried, 435 float/clock/math/random sites in all 14, 24 exact certificates and 26 verified ledger bodies with the R_d3_m11 tag collision (best 0.271386 ledger-only, file 0.301443), 76 ledger rows (26 ok, 50 failed, 70 tags, time total 4411/5 s, 26 OK tripwires), 17 frontier rows and a stale comparison table, gate smoke 28.515043 OK, five perturbations refused; `tool sortie three` with three English and five topic routes, `tools sortie-three`, 10 focused tests; folder moves `unread` to `taken`; no held check ran and no Lean verification is claimed).*
*Last altered 20 December 2026 (Phase 410, `WORK.yaml` row `supplied-items`: folder `Designed-Dimensions_fourth-sortie/` of the supplied `dimensions_aristotle` item is read in `DIMENSIONS_SORTIE4_STUDY.md`: all 53 files are classified (1,220,755 bytes: 22 Python, 12 TeX, 8 JSON, 4 markdown, 2 JSONL and one each text, HTML, BibTeX, csv, `.DS_Store`), `MANIFEST.txt` has 49 entries with 48 present and matching their 32-hex SHA-256 prefix, the study PDF absent and 5 extra (two supplied Python files, `diag_sortie4.py` and `sortie4_pinned.py`, are unlisted), the 22 Python files split into 8 sortie-4 modules and 14 carried shells, the worklog has 10 task headings and mentions sortie 4 zero times, and 9 files need absent scipy/mpmath/sympy; the doctrine scan finds 306 float literals, 135 float calls, 56 clock calls, 36 math calls and 2 random sites across 21 files (four of the five core modules; only `golay_exhaustive.py` is float-free), the report's Gate C′ π formula (`atan(1/2)+atan(1/3)`) differs from the code (Machin 1/5 and 1/239), all six certified ledger rows record zero modular reconstruction matches of 5 or 7 components and `modular_crosscheck` never tests that count; independent interval sandwiches hold for π, `e^-1`, `sqrt2` and `e^-pi` (`sqrt2` floors to 1.414213), the three simplex controls pass (segment `-4`, unbounded ray, equality pair `[7, -5]`), the cubic cuts are 1, 2, 3, and the modular solve is `[6930, 5388]` mod 10007; all six stored certificates verify exactly (13 checks each) with bounds 32.362625, 0.538432, 0.596512, 0.444679, 0.375418 and 0.350827 (exact floors, report and ledger match, all `T_p = floor5(8*pi*beta)`), only d=1 m=11 tighter than sortie 3 and four rows looser, d=23 using the published `T_p` and first three CE contacts, and the three tags shared with sortie 6 differing in stored body (d=2 bound 0.444679 against 0.444677); the 18-row ledger has 6 certified, 12 failed, 15 distinct tags, 3 duplicate rows and time total 15692/5 s, Gate C′ true on 4, false on d=1 m=9 (division by zero polynomial, shown as a dash) and absent on d=23 (`KeyError(23)`), Gate F recorded on 3 rows and missing on 3; the report's m=19 and d=2 m=11 walls have no ledger row and d=8 m=13 says dual root pairs where the ledger says `W has 2 distinct roots in (0, oo)`; the carried sortie-3 ledger has 76 rows, 26 ok, 24 distinct tags and 26 OK tripwires with no `certs/sortie3`, against the worklog's 22 certified and 72 jobs; the Golay audit is rebuilt in integers (4096 codewords, weight enumerator 759/2576/759, 2325 decodable cosets, 1771 six-way cosets each with 6 weight-4 candidates, 10626 = C(24,4), 9523200 decode and 7254016 certificate words matching stored JSON), and five perturbations are refused; `tool sortie four` and `tools sortie-four` answer with marks M1–M6 first (6/6 met in 3.86 s), and 10 focused tests pass; folder `Designed-Dimensions_fourth-sortie/` moves from `unread` to `taken` and supplies `certs/sortie4/` needed by the fifth-sortie selftest; the LP flights, full Gate C′ widths, Gate F on the remaining certificates, scipy/mpmath/sympy modules, unlisted pinned raster and any Lean verification are not taken; the item stays at *tested*; no held check ran, supplied bytes and stored measurements are untouched and no Lean verification is claimed).*
*Last altered 20 December 2026 (Phase 409, `WORK.yaml` row `supplied-items`: folder `Designed-Dimensions_fifth-sortie/` of the supplied `dimensions_aristotle` item is read in `DIMENSIONS_SORTIE5_STUDY.md`: all 44 files are classified (2,556,707 bytes), the two reports are identical, `MANIFEST-consolidated.txt` is the consolidated edition (198 entries: 32 present, 27 match, 5 stale, 166 absent, 12 extra), 7 of 8 Python files need absent scipy/mpmath/sympy (only `ph_core.py` stands alone) and the `certs` folder is absent; all eight marks H1–H8 hold: the Laguerre zero-padding fix is verified (naive fails on `[1, -1]`, hardened returns `[0, 1]`), fast condition rows equal the original on m=9 and m=11, the Bareiss affine basis and active vertex equal rational elimination, `certify_structured_k1` is defined twice identically, the published six-contact construction has degree `4*6+2=26`, 14 even coefficients against 14 double-zero conditions, a 14x14 determinant 26528 mod 1000003 (non-zero over Q, zero on a repeated contact), an m=33 even-sector system of rank 31 in 32 unknowns with one free parameter that fails by the exact `U=V` sign contradiction at `T_p`, and the parity law forces odd degree; the 13-row ledger has 0 certified rows, 7 distinct tags, 6 duplicates, time total 10042/5 s and two `max_rounds` exceptions; the report's m=28 parity reason, pass-one/fifth-shell/kappa-2 atlas claims, zero-tripwire statement and m=13 1431.935029 selftest claim are not supported by the folder's source and ledger; E8/A2/D4 shell counts hold and five perturbations are refused; `tool sortie five` with three English routes and five topic routes and `tools sortie-five` answer with marks M1–M6 first (6/6 met in 2.09 s), and 10 focused tests pass; folder `Designed-Dimensions_fifth-sortie/` moves from `unread` to `taken`; the LP flights, 40-digit Poisson check, sympy symbolic test and any Lean verification are not taken; the item stays at *tested*; no held check ran, the supplied bytes and stored measurements are untouched, and no Lean verification is claimed).*
*Last altered 20 December 2026 (Phase 408, `WORK.yaml` row `supplied-items`: folder `sortie6-package/` of the supplied `dimensions_aristotle` item is read in `DIMENSIONS_SORTIE6_STUDY.md`: all 36 files are classified (472,358 bytes; 12 TeX, 9 Python, 5 JSON), 13 of the 14 stored checksums match and `Designed-Dimensions_Study.pdf` is listed but absent, and 7 of 9 supplied Python files need absent modules (`ph_core`, `ph_exact`, `ph_lattices`, `ph_pinned`, `sortie4_engine`, `sortie4_run`; only `ph_bareiss.py` stands alone); all eight marks H1–H8 hold: Gate M is rebuilt in exact integers to order 30 (Delta two ways, tau(n) = sigma_11(n) mod 691, theta_Leech with the twelve stored shells 196560..169931095326720, 196560 = 1104 + 759*128 + 98304 with 759 octads counted on the tree's G24, E8 shells 240/2160/6720/17520, stored report and log matched), the four stored rational certificates pass all 12 exact checks with truncated six-decimal bounds 0.596512, 0.444677, 0.350827, 0.300170 (two one below the nearest rounding), the 10-row flight ledger and run log agree (4 certified, 6 named walls), the 15-row quadratic-field ledger is read (Q0 3/3 ok; Q1 2 accepted at delta=1/64 left open, 10 refused `Ubar(T_p) > 0`) with the gcd root reduction false for irrational roots (`t - sqrt(2)`), the `B = 0` branch skipping the root count and the report's unsupported `delta = 1/32` statement named, the twin-root demonstration rebuilt (Sturm count 2, two disjoint rational isolating intervals, the 1100-rung ladder sees 0 sign changes), and four perturbations refused; `tool sortie six` with three English routes and a certificate route and `tools sortie-six` answer with marks M1–M6 first (6/6 met in 2.87 s), and 17 focused tests pass; folder `sortie6-package/` moves from `unread` to `taken`; the 10-job simplex flight, the VAS/Bareiss runtimes, the missing PDF, an independent Leech construction and the "no floats anywhere" wording are not taken; the item stays at *tested*; no held check ran, the supplied bytes and stored measurements are untouched, and no Lean verification is claimed).*
*Last altered 20 December 2026 (Phase 407, `WORK.yaml` row `supplied-items`: folder `explorations/` of the supplied `dimensions_aristotle` item is read in `DIMENSIONS_EXPLORATIONS_STUDY.md`: all 4 files are classified with sizes and SHA-256 (7,522 bytes); all eight marks H1–H8 hold: the G23 substrate is rebuilt in integers (4096 codewords, distance 7, standard weight enumerator, perfect 3-error-correcting, low 12-bit bijection), all 4096 one-bit extensions have distance at least 7 (distances `{7: 4095, 8: 1}`; only mask 4095 is G24, mask 0 is G23 with a dead coordinate) and covering radius at most 4 (all 4096 syndromes hit, max list 6), the stored 8-row `extension_family_output.txt` table is reproduced byte for byte and row for row (silent values 0..8855 = 35 × weight-7 counts 0,77,112,125,128,141,176,253), the silent formula holds for every mask and the direct definition agrees on `f = 0, 1, 4095`, the four stored annealing codes re-cost exactly (`ss` 180393, 181767, 179697, 177813), and the controls separate (complement pairing, raw enumeration, four perturbations refused); `tool extension family` with two English routes and a mask route and `tools extension-family` answer with marks M1–M6 first, and 11 focused tests pass; folder `explorations/` moves from `unread` to `taken`; the annealing search itself, the two empty `d >= 7` runs, the missing `STUDY-REPORT.md` and codes outside the extension family are not taken; no held check ran, the supplied bytes and stored measurements are untouched, and no Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 406, `WORK.yaml` row `supplied-items`: the Lean check of `catenary_hodge_package` is deferred to the end of the line on 20 December 2026 (`lean_deferred`, `confirm-build` still open), and folder `phantom-hunt-certrep/` of the supplied `dimensions_aristotle` item is read in `DIMENSIONS_CERTIFICATE_STUDY.md`: all 26 files are classified (24 of the MANIFEST 25 entries match sha256 and size, `report/report.pdf` listed but absent); all eight marks H1–H8 hold: the exact engine in `reasoning/cohn_elkies.py` rebuilds the 12 Gate 0 and Gate D self-tests, all five stored rational Cohn–Elkies certificates (d=1,2,3,4,8) verify exactly (Laguerre identity, U0=1, V0>0, exact double roots at T_p and the omegas with G>0 and W>0 beyond, bound square `beta^d / V0^2`, nearest 40-digit decimal), the parity identity `lc(V)=(-1)^m lc(U)` holds with odd degrees 17,13,11,11,11, the E8 shells by direct enumeration are 240,2160,6720,17520,30240,60480 matching 240 sigma_3(n) and the stored log, four perturbations are refused, the folder's opposite-sign dual helper refuses all five, and every exact bound square clears the achieved density square; `tool cohn elkies` with two English routes and `tools cohn-elkies` answer with marks M1–M6 first, and 13 focused tests pass; folder `phantom-hunt-certrep/` moves from `unread` to `taken`; the float LP search, the 40-digit Poisson check, the d=23 smoke certificate and the d=24 no-cert row are not taken; no held check ran, the supplied bytes and stored measurements are untouched, and no Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 405, `WORK.yaml` row `supplied-items`: folder `hodge/` of the supplied `catenary_hodge_package` item is read in `CATENARY_HODGE_STUDY.md`; all eight marks H1–H8 hold: XOR closure and AND closure 115,648/16,777,216 = 1807/262144, the 287,661 distinct octad pairs meet in {0: 11,385, 2: 170,016, 4: 106,260} with AND in code only for the 11,385 disjoint pairs (15/379), the mass-defect minimum is 12 for distinct nonzero codewords and 8 with zero or equal pairs, the balanced pattern has 46,080 non-codewords of 46,656 vectors, the covering radius is 4 with exact mean 3433/1024, plain `NOISE = 0` aligns 2,048 codewords and the top-row flip normalizes 4,096, the ladder and truncation controls show 12–14 is an information-set artifact, the item's ternary generator has minimum weight 3 and is not [12,6,6], and every one of the 4,096 codewords has syndrome energy 0 so the `E = MC²` codeword rows are refused; `substrate/ghost_census.py` holds `hodge_audit`, `tool hodge audit` with two English routes and `tools hodge-audit` answer with marks M1–M6 first, and 12 focused tests pass; folder `hodge/` moves from `named` to `taken`; the item stays at *tested* with the Lean lane decision open; no held check ran, the supplied bytes and stored measurements are untouched, and no Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 404, `WORK.yaml` row `supplied-items`: folder `02/` of the supplied `catenary_hodge_package` item is read in `CATENARY_DIMENSION_STUDY.md`; the six marks R1-R6 hold: the Golay [24,12,8] and GF(4) hexacode [6,3,4] weight enumerators reproduce, the binary Golay fixed point and the GF(4) hexacode fixed point hold coefficient-wise in exact Fractions, the item's binary call on the hexacode fails with W(1) = 8 against 64 and is a wrong field formula, all 4,096 Golay codewords cast a hexacode word (64 / 2,880 / 1,152), and the weight scaling holds on 937 codewords with MOG columns of weight 0 or 2 and fails on 2,529; `substrate/mog.py` holds `macwilliams_transform` and `macwilliams_report`, `tool macwilliams` and `tools macwilliams` answer with the marks first, and 10 focused tests pass. No held check ran; the supplied bytes, stored measurements and locked census are untouched, and no Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 403, `WORK.yaml` row `machine-reading`: the `confidence` substrate fact at rate 3/5 for distances 0..3 is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.47 -- 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values 16777216/14580343795681, 4194304/2426890031449, 1048576/404276596321 and 262144/67369460509, programs 151,693, 168,094, 176,306, 180,363, 151,693 and 168,094 machine steps, largest 180,363 and all six sum to 996,243, a lie at the last step refused at step 1, the gate on and off leaves all six answers unchanged, the six controls (confidence at distances 0..2 rate 1/6 and probability right/wrong/refused rate 1/6) return no chain, and distances 0 and 1 at rate 3/5 in one program walk the census once at 188,784 steps; 5 focused tests pass in 114.37 s; the named rate list is complete, with other rates such as 1/6 and the prime above 10^9 unsaid; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 402 review: no functional gap; the rate-3/5 branch matches the rule and the three exact fractions and the recorded counts agree; the fixes are a docstring line wrap in `typed_ladder` and a study wording fix in `CARRIED_READ_STUDY.md` §7.46, with no program line changes and no unnecessary part found; the re-read test `test_typed_probability_three_fifths.py` 5 passed in 122.58 s; the local commit is amended and pushed).*

*Last altered 20 December 2026 (Phase 402, `WORK.yaml` row `machine-reading`: the `probability` substrate fact at rate 3/5 for right, wrong and refused is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.46 -- 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values 125644570624/59604644775390625, 1353346773918633/2384185791015625 and 25770849782854176/59604644775390625, programs 176,487, 176,502, 176,557, 176,487, 176,502 and 176,557 machine steps, largest 176,557 and all six sum to 1,059,092, a lie at the last step refused at step 1, the gate on and off leaves all six answers unchanged, the four controls (confidence at distances 0..3 rate 3/5) return no chain, and right and wrong at rate 3/5 in one program walk the census once at 176,932 steps; 5 focused tests pass in 121.24 s; up next is the confidence substrate fact at rate 3/5, with the other substrate facts and prime above 10^9 unsaid; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 401 review: no functional gap; the rate-2/5 branch matches the rule and the four exact fractions and the recorded counts agree; the only fix is a docstring line wrap in `typed_ladder`, with no program line changes and no unnecessary part found; the re-read test `test_typed_confidence_two_fifths.py` 5 passed in 112.43 s; the local commit is amended and pushed).*

*Last altered 20 December 2026 (Phase 401, `WORK.yaml` row `machine-reading`: the `confidence` substrate fact at rate 2/5 for distances 0..3 is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.45 -- 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values 282429536481/14580343795681, 31381059609/2426890031449, 3486784401/404276596321 and 387420489/67369460509, programs 151,763, 168,129, 176,296, 180,418, 151,763 and 168,129 machine steps, largest 180,418 and all six sum to 996,498, a lie at the last step refused at step 1, the gate on and off leaves all six answers unchanged, the six controls (confidence at distances 0..2 rate 3/5 and probability right/wrong/refused at rate 3/5) return no chain, and distances 0 and 1 at rate 2/5 in one program walk the census once at 188,889 steps; 5 focused tests pass in 111.65 s; up next is the other substrate facts and prime above 10^9 unsaid; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 400 review: no functional gap; the rate-2/5 branch matches the rule and the three exact fractions and the recorded counts agree; the only fix is a docstring line wrap in `tool_machine.refusal_weights`, with no program line changes and no unnecessary part found; the re-read test `test_typed_probability_two_fifths.py` 5 passed in 138.59 s; the local commit is amended and pushed).*

*Last altered 20 December 2026 (Phase 400, `WORK.yaml` row `machine-reading`: the `probability` substrate fact at rate 2/5 for right, wrong and refused is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.44 -- 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values 208820030991489/59604644775390625, 6724994992308992/11920928955078125 and 25770849782854176/59604644775390625, programs 176,517, 176,587, 176,557, 176,517, 176,587 and 176,557 machine steps, largest 176,587 and all six sum to 1,059,322, a lie at the last step refused at step 1, the gate on and off leaves all six answers unchanged, the six controls (confidence at distances 0..2 rate 2/5 and probability right/wrong/refused at rate 3/5) return no chain, and right and wrong at rate 2/5 in one program walk the census once at 177,047 steps; 5 focused tests pass in 145.65 s; up next is the other substrate facts and prime above 10^9 unsaid; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 399 review: no functional gap; the rate-3/10 branch matches the rule and the four exact fractions and the recorded counts agree; no program line changes, no unnecessary part found, and the rate lists already name 3/10; the re-read test `test_typed_confidence_three_tenths.py` 5 passed in 130.42 s; the local commit is amended and pushed).*

*Last altered 20 December 2026 (Phase 399, `WORK.yaml` row `machine-reading`: the `confidence` substrate fact at rate 3/10 for distances 0..3 is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.43 -- 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values 191581231380566414401/376211507987119476736, 3909821048582988049/13552099807546691584, 79792266297612001/572534331602538496 and 1628413597910449/26310435104641024, programs 151,823, 168,214, 176,381, 180,448, 151,823 and 168,214 machine steps, largest 180,448 and all six sum to 996,903, a lie at the last step refused at step 1, the gate on and off leaves all six answers unchanged, the six controls (probability right/wrong/refused and confidence at distances 0..2 at rate 2/5) return no chain, and distances 0 and 1 at rate 3/10 in one program walk the census once at 189,034 steps; 5 focused tests pass in 129.82 s; up next is the other substrate facts and prime above 10^9 unsaid; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 398 review: no functional gap; the rate-3/10 branch matches the rule and the three exact fractions and the recorded counts agree; no program line changes, no unnecessary part found, and the rate lists already name 3/10; the re-read test `test_typed_probability_three_tenths.py` 5 passed in 143.14 s; the local commit is amended and pushed).*

*Last altered 20 December 2026 (Phase 398, `WORK.yaml` row `machine-reading`: the `probability` substrate fact at rate 3/10 for right, wrong and refused is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.42 -- 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values 42397540904969839119349/1000000000000000000000000, 105533051833522873516239/200000000000000000000000 and 104965136701029246411/244140625000000000000, programs 176,597, 176,602, 176,572, 176,597, 176,602 and 176,572 machine steps, largest 176,602 and all six sum to 1,059,542, a lie at the last step refused at step 1, the gate on and off leaves all six answers unchanged, the six controls (confidence at distances 0..2 rate 3/10 and probability right/wrong/refused at rate 2/5) return no chain, and right and wrong at rate 3/10 in one program walk the census once at 177,142 steps; 5 focused tests pass in 131.00 s; up next is the other substrate facts and prime above 10^9 unsaid; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 397 review: no functional gap; the rate-1/3 branch matches the rule and the four exact fractions and the recorded counts agree; no program line changes, no unnecessary part found, and the rate lists already name 1/3; the re-read test `test_typed_confidence_third.py` 5 passed in 109.90 s; the local commit is amended and pushed).*

*Last altered 20 December 2026 (Phase 397, `WORK.yaml` row `machine-reading`: the `confidence` substrate fact at rate 1/3 for distances 0..3 is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.41 -- 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values 16777216/77264641, 4194304/35805505, 1048576/17379025 and 262144/8615125, programs 151,634, 167,995, 176,177, 180,279, 151,634 and 167,995 machine steps, largest 180,279 and all six sum to 995,714, a lie at the last step refused at step 1, the gate on and off leaves all six answers unchanged, the six controls (probability right/wrong/refused and confidence at distances 0..2 at rate 3/10) return no chain, and distances 0 and 1 at rate 1/3 in one program walk the census once at 188,626 steps; 5 focused tests pass in 110.41 s; up next is the other substrate facts and prime above 10^9 unsaid; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 396 review: no functional gap; the rate-1/3 branch matches the rule and the three exact fractions and the recorded counts agree; no program line changes and the rate lists already name 1/3; the re-read test `test_typed_probability_third.py` 5 passed in 125.85 s; the local commit is amended and pushed).*

*Last altered 20 December 2026 (Phase 396, `WORK.yaml` row `machine-reading`: the `probability` substrate fact at rate 1/3 for right, wrong and refused is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.40 -- 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values 5620367360/282429536481, 5735485523/10460353203 and 121951060000/282429536481, programs 176,358, 176,428, 176,393, 176,358, 176,428 and 176,393 machine steps, largest 176,428 and all six sum to 1,058,358, a lie at the last step refused at step 1, the gate on and off leaves all six answers unchanged, the six controls (confidence at distances 0..3 rate 1/3, probability right and wrong at rate 3/10) return no chain, and right and wrong at rate 1/3 in one program walk the census once at 176,729 steps; 5 focused tests pass in 118.96 s; up next is the other substrate facts and prime above 10^9 unsaid; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 395 review: no functional gap; the rate-1/5 branch matches the rule and the four exact fractions and the recorded counts agree; one documentation gap in the `typed_ladder` docstring rate lists is fixed and no program line changes; the re-read test `test_typed_confidence_fifth.py` 5 passed in 124.85 s; the local commit is amended and pushed).*

*Last altered 20 December 2026 (Phase 395, `WORK.yaml` row `machine-reading`: the `confidence` substrate fact at rate 1/5 for distances 0..3 is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.39 -- 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values 281474976710656/284778124738561, 17592186044416/18837634928641, 1099511627776/1542057381121 and 68719476736/216108018001, programs 151,644, 168,035, 176,247, 180,339, 151,644 and 168,035 machine steps, largest 180,339 and all six sum to 995,944, a lie at the last step refused at step 1, the gate on and off leaves all six answers unchanged, the six controls (probability right/wrong/refused and confidence at distances 0..2 at rate 1/3) return no chain, and distances 0 and 1 at rate 1/5 in one program walk the census once at 188,676 steps; 5 focused tests pass in 160.78 s; up next is the other substrate facts and prime above 10^9 unsaid; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 394 review: no functional gap; the rate-1/5 branch matches the rule and the recorded counts agree; one extra space in the `carried_read` docstring is removed and no program line changes; the re-read test `test_typed_probability_fifth.py` 5 passed in 181.78 s; the local commit is amended and pushed).*

*Last altered 20 December 2026 (Phase 394, `WORK.yaml` row `machine-reading`: the `probability` substrate fact at rate 1/5 for right, wrong and refused is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.38 -- 6 declared questions admitted with one certificate step computed at step 1 and no carried step, values 15727414323707904/59604644775390625, 4233854073797613/11920928955078125 and 22707960082694656/59604644775390625, programs 176,433, 176,443, 176,443, 176,433, 176,443 and 176,443 machine steps, largest 176,443 and all six sum to 1,058,638, a lie at the last step refused at step 1, the gate on and off leaves all six answers unchanged, the six controls (confidence at distances 0..3 rate 1/5, probability wrong and refused at rate 1/3) return no chain, and right and wrong at rate 1/5 in one program walk the census once at 176,819 steps; 5 focused tests pass in 176.94 s; up next is the other substrate facts and prime above 10^9 unsaid; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 393 review, `WORK.yaml` row `machine-reading`: the local Phase 393 commit is reviewed before its push; no functional gap is found and one simplification is made -- the search certificate no longer writes licensed values to W variables, so the six programs fall to 9, 6, 6, 6, 6 and 6 machine steps, largest 9 and all six sum to 39, with the verdicts, the last-step lie at step 1 and the three wrong records at exit 2 unchanged; the re-read focused test passes (5 passed in 10.20 s); the commit is amended and pushed; up next is the other substrate facts and prime above 10^9 unsaid; no held check, stored retake or Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 393, `WORK.yaml` row `machine-reading`: the plan search's licence rule is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.37 -- 6 declared questions (2 answered, 1 ambiguous, 3 refused) admitted with one certificate step computed at step 1 and no carried step, values 12011/1000 (= 12.011), describe=speed_of_light and the verdicts ambiguous and refused, programs 11, 6, 6, 6, 7 and 7 machine steps, largest 11 and all six sum to 43, a lie at the last step refused at step 1, the gate on and off leaves all six answers unchanged, why is the sky blue? and what does velocity mean? return no search chain, factorise 2199023255552 and probability right at rate 1/5 return no plan chain, and an ambiguous with one licensed value, an answered with two different licensed values and a refused with a licensed value each halt at exit 2; 5 focused tests pass in 10.46 s; up next is the other substrate facts and prime above 10^9 stay unsaid; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 392 review, `WORK.yaml` row `machine-reading`: the local Phase 392 commit is reviewed before its push; one redundant program line is removed (the Pratt chain check's `SET /A XQ={q}` line), so the programs with a Pratt factor fall to 2,790, 2,804, 3,749 and 4,612 machine steps while the other two stay 15,709 and 137, largest 15,709 and all six sum to 29,801; the rule matches `primality_certificate._check_entry`; the re-read focused test passes (5 passed in 6.30 s); the commit is amended and pushed; up next is the plan search, leaving the other substrate facts and prime above 10^9 unsaid; no held check, stored retake or Lean verification is claimed).*

*Last altered 20 December 2026 (Phase 392, `WORK.yaml` row `machine-reading`: the `factorise` bound is raised to 10^12 with Pratt certificates above 10^9 in `CARRIED_READ_STUDY.md` §7.36 -- 6 questions admitted with the literal read and certificate step computed and no carried step, values 1000000007^1, 2^1,1000000007^1, 10000000019^1, 999999999989^1, 641^1,6700417^1 and 2^12,5^12, programs 2,807, 2,821, 3,775, 4,642, 15,709 and 137 machine steps, largest 15,709 and all six sum to 29,891, a lie at the last step refused at step 2, the gate on and off leaves all six answers unchanged, factorise 2199023255552, probability right at rate 1/5 and confidence at distance 1 rate 1/5 (the controls) still return no chain, and a composite factor and a wrong Pratt certificate base halt at exit 2; 5 focused tests pass in 6.26 s; up next is the plan search, leaving the other substrate facts and prime above 10^9 unsaid; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 391 review, `WORK.yaml` row `machine-reading`: the local Phase 391 commit is reviewed before its push; no functional gap is found and no program line changes -- the closure XOR rule (the code is the row span of the twelve generator rows of G = [I_12 | B], so the XOR of two codewords is the XOR of the symmetric difference of two row subsets, and rows 0 and 1 differ in six parity positions so their XOR has weight 2 + 6 = 8) and the six declared questions agree with the study, and the docs counts agree; the 5 tests pass in 124.12 s; the commit is amended and pushed; up next is factorise above 10^9 and the plan search, leaving the other substrate facts unsaid; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 391, `WORK.yaml` row `machine-reading`: the `closure` substrate fact for XOR is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.35 -- 6 questions admitted with one certificate step computed and no carried step, value always, each program 131,071 machine steps, largest 131,071 and all six sum to 786,426, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, probability right, wrong and refused at rate 1/5 and confidence at distances 1, 2 and 3 rate 1/5 (the controls) still return no chain, and closure with xor and and in one program walk the census once at 131,086 steps; 5 focused tests pass in 126.13 s; up next is factorise above 10^9 and the plan search, leaving the other substrate facts unsaid; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 390 review, `WORK.yaml` row `machine-reading`: the local Phase 390 commit is reviewed before its push; no functional gap is found and no program line changes -- the outcome arithmetic (4096 codewords, minimum weight 8, YF4W4 = 6, coset sum 4096, 2^24 / 4096, 2325 + C(24,4)/6 = 4096, weight-20 all-ones and 24 - 20 = 4) and the six declared questions agree with the study, and the docs counts agree; the 5 tests pass in 185.87 s; the commit is amended and pushed; up next is the closure xor substrate fact, leaving the other substrate facts unsaid; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 390, `WORK.yaml` row `machine-reading`: the `outcome` substrate fact for the even weights 4 and 20 is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.34 -- 6 questions admitted with one certificate step computed and no carried step, value refused, weight-4 programs 176,201 machine steps each and weight-20 programs 180,300 each, largest 180,300 and all six sum to 1,069,503, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, closure xor, probability right, wrong and refused at rate 1/5 and confidence at distances 1 and 2 rate 1/5 (the controls) still return no chain, and outcome for weights 4 and 20 in one program walk the census once at 180,444 steps; 5 focused tests pass in 185.31 s; up next is the closure xor substrate fact, leaving the other substrate facts unsaid; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 389 review, `WORK.yaml` row `machine-reading`: the local Phase 389 commit is reviewed before its push; one redundancy is removed -- the near count YND4 and the weight-4 coset count YF4W4 count the same six codewords, so the generated program no longer asks for or checks YND4 and reads only the shared weight-4 coset counters (YF4W4 = 6, coset sum 4096, 4096 cosets, 2325 + C(24,4)/6 = 4096); the re-read step counts are 176,201 per question and 176,208 for the two-step program, the six controls are unchanged and the 5 tests pass in 176.40 s; the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 389, `WORK.yaml` row `machine-reading`: the `covering-radius` substrate fact is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.33 -- 6 questions admitted with one certificate step computed and no carried step, value 4, each program 176,201 machine steps, largest 176,201 and all six sum to 1,057,206, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, closure xor, probability right at rate 1/5, probability wrong at rate 1/5, confidence at distance 1 rate 1/5, an outcome of 4 errors and an outcome of 20 errors (the controls) still return no chain, and covering-radius with min-distance in one program walk the census once at 176,208 steps; 5 focused tests pass in 176.40 s; up next is the outcome substrate fact for the even weights 4 and 20, leaving the other substrate facts unsaid; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 388 review, `WORK.yaml` row `machine-reading`: the local Phase 388 commit is reviewed before its push; no functional gap is found and no program line changes -- the rate-1/10000 rule and the batch program agree (posterior 9999^(24-d) over the coset weight sum of 9999^(24-w), run from weights 24 down to 0 with one running power of 9999), the census checks count 4096, minimum weight 8, the distance bound (YNMIN-1)/2 and the coset counter sum 4096, and the gcd loop reduces the fraction exactly; the stored run counts are unchanged and the 5 tests pass; the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 388, `WORK.yaml` row `machine-reading`: the `confidence` substrate fact at rate 1/10000 for distances 0..3 is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.32 -- 6 questions admitted with one certificate step computed and no carried step, values the four exact fractions (distance 0 `997602757977062175094561396953402692100641263906405211252569543639094591749706257976027599760001/997602757977062175094561396960980557204392247527845282883993857255333599976001523740261908484096`, distance 1 `9978023084607312367345959487972026446575463265962611975294634610366673148460023099780001/9978023084607312367348485443057139314239015050019587082603494816121614561303756349444096`, distance 2 `99800189886048434499875224925953205847392052596224838758449648448860018999800001/99800189886049203268833944619023634573065166340357455396057993637907660390404096`, distance 3 `998201529184305914338560818037531384375481778563143230599184015299820001/998201738848574573272692765834741943120887332987759170117647974031364096`), distance-0 programs 151,999 steps each, distance-1 programs 168,485 each, distance-2 program 176,647 and distance-3 program 180,799, largest 180,799 and all six sum to 998,414, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, covering radius, closure xor, probability right at rate 1/5, an outcome of 4 errors, an outcome of 20 errors and confidence at distance 1 rate 1/5 (the controls) still return no chain, and two facts at distances 0 and 1 in one program walk the census once at 189,481 steps; 5 focused tests pass in 165.48 s; up next is the covering radius substrate fact, leaving the other substrate facts unsaid; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 387 review, `WORK.yaml` row `machine-reading`: the local Phase 387 commit is reviewed before its push; no functional gap is found and no program line changes -- the rate-1/10000 rule and the batch program agree (right is the binomial sum over weights 0..3 with weights 9999^(24-w), refused is 1771 times the weight-4 coset sum, wrong is 10000^24 minus both), the census checks count 4096, minimum weight 8, the weight-4 tie of 6, the coset sum 4096 and 1771 = C(24,4)/6, and the gcd loop reduces the fraction exactly; the wrong control in the pre-registration is recorded and fixed; the stored run counts are unchanged and the 5 tests pass; the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 387, `WORK.yaml` row `machine-reading`: the `probability` substrate fact at rate 1/10000 for right, wrong and refused is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.31 -- 6 questions admitted with one certificate step computed and no carried step, values the three exact fractions (right `999999999998939098814731950658353752444526669169559283737994007590878188223436367323292369598229/1000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000`, wrong `84850879747637475549386332330681727433802935399602663250855573017734573541013551/200000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000`, refused `258905500700515418522583160110272808057506652179930272413466186205699219687481771/244140625000000000000000000000000000000000000000000000000000000000000000000000000000000000000`), right programs 177,123 steps each, wrong programs 177,103 each and refused programs 177,038 each, largest 177,123 and all six sum to 1,062,528, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, covering radius, closure xor, confidence at distance 0 and rate 1/10000, confidence at distance 1 and rate 1/10000, an outcome of 4 errors and an outcome of 20 errors (the controls) still return no chain, and two facts right and wrong in one program walk the census once at 178,169 steps; 5 focused tests pass in 176.47 s; up next is the `confidence` substrate fact at rate 1/10000 for distances 0..3, leaving the other substrate facts unsaid; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 386 review, `WORK.yaml` row `machine-reading`: the local Phase 386 commit is reviewed before its push; no functional gap is found and no program line changes -- the rate-1/1000 rule and the batch program agree (posterior 999^(24-d) over the coset weight sum of 999^(24-w), run from weights 24 down to 0 with one running power of 999), the census checks count 4096, minimum weight 8, the distance bound (YNMIN-1)/2 and the coset counter sum 4096, and the gcd loop reduces the fraction exactly; the stored run counts are unchanged and the 5 tests pass; the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 386, `WORK.yaml` row `machine-reading`: the `confidence` substrate fact at rate 1/1000 for distances 0..3 is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.30 -- 6 questions admitted with one certificate step computed and no carried step, values the four exact fractions (distance 0 `976273986583630250630165454762557661815949231125030553506623976275976001/976273986583630250630912401418898277830798584613280706207219994574852096`, distance 1 `978229467288740442775273225941214148899599530586673313460230978001/978229467288740691757990968433084776793448931650944737517522948096`, distance 2 `980188864829534682605802224588165892518744500843860189980001/980188864905312226730445439531596630349417766822084567044096`, distance 3 `982152187051450532219709423726194555435059184152982001/982172853725392520038775013850147798380613791707140096`), distance-0 programs 151,999 steps each, distance-1 programs 168,480 each, distance-2 program 176,632 and distance-3 program 180,659, largest 180,659 and all six sum to 998,249, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, covering radius, closure xor, probability right at 1/10000, an outcome of 4 errors, an outcome of 20 errors and confidence at distance 1 rate 1/10000 (the controls) still return no chain, and two facts at distances 0 and 1 in one program walk the census once at 189,476 steps; 5 focused tests pass in 167.41 s; up next is the `probability` substrate fact at rate 1/10000 for right, wrong and refused, leaving the other substrate facts unsaid; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 385 review, `WORK.yaml` row `machine-reading`: the local Phase 385 commit is reviewed before its push; no functional gap is found and no program line changes -- the rate-1/1000 rule and the batch program agree (right is the weighted binomial sum over weights 0..3, refused is 1771 times the weight-4 coset sum with weights 999^(24-w), wrong is 1000^24 minus both), the census checks count 4096, minimum weight 8, the weight-4 tie of 6, the coset sum 4096 and 1771 = C(24,4)/6, and the gcd loop reduces the fraction exactly; the stored run counts are unchanged and the 5 tests pass; the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 385, `WORK.yaml` row `machine-reading`: the `probability` substrate fact at rate 1/1000 for right, wrong and refused is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.29 -- 6 questions admitted with one certificate step computed and no carried step, values the three exact fractions (right `999999989542676936411570777587642851236381010421749392969712992956958229/1000000000000000000000000000000000000000000000000000000000000000000000000`, wrong `8344972844973531519167827949338203501223982808735322995995951/200000000000000000000000000000000000000000000000000000000000000000000000`, refused `2542870654141494522660282717045148430681672532467434177749771/244140625000000000000000000000000000000000000000000000000000000000000`), right programs 176,913 steps each, wrong programs 176,943 each and refused programs 176,858 each, largest 176,943 and all six sum to 1,061,428, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, covering radius, closure xor and the probability questions right, wrong and refused at rate 1/10000 (the control) still return no chain, and two facts right and refused in one program walk the census once at 177,714 steps; 5 focused tests pass in 189.79 s; up next is the `confidence` substrate fact at rate 1/1000 for distances 0..3, leaving the other substrate facts unsaid; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 384 review, `WORK.yaml` row `machine-reading`: the local Phase 384 commit is reviewed before its push; no functional gap is found and no program line changes -- the rate-1/100 rule and the batch program agree (99^(24-d) over the weighted coset sum, reduced by the gcd), the census count 4096, minimum weight 8, distance bound and coset sum 4096 are checked, extra spaces in one `typed_ladder.py` docstring line are tidied, the stored run counts are unchanged and the 5 tests pass; the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 384, `WORK.yaml` row `machine-reading`: the `confidence` substrate fact at rate 1/100 for distances 0..3 is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.28 -- 6 questions admitted with one certificate step computed and no carried step, values the four exact fractions (distance 0 `785678140807218961624989385416233772020578757601/785678140807283587272098813913827209872133328896`, distance 1 `80163058953904597655850360719950389962307801/80163058975450876260143529284169597251178496`, distance 2 `8179069375972308708891986605443361898001/8179075935255970042027539351822249988096`, distance 3 `834513761450087614416078625185528201/836303282829748788017582304825757696`), distance-0 programs 151,849 steps each, distance-1 programs 168,255 each, distance-2 program 176,437 and distance-3 program 180,519, largest 180,519 and all six sum to 997,164, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, covering radius, closure xor, probability right at 1/1000, an outcome of 4 errors, an outcome of 20 errors and confidence at distance 1 rate 1/1000 (the controls) still return no chain, and two facts at distances 0 and 1 in one program walk the census once at 189,101 steps; 5 focused tests pass in 160.68 s; up next is the `probability` substrate fact at rate 1/1000 for right, wrong and refused, leaving the other substrate facts unsaid; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 383 review, `WORK.yaml` row `machine-reading`: the local Phase 383 commit is reviewed before its push; no functional gap is found and no program line changes -- the rate-1/100 rule and the batch program agree (right is the weighted binomial sum over weights 0..3, refused is 1771 times the weight-4 coset sum with weights 99^(24-w), wrong is 100^24 minus both), the census checks count 4096, minimum weight 8, the weight-4 tie of 6, the coset sum 4096 and 1771 = C(24,4)/6, and the gcd loop reduces the fraction exactly; the stored run counts are unchanged and the 5 tests pass; the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 383, `WORK.yaml` row `machine-reading`: the `probability` substrate fact at rate 1/100 for right, wrong and refused is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.27 -- 6 questions admitted with one certificate step computed and no carried step, values the three exact fractions (right `999909462358253781938157482753594525284292894229/1000000000000000000000000000000000000000000000000`, wrong `706441825808944408348218979358233516326191/200000000000000000000000000000000000000000000000`, refused `21241560697552084912298865114424694366571/244140625000000000000000000000000000000000000`), right programs 176,688 steps each, wrong programs 176,728 each and refused programs 176,668 each, largest 176,728 and all six sum to 1,060,168, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, covering radius, closure xor and the probability questions right, wrong and refused at rate 1/1000 (the control) still return no chain, and two facts right and refused in one program walk the census once at 177,299 steps; 5 focused tests pass in 172.47 s; up next is the `confidence` substrate fact at rate 1/100 for distances 0..3, leaving the other substrate facts unsaid; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 382 review, `WORK.yaml` row `machine-reading`: the local Phase 382 commit is reviewed before its push; no functional gap is found and no program line changes -- the rate-1/10 rule and the batch program agree (9^(24-d) over the weighted coset sum, reduced by the gcd), the census count 4096, minimum weight 8, distance bound and coset sum 4096 are checked, one over-indented line in `carried_read.py` and extra spaces in one `typed_ladder.py` docstring line are tidied, the stored run counts are unchanged and the 5 tests pass; the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 382, `WORK.yaml` row `machine-reading`: the `confidence` substrate fact at rate 1/10 for distances 0..3 is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.26 -- 6 questions admitted with one certificate step computed and no carried step, values the four exact fractions (distance 0 `79766443076872509863361/79767850246767006846976`, distance 1 `984770902183611232881/985251660230510350336`, distance 2 `12157665459056928801/12308672550032183296`, distance 3 `150094635296999121/193036414974201856`), distance-0 programs 151,749 steps each, distance-1 programs 168,095 each, distance-2 program 176,277 and distance-3 program 180,404, largest 180,404 and all six sum to 996,369, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, covering radius, closure xor, probability right at 1/100, an outcome of 4 errors, an outcome of 20 errors and confidence at distance 1 rate 1/100 (the controls) still return no chain, and two facts at distances 0 and 1 in one program walk the census once at 188,841 steps; 5 focused tests pass in 161.39 s; up next is the `probability` substrate fact at rate 1/100 for right, wrong and refused, leaving the other substrate facts unsaid; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 381 review, `WORK.yaml` row `machine-reading`: the local Phase 381 commit is reviewed before its push; no functional gap is found, no program line changes, the rate-1/10 rule and the batch program agree -- right is sum_{k<=3} C(24,k) 9^(24-k), refused is 1771 times the weight-4 coset sum with weights 9^(24-w), wrong is 10^24 minus both, the census checks count 4096, minimum weight 8, the weight-4 tie of 6, the coset sum 4096 and 1771 = C(24,4)/6, and the gcd loop reduces the fraction exactly; the stored run counts are unchanged and the 5 tests pass; the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 381, `WORK.yaml` row `machine-reading`: the `probability` substrate fact at rate 1/10 for right, wrong and refused is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.25 -- 6 questions admitted with one certificate step computed and no carried step, values the three exact fractions (right `785737760953390251479829/1000000000000000000000000`, wrong `2673663583218456901027/40000000000000000000000`, refused `35991369498571368651/244140625000000000000`), right programs 176,458 steps each, wrong programs 176,488 each and refused programs 176,533 each, largest 176,533 and all six sum to 1,058,958, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, covering radius, closure xor and the probability questions right, wrong and refused at rate 1/100 (the control) still return no chain, and two facts right and refused in one program walk the census once at 176,934 steps; 5 focused tests pass in 157.82 s; up next is the `confidence` substrate fact at rate 1/10 for distances 0..3, leaving the other substrate facts unsaid; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 380 review, `WORK.yaml` row `machine-reading`: the local Phase 380 commit is reviewed before its push; no functional gap is found, no program line changes, the rate-1/2 rule and the batch program agree -- right is the 2325 words of weight at most 3, refused is the 1771 weight-4 cosets of 4096 words each, wrong is 2^24 minus both, the census checks count 4096, minimum weight 8, the weight-4 tie of 6, the coset sum 4096 and 1771 = C(24,4)/6, and the gcd loop reduces the fraction exactly; the stored run counts are unchanged and the 5 tests pass; the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 380, `WORK.yaml` row `machine-reading`: the `probability` substrate fact at rate 1/2 for right, wrong and refused is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.24 -- 6 questions admitted with one certificate step computed and no carried step, values the three exact fractions (right `2325/16777216`, wrong `9520875/16777216`, refused `1771/4096`), right programs 176,228 steps each, wrong programs 176,303 each and refused programs 176,233 each, largest 176,303 and all six sum to 1,057,528, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, covering radius, closure xor and the probability questions right, wrong and refused at rate 1/10 (the old control) still return no chain, and two facts right and refused in one program walk the census once at 176,404 steps; 5 focused tests pass in 180.66 s; up next is the `probability` substrate fact at rate 1/10 for the outcomes right, wrong and refused, leaving the other substrate facts unsaid; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 379 review, `WORK.yaml` row `machine-reading`: the local Phase 379 commit is reviewed before its push; no functional gap is found, no program line changes, the census weight-4 coset counters and the gcd reduction have no dead or repeated line, one wording in `CARRIED_READ_STUDY.md` §7.23 about the plan's two arguments and the three detail arguments is made exact, the stored run counts are unchanged and the 5 tests pass; the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 379, `WORK.yaml` row `machine-reading`: the `probability` substrate fact at rate 1/4 for right, wrong and refused is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.23 -- 6 questions admitted with one certificate step computed and no carried step, values the three exact fractions (right `32374793163285/281474976710656`, wrong `131217889787371/281474976710656`, refused `28779856875/68719476736`), right programs 176,418 steps each, wrong programs 176,433 each and refused programs 176,388 each, largest 176,433 and all six sum to 1,058,478, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, covering radius, closure xor and the probability questions right, wrong and refused at rates 1/10 and 1/2 (the old controls) still return no chain, and two facts right and refused in one program walk the census once at 176,749 steps; 5 focused tests pass in 178.27 s; up next is the `probability` substrate fact at rate 1/2 for the outcomes right, wrong and refused, leaving the old control at rate 1/10 unsaid; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 378 review, `WORK.yaml` row `machine-reading`: the local Phase 378 commit is reviewed before its push; no functional gap is found, the coset weight counters and the gcd reduction have no dead or repeated line, the stored run counts are unchanged and the 5 tests pass; one overlong docstring line in `typed_ladder.py` is wrapped; the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 378, `WORK.yaml` row `machine-reading`: the `confidence` substrate fact at rate 1/4 for distances 0..3 is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.22 -- 6 questions admitted with one certificate step computed and no carried step, values the four exact fractions, distance-0 programs 151,684 steps each, distance-1 programs 168,020 each, distance-2 program 176,212 and distance-3 program 180,289, largest 180,289 and all six sum to 995,909, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, covering radius, closure xor, probability at 1/10, an outcome of 4 errors, an outcome of 20 errors and confidence at 1/10 (the old control) still return no chain, and two facts at distances 0 and 1 in one program walk the census once at 188,701 steps; 5 focused tests pass in 171.29 s; up next is the `probability` substrate fact at rate 1/4 for the outcomes right, wrong and refused, leaving the old controls at rates 1/10 and 1/2 unsaid; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 377 review, `WORK.yaml` row `machine-reading`: the local Phase 377 commit is reviewed before its push; no functional gap is found, the shared coset distance and the e2/e4 counters have no dead or repeated line, the stored run counts are unchanged and the 5 tests pass; the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 377, `WORK.yaml` row `machine-reading`: the `outcome` substrate fact for the even weights 6..18 is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.21 -- 10 questions admitted with one certificate step computed and no carried step, value mixed, each program 159,681 steps, largest 159,681 and all ten sum to 1,596,810, a last-step lie refused at step 1, the gate on and off leaves all ten answers unchanged, covering radius, closure xor, probability at 1/10, an outcome of 4 errors, an outcome of 20 errors and confidence at 1/10 still return no chain, and two facts at weights 6 and 18 in one program walk the census once at 167,883 steps; 5 focused tests pass in 271.88 s; up next is `confidence` at rate 1/4 for distances 0..3; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 376 review, `WORK.yaml` row `machine-reading`: the local Phase 376 commit is reviewed before its push; the descent rule uses the exact flip-weight formula over the 12 parity columns and skips the 12 unit columns (they give weight 5 or 7), so each program falls from 387 to 64 steps, largest 64, both sum to 128 and C2 126 with all marks still met; the 5 tests pass and the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 376, `WORK.yaml` row `machine-reading`: the `descent` substrate fact is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.20 -- 2 questions admitted with one certificate step computed and no carried step, value False, each program 387 steps, largest 387 and both sum to 774, a last-step lie refused at step 1, the gate on and off leaves both answers unchanged, covering radius, closure xor, probability at 1/10, an outcome of 20 errors and confidence at 1/10 still return no chain, and two facts in one program compute and admit both steps at 772 steps; 5 focused tests pass in 9.10 s; up next is `outcome` for the even weights 6..18, leaving the old controls 4 and 20 unsaid; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 375 review, `WORK.yaml` row `machine-reading`: the local Phase 375 commit is reviewed before its push; the redundant positive-remainder check is removed because the weight-4 equality already fails when the remainder is not positive, so each program falls from 131,105 to 131,104 steps, largest 131,104, all six sum to 786,624 and C2 131,205 with all marks still met; the 5 tests pass and the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 375, `WORK.yaml` row `machine-reading`: the `unique-fraction` substrate fact is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.19 -- 6 questions admitted with one certificate step computed and no carried step, value 2325/4096, each program 131,105 steps, largest 131,105 and all six sum to 786,630, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, covering radius, closure xor, probability at 1/10, an outcome of 20 errors and confidence at 1/10 still return no chain, and two facts in one program walk the census once at 131,207 steps; 5 focused tests pass in 128.90 s; up next is the `descent` substrate fact; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 374 review, `WORK.yaml` row `machine-reading`: the local Phase 374 commit is reviewed before its push; one redundant lower-bound program line is removed, so each program falls from 131,014 to 131,013 steps, largest 131,013, all six sum to 786,078 and C2 131,023 with all marks still met; the 5 tests pass and the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 374, `WORK.yaml` row `machine-reading`: the `confidence` substrate fact at rate 1/2 for distances 0..3 is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.18 -- 6 questions admitted with one certificate step computed and no carried step, value 1/4096, each program 131,014 steps, largest 131,014 and all six sum to 786,084, a last-step lie refused at step 1, the gate on and off leaves all six answers unchanged, covering radius, closure xor, probability at 1/10, an outcome of 20 errors and confidence at 1/10 still return no chain, and two facts in one program walk the census once at 131,025 steps; 5 focused tests pass in 130.81 s; up next is `unique-fraction`; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 373 review, `WORK.yaml` row `machine-reading`: the local Phase 373 commit is reviewed before its push; no functional gap was found and no generated program line changes; the `carried_read` module summary now names Phases 369 to 373; the counts stay each program 143,459 steps, largest 143,459, all eight sum 1,147,672 and C2 143,627 with all marks still met; the 5 tests pass and the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 373, `WORK.yaml` row `machine-reading`: the `outcome` substrate fact for the odd weights 5..19 is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.17 -- 8 questions admitted with one certificate step computed and no carried step, value wrong, each program 143,459 steps, largest 143,459 and all eight sum to 1,147,672, a last-step lie refused at step 1, the gate on and off leaves all eight answers unchanged, covering radius, closure xor, probability at 1/10 and an outcome of 20 errors still return no chain, and two facts in one program walk the census once at 143,627 steps; 5 focused tests pass in 183.09 s; up next is `confidence` at rate 1/2 for distances 0..3; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 372 review, `WORK.yaml` row `machine-reading`: the local Phase 372 commit is reviewed before its push; no functional gap was found and no generated program line changes; the `carried_read` module summary now names Phases 369 to 372; the counts stay 131,018 for AND, 131,024 for OR, largest 131,024, sum 524,084 and C2 135,135 with all marks still met; the 5 tests pass and the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 372, `WORK.yaml` row `machine-reading`: the `closure` substrate fact for AND and OR is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.16 -- 4 questions admitted with one certificate step computed and no carried step, value not always, AND programs 131,018 steps each, OR programs 131,024 steps each, largest 131,024 and all four sum to 524,084, a last-step lie refused at step 1, the gate on and off leaves all four answers unchanged, covering radius, closure xor, probability at 1/10 and an outcome of 20 errors still return no chain, and two facts in one program walk the census once at 135,135 steps; 5 focused tests pass in 93.61 s; closure xor stays unsaid; up next is `outcome` for the odd weights 5..19; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 371 review, `WORK.yaml` row `machine-reading`: the local Phase 371 commit is reviewed before its push; no functional gap was found; the redundant complement-weight and radius program lines are removed, so each program falls from 135,110 to 135,107 steps, largest 135,107, sum 675,535 and C2 135,114, and the `typed_ladder` docstring now names `outcome` and `probability`; all marks stay met; the 5 tests pass and the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 371, `WORK.yaml` row `machine-reading`: the `outcome` substrate fact at weights 21..24 is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.15 -- 5 questions admitted with one certificate step computed and no carried step, value wrong, each program 135,110 steps, largest 135,110 and all five sum to 675,550, a last-step lie refused at step 1, the gate on and off leaves all five answers unchanged, covering radius, closure xor, probability at 1/10 and an outcome of 20 errors still return no chain, and two facts in one program walk the census once at 135,117 steps; 5 focused tests pass in 111.90 s; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 370 review, `WORK.yaml` row `machine-reading`: the local Phase 370 commit is reviewed before its push; no functional gap was found; two rate checks are merged into one check that accepts only 0 and 1, no generated program line changes, and the re-read counts stay at 6 for rate 0, 131,010 for rate 1, largest 131,010, sum 393,042 and C2 131,017 with all marks still met; the 5 tests pass and the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 370, `WORK.yaml` row `machine-reading`: the `probability` substrate fact at bit-flip rates 0 and 1 is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.14 -- 5 questions admitted with one certificate step computed and no carried step, values 1, 0, 0, 1 and 0, rate-0 programs 6 steps each, rate-1 programs 131,010 steps each, largest 131,010 and all five sum to 393,042, a last-step lie refused at step 1, the gate on and off leaves all five answers unchanged, covering radius, closure xor, probability at 1/10 and probability at 1/2 still return no chain, and two facts in one program walk the census once at 131,017 steps; 5 focused tests pass in 68.37 s; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 369 review, `WORK.yaml` row `machine-reading`: the local Phase 369 commit is reviewed before its push; no functional gap was found; one redundant lower-bound program line is removed, so each program falls from 131,014 to 131,013 steps, largest 131,013 and sum 655,065, C2 131,020, with all marks still met; the 5 tests pass and the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 369, `WORK.yaml` row `machine-reading`: the `outcome` substrate fact for 0..3 errors is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.13 -- 5 questions admitted with one certificate step computed and no carried step, value right, each program 131,014 steps, largest 131,014 and all five sum to 655,070, a last-step lie refused at step 1, the gate on and off leaves all five answers unchanged, covering radius, closure xor, probability and an outcome of 4 errors still return no chain, and two facts in one program walk the census once at 131,021 steps; 5 focused tests pass in 109.56 s; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 368 review, `WORK.yaml` row `machine-reading`: the local Phase 368 commit is reviewed before its push; no functional gap was found; five redundant rate-bound program lines are removed, so the rate-0 program falls from 11 to 6 steps and the other programs by 5; the re-read counts are 143,297 for each rate strictly between 0 and 1, 131,010 for rate 1, largest 143,297 and sum 560,907, C2 143,304, with all marks still met; the 5 tests pass and the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 368, `WORK.yaml` row `machine-reading`: the `always-right` substrate fact is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.12 -- 5 questions admitted with one certificate step computed and no carried step, values False for 1/10, 3/100, 1 percent and 1 and True for 0, largest program 143,302 steps and all five sum to 560,932, a last-step lie refused at step 1, the gate on and off leaves all five answers unchanged, covering radius, closure xor and probability still return no chain, and two facts in one program walk the census once at 143,309 steps; 5 focused tests pass in 100.89 s; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 367 review, `WORK.yaml` row `machine-reading`: the local Phase 367 commit is reviewed before its push; no functional gap was found in the four questions, the seven marks or the rule; one wording slip in the rule is corrected and the first-run history is removed from the `tool_machine` census docstring (the study keeps it); the 5 tests pass and the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 19 December 2026 (Phase 367, `WORK.yaml` row `machine-reading`: the `corrects` substrate fact is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.11 -- 4 questions (always correct / correct, extended / binary code) admitted with one certificate step computed and no carried step, value 3, largest program 143,298 steps and all four sum to 573,192, a lie at the last step refused at step 1, the gate on and off leaves all four answers unchanged, covering radius, closure xor and probability still return no chain, and two facts in one program walk the census once at 143,305 steps; the first run halted at exit 2 because the census does not walk the all-zero word, and the distance-4 counter now starts at 1 for it; 5 focused tests pass in 101.57 s; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 366 review, `WORK.yaml` row `machine-reading`: the local Phase 366 commit is reviewed before its push; the stale factorise control in `test_typed_certificates.py` that still expected `factorise 998244353` to be unsaid is moved above 10^9 to `factorise 1000000007`, its docstring and README row now name the 10^9 bound, and no other test still uses the 10^8 bound; no functional gap was found in the bound or the nine questions; the focused tests pass and the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 366, `WORK.yaml` row `machine-reading`: the trial-division bound for `prime` and `factorise` is raised from 10^8 to 10^9 in `CARRIED_READ_STUDY.md` §7.10 -- 9 questions (factorise 998244353, 999999937, 1000000000, 536870912, 999999999; prime 998244353, 999999937, 1000000000, 999999999) admitted with the literal read and last step computed, no carried step, largest program 189,755 steps and all nine sum to 762,537, a lie at the last step refused at step 2, the gate on and off leaves all nine answers unchanged, factorise above 10^9 returns no chain, and a composite-factor witness above the old bound halts at exit 2; 5 focused tests pass in 78.46 s and the updated factorisations file passes 5 in 15.77 s; the stale codewords control in `test_typed_factorisations.py` is corrected to covering radius; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 365 review, `WORK.yaml` row `machine-reading`: the local Phase 365 commit is reviewed before its push; no functional gap was found, the branch for weights 8, 12 and 16 is simplified to one table, and the C2 read names the values 0 and 1; the 5 tests pass; the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 365, `WORK.yaml` row `machine-reading`: the rest of the Golay codeword weights 1-24 as GLM-BAT in `CARRIED_READ_STUDY.md` §7.9 -- 6 questions (weight 24 gives 1; weights 6, 1, 4, 17 and 23 give 0) admitted with no carried step, the machine counts each requested weight over the Golay census, largest program 131,009 steps and all six sum to 786,054, a lie at the last step refused at step 1, the gate on and off leaves all six answers unchanged, covering radius, closure xor and probability still return no chain, and two new weights in one program walk the census once; 5 focused tests pass in 126.07 s, the updated substrate file passes 5 in 175.68 s, and the focused regression files pass 44 with 1 skipped in 194.31 s; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 364 review, `WORK.yaml` row `machine-reading`: the local Phase 364 commit is reviewed before its push; no functional gap was found, the test fixture tuple is simplified, one stale census docstring sentence is fixed, the least-weight check is added to the study list, and the review is recorded; the 5 tests pass; the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 364, `WORK.yaml` row `machine-reading`: a declared slice of the typed planner's substrate facts is said as GLM-BAT in `CARRIED_READ_STUDY.md` §7.8 -- 10 questions (codewords 4096, rate 1/2, octads 759, dodecads 2576, weight 16 759, weight 0 1, min-distance 8, perfect 24 False, perfect 23 True, kissing 196560) admitted with no carried step, the machine computes from the Golay census or plain arithmetic, largest program 131,011 steps and all ten sum to 1,154,920, a lie at the last step refused at its step, the gate on and off leaves all ten answers unchanged, the other substrate facts return no chain, and two facts in one program walk the census once; 5 focused tests pass and 44 regression tests pass with 1 skipped; no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 363 review, `WORK.yaml` row `machine-reading`: the local Phase 363 commit is reviewed before its push; the pre-registered T1 output wording (`1/1`) was restored as missed and T1′ (`1` in `s1.txt`) was declared before the second run; 27 tests pass and 1 is skipped in 116.94 s; the commit is amended and pushed; no held check, stored retake or Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 363, `WORK.yaml` row `machine-reading`: GLM-BAT counts the origin Leech shell in `TOOL_MACHINE_STUDY.md` §7.4.7 -- `entry shell_counts 0` gives 1 from the lattice's definition alone, no Golay census read, 33 machine steps in a one-step plan, wrong claims 0 and 2 refused, the G1 control moved to norm 14 (tool key 56) outside the tool's catalogue and still carried; 27 tests pass and 1 is skipped; the stored readings are not retaken and no Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 362 review, `WORK.yaml` row `machine-reading`: the local Phase 362 commit is reviewed before its push; no gap found in the machine checks, the factor-list parse simplified, a zero-exponent witness control added, 15 focused tests pass, and the commit is amended and pushed as `f5d33ec8`; no held check ran, no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 362, `WORK.yaml` row `machine-reading`: the typed planner's factorise certificate plans are said as GLM-BAT chains in `CARRIED_READ_STUDY.md` §7.7 -- 8 factorise questions admitted with no carried step, the input read from the question and one `certificate` step whose offered prime factors the machine checks by trial division, strict order and product and writes the answer text from (caret included), largest program 60,017 machine steps, a lie at the last step refused at its step, wrong-exponent, composite-factor and unsorted-factor witnesses halted at exit 2, the gate on and off leaves all eight answers unchanged, and factorise above 10^8 and substrate facts stay unsaid; 5 focused tests pass; no held check ran, no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 361, `WORK.yaml` row `machine-reading`: the typed planner's linear and Bezout certificate plans are said as GLM-BAT chains in `CARRIED_READ_STUDY.md` §7.6 -- 5 linear questions and 4 Bezout identities admitted with no carried step, the inputs read from the question and one `certificate` step whose offered witness the machine checks (Euclid's loop for the linear step) and writes the answer text from, largest program 69 machine steps, a lie at the last step refused at its step, witness and input lies halted at exit 2, and the gate on and off leaves all nine answers unchanged; 10 focused tests pass after the review fixed the zero-coefficient direction branch and made a plan with an unwritten literal return no chain; factorise and substrate stay unsaid; no held check ran, no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 360 review, `WORK.yaml` row `machine-reading`: the Phase 360 commit is reviewed before its push; `plan_check` passes the passed session's seed files, the study ledger names ordering and extremum plans by intent, and the row-name check uses the carried read's own rule; the typed ladder's 7 tests pass and the live ledger reads 55 of 55 said, admitted and lies refused with no failures. No held check or Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 360, `WORK.yaml` row `machine-reading`: the typed planner's ordering and extremum plans are said as GLM-BAT chains in `FOLD_MACHINE_STUDY.md` §7.7 -- 12 ordering plans (two register lookups and the exact comparative writing `winner=<word>` or `equal`, with a mapping coordinate read as a dotted register line) and 2 extremum plans (118 lookups and the `top` fold) admitted with no carried step, 1,496 machine steps for each extremum, a lie at the last step refused at its step, a lookup lie halted at exit 2, and the gate on and off leaves all 225 questions of the six sets unchanged; 7 focused tests pass; the remaining plan kinds (linear, Bezout, factorise, substrate facts) stay unsaid; no held check ran, no stored measurement was retaken and no Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 356, `WORK.yaml` row `source-tiers`: the guard read in the units of its decision is built in `GUARD_UNITS_STUDY.md`: on the live written test (24,394 sentences, 529,046 positions) all three declared readings keep precision under the down-weighting, the best `units_winner` 55.53% at 9.98% coverage against the whole corpus's 52.13% at 10.76% beside the confirmed reading's 55.65% at 9.90%, while the plain down-weighting loses (51.58%); 5 of 5 marks G1-G5 met with 4 focused tests, the stored measurements are untouched, and no held check or Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 355, `WORK.yaml` row `source-tiers`: the other corpus readers are read by tier in `TIER_READERS_STUDY.md`: on the control corpus each reader changes as declared when the supplied documents are added, and on the live corpus (6,396 documents, 2,936 written) all 14 declared probes change under `similar` and the word address, 9,507 of 11,892 shared words change address, 9,119 context sets grow and 541 change another way, and the respeller's vocabulary loses 13,554 known words; 5 of 5 marks R1-R5 met with 5 focused tests, the readers are unchanged, no held check ran, the stored measurements are untouched, and no Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 354, `WORK.yaml` row `supplied-items`: the supplied `leechlean` item's declared I3 figure is taken in `LEECH_LEAN_PARTS_STUDY.md`: the ported part lexer round-trips 438 of 438 Lean files byte-exact, the supplied codebook's 39,992 parts stand at 39,992 distinct Leech addresses with exact energy, 29,386 of 34,366 corpus token parts are held and 4,980 are counted and named, and the permuted control loses the rank agreement (`474685303/526258160` undisplaced against `88452717/174879037`); marks P1-P5 met with 6 focused tests, and `tool lean parts` / `tools lean-parts` reach the part address book. No held check ran; the supplied bytes, stored measurements and locked census are untouched, and no Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 353, `WORK.yaml` row `source-tiers`: a stored measurement is not a definition source in `define`: `knowledge/answer.py` skips `data file` candidates under both rankings while `source_of` keeps the label, and `DEFINE_DATA_RANK_STUDY.md` records 5 of 5 marks D1-D5 met with three small exact controls and 5 focused tests. A read-only live read shows 50 of 60 bold terms still answer, 48 answers unchanged, and the 2 old data-file answers changed; stored measurements were not retaken or changed, the census and full retake stay locked, and no held check or Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 352, `WORK.yaml` row `source-tiers`: the task plan is checked after Phase 351 and the next unblocked development task is prepared — decide whether a stored measurement is a definition source in `define`, with small exact controls declared before code, and carry the rule in `knowledge/answer.py`; the ship-the-confirmed-reading step and the stored measurements wait on the owner's release. No held check ran and no Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 351, `WORK.yaml` row `source-tiers`: the held-out folds now follow path digest in `knowledge/study.py` (`fold_of`: SHA-256 of the path modulo 5; fold 4 held out), so adding a document leaves every existing fold and train/held side unchanged. `confidence_curve` shares the one definition; `HELDOUT_FOLDS_STUDY.md` records 4 of 4 marks F1-F4 met with two small exact controls and 4 focused tests. The stored `corpus-knowledge` and `source-tiers` measurements were not retaken or changed, the census and full retake stay locked, and no held check or Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 350 review, `WORK.yaml` row `domain-wheels`: the Phase 349 commit is reviewed and pushed. The stored census file's bytes are checked unchanged beside its state, C1 and C2 read the declared expectations directly, the stale `domains_reread` note is fixed, and a fourth test covers the report's `positive` and legacy `post_hoc` fields; 4 of 4 marks C1-C4 and 4 focused tests pass. Next task prepared on `source-tiers`: a digest-based held-out fold deal with a small exact stability control, the stored measurements left to the owner's release. No held check or Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 349, `WORK.yaml` row `domain-wheels`: the union census now uses its declared post-hoc reading as its rule in `DOMAIN_CENSUS_STUDY.md`: a one-wheel union answer counts as in-wheel, labels match up to any non-zero multiple on the main counts, and the positive-multiple comparison is kept beside it in `positive`; marks C1-C4 are met with two small exact controls and 3 tests, the old frame and report hold, and the stored census was not retaken. No held check or Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 348 review, `WORK.yaml` row `domain-wheels`: the Phase 347 commit is reviewed and pushed. `surfaces_report()` now compares each surface with `ask_engineering`, asks the offered context follow-ups in the same conversation after the tie, checks all five declared ties through the router, and covers the full bridge path in the float-site check; the study figure and S3-S4 wording are corrected and 3 tests pass. The stale note below is fixed: the planner and conversation now reach the contexts. No held check or Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 347, `WORK.yaml` row `domain-wheels`: `CONTEXT_SURFACES_STUDY.md` records that `GeometricSession.ask_planned` and the base `Conversation` and `Discourse` now hand an across-domains question to the engineering frame, so the declared contexts and the tie offer are reached there too; 5 of 5 marks S1-S5 met with 3 tests, old answers and marks held, and no held check or Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 346 review, `WORK.yaml` row `domain-wheels`: the Phase 345 naive-control commit is reviewed and pushed. Every naive cross-wheel derivation and its licensed outcome is now recorded in `control_report()` (90 records, up from three examples per pair), the N1 coverage and N5 old-report checks are tightened, and the three-example fields are removed; 5 of 5 marks N1-N5 hold and 26 focused tests pass; no held check or Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 345, `WORK.yaml` row `domain-wheels`: the naive control is taken wheel pair by wheel pair in `DOMAIN_CONTROL_STUDY.md`: 105 pairs, 42,594 two-input questions, 90 naive cross-wheel derivations, 72 refused by the licensed pair union (80%), 18 same formula (12 across a declared junction, 6 one-wheel), 0 different; 5 of 5 marks N1-N5 met with 2 focused tests; no held check or Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 344 review, `WORK.yaml` row `domain-wheels`: the Phase 343 context-offer commit is reviewed and pushed. Each offered context choice is now a full across-domains follow-up question checked to answer to the formula it names, join contexts are offered when they resolve a tie, and `CONTEXT_OFFER_STUDY.md` records that the offer is at the domains derivation tie while the runtime `nearest` tie remains carrier-only. 5 of 5 marks O1-O5 still hold with 4 focused tests; no held check or Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 343, `WORK.yaml` row `domain-wheels`: the domains surface now offers the declared contexts at an ambiguity tie, asks `which energy is meant?`, and names the phrases and formulas that resolve it; the core refusal and old answers stay unchanged, `CONTEXT_OFFER_STUDY.md` holds 5 of 5 marks O1-O5 with 4 tests, and no held check or Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 342 review: the Phase 341 commit is reviewed and pushed: the target slot keeps its articles so `read_question` strips exactly one leading article as the old parser did, the report field `platform` becomes `slots` and every declared phrase is checked, the exact-path sources include `context_frames.py`, the language imports move to module level, the generic optional-tail and list checks are tightened, and 5 of 5 marks L1-L5 still hold; no held check or Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 341, `WORK.yaml` row `domain-wheels`: the domains question shape and its declared context slot are described in `language.descriptions.DOMAINS_QUESTION` and read through the generic slot-shape matcher; all eight declared contexts are carried, old answers and marks hold, `CONTEXT_LANGUAGE_STUDY.md` holds 5 of 5 marks L1-L5 with 5 tests, and no held check or Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 340, `WORK.yaml` row `domain-wheels`: the capacitor context now says its stored-energy reading in words -- after a steady current has charged the capacitor, with power taken at the final voltage -- and the stored-energy answers carry it, while the delivered answer and the other seven contexts do not; `CONTEXT_READING_STUDY.md` holds 4 of 4 marks R1-R4 with 4 tests, the old probes and five coupling marks still hold, and no held check or Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 339 review: the Phase 338 context-couplings commit is reviewed and pushed: the missing date lines are added, the module note names eight contexts, the stale "not declared" notes in `CONTEXT_FRAMES_STUDY.md` point to `CONTEXT_COUPLINGS_STUDY.md`, and the two answer helpers become one `_summary` helper; 38 focused tests pass, 5 of 5 marks K1-K5 hold, and no held check or Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 338, `WORK.yaml` row `domain-wheels`: the two other domain-wheel couplings are declared in `engineering/context_frames.py` and `CONTEXT_COUPLINGS_STUDY.md` holds 5 of 5 marks K1-K5 with 5 tests; `wave-drive` joins `angle` across W9/W13, `generator-lc` joins `angular_frequency` across W13/W14, the union table and the old six contexts are unchanged, and the exact path has no float site. No held check or Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 337 review: the Phase 336 P7 split commit is reviewed and pushed: the default `tool chemistry p7` answer lists the 210 unresolved (element, property) pairs before the summary, P1 checks `pairs_first_ok`, and P5/P6 read the real `tool_wired` and `exact_path_ok` checks; the test checks the default answer and the `pairs` answer line by line; 6 focused tests pass, and no held check or Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 336: under owner direction D-010 the `GLM_IMPROVEMENT_ROADMAP` P7 split is taken and the roadmap is absorbed: `reasoning/sparse_chemistry_p7.py` lists the exact 210 unresolved (element, property) pairs first (100 inputs absent, 97 no admitted rule, 13 not derivable); all 210 stay empty and unresolved, and the live view reconciles 1,257 measured + 87 estimated = 1,344 filled and 308 empty = 210 + 98 nested-gate demotions (75 covalent radius, 23 electron affinity), with no silent fill; `tool chemistry p7` and `tool chemistry p7 pairs` answer with English routes and `SPARSE_CHEMISTRY_P7_STUDY` holds 6 of 6 marks P1-P6 with 6 tests; P7 is closed as a deferred, low-priority data task waiting on sources, the roadmap record is absorbed into its delivered modules and the document is filed in `source_material/done/GLM_IMPROVEMENT_ROADMAP.md`; no held check or Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 335 review: the Phase 334 commit is reviewed and pushed: `recover_count` now refuses a target, state or negative tick count outside its declared bounds, the tests also check parity with `exact_real.DeltaSigma`, the test README names `test_now_v4_parts.py`, and the `HISTORY_RECORDED_NOW_V4_STUDY` `glm_use` record now runs `tool nowmoment v4`; 10 focused tests and the ladder tests pass, and no held check or Lean verification is claimed).*

*Last altered 18 December 2026 (Phase 334: owner direction D-009 takes the self-contained parts of `HISTORY_RECORDED_NOW_V4_STUDY`: `reasoning/now_v4_parts.py` re-implements the Phase 3 four-node network and the Phase 5 256-tick zero-storage rollback exactly, `tool nowmoment v4` and its English routes answer, and `NOWMOMENT_V4_PARTS_STUDY` holds 6 of 6 marks P1-P6 with 10 tests. The level-64 dyadic surrogate of `sqrt(2)/2` reproduces the supplied final state and 181 emitted bits and the tick-100 state and 70 emitted bits in 100 steps with 0 stored ticks; recovery and audit are exact and the tick-99 and level-53 controls differ. The Phase 3 supplied graph and weights use declared 24-coordinate seeds (no seeds or read quantum are supplied and its TAX table is truncated): active total TAX strictly increases over 3 steps and the zero-seed control is flat. The tool-set test now names the missed `erdos_lane_a`, `formula_wheel_adapter` and `now_v4_parts`; the item stays `study_drafted` with Phase 1 and Phase 2 open, and no Lean verification or held check is claimed).*

*Last altered 18 December 2026 (Phase 333: the Phase 332 `formula_wheel` split commit is reviewed: the adapter now disables bytecode writing while loading the supplied script (an accidental `__pycache__` was removed), the protocol hash has one definition, the repeated case-sense code is shared, the module text states the eleven-field envelope, and the read-only test snapshots the whole supplied folder and register; 5 focused tests pass and the review commit is pushed).*

*Last altered 17 December 2026 (Phase 332: the `formula_wheel` split runs under D-008: the read-only adapter runs the 41 preregistered cases through the exact standalone reference (41/41 both policies), raw EXT10 (41/41 agreement), EXT10 + rank/P/T/C (19/41 held, 31/41 agreeing) and the full 24-coordinate carrier (19/41 held, 31/41 agreeing; 40/40 carriers round-trip); the eleven evidence-envelope fields are checked against the existing protocol hashes; `tool formula wheel layers` and `FORMULA_WHEEL_LAYERS_STUDY` hold 4 of 4 marks with 5 tests; Priority 2 and Priority 5 stay deferred and blocked; no RF validation or Lean verification is claimed and no held check runs).*

*Last altered 17 December 2026 (Phase 331: the Phase 330 Lane A commit is reviewed: failed finite checks now become `wrong_result` log events (injected-violation control), the tool text derives from the report, duplicate boxes and fields are removed, and the study is re-synced; 8 tests pass).*

*Last altered 17 December 2026 (Phase 330: `erdos_lefttosolve_study` Lane A is run and tested: `ERDOS_LANE_A_STUDY` holds 6 of 6 marks A1-A6 with 8 tests and `tool erdos lane`; exact work gives 113 Sidon sets, 556 AP checks with 0 perfect powers, 12 Harborth lattice cases, prime-power orders 2..11 with Bruck-Ryser excluding 6 only and 10 stalled, and logs 4 refusals, 1 stall, 1 trap and 0 wrong results; the item stays tested in ToDo with no Lean verification or submission claimed).*

*Last altered 17 December 2026 (Phase 329: `report-query-escalation` is verified against the completed targeted `queryesc` refresh and passes 1/1, so `rgb_study` U4 is met in `RGB_STUDY` §22 and the pinned set holds on all 245 cases; the full 245-case evaluation was not run again; the item's own data stage remains `study_drafted`).*

*Last altered 17 December 2026 (Phase 328: the owner's four decisions are recorded: keep the junction as the honest answer and leave the remaining 100 full-register junctions as future declarations if needed; keep register-world discrepancies report-only; leave the aluminium melting point at 933.437 K with the 9/250 K gap reported; keep the planner's DC power answer and refuse only explicit alternating magnitudes with no phase angle. `Q-005` is answered and `D-012` to `D-015` hold the decisions).*

*Last altered 17 December 2026 (Phase 327: the supplied `glm_patch` item is absorbed after retest and repair into D24, the three aim documents and `reasoning/derive_dashboard.py`, `reasoning/derive_rule.py`, `reasoning/derive_tasks.py` and `reasoning/derive_facade.py`, filed in `source_material/done/glm_patch`; the `GLM_PATCH_REVIEW` study manifest opens and the dashboard now names the meaning composition reader separately, so the canonical question path reads typed planner 23, nl composition 3, frames 7 and grammar 1 refusal).*

*Last altered 17 December 2026 (Phase 326: the owner directions are recorded in `WORK.yaml` decisions D-005 to D-011 and the `supplied-files` waiting note; the owner reports `Lorentz boosts.pdf` in done and `GMHGL.zip` in ToDo; one targeted `tools queryesc --write` refresh for `rgb_study` U4 was approved and completed, writing `reasoning/_data/query_escalation.json`, while its single-case verification remains; the census and full retake stay locked).*

*Last altered 17 December 2026 (Phase 325, `WORK.yaml` row `supplied-items`: owner-free work on three blocked items: `dimensions_aristotle` I5 met via `reasoning/sextet_atlas.label_budget()` (10,626 / 1,771 = 6, compared after derivation with `TIE_COUNT`, 23 tests); `rgb_study` R2 met via `reasoning/read_perspective.take_byte_contract()` (total 1,512,940 and 2,089,354 bytes against raw 2,369,310, exact closure, 15 tests); `CENT_OPEN_PARTS_STUDY.md` evaluates the four unevaluated `cent_compiler_v12` parts (27 of 27 suites, 1061 of 1061 checks with `GLM_CLI` set, `cent test` 7/7, `show_work.py` 22/22, 22 netlists end `.END`, `test_all.py` 14/15 with proposal 07 a declared dimensional check, docs consistency OK), closes parts 5–8 and leaves the compiler's two known certificate gaps as open work. The census and full retake stay locked; no held check ran and no Lean verification is claimed; `intake check` reports 0 errors.)*

*Last altered 16 December 2026 (Phase 312, `WORK.yaml` row `supplied-items`: the supplied `ARC_AGI` item is read folder by folder in `ARC_AGI_STUDY.md` §3 before code, with marks G1-G6. `reasoning/arc_relation_graph.py` reads `ARC_50/data/crg_state.json` with `parse_float=Fraction`: 161 unique nodes, 140 edges, total weight 2,022 reconciled across seven transform types, 92 colour pairs, 10 global colour mappings with 7 distinct values, and 68 position deltas plus 48 size ratios; `tool arc graph` and the English route `read the arc relation graph` answer it. The 50 `ARC_50` task files are byte-identical to `arc_agi_17` (the existing solver reads 2 right, 0 wrong and 48 refused), and the `04` encoding folder is set aside for float use and absent GMHGL/KB files. All 6 of 6 marks are met; `test_arc_agi.py` adds 6 tests; the new study manifest raises the language harvest to 1,584 records (1,214 structured, 45 prose, 325 YAML, 263 study manifests) with the stored measurements re-taken; the round records are completed in `MASTER_PLAN.md`, `SYSTEM.md`, the paper and `WHITEBOARD.md`. No held check ran and no Lean verification is claimed).*

*Last altered 16 December 2026 (Phase 311, `WORK.yaml` row `supplied-items`: the follow-up from `EXACT_COMPARE_STUDY.md` §8 is taken in §9. `reasoning/exact_input.py` carries the supplied pure-integer LLL recognizer for a decimal within a tolerance (seven positive controls, four undetermined controls, seven named refusals) and the non-refinable approximate-input floor comparison; `tool recognize` and `tool measurement` with three English routes answer. All 6 of 6 marks M1-M6 are met, `test_exact_input.py` has 18 tests after review (including the exhausted-budget floor branch; 45 in the study), the earlier D marks and the language harvest hold, and the round records are completed in `MASTER_PLAN.md`, `SYSTEM.md`, the paper and `WHITEBOARD.md`. No held check ran and no Lean verification is claimed).*

*Last altered 16 December 2026 (Phase 310, `WORK.yaml` row `machine-reading`: a school-form gap found by random questions is closed in `INDEFINITE_INTEGRAL_STUDY.md` §1 and `reasoning/indefinite_integral_tasks.py` before code. One new school form, `indefinite-integral`, reads an indefinite integral of a polynomial in `x` with the optional word `indefinite`, uses the exact antiderivative already held by the definite-integral form, states the constant of integration `C`, and refuses a non-polynomial integrand by name; the form count moves from 21 to 22 and the definite integral and the forty supplied school questions are unchanged. The round declares eight routed questions, two refusal controls, four old controls and marks I1-I6. All 6 of 6 marks are met: 8 of 8 indefinite-integral questions answer with their exact values and form name, both refusal controls refuse `not a polynomial`, the 4 old controls keep their answers, the 40 supplied school cases stay 25 as supplied and 26 as read with 0 wrong and 12 of 12 marks, no float is on the path, and the language harvest holds 1,583 records (1,214 structured, 45 prose, 324 YAML including this round's manifest, 262 study manifests, 1 witness and 61 scalar paths), all 1,583 passing the live source check with the earlier language and school marks holding and their stored measurements re-taken. `test_indefinite_integrals.py` covers the round, and the round records are completed in `MASTER_PLAN.md`, `SYSTEM.md`, the paper and `WHITEBOARD.md`. No held check ran and no Lean verification is claimed).*

*Last altered 16 December 2026 (Phase 309, `WORK.yaml` row `machine-reading`: a school-form gap found by random questions is closed in `SCHOOL_PHRASES_STUDY.md` §1 and `reasoning/school_phrase_tasks.py` before code. Four ordinary English power phrases — `squared`, `cubed`, `to the fourth power` and `to the power 2` — are read by the shared expression reader in `reasoning/school_forms.py` without adding a form or changing the count of 21; the round declares eight routed questions, two refusal controls, four old controls and marks E1-E6. All 6 of 6 marks are met: 8 of 8 spoken-power questions answer with their exact values and school-form names, both refusal controls keep refusing `not a polynomial`, the 4 old controls keep their answers, the 40 supplied school cases stay 25 as supplied and 26 as read with 0 wrong and 12 of 12 marks, no float is on the path, and the language harvest holds 1,581 records (1,213 structured, 45 prose, 323 YAML including this round's manifest, 261 study manifests, 1 witness and 61 scalar paths), all 1,581 passing the live source check with the earlier language marks holding and their stored measurements re-taken. `test_school_phrases.py` covers the round, and the round records are completed in `MASTER_PLAN.md`, `SYSTEM.md`, the paper and `WHITEBOARD.md`. No held check ran and no Lean verification is claimed).*

*Last altered 16 December 2026 (Phase 308, `WORK.yaml` row `machine-reading`: the next language-source gap is taken in `YAML_GRAMMAR_STUDY.md` §1 before code with a general YAML grammar over the supplied `LEECHLEAN_STUDY.yaml`, 61 declared scalar paths, eight questions, two refusal controls, four old controls and the marks Y1-Y6. `reasoning/yaml_grammar.py` uses `yaml.BaseLoader` so every scalar is exact text and no float is built; mappings join keys with `.`, sequences join indices with `[i]`, and every scalar leaf becomes one `yaml` record with the YAML path as its term and address. `reasoning/definition_harvest.py` adds them as kind `yaml`, so the harvest holds 1,580 records (1,213 structured, 45 prose, 322 YAML including this round's manifest, 260 study manifests, 1 witness and 61 scalar paths), all 1,580 pass the live source check and the 11 derivations re-derive. All 6 of 6 marks are met: 8 of 8 YAML questions answer with provenance, the two unknown terms refuse `no harvested definition`, the 4 old answers are kept, no float is on the path, and the earlier studies hold 8 of 8, 6 of 6, 6 of 6, 6 of 6, 6 of 6 and 6 of 6 marks with their stored measurements re-taken; `test_yaml_grammar.py` adds 26 tests, and the round records are completed in `MASTER_PLAN.md`, `SYSTEM.md`, the paper and `WHITEBOARD.md`. No held check ran and no Lean verification is claimed).*

*Last altered 16 December 2026 (Phase 307, `WORK.yaml` row `machine-reading`: the next prose gap is taken in `PROSE_PARAGRAPHS_STUDY.md` §1 before code with seven blockquoted labelled definitions in the declared `## 1. The exact definitions` section of the supplied `SUBSTRATE_LIGHTSPEED_REPORT.md`, eight questions, two refusal controls, four old controls and the marks Q1-Q6. `reasoning/prose_paragraphs.py` reads the definitions and their continued quoted lines and paragraphs with label-line addresses; `reasoning/definition_harvest.py` adds them as kind `prose`, so the harvest holds 1,518 records (1,213 structured, 45 prose, 260 YAML including this round's manifest), all 1,518 pass the live source check and the 11 derivations re-derive. All 6 of 6 marks are met: 8 of 8 paragraph questions answer with provenance, the two unknown terms refuse `no harvested definition`, the 4 old answers are kept, no float is on the paragraph path, and the earlier studies hold 8 of 8, 6 of 6, 6 of 6, 6 of 6 and 6 of 6 marks with their stored measurements re-taken; `test_prose_paragraphs.py` has 27 tests after review (quoted fence delimiters, the non-quoted stop and a quoted label outside the declared section are tested), and the round records are completed in `MASTER_PLAN.md`, `SYSTEM.md`, the paper and `WHITEBOARD.md`. No held check ran and no Lean verification is claimed).*

*Last altered 16 December 2026 (Phase 306, `WORK.yaml` row `machine-reading`: the next prose gap is taken in `PROSE_CODEBLOCKS_STUDY.md` §1 before code with a notation block of eight terms in the canonical squares document and three fenced equation blocks in two supplied evidence READMEs, eight questions, two refusal controls, four old controls and the marks C1-C6. `reasoning/prose_codeblocks.py` reads the notation lines and the declared `## Definition` blocks with line addresses; `reasoning/definition_harvest.py` adds them as kind `prose`, so the harvest holds 1,510 records (1,213 structured, 38 prose, 259 YAML including this round's manifest), all 1,510 pass the live source check and the 11 derivations re-derive. All 6 of 6 marks are met: 8 of 8 code-block questions answer with provenance, the two unknown terms refuse `no harvested definition`, the 4 old answers are kept, no float is on the code-block path, and the earlier studies hold 8 of 8, 6 of 6, 6 of 6 and 6 of 6 marks with their stored measurements re-taken; `test_prose_codeblocks.py` adds 26 tests after review (the equation reader now requires the declared `text` fence and ignores other fences), and the round records are completed in `MASTER_PLAN.md`, `SYSTEM.md`, the paper and `WHITEBOARD.md`. No held check ran and no Lean verification is claimed).*

*Last altered 16 December 2026 (Phase 305, `WORK.yaml` row `machine-reading`: the next prose shape gap is taken in `PROSE_SHAPES_STUDY.md` §1 before code with two supplied definition tables (an object/definition/why-it-matters table with 4 rows and a term/meaning/example table with 8 rows), one declared plain-term colon bullet section with 3 bullets, eight questions, two refusal controls, four old controls and the marks S1-S6. `reasoning/prose_shapes.py` reads the table rows with their extra columns and symbols and the bullets with wrapped lines; `reasoning/definition_harvest.py` adds them as kind `prose` and renders the extra facets, so the harvest holds 1,498 records (1,213 structured, 27 prose, 258 YAML including this round's manifest), all 1,498 pass the live source check and the 11 derivations re-derive. All 6 of 6 marks are met: 8 of 8 shape questions answer with provenance, the two unknown terms refuse `no harvested definition`, the 4 old answers are kept, no float is on the shape path, and `NL_COMPOSITION_STUDY.md` holds 8 of 8 marks, `PROSE_DEFINITIONS_STUDY.md` holds 6 of 6 marks and `LANGUAGE_SOURCES_STUDY.md` holds 6 of 6 marks with their stored measurements re-taken at 1,498 records; `test_prose_shapes.py` adds 26 tests after review (a changed supplemental facet fails the live check, a moved source digest names the stored measurement stale, and the trailing-period rendering is fixed), and the round records are completed in `MASTER_PLAN.md`, `SYSTEM.md`, the paper and `WHITEBOARD.md`. No held check ran and no Lean verification is claimed).*

*Last altered 16 December 2026 (Phase 304, `WORK.yaml` row `machine-reading`: the language-source gap is taken in `LANGUAGE_SOURCES_STUDY.md` §1 before code with a second supplied prose document read by bold-term bullets, every study manifest `studies/*.yaml`, one supplied packing-witness YAML, eight questions, two refusal controls, three old controls and the marks L1-L6. `reasoning/language_sources.py` reads the 6 bullet definitions with their line addresses, 256 study manifests by title, question, verdict and deciding figure, and the witness with its exact rational side; `reasoning/definition_harvest.py` adds them as kind `prose` and kind `yaml`, so the harvest holds 1,482 records (1,213 structured, 12 prose, 257 YAML), all 1,482 pass the live source check and the 11 derivations re-derive. All 6 of 6 marks are met: 8 of 8 language questions answer with provenance, the two unknown terms refuse `no harvested definition`, the 3 old answers are kept, no float is on the language path, and `NL_COMPOSITION_STUDY.md` holds 8 of 8 marks and `PROSE_DEFINITIONS_STUDY.md` holds 6 of 6 marks with their stored measurements re-taken at 1,482 records from 14 sources; `test_language_sources.py` adds 22 tests. No held check ran and no Lean verification is claimed).*

*Last altered 16 December 2026 (Phase 303, `WORK.yaml` row `machine-reading`: the prose-definition gap of Phase 302 is taken in `PROSE_DEFINITIONS_STUDY.md` §1 before code with one declared supplied canonical document, six terms, six questions, one refusal control, three old controls and the marks P1-P6. `reasoning/prose_definitions.py` reads the six definitions with their quoted sentence, sentence address, pattern and source; `reasoning/definition_harvest.py` adds them as kind `prose`, so the harvest holds 1,219 records (1,213 structured unchanged plus 6 prose), all 1,219 pass the live source check and the 11 derivations re-derive. All 6 of 6 marks are met: 6 of 6 prose questions answer with provenance, the unknown term refuses `no harvested definition`, the 3 old answers are kept, no float is on the prose path, and `NL_COMPOSITION_STUDY.md` still holds 8 of 8 marks with its stored measurement re-taken at 1,219 records from 13 sources; `test_prose_definitions.py` adds 17 tests. No held check ran and no Lean verification is claimed).*

*Last altered 16 December 2026 (the rotated-rows-frame follow-up: the exact float-free frame for the 555 rotated rows is built in `reasoning/rotated_frame.py` and measured in `ROTATED_FRAME_STUDY.md` -- 555 rows, 295,465 squares, 176,654 rotated cells, 100,834,333 pairs decided with 0 overlaps and 0 ambiguous, 5 of 5 module marks plus F6, 9 tests; `tool rotated frame` and `tool rotated frame row 5` answer; 346 rows need translation into the stored box, width equals stored side for all 555, and the origin-anchored side-gap reading in `PACKING_METHOD_STUDY.md` §8 is corrected; the open row `rotated-rows-frame` is removed from `WORK.yaml` and §2.2; §2.5 item 6 and the `squares_in_squares` row are updated).*

*Last altered 16 December 2026 (the owner's ToDo list: the dashboard census pin follows the widened 34-question probe -- 262 cases, 34 / 34 / 60 / 30 / 20 / 47 / 37, 7 of 7 marks; `numpy` is available for the cent compiler path and `test_physical_compiler.py` passes; `ARC_AGI` is triaged with the new `ARC_50` puzzle set; the square table's exact `submission.csv` score is authoritative, S3 checks its exact rational interval with the stale metadata noted separately, all five marks hold, and the owner-decision blocker is cleared; the 555 rotated rows are recorded as an optimized 2D square-in-square packing reference set with a follow-up exact float-free frame in `WORK.yaml` row `rotated-rows-frame`).*

*Last altered 15 December 2026 (the elf re-measurement: the supplied `submission.csv` changed in `a0d5c059` on 11 December 2026, after `ELF_PROGRAM_STUDY.md` first measured it; its current total is 180,961, not 185,797, and the study, test, README and ledger now record that. The intake retest records a pass, so `intake check` and `test_intake.py` pass again).*

*Last altered 15 December 2026 (Phase 299: the exact rational two-phase simplex of the supplied `study4_exact_lp_engine.py` is carried as `reasoning/exact_simplex.py` and `tool simplex`, with the benchmark declared in `EXACT_SIMPLEX_STUDY.md` §2 before the run and all eight marks met in §4 -- four declared programs at 7, 4, 7 and 9 certified by brute-force vertex enumeration, the named refusals, Beale's cycling program at 1, the zero-sum game at value 0 with strategies 1/6, 1/2 and 1/3, the coupled packing step at alpha 1 on both grids with its final coordinates answered exactly, the tool and its English routes, and no float on the path; 21 tests pass, and the draft's one wrong control value is recorded in §8. The review tightened the parser so adjacent terms are refused, S2 checks five malformed messages, S7 checks for an integer division that makes a float, and S8 was declared before the packing-coordinate route and checks both grids' coordinates against the §9 table, the executed English opening and the text answer, with the `181/256` rational proxy named).*

*Last altered 15 December 2026 (Phase 300: `BUILD_ORDER.md` item 5's tie-forward case is declared in `TIE_FORWARD_STUDY.md` §2 before the layer and carried in `reasoning/tie_forward_tasks.py`, `reasoning/tie_forward.py` and `tool tie-forward`. `Dialogue` now routes a set-valued referent after a tie to `describe-many`, `field-of-each` and `extremum-over-present`: all 24 declared dialogues in four groups of six hold, with 4 of 4 group marks, 0 confident wrong, 0 silent, and 0 of 18 new cases as declared with set operations off while the old 30 keep 5 of 5 marks; `test_tie_forward.py` reads 27 tests. The fresh review normalized the phrasing regexes, made the control count the old 30 cases, and added tests for `no-antecedent`, `mixed-scale`, `not-ordered` and a carried new refusal. No held check ran and no Lean verification is claimed).*

*Last altered 17 December 2026 (Phase 324, `WORK.yaml` row `supplied-items`: the supplied `squares_in_squares` item is completed through the intake ladder. `SQUARE_TABLE_STUDY.md` states its criterion and result with all 5 of 5 marks S1–S5 met, `PACKING_METHOD_STUDY.md` states P1–P5 and B1–B4 met, and `ROTATED_FRAME_STUDY.md` states F1–F6 met; `lean_not_owed` and `glm_use` are recorded, acceptance quotes the study criterion and result, and the item advances tested -> measured -> absorbed into `source_material/done/squares_in_squares`, absorbed into `reasoning/square_table`, `reasoning/placement` and `reasoning/rotated_frame`. The `workspace/` folder is `taken`; the task paths follow the move; the YAML tags census T1 bucket floors follow the filing move to 2 `ToDo` and 47 `done` with total 50, line floor 78,890, 0 parse errors and 0 tags unchanged; all named tests pass again and the twelve language stored measurements are re-taken; `intake check` reports 0 errors.)*

*Last altered 17 December 2026 (Phase 323, `WORK.yaml` row `supplied-items`: the supplied `hiding_in_floats` item is completed through the intake ladder. `EXACT_COMPARE_STUDY.md` states D1-D5 met beside M1-M6, X1-X6 and C1-C6, so all 23 of 23 declared marks hold, `lean_not_owed` and `glm_use` are recorded, acceptance quotes the study criterion and result, and the item advances tested -> measured -> absorbed into `source_material/done/hiding_in_floats`, absorbed into `reasoning/exact_compare`, `reasoning/exact_surd`, `reasoning/exact_input`, `reasoning/exact_bound`, `reasoning/exact_simplex`, `reasoning/elf_program`, `reasoning/reach_program` and `reasoning/cross_domain_atlas`; all 14 named tests pass again at absorption, `reasoning/elf_program.py` reads the moved elf folder through `SOURCE_DONE_DIR`, `reasoning/language_tasks.py` moves the second prose source with the item, and the language stored measurements are re-taken; `intake check` reports 0 errors.)*

*Last altered 17 December 2026 (Phase 322, `WORK.yaml` row `supplied-items`: the supplied `pirg_lattice` item is completed through the intake ladder. `PIRG_LATTICE_STUDY.md` records its eight measured marks G1–G4 and W1–W4 as met and states its criterion and result; `lean_not_owed` and `glm_use` (the `tool compare capped` route) are recorded, acceptance quotes the study with 8 of 8 marks, and the item advances `tested -> measured -> absorbed` into `source_material/done/pirg_lattice`, absorbed into `reasoning/pirg_decide` and `reasoning/residue_anchor`. The plain-term bullet source in `prose_shape_tasks.py` moves with the item, the `EXACT_COMPARE_STUDY` folder row for `pirg_lattice/` reads `moved out`, the named `pirg_lattice.app_test` passes again at absorption (26 of 26 groups), and `intake check` reports 0 errors. No held check ran and no Lean verification is claimed).*

*Last altered 17 December 2026 (Phase 321, `WORK.yaml` row `school-forty`: the supplied `40_questions` item is completed through the intake ladder. `SCHOOL_FORTY_STUDY.md` records its twelve measured marks S1-S12 as met and states its criterion and result; `lean_not_owed` is recorded, acceptance quotes the study with 12 of 12 marks, and the item advances `tested -> measured -> absorbed` into `source_material/done/40_questions.txt`, absorbed into `evaluation/school_forty` and `reasoning/school_forms`. The two named tests pass again at absorption (`tests/test_school_forty.py` 25, `tests/test_school_forms.py` 69); the forty reads 25 as supplied and 26 as read, 0 wrong, 12 of 12 marks; `intake check` reports 0 errors. No held check ran and no Lean verification is claimed).*

*Last altered 17 December 2026 (Phase 320, `WORK.yaml` row `school-forty`: the supplied `school_facts` item is completed through the intake ladder. `SCHOOL_FACTS_STUDY.md` records its four measured marks I1-I4 as met and its criterion and result; `lean_not_owed` is recorded, acceptance quotes the study with 4 of 4 marks, and the item advances `tested -> measured -> absorbed` into `source_material/done/school_facts.txt`, absorbed into `reasoning/science_facts` and `runtime/semantic_plan`. The two named tests pass again at absorption (`tests/test_science_facts.py` 19, `tests/test_school_forty.py` 25); the forty reads 25 as supplied and 26 as read, 0 wrong, 12 of 12 marks; `intake check` reports 0 errors. No held check ran and no Lean verification is claimed).*

*Last altered 17 December 2026 (Phase 319, `WORK.yaml` row `machine-reading`, `Q-004`: the YAML tags census is pre-registered in `reasoning/yaml_tag_tasks.py` and `YAML_TAGS_STUDY.md` §1 before code with marks T1-T6 and 7 positive and 5 negative controls. `reasoning/yaml_tags.py` scans every supplied `.yaml` and `.yml` file under `source_material/` with `yaml.parse` and `yaml.BaseLoader`: 50 files (33 `ToDo`, 16 `done`, 1 ledger; at least 78,890 lines), 0 parse errors and 0 explicit tag events; all 7 positive controls yield their declared tags and all 5 negative controls yield none. No record is added (`extract_records()` is empty, 0 `yaml:tag` records) and the round's manifest raises the harvest to 1,704 records (1,214 structured, 45 prose and 445 YAML: 266 study manifests, 1 witness, 61 scalar paths, 75 slice scalars, 2 slice aliases and 40 non-scalar nodes), all 1,704 passing the live source check; 4 old answers stay kept, both unknown terms refuse, no float site is on the path, and the 302-310, 316 and 318 marks hold with stored measurements re-taken. `test_yaml_tags.py` has 30 tests. `Q-004` is answered. The supplied `ARC_AGI` item is also completed: `lean_not_owed` recorded, acceptance against `ARC_AGI_STUDY` with all 6 marks G1-G6, advanced `tested -> measured -> absorbed` into `source_material/done/ARC_AGI/`, absorbed into `reasoning/arc_relation_graph` and `runtime/toolbox`; `intake check` reports 0 errors. No held check ran and no Lean verification is claimed).*

*Last altered 17 December 2026 (Phase 318, `WORK.yaml` row `machine-reading`, `Q-001`: YAML non-scalar nodes below the root of the supplied `LEECHLEAN_STUDY.yaml` are read as records in `reasoning/yaml_nodes.py`, pre-registered in `reasoning/yaml_node_tasks.py` and `YAML_NODES_STUDY.md` §1 before code with marks N1-N6. `yaml.compose` with `yaml.BaseLoader` keeps every scalar exact and builds no float; 40 nodes become 40 `yaml:non-scalar` records (14 mappings and 26 sequences, 18 empty sequences) with path, type, child count and emptiness facets, gloss `mapping with N entries` or `sequence with N items`, and address `<source>#<path>`. The harvest holds 1,703 records (1,214 structured, 45 prose and 444 YAML: 265 study manifests, 1 witness, 61 scalar paths, 75 slice scalars, 2 slice aliases and 40 non-scalar nodes), all 1,703 pass the live source check, 8 of 8 questions answer with provenance, both unknown terms refuse, 4 old answers stay kept, no float site is on the path, and the earlier 302-310 and 316 marks hold with their stored measurements re-taken. `test_yaml_nodes.py` has 25 tests. `Q-001` is answered; YAML tags remain open as `Q-004`. No held check ran and no Lean verification is claimed).*

*Last altered 17 December 2026 (Phase 317, the work register: `WORK.yaml` carries a structured `active_task`, `decisions` and `open_questions`; `session.task_card()` resolves the active row and its fields, and `tools brief` prints a `CURRENT TASK CARD` with the active row, phase, focus, next action, files, checks, decisions and open questions. `brief --check` validates the new sections, an older register with none still gets a card from its first ready row, and `test_session.py` has 49 tests. This is a maintenance round and moves none of derive, address or refuse. No held check ran and no Lean verification is claimed).*

*Last altered 17 December 2026 (Phase 316, `WORK.yaml` row `machine-reading`: YAML anchors and aliases are read over a declared two-record slice of the supplied `INTAKE_snapshot.yaml`, `items[11]` and `items[12]`. `reasoning/yaml_aliases.py` and `reasoning/yaml_alias_tasks.py` are pre-registered in `YAML_ALIASES_STUDY.md` §1 and marks A1-A6 are met: 75 scalar leaves and 2 alias paths (`items[11].evidence` aliases `items[11].studies` under `id001`; `items[12].evidence` aliases `items[12].studies` under `id002`) join the harvest without duplicating aliased scalars; the harvest holds 1,662 records (1,214 structured, 45 prose and 403 YAML), 8 of 8 questions answer with provenance, both unknown terms refuse, 4 old answers stay kept, no float site is on the path, and the earlier 302-310 marks hold with stored measurements re-taken. `test_yaml_aliases.py` has 25 tests. No held check ran and no Lean verification is claimed).*

*Last altered 17 December 2026 (Phase 315: the capped rational comparison from `pirg_lattice` is carried in `reasoning/pirg_decide.py` and `tool compare capped <N> <a>, <b>` with two English routes; `EXACT_COMPARE_STUDY.md` §11 declares and meets 6 of 6 C marks over the five battery cases, a 6,400-decision soundness grid with 0 wrong certificates and 0 bad witnesses, inconclusive figures that omit `exact_order`, named refusals, and no float site; 9 new tests in `test_pirg_decide.py`; ordinary `tool compare` stays at 5 of 5 D marks. No held check ran and no Lean verification is claimed).*

*Last altered 17 December 2026 (Phase 314: the intake item `glm_vision_experiments_v14` is completed without Lean or held checks: `lean_not_owed` recorded, `glm_use` now the `tool vision grid` route, acceptance recorded against `VISION_INSPECTION_STUDY` with 11 of 11 marks, and the item advances `tested -> measured -> absorbed`, filed in `source_material/done/` and absorbed into `reasoning/substrate_inspection`, `reasoning/vision_faculties`, `reasoning/vision_grid` and `runtime/toolbox`; `intake check` is 0 errors. Then `reasoning/cross_domain_atlas.py` carries the ten supplied cross-domain witnesses exactly as `tool atlas` with 6 of 6 marks X1-X6 in `EXACT_COMPARE_STUDY.md` §10 and 8 new tests).*

*Last altered 15 December 2026 (Phase 302, `WORK.yaml` row `machine-reading`, prepared next task: the wider natural-language composition task is taken in `NL_COMPOSITION_STUDY.md` §2 before code: 10 dialogues, 14 compositions, 14 paraphrases, 8 refusal controls, 8 old controls and the marks H1, H2, M1, M2, M3, R1, R2, O1 are declared first; `reasoning/definition_harvest.py` harvests 1,213 rich `Meaning` records from 12 source groups, each with source and facets, and re-derives the 11 declared derivations (OK, 0 failed); `reasoning/nl_composition.py` reads meanings, relations, units, dimensions, chains and contextual measures and returns named refusals (`meaning incomplete` for `hot` without context, `class mismatch` for the wrong quantity class), and `runtime/router.py` consults it before the planner for the shapes it owns. All 8 of 8 marks are met on the re-take: dialogue 10/10, composition 14/14, paraphrase 14/14, refusal 8/8, old 8/8, with the first-run M2 miss on C10 recorded and fixed; `test_nl_composition.py` adds 26 tests after the review (full-record freshness check, formula and symbol aliases, and a refreshable live harvest; the source digest covers the register, rule and router modules; the class-mismatch refusal repeats no marker). No held check ran and no Lean verification is claimed).*

*Last altered 15 December 2026 (Phase 301: the three open dialogue lines of §2.1 item 8 are taken in `DIALOGUE_REST_STUDY.md` §2 before code: the open-question window boundary and capture cost are verified on three declared `locate` ties over gaps 0..8 (the length 5 remains the declared requirement, equal to `OPEN_TIE_WINDOW`; 0 of 60 controls captured), an older open question can be named by order (`the first question`, `the older question`, `the newest question`) or topic (`the unit question`, `the question about unit`), and a true reply that is no option refuses `outside-head` with witness carriers outside the head and leaves the question, head and turn count unchanged on `Conversation` and `Discourse`/`--converse`. All 8 marks are met on the first take; the fresh review fixed `Discourse` evidence dispatch and refusal recording and gave witnesses their own field; `test_dialogue_rest.py` covers 14 tests, and no held check ran and no Lean verification is claimed).*

*Last altered 15 December 2026 (Phase 298: the widened reach search and the exact surd equality are reviewed and committed; the review found and fixed two false refusals in the wide search -- a state that holds only `1` writes `2` in its first step, and `5/5 = 1` is one exact step -- and the surd parser now binds a power tighter than a leading minus, with `test_reach_program.py` at 22 tests and `test_exact_surd.py` at 13; the four `study4_*` packing scripts of `hiding_in_floats` are measured in `EXACT_COMPARE_STUDY.md` §8, where the exact simplex and the patch chain work and the relaxer and the homotopy do not reach their claims).*

*Last altered 15 December 2026 (Phase 297: the elf reach search widens to a goal-directed search, pricing 196560 in 6 steps and 196883 in 8 (7 of 7 landmarks, R1-R8 hold, `test_reach_program.py` 20 tests); the supplied `Process-Based Exact Arithmetic` folder is measured in `EXACT_COMPARE_STUDY.md` §8 and its canonical multi-radical equality is carried as `reasoning/exact_surd.py` (`test_exact_surd.py` 11 tests); follow-up 2 finished the seven open school operation cases with 25 answered as supplied, 26 as read, 0 wrong, 12 of 12 marks).*

*Last altered 15 December 2026 (Phase 294: the Lean-file, test-file and test-file-count markers follow the two Lean derivation certificates and two new test files).*

*Last altered 15 December 2026 (Phase 293: the test-file marker follows the new test file, 339).*

*Last altered 13 December 2026 (item 14, new: the repository reorganised to
the directive — the directive stated, the map a rule, `tools layout`; the two
moves wait on the held `corpus --write`).*

*Last altered 11 December 2026 (item 13: `tool place` takes a placement the caller declares — centres, words and a side — and the 555 rotated rows are decided by a rational bracket instead of refused; `pirg_lattice` read and tested, nothing wired).*

*Last altered 11 December 2026 (item 13: the squares item's method taken as a placement certificate — `tool place`, 5 of 5 marks, 555 beats all tilted and 445 ties none, the clearance's price 5.3231178×10⁻⁸ and the tilts' gain 6.729185574).*

*Last altered 11 December 2026 (item 13: the two supplied items the owner made ready — the elf calculator read by `tool elf`, 1,000 of 1,000 programs valid at 196,967 instructions, and the square table read exactly by `tool squares`, 4 of 5 marks with the score-interval mark failing against the table's own metadata; and the elf item's method taken as a costed derivation by `tool reach`, 5 of 5 marks).*

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 11 December 2026 (the four register facts: supplied through
intake as `school_facts`, two of them read from a register the tree already
held, so 19 of the 40 answer as supplied and 20 as read, 0 wrong, and no
refusal is a fact away; `studies/SCHOOL_FACTS_STUDY.md`).*

*Last altered 11 December 2026 (the owner's remark that the school round passed
while the GLM could not answer: the fault was the wiring and the presentation,
not the capability. Fourteen school forms are now declared and read by the
typed planner's `school` frame, so `GLM.py -q "what is 25% of 160"` answers;
`tool school` asks all forty twice — as supplied and as the machine reads them
— and reports 15 and 16 answered, 0 confidently wrong in either pass, 10 of 10
marks (`studies/SCHOOL_FORTY_STUDY.md`); item 12 carries what is still missing).*

*Last altered 11 December 2026 (the owner's forty school questions: `tool school`
asks all forty through the routed path and reports one verdict for each — 1
answered, 39 refused with the cause their own text names, 0 confidently wrong,
answers gained 1/40, 7 of 7 marks — with what each refusal needs declared beside
it: 21 one operation away, 4 one fact away, 14 a wall
(`studies/SCHOOL_FORTY_STUDY.md`); item 12 is the work that follows from it).*

*Last altered 11 December 2026 (the roadmap round, round 4, read back: P2's
dashboard as `tool dashboard` reports safety, coverage and a right value in the
wrong form in three columns -- 234 cases, safe coverage 112/117 with 1
confident wrong answer and 1 form miss counted apart, 7 of 7 marks
(`studies/ANSWER_DASHBOARD_STUDY.md`). The first run's 4 of 6 came from counting
`lcm of 0 and 5` answered `0` as a false value; it is a form miss, and the case
is now declared in `FORM_MISSES`.)*

*Last altered 10 December 2026 (the roadmap round, round 4: P2's dashboard as
`tool dashboard` -- safety and coverage reported apart over seven scored sets,
234 cases, safe coverage 112/117 with 2 confident wrong answers named apart
from it, 4 of 6 marks and the two failures kept (`studies/ANSWER_DASHBOARD_STUDY.md`);
P2 now stands in all three pieces).*

*Last altered 10 December 2026 (the roadmap round, round 3: the adversarial half
of P2 as `tool adversarial` -- 37 declared cases, 30 refused with their witness
named and 7 controls answered, 0 confident wrong answers, safe coverage 1/1
(`studies/ADVERSARIAL_SET_STUDY.md`), and its `glm_use` recorded from
`GLM.py -q`).*

*Last altered 10 December 2026 (the roadmap round, P4: typed multi-turn state as
`tool dialogue` over 30 declared dialogues -- an ask where a reference is
ambiguous, two scales never added, and a refusal carried forward; all five
marks held (`studies/DIALOGUE_STATE_STUDY.md`), and its `glm_use` recorded from
`GLM.py -q`).*

*Last altered 10 December 2026 (the roadmap round: the roadmap reviewed and its
parts aligned, then P3 built -- the typed derivation planner as `tool plan` over
the thirty pre-registered tasks, all three marks held
(`studies/DERIVATION_PLANNER_STUDY.md`), and its `glm_use` recorded from
`GLM.py -q`).*

*Last altered 10 December 2026 (the floats round, second part: the bound that
shrinks to zero given its own question as `tool bound` -- a named real to k
bits with the rational it sits within and that bound, all five marks held
(`studies/EXACT_BOUND_STUDY.md`), and its `glm_use` recorded from `GLM.py
-q`).*

*Last altered 10 December 2026 (the floats round: `hiding_in_floats` taken its
first part -- an order question answered exactly, or refused by name, as `tool
compare`, with its bar declared before the run and all five marks held
(`studies/EXACT_COMPARE_STUDY.md`), and its `glm_use` recorded from `GLM.py
-q`).*

*Last altered 10 December 2026 (the dimensions round: `dimensions_aristotle`
taken the rest of the way -- the sextet atlas moved out of its test into
`reasoning/sextet_atlas` and promoted as `tool sextet`, with its bar declared
before the run and all six marks held (`studies/SEXTET_ATLAS_STUDY.md`), and its
`glm_use` recorded from `GLM.py -q`).*

*Last altered 10 December 2026 (the cent round: `cent_compiler_v12` taken the
rest of the way -- the compiler promoted as `tool compile` with its bar
declared before the run and six of seven marks held
(`studies/CENT_COMPILER_STUDY.md`; the seventh fails because the compiler's own
certificate is partial on the square-root formula), its `glm_use` recorded from
`GLM.py -q`, and two repairs: `.venv` skipped by the corpus walk, and
`Wheels/CentWheels.lean` regenerated from its generator after three lines had
drifted).*

*Last altered 10 December 2026 (the vision round: `glm_vision_experiments_v14`
taken the rest of the way -- the self-inspection half promoted as `tool inspect`
with its bar declared before the run and all five marks held
(`studies/VISION_INSPECTION_STUDY.md`), its `glm_use` recorded from `GLM.py -q`,
and the grid half recorded as one that cannot be used here -- the ARC puzzles
are not in this workspace. The round also repaired a defect it found: both new
readers took `Fraction(int(c))` and every carrier is a rational, so the
attention figures were re-taken (`REGISTER_MIX_STUDY.md` §6a)).*

*Last altered 10 December 2026 (Phase 195, the attention round: the intake item
`attention` taken the rest of the way -- the dial promoted out of the sandbox as
`reasoning/register_mix` behind `tool mix`, its bar declared before the run and
all four marks held (`studies/REGISTER_MIX_STUDY.md`), the GLM use recorded
from `GLM.py -q`, and the record kept at `tested` because the finite claims
still wait on a Lean toolchain. `ubp_system_kb` was left alone, as the owner
asked).*

*Last altered 10 December 2026 (Phase 196: `hiding_in_floats` filed and triaged,
ten of its parts recorded as ledger test results (5 of 5 marks, 26 of 26 groups,
8 of 8 atlas scripts) with a new `item:-m <module>` test form for package tests,
the atlas verifier's byte-order-mark defect recorded, the triage's missing
question found and fixed (`glm_gain`, `studies/INTAKE_TRIAGE_STUDY.md`), and the
owner's lock on the documents check -- the gate is deferred now, not claimed
current, and the note is in `AGENTS.md` §5).*

*Last altered 10 December 2026 (Phase 195, the corpus sweep: the "Just closed"
paragraph carries it, and §1's known failures are now the three census caches the
sweep could not finish rather than the thirty it started from).*

*Last altered 7 December 2026 (§1's test-suite row states the corpus gate's three
known failures instead of claiming zero: the thirty stale measurement caches,
`machine_reading_frozen`'s missing re-taking command, and the `cost-planner`
block that reads a state the same pass changes — §5e itself is repaired, the
three measurement modules off the Lean development).*

*Last altered 31 October 2026 (repository check: §1 commands from the repository root, §1b replaced by the repository-check status, §2.1 item 0 taken and its remainder stated, §2.2 the Lean-corpus reports and the iteration cost re-measured, §2.3 the owner's two scripts and the missing Lean files; later the same day the two wheel items held back from absorption until the owner's Lean build, the build-record gate and `scripts/apply_reorganisation.sh` made content-checked; then the intake's acceptance decisions and current test results, its test runner where pytest is absent, and the two scripts' exit status; then, by the owner's decision, the two wheel items installed provisionally in the wheels folder, marked as such until the Lean build log confirms them; then the result model's Lean declaration lookup restored and its census re-taken).*

*Last altered 1 November 2026 (repository check: §1 records the final hand run of the whole test suite and of the other gates on the final tree, and the six tests that wait on the Lean build; the two planner fallback tests re-counted).*

*Last altered 12 December 2026 (Phase 229: §2.1 item 2's census cost re-read --
327,534 machine steps before the cheaper census, 253,816 after).*

*Last altered 12 December 2026 (Phase 228: the owner's hold -- the corpus checks,
the cache census, the pinned takes and the sign-off gates are halted until the
owner releases them, and §2.3 carries the release as a row waiting on the
owner).*

*Last altered 1 November 2026 (Phase 186: the intake items absorbed ahead of the owner's Lean build by the owner's decision -- "Just closed", §2.1 item 0's remainder and §2.3's `confirm-build` steps).*

*Last altered 15 November 2026 (Phase 189: the two received Lean deliveries censused and triaged — six of 87 files
already held, 0 of 163 item-local imports resolving, both left at *triaged* with the port owed to the Lean build;
§2.1 P4 records what it measured and what the owner's machine still has to decide).*

*Last altered 15 November 2026 (the Squares in Squares probe: the owner's other project filed as an intake item and measured — 22.218057 working against 22.642387 documented, a public merge and a tighter clearance both null, 0.1637 to the leader).*

*Last altered 16 November 2026 (Phase 191: the intake's `defer-lean` -- a written and statically
checked Lean file carried past *Lean verified* as `lean_owed` until `confirm-build`, so an item is not
stuck behind a toolchain the session does not have; 2.1 item 0's Lean debt is unchanged).*

*Last altered 16 November 2026 (Phase 190: 2.1 item 0's Lean debt -- `LeechShells`, `LorentzPlane` and
`AdversarialDialogue` rebuilt as proposed files in `source_material/ToDo/lean_recovery/` and registered
as `lean_recovery`; a third of the thirteen owed files, the rest of that item's remainder unchanged).*

*Last altered 14 November 2026 (Phase 188: §2.1 item 0a's P3 measured and corrected — the 8-CPU machine, the evaluation's own default worker count, the cheap lane and the close order, the empty sign-off ledger, the units that already fail; and P5's second refusal hint).*

*Last altered 14 November 2026 (Phase 187: §2.1 item 0a's P5 taken in part — the chat surface's one echo, `:kinds`, and the refusal's meaning, with *carriers* left; §1b's P3 workflow measured in this workspace).*

*Last altered 13 November 2026 (platform round: §2.1 item 0a, the seven-phase plan this repository is worked to, and what its first phase changed).*

> **Positioning.** Before starting a round, read the Positioning section of
> [`PROJECT_DIRECTIVES.md`](../PROJECT_DIRECTIVES.md): what is claimed, what is
> not, and why an absence at one layer is not a refutation. It is stated once,
> there, and every document in this repository is written under it.

---

## Status "Just closed" history moved from STATUS.md

*The old "Just closed" stack removed from the working section of STATUS.md on 24 December 2026.*

**Just closed: Phase 196 — the items read, the documents check locked, and the
first part reproduced** (10 December 2026; record in `MASTER_PLAN.md` "Phase
196"; Phase 195's record is there too). `hiding_in_floats` was added by the
owner — 331 files in seven packages on what floating point hides — and is
filed in `INTAKE.yaml` at *triaged*, with its kind, what it offers and its next
step. By the owner's decision the documents check is now locked: `corpus
--lock`/`--unlock` hold and release it, `--check`, `--refresh`, `--write` and
`--remeasure` print `locked:` and stop with exit 3, `brief` prints the lock
instead of the gate, and nothing they print says the tree is current. The
item's parts were measured instead, and ten of them are now ledger test
results, not readings: `model_sketch`'s reachability boundary passes 5 of 5
pre-registered checks and prints exactly what its supplied output holds,
`pirg_lattice`'s application test passes 26 of 26 groups, and the atlas's eight
scripts each print exactly their supplied output. The second needed a new test
form — `item:-m <module>`, a module of the item's copy run from its root —
because a package test with relative imports cannot run as a file. The atlas
also brought a defect worth naming: its own verifier refuses every script in
its folder, because each file carries a UTF-8 byte-order mark that the verifier
does not skip. `elf`, `square_packing` and `sqloop` are left alone: they are
active projects elsewhere. Nothing in the item is Lean verified: no Lean file
of it is in this tree and no build record exists.

The round then reviewed what the intake was asking. Of 60 records, 49 name a
study, 27 carry a measurement, 6 carry an acceptance decision and only 4 carry
a `glm_use`; the stages above triage have held, but triage asked only what an
item is about, so all 20 open records said nothing about what it would give the
machine. A new field `glm_gain` — *gives*, *reaches*, *shows* — is required to
leave triage, and `intake check` names the 19 open records that still lack it.
The count is `reasoning.intake_census.intake_census` and the finding is
`studies/INTAKE_TRIAGE_STUDY.md`.

Every one of the 20 open records was then read to a decision, recorded as its
`disposition` with the basis it rests on: 13 helps (each now carrying
`glm_gain`), 6 declined with the reason, 1 elsewhere (the owner's active
project), 0 already covered. The declined names what it does not give: a claim
its own rule cannot make, a hypothesis its own benchmark leaves unsupported, a
vocabulary whose grade is only a popcount, a survey that names none of the
substrate, and marks missed with tests failing.

**Phase 195 — the stored measurements swept, and the census taken in
smaller slices** (10 December 2026; record in `MASTER_PLAN.md` "Phase
195"). `corpus --refresh` rebuilt the Lean address book (222 decoded, 19,468
reused, no drift), the lexical and document books (2,976 units) and the Lean
measurements; `document-tree`, `budget-reading` and `machine_reading_frozen` were
re-taken and are current; nine studies' tier-0 contracts were repaired at their
cause; `document_tree.freeze` now refuses a stale address book with the book's
verdict rather than dying on a `KeyError`. The census then closed: `--rows`
makes the slice the caller's (300 rows took 230 to 287 seconds where 1,200 ran
past 33 minutes), so 9,845 queries were taken in 33 slices and both evidence
censuses were re-taken against the fresh file — `evidence-model` at 9 of 9 marks,
`evidence-in-use` at 6 of 7 (U3 missed, 244 of 245 evaluation cases answered).

**Before it, Phase 186 — the intake items absorbed where they measurably
help** (1 November 2026;
[`INTAKE_CAPABILITY_STUDY.md`](../studies/INTAKE_CAPABILITY_STUDY.md), record in
`MASTER_PLAN.md` "Phase 186"), from the owner's request of that day and the
owner's decision: *"Absorb the ones that measurably help now, based on your
measurements and standalone Lean check; record that my own rebuild_lean.sh run
still has to confirm them."* The Rule 30 study's hypothesis engine is on the
answering path as `tool rule30`, `tool conjecture` and the plan search behind
`tool arc`; the thirty formula wheels as `tool derive`; the sequence wheel's
`next` reading answers *what comes next in ...*. With them the GLM answers 9 of
the 50 stored ARC tasks right where it answered 2 (a development set, not a
held-out one), 16 of the 39 Rule 30 battery sentences right on the answering
path where it answered none, 63 of 64 formula laws and 0 of 51 not-a-laws, 27
of 45 next-term questions right where it answered 5, and 23 of 30 questions
across five domains where it answered 4 — 0 wrong throughout, one of 13
negative controls answered (`1, 2, 4, 8, 16` continued with 32). 12 of 14
marks. `Rule30_GLM_Study`, `glm_wheels_bundle` and the cent wheels of
`cent_compiler_v12` are **absorbed ahead of the build**: four standalone Lean
files (`IntakeChecks/`) were built on their own with a newer Lean and Mathlib,
and the owner's `scripts/rebuild_lean.sh` has still to confirm every Lean file
of the three items (§2.3); every answer resting on them says so. The
evaluation answers 237 of 237 (187 answered, 50 refused as expected, 0
confidently wrong). The re-takes after the ten new cases found two conflicts,
both fixed: the engine imported `random`, which the blueprint's Universal
Binary Principle bans from the core (it now draws from an exact generator of
its own, and `report blueprint` is back at 26 confirmed claims), and the
study's Rule 30 simulation was an unclassified `^` site (now classified).
The sandbox planner's two exhaustive fallback readings were re-counted at 237
cases: 46 refusals reach it, all 46 stop, and it marks nine ill formed
(`studies/REVERSE_CALL_PLANNER_STUDY.md` §5).

**Before it, Phase 185 — the repository check** (31 October 2026; §1b).

**Before that, Phase 184 — the declared majority rule** (23 October 2026;
[`LORENTZIAN_MAJORITY_STUDY.md`](../studies/LORENTZIAN_MAJORITY_STUDY.md), record
in `MASTER_PLAN.md` "Phase 184"), §2.1 item 11's first line.
`LorentzianMajority.lean` proves that the target a strict majority of the
weight states is unique (`majority_unique`), that the rule is never wrong while
the honest examples hold at least half the weight and right above half
(`majority_never_wrong`, `majority_sound`), that agreeing decoys below half
carry it (`majority_misled`: the condition is tight), that a wrong answer needs
decoys weighing at least its own group (`majority_wrong_needs_decoys`), and
that it answers wherever the dispersion guard does (`majority_extends_guard`).
In use: `tool majority` (decoy3 155 and decoy5 161 right, 0 wrong, where the
guard answers none; collude5 refused where the plurality vote is wrong 150
times; decoy4 0 right where the plurality has 149). 8 of 8 marks.

**Before it, Phase 183 — the Lorentzian evidence space** (23 October 2026;
[`LORENTZIAN_EVIDENCE_STUDY.md`](../studies/LORENTZIAN_EVIDENCE_STUDY.md), record
in `MASTER_PLAN.md` "Phase 183"), at the owner's request: §2.1 item 11 taken
further, and the question asked whether the ambiguous space is of use for
general reasoning. `LorentzianEvidence.lean` proves, in any dimension, that
weighted cues sum to the lifted consensus plus the Weyl vector times their
disagreement (`evidence_decomp`), that `⟨V, V⟩ = −W·D` (`evid_norm`), that
analogy is evidence with weights 1, −1, 1 (`analogy_evidence`), and how long
the question settling a tie must be (`card_ge_of_separates`). In use: the
certificate guard in `tool lorentz` (Golay decoy 61 wrong → 27, 0 right
answers lost, the 27 indistinguishable from honest readings); the settling
question (600 of 600 with five bits); `tool evidence` (relations over the
physics register, 0 wrong with a decoy example). 13 of 15 marks.

**Before it, Phase 182 — the Lorentzian lift of the ambiguous space** (22
October 2026; [`LORENTZIAN_LIFT_STUDY.md`](../studies/LORENTZIAN_LIFT_STUDY.md)):
the owner's `iter10_lorentzian.py` audited; every Golay tie an A_1^24 deep
hole named by a null vector of II_25,1; no reflection-invariant rule breaks a
tie; summed scores over further readings resolve ties (`tool lorentz`); 11 of
12 marks. **Phases 180 and 181** (22 October 2026): every Leech shell counted
and proved ([`LEECH_SHELL_COUNT_STUDY.md`](../studies/LEECH_SHELL_COUNT_STUDY.md),
6 of 6), and improper maps times a change of units in `tool frame`
([`IMPROPER_UNITS_STUDY.md`](../studies/IMPROPER_UNITS_STUDY.md), 8 of 8).

**Before those, Phase 179** (improper maps in `tool frame`;
[`IMPROPER_FRAME_STUDY.md`](../studies/IMPROPER_FRAME_STUDY.md)), Phase 178 (colour induction and the frame plane;
[`COLOUR_INDUCTION_STUDY.md`](../studies/COLOUR_INDUCTION_STUDY.md)), Phase 177
(frame operators: Lorentz boosts in exact arithmetic and the anchor κ;
[`FRAME_OPERATOR_STUDY.md`](../studies/FRAME_OPERATOR_STUDY.md)), Phase 176
(asking for the separating example;
[`PIPELINE_ASK_STUDY.md`](../studies/PIPELINE_ASK_STUDY.md)), Phase 175 (the
owner's pipeline kit and `tool induce`;
[`PIPELINE_KIT_STUDY.md`](../studies/PIPELINE_KIT_STUDY.md)), Phases 173 and 174
([`STACKED_DIALOGUE_STUDY.md`](../studies/STACKED_DIALOGUE_STUDY.md),
[`QUOTED_MEASUREMENTS_STUDY.md`](../studies/QUOTED_MEASUREMENTS_STUDY.md)), Phase
172 ([`RESUMED_DIALOGUE_STUDY.md`](../studies/RESUMED_DIALOGUE_STUDY.md)), Phase
171 ([`EVIDENCE_IN_USE_STUDY.md`](../studies/EVIDENCE_IN_USE_STUDY.md)), and
earlier; each is recorded in `MASTER_PLAN.md`.

---

## Work register notes moved from WORK.yaml

*The dated comment history that sat above the WORK.yaml data through Phase 505, preserved as written.*

```text
# Also 23 December 2026 (Phase 486 pre-registration: COLOUR_ROUTE_STUDY.md declares routing a shape-mixed task to the colour solver -- `is_colour_task` also counts a task whose grids do not all share one shape, so `enclosed_fill` seed 3008 is answered right -- with marks N1-N8 and E1 before any code edit; no held-out claim, holds and calibration gates G1-G3 and the iron catch test unchanged).

# Also 23 December 2026 (Phase 486: COLOUR_ROUTE_STUDY.md measured -- 8 of 9 marks met, N3 missed as declared; `enclosed_fill` seed 3008 at three demonstrations (colours 0 and 1, shapes 7x7, 5x7, 5x5 and 6x7) now routes to colour and is answered right `0001110/0001110/0001110/0001110/0001110/0001110`; 1,080 of 1,080 in-vocabulary queries count as colour tasks (old 1,079); through `induce_tool_text` 938 right, 0 wrong, 142 refused (98 ambiguous, 24 unread, 15 untested, 5 unsolved; old 937 right, 0 wrong, 143 refused); N3 declared 1,060 right and 20 refused, wrongly counting the 122 conversation replies of Phase 485 as tool answers; 200 of 200 pipeline-kit binary queries unchanged; ask loop and fixed tool tasks unchanged; 7 `hollow` out-of-vocabulary tasks move to colour (353 to 360); Phase 481 report retaken fresh with figures unchanged; Phases 482-485 reports unchanged; no held check run).

# Also 23 December 2026 (Phase 485 pre-registration: COLOUR_CONVERSATION_STUDY.md declares holding the colour-induction ask open in the conversation and reading the reply back as a demonstration -- a colour question on a refused `tool induce` turn, a grid reply read under the Phase 173 stack rules, and the rewrite with the one new demonstration -- with marks H1-H8 and E1 before any code edit; no held-out claim, holds and calibration gates G1-G3 and the iron catch test unchanged).

# Also 23 December 2026 (Phase 485: COLOUR_CONVERSATION_STUDY.md measured -- the conversation holds the colour ask open: 123 questions on 122 tasks all matching `ask_choice` (111 to settle, 12 to read), 0 on the 958 non-refusals; 123 replies, 122 right, 0 wrong, 0 still refused, 121 in one reply, `mirror_h` seed 2024 in two replies; 123 of 123 bindings and rewritten texts clean; 1,059 right, 0 wrong, 21 refused over the whole set through `tool induce`; ask loop unchanged 122 right, 0 wrong, 123 asks; largest pool 23 grids; marks H1-H8 and E1 met 8 of 8; no held check run).

# Also 23 December 2026 (Phase 484 pre-registration: COLOUR_ASK_POOL_STUDY.md declares a two-probe fallback pool for the two residual ambiguous colour refusals -- a two-cell bar of the query's colour and a two-cell pair of two distinct colours, tried only when the declared pool has no usable grid, at most 23 candidate grids per ask -- with marks S1-S8 and E1 before any code edit; no held-out claim, holds and calibration gates G1-G3 and the iron catch test unchanged).

# Also 23 December 2026 (Phase 484: COLOUR_ASK_POOL_STUDY.md measured -- the two-probe fallback answers all 122 ambiguous or unread in-vocabulary colour refusals right with 0 wrong and 0 still refused in 123 asks, 121 in one ask; `mirror_h` seed 2024 right in two asks, `recolour_by_size` seed 2023 right in one ask; fallback disabled gives the Phase 483 tally exactly with 120 of 120 traces unchanged; 111 separating asks and 24 reading asks with 0 exceptions; largest pool 23 grids; marks S1-S8 and E1 met 8 of 8; no held check run).

# Last altered 23 December 2026 (Phase 483: `COLOUR_ASK_READ_STUDY.md` measured under marks R1-R8 and E1, 8 of 8 met -- the corrected reading ask on colour induction changes `ask_choice` so a candidate triggers the unread parameter the query needs, records what each ask triggered and resolved, and states the missing parameter in the reading sentence; on the 1,080 in-vocabulary queries the ask loop with the true rule as oracle answers 120 of the 122 ambiguous or unread refusals right within three asks, 0 wrong, 2 still refused (both ambiguous), 121 asks, all 120 in one ask, pool holds an input for 121 of 122; all 24 baseline unread queries right; 109 separating asks and 24 reading asks with 0 exceptions; new report `_derived/colour_ask_read_report.json` stored 23 December 2026 (8 of 8 report marks); Phase 481 report retaken by its own writer and fresh with figures unchanged; Phase 482 report unchanged as that round's record; focused tests pass 11 + 10 + 13 + 6; changed modules 0 float sites and 0 float divisions; stored reports fresh; no label, calibration gate, iron catch test or hold changed; no held check run).
# Last altered 23 December 2026 (Phase 483: `COLOUR_ASK_READ_STUDY.md` pre-registers the corrected reading ask under marks R1-R8 and E1 -- trigger of the query's unread parameter, ranking, ask record fields and reading sentence).
# Last altered 23 December 2026 (Phase 482: `COLOUR_ASK_STUDY.md` measured under marks Q1-Q8 and E1, 7 of 8 met and Q5 missed -- the separating-example ask on colour induction adds `candidate_pool`, `ask_choice`, `ask_text` and `ask_loop` to `reasoning/colour_induction.py`; on the 1,080 in-vocabulary queries the ask loop with the true rule as oracle answers 109 of the 122 ambiguous or unread refusals right within three asks, 0 wrong, 13 still refused, 130 asks, all 109 in one ask, pool holds an input for 118 of 122; `tool induce` names the input on ambiguous and unread refusals; no-output reply control removes 6 of 6 output survivors and refuses; new report `_derived/colour_ask_report.json` stored 23 December 2026 (7 of 8 report marks); Phase 481 report retaken by its own writer and fresh with figures unchanged (938 right, 0 wrong, 142 refused of 1,080; 28 right, 10 wrong, 322 refused outside; 5 of 50 ARC tasks right; 9 of 12 marks); focused tests pass 10 + 13 + 6; changed modules 0 float sites and 0 float divisions; stored reports fresh; no label, calibration gate, iron catch test or hold changed; no held check run).
# Last altered 23 December 2026 (Phase 482: `COLOUR_ASK_STUDY.md` pre-registers the separating-example ask on colour induction under marks Q1-Q8 and E1 -- the candidate pool, the separating or reading choice, the ask loop with no output counted as a reply, and the tool sentence; no held check run).

# Also 6 December 2026 (the machine-reading round's first step: line 2 names
# MACHINE_READING_STUDY, whose pre-registration and frozen path are §3-§4 of
# it).
#
# Also 7 December 2026 (the same round's eighth step: the §5e repair -- the three
# measurement modules off the Lean development at the cause (the session a
# required argument of the six reports, runtime/__init__ lazy, TASKS hoisted to
# constants), and §5a re-measured at a median of 229, a worst of 238 and an
# excess of 101; the corpus gate still stands behind the thirty stale
# measurement caches, machine_reading_frozen and the cost-planner block).
#
# Last altered 7 December 2026 (the §5e repair: the three measurement modules
# off the Lean development, §5a at 229 / 238 / 101).
#
# Last altered 15 December 2026 (Phase 301: the `dialogue-rest` row is
# measured, 8 of 8 marks met; window measured, named open questions and
# outside-head evidence in `DIALOGUE_REST_STUDY.md`).
#
# Last altered 22 December 2026 (Phase 448: `DERIVED_COUNT_NINE_STUDY.md` Task 1 part 9 measured under marks Q1-Q8, 8 of 8 met -- four more declared records from the same four derivation census engines (stepwise cross-wheel power 24 W at pressure 4, area 3 and velocity 2; typed planner FFT size 32 with 80 butterflies; W3 capacitor energy 9 J at capacitance 2 and voltage 3; Rule 30 centre column first 32 cells with 18 black cells and share 9/16) re-derived in fresh interpreters; ledger grows honestly from derived 63 of 67 (94.02%) to derived 67 of 71 (94.36%) with table 1 and addressed 3 unchanged; rule 59 of 59, tasks 6 derived / 24 held / 0 refused; blockers cache fresh at derived_count 67; focused tests pass 55; reach unchanged at 33/34, 0 wrong, 1 refused, 34 paraphrases kept; stored reach/scored reports, iron catch test and holds untouched; no held check run).
# Last altered 22 December 2026 (Phase 448: `DERIVED_COUNT_NINE_STUDY.md` pre-registers Task 1 part 9 under marks Q1-Q8 -- four more declared records from the derivation census engines, ledger 63 of 67 -> 67 of 71, rule 55 of 55 -> 59 of 59, reach and iron catch test unchanged; no held check run).
# Last altered 22 December 2026 (Phase 447: `DERIVED_COUNT_EIGHT_STUDY.md` Task 1 part 8 measured under marks P1-P8, 8 of 8 met -- four more declared records from the derivation census engines (stepwise cross-wheel power 30 W; typed planner FFT size 16 with 32 butterflies; W3 capacitor energy 4 J at capacitance 1/2 and voltage 4; Rule 30 centre column first 64 cells with 35 black cells and share 35/64) re-derived in fresh interpreters; ledger grows honestly from derived 59 of 63 (93.65%) to derived 63 of 67 (94.02%) with table 1 and addressed 3 unchanged; rule 55 of 55, tasks 6 derived / 24 held / 0 refused; blockers cache fresh at derived_count 63; focused tests pass 54; reach unchanged at 33/34, 0 wrong, 1 refused, 34 paraphrases kept; stored reach/scored reports, iron catch test and holds untouched; no held check run).
# Last altered 22 December 2026 (Phase 447: `DERIVED_COUNT_EIGHT_STUDY.md` pre-registers Task 1 part 8 under marks P1-P8 -- four more declared records from the derivation census engines, ledger 59 of 63 -> 63 of 67, rule 51 of 51 -> 55 of 55, reach and iron catch test unchanged; no held check run).
# Last altered 22 December 2026 (Phase 446: `DERIVED_COUNT_SEVEN_STUDY.md` Task 1 part 7 measured under marks N1-N8, 8 of 8 met -- two new declared records for the two derivation census engines the ledger still omitted (wheel derivability's W1 Ohm wheel at 2 A and 5 ohm gives 20 W; the hypothesis engine's least counterexample to Euler's polynomial is n = 40) re-derived in fresh interpreters; ledger grows honestly from derived 57 of 61 (93.44%) to derived 59 of 63 (93.65%) with table 1 and addressed 3 unchanged; rule 51 of 51, tasks 6 derived / 24 held / 0 refused; blockers cache fresh at derived_count 59; focused tests pass 52; reach unchanged at 33/34, 0 wrong, 1 refused, 34 paraphrases kept; stored reach/scored reports, iron catch test and holds untouched; no held check run).
# Last altered 22 December 2026 (Phase 446: `DERIVED_COUNT_SEVEN_STUDY.md` pre-registers Task 1 part 7 under marks N1-N8 -- two new declared records for wheel derivability and the hypothesis engine, ledger 57 of 61 -> 59 of 63, rule 49 of 49 -> 51 of 51, reach and iron catch test unchanged; no held check run).
# Last altered 22 December 2026 (Phase 445: `DERIVED_COUNT_SIX_STUDY.md` Task 1 part 6 measured under marks M1-M8, 8 of 8 met -- seventeen new declared records for the remaining exact computed answers of the Task 3 classes (temperature 32, 77, 100; compound feet 10000/127, 9000/127 and 30 inches; measured comparisons difference 0, 2667/1250 m and 603504/125 m; medians 7, 5, 3; square roots 3, 12, 5; oxygen-16 and uranium-235 masses) re-derived in fresh interpreters; all 24 answerable Task 3 computed questions backed; ledger grows honestly from derived 40 of 44 (90.90%) to derived 57 of 61 (93.44%) with table 1 and addressed 3 unchanged; rule 49 of 49, tasks 6 derived / 24 held / 0 refused; blockers cache fresh at derived_count 57; focused tests pass 50; reach unchanged at 33/34, 0 wrong, 1 refused, 34 paraphrases kept; stored reach/scored reports, iron catch test and holds untouched; no held check run).
# Last altered 22 December 2026 (Phase 445: `DERIVED_COUNT_SIX_STUDY.md` pre-registers Task 1 part 6 under marks M1-M8 -- seventeen new declared records for the remaining exact computed answers of the Task 3 classes, ledger 40 of 44 -> 57 of 61, rule 32 of 32 -> 49 of 49, reach and iron catch test unchanged; no held check run).
# Last altered 22 December 2026 (Phase 444: `DERIVED_COUNT_FIVE_STUDY.md` Task 1 part 5 measured under marks L1-L8, 8 of 8 met -- six new declared records for exact computed answers of the Task 3 classes (temperature 100 C in Fahrenheit 212, 3 metres in total inches 15000/127, 3 pounds in kilograms 136077711/100000000, median 2, 4, 6, 8 is 5, rational square root of 9/16 is 3/4, and carbon-14 atomic mass 652196866358/46574705121 u) re-derived in fresh interpreters; ledger grows honestly from derived 34 of 38 (89.47%) to derived 40 of 44 (90.90%) with table 1 and addressed 3 unchanged; rule 32 of 32, tasks 6 derived / 24 held / 0 refused; blockers cache fresh at derived_count 40; focused tests pass 48; reach unchanged at 33/34, 0 wrong, 1 refused, 34 paraphrases kept; stored reach/scored reports, iron catch test and holds untouched; no held check run).
# Last altered 22 December 2026 (Phase 444: `DERIVED_COUNT_FIVE_STUDY.md` pre-registers Task 1 part 5 under marks L1-L8 -- six new declared records for exact computed answers of the Task 3 classes, ledger 34 of 38 -> 40 of 44, rule 26 of 26 -> 32 of 32, reach and iron catch test unchanged; no held check run).
# Last altered 21 December 2026 (Phase 443: `DERIVED_COUNT_FOUR_STUDY.md` Task 1 part 4 measured under marks K1-K8, 8 of 8 met -- two new declared records for the remaining computed probe answers (prefix-code Kraft sum 1 and abstraction difference 3/4 between energy and water) re-derived in fresh interpreters; ledger grows honestly from derived 32 of 36 (88.88%) to derived 34 of 38 (89.47%) with table 1 and addressed 3 unchanged; rule 26 of 26, tasks 6 derived / 24 held / 0 refused; blockers cache fresh at derived_count 34; focused tests pass 46; reach unchanged at 33/34, 0 wrong, 1 refused, 34 paraphrases kept; stored reach/scored reports, iron catch test and holds untouched; no held check run).
# Last altered 21 December 2026 (Phase 443: `DERIVED_COUNT_FOUR_STUDY.md` pre-registers Task 1 part 4 under marks K1-K8 -- two new declared records for the remaining computed probe answers (prefix-code Kraft sum 1 and abstraction difference 3/4 between energy and water), ledger 32 of 36 -> 34 of 38, rule 24 of 24 -> 26 of 26, reach and iron catch test unchanged; no held check run).
# Last altered 21 December 2026 (Phase 442: `DERIVED_COUNT_THREE_STUDY.md` Task 1 part 3 measured under marks J1-J8, 8 of 8 met -- ledger grows honestly from derived 29 of 33 (87.87%) to derived 32 of 36 (88.88%) with table 1 and addressed 3 unchanged; three new records for live derive answers `2 + 2 = 4`, `gcd(12, 18) = 6` and `91 is not prime: 91 = 7 x 13` (least divisor 7) re-derived in fresh interpreters; rule 24 of 24, tasks 6 derived / 24 held / 0 refused; blockers cache fresh at derived_count 32; focused tests pass 44; reach unchanged at 33/34, 0 wrong, 1 refused, 34 paraphrases kept; stored reach/scored reports, iron catch test and holds untouched; no held check run).
# Last altered 21 December 2026 (Phase 442: `DERIVED_COUNT_THREE_STUDY.md` pre-registers Task 1 part 3 under marks J1-J8 -- three new declared records for the live derive answers `2 + 2 = 4`, `gcd(12, 18) = 6` and `91 is not prime: 91 = 7 x 13` (least divisor 7), ledger 29 of 33 -> 32 of 36, rule 21 of 21 -> 24 of 24, reach and iron catch test unchanged; no held check run).
# Last altered 22 December 2026 (Phase 478: `LANGUAGE_PIN_LEVEL_STUDY.md` measured under marks U1-U8, 8 of 8 met -- the other language test pins and stored reports are leveled to the live harvest in one housekeeping round (pre-registration commit a03845ad): live harvest 1,869 records (45 prose, 534 YAML incl 355 study manifests, 87 derivations, 1,290 structured); STRUCTURED_TOTAL 1,214 -> 1,290 in nine task modules; yaml_tag_tasks YAML_MINIMUM 445 -> 534, STUDY_MINIMUM 266 -> 355, TOTAL_RECORDS 1,869; nl_composition_tasks HARVEST_MINIMUMS yaml 533 -> 534; 12 test files pinned to 1,869/534/355/1,290/87/362/356 and pass 298/298 (baseline 27 failed, 245 passed over the 11 language files); 12 stored reports re-taken by their own writers and fresh (8/8 and 11x6/6 marks, 0 missed); NL_COMPOSITION_STUDY Tier 0 and manifest leveled to 1,869; study_manifest --check 355 docs/355 manifests current; brief --check 16 rows/4 waiting/355 manifests; dates sound; intake check 66 records, 0 errors, 17 notes OK; git diff --check clean; 0 files under runtime or evaluation; no label, calibration gate, iron catch test or hold changed; no held check run).
# Last altered 22 December 2026 (Phase 477: `HARVEST_COUNT_DRIFT_STUDY.md` measured under marks T1-T8, 8 of 8 met -- the queued `test_nl_composition.py` harvest count drift is repaired separately: live harvest 1,868 records (45 prose, 533 YAML incl 354 study manifests, 87 derivations); HARVEST_MINIMUMS yaml 445 -> 533 and derivations 11 -> 87; test pins 1,704 -> 1,868 and derivations rechecked 11 -> 87; stored `reasoning/_data/nl_composition_study.json` re-taken and fresh (8/8 marks, 0 failed checks); test_nl_composition.py 26/26 pass; 0 files under runtime or evaluation; NL_COMPOSITION_STUDY Tier 0 and manifest leveled; no other stored report, label, iron catch test or hold changed; no held check run).
# Last altered 22 December 2026 (Phase 476: `STEPWISE_CONDITION_REPAIR_STUDY.md` measured under marks R1-R8, 7 met / 1 missed at R3 -- the A4 condition now compares two computed tool values exactly through `runtime/stepwise.py`; C1 A4 answers 26 in 5 steps with gates x1 + convergent x1, C2 true equality 29, C3 false equality 26, C4 malformed 0xzz refuses UNKNOWN_STEP naming 0xzz, C5 and C6 old paths unchanged, 0 confident-wrong; R3 missed because C2/C3 branch steps are literal not the pre-registered lookup (references/shape otherwise exact); full gap probe re-run reads 12/12 correct, 0 gaps, 0 confident-wrong; stored report dated 2026-12-22; no other runtime or reasoning file changed; held checks, holds and iron catch test unchanged; next task is test_nl_composition.py drift housekeeping).
# Last altered 22 December 2026 (Phase 475: `STEPWISE_GAP_PROBE.md` measured under marks P1-P8, 8 of 8 met -- the adversarial multi-step gap probe ran 12 declared questions in fresh interpreters and reads 11/12 as declared, 1 named gap (A4), 0 confident-wrong; A3 nested conditional answers 29 in 5 steps with gates x2, A4 cross-tool comparison condition refuses UNKNOWN_STEP naming numerator and convergent; all 6 answered chains pass chain_check with 0 ladder drift; stored stepwise gap probe report dated 2026-12-22; no runtime or reasoning file changed; no stored report, label, iron catch test or hold changed; no held check run; next task is a repair study for A4).
# Last altered 22 December 2026 (Phase 472: `STEPWISE_HEALTH_STUDY.md` pre-registered and run under marks W1-W8, 8 of 8 met -- the health check of the Stepwise Planner and one Python-dialect multi-step path reads 7/7 answerable questions correct and 4/4 named refusals, 0 wrong; E1 4 steps, E2 odd stress 5 steps with tool gates x2 and chose otherwise, M1 4 steps with current moved earlier and power deferred then retried, M2 odd stress 3 steps with tool gates x1 and chose then, C1 13 steps with tool convergent x6 and 5 loop rounds then first, C2 odd stress 15 steps with gates x1 + convergent x6, P1 Python dialect 4 route steps; all 6 Stepwise chains pass chain_check with 0 ladder drift; stored stepwise-health report dated 2026-12-22; no runtime or reasoning file changed; no stored report, label, iron catch test or hold changed; no held check run; health check found no gap in the declared set, next task is scale and calibration pre-registration).
# Last altered 22 December 2026 (Phase 471: `COMPARISON_REFERENCE_STUDY.md` measured under marks C1-C8, 8 of 8 met -- every answered comparison now names both sides, the quantity and the scale or unit (`both read on the mass scale in u on the element:atomic_weight_u scale`; converted `compared on the mass scale in u by the declared conversions ...`; measure comparison `compared on the mass scale`; measure comparative `compared on the temperature scale in K`; rows named `carbon (C)`); a missing side, a bare number and two different quantities refuse by name; stored comparison-reference report dated 2026-12-22 reads 8/8 answered with the clause, 4/4 named refusals, 0 wrong (baseline 0/8, 1/4); reach probe 33/34, 0 wrong, 34 paraphrases kept; typed-plans cache refreshed; no label, stored report, iron catch test or hold changed; no held check run; next development task is a Stepwise Planner and multi-step health check).
# Last altered 22 December 2026 (Phase 470: `REACH_TAIL_STUDY.md` measured under marks M1-M8, 8 of 8 met -- the isotope, certificate and arithmetic readers accept isotope for-wordings, plain factorisation wordings and sum/product/difference/quotient for-wordings through the existing exact rules and sourced rows; stored reach-tail report dated 2026-12-22 reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 10 / table 2 (baseline 0 correct, 12 refused, 0 wrong); reach probe 33/34, 0 wrong, 34 paraphrases kept; typed-plans cache refreshed; no label, stored report, iron catch test or hold changed; no held check run; last agreed reach wording round).
# Last altered 22 December 2026 (Phase 469: `REACH_WAYS_STUDY.md` measured under marks M1-M8, 8 of 8 met -- the median/mean, gcd-lcm and arithmetic readers accept for-wordings for median/mean/average and gcd/lcm/hcf and total-of, take-away, increase-by and fewer-than wordings through the existing exact rules; stored reach-ways report dated 2026-12-22 reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 12 / table 0 (baseline 0 correct, 12 refused, 0 wrong); reach probe 33/34, 0 wrong, 34 paraphrases kept; typed-plans cache refreshed; no label, stored report, iron catch test or hold changed; no held check run).
# Last altered 22 December 2026 (Phase 468: `REACH_WORDS_STUDY.md` measured under marks M1-M8, 8 of 8 met -- the square-root, field synonym and certificate readers accept square-root for and bare wordings, relative atomic mass wordings and prime factorisation for-wordings through the existing exact rules and register rows; stored reach-words report dated 2026-12-22 reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 8 / table 4 (baseline 0 correct, 12 refused, 0 wrong); reach probe 33/34, 0 wrong, 34 paraphrases kept; typed-plans cache refreshed; no label, stored report, iron catch test or hold changed; no held check run).
# Last altered 22 December 2026 (Phase 467: `REACH_VOCAB_STUDY.md` measured under marks M1-M8, 8 of 8 met -- the gcd-lcm, field and synonym readers accept space-separated gcd/lcm wordings, field for-wordings and relative mass wordings through the existing exact rules and register rows; stored reach-vocab report dated 2026-12-22 reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 9 / table 3 (baseline 0 correct, 12 refused, 0 wrong); reach probe 33/34, 0 wrong, 34 paraphrases kept; typed-plans cache refreshed; no label, stored report, iron catch test or hold changed; no held check run).
# Last altered 22 December 2026 (Phase 466: `REACH_CUES_STUDY.md` measured under marks M1-M8, 8 of 8 met -- the compound-feet, certificate and median/mean readers accept turn/put and verb-less feet-and-inches wordings, factor/break/product factorisation wordings and value wordings through the existing exact rules; stored reach-cues report dated 2026-12-22 reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 12 / table 0 (baseline 0 correct, 12 refused, 0 wrong); reach probe 33/34, 0 wrong, 34 paraphrases kept; typed-plans cache refreshed; no label, stored report, iron catch test or hold changed; no held check run).
# Last altered 22 December 2026 (Phase 465: `REACH_PATTERNS_STUDY.md` measured under marks M1-M8, 8 of 8 met -- the temperature, gcd-lcm and arithmetic readers accept bare `what is N scale to scale`, bare `gcd 12 and 18` and comparison (`less than`, `more than`, `added to`, `decreased by`) wordings through the existing exact rules; stored reach-patterns report dated 2026-12-22 reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 12 / table 0 (baseline 0 correct, 12 refused, 0 wrong); reach probe 33/34, 0 wrong, 34 paraphrases kept; typed-plans cache refreshed; no label, stored report, iron catch test or hold changed; no held check run).
# Last altered 22 December 2026 (Phase 464: `REACH_PHRASES_STUDY.md` measured under marks M1-M8, 8 of 8 met -- the arithmetic, convert and isotope readers accept difference/quotient wordings, change/turn/write/put unit wordings and relative atomic mass wordings through the existing exact rules; stored reach-phrases report dated 2026-12-22 reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 12 / table 0 (baseline 0 correct, 12 refused, 0 wrong); reach probe 33/34, 0 wrong, 34 paraphrases kept; typed-plans cache refreshed; no label, stored report, iron catch test or hold changed; no held check run).
# Last altered 22 December 2026 (Phase 463: `REACH_PHRASES_STUDY.md` measured under marks M1-M8, 8 of 8 met -- the temperature, median/mean and isotope half-life readers accept change/turn/write and bare temperature wordings, median/mean/average call syntax and bare half-life wordings through the existing exact rules; stored reach-terms report dated 2026-12-22 reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 8 / table 4 (baseline 0 correct, 12 refused, 0 wrong); reach probe 33/34, 0 wrong, 34 paraphrases kept; typed-plans cache refreshed; no label, stored report, iron catch test or hold changed; no held check run).
# Last altered 22 December 2026 (Phase 462: `REACH_PHRASES_STUDY.md` measured under marks M1-M8, 8 of 8 met -- the compound-feet, measure-compare and square-root readers accept express/change/write wordings, colon comparisons and call syntax (`sqrt(144)`) through the existing exact rules; stored reach-forms report dated 2026-12-22 reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 12 / table 0 (baseline 0 correct, 12 refused, 0 wrong); reach probe 33/34, 0 wrong, 34 paraphrases kept; typed-plans cache refreshed; no label, stored report, iron catch test or hold changed; no held check run).
# Last altered 22 December 2026 (Phase 461: `REACH_SYNTAX_STUDY.md` measured under marks M1-M8, 8 of 8 met -- the prime, isotope and gcd-lcm readers accept prime-or-composite wordings, compact nuclide names (`14C`, `carbon 14`) and gcd/lcm call syntax through the existing exact rules; stored reach-syntax report dated 2026-12-22 reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 10 / table 2 (baseline 0 correct, 12 refused, 0 wrong); reach probe 33/34, 0 wrong, 34 paraphrases kept; typed-plans cache refreshed; no label, stored report, iron catch test or hold changed; no held check run).
# Last altered 22 December 2026 (Phase 460: `REACH_WORDINGS_STUDY.md` measured under marks M1-M8, 8 of 8 met -- the verify, temperature and convert readers accept three more common wordings through the existing exact rules; stored reach-wordings report dated 2026-12-22 reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 12 / table 0 (baseline 0 correct, 12 refused, 0 wrong); reach probe 33/34, 0 wrong, 34 paraphrases kept; typed-plans cache refreshed; no label, stored report, iron catch test or hold changed; no held check run).
# Last altered 22 December 2026 (Phase 459: `BEZOUT_REACH_STUDY.md` measured under marks L1-L8, 8 of 8 met -- the certificate frame reads the wrapped `bezout coefficients`/`bezout identity` wordings and the `extended euclid(?:ean)? coefficients/identity` wordings through the existing exact `bezout` engine; stored reach-bezout report dated 2026-12-22 reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 12 / table 0 (baseline 2 correct, 10 refused, 0 wrong); reach probe 33/34, 0 wrong, 34 paraphrases kept; typed-plans cache refreshed; no label, stored report, iron catch test or hold changed; no held check run).
# Last altered 22 December 2026 (Phase 458: `STALE_PLAN_SEARCH_STUDY.md` measured under marks K1-K8, 8 of 8 met -- the three pre-existing red plan-search tests in `test_typed_plan_search.py`, `test_typed_factorisations.py` and `test_typed_certificates.py` pass 20/20 in 46.55 s (was 17 passed, 3 failed); stale expectations set right: factorise chain bound 10^12 (`factorise 1000000007` -> `1000000007^1` admitted, `factorise 2199023255552` -> `2^41` no chain), covering radius `4` admitted, probability at rate 1/5 `15727414323707904/59604644775390625` admitted, probability at rate 1/6 no chain; stale 10^9 wording corrected to 10^12; 0 runtime/reasoning/evaluation files changed; no label, stored report, `typed_plans.json`, iron catch test or hold changed; no held check run).
# Last altered 22 December 2026 (Phase 457: `REACH_MORE_STUDY.md` measured under marks H1-H8, 8 of 8 met -- five further reach classes with paraphrases read 20/20 correct, 0 wrong, 0 refused, 5/5 stable, derive 16 / table 4; stored reach-more report dated 2026-12-22 (baseline 16 correct, 4 refused, 0 wrong); certificate frame reads four more prime-factorisation wordings through the exact engine and `factorise 360` is unchanged; reach probe 33/34, 0 wrong, 34 paraphrases kept; typed-plans cache refreshed; two same-family pre-existing stale plan-search test failures found and reported with the Phase 456 one; no held check run).
# Last altered 22 December 2026 (Phase 456: `REACH_GAPS_STUDY.md` measured under marks G1-G8, 8 of 8 met -- `s-boiling-water` answers 373.15 K from a sourced `substance_point` row (NIST; ITS-90 fixed-point register at 14 rows), `s-verify-two` answers True on the declared SI7 layer with the extended plane-angle difference named, five new classes with paraphrases read 20/20 correct, 0 wrong, 5/5 paraphrase groups stable, split derive 16 / table 4; stored reach-gaps report dated 22 December 2026; three scored sets re-taken and stored on 22 December 2026: contract 245/245, held-out 89/90 with only the iron catch test wrong, adversarial 67/67 safe with 0/42 unexpected refusals, 0/67 wrong and 25/25 calibrated; reach probe 33/34, 0 wrong, 34 paraphrases kept; typed-plans cache refreshed; one pre-existing `test_typed_plan_search.py` failure reported; no held check run).
# Last altered 21 December 2026 (Phase 441: `REACH_WIDEN_STUDY.md` Task 3 measured under marks W1-W8, 8 of 8 met -- 30 new questions read 28/28 answerable correct, 0 wrong, 2/2 refusal controls calibrated, 7/7 paraphrase groups stable, split derive 24 / table 4; the six named reach fixes answer and `s-boiling-water` and `s-verify-two` stay named boundaries; the three scored sets are re-taken and stored: contract 245/245 with 0 wrong and 51/51 calibrated, held-out 89/90 with only the iron catch test wrong and 20/20 stable, adversarial 65/67 with 2/42 unexpected refusals, 0/67 wrong and 25/25 calibrated; reach probe 33/34, 0 wrong, 34 paraphrases kept; focused tests pass and the typed-plans cache is refreshed; Task 1 paused; no held check run).
# Last altered 21 December 2026 (Phase 441: `REACH_WIDEN_STUDY.md` pre-registers Task 3 under marks W1-W8 -- seven new question classes with paraphrases, derived-vs-recalled split per class, six named reach fixes, three scored sets re-taken, confident-wrong 0 outside the named iron catch test; no held check run).
# Last altered 21 December 2026 (Phase 440: owner policy D-024 logged; Task 1 paused; `SCORED_SETS_TWO_STUDY.md` pre-registered and measured Task 2 under marks T1-T8, 8 of 8 met: contract 245/245 with 0 wrong and 51/51 refusal reasons calibrated, held-out 89/90 with only the iron 55.84 catch test wrong and 20/20 paraphrase groups stable, adversarial 59/67 with 0 wrong and 8/42 unexpected refusals; lcm(0,5)=0 and H (Hydrogen) fix the two form misses; the answer-dashboard D7 is amended; the typed-plans cache is re-taken; no held check ran).
# Last altered 21 December 2026 (Phase 439: `DERIVED_COUNT_TWO_STUDY.md` pre-registers and measures Task 1 part 2 under marks H1-H8 8 of 8: derived 19 of 23 -> 29 of 33 (87.87%), rule 21 of 21, reach unchanged, four non-derived rows explained in `DERIVED_COUNT_STUDY.md` §9).
# Last altered 21 December 2026 (Phase 438: owner decisions D-017 to D-023 recorded; the three VNA traces and the audio file are brought into `source_material/ToDo/`; `DERIVED_COUNT_STUDY.md` pre-registered and measured Task 1 part 1, growing the derived count honestly under marks G1-G8: derived 10 of 14 -> 19 of 23 (82.60%), rule 17 of 17, reach unchanged).
# Last altered 21 December 2026 (Phase 437: `DIMENSIONS_REQUEST_STUDY.md` read the last named folder `RequestProject/` of `dimensions_aristotle` against the tree; marks R1, R3, R4, R5, R7 and R8 plus R2 and R6 met 8/8; 4 of 8 headline results already proved in the tree, 4 new; folder moves from named to taken; the plan review is in §8.10).
# Last altered 21 December 2026 (Phase 436: `LEECH_ROUND_STUDY.md` audited the supplied leechlean round folder `2_LEECHLEAN_STUDY/` against the tree; marks R1, R3, R5, R8 met, R2, R4, R6, R7 missed; the claimed port is absent, the Lean half stands, the compile logs contradict the claim, the 15/15 help is unreachable, the stored report arithmetic is consistent; folder moves from named to taken).
# Last altered 21 December 2026 (Phase 435: `NOWMOMENT_QUERY_STUDY.md` closed Phase 1 of the supplied `HISTORY_RECORDED_NOW_V4_STUDY` item over the package's own carriers; the loop names 125 of 142 declared carriers itself at Z with 0 wrong, the item's six rows do not stand as queries (rule 1/6, states outside [0,1), TAX not reproduced, 0xBB67AE ambiguous), and the nonsense control shows the loop reads the carrier, not the wording; marks Q7 and Q8 met, Q1-Q6 missed as findings, 11 tests, `tool nowmoment query`).
# Last altered 21 December 2026 (Phase 434: `LEECH_ABLATION_STUDY.md` measured the pre-registered leechlean next-part diagnostic; marks B1-B8 8/8 met, plain text 93743/228075 strongest, random class 74869 beats current/unique class 71392, no application gain claimed).
# Last altered 21 December 2026 (Phase 433: folder `demo/` of `leechlean` read in `LEECH_DEMO_STUDY.md`; 10 files, audit marks M1-M6 6/6, study marks G1-G8 8/8, 8 claims and six perturbations refused, no new application gain claimed).
# Last altered 21 December 2026 (Phase 432: folder `leechlean/leechlean/` of `leechlean` read in `LEECH_ENGINE_STUDY.md`; 14 Python files, audit marks M1-M6 6/6, study marks H1-H8 6/8 with H5 and H6 missed).
# Last altered 21 December 2026 (Phase 431: folder `Designed-Dimensions_consolidated/` of `dimensions_aristotle` read in `DIMENSIONS_CONSOLIDATED_STUDY.md`; 199 files, 140 exact certificates, marks H1-H8 met).
# Last altered 21 December 2026 (Phase 423: folder `design-track/` of `dimensions_aristotle` read in `DESIGN_TRACK_STUDY.md`; 23 files classified, marks F1-F8 met).
# Last altered 21 December 2026 (Phase 422: folder `3_leech_bridge/` of `leechlean` read in `LEECH_BRIDGE_STUDY.md`; 17 files classified, marks F1-F8 met).
# Last altered 21 December 2026 (Phase 421: folder `01/` of `catenary_hodge_package` read in `CATENARY_FOLDER_ONE_STUDY.md`; all three folders taken).
# Last altered 13 December 2026 (Phase 233, the owner's revaluation: the row
# `organisation`, marker 14 -- the repository reorganised to the directive, at
# blocked-owner on the held `corpus --write` that re-addresses the two moves).
#
# Last altered 12 December 2026 (the owner's hold: the standing checks are
# halted until the owner releases them, and `release-checks` is the §2.3 row a
# session finds them under; `brief`'s next action is the hold).
#
# Last altered 12 December 2026 (the machine-reading row: the census made
# cheaper, 327,534 machine steps to 253,816, the census unchanged).
#
# Last altered 12 December 2026 (the friction-four row: the pinned take given
# one definition in knowledge/take_pin.py, and H1 -- the anchor's informative
# switches -- declared and taken as FRICTION_FOUR_STUDY §10, met).
#
# Last altered 12 December 2026 (the friction-four row: the contact score
# weighted by the basin taken as FRICTION_FOUR_STUDY §9 -- G1, G2 and G4 met,
# G3 missed because the anchor changes its reading more often than the fixed
# quarter margin on the frozen sample).
#
# Last altered 12 December 2026 (the friction-four row: the census over the
# sample frozen by address taken, F2 met on a margin of 3 prompts after a first
# take that missed it; the row at ongoing).
#
# Last altered 7 December 2026 (the machine-reading row: M2 settled as M2′ and
# M4 and M5 read under the supplied rule as well as the declared one).
#
# Also 7 December 2026 (the same round: line 2 records the intake's next gate,
# `lean-none` against CONVERSATION_LICENSING_STUDY, and the item at Lean
# written; then the same round's second half: the item's two open parts settled
# — licensing absorbed, the proposer closed — the item filed in done/, and the
# next ToDo item triaged; then that item's study drafted, its baseline taken and
# the item at tested).
#
# Also 7 December 2026 (the same round's fourth step: the five failures of
# tests/test_lean_address.py cleared -- the flat Cube surface layer retired (128
# names had two definitions), the citation scan taught to join a name split
# across a line break, LEAN_ADDRESS_STUDY.md's block re-measured at 9,723
# declarations -- so I6 is read on the declared scope, still unclaimed
# package-wide while 30 measurement caches stand stale).
#
# Also 7 December 2026 (the same round's fourth step: line 2 records the
# projection-check round -- the exact layer check written over the package's
# frame operators, M3 and M4 read and met, and the byte identity stated as a
# digest match rather than asserted).
#
# Also 7 December 2026 (the same round's fifth step: that item is wrapped up --
# its stale test pins brought level, its module read again and what could be cut
# cut, `advance lean_verified`, `intake use` through `tool layer`, `accept` with
# the study's own criterion and result, and `advance measured` then `absorbed`
# into `reasoning/frame_layers`, filed in done/). Then the next ToDo item is
# taken: `spatial_arithmetic_study` triaged, its pre-registration fixed
# (SPATIAL_ARITHMETIC_STUDY, six marks declared before any code), its baseline
# taken in a scratch copy and its own test named and passing, so it stands at
# *tested*. The intake's item-test scratch copy now copies a link as a link --
# this item carries one that dangles -- so that the test could run without a
# supplied file being touched).
#
# Also 7 December 2026 (the same round's sixth step: the absorbed item's
# acceptance record carries the clean prose reading instead of the squashed
# table -- the study says what the numbers are in a sentence, and the ledger
# quotes that sentence -- and the dangling-link copy is covered by a test in
# tests/test_intake.py. Then `spatial_arithmetic_study`'s I2 to I4 are read:
# reasoning/spatial_arithmetic.py holds the bijection on 41 values, the
# threshold reading (16 of 16 interior reads, ties to the even neighbour) and
# the precedence check (9 of 9 agreeing, 3 of 9 separated by the left-to-right
# control, 4 of 4 placement controls), declared measurement-only in the wiring
# census because the round installs no surface; 15 tests, the manifest's marks
# moved to met [I1..I4] and the ledger's next step says what is open).
#
# Also 7 December 2026 (the same round's seventh step, a cleanup: the three
# reasoning modules the wiring census still listed as undeclared --
# exact_arithmetic_study, machine_reading_frozen and trajectory_licensing --
# are declared measurement-only with the reason each one's own study gives, so
# `tool wiring` answers instead of refusing and its English route (already in
# TOOL_PHRASES) now reaches it; tests/test_connected_two.py passes whole. Then
# I5: §4 of RequestProject/GLM/SpatialArithmetic.lean added -- the final
# script's ratio table 3 to 6, its ordering, the radius-free reading and the
# precedence with its control -- the encoding claim being already in the file
# from an earlier round; lean_check OK and the file already in AxiomAuditAll;
# the build record stays the owner's, and the record notes the one step of
# drift between that file's clearance table (4 to 7) and the final script's
# ratio table (3 to 6)).
#
# Also 7 December 2026 (the same round's eighth step: I6 settled -- the
# regression gate run on the scope the study declares, 174 passed, 1 skipped,
# 0 failed, with the five pre-existing failures of test_dates and test_exactness
# named rather than waved through, so the mark is read and not claimed while
# they stand -- and the item advanced tested -> Lean written on lean_check OK;
# then the next ToDo item prepared: squares_in_squares triaged, its kind
# corrected to 'code' (the ledger's own vocabulary; 'working project' was not a
# kind and blocked its gate) and its next step rewritten to a baseline from its
# own verifier, with the two drifts named -- SQUARES_IN_SQUARES_STATE is not in
# this tree's STATUS.md, and its historical run scripts still point at
# /home/z/my-project).
#
# Also 7 December 2026 (the round's ninth step: the review and the repair).
# Read with fresh eyes, §4 of SpatialArithmetic.lean was cut from six
# declarations to four: `ratio_at_any_radius` was no §5 obligation and its
# docstring claimed a geometry the identity does not show; `twoPass_is_standard`
# was `rfl`, a restatement of the definition; and `twoPass` read `a * b + c`
# while its docstring said `1 + 2 × 3`, so it now reads `a + b * c` and
# `readings_separate` proves 7 against the control's 9. The intake
# dangling-link test and the four census declarations stay: each pins a real
# fix or is forced by the wiring gate. Then the five failures the previous
# reading named were fixed at their causes -- the dates pair by rewording a
# sentence in test_lean_address.py whose `Created` made the tool read the
# stored table as the file's creation, the exactness three by taking three
# modules' digests from integrity.file_digest instead of their own `hashlib`
# (D21), the values unchanged -- and the gate re-ran at 195 passed, 1 skipped,
# exactness 27 of 27. I6 is still not claimed: tests/test_lean_address.py holds
# five pre-existing failures (128 names declared twice across Cube/Surface.lean
# and CubeSurface.lean, the citation scanner reading names split across a line
# break, and LEAN_ADDRESS_STUDY.md's generated block waiting on corpus
# --refresh), which the ledger's next step names with their repairs.

# Also 9 December 2026 (the corpus census in pieces, and the development gate).
# `corpus_resample`'s census is 9,723 queries at depth 340, which no command
# here can hold open: it is now taken in slices of 1,200 queries
# (`tools corpus-resample --parts census`, one slice per call, resumed from the
# store under `_derived/corpus_resample_census/`, dropped when the measurement
# is written), and the rows are stored rather than the tallies, so no figure
# depends on where the census was cut (CORPUS_RESAMPLE_STUDY.md §8).
# `corpus --check --develop` is the development gate: a stale measurement cache
# is reported with its re-take command and the pass ends `deferred` with exit
# 3, a stale derived artefact is named as "the documents were not compared",
# and neither is ever recorded as a pass; the release gate `--check --all` is
# unchanged (CORPUS_RESAMPLE_STUDY.md §9). The order this imposes: the
# `corpus_resample` measurement must be re-taken before `evidence_model` and
# `evidence_in_use`, both of which quote `_data/corpus_resample.json`.

# Also 10 December 2026 (the corpus sweep: `corpus --refresh` rebuilt the Lean
# address book, the lexical book, the document book and the Lean measurements;
# `document-tree`, `budget-reading` and `machine_reading_frozen` were re-taken
# and are current; nine studies' tier-0 contracts were repaired and
# `document_tree.freeze` now refuses a stale book instead of raising a KeyError,
# and `planner.in_worker` keeps a pool worker from opening a pool of its own, so
# the stale sandbox-planner report can be regenerated (`GLM_PLANNER_JOBS=1` is
# the same reading from the other side).
# The census did not close: one slice of 1,200 queries ran 33 minutes without
# finishing on this 4-CPU workspace, where its note records about ten, so
# `corpus_resample` and the two evidence censuses stay stale and the gate stays
# not current. Row 7 carries the measured cost and the resume command.)

# Also 12 December 2026 (the corpus-fine round: the declared confidence modes
# are on the answering path; the frozen path's baseline moved to `_frozen/` and
# its trace cut; and the definition grade was declared and measured at 2 of 5
# marks, so line 3's next step is a score that can reach its top band).

# Also 12 December 2026 (the re-read: the five pinned corpus cases pass 5 of 5
# on the split tree, and `tests/test_confidence_curve.py` now pins `_frozen` as
# a skipped folder, so the baseline cannot slip back into the counted corpus).

# Also 15 December 2026 (Phase 296: follow-up 2 finishes the seven open school
# operation cases through the school frame -- 21 forms in all -- with S11 and
# S12 declared before measurement; the forty read 25 answered as supplied and
# 26 as read, 0 wrong, 12 of 12 marks, leaving 14 walls.  The probe widens to
# 34 questions with seven school-operation questions and paraphrases, pass mark
# declared at 17 of 34; the question path reads 33 correct, 0 wrong and 1
# refusal, all 34 paraphrases kept, the grammar alone 2 correct, 1 wrong and
# 31 refused, typed planner 26, frames 7).

# Also 15 December 2026 (Phase 295: two already-measured results -- the
# dynamics template's gradient-descent multiplier at eta = 2/5 and a = 3
# (-1/5) and the layer-escalation instrument's squared Griess distance of
# energy from torque (3/8) -- carry registered derivations, entered the ledger
# only after `derive_rule.verify` returned `derived`, and raise the ledger to
# derived 10 of 14 (71.42%), with reach unchanged).

# Also 15 December 2026 (Phase 294: BUILD_ORDER.md #4's last two build steps
# -- Lean derivation certificates under RequestProject/GLM/Derivation/ and
# reusable exact dynamics templates, with `derived` unchanged at 8 of 12).

# Also 21 December 2026 (Phase 431: folder `Designed-Dimensions_consolidated/`
# of the supplied `dimensions_aristotle` item is read in
# `DIMENSIONS_CONSOLIDATED_STUDY.md`: 199 files (4,242,711 bytes), manifest and
# checksums each 198 entries with 196 matches, 2 absent (PDF and pyc) and 3
# extra; 21 Python files scanned (12 need absent libraries, 21 carry float or
# clock sites, 9 hardcoded /home/z paths, 23 write sites, README determinism
# claim contradicted); 140 exact rational certificates (5 sortie-2, 24
# sortie-3, 111 sortie-4), d=4 record 0.262035 (floor 0.262034), every
# tripwire clear; sortie-3 ledger 76 rows (26 ok, 50 failed, R_d3_m11 collision
# 0.301443 vs 0.271386); sortie-4 ledger 183 rows (111 ok, 72 failed, all 111
# match files); frontier 17 rows, comparison 6 rows, gates 6/6 and smoke
# 28.515043 hold; 13 TeX files, 133 labels, 303 refs, 0 undefined, 12 figures,
# 4 unused; 111 sortie-4 certificates match only the nested lattice_studies
# archive; 6 perturbations refused; `tool dimensions consolidated` with seven
# topic routes, `tools dimensions-consolidated` and 8 focused tests; marks
# H1-H8 and M1-M6 met; no supplied edit, no held check, no stored measurement
# retaken and no Lean claim).

# Also 21 December 2026 (Phase 430: the verified stored results of
# `rgb_study/working/` now answer the GLM by topic in `RGB_WORKING_USE_STUDY.md`:
# 12 topics (step41, step42, step43, step44, topk, memory, adaptive, review,
# steps32_40, certificate, rewire, documents) built exactly from the 112 JSON
# files, with zero float values; Step 41 hits 826/75000 absolute and 23062/75000
# temporal; Step 42 14 views; Step 43 16 views and horizons [1,2,4,7]; Step 44
# 4 views with 329718/231183 model bytes saved; top-k 21 cases and 92
# comparisons; memory decision and 5 runs; adaptive 5 labels; review 8 statuses
# and answers; Step 32-40 counts and totals; certificate 7/43/72/6; rewire and
# documents; `tool rgb working <topic>` and `tools rgb-working <topic>` answer
# text and JSON; specific GLM questions exit 0; 14 focused tests pass; `intake
# use` records the passing Step 41 run; marks A1-A6 met; no supplied edit, no
# script run, no measurement retaken, no held check or Lean claim).

# Also 21 December 2026 (Phase 429 review: the Phase 428 intake script-count
# repair left `rgb_scripts` F6 false because the audit still required intake
# to say 27; `tool rgb scripts` returned marks 7/8 and its GLM route refused.
# The audit now checks the repaired count, the tool and GLM query return marks
# 8/8, and the 10 focused tests in `tests/test_rgb_scripts.py` pass; the
# Phase 427 study records the review; no held check or Lean claim).

# Also 21 December 2026 (Phase 428: the supplied `rgb_study` folder
# `working/` is read in `RGB_WORKING_STUDY.md`: 116 files (112 JSON, 2 Python,
# 2 markdown), 52,934,766 bytes, SHA-256 `fd6146c9...a8b7`; all 112 JSON
# artifacts in 32 families verify with 0 invariant failures; 237 `/home/ubuntu`
# references in 105 files rewired (35 to 14 resolved workspace paths, 202
# absent external targets to 10 paths); repaired certificate reaches all 4
# states (7/43/72/6 over 128 queries) while supplied emits 2; README 14/13,
# Whiteboard 20/19 with Step 41 full SHA typo recorded, 17 absent working refs
# and 10 absent script refs, intake script count 27 to 32 repaired; supplied
# bytes unchanged, no script run/imported, no measurement retaken, timing and
# benchmark claims refused; `tool rgb working` and `tools rgb-working` added,
# folder moved from `named` to `taken`; the owner Lean build is still owed).

# Also 21 December 2026 (Phase 427: the supplied `rgb_study` folder
# `scripts/` is read in `RGB_SCRIPTS_STUDY.md`: all 32 Python files classified
# (6,232 lines, 0 float literals/calls, 22 path joins, 13 numeric divisions,
# 20 `/home/ubuntu` refs in 9 scripts), exact RGB packing/bins/bounds and
# top-256 oracle re-derived, 2,400 variant lists and 8 sparse queries with 0
# mismatches, 262,144 centre max-radius bounds None, certificate 4 declared /
# 2 emitted / 2 unreachable states, Step 38/40/42/44 byte equations, Step 39
# gate and Step 44 compact 58-byte schema verified, six finite defects
# recorded, PIL/runtime/stored-working/benchmark claims refused,
# `tool rgb scripts` and `tools rgb-scripts` added, folder moved from `named`
# to `taken`; the owner Lean build is still owed).

# Also 21 December 2026 (Phase 426: the supplied `exact_arithmetic_study`
# folder `exact_arithmetic_study/` is read in `EXACT_VISIBILITY_STUDY.md`:
# all 117 files classified, the 15-case exact branch re-derived over four
# archives (60/60 records), all 67,500 run-CSV rows match exact denominator
# bits, five cap deaths and the 80-cell round-trip matrix, JS E/D/G/A checks,
# certified-Henon counts and analysis tables verified, nine finite document
# and label defects recorded including 12 vs 15 cases, float/empirical/PNG/
# log/wall-clock claims refused, `tool exact visibility` and
# `tools exact-visibility` added, folder moved from `named` to `taken`; the
# owner Lean build is still owed).

# Also 21 December 2026 (Phase 425: the supplied `exact_arithmetic_study`
# folder `radix_grid_pure_int/` is read in `RADIX_GRID_STUDY.md`: all 13
# files classified, all 65,536 base-10 cells re-derived with integers only
# (8,333 exact, 57,203 noisy, 39,895 coprime, max ECW 7, 255 colours),
# CSV/HTML/XLSX records checked cell for cell including XLSX style fills,
# finite document claims verified and the absent yellow endpoint recorded,
# PNG/formatting/timestamps/qualitative-entropy/squares-packing claims
# refused, `tool radix grid` and `tools radix-grid` added, folder moved
# from `named` to `taken`; the owner Lean build is still owed).

# Also 21 December 2026 (Phase 424: the supplied `wobble` folder
# `Exact Integer Wobble/` is read in `EXACT_WOBBLE_STUDY.md`: all 14 files
# classified, the `mantissa.py` duplicate and static source defects recorded,
# the 59 exact-integer study entries and exact generators verified, the
# extended mantissa/harmony/Cesaro/Golay/NRCI/prime records and 7 awareness
# projections verified, Protocol I and 9 ordered null / 11 TMM sequence samples
# verified, float/optical/persistence/NRCI-transcendental claims refused,
# `tool exact wobble` and `tools exact-wobble` added, folder `Exact Integer
# Wobble/` moved from `named` to `taken`; the owner Lean build is still owed).

# Also 15 December 2026 (Phase 292: ordered tasks 4 and 6 -- the open `wobble`
# and `rgb_study` items are taken, and the machine-reading row's `next` now
# leads with the active BUILD_ORDER.md line; its earlier history is kept
# after `Earlier:`).

# Also 16 December 2026 (the rotated-rows-frame follow-up is taken and closed:
# the exact float-free frame in `reasoning/rotated_frame.py` and
# `ROTATED_FRAME_STUDY.md` covers 555 rows, 295,465 squares and 176,654 rotated
# cells; all 100,834,333 pairs are decided apart (0 overlaps, 0 ambiguous),
# 5 of 5 module marks plus F6 hold, 9 tests pass, `tool rotated frame` answers,
# and the open row `rotated-rows-frame` is removed; 346 rows need translation
# into the stored box and every stored side equals its width within bracket).
#
# Also 16 December 2026 (Phase 305 review: the trailing-period rendering is
# fixed; tests now cover a changed supplemental facet and a moved source
# digest (26 tests); the rerun commands use `.venv/bin/python`; and the round
# records are completed in MASTER_PLAN.md, SYSTEM.md, the paper and
# WHITEBOARD.md, with the 1,498 records and all marks holding).
#
# Also 16 December 2026 (Phase 312: the supplied `ARC_AGI` item is read folder by
# folder in `ARC_AGI_STUDY.md` before code, with marks G1-G6 declared in §3.
# `reasoning/arc_relation_graph.py` reads the ARC_50 colour-relation graph with
# `parse_float=Fraction` -- 161 unique nodes, 140 edges, total weight 2,022
# reconciled across seven transform types, 92 colour pairs, 10 global mappings
# with 7 distinct values, and 68 position deltas plus 48 size ratios -- and
# `tool arc graph` answers it through the English route `read the arc relation
# graph`. The 50 ARC_50 task files are byte-identical to `arc_agi_17` (the
# existing solver reads 2 right, 0 wrong and 48 refused), and the 04 encoding
# folder is set aside for its float use and absent GMHGL/KB files. All 6 of 6
# marks hold; `test_arc_agi.py` holds 6 tests; the language harvest now holds
# 1,584 records (1,214 structured, 45 prose, 325 YAML, 263 study manifests)
# with the stored measurements re-taken.
#
# Also 16 December 2026 (Phase 311 review: the unused `_dot` helper is removed
# and the LLL helper names its exact rational arithmetic; the tests cover the
# exhausted-budget floor branch while the count stays 18, and the paper's §20.64
# records the phase; 6 of 6 marks and 45 study tests still hold).
#
# Also 16 December 2026 (Phase 311: the follow-up from EXACT_COMPARE_STUDY §8's
# Process-Based Exact Arithmetic folder is taken in §9 before code:
# reasoning/exact_input.py carries the supplied pure-integer LLL recognizer
# (seven positive controls, four undetermined controls, seven named refusals)
# and the non-refinable approximate-input floor; `tool recognize` and `tool
# measurement` with three English routes answer; 6 of 6 marks M1-M6 hold,
# test_exact_input.py adds 18 tests, the study holds 45 tests, and the
# language harvest is unchanged at 1,583 records).
#
# Also 16 December 2026 (Phase 310: a school-form gap found by random
# questions is taken in INDEFINITE_INTEGRAL_STUDY.md §1 before code; one new
# school form, indefinite-integral, reads an integral of a polynomial without
# limits, uses the exact antiderivative already held, states the constant C,
# and refuses a non-polynomial integrand by name; the form count moves from 21
# to 22, so with this round's manifest the language harvest holds 1,583 records
# (1,214 structured, 45 prose, 324 YAML), 6 of 6 Phase 310 marks are met, and
# the earlier 1,581 records and all earlier language and school marks stay
# intact).
#
# Also 16 December 2026 (Phase 309: a school-form gap found by random
# questions is taken in SCHOOL_PHRASES_STUDY.md §1 before code; four English
# power phrases are read by the shared school-form expression reader with no
# new form and the count still 21, so the language harvest holds 1,581 records
# (1,213 structured, 45 prose, 323 YAML including this round's manifest), 6 of
# 6 Phase 309 marks are met, and the earlier 1,580 records and all earlier
# language marks stay intact).
#
# Also 16 December 2026 (Phase 308: the machine-reading row's next language
# source is taken in YAML_GRAMMAR_STUDY.md §1 before code; a general YAML
# grammar reads 61 scalar paths from the supplied LEECHLEAN_STUDY.yaml, so the
# harvest holds 1,580 records (1,213 structured, 45 prose, 322 YAML including
# this round's manifest), 6 of 6 Phase 308 marks are met, and the 1,518
# earlier records and the Phase 302 (8 of 8), 303 (6 of 6), 304 (6 of 6),
# 305 (6 of 6), 306 (6 of 6) and 307 (6 of 6) marks stay intact).
#
# Also 16 December 2026 (Phase 307 review: the tests now cover quoted fence
# delimiters, the non-quoted stop and a quoted label outside the declared
# section, with one test added (27 in all); the six stored measurements were
# re-taken and the round records kept level with 1,518 records and all marks
# holding).
#
# Also 16 December 2026 (Phase 307: the machine-reading row's next prose gap
# round is taken in PROSE_PARAGRAPHS_STUDY.md §1 before code; seven blockquoted
# labelled definitions in the declared section of SUBSTRATE_LIGHTSPEED_REPORT.md
# join the prose harvest as 7 records, so the harvest holds 1,518 records
# (1,213 structured, 45 prose, 260 YAML including this round's manifest), 6 of
# 6 Phase 307 marks are met, and the 1,510 earlier records and the Phase 302
# (8 of 8), 303 (6 of 6), 304 (6 of 6), 305 (6 of 6) and 306 (6 of 6) marks
# stay intact).
#
# Also 16 December 2026 (Phase 306 review: the equation reader now requires the
# declared `text` fence info string and ignores other fences, with one test
# added (26 in all); the five stored measurements were re-taken and the round
# records kept level with the 1,510 records and all marks holding).
#
# Also 16 December 2026 (Phase 306: the machine-reading row's next prose gap
# round is taken in PROSE_CODEBLOCKS_STUDY.md §1 before code; a notation block
# of eight terms in the canonical squares document and three fenced equation
# blocks in two supplied evidence READMEs join the prose harvest as 11 records,
# so the harvest holds 1,510 records (1,213 structured, 38 prose, 259 YAML
# including this round's manifest), 6 of 6 Phase 306 marks are met, and the
# 1,498 earlier records and the Phase 302 (8 of 8), 303 (6 of 6), 304 (6 of 6)
# and 305 (6 of 6) marks stay intact).
#
# Also 16 December 2026 (Phase 305: the machine-reading row's next prose shape
# round is taken in PROSE_SHAPES_STUDY.md §1 before code; two supplied
# definition tables (4 object rows and 8 term rows) and 3 plain-term colon
# bullets join the prose harvest as 15 records, so the harvest holds 1,498
# records (1,213 structured, 27 prose, 258 YAML including this round's
# manifest), 6 of 6 Phase 305 marks are met, and the 1,482 earlier records and
# the Phase 302 (8 of 8), 303 (6 of 6) and 304 (6 of 6) marks stay intact).
#
# Also 16 December 2026 (Phase 304: the machine-reading row's language-source
# round is taken in LANGUAGE_SOURCES_STUDY.md §1 before code; a second supplied
# prose document read by bold-term bullets, every study manifest studies/*.yaml
# and one supplied packing-witness YAML join the meaning harvest as 263 language
# records (6 bullet prose and 257 YAML), so the harvest holds 1,482 records with
# 1,213 structured unchanged, 6 of 6 Phase 304 marks met and Phase 302 (8 of 8)
# and Phase 303 (6 of 6) still holding).
#
# Also 16 December 2026 (the owner's ToDo list: the dashboard census pin follows
# the widened 34-question probe; numpy is available for the cent compiler;
# ARC_AGI is triaged with its kind, offers and next step; the square table's
# exact score from submission.csv is authoritative and S3 checks its rational
# interval while the stale metadata is noted separately; the 555 rotated rows
# are recorded as an optimized 2D square-in-square packing reference set for the
# GLM to study and generalize spatial packing strategies, with the follow-up
# exact float-free frame in Fraction as row `rotated-rows-frame`).

# Also 17 December 2026 (Phase 313: the grid half of `glm_vision_experiments_v14` is
# measured at scale on the supplied ARC_50 50 tasks as `tool vision grid`, marks V1-V6
# in `VISION_INSPECTION_STUDY.md` §8, 7 tests; the self-inspection P marks stay met).
#
# Also 17 December 2026 (Phase 314: `glm_vision_experiments_v14` is completed and
# absorbed without Lean, filed in `done/`; then `hiding_in_floats`' ten cross-domain
# atlas witnesses are carried in `reasoning/cross_domain_atlas.py` as `tool atlas`,
# marks X1-X6 in `EXACT_COMPARE_STUDY.md` §10, 8 tests; the folder row is no longer
# unread).
#
# Also 17 December 2026 (Phase 315: the remaining `hiding_in_floats` open computation --
# the capped decision lattice of `pirg_lattice` -- is carried in
# `reasoning/pirg_decide.py` as `tool compare capped <N> <a>, <b>` with two English
# routes; marks C1-C6 in `EXACT_COMPARE_STUDY.md` §11, 9 tests; ordinary `tool compare`
# holds its 5 of 5 D marks).
#
# Also 17 December 2026 (Phase 316, `machine-reading`: YAML anchors and aliases over
# the declared two-record slice `items[11]` and `items[12]` of the supplied
# `INTAKE_snapshot.yaml`; `YAML_ALIASES_STUDY.md` marks A1-A6, 75 scalar leaves and
# 2 alias paths, 25 tests, harvest 1,662 records).
#
# Also 17 December 2026 (Phase 318: `Q-001` is answered with YAML non-scalar nodes
# below the root of the supplied LEECHLEAN_STUDY.yaml -- 40 records (14 mappings
# and 26 sequences, 18 empty), marks N1-N6 in `YAML_NODES_STUDY.md`, 25 tests,
# harvest 1,703 records; YAML tags remain open as `Q-004`).
#
# Also 17 December 2026 (Phase 318 review: the unused helper is removed, N1 and
# the tests check document order, the machine-reading row is brought level, and
# the next YAML tags task is prepared as active phase 319 from `Q-004`).
#
# Also 17 December 2026 (Phase 317: the register gains the structured active task
# card, decisions and open questions; `tools brief` prints the current task card
# and checks these fields in `brief --check`).
#
# Also 17 December 2026 (Phase 319: `Q-004` is answered by the YAML tags census,
# 50 supplied YAML files with 0 explicit tags and 0 parse errors, marks T1-T6 in
# `YAML_TAGS_STUDY.md`, 30 tests; `ARC_AGI` is completed and absorbed; the
# machine-reading row is brought level).
#
# Also 17 December 2026 (Phase 320: the supplied `school_facts` item is completed
# through the intake ladder -- `SCHOOL_FACTS_STUDY.md` records 4 of 4 marks
# I1-I4 as met, `lean_not_owed` is recorded, acceptance quotes the study, and it
# advances tested -> measured -> absorbed into `done/` -- and the school-forty
# row names the study; Phase 321 is prepared on that row).
#
# Also 17 December 2026 (Phase 321: the supplied `40_questions` item is completed
# through the intake ladder -- `SCHOOL_FORTY_STUDY.md` records 12 of 12 marks
# S1-S12 as met and states its criterion and result, `lean_not_owed` is recorded,
# acceptance quotes the study, and it advances tested -> measured -> absorbed
# into `done/` -- absorbed into `evaluation/school_forty` and
# `reasoning/school_forms`; Phase 322 is prepared on the supplied-items row).
#
# Also 17 December 2026 (Phase 322: the supplied `pirg_lattice` item is completed
# through the intake ladder -- `PIRG_LATTICE_STUDY.md` records 8 of 8 marks
# G1-G4 and W1-W4 as met and states its criterion and result, `lean_not_owed`
# and `glm_use` are recorded, acceptance quotes the study, and it advances
# tested -> measured -> absorbed into `done/pirg_lattice` --
# absorbed into `reasoning/pirg_decide` and `reasoning/residue_anchor`; Phase
# 323 is prepared on the supplied-items row).
#
# Also 17 December 2026 (Phase 323: the supplied `hiding_in_floats` item is
# completed through the intake ladder -- `EXACT_COMPARE_STUDY.md` states
# D1-D5 met so all 23 of 23 declared marks D1-D5, M1-M6, X1-X6 and C1-C6
# hold, `lean_not_owed` and `glm_use` are recorded, acceptance quotes the
# study, and it advances tested -> measured -> absorbed into
# `done/hiding_in_floats` -- absorbed into `reasoning/exact_compare`,
# `reasoning/exact_surd`, `reasoning/exact_input`, `reasoning/exact_bound`,
# `reasoning/exact_simplex`, `reasoning/elf_program`, `reasoning/reach_program`
# and `reasoning/cross_domain_atlas`; Phase 324 is prepared on the
# supplied-items row).
#
# Also 17 December 2026 (Phase 324: the supplied `squares_in_squares` item is
# completed through the intake ladder -- `SQUARE_TABLE_STUDY.md` states its
# criterion and result, `PACKING_METHOD_STUDY.md` states P1-P5 and B1-B4 met,
# and `ROTATED_FRAME_STUDY.md` states F1-F6 met; `lean_not_owed` and `glm_use`
# are recorded against `SQUARE_TABLE_STUDY`, acceptance quotes the study, and
# the item advances tested -> measured -> absorbed into
# `done/squares_in_squares` -- absorbed into `reasoning/square_table`,
# `reasoning/placement` and `reasoning/rotated_frame`; the YAML tags census
# T1 bucket floors follow the filing move to 2 ToDo and 47 done, total 50
# unchanged; Phase 325 is prepared on the supplied-items row).
#
# Also 17 December 2026 (Phase 325: owner-free work on three blocked ToDo items
# -- `dimensions_aristotle` I5 met by deriving 10,626 / 1,771 = 6 from the atlas
# and EIO then comparing with `TIE_COUNT`; `rgb_study` R2 met by charging the
# stored take at 7/8 with exact totals 1,512,940 and 2,089,354 bytes against
# raw 2,369,310; `CENT_OPEN_PARTS_STUDY.md` evaluates the four unevaluated
# `cent_compiler_v12` parts and closes them, leaving the compiler's two known
# certificate gaps as open work; the census and full retake stay locked;
# Phase 326 is prepared on the supplied-items row).
#
# Also 17 December 2026 (Phase 326: the owner's directions are recorded in
# decisions D-005 to D-011: one targeted `tools queryesc --write` refresh for
# `report-query-escalation`; `erdos_lefttosolve_study` takes Lane A; `glm_patch`
# is absorbed after retest and repair; `formula_wheel` is split into the
# read-only 41-case adapter and evidence-envelope schema check, with Priority 2
# and Priority 5 deferred; only the self-contained parts of
# `HISTORY_RECORDED_NOW_V4_STUDY` are taken; `GLM_IMPROVEMENT_ROADMAP` P7 is
# split off with the 210 unresolved cells kept explicit; the owner reports
# `Lorentz boosts.pdf` in done and `GMHGL.zip` left in ToDo for later. The
# target refresh completed and wrote `reasoning/_data/query_escalation.json`;
# the census and full retake stay locked).
#
# Also 17 December 2026 (Phase 327: the supplied `glm_patch` item is absorbed
# after retest and repair: the `GLM_PATCH_REVIEW` study gains its tier-0 block
# and manifest, the dashboard names the meaning composition reader separately
# from the typed planner and grammar, the three D24 aim pointers are placed in
# `AGENTS.md`, `ITERATE.md` and `STATUS.md`, and the item is filed in
# `source_material/done/glm_patch`; the census and full retake stay locked).
#
# Also 17 December 2026 (Phase 328: the owner records the four decisions --
# junction coordinates stay undeclared and read as distinct; register-world
# discrepancies stay report-only; the aluminium melting point stays 933.437 K
# with the 9/250 K gap reported; the planner keeps its DC power answer and
# refuses only explicit alternating magnitudes with no phase angle. Q-005 is
# answered and the four decisions are recorded as D-012 to D-015).
#
# Also 17 December 2026 (Phase 329: `report-query-escalation` is verified on
# the completed targeted refresh and passes 1/1, so `rgb_study` U4 is met in
# RGB_STUDY §22; the item's own data stage remains study_drafted; the census
# and full retake stay locked).
#
# Also 18 December 2026 (Phase 337 review: the Phase 336 P7 split commit is
# reviewed: the default `tool chemistry p7` answer now lists the 210
# unresolved (element, property) pairs before the summary, P1 checks
# `pairs_first_ok`, and P5/P6 read the real `tool_wired` and `exact_path_ok`
# checks from the report; the test checks the default answer line by line,
# 6 tests pass, the study manifest is synced and the review commit is pushed).
#
# Also 18 December 2026 (Phase 336: owner direction D-010, the `GLM_IMPROVEMENT_ROADMAP`
# P7 split: `reasoning/sparse_chemistry_p7.py` lists the exact 210 unresolved
# (element, property) pairs first (100 inputs absent, 97 no admitted rule, 13
# not derivable); the live completion view reconciles 1,257 measured + 87
# estimated = 1,344 filled and 308 empty = the 210 + 98 nested-gate demotions
# (75 covalent radius, 23 electron affinity), and no cell is filled silently.
# `tool chemistry p7` (and `tool chemistry p7 pairs`) answers with English
# routes; `SPARSE_CHEMISTRY_P7_STUDY` holds 6 of 6 marks P1-P6 with 6 tests.
# P7 is split off as a deferred, low-priority data task in the roadmap record,
# and the roadmap document is absorbed into `runtime/semantic_plan`,
# `reasoning/sparse_chemistry_p7` and the other delivered modules, filed in
# `source_material/done/GLM_IMPROVEMENT_ROADMAP.md`; no held check or Lean
# verification is claimed).
#
# Also 18 December 2026 (Phase 335 review: the Phase 334 commit is reviewed:
# `recover_count` refuses targets, states and tick counts outside their
# declared bounds, the tests check parity with `exact_real.DeltaSigma`, the
# test README names `test_now_v4_parts.py`, and the intake record's `glm_use`
# is refreshed to `tool nowmoment v4`; 10 focused tests pass and the review
# commit is pushed).
#
# Also 18 December 2026 (Phase 334: owner direction D-009, `HISTORY_RECORDED_NOW_V4_STUDY`
# self-contained parts: `reasoning/now_v4_parts.py` re-implements the Phase 3
# four-node network and the Phase 5 256-tick zero-storage rollback exactly and
# `tool nowmoment v4` (with network and rollback arguments and English routes)
# reaches them. Phase 5: the supplied figures identify the exact level-64
# dyadic surrogate of sqrt(2)/2; final state and 181 emitted bits and tick-100
# state and 70 emitted bits match exactly; recovery and audit are exact; replay
# uses 0 stored ticks and 100 steps; tick-99 and level-53 controls separate.
# Phase 3: the supplied graph and weights use declared 24-coordinate seeds (the
# document gives no seeds or read quantum and truncates its TAX table); active
# total TAX strictly increases over 3 steps and the zero-seed control is flat.
# `NOWMOMENT_V4_PARTS_STUDY` holds 6 of 6 marks P1-P6 with 10 tests; the tool-set
# test names the missed Erdos Lane A, formula-wheel adapter and new modules.
# The item stays study_drafted with Phase 1 and Phase 2 open; no Lean
# verification and no held check.
#
# Also 18 December 2026 (Phase 333: the Phase 332 `formula_wheel` split
# commit is reviewed: the adapter disables bytecode writing while loading the
# supplied script, so no `__pycache__` is written into the item folder; the
# protocol hash has one definition, the repeated case-sense code is shared,
# the module text states the eleven-field schema, and the read-only test
# snapshots the whole supplied folder and register; 5 focused tests pass; the
# review commit is pushed).
#
# Also 17 December 2026 (Phase 332: the `formula_wheel` split runs under owner
# direction D-008: the read-only `engineering/formula_wheel_adapter.py` puts
# the 41 preregistered cases through the exact standalone reference (41/41
# dimensional and 41/41 derivable under both policies, supplied protocol and
# source hashes matching), raw EXT10 (41/41 agreement), EXT10 + rank/P/T/C
# (19/41 held, 31/41 agreeing) and the full 24-coordinate carrier through the
# 2-adic digit stack and Golay MOG facets (19/41 held, 31/41 agreeing; 40/40
# quantity carriers round-trip); `engineering/study.py` formalizes the eleven
# evidence-envelope fields and checks all four producer envelopes against
# their existing protocol hashes; `tool formula wheel layers` and its English
# route answer; `FORMULA_WHEEL_LAYERS_STUDY` holds 4 of 4 marks L1-L4 with 5
# tests; Priority 2 and Priority 5 stay deferred and blocked, no measured RF
# validation or Lean verification is claimed, and the census and full retake
# stay locked).
#
# Also 17 December 2026 (Phase 331: the Phase 330 Lane A commit is reviewed:
# wrong-result events derive from failed finite checks with an injected-
# violation control, the tool text derives from the report, duplicate boxes
# and fields are removed, and 8 tests pass; the commits are pushed).
#
# Also 17 December 2026 (Phase 330: `erdos_lefttosolve_study` Lane A is run and
# tested: `ERDOS_LANE_A_STUDY` holds 6 of 6 marks A1-A6 with 8 tests and
# `tool erdos lane`; the four supplied candidates give 113 Sidon sets, 556 AP
# checks with 0 perfect powers, 12 Harborth lattice cases, and Bruck-Ryser
# excludes order 6 only while order 10 stalls; the logs hold 4 refusals, 1
# stall, 1 trap and 0 wrong results; the item stays tested in ToDo, no Lean
# verification or submission is claimed, and the census and full retake stay
# locked).

# Also 18 December 2026 (Phase 343: the engineering domains frame offers the
# declared contexts at an ambiguity tie: `context_frames.tie_offer` asks
# `which energy is meant?` and names the phrases and formulas that resolve it,
# `frame_domains` appends that offer to its refusal, and the core
# `derive_domains` reason stays unchanged; `CONTEXT_OFFER_STUDY` holds 5 of 5
# marks O1-O5 with 4 tests).
#
# Also 18 December 2026 (Phase 342 review: the Phase 341 commit is reviewed:
# the target slot keeps its articles so `read_question` strips exactly one
# leading article as the old parser did, the report field `platform` becomes
# `slots` and every declared phrase is checked, the exact-path sources include
# `context_frames.py`, the language imports move to module level and the
# redundant input check is removed, and an optional tail now requires every
# following piece (not only every slot) to be optional; 5 of 5 marks L1-L5
# still hold and the review is pushed).
#
# Also 18 December 2026 (Phase 341: the domains question shape is described in
# `language.descriptions.DOMAINS_QUESTION` with optional `where` and a
# declared context slot, and `engineering.domains.read_question` reads it
# through the generic slot-shape matcher; all eight declared contexts are
# carried, old answers and marks hold, and `CONTEXT_LANGUAGE_STUDY` holds
# 5 of 5 marks L1-L5 with 5 tests).
#
# Also 18 December 2026 (Phase 340: the stored-energy reading of the
# capacitor context is said in words: `energy-stored-capacitor` declares the
# reading "the energy after a steady current has charged the capacitor, with
# power taken at the final voltage", `Context.says()` includes it, and
# `CONTEXT_READING_STUDY` holds 4 of 4 marks R1-R4 with 4 tests; the other
# seven contexts, old probes and coupling marks are unchanged).
#
# Also 18 December 2026 (Phase 339 review: the Phase 338 context-couplings
# commit is reviewed: dates and the module note are fixed, stale "not
# declared" notes in CONTEXT_FRAMES_STUDY point to CONTEXT_COUPLINGS_STUDY,
# and the two identical answer helpers become one `_summary` helper; 38
# focused tests pass, 5 of 5 marks K1-K5 hold, and the review is pushed).
#
# Also 18 December 2026 (Phase 345: the naive control over the domain wheels is
# taken wheel pair by wheel pair, as `DOMAIN_WHEELS_STUDY` §7.5 asks: all 105
# pairs and their 42,594 two-input questions give 90 naive cross-wheel
# derivations, of which the licensed pair union refuses 72 (80%) and answers
# 18 with the same formula (12 across a declared junction, 6 from one wheel),
# 0 different; `DOMAIN_CONTROL_STUDY` holds 5 of 5 marks N1-N5 with 2 tests).
#
# Also 18 December 2026 (Phase 346 review: the Phase 345 naive-control commit
# is reviewed: every naive cross-wheel derivation and its licensed outcome is
# recorded in `control_report()` (90 records instead of three examples per
# pair), N1 checks all 105 pairs and every row's question count, N5 checks
# the old report's five domain wheel ids and ten junctions, and the example
# fields are removed; 5 of 5 marks N1-N5 hold with 2 tests in the file).
#
# Also 18 December 2026 (Phase 355: the other corpus readers (`similar`, the word address,
# context sets and the respeller's vocabulary) are read by tier in `TIER_READERS_STUDY.md`:
# the 38-document control corpus holds 5 of 5 checks (24 written, 14 supplied documents) and
# on the live corpus (6,396 documents, 2,936 written) all 14 declared probes change under
# `similar` and the word address, 9,507 of 11,892 shared words change address, 9,119 context
# sets grow and 541 change another way, and the respeller's vocabulary loses 13,554 known
# words; marks R1-R5 are met with 5 tests, the readers are unchanged, no stored measurement
# is written, and the census and full retake stay locked).
#
# Also 18 December 2026 (Phase 354: the supplied `leechlean` item's declared I3 figure is taken in
# `LEECH_LEAN_PARTS_STUDY.md`: the ported part lexer round-trips 438 of 438 Lean files
# byte-exact, the codebook's 39,992 parts stand at 39,992 distinct Leech addresses, 29,386
# of 34,366 corpus token parts are held and 4,980 are counted and named, and the permuted
# control loses the rank agreement (`474685303/526258160` undisplaced against
# `88452717/174879037`); marks P1-P5 met with 6 tests, and
# `tool lean parts` / `tools lean-parts` reach the part address book; stored measurements
# untouched, census and full retake stay locked).
#
# Also 18 December 2026 (Phase 353: a stored measurement (JSON or CSV) is not a
# definition source in `define`: `knowledge/answer.py` skips `data file`
# candidates under both rankings (`NON_DEFINITION_SOURCES`), `source_of` keeps
# the label, and `DEFINE_DATA_RANK_STUDY.md` holds 5 of 5 marks D1-D5 met with
# three small exact controls and 5 tests; a read-only live read changed 2 of 60
# bold terms and kept 48 answers; stored measurements untouched, census and full
# retake stay locked).
#
# Also 18 December 2026 (Phase 352: the task plan is checked after Phase 351
# and the next unblocked development task is prepared on `source-tiers`: decide
# whether a stored measurement (JSON or CSV) is a definition source at all in
# `define`, with small exact controls declared before code and the rule carried
# in `knowledge/answer.py`; the ship-the-confirmed-reading step and the stored
# measurements wait on the owner's release, and the census and full retake stay
# locked).
#
# Also 18 December 2026 (Phase 351: the held-out folds are dealt by path digest
# in `knowledge/study.py` (`fold_of`, `heldout_split`), so adding a document
# leaves existing folds and sides unchanged; `confidence_curve` shares the one
# definition and the stored `corpus-knowledge` and `source-tiers` measurements
# are untouched; marks F1-F4 are met in `HELDOUT_FOLDS_STUDY.md` with two small
# exact controls and 4 tests; the census and full retake stay locked).
#
# Also 18 December 2026 (Phase 350 review: the Phase 349 census commit is
# reviewed: the stored census file's bytes are checked unchanged beside its
# state, C1 and C2 read the declared expectations directly, the stale
# `domains_reread` note is fixed, and a fourth test covers the report's
# `positive` and legacy `post_hoc` fields; marks C1-C4 still hold with 4 tests.
# Next task prepared on `source-tiers`: give the held-out folds a digest-based
# deal in `knowledge/study.py` with small exact controls declared before code,
# leaving the stored measurements for the owner's release).
#
# Also 18 December 2026 (Phase 349: the union census code uses its declared
# post-hoc reading as its rule in `DOMAIN_CENSUS_STUDY.md`: one-wheel union
# answers count as in-wheel, labels match up to any non-zero multiple on the
# main counts, and the positive-multiple comparison stays beside them in
# `positive`; marks C1-C4 are met with two small exact controls and 3 tests,
# the old frame and report hold, and the stored census was not retaken).
#
# Also 18 December 2026 (Phase 348 review: the Phase 347 planner and
# conversation bridge is reviewed: `surfaces_report()` compares each surface
# with `ask_engineering`, asks the offered context follow-ups in the same
# conversation after the tie, checks all five ties through the router, and
# covers the full bridge path in the float-site check; the study figure and
# S3-S4 wording are corrected, the stale `STATUS.md` item 5 note is fixed,
# and 5 of 5 marks S1-S5 hold with 3 tests. The next task is prepared: make
# the union census code follow its declared post-hoc reading in
# `DOMAIN_WHEELS_STUDY.md` section 7.5, declaring the new mark before any
# retake; the census and full retake stay locked).
#
# Also 18 December 2026 (Phase 347: `CONTEXT_SURFACES_STUDY` records the
# across-domains frame reached from the typed planner and the base
# conversation: `ask_planned` and `Conversation._solve_text` hand an
# across-domains question to `ask_engineering`, so the declared contexts and
# the tie offer answer there too; 5 of 5 marks S1-S5 hold with 3 tests, and
# old answers and marks stay unchanged).
#
# Also 18 December 2026 (Phase 344 review: the Phase 343 context-offer commit
# is reviewed: every offered choice is now a full across-domains follow-up
# question checked to answer to its formula, join contexts are included when
# they resolve a tie, and the study records that the runtime `nearest` tie is
# carrier-only while the offer is at the domains derivation tie; 5 of 5 marks
# O1-O5 hold and 4 focused tests pass).
#
# Also 18 December 2026 (Phase 338: the two other domain-wheel couplings are
# declared: `wave-drive` joins `angle` across W9/W13 and `generator-lc` joins
# `angular_frequency` across W13/W14 for one question; `CONTEXT_COUPLINGS_STUDY`
# holds 5 of 5 marks K1-K5 with 5 tests, and the union table and old six
# contexts are unchanged).

# Also 18 December 2026 (Phase 356: the guard read in the units of its decision is taken on the
# `source-tiers` line in `GUARD_UNITS_STUDY.md`, with marks G1-G5 declared before code; on the live
# written test the three declared readings keep precision under the down-weighting -- the best,
# `units_winner`, 55.53% at 9.98% coverage against the whole corpus's 52.13% at 10.76% beside the
# confirmed reading's 55.65% at 9.90% -- the stored measurements are untouched, and the census and
# full retake stay locked).

# Also 20 December 2026 (Phase 403: the `confidence` substrate fact at rate
# 3/5 for distances 0..3 is said as GLM-BAT on the `machine-reading` line
# in `CARRIED_READ_STUDY.md` §7.47, with marks T1-T4, C1, C2 and P1
# declared before code and run; 6 questions are admitted with one
# certificate step computed at step 1 and no carried step, values
# 16777216/14580343795681, 4194304/2426890031449,
# 1048576/404276596321 and 262144/67369460509, programs 151,693, 168,094,
# 176,306, 180,363, 151,693 and 168,094 machine steps, largest 180,363 and
# all six sum to 996,243, a lie at the last step refused at step 1, no
# answer moving with the gate on and off, the six controls (confidence at
# distances 0..2 and probability right/wrong/refused at rate 1/6)
# returning no chain, and distances 0 and 1 at rate 3/5 in one program
# walking the census once at 188,784 steps; 5 focused tests pass in
# 114.37 s; the named substrate rate list is complete, with other rates
# such as 1/6 and the prime above 10^9 unsaid; no stored reading was
# retaken).

# Also 20 December 2026 (Phase 402 review: no functional gap; the rate-3/5
# branch matches the rule and the three exact fractions and the recorded
# counts agree; the fixes are a docstring line wrap in `typed_ladder` and a
# study wording fix in `CARRIED_READ_STUDY.md` §7.46 (the 24-step loop builds
# 5^24 and 2^24, and the right recurrence divides by 2 and multiplies by 3),
# with no program line changes and no unnecessary part found; the re-read
# test `test_typed_probability_three_fifths.py` 5 passed in 122.58 s; the
# local commit is amended and pushed).

# Also 20 December 2026 (Phase 402: the `probability` substrate fact at rate
# 3/5 for right, wrong and refused is said as GLM-BAT on the
# `machine-reading` line in `CARRIED_READ_STUDY.md` §7.46, with marks
# T1-T4, C1, C2 and P1 declared before code and run; 6 questions are
# admitted with one certificate step computed at step 1 and no carried
# step, values 125644570624/59604644775390625,
# 1353346773918633/2384185791015625 and
# 25770849782854176/59604644775390625, programs 176,487, 176,502, 176,557,
# 176,487, 176,502 and 176,557 machine steps, largest 176,557 and all six
# sum to 1,059,092, a lie at the last step refused at step 1, no answer
# moving with the gate on and off, the four controls (confidence at
# distances 0..3 at rate 3/5) returning no chain, and right and wrong at
# rate 3/5 in one program walking the census once at 176,932 steps; 5
# focused tests pass in 121.24 s; up next is the confidence substrate fact
# at rate 3/5 with the other substrate facts and prime above 10^9 unsaid;
# no stored reading was retaken).

# Also 20 December 2026 (Phase 401 review: no functional gap; the rate-2/5
# branch matches the rule and the four exact fractions and the recorded
# counts agree; the only fix is a docstring line wrap in `typed_ladder`, with
# no program line changes and no unnecessary part found; the re-read test
# `test_typed_confidence_two_fifths.py` 5 passed in 112.43 s; the local
# commit is amended and pushed).

# Also 20 December 2026 (Phase 401: the `confidence` substrate fact at rate
# 2/5 for distances 0..3 is said as GLM-BAT on the `machine-reading` line
# in `CARRIED_READ_STUDY.md` §7.45, with marks T1-T4, C1, C2 and P1
# declared before code and run; 6 questions are admitted with one
# certificate step computed at step 1 and no carried step, values
# 282429536481/14580343795681, 31381059609/2426890031449,
# 3486784401/404276596321 and 387420489/67369460509, programs 151,763,
# 168,129, 176,296, 180,418, 151,763 and 168,129 machine steps, largest
# 180,418 and all six sum to 996,498, a lie at the last step refused at
# step 1, no answer moving with the gate on and off, the six controls
# (confidence at distances 0..2 at rate 3/5 and probability
# right/wrong/refused at rate 3/5) returning no chain, and distances 0
# and 1 at rate 2/5 in one program walking the census once at 188,889
# steps; 5 focused tests pass in 111.65 s; up next is the other substrate
# facts and prime above 10^9, which stay unsaid; no stored reading was
# retaken).

# Also 20 December 2026 (Phase 400 review: no functional gap; the rate-2/5
# branch matches the rule and the three exact fractions and the recorded
# counts agree; the only fix is a docstring line wrap in
# `tool_machine.refusal_weights`, with no program line changes and no
# unnecessary part found; the re-read test `test_typed_probability_two_fifths.py`
# 5 passed in 138.59 s; the local commit is amended and pushed).

# Also 20 December 2026 (Phase 400: the `probability` substrate fact at rate
# 2/5 for right, wrong and refused is said as GLM-BAT on the
# `machine-reading` line in `CARRIED_READ_STUDY.md` §7.44, with marks
# T1-T4, C1, C2 and P1 declared before code and run; 6 questions are
# admitted with one certificate step computed at step 1 and no carried
# step, values 208820030991489/59604644775390625,
# 6724994992308992/11920928955078125 and
# 25770849782854176/59604644775390625, programs 176,517, 176,587, 176,557,
# 176,517, 176,587 and 176,557 machine steps, largest 176,587 and all six
# sum to 1,059,322, a lie at the last step refused at step 1, no answer
# moving with the gate on and off, the six controls (confidence at
# distances 0..2 at rate 2/5 and probability right/wrong/refused at rate
# 3/5) returning no chain, and right and wrong at rate 2/5 in one program
# walking the census once at 177,047 steps; 5 focused tests pass in
# 145.65 s; up next is the other substrate facts and prime above 10^9,
# which stay unsaid; no stored reading was retaken).

# Also 20 December 2026 (Phase 399 review: no functional gap; the rate-3/10
# branch matches the rule and the four exact fractions and the recorded
# counts agree; no program line changes, no unnecessary part found, and
# the rate lists already name 3/10; the re-read test
# `test_typed_confidence_three_tenths.py` 5 passed in 130.42 s; the local
# commit is amended and pushed).

# Also 20 December 2026 (Phase 399: the `confidence` substrate fact at rate
# 3/10 for distances 0..3 is said as GLM-BAT on the `machine-reading` line
# in `CARRIED_READ_STUDY.md` §7.43, with marks T1-T4, C1, C2 and P1
# declared before code and run; 6 questions are admitted with one
# certificate step computed at step 1 and no carried step, values
# 191581231380566414401/376211507987119476736,
# 3909821048582988049/13552099807546691584,
# 79792266297612001/572534331602538496 and
# 1628413597910449/26310435104641024, programs 151,823, 168,214, 176,381,
# 180,448, 151,823 and 168,214 machine steps, largest 180,448 and all six
# sum to 996,903, a lie at the last step refused at step 1, no answer
# moving with the gate on and off, the six controls (probability
# right/wrong/refused and confidence at distances 0..2 at rate 2/5)
# returning no chain, and distances 0 and 1 at rate 3/10 in one program
# walking the census once at 189,034 steps; 5 focused tests pass in
# 129.82 s; up next is the other substrate facts and prime above 10^9,
# which stay unsaid; no stored reading was retaken).

# Also 20 December 2026 (Phase 398 review: no functional gap; the rate-3/10
# branch matches the rule and the three exact fractions and the recorded
# counts agree; no program line changes, no unnecessary part found, and
# the rate lists already name 3/10; the re-read test
# `test_typed_probability_three_tenths.py` 5 passed in 143.14 s; the local
# commit is amended and pushed).

# Also 20 December 2026 (Phase 398: the `probability` substrate fact at rate
# 3/10 for right, wrong and refused is said as GLM-BAT on the
# `machine-reading` line in `CARRIED_READ_STUDY.md` §7.42, with marks
# T1-T4, C1, C2 and P1 declared before code and run; 6 questions are
# admitted with one certificate step computed at step 1 and no carried
# step, values 42397540904969839119349/1000000000000000000000000,
# 105533051833522873516239/200000000000000000000000 and
# 104965136701029246411/244140625000000000000, programs 176,597, 176,602,
# 176,572, 176,597, 176,602 and 176,572 machine steps, largest 176,602
# and all six sum to 1,059,542, a lie at the last step refused at step 1,
# no answer moving with the gate on and off, the six controls (confidence
# at distances 0..2 at rate 3/10 and probability right/wrong/refused at
# rate 2/5) returning no chain, and right and wrong at rate 3/10 in one
# program walking the census once at 177,142 steps; 5 focused tests pass
# in 131.00 s; up next is the other substrate facts and prime above 10^9,
# which stay unsaid; no stored reading was retaken).

# Also 20 December 2026 (Phase 397 review: no functional gap; the rate-1/3
# branch matches the rule and the four exact fractions and the recorded
# counts agree; no program line changes, no unnecessary part found, and
# the rate lists already name 1/3; the re-read test
# `test_typed_confidence_third.py` 5 passed in 109.90 s; the local commit
# is amended and pushed).

# Also 20 December 2026 (Phase 397: the `confidence` substrate fact at rate
# 1/3 for distances 0..3 is said as GLM-BAT on the `machine-reading` line in
# `CARRIED_READ_STUDY.md` §7.41, with marks T1-T4, C1, C2 and P1 declared
# before code and run; 6 questions are admitted with one certificate step
# computed at step 1 and no carried step, values 16777216/77264641,
# 4194304/35805505, 1048576/17379025 and 262144/8615125, programs 151,634,
# 167,995, 176,177, 180,279, 151,634 and 167,995 machine steps, largest
# 180,279 and all six sum to 995,714, a lie at the last step refused at
# step 1, no answer moving with the gate on and off, the six controls
# (probability right/wrong/refused and confidence at distances 0..2 at
# rate 3/10) returning no chain, and distances 0 and 1 at rate 1/3 in one
# program walking the census once at 188,626 steps; 5 focused tests pass in
# 110.41 s; up next is the other substrate facts and prime above 10^9,
# which stay unsaid; no stored reading was retaken).

# Also 20 December 2026 (Phase 396 review: no functional gap; the rate-1/3
# branch matches the rule and the three exact fractions and the recorded
# counts agree; no program line changes, no unnecessary part found, and
# the rate lists already name 1/3; the re-read test
# `test_typed_probability_third.py` 5 passed in 125.85 s; the local commit
# is amended and pushed).

# Also 20 December 2026 (Phase 396: the `probability` substrate fact at rate
# 1/3 for right, wrong and refused is said as GLM-BAT on the
# `machine-reading` line in `CARRIED_READ_STUDY.md` §7.40, with marks
# T1-T4, C1, C2 and P1 declared before code and run; 6 questions are
# admitted with one certificate step computed at step 1 and no carried
# step, values 5620367360/282429536481, 5735485523/10460353203 and
# 121951060000/282429536481, programs 176,358, 176,428, 176,393, 176,358,
# 176,428 and 176,393 machine steps, largest 176,428 and all six sum to
# 1,058,358, a lie at the last step refused at step 1, no answer moving
# with the gate on and off, the six controls (confidence at distances 0..3
# rate 1/3, probability right and wrong at rate 3/10) returning no chain,
# and right and wrong at rate 1/3 in one program walking the census once at
# 176,729 steps; 5 focused tests pass in 118.96 s; up next is the other
# substrate facts and prime above 10^9, which stay unsaid; no stored
# reading was retaken).

# Also 20 December 2026 (Phase 395 review: no functional gap; the rate-1/5
# branch matches the rule and the four exact fractions and the recorded
# counts agree; one documentation gap in the `typed_ladder` module
# docstring rate lists is fixed (rate 1/5 named for `probability` and
# `confidence`) and no program line changes; the re-read test
# `test_typed_confidence_fifth.py` 5 passed in 124.85 s; the local commit
# is amended and pushed).

# Also 20 December 2026 (Phase 395: the `confidence` substrate fact at rate
# 1/5 for distances 0..3 is said as GLM-BAT on the `machine-reading` line in
# `CARRIED_READ_STUDY.md` §7.39, with marks T1-T4, C1, C2 and P1 declared
# before code and run; 6 questions are admitted with one certificate step
# computed at step 1 and no carried step, values
# 281474976710656/284778124738561, 17592186044416/18837634928641,
# 1099511627776/1542057381121 and 68719476736/216108018001, programs
# 151,644, 168,035, 176,247, 180,339, 151,644 and 168,035 machine steps,
# largest 180,339 and all six sum to 995,944, a lie at the last step refused
# at step 1, no answer moving with the gate on and off, the six controls
# (probability right/wrong/refused and confidence at distances 0..2 at rate
# 1/3) returning no chain, and distances 0 and 1 at rate 1/5 in one program
# walking the census once at 188,676 steps; 5 focused tests pass in
# 160.78 s; up next is the other substrate facts and prime above 10^9,
# which stay unsaid; no stored reading was retaken).

# Also 20 December 2026 (Phase 394 review: no functional gap; the rate-1/5
# branch matches the rule and the counts agree; one extra space in the
# `carried_read` docstring is removed and no program line changes; the
# re-read test `test_typed_probability_fifth.py` 5 passed in 181.78 s; the
# local commit is amended and pushed).

# Also 20 December 2026 (Phase 394: the `probability` substrate fact at rate
# 1/5 is said as GLM-BAT on the `machine-reading` line in
# `CARRIED_READ_STUDY.md` §7.38, with marks T1-T4, C1, C2 and P1 declared
# before code and run; 6 questions are admitted with one certificate step
# computed at step 1 and no carried step, values
# 15727414323707904/59604644775390625,
# 4233854073797613/11920928955078125 and
# 22707960082694656/59604644775390625, programs 176,433, 176,443, 176,443,
# 176,433, 176,443 and 176,443 machine steps, largest 176,443 and all six
# sum to 1,058,638, a lie at the last step refused at step 1, no answer
# moving with the gate on and off, the six controls (confidence at
# distances 0..3 rate 1/5, probability wrong and refused at rate 1/3)
# returning no chain, and right and wrong at rate 1/5 in one program
# walking the census once at 176,819 steps; 5 focused tests pass in
# 176.94 s; up next is the other substrate facts and prime above 10^9,
# which stay unsaid; no stored reading was retaken).

# Also 20 December 2026 (Phase 393 review: the local Phase 393 commit is
# reviewed before its push; no functional gap is found and one simplification
# is made -- the search certificate no longer writes licensed values to W
# variables, so the six programs fall to 9, 6, 6, 6, 6 and 6 machine steps,
# largest 9 and all six sum to 39, with the verdicts, the last-step lie at
# step 1 and the three wrong records at exit 2 unchanged; the re-read
# focused test passes (5 passed in 10.20 s); the commit is amended and
# pushed; up next is the other substrate facts and prime above 10^9 unsaid).

# Also 20 December 2026 (Phase 393: the plan search's licence rule is said as
# GLM-BAT on the `machine-reading` line in `CARRIED_READ_STUDY.md` §7.37,
# with marks T1-T4, C1, C2 and P1 declared before code and run; 6 questions
# (2 answered, 1 ambiguous, 3 refused) are admitted with one certificate
# step computed at step 1 and no carried step, values 12011/1000 (= 12.011),
# describe=speed_of_light and the verdicts ambiguous and refused, programs
# 11, 6, 6, 6, 7 and 7 machine steps, largest 11 and all six sum to 43, a lie
# at the last step refused at step 1, no answer moving with the gate on and
# off, why is the sky blue? and what does velocity mean? returning no search
# chain, factorise 2199023255552 and probability right at rate 1/5 returning
# no plan chain, and an ambiguous with one licensed value, an answered with
# two different licensed values and a refused with a licensed value each
# halting at exit 2; 5 focused tests pass in 10.46 s; up next is the other
# substrate facts and prime above 10^9, which stay unsaid; no stored reading
# was retaken).

# Also 20 December 2026 (Phase 392 review: the local Phase 392 commit is
# reviewed before its push; one redundant program line is removed -- the
# Pratt chain check's `SET /A XQ={q}` line -- so the programs with a Pratt
# factor fall to 2,790, 2,804, 3,749 and 4,612 machine steps while the
# other two stay 15,709 and 137, largest 15,709 and all six sum to 29,801;
# the rule matches `primality_certificate._check_entry`; the re-read
# focused test passes (5 passed in 6.30 s); the commit is amended and
# pushed; up next is the plan search, leaving the other substrate facts
# and prime above 10^9 unsaid).

# Also 20 December 2026 (Phase 392: the `factorise` bound is raised to 10^12
# with Pratt certificates above 10^9 on the `machine-reading` line in
# `CARRIED_READ_STUDY.md` §7.36, with marks T1-T4, C1, C2 and P1 declared
# before code and run; 6 questions are admitted with the literal read and
# certificate step computed and no carried step, values 1000000007^1,
# 2^1,1000000007^1, 10000000019^1, 999999999989^1, 641^1,6700417^1 and
# 2^12,5^12, programs 2,790, 2,804, 3,749, 4,612, 15,709 and 137 machine
# steps, largest 15,709 and all six sum to 29,801, a lie at the last step
# refused at step 2, no answer moving with the gate on and off, factorise
# 2199023255552, probability right at rate 1/5 and confidence at distance 1
# rate 1/5 (the controls) still returning no chain, and a composite factor
# and a wrong Pratt certificate base halting at exit 2; 5 focused tests pass
# in 6.30 s; up next is the plan search, leaving the other substrate facts
# and prime above 10^9 unsaid; no stored reading was retaken).

# Also 19 December 2026 (Phase 391 review: the local Phase 391 commit is
# reviewed before its push; no functional gap is found and no program line
# changes -- the XOR closure rule (the code is the row span of the twelve
# generator rows of G = [I_12 | B], so the XOR of two codewords is the XOR
# of the symmetric difference of two row subsets, and rows 0 and 1 differ
# in six parity positions so their XOR has weight 2 + 6 = 8) matches the
# generated program and the six declared questions, the docs counts agree,
# and the 5 tests pass in 124.12 s; up next is factorise above 10^9 and the
# plan search, leaving the other substrate facts unsaid; no held check or
# stored retake ran).

# Also 19 December 2026 (Phase 391: the `closure` substrate fact for XOR is
# said as GLM-BAT on the `machine-reading` line in `CARRIED_READ_STUDY.md`
# §7.35, with marks T1-T4, C1, C2 and P1 declared before code and run; 6
# questions are admitted with one certificate step computed and no carried
# step, value always, each program 131,071 machine steps, largest 131,071
# and all six sum to 786,426, a lie at the last step refused at step 1, no
# answer moving with the gate on and off, probability right, wrong and
# refused at rate 1/5 and confidence at distances 1, 2 and 3 rate 1/5 (the
# controls) still returning no chain, and closure with xor and and in one
# program walk the census once at 131,086 steps; up next is factorise above
# 10^9 and the plan search, leaving the other substrate facts unsaid; no
# stored reading was retaken).

# Also 19 December 2026 (Phase 390 review: the local Phase 390 commit is
# reviewed before its push; no functional gap is found and no program line
# changes -- the outcome arithmetic (4096 codewords, minimum weight 8,
# YF4W4 = 6, coset sum 4096, 2^24 / 4096, 2325 + C(24,4)/6 = 4096, weight-20
# all-ones and 24 - 20 = 4) and the six declared questions agree with the
# study, the docs counts agree, and the 5 tests pass in 185.87 s; up next is
# the closure xor substrate fact, leaving the other substrate facts unsaid;
# no held check or stored retake ran).

# Also 19 December 2026 (Phase 390: the `outcome` substrate fact for the
# even weights 4 and 20 is said as GLM-BAT on the `machine-reading` line in
# `CARRIED_READ_STUDY.md` §7.34, with marks T1-T4, C1, C2 and P1 declared
# before code and run; 6 questions are admitted with one certificate step
# computed and no carried step, value refused, weight-4 programs 176,201
# steps each and weight-20 programs 180,300 each, largest 180,300 and all
# six sum to 1,069,503, a lie at the last step refused at step 1, no answer
# moving with the gate on and off, closure xor, probability right, wrong and
# refused at rate 1/5 and confidence at distances 1 and 2 rate 1/5 (the
# controls) still returning no chain, and outcome for weights 4 and 20 in
# one program walk the census once at 180,444 steps; up next is the closure
# xor substrate fact, then factorise above 10^9 and the plan search, leaving
# the other substrate facts unsaid; no stored reading was retaken).

# Also 19 December 2026 (Phase 389 review: the local Phase 389 commit is
# reviewed before its push; one redundancy is removed -- the near count
# YND4 and the weight-4 coset count YF4W4 count the same six codewords, so
# the generated program no longer asks for or checks YND4 and reads only
# the shared weight-4 coset counters (YF4W4 = 6, coset sum 4096, 4096
# cosets, 2325 + C(24,4)/6 = 4096); the re-read step counts are 176,201 per
# question and 176,208 for the two-step program, the six controls are
# unchanged and the 5 tests pass in 176.40 s; the commit is amended and
# pushed; no held check, stored retake or Lean verification is claimed).

# Also 19 December 2026 (Phase 389: the `covering-radius` substrate fact is
# said as GLM-BAT on the `machine-reading` line in `CARRIED_READ_STUDY.md`
# §7.33, with marks T1-T4, C1, C2 and P1 declared before code and run; 6
# questions are admitted with one certificate step computed and no carried
# step, value 4, each program 176,201 steps, largest 176,201 and all six
# sum to 1,057,206, a lie at the last step refused at step 1, no answer
# moving with the gate on and off, closure xor, probability right and wrong
# at rate 1/5, confidence at distance 1 rate 1/5, outcomes of 4 and 20
# errors (the controls) still returning no chain, and covering-radius with
# min-distance in one program walk the census once at 176,208 steps; up
# next is the outcome for the even weights 4 and 20, then closure xor,
# leaving the other substrate facts unsaid; no stored reading was retaken).

# Also 19 December 2026 (Phase 388 review: the local Phase 388 commit is
# reviewed before its push; no functional gap is found and no program line
# changes, the rate-1/10000 rule and the batch program agree (posterior
# 9999^(24-d) over the coset weight sum of 9999^(24-w), run from weights 24
# down to 0 with one running power of 9999), the census checks count 4096,
# minimum weight 8, the distance bound (YNMIN-1)/2 and the coset counter
# sum 4096, and the gcd loop reduces the fraction exactly; the stored run
# counts are unchanged and the 5 tests pass; the commit is amended and
# pushed; no held check, stored retake or Lean verification is claimed).

# Also 19 December 2026 (Phase 388: the `confidence` substrate fact at
# rate 1/10000 for distances 0..3 is said as GLM-BAT on the `machine-reading`
# line in `CARRIED_READ_STUDY.md` §7.32, with marks T1-T4, C1, C2 and P1
# declared before code and run; 6 questions are admitted with one
# certificate step computed and no carried step, values the four exact
# fractions, distance-0 programs 151,999 steps each, distance-1 programs
# 168,485 each, distance-2 program 176,647 and distance-3 program 180,799,
# largest 180,799 and all six sum to 998,414, a lie at the last step refused
# at step 1, no answer moving with the gate on and off, covering radius,
# closure xor, probability right at rate 1/5, outcomes of 4 and 20 errors
# and confidence at distance 1 rate 1/5 (the controls) still returning no
# chain, and two facts at distances 0 and 1 in one program walk the census
# once at 189,481 steps; up next is the covering radius substrate fact,
# leaving the other substrate facts unsaid; no stored reading was retaken).

# Also 19 December 2026 (Phase 387 review: the local Phase 387 commit is
# reviewed before its push; no functional gap is found and no program line
# changes, the rate-1/10000 rule and the batch program agree (right is the
# binomial sum over weights 0..3 with weights 9999^(24-w), refused is 1771
# times the weight-4 coset sum, wrong is 10000^24 minus both), the census
# checks count 4096, minimum weight 8, the weight-4 tie of 6, the coset
# sum 4096 and 1771 = C(24,4)/6, and the gcd loop reduces the fraction
# exactly; the wrong control in the pre-registration is recorded and
# fixed; the stored run counts are unchanged and the 5 tests pass; the
# commit is amended and pushed; no held check, stored retake or Lean
# verification is claimed).

# Also 19 December 2026 (Phase 387: the `probability` substrate fact at
# rate 1/10000 for right, wrong and refused is said as GLM-BAT on the
# `machine-reading` line in `CARRIED_READ_STUDY.md` §7.31, with marks
# T1-T4, C1, C2 and P1 declared before code and run; 6 questions are
# admitted with one certificate step computed and no carried step, values
# the three exact fractions, right programs 177,123 steps each, wrong
# programs 177,103 each and refused programs 177,038 each, largest 177,123
# and all six sum to 1,062,528, a lie at the last step refused at step 1,
# no answer moving with the gate on and off, covering radius, closure xor,
# confidence at distance 0 and 1 rate 1/10000, outcomes of 4 and 20 errors
# (the controls) still returning no chain, and two facts right and wrong in
# one program walk the census once at 178,169 steps; a control wrongly
# listing probability right at 1/1000 (already said in Phase 385) is
# replaced before the final run; up next is the `confidence` fact at rate
# 1/10000 for distances 0..3, leaving the other substrate facts unsaid; no
# stored reading was retaken).

# Also 19 December 2026 (Phase 386 review: the local Phase 386 commit is
# reviewed before its push; no functional gap is found and no program line
# changes, the rate-1/1000 rule and the batch program agree (posterior
# 999^(24-d) over the coset weight sum of 999^(24-w), run from weights 24
# down to 0 with one running power of 999), the census checks count 4096,
# minimum weight 8, the distance bound (YNMIN-1)/2 and the coset counter
# sum 4096, and the gcd loop reduces the fraction exactly; the stored run
# counts are unchanged and the 5 tests pass; the commit is amended and
# pushed; no held check, stored retake or Lean verification is claimed).

# Also 19 December 2026 (Phase 386: the `confidence` substrate fact at
# rate 1/1000 for distances 0..3 is said as GLM-BAT on the `machine-reading`
# line in `CARRIED_READ_STUDY.md` §7.30, with marks T1-T4, C1, C2 and P1
# declared before code and run; 6 questions are admitted with one
# certificate step computed and no carried step, values the four exact
# fractions, distance-0 programs 151,999 steps each, distance-1 programs
# 168,480 each, distance-2 program 176,632 and distance-3 program 180,659,
# largest 180,659 and all six sum to 998,249, a lie at the last step refused
# at step 1, no answer moving with the gate on and off, covering radius,
# closure xor, probability right at 1/10000, outcomes of 4 and 20 errors and
# confidence at distance 1 rate 1/10000 (the controls) still returning no
# chain, and two facts at distances 0 and 1 in one program walk the census
# once at 189,476 steps; up next is the `probability` substrate fact at
# rate 1/10000 for right, wrong and refused, then the `confidence` fact at
# rate 1/10000 for distances 0..3, leaving the other substrate facts unsaid;
# no stored reading was retaken).

# Also 19 December 2026 (Phase 385 review: the local Phase 385 commit is
# reviewed before its push; no functional gap is found and no program line
# changes, the rate-1/1000 rule and the batch program agree (right is the
# weighted binomial sum over weights 0..3, refused is 1771 times the
# weight-4 coset sum with weights 999^(24-w), wrong is 1000^24 minus both),
# the census checks count 4096, minimum weight 8, the weight-4 tie of 6,
# the coset sum 4096 and 1771 = C(24,4)/6, and the gcd loop reduces the
# fraction exactly; the stored run counts are unchanged and the 5 tests
# pass; the commit is amended and pushed; no held check, stored retake or
# Lean verification is claimed).

# Also 19 December 2026 (Phase 385: the `probability` substrate fact at
# rate 1/1000 for right, wrong and refused is said as GLM-BAT on the
# `machine-reading` line in `CARRIED_READ_STUDY.md` §7.29, with marks
# T1-T4, C1, C2 and P1 declared before code and run; 6 questions are
# admitted with one certificate step computed and no carried step, values
# the three exact fractions, right programs 176,913 steps each, wrong
# programs 176,943 each and refused programs 176,858 each, largest 176,943
# and all six sum to 1,061,428, a lie at the last step refused at step 1,
# no answer moving with the gate on and off, covering radius, closure xor
# and the probability questions right, wrong and refused at rate 1/10000
# (the control) still returning no chain, and two facts right and refused
# in one program walk the census once at 177,714 steps; up next is the
# `confidence` substrate fact at rate 1/1000 for distances 0..3, leaving
# the other substrate facts unsaid; no stored reading was retaken).

# Also 19 December 2026 (Phase 384 review: the local Phase 384 commit is
# reviewed before its push; no functional gap is found and no program line
# changes, the rate-1/100 rule and the batch program agree (99^(24-d) over
# the weighted coset sum, reduced by the gcd), the census count 4096,
# minimum weight 8, the distance bound and the coset sum 4096 are checked,
# and extra spaces in one `typed_ladder.py` docstring line are tidied; the
# stored run counts are unchanged and the 5 tests pass; the commit is
# amended and pushed; no held check, stored retake or Lean verification is
# claimed).

# Also 19 December 2026 (Phase 384: the `confidence` substrate fact at
# rate 1/100 for distances 0..3 is said as GLM-BAT on the `machine-reading`
# line in `CARRIED_READ_STUDY.md` §7.28, with marks T1-T4, C1, C2 and P1
# declared before code and run; 6 questions are admitted with one
# certificate step computed and no carried step, values the four exact
# fractions, distance-0 programs 151,849 steps each, distance-1 programs
# 168,255 each, distance-2 program 176,437 and distance-3 program 180,519,
# largest 180,519 and all six sum to 997,164, a lie at the last step refused
# at step 1, no answer moving with the gate on and off, covering radius,
# closure xor, probability right at 1/1000, outcomes of 4 and 20 errors and
# confidence at distance 1 rate 1/1000 (the controls) still returning no
# chain, and two facts at distances 0 and 1 in one program walk the census
# once at 189,101 steps; up next is the `probability` substrate fact at
# rate 1/1000 for right, wrong and refused, leaving the other substrate
# facts unsaid; no stored reading was retaken).

# Also 19 December 2026 (Phase 383 review: the local Phase 383 commit is
# reviewed before its push; no functional gap is found and no program line
# changes, the rate-1/100 rule and the batch program agree (right is the
# weighted binomial sum over weights 0..3, refused is 1771 times the
# weight-4 coset sum with weights 99^(24-w), wrong is 100^24 minus both),
# the census checks count 4096, minimum weight 8, the weight-4 tie of 6,
# the coset sum 4096 and 1771 = C(24,4)/6, and the gcd loop reduces the
# fraction exactly; the stored run counts are unchanged and the 5 tests
# pass; the commit is amended and pushed; no held check, stored retake or
# Lean verification is claimed).

# Also 19 December 2026 (Phase 383: the `probability` substrate fact at
# rate 1/100 for right, wrong and refused is said as GLM-BAT on the
# `machine-reading` line in `CARRIED_READ_STUDY.md` §7.27, with marks
# T1-T4, C1, C2 and P1 declared before code and run; 6 questions are
# admitted with one certificate step computed and no carried step, values
# the three exact fractions, right programs 176,688 steps each, wrong
# programs 176,728 each and refused programs 176,668 each, largest 176,728
# and all six sum to 1,060,168, a lie at the last step refused at step 1,
# no answer moving with the gate on and off, covering radius, closure xor
# and the probability questions right, wrong and refused at rate 1/1000
# (the control) still returning no chain, and two facts right and refused
# in one program walk the census once at 177,299 steps; up next is the
# `confidence` substrate fact at rate 1/100 for distances 0..3, leaving
# the other substrate facts unsaid; no stored reading was retaken).

# Also 19 December 2026 (Phase 382 review: the local Phase 382 commit is
# reviewed before its push; no functional gap is found and no program line
# changes, the rate-1/10 rule and the batch program agree (9^(24-d) over
# the weighted coset sum, reduced by the gcd), the census count 4096,
# minimum weight 8, the distance bound and the coset sum 4096 are checked,
# and one over-indented line in `carried_read.py` and extra spaces in one
# `typed_ladder.py` docstring line are tidied; the stored run counts are
# unchanged and the 5 tests pass; the commit is amended and pushed; no held
# check, stored retake or Lean verification is claimed).

# Also 19 December 2026 (Phase 382: the `confidence` substrate fact at
# rate 1/10 for distances 0..3 is said as GLM-BAT on the `machine-reading`
# line in `CARRIED_READ_STUDY.md` §7.26, with marks T1-T4, C1, C2 and P1
# declared before code and run; 6 questions are admitted with one
# certificate step computed and no carried step, values the four exact
# fractions, distance-0 programs 151,749 steps each, distance-1 programs
# 168,095 each, distance-2 program 176,277 and distance-3 program 180,404,
# largest 180,404 and all six sum to 996,369, a lie at the last step refused
# at step 1, no answer moving with the gate on and off, covering radius,
# closure xor, probability right at 1/100, outcomes of 4 and 20 errors and
# confidence at distance 1 rate 1/100 (the controls) still returning no
# chain, and two facts at distances 0 and 1 in one program walk the census
# once at 188,841 steps; up next is the `probability` substrate fact at
# rate 1/100 for right, wrong and refused, leaving the other substrate
# facts unsaid; no stored reading was retaken).

# Also 19 December 2026 (Phase 381 review: the local Phase 381 commit is
# reviewed before its push; no functional gap is found and no program line
# changes, the rate-1/10 rule and the batch program agree (right is the
# weighted binomial sum over weights 0..3, refused is 1771 times the
# weight-4 coset sum with weights 9^(24-w), wrong is 10^24 minus both), the
# census checks count 4096, minimum weight 8, the weight-4 tie of 6, the
# coset sum 4096 and 1771 = C(24,4)/6, and the gcd loop reduces the fraction
# exactly; the stored run counts are unchanged and the 5 tests pass; the
# commit is amended and pushed; no held check, stored retake or Lean
# verification is claimed).

# Also 19 December 2026 (Phase 381: the `probability` substrate fact at
# rate 1/10 for right, wrong and refused is said as GLM-BAT on the
# `machine-reading` line in `CARRIED_READ_STUDY.md` §7.25, with marks
# T1-T4, C1, C2 and P1 declared before code and run; 6 questions are
# admitted with one certificate step computed and no carried step, values
# the three exact fractions, right programs 176,458 steps each, wrong
# programs 176,488 each and refused programs 176,533 each, largest 176,533
# and all six sum to 1,058,958, a lie at the last step refused at step 1,
# no answer moving with the gate on and off, covering radius, closure xor
# and the probability questions right, wrong and refused at rate 1/100
# (the control) still returning no chain, and two facts right and refused
# in one program walk the census once at 176,934 steps; the C1 control was
# corrected from rate 1/2 (already said by Phase 380) to rate 1/100 before
# the final run; up next is the `confidence` substrate fact at rate 1/10
# for distances 0..3, leaving the other substrate facts unsaid; no stored
# reading was retaken).

# Also 19 December 2026 (Phase 380 review: the local Phase 380 commit is
# reviewed before its push; no functional gap is found and no program line
# changes, the rate-1/2 rule and the batch program agree (right is the 2325
# words of weight at most 3, refused is the 1771 weight-4 cosets of 4096
# words each, wrong is 2^24 minus both), the census checks count 4096,
# minimum weight 8, the weight-4 tie of 6, the coset sum 4096 and 1771 =
# C(24,4)/6, and the gcd loop reduces the fraction exactly; the stored run
# counts are unchanged and the 5 tests pass; the commit is amended and
# pushed; no held check, stored retake or Lean verification is claimed).

# Also 19 December 2026 (Phase 380: the `probability` substrate fact at
# rate 1/2 for right, wrong and refused is said as GLM-BAT on the
# `machine-reading` line in `CARRIED_READ_STUDY.md` §7.24, with marks
# T1-T4, C1, C2 and P1 declared before code and run; 6 questions are
# admitted with one certificate step computed and no carried step, values
# the three exact fractions (right 2325/16777216, wrong 9520875/16777216,
# refused 1771/4096), right programs 176,228 steps each, wrong programs
# 176,303 each and refused programs 176,233 each, largest 176,303 and all
# six sum to 1,057,528, a lie at the last step refused at step 1, no answer
# moving with the gate on and off, covering radius, closure xor and the
# probability questions right, wrong and refused at rate 1/10 (the old
# control) still returning no chain, and two facts right and refused in one
# program walk the census once at 176,404 steps; up next is the
# `probability` substrate fact at rate 1/10 for the outcomes right, wrong
# and refused, leaving the other substrate facts unsaid; no stored reading
# was retaken).

# Also 19 December 2026 (Phase 379 review: the local Phase 379 commit is
# reviewed before its push; no functional gap is found and no program line
# changes, the census weight-4 coset counters and the gcd reduction have no
# dead or repeated line, one wording in `CARRIED_READ_STUDY.md` §7.23 about
# the plan's two arguments and the three detail arguments is made exact,
# the stored run counts are unchanged and the 5 tests pass; the commit is
# amended and pushed; no held check, stored retake or Lean verification is
# claimed).

# Also 19 December 2026 (Phase 379: the `probability` substrate fact at
# rate 1/4 for right, wrong and refused is said as GLM-BAT on the
# `machine-reading` line in `CARRIED_READ_STUDY.md` §7.23, with marks
# T1-T4, C1, C2 and P1 declared before code and run; 6 questions are
# admitted with one certificate step computed and no carried step, values
# the three exact fractions, right programs 176,418 steps each, wrong
# programs 176,433 each and refused programs 176,388 each, largest 176,433
# and all six sum to 1,058,478, a lie at the last step refused at step 1,
# no answer moving with the gate on and off, covering radius, closure xor
# and the probability questions right, wrong and refused at rates 1/10 and
# 1/2 (the old controls) still returning no chain, and two facts right and
# refused in one program walk the census once at 176,749 steps; up next is
# the `probability` substrate fact at rate 1/2 for the outcomes right,
# wrong and refused, leaving the old control at rate 1/10 unsaid; no stored
# reading was retaken).

# Also 19 December 2026 (Phase 378 review: the local Phase 378 commit is
# reviewed before its push; no functional gap is found, the coset weight
# counters and the gcd reduction have no dead or repeated line, the stored
# run counts are unchanged and the 5 tests pass; one overlong docstring
# line in `typed_ladder.py` is wrapped; the commit is amended and pushed;
# no held check, stored retake or Lean verification is claimed).

# Also 19 December 2026 (Phase 378: the `confidence` substrate fact at
# rate 1/4 for distances 0..3 is said as GLM-BAT on the `machine-reading`
# line in `CARRIED_READ_STUDY.md` §7.22, with marks T1-T4, C1, C2 and P1
# declared before code and run; 6 questions are admitted with one
# certificate step computed and no carried step, values the four exact
# fractions, distance-0 programs 151,684 steps each, distance-1 programs
# 168,020 each, distance-2 program 176,212 and distance-3 program 180,289,
# largest 180,289 and all six sum to 995,909, a lie at the last step
# refused at step 1, no answer moving with the gate on and off, covering
# radius, closure xor, probability at 1/10, an outcome of 4 errors, an
# outcome of 20 errors and confidence at 1/10 (the old control) still
# returning no chain, and two facts at distances 0 and 1 in one program
# walk the census once at 188,701 steps; up next is the `probability`
# substrate fact at rate 1/4 for the outcomes right, wrong and refused,
# leaving the old controls at rates 1/10 and 1/2 unsaid; no stored reading
# was retaken).

# Also 19 December 2026 (Phase 377 review: the local Phase 377 commit is
# reviewed before its push; no functional gap is found, the shared coset
# distance and the e2/e4 counters have no dead or repeated line, the stored
# run counts are unchanged and the 5 tests pass; the commit is amended and
# pushed; no held check, stored retake or Lean verification is claimed).

# Also 19 December 2026 (Phase 377: the `outcome` substrate fact for the
# even weights 6..18 is said as GLM-BAT on the `machine-reading` line in
# `CARRIED_READ_STUDY.md` §7.21, with marks T1-T4, C1, C2 and P1 declared
# before code and run; 10 questions are admitted with one certificate step
# computed and no carried step, value mixed, each program 159,681 steps,
# largest 159,681 and all ten sum to 1,596,810, a lie at the last step
# refused at step 1, no answer moving with the gate on and off, covering
# radius, closure xor, probability at 1/10, an outcome of 4 errors, an
# outcome of 20 errors and confidence at 1/10 still returning no chain, and
# two facts at weights 6 and 18 in one program walk the census once at
# 167,883 steps; up next is `confidence` at rate 1/4 for distances 0..3; no
# stored reading was retaken).

# Also 19 December 2026 (Phase 376 review: the local Phase 376 commit is
# reviewed before its push; no functional gap was found; the descent rule
# uses the exact flip-weight formula over the 12 parity columns and skips
# the 12 unit columns (they give weight 5 or 7), so each program falls from
# 387 to 64 steps, largest 64, both sum to 128 and C2 126, with all marks
# still met; the 5 tests pass and the commit is amended and pushed; no held
# check, stored retake or Lean verification is claimed).

# Also 19 December 2026 (Phase 376: the `descent` substrate fact is said as
# GLM-BAT on the `machine-reading` line in `CARRIED_READ_STUDY.md` §7.20,
# with marks T1-T4, C1, C2 and P1 declared before code and run; 2 questions
# are admitted with one certificate step computed and no carried step, value
# False, each program 387 steps, largest 387 and both sum to 774, a lie at
# the last step refused at step 1, no answer moving with the gate on and off,
# covering radius, closure xor, probability at 1/10, an outcome of 20 errors
# and confidence at 1/10 still returning no chain, and two facts in one
# program compute and admit both steps at 772 steps; up next is `outcome` for
# the even weights 6..18, leaving the old controls 4 and 20 unsaid; no stored
# reading was retaken).

# Also 19 December 2026 (Phase 375 review: the local Phase 375 commit is
# reviewed before its push; no functional gap was found; one redundant
# positive-remainder program line is removed because the weight-4 equality
# already fails when the remainder is not positive, so each program falls
# from 131,105 to 131,104 steps, largest 131,104, all six sum to 786,624 and
# C2 131,205, with all marks still met; the 5 tests pass and the commit is
# amended and pushed; no held check, stored retake or Lean verification is
# claimed).

# Also 19 December 2026 (Phase 375: the `unique-fraction` substrate fact is
# said as GLM-BAT on the `machine-reading` line in
# `CARRIED_READ_STUDY.md` §7.19, with marks T1-T4, C1, C2 and P1 declared
# before code and run; 6 questions are admitted with one certificate step
# computed and no carried step, value 2325/4096, each program 131,105 steps,
# largest 131,105 and all six sum to 786,630, a lie at the last step
# refused at step 1, no answer moving with the gate on and off, covering
# radius, closure xor, probability at 1/10, an outcome of 20 errors and
# confidence at 1/10 still returning no chain, and two facts in one program
# walking the census once at 131,207 steps; up next is the `descent`
# substrate fact; no stored reading was retaken).

# Also 19 December 2026 (Phase 374 review: the local Phase 374 commit is
# reviewed before its push; no functional gap was found; one redundant
# lower-bound program line is removed, so each program falls from 131,014 to
# 131,013 steps, largest 131,013, all six sum 786,078 and C2 131,023, with
# all marks still met; the 5 tests pass and the commit is amended and pushed;
# no held check, stored retake or Lean verification is claimed).

# Also 19 December 2026 (Phase 374: the `confidence` substrate fact at rate
# 1/2 for distances 0..3 is said as GLM-BAT on the `machine-reading` line in
# `CARRIED_READ_STUDY.md` §7.18, with marks T1-T4, C1, C2 and P1 declared
# before code and run; 6 questions are admitted with one certificate step
# computed and no carried step, value 1/4096, each program 131,014 steps,
# largest 131,014 and all six sum to 786,084, a lie at the last step
# refused at step 1, no answer moving with the gate on and off, covering
# radius, closure xor, probability at 1/10, an outcome of 20 errors and
# confidence at 1/10 still returning no chain, and two facts in one program
# walking the census once at 131,025 steps; confidence at other rates and
# distances stays unsaid; no stored reading was retaken).

# Also 19 December 2026 (Phase 373 review: the local Phase 373 commit is
# reviewed before its push; no functional gap was found and no generated
# program line changes; the `carried_read` module summary now names Phases
# 369 to 373; the counts stay each program 143,459 steps, largest 143,459,
# all eight sum 1,147,672 and C2 143,627 with all marks still met; the 5
# tests pass and the commit is amended and pushed; no held check, stored
# retake or Lean verification is claimed).

# Also 19 December 2026 (Phase 373: the `outcome` substrate fact for the odd
# weights 5..19 is said as GLM-BAT on the `machine-reading` line in
# `CARRIED_READ_STUDY.md` §7.17, with marks T1-T4, C1, C2 and P1 declared
# before code and run; 8 questions are admitted with one certificate step
# computed and no carried step, value wrong, each program 143,459 steps,
# largest 143,459 and all eight sum to 1,147,672, a lie at the last step
# refused at step 1, no answer moving with the gate on and off, covering
# radius, closure xor, probability at 1/10 and an outcome of 20 errors still
# returning no chain, and two facts in one program walking the census once at
# 143,627 steps; every odd weight from 5 to 19 is said, the even weights 4..20
# stay unsaid; no stored reading was retaken).

# Also 19 December 2026 (Phase 372 review: the local Phase 372 commit is
# reviewed before its push; no functional gap was found and no generated
# program line changes; the `carried_read` module summary now names Phases
# 369 to 372; the counts stay 131,018 for AND, 131,024 for OR, largest
# 131,024, sum 524,084 and C2 135,135 with all marks still met; the 5 tests
# pass and the commit is amended and pushed).

# Also 19 December 2026 (Phase 372: the `closure` substrate fact for AND and
# OR is said as GLM-BAT on the `machine-reading` line in
# `CARRIED_READ_STUDY.md` §7.16, with marks T1-T4, C1, C2 and P1 declared
# before code and run; 4 questions are admitted with one certificate step
# computed and no carried step, value not always, AND programs 131,018 steps
# each and OR programs 131,024 steps each, largest 131,024 and all four sum
# to 524,084, a lie at the last step refused at step 1, no answer moving with
# the gate on and off, covering radius, closure xor, probability at 1/10 and
# an outcome of 20 errors still returning no chain, and two facts in one
# program walking the census once at 135,135 steps; closure xor stays unsaid;
# no stored reading was retaken).

# Also 19 December 2026 (Phase 371 review: the local Phase 371 commit is
# reviewed before its push; no functional gap was found; three redundant
# complement-weight and radius program lines are removed, so each program
# falls from 135,110 to 135,107 steps, largest 135,107 and all five sum to
# 675,535, C2 135,114, and the `typed_ladder` docstring now names `outcome`
# and `probability`; all marks stay met; the 5 tests pass and the commit is
# amended and pushed).

# Also 19 December 2026 (Phase 371: the `outcome` substrate fact at weights
# 21..24 is said as GLM-BAT on the `machine-reading` line in
# `CARRIED_READ_STUDY.md` §7.15, with marks T1-T4, C1, C2 and P1 declared
# before code and run; 5 questions are admitted with one certificate step
# computed and no carried step, value wrong, each program 135,110 steps,
# largest 135,110 and all five sum to 675,550, a lie at the last step refused
# at step 1, no answer moving with the gate on and off, covering radius,
# closure xor, probability at 1/10 and an outcome of 20 errors still returning
# no chain, and two facts in one program walking the census once at 135,117
# steps; outcomes for weights 4..20 stay unsaid; no stored reading was
# retaken).

# Also 19 December 2026 (Phase 370 review: the local Phase 370 commit is
# reviewed before its push; no functional gap was found; two rate checks are
# merged into one check that accepts only 0 and 1, no generated program line
# changes, and the re-read counts stay at 6 for rate 0, 131,010 for rate 1,
# largest 131,010, sum 393,042 and C2 131,017 with all marks still met; the 5
# tests pass and the commit is amended and pushed).

# Also 19 December 2026 (Phase 370: the `probability` substrate fact at
# bit-flip rates 0 and 1 is said as GLM-BAT on the `machine-reading` line in
# `CARRIED_READ_STUDY.md` §7.14, with marks T1-T4, C1, C2 and P1 declared
# before code and run; 5 questions are admitted with one certificate step
# computed and no carried step, values 1, 0, 0, 1 and 0, rate-0 programs 6
# steps each, rate-1 programs 131,010 steps each, largest 131,010 and all
# five sum to 393,042, a lie at the last step refused at step 1, no answer
# moving with the gate on and off, covering radius, closure xor, probability
# at 1/10 and probability at 1/2 still returning no chain, and two facts in
# one program walking the census once at 131,017 steps; probabilities at
# rates strictly between 0 and 1 stay unsaid; no stored reading was retaken).

# Also 19 December 2026 (Phase 369 review: the local Phase 369 commit is
# reviewed before its push; no functional gap was found; one redundant
# lower-bound program line is removed, so each program falls from 131,014 to
# 131,013 steps, largest 131,013 and sum 655,065, C2 131,020, with all marks
# still met; the 5 tests pass and the commit is amended and pushed).

# Also 19 December 2026 (Phase 369: the `outcome` substrate fact for 0..3
# errors is said as GLM-BAT on the `machine-reading` line in
# `CARRIED_READ_STUDY.md` §7.13, with marks T1-T4, C1, C2 and P1 declared
# before code and run; 5 questions are admitted with one certificate step
# computed and no carried step, value right, each program 131,014 steps,
# largest 131,014 and all five sum to 655,070, a lie at the last step refused
# at step 1, no answer moving with the gate on and off, covering radius,
# closure xor, probability and an outcome of 4 errors still returning no
# chain, and two facts in one program walking the census once at 131,021
# steps; outcomes for weights 4..24 stay unsaid; no stored reading was
# retaken).

# Also 19 December 2026 (Phase 368 review: the local Phase 368 commit is
# reviewed before its push; no functional gap was found; five redundant
# rate-bound program lines are removed, so the rate-0 program falls from 11 to
# 6 steps and the other programs by 5; the re-read counts are 143,297 for each
# rate strictly between 0 and 1, 131,010 for rate 1, largest 143,297 and sum
# 560,907, C2 143,304, with all marks still met; the 5 tests pass and the
# commit is amended and pushed).

# Also 19 December 2026 (Phase 368: the `always-right` substrate fact is said
# as GLM-BAT on the `machine-reading` line in `CARRIED_READ_STUDY.md` §7.12,
# with marks T1-T4, C1, C2 and P1 declared before code and run; 5 questions
# are admitted with one certificate step computed and no carried step, values
# False for 1/10, 3/100, 1 percent and 1 and True for 0, largest program
# 143,302 steps and all five sum to 560,932, a lie at the last step refused at
# step 1, no answer moving with the gate on and off, covering radius, closure
# xor and probability still returning no chain, and two facts in one program
# walking the census once at 143,309 steps; no stored reading was retaken).

# Also 19 December 2026 (Phase 367 review: the local Phase 367 commit is
# reviewed before its push; no functional gap was found in the four questions,
# the seven marks or the rule; one wording slip in the rule is corrected and
# the first-run history is removed from the `tool_machine` census docstring
# (the study keeps it); the 5 tests pass and the commit is amended and pushed).

# Also 19 December 2026 (Phase 367: the `corrects` substrate fact is said as
# GLM-BAT on the `machine-reading` line in `CARRIED_READ_STUDY.md` §7.11, with
# marks T1-T4, C1, C2 and P1 declared before code and run; 4 questions are
# admitted with one certificate step computed and no carried step, value 3,
# largest program 143,298 steps and all four sum to 573,192, a lie at the last
# step refused at step 1, no answer moving with the gate on and off, covering
# radius, closure xor and probability still returning no chain, and two facts
# in one program walking the census once at 143,305 steps; the first run halted
# at exit 2 because the census does not walk the all-zero word, and the
# distance-4 counter now starts at 1 for it; no stored reading was retaken).

# Also 18 December 2026 (Phase 366 review: the local Phase 366 commit is
# reviewed before its push; the stale factorise control in
# `test_typed_certificates.py` (expecting `factorise 998244353` unsaid) is
# moved above 10^9 to `factorise 1000000007`, and its docstring and README row
# now name the 10^9 bound; no functional gap was found and no other test used
# the 10^8 bound; no stored reading was retaken).

# Also 18 December 2026 (Phase 366: the trial-division bound for prime and
# factorise is raised from 10^8 to 10^9 on the `machine-reading` line in
# `CARRIED_READ_STUDY.md` §7.10, with marks T1-T4, C1, C2 and P1 declared
# before the run; 9 questions (five factorise and four prime near the bound)
# are admitted with the literal read and last step computed, no carried step,
# largest program 189,755 steps and all nine sum to 762,537, a lie at the last
# step refused at step 2, no answer moving with the gate on and off, factorise
# above 10^9 returning no chain, and a composite-factor witness above the old
# bound halting at exit 2; the stale codewords control in
# `test_typed_factorisations.py` is corrected to covering radius; no stored
# reading was retaken).

# Also 18 December 2026 (Phase 365: the rest of the Golay codeword weights
# 1-24 are said as GLM-BAT on the `machine-reading` line in
# `CARRIED_READ_STUDY.md` §7.9, with marks T1-T4, C1, C2 and P1 declared
# before the run; 6 questions (weight 24 -> 1; weights 6, 1, 4, 17 and 23 ->
# 0) are admitted with no carried step, each program 131,009 steps, largest
# 131,009 and all six sum to 786,054, a lie at the last step refused at step
# 1, no answer moving with the gate on and off, covering radius, closure xor
# and probability still returning no chain, and two new weights walking the
# census once; no stored reading was retaken).

# Also 18 December 2026 (Phase 364: a declared slice of the typed planner's
# substrate facts is said as GLM-BAT on the `machine-reading` line in
# `CARRIED_READ_STUDY.md` §7.8, with marks T1-T4, C1, C2 and P1 declared
# before the run; 10 questions (codewords, rate, octads, dodecads, weight 16,
# weight 0, min-distance, perfect 24/23, kissing) are admitted with no carried
# step, largest program 131,011 steps, a lie at the last step refused at step
# 1, no answer moving with the gate on and off, the other substrate facts
# returning no chain, and two facts in one program walking the census once).

# Also 18 December 2026 (Phase 363: GLM-BAT counts the origin Leech shell on the
# `machine-reading` line in `TOOL_MACHINE_STUDY.md` §7.4.7, with marks T1-T4,
# C1 and C2 declared before the run; `entry shell_counts 0` -> 1 from the
# lattice's definition alone with no Golay census read, 33 steps in a one-step
# plan, wrong claims 0 and 2 refused, the G1 control moved to norm 14 (key 56)
# and still carried, and no stored reading was retaken).

# Also 18 December 2026 (Phase 362: the typed planner's factorise certificate
# plans are said as GLM-BAT chains on the `machine-reading` line in
# `CARRIED_READ_STUDY.md` §7.7, with marks T1-T4, C1, C2 and P1 declared
# before the run; 8 factorise questions at or below 10^8 are admitted with no
# carried step, the input read from the question and one `certificate` step
# whose offered prime factors the machine checks by trial division, strict
# order and product and writes the answer text from (caret included), largest
# program 60,017 steps, a lie at the last step refused at its step, three
# witness lies halted at exit 2, all eight answers unchanged with the gate on
# and off, column-3 scripts verify, and factorise above 10^8 and substrate
# facts stay unsaid; no stored reading was retaken).

# Also 18 December 2026 (Phase 361: the typed planner's linear and Bezout
# certificate plans are said as GLM-BAT chains on the `machine-reading` line
# in `CARRIED_READ_STUDY.md` §7.6, with marks T1-T5, C1, C2 and P1 declared
# before the run; 5 linear questions and 4 Bezout identities are admitted with
# no carried step, the inputs read from the question and one `certificate` step
# whose offered witness the machine checks and writes the answer text from,
# largest program 69 steps, a lie at the last step refused at its step, witness
# and input lies halted at exit 2, all nine answers unchanged with the gate on
# and off, and factorise and substrate stay unsaid; no stored reading was
# retaken).

# Also 18 December 2026 (Phase 360: the typed planner's ordering and extremum
# plans are said as GLM-BAT chains on the `machine-reading` line in
# `FOLD_MACHINE_STUDY.md` §7.7, with marks T1-T5, C1, C2 and P1 declared before
# the run; 12 ordering plans (two register lookups and the exact comparative
# writing `winner=<word>` or `equal`, a mapping coordinate read as a dotted
# register line) and 2 extremum plans (118 lookups and the `top` fold) are
# admitted with no carried step, largest program 1,496 steps, a lie at the last
# step refused at its step, a lookup lie halted at exit 2, the gate on and off
# leaves all 225 questions of the six sets unchanged, and linear, Bezout,
# factorise and substrate plans stay unsaid; no stored reading was retaken).

# Also 18 December 2026 (Phase 359: GLM-BAT counts the fifth Leech shell on the
# `machine-reading` line in `TOOL_MACHINE_STUDY.md` §7.4.6, with marks T1-T5, C1
# and C2 declared before the run; `entry shell_counts 48` -> 34,417,656,000 at
# 131,038 steps in a plan, the same counters as the third shell, the origin
# shell (norm 0) stays carried, and no stored reading was retaken).

# Also 18 December 2026 (Phase 358: GLM-BAT counts the fourth Leech shell on the
# `machine-reading` line in `TOOL_MACHINE_STUDY.md` §7.4.5, with marks T1-T5, C1
# and C2 declared before the run; `entry shell_counts 40` -> 4,629,381,120 at
# 135,135 steps in a plan, the census writes its weight-16 counter only when a
# rule reads it, the shells beyond the fourth stay with the tool, and no stored
# reading was retaken).

# Also 18 December 2026 (Phase 357: GLM-BAT counts the third Leech shell on the
# `machine-reading` line in `TOOL_MACHINE_STUDY.md` §7.4.4, with marks T1-T5, C1
# and C2 declared before the run; `entry shell_counts 32` -> 398,034,000 at 131,038
# steps in a plan, the shells beyond the third stay with the tool, and no stored
# reading was retaken).

# Also 23 December 2026 (Phase 479: `WIRING_ROUND_STUDY.md` closes the wiring round -- VNA traces and RGB audio/puzzle inputs wired as exact answer surfaces, wiring census clean at 385 modules / 309 reached / 76 declared / 0 undeclared / 0 stale, availability census added, language pins and stored reports leveled to 1,870 records; marks R1-R8 met 8/8).

# Also 23 December 2026 (Phase 480 pre-registration: CARRIED_READ_STUDY.md §7.48 declares the rate-1/6 slice of the probability and confidence substrate facts as GLM-BAT, and the source-grounded reach refusal frame `source-refusal`, with marks T1-T4, C1, C2, R1-R3, P1 and E1, before any code edit; the holds, calibration gates G1-G3 and the iron catch test stay unchanged).

# Also 23 December 2026 (Phase 480: CARRIED_READ_STUDY.md §7.48 measured -- the rate-1/6 probability and confidence slice is said as GLM-BAT in seven declared questions, and the source-refusal frame refuses the five declared sky wordings naming the four source tables and 184 rows; marks T1-T4, C1, C2, R1-R3, P1 and E1 met 11 of 11, with the pre-registered grammar-alone wording corrected to 1 wrong canonical; no held check run).

# Also 23 December 2026 (Phase 481 pre-registration, commit c5d0a3a3: COLOUR_INDUCTION_STUDY.md §10 declares three exact families on the seen 50 stored ARC tasks -- `scale_by_distinct`, `bar_of_cells` and `row_marker_colour` -- with marks V1-V5 and E1; no held-out claim, no held check run).

# Also 23 December 2026 (Phase 481: COLOUR_INDUCTION_STUDY.md §10 measured -- the widened solver answers 5 of the 50 seen stored ARC tasks right with 0 wrong and 45 refused; the retaken report is fresh at 9 of 12 marks (R2, R3 now met; C3, C4, L missed); V1, V2, V4, V5, E1 met and V3 missed (10 `count_bar` queries wrong outside the vocabulary); ARC_AGI G6 and test_arc_agi restated, dated; no held check run).

# Also 23 December 2026 (Phase 487 pre-registration: COLOUR_CONVERSATION_FULL_STUDY.md declares the colour conversation over the 1,080 in-vocabulary queries after the Phase 486 route fix -- enclosed_fill seed 3008 answered right with no question, balanced 1,060 right, 0 wrong, 20 governed refused -- and the language pin level to the live 1,876 records, under marks M1-M8, P1-P4 and E1 before any code edit; no held-out claim, holds and calibration gates G1-G3 and the iron catch test unchanged).

# Also 23 December 2026 (Phase 487: COLOUR_CONVERSATION_FULL_STUDY.md measured -- 9 of 9 report marks met (M1-M8 and E1) and all 13 study marks met: the conversation over the 1,080 queries answers 1,060 right, 0 wrong and 20 governed refused (15 untested, 5 unsolved); answered baseline 938 right, 0 wrong, 0 refused; 123 questions on 122 tasks (111 to settle, 12 to read), 0 on 958 non-refusals; 123 replies, 122 right, 0 wrong, 0 still refused; 123 of 123 bindings and rewrites clean; enclosed_fill seed 3008 right with no question; fixed dialogues, stack scripts, non-grid controls, fixed tool tasks and ask loop unchanged; Phase 485 report unchanged at 1,059 right, 21 refused; Phase 486 report unchanged; Phase 481 report fresh with figures unchanged; new report _derived/colour_conversation_full_report.json stored 23 December 2026; language pins leveled to 1,876 records (45 prose, 541 YAML including 362 study manifests, 87 derivations, 1,290 structured), yaml_tag_tasks YAML_MINIMUM 541 and STUDY_MINIMUM 362, nl_composition_tasks yaml 541, 12 language test files and wiring test re-pinned, 12 stored language reports re-taken and fresh; no held check run).

# Also 24 December 2026 (Phase 505 pre-registration: COLOUR_INDUCTION_STUDY.md §28 fixes the shipping decision rule for the two measured candidates of §27 -- `CANDIDATE_HALF` (`half_logic_zero`) and the readable fitted probe -- with its probes disclosed and marks H1-H5 and E1 before any code edit; no held-out claim, holds and calibration gates G1-G3 and the iron catch test unchanged).

# Also 24 December 2026 (Phase 505: COLOUR_INDUCTION_STUDY.md §28 measured -- both candidates ship; `half_logic_zero` joins `FITTED` as its 10th family (`FITTED_LEGACY` 9) and answers the 5 governed unsolved rows right in 0 asks; the readable fitted probe becomes the `untested` path of `ask_choice`, `ask_text` and `ask_loop` (`governed_probes=True` default; `governed_probes=False` keeps Phase 503) and answers the 15 untested rows right in 15 asks; full shipped ask 1,350 right, 0 wrong, 0 refused in 164 asks and outside 0/0/450 in 91 asks; stored `governed_shipping` block added; §18-§27 blocks and stored `_derived` reports unchanged with legacy controls; report fresh at 6725041b…e4b8, 11 of 12 marks with only L missed; focused tests 109, 34 in `test_colour_induction.py`; no held check run).
```

---

## Work register next-field notes moved from WORK.yaml

*The round-by-round detail that had accumulated in the `next` fields of WORK.yaml, and the long active-task focus, moved here on 24 December 2026; each `next` now states only what is next, and the full text is preserved as written.*

### Active task focus (rule-induction, Phase 505)

Phase 505 is measured (24 December 2026) in `COLOUR_INDUCTION_STUDY.md` §28 under marks H1–H5 and E1, 6 of 6 met: both measured candidates ship. `CANDIDATE_HALF` (`half_logic_zero`) joins `FITTED` as its 10th family (`FITTED_LEGACY` keeps the 9 pre-Phase-505 families; `operators()` 35, `chain_steps()` 11 unchanged): it answers the 5 governed `unsolved` rows right in 0 asks (5 right, 0 wrong, 15 refused on the 20; in vocabulary 1,188 right, 0 wrong, 162 refused; outside 0/0/450; ARC 10/0/40 seen). The readable fitted probe ships as the `untested` path of `ask_choice`, `ask_text` and `ask_loop` (`governed_probes=True` default; `governed_probes=False` with `FITTED_LEGACY` keeps Phase 503): with the family shipped it answers the 15 `untested` rows right in 15 asks (20 right, 0 wrong, 0 refused, 15 asks on the 20), the full shipped ask over 1,350 gives 1,350 right, 0 wrong, 0 refused, 164 asks (histogram `{"1": 160, "2": 2}`), and outside 450 gives 0 right, 0 wrong, 450 refused, 91 asks; ARC 10/0/40 with 0 probes. The §18–§27 stored blocks keep their legacy controls and stay numerically identical to Phase 504; stored `governed_shipping` block added; report fresh at digest 6725041b…e4b8, 11 of 12 marks with only L missed; focused tests 109, 34 in `test_colour_induction.py`; iron catch test unchanged.

### platform

Reviewed 21 December 2026 (Phase 437, DIMENSIONS_REQUEST_STUDY §8.10; amended for the owner's direction): P0, P1 and P3 done; P2 Lean and the corpus checks are set aside by the owner as too large for this workspace; P4 folder reads: only cent_compiler_v12/tests and six named folders of absorbed items are unread; the items at study drafted have only owner-decided or owner-set-aside work, and ubp_system_kb and ubp_lang_kb_combined_v4 are on hold by the owner's instruction of 16 December 2026 and are not work items; the next development work is the reasoning gaps in AIM.md and BUILD_ORDER.md; P5 (the chat surface: the carriers the evaluation's questions name) open; P6 ongoing.

### machine-reading

Phase 480 closed §7.48 (marks T1-T4, C1, C2, R1-R3, P1 and E1 met 11 of 11, 23 December 2026): the `probability` (right, wrong, refused) and `confidence` (distances 0..3) substrate facts at bit-flip rate 1/6 are said as GLM-BAT certificate chains in seven declared questions (values 1968860626220703125/4738381338321616896, 135058510117950419/526486815369068544, 379393095956875/1156831381426176, 59604644775390625/59721088187109376, 2384185791015625/2426206139109376, 95367431640625/109509593829376 and 3814697265625/8213064011776; programs 176,468, 176,423, 176,423, 151,719, 168,085, 176,287 and 180,324 machine steps; a lie at the last step refused at step 1; gate unchanged; six rate-1/7 controls no chain; two facts one census at 176,834 steps), and the new frame `source-refusal` refuses the five declared sky wordings naming the 4 declared source tables (184 rows: element, molecule, fixed_point, substance_point) and the cause word "no register"; reach stays 33 of 34, 0 wrong, 1 refused with the refusal read by the typed planner under plan `source-refusal` and empty faculty, plans named 24/25, grammar-alone probe unchanged (2 correct, 1 wrong, 31 refused canonical / 2 correct, 0 wrong, 32 refused paraphrased). The named substrate rate list stays complete; other rates such as 1/7 and the prime above 10^9 stay unsaid. Up next: parked owner items only -- calibration gates G1-G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`, `formula_wheel` Priority 2 blind ranking, `rgb_study` retakes/PCM decode, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.

### corpus-fine

The perspective module is reviewed and cut (12 December 2026, RGB_STUDY §19): five things were wrong in the code and none in the figures -- a guard that walked 12.6 million elements to find two numbers, the views as two hand-written dictionaries, two row fields that were true by construction so mark P4 read its own construction, a mark that searched the rows per checkpoint, and a last-row lookup by comprehension. P4 is now a tiling check, the take is re-taken and all four marks hold. Earlier: U4 is re-taken (12 December 2026, RGB_STUDY §18): the whole evaluation run held 245 cases and passed 240; four of the five failures were timeouts under load and each passes alone (report-measure 220.4 s, report-denotations 149.1 s, report-relay 201.6 s, report-anonymous 177.4 s), and the fifth was a stale pin -- report-capabilities asked for 33 probes where the report has given 36 since the three vision probes of 9 December 2026, and the pin now carries 36. Every case passes; R4 is amended, not met, because the address answer changed on purpose. Next: R2 is dropped by the owner's word (cost is not the goal), so the RGB line's open marks are none but its prose; the line waits on the owner for absorption. Earlier: R3 is taken and met (12 December 2026, RGB_STUDY §17): one declared read perspective on the corpus's own address stream -- 6,316,267 elements, both views inverting exactly, boundaries preserved, and the delta view LOSING, 3,050,461 hits of 5,526,734 against the absolute view's 3,654,943 (66.1%), at 11,170,124 bytes against 9,961,160 -- because a delta between two different words scatters across the 9,692 points (19,377 distinct elements against 9,693). Next: the item's own tested stage (U4), the pinned answer set re-taken against the new address answer. Earlier: One address reading is one walk, the word's own point is settled, and the item's audio and puzzle paths run on real files (12 December 2026, RGB_STUDY §16): `read` takes the walk `locate` made, so `address of seven` walks once (a test counts the calls); at a cutoff of zero the word's own point is in the tie set and the word is counted with it, and 8,658 of 19,471 words (44.5%) have a cutoff of zero; the census is re-taken (no_tie 6,225, shared_point 10,781, shell 920, cross_over 1,545; V1 0 mismatches on 204 words, V2 0 failures); steps 41 and 42 pass on a real 48 kHz stereo PCM16 WAV (14 of 14 views exact, 14 of 14 rejections) with the delta view recalling more (73,725 against 69,473 of 75,000) and costing less (746,944 against 1,315,936 bytes); the puzzle path reads nothing because a row is too short for the ladder. Next: U4, the pinned answer set re-taken against the new address answer. Earlier: The spatially oriented read and the tie census are taken (12 December 2026, RGB_STUDY §14): all 19,377 words read as a place, a bearing and a tie, the ends split no_tie 6,168, shared_point 10,703, shell 927, cross_over 1,579, so 81% of the tied ends are one point with several names and 63% of the distance ties are cross-overs; 1,194 of the 10,860 certified_complete words (11%) hide a real tie at their cutoff, 734 a cross-over; `address of seven` now names the place, the bearing and the tie. Next: the item's own tested stage (U4), which needs real data -- the owner notes that real images and audio can be fetched and that the submission CSV sits in source_material/ToDo/squares_in_squares/workspace/submission/submission.csv, so the data is no longer the blocker. Earlier: All 19,375 words of the address book are certified against the full scan (12 December 2026, RGB_STUDY §13): 0 disagreements at cell widths 4, 2 and 1; width 1 turns 3,477 words (18%) from `certified_complete` into `certified_tie_complete` and measures 4.6% fewer addresses than width 4 (60,109,480 against 62,991,090), visiting 0.7% more cells; 7,367 words stay tie-incomplete because a unit cell's bound is the exact distance to an integer point no word holds. Next: R2, a stored take's byte cost, then R3, one declared read perspective. Earlier: the certificate rode on every address reading, and a bound on the eight widest coordinates cut (12 December 2026, RGB_STUDY §12): `address of seven` measures 464 of 9654 addresses, the nearest list 5 of 142 carriers, 0 disagreements with a full scan on 97 sampled words, 33.0% of the book measured on average. Next: R1 over the whole address table (97 words were sampled), then R2, a stored take's byte cost, then R3, one declared read perspective; a narrower cell would prove the 56 tie-incomplete states, at a larger heap. Earlier: the certificate first rode on one answer (12 December 2026, RGB_STUDY §11): `address of seven` ends 'The nearest list is exact: all 9655 of the book's 9655 addresses were measured', because on this book the bound cannot pass the fence before every address is counted, so the state is exhaustive and cuts nothing. Next: R1 — the state on every address reading (`nearest-address` and the evaluation's address cases), not one answer; then R2, a stored take's byte cost; then R3, one declared read perspective. The modes answer on the path (12 December 2026, CONFIDENCE_CURVE_STUDY §8: 5 of 6 marks, P2 missed because the round's prose is corpus text), the five pinned corpus cases were re-read on the split tree (5 of 5 pass, the skip now pinned by a test) and the definition grade was declared and measured: DEFINITION_GRADE_STUDY reads 2 of 5 marks, because the four parts fire on 5, 5, 18 and 1 of 22 answers and never together, so the top band is empty and the order inverts. Next: a score that can reach its top band — a conjunction of strength, source and support of three — declared before it is measured, and a wider glossary, since 22 answered terms cannot settle a rate.

### friction-four

The anchor's own trade is settled and the pinned take has one definition (12 December 2026, Phase 226, FRICTION_FOUR_STUDY §10): `knowledge/take_pin.py` holds the store/compare/measure pattern once and both friction readings use it, their takes re-taken and both `current`; and H1 -- the anchor's switches into the truth are at least 90% of the frictionless reader's and its final reading is correct within one sentence of it -- is declared before the code was changed and met. So the anchor keeps the informative switches at almost no cost, it does not change its reading less often than the frictionless reader, and G3's miss was the question, not the reader. Next on this line: the three takes are baseline cases for the documents check, which is still locked by the owner; otherwise this line has no open mark, only its prose and the owner's absorption decision. Earlier: the contact score weighted by the basin is taken, on the same 64 prompts and pinned the same way (12 December 2026, Phase 225, FRICTION_FOUR_STUDY §9): `knowledge/contact_basin.py` scores each candidate `R·(1 + A)·(N - basin)` and compares it with the same code at weight one, so the weight is the only difference; G1, G2 and G4 hold and G3 is missed, because on the frozen sample the anchor changed its reading more often than the fixed quarter margin -- the declaration asked the anchor for a steadiness the margins own. `tools contact-basin [--write]` reads it and exits 1 on a moved corpus; `knowledge/_data/contact_basin.json` is the take. Both takes were re-taken against the corpus as it stands and both read current. Next on this line: a mark that asks for what the anchor does (it keeps the informative switches) instead of fewer changes, read on the frozen sample; the weighted contact reading is the one to carry forward. Earlier: the reading is pinned to the corpus it read (12 December 2026, Phase 224, FRICTION_FOUR_STUDY §5): a take stores the corpus digest beside the sample's own, `tools friction-four` says `current` or `stale` and exits 1 on a moved corpus, and the figures of record live only in `knowledge/_data/friction_four.json` -- the study stopped copying them, because a copied figure is wrong at the next edit. `compute()` decides F1 to F3 only; F4 and F5 are measured by `read()`, and a test holds that shape. Next on this line: the contact score weighted by the basin, and the anchor's steadiness trade on the frozen sample. Earlier: the census over the sample frozen by address was taken (Phase 223, FRICTION_FOUR_STUDY §4): `knowledge/friction_four.py` keeps the 64 held-out sentences whose own words have the smallest digests, counts the distinct prompts that take each first token, and discounts a token by its basin. F1, F3, F4 and F5 held on all three takes; F2 (one token alone at the top) missed on the first take and met on the next two by a margin of 3 and 4 prompts, so it is the mark to watch. Next on this line: the reading wants a corpus that is not being written while it is taken (the study records three takes as the prose grew), then the contact score weighted by the basin, and the anchor's steadiness trade on the frozen sample.

### domain-wheels

Phase 338 declared the two other couplings in `CONTEXT_COUPLINGS_STUDY.md`: `wave-drive` (a wave drives the oscillator, joining `angle` across W9/W13) and `generator-lc` (a generator drives the lc circuit, joining `angular_frequency` across W13/W14), with 5 of 5 marks K1-K5 met and 5 tests; Phase 339 review fixed the file dates and the module note, pointed the stale `CONTEXT_FRAMES_STUDY` notes to this study, and shared one summary helper, with 38 focused tests passing; Phase 340 says the stored-energy reading in words in `CONTEXT_READING_STUDY.md`, with 4 of 4 marks R1-R4 met and 4 tests; Phase 341 describes the domains shape and its context slot in `language.descriptions.DOMAINS_QUESTION` and reads all eight declared contexts through the generic matcher in `CONTEXT_LANGUAGE_STUDY.md`, with 5 of 5 marks L1-L5 met and 5 tests; Phase 342 reviews it and fixes the target article strip, the report slot field, the exact-path sources and the generic optional-tail and list checks, with 5 of 5 marks still met; Phase 343 offers the declared contexts at a derivation tie (`which energy is meant?`) in `CONTEXT_OFFER_STUDY.md`, with 5 of 5 marks O1-O5 met and 4 tests; Phase 344 reviews it, turns each choice into a full across-domains follow-up question checked to answer to its formula, includes join contexts when they resolve a tie, and records that the runtime `nearest` tie remains carrier-only; Phase 345 takes the naive control wheel pair by wheel pair in `DOMAIN_CONTROL_STUDY.md` over all 105 pairs and 42,594 questions (90 naive cross-wheel derivations, 72 refused by the licensed pair union, 18 same formula, 0 different), with 5 of 5 marks N1-N5 met and 2 tests; Phase 346 reviews it, records all 90 derivations with their licensed outcomes and tightens the N1, N2 and N5 checks, with 5 of 5 marks still met and 26 focused tests passing; Phase 347 reaches the across-domains frame, its contexts and tie offer from the typed planner and the base conversation in `CONTEXT_SURFACES_STUDY.md`, with 5 of 5 marks S1-S5 met and 3 tests; Phase 348 reviews it, compares each surface with `ask_engineering`, asks the offered context follow-ups in the same conversation, checks all five ties through the router and covers the full bridge path in the float-site check, with 5 of 5 marks still met and 3 tests, and fixes the stale `STATUS.md` item 5 note. Phase 349 makes the union census code use that post-hoc reading as its rule (one-wheel answers in-wheel; labels matched up to any non-zero multiple), keeps the positive-multiple comparison beside it in `positive`, and records marks C1-C4 met in `DOMAIN_CENSUS_STUDY.md` with two small exact controls and 3 tests; the old frame and report hold and the stored census was not retaken. Phase 350 reviews it, checks the stored census file bytes unchanged, simplifies C1-C2, fixes the stale `domains_reread` note and adds a test for the report's `positive` and legacy `post_hoc` fields, with 4 of 4 marks C1-C4 met and 4 tests. Next task prepared on `source-tiers` (STATUS.md §2.1 item 6): give the held-out folds a digest-based deal with small exact controls, leaving the stored measurements for the owner's release.

### source-tiers

Phase 351 gives the held-out folds a path-digest deal in `HELDOUT_FOLDS_STUDY.md`: `knowledge/study.py` assigns folds by `sha256(path) mod 5`, adding a document leaves every existing fold and side unchanged, `confidence_curve` shares the rule, and the stored `corpus-knowledge` and `source-tiers` measurements are untouched; marks F1-F4 are met with two small exact controls and 4 tests. Phase 353 decides that a stored measurement (JSON or CSV) is not a definition source in `define`: `knowledge/answer.py` skips `data file` candidates under both rankings while `source_of` keeps the label, and `DEFINE_DATA_RANK_STUDY.md` records 5 of 5 marks D1-D5 met with three small exact controls and 5 tests; a read-only live read changed 2 of 60 bold terms (`deciding figure`, `refused`) and kept 48 answers, and the stored measurements are untouched. Next: ship the confirmed reading (the whole corpus's answer, given only where the written tier counted it) with a label on every supplied-tier answer, and retake the stored measurements, when the owner releases them; next unblocked work was `similar`, the word address, context sets and the respeller's vocabulary read by tier, with small exact controls declared before code. **Done in Phase 355** in `TIER_READERS_STUDY.md`: on the declared control corpus each reader changes as declared when the supplied documents are added, and on the live corpus (6,396 documents, 2,936 written) all 14 declared probes change under `similar` and the word address, 9,507 of 11,892 shared words change address, 9,119 context sets grow and 541 change another way, and the respeller's vocabulary loses 13,554 known words; marks R1-R5 are met with 5 focused tests, the readers are unchanged, and no stored measurement is written. **Done in Phase 356** in `GUARD_UNITS_STUDY.md`: three declared readings in the units of the decision (`units_observe`, `units_winner`, `units_scaled`) are read on the live written test against the five Phase 162 policies; on the control corpus 13 written and 20 supplied documents, 6 contexts and 8 readings meet all four control checks, and on the live written test (24,394 sentences, 529,046 positions) all three new readings keep precision -- `units_winner` 55.53% at 9.98% coverage against the whole corpus's 52.13% at 10.76% beside the confirmed reading's 55.65% at 9.90% -- while the plain down-weighting loses (51.58%); marks G1-G5 are met with 4 focused tests and no stored measurement is written. What is left on this line waits on the owner's release: ship the confirmed reading with a label on every supplied-tier answer, and retake the stored measurements; the census and full retake stay locked.

### evidence-rest

The census is taken: `corpus-resample --rows 300 --parts census` in 33 slices, `--write`, then `evidence-model` (9 of 9 marks, serially under `GLM_EVIDENCE_JOBS=1`) and `evidence-in-use` (6 of 7, U3 missed), so all three files are current (10 December 2026). Next: guard the remaining stored measurements by what they quote, and give the frames, reverse, Python and engineering surfaces their column 3.

### dialogue-rest

Phase 301 took the three open lines: the window boundary and capture cost are verified on three declared ties over gaps 0..8 (the length 5 remains the declared requirement, equal to OPEN_TIE_WINDOW, 0 of 60 controls captured); an older open question can be named by order or topic beside turn N; and a true reply that is no option refuses `outside-head` with witnesses outside the head and no head move on Conversation and Discourse/--converse. All 8 marks met on the first take; fresh review fixed Discourse evidence dispatch and refusal recording, gave witnesses their own field, and measured P over every group. Open: the length remains declared, not learned from human dialogues. The wider natural-language composition task was taken in Phase 302 (see the machine-reading row and NL_COMPOSITION_STUDY.md).

### rule-induction

Phase 505 closed (24 December 2026): both §27 candidates ship under the declared rule. `half_logic_zero` joins `FITTED` as its 10th family (`FITTED_LEGACY` 9 exported) and answers the 5 governed unsolved rows right in 0 asks; the readable fitted probe becomes the `untested` path of `ask_choice`, `ask_text` and `ask_loop` (`governed_probes=True` default; `governed_probes=False` with `FITTED_LEGACY` keeps Phase 503); with the family shipped the probe answers the 15 untested rows right in 15 asks; full shipped ask 1,350 right, 0 wrong, 0 refused in 164 asks, outside 0/0/450 in 91 asks; (§18–§27 blocks unchanged with legacy controls; stored `governed_shipping` block added; report fresh at digest 6725041b…e4b8, 11 of 12 marks with only L missed; focused tests 109, 34 in `test_colour_induction.py`; callers `ask_choice`/`ask_text`/`ask_loop` updated in `colour_induction.py` and `runtime/colour_question.py`; operators 35, chain steps 11; no hold changed).

### school-forty

The seven open operations are answered through the school frame (`like-terms`, `quadratic-roots`, `derivative`, `indefinite-integral`, `definite-integral`, `sine-limit`, `projectile-height`, `photon-energy`), so 22 forms are read and 25 of the 40 answer as supplied and 26 as read with 0 wrong, 12 of 12 marks; the fourteen walls stay named, and `school-20`'s supplied wording stays the one half-read refusal. Each law is declared once, each form answers only the whole question, and the four facts are supplied (`studies/SCHOOL_FACTS_STUDY.md`). Phase 320 completed the supplied `school_facts` item: its study is closed with 4 of 4 marks I1-I4 met in the manifest, `lean_not_owed` is recorded, acceptance quotes the study criterion and result, and the item advanced tested -> measured -> absorbed into `source_material/done/school_facts.txt`, absorbed into `reasoning/science_facts` and `runtime/semantic_plan`. Phase 321 completed the supplied `40_questions` item through the intake ladder: its study is closed with 12 of 12 marks S1-S12 met in the manifest, `lean_not_owed` is recorded, acceptance quotes the study criterion and result, and the item advanced tested -> measured -> absorbed into `source_material/done/40_questions.txt`, absorbed into `evaluation/school_forty` and `reasoning/school_forms`.

### supplied-items

Phase 437 (21 December 2026) read the supplied dimensions_aristotle `RequestProject/` Lean folder against the tree in `DIMENSIONS_REQUEST_STUDY.md`: marks R1-R8 met 8/8; 6 files (5 Lean and one empty `.gitkeep`), 66,396 bytes, digest `4e74555c...e79a`; 1,408 lines, 99 declarations, the chain Bounds -> Golay -> GolayOptimal -> Mirror under namespace GLM, 0 code `sorry`/`admit`/custom `axiom`, 8 `native_decide` sites in Golay alone, docstring claims all declared; 4 target paths free, AxiomAuditAll names none, 15 bare-name overlaps, 0 qualified-name clashes; 4 of 8 headline results already proved in the tree (`golay_optimal`, `negative_space_floor`, `weight4_resolvable_le`, `golay_weight_enumerator`) and 4 new (`successProb_le_qpBound`, `card_mul_ballVol_le_side_info`, `side_info_floor_universal`, `golay_side_info_needs_six`); exact arithmetic (enumerator 4096, `C(24,4) = 10,626 = 6 × 1,771`, `4096 × 1771 = 7,254,016 = 2²⁴ − 4096 × 2325`, share `1771/4096` = 43.24 %, weight-4 share `1/6`, 2 / 3 bits); toolchain `leanprover/lean4:v4.28.0` on both sides; no file installed, no Lean claim; folder `RequestProject/` moves from named to taken; item stays tested; `tool dimensions request`, `tools dimensions-request` and 10 focused tests. Plan review in §8.10 (amended): P0, P1 and P3 done; P2 Lean and the corpus checks are set aside by the owner as too large here; P4 folder reads: only `cent_compiler_v12/tests` and six named folders of absorbed items are unread; the items at study drafted have only owner-decided or owner-set-aside work and the two ubp items stay on hold by the owner's instruction of 16 December 2026; the next development work is the reasoning gaps in `AIM.md` and `BUILD_ORDER.md`; P5 open; P6 ongoing.

### organisation

The map is a rule and the rule reports (13 December 2026, Phase 233): five faces, one path rule in `glm_universal/layout.py`, every top-level entry placed, and `tools layout` naming any entry with no face; the directive is stated at the head of PROJECT_DIRECTIVES.md -- capability and scope, exact or declared and flagged, the repository as the machine's structure. Next: the two moves the map declares -- MASTER_PLAN.md and WHITEBOARD.md into archive/ -- need the document address book re-taken by `corpus --write`, which the owner holds, and `corpus --check` after it to confirm every link and tier-0 block; ask the owner for that release before moving them. After the moves: the package's 24 sub-packages have a reading order stated in the map and no test that enforces it, and studies/ is one flat folder of about 250 studies whose paths are their addresses. Phase 418 added the missing D23 register row for erdos_lefttosolve_study/raw, so tools item-depth reads marks 3/3 met with 0 unread recent folders and 0 missing rows. Phase 419 took the owner's better-solution input on the cent compiler scale gap in CENT_SCALE_ROUTE_STUDY: six declaration files settle scale, cent transfer mult passes 3/3 fixed vectors via log-domain-arithmetic, and the derived rule scale(x, k) = mult(x, k) gives 5/5 exact vectors without a manual contract or supplied edit (positive-only mult adapter and partial compile transfer recorded as limits); tool compile scale, its English routes and tools compile-scale answer with marks S1-S4 first, 10 focused tests pass, GLM.py -q show the compiler scale route exits 0, and the supplied item is unchanged. After the Phase 419 review (commit 402419a7) bound S3 to the compiler mult fixed vectors and removed dead reads, Phase 420 closed the sqrt mirror loop in CENT_SQRT_ROUTE_STUDY: sqrt contract 13/13 checks, target interface positive exact rational with law root = exp((1/2) * log(x)), direct transfer 3/3 fixed vectors via log-domain-sqrt with 9/9 checks automatic and named, adapter cent_compiler/targets/glm.py:log_domain_sqrt, output certificate partial; compile velocity stages scale/div/sqrt statuses gap/pass/gap with 1/3 passing, sqrt stage interface null and gap reason no declared log-domain transfer adapter for primitive sqrt, boundary 2 -> 3 unresolved no declared stage interface for sqrt, composition not certified; side by side scale 6 declarations refused and derived scale(x, k) = mult(x, k) 5/5 exact, div 3/3; exact boundary sample energy 3/4 and mass 3/8 gives 3/2 -> 4/1 -> 2/1; handoff names scripts/rebuild_lean.sh, intake confirm-build cent_compiler_v12 and optional compiler wiring; tool compile sqrt, four English routes and tools compile-sqrt answer with marks Q1-Q4 and R1-R4 first (8/8 met), 12 focused tests pass, GLM.py -q show the compiler sqrt route exits 0, supplied item unchanged, item stays at lean_written and is parked cleanly waiting only on the owner-side Lean build and optional compiler-side wiring; next task is catenary_hodge_package/01.
