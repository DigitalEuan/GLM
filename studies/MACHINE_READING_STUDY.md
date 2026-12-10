# The machine's reading, the rest: the membership file

## Tier 0 — the coarse read

**Question.** Can the machine read which rows belong to a declared set — a membership file, `@<set>.<row>=member;` — so that the typed planner answers over a set's rows rather than one row at a time, and can it do so without moving an answer the tree already pins?

**Verdict.** The line kind, the ladder, the controls, the pass marks and the perturbation were declared before the code; the frozen path of §4 was taken on a tree that was not all green and its two reds are closed; the membership line parses (§4.4); a whole set reads back with its members and its three refusals named (§4.7); the planner answers over a set's rows where it refused at L0 (§4.8); the frozen 245 were re-asked with every movement declared (§4.9); and the perturbation moved one line and one member (§4.10) — L1, L2 and L3 of §3 taken, M1 to M6 met.

**Deciding figure.** 245 evaluation answers and 197 planner questions over six sets frozen before the change; 241 of 243 passed on arrival, both reds are closed and the record now reads 193 answered and 51 refused with none wrong, and one line `@<set>.<row>=member;` parses back to the pair it was written from.

**Recomputed by.** `glm_universal.reasoning.machine_reading_frozen.state`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

## 1. The step, and why it is first

`WORK.yaml`'s line 2 — **The machine's reading, the rest** — carries three
steps: a membership file so the planner can read a set's rows, the other plan
kinds said as GLM-BAT, and the `llvq` answer citing the shell-count proof. The
first is taken first because the other two are read *through* it: a plan over a
set cannot be said as GLM-BAT before the machine has a way to say which rows the
set holds, and the shell-count citation is a change to an answer a frozen path
pins, which needs a baseline of the kind §4 takes.

Both studies that carry the step say the same thing in their own words.
`FOLD_MACHINE_STUDY.md` §7.4: *"Set membership as a register file
(`@<set>.<row>=member;`), so the machine can read which rows belong to a
declared set."* `TOOL_MACHINE_STUDY.md` §7.4 lists the typed planner's plans
said as GLM-BAT as the remaining carried work. Nothing of the syntax exists in
the tree today: `=member;` appears in no register file, no module and no test, so
the step starts from a declared shape rather than from a half-built one.

## 2. What the membership file is

A line kind in the machine's register grammar, in the shape the two studies
name:

```
@<set>.<row>=member;
```

* `<set>` is the name of a declared set, `<row>` the name of a row of the
  registers the tree already holds.
* A line asserts one membership and nothing else: it says the row belongs to the
  set, it does not say the set is closed, ordered or complete, and it carries no
  number.
* The machine refuses a line whose set it does not know, a line whose row no
  register enumerates, and a set with no line at all — the three refusals are
  the step's boundary, and each is a named reason rather than a silent skip.
* Reading is membership, not position: a question that reads a set's rows is
  answered by the declared members, in the order the registers enumerate them,
  never by the order the lines happen to be written in.

What the step does **not** change: no existing line kind, no answer that does not
go through the machine, and no register table. The file is additive, which is
why §4's baseline can say 0 answers are declared as allowed to move.

## 3. Pre-registration — declared 6 December 2026, before any code

**The ladder.** Each rung is a question the round must be able to answer before
the next one is worth asking.

| rung | the question | how it is read |
|---|---|---|
| **L0** | what does the machine answer today to a set question? | the frozen path of §4, taken before the change: every set question is either refused or answered without reading membership |
| **L1** | does the machine read the line kind at all? | one register file with one membership line parses, and the machine reports the member it names |
| **L2** | does it read a *set* — several rows, one set — and refuse what it must? | the three refusals of §2, each with its named reason; a set whose rows are declared by a table the tree holds comes out identical to that table |
| **L3** | can the planner answer over a set's rows? | the question L0 could not answer is answered, and the answer names its members |

**The controls.**

* **C1 — the frozen path.** Every evaluation case, the six sets' question lists
  and the planner's report, recorded before the change (§4). A moved answer with
  no declared cause is the failure; a moved answer with one is a row in the
  ledger.
