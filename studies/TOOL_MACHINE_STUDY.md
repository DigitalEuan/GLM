# The machine works the tools out — convergents, nearest fractions, gate moves and the Leech kissing number computed in GLM-BAT

## Tier 0 — the coarse read

**Question.** Can GLM-BAT compute the 44 steps of the stepwise planner's answered chains that Phase 160 left carried — tool answers (convergents, continued-fraction terms, nearest fractions, gate moves), a conversion, axiom steps, and `choose` and `first` steps — from definitions and checked witnesses rather than repeating the planner's values, and count the Leech kissing number from the Golay code's generator?

**Verdict.** Yes. The batch machine no longer repeats any step of an answered chain: it computes each one from definitions, checks every witness it is offered, and counts the Leech kissing number from the Golay code's generator.

**Deciding figure.** 8 of 9 marks and L1, 1 of 1 amended (F1′); carried steps 44 → 0; 174 of 174 chains admitted and read back; held-out control 2,785 of 2,785 admitted, 215 tool refusals unwritten; the Leech kissing number 196,560 counted from the generator rows (759 octads); F1 699 of 702 at the first measurement, 702 of 702 asked off and on in the same run.

**Recomputed by.** (hand-written argument; nothing to recompute)

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 31 October 2026. Reconstructed 31 October 2026 from the round records; the original was lost in the October 2026 reorganisation.* The original was written on 19 October 2026 (the date of the Phase 163 record); its pre-registration (§§0–6) was written before the measurement, and one amendment (F1′, §3.1) was declared after the first measurement and before the second.

