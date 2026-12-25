# YAML non-scalar nodes — mappings and sequences read as records

## Tier 0 — the coarse read

**Question.** Can the definition harvest read every non-scalar node below the root of the supplied `LEECHLEAN_STUDY.yaml` — each mapping and each sequence, including the empty collections that produce no scalar leaf — as one record with its node kind and child count, while keeping the earlier 1,662 records and the marks already held intact?

**Verdict.** The harvest now holds 1,703 records: the 1,214 structured records intact, 45 prose records and 444 YAML records (265 studies, 1 witness, 61 scalar paths, 75 slice scalars, 2 slice aliases, and 40 new non-scalar node records from `LEECHLEAN_STUDY.yaml`: 14 mappings and 26 sequences, of which 18 are empty sequences). The eight declared questions answer with their declared fragments and the source address; both unknown terms refuse `no harvested definition`; the four old answers and the marks of Phases 302 to 310 and Phase 316 still hold.

**Deciding figure.** 6 of 6 marks met; 1,703 total records (1,214 structured, 45 prose and 444 YAML), 0 failed live source checks, 40 non-scalar nodes from one supplied YAML document (14 mappings and 26 sequences, 18 empty), 8 of 8 questions answered with provenance, 2 of 2 unknown-term refusals kept, 4 of 4 old answers kept, no float site on the path, and the Phase 302 (8 of 8), 303 (6 of 6), 304 (6 of 6), 305 (6 of 6), 306 (6 of 6), 307 (6 of 6), 308 (6 of 6), 309 (6 of 6), 310 (6 of 6) and 316 (6 of 6) marks still hold.

**Recomputed by.** `glm_universal.reasoning.yaml_nodes.yaml_nodes_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 17 December 2026 (Phase 318; pre-registered before code).*

*Last altered 17 December 2026 (Phase 318: the study records the YAML non-scalar node slice and its measurement).*

*Last altered 17 December 2026 (Phase 318 review: N1 states and checks the declared document order).*

## 0. What this document is

This study is Phase 318. Phase 308 read one supplied YAML document by a general grammar over mappings, sequences and scalar leaves, and left non-scalar nodes as an open gap: an empty collection had no scalar leaf and produced no record. Phase 316 read anchors and aliases over a declared slice of a second supplied YAML document and left YAML tags and non-scalar nodes open. The task card `Q-001` asks which gap comes next: tags or non-scalar nodes. This round takes non-scalar nodes, because the supplied YAML documents have empty collections but no explicit tags. Tags remain a named open gap.

## 1. What is pre-registered, before code

The declarations are in `reasoning/yaml_node_tasks.py`, written before `reasoning/yaml_nodes.py`:

* the declared supplied document `source_material/ToDo/leechlean/2_LEECHLEAN_STUDY/LEECHLEAN_STUDY.yaml`, with the 40 non-scalar nodes below the root declared in document order (14 mappings and 26 sequences, 18 of them empty sequences);
* the grammar: each mapping and each sequence below the root is one record; its YAML path is the term and address; its gloss names the kind and the child count; the root document node itself is not a record; scalar leaves remain the Phase 308 records;
* eight definition questions (`N1`–`N8`) with their required fragments and source addresses;
* two unknown-term refusal controls (`NR1`, `NR2`) and four old controls (`O1`–`O4`);
* six marks (`N1`–`N6`);
* the minimum counts (`prose` 45, `yaml` 444, study manifests 265), the structured total 1,214 and the expected total 1,703.

## 2. The marks

Declared before the first run:

| mark | met when |
|---|---|
| **N1** | The harvest holds the 40 new non-scalar records in document order with their declared terms and pattern, each with a gloss, address, pattern, source and facets for YAML path, node kind, child count and emptiness; the harvest holds at least 45 prose and 444 YAML records, 265 study manifests, 1,214 structured records and 1,703 total records. |
| **N2** | Every record passes the live source check; the new records are re-extracted from the YAML file on disk and every field agrees; a changed field fails the check. |
| **N3** | All eight declared YAML node questions answer through the composition path with their required fragments and the YAML source address named, including an empty sequence, a non-empty mapping and a mapping inside a sequence. |
| **N4** | The earlier 1,662 records stay intact — 1,214 structured, the 45 prose records of Phases 303–307, the earlier study manifests, the witness, the 61 scalar-path records of Phase 308 and the 77 slice records of Phase 316 — the four old answers keep their fragments, and both unknown terms refuse `no harvested definition`. |
| **N5** | No float site is on the new path (`module_float_sites` returns `{}` for `yaml_nodes.py` and `yaml_node_tasks.py`). |
| **N6** | The Phase 302 to 310 and Phase 316 studies still hold 8 of 8, 6 of 6, 6 of 6, 6 of 6, 6 of 6, 6 of 6, 6 of 6, 6 of 6, 6 of 6 and 6 of 6 marks, each with its stored measurement current. |

## 3. The grammar and the reader

`reasoning/yaml_nodes.py` reads the declared document with `yaml.compose` and `yaml.BaseLoader`, so every scalar stays exact text and no float is built (D7).

* **mapping**: one record, with gloss `mapping with N entry` or `mapping with N entries`, path `<source>#<yaml path>`, pattern `yaml:non-scalar`, and facets for `yaml_path`, `yaml_type` (`mapping`), `yaml_size` (`N`) and `yaml_empty` (`no`);
* **sequence**: one record, with gloss `sequence with N item` or `sequence with N items`, path `<source>#<yaml path>`, pattern `yaml:non-scalar`, and facets for `yaml_path`, `yaml_type` (`sequence`), `yaml_size` (`N`) and `yaml_empty` (`yes` when `N` is 0, otherwise `no`);
* **root**: the document root is not a record, so every term has a real YAML path and an address `<source>#<path>`.

