# AGENTS.md — the standing instruction for a session that develops the GLM

## Tier 0 — the coarse read

**Question.** What must a session — a person or a coding agent — know before it changes this repository, and what must it leave true when it stops?

**Verdict.** Run `brief` first, take one line of the work register, do the line's work, write it down and commit it. The standing checks are held (the owner's decision, 12 December 2026): a session runs no corpus check, no cache census, no pinned take and no sign-off gate, and it asks the owner first when it believes one is needed.

**Deciding figure.** The hold is one file, `.glm_corpus_gate_lock.json`; `corpus --lock` writes it and `corpus --unlock` releases it, and while it stands every held command prints `held:` and ends `deferred`.

**Recomputed by.** `glm_universal.corpus.gate.locked`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: the tier-0 verdict now uses the body's wording for asking the owner, and the recomputed name is the gate's lock reader).*

---

## 0. The standing checks are held — read this first

**The owner's decision, 12 December 2026.** The corpus checks, the cache
census, the pinned takes and the sign-off gates cost the round and did not
help the work. An intake or a development task was blocked by them, and the
owner saw no gain from them. So they are halted until the owner releases
them. **A session must not run one. It asks the owner first.**

| held check | what it did | what it cost here, measured |
|---|---|---|
| `corpus --check` | compared every document with its generated blocks, links, figures and stored measurements | about 3 s when nothing moved, about 2 min when something did |
| `corpus --refresh` | rebuilt the address books, the measurements, the generated documents and the figures | 15–20 min at one process in this workspace |
| `corpus --write`, `--remeasure` | rewrote the generated layer and the formal-development measurements | minutes each |
| the cache census | named every stored measurement and the command that re-takes it | 4.1 s, and 30 of 68 stale on 12 December 2026 |
| the pinned takes (`tools friction-four`, `tools contact-basin`) | re-read a sample and stored it against the corpus digest | about 10 s each, and each can move the corpus it read |
| `signoff --close`, `--release`, `--run-everything` | ran every test unit and instrument whose closure moved | 67 minutes for the whole suite in this workspace |

The hold is one file. `corpus --lock WHY` writes it, `corpus --unlock`
removes it, and both live in `glm_universal/corpus/gate.py` (one definition,
D21). While it stands:

* `corpus --check`, `--refresh`, `--write` and `--remeasure` print `held:` and
  stop with **exit 3** — the tree's word for *deferred, and named*. No line
  they print says the tree is current, because nothing was compared.
* the sign-off commands that run a unit, an instrument or a re-take do the
  same. `signoff --plan`, `--why`, `--verify`, `--impact` and `--closure` only
  read, so they still answer.
* `brief` prints the hold where it used to print the gate, and its NEXT
  ACTION is the hold, not a gate.

**What a round does instead.** The work itself, and the smallest check on it:

1. `brief` — one read, about 15 s. It says what is open and what is next.
2. Take one line of `WORK.yaml`, or the intake item that is waiting.
3. Do the line's work: read the studies, write the code, the test and the
   document.
4. Run **only the test file you touched** — `pytest <the file>` — and
   `tools dates` for the stamps. These cost seconds. They are not gates; they
   say whether your change works.
5. Write it down (D1) and commit. Say in the record which checks you did not
   run, because they are held.

**How to ask.** A session that believes a held check is needed asks the owner
in one message, with four things: the command, the reason, the last measured
cost, and what its answer would decide. The owner replies in words. Without
those words the session does not run it and says so in its record.

**How a release works.** Only the owner releases the checks.
`corpus --unlock` removes the hold; the checks are then run as
[`ITERATE.md`](ITERATE.md) §4.2 gives them, and `corpus --lock WHY` puts the
hold back. A hold file that cannot be read still holds: the safe direction is
to defer.

## 1. The first commands

```bash
python3 -m venv .venv && .venv/bin/pip install -q pyyaml pytest   # once per workspace
PYTHONPATH=src .venv/bin/python -m glm_universal.tools brief        # what is open, and what is next
```

Read [`AIM.md`](AIM.md) — the aim this repository is built toward — and run `PYTHONPATH=src .venv/bin/python -m glm_universal.reasoning.derive_dashboard` — where the machine stands on it (directive D24).

PyYAML is not optional: without it the study manifests, the intake ledger and
`WORK.yaml` cannot be read, so the GLM answers nothing from the studies and
the register is invisible. pytest is not optional either: a test file runs
under it. Lean is a different matter — see §5.

`brief` reads, and writes nothing:

| it reads | through |
|---|---|
| `WORK.yaml` | the work register: one row per open `STATUS.md` §2.1 line, plus the active task card, decisions and open questions |
| `studies/*.yaml` | `corpus.study_index` — the same loader the GLM's `study` query kind reads |
| `STATUS.md` §2 | `session.status_todo`, by rule: numbers, bold titles, line numbers |
| `.glm_corpus_gate_lock.json`, `.glm_corpus_gate.json`, `.glm_signoff.json` | the owner's hold, the stored gate record and the sign-off ledger, as they are stored |
| `source_material/INTAKE.yaml` | the intake ledger, stages and next steps |
| the manifests' file refs, `_data/lean_addresses.json`, the document address book | `brief --about TEXT` — what the tree already holds on a subject, before any work starts |

`brief --json` is the machine-readable form, for a script or an agent.
`brief --check` is the register gate: about 15 s, reads only, and it is not
held. Run it when you edit `WORK.yaml` or `STATUS.md` §2. `brief` prints the
current task card first, read from `WORK.yaml`'s `active_task`, `decisions` and
`open_questions`; `WORK.yaml` holds no active task fields when none is set,
and the card then falls back to the first ready row.

## 2. The loop

1. **Orient.** `brief`, then [`ENTRY.md`](ENTRY.md) for what to read and
   [`DIGEST.md`](DIGEST.md) to find the two or three studies that bear on the
   line you are taking. Before any work on the line,
   `brief --about "<the line>"` names what the tree already holds on it — the
   studies and the files they wrote, the Lean declarations already stated, the
   sections and the intake items.
2. **Take one line.** The first `ready` row of `WORK.yaml` is the round's line
   unless there is a reason; the reason goes in the record. An item that moves
   nothing on the list is hard to judge against the target (D15). For an
   intake item, `intake status` says which stage is next.
   **An intake item is taken for what it gives the machine** (the owner's
   note, 10 December 2026): the point is to develop the GLM, not to churn
   through the list. So the round runs the item through the machine
   (`intake use`, which records the command and what it showed), or it
   declines the item and names why. The open records that no `glm_use`
   reaches are counted, and the count is pinned in
   `constants.INTAKE_NEVER_RUN`: `tests/test_intake_census.py` fails when it
   grows, and fails when it falls without the pin falling too. `brief`
   prints it every round.
   **An item is read folder by folder** (D23, 13 December 2026). A round names
   the most developed system in one folder of the item, runs it here, and makes
   it work with the GLM or sets it aside with evidence. The item's study
   carries a register: one row per folder, what it holds, and its verdict (`taken`,
   `named`, `unread`, `no code`, `not taken yet`, `moved out`). A top-level look is
   not a reading. `tools item-depth` and `tests/test_item_depth.py` read the folder
   list from the disk for every item taken since 10 December 2026, and fail when a
   folder has no row, or when an item at `measured` or later leaves one `unread`.
3. **Declare before measuring.** The ladder, the controls, the pass mark and
   the perturbation are written down before the measurement (D13).
4. **Work in one batch, then check the change.** Make every edit the step
   needs before running anything, then run the test file you touched. Do not
   run a held check (§0). If you judge that one is needed, ask the owner
   first, in one message, with the cost.
5. **Record it where it belongs** (D1): the finding and its controls in a
   `studies/*_STUDY.md` with its `.yaml` manifest in step; what the system
   *is* now in [`SYSTEM.md`](SYSTEM.md); what is open in `STATUS.md` §2
   **and** `WORK.yaml`, in one edit; the round as a phase in
   [`MASTER_PLAN.md`](MASTER_PLAN.md); the paper
   ([`studies/GLM_ACADEMIC_PAPER.md`](studies/GLM_ACADEMIC_PAPER.md)) brought
   level.
6. **Close**: date every file you created or altered (D17), set
   [`WHITEBOARD.md`](WHITEBOARD.md) back to "no round in flight", and commit.
   While the hold stands the close runs no `corpus --refresh`, no
   `corpus --check` and no `signoff --close`; the round record names them as
   deferred by the owner's decision, and the tree is not claimed current.

**Every step is committed.** A step is anything that leaves the tree working —
one document reconciled, one test added, one lemma proved. An interrupted
session that has been committing hands over something that runs.

## 3. What must not break

* **D7 — no floats.** Integers and `Fraction` on every path that feeds a
  result. `tests/test_exactness.py` holds the rule; a new module is checked by
  `reasoning.exactness`, not by eye.
* **D21 — one definition per constant, path and pinned value**, in
  [`src/glm_universal/constants.py`](src/glm_universal/constants.py). A new
  path is added there and imported; never built by hand in a module.