> **How this reconstruction was made.** From the Phase 163 record of
> [`MASTER_PLAN.md`](../MASTER_PLAN.md), the "machine works the tools out" row
> of [`SYSTEM.md`](../SYSTEM.md), §20.37 of
> [`GLM_ACADEMIC_PAPER.md`](GLM_ACADEMIC_PAPER.md), To-Do item 2 of
> [`STATUS.md`](../STATUS.md), the row of `tests/README.md` for
> `test_tool_machine.py`, the handler `_tool_machine` of `tools.py` (one line
> per mark, which gives each mark's subject), the docstring of
> `reasoning/tool_machine.py`, the line of §7.4 that
> [`PI_MACHINE_STUDY.md`](PI_MACHINE_STUDY.md) quotes, and the stored
> measurement `reasoning/_data/tool_machine_study.json` (§7.5). The marks'
> exact wording and thresholds were not recorded anywhere that survived; §5
> gives their subjects. No figure appears that those records do not give.

## 0. What this document is

A study for Phase 163, taken from the owner's plan of 19 October 2026
(`source_material/GLM_19OCT26_1.md`, Part II.2, the rest; `STATUS.md` §2.1
item 2), with the owner's note for this iteration: the GLM is to reason, not
repeat — no look-up dictionary — using the MOG, Golay and Leech structure where
it works.

After Phase 160 ([`FOLD_MACHINE_STUDY.md`](FOLD_MACHINE_STUDY.md)), 44 steps of
the stepwise planner's answered chains were still carried — written into the
GLM-BAT program as the planner's value, so the machine repeated them: tool
answers (convergents, continued-fraction terms, nearest fractions, gate
moves; [`TOOL_VALUES_STUDY.md`](TOOL_VALUES_STUDY.md),
[`TOOL_VERDICTS_STUDY.md`](TOOL_VERDICTS_STUDY.md)), a conversion, axiom steps
whose inputs it did not hold as numbers, and `choose` and `first` steps whose
inputs are verdicts.

## 1. What was built

* **`RequestProject/GLM/ToolMachine.lean`** (no `sorry`; standard axioms):
  Euclid's algorithm on the two ends of an enclosure emits only terms of every
  number between them (`lockstep_certified`, `euclidTerms_eq`); the convergent
  recurrence (`convRun_eq`); enclosures of `π` (Mathlib's twenty-digit bounds,
  `pi_enclosure`), `e` (the series loop and its error bound, `eT_div`,
  `e_enclosure`) and `√m` (a checked integer root, `sqrt_enclosure`); the
  Farey certificate of a nearest fraction (`between_of_ends`, `side_of_ends`,
  `nearest_of_nearer`); Toffoli and Fredkin by arithmetic on bits and a sound
  breadth-first search (`gateArith_spec`, `machineDist_sound`).
* **`RequestProject/GLM/LeechMachine.lean`** (no `sorry`; finite checks by
  `native_decide`): the Gray-code walk over the 4,096 Golay messages, one
  generator row a step (`gray_step`, `gray_nodup`), counts 759 octads and
  4,096 codewords (`machine_octads`, `machine_codewords`), and
  `128·octads + 4·276 + 24·codewords = 196,560`
  (`leech_kissing_from_census`).
* **`glm_universal/reasoning/tool_machine.py`** (switch `ON`): the GLM-BAT
  subroutines for each, hooked into `planner_ladder.chain_program`. A real is
  held as an enclosure of two fractions, and Euclid's algorithm runs on both
  ends at once: a term is written only while the two quotients agree, and then
  it is a term of every number between them. A nearest fraction with a bounded
  denominator comes with a Farey certificate the machine checks itself, a gate
  count with a breadth-first search over bit masks. The Golay census
  subroutine is written from `substrate.mog.GolayCode.B`, the code's
  generator, never from its census. An axiom's `^` is read as the power it
  means.
* **The measurement.** `glm_universal/reasoning/tool_machine_study.py`;
  `tools tool-machine [--write] [--baseline] [--json]`; stored in
  `reasoning/_data/tool_machine_study.json` (the first measurement kept as
  `tool_machine_study_first.json`).

## 2. The control

A **held-out control** of 3,000 tool questions outside the evaluation: every
answer the tool gives must be admitted by the machine, a lie at each must be
refused, and every question the tool refuses must stay unwritten.

## 3. What is not claimed

Reals other than `π`, `e` and `√m`, and tools other than the five computed,
stay carried; `π` is a declared enclosure (Mathlib's proved bounds), not a
series the machine sums; of the Leech shells only the minimal one is counted,
and the shapes rule that turns the census into 196,560 is declared, not
derived (Phase 164, [`LEECH_SHELLS_STUDY.md`](LEECH_SHELLS_STUDY.md), proved
it). The witness for `√m` is offered, then checked by squaring.

### 3.1 The amendment (F1′)

Declared after the first measurement and before the second. **F1 was missed**
at the first measurement: 699 of 702 recorded texts kept their text, because
the three corpus cases had moved with the documents committed between the
baseline and the measurement — not with the machine. **F1′** asks the frozen
path's question with the switch off and on **in the same run**, so that the
documents cannot move between the two readings.

## 4. Faculties

*Derivation:* every step of an answered chain is now derived by the machine.
*Refusal:* a step whose certificate fails stops the machine. No answer moved
(F1′).

## 5. The marks

Subjects as the round's instrument prints them (`tools.py`, `_tool_machine`);
the exact thresholds were not recorded.

| mark | what it measures |
|---|---|
| **L1** | `ToolMachine.lean` and `LeechMachine.lean` state their theorems with no `sorry` |
| **T1** | carried steps with the switch off and on, and the steps newly computed, by category |
| **T2** | chains admitted by the machine, and read back |
| **T3** | a lie at each newly computed step found at its own step |
| **T4** | a moved square-root witness stops the run |
| **T5** | column 3 (the scripts) and their mutants rejected |
| **K1** | the held-out control: admitted, lies refused, tool refusals left unwritten |
| **G1** | the Leech kissing number from the Golay census: texts admitted, lies found, the shells it does not count kept carried, machine steps |
| **P1** | the largest program and the most machine steps |
| **F1** | the frozen path: every recorded text with the same status and the same text |

## 6. How it is measured

`python3 -m glm_universal.tools tool-machine` reads the stored measurement;
`--write` re-takes it, `--baseline` re-takes the frozen path's baseline with
the switch off. Tests: `tests/test_tool_machine.py` (7), run by hand: 7 of 7
passed (pytest was not installed).

## 7. What came out

### 7.1 The marks

| mark | recorded result | outcome |
|---|---|---|
| **L1** | both files built with no `sorry` | met |
| **T1** | carried steps 44 → 0: convergents 21, continued-fraction and nearest-fraction verdicts 2 + 2, gate verdicts 4, gate moves 1, axiom 7, `choose` 3, `first` 3, conversion 1 | met |
| **T2** | 174 of 174 chains admitted and read back | met |
| **T3** | 20 of 20 lies found at their step | met |
| **T4** | a moved square-root witness stopped 2 of 2 runs | met |
| **T5** | column 3 20 of 20, mutants 40 of 40 | met |
| **K1** | 3,000 tool questions: 2,785 answered by the tool, 2,785 of 2,785 admitted, 2,785 lies refused, 215 tool refusals unwritten | met |
| **G1** | 4 of 4 texts admitted, lies found, about 164,000 machine steps; the norm-6 shell kept carried | met |
| **P1** | largest program 1,783 lines | met |
| **F1** | 699 of 702 at the first measurement (the three corpus cases moved with the documents) | missed |
| **F1′** | asked off and on in the same run, 702 of 702 | met |

**8 of 9 marks and L1, 1 of 1 amended.**

### 7.2 What this answers

Yes. The batch machine no longer repeats any step of an answered chain: it computes each one from definitions, checks every witness it is offered, and counts the Leech kissing number from the Golay code's generator. Given only the code's twelve generator rows, the machine walks its 4,096 codewords one row-flip at a time, counts 759 octads, and forms `128·759 + 4·276 + 24·4096 = 196,560`.

The first attempt read an axiom's `^` as Python's exclusive-or with the wrong
precedence; the machine's own drift check refused four chains, and the reading
was corrected before the measurement.

**What it invalidated.** The new files made nine stored measurements stale
(`runtime/toolbox.py`, `planner_ladder.py` and the new Lean files are in their
digests); all were re-taken: `carried-read` (12 of 12), `fold-machine` (its
study measures with the tool machine off; F1 then 693 of 702 against the Phase
160 baseline, recorded in [`FOLD_MACHINE_STUDY.md`](FOLD_MACHINE_STUDY.md)
§7.5), `planner-ladder` (7 of 7, after `ties-ladder-frozen`, 7 of 7),
`address-read`, `answering-question` (8 of 10, as before), `budget-reading`
(8 of 8), `nearest-address` (7 of 7) and the Lean citation reference. The
evaluation's pinned Lean counts (`report-relay`, `report-anonymous`) did not
move. The test-file sign-off was still owed (pytest not installable).

### 7.3 How it was used next

Phase 164 ([`LEECH_SHELLS_STUDY.md`](LEECH_SHELLS_STUDY.md)) derived the shapes
rule this round declared and counted every shell; Phase 166
([`PI_MACHINE_STUDY.md`](PI_MACHINE_STUDY.md)) took the first line of §7.4.

### 7.4 What is left

* *`π`'s enclosure is a declared constant (Mathlib's proved bounds), where a
  series the machine sums would make it computed like `e`* (the line Phase 166
  quotes and took).
* ~~The origin shell (norm 0, tool key 0), the one `tool llvq` shell row
  GLM-BAT does not count~~ (it counts the minimal shell, and since Phase 230
  the second: §7.4.1; since Phase 357 the third: §7.4.4; since Phase 358 the
  fourth: §7.4.5; since Phase 359 the fifth: §7.4.6; since Phase 363 the
  origin: §7.4.7). The tool catalogues no positive shell beyond the fifth.
* The census cached by digest: a kissing-number question costs machine steps.
  *Re-read 12 December 2026 (Phase 229):* the program the tree generates halts
  after **327,534** steps in both the plain and the jumped reading, so the
  *about 164,000* this section was written with is not reproduced. The census
  now sums the parity block's weight once a row instead of once a set bit and
  drops the dodecad counter nothing reads (`reasoning/tool_machine.py`,
  `_PARITY_SUM`), and the same question then costs **253,816** -- 73,718 fewer
  steps, 22.5 % of the cost, with the census and the kissing number unchanged.
  The stored readings that record a step count are not re-taken: the owner
  holds the re-takes.
* The typed planner's plans said as GLM-BAT (ordering and extremum, linear,
  Bezout, factorise, substrate facts).

