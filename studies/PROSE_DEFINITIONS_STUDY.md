# Prose definitions in the meaning harvest — six definitions read from the supplied canonical system document

## Tier 0 — the coarse read

**Question.** Can the definition harvest read prose definitions from a supplied canonical document, with the quoted sentence, its address and a live source check, and compose them through the same natural-language path without changing the structured meanings already held?

**Verdict.** Yes on the declared benchmark. One declared supplied document gives six prose definitions — `packing`, `legality`, `state`, `side`, `rational spinor` and `deficit` — each with the quoted defining sentence, the corpus address of its sentence, its pattern and a live source check from the file as supplied. The six declared questions compose those definitions through the same path; the structured harvest stays at 1,213 records and the 8 of 8 marks of Phase 302 still hold. The harvest now holds 1,219 records from 13 source groups.

**Deciding figure.** 6 of 6 marks met; 6 prose definitions from one declared source, 1,219 total records (1,213 structured and 6 prose), 0 failed live source checks, 6 of 6 prose questions answered with provenance, 1 of 1 unknown-term refusal kept, 3 of 3 old answers kept, and 8 of 8 Phase 302 marks still hold.

**Recomputed by.** `glm_universal.reasoning.prose_definitions.prose_definition_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Created 16 December 2026 (Phase 303; pre-registered before code).*

## 0. What this document is

This study is Phase 303. It takes the open note left by Phase 302: the meaning harvest read declared structured sources only, not prose definitions. The round adds one bounded prose source, a supplied canonical system definition, and measures whether its definitions enter the same harvest and composing path with provenance.

## 1. What is pre-registered, before code

The declarations are in `reasoning/prose_definition_tasks.py`, written before `reasoning/prose_definitions.py`:

* the one declared prose source: `source_material/ToDo/squares_in_squares/128-EXACT-SYSTEM-DEFINITION.md`, read as supplied;
* the six terms: `packing`, `legality`, `state`, `side`, `rational spinor` and `deficit`;
* the two terms read by copula/opening pattern (`packing`, `legality`) and the four read by explicit `Definition N (term)` labels;
* six definition questions (`Q1`–`Q6`) with their required fragments;
* one unknown-term refusal control (`R1`) and three old structured controls (`O1`–`O3`);
* six marks (`P1`–`P6`);
* the minimum prose count, the structured total 1,213 and the expected total 1,219.

## 2. The marks

Declared before the first run:

| mark | met when |
|---|---|
| **P1** | The harvest holds at least the six declared prose records from the declared source; each has a gloss, a sentence address, a pattern and a source, and the structured records are still complete. |
| **P2** | Every record passes the live source check; the prose records are re-extracted from the file on disk, and a changed field fails the check. |
| **P3** | All six declared prose questions answer through the composition path with their required fragments and with the prose source named. |
| **P4** | The 1,213 structured records stay intact and the three old structured answers keep their fragments; the unknown term still refuses with the named gap. |
| **P5** | No float site is on the prose path (`module_float_sites` returns `{}` for the prose module and its tasks module). |
| **P6** | The Phase 302 composition benchmark still holds 8 of 8 marks and its stored measurement is current. |

## 3. The prose harvest

`reasoning/prose_definitions.py` reads the declared document through the corpus reader, so each definition carries the sentence address the rest of the system uses:

* a `**Definition N (term).**` label names the term and its defining sentences in the same paragraph give the gloss;
* a declared copula term is found by the reader's own `match_pattern`, with its pattern and strength.

The file is read as supplied and never written. `definition_harvest.py` adds these records as kind `prose`; `render_meaning` shows the gloss, pattern and source, and `verify_harvest` rebuilds every record from the live file. The six records are:

| term | pattern | sentence address |
|---|---|---|
| `packing` | `copula:is` | `128-EXACT-SYSTEM-DEFINITION.md#p6.s0` |
| `legality` | `copula:is` | `128-EXACT-SYSTEM-DEFINITION.md#p6.s1` |
| `state` | `label:Definition 1` | `128-EXACT-SYSTEM-DEFINITION.md#p10.s0` |
| `side` | `label:Definition 2` | `128-EXACT-SYSTEM-DEFINITION.md#p12.s0` |
| `rational spinor` | `label:Definition 3` | `128-EXACT-SYSTEM-DEFINITION.md#p21.s0` |
| `deficit` | `label:Definition 4` | `128-EXACT-SYSTEM-DEFINITION.md#p34.s0` |

## 4. What came out

**6 of 6 marks met.** `prose_definition_report()` (stored in `reasoning/_data/prose_definitions_study.json`, current with the module and source digests) reports:

| mark | result |
|---|---|
| **P1** | Holds: 6 prose records with gloss, address, pattern and source; 1,213 structured records complete (total 1,219). |
| **P2** | Holds: 1,219 of 1,219 records pass the live source check, 0 failed, 11 derivations re-derived; a changed prose field fails the check. |
| **P3** | Holds: 6 of 6 prose questions answer with their declared fragments and the source address, including `what is a packing?` and `what is the side?`. |
| **P4** | Holds: 1,213 structured records match their declared counts; 3 of 3 old answers kept; the unknown term refuses `no harvested definition`. |
| **P5** | Holds: no float site in `reasoning/prose_definitions.py` or `reasoning/prose_definition_tasks.py`. |
| **P6** | Holds: `NL_COMPOSITION_STUDY.md` still reads 8 of 8 marks with its stored measurement current (now 1,219 records from 13 source groups). |

`test_prose_definitions.py` has 17 tests.

The answer for `what is a packing?` through the existing router is:

```
packing: prose definition (copula:is): A packing is a finite set of unit squares, each given by a centre `(x_i, y_i)` and a spinor `u_i = (c_i, s_i) = (cos θ_i, sin θ_i)`.; harvested: prose:source_material/ToDo/squares_in_squares/128-EXACT-SYSTEM-DEFINITION.md#p6.s0
```

## 5. What is not claimed

No Lean theorem or build is claimed this round. Lean is not installed here. The standing corpus checks, cache census, pinned takes and sign-off gates are held and not run. The prose harvest covers one declared supplied document and sentence-level definitions; it is not a general parser for every prose document. A definition continued in a code block or a later paragraph is not captured beyond the defining sentences of its paragraph. The file's digest and the module digest are stored, so a stale reading is named.

## 6. How another prose source joins

A new prose source is added as a declaration in `reasoning/prose_definition_tasks.py` with its terms and required questions, then read by the same extractor. Because the prose records join `definition_harvest.harvest()`, the existing `what is`, `define` and `what does ... mean` shapes reach them without a new parser. The live check names any record whose source sentence has moved or changed.

## 7. Re-running it

```bash
PYTHONPATH=src python3 -m glm_universal.reasoning.prose_definitions
PYTHONPATH=src python3 -m pytest src/glm_universal/tests/test_prose_definitions.py -q
PYTHONPATH=src python3 src/GLM.py -q "what is a packing?"
```
