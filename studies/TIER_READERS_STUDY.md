# The other corpus readers read by tier (`similar`, the word address, context sets and the respeller's vocabulary)

## Tier 0 — the coarse read

**Question.** How do the four corpus readers other than `define` — `similar`, the word address, context sets and the respeller's vocabulary — read the corpus when the supplied tier is left out, and does each change as declared when a supplied document is added?

**Verdict.** Each reader takes the corpus slice it is given and reads only that slice. On the declared 38-document control corpus, every reader gives its declared written answer and changes as declared when the 14 supplied documents are added. On the live corpus (6,396 documents, 2,936 written), all 14 declared probe words change under `similar` and all 14 change their nearest list under the word address when the supplied tier is left out; 9,507 of the 11,892 shared words move to a different address, 9,119 context sets grow and 541 change another way, and the respeller's vocabulary loses 13,554 known words. No reader module is changed, no stored measurement is written, and no held check or Lean claim is made.

**Deciding figure.** 5 of 5 marks R1-R5 met; control corpus 24 written and 14 supplied documents, 5 of 5 control checks hold (R1); live `similar`: 0 of 14 probes the same and 14 changed; word address: 19,875 whole words against 11,892 written, 2,385 shared words keep their address and 9,507 change, 0 of 14 probes the same, distinct vectors equal distinct addresses (7,155 whole, 4,891 written); context sets: 2,232 the same, 9,119 grown, 541 other changed, 0 written-only; respeller: 33,226 known words whole against 19,672 written, 13,554 lost, 0 gained, 899 same coordinates and 6,092 changed; 0 float sites; 5 tests pass in `test_tier_readers.py`.

