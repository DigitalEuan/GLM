# YAML anchors and aliases — a declared slice read with shared nodes

## Tier 0 — the coarse read

**Question.** Can the definition harvest read a declared two-record slice of a supplied YAML document that uses anchors and aliases — recording each unique scalar leaf once, recording each alias path without duplicating the aliased scalars, and naming the anchor — while keeping the earlier 1,584 records and the marks already held intact?

**Verdict.** The harvest now holds 1,662 records: the 1,214 structured records intact, 45 prose records and 403 YAML records (264 studies, 1 witness, 61 scalar paths, 75 slice scalars, 2 slice aliases, and 77 new records from the declared slice: 75 scalar records and 2 alias records). The eight declared questions answer with their declared fragments and the source address, including both alias paths; both unknown terms refuse `no harvested definition`; the four old answers and the marks of Phases 302 to 310 still hold.

**Deciding figure.** 6 of 6 marks met; 1,662 total records (1,214 structured, 45 prose and 403 YAML), 0 failed live source checks, 75 scalar leaves and 2 alias paths from two records of one supplied YAML document, 8 of 8 questions answered with provenance, 2 of 2 unknown-term refusals kept, 4 of 4 old answers kept, no float site on the path, and the Phase 302 (8 of 8), 303 (6 of 6), 304 (6 of 6), 305 (6 of 6), 306 (6 of 6), 307 (6 of 6), 308 (6 of 6), 309 (6 of 6) and 310 (6 of 6) marks still hold.

**Recomputed by.** `glm_universal.reasoning.yaml_aliases.yaml_aliases_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 17 December 2026 (Phase 316; pre-registered before code).*

*Last altered 17 December 2026 (Phase 316: the study records the YAML anchors-and-aliases slice and its measurement).*

## 0. What this document is

This study is Phase 316. Phase 308 read one declared YAML document by a general grammar over mappings, sequences and scalar leaves. It named the open gap: YAML tags, anchors, aliases and non-scalar nodes were not harvested, and the general grammar read one declared source. This round takes anchors and aliases over a declared slice of a second supplied YAML document.

## 1. What is pre-registered, before code

The declarations are in `reasoning/yaml_alias_tasks.py`, written before `reasoning/yaml_aliases.py`:

* the declared supplied document `source_material/ToDo/leechlean/2_LEECHLEAN_STUDY/INTAKE_snapshot.yaml`, with the declared slice `items[11]` (`devops_ladder`) and `items[12]` (`GLM_Pipeline_Kit`);
* the 75 declared scalar paths and the 2 declared alias paths (`items[11].evidence` aliases `items[11].studies` under anchor `id001`; `items[12].evidence` aliases `items[12].studies` under anchor `id002`);
* the grammar: mappings join keys with `.`, sequences join indices with `[i]`, each unique scalar leaf is one record, and each alias path is one alias record with its target path and anchor name; no scalar record is made under an alias path;
* eight definition questions (`A1`–`A8`) with their required fragments and source addresses;
* two unknown-term refusal controls (`AR1`, `AR2`) and four old controls (`O1`–`O4`);
* six marks (`A1`–`A6`);
* the minimum counts (`prose` 45, `yaml` 403, study manifests 264), the structured total 1,214 and the expected total 1,662.

## 2. The marks

Declared before the first run:

| mark | met when |
|---|---|
| **A1** | The harvest holds the 75 new scalar-path records and the 2 new alias records with their declared terms and patterns, each with a gloss, address, pattern, source and at least two facets; the alias records name their target path and anchor; no scalar record sits under an alias path; the harvest holds at least 45 prose and 403 YAML records, 264 study manifests, 1,214 structured records and 1,662 total records. |
| **A2** | Every record passes the live source check; the new records are re-extracted from the YAML file on disk and every field agrees; a changed field fails the check. |
| **A3** | All eight declared YAML questions answer through the composition path with their required fragments and the YAML source address named, including both alias paths. |
| **A4** | The earlier 1,584 records stay intact — 1,214 structured, the 45 prose records of Phases 303–307, the earlier study manifests, the witness and the 61 scalar-path records of Phase 308 — the four old answers keep their fragments, and both unknown terms refuse `no harvested definition`. |
| **A5** | No float site is on the new path (`module_float_sites` returns `{}` for `yaml_aliases.py` and `yaml_alias_tasks.py`). |
| **A6** | The Phase 302 to 310 studies still hold 8 of 8, 6 of 6, 6 of 6, 6 of 6, 6 of 6, 6 of 6, 6 of 6, 6 of 6 and 6 of 6 marks, each with its stored measurement current. |

## 3. The grammar and the reader

`reasoning/yaml_aliases.py` reads the declared slice with `yaml.compose` and `yaml.BaseLoader`, so every scalar is kept as its exact text and no float is built (D7). `yaml.parse` supplies the anchor names.

* **mapping**: each key is joined to its parent path with `.` and its value is read;
* **sequence**: each item is joined to its parent path with `[index]` and its value is read;
* **scalar leaf**: one record, with the YAML path as the term (normalised), the value as the gloss, the address `<source>#<path>`, the pattern `yaml:slice-scalar`, and facets for the YAML path and scalar type;
* **alias**: when a node has already been seen, one record with the alias path as the term, the gloss `alias of <target>`, the address `<source>#<path>`, the pattern `yaml:slice-alias`, and facets for the YAML path, alias type, target path and anchor name. The traversal does not descend into the alias, so the aliased scalars are recorded once under their target path.

