# The across-domains frame reached from the typed planner and the conversation

## Tier 0 — the coarse read

**Question.** Can the typed planner and the base conversation reach the across-domains frame, its declared contexts and its tie offer as the router does, without changing any old answer?

**Verdict.** Yes. `GeometricSession.ask_planned` and the base `Conversation` and `Discourse` route an across-domains question to the engineering frame. The five declared ties get the same offer as `ask_engineering` and the offered follow-up questions; each offered context follow-up answers to its formula through the planner, the base conversation and Discourse, and an answered across-domains question answers through all three surfaces. An ordinary non-domains question keeps its old planner and conversation answers. The router sends every declared tie to the engineering surface with the same offer, and the old context-offer marks O1-O5 hold.

**Deciding figure.** 5 of 5 marks S1-S5 met: 5 declared ties offered through the typed planner, base conversation and Discourse (15 offers), their 10 offered context follow-ups answered through all three surfaces (30 answers), 1 answered across-domains question through all three surfaces, 0 moved ordinary answers, 0 float sites; 3 tests pass in `test_context_surfaces.py`.

**Recomputed by.** `glm_universal.engineering.context_surfaces.surfaces_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 18 December 2026 (Phase 347).*

## 1. The bridge

`runtime/semantic_plan.ask_planned` checks `engineering.domains.read_question(text)` first and hands a question it reads to `GeometricSession.ask_engineering`. `runtime/conversation.Conversation._solve_text` does the same for a whole turn or a rewritten follow-up, and `Discourse` with `surfaces=False` uses that method as its default asker. The router already sent an across-domains question to the engineering surface, and `--ask` and `--converse` already use the router, so their answers are unchanged.

The engineering frame reads the question shape, the declared context clause and the tie offer as before. A question without a tie keeps its old answer, a tie gets the same offer text as `ask_engineering` and the follow-up questions that `context_frames.tie_offer` offers, and a non-domains question keeps the old planner and conversation path. The report asks each offered follow-up question in the planner and in the same conversation after the tie, and checks the formula it declares.

## 2. The marks

| mark | what must hold | how it is read |
|---|---|---|
| **S1** | the typed planner answers an across-domains tie with the same offer as the engineering surface and answers each offered context follow-up to its formula | `surfaces_report()["ties"]` and `test_context_surfaces.py` |
| **S2** | the base conversation and Discourse answer an across-domains tie with the same offer and answer each offered context follow-up to its formula | `surfaces_report()["ties"]` and the tests |
| **S3** | an answered across-domains question answers through the planner, conversation and Discourse, and an ordinary non-domains question keeps its old planner and conversation answers | `surfaces_report()["answered"]`, `answers_ok` |
| **S4** | the router sends every declared tie to the engineering surface with the same offer, and the old context-offer marks O1-O5 still hold | `router.route` on every tie, `router_ok`, and `offer_report()["marks"]` |
| **S5** | the path has no float site and no held check or Lean claim is made | `model_float_sites == {}`, `certain_float_divisions == ()`, `exact_path_ok` |

**Yes.** All five marks hold: S1-S5 met. The figures are 15 offers (5 declared ties through the typed planner, base conversation and Discourse), 30 answers (10 offered context follow-ups through all three surfaces), and 1 answered across-domains question through all three surfaces.

## 3. Files and checks

* The bridge: `runtime/semantic_plan.py`, `runtime/conversation.py`, `runtime/discourse.py`.
* The report: `engineering/context_surfaces.py`.
* The tests: `src/glm_universal/tests/test_context_surfaces.py` (3 tests).
* Prior study: `studies/CONTEXT_OFFER_STUDY.md` §1, `studies/CONTEXT_FRAMES_STUDY.md` §7.5.
* This study: `studies/CONTEXT_SURFACES_STUDY.md` and `studies/CONTEXT_SURFACES_STUDY.yaml`.

Focused checks: `pytest src/glm_universal/tests/test_context_surfaces.py src/glm_universal/tests/test_conversation.py src/glm_universal/tests/test_discourse_state.py -q`, `study_manifest --check`, `brief --check`, `tools dates`, `git diff --check`.

*Last altered 18 December 2026 (Phase 348 review: the report compares each surface with `ask_engineering`, uses the offered follow-up questions in the same conversation, checks every declared tie through the router, and covers the full path in the float-site check).*

*Last altered 18 December 2026 (Phase 347).*