*Last altered 18 December 2026 (Phase 359: §7.4.6 new -- GLM-BAT counts the
fifth Leech shell, 34,417,656,000 from the same census).*

*Last altered 18 December 2026 (Phase 358: §7.4.5 new -- GLM-BAT counts the
fourth Leech shell, 4,629,381,120 from the same census, whose weight-16 counter
it reads when a rule asks for it).*

*Last altered 18 December 2026 (Phase 357: §7.4.4 new -- GLM-BAT counts the
third Leech shell, 398,034,000 from the same census, by a rule worked out from
the definition; 131,038 steps in a plan, the same as the second shell).*

*Last altered 13 December 2026 (Phase 230: §7.4.1 new -- GLM-BAT counts the
second Leech shell, 16,773,120 from the same census, by a rule worked out from
the definition; 262,010 steps in the program, 131,038 in a plan).*

*Last altered 12 December 2026 (Phase 229: §7.4's census cost re-read -- 327,534
steps before the cheaper census, 253,816 after, the census unchanged).*

### 7.4.1 The second shell, counted by the machine (Phase 230)

**What is counted now.** `tool llvq` catalogues six shells, from the origin to
the 34,417,656,000 vectors of norm 48, and `reasoning/leech_shells.py` counts
every one from the Golay code's weight census. GLM-BAT counted the minimal
shell only (`entry shell_counts 16` → 196,560). It counts the second shell
too: `entry shell_counts 24` → **16,773,120**, worked out from the code's own
generator rows, and in a plan that step is computed, not carried.

**The rule, worked out from the definition.** The definition (Conway's
construction from the code, coordinates scaled by √8) splits the lattice's
vectors by parity, and the vector's residue pattern on the codeword decides
the count. For the second shell the sum of squares is 48, and the arithmetic
is short:

* *Odd parity* — every coordinate is odd, so each is at least 1 in absolute
  value; the excess is 8 for ±3 and 24 for ±5, and the total excess is 24. So
  either three coordinates are ±3 or one is ±5.
  * Three ±3: −3 sits on the codeword and +3 off it, so `a` on-codeword and
    `3 − a` off-codeword coordinates give `C(w,a)·C(24 − w, 3 − a)` patterns,
    all at the class 4 mod 8 the definition asks for; summed over `a` this is
    `C(24,3) = 2024` (Vandermonde), for every weight `w`.
  * One ±5: `w` positions on the codeword take +5 and `24 − w` off it take
    −5, both at the class the definition asks for, so `24` patterns.
  * The odd part is `2024 + 24 = 2048` on **every** codeword.
* *Even parity* — a codeword coordinate is ≡ 2 mod 4 and non-zero, an
  off-codeword one is 0 or ±4. So `w = 16` and `w = 24` are too long
  (16·4 > 48); `w = 0` has only three ±4, sum 12 ≡ 4 mod 8 where 0 is asked
  for, so 0; and `w = 8` is eight ±2 (32) with one ±4 (16), where the class
  asks for an odd number of +2 — `2^7` of the `2^8` sign patterns, times the
  16 off positions and their two signs, `128·32 = 4096`; `w = 12` is twelve ±2
  and nothing else, where the class asks for an even number of +2, so
  `2^11 = 2048`.
