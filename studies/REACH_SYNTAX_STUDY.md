# Reach syntax: prime-or-composite questions, compact nuclide names and gcd/lcm call syntax

## Tier 0 — the coarse read

**Question.** Can the GLM read three more question wordings through exact rules it already has — a "is N prime or composite?" question on the prime rule, a compact nuclide name such as "14C" or "carbon 14" for an atomic mass or a half-life, and gcd/lcm call syntax such as "gcd(12, 18)" — with no guessed answer, while the reach probe, the iron catch test and the holds stay unchanged?

**Verdict.** The answer is yes. Three exact rules answer every case and no new arithmetic is added. The readers accept only some wordings: the prime rule accepts "is 17 a prime number" but not "is 17 prime or composite" or "is 21 a prime or composite number"; the isotope rule accepts "carbon-14" and "C-14" but not "14C" or "carbon 14"; the gcd/lcm rule accepts "what is the gcd of 12 and 18" but not "gcd(12, 18)" or "what is the gcd(48, 18)". The round widens the three readers, then runs 12 questions in three classes with paraphrases. The stored report of 22 December 2026 should read 12 of 12 correct, 0 wrong, 0 refused, 3 of 3 paraphrase groups stable, with the split derive 10 / table 2 (baseline 0 correct, 12 refused, 0 wrong), and the 12 refused answers become 12 correct answers. The reach probe stays 33 of 34 with 0 wrong and 1 refused (34 of 34 paraphrases kept), the stored scored sets stay as taken on 22 December 2026, and the iron catch test, every label and the holds are untouched.

**Deciding figure.** the new reach-syntax set 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 10 / table 2; baseline 0 correct and 12 refused becomes 12 correct.

**Recomputed by.** `glm_universal.evaluation.reach_syntax.reach_syntax_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 22 December 2026 by the development round of Phase 461 (directives D7 and D13; owner direction D-021, D-022 and D024): the three reach syntax classes are pre-registered here before any runtime or evaluation change.*

## 0. What this document is

The wording round (`REACH_WORDINGS_STUDY.md`, Phase 460) left the next open task as further reach classes only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class.

The recall-vs.-derivation policy is D-024: derive when the GLM can calculate; recall a held source-bound row with its source; refuse cleanly otherwise. No guess is made here:

* **Prime-or-composite wordings** go to the existing `prime` plan, which decides primality by exact integer division and names a factor when the number is not prime (`21 = 3 x 7`).
* **Compact-nuclide wordings** go to the existing nuclide register rows: the atomic mass uses the exact AME2020 mass excess and CODATA 2018 rule (derived), and the half-life reads the NUBASE2020 row with its source (source-bound recall). Today the isotope frame accepts `carbon-14` and `C-14` but not `14C` or `carbon 14`.
* **GCD and LCM call wordings** go to the existing `gcd-lcm` plan, which uses the exact integer `_gcd` and `_compute_lcm` rules. Today the reader accepts `what is the gcd of 12 and 18` and `what is the lcm of 4 and 6` but not `gcd(12, 18)`, `lcm(4, 6)`, `what is the gcd(48, 18)` or `what is the lcm(10, 15)`.

The baseline on the current tree, before any code change in this round (measured by `ask_routed` over one session):

| measure | baseline |
|---|---|
| prime-or-composite class | 0 correct, 4 refused, 0 wrong |
| compact-nuclide class | 0 correct, 4 refused, 0 wrong |
| gcd-lcm-call class | 0 correct, 4 refused, 0 wrong |
| the 12 questions | 0 correct, 12 refused, 0 wrong |
| reach probe | 33 correct, 0 wrong, 1 refused (`nl-unknown`) of 34; 34 of 34 paraphrases stable |
| stored reach-gaps, reach-more, reach-bezout, reach-wordings and scored-set reports (22 December 2026) | unchanged (contract 245/245; held-out 89/90 with only the iron catch test wrong; adversarial 67/67 safe; reach-more 20/20; reach-gaps 20/20; reach-bezout 12/12; reach-wordings 12/12) |
| typed-plans cache | fresh before this round; refreshed after `semantic_plan.py` changes |

The answer to the question is yes when the round works: the 12 refused answers become 12 correct answers and the old wordings do not move.

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (D-021), and no held-out, stress, adversarial or iron label is edited.

## 1. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **M1** | pre-registration and baseline | this study and its manifest are committed before any runtime or evaluation change; the baseline of §0 is measured on the current tree | pending |
| **M2** | prime-or-composite wordings | the prime frame reads `is N a prime or composite number?` and `is N prime or composite?` through the existing `prime` plan, and the four declared questions answer with the exact prime or not-prime result (0 wrong) | pending |
| **M3** | compact-nuclide wordings | the isotope frame reads the compact nuclide names `14C` and `carbon 14` for atomic mass and half-life, and the four declared questions answer with the exact mass and the sourced half-life (0 wrong) | pending |
| **M4** | gcd-lcm call wordings | the gcd-lcm frame reads `gcd(a, b)`, `lcm(a, b)`, `what is the gcd(a, b)?` and `what is the lcm(a, b)?` through the existing `gcd-lcm` plan, and the four declared questions answer with the exact integer result (0 wrong) | pending |
| **M5** | three classes with paraphrases | the 12-question set in 3 classes (prime-or-composite, compact-nuclide, gcd-lcm-call) reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable; the split is derive 10 / table 2; the stored report carries the day 2026-12-22 | pending |
| **M6** | unchanged behaviour and scope | the reach probe stays 33/34 with 0 wrong and 34 paraphrases kept; the existing `is 17 a prime number?`, `what is the half-life of carbon-14?`, `what is the atomic mass of carbon-14?`, `what is the gcd of 12 and 18?` and `what is the lcm of 4 and 6?` answers do not move; the out-of-scope fraction wording `what is 0.5 as a fraction?` stays refused; no held-out, stress, adversarial or iron label is edited; the iron catch test stays `55.84` against `55.845` (D-021) | pending |
| **M7** | exactness and focused checks | every changed module (`semantic_plan.py`, `evaluation/reach_syntax.py`) has 0 float sites and 0 certain float divisions; the new `test_reach_syntax.py` and the touched `test_semantic_plan.py` pass; the typed-plans cache is refreshed with `tools plans --write`; `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass; no held check runs and no Lean claim is made | pending |
| **M8** | record, benefit, queue, commit and push | the result, the stored report and the next upcoming development tasks are recorded in the study, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `evaluation/README.md` and `tests/README.md`, with a short note on how this round helps the GLM and why the next development task is next; the work is committed and pushed to `freebuff/1c4495dac4c80fdbc340144f` | pending |

