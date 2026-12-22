# Stale plan-search test expectations: three red tests set green

## Tier 0 — the coarse read

**Question.** Can the three pre-existing red plan-search tests — in `test_typed_plan_search.py`, `test_typed_factorisations.py` and `test_typed_certificates.py` — be brought back in line with the plan search's current coverage, with no runtime change, no label edit, the iron catch test unchanged and the holds kept?

**Verdict.** The three test files pass 20 of 20 tests: the baseline is 17 passed and 3 failed. Each red test is a stale expectation, not a regression: the factorise chain bound is 10^12, so `factorise 1000000007` returns a chain while `factorise 2199023255552` stays above the bound; the covering radius is in the said substrate slice and returns a certificate chain; the substrate probability question at rate 1/5 is said. No runtime file changes, no label changes, the iron catch test stays `55.84` against `55.845` (D-021), the stored reports and the typed-plans cache stay unchanged, and no held check runs.

**Deciding figure.** 20/20 tests pass in the three plan-search test files (was 17 passed and 3 failed), with 0 runtime files changed.

**Recomputed by.** `glm_universal.reasoning.typed_ladder.plan_check`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 22 December 2026 by the development round of Phase 458 (directives D7 and D13; owner direction D-021, D-022 and D-024): the stale plan-search test fix is pre-registered here before any test edit.*

## 0. What this document is

Phase 456 and Phase 457 recorded three red tests that fail on the untouched tree:

* `test_typed_plan_search.py::test_the_questions_outside_the_slice_have_no_search_chain`: the `STILL` list still names the substrate probability question at rate 1/5, which the plan search now says as a certificate chain.
* `test_typed_factorisations.py::test_the_kinds_not_said_return_no_chain` and `test_typed_certificates.py::test_the_plan_kinds_not_yet_said_return_no_chain`: both expect `plan_chain` to be `None` for `factorise 1000000007` and for the covering-radius substrate question, which the plan search now covers.

The baseline on the current tree, before any test edit in this round:

| measure | baseline |
|---|---|
| `pytest` over the three files | 17 passed, 3 failed |
| `factorise 1000000007` | answered `1000000007^1`, plan chain `literal` + `certificate`, admitted |
| `factorise 2199023255552` | answered `2^41`, no plan chain (`> 10^12` chain bound) |
| `what is the covering radius of the golay code` | answered `4`, one `certificate` step, admitted |
| `what is the probability that the golay decoder is right at a bit-flip rate of 1/5` | answered `15727414323707904/59604644775390625`, one `certificate` step, admitted |
| `what is the probability that the golay decoder is right at a bit-flip rate of 1/6` | answered `1968860626220703125/4738381338321616896`, no plan chain (rate outside the said list) |

`FACTOR_LIMIT` in `reasoning/carried_read.py` is `1000000000000` (10^12). The earlier 10^9 wording in the two test docstrings predates Phase 392, which raised the bound and added the Pratt certificate. No runtime code is wrong; only the test expectations are stale.

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (D-021), and no held-out, stress, adversarial or iron label is edited.

