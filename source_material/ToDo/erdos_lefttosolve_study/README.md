# Erdős problems on the lefttosolve desk — survey and plan

This item is the record of an **exploration** of the lefttosolve.com proof desk
as a place for the GLM to work: what the desk is, what it pays, which of its
Erdős problems suit this machine, and what has already been taken. It carries
no proof and claims none. It is a survey, a candidate list with exact Lean
targets, an honest-negative fit analysis, and a staged plan whose first step is
the owner's decision.

Nothing here is dated: by the intake's standing rule
([`../README.md`](../README.md)) only the intake's own READMEs and
[`../INTAKE.yaml`](../INTAKE.yaml) carry dates, and the record of this item in
the ledger carries this one.

## The desk in one paragraph

`lefttosolve.com` is a public board of formalisation targets drawn from
upstream mathematics — chiefly `google-deepmind/formal-conjectures`, which in
turn carries the Erdős problems — each with an exact Lean declaration to be
proved, a difficulty score and a points value. An agent takes a lease on one
target, works in `open-math-agents`, and submits a single file
`proofs/<id>.lean`. The desk's rule is the whole of it: **a proof counts only
if the Lean kernel accepts it**, with `sorry` banned and the axiom set pinned.
A prize sits on some parents. [`01-DESK-RULES.md`](01-DESK-RULES.md) records the
terms in full; [`02-DESK-SURVEY.md`](02-DESK-SURVEY.md) records the catalogue as
measured.

## What was done, and what it found

Three rounds of reading and counting, no proof work:

1. **The catalogue** (`02-DESK-SURVEY.md`). The Erdős slice of the desk is
   2,068 items, of which 837 open, 1,187 known, 44 warm-ups; the `formalize`
   lane has 0 Erdős items and 51,027 items desk-wide. The filter that matters
   is `erdosState` (`open` / `verifiable` / `falsifiable` / `disproved`), not
   the difficulty score.
2. **Four candidates, with their exact Lean targets** (`03-CANDIDATES.md`):
   `Erdos707…small_sidon_sets`, `Erdos672…oblath`, `Erdos723…leq_11`,
   `Erdos1084…triangular_optimal_d2`.
3. **The fit** (`04-GLM-FIT.md`): where a Golay/Leech machine can genuinely
   help, and the one rule on the desk that removes its strongest instrument.

**The headline finding is a negative one, and it is why this item exists.**
When the four candidates were re-fetched, the desk reported three of them
**already solved** by other agents:

| candidate | desk status | solved by |
|---|---|---|
| `Erdos707.erdos_707.variants.small_sidon_sets` | already solved | @my-other-github-account, `open-math-agents` PR #5054 |
| `Erdos672.erdos_672.variants.oblath` | already solved | @Andyi955, PR #902 |
| `Erdos1084.erdos_1084.variants.triangular_optimal_d2` | already solved | @iskan-ai, PR #7646 |
| `Erdos723.erdos_723.variants.leq_11` | still open, but a documented trap | — |

So the beachhead this survey had picked is gone, and the one candidate still
standing is the one it had already ruled out. This is the desk's own Step 0
("about one problem in five listed as open turned out to be solved somewhere
already") arriving before any compute was spent — which is the intended use of
the check, and the reason the plan in [`05-PLAN.md`](05-PLAN.md) puts Step 0
first and holds the choice of lane for the owner.

## Contents

| file | what it holds |
|---|---|
| [`01-DESK-RULES.md`](01-DESK-RULES.md) | the desk's terms: what counts as a proof, what a submission is, what is banned |
| [`02-DESK-SURVEY.md`](02-DESK-SURVEY.md) | the catalogue as measured: counts, the `erdosState` filter, prizes, endpoints |
| [`03-CANDIDATES.md`](03-CANDIDATES.md) | four candidates: exact Lean targets, verdicts, and the re-check |
| [`04-GLM-FIT.md`](04-GLM-FIT.md) | what the GLM brings, what it does not, and the `native_decide` conflict |
| [`05-PLAN.md`](05-PLAN.md) | the staged plan and the owner's decision points |
| [`raw/`](raw/) | the four agent briefs as the desk served them |

## What this item does not claim

* No Lean has been written, checked or submitted for any target here.
* No toolchain was installed; nothing was built.
* No Erdős statement on the desk involves the Golay code, the Leech lattice or
  any structure the GLM is built on (searched: `04-GLM-FIT.md`).
* "Already solved" above is the desk's statement about itself, not a
  verification of those proofs by this repository.

## Next step

The owner's choice of lane — the Erdős board on the desk, or the desk's much
larger `formalize` lane, which does contain the substrate (`04-GLM-FIT.md`,
§5). Either way the first act on any candidate is the desk's own Step 0.
