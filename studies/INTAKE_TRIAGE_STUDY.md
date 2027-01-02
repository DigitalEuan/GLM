# The intake triage: what the machine gains, and what a passing test hides

## Tier 0 — the coarse read

**Question.** Of the material the owner has supplied, how much is recorded as something the GLM can do, and how much is only a passing test or a study that has not been measured?

**Verdict.** The stages have held where they ask the machine for something, and triage asks only what an item is about, so 20 open records say nothing about what the item would give the GLM and 4 of 60 records carry a `glm_use`. Passing tests are evidence about an item and not about the machine: the item's script gave the machine nothing it can reach. `glm_gain` asks the question at triage — the capability, where it would be reached, and what would show it.

**Deciding figure.** 20 of the 20 open records carried no `glm_gain` before this round; 4 of 60 records carry a `glm_use`, 6 carry an acceptance decision and 27 carry a measurement; 15 parts of 60 records are still open, against 30 absorbed.

**Recomputed by.** `glm_universal.reasoning.intake_census.intake_census`

*Last altered 10 December 2026 (§8, the sweep: all 20 open records read to a
decision — 13 helps, 6 declined, 1 elsewhere — and `disposition` added to the
ledger, with marks M6 and M7).*

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 28 December 2026 (T12: the tier-0 verdict is quoted in the body, so the stronger tier contract holds).*

**The answer, in short.** The stages have held where they ask the machine for something, and triage asks only what an item is about, so 20 open records say nothing about what the item would give the GLM and 4 of 60 records carry a `glm_use`. Passing tests are evidence about an item and not about the machine: the item's script gave the machine nothing it can reach. `glm_gain` asks the question at triage — the capability, where it would be reached, and what would show it.


