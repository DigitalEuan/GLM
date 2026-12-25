# ARC AGI — the supplied ARC_50 relation graph and the 04 encoding folder

## Tier 0 — the coarse read

**Question.** What does the supplied `ARC_AGI` item give the machine across its two folders, `04` and `ARC_50`?

**Verdict.** The round takes one exact reading from `ARC_50`: its 161-node, 140-edge colour-relation graph state is read without float by `reasoning/arc_relation_graph.py` and answered as `tool arc graph`, with all 6 marks G1-G6 met. Its 50 task files are byte-identical to the existing `arc_agi_17/data/training` set, and the existing `tool arc` reads the same task JSON directly (2 right, 0 wrong, 48 refused at Phase 312; 10 right, 0 wrong, 40 refused at Phase 494, a dated restatement; 9 right, 0 wrong, 41 refused at Phase 493; 8 right, 0 wrong, 42 refused at Phase 488). The `04` folder is read and set aside in §6: its encoding path uses floats, its `GMHGL` symlink target is absent and its KB file is outside this checkout.

**Deciding figure.** 161 unique nodes, 140 edges, edge weight 2,022 reconciled across 7 transform types, 92 colour pairs, 10 global colour mappings with 7 distinct values, 50 task files byte-identical to `arc_agi_17` (10 right, 0 wrong, 40 refused at Phase 494; 9 right, 0 wrong, 41 refused at Phase 493; 8 right, 0 wrong, 42 refused at Phase 488; 2 right, 0 wrong, 48 refused at Phase 312), 6 of 6 marks and 6 tests.

