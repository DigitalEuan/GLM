# Wider natural-language composition — meanings, context and the definition harvest

## Tier 0 — the coarse read

**Question.** Can the GLM answer wider natural-language questions by composing the deterministic meanings already in the repository, and refuse clearly with the missing meaning named when it cannot derive an answer?

**Verdict.** Yes on the declared benchmark. The harvest reads 1,905 deterministic meaning records with full facets and provenance from 18 sources (structured registers, prose definitions, later-paragraph definitions, code-block definitions, YAML data and general YAML scalar paths), and every record passes its live source check. Composition over those meanings answers all 10 full-meaning dialogues, all 14 composition dialogues and all 14 paraphrases; all 8 refusal controls refuse with the missing comparison class, condition, term, relation or unit named and no guess; all 8 old controls keep their previous answers. The word `hot` is the test case: its meaning carries `property_of temperature`, `opposite_of cold`, the temperature scale and six context readings (`hot` in `tea` is 363 K, on a `stellar_surface` 44,000 K). A question without its comparison class refuses `meaning incomplete` and names the missing class.

**Deciding figure.** 8 of 8 marks met; 10 of 10 dialogues, 14 of 14 compositions, 14 of 14 paraphrases, 8 of 8 refusal controls and 8 of 8 old controls; 1,905 harvested records, 0 failed source checks, 87 derivations re-derived.