* The second shell is therefore
  `4096·759 + 2048·2576 + 2048·4096 = 3,108,864 + 5,275,648 + 8,388,608 = 16,773,120`
  — 4096 per octad, 2048 per dodecad, 2048 per codeword.

The rule is not read from a table: it is the definition's count at each of the
five weights the code has, and those five are the whole census, so the check
over them is a complete check (`tests/test_tool_machine.py`). `GLM-BAT` writes
it as one line, `4096*YN8 + 2048*YN12 + 2048*YNALL`, and checks the three
counters the line reads.

**The marks, declared before the run** (D13). The per-weight counts were read
first, as exploration; the rule was then worked out and the marks below
written before the machine's program was run.

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | the machine reaches the second shell from the census alone | halts, exit 0, output `16773120/1` | met: **131,009** steps in one walk (262,010 with the definition appended, two walks; see the cost below) |
| **T2** | the census it walks is the code's | 4,096 codewords, 759 octads, 2,576 dodecads, checked in the program | met: exit 0, no check fired |
| **T3** | the rule is the definition's count at every weight, parity by parity | 5 of 5 for each parity | met |
| **T4** | the rule is complete and sums to the shell | 5 weights = the census; total = `shell_count(3)` = 16,773,120 | met |
| **T5** | a plan reaches it within the stage budget | halts and admits, at most 200,000 steps | met: **131,038** steps |
| **C1** | a claim one below is refused (control) | not admitted | met |

**The cost, and why two numbers are quoted.** A run costs one walk of the
census or two, and which one is the *program's* shape, not the machine's work.
The census is a subroutine: `CALL :GOLAY` walks the 4,096 codewords and
`EXIT /B 0` returns. A program that ends with the definition appended walks
the code a second time, because after its last statement execution falls into
`:GOLAY`. Measured on 13 December 2026:

| program | walks | steps | output |
|---|---|---|---|
| the second shell, `EXIT /B 0` before the census | 1 | **131,009** | `16773120/1` |
| the second shell, the definition appended | 2 | **262,010** | `16773120/1` |
| the kissing number, `EXIT /B 0` before the census | 1 | **126,911** | `196560/1` |
| the kissing number, the definition appended | 2 | **253,816** | `196560/1` |

So one walk of the second shell costs **4,098** more than one walk of the
kissing number: 4,096 for the line that counts the dodecads (one per codeword)
and 2 for the two checks the second shell's line reads, which run once, not
once a walk. The weight-12 counter is written only into a program that reads
it, so the kissing number's cost does not move.

The one-step plan costs **131,038**: the plan writes the step's own lines and
returns, so its census is walked once, and the 29 steps above the 131,009 are
the plan's own (the pair copy and the verdict).

**The two earlier records counted different numbers of walks.** The program as
Phases 163 to 228 built it halts after **327,534** steps with the definition
appended and after **163,770** with `EXIT /B 0` before it. So the record's
*about 164,000* is that program's **one-walk** cost, and Phase 229's 327,534
and 253,816 are **two-walk** costs. The cost never grew; the two measurements
counted different things. Phase 229's saving is the same either way: 163,770 →
126,911 is 36,859 fewer per walk, 22.5 %. `STATUS.md` §2.1 item 2 and
`WORK.yaml` now say so, and the Phase 229 and 230 blocks of `MASTER_PLAN.md`
carry the correction.

**Not claimed.** The rule is worked out and checked here; it is not proved in
Lean, and no Lean file is written for it. The shells beyond the second are
still counted by the tool and not by the machine. The stored readings that
record a step count are not re-taken: the owner holds the re-takes.

*Last altered 13 December 2026 (Phase 231: §7.4.2 new -- the golden ratio
enclosed by the machine, and the questions about it worked out; §7.4.1's cost
corrected to one walk and the two-walk confusion of the earlier records
resolved).*

### 7.4.2 The golden ratio, enclosed by the machine (Phase 231)

**What changed.** `reasoning/tool_machine.py` enclosed π, `e` and `sqrt(m)`,
and every other real sent the step back to the planner as carried. The golden
ratio is now enclosed too: `phi`, `φ` and `golden ratio` all read, and the
machine works it out from its definition `(1+sqrt(5))/2` — the integer root of
five checked by squaring, as for any square root, then the enclosure
`(M + a)/(2M)` below and `(M + a + 1)/(2M)` above, of width `1/(2M)` or
`5·10^-31`, narrower than the square root's `10^-30`.

**The marks, written before the run that reads them.** The change was first
tried on the two questions below; the marks were then written and re-read on a
fresh run.

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **P1** | the machine certifies the golden ratio's terms | phi's first six terms, each 1 | met: one step, **250** steps, exit 0 (**254** after the review, §7.4.3) |
| **P2** | the enclosure is a check, not a stored constant | a moved root stops the run | met: exit 2, not admitted |
| **P3** | no step of a golden-ratio question is carried | 0 carried on both questions | met: 36 of 36 computed (was 18 carried) at **6,615** steps; 2 of 2 on the ``+ 1`` question at **187** steps (**6,432** and **191** after the review, §7.4.3) |
| **P4** | no answer moves | 2584/1597 and 3, as before the change | met |
| **P5** | the names read | phi, φ and golden ratio | met |