`definition_harvest.py` adds the records as kind `yaml`; `render_meaning` shows the node kind and count with the YAML path and source address; `verify_harvest` rebuilds every record from the live files. The source digest and the freshness of the earlier stored measurements are stored beside the module digest.

The eight questions are:

| id | question | answered from |
|---|---|---|
| N1 | `what is controls?` | `LEECHLEAN_STUDY.yaml#controls` |
| N2 | `what is file_refs?` | `LEECHLEAN_STUDY.yaml#file_refs` |
| N3 | `what is file_refs.wheel?` | `LEECHLEAN_STUDY.yaml#file_refs.wheel` |
| N4 | `what is directives?` | `LEECHLEAN_STUDY.yaml#directives` |
| N5 | `what is layer?` | `LEECHLEAN_STUDY.yaml#layer` |
| N6 | `what is marks.declared?` | `LEECHLEAN_STUDY.yaml#marks.declared` |
| N7 | `what is sections?` | `LEECHLEAN_STUDY.yaml#sections` |
| N8 | `define sections[0]` | `LEECHLEAN_STUDY.yaml#sections[0]` |

## 4. What came out

**6 of 6 marks met.** `yaml_nodes_report()` (stored in `reasoning/_data/yaml_nodes_study.json`) reports:

| mark | result |
|---|---|
| **N1** | met: 40 non-scalar records in document order with their declared paths; 45 prose and 444 YAML records (265 studies, 1 witness, 61 scalar paths, 75 slice scalars, 2 slice aliases, 40 non-scalar nodes); 1,214 structured records intact; total 1,703. |
| **N2** | met: 1,703 of 1,703 records pass the live source check, 0 failed, 11 derivations re-derived; the 40 new records are re-extracted live and a changed field fails the check. |
| **N3** | met: 8 of 8 YAML node questions answer with their declared fragments and the source address, including `controls`, `file_refs`, `file_refs.wheel` and `sections[0]`. |
| **N4** | met: the earlier 1,662 records are intact; 4 of 4 old answers kept; both unknown terms refuse `no harvested definition`. |
| **N5** | met: no float site in `reasoning/yaml_nodes.py` or `reasoning/yaml_node_tasks.py`. |
| **N6** | met: the Phase 302 (8 of 8), 303 (6 of 6), 304 (6 of 6), 305 (6 of 6), 306 (6 of 6), 307 (6 of 6), 308 (6 of 6), 309 (6 of 6), 310 (6 of 6) and 316 (6 of 6) studies read their declared marks, each stored measurement current. |

`test_yaml_nodes.py` has 25 tests covering the new records, their live check, the node shape, the questions, the refusals, the old answers, exactness and the stored measurement.

## 5. What is not claimed

No Lean theorem or build is claimed this round. Lean is not installed here. The standing corpus checks, cache census, pinned takes and sign-off gates are held and not run. The reader claims non-scalar nodes in one declared supplied document; it does not claim YAML tags, anchors beyond the Phase 316 slice, aliases beyond that slice, other YAML documents, or reading string content as nested YAML. The supplied YAML documents inspected for this round carry no explicit tags, so tags stay open. A source edit changes the source digest, so the stored measurement is named stale until re-taken.

## 6. Re-running it

```bash
PYTHONPATH=src .venv/bin/python -m glm_universal.reasoning.yaml_nodes
PYTHONPATH=src .venv/bin/python -m pytest src/glm_universal/tests/test_yaml_nodes.py -q
PYTHONPATH=src .venv/bin/python src/GLM.py -q "what is controls?"
PYTHONPATH=src .venv/bin/python src/GLM.py -q "what is file_refs?"
```

The workspace interpreter is `.venv/bin/python`: the system `python3` has no PyYAML, so the study manifest and the language harvest cannot be read with it.
