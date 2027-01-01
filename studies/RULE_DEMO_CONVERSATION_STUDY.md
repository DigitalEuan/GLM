# The rule-demo ask held open across turns — a separating demonstration read back in the conversation

## Tier 0 — the coarse read

**Question.** When `tool rule demos` refuses a demonstration read as ambiguous and asks for a separating demonstration, can the conversation hold that ask open across turns, read the reply as a new worked demonstration and answer the original pair, for binary and unary demonstrations alike, without a wrong answer and without moving any existing answer?

**Verdict.** Yes. The conversation now holds a rule-demo ask open: an ambiguous `tool rule demos` turn leaves a question open that names the separating input and each tied rule's exact answer; a reply giving a rational answer or a worked demonstration for that input is read back as a new demonstration, the question is rewritten with that demonstration before `?`, and the unique rule answers the original pair; a reply that fits no tied rule stays the reader's refusal; an off-input or malformed reply is refused by the question layer and the ask stays open. All five declared marks R1-R5 are met across the declared cases A-G with 0 wrong, and 4 focused tests pass.

**Deciding figure.** 5 of 5 marks R1-R5 met: `tool rule demos 0, 0 -> 0 ? 2, 2` asks for input `1, 1` with add 2, subtract 0, reverse subtract 0, multiply 1, average 1; the reply `1, 1 -> 2` reads `add` and answers `4`; `1, 1 -> 1` asks again at input `1, 2` and `1, 2 -> 2` reads `multiply` and answers `4`; `1, 1 -> 7` stays a `law` refusal; a unary turn `0 -> 0 ? 5` asks for input `1` and the reply `1 -> 2` reads `double` and answers `10`; 0 wrong; 0 float sites; 4 focused tests pass.

