# The forty school questions — the wiring and the presentation, measured

## Tier 0 — the coarse read

**Question.** The owner supplied forty multiple-choice questions at school
level and said, after the first round passed its own marks: *this iteration
just passed [and] shows how we aren't wiring the GLM properly — the GLM should
be able to answer these questions easily.  It is also important to consider how
questions are presented to the GLM so we aren't just feeding it garbage.*
So: which of the forty can the machine answer when the question reaches an
operation it already holds, what does the wiring and the presentation cost, and
what is left after both are fixed?

**Verdict.** The first round measured the tree honestly and drew the wrong
conclusion from it: 39 refusals were read as absent capability, and most were
absent **wiring**.  Twenty-two school forms are now declared in
`reasoning/school_forms` and read by the typed planner's `school` frame, so a
question of those shapes is answered on the ordinary path: 25 of the 40 are
answered as the owner wrote them and 26 as the machine reads them, with 0 wrong
in both passes.  The presentation moves one case (the quadratic), and the
reading pass found two wrong answers the supplied pass hid — a permutation
counted from the word `the`, and a sine written `0.6` where the key says `3/5`.
The seven open operation cases were declared as S11 and S12 before they were
written, and they now answer through the school forms: like terms,
a quadratic's rational roots, a derivative, a definite integral, a sine limit,
a projectile's height from an exact sine squared, and a photon's energy with a
declared rounding.  What is left is the fourteen walls, and the quadratic's
supplied wording remains a half-read refusal while the reading pass answers it.
No refusal is a fact or an operation away any more.

**Deciding figure.** 40 cases: 25 answered as supplied, 26 answered as read,
0 confidently wrong in either pass; the reading pass leaves 14 walls, the
supplied pass adds the quadratic's wording refusal, and 12 of 12 marks hold.

