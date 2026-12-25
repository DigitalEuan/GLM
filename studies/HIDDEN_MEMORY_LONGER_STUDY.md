# hidden memory — the longer walk clears the floor at WALK = 6, the second-order register does not

## Tier 0 — the coarse read

**Question.** Does a longer walk (`WALK = 5` or `WALK = 6`) or a second-order register (the last two transitions, 14 bits) clear the declared floor `MIN_GAIN = 1/100` on the hidden-memory benchmark, with the same build/held-out split, exact tables, Markov control and oracle?

**Verdict.** **The longer walk clears the floor at `WALK = 6`, while `WALK = 5` and the 14-bit second-order register at `WALK = 4` do not.** At `WALK = 6` the 7-bit register gains `10637/589824` = 0.01803 against the declared floor `1/100`, with control gain 0, oracle 1 and it beats the history buffer (`42749/147456` against `15947/73728`); the bar is met. At `WALK = 5` the gain is `691/122880` = 0.00562, under the floor. The 14-bit second-order register at `WALK = 4` loses `383/49152` = 0.00779. The `WALK = 4` baseline reproduces the published figures exactly. The item now helps: a longer walk is a real memory advantage on this benchmark, and a second-order register does not clear the floor.

**Deciding figure.** At `WALK = 6` the 7-bit register gains `10637/589824` against the floor `1/100`, control gain 0, oracle 1 and history `15947/73728` beaten by `42749/147456`; `WALK = 5` gains `691/122880` under the floor; the 14-bit second-order register at `WALK = 4` gains `-383/49152`; the `WALK = 4` baseline matches all 7 published figures.

