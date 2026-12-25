# A guard read in the units of its decision

## Tier 0 — the coarse read

**Question.** Can a down-weighting of the supplied tier keep precision on the written test when the K3′ guard is read in the units of its decision — the units of the row the decision is made from — rather than in weighted counts or in whole-corpus units?

**Verdict.** All three declared readings hold. On the live written test every one of the three readings — `units_observe`, `units_winner` and `units_scaled` — has precision at least the whole-corpus policy's and coverage at least half of it. The winner-support reading (`units_winner`) is the best of the three: 55.53% precision at 9.98% coverage, 1.065 times the whole corpus's 52.13% at 10.76%, level with the confirmed reading (55.65% at 9.90%). The plain down-weighting still loses (51.58% at 12.82%). On today's corpus the five reference policies do not give the order the Phase 162 record did, because the corpus has grown to 6,400 documents and the held-out rule now deals folds by path digest. No stored measurement is written, no stored measurement or generated file is touched, and no held check or Lean claim is made.

**Deciding figure.** 5 of 5 marks G1-G5 met; control corpus 13 written and 20 supplied documents, 6 contexts, 8 readings (4 of 4 control checks hold, R1); live written test 24,394 sentences, 529,046 positions: `whole` 52.13% precision at 10.76% coverage, `excluded` 53.81% at 10.60%, `downweighted` 51.58% at 12.82%, `downweighted_unweighted` 52.70% at 11.14%, `confirmed` 55.65% at 9.90%, `units_observe` 52.79% at 10.62%, `units_winner` 55.53% at 9.98%, `units_scaled` 54.20% at 10.38%; 0 float sites; 4 tests pass in `test_guard_units.py`.