**Recomputed by.** `glm_universal.reasoning.arc_relation_graph.relation_graph_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 16 December 2026 by `python3 -m glm_universal.intake scaffold ARC_AGI` (directive D22). §3 was written before the module, tool route or tests existed.*

*Last altered 23 December 2026 (Phase 494: the live solver tally over the 50 stored tasks is restated to 10 right, 0 wrong and 40 refused after the line-drawing operator `lines_to_hub` of `COLOUR_INDUCTION_STUDY.md` §17 adds `d43fd935`; G6 and §8 are dated-amended and the Phase 312, 481, 488 and 493 records are kept).*

*Last altered 23 December 2026 (Phase 493: the live solver tally over the 50 stored tasks is restated to 9 right, 0 wrong and 41 refused after the per-object operator `lift_objects` of `COLOUR_INDUCTION_STUDY.md` §16 adds `5521c0d9`; G6 and §8 are dated-amended and the Phase 312, 481 and 488 records are kept).*

*Last altered 23 December 2026 (Phase 488: the live solver tally over the 50 stored tasks is restated to 8 right, 0 wrong and 42 refused after the three new colour-induction families of `COLOUR_INDUCTION_STUDY.md` §11; G6 and §8 are dated-amended and the Phase 312 and Phase 481 records are kept).*

*Last altered 23 December 2026 (Phase 481: the live solver tally over the 50 stored tasks is restated to 5 right, 0 wrong and 45 refused after the three new colour-induction families of `COLOUR_INDUCTION_STUDY.md` §10; G6 and §8 are dated-amended and the Phase 312 record is kept).*

*Last altered 17 December 2026 (Phase 319: the item is completed through the intake ladder — `lean_not_owed` is recorded, acceptance quotes §3 with all 6 marks G1–G6, and it advanced tested -> measured -> absorbed into `source_material/done/ARC_AGI/`).*

## 1. What the item offers, and what is taken from it

`ARC_AGI` was split out of `spatial_arithmetic_study` on 13 December 2026. It holds two folders:

* `04/` — the data-object encoding system: MOG/Golay encodings of elements, molecules and bonds, experiment scripts, training runs, images, stored JSON results and two Lean attempts. The stored results name 118 elements, 82 molecules and 36 bonds. The README's `scripts/ubp_unified_v5.py` is a symlink to `../../GMHGL/ubp_unified_v5.py`, which is absent; the KB loader points to `/home/z/my-project/upload/ubp_system_kb.json`; the README's `mog_cube_1/` folder is absent; and `encoding_spec.py` uses `float(`. The folder is read as named evidence and set aside in §6.
* `ARC_50/` — 50 ARC tasks with train/test pairs, an `arc_loader` package and `data/crg_state.json`, a 161-node, 140-edge colour-relation graph state.

What this round takes: the exact reading and validation of `crg_state.json`, carried as `reasoning/arc_relation_graph.py` and `tool arc graph`; and a byte-for-byte check that the 50 tasks are the existing `arc_agi_17` set, measured through the existing `tool arc` (10 right, 0 wrong, 40 refused at Phase 494; 9 right, 0 wrong, 41 refused at Phase 493; 8 right, 0 wrong, 42 refused at Phase 488; 5 right, 0 wrong, 45 refused at Phase 481; 2 right, 0 wrong, 48 refused at Phase 312). The `arc_loader` package is not copied: the existing tool reads the same JSON schema, and adding a second loader would give one task format two sources (D21).

## 2. The questions

* **Q1.** Are the 50 `ARC_50` tasks identical to the existing stored ARC set, and how does the existing colour solver answer them?
* **Q2.** What exact structure does the new colour-relation graph state carry, and do its weights and declared transform counts reconcile?
* **Q3.** Does the `04` folder's encoding system run here without float or missing external files?
* **Q4.** Does the new graph route leave `tool arc`'s task route, the phrase routes and the earlier marks unchanged?

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| **G1** | the supplied `ARC_50/data/crg_state.json` loads with `parse_float=Fraction`: 161 unique `#rrggbb` nodes, 140 edges, every endpoint in the node set, every edge weight a positive integer, total edge weight 2,022 | the loader returns those exact counts and every check holds |
| **G2** | the seven transform types reconcile: per-type weight sums equal the stored `transform_type_counts` and their total is 2,022 | all seven types agree and the totals equal the edge weight total |
| **G3** | the colour relations read exactly: edge colours lie in 0..9, 92 distinct input/output colour pairs, the global mapping has 10 keys 0..9 with values 0..9 and 7 distinct output values | the counts and ranges match |
| **G4** | no float on the path: position deltas and size ratios are `Fraction` values (68 and 48 distinct values), and the module has no float literal, no `float()` call and no certain float division | the exactness census reports none and the values are all `Fraction` |
| **G5** | the tool and route answer: `tool arc graph` reports the exact graph counts and figures; `tool arc` with no argument still lists 50 tasks and `tool arc 1e0a9b12` is still right; the English phrase `read the arc relation graph` reaches `tool arc graph`; an unknown task is still refused | every tool and route check holds |
| **G6** | the folder evidence holds: all 50 `ARC_50` task files are byte-identical to `arc_agi_17/data/training`; the existing solver answers 10 right, 0 wrong and 40 refused (Phase 494 restatement, dated 23 December 2026; at Phase 493 it answered 9 right, 0 wrong and 41 refused; at Phase 488 it answered 8 right, 0 wrong and 42 refused; at Phase 481 it answered 5 right, 0 wrong and 45 refused; at Phase 312 it answered 2 right, 0 wrong and 48 refused); `04/data` declares 118 elements, 82 molecules and 36 bonds; `04/scripts/ubp_unified_v5.py` does not resolve and `encoding_spec.py` uses `float(` | every measured fact holds |

The study fails as a whole if any mark fails. No Lean verification is claimed; the two supplied Lean attempts in `04/` are not built here and no new Lean file is written.

## 4. Controls

* The task comparison reads bytes of both supplied folders, not parsed JSON, so formatting also has to agree.
* The solver tally is recomputed over all 50 `ARC_50` task files with the existing `colour_induction.arc_solve`; the ten right tasks are `00dbd492`, `1e0a9b12`, `45737921`, `5521c0d9`, `7953d61e`, `a85d4709`, `ae58858e`, `b91ae062`, `d43fd935` and `d631b094` (Phase 494; the nine right at Phase 493 were the same list without `d43fd935`; the eight right at Phase 488 were the same list without `5521c0d9`; the five right at Phase 481 were `1e0a9b12`, `a85d4709`, `ae58858e`, `b91ae062` and `d631b094`; at Phase 312 the two right tasks were `1e0a9b12` and `ae58858e`), and no task is wrong.
* The graph reader parses floats with `Fraction`; an altered stored count would fail the per-type reconciliation, and the module's float census is run on the source file itself.
* The tool controls include the existing task list, one right task, the unknown-task refusal and the English route.

## 5. Lean obligations

No Lean obligation is added this round. The supplied `04/encoding_definition_attempt_03-08.26/RequestProject/GolayMOG.lean` and `Main.lean` are not claimed verified: Lean is not installed here.

## 6. What this round does not do

* It does not port or run the `04` data-object encoding system: its encoding path uses floats, its `GMHGL` symlink target is absent, its KB file is outside this checkout, and its README names a `mog_cube_1/` folder that is not on disk. The stored counts are recorded as evidence only.
* It does not improve the ARC solver at Phase 312: the 48 refused tasks stay refused there; Phase 481 later widens the colour vocabulary to 5 right, 0 wrong and 45 refused, and Phase 488 widens it again to 8 right, 0 wrong and 42 refused (dated notes above). No wrong answer is hidden as a pass.
* It does not copy `arc_loader`: `tool arc` already reads the same task JSON directly.
* It makes no Lean verification claim and runs no held check.

## 7. Files

* The item: `source_material/done/ARC_AGI/` (`04/` 223 files, `ARC_50/` 53 files; filed here on absorption, 17 December 2026).
* The intake record: `source_material/INTAKE.yaml`, id `ARC_AGI`.
* The round's code: `src/glm_universal/reasoning/arc_relation_graph.py`, `src/glm_universal/runtime/toolbox.py` (`tool arc graph`), `src/glm_universal/tests/test_arc_agi.py`.

## The folders, one at a time

| folder | what it holds | verdict |
|---|---|---|
| `04/` | 223 files: 98 Python, 46 JSON, 29 Markdown, 17 PNG, 16 CSV, 3 JSONL, 2 text, 2 Lean, 2 HTML, 1 TOML and 7 header/store files; data-object encodings, training/experiment scripts, stored results and two Lean attempts | named in §1 and set aside in §6: float-based encoding system with an absent GMHGL link, external KB path and missing `mog_cube_1/` folder |
| `ARC_50/` | 53 files: 50 task JSON files, `arc_loader/loader.py`, `arc_loader/__init__.py` and `data/crg_state.json` | taken in §3 and §8: tasks byte-identical to `arc_agi_17` and covered by `tool arc`; the colour-relation graph is read exactly by `tool arc graph` |

## 8. The measurement

The module and tests were written after §3, and `relation_graph_report()` recomputes the marks of §3 from the supplied folders: 161 unique nodes, 140 edges, total weight 2,022 reconciled across 7 transform types, 92 colour pairs, 10 global mappings with 7 distinct values, 68 position deltas and 48 size ratios as exact `Fraction` values, 50 task files byte-identical to `arc_agi_17`, the existing solver at 10 right, 0 wrong and 40 refused (Phase 494; 9 right, 0 wrong and 41 refused at Phase 493; 8 right, 0 wrong and 42 refused at Phase 488; 5 right, 0 wrong and 45 refused at Phase 481; 2 right, 0 wrong and 48 refused at Phase 312), and the stored `04` counts 118 elements, 82 molecules and 36 bonds. `test_arc_agi.py` holds 6 tests; all 6 of 6 marks hold.

| mark | result |
|---|---|
| **G1** | met |
| **G2** | met |
| **G3** | met |
| **G4** | met |
| **G5** | met |
| **G6** | met |

*Last altered 23 December 2026 (Phase 494: G6 restated live to 10 right, 0 wrong, 40 refused with `d43fd935` added; the line-drawing operator `lines_to_hub` is declared in `COLOUR_INDUCTION_STUDY.md` §17).*

*Last altered 23 December 2026 (Phase 493: G6 restated live to 9 right, 0 wrong, 41 refused with `5521c0d9` added; the per-object operator `lift_objects` is declared in `COLOUR_INDUCTION_STUDY.md` §16).*

*Last altered 23 December 2026 (Phase 488: G6 restated live to 8 right, 0 wrong, 42 refused; the three new families are declared in `COLOUR_INDUCTION_STUDY.md` §11).*

*Last altered 23 December 2026 (Phase 481: G6 restated live to 5 right, 0 wrong, 45 refused; the three new families are declared in `COLOUR_INDUCTION_STUDY.md` §10).*

*Last altered 16 December 2026 (Phase 312: §8 measurement recorded after the module, tool route and six tests; all 6 marks G1-G6 met).*