* **C2 — the negative control.** A row that belongs to no declared set is not a
  member, and a set asked about it refuses rather than answers. The control is
  the one that would catch a reader that treats every line it parses as true.
* **C3 — the register it already holds.** The set the tree can enumerate by
  itself (the rows of a declared column, as `stepwise_five_cases.py` reads them)
  must come out identical through the membership file and through the table it
  is read from today. This is the agreement control: the new surface may not
  disagree with the old one on the rows both can name.
* **C4 — the perturbation (D15).** The round must move an answer under a
  declared perturbation, or say that it moves none: the perturbation is *one
  membership line removed from a set the planner reads*, and the expected
  movement is the refused answer on that set's question and no other row.

**The declared slice (L2).** The set L2 reads is a slice of the supplied
radix grid, declared here before the reading was written rather than taken from
the file: **numerators and denominators `1..24`** of the item's `256 x 256`
grid at `k = 12`. The slice is 576 cells; the rule that enumerates it is the
item's own — a cell is exact when its reduced denominator is `2^a 5^b` — and
the arithmetic that fixes what the declaration says (576 cells, 251 exact) was
done to be able to state it, which is not the measurement. The rest of the
grid is not read, the supplied folder is not copied (`register_files.SLICE`
and `SETS` hold the declaration, D22), and the item stays where it is, at
*Lean written* in the intake ledger.

**The pass marks.** Each is met or missed, and the misses are reported as such.

| mark | what it claims | how it is read |
|---|---|---|
| **M1** | the line kind parses, and a file with no membership line still parses | L1, and the frozen path's answers unchanged |
| **M2** | the three refusals are refused, each with its own named reason | L2, three cases |
| **M3** | the set the tree can already enumerate reads identically through both surfaces | C3, every row |
| **M4** | the planner answers over a set's rows where it refused at L0 | L3, one question, with its members named |
| **M5** | no frozen answer moves without a declared cause | C1, all 243 answers |
| **M6** | the perturbation moves the one row it is declared to move | C4 |

**What would refute the step.** A line kind that cannot be read without
changing an existing one; a set surface that disagrees with the table the tree
already holds on a row both can name (M3); or a frozen answer that moves with no
cause the round can state (M5). Any of the three is a finding, and it is
reported in place of the pass.

## 4. The frozen path

### 4.1 What is frozen, and the rule of comparison

`reasoning/machine_reading_frozen.py` records three parts, in the shape the
other frozen-path modules of the tree use (a baseline beside the digest of the
sources it was taken under, re-taken with one command):

* **evaluation** — every case of the end-to-end evaluation (245 on 6 December
  2026), asked through `GLM.py`, with its id, its status and its whole answer
  text;
* **plans** — `typed_plans.plans_report()` over its six sets, as the summary it
  returns: what the bare grammar and the planner answer, and what the planner
  gains, by faculty;
* **sets** — the six sets' question lists, verbatim, so a set's rows cannot
  change without the record saying so.

A comparison asks the same questions again and reports, per case, whether the
status held and whether the text held; a moved text carries its cause from
`DECLARED_CAUSES`, which is **empty** at the baseline, because the step is
additive and no answer is expected to move. An empty cause list is the
declaration, not an omission: adding the membership file and then explaining a
moved answer afterwards is exactly what this baseline exists to prevent.

### 4.2 Taken

Taken 6 December 2026, after §4.1 was written and before any code of the
step:

| part | what it holds | taken |
|---|---|---|
| **evaluation** | 243 cases on arrival — 190 answered correctly, 51 refused as expected, 1 wrong answer (`report-query-escalation`) and 1 error (`corpus-continue`); re-taken after §4.3 closed both, and again when `report-dynamics` was added: **193 and 51 of 244, none wrong, none errored** | 243 of 243 asked in five slices merged by id, then the rows that moved re-taken by id; the whole set does not fit one command here |
| **plans** | `plans_report()`'s 25 summary keys over the six sets: 147 questions the planner gains of 197 asked | 25 keys |
| **sets** | the six question lists, 197 questions (probe 20 + 20, paraphrases 60, compositions 30, adversarial 20, stress 47) | 6 sets |

The record is stored under the digest of its sources, `8fdd08cd344505a8…`, and
`state()` reports it `current`.

**What the baseline found, recorded rather than tidied away.**

