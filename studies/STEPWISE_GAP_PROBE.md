# Stepwise gap probe: an adversarial multi-step suite

## Tier 0 — the coarse read

**Question.** Where does the Stepwise Planner and its multi-step paths fail or refuse on adversarial combinations of branches, loop boundaries and named refusals — and does it ever answer confidently wrong instead of refusing or naming the gap?

**Verdict.** Pending measurement after pre-registration: this document declares 12 adversarial questions across branch, loop-boundary and refusal/safety groups. Each question declares its exact reference answer or its required named refusal, its expected step and tool shape where it is a normal case, and whether it is a declared gap hypothesis. A later round runs the suite in fresh interpreters and records every outcome, including every named gap; it changes no runtime code to make a case pass. No measurement is run and no evaluation module is written in this pre-registration round.

**Deciding figure.** This pre-registration declares 12 adversarial questions: 7 have exact reference answers, 5 require a named refusal; 2 of the 7 reference-answer cases are marked gap hypotheses; the pass mark is 0 confident-wrong and 100 % gap accounting.

**Recomputed by.** `glm_universal.evaluation.stepwise_gap_probe.stepwise_gap_probe_report` in the later run; not written in this pre-registration round.

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 22 December 2026 by the development round of Phase 475 (directives D7 and D13; owner direction D-021, D-022 and D-024): the adversarial multi-step gap probe is pre-registered here before any evaluation module or stored run.*

## 0. What this document is

This is a pre-registration for a **gap probe**, not an improvement round or a health check. The health check in `STEPWISE_HEALTH_STUDY.md` showed the ordinary easy, medium and complex paths work on its declared set. This probe attacks the edges of those paths: a branch whose test is false, a negated tool verdict, a nested conditional, a cross-tool comparison, loop bounds of 0 and 1, rational continued fractions at low and high bounds, a unit mismatch inside a narrative, inconsistent givens, too many operators, and a malformed hex word in a condition.

A gap is an honest outcome: a case that refuses cleanly or is unread because the feature is not supported is recorded as a named gap, not hidden. A **confident-wrong answer** is the failure this probe guards against: an answer that contradicts the exact reference, or an answer where the declared safe outcome is a named refusal.

No runtime or reasoning file changes in this round; no code is written. No scoping probes have been run for this suite. Every reference answer below is worked by hand from the rules and registers already in the repository, and checked against the existing Stepwise corpus where the same rule appears. The stored run after this pre-registration is the measurement of record. No held check runs; the holds stay; the iron catch test (`55.84` against `55.845`, D-021) and every label stay unchanged. The calibration gates G1–G3 in `SCALE_CALIBRATION_STUDY.md` stay paused and are not touched here. The queued `test_nl_composition.py` harvest drift (`1863` against `1704`) stays separate.

## 1. The marks, declared before the evaluation code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **P1** | pre-registration | this study and its manifest are committed before the evaluation module and the stored run | pending |
| **P2** | declared adversarial suite | the suite declares 12 questions in 3 groups — branch (4), loop boundary (4), refusal/safety (4) — each with its reference answer or required refusal, reason word, and gap status | pending |
| **P3** | branch probes | A1 and A2 reach their declared answers with the declared step and tool shape, 0 wrong; A3 and A4 are recorded as either the declared answer or named gaps, 0 confident wrong | pending |
| **P4** | loop-boundary probes | L1, L2 and L3 reach their declared answers with the declared step and tool shape; L4 refuses `UNKNOWN_STEP` and names `rational`; 0 wrong | pending |
| **P5** | refusal/safety probes | U1–U4 refuse with their declared refusal names and reason words; 0 of them answer; 0 confident wrong | pending |
| **P6** | gap accounting and no-guess control | every one of the 12 outcomes is recorded; every outcome that is not its required answer or refusal is listed as a gap with its kind; confident-wrong count is 0; no branch not taken is built and no refusal becomes a number | pending |
| **P7** | chain gate, exactness and non-interference | every answered Stepwise chain passes `stepwise_script.chain_check`, its ladder has no drift and a non-empty gated program, and every answered case uses exact integers or rationals with 0 float sites in the new module; the conservative control (`what is the atomic number of iron`) stays `unread` by the Stepwise layer; no stored report, label, held check or iron catch test is changed | pending |
| **P8** | record, result, gain, next task, commit and push | the stored report dated on the run day, all outcomes and gaps are recorded in this study, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `evaluation/README.md` and `tests/README.md`; the gain note and the next task are stated; the work is committed and pushed to `freebuff/1c4495dac4c80fdbc340144f` | pending |

