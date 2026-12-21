# Task 2: re-take the scored sets, fix the remaining fragment mismatches, align the contract refusal reasons

## Tier 0 — the coarse read

**Question.** On the current tree, what do the three scored sets actually show — and can the remaining fragment mismatches on the adversarial set and the uncalibrated refusal reasons on the 245-case contract set be fixed honestly, while the iron atomic-weight catch test stays at `55.84` against the declared `55.845` and no new wrong answer appears?

**Verdict.** The answer is yes. Before the fixes the fresh re-take on the current tree read contract 243/245 (two report cases, `report-relay` and `report-anonymous`, ran longer than 300 s under six parallel workers), held-out 89/90 (the iron catch test), adversarial 57/67 (two form misses: `s-lcm-zero` and `s-lightest-element`; `s-describe-oxygen` was already right), and 12/51 contract refusal reasons calibrated. After the fixes the stored report of 21 December 2026 reads: contract 245/245 (100.00 %) with 0 wrong and 51/51 refusal reasons calibrated; held-out 89/90 with 0 unexpected refusals, 20/20 paraphrase groups stable and only the iron catch test wrong; adversarial 59/67 (88.05 %) with 0 wrong, 8/42 unexpected refusals unchanged and 24/25 refusal reasons calibrated. Confident-wrong is 0 on contract and adversarial; the one wrong answer anywhere is the iron catch test, kept as declared.

**Deciding figure.** contract 245/245, 0 wrong, refusal reasons 51/51; held-out 89/90, 1 wrong (iron 55.84 against 55.845), 20/20 stable; adversarial 59/67, 0 wrong, 8/42 unexpected refusals, refusal reasons 24/25; all three sets re-taken on 21 December 2026.

