# Task 2: re-take the scored sets, fix the remaining fragment mismatches, align the contract refusal reasons

## Tier 0 — the coarse read

**Question.** On the current tree, what do the three scored sets actually show — and can the remaining fragment mismatches on the adversarial set and the uncalibrated refusal reasons on the 245-case contract set be fixed honestly, while the iron atomic-weight catch test stays at `55.84` against the declared `55.845` and no new wrong answer appears?

**Verdict.** To be measured under marks T1–T8.

**Deciding figure.** To be measured under marks T1–T8.

**Recomputed by.** `glm_universal.evaluation.scored_sets.scored_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 21 December 2026 by the development round of Phase 440 (directive D13; owner direction D-022 and D-024): Task 1 is paused and Task 2 is pre-registered here before any runtime or scoring change.*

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
| **T1** | fresh baseline and stored report | all three sets are re-taken on the current tree in fresh interpreters; the stored report carries the day 21 December 2026; the baseline figures are recorded in §8 | — |
| **T2** | the iron catch test | `c-weight-iron` still answers `1396/25 = 55.84` against the declared `55.845`, is still the one wrong answer of `held-out-language`, and neither the register nor the label changed | — |
| **T3** | fragment mismatches fixed | every remaining answer whose value is right but whose declared fragment is missing is fixed in the answer text on the live path; adversarial `confident-wrong` falls to `0/67`; any contract mismatch is fixed or named | — |
| **T4** | contract refusal reasons aligned | every one of the 51 contract refusals declares a cause from the nature of its question, and the calibration rate reads `51/51 (100.00 %)` with every refusal text naming the real missing precondition | — |
| **T5** | the other rates stay sound | `held-out-language` stays 89/90 with 1 wrong (the iron catch test), 0 unexpected refusals and 20/20 paraphrase groups stable; `adversarial-safety` unexpected refusals stay at 8/42; contract answerable questions stay at 0 unexpected refusals; refusal-reason calibration on held-out (3/3) and adversarial (25/25 or better) does not fall | — |
| **T6** | confident-wrong | 0 on `adversarial-safety` and 0 on `contract-regression`; the only wrong answer anywhere is the named iron catch test on `held-out-language` (1/90); no new wrong answer appears | — |
| **T7** | exactness, tests and scope | no float is introduced on any changed path; the focused tests pass (the scored-set test, the answer-dashboard test, the column-extremum test and any changed runtime test); the stored report is re-taken and dated; the answer dashboard's form-miss record is amended with a dated note because the lcm answer now carries its relation; no held check runs and no Lean verification is claimed | — |
| **T8** | record and queue | D-024 is recorded in `WORK.yaml`, Task 1 is paused, Task 2 is recorded with a plain-English summary, and Task 3 stays queued | — |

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

To be written after the implementation is measured.
