# Project directives


## Tier 0 — the coarse read

**Question.** What standing rules does work in this repository follow, and what enforces each?

**Verdict.** A digest addresses integrity, never meaning.

**Deciding figure.** 201 of the package's 203 non-test modules contain no float site at all.

**Recomputed by.** `glm_universal.reasoning.directives.directives_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

## The directive — read this before starting a round

**Build the geometric language machine, and measure it by what it can do.**
The work is the machine: what it can do, and how much material it can do it
on. Two questions, in this order:

1. **Capability.** Does the machine now *derive*, *address* or *refuse*
   something it could not before (D15,
   [`CAPABILITY_ASSESSMENT.md`](CAPABILITY_ASSESSMENT.md))? The three are
   defined in *The target* below, and a round assigns each result to one.
2. **Scope.** Does it reach material it did not reach before — another kind
   of question, text, number, program or layer — while it still holds what it
   held? A gain that costs an old answer is not a gain, and a gain that holds
   only on the material already read is not scope.

A round that moves neither cleans up, and its record says so in those words.

**Exact, or declared and flagged.** Every path that feeds a result is exact:
integers, `Fraction`, `F_2` arithmetic, and the certified rational enclosures
of the real numbers (D7, D18). No float-like operation runs on such a path:
no `float`, no `decimal`, no real-valued `math` call, no rounded logarithm,
and no tolerance standing in for an equality. Where a study cannot be run
without one, three things happen and all three are required: the site is
declared in the D9 inventory; the experiment runs anyway (D11); and the flag
travels with the result — the answer says which step used the operation, and
what that step would have cost without it. *Safe* has one meaning here: the
flagged site changes no result the machine reports, and a test beside it says
so. *Safe* never means that it usually agrees.

**The repository is the machine's structure.** This tree is not a diary of
how the machine was built. It is the machine (`src/`), the knowledge it holds
(`studies/`), what came in through the intake (`source_material/`), the record
of what is closed (`archive/`) and the documents that describe the machine now
(the root) — five faces, one place each
([`GLM_REPOSITORY_MAP.md`](GLM_REPOSITORY_MAP.md)). A new file has a face
before it has a name, and `python3 -m glm_universal.tools layout` names any
top-level entry that has none.

## Positioning — read this before starting a round

*This is the only place the positioning is stated. Every other document points
here rather than repeating it, so there is one sentence to change if it ever
changes.*

### The claim

**We are not claiming that the lattice generates the universe.** The claim is
narrower, and it is testable: there is an *exact* substrate — the Golay code,
the Leech lattice, and the arithmetic on them, integer and `Fraction` exact
throughout (D7) — and reality maps onto it with unusual fidelity.

"Unusual fidelity" is a measurement, not an adjective. Wherever this repository
asserts it, there is a control beside it — a digest, a reshuffle, a chance
baseline — and the assertion stands only by the margin over that control. Where
the margin is not there, the study says so; nine of the retrieved results are
negative results, kept because a refuted claim is a result.

### What the GLM is

The **Geometric Language Machine (GLM)** is the experimental implementation of
that mapping. It exists to answer four questions, and each one is a question
about what the machine can be made to do rather than about what the substrate
is:

1. Can language, mathematics and program text be mapped onto the Leech lattice,
   using the Golay code and the other systems developed here?
2. Can the GLM *reason* with the information that mapping gives it?
3. Can it be generative — work with what it holds, rather than only recall it?
4. Can it solve problems and produce results that are real, accurate and
   checkable?

Every one of those is answerable by running something.
[`CAPABILITY_ASSESSMENT.md`](CAPABILITY_ASSESSMENT.md) is where the current
answers live, and each is a probe that either holds or breaks.

### Layers, and why an absence is not a refutation

Some of what the substrate holds is hidden by the layer it is read at. Every
carrier here is a **projection at a stated resolution** — the 24-bit word, the
syndrome, the MOG cell, the Leech point, the shell — so a correspondence that
is invisible at one layer can be exact one layer up.

The working consequence: **check a claim from several layers and resolutions
before calling it absent.** An absence at one resolution is a statement about
that resolution, not about the substrate.

Two studies measure exactly what each step down discards, so that this is a
measurement rather than an excuse:

* [`studies/COMBINER_STUDY.md`](studies/COMBINER_STUDY.md) — what XOR loses
  (uniformly `2²⁴`-to-one, which is the pigeonhole bound for *any* combiner of
  that output width), and what a wider output buys back.
* [`studies/INFORMATION_LOSS_STUDY.md`](studies/INFORMATION_LOSS_STUDY.md) —
  what each layer of the stack cannot see, listed pair by pair rather than
  asserted.

### What follows from this in practice

* A result is stated at the layer it was measured at, and the layer is named.
* A negative result is recorded, not discarded; it is the cheapest thing this
  project produces and the most easily lost.
* No claim of correspondence is made without the control it was measured
  against.
* The substrate stays exact: integers and `Fraction`, no floats (D7).

## The target — what a round is for

The standing target has two halves, and *The directive* above names them: the
machine's **capability** — does it make the system *derive*, *address* or
*refuse* better than it did? — and its **scope** — does it do that on more
material? Both are measured under a perturbation declared before the
measurement.

* **Derive** — produce an answer no register holds. This is the scarce one.
* **Address** — recover an answer from the geometry when the query is not the
  stored key. This is where most of the measured gain has been, and calling it
  reasoning without the qualifier would be overclaiming.
* **Refuse** — withhold an answer that would have been wrong, at a counted
  cost in answers given up.
* **Scope** — reach material the machine did not reach: a new kind of
  question, input, unit, program or layer, with every old answer held. Scope
  multiplies the three rather than joining them: the same answer over more
  material is worth more, and an answer lost while the material grew is a
  cost the round reports. D15 still assigns each result to one of the three.

[`studies/BLOCKERS_STUDY.md`](studies/BLOCKERS_STUDY.md) §1 separates the three
mechanically — table lookup, geometric addressing, derivation — and assigns
every measured result of a round to exactly one of them; D15 makes that
assignment a condition of closing the round. A round that moves none of the
three is a round that cleaned up, and its record says so in those words.

**Price an instrument before building it.** A round is allowed to spend
itself measuring what a capability *would* be worth, and that is often the
better spend: [`studies/PROBE_ORACLE_STUDY.md`](studies/PROBE_ORACLE_STUDY.md)
priced two of them against each other in an afternoon — a parser at four
questions of twenty, a surface onto what the registers already hold at ten —
and in doing so showed that the expensive one was the smaller prize. When a
priced instrument is `table` rather than `derive` or `address`, the round that
builds it says so under this heading rather than claiming the target.

## How to work in this repository

**The operating manual is [`ITERATE.md`](ITERATE.md)**: how to pick the work
up, the three gates and which to run when, where a finding is written down,
and what to do when a check fails. Read it once; it is short, and it is what
keeps a round from re-running the whole tree.

**Commit and push after each completed step, not once at the end.** A step is
anything that leaves the tree in a working state — one document reconciled,
one test added, one lemma proved. Never leave a session's work sitting
uncommitted: a commit is cheap, and an interrupted session that has been
committing as it goes hands over something that runs. This is the practical
face of D1 below, and the same block heads [`STATUS.md`](STATUS.md).

**Keep the paper current, every run.**
[`studies/GLM_ACADEMIC_PAPER.md`](studies/GLM_ACADEMIC_PAPER.md) is the record
of the GLM as a whole, and the owner's standing instruction (Phase 119) is that
it is brought up to date in every development run: a subsection for what the
round built, and the synthesis (Part VII) and the appendices brought level with
it. It is on the close checklist of [`ITERATE.md`](ITERATE.md) §4.1.

---

**Standing rules for anyone — person or machine — working on this repository.**

These are not style preferences. There are <!--figure:directive-count-->24<!--/figure-->
of them, and each one exists because ignoring it has cost
this project time or fidelity; each one names the **instrument** that
enforces it, so that a directive can be checked rather than remembered.
`glm_universal/reasoning/directives.py` parses this file, and
`report directives` prints the table with each instrument's current verdict;
`tests/test_project_directives.py` fails if a directive loses its instrument or
if this file and the module disagree.

| id | rule, in one line | instrument |
| --- | --- | --- |
| D1 | Save progress to the documents *during* the session, not at the end. | `report directives`, the change log in `glm_universal/README.md` |
| D2 | Prefer the raw computation to fighting for a shortcut. | `report pipeline`, `glm_universal.signoff` |
| D3 | A digest addresses integrity, never meaning. | `report lean`, `glm_universal.reasoning.lean_address` |
| D4 | Reuse a result only against a recorded digest of everything it depended on. | `glm_universal.signoff` |
| D5 | A study is not finished until it is implemented, wired, tested, formalised and verified. | `report pipeline` |
| D6 | Every figure a document quotes is generated by the code that reports it. | `glm_universal.figures`, `tests/test_figures.py` |
| D7 | No floats. Exact integers and `Fraction` everywhere. | `glm_universal.reasoning.exactness`, `tests/test_exactness.py` |
| D8 | Where a Lean file and a Python module disagree, the Lean file is the specification. | `src/lean/RequestProject/GLM/README.md` |
| D9 | An operation that is not the substrate's own is used only where it is warranted, and every such site is declared. | `glm_universal.reasoning.exactness`, `glm_universal.reasoning.combiner`, `tests/test_exactness.py` |
| D10 | A document is data: classified by rule, generated where it can be, addressed, and checked. | `glm_universal.corpus`, `tests/test_corpus.py` |
| D11 | A forbidden operation never cancels an experiment: run it, declare the site, and carry the cost. | `glm_universal.reasoning.exactness`, `glm_universal.reasoning.combiner`, `tests/test_exactness.py` |
| D12 | A layer ships with its refinement check: declared edges verified, declared non-edges witnessed. | `glm_universal.reasoning.cumulativity`, `tests/test_cumulativity.py` |
| D13 | An escalated re-reading is declared before it is taken, and it is costed. | `glm_universal.runtime.escalation_loop`, `glm_universal.reasoning.query_escalation`, `glm_universal.reasoning.review_sweep`, `tests/test_query_escalation.py`, `tests/test_review_sweep.py` |
| D14 | Something not yet relied on lives in the sandbox, with a computed promotion checklist. | `glm_universal.sandbox.planner`, `tests/test_sandbox_planner.py` |
| D15 | A round says which of derivation, addressing and refusal it moved, or that it moved none. | `glm_universal.reasoning.blockers`, `CAPABILITY_ASSESSMENT.md`, `report capabilities` |
| D16 | Run the cheapest gate that could fail; sign off only what moved. | `glm_universal.signoff`, `glm_universal.corpus.cost`, `ITERATE.md` |
| D17 | Date every file a round creates or alters, in the file itself. | `glm_universal.corpus.dates`, `tests/test_dates.py`, `ITERATE.md` |
| D18 | Wobble, don't store: an irrational or infinite quantity is never stored as a constant beyond the certified enclosure that computes it. | `glm_universal.reasoning.wobble_registry`, `tests/test_directives_new.py` |
| D19 | Reversibility is declared: every operation is tagged bijective/has_inverse/forward_only/declared_lossy, and inverses ship with their operations. | `glm_universal.reasoning.reversibility`, `tests/test_directives_new.py` |
| D20 | Generate-don't-store: a stored file may be read at runtime only if a regenerator for it is registered, and the regenerator's output matches the stored digest. | `glm_universal.reasoning.generate_not_store`, `tests/test_directives_new.py` |
| D21 | Every fundamental constant, shared path and pinned value is defined once, in `glm_universal.constants`, and imported from there. | `glm_universal.constants`, `tests/test_constants.py` |
| D23 | An item is read folder by folder: a round names the most developed system in one folder, runs it here, and makes it work with the GLM or sets it aside with evidence; the item's study carries a register of every folder and its verdict. | `tests/test_item_depth.py` |
| D24 | Build toward the derive faculty: one stated aim scores every round by whether it moved derivation, reach, or neither, and says so. | `glm_universal.reasoning.derive_dashboard`, `glm_universal.reasoning.derive_rule`, `glm_universal.reasoning.derive_tasks`, `glm_universal.reasoning.derive_facade`, `tests/test_derive_dashboard.py`, `tests/test_derive_rule.py`, `tests/test_derive_tasks.py`, `tests/test_derive_facade.py`, `studies/GLM_PATCH_REVIEW.md` |
| D22 | New material enters through `source_material/ToDo/` and is absorbed only through the intake gates: a study pair in step, tests passing against the current code, Lean written, Lean verified by the owner's passing build record (the named files and everything they import), a measured gain accepted against the study's declared criterion; code waits in the item's `staged/` until then, or, by the owner's decision, is installed marked provisional; the item is filed in `source_material/done/`. | `glm_universal.intake`, `tests/test_intake.py`, `source_material/README.md` |

---

## The round, end to end

The whole loop, in one place. [`ITERATE.md`](ITERATE.md) is the long form of
it; nothing below replaces reading that once.

1. **Orient.** This section and the target above; [`STATUS.md`](STATUS.md) §1
   for where the work stands and §2 for the To-Do list, sharpest first;
   [`DIGEST.md`](DIGEST.md) to find the two or three studies that bear on the
   one you take. `tools brief` reads all of it in one command. The standing
   checks are held (the owner's decision, 12 December 2026), so the tree is
   not confirmed with `corpus --check` and `signoff --verify`; `brief` prints
   the hold where it used to print the gate.
2. **Take a To-Do line from `STATUS.md` §2, or say in the record why not.** A round aimed
   at nothing on that list is a round that will be hard to judge against the
   target.
3. **Declare before you measure.** The ladder, the controls, the pass mark and
   the perturbation are written down *before* the measurement, not after
   (D13). A result that was not declared in advance is evidence, not a finding.
4. **Check the change, not the tree** (D16). Make the edits in one batch,
   then run the test file you touched. While the hold stands no gate runs;
   a round that needs one asks the owner first (AGENTS.md §0).
5. **Record it where it belongs** (D1, D15): the finding and its controls in a
   `studies/*_STUDY.md`; what the system *is* now in [`SYSTEM.md`](SYSTEM.md);
   what is open in the To-Do list of [`STATUS.md`](STATUS.md); the round itself as a phase in
   [`MASTER_PLAN.md`](MASTER_PLAN.md); anything proved rather than measured in
   `src/lean/RequestProject/GLM/`, the one copy of the Lean
   development. Name which faculty moved, or that none did.
6. **Close** by dating every file the round created or altered (D17) and
   committing. While the hold stands the close runs no `corpus --refresh`, no
   `corpus --check` and no `signoff --close`: they print `held:` and stop, the
   round record names them as deferred, and the tree is not claimed current.
   When the owner releases them, the close is the three commands in that
   order; `--close` asks the release question but pays only for what moved,
   and a from-scratch `--release` is for a change to the sign-off rule itself.

**What a round is judged on**, again, because it is the only thing that
matters: did the system *derive*, *address* or *refuse* better than it did,
on the material it held or on more?
Everything else — a faster gate, a tidier document, a cache that stops going
stale — is maintenance, and maintenance is worth doing precisely because it
buys the time the next round spends on the target. It is never reported as
progress against it.

## How the rest of this file is arranged

Each rule below states itself in one paragraph and names the instrument that
enforces it. The argument it was written with — what ignoring it cost, and the
examples that were current when it was learned — is kept in
[`archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md`](archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md),
which is a record of a round rather than a statement of the rules: its figures
are frozen where they were measured and are not reconciled.

---

## D1 — Save progress to the documents during the session

**The rule.** Write the finding into the document *when it is measured*, not
when the work is finished. A session can end at any moment — a timeout, a lost
workspace, a full context — and whatever is only in a scratch buffer or a
half-finished thought is lost completely, while whatever reached
`STATUS.md`, `MASTER_PLAN.md`, a study document or a README survives and the
next session starts from it instead of from rediscovery.

**Checked by** `report directives`, the change log in `glm_universal/README.md`. The argument this rule was written with —
what it cost to learn, and the examples current at the time — is `D1`
in [`archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md`](archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md).

---

## D2 — Prefer the raw computation to fighting for a shortcut

**The rule.** When a computation is merely long, run it. Reach for a shortcut
only when the shortcut is *cheaper to build and run than the computation it
avoids*, and record what it cost either way.

**Checked by** `report pipeline`, `glm_universal.signoff`. The argument this rule was written with —
what it cost to learn, and the examples current at the time — is `D2`
in [`archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md`](archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md).

---

## D3 — A digest addresses integrity, never meaning

**The rule.** SHA-256 answers exactly one question: *are these the same
bytes I checked before?* It must never be used to encode, address or index
anything whose *content* is supposed to matter. Anything that must mean
something is encoded from real, recoverable information about its subject.

**Checked by** `report lean`, `glm_universal.reasoning.lean_address`. The argument this rule was written with —
what it cost to learn, and the examples current at the time — is `D3`
in [`archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md`](archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md).

---

## D4 — Reuse a result only against a recorded digest

**The rule.** A previous result may be reused if and only if a digest of
*everything it depended on* is recorded and still matches. Otherwise recompute.
"It is probably still fine" is not a verification and is not permitted as one.

**Checked by** `glm_universal.signoff`. The argument this rule was written with —
what it cost to learn, and the examples current at the time — is `D4`
in [`archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md`](archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md).

---

## D5 — Study, test, implement, wire, formalise, verify

**The rule.** A study is not finished when it is written. It is finished when
every claim in it has passed through six stages, and the stage a study has
reached is *computed from the tree*, not asserted in prose.

**Checked by** `report pipeline`. The argument this rule was written with —
what it cost to learn, and the examples current at the time — is `D5`
in [`archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md`](archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md).

---

## D6 — Figures are generated

Any count quoted in any document — tests, modules, report subjects,
declarations, carriers — is produced by `python -m glm_universal.figures
--write` and checked by `tests/test_figures.py`, which also holds a list of
superseded phrases so a retired number cannot silently return. Do not type a
figure into a document by hand; add it to `figures.py` and quote what it
computes.

**And the converse, as of Phase 57.** A registered figure key is recomputed on
every release, so a key no document quotes is work the machine does for no
reader. Every key of the inline-figure registry must therefore be quoted by at
least one document, or retired from the registry;
`tests/test_figures.py::TestEveryRegisteredFigureIsQuoted` fails when one is
neither. The two halves together make the registry and the documents a single
surface: nothing quoted is typed, and nothing computed is unread.

**Checked by** `glm_universal.figures`, `tests/test_figures.py`. The argument this rule was written with —
what it cost to learn, and the examples current at the time — is `D6`
in [`archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md`](archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md).

---

## D7 — No floats

**The rule.** The package constructs no floating-point number anywhere: `int`,
`fractions.Fraction`, and exact `F_2` arithmetic only. Comparisons that would
be a tolerance elsewhere are exact here, and quantities that would be a
logarithm elsewhere are integer bit counts. If a computation seems to need a
float, it needs a different formulation.

**Where it stands.** 201 of the package's 203 non-test modules contain no float
site at all. Two contain one. The first is `capabilities/probes.py`, whose
`carrier_rejects_floats` probe hands `0.5` and `2.0` to four entry points of
the substrate and requires each to raise `TypeError`: the floats are the
adversarial input, and the result of the probe is that none of them was
accepted. That probe is also the run-time half of the rule, since a static scan
can only show that no float is *written*. The second is
`reasoning/now_float_control.py`, which runs the delta-sigma loop in floating
point beside the exact one in order to settle a supplied study's claim that a
float substrate cannot hold the accumulator: the float is the thing under test,
nothing the system computes with imports the module, and
[`studies/NOW_RECEIPT_STUDY.md`](studies/NOW_RECEIPT_STUDY.md) §5 is what it
found.

**Checked by** `glm_universal.reasoning.exactness`, `tests/test_exactness.py`. The argument this rule was written with —
what it cost to learn, and the examples current at the time — is `D7`
in [`archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md`](archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md).

---

## D8 — The Lean file is the specification

Where `RequestProject/GLM/*.lean` and a Python module state the same thing and
disagree, the Lean file is right and the Python is a bug. The Lean development
is deliberately stated more generally than the code it specifies — for an
arbitrary code with the right weights, an arbitrary quantiser with a covering
bound — so that the Python may supply the particular instance and inherit the
theorem.

**Checked by** `src/lean/RequestProject/GLM/README.md`. The argument this rule was written with —
what it cost to learn, and the examples current at the time — is `D8`
in [`archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md`](archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md).

---

## D9 — Only warranted operations, and an inventory of each

**The rule.** An operation that is not the substrate's own arithmetic — a
cryptographic digest, a XOR used as anything but the code's group law, a float,
an arbitrary function or fitted constant — is used **only where it is
warranted**, and every site where it is used is **declared in an inventory that
the suite checks against the tree**. A rule of this kind is worthless as a
memory and useful only as an instrument: what stops the next module from
hashing a meaning is not that someone remembers the rule, it is that the
inventory fails.

**Checked by** `glm_universal.reasoning.exactness`, `glm_universal.reasoning.combiner`, `tests/test_exactness.py`. The argument this rule was written with —
what it cost to learn, and the examples current at the time — is `D9`
in [`archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md`](archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md).

---

## D10 — A document is data

**The rule.** The prose of this project is held the way the substrate holds
data, and not by memory. A document is **classified by rule** — archive
membership is decided by the path and nothing else, never by judgement; it is
**generated** wherever it can be, so `DIGEST.md` and every in-document
`<!-- generated: ... -->` block is emitted from the measurement it reports
rather than typed; it is **addressed**, so a question returns a shortlist that
is complete up to a stated radius and an empty shortlist is a proof of absence;
and it is **checked**, so drift fails a run instead of misleading a reader.

**Checked by** `glm_universal.corpus`, `tests/test_corpus.py`. The argument this rule was written with —
what it cost to learn, and the examples current at the time — is `D10`
in [`archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md`](archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md).

---

## D11 — A forbidden operation never cancels an experiment

**The rule.** The operations this repository avoids — a cryptographic digest
used for anything but integrity, a call to a random source, a stored table
standing in for a computation, a lossy XOR, a float, a truncation or a
rounding — are avoided **wherever it is possible to avoid them**, which is
almost everywhere. Where an experiment genuinely cannot be run without one,
the experiment is still run. It is not dropped, and the round is not
abandoned: the site is declared in the inventory of D9, the study says in
words which step needed it and what the step would have cost without it, and
the finding is reported with that dependence attached.

**Checked by** `glm_universal.reasoning.exactness`, `glm_universal.reasoning.combiner`, `tests/test_exactness.py`. The argument this rule was written with —
what it cost to learn, and the examples current at the time — is `D11`
in [`archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md`](archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md).

---

## D12 — A layer ships with its refinement check

**The rule.** A new layer, rung or perspective ships only if it arrives with
the machine-checked statement that it **refines** the layer below it: every
pair of carriers the lower reading separates is separated by the higher one, on
a declared probe set. A layer family also declares its **non**-edges — the
pairs of rungs where refinement is *not* claimed — and each of those must come
with a witnessing pair, because "B does not refine A" is a claim too, and an
unwitnessed claim is not a declaration but an excuse. Cumulativity is a
property, not an intention: a layer without its check does not ship.

**Checked by** `glm_universal.reasoning.cumulativity`, `tests/test_cumulativity.py`. The argument this rule was written with —
what it cost to learn, and the examples current at the time — is `D12`
in [`archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md`](archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md).

---

## D13 — An escalated re-reading is declared before it is taken, and it is costed

**The rule.** Re-reading a refusal, a stall or a negative result at a finer
layer is legitimate, and it is the project's most productive move. It is
legitimate **only** under three conditions, all of which precede the
measurement: the ladder of rungs is declared in advance and is finite; every
cell actually tried is counted and reported, including the ones that failed;
and the original refusal or negative stays on the record beside whatever the
escalated reading returns. An escalated answer is reported as more expensive
than a direct one, and a refusal carries the layer it was refused at.

**Checked by** `glm_universal.runtime.escalation_loop`, `glm_universal.reasoning.query_escalation`, `glm_universal.reasoning.review_sweep`, `tests/test_query_escalation.py`, `tests/test_review_sweep.py`. The argument this rule was written with —
what it cost to learn, and the examples current at the time — is `D13`
in [`archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md`](archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md).

---

## D14 — Not yet relied on means the sandbox, with a computed promotion checklist

**The rule.** Work that is worth running and not yet worth relying on goes in
`glm_universal/sandbox/`, and nothing the system computes with may import from
there. Each sandbox module carries a **promotion checklist** whose lines are
measured on every call rather than asserted in prose, and it leaves the sandbox
when every line is true — not when it looks promising.

**Checked by** `glm_universal.sandbox.planner`, `tests/test_sandbox_planner.py`. The argument this rule was written with —
what it cost to learn, and the examples current at the time — is `D14`
in [`archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md`](archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md).

---

## D15 — A round names which faculty it moved

**The rule.** Every round states, in its record, which of the three faculties
it moved — **derivation**, **geometric addressing** or **refusal** — and
assigns each measured result of the round to exactly one of them. A round that
moved none says so in those words: "this round cleaned up".

**Checked by** `glm_universal.reasoning.blockers`, `CAPABILITY_ASSESSMENT.md`, `report capabilities`. The argument this rule was written with —
what it cost to learn, and the examples current at the time — is `D15`
in [`archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md`](archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md).

---

## D16 — Run the cheapest gate that could fail

**The rule.** Work against the cheapest check that could fail on what was just
changed, and let the sign-off ledger decide what to re-run. Three gates, in
[`ITERATE.md`](ITERATE.md) §2: the document check after prose, the changed-unit
run after code or Lean, and `signoff --close` once, at the close of the round
-- the release question, answered incrementally.
Never re-run a unit whose closure has not moved, and never skip one whose
closure has.

**Held since 12 December 2026, by the owner's decision.** The three gates cost
the round and did not move the work, so they are halted: `corpus --check`,
`--refresh`, `--write`, `--remeasure`, the cache census, the pinned takes and
the sign-off commands that run a unit all print `held:` and stop with exit 3
until `corpus --unlock` is run on the owner's words. A round checks the file it
touched and asks before it runs a gate ([`AGENTS.md`](AGENTS.md) §0,
[`ITERATE.md`](ITERATE.md) §0.7). The rule above is what the gates are for, and
it returns with them.

**Checked by** `glm_universal.signoff`, `glm_universal.corpus.cost`, `ITERATE.md`. The argument this rule was written with —
what it cost to learn, and the examples current at the time — is `D16`
in [`archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md`](archive/PROJECT_DIRECTIVES_RATIONALE_ARCHIVE.md).

---

## D17 — Date every file a round creates or alters

**The rule.** Every file a round creates carries `Created <day Month year>` in
the file itself, and every file it alters carries `Last altered <day Month
year>`, with a short note of what changed where it helps the next reader. A
study also says when its marks were pre-registered and when they were
measured. The date lives in the file, not only in the commit history, because
the repository travels as an upload and the history does not always travel
with it. The owner's instruction of 18 October 2026; generated documents,
stored measurements and everything under `source_material/` are exempt (the
supplied material stays as supplied).

**Checked by** `glm_universal.corpus.dates`, `tests/test_dates.py`, `ITERATE.md`.
`python3 -m glm_universal.tools dates` lists every stamp and fails on a stamp
that is not a date, lies after today, or says a file was altered before it was
made. *Restored to the number D17 on 31 October 2026:* the reorganisation had
reused D17–D19 for the three rules below while every record still cited the
date rule as D17 (owner's decision of 30 October 2026).

---

## D18 — Wobble, don't store

**The rule.** An irrational or infinite quantity — `π`, `e`, `√2`, the carrier
regime's `Y = 1/(π + 2/π)` — is never written down as a constant beyond the
certified enclosure that computes it. The quantity is *generated* on demand by
a registered source (a series, a continued fraction, a Delta-Sigma stream)
that returns exact rational bounds at the precision asked for, and anything
that reads it reads the enclosure, never a typed-in decimal. "The outside is
the whole number, the inside is the infinite": the stored thing is the
process, not a truncation of its output.

**Checked by** `glm_universal.reasoning.wobble_registry`, `tests/test_directives_new.py`.
*Numbered D17 in the reorganisation of 29 October 2026; renumbered D18 on 31
October 2026.*

---

## D19 — Reversibility is declared

**The rule.** Every operation the machine performs on a carrier is tagged with
what it loses: *bijective*, *has_inverse* (the inverse ships beside it and is
tested to undo it), *forward_only* (no inverse exists, and the reason is
stated), or *declared_lossy* (it discards information on purpose, and the
loss is measured). An operation without a tag is a defect, because an answer
that passed through an undeclared lossy step cannot say what it no longer
knows.

**Checked by** `glm_universal.reasoning.reversibility`, `tests/test_directives_new.py`.
*Numbered D18 in the reorganisation of 29 October 2026; renumbered D19 on 31
October 2026.*

---

## D20 — Generate, don't store

**The rule.** A stored file may be read at runtime only if a regenerator for it
is registered and the regenerator's output matches the stored digest. A cache
is allowed — some measurements take minutes — but it is a cache of something
the repository can recompute, never a source of truth in its own right; a
file that nothing can regenerate is either promoted to a declared input (and
said to be one) or removed.

**Checked by** `glm_universal.reasoning.generate_not_store`, `tests/test_directives_new.py`.
*Numbered D19 in the reorganisation of 29 October 2026; renumbered D20 on 31
October 2026.*

---

## D21 — One source of constants

**The rule.** Every fundamental constant (the carrier dimension, the Golay and
Leech parameters, the carrier regime values), every shared path (the Lean
tree, the studies, the input folder, the wheels package) and every pinned
value the tests rely on is defined exactly once, in
[`src/glm_universal/constants.py`](src/glm_universal/constants.py), and every
other module imports it from there. A value typed in a second place is a
defect even when it agrees today, because the day it stops agreeing nothing
notices. Changing a constant changes `constants_digest()`, which every
sign-off closure includes, so a constant cannot move without every check that
depends on it being re-run. The owner's instruction of 30 October 2026
(`STATUS.md` item 0); [`ITERATE.md`](ITERATE.md) §0.2 says how to add one.

**Checked by** `glm_universal.constants`, `tests/test_constants.py`.

---

## D22 — New material comes in through the intake

**The rule.** Everything the owner supplies — a full study such as
`cent_compiler_v12`, a rough concept note, code, data, Lean — is put in
`source_material/ToDo/` and recorded in `source_material/INTAKE.yaml`. It
then moves through declared stages: *received*, *triaged*, *study drafted*
(a `studies/*_STUDY.md` with a Tier-0 block and its `.yaml` manifest, valid
and stating the same question, verdict and deciding figure), *tested* (each
named test's last result a pass, taken against the code as it now stands),
*Lean written*
(its claims stated in `src/lean/`, imported by `AxiomAuditAll.lean`, and the
static check `python3 -m glm_universal.lean_check` passes — a preliminary
gate, not a build), *Lean verified* (the owner's `scripts/rebuild_lean.sh`
has run `lake build` with the axiom audit and the `sorry` scan, all passing,
and its build record `scripts/logs/lean_build_evidence.json` matches the
item's Lean files *and every file they import*, byte for byte, under the
same toolchain and Mathlib pins), *measured* (does it make the GLM derive,
address or refuse better? — a finished, closed study, and a recorded
acceptance decision against the study's own declared criterion and met
marks), and *absorbed* (installed into the package — a
wheel into `src/glm_universal/wheels/`, the one wheels folder). Promotion to
*Lean verified* or any later stage re-reads the build record at that moment;
a Lean file changed since is no longer verified. Every promotion likewise
accepts only test passes taken against the code as it now stands (each
result carries the fingerprint of the code it ran against), and absorption
runs every named test again before it installs anything. Code prepared for the
package before then waits in the item's own `staged/` folder: its tests run
against it in a scratch view of the package (`staged:` tests), nothing in the
package imports it, and only absorption installs it (`intake advance <id>
absorbed`, or `intake absorb-staged <id>` for the staged parts of an item
whose other parts stay open). **Provisional install, by the owner's
decision only.** Where the owner decides that tested, measured code should
serve before its build (as on 31 October 2026 for the two wheel items: "keep
them in the wheels folder now, clearly marked provisional until my Lean build
log confirms them"), `intake provisional <id> --decision "..."` installs the
staged parts into the package and records them `provisional`: the decision is
quoted in the ledger, the item is listed in the register
`src/glm_universal/wheels/_data/provisional.json`, the item stays at its stage
(no promotion is implied), and every answer resting on the code carries a
`provisional:` note. Absorption on a matching build record confirms the parts
and removes the register entry; until then the code is relied on only as
marked. An item that does not help is *closed* with
its reason, which is a result too. Either way the item is then filed in
`source_material/done/`. Nothing supplied is relied on before it has passed
its gates, and the supplied files themselves stay as supplied (they are
filed, not edited, except where the owner asked for a fix in place). The
owner's instruction of 31 October 2026.

**Before the build record.** Items recorded *absorbed* before this rule had a
build record (21 in the ledger, each with a `lean_build` entry saying so)
were absorbed by earlier rounds whose Lean was built then; the reorganised
tree has not been rebuilt since, so they are not yet re-verified against a
record. The first passing `scripts/rebuild_lean.sh` writes one, and
`intake check` then warns wherever an absorbed item's Lean file no longer
matches it. Acceptance decisions were first recorded the same day; the 21
earlier absorptions carry `legacy_absorption` in place of one, which the
ledger check accepts only for a finished record in `done/` and no promotion
accepts. The two wheel items of this repository check (`glm_wheels_bundle`,
and the 15 cent wheels of `cent_compiler_v12`) are held at *Lean written*
with their acceptance recorded, their wheels installed provisionally by the
owner's decision, waiting for that build to confirm them.

**Checked by** `glm_universal.intake`, `tests/test_intake.py`, `source_material/README.md`.
`python3 -m glm_universal.intake status` shows every item and its stage, and
`python3 -m glm_universal.intake check` fails when the ledger and the folders
disagree, a stage is claimed without its evidence, a staged file would
overwrite a different file in the package, or the provisional register and
the ledger disagree (a provisional part in `done/`, a register entry with no
provisional part, a provisional module missing from the package).

*Last altered 13 December 2026 (Phase 233: *The directive* stated above
Positioning — capability and scope, exact arithmetic with declared and flagged
sites, and the repository as five faces; *The target* extended with scope).*

*Last altered 12 December 2026 (the owner's hold: D16 and the round's steps 1,
4 and 6 say the standing checks are halted until the owner releases them).*

*Last altered 31 October 2026: Lean written / Lean verified split, the build
record gate, staged code; the synchronised manifest, current test results and
the acceptance decision; the provisional install by the owner's decision.*

## D23 — An item is read to its depth, not at its top level

**The rule.** A supplied item is read folder by folder, one folder at a time.
For each folder the round names what it holds, takes the most developed system
in it, runs that system here, and then either makes it work with the GLM or
sets it aside with the evidence that says why. A folder is never dismissed
from its name, its README, or its top-level files.

**Why the rule exists.** Two rounds read the top-level files of
`spatial_arithmetic_study` and called the item measured. The unit held a
working calculator, found in its third round (§12), and a closed-form theorem
with a 124,251-case census, found in its fourth (§14). Both sat in folders an
earlier round had named and passed over. Each missed folder costs a later
round, and the later round pays for the first one's shortcut.

**How it is held.** The item's study carries a register, in a section headed
*The folders, one at a time*: one row per folder, what it holds, and its
verdict -- `taken`, `named` (the study mentions it and does not read it),
`unread` (the study does not mention it), `no code` (documents, data, figures),
`not taken yet`, or `moved out` with where it went. `tests/test_item_depth.py`
and `tools item-depth` read the folder list from the disk for every item with
folders, and fail when a folder has no row, when a name the item no longer
holds does not say that it moved, or when an item at `measured` or later
carries an `unread` folder. Before that stage an `unread` folder is allowed and
counted, so the open work is a number and not a feeling.

**What a verdict must carry.** `not taken yet` names the round that will take
it and what the folder holds; `no code` names what was read instead; `moved
out` names the owner's instruction and the new path. "Out of scope" alone is
not a verdict.

**Checked by** `tests/test_item_depth.py` and
`studies/SPATIAL_ARITHMETIC_STUDY.md` §13. The owner's instruction, 13
December 2026: an item is investigated properly, not looked at and pushed to
one side.

*Last altered 13 December 2026 (D23: an item is read folder by folder).*

## D24 — Build toward the derive faculty

**The rule.** Every round is directed by one aim: grow `derive`, widen `reach`,
never `confident-wrong`. The aim, its two headline metrics, its guardrails and
its definition of done are stated once, in [`AIM.md`](AIM.md). The instrument
that prints where the machine stands is
`PYTHONPATH=src python3 -m glm_universal.reasoning.derive_dashboard`. A round
reads the aim before it starts and the instrument before it closes.

1. **Score the round by what it moved.** Assign every measured result to
   `derive`, `addressed` or `table` by its mechanism -- the ledger of
   :mod:`glm_universal.reasoning.blockers` -- and record whether the round moved
   the derived count, the language reach, or neither. A round that moves
   neither is a **cleanup round**, and says so in those words.
2. **Order work by leverage.** A cheap derivation that composes facts the tree
   already holds outranks a large new register. The route is
   [`BUILD_ORDER.md`](BUILD_ORDER.md), read by leverage and not by size.
3. **Widen reach without untyped guesses.** Coverage counts only where the
   answer rests on a typed plan the solver licenses. A parser that answers more
   by guessing is a regression, not an improvement.
4. **Keep the guardrails.** `confident-wrong` stays at zero; exactness holds
   (D7); constants live in `constants.py` (D21); new material enters through the
   intake (D22).
5. **Make it visible.** The round's record carries the instrument's figures.

**A derive is counted by its check, not by a census.** The rule is implemented,
not stated: :mod:`glm_universal.reasoning.derive_rule` holds each record with its
claim, its exact value, what produced it and a short re-derivation script, and
that script runs in a **fresh interpreter**, in a temporary directory, with no
``PYTHONPATH`` and so no import of this package. A record counts as ``derived``
only when the re-derivation matches to the last digit. A record that disagrees,
whose script fails, or that carries no script is ``refused``, with the reason
named. `tools brief` prints that count on every run. The instrument prints the
round ledger beside a census of the derivation engines the tree already holds,
because that census is larger than the count. The two numbers are printed side
by side and are never subtracted one from the other: the count rises only when a
fresh interpreter re-derives a result and every claim matches, as
[`AIM.md`](AIM.md) guardrail 3 states. Making the ledger equal a census of
"engine present" would make two numbers agree by construction and stop the
ledger measuring anything.

**The planner's thirty tasks are held the same way.**
:mod:`glm_universal.reasoning.derive_tasks` makes one record for each of the
thirty tasks `reasoning.derivation_tasks` declared on 9 December 2026, so the
planner's own marks are not the check on the planner. A solvable task claims a
value -- the planner's own answer, and the record refuses to build when that is
not the task's answer key -- and a fresh interpreter re-derives it from the
task's premises. A control claims a refusal: that one named precondition fails
first. The rule gives three verdicts -- ``derived`` counts, ``held`` is a
refusal the rule could check, ``refused`` is a record it would not accept --
and only the first enters the ledger. The count on 14 December 2026 was six of
thirty as values and twenty-four of twenty-four refusals held, no record
refused; `tests/test_derive_tasks.py` holds it, and the dashboard prints it
beside the census.

**One front door, and one count.** :mod:`glm_universal.reasoning.derive_facade`
puts one question to four routes in the order `BUILD_ORDER.md` #1 names --
`semantic_plan`, `stepwise`, `derivation_planner`, `toolbox` -- and names the
route that answered. The facade counts nothing of its own: each question is
paired with the record `derive_tasks` holds for it and checked by the rule, so
its status **is** the rule's verdict, and one derivation appears once (D21).
Two cases are stricter than the rule, never looser: a route that answers a
different exact value than the re-derivation is a **conflict** and is never a
derive, and an answer with no declared record is **unfolded** and is never a
derive. The count on 14 December 2026 was six values, twenty-four refusals
held, no record refused, no conflict and no unfolded answer over the thirty
questions; `tests/test_derive_facade.py` holds it.

**Why the rule exists.** The tree holds 251 studies and 23 earlier directives,
and before this one no single sentence said what a round is for. Work could tidy
up without moving the one faculty that matters, and no instrument said whether it
had. The aim is one sentence, and this directive is the loop that serves it.

**How it is held.** `tests/test_derive_dashboard.py` holds the instrument's
figures -- the three ledger classes, the exact share, the five census engines,
the probe read the way `blockers` counts it, and the report's own text. A figure
that moves is a change in the machine, so the test names each one.

**Reach is read on the question path.** The probe has thirty-four questions
since 15 December 2026: the original twenty, seven law questions and seven
school-operation questions (like terms, rational quadratic roots, a derivative,
a definite integral, a sine limit, a projectile's height and a photon's
energy), with the pass mark declared before the widened run at 17 of 34 with at
most 1 wrong. The cached figure is the grammar's alone
(`GeometricSession.ask`): 2 correct, 1 wrong, 31 refused, and 31 of 34
paraphrases keeping the verdict. The same thirty-four questions through the
router (`runtime.router.ask_routed`, whose last surface is the typed planner)
score 33 correct, 0 wrong and 1 refusal, and keep the verdict on all 34, taken
live by `derive_dashboard.reach_on_the_question_path` and printed beside the
grammar's figure with the path named (15 December 2026). The seven law
questions are read by the frames surface through the seven planner laws; the
first twenty and the seven school questions go through the typed planner and
the grammar, as before. The gate is read on the question path; the grammar's
figure stays in the record beside it.

*Last altered 15 December 2026 (D24: the probe is widened to thirty-four
questions -- seven school-operation questions added with the pass mark declared
at 17 of 34 before the widened run).*

*Last altered 15 December 2026 (D24: the probe is widened to twenty-six
questions and the pass mark is declared before the widened run).*

*Last altered 14 December 2026 (D24: reach is printed twice, because the figure
the aim quoted was the grammar's, not the path a question takes).*

*Last altered 14 December 2026 (D24: the derive front door is placed, and the
facade's status is the rule's own verdict -- a conflict or an unfolded answer is
never a derive).*

*Last altered 14 December 2026 (D24: the planner's thirty tasks are held by the
same rule, one record apiece, and only a re-derived value counts).*

*Last altered 14 December 2026 (D24: one aim, one instrument, and a round scored
by what it moved; placed from `source_material/ToDo/glm_patch` by the review in
`studies/GLM_PATCH_REVIEW.md`, which also corrects the patch's directive number,
its float and its paraphrase sentence).*

---
