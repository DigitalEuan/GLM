The Geometric Language Machine (GLM)

```
Authored-by: E R A Craig (DigitalEuan), New Zealand <info@digitaleuan.com>
https://github.com/DigitalEuan/GLM
16.11.26
```

# The Geometric Language Machine (GLM)

## Tier 0 — the coarse read

**Question.** What is in this repository, and where should a reader start?

**Verdict.** This repository holds the Geometric Language Machine system and many studies that came out of developing it so far.

**Deciding figure.** <!--figure:registers-->8 registers<!--/figure--> of carriers, reached through <!--figure:query-kinds-->32 query kinds<!--/figure--> one of which dispatches <!--figure:report-subjects-->68 report subjects<!--/figure-->.

**Recomputed by.** `glm_universal.figures.figures`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Last altered 24 December 2026 (repository tidy-up: the About section and the navigation were rewritten to the current tree; stale round notes moved to `archive/`).*

## About

The Geometric Language Machine (GLM) is a reasoning system built on an exact
substrate: the extended binary Golay code, the Leech lattice, and exact integer
and rational arithmetic. No float sits on any path that feeds a result. It
answers from its registers and from derivations, and it refuses when no
derivation is licensed — it never guesses.

This repository holds the Geometric Language Machine system — the code that
runs it, the prose that describes it, and the many studies that came out of
developing it so far.

The aim is in [`AIM.md`](AIM.md): grow `derive`, widen `reach`, never
`confident-wrong`. Each round moves one open line toward that aim.

## Where to start

| read | what it answers |
|---|---|
| [`AIM.md`](AIM.md) | what we are building, the two measures, and how a round is judged |
| [`BUILD_ORDER.md`](BUILD_ORDER.md) | what to build next, in the order that raises the aim most |
| [`CAPABILITY_MAP.md`](CAPABILITY_MAP.md) | the derivation engines already in the tree, and where each lives |
| [`AGENTS.md`](AGENTS.md) | what a session — a person or an agent — must know before it changes the tree |
| [`ENTRY.md`](ENTRY.md) | what to read, in what order, and what may be skipped |
| [`PROJECT_DIRECTIVES.md`](PROJECT_DIRECTIVES.md) | the positioning, the target and the 24 standing rules |
| [`SYSTEM.md`](SYSTEM.md) | what the system is now, every instrument and its current figure |
| [`STATUS.md`](STATUS.md), [`WORK.yaml`](WORK.yaml) | the To-Do list, and the same open work as data |
| [`ITERATE.md`](ITERATE.md) | how a round is picked up, worked and closed |
| [`DIGEST.md`](DIGEST.md) | every document at tier 0, on one page |
| [`GLM_REPOSITORY_MAP.md`](GLM_REPOSITORY_MAP.md) | the tree's five faces and where a new file goes |
| [`CAPABILITY_ASSESSMENT.md`](CAPABILITY_ASSESSMENT.md), [`REASONING_CAPABILITY.md`](REASONING_CAPABILITY.md) | what the machine can do, measured, and whether it reasons |

For a session, the first command is `brief`: it reads the work register, the
study manifests and the stored records into one page and names the next action.

```bash
PYTHONPATH=src python3 -m glm_universal.tools brief
PYTHONPATH=src python3 -m glm_universal.reasoning.derive_dashboard
```

## Before you run a command

