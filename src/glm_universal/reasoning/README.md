# `glm_universal.reasoning` — the algebraic and geometric reasoning kernel


## Tier 0 — the coarse read

**Question.** What reasoning does the kernel do over the substrate, module by module?

**Verdict.** Everything is exact `int` / `fractions.Fraction` / `F_2`; nothing here imports `random`.

**Deciding figure.**<!--figure:reasoning-modules-->403<!--/figure--> modules, one frozen data file, and a runnable audit.

**Recomputed by.** `glm_universal.reasoning.reasoning_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 1 January 2027 (Phase 606, `LANGUAGE_PIN_LEVEL_TWO_STUDY`): `yaml_tag_tasks.py` raises `YAML_MINIMUM` from 542 to 570 and `STUDY_MINIMUM` from 363 to 391, so `TOTAL_RECORDS` reads 1,905; `nl_composition_tasks.py` raises the YAML minimum to 570; the 12 language stored reports are re-taken and fresh at 1,905 records; the `yaml_tags.py` supplied-YAML census follows the live 51 files (2 `ToDo`, 48 `done`); no module is added and the module count stays 403).*

*Last altered 1 January 2027 (Phase 605, `HARVEST_COUNT_DRIFT_TWO_STUDY`): `nl_composition_tasks.py` raises the YAML minimum from 542 to 569 with the study manifests added since Phase 487, so `TOTAL_RECORDS` reads 1,904; the stored `nl_composition_study.json` report is re-taken and fresh at 1,904 records; no module is added and the module count stays 403).*

*Last altered 23 December 2026 (Phase 487, `COLOUR_CONVERSATION_FULL_STUDY`): `yaml_tag_tasks.py` raises `YAML_MINIMUM` from 535 to 541 and `STUDY_MINIMUM` from 356 to 362 (so `TOTAL_RECORDS` is 1,876) and `nl_composition_tasks.py` raises the yaml minimum to 541 with the new study manifest; the 12 language stored reports are re-taken and fresh at 1,876 records; no module is added and the module count stays 385).*

*Last altered 30 December 2026 (Phase 506, `COLOUR_INDUCTION_STUDY.md` §29): `colour_induction.py` adds the helpers `shift_right`, `carry_right`, `_direct_fit` and `_direct_apply`, and the measured candidate families `CANDIDATE_SHIFT` (`shift_right`) and `CANDIDATE_CARRY` (`carry_right`), all exported and none in `FITTED` (10 families), `operators()` (35) or `chain_steps()` (11); `colour_induction_study.py` adds `outside_candidates()` and the stored `outside_candidates` block: `shift_right` in vocabulary 1,188 right, 0 wrong, 162 refused and outside 89 right, 0 wrong, 361 refused (`translate_right` 89 of 90 right; one refused row seed 2007), `carry_right` in vocabulary 1,187 right, 0 wrong, 163 refused (loses `enclosed_fill` 2/17 seed 2017 as `ambiguous`) and outside 90 right, 0 wrong, 360 refused (`extend_right` all 90 right), both ARC 10 right, 0 wrong, 40 refused; nothing is shipped and the §18–§28 stored blocks stay unchanged).*

*Last altered 24 December 2026 (Phase 505, `COLOUR_INDUCTION_STUDY.md` §28): both measured candidates ship. `colour_induction.py` exports `FITTED_LEGACY` (9 families), grows `FITTED` to 10 by `CANDIDATE_HALF` (`half_logic_zero`), and makes the §27 readable fitted probe the `untested` path of `ask_choice`, `ask_text` and `ask_loop` (`governed_probes=True` default, `fitted=None`; `governed_probes=False` with `FITTED_LEGACY` keeps Phase 503); `induce_colour_text` adds the ask sentence and `fig["ask"]` with `ask_separates` false on `untested`; `colour_induction_study.py` exports `governed_shipping()` and stores the `governed_shipping` block (`shipped`: `half_logic_zero` and `readable_fitted_probe`, `not_shipped`: `[]`), while the §18–§27 blocks keep legacy controls (`FITTED_LEGACY`, `governed_probes=False`, `count_probes=False`) and stay unchanged; shipped solver 1,188 right, 0 wrong, 162 refused of 1,350 in vocabulary, outside 0/0/450, ARC 10/0/40 seen; full shipped ask 1,350 right, 0 wrong, 0 refused in 164 asks, outside 0/0/450 in 91 asks; report fresh at digest 6725041b…e4b8, 11 of 12 marks with only L missed; `operators()` 35 and `chain_steps()` 11 unchanged; no module is added and the module count stays 385).*

*Last altered 30 December 2026 (T24, lorentzian-rest closed): the eight cold Lorentzian follow-up modules are recorded here with their table rows — `lorentzian_plurality.py`, `source_standing.py`, `lorentzian_holes.py`, `lorentzian_standing_measure.py`, `lorentzian_hole_geometry.py`, `lorentzian_query.py`, `lorentzian_address_census.py` and `lorentzian_tie_hints.py` — and the module count is leveled to the tree's 395.*

*Last altered 30 December 2026 (Phase 513, rule-induction reusable mechanism): new cold `rule_induction_demos.py` reads one exact binary rule from several worked demonstrations, applies it to a new pair, and refuses when no rule fits (law), more than one rule fits (ambiguity, every tied rule named) or the data is bad; tests in `test_rule_induction_demos.py`; T8 is parked on the owner's instruction (D-026); the module count is leveled to the tree's 398.*
*Last altered 30 December 2026 (Phase 515, intake of the supplied Landauer thermal study): `landauer_thermal.py` is installed from `source_material/ToDo/landauer_thermal_study/` — erasure, Landauer heat and computational temperature of reversible against irreversible operations, the exchange rate, the access model, the noise-native reports, 13 procedures and 14 marks; reached as `tool landauer [optimal]` in `runtime/toolbox.py`; tests in `test_landauer_thermal.py` (85); the module count is leveled to the tree's 399.*
*Last altered 30 December 2026 (Phase 516, Landauer tool surface): `tool landauer` also takes `access` (the read/write/delete model, marks A1–A4) and `noise` (the noise-native report, marks N1–N4), and nine English phrase openings reach the tool, so all 14 marks of `LANDAUER_THERMAL_STUDY` are reachable through the GLM; `test_landauer_thermal.py` gains 3 tests (88 in all); the module count stays 399.*
*Last altered 30 December 2026 (Phase 517, rule-induction demonstration reader wired): `rule_induction_demos.py` is reached as `tool rule demos a, b -> answer ; ... ? a, b` with four English phrase openings; its measurement-only declaration is removed (313 reached, 86 declared, 0 undeclared, 0 stale); study `RULE_INDUCTION_DEMOS_STUDY` with marks R1–R5; `test_rule_induction_demos.py` gains 5 tests (22 in all); the module count stays 399.*
*Last altered 30 December 2026 (Phase 518, missing-input probe): an ambiguous read in `rule_induction_demos.py` now carries `ask_for` -- a separating demonstration input and each tied rule's exact answer -- and feeding either answer settles the tie; `tool rule demos` reports `ask_for_input` and `ask_for_answers`; study `RULE_INDUCTION_DEMOS_STUDY` adds mark R6 (6 of 6 met); `test_rule_induction_demos.py` gains 4 tests (26 in all); the module count stays 399.*
*Last altered 30 December 2026 (Phase 519, missing-answer fill): a demonstration whose worked answer is a hole (`2, 3 -> ?` or `2, 3 -> hole`) is set aside while the unique rule is read from the complete demonstrations, then filled from that rule and returned in `filled`; a hole in an input stays a `data` refusal; `tool rule demos` reports `filled`; study `RULE_INDUCTION_DEMOS_STUDY` adds mark R7 (7 of 7 met); `test_rule_induction_demos.py` gains 6 tests (32 in all); the module count stays 399.*
*Last altered 30 December 2026 (Phase 520, missing-operand solve): a new pair that names one missing input operand and states an answer (`?, 5 -> 15` or `3, ? -> 15`) is solved for the exact rational operand under the unique rule through `solve_for`, returned in `answer`, `missing` and `relation`; a pair with no unique rational operand is a `data` refusal; `tool rule demos` reports `missing` and `relation`; study `RULE_INDUCTION_DEMOS_STUDY` adds mark R8 (8 of 8 met); `test_rule_induction_demos.py` gains 12 tests (44 in all); the module count stays 399.*
*Last altered 30 December 2026 (Phase 521, conflict diagnosis): when no declared operation fits every demonstration in `rule_induction_demos.py`, a single demonstration whose removal leaves a unique rule is named in `outlier` with that rule, while several possible conflicts are listed in `outlier_candidates` and none is named; the refusal stays `law` and no rule is guessed; `tool rule demos` reports `outlier`, `outlier_rule` and `outlier_candidates`; study `RULE_INDUCTION_DEMOS_STUDY` adds mark R9 (9 of 9 met); `test_rule_induction_demos.py` gains 6 tests (50 in all); the module count stays 399.*
*Last altered 30 December 2026 (Phase 522, missing-input demonstration fill): a demonstration with one missing input operand and a rational worked answer (`?, 5 -> 15` or `3, ? -> 15`) is set aside while the unique rule is read from the complete demonstrations, then filled from that rule through `solve_for` and returned in `filled` with `missing` and `solved`; an unfillable input hole stays a `data` refusal; `tool rule demos` reports `filled_missing`; study `RULE_INDUCTION_DEMOS_STUDY` adds mark R10 (10 of 10 met); `test_rule_induction_demos.py` gains 10 tests (60 in all); the module count stays 399.*
*Last altered 30 December 2026 (Phase 523, conflict paired with filled demonstrations): when a `law` refusal names one conflicting demonstration and the rule of the rest, pending holed demonstrations (missing answers and missing inputs) are filled from that remaining rule in `filled` (with `filled_missing` reported by `tool rule demos`), while the refusal stays `law`, answers nothing, and several or no conflicts fill nothing; an unfillable pending hole is a `data` refusal that keeps the conflict; study `RULE_INDUCTION_DEMOS_STUDY` adds mark R11 (11 of 11 met); `test_rule_induction_demos.py` gains 8 tests (68 in all); the module count stays 399.*
*Last altered 30 December 2026 (Phase 524, answer check): a new pair with two rational operands and a stated answer (`3, 5 -> 15`) is checked against the unique rule, reporting `holds` true or false, `stated`, and the exact rule answer in `answer`/`value`; `check_answer(demonstrations, proposed)` is a public entry point for one complete proposal; `tool rule demos` reports `holds` and `stated`; a check that divides by zero or names an ambiguous rule refuses; study `RULE_INDUCTION_DEMOS_STUDY` adds mark R12 (12 of 12 met); `test_rule_induction_demos.py` gains 10 tests (78 in all); the module count stays 399.*
*Last altered 30 December 2026 (Phase 525, multi-answer check): one `work_out` / `tool rule demos` request may list several proposed worked answers separated by `;` (`3, 5 -> 15 ; 3, 6 -> 17`), checked against the same unique rule in `checks` with `checked`, `held`, `failed` and top-level `holds` true only when every proposal holds; `tool rule demos` splits demonstrations from a request that itself contains semicolons and reports the check list; malformed, incomplete or dividing proposals refuse; study `RULE_INDUCTION_DEMOS_STUDY` adds mark R13 (13 of 13 met); `test_rule_induction_demos.py` gains 10 tests (88 in all); the module count stays 399.*
*Last altered 30 December 2026 (Phase 528, harmonic mean operation): `rule_induction_demos.py` adds an eighth declared operation, `harmonic mean` (`2 * a * b / (a + b)`, undefined when `a + b` is zero): it is applied exactly, solved for either missing operand when a unique rational gives the stated answer, checked in a proposed answer, named in `other_rules` with its exact relation, and given a separating demonstration like the other declared operations; `tool rule demos` lists 8 operations; study `RULE_INDUCTION_DEMOS_STUDY` adds mark R16 (16 of 16 met); `test_rule_induction_demos.py` gains 8 tests (113 in all); the module count stays 399.*
*Last altered 30 December 2026 (Phase 529, closed ask loop): `rule_induction_demos.ask_until_unique` takes the separating demonstration the reader asks for on an ambiguous read, calls the caller's oracle for the answer, feeds the demonstration back in and reads again until the rule is unique, the oracle declines, another refusal arises or the budget runs out, recording `asked`, `rounds`, `budget`, `stopped`, `budget_exhausted` and `fed`; an off-list answer stays a `law` refusal; `tool rule demos ... ! answers` closes the loop with the supplied answers as the budget and reports `rounds`, `asked`, `fed`, `budget`, `stopped` and `budget_exhausted`; study `RULE_INDUCTION_DEMOS_STUDY` adds mark R17 (17 of 17 met); `test_rule_induction_demos.py` gains 18 tests (131 in all); the module count stays 399.*
*Last altered 30 December 2026 (Phase 530, minimal decision tree for a tie): `rule_induction_demos.decision_tree` builds the minimal decision tree of separating demonstrations for any tie (shortest worst-case depth, then fewest total questions; probes scanned from operands 1 to `limit`, default 9), and every ambiguous read carries it in `tree` with `tree_depth` and `tree_questions` while `ask_for` keeps the first separating probe; for the tie left by `0, 0 -> 0` the root is input `1, 2` (depth 1) where the first probe `1, 1` would leave a tie; `tool rule demos` reports `tree_depth`, `tree_questions` and `tree` lines for a tie; study `RULE_INDUCTION_DEMOS_STUDY` adds mark R18 (18 of 18 met); `test_rule_induction_demos.py` gains 13 tests (144 in all); the module count stays 399.*
*Last altered 31 December 2026 (Phase 537, rule-reader phrase paths and question path): seven rule-demo English openings with more verbs (`read`, `work out`, `find`, `guess`, `discover`, `induce`, `infer`, `learn`, `apply`, `use`, `make`, `explain`, `test`, `check`, `solve`) and nouns (`demonstrations`, `examples`, `pairs`) sit before the colour `tool induce` opening, so arithmetic examples reach `tool rule demos` (`find the rule from the examples ...`, `which rule fits the examples ...`, `what is the rule from these examples ...`) while grid strings keep `tool induce`; `what is 3, 5 if 2, 3 -> 6 ; 4, 5 -> 20`, `what is 3, 5 given ...` and `given ... what is 3, 5` questions reach the reader; `toolbox.rule_demo_request` gives a router question path for a raw arithmetic demonstration request with a `?` and no opening; the openings count 261 over 87 tools; study `RULE_INDUCTION_DEMOS_STUDY` adds mark R25 (25 of 25 met); `test_rule_induction_demos.py` gains 9 tests (249 in all); the module count stays 399.*
*Last altered 30 December 2026 (Phase 536, near-miss ranking): when no declared rule fits every demonstration in `rule_induction_demos.py`, the `law` refusal ranks the declared operations of the family by agreement count in `near_misses` (each record gives `rule`, `says`, `agrees`, `total` and `disagrees`, ordered by agreement count down and then declared order) and names the single closest operation in `near_miss` when the top rank is not tied; the ranking also covers the unary family and `rank_near_misses` exposes it directly; `tool rule demos` reports `near_miss`, `near_miss_agrees`, `near_miss_disagrees` and `near_misses`; study `RULE_INDUCTION_DEMOS_STUDY` adds mark R24 (24 of 24 met); `test_rule_induction_demos.py` gains 14 tests (240 in all); the module count stays 399.*
*Last altered 30 December 2026 (Phase 535, unary operation family): `rule_induction_demos.py` gains `UNARY_OPERATIONS` (eight one-input operations: double, halve, square, cube, negate, reciprocal, add one, subtract one), read from one-input demonstrations (`2 -> 4 ; 3 -> 9`) through `induce_unary`, `work_out_unary`, `apply_unary` and `fits_unary`, with exact values, a zero-divisor refusal, contradiction, `law` and `ambiguity` refusals, a separating input probe, the ask loop, and unary hypotheses in `test_hypothesis`; `tool rule demos 2 -> 4 ; 3 -> 9 ? 5` reaches them and lists the eight unary operations; study `RULE_INDUCTION_DEMOS_STUDY` adds mark R23 (23 of 23 met); `test_rule_induction_demos.py` gains 18 tests (226 in all); the module count stays 399.*
*Last altered 30 December 2026 (Phase 534, named rule hypothesis test): `rule_induction_demos.py` gains `test_hypothesis`, which tests one named rule hypothesis -- a declared operation, a compound rule or an affine rule `affine(p, q)` -- against the demonstrations and answers whether it holds (`holds`), with `checked`, `held` and `failed` counts and the first demonstration it fails in `failure` (its line, stated answer, exact rule answer or an undefined relation, and the relation); `tool rule demos hypothesis <rule> : <demonstrations>` reports the answer, the counts and the failure line; study `RULE_INDUCTION_DEMOS_STUDY` adds mark R22 (22 of 22 met); `test_rule_induction_demos.py` gains 20 tests (208 in all); the module count stays 399.*
*Last altered 30 December 2026 (Phase 533, direct contradiction detection): `rule_induction_demos.py` refuses a `contradiction` before any rule is tried when two complete demonstrations give the same input pair with different stated answers: `contradiction` names the first such input with its distinct exact answers and demonstration lines, `contradictions` lists every such input, and repeated inputs with the same answer are not contradictions; `fit_affine`, `ask_until_unique` and `tool rule demos` report the refusal, and the tool reports `contradiction_input`, `contradiction_answers` and `contradictions`; study `RULE_INDUCTION_DEMOS_STUDY` adds mark R21 (21 of 21 met); `test_rule_induction_demos.py` gains 13 tests (188 in all); the module count stays 399.*
*Last altered 30 December 2026 (Phase 532, rational-parameter affine rule family): `rule_induction_demos.py` adds the affine family `p * a + q * b` (`AFFINE_FAMILY`, `fit_affine`), tried only when no single declared operation and no compound fits every demonstration: two demonstrations with non-proportional inputs fix one exact rational pair `p`, `q`, the rule is named `affine(p, q)` and is applied, described, checked, filled, solved for either operand and given separating demonstrations like a declared operation, while an inconsistent or underdetermined system stays a `law` refusal; `tool rule demos` reports `p` and `q` and reaches the affine rule like a single operation; study `RULE_INDUCTION_DEMOS_STUDY` adds mark R20 (20 of 20 met); `test_rule_induction_demos.py` gains 15 tests (175 in all); the module count stays 399.*
*Last altered 30 December 2026 (Phase 531, compound rules of two declared operations): `rule_induction_demos.COMPOUNDS` declares 64 ordered pairs `"<first> then <second>"` (for example `multiply then add`, `(a * b) + b`), tried only when no single operation fits every demonstration; a compound is read, applied, described, checked, named in ambiguity ties and trees and closed by `ask_until_unique` like a single operation, solves the first operand by composing two inverse steps and refuses the second operand with `data`; equivalent compounds tie with no separating probe; `tool rule demos` reads, checks, solves and refuses compounds and reports compound ties with their trees; study `RULE_INDUCTION_DEMOS_STUDY` adds mark R19 (19 of 19 met); `test_rule_induction_demos.py` gains 16 tests (160 in all); the module count stays 399.*
*Last altered 30 December 2026 (Phase 527, separating demonstration): when a false proposed worked answer fits another declared operation, `rule_induction_demos.work_out` / `check_answer` also asks for the missing demonstration that separates the unique rule from that operation in `separating` -- an input pair and the exact answer each rule gives on it (for `multiply` against `add`, input `1, 1`: `multiply` gives 1, `add` gives 2) -- or leaves `separating` empty when no other operation fits or the answer holds; each failed record in a multi-answer `checks` list carries its own `separating`, and `tool rule demos` reports `separating` in the text and in its figures; study `RULE_INDUCTION_DEMOS_STUDY` adds mark R15 (15 of 15 met); `test_rule_induction_demos.py` gains 8 tests (105 in all); the module count stays 399.*

*Last altered 30 December 2026 (Phase 526, other-operation diagnosis): when a proposed worked answer does not hold under the unique rule, every other declared operation that gives the stated answer on those inputs is named in `other_rules` with its exact `relation`, or `other_rules` is empty and the text says no other declared operation gives it; a held answer reports no other operation; `tool rule demos` reports `other_rules` and `other_relations` for a single check and for each failed record in `checks`; study `RULE_INDUCTION_DEMOS_STUDY` adds mark R14 (14 of 14 met); `test_rule_induction_demos.py` gains 9 tests (97 in all); the module count stays 399.*

*Last altered 30 December 2026 (Phase 512, T8 batch 48): the potential energy law `potential energy = mass x gravity x height` and the elastic energy law `elastic energy = 1/2 spring constant x extension^2` are added to the cold `derivation_planner.py` with `TestThePotentialEnergyLaw` and `TestTheElasticEnergyLaw` in `test_derivation_planner.py`; the module count stays 397.*

*Last altered 30 December 2026 (Phase 511, T8 batch 47): the efficiency ceiling law `efficiency ceiling = 1 - cold temperature / hot temperature` is added to the cold `derivation_planner.py` with `TestTheEfficiencyCeilingLaw` in `test_derivation_planner.py`; the temperature and computing-cost track closes with decision D-025 and no further thermo modules until real measured operation heats exist; the module count stays 397.*

*Last altered 30 December 2026 (Phase 510, temperature and computing cost): `compute_thermo.py` lets `Hardware` hold one base switch energy per operation (`operation_switch_energies`, `switch_energy_for`; a declared energy also rises with temperature) and adds `calibrate_operation_switch_energy` and `calibrate_hardware_operations`, which solve one base switch energy per measured operation from its own measured heat; `compute_thermo_report.py` adds the declared operation-specific calibration block (`operation_calibration`: factors Read 1, Write 2, Erase 3, XOR 1 and Refuse 1/2 of the baseline switch heat, all stated model inputs), the `operation_calibrated` cost table, and the ranking column `thermo_operation_calibrated_J` with `thermo_operation_calibrated_ranking` and `operation_calibration_changes_thermo_ranking` (true: RM(1,4) encode moves behind NTT(17,4) inverse); the mapping swaps RM encode and NTT forward and single-factor calibration leaves the thermo ranking unchanged; the module count stays 397.*

*Last altered 30 December 2026 (Phase 509, temperature and computing cost): `compute_thermo_report.py` ranking fields now separate the model mapping effect (`model_mapping_changes_pcgs_ranking`: PCGS physical ranking against thermo baseline ranking at the same switch energy; true because the mapping charges one switch unit per erased bit and swaps RM(1,4) encode and NTT(17,4) forward) from the calibration effect (`calibration_changes_thermo_ranking`: thermo baseline against thermo calibrated ranking; false because calibration rescales every switch cost by one factor); the note, tests and table row say so; the module count stays 397.*

*Last altered 30 December 2026 (Phase 508, temperature and computing cost): `compute_thermo_report.py` is recorded here with its table row — a read-only report on the existing PCGS NTT(17,4) forward example: exact baseline and calibrated operation cost tables for Read, Write, Erase, XOR and Refuse, the 17-step temperature trajectory, and a ranking check comparing the PCGS physical ranking, the thermo baseline ranking and the thermo calibrated ranking; the module count is leveled to the tree's 397.*

*Last altered 30 December 2026 (Phase 507, temperature and computing cost): `compute_thermo.py` is recorded here with its table row — an exact thermodynamic model of Read, Write, Erase, XOR and Refuse, with the Landauer floor rising with temperature, a linear dynamic switch-energy coefficient, temperature feedback through the heat capacity, and calibration of switch energy from a measured heat; the module count is leveled to the tree's 396.*

*Last altered 24 December 2026 (Phase 504, `COLOUR_INDUCTION_STUDY.md` §27): `colour_induction.py` adds the measured candidate family `CANDIDATE_HALF` (`half_logic_zero`: odd width ≥3, one-colour middle column any colour including background, fixed logical off colour 0) and the readable fitted probe helpers `governed_probe_pool`, `governed_ask_choice` and `governed_ask_loop`, all in `__all__`; `colour_induction_study.py` adds `governed_refusals()`, recorded in the stored report under `governed_refusals` (`shipped: false`): the 20 governed in-vocabulary refusals (15 `untested`, 5 `unsolved`) are diagnosed; candidate alone 5 right in 0 asks, probe alone 15 right in 15 asks, together 20 right, 0 wrong, 0 refused in 15 asks (5 in 0 asks; combined in vocabulary 1,203 right, 0 wrong, 147 refused of 1,350; outside 0 right, 0 wrong, 450 refused with 90 asks); candidate-only ARC 10 right, 0 wrong, 40 refused; `FITTED` 9 families, `operators()` 35 and `chain_steps()` 11 unchanged, the shipped ask and §18–§26 blocks unchanged, report fresh (`source_digest 2b024af8…5767`), 11 of 12 marks with only L missed; no module is added and the module count stays 385).*

*Last altered 24 December 2026 (Phase 503, `COLOUR_INDUCTION_STUDY.md` §26): `colour_induction.py` makes the §25 count-probe ordering the default of `ask_choice`, `ask_text` and `ask_loop` (`count_probes=True`; `count_probes=False` keeps the Phase 484 legacy choice for controls); `colour_induction_study.py` adds `shipping_decision()` and stores the `shipping_decision` block: the count-probe ordering ships (147 right, 0 wrong, 0 refused, 149 asks over the 147 askable in-vocabulary queries against legacy 137 right, 10 refused, 151 asks; coverage 1,330 right, 0 wrong, 20 refused of 1,350; cost bound 26/78) and the six other measured candidates stay not shipped; §18–§25 blocks stay unchanged with legacy controls; no module is added and the module count stays 385).*

*Last altered 24 December 2026 (Phase 502, `COLOUR_INDUCTION_STUDY.md` §25): `colour_induction.py` adds `count_probe_pool`, `count_ask_choice` and `count_ask_loop` (`__all__`), and `colour_induction_study.py` adds `count_bar_ask()`, recorded in the stored report (`count_bar_ask` block, `shipped: false`): the 10 `count_bar` in-vocabulary refusals are diagnosed (under the shipped ask 9 end `unsolved` with 0 survivors and `2/29` `ambiguous` with 27 survivors and `no_input` true; 8 of the 9 `unsolved` end on a first probe holding colour 1 not in the query with 0 survivors predicting the reply) and the declared count-probe ordering answers the 10 right in 10 asks and the 147 askable in-vocabulary queries right in 149 asks, lifting coverage from 1,183 right, 0 wrong, 167 refused to 1,330 right, 0 wrong, 20 refused of 1,350; the shipped ask over the 147 stays 137 right, 0 wrong, 10 refused, 151 asks; `FITTED` 9 families, `operators()` 35 and `chain_steps()` 11 unchanged; report fresh (`source_digest c50ad837...03ff`), 11 of 12 marks (only L missed), §19–§24 blocks unchanged).*

*Last altered 24 December 2026 (Phase 501, `COLOUR_INDUCTION_STUDY.md` §24): `colour_induction_study.py` adds `ask_coverage()`, recorded in the stored report (`ask_coverage` block): over the 147 in-vocabulary askable refusals (24 unread, 123 ambiguous; the request's 148 counts 1 out-of-vocabulary ambiguous query with the 24 unread) the declared chain local (`local_rule_ask_loop`, max_asks=12), shipped (`ask_loop`, max_asks=3) and frame (`frame_ask_loop`, max_asks=3) answers 137 right, 0 wrong, 10 still refused in 156 asks (10 local, 146 shipped, 0 frame), lifting coverage from 1,183 right, 0 wrong, 167 refused to 1,320 right, 0 wrong, 30 refused of 1,350; the 10 still refused are all `count_bar` ambiguous; each stage alone gives local 5 right in 10 asks, shipped 137 right in 151 asks, frame 0 right in 0 asks, so the chain answers the same 137 right as the shipped ask alone in 5 more asks; `colour_induction.py` is unchanged and nothing is shipped (`FITTED` 9 families, `operators()` 35, `chain_steps()` 11, shipped figures unchanged).*

*Last altered 23 December 2026 (Phase 500, `COLOUR_INDUCTION_STUDY.md` §23): `colour_induction.py` adds `invariant_breaks` (labels in fixed order `shape`, `counts`, `new_colour` for demonstration-kept invariants the output breaks against the query; `()` for no output) and `refute_by_invariant` (removes fully read survivors with a break, keeps unread, no-output and no-break survivors, adds `refuted` as `{name, kind, breaks}`), both in `__all__`; `colour_induction_study.py` adds `invariant_refute()`, recorded in the stored report (`invariant_refute` block): with the shipped fitted set 11 queries and 17 survivors refuted (9 wrong, 8 right), the in-vocabulary tally stays 1,183 right, 0 wrong, 167 refused while outside turns 1 refusal into a wrong answer, 10 accidental-invariant rows show demo-kept invariants are not laws, and the decision rule refuses it (`shipped: false`, `decision: not_shipped`); measured and not shipped (`FITTED` 9 families, `operators()` 35, `chain_steps()` 11, shipped figures unchanged).*

*Last altered 23 December 2026 (Phase 499, `COLOUR_INDUCTION_STUDY.md` §22): `colour_induction.py` adds the readable frame probe for the local-rule candidate `local_rule_3x3` -- `frame_probe_pool` builds frames of height and width 3 to 5 with a one-cell border of one colour 1..9 and a background interior, keeping only frames the candidate fitted on the demonstrations can fully read; `frame_ask_choice` picks the first frame where the candidate's reply differs from at least one other survivor's reply; `frame_ask_loop` asks while the verdict is `ambiguous` and a candidate survivor is present, adds a grid reply as a demonstration and reads afresh up to 3 asks; `colour_induction_study.py` adds `frame_ask()`, recorded in the stored report (`frame_ask` block): on the 3 `enclosed_fill` queries that needed 5 separating asks each in §20 one frame ask answers right each, so all 7 still-refused queries are right, 0 wrong, in 29 asks (25 local, 1 shipped, 3 frame, 12 fewer); nothing shipped (`FITTED` 9 families, `operators()` 35, `chain_steps()` 11, shipped figures unchanged).*

*Last altered 23 December 2026 (Phase 498, `COLOUR_INDUCTION_STUDY.md` §21): `colour_induction.py` adds the candidate structured local-rule class with few parameters `CANDIDATE_SMALL` (`local_rule_small`, not in `FITTED`), 728 rules in four shapes over the eight neighbours (`copy` 8, `shadow` 72, `trigger` 576, `count` 72); the family fits to the tuple of consistent rules, outputs a background cell only where all consistent rules agree and marks it unread (`local rule at r,c`) where they disagree; `colour_induction_study.py` adds `local_rule_small()`, recorded in the stored report (`local_rule_small` block): it fits 0 stored tasks and 20 synthetic queries (own 5 right, 11 wrong, 4 unread), and with it added in-vocabulary reads 1,172 right, 0 wrong, 178 refused (costing 11 answered queries), so it is measured and not shipped (`FITTED` 9 families, `operators()` 35, `chain_steps()` 11, shipped figures unchanged).*

*Last altered 23 December 2026 (Phase 497, `COLOUR_INDUCTION_STUDY.md` §20): `colour_induction_study.py` adds `local_rule_ask_needs()`, recorded in the stored report (`local_rule_ask_needs` block), which works out by measurement what the 7 still-refused candidate-unread synthetic queries of §19 need: 3 by more local probes alone (6, 4 and 4 asks), 1 by 1 local ask that refutes the candidate and 1 shipped ask, and 3 by 4, 4 and 2 local asks and then 5 separating asks from the declared Phase 482–484 pools with the Phase 483 choice over the combined survivors; all 7 of 7 right, 0 wrong, in 41 asks; nothing shipped, `FITTED` stays 9 families, `operators()` 35, `chain_steps()` 11, and the shipped figures are unchanged.*

*Last altered 23 December 2026 (Phase 496, `COLOUR_INDUCTION_STUDY.md` §19): `colour_induction.py` adds the local-neighbourhood ask of the candidate family `local_rule_3x3` -- `local_rule_pool` builds one 3x3 probe grid per unread 3x3 neighbourhood key the candidate lacks on the query, in sorted key order, whose centre cell has that key as its neighbourhood; `local_rule_ask_choice` takes the first probe not yet asked; `local_rule_ask_loop` reads with `FITTED + (CANDIDATE_FITTED,)` and, while the verdict is `unread` because a candidate survivor leaves neighbourhoods unread, asks the oracle, adds a grid reply as a demonstration and reads afresh, up to 3 asks; `_outcome_info` and `_outcome_fn` take an optional `fitted` list; `colour_induction_study.py` adds `local_rule_ask()`, recorded in the stored report (`local_rule_ask` block); the candidate stays not shipped (`FITTED` 9 families, `operators()` 35, `chain_steps()` 11) and the shipped ask loop is unchanged; on the 1,800 synthetic queries 32 candidate-unread queries give 25 right, 0 wrong, 7 refused, 54 asks at 3 asks; on `396d80d7` the pool holds 16 probes with `177/777/777` first; shipped figures are unchanged.*

*Last altered 23 December 2026 (Phase 495, `COLOUR_INDUCTION_STUDY.md` §18): `colour_induction.py` defines one fitted 3x3 local background candidate, `CANDIDATE_FITTED` (`local_rule_3x3`: non-background cells keep their colour and each background cell's output colour is read from its 3x3 neighbourhood key; `read_task` takes an optional `fitted` list, default the shipped `FITTED`); `colour_induction_study.py` takes `synthetic(fitted=...)` and adds `local_rule_candidate()`, recorded in the stored report; the candidate is not in `FITTED` (9 families), `operators()` stays 35 and `chain_steps()` 11; on the seen 50 stored ARC tasks it fits only `396d80d7` and answers 0 right with 0 wrong, so the tally stays 10 right, 0 wrong and 40 refused; with it added the synthetic in-vocabulary set would lose 31 answered queries (1,152 right, 0 wrong, 198 refused), so it is measured and not shipped; shipped figures are unchanged.*

*Last altered 23 December 2026 (Phase 494, `COLOUR_INDUCTION_STUDY.md` §17): `colour_induction.py` gains one parameter-free line-drawing operator, `lines_to_hub` (draws a straight line of each single-cell marker's colour to the one multi-cell hub when the marker shares a hub row or column; `shape_keep=True`, `count_keep=False`, `composes=False` so it is tried as a single operator only; `operators()` holds 35, `chain_steps()` stays at 11 and the composable list at 32); on the seen 50 stored ARC tasks it answers `d43fd935` right so the tally reads 10 right, 0 wrong and 40 refused; the synthetic sets and binary tasks are unchanged; `arc_relation_graph.py` G6 is restated, dated.*

*Last altered 23 December 2026 (Phase 493, `COLOUR_INDUCTION_STUDY.md` §16): `colour_induction.py` gains one parameter-free per-object operator, `lift_objects` (moves each 4-connected non-background object up by its own height; `shape_keep=True`, `count_keep=False`, `composes=False` so it is tried as a single operator only; operators 34, chain steps 11); the stored ARC tally is 9 right, 0 wrong and 41 refused (`5521c0d9` new); no family generator changes; no module is added and the module count stays 385).*

*Last altered 23 December 2026 (Phase 492, `COLOUR_INDUCTION_STUDY.md` §15): `colour_induction.py` gains the bounded chain ladder (`CHAIN_MIN_STEPS = 3`, `CHAIN_MAX_STEPS = 4`, `CHAIN_STEP_BOUND = 64`, `chain_steps()` of 11 cell-permutation steps, tried only when the lower tiers leave the task with no survivor, states merged by output, every extension counted); `colour_induction_study.py` adds the fresh in-vocabulary families `chain3` and `chain4`; the sets are 15 families (1,350 queries) inside and 5 families (450 queries) outside; no module is added and the module count stays 385).*

*Last altered 23 December 2026 (Phase 491, `COLOUR_INDUCTION_STUDY.md` §14): `colour_induction_study.py` adds the fresh out-of-vocabulary span-rule family `recolour_by_exact_size`; the sets are 13 families (1,170 queries) inside and 5 families (450 queries) outside; the span rule prevents 90 wrong answers at a cost of 15, so C4 is met; no module is added and the module count stays 385).*

*Last altered 23 December 2026 (Phase 490, `COLOUR_INDUCTION_STUDY.md` §13): `colour_induction_study.py` moves `count_bar` into `IN_VOCAB` and adds the fresh out-of-vocabulary family `diagonal_line`; the sets are 13 families (1,170 queries) inside and 4 families (360 queries) outside; no module is added and the module count stays 385).*

*Last altered 23 December 2026 (Phase 489, `COLOUR_INDUCTION_STUDY.md` §12): `colour_induction.py` gains the operator `bar_of_objects`, which draws one row of the one non-background colour as long as the count of 4-connected non-background objects; `bar_of_cells` keeps its cell count; no module is added and the module count stays 385).*

*Last altered 23 December 2026 (Phase 488, `COLOUR_INDUCTION_STUDY.md` §11): `colour_induction.py` gains the operators `tile_turn` and `swap_in_objects` and the fitted family `enclosed_fill_by_size`, and `arc_relation_graph.py` restates G6 to the live tally of 8 right, 0 wrong, 42 refused; no module is added and the module count stays 385).*

*Last altered 23 December 2026 (Phase 486, `COLOUR_ROUTE_STUDY.md`): `colour_induction.py`'s `is_colour_task` also counts a task whose grids do not all share one shape (the shapes of demonstration inputs, demonstration outputs and the query), so a shape-mixed 0/1 task such as `enclosed_fill` seed 3008 reaches the colour solver while one-shape binary tasks go to the pipeline kit unchanged; no module is added and the module count stays 385).*

*Last altered 23 December 2026 (Phase 484, `COLOUR_ASK_POOL_STUDY.md`): `colour_induction.py` gains `fallback_pool` (a two-cell bar of the query's first non-background colour and a two-cell pair of two distinct colours, at most two grids) used by `ask_choice` only when the declared pool has no usable grid; `ask_loop` gains `fallback=False` for the unchanged control; no module is added and the module count stays 385).*

*Last altered 23 December 2026 (Phase 483, `COLOUR_ASK_READ_STUDY.md`): `colour_induction.py`'s `ask_choice` triggers the unread parameter the query needs and ranks by fully read survivors then labels hit; `ask_loop` records what each ask triggered and resolved; the reading sentence names the missing parameter; no module is added and the module count stays 385).*

*Last altered 23 December 2026 (Phase 482, `COLOUR_ASK_STUDY.md`): `colour_induction.py` gains the separating-example ask (`candidate_pool`, `ask_choice`, `ask_text`, `ask_loop`) and `colour_induction_study.py` gains `task_with_rule`; `tool induce` names one further grid in an ambiguous or unread colour refusal; no module is added and the module count stays 385).*

*Last altered 23 December 2026 (Phase 481, `COLOUR_INDUCTION_STUDY.md` §10): `colour_induction.py` gains the operators `scale_by_distinct` and `bar_of_cells` and the fitted family `row_marker_colour`, and `arc_relation_graph.py` restates G6 to the live tally of 5 right, 0 wrong, 45 refused; no module is added and the module count stays 385).*

*Last altered 23 December 2026 (Phase 480, `CARRIED_READ_STUDY.md` §7.48): `carried_read.py` gains the rate-1/6 branches of `probability` and `confidence` (common denominator 6^24, a word of weight w weighs 5^(24-w)) and `typed_ladder.py` accepts rate 1/6 in both allowed-rate lists; `runtime/semantic_plan.py` gains the `source-refusal` frame and named refusal; the typed-plans cache is refreshed (digest e53e2bf8b826031fb09c9b6ba6668805fd83d04c1904f56dc3637acf1dbc2510); no module is added and the module count stays 385).*

*Last altered 23 December 2026 (Phase 479, WIRING_ROUND_STUDY):
`formula_wheel_vna.py`, `rgb_inputs.py` and `wiring_availability.py` are
added and counted here, with their table rows; the module count is 385,
leveled to the live package figure (the earlier note read 352); the 12
language stored reports are re-taken and fresh at 1,870 records (45 prose,
535 YAML including 356 study manifests, 87 derivations, 1,290 structured)
with `yaml_tag_tasks` `YAML_MINIMUM` 535 and `STUDY_MINIMUM` 356 and
`nl_composition_tasks` yaml minimum 535.*

*Last altered 22 December 2026 (Phase 478, LANGUAGE_PIN_LEVEL_STUDY): nine task modules raise `STRUCTURED_TOTAL` from 1,214 to 1,290, `yaml_tag_tasks.py` raises `YAML_MINIMUM` from 445 to 534 and `STUDY_MINIMUM` from 266 to 355 (so `TOTAL_RECORDS` is 1,869), and `nl_composition_tasks.py` raises the yaml minimum to 534 with the new study manifest; the 11 language stored reports are re-taken and fresh at 6 of 6 marks and 1,869 records, no module is added and the module count stays 352.*

*Last altered 22 December 2026 (Phase 477): harvest count drift repair -- `nl_composition_tasks.py` raises the declared minima to yaml 533 and derivations 87, and the stored `_data/nl_composition_study.json` is re-taken and fresh at 1,868 records with 8 of 8 marks; no module is added and the module count stays 352.*

*Last altered 17 December 2026 (Phase 330): `erdos_lane_a.py` added and counted here -- the supplied `erdos_lefttosolve_study` Lane A reading of the four surveyed candidates, on the answering path as `tool erdos lane` with two English routes, marks A1-A6 in `ERDOS_LANE_A_STUDY.md` §3 and 8 tests; the module count is 352.*

*Last altered 17 December 2026 (Phase 319): `yaml_tags.py` and `yaml_tag_tasks.py` added and counted here -- the YAML tags census over all 50 supplied YAML files with 0 explicit tag events and no record added, marks T1-T6 in `YAML_TAGS_STUDY.md` §1 and 30 tests; the module count is 351.*

*Last altered 17 December 2026 (Phase 318): `yaml_nodes.py` and `yaml_node_tasks.py` added and counted here -- YAML non-scalar nodes below the root of the supplied `LEECHLEAN_STUDY.yaml` (14 mappings and 26 sequences, 18 empty) as 40 records on the language harvest, marks N1-N6 in `YAML_NODES_STUDY.md` §1 and 25 tests; the module count is 349.*

*Last altered 17 December 2026 (Phase 316): `yaml_aliases.py` and `yaml_alias_tasks.py` added and counted here -- YAML anchors and aliases over the declared two-record slice of `INTAKE_snapshot.yaml`, on the language harvest as 75 scalar leaves and 2 alias paths, marks A1-A6 in `YAML_ALIASES_STUDY.md` §1 and 25 tests; the module count is 347.*

*Last altered 17 December 2026 (Phase 315): `pirg_decide.py` added and counted here -- the capped rational comparison from the supplied `pirg_lattice` decision oracle, on the answering path as `tool compare capped` with two English routes, marks C1-C6 in `EXACT_COMPARE_STUDY.md` §11 and 9 tests; the module count is 345.*

*Last altered 17 December 2026 (Phase 314): `cross_domain_atlas.py` added and counted here -- the ten cross-domain witnesses of the supplied exact-arithmetic atlas recomputed in Fraction, on the answering path as `tool atlas` with the English route, marks X1-X6 in `EXACT_COMPARE_STUDY.md` §10 and 8 tests; the module count is 344.*

*Last altered 17 December 2026 (Phase 313): `vision_grid.py` and `vision_grid_tasks.py` added and counted here -- the grid half of `glm_vision_experiments_v14` at scale over the 50 supplied ARC_50 tasks, on the answering path as `tool vision grid` with the English route, marks V1-V6 in `VISION_INSPECTION_STUDY.md` §8 and 7 tests; the module count is 343.*

*Last altered 16 December 2026 (Phase 312): `arc_relation_graph.py` added and counted here -- the supplied `ARC_AGI` item's exact `ARC_50` colour-relation graph, on the answering path as `tool arc graph` with the English route, marks G1-G6 in `ARC_AGI_STUDY.md` §3 and 6 tests; the module count is 341.*

*Last altered 16 December 2026 (Phase 311): `exact_input.py` added and counted here -- the supplied pure-integer LLL decimal recognizer and the non-refinable approximate-input measurement floor, on the answering path as `tool recognize` and `tool measurement`, with marks M1-M6 in `EXACT_COMPARE_STUDY.md` §9 and 18 tests; the module count is 340.*

*Last altered 15 December 2026 (Phase 302: `definition_harvest.py`, `nl_composition.py` and `nl_composition_tasks.py` added and counted here — the 1,213-record deterministic definition harvest, its reader and named refusals, and the declared wider composition benchmark of `NL_COMPOSITION_STUDY.md`. The count is 322.)*

*Last altered 15 December 2026 (Phase 301: `dialogue_rest.py` and `dialogue_rest_tasks.py` added and counted here — the measured window, named open questions and outside-head evidence of `DIALOGUE_REST_STUDY.md`. The count is 319.)*

*Last altered 10 December 2026 (the roadmap round, P2's dashboard): `answer_dashboard.py` added and counted here — safety and coverage reported apart over the seven scored sets, on the answering path as `tool dashboard`, with the bar of `studies/ANSWER_DASHBOARD_STUDY.md` §2 declared before its measurement. The count is 273.*

*Last altered 10 December 2026 (the roadmap round, P2's adversarial half): `adversarial_guard.py` and `adversarial_tasks.py` added and counted here — 37 declared cases (30 that must be refused, 7 controls), scored on confident wrong answers first and safe coverage second. The count is 272.*

*Last altered 10 December 2026 (the roadmap round, P4): `dialogue_state.py` and `dialogue_tasks.py` added and counted here — 30 declared dialogues and the typed multi-turn state that asks where a reference is ambiguous, refuses two scales, and carries a refusal forward. The count is 270.*

*Last altered 10 December 2026 (the roadmap round): `derivation_planner.py` added and counted here — the typed derivation planner of the roadmap's P3, on the answering path as `tool plan` over the thirty tasks of `derivation_tasks`, with the bar of `studies/DERIVATION_PLANNER_STUDY.md` §2 declared before its measurement. The count is 268.*

*Last altered 10 December 2026 (the floats round, second part): `exact_bound.py` added and counted here — a named real to k bits with the rational it sits within and that bound, on the answering path as `tool bound`, with the bar of `studies/EXACT_BOUND_STUDY.md` §2 declared before its measurement. The count is 267.*

*Last altered 10 December 2026 (the floats round): `exact_compare.py` added and counted here — an order question answered exactly, or refused by name, on the answering path as `tool compare`, with the bar of `studies/EXACT_COMPARE_STUDY.md` §2 declared before its measurement. The count is 266.*

*Last altered 10 December 2026 (the dimensions round): `sextet_atlas.py` added and counted here — the Golay code's sextet atlas on the answering path as `tool sextet`, with the bar of `studies/SEXTET_ATLAS_STUDY.md` §2 declared before its measurement. The count is 254.*

*Last altered 10 December 2026 (the cent round): `physical_compiler.py` added and counted here — the cent compiler on the answering path as `tool compile`, with the bar of `studies/CENT_COMPILER_STUDY.md` §2 declared before its measurement. The count is 253.*

*Last altered 10 December 2026 (Phase 195, the attention round): `register_mix.py` added and counted here — the exact dial between the bundle and the hard selection, promoted out of the sandbox with `tool mix` and the bar of `studies/REGISTER_MIX_STUDY.md` §2 declared before its measurement. The count is 252.*

*Last altered 7 December 2026 (the conversation-licensing round): `trajectory_licensing.py` added and counted here — the licence tag, the demotion set and the missing-node proposer of `CONVERSATION_LICENSING_STUDY.md` §2, its row written below. The count is 249.*

*Last altered 6 December 2026 (the exact-arithmetic round): three modules added and counted here — `exact_arithmetic.py` (the supplied battery's exact engine), `exact_arithmetic_study.py` (its §8 measurement) and `dynamics_read.py` (the `dynamics` query kind's answer, read from the engine). Then the machine-reading round's first step: `machine_reading_frozen.py`, the frozen path taken before the membership file is written. The count is 248.*

*Last altered 5 December 2026 (the intake round): the row and the count for `dimension_ladder.py` (244 modules), the record packings in 1 to 24 dimensions absorbed from the intake.*

*Last altered 31 October 2026 (repository check: run commands rewritten to start from the repository root, `PYTHONPATH=src` and `src/GLM.py`; the module count, which had stood at 184 since an earlier round, brought to the tree's 239.)*

*Last altered 15 December 2026 (Phase 299): `exact_simplex.py` added and counted here -- the exact rational two-phase simplex with Bland's rule, on the answering path as `tool simplex`, with the bar of `studies/EXACT_SIMPLEX_STUDY.md` §2 declared before its measurement; S8 adds the coupled packing step's exact final coordinates as `tool simplex packing <5|10>`. The count is 315.*

*Last altered 15 December 2026 (Phase 300): `tie_forward.py` and `tie_forward_tasks.py` added and counted here -- the 24 declared tie-forward dialogues and the set-capable operations after a tie (`describe-many`, `field-of-each`, `extremum-over-present`), on the answering path as `tool tie-forward`, with the bar of `studies/TIE_FORWARD_STUDY.md` §2 declared before the layer. The count is 317.*

*Last altered 15 December 2026 (Phase 297): `exact_surd.py` added and counted here -- exact canonical equality of written algebraic surds, reached through `exact_compare` as `tool compare` -- and the count is 314.*

*Last altered 15 December 2026 (Phase 294): `derivation_certificates.py` added and counted here -- the register binding the squared-distance law and the layer-escalation instrument to their Lean certificate files and theorems under `RequestProject/GLM/Derivation/` -- and `dynamics_templates.py` added and counted here -- the reusable exact dynamics templates that `dynamics_read.py` now reads through -- and the count is 313.*

*Last altered 15 December 2026 (Phase 293): `layer_escalation.py` added and counted here -- the layer-escalation instrument, on the answering path as `tool layer escalation`, naming the first separating layer or proving none at any resolution with the six facet parts summing to the whole exactly -- and the count is 311.*

*Last altered 15 December 2026 (Phase 292): `bit_cost.py` added and counted here -- the wobble item's I3 instrument, on the answering path as `tool bit cost` -- and the count is 310.*

*Last altered 8 December 2026 (the cache sweep): the prose count brought to the figure's 251, the prose having stood at 249; no module was added or removed by this round.*

**Parent:** [`../README.md`](../README.md) · **Repository root:**
[`../../README.md`](../../../README.md)

**Status: implemented (GLM-3+ Step 3, extended since).** **398 modules**, one
frozen data file,
and a runnable audit. Everything is exact `int` / `fractions.Fraction` /
`F_2`; nothing here imports `random`; nothing here imports a third-party
package.

### The four original modules

| module | what it provides |
| --- | --- |
| `product.py` | the Norton–Sakuma `2A` algebra over the substrate's type-2 classes |
| `metric.py` | the positive-definite Griess form on `Q^24`, exact distances and exact clustering |
| `analogy.py` | `A : B :: C : D` by displacement, then projection onto candidates, the Golay code, or `Λ` |
| `verifier.py` | the 222 + 71 physical relations audited plane by plane, with 31-facet attribution |
| `_data/physics_relations.json` | frozen relation *statements* (data, not an oracle) |

Sections 1–4 below describe these in detail.

### Everything else in the folder

| module | what it provides | reachable as |
| --- | --- | --- |
| `coherence.py` | NRCI over five shells, the `Y` and `Q` constants, the TAX decomposition, the coherence regimes, and `RefinedNRCI` (per-shell weights, shells switchable off) | `coherence <concept>` |
| `dimension_layers.py` | the five cumulative dimension layers — substrate, integer, rational, griess, universal — each with its own `perceive` and `measure`, plus `escalate` | `project A B` |
| `information_loss.py` | what each layer conflates, where the boundaries are, whether addition descends, and the pigeonhole capacity bound | `report information loss` |
| `escalation.py` | the same audit at register scale: every register carrier rather than seven, by class key; the resolution ceiling and its collision classes | `report escalation` |
| `measure_view.py` | a measure word read against a comparison class as an exact magnitude, the widening audit that shows adding the reading gives nothing up, the comparative between two such uses, and the `related_to` triples the physics register can convert | `measure hot in tea`, `is cold in stellar_surface hotter than hot in tea`, `report measure` |
| `denotation_view.py` | the second pass over the `related_to` residue with `data_objects.denotation`'s verdicts in hand: what converts, what is repaired to `names_process_of`, what is declined by what the endpoint *is*, and the closure claim that nothing waits on a lookup | `report denotations` |
| `facets.py` | the six-facet partition of the 24 coordinates: strictly linear, mutually orthogonal, no facet redundant | `report facets` |
| `monster_stack.py` | the ten-plane 2-adic Monster stack, plane composition and pair repair | `report monster stack` |
| `multires.py` | the `F_2^4 <-> GF(4) x Z_4` fibration, column sub-lattices, cross-level inner and tensor products, the scale-invariance boundary | `report multiresolution` |
| `tasks.py` | three worked end-to-end tasks — a grid transformation, a physics derivation, a concept-graph walk | `task grid \| physics \| concepts` |
| `moonshine.py` | graded dimensions `V_0..V_10`, the j-function q-series, the Leech-to-Moonshine bridge | (library) |
| `niemeier.py` | the 23 Niemeier lattices as ADE root systems, with deep-hole types | (library) |
| `llvq.py` | Leech Lattice Vector Quantization: codebook-free angular search over the first six shells | (library) |
| `fwht.py` | the Fast Walsh-Hadamard Transform, `O(N log N)`, exact | (library) |
| `valorani.py` | Buckingham-Pi by exact rational nullspace of the EXT10 exponent matrix | `pi groups A, B, C, ...` |
| `exact_real.py` | a real held as a *process*: `x.at(k)` returns an exact `Fraction` within `2⁻ᵏ`, for any `k`. Roots of any degree by integer `n`-th root, `pi` (Machin), `e` (the exponential series) and `phi`; the dyadic tower of stand-ins and the level at which each is exposed; decidable inequality and refused equality; the delta-sigma modulator in one dimension (`\|average − target\| ≤ 1/N`) and in twenty-four over the Golay code, with the hull certificate for a target no quantiser can reach | `approximate <expr> to <n> places`, `report infinite values` |
| `real_expr.py` | written arithmetic over those processes: `+ - * /`, integer powers, brackets, `sqrt`, `cbrt`, `root(degree, x)`, `pi`, `e`, `phi`, and rational or decimal literals read as the rational they name (`0.1+0.2` is exactly `3/10`). Division searches for a nonzero witness to `WITNESS_DEPTH = 96` and refuses beyond it, naming the depth | `approximate ...`, `is <a> less than <b>` |
| `transcendental.py` | `exp`, `log` (natural, or `log(base, x)`), `sin`, `cos`, `tan` and a non-integer exponent `x^y`, each a process with a stated and paid-for error budget, all in exact rational arithmetic. `log` requires a positivity witness, searched to `POSITIVE_WITNESS_DEPTH = 96`, exactly as division requires a nonzero one; `x^y` is `exp(y·log x)` and inherits it | `approximate exp(1) to 20 places`, `is 2^pi less than 9` |
| `analogy_models.py` | analogy by **named relation** rather than by displacement: `periodic_step`, `reciprocal_dimension`, `scale_shift`, `lexicon_relation`. The first model that recognises `A : B` transports it to `C`; a model that recognises the pair but finds nothing there *refuses* and says where it looked | `A : B :: C : ?`, `report analogies` |
| `periodic_table.py` | period, group and block for every `Z`, computed from the period boundaries rather than tabulated — the coordinates `periodic_step` moves in | (library) |
| `element_coverage.py` | how sparse the element register is, and three widenings that invent no measurement: derive, estimate with the error measured, cross-check without merging | `report chemistry coverage` |
| `units.py` | the unit string of every quantity parsed and checked against its EXT10 exponents, and what an SI reading of the steradian would cost | `report units` |
| `term_arithmetic.py` | expressions written over register *names* — `energy divided by time`, `mass times velocity` — read into a dimension and back to the quantities that carry it | `compare`, `verify` |
| `fwht_decode.py` | the transform wired to something: all 4,096 Golay coset costs as one Walsh–Hadamard transform, with the tier at which the constant-time answer carries its own certificate | `report transform decoder` |
| `llvq_table.py` | the `O(1)` table `llvq.py` said was future work: the MOG's 16-entry column table, the 64 hexacode words and the 128 classes of 32 codewords, with a branch-and-bound decode that agrees with the 4,096-codeword scan on every vector tried | `report llvq` |
| `voronoi_walk.py` | walking to a hole of the Leech lattice and climbing to the covering radius, so a hole is *reached* rather than looked up among 196,560 facets | (library) |
| `deep_holes.py` | the Niemeier type of the hole a carrier sits in, read off the walk's trajectory and certified, against a derived catalogue | `report deep holes` |
| `deep_hole_classifier.py` | the pre-registered question *can the distribution of trajectories arriving at a hole name the hole?*: a declared 240-start ensemble, the arrival-share profile as the statistic, a nearest-reference rule with a stated refusal, and four controls of which the plain vertex count is the competitor that matters. Exact throughout, cached behind a digest of its sources | `report hole classifier` |
| `deep_hole_escalation.py` | the second deep-hole round: was the first round's failure the geometry or the layer it was read at?  A ladder of four readings — the first round's arrival shares, those shares widened by the strays it discarded, the exact rational measure of emission distances, and the two joined — at 240, 480, 960 and 1920 nested starts, with one gate: every reference hole recognises itself under a bare seed change.  The bottom rung reproduces the first round at 3 of 10, the best pre-registered cell reaches 9, and the extension rung reaches the gate at 10 of 10, where the full query set is 40 of 44 against 12 for the vertex count | `report hole ladder` |
| `stray_blind.py` | lattice item 10 (Phase 110): which pairs of deep holes a reading of distances alone must conflate.  The distance profile of an emission record is the arrivals at the one covering radius plus the stray spectrum, so two records of equal size are conflated exactly when their stray spectra agree, whatever their types (`GLM.StrayBlind.distances_eq_iff`); the census checks that prediction against the escalation ladder's own ensembles at every size — one radius for all ten holes, the predicted pairs equal the measured `L₃` conflations (`A_1^24`/`A_2^12`), so the `L₃` ratio is undefined wherever they persist | `tools stray-blind` |
| `share_ensemble.py` | lattice item 6 (Phase 121): the escalation ladder's ensembles extended from 1920 to 30720 starts at both seeds for the ten reference holes, run by `deep_hole_escalation.emissions` unchanged and stored as sufficient statistics (each emitted point with its exact squared distance and count, at every prefix size) beside the digest of the code that emitted them | `tools share-ensemble --write` |
| `share_separation.py` | lattice item 6 (Phase 121): the ladder's readings and cell statistics (`Q0`, `W`, `B`, `rho`) applied to the stored ensembles at every size from 240 to 30720, the per-hole ratio (`GLM.ShareSeparation.nearest_correct_local`) and the bound of `share_shift_le_matched` (sorted shift at most the vertex-matched shift) at every hole and size; the ladder's sixteen cells reproduced exactly | `tools share-separation` |
| `configuration_reading.py` | lattice item 6, the 28-vertex pair (Phase 122): the configuration reading `L5` — the arrival vertices joined as the hole's affine Dynkin diagram (one edge at squared distance `3r²`, two at `4r²`), each keyed by its component size and degree, the arrival shares pushed forward along the key — applied to the stored ensembles at every size, with the ladder's cell statistics, the control against the declared diagrams, the bound against the vertex-matched shift and the uniform-limit distances of all 23 Niemeier types | `tools configuration-reading`; `RequestProject/GLM/ConfigurationReading.lean` |
| `hole_census.py` | lattice item 7 (Phase 123): a reference centre for each of the thirteen Niemeier types the ten reference holes do not cover, in three declared stages (the declared walk continued for 2,048 seeds, the `Ã_n` cycle construction for a type with an `A_n` component, the pilot's seeds), each certified by the frozen path, and every new reference's ensemble at both seeds to 7680 starts stored as sufficient statistics | `tools hole-census --write` |
| `configuration_queries.py` | Phase 123, part B: the `L5` profiles of the escalation round's 44 deep-hole queries and of the ten references at 1920 starts, with the joint reading's verdict on each query (the stopping rule), stored beside the digest of their sources | `tools configuration-classifier --write` |
| `configuration_classifier.py` | Phase 123, part B: `L5` in the deep-hole answering path — answer the nearest reference only inside half its distance to the nearest other reference (`GLM.LatticeCompletion.config_answer_sound`), else refuse; every other type outside its certified radius issued as a certified absence (`config_absent`, which is `GLM.DeepHoleFailure.per_type_absent` at `L5`); against the ten references and against all 23 | `tools configuration-classifier`; `report hole configuration`; `RequestProject/GLM/LatticeCompletion.lean` |
| `empty_rungs.py` | lattice item 3 (Phase 123): Construction A candidates for the empty norms 2 and 256 of the power-of-two ladder (`D12^2`, `D8^3`, `D4^6`; `8E8^3`, `8D4^6`), their minimum norms and kissing numbers by enumeration, exact block-by-block quantisers checked locally, and the declared filling rule run through the norm family's audit and retirement rule | `tools empty-rungs --write` |
| `lattice_completion.py` | Phase 123: the `L5` cell over all 23 reference holes at every size, the control on the new holes, and every mark of the lattice round, read from the three stores | `report hole configuration` |
| `patience_census.py` | Phase 123, part A, post hoc: the three census centres the second certifying reading could not finish, re-read with 1,600 probes and a patience of 240 starts; all three certified as the type the walk named, and their ensembles taken to 7680 starts | `tools patience-census` |
| `frozen_path.py` | Phase 123, mark B5: every evaluation case before the round, as the query-escalation store recorded it, asked again; status kept for 178 of 178, and every moved text listed with a declared cause | `tools frozen-path` |
| `probe_budget.py` | Phase 124: the certifying reading with no barren stop and a budget of 1056 starts (`GLM.ProbeBudget.budget_serves_every_type`); the share hypothesis on the stored ensembles, the 23 references and 256 held-out walks under the rule and under the census convention | `tools probe-budget` |
| `ops_ladder.py` | Phase 125: the owner's DevOps-ladder note as a register — 97 terms in ten tiers, each a declared composition of lower ones; the relation reader (part of, shared parts, least common terms, ground overlap), a carrier and codec per term, the projection onto the Geometric–Cybernetic ladder and 14 cross-overs to objects the package already held | `tool ladder`; `tools ops-ladder` |
| `batch_machine.py` | Phase 125: GLM-BAT, a declared fragment of the batch language, and its machine over an in-memory file system; the control-state cycle certificate (`GLM.OperationsLadder.never_halts_of_projected_repeat`), idempotence in state, drift and the reconciling program, pipelines with rollback, unreachable lines; Phase 126 added `inert_variables`, `is_closed_inert` and the forgetful re-reading of an undecided run (`GLM.InertCounter.never_halts_of_inert_repeat`); Phase 130 added `counters`, `first_change`, `jumped_run` (the counter-lasso reading: a pass whose counters come back translated is jumped up to its first changing comparison, or certified never to halt — `GLM.CounterLasso.halts_of_jump`, `never_halts_of_lasso`) and `plain_run` | `tool machine` |
| `batch_speech.py` | Phase 125: each GLM-BAT instruction as one English sentence and back, programs written in English, the questions a program can be asked, and column 3 — a standalone Python transpilation run under `python3 -I`, with its mutations | `tool machine` |
| `inert_counter.py` | Phase 126: the inert-variable battery N1–N10, its questions, the `never_inert` certificates and mutations, the non-interference on Phase 125 and the soundness control (marks I2–I6); the rule itself is `batch_machine.inert_variables` | `tools inert-counter` |
| `counter_lasso.py` | Phase 130: the counter-lasso battery L1–L12, its seventeen questions, the `run_jump` and `never_lasso` certificates and mutations, the non-interference on Phases 125 and 126 and the soundness control against plain runs (marks C2–C6); the rule itself is `batch_machine.jumped_run` | `tools counter-lasso` |
| `constant_bound.py` | Phase 131: constant bounds and repeated output — the battery K1–K10, its fifteen questions, the certificates and mutations, the non-interference on Phases 125, 126 and 130 and the soundness control (marks B2–B6); the rule is `batch_machine.jumped_run` with `extended=True` | `tools constant-bound` |
| `affine_output.py` | Phase 132: passes that print a counter, long output and the diagnosis of a refusal — the battery P1–P10, the diagnosis battery, twenty questions, the certificates and mutations, the closed-form predictions, the non-interference on Phases 125, 126, 130 and 131 and the soundness control (marks A2–A8); the rule is `batch_machine.jumped_run` with `affine=True` and `batch_machine.growth_diagnosis` | `tools affine-output` |
| `designed_substrate.py` | Phase 133: the designed substrate — the `sender tag` and `soft certificate` stages over `carried_fork.CarriedFork`, the gentle soft ensemble, the one-bit extensions of the punctured code and their silent miscorrections, the negative-space floor and the controls (marks S1–S8); proved facts in `RequestProject/GLM/DesignedSubstrate.lean` | `tools designed-substrate` |
| `norm256_hex.py` | Phase 127: the norm-256 rung of the power-of-two family — the candidates `R256`, `16Z` and `H16` (first-hex-digit reading, proved nearest by `GLM.HexRung.floor_bucket_nearest`), the hex-colour membership shortcut for the rotated Leech rung, the filled ladder and its held-out reading (marks H1–H8) | `tools norm256-hex [--write]` |
| `cell_guard.py` | Phase 128: the cell guard — a rung answers its cell's single carrier only when the query's distance to it plus its distance to the cell's centre is below the packing radius, which makes the answer the strictly nearest carrier (`GLM.CellGuard.guarded_strict_nearest`); the quantiser hypothesis, the nearest-carrier reading, the retirement rule read on two sets, the third query set and the placement counts (marks Q1–U1) | `tools cell-guard [--write]` |
| `placement_guard.py` | Phase 129: the placement guard — the cell guard with a radius stored per cell, the distance from the centre to the nearest other carrier (`GLM.PlacementGuard.placed_strict_nearest`); the radii, the fourth query set and the four-set reading beside the cell guard and the unguarded ladder (marks P1–U2) | `tools placement-guard [--write]` |
| `operations.py` | Phase 125: the battery M1–M25, E1–E6, Q1–Q18 and R1–R5, the marks O2–O9, and the post-hoc agreement of the machine and column 3 on generated programs | `tools ops-ladder [--agreement]` |
| `blueprint.py` | `glm_unification_blueprint.md` turned into a live claim ledger: every testable sentence recomputed against the package, each given one of four verdicts | `report blueprint` |
| `engine.py` | the thermo-dynamic carrier engine of Part III assembled from parts the package already had — cam, accumulator, escapement, lattice snap, radiator, turbocharger, gearbox — so the section's headline precision figure is measured rather than quoted | `report engine` |
| `mantissa.py` | IEEE-754 binary64 modelled exactly in integers and `Fraction` (no float is ever constructed) and its bit allocation compared against the exact binary expansion, so floating-point drift is *located* | `report mantissa` |
| `reversible.py` | Part V: binary counting against the binary reflected Gray code, Toffoli and Fredkin on the 24 coordinates, and information carried as kinks in a circular string rather than as coordinate values | `report reversible` |
| `noise_lab.py` | noise used as the computation rather than as a representation: signal-driven and cascaded (MASH 1-1) delta-sigma loops with the `O(1/M²)` triangular-window law, closed orbits, interacting tones read by an exact Walsh spectrum, and a subtractive-dither sweep, and the vector loop whose error returns through a rational matrix (the `1/(2N)` law at the identity, the dead zone when the feedback contracts, equivariance under any permutation the matrix respects) — all exact `Fraction`, no randomness | `report noise` |
| `wobble_landscape.py` | the pre-registered question *is alpha's gap structure distinctive?*, answered in one number: the closed-form gap spectrum from the continued fraction (Ostrowski stage by stage, checked against a run), two magnitude-matched nulls enumerated exhaustively, an exact Golay null, and the bit score `log2(1/p) - log2(m)` as a rational bracket. Exact throughout, cached behind a digest of its sources | `report landscape` |
| `wobble.py` | the spectral signature of a constant, with the law beside every measured column: entropy, run lengths, transition rate and one-density are closed forms of the target (`Sturmian.lean`), plus the oscillator table, the exact resonance sweep and the quality-factor scan | `report signature` |
| `now_receipt.py` | the supplied *History Recorded in the Now* studies decided rather than illustrated: what a delta-sigma accumulator records (the fractional part of the integral, and nothing else), the control those studies omit, an exhaustive collision census, the grid bound that replaces their extrapolated capacity, the seven “dimensions” reduced to three free readings, and the declared task set answered or refused with a witness (`NowReceipt.lean`) | — (study instrument) |
| `now_float_control.py` | the second of the package's two declared float sites, and the only one in this package (D9, D11): the same loop run in `float` beside the exact one, to settle the supplied claim that a float substrate cannot hold the accumulator — nothing the system computes with imports it | — (study instrument) |
| `drift.py` | the prime-iteration stress test in three regimes — exact rationals, an exact binary64 model, and binary64 truncated to a fixed number of displayed digits — with no float constructed anywhere | `report drift` |
| `catalog.py` | `glm_study_findings_catalog.md` turned into a live claim ledger, in the same form as `blueprint.py`: 58 testable claims, each recomputed and given one of four verdicts | `report catalog` |
| `containers.py` | the instrument behind the first companion study: eight constants profiled through three containers — the exact generator and the number of steps it needs to reach a stated precision (an integer comparison, no logarithm), the delta-sigma stream and its statistics, and the 24-dimensional projection tested against the convex hull of the Leech minimal vectors with a certificate on both sides rather than a sample | `report containers` |
| `companion.py` | the two companion preprints turned into a live claim ledger, finer than `catalog.py`'s because the preprints state the projection, the indexing and the alphabet their summary omits: 49 testable claims, each recomputed and given one of the same four verdicts | `report companion` |
| `higher_lattices.py` | the `24 -> 32 -> 48` ladder of extremal even unimodular lattices: the Barnes-Wall rung `BW_32` by Construction D over `RM(1,5) < RM(3,5)` with its 146,880 minimal vectors and three-resolution address, and the 48-dimensional ternary rung `P_48p` with its centre density `(3/2)^24`, every quantity built rather than quoted | `report lattices` |
| `adversarial_guard.py` | the adversarial set: `tool adversarial [<key>]` runs the 37 declared cases through the router, reports 0 confident wrong answers, every refusal's witness and safe coverage apart, and answers with the case's own text | `tool adversarial` |
| `adversarial_tasks.py` | the declared cases: six each of mistyped/ambiguous names, cross-table comparisons, holes, no-row questions and unheld facts, plus seven controls that must answer | — |
| `dialogue_state.py` | typed multi-turn state: `tool dialogue <id>` keeps one `TurnState` per turn (intent, the rows it named, the candidates, the scale and exact value, the refusal reason) and replays one of the 30 declared dialogues — an ask naming the candidates where a reference is ambiguous, a `scale-conflict` where two turns are on different scales, an exact sum where they share one, and a refusal carried forward | `tool dialogue` |
| `dialogue_tasks.py` | the 30 declared dialogues: six each of distractor, tie, scale, clarify and carry-forward, with the expected outcome of each last turn | — |
| `tie_forward.py` | the tie-forward round's measurement: runs the 24 declared dialogues under `Dialogue` with set operations on and off, checks `describe-many`, `field-of-each` and `extremum-over-present`, the guard group, and the old 30 dialogue control | `tool tie-forward` |
| `tie_forward_tasks.py` | the 24 declared tie-forward dialogues: six each of describe-many, field-of-each, extremum-over-present and guard, with the exact expected values, winners, omitted rows and refusals | — |
| `derivation_planner.py` | the typed derivation planner: `tool plan <id>` reads one pre-registered task's premises, checks four preconditions in a declared order (the law, a hole, the unit, the unknown count), then composes the answer exactly with the steps that reached it, or refuses at the first precondition that fails and names it; sixteen laws, seven quantities, and no float on the path. Seven of the laws are not columns at all: the exact squared distance of two rational points in any dimension (Phase 276, reached from an ordinary question by `ask_geometry`, Phase 277), and the canonical prefix code with its Kraft sum (Phase 278), computed by the functions of `coding_theory`, and read from the frame's own phrase `construct prefix code with lengths 1, 2, 3, 3` by `ask_prefix_code` (Phase 279); and unique decodability of a declared code (Phase 280), decided by `coding_theory.decide_words` -- the same function `decide_code` calls -- and read from the frame's own phrase `decide unique decodability: 0, 10, 110, 111` by `ask_unique_decodability`, so the frame of `runtime/derivation_two_frames` and the declared path share one reader and one refusal model (14 December 2026); and maximum entropy of a declared support and constraints (Phase 281), derived by `maxent.maximum_entropy` from the log-partition function and read from the frame's own phrase `derive maximum entropy density on ...` by `ask_maximum_entropy`, whose constraints `maxent.parse_constraints` reads (14 December 2026); and the eigenvalue problem of a declared equation and two conditions (Phase 282), solved by `spectral.eigenvalue_problem` and read from the frame's own phrase `solve eigenvalue problem for ...` by `ask_eigenvalue_problem`, with a Robin end still reaching the frame that solves it (14 December 2026); and the transmission coefficient of a declared potential and energy relation (Phase 283), solved by `spectral.transmission` from the matching conditions at `x = 0` and read from the frame's own phrase `derive transmission coefficient for ...` by `ask_transmission` (14 December 2026); and the radix-2 FFT of a declared size and direction (Phase 284), derived by `fft_derivation.derive_fft` and read from the frame's own phrase `derive decimation-in-frequency fft for N = ...` by `ask_fft` (14 December 2026) | `tool plan` |
| `exact_bound.py` | a named real to k bits, with the bound: `tool bound <real> to <k> bits` asks the value's own process for a rational within `2**-k`, states that bound and the interval it names, answers a value held exactly with a bound of zero, and refuses a depth past the declared cap of 4096 bits | `tool bound` |
| `exact_compare.py` | an order question answered exactly: `tool compare <a>, <b>` decides which of two written reals is below the other by exact rational arithmetic, reports the precision at which they separated with both rationals and the slack as its certificate (no budget at all where both sides are rationals known exactly, the study's §6a repair), refuses by name when the declared budget of 96 bits runs out first, and reports the 53-bit rounded answer beside it as the item's control — computed as exact rational rounding, so no float sits on the path | `tool compare` |
| `exact_surd.py` | canonical multi-radical equality for written surds: sums of rational multiples of square roots of distinct square-free integers, prime-conjugate division and rational-square denesting, with equality by Besicovitch linear independence; `exact_compare.compare_notation` tries it whenever a side contains `sqrt` and `tool compare` reports the canonical forms at 0 bits, while `pi` and non-denestable nested roots keep the process comparison's `undecided` | `tool compare` |
| `exact_simplex.py` | an exact rational two-phase simplex with Bland's rule: maximize a linear objective over `Fraction`s with `<=`, `>=` and `=` constraints, refuse an infeasible or unbounded program by name, and read a written program or payoff matrix; also the exact value and mixed strategies of a zero-sum game, the coupled packing grow step of the supplied engine, and that step's final coordinates on both declared grids (the rotated squares use the supplied rational proxy `181/256` for `sqrt(2)/2`), all with no float on the path | `tool simplex`, `tool simplex packing <5\|10>` |
| `cross_domain_atlas.py` | the ten exact cross-domain witnesses of the supplied exact-arithmetic atlas (Gauss map, Hilbert, Cassini, D'Hondt, dead ReLU, simplex sign, PageRank, branching, rotation and audio, currency triangle), recomputed in Fraction; no float on the path | `tool atlas` |
| `pirg_decide.py` | the capped rational comparison from `pirg_lattice`: `decide(x, boundary, cap)` returns `cert_event` or `cert_not_event` with a Farey bracket witness, or `inconclusive` when the cap cannot force it; non-negative exact rationals only, no float on the path | `tool compare capped` |
| `yaml_aliases.py` | YAML anchors and aliases over a declared two-record slice: `yaml.compose` with `yaml.BaseLoader` records unique scalar leaves once and alias paths with target and anchor, without duplicating aliased scalars | — (language harvest) |
| `yaml_tags.py` | the YAML tags census over all 51 supplied YAML files under `source_material/` read with `yaml.parse` and `yaml.BaseLoader`: 0 explicit tag events and 0 parse errors, proved by 7 positive and 5 negative controls; adds no record | — (language census) |
| `yaml_nodes.py` | YAML non-scalar nodes below the root of `LEECHLEAN_STUDY.yaml`: every mapping and sequence becomes a record with its path, kind, child count and emptiness (14 mappings, 26 sequences, 18 empty), without a float on the path | — (language harvest) |
| `exact_input.py` | the supplied `Process-Based Exact Arithmetic` LLL decimal recognizer and approximate-input floor: `tool recognize <decimal> within <eps>` lifts a decimal to a small quadratic surd `a + b*sqrt(s)` by pure-integer LLL or answers undetermined, and `tool measurement <lo>, <hi> against <real>` answers below or above with an exact certificate, equal for a point floor, or undecided overlapping with the non-refinable floor; no float on the path | `tool recognize`, `tool measurement` |
| `arc_relation_graph.py` | the supplied `ARC_AGI/ARC_50` colour-relation graph read with `parse_float=Fraction`: 161 unique nodes, 140 edges, weight 2,022 reconciled across seven transform types, 92 colour pairs, 10 global colour mappings with 7 distinct values, and exact position deltas and size ratios; also compares the 50 ARC_50 task files with `arc_agi_17` and records the `04` folder evidence; no float on the path | `tool arc graph` |
| `erdos_lane_a.py` | the supplied `erdos_lefttosolve_study` Lane A reading of its four surveyed candidates: 113 Sidon sets of size 1..3 in 0..8, 556 coprime AP product checks for four (k,l) pairs with 0 perfect powers, the exact Harborth identity and 12 centred-hexagonal lattice cases, prime-power orders 2..11 with Bruck-Ryser excluding 6 only and order 10 stalled, and every refusal, stall, trap and zero wrong results logged; no float on the path | `tool erdos lane` |
| `sextet_atlas.py` | the Golay code's sextet atlas, computed from the code's own octads: `tool sextet` gives the census (759 octads, 10,626 tetrads each in five octads, 1,771 classes of six, the octad profile 15 / 384 / 360 on every class, Lemma EIO on 10,626 of 10,626, 77 orbits of 23), `tool sextet 1,2,3,4` gives one tetrad's class (its six tetrads, its five octads, its profile) and `tool sextet orbits` gives the 77 orbits; the derivation moved here from `tests/test_sextet_atlas.py`, which now asserts against it | `tool sextet` |
| `physical_compiler.py` | the cent compiler on the answering path: `tool compile <formula>` runs the supplied compiler and reads out its answer — the atomic steps in order, the implementations enumerated with the delta-sigma count, the cheapest with its components and cost, the five fidelity layers, the SPICE netlist (template, match status, line and element counts) and the certificate's status with its named gaps — with the compiler's own boundary (a declared proposal, not a fabricated device) carried in every answer, and a guard that refuses a symbol which is not one of the GLM's 149 quantities, because the compiler would take it as one; `compile_report` recomputes the study's seven marks | `tool compile` |
| `substrate_inspection.py` | the GLM looking at its own substrate, ported from `glm_vision_experiments_v14`: `tool inspect <row> [in <register>]` reads one register row as the item's three faculties do — the carrier's shape and kind index, the codec's decode verdict and its own reason, support and peak coordinate, the exact squared length in the plain and the Griess form, the three nearest rows by the shipped metric, and the operations that reach it — and `tool inspect number|day|mask|compound ...` looks at a constructed meaning the same three ways (with the mask's Golay delta-sigma reachability); `inspection_report` recomputes the study's five marks over all 149 lexicon rows | `tool inspect` |
| `register_mix.py` | the exact dial between the coordinatewise bundle and the hard selection, promoted out of the attention sandbox: the two-sided Cauchy-Schwarz scale that bounds every score in `[0, 2]`, the softmax at a declared rational temperature with its Taylor depth computed from the measured range and its remainder bounded, the cold end (uniform weights, depth 0), the cost instruments (depth, bits, effective support) and the refusal above a 96-term budget; the shipped selector's own answer printed beside each turn, because the dial is an instrument and not a selector | `tool mix <row> at <temperature>` |
| `dimension_ladder.py` | the record sphere packings in dimensions 1 to 24, exactly: the centre density and the gain over the grid as rationals (`delta²`, `g² = delta² 4ⁿ`), the two proved sets kept apart (packings `(1, 2, 3, 8, 24)`, lattices `(1..8, 24)`), the ties E8 = BW16 = Λ₁₇ and Leech = 16 × E8 in `delta`, the non-monotonicity at 12 and 13, and the plane-to-lattice bridge `D₃ = L × Z` verified both ways on an enumerated box with the `(111)/(001)` section ratio `4/3`; three perturbation controls, and no float or square root anywhere | `tools dimension-ladder` |
| `shell_sigma.py` | delta-sigma with a *large* alphabet — a Leech shell rather than a bit or a codeword: the matched rule and the separating certificate, each with its law in `ShellSigma.lean`, and a temperature read off a deterministic loop with no randomness anywhere | `report shells` |
| `lean_address.py` | a deterministic Leech address for every declaration of the Lean development: the 24-coordinate feature map, the scale sweep, exact read-back, and the three-scheme separation measurement that says how much of "nearby address" is meaning and how much is arithmetic. It **builds** the address book, which means reading every source of the development | `report lean` |
| `lean_book.py` | the other half: it **answers** from the book `lean_address.py` writes, opening one generated file and naming no source of the development, so a reader that only needs what the book records does not depend on the tree it came from | — |
| `directives.py` | `PROJECT_DIRECTIVES.md` read as a live document: each standing rule paired with the instrument that would fail if the rule were broken, and the instrument's presence checked rather than asserted | `report directives` |
| `pipeline.py` | the study-to-test-to-implemented pipeline, with the stage each piece of work has reached computed from the tree rather than claimed in prose — the instrument for directive D5 | `report pipeline` |
| `harmony.py` | the musical third of the catalogue's universality claim, tested rather than repeated: the exact rational by which equal temperament misses each of the 28 intervals of the harmonic register, the fifth that never closes (counted here, proved for every `n` in `Harmony.lean`), Kendall's tau between Tenney height and Euler's gradus, and the interval-by-interval Leech decode measured against an undecoded control | `report harmony` |
| `economics.py` | the economic third of the universality claim: 21 quoted prices as exact rationals, the magnitude bucket decided by integer comparison, and the undecoded control that does as well | `report economics` |
| `name_coordinate.py` | a coordinate for the declaration's own name, exact integer arithmetic on the name itself, with the resolution ceiling it lifts and the four control coordinates it is measured against | `report names` |
| `salvage.py` | the first reading of the supplied archive: the eleven results retrieved from it, each recomputed from the substrate and each also a theorem in `RequestProject/GLM/` | (library) |
| `salvage_second.py` | the second reading: eight further results — the cube surface, the read quantum, the Gray jump, the grid tension bounds, the conditional lobe, the mode algebra, the free cube symmetries and the mirror argument that caps them at 24 | (library) |
| `deep_dive.py` | the two questions the first reading left open, both answered no: the archive's 44 balanced octads against the null census of all 735,471 eight-subsets, and its relaxation shown to reach the code but not the nearest codeword | (library) |
| `search_loop.py` | the archive's reasoning loop read as a program space: what the hard gate admits, what the ranking cannot separate, and the loop's soundness, monotonicity and termination | `report searchloop` |
| `retrieval.py` | the address book used as a retrieval index, and the controls that decide whether it earns the role: eight ranking schemes over the Lean corpus — address, raw features, a lexical address book, a plain text search, a name search, a digest, a seeded reshuffle and a random order — scored against closed-form chance, with the completeness bound of `Retrieval.lean` checked pair by pair | `report retrieval` |
| `stack.py` | the faculties arranged as a stack rather than scored one at a time: a confidence that says when the leading faculty has no evidence for *this* query, a stated gate, and an interleave that lets the two geometric address books answer when it abstains — measured against the text control on a tuning stride, a disjoint held-out stride and bare goal queries, with a digest-and-reshuffle relay as the control | `report relay` |
| `vision_grid.py` | the grid half of `glm_vision_experiments_v14` at scale on the supplied ARC_50 tasks: `vision_grid_report` reads 50 tasks and 167 training pairs, proposes 600 candidates, the eight-dimension filter keeps 52 and cuts 548 (exact share 137/150), 0 false cuts, 1 verified rule (`1e0a9b12`) solves its test, 0 wrong and 49 tasks refused; all counts exact, no float on the path | `tool vision grid` |
| `vision_stack.py` | the same relay in the grid register: a generator, an eight-dimension visual filter and a cross-domain check over the 50 ARC training puzzles, with the carry table saying which faculty supplied the rule that verified | `report relay` |
| `anonymous.py` | the register where the structural address is the only faculty still reading: a query whose identifiers are not the corpus's, modelled by renaming everything outside a declared vocabulary, with every faculty scored on both readings of the same 838 queries, the invariance of the syntax coordinates checked coordinate by coordinate against the shipped feature map, and the stack's own gate left untouched | `report anonymous` |
| `controller.py` | the propose–check–refuse loop: a bounded beam over dimensional derivations from the ten EXT10 generators, six heuristics including two address-guided ones, every returned plan re-verified independently, and two kinds of refusal — exhausted, and unreachable with an invariant proof | `report controller` |
| `generative.py` | generated instead of stored, and checked against what it replaces: the zero-storage script's Leech sieve measured over the whole kissing shell, the one-line repair that restores the Golay condition, an exact coset decoder that gives the true nearest lattice point, the closed-form constants scored against certified processes, and the storage audit of this package's own artefacts | `report generated` |
| `pcgs.py` | the proof-carrying generative substrate: a generated object answers with a certificate and an exact ledger, never with a bare value — Reed–Muller `RM(1,m)` generated from its evaluation basis with the weight distribution its theorem forces, the number-theoretic transform generated from `(p, g)` with the radix-2 algorithm checked against the definition that is proved invertible, a stencil operator and a transducer, the cost algebra (operation counts and information bits, replacing CPU cycles and RAM bytes), the Landauer/CMOS physical layer in exact `Fraction`s, and the break-even query count at which a stored table starts to pay | — |
| `combiner.py` | what XOR is doing here: the sixteen coordinatewise combiners, the eight affine ones the code is closed under, the pigeonhole bound on what a narrow output loses, and the inventory of every XOR site in the package | (library) |
| `tie_break.py` | what a nearest-point tie is and what breaking it by index costs: the tie classes enumerated, the decoder's rule shown not to be the canonical one, and the read-back shown unchanged either way | (library) |
| `certificates.py` | derivations that carry their proof: `bezout(a, b)` returns the gcd with integers `x, y` such that `ax + by = g`; `solve_linear(a, b, c)` returns every integer solution of `ax + by = c`, or an impossibility certificate that `gcd(a, b)` does not divide `c`; `factorise(n)` factorises by trial division with each factor certified prime, and refuses past the stated bound rather than guess. A certificate that fails its own check raises — the planner's certificate frame | `solve 12x + 18y = 30 in integers`, `bezout coefficients of 240 and 46`, `factorise 360` |
| `carried_fork.py` | the six deep-hole candidates of a Golay read carried as a fork with a ledger, resolved by a later decision — the declared cases (closed world, named), a second reading, an unsure set — and the Leech lift of the tie (a certified A₁²⁴ deep hole) with a soft-reading estimate kept beside the fork; K1–K4 scored against their declared marks | `python3 -m glm_universal.tools carried-fork` |
| `substrate_cognition.py` | the nine pre-registered substrate-native cognition experiments (X1–X9): the Golay decoder's fork, two offset dyadic towers, the TAX coherence descent, reversible gates on packed words, the delta-sigma wobble, interval-valued element masses, the certificate frame, continued fractions against delta-sigma and the Weyl-vector null — each scored against its declared mark | `python3 -m glm_universal.tools cognition` |
| `intervals.py` | exact rational intervals (item E1): `Interval` with `as_held` (a held decimal read at the precision it was written to), `compare_intervals` (which refuses with `overlap` when two intervals meet at more than one point) and `IUPAC_WEIGHTS`, the declared 30-row standard table; standard library only, so the planner's interval frames read it without importing the experiments module | `python3 -m glm_universal.tools cognition` (X6) |
| `stability.py` | how far an address may be perturbed before it moves: exact radii and residuals, the two certificates `Stability.lean` states, and the census of the declarations at radius zero | (library) |
| `exactness.py` | the D7/D9 inventories: every site in the package where a float could be constructed and every cryptographic digest, each declared with its reason, so an undeclared one fails the suite | (library) |
| `norm_escalation.py` | escalation over the power-of-two norm family rather than over the named constructions: the densest rung at each minimum squared norm, a declared coarse-to-fine order, the two retirement clauses, the bounded repair that substitutes or drops a retired rung, and the length sweep that finds where safety is lost | `python3 -m glm_universal.tools normladder` |
| `operation_escalation.py` | the same escalation discipline applied to operations other than retrieval — the register, dimension, chemistry, physics, harmony and program-text classifications and the equation check — each with a unanimity refusal contract and each scored against a substrate-removed control and a label prior | `python3 -m glm_universal.tools operations` |
| `second_reading.py` | a second reading required to agree before an operation answers: the code-layer reading (median binarisation, complete Golay decoding) and the metric-layer reading (exact `l1` distance with a declared margin), the strict and veto guards over them, the matched-refusal and reshuffled-label controls, and the four marks declared before the measurement | `python3 -m glm_universal.tools second-reading` |
| `blockers.py` | what stands between the system and fuller reasoning, measured: the pre-registered natural-language probe with its questions, scoring and pass mark declared in the module, the lexicon coverage and Python feature censuses, the program-text addressing measurement against its control, and the ledger that separates table lookup from addressed lookup from derivation | `python3 -m glm_universal.tools blockers` |
| `field_surface.py` | the field surface's own measurement: a second translation table over the ten questions the oracle called held and unreachable, scored beside the frozen one under the same locus and no-smuggling rules, with the one question declared unreachable before the run named there | `python3 -m glm_universal.tools fieldsurface` |
| `coordinate_order.py` | the ordering operation: one coordinate read off two rows through the field surface and ordered exactly in rationals, or refused — `unreadable`, `not-ordered`, or `different-scale`, the boundary the operation exists for, since two readings are comparable only on one scale. Seven comparisons declared before they were run, and the probe question the field surface left open re-scored through the same oracle | `python3 -m glm_universal.tools ordering` |
| `column_extremum.py` | the extremum operation: one coordinate read off every row of one declared table through the field surface and folded exactly, with every row attaining the end reported rather than one of them chosen, or refused — `no-such-column`, `mixed-scale`, `not-ordered`, or `incomplete`, the two middle-and-last being the boundaries it exists for, since a column gathered from two scales is not one column and the extremum of the rows that happen to be filled in is a wrong answer rather than a partial one. Eight columns declared before they were run | `python3 -m glm_universal.tools extremum` |
| `scale_conversion.py` | the declared table of conversions between scales, and the refusals it removes: one row per scale naming the quantity it measures, its unit, and the exact rational `factor`/`offset` that carry a reading into the quantity's canonical unit, with `factor > 0`. It is a declaration, not an inference — a scale the table does not name stays refused exactly as before — and it lets the ordering operation compare two readings of one quantity under two field names, and the extremum operation gather a column by quantity across every declared scale of it | `python3 -m glm_universal.tools scales` |
| `probe_oracle.py` | blocker 1's own experiment, run: each of the twenty pre-registered probe questions hand-written into the query grammar, with the field that must carry the answer declared beside it, and every question classified `parsed` (a query answers it), `surface` (a register row or a shipped function holds it and no query kind returns it) or `absent` (nothing holds it). No measurement cache: twenty live queries take seconds | `python3 -m glm_universal.tools oracle` |
| `role_binding.py` | role–filler binding: a typed relation between two named carriers written as one 24-bit word, `bind(role, a, b) = role · parity(a) ⊕ parity(a) ⊕ parity(b)`. Exclusive-or is a group operation, so unbinding is the same operation again and the filler's *reading* comes back with no side condition; turning that reading into a **name** is a second and strictly weaker step, which refuses under `ambiguous-recovery` or `no-carrier` whenever the register's parity readings do not separate the filler. The supplied elementwise-product binding is kept beside it as the refuted control | `python3 -m glm_universal.tools binding` |
| `typed_plans.py` | the typed question planner's measurement: the frozen probe, its paraphrases and the pre-registered held-out, adversarial and stress sets asked through `GeometricSession.ask` and through the planner (`runtime/semantic_plan.py`), scored against labels written before the planner existed, every gain classified as a table read, an address or a derivation; the report is stored behind a digest (`python3 -m glm_universal.tools plans --write`) |
| `trajectory_licensing.py` | the licence tag and the demotion set of `CONVERSATION_LICENSING_STUDY.md` §2: the declared chains tagged by the register's own admission test, asked in the order that can refuse, with the byte-for-byte control, the answers strict mode gives up, and the missing-node proposer read under the supplied `nearest-held` rule and the declared `midpoint-exact` one | (study instrument) |

| `formula_wheel_vna.py` | the three supplied calibrated VNA S11(f) Touchstone traces read exactly and read-only: byte sizes and SHA-256, option line, strict frequency order, exact `Fraction` values, exact squared magnitudes, `short.s1p` 201 of 201 points exactly `-1 + 0j`, `ring slot measured.s1p` 101 of 101 passive points, no float site and no RF-validation claim | `tool formula wheel vna` |
| `rgb_inputs.py` | the supplied MPEG-1 Layer III audio snapshot and puzzle CSV read exactly and read-only: 52 frames of 835 or 836 bytes, 59,904 frame samples, exact duration 1664/1225 s, 1,000 puzzle rows, 30,415 tokens checked against both stored Step 41 stream views (1,000/1,000 each), no PCM decode | `tool rgb working inputs` |
| `wiring_availability.py` | the availability census of the machine: 104 tools, 241 openings covering 85 tools, study `recomputed_by` names, intake records and `glm_use`, and the reasoning wiring census (385 modules, 309 reached, 76 declared, 0 undeclared, 0 stale) | `tool wiring availability` |
| `lorentzian_plurality.py` | the plurality rule over agreeing groups: the strictly largest group answers, a tie or no positive weight is refused, and `independent_plurality` refuses until the caller grants the source condition (wrong examples independent, honest group larger than any one decoy group) | (library) |
| `source_standing.py` | weights from a source's declared standing (supplied 1, written 2) read by path through `knowledge.source_tiers.tier_of`, exact `Fraction` weights, and negative or undeclared standings refused by name | (library) |
| `lorentzian_holes.py` | the lift and evidence space on Leech-level address ties: the equal exact score `1 - distance2 / 2` for every tied root, the evidence identities on a tie class, and the figures for all 23 deep-hole types (`W = k h`, `D = 2 W`, norm `-2 W^2`) | (library) |
| `lorentzian_standing_measure.py` | the source-standing weights measured on the real physics and semantic evidence benchmarks with the rules unchanged: every real example has weight 2, so weighted figures equal unit weights there, and a declared mixed-role control moves decoy2 and decoy3 | (library) |
| `lorentzian_hole_geometry.py` | the actual geometry of all 23 deep-hole types, read from the stored certified centres and vertex sets: Leech vertices at raw distance 16, certified diagrams, marks summing to `h`, consensus at the centre, and the lift score 0 | (library) |
| `lorentzian_query.py` | a read-only query: `address NAME` reports the Leech-level tie certificate of that address feature vector, and `type ROOT_SYSTEM` reports the evidence figures of that deep-hole type | `python3 -m glm_universal.reasoning.lorentzian_query address NAME` |
| `lorentzian_address_census.py` | a read-only census of the address tie certificates over the whole address book: tie-size histogram, unique and tied declarations, largest class, worst squared distance and the equal-score check on every distinct feature vector | (library) |
| `compute_thermo.py` | exact cost and temperature-change model of computing operations: Read, Write, Erase, XOR and Refuse each have a positive switching cost, Write and Erase also pay the Landauer floor at the current temperature, the hardware's switch energy rises linearly with temperature and each operation raises the temperature by heat / heat capacity, the hardware can hold one base switch energy per operation (`operation_switch_energies`, `switch_energy_for`), calibration solves for a shared base switch energy or one base switch energy per operation from measured heats while refusing a measurement below the Landauer floor, and all values are exact `Fraction`, no float | `python3 -m pytest src/glm_universal/tests/test_compute_thermo.py`; cold module |
| `compute_thermo_report.py` | a read-only report using `compute_thermo.py` on one existing PCGS example, NTT(17,4) forward: exact baseline, calibrated and operation-calibrated operation cost tables for Read, Write, Erase, XOR and Refuse, a declared operation-specific calibration block (`operation_calibration`: factors Read 1, Write 2, Erase 3, XOR 1 and Refuse 1/2, all stated model inputs), the 17-step temperature trajectory with exact heat and temperature rise at each step, and a ranking check of four PCGS costed examples that separates three effects: model mapping (`model_mapping_changes_pcgs_ranking`: PCGS physical ranking against thermo baseline ranking, true because the thermo schedule charges one switching unit per erased bit and swaps RM(1,4) encode and NTT(17,4) forward), single-factor calibration (`calibration_changes_thermo_ranking`: thermo baseline against thermo calibrated ranking, false because one measurement rescales switch costs but leaves the thermo ranking unchanged), and operation calibration (`operation_calibration_changes_thermo_ranking`: thermo calibrated against thermo operation-calibrated ranking, true because RM(1,4) encode moves behind NTT(17,4) inverse); all values exact `Fraction` strings, no float, no writes | `python3 -m pytest src/glm_universal/tests/test_compute_thermo_report.py`; `PYTHONPATH=src python3 -m glm_universal.reasoning.compute_thermo_report`; cold module |
| `rule_induction_demos.py` | read one exact binary rule from several worked demonstrations (`a, b -> answer`): tries eight declared operations (add, subtract, reverse subtract, multiply, divide, reverse divide, average, harmonic mean), keeps the ones that fit every demonstration, applies the unique fit to a new pair, solves one missing input operand for a stated answer (`solve_for`; `?, 5 -> 15` or `3, ? -> 15`, returned in `missing` and `relation`), checks a proposed worked answer (`3, 5 -> 15`, with `holds`, `stated` and the exact rule answer; public `check_answer` for one proposal) or several proposed answers separated by `;` in one call (each in `checks`, with `checked`, `held`, `failed` and top-level `holds` true only when all hold); for a false answer, names in `other_rules` every other declared operation that gives the stated answer on those inputs, with its exact relation, or says none does, and when one does, asks in `separating` for a missing demonstration input that separates the unique rule from that operation, giving the exact answer each rule gives on it, and refuses `data` (no demonstration, bad value, or no unique rational operand), `law` (no operation fits; one conflicting demonstration whose removal leaves a unique rule is named in `outlier` and fills the pending holed demonstrations under that remaining rule, while several possible conflicts are listed in `outlier_candidates` with none named and nothing filled) or `ambiguity` (more than one fits, every tied rule named, plus `ask_for`: a separating demonstration input and the exact answer each tied rule gives on it); a worked answer given as a hole or a demonstration with one missing input operand is filled from the unique rule (`filled`, with `missing` and `solved` for a filled input), while a hole that cannot be filled stays a `data` refusal; `ask_until_unique` closes the ask loop by feeding the asked separating demonstration back in from a caller oracle until the rule is unique or the budget runs out (`asked`, `rounds`, `budget`, `stopped`, `budget_exhausted`, `fed`), and `tool rule demos ... ! answers` does the same with supplied answers; `decision_tree` builds the minimal decision tree of separating demonstrations for any tie (shortest worst-case depth, then fewest questions), carried on an ambiguous read as `tree` with `tree_depth` and `tree_questions`; when no single operation fits, 64 compound rules of two declared operations (`COMPOUNDS`, for example `multiply then add` = `(a * b) + b`) are tried, applied, described, checked, tied and solved for the first operand (the second operand is a `data` refusal); when neither fits, the rational-parameter affine family `p * a + q * b` (`AFFINE_FAMILY`, `fit_affine`) is read from two demonstrations with non-proportional inputs as `affine(p, q)`, applied, described, checked, filled, solved for either operand and given separating demonstrations like a declared operation, while an inconsistent or underdetermined system stays a `law` refusal; when two complete demonstrations give the same input with different stated answers, the read is a `contradiction` refusal naming the input, its exact answers and lines in `contradiction` and `contradictions` (repeated identical demonstrations are not contradictions); a named rule hypothesis (a declared operation, a compound rule or an affine rule `affine(p, q)`) is tested by `test_hypothesis`, which reports `holds`, `checked`, `held`, `failed` and the first demonstration it fails in `failure` (its line, stated answer, exact rule answer or undefined relation, and relation), and `tool rule demos hypothesis <rule> : <demonstrations>` reports the same; a unary operation family (`UNARY_OPERATIONS`: double, halve, square, cube, negate, reciprocal, add one, subtract one) reads one-input demonstrations (`2 -> 4 ; 3 -> 9 ? 5`), applies and checks them exactly, refuses a zero divisor, contradiction, `law` no-fit or `ambiguity` tie with a separating input, closes the ask loop and takes unary hypotheses; when no declared rule fits, the `law` refusal ranks the declared operations of the family by agreement count in `near_misses` (each record gives `rule`, `says`, `agrees`, `total` and `disagrees`) and names the single closest operation in `near_miss` when the top rank is not tied, with `rank_near_misses` exposing the ranking directly; all values exact `Fraction`, no float | `python3 -m pytest src/glm_universal/tests/test_rule_induction_demos.py`; `tool rule demos a, b -> answer ; ... ? a, b`, with seven rule-reader English openings (261 openings over 87 tools) and the router question path `rule_demo_request`; study `RULE_INDUCTION_DEMOS_STUDY` |
| `landauer_thermal.py` | erasure, Landauer heat and computational temperature of reversible against irreversible bit operations on the substrate: the erasure of every operation measured by enumerating its whole domain, the exact `k_B T ln 2` bracket, CMOS switching heat and temperature rise, the same work done two ways, workspace reclamation, the Golay syndrome tax with its order-3 checkpoint correction, Gray against binary counting, the exact break-even switching energy, the exchange rate R = E_switch/(k_B T ln 2), the access model of reads, writes and deletes, the noise-native reports (initialisation, dirty ancilla, maintenance, sampling and its verdict), the 13 optimal procedures and the 14 marks L1–L6, A1–A4, N1–N4; all values exact `Fraction`, no float | `python3 -m pytest src/glm_universal/tests/test_landauer_thermal.py`; `tool landauer [optimal|access|noise]` |
| `lorentzian_tie_hints.py` | settling a Leech-level address tie with several address hints: summed Lorentzian scores over the hints return `settled`, `tied`, `conflicting` above a dispersion budget, `unique` or `uncut`, and refuse without picking a candidate | (library) |

---

## 1. `product.py` — the `2A` product algebra

Axes are indexed by the 98,280 **type-2 classes** of `Λ / 2Λ` that
`substrate.leech2` enumerates exhaustively. Two axes sit in one of four mutual
positions, decided by the `Co_0` pair invariant `|⟨λ, μ⟩| / 8`:

| invariant | position | product | count against a fixed axis |
| --- | --- | --- | --- |
| 4 | `1A` (same axis) | `a · a = a` | 2 |
| 2 | `2A` | `(1/8)(a + b − a_ab)` | 9,200 |
| 1 | **not modelled** | raises `PositionError` | 94,208 |
| 0 | `2B` | `0` | 93,150 |

The counts are the full census of the 196,560 minimal vectors, recomputed by
`leech2.pair_census`, not quoted.

**Why invariant 2 is the `2A` position.** It is the only position in which the
third axis exists inside the substrate: `a_ab` is the axis of the class
`u XOR v`, and `u XOR v` is of type 2 exactly when the invariant is 2 — because
`norm(λ ± μ) = 64 ± 2⟨λ, μ⟩` hits the minimum 32 precisely at `|⟨λ, μ⟩| = 16`.
This is an *operational* definition grounded in the substrate. The module
verifies that the Sakuma `2A` relations close there; it does not claim a proved
correspondence with the Monster's `2A` conjugacy class.

**What `two_a_subalgebra(u, v)` checks, per pair, from scratch:**

- closure in exactly three dimensions — `span{a_u, a_v, a_{u^v}}`;
- commutativity;
- **non-associativity**, with an explicit witness: `(a·a)·b ≠ a·(a·b)`;
- the Gram matrix is `1` on the diagonal and `1/8` off it.

**The Miyamoto maps are derived, not tabulated.** `fusion_spectrum` solves
`(ad_a − λI)x = 0` exactly over `Q^3` at the four Ising eigenvalues and finds
dimensions `1, 1, 1, 0` for `1, 0, 1/4, 1/32`. Since `τ_a` is by definition
`−1` on the `1/32`-eigenspace and that eigenspace is **empty**, `τ_a` comes out
as the **identity** on the `2A` subalgebra — which is the correct classical
answer (`⟨τ_0, τ_1⟩` is a Klein four-group, and conjugation in an abelian group
is trivial), and it is computed rather than assumed. The nontrivial
automorphism that fixes `a_u` and swaps `a_v ↔ a_{u^v}` is `σ_a`, `−1` on the
`1/4`-eigenspace; the module checks it is an algebra automorphism and an
isometry of the form.

Anyone expecting `τ_a` to permute the axes should read that paragraph twice:
the swap is real, but it belongs to `σ`, not `τ`.

## 2. `metric.py` — the Griess metric

*On the name (Phase 63, item E2):* "Griess metric" is historical. This is the
Leech lattice's rational inner product extended to `Q^24`. It is not the
invariant form of the 196,884-dimensional Griess algebra, which the runtime
does not hold.

`⟨u, v⟩ = (1/8) Σ u_i v_i`, extending `leech2.rational_inner` from the lattice
to all of `Q^24`; `d(u,v)² = ⟨u−v, u−v⟩`.

Positive definiteness is established **twice**, both exactly: the diagonal of
the form on the standard basis, and Sylvester's criterion on all 24 leading
principal minors of the Leech Gram matrix in integer arithmetic (its
determinant comes out `1` — `Λ` is unimodular).

Because `d` itself is usually irrational, **squared** distances are the primary
object and every ordering, merge height and comparison uses them. Two places
need care, and both are handled algebraically rather than numerically:

- **the triangle inequality** is genuinely a statement about `d`, not `d²`. With
  `s = d(u,v)² − d(u,w)² − d(w,v)²`, the claim is `s ≤ 2√(ab)`, decided by
  `s ≤ 0 or s² ≤ 4ab` — exact rationals throughout;
- **angles**: `signed_cosine_squared` returns `sign(⟨u,v⟩)·cos²`, a strictly
  increasing function of the cosine and always rational, so `compare_cosines`
  orders by angle exactly with no `arccos`.

`single_linkage` and `complete_linkage` are exact agglomerative clustering with
`Fraction` merge heights and deterministic tie-breaking by cluster id.

## 3. `analogy.py` — proportional analogy

`D* = C + (B − A)` exactly, then projection.

**Subspaces matter.** A raw 24-coordinate difference lets bookkeeping outvote
content, so `SUBSPACES` names the coordinate sets that make a question
well-posed — `physics.dimension` (the ten EXT10 exponents plus the SI7
projection), `chemistry.position` (`z`, period, group), and others. Projection
zeroes the other coordinates rather than slicing, so the result stays a point
of `Q^24`.

**Answers are tie classes, not single names.** Several register concepts share
a dimension vector exactly, so `AnalogyResult` reports `tied` and `unique`
alongside `answer`. Reporting just `answer` would overclaim.

**`nearest_lattice_point` is exact and provably optimal**, not a heuristic. `Λ`
is the disjoint union over a parity `m ∈ {0,1}` and a Golay codeword `c` of the
congruence cosets that `leech2.in_leech` tests. Inside one coset each
coordinate ranges over a step-4 progression, so the unconstrained nearest point
is coordinatewise rounding; the `sum ≡ 4m (mod 8)` condition is either met, or
flipped at minimum cost by moving one coordinate by `±4`. Enumerating the
`2 × 4096` cosets therefore searches all of `Λ`. The decoded point is checked
with `in_leech` before it is returned.

**A known boundary of the model:** `D* = C + (B − A)` expresses *translations
of the exponent vector and nothing else*. `time : frequency :: length : ?` is an
inversion, not a translation, so the model answers `L T^-2` (acceleration) and
not the reciprocal `L^-1` a reader expects. The audit records this case rather
than hiding it.

## 4. `verifier.py` — the multi-plane equation audit

Three layers, deliberately separate:

1. **the operator algebra** (`Sense`) — ten exact rational EXT10 exponents, a
   decimal scale, tensor rank, and `P` / `T` / `C` gradings. `dot` contracts two
   ranks away; `moment` is the cross product with one radian consumed (torque is
   an energy *per radian*, `E × H` is not); every differential operator is built
   from one `NABLA` with `L^-1`, rank 1, `P`-odd, so rank and parity bookkeeping
   is forced rather than tabulated;
2. **the parser** — recursive descent over `* / ^ ( ) ,` with exact rational
   exponents; numeric literals must be exact powers of ten, because the register
   tracks the decimal scale exactly and refuses to absorb other constants;
3. **the substrate audit** — both sides become 24-coordinate carriers,
   `digit_stack.verify_equation` compares them plane by plane, and every
   differing bit is attributed to each of the 31 named MOG facets containing it
   (3 trio bricks, 6 sextet columns, 4 frame rows, 18 cube faces).

Layer 3 is the point. A boolean says an equation is wrong; a facet attribution
says *where*.

| table | semantics | checked | held |
| --- | --- | --- | --- |
| scalar relations | scalar (exponents + scale) | 222 | 222 |
| scalar relations | full (+ rank, P, T, C) | 222 | 186 |
| tensor relations | full | 71 | 71 |

The middle row is the interesting one: 36 statements that a table of units gets
right are wrong once tensor character is included — `acceleration = speed / time`
fails because the left side is a rank-1 vector and the right side a scalar. The
discrepancy lands in coordinates `rank` (18) and `p` (19), which live in
`brick2/col5/row3/cube2.*` and `brick1/col3/row0/cube1.*` respectively, and
those are exactly the facets the verdict blames.

## Data provenance

`_data/physics_relations.json` holds the relation **statements** only, frozen
from the upstream register by `workflow/09_extract_physics_relations.py`, the
same way Step 2 froze the 660 concepts. Every verdict is recomputed here by this
module's own parser against `glm_universal`'s own frozen register. The upstream
tree is never imported at runtime.

That separation is what makes the tally a cross-validation: this kernel reports
222 / 71 / 186, and the upstream `glm2_library.library_audit()` — a separate
implementation over a separate copy of the register — reports the same three
numbers.

## Running it

```bash
PYTHONPATH=src python3 -m pytest src/glm_universal/tests/test_reasoning.py -q   # 94 tests
PYTHONPATH=src python3 -m pytest src/glm_universal/tests/ -q                    # the whole suite
```

The reasoning kernel is also covered by `test_coherence.py` (58),
`test_fusion.py` (23), `test_information_loss.py` (60),
`test_escalation.py` (34), `test_denotation.py` (26),
`test_multires_tasks.py` (40), `test_directive.py` (31),
`test_reasoning_showcase.py` (14), `test_analogy_models.py` (53),
`test_element_coverage.py` (40), `test_units.py` (24),
`test_term_arithmetic.py` (40), `test_fwht_decode.py` (20),
`test_llvq_table.py` (21) and `test_deep_holes.py` (25).  The suite-wide counts are recomputed in
[`../../FIGURES.md`](../../../FIGURES.md) rather than quoted here.

The first test that touches the `2A` algebra builds the exhaustive
98,280-class type-2 table (about six seconds); it is cached for the process and
the fixture is module-scoped, so the cost is paid once.

## Depends on

`glm_universal.substrate`, `glm_universal.data_objects`. Nothing else.

---

## v0.6.0 update: five new directive-mentioned modules

Five new modules were added to implement mechanisms the directive
(`ubp_universal_1.txt`) mentions but that had no code at all:

| Module | What it implements | Status |
|---|---|---|
| `moonshine.py` | The Moonshine layer: graded dimensions V_0..V_10, the j-function q-series, and the Leech-to-Moonshine bridge. V_0 = 1 (vacuum), V_1 = 0 (FLM theorem), V_2 = 196884 (Griess algebra). | ✓ graded dimensions + j-function + bridge. VOA state-field map is future work. |
| `niemeier.py` | The 23 Niemeier lattices (ADE root systems, Conway-Sloane). The Leech is the unique one with no roots (rank 0); the other 22 have rank-24 root systems. | ✓ catalogue + deep-hole types. Voronoi cell computation is future work. |
| `llvq.py` | Leech Lattice Vector Quantization: codebook-free angular search over Leech shells. The first 6 shells are catalogued. | ✓ shell classification. The `O(1)` lookup table, once future work, is `llvq_table.py`. |
| `fwht.py` | The Fast Walsh-Hadamard Transform: O(N log N) instead of O(N^2). Verified: fwht(fwht(v)) = N*v exactly. | ✓ transform + incoherence_apply. Wiring into substrate group actions is future work. |
| `valorani.py` | Valorani's log-space SVD for Buckingham-Pi: rational nullspace (exact, float-free). | ✓ rational nullspace + `buckingham_pi_groups`, wired in v1.0.0 as the `pi_groups` query kind. The SVD step is documented as conceptual motivation; the rational approach is exact. |

## The pipeline is now complete

The directive's "unbroken mathematical pipeline" is:

    Golay → Leech Lattice → Griess Algebra → Moonshine Functions

All four stages are now implemented:

1. **Golay** (`substrate/mog.py`): 4,096 codewords, 759 octads, MOG trio/sextet.
2. **Leech** (`substrate/leech2.py`): 196,560 minimal vectors, 98,280 type-2 classes.
3. **Griess** (`reasoning/product.py`): Norton-Sakuma 2A algebra, trilinear form, Griess metric. What this layer holds is a partial Norton–Sakuma 2A axial algebra: the product on axes, not the Griess algebra.
4. **Moonshine** (`reasoning/moonshine.py`): graded dimensions V_0..V_10, j-function q-series, Leech-to-Moonshine bridge.

The VOA state-field map Y(u, z) = sum u_n z^-n-1 is the
infinite-dimensional half of the Moonshine bridge and is explicitly
future work.

## v0.7.0 update: `information_loss.py` — loss at the layer boundaries

`dimension_layers.py` asserts that the GLM is a stack of perspectives, each
true within its range and each handing off to the next.  `information_loss.py`
measures *where* a range ends.  Everything is derived from one relation: two
carriers are **indistinguishable at a layer** when that layer's own `measure`
reports distance 0 between their views — the layer's own verdict that they are
the same thing.

| Function | What it answers |
|---|---|
| `classes`, `resolution`, `loss_count` | how much a layer tells apart, and how much it loses |
| `boundary(lower, higher, carriers)` | the pairs the lower layer conflates and the higher splits: the information lost, listed rather than asserted |
| `refinement_violations` | the pairs the *lower* layer splits and the *higher* conflates — holes in the escalation ladder |
| `congruence_witness`, `is_congruent` | four carriers showing that an operation escapes a layer's resolution; `None` means the law descends |
| `capacity` | the pigeonhole bound.  Only the substrate is finite (2²⁴); every layer above holds exponents or exact rationals |
| `view`, `clear_view_cache` | memoised `perceive`, because the rational layer runs a Leech nearest-point decode |
| `information_loss_report` | all of the above, recomputed on demand, never quoted |

Exact throughout: no float is constructed anywhere in the module.

Reachable from the runtime as `report information loss`.

### The v0.7.0 audit finding, and how it was repaired

v0.7.0 measured the stack as originally written and found that the substrate →
integer step was **not** a refinement (`refinement_chain_intact = False`): the
substrate's 24-bit parity view separated carriers that the integer layer's
seven SI7 exponents conflated, so escalating one step *lost* distinctions
instead of gaining them.  That is a real defect in an escalation ladder, and it
was fixed rather than documented away.

The repair is to make each view **cumulative**: `LAYER_INTEGER` now carries the
seven SI7 exponents *and* everything the substrate could already tell apart, so
it refines the layer below it by construction.  The discarded non-cumulative
reading is kept beside it as `LAYER_INTEGER_RAW` — outside `LAYERS`, so nothing
escalates through it — and `information_loss.non_cumulative_report()` measures
exactly what it costs, naming the two carrier pairs it violates.  Keeping the
rejected reading measurable is the point: the claim "cumulative layers repair
the chain" is checked against the alternative, not asserted.

The measured result on the fixed seven-carrier set is now:

| layer | dimension | resolves | loses | addition descends |
| --- | --- | --- | --- | --- |
| substrate | 24 | 3 / 7 | 4 | no |
| integer | 7 (cumulative) | 5 / 7 | 2 | no |
| rational | 10 | 7 / 7 | 0 | yes |
| griess | 196,884 | 7 / 7 | 0 | yes |
| universal | — | 7 / 7 | 0 | yes |

and `refinement_chain_intact` is **`True`**.  The non-cumulative reading, for
comparison, resolves only 4 of 7 and violates refinement on two pairs.

The counterpart formal development, with the same definitions proved as
theorems, is `RequestProject/GLM/Layers.lean`, `RequestProject/GLM/Stack.lean`
and `RequestProject/GLM/Cumulative.lean` at the repository root; the write-up
is `INFORMATION_LOSS_STUDY.md`.

## v1.7.0 update: `escalation.py` — the same audit at register scale

The table above is measured on seven carriers, and every one of the seven was
chosen *because* it exhibited a boundary.  `escalation.py` asks the same
questions of **one carrier per named object of every register the package
ships** — physics 726, chemistry 118, molecules 51, mathematics 22, harmonics
28, lexicon 149, **1,094** in all, nothing sampled.

The naive audit is quadratic in the carriers and the congruence search is
quartic, which at this size is unaffordable and also unnecessary.  Each
layer's measure is a sum of non-negative exact terms that vanishes exactly
when a small reading of the two carriers agrees, so grouping carriers by that
**class key** — parity bits, SI7 exponents beside them, or the exact carrier —
answers both questions in one pass.  `key_agreement()` checks the shortcut
rather than assuming it, re-deriving each verdict from the layer's own
`perceive` and `measure` on 918 pairs.

| layer | resolves (of 1,040) | boundary gain | refinement |
|---|---|---|---|
| substrate | 415 | — | — |
| integer | 544 | 5,883 | yes |
| rational | 757 | 5,475 | yes |
| griess | 757 | 0 | yes |
| universal | 757 | 0 | yes |
| *integer_raw* | *359* | — | *11,176 violations* |

`chain_intact` is **`True`** with zero violations.  What the seven carriers
could not show is the **ceiling**: 757 distinct carriers among 1,040 entries,
so 283 entries sit in 104 collision classes — every class inside a single
register, the largest being 78 dimensionless physics quantities — that no
layer can separate, because no layer sees anything but the carrier.

The formal counterpart is `RequestProject/GLM/Escalation.lean`
(`entryResolution_le_distinct`, `entryResolution_mono`,
`substrate_addition_not_congruent`); the write-up is
`studies/ESCALATION_STUDY.md`.

## v1.2.0 update: `exact_real.py` and `real_expr.py` — values that are processes

`information_loss.py` says what a *layer* loses. These two modules say what a
*value* is when it cannot be held at all.

A carrier is 24 exact rationals, and no rational is `sqrt(2)`. The wall is a
theorem, not an engineering limit: the views of any layer whose readings form a
countable set conflate two distinct reals
(`RequestProject/GLM/Irrational.lean`, `no_countable_layer_lossless`). So a
real is not stored — it is held as the **process** that converges to it.

### `exact_real.py`

| Piece | What it provides |
|---|---|
| `ExactReal`, `x.at(k)` | a real as a rule: an exact `Fraction` within `2⁻ᵏ` of the value, for any `k`. No float anywhere; no ceiling on `k` but time |
| `sqrt`, `nth_root`, `pi`, `e`, `phi` | roots of any degree by integer `n`-th root; `pi` by Machin's formula, `e` by the exponential series, `phi` as `(1+sqrt(5))/2`. Each is checked against a relation it must satisfy |
| `surrogate`, `surrogate_sequence` | the dyadic tower's stand-in `⌊x·2ⁿ⌋/2ⁿ` at level `n`, and the level at which a higher reading exposes it. For `sqrt(2)`: `1, 1, 5/4, 11/8, 11/8, 45/32, 45/32, 181/128`, exposed at levels `2, 2, 3, 5` |
| `decide_equal`, comparison | inequality is decided and the precision it took is reported; equality is *refused* — two processes never separated are equal, but "never" quantifies over all precisions at once |
| `delta_sigma_*` | the one-bit modulator with an exact error accumulator: after `N` ticks the time average is a rational `k/N` within `1/N` of the target — the machine-checked `dsAverage_error_le` |
| `golay_delta_sigma`, `trajectory_stats` | the same loop in 24 coordinates, quantising to Golay codewords. The all-½ target is held with deviation **0** using two codewords |
| `hull_certificate` | why some targets cannot be held: every emitted state is a codeword, so every reading is in the convex hull of the code. For the ramp target `i/24` the module computes a linear functional that puts it strictly above all 4,096 codewords — gap `13/5760` — which is a *certificate* of unreachability, not an observation |
| `real_carrier` | the bridge back: the 24-coordinate carrier the tower holds for a vector of processes at a given level |
| `exact_real_report` | all of the above, recomputed on demand |

### `real_expr.py`

Ordinary written arithmetic over those processes: `+ - * /`, integer powers,
brackets, `sqrt`, `cbrt`, `root(degree, x)`, the constants `pi`, `e`, `phi`,
and any rational or decimal literal. A decimal literal is read as the rational
it names, so `0.1+0.2` is **exactly** `3/10`.

Division is the interesting case. `1/x` is computable only from a bound
`|x| ≥ 2⁻ᵐ`, and no algorithm produces that bound for an arbitrary process,
because doing so would decide whether the process is zero. So `divide` searches
for the witness to `WITNESS_DEPTH = 96` and refuses beyond it, naming the
depth: `1/(sqrt(3)-sqrt(2))` goes through and equals `sqrt(3)+sqrt(2)`;
`1/(sqrt(2)-sqrt(2))` is refused. The three Lean theorems that make this exact
are in `RequestProject/GLM/Computable.lean`.

### `transcendental.py`

The grammar reaches past the algebraic operations: `exp`, `log` (natural, or
`log(base, x)`), `sin`, `cos`, `tan`, and a non-integer exponent. `exp` halves
its argument until the series converges geometrically and squares back up,
paying for each squaring; `log` writes `a = f·2ˢ` with `f` in `[1, 2)` and
sums the `atanh` series; `sin` and `cos` use the alternating Taylor series,
where the error is below the first omitted term. Every bound is exact
rational arithmetic, and the Lipschitz constants they are budgeted against
are machine-checked in `RequestProject/GLM/Transcendental.lean`.

```
exp(1) = 2.71828182845904523536      log(2)    = 0.69314718055994530941
sin(1) = 0.84147098480789650665      2^pi      = 8.82497782707628762385
tan(1) = 1.55740772465490223050      2^(1/3)   = root(3, 2)
```

**Where the grammar stops.** Two places, of different kinds. `log(x)` needs a
positivity witness `x ≥ 2⁻ᵐ`, for exactly the reason `1/x` needs a nonzero
one — producing one for an arbitrary process would decide whether the process
is zero — so `log(2)` goes through while `log(sqrt(2)-sqrt(2))` is refused
with its depth named, and `x^y` inherits the refusal (`2^pi` computes,
`0^pi` does not). That stop is a theorem, `GLM.Info.pos_iff_witness`. The
other is a work item: the inverse and hyperbolic family — `asin`, `acos`,
`atan`, `sinh`, `cosh`, `tanh`, `erf`, `gamma`, `zeta` — is refused by the
explicit list `UNBUILT_FUNCTIONS`, so the message names the missing function
instead of failing to parse. Each needs its own convergent process with a
stated error bound; the six that are built are the pattern to follow.

Reachable from the runtime as `approximate <expr> to <n> places`, as
`is <a> less than <b>` and the other comparison surfaces, and as
`report infinite values`. The write-up is `INFINITE_VALUES_STUDY.md` at the
repository root; the capability probes that locate every boundary named here
are in `glm_universal/capabilities/`.

---

## `element_coverage.py` — a sparse register, widened honestly

The element register is not full, and the module says so before it does
anything else: **1,257 of 1,652 cells carry a value**, over 118 elements and
14 measured fields.  Three fields are complete (`atomic_weight_u`,
`group_block_code`, `standard_state_code`); the sparsest,
`homonuclear_bde_kJ_per_mol`, has 21.

There are three ways to widen coverage without inventing a measurement, and
the module keeps them apart and labels each one:

| Widening | What it does | Measured here |
|---|---|---|
| **derive** | attributes that are exact functions of fields already present — `liquid_range_K` is `boiling_point_K - melting_point_K` and nothing more | 4 attributes, **344 new cells**, no new information claimed |
| **estimate** | one linear fit, `covalent_radius_pm` against `atomic_radius_pm`, fitted on the 24 elements that have both — slope `40097/37562`, intercept `-910587/10732` pm, **mean absolute residual `5825791/450744` ≈ 12.9 pm**, worst element Mg at ≈ 41.2 pm | coverage goes from `12/59` to `99/118`; the remaining **19** superheavies have no atomic radius either, so they stay absent |
| **cross-check** | the element register's homonuclear bond enthalpy against the diatomic register's `D0`, compared and *not merged*: 14 elements comparable, **10 agree within 20 kJ/mol, 4 do not** (P, C, S, Si; largest difference P at `569/2`) | the disagreement is the finding — these are not the same quantity |

Nothing is written back into the element register, so a caller that wants
measurements still gets only measurements: an estimate is returned labelled
as an estimate, with its residual attached.  Reachable as
`report chemistry coverage`; the figures above are recomputed under
*Chemistry* in [`../../FIGURES.md`](../../../FIGURES.md).

## `reverse_tct.py` and `reverse_tct_script.py` — the language column generated from the mathematics

Reverse Three Column Thinking (Phase 67, [`../../../studies/REVERSE_TCT_STUDY.md`](../../../studies/REVERSE_TCT_STUDY.md)).
`reverse_tct.py` realises an exact term, statement or conjunction as an English
sentence from a prefix grammar that is proved injective in
`RequestProject/GLM/ReverseTCT.lean`, reads the sentence back, and runs the
semantic operations on the mathematics rather than on the words: `say`,
`equivalent`, `paraphrase`, `negate`, `solve`, `entails` (Fourier–Motzkin with
a Farkas certificate) and `bounds`. `reverse_tct_script.py` writes the
column-3 script for each case, mutates it to check the verifier catches the
change, and holds the infix-grammar control. Reachable as `GLM.py --reverse`,
the `reverse` router surface and `tools reverse-tct`.

Round two (Phase 68, the study's §7–§8) widened the grammar with the integer
layer, the bitwise operators and Golay masks as a second sort, made a
statement a conjunction of `either …, or …` clauses so that `negate` is closed
under De Morgan (with a meaning-preserving simplification), and split
disjunctions and `abs`, `min`, `max` into cases for `entails`, `bounds` and
`equivalent`; the added proofs are in `RequestProject/GLM/ReverseTCTTwo.lean`.
The relay into the planner is `runtime/reverse_relay.py`; `tools reverse-tct
--two` re-takes the round.

Round three (Phase 69, the study's §10–§11) is `reverse_tct_int.py`: an
integer sort, asked for by `entails over the integers:` and `bounds over the
integers of x:`. A floor quotient or remainder of an integer-valued linear
term by a constant (|b| ≤ 64) is split into one case per residue with a fresh
integer quotient; each case is decided by elimination with every row
tightened over ℤ (strict to non-strict, division by the gcd with the constant
rounded up), and the certificate of a refutation is the derivation itself.
A case the elimination leaves open goes, since Phase 79, to the complete
decision of `integer_decision.py` (below); the named refusal
`INTEGER_UNDECIDED` is kept only for a case past that decision's declared
limit of search steps. The module renders its own column-3 script;
the proofs are in `RequestProject/GLM/ReverseTCTThree.lean`, and `tools
reverse-tct --three` re-takes the round.

The third sort (Phase 94, [`../../../studies/THIRD_SORT_STUDY.md`](../../../studies/THIRD_SORT_STUDY.md))
is `reverse_tct_seq.py`: strings (every character spelled by name), tuples of
any sort and ranges, each literal spelled with its count first, with slices,
items, concatenation, repetition, `len`, `sum`, `ord`, `chr`, `min` and `max`.
`say` falls to it only when the earlier grammar refuses, so no earlier answer
moves; it carries its own evaluator and column-3 script, and the proofs are in
`RequestProject/GLM/ThirdSort.lean`. Its companion `python_containers.py`
widens the Python dialect: string methods over code points, lists and dicts as
immutable snapshots, every in-place change refused `MUTABLE_CONTAINER`.
`tools third-sort` re-takes the round.

Formulas in letters (Phase 98, [`../../../studies/SYMBOLIC_PARAMETERS_STUDY.md`](../../../studies/SYMBOLIC_PARAMETERS_STUDY.md))
are `symbolic.py`: exact polynomials and rational functions over named
parameters, kept in lowest terms by a multivariate gcd (with a sound
trivial-gcd certificate), radicals and `sin`, `cos`, `tan`, `exp`, `ln` as
named atoms, a parser and a printer that read each other back. `solve_system`
eliminates unknowns by declared substitution, or by Cramer's rule with
Bareiss determinants for a square linear system of four or more, and returns
the formula with the nonzero conditions it was derived under or a named
refusal. Its column-3 script checks every law at six rational points; the
proofs are in `RequestProject/GLM/SymbolicParameters.lean`, and `tools
symbolic` re-takes the round.

The imperative grammar (Phase 95, [`../../../studies/IMPERATIVE_GRAMMAR_STUDY.md`](../../../studies/IMPERATIVE_GRAMMAR_STUDY.md))
is `reverse_tct_imp.py`: programs with state — assignment and simultaneous
assignment, `for` over ranges, strings and tuples, `while`, branches,
functions with `return` and structural `match` — said as *the program of n
steps: …*, read back uniquely, and run by an exact interpreter whose steps,
call depth and value size are bounded (`STEP_LIMIT`, `DEPTH_LIMIT`,
`SIZE_LIMIT`, each a named refusal). Column 1 carries the trace of
assignments; column 3 is a fresh interpreter that replays it. `say` falls to it
only when the three earlier sorts refuse; the proofs are in
`RequestProject/GLM/ImperativeGrammar.lean`, and `tools imperative` re-takes
the round.

## `integer_decision.py` — the integer decision, completed

The Omega test behind round three's `INTEGER_UNDECIDED` (Phase 79,
[`../../../studies/INTEGER_DECISION_STUDY.md`](../../../studies/INTEGER_DECISION_STUDY.md)).
`decide_rows` decides a system of tightened integer rows: an integer point, or
a refutation tree of three kinds of step — a combination of two rows, the
substitution of a fresh variable (a bijection of the integer points), and the
split of a row `s ≤ 0` into `s = 0, …, s = −K` and `s ≤ −K − 1` — ending in a
contradiction row. Equalities are solved exactly (floor-remainder
substitution until a unit coefficient appears); otherwise exact elimination,
the real shadow, the dark shadow and the splinters. `check_node` verifies a
tree by arithmetic alone, and `reverse_tct_int`'s column-3 script carries its
own copy; `mutate_node` is the tamper test. `decision_report` measures the
marks. Specification: `RequestProject/GLM/IntegerDecision.lean`. Reachable as
`tools integer-decision`.

## `native_parity.py` — where a standard method ties a native one, keep the native one and refine it

Native parity (Phase 70, [`../../../studies/NATIVE_PARITY_STUDY.md`](../../../studies/NATIVE_PARITY_STUDY.md)).
The ledger of every measured native/standard pair in the repository, classed
native ahead, parity, standard narrowly ahead or standard far ahead; the
exactness of the read-back (a Leech address at scale 9 rounds back to its
feature vector, `RequestProject/GLM/NativeParity.lean`); and the comparisons
the study declared — the Lean-corpus rankings `native` and `native2` (two
native books, each read in two layers) against `features` and `features2`,
the document rankings `lexical_native`, `lexical_native2` and `text_native`,
and the controller's `readback` scorer against `exponent`. The rankings
themselves live in `retrieval.py`, `corpus/address.py` and `controller.py`;
`retrieval.retrieve` defaults to `native2`. The measurement is cached in
`_data/native_parity.json` under a digest of its sources. Reachable as `tools
native-parity` and the toolbox tool `native parity`.

## `native_words.py` — word overlap computed on Golay words of the tokens

Native words (Phase 71, [`../../../studies/NATIVE_WORDS_STUDY.md`](../../../studies/NATIVE_WORDS_STUDY.md)).
A token's parts (split at `_`, `.`, `'` and digits), each part's letter word
(the 24-bit mask of its letter buckets under the lexical book's folding), the
letter word's Golay class (every nearest codeword of the complete decoder, no
tie broken) and the token's Golay name (its letter word and an index that
separates the vocabulary's tokens sharing it). The rankings `text`,
`text_leech`, `words_native`, `letters`, `classes` and the post-hoc controls
`parts` and `text_parts` are lexicographic keys over these, measured on the
Lean corpus and the documents against marks W1–W6.
`RequestProject/GLM/NativeWords.lean` proves the name overlap equal to the
token overlap and the refinement confined to ties. `retrieval.rank` accepts
the word schemes by name, and `corpus.address.retrieve` ranks by
`words_native`. The measurement is cached in `_data/native_words.json` under a
digest of its sources. Reachable as `tools native-words` and the toolbox tool
`native words`.

