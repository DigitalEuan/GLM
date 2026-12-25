# GLM Repository Map

## Tier 0 — the coarse read

**Question.** Where does each kind of file go, and which files are not there yet?

**Verdict.** The tree has five faces — the machine, the knowledge, the supply, the record and the state — and one rule declares the face of a path; the rule is data in `glm_universal.layout`, and it fails on a top-level entry the table does not name.

**Deciding figure.** Two documents at the root are records of rounds rather than state, and the map declares where each one goes; `tools layout` reports which have landed.

**Recomputed by.** `glm_universal.layout.report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

---

*Last altered 24 December 2026 (repository tidy-up: `AIM.md`, `BUILD_ORDER.md` and `CAPABILITY_MAP.md` placed in the `state` face; `DEVELOPMENT_NOTES_ARCHIVE.md` and `WHITEBOARD_ARCHIVE.md` added to the archive). Earlier: 13 December 2026 (Phase 233: the map rewritten to the directive — five faces, the path rule, the moves still to land, and the tool that reports them). Earlier: 31 October 2026 (repository check: tier-0 block; 22 directives; `source_material/` in `ToDo/` and `done/`; the one wheels folder; `src/lean/awaiting_recovery/`; `scripts/`).*

The directive says the repository is the machine's structure, not a diary of
how the machine was built ([`PROJECT_DIRECTIVES.md`](PROJECT_DIRECTIVES.md),
*The directive*). This document is that structure, face by face, and the rule
that decides which face a file is in. The rule is not prose: it is
[`src/glm_universal/layout.py`](src/glm_universal/layout.py), and
`python3 -m glm_universal.tools layout` prints what it measures.

## The five faces

| face | what it holds | where |
|---|---|---|
| `machine` | the code and the Lean development, and the commands that build them | `src/`, `scripts/`, the build files |
| `knowledge` | what the machine knows: one study per question, as Markdown with its YAML manifest | `studies/` |
| `supply` | what came in through the intake, kept as supplied | `source_material/` |
| `record` | records of closed rounds: the phase log, the archive of earlier rounds, the round in flight, the frozen baselines | `archive/`, `_frozen/`, and two documents still at the root |
| `state` | the documents that describe the machine now | the root |

## The rule

**A path's face is decided by the path and nothing else.** The first part
below the repository root names a folder's face, or the whole path names a
file of one (`layout.DECLARED`). A top-level entry the table does not name is
*unplaced*, and that is the one thing the rule fails on: a new file has a face
before it has a name. There is no list of documents to keep in step and no
judgement to make, so a file added anywhere answers the same question the same
way.

The five faces are not equal in what they are for. `machine` and `knowledge`
are the system and what it holds; `supply` is what has not been absorbed yet;
`record` is the past tense; `state` is the present tense. A reader who wants
to know what the machine is reads the root, `src/` and `studies/`, and never
needs the record.

## The layout, face by face

### `machine` — `src/`, `scripts/`, the build files

```
src/
├── GLM.py                       (the CLI: python3 src/GLM.py -q "…")
├── glm_universal/               (the Python package)
│   ├── constants.py             (D21: the single source of constants, shared paths, pinned values)
│   ├── layout.py                (this map as a rule: the five faces and the moves; tools layout)
│   ├── figures.py, integrity.py, lean_check.py, tools.py, session.py
│   ├── substrate/, data_objects/, semantics/, language/, recipe/, migration/
│   ├── reasoning/               (substrate-native reasoning and the study instruments)
│   ├── runtime/                 (session, parser, router, TCT engine, reports/)
│   ├── knowledge/               (the corpus as what the GLM knows)
│   ├── engineering/, wheels/    (the formula and domain wheels; the one wheels folder)
│   ├── corpus/                  (documents as data: tier contract, generated blocks, gate)
│   ├── intake/, signoff/, evaluation/, benchmarks/, capabilities/, sandbox/, examples/
│   └── tests/                   (one test file per module or study; tests/README.md)
└── lean/
    ├── RequestProject/GLM/      (the Lean development, built by lake build)
    ├── awaiting_recovery/       (files that import a lost file; out of the build)
    └── tools/
