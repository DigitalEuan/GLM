# Reading one exact rule from worked demonstrations (`tool rule demos`)

## Tier 0 — the coarse read

**Question.** Can the GLM read one exact binary rule from several worked demonstrations of an arithmetic operation, apply it to a new pair of inputs, and refuse when the demonstrations fit no rule, more than one rule, or bad data?

**Verdict.** Yes. The demonstration reader `reasoning/rule_induction_demos.py` reads one declared operation (add, subtract, reverse subtract, multiply, divide, reverse divide, average) that reproduces every worked demonstration, applies the unique fit exactly, and refuses with `data`, `law` or `ambiguity` (naming every tied rule) otherwise. The GLM reaches it as `tool rule demos <a, b -> answer ; ... ? a, b>` and through English phrase openings. All five marks hold: R1 the unique fit is read and applied exactly, R2 ambiguity names every tied rule and answers nothing, R3 no fit is a `law` refusal and bad data is a `data` refusal, R4 all seven declared operations are covered with exact rationals and no float, R5 the tool and phrase openings reach the reader with no old answer moved.

**Deciding figure.** 5 of 5 marks R1-R5 met: 7 declared operations, 22 tests pass in `test_rule_induction_demos.py`, 3 refusal classes (`data`, `law`, `ambiguity`), 0 float sites in the module, 0 old answers moved.

**Recomputed by.** `glm_universal.reasoning.rule_induction_demos.work_out`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Created 30 December 2026 (Phase 517: the cold rule-induction demonstration reader of Phase 513 is made reachable as `tool rule demos`, with English phrase openings and this study; marks R1-R5 fixed here).*

*Last altered 30 December 2026 (Phase 517).*

## 1. The reader

`reasoning/rule_induction_demos.py` reads one rule from several worked demonstrations of a binary operation on exact rational numbers. Each demonstration gives two inputs and the worked answer (`2, 3 -> 6`). The module tries each of the seven declared operations (add, subtract, reverse subtract, multiply, divide, reverse divide, average) on the demonstration inputs and keeps the operations that reproduce every worked answer. When exactly one operation fits, it applies that operation to a new pair of inputs and returns the exact answer.

The module refuses rather than guesses: `data` for no demonstration, a hole or a value that is not a rational, a malformed new pair, or a chosen operation that divides by zero; `law` when no declared operation fits every demonstration; `ambiguity` when more than one declared operation fits, with every tied rule named. All values are exact `Fraction`s and the module has no float site (D7).

The demonstration reader `reasoning/rule_induction_demos.py` reads one declared operation (add, subtract, reverse subtract, multiply, divide, reverse divide, average) that reproduces every worked demonstration, applies the unique fit exactly, and refuses with `data`, `law` or `ambiguity` (naming every tied rule) otherwise. The GLM reaches it as `tool rule demos <a, b -> answer ; ... ? a, b>` and through English phrase openings. All five marks hold: R1 the unique fit is read and applied exactly, R2 ambiguity names every tied rule and answers nothing, R3 no fit is a `law` refusal and bad data is a `data` refusal, R4 all seven declared operations are covered with exact rationals and no float, R5 the tool and phrase openings reach the reader with no old answer moved.

## 2. The marks

| mark | what must hold | how it is read |
|---|---|---|
| **R1** | the unique declared operation that fits every demonstration is read and applied to the new pair exactly | `work_out` on worked pairs; `TestToolSurface` on `tool rule demos 2, 3 -> 6 ; 4, 5 -> 20 ? 3, 5` |
| **R2** | when more than one operation fits, the read is an `ambiguity` refusal that names every tied rule and answers nothing | `work_out` and `tool rule demos 2, 2 -> 4 ? 3, 3` name `add` and `multiply`, answer is empty |
| **R3** | no fitting rule is a `law` refusal and bad data or a missing new pair is a `data` refusal | `TestRefusals` and the tool's refusal tests |
| **R4** | all seven declared operations are covered, values are exact rationals, and the module has no float site | `OPERATIONS` and `apply_rule` tests; `exactness.module_float_sites` is empty |
| **R5** | the reader is reached as `tool rule demos` and through English phrase openings, with no old answer moved | toolbox registration, the five phrase openings, and the tool tests |

All five marks hold: R1-R5 met. Yes: the reader answers exact arithmetic demonstrations on rationals only.

The figures are 7 declared operations, 22 tests in `test_rule_induction_demos.py` (17 supplied by Phase 513 plus 5 for the wider tool surface), 3 refusal classes (`data`, `law`, `ambiguity`), 0 float sites in the module, and 0 old answers moved: the tool is a new entry in the toolbox and its phrase openings are new patterns, so no existing tool route or answer changes.

## 3. The tool and the phrase openings

`tool rule demos a, b -> answer ; ... ? a, b` hands the demonstrations and the new pair to `work_out`, and reports the rule, the worked relation and the exact answer; on a refusal it reports the precondition and every tied rule. With no argument it lists the 7 declared operations and the usage.

The English phrase openings route a question to the tool:

* "read the rule from the worked demonstrations 2, 3 -> 6 ; 4, 5 -> 20 ? 3, 5"
* "what is the rule of the worked demonstrations 2, 3 -> 6 ; 4, 5 -> 20 ? 3, 5"
* "apply the rule from the demonstrations 2, 3 -> 6 ; 4, 5 -> 20 ? 3, 5"
* "rule demos 2, 3 -> 6 ; 4, 5 -> 20 ? 3, 5"

The reader answers only arithmetic demonstrations on exact rationals. It does not claim ARC grids, ARC scores or a wider rule vocabulary, and the ARC score pause stays in place.

## 4. Files and checks

* The reader: `src/glm_universal/reasoning/rule_induction_demos.py` (unchanged from Phase 513).
* The tool and phrase openings: `src/glm_universal/runtime/toolbox.py`.
* The tests: `src/glm_universal/tests/test_rule_induction_demos.py` (22 tests).
* This study: `studies/RULE_INDUCTION_DEMOS_STUDY.md` and `studies/RULE_INDUCTION_DEMOS_STUDY.yaml`.
* Prior work: Phase 513 `reasoning/rule_induction_demos.py`; `reasoning/README.md` row.

Focused checks: `pytest src/glm_universal/tests/test_rule_induction_demos.py -q`, `pytest src/glm_universal/tests/test_wiring_round.py -k "availability or reasoning_wiring_census" -q`, `study_manifest --show RULE_INDUCTION_DEMOS_STUDY`, `tools dates`, `tools brief --check`, `git diff --check`.

*Last altered 30 December 2026 (Phase 517).*