*Created 10 December 2026 (the intake-triage round: the owner's reading that ToDo items were being taken in without their contents being used, and the question of what `item:model_sketch/reachability_boundary.py` gave the machine).*

---

## 1. The question, and where it came from

The owner wrote: *"It looks like we are intaking ToDo items without actually
looking at the contents? — we need to actually look at the contents of each
study and how it can be used with the GLM system. Check what has been happening
with intakes and review the process. For example, the recent
`item:model_sketch/reachability_boundary.py` — what capabilities or expanded
scope did that bring to the GLM system?"*

That is a question with a countable answer, so it was counted before it was
answered. The count is
`reasoning.intake_census.intake_census`, which reads the ledger and the triage
gate and runs nothing.

## 2. The population

The ledger holds **60 records** on 10 December 2026: 26 absorbed, 14 closed,
7 triaged, 4 study drafted, 4 tested, 5 Lean written. Of the 60, **49** name a
study, **27** carry a `measured` figure, **6** carry an acceptance decision and
**4** carry a `glm_use` — the command that reached the item through the GLM
and what it showed. Their parts stand at 30 absorbed, 15 closed and 15 open.

The stages were designed to ask the machine for something: *study drafted*
needs a study pair, *tested* needs dated results, *measured* needs a study with
a deciding figure, and *absorbed* needs `glm_use`, which `intake use` writes
only by running the command. Those gates have held. The design is not the
fault.

## 3. The gap, and why a passing test looks like progress

Triage asks for `kind` and `offers`. Both describe the item: what it is, what
it claims. Neither says what the GLM would gain, where the machine would reach
it, or what would show it. So a record can be complete at triage and say
nothing about the machine — and **all 20 open records did** before this round.

Above triage the gates are real, but they are reached late. A round that has
only test results to show sits at *tested* and looks busy; the machine has
gained nothing, and no gate says so. The 4 records with a `glm_use` against the
26 absorbed is the same gap seen from the other end, and 21 of those 26 were
absorbed before the acceptance decision existed (`legacy_absorption`), so
their help was never stated in the form the ledger now asks for.

## 4. The case the owner named

`item:model_sketch/reachability_boundary.py` was recorded as a ledger test
result: it runs, it prints `VERIFIED True`, its own five pre-registered checks
hold, and its four printed lines equal its supplied output. **And it gave the
GLM nothing.** It is still outside the package: no module was installed, no
tool, query kind or report reaches it, no study was written for it, its record
stands at *triaged* before and after, and its Lean file
(`RequestProject/GLM/Boundary.lean`) is not in this tree. The item's script is
still a copy in the supplied folder, and the copy is all there is. What the run bought is
knowledge for the owner and the next round — a claim confirmed — not a
capability of the machine. The same is true of the ten atlas scripts and of
`pirg_lattice`'s application test: their passes are evidence about the item,
not about the GLM.

What the part *would* give, written down now as its `glm_gain`, is a different
thing: an answer with a stated bound and a named refusal, reached as a tool and
as a refusal reason, shown by a question the machine answers with a certificate
where a float answers wrongly. That is a capability, and it is written down
before any of it exists — which is the point of the field.

## 5. The instrument

`glm_gain` (added 10 December 2026) is a record field of three parts:
**gives** — the capability; **reaches** — where the machine would reach it (a
tool, a query kind, a report, a check, a table, a refusal reason);
**shows** — the measurement or marks that would demonstrate it.

* A promotion to *triaged* or beyond is refused while the field is incomplete,
  so an item cannot be taken in without the question answered.
* `intake check` names — as a note, never as a failure — every open record that
  was triaged before the field existed. Those are the 20 this round counted,
  and each needs the sentence before it moves.

## 6. Marks

| Mark | What it asks | Result |
|---|---|---|
| **M1** | the population is counted from the ledger, and the counts add up | met: 60 records, 26 + 14 + 7 + 4 + 4 + 5 = 60 |
| **M2** | the capability evidence is counted and is smaller than the population | met: 4 `glm_use`, 6 acceptance decisions, 27 measurements |
| **M3** | the gap is named, not estimated | met: all 20 open records lacked `glm_gain` |
| **M4** | a record cannot leave triage without the field | met: the triage gate refuses an incomplete `glm_gain` on a promotion |
| **M5** | the case is answered in the record, not in prose alone | met: `hiding_in_floats` carries its `glm_gain`, and the field says the item reaches nothing today |
| **M6** | every open record is read to a decision, not only looked at | met: 20 of 20 carry a `disposition` — 13 helps, 6 declined, 1 elsewhere, 0 covered |
| **M7** | a `helps` decision cannot stand without the gain written down | met: the disposition gate asks for `glm_gain` when the decision is helps |

## 7. What this leaves

Nineteen open records said nothing about what they would give the machine when
this study was written. The next instruction — *read each item, see whether it
can help, absorb it if it can, note it if it is covered or not helpful* — was
taken the same day, and its decision field is `disposition`.

## 8. The sweep of the open records (10 December 2026)

Every one of the 20 open records was read to a decision, and the decision is
in the record with its basis. The counts are `intake_census`'s own:

| decision | records | what it means |
|---|---|---|
| **helps** | 13 | the item has a capability the machine can use; it carries `glm_gain` and goes on towards absorption |
| **declined** | 6 | read and found not to help as it stands, with the reason: a claim its own rule cannot make, a hypothesis its own benchmark unsupported, a grade that is only a popcount, marks missed, tests failing |
| **elsewhere** | 1 | `squares_in_squares`, an active project of its own by the owner's instruction |
| **covered** | 0 | nothing was found already covered by the tree |

The six declined are `HISTORY_RECORDED_NOW_V4_STUDY`, `hidden_memory`,
`erdos_lefttosolve_study`, `catenary_hodge_package`, `ubp_lang_kb_combined_v4`
and `ubp_system_kb`. None is closed: a decided record keeps its negative result
where a reader can find it, and closing is a separate act with its own reason
and evidence. The 13 helps split by what they wait on: the owner's Lean build
(five: `lean_to_add`, `lean_recovery`, `leechlean`, `wobble`,
`spatial_arithmetic_study`), the owner's data (one: `formula_wheel`'s ranking),
an existing part's promotion (four: `attention`, `cent_compiler_v12`,
`glm_vision_experiments_v14`, `dimensions_aristotle`), and the build of a
declared plan (three: `GLM_IMPROVEMENT_ROADMAP`, `exact_arithmetic_study`,
`hiding_in_floats`).

The point of the sweep is not the tally. It is that the question *what does
this give the machine?* is now answered in the record for every open item,
with the basis that answers it, and that the answer can be checked: `intake
check` names any open record without one.
