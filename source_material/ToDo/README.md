# source_material/ToDo — items whose intake is open

*Created 31 October 2026 (repository check; directive D22).*
*Last altered 29 November 2026: `erdos_lefttosolve_study` filed here at triaged -- the survey of the lefttosolve.com proof desk for the GLM (its rules, the Erdos catalogue as measured, four candidates with their exact Lean targets, the finding that three of the four are already solved upstream and the fourth needs the Lam-Thiel-Swiercz order-10 exclusion, and the fit analysis whose one hard fact is that the desk bans `native_decide`); the snapshot re-taken from the ledger. Before that, 1 November 2026 (Phase 186): `glm_wheels_bundle` and `Rule30_GLM_Study` absorbed ahead of the owner's build and filed in `done/`; `cent_compiler_v12` absorbed partially ahead of the build and kept here for its open parts; the snapshot re-taken from the ledger. Before that, 31 October 2026: the Lean written stage; the two wheel items back here with their code staged until the owner's Lean build; the snapshot re-taken from the ledger; then the two wheel items' code installed provisionally in the wheels folder by the owner's decision.*

Every item here has a record in [`../INTAKE.yaml`](../INTAKE.yaml) and moves
along received → triaged → study drafted → tested → Lean written → Lean
verified → measured → absorbed, or is closed with a reason; either way it then
moves to [`../done/`](../done/README.md). *Lean verified* needs the owner's
build record (`scripts/rebuild_lean.sh`). See [`../README.md`](../README.md)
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

Snapshot of 29 November 2026 (14 items):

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
| `dimension_ladder` | received | triage: write kind, offers and the next step, then `advance dimension_ladder triaged` |