## `law_register.py` — the UBP law register, re-read

The law register (Phase 74, [`../../../studies/LAW_REGISTER_STUDY.md`](../../../studies/LAW_REGISTER_STUDY.md)).
The 65 laws an older GLM-lens review of the UBP knowledge base retained
(`source_material/retained_laws_verified_65.csv`, frozen as
`_data/law_register_65.csv`), re-graded: the sixteen exact rows as
structural (each citing its Lean theorem), overclaimed, definitional,
arithmetic or near-miss; the decoder laws made exact (`decoder_outcomes`,
`outcome_probabilities`, `refusal_price` — right, refused or wrong for every
error weight, from the coset weight enumerators); the review's two statistics
decided (`moment_census`, `nrci_means`, `descent_check`); and the forty-nine
numeric rows categorised, every external formula put through the
within-template look-elsewhere test (`look_elsewhere`, usable on any new
claim). `admit(law_id)` is the refusal faculty. Specification:
`RequestProject/GLM/LawRegister.lean`. Reachable as `tools law-register` and
the toolbox tool `law register`.

## `law_absorption.py` — the laws absorbed

Each retained law tested, improved where it can be, and put to use (Phase 75,
[`../../../studies/LAW_ABSORPTION_STUDY.md`](../../../studies/LAW_ABSORPTION_STUDY.md)).
`ABSORPTION()` gives every one of the 65 laws a fate with its reason:
absorbed (11), already GLM (2), retested and refused (3), retired (49).
`FACTS` are the absorbed laws as computations on the running substrate —
codewords, rate, weight counts, minimum distance, covering radius, errors
corrected, decoding outcome and exact probability at an error weight or noise
rate, `confidence` of a decoding at a distance (checked against a sum over all
4096 codewords by `brute_confidence`), kissing number, XOR closure, descent.
`read_question` reads a substrate question; the typed planner reaches it
through the `substrate` frame of `runtime/semantic_plan.py`, and every answer
names the law it was absorbed from. Specification:
`RequestProject/GLM/LawAbsorption.lean`. Reachable as `tools law-absorption`.