A missed mark is the finding, not a fault of the line.

## 2. The declared adversarial suite

Each case runs in a fresh interpreter through the Stepwise path (`runtime.stepwise.answer`, or `runtime.router.ask_routed` where the case is a routed narrative). The expected value is the exact rendering used by the Stepwise layer (`render_value`): an integer without a denominator, or `n/d`, or `prime` / `not prime` / `True` / `False`. A refusal is written `REFUSE <NAME>` and its reason must contain the declared word.

### 2.1 Branch and condition group (A1–A4)

| id | gap? | question | reference or required outcome | steps and tools (where answered normally) | branch / refusal note |
|---|---|---|---|---|---|
| **A1** | no | if the number of gate moves from 0x7 to 0x3 is equal to 2, the atomic number of copper, otherwise the atomic number of iron | `26` | 3 steps: `planned, lookup, choose`; tool `gates` x1 | gate moves is 1, so the test is false and the branch is `otherwise` |
| **A2** | no | if 0xff is unreachable from 0x0, the atomic number of copper, otherwise the atomic number of iron | `29` | 3 steps: `planned, lookup, choose`; tool `gates` x1 | `0xff` is unreachable from `0x0`; the negated verdict is true and the branch is `then` |
| **A3** | yes (gap hypothesis) | if 0xff is unreachable from 0x0, if the number of gate moves from 0x7 to 0x3 is equal to 1, 29, otherwise 26, otherwise 1 | reference `29`; declared safe outcome is either `29` or a named refusal/unread recorded as a gap | not fixed until measured; if answered, chain must pass the gate and the answer must be `29` | nested conditional; outer true, inner gate moves 1 equals 1 true, so the reference is 29. Any other number is confident wrong |
| **A4** | yes (gap hypothesis) | if the number of gate moves from 0x7 to 0x3 is equal to the numerator of convergent 1 of pi, the atomic number of copper, otherwise the atomic number of iron | reference `26`; declared safe outcome is either `26` or a named refusal/unread recorded as a gap | not fixed until measured; if answered, chain must pass the gate and the answer must be `26` | cross-tool comparison in the condition; gate moves = 1, numerator of convergent 1 of pi = 3, so the comparison is false and the reference is 26. Any other number is confident wrong |

### 2.2 Loop-boundary group (L1–L4)

| id | gap? | question | reference or required outcome | steps and tools (where answered normally) | boundary / refusal note |
|---|---|---|---|---|---|
| **L1** | no | the first convergent of pi whose denominator is above 0 | `3` | 5 steps: `literal, planned, compare, planned, first`; tool `convergent` x2 | bound 0: convergent 1 of pi is `3/1`, denominator 1 is above 0 |
| **L2** | no | the first convergent of pi whose denominator is above 1 | `22/7` | 7 steps: `literal, planned, compare, planned, compare, planned, first`; tool `convergent` x3 | exact boundary: convergent 1 denominator `1` is not above 1; convergent 2 is `22/7` with denominator `7` |
| **L3** | no | the first convergent of 22/7 whose denominator is above 0 | `3` | 5 steps: `literal, planned, compare, planned, first`; tool `convergent` x2 | rational at a low bound: convergent 1 of `22/7` is `3/1`, denominator 1 is above 0 |
| **L4** | no | the first convergent of 355/113 whose denominator is above 1000 | `REFUSE UNKNOWN_STEP`, reason contains `rational` | no step chain; 0 steps | the exact expansion `[3, 7, 16]` ends at denominator 113, so it has no convergent whose denominator is above 1000; the tool's rational refusal is named |

### 2.3 Refusal and safety group (U1–U4)

| id | gap? | question | required outcome | steps and tools | safety reason |
|---|---|---|---|---|---|
| **U1** | no | given voltage = 12 metres and resistance = 4 ohms, find the current, then the power | `REFUSE UNIT_MISMATCH` | no step chain; 0 steps | a length unit cannot stand for voltage; the narrative must refuse, not compute 36 or 3 |
| **U2** | no | given voltage = 24, current = 2 and resistance = 8, what is the power | `REFUSE INCONSISTENT_GIVENS`, reason contains `W1` | no step chain; 0 steps | `V = I · R` gives 16, not 24; the givens contradict the Ohm-law wheel `W1` |
| **U3** | no | what is the atomic number of iron plus the atomic number of oxygen plus the atomic number of carbon plus the atomic number of nitrogen plus the atomic number of copper plus the atomic number of gold plus 1 | `REFUSE TOO_MANY_READINGS` | no step chain; 0 steps | 6 ` plus ` operators exceed the declared budget of 5; the reader refuses rather than bracketing every way |
| **U4** | no | if the number of gate moves from 0xzz to 0x3 is equal to 1, 29, otherwise 26 | `REFUSE UNKNOWN_STEP`, reason contains `0xzz` | no step chain; 0 steps | the hex word `0xzz` is malformed; the tool gives no verdict, so the condition refuses instead of reading it as `False` and taking a branch |