* **D17 — every file a round creates or alters says so in the file**:
  `Created <day Month year>` or `Last altered <day Month year>`.
* **D22 — supplied material enters only through the intake.**
  `source_material/ToDo/` → `INTAKE.yaml` → study, tests, Lean written, Lean
  verified, measured. Nothing is absorbed before its gates; the supplied files
  stay byte as supplied.
* **Don't edit a document while `corpus --refresh` is running**, if the owner
  has released it. It rewrites documents from the copies it read when it
  started and silently overwrites an edit made meanwhile (hazard 1,
  `ITERATE.md` §0.1).
* **`source_material/` is the less reliable tier.** Never edit, rename or date
  it; the inventory never walks it.
* **A digest addresses integrity, never meaning** (D3). Reuse a result only
  against the recorded digest of everything it depended on (D4).

## 4. The work register

`WORK.yaml` (schema `glm-work/v1`) is the only hand-written file in this loop.
One row per open `STATUS.md` §2.1 line:

```yaml
  - id: machine-reading
    marker: "2"                  # the §2.1 item number
    title: "The machine's reading, the rest"   # the §2.1 bold title, verbatim
    section: "2.1"
    stage: ready                 # ready | ongoing | blocked-owner | parked | measured | done
    studies: [TOOL_MACHINE_STUDY, FOLD_MACHINE_STUDY]
    read: "TOOL_MACHINE_STUDY.md §7.4"
    next: "the one step a round can take next"
```

`waiting:` lists what a session cannot do for itself (§2.3): the owner's Lean
build, the decisions that are the owner's, the files only the owner may move.

The register is kept true three ways, and `brief --check` is all three:

* every §2.1 item has a row, and every §2.1 row has its item — closing a line
  deletes it in `STATUS.md` and `WORK.yaml` in the same edit;
* every study a row names has a manifest in `studies/`;
* every file a row's `read:` field names exists, at the root or under
  `studies/`, so a document that moves or is retired cannot leave the row
  pointing at nothing;
* every row is well formed: a known stage, a unique id, and a `next`.

When `--check` fails it names the row and the item. That failure is the signal
that the two faces of the To-Do list have started to disagree, which is how a
To-Do list stops being read.

## 5. What this workspace cannot do

Lean is not installed here. `lake build` and `scripts/rebuild_lean.sh` run on
the owner's machine; the round checks the Lean tree statically
(`python3 -m glm_universal.lean_check`) and reads the owner's build record
(`scripts/logs/lean_build_evidence.json`) when it arrives. No item is *Lean
verified* here.  The build is the last check, not a toll gate on the way: an
item whose Lean is owed may be carried past the two Lean stages by
`intake lean-defer <id> --decision ... --why ...` (recorded, and reported by
`intake check` as outstanding until `confirm-build`), and an absorption is
measured on the machine -- `intake use <id> --command ... --shows ...` runs the
command that reaches the item through the GLM and records what it showed -- not
on a static Lean check (`ITERATE.md` §0.4).

**The standing checks are held (§0).** This replaces the earlier lock on the
documents check alone (10 December 2026). While the hold stands, no
`source_material/ToDo/` item waits on the documents gate, and no round pays
for a refresh it did not ask for. The owner releases the checks when they are
wanted again.

**Long work.** The full suite takes hours here, the evaluation tens of
minutes. Run anything longer than a minute in the background with a log
outside the tree, and write the resume command on
[`WHITEBOARD.md`](WHITEBOARD.md).

## 6. Using the machine, not just maintaining it

A round should end with the GLM doing something it could not do before, or
with a measurement showing that it cannot yet. Both are answers:

```bash
python3 src/GLM.py -q "address of golay"
python3 src/GLM.py -q "report lean"
PYTHONPATH=src python3 -m glm_universal.corpus --ask "what bears on the Leech lattice?"
PYTHONPATH=src python3 -m glm_universal.tools --help
```

*Last altered 17 December 2026 (Phase 327: the aim pointer to `AIM.md` and the derive dashboard is placed beside the first command, completing the D24 wiring).*

*Last altered 17 December 2026 (Phase 317: `WORK.yaml` holds the structured
active task card, decisions and open questions, and `brief` prints the current
task card first).*

*Last altered 13 December 2026 (§2 step 2: an intake item is taken for what it
gives the machine -- the run is recorded or the item is declined, and the open
records never run are a pinned count a test holds.  §0, 12 December 2026: the
owner's hold on the standing checks, the cost of each, what a round does
instead, and how to ask for a release; §1 and §2 no longer run a gate; §5
points at the hold).*