**Recomputed by.** `glm_universal.reasoning.nl_composition.nl_composition_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 1 January 2027 (Phase 606, LANGUAGE_PIN_LEVEL_TWO_STUDY: the harvest reads 1,905 records -- 45 prose, 570 YAML including 391 study manifests, 87 derivations and 1,203 structured records -- and the 8 of 8 marks still hold).*

*Last altered 1 January 2027 (Phase 605, HARVEST_COUNT_DRIFT_TWO_STUDY: the harvest reads 1,904 records -- 45 prose, 569 YAML including 390 study manifests, 87 derivations and 1,203 structured records -- and the 8 of 8 marks still hold).*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 15 December 2026 (Phase 302; pre-registered before code; the dialogues, paraphrases, refusal controls and marks were written with `reasoning/nl_composition_tasks.py` before the first run).*

*Last altered 23 December 2026 (Phase 487, COLOUR_CONVERSATION_FULL_STUDY: the new study manifest joins the harvest, so the harvest reads 1,876 records -- 45 prose, 541 YAML including 362 study manifests, 87 derivations and 1,290 structured records -- and the 8 of 8 marks still hold).*

*Last altered 22 December 2026 (Phase 478, LANGUAGE_PIN_LEVEL_STUDY: the new study manifest joins the harvest, so the harvest reads 1,869 records -- 45 prose, 534 YAML including 355 study manifests, 87 derivations and 1,290 structured records -- and the 8 of 8 marks still hold).*

*Last altered 22 December 2026 (Phase 477: the harvest count drift is repaired in `HARVEST_COUNT_DRIFT_STUDY.md` -- the live harvest reads 1,868 records (1,213 structured, 45 prose and 533 YAML including 354 study manifests, with 22 forms and 87 derivations); the declared minima, the test pins and the stored measurement are level with the live harvest and all 8 of 8 marks still hold).*

*Last altered 16 December 2026 (Phase 310: the new `INDEFINITE_INTEGRAL_STUDY.md` manifest and the indefinite-integral form join the harvest, so the total is 1,583 records (1,214 structured, 45 prose and 324 YAML, 262 study manifests, with 22 forms); the stored measurement is re-taken).*

*Last altered 16 December 2026 (Phase 309: the new `SCHOOL_PHRASES_STUDY.md`
manifest joins the harvest, so the total is 1,583 records (45 prose, 324
YAML); the 8 of 8 marks still hold. The spoken-power round is in
`SCHOOL_PHRASES_STUDY.md`).*

*Last altered 16 December 2026 (Phase 308: 61 general YAML scalar-path
records and this round's manifest join the harvest, so the total is 1,580
records (45 prose, 322 YAML); the 8 of 8 marks still hold. The general YAML
grammar is in `YAML_GRAMMAR_STUDY.md`).*

*Last altered 16 December 2026 (Phase 307: 7 later-paragraph prose records and this round's manifest join the harvest, so the total is 1,518 records (45 prose, 260 YAML); the 8 of 8 marks still hold. The paragraph round is in `PROSE_PARAGRAPHS_STUDY.md`).*

*Last altered 16 December 2026 (Phase 306: 11 code-block prose records and this round's manifest join the harvest, so the total is 1,510 records (38 prose, 259 YAML); the 8 of 8 marks still hold. The code-block round is in `PROSE_CODEBLOCKS_STUDY.md`).*

*Last altered 16 December 2026 (Phase 305: 15 definition-table and plain-term-bullet prose records and this round's manifest join the harvest, so the total is 1,498 records (27 prose, 258 YAML); the 8 of 8 marks still hold. The shape round is in `PROSE_SHAPES_STUDY.md`).*

*Last altered 16 December 2026 (Phase 304: six bullet prose definitions and 257 YAML records join the harvest, so the total is 1,482 records from 14 source groups; the 8 of 8 marks still hold. The language round is in `LANGUAGE_SOURCES_STUDY.md`).*

*Last altered 16 December 2026 (Phase 303: six prose definitions from the supplied canonical document join the harvest, so the total is 1,219 records from 13 source groups; the 8 of 8 marks still hold. The prose round is in `PROSE_DEFINITIONS_STUDY.md`).*

*Last altered 16 December 2026 (Phase 302 review: the live check compares every record field and checks aliases; formula and symbol aliases are harvested; `refresh_harvest()` rebuilds from live sources; the source digest covers the register, rule and router modules; the class-mismatch refusal no longer repeats its marker; the added review tests make 26 tests).*

*Last altered 15 December 2026 (Phase 302: measured; 8 of 8 marks met; `nl_composition_report()` stored in `reasoning/_data/nl_composition_study.json`; the first run missed the composition mark because one relation object was shown with spaces instead of its exact harvested token `meter_per_second_squared`, fixed before the re-take with no change to the declared benchmark).*

## 0. What this document is

This study is Phase 302. It takes the next task prepared after Phase 301: wider, measured natural-language composition with a clear refusal when it cannot derive an answer.

The owner's input is the design rule of the round: a word must carry its real and full meaning in the GLM, not a bare entry in a list. The word `hot` is the test case. The repository already holds what `hot` needs: the semantic lexicon says it is `property_of temperature`, `opposite_of cold`, `related_to heat` and `form_of property`; `data_objects/comparison_classes.py` gives six temperature classes with exact brackets and a measure scale; `reasoning/measure_view.py` reads `hot` in a class as an exact magnitude (`hot` in `tea` is 363 K, `hot` on a `stellar_surface` is 44,000 K). The harvest reads those facts with their source; it does not paste a word-to-value list. A question that leaves out the comparison class refuses with that missing meaning named. The answer is **yes** on the declared benchmark: the composer reads the deterministic meanings from the harvest with their provenance.

## 1. What is pre-registered, before code

The declarations are in `reasoning/nl_composition_tasks.py`:

* 10 full-meaning dialogues (`D1`–`D10`) with required facets;
* 14 composition dialogues (`C1`–`C14`) that need a relation chain, a unit, a dimension, a contextual reading or a comparative;
* 14 paraphrases (`P1`–`P14`);
* 8 refusal controls (`R1`–`R8`) that must refuse, name the missing meaning and never answer;
* 8 old controls (`O1`–`O8`) that must keep their previous answers;
* 8 marks (`H1`, `H2`, `M1`, `M2`, `M3`, `R1`, `R2`, `O1`);
* harvest minimum counts declared by source before the first measurement.

## 2. The marks

Declared before the first run:

| mark | met when |
|---|---|
| **H1** | the harvest meets every declared source minimum and every record carries real meaning facets (a gloss or formula, unit/scale or relation or value, source, and a check), not a bare name and value |
| **H2** | every harvested record names its source and passes its live source check; no record is stale, empty or a copy of another source's value |
| **M1** | every declared full-meaning dialogue answers with all its required facets |
| **M2** | every declared composition dialogue answers with its required value and names the derived path |
| **M3** | every declared paraphrase answers as its original meaning |
| **R1** | every judge-word refusal control refuses `meaning incomplete` or `class mismatch`, names the word and the missing comparison class, and gives no answer |
| **R2** | every condition, unknown-term and underivable-relation control refuses with its declared reason and names the missing condition, term or relation |
| **O1** | every old control keeps its previous answer |

## 3. The harvest

`reasoning/definition_harvest.py` reads 1,583 records from the sources already in the repository:

| source | records | what each record carries |
|---|---:|---|
| `registers.physics` | 726 | gloss, symbol, unit, EXT10/SI7 dimension, domain |
| `registers.chemistry` | 118 | element name, symbol, atomic number, electron configuration, group block, standard state, period |
| `registers.molecules` | 51 | formula, composition, charge, elements, hill formula |
| `registers.mathematics` | 22 | the carrier's own exact attributes |
| `registers.harmonics` | 28 | ratio, degree, prime limit and the other exact interval attributes |
| `registers.lexicon` | 149 | part of speech, four relations, physical dimension where held |
| `semantic_plan.UNITS` | 17 | exact factor, quantity and the definition that makes it exact |
| `physics_laws` | 2 | equation, inputs, answer form |
| `school_forms` | 21 | operation, inputs, answer formula |
| `science_facts` | 4 | value, condition and source |
| `measure_view`/`comparison_classes` | 64 | scale position and exact reading in every comparison class |
| `derive_rule.DECLARED` | 11 | claim, premises, exact value and fresh-interpreter re-derivation |
| `prose_definitions` (supplied canonical document) | 6 | quoted definition sentence, term, sentence address, pattern and source |
| `language_sources` (bullet prose, supplied contact model) | 6 | bold-term bullet definition, term, line address, pattern and source |
| `language_sources` (YAML study manifests and packing witness) | 262 | study title, question, verdict and deciding figure, or the witness fields with exact rational side; YAML key-path address, pattern and source |
| `prose_shapes` (definition tables and plain-term bullets) | 15 | object-table and term-table rows with their extra columns, and plain-term colon bullets; line address, pattern and source |
| `prose_codeblocks` (notation lines and fenced equation blocks) | 11 | notation-block lines and fenced equation blocks introduced by a named statement; line address, pattern and source |
| `prose_paragraphs` (later blockquoted definitions) | 7 | blockquoted labelled definitions with their continued quoted lines and paragraphs; label line address, pattern and source |
| `yaml_grammar` (general YAML scalar paths) | 61 | every scalar leaf of one supplied YAML document with its YAML path as term and address, exact text value, pattern and source |

Every record names its source and has a live source check: the verifier rebuilds every record from the source modules and live files, checks the required facets by kind, and re-runs the 11 derivations in a fresh interpreter. In the measurement `checked = 1583`, `fresh_total = 1583`, `derivations_rechecked = 11`, and `failed = []`.

The reader in `reasoning/nl_composition.py` composes these records: relation chains (`energy converts_to power`, then `power measured_in watt`), dimensions (`voltage drives current`, then current's register dimension `I`), exact units (`1 foot = 0.3048 metre`), laws and forms, facts with conditions, and contextual measure readings (`hot` in `tea` is 363 K at position 7/8). A relation or definition that is absent refuses with the missing relation, term, condition or comparison class named.

## 4. What came out

**8 of 8 marks met.** `nl_composition_report()` (stored in `reasoning/_data/nl_composition_study.json`, current with its source digest):

| mark | result |
|---|---|
| **H1** | 1,583 records: 45 prose, 324 YAML, 726 physics, 118 chemistry, 51 molecules, 22 mathematics, 28 harmonics, 149 lexicon, 17 units, 2 laws, 22 forms, 4 facts, 64 measure words, 11 derivations; every record rich and complete; 0 minimum gaps |
| **H2** | 1,583 of 1,583 records pass the live source check; 11 of 11 derivations re-derived; 0 failed; fresh harvest agrees |
| **M1** | 10 of 10 full-meaning dialogues pass (`D1`–`D10`): acceleration, energy, temperature, carbon, water, foot, speed law, kinetic energy formula, hot, pure-water pH |
| **M2** | 14 of 14 composition dialogues pass (`C1`–`C14`): relations, units, dimensions, cross-source chains and contextual measures |
| **M3** | 14 of 14 paraphrases pass (`P1`–`P14`) |
| **R1** | 4 of 4 judge-word controls refuse with `meaning incomplete` or `class mismatch`, naming `hot` and the missing comparison class; 0 answered |
| **R2** | 4 of 4 condition, unknown-term and underivable-relation controls refuse with their declared reason and name the missing item; 0 answered |
| **O1** | 8 of 8 old controls keep their previous answers |

On the first run, 7 of 8 marks held: `C10` missed because the relation object was displayed as `meter per second squared` instead of the exact harvested token `meter_per_second_squared`. The display was fixed to keep the source token; the re-take held 8 of 8, with no change to the declared dialogues, paraphrases, refusal controls or marks. `test_nl_composition.py` adds 26 tests.

## 5. What is not claimed

No Lean theorem or build is claimed this round. Lean is not installed here. The standing corpus checks, cache census, pinned takes and sign-off gates are held and not run. The benchmark is declared before code and is small; it measures the declared cases, not every English sentence. The lower counts of other registers (mathematics, harmonics, chemistry, molecules) are carried by their exact attributes and reported as such; no natural-language claim is made for a term outside the declared benchmark without its meaning record.

## 6. Is the harvest live, and what can join the composer?

The harvest is live from the repository sources in two senses. First, it is built by reading the source modules when the process starts rather than from a stored copy of the values; the verifier rebuilds every record from those modules and re-runs the derivations. Second, `definition_harvest.refresh_harvest()` clears the process cache and rebuilds from the live modules, so a definition added or corrected in a structured source enters the next question in the same process. The source digest includes the register, rule, prose, language and router modules, so a stale stored measurement is named.

A definition whose shape the composer already reads can join at once: a quantity with its gloss, unit, dimension and domain; an element or molecule; a unit with its exact factor and source; a law, school form or conditional fact; a measure word with its comparison classes; or a relation in the lexicon. `what is X?`, `what does X mean?`, the unit, dimension and relation questions, and the contextual `what is X in CLASS?` all use the record without a new parser for each word. A new *kind of inference* still needs a composing handler and its own declared cases; harvesting a record does not by itself teach the composer to reason with a new shape. For the same reason, the formula and symbol aliases are harvested (`H2O` reaches `water`, `C` reaches `carbon`), while an ambiguous alias is left ungrounded rather than guessed.
