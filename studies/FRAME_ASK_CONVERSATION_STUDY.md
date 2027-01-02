# The frame ask held open across turns — a separating output read back into `tool frame`

## Tier 0 — the coarse read

**Question.** When `tool frame` refuses an ambiguous or untested task and asks for the output of a separating input (a 2-component `E,p` state or a 3-component `E,px,py` state), can the conversation hold that ask open across turns, read the reply as an exact rational output for that input and answer the original task, without a wrong answer and without moving any existing answer?

**Verdict.** Yes. The conversation now holds a `tool frame` ask open: an ambiguous or untested `tool frame` turn that names a separating input leaves a question open naming that input; a reply giving an exact rational output for that input (worked or bare) is read back as a new demonstration, the task is rewritten with that demonstration before `?`, and `tool frame` answers the original task; an off-input or malformed reply is refused by the question layer and the ask stays open. All four declared marks F1-F4 are met across the declared cases A-D with 0 wrong, and 4 focused tests pass.

**Deciding figure.** 4 of 4 marks F1-F4 met: `tool frame 1,0 -> 0,1 ? 0,1` asks for input `2,1` with 2 components; the reply `2,1 -> -1,2` answers `-1,0`; `tool frame 1,0,0 -> 1,0,0 ? 1,1,0` asks for input `2,1,0` with 3 components and the reply `2,1,0 -> 2,1,0` answers `1,1,0`; off-input and malformed replies are refused and the ask stays open; 0 wrong; 0 float sites; 4 focused tests pass.

**Recomputed by.** `glm_universal.runtime.frame_question.frame_ask_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 1 January 2027 (pre-registration before any conversation-question code, report or measurement exists; Phase 587). Last altered 1 January 2027 (Phase 587: measured result; marks F1-F4 met).*

## 1. What this study pre-registers

`WORK.yaml` keeps the `frame-operators` row open and its next line asks to hold `tool frame`'s ask open across turns as Phase 173 does; the colour-induction ask (Phase 485) and the rule-demo ask (Phase 575) are the existing pattern. This study pre-registers the frame ask held open in the conversation.

**Declared mechanism.**

1. New cold module `glm_universal/runtime/frame_question.py`: `is_frame_question(record)` is true when `record["kind"] == "frame"`; `question_from_text(asked)` reads a refused `tool frame` text through `runtime.toolbox._frame` (one reader, D21) and returns a question record only when the result is a refusal with a non-empty `ask` figure (the record carries `kind: "frame"`, the asked input, the number of components, the original task text, and empty `options` and `others`); `parse_reply(record, text)` reads a reply as either an exact rational output for the asked input (`2,1 -> -1,2`, or the bare output `-1,2`) or `None`, components parsed and rendered as exact Fractions; `append_demo(asked, record, reply)` inserts `; <asked input> -> <output>` before the last `?` of the tool text; the cold report `frame_ask_report()` computes the declared marks F1-F4.
2. `glm_universal/runtime/conversation.py` binds the question through the Phase 173 stack rules: a refused `tool frame` turn whose figures hold an `ask` leaves the question open (`_question_of` tries `colour_question`, `rule_demo_question` and then `frame_question`); `_match_reply` reads a reply for a `frame` record with `frame_question.parse_reply`; `reply_rewrite` rewrites it with `frame_question.append_demo`. The conversation then asks the rewritten tool text as the next turn, and an answer or a refusal is the reader's own.
3. Refusals: a malformed or off-input reply is refused by the question layer (`parse_reply` returns `None`, so the existing conversation reply refusal holds) and the ask stays open; a rewritten task that is still refused by `tool frame` stays the reader's own refusal (no guess, no answer); the question layer reads no operator itself.

**Declared stored change.** No stored measurement is re-taken. If a changed module is named in a frozen record's `_SOURCES`, only that record's stored `source_digest` moves with the source and its payload stays as stored.

## 2. Declared cases

| case | turn or call | declared result |
|---|---|---|
| A | turn `tool frame 1,0 -> 0,1 ? 0,1` in a conversation | turn refused; open question kind `frame`, input `2,1`, components 2 |
| B | reply `2,1 -> -1,2` to A | rewritten `tool frame 1,0 -> 0,1 ; 2,1 -> -1,2 ? 0,1`; answered `-1,0` (0 wrong); a bare reply `-1,2` canonicalises to the same demonstration |
| C | turn `tool frame 1,0,0 -> 1,0,0 ? 1,1,0` in a conversation, then reply `2,1,0 -> 2,1,0` | open question kind `frame`, input `2,1,0`, components 3; rewritten task answered `1,1,0` (0 wrong) |
| D | reply `2,2 -> 4` (off input) or `blue` (not rationals) to A | the question layer refuses the reply (`parse_reply` None); the ask stays open; an off-input worked demonstration is not added |

## 3. Marks declared before code

| mark | what it measures | how it is measured |
|---|---|---|
| **F1** | the two declared asks are held: 2-component input `2,1` (2 components) from case A, 3-component input `2,1,0` (3 components) from case C | `frame_ask_report()` and the focused tests |
| **F2** | the replies answer the original tasks with 0 wrong: `-1,0` for case B, `1,1,0` for case C | `frame_ask_report()` and the focused tests |
| **F3** | off-input and malformed replies are refused by the question layer and the ask stays open (case D); a still-refused rewritten task stays refused with no answer | `frame_ask_report()` and the focused tests |
| **F4** | integrity: no float site in the new and changed modules; the question layer reads only through `toolbox._frame`; no stored measurement is re-taken; no Lean file or Lean verification is claimed; focused and existing conversation tests pass | exactness check, the focused test file, and the existing conversation test files |

**Declared before code.** Marks F1-F4 were declared before any conversation-question code, report or test existed. **Yes.** All 4 marks hold: F1-F4 met.

## 4. What this study does not claim

* It does not widen the frame families, the 3+1 dimensions work or the tick-budget or κ questions of the `frame-operators` row; those stay open.
* It does not re-take any stored measurement, run any held check or claim Lean verification.
* It does not change the colour conversation, the rule-demo conversation or any timed-question reply rule.

## 5. Files and status

* New module: `src/glm_universal/runtime/frame_question.py` (the question layer and its cold report, `frame_ask_report`).
* Changed modules: `src/glm_universal/runtime/conversation.py` (the frame binding in `_question_of`, `_match_reply` and `reply_rewrite`).
* Tests: `src/glm_universal/tests/test_frame_ask_conversation.py` (4 tests pass).
* Prior studies: `studies/FRAME_OPERATOR_STUDY.md`, `studies/FRAME_PLANE_STUDY.md`, `studies/COLOUR_CONVERSATION_STUDY.md`, `studies/RULE_DEMO_CONVERSATION_STUDY.md`.
* This study: `studies/FRAME_ASK_CONVERSATION_STUDY.md` and `studies/FRAME_ASK_CONVERSATION_STUDY.yaml`.
