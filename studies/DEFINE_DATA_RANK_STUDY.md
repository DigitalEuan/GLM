# A stored measurement is not a definition source (`define`'s data-file rule)

## Tier 0 — the coarse read

**Question.** Should a stored measurement (JSON or CSV) be a definition source in `define`, or does `define` skip its sentences while keeping the other answers and the stored measurements untouched?

**Verdict.** No: a stored measurement is a report of an earlier answer, not a definition source. `define` skips candidates whose source is `data file` under both rankings, while `source_of` and `SOURCES` keep the `data file` label for the other readings. The three small exact controls hold: a data-file sentence with higher context support is excluded and the written sentence answers in its place, a term defined only in a stored data file refuses `no sentence defines it`, and an old answer that does not rest on a data file keeps its address and text. On a read-only live corpus read, 50 of 60 bold terms answer before and after, 48 addresses and texts are identical, and the two answers that rested on a data file are changed: `deciding figure` now answers from `studies/INTEGER_WHEEL_STUDY.md#p45.s0` and `refused` from `src/lean/RequestProject/GLM/Admission.lean#p0.s1`. The stored measurements are not retaken or changed.

**Deciding figure.** 5 of 5 marks D1-D5 met; three controls hold (EXCLUDED, DATA_FILE_ONLY, OLD_KEPT); live bold-term read: 50 of 60 answered before and after, 12 terms had data-file candidates, 0 answers from a data file after, 2 top answers changed, 48 unchanged; 0 float sites; 5 tests pass in `test_define_data_rank.py`.

**Recomputed by.** `glm_universal.knowledge.define_data_rank.data_rank_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 18 December 2026 (Phase 353; the rule, the three small exact controls and the marks D1-D5 were declared in `knowledge/define_data_rank_tasks.py` before the code of the round).*

## 1. The rule and why

`SOURCE_TIERS_STUDY.md` §7.4 records that `define` answered 45 of 60 bold terms at Phase 162, 4 of them from supplied sentences because the written rival was a stored measurement quoting an earlier answer. §7.5 asks whether a stored measurement should be a definition source at all.

A live read of the corpus on 18 December 2026 (read-only, no measurement written) answers the question:

* 50 of 60 bold terms answered; 12 had at least one `data file` candidate sentence.
* Two top answers rested on a data file: `deciding figure` from `src/glm_universal/reasoning/_data/yaml_grammar_study.json#p0.s0` (`deciding figure: yaml record (yaml:scalar-path): 15 of 15 questions answered right ...`), and `refused` from `src/glm_universal/_derived/scored_sets_report.json#p1.s0` (`refused: UNKNOWN_STEP: the planner does not answer ...`). Both quote a measurement or a failed attempt; neither defines the English word.

So a stored measurement is a report of an earlier answer, not a definition source. The rule carried in `knowledge/answer.py` is:

* `NON_DEFINITION_SOURCES` is `("data file",)` (one definition, D21).
* `_candidates` skips a sentence whose `source_of` label is in it. `source_of` and `SOURCES` keep the classification for `spread` and the other readings, so a JSON or CSV sentence is still called `data file`.
* Old answers whose top does not rest on a data file stay identical. A term whose only definition is a stored measurement now refuses with `no sentence defines it`.
* Both rankings (context and pattern) apply the same skip because both read `_candidates`.

## 2. The controls

`knowledge/define_data_rank_tasks.py` declares one small synthetic corpus: seven written paragraphs in `notes/glossary.md` and three JSON prose strings in `src/glm_universal/_data/measurement.json`.

| control | what it fixes | before the rule | after the rule |
|---|---|---|---|
| **EXCLUDED** | term `sprocket`: the data-file sentence holds 4 of the term's context words, the written sentence 1 | `src/glm_universal/_data/measurement.json#p0.s0` (`data file`, support 4) | `notes/glossary.md#p4.s0` (`state document`, support 1, `Sprocket is a gear.`) |
| **DATA_FILE_ONLY** | term `gauge`: defined only in the JSON data file | `src/glm_universal/_data/measurement.json#p1.s0` (`data file`) | refuses with `no sentence defines it` |
| **OLD_KEPT** | term `cog`: written answer `notes/glossary.md#p5.s0`, with a data-file candidate `src/glm_universal/_data/measurement.json#p2.s0` present | `notes/glossary.md#p5.s0` (`Cog is a toothed wheel.`) | same address and text |

## 3. The marks

| mark | what must hold | how it is read |
|---|---|---|
| **D1** | `source_of` still names a JSON or CSV sentence `data file`, and `define` returns no answer whose source is a data file under either ranking | `SOURCES`, `source_of` on both control documents, and every control answer under both rankings |
| **D2** | a data-file sentence with higher context support is excluded, and the written sentence answers in its place | the `EXCLUDED` control's raw data candidate and its context- and pattern-ranked answers |
| **D3** | a term defined only in a stored data file refuses with `no sentence defines it` | the `DATA_FILE_ONLY` control's raw data candidate and refusal under both rankings |
| **D4** | an old answer that does not rest on a data file keeps its address and text | the `OLD_KEPT` control's address and text under both rankings, with its data-file candidate present |
| **D5** | the stored measurements are not retaken or changed, the path has no float site, and no held check or Lean claim is made | the stored states and bytes of `corpus-knowledge`, `source-tiers`, `confidence_curve` and `definition_grade` unchanged across the report; `model_float_sites == {}` and `certain_float_divisions == ()` |

All five marks hold: D1-D5 met.

On the read-only live corpus read of 18 December 2026 (no stored measurement written), the rule changed only the two answers that rested on a data file:

| term | before the rule | after the rule |
|---|---|---|
| `deciding figure` | `src/glm_universal/reasoning/_data/yaml_grammar_study.json#p0.s0` (`data file`) | `studies/INTEGER_WHEEL_STUDY.md#p45.s0` (`state document`, support 4) |
| `refused` | `src/glm_universal/_derived/scored_sets_report.json#p1.s0` (`data file`) | `src/lean/RequestProject/GLM/Admission.lean#p0.s1` (`Lean doc comment`, support 1) |

Before the rule 50 bold terms answered and 12 had at least one data-file candidate; after the rule 50 answered, none answered from a data file, and 48 addresses and texts were identical. The stored `source-tiers`, `confidence_curve`, `definition-grade` and `corpus-knowledge` measurements are not retaken or changed; changing `answer.py` leaves them for the owner's release.

## 4. Files and checks

* The rule: `src/glm_universal/knowledge/answer.py`.
* The declared controls: `src/glm_universal/knowledge/define_data_rank_tasks.py`.
* The report: `src/glm_universal/knowledge/define_data_rank.py`.
* The tests: `src/glm_universal/tests/test_define_data_rank.py`.
* The item: `studies/SOURCE_TIERS_STUDY.md` §7.5.
* This study: `studies/DEFINE_DATA_RANK_STUDY.md` and `studies/DEFINE_DATA_RANK_STUDY.yaml`.

Focused checks: `pytest src/glm_universal/tests/test_define_data_rank.py src/glm_universal/tests/test_corpus_knowledge.py src/glm_universal/tests/test_source_tiers.py src/glm_universal/tests/test_confidence_curve.py src/glm_universal/tests/test_definition_grade.py -q`, `study_manifest --check`, `brief --check`, `tools dates`, `git diff --check`.

*Last altered 18 December 2026 (Phase 353).*