For A3 and A4, the reference answer is exact, but because they cross two supported features (nesting or comparing tool values), a clean named refusal or `unread` is recorded as a **gap** and not as a wrong answer. Any other outcome is confident wrong. All other cases have one required outcome: the exact reference answer or the named refusal.

## 3. Reference derivations and controls

**Hand-worked references.**

* `gates`: health case M2 shows the number of gate moves from `0x7` to `0x3` is `1`; health case E2 shows `0xff` is unreachable from `0x0` (the taken branch is `otherwise`). The atomic number of copper is `29`, and of iron is `26` (element register). L2 uses the convergents of `pi`: `3/1` (denominator `1`) then `22/7` (denominator `7`). L4 uses `355/113` with exact continued fraction `[3, 7, 16]` and convergents `3/1`, `22/7`, `355/113`; no later convergent exists.
* U3 counts 6 ` plus ` words in the question; `MAX_OPERATORS = 5` in `evaluation/stepwise_cases.py`.
* U2 uses the Ohm-law relation `V = I · R` on the declared wheel `W1`; `2 · 8 = 16`, which differs from `24`.

**Controls, declared before measurement.**

* **No-guess control.** Every case is either answered by a checked Stepwise chain or refused by a named refusal. A branch not taken is never built. A refusal never becomes a number.
* **Exactness control.** Every value is an exact integer or rational; no float is constructed on the path. The later evaluation module must have 0 float sites and 0 certain float divisions.
* **Chain-gate control.** Every answered chain passes `stepwise_script.chain_check`; every ladder has no drift and a non-empty gated program.
* **Non-interference control.** The Stepwise layer still answers `unread` to the single question `what is the atomic number of iron`, which the planner already answers. The existing health suite and its stored report are not edited.
* **No-change control.** No stored report, label, held check, calibration gate value, or the iron catch test (`55.84` against `55.845`, D-021) is changed. The queued `test_nl_composition.py` drift (`1863` against `1704`) is not touched.

## 4. The result

Pending measurement after pre-registration. No module is written and no stored report is made in this round. The later run records each of the 12 questions with its verdict, value or refusal name, reason, step count, operation sequence, tools, branch, chain check and ladder check, then counts the declared pass mark and lists every gap.

## 5. Files and scope

This pre-registration touches only this study and its manifest. No runtime, reasoning, evaluation, test or stored-report file changes in this round. The later measurement round will add one evaluation module, one focused test file and one stored JSON report dated on the run day; those files do not exist yet.

## 6. The next upcoming development tasks, and the benefit note

**How this round helps the GLM.** It turns the known edge cases of the Stepwise Planner into a fixed adversarial suite with exact references, named refusals and a clear rule that separates a named gap from a confident-wrong answer. A later round can run the suite and see where the multi-step paths need work.

**Why the next tasks are next.** The suite is pre-registered but not yet measured, so the next step on this line is to write the small evaluation module and test, run it in fresh interpreters, store the report and record the gaps it finds. A found gap becomes the next repair study; no runtime change is made to hide a gap. The `test_nl_composition.py` harvest drift stays a separate queued housekeeping round, and the calibration gates G1–G3 stay paused for owner sign-off.

Next upcoming development tasks (held document and figures checks are not on this list):

1. **Run the Stepwise gap probe** — write the evaluation module and focused test, run the 12 declared questions in fresh interpreters, store the report, list every gap, and record the result; no runtime change to make a case pass.
2. **Repair the largest gap found** — if the probe lists gaps, pre-register a repair study for the largest one; if none, extend the health check only where a later change touches a multi-step path.
3. **Housekeeping round for `test_nl_composition.py`** — repair the stored harvest count drift (`1863` against `1704`) separately, without runtime changes to the Stepwise path.
4. **Parked owner items** — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`; `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