**Not claimed.** The halving `(1+sqrt(5))/2` has no theorem of its own;
`GLM.ToolMachine.sqrt_enclosure` covers the root check only. Real numbers
other than π, `e`, φ and `sqrt(m)` stay carried, and the shells beyond the
second stay with the tool.

*Last altered 13 December 2026 (Phase 232).*

### 7.4.3 The review of Phase 231, and what it simplified (Phase 232)

**Three things were checked with fresh eyes, and two of them changed.**

* *One site checks a root.* Phase 231's golden-ratio branch wrote its own copy
  of the square-root witness check: the same seven lines, with `5 * M * M`
  where the square root has `m * M * M`. That copy is gone. `_sqrt_lines` is
  now the one place the machine checks a root, and the golden ratio calls it
  and halves the enclosure.
* *An enclosure is written once per program.* Every step used to write the
  enclosure again, so the 36-step golden-ratio question checked the root of
  five 18 times. `_enclose` records what a program has enclosed and a later
  step about the same real reads the four variables: nothing between two steps
  writes them.
* *Two shells walk the code once.* The same held for the census: a program
  asking two shells called `:GOLAY` twice. The first shell now calls it and a
  later one reads the counters (`_census_line`).

The third name, `φ`, was kept beside `phi` and `golden ratio`, as `π` sits
beside `pi`; nothing else was added.

**Marks, read after the change** (the change was made first, as a review, and
the marks were then read on it):

| mark | what it asks | read |
|---|---|---|
| **V1** | one site checks a root | met: `_sqrt_lines`, called by both branches |
| **V2** | an enclosure is written once per program | met: the 36-step question costs **6,432** steps, not 6,615 |
| **V3** | two shells in one program walk the code once | met: **131,071** steps, both steps computed, admitted within the 200,000-step budget (two walks would not fit) |
| **V4** | no answer moves | met: 2584/1597, 3 and 103993/33102, as before |
| **V5** | a moved root still stops the run | met: exit 2, not admitted |
| **V6** | a one-shell plan costs what it cost | met: 126,940 (norm 16) and 131,038 (norm 24), unchanged |

**What it cost.** The ``+ 1`` question went from 187 to **191** steps: the
halving is four lines of its own, where Phase 231 folded two of them into the
root's lines. The trade is four steps on a program that encloses the golden
ratio once against 183 on the 18-step question, and seven lines of duplicated
witness check removed from the module.

*Last altered 13 December 2026 (Phase 232).*

### 7.4.4 The third shell, counted by the machine (Phase 357)

**What is counted now.** `tool llvq` counts the third shell too, from the Golay
code's weight census: 398,034,000 vectors of the tool's norm 32 (sum of
squares 64), as `reasoning/leech_shells.py` counts it from the definition.
GLM-BAT counted the minimal shell and, since Phase 230, the second; it counts
the third now (`entry shell_counts 32`), worked out from the code's own
generator rows, and in a plan that step is computed, not carried.

**The rule, worked out from the definition.** For the third shell the sum of
squares is 64. The pattern counts per codeword of weight `w` were read first
as exploration (`leech_shells.pattern_count`); the rule below was then worked
out and the marks written before the machine's program was run.

* *Odd parity* — every coordinate is odd, so each is at least 1 in absolute
  value and the excess is 8 for ±3, 24 for ±5 and 48 for ±7, summing to 40.
  The count is the same on every codeword: **48,576**.
* *Even parity* — the count depends on the weight of the codeword: **170,064**
  on the zero word, **62,464** on an octad (w = 8), **49,152** on a dodecad
  (w = 12), **32,768** on a weight-16 word and 0 on the all-ones word. The
  extended Golay code pairs each octad with its weight-16 complement, so the
  two weights number the same 759 codewords.
* The third shell is therefore
  `48,576·YNALL + 170,064 + (62,464 + 32,768)·YN8 + 49,152·YN12`
  `= 48,576·4096 + 170,064 + 95,232·759 + 49,152·2576`
  `= 198,967,296 + 170,064 + 72,281,088 + 126,615,552 = 398,034,000`.

`GLM-BAT` writes it as one line,
`48576*YNALL+170064+95232*YN8+49152*YN12`, and checks the three counters the
line reads (4096 codewords, 759 octads, 2576 dodecads).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | the machine reaches the third shell from the census alone | halts, exit 0, output `398034000/1` | met: **131,038** steps in a one-step plan, output `398034000/1`, exit 0; the program the plan builds is one walk of the census, and the standalone one-walk program halts at **131,009** steps |
| **T2** | the census it walks is the code's | 4,096 codewords, 759 octads, 2,576 dodecads, checked in the program | met: exit 0, no check fired |
| **T3** | the rule is the definition's count at every weight, parity by parity | 5 of 5 for each parity | met |
| **T4** | the rule is complete and sums to the shell | 5 weights = the census; total = `shell_count(4)` = 398,034,000 | met |
| **T5** | a plan reaches it within the stage budget | halts and admits, at most 200,000 steps | met: **131,038** steps, admitted |
| **C1** | a claim one below is refused (control) | not admitted | met |
| **C2** | a shell the machine does not count (norm 40) stays carried (control) | computed `[]`, carried `[1]` | met |

