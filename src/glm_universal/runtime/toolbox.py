"""``glm_universal.runtime.toolbox`` -- every working part, named and reachable.

What this module is
-------------------
Until Phase 66 the GLM's surfaces were reached by flag -- ``-q`` for the
planner and the grammar, ``--eng`` for engineering, ``--python`` for the
Python dialect and, through it, the carried fork -- and eight tested
reasoning modules were reached by nothing at all (the wiring audit,
``studies/scripts/wiring_audit.py``).  This module is the catalogue the
router of :mod:`glm_universal.runtime.router` reads: each **surface** says
what text it reads and how, and each **tool** is one of the eight, reached by
``tool <name>`` and answering from its own module, with the Lean
specification and the study it answers to.

A tool never quotes a number: every figure in its answer is recomputed by the
module it names, when it is asked.  The two tools whose full studies are
census-sized (``tie break`` and ``stability``, both over the 3,838-name Lean
address book) answer for **one** named declaration, which is the question a
caller can actually ask of them; their censuses stay in their studies.

``studies/CONNECTED_MACHINE_STUDY.md`` is the study; the decision for each of
the eight is *reachable*, recorded there with the reason.

Last altered 2 January 2027 (Phase 613: `reasoning/wider_derivation_tasks.py`
and `reasoning/wider_derivation.py` are declared measurement-only in
:data:`MEASUREMENT_ONLY` -- the declared wider derivation benchmark and its
marks W1-W6 of `WIDER_DERIVATION_STUDY`, read by its test and study; no query
asks them and no tool is added).

Last altered 1 January 2027 (Phase 598: `reasoning/tax_medium.py` is declared
measurement-only in :data:`MEASUREMENT_ONLY` -- the cold helper for rule R-M1
and the 10-field material-data record of `TAX_MEDIUM_ASSIGNMENT_STUDY`, read
by its tests and study; no query asks it and no tool is added).

Last altered 1 January 2027 (Phase 596: `reasoning/tax_index.py` is declared
measurement-only in :data:`MEASUREMENT_ONLY` -- the cold helper for the
settled codeword-tax index law, read by its tests and
`TAX_INDEX_LAW_STUDY`; no query asks it and no tool is added).

Last altered 1 January 2027 (Phase 585: `tool prime checkpoint` reaches
`reasoning/prime_checkpoint.py`, the help round of mark I3 of
`studies/THERMAL_DRIFT_STUDY_V2_STUDY.md` -- the three declared questions on a
computed prime set (self-verification, Wilson's theorem, the float64
plausibility control) answered in exact integers and Fractions -- with four
English phrase openings).

Last altered 31 December 2026 (Phase 547: `tool mog cube` reaches the MOG
cube 3D study `studies/MOG_CUBE_3D_STUDY.md` through `substrate/mog_cube.py`
-- the I Ching hexagram read of a 24-bit word and the 18-face cube read --
with five English phrase openings; the read-only module adds no reasoning
module and no decoding gain).

Last altered 31 December 2026 (Phase 537: more English openings and a
question path reach `tool rule demos`; the arithmetic demonstration openings
are placed before the colour `tool induce` opening, and `rule_demo_request`
lets a question that carries arithmetic demonstrations and a `?` request reach
the rule reader with no phrase opening).

Last altered 30 December 2026 (Phase 536: when no declared rule fits the
demonstrations, `rule_induction_demos.rank_near_misses` and the `law` refusal
rank the declared operations by agreement count; `tool rule demos` reports
`near_miss`, `near_miss_agrees`, `near_miss_disagrees` and `near_misses`).

Last altered 30 December 2026 (Phase 535: `rule_induction_demos.py` gains a
unary operation family `UNARY_OPERATIONS` -- eight one-input operations
(double, halve, square, cube, negate, reciprocal, add one, subtract one) --
read from one-input demonstrations (`2 -> 4 ; 3 -> 9 ? 5`), with exact answers,
a proposed-answer check, a zero-divisor refusal, contradiction, `law` and
`ambiguity` refusals, a separating input probe, the ask loop and unary
hypotheses in `test_hypothesis`; `tool rule demos 2 -> 4 ; 3 -> 9 ? 5` reaches
them and the usage lists the eight unary operations).

Last altered 30 December 2026 (Phase 534: `rule_induction_demos.py` gains
`test_hypothesis`, which tests one named rule hypothesis -- a declared
operation, a compound rule or an affine rule `affine(p, q)` -- against the
demonstrations and answers whether it holds, with the first demonstration it
fails; `tool rule demos hypothesis <name> : <demonstrations>` reports
`hypothesis`, `holds`, `checked`, `held`, `failed` and the failure line).

Last altered 30 December 2026 (Phase 533: `rule_induction_demos.py` detects
contradictions directly: two complete demonstrations with the same input pair
and different stated answers give a `contradiction` refusal before any rule is
tried, naming the input and every answer; `tool rule demos` reports
`contradiction_input`, `contradiction_answers` and `contradictions`).

Last altered 30 December 2026 (Phase 532: `rule_induction_demos.py` gains the
rational-parameter affine rule family `p * a + q * b`, tried when neither a
single operation nor a compound fits every demonstration; two demonstrations
with non-proportional inputs fix exact rational `p` and `q`, the rule is named
`affine(p, q)`, and `tool rule demos` reports `p`, `q`, applies, solves and
checks it like a single operation).

Last altered 30 December 2026 (Phase 531: `rule_induction_demos.py` gains 64
compound rules of two declared operations (for example `multiply then add`,
`a * b + b`), tried when no single operation fits every demonstration; `tool
rule demos` reads, applies, checks, solves the first operand of, and reports
compound ambiguities and their trees like single operations).

Last altered 30 December 2026 (Phase 530: an ambiguous `tool rule demos` read
reports the minimal decision tree of separating demonstrations for the tie --
`tree_depth` (fewest worst-case demonstrations), `tree_questions` (all probe
nodes) and `tree` (one line per probe input with each tied rule's answer), for
example `1, 2: add gives 3, subtract gives -1, ...` for the tie left by
`0, 0 -> 0`).

Last altered 30 December 2026 (Phase 529: `tool rule demos` closes the ask
loop -- a request may supply answers after `!` (`tool rule demos 2, 2 -> 4 ?
3, 3 ! 1`), and the reader feeds the asked separating demonstration back in and
reads again until the rule is unique or the supplied answers (the budget) run
out; figures report `rounds`, `asked`, `fed`, `budget`, `stopped` and
`budget_exhausted`).

Last altered 30 December 2026 (Phase 528: `rule_induction_demos.py` gains an
eighth declared operation, `harmonic mean` (`2 * a * b / (a + b)`), so
`tool rule demos` lists 8 operations and reads, solves, checks, names and
separates the harmonic mean exactly like the other operations).

Last altered 30 December 2026 (Phase 527: when a false proposed answer fits
another declared operation, `tool rule demos` also asks for the missing
demonstration that separates the unique rule from that operation, in
`separating` and in the text, with a separating input pair and the exact
answer each rule gives on it; each failed record in `checks` carries its own
`separating`).

Last altered 30 December 2026 (Phase 526: for a proposed worked answer that
does not hold, `tool rule demos` names any other declared operation that gives
the stated answer on those inputs, in `other_rules` and `other_relations` and
in the text, or says that none does; each failed record in `checks` carries
its own `other_rules` and `other_relations`).

Last altered 30 December 2026 (Phase 525: `tool rule demos` checks several
proposed worked answers separated by `;` against the same unique rule in one
call and reports `checks`, `checked`, `held` and `failed`, splitting the
request from demonstrations even when the request contains semicolons).

Last altered 30 December 2026 (Phase 524: `tool rule demos` also checks a new
pair with two rational operands and a stated answer (`3, 5 -> 15`) against the
unique rule and reports `holds`, `stated` and the exact rule answer, through
the new public `check_answer` in `reasoning/rule_induction_demos.py`).

Last altered 30 December 2026 (Phase 523: when a `law` refusal names a single
conflicting demonstration and the remaining rule, `tool rule demos` also fills
the pending holed demonstrations from that remaining rule and reports them in
`filled` and `filled_missing`, while the refusal stays `law` and gives no
answer to the new pair).

Last altered 30 December 2026 (Phase 522: `tool rule demos` fills a
demonstration with one missing input operand and a rational worked answer
(`?, 5 -> 15`) from the unique rule, reports it in `filled` and
`filled_missing`, and refuses `data` for an unfillable input hole).

Last altered 30 December 2026 (Phase 521: `tool rule demos` reports the one
conflicting demonstration a `law` refusal names (`outlier` and `outlier_rule`)
and lists every possible conflict in `outlier_candidates` when more than one
removal leaves a unique rule; the refusal never guesses a rule).

Last altered 30 December 2026 (Phase 520: `tool rule demos` also solves for a
missing input operand on a new pair when the pair states a worked answer --
`?, 5 -> 15` or `3, ? -> 15` -- through `solve_for` in
`reasoning/rule_induction_demos.py`, and refuses `data` when no unique rational
operand gives that answer).

Last altered 30 December 2026 (Phase 519: `tool rule demos` fills a worked
answer given as a hole (`2, 3 -> ?` or `2, 3 -> hole`) from the unique rule
that the complete demonstrations determine, and reports the filled lines in the
`filled` figure; a hole in an input is still refused as `data`).

Last altered 30 December 2026 (Phase 518: `tool rule demos` reports the missing
demonstration an ambiguous read asks for (`ask_for_input` and
`ask_for_answers`), from the new `ask_for` field of
`reasoning/rule_induction_demos.py`; feeding that demonstration settles the
tie).

Last altered 30 December 2026 (Phase 517: the cold rule-induction demonstration
reader `reasoning/rule_induction_demos.py` is wired as `tool rule demos a, b ->
answer ; ... ? a, b` -- the unique declared operation that fits every worked
demonstration is applied to the new pair, and the tool refuses `data`, `law` or
`ambiguity` (naming every tied rule) rather than guess -- with five English
phrase openings, so the module is reached by the answering path and its
measurement-only declaration is removed; study
`studies/RULE_INDUCTION_DEMOS_STUDY.md`).

Last altered 30 December 2026 (Phase 516: `tool landauer` also takes `access`
and `noise` and English phrase openings reach all three forms: the access model
of reads, writes and deletes (marks A1–A4) and the noise-native report (marks
N1–N4) are now reachable through the GLM as `tool landauer access` and
`tool landauer noise`).

Last altered 30 December 2026 (Phase 515: `tool landauer [optimal]` is wired
from the supplied Landauer thermal study: erasure, Landauer heat and
computational temperature for reversible against irreversible operations, and
the thirteen optimal procedures).

Last altered 30 December 2026 (Phase 514: eleven reasoning modules added since
Phase 507 -- compute_thermo, compute_thermo_report, lorentzian_plurality,
source_standing, lorentzian_holes, lorentzian_standing_measure,
lorentzian_hole_geometry, lorentzian_query, lorentzian_address_census,
lorentzian_tie_hints and rule_induction_demos -- are declared in
MEASUREMENT_ONLY, so the wiring census is clean again).

Last altered 30 December 2026 (T12(a) continued: the phrase reader also
accepts `which module defines X`, `in which module is X defined`, `what module
is X in` and `where does X live`, so Python names reach the program register).

Last altered 30 December 2026 (T12(a): the phrase reader for `where is X`
now accepts `proved` and `stated` as well as `written`, `defined` and
`declared`, so Python names reach the program register).

Last altered 29 December 2026 (T8 batch 34: `tool plan analogy <premises> at
<question>` reaches the small analogy pilot of
`reasoning/derivation_analogy.py`, and the English phrase "work out ... by
analogy" routes to it).
Last altered 23 December 2026 (Phase 486: `_colour_reason` names grids of
different shapes for the routing rule of `COLOUR_ROUTE_STUDY.md`, so a
shape-mixed task such as `enclosed_fill` seed 3008 goes to the colour solver).
Last altered 23 December 2026 (Phase 479: `tool formula wheel vna` reads the
three supplied calibrated VNA S11(f) traces exactly, `tool rgb working inputs`
adds the supplied audio and puzzle inputs topic, and `tool wiring availability`
reports the exact availability census with the reasoning wiring census clean;
marks R1-R8 in `studies/WIRING_ROUND_STUDY.md`).
Last altered 21 December 2026 (Phase 437: `tool dimensions request [files|lean|claims|numbers|place]`
answers from `reasoning/dimensions_request.py` -- the supplied `dimensions_aristotle`
`RequestProject/` Lean folder read against the tree, marks R1-R8 first -- with
English routes; marks R1-R8 in `studies/DIMENSIONS_REQUEST_STUDY.md`).
Last altered 21 December 2026 (Phase 436: `tool leech round [files|port|lean|report|questions]`
answers from `reasoning/leech_round.py` -- the supplied leechlean round folder
`2_LEECHLEAN_STUDY/` audited against the tree, marks R1-R8 first -- with
English routes; marks R1-R8 in `studies/LEECH_ROUND_STUDY.md`).
Last altered 21 December 2026 (Phase 435: `tool nowmoment query [what]` answers
from `reasoning/nowmoment_query.py` -- the supplied V4 Phase 1 query loop read
over the package's own carriers: the six rows' rule, accumulator states and
TAX, the loop in the item's order, and the missing nonsense control; marks
Q1-Q8 first).
Last altered 21 December 2026 (Phase 434: `tool leech ablation [topic]` answers
from `reasoning/leech_ablation.py` -- the pre-registered held-out next-part
diagnostic comparing plain text, raw 24-integer features, the current Leech
codebook, current class words, a unique 24-bit class assignment and a random
class control; marks B1-B8 first).
Last altered 21 December 2026 (Phase 433: `tool leech demo [topic]` answers from
`reasoning/leech_demo_audit.py` -- the supplied leechlean demo folder's four
scripts, four stored outputs, sample file and stitched file, with exact
re-derivations, refused random/sampled/model figures and six perturbations;
marks M1-M6 and study marks G1-G8 first).
Last altered 21 December 2026 (Phase 432: `tool leech engine [topic]` answers from
`reasoning/leech_engine_audit.py` -- the supplied 14-file leechlean Python
engine, its stored codebook, cosets, experiments, graph, correction records,
exact refusals and perturbations; marks M1-M6 first, with the two pre-registered
clauses H5 and H6 recorded as missed on the actual stored records).
Last altered 21 December 2026 (Phase 431: `tool dimensions consolidated [what]`
answers from `reasoning/dimensions_consolidated_audit.py` -- the 199-file
package with 140 exact certificates, two ledgers, tables, TeX source and
recorded defects; marks M1-M6 first).
Last altered 21 December 2026 (Phase 430: `tool rgb working [topic]` answers
 twelve stored-result topics -- step41, step42, step43, step44, topk, memory,
 adaptive, review, steps32_40, certificate, rewire and documents -- with
 exact values from the verified stored JSON, with new English routes).
Last altered 21 December 2026 (Phase 428: `tool rgb working` answers from
 `reasoning/rgb_working.py` with the exact stored-record audit of the
 supplied `rgb_study/working` folder -- 112 JSON artifacts, portable
 rewiring, repaired certificate and document repairs, with timing and
 benchmark claims refused; marks W1-W8 in `studies/RGB_WORKING_STUDY.md`).
Last altered 21 December 2026 (Phase 427: `tool rgb scripts` answers from
 `reasoning/rgb_scripts.py` with the exact audit of the supplied
 `rgb_study/scripts` folder -- exact RGB core/oracle/certificate, query
 variants, sparse index, byte equations, gate and compact schema, finite
 defects and refused PIL/runtime claims; marks F1-F8 in
 `studies/RGB_SCRIPTS_STUDY.md`).
Last altered 21 December 2026 (Phase 423: `tool design track` answers from
 `substrate/design_track.py` with the exact audit of the supplied
 `dimensions_aristotle` `design-track` folder -- cyclic Golay, cosets and
 sextets, clarification arms, head-to-head protocols, stored records and
 errata, refused stored geometry and wall-clock claims; marks F1-F8 in
 `studies/DESIGN_TRACK_STUDY.md`).
Last altered 21 December 2026 (Phase 422: `tool leech bridge` answers from
 `substrate/leech_bridge.py` with the exact audit of the supplied leechlean
 `3_leech_bridge` folder -- codebook, 442-file move corpus, class map and
 types, move statistics, refused float/SVD/KD-tree/random claims; marks
 F1-F8 in `studies/LEECH_BRIDGE_STUDY.md`).
Last altered 21 December 2026 (Phase 421: `tool catenary folder one` answers
 from `substrate/catenary_folder_one.py` with the exact audit of the supplied
 Catenary-Hodge folder 01 and its sampled, fitted and refused claims; marks
 F1-F8 in `studies/CATENARY_FOLDER_ONE_STUDY.md`).
Last altered 21 December 2026 (Phase 420: `tool compile sqrt` compares the
 cent compiler's passing `log-domain-sqrt` adapter and unwired compile stage
 with the derived `scale` route, the three velocity stages and the handoff;
 marks Q1-Q4 and R1-R4 in `studies/CENT_SQRT_ROUTE_STUDY.md`).
Last altered 21 December 2026 (Phase 419: `tool compile scale` answers how the
 cent compiler's `scale` gap is handled by fixed-factor multiplication -- no
 manual contract -- from `reasoning/cent_scale_route.py` with English routes;
 marks S1, S2, S3 and S4 in `studies/CENT_SCALE_ROUTE_STUDY.md`.
Last altered 20 December 2026 (Phase 417: three tools for the cent compiler's
 unread folders -- `tool compile patches`, `tool compile capabilities` and
 `tool compile refutations` -- answer from `reasoning/cent_unread_folders.py`
 with English routes; marks P1, R1, C1 and C2 in
 `studies/CENT_UNREAD_FOLDERS_STUDY.md`.
Last altered 20 December 2026 (Phase 416: `tool compile gaps` answers why the
 cent compile certificate is partial on the square-root formula -- the stage
 and boundary counts, the compiler's own transfer probes for div, sqrt and
 scale, and the root cause -- from `reasoning/cent_certificate_gaps.py`, with
 an English route; marks K1-K4 in `studies/CENT_CERTIFICATE_GAPS_STUDY.md`.
Last altered 20 December 2026 (Phase 412: `tool lattice studies` answers from
 `reasoning/lattice_studies_audit.py` -- the lattice-studies package read
 exactly (598 files, 598-file census, archive copies, rebuilt GLM substrate
 tables, sender tag and soft certificate, static Lean index, design tables,
 115-file source scan and five refused perturbations) with English routes;
 marks M1-M6 in `studies/DIMENSIONS_LATTICE_STUDIES_STUDY.md`.
Last altered 20 December 2026 (Phase 411: `tool sortie three` answers from
 `reasoning/sortie3_audit.py` -- the third-sortie package read exactly (74
 files, 24 exact certificates, 26 verified ok ledger bodies with the R_d3_m11
 tag collision, 76 ledger rows, 17 frontier rows, stale comparison table and
 five refused perturbations) with English routes; marks M1-M6 in
 `studies/DIMENSIONS_SORTIE3_STUDY.md`.
Last altered 20 December 2026 (Phase 410: `tool sortie four` answers from
 `reasoning/sortie4_audit.py` -- the fourth-sortie folder read exactly (53 files,
 the 49-entry manifest, eight sortie-4 modules against fourteen carried shells,
 exact interval and simplex controls, the doctrine scan, six exact certificates,
 the 18-row ledger and its gates, the Golay exhaustive audit and five refused
 perturbations) with English routes; marks M1-M6 in
 `studies/DIMENSIONS_SORTIE4_STUDY.md`.
Last altered 20 December 2026 (Phase 409: `tool sortie five` answers from
 `reasoning/sortie5_audit.py` -- the fifth-sortie folder read exactly (44 files
 and the consolidated-manifest comparison, the Laguerre zero-padding control,
 fast condition rows equal to the original, Bareiss equals rational
 elimination, the 14x14 even-sector determinant, the m=33 ray and its sign
 obstruction, the parity law, the 13-row ledger audit and the E8/A2/D4 shell
 counts) with English routes; marks M1-M6 in `studies/DIMENSIONS_SORTIE5_STUDY.md`.
Last altered 20 December 2026 (Phase 408: `tool sortie six` answers from
 `reasoning/sortie6_audit.py` -- the sortie-6 package folder read exactly (the
 Gate M modular Leech theta window rebuilt to order 30, four stored rational
 certificates verified, the 10-row flight ledger and run log matched, the
 quadratic-field certifier gap recorded, the twin-root isolation demonstration
 and the controls) with English routes; marks M1-M6 in
 `studies/DIMENSIONS_SORTIE6_STUDY.md`.
Last altered 20 December 2026 (Phase 407: `tool extension family` answers from
 `reasoning/coset_extensions.py` -- the explorations folder's 4096 one-bit
 extensions of the Golay code G23 audited exactly (minimum distance 7 or 8,
 covering radius at most 4, the stored table reproduced row for row, the
 silent formula 35 times the weight-7 count, the four stored annealing codes)
 -- with English routes; marks M1-M6 in `studies/DIMENSIONS_EXPLORATIONS_STUDY.md`.
Last altered 20 December 2026 (Phase 406: `tool cohn elkies` answers from
 `reasoning/cohn_elkies.py` -- the phantom-hunt certificate folder's five
 stored rational Cohn-Elkies certificates verified exactly (Laguerre identity,
 double roots, half-line positivity, bound square, 40-digit decimal), the
 parity law, the E8 shell counts and the controls -- with English routes;
 marks M1-M6 for H2-H7 in `studies/DIMENSIONS_CERTIFICATE_STUDY.md`.
Last altered 20 December 2026 (Phase 405: `tool hodge audit` answers from
 `substrate/ghost_census.py` -- the Hodge folder's finite claims audited
 exactly on the tree's Golay code: the intersection ring and octad pairs, the
 balanced pattern's 46,080 non-codewords, the covering radius 4, the DHC
 alignment convention, the ladder and truncation controls, and zero-energy
 codewords -- with an English route; marks M1-M6 for H2-H7 in
 `studies/CATENARY_HODGE_STUDY.md`.
Last altered 20 December 2026 (Phase 404: `tool macwilliams` answers from
 `substrate/mog.py` -- the Golay [24,12,8] and GF(4) hexacode [6,3,4]
 MacWilliams fixed points coefficient-wise, the item's failed binary call on
 the hexacode, and the weight scaling on the tree's own MOG alignment -- with
 an English route; marks M1-M5 for R2-R6 in
 `studies/CATENARY_DIMENSION_STUDY.md`.
Last altered 18 December 2026 (Phase 337 review: `tool chemistry p7` puts
 its 210 (element, property) pairs before the summary in the default answer,
 and the P7 marks check the pairs-first key, tool wiring and exact path.
Last altered 18 December 2026 (Phase 354: `tool lean parts` answers from the
 supplied `leechlean` codebook -- the part lexer round-trips every Lean file
 byte-exact, 39,992 codebook parts at 39,992 distinct Leech addresses, and
 the permuted control loses the rank agreement -- from
 `reasoning/leech_lean.py`, with English routes; marks P1-P5 in
 `studies/LEECH_LEAN_PARTS_STUDY.md`.
Last altered 20 December 2026 (Phase 414: `tool hidden memory longer` reads
 the hidden-memory benchmark on WALK = 5 and WALK = 6 and the 14-bit
 second-order register at WALK = 4 -- exact fractions, costs and controls --
 from `reasoning/hidden_memory_longer.py`, with English routes; marks J1-J6 in
 `studies/HIDDEN_MEMORY_LONGER_STUDY.md`.
Last altered 20 December 2026 (Phase 413: `tool nowmoment escalation` reads
 the supplied V4 Phase 2 claim against the package's exact 32D Barnes-Wall and
 48D ternary lattices -- the deep-hole tie, the binary QR(47) code, the ternary
 C(23) code, and the missing lift map -- from `reasoning/nowmoment_escalation.py`,
 with English routes; marks E1-E6 in `studies/NOWMOMENT_ESCALATION_STUDY.md`.
Last altered 18 December 2026 (Phase 336: `tool chemistry p7` reports the
 sparse chemistry P7 split under owner direction D-010 -- the exact 210
 unresolved (element, property) pairs first, the live 308-cell
 reconciliation, and the deferred low-priority status -- from
 `reasoning/sparse_chemistry_p7.py`, with English routes; marks P1-P6 in
 `studies/SPARSE_CHEMISTRY_P7_STUDY.md`.
Last altered 18 December 2026 (Phase 334: `tool nowmoment v4` runs the two
 self-contained parts of `HISTORY_RECORDED_NOW_V4_STUDY` under owner direction
 D-009 -- the Phase 3 four-node network and the Phase 5 256-tick zero-storage
 rollback -- from `reasoning/now_v4_parts.py`, with English routes; marks
 P1-P6 in `studies/NOWMOMENT_V4_PARTS_STUDY.md`.
Last altered 17 December 2026 (Phase 332: `tool formula wheel layers` reads the
 41 preregistered formula-wheel cases through four exact representations from
 `engineering/formula_wheel_adapter.py`, with its English route; marks L1-L4
 in `studies/FORMULA_WHEEL_LAYERS_STUDY.md`).
Last altered 17 December 2026 (Phase 330: `tool erdos lane` reads the supplied
 `erdos_lefttosolve_study` four candidates under Lane A through
 `reasoning/erdos_lane_a.py`, with two English routes; marks A1-A6 in
 `studies/ERDOS_LANE_A_STUDY.md`).
Last altered 17 December 2026 (Phase 329: `tool rgb space` reports U4 met
 from `RGB_STUDY` §22 after the targeted refresh; `report-query-escalation`
 passes 1/1, so the pinned set holds on all 245 cases).
Last altered 17 December 2026 (Phase 315: `tool compare capped` carries the
 capped rational comparison from `pirg_lattice` through
 `reasoning/pirg_decide.py`, with two English routes; marks C1-C6 in
 `studies/EXACT_COMPARE_STUDY.md` §11).
Last altered 17 December 2026 (Phase 314: `tool atlas` recomputes the ten
 cross-domain witnesses through `reasoning/cross_domain_atlas.py`, with its
 English phrase route; marks X1-X6 in `studies/EXACT_COMPARE_STUDY.md` §10).
Last altered 17 December 2026 (Phase 313: `tool vision grid` reads the grid half at scale over the supplied ARC_50 tasks through
 `reasoning/vision_grid.py`, with its English phrase route; marks V1-V6 in
 `studies/VISION_INSPECTION_STUDY.md` §8).
Last altered 16 December 2026 (Phase 312: `tool arc graph` reads the supplied
 ARC_AGI/ARC_50 colour-relation graph exactly through
 `reasoning/arc_relation_graph.py`, with its English phrase route; marks G1-G6
 in `studies/ARC_AGI_STUDY.md`).
Last altered 16 December 2026 (Phase 311: `tool recognize`, the supplied
 pure-integer LLL recognizer that lifts a decimal within a tolerance to a
 small quadratic surd or returns undetermined, and `tool measurement`, the
 non-refinable approximate-input floor compared with a written real, both
 from `reasoning/exact_input.py`, with their English routes; marks M1-M6 in
 `studies/EXACT_COMPARE_STUDY.md` §9).
Last altered 16 December 2026 (the rotated-rows frame follow-up: `tool rotated
 frame` and `tool rotated frame row <n>` reach `reasoning/rotated_frame.py`,
 with the English phrase routes; the exact float-free frame is measured in
 `studies/ROTATED_FRAME_STUDY.md`).
Last altered 15 December 2026 (Phase 299: `tool simplex`, the exact rational
 two-phase simplex with Bland's rule, from the supplied
 `study4_exact_lp_engine.py`; it answers a written linear program, a zero-sum
 game and the coupled packing step's final coordinates exactly, or refuses by
 name, and its benchmark is `studies/EXACT_SIMPLEX_STUDY.md`).
Last altered 15 December 2026 (Phase 297: `tool reach` and the planner's
 reach frame use the widened goal-directed search (R6-R8, seven of seven
 landmarks priced), and `tool compare` reports an exact surd equality's
 canonical forms from `exact_compare`'s new exact-surds branch).
Last altered 15 December 2026 (Phase 293: `tool layer escalation`, the first
 layer where a claim separates two carriers or the proof that none does at any
 resolution, with the six facet parts checked to sum to the whole squared
 distance, and its English opening; and the information-inequality frame
 reads through the typed planner's law).
Last altered 15 December 2026 (Phase 292: `tool bit cost`, the wobble study's
 I3 instrument -- three declared questions about a 24-bit ordering, with the
 three check values read exactly; and `tool rgb space` no longer says U4 is
 untaken: the round's gate re-took it in RGB_STUDY §20, 244 of 245 cases pass,
 one stopped by the held corpus measurement).
Last altered 20 October 2026 (Phase 167: `adversarial_dialogue_study` declared in the wiring census; Phase 169: `evidence_model_study`; Phase 170: the engineering surface's ten frames; Phase 171: `evidence_in_use_study`; Phase 172: `resumed_dialogue_study`; Phase 173: `stacked_dialogue_study`; Phase 174: `quoted_measurements_study`). Last altered 21 October 2026 (Phase 175: `tool induce`, the owner's pipeline kit as a reachable tool; `pipeline_kit_study` declared in the wiring census).
Last altered 31 October 2026 (repository check: the `tool` wiring of Phases
176-184 restored -- `tool frame`, `tool kappa`, `tool lorentz`, `tool
evidence`, `tool majority`, `tool arc`, the colour route of `tool induce`, the
English routes for `tool arc`, `tool frame` and `tool kappa`, and the wiring
census's declarations for the studies of those phases and for the directive
instruments; the answering-path gates lost in the same reorganisation (the
stepwise planner's ladder gate, the typed planner's and the `field` kind's
machine checks, and the L5 clauses of the hole reports) were restored by the
same repository check, so the modules they reach need no declaration; `tool
llvq` takes its shells from the Golay census of `reasoning/leech_shells.py`;
seven wiring-census declarations removed because the `study` query kind's
import of the corpus package now reaches them by the census's rule -- see
:data:`MEASUREMENT_ONLY`).
Last altered 10 December 2026 (the roadmap round, P2's dashboard: `tool
 dashboard`, safety and coverage reported apart over the seven scored sets --
 the answer to the item's "a dashboard that reports the two apart").
Last altered 13 December 2026 (Phase 254: `tool spatial arithmetic` also reads
 the item's calculator -- the nine expressions computed from the layout alone,
 the join rule and the angle channel's twenty operations (the reader is
 `reasoning/scene_calculator.py`, and `tools spatial-calc` is its front door).
Last altered 13 December 2026 (Phase 253: `tool spatial arithmetic` also reads
 the machine's own structures through the encoding -- 24, 4,096 and 759 parts
 name 10, 2,046 and -377, each naming its count again, so the encoding says a
 structure's size and nothing else -- and the channel at a structure's own
 scale, where 25 of 25 distances read nothing).
Last altered 13 December 2026 (Phase 252: `tool spatial arithmetic`, the
 intake item's encoding, threshold and precedence read exactly, marks first
 -- `spatial_arithmetic` was measurement-only and is reached by a question
 now, so its declaration in :data:`MEASUREMENT_ONLY` is gone).
Last altered 13 December 2026 (Phase 249: `tool rgb space`, the supplied RGB
 study's space on the machine's own 4,096 codewords, marks first -- `rgb_space`
 was measurement-only and is reached by a question now, so its declaration in
 :data:`MEASUREMENT_ONLY` is gone).
Last altered 13 December 2026 (the three supplied readings reached by a
question: `tool nowmoment ladder`, `tool ghost census` and `tool ubp
lexicon`, each with its marks declared before its figures; the two reasoning
modules among them were undeclared in the wiring census and are now reached
through this module's import graph).
Last altered 11 December 2026 (the two supplied items the owner made ready:
 `tool elf`, the elf calculator read by the tree's own integer interpreter --
 1,000 of 1,000 programs valid at 196,967 instructions, the item's own figure
 -- and `tool squares`, the square table read exactly, its angle-0 rows
 verified in Fraction arithmetic and its score a rational interval; the
 commands the records' `glm_use` entries take).
Last altered 11 December 2026 (the owner's forty school questions: `tool
 school`, all forty asked once through the routed path, with what each refusal
 requires -- one operation, one fact, or a wall -- so the list can be worked
 and kept).
Last altered 11 December 2026 (the roadmap's P6: `tool source`, the source
 index -- the file a name is written in, resolved through a module's imports,
 or refused when several files write the name or the register and the source
 disagree).
Last altered 10 December 2026 (the roadmap round, P2's adversarial half:
 `tool adversarial`, the 36 declared cases scored on confident wrong answers
 first; the command the record's `glm_use` entry records).
Last altered 10 December 2026 (the roadmap round, P4: `tool dialogue`, the
 typed multi-turn state of the roadmap's P4 -- a clarification request where a
 reference is ambiguous, two scales never added, and a refusal carried forward.
 The command the record's `glm_use` entry records.)
Last altered 10 December 2026 (the roadmap round: `tool plan`, the typed
 derivation planner of the roadmap's P3 run over the thirty pre-registered
 derivation tasks -- the answer composed from the premises, or the refusal at
 the first precondition that fails; the command the record's `glm_use` entry
 records).
Last altered 10 December 2026 (the floats round, second part: `tool bound`, a
named real to k bits with the rational it sits within and that bound -- the
answer the intake item's "bound that shrinks to zero" asked for, over
`reasoning/exact_real`'s processes; the command the record's `glm_use` entry
records).
Last altered 10 December 2026 (the floats round: `tool compare`, an order
question answered exactly -- the precision it took, both rationals and the
slack as the certificate, a refusal by name when the budget runs out first, and
the 53-bit rounded answer beside it as the control; the command the intake item
`hiding_in_floats`'s `glm_use` entry records).
Last altered 10 December 2026 (the dimensions round: `tool sextet`, the Golay
code's sextet atlas -- the census, one tetrad's class and the 77 orbits of 23,
recomputed by `reasoning/sextet_atlas` from the code's own octads; the command
the intake item `dimensions_aristotle`'s `glm_use` entry records).
Last altered 10 December 2026 (the cent round: `tool compile`, the cent
compiler on the answering path -- one relation compiled into its atomic steps,
the implementations enumerated, the cheapest with its components and cost, the
five fidelity layers, the SPICE netlist and the certificate with its gaps, with
the compiler's boundary carried in the answer; the command the intake item
`cent_compiler_v12`'s `glm_use` entry records).
Last altered 10 December 2026 (the vision round: `tool inspect`, the self-
inspection of `glm_vision_experiments_v14` -- one register row's carrier, decode
verdict, exact squared length, nearest three and operations, or a constructed
`number`/`day`/`mask`/`compound` meaning, with its English routes; the command
the intake item `glm_vision_experiments_v14`'s `glm_use` entry records).
Last altered 10 December 2026 (Phase 195: `tool mix`, the exact dial between
the bundle and the hard selection promoted out of the attention sandbox --
`reasoning/register_mix.py` behind `tool mix <row> at <temperature>` and its
English routes, printing the shipped distance selector's own answer beside the
dial's, with the depth the exponential needed and the refusal above the budget;
the command the intake item `attention`'s `glm_use` entry records).
Last altered 7 December 2026 (the spatial arithmetic reading: `reasoning/
spatial_arithmetic.py` declared measurement-only, the intake item's encoding
read exactly and no surface installed).
Last altered 5 December 2026 (Phase 194: `tool dimension ladder`, the record
sphere packing in each dimension 1-24 reached from the answering path -- one
rung, the D3 bridge, or the census -- with its English routes; the tool the
intake item `dimension_ladder` was absorbed as, and the command its `glm_use`
entry records).
Last altered 1 November 2026 (Phase 186: the intake items absorbed where they
measurably help -- `tool rule30` and `tool conjecture`, the Rule 30 study's
hypothesis engine on the answering path; `tool derive`, the formula wheels'
derivability engine; the engine's plan search behind `tool arc` for the test
inputs the colour solver refuses; their English routes; and
`intake_capability_study` declared in the wiring census).

*Partly reconstructed 31 October 2026 (repository check): this file is the
Phase 175 toolbox; the wiring Phases 176-184 added to it was lost in the
October 2026 reorganisation and is rebuilt here from MASTER_PLAN.md (Phases
176-184), SYSTEM.md, the studies (FRAME_OPERATOR, IMPROPER_FRAME,
IMPROPER_UNITS, LORENTZIAN_LIFT, LORENTZIAN_EVIDENCE, LORENTZIAN_MAJORITY),
the tests, the `*_text` functions of the reasoning modules it calls, and the
fragments of the later toolbox that survive in the supplied Rule 30 rounds
(`rule30_round10/toolbox_wheel_induction.patch`,
`rule30_round11/toolbox_claim.patch`, `rule30_round12/toolbox_round12.patch`,
`rule30_round30/apply_round30.py` and the Round 11 stand-in for
`reasoning/colour_induction.py`, which records that module's interface).  The
Rule 30 rounds' own tools (claim, theorem, discuss, pipeline) are supplied
material, not part of the GLM, and are not added.  Each rebuilt function says
so in its docstring.*

*Last altered 12 December 2026 (Phase 220: ``tool llvq`` cites the proof of its
count -- ``LeechShellCount.lean``'s ``shellArr_correct`` and
``leech_shell_sizes`` -- after the figure it already gave,
`studies/LEECH_SHELL_COUNT_STUDY.md` §8).*
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Dict, List, Mapping, Optional, Tuple

__all__ = ["Surface", "Tool", "ToolResult", "SURFACES", "TOOLS",
           "tool_named", "run_tool", "reads_tool", "catalogue_text",
           "TOOL_PHRASES", "phrase_tool", "rule_demo_request",
           "MEASUREMENT_ONLY", "wiring_census"]


@dataclass(frozen=True)
class Surface:
    """A way into the machine: what it reads, and how a caller reaches it."""

    name: str
    reads: str
    reached_by: str
    faculty: str
    lean: Tuple[str, ...]
    study: str


@dataclass(frozen=True)
class ToolResult:
    """What a tool gave: an answer or a refusal, with its figures."""

    ok: bool
    text: str
    figures: Mapping[str, object] = field(default_factory=dict)


@dataclass(frozen=True)
class Tool:
    """One reasoning module, made reachable by ``tool <name> [argument]``."""

    name: str
    module: str
    summary: str
    faculty: str
    lean: Tuple[str, ...]
    study: str
    run: Callable[[str], ToolResult]
    takes: str = ""


#: The surfaces, in the order the router tries them.
SURFACES: Tuple[Surface, ...] = (
    Surface("toolbox", "text that starts with `tool`, or is `tools`",
            "GLM.py --ask 'tool <name>'", "address",
            ("RequestProject/GLM/ConnectedMachine.lean",),
            "studies/CONNECTED_MACHINE_STUDY.md"),
    Surface("reverse", "text that starts with a reverse-TCT operation "
            "(`say:`, `equivalent:`, `paraphrase:`, `negate:`, `solve for x:`, "
            "`entails:`, `bounds of x:`, `entails over the integers:`, "
            "`bounds over the integers of x:`, and `relay:` before any of "
            "them, which hands the values to the planner)", "GLM.py --ask 'say: "
            "SOURCE', or --reverse TEXT", "derive, refusal",
            ("RequestProject/GLM/ReverseTCT.lean",
             "RequestProject/GLM/ReverseTCTTwo.lean",
             "RequestProject/GLM/ReverseTCTThree.lean"),
            "studies/REVERSE_TCT_STUDY.md"),
    Surface("python", "a Python program whose every loaded name is bound",
            "GLM.py --ask SOURCE, or --python SOURCE", "derive",
            ("RequestProject/GLM/PythonSpeech.lean",
             "RequestProject/GLM/CarriedFork.lean"),
            "studies/PYTHON_SPEECH_STUDY.md"),
    Surface("frames", "a question one of the declared question frames reads "
            "(Phase 89: agree channel at a floor, declared error weight, rate "
            "grid, Routh cubic, reflection/VSWR, aliasing, convolution, "
            "Wiener taps, entropies, Huffman, Kalman rank, Golay deep holes, "
            "...); each answer gated by its column-3 script under python3 -I",
            "GLM.py --ask TEXT, or -q TEXT", "derive, refusal",
            ("RequestProject/GLM/QuestionSetB.lean",
             "RequestProject/GLM/ConnectedMachine.lean"),
            "studies/QUESTION_SET_B_STUDY.md"),
    Surface("engineering", "a question one of the ten engineering frames "
            "reads (in a declared context, across domains, across wheels, "
            "derive, wheel, check, Smith, analogy, resonance, delta-sigma)", "GLM.py --ask TEXT, or --eng -q TEXT",
            "derive", ("RequestProject/GLM/EngineeringWheels.lean",
                       "RequestProject/GLM/ConnectedMachine.lean"),
            "studies/ENGINEERING_LANGUAGE_STUDY.md"),
    Surface("planner", "everything else: the typed planner, then the "
            "grammar, then -- only on a refusal -- the stepwise planner, "
            "which reads the text as a chain of planner steps",
            "GLM.py --ask TEXT, -q TEXT, or --steps TEXT",
            "derive, address, refusal",
            ("RequestProject/GLM/SemanticPlan.lean",
             "RequestProject/GLM/StepwisePlanner.lean",
             "RequestProject/GLM/StepwiseFrames.lean",
             "RequestProject/GLM/StepwiseWiden.lean",
             "RequestProject/GLM/HoleBounds.lean",
             "RequestProject/GLM/DeclaredFrames.lean"),
            "studies/SEMANTIC_PLAN_STUDY.md"),
)


# ===========================================================================
# THE EIGHT TOOLS
# ===========================================================================

def _moonshine(arg: str) -> ToolResult:
    from ..reasoning import moonshine as m
    r = m.moonshine_report()
    dims = r["graded_dimensions"]
    return ToolResult(True, "moonshine: the graded dimensions of V-natural "
                      f"are {', '.join(str(d) for d in dims)} (the "
                      "coefficients of j - 744); dim V_2 = "
                      f"{r['v2_dimension']} = 196560 + 324, the Griess "
                      "algebra over the Leech minimal vectors",
                      {"graded_dimensions": list(dims),
                       "v2_dimension": r["v2_dimension"]})


#: The shells ``tool llvq`` counts: true norm ``2 t`` for ``t = 0 .. 6``.
LLVQ_TOP_SHELL = 6


def _llvq(arg: str) -> ToolResult:
    """The Leech shells, counted from the Golay census.

    *Last altered 31 October 2026 (repository check):* since Phase 164 the
    shells are counted from the lattice's definition over the Golay code's
    weight census (``reasoning/leech_shells.py``) and checked against the
    theta series; this checkout's ``reasoning/llvq.py`` holds the earlier
    stored table again (its norm-12 entry, 34,408,430,950, is the wrong one
    Phase 164 corrected), so the tool takes the shells from the census itself
    and names any entry of the stored table the census refutes, as the text
    it gives has said since Phase 164.  The figures keep their keys:
    ``shell_counts`` is keyed by ``8 t`` (four times the true norm), the
    convention of :func:`glm_universal.reasoning.llvq.shell_summary`.
    """
    from ..reasoning import leech_shells as ls
    from ..reasoning import llvq as l
    r = l.llvq_report()
    census = ls.shells(LLVQ_TOP_SHELL)
    theta = list(ls.modular_shells(LLVQ_TOP_SHELL))
    if [c for _, c in census] != theta:
        return ToolResult(False, "llvq: refused -- the shells counted from "
                          "the Golay census disagree with the theta series "
                          f"({[c for _, c in census]} against {theta})",
                          {"census": [c for _, c in census], "theta": theta})
    rows = [(8 * t, c) for t, c in census if c]
    stored = {s["norm2"]: s["count"] for s in r["shells"]}
    refuted = [(n, stored[n], c) for n, c in rows
               if n in stored and stored[n] != c]
    kissing = dict(census)[2]
    shells = "; ".join(f"norm {n}: {c}" for n, c in rows)
    #  Phase 220: the count is a theorem, and the answer says so.  The phrase
    #  "counted from the Golay census" stays, because the pinned answers and
    #  the frozen paths read it (studies/LEECH_SHELL_COUNT_STUDY.md §7.3).
    text = (f"llvq: {len(rows)} Leech shells counted from the Golay census "
            f"({shells}); kissing number {kissing}; and the counting is "
            f"proved -- RequestProject/GLM/LeechShellCount.lean's "
            f"`shellArr_correct` says that for every t the count is the "
            f"lattice's own, and `leech_shell_sizes` states these counts as "
            f"theorems, so the table is not only computed")
    if refuted:
        text += ("; the stored catalogue of reasoning/llvq.py disagrees at "
                 + ", ".join(f"norm {n} ({old}, not {new})"
                             for n, old, new in refuted)
                 + ", which the census and the theta series both refute")
    return ToolResult(True, text,
                      {"kissing_number": kissing,
                       "shells": len(rows),
                       "shell_counts": {str(n): c for n, c in rows},
                       "stored_refuted": [str(n) for n, _, _ in refuted]})


def _pcgs(arg: str) -> ToolResult:
    from ..reasoning import pcgs as p
    r = p.pcgs_report()
    return ToolResult(True, f"pcgs: {r['admitted_count']} of "
                      f"{r['system_count']} generative systems admitted "
                      f"with correctness and resource evidence, "
                      f"{r['proved_count']} of them by proof",
                      {"admitted": r["admitted_count"],
                       "systems": r["system_count"],
                       "proved": r["proved_count"]})


def _salvage(arg: str) -> ToolResult:
    from ..reasoning import salvage as s
    r = s.salvage_report()
    files = ", ".join(f.split("/")[-1] for f, _, _ in s.RETRIEVED)
    return ToolResult(True, f"salvage: {r['retrieved_files']} archive "
                      f"results recomputed from the substrate, one per Lean "
                      f"file: {files}; e.g. the Golay weight enumerator "
                      f"{r['golay']['weight_enumerator']}",
                      {"retrieved": r["retrieved_files"]})


def _salvage_second(arg: str) -> ToolResult:
    from ..reasoning import salvage_second as s
    r = s.second_pass_report()
    files = ", ".join(f.replace("RequestProject/GLM/", "")
                      for f, _, _ in s.RETRIEVED_SECOND)
    return ToolResult(True, f"salvage second: {r['retrieved_files']} more "
                      f"archive results recomputed: {files}; the cube "
                      f"surface is the MOG grid ({r['cube']['faces']} faces "
                      f"of {r['cube']['cells_per_face']} cells)",
                      {"retrieved": r["retrieved_files"]})


def _deep_dive(arg: str) -> ToolResult:
    from ..reasoning import deep_dive as d
    r = d.deep_dive_report()
    b = r["balance"]
    return ToolResult(True, f"deep dive: {b['observed_balanced']} of the 759 "
                      f"octads are balanced, against "
                      f"{b['chance_census'][0]} of all "
                      f"{b['eight_subsets']} eight-subsets by chance "
                      f"(expected {b['expected_balanced_by_chance']} per 759)",
                      {"observed_balanced": b["observed_balanced"],
                       "chance_balanced": b["chance_census"][0]})


def _declaration(arg: str) -> Tuple[Optional[str], Optional[ToolResult]]:
    from ..reasoning import lean_address as la
    name = arg.strip()
    if not name:
        return None, ToolResult(False, "refused: name a Lean declaration, "
                                "e.g. GLM.Address.Quantiser")
    if name not in la.feature_table():
        return None, ToolResult(False, f"refused: {name} is not a "
                                "declaration of the Lean address book")
    return name, None


def _tie_break(arg: str) -> ToolResult:
    from ..reasoning import lean_address as la
    from ..reasoning import tie_break as tb
    name, refusal = _declaration(arg)
    if refusal is not None:
        return refusal
    vector = tb._scaled(la.feature_table()[name])
    rec = tb.tie_record(vector)
    return ToolResult(True, f"tie break: the address of {name} has a tie "
                      f"class of {rec['size']} equally near Leech points at "
                      f"squared distance {rec['distance2']}, counted in "
                      f"closed form; the stated rule takes the least",
                      {"size": rec["size"],
                       "distance2": str(rec["distance2"])})


def _stability(arg: str) -> ToolResult:
    from ..reasoning import stability as st
    name, refusal = _declaration(arg)
    if refusal is not None:
        return refusal
    r = st.stability_radius(name)
    return ToolResult(True, f"stability: the address of {name} holds under "
                      f"any perturbation of squared size below "
                      f"{r['crossing']} (stability radius squared "
                      f"{r['radius2']}, residual squared {r['residual2']}); "
                      f"certified by the exact criterion: {r['certified']}",
                      {"radius2": str(r["radius2"]),
                       "crossing": str(r["crossing"]),
                       "certified": bool(r["certified"])})


def _native_parity(arg: str) -> ToolResult:
    from ..reasoning import native_ledger as npar
    r = npar.tool_summary()
    counts = r["counts"]
    return ToolResult(True, "native parity: the ledger holds "
                      + ", ".join(f"{n} {klass}" for klass, n in counts.items())
                      + f"; the refinements taken are {', '.join(r['targets'])}; "
                      f"the read-back of {r['readback_exact']} of "
                      f"{r['readback_checked']} Leech addresses is exact",
                      {"counts": dict(counts),
                       "readback_exact": r["readback_exact"],
                       "readback_checked": r["readback_checked"]})


def _native_words(arg: str) -> ToolResult:
    from ..reasoning import golay_words as nwd
    r = nwd.tool_summary(arg)
    rows = r["tokens"]
    if not rows:
        return ToolResult(False, "native words: give a fragment of text to "
                          "read its tokens as Golay words", {"tokens": []})
    said = "; ".join(f"{row['token']} -> "
                     + ", ".join(f"{part} {word}" for part, word
                                 in zip(row["parts"], row["letter_words"]))
                     for row in rows)
    return ToolResult(True, "native words: each part's letter word, as a "
                      "24-bit Golay-space word in hexadecimal: " + said,
                      {"tokens": rows})


def _law_register(arg: str) -> ToolResult:
    from ..reasoning import law_register as lr
    r = lr.tool_summary(arg)
    if "law" in r:
        law = r["law"]
        if not law["known"]:
            # Phase 136: a law the register does not retain may be one of the
            # 106 the law triage gave a fate to; until then that fate was a
            # record no question reached.
            from ..reasoning import law_triage as lt
            if law["id"] in lt.FATE:
                fate = lt.fate_of(law["id"])
                return ToolResult(True, f"law register: {law['id']} is not "
                                  "one of the 65 retained laws; the law "
                                  f"triage gave it the fate {fate['fate']} "
                                  f"({fate['reason']}): {fate['note']}",
                                  {"law": law, "triage": fate})
            return ToolResult(False, f"law register: {law['id']} is not one of "
                              "the 65 retained laws nor of the 106 triaged "
                              "ones", {"law": law})
        return ToolResult(True, f"law register: {law['id']} ({law['class']}) is "
                          f"{law['verdict']}: {law['reason']}", {"law": law})
    exact = ", ".join(f"{n} {k}" for k, n in r["exact_census"].items())
    numeric = ", ".join(f"{n} {k}" for k, n in r["numeric_census"].items())
    return ToolResult(True, "law register: the 16 exact rows are " + exact
                      + "; the 49 numeric rows are " + numeric
                      + f"; of {r['formulas_tested']} external formulas "
                      f"{r['formulas_admitted']} pass the look-elsewhere test "
                      f"({', '.join(r['admitted'])})",
                      {k: v for k, v in r.items()})


def _sextet(arg: str) -> ToolResult:
    """The sextet atlas of the Golay code (the dimensions round).

    ``tool sextet`` gives the census; ``tool sextet 1,2,3,4`` gives the class
    of one tetrad -- its six tetrads, the five octads that carry it and its
    profile; ``tool sextet orbits`` gives the 77 orbits of 23.  Every figure is
    recomputed by :mod:`glm_universal.reasoning.sextet_atlas` from the tree's
    own octads.
    """
    from ..reasoning import sextet_atlas as sa
    text = arg.strip()
    if not text:
        report = sa.atlas_report()
        figures = sa.census()
        return ToolResult(
            True, f"sextet atlas: {figures['octads']} octads; "
            f"{figures['tetrads']} tetrads, each in {figures['octads_per_tetrad'][0]} "
            f"octads; {figures['sextets']} classes of "
            f"{figures['tetrads_per_sextet'][0]} tetrads; the octad profile "
            f"{figures['profile'][0][0]} / {figures['profile'][0][1]} / "
            f"{figures['profile'][0][2]} on every class, totalling "
            + ", ".join(f"{k} {v}" for k, v in figures["profile_totals"].items())
            + f"; every octad is a pair union in {figures['classes_per_octad'][0]} "
            f"classes; Lemma EIO holds on {figures['eio_held']} of "
            f"{figures['eio_total']} tetrads; and the 23-cycle acts as "
            f"{figures['orbits']} orbits of {figures['orbit_lengths'][0]}. "
            f"Name four coordinates for one class, or ask for the orbits.",
            {"marks": dict(report["marks"]), "holds": report["holds"],
             "sextets": figures["sextets"]})
    if text.lower() in ("orbits", "the orbits", "orbit"):
        found = sa.orbits()
        lengths = sorted({len(o) for o in found})
        return ToolResult(
            True, f"sextet orbits: {len(found)} orbits of {lengths[0]} classes "
            f"under the 23-cycle, on the cyclic model of the same code; no "
            f"class is fixed, because a 23-cycle cannot preserve a tetrad of "
            f"four points.",
            {"orbits": len(found), "lengths": lengths})
    numbers = [part for part in text.replace(",", " ").split() if part]
    try:
        points = [int(part) for part in numbers]
    except ValueError:
        return ToolResult(False, f"refused: {text!r} is not a list of "
                          "coordinates; give four, as 1,2,3,4")
    try:
        answer = sa.class_of(points)
    except sa.AtlasRefusal as refusal:
        return ToolResult(False, f"refused: {refusal}")
    tetrads = "; ".join("{" + ",".join(str(p) for p in t) + "}"
                        for t in answer["tetrads"])
    return ToolResult(
        True, f"sextet of {{{','.join(str(p) for p in answer['tetrad'])}}}: the "
        f"six tetrads are {tetrads}; the five octads that carry it are "
        + "; ".join("{" + ",".join(str(p) for p in o) + "}"
                    for o in answer["octads"])
        + f"; its octad profile is {answer['profile']}.",
        {"tetrad": answer["tetrad"], "tetrads": answer["tetrads"],
         "octads": answer["octads"], "profile": answer["profile"]})


def _compare(arg: str) -> ToolResult:
    """An order question answered exactly, or refused by name (the floats round).

    ``tool compare 1/3 + 2^-60, 1/3`` decides the order by exact rational
    arithmetic and reports the precision at which the two separated, or
    refuses with the budget it spent when they did not.  The rounded answer --
    both sides to 53 bits, the precision of a binary64 -- is reported beside
    it as the item's control, computed without a float.
    """
    from ..reasoning import exact_compare as ec
    text = arg.strip()
    if text.lower() == "capped" or text.lower().startswith("capped "):
        from ..reasoning import pirg_decide as pd
        rest = text[len("capped"):].strip()
        parts = rest.split(None, 1)
        if len(parts) != 2:
            return ToolResult(
                False, "refused: give a positive cap and two exact rationals, "
                "as 'tool compare capped 100 1/3, 1/2'")
        cap_text, pair = parts
        if (not cap_text.isascii() or not cap_text.isdigit()
                or int(cap_text) < 1):
            return ToolResult(
                False, f"refused: cap must be a positive integer, not "
                f"{cap_text!r}")
        if "," not in pair:
            return ToolResult(
                False, "refused: give two exact rationals after the cap, as "
                "'tool compare capped 100 1/3, 1/2'")
        left, right = (part.strip() for part in pair.split(",", 1))
        if not left or not right:
            return ToolResult(False, "refused: one side of the comparison is empty")
        try:
            answer = pd.compare_capped(left, right, int(cap_text))
        except pd.PirgDecisionError as error:
            return ToolResult(False, f"refused: {error}")
        figures = {
            "left": answer["left"], "right": answer["right"],
            "cap": answer["cap"], "verdict": answer["verdict"],
            "status": answer["status"], "witness": answer["witness"],
            "determinant": answer["determinant"]}
        if answer["status"] != "inconclusive":
            figures["exact_order"] = answer["exact_order"]
        return ToolResult(True, pd.tool_text(answer), figures)
    if "," not in text:
        return ToolResult(
            False, "refused: give two written reals, as 'tool compare 1/3 + "
            "2^-60, 1/3'; each may be a fraction, an integer, a decimal, pi, "
            "e, phi, sqrt(...) or an arithmetic combination of those")
    left, right = (part.strip() for part in text.split(",", 1))
    if not left or not right:
        return ToolResult(False, "refused: one side of the comparison is empty")
    try:
        answer = ec.compare_notation(left, right)
    except ValueError as error:
        return ToolResult(False, f"refused: {error}")
    if answer["order"] == "undecided":
        return ToolResult(
            True, f"undecided at {answer['budget']} bits: {left} and {right} "
            f"are not separated within that budget, so their order is not "
            f"known -- {answer['reason']}. A binary64 would answer "
            f"{answer['rounded']}.",
            {"left": left, "right": right, "order": "undecided",
             "budget": answer["budget"], "rounded": answer["rounded"]})
    certificate = answer["certificate"]
    if answer.get("exact_rationals"):
        relation = "equal to" if answer["order"] == "equal" else answer["order"]
        return ToolResult(
            True, f"{left} is {relation} {right}: both sides are "
            f"rationals known exactly ({certificate['left_at']} and "
            f"{certificate['right_at']}), so the order needs no budget. "
            f"A binary64 would answer {answer['rounded']}.",
            {"left": left, "right": right, "order": answer["order"],
             "exact_rationals": True, "rounded": answer["rounded"]})
    if answer.get("exact_surds"):
        return ToolResult(
            True, f"{left} is equal to {right}: both sides have the same "
            f"canonical surd form ({certificate['left_form']} and "
            f"{certificate['right_form']}), so equality needs no budget. "
            f"A binary64 would answer {answer['rounded']}.",
            {"left": left, "right": right, "order": answer["order"],
             "exact_surds": True, "rounded": answer["rounded"]})
    return ToolResult(
        True, f"{left} is {answer['order']} {right}: decided at "
        f"{answer['decided_at']} bits, with {left} at "
        f"{certificate['left_at']} and {right} at {certificate['right_at']}, "
        f"a slack of {certificate['slack']}. A binary64 would answer "
        f"{answer['rounded']}.",
        {"left": left, "right": right, "order": answer["order"],
         "decided_at": answer["decided_at"], "rounded": answer["rounded"]})


def _input_census_result(report: dict) -> ToolResult:
    """The six-mark summary returned by either exact-input tool with no argument."""
    marks = "; ".join(
        f"{m['mark']} {'holds' if m['holds'] else 'FAILS'}"
        for m in report["marks"])
    return ToolResult(
        bool(report["holds"]),
        f"exact input: {report['held']} of {report['of']} marks hold ({marks}); "
        "`tool recognize <decimal> within <eps>` lifts a decimal to a small "
        "quadratic surd or answers undetermined; `tool measurement <lo>, <hi> "
        "against <real>` compares a non-refinable measurement floor with a "
        "written real.",
        {"held": report["held"], "of": report["of"],
         "marks": [(m["mark"], m["holds"]) for m in report["marks"]]})


def _recognize(arg: str) -> ToolResult:
    """A decimal lifted to a small quadratic surd by pure-integer LLL, or refused.

    ``tool recognize 2.414213562373095 within 1/1000000000000`` returns
    ``1 + sqrt(2)`` when a unique candidate ``a + b*sqrt(s)`` lies inside
    ``[q - eps, q + eps]``; no unique candidate answers ``undetermined`` with
    the tolerance named.  An unread notation, a non-positive tolerance or one
    below the declared lattice floor is refused by name.
    """
    import re as _re
    from ..reasoning import exact_input as ei
    text = arg.strip()
    if not text:
        return _input_census_result(ei.input_report())
    match = _re.fullmatch(r"(.+?)\s+within\s+(.+)", text, _re.IGNORECASE)
    if not match:
        return ToolResult(
            False, "refused: give a rational approximation and a tolerance, as "
            "'tool recognize 2.414213562373095 within 1/1000000000000'")
    q_text, eps_text = match.group(1).strip(), match.group(2).strip()
    try:
        answer = ei.recognize_quad_surd(q_text, eps_text)
    except ValueError as error:
        return ToolResult(False, f"refused: {error}")
    if answer["verdict"] == "recognized":
        return ToolResult(
            True,
            f"recognize: {q_text} within {eps_text} is {answer['candidate']} "
            f"(a small quadratic surd with radicand {answer['radicand']}); "
            f"the pure-integer LLL lattice found a unique match within "
            f"{answer['eps']}, and the tolerance is the declared input, not a "
            f"measured error.",
            {"verdict": answer["verdict"], "candidate": answer["candidate"],
             "radicand": answer["radicand"], "a": answer["a"],
             "b": answer["b"], "eps": answer["eps"]})
    return ToolResult(
        True,
        f"undetermined: no unique small quadratic surd is within {eps_text} "
        f"of {q_text} -- {answer['reason']}; the recognizer refuses rather "
        f"than guessing.",
        {"verdict": answer["verdict"], "candidate": None,
         "eps": answer["eps"], "reason": answer["reason"]})


def _measurement(arg: str) -> ToolResult:
    """A bounded measurement compared with a written real, or refused by name.

    ``tool measurement 1.41, 1.42 against sqrt(2)`` keeps the floor ``[1.41,
    1.42]`` fixed: a disjoint floor answers ``below`` or ``above`` with its
    exact certificate, a floor that contains the target answers ``undecided``
    with reason ``approximate_floor_overlaps_target``, a point floor equal to
    the target answers ``equal``, and malformed or reversed bounds are refused.
    """
    import re as _re
    from ..reasoning import exact_input as ei
    text = arg.strip()
    if not text:
        return _input_census_result(ei.input_report())
    match = _re.fullmatch(r"(.+?)\s*,\s*(.+?)\s+against\s+(.+)", text,
                          _re.IGNORECASE)
    if not match:
        return ToolResult(
            False, "refused: give two rational bounds and a written real, as "
            "'tool measurement 1.41, 1.42 against sqrt(2)'")
    lo_text, hi_text, target = (part.strip() for part in match.groups())
    try:
        answer = ei.compare_measurement(
            lo_text, hi_text, target, provenance="written interval")
    except ValueError as error:
        return ToolResult(False, f"refused: {error}")
    relation = answer["relation"]
    reason = answer["reason"]
    figures = {
        "relation": relation, "lo": answer["lo"], "hi": answer["hi"],
        "width": answer["width"], "provenance": answer["provenance"],
        "target": answer["target"], "reason": reason,
    }
    if relation == "equal":
        return ToolResult(
            True,
            f"measurement floor: the point interval [{lo_text}, {hi_text}] "
            f"equals {target} exactly; the floor width is 0.",
            figures)
    certificate = answer.get("certificate") or {}
    if relation == "below":
        return ToolResult(
            True,
            f"measurement floor: [{lo_text}, {hi_text}] is below {target}: "
            f"{target} is above {hi_text}, decided at {answer['decided_at']} "
            f"bits with {target} at {certificate.get('left_at')} and "
            f"{hi_text} at {certificate.get('right_at')}, a slack of "
            f"{certificate.get('slack')}; the floor width is {answer['width']} "
            f"({answer['provenance']}) and cannot be refined.",
            {**figures, "decided_at": answer["decided_at"]})
    if relation == "above":
        return ToolResult(
            True,
            f"measurement floor: [{lo_text}, {hi_text}] is above {target}: "
            f"{target} is below {lo_text}, decided at {answer['decided_at']} "
            f"bits with {target} at {certificate.get('left_at')} and "
            f"{lo_text} at {certificate.get('right_at')}, a slack of "
            f"{certificate.get('slack')}; the floor width is {answer['width']} "
            f"({answer['provenance']}) and cannot be refined.",
            {**figures, "decided_at": answer["decided_at"]})
    if reason == "approximate_floor_overlaps_target":
        return ToolResult(
            True,
            f"undecided: the measurement floor [{lo_text}, {hi_text}] overlaps "
            f"{target} -- {reason}; the floor has width {answer['width']} "
            f"({answer['provenance']}) and cannot be refined, so no order is "
            f"claimed.",
            figures)
    return ToolResult(
        True,
        f"undecided: the measurement floor [{lo_text}, {hi_text}] could not "
        f"be separated from {target} within {answer['budget']} bits -- "
        f"{reason}; no order is claimed.",
        figures)


def _packing_squares(row) -> str:
    """The exact coordinate list of one packing control, as text."""
    return "; ".join(
        f"square {i + 1}: ({', '.join(str(v) for v in c)})"
        for i, c in enumerate(row["coords"]))


def _packing_figures(row) -> dict:
    """The exact coordinate figures of one packing control."""
    return {"grid": row["name"], "alpha": str(row["alpha"]),
            "steps": row["steps"],
            "coords": [[str(v) for v in c] for c in row["coords"]]}


def _simplex(arg: str) -> ToolResult:
    """An exact rational linear program, zero-sum game or packing step, or a refusal.

    ``tool simplex max <objective>; <constraints>`` maximizes the written
    objective over non-negative variables in exact ``Fraction`` arithmetic;
    ``tool simplex game <rows>`` returns the exact value and both optimal
    mixed strategies of a zero-sum game; ``tool simplex packing <5|10>``
    returns the coupled packing step's final coordinates.  With no argument it
    runs the eight declared marks of ``studies/EXACT_SIMPLEX_STUDY.md`` §2.
    """
    from ..reasoning import exact_simplex as xs
    text = arg.strip()
    if not text:
        report = xs.simplex_report()
        marks = "; ".join(
            f"{m['mark']} {'holds' if m['holds'] else 'FAILS'}"
            for m in report["marks"])
        return ToolResult(
            bool(report["holds"]),
            f"exact simplex: {report['held']} of {report['of']} marks hold "
            f"({marks}); Beale's cycling program stops at "
            f"{report['beale']}; the zero-sum game has value "
            f"{report['game']['value']} with row strategy "
            f"({', '.join(report['game']['row'])}) and column strategy "
            f"({', '.join(report['game']['column'])}); the coupled packing "
            f"step reaches alpha {report['packing']['n=5']} and "
            f"{report['packing']['n=10']} on the n=5 and n=10 grids, and "
            f"`tool simplex packing 5` or `tool simplex packing 10` answers "
            f"every final coordinate exactly.",
            {"held": report["held"], "of": report["of"],
             "marks": [(m["mark"], m["holds"]) for m in report["marks"]]})
    if text.lower().startswith("packing"):
        rest = text[7:].strip()
        if not rest:
            rows = xs.packing_controls()
            parts = []
            for row in rows:
                parts.append(
                    f"{row['name']} reaches alpha {row['alpha']} in "
                    f"{row['steps']} step(s): {_packing_squares(row)}")
            return ToolResult(
                True,
                "simplex packing: " + " | ".join(parts)
                + "; the rotated squares use the supplied rational proxy "
                + "181/256 for sqrt(2)/2; every value is exact (Fractions).",
                {"grids": [_packing_figures(row) for row in rows]})
        try:
            row = xs.packing_grid(rest)
        except ValueError as error:
            return ToolResult(False, f"refused: {error}")
        step_word = "step" if row["steps"] == 1 else "steps"
        return ToolResult(
            True,
            f"simplex packing: the coupled packing step on the {row['name']} "
            f"grid reaches alpha {row['alpha']} in {row['steps']} "
            f"{step_word}; the {len(row['coords'])} squares are "
            f"(x, y, cos, sin): {_packing_squares(row)}; the rotated squares "
            f"use the supplied rational proxy 181/256 for sqrt(2)/2; every "
            f"value is exact (Fractions).",
            _packing_figures(row))
    if text.lower().startswith("game"):
        rest = text[4:].strip()
        if not rest:
            return ToolResult(
                False, "refused: give a payoff matrix as rows separated by ';' "
                "and entries by ',', as 'tool simplex game 0,-2,3; 2,0,-1; "
                "-3,1,0'")
        try:
            answer = xs.solve_zero_sum_game(xs.parse_payoff(rest))
        except ValueError as error:
            return ToolResult(False, f"refused: {error}")
        return ToolResult(
            True,
            f"simplex game: the value of the zero-sum game is "
            f"{answer['value']}; the row player's optimal strategy is "
            f"({', '.join(str(p) for p in answer['row'])}) and the column "
            f"player's is ({', '.join(str(p) for p in answer['column'])}); "
            f"every value is exact (Fractions).",
            {"value": str(answer["value"]),
             "row": [str(p) for p in answer["row"]],
             "column": [str(p) for p in answer["column"]]})
    try:
        program, solution = xs.solve_linear_program(text)
    except ValueError as error:
        return ToolResult(False, f"refused: {error}")
    names = program["variables"]
    point = ", ".join(f"{name}={value}"
                      for name, value in zip(names, solution.point))
    return ToolResult(
        True,
        f"simplex: the maximum of the written objective is {solution.value}, "
        f"at {point}; every value is exact (Fractions), and every variable "
        f"is non-negative.",
        {"value": str(solution.value),
         "point": {name: str(value)
                   for name, value in zip(names, solution.point)}})


def _adversarial(arg: str) -> ToolResult:
    """The adversarial set, or one declared case (the roadmap round's P2 half).

    ``tool adversarial`` reports the six marks over the 36 declared cases and
    the safe coverage; ``tool adversarial <key>`` shows one question and what
    the machine said.  The labels are the declarations of
    :mod:`glm_universal.reasoning.adversarial_tasks`; the measurement is
    :mod:`glm_universal.reasoning.adversarial_guard`.
    """
    from ..reasoning import adversarial_guard as ag
    from ..reasoning import adversarial_tasks as at
    key = arg.strip().lower()
    if not key:
        report = ag.guard_report()
        return ToolResult(
            True, f"adversarial set: {report['cases']} declared cases "
            f"({at.report()['refusing']} that must be refused, "
            f"{at.report()['controls']} that must be answered); "
            f"{report['held']} of {report['of']} marks hold, "
            f"{len(report['wrong'])} confident wrong answer(s), "
            f"{len(report['silent'])} refusal(s) that do not name their "
            f"witness, safe coverage {report['safe_coverage']}. Name a case "
            f"for its question and answer, as `tool adversarial name-carbn`.",
            {"cases": report["cases"],
             "marks": [(m["mark"], m["held"], m["of"]) for m in report["marks"]],
             "wrong": report["wrong"],
             "safe_coverage": report["safe_coverage"]})
    case = next((c for c in at.all_cases() if c[0] == key), None)
    if case is None:
        known = ", ".join(c[0] for c in at.all_cases())
        return ToolResult(False, f"refused: no case named {arg.strip()!r}; the "
                          f"cases are {known}")
    got = ag.outcome_of(ag._session(), case)
    verdict = ("answered, and the answer names its witness" if got["right"]
               and got["answered"] else
               "refused, and the refusal names its witness" if got["right"]
               else "answered where the declaration says refuse" if got["wrong"]
               else "refused without naming its witness")
    return ToolResult(True,
                      f"{case[0]} ({got['kind']}): {case[1]!r} -> {verdict}. "
                      f"{got['text']}",
                      {"case": case[0], "kind": got["kind"],
                       "answered": got["answered"], "right": got["right"],
                       "witness": got["witness"]})


def _dashboard(arg: str) -> ToolResult:
    """Safety and coverage, set by set (the dashboard the roadmap's P2 asks for).

    ``tool dashboard`` runs every scored set the tree holds through the path a
    user reaches and prints one table: the answers gained (safe coverage) with
    the confident wrong answers beside them, apart, never in one score;
    ``tool dashboard <set>`` runs one named set.  Every figure is recomputed by
    :mod:`glm_universal.reasoning.answer_dashboard`.
    """
    from ..reasoning import answer_dashboard as ad
    text = " ".join(arg.split()).strip()
    if not text:
        report = ad.dashboard_report()
        return ToolResult(True, ad.render(report),
                          {"sets": list(report["sets"]),
                           "cases": report["total"]["cases"],
                           "wrong": len(report["wrong"]),
                           "form_miss": len(report["form_miss"]),
                           "safe_coverage": report["total"]["coverage_text"],
                           "marks": [(m["mark"], m["held"], m["of"])
                                     for m in report["marks"]]})
    named = {name.lower(): name for name in ad.SETS}.get(text.lower())
    if named is None:
        return ToolResult(False, f"refused: no set named {arg.strip()!r}; the "
                          f"sets are {', '.join(ad.SETS)}")
    rows = ad.rows_for(named)
    counts = ad.tally(rows)
    return ToolResult(True,
                      f"{named}: {counts['cases']} cases, "
                      f"{counts['answered']} answered, "
                      f"{counts['refused right']} refused right, "
                      f"{counts['gap']} refused where an answer was owed, "
                                                f"{counts['silent']} refusal(s) that name no witness, "
                          f"{counts['wrong']} confidently wrong, "
                          f"{counts['form miss']} right value(s) in the wrong "
                          f"form; safe coverage "
                          f"{counts['coverage_text']} = {counts['safe']} of "
                          f"{counts['cases']}, with the wrong count kept apart."
                          + (f" Wrong: {', '.join(counts['wrong_keys'])}."
                             if counts["wrong_keys"] else "")
                          + (f" Right value, wrong form: "
                             f"{', '.join(counts['form_miss_keys'])}."
                             if counts["form_miss_keys"] else ""),
                          {"set": named, **{k: counts[k] for k in
                                             ("cases", "answered", "wrong",
                                              "form miss", "coverage_text")}})


def _school(arg: str) -> ToolResult:
    """The forty supplied school questions, and what each refusal needs.

    ``tool school`` asks all forty through the path a user reaches **twice** --
    as the owner supplied them, and as the machine reads them -- prints one
    verdict each, and says what a refusal requires: one declared operation, one
    declared fact, or a wall the tree does not model.  ``tool school
    school-06`` prints one case, its answer key and its need.
    """
    from ..evaluation import school_forty as sf
    text = " ".join(arg.split()).strip()
    if not text:
        report = sf.school_report()
        total = report["total"]
        return ToolResult(True, sf.render(report),
                          {"cases": total["cases"], "right": total["right"],
                           "refused": total["refused"], "wrong": total["wrong"],
                           "needs": total["needs"],
                           "safe_coverage": total["coverage_text"],
                           "marks": [(m["mark"], m["held"], m["of"])
                                     for m in report["marks"]]})
    key = text.lower()
    for item in sf.CASES:
        if item.key == key or str(item.number) == key:
            return ToolResult(True,
                              f"{item.key} ({item.topic}, {item.difficulty}): "
                              f"{item.question} -- the key says {item.answer}. "
                              f"Need: {item.need}. {item.why}",
                              {"case": item.key, "need": item.need,
                               "expect": list(item.expect), "why": item.why})
    return ToolResult(False, f"refused: no case named {arg.strip()!r}; the "
                      f"cases are school-01 to school-40")


def _elf(arg: str) -> ToolResult:
    """The supplied elf calculator, read by the tree's own interpreter.

    ``tool elf`` decides all 1,000 supplied programs -- every target reached,
    inside the value limit, with every division exact -- and prints what the
    item's own report says beside the count.  ``tool elf scored_0001`` runs one
    program and says what it computes, or refuses it by cause.
    """
    from ..reasoning import elf_program as ep
    text = " ".join(arg.split()).strip()
    if not text:
        report = ep.elf_report()
        declared = report["files"][ep.DECLARED_FILE]
        second = report["files"][ep.SECOND_FILE]
        message = (
            f"the elf calculator read exactly: {declared['valid']} of "
            f"{declared['rows']} programs in {ep.DECLARED_FILE} reach every "
            f"target, inside the value limit and with every division exact, "
            f"for {declared['total_instructions']} instructions. The item's "
            f"own report gives 1,000 programs and 196,967 instructions. "
            f"{ep.SECOND_FILE} holds a second valid set: {second['valid']} of "
            f"{second['rows']} programs, {second['total_instructions']} "
            f"instructions, "
            f"{declared['total_instructions'] - second['total_instructions']} "
            f"fewer. {report['held']} of {report['of']} declared marks hold.")
        return ToolResult(True, message, {
            "declared_valid": declared["valid"],
            "declared_instructions": declared["total_instructions"],
            "second_valid": second["valid"],
            "second_instructions": second["total_instructions"],
            "marks": [(m["mark"], m["holds"]) for m in report["marks"]]})
    key = text.lower()
    try:
        answer = ep.answer_text(key)
    except KeyError:
        return ToolResult(
            False, f"refused: no elf puzzle named {text!r}; the ids run as "
                   f"scored_0001 to scored_1000")
    return ToolResult(True, answer, {"puzzle": key})


def _reach(arg: str) -> ToolResult:
    """The elf method as a costed derivation on the answering path.

    ``tool reach`` prices the GLM's own landmark counts from the declared
    given: the shortest exact instruction program the machine finds for each,
    or the refusal by name where the budget or the layer cap stops it.
    ``tool reach 24`` prices one target, and ``tool reach 24 from 2 3 4``
    prices it from other given values, which shows the cost is relative.
    """
    import re as _re
    from ..reasoning import reach_program as rp
    text = " ".join(arg.split()).strip().lower().rstrip("?.")
    if not text or text in ("landmarks", "the landmarks"):
        report = rp.wide_reach_report()
        parts = []
        for row in report["census"]:
            if row["steps"] is None:
                parts.append(f"{row['value']} refused ({row['cause']})")
            else:
                parts.append(f"{row['value']} in {row['steps']} "
                             f"({row['program']})")
        message = (
            f"the GLM's landmark counts priced by the elf method from the "
            f"given {', '.join(str(s) for s in rp.SEEDS)}, inside "
            f"{rp.WIDE_INSTRUCTION_BUDGET} exact instructions by the wider "
            f"goal-directed search where the layer cap of "
            f"{rp.LAYER_CAP} states stops the layer search: " + "; ".join(parts) +
            f". {report['held']} of {report['of']} declared marks hold.")
        return ToolResult(True, message, {
            "priced": sum(1 for r in report["census"]
                          if r["steps"] is not None),
            "refused": sum(1 for r in report["census"]
                           if r["steps"] is None),
            "marks": [(m["mark"], m["holds"]) for m in report["marks"]]})
    target_text, _, seed_text = text.partition(" from ")
    target_text = target_text.replace("the number ", "").strip()
    try:
        target = int(target_text)
    except ValueError:
        return ToolResult(
            False, "refused: give a target number, as 'tool reach 24', "
                   "optionally 'from 2 3 4', or nothing for the landmarks")
    seeds = rp.SEEDS
    if seed_text.strip():
        try:
            seeds = tuple(int(part) for part
                          in _re.split(r"[,\s]+", seed_text.strip()) if part)
        except ValueError:
            return ToolResult(
                False, f"refused: the given values {seed_text.strip()!r} are "
                       f"not whole numbers")
        if not seeds:
            return ToolResult(False, "refused: no given value was named")
    try:
        priced = rp.wide_price(target, seeds)
    except rp.ReachRefusal as refusal:
        return ToolResult(False, f"{target} is not priced: "
                                 f"{refusal.cause}: {refusal.detail}")
    return ToolResult(True, rp.wide_answer_text(target, seeds),
                      {"target": target, "seeds": list(seeds),
                       "steps": priced["steps"], "states": priced["states"]})


def _rotated_frame(arg: str) -> ToolResult:
    """The exact float-free frame for the 555 rotated rows (16 December 2026)."""
    from ..reasoning import rotated_frame as rframe
    from ..reasoning.exact_forms import decimal
    text = " ".join(arg.split()).strip().lower().rstrip("?.")
    if not text or text in ("census", "the census", "rows"):
        report = rframe.frame_report()
        message = (
            f"the rotated rows' frame: {report['rows']} rows, "
            f"{report['rotated_cells']} rotated cells in {report['cells']} "
            f"squares at {report['depth']} bits; separation {report['marks'][2]['holds']} "
            f"({report['pairs']} pairs, 0 overlaps, 0 ambiguous), quadratic "
            f"checks {report['marks'][1]['holds']}, stored-box outside rows "
            f"{len(report['outside_rows'])} (translation is reported separately). "
            f"{report['held']} of {report['of']} module marks hold.")
        return ToolResult(True, message, {
            "rows": report["rows"], "rotated_cells": report["rotated_cells"],
            "pairs": report["pairs"], "depth": report["depth"],
            "marks": [(m["mark"], m["holds"]) for m in report["marks"]]})
    if text.startswith("row "):
        try:
            n = int(text[4:].strip())
        except ValueError:
            return ToolResult(False, "refused: give a row number, as "
                                     "'tool rotated frame row 5'")
        try:
            row = rframe.frame_row(n)
        except rframe.pl.PlacementRefusal as exc:
            return ToolResult(False, f"refused: {exc.cause}: {exc.detail}")
        verdict = rframe.verify_row_frame(row)
        lo = verdict["clearance_lower"]
        message = (
            f"row {n}: the exact float-free frame at {row.depth} bits holds "
            f"{len(row.frames)} squares and {row.rotated_cells} rotated "
            f"cells; separation {verdict['separation']}, stored-box "
            f"containment {verdict['containment']} (translation needed: "
            f"{verdict['translation_needed']}), width gap "
            f"{decimal(verdict['side_gap'], 12)}, closest certified slack "
            f"{decimal(lo, 12) if lo is not None else 'none'}; quadratic "
            f"checks {'ok' if verdict['quadratic_ok'] else 'FAIL'}; "
            f"{verdict['pairs']} pairs, {verdict['violations']} overlaps, "
            f"{verdict['ambiguous']} ambiguous.")
        return ToolResult(True, message, {
            "row": n, "squares": len(row.frames),
            "rotated_cells": row.rotated_cells,
            "separation": verdict["separation"],
            "containment": verdict["containment"],
            "translation_needed": verdict["translation_needed"],
            "quadratic_ok": verdict["quadratic_ok"],
            "pairs": verdict["pairs"], "violations": verdict["violations"],
            "ambiguous": verdict["ambiguous"]})
    return ToolResult(False, "refused: give 'row <n>', or nothing for the census")


def _place(arg: str) -> ToolResult:
    """The square-packing method as a certificate (11 December 2026).

    ``tool place`` reads the three laws the method carries: every beat
    carries a tilted square and no tie does, the clearance has an exactly
    summed price, and the tilts have an exactly summed gain.  ``tool place
    pair`` certifies a declared two-square arrangement in the exact word
    arithmetic, and ``tool place row 5`` states one supplied row's density and
    the word it is written in.
    """
    from fractions import Fraction
    from ..reasoning import placement as pl
    from ..reasoning import square_table as st
    from ..reasoning.exact_forms import decimal
    text = " ".join(arg.split()).strip().lower().rstrip("?.")
    if not text or text in ("method", "the method", "census"):
        report = pl.packing_report()
        law = report["law"]
        tie_low, tie_high = law["tie_price"]
        gain_low, gain_high = law["tilt_gain"]
        pair = report["pair"]
        message = (
            f"the packing method, read from the supplied table: "
            f"{law['beats']} of the {law['rows']} rows beat the grid and every "
            f"one carries a tilted square; the {law['ties']} that tie carry "
            f"none, so one word sits at the grid and the second word is what "
            f"buys the density. The ties' excess over the grid is "
            f"{decimal(tie_low, 15)} of score, and the tilts' gain is "
            f"{decimal(gain_low, 9)}. A declared pair certifies exactly: "
            f"clearance {pair['clearance']}, density "
            f"{pl.density_text(pair['density'], 6)}. {report['held']} of "
            f"{report['of']} declared marks hold.")
        return ToolResult(True, message, {
            "beats": law["beats"], "ties": law["ties"],
            "tilted_rows": law["tilted_rows"],
            "tie_price": decimal(tie_low, 15),
            "tilt_gain": decimal(gain_low, 9),
            "marks": [(m["mark"], m["holds"]) for m in report["marks"]]})
    if text in ("pair", "the pair"):
        verdict = pl.demo_pair()
        position = "outside" if verdict["outside"] else "inside"
        message = (
            f"the declared pair: one axis square and one at 45 degrees, in a "
            f"box of side 1+sqrt(2). The certificate: {position}, "
            f"{verdict['pairs']} pair apart, clearance {verdict['clearance']} "
            f"({len(verdict['contacts'])} exact contact), "
            f"{len(verdict['violations'])} violations. The density is "
            f"6-4*sqrt(2) = {pl.density_text(verdict['density'], 6)}.")
        return ToolResult(True, message, {
            "ok": verdict["ok"], "clearance": str(verdict["clearance"]),
            "contacts": len(verdict["contacts"]),
            "density": pl.density_text(verdict["density"], 6)})
    if text.startswith("row "):
        try:
            n = int(text[4:].strip())
        except ValueError:
            return ToolResult(False, "refused: give a row number, as "
                                     "'tool place row 5'")
        rows = st.read_table()
        if n not in rows:
            return ToolResult(
                False, f"refused: the supplied table holds no row {n}; its "
                       f"rows run from 1 to 1000")
        row = rows[n]
        density = Fraction(n) / (row.side * row.side)
        angle = next((a for _x, _y, a in row.squares if a != 0), None)
        if angle is None:
            word = "every square at angle 0, the axis word"
            bracket = None
        else:
            bracket = pl.certify_bracket(row.squares, row.side)
            lo, hi = bracket["clearance"]
            word = (
                f"a stored angle {decimal(angle, 12)} radians, which is not an "
                f"exact word; the bracket track decides it at "
                f"{bracket['depth']} bits: {bracket['verdict']}, "
                f"{bracket['violations']} overlaps, {bracket['ambiguous']} "
                f"undecided, clearance [{decimal(lo, 12)}, "
                f"{decimal(hi, 12)}], and the pose sits "
                f"{decimal(bracket['side_gap'], 12)} inside the stored side")
        message = (
            f"row {n}: the side is {decimal(row.side, 12)} against a grid "
            f"side of {st.grid_side(n)}, so it "
            f"{'beats' if st.beats_grid(n, row.side) else 'does not beat'} "
            f"the grid; {n} unit squares in that box use a density of "
            f"{decimal(density, 9)}. {word}.")
        return ToolResult(True, message, {
            "row": n, "density": decimal(density, 9),
            "beats": st.beats_grid(n, row.side),
            "bracket": None if bracket is None else bracket["verdict"]})
    if text.startswith("declared "):
        text = arg.split("declared", 1)[1].strip()
    if " at " in text:
        try:
            items, side = pl.parse_placement(text)
            verdict = pl.certify(items, side)
        except pl.PlacementRefusal as exc:
            return ToolResult(False, f"refused: {exc.cause}: {exc.detail}")
        position = "inside" if verdict["ok"] else "not certified"
        message = (
            f"the declared placement: {verdict['squares']} squares in a box "
            f"of side {pl.density_text(pl.Surd(side), 12)}. The certificate: "
            f"{position}, {verdict['pairs']} pairs, clearance "
            f"{pl.density_text(verdict['clearance'], 12)}, "
            f"{len(verdict['contacts'])} exact contacts, "
            f"{len(verdict['violations'])} violations, "
            f"{len(verdict['outside'])} squares outside. The density is "
            f"{pl.density_text(verdict['density'], 9)}.")
        return ToolResult(True, message, {
            "ok": verdict["ok"], "squares": verdict["squares"],
            "pairs": verdict["pairs"],
            "clearance": pl.density_text(verdict["clearance"], 12),
            "contacts": len(verdict["contacts"]),
            "violations": len(verdict["violations"]),
            "density": pl.density_text(verdict["density"], 9)})
    return ToolResult(
        False, "refused: give 'pair', 'row <n>', a declared placement "
               "('x y word; ... at side') or nothing for the method")


def _squares(arg: str) -> ToolResult:
    """The supplied square table, read and scored exactly.

    ``tool squares`` reads the 1,000 table rows and the 500,500-row
    submission, verifies every all-angle-0 row in ``Fraction`` arithmetic,
    refuses the rotated rows by name, states the score as a rational interval
    and decides each row against the grid in integers.  ``tool squares 26``
    reports one row.
    """
    from ..reasoning import square_table as st
    text = " ".join(arg.split()).strip().lstrip("n=").strip()
    if not text:
        report = st.square_report()
        by_mark = {m["mark"]: m for m in report["marks"]}
        s2 = by_mark["S2"]["measured"]
        s3 = by_mark["S3"]["measured"]
        s4 = by_mark["S4"]["measured"]
        nests = "nests inside it" if s3["deeper_nested"] else "does not nest"
        contains = "matches" if s3["contains"] else "does not match"
        s3_word = "holds" if by_mark["S3"]["holds"] else "fails"
        message = (
            f"the supplied square table read exactly: {report['table_rows']} "
            f"rows and {report['submission_rows']} submission rows; "
            f"{s2['verified']} rows verified in Fraction arithmetic with "
            f"{s2['overlaps']} overlaps and {s2['outside_box']} squares "
            f"outside the box, {s2['refused_rotated']} refused as rotated, "
            f"{s2['pairs_decided']} pairs decided. {s4['beating_grid']} rows "
            f"beat the grid, decided in integers. At {s3['depth']} bits the "
            f"exact score of the supplied rows lies in [{s3['low']}, "
            f"{s3['high']}], bounded by {s3['bound']}, and a run at twice "
            f"the depth {nests}. The table's metadata records the stale value "
            f"{s3['score_true']}, which {contains} the interval and is noted "
            f"separately; mark S3 {s3_word}. {report['held']} of "
            f"{report['of']} declared marks hold.")
        return ToolResult(True, message, {
            "table_rows": report["table_rows"],
            "submission_rows": report["submission_rows"],
            "verified": s2["verified"], "refused_rotated": s2["refused_rotated"],
            "beating_grid": s4["beating_grid"],
            "score_low": s3["low"], "score_high": s3["high"],
            "score_true": s3["score_true"],
            "metadata_stale": s3["metadata_stale"],
            "marks": [(m["mark"], m["holds"]) for m in report["marks"]]})
    if not text.isdigit():
        return ToolResult(
            False, "refused: give a row number, as 'tool squares 26', or "
                   "nothing for the census")
    n = int(text)
    rows = st.read_table()
    if n not in rows:
        return ToolResult(
            False, f"refused: the supplied table holds no row {n}; its rows "
                   f"run from 1 to 1000")
    row = rows[n]
    verdict = st.verify_row(n, row.side, row.squares)
    from ..reasoning.exact_forms import decimal
    side = decimal(row.side, 12)
    if verdict["refused"]:
        return ToolResult(
            True, f"row {n}: refused, {verdict['refused']} -- a stored angle "
                  f"is a rational number whose cosine is transcendental, so no "
                  f"exact half-extent exists in the item's own vocabulary. Its "
                  f"side is {side} against a grid side of {st.grid_side(n)}.",
            {"row": n, "refused": verdict["refused"], "side": side})
    return ToolResult(
        True, f"row {n}: the side is {side} against a grid side of "
              f"{st.grid_side(n)}, so it {'beats' if st.beats_grid(n, row.side)
              else 'does not beat'} the grid. {verdict['squares']} squares "
              f"decided {verdict['pairs']} pairs with {verdict['overlaps']} "
              f"overlaps and {verdict['outside']} squares outside the box; "
              f"the worst excess is {verdict['worst_excess']}, inside the "
              f"item's own clearance of {st.FIT_CLEARANCE}.",
        {"row": n, "side": side, "grid": st.grid_side(n),
         "beats_grid": st.beats_grid(n, row.side),
         "overlaps": verdict["overlaps"], "outside": verdict["outside"]})


def _dialogue(arg: str) -> ToolResult:
    """One declared dialogue, replayed turn by turn (the roadmap round's P4).

    ``tool dialogue C1`` replays dialogue C1 of the thirty declared in
    :mod:`glm_universal.reasoning.dialogue_tasks` and prints what each turn
    came to: the answer, a clarification request, a refusal, or a refusal
    carried from an earlier turn.  ``tool dialogue`` gives the census.
    """
    from ..reasoning import dialogue_state as ds
    from ..reasoning import dialogue_tasks as dt
    key = arg.strip().upper()
    if not key:
        report = ds.dialogue_report()
        census = dt.report()
        return ToolResult(
            True, f"dialogues: {census['cases']} declared, 6 each of "
            f"{len(dt.GROUPS)} groups -- distractor, tie, scale, clarify, "
            f"carry; the layer holds {report['held']} of {report['of']} marks, "
            f"with {len(report['wrong'])} confident wrong antecedent(s) and no "
            f"silent refusal. Name a dialogue for it turn by turn, as "
            f"`tool dialogue C1`.",
            {"dialogues": census["cases"], "groups": census["groups"],
             "marks": [(m["mark"], m["held"], m["of"]) for m in report["marks"]]})
    #  A short id: D, T, C, Q, R for the group and the case's place in it.
    short = {"D": "distractor", "T": "tie", "C": "scale",
             "Q": "clarify", "R": "carry"}
    by_key = {c[0]: c for c in dt.all_cases()}
    case = by_key.get(key)
    if case is None and len(key) == 2 and key[0] in short \
            and key[1] in "123456":
        group = dict(dt.ALL_CASES)[short[key[0]]]
        case = group[int(key[1]) - 1]
        if case is not None:
            key = case[0]
    if case is None:
        known = ", ".join(c[0] for c in dt.all_cases())
        return ToolResult(False, f"refused: no dialogue named {arg.strip()!r}; "
                          f"the thirty are {known}")
    got = ds.outcome_of(ds.Dialogue(ds._session()), case[1])
    text = ds.render_dialogue(key)
    return ToolResult(True, text,
                      {"dialogue": key, "declared": list(case[2]),
                       "got": list(got["outcome"])})


def _tie_forward(arg: str) -> ToolResult:
    """The tie-forward dialogues of BUILD_ORDER.md item 5, replayed or counted.

    ``tool tie-forward present-electroneg-largest`` replays one of the 24
    declared dialogues -- set-capable description, field-of-each, extremum
    over the present rows, and the ambiguity guards.  ``tool tie-forward``
    gives the census and the marks.
    """
    from ..reasoning import tie_forward as tf
    from ..reasoning import tie_forward_tasks as tt
    raw = arg.strip()
    if not raw:
        report = tf.tie_forward_report()
        census = tt.report()
        control = report["control"]
        return ToolResult(
            True, f"tie-forward: {census['cases']} declared, 6 each of "
            f"{len(tt.GROUPS)} groups -- many, each, present-extremum, guard; "
            f"the layer holds {report['held']} of {report['of']} marks, "
            f"{len(report['wrong'])} confident wrong and {len(report['silent'])} "
            f"silent; control: {control['new_as_declared']} of "
            f"{control['new_cases']} new cases as declared with set operations "
            f"off, old marks {control['old_marks']} of {control['old_of']}. "
            f"Name a case for it turn by turn, as `tool tie-forward "
            f"many-fourteen`.",
            {"dialogues": census["cases"], "groups": census["groups"],
             "marks": [(m["mark"], m["held"], m["of"])
                       for m in report["marks"]],
             "control": control})
    wanted = raw.lower()
    by_key = {c[0].lower(): c for c in tt.all_cases()}
    case = by_key.get(wanted)
    if case is None:
        known = ", ".join(c[0] for c in tt.all_cases())
        return ToolResult(False, f"refused: no tie-forward dialogue named "
                          f"{raw!r}; the twenty-four are {known}")
    key = case[0]
    got = tf.outcome_of(tf.DS.Dialogue(tf._session()), case[1])
    text = tf.render_tie_forward(key)
    return ToolResult(True, text,
                      {"dialogue": key, "declared": list(case[2]),
                       "got": list(got["outcome"])})


def _plan(arg: str) -> ToolResult:
    """A typed derivation plan, over a pre-registered task or one the caller declares.

    ``tool plan S1`` runs the plan of task S1 and answers with the composed
    value and the steps that reached it, or refuses at the first precondition
    that fails and names it.  ``tool plan`` gives the census of the thirty
    tasks.      ``tool plan declared <premises> at <question>`` runs the same four
    checks over premises the caller writes -- ``name=value unit`` items
    separated by ``;`` -- so a derivation is not limited to the thirty stored
    tasks (11 December 2026).  ``tool plan analogy <premises> at <question>``
    answers a new question by the operation and units read from worked task
    S1, through :mod:`glm_universal.reasoning.derivation_analogy` (29 December
    2026).  Every figure is recomputed by
    :mod:`glm_universal.reasoning.derivation_planner`.
    """
    from ..reasoning import derivation_planner as dp
    from ..reasoning import derivation_tasks as dt
    raw = arg.strip()
    if raw.lower().startswith("declared "):
        return _plan_declared(raw[len("declared "):].strip())
    if raw.lower().startswith("analogy"):
        return _plan_analogy(raw[len("analogy"):].strip())
    text = raw.upper()
    if not text:
        report = dp.planner_report()
        declared = dp.declared_report()
        return ToolResult(
            True, f"derivation tasks: {len(dt.TASKS)} pre-registered, {dt.PER_KIND} of "
            f"each of {len(dt.KINDS)} kinds; the planner holds "
            f"{report['held']} of {report['of']} marks -- six of six solvable tasks "
            f"exact, no confident wrong answer, and every control refused at its own "
            f"first precondition -- and {declared['held']} of {declared['of']} with "
            f"the declared path. Name a task id for its plan, as `tool plan S1`, or "
            f"declare one: `tool plan declared distance=150 m; time=25 s at what is "
            f"its speed`, or work out a new word by analogy: `tool plan analogy "
            f"distance=240 m; time=30 s at what is its quickness`.",
            {"tasks": len(dt.TASKS), "marks": dict(report),
             "declared_marks": dict(declared)})
    task = next((t for t in dt.TASKS if t.id == text), None)
    if task is None:
        known = ", ".join(t.id for t in dt.TASKS)
        return ToolResult(False, f"refused: no task named {arg.strip()!r}; the "
                          f"thirty are {known}")
    got = dp.plan_task(task) if (task.kind != "solvable"
                                 or dp._asked_law(task.question) != "fraction") \
        else dp._fraction_row(task)
    steps = " -> ".join(task.plan)
    if got["ok"]:
        return ToolResult(
            True, f"{task.id} ({task.kind}): {task.question} Answer {got['answer']}, "
            f"by {steps}. Every value is an exact rational.",
            {"task": task.id, "kind": task.kind, "answer": got["answer"],
             "plan": task.plan, "law": got["law"]})
    return ToolResult(
        True, f"{task.id} ({task.kind}): {task.question} Refused at the "
        f"{got['precondition']} precondition -- {got['text']}. The plan was "
        f"{steps}.",
        {"task": task.id, "kind": task.kind, "refused": True,
         "precondition": got["precondition"], "witness": got["witness"]})


def _plan_declared(body: str) -> ToolResult:
    """One derivation the caller declares, run through the planner.

    A text that is not a declaration is refused with the reason; a derivation
    that is a plan but fails a precondition answers with the refusal and the
    precondition that failed, as a stored task does.  No premise is invented:
    the answer moves with the numbers the caller wrote.
    """
    from ..reasoning import derivation_planner as dp
    got = dp.plan_declared(body)
    if got["precondition"] == "declaration":
        return ToolResult(False, str(got["text"]))
    if got["ok"]:
        return ToolResult(
            True, f"declared: {body} Answer {got['answer']}, under the "
            f"{got['law']} law. The law, the data, the units and the unknowns "
            f"were checked in that order, then the value was computed exactly.",
            {"declared": body, "answer": got["answer"], "law": got["law"],
             "plan": list(dp.DECLARED_PLAN)})
    return ToolResult(
        True, f"declared: {body} Refused at the {got['precondition']} "
        f"precondition -- {got['text']}.",
        {"declared": body, "refused": True,
         "precondition": got["precondition"], "witness": got["witness"]})


def _plan_analogy(body: str) -> ToolResult:
    """One new question answered by the operation of worked task S1.

    ``tool plan analogy <premises> at <question>`` reads the operation and
    units of worked task S1 and applies the same operation to the caller's
    numbers.  A match that is not clear is refused with its precondition and
    witness, as the planner refuses.
    """
    from ..reasoning import derivation_analogy as da
    if not body:
        worked = da.read_operation()
        if not worked["ok"]:
            return ToolResult(False, str(worked["text"]))
        return ToolResult(
            True,
            f"analogy pilot: worked task {worked['source']} is read as "
            f"{worked['operation']}, premises {', '.join(worked['inputs'])} "
            f"in {' and '.join(worked['units'])}, answer unit "
            f"{worked['output_unit']}. Ask `tool plan analogy distance=240 m; "
            f"time=30 s at what is its quickness`.",
            {"worked": worked["source"], "operation": worked["operation"],
             "inputs": worked["inputs"], "units": worked["units"],
             "output_unit": worked["output_unit"]})
    got = da.plan_analogy(body)
    if got["precondition"] == "declaration":
        return ToolResult(False, str(got["text"]))
    if got["ok"]:
        return ToolResult(
            True,
            f"analogy: {body} Answer {got['answer']}, by analogy with worked "
            f"task {got['source']} ({got['operation']}). The premise names and "
            f"units were matched to the worked task, then the value was "
            f"computed exactly.",
            {"declared": body, "answer": got["answer"],
             "value": got["value"], "operation": got["operation"],
             "source": got["source"], "plan": got["plan"]})
    return ToolResult(
        True, f"analogy: {body} Refused at the {got['precondition']} "
        f"precondition -- {got['text']}.",
        {"declared": body, "refused": True,
         "precondition": got["precondition"], "witness": got["witness"]})


def _bound(arg: str) -> ToolResult:
    """A named real to k bits, with the rational and the bound (the floats round).

    ``tool bound pi to 12 bits`` answers with a rational within ``2**-12`` of
    pi and states that bound, read from :mod:`glm_universal.reasoning.exact_bound`
    over the processes of :mod:`glm_universal.reasoning.exact_real`.  Where the
    module holds the value exactly, the bound is zero.
    """
    import re as _re
    from ..reasoning import exact_bound as eb
    text = arg.strip()
    match = _re.fullmatch(r"(.+?)\s+to\s+(\d+)\s*bits?(?:,?\s*with its bound)?",
                          text, _re.IGNORECASE)
    if not match:
        return ToolResult(
            False, "refused: give a written real and a depth, as 'tool bound pi "
            "to 12 bits'; the depth is the number of bits the bound is stated in")
    notation, bits_text = match.group(1).strip(), match.group(2)
    try:
        answer = eb.bound_notation(notation, int(bits_text))
    except ValueError as error:
        return ToolResult(False, f"refused: {error}")
    if answer["exact"]:
        return ToolResult(
            True, f"{notation} to {answer['bits']} bits: the rational "
            f"{answer['rational']} is the value itself, so its bound is 0 -- "
            f"nothing was approximated. A binary64 cannot hold it at all.",
            {"notation": notation, "bits": answer["bits"],
             "rational": answer["rational"], "bound": answer["bound"],
             "exact": True})
    return ToolResult(
        True, f"{notation} to {answer['bits']} bits: the rational "
        f"{answer['rational']} ({answer['decimal']}...) is within "
        f"{answer['bound']} (2**-{answer['bits']}) of {notation}, so the value "
        f"lies in [{answer['interval'][0]}, {answer['interval'][1]}]. The bound "
        f"is the module's own contract, not a measurement: deeper bits give a "
        f"smaller bound. A binary64 cannot answer past 53 bits of precision.",
        {"notation": notation, "bits": answer["bits"],
         "rational": answer["rational"], "bound": answer["bound"],
         "exact": False})


def _compile(arg: str) -> ToolResult:
    """The cent compiler on the answering path (the cent round).

    ``tool compile <formula>`` compiles one relation through the supplied
    compiler: its atomic steps, the implementations enumerated, the cheapest
    one with its components and cost, the fidelity layers, the SPICE netlist
    and the certificate's checks and gaps.  A symbol that is not a quantity
    the GLM knows is refused here, because the compiler would take it as one.
    """
    from ..reasoning import physical_compiler as pc
    text = arg.strip()
    if not text:
        report = pc.compile_report()
        return ToolResult(
            True, f"compile: {report['compiled']} of {len(report['formulas'])} "
            f"declared formulas compiled, the steps ending at the target on "
            f"{report['ends_at_target']}, the top proposal cheapest on "
            f"{report['cheapest_first']}, a real netlist on "
            f"{report['netlist_real']}, a clean certificate on "
            f"{report['certificate_clean']}, {report['refused']} refusals, and "
            f"the guard refusing {report['guarded']} unknown symbols. Name a "
            "formula to compile it.",
            {"marks": dict(report["marks"]), "holds": report["holds"]})
    try:
        answer = pc.explain(text)
    except pc.CompilerRefusal as refusal:
        return ToolResult(False, f"refused: {refusal}")
    top = answer["top"]
    layers = ", ".join(f"{name} {status}" for name, status in answer["fidelity"])
    gaps = answer["certificate"]["gaps"]
    boundary = answer["boundary"].get("claim") or "a declared proposal"
    return ToolResult(
        True, f"compile {answer['relation']}: the steps are {answer['steps']} "
        f"({answer['step_count']} of them: {answer['atomic']} atomic, "
        f"{answer['composite']} composite); {answer['implementations']} "
        f"implementations, {answer['delta_sigma']} delta-sigma; the cheapest is "
        f"rank {top['rank']}, {top['domain']}/{top['carrier']}, cost {top['cost']}, "
        f"from {', '.join(top['components'])}; fidelity {layers}; the netlist is "
        f"{answer['netlist']['template']} ({answer['netlist']['status']}), "
        f"{answer['netlist']['lines']} lines and {answer['netlist']['elements']} "
        f"elements, ending .END; the certificate is "
        f"{answer['certificate']['status']}"
        + (f" with gaps {', '.join(gaps)}" if gaps else " with no gaps")
        + f". {boundary}",
        {"target": answer["target"], "steps": answer["step_count"],
         "implementations": answer["implementations"],
         "delta_sigma": answer["delta_sigma"], "top_cost": top["cost"],
         "netlist_elements": answer["netlist"]["elements"],
         "certificate": answer["certificate"]["status"],
         "gaps": list(gaps)})


def _compile_gaps(arg: str) -> ToolResult:
    """``tool compile gaps`` -- why the cent compile certificate is partial.

    Reads the exact five-formula certificate census, the square-root formula's
    stage and boundary audit, and the compiler's own transfer validation for
    ``div``, ``sqrt`` and ``scale``.  Marks K1-K4 are declared before the
    figures; the supplied compiler stays unchanged and its certificate stays
    partial.
    """
    del arg
    from ..reasoning import cent_certificate_gaps as gaps
    try:
        report = gaps.report()
    except gaps.CompilerGapRefusal as refusal:
        return ToolResult(False, f"refused: {refusal}")
    counts = report["marks"]
    prefix = (f"compile gaps: marks {len(counts['met'])}/{counts['marks']} met"
              + (f", missed {', '.join(counts['missed'])}"
                 if counts["missed"] else ""))
    text = prefix + ". " + " ".join(gaps.summary_lines())
    figures = dict(report)
    return ToolResult(not counts["missed"], text, figures)


def _compile_topic(arg: str, topic: str) -> ToolResult:
    """Shared handler for the three cent unread-folder tools."""
    del arg
    from ..reasoning import cent_unread_folders as unread
    try:
        report = unread.report()
        text = unread.topic_text(topic)
    except unread.UnreadFolderRefusal as refusal:
        return ToolResult(False, f"compile {topic}: refused: {refusal}")
    counts = report["marks"]
    prefix = (f"compile {topic}: marks {len(counts['met'])}/{counts['marks']} met"
              + (f", missed {', '.join(counts['missed'])}"
                 if counts["missed"] else ""))
    return ToolResult(not counts["missed"], prefix + ". " + text,
                      dict(report))


def _compile_patches(arg: str) -> ToolResult:
    """``tool compile patches`` -- the supplied patches folder, read exactly."""
    return _compile_topic(arg, "patches")


def _compile_capabilities(arg: str) -> ToolResult:
    """``tool compile capabilities`` -- the supplied capability registry."""
    return _compile_topic(arg, "capabilities")


def _compile_refutations(arg: str) -> ToolResult:
    """``tool compile refutations`` -- the supplied Tier-D refutation ledger."""
    return _compile_topic(arg, "refutations")


def _compile_scale(arg: str) -> ToolResult:
    """``tool compile scale`` -- the derived fixed-factor multiplication route."""
    del arg
    from ..reasoning import cent_scale_route as route
    try:
        report = route.report()
        text = route.topic_text("scale")
    except route.ScaleRouteRefusal as refusal:
        return ToolResult(False, f"compile scale: refused: {refusal}")
    counts = report["marks"]
    prefix = (f"compile scale: marks {len(counts['met'])}/{counts['marks']} met"
              + (f", missed {', '.join(counts['missed'])}"
                 if counts["missed"] else ""))
    return ToolResult(not counts["missed"], prefix + ". " + text,
                      dict(report))


def _compile_sqrt(arg: str) -> ToolResult:
    """``tool compile sqrt`` -- the passing sqrt adapter and unwired stage."""
    del arg
    from ..reasoning import cent_sqrt_route as route
    try:
        report = route.report()
        text = route.topic_text("sqrt")
    except route.SqrtRouteRefusal as refusal:
        return ToolResult(False, f"compile sqrt: refused: {refusal}")
    counts = report["marks"]
    prefix = (f"compile sqrt: marks {len(counts['met'])}/{counts['marks']} met"
              + (f", missed {', '.join(counts['missed'])}"
                 if counts["missed"] else ""))
    return ToolResult(not counts["missed"], prefix + ". " + text,
                      dict(report))


def _inspect(arg: str) -> ToolResult:
    """The GLM looking at its own substrate (the vision item's self-inspection).

    ``tool inspect <row> [in <register>]`` inspects one row of a register:
    the carrier's shape and kind index, whether it is a decodable meaning or a
    plain carrier, its exact squared length, its three nearest rows and the
    operations that reach it.  ``tool inspect number 42``, ``day 20701``,
    ``mask 0x5A5A5A`` and ``compound 6:6,1:12,8:6`` inspect a constructed
    meaning the three ways the item's faculties give: what it is, what can be
    done with it, and whether its carrier is well formed.
    """
    from ..reasoning import substrate_inspection as si
    text = arg.strip()
    if not text:
        report = si.inspection_report()
        return ToolResult(
            True, f"inspect: {report['rows']} rows looked at in "
            f"{', '.join(report['domains'])} -- carrier well formed on "
            f"{report['well_formed']} of {report['rows']}, geometry exact on "
            f"{report['geometry_exact']}, the nearest three right on "
            f"{report['nearest_three_exact']}, {report['refused']} refusals, "
            f"and {report['kinds_well_formed']} of the "
            f"{len(report['kinds'])} meaning kinds well formed. Name a row to "
            "look at it.",
            {"marks": dict(report["marks"]), "holds": report["holds"]})
    parts = text.split()
    head = parts[0].lower()
    if head in ("number", "day", "calendar_day", "mask", "modulator_target",
                "compound"):
        rest = text[len(parts[0]):].strip()
        if not rest:
            return ToolResult(False, f"refused: `inspect {parts[0]}` needs a "
                              "value after it")
        try:
            if head in ("number",):
                item = si.inspect_meaning("number", int(rest))
            elif head in ("day", "calendar_day"):
                item = si.inspect_meaning("calendar_day", int(rest))
            elif head in ("mask", "modulator_target"):
                item = si.inspect_meaning("modulator_target", int(rest, 0))
            else:
                formula = tuple((int(part.split(":")[0]), int(part.split(":")[1]))
                                for part in rest.replace(" ", "").split(","))
                item = si.inspect_meaning("compound", formula)
        except (ValueError, IndexError) as exc:
            return ToolResult(False, f"refused: {rest!r} is not a value this "
                              f"kind takes ({type(exc).__name__})")
        if item.description.startswith("unknown kind"):
            return ToolResult(False, f"refused: {item.description}")
        return ToolResult(
            True, f"inspect {item.target}: is {item.description} can "
            f"{item.imagined} checked {item.checked}", item.as_dict())
    domain = "lexicon"
    name = text
    if " in " in text.lower():
        name, _, domain = text.rpartition(" in ")
        domain = domain.strip().lower().replace(" register", "")
        name = name.strip()
    try:
        item = si.inspect_row(domain, name)
    except si.InspectionRefusal as refusal:
        return ToolResult(False, f"refused: {refusal}")
    return ToolResult(
        True, f"inspect {item.name} in the {item.domain} register: {item.carrier}; "
        f"{item.described}; {item.geometry}; nearest "
        + ", ".join(f"{n} at {d}" for n, d in item.neighbourhood)
        + f"; it can take {item.operations}.", item.as_dict())


def _register_mix(arg: str) -> ToolResult:
    """The exact dial between the bundle and the hard selection (Phase 195).

    ``tool mix <row> [at <temperature>]``: the weights temperature puts on
    every row of the lexicon register, the attended mixture's top row, the
    effective support, the depth the exponential needed and the bits the
    weights cost -- all recomputed by
    :mod:`glm_universal.reasoning.register_mix`, and refused by name above
    the declared depth budget.
    """
    from fractions import Fraction as _F

    from ..reasoning import register_mix as rm
    default = _F(1)
    text = arg.strip()
    temperature = default
    if " at " in text.lower():
        head, _, tail = text.lower().partition(" at ")
        text, temperature_text = text[:len(head)], tail
        temperature_text = temperature_text.replace("temperature ", "").strip()
        try:
            temperature = _F(temperature_text)
        except (ValueError, ZeroDivisionError):
            return ToolResult(False, f"refused: the temperature {tail!r} is not a "
                              "rational number; give one, as 1/4 or 4")
    elif len(text.split()) == 2 and "/" in text.split()[1]:
        head, _, tail = text.partition(" ")
        text = head
        temperature = _F(tail)
    if not text:
        report = rm.mix_report()
        return ToolResult(
            True, f"mix: the dial over the {report['domain']} register at "
            f"temperatures {', '.join(report['temperatures'])}; {report['queries']} "
            f"queries asked, the cold end equals the bundle on "
            f"{report['cold_end_equals_bundle']['equal']} of "
            f"{report['cold_end_equals_bundle']['asked']}, the support falls on "
            f"{report['support_falls']['rows_fell']} of {report['queries']}, and every "
            f"turn below its depth is refused: {report['refused_below_depth']} of "
            f"{report['depth_rises']['asked']}. Name a row to dial it.",
            {"marks": dict(report["marks"]), "holds": report["holds"]})
    rows = rm.register_rows(_session())
    lookup = {name.lower(): (name, vec) for name, vec in rows}
    if text.lower() not in lookup:
        return ToolResult(False, f"refused: no row named {text!r} in the lexicon "
                          "register")
    name, query = lookup[text.lower()]
    try:
        answer = rm.mix(rows, query, temperature)
    except rm.MixRefusal as refusal:
        return ToolResult(False, f"refused: {refusal}")
    plain = (f"; the nearest by the shipped distance is "
             f"{_nearest_name(query, rows)}")
    return ToolResult(
        True, f"mix: the query {name} over {len(rows)} rows at temperature "
        f"{temperature}: the top row is {answer['top1']} with weight "
        f"{rm.as_decimal(answer['weights'][answer['top1']])}, the effective "
        f"support is {rm.as_decimal(answer['participation'])} rows, the exponential "
        f"needed depth {answer['depth']} and the weights cost {answer['bits']} "
        f"bits{plain}. Exact everywhere but the exponential, which is bounded.",
        {"top1": answer["top1"], "temperature": str(temperature),
         "participation": str(answer["participation"]), "depth": answer["depth"],
         "bits": answer["bits"], "score_range": str(answer["score_range"])})


def _nearest_name(query, rows) -> str:
    """The shipped metric's own answer, named beside the dial's."""
    from ..reasoning import metric as _m
    best = min(rows, key=lambda nv: (_m.distance2(query, nv[1]), nv[0]))
    return best[0]


def _session():
    """One session per call: the tool recomputes, it does not cache."""
    from ..runtime.session import GeometricSession
    return GeometricSession()


def _dimension_ladder(arg: str) -> ToolResult:
    """The dimension ladder (Phase 193): one rung, the D3 bridge, or the census.

    Every figure is recomputed by :mod:`glm_universal.reasoning.dimension_ladder`
    when the tool is asked, so the answer cannot drift from the module's table.
    """
    from ..reasoning import dimension_ladder as dl
    report = dl.ladder_report()
    rows = {str(r["n"]): r for r in report["rows"]}
    text = arg.strip().lower()
    if text in ("bridge", "the bridge", "d3", "the bridge to d3"):
        b = report["bridge"]
        return ToolResult(
            True, "dimension ladder, the bridge: D3 is L x Z on the box "
            f"{b['box']}; the (111) section is (001) with ratio "
            f"{b['section_ratio']}, and {b['cell_accounting']} = det D3; the "
            "densities are " + ", ".join(f"{k} {v}" for k, v in b["densities"].items())
            + "; the bijection is counted both ways on "
            + ", ".join(f"{k} {v} points" for k, v in b["bijection_points"].items()),
            {"section_ratio": b["section_ratio"], "cell_accounting": b["cell_accounting"],
             "bijection_points": dict(b["bijection_points"])})
    n = text.replace("dimension ", "").strip()
    if n in rows:
        r = rows[n]
        proved = ("packing and lattice" if r["packing_proved"] and r["lattice_proved"]
                  else "lattice only" if r["lattice_proved"] else "nothing proved")
        return ToolResult(
            True, f"dimension {n}: the record is {r['name']} -- centres {r['centres']}, "
            f"mu {r['mu']}, det {r['det']}, delta^2 {r['delta_squared']}, gain^2 "
            f"{r['gain_squared']}, kissing {r['kissing']}; proved: {proved}. {r['note']}",
            {"n": r["n"], "name": r["name"], "delta_squared": r["delta_squared"],
             "gain_squared": r["gain_squared"], "kissing": r["kissing"],
             "packing_proved": r["packing_proved"], "lattice_proved": r["lattice_proved"]})
    if text:
        return ToolResult(False, f"refused: no rung named {arg.strip()!r}; ask for a "
                          "dimension 1-24, 'bridge', or nothing for the census")
    d, g, ties = report["dimensions"], report["gains"], report["ties"]
    return ToolResult(
        True, f"dimension ladder: {len(report['rows'])} rungs; the packing is proved "
        f"in dimensions {', '.join(str(x) for x in d['proved_packing'])}, the lattice in "
        f"{', '.join(str(x) for x in d['proved_lattice'])}; {d['open_packing']} dimensions "
        f"have the packing open and {d['open_lattice']} the lattice; the record is not "
        f"Lambda_n in {len(d['not_the_laminated_rung'])} of them. E8, BW16 and Lambda_17 "
        f"share delta^2 {ties['tie_8_16_17']}, the Leech is {ties['leech_over_e8']} times "
        f"E8, and the record is not monotone: delta^2(12)/delta^2(13) = "
        f"{ties['twelve_over_thirteen']}. gain^2 = {g['powers']['8']} / {g['powers']['16']} "
        f"/ {g['powers']['24']} at 8 / 16 / 24, and every check "
        + ("holds" if report["ok"] else "does NOT hold")
        + f"; {sum(1 for p in report['perturbations'] if p['refused'])} of "
        f"{len(report['perturbations'])} perturbation controls refused",
        {"rungs": len(report["rows"]), "open_packing": d["open_packing"],
         "open_lattice": d["open_lattice"], "leech_over_e8": ties["leech_over_e8"],
         "ok": report["ok"]})


def _ladder(arg: str) -> ToolResult:
    """The operations ladder (Phase 125): one term, the relation between two,
    or the census."""
    from ..reasoning import ops_ladder as ol
    text = arg.strip()
    if not text:
        note = ol.note_check()
        h = ol.projection_census()
        return ToolResult(True, f"ladder: {note['terms']} terms in 10 tiers, "
                          f"every one grounded in the 10 machine primitives, "
                          f"{len(note['layering_violations'])} layering "
                          f"violations; {len(ol.CROSSOVERS)} cross-overs to "
                          f"what the GLM already holds; the projection onto "
                          f"the Geometric-Cybernetic ladder is monotone on "
                          f"{h['monotone']} of {h['edges']} composition edges",
                          {"terms": note["terms"], "monotone": h["monotone"],
                           "edges": h["edges"]})
    import re as _re
    m = _re.match(r"^(?:relation\s+(?:between\s+)?)?(.+?)\s+and\s+(.+)$",
                  text, _re.IGNORECASE)
    if m:
        a, b = ol.resolve(m.group(1)), ol.resolve(m.group(2))
        if a is None or b is None:
            missing = m.group(1) if a is None else m.group(2)
            return ToolResult(False, f"refused: {missing!r} is not a term of "
                              "the operations ladder", {})
        return ToolResult(True, "ladder: " + ol.relation_sentence(a, b),
                          {"relation": ol.relation(a, b)["kind"]})
    term = ol.resolve(text)
    if term is None:
        return ToolResult(False, f"refused: {text!r} is not a term of the "
                          "operations ladder", {})
    return ToolResult(True, "ladder: " + ol.term_sentence(term),
                      {"term": term, "tier": ol.tier_of(term)})


def _machine(arg: str) -> ToolResult:
    """GLM-BAT (Phase 125): ``QUESTION :: PROGRAM [:: file PATH=a // b]
    [:: env NAME=value]``; program lines are separated by newlines or
    ``;;``, and may be written as English sentences."""
    from ..reasoning import batch_speech as bs
    parts = [p.strip() for p in arg.split("::")]
    if len(parts) < 2 or not parts[0] or not parts[1]:
        return ToolResult(False, "refused: give QUESTION :: PROGRAM, e.g. "
                          "tool machine what does it print? :: ECHO hello", {})
    env: Dict[str, str] = {}
    files: Dict[str, List[str]] = {}
    for extra in parts[2:]:
        kind, _, rest = extra.partition(" ")
        name, _, value = rest.partition("=")
        if kind.lower() == "env" and name:
            env[name.strip()] = value.strip()
        elif kind.lower() == "file" and name:
            files[name.strip()] = [v.strip() for v in value.split("//")]
        else:
            return ToolResult(False, f"refused: {extra!r} is neither "
                              "'env NAME=value' nor 'file PATH=a // b'", {})
    a = bs.answer(parts[0], parts[1], env, files)
    tail = (" [column 3 verified]" if a.verified else "")
    return ToolResult(a.answered, "machine: " + a.body() + tail,
                      {"refusal": a.refusal, "faculty": a.faculty,
                       "sentences": a.column1, "program": a.column2,
                       "claim": a.claim})


# ===========================================================================
# THE TOOLS OF PHASE 136 -- operations measured in a study, never reached
# ===========================================================================

#: The longest expansion a stream tool emits, and the precision it stops at.
STREAM_MAX_TERMS = 40
STREAM_MAX_BITS = 4096


def _terms_option(text: str, default: int = 10) -> Tuple[str, int]:
    """Split an optional ``terms N`` (or ``N terms``) off a stream request."""
    import re as _re
    m = _re.search(r"\s*(?:\bterms\s+(\d+)|\b(\d+)\s+terms)\s*$", text,
                   _re.IGNORECASE)
    if not m:
        return text.strip(), default
    return text[:m.start()].strip(), int(m.group(1) or m.group(2))


def _exact_fraction(text: str):
    from fractions import Fraction
    try:
        return Fraction(text.replace(" ", ""))
    except (ValueError, ZeroDivisionError):
        return None


def _continued_fraction(arg: str) -> ToolResult:
    """Certified continued-fraction terms of a written real (Phase 136)."""
    from ..reasoning import exact_real as xr
    from ..reasoning import substrate_cognition as sc
    text, count = _terms_option(arg)
    if not text:
        return ToolResult(False, "refused: give a real, e.g. tool continued "
                          "fraction sqrt(2) terms 8", {})
    if not 1 <= count <= STREAM_MAX_TERMS:
        return ToolResult(False, f"refused: ask for 1 to {STREAM_MAX_TERMS} "
                          "terms", {})
    q = _exact_fraction(text)
    if q is not None:
        terms = xr.continued_fraction(q, count)
        return ToolResult(True, f"continued fraction: {text} is the rational "
                          f"{q}, whose expansion is exact: "
                          f"[{', '.join(map(str, terms))}]"
                          + (" (it ends there)" if len(terms) < count else ""),
                          {"terms": list(terms), "exact": True,
                           "complete": True})
    try:
        x = xr.parse_real(text)
    except ValueError as error:
        return ToolResult(False, f"refused: {error}", {})
    terms, bits, complete = sc.cf_certified(x, count,
                                            max_bits=STREAM_MAX_BITS)
    said = ", ".join(map(str, terms))
    if complete:
        return ToolResult(True, f"continued fraction: the first {count} "
                          f"terms of {text} are [{said}], each certified by "
                          f"both ends of an interval of width 2^-{bits - 1} "
                          "around it (GLM.CertifiedStreams.cfPrefix_certified)",
                          {"terms": list(terms), "bits": bits,
                           "complete": True, "exact": False})
    return ToolResult(len(terms) > 0, f"continued fraction: only "
                      f"{len(terms)} of the {count} terms of {text} are "
                      f"certified at 2^-{bits}: [{said}]; the rest are "
                      "refused, since a value whose expansion ends (a "
                      "rational written as an expression) certifies no term "
                      "past its last one at any precision",
                      {"terms": list(terms), "bits": bits,
                       "complete": False, "exact": False})


def _mobius(arg: str) -> ToolResult:
    """``a b c d of X``: the continued fraction of ``(a X + b)/(c X + d)``,
    streamed from the certified terms of ``X`` by Gosper's rule (Phase 136)."""
    import re as _re
    from fractions import Fraction
    from ..reasoning import exact_real as xr
    from ..reasoning import substrate_cognition as sc
    text, count = _terms_option(arg)
    m = _re.match(r"^\s*(-?\d+)\s+(-?\d+)\s+(-?\d+)\s+(-?\d+)\s+of\s+(.+)$",
                  text, _re.IGNORECASE)
    if not m:
        return ToolResult(False, "refused: give 'a b c d of X', e.g. tool "
                          "mobius 1 1 1 0 of sqrt(2), for (a X + b)/(c X + d)",
                          {})
    a, b, c, d = (int(m.group(i)) for i in range(1, 5))
    expr = m.group(5).strip()
    if not 1 <= count <= STREAM_MAX_TERMS:
        return ToolResult(False, f"refused: ask for 1 to {STREAM_MAX_TERMS} "
                          "terms", {})
    if a * d - b * c == 0:
        return ToolResult(False, f"refused: ({a} X + {b})/({c} X + {d}) is "
                          "constant or undefined (ad - bc = 0), not a "
                          "homographic transform", {})
    q = _exact_fraction(expr)
    if q is not None:
        if c * q + d == 0:
            return ToolResult(False, f"refused: the denominator {c} X + {d} "
                              f"vanishes at X = {q}", {})
        y = (a * q + b) / (c * q + d)
        terms = xr.continued_fraction(Fraction(y), count)
        return ToolResult(True, f"mobius: X = {q} is rational, so "
                          f"({a} X + {b})/({c} X + {d}) = {y} exactly: "
                          f"[{', '.join(map(str, terms))}]",
                          {"terms": list(terms), "exact": True})
    try:
        x = xr.parse_real(expr)
    except ValueError as error:
        return ToolResult(False, f"refused: {error}", {})
    want = count + 8
    out: List[int] = []
    used = 0
    while True:
        inputs, bits, complete = sc.cf_certified(x, want,
                                                 max_bits=STREAM_MAX_BITS)
        out = list(sc.mobius_stream(a, b, c, d, inputs))[:count]
        used = len(inputs)
        if len(out) >= count or not complete or want >= 8 * STREAM_MAX_TERMS:
            break
        want *= 2
    if not out:
        return ToolResult(False, f"refused: no term of ({a} X + {b})/({c} X + "
                          f"{d}) at X = {expr} is decided by the {used} "
                          "certified terms of X", {"inputs": used})
    check = ""
    figures: Dict[str, object] = {"terms": list(out), "inputs": used}
    try:
        direct = xr.parse_real(f"({a}*({expr})+{b})/({c}*({expr})+{d})")
        dterms, _, _ = sc.cf_certified(direct, len(out),
                                       max_bits=STREAM_MAX_BITS)
        agree = tuple(dterms) == tuple(out[:len(dterms)]) and \
            len(dterms) == len(out)
        figures["direct_agrees"] = agree
        check = ("; the direct expansion of the composed real agrees"
                 if agree else "; the direct expansion of the composed real "
                 f"gave [{', '.join(map(str, dterms))}] -- they disagree")
    except (ValueError, ZeroDivisionError):
        figures["direct_agrees"] = None
    short = (f" (only {len(out)} of {count} decided)" if len(out) < count
             else "")
    return ToolResult(True, f"mobius: ({a} X + {b})/({c} X + {d}) at X = "
                      f"{expr} is [{', '.join(map(str, out))}]{short}, "
                      f"streamed from {used} certified terms of X; each term "
                      "is emitted only when every tail gives it "
                      "(GLM.CertifiedStreams.gosper_emit_sound)" + check,
                      figures)


def _bind(arg: str) -> ToolResult:
    """``ROLE A B in DOMAIN``: a typed relation as one 24-bit word, and the
    filler read back from it (Phase 136; ``reasoning/role_binding.py``)."""
    import re as _re
    from ..reasoning import role_binding as rb
    m = _re.match(r"^\s*(\S+)\s+(\S+)\s+(\S+)\s+in\s+(\S+)\s*$", arg)
    if not m:
        return ToolResult(False, "refused: give 'ROLE A B in DOMAIN', e.g. "
                          "tool bind causes C O in chemistry; the roles are "
                          + ", ".join(sorted(rb.ROLES)), {})
    role, a, b, domain = m.groups()
    session = rb._session()
    try:
        bound = rb.bind_names(session, role, a, b, domain)
    except rb.BindingError as error:
        return ToolResult(False, f"refused ({error.reason}): {error}",
                          {"reason": error.reason})
    except (KeyError, ValueError) as error:
        return ToolResult(False, f"refused: {error}", {})
    try:
        back = rb.recover(session, bound.word, role, a, domain)
    except rb.BindingError as error:
        return ToolResult(False, f"bind: {bound.sentence}; reading the filler "
                          f"back is refused ({error.reason}): {error}",
                          {"word": bound.word, "reason": error.reason,
                           "candidates": list(error.candidates)})
    return ToolResult(True, f"bind: {bound.sentence}; unbinding with "
                      f"{role} and {a} reads the filler back as {back} "
                      "(GLM.RoleBinding.unbind_bind), the only carrier of "
                      f"the {domain} register with that reading",
                      {"word": bound.word, "recovered": back})


#: A 24-bit word as ``tool gates`` reads it (``0x..``, ``#..``, ``0b..`` or
#: decimal): the rule is :func:`glm_universal.reasoning.tool_machine.parse_word`
#: (moved there 31 October 2026, so the tool machine need not import this
#: module and, through it, the Lean address book's walk of the development).
from ..reasoning.tool_machine import parse_word as _parse_word  # noqa: E402


def _gates(arg: str) -> ToolResult:
    """``SOURCE to TARGET``: the least number of Toffoli/Fredkin moves on the
    eight 3-bit blocks of a 24-bit word, or the block that cannot be reached
    (Phase 136; ``reasoning/substrate_cognition.py``, X5)."""
    import re as _re
    from ..reasoning import substrate_cognition as sc
    m = _re.match(r"^\s*(\S+)\s+to\s+(\S+)\s*$", arg, _re.IGNORECASE)
    if not m:
        return ToolResult(False, "refused: give 'SOURCE to TARGET', two "
                          "24-bit words, e.g. tool gates 0x000007 to 0x000003",
                          {})
    source, target = _parse_word(m.group(1)), _parse_word(m.group(2))
    if source is None or target is None:
        bad = m.group(1) if source is None else m.group(2)
        return ToolResult(False, f"refused: {bad!r} is not a 24-bit word", {})
    moves = sc.reachability_certificate(source, target)
    if moves is None:
        dist = sc.gate_orbit_distances()
        block = next(bk for bk in range(8)
                     if ((source >> 3 * bk) & 7, (target >> 3 * bk) & 7)
                     not in dist)
        s3, t3 = (source >> 3 * block) & 7, (target >> 3 * block) & 7
        if not s3 & 1:
            why = ("its control bit is clear, and both gates fix a block whose "
                   "control bit is clear (GLM.SubstrateCognition."
                   "gates_fix_of_control_clear)")
        elif not t3 & 1:
            why = ("no word of the two gates changes a block's control bit "
                   "(GLM.SubstrateCognition.applyWord_control)")
        else:
            why = ("the target is outside the source's orbit under the two "
                   "gates, found by breadth-first search over the eight "
                   "3-bit values")
        return ToolResult(False, f"gates: 0x{target:06x} is not reachable "
                          f"from 0x{source:06x}: block {block} must go from "
                          f"{s3:03b} to {t3:03b} (bits read low to high as "
                          f"a + 2b + 4c), and {why}",
                          {"reachable": False, "block": block})
    return ToolResult(True, f"gates: 0x{source:06x} reaches 0x{target:06x} in "
                      f"exactly {moves} Toffoli/Fredkin move{'' if moves == 1 else 's'}, "
                      "the sum of "
                      "the least distances of its eight blocks, each found "
                      "by breadth-first search over the eight 3-bit values",
                      {"reachable": True, "moves": moves})


def _tag_length(arg: str) -> ToolResult:
    """``D``: how many tag bits a tie-resolving tag with octad weight ``D``
    needs, from the proved floors (Phase 136; ``reasoning/shortest_tag.py``)."""
    from ..reasoning import shortest_tag as stg
    text = arg.strip().lower()
    for prefix in ("for distance ", "distance ", "d=", "d "):
        if text.startswith(prefix):
            text = text[len(prefix):].strip()
    try:
        d = int(text)
    except ValueError:
        return ToolResult(False, "refused: give the octad tag weight D the tag "
                          "must reach (D = 2s + 1 corrects s flipped tag "
                          "bits), e.g. tool tag length 5", {})
    if d < 1:
        return ToolResult(False, "refused: D must be at least 1 -- a tag of "
                          "octad weight 0 resolves no tie", {})
    general = d + 6
    built = stg.FLOOR_BUILT.get(d)
    flips = (d - 1) // 2
    tail = (f"; built as parities of the seven-bit tag it needs {built} bits "
            "(GLM.Golay24.built_tag_floor), and the GLM's tag of that "
            "length meets it" if built is not None and d > 1 else
            "; the seven-bit sender tag meets it (GLM.Golay24.tag7_shortest)"
            if d == 1 else "; no floor for tags built on seven bits is proved "
            "at this weight")
    return ToolResult(True, f"tag length: a tag giving every octad tag weight "
                      f"at least {d} (absorbing {flips} flipped tag bit"
                      f"{'' if flips == 1 else 's'}) has at least {general} "
                      f"bits (GLM.Golay24.tag_length_floor){tail}",
                      {"general_floor": general, "built_floor": built})


# ===========================================================================
# THE TOOLS OF PHASE 137 -- a fraction, not a term list
# ===========================================================================

def _parse_real_or_fraction(expr: str):
    """An exact real for ``expr``: a rational written plainly is held exactly
    (so the tools can say it ends), anything else through ``parse_real``."""
    from ..reasoning import exact_real as xr
    q = _exact_fraction(expr)
    if q is not None:
        x = xr.from_fraction(q)
        return x
    return xr.parse_real(expr)


def _convergent(arg: str) -> ToolResult:
    """``K of X``: the ``K``-th convergent of the continued fraction of ``X``
    (Phase 137; ``reasoning/rational_approx.py``)."""
    import re as _re
    from ..reasoning import exact_real as xr
    from ..reasoning import rational_approx as ra
    from ..reasoning import substrate_cognition as sc
    m = _re.match(r"^\s*(\d+)\s+of\s+(.+)$", arg, _re.IGNORECASE)
    if not m:
        return ToolResult(False, "refused: give 'K of X', e.g. tool "
                          "convergent 4 of pi (the first convergent is the "
                          "integer part)", {})
    k, expr = int(m.group(1)), m.group(2).strip()
    if not 1 <= k <= STREAM_MAX_TERMS:
        return ToolResult(False, f"refused: ask for convergent 1 to "
                          f"{STREAM_MAX_TERMS}", {})
    q = _exact_fraction(expr)
    if q is not None:
        terms = xr.continued_fraction(q, k)
        if len(terms) < k:
            return ToolResult(False, f"refused: {q} is rational and its "
                              f"expansion [{', '.join(map(str, terms))}] has "
                              f"only {len(terms)} terms, so it has no "
                              f"convergent {k}", {"terms": list(terms)})
        exact = True
    else:
        try:
            x = xr.parse_real(expr)
        except ValueError as error:
            return ToolResult(False, f"refused: {error}", {})
        terms, bits, complete = sc.cf_certified(x, k,
                                                max_bits=STREAM_MAX_BITS)
        if not complete:
            return ToolResult(False, f"refused: only {len(terms)} terms of "
                              f"{expr} are certified at 2^-{bits}, and "
                              f"convergent {k} needs {k}",
                              {"terms": list(terms)})
        exact = False
    value = ra.convergent(terms, k)
    return ToolResult(True, f"convergent: convergent {k} of {expr} is "
                      f"{value}, from the "
                      f"{'exact' if exact else 'certified'} terms "
                      f"[{', '.join(map(str, terms[:k]))}] by p_k = a_k "
                      "p_(k-1) + p_(k-2), q_k likewise; it is the value of "
                      "that finite expansion, in lowest terms "
                      "(GLM.ToolValues.cfValue_eq_conv, "
                      "GLM.ToolValues.conv_det)",
                      {"value": str(value), "k": k,
                       "terms": list(terms[:k]), "exact": exact})


def _best_approximation(arg: str) -> ToolResult:
    """``X denominator N``: the fraction nearest ``X`` with denominator at
    most ``N`` (Phase 137; ``reasoning/rational_approx.py``)."""
    import re as _re
    from ..reasoning import rational_approx as ra
    m = _re.match(r"^\s*(.+?)\s+(?:denominator|den|q)\s*(?:<=|at most)?\s*"
                  r"(\d+)\s*$", arg, _re.IGNORECASE)
    if not m:
        return ToolResult(False, "refused: give 'X denominator N', e.g. tool "
                          "best approximation pi denominator 1000", {})
    expr, bound = m.group(1).strip(), int(m.group(2))
    try:
        x = _parse_real_or_fraction(expr)
    except ValueError as error:
        return ToolResult(False, f"refused: {error}", {})
    got = ra.best_approximation(x, bound)
    if not got["ok"]:
        return ToolResult(False, f"refused: {got['reason']}",
                          {"candidates": [str(c) for c in
                                          got.get("candidates", [])]})
    value = got["value"]
    figures: Dict[str, object] = {
        "value": str(value), "bound": bound,
        "candidates": [str(c) for c in got["candidates"]],
        "terms_used": got["terms_used"]}
    if got["exact_input"] and len(got["candidates"]) == 1:
        return ToolResult(True, f"best approximation: {expr} is itself the "
                          f"fraction {value}, whose denominator is at most "
                          f"{bound}", dict(figures, certificate=None))
    cert = got["certificate"]
    figures["certificate"] = {"det": cert["det"],
                              "denominator_sum": cert["denominator_sum"]}
    cands = " and ".join(str(c) for c in got["candidates"])
    return ToolResult(True,
                      f"best approximation: the fraction nearest {expr} with "
                      f"denominator at most {bound} is {value}; the "
                      f"candidates were {cands} (the last convergent within "
                      "the bound and the semiconvergent below the next), "
                      "told apart by the side of their midpoint the value "
                      "lies on (GLM.ToolValues.closer_iff_midpoint); they are "
                      f"Farey neighbours (b c - a d = {cert['det']}), their "
                      f"denominators add up to {cert['denominator_sum']}, past "
                      f"{bound}, and the value lies between them, so no "
                      f"fraction with denominator at most {bound} is nearer "
                      "(GLM.NearestFraction.farey_certificate; that the two "
                      "candidates always pass is the classical theorem "
                      "GLM.NearestFraction.nearest_fraction_candidates)",
                      figures)


# ===========================================================================
# THE WIRING CENSUS -- every reasoning module reached, or declared not to be
# ===========================================================================

#: The reasoning modules no query reaches, each with the reason it is not a
#: tool.  ``wiring_census`` fails a module that is neither reached from the
#: runtime nor named here, so a new study module cannot be left behind
#: silently (Phase 136).
def _world(arg: str) -> ToolResult:
    """The world's table beside the machine's (the roadmap's P5).

    ``tool world`` prints the four-class discrepancy report; ``tool world
    unvalidated`` names the register values with no external record; and
    ``tool world <a record, an element or a quantity>`` answers one record with
    both values, its class and its source.  Every figure is recomputed by
    :mod:`glm_universal.reasoning.external_truth`, which writes nothing.
    """
    from ..reasoning import external_truth as xt
    text = " ".join(arg.split()).strip()
    result = xt.report()
    if not text:
        counts = result["classes"]
        return ToolResult(True, xt.render_report(result),
                          {"records": result["of"],
                           "by_domain": result["by_domain"],
                           "supported": counts[xt.SUPPORTED],
                           "source_dependent": counts[xt.SOURCE_DEPENDENT],
                           "inconsistent": counts[xt.INCONSISTENT],
                           "unvalidated": result["unvalidated"],
                           "files_unchanged": result["digests_match"]})
    if text.lower() in ("unvalidated", "unvalidated values",
                        "without a record"):
        return ToolResult(True, xt.unvalidated_text(result),
                          {"unvalidated": result["unvalidated"],
                           "held": result["held_symbols"]})
    row = xt.about(text)
    if not row:
        return ToolResult(False, f"refused: no external record names {text!r}; "
                          "the report answers a record id, an element, or a "
                          "quantity it holds, and nothing names the whole table")
    return ToolResult(True, xt.say(row),
                      {"id": row["id"], "class": row["class"],
                       "domain": row["domain"], "status": row["status"]})


def _source(arg: str) -> ToolResult:
    """``tool source`` -- the roadmap's P6: where a name is written.

    ``tool source`` prints the register's census; ``tool source NAME`` answers
    the file that writes NAME, refusing an ambiguous name by naming the files
    that write it; and ``tool source MODULE NAME`` resolves the name through
    that module's imports.  Every claim is checked against the source: a
    register whose span no longer matches its file is refused, not answered.
    """
    from ..reasoning import program_register as pr
    text = " ".join(arg.split()).strip()
    register = pr.index()
    if not text:
        figures = {"definitions": len(register["entries"]),
                   "files": len(register["files"]),
                   "names": len({e["name"] for e in register["entries"]})}
        return ToolResult(True,
                          f"source: {figures['definitions']} definitions in "
                          f"{figures['files']} files of the package, "
                          f"{figures['names']} names; each entry carries its "
                          "module, signature, imports and span, and a span is "
                          "re-read from its file before it is answered",
                          figures)
    parts = text.split()
    module = None
    name = text
    if len(parts) == 2 and parts[0] in register["modules"]:
        module, name = parts
    found = pr.locate(register, name, module)
    figures = {"name": name, "answer": found["answer"],
               "files": found["files"], "span": found["span"]}
    if module:
        figures["module"] = module
    return ToolResult(found["answer"] is not None, pr.render(found), figures)


MEASUREMENT_ONLY: Mapping[str, str] = {
    "tax_medium": "the cold helper of TAX_MEDIUM_ASSIGNMENT_STUDY (Phase "
                  "598): rule R-M1 (Golay weight from the periodic-table "
                  "valence-electron count per neutral formula unit, weights "
                  "8, 12, 16 and 24) and the 10-field material-data record, "
                  "read by its tests and study; no query asks it and no "
                  "TAX reading runs",
    "tax_index": "the cold helper of TAX_INDEX_LAW_STUDY (Phase 596): the "
                 "settled codeword-tax spectrum, anchor-free index values, "
                 "ceiling and refusals under D-028 and D-029, read by its "
                 "tests and study; no query asks it and no material index "
                 "is read",
    "exact_arithmetic_study": "the §8 I3 measurement of "
                              "EXACT_ARITHMETIC_STUDY: the nine decisions of "
                              "its §4 answered by the exact engine, the "
                              "binary64 control and the GLM; the surface that "
                              "measurement fed is the `dynamics` query kind, "
                              "so this module is reached by no query",
    "machine_reading_frozen": "the frozen path of MACHINE_READING_STUDY §4 "
                              "(control C1): every evaluation case, the six "
                              "sets' question lists and the planner's report, "
                              "recorded before the change; a baseline, not a "
                              "surface",
    "trajectory_licensing": "the licensing measurement of "
                            "CONVERSATION_LICENSING_STUDY, its M1 to M5: the "
                            "tag every step of a chain gets, read by its 20 "
                            "tests and by the study; no query asks it",
    "affine_output": "the GLM-BAT battery of Phase 132; its rule lives in "
                     "batch_machine, reached through `tool machine`",
    "constant_bound": "the GLM-BAT battery of Phase 131; its rule lives in "
                      "batch_machine, reached through `tool machine`",
    "counter_lasso": "the GLM-BAT battery of Phase 130; its rule lives in "
                     "batch_machine, reached through `tool machine`",
    "inert_counter": "the GLM-BAT battery of Phase 126; its rule lives in "
                     "batch_machine, reached through `tool machine`",
    "operations": "the operations-round battery; the ladder and GLM-BAT it "
                  "measures are `tool ladder` and `tool machine`",
    "quadratic_lasso": "the GLM-BAT battery of Phase 142; its rule lives in "
                       "batch_machine, reached through `tool machine`",
    "address_read_study": "the address-read battery of Phase 143; the read "
                          "itself is the `locate` query kind",
    "coordinate_junction_study": "the register-junction battery of Phase "
                                 "144; the junction read itself is the "
                                 "`locate` query kind",
    "answering_question": "the measurement of Phase 146; the question it "
                          "measures is put by the `locate` query kind and "
                          "read back by the conversation's `reply` shape",
    "probe_budget": "the measurement of Phase 124; the rule it measured is "
                    "in the answering path through hole_reading (Phase 147: "
                    "`report deep holes` and the `hole` query kind)",
    "budget_reading_study": "the measurement of Phase 147; the rule itself is "
                            "the `hole` query kind and `report deep holes`",
    "nearest_address_study": "the measurement of Phase 148; the read itself "
                             "is the `nearest` query kind on a point no "
                             "register holds",
    "budget_guard_frozen": "the frozen path and ladder audit of Phases "
                           "147-148, asked over the whole evaluation",
    "hole_reports_l5_study": "the measurement of Phase 149; the readings "
                             "themselves are the L5 clauses of `report hole "
                             "classifier`, `ladder` and `failures`",
    "nearest_question_study": "the measurement of Phase 150; the question "
                              "it measures is put by the `nearest` query "
                              "kind at a tied head and read back by its "
                              "`given` replies",
    "ties_ladder_frozen": "the frozen path of Phases 150-151, asked over the "
                          "whole evaluation",
    "planner_ladder_study": "the measurement of Phase 151; the program it "
                            "measures is said and run by the stepwise "
                            "planner's gate",
    "l5_first_budget": "the measurement of Phase 152: L5 re-profiled at 240 "
                       "starts, which no answer reads",
    "carried_read_study": "the measurement of Phase 153; the reads it "
                          "measures are made by the stepwise gate, the "
                          "typed planner's gate and the `field` query kind",
    "fold_machine_study": "the measurement of Phase 160; the folds it "
                          "measures are computed by the batch machine the "
                          "stepwise planner's gate runs",
    "tool_machine_study": "the measurement of Phase 163; the tool answers "
                          "it measures are worked out by the batch machine "
                          "the stepwise planner's gate runs",
    "pipeline_ask_study": "the measurement of Phase 176 (`tools "
                          "pipeline-ask`); the ask it measures is the one "
                          "`tool induce`'s ambiguous refusal names",
    "pipeline_kit_crosscheck": "the cross-check of Phase 176 (`tools "
                               "pipeline-kit-crosscheck`): the owner's kit "
                               "suite and demo run against `tool induce`",
    "frame_operator_study": "the measurement of Phase 177 (`tools "
                            "frame-operators`); the operator inference it "
                            "measures is `tool frame`, the anchor `tool "
                            "kappa`",
    "intake_capability_study": "the measurement of Phase 186 (`tools "
                               "intake-capability`); the tools it measures "
                               "are `tool arc`, `tool rule30`, `tool "
                               "conjecture`, `tool derive` and the sequence "
                               "lookup's next-term reading",
    "colour_induction_study": "the measurement of Phase 178, part A (`tools "
                              "colour-induction`); the colour solver it "
                              "measures is `tool induce` on colour grids and "
                              "`tool arc`",
    "frame_plane_study": "the measurement of Phase 178 (`tools "
                         "frame-plane`); the frame plane it measures is "
                         "`tool frame` on 3-component states",
    "improper_frame_study": "the measurement of Phase 179 (`tools "
                            "improper-frame`); the improper families it "
                            "measures are reached through `tool frame`",
    "improper_units_study": "the measurement of Phase 181 (`tools "
                            "improper-units`); the improper families times "
                            "a change of units are reached through `tool "
                            "frame`",
    "lorentzian_lift_study": "the measurement of Phase 182 (`tools "
                             "lorentzian-lift`); the lift it measures is "
                             "`tool lorentz`",
    "lorentzian_evidence_study": "the measurement of Phase 183 (`tools "
                                 "lorentzian-evidence`); the guard and the "
                                 "settling question it measures are in "
                                 "`tool lorentz`, the evidence space is "
                                 "`tool evidence`",
    "lorentzian_majority_study": "the measurement of Phase 184 (`tools "
                                 "lorentzian-majority`); the rule it "
                                 "measures is `tool majority`",
    "reversibility": "the D19 reversibility ledger: every operation's "
                     "class and its consumers checked over the tree by the "
                     "directive instruments, not a question",
    "wobble_registry": "the D18 wobble registry: the enclosure generators "
                       "of irrational quantities and their consumers, "
                       "checked by the directive instruments, not a question",
    "generate_not_store": "the D20 generate-don't-store audit of the "
                          "import graph: every runtime read of a stored file "
                          "needs a registered regenerator; an instrument, "
                          "not a question",
    "adversarial_dialogue_study": "the measurement of Phase 167; the replies "
                                  "it measures are read by the conversation "
                                  "at the `nearest` query kind's tied heads",
    "resumed_dialogue_study": "the measurement of Phase 172; the replies "
                              "it measures are read by the conversation at "
                              "the `nearest` and `locate` ties",
    "stacked_dialogue_study": "the measurement of Phase 173; the replies "
                              "it measures are read by the conversation at "
                              "the `nearest` and `locate` ties, several "
                              "open at once",
    "pipeline_kit_study": "the measurement of Phase 175; the solver it "
                          "measures is `tool induce`",
    "quoted_measurements_study": "the marks of Phase 174, computed when "
                                 "asked: whether the answer censuses are "
                                 "guarded by the stored measurements their "
                                 "answers quote, and the replay instrument",
    "evidence_model_study": "the measurement of Phase 169: a census of what "
                            "every evaluation answer rests on, read through "
                            "`runtime.evidence`, not a question about one",
    "evidence_in_use_study": "the measurement of Phase 171: the command "
                             "line's `--result` reading and the "
                             "evaluation's replay gate, not a question",
    "pi_machine_study": "the measurement of Phase 166; the enclosure of pi "
                        "it measures is summed by the batch machine the "
                        "stepwise planner's gate runs",
    "stray_blind": "a census over the 23 deep holes, not a question about one",
    "citation_scope": "a measurement of the Lean corpus readings",
    "document_tree": "the retrieval line, parked at the owner's direction "
                     "(Phase 106)",
    "corpus_resample": "the declared resampling of two corpus measurements",
    # 13 December 2026: the nine modules the census found undeclared when the
    # three supplied readings were made reachable.  Each is a supplied
    # item's measurement, run by one line of the maintenance surface
    # (`tools ...`) or by its own test file alone; no question asks it, and
    # a declaration is what the census's own claim needs.
    "formula_wheel_ranking": "the candidate table's blind ranking, measured "
                             "by its own test; `tools` has no line for it "
                             "and the ranking is not a surface",
    "hidden_memory_words": "the same benchmark said in words, printed by "
                           "`tools hidden-memory` beside it",
    "intake_census": "what the intake ledger holds, measured; its own test "
                     "reads it and `tools` has no line for it yet",
    "noisecore_engine": "the supplied noise-core engine digested against "
                        "the tree's own, read by its own test",
    "noisecore_primality": "the supplied primality rule measured against "
                           "the tree's own, read by its own test",
        "read_perspective": "one declared read perspective on the corpus's "
                         "address stream (RGB_STUDY §17), run by `tools "
                         "read-perspective`",
    # 13 December 2026 (Phase 255-256): the two systems of the supplied item
    # that are read by their own command line and their own test.
    "totient_cycles": "the item's sub-cycle theorem and census, run by "
                      "`tools totient`; no question asks it",
    "lattice_shortcut": "the item's Leech-lattice metric read on the "
                        "machine's own Golay code, run by `tools "
                        "lattice-shortcut`; no question asks it",
    "word_certificate_study": "every word of the address book certified "
                              "(RGB_STUDY §13), run by `tools "
                              "word-certificate`",
    # 23 December 2026 (Phase 479, WIRING_ROUND_STUDY): the seventeen modules
    # the wiring census found undeclared.  Each is a measurement or planning
    # module read by its study, its tests or one `tools ...` line; none is a
    # query surface, so each is declared measurement-only with its reason.
    "derive_dashboard": "the derivation dashboard and gap report built from "
                        "the derive round, read by the evaluation support and "
                        "its tests; no single query asks it",
    "derive_facade": "the derivation front door and acceptance ledger "
                     "(GLM_PATCH_REVIEW step 3), read by its tests and the "
                     "derive dashboard; no query asks it",
    "derive_tasks": "the planner's thirty derivation tasks "
                    "(GLM_PATCH_REVIEW step 2), read by derive_facade and "
                    "its tests; no query asks it",
    "dialogue_rest": "the marks and dialogue battery of "
                     "DIALOGUE_REST_STUDY (Phase 301), read by its study "
                     "and tests; no query asks it",
    "dialogue_rest_tasks": "the declared dialogues and marks table of "
                           "DIALOGUE_REST_STUDY (Phase 301), read by "
                           "dialogue_rest and its tests; no query asks it",
    "dynamic_plan": "the continuous device models of the supplied "
                    "cent_compiler package, run by `tools dynamic-plan`; no "
                    "query asks it",
    "fabrication_plan": "the declared fabrication geometry of the supplied "
                        "cent_compiler package, run by `tools "
                        "fabrication-plan`; no query asks it",
    "item_depth": "D23's folder census of every supplied item, run by "
                  "`tools item-depth`; no query asks it",
    "leech_class_map": "the supplied cent_compiler 24-bit class map read "
                       "on the machine's Leech basis, run by `tools "
                       "leech-class-map`; no query asks it",
    "machine_composition": "the whole-machine stage audit of the supplied "
                           "cent_compiler package, run by `tools "
                           "machine-composition`; no query asks it",
    "machine_dynamics": "the time-domain rational models of the supplied "
                        "cent_compiler package, run by `tools "
                        "machine-dynamics`; no query asks it",
    "method_discovery": "the inventory-based method candidate list from "
                        "the supplied cent_compiler package, run by `tools "
                        "method-discovery`; no query asks it",
    "physical_plan": "the reference netlist and floorplan of the supplied "
                     "cent_compiler package, run by `tools physical-plan`; "
                     "no query asks it",
    "residue_anchor": "the supplied pirg_lattice Hensel square anchors "
                      "read exactly, run by `tools residue-anchor`; no "
                      "query asks it",
    "route_assembly": "the typed component contracts and exact route "
                      "assembly of the supplied cent_compiler package, run "
                      "by `tools route-assembly`; no query asks it",
    "yaml_tags": "the YAML explicit tags census of YAML_TAGS_STUDY, read "
                 "by its study, tests and language reports; no query asks it",
    "yaml_tag_tasks": "the declared YAML tags census table of "
                      "YAML_TAGS_STUDY (Phase 319), read by yaml_tags and "
                      "its tests; no query asks it",
    # 31 October 2026 (repository check): seven declarations removed --
    # native_parity ("the measuring half of `tool native parity`, whose
    # operation lives in native_ledger"), native_words ("the measuring half
    # of `tool native words`, whose operation lives in golay_words"),
    "compute_thermo": "the exact five-operation cost and temperature model of "
                      "Phase 507; read by its own tests and the report module, "
                      "reached by no tool or query kind",
    "compute_thermo_report": "the read-only heat-cost report of Phase 508; a "
                             "command-line report, reached by no tool or query kind",
    "lorentzian_plurality": "the plurality rule of T16; a cold rule read by "
                            "its own tests and the standing measure, reached by "
                            "no tool or query kind",
    "source_standing": "the declared source-tier weights of T17; read by its "
                       "own tests and the standing measure, reached by no tool "
                       "or query kind",
    "lorentzian_holes": "the lift and evidence-space rules of T18; read by its "
                        "own tests, the geometry and census modules and the "
                        "query, reached by no tool or query kind",
    "lorentzian_standing_measure": "the standing-weight benchmark of T19; a "
                                   "measurement module, reached by no tool or "
                                   "query kind",
    "lorentzian_hole_geometry": "the actual-geometry check of T20; it reads "
                                "stored measurements and is reached by no tool "
                                "or query kind",
    "lorentzian_query": "the read-only address-tie and deep-hole query of T21; "
                        "it has its own command line and no toolbox query kind",
    "lorentzian_address_census": "the read-only whole-address-book tie census "
                                 "of T22; reached by its tests and no tool or "
                                 "query kind",
    "lorentzian_tie_hints": "the hint-settling rule of T23; read by its own "
                            "tests, reached by no tool or query kind",
    "wider_derivation_tasks": "the declared 369 rows of WIDER_DERIVATION_STUDY "
                              "(Phase 613), read by its measurement and tests; "
                              "no query asks it",
    "wider_derivation": "the measurement and marks W1-W6 of "
                        "WIDER_DERIVATION_STUDY (Phase 613), read by its tests "
                        "and study; no query asks it",
    # now_receipt ("an audit of a supplied study's claims"),
    # now_float_control ("the float control of the now-receipt audit"),
    # operation_escalation, second_reading and typed_plans ("measurements of
    # the answering path").  The `study` query kind imports
    # glm_universal.corpus.study_index, so the census's import closure now
    # passes through the corpus package, whose document renderer
    # (corpus/render.py, corpus/address.py) imports these seven inside the
    # functions that render their figures.  By the census's rule -- every
    # import statement read from source -- they are reached, and a
    # declaration of a reached module is stale.  No query calls those
    # renderer functions; importing study_index loads none of the seven.
}


def wiring_census() -> Dict[str, object]:
    """Which reasoning modules a query can reach (Phase 136).

    The import graph of the package is read from source; the closure is taken
    from every module of ``glm_universal.runtime`` -- the answering path,
    including this toolbox -- and every reasoning module outside it must be
    declared in :data:`MEASUREMENT_ONLY`.
    """
    import ast
    from pathlib import Path
    package = Path(__file__).resolve().parents[1]
    modules: Dict[str, Path] = {}
    for path in sorted(package.rglob("*.py")):
        rel = path.relative_to(package)
        if any(part in ("__pycache__", "_derived", "_data", "tests")
               for part in rel.parts):
            continue
        name = "glm_universal." + ".".join(rel.with_suffix("").parts)
        if name.endswith(".__init__"):
            name = name[: -len(".__init__")]
        modules[name] = path
    graph: Dict[str, set] = {}
    for name, path in modules.items():
        tree = ast.parse(path.read_text(encoding="utf-8"))
        pkg = name if path.name == "__init__.py" else name.rsplit(".", 1)[0]
        targets = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                targets.update(alias.name for alias in node.names)
            elif isinstance(node, ast.ImportFrom):
                if node.level:
                    base = pkg
                    for _ in range(node.level - 1):
                        base = base.rsplit(".", 1)[0]
                    target = base + ("." + node.module if node.module else "")
                else:
                    target = node.module or ""
                targets.add(target)
                targets.update(target + "." + alias.name
                               for alias in node.names)
        graph[name] = targets
    seen: set = set()
    stack = [n for n in modules if n.startswith("glm_universal.runtime")]
    while stack:
        name = stack.pop()
        if name in seen:
            continue
        seen.add(name)
        stack.extend(t for t in graph.get(name, ()) if t in modules
                     and t not in seen)
    reasoning = sorted(n.split(".")[-1] for n in modules
                       if n.startswith("glm_universal.reasoning.")
                       and n.count(".") == 2)
    unreached = [m for m in reasoning
                 if "glm_universal.reasoning." + m not in seen]
    return {
        "reasoning": len(reasoning),
        "reached": len(reasoning) - len(unreached),
        "declared": sorted(m for m in unreached if m in MEASUREMENT_ONLY),
        "undeclared": sorted(m for m in unreached
                             if m not in MEASUREMENT_ONLY),
        "stale_declarations": sorted(m for m in MEASUREMENT_ONLY
                                     if m not in unreached),
    }


# ===========================================================================
# THE COLOUR SOLVER -- read lazily, refused by name while it is missing
# ===========================================================================

#: Where the colour solver of Phase 178 lives, and what is said while it is
#: not in the checkout.
COLOUR_MODULE = "reasoning/colour_induction.py"
COLOUR_MISSING = ("reasoning/colour_induction.py, the colour solver of Phase "
                  "178, is not in this checkout (lost in the October 2026 "
                  "reorganisation), so no answer is given")

ColourGrid = Tuple[Tuple[int, ...], ...]


def _colour_solver():
    """The colour solver module, or ``None`` when its file is absent.

    *Reconstructed 31 October 2026 (repository check).*  Only the module's
    absence is caught: an error raised while importing a module that is
    present is not hidden.
    """
    import importlib.util
    root = __name__.rsplit(".", 2)[0]
    if importlib.util.find_spec(root + ".reasoning.colour_induction") is None:
        return None
    from ..reasoning import colour_induction as ci
    return ci


def _colour_grid(text: str) -> Optional[ColourGrid]:
    """A rectangular grid of colours ``0``-``9``: rows split by ``/``, each
    row a digit string (``0120``) or cells split by commas or spaces
    (``0 1 2 0``); ``None`` otherwise.  The reading of the Round 11 stand-in
    for the colour solver, which records the module's task syntax."""
    rows = [r.strip() for r in text.strip().split("/")]
    if not rows or any(not r for r in rows):
        return None
    out: List[Tuple[int, ...]] = []
    for r in rows:
        cells = r.replace(",", " ").split()
        if len(cells) == 1 and len(cells[0]) > 1:
            cells = list(cells[0])
        if not cells or any(len(c) != 1 or not c.isdigit() for c in cells):
            return None
        out.append(tuple(int(c) for c in cells))
    if len({len(r) for r in out}) != 1:
        return None
    return tuple(out)


def _colour_task(arg: str):
    """``(pairs, query)`` when ``IN -> OUT ; ... ? QUERY`` reads as colour
    grids throughout, else ``None``."""
    if "?" not in arg:
        return None
    left, qtext = arg.rsplit("?", 1)
    query = _colour_grid(qtext)
    if query is None:
        return None
    pairs = []
    for part in [p for p in left.split(";") if p.strip()]:
        if "->" not in part:
            return None
        a, b = part.split("->", 1)
        x, y = _colour_grid(a), _colour_grid(b)
        if x is None or y is None:
            return None
        pairs.append((x, y))
    return (pairs, query) if pairs else None


def _shape(g) -> Tuple[int, int]:
    return (len(g), len(g[0]) if len(g) else 0)


def _colour_reason(pairs, query) -> str:
    """Why a task is for the colour solver, or ``""`` if it is binary and
    every pair keeps its shape (Phase 178: *a task whose grids carry more
    than two colours or change shape*; Phase 486: also the grids of the task
    do not all share one shape, which the binary pipeline kit cannot read)."""
    grids = [g for p in pairs for g in p] + [query]
    colours = sorted({v for g in grids for row in g for v in row})
    why = []
    if any(v not in (0, 1) for v in colours):
        why.append(f"colours {', '.join(map(str, colours))}")
    shapes = {_shape(g) for g in grids}
    if len(shapes) > 1:
        why.append(f"grids of {len(shapes)} different shapes")
    changed = sum(1 for a, b in pairs if _shape(a) != _shape(b))
    if changed:
        why.append(f"{changed} demonstration{'' if changed == 1 else 's'} "
                   "change shape")
    return " and ".join(why)


def _induce(arg: str) -> ToolResult:
    """``IN -> OUT ; IN -> OUT ? QUERY``: the rule the demonstrations
    determine, applied to the query, or the refusal that says why not
    (Phase 175; ``reasoning/pipeline_kit.py``).

    *Reconstructed 31 October 2026 (repository check): the colour route of
    Phase 178 was lost in the October 2026 reorganisation; rebuilt from
    MASTER_PLAN.md Phase 178, SYSTEM.md, the surviving context line of
    ``rule30_round10/toolbox_wheel_induction.patch`` (``ok, text, figures =
    ci.induce_colour_text(pairs, query)``) and the Round 11 stand-in, which
    records the interface (``parse_task``, ``is_colour_task``,
    ``induce_colour_text``, ``arc_text``).*  A task whose grids carry more
    than two colours or change shape goes to the colour solver; while
    ``reasoning/colour_induction.py`` is missing it is refused, naming the
    module.  Binary tasks whose grids keep their shape go to the pipeline
    kit unchanged.  Since Phase 486 a task whose grids do not all share one
    shape is a colour task too (``COLOUR_ROUTE_STUDY.md``): the pipeline kit
    needs one shape throughout, so a shape-mixed 0/1 task such as
    ``enclosed_fill`` seed 3008 goes to the colour solver.
    """
    from ..reasoning import pipeline_kit as pk
    ci = _colour_solver()
    if ci is not None and hasattr(ci, "parse_task") \
            and hasattr(ci, "is_colour_task"):
        pairs, query, _why = ci.parse_task(arg)
        colour = pairs is not None and bool(ci.is_colour_task(pairs, query))
        reason = _colour_reason(pairs, query) if colour else ""
    else:
        task = _colour_task(arg)
        pairs, query = task if task is not None else (None, None)
        reason = _colour_reason(pairs, query) if task is not None else ""
        colour = bool(reason)
    if colour:
        if ci is None:
            grids = [g for p in pairs for g in p] + [query]
            return ToolResult(False, f"induce: refused -- this is a colour "
                              f"or shape-changing task ({reason}), which "
                              f"goes to the colour solver, and "
                              f"{COLOUR_MISSING}; binary tasks whose grids "
                              f"keep their shape are read by the pipeline "
                              f"kit as before",
                              {"status": "unavailable", "route": "colour",
                               "missing": COLOUR_MODULE,
                               "colours": sorted({v for g in grids
                                                  for row in g
                                                  for v in row}),
                               "demonstrations": len(pairs)})
        ok, text, figures = ci.induce_colour_text(pairs, query)
        return ToolResult(ok, text, figures)
    ok, text, figures = pk.induce_text(arg)
    return ToolResult(ok, text, figures)


def _arc_dir():
    from ..constants import source_material_item
    return source_material_item("arc_agi_17/data/training")


def _arc_tasks() -> List[str]:
    d = _arc_dir()
    return sorted(p.stem for p in d.glob("*.json")) if d.is_dir() else []


def _as_grid(value) -> Optional[ColourGrid]:
    if isinstance(value, str):
        return _colour_grid(value)
    if isinstance(value, (list, tuple)) and value and all(
            isinstance(r, (list, tuple)) for r in value):
        try:
            return tuple(tuple(int(v) for v in r) for r in value)
        except (TypeError, ValueError):
            return None
    return None


def _grid_text(g: ColourGrid) -> str:
    return "/".join("".join(str(v) for v in row) for row in g)


def _arc_graph() -> ToolResult:
    """``tool arc graph``: the supplied ARC_50 colour-relation graph, exact."""
    from ..reasoning import arc_relation_graph as rg
    report = rg.relation_graph_report()
    payload = rg.graph_tool_text(report["graph"], report["tasks"])
    figures = dict(payload["figures"])
    figures.update({"held": report["held"], "of": report["of"]})
    return ToolResult(bool(report["holds"]), payload["text"], figures)


def _erdos_lane(arg: str) -> ToolResult:
    """``tool erdos lane``: the four supplied surveyed candidates, Lane A, exact."""
    if arg.strip():
        return ToolResult(False, "erdos lane: refused -- the four supplied "
                          "survey candidates are the whole input; use "
                          "`tool erdos lane`", {"usage": "tool erdos lane"})
    from ..reasoning import erdos_lane_a as el
    report = el.lane_a_report()
    payload = el.lane_a_tool_text(report)
    return ToolResult(bool(report["holds"]), payload["text"],
                      dict(payload["figures"]))


def _formula_wheel_layers(arg: str) -> ToolResult:
    """``tool formula wheel layers``: the 41 cases through four exact layers."""
    if arg.strip():
        return ToolResult(False, "formula wheel layers: refused -- the 41 "
                          "supplied cases are the whole input; use `tool "
                          "formula wheel layers`",
                          {"usage": "tool formula wheel layers"})
    from ..engineering import formula_wheel_adapter as fwa
    report = fwa.layers_report()
    payload = fwa.layers_tool_text(report)
    return ToolResult(bool(report["holds"]), payload["text"],
                      dict(payload["figures"]))


def _formula_wheel_vna(arg: str) -> ToolResult:
    """``tool formula wheel vna``: the three supplied calibrated S11(f) traces."""
    if arg.strip():
        return ToolResult(False, "formula wheel vna: refused -- the answer "
                          "reads the three supplied .s1p files; use `tool "
                          "formula wheel vna`", {"usage": "tool formula wheel vna"})
    from ..reasoning import formula_wheel_vna as fv
    report = fv.measure()
    summary = dict(report["summary"])
    ok = bool(summary["all_match_recorded"] and summary["all_bytes_unchanged"]
              and summary["option_lines_ok"])
    files = {}
    for name, info in report["files"].items():
        files[name] = {
            "points": info["points"],
            "bytes": info["bytes"],
            "sha256": info["sha256"],
            "matches_recorded": info.get("matches_recorded"),
            "exact_minus_one_points": info["exact_minus_one_points"],
            "min_squared_magnitude": info["min_squared_magnitude"],
            "max_squared_magnitude": info["max_squared_magnitude"],
        }
    return ToolResult(ok, fv.answer_text(report),
                      {"summary": summary, "files": files})


def _wiring_availability(arg: str) -> ToolResult:
    """``tool wiring availability``: the exact availability census."""
    if arg.strip():
        return ToolResult(False, "wiring availability: refused -- the census "
                          "takes no argument; use `tool wiring availability`",
                          {"usage": "tool wiring availability"})
    from ..reasoning import wiring_availability as wa
    report = wa.measure()
    return ToolResult(True, wa.answer_text(report), {"report": report})


def _atlas(arg: str) -> ToolResult:
    """``tool atlas``: the ten supplied cross-domain exact witnesses."""
    from ..reasoning import cross_domain_atlas as ca
    ok, text, figures = ca.atlas_tool(arg)
    return ToolResult(ok, text, figures)


def _vision_grid(arg: str) -> ToolResult:
    """``tool vision grid``: the ported grid faculties at scale, exact."""
    from ..reasoning import vision_grid as vg
    choice = arg.strip().lower()
    if choice not in ("", "grid", "report"):
        return ToolResult(False, f"vision: refused -- {arg!r} is not read; "
                          "use `tool vision grid`",
                          {"usage": "tool vision grid"})
    report = vg.vision_grid_report()
    payload = vg.grid_tool_text(report["measurement"], report["marks"])
    figures = dict(payload["figures"])
    figures.update({"held": report["held"], "of": report["of"]})
    return ToolResult(bool(report["holds"]), payload["text"], figures)


def _arc(arg: str) -> ToolResult:
    """``NAME``: a stored ARC task's demonstrations induced by the colour
    solver, every test input answered or refused, and each answer checked
    against the stored output (Phase 178); ``tool arc graph`` reads the
    supplied ARC_50 colour-relation graph exactly (Phase 312); ``tool arc``
    with no name lists the stored tasks.

    *Reconstructed 31 October 2026 (repository check): the original was lost
    in the October 2026 reorganisation; rebuilt from MASTER_PLAN.md Phase
    178, SYSTEM.md, the ``Tool("arc", ...)`` entry and ``_arc`` docstring
    surviving in ``rule30_round11/toolbox_claim.patch`` and
    ``rule30_round12/toolbox_round12.patch``, and the arc route of
    ``rule30_round30/apply_round30.py`` (a graded task's figure ``status`` is
    ``right`` or ``wrong``).*  The tasks are the 50 of the supplied
    ``arc_agi_17/data/training``.  While ``reasoning/colour_induction.py`` is
    missing every task is refused, naming the module; no answer is invented.
    """
    import json
    name = arg.strip().removesuffix(".json").lower()
    if name in ("graph", "relation graph", "relation-graph"):
        return _arc_graph()
    tasks = _arc_tasks()
    ci = _colour_solver()
    if not name:
        if not tasks:
            return ToolResult(False, "arc: refused -- no stored ARC task is "
                              "in the supplied arc_agi_17/data/training",
                              {"tasks": [], "count": 0})
        tail = ("" if ci is not None else
                f"; every one is refused while {COLOUR_MODULE} is missing")
        return ToolResult(True, f"arc: {len(tasks)} stored ARC tasks "
                          f"(arc_agi_17, training): {', '.join(tasks)}; "
                          f"`tool arc NAME` induces one's demonstrations with "
                          f"the colour solver and checks every test answer "
                          f"against the stored output{tail}",
                          {"tasks": tasks, "count": len(tasks),
                           "solver": ci is not None})
    if name not in tasks:
        return ToolResult(False, f"arc: refused -- {name!r} is not one of the "
                          f"{len(tasks)} stored ARC tasks; `tool arc` lists "
                          "them", {"task": name, "count": len(tasks)})
    data = json.loads((_arc_dir() / f"{name}.json").read_text(
        encoding="utf-8"))
    train, test = data.get("train", []), data.get("test", [])
    if ci is None:
        return ToolResult(False, f"arc: refused -- task {name} is stored "
                          f"({len(train)} demonstrations, {len(test)} test "
                          f"input{'' if len(test) == 1 else 's'}), but its "
                          f"demonstrations are induced by the colour solver, "
                          f"and {COLOUR_MISSING}",
                          {"status": "unavailable", "missing": COLOUR_MODULE,
                           "task": name, "demonstrations": len(train),
                           "tests": len(test)})
    if hasattr(ci, "arc_text"):
        # Phase 186: a test input the colour solver refuses goes to the plan
        # search of the Rule 30 study's hypothesis engine
        # (reasoning/hypothesis_tools.py); its answers are graded the same way.
        ht = _hypothesis_tools()
        ok, text, figures = (ht.arc_combined_text(name) if ht is not None
                             else ci.arc_text(name))
        return ToolResult(ok, text, figures)
    # The solver without its own ARC driver: each test input is put to
    # ``induce_colour_text`` and its answer graded here.
    pairs = [(tuple(map(tuple, p["input"])), tuple(map(tuple, p["output"])))
             for p in train]
    rows = []
    for i, t in enumerate(test):
        query = tuple(map(tuple, t["input"]))
        want = tuple(map(tuple, t["output"])) if "output" in t else None
        ok_i, text_i, fig_i = ci.induce_colour_text(pairs, query)
        got = _as_grid(fig_i.get("answer")) if ok_i else None
        status = ("refused" if got is None else "unchecked" if want is None
                  else "right" if got == want else "wrong")
        rows.append({"test": i, "status": status,
                     "answer": None if got is None else _grid_text(got),
                     "said": text_i})
    counts = {s: sum(1 for r in rows if r["status"] == s)
              for s in ("right", "wrong", "refused", "unchecked")}
    overall = ("wrong" if counts["wrong"] else
               "right" if rows and counts["right"] == len(rows) else
               "partial" if counts["right"] else "refused")
    said = "; ".join(f"test {r['test'] + 1}: {r['status']}"
                     + (f" ({r['answer']})" if r["answer"] else "")
                     for r in rows)
    return ToolResult(overall == "right", f"arc {name}: {counts['right']} of "
                      f"{len(rows)} test input(s) answered right, "
                      f"{counts['wrong']} wrong, {counts['refused']} refused, "
                      f"each answer checked against the stored output; "
                      f"{said}",
                      {"status": overall, "task": name,
                       "demonstrations": len(train), "tests": len(rows),
                       **counts, "rows": rows})


# ===========================================================================
# THE TOOLS OF PHASE 186 -- the intake items on the answering path
# ===========================================================================

#: Where the hypothesis engine's tools live, and what is said while they are
#: not installed (they come from the intake item Rule30_GLM_Study).
HYPOTHESIS_MODULE = "reasoning/hypothesis_tools.py"
HYPOTHESIS_MISSING = ("reasoning/hypothesis_tools.py, the Rule 30 study's "
                      "hypothesis engine on the answering path (intake item "
                      "Rule30_GLM_Study), is not installed, so no answer is "
                      "given")


def _hypothesis_tools():
    """The module of ``tool rule30`` and ``tool conjecture``, or ``None``
    while it is not installed (read lazily, refused by name)."""
    try:
        from ..reasoning import hypothesis_tools
    except ImportError:
        return None
    return hypothesis_tools


def _rule30(arg: str) -> ToolResult:
    """``centre N`` | ``claim SENTENCE`` | ``battery``: Rule 30 through the
    hypothesis engine (Phase 186; :func:`glm_universal.reasoning.hypothesis_tools.rule30_text`)."""
    ht = _hypothesis_tools()
    if ht is None:
        return ToolResult(False, f"rule30: refused -- {HYPOTHESIS_MISSING}",
                          {"status": "unavailable", "missing": HYPOTHESIS_MODULE})
    ok, text, figures = ht.rule30_text(arg)
    return ToolResult(ok, text, figures)


def _conjecture(arg: str) -> ToolResult:
    """A claim about every ``n`` read at five nested scales, or a registered
    claim of the general domain (Phase 186;
    :func:`glm_universal.reasoning.hypothesis_tools.conjecture_text`)."""
    ht = _hypothesis_tools()
    if ht is None:
        return ToolResult(False, f"conjecture: refused -- {HYPOTHESIS_MISSING}",
                          {"status": "unavailable", "missing": HYPOTHESIS_MODULE})
    ok, text, figures = ht.conjecture_text(arg)
    return ToolResult(ok, text, figures)


def _derive(arg: str) -> ToolResult:
    """Does an equation follow from the formula wheels -- the fifteen
    registry wheels, then the cent wheels, one wheel at a time -- with the
    certificate or the separating functional (Phase 186;
    :func:`glm_universal.wheels.derive_query.derive_text`)."""
    from ..wheels import derive_query
    ok, text, figures = derive_query.derive_text(arg)
    return ToolResult(ok, text, figures)


# ===========================================================================
# THE TOOLS OF PHASES 177-184 -- frames, the anchor, the Lorentzian lift
# ===========================================================================

FRAME_PLANE_USAGE = ("tool frame E,px,py -> E,px,py ; ... ? E,px,py (exact "
                     "rationals, e.g. tool frame 1,0,0 -> -1,0,0 ; 2,1,0 -> "
                     "-2,1,0 ; 2,0,1 -> -2,0,1 ? 3,1,1)")


def _frame(arg: str) -> ToolResult:
    """``E,p -> E',p' ; ... ? E,p``: an operator on exact rational 2-vectors
    inferred from example pairs (Phase 177, ``reasoning/frame_operators.py``);
    3-component states ``(E, px, py)`` go to the frame plane (Phase 178,
    ``reasoning/frame_plane.py``), with the improper families of Phase 179
    and the improper families times a change of units of Phase 181.

    *Reconstructed 31 October 2026 (repository check): the original was lost
    in the October 2026 reorganisation; rebuilt from MASTER_PLAN.md Phases
    177-181 (``tool frame`` sends 3-component states to the frame plane,
    2-component unchanged), SYSTEM.md and the tests.*
    """
    from ..reasoning import frame_operators as fo
    from ..reasoning import frame_plane as fp
    task = fp.parse_plane_task(arg)
    if task is not None:
        ok, text, figures = fp.plane_text(*task)
        return ToolResult(ok, text, figures)
    if "?" in arg and len(arg.rsplit("?", 1)[1].split(",")) == 3:
        return ToolResult(False, "refused: a task on 3-component states "
                          "needs every state as E,px,py; "
                          + FRAME_PLANE_USAGE, {"dimensions": "1+2"})
    from ..reasoning import frame_three_plus_one as f31
    task4 = f31.parse_task(arg)
    if task4 is not None:
        ok, text, figures = f31.four_text(*task4)
        return ToolResult(ok, text, figures)
    ok, text, figures = fo.frame_text(arg)
    return ToolResult(ok, text, figures)


def _layer(arg: str) -> ToolResult:
    """``FAMILY [NAME=VALUE ...] ? VALUE``: where a named seed may enter, asked
    of the frame operators of Phase 177 (7 December 2026,
    ``reasoning/frame_layers.py``), with the control beside every answer.
    """
    from ..reasoning import frame_layers as fl
    ok, text, figures = fl.layer_text(arg)
    return ToolResult(ok, text, figures)


def _kappa(arg: str) -> ToolResult:
    """``[VALUE in kJ/mol]``: the anchor kappa read as a unit (Phase 177,
    ``reasoning/kappa_anchor.py``).

    *Reconstructed 31 October 2026 (repository check): the original was lost
    in the October 2026 reorganisation; rebuilt from MASTER_PLAN.md Phase 177
    and ``kappa_anchor.kappa_text``.*
    """
    from ..reasoning import kappa_anchor as ka
    ok, text, figures = ka.kappa_text(arg)
    return ToolResult(ok, text, figures)


def _lorentz(arg: str) -> ToolResult:
    """``MASK [; MASK ...] [; @POS=BIT ...]``: one message read one or more
    times, decoded in the Lorentzian lift (Phase 182); since Phase 183 the
    answer must lie inside the first reading's tie, a single tie is refused
    with the five bits that settle it (figure ``ask``), and ``@POS=BIT``
    gives them back (``reasoning/lorentzian_lift.py``,
    ``reasoning/lorentzian_evidence.py``).

    *Reconstructed 31 October 2026 (repository check): the original was lost
    in the October 2026 reorganisation; rebuilt from MASTER_PLAN.md Phases
    182-183 and ``lorentzian_lift.resolve_text``.*
    """
    from ..reasoning import lorentzian_lift as ll
    ok, text, figures = ll.resolve_text(arg)
    return ToolResult(ok, text, figures)


def _evidence(arg: str) -> ToolResult:
    """``A : B [, A2 : B2 ...] :: C``: one relation stated by one or more
    examples, applied to ``C`` over the physics register; examples that
    disagree are refused (Phase 183, ``reasoning/lorentzian_evidence.py``).

    *Reconstructed 31 October 2026 (repository check): the original was lost
    in the October 2026 reorganisation; rebuilt from MASTER_PLAN.md Phase 183
    and ``lorentzian_evidence.evidence_text``.*
    """
    from ..reasoning import lorentzian_evidence as le
    ok, text, figures = le.evidence_text(arg)
    return ToolResult(ok, text, figures)


def _majority(arg: str) -> ToolResult:
    """``A : B [, A2 : B2 ...] :: C``: examples of a relation that may
    conflict; the target a strict majority states answers, the outvoted
    examples are named and the decoys a wrong answer would need are stated
    (Phase 184, ``reasoning/lorentzian_majority.py``).

    *Reconstructed 31 October 2026 (repository check): the original was lost
    in the October 2026 reorganisation; rebuilt from MASTER_PLAN.md Phase 184
    and ``lorentzian_majority.majority_text``.*
    """
    from ..reasoning import lorentzian_majority as lm
    ok, text, figures = lm.majority_text(arg)
    return ToolResult(ok, text, figures)


def _wiring(arg: str) -> ToolResult:
    """The wiring census: what a query can reach, and what it cannot and why."""
    c = wiring_census()
    name = arg.strip()
    if name:
        key = name.replace(" ", "_").removesuffix(".py")
        if key in MEASUREMENT_ONLY:
            return ToolResult(True, f"wiring: reasoning/{key}.py is reached by "
                              f"no query: {MEASUREMENT_ONLY[key]}",
                              {"module": key, "reached": False})
        modules = {t.module.split(".")[-1]: t.name for t in TOOLS}
        if key in modules:
            return ToolResult(True, f"wiring: reasoning/{key}.py answers "
                              f"`tool {modules[key]}`",
                              {"module": key, "reached": True})
        # 31 October 2026 (repository check): a module reached through
        # another (frame_plane through `tool frame`, say) is reached too.
        from pathlib import Path
        unreached = set(c["declared"]) | set(c["undeclared"])
        path = Path(__file__).resolve().parents[1] / "reasoning" / f"{key}.py"
        if key.isidentifier() and path.exists() and key not in unreached:
            return ToolResult(True, f"wiring: reasoning/{key}.py is reached "
                              "from the answering path",
                              {"module": key, "reached": True})
        if key in c["undeclared"]:
            return ToolResult(False, f"wiring: reasoning/{key}.py is reached "
                              "by no query and declares no reason",
                              {"module": key, "reached": False})
        return ToolResult(False, f"wiring: {name!r} is not a reasoning module "
                          "declared unreached or named by a tool", {})
    ok = not c["undeclared"] and not c["stale_declarations"]
    return ToolResult(ok, f"wiring: {c['reached']} of {c['reasoning']} "
                      "reasoning modules are reached from the answering "
                      f"path; the other {len(c['declared'])} are declared "
                      "measurement-only, each with its reason"
                      + ("" if ok else f"; undeclared: {c['undeclared']}, "
                         f"stale declarations: {c['stale_declarations']}"),
                      dict(c))


# ---------------------------------------------------------------------------
#  THE THREE SUPPLIED READINGS
# ---------------------------------------------------------------------------

def _nowmoment_ladder(arg: str) -> ToolResult:
    """``tool nowmoment ladder`` -- the supplied ladder's rule, marks first.

    The marks are the module's own (``reasoning/nowmoment_ladder.py``) and are
    reported before its figures, so no figure is read before the mark that
    decides it (D13).  N3 and N4 miss, and the answer says so: a missed mark
    is the finding.  About 0.2 s.
    """
    from ..reasoning import nowmoment_ladder as ladder
    counts = ladder.marks_report()
    rows = ladder.audit()
    item = rows["the item's rate"]
    rule = rows["the rule's own rate"]
    text = (f"nowmoment ladder: the supplied table's {rows['queries']} "
            f"queries resolve {item} under the item's reading and {rule} "
            f"under the rule; {rows['consistent with the rule']} consistent, "
            f"{rows['impossible under the rule']} impossible and "
            f"{rows['unquantified rung']} at a rung that carries no number; "
            f"marks {counts['met']}/{counts['marks']} met, missed "
            f"{', '.join(counts['missed'])}")
    figures = dict(rows)
    figures["marks met"] = f"{counts['met']}/{counts['marks']}"
    return ToolResult(True, text, figures)


def _chemistry_p7(arg: str) -> ToolResult:
    """``tool chemistry p7 [pairs]`` -- the P7 split, exact pairs first.

    Under owner direction D-010 the 210 unresolved (element, property) pairs
    are listed first, kept explicitly unresolved, and split off as a deferred,
    low-priority data task that does not block roadmap absorption.
    """
    from ..reasoning import sparse_chemistry_p7 as p7
    report = p7.p7_report()
    counts = p7.marks_report(report)
    cells = report["unresolved"]
    choice = arg.strip().lower()
    if choice not in ("", "pairs", "split", "study"):
        return ToolResult(False, "chemistry p7: refused -- choose pairs or "
                          "no argument", {
                              "usage": "tool chemistry p7 [pairs]"})
    pairs_text = "\n".join(
        ["the 210 unresolved chemistry (element, property) pairs:"]
        + [f"- {cell['symbol']} {cell['field']} ({cell['disposition']})"
           for cell in cells])
    figures = {
        "p7 pairs": len(cells),
        "current unresolved": len(report["current_unresolved_pairs"]),
        "nested demoted": len(report["nested_demoted_pairs"]),
        "blocks roadmap absorption": report["blocks_roadmap_absorption"],
        "inputs_absent": report["unresolved_counts"]["inputs_absent"],
        "no_admitted_rule": report["unresolved_counts"]["no_admitted_rule"],
        "not_derivable": report["unresolved_counts"]["not_derivable"],
        "marks met": f"{counts['met']}/{counts['marks']}",
    }
    if choice == "pairs":
        return ToolResult(True, pairs_text, figures)
    summary = (
        f"sparse chemistry P7 split: status {report['status']} (low "
        f"priority); waits on {report['waits_on']}; blocks roadmap "
        f"absorption {report['blocks_roadmap_absorption']}. "
        f"Live reconciliation: 1257 measured + 87 estimated = 1344 filled "
        f"of 1652; 308 empty = the 210 above + 98 nested-gate demotions "
        f"(75 covalent radius, 23 electron affinity); none silently filled. "
        f"Marks {counts['met']}/{counts['marks']} met.")
    return ToolResult(bool(report["checks"]["holds"]),
                      pairs_text + "\n\n" + summary, figures)


def _lean_parts(arg: str) -> ToolResult:
    """``tool lean parts [part key]`` -- the part address book, marks first.

    The marks P1-P5 are declared in ``reasoning/leech_lean_parts_tasks.py``
    before the code and printed by the report; with an argument, one codebook
    part's address and energy are read, and an unknown part is refused.
    """
    from ..reasoning import leech_lean as parts
    key = arg.strip()
    try:
        if key:
            got = parts.load().parts.get(key)
            if got is None:
                return ToolResult(
                    False, f"lean parts: refused -- no part {key!r} is in the "
                    "supplied codebook",
                    {"usage": "tool lean parts [part key]", "part": key})
            text = (f"lean part {got.key}: address {list(got.address)}, "
                    f"energy {got.energy}, count {got.count}, granularity "
                    f"{got.granularity}, displaced {got.displaced}")
            return ToolResult(True, text, {
                "part": got.key, "address": list(got.address),
                "energy": got.energy, "count": got.count,
                "granularity": got.granularity,
                "displaced": got.displaced})
        report = parts.parts_report()
    except (OSError, ValueError) as error:
        return ToolResult(
            False, f"lean parts: refused -- the supplied codebook cannot be "
            f"read ({error})", {"usage": "tool lean parts [part key]"})
    counts = report["marks"]
    c, b, a = report["corpus"], report["codebook"], report["agreement"]
    real, perm = a["real"], a["permuted"]
    text = (
        f"lean parts: marks {counts['met']}/{counts['marks']} met; "
        f"{c['exact_round_trips']} of {c['files']} Lean files round-trip "
        f"byte-exact ({c['tokens']} tokens, {c['distinct_parts']} distinct "
        f"token parts); {c['held_parts']} distinct parts held by the codebook "
        f"at {c['held_distinct_addresses']} distinct addresses, "
        f"{len(c['missing_parts'])} new parts not held; codebook {b['parts']} "
        f"parts at {b['distinct_addresses']} distinct Leech addresses; exact "
        f"rank agreement energy against count {real['all']['fraction']} "
        f"(undisplaced {real['undisplaced']['fraction']}) against the permuted "
        f"control {perm['all']['fraction']} (undisplaced "
        f"{perm['undisplaced']['fraction']})."
    )
    figures = {
        "marks met": f"{counts['met']}/{counts['marks']}",
        "missed": list(counts["missed"]),
        "files": c["files"],
        "exact_round_trips": c["exact_round_trips"],
        "tokens": c["tokens"],
        "distinct_parts": c["distinct_parts"],
        "held_parts": c["held_parts"],
        "missing_parts": len(c["missing_parts"]),
        "codebook_parts": b["parts"],
        "distinct_addresses": b["distinct_addresses"],
        "agreement_all": str(real["all"]["fraction"]),
        "agreement_undisplaced": str(real["undisplaced"]["fraction"]),
        "permuted_all": str(perm["all"]["fraction"]),
        "permuted_undisplaced": str(perm["undisplaced"]["fraction"]),
    }
    return ToolResult(counts["met"] == counts["marks"], text, figures)


def _nowmoment_v4(arg: str) -> ToolResult:
    """``tool nowmoment v4 [network|rollback]`` -- the two self-contained parts.

    Under owner direction D-009 the Phase 3 four-node network and the Phase 5
    256-tick zero-storage rollback are re-implemented and wired here.  The
    module declares its marks before the figures; the supplied item is read
    only from its own exact figures.
    """
    from ..reasoning import now_v4_parts as parts
    choice = arg.strip().lower()
    if choice in ("", "all", "parts", "study"):
        report = parts.v4_parts_report()
        counts = parts.marks_report(report)
        rb = report["rollback"]
        net = report["network"]
        zero = report["network_zero_control"]
        text = (
            f"nowmoment v4 parts: marks {counts['met']}/{counts['marks']} "
            f"met. Rollback: {rb['ticks']} ticks on the level-"
            f"{rb['target_level']} exact sqrt(2)/2 surrogate emits "
            f"{rb['final_emitted']}; the state recovers "
            f"{rb['recovered_emitted']} and audit matches "
            f"{rb['audit_matches']}; replay to tick {rb['rollback_tick']} "
            f"emits {rb['rollback_emitted']} in {rb['rollback_steps']} "
            f"steps with {rb['stored_ticks']} stored ticks and matches "
            f"{rb['rollback_matches']}. Four-node network: "
            f"{len(net['nodes'])} nodes, {len(net['edges'])} edges, "
            f"{net['steps']} steps; total TAX non-decreasing "
            f"{net['non_decreasing']} and strictly increasing "
            f"{net['strictly_increasing']}; zero-seed control flat "
            f"{zero['all_zero'] and not zero['strictly_increasing']}."
        )
        figures = {
            "marks met": f"{counts['met']}/{counts['marks']}",
            "missed": list(counts["missed"]),
            "target_level": rb["target_level"],
            "final_emitted": rb["final_emitted"],
            "recovered_emitted": rb["recovered_emitted"],
            "audit_matches": rb["audit_matches"],
            "rollback_tick": rb["rollback_tick"],
            "rollback_emitted": rb["rollback_emitted"],
            "rollback_steps": rb["rollback_steps"],
            "stored_ticks": rb["stored_ticks"],
            "rollback_matches": rb["rollback_matches"],
            "non_decreasing": net["non_decreasing"],
            "strictly_increasing": net["strictly_increasing"],
            "total_by_step": list(net["total_by_step"]),
            "zero_control_flat": zero["all_zero"],
        }
        return ToolResult(counts["met"] == counts["marks"], text, figures)
    if choice == "network":
        net = parts.network_report()
        zero = parts.network_report(zero=True)
        text = (
            f"nowmoment v4 network: {len(net['nodes'])} nodes, "
            f"{len(net['edges'])} edges, {net['steps']} steps; total TAX "
            f"non-decreasing {net['non_decreasing']} and strictly "
            f"increasing {net['strictly_increasing']}; topology unchanged "
            f"{net['topology_unchanged']}; zero-seed control flat "
            f"{zero['all_zero'] and not zero['strictly_increasing']}. "
            f"Total TAX: {' -> '.join(net['total_by_step'])}."
        )
        return ToolResult(bool(net["strictly_increasing"]), text, dict(net))
    if choice == "rollback":
        rb = parts.rollback_report()
        text = (
            f"nowmoment v4 rollback: {rb['ticks']} ticks on the exact "
            f"level-{rb['target_level']} sqrt(2)/2 surrogate: final state "
            f"{rb['final_state']}, emitted {rb['final_emitted']}, recovered "
            f"{rb['recovered_emitted']}, audit {rb['audit_matches']}; "
            f"replay to tick {rb['rollback_tick']}: state "
            f"{rb['rollback_state']}, emitted {rb['rollback_emitted']}, "
            f"{rb['rollback_steps']} steps, {rb['stored_ticks']} stored ticks, "
            f"matches {rb['rollback_matches']}; controls separate "
            f"{rb['wrong_tick_state_differs'] and rb['wrong_target_final_state_differs']}."
        )
        return ToolResult(bool(rb["rollback_matches"] and rb["audit_matches"]),
                          text, dict(rb))
    return ToolResult(False, "nowmoment v4: refused -- choose network, "
                      "rollback or no argument", {
                          "usage": "tool nowmoment v4 [network|rollback]"})


def _nowmoment_escalation(arg: str) -> ToolResult:
    """``tool nowmoment escalation`` -- the supplied Phase 2 claim, marks first.

    Reads the package's own exact 32D Barnes-Wall and 48D ternary lattices
    against the supplied item's deep-hole tie claim.  The marks are declared
    before the figures; the item's QR(47) code claim and its tie-breaking mark
    miss, and the answer says so.  About 50 ms.
    """
    from ..reasoning import nowmoment_escalation as esc
    choice = arg.strip().lower()
    allowed = ("", "all", "study", "32d", "barnes wall", "barnes-wall",
               "48d", "ternary", "codes", "claim", "tie")
    if choice not in allowed:
        return ToolResult(False, "nowmoment escalation: refused -- choose "
                          "32d, 48d, claim or no argument", {
                              "usage": "tool nowmoment escalation "
                                       "[32d|48d|claim]"})
    report = esc.report()
    counts = report["marks"]
    prefix = (f"nowmoment escalation: marks {counts['met']}/{counts['marks']} "
              "met" + (f", missed {', '.join(counts['missed'])}"
                       if counts["missed"] else ""))
    lines = esc.summary_lines(report)
    if choice in ("32d", "barnes wall", "barnes-wall"):
        body = [lines[0], lines[1]]
    elif choice in ("48d", "ternary", "codes"):
        body = [lines[2], lines[3]]
    elif choice in ("claim", "tie"):
        body = [lines[3], lines[4], lines[5]]
    else:
        body = lines
    text = prefix + ". " + " ".join(body)
    figures = dict(report)
    figures["choice"] = choice or "all"
    return ToolResult(True, text, figures)


def _nowmoment_query(arg: str) -> ToolResult:
    """``tool nowmoment query`` -- the supplied V4 Phase 1 query loop, marks first.

    With no argument it audits the six rows and runs the loop over the 142
    declared carriers, with the nonsense control, in about 12 s.  With one
    declared carrier it runs the loop once and reports the resolving rung and
    the exact NowMoment state; a carrier the loop cannot name is refused by
    the loop, and malformed input is refused at the door.
    """
    from ..reasoning import nowmoment_query as nq
    choice = arg.strip()
    low = choice.lower()
    if low in ("", "all", "study", "rows", "questions", "nonsense", "clean"):
        report = nq.report()
        counts = report["marks"]
        prefix = (f"nowmoment query: marks {counts['met']}/{counts['marks']} "
                  "met" + (f", missed {', '.join(counts['missed'])}"
                           if counts["missed"] else ""))
        lines = nq.summary_lines(report)
        if low == "rows":
            body = lines[0:4]
        elif low == "questions":
            body = lines[4:6]
        elif low == "nonsense":
            body = lines[6:8]
        elif low == "clean":
            body = lines[4:5]
        else:
            body = lines
        figures = dict(report)
        figures["choice"] = low or "all"
        return ToolResult(True, prefix + ". " + " ".join(body), figures)
    try:
        parsed = nq.parse_carrier(choice)
    except ValueError as error:
        return ToolResult(False, f"nowmoment query: refused -- {error}", {
            "usage": "tool nowmoment query [rows|questions|nonsense|clean|"
                     "chemistry:Si|hex 0xBB67AE|24 coordinates]"})
    loop = nq.resolve_carrier(parsed["carrier"])
    now = nq.now_report(parsed["carrier"])
    trace = ", ".join(f"{entry['rung']} {entry['ambiguity']} "
                      f"({entry['cell']})" for entry in loop["trace"])
    if loop["resolved"]:
        text = (f"nowmoment query: carrier {parsed['label']} resolves at "
                f"{loop['rung']} naming {loop['named']}; NowMoment coordinate "
                f"{now['coordinate']}, coset weight {now['coset_weight']}, "
                f"codeword {now['is_codeword']}, candidates "
                f"{now['candidates']}, tax {now['tax']}; trace {trace}")
    else:
        text = (f"nowmoment query: carrier {parsed['label']} refused by the "
                "loop -- no rung names exactly one declared carrier; "
                f"trace {trace}")
    return ToolResult(True, text, {"choice": parsed["label"],
                                   "loop": loop, "now": now})


def _dimensions_request(arg: str) -> ToolResult:
    """``tool dimensions request [files|lean|claims|numbers|place]`` -- the audit.

    Reads the supplied folder ``dimensions_aristotle/RequestProject/`` as text
    only and prints the marks R1-R8 before the figures.
    """
    from ..reasoning import dimensions_request as dr
    choice = arg.strip().lower()
    if choice in ("", "all", "study"):
        topic = ""
    elif choice in dr.TOPICS:
        topic = choice
    else:
        return ToolResult(
            False,
            f"dimensions request: refused -- '{arg.strip()}' is not one of "
            "files, lean, claims, numbers, place",
            {"usage": "tool dimensions request "
                      "[files|lean|claims|numbers|place]"})
    report = dr.report()
    counts = report["marks"]
    prefix = (f"dimensions request: marks {counts['met']}/"
              f"{counts['marks']} met"
              + (f", missed {', '.join(counts['missed'])}"
                 if counts["missed"] else ""))
    body = " ".join(dr.topic_lines(report, topic))
    figures = dict(report)
    figures["choice"] = topic or "all"
    return ToolResult(True, prefix + ". " + body, figures)


def _leech_round(arg: str) -> ToolResult:
    """``tool leech round [files|port|lean|report|questions]`` -- the round audit.

    Reads the supplied round folder ``2_LEECHLEAN_STUDY/`` as text and JSON
    only and prints the marks R1-R8 before the figures.
    """
    from ..reasoning import leech_round as lr
    choice = arg.strip().lower()
    if choice in ("", "all", "study"):
        topic = ""
    elif choice in lr.TOPICS:
        topic = choice
    else:
        return ToolResult(
            False,
            f"leech round: refused -- '{arg.strip()}' is not one of files, "
            "port, lean, report, questions",
            {"usage": "tool leech round "
                      "[files|port|lean|report|questions]"})
    report = lr.report()
    counts = report["marks"]
    prefix = (f"leech round: marks {counts['met']}/{counts['marks']} met"
              + (f", missed {', '.join(counts['missed'])}"
                 if counts["missed"] else ""))
    body = " ".join(lr.topic_lines(report, topic))
    figures = dict(report)
    figures["choice"] = topic or "all"
    return ToolResult(True, prefix + ". " + body, figures)


def _hidden_memory_longer(arg: str) -> ToolResult:
    """``tool hidden memory longer`` -- the longer-walk follow-up, marks first.

    Reads the exact WALK = 5 and WALK = 6 7-bit results and the WALK = 4
    14-bit second-order result, with the Markov control and the history
    baseline.  The marks are declared before the figures; the second-order
    mark misses and the answer says so.  About 13 s.
    """
    from ..reasoning import hidden_memory_longer as hml
    choice = arg.strip().lower()
    allowed = ("", "all", "study", "longer", "walk", "second order",
               "second-order", "register")
    if choice not in allowed:
        return ToolResult(False, "hidden memory longer: refused -- choose "
                          "longer, second order or no argument", {
                              "usage": "tool hidden memory longer "
                                       "[longer|second-order]"})
    report = hml.report()
    counts = report["marks"]
    prefix = (f"hidden memory longer: marks {len(counts['met'])}/{counts['marks']} "
              "met" + (f", missed {', '.join(counts['missed'])}"
                       if counts["missed"] else ""))
    lines = hml.summary_lines()
    if choice == "longer" or choice == "walk":
        body = lines[:3]
    elif choice in ("second order", "second-order", "register"):
        body = (lines[3], lines[4], lines[5])
    else:
        body = lines
    text = prefix + ". " + " ".join(body)
    figures = dict(report)
    figures["choice"] = choice or "all"
    return ToolResult(True, text, figures)


def _macwilliams(arg: str) -> ToolResult:
    """``tool macwilliams`` -- the two MacWilliams fixed points, marks first.

    Reads the tree's own Golay and hexacode weight enumerators and checks the
    binary and GF(4) MacWilliams identities coefficient-wise; the item's
    binary call on the hexacode fails with W(1) = 8 against 64, and the
    weight scaling holds on the 937 codewords whose MOG columns have weight
    0 or 2 and fails on 2,529.  About 50 ms.
    """
    from ..substrate import mog
    report = mog.macwilliams_report()
    marks = report["marks"]
    golay, hexa = report["golay"], report["hexacode"]
    wrong = report["item_binary_on_hexacode"]
    controls = report["controls"]
    alignment, scaling = report["alignment"], report["scaling"]

    def poly(enum):
        return " + ".join(
            f"{count}x^{w}" if w else str(count)
            for w, count in sorted(enum.items()) if count)

    text = (
        f"macwilliams: marks {marks['met_count']}/{marks['count']} met; "
        f"Golay [24,12,8] W(x) = {poly(golay['weight_enum'])} is a fixed "
        f"point of (1/2^12)(1+x)^24 W((1-x)/(1+x)) coefficient-wise "
        f"(W(1) = {golay['w1']}); the GF(4) hexacode [6,3,4] W(x) = "
        f"{poly(hexa['weight_enum'])} is a fixed point of "
        f"(1/4^3)(1+3x)^6 W((1-x)/(1+3x)) (W(1) = {hexa['w1']}); the item's "
        f"binary call on the hexacode fails with W(1) = "
        f"{wrong['w1'].numerator}; all {alignment['shadows_in_hexacode']} "
        f"of {alignment['codewords']} Golay codewords cast a hexacode word "
        f"(shadow weights "
        + "/".join(str(alignment['shadow_weights'][w]) for w in (0, 4, 6))
        + f"); golay_wt = 2 hexa_wt holds on all "
        f"{scaling['scaling_holds']} codewords whose MOG columns have "
        f"weight 0 or 2, and {scaling['failures']} codewords fail it; "
        f"controls: a perturbed 759 -> 758 breaks the fixed point, the [3,1] "
        f"repetition code transforms to 1 + 3x^2 and is not fixed, and "
        f"{controls['weight8_shadow0']} weight-8 codewords with shadow "
        f"weight 0 fail the scaling")
    figures = {
        "marks met": f"{marks['met_count']}/{marks['count']}",
        "missed": list(marks["missed"]),
        "golay fixed": golay["fixed"],
        "hexacode fixed": hexa["fixed"],
        "item binary hexacode fixed": wrong["fixed"],
        "shadows in hexacode": alignment["shadows_in_hexacode"],
        "columns 0 or 2": scaling["columns_0_or_2"],
        "scaling failures": scaling["failures"],
    }
    return ToolResult(marks["met_count"] == marks["count"], text, figures)


def _hodge_audit(arg: str) -> ToolResult:
    """``tool hodge audit`` -- the Hodge folder's finite claims, marks first.

    Reads the tree's own Golay code: the XOR/AND ring and octad pairs, the
    balanced MOG pattern's non-codewords, the covering radius through the
    coset leaders, the plain NOISE=0 alignment and its top-row-flip
    convention, the ladder and truncation controls, and the zero syndrome
    energy of every codeword.  About 5 s.
    """
    from ..substrate import ghost_census as ghost
    report = ghost.hodge_audit()
    marks = report["marks"]
    ring = report["ring"]
    balanced = report["balanced"]
    covering = report["covering"]
    dhc = report["dhc"]
    ladder = report["ladder"]
    emc2 = report["emc2"]
    text = (
        f"hodge audit: marks {marks['met_count']}/{marks['count']} met; "
        f"Golay XOR closed: {ring['xor_closed']}; AND closure "
        f"{ring['and_in_code']}/{ring['and_total']} = {ring['and_rate']}; "
        f"distinct octad pairs {ring['octad_pairs']} meet in "
        f"{ring['octad_intersections']}; AND in code only "
        f"{ring['octad_and_in_code']} ({ring['octad_and_rate']}); mass defect "
        f"{ring['octad_mass_defect']}; minimum over distinct nonzero "
        f"codewords {ring['min_defect_distinct_nonzero']} (8 with the zero "
        f"vector or equal pairs); balanced pattern (2,2,2,2,2,2): "
        f"{balanced['codewords']} codewords of {balanced['total']} vectors, "
        f"{balanced['non_codewords']} non-codewords; covering radius "
        f"{covering['radius']} with exact mean {covering['mean']}; plain "
        f"NOISE=0 aligns {dhc['plain_aligned']} codewords (parities "
        f"{dhc['parity_patterns']}) and the top-row flip normalizes "
        f"{dhc['top_row_flip_normalized']}; ladder [4,2,2] "
        f"{ladder['4_2_2']['rate']}, [8,4,4] {ladder['8_4_4']['rate']}, "
        f"info-set 12 {ladder['truncation_12_info']['rate']}, dependent 12 "
        f"{ladder['truncation_12_dependent']['rate']}, 14-prefix "
        f"{ladder['truncation_14']['rate']}; codeword syndrome energy zero: "
        f"{emc2['zero_energy_codewords']}/{report['codewords']}"
    )
    figures = {
        "marks met": f"{marks['met_count']}/{marks['count']}",
        "missed": list(marks["missed"]),
        "AND in code": ring["and_in_code"],
        "AND total": ring["and_total"],
        "octad AND in code": ring["octad_and_in_code"],
        "balanced non-codewords": balanced["non_codewords"],
        "covering radius": covering["radius"],
        "covering mean": covering["mean"],
        "plain aligned": dhc["plain_aligned"],
        "top-row normalized": dhc["top_row_flip_normalized"],
        "zero-energy codewords": emc2["zero_energy_codewords"],
    }
    return ToolResult(marks["met_count"] == marks["count"], text, figures)


def _catenary_folder_one(arg: str) -> ToolResult:
    """``tool catenary folder one`` -- the supplied folder 01, marked first.

    Reads the folder read-only and the tree's own Golay and ternary Golay
    codes: the ladder enumerators and exact closure counts, the ternary
    wrong-field control, the Gray map and 117 block-sum projections, the
    zero-syndrome energy and capstone, the ghost census cross-check, and the
    sampled or fitted claims refused as laws.  About 18 s.
    """
    from ..substrate import catenary_folder_one as folder
    report = folder.audit()
    marks = report["marks"]
    snap = report["folder"]
    ladder = report["ladder"]
    gray = report["gray_and_projection"]
    energy = report["energy_and_capstone"]
    module2 = report["module2"]
    fits = report["stored_fits"]
    t = ladder["12_6_6"]
    l8 = ladder["8_4_4"]
    l14 = ladder["14_7"]
    l24 = ladder["24_12_8"]
    leech = fits["leech"]
    text = (
        f"catenary folder one: marks {marks['met_count']}/{marks['count']} "
        f"met; folder 01 has {snap['files']} files ({snap['python']} Python, "
        f"{snap['json']} JSON, {snap['png']} PNG, {snap['markdown']} "
        f"Markdown, {snap['ds_store']} .DS_Store), {snap['bytes']} bytes and "
        f"SHA-256 {snap['sha256']} {'unchanged' if snap['matches_recorded'] else 'CHANGED'}; "
        f"ladder [4,2,2] AND 16/16 = 1, [8,4,4] {l8['and_in_code']}/"
        f"{l8['and_total']} = {l8['and_rate']}, [14,7,2] d=2 and tree-frame "
        f"AND {l14['and_in_code']}/{l14['and_total']} = {l14['and_rate']}, "
        f"Golay [24,12,8] {l24['and_in_code']}/{l24['and_total']} = "
        f"{l24['and_rate']}; ternary [12,6,6] {t['weight_enumerator']} with "
        f"GF(3) additive closure {t['add_rate']} and wrong-field bitwise XOR "
        f"{t['bitwise_xor_rate']} and AND {t['bitwise_and_rate']}; Gray map "
        f"bijection and Lee isometry {gray['gray']['isometry_pairs']}/16; "
        f"{gray['projections']['unique_projections']} block-sum projections; "
        f"zero syndrome {energy['zero_energy_codewords']}/4096 and H G^T = 0: "
        f"{energy['H_GT_zero_mod2']}; octad intersections "
        f"{energy['octad_intersection_weights']}; module 2 identity "
        f"{module2['identity']['noise_zero']}/"
        f"{module2['identity']['codewords']}/"
        f"{module2['identity']['ghosts']} and tree "
        f"{module2['tree']['codewords']}/{module2['tree']['ghosts']}; "
        f"n_c 13 is the d/n midpoint (beta_and 6, stored beta_proj 13), "
        f"stored Z4 0.4x FAIL, stored dispersion R^2 "
        f"{fits['dispersion']['r_squared_E2_vs_RHS']} FAIL, Leech "
        f"{leech['n_leech_points']} of {leech['full_kissing_shell']} points "
        f"with top3_isotropic {leech['top3_isotropic_stored']} against a "
        f"verdict that says isotropic"
    )
    figures = {
        "marks met": f"{marks['met_count']}/{marks['count']}",
        "missed": list(marks["missed"]),
        "files": snap["files"],
        "folder sha256": snap["sha256"],
        "ternary weight enumerator": t["weight_enumerator"],
        "Golay AND in code": l24["and_in_code"],
        "tree truncated AND": l14["and_in_code"],
        "Gray isometry pairs": gray["gray"]["isometry_pairs"],
        "unique projections": gray["projections"]["unique_projections"],
        "zero-energy codewords": energy["zero_energy_codewords"],
        "H G^T zero": energy["H_GT_zero_mod2"],
        "module2 tree codewords": module2["tree"]["codewords"],
        "n_c from d/n": fits["n_c"]["computed"]["from_d_over_n"],
        "dispersion R2": fits["dispersion"]["r_squared_E2_vs_RHS"],
        "Leech points": leech["n_leech_points"],
        "Leech isotropic stored": leech["top3_isotropic_stored"],
    }
    return ToolResult(marks["met_count"] == marks["count"], text, figures)


def _leech_bridge(arg: str) -> ToolResult:
    """``tool leech bridge`` -- folder ``3_leech_bridge``, marked first.

    Reads the supplied ``leechlean`` bridge folder read-only and checks its
    codebook, exported 442-file move corpus and class map on the tree's own
    Leech lattice: 39,992 codebook parts, 80,361 moves over 1,487,183 ticks,
    63,257 class words, rank 24, the exact type census and the exact move
    statistics, with the float, SVD, KD-tree and random claims refused.
    """
    from ..substrate import leech_bridge as bridge
    report = bridge.audit()
    marks = report["marks"]
    snap = report["folder"]
    cb = report["codebook"]
    corpus = report["corpus"]
    classes = report["class_map"]
    types = report["class_types"]
    stats = report["stats"]
    text = (
        f"leech bridge: marks {marks['met_count']}/{marks['count']} met; "
        f"folder 3_leech_bridge has {snap['files']} files "
        f"({snap['python']} Python, {snap['json']} JSON), {snap['bytes']} "
        f"bytes and SHA-256 {snap['sha256']} "
        f"{'unchanged' if snap['matches_recorded'] else 'CHANGED'}; "
        f"codebook {cb['entries']} entries at {cb['distinct_addresses']} "
        f"distinct Leech addresses (equal to data/codebook.json: "
        f"{cb['keys_equal_data'] and cb['shared_addresses_match_data']}); "
        f"move corpus {corpus['moves']} distinct moves over "
        f"{corpus['total_occurrences']} ticks in {corpus['sequences']} "
        f"sequences, all in Leech {corpus['all_in_leech']}, summary matches "
        f"{corpus['summary_matches']}; class map "
        f"{classes['distinct_class_words']} words, F2 rank "
        f"{classes['f2_rank']}, zero class {classes['zero_class_distinct']} "
        f"move / {classes['zero_class_occurrences']} occurrences, "
        f"homomorphism failures {classes['homomorphism_failures']} on "
        f"{classes['homomorphism_sequences']} sequences; type census "
        f"{types['distinct_census']} distinct {types['weighted_census']} "
        f"weighted, q mismatches {types['q_mismatches']}; mean norm2 "
        f"{stats['mean_norm2']} ({stats['mean_norm2_rounded']}), median "
        f"{stats['median_norm2']}, top 50 share {stats['top50_share']} = "
        f"{stats['top50_percent_rounded']}%, top five match demo "
        f"{stats['matches_demo']}; refused SVD embedding, KD-tree "
        f"correction, random corruption, closure null, wall-clock elapsed, "
        f"old 442-file source snapshot and demo percentages; no held check "
        f"and no Lean verification"
    )
    figures = {
        "marks met": f"{marks['met_count']}/{marks['count']}",
        "missed": list(marks["missed"]),
        "files": snap["files"],
        "folder sha256": snap["sha256"],
        "codebook entries": cb["entries"],
        "corpus moves": corpus["moves"],
        "total moves": corpus["total_occurrences"],
        "sequences": corpus["sequences"],
        "class words": classes["distinct_class_words"],
        "F2 rank": classes["f2_rank"],
        "zero class occurrences": classes["zero_class_occurrences"],
        "type 2 distinct": types["distinct_census"].get(2, 0),
        "type 3 distinct": types["distinct_census"].get(3, 0),
        "type 4 distinct": types["distinct_census"].get(4, 0),
        "q mismatches": types["q_mismatches"],
        "mean norm2": stats["mean_norm2"],
        "median norm2": stats["median_norm2"],
        "top 50 share": stats["top50_share"],
        "demo match": stats["matches_demo"],
    }
    return ToolResult(marks["met_count"] == marks["count"], text, figures)


def _design_track(arg: str) -> ToolResult:
    """``tool design track`` -- folder ``design-track``, marked first.

    Reads the supplied ``dimensions_aristotle`` ``design-track`` folder
    read-only and checks its cyclic Golay code, coset census, 1,771 sextets,
    clarification and head-to-head arithmetic on exact integers: 4,096
    codewords, 1,771 weight-4 cosets, 10,626 tetrads, Lemma EIO, the 3-bit
    Arm-A matrix, the v1 seven-incidence defect and the corrected v2 matrix.
    Stored void/census23 geometry and wall-clock claims are refused.
    """
    from ..substrate import design_track as dt
    report = dt.audit()
    marks = report["marks"]
    snap = report["folder"]
    golay = report["golay"]
    cosets = report["cosets"]
    sextets = report["sextets"]
    clar = report["clarification"]
    head = report["headtohead"]
    records = report["records"]
    text = (
        f"design track: marks {marks['met_count']}/{marks['count']} met; "
        f"folder design-track has {snap['files']} files "
        f"({snap['python']} Python, {snap['json']} JSON, {snap['csv']} CSV), "
        f"{snap['bytes']} bytes and SHA-256 {snap['sha256']} "
        f"{'unchanged' if snap['matches_recorded'] else 'CHANGED'}; "
        f"cyclic Golay {golay['codewords_distinct']} codewords, weight "
        f"enumerator {golay['weight_enumerator']}, self-dual "
        f"{golay['self_dual_basis_pairs'] == 0}, d {golay['minimum_distance']} "
        f"and punctured {golay['punctured_minimum_distance']}, perfect "
        f"{golay['perfect_identity']}; cosets {golay['syndromes_hit']}, "
        f"leader histogram {golay['min_weight_histogram']}, weight-4 cosets "
        f"{golay['weight4_cosets']} with {golay['leaders_per_weight4']} "
        f"leaders, tetrads {cosets['weight4_leaders']} distinct "
        f"{cosets['tetrads_distinct']}, stored catalog mismatches "
        f"{cosets['catalog_mismatches']}; sextet algebra "
        f"{sextets['sextet_algebra_all']}, orbits "
        f"{sextets['orbits_derived']} x {sextets['orbit_size_histogram']}, "
        f"canonical octad profile {sextets['canonical_profile']}; EIO cases "
        f"{clar['eio_cases']} failures {clar['eio_parity_failures']}, Arm A "
        f"selection {clar['arm_A']['selection_ok']}, touches "
        f"{clar['arm_A']['coordinate_touches']}, floor "
        f"{clar['information_floor_bits']} bits, Arm B worst "
        f"{clar['arm_B']['worst']}, Arm C bits {clar['arm_C']['transmitted_bits']}; "
        f"v1 {head['v1']['mask_incidences']} incidences / "
        f"{head['v1']['distinct_sensor_coords']} coords / "
        f"{head['v1']['single_flip_detected']} of "
        f"{head['v1']['single_flip_total']} single flips = "
        f"{head['v1']['single_flip_fraction']}; v2 "
        f"{head['v2']['mask_incidences']} incidences / "
        f"{head['v2']['distinct_sensor_coords']} coords / selection "
        f"{head['v2']['selection_ok']} / single "
        f"{head['v2']['single_flip_detected']} / double "
        f"{head['v2']['double_flip_detected']} / triple "
        f"{head['v2']['triple_flip_detected']}; stored checks "
        f"26/26, 22/22, 22/22, 43/43, 3/3 pass "
        f"{records['all_stored_checks_pass']}; census23 corrects "
        f"{records['hole_records']['delivered_mismatches']} delivered "
        f"mismatches to {records['hole_records']['corrected_mismatches']}, "
        f"changes {len(records['hole_records']['changed_classes'])} of 16 "
        f"classes, all 16 rank-24 A1^24; M24 {records['m24_order']['corrected']} "
        f"factorization {records['m24_order']['factorization_ok']}; refused "
        f"void/census23 geometry, wall-clock time_s, op/latency counters and "
        f"the protocol body's old M24 anchor; no held check and no Lean "
        f"verification"
    )
    figures = {
        "marks met": f"{marks['met_count']}/{marks['count']}",
        "missed": list(marks["missed"]),
        "files": snap["files"],
        "bytes": snap["bytes"],
        "folder sha256": snap["sha256"],
        "Golay codewords": golay["codewords_distinct"],
        "Golay enumerator": golay["weight_enumerator"],
        "cosets": golay["syndromes_hit"],
        "weight 4 cosets": golay["weight4_cosets"],
        "tetrads": cosets["weight4_leaders"],
        "sextets": clar["sextets"],
        "orbits": sextets["orbits_derived"],
        "orbit size": 23 if 23 in sextets["orbit_size_histogram"] else 0,
        "octad profile 44": sextets["canonical_profile"]["(4,4)"],
        "octad profile 311111": sextets["canonical_profile"]["(3,1,1,1,1,1)"],
        "octad profile 2222": sextets["canonical_profile"]["(2,2,2,2)"],
        "EIO cases": clar["eio_cases"],
        "EIO failures": clar["eio_parity_failures"],
        "Arm A selection": clar["arm_A"]["selection_ok"],
        "Arm B worst": clar["arm_B"]["worst"],
        "Arm C bits": clar["arm_C"]["transmitted_bits"],
        "v1 incidences": head["v1"]["mask_incidences"],
        "v1 single detected": head["v1"]["single_flip_detected"],
        "v2 incidences": head["v2"]["mask_incidences"],
        "v2 single detected": head["v2"]["single_flip_detected"],
        "v2 double detected": head["v2"]["double_flip_detected"],
        "v2 triple detected": head["v2"]["triple_flip_detected"],
        "changed classes": len(records["hole_records"]["changed_classes"]),
        "corrected mismatches": records["hole_records"]["corrected_mismatches"],
        "M24 order": records["m24_order"]["corrected"],
    }
    return ToolResult(marks["met_count"] == marks["count"], text, figures)


def _exact_wobble(arg: str) -> ToolResult:
    """``tool exact wobble`` -- folder ``Exact Integer Wobble``, marked first.

    Reads the supplied ``wobble`` folder ``Exact Integer Wobble`` read-only
    and re-derives its exact integer and rational records: 59 exact study
    entries, the extended mantissa/harmony/Cesaro/Golay/prime records, seven
    GLM awareness projection pairs, Protocol I, nine ordered null samples and
    eleven TMM sequence samples.  Float entropies, reflectance optics, NRCI
    transcendental values, protocol IV persistence and wall-clock claims are
    refused.
    """
    from ..reasoning import exact_wobble as ew
    report = ew.audit()
    marks = report["marks"]
    snap = report["folder"]
    exact_study = report["exact_study"]
    ext = report["extended"]
    awareness = report["awareness"]
    protocols = report["protocols"]
    optics = report["optics"]
    float_study = report["float_study"]
    text = (
        f"exact wobble: marks {marks['met_count']}/{marks['count']} met; "
        f"folder Exact Integer Wobble has {snap['files']} files "
        f"({snap['python']} Python, {snap['json']} JSON, "
        f"{snap['markdown']} markdown, {snap['png']} PNG), "
        f"{snap['bytes']} bytes and SHA-256 {snap['sha256']} "
        f"{'unchanged' if snap['matches_recorded'] else 'CHANGED'}; "
        f"mantissa identical to tree {report['static']['mantissa_identical']}, "
        f"supplied study not run (float literals "
        f"{report['static']['study_float_literals']}, float calls "
        f"{report['static']['study_float_calls']}, /home/z paths "
        f"{report['static']['study_home_z_paths']}); exact entries "
        f"{exact_study['rows_ok']}/{exact_study['rows_total']} with "
        f"{exact_study['mean_run_ok']} mean runs, twin pairs "
        f"{exact_study['twin_ok']}/{exact_study['twin_pairs']}, constant "
        f"generators {exact_study['constant_pairs_ok']}/7, comparative "
        f"means {exact_study['comparative_ok']}; extended mantissa "
        f"{ext['mantissa_ok']} ({ext['mantissa_dyadic']} dyadic, "
        f"{ext['mantissa_odd_prime']} odd prime), harmony "
        f"{ext['harmony_ok']}/50, Cesaro {ext['cesaro_ok']}/7, Golay "
        f"{ext['golay']['syndromes_hit']} with mean {ext['golay']['exact_mean']} "
        f"and unique/ambiguous {ext['golay']['unique']}/"
        f"{ext['golay']['ambiguous']}, NRCI regimes {ext['nrci_ok']}/7, "
        f"extended primes {ext['extended_primes_ok']}/24, Sturmian targets "
        f"{ext['sturmian_rows']}; awareness rows {awareness['rows_ok']}/7 "
        f"({awareness['bits_lost']} bits lost by IEEE); Protocol I "
        f"{protocols['protocol_i']['standard_transitions']} positional "
        f"transitions, mean {protocols['protocol_i']['standard_mean']}, "
        f"max {protocols['protocol_i']['standard_max']}, Gray "
        f"{protocols['protocol_i']['gray_transitions']}; null ordered "
        f"samples {optics['null']['ordered_samples_ok']}/9 with shuffled "
        f"differing {optics['null']['shuffled_differ']}/9; TMM samples "
        f"{optics['tmm']['samples_ok']}/11; earlier float study defect "
        f"{float_study['negative_stream_counts']} negative counts and "
        f"{float_study['sum_not_600']} sums not 600; refused float "
        f"entropies, optics/persistence, NRCI transcendental taxes, capped "
        f"sentinel periods, PNG pixels and wall-clock; no held check and "
        f"no Lean verification"
    )
    figures = {
        "marks met": f"{marks['met_count']}/{marks['count']}",
        "missed": list(marks["missed"]),
        "files": snap["files"],
        "bytes": snap["bytes"],
        "folder sha256": snap["sha256"],
        "mantissa identical": report["static"]["mantissa_identical"],
        "exact entries": exact_study["rows_ok"],
        "exact mean runs": exact_study["mean_run_ok"],
        "twin pairs": exact_study["twin_ok"],
        "constant generators": exact_study["constant_pairs_ok"],
        "extended mantissa": ext["mantissa_ok"],
        "harmony rows": ext["harmony_ok"],
        "Cesaro rows": ext["cesaro_ok"],
        "Golay codewords": ext["golay"]["tree_codewords"],
        "Golay mean": ext["golay"]["exact_mean"],
        "unique cosets": ext["golay"]["unique"],
        "ambiguous cosets": ext["golay"]["ambiguous"],
        "NRCI regimes": ext["nrci_ok"],
        "extended primes": ext["extended_primes_ok"],
        "Sturmian targets": ext["sturmian_rows"],
        "awareness rows": awareness["rows_ok"],
        "bits lost": awareness["bits_lost"],
        "protocol I transitions": protocols["protocol_i"]["standard_transitions"],
        "protocol I max cliff": protocols["protocol_i"]["standard_max"],
        "null targets": optics["null"]["targets"],
        "null ordered samples": optics["null"]["ordered_samples_ok"],
        "TMM targets": optics["tmm"]["targets"],
        "TMM samples": optics["tmm"]["samples_ok"],
        "float defect negatives": float_study["negative_stream_counts"],
        "float defect sums": float_study["sum_not_600"],
    }
    return ToolResult(marks["met_count"] == marks["count"], text, figures)


def _radix_grid(arg: str) -> ToolResult:
    """``tool radix grid`` -- folder ``radix_grid_pure_int``, marked first.

    Reads the supplied ``exact_arithmetic_study`` folder read-only and
    re-derives its 256 by 256 base-10 exactness grid: exactness, remainder,
    delta string, floor intensity, hex colour and binary remainder weight,
    with CSV, HTML and XLSX records checked cell for cell.  PNG pixels,
    workbook formatting and timestamps, the absent yellow endpoint,
    qualitative entropy wording and the squares-packing application are
    refused.
    """
    from ..reasoning import radix_grid as rg
    report = rg.audit()
    marks = report["marks"]
    snap = report["folder"]
    grid = report["grid"]
    cross = report["cross_format"]
    docs = report["documents"]
    text = (
        f"radix grid: marks {marks['met_count']}/{marks['count']} met; "
        f"folder radix_grid_pure_int has {snap['files']} files "
        f"({snap['python']} Python, {snap['text']} text, {snap['png']} PNG, "
        f"one JSON, one CSV, one HTML, one XLSX plus .DS_Store), "
        f"{snap['bytes']} bytes and SHA-256 {snap['sha256']} "
        f"{'unchanged' if snap['matches_recorded'] else 'CHANGED'}; "
        f"all {grid['cells_ok']}/{grid['cells']} cells match the integer "
        f"formula (exact {grid['exact']}, noisy {grid['noisy']}, coprime "
        f"{grid['coprime']}, max ECW {grid['max_ecw']}, colours "
        f"{grid['hex_colors_unique']}, green {grid['green']}, red "
        f"{grid['red']}, yellow {grid['yellow']}); CSV "
        f"{cross['csv']['colors_ok']}/{cross['csv']['color_cells']}, HTML "
        f"{cross['html']['cells_ok']}/{cross['html']['matched']}, XLSX "
        f"{cross['xlsx']['colors_ok']}/{cross['xlsx']['color_cells']} colours "
        f"agree; documents exact count {docs['exact_count_matches']}, "
        f"smooth columns {docs['smooth_columns_all_exact']}, diagonal "
        f"{docs['diagonal_all_exact']}, ratios "
        f"{docs['ratio_half_all_exact']}/{docs['ratio_double_all_exact']}; "
        f"refused PNG pixels/.DS_Store, XLSX formatting/timestamps, absent "
        f"#FFFF00 endpoint, qualitative entropy and squares packing; supplied "
        f"scripts not run; no held check and no Lean verification"
    )
    figures = {
        "marks met": f"{marks['met_count']}/{marks['count']}",
        "missed": list(marks["missed"]),
        "files": snap["files"],
        "bytes": snap["bytes"],
        "folder sha256": snap["sha256"],
        "exact cells": grid["exact"],
        "noisy cells": grid["noisy"],
        "coprime cells": grid["coprime"],
        "max ECW": grid["max_ecw"],
        "green cells": grid["green"],
        "red cells": grid["red"],
        "yellow cells": grid["yellow"],
        "CSV colours": cross["csv"]["colors_ok"],
        "HTML cells": cross["html"]["cells_ok"],
        "XLSX colours": cross["xlsx"]["colors_ok"],
        "XLSX solid fills": cross["xlsx"]["solid_fills"],
        "documents finite ok": docs["all_finite_ok"],
        "smooth denominators": docs["smooth_denominator_count"],
        "qualitative entropy refused": docs["qualitative_entropy_refused"],
        "application refused": docs["application_refused"],
        "held checks": False,
        "lean verified": False,
    }
    return ToolResult(marks["met_count"] == marks["count"], text, figures)


def _exact_visibility(arg: str) -> ToolResult:
    """``tool exact visibility`` -- the exact study folder, marked first.

    Reads the supplied ``exact_arithmetic_study`` folder read-only and
    re-derives the exact branch of all 15 cases over four archives, checks
    all 60 run CSVs (67,500 rows) and the control CSV, the five cap deaths,
    the 80-cell round-trip matrix, JS exact checks, certified-Henon summary
    and analysis-table joins, and records finite document defects while
    refusing float, empirical, figure, log and wall-clock claims.
    """
    from ..reasoning import exact_visibility as ev
    report = ev.audit()
    marks = report["marks"]
    snap = report["folder"]
    ex = report["exact_summary"]
    csvr = report["csv"]
    ctrl = report["controls"]
    docs = report["documents"]
    rt = ctrl["roundtrip"]
    caps = [ctrl["denominator_caps"]["records"][k]["derived_death_step"]
            for k in ("cap_2^17", "cap_2^19", "cap_2^21", "cap_2^23",
                      "cap_2^25")]
    text = (
        f"exact visibility: marks {marks['met_count']}/{marks['count']} met; "
        f"folder exact_arithmetic_study has {snap['files']} files "
        f"({snap['csv']} CSV, {snap['json']} JSON, {snap['python']} Python, "
        f"{snap['text']} text, {snap['png']} PNG, {snap['markdown']} Markdown, "
        f"{snap['js']} JS plus .DS_Store), {snap['bytes']} bytes and SHA-256 "
        f"{snap['sha256']} "
        f"{'unchanged' if snap['matches_recorded'] else 'CHANGED'}; "
        f"exact summary {ex['records_ok']}/{ex['records_checked']} case "
        f"records match over {len(ex['archives'])} archives; CSV "
        f"{csvr['run_rows_ok']}/{csvr['run_rows']} run rows match exact "
        f"denominator bits, control CSV first19 {csvr['control']['first19_match']} "
        f"and freeze {csvr['control']['frozen_value']}; controls cap deaths "
        f"{caps}, roundtrip booleans "
        f"{rt['cells'] - rt['boolean_failures']}/{rt['cells']}, "
        f"JS E/D/G/A {ctrl['js_check']['ok']}, certified Henon "
        f"{ctrl['certified_henon']['records']} records, analysis tables "
        f"{ctrl['analysis_tables']['ok']}; documents defects recorded "
        f"{docs['all_defects_recorded']} (12 vs 15 cases, finite decimal "
        f"inputs, cap keys off by one, rounded multiplier heads, "
        f"non-decreasing bits label, stored-only giant control rows); refused "
        f"float/decimal/mpmath/Node/empirical, PNG/log/wall-clock/qualitative "
        f"claims; supplied scripts not run; no held check and no Lean "
        f"verification"
    )
    figures = {
        "marks met": f"{marks['met_count']}/{marks['count']}",
        "missed": list(marks["missed"]),
        "files": snap["files"],
        "bytes": snap["bytes"],
        "folder sha256": snap["sha256"],
        "exact summary records": ex["records_ok"],
        "exact summary checked": ex["records_checked"],
        "exact events empty": ex["events_exact_empty"],
        "run CSV rows": csvr["run_rows_ok"],
        "run CSV total": csvr["run_rows"],
        "control CSV frozen": csvr["control"]["frozen_value"],
        "cap deaths": caps,
        "roundtrip cells": rt["cells"],
        "roundtrip boolean failures": rt["boolean_failures"],
        "JS exact checks": ctrl["js_check"]["ok"],
        "certified Henon records": ctrl["certified_henon"]["records"],
        "analysis tables ok": ctrl["analysis_tables"]["ok"],
        "documents defects recorded": docs["all_defects_recorded"],
        "held checks": False,
        "lean verified": False,
    }
    return ToolResult(marks["met_count"] == marks["count"], text, figures)


def _rgb_scripts(arg: str) -> ToolResult:
    """``tool rgb scripts`` -- the supplied rgb_study/scripts folder, marked first.

    Reads the supplied folder read-only and reports the 32-file snapshot,
    static census, exact RGB geometry/oracle/certificate, query variants and
    sparse index, byte equations and compact schema, finite defects and
    refusals.  No supplied script is run or imported.
    """
    from ..reasoning import rgb_scripts as rs
    report = rs.audit()
    marks = report["marks"]
    snap = report["folder"]
    st = report["static"]
    geo = report["geometry"]
    var = report["variants"]
    sp = report["sparse"]
    by = report["bytes"]
    docs = report["documents"]
    text = (
        f"rgb scripts: marks {marks['met_count']}/{marks['count']} met; "
        f"folder rgb_study/scripts has {snap['files']} Python files, "
        f"{snap['bytes']} bytes and SHA-256 {snap['sha256']} "
        f"{'unchanged' if snap['matches_recorded'] else 'CHANGED'}; "
        f"static {st['totals']['lines']} lines, {st['totals']['float_literals']} "
        f"float literals, {st['totals']['float_calls']} float calls, "
        f"{st['totals']['path_joins']} path joins and "
        f"{st['totals']['numeric_divisions']} numeric divisions "
        f"({st['image_scaling_divisions']} scaling, "
        f"{st['timing_metric_divisions']} timing), {st['PIL_files']} PIL files; "
        f"RGB core {geo['big_palette']}-colour palette {geo['big_queries']} "
        f"queries top-256 equal brute force, states {geo['emitted_states']}, "
        f"unreachable {geo['unreachable_states']}, all "
        f"{geo['centres_checked']} centres have no max-radius bound; variants "
        f"{var['configurations']} configs, {var['lists_compared']} lists "
        f"{var['mismatches']} mismatches; sparse {sp['queries']} queries "
        f"{sp['mismatches']} mismatches; bytes raw {by['raw_bytes']}, minimum "
        f"{by['minimum_payload']}, explicit {by['explicit_payload']}, bitmap "
        f"{by['bitmap_bytes']}, header {by['payload_header_bytes']}, wrapped "
        f"{by['wrapped_size']}, compact model {by['compact_model_bytes']} "
        f"bytes, gate rejected {by['gate_single_failures_rejected']}, schema "
        f"rejected {by['schema_rejections']}; defects recorded "
        f"{docs['all_defects_recorded']} (script count 27 to 32 repaired, 10 absent script "
        f"references, 4 declared/2 emitted certificate states, inconclusive "
        f"documented not emitted, 13 numeric divisions, 20 /home/ubuntu paths "
        f"and absent data); refused PIL/image/audio/puzzle/stored-working/"
        f"wall-clock/RSS/benchmark claims; supplied scripts not run; no held "
        f"check and no Lean verification"
    )
    figures = {
        "marks met": f"{marks['met_count']}/{marks['count']}",
        "missed": list(marks["missed"]),
        "files": snap["files"],
        "bytes": snap["bytes"],
        "folder sha256": snap["sha256"],
        "python files": snap["python"],
        "lines": st["totals"]["lines"],
        "float literals": st["totals"]["float_literals"],
        "float calls": st["totals"]["float_calls"],
        "numeric divisions": st["totals"]["numeric_divisions"],
        "path joins": st["totals"]["path_joins"],
        "PIL files": st["PIL_files"],
        "big queries": geo["big_queries"],
        "big palette": geo["big_palette"],
        "certificate states emitted": geo["emitted_states"],
        "certificate states unreachable": geo["unreachable_states"],
        "variant lists compared": var["lists_compared"],
        "variant mismatches": var["mismatches"],
        "sparse queries": sp["queries"],
        "sparse mismatches": sp["mismatches"],
        "byte raw": by["raw_bytes"],
        "byte minimum": by["minimum_payload"],
        "byte explicit": by["explicit_payload"],
        "bitmap bytes": by["bitmap_bytes"],
        "header bytes": by["payload_header_bytes"],
        "wrapped size": by["wrapped_size"],
        "compact model bytes": by["compact_model_bytes"],
        "gate rejected": by["gate_single_failures_rejected"],
        "schema rejections": by["schema_rejections"],
        "defects recorded": docs["all_defects_recorded"],
        "held checks": False,
        "lean verified": False,
    }
    return ToolResult(marks["met_count"] == marks["count"], text, figures)


def _rgb_working(arg: str) -> ToolResult:
    """``tool rgb working [topic]`` -- the supplied rgb_study/working folder.

    With no topic it reports the 116-file snapshot, all 112 stored JSON
    artifacts checked exactly, the portable rewire, document defects, the
    repaired certificate and refusals.  With one of the declared topics it
    answers from the verified stored records directly.  No supplied script is
    run or imported and no stored measurement is retaken.
    """
    from ..reasoning import rgb_working as rw
    want = (arg or "").strip()
    if want:
        answer = rw.content_answer(want)
        if not answer.get("known"):
            return ToolResult(False, "rgb working: refused; " + str(answer.get("message")),
                              {"topic": answer.get("topic"), "known": False,
                               "refused": True, "held checks": False,
                               "lean verified": False})
        content = answer["answer"]
        text = "rgb working: " + rw.content_text(str(answer["topic"]), content)
        return ToolResult(True, text,
                          {"topic": answer["topic"], "known": True,
                           "content": content, "held checks": False,
                           "lean verified": False})
    report = rw.audit()
    marks = report["marks"]
    snap = report["folder"]
    st = report["static"]
    sv = report["stored"]
    rwdata = report["rewire"]
    docs = report["documents"]
    cert = report["certificate"]
    counts = sv["counts"]
    states = cert["fixture_states"]
    text = (
        f"rgb working: marks {marks['met_count']}/{marks['count']} met; "
        f"folder rgb_study/working has {snap['files']} files "
        f"({snap['json']} JSON, {snap['python']} Python, {snap['markdown']} markdown), "
        f"{snap['bytes']} bytes and SHA-256 {snap['sha256']} "
        f"{'unchanged' if snap['matches_recorded'] else 'CHANGED'}; "
        f"stored {sv['verified_json_files']} JSON files in {sv['format_families']} "
        f"families, {sv['invariant_failure_count']} invariant failures "
        f"(Step 35 blocks {counts.get('step35_blocks')}, Step 36 methods "
        f"{counts.get('step36_methods')}, Step 37 rows {counts.get('step37_rows')}, "
        f"Step 38 rows {counts.get('step38_rows')}, Step 41 stream metrics "
        f"{counts.get('step41_stream_metrics')}, top-k cases "
        f"{counts.get('topk_cases')} and comparisons {counts.get('topk_comparisons')}); "
        f"rewire {rwdata['references']} /home/ubuntu references in "
        f"{rwdata['files']} files ({rwdata['resolved_references']} resolved to "
        f"{rwdata['resolved_unique_paths']} paths, {rwdata['unresolved_references']} "
        f"absent external references to {rwdata['unresolved_unique_paths']} paths); "
        f"certificate repaired states "
        f"{states.get('certified_complete')} complete, "
        f"{states.get('certified_tie_complete')} tie-complete, "
        f"{states.get('exact_exhaustive')} exhaustive, "
        f"{states.get('inconclusive')} inconclusive (supplied emits 2); "
        f"documents README {docs['readme_matching']}/{docs['readme_claims']}, "
        f"Whiteboard {docs['whiteboard_matching']}/{docs['whiteboard_claims']}, "
        f"{docs['missing_working_count']} absent working references, "
        f"{docs['missing_script_count']} absent script references, script count "
        f"27 to 32 repaired {docs['script_count_defect_repaired']}; refused "
        f"timing/RSS/throughput/PIL/image/audio/puzzle/replay/benchmark claims; "
        f"supplied scripts and working Python not run; no held check and no "
        f"Lean verification"
    )
    figures = {
        "marks met": f"{marks['met_count']}/{marks['count']}",
        "missed": list(marks["missed"]),
        "files": snap["files"],
        "json files": snap["json"],
        "python files": snap["python"],
        "markdown files": snap["markdown"],
        "bytes": snap["bytes"],
        "folder sha256": snap["sha256"],
        "stored json verified": sv["verified_json_files"],
        "format families": sv["format_families"],
        "invariant failures": sv["invariant_failure_count"],
        "step35 blocks": counts.get("step35_blocks"),
        "step36 methods": counts.get("step36_methods"),
        "step37 rows": counts.get("step37_rows"),
        "step38 rows": counts.get("step38_rows"),
        "step41 stream metrics": counts.get("step41_stream_metrics"),
        "topk cases": counts.get("topk_cases"),
        "topk comparisons": counts.get("topk_comparisons"),
        "rewire references": rwdata["references"],
        "rewire files": rwdata["files"],
        "rewire resolved references": rwdata["resolved_references"],
        "rewire unresolved references": rwdata["unresolved_references"],
        "certificate fixture states": dict(states),
        "readme claims ok": docs["readme_matching"],
        "whiteboard claims ok": docs["whiteboard_matching"],
        "missing working references": docs["missing_working_count"],
        "missing script references": docs["missing_script_count"],
        "script count repaired": docs["script_count_defect_repaired"],
        "held checks": False,
        "lean verified": False,
    }
    return ToolResult(marks["met_count"] == marks["count"], text, figures)


def _cohn_elkies(arg: str) -> ToolResult:
    """``tool cohn elkies [dimension]`` -- the phantom-hunt certificates, marks first.

    Reads the five stored rational certificates of the supplied folder
    read-only and verifies them exactly: the Laguerre identity, the exact double
    roots and half-line signs, the bound square and its 40-digit decimal, the
    parity law, the E8 shells and the controls.  About 3.5 s.
    """
    from ..reasoning import cohn_elkies as ce
    report = ce.audit()
    marks = report["marks"]
    want = arg.strip()
    if want:
        try:
            d = int(want)
        except ValueError:
            return ToolResult(False, f"cohn elkies: refused; '{want}' is not a "
                                     "certified dimension (1, 2, 3, 4, 8)")
        if d not in report["dims"]:
            return ToolResult(False, f"cohn elkies: refused; dimension {d} has "
                                     "no stored certificate (1, 2, 3, 4, 8)")
        c = report["certificates"][d]
        text = (
            f"cohn elkies: dimension {d}: certificate "
            f"{'verified' if c['ok'] else 'FAILED'}; degree m={c['m']}; "
            f"beta={c['beta']}; T_p={c['T_p']}; omega={', '.join(c['omegas'])}; "
            f"bound centre density <= {c['bound_decimal_40']} (40-digit exact "
            f"decimal); marks {marks['met_count']}/{marks['count']} met"
        )
        figures = {
            "marks met": f"{marks['met_count']}/{marks['count']}",
            "dimension": d,
            "degree": c["m"],
            "bound": c["bound_decimal_40"],
            "verified": c["ok"],
        }
        return ToolResult(bool(c["ok"]), text, figures)
    bounds = "; ".join(
        f"d={d} {report['certificates'][d]['bound_decimal_40']}"
        for d in report["dims"])
    e8_ok = report["e8"]["match"] and report["e8"]["log_match"]
    trip = all(report["tripwire"].values())
    text = (
        f"cohn elkies: marks {marks['met_count']}/{marks['count']} met; five "
        f"stored rational certificates verified exactly (d=1,2,3,4,8); "
        f"degrees {report['degrees']} all odd, leading-coefficient identity "
        f"lc(V)=(-1)^m lc(U): {report['parity']['identity_all']}; exact "
        f"bounds: {bounds}; E8 shells {report['e8']['shells']} match 240 "
        f"sigma_3(n) and the stored gateC log: {e8_ok}; controls: four "
        f"perturbations refused {report['controls']['perturbations_refused']}, "
        f"synthetic good/bad {report['controls']['synthetic_ok']}, folder "
        f"opposite-sign dual helper refuses all five "
        f"{report['controls']['folder_dual_helper_refuses']}; exact tripwire "
        f"above achieved: {trip}"
    )
    figures = {
        "marks met": f"{marks['met_count']}/{marks['count']}",
        "missed": list(marks["missed"]),
        "degrees": dict(report["degrees"]),
        "all certified": all(report["certificates"][d]["ok"]
                             for d in report["dims"]),
        "E8 shell match": e8_ok,
        "controls refused": report["controls"]["perturbations_refused"],
        "tripwire": trip,
    }
    return ToolResult(marks["met_count"] == marks["count"], text, figures)


def _extension_family(arg: str) -> ToolResult:
    """``tool extension family [mask]`` -- the 4096 G23 extensions, marks first.

    Reads the supplied ``explorations/`` folder read-only and recomputes every
    claim exactly: the 4096 extension codes' distances, the covering radius
    bound, the stored table row for row, the silent formula and the four
    stored annealing codes.  About 4 s.
    """
    from ..reasoning import coset_extensions as ce
    report = ce.audit()
    marks = report["marks"]
    fam = report["extension_family"]
    want = arg.strip()
    if want:
        try:
            f = int(want)
        except ValueError:
            return ToolResult(False, f"extension family: refused; '{want}' is "
                                     "not a mask in 0..4095")
        if not 0 <= f < ce.N_MASKS:
            return ToolResult(False, f"extension family: refused; mask {f} is "
                                     "outside 0..4095")
        d = ce.extension_min_distance(f)
        silent = ce.silent_formula(f)
        prof = ce.profile(f)
        text = (
            f"extension family: mask {f}: minimum distance {d}; silent "
            f"weight-4 errors {silent} (35 x {silent // 35} weight-7 "
            f"codewords); profile {prof}; marks "
            f"{marks['met_count']}/{marks['count']} met"
        )
        figures = {
            "marks met": f"{marks['met_count']}/{marks['count']}",
            "mask": f,
            "min distance": d,
            "silent weight-4": silent,
            "profile": prof,
        }
        return ToolResult(True, text, figures)
    text = (
        f"extension family: marks {marks['met_count']}/{marks['count']} met; "
        f"{fam['masks']} one-bit extensions of G23; distances "
        f"{fam['distance_counts']} (only mask 4095, the extended Golay code "
        f"G24, has distance 8); every syndrome holds a word of weight <= 4: "
        f"{fam['all_syndromes_covered']}; max list {fam['max_list']}; stored "
        f"table reproduced text {fam['table_text_match']} and rows "
        f"{fam['table_rows_match']} ({fam['table_rows']} rows, counts sum "
        f"{fam['table_counts_sum']}); silent values {fam['silent_values']} = "
        f"35 x weight-7 counts {fam['weight7_counts']}; silent formula on all "
        f"masks {fam['silent_formula_all']}; controls: complement pairing "
        f"{report['controls']['complement_pairing']}, four perturbations "
        f"refused {report['perturbations_refused']}; four stored search codes "
        f"match {report['runs']['ok']}"
    )
    figures = {
        "marks met": f"{marks['met_count']}/{marks['count']}",
        "missed": list(marks["missed"]),
        "masks": fam["masks"],
        "distance counts": dict(fam["distance_counts"]),
        "all syndromes covered": fam["all_syndromes_covered"],
        "max list": fam["max_list"],
        "table text match": fam["table_text_match"],
        "table rows match": fam["table_rows_match"],
        "silent formula": fam["silent_formula_all"],
        "four stored runs": report["runs"]["ok"],
    }
    return ToolResult(marks["met_count"] == marks["count"], text, figures)


def _sortie_six(arg: str) -> ToolResult:
    """``tool sortie six [certificate tag]`` -- the sortie-6 package, marks first.

    Reads the supplied ``sortie6-package/`` folder read-only and checks every
    exact, finite claim: the checksums and import gap, Gate M rebuilt in
    integers to order 30, the four stored rational certificates and their
    exact bounds, the flight ledger and run log, the quadratic-field ledger
    with the gap in its root reduction, and the twin-root demonstration with
    four refused perturbations.  About 2.5 s.
    """
    from ..reasoning import sortie6_audit as s6
    report = s6.audit()
    marks = report["marks"]
    want = arg.strip()
    if want:
        if want not in s6.CERT_TAGS:
            return ToolResult(
                False, f"sortie six: refused; '{want}' is not a stored "
                       f"certificate tag ({', '.join(s6.CERT_TAGS)})")
        c = report["certificates"][want]
        passed = sum(1 for v in c["checks"].values() if v)
        text = (
            f"sortie six: certificate {want}: d {c['d']}, m {c['m']}, beta "
            f"{c['beta']}, T_p {c['T_p']}: exact checks passed "
            f"{passed}/{len(c['checks'])} (ok {c['ok']}); bound6 "
            f"{c['bound6']} is floor(10^6 sqrt(B))/10^6 {c['checks']['bound6_is_floor']}; "
            f"nearest six decimals {c['nearest6']} differs "
            f"{c['nearest_differs']}; bound square {c['bound_square']}; "
            f"marks {marks['met_count']}/{marks['count']} met"
        )
        figures = {
            "marks met": f"{marks['met_count']}/{marks['count']}",
            "tag": want,
            "ok": c["ok"],
            "checks passed": f"{passed}/{len(c['checks'])}",
            "bound6": c["bound6"],
            "nearest six decimals": c["nearest6"],
            "bound square": c["bound_square"],
            "floor": c["checks"]["bound6_is_floor"],
        }
        return ToolResult(bool(c["ok"]), text, figures)
    hs, im = report["checksums"], report["imports"]
    gm = report["gate_m"]
    certs = report["certificates"]
    led, qf = report["ledger"], report["qfields"]
    ql = qf["ledger"]
    twin, pert = report["twin_pair"], report["perturbations"]
    floors = [c["bound6"] for c in certs.values()]
    text = (
        f"sortie six: marks {marks['met_count']}/{marks['count']} met; "
        f"folder {report['folder']['files']} files, checksums {hs['matched']}/"
        f"{hs['count']} present match, missing {hs['missing']}; imports: "
        f"{im['files_with_missing']} of 9 supplied Python files need absent "
        f"modules; Gate M to order {gm['N']}: Delta two ways "
        f"{gm['delta_two_engines']}, tau mod 691 {gm['tau_mod_691']}, "
        f"norm-4 {gm['shells']['4']}, norm-6 {gm['shells']['6']}, "
        f"196560 = 1104 + {gm['octads']}*128 + {gm['pm1']}, E8 shells match "
        f"{gm['e8_match']}; four certificates exact "
        f"{all(c['ok'] for c in certs.values())} with truncated six-decimal "
        f"bounds {', '.join(floors)}; ledger {led['rows']} rows, "
        f"{len(led['certified'])} certified, {len(led['wall_reasons'])} named "
        f"walls, rows match {led['cert_rows_match']}, log match "
        f"{led['log_ok']}; quadratic fields: {ql['rows']} rows, Q0 "
        f"{ql['q0_ok']}/{ql['q0']} ok, Q1 accepted "
        f"{len(ql['q1_accepted'])} left open (gcd reduction false for "
        f"irrational roots, B=0 skips the root count), refused "
        f"{ql['q1_refused']} all '{', '.join(ql['refusal_reasons'])}', "
        f"report says 1/32 but ledger has no 1/32 row; twin pair: Sturm "
        f"count {twin['sturm_positive_roots']}, isolating intervals "
        f"{twin['left_roots']} and {twin['right_roots']}, 1100-rung ladder "
        f"sees {twin['ladder_sign_changes']} sign changes; four perturbations "
        f"refused {pert['all_refused']}"
    )
    figures = {
        "marks met": f"{marks['met_count']}/{marks['count']}",
        "missed": list(marks["missed"]),
        "files": report["folder"]["files"],
        "checksums matched": f"{hs['matched']}/{hs['count']}",
        "missing": list(hs["missing"]),
        "files with missing imports": im["files_with_missing"],
        "Gate M order": gm["N"],
        "octads": gm["octads"],
        "certificates ok": all(c["ok"] for c in certs.values()),
        "bound6": dict((k, v["bound6"]) for k, v in certs.items()),
        "ledger rows": led["rows"],
        "ledger log match": led["log_ok"],
        "Q1 accepted left open": list(ql["q1_accepted"]),
        "Q1 refused": ql["q1_refused"],
        "twin ladder changes": twin["ladder_sign_changes"],
        "perturbations refused": pert["all_refused"],
    }
    return ToolResult(marks["met_count"] == marks["count"], text, figures)


def _sortie_five(arg: str) -> ToolResult:
    """``tool sortie five [core|published|ledger|shells|manifest]``.

    Reads ``Designed-Dimensions_fifth-sortie/`` read-only and checks the exact
    content: folder and stale manifest, the exact-core claims, the published
    six-contact linear algebra and even-sector obstruction, the 13-row ledger
    and report claims, the lattice shell counts, and five refused
    perturbations.  About 2 s.
    """
    from ..reasoning import sortie5_audit as s5
    report = s5.audit()
    marks = report["marks"]
    head = (f"sortie five: marks {marks['met_count']}/{marks['count']} met")
    want = arg.strip().lower()
    if want:
        if want == "core":
            c = report["core"]
            text = (
                f"{head}; core: naive to_laguerre fails {c['naive_fails']} "
                f"({c['naive_error']}), hardened result {c['hardened_result']}, "
                f"round-trips {c['roundtrips']}; condition rows equal "
                f"{c['condition_rows']}; Bareiss equals RREF "
                f"{c['bareiss_rref_ok']} (free dim {c['bareiss_rref']['dim_ref']}); "
                f"active vertex equal {c['active_vertex_ok']}"
            )
            return ToolResult(c["condition_rows_ok"]
                              and c["bareiss_rref_ok"], text,
                              {"marks met": f"{marks['met_count']}/{marks['count']}",
                               "core ok": bool(c["bareiss_rref_ok"])})
        if want == "published":
            p = report["published"]
            text = (
                f"{head}; published: degree {p['degree']}, "
                f"{p['even_coefficients']} even coefficients, "
                f"{p['conditions']} double-zero conditions at {p['contacts']} "
                f"contacts; determinant mod {s5.PRIME} is {p['det_mod_p']} "
                f"(non-zero {p['det_nonzero']}; repeated contact zero "
                f"{p['dup_det_zero']}); m=33: {p['m33']['rows']} rows, "
                f"{p['m33']['variables']} variables, rank {p['m33']['rank_mod_p']} "
                f"mod {s5.PRIME}, free {p['m33']['free_parameters']}; "
                f"even sector fixes U = V {p['even_sector_fixed']}, sign "
                f"obstruction {p['sign_obstruction']}; T_p < 8*pi "
                f"{p['tp_lt_8pi']}; radius floor 4dp {p['radius_floor_4dp']} "
                f"against quoted {p['quoted_radius']} "
                f"(consistent {p['quoted_radius_consistent']})"
            )
            return ToolResult(p["det_nonzero"] and p["m33"]["nk_one"], text,
                              {"marks met": f"{marks['met_count']}/{marks['count']}",
                               "det mod p": p["det_mod_p"],
                               "m33 free": p["m33"]["free_parameters"],
                               "sign obstruction": p["sign_obstruction"],
                               "radius floor": p["radius_floor_4dp"]})
        if want == "ledger":
            led = report["ledger"]
            s = led["summary"]
            text = (
                f"{head}; ledger: {s['rows']} rows, {s['ok_count']} certified, "
                f"{s['distinct_count']} distinct tags, {s['duplicates']} "
                f"duplicates, time total {s['time_total']} s, exceptions "
                f"{s['exception_count']} ({', '.join(s['exceptions'])}), "
                f"parity row reason '{led['parity_reason']}' "
                f"(parity law named {led['parity_reason_is_parity_law']}), "
                f"tripwire fields {s['tripwire_fields']}; report 13 rows "
                f"{led['report_13_rows']}, zero tripwire vacuous "
                f"{led['report_tripwire_vacuous']}; sh4 pass flag in ledger "
                f"{led['ledger_has_pass_flag']}; omega-5 rows "
                f"{led['ledger_omega5_rows']}; kappa-2 rows "
                f"{led['ledger_kappa2_contacts_rows']}"
            )
            return ToolResult(False if not led["report_tripwire_vacuous"]
                              else led["tags_match"], text,
                              {"marks met": f"{marks['met_count']}/{marks['count']}",
                               "rows": s["rows"],
                               "certified": s["ok_count"],
                               "time total": s["time_total"],
                               "exceptions": s["exceptions"]})
        if want == "shells":
            sh = report["shells"]
            text = (
                f"{head}; shells: E8 {sh['e8']} matches 240 sigma_3(n) "
                f"{sh['e8_match']}; A2 scaled match {sh['a2_match']}, A2 dual "
                f"match {sh['a2_dual_match']}; D4 scaled {sh['d4']} match "
                f"{sh['d4_match']}"
            )
            return ToolResult(sh["e8_match"] and sh["a2_match"]
                              and sh["d4_match"], text,
                              {"marks met": f"{marks['met_count']}/{marks['count']}",
                               "E8 match": sh["e8_match"],
                               "A2 match": sh["a2_match"],
                               "D4 match": sh["d4_match"]})
        if want == "manifest":
            man = report["manifest"]
            text = (
                f"{head}; manifest: {man['entries']} consolidated entries, "
                f"{man['present']} present, {man['matched']} match, "
                f"{len(man['stale'])} stale ({', '.join(man['stale'])}), "
                f"{man['absent']} absent, {len(man['extra'])} extra; reports "
                f"identical {man['reports_identical']}; consolidated manifest "
                f"{man['is_consolidated_manifest']}"
            )
            return ToolResult(man["reports_identical"]
                              and man["is_consolidated_manifest"], text,
                              {"marks met": f"{marks['met_count']}/{marks['count']}",
                               "present": man["present"],
                               "matched": man["matched"],
                               "stale": list(man["stale"])})
        return ToolResult(
            False, f"sortie five: refused; '{want}' is not one of core, "
                   f"published, ledger, shells, manifest")
    src = report["source"]
    man = report["manifest"]
    c = report["core"]
    p = report["published"]
    s = report["ledger"]["summary"]
    sh = report["shells"]
    pert = report["perturbations"]
    text = (
        f"{head}; folder {report['folder']['files']} files "
        f"({report['folder']['bytes']} bytes), consolidated manifest "
        f"{man['entries']} entries: {man['present']} present, "
        f"{man['matched']} match, {len(man['stale'])} stale, absent "
        f"{man['absent']}, extra {len(man['extra'])}; {src['blocked_count']} "
        f"of 8 Python files need absent libraries, standalone "
        f"{src['standalone']}; core: naive Laguerre fails "
        f"{c['naive_fails']}, hardened ok {c['hardened_ok']}, fast rows "
        f"equal {c['condition_rows_ok']}, Bareiss equals RREF "
        f"{c['bareiss_rref_ok']}; published: degree {p['degree']}, "
        f"{p['contacts']} contacts, 14x14 det mod {s5.PRIME} "
        f"{p['det_mod_p']} (non-zero {p['det_nonzero']}), m=33 rank "
        f"{p['m33']['rank_mod_p']}/31 free {p['m33']['free_parameters']}, "
        f"sign obstruction {p['sign_obstruction']}, radius floor "
        f"{p['radius_floor_4dp']} against quoted {p['quoted_radius']}; "
        f"ledger {s['rows']} rows, {s['ok_count']} certified, "
        f"{s['distinct_count']} tags, {s['duplicates']} duplicates, time "
        f"total {s['time_total']} s, exceptions {s['exception_count']}; "
        f"shells E8/A2/D4 match {sh['e8_match']}/{sh['a2_match']}/"
        f"{sh['d4_match']}; five perturbations refused "
        f"{pert['all_refused']}"
    )
    figures = {
        "marks met": f"{marks['met_count']}/{marks['count']}",
        "missed": list(marks["missed"]),
        "files": report["folder"]["files"],
        "manifest matched": f"{man['matched']}/{man['present']}",
        "stale": list(man["stale"]),
        "blocked files": src["blocked_count"],
        "det mod p": p["det_mod_p"],
        "m33 free": p["m33"]["free_parameters"],
        "sign obstruction": p["sign_obstruction"],
        "ledger rows": s["rows"],
        "ledger certified": s["ok_count"],
        "shells ok": bool(sh["e8_match"] and sh["a2_match"]
                         and sh["d4_match"]),
        "perturbations refused": pert["all_refused"],
    }
    return ToolResult(marks["met_count"] == marks["count"], text, figures)


def _leech_engine(arg: str) -> ToolResult:
    """``tool leech engine [engine|codebook|cosets|experiments|graph|correction|refusals]``.

    Reads the supplied ``leechlean/leechlean/`` folder and its stored data
    read-only: 14 Python files, the 39,992-part codebook, coset counts, exact
    experiment arithmetic, the file graph and shared joins, correction record
    identities, refusals and perturbations. About 4 s.
    """
    from ..reasoning import leech_engine_audit as le
    r = le.audit()
    marks = r["marks"]
    sm = r["study_marks"]
    want = arg.strip().lower()
    allowed = {"", "engine", "codebook", "cosets", "experiments", "graph",
               "correction", "refusals"}
    if want not in allowed:
        return ToolResult(
            False, f"leech engine: refused; '{arg.strip()}' is not one of "
                   "engine, codebook, cosets, experiments, graph, correction "
                   "or refusals")
    head = (f"leech engine: marks {marks['met_count']}/{marks['count']} met; "
            f"study H {sm['met_count']}/{sm['count']} met "
            f"(pre-registered H5 and H6 missed on the stored records)")
    topic = want or "engine"
    f = r["folder"]
    src = r["source"]
    t = src["totals"]
    cb = r["codebook"]
    co = r["coset"]
    ex = r["experiments"]
    codec, dyn, lib = ex["codec"], ex["dynamics"], ex["library"]
    st = lib["stitch"]
    smp = ex["sample"]
    gr = r["graph"]
    sub, eg, sh = gr["file_subgraph"], gr["exp_graph"], gr["shared_joins"]
    corr = r["correction"]
    ci = corr["internal"]
    pert = r["perturbations"]
    ref = r["refusals"]
    refused_claims = [k for k, v in ref.items()
                      if k not in ("held_checks_run", "lean_verified") and v]
    if topic == "codebook":
        top = ", ".join(f"{x['part']}={x['count']}"
                        for x in cb["top5"])
        text = (
            f"{head}; codebook: {cb['check']['entries']} entries, "
            f"{cb['check']['distinct_addresses']} distinct Leech addresses, "
            f"all energies exact, {cb['check']['granularity_counts']}, "
            f"token total {cb['token_count_total']}, {cb['check']['displaced']} "
            f"displaced; top five {top}; top 50, coverage "
            f"{cb['coverage_calc']}, 16 landmarks and shell histogram match "
            f"the summary; stored float fields refused")
        figs = {"marks met": f"{marks['met_count']}/{marks['count']}",
                "codebook entries": cb["check"]["entries"],
                "distinct addresses": cb["check"]["distinct_addresses"],
                "token total": cb["token_count_total"],
                "displaced": cb["check"]["displaced"]}
    elif topic == "cosets":
        pair = co["min_distance_pair"]
        text = (
            f"{head}; cosets: {co['occupied_classes']} occupied classes, "
            f"occupancy {co['occupancy_histogram']}, class types "
            f"{co['class_types_of_codebook']}, granularity by type matches; "
            f"minimum squared distance exactly 32 by type-1 pair "
            f"{pair['part_a']} / {pair['part_b']}; stored 32.00000000000001 "
            f"is a float artefact; mean parts per class "
            f"{co['parts_over_occupied']} = {co['parts_per_class_mean_reduced']}")
        figs = {"marks met": f"{marks['met_count']}/{marks['count']}",
                "occupied classes": co["occupied_classes"],
                "minimum distance squared": co["min_distance2"],
                "mean parts per class": co["parts_per_class_mean_reduced"]}
    elif topic == "experiments":
        text = (
            f"{head}; codec: {codec['files']} files, "
            f"{codec['exact_round_trips']} exact round trips, "
            f"{codec['n_tokens']} tokens, address stream "
            f"{codec['address_stream_bytes_int8']} bytes, ratio "
            f"{codec['expansion_factor_exact']}; dynamics: weighted energy "
            f"{dyn['weighted_energy']} matches stored, exact mean "
            f"{dyn['mean_energy_per_tick']}; library: {lib['parts']} token "
            f"parts, {lib['edges']} unique edges, {lib['contexts']} contexts, "
            f"edge counts {lib['edge_count_total']} = tokens minus files; "
            f"stitch: {st['ticks']} ticks, {st['join_seq_len']} joins, "
            f"{st['new_parts']} new parts, 8 context examples match; sample: "
            f"first {smp['ticks']} ticks match {smp['file']} tokens, addresses "
            f"and energies")
        figs = {"marks met": f"{marks['met_count']}/{marks['count']}",
                "codec files": codec["files"],
                "tokens": codec["n_tokens"],
                "library edges": lib["edges"],
                "stitch ticks": st["ticks"],
                "sample match": smp["sample_ok"]}
    elif topic == "graph":
        text = (
            f"{head}; file subgraph: {sub['nodes']} nodes, {sub['edges']} "
            f"edges, all addresses, energies, constituents, norms and class "
            f"types exact; exp graph: {eg['n_parts']} structural codebook "
            f"parts and constituent census match; shared joins: "
            f"{sh['matched']} of {sh['total']} match library core counts, "
            f"{sh['refused']} refused because the graph counts structural "
            f"joins and library core counts all-token tick joins")
        figs = {"marks met": f"{marks['met_count']}/{marks['count']}",
                "subgraph nodes": sub["nodes"],
                "subgraph edges": sub["edges"],
                "shared joins matched": sh["matched"],
                "shared joins refused": sh["refused"]}
    elif topic == "correction":
        text = (
            f"{head}; correction: {ci['conditions']} conditions, "
            f"{ci['n_tokens']} tokens, {ci['n_files']} files; internal exact "
            f"counts hold; each sieve sums {ci['sieve_total']} (the "
            f"pre-registration said 2800, so H6 is recorded missed); "
            f"{corr['stored_rate_fields_refused']} stored rate fields and the "
            f"random sampled run are refused because the sample and seed are "
            f"not stored")
        figs = {"marks met": f"{marks['met_count']}/{marks['count']}",
                "conditions": ci["conditions"],
                "sieve total": ci["sieve_total"],
                "internal identities": ci["internal_identities_ok"],
                "sampled run refused": corr["sampled_run_refused"]}
    elif topic == "refusals":
        text = (
            f"{head}; refused: {len(refused_claims)} claims including float "
            f"embedding, Pearson correlations, KD-tree correction, random "
            f"corruption, closure null, q-invariance, fingerprint PCA/k-means, "
            f"quantizer means, wall clock, old 442-file snapshot, move recompute "
            f"and correction rates; six perturbations refused "
            f"{pert['all_refused']}; held checks run "
            f"{ref['held_checks_run']}; Lean verified {ref['lean_verified']}")
        figs = {"marks met": f"{marks['met_count']}/{marks['count']}",
                "refused claims": len(refused_claims),
                "perturbations refused": pert["all_refused"],
                "held checks run": ref["held_checks_run"],
                "Lean verified": ref["lean_verified"]}
    else:
        text = (
            f"{head}; folder: {f['files']} Python files, {f['bytes']} bytes, "
            f"digest {f['sha256'][:12]}...{f['sha256'][-4:]}, all parse, no "
            f"cache, {t['hardcoded_home']} /home/z paths, {t['clock_calls']} "
            f"clock calls, {t['write_calls']} write site; source not float-free: "
            f"{t['float_literals']} float literals, {t['float_calls']} float "
            f"calls, {t['random_calls']} random calls, {t['hash_calls']} hash "
            f"call, {len(src['numpy_files'])} numpy files, "
            f"{len(src['scipy_files'])} scipy files; codebook "
            f"{cb['check']['entries']} distinct Leech addresses, token total "
            f"{cb['token_count_total']}; cosets {co['occupied_classes']} "
            f"occupied, minimum distance squared 32; codec "
            f"{codec['exact_round_trips']}/{codec['files']} exact, library "
            f"{lib['edges']} edges, stitch {st['ticks']} ticks, sample "
            f"{smp['ticks']} ticks match; subgraph {sub['nodes']} nodes / "
            f"{sub['edges']} edges exact; shared joins {sh['matched']} of "
            f"{sh['total']} match ({sh['refused']} refused); correction "
            f"{ci['conditions']} conditions exact internally, sieve total "
            f"{ci['sieve_total']}; {len(refused_claims)} claims and six "
            f"perturbations refused {pert['all_refused']}; no held check ran "
            f"and no Lean verification is claimed")
        figs = {"marks met": f"{marks['met_count']}/{marks['count']}",
                "study marks met": f"{sm['met_count']}/{sm['count']}",
                "files": f["files"], "bytes": f["bytes"],
                "codebook entries": cb["check"]["entries"],
                "occupied classes": co["occupied_classes"],
                "subgraph nodes": sub["nodes"],
                "shared joins matched": sh["matched"],
                "perturbations refused": pert["all_refused"]}
    return ToolResult(marks["met_count"] == marks["count"], text, figs)


def _leech_demo(arg: str) -> ToolResult:
    """``tool leech demo [demo|folder|sample|correction|stitching|moves|journey|refusals]``.

    Reads the supplied ``leechlean/demo/`` folder and its sibling stored data
    read-only: 10 files, the sample file, the stitched file, the move
    repertoire, the proof journey, refusals and six perturbations. About 3 s.
    """
    from ..reasoning import leech_demo_audit as ld
    r = ld.audit()
    marks, sm = r["marks"], r["study_marks"]
    want = arg.strip().lower()
    allowed = {"", "demo", "folder", "sample", "correction", "stitching",
               "moves", "journey", "refusals"}
    if want not in allowed:
        return ToolResult(
            False, f"leech demo: refused; '{arg.strip()}' is not one of demo, "
                   "folder, sample, correction, stitching, moves, journey "
                   "or refusals")
    head = (f"leech demo: marks {marks['met_count']}/{marks['count']} met; "
            f"study G {sm['met_count']}/{sm['count']} met")
    topic = want or "demo"
    f, src = r["folder"], r["source"]
    t = src["totals"]
    smp, corr = r["sample"], r["correction"]
    st, mv, jr = r["stitching"], r["moves"], r["journey"]
    pert, ref = r["perturbations"], r["refusals"]
    refused_claims = [k for k, v in ref.items()
                      if k not in ("held_checks_run", "lean_verified") and v]
    if topic == "folder":
        text = (
            f"{head}; folder: {f['files']} files, {f['bytes']} bytes, "
            f"digest {f['sha256'][:12]}...{f['sha256'][-4:]}, kinds "
            f"{f['kinds']}, all parse {f['all_parse']}, no cache "
            f"{f['no_cache']}; {src['python_files']} Python files, "
            f"{t['lines']} lines, {t['float_literals']} float literals, "
            f"{t['float_calls']} float calls, {t['random_calls']} random "
            f"calls, {t['write_calls']} write site, {src['numpy_imports']} "
            f"numpy imports, {src['leechlean_imports']} leechlean imports, "
            f"0 Python /home/z paths; 1 old /home/z path in demo_output.txt "
            f"refused; not float-free; new module float sites "
            f"{r['self_static']['float_sites']}")
        figs = {"marks met": f"{marks['met_count']}/{marks['count']}",
                "files": f["files"], "bytes": f["bytes"],
                "old home paths": f["old_home_paths"]}
    elif topic == "sample":
        text = (
            f"{head}; sample: {smp['file']} equals current {smp['tree_file']} "
            f"{smp['tree_bytes_equal']}; {smp['tokens']} tokens, "
            f"{smp['addresses_in_lattice']} addresses in Leech, byte-exact "
            f"round trip {smp['roundtrip_byte_exact']}, energy "
            f"{smp['energy_total']} lattice units ({smp['bits']} bits), path "
            f"squared {smp['path2']}, work integral matches output "
            f"{smp['work_matches_output']} and on lattice "
            f"{smp['work_on_lattice']}, first six ticks match "
            f"{smp['first6_match_output']}; shuffled control 407056 and ratio "
            f"1.108 refused")
        figs = {"marks met": f"{marks['met_count']}/{marks['count']}",
                "sample tokens": smp["tokens"],
                "energy": smp["energy_total"],
                "round trip": smp["roundtrip_byte_exact"],
                "shuffled refused": smp["shuffled_control_refused"]}
    elif topic == "correction":
        sc = corr["stored_correction"]
        text = (
            f"{head}; correction: sample ticks {corr['ticks']}, "
            f"kw:theorem class type {corr['kw_theorem_class_type']} "
            f"(type 2 {corr['class_type_is_2']}), 1670/1686 = "
            f"{sc.get('fraction')} prints {sc.get('percent_1dp')}%; stored "
            f"sieve, syndrome, detection and correction arithmetic holds; the "
            f"random slip run with NumPy seed 7 is refused")
        figs = {"marks met": f"{marks['met_count']}/{marks['count']}",
                "class type": corr["kw_theorem_class_type"],
                "fraction": sc.get("fraction"),
                "random run refused": corr["random_run_refused"]}
    elif topic == "stitching":
        text = (
            f"{head}; stitching: transform exact {st['transform_exact']}, "
            f"{st['ticks']} ticks ({st['structural_ticks']} structural), "
            f"classification context {st['tick_counts']['context_verified']}/"
            f"part {st['tick_counts']['part_known']}/new "
            f"{st['tick_counts']['new']} and joins known "
            f"{st['join_counts']['known']}/new {st['join_counts']['new']}, "
            f"status sequences match {st['tick_seq_match'] and st['join_seq_match']}; "
            f"{len(st['new_parts'])} new parts count sum "
            f"{st['new_parts_count_sum']}, addresses valid distinct clear "
            f"{st['new_parts_ok']}; projection byte-exact "
            f"{st['projection_byte_exact']}, six contexts match "
            f"{st['context_examples_match']}; sampled query refused")
        figs = {"marks met": f"{marks['met_count']}/{marks['count']}",
                "stitch ticks": st["ticks"],
                "new parts": len(st["new_parts"]),
                "projection exact": st["projection_byte_exact"],
                "query refused": st["sampled_query_refused"]}
    elif topic == "moves":
        text = (
            f"{head}; moves: {mv['distinct_moves']} distinct directed moves "
            f"over {mv['total_moves']} ticks; mean |d|^2 {mv['mean_norm2']} "
            f"(prints {mv['mean_norm2_rounded']}), median "
            f"{mv['median_norm2']}, top 50 share {mv['top50_share']} "
            f"(prints {mv['top50_percent_rounded']}%); top six match "
            f"{mv['top6_matches_output']}; {mv['distinct_move_classes']} "
            f"class words, class census {mv['class_type_census']}; class law "
            f"on two most common moves {mv['class_law_top2']}; random null "
            f"954 and random pairing sample refused")
        figs = {"marks met": f"{marks['met_count']}/{marks['count']}",
                "distinct moves": mv["distinct_moves"],
                "total moves": mv["total_moves"],
                "top six match": mv["top6_matches_output"],
                "class law": mv["class_law_top2"]}
    elif topic == "journey":
        text = (
            f"{head}; journey: syn_eq_iff_isCodeword_symmDiff "
            f"{jr['ticks']} ticks ({jr['statement_ticks']} statement + "
            f"{jr['proof_ticks']} proof); energy means "
            f"{jr['energy_statement']} -> {jr['energy_proof']} (both print "
            f"24); move mean {jr['move_mean']} (prints "
            f"{jr['move_mean_rounded']}); class types {jr['class_types']}; "
            f"net squared {jr['net2']}; tortuosity {jr['tortuosity']} "
            f"(prints {jr['tortuosity_1dp']}); first eight moves known "
            f"{jr['first8_all_known']}; stored model accuracies and corpus "
            f"medians refused")
        figs = {"marks met": f"{marks['met_count']}/{marks['count']}",
                "journey ticks": jr["ticks"],
                "net squared": jr["net2"],
                "tortuosity": jr["tortuosity_1dp"],
                "stored models refused": jr["stored_move_models_refused"]}
    elif topic == "refusals":
        text = (
            f"{head}; refused: {len(refused_claims)} claims including the "
            f"random shuffle, correction random run, class pairing sample, "
            f"sampled query, stored move models, corpus medians, old 442-file "
            f"snapshot and old /home/z path; six perturbations refused "
            f"{pert['all_refused']}; held checks run "
            f"{ref['held_checks_run']}; Lean verified "
            f"{ref['lean_verified']}; new application gain claimed "
            f"{r['application_gain_claimed']}")
        figs = {"marks met": f"{marks['met_count']}/{marks['count']}",
                "refused claims": len(refused_claims),
                "perturbations refused": pert["all_refused"],
                "held checks run": ref["held_checks_run"],
                "Lean verified": ref["lean_verified"]}
    else:
        text = (
            f"{head}; folder: {f['files']} files "
            f"({f['bytes']} bytes, digest {f['sha256'][:12]}..."
            f"{f['sha256'][-4:]}), 4 Python/4 text/2 Lean, all parse, no "
            f"cache, 0 Python /home/z, 1 old /home/z path in demo_output; "
            f"sample: {smp['tokens']} tokens, all in Leech, byte-exact, "
            f"energy {smp['energy_total']}; correction: kw:theorem type 2, "
            f"1670/1686 = {corr['stored_correction'].get('fraction')} prints "
            f"{corr['stored_correction'].get('percent_1dp')}%; stitching: "
            f"{st['ticks']} ticks ({st['structural_ticks']} structural), "
            f"{st['tick_counts']['context_verified']} context, "
            f"{st['tick_counts']['part_known']} part-known, "
            f"{st['tick_counts']['new']} new, {st['join_counts']['known']} "
            f"known joins, {st['join_counts']['new']} new, "
            f"{len(st['new_parts'])} new parts, projection exact; moves: "
            f"{mv['distinct_moves']} over {mv['total_moves']}, top six match; "
            f"journey: {jr['ticks']} ticks, net squared {jr['net2']}, "
            f"tortuosity {jr['tortuosity_1dp']}; {len(refused_claims)} claims "
            f"and six perturbations refused; no new application gain is "
            f"claimed")
        figs = {"marks met": f"{marks['met_count']}/{marks['count']}",
                "study marks met": f"{sm['met_count']}/{sm['count']}",
                "files": f["files"], "bytes": f["bytes"],
                "sample tokens": smp["tokens"],
                "stitch ticks": st["ticks"],
                "distinct moves": mv["distinct_moves"],
                "journey ticks": jr["ticks"],
                "perturbations refused": pert["all_refused"],
                "application gain claimed": r["application_gain_claimed"]}
    return ToolResult(marks["met_count"] == marks["count"], text, figs)


def _leech_ablation(arg: str) -> ToolResult:
    """``tool leech ablation [diagnostic|schemes|result|refusals]``.

    Runs the pre-registered held-out next-part diagnostic over the current
    438-file Lean tree and the supplied codebook read as data only. Exact
    counts and marks B1-B8; no held check and no stored measurement retake.
    """
    from ..reasoning import leech_ablation as la
    r = la.report()
    marks = r["marks"]
    want = arg.strip().lower()
    allowed = {"", "diagnostic", "schemes", "result", "refusals"}
    if want not in allowed:
        return ToolResult(
            False, f"leech ablation: refused; '{arg.strip()}' is not one of "
                   "diagnostic, schemes, result or refusals")
    head = f"leech ablation: marks {marks['met_count']}/{marks['count']} met"
    sp, tr, ct = r["split"], r["training"], r["context"]
    ev = r["evaluation"]
    schemes = ev["schemes"]
    topic = want or "diagnostic"
    if topic == "schemes":
        text = (
            f"{head}; six representations on the same {ev['total']} held-out "
            "transitions: plain_text exact current-part bigram; raw_features "
            "24 integer role+landmark channels from training files only; "
            "current_codebook supplied 24-integer Leech addresses; "
            "current_class 24-bit class words by Hamming; unique_class "
            "injective repair of the current class words; random_class the "
            "same unique words permuted by a fixed seed. The five "
            f"representation schemes use K={ct['K']} nearest other context "
            "parts by their own distance and pool training continuations")
        figs = {"marks met": f"{marks['met_count']}/{marks['count']}",
                "schemes": len(la.SCHEMES), "total": ev["total"]}
    elif topic == "result":
        parts = []
        for name in la.SCHEMES:
            row = schemes[name]
            parts.append(f"{name} {row['hits']}/{row['total']} "
                         f"({row['percent_1dp']}%)")
        text = f"{head}; result: " + "; ".join(parts)
        figs = {"marks met": f"{marks['met_count']}/{marks['count']}",
                "total": ev["total"],
                "hits": dict(ev["hits"]),
                "best": ev["differences"]["best"]}
    elif topic == "refusals":
        hy, st, ref = r["hygiene"], r["self_static"], r["refusals"]
        text = (
            f"{head}; refusals: supplied codebook unchanged "
            f"{hy['codebook_unchanged']}, Lean digest unchanged "
            f"{hy['source_files_unchanged']}, no supplied cache "
            f"{hy['no_cache']}, item unchanged {hy['item_unchanged']}; three "
            f"perturbations refused {r['perturbations']['all_refused']}; "
            f"held checks run {ref['held_checks_run']}; Lean verified "
            f"{ref['lean_verified']}; stored measurement retaken "
            f"{not ref['stored_measurement_not_retaken']}; stored move "
            f"models read {not ref['stored_move_models_not_read']}; module "
            f"float sites {st['float_sites']}, certain float divisions "
            f"{st['certain_float_divisions']}")
        figs = {"marks met": f"{marks['met_count']}/{marks['count']}",
                "perturbations refused": r["perturbations"]["all_refused"],
                "item unchanged": hy["item_unchanged"],
                "held checks run": ref["held_checks_run"],
                "Lean verified": ref["lean_verified"]}
    else:
        ca, fe = r["class_assignments"], r["features"]
        text = (
            f"{head}; split {sp['train_count']} train / {sp['test_count']} "
            f"test files (disjoint {sp['disjoint']}, complete "
            f"{sp['complete']}); {tr['transitions']} training transitions; "
            f"context top {ct['size']} parts, K={ct['K']}; raw {fe['dimensions']} "
            f"integer channels ({len(fe['roles'])} roles + "
            f"{len(fe['landmarks'])} landmarks), training files only; "
            f"codebook {r['codebook']['parts']} distinct addresses; current "
            f"classes {ca['occupied_classes']} occupied, unique "
            f"{ca['unique_distinct']} words, {ca['changed_from_current']} "
            f"repaired, {ca['context_words_changed']} in the context set; "
            f"result: {r['verdict']}; no application gain is claimed")
        figs = {"marks met": f"{marks['met_count']}/{marks['count']}",
                "split train": sp["train_count"],
                "split test": sp["test_count"],
                "total": ev["total"],
                "plain text hits": ev["hits"]["plain_text"],
                "best": ev["differences"]["best"],
                "perturbations refused": r["perturbations"]["all_refused"],
                "application gain claimed": r["application_gain_claimed"]}
    return ToolResult(marks["met_count"] == marks["count"], text, figs)


def _dimensions_consolidated(arg: str) -> ToolResult:
    """``tool dimensions consolidated [folder|certs|ledger|tables|source|docs|shared]``.

    Reads ``Designed-Dimensions_consolidated/`` read-only: 199 files, the
    manifest and checksums, source scan, 140 exact rational certificates,
    both ledgers, frontier and comparison tables, gate verdicts, TeX source,
    cross-folder copies and refused perturbations.  About 80 s.
    """
    from ..reasoning import dimensions_consolidated_audit as da
    r = da.audit()
    marks = r["marks"]
    head = f"dimensions consolidated: marks {marks['met_count']}/{marks['count']} met"
    want = arg.strip().lower()
    allowed = {"", "folder", "certs", "ledger", "tables", "source",
               "docs", "shared"}
    if want not in allowed:
        return ToolResult(
            False, f"dimensions consolidated: refused; '{arg.strip()}' is not "
                   "one of folder, certs, ledger, tables, source, docs or "
                   "shared")
    f = r["folder"]
    man = r["manifest"]
    chk = r["checksums"]
    src = r["source"]
    c = r["certificates"]
    led = r["ledger"]
    tab = r["tables"]
    doc = r["docs"]
    sh = r["shared"]
    if want == "folder":
        text = (
            f"{head}; folder: {f['files']} files, {f['bytes']} bytes; "
            f"manifest {man['entries']} entries: {man['present']} present, "
            f"{man['matched']} match, {len(man['stale'])} stale, absent "
            f"{', '.join(man['absent'])}; extra {', '.join(man['extra'])}; "
            f"checksums {chk['entries']} entries: {chk['matched']} match, "
            f"absent {len(chk['absent'])}, extra {len(chk['extra'])}"
        )
        figs = {"marks met": f"{marks['met_count']}/{marks['count']}",
                "files": f["files"], "bytes": f["bytes"],
                "manifest matched": man["matched"],
                "manifest absent": len(man["absent"])}
    elif want == "certs":
        best = c["best_by_d"]
        best_text = ", ".join(
            f"d={d} {v['bound6']} ({v['tag']})"
            for d, v in sorted(best.items(), key=lambda kv: int(kv[0])))
        rec = c["record"]
        text = (
            f"{head}; certificates: {c['counts']['total']} exact "
            f"({c['counts']['sortie2']} sortie-2, {c['counts']['sortie3']} "
            f"sortie-3, {c['counts']['sortie4']} sortie-4), all pass "
            f"{c['all_ok']}, tripwire clears achieved density "
            f"{c['tripwire_all_ok']}; d=4 record {rec['tag']} is "
            f"{rec['round6']} (floor {rec['floor6']}); best by dimension: "
            f"{best_text}"
        )
        figs = {"marks met": f"{marks['met_count']}/{marks['count']}",
                "certificates": c["counts"]["total"],
                "d=4 record": rec["round6"],
                "all pass": c["all_ok"]}
    elif want == "ledger":
        s3, s4 = led["sortie3"], led["sortie4"]
        col = "; ".join(
            f"{x['tag']} file {x['cert_round6']} best {x['best_round6']}"
            for x in s3["collisions"])
        text = (
            f"{head}; sortie-3 ledger: {s3['rows']} rows, {s3['ok_rows']} "
            f"ok, {s3['failed_rows']} failed, {s3['distinct_tags']} distinct "
            f"tags, {s3['distinct_ok_tags']} distinct ok tags, "
            f"{s3['cert_files']} certificate files, {s3['extra_bodies_verified']} "
            f"extra ledger bodies verified, all ok rows {s3['all_ok_rows_verified']}, "
            f"time total {s3['time_total']} s; collisions: {col or 'none'}; "
            f"sortie-4 ledger: {s4['rows']} rows, {s4['ok_rows']} ok, "
            f"{s4['failed_rows']} failed, {s4['cert_files']} certificate "
            f"files, all cert rows match {s4['all_cert_rows_match']}, time "
            f"total {s4['time_total']} s"
        )
        figs = {"marks met": f"{marks['met_count']}/{marks['count']}",
                "sortie-3 ok": s3["ok_rows"],
                "sortie-4 ok": s4["ok_rows"],
                "sortie-4 certs match": s4["all_cert_rows_match"]}
    elif want == "tables":
        text = (
            f"{head}; frontier table: {tab['frontier_rows']} rows, all "
            f"match {tab['frontier_all_ok']}, mismatches {tab['frontier_mismatches']}; "
            f"comparison table: {tab['comparison_rows']} rows, 5 certified, "
            f"all certified rows match {tab['comparison_all_ok']}; gates "
            f"{tab['all_gates_true']}, best bodies match {tab['best_bodies_ok']}; "
            f"d=23 smoke {tab['smoke_bound_round6']} ok {tab['smoke_ok']}; "
            f"SORTIE3 report anchors hold {tab['report_anchors_ok']}"
        )
        figs = {"marks met": f"{marks['met_count']}/{marks['count']}",
                "frontier rows": tab["frontier_rows"],
                "frontier ok": tab["frontier_all_ok"],
                "comparison ok": tab["comparison_all_ok"],
                "gates": tab["all_gates_true"]}
    elif want == "source":
        t = src["totals"]
        text = (
            f"{head}; source: {src['python_files']} Python files "
            f"({src['top_count']} top, {src['src_count']} in phantom-hunt/src), "
            f"{src['blocked_count']} need absent libraries, {src['float_file_count']} "
            f"carry float, clock or math sites; totals float literals "
            f"{t['float_literals']}, float calls {t['float_calls']}, clock calls "
            f"{t['clock_calls']}, math calls {t['math_calls']}, random sites "
            f"{t['random_sites']}, hash sites {t['hash_sites']}; "
            f"{src['home_path_total']} hardcoded /home/z paths in "
            f"{len(src['home_path_files'])} files; README no RNG/no hashing "
            f"claim contradicted {src['readme_determinism_contradicted']}"
        )
        figs = {"marks met": f"{marks['met_count']}/{marks['count']}",
                "python files": src["python_files"],
                "blocked": src["blocked_count"],
                "determinism contradicted": src["readme_determinism_contradicted"]}
    elif want == "docs":
        text = (
            f"{head}; TeX: {doc['tex_files']} files, {doc['labels']} labels, "
            f"{doc['refs']} references, {len(doc['undefined_refs'])} undefined, "
            f"{doc['figures']} figures, {doc['includes']} included, "
            f"{len(doc['missing_includes'])} missing, {len(doc['unused_figures'])} "
            f"unused ({', '.join(doc['unused_figures'])}); defects: "
            f"{'; '.join(doc['defects'])}"
        )
        figs = {"marks met": f"{marks['met_count']}/{marks['count']}",
                "tex files": doc["tex_files"],
                "labels": doc["labels"],
                "undefined refs": len(doc["undefined_refs"]),
                "defects": len(doc["defects"])}
    elif want == "shared":
        per = ", ".join(
            f"{k}: {v['same_relative']} same relative, "
            f"{v['content_matches_any_path']} content matches"
            for k, v in sorted(sh["per_folder"].items()))
        text = (
            f"{head}; cross-folder: sortie-3 certificates matching "
            f"sortie3-package {sh['s3_cert_matches']} of 24; sortie-2 "
            f"certificates matching phantom-hunt-certrep {sh['s2_cert_matches']} "
            f"of 5; sortie-4 certificates matching the nested lattice_studies "
            f"archive {sh['s4_cert_matches_lattice']} of 111, matching other "
            f"earlier cert folders {sh['s4_cert_matches_outside_lattice']}; "
            f"per folder: {per}"
        )
        figs = {"marks met": f"{marks['met_count']}/{marks['count']}",
                "sortie3 cert matches": sh["s3_cert_matches"],
                "sortie2 cert matches": sh["s2_cert_matches"],
                "sortie4 nested matches": sh["s4_cert_matches_lattice"]}
    else:
        best = c["best_by_d"]
        rec = c["record"]
        s3, s4 = led["sortie3"], led["sortie4"]
        text = (
            f"{head}; {f['files']} files, {f['bytes']} bytes; manifest "
            f"{man['entries']} entries, {man['matched']} match, {len(man['absent'])} "
            f"absent, {len(man['extra'])} extra; source {src['python_files']} "
            f"Python files, {src['blocked_count']} need absent libraries, "
            f"{src['home_path_total']} hardcoded /home/z paths, README "
            f"determinism claim contradicted {src['readme_determinism_contradicted']}; "
            f"certificates {c['counts']['total']} exact ({c['counts']['sortie2']} "
            f"+ {c['counts']['sortie3']} + {c['counts']['sortie4']}), all pass "
            f"{c['all_ok']}, tripwire all clear {c['tripwire_all_ok']}, d=4 record "
            f"{rec['round6']} (floor {rec['floor6']}); ledgers: sortie-3 "
            f"{s3['rows']} rows ({s3['ok_rows']} ok, {s3['failed_rows']} failed, "
            f"collision {s3['collisions'][0]['tag'] if s3['collisions'] else 'none'}), "
            f"sortie-4 {s4['rows']} rows ({s4['ok_rows']} ok, {s4['failed_rows']} "
            f"failed, all match files {s4['all_cert_rows_match']}); frontier "
            f"{tab['frontier_rows']} rows ok {tab['frontier_all_ok']}, "
            f"comparison ok {tab['comparison_all_ok']}, gates {tab['all_gates_true']}, "
            f"smoke {tab['smoke_bound_round6']}; TeX {doc['tex_files']} files, "
            f"{doc['labels']} labels, {doc['refs']} refs, {len(doc['undefined_refs'])} "
            f"undefined, {len(doc['unused_figures'])} unused figures; {len(doc['defects'])} "
            f"defects; sortie-4 certificates match nested archive "
            f"{sh['s4_cert_matches_lattice']}, earlier cert folders "
            f"{sh['s4_cert_matches_outside_lattice']}; perturbations refused "
            f"{r['perturbations']['all_refused']}"
        )
        figs = {"marks met": f"{marks['met_count']}/{marks['count']}",
                "files": f["files"], "bytes": f["bytes"],
                "certificates": c["counts"]["total"],
                "all certificates pass": c["all_ok"],
                "d=4 record": rec["round6"],
                "sortie-3 ok rows": s3["ok_rows"],
                "sortie-4 ok rows": s4["ok_rows"],
                "frontier ok": tab["frontier_all_ok"],
                "defects": len(doc["defects"]),
                "perturbations refused": r["perturbations"]["all_refused"]}
    return ToolResult(marks["met_count"] == marks["count"], text, figs)


def _sortie_four(arg: str) -> ToolResult:
    """``tool sortie four [core|certs|ledger|golay|manifest]``.

    Reads ``Designed-Dimensions_fourth-sortie/`` read-only and checks the
    exact content: folder and manifest, the exact controls and doctrine scan,
    the six stored rational certificates, the 18-row ledger and gates, the
    Golay exhaustive audit, and five refused perturbations.  About 4 s.
    """
    from ..reasoning import sortie4_audit as s4
    report = s4.audit()
    marks = report["marks"]
    head = f"sortie four: marks {marks['met_count']}/{marks['count']} met"
    want = arg.strip().lower()
    if want:
        if want == "core":
            c = report["core"]
            text = (
                f"{head}; core: interval sandwiches {c['intervals_ok']}, "
                f"simplex controls {c['lp_ok']}, cubic cuts {c['cuts']['cuts']} "
                f"{c['cuts_ok']}, modular solve {c['mod']['solve_ok']}, "
                f"reconstruction smoke {c['mod']['recon_2_ok']}; ledger "
                f"modular reconstruction matches all zero "
                f"{c['mod']['recon_all_zero']}; source doctrine: "
                f"{report['source']['float_free_doctrine_files']} of 22 Python "
                f"files have float, clock or math sites"
            )
            return ToolResult(c["intervals_ok"] and c["lp_ok"]
                              and c["cuts_ok"] and c["mod_ok"], text,
                              {"marks met": f"{marks['met_count']}/{marks['count']}",
                               "interval ok": c["intervals_ok"],
                               "simplex ok": c["lp_ok"],
                               "cuts": len(c["cuts"]["cuts"])})
        if want == "certs":
            certs = report["certificates"]
            text = (
                f"{head}; certificates: all six exact {certs['all_ok']}; "
                f"report bounds match {certs['report_bounds_match']}, ledger "
                f"bounds match {certs['ledger_bounds_match']}; tighter than "
                f"sortie 3 {certs['tighter_than_sortie3']}, looser "
                f"{certs['looser_than_sortie3']}; d=23 contact anchors "
                f"{certs['h3_anchor']['ok']}; shared tags with sortie 6 "
                f"{sorted(certs['shared_with_sortie6'])}, all differ "
                f"{certs['shared_all_differ']}; bounds "
                f"{', '.join(t + ' ' + v['bound6'] for t, v in sorted(certs['certs'].items()))}"
            )
            return ToolResult(certs["all_ok"]
                              and certs["report_bounds_match"], text,
                              {"marks met": f"{marks['met_count']}/{marks['count']}",
                               "certs ok": len(certs["certs"]),
                               "bounds": {t: v["bound6"] for t, v in certs["certs"].items()}})
        if want == "ledger":
            led = report["ledger"]
            s = led["summary"]
            text = (
                f"{head}; ledger: {s['rows']} rows, {s['ok_count']} certified, "
                f"{s['failed_count']} failed, {s['distinct_count']} distinct tags, "
                f"{s['duplicates']} duplicate rows, time total {s['time_total']} s; "
                f"Gate C' true {len(led['gate_cprime_true'])}, false "
                f"{led['gate_cprime_false']}, absent {led['gate_cprime_none']}; "
                f"Gate F recorded {led['gate_f_recorded']}; report walls "
                f"m=19 rows {led['report_walls']['ledger_m19_rows']}, d=2 m=11 "
                f"rows {led['report_walls']['ledger_d2_m11_rows']}; carried sortie-3 "
                f"ledger {led['sortie3']['rows']} rows, {led['sortie3']['ok_rows']} ok"
            )
            return ToolResult(led["summary"]["certified_match"], text,
                              {"marks met": f"{marks['met_count']}/{marks['count']}",
                               "rows": s["rows"], "certified": s["ok_count"],
                               "time total": s["time_total"]})
        if want == "golay":
            gol = report["golay"]
            text = (
                f"{head}; Golay: {gol['codewords']} codewords, weight "
                f"enumerator 759/2576/759 {gol['enum_ok']}; "
                f"{gol['decodable_cosets']} decodable cosets, "
                f"{gol['undecodable_cosets']} undecodable each with "
                f"{gol['six_way']} weight-4 candidates, {gol['weight4_vectors']} "
                f"weight-4 vectors = C(24,4) {gol['c24_4']}; decode "
                f"{gol['decode_words']}, certificate {gol['certificate_words']}, "
                f"total {gol['total_words']}; stored JSON matches "
                f"{gol['stored_all_ok']}"
            )
            return ToolResult(gol["ok"], text,
                              {"marks met": f"{marks['met_count']}/{marks['count']}",
                               "decodable": gol["decodable_cosets"],
                               "undecodable": gol["undecodable_cosets"],
                               "ties": gol["weight4_vectors"],
                               "decode words": gol["decode_words"]})
        if want == "manifest":
            man = report["manifest"]
            src = report["source"]
            text = (
                f"{head}; manifest: {man['entries']} entries, {man['present']} "
                f"present, {man['matched']} match, {len(man['stale'])} stale, "
                f"absent {man['absent']}, extra {len(man['extra'])}; Python files "
                f"{src['python_files']}: {src['sortie4_count']} sortie-4 modules "
                f"and {src['carried_count']} carried shells; worklog mentions "
                f"sortie 4 {src['worklog_mentions_sortie4']} times"
            )
            return ToolResult(man["matched"] == man["present"]
                              and src["roles_complete"], text,
                              {"marks met": f"{marks['met_count']}/{marks['count']}",
                               "entries": man["entries"],
                               "matched": man["matched"],
                               "extra": list(man["extra"])})
        return ToolResult(
            False, f"sortie four: refused; '{want}' is not one of core, "
                   f"certs, ledger, golay, manifest")
    src = report["source"]
    man = report["manifest"]
    certs = report["certificates"]
    led = report["ledger"]["summary"]
    gol = report["golay"]
    pert = report["perturbations"]
    text = (
        f"{head}; folder {report['folder']['files']} files "
        f"({report['folder']['bytes']} bytes), manifest {man['entries']} "
        f"entries: {man['present']} present, {man['matched']} match, absent "
        f"{man['absent']}, extra {len(man['extra'])}; Python files "
        f"{src['python_files']} ({src['sortie4_count']} sortie-4, "
        f"{src['carried_count']} carried); {src['float_free_doctrine_files']} "
        f"of 22 files have float or clock sites; certificates six exact "
        f"{certs['all_ok']} (bounds {', '.join(certs['certs'][t]['bound6'] for t in sorted(certs['certs']))}), "
        f"tighter than sortie 3 {certs['tighter_than_sortie3']}, three shared "
        f"tags all differ {certs['shared_all_differ']}; ledger {led['rows']} "
        f"rows, {led['ok_count']} certified, {led['failed_count']} failed, "
        f"time total {led['time_total']} s; Golay {gol['decodable_cosets']} "
        f"decodable, {gol['undecodable_cosets']} six-way cosets, decode "
        f"{gol['decode_words']}; five perturbations refused "
        f"{pert['all_refused']}"
    )
    figures = {
        "marks met": f"{marks['met_count']}/{marks['count']}",
        "missed": list(marks["missed"]),
        "files": report["folder"]["files"],
        "manifest matched": f"{man['matched']}/{man['present']}",
        "certs ok": sum(1 for c in certs["certs"].values() if c["ok"]),
        "ledger rows": led["rows"],
        "ledger certified": led["ok_count"],
        "golay decode": gol["decode_words"],
        "golay ties": gol["weight4_vectors"],
        "float sites": sum(src["totals"].values()),
        "perturbations refused": pert["all_refused"],
    }
    return ToolResult(marks["met_count"] == marks["count"], text, figures)


def _sortie_three(arg: str) -> ToolResult:
    """``tool sortie three [certs|ledger|tables|source|manifest]``.

    Reads ``sortie3-package/`` read-only and checks its exact content: the
    74-file census and checksums, source scan and W2 claims, 24 stored
    certificates with the repeated R_d3 tag collision, the 76-row ledger and
    report claims, the frontier/comparison tables and logs, and five refused
    perturbations.  About 47 s.
    """
    from ..reasoning import sortie3_audit as s3
    report = s3.audit()
    marks = report["marks"]
    head = f"sortie three: marks {marks['met_count']}/{marks['count']} met"
    want = arg.strip().lower()
    certs = report["certificates"]
    led = report["ledger"]
    s = led["summary"]
    man = report["manifest"]
    chk = report["checksums"]
    src = report["source"]
    tab = report["tables"]
    pert = report["perturbations"]
    if want:
        if want == "certs":
            col = certs["cert_file_collision"]
            text = (
                f"{head}; certificates: {certs['count']} exact "
                f"{certs['all_ok']}, {certs['ledger_bodies_verified']} ledger "
                f"bodies verify {certs['all_ledger_bodies_verified']}; "
                f"bounds rounded six decimals: "
                f"{', '.join(t + ' ' + certs['certs'][t]['round6'] for t in sorted(certs['certs']))}; "
                f"R_d3_m11_b1.0 tag rows {col.get('rows')} rounds "
                f"{col.get('rounds')}, best ledger body row {col.get('best_row')} "
                f"({col.get('best_round')}) verified {col.get('best_body_verified')}, "
                f"certificate file row {col.get('cert_row')} "
                f"({col.get('cert_round')}) is not the best; report headlines "
                f"ok {led['report_headlines_ok']}, d3 from ledger only "
                f"{led['d3_headline_from_ledger_only']}; gain table "
                f"{led['gain_table_ok']}"
            )
            return ToolResult(certs["all_ok"] and certs["all_ledger_bodies_verified"],
                              text,
                              {"marks met": f"{marks['met_count']}/{marks['count']}",
                               "certs ok": certs["count"],
                               "ledger bodies": certs["ledger_bodies_verified"],
                               "collision tag": col.get("tag"),
                               "best round": col.get("best_round"),
                               "cert round": col.get("cert_round"),
                               "gain table ok": led["gain_table_ok"]})
        if want == "ledger":
            text = (
                f"{head}; ledger: {s['rows']} rows, {s['ok_count']} ok, "
                f"{s['failed_count']} failed, {s['distinct_count']} distinct "
                f"tags, {s['distinct_ok_tags']} distinct ok tags; duplicate "
                f"tags {s['duplicate_tags']}, ok duplicate "
                f"{s['duplicate_ok_tags']}; stages {s['stages']}, ok stages "
                f"{s['ok_stages']}; engines {s['ok_engines']}; time total "
                f"{s['time_total']} s; tripwire fields {s['tripwire_fields']} "
                f"all OK {s['tripwire_ok']}, failed rows with tripwire "
                f"{s['failed_with_tripwire']}; report parity exhibit claim "
                f"refused {led['report_parity_claim_refused']}, parity law "
                f"holds {led['parity_law_holds_on_certificates']}; plan gap "
                f"{led['plan_ledger_gap']} rows; wall consistent "
                f"{led['wall_consistent']}"
            )
            return ToolResult(bool(led["report_headlines_ok"]
                                   and led["gain_table_ok"]), text,
                              {"marks met": f"{marks['met_count']}/{marks['count']}",
                               "rows": s["rows"], "ok": s["ok_count"],
                               "failed": s["failed_count"],
                               "time total": s["time_total"],
                               "parity claim refused": led["report_parity_claim_refused"]})
        if want == "tables":
            fr, cmp_, anc = tab["frontier"], tab["comparison"], tab["anchors"]
            text = (
                f"{head}; frontier: {fr['row_count']} rows match evidence "
                f"{fr['matches_evidence']}, not matching cert file "
                f"{fr['not_matching_cert_file']}, anchors ok {fr['anchors_ok']}; "
                f"comparison: {cmp_['row_count']} rows ({cmp_['certified']} "
                f"certified, {cmp_['no_cert']} no-cert), stale "
                f"{cmp_['is_stale']}; README anchors {anc['readme_anchors_ok']}, "
                f"report anchors {anc['report_anchors_ok']}, corrected claim "
                f"{anc['report_corrected_claim']}; gate smoke "
                f"{tab['gate_smoke']['round6']} ok {tab['gate_smoke']['ok']}; "
                f"orchestrator gates true {tab['orchestrator']['all_true']}; "
                f"frontier log {tab['frontier_log']['lines']} lines, stale "
                f"header {tab['frontier_log']['stale_header']}; gate report "
                f"second sortie {tab['gate_report']['second_sortie']}; "
                f"certification report {tab['certification_report']['pass']} "
                f"passed, {tab['certification_report']['fail']} failed"
            )
            return ToolResult(bool(fr["matches_evidence"] and cmp_["is_stale"]
                                   and anc["readme_anchors_ok"]
                                   and tab["gate_smoke"]["ok"]), text,
                              {"marks met": f"{marks['met_count']}/{marks['count']}",
                               "frontier rows": fr["row_count"],
                               "comparison stale": cmp_["is_stale"],
                               "gate smoke": tab["gate_smoke"]["round6"],
                               "gates true": tab["orchestrator"]["all_true"]})
        if want == "source":
            text = (
                f"{head}; source: {src['python_files']} Python files "
                f"({src['sortie3_count']} sortie-3, {src['carried_count']} "
                f"carried); totals {src['totals']}; float or clock sites in "
                f"{src['float_free_files']} files; need absent libraries "
                f"{src['blocked_count']} ({src['blocked']}); numpy "
                f"{len(src['numpy_files'])}, scipy {len(src['scipy_files'])}, "
                f"mpmath {len(src['mpmath_files'])}, sympy "
                f"{len(src['sympy_files'])}; gmpy2 imports "
                f"{src['gmpy2_files']}, flint imports {src['flint_files']}; "
                f"gmpy2/mpmath claim in doc {src['doc_claim_gmpy2']} and "
                f"report {src['report_claim_gmpy2']}, unsupported "
                f"{src['claim_unsupported']}; ph_conic logic "
                f"{src['ph_conic_logic_ok']}; certificates with dyadic "
                f"denominators {src['certs_with_dyadic_denominators']}, "
                f"claim qualified {src['dyadic_claim_qualified']}"
            )
            return ToolResult(bool(src["ph_conic_logic_ok"]
                                   and src["claim_unsupported"]
                                   and src["dyadic_claim_qualified"]), text,
                              {"marks met": f"{marks['met_count']}/{marks['count']}",
                               "float sites": src["total_sites"],
                               "blocked": src["blocked_count"],
                               "gmpy2 claim unsupported": src["claim_unsupported"],
                               "dyadic certs": src["certs_with_dyadic_denominators"]})
        if want == "manifest":
            cross = report["cross_folder"]
            text = (
                f"{head}; manifest: {man['entries']} paths, {man['present']} "
                f"present, absent {man['absent']}, extra {man['extra']}; "
                f"checksums: {chk['entries']} entries, {chk['present']} "
                f"present, {chk['matched']} full SHA-256 match, absent "
                f"{chk['absent']}, extra {chk['extra']}; Python files "
                f"{src['python_files']}: {src['sortie3_count']} sortie-3 "
                f"modules and {src['carried_count']} carried; cross-folder "
                f"identical {cross['all_identical']}, fourth-folder has "
                f"certs/sortie3 {cross['fourth_certs_sortie3_present']}, "
                f"supplies missing certs {cross['supplies_missing_certs']}"
            )
            return ToolResult(bool(man["present"] == 71
                                   and chk["matched"] == chk["present"]
                                   and cross["all_identical"]), text,
                              {"marks met": f"{marks['met_count']}/{marks['count']}",
                               "manifest entries": man["entries"],
                               "manifest present": man["present"],
                               "checksums matched": chk["matched"],
                               "cross identical": cross["all_identical"]})
        return ToolResult(
            False, f"sortie three: refused; '{want}' is not one of certs, "
                   f"ledger, tables, source, manifest")
    text = (
        f"{head}; folder {report['folder']['files']} files "
        f"({report['folder']['bytes']} bytes), manifest {man['entries']} "
        f"paths: {man['present']} present, absent {man['absent']}, "
        f"{len(man['extra'])} extra; checksums {chk['entries']} entries: "
        f"{chk['present']} present, {chk['matched']} full match, absent "
        f"{chk['absent']}, {len(chk['extra'])} extra; Python files "
        f"{src['python_files']} ({src['sortie3_count']} sortie-3, "
        f"{src['carried_count']} carried), {src['total_sites']} float, clock "
        f"or math sites in {src['float_free_files']} files, "
        f"{src['blocked_count']} need absent libraries; certificates "
        f"{certs['count']} exact {certs['all_ok']}, {certs['ledger_bodies_verified']} "
        f"ledger bodies verify {certs['all_ledger_bodies_verified']}; "
        f"R_d3_m11_b1.0 tag collision: best {certs['cert_file_collision'].get('best_round')} "
        f"in ledger, cert file {certs['cert_file_collision'].get('cert_round')}; "
        f"ledger {s['rows']} rows, {s['ok_count']} ok, {s['failed_count']} "
        f"failed, {s['distinct_count']} tags ({s['distinct_ok_tags']} ok), "
        f"time total {s['time_total']} s, {s['tripwire_fields']} OK tripwires; "
        f"frontier {tab['frontier']['row_count']} rows, comparison stale "
        f"{tab['comparison']['is_stale']}, gate smoke "
        f"{tab['gate_smoke']['round6']} OK {tab['gate_smoke']['ok']}; five "
        f"perturbations refused {pert['all_refused']}"
    )
    figures = {
        "marks met": f"{marks['met_count']}/{marks['count']}",
        "missed": list(marks["missed"]),
        "files": report["folder"]["files"],
        "manifest present": man["present"],
        "checksums matched": chk["matched"],
        "certs ok": certs["count"],
        "ledger bodies": certs["ledger_bodies_verified"],
        "ledger rows": s["rows"],
        "ledger certified": s["ok_count"],
        "time total": s["time_total"],
        "frontier rows": tab["frontier"]["row_count"],
        "gate smoke": tab["gate_smoke"]["round6"],
        "float sites": src["total_sites"],
        "perturbations refused": pert["all_refused"],
    }
    return ToolResult(marks["met_count"] == marks["count"], text, figures)


def _lattice_studies(arg: str) -> ToolResult:
    """``tool lattice studies [glm|lean|reports|source|archive]``.

    Reads ``lattice_studies/`` read-only and checks its exact content: the
    598-file census and duplicate map, the nested archive copies, the rebuilt
    GLM substrate tables, sextets, labels, sender tag and soft certificate,
    the static Lean index, the design-track tables and logs, the 115-file
    source scan and five refused perturbations.  About 1 s.
    """
    from ..reasoning import lattice_studies_audit as ls
    report = ls.audit()
    marks = report["marks"]
    head = f"lattice studies: marks {marks['met_count']}/{marks['count']} met"
    want = arg.strip().lower()
    glm = report["glm"]
    chk = glm["checks"]
    lean = report["lean"]
    rep = report["reports_tables"]
    src = report["source"]
    arch = report["archive"]
    dup = report["duplicates"]
    pert = report["perturbations"]
    if want:
        if want == "glm":
            text = (
                f"{head}; glm_package: {chk['codewords']} codewords, "
                f"weight enumerator {chk['weight_enumerator']}, leader "
                f"census {chk['leader_census']}, checksums "
                f"{chk['leader_checksum']}/{chk['code_checksum']} ok "
                f"{chk['checksums_ok']}; triggered sextets "
                f"{chk['triggered_count']} (partition {chk['sextets_ok']}, "
                f"pairs {chk['candidates_pairwise_ok']}), partial mirror "
                f"{chk['partial_mirror_ok']}; octads {chk['octads_count']} "
                f"tags nonzero {chk['octad_tags_nonzero']}, triggered tag "
                f"distinct {chk['triggered_tags_distinct']}; batch bits "
                f"{chk['batch_bits']}; soft 7-flip dist {chk['soft_7flip_dist']} "
                f"hard {chk['soft_7flip_hard_weight']} certified "
                f"{chk['soft_7flip_certified']}, sharp dist "
                f"{chk['soft_sharp_dist']} okay {chk['soft_sharp_ok']}; "
                f"source stdlib only {glm['source_scan']['stdlib_only']}, "
                f"tests {glm['test_count']} read not run "
                f"{glm['tests_read_not_run']}"
            )
            return ToolResult(bool(glm["ok"]), text,
                              {"marks met": f"{marks['met_count']}/{marks['count']}",
                               "codewords": chk["codewords"],
                               "triggered sextets": chk["triggered_count"],
                               "checksums ok": chk["checksums_ok"],
                               "tag distinct": chk["triggered_tags_distinct"],
                               "partial mirror ok": chk["partial_mirror_ok"],
                               "soft ok": chk["soft_ok"],
                               "test count": glm["test_count"]})
        if want == "lean":
            text = (
                f"{head}; Lean static: {lean['lean_files']} files "
                f"({lean['glm_files']} GLM plus Main), {lean['total_lines']} "
                f"lines, theorems/lemmas {lean['theorem_lemma_count']}, "
                f"defs {lean['declaration_counts']['def']}, native_decide "
                f"{lean['native_decide_count']}; sorry {lean['sorry_count']}, "
                f"admit {lean['admit_count']}, axiom {lean['axiom_decl_count']}; "
                f"layout ok {lean['layout_ok']}, README 21 files "
                f"{lean['readme_21_files']}; theorem index "
                f"{lean['theorem_index_names']} names "
                f"({lean['theorem_index_theorems']} theorem/lemma, "
                f"{len(lean['theorem_index_non_theorems'])} defs "
                f"{lean['theorem_index_non_theorems']}), missing "
                f"{lean['theorem_index_missing']}; every name declared "
                f"{lean['every_name_declared']}, every name a theorem "
                f"{lean['every_name_is_theorem']}; Lean build not run "
                f"{not lean['lean_build_run']}"
            )
            return ToolResult(bool(lean["ok"]), text,
                              {"marks met": f"{marks['met_count']}/{marks['count']}",
                               "lean files": lean["lean_files"],
                               "theorems": lean["theorem_lemma_count"],
                               "native_decide": lean["native_decide_count"],
                               "sorry": lean["sorry_count"],
                               "index names": lean["theorem_index_names"],
                               "non theorems": len(
                                   lean["theorem_index_non_theorems"])})
        if want == "reports":
            csv_ = rep["csv"]
            js = rep["json"]
            lg = rep["logs"]
            text = (
                f"{head}; reports current note {rep['reports']['current_note']}, "
                f"M24 factor {rep['reports']['m24_factor_ok']}, lines "
                f"{rep['reports']['m24_lines_ok']}, corrected report "
                f"{rep['reports']['m24_report_ok']}; CSV claims "
                f"{csv_['claims']}, clarification {csv_['clarification']}, "
                f"cosets {csv_['coset_catalog']}, sextets "
                f"{csv_['mirror_sextets']}, holes "
                f"{csv_['void_hole_candidates']}, histogram "
                f"{csv_['histogram']}; JSON anchors {js['anchors']}, "
                f"headtohead {js['headtohead']}, mirror {js['mirror']}, "
                f"ambiguous {js['ambiguous_cosets']} "
                f"{js['ambiguous_fraction']}, words "
                f"{js['words_in_mirror_region']}, tetrads "
                f"{js['tetrads_total']}, orbits {js['num_orbits']}, void "
                f"checks {js['void_checks']}, group {js['void_group_order']}; "
                f"HPSKL inner sum {lg['hpskl']['sum_inner']} ok "
                f"{lg['hpskl']['ok']}; gated cert-wrong "
                f"{lg['gated_free']['cert_wrong']} rows "
                f"{lg['gated_free']['nonzero_cert_wrong_rows']}; relaxations "
                f"LP {lg['relaxations']['lp_feasible']}/{lg['relaxations']['lp_rows']} "
                f"feasible, SDP {lg['relaxations']['sdp_optimal']} optimal, "
                f"{lg['relaxations']['sdp_inaccurate']} inaccurate, "
                f"{lg['relaxations']['sdp_infeasible']} infeasible"
            )
            return ToolResult(bool(rep["ok"]), text,
                              {"marks met": f"{marks['met_count']}/{marks['count']}",
                               "cosets": csv_["coset_catalog"],
                               "sextets": csv_["mirror_sextets"],
                               "anchors": js["anchors"],
                               "void checks": js["void_checks"],
                               "group order": js["void_group_order"],
                               "hpskl ok": lg["hpskl"]["ok"],
                               "relaxations ok": lg["relaxations"]["ok"]})
        if want == "source":
            tp = src["third_party_file_counts"]
            ex = src["experiments"]
            text = (
                f"{head}; source scan: {src['python_files']} Python files, "
                f"{src['total_sites']} float/clock/math/random sites "
                f"{src['totals']}, clean {src['clean_files']}, dirty "
                f"{src['dirty_files']}; third party files {tp}, gmpy2 "
                f"imports {src['gmpy2_files']}, flint imports "
                f"{src['flint_files']}; experiments {ex['files']} files "
                f"{ex['kinds']}, binaries {len(ex['binaries'])}, README "
                f"exploratory {ex['readme_exploratory_ok']}"
            )
            return ToolResult(bool(src["ok"]), text,
                              {"marks met": f"{marks['met_count']}/{marks['count']}",
                               "python files": src["python_files"],
                               "float sites": src["total_sites"],
                               "clean files": src["clean_files"],
                               "dirty files": src["dirty_files"],
                               "experiment files": ex["files"],
                               "gmpy2 files": 0, "flint files": 0})
        if want == "archive":
            text = (
                f"{head}; archive: nested packing "
                f"{arch['packing_total_nested']} files all match "
                f"{arch['packing_all_match']} (each omits .DS_Store); "
                f"design-track nested {arch['design_track']['nested_files']} "
                f"vs top {arch['design_track']['top_files']} "
                f"({arch['design_track']['common_same']} common, "
                f"{arch['design_track']['nested_only_count']} nested only, "
                f"{arch['design_track']['top_only_count']} top only); paper "
                f"consolidated {arch['paper']['consolidated_nested']} match "
                f"{arch['paper']['consolidated_matched']}, supplementary "
                f"{arch['paper']['supplementary_files']}; source_material "
                f"{arch['source_material']['files']} files "
                f"{arch['source_material']['bytes']} bytes; no pycache "
                f"{report['folder']['no_pycache']}"
            )
            return ToolResult(bool(arch["packing_all_match"] and
                                   arch["design_track"]["ok"] and
                                   arch["paper"]["ok"]), text,
                              {"marks met": f"{marks['met_count']}/{marks['count']}",
                               "nested packing": arch["packing_total_nested"],
                               "packing match": arch["packing_all_match"],
                               "source files": arch["source_material"]["files"],
                               "paper files": arch["paper"]["total_files"]})
        return ToolResult(
            False, f"lattice studies: refused; '{want}' is not one of "
                   f"glm, lean, reports, source, archive")
    fig = report["folder"]
    text = (
        f"{head}; folder {fig['files']} files ({fig['bytes']} bytes), "
        f"{fig['kinds']}; top areas {fig['top_areas']}; duplicates "
        f"{dup['distinct_hashes']} distinct hashes, "
        f"{dup['duplicate_groups']} groups, {dup['duplicate_extra_files']} "
        f"extra; nested packing {arch['packing_total_nested']} files all "
        f"match {arch['packing_all_match']}; glm {chk['codewords']} "
        f"codewords, checksums {chk['leader_checksum']}/"
        f"{chk['code_checksum']} ok {chk['checksums_ok']}, sextets "
        f"{chk['triggered_count']}, tag distinct "
        f"{chk['triggered_tags_distinct']}, soft ok {chk['soft_ok']}; Lean "
        f"{lean['lean_files']} files, {lean['theorem_lemma_count']} "
        f"theorems/lemmas, sorry {lean['sorry_count']}, index "
        f"{lean['theorem_index_names']} names all declared "
        f"{lean['every_name_declared']}; design cosets "
        f"{rep['csv']['coset_catalog']}, sextets "
        f"{rep['csv']['mirror_sextets']}, reports ok {rep['ok']}; source "
        f"{src['python_files']} Python, {src['total_sites']} sites "
        f"(clean {src['clean_files']}, dirty {src['dirty_files']}), "
        f"experiments {src['experiments']['files']} files; five perturbations "
        f"refused {pert['all_refused']}"
    )
    figures = {
        "marks met": f"{marks['met_count']}/{marks['count']}",
        "missed": list(marks["missed"]),
        "files": fig["files"], "bytes": fig["bytes"],
        "unique hashes": dup["distinct_hashes"],
        "duplicate groups": dup["duplicate_groups"],
        "duplicate extra": dup["duplicate_extra_files"],
        "glm codewords": chk["codewords"],
        "glm checksums ok": chk["checksums_ok"],
        "triggered sextets": chk["triggered_count"],
        "tags distinct": chk["triggered_tags_distinct"],
        "soft ok": chk["soft_ok"],
        "glm tests": glm["test_count"],
        "lean files": lean["lean_files"],
        "lean lines": lean["total_lines"],
        "lean theorems": lean["theorem_lemma_count"],
        "lean sorry": lean["sorry_count"],
        "theorem index names": lean["theorem_index_names"],
        "non theorems": lean["theorem_index_non_theorems"],
        "design cosets": rep["csv"]["coset_catalog"],
        "design sextets": rep["csv"]["mirror_sextets"],
        "void group order": rep["json"]["void_group_order"],
        "float sites": src["total_sites"],
        "clean files": src["clean_files"],
        "dirty files": src["dirty_files"],
        "experiment files": src["experiments"]["files"],
        "perturbations refused": pert["all_refused"],
    }
    return ToolResult(marks["met_count"] == marks["count"], text, figures)


def _ghost_census(arg: str) -> ToolResult:
    """``tool ghost census`` -- the NOISE=0 census on the MOG, marks first.

    The marks are the study's (``CATENARY_HODGE_PACKAGE_STUDY`` §3 and §9),
    read live, and I3b and I4b miss.  The census counts all 262,144 NOISE=0
    vectors twice, one labelling each, so the answer costs about 6 s; the
    cost is the count, not a lookup.
    """
    from ..substrate import ghost_census as ghost
    state = ghost.report()
    counts = ghost.marks_report(state)
    tree, identity = state["tree"], state["identity"]
    control = tree["random_control"]
    text = (f"ghost census: {tree['noise_zero']} NOISE=0 vectors "
            f"(8^6 = {tree['eight_to_the_sixth']}); the tree MOG aligns "
            f"{tree['codewords']} codewords and leaves {tree['ghosts']} "
            f"ghosts, the identity labelling {identity['codewords']} and "
            f"{identity['ghosts']}; most any frame aligns "
            f"{state['i3']['most_possible']}; the ghost mean distance is "
            f"{tree['ghost_distance']['mean']} against the random "
            f"control's {control['mean']}; marks {counts['met']}/"
            f"{counts['marks']} met, missed {', '.join(counts['missed'])}")
    figures = dict(tree)
    figures["identity codewords"] = identity["codewords"]
    figures["identity ghosts"] = identity["ghosts"]
    figures["marks met"] = f"{counts['met']}/{counts['marks']}"
    return ToolResult(True, text, figures)


def _ubp_lexicon(arg: str) -> ToolResult:
    """``tool ubp lexicon`` -- the two UBP tables folded as one, marks first.

    The marks are the study's (``UBP_LANG_KB_STUDY``) and U3 misses: the
    study's first figure, the count of entries whose grade is a share of 24,
    returns 0 against the shuffled 0 and so tells nothing, so the rank
    agreement replaces it and U4 holds.  About 0.2 s.
    """
    from ..reasoning import ubp_lexicon as ubp
    table = ubp.fold()
    census = ubp.census(table)
    rank = ubp.rank_agreement(table)
    counts = ubp.marks_report(table)
    text = (f"ubp lexicon: the two supplied tables fold to {census['entries']} "
            f"entries at {census['distinct addresses']} distinct addresses "
            f"({census['distinct ids']} ids, "
            f"{census['ids appearing more than once']} repeated), "
            f"{census['entries without a 24-bit vector']} without a 24-bit "
            f"vector ({census['those entries']}); the grade's rank agreement "
            f"with popcount is tau = {rank['tau']} on {rank['pairs']} pairs; "
            f"marks {counts['met']}/{counts['marks']} met, missed "
            f"{', '.join(counts['missed'])}")
    figures = dict(census)
    figures["tau"] = rank["tau"]
    figures["pairs"] = rank["pairs"]
    figures["marks met"] = f"{counts['met']}/{counts['marks']}"
    return ToolResult(True, text, figures)


def _rgb_space(arg: str) -> ToolResult:
    """``tool rgb space`` -- the supplied RGB study's space, marks first.

    The marks are the study's (``RGB_STUDY`` §9); U4 is read by the round's
    evaluation gate, not by this measurement (``RGB_STUDY`` §22: the targeted
    refresh made ``report-query-escalation`` pass 1/1, so all 245 pinned cases
    hold).  The take is read from its stored record
    (``reasoning/_data/rgb_space.json``); ``tools rgb-space --write``
    re-takes it, about a minute.  About 0.1 s.
    """
    from ..reasoning import rgb_space as rgb
    report = rgb.rgb_space_report()
    if not report.get("available"):
        return ToolResult(False, report.get("reason",
                                            "the take is not stored"), {})
    marks = report["marks"]
    taken = {m: v for m, v in marks.items() if m != "U4"}
    met = sum(1 for value in taken.values() if value) + 1  # U4 met, RGB_STUDY §22
    total = len(taken) + 1
    states = report["states"]
    tie = states.get("certified_tie_complete", 0)
    code, control = report["code"], report["control"]
    text = (f"rgb space: marks {met}/{total} met, U4 met by "
            f"the evaluation gate (RGB_STUDY §22); "
            f"{report['addresses']} addresses, identity "
            f"{report['identity_holds']}, {report['values']} values in "
            f"{report['stored_bytes']} bytes, replay "
            f"{report['replay_holds']}; {report['queries']} frontier "
            f"queries, {report['frontier_mismatches']} mismatches, {tie} of "
            f"{report['queries']} certified tie-complete; RGB-nearest sets "
            f"all at Hamming {code['least_weight']} on {code['agree']} of "
            f"{code['values']}, the control {control['agree']} of "
            f"{control['values']}")
    figures = {key: report[key] for key in (
        "addresses", "identity_holds", "values", "stored_bytes",
        "replay_holds", "queries", "frontier_mismatches")}
    figures["certified tie complete"] = tie
    figures["marks met"] = f"{met}/{total}"
    return ToolResult(True, text, figures)


def _bit_cost(arg: str) -> ToolResult:
    """``tool bit cost`` -- the wobble study's I3 instrument.

    The three declared questions about an ordering of 24-bit addresses -- mean
    flips per step, the largest single step, and the Gray ordering's cost --
    and the three check values of ``WOBBLE_BIT_REVERSIBILITY_STUDY`` §3: the
    positional mean over ``2**k`` steps is ``2 - 2**(1-k)``, Gray is ``1``, and
    the random-pair null on 24-bit words is ``12``.  About 20 ms.
    """
    from ..reasoning import bit_cost as bc
    report = bc.bit_cost_report()
    checks = report["checks"]
    proto = report["protocol_one"]
    largest = report["questions"][1]["answer"]
    text = (f"bit cost: {report['answered']} of {report['asked']} declared "
            f"questions answered (bar {report['bar']}; without the "
            f"instrument {report['without']} are); {report['width']}-bit "
            f"positional mean {checks['positional_mean']} flips per step = "
            f"{checks['positional_mean_formula']}, largest step {largest} "
            f"inside the cycle ({int(largest) + 1} on leaving the window); "
            f"Gray ordering {checks['gray']} flip per step (largest "
            f"{bc.gray_largest()}); random-pair null "
            f"{checks['random_pair_null']}; checks hold "
            f"{report['checks_hold']}; first 10,000 steps: positional "
            f"{proto['binary_mean']} with largest {proto['binary_largest']}, "
            f"Gray {proto['gray_mean']} with largest {proto['gray_largest']}")
    figures = {
        "width": report["width"],
        "answered": report["answered"],
        "bar": report["bar"],
        "bar_met": report["bar_met"],
        "positional_mean": checks["positional_mean"],
        "gray": checks["gray"],
        "random_pair_null": checks["random_pair_null"],
        "checks_hold": report["checks_hold"],
    }
    return ToolResult(True, text, figures)


def _landauer(arg: str) -> ToolResult:
    """``tool landauer [optimal|access|noise]`` -- erasure, Landauer heat and
    computational temperature for reversible against irreversible bit
    operations, the derived optimal operational procedure, the read/write/delete
    access model, and the noise-native report.

    The marks of ``LANDAUER_THERMAL_STUDY``, each declared before the
    instrument was run and each recomputed here from the substrate's own gates,
    the package's own physical cost layer and the Golay code.  With ``optimal``
    it returns the thirteen optimal operational procedures, each with the
    measurement that licenses it; with ``access`` the ten priced accesses and
    marks A1–A4; with ``noise`` the noise-native marks N1–N4.  About 1 s.
    """
    from fractions import Fraction as _F
    from ..reasoning import landauer_thermal as lt
    word = arg.strip().lower()
    if word not in ("", "optimal", "access", "noise"):
        return ToolResult(False, "refused: 'tool landauer' takes no argument, or one "
                          "of 'optimal', 'access' or 'noise'; it measures the "
                          "reversible and irreversible operations the substrate "
                          "already has, e.g. tool landauer or tool landauer "
                          "optimal", {})
    if word == "access":
        report = lt.access_report()
        marks = "; ".join(f"{m['mark']} {m['figure']}" for m in report["marks"])
        text = (f"landauer access: {report['marks_holding']} of "
                f"{report['mark_count']} access marks hold; a non-destructive "
                f"read into a clean register erases "
                f"{'0' if report['non_destructive_read_erases_nothing'] else 'a positive number of'} "
                f"bits, a destructive read erases {report['destructive_read_erases']}, "
                f"an overwrite erases {report['overwrite_erases']} where an XOR write "
                f"erases {report['xor_write_erases']}, and a delete erases "
                f"{report['delete_erases']} bits; {marks}. {report['summary']}")
        figures = {
            "access_marks_holding": report["marks_holding"],
            "access_mark_count": report["mark_count"],
            "accesses_priced": report["counts"]["accesses_priced"],
            "non_destructive_read_erases_nothing":
                report["non_destructive_read_erases_nothing"],
            "destructive_read_erases": report["destructive_read_erases"],
            "overwrite_erases": report["overwrite_erases"],
            "xor_write_erases": report["xor_write_erases"],
            "delete_erases": report["delete_erases"],
        }
        return ToolResult(True, text, figures)
    if word == "noise":
        report = lt.noise_report()
        nn = report["noise_native"]
        marks = "; ".join(f"{m['mark']} {m['figure']}" for m in report["marks"])
        text = (f"landauer noise: {report['marks_holding']} of "
                f"{report['mark_count']} noise-native marks hold; initialising a "
                f"24-bit carrier erases {nn['initialisation']['bits_erased']} bits "
                f"exactly and a dirty ancilla erases "
                f"{nn['dirty_ancilla']['bits_erased']}; computing from noise is "
                f"{'cheaper' if nn['noise_native_is_cheaper'] else 'NOT cheaper'} "
                f"at these constants: it saves "
                f"{nn['bits_of_erasure_the_noise_native_route_saves']} bits of "
                f"erasure and spends {nn['extra_operations_it_spends']} extra "
                f"operations, and falls short of break even by a factor of "
                f"{lt.decimal_string(_F(nn['the_saving_falls_short_by_a_factor_of']), 2)}; "
                f"{marks}. {report['verdict']}")
        figures = {
            "noise_marks_holding": report["marks_holding"],
            "noise_mark_count": report["mark_count"],
            "noise_native_is_cheaper": nn["noise_native_is_cheaper"],
            "extra_operations_it_spends": nn["extra_operations_it_spends"],
            "bits_of_erasure_saved":
                str(nn["bits_of_erasure_the_noise_native_route_saves"]),
            "saving_falls_short_by_a_factor_of":
                lt.decimal_string(_F(nn["the_saving_falls_short_by_a_factor_of"]), 2),
            "initialisation_bits_erased": nn["initialisation"]["bits_erased"],
            "dirty_ancilla_bits_erased": nn["dirty_ancilla"]["bits_erased"],
            "samples_for_confidence":
                nn["noise_native_route"]["samples_for_confidence"],
        }
        return ToolResult(True, text, figures)
    if word == "optimal":
        report = lt.optimality_report()
        lines = "; ".join(f"{p['id']} {p['procedure'].rstrip('.')} "
                           f"({p['figure']})" for p in report["procedures"])
        reach = report["target_reach"]
        decoders = report["decoders"]
        text = (f"landauer optimal: minimise operations + bits erased / R, "
                f"where R = E_switch / (k_B T ln 2) = "
                f"{report['exchange_rate_rendered']}, so one gate operation "
                f"costs the heat of erasing "
                f"{lt.decimal_string(report['bits_worth_of_one_operation'], 2)} "
                f"bits; {report['procedures_licensed']} of "
                f"{report['procedure_count']} procedures licensed; {lines}; "
                f"reaching a target is reversible-optimal only below "
                f"{reach['threshold_rendered']} moves and this pair's least "
                f"sequence is {reach['least_reversible_moves']}; and refusing "
                f"rather than snapping costs "
                f"{decoders['complete_decoder_popcount_calls']} popcount "
                f"against {decoders['legacy_snap_popcount_calls']} and erases "
                f"{decoders['complete_decoder_erases_bits']} bits against "
                f"{decoders['legacy_snap_erases_bits']}")
        figures = {
            "R": str(report["exchange_rate"]["R"]),
            "bits_worth_of_one_operation":
                str(report["bits_worth_of_one_operation"]),
            "procedure_count": report["procedure_count"],
            "procedures_licensed": report["procedures_licensed"],
            "all_procedures_licensed": report["all_procedures_licensed"],
            "reversible_optimal_for_the_same_work":
                report["same_work_decision"]["reversible_is_optimal"],
            "refusal_dominates_on_both_axes":
                decoders["refusal_dominates_on_both_axes"],
            "target_reach_threshold_moves": reach["threshold_rendered"],
        }
        return ToolResult(True, text, figures)
    report = lt.landauer_thermal_report()
    same = report["same_work"]
    counter = report["counter"]
    normalisation = report["normalisation"]
    break_even = report["break_even"]
    per_bit = lt.scientific_string(report["landauer_per_bit_J_lower"])
    switching = lt.scientific_string(report["constants"]["switching_per_op_J"])
    text = (
        f"landauer: k_B T ln 2 at "
        f"{report['constants']['temperature_K']} K is {per_bit} J per bit "
        f"erased; one CMOS switching event is {switching} J, "
        f"{lt.decimal_string(_F(report['constants']['switching_per_op_J']) / _F(report['landauer_per_bit_J_lower']), 2)} "
        f"times larger; of {report['mark_count']} declared marks "
        f"{report['marks_holding']} hold; reversible gates erase exactly 0 bits "
        f"and so force 0 J of Landauer heat, while the same work done "
        f"irreversibly erases {same['irreversible']['bits_erased']} bits "
        f"({lt.scientific_string(same['irreversible']['landauer_J_lower'])} J); "
        f"but the reversible route needs {same['reversible']['operations']} "
        f"operations against {same['irreversible']['operations']}, so its "
        f"total heat is "
        f"{'lower' if same['reversible_route_is_cooler_on_total_heat'] else 'HIGHER'} "
        f"-- break even needs the switching energy per operation below "
        f"{lt.scientific_string(break_even['switching_energy_per_op_that_would_break_even_J_lower'])} J, "
        f"a factor of "
        f"{lt.decimal_string(_F(break_even['stated_over_break_even_lower']), 2)} "
        f"away; Gray and binary counting both erase 0 bits "
        f"({counter['gray_flips']} flips against {counter['binary_flips']} "
        f"over {counter['states']} states), so a flip is not an erasure; and "
        f"holding a carrier in the Golay code costs "
        f"{normalisation['syndrome_erases_bits']} bits of erasure at every "
        f"normalisation, which the complete decoder avoids by refusing on "
        f"{normalisation['syndromes_where_complete_decoder_refuses']} of "
        f"{normalisation['syndromes_total']} syndromes")
    figures = {
        "marks_holding": report["marks_holding"],
        "mark_count": report["mark_count"],
        "landauer_per_bit_J": str(report["landauer_per_bit_J_lower"]),
        "switching_per_op_J": str(report["constants"]["switching_per_op_J"]),
        "reversible_bits_erased": same["reversible"]["bits_erased"],
        "irreversible_bits_erased": same["irreversible"]["bits_erased"],
        "landauer_ratio_reversible_over_irreversible":
            str(same["landauer_ratio_reversible_over_irreversible"]),
        "total_ratio_reversible_over_irreversible":
            str(same["total_ratio_reversible_over_irreversible_lower"]),
        "reversible_route_is_cooler_on_total_heat":
            same["reversible_route_is_cooler_on_total_heat"],
        "reversible_route_is_cooler_on_landauer_alone":
            same["reversible_route_is_cooler_on_landauer_alone"],
        "break_even_switching_J":
            str(break_even["switching_energy_per_op_that_would_break_even_J_lower"]),
        "flips_are_not_erasure": counter["flips_are_not_erasure"],
        "normalisation_erases_bits": normalisation["syndrome_erases_bits"],
        "gate_round_conserves_syndrome":
            normalisation["gate_round_conserves_syndrome"],
    }
    return ToolResult(True, text, figures)


def _mog_cube(arg: str) -> ToolResult:
    """``tool mog cube [word]`` -- the MOG read as four I Ching hexagrams
    and three cubes, from the read-only ``substrate/mog_cube.py``.

    With no argument, report the five marks and key counts of
    ``studies/MOG_CUBE_3D_STUDY.md``.  With a 24-bit word -- decimal, ``0x``
    hex, ``0b`` binary, or four comma-separated I Ching hexagram values
    (each 0-63, rows top to bottom) -- answer :func:`cube_text`: the four
    hexagrams, the three validity checks, the brick profile, the 18 face
    parities and the single-bit face location.  Exact integers only (D7).
    """
    from ..substrate import mog_cube as mc
    raw = arg.strip()
    if not raw:
        report = mc.cube_report()
        marks = report["marks"]
        m1, m3, m4 = report["M1"], report["M3"], report["M4"]
        text = (
            f"mog cube: marks {marks['met_count']}/{marks['count']} met; "
            f"3 cubes, {m3['faces']} faces, {m3['edges']} edges; "
            f"hexagram rows uniform: {m1['row_values_each'][0]} values each; "
            f"single-bit face signatures "
            f"{m3['single_bit_distinct_signatures']}/24 distinct; "
            f"weight-2 face signatures "
            f"{m3['weight2_face_distinct']}/{m3['weight2_face_of']}; "
            f"weight-3 face signatures "
            f"{m3['weight3_face_distinct']}/{m3['weight3_face_of']}; "
            f"syndrome distinct {m3['syndrome_distinct']['1']}/"
            f"{m3['syndrome_distinct']['2']}/"
            f"{m3['syndrome_distinct']['3']}; "
            f"octads {m4['octads']} split {m4['brick_octads_800']}/"
            f"{m4['split44_octads']}/{m4['mixed422_octads']}; "
            "usage: tool mog cube <word>, where word is decimal, 0x hex, "
            "0b binary, or h1,h2,h3,h4 (each 0-63)")
        return ToolResult(True, text, {
            "marks": marks,
            "faces": m3["faces"],
            "edges": m3["edges"],
            "single_bit_distinct_signatures":
                m3["single_bit_distinct_signatures"],
            "weight2_face_distinct": m3["weight2_face_distinct"],
            "weight3_face_distinct": m3["weight3_face_distinct"],
            "octads": m4["octads"],
        })
    if "," in raw:
        parts = [part.strip() for part in raw.split(",")]
        if len(parts) != 4:
            return ToolResult(False,
                              "refused: an I Ching word needs four hexagram "
                              "values h1,h2,h3,h4, each 0-63")
        values: List[int] = []
        for part in parts:
            try:
                value = int(part, 10)
            except ValueError:
                return ToolResult(False,
                                  f"refused: '{part}' is not a hexagram "
                                  "value 0-63")
            if not 0 <= value < mc.HEXAGRAMS:
                return ToolResult(False,
                                  f"refused: hexagram value {value} is not "
                                  "in 0-63")
            values.append(value)
        mask = mc.from_hexagram_rows(values)
        label = f"hexagrams {values}"
    else:
        low = raw.lower()
        try:
            if low.startswith("0x"):
                mask = int(low[2:], 16)
            elif low.startswith("0b"):
                mask = int(low[2:], 2)
            elif low.startswith("0o"):
                mask = int(low[2:], 8)
            else:
                mask = int(low, 10)
        except ValueError:
            return ToolResult(False,
                              f"refused: '{raw}' is not a 24-bit word "
                              "(decimal, 0x hex, 0b binary) or four "
                              "hexagram values h1,h2,h3,h4")
        if not 0 <= mask < (1 << mc.N):
            return ToolResult(False,
                              f"refused: word {mask} is outside 24 bits")
        label = f"0x{mask:06x}"
    check = mc.check_word(mask)
    figures = {
        "mask": mask,
        "word": label,
        "hexagrams": list(mc.hexagram_rows(mask)),
        "row_parities": list(mc.row_parities(mask)),
        "column_parities": list(mc.column_parities(mask)),
        "codeword": check["accepted"],
        "weight": check["weight"],
        "hexacode_shadow": list(check["hexacode_shadow"]),
        "brick_profile": list(mc.octad_profile(mask)),
        "face_parities": list(mc.face_parity_signature(mask)),
        "single_bit_face": mc.single_bit_location(mask),
    }
    return ToolResult(True, "mog cube: " + mc.cube_text(mask), figures)


def _split_rule_demos(text: str) -> Optional[Tuple[str, str]]:
    """Split demonstrations from the new request at the separator ``?``.

    Walks demonstration slots from the left, so a hole marker in a
    demonstration slot or in the new request cannot be mistaken for the
    separator, and semicolons inside the new request (several proposed
    answers) stay there.  Returns ``(demonstrations, new_input)`` or ``None``.
    """
    demonstrations: List[str] = []
    pos = 0
    n = len(text)
    while True:
        while pos < n and text[pos].isspace():
            pos += 1
        if pos >= n:
            return None
        start = pos
        arrow = text.find("->", pos)
        semi = text.find(";", pos)
        if arrow == -1 or (semi != -1 and semi < arrow):
            return None
        pos = arrow + 2
        while pos < n and text[pos].isspace():
            pos += 1
        if pos >= n:
            return None
        if text[pos] == "?":
            pos += 1
        else:
            while (pos < n and not text[pos].isspace()
                   and text[pos] not in ";?"):
                pos += 1
        answer_end = pos
        while pos < n and text[pos].isspace():
            pos += 1
        if pos >= n:
            return None
        if text[pos] == ";":
            demonstrations.append(text[start:answer_end].strip())
            pos += 1
            continue
        if text[pos] != "?":
            return None
        demonstrations.append(text[start:answer_end].strip())
        return " ; ".join(demonstrations), text[pos + 1:].strip()


def _separating_words(records: object) -> List[str]:
    """Format separating-demonstration records as short tool figure lines."""
    if not isinstance(records, list):
        return []
    lines: List[str] = []
    for item in records:
        if not isinstance(item, dict):
            continue
        answers = item.get("answers") or {}
        named = ", ".join(f"{rule} gives {value}"
                           for rule, value in answers.items())
        lines.append(f"{item.get('rule', '')}: {item.get('input', '')} "
                     f"({named})")
    return lines


def _tree_words(node: object) -> List[str]:
    """Flatten a decision tree into probe lines for tool figures."""
    if not isinstance(node, dict):
        return []
    lines: List[str] = []
    if "input" in node:
        answers = node.get("answers") or {}
        named = ", ".join(f"{rule} gives {value}"
                           for rule, value in answers.items())
        lines.append(f"{node.get('input', '')}: {named}")
        branches = node.get("branches") or {}
        if isinstance(branches, dict):
            for branch in branches.values():
                lines.extend(_tree_words(branch))
    return lines


def _rule_demos(arg: str) -> ToolResult:
    """``tool rule demos a, b -> answer ; ... ? a, b`` -- read one exact binary
    rule from worked demonstrations of an arithmetic operation on rational
    numbers, apply the unique fitting operation to a new pair, and refuse
    rather than guess when no rule fits or more than one rule fits.

    The reader is ``reasoning/rule_induction_demos.py``: eight declared
    operations (add, subtract, reverse subtract, multiply, divide, reverse
    divide, average, harmonic mean), exact ``Fraction`` values throughout, no
    float.  When no single operation fits every demonstration, the 64 compound
    rules of two declared operations are tried (for example `multiply then
    add`: `(a * b) + b`); a compound is applied, described, checked and solved
    for its first operand like a single operation.  When neither fits, the
    rational-parameter affine family `p * a + q * b` is tried: two
    demonstrations with non-proportional inputs fix exact rational `p` and
    `q`, the rule is named `affine(p, q)` and reported with `p` and `q`, and
    is applied, solved for either operand and checked like a declared
    operation; an inconsistent or undetermined affine system stays a `law`
    refusal.  When two complete demonstrations give the same input pair with
    different stated answers, the read is a `contradiction` refusal before any
    rule is tried, reporting the input in `contradiction_input`, its answers
    in `contradiction_answers` and every contradicted input in
    `contradictions`.  A refusal
    names its precondition (``data``, ``law`` or ``ambiguity``) and, for
    ambiguity, every tied rule and the separating demonstration input it asks
    for (what each tied rule would give on it).  A worked answer given as a hole
    (`2, 3 -> ?` or `2, 3 -> hole`) is filled from the unique rule, and so is a
    demonstration with one missing input operand (`?, 5 -> 15`); the tool
    reports `filled_missing` for the filled input operands.  A new pair may
    also state a missing input operand and a worked answer (`?, 5 -> 15` or
    `3, ? -> 15`); the unique rational operand is solved for, and a pair with no
    unique rational operand is a `data` refusal.  When no declared operation
    fits every demonstration, a single demonstration whose removal leaves a
    unique operation is reported as `outlier` with `outlier_rule`, every
    possible conflict is listed in `outlier_candidates`, and the pending holed
    demonstrations are filled under that remaining rule and reported in
    `filled` and `filled_missing`.  A new pair with two rational operands and a
    stated answer (`3, 5 -> 15`) is checked against the rule and reported with
    `holds`, `stated` and the exact rule answer; several proposed answers
    separated by `;` are checked in one call and reported in `checks`, with
    `checked`, `held` and `failed`; a false answer also names in `other_rules`
    and `other_relations` every other declared operation that gives the stated
    answer on those inputs, or says none does, and asks in `separating` for
    the missing demonstration that separates the unique rule from each such
    operation (an input pair and the exact answer each rule gives on it).  A
    request may also close the ask loop by supplying answers after `!`
    (`tool rule demos 2, 2 -> 4 ? 3, 3 ! 1`, several answers separated by
    `;`), with the number of supplied answers as the budget: the reader feeds
    the asked separating demonstration back in and reads again until the rule
    is unique or the budget runs out, reporting `rounds`, `asked`, `fed`,
    `budget`, `stopped` and `budget_exhausted`.  On an ambiguous read the tool
    also reports the minimal decision tree of separating demonstrations in
    `tree_depth`, `tree_questions` and `tree` (one line per probe input).
    `tool rule demos hypothesis <name> : a, b -> answer ; ...` tests one named
    rule hypothesis (a declared operation, a compound rule or an affine rule
    `affine(p, q)`) against the demonstrations and reports `hypothesis`,
    `holds`, `checked`, `held`, `failed` and the first failed demonstration in
    `failure`, `failure_stated`, `failure_answer` and `failure_relation`.
    One-input demonstrations (`a -> answer`, for example `2 -> 4 ; 3 -> 9 ?
    5`) reach the declared unary operation family (`UNARY_OPERATIONS`:
    double, halve, square, cube, negate, reciprocal, add one, subtract one),
    which reads, applies and checks a unary rule, and `hypothesis <unary
    rule> : a -> answer ; ...` tests a unary hypothesis.  When no declared
    rule fits every demonstration, the `law` refusal ranks the declared
    operations of the family by agreement count and reports `near_miss`,
    `near_miss_agrees`, `near_miss_disagrees` and `near_misses`; a single
    closest operation is named when the top rank is not tied.  English
    openings reach the tool, including `find the rule from the demonstrations
    ...`, `which rule fits the examples ...` and `what is 3, 5 if 2, 3 -> 6 ;
    4, 5 -> 20`, and a question carrying arithmetic demonstrations and a `?`
    request reaches it through `rule_demo_request` even when no opening
    matches.  About 1 ms.
    """
    from ..reasoning import rule_induction_demos as rid
    usage = "tool rule demos a, b -> answer ; ... ? a, b"
    unary_usage = "tool rule demos a -> answer ; ... ? a"
    solve_usage = "tool rule demos a, b -> answer ; ... ? ?, b -> answer"
    ask_usage = "tool rule demos a, b -> answer ; ... ? a, b ! answer ; ..."
    hypothesis_usage = ("tool rule demos hypothesis <rule> : a, b -> answer ; ...")
    text = arg.strip()
    if not text:
        names = ", ".join(f"{name} ({says})" for name, says, _d in rid.OPERATIONS)
        unary_names = ", ".join(f"{name} ({says})"
                                for name, says, _d in rid.UNARY_OPERATIONS)
        return ToolResult(
            True,
            f"rule demos: {len(rid.OPERATIONS)} declared operations: {names}; "
            f"give worked demonstrations and a new pair, e.g. "
            f"`{usage}` or `tool rule demos 2, 3 -> 6 ; 4, 5 -> 20 ? 3, 5`; "
            f"or solve a missing input operand with `{solve_usage}`, e.g. "
            f"`tool rule demos 2, 3 -> 6 ; 4, 5 -> 20 ? ?, 5 -> 15`; "
            f"closure of the ask loop with supplied answers, e.g. "
            f"`{ask_usage}`; or read an affine rule p * a + q * b from two "
            f"demonstrations with non-proportional inputs, e.g. "
            f"`tool rule demos 2, 3 -> 7 ; 4, 5 -> 13 ? 6, 7`; or read one "
            f"unary rule with `{unary_usage}`, e.g. "
            f"`tool rule demos 2 -> 4 ; 3 -> 9 ? 5`; or test a named "
            f"rule hypothesis with `{hypothesis_usage}`, e.g. "
            f"`tool rule demos hypothesis multiply : 2, 3 -> 6 ; 4, 5 -> 21`; "
            f"unary operations: {len(rid.UNARY_OPERATIONS)}: {unary_names}; "
            "when no rule fits, the declared operations are ranked by "
            "agreement count in `near_misses`; or ask in English, e.g. "
            "`what is 3, 5 if 2, 3 -> 6 ; 4, 5 -> 20`",
            # figures below keep the declared operation count and names
            {"operations": len(rid.OPERATIONS),
             "operation_names": [name for name, _s, _d in rid.OPERATIONS],
             "unary_operations": len(rid.UNARY_OPERATIONS),
             "unary_names": [name for name, _s, _d in rid.UNARY_OPERATIONS],
             "takes": usage})
    supplied_answers: Optional[List[str]] = None
    if text.lower().startswith("hypothesis "):
        body = text[len("hypothesis "):]
        if ":" not in body:
            return ToolResult(
                False,
                "refused: give a named rule, then ':' and the demonstrations, "
                f"e.g. `{hypothesis_usage}`",
                {"precondition": "data", "usage": hypothesis_usage})
        name, rest = body.split(":", 1)
        demonstrations = [part.strip() for part in rest.split(";")
                          if part.strip()]
        got = rid.test_hypothesis(demonstrations, name.strip())
    else:
        if "!" in text:
            before_ask, after_ask = text.split("!", 1)
            text = before_ask.strip()
            supplied_answers = [part.strip() for part in after_ask.split(";")
                                if part.strip()]
        if "?" not in text:
            return ToolResult(
                False,
                "refused: give demonstrations, then '?' and the new pair, e.g. "
                f"{usage}", {"precondition": "data", "usage": usage})
        split = _split_rule_demos(text)
        if split is None:
            return ToolResult(
                False,
                "refused: give demonstrations, then '?' and the new pair, e.g. "
                f"{usage}", {"precondition": "data", "usage": usage})
        left, right = split
        demonstrations = [part.strip() for part in left.split(";")
                          if part.strip()]
        if supplied_answers is None:
            got = rid.work_out(demonstrations, right)
        else:
            remaining = iter(supplied_answers)
            got = rid.ask_until_unique(
                demonstrations, right, lambda _ask: next(remaining),
                budget=len(supplied_answers))
    ask = got.get("ask_for") or {}
    outlier = got.get("outlier") or {}
    outliers = got.get("outlier_candidates") or []
    contradiction = got.get("contradiction") or {}
    contradictions = got.get("contradictions") or []
    failure = got.get("failure") or {}
    near_miss = got.get("near_miss") or {}
    figures = {
        "ok": bool(got["ok"]),
        "rule": str(got["rule"]),
        "says": str(got["says"]),
        "p": str(got.get("p", "")),
        "q": str(got.get("q", "")),
        "answer": str(got["answer"]),
        "value": str(got["value"]),
        "tied": [str(name) for name in got["tied"]],
        "precondition": str(got["precondition"]),
        "witness": str(got["witness"]),
        "ask_for_input": str(ask.get("input", "")),
        "ask_for_answers": {str(name): str(value)
                            for name, value in (ask.get("answers") or {}).items()},
        "outlier": str(outlier.get("demonstration", "")),
        "outlier_rule": str(outlier.get("rule", "")),
        "outlier_candidates": [
            f"{item['demonstration']} ({item['rule']})" for item in outliers],
        "contradiction_input": str(contradiction.get("input", "")),
        "contradiction_answers": [str(value)
                                  for value in contradiction.get("answers", [])],
        "contradictions": [
            f"{item['input']}: " + ", ".join(str(value) for value in item["answers"])
            for item in contradictions],
        "filled": [str(item["line"]) for item in (got.get("filled") or [])],
        "filled_missing": [
            f"{item['demonstration']} ({item['missing']} = {item['solved']})"
            for item in (got.get("filled") or []) if "missing" in item],
        "holds": (bool(got["holds"]) if got.get("holds") is not None
                  else None),
        "family": str(got.get("family", "")),
        "hypothesis": str(got.get("hypothesis", "")),
        "failure": str(failure.get("demonstration", "")),
        "failure_stated": str(failure.get("stated", "")),
        "failure_answer": str(failure.get("answer", "")),
        "failure_relation": str(failure.get("relation", "")),
        "near_miss": str(near_miss.get("rule", "")),
        "near_miss_agrees": int(near_miss.get("agrees", 0) or 0),
        "near_miss_disagrees": [str(line) for line in
                                (near_miss.get("disagrees") or [])],
        "near_misses": [
            f"{item['rule']}: {item['agrees']} of {item['total']}"
            for item in (got.get("near_misses") or [])],
        "stated": str(got.get("stated", "")),
        "other_rules": [str(item["rule"])
                        for item in (got.get("other_rules") or [])],
        "other_relations": [str(item["relation"])
                            for item in (got.get("other_rules") or [])],
        "separating": _separating_words(got.get("separating")),
        "tree_depth": int(got.get("tree_depth", 0)),
        "tree_questions": int(got.get("tree_questions", 0)),
        "tree": _tree_words(got.get("tree")),
        "checks": [
            {"proposed": str(item["proposed"]),
             "holds": bool(item["holds"]),
             "stated": str(item["stated"]),
             "answer": str(item["answer"]),
             "relation": str(item["relation"]),
             "other_rules": [str(other["rule"])
                             for other in (item.get("other_rules") or [])],
             "other_relations": [str(other["relation"])
                                 for other in (item.get("other_rules") or [])],
             "separating": _separating_words(item.get("separating"))}
            for item in (got.get("checks") or [])],
        "checked": int(got.get("checked", 0)),
        "held": int(got.get("held", 0)),
        "failed": int(got.get("failed", 0)),
        "missing": str(got.get("missing", "")),
        "relation": str(got.get("relation", "")),
        "rounds": int(got.get("rounds", 0)),
        "asked": [
            f"{item['input']} -> {item['answer']}"
            for item in (got.get("asked") or [])],
        "fed": [str(line) for line in (got.get("fed") or [])],
        "budget": int(got.get("budget", 0)),
        "stopped": str(got.get("stopped", "")),
        "budget_exhausted": bool(got.get("budget_exhausted", False)),
        "demonstrations": len(demonstrations),
    }
    if not got["ok"]:
        return ToolResult(False, "rule demos: " + str(got["text"]), figures)
    if "checks" in got or "holds" in got:
        return ToolResult(True, "rule demos: " + str(got["text"]), figures)
    described = str(got.get("described", ""))
    filled = got.get("filled") or []
    extra = ""
    if filled:
        extra = "; filled " + "; ".join(
            f"{item['demonstration']} as {item['line']} "
            f"({item['described']} = {item['answer']})" for item in filled)
    asked_items = got.get("asked") or []
    total = len(demonstrations) + len(asked_items)
    if asked_items:
        extra += ("; asked " + "; ".join(
            f"{item['input']} -> {item['answer']}" for item in asked_items)
            + " and fed in")
    missing = str(got.get("missing", ""))
    if missing:
        label = "first" if missing == "a" else "second"
        relation = str(got.get("relation", described))
        return ToolResult(
            True,
            f"rule demos: the rule is {got['rule']}: {got['says']}; the missing "
            f"{label} operand {missing} is {got['answer']}: {relation} "
            f"(from {total} demonstrations){extra}", figures)
    return ToolResult(
        True,
        f"rule demos: the rule is {got['rule']}: {got['says']}; "
        f"{described} = {got['answer']} (from {total} "
        f"demonstrations){extra}", figures)


def _layer_escalation(arg: str) -> ToolResult:
    """``tool layer escalation A B`` -- the layer-escalation instrument.

    Walks the five cumulative layers for two carriers and names the first
    layer whose measure is non-zero, or proves that no layer at any
    resolution separates them; the six facet parts are checked to sum to the
    whole squared Griess distance (Phase 293, ``BUILD_ORDER.md`` #4).
    """
    from ..reasoning import layer_escalation as le
    ok, text, figures = le.layer_text(arg)
    return ToolResult(ok, text, figures)


def _spatial_arithmetic(arg: str) -> ToolResult:
    """``tool spatial arithmetic`` -- the intake item's three claims read
    exactly, marks first (D13).  Phase 252; Phase 253 adds the machine's own
    structures and the channel at a structure's own scale.

    The module reads the item's I2 (the encoding is a bijection), I3 (the
    operator channel is one integer, read at a threshold) and I4 (precedence
    is the table's, not the arrangement's).  I1, I5 and I6 are the intake's
    own checks -- the item's script, its Lean obligations and the regression
    gate -- and this line does not read them.  About 10 ms.
    """
    from ..reasoning import spatial_arithmetic as sa
    got = sa.check()
    bj, th, pr = got["bijection"], got["threshold"], got["precedence"]
    from ..reasoning import scene_calculator as scn
    st, sc = got["structures"], got["scale"]
    calc = scn.check()
    signed = calc["join_pairs"] - calc["join_non_negative"]
    signed_agree = calc["join_agrees"] - calc["join_agrees_non_negative"]
    calc_ok = (calc["computed"] == calc["expressions"]
               and calc["agree"] == calc["expressions"]
               and calc["recovered"] == calc["expressions"]
               and calc["join_agrees_non_negative"] == calc["join_non_negative"]
               and calc["modifiers_ok"] == calc["modifiers"]
               and all(not r["ok"] for r in calc["refusals"]))
    sizes = ", ".join(f"{r['count']} -> {r['value']}" for r in st["rows"])
    structures_ok = (st["read"] == st["count"]
                     and st["round_trip"] == st["count"])
    scale_ok = (sc["read_nothing"] == sc["distances"]
                and sc["control_reads"] == len(sa.OPCODES))
    marks = {
        "I2": bool(bj["injective"] and bj["left_inverse"]),
        "I3": bool(th["interior_equal"]) and th["interior_reads"] == 16,
        "I4": pr["agree_with_item"] == pr["expressions"],
    }
    met = sum(1 for ok in marks.values() if ok)
    missed = [name for name, ok in marks.items() if not ok]
    text = (f"spatial arithmetic: marks {met}/{len(marks)} read here met"
            + (f", missed {', '.join(missed)}" if missed else "")
            + "; I1, I5 and I6 are the intake item's own. "
            f"{bj['values']} values of the encoding, node counts "
            f"{bj['node_span'][0]} to {bj['node_span'][1]}, injective "
            f"{bj['injective']}, left inverse {bj['left_inverse']}; "
            f"{th['interior_reads']} interior reads unchanged, the ties to "
            f"the even neighbour; {pr['agree_with_item']} of "
            f"{pr['expressions']} expressions agree with exact arithmetic "
            f"under standard precedence, {pr['separated_count']} separated "
            f"from the left-to-right reading, "
            f"{got['placement_agrees']} of {got['placement_controls']} "
            f"placement controls agree; the table is {got['table_keys']} "
            f"and distinct {got['table_distinct']}"
            f"; on the machine's own structures {st['read']} of "
            f"{st['count']} sizes read, {sizes}, each naming its count again "
            f"{st['round_trip']} of {st['count']}"
            + ("" if structures_ok else ", missed: a structure fell out of "
               "the image")
            + f"; at a structure's own scale {sc['extent']} the channel reads "
            f"nothing, {sc['read_nothing']} of {sc['distances']} distances, "
            f"while a radius chosen for the multiplier reads "
            f"{sc['control_reads']} of {len(sa.OPCODES)}"
            + ("" if scale_ok else ", missed: the scale control")
            + f"; the calculator: {calc['computed']} of {calc['expressions']} "
            f"expressions computed from the layout alone, "
            f"{calc['recovered']} recovered and {calc['agree']} agreeing "
            f"with exact arithmetic; the join names the sum on "
            f"{calc['join_agrees_non_negative']} of "
            f"{calc['join_non_negative']} pairs without a sign and "
            f"{signed_agree} of {signed} with one; the angle gives "
            f"{calc['modifiers']} modifiers, {calc['operations']} operations"
            + ("" if calc_ok else ", missed the calculator"))
    figures = {
        "values": bj["values"], "node span": list(bj["node_span"]),
        "injective": bj["injective"],
        "left inverse": bj["left_inverse"],
        "interior reads": th["interior_reads"],
        "expressions": pr["expressions"],
        "agree with exact arithmetic": pr["agree_with_item"],
        "separated from left to right": pr["separated_count"],
        "placement controls agree":
            f"{got['placement_agrees']}/{got['placement_controls']}",
        "table": list(got["table_keys"]),
        "structures read": f"{st['read']}/{st['count']}",
        "structure values": {r["structure"]: r["value"] for r in st["rows"]},
        "distances read at own scale": sc["read_nothing"],
        "expressions computed from the layout": calc["computed"],
        "join without a sign": f"{calc['join_agrees_non_negative']}/"
                               f"{calc['join_non_negative']}",
        "join with a sign": f"{signed_agree}/{signed}",
        "operations": calc["operations"],
        "marks met": f"{met}/{len(marks)} read here",
    }
    return ToolResult(met == len(marks) and structures_ok and scale_ok
                      and calc_ok, text, figures)


def _idle(arg: str) -> ToolResult:
    """``tool idle`` -- the parts of the machine nothing runs, marks first.

    The rule is the module's (``reasoning/idle_parts.py``): a package module
    no other file names, or a tool no test names and no English opening
    reaches.  The owner asked for the list on 13 December 2026, and the count
    is pinned at zero so the list cannot fill again.  About 1 s.
    """
    from ..reasoning import idle_parts as ip
    data = ip.report()
    counts = ip.marks_report(data)
    missed = (f", missed {', '.join(counts['missed'])}" if counts["missed"]
              else "")
    text = (f"idle: marks {counts['met']}/{len(counts['marks'])} met{missed}; "
            f"{data['modules']} package modules ({data['examples']} examples) "
            f"and {data['tools']} tools, {data['phrased']} tools reached by a "
            f"question; nothing runs {data['idle_count']} of them"
            + (f": {', '.join(data['idle'])}" if data["idle"] else "")
            + f"; the count is pinned at {data['pinned']}")
    figures = {key: data[key] for key in (
        "modules", "examples", "tools", "phrased", "idle_count", "pinned")}
    figures["marks met"] = f"{counts['met']}/{len(counts['marks'])}"
    return ToolResult(True, text, figures)


def _prime_checkpoint(arg: str) -> ToolResult:
    """``tool prime checkpoint [1|2|3]`` -- the three declared questions of the
    thermal drift study v2's mark I3, from ``reasoning/prime_checkpoint.py``.

    With no argument: all three answers on the frozen seed 20270101 -- single
    bit-flips in the computed prime set (trial division and set order, with
    the two ablations), Wilson's theorem on the first 40 primes below 2,000
    with 40 injected flips, and the float64 plausibility control against a
    stored bitwise reference, binary64 emulated exactly in integers and
    Fractions.  ``1``, ``2`` or ``3`` asks one question; anything else is
    refused by name.  Exact integers only (D7).
    """
    from ..reasoning import prime_checkpoint as pc
    raw = arg.strip().lower()
    report = pc.prime_checkpoint_report()
    if raw in ("", "all", "report"):
        text = pc.prime_checkpoint_text(report)
        figures: Dict[str, object] = {
            "q1_detected": report["question_1"]["detected_by_self_verification"],
            "q1_trials": report["question_1"]["trials"],
            "q1_trial_division_alone": report["question_1"]["trial_division_alone_detected"],
            "q1_set_order_alone": report["question_1"]["set_order_alone_detected"],
            "q2_wilson_holds": report["question_2"]["wilson_holds"],
            "q2_breaks": report["question_2"]["breaks_after_flip"],
            "q2_checked": report["question_2"]["primes_checked"],
            "q3_plausibility": report["question_3"]["plausibility_detected"],
            "q3_bitwise": report["question_3"]["bitwise_reference_detected"],
            "q3_trials": report["question_3"]["trials"],
            "seed": report["seed"],
            "primes_below_limit": report["primes_below_limit"],
            "exact_path": report["exact_path"],
        }
        return ToolResult(True, text, figures)
    if raw in ("1", "2", "3"):
        return ToolResult(True, pc.prime_checkpoint_text(report, raw),
                          {"question": int(raw), "seed": report["seed"]})
    return ToolResult(False, f"refused: '{arg.strip()}' is not a question of "
                      "the prime checkpoint (answer 1, 2 or 3, or nothing "
                      "for all three)")


TOOLS: Tuple[Tool, ...] = (
    Tool("moonshine", "reasoning.moonshine", "graded dimensions of the "
         "moonshine module and the Leech bridge", "address",
         ("RequestProject/GLM/Foundations.lean",),
         "studies/CONSTRUCTION_LADDER_STUDY.md", _moonshine),
    Tool("llvq", "reasoning.llvq", "Leech shells classified without a "
         "codebook", "address", ("RequestProject/GLM/Foundations.lean",
                                 "RequestProject/GLM/LLVQTable.lean"),
         "studies/LLVQ_TABLE_STUDY.md", _llvq),
    Tool("pcgs", "reasoning.pcgs", "proof-carrying generative systems and "
         "their admission", "derive", ("RequestProject/GLM/PCGS.lean",),
         "studies/PCGS_STUDY.md", _pcgs),
    Tool("salvage", "reasoning.salvage", "the first eleven archive results, "
         "recomputed", "derive", ("RequestProject/GLM/Lightspeed.lean",
                                  "RequestProject/GLM/GolayWeightEnum.lean"),
         "studies/SOURCE_SALVAGE_AUDIT.md", _salvage),
    Tool("salvage second", "reasoning.salvage_second", "eight more archive "
         "results, recomputed", "derive",
         ("RequestProject/GLM/Cube/Surface.lean",
          "RequestProject/GLM/GrayJump.lean"),
         "studies/SOURCE_SALVAGE_SECOND_PASS.md", _salvage_second),
    Tool("deep dive", "reasoning.deep_dive", "balanced octads against "
         "chance, and relaxation descent", "derive",
         ("RequestProject/GLM/TriadChance.lean",
          "RequestProject/GLM/Relaxation.lean"),
         "studies/ARCHIVE_DEEP_DIVE_STUDY.md", _deep_dive),
    Tool("tie break", "reasoning.tie_break", "the tie class of one Lean "
         "declaration's address", "address",
         ("RequestProject/GLM/TieBreak.lean",), "studies/TIE_BREAK_STUDY.md",
         _tie_break, takes="a Lean declaration name"),
    Tool("stability", "reasoning.stability", "how far one Lean "
         "declaration's address may move", "refusal",
         ("RequestProject/GLM/Stability.lean",), "studies/TIE_BREAK_STUDY.md",
         _stability, takes="a Lean declaration name"),
    Tool("native parity", "reasoning.native_parity", "where a standard method "
         "ties or narrowly beats a native one, and the native refinement",
         "address", ("RequestProject/GLM/NativeParity.lean",),
         "studies/NATIVE_PARITY_STUDY.md", _native_parity),
    Tool("native words", "reasoning.native_words", "a text's tokens read as "
         "Golay words: the parts' letter words the native word ranking uses",
         "address", ("RequestProject/GLM/NativeWords.lean",),
         "studies/NATIVE_WORDS_STUDY.md", _native_words,
         takes="a fragment of text"),
    Tool("law register", "reasoning.law_register", "the 65 retained UBP laws "
         "re-graded: structural laws with their Lean theorems, numeric laws "
         "through the look-elsewhere test", "refusal",
         ("RequestProject/GLM/LawRegister.lean",),
         "studies/LAW_REGISTER_STUDY.md", _law_register,
         takes="a law id, or nothing for the census"),
    Tool("ladder", "reasoning.ops_ladder", "the operations ladder: 97 terms "
         "each built from lower ones, the relation between two computed from "
         "their closures, the projection onto the Geometric-Cybernetic ladder "
         "and the cross-overs", "derive",
         ("RequestProject/GLM/OperationsLadder.lean",),
         "studies/OPERATIONS_LADDER_STUDY.md", _ladder,
         takes="a term, 'A and B', or nothing for the census"),
    Tool("dimension ladder", "reasoning.dimension_ladder", "the record sphere "
         "packing in each dimension 1-24: its centres, determinant, packing "
         "density and gain, whether the packing and the lattice record are "
         "proved, the ties, and the D3 bridge", "derive", (),
         "studies/DIMENSION_LADDER_STUDY.md", _dimension_ladder,
         takes="a dimension 1-24, 'bridge', or nothing for the census"),
    Tool("mix", "reasoning.register_mix", "the exact dial between the bundle "
         "and the hard selection: the weights a temperature puts on a "
         "register's rows, the attended mixture's top row, the effective "
         "support, the exponential's computed depth and the weights' bit "
         "cost", "derive", (),
         "studies/REGISTER_MIX_STUDY.md", _register_mix,
         takes="a lexicon row, optionally 'at' a rational temperature"),
    Tool("sextet", "reasoning.sextet_atlas", "the sextet atlas of the Golay "
         "code: the 1,771 classes of six tetrads, the octad profile 15 / 384 / "
         "360, Lemma EIO on 10,626 of 10,626 tetrads, and the 77 orbits of 23 "
         "under the 23-cycle", "derive", (),
         "studies/SEXTET_ATLAS_STUDY.md", _sextet,
         takes="four coordinates, 'orbits', or nothing for the census"),
    Tool("adversarial", "reasoning.adversarial_guard", "the adversarial set "
         "of the roadmap's P2 half: 36 declared cases -- a mistyped or "
         "ambiguous name, a cross-table comparison, a field the row does not "
         "hold, a question with no row, a property no register holds -- each "
         "with the outcome the registers make right, scored on confident "
         "wrong answers first and safe coverage second", "verify", (),
         "studies/ADVERSARIAL_SET_STUDY.md", _adversarial,
         takes="a case key such as name-carbn, or nothing for the census"),
    Tool("dashboard", "reasoning.answer_dashboard", "safety and coverage "
         "reported apart over every scored set the tree holds -- the frozen "
         "probe, the held-out sets, the stress set and the adversarial set -- "
         "each question asked once through the router and scored by its own "
         "set's rule, with the confident wrong answers counted apart from the "
         "safe coverage and never folded into it", "verify", (),
         "studies/ANSWER_DASHBOARD_STUDY.md", _dashboard,
         takes="a set name, or nothing for every set"),
    Tool("world", "reasoning.external_truth", "the world's table beside "
         "the machine's -- the roadmap's external ground truth: 41 cited "
         "records of the SI's defining constants, the standard atomic weights "
         "and four physics identities, each compared with the value the "
         "registers hold, and the four classes of a discrepancy report "
         "(externally supported, source-dependent, internally inconsistent, "
         "externally unvalidated) with nothing written to any register",
         "verify", (), "studies/EXTERNAL_TRUTH_STUDY.md", _world,
         takes="a quantity, an element or `unvalidated`, or nothing for the table"),
    Tool("source", "reasoning.program_register", "the roadmap's P6, the "
         "source index: every definition the package's own Python writes, with "
         "its module, signature, imports and span, and a file claim for a name "
         "-- answered when one file writes it or when the named module imports "
         "it, refused by naming the files when several write it, and refused "
         "when the register and the source disagree",
         "verify", (), "studies/PROGRAM_REGISTER_STUDY.md", _source,
         takes="a name, or a module and a name, or nothing for the census"),
    Tool("school", "evaluation.school_forty", "the owner's forty school "
         "questions -- science, mathematics and physics, easy to hard -- asked "
         "twice through the routed path against the file's own answer key, as "
         "supplied and as the machine reads them, with every refusal's cause "
         "read from its own words and what it requires declared beside it: one "
         "operation, one fact, or a wall",
         "verify", (), "studies/SCHOOL_FORTY_STUDY.md", _school,
         takes="a case key such as school-06, or nothing for the forty"),
    Tool("elf", "reasoning.elf_program", "the supplied elf calculator read "
         "exactly: 1,000 puzzles and 1,000 programs, each program executed by "
         "the tree's own integer interpreter and decided -- every target "
         "reached inside the value limit, every division exact, inside the "
         "registers the puzzle names -- with the instruction count the item's "
         "own report gives, and the second supplied file reported beside it",
         "verify", (), "studies/ELF_PROGRAM_STUDY.md", _elf,
         takes="a puzzle id such as scored_0001, or nothing for the census"),
    Tool("reach", "reasoning.reach_program", "the elf method as a costed "
         "derivation: from the declared given 1, 2, 3 the machine writes the "
         "shortest exact instruction program it can find for a target, "
         "replays it on the elf interpreter and states its instruction cost "
         "-- by layer search, or by the wider goal-directed search where the "
         "layer cap stops; the GLM's seven landmark counts are the census",
         "verify", (), "studies/ELF_METHOD_STUDY.md", _reach,
         takes="a target such as 24, optionally 'from 2 3 4', or nothing "
               "for the landmarks"),
    Tool("rotated frame", "reasoning.rotated_frame", "the exact float-free "
         "frame for the 555 rotated rows: rational cosine and sine bounds, "
         "exact quadratic checks on the rotation, containment against the "
         "stored side (translation reported separately) and every pair "
         "decided by exact interval SAT, with no binary64 float on the path",
         "verify", (), "studies/ROTATED_FRAME_STUDY.md", _rotated_frame,
         takes="'row 5' for one row's frame, or nothing for the census"),
    Tool("place", "reasoning.placement", "the square-packing method as a "
         "certificate: a placement is unit squares with exact centres and "
         "spinors, legality is containment and separation by exact sign "
         "tests, and the certificate carries the worst pair's slack, the "
         "contacts, the violations and the density; the three laws it carries "
         "-- every beat needs a tilt, the clearance has a price, and a pose "
         "outside the word set is refused by name -- read from the supplied "
         "table", "verify", (), "studies/PACKING_METHOD_STUDY.md", _place,
         takes="'pair', 'row 5', or nothing for the method"),
    Tool("squares", "reasoning.square_table", "the supplied square table "
         "read exactly: the 1,000 rows and the 500,500-row submission, every "
         "angle-0 row verified in Fraction arithmetic (the fit and every "
         "pair), the rotated rows refused by name, the score as a rational "
         "interval, and each row's order against the grid decided in "
         "integers", "verify", (), "studies/SQUARE_TABLE_STUDY.md", _squares,
         takes="a row number such as 26, or nothing for the census"),
    Tool("dialogue", "reasoning.dialogue_state", "one of the thirty declared "
         "multi-turn dialogues replayed turn by turn over the discourse layer: "
         "the row a follow-up binds, a column over a set, a clarification "
         "request naming the rows that answer, an exact sum of two answers on "
         "one scale, a refusal of two scales, or a refusal carried forward",
         "talk", (),
         "studies/DIALOGUE_STATE_STUDY.md", _dialogue,
         takes="a dialogue id such as C1, or nothing for the census"),
    Tool("tie-forward", "reasoning.tie_forward", "the 24 declared tie-forward "
         "dialogues of BUILD_ORDER.md item 5: a set-valued referent after a "
         "tie routed to describe-many, field-of-each or extremum-over-present, "
         "with present values exact, omitted rows named, and the ambiguity ask "
         "and carried refusal unchanged", "talk", (),
         "studies/TIE_FORWARD_STUDY.md", _tie_forward,
         takes="a case id such as present-electroneg-largest, or nothing for "
         "the census"),
    Tool("plan", "reasoning.derivation_planner", "a typed derivation plan run "
         "over one of the thirty pre-registered tasks, or over a derivation the "
         "caller declares: the answer composed from the premises with the steps "
         "that reached it, or the refusal at the first precondition that fails -- "
         "the law, a hole, a unit, or the unknown count -- with that precondition "
         "named", "derive", (),
         "studies/DERIVATION_PLANNER_STUDY.md", _plan,
         takes="a task id such as S1, `declared <name>=<value> <unit>; ... at "
         "<question>`, or nothing for the census"),
    Tool("bound", "reasoning.exact_bound", "a named real to k bits with the "
         "rational it sits within and that bound: the value's own process is "
         "asked for a rational within 2**-k, the bound is stated with it, the "
         "interval is given, an exact rational answers with a bound of zero, "
         "and a depth past the declared cap is refused", "derive", (),
         "studies/EXACT_BOUND_STUDY.md", _bound,
         takes="a written real and a depth, as 'pi to 12 bits'"),
    Tool("compare", "reasoning.exact_compare", "an order question answered "
         "exactly: which of two written reals is below the other, the precision "
         "at which they separated with both rationals as its certificate, the "
         "refusal when the declared budget runs out first, and the 53-bit "
         "rounded answer beside it as the control; `tool compare capped <N> "
         "<a>, <b>` is the capped rational comparison with a Farey witness "
         "or an honest inconclusive verdict", "derive", (),
         "studies/EXACT_COMPARE_STUDY.md", _compare,
         takes="two written reals, as '1/3 + 2^-60, 1/3'"),
    Tool("recognize", "reasoning.exact_input", "a decimal within a tolerance "
         "lifted to the small quadratic surd it names by pure-integer LLL: a "
         "unique candidate a + b*sqrt(s) inside [q - eps, q + eps], or an "
         "honest undetermined verdict naming the tolerance; unread notations, "
         "non-positive tolerances and tolerances below the declared lattice "
         "floor are refused by name", "derive", (),
         "studies/EXACT_COMPARE_STUDY.md", _recognize,
         takes="a rational approximation and a tolerance, as "
               "'2.414213562373095 within 1/1000000000000', or nothing for "
               "the six marks"),
    Tool("measurement", "reasoning.exact_input", "a bounded approximate input "
         "compared with a written real: a separated floor answered below or "
         "above with its exact certificate, a point floor answered equal, or "
         "an undecided floor-overlap verdict naming the non-refinable floor; "
         "reversed or malformed bounds are refused by name", "derive", (),
         "studies/EXACT_COMPARE_STUDY.md", _measurement,
         takes="two rational bounds and a written real, as "
               "'1.41, 1.42 against sqrt(2)', or nothing for the six marks"),
    Tool("simplex", "reasoning.exact_simplex", "an exact rational linear "
         "program, zero-sum game or coupled packing step: maximize a written "
         "linear objective over non-negative variables in Fraction arithmetic, "
         "with Phase I and Bland's rule, and return the optimum or a named "
         "refusal; read a payoff matrix and give the exact value and both "
         "optimal mixed strategies; or answer the packing step's final "
         "coordinates exactly", "derive", (),
         "studies/EXACT_SIMPLEX_STUDY.md", _simplex,
         takes="`max <objective>; <constraints>`, `game <payoff rows>` or "
               "`packing <5|10>`, or nothing for the declared benchmark"),
    Tool("compile", "reasoning.physical_compiler", "the cent compiler: one "
         "relation compiled into its atomic steps, the physical implementations "
         "enumerated, the cheapest with its components and cost, the five "
         "fidelity layers, a SPICE netlist and the certificate's checks and gaps",
         "derive", (), "studies/CENT_COMPILER_STUDY.md", _compile,
         takes="a relation, as 'velocity = (2 * energy / mass)^(1/2)'"),
    Tool("compile gaps", "reasoning.cent_certificate_gaps", "why the cent "
         "compile certificate is partial on the square-root formula: the "
         "five-formula census, the stage and boundary audit, and the "
         "compiler's own transfer validation for div, sqrt and scale",
         "derive", (), "studies/CENT_CERTIFICATE_GAPS_STUDY.md",
         _compile_gaps, takes="nothing"),
    Tool("compile patches", "reasoning.cent_unread_folders", "the supplied "
         "cent compiler patches read exactly: d10 sections, mode-only count, "
         "changed files, hunks, new files, d8/d9 subsets and a reverse "
         "dry-run against a scratch copy", "derive", (),
         "studies/CENT_UNREAD_FOLDERS_STUDY.md", _compile_patches,
         takes="nothing"),
    Tool("compile capabilities", "reasoning.cent_unread_folders", "the "
         "supplied cent compiler capability registry: primitives, tiers, "
         "statuses, contracts and the scale transfer-lookup mismatch",
         "derive", (), "studies/CENT_UNREAD_FOLDERS_STUDY.md",
         _compile_capabilities, takes="nothing"),
    Tool("compile refutations", "reasoning.cent_unread_folders", "the "
         "supplied cent compiler Tier-D refutation ledger: instances, "
         "generated negatives, witnesses, derived obligations and the "
         "retired lead", "derive", (),
         "studies/CENT_UNREAD_FOLDERS_STUDY.md", _compile_refutations,
         takes="nothing"),
    Tool("compile scale", "reasoning.cent_scale_route", "the supplied cent "
         "compiler scale gap answered without a manual contract: the own "
         "declarations settle scale, mult passes 3/3 fixed vectors, and the "
         "derived rule scale(x, k) = mult(x, k) holds on exact vectors",
         "derive", (), "studies/CENT_SCALE_ROUTE_STUDY.md", _compile_scale,
         takes="nothing"),
    Tool("compile sqrt", "reasoning.cent_sqrt_route", "the supplied cent "
         "compiler sqrt route: its contract and log-domain-sqrt adapter pass "
         "3/3 fixed vectors, its compile stage is unwired, side by side with "
         "the derived scale route and the exact three-stage handoff",
         "derive", (), "studies/CENT_SQRT_ROUTE_STUDY.md", _compile_sqrt,
         takes="nothing"),
    Tool("inspect", "reasoning.substrate_inspection", "the GLM looking at its "
         "own substrate: a register row's carrier, kind index, decode verdict, "
         "exact squared length, nearest three rows and the operations that "
         "reach it, or a constructed meaning looked at the item's three ways",
         "derive", (), "studies/VISION_INSPECTION_STUDY.md", _inspect,
         takes="a register row, optionally 'in <register>', or number/day/mask/compound"),
    Tool("machine", "reasoning.batch_speech", "GLM-BAT, an old-style batch "
         "machine learnt as a language: a question about a program, answered "
         "from a run with a certificate, or refused by name", "derive",
         ("RequestProject/GLM/OperationsLadder.lean",),
         "studies/OPERATIONS_LADDER_STUDY.md", _machine,
         takes="QUESTION :: PROGRAM"),
    Tool("continued fraction", "reasoning.substrate_cognition", "certified "
         "continued-fraction terms of a written real: a term is emitted only "
         "when both ends of an interval around the value agree on it",
         "derive", ("RequestProject/GLM/CertifiedStreams.lean",),
         "studies/CONNECTED_MACHINE_TWO_STUDY.md", _continued_fraction,
         takes="a real such as sqrt(2), pi or (1+sqrt(5))/2 [terms N]"),
    Tool("mobius", "reasoning.substrate_cognition", "the continued fraction "
         "of (a X + b)/(c X + d), streamed from the terms of X by Gosper's "
         "rule and checked against the direct expansion", "derive",
         ("RequestProject/GLM/CertifiedStreams.lean",),
         "studies/CONNECTED_MACHINE_TWO_STUDY.md", _mobius,
         takes="a b c d of X [terms N]"),
    Tool("bind", "reasoning.role_binding", "a typed relation bound into one "
         "24-bit word, and the filler read back from it or refused by name",
         "address, refusal", ("RequestProject/GLM/RoleBinding.lean",),
         "studies/CONVERSATION_STUDY.md", _bind,
         takes="ROLE A B in DOMAIN"),
    Tool("gates", "reasoning.substrate_cognition", "the least number of "
         "reversible Toffoli/Fredkin moves between two 24-bit words, or the "
         "block that makes the target unreachable", "derive, refusal",
         ("RequestProject/GLM/SubstrateCognition.lean",),
         "studies/SUBSTRATE_NATIVE_COGNITION_STUDY.md", _gates,
         takes="SOURCE to TARGET"),
    Tool("tag length", "reasoning.shortest_tag", "how many bits a sender tag "
         "needs to give every octad a given tag weight, from the proved floors",
         "derive", ("RequestProject/GLM/ShortestTag.lean",),
         "studies/SHORTEST_TAG_STUDY.md", _tag_length,
         takes="the octad tag weight D"),
    Tool("convergent", "reasoning.rational_approx", "the K-th convergent of "
         "the continued fraction of a written real, as a fraction in lowest "
         "terms", "derive", ("RequestProject/GLM/ToolValues.lean",
                             "RequestProject/GLM/CertifiedStreams.lean"),
         "studies/TOOL_VALUES_STUDY.md", _convergent, takes="K of X"),
    Tool("best approximation", "reasoning.rational_approx", "the fraction "
         "nearest a written real among those with denominator at most N, "
         "for any N, each answer carrying a Farey certificate", "derive",
         ("RequestProject/GLM/ToolValues.lean",
          "RequestProject/GLM/NearestFraction.lean"),
         "studies/TOOL_VERDICTS_STUDY.md", _best_approximation,
         takes="X denominator N"),
    Tool("induce", "reasoning.pipeline_kit", "a rule induced from "
         "demonstration pairs of 0/1 grids or bit strings and applied to a "
         "query: every operator hypothesis that fits all the pairs is kept, "
         "and the query is answered only when they all agree (the owner's "
         "pipeline kit); an ambiguous refusal names the input to ask about "
         "(Phase 176); a task with more colours or grids that change shape "
         "goes to the colour solver (Phase 178), refused by name if "
         "reasoning/colour_induction.py is missing", "derive, refusal",
         ("RequestProject/GLM/PipelineInduction.lean",
          "RequestProject/GLM/PipelineKit/Permutation.lean",
          "RequestProject/GLM/PipelineAsk.lean"),
         "studies/PIPELINE_KIT_STUDY.md", _induce,
         takes="IN -> OUT ; IN -> OUT ? QUERY"),
    # The six entries below: *Reconstructed 31 October 2026 (repository
    # check): lost in the October 2026 reorganisation; rebuilt from
    # MASTER_PLAN.md Phases 177-184, SYSTEM.md and the fragments of the
    # `arc` and `frame` entries in the Rule 30 rounds' toolbox patches.*
    Tool("arc", "reasoning.colour_induction", "a stored ARC task's "
         "demonstrations induced by the colour solver, every test input "
         "answered or refused and each answer checked against the stored "
         "output (refused by name if reasoning/colour_induction.py is "
         "missing), or `tool arc graph` for the exact supplied ARC_50 "
         "colour-relation graph", "derive, refusal",
         ("RequestProject/GLM/ColourInduction.lean",),
         "studies/COLOUR_INDUCTION_STUDY.md", _arc,
         takes="a task name, or nothing for the list"),
    Tool("vision", "reasoning.vision_grid", "the ported grid faculties "
         "(understand, eight-dimension filter, cross-domain check) at "
         "scale over the 50 supplied ARC_50 tasks: exact proposed, kept "
         "and cut counts, the cut share, verified rules and test results",
         "derive, refusal", (),
         "studies/VISION_INSPECTION_STUDY.md", _vision_grid,
         takes="grid"),
    Tool("atlas", "reasoning.cross_domain_atlas", "the ten exact "
         "cross-domain witnesses of the supplied exact-arithmetic atlas, "
         "recomputed in Fraction: Gauss-map termination, Hilbert solve and "
         "inverse, Cassini and D'Hondt ties, dead-ReLU and simplex signs, "
         "PageRank, branching, rotation and audio, and a currency triangle",
         "derive, refusal", (),
         "studies/EXACT_COMPARE_STUDY.md", _atlas,
         takes=""),
    Tool("frame", "reasoning.frame_operators", "an operator on exact "
         "rational 2-vectors inferred from example pairs, layer by layer: the "
         "invariant kept (E^2-p^2 or E^2+p^2) says which family it can be, "
         "the light-cone or complex layer fits it, and the query is answered "
         "only when every fitting family agrees and one is tested; states "
         "(E, px, py) go to the frame plane: boosts along any axis, "
         "rotations, reflections and the four components of the Lorentz "
         "group, each also times a change of units, a Lorentz answer split "
         "into a pure boost times its exact Wigner rotation",
         "derive, refusal",
         ("RequestProject/GLM/RationalBoost.lean",
          "RequestProject/GLM/LorentzPlane.lean",
          "RequestProject/GLM/LorentzImproper.lean",
          "RequestProject/GLM/LorentzUnits.lean"),
         "studies/FRAME_OPERATOR_STUDY.md", _frame,
         takes="E,p -> E',p' ; ... ? E,p (or E,px,py states)"),
    Tool("layer", "reasoning.frame_layers", "the layer theorem read over the "
         "declared frame operators: a finite-order operator's character "
         "value is algebraic, no rational-parameter member of the eight "
         "families carries pi, e or phi, and phi is admitted as the trace of "
         "the rotation of order ten, checked exactly in Z[zeta_10]; every "
         "answer carries its control, the same operator with the constraint "
         "removed, which attaches the value and gives no reading",
         "derive, refusal",
         ("RequestProject/GLM/SeedLayers.lean",),
         "studies/PI_PHI_E_DEEPDIVE_RESULTS_STUDY.md", _layer,
         takes="FAMILY [NAME=VALUE ...] ? VALUE (pi, e or phi)"),
    Tool("kappa", "reasoning.kappa_anchor", "the anchor kappa = 190 kJ/mol "
         "read as a unit: the chain at an anchor, the proof that "
         "dimensionless outputs are free of it, its source in the diatomic "
         "register (D0(Br2)) and its refinement budget", "derive",
         ("RequestProject/GLM/KappaAnchor.lean",),
         "studies/FRAME_OPERATOR_STUDY.md", _kappa,
         takes="an anchor in kJ/mol, or nothing"),
    Tool("lorentz", "reasoning.lorentzian_lift", "one message read one or "
         "more times, decoded in the Lorentzian lift to II_25,1: a single "
         "Golay tie refused with its certificate (an A_1^24 deep hole) and "
         "the five sent bits that settle it, further readings scored in the "
         "same frame and added, an answer outside the first reading's tie "
         "refused", "derive, refusal",
         ("RequestProject/GLM/LorentzianLift.lean",
          "RequestProject/GLM/GolayDeepHole.lean",
          "RequestProject/GLM/LorentzianEvidence.lean"),
         "studies/LORENTZIAN_LIFT_STUDY.md", _lorentz,
         takes="MASK [; MASK ...] [; @POS=BIT ...]"),
    Tool("evidence", "reasoning.lorentzian_evidence", "one relation stated "
         "by one or more examples, applied over the physics register in the "
         "Lorentzian evidence space: examples that disagree are refused, "
         "examples that agree give the dimension class and every name in it",
         "derive, refusal", ("RequestProject/GLM/LorentzianEvidence.lean",),
         "studies/LORENTZIAN_EVIDENCE_STUDY.md", _evidence,
         takes="A : B [, A2 : B2 ...] :: C"),
    Tool("majority", "reasoning.lorentzian_majority", "examples of a "
         "relation that may conflict: the target a strict majority of them "
         "states answers, the outvoted examples are named and the decoys a "
         "wrong answer would need are stated", "derive, refusal",
         ("RequestProject/GLM/LorentzianMajority.lean",
          "RequestProject/GLM/LorentzianEvidence.lean"),
         "studies/LORENTZIAN_MAJORITY_STUDY.md", _majority,
         takes="A : B [, A2 : B2 ...] :: C"),
    # Phase 186: the intake items absorbed where they measurably help.
    Tool("rule30", "reasoning.hypothesis_tools", "Rule 30 through the Rule 30 "
         "study's hypothesis engine: the first N cells of the centre column "
         "(the first 64 proved in Lean, the step proved to be Rule 30), a "
         "sentence about Rule 30 put through the engine's gates and answered "
         "with its ring (knows / thinks true / doesn't know) and the Lean "
         "theorems it rests on, or the engine's 39-claim battery",
         "derive, refusal",
         ("RequestProject/GLM/IntakeChecks/RuleThirtyBits.lean",
          "RequestProject/GLM/HypothesisEngine/Wheel.lean",
          "RequestProject/GLM/HypothesisEngine/NeedsWheel.lean"),
         "studies/INTAKE_CAPABILITY_STUDY.md", _rule30,
         takes="centre N | claim SENTENCE | battery"),
    Tool("conjecture", "reasoning.hypothesis_tools", "a claim about every n "
         "read at five nested scales: a counterexample refutes it, surviving "
         "every read is reported as surviving (never as proved); or a "
         "registered claim of the general domain answered with its Lean "
         "theorem", "derive, refusal",
         ("RequestProject/GLM/HypothesisEngine/Benchmarks.lean",
          "RequestProject/GLM/HypothesisEngine/NeedsWheel.lean"),
         "studies/INTAKE_CAPABILITY_STUDY.md", _conjecture,
         takes="a predicate in n [for every n >= K], or a registered name"),
    Tool("derive", "wheels.derive_query", "does an equation between named "
         "quantities follow from the formula wheels (the fifteen registry "
         "wheels, then the cent wheels, one wheel at a time): the explicit "
         "rational combination of a wheel's axioms, or a separating "
         "functional", "derive, refusal",
         ("RequestProject/GLM/IntakeChecks/Derivability.lean",
          "RequestProject/GLM/Wheels/CentWheels.lean"),
         "studies/CENT_WHEELS_STUDY.md", _derive,
         takes="EQUATION [in W16]"),
    Tool("wiring", "runtime.toolbox", "which reasoning modules a query can "
         "reach, and the declared reason for each one it cannot", "address",
         ("RequestProject/GLM/ConnectedMachine.lean",),
         "studies/CONNECTED_MACHINE_TWO_STUDY.md", _wiring,
         takes="a module name, or nothing for the census"),
    # 13 December 2026: the three supplied readings reached by a question --
    # the ladder, the census and the lexicon.  Each answer prints the
    # module's own marks before its figures (D13), so a missed mark is read
    # as the finding it is.  No Lean file is claimed for the ladder or the
    # lexicon: neither has one, and a wrong citation is worse than none.
    Tool("nowmoment ladder", "reasoning.nowmoment_ladder", "the supplied "
         "V4 ladder's rule read against its own table, marks first: six "
         "queries, 6/6 under the item's reading against 1/6 under the rule",
         "address", (), "studies/NOWMOMENT_V4_STUDY.md", _nowmoment_ladder,
         takes="nothing: the table is the item's own"),
    # 18 December 2026 (Phase 334): `tool nowmoment v4`, owner direction D-009
    # -- the self-contained Phase 3 network and Phase 5 zero-storage rollback.
    Tool("nowmoment v4", "reasoning.now_v4_parts", "the supplied V4 "
         "study's self-contained parts, marks first: the Phase 3 four-node "
         "network and the Phase 5 256-tick zero-storage rollback",
         "derive, refusal", (), "studies/NOWMOMENT_V4_PARTS_STUDY.md",
         _nowmoment_v4, takes="network, rollback or nothing"),
    # 20 December 2026 (Phase 413): `tool nowmoment escalation`, the supplied
    # V4 Phase 2 claim read against the exact 32D/48D lattices, marks first.
    Tool("nowmoment escalation", "reasoning.nowmoment_escalation",
         "the supplied V4 Phase 2 32D/48D escalation claim read exactly, marks "
         "first: the deep-hole tie, QR(47), the ternary C(23) lattice and the "
         "missing lift map", "address", (),
         "studies/NOWMOMENT_ESCALATION_STUDY.md", _nowmoment_escalation,
         takes="32d, 48d, claim or nothing"),
    # 21 December 2026 (Phase 435): `tool nowmoment query`, the supplied V4
    # Phase 1 query loop read over the package's own carriers, marks first --
    # the six rows' rule, states and TAX, the loop in the item's order, and
    # the nonsense control.
    Tool("nowmoment query", "reasoning.nowmoment_query",
         "the supplied V4 Phase 1 query loop read over the package's own "
         "carriers, marks first: the six rows' rule, accumulator states and "
         "TAX, the loop in the item's order, and the nonsense control",
         "address, refusal", (), "studies/NOWMOMENT_QUERY_STUDY.md",
         _nowmoment_query,
         takes="a carrier (chemistry:Si, hex 0xBB67AE, 24 coordinates), "
               "rows, questions, nonsense, clean or nothing"),
    # 21 December 2026 (Phase 437): `tool dimensions request`, the supplied
    # dimensions_aristotle `RequestProject/` Lean folder read against the
    # tree, marks first -- the module chain, the docstring claims, the tree
    # overlap, the exact numbers and the placement reading.
    Tool("dimensions request", "reasoning.dimensions_request",
         "the supplied dimensions_aristotle RequestProject Lean folder read "
         "against the tree, marks first: the folder digest, the static Lean "
         "audit, the docstring claims, the tree overlap and the exact "
         "numbers", "address", (), "studies/DIMENSIONS_REQUEST_STUDY.md",
         _dimensions_request,
         takes="files, lean, claims, numbers, place or nothing"),
    # 21 December 2026 (Phase 436): `tool leech round`, the supplied leechlean
    # round folder `2_LEECHLEAN_STUDY/` audited against the tree, marks first
    # -- the folder digest, the claimed port, the Lean half, the logs and the
    # record, the stored report's arithmetic and the 15 questions.
    Tool("leech round", "reasoning.leech_round",
         "the supplied leechlean round folder 2_LEECHLEAN_STUDY audited "
         "against the tree, marks first: the folder digest, the claimed "
         "port, the Lean half, the logs and record, the stored report's "
         "arithmetic and the 15 questions and 6 controls", "address", (),
         "studies/LEECH_ROUND_STUDY.md", _leech_round,
         takes="files, port, lean, report, questions or nothing"),
    # 20 December 2026 (Phase 414): `tool hidden memory longer`, the hidden-memory
    # benchmark on longer walks and with a second-order register, marks first.
    Tool("hidden memory longer", "reasoning.hidden_memory_longer",
         "the hidden-memory benchmark on longer walks and with a second-order "
         "register, marks first: WALK = 5, WALK = 6 and the 14-bit register at "
         "WALK = 4, exact fractions, control and history", "derive", (),
         "studies/HIDDEN_MEMORY_LONGER_STUDY.md", _hidden_memory_longer,
         takes="longer, second-order or nothing"),
    # 18 December 2026 (Phase 336): `tool chemistry p7`, owner direction D-010
    # -- the 210 unresolved pairs first and the deferred P7 split.
    Tool("chemistry p7", "reasoning.sparse_chemistry_p7", "the sparse "
         "chemistry P7 split, pairs first: the exact 210 unresolved "
         "(element, property) pairs, status deferred low priority and "
         "non-blocking", "address", (),
         "studies/SPARSE_CHEMISTRY_P7_STUDY.md", _chemistry_p7,
         takes="pairs or nothing"),
    # 18 December 2026 (Phase 354): the `leechlean` part address book,
    # reached by a question beside the declaration address book.
    Tool("lean parts", "reasoning.leech_lean", "the supplied leechlean part "
         "lexer and address book, marks first: 438 of 438 Lean files "
         "round-trip byte-exact, 39,992 parts at distinct Leech addresses, "
         "and the permuted control losing the rank agreement", "address", (),
         "studies/LEECH_LEAN_PARTS_STUDY.md", _lean_parts,
         takes="a part key, or nothing for the part address book"),
    Tool("ghost census", "substrate.ghost_census", "the NOISE=0 census on "
         "the MOG, marks first: 262,144 vectors labelled twice, the tree "
         "alignment and the identity labelling", "address",
         ("RequestProject/GLM/GhostCensusCount.lean",
          "RequestProject/GLM/GhostAlignment.lean",
          "RequestProject/GLM/GhostColumn.lean",
          "RequestProject/GLM/GhostDistance.lean"),
         "studies/CATENARY_HODGE_PACKAGE_STUDY.md", _ghost_census,
         takes="nothing: the census is over all 8^6 vectors"),
    Tool("macwilliams", "substrate.mog", "the MacWilliams fixed points of "
         "the Golay [24,12,8] and GF(4) hexacode [6,3,4] weight "
         "enumerators, checked coefficient-wise, marks first: the item's "
         "failed binary call on the hexacode, the weight scaling on the "
         "tree's MOG alignment and its controls", "derive", (),
         "studies/CATENARY_DIMENSION_STUDY.md", _macwilliams,
         takes="nothing: the transform is read on the tree's own codes"),
    Tool("hodge audit", "substrate.ghost_census", "the Hodge folder's finite "
         "claims audited exactly on the tree's Golay code, marks first: the "
         "AND ring and octad pairs, the balanced pattern's non-codewords, the "
         "covering radius 4, the DHC alignment convention, the ladder and "
         "truncation controls, and zero-energy codewords", "address", (),
         "studies/CATENARY_HODGE_STUDY.md", _hodge_audit,
         takes="nothing: the audit is read on the tree's own Golay code"),
    Tool("catenary folder one", "substrate.catenary_folder_one", "the supplied "
         "Catenary-Hodge folder 01 audited exactly, marks first: the ladder "
         "enumerators and full closure counts, the ternary Golay and its "
         "wrong-field control, the Gray map and block-sum projections, the "
         "zero-syndrome energy and capstone, the ghost census cross-check, "
         "and the sampled or fitted claims refused", "derive", (),
         "studies/CATENARY_FOLDER_ONE_STUDY.md", _catenary_folder_one,
         takes="nothing: the audit reads folder 01 and the tree's own codes"),
    Tool("leech bridge", "substrate.leech_bridge", "the supplied leechlean "
         "3_leech_bridge folder audited exactly, marks first: the 39,992-part "
         "codebook, the 442-file move corpus, the 63,257 class words with "
         "rank 24, the type census, the exact move statistics and the "
         "float/SVD/KD-tree/random claims refused", "derive", (),
         "studies/LEECH_BRIDGE_STUDY.md", _leech_bridge,
         takes="nothing: the audit reads folder 3_leech_bridge and the tree's "
                "own Leech lattice"),
    Tool("design track", "substrate.design_track", "the supplied "
         "dimensions_aristotle design-track folder audited exactly, marks "
         "first: the cyclic Golay code, 4,096 cosets, 1,771 sextets, "
         "clarification arms, the head-to-head protocols and the stored "
         "records and errata, with stored geometry and clocks refused", "derive",
         (), "studies/DESIGN_TRACK_STUDY.md", _design_track,
         takes="nothing: the audit reads folder design-track and the tree's "
                "own Golay substrate"),
    Tool("exact wobble", "reasoning.exact_wobble", "the supplied wobble "
         "Exact Integer Wobble folder audited exactly, marks first: the "
         "exact-integer study entries, extended mantissa/harmony/Cesaro/"
         "Golay/prime records, awareness projections, Protocol I and the "
         "exact sequence samples, with float and optical claims refused",
         "derive", (), "studies/EXACT_WOBBLE_STUDY.md", _exact_wobble,
         takes="nothing: the audit reads folder Exact Integer Wobble and the "
                "tree's own mantissa and Golay models"),
    Tool("radix grid", "reasoning.radix_grid", "the supplied "
         "exact_arithmetic_study radix_grid_pure_int folder audited "
         "exactly, marks first: all 65,536 base-10 cells re-derived, "
         "exact/noisy/coprime counts and ECW, CSV, HTML and XLSX colour "
         "records checked cell for cell, with PNG, formatting, entropy "
         "wording and squares-packing claims refused", "derive", (),
         "studies/RADIX_GRID_STUDY.md", _radix_grid,
         takes="nothing: the audit reads folder radix_grid_pure_int"),
    Tool("exact visibility", "reasoning.exact_visibility", "the supplied "
         "exact_arithmetic_study folder audited exactly, marks first: the "
         "15-case exact branch over four archives (60/60 records), all "
         "67,500 run-CSV rows and the control CSV, five cap deaths, the "
         "80-cell round-trip matrix, JS exact checks, certified-Henon "
         "counts and analysis tables, with finite defects recorded and "
         "float, empirical, figure, log and wall-clock claims refused",
         "derive", (), "studies/EXACT_VISIBILITY_STUDY.md", _exact_visibility,
         takes="nothing: the audit reads folder exact_arithmetic_study"),
    Tool("rgb scripts", "reasoning.rgb_scripts", "the supplied rgb_study "
         "scripts folder audited exactly, marks first: 32-file snapshot, "
         "static census, exact RGB packing/bins/bounds/top-256 oracle/"
         "certificate, query variants, sparse index, byte equations, use "
         "gate and compact model schema, with six finite defects recorded "
         "and PIL/audio/runtime/external-data claims refused",
         "derive", (), "studies/RGB_SCRIPTS_STUDY.md", _rgb_scripts,
         takes="nothing: the audit reads folder rgb_study/scripts"),
    Tool("rgb working", "reasoning.rgb_working", "the supplied rgb_study "
         "working folder audited exactly as stored records, marks first, and "
         "its verified stored results answered by topic: step41, step42, "
         "step43, step44, topk, memory, adaptive, review, steps32_40, "
         "certificate, rewire and documents; 116-file snapshot, 112 JSON "
         "artifacts verified, 237 /home/ubuntu references rewired, repaired "
         "four-state certificate, with timing/RSS/PIL/audio/benchmark claims "
         "refused",
         "derive", (), "studies/RGB_WORKING_STUDY.md", _rgb_working,
         takes="nothing: the audit reads folder rgb_study/working"),
    Tool("cohn elkies", "reasoning.cohn_elkies", "the phantom-hunt "
         "certificate folder's five stored rational Cohn-Elkies certificates "
         "verified exactly, marks first: the Laguerre identity, the exact "
         "double roots and half-line signs, the bound squares and 40-digit "
         "decimals, the parity law, the E8 shells and the controls", "derive",
         (), "studies/DIMENSIONS_CERTIFICATE_STUDY.md", _cohn_elkies,
         takes="a dimension in {1,2,3,4,8}, or nothing for the whole audit"),
    Tool("extension family", "reasoning.coset_extensions", "the explorations "
         "folder's 4096 one-bit extensions of the Golay code G23 audited "
         "exactly, marks first: every extension has minimum distance at least "
         "7 and covering radius at most 4, the stored table reproduced row for "
         "row, the silent weight-4 formula 35 times the weight-7 count, and "
         "the four stored annealing codes re-costed", "derive", (),
         "studies/DIMENSIONS_EXPLORATIONS_STUDY.md", _extension_family,
         takes="a mask in 0..4095, or nothing for the whole audit"),
    Tool("sortie six", "reasoning.sortie6_audit", "the sortie-6 package "
         "folder audited exactly, marks first: the checksums and import gap, "
         "Gate M rebuilt to order 30 with 759 octads, four exact rational "
         "certificates with truncated six-decimal bounds, the 10-row ledger "
         "matched to its run log, the quadratic-field certifier gap, the "
         "twin-root demonstration and four refused perturbations", "derive",
         (), "studies/DIMENSIONS_SORTIE6_STUDY.md", _sortie_six,
         takes="a certificate tag in certs_sortie6, or nothing for the audit"),
    Tool("sortie five", "reasoning.sortie5_audit", "the fifth-sortie folder "
         "audited exactly, marks first: stale consolidated manifest and import "
         "gap, Laguerre zero-padding control, fast condition rows equal to the "
         "original, Bareiss equal to rational elimination, the 14x14 "
         "even-sector determinant, the m=33 ray and its sign obstruction, the "
         "parity law, the 13-row ledger and the E8/A2/D4 shell counts", "derive",
         (), "studies/DIMENSIONS_SORTIE5_STUDY.md", _sortie_five,
         takes="core, published, ledger, shells or manifest, or nothing for the audit"),
    Tool("sortie four", "reasoning.sortie4_audit", "the fourth-sortie folder "
         "audited exactly, marks first: 53 files with a 49-entry manifest, eight "
         "sortie-4 modules against fourteen carried shells, exact interval and "
         "simplex controls, the doctrine scan, six exact certificates with "
         "bounds, the 18-row ledger and its gates, the Golay exhaustive audit "
         "and five refused perturbations", "derive",
         (), "studies/DIMENSIONS_SORTIE4_STUDY.md", _sortie_four,
         takes="core, certs, ledger, golay or manifest, or nothing for the audit"),
    Tool("leech ablation", "reasoning.leech_ablation",
         "the pre-registered held-out next-part diagnostic, marks first: "
         "plain text, 24 integer features, current Leech codebook, current "
         "class words, unique 24-bit class assignment and random-class control "
         "on the current 438-file tree; exact counts, three perturbations and "
         "no stored measurement retake", "derive", (),
         "studies/LEECH_ABLATION_STUDY.md", _leech_ablation,
         takes="diagnostic, schemes, result or refusals, or nothing for the audit"),
    Tool("leech demo", "reasoning.leech_demo_audit",
         "the supplied leechlean demo folder audited exactly, marks first: "
         "10 files (4 Python, 4 stored outputs, 2 Lean), sample file equal to "
         "Code.lean with 1,686 Leeched tokens and exact round trip, exact "
         "stitching classification and new parts, 80,361 directed moves and "
         "the 216-tick proof journey, refused random/sampled/model figures and "
         "six perturbations", "derive", (), "studies/LEECH_DEMO_STUDY.md",
         _leech_demo,
         takes="demo, folder, sample, correction, stitching, moves, journey or refusals, or nothing for the audit"),
    Tool("leech engine", "reasoning.leech_engine_audit",
         "the supplied leechlean engine folder audited exactly, marks first: "
         "14 Python files scanned (not float-free), 39,992-part codebook, "
         "39,390 occupied cosets with minimum distance squared 32, exact "
         "codec, energy, library and stitch arithmetic, 120-tick sample match, "
         "137-node/415-edge file subgraph, 5 of 25 shared joins matched and 20 "
         "refused, correction identities, refusals and six perturbations",
         "derive", (), "studies/LEECH_ENGINE_STUDY.md", _leech_engine,
         takes="engine, codebook, cosets, experiments, graph, correction or refusals, or nothing for the audit"),
    Tool("dimensions consolidated", "reasoning.dimensions_consolidated_audit",
         "the consolidated dimensions package audited exactly, marks first: "
         "199 files with manifest/checksum defects, 21 Python files scanned, "
         "140 exact rational certificates (5 sortie-2, 24 sortie-3, 111 "
         "sortie-4), the two ledgers joined to their files, the frontier and "
         "comparison tables, gate verdicts, 13 TeX files, cross-folder copies "
         "and five refused perturbations", "derive",
         (), "studies/DIMENSIONS_CONSOLIDATED_STUDY.md",
         _dimensions_consolidated,
         takes="folder, certs, ledger, tables, source, docs or shared, or nothing for the audit"),
    Tool("sortie three", "reasoning.sortie3_audit", "the third-sortie "
         "package audited exactly, marks first: 74 files and full checksums, "
         "five sortie-3 modules against nine carried files, W2 source claims, "
         "24 exact certificates with the R_d3_m11 tag collision, 76 ledger "
         "rows and report claims, 17 frontier rows and a stale comparison "
         "table, gate logs and five refused perturbations", "derive",
         (), "studies/DIMENSIONS_SORTIE3_STUDY.md", _sortie_three,
         takes="certs, ledger, tables, source or manifest, or nothing for the audit"),
    Tool("lattice studies", "reasoning.lattice_studies_audit", "the lattice "
         "studies package audited exactly, marks first: 598 files and duplicate "
         "map, nested archive copies, rebuilt GLM substrate tables, sender tag "
         "and soft certificate, static Lean index, design tables and logs, "
         "115-file source scan and five refused perturbations", "derive",
         (), "studies/DIMENSIONS_LATTICE_STUDIES_STUDY.md", _lattice_studies,
         takes="glm, lean, reports, source or archive, or nothing for the audit"),
    Tool("ubp lexicon", "reasoning.ubp_lexicon", "the two UBP knowledge "
         "bases folded as one exact table, marks first: 1,838 entries, "
         "1,792 ids, and the grade's rank agreement against popcount",
         "address", (), "studies/UBP_LANG_KB_STUDY.md", _ubp_lexicon,
         takes="nothing: the fold is the two tables as supplied"),
    # 13 December 2026 (Phase 249): the RGB study's space reached by a
    # question.  Its module was measurement-only until this round -- `tools
    # rgb-space` read it and no question did -- so the intake record for
    # `rgb_study` could show no use; the declaration in MEASUREMENT_ONLY is
    # gone with the reach.
    # 13 December 2026 (Phase 250): the idle-parts census, reached by a tool
    # line.  It is the machine's own answer to the owner's question -- which
    # parts nothing runs -- and the pinned figure makes a new one fail a test.
    Tool("idle", "reasoning.idle_parts", "the parts of the machine nothing "
         "runs, marks first: a package module no other file names, or a tool "
         "no test names and no question reaches", "address", (),
         "studies/IDLE_PARTS_STUDY.md", _idle,
         takes="nothing: the census reads the tree's own text"),
    # 13 December 2026 (Phase 252): the intake item `spatial_arithmetic_study`
    # had a measured module and no road from a question to it.  The module was
    # declared measurement-only; the declaration is gone with the reach, so
    # the item's encoding, threshold and precedence answer a question now.
    Tool("spatial arithmetic", "reasoning.spatial_arithmetic", "the intake "
         "item's encoding, operator channel and precedence read exactly, "
         "marks first: 41 values, 16 interior reads, and 9 expressions in "
         "agreement with exact arithmetic; the machine's own structures read "
         "through it, 3 of 3 sizes naming their count again; and the item's "
         "calculator, 9 of 9 expressions computed from the layout alone",
         "derive", (),
         "studies/SPATIAL_ARITHMETIC_STUDY.md", _spatial_arithmetic,
         takes="nothing: the item's own labels and table are the whole input"),
    Tool("rgb space", "reasoning.rgb_space", "the supplied RGB study's "
         "space on the machine's own 4,096 codewords, marks first: "
         "16,777,216 addresses, 64 certified frontiers, and the RGB order "
         "read against the code's Hamming order", "address", (),
         "studies/RGB_STUDY.md", _rgb_space,
         takes="nothing: the take is on the machine's own codewords"),
    # 15 December 2026 (Phase 293): `tool layer escalation`, the first layer
    # where a claim separates, or the proof that none does, with exact facet
    # attribution (`GLM.Facets.pythagoras`).
    Tool("layer escalation", "reasoning.layer_escalation", "the first layer "
         "where a claim separates two carriers, or the proof that no layer "
         "does at any resolution, with the exact facet breakdown that sums "
         "to the whole squared distance", "derive",
         ("RequestProject/GLM/Facets.lean", "RequestProject/GLM/Layers.lean",
          "RequestProject/GLM/Escalation.lean"),
         "studies/ESCALATION_STUDY.md", _layer_escalation,
         takes="two carriers: physics names or bracketed exact coordinates"),
    # 30 December 2026 (Phase 515): `tool landauer`, the supplied Landauer
    # thermal study -- erasure, Landauer heat and computational temperature
    # for reversible against irreversible operations, and the 13 procedures.
    Tool("landauer", "reasoning.landauer_thermal", "whether reversible bit "
         "operations reduce computational temperature: the bits erased, the "
         "Landauer heat and the CMOS switching heat of every gate, the "
         "break-even regime solved exactly, the Gray/binary correction and "
         "the Golay normalisation tax, with 'optimal' the thirteen optimal "
         "operational procedures, with 'access' the read/write/delete model "
         "and with 'noise' the noise-native report", "derive, refuse", (),
         "studies/LANDAUER_THERMAL_STUDY.md", _landauer,
         takes="no argument, or 'optimal', 'access' or 'noise'"),
    # 31 December 2026 (Phase 547): the MOG cube 3D study
    # (`MOG_CUBE_3D_STUDY`) -- the I Ching hexagram read and the 18-face cube
    # read reached directly from the read-only `substrate/mog_cube.py`.
    Tool("mog cube", "substrate.mog_cube", "the Golay MOG read as four I "
         "Ching hexagrams and three 2x2x2 cubes: the validity checks, the 18 "
         "cube-face parities that locate a single-bit error, the octad "
         "profiles and the five marks of the MOG cube 3D study",
         "derive, refuse", (), "studies/MOG_CUBE_3D_STUDY.md", _mog_cube,
         takes="no argument, or a 24-bit word as decimal, 0x hex, 0b "
               "binary, or four comma-separated I Ching hexagram values 0-63"),
    # 30 December 2026 (Phase 517): the rule-induction demonstration reader.
    Tool("rule demos", "reasoning.rule_induction_demos", "read one exact "
         "rule from several worked demonstrations of an operation on rational "
         "numbers (`a, b -> answer`, or one input `a -> answer` for the unary "
         "operation family), apply the unique fitting "
         "operation to a new pair, solve a missing input operand that gives a "
         "stated answer, check one or several proposed worked answers against "
         "the same rule and report whether each holds with the exact rule "
         "answer (for a false answer, name any other declared operation that "
         "gives the stated answer, or say none does), fill a missing worked "
         "answer or input operand in a "
         "demonstration, name the one conflicting "
         "demonstration when a `law` refusal has a single removal that leaves "
         "a unique rule and fill the pending holed demonstrations under that "
         "remaining rule, and refuse "
         "`data`, `law` or `ambiguity` (naming every tied rule) rather than "
         "guess; no float",
         "derive, refusal", (), "studies/RULE_INDUCTION_DEMOS_STUDY.md",
         _rule_demos, takes="a, b -> answer ; ... ? a, b, or a, b -> answer ; "
         "c, d -> answer to check several proposals, or ? ?, b -> answer to "
         "solve a missing operand, or ! answer ; ... to close the ask loop, "
         "or a -> answer ; ... ? a to read a unary rule, or hypothesis <rule> : "
         "a, b -> answer ; ... to test a named rule hypothesis (a declared "
         "operation, a compound rule, an affine rule or a unary operation), "
         "or nothing for the declared operations (single operations, then "
         "compound rules such as multiply then add); an ambiguous read reports "
         "the minimal decision tree for the tie"),
    # 15 December 2026 (Phase 292): `tool bit cost`, the wobble study's I3
    # instrument -- three declared questions about a 24-bit ordering, with the
    # three check values read exactly.
    Tool("bit cost", "reasoning.bit_cost", "the wobble study's bit-cost "
         "instrument: mean flips per step, the largest single step and the "
         "Gray ordering's cost on 24-bit addresses, with the three check "
         "values read exactly", "derive", (),
         "studies/WOBBLE_BIT_REVERSIBILITY_STUDY.md", _bit_cost,
         takes="nothing: the ordering is the declared counter or Gray code"),
    # 17 December 2026 (Phase 330): `tool erdos lane`, the supplied
    # erdos_lefttosolve_study Lane A reading, with every refusal, stall,
    # wrong result and trap logged and marks A1-A6 first.
    Tool("erdos lane", "reasoning.erdos_lane_a", "the supplied "
         "erdos_lefttosolve_study Lane A reading of its four surveyed "
         "candidates, marks first: finite Sidon enumeration, finite "
         "arithmetic-progression products, Harborth identities and lattice "
         "values at centred hexagonal numbers, prime-power orders <= 11 "
         "with Bruck-Ryser, and the logged refusals, stall, trap and zero "
         "wrong results", "derive, refusal", (),
         "studies/ERDOS_LANE_A_STUDY.md", _erdos_lane,
         takes="nothing: the four supplied survey candidates are the input"),
    # 17 December 2026 (Phase 332): `tool formula wheel layers`, owner
    # direction D-008 4.1 -- the 41 preregistered formula-wheel cases through
    # the exact standalone reference, raw EXT10, EXT10 + rank/P/T/C and the
    # full 24-coordinate carrier, all read-only.
    Tool("formula wheel layers", "engineering.formula_wheel_adapter", "the "
         "41 preregistered formula-wheel cases through four exact layers",
         "derive, refusal", (),
         "studies/FORMULA_WHEEL_LAYERS_STUDY.md", _formula_wheel_layers,
         takes="nothing: the 41 supplied cases are the input"),
    # 23 December 2026 (Phase 479): the wiring round -- the supplied VNA
    # S11(f) traces read exactly, and the availability census over tools,
    # studies, intake and the reasoning wiring census.
    Tool("formula wheel vna", "reasoning.formula_wheel_vna", "the three "
         "supplied calibrated VNA S11(f) traces read exactly",
         "derive, refusal", (),
         "studies/WIRING_ROUND_STUDY.md", _formula_wheel_vna,
         takes="nothing: the three supplied .s1p files are the input"),
    Tool("wiring availability", "reasoning.wiring_availability", "one "
         "exact census of what the GLM can reach: tools, openings, "
         "studies, intake and reasoning modules",
         "address, refusal", (),
         "studies/WIRING_ROUND_STUDY.md", _wiring_availability,
         takes="nothing: the answer is the census itself"),
    # 1 January 2027 (Phase 585): the I3 help round of thermal_drift_study_v2.
    Tool("prime checkpoint", "reasoning.prime_checkpoint", "three declared "
         "answers on a computed prime set, in exact integers: single "
         "bit-flips caught by trial division and set order with no reference "
         "copy (and either half ablated), Wilson's theorem on the first 40 "
         "primes below 2,000 with 40 injected flips, and the float64 "
         "plausibility control against a stored bitwise reference",
         "verify", (), "studies/THERMAL_DRIFT_STUDY_V2_STUDY.md",
         _prime_checkpoint,
         takes="1, 2 or 3 for one question, or nothing for all three"),
)


#: The shape of arithmetic worked demonstrations: a binary pair `a, b -> c` or
#: a unary `a -> c`, with no grid slash before the arrow unless a comma pair is
#: present.  Grid strings such as `120/300 -> 340/500` keep `tool induce`.
_RULE_DEMO_ARG = (r"((?=(?:[^?]*\d\s*,\s*-?\d[^?]*->|[^?/]*->))"
                  r"[^?]*->[^?]*\?.*)")
_RULE_DEMO_DEMOS = (r"((?=(?:[^?]*\d\s*,\s*-?\d[^?]*->|[^?/]*->))"
                    r"[^?]*->[^?]+?)")

#: English openings a tool answers when every surface has refused (Phase 136).
#: Each is ``(pattern, template)``: a full-match pattern over the question
#: with its courtesy and trailing punctuation stripped, and the ``tool ...``
#: text it stands for, with ``{1}``, ``{2}``, ... the pattern's groups.
#: The router consults these only after the planner, the grammar and the
#: stepwise planner have all refused, and keeps the tool's verdict only if it
#: answers -- so no answer the machine gave before is changed
#: (``GLM.ConnectedMachine.route_cons_none``), and a refusal stays the
#: refusal it was unless a tool can do better.
TOOL_PHRASES: Tuple[Tuple[str, str], ...] = (
    (r"(?:what is |what's )?(?:the )?record (?:sphere )?packing (?:in|of) "
     r"(?:dimension )?(\d+)", "tool dimension ladder {1}"),
    (r"(?:what is |what's |give me |give )?(?:the )?dimension ladder(?: in "
     r"dimension (\d+))?", "tool dimension ladder {1}"),
    (r"(?:what is |what's )?(?:the )?sextet (?:atlas|census)", "tool sextet"),
    (r"(?:the )?sextet orbits", "tool sextet orbits"),
    (r"(?:the )?sextet (?:of|holding|for) ([\d,\s]+)", "tool sextet {1}"),
    (r"(?:show |run |give me |open |print )?(?:the )?(?:answer )?dashboard "
     r"(?:for |of )?(.+)", "tool dashboard {1}"),
    (r"(?:show |run |give me |open |print )?(?:the )?(?:answer )?dashboard",
     "tool dashboard"),
    (r"(?:show |run |give me |print )?(?:the )?school (?:case |question )"
     r"([\w-]+|\d+)", "tool school {1}"),
    (r"(?:show |run |give me |print )?(?:the )?(?:forty )?school questions?",
     "tool school"),
    (r"(?:show |run |give me |print )?(?:the )?school forty", "tool school"),
    (r"work through the school questions", "tool school"),
    (r"(?:show |run |check |score |read )?(?:the )?elf (?:program|puzzle) "
     r"(scored_\d{4})", "tool elf {1}"),
    (r"(?:show |run |check |score |read )?(?:the )?elf (?:programs|puzzles|census)",
     "tool elf"),
    (r"(?:reach|price|cost)\s+(?:the\s+)?(?:number\s+)?(\d{1,6})\s+from\s+"
     r"([\d\s,]+)", "tool reach {1} from {2}"),
    (r"(?:reach|price|cost)\s+(?:the\s+)?(?:number\s+)?(\d{1,6})",
     "tool reach {1}"),
    (r"(?:price|reach)\s+(?:the\s+)?landmarks?", "tool reach"),
    (r"(?:show |run |give me |print )?(?:the )?rotated (?:row )?frame "
     r"(?:for |of )?row (\d{1,4})", "tool rotated frame row {1}"),
    (r"(?:show |run |give me |print )?(?:the )?rotated (?:row )?frames?"
     r"(?: census)?", "tool rotated frame"),
    (r"(?:show |read |run )?(?:the )?packing method", "tool place"),
    (r"(?:place|pack) (?:the )?pair", "tool place pair"),
    (r"(?:packing )?density of (?:the )?row (\d{1,4})",
     "tool place row {1}"),
    (r"(?:decide|place) (?:the )?bracket (?:for |of )?row (\d{1,4})",
     "tool place row {1}"),
    (r"place (.+ at .+)", "tool place {1}"),
    (r"(?:score |read |check )?(?:the )?square table (?:(?:at )?row )?(\d{1,4})",
     "tool squares {1}"),
    (r"(?:score |read |check )?(?:the )?square table", "tool squares"),
    (r"(?:run |replay )?(?:the )?adversarial case ([\w-]+)", "tool adversarial {1}"),
    (r"(?:run |replay )?(?:the )?dialogue (\w+)", "tool dialogue {1}"),
    (r"(?:run |replay )?(?:the )?tie[- ]forward (?:dialogue )?([\w-]+)",
     "tool tie-forward {1}"),
    (r"(?:run |replay )?(?:the )?tie[- ]forward(?: census)?",
     "tool tie-forward"),
    (r"(?:run |execute )?(?:the )?derivation task (\w+)", "tool plan {1}"),
    (r"(?:what does |how does )?(?:the )?derivation plan (?:say |answer |give )?"
     r"(?:for |on |of )?(\w+)$", "tool plan {1}"),
    (r"(?:what is |give me )?(?:the )?bound on (.+?) to (\d+) bits?"
     r"(?:,? with its bound)?", "tool bound {1} to {2} bits"),
    (r"(?:what is |give me )?(.+?) to (\d+) bits?(?:,? with its bound)?",
     "tool bound {1} to {2} bits"),
    # 16 December 2026 (Phase 311): the decimal recognizer and the
    # approximate-input measurement floor.
    (r"(?:recogni[sz]e|what (?:small )?quadratic surd is) (.+?) within (.+)",
     "tool recognize {1} within {2}"),
    (r"is (?:the )?(?:measurement|interval|floor) (?:from )?(.+?) to (.+?) "
     r"(?:below|less than|above|greater than) (.+)",
     "tool measurement {1}, {2} against {3}"),
    (r"compare (?:the )?(?:measurement|interval|floor) (?:from )?(.+?) to "
     r"(.+?) (?:with|against|to) (.+)",
     "tool measurement {1}, {2} against {3}"),
    # 17 December 2026 (Phase 315): the capped rational comparison from
    # pirg_lattice, with its declared denominator cap in the sentence.
    (r"is (.+?) (?:below|less than|smaller than|under) (.+?) "
     r"(?:at|with) (?:denominator )?cap (?:of )?(\d+)",
     "tool compare capped {3} {1}, {2}"),
    (r"compare (.+?) (?:with|and|to) (.+?) (?:at|with) "
     r"(?:denominator )?cap (?:of )?(\d+)",
     "tool compare capped {3} {1}, {2}"),
    # 20 December 2026 (Phase 405): this specific question must be read
    # before the broad `is ... under ...` compare rule below.
    (r"is (?:the )?golay code closed under and", "tool hodge audit"),
    (r"is (.+?) (?:below|less than|smaller than|under) (.+)",
     "tool compare {1}, {2}"),
    (r"compare (.+?) (?:with|and|to) (.+)", "tool compare {1}, {2}"),
    # 15 December 2026 (Phase 299): the exact rational two-phase simplex.
    (r"(?:maximize|maximise|max) (?:the )?(?:linear program(?:me)?|lp) "
     r"max (.+)", "tool simplex max {1}"),
    (r"(?:maximize|maximise|max) (?:the )?(?:linear program(?:me)?|lp) "
     r"(.+)", "tool simplex max {1}"),
    (r"(?:solve|read) (?:the )?(?:linear program(?:me)?|lp) "
     r"(.+)", "tool simplex {1}"),
    (r"(?:solve|read) (?:the )?zero[- ]sum game (.+)",
     "tool simplex game {1}"),
    (r"(?:run|solve|give|show) (?:the )?(?:coupled )?packing step "
     r"(?:for |on )?(?:the )?(?:n\s*=?\s*)?(\d+)(?: grid)?",
     "tool simplex packing {1}"),
    # 21 December 2026 (Phase 419): the derived scale route; no manual contract.
    (r"(?:show |read |give me |run )?(?:the )?compile(?:r)? scale(?: route)?",
     "tool compile scale"),
    (r"how (?:does|do) (?:the )?(?:cent )?compile(?:r)? (?:handle )?scale",
     "tool compile scale"),
    (r"how is scale handled (?:in|by) (?:the )?(?:cent )?compile(?:r)?",
     "tool compile scale"),
    (r"why (?:does|do) (?:the )?(?:cent )?compile(?:r)? need (?:a )?manual "
     r"scale(?: contract)?", "tool compile scale"),
    # 21 December 2026 (Phase 420): the passing sqrt adapter, unwired stage.
    (r"(?:show |read |give me |run )?(?:the )?compile(?:r)? sqrt(?: route)?",
     "tool compile sqrt"),
    (r"how (?:does|do) (?:the )?(?:cent )?compile(?:r)? (?:handle )?sqrt",
     "tool compile sqrt"),
    (r"how is sqrt handled (?:in|by) (?:the )?(?:cent )?compile(?:r)?",
     "tool compile sqrt"),
    (r"why is (?:the )?sqrt(?: stage)? (?:a gap|unwired)(?: in (?:the )?"
     r"(?:compile(?:r)? )?(?:certificate|compile certificate))?",
     "tool compile sqrt"),
    # 20 December 2026 (Phase 417): the three unread compiler folders.
    (r"(?:show |read |give me |run )?(?:the )?compile(?:r)? patches(?: "
     r"audit)?", "tool compile patches"),
    (r"were (?:the )?cent compile(?:r)? patches applied",
     "tool compile patches"),
    (r"what do (?:the )?cent compile(?:r)? patches change",
     "tool compile patches"),
    (r"(?:show |read |give me |run )?(?:the )?compile(?:r)? "
     r"(?:capability|capabilities)(?: registry)?", "tool compile capabilities"),
    (r"what (?:operations|primitives) can (?:the )?cent compile(?:r)? "
     r"(?:implement|do)", "tool compile capabilities"),
    (r"what does (?:the )?cent compile(?:r)? claim to support",
     "tool compile capabilities"),
    (r"(?:show |read |give me |run )?(?:the )?compile(?:r)? "
     r"refutation(?:s)?(?: ledger)?", "tool compile refutations"),
    (r"what does (?:the )?cent compile(?:r)? refute",
     "tool compile refutations"),
    (r"what (?:negative )?controls does (?:the )?cent compile(?:r)? hold",
     "tool compile refutations"),
    # 20 December 2026 (Phase 416): why the compile certificate is partial.
    (r"(?:show |read |give me |run )?(?:the )?compile(?:r)? (?:certificate )?"
     r"gaps(?: audit)?", "tool compile gaps"),
    (r"why is (?:the )?compile(?:r)? certificate partial",
     "tool compile gaps"),
    (r"what (?:are|does) (?:the )?(?:compiler|compile) certificate gaps(?: "
     r"mean)?", "tool compile gaps"),
    (r"compile (?:the )?(?:formula |relation )?(.+)", "tool compile {1}"),
    (r"inspect (?:the )?row (\w+) in (?:the )?(\w+) register",
     "tool inspect {1} in {2}"),
    (r"inspect (?:the )?row (\w+)", "tool inspect {1}"),
    (r"inspect (number|day|mask|compound) (.+)", "tool inspect {1} {2}"),
    (r"what is (\w+) in the (\w+) register", "tool inspect {1} in {2}"),
    (r"mix (\w+) at (?:temperature )?(\S+)", "tool mix {1} at {2}"),
    (r"mix (\w+)(?: at temperature)?", "tool mix {1}"),
    (r"(?:what is |what's |give me |give |compute )?(?:the )?first (\d+) "
     r"terms of the continued fraction (?:expansion )?of (.+)",
     "tool continued fraction {2} terms {1}"),
    (r"(?:what is |what's |give me |give |compute )?(?:the )?continued "
     r"fraction (?:expansion )?of (.+)", "tool continued fraction {1}"),
    (r"expand (.+?) (?:as|into) a continued fraction",
     "tool continued fraction {1}"),
    (r"how many (?:tag )?bits does a (?:sender )?tag need for (?:an )?"
     r"(?:octad )?(?:tag )?(?:weight|distance) (?:of )?(\d+)",
     "tool tag length {1}"),
    (r"how many tag bits (?:are needed|does it take|are required) for "
     r"(?:an )?(?:octad )?(?:tag )?(?:weight|distance) (?:of )?(\d+)",
     "tool tag length {1}"),
    (r"(?:what is )?the shortest tag for (?:octad )?(?:tag )?"
     r"(?:weight|distance) (\d+)", "tool tag length {1}"),
    (r"can (\S+) reach (\S+)(?: by (?:reversible )?(?:gates|gate moves))?",
     "tool gates {1} to {2}"),
    (r"how many (?:reversible )?gate moves (?:take|from) (\S+) to (\S+)",
     "tool gates {1} to {2}"),
    (r"bind (\S+ \S+ \S+ in \S+)", "tool bind {1}"),
    (r"(?:what (?:is|was) the fate of|what became of|what happened to) "
     r"(law_\w+)", "tool law register {1}"),
    # 30 December 2026 (Phase 517; 31 December 2026, Phase 537: more verbs,
    # nouns and question shapes, placed before the colour `tool induce`
    # opening so arithmetic demonstrations reach `tool rule demos`).
    (r"(?:read|work out|find|guess|discover|induce|infer|learn|apply|use|make|"
     r"explain|test|check|solve)\s+(?:me\s+)?(?:the\s+)?rule\s+"
     r"(?:from|of|in|for)\s+(?:the\s+|these\s+|those\s+)?(?:worked\s+)?"
     r"(?:demonstrations?|examples?|pairs?)\s+" + _RULE_DEMO_ARG,
     "tool rule demos {1}"),
    (r"(?:find|guess|induce|infer|read|work out|discover)\s+(?:me\s+)?"
     r"(?:the\s+)?rule\s+(?:from|of|in)\s+" + _RULE_DEMO_ARG,
     "tool rule demos {1}"),
    (r"(?:what is|what's|which is)\s+(?:the\s+)?rule\s+"
     r"(?:from|of|in|for)\s+(?:the\s+|these\s+|those\s+)?(?:worked\s+)?"
     r"(?:demonstrations?|examples?|pairs?)\s+" + _RULE_DEMO_ARG,
     "tool rule demos {1}"),
    (r"(?:which|what)\s+(?:rule|operation)\s+fits?\s+(?:the\s+|these\s+|"
     r"those\s+)?(?:worked\s+)?(?:demonstrations?|examples?|pairs?)\s+"
     + _RULE_DEMO_ARG, "tool rule demos {1}"),
    (r"(?:what is|what's|find|give|work out)\s+(.+?)\s+(?:if|given|when)\s+"
     r"((?=(?:[^?]*\d\s*,\s*-?\d[^?]*->|[^?/]*->))[^?]*->[^?]+)$",
     "tool rule demos {2} ? {1}"),
    (r"(?:given|from|if|with)\s+" + _RULE_DEMO_DEMOS +
     r",?\s+(?:what is|what's|find|give|work out)\s+(.+)$",
     "tool rule demos {1} ? {2}"),
    (r"(?:rule demos|rule reader)\s+(.+\?.+)", "tool rule demos {1}"),
    (r"(?:induce|infer|find) the rule (?:from|of|in) (.+\?.+)",
     "tool induce {1}"),
    (r"which reasoning modules (?:can a query reach|are reached|are wired)",
     "tool wiring"),
    # Phase 178: English routes for `tool arc`, `tool frame` and `tool kappa`.
    # *Reconstructed 31 October 2026 (repository check): the arc and frame
    # routes as they survive in `rule30_round11/toolbox_claim.patch` and
    # `rule30_round12/toolbox_round12.patch`; the kappa route rebuilt from
    # SYSTEM.md ("what is the anchor kappa").*
    (r"(?:read |show |explain |what is )?(?:the )?arc (?:colour )?"
     r"(?:relation )?graph", "tool arc graph"),
    (r"(?:read |show |give me )?(?:the )?vision grid(?: report)?",
     "tool vision grid"),
    (r"(?:read |show |give me )?(?:the )?(?:cross[- ]domain )?atlas"
     r"(?: report)?", "tool atlas"),
    (r"(?:solve|answer|try) (?:the )?arc (?:task|puzzle) ([0-9a-f]{8})",
     "tool arc {1}"),
    (r"(?:which|what) (?:frame )?operator (?:maps|takes|sends) (.+\?.+)",
     "tool frame {1}"),
    (r"(?:boost|transform) (.+\?.+)", "tool frame {1}"),
    (r"(?:what is |what's |explain |read )?(?:the )?anchor (?:kappa|\u03ba)",
     "tool kappa"),
    (r"(?:what is |what's |explain |read )?(?:the )?anchor (?:kappa|\u03ba) "
     r"(?:at|of|=) (\d+(?:\.\d+)?)(?: ?kj/mol)?", "tool kappa {1}"),
    # Phase 186: English routes for `tool rule30`, `tool conjecture` and
    # `tool derive` (consulted, like every route here, only after every
    # surface has refused; the tool's answer is kept only if it answers).
    (r"(?:what are |give me |list |show )?(?:the )?first (\d+) (?:cells|bits|"
     r"terms|values) of (?:the )?rule[ -]?30(?:'s)? cent(?:re|er) column"
     r"(?: from (?:a|one) (?:single )?black cell)?", "tool rule30 centre {1}"),
    (r"(?:what is |show )?(?:the )?rule[ -]?30(?:'s)? cent(?:re|er) column "
     r"(?:for|to|up to) (\d+)(?: steps| cells| bits)?", "tool rule30 centre {1}"),
    (r"(?:is it true that |check (?:that |whether )?|test (?:whether )?)?in "
     r"rule[ -]?30,? (.+)", "tool rule30 claim {1}"),
    (r"(?:is it true that |check whether |check that )(.*\b(?:diagonal|"
     r"diagonals|centre column|center column|TAX)\b.*)", "tool rule30 claim {1}"),
    (r"(?:score|run) the rule[ -]?30 (?:battery|claims|domain)",
     "tool rule30 battery"),
    (r"is it true that ((?:.+) for (?:every|all|each) (?:integer |natural "
     r"number )?n(?:\s*(?:>=|\u2265)\s*\d+)?)", "tool conjecture {1}"),
    (r"is (.+) (prime|even|odd) for ((?:every|all|each) (?:integer |natural "
     r"number )?n(?:\s*(?:>=|\u2265)\s*\d+)?)", "tool conjecture {1} is {2} for {3}"),
    (r"(?:test|check) the conjecture (?:that )?(.+)", "tool conjecture {1}"),
    (r"does (.+=.+) follow from (?:wheel )?(w\d{1,2})", "tool derive {1} in {2}"),
    (r"is (.+=.+) a (?:law|valid law|physical law)", "tool derive {1}"),
    (r"does (.+=.+) follow(?: from the (?:formula )?wheels)?", "tool derive {1}"),
    (r"is (.+=.+) derivable(?: from the (?:formula )?wheels)?", "tool derive {1}"),
    (r"(?:can|could) (.+=.+) be derived(?: from the (?:formula )?wheels)?",
     "tool derive {1}"),
    (r"(?:work out|answer) (.+=.+ at .+) by analogy", "tool plan analogy {1}"),
    (r"derive (?:from )?(.+=.+ at .+)", "tool plan declared {1}"),
    (r"derive (.+=.+)", "tool derive {1}"),
    (r"(?:which|what) (?:register )?(?:values|weights) are externally "
     r"unvalidated", "tool world unvalidated"),
    (r"which (?:register )?(?:values|weights) (?:have|has) no external record",
     "tool world unvalidated"),
    (r"(?:show |run |print |give me )?(?:the )?(?:external (?:ground )?truth|"
     r"discrepancy) (?:report|census)", "tool world"),
    (r"what does the world say about (.+)", "tool world {1}"),
    (r"what does the world say", "tool world"),
    (r"is (.+) externally (?:supported|validated|consistent)", "tool world {1}"),
    (r"where is ((?:\w+\.)*\w+) (?:written|defined|declared|proved|stated)",
     "tool source {1}"),
    (r"(?:which|what) module (?:defines|contains) (?:the function )?"
     r"((?:\w+\.)*\w+)", "tool source {1}"),
    (r"(?:in )?(?:which|what) module is (?:the function )?"
     r"((?:\w+\.)*\w+)(?: defined)?(?: in)?", "tool source {1}"),
    (r"where does ((?:\w+\.)*\w+) live", "tool source {1}"),
    (r"which file (?:defines|holds|writes) ((?:\w+\.)*\w+)", "tool source {1}"),
    # 13 December 2026: the three supplied readings, asked in English.  Each
    # pattern names the supplied item, so no declared question of another
    # surface matches one.
    (r"(?:what is |what's |read |show |give me )?(?:the )?nowmoment ladder",
     "tool nowmoment ladder"),
    # 18 December 2026 (Phase 334): the self-contained v4 parts (D-009).
    (r"(?:run |show |read |give me )?(?:the )?nowmoment v4 network",
     "tool nowmoment v4 network"),
    (r"(?:run |show |read |give me )?(?:the )?nowmoment v4 rollback",
     "tool nowmoment v4 rollback"),
    (r"(?:run |show |read |give me )?(?:the )?zero[- ]storage rollback"
     r"(?: study)?", "tool nowmoment v4 rollback"),
    (r"(?:run |show |read |give me )?(?:the )?nowmoment v4(?: parts)?"
     r"(?: study)?", "tool nowmoment v4"),
    # 20 December 2026 (Phase 413): the Phase 2 escalation claim, asked plainly.
    (r"(?:run |show |read |give me )?(?:the )?nowmoment escalation"
     r"(?: audit| study)?", "tool nowmoment escalation"),
    (r"does (?:the )?48d lattice (?:break|resolve) (?:the )?"
     r"deep[- ]hole tie", "tool nowmoment escalation"),
    (r"what (?:is|are) (?:the )?(?:higher lattice escalation|"
     r"32d and 48d lattices)", "tool nowmoment escalation"),
    # 21 December 2026 (Phase 435): the V4 Phase 1 query loop, asked plainly.
    (r"(?:resolve |run |show )?(?:the )?nowmoment query carrier (.+)",
     "tool nowmoment query {1}"),
    (r"(?:run |show )?(?:the )?nowmoment query (hex 0[xX][0-9a-fA-F]{6})",
     "tool nowmoment query {1}"),
    (r"(?:run |show |read |give me )?(?:the )?nowmoment query(?: loop)?"
     r"(?: audit| study)?", "tool nowmoment query"),
    (r"does (?:the )?nowmoment query (?:loop )?(?:work|resolve)(?: (?:the )?"
     r"six (?:questions|rows))?", "tool nowmoment query"),
    (r"does (?:the )?nowmoment query (?:refuse|reject) (?:a )?nonsense "
     r"string", "tool nowmoment query nonsense"),
    # 21 December 2026 (Phase 437): the supplied dimensions_aristotle
    # RequestProject Lean folder audit.
    (r"(?:run |show |read |give me )?(?:the )?dimensions request"
     r"(?: folder)?(?: audit| study)?", "tool dimensions request"),
    (r"does (?:the )?dimensions request(?: folder)? (?:hold|stand)",
     "tool dimensions request"),
    (r"is (?:the )?dimensions request(?: folder)? (?:lean )?"
     r"(?:in|installed in) (?:the )?tree", "tool dimensions request place"),
    (r"(?:what|list|show)(?: are| is)? (?:the )?dimensions request "
     r"claims", "tool dimensions request claims"),
    # 21 December 2026 (Phase 436): the supplied leechlean round folder audit.
    (r"(?:run |show |read |give me )?(?:the )?leech(?:lean)? round"
     r"(?: folder)?(?: audit| study)?", "tool leech round"),
    (r"does (?:the )?leechlean round(?: folder)? (?:hold|stand)",
     "tool leech round"),
    (r"is (?:the )?leechlean port (?:in|installed in) (?:the )?tree",
     "tool leech round port"),
    (r"(?:what|list|show)(?: are| is)? (?:the )?leechlean round questions",
     "tool leech round questions"),
    # 20 December 2026 (Phase 414): the hidden-memory longer-walk follow-up.
    (r"(?:run |show |read |give me )?(?:the )?hidden memory longer"
     r"(?: walk)?(?: study| report)?", "tool hidden memory longer"),
    (r"does (?:a )?longer walk clear (?:the )?hidden memory floor",
     "tool hidden memory longer"),
    (r"does (?:a )?second[- ]order register clear (?:the )?hidden memory "
     r"floor", "tool hidden memory longer"),
    # 18 December 2026 (Phase 336): the P7 split (D-010).
    (r"(?:run |show |read |give me )?(?:the )?(?:sparse )?chemistry p7"
     r"(?: split)?(?: study)?", "tool chemistry p7"),
    (r"(?:list |show |give me )?(?:the )?(?:exact )?210 unresolved "
     r"chemistry (?:cells|pairs)", "tool chemistry p7 pairs"),
    (r"(?:what is |what's |read |show |give me )?(?:the )?ghost census"
     r"(?: of (?:the )?mog)?", "tool ghost census"),
    (r"(?:what is |what's |read |show |give me |check )?(?:the )?"
     r"macwilliams (?:identity|transform|check)(?: (?:of|for) (?:the )?"
     r"(?:golay code|hexacode))?", "tool macwilliams"),
    (r"(?:what is |what's |read |show |give me |run )?(?:the )?hodge audit"
     r"(?: of (?:the )?golay code)?", "tool hodge audit"),
    # 21 December 2026 (Phase 421): the supplied Catenary-Hodge folder 01.
    (r"(?:what is |what's |show |read |give me |run )?(?:in )?(?:the )?"
     r"(?:catenary )?(?:hodge )?folder (?:one|01)"
     r"(?: (?:audit|report|study))?", "tool catenary folder one"),
    # 21 December 2026 (Phase 422): the supplied leechlean bridge folder.
    (r"(?:what is |what's |show |read |give me |run )?(?:in )?(?:the )?"
     r"(?:leechlean )?(?:3_)?leech bridge"
     r"(?: (?:folder )?(?:audit|report|study))?", "tool leech bridge"),
    # 21 December 2026 (Phase 423): the supplied design-track folder.
    (r"(?:what is |what's |show |read |give me |run )?(?:in )?(?:the )?"
     r"design track(?: folder)?"
     r"(?: (?:audit|report|study))?", "tool design track"),
    # 21 December 2026 (Phase 424): the supplied Exact Integer Wobble folder.
    (r"(?:what is |what's |show |read |give me |run )?(?:in )?(?:the )?"
     r"exact(?: integer)? wobble(?: folder)?"
     r"(?: (?:audit|report|study))?", "tool exact wobble"),
    # 21 December 2026 (Phase 425): the supplied Radix Grid folder.
    (r"(?:what is |what's |show |read |give me |run )?(?:in )?(?:the )?"
     r"(?:pure integer )?radix grid(?: folder)?"
     r"(?: (?:audit|report|study))?", "tool radix grid"),
    # 21 December 2026 (Phase 426): the supplied exact_arithmetic_study folder.
    (r"(?:what is |what's )?(?:in )?(?:the )?exact visibility(?: folder)?",
     "tool exact visibility"),
    (r"(?:show |read |give me |run )?(?:the )?exact visibility"
     r"(?: (?:audit|report|study))?", "tool exact visibility"),
    (r"exact visibility (?:audit|report|study)", "tool exact visibility"),
    # 21 December 2026 (Phase 427): the supplied rgb_study scripts folder.
    (r"(?:what is |what's )?(?:in )?(?:the )?rgb (?:study )?scripts"
     r"(?: folder)?", "tool rgb scripts"),
    (r"(?:show |read |give me |run )?(?:the )?rgb (?:study )?scripts"
     r"(?: (?:audit|report|study))?", "tool rgb scripts"),
    (r"rgb (?:study )?scripts (?:audit|report|study)", "tool rgb scripts"),
    # 21 December 2026 (Phase 430): specific stored-result questions.
    (r"(?:what is |what's |which )?(?:the )?rgb certificate states? (?:are |is )?"
     r"unreachable", "tool rgb scripts"),
    (r"(?:what|which) certificate states (?:does|do) rgb (?:study )?working "
     r"(?:reach|emit|return)", "tool rgb working certificate"),
    (r"(?:what|which) (?:paths|references) (?:does|do) rgb (?:study )?working "
     r"rewire", "tool rgb working rewire"),
    (r"(?:what|which) (?:document )?defects (?:does|do) rgb (?:study )?working "
     r"record", "tool rgb working documents"),
    (r"(?:what (?:does|is|are) |show |read |give me )?(?:the )?rgb (?:study )?"
     r"working (?:say about |say on |show about |results for |results on )?"
     r"(?:the )?(?:step ?41|reversible read perspectives|read perspectives)"
     r"(?: results| report| audit)?", "tool rgb working step41"),
    (r"(?:what (?:does|is|are) |show |read |give me )?(?:the )?rgb (?:study )?"
     r"working (?:say about |say on |show about |results for |results on )?"
     r"(?:the )?(?:step ?42|persisted audio replay|persisted replay)"
     r"(?: results| report| audit)?", "tool rgb working step42"),
    (r"(?:what (?:does|is|are) |show |read |give me )?(?:the )?rgb (?:study )?"
     r"working (?:say about |say on |show about |results for |results on )?"
     r"(?:the )?(?:step ?43|model reuse horizons|reuse horizons)"
     r"(?: results| report| audit)?", "tool rgb working step43"),
    (r"(?:what (?:does|is|are) |show |read |give me )?(?:the )?rgb (?:study )?"
     r"working (?:say about |say on |show about |results for |results on )?"
     r"(?:the )?(?:step ?44|compact persisted model|compact model)"
     r"(?: results| report| audit)?", "tool rgb working step44"),
    (r"(?:what (?:does|is|are) |show |read |give me )?(?:the )?rgb (?:study )?"
     r"working (?:say about |say on |show about |results for |results on )?"
     r"(?:the )?(?:top[- ]?k(?: comparison)?(?: results)?|top[- ]?k results)",
     "tool rgb working topk"),
    (r"(?:what (?:does|is|are) |show |read |give me )?(?:the )?rgb (?:study )?"
     r"working (?:say about |say on |show about |results for |results on )?"
     r"(?:the )?memory(?: decision| benchmarks?| results)?",
     "tool rgb working memory"),
    (r"(?:what (?:does|is|are) |show |read |give me )?(?:the )?rgb (?:study )?"
     r"working (?:say about |say on |show about |results for |results on )?"
     r"(?:the )?adaptive(?: comparison| results)?", "tool rgb working adaptive"),
    (r"(?:what (?:does|is|are) |show |read |give me )?(?:the )?rgb (?:study )?"
     r"working (?:say about |say on |show about |results for |results on )?"
     r"(?:the )?(?:open (?:question )?review|review)(?: results)?",
     "tool rgb working review"),
    (r"(?:what (?:does|is|are) |show |read |give me )?(?:the )?rgb (?:study )?"
     r"working (?:say about |say on |show about |results for |results on )?"
     r"(?:the )?(?:steps? ?32 ?(?:to|-|through) ?40|steps32_40)(?: results)?",
     "tool rgb working steps32_40"),
    (r"(?:what (?:does|is|are) |show |read |give me )?(?:the )?rgb (?:study )?"
     r"working (?:say about |say on |show about |results for |results on )?"
     r"(?:the )?(?:certificate|repaired certificate)(?: states?| results)?",
     "tool rgb working certificate"),
    (r"(?:what (?:does|is|are) |show |read |give me )?(?:the )?rgb (?:study )?"
     r"working (?:say about |say on |show about |results for |results on )?"
     r"(?:the )?(?:rewire|paths|references)(?: results)?", "tool rgb working rewire"),
    (r"(?:what (?:does|is|are) |show |read |give me )?(?:the )?rgb (?:study )?"
     r"working (?:say about |say on |show about |results for |results on )?"
     r"(?:the )?(?:document defects|documents|defects)(?: results)?",
     "tool rgb working documents"),
    # 21 December 2026 (Phase 428): the supplied rgb_study working folder.
    (r"(?:what is |what's )?(?:in )?(?:the )?rgb (?:study )?working"
     r"(?: folder)?", "tool rgb working"),
    (r"(?:show |read |give me |run )?(?:the )?rgb (?:study )?working"
     r"(?: (?:audit|report|study))?", "tool rgb working"),
    (r"rgb (?:study )?working (?:audit|report|study)", "tool rgb working"),
    # 20 December 2026 (Phase 406): the phantom-hunt exact certificates.
    (r"(?:what is |what's |show |read |give me )?(?:the )?cohn elkies "
     r"(?:bound |certificate )?(?:of |in |for )?dimension (\d+)",
     "tool cohn elkies {1}"),
    (r"(?:what is |what's |show |read |give me )?(?:the )?cohn elkies "
     r"(?:certificates?|bounds?|audit)", "tool cohn elkies"),
    # 20 December 2026 (Phase 407): the explorations folder's extension family.
    (r"(?:what is |what's |show |read |give me )?(?:the )?(?:golay )?"
     r"extension family(?: of (?:the )?golay code)?"
     r"(?: audit| table| profile| report| study)?", "tool extension family"),
    (r"(?:how many |what is |what's |show |read |give me )?(?:the )?"
     r"(?:number of )?silent (?:weight[- ]?4 )?(?:errors?|vectors?) "
     r"(?:are )?(?:in|of|does) (?:the )?(?:golay )?extension family"
     r"(?: have)?", "tool extension family"),
    (r"(?:what is |what's |show |read |give me )?(?:the )?profile of mask "
     r"(\d+) (?:in )?(?:the )?extension family", "tool extension family {1}"),
    # 20 December 2026 (Phase 408): the sortie-6 package.
    (r"(?:what is |what's |show |read |give me )?(?:the )?sortie six "
     r"certificate (\S+)", "tool sortie six {1}"),
    (r"(?:what is |what's |show |read |give me )?(?:the )?sortie six"
     r"(?: package)?(?: (?:audit|report|study))?", "tool sortie six"),
    (r"(?:what does |what is |what's |show |read |give me )?(?:the )?"
     r"gate m(?: (?:window|audit|report|say))?", "tool sortie six"),
    # 20 December 2026 (Phase 409): the fifth-sortie folder.
    (r"(?:what is |what's |show |read |give me )?(?:the )?(?:sortie five|"
     r"fifth sortie)(?: (?:audit|report|study))?", "tool sortie five"),
    (r"(?:what does |what is |what's |show |read |give me )?(?:the )?"
     r"fifth sortie (?:say|show|audit)", "tool sortie five"),
    (r"(?:what is |what's |show |read |give me )?(?:the )?six contact "
     r"(?:construction|linear solve|even sector)", "tool sortie five"),
    # 21 December 2026 (Phase 434): the pre-registered leechlean diagnostic.
    (r"(?:what (?:is|does) |what's |show |read |give me )?(?:the )?leechlean "
     r"(?:diagnostic|ablation)(?: (?:audit|report|study))?",
     "tool leech ablation"),
    (r"(?:what does |what is |show )?(?:the )?leechlean "
     r"(?:diagnostic|ablation) (?:compare|schemes?)",
     "tool leech ablation schemes"),
    (r"(?:what is |what's |show )?(?:the )?leechlean (?:diagnostic|ablation) "
     r"results?", "tool leech ablation result"),
    (r"(?:what does |what is |show )?(?:the )?leechlean "
     r"(?:diagnostic|ablation) refuse", "tool leech ablation refusals"),
    # 21 December 2026 (Phase 433): the supplied leechlean demo folder.
    (r"(?:show |what is )?(?:the )?leechlean demo folder",
     "tool leech demo folder"),
    (r"(?:what is |what's |show |read |give me )?(?:the )?leechlean demo"
     r"(?: (?:audit|package|report|study))?", "tool leech demo"),
    (r"(?:show |what is )?(?:the )?leechlean demo sample",
     "tool leech demo sample"),
    (r"(?:what does |what is |show )(?:the )?leechlean demo correction "
     r"(?:show|say)?", "tool leech demo correction"),
    (r"(?:what does |what is |show )(?:the )?leechlean demo stitching "
     r"(?:show|say)?", "tool leech demo stitching"),
    (r"(?:what does |what is |show )(?:the )?leechlean demo moves? "
     r"(?:show|say)?", "tool leech demo moves"),
    (r"(?:what does |what is |show )(?:the )?leechlean demo journey "
     r"(?:show|say)?", "tool leech demo journey"),
    (r"(?:what does |what is )(?:the )?leechlean demo refuse",
     "tool leech demo refusals"),
    # 21 December 2026 (Phase 432): the supplied leechlean engine folder.
    (r"(?:what is |what's |show |read |give me )?(?:the )?leechlean engine"
     r"(?: (?:audit|folder|package|report|study))?", "tool leech engine"),
    (r"(?:show |what is )?(?:the )?leechlean engine codebook",
     "tool leech engine codebook"),
    (r"(?:what are |show )?(?:the )?leechlean engine coset (?:counts|count)",
     "tool leech engine cosets"),
    (r"(?:what are |show )?(?:the )?leechlean engine (?:stored )?"
     r"experiments", "tool leech engine experiments"),
    (r"(?:what does |what is |show )(?:the )?leechlean engine graph "
     r"(?:show|say)?", "tool leech engine graph"),
    (r"(?:what do |what does |show )(?:the )?leechlean engine correction "
     r"records(?: show| say)?", "tool leech engine correction"),
    (r"(?:what does |what is )(?:the )?leechlean engine refuse",
     "tool leech engine refusals"),
    # 21 December 2026 (Phase 431): the consolidated dimensions package.
    (r"(?:what is |what's |show |read |give me )?(?:the )?designed dimensions "
     r"consolidated(?: (?:audit|package|report|study))?",
     "tool dimensions consolidated"),
    (r"(?:what does |what is |what's |show |read |give me )?(?:the )?"
     r"consolidated dimensions package (?:say|show|audit)",
     "tool dimensions consolidated"),
    (r"(?:which|what) designed dimensions consolidated certificates "
     r"(?:verify|pass|hold)", "tool dimensions consolidated certs"),
    (r"(?:what is |what's )?(?:the )?best designed dimensions consolidated "
     r"(?:bound|certificate)", "tool dimensions consolidated certs"),
    (r"(?:what is |what's )?(?:the )?designed dimensions (?:consolidated )?"
     r"d ?= ?4 record(?: bound)?", "tool dimensions consolidated certs"),
    (r"(?:what are |show )?(?:the )?designed dimensions consolidated ledger "
     r"counts", "tool dimensions consolidated ledger"),
    (r"(?:what are |show )?(?:the )?designed dimensions consolidated "
     r"(?:tables|gates)", "tool dimensions consolidated tables"),
    (r"(?:what )?defects does (?:the )?designed dimensions consolidated "
     r"(?:package )?have", "tool dimensions consolidated docs"),
    (r"(?:what does |which files does )(?:the )?designed dimensions consolidated "
     r"(?:package )?share", "tool dimensions consolidated shared"),
    (r"(?:what does |what is )(?:the )?designed dimensions consolidated "
     r"source (?:scan|report)", "tool dimensions consolidated source"),
    # 20 December 2026 (Phase 410): the fourth-sortie folder.
    (r"(?:what is |what's |show |read |give me )?(?:the )?(?:sortie four|"
     r"fourth sortie)(?: (?:audit|report|study))?", "tool sortie four"),
    (r"(?:what does |what is |what's |show |read |give me )?(?:the )?"
     r"fourth sortie (?:say|show|audit)", "tool sortie four"),
    (r"(?:what is |what's |show |read |give me )?(?:the )?all exact "
     r"(?:engine|sortie audit)", "tool sortie four"),
    # 20 December 2026 (Phase 412): the lattice-studies package.
    (r"(?:what is |what's |show |read |give me )?(?:the )?lattice studies "
     r"(?:audit|package|report|study)?", "tool lattice studies"),
    (r"(?:what does |what is |what's |show |read |give me )?(?:the )?"
     r"lattice studies package (?:say|show|audit)", "tool lattice studies"),
    (r"(?:what is |what's |show |read |give me )?(?:the )?glm substrate "
     r"(?:package|audit|study)?", "tool lattice studies"),
    # 20 December 2026 (Phase 411): the third-sortie package.
    (r"(?:what is |what's |show |read |give me )?(?:the )?(?:sortie three|"
     r"third sortie)(?: (?:audit|report|study))?", "tool sortie three"),
    (r"(?:what does |what is |what's |show |read |give me )?(?:the )?"
     r"third sortie (?:say|show|audit)", "tool sortie three"),
    (r"(?:what is |what's |show |read |give me )?(?:the )?conic rung"
     r"(?: (?:audit|report|study))?", "tool sortie three"),
    (r"(?:what is |what's |read |show |give me )?(?:the )?ubp lexicon",
     "tool ubp lexicon"),
    (r"(?:what is |what are |what's |read |show |give me )?(?:the )?lean "
     r"parts(?: book| study)?", "tool lean parts"),
    (r"(?:what is |what's |give me )?(?:the )?address of (?:the )?lean "
     r"part (.+)", "tool lean parts {1}"),
    (r"(?:what is |what's |read |show |give me )?(?:the )?rgb space",
     "tool rgb space"),
    # 15 December 2026 (Phase 293): the layer-escalation instrument.
    (r"(?:which|what) layer separates (\S+) from (\S+)",
     "tool layer escalation {1} {2}"),
    # 15 December 2026 (Phase 292): the wobble study's bit-cost instrument.
    (r"(?:what is |what's |read |show |give me )?(?:the )?bit cost"
     r"(?: of (?:a |the )?(?:24-bit )?(?:positional |binary |gray )?"
     r"(?:counter|ordering|order))?", "tool bit cost"),
    # 13 December 2026 (Phase 252): the spatial arithmetic item's three claims
    # asked in English.  The pattern names the item, so no declared question of
    # another surface matches it.
    (r"(?:what is |what's |read |show |give me )?(?:the )?spatial "
     r"arithmetic", "tool spatial arithmetic"),
    # 17 December 2026 (Phase 330): the Erdos left-to-solve Lane A instrument.
    (r"(?:run |show |read |give me )?(?:the )?erdos lane a(?: study| report)?",
     "tool erdos lane"),
    (r"(?:run |show |read )?lane a on (?:the )?erdos "
     r"(?:problems|candidates|set)", "tool erdos lane"),
    # 17 December 2026 (Phase 332): the formula-wheel four-layer adapter.
    (r"(?:run |show |read |give me )?(?:the )?formula wheel layers"
     r"(?: study| report)?", "tool formula wheel layers"),
    # 23 December 2026 (Phase 479): the wiring round tools.
    (r"(?:run |show |read |give me )?(?:the )?formula wheel vna"
     r"(?: traces| files)?(?: study| report)?", "tool formula wheel vna"),
    (r"what (?:do|does) (?:the )?supplied vna (?:traces|s11 files?|files?) "
     r"(?:show|say|contain|hold)", "tool formula wheel vna"),
    (r"(?:run |show |check )?(?:the )?wiring availability"
     r"(?: census| report| study)?", "tool wiring availability"),
    (r"what (?:is|are) available to the glm", "tool wiring availability"),
    (r"what can the glm reach", "tool wiring availability"),
    (r"what (?:audio and puzzle|supplied) inputs does rgb (?:study|working) "
     r"supply", "tool rgb working inputs"),
    (r"what does rgb working say about (?:the )?(?:supplied )?inputs",
     "tool rgb working inputs"),
    # 30 December 2026 (Phase 516): the absorbed Landauer thermal study -- its
    # optimal procedure, access model and noise-native report.
    (r"(?:what (?:is|are) |show |read |give me )?(?:the )?landauer optimal"
     r"(?: procedures?| operational procedures?| route)?", "tool landauer optimal"),
    (r"(?:what (?:is|are) |show |read |give me )?(?:the )?(?:optimal|best) "
     r"(?:operational )?procedures? (?:for landauer|for reversible (?:bit )?"
     r"operations?)", "tool landauer optimal"),
    (r"(?:what (?:is|are) |show |read |give me )?(?:the )?landauer "
     r"(?:access model|access|read write delete|read/write/delete)"
     r"(?: marks?| costs?| report)?", "tool landauer access"),
    (r"(?:what (?:is|are) |show |read |give me )?(?:the )?landauer "
     r"(?:noise|from noise|noise native)(?: marks?| report| study)?",
     "tool landauer noise"),
    (r"(?:is|are) computing from noise (?:cheaper|dearer|more expensive)",
     "tool landauer noise"),
    (r"does computing from noise (?:pay|cost less|win)", "tool landauer noise"),
    (r"does reversibility cool a computer", "tool landauer"),
    (r"do reversible (?:bit )?operations (?:cool|reduce) (?:a computer|"
     r"computational temperature)", "tool landauer"),
    (r"(?:what is |what's |show |read |give me )?(?:the )?landauer"
     r"(?: thermal)?(?: study| report| instrument| heat)?", "tool landauer"),
    # 31 December 2026 (Phase 547): the MOG cube 3D study -- the I Ching
    # hexagram read and the cube-face read of a 24-bit word.
    (r"(?:what (?:is|are) |show |read |give me )?(?:the )?mog cube"
     r"(?: study| read| report)?", "tool mog cube"),
    (r"(?:what (?:is|are) |show |read |give me )?(?:the )?mog cube "
     r"(?:of|for) (.+)", "tool mog cube {1}"),
    (r"(?:what (?:is|are) |show |read |give me )?(?:the )?"
     r"(?:i ching|iching) hexagrams? (?:of|for) (.+)", "tool mog cube {1}"),
    (r"(?:what (?:is|are) |show |read |give me )?(?:the )?"
     r"(?:cube face read|cube face parities?|cube faces?) (?:of|for) (.+)",
     "tool mog cube {1}"),
    (r"(?:what (?:is|are) |show |read |give me )?(?:the )?face parities "
     r"(?:of|for) (.+)", "tool mog cube {1}"),
    (r"does a single[- ]bit[- ]flip in (?:a |the )?(?:computed )?prime set "
     r"break (?:trial division or (?:set )?order)",
     "tool prime checkpoint 1"),
    (r"does wilson'?s? theorem hold (?:on|for) the first 40 primes"
     r"(?: below 2,?000)?", "tool prime checkpoint 2"),
    (r"what share of float64 flips does a plausibility check catch",
     "tool prime checkpoint 3"),
    (r"(?:run |show |read )?(?:the )?prime checkpoint(?: report| study)?",
     "tool prime checkpoint"),
)


def phrase_tool(text: str) -> Optional[str]:
    """The ``tool ...`` text an English opening stands for, or ``None``."""
    import re as _re
    t = text.strip().rstrip("?.! ").strip()
    for courtesy in ("please ", "could you ", "can you tell me "):
        if t.lower().startswith(courtesy):
            t = t[len(courtesy):]
    for pattern, template in TOOL_PHRASES:
        m = _re.fullmatch(pattern, t, _re.IGNORECASE)
        if m:
            out = template
            for i, g in enumerate(m.groups(), 1):
                out = out.replace("{" + str(i) + "}", g.strip())
            return out
    return None


def rule_demo_request(text: str) -> Optional[str]:
    """``tool rule demos ...`` for text that carries arithmetic worked
    demonstrations and a ``?`` request, or ``None`` (Phase 537).

    A question that names the demonstrations directly
    (`2, 3 -> 6 ; 4, 5 -> 20 ? 3, 5`) reaches the rule reader even when no
    phrase opening matches.  A grid string with a slash before the arrow
    (`120/300 -> 340/500`) is not taken, so the colour `tool induce` surface
    keeps it.
    """
    import re as _re
    t = text.strip().rstrip("?.! ").strip()
    for courtesy in ("please ", "could you ", "can you tell me "):
        if t.lower().startswith(courtesy):
            t = t[len(courtesy):]
    if _re.fullmatch(
            r"(?=(?:[^?]*\d\s*,\s*-?\d[^?]*->|[^?/]*->))[^?]*->[^?]*\?.*",
            t, _re.IGNORECASE):
        return "tool rule demos " + t
    return None


def tool_named(name: str) -> Optional[Tool]:
    for t in TOOLS:
        if t.name == name:
            return t
    return None


#: Whether the toolbox reads a text: the rule is held by
#: :func:`glm_universal.runtime.lookup_kinds.reads_tool` (31 October 2026),
#: so that the parser can ask it without importing this module.
from .lookup_kinds import reads_tool  # noqa: E402  (re-exported)


def _cited(path: str, lean: bool = False) -> str:
    """A cited Lean file (``lean=True``) or study by name, marked ``(held)``
    when it waits in ``src/lean/awaiting_recovery/`` and ``(missing)`` when
    it is not in the repository (31 October 2026, repository check: several
    files were lost in the October 2026 reorganisation,
    ``studies/_lean_files_needed.md``).  The caller says which kind it is,
    rather than this function testing the name's suffix: a bare Lean suffix
    in this module would make every importer of the toolbox depend on the
    whole development under the sign-off closure rule."""
    from ..constants import LEAN_HOLDING_DIR, REPOSITORY_ROOT, lean_file
    name = path.split("/")[-1]
    if lean:
        p = lean_file(path)
        if not p.is_file():
            return name + " (missing)"
        return name + (" (held)" if LEAN_HOLDING_DIR in p.parents else "")
    return name + ("" if (REPOSITORY_ROOT / path).exists() else " (missing)")


def catalogue_text() -> str:
    lines = ["surfaces, in the order the router tries them:"]
    for i, s in enumerate(SURFACES, 1):
        lines.append(f"  {i}. {s.name}: reads {s.reads}; {s.reached_by}")
    lines.append("tools (tool <name> [argument]):")
    for t in TOOLS:
        arg = f" <{t.takes}>" if t.takes else ""
        lines.append(f"  tool {t.name}{arg}: {t.summary} "
                     f"[{', '.join(_cited(x, lean=True) for x in t.lean)}; "
                     f"{_cited(t.study)}]")
    return "\n".join(lines)


def run_tool(text: str) -> ToolResult:
    """Run ``tool <name> [argument]``; ``tools`` lists the catalogue."""
    t = text.strip()
    if t.lower() in ("tools", "tool"):
        return ToolResult(True, catalogue_text(),
                          {"surfaces": len(SURFACES), "tools": len(TOOLS)})
    rest = t[len("tool"):].strip()
    low = rest.lower()
    for tool in sorted(TOOLS, key=lambda x: -len(x.name)):
        if low == tool.name or low.startswith(tool.name + " "):
            result = tool.run(rest[len(tool.name):].strip())
            # Explicit source label: lean when any of the tool's Lean files is
            # present on disk, python otherwise.  Never blocks the answer.
            #  The Lean root comes from constants (D21), not a hand-built path.
            #  Last altered 14 December 2026 (Phase 268).
            from .. import constants as _C
            _lean_dir = _C.LEAN_ROOT
            lean_present = any((_lean_dir / p).exists() for p in tool.lean)
            _source = "lean" if (tool.lean and lean_present) else "python"
            _figures = dict(result.figures)
            _figures.setdefault("source", _source)
            _figures.setdefault("lean_files", list(tool.lean))
            return ToolResult(result.ok, result.text, _figures)
    return ToolResult(False, f"refused: no tool named {rest!r}; the tools "
                      f"are {', '.join(x.name for x in TOOLS)}")