* **The standing checks are held** (the owner's decision; `AGENTS.md` §0).
  `corpus --check`, `--refresh`, `--write` and `--remeasure`, the cache census,
  the pinned takes and sign-off runs do not run without the owner's word. A
  session asks first. Read-only commands such as `brief`, `signoff --verify`
  and `tools layout` still answer.
* **Don't edit documents while `corpus --refresh` is running**, if the owner
  has released it: it rewrites them from the copies it read when it started.
* **One definition (D21):** every fundamental constant, shared path and pinned
  value lives in
  [`src/glm_universal/constants.py`](src/glm_universal/constants.py), and is
  imported from there.

## The system

The GLM is a substrate-native reasoning system built on an exact substrate:
the extended binary Golay code, the Leech lattice, and exact integer and
rational arithmetic on them — no floating point on any path that feeds a
result. The package lives in
[`src/glm_universal/`](src/glm_universal/README.md) as `glm_universal`, and
holds <!--figure:registers-->8 registers<!--/figure--> of carriers reached
through <!--figure:query-kinds-->32 query kinds<!--/figure-->, one of which
dispatches <!--figure:report-subjects-->68 report subjects<!--/figure-->.
The formal development is
[`src/lean/RequestProject/GLM/`](src/lean/RequestProject/GLM/README.md),
<!--figure:lean-files-->435 Lean files<!--/figure--> with no `sorry`, built
from the repository root with `lake build` (or `scripts/rebuild_lean.sh`, which
also writes the axiom audit log).

```bash
python3 src/GLM.py -q "address of golay"                              # one query
PYTHONPATH=src python3 -m glm_universal.tools --help                  # the study instruments
PYTHONPATH=src python3 -m glm_universal.corpus --ask "what bears on the Golay code?"
```

## What the machine can do so far, measured

[`CAPABILITY_ASSESSMENT.md`](CAPABILITY_ASSESSMENT.md) reports what happened
when the machine was run, and
[`REASONING_CAPABILITY.md`](REASONING_CAPABILITY.md) asks whether it reasons.
The end-to-end evaluation, the benchmark suites, the capability probes and the
test suite are listed with their commands and current figures in
[`SYSTEM.md`](SYSTEM.md) §1; refusals are stated as boundaries, never hidden.
The current scores on the aim's measures — derive and reach — are printed by
`derive_dashboard`.

## Supplied material, and the intake

The material the owner supplies goes into
[`source_material/`](source_material/README.md): `ToDo/` holds what is still
being taken in, `done/` what has been absorbed or closed, and `INTAKE.yaml` is
the ledger of every item and its stage. An item is absorbed into the package
only after it has a study, tests, Lean written and verified by the owner's
passing build record (`scripts/rebuild_lean.sh`), and a measured gain accepted
against the study's criterion (directive D22; the pipeline itself is
[`studies/INTAKE_PIPELINE_STUDY.md`](studies/INTAKE_PIPELINE_STUDY.md)).
Absorbed wheels live in the one wheels folder,
`src/glm_universal/wheels/`.

```bash
PYTHONPATH=src python3 -m glm_universal.intake status
```

Each supplied document that makes claims is restated sentence by sentence and
given verdicts — for example
[`studies/GLM_UNIFICATION_BLUEPRINT_AUDIT.md`](studies/GLM_UNIFICATION_BLUEPRINT_AUDIT.md)
and [`studies/GLM_STUDY_CATALOG_AUDIT.md`](studies/GLM_STUDY_CATALOG_AUDIT.md)
— and Appendix C of
[`studies/GLM_ACADEMIC_PAPER.md`](studies/GLM_ACADEMIC_PAPER.md) says, part
by part, what has been brought in and what is still left.

## Where things are

| path | what |
|---|---|
| `src/` | the package `glm_universal` (`src/glm_universal/`), the CLI `src/GLM.py` and the Lean development `src/lean/` |
| `src/glm_universal/wheels/` | the one wheels folder: every wheel the GLM uses, once it has passed the intake |
| `studies/` | one study per question (`.md`) with its manifest (`.yaml`), its pre-registered marks and what came out |
| `source_material/` | the material the owner supplied: `ToDo/`, `done/` and the `INTAKE.yaml` ledger |
| `scripts/` | the two owner-run scripts (`rebuild_lean.sh`, `check_repository.sh`) and their logs |
| `archive/` | records of closed rounds |
| `_frozen/` | frozen baselines of paths the machine answered before a change |
| the root | the current-state documents, `WORK.yaml`, `DIGEST.md`, `FIGURES.md`, and the records `MASTER_PLAN.md` and `WHITEBOARD.md` |

The root state documents describe the system now; the studies say what each
round asked and found; the package and the Lean development are what the
studies measure and prove; the supplied material is what the rounds were drawn
from. [`GLM_REPOSITORY_MAP.md`](GLM_REPOSITORY_MAP.md) gives the full map and
the rule for where a new file goes.

Every command in these documents is run from the repository root, with
`PYTHONPATH=src` for the package (`src/GLM.py` adds it itself).

## The documents are data too

Every current-state document opens with a tier-0 block, the generated
[`DIGEST.md`](DIGEST.md) collects them, and `corpus --ask "…"` returns the
sections that bear on a question. Every count in a state document that can move
— registers, query kinds, report subjects, Lean files, test files — is an
inline figure computed by `src/glm_universal/figures.py` and listed in
[`FIGURES.md`](FIGURES.md); `src/glm_universal/tests/test_figures.py` fails if
a document drifts from it. `corpus --check` (held, like the other standing
checks) fails if a verdict stops being grounded in its document, a link breaks,
or a generated block drifts.
