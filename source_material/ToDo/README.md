# source_material/ToDo — items whose intake is open

*Created 31 October 2026 (repository check; directive D22).*
*Last altered 7 December 2026 (the next item taken): `pi+phi_e_deepdive_results` was absorbed into `reasoning/frame_layers` -- M3 the exact check over the package's frame operators, M4 the surface `tool layer` -- and filed in [`../done/`](../done/README.md); `spatial_arithmetic_study` was triaged and its pre-registration fixed (`SPATIAL_ARITHMETIC_STUDY`, six marks declared before any code, the four claims of the encoding and the operator channel taken, the ARC-AGI corpus and the paper left), its baseline taken in a scratch copy (exit 0, 10 test blocks, 19 checks, 0 failures) and its own test named and passing, so it stands at *tested*. Its tree carries one dangling link (`ARC_AGI/04/scripts/ubp_unified_v5.py` to a `GMHGL/` folder not supplied), recorded and not repaired; the intake's item-test scratch copy now copies a link as a link. The snapshot is not re-taken here: the ledger is authoritative and `intake status` reads it.*
*Last altered 6 December 2026 (the §8 measurement): `exact_arithmetic_study`'s I3 is taken from `reasoning/exact_arithmetic_study.py` — the nine decisions of §4 answered by the exact engine, the binary64 control and the GLM, all three bars met — and its record's next step is now the owner's build and, after it, the query kind; the snapshot re-taken from the ledger.*

*Last altered 6 December 2026 (the exact-arithmetic engine and the next item): `exact_arithmetic_study`'s engine moved to `glm_universal/reasoning/exact_arithmetic.py` so its test and the §8 measurement share one copy, and `dimensions_aristotle` triaged (its 60-check carrier chain, the 1,771-class sextet atlas, Lemma EIO and its own source audit); the snapshot re-taken from the ledger.*

*Last altered 6 December 2026 (the §5 package test): `exact_arithmetic_study`'s package test is written (`glm_universal/tests/test_exact_arithmetic.py`, 20 tests, agreeing with the exact engine on all 15 cases) after a review of its Lean file cut three declarations and corrected two proofs; the snapshot re-taken from the ledger.*

*Last altered 6 December 2026 (the Lean round): `exact_arithmetic_study`'s six claims of §5 are written in `RequestProject/GLM/ExactArithmetic.lean`, imported by `AxiomAuditAll.lean`, and pass `lean_check`, so it stands at *Lean written*, and `catenary_hodge_package` triaged (its five-module package, its proven claims and its two recorded FAILs); the snapshot re-taken from the ledger.*

*Last altered 6 December 2026: `exact_arithmetic_study`'s pre-registration is written (`studies/EXACT_ARITHMETIC_STUDY.md`: what is taken, its nine questions, the marks with I3's figure and bars, the battery of nine decisions, the controls and the Lean obligations), its two supplied scripts are named as tests and pass (`advance exact_arithmetic_study tested`), so it stands at *tested*; the snapshot re-taken from the ledger.*

*Last altered 5 December 2026 (the adopt round): `intake adopt` gives a record at *received* to an item already filed in `ToDo/` with none in the ledger (nothing is moved), so `check`'s "filed but has no intake record" is fixed by the command and not by hand; the nine Phase 194 records were removed and re-created through it; `exact_arithmetic_study` is triaged and its study scaffolded in `studies/EXACT_ARITHMETIC_STUDY.md`, so it stands at *study drafted*; the snapshot re-taken from the ledger.*

*Last altered 5 December 2026 (Phase 194): the nine supplied items that were filed here with no record in the ledger — `catenary_hodge_package`, `dimensions_aristotle`, `exact_arithmetic_study`, `pi+phi_e_deepdive_results`, `spatial_arithmetic_study`, `ubp_lang_kb_combined_v4.json`, `ubp_system_kb.json`, `v27_noisecore 7 8`, `wobble` — given their records at received, so the ledger and the folders agree again; the two Lean stages may now be passed over by the owner's decision (`intake lean-defer`), and an absorption is measured by `intake use`; the snapshot re-taken from the ledger.*

