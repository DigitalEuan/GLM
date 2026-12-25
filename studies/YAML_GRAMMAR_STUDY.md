# A general YAML grammar — scalar paths read as meaning records

## Tier 0 — the coarse read

**Question.** Can the definition harvest read a supplied YAML document by a general grammar over mappings, sequences and scalar leaves — with every scalar leaf as a record, its YAML path as its term and address, and no float on the path — while keeping the earlier 1,518 records and the marks already held intact?

**Verdict.** The harvest now holds 1,583 records: the 1,214 structured records intact, 45 prose records and 324 YAML records (262 studies, 1 witness, 61 scalar paths, and 61 new scalar-path records from `LEECHLEAN_STUDY.yaml`). The 61 new records are every scalar leaf of the declared supplied YAML document, read through a general grammar over nested mappings and sequences. The eight declared questions answer with their declared fragments and the source address; both unknown terms refuse `no harvested definition`; the four old answers and the marks of Phases 302 to 307 still hold.

**Deciding figure.** 6 of 6 marks met; 1,583 total records (1,214 structured, 45 prose and 324 YAML), 0 failed live source checks, 61 new records from one supplied YAML document, 8 of 8 questions answered with provenance, 2 of 2 unknown-term refusals kept, 4 of 4 old answers kept, no float site on the path, and the Phase 302 (8 of 8), 303 (6 of 6), 304 (6 of 6), 305 (6 of 6), 306 (6 of 6) and 307 (6 of 6) marks still hold.

**Recomputed by.** `glm_universal.reasoning.yaml_grammar.yaml_grammar_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 16 December 2026 (Phase 308; pre-registered before code).*

*Last altered 16 December 2026 (Phase 308: the study records the general YAML grammar and its measurement).*

*Last altered 17 December 2026 (Phase 316: the `YAML_ALIASES_STUDY.md` manifest and its 77 slice records join the harvest; the live check now covers 1,662 records (1,214 structured, 45 prose and 403 YAML) and the stored measurement is re-taken).*

*Last altered 16 December 2026 (Phase 310: the new `INDEFINITE_INTEGRAL_STUDY.md` manifest and the indefinite-integral form join the harvest; the live check now covers 1,583 records (1,214 structured, 45 prose and 324 YAML) and the stored measurement is re-taken).*

*Last altered 16 December 2026 (Phase 309: the new `SCHOOL_PHRASES_STUDY.md` manifest joins the harvest; the live check now covers 1,583 records and the stored measurement is re-taken. The spoken-power round is in `SCHOOL_PHRASES_STUDY.md`).*

## 0. What this document is

This study is Phase 308. Phase 304 read YAML data through two schemas: the declared fields of every study manifest and the witness fields of one packing witness. It named the open gap: a general YAML grammar. This round takes that gap. One supplied YAML document is read by its general YAML structure — mappings, sequences and scalar leaves — rather than by a fixed field list.

## 1. What is pre-registered, before code

The declarations are in `reasoning/yaml_grammar_tasks.py`, written before `reasoning/yaml_grammar.py`:

* the declared supplied document `source_material/ToDo/leechlean/2_LEECHLEAN_STUDY/LEECHLEAN_STUDY.yaml`, with 61 declared scalar paths;
* the grammar: mappings join keys with `.`, sequences join indices with `[i]`, and every scalar leaf is one record; empty collections have no scalar leaf and produce no record;
* eight definition questions (`Y1`–`Y8`) with their required fragments and source addresses;
* two unknown-term refusal controls (`YR1`, `YR2`) and four old controls (`O1`–`O4`);
* six marks (`Y1`–`Y6`);
* the minimum counts (`prose` 45, `yaml` 322, study manifests 260), the structured total 1,214 and the expected total 1,580.

## 2. The marks

Declared before the first run:

| mark | met when |
|---|---|
| **Y1** | The harvest holds the 61 new scalar-path records with their declared terms and pattern, each with a gloss, address, pattern, source and at least two facets; the harvest holds at least 45 prose and 322 YAML records; 1,214 structured records stay intact and the total is 1,580. |
| **Y2** | Every record passes the live source check; the new records are re-extracted from the YAML file on disk and every field agrees; a changed field fails the check. |
| **Y3** | All eight declared YAML questions answer through the composition path with their required fragments and the YAML source address named. |
| **Y4** | The earlier 1,518 records stay intact — 1,214 structured, the 45 prose records of Phases 303–307, the earlier study manifests and the witness — the four old answers keep their fragments, and both unknown terms refuse `no harvested definition`. |
| **Y5** | No float site is on the new path (`module_float_sites` returns `{}` for `yaml_grammar.py` and `yaml_grammar_tasks.py`). |
| **Y6** | The Phase 302 to 307 studies still hold 8 of 8, 6 of 6, 6 of 6, 6 of 6, 6 of 6 and 6 of 6 marks, each with its stored measurement current. |

## 3. The grammar and the reader

`reasoning/yaml_grammar.py` reads one declared YAML document with `yaml.BaseLoader`, so every scalar is kept as its exact text and no float is built (D7):

* **mapping**: each key is joined to its parent path with `.` and its value is read;
* **sequence**: each item is joined to its parent path with `[index]` and its value is read;
* **scalar leaf**: one record, with the YAML path as the term (normalised), the value as the gloss, the address `<source>#<path>`, the pattern `yaml:scalar-path`, and facets for the YAML path and scalar type. An empty scalar is rendered `""` so the leaf still has a non-empty gloss; an empty mapping or sequence has no scalar leaf and produces no record.