**The cost.** A one-step plan for the third shell costs **131,038** steps --
4,098 more than the kissing number's 126,940, the same as the second shell's
131,038, because the rule is one line and reads the same three counters the
second shell's rule reads. The standalone one-walk program (its REM line, the
census, the three checks and the rule) halts at **131,009** steps, the second
shell's one-walk cost. Measured on 18 December 2026 with
`tests/test_tool_machine.py` (17 passed, 1 skipped): one walk of the census,
the dodecad counter read by both the second and the third shell's lines.

**The review (18 December 2026).** One line of `tests/test_tool_machine.py`
and one constant changed: the G1 control `LEECH_UNCOUNTED` in
`reasoning/tool_machine_study.py` named norm 6, which the machine has counted
since Phase 230, so the live G1 read `uncounted_carried` 0; it now names norm
10, the next shell the machine does not count, and the read is carried `[1]`.
The shell rules also moved to one helper (`_shell_lines`) so the three shells'
census checks are written once.

**Not claimed.** The rule is worked out and checked here; it is not proved in
Lean, and no Lean file is written for it. The shells beyond the third are
still counted by the tool and not by the machine. The stored readings that
record a step count are not re-taken: the owner holds the re-takes.

*Last altered 18 December 2026 (Phase 357).*

### 7.4.5 The fourth shell, counted by the machine (Phase 358)

**What is counted now.** `tool llvq` counts the fourth shell too, from the
Golay code's weight census: 4,629,381,120 vectors of the tool's norm 40 (sum
of squares 80), as `reasoning/leech_shells.py` counts it from the definition.
GLM-BAT counted the minimal shell, the second (Phase 230) and the third
(Phase 357); it counts the fourth now (`entry shell_counts 40`), from the same
census, whose weight-16 counter it reads, and in a plan that step is computed,
not carried.

**The rule, worked out from the definition.** For the fourth shell the sum of
squares is 80. The pattern counts per codeword of weight `w` were read first
as exploration (`leech_shells.pattern_count`); the rule below was then worked
out and the marks written before the machine's program was run.

* *Odd parity* -- every coordinate is odd; the count is the same on every
  codeword: **565,248**.
* *Even parity* -- the count depends on the weight of the codeword: **0** on
  the zero word, **606,208** on an octad (w = 8), **565,248** on a dodecad
  (w = 12), **524,288** on a weight-16 word and **0** on the all-ones word.
  The extended Golay code pairs each octad with its weight-16 complement, so
  the two weights number the same 759 codewords; the census counts the
  weight-16 words with the counter `YN16`, written only when a rule reads it.
* The fourth shell is therefore
  `565,248·YNALL + 606,208·YN8 + 565,248·YN12 + 524,288·YN16`
  `= 565,248·4096 + 606,208·759 + 565,248·2576 + 524,288·759`
  `= 2,315,255,808 + 460,111,872 + 1,456,078,848 + 397,934,592 = 4,629,381,120`.

`GLM-BAT` writes it as one line,
`565248*YNALL+606208*YN8+565248*YN12+524288*YN16`, and checks the four
counters the line reads (4096 codewords, 759 octads, 2576 dodecads, 759
weight-16 words).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | the machine reaches the fourth shell from the census alone | halts, exit 0, output `4629381120/1` | met: **135,135** steps in a one-step plan, output `4629381120/1`, exit 0; the standalone one-walk program halts at **135,106** steps |
| **T2** | the census it walks is the code's | 4,096 codewords, 759 octads, 2,576 dodecads, 759 weight-16 words, checked in the program | met: exit 0, no check fired |
| **T3** | the rule is the definition's count at every weight, parity by parity | 5 of 5 for each parity | met |
| **T4** | the rule is complete and sums to the shell | 5 weights = the census; total = `shell_count(5)` = 4,629,381,120 | met |
| **T5** | a plan reaches it within the stage budget | halts and admits, at most 200,000 steps | met: **135,135** steps, admitted |
| **C1** | a claim one below is refused (control) | not admitted | met |
| **C2** | a shell the machine does not count (norm 48) stays carried (control) | computed `[]`, carried `[1]` | met |

**The cost.** A one-step plan for the fourth shell costs **135,135** steps; the
standalone one-walk program halts at **135,106** steps. Four shells in one
program still walk the code once: **135,238** steps, within the stage budget
of 200,000. The extra cost over the third shell is the weight-16 counter the
census writes only for this shell (one initial counter and one line a
codeword) and its check. Measured on 18 December 2026 with
`tests/test_tool_machine.py` (22 passed, 1 skipped). The G1 control
`LEECH_UNCOUNTED` moves to norm 12, since norm 10 is counted now.

