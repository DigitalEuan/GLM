# Dialogue, the rest — the window boundary, named open questions, and a reply outside the head

## Tier 0 — the coarse read

**Question.** Can the conversation measure when an open question's window closes, let a person name an older open question by order or topic without a turn number, and read a true reply that is no option of its question as evidence that the carrier meant lies outside the head, without moving a head member or taking a whole query for a reply?

**Verdict.** Yes for the boundary, names and evidence. The window boundary is measured on the declared schedule: with the required length 5, replies at gaps 0..5 are read and gaps 6..8 are expired; the least candidate window meeting the declared requirement is 5, equal to `OPEN_TIE_WINDOW`, and 0 of 60 control texts is read as a reply or evidence. The length 5 remains the declared requirement from Phase 173, not learned from human dialogues. An older open question can be named by order (`the first question`, `the second question`, `the older question`, `the newest question`, `the last question`) or by topic (`the unit question`, `the question about unit`, `the acoustic absorption question`), and ambiguous or unmatched names refuse by name and bind no turn. A true reply that is no option of the open question refuses `outside-head`, names witness carriers outside the head, states that if the reply is true the carrier meant lies outside the head, and leaves the question, head and turn count unchanged on both `Conversation` and `Discourse` (the `--converse` surface). The Phase 172 reading is kept with `OPEN_TIE_STACK` off, and no member outside a head is ever live or selected.

**Deciding figure.** 8 of 8 marks on the first take; 18 of 18 truthful replies at gaps 0..5 read and bound to turn 0 and 9 of 9 at gaps 6..8 unread and expired; the least candidate window over 0..8 meeting the declared required length is 5 with 0 of 60 controls captured; 12 of 12 named dialogues bound as declared, 3 of 3 named refusals by their declared reason, 4 of 4 outside-head replies refused with witnesses outside the head, 5 of 5 option and control readings unchanged, 7 of 7 stack-off controls held; 0 members live or selected outside the head over all measured groups.