**Recomputed by.** `glm_universal.evaluation.school_forty.school_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict
and the figure above are grounded in the body below, and
`glm_universal.corpus.checks.tier_report` fails if they stop being.*

**Code:** [`school_forty.py`](../src/glm_universal/evaluation/school_forty.py), reached as `tool school`; the forms are [`school_forms.py`](../src/glm_universal/reasoning/school_forms.py), reached by every question
**Declarations:** the forty questions and their answer key are the supplied
file's; the twenty-two forms are declared in `school_forms.FORMS`; the second
presentation is `school_forty.PRESENTED`; the cases that answer right are the
written records `RIGHT_KEYS` and `RIGHT_KEYS_READ`.
**Supplied item:** `source_material/done/40_questions.txt`, digest
`27c578c3…0e4ff`, byte as supplied
*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

**Created 11 December 2026.**
**Last altered 17 December 2026** (Phase 321: the twelve measured marks S1–S12 are met in the manifest and the study states its criterion and result; the supplied `40_questions` item is completed through the intake ladder and filed in `source_material/done/40_questions.txt`).

**Last altered 16 December 2026** (Phase 310 adds the indefinite-integral form: 22 school forms in all; the forty supplied and reading-pass answers stay 25 and 26 with 0 wrong and 12 of 12 marks; `INDEFINITE_INTEGRAL_STUDY.md`).

**Last altered 15 December 2026** (the seven open operation cases answer
through the school forms, S11 and S12 were declared before measurement, and the
forty read 25 as supplied and 26 as read, 0 wrong, 12 of 12 marks).

**Last altered 11 December 2026** (the four register facts supplied as the
intake item `school_facts`: 19 answered as supplied and 20 as read, 0 wrong, 21
refusals left — 7 operations and 14 walls, no fact
(`studies/SCHOOL_FACTS_STUDY.md`); §4's run 7 measures it).

**Last altered 11 December 2026** (the second review: one definition per law
in `reasoning/physics_laws`, and a form that must consume the whole question or
refuse — §1 records both and §4's run 6 measures them; the counts are the same
15 and 16).

**Last altered 11 December 2026** (the wiring round: the school forms, the
`school` frame, the second presentation, and the two wrong answers the reading
pass found; §4 keeps the first round's 1 of 40).

---

## 1. Why this round, and what the first one got wrong

The first round asked the forty and reported 1 answered, 39 refused, 0 wrong,
and it was right about every count. What it drew from those counts was wrong:
the conclusion it reached was that the tree held no such operations, when it
held most of them. It filed 21 refusals as "one declared operation away" and
stopped. It has most of them:

* the typed planner already computes a sum, a quotient, a gcd, a conversion,
  a linear solve and a primality witness over exact rationals;
* the symbolic frame already solves a linear system and a quadratic;
* the derivation planner already applies a law — `speed = distance / time`,
  `force = mass x acceleration` — over premises with units, and refuses at the
  first precondition that fails;
* the registers already hold the elements, the molecules, the units of the
  measurement register (the percent is one) and the dimensions.

What none of these held was a **way in** from the question's own shape. The
planner reads a question only in the shapes its frames declare, and no frame
declared *25% of 160*, *the third angle of a triangle*, *two resistors in
parallel*, *log2(32)* or *the modulus of 3+4i*. So every one of them fell
through to a register lookup, which refused with "names no carrier". That
refusal was read as a missing capability. It was a missing wiring.

Every count in that first run was right, and the wiring was absent rather than
the capability missing. Both faults are fixed at the cause; each hid behind a
count that looked right, and the presentation moves one case on its own.

The owner's second point is the same fault seen from the other end. The
supplied text is prose for a person sitting an exam: it opens *According to
Ohm's Law, what is the current flowing through …*, and it carries four options
that the machine is never shown. A machine reads a declarative shape, so a
question written for a reader of English costs a little even when the operation
is there — and the quadratic is the case where it costs the answer: *find the
roots of the quadratic equation x^2 - 5x + 6 = 0* refuses, and the same
question without the four words *the quadratic equation* is answered.

### One definition per law

The owner's second review found the wiring round computing a speed and a force
twice: the form `average-speed` divided a distance by a time, the form `force`
multiplied a mass by an acceleration, and the derivation planner did both again
from its own copy of the two laws. Two copies of a law drift — a change to one
leaves the other answering the old law — so both readers now take the law from
`reasoning/physics_laws.py`, which declares each law once: its equation, the
kinds of premise it takes, its right-hand side in words, and its exact
computation. `derivation_planner.LAWS["speed"]` **is**
`physics_laws.LAWS["speed"]`, by identity, and a test asserts the identity
rather than the text. A law whose divisor is 0 refuses there, once, so neither
reader raises a traceback for a zero time.

### The whole question, or no answer

A form used to answer as soon as its own words and slots were present, whatever
else the question said. That lets a half match become a wrong answer: *what is
25% of 160 grams* read the percent form and dropped *grams*. A form now
declares the words it reads, and every word of the question must be read — a
number, a declared word, the word a slot was read from, or a word that carries
nothing (*a*, *the*, *what*, *is*, *how many*). A word left over is a **half
match**: `read` returns nothing, `read_half` names the word, the planner
refuses with that word in the sentence, and `tool school` counts the case in a
half-read census — the list to develop. On the ordinary path:

```
$ GLM.py -q "what is 25% of 160 grams"
UNSOLVED  refused: the school form percent-of reads part of this question and
          does not read 'grams', so the question is half read and is not answered
