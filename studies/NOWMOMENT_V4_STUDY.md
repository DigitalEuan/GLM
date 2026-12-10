# HISTORY RECORDED NOW V4 STUDY — intake study (draft)

## Tier 0 — the coarse read

**Question.** Does the item's Phase 1 — the Construction Ladder wired into the query loop — do what it claims: resolve a query at the **first rung whose ambiguity is 1 or less**?

**Verdict.** **The rule and the table do not hold together, and the table is the part that fails.** The item states the rule — a query resolves at the first rung whose ambiguity is 1 or less — and gives six queries with the rung that resolved each. Read against the item's own rung ambiguities, **3 of the 6 rows resolve at Z, which the item calls high — 4,096 cosets**, so no rule of this kind could have made them; 2 resolve at D, whose ambiguity the item gives as "medium" with no number; and **1 of 6** (the TAX query, at C) is what the rule yields. So the item's **6/6** and the rule's own **1/6** are different numbers.

**Deciding figure.** The count of the item's rows that its own rule could produce: **1 of 6**, against the 6 of 6 the item reports. Two counts, no float (D7).

**Recomputed by.** `glm_universal.reasoning.nowmoment_ladder.audit`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 9 December 2026 by `python3 -m glm_universal.intake scaffold HISTORY_RECORDED_NOW_V4_STUDY` (directive D22). Every passage still marked as to be written is filled in, and the marks of §3 fixed, before any code of the round exists; the intake's measured gate refuses the study while any is left. Last altered 9 December 2026: Tier 0, §1 and §8 written from the audit — the item's rule yields 1 of 6 rows, not 6, because three rows resolve at a rung the item calls 4,096-coset high. Last altered 10 December 2026: the tier-0 verdict reworded to the body's own words, with the recomputed-by cell left as the bare module name.*

## 0. What this document is

A **pre-registration** for the intake of one supplied item. Not yet measured: this is a draft pre-registration written at intake. No mark has been taken, and no module of the round exists.

The item is [`source_material/ToDo/HISTORY_RECORDED_NOW_V4_STUDY.md`](../source_material/ToDo/HISTORY_RECORDED_NOW_V4_STUDY.md) (kind: full study); its record is `HISTORY_RECORDED_NOW_V4_STUDY` in [`source_material/INTAKE.yaml`](../source_material/INTAKE.yaml), where it stands at *triaged*.

## 1. What the item offers, and what is taken from it

History recorded in the now, v4: NowMoment wired into the live query loop ("6 of 6 resolved"), deep-hole superpositions resolved by 32D/48D escalation, a differential tax, a zero-storage rollback.

Parts recorded at intake:

* the differential tax max(0, dTAX) — closed (NOW_RECEIPT_STUDY)
* the query-loop integration ("6 of 6 resolved") — open
* the 32D/48D higher-lattice escalation — open

**This round takes the rule and audits the table, and takes nothing else.**

The item offers four phases: the ladder in the query loop, 32D/48D escalation for deep holes, a differential tax, and a zero-storage rollback. The first is the one that can be checked from the item's own words, because it states a rule *and* a table that the rule must produce. `reasoning/nowmoment_ladder.py` holds the five rungs with the ambiguity the item gives each, the item's six rows verbatim, and the rule applied as written. 9 tests pass.

The module is **not** called `construction_ladder`, and that is deliberate: `substrate/construction_ladder.py` already exists and tests the rungs as objects, with `tests/test_construction_ladder.py`. This round needs the item's *rule* against its *table*, which is a different question, so it carries the item's own name — `nowmoment` — and sits in its own file.

| rung | ambiguity the item states | rows the item resolved there |
|---|---:|---:|
| Z | 4,096 cosets | **3** |
| D | "medium", no number | 2 |
| A | "low", no number | 0 |
| C | 0 to 1 | 1 |
| B | 0 | 0 |

**What this round leaves**, and why: the 32D escalation (the item admits the Barnes-Wall step is incomplete — a zero-padded carrier is not a Barnes-Wall point), the differential tax (the item admits strict monotonicity fails for decaying systems), and the rollback. Each needs the item's code, which was not supplied: the item is a study document, not a package. Only Phase 1 can be audited from the supply, and it is audited.

**What the round does not claim**: that the ladder is useless, or that the six queries were not answered. It claims that the table cannot be the rule's output, so the item's own description of what happened does not hold together.

## 2. The questions

* **Q1.** Do the item's own tests pass where it stands?
* **Q2.** Are its finite and arithmetical claims proved in Lean (§5)?
* **Q3.** Does taking it into the GLM help, on a figure measured against the GLM without it?
* TO WRITE: the item's own questions.

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| I1 | the item's named tests | every named test passes (`intake advance HISTORY_RECORDED_NOW_V4_STUDY tested`) |
| I2 | the Lean obligations of §5 | every file is in the build, imported by `AxiomAuditAll.lean`, and the build record of `scripts/rebuild_lean.sh` (a passing `lake build`) matches it and every file it imports |
| I3 | the help it gives | TO WRITE: the figure, its control and the bar, fixed now |
| I4 | no regression | the package's tests pass after absorption |

## 4. Controls

TO WRITE: the GLM without the item, on the same frozen inputs; a shuffled or ablated variant of the item where one makes sense.

## 5. Lean obligations

TO WRITE: the finite claims a Lean file must prove before absorption.

## 6. What this round does not do

TO WRITE.

## 7. Files

* The item, `source_material/ToDo/HISTORY_RECORDED_NOW_V4_STUDY.md`:
  * `HISTORY_RECORDED_NOW_V4_STUDY.md`
* The intake record: `source_material/INTAKE.yaml`, id `HISTORY_RECORDED_NOW_V4_STUDY`.

## 8. The measurement

Taken 9 December 2026, from the item's own table and its own rule — no code of the item was run, because the item supplies none.

| figure | value |
|---|---:|
| queries in the item's table | 6 |
| the item's rate | 6/6 |
| resolved at Z (4,096 cosets) | 3 |
| resolved at D ("medium", no number) | 2 |
| resolved at C (0 to 1) | 1 |
| **rows the rule could produce** | **1** |
| **the rule's own rate** | **1/6** |

**The reading.** The rule resolves at the first rung with ambiguity ≤ 1. Z is 4,096 by the item's own table, so a query resolved at Z was not resolved by this rule; D has no number at all, so it cannot be acted on by a rule that compares numbers. That leaves the one row at C. Either the rungs are not ordered as the item says, or the ambiguities are not what the item says, or the resolving rung recorded for five rows means something other than "the first rung with ambiguity ≤ 1". The item does not say which, and this study does not invent one.

**What would resolve it**: the earlier Construction Ladder study's rung code, or a run of the item's own query loop. Neither was supplied.

**The undone part of the audit**: no Lean claim is made, because the claim being audited is a contradiction between two tables in a supplied document, and a Lean file would only restate the count this module already computes.