## `held_precision.py` — a register value's precision, carried

Held precision (Phase 76,
[`../../../studies/HELD_PRECISION_STUDY.md`](../../../studies/HELD_PRECISION_STUDY.md)).
`composite` writes a goal or narrative chain's answer as one monomial in its
leaves; `leaf_intervals` reads each register lookup at the precision it was
written to; `answer_interval` gives the exact interval from two corners of the
box (`stepwise_interval` is the step-by-step control, which can be strictly
wider); `chain_precision` / `precision_note` produce the note
`runtime/stepwise.py` appends to the chain. A leaf of exponent 0 has cancelled
and the answer is stated as exact. Specification:
`RequestProject/GLM/HeldPrecision.lean`. Reachable as `tools held-precision`.

## `decoder_confidence.py` — how likely a decoding is

Decoder confidence (Phase 77,
[`../../../studies/DECODER_CONFIDENCE_STUDY.md`](../../../studies/DECODER_CONFIDENCE_STUDY.md)).
The absorbed `confidence` law attached to the decoder's own readings, at a
declared bit-flip rate `0 < p < 1/2`. `decode_confidence` gives the complete
decoder's answer with its posterior (the coset weight enumerator; `TIE` at a
deep hole), or, with declared cases, the carried fork's context stage with the
survivor's posterior among the cases under the closed world;
`agree_confidence` gives the second reading's agreed codeword with the
posterior of the product of the reads' likelihoods. Both compute in integers
(`a^d (b-a)^(24-d)` at `p = a/b`) and refuse where the reading refuses, by the
same name; `brute_posterior` is the `Fraction` check. The Python dialect
reaches them as the builtins `decode_confidence(rate, s, *cases)` and
`agree_confidence(rate, *reads)`.