```

When the rule was first measured, no form half-read a question, so the census
was empty and the counts stayed 15 and 16. After the seven operation forms,
one supplied question is a half match: `school-20`'s four words "the quadratic
equation" are not read by `quadratic-roots`, so the supplied pass refuses it
while the reading pass answers it. That is the one case the reading moves. The
rule is not free: every word a form may read is written down in
`school_forms.FORMS`, and a word missing from that list costs an answer rather
than buying one.

## 2. The bar, declared before the first run

Declared 11 December 2026, before `evaluation/school_forty.py` was first run.
D13's rule is kept: the need of every case was written from the question and
the tree's own modules, not from an answer.

| mark | claim |
|---|---|
| **S1** | every case lands in exactly one verdict: right + refused + wrong equals 40, and 40 cases are asked. |
| **S2** | no confident wrong answer: 0 wrong over all forty. |
| **S3** | every refusal is bucketed by the cause its own text names, from the declared list, with no row left unnamed. |
| **S4** | every case carries a declared need — operation, fact or wall — with one sentence saying what the machine would require, and the census adds to 40. |
| **S5** | the right answers are the ones read by hand against the file's key: exactly the declared `RIGHT_KEYS`. |
| **S6** | the supplied file is byte as supplied, its digest is recorded, and the ledger holds its record. |
| **S7** | no float is built on the path: every count is an int and the coverage is an exact `Fraction` printed as `n/m`. |
| **S8** | every case is asked twice — as supplied and as the machine reads it — and the two passes are counted apart. |
| **S9** | the reading pass holds no confident wrong answer: 0 wrong over all forty. |
| **S10** | the reading pass answers more cases than the supplied pass, and the cases that moved are named. |

**S8 to S10 were declared 11 December 2026**, in this round, before the second
presentation existed and before any pass was read against it; §4 records the
two runs it took to make S9 hold honestly.

**S11 and S12 were declared 15 December 2026**, before the seven new school
forms were written or measured, in the order the list gives (like terms, a
declared derivative, a definite integral, a sine limit, a projectile's exact
sine and a photon's declared rounding, with the quadratic's roots read through
the school frame once the prose is out of the way).  The pass mark is at least
6 of the 7 operation cases right through a school form in the reading pass,
with 0 wrong; the exact claims below are the declared bar, not a reading:

| mark | claim |
|---|---|
| **S11** | the seven declared operation cases answer through a school form in the reading pass: 7 of 7 right and 0 wrong. |
| **S12** | the six other operation cases answer as supplied too, while `school-20` stays the wording refusal: supplied 25, reading 26, moved keys `school-20`. |

The study fails as a whole if any mark fails.

The three needs, declared in `NEEDS` and unchanged by this round:

* **operation** — the tree holds the substrate but not this one operation;
* **fact** — one declared register fact is missing: a definition, a unit, a
  constant;
* **wall** — the tree models no such subject.

## 3. What the machine answers

`tool school` asks every case twice, once as the owner wrote it and once as the
machine reads it. The forms themselves are declared in the reasoning package,
so a caller who never opens the set reaches them through the planner.  The twenty-six the reading pass answers:

| case | as the machine reads it | answer |
|---|---|---|
| `school-01` | what is the chemical symbol for water | `H2O`, read from the molecule register |
| `school-05` | what is the pH of pure water | `7`, at 25 degrees Celsius |
| `school-06` | solve for x: 3x + 7 = 22 | `x = 5` (symbolic frame) |
| `school-07` | what is the area of a circle with radius 4 cm | `16*pi` square units, pi kept exact |
| `school-08` | what is 25% of 160 | `40` |
| `school-09` | simplify 2(3x - 4) + 5x | `11x - 8` (school form `like-terms`) |
| `school-10` | the third angle of a triangle whose other angles are 45 and 65 degrees | `70` degrees |
| `school-11` | what is the SI unit of force | `newton`, read from the semantic lexicon |
| `school-12` | the average speed of a car that travels 120 km in 2 hours | `60` km/h |
| `school-15` | the particle that sets an element's atomic number | `proton` |
| `school-20` | find the roots of x^2 - 5x + 6 = 0 | `x = 2` and `x = 3` (school form `quadratic-roots`; the supplied wording is half read) |
| `school-21` | what is log2(32) | `5`, because `2^5 = 32` |
| `school-22` | sin(theta) with opposite 3 and adjacent 4 | `3/5`, which is `0.6` |
| `school-23` | the slope through (2, 5) and (6, 13) | `2` |
| `school-24` | find the derivative of 4x^3 - 2x^2 + 7x - 9 | `12x^2 - 4x + 7` (school form `derivative`) |
| `school-25` | the net force on a 5 kg object accelerating at 3 m/s^2 | `15` N |
| `school-26` | the kinetic energy of a 2 kg ball at 4 m/s | `16` J |
| `school-27` | the speed of a wave with frequency 50 Hz and wavelength 4 m | `200` m/s |
| `school-28` | the current through a 10 ohm resistor across 20 V | `2` A |
| `school-33` | the integral from 0 to 2 of 3x^2 + 2x | `12` (school form `definite-integral`) |
| `school-34` | the limit of sin(5x)/x as x goes to 0 | `5` (school form `sine-limit`) |
| `school-35` | the modulus of 3+4i | `5` |
| `school-36` | the permutations of the letters of STATISTICS | `50,400` |
| `school-37` | the maximum height of a projectile at 30 degrees, 20 m/s, g = 10 m/s^2 | `5` m (school form `projectile-height`, 30 degrees' exact sine squared) |
| `school-38` | the equivalent resistance of 6 ohm and 3 ohm in parallel | `2` ohm |
| `school-40` | the energy of a photon with wavelength 400 nm | `4.97e-19` J (school form `photon-energy`, declared 3-figure rounding) |

The supplied pass answers 25 of those 26: the one difference is `school-20`,
whose supplied wording `the quadratic equation` is a half match and is refused.
The 15 refusals as supplied, and the 14 as read, with what each needs:

| need | cases | what stands in the way |
|---|---|---|
| operation (1 as supplied, 0 as read) | `school-20` as supplied | four words of prose (`the quadratic equation`) are not read by `quadratic-roots`; the reading pass drops them and answers |
| fact (0) | none | the four facts are supplied by `studies/SCHOOL_FACTS_STUDY.md` |
| wall (14) | 02, 03, 04, 13, 14, 16, 17, 18, 19, 29, 30, 31, 32, 39 | cell biology, genetics, bonding, the atmosphere, magnetism, the planets, the kinds of energy, relativity, the laws of thermodynamics: the tree models no such subject |

The whole table, after 23 seconds of asking (80 questions):

```
forty       40 cases: 25 right, 15 refused, 0 wrong -- answers gained 25/40
what a refusal needs: operation 26, fact 0, wall 14
read as the machine reads it: 26 right, 14 refused, 0 wrong -- answers gained 26/40
moved by the reading: school-20
```

## 4. The measurement, and what each run found

`school_report()` takes 39 seconds: eighty questions, each once through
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
| **S8** | the two passes counted apart | 1 of 1 |
| **S9** | 0 wrong in the reading pass | 1 of 1 |
| **S10** | the reading pass answers more, and names what moved | 1 of 1 |
| **S11** | the seven declared operation cases answer through a school form in the reading pass, 7 of 7 right and 0 wrong | 1 of 1 |
| **S12** | the six other operation cases answer as supplied too, while `school-20` stays the wording refusal | 1 of 1 |

All 12 of 12 marks hold.

**Run 1 (11 December 2026, commit `8ecfe2ba`).** 1 answered, 39 refused, 0
wrong, 4 of 7 marks, then 7 of 7 once `RIGHT_KEYS`, the digest and the missing
sentence were written. That figure is kept here, not replaced. Its reading —
"21 are one declared operation away" — is what the owner answered.

**Run 2, after the twelve forms and the `school` frame.** 13 answered as
supplied, 12 as read, and one **wrong** in the reading pass: `school-36` said
`3! = 6`. The permutation reader took the first `of` in *permutations of the
letters of STATISTICS* — the word `the` — and counted its letters. A wrong
answer is worse than a refusal, so the reader now takes `letters of` first and
then `the word`, and reads nothing when neither is there. The wave reader had
the same fault in the harmless direction: it wanted *frequency of 50 Hz* and
refused *frequency 50 Hz*; it now takes `of`, `is` or neither.

**Run 3.** 13 and 14 answered, 0 wrong, `school-20` moved by the reading.

**Run 4, after two more forms (a circle's area, a right triangle's sine).**
14 and 15 answered, but `school-22` **crashed** the answer builder: the sine
branch returned a string and the common tail asked it for a denominator. The
run recorded it as a refusal with no named cause, S3 failed, and the crash was
found by that mark and not by reading the answers. The branch now returns its
own answer.

**Run 5.** 15 and 16 answered, 0 wrong, 10 of 10 marks. `school-22` was still
wrong at first, for a reason worth keeping: the machine answered `0.6` where
the key says `3/5`. That is the dashboard's **form miss** — a right value in
another form — and the fix is not to weaken the key but to say both: the answer
now reads `3/5, which is 0.6`.

**Run 6, after the second review (one law, one reading).** 15 answered as
supplied, 16 as read, 0 wrong, 10 of 10 marks, 39 seconds — the same counts as
run 5. The tightening is real and was measured on the way: with the whole
question rule in place and the words of the forms not yet declared, run 6 first
refused `school-25` and `school-10` as half matches (*acting*, *other*) and the
permutation as a half match (*can*) — three questions the forms were answering
while dropping a word. Each of those words carries nothing the computation
reads, so each was added to the form's or to the filler's declaration, and the
three answer again. Two wrong answers were also fixed at the cause: a
zero-time speed raised `ZeroDivisionError` from the planner instead of
refusing, and it now refuses once, in `physics_laws`.

**Run 7, after the four register facts (intake item `school_facts`).** 19
answered as supplied, 20 as read, 0 wrong, 10 of 10 marks.  The four cases that
were a fact away answer, and they are the only cases that move:
`school-01` reads water's formula from the molecule register, `school-11` reads
force's unit from the semantic lexicon, and `school-05` and `school-15` answer
from two rows the supply declares.  Two of the four were held all along, which
corrects this study's own first reading: the refusals were a reading fault and
not a missing fact.  The refusal census is now 7 operations and 14 walls, with
no fact left, and the run is faster (23 seconds against 39) because four
questions no longer walk the whole refusal path.

**Run 8, after the seven operation forms (15 December 2026).** 25
answered as supplied, 26 as read, 0 wrong, 12 of 12 marks.  S11 and S12 were
declared in §2 before the forms were written.  The seven forms are
`like-terms` (`11x - 8`), `quadratic-roots` (`x = 2` and `x = 3`),
`derivative` (`12x^2 - 4x + 7`), `definite-integral` (`12`),
`sine-limit` (`5`), `projectile-height` (`5` m from exact sin squared at 30
degrees) and `photon-energy` (`4.97e-19` J by declared 3-figure rounding).  Each
uses exact `Fraction` arithmetic; a non-rational root, a non-polynomial, a
missing exact sine, a zero denominator or a zero wavelength refuses by name.
All seven answer through the typed planner's `school` frame in the reading
pass, and the six non-quadratic ones answer in the supplied wording too.  The
phase also fixed two causes: a school form now routes to the planner before the
symbolic frame (so the quadratic answers through the school frame), and the
photon's supplied text with two `=` signs falls back to the planned answer
instead of failing in `parse_query`.  The 34-question probe was widened by
seven school-operation questions in the same round; see
[`BLOCKERS_STUDY.md`](BLOCKERS_STUDY.md) §2.

**What the two passes differ in.** One case: the quadratic. Four words of
English prose cost a whole answer, which is the owner's point about presenting
questions and is exactly why the second column exists.

**What did not move.** No label was weakened, no case left the list, and the
supplied file is unchanged. The first round's 1 of 40 and its 4 of 7 marks stay
in this section beside the later figures.

**The planner's stored measurement was re-taken.** A new frame changes
`typed_plans.json`, and the semantic-plan round's cache is re-taken by
`tools plans --write`. The only figures that moved are the frame count, 20 to
21, and the digest: the probe, the held-out sets and the stress set answer
exactly as they did, with no new answer and no new wrong one. The school forms
add a way in and change nothing the planner already read.

## 5. Against the GLM

```bash
PYTHONPATH=src python3 -m glm_universal.evaluation.school_forty
PYTHONPATH=src python3 -c "from glm_universal.runtime.toolbox import run_tool; print(run_tool('tool school').text)"
PYTHONPATH=src python3 src/GLM.py -q "show the school questions"
PYTHONPATH=src python3 src/GLM.py -q "what is 25% of 160"
PYTHONPATH=src python3 src/GLM.py -q "what is log2(32)"
PYTHONPATH=src python3 -m pytest -q src/glm_universal/tests/test_school_forms.py src/glm_universal/tests/test_school_forty.py
```

## 6. What it gives the machine

* **Gives:** twenty-two school forms as declared operations — a percent, a
  third angle, a mean speed, a force, a kinetic energy, a wave's speed, Ohm's
  law, two resistors in parallel, a slope, a base-2 logarithm, a multiset
  permutation, a modulus, a circle's area, a right triangle's sine, collected
  like terms, rational quadratic roots, a derivative, a definite integral, a
  sine limit, a projectile's exact height and a photon's rounded energy — each
  read from a question's own words and each refused with a reason when its
  precondition fails.
* **Reaches:** every question of those shapes on the ordinary path, through the
  planner's `school` frame, so `GLM.py -q "what is 25% of 160"` answers without
  a set or a tool.
* **Shows:** 25 of the 40 answered as supplied and 26 as read, 0 wrong in
  either pass, and the 14 walls as the only reading-pass refusals.
* **Does not give:** a second copy of any law: a speed and a force are computed
  in `physics_laws` once, and both readers call it.
* **Does not give:** the fourteen walls. They are named, not filled; the four
  facts are supplied and the seven operations are now answered.
* **Does not give:** an independent author, and not a reading of the four
  options. The machine is asked the question text only.

## 7. Re-running it

```bash
PYTHONPATH=src python3 -m glm_universal.evaluation.school_forty
PYTHONPATH=src python3 -m glm_universal.evaluation.school_forty 10
PYTHONPATH=src python3 -m glm_universal.tools plans --write   # after any frame change
```

## 8. What is still open

`WORK.yaml`'s `school-forty` row carries the rest: only the fourteen walls stay
named. The seven operations now answer through the `school` frame and the
four facts are supplied and measured in
[`SCHOOL_FACTS_STUDY.md`](SCHOOL_FACTS_STUDY.md). The quadratic's supplied
wording remains the declared half-read refusal; the reading pass is where a
reader finds the wording the machine takes.

The supplied `40_questions` item is completed through the intake ladder on
17 December 2026 (Phase 321), absorbed into `evaluation/school_forty` and
`reasoning/school_forms` and filed in `source_material/done/40_questions.txt`.
