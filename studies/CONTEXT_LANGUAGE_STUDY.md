# Context language — the declared contexts read through the question shape

## Tier 0 — the coarse read

**Question.** Can the across-domains question shape, with its declared context clause, be read through the language descriptions' slot shapes instead of the engineering frame's regular expression, without moving any old answer?

**Verdict.** Yes. `language.descriptions.DOMAINS_QUESTION` adds a described slot shape for the domains question with target, input and context slots, an optional `where`, and it stays outside the runtime `QUESTIONS`. `engineering.domains.read_question` now uses the generic matcher. All eight declared contexts are carried in the `context` slot and read by `read_question`, the old probes and marks still hold, and no-context questions keep their exact old boundaries.

**Deciding figure.** 5 of 5 marks L1-L5 met: 1 described shape with 1 context slot, 8 of 8 declared contexts read through it, 0 old probe or mark changes, 0 moved boundaries, 0 float sites; 5 tests pass in `test_context_language.py`.

**Recomputed by.** `glm_universal.engineering.context_language.context_language_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 28 December 2026 (T12: the tier-0 verdict is quoted in the body, so the stronger tier contract holds).*

**The answer, in short.** Yes. `language.descriptions.DOMAINS_QUESTION` adds a described slot shape for the domains question with target, input and context slots, an optional `where`, and it stays outside the runtime `QUESTIONS`. `engineering.domains.read_question` now uses the generic matcher. All eight declared contexts are carried in the `context` slot and read by `read_question`, the old probes and marks still hold, and no-context questions keep their exact old boundaries.


*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 18 December 2026 (Phase 341: declared before the code).*

## 1. The shape, described

`language/descriptions.py` adds `DOMAINS_QUESTION`, exported beside the runtime query shapes but not added to `QUESTIONS` because the domains frame is an engineering surface, not a runtime query kind. The shape is:

> `(derive | express) <target> (in terms of | from) <input1 and input2 and input3> across domains where? <context>?`

The inputs form a list slot with minimum one and maximum three, cut at `and` or a comma. The `where` phrasing and the `context` slot are optional; a question without `where` has an empty context and no trailing words. The context slot keeps its leading article, so a declared phrase such as *the energy is delivered over a time* reaches `context_frames.read_where` unchanged.

The description language gains two small pieces the shape needs: an optional `Phrasing`, and a `ListSlot` maximum. The existing optional tails of `derive` (`in <domain>?`) and `measure` (`(...)? <class>?`) mark their separator as optional, so their matched behavior is unchanged.

`engineering.domains.read_question` drops its regular expression and matches `DOMAINS_QUESTION` through `language.build.match`. A matched `where` returns the context slot; without `where` the context must be empty and `where` is `None`.

## 2. The marks

| mark | what must hold | how it is read |
|---|---|---|
| **L1** | the domains frame has a described slot shape with target, input and context slots, an optional `where`, and it stays outside the runtime `QUESTIONS` | `context_language_report()` and `test_context_language.py` |
| **L2** | all eight declared contexts are carried in the `context` slot of the described shape and read by `read_question`; an undeclared phrase is still refused by name | the 8 context rows and the warm-phrase refusal |
| **L3** | the stored and delivered energy answers, the Phase 170 probes, the 5 coupling marks K1-K5 and the 4 reading marks R1-R4 still hold | `old_ok` and the tests |
| **L4** | the old inputs (one to three, comma or `and`, leading article dropped), expression form, no-context question, trailing words without `where` and missing `across domains` behave as before | `boundaries_ok` and the tests |
| **L5** | the path uses exact arithmetic with no float site, and no held check or Lean verification is claimed | `model_float_sites == {}`, `exact_path_ok`, the study and tests |

**Yes.** All five marks hold: L1-L5 met.

## 3. Files and checks

* The description and matcher: `src/glm_universal/language/descriptions.py`, `language/build.py`, `language/question.py`.
* The frame reader: `src/glm_universal/engineering/domains.py`.
* The report: `src/glm_universal/engineering/context_language.py`.
* The tests: `src/glm_universal/tests/test_context_language.py` (5 tests).
* Prior studies: `studies/CONTEXT_FRAMES_STUDY.md` §7.5 and `studies/LANGUAGE_STUDY.md`.
* This study: `studies/CONTEXT_LANGUAGE_STUDY.md` and `studies/CONTEXT_LANGUAGE_STUDY.yaml`.

Focused checks: `pytest src/glm_universal/tests/test_context_language.py src/glm_universal/tests/test_domains.py src/glm_universal/tests/test_context_frames.py src/glm_universal/tests/test_context_couplings.py src/glm_universal/tests/test_context_reading.py src/glm_universal/tests/test_language.py -q`, `study_manifest --check`, `brief --check`, `tools dates`, `git diff --check`.

*Last altered 18 December 2026 (Phase 342 review: the target slot keeps its articles so read_question strips exactly one leading article as before; the report field is renamed to `slots`, every declared phrase is checked, the exact-path sources include `context_frames.py`, the language imports move to module level, and the generic matcher and list slot validations are tightened; 5 of 5 marks L1-L5 still met).*

*Last altered 18 December 2026 (Phase 341).*