## `decoder_confidence_marks.py` — the decoder-confidence study, measured

The marks C1–C6 of the study, each against its declaration:
`decoder_confidence_report`. Kept apart from the runtime module so that a unit
that answers a query does not depend on the study's documents. Specification:
`RequestProject/GLM/DecoderConfidence.lean`. Reachable as
`tools decoder-confidence`.

## `confidence_floor.py` — answer above a floor, or say how sure

The confidence floor (Phase 80,
[`../../../studies/CONFIDENCE_FLOOR_STUDY.md`](../../../studies/CONFIDENCE_FLOOR_STUDY.md)).
Two readings of `resolve` and `agree` at a declared bit-flip rate, on top of
`decoder_confidence.py`. The graded answer (`graded_resolve`, `graded_agree`)
returns the value with its exact confidence and a band word (*near-certain*,
*confident*, *probable*, *uncertain*) and never refuses on confidence; the
floor (`floor_resolve`, `floor_agree`) answers only at or above a declared
floor `t` in `(0, 1]` and otherwise refuses `BELOW_FLOOR`, naming the
confidence (`FLOOR_OUT_OF_RANGE` for a bad floor). Both refuse where the
reading refuses, by the same name. The Python dialect reaches them as
`resolve_at(rate, s, *cases)`, `agree_at(rate, *reads)`,
`resolve_floor(rate, floor, s, *cases)` and `agree_floor(rate, floor, *reads)`.

