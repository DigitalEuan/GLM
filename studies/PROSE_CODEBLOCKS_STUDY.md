# Prose definitions carried by code blocks — notation lines and fenced equation blocks

## Tier 0 — the coarse read

**Question.** Can the definition harvest read definitions carried by fenced code blocks — a notation block and labelled equation blocks — while keeping the earlier 1,498 records and the marks already held intact?

**Verdict.** Yes on the declared benchmark. The harvest now holds 1,510 records: the 1,214 structured records unchanged, 38 prose records (the 27 earlier records plus 11 new code-block records), and 259 YAML records (258 study manifests including this study's own, plus the supplied packing witness). The 11 new prose records are 8 notation-block lines from the canonical squares document and 3 fenced equation blocks from two supplied evidence READMEs. The eight declared questions answer with provenance; the two unknown terms refuse with the named gap; the four old answers and the marks of Phases 302, 303, 304 and 305 still hold. Phase 307 adds 7 later-paragraph prose records and its own manifest (`PROSE_PARAGRAPHS_STUDY.md`); Phase 308 adds 61 general YAML scalar-path records and its own manifest (`YAML_GRAMMAR_STUDY.md`); Phase 309 adds its own manifest (`SCHOOL_PHRASES_STUDY.md`), so the harvest now holds 1,583 records (1,214 structured, 45 prose and 324 YAML), and the 6 of 6 marks still hold.

**Deciding figure.** 6 of 6 marks met; 1,583 total records at the close of Phase 309 (1,214 structured, 45 prose and 324 YAML; 1,510 at this study's own close), 0 failed live source checks, 11 new records from three supplied prose sources, 8 of 8 questions answered with provenance, 2 of 2 unknown-term refusals kept, 4 of 4 old answers kept, no float site on the path, and the Phase 302 (8 of 8), 303 (6 of 6), 304 (6 of 6) and 305 (6 of 6) marks still hold.

**Recomputed by.** `glm_universal.reasoning.prose_codeblocks.prose_code_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 16 December 2026 (Phase 306; pre-registered before code).*

*Last altered 17 December 2026 (Phase 324: the notation source moves with the absorbed `squares_in_squares` item into `source_material/done/squares_in_squares`; the stored measurement is re-taken).*

*Last altered 16 December 2026 (Phase 310: the new `INDEFINITE_INTEGRAL_STUDY.md` manifest and the indefinite-integral form join the harvest; the live check now covers 1,583 records (1,214 structured, 45 prose and 324 YAML) and the stored measurement is re-taken).*

*Last altered 16 December 2026 (Phase 309: the new `SCHOOL_PHRASES_STUDY.md` manifest joins the harvest; the live check now covers 1,583 records and the stored measurement is re-taken. The spoken-power round is in `SCHOOL_PHRASES_STUDY.md`).*

*Last altered 16 December 2026 (Phase 308: 61 general YAML scalar-path records and this round's manifest join the harvest; the live check now covers 1,580 records and the stored measurement is re-taken. The general YAML grammar is in `YAML_GRAMMAR_STUDY.md`).*

*Last altered 16 December 2026 (Phase 307: 7 later-paragraph prose records and this round's manifest join the harvest; the live check now covers 1,518 records and the stored measurement is re-taken. The paragraph round is in `PROSE_PARAGRAPHS_STUDY.md`).*

*Last altered 16 December 2026 (Phase 306 review: the fenced equation reader now requires the declared `text` info string and ignores other fences; the test file reads 26 tests).*

*Last altered 16 December 2026 (Phase 306: the study records the notation-block and fenced-equation shapes and their measurement).*

## 0. What this document is

This study is Phase 306. Phase 305 read definition tables and plain-term colon bullets. Its open note named the remaining prose gap: definitions carried by code blocks or later paragraphs. This round declares two code-block shapes — a notation block and a fenced equation block introduced by a named statement — and measures whether they join the same harvest, composer and live check without changing the earlier 1,498 records or their marks. Later paragraphs and a general YAML grammar stay open.

## 1. What is pre-registered, before code

The declarations are in `reasoning/prose_code_tasks.py`, written before `reasoning/prose_codeblocks.py`:

* the notation block in the declared `### Appendix: the notation, in one block` section of `source_material/done/squares_in_squares/128-EXACT-SYSTEM-DEFINITION.md`, with eight declared terms: `K(n)`, `r(n)`, `L(S)`, `(c_i, s_i)`, `h_i`, `(p, q)`, `Q(d)` and `gate(S)`;
* the `## Definition` sections of two supplied evidence READMEs, `cent_compiler_v12/docs/evidence/bresenham/README.md` and `cent_compiler_v12/docs/evidence/nematic-q-tensor/README.md`, with three declared terms: `integer DDA member of the Bresenham error-accumulation family`, `one-tick floor delta-sigma reconstruction` and `symmetric traceless Q-tensor`;
* eight shape questions (`C1`–`C8`) with their required fragments and source addresses;
* two unknown-term refusal controls (`CR1`, `CR2`) and four old controls (`O1`–`O4`);
* six marks (`C1`–`C6`);
* the minimum counts (`prose` 38, `yaml` 259, study manifests 258), the structured total 1,214 and the expected total 1,510.

## 2. The marks

Declared before the first run:

| mark | met when |
|---|---|
| **C1** | The harvest holds the 11 new code-block records with their declared terms and patterns, each with a gloss, address, pattern and source; the harvest holds at least 38 prose and 259 YAML records; 1,214 structured records stay intact and the total is 1,510. |
| **C2** | Every record passes the live source check; the new records are re-extracted from the three files on disk and every field agrees; a changed field fails the check. |
| **C3** | All eight declared code-block questions answer through the composition path with their required fragments and the prose source address named. |
| **C4** | The earlier 1,498 records stay intact — 1,214 structured, the 27 prose records of Phases 303–305, every earlier study manifest and the witness — the four old answers keep their fragments, and both unknown terms refuse `no harvested definition`. |
| **C5** | No float site is on the new path (`module_float_sites` returns `{}` for `prose_codeblocks.py` and `prose_code_tasks.py`). |
| **C6** | The Phase 302, 303, 304 and 305 studies still hold 8 of 8, 6 of 6, 6 of 6 and 6 of 6 marks, each with its stored measurement current. |

## 3. The shapes and the reader

`reasoning/prose_codeblocks.py` reads two declared code-block shapes:

* **notation lines**: finds the declared section, enters its first fenced block and reads every line of the form `symbol  gloss` with two or more spaces between the symbol and the gloss. A single-character symbol is skipped because it would collide with an element-symbol alias (`n` and `c` are already nitrogen and carbon). The address is the source path with the line number (`#l518` and so on) and the pattern is `codeblock:notation-line`;
* **fenced equation blocks**: inside the declared `## Definition` section, takes the paragraph immediately before a fence whose info string is `text` and reads the named term from a statement ending `is` (after `The` or `A`, with an optional `declared`) or from `use the ...`; a fence with another info string is ignored. The fenced code is the gloss, the address is the opening fence line (`#l12`, `#l23` and so on) and the pattern is `codeblock:equation-definition`. The reader does not read fences outside the declared sections or infer a term from any other sentence.

`definition_harvest.py` adds the records as kind `prose`; `render_meaning` shows the gloss with the source address; `verify_harvest` rebuilds every record from the live files. The three source digests and the freshness of the Phase 302, 303, 304 and 305 stored measurements are stored beside the module digest.

The eight questions are:

| id | question | answered from |
|---|---|---|
| C1 | `what is K(n)?` | `128-EXACT-SYSTEM-DEFINITION.md#l518` |
| C2 | `what is r(n)?` | `128-EXACT-SYSTEM-DEFINITION.md#l519` |
| C3 | `what is gate(S)?` | `128-EXACT-SYSTEM-DEFINITION.md#l525` |
| C4 | `what is (c_i, s_i)?` | `128-EXACT-SYSTEM-DEFINITION.md#l521` |
| C5 | `what is (p, q)?` | `128-EXACT-SYSTEM-DEFINITION.md#l523` |
| C6 | `what is the integer DDA member of the Bresenham error-accumulation family?` | `bresenham/README.md#l12` |
| C7 | `what is the one-tick floor delta-sigma reconstruction?` | `bresenham/README.md#l23` |
| C8 | `what is the symmetric traceless Q-tensor?` | `nematic-q-tensor/README.md#l12` |

## 4. What came out

**6 of 6 marks met.** `prose_code_report()` (stored in `reasoning/_data/prose_codeblocks_study.json`) reports:

| mark | result |
|---|---|
| **C1** | Holds: 11 new records (8 notation-block lines and 3 fenced equation blocks) with their declared terms; 45 prose and 324 YAML records (262 studies, 1 witness) at the close of Phase 309; 1,214 structured records intact; total 1,583 (1,510 at this study's own close). |
| **C2** | Holds: 1,583 of 1,583 records pass the live source check, 0 failed, 11 derivations re-derived; the 11 new records are re-extracted live and a changed field fails the check. |
| **C3** | Holds: 8 of 8 code-block questions answer with their declared fragments and the source address. |
| **C4** | Holds: the earlier 1,498 records are intact; 4 of 4 old answers kept; both unknown terms refuse `no harvested definition`. |
| **C5** | Holds: no float site in `reasoning/prose_codeblocks.py` or `reasoning/prose_code_tasks.py`. |
| **C6** | Holds: `NL_COMPOSITION_STUDY.md` reads 8 of 8 marks, `PROSE_DEFINITIONS_STUDY.md` reads 6 of 6, `LANGUAGE_SOURCES_STUDY.md` reads 6 of 6 and `PROSE_SHAPES_STUDY.md` reads 6 of 6, each stored measurement current. |

The answer is **yes** on the declared benchmark: the 11 new records come from three supplied prose sources, including the canonical squares document and two supplied evidence READMEs. Each record carries its provenance, the harvest keeps the supplied packing witness, plus this study's own manifest, and the earlier records stay unchanged.

`test_prose_codeblocks.py` has 26 tests covering the new records, their live check, the `text` fence check, the questions, the refusals, the old answers, exactness and the stored measurement.

## 5. What is not claimed

No Lean theorem or build is claimed this round. Lean is not installed here. The standing corpus checks, cache census, pinned takes and sign-off gates are held and not run. The code-block reader reads the declared notation block and the declared `text` fences in the `## Definition` sections; it is not a general Markdown code-block parser, and it does not read definitions in later paragraphs or a general YAML grammar (Phase 307 extends the harvest to blockquoted definitions in later paragraphs by `PROSE_PARAGRAPHS_STUDY.md`; Phase 308 extends it to a general YAML scalar-path grammar by `YAML_GRAMMAR_STUDY.md`). A source edit changes a source digest, so the stored measurement is named stale until re-taken.

## 6. How another shape joins

A new shape is declared in `reasoning/prose_code_tasks.py` with its source, section, pattern and terms, then read by the same extractor. Because the records join `definition_harvest.harvest()` as kind `prose`, the existing `what is`, `define` and `what does ... mean` shapes reach them without a new parser. The live check names any record whose code block or notation line has moved or changed.

## 7. Re-running it

```bash
PYTHONPATH=src .venv/bin/python -m glm_universal.reasoning.prose_codeblocks
PYTHONPATH=src .venv/bin/python -m pytest src/glm_universal/tests/test_prose_codeblocks.py -q
PYTHONPATH=src .venv/bin/python src/GLM.py -q "what is K(n)?"
PYTHONPATH=src .venv/bin/python src/GLM.py -q "what is the symmetric traceless Q-tensor?"
```

The workspace interpreter is `.venv/bin/python`: the system `python3` has no PyYAML, so the study manifest and the language harvest cannot be read with it.