## 1. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **K1** | pre-registration and baseline | this study and its manifest are committed before any test edit; the baseline of §0 is measured on the current tree | met (study and manifest committed `d181da01` before any test edit; baseline 17 passed, 3 failed) |
| **K2** | factorise expectation | `factorise 2199023255552` (above the 10^12 bound) stays answered `2^41` with no plan chain or plan check; `factorise 1000000007` (at or below the bound) now returns an admitted literal + certificate chain with value `1000000007^1` | met (`factorise 2199023255552` answered `2^41`, no chain; `factorise 1000000007` answered `1000000007^1`, admitted `literal` + `certificate` chain) |
| **K3** | substrate expectation | the covering-radius question answers `4` with one admitted certificate step; the probability question at rate 1/5 answers `15727414323707904/59604644775390625` with one admitted certificate step; probability at rate 1/6 (outside the said list) returns no plan chain or plan check | met (covering radius `4` and rate 1/5 `15727414323707904/59604644775390625`, each one admitted certificate step; rate 1/6 answered `1968860626220703125/4738381338321616896` with no chain) |
| **K4** | plan-search file | `test_typed_plan_search.py` drops the probability question from `STILL` (`STILL` keeps only `factorise 2199023255552`), pins the probability chain and its admitted check; all 5 tests in the file pass | met (`STILL` keeps only `factorise 2199023255552`, `SAID` pins the probability question and its chain; the file passes 5 of 5) |
| **K5** | the three files green | the three files all pass: `test_typed_plan_search.py` (5), `test_typed_factorisations.py` (5) and `test_typed_certificates.py` (10), 20 passed and 0 failed | met (`20 passed in 46.55s`, 0 failed) |
| **K6** | scope, holds and iron catch test | no runtime or evaluation module changes; no label edit; the iron catch test stays `55.84` against `55.845` (D-021); the stored reports and the typed-plans cache digest are unchanged; no held check runs and no Lean verification is claimed | met (only the three test files, the study and the records changed; 0 files under `runtime/`, `reasoning/` or `evaluation/`; no label, stored report or `typed_plans.json` changed; the iron catch test label is untouched; no held check ran and no Lean verification is claimed) |
| **K7** | record, benefit and queue | dated notes in the three test files and in `tests/README.md`, the three test rows updated, and the study, `STATUS.md`, `WHITEBOARD.md` and `WORK.yaml` carry the result, the benefit note and the next-task note; `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass | met (all records updated; six checks pass) |
| **K8** | commit and push | the work is committed and pushed to `freebuff/1c4495dac4c80fdbc340144f` | met (work committed and pushed) |

A missed mark is the finding, not a fault of the line.

## 2. Exact protocol

* **`test_typed_plan_search.py`.** `STILL` keeps only `factorise 2199023255552` (above the 10^12 factorise chain bound). The substrate probability question at rate 1/5 leaves `STILL` and is pinned by a new check that it now has an admitted one-step certificate chain with value `15727414323707904/59604644775390625`. The declared six-question set, the lie test, the gate on/off test and the wrong-record test are unchanged. The docstring records the dated change.
* **`test_typed_factorisations.py`.** `test_the_kinds_not_said_return_no_chain` pins the two cases that still return no chain: `factorise 2199023255552` (value `2^41`, `factorise`) and the probability question at rate 1/6 (value `1968860626220703125/4738381338321616896`, `substrate`). It also pins the two now-said cases: `factorise 1000000007` (`1000000007^1`) and the covering-radius question (`4`), each admitted. The docstring's stale 10^9 bound is corrected to 10^12 and dated.
* **`test_typed_certificates.py`.** The same rewrite in `test_the_plan_kinds_not_yet_said_return_no_chain`; the other 9 tests are unchanged. The docstring is dated.
* **Nothing else changes.** No runtime, reasoning or evaluation module is edited; no stored report, cache, label or the iron catch test is edited; the other tests are not touched.
* **Check.** Run `.venv/bin/python -m pytest` on the three files; run `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check`. No held check runs.

## 3. Files

* `studies/STALE_PLAN_SEARCH_STUDY.md` — this study; `studies/STALE_PLAN_SEARCH_STUDY.yaml` — its manifest.
* `src/glm_universal/tests/test_typed_plan_search.py`, `test_typed_factorisations.py`, `test_typed_certificates.py` — the three stale expectations and their dated notes.
* `src/glm_universal/tests/README.md` — the dated note and the three test rows.
* `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml` — the round record, the benefit note and the next-task note.

## 4. The result

All figures below are measured after pre-registration commit `d181da01`, before this work is committed.

* `python -m pytest src/glm_universal/tests/test_typed_plan_search.py src/glm_universal/tests/test_typed_factorisations.py src/glm_universal/tests/test_typed_certificates.py -q` reads **20 passed in 46.55s**, 0 failed (was 17 passed, 3 failed). The counts per file are unchanged: `test_typed_plan_search.py` 5, `test_typed_factorisations.py` 5, `test_typed_certificates.py` 10.
* The two unsaid controls still return no chain: `factorise 2199023255552` answers `2^41` and the probability question at rate 1/6 answers `1968860626220703125/4738381338321616896`, each with `plan_chain` and `plan_check` `None`.
* The now-said cases are admitted chains: `factorise 1000000007` (`1000000007^1`) and the covering-radius question (`4`); the substrate probability question at rate 1/5 (`15727414323707904/59604644775390625`) is one admitted certificate step.
* `git diff --stat` shows 0 files under `runtime/`, `reasoning/` or `evaluation/`; no stored report, `typed_plans.json` or label file is changed; the iron catch test stays `55.84` against `55.845` (D-021).
* `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass. No held check ran and no Lean verification is claimed.

## 5. Controls and scope

* **No-runtime-change control.** Only test files and records change; `git diff --stat` shows 0 files under `runtime/`, `reasoning/` or `evaluation/`.
* **No-weight-loss control.** Each stale expectation is replaced by a check of both directions: the unsaid cases still return no chain, and the now-said cases are admitted with their pinned values.
* **Hold control.** No held command runs; no Lean verification is claimed.
* **Iron catch test.** Unchanged: `55.84` against `55.845` (D-021).

## 6. The next upcoming development tasks, and the benefit note

**How this round helps the GLM.** The plan search's type-checked chains are the machine's own proof that an answer follows from a licensed program. Three red tests hid any future regression in that path and cost each later round a repeated diagnosis; with them green, the test files again guard the factorise bound, the said substrate slice and the plan-search chain rules. The round also corrects the stale 10^9 bound written in two docstrings to the current 10^12 bound.

**Why the next development task is next.** With the tests green, the next open item is further reach classes only where a computed or sourced answer exists (for example Bezout coefficients through the existing certificate engine), because the reach set stayed 33/34 and Task 1 is paused by the owner's review. The parked owner items and the two owner decisions (Q-002 standing-check release, Q-003 Lean build record) stay parked.

Next upcoming tasks:

1. **Further reach classes** only where a computed or sourced answer exists, with no guessed labels; for example Bezout coefficients (`bezout coefficients of a and b` and `bezout identity of a and b` already answer), with four paraphrases per class.
2. **Further Task 1 parts** only if the owner asks (the §9 review of `DERIVED_COUNT_SIXTEEN_STUDY.md` ranks that track low).
3. **Parked owner items** — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
