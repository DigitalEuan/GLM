# AGENTS.md — the standing instruction for a session that develops the GLM

## Tier 0 — the coarse read

**Question.** What must a session — a person or a coding agent — know before it changes this repository, and what must it leave true when it stops?

**Verdict.** Run `brief` first, take one line of the work register, declare before measuring, gate the cheapest thing that could fail, and leave the register, the manifest and the document telling one story.

**Deciding figure.** One command reads the work register, the study manifests and the stored gates together, and `brief --check` fails when they drift.

**Recomputed by.** `glm_universal.session.brief`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

Run `brief` first, take one line of the work register, declare before measuring, gate the cheapest thing that could fail, and leave the register, the manifest and the document telling one story.

This file is for whoever is holding the keyboard — a coding agent or a person.
It does not replace [`ITERATE.md`](ITERATE.md) (the operating manual) or
[`PROJECT_DIRECTIVES.md`](PROJECT_DIRECTIVES.md) (the rules, each with the
instrument that enforces it). It says what to run first and what not to break.

*Last altered 10 December 2026 (§5: the owner's lock on the documents check --
while items are read from `source_material/ToDo/` the full pass is deferred,
and `corpus --lock`/`--unlock` hold and release it).*

*Last altered 5 December 2026 (Phase 194: §5 -- Lean as the final check,
`intake lean-defer`, and absorption measured on the machine by `intake use`).*

*Last altered 4 December 2026 (the same day: `brief --about`, the join that
names what the tree already holds on a subject, and the fourth register check
-- every `read:` file resolves).*

## 1. The first three commands

```bash
python3 -m venv .venv && .venv/bin/pip install -q pyyaml pytest   # once per workspace
PYTHONPATH=src .venv/bin/python -m glm_universal.tools brief        # what is open, and what is next
PYTHONPATH=src .venv/bin/python -m glm_universal.tools brief --check
```

PyYAML is not optional: without it the 208 study manifests, the intake ledger
and `WORK.yaml` cannot be read, so the GLM answers nothing from the studies and
the register is invisible. pytest is not optional either: every test gate runs
under it. Lean is a different matter — see §5.

`brief` reads, and writes nothing:

| it reads | through |
|---|---|
| `WORK.yaml` | the work register, one row per open `STATUS.md` §2.1 line |
| `studies/*.yaml` | `corpus.study_index` — the same loader the GLM's `study` query kind reads |
| `STATUS.md` §2 | `session.status_todo`, by rule: numbers, bold titles, line numbers |
| `.glm_corpus_gate.json`, `.glm_signoff.json` | the stored gate record and sign-off ledger, as they are stored |
| `source_material/INTAKE.yaml` | the intake ledger, stages and next steps |
| the manifests' file refs, `_data/lean_addresses.json`, the document address book | `brief --about TEXT` — what the tree already holds on a subject, before any work starts |

`brief --json` is the machine-readable form, for a script or an agent.
`brief` costs about a second, so run it again after every gate — the tree
state it prints is recomputed, never remembered.

## 2. The loop

1. **Orient.** `brief`, then [`ENTRY.md`](ENTRY.md) for what to read and
   [`DIGEST.md`](DIGEST.md) to find the two or three studies that bear on the
   line you are taking. Before any work on the line,
   `brief --about "<the line>"` names what the tree already holds on it —
   the studies and the files they wrote, the Lean declarations already stated,
   the sections and the intake items — and `corpus.navigate "the thing"`
   returns the same breadth for a question in the round's own words.
2. **Take one line.** The first `ready` row of `WORK.yaml` is the round's
   line unless there is a reason; the reason goes in the record. An item that
   moves nothing on the list is hard to judge against the target (D15).
3. **Declare before measuring.** The ladder, the controls, the pass mark and
   the perturbation are written down before the measurement (D13).
4. **Work in one batch, then gate.** Make every edit the step needs before
   running the gate, and run the cheapest gate that could fail (D16):
   `brief --check`, `corpus --check`, `signoff --verify`, the touched test
   files, `evaluation --only KIND` or `--case ID`.
5. **Record it where it belongs** (D1): the finding and its controls in a
   `studies/*_STUDY.md` with its `.yaml` manifest in step
   (`corpus.study_manifest --sync`); what the system *is* now in
   [`SYSTEM.md`](SYSTEM.md); what is open in `STATUS.md` §2 **and**
   `WORK.yaml`, in one edit; the round as a phase in
   [`MASTER_PLAN.md`](MASTER_PLAN.md); the paper
   ([`GLM_ACADEMIC_PAPER.md`](studies/GLM_ACADEMIC_PAPER.md)) brought level.
6. **Close** with `corpus --refresh`, then `corpus --check`, then
   `signoff --close --jobs 8`, in that order, and commit. The order matters:
   see `ITERATE.md` §0.1.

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
* **Don't edit a document while `corpus --refresh` is running.** It rewrites
  documents from the copies it read when it started and silently overwrites an
  edit made meanwhile (hazard 1, `ITERATE.md` §0.1).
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

When `--check` fails it names the row and the item. That failure is the
signal that the two faces of the To-Do list have started to disagree, which
is how a To-Do list stops being read.

## 5. What this workspace cannot do

Lean is not installed here. `lake build` and `scripts/rebuild_lean.sh` run on
the owner's machine; the round checks the Lean tree statically
(`python3 -m glm_universal.lean_check`) and reads the owner's build record
(`scripts/logs/lean_build_evidence.json`) when it arrives. No item is *Lean verified* here.  The build is the last check, not a toll gate on
the way: an item whose Lean is owed may be carried past the two Lean stages by
`intake lean-defer <id> --decision ... --why ...` (recorded, and reported by
`intake check` as outstanding until `confirm-build`), and an absorption is
measured on the machine -- `intake use <id> --command ... --shows ...` runs the
command that reaches the item through the GLM and records what it showed -- not
on a static Lean check (`ITERATE.md` §0.4).

Long gates are not run whole. `corpus --refresh` takes 15–20 minutes, the full
suite hours, the evaluation tens of minutes: run what moved, scope the
evaluation, run anything longer than a minute in the background with a log
outside the tree, and write the resume command on
[`WHITEBOARD.md`](WHITEBOARD.md).

**The documents check is locked (the owner's decision, 10 December 2026).**
Running the corpus checks after every `source_material/ToDo/` item buys
nothing and costs the round: an item is read, not finished, and the whole
tree is not what moved. So the check is held. While the lock is there,
`corpus --check`, `--refresh`, `--write` and `--remeasure` print `locked:` and
stop with exit 3 — deferred, and named; nothing they print says the tree is
current, and `brief` prints the lock where it used to print the gate. The lock
lives in `.glm_corpus_gate_lock.json`; `corpus --lock WHY` holds it and
`corpus --unlock` releases it. The owner releases it when the corpus gate is
wanted again, and the checks are then run as before, in the order `ITERATE.md`
§0.1 gives.

## 6. Using the machine, not just maintaining it

A round should end with the GLM doing something it could not do before, or
with a measurement showing that it cannot yet. Both are answers:

```bash
python3 src/GLM.py -q "address of golay"
python3 src/GLM.py -q "report lean"
PYTHONPATH=src python3 -m glm_universal.corpus --ask "what bears on the Leech lattice?"
PYTHONPATH=src python3 -m glm_universal.tools --help
```