## `confidence_floor_marks.py` — the confidence-floor study, measured

The marks F1–F7 of the study, each against its declaration:
`confidence_floor_report`. Holds the exact channel census (`context_census`,
`decoder_census`, `cell`): every probability a sum over every received word,
not a sample. `hunt` classifies a declared grid of rates and thresholds as
working or not. Specification: `RequestProject/GLM/ConfidenceFloor.lean`.
Reachable as `tools confidence-floor`.

## `agree_channel_marks.py` — the second reading's channel, measured

The marks G1–G8 of Phase 81
([`../../../studies/AGREE_CHANNEL_STUDY.md`](../../../studies/AGREE_CHANNEL_STUDY.md)):
`agree_channel_report`. An exact census of every pair of reads of one carrier
(`pair_census`), reduced by code automorphisms it finds and verifies
(`automorphisms`, `transitive_on_weights`) to rate-independent histograms of
summed distances; `enlarged_hunt` places `agree` in Phase 80's hunt.
Specification: `RequestProject/GLM/Agree.lean`. Reachable as
`tools agree-channel`.

## `rate_posterior.py` — the rate from the machine's own reads

The rate posterior (Phase 82,
[`../../../studies/RATE_POSTERIOR_STUDY.md`](../../../studies/RATE_POSTERIOR_STUDY.md)).
`rate_posterior` is the exact posterior over `GRID` (five hunted rates and the
guard `1/5`) given single reads and pairs; `decode_soft`, `decode_soft_floor`
and `agree_soft` answer with the confidence marginalized over it and refuse
`RATE_GRID_EXCEEDED` when the guard is most probable. The Python dialect
reaches them under the same names.