**Recomputed by.** `glm_universal.runtime.rule_demo_question.rule_demo_question_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 1 January 2027 (pre-registration before any conversation-question code, report or measurement exists; Phase 574, committed as 45eebedb). Last altered 1 January 2027 (Phase 575: measured result; marks R1-R5 met).*

## 1. What this study pre-registers

`WORK.yaml` keeps the rule-induction row open for the reusable rule-induction mechanisms (reading rules from demonstrations, asking for missing input, refusing when unsure), and decision D-026 names that row as a ready line that moves the aim: T8 stays parked until the owner releases it, and D-022 queue items 2 and 3 wait on the release of the stored measurements (Q-002 open). This study pre-registers the next reusable mechanism: the rule-demo ask held open in the conversation, as the colour-induction ask is held open in Phase 485 (`COLOUR_CONVERSATION_STUDY.md`).

**Declared mechanism.**

1. New cold module `glm_universal/runtime/rule_demo_question.py`: `is_rule_demo_question(record)` is true when `record["kind"] == "rule_demo"`; `question_from_text(asked)` reads a refused `tool rule demos` text through `reasoning.rule_induction_demos.work_out` (one reader, D21) and returns a question record only when the read is an `ambiguity` refusal with a non-empty `ask_for` (the record carries `kind: "rule_demo"`, the asked input, each tied rule's exact answer, the demonstrations and the original pair); `parse_reply(record, text)` reads a reply as either a rational answer for the asked input or a worked demonstration `<input> -> <answer>` whose input is the asked input, and returns the canonical demonstration line `<asked input> -> <rendered answer>` or `None`; `append_demo(asked, record, reply)` inserts that demonstration before the last `?` of the tool text, as `colour_question.append_demo` does for colour grids; the cold report `rule_demo_question_report()` computes the declared cases and marks R1-R5.
2. `glm_universal/reasoning/rule_induction_demos.py` gains one public helper `parse_answer(text) -> Optional[str]`: a rational answer (whole or fraction, optional sign, surrounding space and quotes stripped) rendered by the reader's own number function and `render`, else `None`; `rule_demo_question.parse_reply` calls it, so there is one number rule (D21). The reader's `work_out` and `ask_until_unique` rules are unchanged.
3. `glm_universal/runtime/conversation.py` binds the question through the Phase 173 stack rules: a refused `tool rule demos` turn whose text holds an ambiguity ask leaves the question open (`_question_of` tries `colour_question` first and then `rule_demo_question`, so the colour ask is unchanged); `_match_reply` reads a reply for a `rule_demo` record with `rule_demo_question.parse_reply`; `reply_rewrite` rewrites it with `rule_demo_question.append_demo`. The conversation then asks the rewritten tool text as the next turn, and an answer or a refusal is the reader's own.
4. Refusals: a reply that fits no tied rule reaches the reader and stays its refusal (`law`, no guess, no answer); an off-input or malformed reply is refused by the question layer (`parse_reply` returns `None`, so the existing conversation reply refusal holds) and the ask stays open; the question layer reads no rule itself.

**Declared stored change.** No stored measurement is re-taken. If a changed module is named in a frozen record's `_SOURCES`, only that record's stored `source_digest` moves with the source and its payload stays as stored.

## 2. Declared cases

| case | turn or call | declared result |
|---|---|---|
| A | turn `tool rule demos 0, 0 -> 0 ? 2, 2` in a conversation | turn refused ambiguity; open question kind `rule_demo`, input `1, 1`, answers add 2, subtract 0, reverse subtract 0, multiply 1, average 1 |
| B | reply `1, 1 -> 2` to A | rewritten `tool rule demos 0, 0 -> 0 ; 1, 1 -> 2 ? 2, 2`; answered `add`, value 4 (0 wrong); a bare reply `2` canonicalises to the same demonstration |
| C | reply `1, 1 -> 1` to A | still ambiguous (multiply, average); the next question asks input `1, 2`; the reply `1, 2 -> 2` gives `multiply`, value 4 (0 wrong) |
| D | reply `1, 1 -> 7` to A | the reader's `law` refusal, no answer and no wrong answer |
| E | reply `2, 2 -> 4` (off input) or `blue` (not a rational) to A | the question layer refuses the reply (`parse_reply` None); the ask stays open; an off-input worked demonstration is not added |
| F | unary turn `tool rule demos 0 -> 0 ? 5`, then the reply `1 -> 2` | open question input `1`, answers double 2, halve 1/2, square 1, cube 1, negate -1; the reply `1 -> 2` reads `double` and answers 10 (0 wrong) |
| G | standalone `tool rule demos 0, 0 -> 0 ? 2, 2`, and the existing colour-grid and timed-question conversation cases | the same text and answers as before (0 moved) |

**Measured result.** All 5 marks hold: R1-R5 met. The cold report `rule_demo_question_report()` ran the declared cases A-G through `Conversation` and recorded: case A the turn refused with a `rule_demo` question at input `1, 1`, answers add 2, subtract 0, reverse subtract 0, multiply 1, average 1, tied list the five rules; case B answered `add` with `2 + 2 = 4` from the rewritten text `tool rule demos 0, 0 -> 0 ; 1, 1 -> 2 ? 2, 2`, and the bare reply `2` canonicalised to `1, 1 -> 2`; case C still refused after `1, 1 -> 1` and asked at input `1, 2`, then `1, 2 -> 2` answered `multiply` with `2 * 2 = 4`; case D stayed the reader's `law` refusal ("no declared operation fits") with no answer; case E refused `2, 2 -> 4` and `blue` in the question layer and the ask stayed open for the next valid reply `1, 1 -> 2` (`add`, 4); case F the unary turn `0 -> 0 ? 5` asked at input `1` with double 2, halve 1/2, square 1, cube 1, negate -1, and `1 -> 2` answered `double` with `2 * 5 = 10`; case G the standalone turn kept the reader's text, the colour-grid reply and rewrite matched `colour_question`, and the timed-question reply still matched `timed_question`. Exactness read 0 float sites and 0 certain float divisions in `reasoning/rule_induction_demos.py`, `runtime/conversation.py` and `runtime/rule_demo_question.py`. Focused `test_rule_demo_conversation.py` reads 4 passed.

## 3. Marks declared before code

| mark | what must hold | how it is read |
|---|---|---|
| **R1** | cases A and F: an ambiguous `tool rule demos` turn leaves a `rule_demo` question open that names the asked input and each tied rule's exact answer | the report's question records |
| **R2** | cases B, C and F: a reply is read back as the new demonstration, the text is rewritten with it before `?`, and the unique rule answers the original pair right (add 4, multiply 4, double 10), 0 wrong, for binary and unary reads | the report's answered rows |
| **R3** | cases D and E: a reply that fits no tied rule stays the reader's `law` refusal with no answer; an off-input or malformed reply is refused by the question layer and the ask stays open | the report's refusal rows |
| **R4** | case G: no existing answer, refusal, tool text or conversation case moves; the changed and read modules have 0 float sites | the report's unchanged rows and exactness |
| **R5** | the declared cases A-G run cold and all hold; the focused test file passes; marks R1-R4 hold | the report's marks and the focused tests |

**Declared before code.** Marks R1-R5 were declared before any conversation-question code, report or test existed. **Yes.** All 5 marks hold: R1-R5 met.

## 4. What this study does not claim

* It does not widen the rule vocabulary, the operation list, the ARC score or any held-out set; the ARC pause stays.
* It does not re-take any stored measurement, run any held check or claim Lean verification.
* It does not change the `tool induce` colour conversation or any timed-question reply rule.

## 5. Files and status

* New module: `src/glm_universal/runtime/rule_demo_question.py` (the question layer and its cold report, `rule_demo_question_report`).
* Changed modules: `src/glm_universal/reasoning/rule_induction_demos.py` (`parse_answer`), `src/glm_universal/runtime/conversation.py` (the rule-demo binding in `_question_of`, `_match_reply` and `reply_rewrite`).
* Tests: `src/glm_universal/tests/test_rule_demo_conversation.py` (4 tests pass).
* Prior studies: `studies/RULE_INDUCTION_DEMOS_STUDY.md`, `studies/COLOUR_CONVERSATION_STUDY.md`, `studies/COLOUR_CONVERSATION_FULL_STUDY.md`.
* This study: `studies/RULE_DEMO_CONVERSATION_STUDY.md` and `studies/RULE_DEMO_CONVERSATION_STUDY.yaml`.

Focused checks: `pytest src/glm_universal/tests/test_rule_demo_conversation.py -q` (4 passed), `pytest src/glm_universal/tests/test_wiring_round.py -k availability -q`, `tools brief --check`, `tools dates`, `git diff --check`. No frozen-path record lists the changed modules, so no stored `source_digest` moved and no stored measurement was retaken; no held check, stored retake or Lean build ran (Q-002, Q-003); no Lean verification is claimed.