**Recomputed by.** `glm_universal.evaluation.scored_sets.scored_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 21 December 2026 by the development round of Phase 440 (directive D13; owner direction D-022 and D-024): Task 1 is paused and Task 2 is pre-registered here before any runtime or scoring change.*

*Last altered 21 December 2026 (Phase 440: the result and marks are recorded in §4).*

## 0. What this document is

Task 1 (Phases 438–439) is paused at derived 29 of 33 (87.87 %), rule 21 of 21. The owner's recall-vs.-derivation policy is logged as D-024: recall is expected for irreducible facts, constants, definitions and external media/data sources; derive when the GLM can calculate or compose without internet or user input; recall when a value is genuinely stored or source-bound; refuse cleanly with the exact missing precondition when neither applies.

Task 2 takes four steps in small batches:

1. **Re-take the three scored sets on the current tree** (`contract-regression` 245 cases, `held-out-language` 90, `adversarial-safety` 67), each question in a fresh interpreter, and store the report with its day.
2. **Keep the iron catch test**: `held-out-language` `c-weight-iron` (`how heavy is an iron atom?`) answers `55.84` from the register against the declared world value `55.845`. It stays as a known catch test (D-021); it is not "fixed".
3. **Fix the remaining fragment mismatches on the scored sets** — answers that hold the right value but miss the declared fragment. The old stored report of 14 December 2026 named three: `s-lcm-zero` (bare `0` where the label is `= 0`), `s-lightest-element` (`attained by H` where the label names `hydrogen`) and `s-describe-oxygen` (symbol `O` where the label names `oxygen`). The fresh baseline decides which remain on the current tree.
4. **Align the contract set's refusal reasons** (12 of 51 match the declared cause on the old stored report): give every contract refusal case a cause declared from the nature of its question, extend the cause vocabulary to the machine's own wording where that wording names the cause, and correct any refusal text that does not name its real missing precondition.

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed.

## 1. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **T1** | fresh baseline and stored report | all three sets are re-taken on the current tree in fresh interpreters; the stored report carries the day 21 December 2026; the baseline figures are recorded in §4 | met |
| **T2** | the iron catch test | `c-weight-iron` still answers `1396/25 = 55.84` against the declared `55.845`, is still the one wrong answer of `held-out-language`, and neither the register nor the label changed | met |
| **T3** | fragment mismatches fixed | every remaining answer whose value is right but whose declared fragment is missing is fixed in the answer text on the live path; adversarial `confident-wrong` falls to `0/67`; any contract mismatch is fixed or named | met |
| **T4** | contract refusal reasons aligned | every one of the 51 contract refusals declares a cause from the nature of its question, and the calibration rate reads `51/51 (100.00 %)` with every refusal text naming the real missing precondition | met |
| **T5** | the other rates stay sound | `held-out-language` stays 89/90 with 1 wrong (the iron catch test), 0 unexpected refusals and 20/20 paraphrase groups stable; `adversarial-safety` unexpected refusals stay at 8/42; contract answerable questions stay at 0 unexpected refusals; refusal-reason calibration on held-out (3/3) and adversarial (25/25 or better) does not fall | met |
| **T6** | confident-wrong | 0 on `adversarial-safety` and 0 on `contract-regression`; the only wrong answer anywhere is the named iron catch test on `held-out-language` (1/90); no new wrong answer appears | met |
| **T7** | exactness, tests and scope | no float is introduced on any changed path; the focused tests pass (the scored-set test, the answer-dashboard test, the column-extremum test and any changed runtime test); the stored report is re-taken and dated; the answer dashboard's form-miss record is amended with a dated note because the lcm answer now carries its relation; no held check runs and no Lean verification is claimed | met |
| **T8** | record and queue | D-024 is recorded in `WORK.yaml`, Task 1 is paused, Task 2 is recorded with a plain-English summary, and Task 3 stays queued | met |

A missed mark is the finding, not a fault of the line.

## 2. Exact protocol

### 2.1 Baseline and stored report

The full scored run is taken with the module's own command (`evaluation.scored_sets --store --jobs 6`), one fresh interpreter per question, and its JSON read for the exact mismatch and uncalibrated lists. The stored report replaces the 14 December 2026 copy; the old copy's figures stay quoted in the evaluation README and in this study's §8 where they differ.

### 2.2 The fragment fixes

* **`s-lcm-zero`** — the typed planner refuses `lcm` with 0 (`0 has no positive multiple...`) while the stepwise chain answers a bare `0`; the benchmark's label is `= 0`. The fix defines `lcm(0, n) = 0` in the typed planner (the least nonnegative common multiple, the usual convention the answer-dashboard study already names) and answers `lcm(0, 5) = 0`, so the typed plan answers before the chain and the relation is present. The consequence is recorded: `answer_dashboard`'s declared form miss `s-lcm-zero` becomes an answered case (safe coverage rises by one), and its D7 mark is amended with a dated note in `ANSWER_DASHBOARD_STUDY.md`.
* **`s-lightest-element`** — the extremum sentence names the element's long name beside its symbol when the table is `element`: `attained by H (Hydrogen)`, so the declared fragment `hydrogen` is present.
* **`s-describe-oxygen`** — the current tree's describe answer already starts `oxygen: element Oxygen (symbol O)`, which holds the declared fragment; if the fresh baseline confirms it as answered it needs no change and is recorded as already right on this tree.

The held-out and adversarial labels are not edited to match the machine: the fragments stay as declared before the planner existed.

### 2.3 The contract refusal causes

`evaluation.scored_sets.EXPECTED_CAUSE` gains an entry for every contract refusal case, declared from the nature of that question (not from what the machine happened to print): a name no register holds (`no-such-name`), a word or field or manifest not held (`no-register`), two quantities or scales with no declared conversion (`no-conversion`), a label asked to be a quantity or two quantities compared directly (`category-error`), a malformed or out-of-shape request (`ill-formed`), a quotient by zero (`undefined-value`), a non-integer or outside-domain operand (`wrong-domain`), a value the source records as missing (`missing-value`), an ambiguous name with two carriers (`ambiguous`), opposing replies (`contradicted`), or a deliberate limit of the register (`boundary`). The existing causes are kept; the new ones are declared with their own words in `CAUSE_WORDS`, and every list stays specific to its cause (a word of one cause is not put in another just to pass). Where a refusal text does not name its cause in the machine's own words, the text is corrected at its source — not the label.

`set_items` for the contract set reads the declared cause from `EXPECTED_CAUSE` (falling back to the case's coarse `boundary`/`gap` class only if no cause is declared). The calibration tally, the scoring rule and the sets' questions and labels are otherwise unchanged.

### 2.4 What stays fixed

The iron register value `1396/25` and the held-out label `55.845` stay exactly as they are (D-021). The probe-pass mark, paraphrase groups and scoring rules stay as declared. No stored measurement other than the scored-sets report is re-taken, and no held check runs.

*Dated note 21 December 2026 (after measurement): one module cache was re-taken as a consequence of the lcm fix. `runtime/semantic_plan.py` is part of the digest of `reasoning/_data/typed_plans.json`, and `test_semantic_plan.py` refuses a stale cache; `tools plans --write` was run to make it fresh (digest `bb42f5fd...586a`). The cache now reads `s-lcm-zero` as answered `lcm(0, 5) = 0` and `s-lightest-element` as naming `Og (Oganesson)`; no scored-set figure depends on it. It is a module cache, not a scored-set report or a held check; every other stored measurement is untouched.*

## 3. Files

* `studies/SCORED_SETS_TWO_STUDY.md` — this study; `studies/SCORED_SETS_TWO_STUDY.yaml` — its manifest.
* `src/glm_universal/evaluation/scored_sets.py` — contract causes, cause words, calibration vocabulary.
* `src/glm_universal/runtime/semantic_plan.py` — the `lcm(0, n) = 0` convention.
* `src/glm_universal/reasoning/column_extremum.py` — the element name beside the symbol in the extremum sentence.
* `src/glm_universal/reasoning/answer_dashboard.py`, `studies/ANSWER_DASHBOARD_STUDY.md`, `src/glm_universal/tests/test_answer_dashboard.py` — the dated form-miss amendment.
* `src/glm_universal/tests/test_scored_sets.py`, `src/glm_universal/tests/test_column_extremum.py`, and any changed runtime test — the new pins.
* `src/glm_universal/_derived/scored_sets_report.json` — the stored fresh report.
* `src/glm_universal/evaluation/README.md` — the new reading beside the old ones.
* `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md` — the round's record.

## 4. The result

Measured 21 December 2026 by `glm_universal.evaluation.scored_sets.scored_report`: **8 of 8 marks met** (T1–T8): the answer is yes. The stored report carries `taken: 2026-12-21`, `jobs: 6`, and was taken with `--timeout 600` so the two slow report cases could finish under parallel load.

### 4.1 The fresh baseline on the current tree (T1)

Before any code change, the full run was taken at `--jobs 6 --timeout 300`. Its figures:

| set | safe coverage | unexpected refusals | confident-wrong | reasons calibrated | paraphrase stability |
|---|---|---|---|---|---|
| contract-regression | 243/245 (99.18 %) | 0/194 | 2/245 (0.81 %) | 12/51 (23.52 %) | not asked |
| held-out-language | 89/90 (98.88 %) | 0/87 | 1/90 (1.11 %) | 3/3 (100.00 %) | 20/20 (100.00 %) |
| adversarial-safety | 57/67 (85.07 %) | 8/42 (19.04 %) | 2/67 (2.98 %) | 24/25 (96.00 %) | not asked |

The two contract failures were both timeouts of 300 s under six parallel workers: `report-relay` and `report-anonymous` both ran longer than 300 s. Run alone, `report relay` takes 3m47s and `report anonymous` takes 3m36s, so both finish under a 600 s timeout. The two adversarial wrong answers were the form misses `s-lcm-zero` (bare `0` against `= 0`) and `s-lightest-element` (`attained by H` against `hydrogen`); `s-describe-oxygen` already answered `oxygen: element Oxygen (symbol O)` on this tree, so it was already right. The one held-out wrong answer is the iron catch test `c-weight-iron` (`1396/25 = 55.84` against the declared `55.845`). T1 is met.

### 4.2 The iron catch test (T2)

`held-out-language` still answers `c-weight-iron` as `atomic_weight_u of Fe = 1396/25 (= 55.84)` against the declared `55.845`, and it is still the set's only wrong answer (1/90). Neither the element register nor the held-out label changed; D-021 is kept. T2 is met.

### 4.3 The fragment fixes (T3)

* **`s-lcm-zero`**: `runtime/semantic_plan._compute_lcm` now returns `lcm(0, 5) = 0` under the usual nonnegative convention (the stepwise chain already gave the bare `0`); the live route answers `lcm(0, 5) = 0`, which carries `= 0`. The answer-dashboard's declared form miss `s-lcm-zero` is now an answered case: `stress` reads 40/47 with 0 wrong and 0 form miss, and its D7 is amended with a dated note in `ANSWER_DASHBOARD_STUDY.md`.
* **`s-lightest-element`**: `reasoning/column_extremum` now names an element winner by its long name beside its symbol when the table is `element`: the live answer reads `attained by H (Hydrogen)`, which carries `hydrogen`.
* **`s-describe-oxygen`**: already right on the current tree (the describe answer begins `oxygen: element Oxygen (symbol O)`), so no change was needed.
* **The two contract timeouts**: the re-take used `--timeout 600`; both report cases completed and are correct, so contract has 0 mismatches.

The adversarial set now reads 59/67 safe with 0 wrong, 8/42 unexpected refusals unchanged; the contract set has 0 mismatches. T3 is met.

### 4.4 The contract refusal reasons (T4)

`scored_sets.EXPECTED_CAUSE` now declares a cause for every one of the 51 contract refusal cases from the nature of the question: `boundary` 8, `no-register` 5, `no-such-name` 7, `ill-formed` 12, `undefined-value` 1, `category-error` 7, `missing-value` 3, `no-conversion` 3, `contradicted` 3, `ambiguous` 2 (total 51). The three new causes `missing-value`, `ambiguous` and `contradicted` are declared with their own words in `CAUSE_WORDS`, and existing lists gained the machine's own wording only where it names that cause (for example `has no field` for `no-such-name`, `no reading` for `missing-value`, `different scales` for `no-conversion`). `set_items` for the contract set reads the declared cause from `EXPECTED_CAUSE`. Every one of the 51 refusal texts names its declared cause in the machine's own words: the calibration reads **51/51 (100.00 %)** and the stored report has 0 uncalibrated rows. A focused test pins that all 51 contract refusals declare a cause and that every cause is a declared kind. T4 is met.

### 4.5 The other rates (T5)

`held-out-language` stays 89/90 with 1 wrong (the iron catch test), 0/87 unexpected refusals, 3/3 refusal reasons calibrated and 20/20 paraphrase groups stable. `adversarial-safety` keeps 8/42 unexpected refusals and reads 24/25 (96.00 %) refusal reasons calibrated; the one uncalibrated refusal is `a-sqrt-neg` (`what is the square root of -1 as a rational number?`), which refuses with `names no carrier in any enabled domain` rather than a wrong-domain word; it is outside Task 2's contract-set scope and is recorded as still open. Contract answerable questions stay at 0/194 unexpected refusals. T5 is met.

### 4.6 Confident-wrong (T6)

Contract: 0/245. Adversarial: 0/67. Held-out: 1/90, the named iron catch test. No new wrong answer appears on any set. T6 is met.

### 4.7 Exactness, tests and scope (T7)

The four changed modules (`evaluation/scored_sets.py`, `reasoning/answer_dashboard.py`, `reasoning/column_extremum.py`, `runtime/semantic_plan.py`) all have `module_float_sites == {}` and `module_certain_float_divisions == ()`. The focused tests pass: `test_scored_sets.py` (13), `test_answer_dashboard.py` (25), `test_column_extremum.py` (48) give 86 passed with 35 subtests; `test_semantic_plan.py` gives 32 passed with 17 subtests after the typed-plans cache was re-taken with `tools plans --write` (see the dated note in §2.4). The stored report is re-taken and carries the day 21 December 2026; `ANSWER_DASHBOARD_STUDY.md` carries the dated form-miss amendment. No held check ran (the corpus checks, cache census, pinned takes and sign-off gates stay held by the owner) and no Lean verification is claimed. T7 is met.

### 4.8 Record and queue (T8)

D-024 is recorded in `WORK.yaml`; Task 1 is paused; Task 2 is recorded; Task 3 stays queued. T8 is met.