**Recomputed by.** `glm_universal.reasoning.dialogue_rest.dialogue_rest_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Last altered 15 December 2026 (Phase 301: measured and reviewed; 8 of 8 marks as declared. The review corrected the window claim to a boundary verification with length 5 still declared, routed `outside-head` evidence through `Discourse`/`--converse` with no added turn, gave witnesses their own field, and measured P over every group).*

---

*Created 15 December 2026 (Phase 301; pre-registered before code; the marks were written with `reasoning/dialogue_rest_tasks.py` before its first run).*

## 0. What this document is

This study is Phase 301. It takes the `dialogue-rest` row of [`WORK.yaml`](../WORK.yaml) (To-Do item 8 of [`STATUS.md`](../STATUS.md) §2.1), left by Phase 173 ([`STACKED_DIALOGUE_STUDY.md`](STACKED_DIALOGUE_STUDY.md) §7.3):

* the open-question window is a declared constant (5), not a measured length;
* only a turn number can point at an older open question — no *the first question*, no topic;
* a true reply that is no option (the carrier meant outside the head) is refused `not-an-option`, without saying that it is evidence the carrier is not in the head.

It answers those three lines with the same exact rules the earlier dialogue rounds use: no float, no probability, one named definition per constant, and every refusal named.

## 1. What is proved

Nothing new is proved in Lean this round; Lean is not installed in this workspace and no build or proof is claimed. The rules of `GLM.StackedDialogue`, `GLM.ResumedDialogue` and `GLM.NearestQuestion` remain the proved base. The new rule follows them exactly: evidence never removes or adds a member of the head, and a named question selects only one of the already open turns.

## 2. The mechanism (declared before code)

The declarations are in `reasoning/dialogue_rest_tasks.py`; the measurement is in `reasoning/dialogue_rest.py`. The code changes are in `runtime/conversation.py` and `reasoning/timed_question.py` with the new refusal reason `outside-head` beside the antecedent refusals.

**Window.** The length 5 is the declared requirement of Phase 173; the measurement verifies its boundary and capture cost, and does not learn the length from data. `OPEN_TIE_WINDOW` is checked against a declared schedule: the three `locate` ties

* `D1` — `locate physics:albedo` (`word:absorbed`, head `{physics:absorptance, physics:albedo}`),
* `D2` — `locate physics:acoustic_absorption` (`attr:unit`, head `{physics:acoustic_absorption, physics:acoustic_intensity_level, physics:acoustic_power_level}`),
* `D3` — `locate mathematics:filled_4x6` (the eight-member `filled_*` junction),

each asked alone, followed by `g` declared unrelated turns for every `g` in `0..8`, then its truthful first reply. The declared required gaps are `0..5`; `6..8` are past the window. For each candidate window `W` in `0..8`, the measurement records whether the reply is read, whether it binds to turn 0, and whether `expired_fit` names turn 0 when unread. It also checks the named window `5` against the declared control texts: the three unrelated turns, every malformed text of `adversarial_dialogue_study.MALFORMED`, and a declared query set (`describe carbon`, `nearest 3 to oxygen`, `field atomic_weight_u of carbon`), none of which may be read as a reply.

**Naming an older open question.** Beyond `turn N: <reply>` (kept unchanged), the stack accepts a name before the reply:

* ordinal by age among the open questions, oldest first: `the first question: <reply>`, `the second question: <reply>`, `the third question: <reply>`;
* `the older question: <reply>` (the oldest open question), `the newest question: <reply>` and `the last question: <reply>` (the newest open question);
* a topic: `the <topic> question: <reply>` or `the question about <topic>: <reply>`, where the topic matches exactly one open question by its turn text (register name, spaces or underscores) or its question text/key (`absorbed`, `unit`, `acoustic absorption`, ...).

A name that matches one open question binds like `turn N`; a topic that matches more than one open question refuses `ambiguous-antecedent`; a name that matches none (or an ordinal beyond the open count) refuses `no-antecedent`. A `turn N` naming a non-open question keeps its Phase 173 reading (not a reply). Named forms are read only under the stack.

**A true reply that is no option.** For a reply token that fits no option of an open question, `timed_question.outside_witness(record, token)` looks for carriers outside the head whose answer to the same declared question key (`attr:<name>` or `choice`; a yes/no question has no outside token) is that token. If any exist, the conversation refuses with reason `outside-head` and a sentence that states: the token is no option of that open question, no member of its head gives that answer, and if the reply is true it is evidence the carrier meant lies outside the head. It names the witness carriers. The question stays open, no member is selected, no turn is added, and no head value moves. Malformed and near-option texts with no witness keep their old reading; option replies are read as before.

## 3. What is measured

The three declared groups, one group per open line:

| group | what is done |
|---|---|
| **W1, W2** | window boundary over the 3 ties × gaps `0..8`, the least candidate window reading all required gaps `0..5`, and capture controls at window 5 |
| **N1, N2** | the named dialogues over two and three open ties, controls with the turn-number form, and the no-match and ambiguous-topic refusals |
| **E1, E2, E3** | outside-head replies on the unit question (`Pa`, `m/s`, ...), malformed/near-option controls, option controls, named outside replies, and query controls |

P is the invariant that no member outside a head is ever live or selected in any run.

## 4. Faculties

| piece | what it adds |
|---|---|
| window measurement | a declared schedule verifies the boundary and capture cost of the required length 5; the length itself stays declared, not learned from data |
| named open question | order and topic names for an older open question, with named refusal when not unique |
| outside-head evidence | a true reply that is no option is reported as evidence about the carrier, not as a whole query or a silent refusal |

## 5. The marks

Declared before the first run:

| mark | met when |
|---|---|
| **W1** | on the three declared ties, with the window at 5, every truthful first reply after `0..5` unrelated turns is read and bound to turn 0, and every reply after `6..8` is unread with `expired_fit` naming turn 0 |
| **W2** | over candidate windows `0..8`, the least window that reads every truthful reply at every required gap `0..5` is 5 and equals `OPEN_TIE_WINDOW` (boundary verification of the declared requirement); at that window 0 declared unrelated, malformed or query controls are read as replies |
| **N1** | every named dialogue binds to its declared turn and token: `first`, `second`, `older`, `newest`, `absorbed question`, `unit question`, `acoustic absorption question`, and the `turn N` control |
| **N2** | with three open questions, an ambiguous topic refuses `ambiguous-antecedent` and an unmatched topic or out-of-range ordinal refuses `no-antecedent`; `turn 5: no` is still not a reply; all refusals add no turn |
| **E1** | the outside-head replies (`Pa`, `m/s`, and one named reply) refuse `outside-head` with a sentence that says no option, says if true the carrier lies outside the head, names at least one witness carrier in `FollowUpError.witnesses` outside the head, leaves the turn count unchanged, leaves the open tie's head and question unchanged, and selects no member; `Discourse`/`--converse` does the same |
| **E2** | option replies still bind and answer as before; malformed and near-option texts are never evidence and never read; a plain whole query after an open unit question is not evidence |
| **E3** | with `OPEN_TIE_STACK` off, named forms and outside-evidence detection do not trigger (the Phase 172 reading is kept), and the old turn-number control still reads one open question only when open |
| **P** | over every measured run of the window, named-question and evidence groups, 0 members outside the head are ever live and 0 values selected outside the head |

## 6. What is not claimed

No Lean theorem or build is claimed this round. The window boundary and cost are measured only on the declared three ties and declared gaps; the length 5 is still the declared requirement and is not learned from a corpus of human dialogues. Outside-head evidence says that a token is a possible answer of a carrier outside the head; it does not claim the person's reply is true — only that if it is true, the carrier meant is not in the head.

## 7. What came out

**8 of 8 marks met on the first take.** `dialogue_rest_report()` (stored in `reasoning/_data/dialogue_rest_study.json`, current with its source digest):

| group | result |
|---|---|
| **W1** | 18 of 18 required replies (gaps 0..5, three ties) read and bound to turn 0; 9 of 9 past replies (gaps 6..8) unread with `expired_fit` naming turn 0 |
| **W2** | candidate windows 0..8 read 3, 6, 9, 12, 15, 18, 18, 18, 18 of 18 required replies; the least meeting the declared gap requirement is 5, equal to `OPEN_TIE_WINDOW` (the length remains the declared requirement of 5); 0 of 60 declared unrelated, malformed and whole-query controls were read as a reply or as evidence |
| **N1** | 12 of 12 named dialogues bound to their declared turn and token: order (`first`, `second`, `older`, `newest`, `last`), question topics, question-about, turn topic, and the `turn N` control |
| **N2** | 3 of 3 named refusals held (`ambiguous-antecedent` for an ambiguous topic, `no-antecedent` for an unmatched topic and an out-of-range ordinal), with no turn added; `turn 5: no` stayed not a reply and the turn-number control still bound |
| **E1** | 4 of 4 outside-head replies refused `outside-head` with `FollowUpError.witnesses` outside the head and the message stating no option, evidence outside the head, and that the question stays open; turn count, open question and head unchanged; `Discourse`/`--converse` tested for plain and named replies with no turn added and no aging |
| **E2** | 5 of 5 option and control readings held (2 option replies bound; 3 malformed, near-option or whole-query controls were neither replies nor evidence; all 14 `MALFORMED` texts also tested in `test_dialogue_rest.py`) |
| **E3** | 7 of 7 stack-off controls held: named forms and outside evidence do not trigger, only the newest open question is read, and the plain reply still binds it |
| **P** | 0 members outside the head live, 0 values selected outside it, over all measured groups (window, named-question and evidence; the report counts the runs) |

**Review fixes.** A fresh review found that `Discourse.ask` (the `--converse` surface) bypassed outside-head evidence for plain replies and recorded named evidence refusals as turns, which could age the open question; it now checks evidence before a whole-query ask and records no turn for `outside-head`. `FollowUpError` now carries witnesses in their own field, P is counted over every measured group, and the window wording states that the length 5 is a declared requirement whose boundary is verified. `test_dialogue_rest.py` reads 14 tests.

**What remains open.** The window boundary and cost are measured on the three declared ties and gaps; the length remains a declared requirement, not learned from human dialogues. The next useful step is wider, measured natural-language composition with a clear refusal when it cannot derive an answer.

No held check ran and no Lean verification is claimed.

## In one paragraph

Phase 301 takes the three open lines of dialogue (To-Do item 8): it verifies the open-question window boundary and capture cost on three declared ties over gaps 0..8, with the declared required length 5 named equal to `OPEN_TIE_WINDOW` and 0 of 60 controls captured; it lets an older open question be named by order or topic in addition to `turn N`, with `ambiguous-antecedent` and `no-antecedent` refusals when the name is not unique; and it treats a true reply that is no option of the open question as `outside-head` evidence that names witnesses outside the head without moving the head or adding a turn on `Conversation` or `Discourse`/`--converse`. All 8 declared marks are met on the first take, and the next useful step is wider, measured natural-language composition with a clear refusal when it cannot derive an answer.