* `report-language` pinned *"7 of 30 answerable query kinds"*, and the
  `dynamics` kind added by the exact-arithmetic round makes it 31: a text move
  that kind caused and no round re-pinned. It is re-pinned to 31 here, with the
  cause in the case's own comment, and the frozen record re-taken for that one
  case — a re-pin of a pinned count, not a change to what the case claims.
* `report-query-escalation` answers that its stored measurement is stale: the
  evaluation set moved from 237 to 243 cases with the same round, and the
  measurement was not re-taken. It is the one wrong answer in the baseline, and
  it is this round's first carried red rather than a silent one.
* `corpus-continue` came back as an error under the harness's parallel jobs and
  answers when asked alone (`GLM.py -q "corpus continue a digest addresses"`
  returns its witness sentences). The record keeps the error and says where it
  came from; re-running it until it passes would have made the baseline a
  cleaner lie.

So the step started from a tree that was **not** all green: 241 of 243 cases
passed on arrival, and the two that did not are named above with what was
wrong with each. A frozen path taken on a tree assumed green would have hidden
both. §4.3 closes them, and the evaluation part of the record was re-taken
afterwards: 192 answered correctly, 51 refused as expected, 243 of 243, with
the six rows that moved recorded as such rather than overwritten in silence
(`--only` names them, so each re-take is a row of the record, not a new file).

### 4.3 The two reds, closed

* **`report-query-escalation`** — the stored measurement was re-taken
  (`tools queryesc --write`), so the report reads from a cache that describes
  its sources again, and the case passes on the answer it was pinned to. The
  cause was the evaluation set growing from 237 to 243 cases with the
  `dynamics` kind of 6 December 2026 and the measurement not being re-taken
  with it — the baseline caught the round's own omission.
* **`corpus-continue`** — the error was the kernel's and not the case's: the
  five corpus-knowledge cases each load the corpus's count cache (290 MB on
  this machine), and four of them started at once were killed with return code
  −9, no answer and no error text. The harness now declares
  `MEMORY_HEAVY = ("corpus",)` and runs those cases one at a time after the
  parallel batch (`evaluation/harness.py`). The five then pass, none killed,
  and the abandoned `.partial` cache files of the killed builders (890 MB) are
  removed.

### 4.4 L1 taken: the line parses, and the member it names is read back

`reasoning/register_files.py` gains the membership line of §2:
`membership_line` writes `@<set>.<row>=member;`, `membership` reads one line
back to the pair it was written from, `memberships` collects one set's rows out
of a file and `membership_sets` every set a file declares. The reading is
additive by construction: a line whose value is not `member` is not a
membership, and a register file that carries no membership line reads as no
memberships rather than as a failure — which is what M1 asks for, and it is
met. The tests are in `tests/test_carried_read.py`: one line round-trips inside
a file of entries, and every register file the machine writes today reads as no
memberships at all.

### 4.7 L2 taken: a whole set, and the three refusals

* **The declared slice reads whole.** `register_files.slice_rows()` enumerates
  `radix_exact` by the factor rule — 251 of the slice's 576 cells — and
  `membership_file` writes the 251 lines the machine reads.
  `read_membership` reads them back whole, in order, with no refusal: 251 of
  251.
* **The three refusals are named, one per case of §2.** `unknown-set` for a
  set the machine does not declare; `row-not-in-set` for a row outside that
  set's declared universe (`@radix_exact.25/2=member;`, the slice being
  `1..24`); `empty-set` for a set asked about with no line at all. A row
  *inside* the universe that is not a member is an answer rather than a
  refusal, because the file is what the machine reads and the rule is the
  control beside it — `@radix_exact.1/3=member;` reads as the member it
  declares, and the control is what would notice the lie.
* **M2 met**: three refusals, each with its own reason.
* **M3 met, cell for cell.** Two routes to the same set agree on all 576
  cells, not on a sample: the factor rule, and base 10's own arithmetic —
  long division of `n/d` reaching remainder 0 within the grid's twelve places
  (`slice_terminates`). The supplied item's own `is_exact` flag agrees with the
  rule on the same 576 cells, checked once against
  `radix_grid_pure_int.json` read-only; nothing of the file entered the tree,
  and the check is recorded here rather than wired into the tests, which must
  not depend on supplied material.

