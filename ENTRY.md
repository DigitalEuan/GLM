# Entry — what to read, in what order, and what may safely be skipped

## Tier 0 — the coarse read

**Question.** Which documents describe this system as it is now, and what may a session leave unread without missing anything?

**Verdict.** These documents describe the system as it is; everything else is a record of a round, or a study detail reachable from them.

**Deciding figure.** Every current-state document is reachable from here, no archive document is reachable through them, and every archive document is listed below.

**Recomputed by.** `glm_universal.corpus.checks.reachability_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Last altered 31 October 2026 (repository check: commands run from the repository root; 22 directives; the studies taken in through the intake; the intake of new material through `source_material/ToDo/` and `done/`; the study manifests as data; the two owner-run check scripts; the Phase 183 session note in `archive/` listed under its new name; later the same day the Lean written / Lean verified stages and the two wheel items staged until the owner's Lean build, then the intake's `retest` and `accept`, then the two wheel items installed provisionally by the owner's decision). Earlier: 29 October 2026 (reorganisation: src/ layout, YAML study pairs, wheels centralized).*

*Last altered 24 December 2026 (repository tidy-up: two completed-development archive records added to the archive list, the current documents slimmed, and the reading order now names `AIM.md`, `BUILD_ORDER.md`, `CAPABILITY_MAP.md` and `GLM_REPOSITORY_MAP.md`).*

*Last altered 1 November 2026 (repository check: the two owner-run scripts listed in the order to run them, the Lean build first).*

*Last altered 15 November 2026 (Phase 189: the census of the two received Lean deliveries, `LEAN_DELIVERIES_CENSUS_STUDY.md`, added to the studies below).*

*Last altered 13 November 2026 (platform round: `glm_universal.corpus.navigate`, the instrument to run before a round starts, added to *Finding the part that bears on a question*).*

## Picking the work up, in one screen

Every command runs from the repository root (the package is under `src/`).

```bash
PYTHONPATH=src python3 -m glm_universal.corpus --check       # is the tree as the last round left it?
PYTHONPATH=src python3 -m glm_universal.signoff --verify      # which checks are still signed
PYTHONPATH=src python3 -m glm_universal.lean_check            # the Lean tree, statically (seconds)
PYTHONPATH=src python3 -m glm_universal.intake status         # the supplied material and its stage
PYTHONPATH=src python3 -m glm_universal.corpus --ask "what bears on the Golay code?"
scripts/rebuild_lean.sh         # a fresh .lake and `lake build`, with a log (needs Lean); run it first
scripts/check_repository.sh     # every Python gate, with a log in scripts/logs/
```

0. **Read the run-order hazards first** ([`ITERATE.md`](ITERATE.md) §0.1).
   Two of them cost the most: don't edit documents while `corpus --refresh`
   is running (it rewrites them from the copies it read when it started), and
   after editing `evaluation/cases.py` re-take `queryesc`,
   `budget-guard-frozen` and `ties-ladder-frozen` first, then the rest, then
   refresh the corpus last.
1. Read [`PROJECT_DIRECTIVES.md`](PROJECT_DIRECTIVES.md) — the Positioning
   section, the target, the <!--figure:directives-->24 standing rules<!--/figure--> and *The round, end to end*.
2. Read [`STATUS.md`](STATUS.md) — the To-Do list: §1 (where the work
   stands) and §2.1 (the next round, sharpest first). **Take one of those.**
3. Use [`DIGEST.md`](DIGEST.md) to find the two or three studies that bear on
   it, and descend into those only.
4. Work, running the cheapest gate that could fail ([`ITERATE.md`](ITERATE.md)
   §2). After a prose edit that is `corpus --check`; after a code edit it is
   `corpus --refresh` once, then `signoff --run-everything --jobs 8`.
5. Write the finding into a `studies/*_STUDY.md`, what the system now is
   into [`SYSTEM.md`](SYSTEM.md), the To-Do lines taken and left into
   [`STATUS.md`](STATUS.md), the round into [`MASTER_PLAN.md`](MASTER_PLAN.md),
   and anything proved into `RequestProject/GLM/`.
6. Close with the checklist of [`ITERATE.md`](ITERATE.md) §4 —
   `corpus --refresh`, `corpus --check`, `signoff --close --jobs 8` — and
   commit.

Everything below says *what to read*; [`ITERATE.md`](ITERATE.md) says *what to
do* at length.

---

This file is the one hand-written entry point. It makes a claim about
**coverage**, and the claim is tested rather than asserted: these documents
describe the system as it is; everything else is a record of a round, or a
study detail reachable from them. `glm_universal.corpus.checks` walks the links
from here and fails if a current-state document cannot be reached, if a link
points at a file that does not exist, or if an archived document has been left
off the list at the end.

Three rules make a large corpus safe to read in part.

**Tier 0 first.** Every current-state document opens with a tier-0 block: the
question, the verdict, the one figure that decides it, and the function that
recomputes that figure. [`DIGEST.md`](DIGEST.md) is all of them on one page,
generated, so it cannot drift from the documents it summarises. Reading the
digest and stopping is a *coarse* reading of the whole project, not a wrong
one: nothing below a tier 0 may contradict it, and a test enforces that.

**Descend only where the task lives.** Below tier 0 a document states its
claims and the measurements behind them; below that it gives the argument, the
controls and the negative results. Buying resolution is reading further down
one document, not reading more documents.

**Archive by rule, not by judgement.** A document is a record of a round
exactly when its name ends `_ARCHIVE.md`, when it is the session working note,
or when it lives under a directory named `archive`. Nothing in the archive is
needed to understand the state now, and nothing in it has been deleted.

## Read in this order

0. [`ITERATE.md`](ITERATE.md) — the operating manual: how a session picks the
   work up, which of the three gates to run when, and where a finding is
   written down. This file says what to read; that one says what to do.
0a. [`WHITEBOARD.md`](WHITEBOARD.md) — the round *in progress*: what the last
   session finished, what it had running when it stopped, and the command that
   resumes each thing left. Read it before anything else if a round is open;
   it is empty between rounds.
1. [`PROJECT_DIRECTIVES.md`](PROJECT_DIRECTIVES.md) — the standing rules, the
   instrument that enforces each, the round protocol end to end, and the
   Positioning section that opens it: what is being claimed and what is not.
   Read the positioning first; everything else assumes it has been read.
2. [`DIGEST.md`](DIGEST.md) — the whole corpus at tier 0, one row per document.
3. [`README.md`](README.md) — the repository's front door: what the system is,
   and what has been built.
3a. [`AIM.md`](AIM.md) — the aim: what we are building, the two measures, and
   how a round is judged; with [`BUILD_ORDER.md`](BUILD_ORDER.md) as the route
   and [`CAPABILITY_MAP.md`](CAPABILITY_MAP.md) as the map of the derivation
   engines already in the tree.
4. [`STATUS.md`](STATUS.md) — the To-Do list: what is open, where the work
   stands in one screen, and how a run is closed.
   [`SYSTEM.md`](SYSTEM.md) — what the system is now, every instrument with
   its current figure, and how to re-verify it.
5. [`CAPABILITY_ASSESSMENT.md`](CAPABILITY_ASSESSMENT.md) — what the machine
   can do, measured rather than described.
6. [`MASTER_PLAN.md`](MASTER_PLAN.md) — the phases, what each delivered, and
   where the next round starts.

Then, as the task requires:

* the repository map — [`GLM_REPOSITORY_MAP.md`](GLM_REPOSITORY_MAP.md),
  the five faces and where a new file goes;
* the package — [`src/glm_universal/README.md`](src/glm_universal/README.md), which
  reaches every sub-package README; the one source of constants and shared paths is
  [`src/glm_universal/constants.py`](src/glm_universal/constants.py) (directive D21);
* the formal development —
  [`src/lean/RequestProject/GLM/README.md`](src/lean/RequestProject/GLM/README.md), and the
  register of Lean files lost in the October 2026 reorganisation and of the files held back
  until they return, [`studies/_lean_files_needed.md`](studies/_lean_files_needed.md);
* new material and how it is brought in — [`source_material/README.md`](source_material/README.md)
  and [`INTAKE_PIPELINE_STUDY.md`](studies/INTAKE_PIPELINE_STUDY.md) (see below);
* the generated figures — [`FIGURES.md`](FIGURES.md);
* whether the machine reasons —
  [`REASONING_CAPABILITY.md`](REASONING_CAPABILITY.md);
* the studies, listed below.

## Finding the part that bears on a question

Three instruments, and the division of labour between them is measured rather
than assumed (`studies/CORPUS_ADDRESS_STUDY.md`).

```bash
PYTHONPATH=src python3 -m glm_universal.corpus --ask "what bears on the Golay code?"
PYTHONPATH=src python3 -m glm_universal.corpus.study_index "golay"   # the study manifests, as data
PYTHONPATH=src python3 -m glm_universal.corpus.navigate "Leech shell count"   # all of it, for starting a round
```

`navigate` is the one to run **before a round starts**. It asks the manifests
which studies bear on the question, the address book which sections do, and
prints for the nearest studies their question, verdict, marks, neighbours and
the code, test and Lean files each names — then says which studies' *titles*
already claim the question, so a round that would repeat one is seen before
any work is done rather than after. It is a reader: it writes nothing and
computes nothing the corpus does not already hold.

returns a shortlist of sections that is **complete up to a stated radius** —
every section whose feature vector is within that radius of the question is in
the list, by `GLM.Retrieval.complete_shortlist` — with the ranking inside the
list done lexically, because that is what retrieves. An empty shortlist is a
proof that the corpus holds nothing within the radius, which is the property
that makes it safe not to read the rest.

The second instrument reads the study manifests (`studies/*.yaml`, one beside every study, kept in
step with its document by `python3 -m glm_universal.corpus.study_manifest --sync`) rather than the
prose: `glm_universal.corpus.study_index` answers which studies name a module, a Lean file or a
test, what a study's marks are, what came before and after it, and which studies still lack their
Lean half. The GLM's own `study` question kind is answered from it.

## New material: the intake

The owner puts new material — a full study, a rough concept note, code, data or Lean — in
`source_material/ToDo/`. It is then taken through declared stages (directive D22 in
[`PROJECT_DIRECTIVES.md`](PROJECT_DIRECTIVES.md)): *received*, *triaged*, *study drafted*,
*tested*, *Lean written* (the Lean files are in the tree and the audit, and the static check
passes), *Lean verified* (the owner's `scripts/rebuild_lean.sh` built them, and its build record
matches those files and everything they import), *measured* (does it make the GLM derive, address
or refuse better?) and *absorbed* into the package — a wheel into `src/glm_universal/wheels/`, the
one wheels folder — or *closed* with its reason. Code tested before its Lean is built waits in the
item's own `staged/` folder and is installed only on absorption — unless the owner decides to
install it ahead of the build, in which case it goes into the package **marked provisional**
(`python3 -m glm_universal.intake provisional <id> --decision "..."`; the register
`src/glm_universal/wheels/_data/provisional.json`; every answer it gives says so) until absorption
confirms it. Either way the item is then filed
in `source_material/done/`. The ledger is
`source_material/INTAKE.yaml`; [`source_material/README.md`](source_material/README.md) is the
how-to and [`INTAKE_PIPELINE_STUDY.md`](studies/INTAKE_PIPELINE_STUDY.md) the study of the pipeline
itself.

```bash
PYTHONPATH=src python3 -m glm_universal.intake status            # every item, its stage, its next step
PYTHONPATH=src python3 -m glm_universal.intake register <path>   # record a newly supplied item
PYTHONPATH=src python3 -m glm_universal.intake scaffold <id>     # draft its study and manifest
PYTHONPATH=src python3 -m glm_universal.intake advance <id> <stage>  # move on a stage, only once its gate passes
PYTHONPATH=src python3 -m glm_universal.intake retest <id> --stale    # re-run tests whose pass is not current
PYTHONPATH=src python3 -m glm_universal.intake accept <id> --criterion .. --result .. --mark ..  # the decision measured needs
PYTHONPATH=src python3 -m glm_universal.intake close <id> --reason .. --evidence ..  # finish without absorption
PYTHONPATH=src python3 -m glm_universal.intake check             # ledger and folders agree
```

## The studies

Each one is a question, a verdict and the measurements behind it. The one-line
form of every row here is generated into [`DIGEST.md`](DIGEST.md); read that
first and descend into the few that bear on the task.

**The substrate, and what it costs.**
[`DESIGNED_SUBSTRATE_STUDY.md`](studies/DESIGNED_SUBSTRATE_STUDY.md) ·
[`ZERO_STORAGE_STUDY.md`](studies/ZERO_STORAGE_STUDY.md) ·
[`ZERO_STORAGE_V5_STUDY.md`](studies/ZERO_STORAGE_V5_STUDY.md) ·
[`PCGS_STUDY.md`](studies/PCGS_STUDY.md) ·
[`COMBINER_STUDY.md`](studies/COMBINER_STUDY.md) ·
[`LLVQ_TABLE_STUDY.md`](studies/LLVQ_TABLE_STUDY.md) ·
[`TIE_BREAK_STUDY.md`](studies/TIE_BREAK_STUDY.md) ·
[`HIGHER_LATTICE_STUDY.md`](studies/HIGHER_LATTICE_STUDY.md) ·
[`GEOMETRIC_AMBIGUITY_STUDY.md`](studies/GEOMETRIC_AMBIGUITY_STUDY.md) ·
[`NOISE_EXPERIMENT_STUDY.md`](studies/NOISE_EXPERIMENT_STUDY.md)

**Layers, loss and escalation.**
[`CONSTRUCTION_LADDER_STUDY.md`](studies/CONSTRUCTION_LADDER_STUDY.md) ·
[`NORM_FAMILY_STUDY.md`](studies/NORM_FAMILY_STUDY.md) ·
[`OPERATION_ESCALATION_STUDY.md`](studies/OPERATION_ESCALATION_STUDY.md) ·
[`SECOND_READING_STUDY.md`](studies/SECOND_READING_STUDY.md) ·
[`BLOCKERS_STUDY.md`](studies/BLOCKERS_STUDY.md) ·
[`PROBE_ORACLE_STUDY.md`](studies/PROBE_ORACLE_STUDY.md) ·
[`FIELD_SURFACE_STUDY.md`](studies/FIELD_SURFACE_STUDY.md) ·
[`ORDERING_STUDY.md`](studies/ORDERING_STUDY.md) ·
[`COLUMN_EXTREMUM_STUDY.md`](studies/COLUMN_EXTREMUM_STUDY.md) ·
[`INFORMATION_LOSS_STUDY.md`](studies/INFORMATION_LOSS_STUDY.md) ·
[`ESCALATION_STUDY.md`](studies/ESCALATION_STUDY.md) ·
[`CUMULATIVITY_STUDY.md`](studies/CUMULATIVITY_STUDY.md) ·
[`QUERY_ESCALATION_STUDY.md`](studies/QUERY_ESCALATION_STUDY.md) ·
[`REVIEW_SWEEP_STUDY.md`](studies/REVIEW_SWEEP_STUDY.md) ·
[`NAME_COORDINATE_STUDY.md`](studies/NAME_COORDINATE_STUDY.md) ·
[`INFINITE_VALUES_STUDY.md`](studies/INFINITE_VALUES_STUDY.md)

**Addressing, retrieval and the corpus itself.**
[`LEAN_ADDRESS_STUDY.md`](studies/LEAN_ADDRESS_STUDY.md) ·
[`ADDRESS_RETRIEVAL_STUDY.md`](studies/ADDRESS_RETRIEVAL_STUDY.md) ·
[`STACK_RELAY_STUDY.md`](studies/STACK_RELAY_STUDY.md) ·
[`CORPUS_ADDRESS_STUDY.md`](studies/CORPUS_ADDRESS_STUDY.md) ·
[`CORPUS_KNOWLEDGE_STUDY.md`](studies/CORPUS_KNOWLEDGE_STUDY.md) ·
[`CORPUS_DEFINITIONS_STUDY.md`](studies/CORPUS_DEFINITIONS_STUDY.md) ·
[`FRICTION_STUDY.md`](studies/FRICTION_STUDY.md) ·
[`FRICTION_TWO_STUDY.md`](studies/FRICTION_TWO_STUDY.md) ·
[`ITERATION_COST_STUDY.md`](studies/ITERATION_COST_STUDY.md) ·
[`HEXCOLOUR_STUDY.md`](studies/HEXCOLOUR_STUDY.md) ·
[`SEARCH_LOOP_STUDY.md`](studies/SEARCH_LOOP_STUDY.md) ·
[`CONTROLLER_STUDY.md`](studies/CONTROLLER_STUDY.md)

**Meaning, measure and language.**
[`DENOTATION_STUDY.md`](studies/DENOTATION_STUDY.md) ·
[`VAGUENESS_STUDY.md`](studies/VAGUENESS_STUDY.md) ·
[`CONJUGATE_STUDY.md`](studies/CONJUGATE_STUDY.md) ·
[`ADMISSION_STUDY.md`](studies/ADMISSION_STUDY.md) ·
[`RELATIVE_MEASURE_PROPOSAL.md`](studies/RELATIVE_MEASURE_PROPOSAL.md) ·
[`RELATIVE_MEASURE_STUDY.md`](studies/RELATIVE_MEASURE_STUDY.md) ·
[`ANALOGY_LAYER_STUDY.md`](studies/ANALOGY_LAYER_STUDY.md) ·
[`LANGUAGE_STUDY.md`](studies/LANGUAGE_STUDY.md) ·
[`RECIPE_STUDY.md`](studies/RECIPE_STUDY.md)

**Registers and the universality claim.**
[`HARMONY_STUDY.md`](studies/HARMONY_STUDY.md) ·
[`ECONOMICS_STUDY.md`](studies/ECONOMICS_STUDY.md) ·
[`ELEMENT_COMPLETION_STUDY.md`](studies/ELEMENT_COMPLETION_STUDY.md) ·
[`DOMAIN_WHEELS_STUDY.md`](studies/DOMAIN_WHEELS_STUDY.md)

**Constants, and what a signature is worth.**
[`WOBBLE_LANDSCAPE_STUDY.md`](studies/WOBBLE_LANDSCAPE_STUDY.md)

**Geometry classified rather than looked up.**
[`DEEP_HOLE_STUDY.md`](studies/DEEP_HOLE_STUDY.md) ·
[`DEEP_HOLE_ESCALATION_STUDY.md`](studies/DEEP_HOLE_ESCALATION_STUDY.md) ·
[`DEEP_HOLE_FAILURE_STUDY.md`](studies/DEEP_HOLE_FAILURE_STUDY.md)

**Tried in the sandbox, not shipped.**
[`REVERSE_CALL_PLANNER_STUDY.md`](studies/REVERSE_CALL_PLANNER_STUDY.md)

**Scales, and a conversation.**
[`SCALE_CONVERSION_STUDY.md`](studies/SCALE_CONVERSION_STUDY.md) ·
[`CONVERSATION_STUDY.md`](studies/CONVERSATION_STUDY.md) ·
[`SUPPLIED_PORTS_STUDY.md`](studies/SUPPLIED_PORTS_STUDY.md)

**Old-style operations, learnt as a language.**
[`OPERATIONS_LADDER_STUDY.md`](studies/OPERATIONS_LADDER_STUDY.md)

**The supplied material, audited.**
[`GLM_STUDY_CATALOG_AUDIT.md`](studies/GLM_STUDY_CATALOG_AUDIT.md) ·
[`GLM_UNIFICATION_BLUEPRINT_AUDIT.md`](studies/GLM_UNIFICATION_BLUEPRINT_AUDIT.md) ·
[`GLM_COMPANION_STUDIES_AUDIT.md`](studies/GLM_COMPANION_STUDIES_AUDIT.md) ·
[`RETRIEVED_LEAN_STUDY.md`](studies/RETRIEVED_LEAN_STUDY.md) ·
[`LEAN_DELIVERIES_CENSUS_STUDY.md`](studies/LEAN_DELIVERIES_CENSUS_STUDY.md) ·
[`SOURCE_SALVAGE_AUDIT.md`](studies/SOURCE_SALVAGE_AUDIT.md) ·
[`SOURCE_SALVAGE_SECOND_PASS.md`](studies/SOURCE_SALVAGE_SECOND_PASS.md) ·
[`ARCHIVE_DEEP_DIVE_STUDY.md`](studies/ARCHIVE_DEEP_DIVE_STUDY.md) ·
[`NOW_RECEIPT_STUDY.md`](studies/NOW_RECEIPT_STUDY.md) ·
[`SUBSTRATE_NATIVE_COGNITION_STUDY.md`](studies/SUBSTRATE_NATIVE_COGNITION_STUDY.md) ·
[`PYTHON_SPEECH_STUDY.md`](studies/PYTHON_SPEECH_STUDY.md) ·
[`CARRIED_FORK_STUDY.md`](studies/CARRIED_FORK_STUDY.md)

**Recovered after the reorganisation (31 October 2026).** The study documents the reorganisation
lost, rebuilt from the records and re-measured where their code could be:
[`FOLD_MACHINE_STUDY.md`](studies/FOLD_MACHINE_STUDY.md) ·
[`TOOL_MACHINE_STUDY.md`](studies/TOOL_MACHINE_STUDY.md) ·
[`LEECH_SHELLS_STUDY.md`](studies/LEECH_SHELLS_STUDY.md) ·
[`LEECH_KISSING_STUDY.md`](studies/LEECH_KISSING_STUDY.md) ·
[`SOURCE_TIERS_STUDY.md`](studies/SOURCE_TIERS_STUDY.md) ·
[`STUDY_LEDGER_STUDY.md`](studies/STUDY_LEDGER_STUDY.md) ·
[`COLOUR_INDUCTION_STUDY.md`](studies/COLOUR_INDUCTION_STUDY.md); and the intake itself,
[`INTAKE_PIPELINE_STUDY.md`](studies/INTAKE_PIPELINE_STUDY.md) ·
[`INTAKE_TRIAGE_STUDY.md`](studies/INTAKE_TRIAGE_STUDY.md) (10 December 2026: what the intake was
asking, and the `glm_gain` it now asks at triage).

**Taken through the intake (31 October 2026), absorption waiting on the Lean build.** Supplied
material checked, given Lean files and measured; by the owner's decision its wheels are in
`src/glm_universal/wheels/` already, **marked provisional** until the owner's build record verifies
those Lean files and absorption confirms them:
[`INTEGER_WHEEL_STUDY.md`](studies/INTEGER_WHEEL_STUDY.md) (the integer and Monster provision
wheels, from `glm_wheels_bundle`) ·
[`CENT_WHEELS_STUDY.md`](studies/CENT_WHEELS_STUDY.md) (fifteen formula wheels W16–W34 from
`cent_compiler_v12`, corrected where their own tables fail the dimension check).

**Written up as papers.**
[`GLM_ACADEMIC_PAPER.md`](studies/GLM_ACADEMIC_PAPER.md) ·
[`GLM_Complete_Number_Theory_Evidence.md`](studies/GLM_Complete_Number_Theory_Evidence.md)

## Archive — records of a round, not the state now

Nothing here is needed to understand the system as it is, and nothing here has
been deleted. Each file is listed so that "I need not read it" is a decision
made against a list rather than a hope.

* [`archive/MASTER_PLAN_ARCHIVE.md`](archive/MASTER_PLAN_ARCHIVE.md) — the
  closed phases, as they were written.
* [`archive/STATUS_ROUNDS_ARCHIVE.md`](archive/STATUS_ROUNDS_ARCHIVE.md) —
  the running account the status document carried up to Phase 110, and its
  candidate list as named, moved out when it became a To-Do list.
* [`archive/DEVELOPMENT_NOTES_ARCHIVE.md`](archive/DEVELOPMENT_NOTES_ARCHIVE.md) —
  completed development notes moved out of `STATUS.md` and `WORK.yaml` on
  24 December 2026 (through Phase 505), with the old "Just closed" stack.
* [`archive/WHITEBOARD_ARCHIVE.md`](archive/WHITEBOARD_ARCHIVE.md) — the closed
  round notes and older working notes moved out of `WHITEBOARD.md` on
  24 December 2026 (through Phase 505); the root board holds only the round in
  flight.
* [`archive/PACKAGE_README_ARCHIVE.md`](archive/PACKAGE_README_ARCHIVE.md) —
  the package change log, row by row.
* [`archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md`](archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md)
  — the long-form argument each standing rule was written with, as it was
  written. The rules themselves are current and are in
  [`PROJECT_DIRECTIVES.md`](PROJECT_DIRECTIVES.md); only the rationale is here,
  and its figures are frozen at the round that measured them.
* [`archive/PHASE_183_SESSION_NOTE_ARCHIVE.md`](archive/PHASE_183_SESSION_NOTE_ARCHIVE.md)
  — the session note left by the Phase 183 round (the Lorentzian evidence
  space), kept as it was written; it was filed in `archive/` under the
  session note's own name during the October 2026 reorganisation and was
  renamed on 31 October 2026 so that the name `ARISTOTLE_SUMMARY.md` again
  means only the working note at the root.
* `ARISTOTLE_SUMMARY.md` — the working notes left by the sessions that built
  this repository. Rewritten after every session, so since Phase 111 it is
  outside the corpus the checks read. It is a session note rather than a
  document of the repository, and it is not in every checkout (this one has
  none), so on 4 December 2026 the link was dropped: a link to a file that is
  not there reads as a broken one, and `corpus --check` counted it as one.
* `source_material/` — what was supplied rather than written here, kept exactly
  as received: `ToDo/` holds what is still to be taken through the intake, `done/`
  what has been absorbed or closed, and `INTAKE.yaml` records every item and its stage
  (see *New material* above). Supplied files are filed, never edited.

The first two now sit under `archive/`, which is one of the three ways the
archive rule recognises a record of a round; they were `MASTER_PLAN_ARCHIVE.md`
at the root and a `README_ARCHIVE.md` in `overlay` beside the package README until
they were gathered here.

Two compressed archives that used to sit at the repository root have been
removed, each after checking file by file that it held nothing the tree does
not. `dropped.zip` was the recovery bundle of Phase 26: all 33 of its files are
present here, 23 byte-identical and 10 in the re-verified or extended form the
restoring round left (`CubeStabiliser.lean` and `CubeSurface.lean` as
`RequestProject/GLM/Cube/Stabiliser.lean` and `Surface.lean`).
`output-final_aristotle.zip` was a 31 MB snapshot of this same repository taken
at the end of an earlier round: all 392 of its source files exist here, bar
`PROJECT_README.md`, which was a byte-identical copy of
[`README.md`](README.md), and `DOCUMENTS.md`, which this file and
[`DIGEST.md`](DIGEST.md) replace. Both remain in the git history and in the
backups the archives were kept against. Archive material is kept unpacked from
now on: a compressed archive is material a reader cannot search.

## What keeps this file honest

```bash
PYTHONPATH=src python3 -m glm_universal.corpus --check
```

fails if a current-state document is unreachable from here, if an archive
document is missing from the list above, if a link points at nothing, if a
tier-0 verdict says something its document does not, or if a generated
document or a generated block has drifted from a fresh rendering.
