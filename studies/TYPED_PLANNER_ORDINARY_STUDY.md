# Typed planner ordinary questions: prime-limit derivation and derivation-law plans

## Tier 0 — the coarse read

**Question.** On ordinary questions where a derivation is licensed — the prime limit of a positive rational or named interval and the seven derivation-law operations — can the typed planner answer with a typed plan and faculty `derive`, with exact values, unchanged refusals, no new wrong answers, and the reach probe, stored scored sets, fixed 30-task key and recorded wider benchmark rows unchanged?

**Verdict.** Measured 2 January 2027 (Phase 615): all six marks are met (O1–O6). The typed planner's `prime-limit` plan derives the largest prime dividing the numerator and denominator from the positive rational or a named interval's declared ratio through the exact factorisation certificate, agreeing with the field plan and refusing non-positive values. The typed `law-derivation` plan answers the seven derivation-law operations through the same gated question-frame reading with an identical body, while a refused law reading stays on the frames surface. The reach probe stays 33 correct, 0 wrong and 1 refused of 34 on both sides with 34/34 stable; canonical `by_faculty` becomes derive 22 / table 7, paraphrased derive 22 / table 8, `plans_named` 30 and 31, and the held-out language live split reads 43 derive / 33 table / 11 no plan / 3 refused. The fixed 30-task key, `derivation_tasks.py`, `derive_tasks.py`, wider benchmark rows and stored scored sets are unchanged.

**Deciding figure.** 6 of 6 marks met (O1–O6): live reach 33/34 correct, 0 wrong, 1 refused and 34/34 stable on both sides; canonical `by_surface` planner 33 correct / 0 wrong / 1 refused with no frames answers; canonical `by_reader` typed planner 29 correct / 1 refused, nl composition 3, grammar 1; paraphrased typed planner 30 correct / 1 refused, nl composition 2, grammar 1; canonical `by_faculty` derive 22 / table 7, paraphrased derive 22 / table 8; `plans_named` 30 canonical and 31 paraphrased; held-out language live split 87 answers: derive 43 / table 33 / no plan 11, 3 refused, 89/90 with the iron catch test the only wrong; prime-limit values 3, 3, 3, 5 held out and 7, 7, 5, 1 new exact, both non-positive refusals held; 14/14 derivation-law rows planner / typed planner / law-derivation / derive with identical bodies, refused law control still frames/refused; focused tests pass, stored scored sets untouched.

**Recomputed by.** `glm_universal.reasoning.derive_dashboard.reach_on_the_question_path`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 2 January 2027 (Phase 615 pre-registration only, before any runtime edit or target measurement). Last altered 2 January 2027 (Phase 615 measurement: `prime-limit` and `law-derivation` plans implemented, measured against O1–O6, all six marks met; focused tests pass; no stored retake, held check or Lean build).*

## 1. What this study pre-registers

Pre-registered only; no runtime code is edited and no target row is measured in this round (D13). This study takes D-035 item (2): reduce the no-plan and recall answers on ordinary questions by extending the typed planner wherever a derivation is licensed, without changing the fixed 30-task key, `derivation_tasks.py` or `derive_tasks.py`.

The baseline on the current tree, before any edit in this round:

| measure | baseline |
|---|---|
| reach canonical, live | 33 correct, 0 wrong, 1 refused of 34; paraphrased same; 34 of 34 stable; grammar alone 2 correct, 1 wrong, 31 refused |
| reach canonical readers | typed planner 22 correct, 0 wrong, 1 refused; nl composition 3; grammar 1; frames 7 |
| reach paraphrased readers | typed planner 23 correct, 0 wrong, 1 refused; nl composition 2; grammar 1; frames 7 |
| reach canonical `by_faculty` | derive 14, table 8; 12 with no typed plan (3 nl composition, 7 frames, 1 grammar, 1 refused source-refusal) |
| reach `plans_named` | 23 canonical, 24 paraphrased |
| held-out language live split (not a stored retake) | 90 items, 87 answers: derive 39, table 37, no plan 11, 3 refused; still 89/90 with only the iron catch test wrong (D-021) |
| prime-limit held-out rows (live) | `p-math-ratio-1`, `p-math-ratio-2`, `p-math-ratio-3`, `c-ratio-5-4`: all typed planner plan `field`, faculty `table`, values 3, 3, 3, 5 |
| derivation-law probe rows (live) | 7 canonical and 7 paraphrased: all surface `frames`, reader `frames`, no plan, faculty empty |
| fixed 30-task key and wider benchmark | unchanged (6/6 solvable exact, 24/24 controls held; `WIDER_DERIVATION_STUDY` 6/6 marks met) |
| stored scored sets (22 December 2026) | unchanged (not retaken, Q-002) |

## 2. The extension declared before code

Two ordinary question classes have a derivation licensed and are answered today without a typed derive plan:

1. **Prime limit from the ratio.** The harmonic register defines `prime_limit` as the largest prime dividing `n*d` and records "every coordinate computed from n and d". The typed planner today only reads the stored field, so `what is the prime limit of 3/2?` is plan `field`, faculty `table`. The round adds a typed `prime-limit` plan that computes the largest prime factor of the numerator and denominator from the stated positive rational, or from the declared `ratio` of a named interval row, using the exact factorisation certificate. The new frame sits before `field`; the existing field plan stays and must agree with it by the licensing rule. A non-positive rational is refused with a reason naming the positive-rational domain.
2. **The seven derivation-law operations.** `construct prefix code ...`, `decide unique decodability: ...`, `derive maximum entropy density on ...`, `solve eigenvalue problem for ...`, `derive transmission coefficient for ...`, `derive decimation-in-frequency fft ...` and `derive rate posterior for ...` are answered today by the `frames` surface, which runs the same `reasoning.derivation_planner` laws but returns no typed plan. The round adds a typed planner `law-derivation` plan that reads the answered law through the same question-frame reading (with its column-3 gate), returns the same answer body, and is chosen only when the reading is answered; the router sends only answered derivation-law readings to the planner before the frames surface, leaving refused law readings on the frames surface unchanged.

No other ordinary question class changes. Questions whose answer is recall only (definitions, lexicon relations, register fields, source lookups) keep their existing readers and faculty.

## 3. Marks declared before code

| mark | met when |
|---|---|
| **O1** | this study and its manifest are committed, with the manifest census pins, before any runtime edit or target measurement |
| **O2** | prime-limit derivation: the four held-out language prime-limit rows answer with plan `prime-limit`, faculty `derive`, values 3, 3, 3, 5 and 0 wrong; four new positive-rational questions `what is the prime limit of 7/5?`, `what is the prime limit of 14/9?`, `what is the prime limit of 6/5?` and `what is the prime limit of 1/1?` answer 7, 7, 5 and 1 with 0 wrong; the field plan still licenses the same value for the four held-out rows; no non-target answer changes |
| **O3** | prime-limit refusal controls: `what is the prime limit of 0?` and `what is the prime limit of -3/2?` are refused with a reason naming the positive-rational domain; 0 answered; a non-numeric phrase keeps no typed plan |
| **O4** | derivation-law plans: all 7 canonical and 7 paraphrased derivation-law probe questions answer through surface `planner`, reader `typed planner`, plan `law-derivation`, faculty `derive`, with the same answer body, verdict and exact content as the frames reading; 14/14 correct, 0 wrong; a refused law reading (`derive decimation-in-frequency fft for N = 6`) stays on surface `frames`, refused, with the same body as before |
| **O5** | reach and held-out stability: reach canonical and paraphrased each 33 correct, 0 wrong, 1 refused, 34/34 stable; canonical `by_surface` planner 33 correct, 0 wrong, 1 refused and no frames answers; canonical `by_reader` typed planner 29 correct, 0 wrong, 1 refused, nl composition 3, grammar 1; paraphrased typed planner 30 correct, 0 wrong, 1 refused, nl composition 2, grammar 1; canonical `by_faculty` derive 22, table 7, 5 with no typed plan; paraphrased derive 22, table 8, 4 with no typed plan; `plans_named` 30 canonical and 31 paraphrased; held-out language live split 87 answers: derive 43, table 33, no plan 11, still 89/90 with only the iron catch test wrong (D-021) |
| **O6** | invariants and closure: fixed 30-task key, `derivation_tasks.py`, `derive_tasks.py`, `wider_derivation_tasks.py` and recorded wider benchmark rows unchanged; stored scored sets unchanged and not retaken (Q-002); no held check, cache census, pinned take, sign-off gate or Lean build; focused tests pass; `tools dates`, `tools brief --check` and `git diff --check` exit 0; study, manifest, `WORK.yaml`, `STATUS.md`, `SYSTEM.md`, paper, `MASTER_PLAN.md` and digest updated |

**Confident-wrong rule.** Any wrong answer on the four held-out prime-limit rows, the four new positive-rational rows, the 14 derivation-law rows or the reach probe fails the study as a whole. A miss is kept as a miss.

## 4. Controls and exact protocol

* The reach figures are read live through `derive_dashboard.reach_on_the_question_path`; the grammar-alone figure stays unchanged (2 correct, 1 wrong, 31 refused canonical; 31 stable).
* The held-out language figures are measured live by routing the 60 paraphrase items and 30 composition items in one session; this is not a stored scored-set retake. The stored reports stay as taken (22 December 2026).
* The prime-limit field plan and the new compute plan are both run through `semantic_plan.plan_question`: both must license the same value on the four held-out rows, and the first licensed outcome in frame order must be the `prime-limit` derive plan.
* The derivation-law readings are compared with `question_frames.read(text).body()` before and after the routing change; the bodies must be identical, and the column-3 gate must still run.
* The focus tests are `test_semantic_plan.py` (new prime-limit and law-plan tests), `test_derive_dashboard.py`, `test_source_refusal.py`, `test_derivation_two.py`, `test_question_frames.py` and `test_wiring_round.py -k availability`; each touched file is checked.
* No held check, stored scored-set retake, cache write, iron catch change (D-021) or Lean verification is made (Q-002, Q-003).

