# Context offer — which energy is meant at a derivation tie

## Tier 0 — the coarse read

**Question.** When an *across domains* derivation is ambiguous because two declared formulas tie, can the engineering surface offer the declared context phrases that resolve the tie and ask which energy is meant, without changing the core refusal or any old answer?

**Verdict.** Yes. `engineering.context_frames.tie_offer` looks at the declared pin contexts whose quantity is asked and whose wheel appears in the tied formulas, and at the declared join contexts. A context is offered only when it answers with one of the tied formulas. The offer asks `which energy is meant?` and lists each choice with the formula it answers and a full across-domains follow-up question. `engineering.domains.frame_domains` calls `tie_offer` from `frame_domains`. The core `derive_domains` reason is untouched, no non-resolving context is offered, and the old answers, probes, coupling marks and reading marks hold.

**Deciding figure.** 5 of 5 marks O1-O5 met: 5 declared ties, 2 context choices each, 5 ties asking `which energy is meant?`, each choice a validated follow-up question with its formula, 0 non-resolving offers, 0 moved old reasons, 0 float sites; 4 tests pass in `test_context_offer.py`.

**Recomputed by.** `glm_universal.engineering.context_offer.offer_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 18 December 2026 (Phase 343).*

## 1. The offer

`engineering/context_frames.py` adds `tie_offer(target, inputs, answer=None)`. On an unanswered `DomainAnswer` with more than one formula, it looks at the declared pin contexts whose quantity is asked and whose wheel appears in the tied formulas, and at the declared join contexts. For each such context it asks `derive_in_context`; a context is offered only when it answers with one of the tied formulas.

The offer names the shared pinned quantity when every choice pins it -- `which energy is meant?` for the energy ties -- and falls back to `which context is meant?` otherwise. Its text keeps the old `derive_domains` ambiguity reason as a prefix, then lists each choice as `ask '<full across-domains question>' for <target> = <formula>`. Each option carries that full follow-up question as `question`, so the user can ask it directly; `offer_report` checks every follow-up answers to the formula it names.

`engineering/domains.py` calls `tie_offer` from `frame_domains` only for a question without a `where` clause. An answered question, a no-found refusal and a question that already names a context get no offer. The core `derive_domains` reason is untouched, so the battery and old pins keep their text.

The offer is made at the domains derivation tie, which is where *which energy is meant?* arises. A runtime `nearest` tie ranks the address table's carriers by distance; its question vocabulary asks the carriers' attributes and gloss words, not domain contexts. No `nearest` tie head contains a declared context that could split it, so the runtime `nearest` path is left unchanged and this study does not claim to change it.

The five checked ties are d16 (energy from power and time), d17 (power from energy and time), energy from charge and voltage, energy from capacitance and voltage, and time from energy and power. Each offers `energy-delivered` and `energy-stored-capacitor` in that order.

## 2. The marks

| mark | what must hold | how it is read |
|---|---|---|
| **O1** | an ambiguous tie at the engineering surface asks which quantity is meant and offers full across-domains follow-up questions for the resolving declared context phrases, with the old reason as a prefix | `offer_report()["ties"]` and `test_context_offer.py` |
| **O2** | each offered phrase and its follow-up question resolve the tie to the formula it names; no non-resolving context is offered | each option's `derive_in_context` and `speak.answer` answers and its declared formula |
| **O3** | the old Phase 170 probes, the 5 coupling marks K1-K5 and the 4 reading marks R1-R4 hold | `old_ok` and the tests |
| **O4** | no offer appears for an answered question, a no-found refusal or a question with a `where` clause; the core refusal text is unchanged | `boundaries_ok` and the tests |
| **O5** | the path uses exact arithmetic with no float site, and no held check or Lean verification is claimed | `model_float_sites == {}`, `exact_path_ok`, the study and tests |

**Yes.** All five marks hold: O1-O5 met.

## 3. Files and checks

* The offer: `src/glm_universal/engineering/context_frames.py` and `engineering/domains.py`.
* The report: `src/glm_universal/engineering/context_offer.py`.
* The tests: `src/glm_universal/tests/test_context_offer.py` (4 tests).
* Prior studies: `studies/CONTEXT_FRAMES_STUDY.md` §7.5, `studies/CONTEXT_LANGUAGE_STUDY.md` §1.
* This study: `studies/CONTEXT_OFFER_STUDY.md` and `studies/CONTEXT_OFFER_STUDY.yaml`.

Focused checks: `pytest src/glm_universal/tests/test_context_offer.py src/glm_universal/tests/test_context_language.py src/glm_universal/tests/test_domains.py src/glm_universal/tests/test_context_frames.py src/glm_universal/tests/test_context_couplings.py src/glm_universal/tests/test_context_reading.py -q`, `study_manifest --check`, `brief --check`, `tools dates`, `git diff --check`.

*Last altered 18 December 2026 (Phase 344 review: each offer choice is a full across-domains follow-up question, checked to answer to the formula it names; the scope is recorded as the domains derivation tie, not a runtime `nearest` tie).*

*Last altered 18 December 2026 (Phase 343).*
