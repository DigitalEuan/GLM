# Prose definitions in later paragraphs — blockquoted labelled definitions

## Tier 0 — the coarse read

**Question.** Can the definition harvest read labelled definitions that sit in later blockquoted paragraphs and continue across later quoted lines and paragraphs — including a quoted fenced block — while keeping the earlier 1,510 records and the marks already held intact?

**Verdict.** Yes on the declared benchmark. The harvest now holds 1,518 records: the 1,214 structured records unchanged, 45 prose records (the 38 earlier records plus 7 new blockquoted definition records), and 260 YAML records (259 study manifests including this study's own, plus the supplied packing witness). The 7 new prose records are the seven labelled definitions in the declared `## 1. The exact definitions` section of `SUBSTRATE_LIGHTSPEED_REPORT.md`, read with their continued quoted lines and paragraphs. The eight declared questions answer with provenance; the two unknown terms refuse with the named gap; the four old answers and the marks of Phases 302, 303, 304, 305 and 306 still hold. Phase 308 adds 61 general YAML scalar-path records and its own manifest (`YAML_GRAMMAR_STUDY.md`); Phase 309 adds its own manifest (`SCHOOL_PHRASES_STUDY.md`), so the harvest now holds 1,583 records (1,214 structured, 45 prose and 324 YAML), and the 6 of 6 marks still hold.

**Deciding figure.** 6 of 6 marks met; 1,583 total records at the close of Phase 309 (1,214 structured, 45 prose and 324 YAML; 1,518 at this study's own close), 0 failed live source checks, 7 new records from one supplied report, 8 of 8 questions answered with provenance, 2 of 2 unknown-term refusals kept, 4 of 4 old answers kept, no float site on the path, and the Phase 302 (8 of 8), 303 (6 of 6), 304 (6 of 6), 305 (6 of 6) and 306 (6 of 6) marks still hold.

**Recomputed by.** `glm_universal.reasoning.prose_paragraphs.prose_paragraph_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 16 December 2026 (Phase 307; pre-registered before code).*

*Last altered 16 December 2026 (Phase 310: the new `INDEFINITE_INTEGRAL_STUDY.md` manifest and the indefinite-integral form join the harvest; the live check now covers 1,583 records (1,214 structured, 45 prose and 324 YAML) and the stored measurement is re-taken).*

*Last altered 16 December 2026 (Phase 309: the new `SCHOOL_PHRASES_STUDY.md` manifest joins the harvest; the live check now covers 1,583 records and the stored measurement is re-taken. The spoken-power round is in `SCHOOL_PHRASES_STUDY.md`).*

*Last altered 16 December 2026 (Phase 308: 61 general YAML scalar-path records and this round's manifest join the harvest; the live check now covers 1,580 records and the stored measurement is re-taken. The general YAML grammar is in `YAML_GRAMMAR_STUDY.md`).*

*Last altered 16 December 2026 (Phase 307 review: the tests now cover quoted fence delimiters, the non-quoted stop and a quoted label outside the declared section, and the count is 27 tests).*

*Last altered 16 December 2026 (Phase 307: the study records the later-paragraph shape and its measurement).*

## 0. What this document is

This study is Phase 307. Phase 306 read definitions carried by fenced code blocks and left two named gaps: definitions in later paragraphs and a general YAML grammar. This round takes definitions in later paragraphs: a labelled definition in a supplied report is inside a blockquote and continues over later quoted lines and paragraphs, including a quoted fenced block. A general YAML grammar stays open.

## 1. What is pre-registered, before code

The declarations are in `reasoning/prose_paragraph_tasks.py`, written before `reasoning/prose_paragraphs.py`:

* the declared section `## 1. The exact definitions` of the supplied report `source_material/ToDo/lean_to_add/aristotle_01/SUBSTRATE_LIGHTSPEED_REPORT.md`, with seven declared terms: `molar Planck constant`, `work anchor`, `work energy`, `tick`, `tick budget`, `cell duration and cell length` and `signal speed and refractive index`;
* eight definition questions (`Q1`–`Q8`) with their required fragments and source addresses;
* two unknown-term refusal controls (`QR1`, `QR2`) and four old controls (`O1`–`O4`);
* six marks (`Q1`–`Q6`);
* the minimum counts (`prose` 45, `yaml` 260, study manifests 259), the structured total 1,214 and the expected total 1,518.

## 2. The marks

Declared before the first run:

| mark | met when |
|---|---|
| **Q1** | The harvest holds the 7 new paragraph records with their declared terms and pattern, each with a gloss, address, pattern and source; the harvest holds at least 45 prose and 260 YAML records; 1,214 structured records stay intact and the total is 1,518. |
| **Q2** | Every record passes the live source check; the new records are re-extracted from the file on disk and every field agrees; a changed field fails the check. |
| **Q3** | All eight declared paragraph questions answer through the composition path with their required fragments and the prose source address named. |
| **Q4** | The earlier 1,510 records stay intact — 1,214 structured, the 38 prose records of Phases 303–306, every earlier study manifest and the witness — the four old answers keep their fragments, and both unknown terms refuse `no harvested definition`. |
| **Q5** | No float site is on the new path (`module_float_sites` returns `{}` for `prose_paragraphs.py` and `prose_paragraph_tasks.py`). |
| **Q6** | The Phase 302, 303, 304, 305 and 306 studies still hold 8 of 8, 6 of 6, 6 of 6, 6 of 6 and 6 of 6 marks, each with its stored measurement current. |

## 3. The shape and the reader

`reasoning/prose_paragraphs.py` reads one declared shape:

* **blockquoted labelled definitions**: inside the declared `## 1. The exact definitions` section, it matches `> **Definition N (term).** body`. It keeps the body on the label line and every later quoted line until the next definition label or the first non-quoted line. A quoted blank line separates paragraphs without ending the definition, quoted fence delimiters are skipped, and the quoted code lines and later quoted paragraph stay in the gloss. A non-quoted definition label is ignored, a quoted label outside the declared section is ignored, and the first non-quoted line ends the gloss. The address is the label's source line (`#l73` and so on) and the pattern is `paragraph:quoted-definition`.

`definition_harvest.py` adds the records as kind `prose`; `render_meaning` shows the gloss with the source address; `verify_harvest` rebuilds every record from the live files. The source digest and the freshness of the Phase 302, 303, 304, 305 and 306 stored measurements are stored beside the module digest.

The eight questions are:

| id | question | answered from |
|---|---|---|
| Q1 | `what is the molar Planck constant?` | `SUBSTRATE_LIGHTSPEED_REPORT.md#l73` |
| Q2 | `define the work anchor` | `SUBSTRATE_LIGHTSPEED_REPORT.md#l79` |
| Q3 | `what is work energy?` | `SUBSTRATE_LIGHTSPEED_REPORT.md#l85` |
| Q4 | `what does the tick mean` | `SUBSTRATE_LIGHTSPEED_REPORT.md#l87` |
| Q5 | `what is the tick budget?` | `SUBSTRATE_LIGHTSPEED_REPORT.md#l91` |
| Q6 | `what is the cell duration and cell length?` | `SUBSTRATE_LIGHTSPEED_REPORT.md#l94` |
| Q7 | `what is the signal speed and refractive index?` | `SUBSTRATE_LIGHTSPEED_REPORT.md#l102` |
| Q8 | `define the tick budget` | `SUBSTRATE_LIGHTSPEED_REPORT.md#l91` |

## 4. What came out

**6 of 6 marks met.** `prose_paragraph_report()` (stored in `reasoning/_data/prose_paragraphs_study.json`) reports:

| mark | result |
|---|---|
| **Q1** | Holds: 7 new records with their declared terms; 45 prose and 324 YAML records (262 studies, 1 witness) at the close of Phase 309; 1,214 structured records intact; total 1,583 (1,518 at this study's own close). |
| **Q2** | Holds: 1,583 of 1,583 records pass the live source check, 0 failed, 11 derivations re-derived; the 7 new records are re-extracted live and a changed field fails the check. |
| **Q3** | Holds: 8 of 8 paragraph questions answer with their declared fragments and the source address. |
| **Q4** | Holds: the earlier 1,510 records are intact; 4 of 4 old answers kept; both unknown terms refuse `no harvested definition`. |
| **Q5** | Holds: no float site in `reasoning/prose_paragraphs.py` or `reasoning/prose_paragraph_tasks.py`. |
| **Q6** | Holds: `NL_COMPOSITION_STUDY.md` reads 8 of 8 marks, `PROSE_DEFINITIONS_STUDY.md` reads 6 of 6, `LANGUAGE_SOURCES_STUDY.md` reads 6 of 6, `PROSE_SHAPES_STUDY.md` reads 6 of 6 and `PROSE_CODEBLOCKS_STUDY.md` reads 6 of 6, each stored measurement current. |

The answer is **yes** on the declared benchmark: the seven records are read with their continued quoted lines and paragraphs, with provenance; the harvest includes the supplied packing witness, plus this study's own manifest, and the earlier records stay unchanged.

`test_prose_paragraphs.py` has 27 tests covering the new records, their live check, the quoted-label shape (including quoted fence delimiters, the non-quoted stop and section scoping), the questions, the refusals, the old answers, exactness and the stored measurement.

## 5. What is not claimed

No Lean theorem or build is claimed this round. Lean is not installed here. The standing corpus checks, cache census, pinned takes and sign-off gates are held and not run. The paragraph reader reads the declared section and supplied report; it is not a general parser for definitions in every later paragraph, and it does not read a non-quoted label (Phase 308 extends the harvest to a general YAML scalar-path grammar by `YAML_GRAMMAR_STUDY.md`). A source edit changes the source digest, so the stored measurement is named stale until re-taken.

## 6. How another shape joins

A new shape is declared in `reasoning/prose_paragraph_tasks.py` with its source, section, pattern and terms, then read by the same extractor. Because the records join `definition_harvest.harvest()` as kind `prose`, the existing `what is`, `define` and `what does ... mean` shapes reach them without a new parser. The live check names any record whose quoted definition has moved or changed.

## 7. Re-running it

```bash
PYTHONPATH=src .venv/bin/python -m glm_universal.reasoning.prose_paragraphs
PYTHONPATH=src .venv/bin/python -m pytest src/glm_universal/tests/test_prose_paragraphs.py -q
PYTHONPATH=src .venv/bin/python src/GLM.py -q "what is the molar Planck constant?"
PYTHONPATH=src .venv/bin/python src/GLM.py -q "what is the signal speed and refractive index?"
```

The workspace interpreter is `.venv/bin/python`: the system `python3` has no PyYAML, so the study manifest and the language harvest cannot be read with it.