*Last altered 5 December 2026 (the intake round): `dimension_ladder` absorbed into `reasoning/dimension_ladder.py` (the record packings in 1 to 24 dimensions, the bridge, `tools dimension-ladder`, `DIMENSION_LADDER_STUDY` 8 of 8 marks), filed in [`../done/`](../done/README.md), and its one record at `absorbed`; the intake gained `lean-none` / `lean_not_owed` for items that owe no Lean, which this item needed; the snapshot re-taken from the ledger. Before that, 29 November 2026: `erdos_lefttosolve_study` filed here at triaged -- the survey of the lefttosolve.com proof desk for the GLM (its rules, the Erdos catalogue as measured, four candidates with their exact Lean targets, the finding that three of the four are already solved upstream and the fourth needs the Lam-Thiel-Swiercz order-10 exclusion, and the fit analysis whose one hard fact is that the desk bans `native_decide`); the snapshot re-taken from the ledger. Before that, 1 November 2026 (Phase 186): `glm_wheels_bundle` and `Rule30_GLM_Study` absorbed ahead of the owner's build and filed in `done/`; `cent_compiler_v12` absorbed partially ahead of the build and kept here for its open parts; the snapshot re-taken from the ledger. Before that, 31 October 2026: the Lean written stage; the two wheel items back here with their code staged until the owner's Lean build; the snapshot re-taken from the ledger; then the two wheel items' code installed provisionally in the wheels folder by the owner's decision.*

Every item here has a record in [`../INTAKE.yaml`](../INTAKE.yaml) and moves
along received → triaged → study drafted → tested → Lean written → Lean
verified → measured → absorbed, or is closed with a reason; either way it then
moves to [`../done/`](../done/README.md). *Lean verified* needs the owner's
build record (`scripts/rebuild_lean.sh`) — or the owner's decision that the
check comes at the end of the line (`intake lean-defer`), the two Lean stages
then passing over while the intake reports the check as outstanding. See [`../README.md`](../README.md)
for the gates and the commands. The ledger is authoritative:

```
PYTHONPATH=src python3 -m glm_universal.intake status
PYTHONPATH=src python3 -m glm_universal.intake show <id>
```

An item may hold a `staged/` folder: code ported and tested for the package
that waits there until absorption installs it. By the owner's decision such
code can instead be installed ahead of the build, marked *provisional*
(`intake provisional <id>`; see [`../README.md`](../README.md)); the item stays
here, at its stage, until absorption confirms it.  The owner may also decide to absorb an
item ahead of the build (`intake absorb-ahead <id>`): it is then filed in
`done/` unless a part is still open, and `intake confirm-build <id>` records
the build's confirmation later. Where the build cannot be run for a while, the
owner may instead carry an item's written and statically checked Lean files as
owed (`intake defer-lean <id> --decision ... --why ...`): the record keeps
`lean_owed`, the stages above *Lean verified* become reachable, and
`confirm-build` ends the flag when the build passes.

Snapshot of 6 December 2026 (22 items):