## `rate_posterior_marks.py` — the rate posterior, measured

The marks J1–J9: `rate_posterior_report`. The soft reading's operating
characteristics computed exactly over every count vector of coset weights
(`soft_cell`, `oracle_cell`) — no sampling. Specification:
`RequestProject/GLM/RatePosterior.lean`. Reachable as `tools rate-posterior`.

## `law_triage.py` — the 106 unresolved laws, triaged

Phase 83
([`../../../studies/LAW_TRIAGE_STUDY.md`](../../../studies/LAW_TRIAGE_STUDY.md)):
one fate per law (`FATE`) under a service rule, the declared checks
(`CHECKS`, `check`) computed from the substrate, the callables of the
*already served* laws run (`served`), and the frozen rows checked against the
knowledge base (`source_check`); `law_triage_report`. A record, not consulted
at run time. Reachable as `tools law-triage`.

## `stepwise_script.py` — a chain of steps in three columns

The stepwise planner's proof-carrying chain (Phase 72,
[`../../../studies/STEPWISE_PLANNER_STUDY.md`](../../../studies/STEPWISE_PLANNER_STUDY.md)).
A `Step` holds its operation, inputs, value and its column-1 and column-2
lines, each written from a declared template and read back by a declared
reader; the in-process step gate accepts a step only when both columns read
back to the same operation and value. The chain's column-3 script re-derives
every step in a fresh `python3 -I` with its own readers and arithmetic
(re-reading register values, re-parsing givens and the wheels' axioms),
printing `STEP k ALIGNED` per step and `VERIFIED` for the whole. The declared
mutations — a value lie, column 1 alone changed, steps reordered, the answer
changed, a read lie — must each be rejected. `RequestProject/GLM/StepwisePlanner.lean`
proves the local step gate equivalent to recomputation from scratch.

Round two (Phase 73) adds the operations `measured` (a given read with its
unit), `si` (scaled into SI by the declared factor), `unit_out` (the answer
written back in the asked unit), `parity` and `mean`, each with its template,
reader and recomputation in the script, and the mutation `unit-lie` (a
conversion factor changed) which must be rejected like the others.
`RequestProject/GLM/StepwiseFrames.lean` proves the frames, the unit
round trip and the register feed sound.


## `contract_matrix.py` — candidate P's two contract changes, tested four ways

Phase 89
([`../../../studies/CONTRACT_MATRIX_STUDY.md`](../../../studies/CONTRACT_MATRIX_STUDY.md)):
the control (A), the upper-credible rate rule alone (B), the session-marginal
confidence alone (C) and both (D), each measured exactly over 525 fixed-rate
cells in two frames — a call passing its own corpus, and a session of plain
calls (`session_cell`, `frame_one`, `prior_cell`, `calibration_cell`,
`matrix`). The declared decision rule chose D (`PRODUCTION`); B and C are
`SET_ASIDE`, still callable. Reachable as `tools contract-matrix`.

## `exact_forms.py` — the closed forms the question frames answer in

Phase 89
([`../../../studies/QUESTION_SET_B_STUDY.md`](../../../studies/QUESTION_SET_B_STUDY.md)):
`Surd` (`a + b√c`), `LogForm` (a rational plus rational multiples of
logarithms of primes, checked by `log_identity_holds` in integers only) and
`Poly` (rational polynomials, Routh's cubic condition, and exact root
isolation by Sturm sequences). No float anywhere.

## `citation_reference.py`, `citation_scope.py`, `proof_dependency.py` — citations in Lean's scope, and what rests on what

Phase 101
([`../../../studies/CITATION_SCOPE_STUDY.md`](../../../studies/CITATION_SCOPE_STUDY.md)):
`lean_address.citation_graph` reads citations in Lean's scope — comments and
strings stripped, bound names (binders, quantifiers, lambdas, tactic
introductions, match arms, `variable` lines) never citations, short names
resolved through the enclosing namespaces and `open` lines — and
`legacy_citation_graph` keeps the Phase 100 reader, whose context-free
`citation_index` read a bound `a` as `GLM.Heisenberg.a`.
`citation_reference.py` stores the elaborator's own constant graph (written
by `glm_lean/tools/CitationReference.lean`) beside the tree digest and audits
any reader against it; `citation_scope.py` is the measurement (`tools
citation-scope`). `proof_dependency.py` answers *does A rest on B*, *what does
A rest on* and *what rests on A* from the reference, with a witness path and
a column-3 script that re-checks it, refusing an unknown or ambiguous name or
a stale reference (`tools dependency`; framed by
`runtime/dependency_frames.py`).

