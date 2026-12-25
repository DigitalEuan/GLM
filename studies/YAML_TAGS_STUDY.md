# YAML tags — the supplied documents carry no explicit tags

## Tier 0 — the coarse read

**Question.** How should YAML tags be read when the supplied documents carry no explicit tags — do any of the 50 supplied YAML files under `source_material/` carry an explicit tag, and can the harvest record that zero with a scanner proved by positive and negative controls while keeping the earlier 1,703 records and marks intact?

**Verdict.** No supplied document carries an explicit tag. All 50 files (2 under `ToDo/`, 47 under `done/` and the ledger `INTAKE.yaml`; at least 78,890 lines) parse with `yaml.BaseLoader` and yield 0 explicit tag events and 0 parse errors; the scanner finds the declared tags on all 7 positive controls and none on all 5 negative controls, so the zero is measured and not a scanner failure. The round adds no tag record and no `yaml:tag` pattern record: the harvest holds 1,704 records (1,214 structured, 45 prose and 445 YAML: 266 studies, 1 witness, 61 scalar paths, 75 slice scalars, 2 slice aliases and 40 non-scalar nodes). All 6 of 6 marks hold; the four old answers and the marks of Phases 302 to 310, 316 and 318 still hold; and `Q-004` is answered.

**Deciding figure.** 6 of 6 marks met; 50 supplied YAML files read (2 ToDo, 47 done, 1 ledger; at least 78,890 lines) with 0 parse errors and 0 explicit tag events; 7 of 7 positive controls and 5 of 5 negative controls pass; 1,704 total records (1,214 structured, 45 prose and 445 YAML), 0 failed live source checks, 0 `yaml:tag` records, 2 of 2 unknown-term refusals kept, 4 of 4 old answers kept, no float site on the path, and the Phase 302 (8 of 8), 303 (6 of 6), 304 (6 of 6), 305 (6 of 6), 306 (6 of 6), 307 (6 of 6), 308 (6 of 6), 309 (6 of 6), 310 (6 of 6), 316 (6 of 6) and 318 (6 of 6) marks still hold.