**The review (18 December 2026).** The fourth shell's REM line carried a wrong
figure (`1094400 per octad and dodecad pair`) that agreed with no part of the
rule; it now states the even-parity counts and the octad complements without
that figure. The census docstring also now names all three rules that read
the dodecad counter (the second, third and fourth shells').

**Not claimed.** The rule is worked out and checked here; it is not proved in
Lean, and no Lean file is written for it. The shells beyond the fourth are
still counted by the tool and not by the machine. The stored readings that
record a step count are not re-taken: the owner holds the re-takes.

*Last altered 18 December 2026 (Phase 358).*

### 7.4.6 The fifth shell, counted by the machine (Phase 359)

**What is counted now.** `tool llvq` counts the fifth shell too, from the Golay
code's weight census: 34,417,656,000 vectors of the tool's norm 48 (sum of
squares 96), as `reasoning/leech_shells.py` counts it from the definition.
GLM-BAT counted the minimal shell, the second (Phase 230), the third
(Phase 357) and the fourth (Phase 358); it counts the fifth now
(`entry shell_counts 48`), from the same census, and in a plan that step is
computed, not carried. It now counts every positive shell the tool lists.

**The rule, worked out from the definition.** For the fifth shell the sum of
squares is 96. The pattern counts per codeword of weight `w` were read first
as exploration (`leech_shells.pattern_count`); the rule below was then worked
out and the marks written before the machine's program was run.

* *Odd parity* -- every coordinate is odd; the count is the same on every
  codeword: **4,200,352**.
* *Even parity* -- the count depends on the weight of the codeword:
  **8,662,720** on the zero word, **4,226,560** on an octad (w = 8),
  **4,194,304** on a dodecad (w = 12), **4,194,304** on a weight-16 word and
  **8,388,608** on the all-ones word. The extended Golay code pairs each
  octad with its weight-16 complement, so an octad pair carries
  4,226,560 + 4,194,304 = **8,420,864**; the zero and all-ones words are one
  codeword each.
* The fifth shell is therefore
  `4,200,352·YNALL + 8,662,720 + 8,420,864·YN8 + 4,194,304·YN12 + 8,388,608`
  `= 4,200,352·4096 + 8,662,720 + 8,420,864·759 + 4,194,304·2576 + 8,388,608`
  `= 17,204,641,792 + 8,662,720 + 6,391,435,776 + 10,804,527,104 + 8,388,608`
  `= 34,417,656,000`.

`GLM-BAT` writes it as one line,
`4200352*YNALL+8662720+8420864*YN8+4194304*YN12+8388608`, and checks the three
counters the line reads (4096 codewords, 759 octads, 2576 dodecads).

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | the machine reaches the fifth shell from the census alone | halts, exit 0, output `34417656000/1` | met: **131,038** steps in a one-step plan, output `34417656000/1`, exit 0; the standalone one-walk program halts at **131,009** steps |
| **T2** | the census it walks is the code's | 4,096 codewords, 759 octads, 2,576 dodecads, checked in the program | met: exit 0, no check fired |
| **T3** | the rule is the definition's count at every weight, parity by parity | 5 of 5 for each parity | met |
| **T4** | the rule is complete and sums to the shell | 5 weights = the census; total = `shell_count(6)` = 34,417,656,000 | met |
| **T5** | a plan reaches it within the stage budget | halts and admits, at most 200,000 steps | met: **131,038** steps, admitted |
| **C1** | a claim one below (34,417,655,999) is refused (control) | not admitted | met |
| **C2** | the origin shell (tool key 0, value 1), the one tool row the machine does not count, stays carried (control) | computed `[]`, carried `[1]` | met |

**The cost.** A one-step plan for the fifth shell costs **131,038** steps,
the same as the third shell's, because the rule is one line and reads the same
three counters; the standalone one-walk program halts at **131,009** steps.
Five shells in one program still walk the code once: **135,273** steps, within
the stage budget of 200,000. The census writes no weight-16 counter for this
shell. Measured on 18 December 2026 with `tests/test_tool_machine.py`
(26 passed, 1 skipped). The G1 control `LEECH_UNCOUNTED` moves to the origin
shell (norm 0), the one `tool llvq` row the machine does not count; the tool
catalogues no positive shell beyond the fifth.

**Not claimed.** The rule is worked out and checked here; it is not proved in
Lean, and no Lean file is written for it. The origin shell (norm 0) is counted
by the tool and not by the machine, and stays carried as the G1 control;
`leech_shells.py` counts further shells from the definition, but `tool llvq`
stops at the fifth. The stored readings that record a step count are not
re-taken: the owner holds the re-takes.

*Last altered 18 December 2026 (Phase 359).*

### 7.4.7 The origin shell, counted by the machine (Phase 363)

**What is counted now.** `tool llvq` catalogues six shells, from the origin
(key 0, count 1) to the fifth shell (key 48, count 34,417,656,000). GLM-BAT
counts the five positive shells; the origin shell is the one row left with no
rule. It counts the origin shell now from the lattice's definition alone: a
vector's squared norm is a sum of 24 squares, none negative, so the sum is 0
only when every coordinate is 0. The rule is one line, `1`, and the program
reads no census.

**The marks, declared before the run** (D13).

| mark | what it asks | pass mark | read |
|---|---|---|---|
| **T1** | the machine reaches the origin shell from the definition alone | halts, exit 0, output `1/1` | missed: the first run wrote `1` in `s1.txt`; the ladder renders a denominator-1 value without `/1` (see T1′) |
| **T1′** | the same check, amended after the first run and before the second | halts, exit 0, output `1` in `s1.txt` | met: **33** steps in a one-step plan, output `1` in `s1.txt`, exit 0; the program has 34 lines |
| **T2** | the rule agrees with the code's shell catalogue and the tool row | `leech_shells` norm-0 count = `tool llvq` key 0 = 1 | met: `shell_count(0)` 1, `LEECH_SHELLS[0]` `(0, 1, 'the origin')` |
| **T3** | a plan reaches it within the stage budget | halts and admits, at most 200,000 steps | met: **33** steps, admitted |
| **T4** | a plan reads no Golay census | no `GOLAY` call and no census counter read | met: no `GOLAY` or `YNALL`/`YN8`/`YN12`/`YN16` line in the program |
| **C1** | a claim wrong at the origin shell (0 and 2) is refused (control) | not admitted | met: both refused |
| **C2** | a shell outside the machine's rules (key 56, norm 14) stays carried (control) | computed `[]`, carried `[1]` | met: computed `[]`, carried `[1]` |

**The amendment (T1′).** The first pre-registration wrote T1's output as
`1/1`. The ladder renders an integer value with no `/1`
(`stepwise_script.render_value`), so the first run wrote `1` in `s1.txt`.
After that run and before the second, T1′ was declared with the output written
as `1` in `s1.txt`. The second run of `test_tool_machine.py` measures T1′.
All marks except the original T1 wording are met.

The G1 control `LEECH_UNCOUNTED` moves from the origin shell to key 56
(norm 14), because the machine counts every `tool llvq` shell row after this
round. `tool llvq` still catalogues no positive shell beyond the fifth.

**The cost and read.** The one-step plan costs **33** machine steps and 34
lines, with no Golay census. The live G1 read gives 4 of 4 texts answered and
admitted, 4 of 4 lies found, and `uncounted_carried` **1** of 1 (key 56).
Measured on 18 December 2026 with `tests/test_tool_machine.py` (**27 passed,
1 skipped**).

**Review (18 December 2026).** Fresh-eyes review found that the first
pre-registration's T1 wording (`1/1`) did not match the ladder's output (`1`).
It restored that original wording as a missed mark, declared T1′ before the
second run, and the second run passed (27 passed, 1 skipped in 116.94 s). The
test condition `[1] == on["carried"]` became `on["carried"] == [1]`; no other
code changed.

**Not claimed.** The rule is worked out here, not proved in Lean, and no Lean
file is written for it. The stored readings that record a step count are not
re-taken: the owner holds the re-takes.

*Last altered 18 December 2026 (Phase 363).*

*Last altered 18 December 2026 (Phase 363: §7.4.7 new -- GLM-BAT counts the
origin Leech shell, 1, from the definition alone in 33 steps, no census read;
G1 control moves to norm 14, key 56).*

### 7.5 State of the files at this reconstruction (31 October 2026)

`reasoning/tool_machine.py` is in the tree. `reasoning/tool_machine_study.py`
was reconstructed on 31 October 2026, in the same repository check; its
figures are the reconstruction's, so the tier-0 block above names no
recomputing function. `tests/test_tool_machine.py` was also rebuilt on
31 October 2026, from its row in `tests/README.md` and this document; its
docstring says so, and what it passes is the reconstruction's, not this
round's. `ToolMachine.lean` and `LeechMachine.lean` are not in the tree (both
Lean files are recorded missing in
[`_lean_files_needed.md`](_lean_files_needed.md), and the test that reads
them skips while they are). A stored measurement
`reasoning/_data/tool_machine_study.json` was in the tree before the
reconstruction: it records the same outcome as §7.1 (8 of 9, F1 missed, F1′
met, 1 of 1 amended) and the same chain figures, with 163,831 machine steps
for G1; its frozen path compares 702 texts (702 same status, 692 same text)
and its paired comparison 703 texts (703 of 703), where the round's record
gives 702, so it is not the round's own file; which later round wrote it is
not recorded. On 31 October 2026 it was replaced by the reconstruction's
re-take (`tools tool-machine --write`), so that the stored measurement is
current against the code: 8 of 9 again (T1–T5, K1, G1, P1 met; F1 not met),
with F1′ *not measured* rather than met, because the frozen path's baseline
was lost with the module; the file it replaced is in the repository's
history, and its figures are the ones quoted above.

## In one paragraph

Phase 160 left 44 steps of the stepwise planner's answered chains carried.
Phase 163 has the machine work each one out: a real is held as an enclosure
of two fractions (`e` summed with a proved error bound, `√m` from a checked
integer root, `π` from Mathlib's bounds) and Euclid's algorithm runs on both
ends at once (`lockstep_certified`); a nearest fraction comes with a Farey
certificate, a gate count with a breadth-first search. Carried steps fall 44 →
0, every lie is found at its step, a moved witness only stops the run, and the
held-out control agrees with the tool on all 2,785 it answers and stays silent
on the 215 it refuses. The Leech kissing number is counted from the Golay
code's generator rows (`leech_kissing_from_census`). F1 was missed because the
documents moved between baseline and measurement; asked off and on in the same
run, no answer moved (F1′). 8 of 9 marks and L1, 1 of 1 amended.