## `document_tree.py` — the document tree as a third native book, on a frozen corpus

Phase 102
([`../../../studies/DOCUMENT_TREE_STUDY.md`](../../../studies/DOCUMENT_TREE_STUDY.md)):
a digest-guarded snapshot of the written corpus
(`_data/document_tree_frozen.json`) that every figure is read from, so the
document benchmark no longer moves with the documents; three Golay tree words
(`path`, the document; `folder`; `place`, the section's ordinal counted from
both ends); and the census of eight rankings with every unit a query. The
`path` word reads the relevance relation (the leak control); the `place` word
in the third layer changes no hit. `tools document-tree` (`--freeze`,
`--write`).

## `ast_index.py` — where an expression is already computed

Phase 105
([`../../../studies/AST_INDEX_STUDY.md`](../../../studies/AST_INDEX_STUDY.md)):
a digest-guarded snapshot (`_data/ast_index_frozen.json`) of every
statement-level expression that computes something in the live code and in
the archived GLM tree; a structural form that keeps keywords and exact
constants and treats a method's receiver as a variable; a bucket key that no
renaming and no commutation can move; a backtracking matcher that returns the
witnessing renaming; and a separately written brute-force reference that
every column-3 script carries. The operation *where is `EXPR` computed?* is
framed by `runtime/ast_index_frames.py`; `tools ast-index` (`--freeze`,
`--write`, `--ask`).