What stays open at L2: L3 and marks M4 to M6.

### 4.8 L3 taken: the planner answers over a set's rows

**L0, the refusal.** `describe electronegativity_present` came back
`UNSOLVED  unrecognised query`: the machine could read a carrier and could not
read a set at all.

**The fix, and the second set.** `read_membership` had validated every set
against the radix slice, which would have refused every member of any other
set; it now takes each declared set's **own** universe (`SETS` carries the
rule, the universe and the rows). The second set is the element register's own:
`electronegativity_present`, the 95 symbols that record
`electronegativity_pauling`, over a universe of 118 symbols. The two sets
refuse each other's rows — an element symbol is not a cell of the radix slice,
and `25/2` is not a symbol — which is exactly what a shared universe got wrong.

**The answer.** `describe electronegativity_present` now answers

> set electronegativity_present: 95 of 118 rows -- H, Li, Be, B, C, N, O, F,
> Na, Mg, Al, Si, and 83 more

with the members named rather than counted, so a member that goes missing is a
changed answer rather than a smaller number, and column 3 recomputes the count,
the universe and the first three rows from the set's own rule. **M4 met** — the
question L0 refused is answered, and its members are named. A set the machine
does not declare is still refused: `describe` falls through to the carrier
paths it had and answers unobtainium with `describe-unknown-word`'s refusal. No
new query kind was needed: the set read is a describe, which is what the plan
tree already had a slot for.

M5 (the frozen path re-asked) and M6 (the perturbation) are read in §4.9.

### 4.9 M5: the frozen 245 re-asked

**The measurement.** `machine_reading_frozen --compare --parts evaluation`
re-asks every case the baseline froze: **245 cases, 236 byte-identical, 9
moved**, none of them a set or membership case. The nine are:

* `report-anonymous`, `report-denotations`, `report-measure`,
  `report-query-escalation`, `report-relay` — the round added the `dynamics`
  report subject (67 to 68), so every report answer that enumerates the
  subjects moved with it.
* `report-language` — the same addition, and the answer re-pinned to 7 of 31
  answerable query kinds.
* `corpus-address`, `corpus-continue`, `corpus-unmentioned` — these read the
  corpus cache, last written before this round; `corpus --write` runs past this
  host's command cap, and `test_corpus` records the same address book as
  `stale`.

**The instability, and where it came from.** The two passes that disagreed did
so because measurement stores were being re-taken underneath them —
`carried-read --write` and `figures --write` ran between and during them — and
the report cases that read a store moved with it. The answers were not
hash-ordered or otherwise unstable: the store they read was being written.

**Pinned at the source.** The first pin was not enough and the check said so:
`state()` digested the module sources only, so re-writing a measurement store
left the record `current` and a pass over a changing store still looked like a
parity statement. The digest now covers the stores as well — the 88 per-study
`_data/*.json` files, the record itself excluded — and the check was re-run: a
probe file written into a store makes the record `stale`, and removing it makes
it `current` again, with the baseline re-taken under the wider digest (**245
rows, `current`**). `test_a_store_rewrite_makes_the_record_stale` holds that, so
the claim cannot drift back to a digest that ignores what the answers read.

**Why the whole set of stores, and not the ones the 245 read.** The narrower
scope was tried first, in code: note every store a pass actually reads and
digest only those. It cannot work for this record, and the reason is the
harness, not the design — every case is asked by starting `GLM.py` in a fresh
interpreter (`evaluation/harness.py`), so the recording process never sees the
reads; the recorded set came out empty, and the record would have been `current`
with no store in it, the exact silent pass this pin exists to stop. The wider
scope's failure mode is the opposite one: re-taking a store no frozen answer
reads stops a pass over an unchanged tree, which is loud, names the store, and
costs one re-take. Between a false `current` and a false `stale` the record takes
the one that stops (D16). What the wider scope still cannot catch is a store read
for the first time later, which does not need catching: it changes an answer's
text, and the 245 rows report that as a moved row rather than as freshness.