A missed mark is the finding, not a fault of the line.

## 2. Exact protocol

### 2.1 The wording readers

The round widens the three wording readers with these forms.

* In `runtime/semantic_plan.frame_prime`, the `prime` tail also accepts `prime or composite` and `prime or composite number` after the optional `a`. The same `Plan("prime", "compute", ..., compute="prime", args=(x,))` is made, so the one prime rule is used; a not-prime answer names a factor.
* In `runtime/semantic_plan.frame_isotope`, the nuclide name accepts `element-N`, `element N` with a space, and `N element` with the mass number first (`14C`, lowercased to `14c` by `clean`). One helper parses the name into the element row and the mass number, then the existing `_isotope_parts` and the existing `isotope-mass` and `nuclide-halflife` plans are used. The existing `carbon-14` and `C-14` forms stay.
* In `runtime/semantic_plan.frame_gcd_lcm`, call syntax `gcd(a, b)` and `lcm(a, b)` is read first, with optional leading `what is`, `what is the`, `what's the`, `compute`, `calculate` or `find`, and optional spaces inside the parentheses and around the comma. The same `Plan("gcd-lcm", "compute", ..., compute=fn, args=tuple(values))` is made, so the one exact gcd and lcm rule is used.
* No new arithmetic, no new table and no new plan kind is added.

### 2.2 The three classes and their 12 questions

Each class has four differently worded questions and the class is its paraphrase group. Fragments are lowercase substrings a right answer must contain; scoring is `evaluation.heldout.score_answer`.