scripts/                         (the two owner-run commands and their logs)
lakefile.toml, lean-toolchain, lake-manifest.json, conftest.py, .gitignore
```

The package's sub-packages read in one direction: `substrate` and
`data_objects` are the floor; `semantics`, `language` and `recipe` build on
them; `reasoning` reads all three; `runtime` runs the result; `knowledge`,
`corpus`, `intake` and `signoff` measure and guard it. A module that reaches
upward is the exception the wiring census declares (`tools wiring`).

### `knowledge` — `studies/`

One `.md` and one `.yaml` per question, with `_schema/study.schema.yaml`
holding the manifest schema and `_lean_files_needed.md` the registry of Lean
files the tree does not have. A study is what the machine knows and how it was
measured; it is not a round record, and its `DIGEST.md` row is generated from
its tier-0 block.

### `supply` — `source_material/`

`README.md` says how to supply material, `INTAKE.yaml` is the ledger, `ToDo/`
holds what is still being taken in and `done/` what has been absorbed or
closed. Nothing here is edited, renamed or dated; the files stay as supplied
(D22).

### `record` — `archive/`, and the two documents still to land

`_frozen/` is the frozen paths' baselines — what the machine answered
before a change — which `knowledge.reader` already treats as a record and
never walks.

`archive/` holds the records of closed rounds: `MASTER_PLAN_ARCHIVE.md`,
`STATUS_ROUNDS_ARCHIVE.md`, `DEVELOPMENT_NOTES_ARCHIVE.md`,
`WHITEBOARD_ARCHIVE.md`, `PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md`,
`PHASE_183_SESSION_NOTE_ARCHIVE.md` and `PACKAGE_README_ARCHIVE.md`. A
document is a record by the corpus's own rule — an `_ARCHIVE.md` suffix, the
session note, or a path under `archive/` (`corpus.inventory`).

Two documents at the root are records by that rule's meaning, and not yet by
its letter. The map declares both moves, and `tools layout` reports them:

| from | to | why | state |
|---|---|---|---|
| `MASTER_PLAN.md` | `archive/MASTER_PLAN.md` | 232 phase records are the past tense of the machine. The forward plan stays in `STATUS.md` §2, `PROJECT_DIRECTIVES.md` and `WORK.yaml`. | waits |
| `WHITEBOARD.md` | `archive/WHITEBOARD.md` | the round in flight is a record of that round; the next round opens its own section at the head of the archive file. | waits |

**Why they wait.** A move changes the path of a document the corpus has
addressed: the address book (`corpus/_data/document_addresses.json`), the
frozen document tree and every stored measurement guarded by the corpus digest
are taken from the tree, and `corpus --write` is the command that re-takes
them. The owner holds that command (12 December 2026, `AGENTS.md` §0), so the
moves land on the owner's word, not before. Until then the two documents stay
where a reader already looks, and this table is the whole of what is owed.

### `state` — the root

| document | what it answers |
|---|---|
| `README.md` | what this repository is, and where to start |
| `ENTRY.md` | what to read, in what order, and what may be skipped |
| `AGENTS.md` | what a session must know before it changes the tree, and what it must leave true |
| `ITERATE.md` | how a round is picked up, worked and closed |
| `PROJECT_DIRECTIVES.md` | the directive, the positioning, the target and the 22 standing rules |
| `SYSTEM.md` | what the machine is made of now, each part beside the thing that recomputes it |
| `STATUS.md` | the To-Do list, sharpest first |
| `WORK.yaml` | the open work as data, one row per `STATUS.md` §2.1 line |
| `CAPABILITY_ASSESSMENT.md`, `REASONING_CAPABILITY.md` | what the machine can do, measured, and whether it reasons |
| `GLM_REPOSITORY_MAP.md` | this map |
| `AIM.md`, `BUILD_ORDER.md`, `CAPABILITY_MAP.md` | what the aim is, the leverage-ordered build route, and the buried capability map |
| `DIGEST.md`, `FIGURES.md` | generated: every document at tier 0, and every figure |
| `LICENSE`, `.glm_*.json` | the licence, and the stored gate, sign-off and suite records |

## Where a new file goes

| a new … | goes in | and is recorded by |
|---|---|---|
| piece of supplied material | `source_material/ToDo/` | `python3 -m glm_universal.intake register <path>` |
| study | `studies/<NAME>_STUDY.md` with its `.yaml` | `python3 -m glm_universal.corpus.study_manifest --sync` |
| module | `src/glm_universal/<sub-package>/` | a test file in `src/glm_universal/tests/` and a row in its README |
| wheel | `src/glm_universal/wheels/` (only after the intake's Lean and measured stages) | the intake ledger's `absorbed_into` |
| Lean file | `src/lean/RequestProject/GLM/` | a line in `AxiomAuditAll.lean` (`lean_check --write-audit`) |
| constant, shared path or pinned value | `src/glm_universal/constants.py` | `test_constants.py` |
| record of a round | `archive/` | a `_ARCHIVE.md` name or the directory itself |
| a top-level entry of any kind | a face in `layout.DECLARED` | `tests/test_layout.py` (an unplaced entry fails it) |

## Key figures

The counts that move are generated, not typed: see [`FIGURES.md`](FIGURES.md)
(Lean files, query kinds, report subjects, registers, the test suite) and
[`DIGEST.md`](DIGEST.md) (every document at tier 0). The directives are
counted live by `python3 -m glm_universal.tools directives`, the studies by
`python3 -m glm_universal.corpus.study_manifest --check`, the supplied items
by `python3 -m glm_universal.intake status`, and the faces by
`python3 -m glm_universal.tools layout`.
