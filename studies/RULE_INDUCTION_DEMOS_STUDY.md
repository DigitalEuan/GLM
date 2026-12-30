# Reading one exact rule from worked demonstrations (`tool rule demos`)

## Tier 0 — the coarse read

**Question.** Can the GLM read one exact binary rule from several worked demonstrations of an arithmetic operation, apply it to a new pair of inputs, and refuse when the demonstrations fit no rule, more than one rule, or bad data?

**Verdict.** Yes. The demonstration reader `reasoning/rule_induction_demos.py` reads one declared operation (add, subtract, reverse subtract, multiply, divide, reverse divide, average) that reproduces every worked demonstration, applies the unique fit exactly, and refuses with `data`, `law` or `ambiguity` (naming every tied rule) otherwise. The GLM reaches it as `tool rule demos <a, b -> answer ; ... ? a, b>` and through English phrase openings. All nine marks hold: R1 the unique fit is read and applied exactly, R2 ambiguity names every tied rule and answers nothing, R3 no fit is a `law` refusal and bad data is a `data` refusal, R4 all seven declared operations are covered with exact rationals and no float, R5 the tool and phrase openings reach the reader with no old answer moved, R6 an ambiguous refusal asks for the missing demonstration that settles the tie (`ask_for`: a separating input pair and each tied rule's answer) and feeding either answer settles it, R7 a worked answer given as a hole (`2, 3 -> ?` or `2, 3 -> hole`) is filled from the unique rule (`filled`), while a hole in an input stays a `data` refusal, R8 a new pair that names one missing input operand and states an answer (`?, 5 -> 15` or `3, ? -> 15`) is solved for the exact rational operand that gives that answer (`solve_for`, `missing`, `relation`), and a pair with no unique rational operand is a `data` refusal, R9 when no declared operation fits every demonstration, a single demonstration whose removal leaves a unique declared operation is named in `outlier` with that remaining rule, while two or more possible conflicts are listed in `outlier_candidates` and none is named.

**Deciding figure.** 9 of 9 marks R1-R9 met: 7 declared operations, 50 tests pass in `test_rule_induction_demos.py`, 3 refusal classes (`data`, `law`, `ambiguity`), 1 separating probe asked on a tie, 1 missing worked answer filled from the unique rule, 1 missing input operand solved from a stated answer, 1 conflict diagnosis (single outlier named; 2 candidates listed and not narrowed), 0 float sites in the module, 0 old answers moved.

**Recomputed by.** `glm_universal.reasoning.rule_induction_demos.work_out`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Created 30 December 2026 (Phase 517: the cold rule-induction demonstration reader of Phase 513 is made reachable as `tool rule demos`, with English phrase openings and this study; marks R1-R5 fixed here).*

*Last altered 30 December 2026 (Phase 518: mark R6 is added -- an ambiguous read asks for the missing demonstration that settles the tie, with `ask_for` naming a separating input pair and each tied rule's answer; `tool rule demos` reports the probe; 4 tests are added, 26 in all).*

*Last altered 30 December 2026 (Phase 519: mark R7 is added -- a worked answer given as a hole is filled from the unique rule and returned in `filled`; ambiguity with a holed answer still asks for a separating demonstration; `tool rule demos` reports the filled line; 6 tests are added, 32 in all).*

*Last altered 30 December 2026 (Phase 520: mark R8 is added -- a new pair that names one missing input operand and states an answer is solved for the exact rational operand that gives that answer, through `solve_for`; `tool rule demos` reports `missing` and `relation`; a pair with no unique rational operand is a `data` refusal; 12 tests are added, 44 in all).*

*Last altered 30 December 2026 (Phase 521: mark R9 is added -- when no operation fits every demonstration, a single demonstration whose removal leaves a unique rule is named in `outlier` with that rule, while several possible conflicts are listed in `outlier_candidates` and none is named; `tool rule demos` reports `outlier`, `outlier_rule` and `outlier_candidates`; 6 tests are added, 50 in all).*

## 1. The reader

`reasoning/rule_induction_demos.py` reads one rule from several worked demonstrations of a binary operation on exact rational numbers. Each demonstration gives two inputs and the worked answer (`2, 3 -> 6`). The module tries each of the seven declared operations (add, subtract, reverse subtract, multiply, divide, reverse divide, average) on the demonstration inputs and keeps the operations that reproduce every worked answer. When exactly one operation fits, it applies that operation to a new pair of inputs and returns the exact answer.

The module refuses rather than guesses: `data` for no demonstration, a hole or a value that is not a rational, a malformed new pair, or a chosen operation that divides by zero; `law` when no declared operation fits every demonstration; `ambiguity` when more than one declared operation fits, with every tied rule named. All values are exact `Fraction`s and the module has no float site (D7).

When more than one declared operation fits every demonstration, the refusal names every tied rule and also carries `ask_for`: a positive integer input pair on which the tied rules disagree, with the exact answer each tied rule gives on it (`input` and `answers`). The caller can ask for that one missing worked demonstration, and whichever answer it gives leaves only the rules that give it; feeding either answer settles the tie. When no rule is tied (a clean answer or a `data` or `law` refusal), `ask_for` is empty.

The demonstration reader `reasoning/rule_induction_demos.py` reads one declared operation (add, subtract, reverse subtract, multiply, divide, reverse divide, average) that reproduces every worked demonstration, applies the unique fit exactly, and refuses with `data`, `law` or `ambiguity` (naming every tied rule) otherwise. The GLM reaches it as `tool rule demos <a, b -> answer ; ... ? a, b>` and through English phrase openings. A worked answer may itself be missing: a demonstration written `2, 3 -> ?` (or `-> hole`, `-> x` or `->`) is set aside while the unique rule is read from the complete demonstrations, and then filled from that rule; the filled lines are returned in `filled` with the demonstration, the filled line, the worked relation and the exact answer. A hole in an input is still a `data` refusal, an ambiguous set of complete demonstrations still asks for a separating demonstration, and a missing answer that divides by zero is a `data` refusal. If no complete demonstration is given, the read is a `data` refusal.

A new pair may also ask for a missing input operand. The pair is written with one hole (`?`, `hole` or `x`) and a stated answer: `?, 5 -> 15` asks for the first operand, and `3, ? -> 15` asks for the second. The reader solves for the exact rational operand that gives the stated answer under the unique rule through `solve_for`, and returns the operand in `answer` and `value`, the missing side in `missing` (`a` or `b`), and the checked relation in `relation` (for example `3 * 5 = 15`). For every declared operation the solved operand is checked by applying the rule again. When no rational operand exists or the operand is not unique (for example `? * 0 = 5`, `? * 0 = 0`, or a division by zero), the refusal is `data` with the words `no unique rational operand`. A pair with two holes, no hole, or a stated answer that is not a rational is also a `data` refusal.

When no declared operation fits every demonstration, the refusal stays `law` and also diagnoses a single conflict: if removing exactly one demonstration leaves exactly one declared operation fitting the rest, that demonstration is named in `outlier` with the remaining rule and its words (`demonstration`, `rule`, `says`), and the text says removing it leaves that rule. If two or more removals each leave a unique rule, all are listed in `outlier_candidates` and none is named (`outlier` is empty), because the data does not settle which one is wrong. If no single removal leaves a unique rule, both `outlier` is empty and `outlier_candidates` is empty. No rule is guessed from the conflict; the read stays refused.

All nine marks hold: R1 the unique fit is read and applied exactly, R2 ambiguity names every tied rule and answers nothing, R3 no fit is a `law` refusal and bad data is a `data` refusal, R4 all seven declared operations are covered with exact rationals and no float, R5 the tool and phrase openings reach the reader with no old answer moved, R6 an ambiguous refusal asks for the missing demonstration that settles the tie (`ask_for`: a separating input pair and each tied rule's answer) and feeding either answer settles it, R7 a worked answer given as a hole (`2, 3 -> ?` or `2, 3 -> hole`) is filled from the unique rule (`filled`), while a hole in an input stays a `data` refusal, R8 a new pair that names one missing input operand and states an answer (`?, 5 -> 15` or `3, ? -> 15`) is solved for the exact rational operand that gives that answer (`solve_for`, `missing`, `relation`), and a pair with no unique rational operand is a `data` refusal, R9 when no declared operation fits every demonstration, a single demonstration whose removal leaves a unique declared operation is named in `outlier` with that remaining rule, while two or more possible conflicts are listed in `outlier_candidates` and none is named.

## 2. The marks

| mark | what must hold | how it is read |
|---|---|---|
| **R1** | the unique declared operation that fits every demonstration is read and applied to the new pair exactly | `work_out` on worked pairs; `TestToolSurface` on `tool rule demos 2, 3 -> 6 ; 4, 5 -> 20 ? 3, 5` |
| **R2** | when more than one operation fits, the read is an `ambiguity` refusal that names every tied rule and answers nothing | `work_out` and `tool rule demos 2, 2 -> 4 ? 3, 3` name `add` and `multiply`, answer is empty |
| **R3** | no fitting rule is a `law` refusal and bad data or a missing new pair is a `data` refusal | `TestRefusals` and the tool's refusal tests |
| **R4** | all seven declared operations are covered, values are exact rationals, and the module has no float site | `OPERATIONS` and `apply_rule` tests; `exactness.module_float_sites` is empty |
| **R5** | the reader is reached as `tool rule demos` and through English phrase openings, with no old answer moved | toolbox registration, the five phrase openings, and the tool tests |
| **R6** | an ambiguous refusal asks for the missing demonstration that settles the tie (`ask_for`: a separating input pair and each tied rule's answer) and feeding either answer settles it | `ask_for` on `work_out([\"2, 2 -> 4\"], \"3, 3\")`, the refusals with an empty probe, and the tool's `ask_for_input` and `ask_for_answers` |
| **R7** | a worked answer given as a hole (`2, 3 -> ?` or `2, 3 -> hole`) is filled from the unique rule (`filled`), while a hole in an input stays a `data` refusal | `work_out` on `[\"2, 3 -> ?\", \"4, 5 -> 20\"]`, the ambiguity and divide-by-zero cases, and the tool's `filled` figure |
| **R8** | a new pair that names one missing input operand and states an answer (`?, 5 -> 15` or `3, ? -> 15`) is solved for the exact rational operand that gives that answer (`solve_for`, `missing`, `relation`), and a pair with no unique rational operand is a `data` refusal | `TestMissingOperand` on both sides of every declared operation, the zero and fraction cases, and the tool's `missing` and `relation` figures |
| **R9** | when no declared operation fits every demonstration, a single demonstration whose removal leaves a unique declared operation is named in `outlier` with that remaining rule, while two or more possible conflicts are listed in `outlier_candidates` and none is named | `TestConflictDiagnosis` on one conflict, two possible conflicts, no candidate and a holed answer set aside; the tool's `outlier`, `outlier_rule` and `outlier_candidates` |

All nine marks hold: R1-R9 met. Yes: the reader answers exact arithmetic demonstrations on rationals only.

The figures are 9 of 9 marks R1-R9 met, 7 declared operations, 50 tests in `test_rule_induction_demos.py` (17 supplied by Phase 513, 5 for the Phase 517 tool surface, 4 for the Phase 518 missing-input probe, 6 for the Phase 519 missing-answer fill, 12 for the Phase 520 missing-operand solve, 6 for the Phase 521 conflict diagnosis), 3 refusal classes (`data`, `law`, `ambiguity`), 1 separating probe asked on a tie (`1, 1` for `add` against `multiply`: `add` gives 2, `multiply` gives 1), 1 missing worked answer filled from the unique rule (`2, 3 -> ?` becomes `2, 3 -> 6` under `multiply`), 1 missing input operand solved from a stated answer (`?, 5 -> 15` becomes `3` under `multiply`), 1 conflict diagnosis (a single outlier named; 2 candidates listed and not narrowed), 0 float sites in the module, and 0 old answers moved: the tool is a new entry in the toolbox and its phrase openings are new patterns, so no existing tool route or answer changes.

## 3. The tool and the phrase openings

`tool rule demos a, b -> answer ; ... ? a, b` hands the demonstrations and the new pair to `work_out`, and reports the rule, the worked relation and the exact answer; on a refusal it reports the precondition and every tied rule, and on an ambiguous read it also reports the asked-for missing demonstration (`ask_for_input` and `ask_for_answers`); a missing worked answer is filled from the unique rule and reported in `filled`. When the new pair names one missing input operand and states an answer (`tool rule demos 2, 3 -> 6 ; 4, 5 -> 20 ? ?, 5 -> 15`), the tool reports the missing side (`missing`), the solved operand (`answer` and `value`) and the checked relation (`relation`), and refuses `data` when no unique rational operand gives the stated answer. On a `law` refusal the tool reports a single conflicting demonstration in `outlier` and `outlier_rule`, and lists every possible conflict in `outlier_candidates`; when more than one demonstration could be the conflict, neither `outlier` nor `outlier_rule` names one. With no argument it lists the 7 declared operations and the usage.

The English phrase openings route a question to the tool:

* "read the rule from the worked demonstrations 2, 3 -> 6 ; 4, 5 -> 20 ? 3, 5"
* "what is the rule of the worked demonstrations 2, 3 -> 6 ; 4, 5 -> 20 ? 3, 5"
* "apply the rule from the demonstrations 2, 3 -> 6 ; 4, 5 -> 20 ? 3, 5"
* "rule demos 2, 3 -> 6 ; 4, 5 -> 20 ? 3, 5"

The reader answers only arithmetic demonstrations on exact rationals. It does not claim ARC grids, ARC scores or a wider rule vocabulary, and the ARC score pause stays in place.

## 4. Files and checks

* The reader: `src/glm_universal/reasoning/rule_induction_demos.py` (Phase 513; the Phase 518 `ask_for` probe, the Phase 519 missing-answer fill, the Phase 520 `solve_for` missing-operand solve and the Phase 521 conflict diagnosis added).
* The tool and phrase openings: `src/glm_universal/runtime/toolbox.py`.
* The tests: `src/glm_universal/tests/test_rule_induction_demos.py` (50 tests).
* This study: `studies/RULE_INDUCTION_DEMOS_STUDY.md` and `studies/RULE_INDUCTION_DEMOS_STUDY.yaml`.
* Prior work: Phase 513 `reasoning/rule_induction_demos.py`; `reasoning/README.md` row.

Focused checks: `pytest src/glm_universal/tests/test_rule_induction_demos.py -q`, `pytest src/glm_universal/tests/test_wiring_round.py -k "availability or reasoning_wiring_census" -q`, `study_manifest --show RULE_INDUCTION_DEMOS_STUDY`, `tools dates`, `tools brief --check`, `git diff --check`.

*Last altered 30 December 2026 (Phase 521).*