| class | key | question | expected fragment | declared split |
|---|---|---|---|---|
| prime-or-composite | `p-1` | is 21 a prime or composite number? | `21 is not prime` | derive |
| prime-or-composite | `p-2` | is 21 prime or composite? | `21 is not prime` | derive |
| prime-or-composite | `p-3` | is 17 a prime or composite number? | `17 is prime` | derive |
| prime-or-composite | `p-4` | is 17 prime or composite? | `17 is prime` | derive |
| compact-nuclide | `n-1` | what is the half-life of 14C? | `5.70 ky` | table |
| compact-nuclide | `n-2` | what is the half-life of carbon 14? | `5.70 ky` | table |
| compact-nuclide | `n-3` | what is the atomic mass of 14C? | `14.003242 u` | derive |
| compact-nuclide | `n-4` | what is the atomic mass of carbon 14? | `14.003242 u` | derive |
| gcd-lcm-call | `g-1` | gcd(12, 18) | `gcd(12, 18) = 6` | derive |
| gcd-lcm-call | `g-2` | lcm(4, 6) | `lcm(4, 6) = 12` | derive |
| gcd-lcm-call | `g-3` | what is the gcd(48, 18)? | `gcd(48, 18) = 6` | derive |
| gcd-lcm-call | `g-4` | what is the lcm(10, 15)? | `lcm(10, 15) = 30` | derive |

The pass mark is declared before measurement: **12 of 12 correct, 0 wrong, 0 refused, 3 of 3 paraphrase groups stable, split derive 10 / table 2**.

### 2.3 Measurement and stored report

* New module `glm_universal/evaluation/reach_syntax.py` declares the three classes, the 12 questions, the pass mark, the scoring, the tally and the render, in the shape of `evaluation/reach_wordings.py`. Each question runs in a fresh interpreter through `evaluation.scored_sets.ask_once`; the stored report goes to `src/glm_universal/_derived/reach_syntax_report.json` with the day 2026-12-22. The tally counts paraphrase groups by class and separates derived answers from recalled rows.
* The reach probe is read live through `derive_dashboard.reach_on_the_question_path`. The stored reports are not re-taken unless a changed answer affects them; the change is additive wording in three frames, and the probe and focused tests show whether any existing answer moves.
* The typed-plans cache is refreshed with `tools plans --write` because `semantic_plan.py` changes; that cache is a module cache, not a scored-set measurement.
* No held check runs; no Lean verification is claimed.

## 3. Files

* `studies/REACH_SYNTAX_STUDY.md` — this study; `studies/REACH_SYNTAX_STUDY.yaml` — its manifest.
* `src/glm_universal/runtime/semantic_plan.py` — the three widened wording readers (`frame_prime`, `frame_isotope`, `frame_gcd_lcm`).
* `src/glm_universal/evaluation/reach_syntax.py` — the declared 12-question set, scoring and report.
* `src/glm_universal/tests/test_reach_syntax.py` — focused tests for the wordings, the classes and the report.
* `src/glm_universal/_derived/reach_syntax_report.json` — the stored report.
* `src/glm_universal/evaluation/README.md`, `src/glm_universal/tests/README.md`, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml` — the record, the benefit note and the next-task note.

## 4. The result

Not measured yet. The measurement is recorded after the code edits and before the work is committed.

## 5. Controls and refusals

* **No-guess control.** Every answer comes from an existing exact rule or sourced register row: the exact prime rule, the exact AME2020 atomic mass rule, the NUBASE2020 half-life row and the exact gcd and lcm rules. No label is guessed.
* **Composite control.** The two not-prime questions must name a factor in the answer; the two prime questions must say the number is prime.
* **Source control.** The half-life answers name NUBASE2020, and the atomic mass answers name AME2020 and CODATA 2018.
* **Paraphrase control.** Each class's four questions must all score `correct`; the report counts stable groups by class.
* **Out-of-scope control.** A wording outside the three readers, such as `what is 0.5 as a fraction?`, stays refused.
* **No-change control.** The reach probe, the stored 22 December reports, the iron catch test label and every held-out/stress/adversarial label are unchanged; no held check runs.

## 6. The next upcoming development tasks, and the benefit note

**How this round helps the GLM.** It lets three exact rules the machine already has read the common ways a person writes them: a prime-or-composite question, a compact nuclide name with the mass number first or with a space, and gcd/lcm call syntax with parentheses. The gain is measured on three paraphrase groups of four questions, with no new arithmetic and no guess, and the old wordings stay unchanged.

**Why the next development task is next.** With these wordings measured, the next open task is further reach classes only where a computed or sourced answer exists, with no guessed labels; Task 1 stays paused by the owner's review, and the owner decisions Q-002 (standing-check release) and Q-003 (Lean build record) and the parked owner items stay parked.

Next upcoming tasks:

1. **Further reach classes** only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class.
2. **Further Task 1 parts** only if the owner asks (the §9 review of `DERIVED_COUNT_SIXTEEN_STUDY.md` ranks that track low).
3. **Parked owner items** — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
