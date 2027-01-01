# Evidence kind from the computation — the primary evidence kind read from the computation the answer ran

## Tier 0 — the coarse read

**Question.** Can the result model's primary evidence kind be read from the computation an answered planner or grammar answer actually ran, rather than declared only by query kind, without moving any answer or any other result field?

**Verdict.** Yes. `runtime/evidence.py` now reads the primary evidence kind of answered planner and grammar results from the computation that ran: a lattice projection product, else the executed script template, else the plan faculty, else the query-kind fallback. All four declared marks E1-E4 are met: 33 declared cases run (31 answered planner rows, 1 refused row, 1 toolbox row); every row has all 16 keys and non-empty evidence; 30 answered rows agree with the query-kind baseline and `address of golay` moves from `register` to `lattice` from `payload:lattice_projection`; no field other than `evidence` moves; the refused control keeps its query-kind evidence with `boundary="refused"` and `replayed=None`; `describe carbon` reads `register` from faculty `table`; the existing result-model check holds and the changed path has 0 float sites.

**Deciding figure.** 4 of 4 marks E1-E4 met: 33 declared cases (31 answered planner, 1 refused, 1 toolbox); 31 answered planner rows carry the declared computation primary evidence (28 from the script template, 1 from plan faculty, 1 from a lattice projection product, 1 fallback); 30 agree with the query-kind baseline and 1 moves (`address-golay`: `register` to `lattice`); 0 other fields moved; the trilinear column-3 replay verifies; 0 float sites; 3 tests pass in `test_evidence_kind.py`.