| item | stage | what is open, and the next step |
|---|---|---|
| `cent_compiler_v12` | Lean written | the fifteen formula wheels and `tool derive` were **absorbed ahead of the build** by the owner's decision of 1 November 2026; after the owner's build, `confirm-build cent_compiler_v12`; the compiler, SPICE emission, application proposals and notes stay open — measure them or close them |
| `attention` | tested | the simulator and the bench are sandbox modules; `attention_report` re-runs and every agreement check holds; next, Lean for its finite claims, then promotion measured against the GLM without it |
| `conversation_experiment` | study drafted | all 8 scripts run; name tests for the two open parts (the measurements `CONVERSATION_STUDY` declares), then advance to tested |
| `formula_wheel` | study drafted | 02 runs (41 of 41); 06 and 08 need two modules that were not supplied; the blind ranking of the candidate table is open |
| `erdos_lefttosolve_study` | triaged | the owner's decision on the lane (the Erdos board, or the desk's `formalize` lane, which does hold the substrate); then Step 0 on any candidate the day it is taken, and `scaffold erdos_lefttosolve_study` with the question `05-PLAN.md` sets |
| `GLM_IMPROVEMENT_ROADMAP.md` | triaged | P1–P2 taken; P0 and P3–P7 open |
| `HISTORY_RECORDED_NOW_V4_STUDY.md` | triaged | the differential tax is reproduced; the query-loop integration and the 32D/48D escalation are open |
| `glm_vision_experiments_v14.py` | triaged | fails against the current package API (`Meaning.calendar_day`); port it, or close it if `reasoning/vision_stack.py` already carries what it offers |
| `hidden_memory` | triaged | a concept note; its study (memory on against memory off, with controls) is to be drafted |
| `lean_to_add` | triaged | the port, one sub-project at a time, each ending in `lean_check --write-audit` and a build the owner runs: FirstPrinciples then Projection |
| `leechlean` | triaged | repair the `LechLeanGolay` import in `2_LEECHLEAN_STUDY/LeechLeanCodec.lean`, then decide the item in two parts, because they stand or fall separately |
| `lean_recovery` | triaged | owner: run `scripts/rebuild_lean.sh`; when it passes, `advance lean_recovery lean_verified` |
| `squares_in_squares` | received | measure what can move the score: the public-packing merge and a clearance re-opening were both measured null (`SQUARES_IN_SQUARES_STATE` in `STATUS.md`) |
| `catenary_hodge_package` | triaged | a worked package in numbered parts (01, 02, hodge); next: scaffold its study for the d²=0 axiom `H·G^T = 0`, the hexacode-to-Golay weight scaling and ghost-state convergence, with the two recorded FAILs as controls |
| `dimensions_aristotle` | triaged | a 350-line record, a 55-page consolidated paper and the design track: the 2^24 census, the weight-4 sextet structure, the sextet atlas (1,771 classes, octad profiles 15/384/360, 77 C23 orbits), Lemma EIO, a five-system Pareto frontier and a paused Cohn–Elkies bound frontier, with its own audit of what overstates and what is missing; next: scaffold a study of the sextet atlas and Lemma EIO in the package's own Golay substrate, the item's census as control |
| `exact_arithmetic_study` | Lean written | its six claims are written in `RequestProject/GLM/ExactArithmetic.lean` and imported by `AxiomAuditAll.lean`, `lean_check` passes, and their package test agrees with the exact engine on all 15 cases; the §8 measurement is taken (`reasoning/exact_arithmetic_study.py`: exact 9 of 9 certified and none wrong, binary64 right once, the GLM 0 of 9 — all three bars met, 6 December 2026); next: the owner's `scripts/rebuild_lean.sh`, then `advance exact_arithmetic_study lean_verified`, then the query kind and `intake use` |
| `pi+phi_e_deepdive_results` | received | deep-dive results and scripts on pi, phi and e with an audit-aligned `ubp_unified_v5`: triage it as data, and name what the GLM gains from it |
| `spatial_arithmetic_study` | received | Spatial Arithmetic, computing with 3D geometric relationships, with its ARC-AGI part and paper: triage it, then scaffold its study |
| `ubp_lang_kb_combined_v4.json` | received | a combined UBP lexicon and tensor knowledge base: triage it as data; what a query can ask of it is to be measured |
| `ubp_system_kb.json` | received | a UBP system knowledge base: triage it as data, then fold it with the combined base or close one of the two |
| `v27_noisecore 7 8` | received | a noise-core run in numbered parts: triage it as code; much of it may already be held |
| `wobble` | received | exact integer wobble, floating point drift and delta-sigma, with bit-reversibility and number-theory studies: triage it, then scaffold its study |