`definition_harvest.py` adds the records as kind `yaml`; `render_meaning` shows the value with its YAML path and source address; `verify_harvest` rebuilds every record from the live files. The source digest and the freshness of the Phase 302 to 310 stored measurements are stored beside the module digest.

The eight questions are:

| id | question | answered from |
|---|---|---|
| A1 | `what is items[11].id?` | `INTAKE_snapshot.yaml#items[11].id` |
| A2 | `what is items[11].offers?` | `INTAKE_snapshot.yaml#items[11].offers` |
| A3 | `what is items[11].evidence?` | `INTAKE_snapshot.yaml#items[11].evidence` |
| A4 | `what is items[12].id?` | `INTAKE_snapshot.yaml#items[12].id` |
| A5 | `what is items[12].studies[1]?` | `INTAKE_snapshot.yaml#items[12].studies[1]` |
| A6 | `what is items[12].evidence?` | `INTAKE_snapshot.yaml#items[12].evidence` |
| A7 | `define items[12].stage` | `INTAKE_snapshot.yaml#items[12].stage` |
| A8 | `what is items[12].parts[2].note?` | `INTAKE_snapshot.yaml#items[12].parts[2].note` |

## 4. What came out

**6 of 6 marks met.** `yaml_aliases_report()` (stored in `reasoning/_data/yaml_aliases_study.json`) reports:

| mark | result |
|---|---|
| **A1** | met: 75 scalar records and 2 alias records with their declared paths; 45 prose and 403 YAML records (264 studies, 1 witness, 61 scalar paths, 75 slice scalars, 2 slice aliases); 1,214 structured records intact; total 1,662. |
| **A2** | met: 1,662 of 1,662 records pass the live source check, 0 failed, 11 derivations re-derived; the 77 new records are re-extracted live and a changed field fails the check. |
| **A3** | met: 8 of 8 YAML questions answer with their declared fragments and the source address, including both alias paths. |
| **A4** | met: the earlier 1,584 records are intact; 4 of 4 old answers kept; both unknown terms refuse `no harvested definition`. |
| **A5** | met: no float site in `reasoning/yaml_aliases.py` or `reasoning/yaml_alias_tasks.py`. |
| **A6** | met: the Phase 302 (8 of 8), 303 (6 of 6), 304 (6 of 6), 305 (6 of 6), 306 (6 of 6), 307 (6 of 6), 308 (6 of 6), 309 (6 of 6) and 310 (6 of 6) studies read their marks, each stored measurement current. |

`test_yaml_aliases.py` covers the new records, their live check, the alias shape, the questions, the refusals, the old answers, exactness and the stored measurement.

## 5. What is not claimed

No Lean theorem or build is claimed this round. Lean is not installed here. The standing corpus checks, cache census, pinned takes and sign-off gates are held and not run. The grammar reads the declared two-record slice only; it does not claim to read YAML tags, non-scalar nodes, the rest of the 45-item file or every YAML document in the tree, and it reads no string content as nested YAML. A source edit changes the source digest, so the stored measurement is named stale until re-taken.

## 6. Re-running it

```bash
PYTHONPATH=src .venv/bin/python -m glm_universal.reasoning.yaml_aliases
PYTHONPATH=src .venv/bin/python -m pytest src/glm_universal/tests/test_yaml_aliases.py -q
PYTHONPATH=src .venv/bin/python src/GLM.py -q "what is items[11].evidence?"
PYTHONPATH=src .venv/bin/python src/GLM.py -q "what is items[12].studies[1]?"
```

The workspace interpreter is `.venv/bin/python`: the system `python3` has no PyYAML, so the study manifest and the language harvest cannot be read with it.