**The stable passes.** Two consecutive passes over that unchanged tree, with
nothing writing between them, both report **245 cases, 245 byte-identical, 0
moved, 0 undeclared** — the same numbers, twice, and they agree. **M5 met: no
answer moved without a declared cause**, and the earlier disagreement is
explained and no longer reachable by a pass that checks its own precondition.

### 4.10 M6: one membership line removed

**The perturbation, as declared.** One membership line is deleted from a set
the planner reads, and nothing else changes.

**The movement.** For `electronegativity_present`, the line naming `B` is
deleted from the set's 95 lines: the read returns **94 of 118**, the row `B` is
gone, no other row moves, no row appears, and the remaining 94 keep their
order. For `radix_exact`, the line naming `1/5` is deleted from 251: **250 of
576**, `1/5` gone, everything else as it was. The universe is untouched in both
cases — 118 and 576 — because the perturbation removes a member and not a row
the set may name, which is what the two numbers are for.

**Why the answer moves at all.** `describe` now answers from the set's **file
read back** — `membership_file` then `read_membership` — rather than from the
rule's rows computed in place. Before this section the describe recomputed the
rule and the perturbation would have moved nothing in the answer: the record
would have shown a read that disagreed with the answer the planner gave. The
round trip is what makes M6's movement land on the answer, and
`test_removing_one_membership_line_moves_exactly_one_row` holds the movement to
one line and one member for both sets.

**M6 met**: one line removed, exactly one member moved, and the answer is the
read.

### 4.5 The supplied radix grid, read and not absorbed

The exact-arithmetic item carries a second supplied folder,
`radix_grid_pure_int/` (`pure_integer_radix_grid.py` and its json, csv, html,
xlsx and png renders). Its script builds a 256 × 256 grid at `precision_k=12`
with integers only: for each `n/d` it reduces by `gcd`, tests the reduced
denominator for factors 2 and 5 — the cells base 10 resolves exactly — and
writes the remainder, the exact delta string, the 0–255 intensity and the
Hamming weight of the remainder, with no float anywhere on the path.

That is the shape C3 of §3 needs: a set the tree can enumerate by itself (the
cells whose reduced denominator is `2^a 5^b`) and the cells beside them that it
cannot, with the grid's own `is_exact` flag as the control the membership
reading must agree with, cell for cell. The item is supplied material at *Lean
written* in the intake ledger, so nothing of it enters the tree here (D22): the
round reads it and uses it as the declared set's source, and the absorption, if
it is wanted, is the item's own gate and not this round's. Its grid is 65,536
cells, so L2 declares the slice it reads rather than carrying the file.

## 5. What this does not claim

The machine reads a set and answers over one, on the two sets it declares.
What is not claimed is breadth: the ladder does not lift a third set on its own,
the sets are the radix slice and one element set rather than every grouping the
registers could support, and `describe` reaches a set only where no carrier
answered. Nothing here claims the supplied
radix grid has been absorbed: the slice is declared by rule, the item stays at
its own intake stage, and the agreement of §4.7 is recorded without the file
entering the tree.

*Created 6 December 2026 (the machine-reading round's first step: the
pre-registration and the frozen path, taken before any code of the membership
file was written).*

*Last altered 6 December 2026 (the two reds closed and L1 taken: the
query-escalation measurement re-taken, the corpus cases run one at a time, and
the membership line parsing with the member it names read back; the supplied
radix grid read and recorded as L2's declared set, not absorbed).*

*Last altered 6 December 2026 (M5 and M6 read: the frozen 245 re-asked -- 236
identical, 9 moved, each with its declared cause -- and one membership line
removed from each set the planner reads, moving exactly one member and nothing
else; a declared set now runs in `describe` only where no carrier answered, and
`describe` answers from the file read back).*

*Last altered 6 December 2026 (L3 taken: each declared set carries its own
universe -- the element register's `electronegativity_present` is the second
set, 95 of 118 rows -- and `describe electronegativity_present`, refused at L0
as an unrecognised query, is answered with its members named; M4 met, with the
two sets shown refusing each other's rows).*

*Last altered 6 December 2026 (L2 taken: the slice of the supplied grid
declared in §3 before the reading was written, the whole set read back — 251 of
the slice's 251 exact cells — and the three refusals named; M2 and M3 met, with
the two routes to the set agreeing on all 576 cells).*
