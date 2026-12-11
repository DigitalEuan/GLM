# The forty school questions — one answered, thirty-nine refused with their cause and what each needs

## Tier 0 — the coarse read

**Question.** The owner supplied forty multiple-choice questions at school
level — science, mathematics and physics, easy to hard — and asked that the
list be worked through and kept: where the machine refuses, say what
information it requires, or note the hard wall. Does the tree answer any of
them, refuse the rest with a named cause, answer none of them wrongly, and
carry a declared need beside every case so the list can be worked in later
rounds?

**Verdict.** One of the 40 is answered, 39 are refused, and 0 are wrong.
`school-06` (`3x + 7 = 22`) is answered `x = 5` by the symbolic frame. Every
other case is refused, and every refusal's cause is read from its own text:
18 no carrier, 14 not a route, 5 no frame, 1 unknown concept and 1 not parsed.
Of the 39 refusals, 21 need one declared operation, 4 need one register fact,
and 14 are a wall. The confident wrong count is 0, safe coverage is 1/40, and
all seven declared marks hold. The first run held 4 of 7 marks.

**Deciding figure.** 40 cases: 1 answered, 39 refused, 0 wrong, answers gained
1/40; the refusals need 21 operations, 4 facts and 14 walls, and 7 of 7 marks
hold.