## 5. What would count against

Any wrong answer, any changed non-target answer, any refusal control answered, any law body or verdict changed, any stored report edited or retaken, any edit to the fixed 30-task key, `derivation_tasks.py`, `derive_tasks.py` or `wider_derivation_tasks.py`, or any float on the new path voids the affected mark. Changing the declared classes, marks, controls or counts after measurement begins voids the affected measurement (D13).

## 6. Files and scope

Pre-registration touches `studies/TYPED_PLANNER_ORDINARY_STUDY.md`, its manifest `studies/TYPED_PLANNER_ORDINARY_STUDY.yaml`, the active task card and platform row in `WORK.yaml`, `STATUS.md`, and the manifest census pins in `src/glm_universal/tests/test_wiring_round.py`. No runtime code, test code or measurement is written in this round.

The measurement round plans to edit `src/glm_universal/runtime/semantic_plan.py` (the prime-limit and law-derivation frames and their exact computations), `src/glm_universal/runtime/router.py` (send only answered derivation-law readings to the planner before the frames surface), and the pins in `test_semantic_plan.py`, `test_derive_dashboard.py`, `test_source_refusal.py` and `test_wiring_round.py`; it records the result in §7.

## 7. Result

Measured 2 January 2027 (Phase 615), after pre-registration commit `a6918c13` (D13).

* **O1 — met.** This study and its manifest were committed with the census pins in `test_wiring_round.py` before any runtime edit or target measurement (commit `a6918c13`).
* **O2 — met.** The four held-out language prime-limit rows answer with plan `prime-limit`, faculty `derive`, values 3, 3, 3 and 5 and 0 wrong: `p-math-ratio-1`, `p-math-ratio-2`, `p-math-ratio-3` and `c-ratio-5-4`. The four new positive-rational questions answer 7 for `7/5`, 7 for `14/9`, 5 for `6/5` and 1 for `1/1`, 0 wrong. The existing field plan still licenses the same value on all four held-out rows and on the new rows where a row is named, and the first licensed outcome is the `prime-limit` derive plan. No non-target answer changes.
* **O3 — met.** `what is the prime limit of 0?` and `what is the prime limit of -3/2?` are refused with the reason `the prime limit is defined for a positive rational, and 0 / -3/2 is not positive`; 0 answered. `what is the prime limit of silence?` gets no prime-limit plan from the candidate frames and is refused by the grammar.
* **O4 — met.** All 7 canonical and all 7 paraphrased derivation-law probe questions answer through surface `planner`, reader `typed planner`, plan `law-derivation`, faculty `derive`, with the same answer body, verdict and exact content as `question_frames.read(text).body()`; 14/14 correct, 0 wrong. The refused law reading `derive decimation-in-frequency fft for N = 6` stays on surface `frames`, refused, with the same body as before.
* **O5 — met.** Reach is 33 correct, 0 wrong, 1 refused on both canonical and paraphrased sides, 34/34 stable; canonical `by_surface` is planner 33 correct / 0 wrong / 1 refused with no frames answers; canonical `by_reader` is typed planner 29 correct / 0 wrong / 1 refused, nl composition 3, grammar 1; paraphrased is typed planner 30 correct / 0 wrong / 1 refused, nl composition 2, grammar 1; canonical `by_faculty` is derive 22 / table 7 / 5 with no typed plan, paraphrased derive 22 / table 8 / 4 with no typed plan; `plans_named` is 30 canonical and 31 paraphrased. The held-out language live split is 87 answers: derive 43, table 33, no plan 11, 3 refused; scoring the live 90 items is 86 correct plus 3 correct refusals = 89/90, with only the iron catch test wrong (D-021).
* **O6 — met.** The fixed 30-task key, `derivation_tasks.py`, `derive_tasks.py`, `wider_derivation_tasks.py` and the recorded wider benchmark rows are unchanged; the stored scored sets are unchanged and not retaken (Q-002); no held check, cache census, pinned take, sign-off gate or Lean build was run. Focused tests pass: `test_semantic_plan.py`, `test_source_refusal.py`, `test_derivation_two.py`, `test_question_frames.py` (126 passed, 76 subtests passed), `test_derive_dashboard.py` (12 passed) and `test_wiring_round.py -k availability` (1 passed, 7 deselected); `tools dates`, `tools brief --check` and `git diff --check` exit 0. Study, manifest, `WORK.yaml`, `STATUS.md`, `SYSTEM.md`, paper, `MASTER_PLAN.md` and `DIGEST.md` are updated.

The typed planner cache `reasoning/_data/typed_plans.json` was refreshed with `python3 -m glm_universal.tools plans --write` after the `semantic_plan.py` change, because it is a module cache keyed by the source digest; it is not a scored-set retake. The extension adds no float site (D7); both new computations use exact rational arithmetic and the factorisation certificate.