**Recomputed by.** `glm_universal.reasoning.hidden_memory_longer.report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 20 December 2026 by the intake round of Phase 414 (directives D13 and D22): the pre-registration of the open benchmark question left by `hidden_memory` in `HIDDEN_MEMORY_STUDY.md` §8 and §9, written before any module of this round exists.*

## 0. What this document is

A **pre-registration** for one follow-up study on the supplied item `hidden_memory`. The item is at *tested* in `source_material/INTAKE.yaml`; its earlier study `HIDDEN_MEMORY_STUDY.md` verified the benchmark, measured the three first-order registers at `WALK = 4`, and left one exact question open: whether a longer walk or a second-order register clears the declared floor. The item is still in `source_material/ToDo/hidden_memory/` because its owed Lean file and the owner's build remain outstanding.

This round takes the open benchmark question. It does not touch the Lean obligation and does not claim Lean verification.

## 1. What the item offers, and what is taken

The item is one text file, a directive for a hidden-memory benchmark. The tree already holds the exact benchmark `reasoning/hidden_memory.py`: 768 hidden-family rules on a visible state `X` (3 bits), hidden state `Y` (2 bits) and action `a` (one bit); 672 build rules and 96 held-out rules; a Markov control; and four table systems (no memory, a memory register, a history buffer of the last three `(X, a)` pairs, and an oracle given `Y`).

The earlier measurement at `WALK = 4` gave no register a gain at or above `MIN_GAIN = 1/100`: the 7-bit register holding the last `(X, a, X')` transition gained `235/49152`, the 3-bit register gained 0 and the 2-bit register lost `1/12288`. The earlier study left open whether a longer walk or a second-order register clears the floor. This round measures both, using the same rule split, scoring rule and floor.

**What is taken this round:**

* the exact baseline at `WALK = 4` for the 7-bit register as a cross-check;
* the 7-bit register on the longer walks `WALK = 5` and `WALK = 6`;
* a second-order register at `WALK = 4` that keeps the last two transitions, 14 bits, in the same protocol;
* the four comparison systems and the Markov control for each, with every figure an exact fraction.

**Left open:** the owed Lean file and the owner's build; the Information Machine's goal-completion environments and any energy, heat or work reading (the earlier study already left these open).

## 2. The questions

* **Q1.** Does the exact `WALK = 4` check reproduce the earlier figures for no memory, the 7-bit register, the history buffer and the oracle?
* **Q2.** What are the exact hidden-family and Markov-control figures at `WALK = 5` and `WALK = 6`, and does either longer walk clear `1/100`?
* **Q3.** What are the exact figures for the 14-bit second-order register at `WALK = 4`, and does it clear `1/100`?
* **Q4.** For each measurement, does memory stay at or below the floor, keep the Markov control at zero gain, stay below or match the history buffer, and keep the oracle exact?
* **Q5.** Can the new exact result be reached by a tool, English routes and focused tests without a held check, a Lean build or a change to the old 13 December frame?

## 3. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **J1** | the longer walk protocol | `WALK = 5` and `WALK = 6` are measured with the 672 build and 96 held-out rules, every action sequence, the four systems and the Markov control; prediction counts are `491520` and `1179648`; every figure is an exact fraction; the oracle is exact and the control memory equals control no-memory | met |
| **J2** | the second-order register protocol | at `WALK = 4`, a 14-bit register holding the last two transitions is measured in the same protocol over `196608` predictions; its figures are exact fractions; the oracle is exact and the control has zero memory gain | met |
| **J3** | the baseline cross-check | the new routine at `WALK = 4` with the 7-bit register reproduces the earlier figures: hidden no-memory `4319/16384`, memory `1649/6144`, gain `235/49152`, history `623/3072`, oracle `1`; control memory and no-memory `1` | met |
| **J4** | a longer walk clears the floor | at least one of `WALK = 5` or `WALK = 6` has a 7-bit-register hidden gain at least `1/100`; missed otherwise | met |
| **J5** | the second-order register clears the floor | the 14-bit last-two-transitions register at `WALK = 4` has a hidden gain at least `1/100`; missed otherwise | missed |
| **J6** | the comparison reported | for every measured walk and register the hidden gain, control figures, history comparison, oracle and conditions are reported exactly; a pass is read with its floor, its control and its history baseline, not alone | met |
| **J7** | reachability and exactness | `reasoning/hidden_memory_longer.py`, `tool hidden memory longer` with three English routes and `tools hidden-memory-longer` answer with the marks first and exact fractions; the module has no float site; 10 focused tests pass; the old 13 December frame's eight declared questions stay unchanged | met |
| **J8** | integrity and record | the supplied item bytes are unchanged, no held check ran, no Lean file was written and no Lean verification is claimed; `INTAKE.yaml`, `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md` and the tests README record the result; the item stays at *tested* and the disposition follows the evidence | met |

A missed mark is the finding, not a fault of the line. J4 or J5 may miss; the report states the measured fractions either way.

## 4. Controls

* **Baseline cross-check.** The new routine must reproduce the published `WALK = 4` 7-bit figures exactly, including the gain `235/49152` and the control at 1 for both table systems.
* **Markov control.** Each measurement builds its own control tables. The control memory and no-memory figures must be equal; a control gain is a false detection.
* **Oracle.** The table given the visible and hidden states must score `1` on the hidden family and the control.
* **History baseline.** The history buffer of the last three `(X, a)` pairs is measured in the same protocol. A memory gain below the floor or below the history buffer is reported as such; the benchmark does not call memory a GLM-specific advantage without beating that baseline.
* **Tie rule.** The table predicts the most frequent outcome, lowest state on a tie, as the earlier measurement declared.
* **Perturbations.** Three inputs are refused: an unknown register name, a walk outside the declared set, and a rule count or split that does not match the 768-rule benchmark.

## 5. Lean obligations

No Lean file is written this round. The existing `hidden_memory` item still owes its Lean file and the owner's build; this follow-up claims no Lean verification and uses exact finite arithmetic checked by execution.

## 6. What this round does not do

* It does not run `lake build`, a held check, the cache census, a pinned take or a sign-off gate; it does not retake or change a stored measurement.
* It does not edit, rename or date anything under `source_material/ToDo/hidden_memory/`, and creates no `__pycache__` there.
* It does not import supplied Python modules from `source_material/`; it uses the package's own `reasoning/hidden_memory.py`.
* It does not claim a physical friction, heat, work or energy reading, and does not claim the Information Machine or goal-completion environments.
* It does not change the old eight declared questions or their 13 December frame; the new tool carries the follow-up figures.

## 7. Files

* `source_material/ToDo/hidden_memory/hidden_memory_information_machine_1.txt` — the supplied item, read only (bytes unchanged).
* `studies/HIDDEN_MEMORY_LONGER_STUDY.md` — this study; `studies/HIDDEN_MEMORY_LONGER_STUDY.yaml` — its manifest.
* `studies/HIDDEN_MEMORY_STUDY.md` — the earlier study whose open question this round answers.
* `src/glm_universal/reasoning/hidden_memory.py` — the existing exact benchmark and `WALK = 4` measurement.
* `src/glm_universal/evaluation/hidden_memory_heldout.py` — the old eight-question set, left unchanged.
* `src/glm_universal/reasoning/hidden_memory_longer.py` — the new exact longer-walk and second-order measurement and report.
* `src/glm_universal/constants.py`, `src/glm_universal/runtime/toolbox.py`, `src/glm_universal/tools.py` — the tool and its English routes.
* `src/glm_universal/tests/test_hidden_memory_longer.py` — the focused tests.
* `source_material/INTAKE.yaml`, `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md`, `src/glm_universal/tests/README.md` — the record.

## 8. The result

### 8.1 The baseline cross-check

The fast flat-table routine at `WALK = 4` with the 7-bit register matches all seven published figures exactly: hidden no-memory `4319/16384`, memory `1649/6144`, history `623/3072`, oracle `1`, control no-memory and memory `1`, gain `235/49152`. Mark J3 is met.

### 8.2 The longer walks

All figures are exact fractions over `96 × 8 × 4 × 2^W × W` predictions. The table predicts the most frequent outcome, lowest state on a tie; every control uses its own tables.

| walk | predictions | hidden no memory | hidden 7-bit memory | hidden history | gain | floor 1/100 | bar met |
|---|---|---|---|---|---|---|---|
| 4 | 196608 | `4319/16384` | `1649/6144` | `623/3072` | `235/49152` | not met | false |
| 5 | 491520 | `2059/7680` | `6727/24576` | `4293/20480` | `691/122880` | not met | false |
| 6 | 1179648 | `53453/196608` | `42749/147456` | `15947/73728` | **`10637/589824`** | **met** | **true** |

The oracle is `1` on the hidden family and the control in all three rows. The control memory and no-memory figures are `1` in all three rows; the control history figures are `25/32`, `33/40` and `41/48`. The control gain is 0 in every row. At `WALK = 6` all three conditions hold: the hidden gain is positive, the Markov control has no gain, and the 7-bit memory beats the history buffer (`42749/147456` against `15947/73728`). The hidden gain rises from `235/49152` at `WALK = 4` to `691/122880` at `WALK = 5` to `10637/589824` at `WALK = 6`; only the last clears the floor. Marks J1 and J4 are met.

### 8.3 The second-order register

At `WALK = 4` the 14-bit register holding the last two transitions scores `196608` predictions. Its hidden figures are no-memory `4319/16384`, memory `6287/24576`, history `623/3072`, oracle `1`; the control is `1`, `1`, `25/32`, `1`. Its gain is **`-383/49152`** = −0.00779, under the floor `1/100`, and its bar is not met because the hidden gain is negative. The control gain is 0. Mark J2 is met; mark J5 is missed, and that miss is the finding: the second-order register does not clear the floor and loses prediction on the hidden family.

### 8.4 What works and what remains open

The longer walk works at `WALK = 6`: the memory benefit is real on the benchmark, it meets the declared floor and it beats the history buffer, with a zero-gain control and an exact oracle. The result is limited to the declared walks `WALK = 5` and `WALK = 6`; no claim is made for longer walks, and the second-order register was measured only at `WALK = 4` as declared. The supplied note's limits stay: no physical friction, heat, work or energy reading is claimed, and the Information Machine and goal-completion environments remain untaken. The item now helps, but it stays at *tested* because its owed Lean file and the owner's build remain outstanding.

### 8.5 Delivery, checks and boundaries

`reasoning/hidden_memory_longer.py` declares marks J1–J6 before the figures, returns JSON-serialisable exact data with no float site, and matches the published baseline. `tool hidden memory longer` answers the English routes `show the hidden memory longer`, `does a longer walk clear the hidden memory floor` and `does a second-order register clear the hidden memory floor`; all three reach the toolbox through `.venv/bin/python src/GLM.py -q` with exit 0. `tools hidden-memory-longer` and its `--json` form exit 0 and print the marks first. The module reports 5 of 6 marks met, missing J5; the study reports 7 of 8 marks met, missing J5. `tests/test_hidden_memory_longer.py` has 10 tests and passed in 15.13 s. The supplied item is unchanged (12,341 bytes, SHA-256 `cc1e0598…311486`). The old 13 December frame and its eight declared questions are unchanged. No held check ran; no stored measurement was retaken; no Lean file was written and no Lean verification is claimed.