## `proof_search.py` — propositional proofs and countermodels

Phase 106
([`../../../studies/DERIVATION_STUDY.md`](../../../studies/DERIVATION_STUDY.md)):
formulas and sequents, a G4ip prover (Dyckhoff's contraction-free calculus:
the search terminates and is complete for intuitionistic propositional
logic), truth tables, Kripke countermodels of at most four worlds, an
independent rule-by-rule proof checker, and a classical proof from the
fewest instances of excluded middle when no constructive one exists. The
operation `prove: PREMISES |- GOAL` is framed by
`runtime/derivation_frames.py`; `tools derivation`.

## `routes.py` — choosing a method by what is decided

Sharpening pass after Phase 108 (recorded in
[`../../../STATUS.md`](../../../STATUS.md) and
[`../../../MASTER_PLAN.md`](../../../MASTER_PLAN.md)): a decision point names
its candidate routes, each with the fact that makes it sound here, and
`choose` takes the first whose fact holds, records it, and the caller writes
the reason into column 2. `facts(...)` lets a caller state what it knows that
the callee cannot see (the equations of motion state that a definite pencil's
roots are real); `disabled(...)` and `as_shipped(...)` switch a route off for
a measurement, so a round's marks are read on the code that round shipped.
Two decision points so far: `cubic.letters` (Viète, Cardano, or both regimes
as cases) in `symbolic_nonlinear.py`, and `modes.cubic` (the stepwise cubic,
or the branch layer) in `derivation.py`. `describe()` lists them.

## `derivation.py` — equations of motion, transfer functions, profiles

Phase 106
([`../../../studies/DERIVATION_STUDY.md`](../../../studies/DERIVATION_STUDY.md)):
Euler–Lagrange equations by exact symbolic differentiation, each divided by
a stated nonzero factor; linearisation about the origin and normal modes
through `symbolic_nonlinear`; transfer functions of a model linearised about
its steady state; and flux-form boundary value profiles by two quadratures.
Framed by `runtime/derivation_frames.py`, whose column-3 scripts
(`runtime/derivation_scripts.py`) re-decide every answer in exact arithmetic
without importing the package; `tools derivation`.

## `symbolic_factor.py` — factoring past degree six, and roots with no radical form

Phase 112
([`../../../studies/QUINTIC_RADICAL_STUDY.md`](../../../studies/QUINTIC_RADICAL_STUDY.md)):
Zassenhaus's algorithm over the integers (modular factoring by distinct- and
equal-degree splitting, Hensel lifting past twice the Mignotte bound,
recombination by exact division), which `symbolic_algebraic.factor_rational`
calls past degree 6; and the radical-free certificate (irreducible, prime
degree at least 5, exactly two non-real roots), which
`symbolic_nonlinear.py` states for a root and, for a polynomial in letters,
at a specialised point. Proved in `RequestProject/GLM/QuinticRadicals.lean`;
`tools quintic-radical`. Phase 113
([`../../../studies/FROBENIUS_RADICAL_STUDY.md`](../../../studies/FROBENIUS_RADICAL_STUDY.md))
added the Frobenius certificate: the factor degrees modulo a prime not
dividing the discriminant, read as the cycle type of a Frobenius element
(Dedekind, not proved in Lean), and when that shape is not affine, no root is
expressible in radicals by Galois's theorem on groups of prime degree.
Proved in `RequestProject/GLM/FrobeniusRadicals.lean`;
`tools frobenius-radical`.
Phase 116
([`../../../studies/PRIMITIVE_DEGREE_STUDY.md`](../../../studies/PRIMITIVE_DEGREE_STUDY.md))
added `radical_free_degree`: in a degree that is not a prime power, one
Frobenius element of cycle type `(n - 1, 1)` makes the group primitive, and a
solvable primitive group has prime-power degree, so no root is expressible in
radicals. Proved in `RequestProject/GLM/PrimitiveDegree.lean`;
`tools primitive-degree`. The exact objects its marks read — `PGL(2, 5)` and
`PSL(2, 5)` as permutations, the Cayley sextics, the reach battery — are in
`primitive_degree_groups.py`, kept apart from the report so its tests stay
below the frames.

## `info_inequality.py` — information inequalities

Phase 107
([`../../../studies/DERIVATION_TWO_STUDY.md`](../../../studies/DERIVATION_TWO_STUDY.md)):
a linear inequality in entropies and mutual informations of up to four
variables, written in joint entropies and decided three ways — a
Shannon-type certificate found by an exact rational simplex, a distribution
of linear functions of fair bits (GF(2)) that violates it, or, when neither
exists, a Farkas polymatroid witness and the verdict `NOT_SHANNON`. Framed by
`runtime/derivation_two_frames.py` (`prove information inequality: GIVENS
|- CLAIM`); `tools derivation-two`.

## `coding_theory.py` — codes, rate distortion, the rate posterior

Phase 107: Sardinas–Patterson with the shortest ambiguous string, Kraft
sums and canonical prefix codes; the Hamming rate–distortion function by the
Shannon lower bound and its backward test channel, printed only where the
bound is tight (`NOT_TIGHT` on the gap); the BSC rate posterior read on the
machine's rate grid.

## `maxent.py`, `spectral.py`, `fft_derivation.py`

Phase 107: maximum-entropy densities with their entropies; eigenvalue
problems `y'' + λy = 0` with separated or periodic conditions, the sign cases
of `λ` settled by the determinant of the boundary rows, and transmission
through a delta and/or a step at one point by complex Cramer's rule; the
radix-2 FFT split, butterflies and bit-reversed order. Column-3 scripts in
`runtime/derivation_two_scripts.py`; proved facts in
`RequestProject/GLM/DerivationsTwo.lean`.

## `non_shannon.py`, `hamming_rd.py`, `robin.py` — past the second derivation study

Phase 118
([`../../../studies/DERIVATION_THREE_STUDY.md`](../../../studies/DERIVATION_THREE_STUDY.md)):
`non_shannon.py` takes a claim `info_inequality.py` leaves `NOT_SHANNON` and
tries a certificate that also uses the Zhang–Yeung inequality, each instance
certified by the copy lemma over five variables (`proved_non_shannon`), then a
pool of rational distributions whose entropies — rational combinations of
logarithms of primes — are compared exactly (`NOT_VALID_ENTROPIC`).
`hamming_rd.py` gives the Hamming rate–distortion function on the whole range
`0 ≤ D ≤ D_max`, piece by piece, with a rational test channel and dual point
meeting exactly (Blahut–Arimoto kept only as a cross-check). `robin.py` solves
`y'' + λy = 0` with one Robin end and a Dirichlet or Neumann end: the
characteristic equation, the interval of each root, the negative eigenvalue
when there is one, and rational enclosures from fixed-point series with
bounded remainders. Framed by `runtime/derivation_three_frames.py` (handed
over from the Phase 107 operations); column-3 scripts in
`runtime/derivation_three_scripts.py`; `tools derivation-three`; proved facts
in `RequestProject/GLM/NonShannon.lean`.

## `copy_chain.py`, `general_rd.py`, `robin_two.py` — past the third derivation study

Phase 119
([`../../../studies/DERIVATION_FOUR_STUDY.md`](../../../studies/DERIVATION_FOUR_STUDY.md)):
`copy_chain.py` takes a claim Zhang–Yeung leaves undecided and searches for a
Shannon-type certificate over two chained copies (`proved_by_copies`), and
runs the exact search on five variables; the copy lemma it rests on is proved
for every finite distribution in `RequestProject/GLM/CopyLemma.lean`.
`general_rd.py` gives rigorous rational enclosures of the rate–distortion
function for any finite distortion matrix, an upper bound from a test channel
and a lower bound from a dual point. `robin_two.py` solves `y'' + λy = 0` with
Robin conditions at both ends (both coefficients positive), with a symbolic
coefficient at the far end, and with closed-form arctangent bounds on a
symbolic interval (`RequestProject/GLM/RobinBoth.lean`). Framed by
`runtime/derivation_four_frames.py`; column-3 scripts in
`runtime/derivation_four_scripts.py`; `tools derivation-four`.

## `meta_evidence.py` — questions about the machine, answered from its documents

Phase 117
([`../../../studies/META_QUESTIONS_STUDY.md`](../../../studies/META_QUESTIONS_STUDY.md)):
eighteen topics, each a cue, the sentences it quotes from six studies (found
by a declared fragment when the question is read, as the sentence, table row
or list item that holds it, with its section heading), the Lean declarations
it cites (found in the stored address book `_data/lean_addresses.json`, never
the tree), code facts, the premises the documents contradict and a column-3
script. A fragment or declaration that has moved makes the reading the
refusal `CITATION_MOVED`. Framed by `runtime/meta_frames.py`, last among the
frames; `tools meta-questions`; proved facts in
`RequestProject/GLM/MetaAnswers.lean`.

## `explanation_anchors.py` — why questions, answered in the part that is decided

Phase 120
([`../../../studies/EXPLANATION_ANCHOR_STUDY.md`](../../../studies/EXPLANATION_ANCHOR_STUDY.md)):
thirty-five topics, one per declared outside question that asks *why*. Each
answers the part a register or an exact derivation decides — values read from
the element register or the nuclide register (`data_objects/nuclides.py`,
AME2020 and NUBASE2020) with the rows named, closed statements derived with
outward-rounded rational enclosures for roots, logarithms, exponentials, π
and the sine integral — states the account it asks for as refused
`EXPLANATION`, reports a register that contradicts the premise as a dispute,
and carries a column-3 script that embeds the rows it read. Framed by
`runtime/explanation_frames.py`, after the meta frames; `tools explanations`;
proved facts in `RequestProject/GLM/ExplanationAnchors.lean`.

## `carrier_read.py` — the carrier read and the protected tag

Phase 134
([`../../../studies/PROTECTED_TAG_STUDY.md`](../../../studies/PROTECTED_TAG_STUDY.md)):
the `carrier` query kind reads a 24-bit word through the carried fork and the
stages the request supplies information for, answering only when one
candidate survives and refusing an open tie or a contradicted read. A tag
written beside the word separates every pair of octads at least as far as
the least tag weight over their symmetric difference: the seven-bit tag
corrects no flipped bit, the fifteen-bit tag (a `[15,7,5]` BCH code) corrects
two, and an intact tag disagrees with every wrong decode on up to seven
flips. `tools protected-tag`; proved facts in
`RequestProject/GLM/ProtectedTag.lean`.

## `shortest_tag.py` — how many tag bits a tie needs

Phase 135
([`../../../studies/SHORTEST_TAG_STUDY.md`](../../../studies/SHORTEST_TAG_STUDY.md)):
the proved floors on a tag's length (`D + 6` bits for octad tag weight `D`;
7, 11 and 15 bits for tags built on seven bits), the census of the three tags
in use and of the seven-bit tag's kernel, and a deterministic annealing search
over the 4,095 nonzero tag functionals for a tag in the gap between the
floors. `tools shortest-tag`; proved facts in
`RequestProject/GLM/ShortestTag.lean`.

## `hypothesis_engine.py`, `hypothesis_tools.py`, `intake_capability_study.py` — the Rule 30 study's engine, absorbed where it measurably helps

Phase 186, 1 November 2026
([`../../../studies/INTAKE_CAPABILITY_STUDY.md`](../../../studies/INTAKE_CAPABILITY_STUDY.md)):
`hypothesis_engine.py` is the intake item `Rule30_GLM_Study`'s Hypothesis
Engine v18, taken into the package with four declared edits (paths through
the intake folder, outputs only where it is told, no floats — its random
draws come from an exact integer generator of its own, `ExactDraw`, since
the blueprint's Universal Binary Principle bans `random` from the core — and
no `eval`: a claim's test is read by a whitelist evaluator with a work
budget). `hypothesis_tools.py` puts it on the answering path: `tool rule30`
(the Rule 30 centre column and the engine's claims, each with its ring and
the Lean theorem it rests on, open questions never called true or false),
`tool conjecture` (a claim about every `n`, refuted by a checked
counterexample or reported as surviving, never as proved without a Lean
theorem) and the plan search behind `tool arc`, which takes the tasks the
colour solver refuses. `intake_capability_study.py` measures what the
absorbed items add, with and without them: `python3 -m glm_universal.tools
intake-capability --write`. The items' Lean (`IntakeChecks/`) was checked
standalone; the owner's `scripts/rebuild_lean.sh` run has still to confirm
it, and every answer from these tools says so until then.
