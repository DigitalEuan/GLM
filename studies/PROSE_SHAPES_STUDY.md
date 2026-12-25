# Prose definition shapes beyond labels and bold bullets — definition tables and plain-term bullets

## Tier 0 — the coarse read

**Question.** Can the definition harvest read the next prose definition shapes — markdown definition tables and plain-term colon bullets — with their addresses and extra columns, while keeping the 1,482 records and the marks already held intact?

**Verdict.** Yes on the declared benchmark. The harvest now holds 1,498 records: the 1,214 structured records unchanged, 27 prose records (the 12 earlier records plus 15 new ones), and 258 YAML records (257 study manifests including this study's own, plus the supplied packing witness). The 15 new prose records are 4 rows of an object definition table, 8 rows of a term definition table and 3 plain-term colon bullets. The eight declared questions answer with provenance; the two unknown terms refuse with the named gap; the four old answers and the marks of Phases 302, 303 and 304 still hold. Phase 306 adds 11 code-block prose records and its own manifest; Phase 307 adds 7 later-paragraph prose records and its own manifest; Phase 308 adds 61 general YAML scalar-path records and its own manifest; Phase 309 adds its own manifest (`SCHOOL_PHRASES_STUDY.md`), so the harvest now holds 1,583 records (1,214 structured, 45 prose and 324 YAML), and the 6 of 6 marks still hold.

**Deciding figure.** 6 of 6 marks met; 1,583 total records at the close of Phase 309 (1,214 structured, 45 prose and 324 YAML; 1,498 at this study's own close), 0 failed live source checks, 15 Phase 305 records from three supplied prose sources, 8 of 8 questions answered with provenance, 2 of 2 unknown-term refusals kept, 4 of 4 old answers kept, no float site on the path, and 8 of 8 Phase 302 marks, 6 of 6 Phase 303 marks and 6 of 6 Phase 304 marks still hold.

**Recomputed by.** `glm_universal.reasoning.prose_shapes.prose_shape_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 16 December 2026 (Phase 305; pre-registered before code).*

*Last altered 17 December 2026 (Phase 324: the object-table source moves with the absorbed `squares_in_squares` item into `source_material/done/squares_in_squares`; the stored measurement is re-taken).*

*Last altered 17 December 2026 (Phase 322: the plain-term bullet source moves with the absorbed `pirg_lattice` item into `source_material/done/pirg_lattice`; the declared terms and records are unchanged).*

*Last altered 16 December 2026 (Phase 310: the new `INDEFINITE_INTEGRAL_STUDY.md` manifest and the indefinite-integral form join the harvest; the live check now covers 1,583 records (1,214 structured, 45 prose and 324 YAML) and the stored measurement is re-taken).*

*Last altered 16 December 2026 (Phase 309: the new `SCHOOL_PHRASES_STUDY.md` manifest joins the harvest; the live check now covers 1,583 records, the S1 baseline accepts later records, and the stored measurement is re-taken. The spoken-power round is in `SCHOOL_PHRASES_STUDY.md`).*

*Last altered 16 December 2026 (Phase 308: 61 general YAML scalar-path records and this round's manifest join the harvest; the live check now covers 1,580 records, the S1 baseline accepts later records, and the stored measurement is re-taken. The general YAML grammar is in `YAML_GRAMMAR_STUDY.md`).*

*Last altered 16 December 2026 (Phase 307: 7 later-paragraph prose records and this round's manifest join the harvest; the live check now covers 1,518 records, the S1 baseline accepts later records, and the stored measurement is re-taken. The paragraph round is in `PROSE_PARAGRAPHS_STUDY.md`).*

*Last altered 16 December 2026 (Phase 306: 11 code-block prose records and this round's manifest join the harvest; the live check now covers 1,510 records, the S1 baseline accepts later records, and the stored measurement is re-taken. The code-block round is in `PROSE_CODEBLOCKS_STUDY.md`).*

*Last altered 16 December 2026 (Phase 305 review: the tests now cover a changed supplemental facet and a moved source digest, the rendered gloss no longer carries a period before a semicolon, the rerun commands use the workspace interpreter, and the count is 26 tests).*

*Last altered 16 December 2026 (Phase 305: the study records the definition-table and plain-term-bullet shapes and their measurement).*

## 0. What this document is

This study is Phase 305. Phase 303 read sentence-level and labelled definitions from one supplied document. Phase 304 added bold-term bullets and YAML data. This round declares the next prose shapes — markdown definition tables and plain-term colon bullets — and measures whether they join the same harvest, composer and live check without changing the earlier 1,482 records or their marks.

## 1. What is pre-registered, before code

The declarations are in `reasoning/prose_shape_tasks.py`, written before `reasoning/prose_shapes.py`:

* an object definition table from `source_material/done/squares_in_squares/70-RELATIONAL.md`, with header `object | definition | why it matters` and four terms: `contact`, `pin`, `bottleneck chain` and `void pocket`;
* a term definition table from `source_material/ToDo/cent_compiler_v12/docs/TRANSFER_COMPILER_OBJECTIVE.md`, with header `Term | Meaning | Example` and eight terms: `operation contract`, `primitive chain`, `mechanism`, `domain interpretation`, `carrier / encoding`, `transfer mapping`, `artifact` and `evidence level`;
* a plain-term colon bullet list from the declared `## Event definitions` section of `source_material/done/pirg_lattice/spec/PREREGISTRATION.md`, with three terms: `truth`, `f64 baseline verdict` and `pirg x verdict`;
* eight shape questions (`S1`–`S8`) with their required fragments and source addresses;
* two unknown-term refusal controls (`SR1`, `SR2`) and four old controls (`O1`–`O4`);
* six marks (`S1`–`S6`);
* the minimum counts (`prose` 27, `yaml` 258, study manifests 257), the structured total 1,214 and the expected total 1,498. Phase 306 later extends the minima to `prose` 38, `yaml` 259 and study manifests 258, and the S1 baseline check accepts those later records while keeping the 1,498 baseline intact; Phase 307 extends them to `prose` 45, `yaml` 260 and study manifests 259 with the same baseline check.

## 2. The marks

Declared before the first run:

| mark | met when |
|---|---|
| **S1** | The harvest holds the 15 new shape records with their declared terms and patterns, each with a gloss, address, pattern and source; the harvest holds at least 27 prose and 258 YAML records; 1,214 structured records stay intact and the total is 1,498. |
| **S2** | Every record passes the live source check; the new records are re-extracted from the three files on disk and every field agrees; a changed field fails the check. |
| **S3** | All eight declared shape questions answer through the composition path with their required fragments and the prose source address named. |
| **S4** | The earlier 1,482 records stay intact — 1,214 structured, 6 canonical prose, 6 bullet prose, every earlier study manifest and the witness — the four old answers keep their fragments, and both unknown terms refuse `no harvested definition`. |
| **S5** | No float site is on the new path (`module_float_sites` returns `{}` for `prose_shapes.py` and `prose_shape_tasks.py`). |
| **S6** | The Phase 302, 303 and 304 studies still hold 8 of 8, 6 of 6 and 6 of 6 marks, each with its stored measurement current. |

## 3. The shapes and the reader

`reasoning/prose_shapes.py` reads three declared sources:

* **object definition table**: finds the declared header row and its separator, reads every row until the table ends, takes the bold term from the first cell (or the plain cell when there is no bold), the gloss from the second cell and the third column as the `why_it_matters` facet. The address is the source path with the row's line number (`#l19` and so on) and the pattern is `table:object-definition`;
* **term definition table**: the same table reader with the declared `Term | Meaning | Example` header. A symbol that follows the bold term in the first cell is stored as the `symbol` facet, the second cell is the gloss and the third is the `example` facet. The pattern is `table:term-meaning`;
* **plain-term colon bullets**: only inside the declared section, a line beginning `- term: gloss` with no bold on the term and no leading star. Indented continuation lines are joined until a blank line, a heading or the next bullet. The pattern is `bullet:term-colon`.

`definition_harvest.py` adds the records as kind `prose` with their extra facets; `render_meaning` shows the gloss and the extra columns, with the source address; `verify_harvest` rebuilds every record from the live files. The three source digests and the freshness of the Phase 302, 303 and 304 stored measurements are stored beside the module digest.

The eight questions are:

| id | question | answered from |
|---|---|---|
| S1 | `what is a contact?` | `70-RELATIONAL.md#l19` |
| S2 | `what is a pin?` | `70-RELATIONAL.md#l20` |
| S3 | `what is a bottleneck chain?` | `70-RELATIONAL.md#l21` |
| S4 | `what is a void pocket?` | `70-RELATIONAL.md#l22` |
| S5 | `what is an evidence level?` | `TRANSFER_COMPILER_OBJECTIVE.md#l91` |
| S6 | `what is a transfer mapping?` | `TRANSFER_COMPILER_OBJECTIVE.md#l89` |
| S7 | `what is the truth?` | `PREREGISTRATION.md#l5` |
| S8 | `what is the PIRG-X verdict?` | `PREREGISTRATION.md#l8` |

## 4. What came out

**6 of 6 marks met.** `prose_shape_report()` (stored in `reasoning/_data/prose_shapes_study.json`) reports:

| mark | result |
|---|---|
| **S1** | Holds: 15 new records (4 object-table rows, 8 term-table rows, 3 plain-term bullets) with their declared terms; 45 prose and 324 YAML records (262 studies, 1 witness) at the close of Phase 309; 1,214 structured records intact; total 1,583 (1,498 at this study's own close). |
| **S2** | Holds: 1,583 of 1,583 records pass the live source check, 0 failed, 11 derivations re-derived; the 15 new records are re-extracted live and a changed field fails the check. |
| **S3** | Holds: 8 of 8 shape questions answer with their declared fragments and the source address. |
| **S4** | Holds: the earlier 1,482 records are intact; 4 of 4 old answers kept; both unknown terms refuse `no harvested definition`. |
| **S5** | Holds: no float site in `reasoning/prose_shapes.py` or `reasoning/prose_shape_tasks.py`. |
| **S6** | Holds: `NL_COMPOSITION_STUDY.md` reads 8 of 8 marks, `PROSE_DEFINITIONS_STUDY.md` reads 6 of 6 and `LANGUAGE_SOURCES_STUDY.md` reads 6 of 6, each stored measurement current. |

The answer is **yes** on the declared benchmark: the harvest now holds 27 prose records (12 earlier records plus 15 new ones) with provenance, and the two unknown terms refuse with the named gap. It includes the supplied packing witness, plus this study's own manifest, and the earlier marks of Phases 302, 303 and 304 still hold.

`test_prose_shapes.py` has 26 tests covering the new records, their live check (including a changed supplemental facet), the questions, the refusals, the old answers, exactness, the stored measurement and its stale state when a source digest moves.

## 5. What is not claimed

No Lean theorem or build is claimed this round. Lean is not installed here. The standing corpus checks, cache census, pinned takes and sign-off gates are held and not run. The table reader reads the declared headers in two declared documents; it is not a general Markdown table parser. The bullet reader reads one declared section of one document; it is not a parser for every list. Phase 308 extends the harvest to a general YAML scalar-path grammar (`YAML_GRAMMAR_STUDY.md`); this study's 15 records and marks are unchanged. A source edit changes a source digest, so the stored measurement is named stale until re-taken.

## 6. How another shape joins

A new shape is declared in `reasoning/prose_shape_tasks.py` with its source, header or section, pattern and extra columns, then read by the same extractor. Because the records join `definition_harvest.harvest()` as kind `prose`, the existing `what is`, `define` and `what does ... mean` shapes reach them without a new parser. The live check names any record whose table row or bullet has moved or changed.

## 7. Re-running it

```bash
PYTHONPATH=src .venv/bin/python -m glm_universal.reasoning.prose_shapes
PYTHONPATH=src .venv/bin/python -m pytest src/glm_universal/tests/test_prose_shapes.py -q
PYTHONPATH=src .venv/bin/python src/GLM.py -q "what is a contact?"
PYTHONPATH=src .venv/bin/python src/GLM.py -q "what is the PIRG-X verdict?"
```

The workspace interpreter is `.venv/bin/python`: the system `python3` has no PyYAML, so the study manifest and the language harvest cannot be read with it.