**Recomputed by.** `glm_universal.runtime.evidence_kind.evidence_kind_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 1 January 2027 (pre-registration before any computation-evidence code, report or measurement exists; Phase 568, committed as 1b967648). Last altered 1 January 2027 (Phase 570 review: the rule source reads one rule function; measured result and marks unchanged).*

## 1. What this study pre-registers

`STATUS.md` §2.1 item 7 records the open gap: the evidence kind is declared by query kind rather than read from the computation. This study pre-registers how the result model reads the primary evidence kind from the computation an answered planner or grammar solution actually ran.

**Scope.** Answered solutions of the planner and grammar (`from_solution`, and `from_routed` when it delegates to `from_solution`). Refused results keep the query-kind evidence, as the existing contract states. The non-solution surfaces, `from_define` and `from_turn` keep their declared evidence rules.

**The declared reading rule, in this order.**

1. **Lattice projection product.** If the solution's `payload` carries `lattice_projection` with a truthy value, the primary evidence kind is `lattice`.
2. **Executed script template.** If `solution.script_spec["template"]` is a non-empty string, look it up in the declared kind-to-evidence table `_KIND_TO_EVIDENCE` exact first; if absent, look up its part before the first `_`. A match gives that kind's evidence.
3. **Plan faculty.** If no template matched and `solution.expected["faculty"]` is `table`, `derive` or `address`, the primary evidence kind is `register`, `computation` or `lattice` respectively.
4. **Fallback.** Otherwise the primary evidence kind is the existing query-kind declaration `_evidence_for_kind(solution.kind)`.

The secondary evidence rules do not move: `_evidence_tuple` still appends `certificate` when the payload says it is certified and `dialogue` when replies were read. The answer, status, surface, kind, candidates, witness, theorems, boundary, budget, ambiguity, refusal, history, replayed and theorems_declared do not move. No answer and no default output changes.

## 2. Declared cases and expected primary evidence

The 33 cases are fixed before code: the first case of each of the 32 evaluation kinds in `evaluation.cases.CASES`, in kind order, plus `address of golay`. The expected primary evidence and the rule that reads it are:

| case | question | kind | expected primary evidence | source |
|---|---|---|---|---|
| analogy-alkali | Li : Na :: Be : ? | analogy | register | template:analogy_model |
| angle-carbon-oxygen | angle carbon oxygen | angle | lattice | template:angle |
| carrier-clean | carrier 0x8ad5a3 | carrier | register | template:carrier |
| cluster-cno | cluster C, N, O into 2 | cluster | lattice | template:cluster |
| coherence-carbon | coherence carbon | coherence | lattice | template:coherence |
| comparative-cold-star-hotter-than-hot-tea | is cold in stellar_surface hotter than hot in tea | comparative | register | template:comparative |
| compare-pi-355 | is pi less than 355/113 | compare | computation | template:compare |
| corpus-define | corpus define golay code | corpus | corpus | template:corpus |
| derive-span-ratio-tea | derive span_ratio of tea | derive | computation | template:derive |
| describe-carbon | describe carbon | describe | register | faculty:table |
| dynamics-regime-above | is the gradient descent with eta = 2.5 and a = 1 convergent, divergent or marginal? | dynamics | computation | fallback |
| extremum-heaviest | largest atomic_weight_u in element | extremum | register | template:extremum |
| field-atomic-weight-carbon | field atomic_weight_u of carbon | field | register | template:field |
| hole-walk | hole walk 1 | hole | lattice | template:hole |
| locate-clean | locate C | locate | lattice | template:locate |
| meaning-water | meaning of water | meaning | register | template:meaning |
| measure-hot-tea | measure hot in tea | measure | register | template:measure |
| nearest-molecule | nearest to H2O | nearest | lattice | template:nearest |
| ordering-abstractness | order abstract_concrete of energy and water | ordering | register | template:ordering |
| pi-groups-force | pi groups force, mass, acceleration, length, time | pi_groups | computation | template:pi_groups |
| product-sakuma | sakuma product | product | register | template:product |
| project-carbon-oxygen | project carbon oxygen | project | lattice | template:project |
| real-sqrt2 | approximate sqrt(2) to 20 places | real | computation | template:real |
| report-relations | report relations | report | self-report | template:report_relations |
| sequence-fibonacci | what sequence is 1, 1, 2, 3, 5, 8 | sequence | computation | template:sequence |
| spatial-oxygen | mog grid of oxygen | spatial | lattice | template:spatial |
| study-card | study LEECH_SHELLS_STUDY | study | corpus | template:study |
| task-grid | task grid | task | computation | template:task_grid |
| tool-leech-norm-12 | the number of vectors of norm 12 in the leech lattice | tool | tool | surface:toolbox |
| trilinear-triple | trilinear 127 432 463 | trilinear | lattice | template:trilinear |
| unknown-nonsense | please compute the square root of a banana | unknown | computation (refused, query-kind) | refused-query-kind |
| verify-newton | verify force = mass * acceleration | verify | computation | template:verify |
| address-golay | address of golay | describe | lattice | payload:lattice_projection |

**Measured result.** All 4 marks hold: E1-E4 met. The report ran all 33 declared cases through the real router and result model. Coverage is 33 cases, 31 answered planner rows, 1 refused row and 1 toolbox row; every row has all 16 keys and non-empty evidence, and every row's source is the declared one. The 31 answered planner rows read: 28 from their script template, 1 from plan faculty (`describe-carbon`, `faculty:table`), 1 from a lattice projection product (`address-golay`, `payload:lattice_projection`) and 1 by fallback (`dynamics-regime-above`). 30 of the 31 agree with the query-kind baseline; `address-golay` moves from `register` to `lattice`, and no other field of its row moves. The refused control `unknown-nonsense` keeps `evidence == ["computation"]`, `status="refused"`, `boundary="refused"` and `replayed=None`; `tool-leech-norm-12` reads `tool` from its toolbox surface. The existing result-model check holds: `trilinear 127 432 463` replays, verifies, is `certified`, keeps all 11 fields and reads `lattice` from its template. The changed path has 0 float sites and 0 certain float divisions.

## 3. Controls

* **Refused control.** `unknown-nonsense` is refused; its row keeps `evidence == ["computation"]` from the query-kind fallback, `status="refused"`, `boundary="refused"` and `replayed=None`.
* **Plan-faculty control.** `describe-carbon` runs the plan machine with faculty `table`; its primary evidence is `register`, not `lattice`, although its expected values carry lattice coordinates.
* **Disagreement control.** `address-golay` has query kind `describe` (`register` by query kind) but its computation payload carries `lattice_projection`; the primary evidence moves to `lattice`.
* **Baseline comparison.** For every declared case a baseline row is built with the old query-kind evidence (`_evidence_for_kind(kind)` plus the same secondary rules). Every field other than the primary evidence must equal that baseline; answers must not move.

## 4. Marks declared before code

| mark | what must hold | how it is read |
|---|---|---|
| **E1** | all 33 declared cases run; 31 answered planner rows carry the computed primary evidence from the declared rule, 1 refused row keeps query-kind evidence and 1 toolbox row has `tool`; every row has all 16 keys and non-empty evidence; the report records the rule source for each answered row | `evidence_kind_report()["coverage"]`, `["cases"]` |
| **E2** | on all 31 answered planner rows the primary evidence equals the declared expected kind; 30 agree with the query-kind baseline and `address-golay` moves from `register` to `lattice` from `payload:lattice_projection` | `evidence_kind_report()["marks_checks"]["E2"]` |
| **E3** | the refused control keeps query-kind evidence with `status="refused"`, `boundary="refused"` and `replayed=None`; `describe-carbon` reads `register` from faculty `table` | `["controls"]["refused"]`, `["controls"]["faculty"]` |
| **E4** | no field other than the primary evidence moves against the query-kind baseline on any declared case; the existing result-model check holds; the changed path has 0 float sites | `["baseline_moves"]`, `["exactness"]` |

## 5. What this study does not claim

* It does not infer evidence from the meaning of the computation; it reads the computation's own recorded artifacts (payload product, script template, plan faculty) by the declared rule.
* It does not change answers, refusals, boundaries, budgets, witnesses, theorems or the non-solution surfaces.
* It does not re-take the stored censuses `EVIDENCE_MODEL_STUDY` or `EVIDENCE_IN_USE_STUDY`.

## 6. Files and status

* New report: `src/glm_universal/runtime/evidence_kind.py`.
* Changed adapter: `src/glm_universal/runtime/evidence.py`.
* Tests: `src/glm_universal/tests/test_evidence_kind.py` (3 tests pass).
* Phase 570 review: `evidence_kind.py` reads the rule source from `runtime/evidence.py`'s one `_computation_reading` function, uses the adapter's `_AUX_FIELDS` and one answered-row filter, and scans its own file by `__file__`; the test loops over the two modules directly. No measured figure, case, control or mark changed.
* Prior studies: `studies/EVIDENCE_MODEL_STUDY.md` §7.5, `studies/EVIDENCE_IN_USE_STUDY.md` §7.5, `studies/EVIDENCE_COLUMN3_STUDY.md`, `studies/EVIDENCE_CLI_RESULT_STUDY.md`.
* This study: `studies/EVIDENCE_KIND_STUDY.md` and `studies/EVIDENCE_KIND_STUDY.yaml`.

Focused checks: `pytest src/glm_universal/tests/test_evidence_kind.py -q`, `pytest src/glm_universal/tests/test_evidence_model.py src/glm_universal/tests/test_evidence_column3.py -q`, `pytest src/glm_universal/tests/test_wiring_round.py -k availability -q`, `tools brief --check`, `tools dates`, `git diff --check`.

The report is cold: no answering path calls it. No held check, stored retake or Lean build ran (Q-002, Q-003); no Lean verification is claimed.