**Recomputed by.** `glm_universal.reasoning.yaml_tags.yaml_tags_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 17 December 2026 (Phase 319; pre-registered before code).*

*Last altered 17 December 2026 (Phase 324: the absorbed `squares_in_squares` item moves 31 supplied YAML files from `ToDo/` to `done/`, so the census reads 2 `ToDo`, 47 `done` and 1 ledger and T1's bucket floors follow the filing move; the total 50, line floor 78,890, 0 parse errors and 0 tags are unchanged).*

*Last altered 17 December 2026 (Phase 319: the study records the YAML tags census and its measurement).*

*Last altered 17 December 2026 (Phase 320 review: the line count is stated as the declared minimum, because the ledger INTAKE.yaml grows with each intake record).*

## 0. What this document is

This study is Phase 319. Phase 308 read scalar leaves of a supplied YAML document, Phase 316 read anchors and aliases over a declared slice of a second one, and Phase 318 read the non-scalar nodes of the first. All three left YAML tags open, recorded as `Q-004` in `WORK.yaml`: how should YAML tags be read when the supplied documents carry no explicit tags? This round inspects every supplied YAML file before it builds a reader, declares the marks and controls before code, and records the evidence.

## 1. What is pre-registered, before code

The declarations are in `reasoning/yaml_tag_tasks.py`, written before `reasoning/yaml_tags.py`:

* the supplied tree `source_material/`, every `.yaml` and `.yml` file under it: declared at least 50 files (2 under `ToDo/`, 47 under `done/`, and the ledger `source_material/INTAKE.yaml`), at least 78,890 lines, and 0 parse errors;
* the reader: `yaml.parse(text, Loader=yaml.BaseLoader)` over each file; every event with a non-null `tag` is an explicit tag, recorded with its file, line, column, event name and tag; a parse error is recorded and fails T1; the reserved pattern name is `yaml:tag`;
* 7 positive controls (scalar str, scalar int, local tag, sequence, mapping, mapping key, root mapping) with their expected tags, and 5 negative controls (implicit types, anchor and alias, quoted and comment tag-like text, block sequence, literal block with tag-like text) with expected count 0;
* 2 unknown-term refusal controls (`TR1`, `TR2`) and 4 old controls (`O1`–`O4`);
* six marks (`T1`–`T6`);
* the minimum counts (`prose` 45, `yaml` 445, study manifests 266), the structured total 1,214, the expected total 1,704 and the prior total 1,703.

## 2. The marks

Declared before the first run:

| mark | met when |
|---|---|
| **T1** | The census reads at least 50 supplied YAML files (at least 2 under `ToDo/`, at least 47 under `done/` and the ledger `INTAKE.yaml`), with 0 parse errors and at least 78,890 lines, and the source digest of the supplied set is non-empty. |
| **T2** | No supplied file carries an explicit tag: 0 explicit tag events, 0 files with tags, and 0 `yaml:tag` records in the harvest; the harvest holds at least 45 prose and 445 YAML records, 266 study manifests, 1,214 structured records and 1,704 total records, with the 61 scalar paths, 75 slice scalars, 2 slice aliases and 40 non-scalar nodes unchanged; this round adds no record. |
| **T3** | The scanner is proved by its controls: all 7 positive controls yield their declared tags with a line and a column, and all 5 negative controls yield 0 tags. |
| **T4** | The earlier 1,703 records stay intact — 1,214 structured, the 45 prose records of Phases 303–307 (6, 6, 15, 11 and 7), and the 444 prior YAML records (265 study manifests, 1 witness, 61 scalar paths, 75 slice scalars, 2 slice aliases and 40 non-scalar nodes) — all 1,704 records pass the live source check and a changed field fails it, the four old answers keep their fragments, and both unknown terms refuse `no harvested definition`. |
| **T5** | No float site is on the new path (`module_float_sites` returns `{}` for `yaml_tags.py` and `yaml_tag_tasks.py`). |
| **T6** | The Phase 302 to 310, 316 and 318 studies still hold 8 of 8 and 6 of 6 marks respectively, each with its stored measurement current. |

**T1 amendment, 17 December 2026 (Phase 324).** The supplied `squares_in_squares` item is absorbed and filed in `source_material/done/squares_in_squares`, so its 31 supplied YAML files move from `ToDo/` to `done/`. The census total stays 50 files; the bucket floors change from (33 `ToDo`, 16 `done`) to (2 `ToDo`, 47 `done`), and the ledger, line floor 78,890, 0 parse errors and 0 explicit tags are unchanged. The amendment records the filing move; it does not change what the census measures.

## 3. The grammar and the reader

`reasoning/yaml_tags.py` scans the supplied tree with `yaml.parse` and `yaml.BaseLoader`, so every scalar stays exact text and no float is built (D7).

* **explicit tag**: every parse event whose `tag` is not `None` from `yaml.parse(text, Loader=yaml.BaseLoader)`, recorded as `(line, column, event, tag)` with `line` and `column` counted from 1; events without a tag attribute or with `tag` equal to `None` are implicit and are not records;
* **census**: `scan_supplied()` reads every `.yaml` and `.yml` file under `source_material/`, classifies each as `ToDo`, `done`, `ledger` or `other`, counts its lines and bytes, and records any parse error; `tag_count`, `files_with_tags` and `tag_events` report the explicit tags found;
* **controls**: `explicit_tags(text)` returns the tag rows of one YAML text; the 7 positive controls and 5 negative controls run through it on every report;
* **no new record**: `extract_records()` returns an empty tuple, because the supplied documents carry no explicit tag; the reserved pattern `yaml:tag` matches no harvested record.

The positive controls show that the scanner finds the declared tags; the negative controls show that it finds none, so the zero is measured and not a scanner failure.

`definition_harvest.py` and the language modules keep the earlier records unchanged; the earlier language modules and `yaml_tags.py` cover the new files in their `_SOURCES` digests. The source digest of the study covers the paths and bytes of all supplied YAML files, so an edited supplied file names the stored measurement stale until re-taken.

## 4. What came out

**6 of 6 marks met.** `yaml_tags_report()` (stored in `reasoning/_data/yaml_tags_study.json`) reports:

| mark | result |
|---|---|
| **T1** | met: 50 supplied YAML files read (2 `ToDo`, 47 `done`, 1 ledger), at least 78,890 lines, 0 parse errors, non-empty source digest. |
| **T2** | met: 0 explicit tag events, 0 files with tags, 0 `yaml:tag` records; the harvest holds 45 prose and 445 YAML records (266 studies, 1 witness, 61 scalar paths, 75 slice scalars, 2 slice aliases, 40 non-scalar nodes, 0 tags), 1,214 structured records and 1,704 total records; no record is added. |
| **T3** | met: 7 of 7 positive controls yield their declared tags; 5 of 5 negative controls yield 0 tags. |
| **T4** | met: the earlier 1,703 records are intact; 1,704 of 1,704 records pass the live source check, 0 failed, 11 derivations re-derived; 4 of 4 old answers kept; both unknown terms refuse `no harvested definition`. |
| **T5** | met: no float site in `reasoning/yaml_tags.py` or `reasoning/yaml_tag_tasks.py`. |
| **T6** | met: the Phase 302 (8 of 8), 303 (6 of 6), 304 (6 of 6), 305 (6 of 6), 306 (6 of 6), 307 (6 of 6), 308 (6 of 6), 309 (6 of 6), 310 (6 of 6), 316 (6 of 6) and 318 (6 of 6) studies read their declared marks, each stored measurement current. |

`test_yaml_tags.py` has 30 tests covering the census, the zero tags, the positive and negative controls, the harvest counts, the live check, the old answers, the refusals, exactness and the stored measurement.

## 5. What is not claimed

No Lean theorem or build is claimed this round. Lean is not installed here. The standing corpus checks, cache census, pinned takes and sign-off gates are held and not run. The census claims only the supplied YAML files present under `source_material/` at this round: it does not claim that YAML tags would be read as records if a later supplied document carried one, and it adds no reader for tags. The `yaml:tag` pattern name is reserved, not used. A source edit changes the source digest, so the stored measurement is named stale until re-taken. `Q-004` is answered as: the supplied documents carry no explicit tag, so no tag reading is built and a tag reader waits until a supplied document carries one.

## 6. Re-running it

```bash
PYTHONPATH=src .venv/bin/python -m glm_universal.reasoning.yaml_tags
PYTHONPATH=src .venv/bin/python -m pytest src/glm_universal/tests/test_yaml_tags.py -q
PYTHONPATH=src .venv/bin/python -m glm_universal.corpus.study_manifest --check
```

The workspace interpreter is `.venv/bin/python`: the system `python3` has no PyYAML, so the study manifest and the language harvest cannot be read with it.