**Recomputed by.** `glm_universal.knowledge.tier_readers.tier_readers_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 18 December 2026 (Phase 355; the control corpus, the probe words and the marks R1-R5 were declared in `knowledge/tier_readers_tasks.py` before the code of the round).*

## 1. What is read and how

`SOURCE_TIERS_STUDY.md` §7.5 asks for the other corpus readers to be read by tier: `similar`, the word address, context sets and the respeller's vocabulary. Each reader already takes the knowledge or model it reads:

* `similar` (`knowledge/answer.py`): the top neighbours of a word from the positional sets of the knowledge it is given.
* The word address (`knowledge/word_address.py`): the window-scheme address book (`address_book`) and the nearest words (`nearest`) of the knowledge it is given.
* Context sets (`knowledge/model.py`): `context_sets(model)` on the model of the slice.
* The respeller's vocabulary (`runtime/respell.py`): `build_table(knowledge)` counts the vocabulary documents of the knowledge it is given and gives each known word with an address its coordinates.

The two slices are the **whole** corpus (`mdl.load()`) and the **written** slice (`knowledge/tier_readers._written_slice`): the documents whose tier (`source_tiers.tier_of`) is not `supplied`. The readers receive the knowledge of that slice and nothing else. The report is `knowledge/tier_readers.py`; the controls and marks are `knowledge/tier_readers_tasks.py`; the tests are `tests/test_tier_readers.py`.

The live reading took 168 seconds and wrote nothing. The stored measurements (`corpus-knowledge`, `source-tiers`, `confidence_curve`, `definition-grade` and the respeller table) were checked before and after and are unchanged; only the derived `_knowledge_cache` of the readers moved, as any corpus read does.

## 2. The controls

`knowledge/tier_readers_tasks.py` declares one small synthetic corpus: 24 written documents in `notes/` (12 about `alpha`, 12 about `beta`, each with the same filler sentence of 20 content words so that the window scheme has its 24 anchors) and 14 supplied documents under `source_material/todo/` about `gamma`, whose second sentence also uses `alpha` and `joins`. The written slice has 24 documents and the whole corpus 38; the tiers are `core` for the written documents and `supplied` for the supplied documents.

| control | written slice | whole corpus |
|---|---|---|
| **slice** | 24 documents, no supplied document | 38 documents, 14 supplied |
| **`similar("alpha")`** | `('beta',)` | `('beta', 'gamma', 'calm', 'the')` |
| **`similar("beta")`** | `('alpha',)` | `('gamma', 'alpha')` |
| **context sets of `alpha`** | `('fast', 'runs')` | `('fast', 'gamma', 'joins', 'runs')` |
| **context sets** | 24 words, 21 shared sets the same | 26 words, 0 written-only, `gamma` and `joins` added |
| **word address book** | 24 words, 24 distinct vectors and addresses | 26 words, 26 distinct vectors and addresses; `gamma` and `joins` added |
| **nearest list of `alpha`** | runs 7776, fast 7776, beta 23328, mirth 54432, calm 54432, lemon 59616, river 59616, kettle 64800, stone 64800, jolly 69984 | gamma 2816, runs 4448, fast 4640, joins 8544, beta 17504, mirth 62464, calm 62464, lemon 68864, river 68864, kettle 75264 |
| **respeller vocabulary** | 24 documents read, 25 known words | 38 documents read, 27 known words; `gamma` and `joins` added, 0 gained |
| **respeller coordinates** | 24 coordinate words; `alpha` has 8 at fast and 12 at `alpha` | 26 coordinate words; `alpha` has 7 at fast, 12 at `alpha` and 8 at `gamma`; 24 shared coordinates, 0 the same |

All five control checks hold (`slices_ok`, `similar_ok`, `contexts_ok`, `address_ok`, `respell_ok`). The declared nearest lists use the readers' own default of 10 neighbours. Each reader gives its declared written answer and changes as declared when the supplied documents are added.

## 3. The marks

| mark | what must hold | how it is read | outcome |
|---|---|---|---|
| **R1** | a tier slice gives each reader only that tier's documents: on the control corpus each of the four readers gives its declared written answer and changes as declared when the supplied documents are added | the slice counts and tiers and the five control checks of §2 | met |
| **R2** | `similar` is read on the whole corpus and the written slice for the declared probe words, and each probe's whole and written neighbour lists are reported with the same and changed counts | 14 declared probes (`alpha`, `beta`, the twelve number words); every probe answered on both slices; the five kinds add up to the probe count | met |
| **R3** | the word address book of each slice has one address per distinct vector, and the whole and written books are compared word for word and probe for probe with kept and changed counts | distinct vectors equal distinct addresses in both books; shared + changed addresses equal the shared words; no written-only word; probe kinds add up | met |
| **R4** | context sets and the respeller's vocabulary are read on the whole corpus and the written slice; written words are a subset of whole words in both, and the sets that grew and the words lost are counted | no written-only context set, no word gained in the whole list, no written-only coordinate word; same + grown + other changed equal the shared sets; same + changed coordinates equal the shared coordinates | met |
| **R5** | the stored measurements are not retaken or changed, the path has no float site, and no held check or Lean claim is made | the stored states and bytes of `corpus_knowledge`, `source_tiers`, `confidence_curve`, `definition_grade` and the respeller table unchanged across the report; `model_float_sites == {}` and `certain_float_divisions == ()` | met |

All five marks hold: R1-R5 met.

### 3.1 The live corpus read (18 December 2026)

Read-only and live: 6,396 documents in the whole corpus, 2,936 in the written slice (the supplied tier has 3,460).

| reader | whole corpus | written slice | compared |
|---|---|---|---|
| **`similar`** (14 declared probes) | 14 answered | 14 answered | 0 the same, 14 changed |
| **word address book** | 19,875 words, 7,155 distinct vectors and addresses | 11,892 words, 4,891 distinct vectors and addresses | 11,892 shared words, 2,385 same address, 9,507 changed; 7,983 whole-only, 0 written-only |
| **word address nearest lists** (14 declared probes) | 14 answered | 14 answered | 0 the same, 14 changed |
| **context sets** | 19,875 words | 11,892 words | 11,892 shared: 2,232 same sets, 9,119 grown, 541 other changed; 7,983 whole-only, 0 written-only |
| **respeller vocabulary** | 6,378 documents read, 18 left out; 33,226 known words; 10,411 coordinate words | 2,918 documents read, 18 left out; 19,672 known words; 6,991 coordinate words | 13,554 known words lost, 0 gained; 6,991 shared coordinate words, 899 same coordinates, 6,092 changed |

Compared with the written slice, 9,507 of the 11,892 shared words move to a different address, 9,119 context sets grow and 541 change another way, and the respeller's vocabulary loses 13,554 known words.

Every declared probe word changes under both `similar` and the word address when the supplied tier is left out. `similar("one")` on the whole corpus gives `every, each, its, a, no, the, any, this, two, an` and on the written slice `every, no, a, each, its, the, any, same, an, that`; `similar("two")` on the whole corpus gives `three, four, both, its, their, five, six, those, all, one` and on the written slice `three, four, both, six, five, its, their, eight, those, seven`. The nearest list of `alpha` on the whole corpus is `26, exponents, coherence, 500, cap, refuted, multiplication, 50, interpreter, add`, and on the written slice `triangle, emission, spectrum, computable, knowing, b2, fieldsurface, supply, m5, compiles`. The supplied tier is read by all four readers, and leaving it out changes every declared probe and most shared words; no reader module changes and no answer of the GLM moves by this round.

## 4. Files and checks

* The controls and marks: `src/glm_universal/knowledge/tier_readers_tasks.py`.
* The report: `src/glm_universal/knowledge/tier_readers.py`.
* The readers read, unchanged: `src/glm_universal/knowledge/answer.py` (`similar`), `src/glm_universal/knowledge/word_address.py` (the word address), `src/glm_universal/knowledge/model.py` (`context_sets`), `src/glm_universal/runtime/respell.py` (`build_table`).
* The tests: `src/glm_universal/tests/test_tier_readers.py` (5 tests).
* The item: `studies/SOURCE_TIERS_STUDY.md` §7.5.
* This study: `studies/TIER_READERS_STUDY.md` and `studies/TIER_READERS_STUDY.yaml`.

Focused checks: `pytest src/glm_universal/tests/test_tier_readers.py src/glm_universal/tests/test_source_tiers.py src/glm_universal/tests/test_heldout_folds.py src/glm_universal/tests/test_define_data_rank.py src/glm_universal/tests/test_corpus_knowledge.py -q`, `study_manifest --check`, `brief --check`, `tools dates`, `git diff --check`.

*Last altered 18 December 2026 (Phase 355).*