**Recomputed by.** `glm_universal.knowledge.guard_units.guard_units_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Created 18 December 2026 (Phase 356; the readings, the weighted row, the control corpus and the marks G1-G5 were declared in `knowledge/guard_units_tasks.py` before the code of the round).*

## 1. What is read and how

`SOURCE_TIERS_STUDY.md` §7.5 leaves one `source-tiers` item: a guard read in the units of its decision, so that a down-weighting can keep precision. Phase 162 declared the down-weighting of the supplied tier (written counts ×2, supplied counts ×1) under the K3′ guard, and its amendment T5′ re-read the down-weighted policy with its support counted unweighted; the recorded T5′ still lost to the whole corpus.

A two-token context row has `r` counts from the written tier and `s` counts from the supplied tier; the whole row is `w = r + s`, and the declared weighted row is `d = 2r + s`. The K3′ guard is `source_tiers._majority`: seen at least three times, a unique maximum, and the maximum more than half the row. Five **reference** readings are the policies of Phase 162: `whole`, `excluded`, `downweighted`, `downweighted_unweighted` (T5′) and `confirmed`. Three **new** readings read the guard in the units of its decision:

* **`units_observe`**: the guard is read on the whole row in observation units (K3′ on `w`); when it admits, the answer is the weighted row's unique maximum.
* **`units_winner`**: the answer is the weighted row's K3′ winner, and the winner itself must have been observed at least three times (`w[c] ≥ 3`).
* **`units_scaled`**: the answer is the weighted row's K3′ winner, and the weighted support must be at least `3 × 2 = 6` — the guard's threshold of three read in the units of the weighted row.

The three new readings and the five reference readings are scored on the same written test as `source_tiers.compute`: the training and held-out split by path digest (`knowledge/study.py`), the three slice models trained on the training documents with `with_window=False`, and the novel held-out written sentences. The reference readings reproduce `source_tiers.guarded_scores` exactly (tested). The scoring groups positions by context row and truth; that is exact and changes no count. The report is `knowledge/guard_units.py`; the declarations are `knowledge/guard_units_tasks.py`; the tests are `tests/test_guard_units.py`.

Nothing is written: the corpus is loaded once, the models are trained in memory, and no stored measurement or generated file is touched. The live read took 164 seconds.

## 2. The controls

`knowledge/guard_units_tasks.py` declares a control corpus of six two-token contexts: 13 written documents in `notes/` (tier `core`) and 20 supplied documents under `source_material/todo/` (tier `supplied`), one sentence per document. The declared count pairs `(r, s)` and the exact answer of each reading, or a refusal, were fixed before the code:

| context | `r` | `s` | `whole` | `excluded` | `downweighted` | `downweighted_unweighted` | `confirmed` | `units_observe` | `units_winner` | `units_scaled` |
|---|---|---|---|---|---|---|---|---|---|---|
| amber boat | sits 3, jumps 1 | jumps 3 | jumps | sits | sits | sits | jumps | sits | sits | sits |
| cedar door | sits 2 | — | — | — | sits | — | — | — | — | — |
| elm fig | sits 1 | sits 2 | sits | — | sits | sits | sits | sits | sits | — |
| gold hill | sits 3 | jumps 6 | jumps | sits | — | — | — | — | — | — |
| iron jug | sits 2 | sits 2, jumps 4 | — | — | sits | sits | — | — | sits | sits |
| kettle lamp | sits 1 | sits 1, jumps 2 | — | — | sits | sits | — | — | — | — |

All four control checks hold (`slices_ok`, `counts_ok`, `answers_ok`, `differs_ok`): the models give the declared counts exactly, every reading gives its declared answer or refusal, and every new reading differs from all five reference readings on at least one context.

## 3. The marks

| mark | what must hold | how it is read | outcome |
|---|---|---|---|
| **G1** | on the declared six-context control corpus each of the eight readings gives its declared answer, and each new reading differs from all five reference policies on at least one context | the four control checks of §2 | met |
| **G2** | on the written test of the live corpus the five reference policies and the three new readings are each read with answered positions, right positions, precision and coverage at the declared weighting | 24,394 sentences, 529,046 positions; each of the eight readings reports its four figures | met |
| **G3** | at least one new reading gives precision at least the whole-corpus policy's precision and coverage at least half the whole-corpus policy's coverage on the live written test | all three new readings hold (`units_observe`, `units_winner`, `units_scaled`) | met |
| **G4** | the guard readings are exact: every count is an exact integer, every rate is a Fraction, and the path has no float site | `model_float_sites == {}` and `certain_float_divisions == ()` on `guard_units.py` and `guard_units_tasks.py` | met |
| **G5** | the stored measurements are not retaken or changed, no held check runs, and no Lean claim is made | the stored states and bytes of `corpus_knowledge`, `source_tiers`, `confidence_curve`, `definition_grade` and the respeller table unchanged across the report | met |

All five marks hold: G1-G5 met.

### 3.1 The live corpus read (18 December 2026)

Read-only and live: the corpus held 6,400 documents at the read; the written test has 24,394 novel held-out sentences and 529,046 positions. Written counts are weighted ×2, supplied counts ×1.

| reading | answered | right | precision | coverage |
|---|---|---|---|---|
| `whole` | 56,941 | 29,685 | 52.13% | 10.76% |
| `excluded` | 56,071 | 30,170 | 53.81% | 10.60% |
| `downweighted` | 67,842 | 34,996 | 51.58% | 12.82% |
| `downweighted_unweighted` | 58,921 | 31,054 | 52.70% | 11.14% |
| `confirmed` | 52,386 | 29,151 | 55.65% | 9.90% |
| `units_observe` | 56,185 | 29,658 | 52.79% | 10.62% |
| `units_winner` | 52,817 | 29,327 | 55.53% | 9.98% |
| `units_scaled` | 54,925 | 29,771 | 54.20% | 10.38% |

All three new readings keep precision: `units_observe` 1.013 times the whole corpus's precision, `units_scaled` 1.040 times, `units_winner` 1.065 times, each at coverage at least half the whole corpus's 10.76%. The winner-support reading is the best of the three and is level with the confirmed reading (55.65% at 9.90%) while answering the down-weighted winner rather than admitting the whole corpus's answer. The plain down-weighting (`downweighted`) answers more positions and loses precision (51.58%), as the Phase 162 record found.

On today's corpus the reference order differs from the recorded table of `SOURCE_TIERS_STUDY.md` §7.3: the whole corpus is 52.13% (record 56.4%), the excluded tier 53.81% (record 54.5%, now above the whole corpus), and the unweighted-support reading 52.70% (record 55.4%). The corpus has grown from 2,268 to 6,400 documents and the held-out rule now deals folds by path digest (`HELDOUT_FOLDS_STUDY.md`), so the numbers are a fresh reading of today's corpus, not a reproduction of the record. Every figure of §3.1 comes from this round's report; no stored measurement was retaken.

## 4. Files and checks

* The declarations (readings, weighted row, control corpus, marks G1-G5): `src/glm_universal/knowledge/guard_units_tasks.py`.
* The report: `src/glm_universal/knowledge/guard_units.py`.
* Reused unchanged: `source_tiers._majority`, `source_tiers.SLICES`, `source_tiers.in_slice`, `study.heldout_split`, `study.distinct_sentences`, `model.train`, `model.load`, `tier_readers._stored_snapshot`, `reasoning.exactness`.
* The tests: `src/glm_universal/tests/test_guard_units.py` (4 tests).
* The item: `studies/SOURCE_TIERS_STUDY.md` §7.5.
* This study: `studies/GUARD_UNITS_STUDY.md` and `studies/GUARD_UNITS_STUDY.yaml`.

Focused checks: `pytest src/glm_universal/tests/test_guard_units.py src/glm_universal/tests/test_tier_readers.py src/glm_universal/tests/test_source_tiers.py src/glm_universal/tests/test_heldout_folds.py src/glm_universal/tests/test_define_data_rank.py src/glm_universal/tests/test_corpus_knowledge.py -q`, `study_manifest --check`, `brief --check`, `tools dates`, `git diff --check`. The held checks did not run: the owner's hold stands.

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Last altered 18 December 2026 (Phase 356).*
