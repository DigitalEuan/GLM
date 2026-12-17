# The elf programs read exactly — every target reached, or refused by name

## Tier 0 — the coarse read

**Question.** The intake item `hiding_in_floats/elf` offers 1,000 calculator puzzles and 1,000 programs, and its own report claims 1,000 valid at 196,967 instructions. Its rule checker is not in the supplied tree: every script points at `/home/z/my-project`. What can the machine read here, and can it be asked?

**Verdict.** It gives an exact reader for the item's own program language: a program either reaches every target inside the value limit and its registers, or it is refused with one cause named. The rule was read from the item's own exact verifier (`verify_full` in `study4_elf_puzzles_opt.py`) and then run here on all 1,000 programs: 1,000 valid, 196,967 instructions, matching the item's report figure for figure. A second supplied file is also valid and shorter, at 180,961; the item's report does not name it, and this study records it.

**Deciding figure.** 1,000 of 1,000 programs valid, 196,967 instructions, 0 refusals of any cause, 5 of 5 marks, 20 tests, and 103 milliseconds to decide the whole file.

**Recomputed by.** `glm_universal.reasoning.elf_program.elf_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

**Code:** [`elf_program.py`](../src/glm_universal/reasoning/elf_program.py)
**Supplied item:** `source_material/done/hiding_in_floats/elf` (byte as supplied)
**Created 11 December 2026.**
**Last altered 17 December 2026** (Phase 323: the supplied item is absorbed and filed in `source_material/done/hiding_in_floats`, so its path follows the move).
**Last altered 15 December 2026** (the supplied `submission.csv` changed in
`a0d5c059` on 11 December 2026; its total is re-measured at 180,961, not
185,797, and the study, test and records follow).

---

## 1. What was already taken, and what was not

The item ships the puzzle set, the programs and its own records:

* `puzzles.csv` — 1,000 puzzles, each with seed values, targets, a value limit
  and a register count of 48.
* `1_submission.csv` and `submission_ID_header.csv` — the same 1,000 programs,
  the second with the `ID` header the competition asks for.
* `submission.csv` — a second set of 1,000 programs, also valid.
* `validation_report.txt` and `per_puzzle.csv` — the item's own totals:
  1,000 valid, 196,967 instructions, and 196,967 again summed per puzzle.

What the item does not ship is the checker its scripts call. `validate_submission`
is imported from `/home/z/my-project/scripts/arc` in five scripts, and no copy is
in the tree, so nothing here could read a program when the item arrived.

The rule below is therefore not invented. It is read from the item's own exact
verifier, `verify_full` in `study4_elf_puzzles_opt.py`, whose header states
100% exact int arithmetic, 0 floats and 1,000/1,000 verified against
`puzzles.csv`. `dump_program.py` reads the same four-part instruction
`[op, a, b, dst]` and the same 48-register file.

### The rule, as read from the item

1. The register file holds 48 registers. The seeds fill its first registers from 0.
2. A seed that is also a target is reached before the program starts.
3. Four operations: `+`, `-`, `*` and `/`. A subtraction needs the minuend
   strictly above the subtrahend. A division needs a non-zero divisor and an
   exact quotient, so a program never rounds (`if y == 0 or x % y != 0: return
   False`).
4. Every value a step writes lies in `1` to `value_limit` inclusive
   (`if not (1 <= v <= vlim)`).
5. A step whose value is a target reaches that target. The program is valid
   when every target is reached (`hit == tset`).

The instruction ceiling of 1,200 is declared here, and it is anchored in the
item: its own engines stop a program at that length (`if len(prog) > 1200` in
`Study 4_ .../study4_elf_circuit_machine.py`). The longest supplied program is
599 instructions, so the cap refuses nothing the item ships.

## 2. The bar, declared before any measurement

Five marks. The study fails as a whole if any mark fails.

| mark | what it claims |
|---|---|
| **E1** | All 1,000 supplied programs are read and decided: 0 rows dropped, 0 crashes. |
| **E2** | Every declared-valid program reaches every target on its puzzle, inside the value limit, with no division that is not exact and inside the register count the puzzle names. |
| **E3** | The instruction total the interpreter counts equals the item's own 196,967, and the valid count equals its 1,000. |
| **E4** | Three controls behave: a program with a target removed is refused by name, a program one instruction past the cap is refused by name, and a division that is not exact is refused by name. |
| **E5** | No float on the path: no float literal and no `float()` call in the module. |

The marks were written in `WHITEBOARD.md` before this module existed and are not
moved after the run. The cap of 1,200 and the reading of the rule are the
module's declared position, stated in §1 rather than discovered in §4.

## 3. What the machine answers

One supplied program, read exactly:

```
scored_0001: 321 instructions, all 32 targets reached inside the limit of
1445817928925762, using 48 of 48 registers. The score is the instruction count;
the item's own report gives 196,967 over 1,000 programs.
```

A program that misses a target:

```
refused, missing_targets: 2 of 2 targets are not reached, first 6
```

A division that is not exact:

```
refused, not_exact: step 1: 7 / 2 is not an exact quotient
```

A value past the limit:

```
refused, value_limit: step 1: 81 is outside 1 to 50
```

A program past the declared cap is refused before it runs:

```
refused, instruction_cap: 2 instructions is past the declared cap of 1
```

## 4. The measurement

`elf_report()` decides both supplied program files. Each mark is taken from the
report's own numbers, not from a second run.

| mark | declared | measured |
|---|---|---|
| **E1** | 1,000 read, 1,000 decided, 0 dropped | 1,000 puzzles, 1,000 programs, 1,000 decided, 0 puzzles without a program |
| **E2** | 1,000 valid, no cause | 1,000 valid, 0 invalid, refusals `{}` |
| **E3** | 196,967 instructions, 1,000 valid | 196,967 instructions, 1,000 valid |
| **E4** | three refusals by name | `missing_targets`, `instruction_cap`, `not_exact` |
| **E5** | no float site | none |

All five hold; `holds` is true.

The two supplied program files, read by the same reader:

| file | rows | valid | instructions | refusals | time |
|---|---|---|---|---|---|
| `1_submission.csv` (the file the item's report is about) | 1,000 | 1,000 | 196,967 | none | 103 ms |
| `submission.csv` (a second file, not named by the report) | 1,000 | 1,000 | 180,961 | none | 97 ms |

The second file is 16,006 instructions shorter than the report's. That is a
fact about the supplied material, not a repair: both files are byte as supplied
(D22), and the reader decides both. The second file changed in `a0d5c059` on
11 December 2026, after this study's first measurement, so its total is
re-measured here at 180,961.

## 5. Against the GLM

* The reader is `reasoning/elf_program`, reached directly as
  `elf_report()` for the marks and `answer_text(id)` for one program.
* `tool elf` and `tool elf <program id>` are the answering path: the entry is
  in `runtime/toolbox.py`, the sentence routes "run the elf programs" and "run
  the elf program scored_0001" reach the planner's `elf` frame, and `GLM.py -q`
  answers with them. The item's own checker is not in the tree, so this is not
  a second opinion: the figure is the tree's reading of the rule, and either
  the item's validator or this reader would have to match the other's rule
  before the matching count could be called two independent readings.
* Every refusal carries one cause: `missing_targets`, `value_limit`,
  `not_exact`, `divide_by_zero`, `sub_not_positive`, `register_out_of_range`,
  `instruction_cap`, `unknown_op`, `program_shape`, `seed_count`. A caller can
  count them without reading text.
* The instruction count is the item's score. The reader states it and does not
  optimise it: the 180,961 file is the item's own work, not this module's.
* 20 tests pass in `tests/test_elf_program.py` (5.2 s), including both file
  totals, the three controls, and every refusal by name.

## 6. What it gives the machine

* **Gives:** an exact reader for the item's calculator language — a verdict on a
  program with every target counted and every value checked, and a refusal with
  one cause named.
* **Reaches:** `reasoning/elf_program.elf_report` for the census and
  `answer_text` for one program; `tool elf <id>` is the registry entry the round
  adds.
* **Shows:** the five marks of §4, both supplied files, and 20 tests.
* **Does not give:** a solver. The item's search engines (`study4_*`,
  `run_v10.py`) need the v10 binary and the motif map, which are not in the
  tree, so nothing here improves a program; and no proof of optimality for any
  supplied program. Those stay open.
* **Open:** Lean, as everywhere here; and the item's own validator, which is
  still missing, so this reader is the tree's reading of the rule rather than a
  second opinion from the item.

## 7. Re-running it

```bash
PYTHONPATH=src python3 -m glm_universal.reasoning.elf_program
PYTHONPATH=src python3 -c "from glm_universal.reasoning import elf_program as ep; print(ep.answer_text('scored_0001'))"
PYTHONPATH=src python3 -m pytest src/glm_universal/tests/test_elf_program.py -q
```