`definition_harvest.py` adds the records as kind `yaml`; `render_meaning` shows the value with its YAML path and source address; `verify_harvest` rebuilds every record from the live files. The source digest and the freshness of the Phase 302 to 307 stored measurements are stored beside the module digest.

The eight questions are:

| id | question | answered from |
|---|---|---|
| Y1 | `what is deciding_figure?` | `LEECHLEAN_STUDY.yaml#deciding_figure` |
| Y2 | `what is file_refs.prose?` | `LEECHLEAN_STUDY.yaml#file_refs.prose` |
| Y3 | `what is file_refs.lean[3]?` | `LEECHLEAN_STUDY.yaml#file_refs.lean[3]` |
| Y4 | `what is marks.met[1]?` | `LEECHLEAN_STUDY.yaml#marks.met[1]` |
| Y5 | `what is phase?` | `LEECHLEAN_STUDY.yaml#phase` |
| Y6 | `what is sections[4].heading?` | `LEECHLEAN_STUDY.yaml#sections[4].heading` |
| Y7 | `what is title?` | `LEECHLEAN_STUDY.yaml#title` |
| Y8 | `define verdict` | `LEECHLEAN_STUDY.yaml#verdict` |

## 4. What came out

**6 of 6 marks met.** `yaml_grammar_report()` (stored in `reasoning/_data/yaml_grammar_study.json`) reports:

| mark | result |
|---|---|
| **Y1** | Holds: 61 new records with their declared paths; 45 prose and 324 YAML records (262 studies, 1 witness, 61 scalar paths); 1,214 structured records intact; total 1,583. |
| **Y2** | Holds: 1,583 of 1,583 records pass the live source check, 0 failed, 11 derivations re-derived; the 61 new records are re-extracted live and a changed field fails the check. |
| **Y3** | Holds: 8 of 8 YAML questions answer with their declared fragments and the source address. |
| **Y4** | Holds: the earlier 1,518 records are intact; 4 of 4 old answers kept; both unknown terms refuse `no harvested definition`. |
| **Y5** | Holds: no float site in `reasoning/yaml_grammar.py` or `reasoning/yaml_grammar_tasks.py`. |
| **Y6** | Holds: `NL_COMPOSITION_STUDY.md` (Phase 302) reads 8 of 8 marks, `PROSE_DEFINITIONS_STUDY.md` (Phase 303) reads 6 of 6, `LANGUAGE_SOURCES_STUDY.md` (Phase 304) reads 6 of 6, `PROSE_SHAPES_STUDY.md` (Phase 305) reads 6 of 6, `PROSE_CODEBLOCKS_STUDY.md` (Phase 306) reads 6 of 6 and `PROSE_PARAGRAPHS_STUDY.md` (Phase 307) reads 6 of 6, each stored measurement current. |

`test_yaml_grammar.py` has 26 tests covering the new records, their live check, the general grammar shape, the questions, the refusals, the old answers, exactness and the stored measurement.

## 5. What is not claimed

No Lean theorem or build is claimed this round. Lean is not installed here. The standing corpus checks, cache census, pinned takes and sign-off gates are held and not run. The grammar reads one declared YAML document and its scalar leaves; it does not claim to read YAML tags, anchors, aliases, non-scalar nodes or every YAML document in the tree, and it reads no string content as nested YAML. A source edit changes the source digest, so the stored measurement is named stale until re-taken.

## 6. How another YAML source joins

A new YAML source is declared in `reasoning/yaml_grammar_tasks.py` with its path and declared scalar leaves, then read by the same grammar. Because the records join `definition_harvest.harvest()` as kind `yaml`, the existing `what is` and `define` shapes reach them without a new parser. The live check names any record whose scalar path has moved or changed.

## 7. Re-running it

```bash
PYTHONPATH=src .venv/bin/python -m glm_universal.reasoning.yaml_grammar
PYTHONPATH=src .venv/bin/python -m pytest src/glm_universal/tests/test_yaml_grammar.py -q
PYTHONPATH=src .venv/bin/python src/GLM.py -q "what is file_refs.prose?"
PYTHONPATH=src .venv/bin/python src/GLM.py -q "what is phase?"
```

The workspace interpreter is `.venv/bin/python`: the system `python3` has no PyYAML, so the study manifest and the language harvest cannot be read with it.
