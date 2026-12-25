# The elf method, not its table: a costed derivation the GLM can write and price

## Tier 0 — the coarse read

**Question.** What does the supplied elf calculator give the GLM as a *method*, rather than as a score table — and can the machine use it on its own numbers?

**Verdict.** It gives a costed derivation. From a declared set of given values, a small exact machine writes the shortest instruction program it can find for a target, replays that program under the item's own rule, and states the instruction count as the cost — or refuses by name where the declared instruction budget, the declared layer cap or the value limit stops the search. All seven of the GLM's landmark counts are now priced from the given `1, 2, 3`: 24 in 3, 48 in 3, 240 in 4, 759 in 5, 4096 in 4, and the two past the layer cap by the wider goal-directed search, 196560 in 6 and 196883 in 8 exact instructions, with 0 refused. The earlier layer-cap refusals hold as the record of §2–§4; §8 declares and measures the two new prices.

**Deciding figure.** 8 of 8 marks; seven landmark counts priced at 3, 3, 4, 5, 4, 6 and 8 instructions, 0 refused by layer or wider search, 22 tests, and the wider report about 25 seconds.

**Recomputed by.** `glm_universal.reasoning.reach_program.wide_reach_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

**Code:** [`reach_program.py`](../src/glm_universal/reasoning/reach_program.py)
**Supplied item:** `source_material/done/hiding_in_floats/elf` (byte as supplied)
**Created 11 December 2026.**
**Last altered 17 December 2026** (Phase 323: the supplied item is absorbed and filed in `source_material/done/hiding_in_floats`, so its path follows the move).
**Last altered 15 December 2026** (Phase 297: §8 declares and measures the wider goal-directed search; 196560 is priced at 6 exact steps and 196883 at 8, so all seven landmarks are priced and R6–R8 hold).

---

## 1. The method, read from the item

The owner's word of 11 December 2026 is that the item is "a computational
instruction system squeezed as much as I can", and that its table is not what
matters. The table is the score: a total instruction count over 1,000 supplied
programs, already read in `ELF_PROGRAM_STUDY.md` and not repeated here.

The method is the machine under it, and that machine is small. In the item's
own words and files it is seven lines:

1. **A state.** A register file of 48 registers, filled from the seeds at
   register 0 upward.
2. **A given.** The seeds are values the machine already holds. A target that
   is also a seed is reached before the program starts.
3. **Four exact moves.** `+`, `-`, `*` and `/`. A subtraction needs a minuend
   strictly above the subtrahend; a division needs a non-zero divisor and an
   exact quotient. Nothing rounds.
4. **A limit.** Every value a step writes lies in `1` to `value_limit`.
5. **A goal.** Every step whose value is a target reaches it; the program is
   valid when every target is reached.
6. **A cost.** The score is the number of instructions, so a shorter program
   that reaches the same targets is a better answer.
7. **A refusal.** A step the rule does not allow is refused by name —
   `missing_targets`, `value_limit`, `not_exact`, `divide_by_zero`,
   `sub_not_positive`, `register_out_of_range`, `instruction_cap`. A machine
   that cannot write the target says so; it does not approximate it.

Points 1 to 5 and 7 are the elf rule, and `reasoning/elf_program.py` already
reads them on the answering path. Point 6 is the part the tree did not have:
the item's programs are *given*, and nothing here could write one. That is the
method this study takes.

A machine this small is costed end to end: a derivation is a shortest program,
the item's rule refuses every step it does not allow, and the two largest of
the GLM's own landmark counts are priced or refused by name.

### The other half: from the given to the target

`reasoning/reach_program.py` writes the program instead of reading it. It holds
the given as `SEEDS = (1, 2, 3)`, searches breadth-first by instruction count,
and stops at a declared budget of 6 instructions and a declared cap of 40,000
states in one layer. A search that ends without writing the target is refused
with the cause `undecided_within_budget`, which is the reachability-boundary
study's own answer name.

Three properties are kept, and each one is a decision:

* **The limit is the target.** The item's puzzles set their own value limit. So
  does this lane: a step that would write a value above the target is not
  written. A price is therefore exact *inside* `1` to the target, and the study
  says so rather than implying a wider search. A shorter program that
  overshoots the target and divides back is outside this limit and is not
  counted.
* **The length is the least one, not a find.** The search expands one
  instruction at a time, so every shorter length is ruled out before a longer
  one is written. A price of 4 means no program of 1, 2 or 3 instructions
  writes the target from the same given, inside the same limit.
* **The certificate is the item's, not this module's.** The program is replayed
  by `elf_program.check_program` on a puzzle built from the same seeds, so the
  arithmetic that certifies it is the same arithmetic that reads the item's
  1,000 programs. One machine, one rule.

A refusal is not a proof that the target is out of reach. It is the boundary
study's third answer: the search stopped — at the budget, at the layer cap, or
because no new value is written — and the target is not claimed either way.

## 2. The bar, declared before any measurement

Five marks, written in `WHITEBOARD.md` before the module existed. The study
fails as a whole if any mark fails.

| mark | what it claims |
|---|---|
| **R1** | Every priced landmark's written program replays under the elf rule: every value inside the limit, the target reached, inside the 48 registers. |
| **R2** | No priced landmark has a shorter program: the same search one instruction shorter finds none, because the search rules out every shorter length first. |
| **R3** | The two landmarks past the declared layer cap are refused with the cause `undecided_within_budget` and the cap named — never given a guessed length. |
| **R4** | The cost is relative to the given: 24 priced from `1, 2, 3` and from `2, 3, 4` gives two different counts, and both replay. |
| **R5** | No float on the path: no float literal and no `float()` call in the module. |

## 3. What the machine answers

One landmark, priced:

```
24 from 1, 2, 3: 3 exact steps inside the limit of 24 -- 1+3=4; 2*3=6; 4*6=24.
The search is exhaustive by layer, so no program of 2 instructions writes it,
and the program replays under the elf rule.
```

The same target from other given values, which moves the cost:

```
24 from 2, 3, 4: 2 exact steps inside the limit of 24 -- 2*3=6; 4*6=24.
```

A landmark the cap stops:

```
196560 is not priced: undecided_within_budget: the layer at depth 5 grew past
the declared cap of 40000 states before 196560 was written
```

The whole census, as `tool reach` gives it: `24 in 3; 48 in 3; 240 in 4; 759 in
5; 4096 in 4; 196560 refused; 196883 refused; 5 of 5 declared marks hold.`

## 4. The measurement

`reach_report()` prices each landmark, replays each written program, re-runs
each search one instruction shorter, and takes each mark from those numbers.

| landmark | name in the tree | cost | program |
|---|---|---|---|
| 24 | the Leech dimension | 3 | `1+3=4; 2*3=6; 4*6=24` |
| 48 | the ternary Golay length | 3 | `1+3=4; 3*4=12; 4*12=48` |
| 240 | the E8 roots | 4 | `1+3=4; 4*4=16; 16-1=15; 15*16=240` |
| 759 | the octads of the Golay code | 5 | `1+3=4; 4*4=16; 16*16=256; 256-3=253; 3*253=759` |
| 4096 | the words of the Golay code | 4 | `1+3=4; 2*4=8; 8*8=64; 64*64=4096` |
| 196560 | the Leech kissing number | refused | `undecided_within_budget` at the layer cap |
| 196883 | the Monster's degree | refused | `undecided_within_budget` at the layer cap |

| mark | declared | measured |
|---|---|---|
| **R1** | 5 programs replay | 5 of 5 replay, `check_program` ok, 6 to 8 registers used |
| **R2** | no shorter program writes any priced landmark | 5 of 5 searches one instruction shorter find nothing |
| **R3** | 2 refusals by name | 2 of 2, cause `undecided_within_budget`, cap 40,000 named |
| **R4** | 24 costs 3 from `1, 2, 3` and 2 from `2, 3, 4` | 3 and 2, both replay |
| **R5** | no float site | none |

All five hold; `holds` is true; the report takes 854 ms. The two refusals are
the honest edge of the method on this machine: the layer at depth 5 grows past
40,000 states for a target near 2×10^5, and the lane stops rather than spend a
minute on one answer.

The measurement is exact by construction: the values are integers, the
division is exact or refused, and the search is exhaustive inside its declared
scope. Nothing in the table is an estimate.

## 5. Against the GLM

* The reader is `reasoning/reach_program`, reached as `price(target, seeds)`
  for one target and `reach_report()` for the marks.
* `tool reach` prices the landmark census, `tool reach 24` one target and
  `tool reach 24 from 2 3 4` one target from other given values. The sentence
  routes `price the landmarks`, `reach 4096` and `reach 24 from 2 3 4` reach
  the planner's `reach` frame, and `GLM.py -q` answers with them.
* The written program is checked by the item's interpreter, so the module adds
  no second arithmetic. A change to the elf rule moves both in one edit.
* The refusals carry one cause each, so a caller can count them without reading
  text: `undecided_within_budget`, `target_out_of_range`, `seed_out_of_range`,
  `seed_count`, `replay_refused`.
* 17 tests pass in `tests/test_reach_program.py` (2.0 s): the five costs, the
  minimality of 24, both refusals, the seed and target bounds, the item's own
  replay, the answer text, the census shape, the report's five marks and the
  absence of any float.

## 6. What it gives the machine

* **Gives:** a cost on a derivation. A GLM number is no longer only a figure a
  study states; it is a program the machine writes from a declared given, with
  an instruction count, and the program is checkable by the item's own rule.
* **Reaches:** `reasoning/reach_program.price` and `reach_report`, and `tool
  reach` on the answering path with its three sentence routes.
* **Shows:** the five marks of §4, the five costs and the two refusals, and 17
  tests.
* **Does not give:** a proof that a refused target is out of reach, a price
  outside the declared given, budget, layer cap or value limit, or a shorter
  program than the search finds. The item's own engines (`study4_*`,
  `run_v10.py`) still need the v10 binary, which is not in the tree, so nothing
  here improves one of the item's programs; the gain is the price, not the
  contest score.
* **Open:** Lean, as everywhere here. The wider goal-directed search of §8
  prices the two landmarks the layer cap refused (196560 in 6, 196883 in 8)
  inside the same given `1, 2, 3` and the same value limit.

## 7. Re-running it

```bash
PYTHONPATH=src python3 -m glm_universal.reasoning.reach_program
PYTHONPATH=src python3 src/GLM.py -q "price the landmarks"
PYTHONPATH=src python3 src/GLM.py -q "reach 24 from 2 3 4"
PYTHONPATH=src python3 src/GLM.py -q "price 196560"
PYTHONPATH=src python3 -m pytest src/glm_universal/tests/test_reach_program.py -q
```

## 8. The two large landmarks, priced (Phase 297, 15 December 2026)

The layer search of §1 stopped at its declared cap on 196560 and 196883.
The wider search in `reach_program.py` keeps the same exact rule — the state
is the set of values written, the four moves are the same, and the limit is
the target — but searches one depth at a time and prunes only branches that
cannot reach the target: a branch whose largest value raised to `2**r` is
below the target, and a candidate that cannot finish in one step. Each depth
is tried in turn, so a price of `d` means no program of `d - 1` instructions
writes the target inside the same limit.

**Declared before the integrated run (D13).** A scratch feasibility probe
found programs of length 6 and 8 before this section was written; the marks
below were fixed before the measured run on the integrated module.

| mark | what it claims |
|---|---|
| **R6** | `wide_price(196560)` returns 6 exact steps, the program replays under the elf rule, and `wide_price(196560, budget=5)` refuses with `undecided_within_budget`. |
| **R7** | `wide_price(196883)` returns 8 exact steps, the program replays under the elf rule, and `wide_price(196883, budget=7)` refuses with `undecided_within_budget`. |
| **R8** | The wide search agrees with the layer search on the five smaller landmarks: 24 in 3, 48 in 3, 240 in 4, 759 in 5, 4096 in 4. |

**Measured.**

| target | steps | program |
|---|---|---|
| 196560 | 6 | `1+3=4; 4*4=16; 16*16=256; 256*256=65536; 65536-16=65520; 65520*3=196560` |
| 196883 | 8 | `3*3=9; 9*9=81; 1+81=82; 9-2=7; 7*7=49; 49*49=2401; 82*2401=196882; 196882+1=196883` |

**R6, R7 and R8 met.** The wide census prices all seven landmarks and none
is refused; `wide_reach_report()` reads 3 of 3 marks; `wide_price(196560)`
takes about 0.16 s and `wide_price(196883)` about 17 s, and the refusal at
`budget=7` about 8 s, on this machine. The answering path uses the wider
search: `tool reach` shows all seven, `tool reach 196560` prints the program
and its price, and `GLM.py -q "price 196560"` reaches it through the planner's
`reach` frame. R3 in §2 remains the record of the earlier layer-cap
measurement and is superseded by R6 and R7; the earlier `reach_report()` and
`landmark_census()` keep that earlier reading.