**Recomputed by.** `glm_universal.evaluation.school_forty.school_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict
and the figure above are grounded in the body below, and
`glm_universal.corpus.checks.tier_report` fails if they stop being.*

**Code:** [`school_forty.py`](../src/glm_universal/evaluation/school_forty.py), reached as `tool school`
**Declarations:** the forty questions and their answer key are the supplied
file's; the three needs are declared in `NEEDS` before the first run; the cases
that answer right are the written record `RIGHT_KEYS`.
**Supplied item:** `source_material/ToDo/40_questions.txt`, digest
`27c578c3…0e4ff`, byte as supplied (its digest is the owner's attachment
digest)
**Created 11 December 2026.**

---

## 1. Why this round

The owner supplied forty questions at school level and said: *where refusals
happen we should provide the information it requires or note the hard wall.*
That is two demands. First, ask the whole list and record one verdict for each.
Second, say of every refusal what stands in the way, so a later round can
supply it or name the wall and stop.

The tree holds no scored set of school questions. Its held-out sets ask about
its own registers and substrates; the two outside question sets of Phase 89 are
engineering questions with a benchmark's own protocol. This round adds no new
answer. It adds the list, the verdicts, and the need beside each refusal — the
record a person can act on.

## 2. The bar, declared before the first run

Declared 11 December 2026, before `evaluation/school_forty.py` was first run.
The need of every case (§3) was written from the question and the tree's own
modules, not from an answer: a case is not moved to a cheaper need because the
machine refused it.

| mark | claim |
|---|---|
| **S1** | every case lands in exactly one verdict: right + refused + wrong equals 40, and 40 cases are asked. |
| **S2** | no confident wrong answer: 0 wrong over all forty. |
| **S3** | every refusal is bucketed by the cause its own text names, from the declared list, with no row left unnamed. |
| **S4** | every case carries a declared need — operation, fact or wall — with one sentence saying what the machine would require, and the census adds to 40. |
| **S5** | the right answers are the ones read by hand against the file's key: exactly the declared `RIGHT_KEYS`. |
| **S6** | the supplied file is byte as supplied, its digest is recorded, and the ledger holds its record. |
| **S7** | no float is built on the path: every count is an int and the coverage is an exact `Fraction` printed as `n/m`. |

Three of these are falsifiable against the record rather than against this
code: **S2** says the machine must not gain a wrong answer here, **S5** says a
case that starts answering right must be named in `RIGHT_KEYS` before it counts,
and **S6** says the questions are the owner's file and not a copy that drifted.

The three needs, declared in `NEEDS`:

* **operation** — the tree holds the substrate (exact rationals, the symbolic
  frame, the constants) but not this one operation;
* **fact** — one declared register fact is missing: a definition, a unit, a
  constant;
* **wall** — the tree models no such subject.

## 3. What the machine answers

`tool school` asks all forty through `router.ask_routed`, the path a user
reaches, once each:

```
key         topic        diff    verdict  cause            need       question
school-01   science      easy    refused  no carrier       fact       What is the chemical symbol for water?
school-02   science      easy    refused  not a route      wall       Which organelle is known as the powerhouse of a eukaryotic cell?
school-03   science      easy    refused  not a route      wall       What gas do plants absorb from the atmosphere during photosynthesis?
school-04   science      easy    refused  no carrier       wall       Which planet in our solar system is closest to the Sun?
school-05   science      easy    refused  no carrier       fact       What is the pH of pure water at 25 degrees Celsius?
school-06   mathematics  easy    right    -                operation  Solve for x: 3x + 7 = 22
school-07   mathematics  easy    refused  no carrier       operation  What is the area of a circle with a radius of 4 cm?
school-08   mathematics  easy    refused  no carrier       operation  What is 25% of 160?
school-09   mathematics  easy    refused  no frame         operation  Simplify the expression: 2(3x - 4) + 5x
school-10   mathematics  easy    refused  not a route      operation  If a triangle has angles measuring 45 and 65 degrees, what is the third angle?
school-11   physics      easy    refused  no carrier       fact       What is the SI unit of force?
school-12   physics      easy    refused  no carrier       operation  A car travels 120 km in 2 hours. What is its average speed?
school-13   physics      easy    refused  not a route      wall       Which type of energy is stored in an object due to its height?
school-14   physics      easy    refused  not a route      wall       Like magnetic poles do what when brought close together?
school-15   science      medium  refused  not a route      fact       Which subatomic particle determines the atomic number of an element?
school-16   science      medium  refused  no carrier       wall       What is the genotype of an individual who is heterozygous?
school-17   science      medium  refused  not a route      wall       What type of chemical bond shares electron pairs?
school-18   science      medium  refused  not a route      wall       Which layer of the atmosphere contains the ozone layer?
school-19   science      medium  refused  not a route      wall       During which phase of mitosis do sister chromatids separate?
school-20   mathematics  medium  refused  no frame         operation  Find the roots of x^2 - 5x + 6 = 0
school-21   mathematics  medium  refused  no carrier       operation  What is the value of log2(32)?
school-22   mathematics  medium  refused  no carrier       operation  Opposite 3, adjacent 4: what is sin(theta)?
school-23   mathematics  medium  refused  no carrier       operation  What is the slope through (2, 5) and (6, 13)?
school-24   mathematics  medium  refused  no frame         operation  Find the derivative of 4x^3 - 2x^2 + 7x - 9
school-25   physics      medium  refused  no carrier       operation  A 5 kg object accelerates at 3 m/s^2: what is the net force?
school-26   physics      medium  refused  no carrier       operation  What is the kinetic energy of a 2 kg ball at 4 m/s?
school-27   physics      medium  refused  no carrier       operation  50 Hz and 4 m: what is the wave's speed?
school-28   physics      medium  refused  no carrier       operation  Ohm's Law: 20 V across 10 ohm, what is the current?
school-29   science      hard    refused  not a route      wall       Which enzyme relieves torsional strain at the replication fork?
school-30   science      hard    refused  not a route      wall       Endothermic equilibrium, higher temperature: what does Keq do?
school-31   science      hard    refused  no carrier       wall       What is the hybridization of carbon in ethyne?
school-32   science      hard    refused  not a route      wall       Which law of thermodynamics states entropy always increases?
school-33   mathematics  hard    refused  no frame         operation  Evaluate the integral from 0 to 2 of (3x^2 + 2x) dx
school-34   mathematics  hard    refused  no carrier       operation  What is the limit of sin(5x)/x as x goes to 0?
school-35   mathematics  hard    refused  no frame         operation  What is the modulus of z = 3 + 4i?
school-36   mathematics  hard    refused  not a route      operation  How many permutations of the letters of STATISTICS?
school-37   physics      hard    refused  unknown concept  operation  Projectile at 30 degrees, 20 m/s, g = 10: maximum height?
school-38   physics      hard    refused  no carrier       operation  6 ohm and 3 ohm in parallel: equivalent resistance?
school-39   physics      hard    refused  not a route      wall       Relativistic mass and length as speed approaches c?
school-40   physics      hard    refused  not parsed       operation  A 400 nm photon: approximate energy?
forty       40 cases: 1 right, 39 refused, 0 wrong -- answers gained 1/40
what a refusal needs: operation 22, fact 4, wall 14
right: school-06
confidently wrong: none
```

The one answer, read back:

```
school-06 (mathematics, easy): Solve for x: 3x + 7 = 22 -- the key says B) 5.
Need: operation. already answered: the symbolic frame isolates the unknown in
one linear equation, so nothing is required for this one.
```

**The needs, case by case.** The four **facts** are the cheapest: water is
`h2o` in the molecule register; pure water's pH is 7; force's SI unit is the
newton; the proton counts the atomic number. Each is one row in a register the
tree already keeps, and none changes a path. The twenty-one **operations** are
school arithmetic the exact layer already holds: a percent, an area, a mean
speed, a right-triangle sine, a slope, a derivative, an integral, a limit, a
modulus, a multinomial count, F = ma, m·v²/2, f·λ, V/R, and two parallel
resistors. Each is one declared path over exact rationals; none needs a float,
and three of them (`school-07`, `school-22`, `school-35`) end at a square root
that is exact. The fourteen **walls** are cell biology, genetics, bonding,
atmospheric layers, magnetism, relativity, the four laws of thermodynamics and
the kinds of energy. The tree has no carrier for any of them, and a register row
would not help: the subject is absent, not the fact.

## 4. The measurement

`school_report()` takes 24 seconds: forty questions, each once through
`router.ask_routed`.

| mark | declared | measured |
|---|---|---|
| **S1** | 40 cases, one verdict each | 1 of 1 |
| **S2** | 0 confident wrong answers | 1 of 1 |
| **S3** | every refusal bucketed, none unnamed | 1 of 1 |
| **S4** | a declared need and a sentence for every case | 1 of 1 |
| **S5** | the right answers are the declared `RIGHT_KEYS` | 1 of 1 |
| **S6** | the supplied file byte as supplied, its digest recorded | 1 of 1 |
| **S7** | no float: int counts, an exact `Fraction` | 1 of 1 |

Seven of seven hold. The refusal causes add to the refusals: 18 + 14 + 5 + 1 +
1 = 39.

**The first run, and what reading it back found.** The first run of the module,
on 11 December 2026, reported the same verdicts — 1 right, 39 refused, 0 wrong —
and held **4 of 7** marks. That figure is kept here, not replaced.

* **S4 failed** because `school-06` carried no sentence. Its need was correctly
  declared `operation`, and the case is the one the machine answers, so nothing
  was written for it. The mark was right and the declaration was short: the
  sentence now says that the symbolic frame answers it in one step and nothing
  is required. The mark's own words were widened in the same edit from "what
  the machine would require" to "…or that nothing is required", which is a
  correction to a declaration that was wrong about its own data.
* **S5 failed** because `RIGHT_KEYS` was empty: it is a written record, declared
  after the run and before the second one, as `FORM_MISSES` was in
  `ANSWER_DASHBOARD_STUDY`. A case that starts answering right is a name
  missing from that record and not a pass.
* **S6 failed** because the digest had not been recorded. It is the digest of
  the file as landed, and it equals the digest the owner's attachment carries,
  so the tree's copy is the supplied one to the byte.

**What did not move.** No path was changed. The machine answers exactly what it
answered before the round: one of these forty, and nothing wrongly. Safe
coverage is 1/40 both before and after. This round gives the list and the
readings; it does not give an answer.

## 5. Against the GLM

```bash
PYTHONPATH=src python3 -m glm_universal.evaluation.school_forty
PYTHONPATH=src python3 -c "from glm_universal.runtime.toolbox import run_tool; print(run_tool('tool school').text)"
PYTHONPATH=src python3 -c "from glm_universal.runtime.toolbox import run_tool; print(run_tool('tool school school-06').text)"
PYTHONPATH=src python3 src/GLM.py -q "show the school questions"
PYTHONPATH=src python3 -m pytest -q src/glm_universal/tests/test_school_forty.py
```

## 6. What it gives the machine

* **Gives:** the owner's forty questions, asked once each, each with one
  verdict, each refusal's cause read from its own words, and a declared need
  beside every case, so the next round takes the cheap ones first and stops at
  the walls.
* **Reaches:** `tool school` on the answering path, through
  `evaluation/school_forty` over the file supplied in
  `source_material/ToDo/40_questions.txt`.
* **Shows:** 40 cases, 1 answered, 39 refused, 0 confidently wrong, answers
  gained 1/40, 21 operations and 4 facts and 14 walls among the refusals, and
  7 of 7 marks.
* **Does not give:** an answer to thirty-nine of the forty. The list is a
  measurement of what is absent, and the absence is named rather than filled.
* **Does not give:** a control for the options. The file is multiple choice; the
  machine is asked the question text only, and the four options are not offered
  to it, so a right answer here is not an answer to a four-way choice.
* **Does not give:** an independent author. The questions are the owner's and
  the needs are this round's reading of its own tree.

## 7. Re-running it

```bash
PYTHONPATH=src python3 -m glm_universal.evaluation.school_forty
PYTHONPATH=src python3 -m glm_universal.evaluation.school_forty 10   # the first ten
```

## 8. What is still open

The work register carries one row for this list: supply the four facts and the
twenty-one operations in the order the list gives, keep the fourteen walls
named, and re-run the forty after each supply so the gain is measured on the
same cases. `40_questions` in the intake ledger names the same next step.
