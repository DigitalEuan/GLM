# Folder 3_leech_bridge — the Leech move corpus and class map, audited exactly

## Tier 0 — the coarse read

**Question.** Does folder `3_leech_bridge/` of the supplied `leechlean` item — its codebook, its exported 442-file move corpus and its exact class map — give the GLM exact instruments, and do its finite claims hold on the tree's own Leech substrate?

**Verdict.** The exact finite claims hold and the float, sampled and 442-file snapshot claims are refused. Folder `3_leech_bridge/` holds 17 files (14 Python, 3 JSON; 24,944,533 bytes; SHA-256 `e17ca96c...c727`). Its 39,992-part codebook equals the supplied data codebook on every key and address, and every address is in the tree's Leech lattice. Every vector of the 80,361-move, 442-file corpus is in the tree's Leech lattice, and the corpus matches its summary (1,487,183 ticks; source tokens = ticks + files). The tree's class map gives 63,257 class words of rank 24, one zero-class move (8,824 occurrences) and zero homomorphism failures on all 442 sequences. The type census is `{0:1, 2:526, 3:39992, 4:39842}` distinct and `{0:8824, 2:17787, 3:800401, 4:660171}` weighted, with zero q-form mismatches; the exact distinct mean norm squared is `17509696/26787` (rounded 654), the median is 592 and the top-50 share is `581288/1487183` (39%), matching the rounded demo top five. All eight marks F1-F8 are met.

**Deciding figure.** 8 of 8 marks F1-F8 met; 17 files, 24,944,533 bytes, SHA-256 `e17ca96c...c727`; 39,992 codebook parts at 39,992 distinct Leech addresses equal to the data codebook; 80,361 moves over 1,487,183 ticks in 442 sequences; 63,257 class words at rank 24 with one zero-class move / 8,824 occurrences and zero homomorphism failures; type census `{0:1, 2:526, 3:39992, 4:39842}`; `tool leech bridge` and `tools leech-bridge` answer with marks F1-F8 first.

**Recomputed by.** `glm_universal.substrate.leech_bridge.audit`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 21 December 2026 by the intake round of Phase 422 (directives D23 and D7): the pre-registration of the D23 folder read of `leechlean/3_leech_bridge/`, written before any module of the round exists. It follows `LEECH_LEAN_PARTS_STUDY.md` (the part lexer and codebook read of the same item).*

## 0. What this document is

A **pre-registration** for one folder read under D23. The supplied item `leechlean` is at *Lean written* in `source_material/INTAKE.yaml`; its parent study [`LEECHLEAN_STUDY.md`](LEECHLEAN_STUDY.md) took the part lexer and codebook in Phase 354 (`LEECH_LEAN_PARTS_STUDY.md`), and its D23 register lists `3_leech_bridge/` as `named`. This round reads that folder: 17 files — 14 Python modules and 3 JSON artifacts. The module and tests are written after this pre-registration; §8 is written after the measurement.

The item is [`source_material/ToDo/leechlean`](../source_material/ToDo/leechlean) (kind: code). Folder `3_leech_bridge/` holds 17 files and 24,944,533 bytes: 14 Python files and 3 JSON files. Its non-cache folder digest, with a null byte between the relative path and the SHA-256 of each file in sorted path order, is `e17ca96c601c487d1c7521cdcce37319bfc08831039b241cefcc044f2b51c727`.

## 1. What the folder offers, and what is taken

The folder offers the Python bridge from Lean source files to Leech addresses and their transitions:

* **`leechlean/` modules.** `leech_core.py` (the integer `x*sqrt(8)` Leech model, Golay generator, membership, nearest-point decoder), `cosets.py` (the `Lambda/2Lambda` class map, quadratic form and type map), `moves.py` (move extraction, norm statistics, composition closure, class convolution), `codec.py` (encode and decode address streams), `correction.py` (corruption models, congruence sieve, class syndrome, nearest-codebook correction), `addressing.py` and `embed.py` (codebook construction by direction embedding), `library.py`, `lattice_graph.py`, `parts_stats.py` and `lean_parts.py` (the part lexer already ported in Phase 354).
* **`out/codebook.json`.** The flat part-to-address codebook: 39,992 keys, each a 24-coordinate integer vector in the `x*sqrt(8)` model.
* **`out/leech-move-corpus.json`.** The exported `cent-move-corpus/1` document: a move table and 442 per-file move sequences, reported as 80,361 distinct moves over 1,487,183 ticks.
* **`out/summary.json`.** The export summary: 442 source files, 1,487,625 source tokens, 39,992 inventory parts, 39,992 addresses, 442 move files, 80,361 distinct moves, 1,487,183 total moves, 19,911,027 corpus bytes.
* **`export_from_codebook.py` and `reconstruct.py`.** The supplied scripts that build the move corpus from the study's codebook and from 442 Lean files; their source corpus is not in this folder.

**Taken this round, after exact verification:**

* the folder census and snapshot, with no supplied edit and no cache;
* the codebook read as data: 39,992 parts, distinct addresses, every address in the tree's Leech lattice, and exact equality with the supplied `data/codebook.json` keys and addresses where that file holds the same part;
* the move corpus structure and summary: schema, every move ID, every vector length, every vector in the tree's Leech lattice, sequence references, occurrence totals, and the summary's counts and byte length;
* the class map on the tree's own `leech2.class_of`: all 80,361 distinct moves, their class words, F2 rank, zero-class census and the homomorphism on all 442 sequences;
* the class-type census of the moves (`type 0`, `2`, `3`, `4`) by the tree's own quadratic form and minimal-vector class table, with the q-form class invariance on every move;
* the exact move statistics behind the demo's rounded figures: exact rational mean norm squared, exact median and the exact top-50 coverage, with the top-five move counts and types;
* the controls and refusals: SVD embedding, float nearest-neighbour correction, random corruption and closure nulls, wall-clock timing and the old 442-file snapshot are named and not taken as exact laws.

**Left open and not taken:** the supplied Python bridge as an absorbed package (no supplied module is imported); the codebook rebuild by SVD; the KD-tree correction and its demo percentages; the move-closure random null; the 442-file source corpus (the tree holds 438 Lean files under `src/lean`, not 442); the owner-side Lean build; and any held check or stored-measurement retake.

## 2. The questions

* **Q1.** What are the 17 files of folder `3_leech_bridge/`, and is its snapshot unchanged after the round?
* **Q2.** Does `out/codebook.json` hold the same 39,992 parts and distinct Leech addresses as the supplied `data/codebook.json`, with every address in the tree's lattice?
* **Q3.** Do the move corpus counts, IDs, vectors and sequences match the export summary and the stated 442-file snapshot?
* **Q4.** Does the tree's own class map reproduce the item's 80,361 moves, 63,257 class words, rank 24 and one zero-class move? Is the class map a homomorphism on every sequence?
* **Q5.** What is the exact class-type census of the moves, and does the quadratic form agree between each move and its class word?
* **Q6.** Do the supplied rounded move statistics (mean, median, top-five moves, top-50 coverage) follow exactly from the corpus?
* **Q7.** Which supplied figures are sampled, fitted, float-based or tied to the old 442-file snapshot and must be refused as exact laws?
* **Q8.** Does the audit reach the GLM through one tool with English routes and a CLI, with all marks first?

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| **F1** | folder snapshot and hygiene | the 17 files are 14 Python and 3 JSON, 24,944,533 bytes, SHA-256 `e17ca96c...c727`; no cache exists in the folder; the digest is unchanged after the audit; no supplied byte is edited |
| **F2** | codebook equality | `out/codebook.json` has 39,992 entries, 39,992 distinct 24-integer addresses, every address in the tree's Leech lattice, and its keys and addresses equal `data/codebook.json`'s parts for all shared keys; the shared key set is all 39,992 keys |
| **F3** | move corpus and summary | schema `cent-move-corpus/1`; 80,361 distinct IDs `m00000`..`m80360`; 442 sequences; 1,487,183 total occurrences; every vector is 24 integers in the tree's Leech lattice; every sequence ID resolves; computed counts and document bytes match `summary.json`; `source_tokens = total_moves + move_files` |
| **F4** | class map on the corpus | `leech2.class_of` on all 80,361 moves gives 63,257 distinct 24-bit class words and F2 rank 24; exactly one distinct move has class 0, the zero vector, and its occurrences are counted; the XOR of the per-move class words equals the class word of each sequence's vector sum on all 442 sequences |
| **F5** | class types and quadratic form | using the tree's type-2 class table and `leech2.q_form`, the distinct-move type census is `{0: 1, 2: 526, 3: 39992, 4: 39842}`; the weighted census over all occurrences is computed; for every one of the 80,361 moves the integer `(norm2/16) mod 2` equals `q_form(class)` |
| **F6** | move statistics | exact rational mean norm squared, exact median and exact top-50 occurrence share are computed from the counted moves; the top-five move counts and types match `demo/demo_moves_output.txt`; supplied rounded figures agree when rounded to their printed precision |
| **F7** | controls and refusals | all 14 supplied Python files parse as AST; the new module has no float site; no supplied Python module is imported; SVD/float addressing, KD-tree correction, random corruption, closure nulls, the wall-clock `elapsed_seconds`, the 442-file snapshot and the demo percentages are refused as exact laws; no held check runs and no Lean verification is claimed |
| **F8** | GLM surface and tests | `tool leech bridge` with English routes and `tools leech-bridge --json` answer with marks F1–F8 first; focused tests pass; the study manifest, folder register and records agree |

## 4. Controls

* **Codebook control.** The `out/` codebook is compared key by key and address by address with the supplied `data/codebook.json`; a key absent from either side or a different address fails F2.
* **Lattice control.** Every codebook address and every one of the 80,361 move vectors is tested by the tree's `leech2.in_leech`, not by the supplied module's own membership code.
* **Basis control.** Class words are the tree's `leech2.class_of` coordinates mod 2 in the tree's HNF basis; the counts are expected to match the item's figures because the map is basis-independent up to a linear isomorphism, and a mismatch is reported, never adjusted.
* **Homomorphism control.** For each of the 442 sequences the XOR of the move classes is compared with the class of the summed move vector; one mismatch fails F4.
* **Type control.** Type 2 is read from the tree's `leech2.type2_classes` (98,280 minimal-vector classes), type 0 is the zero class, type 3 is `q_form == 1`, and type 4 is the rest; the q-form is checked move by move.
* **Statistics control.** Move counts come from the sequences themselves, independent of the move table order; median and mean are exact integers or `Fraction`, never floats.
* **Refusal controls.** The new module is scanned for float sites; the supplied module inventory is static AST analysis plus text search, and no supplied module is executed; the folder digest before and after the audit is compared; no `__pycache__` is created under `source_material/`.

## 5. Lean obligations

No Lean file is written this round. The finite claims are integer and `Fraction` statements verified by execution; no Lean verification is claimed. The six Lean files of `leechlean` stay the owner's build, and `LEECHLEAN_STUDY.md` §3 I2 and its `lean_deferred` record stay open until `intake confirm-build leechlean`.

## 6. What this round does not do

* It does not edit, rename, date or add a file under `source_material/`; it does not create `__pycache__` there; it does not import a supplied Python module.
* It does not run the supplied demo scripts or tests, install `numpy`/`scipy`, rebuild the codebook or re-extract the move corpus from source files.
* It does not run a held check, the corpus cache check/refresh/write/remeasure, a pinned take or a sign-off gate.
* It does not take the codebook embedding, the correction demo percentages, the random closure null, the wall-clock time or the 442-file snapshot as reproduced claims.
* It does not claim Lean verification and does not change the item's *Lean written* stage or its `helps` disposition.

## 7. Files

* The supplied folder: `source_material/ToDo/leechlean/3_leech_bridge/` (read only).
* The audit module: `src/glm_universal/substrate/leech_bridge.py`.
* The GLM surface: `src/glm_universal/runtime/toolbox.py` (`tool leech bridge` and English routes) and `src/glm_universal/tools.py` (`tools leech-bridge`).
* The tests: `src/glm_universal/tests/test_leech_bridge.py`; its row in `src/glm_universal/tests/README.md`; the literal module set in `src/glm_universal/tests/test_connected_machine.py`.
* The study: `studies/LEECH_BRIDGE_STUDY.md` and its manifest `studies/LEECH_BRIDGE_STUDY.yaml`.
* The register and records: `studies/LEECHLEAN_STUDY.md` (folder `3_leech_bridge/` `named` to `taken` and manifest sync), `source_material/INTAKE.yaml` (`leechlean` evidence and next step), `WORK.yaml`, `STATUS.md`, `WHITEBOARD.md`.

## 8. The measurement

**Measured 21 December 2026 (Phase 422).** All eight marks F1-F8 are met.

* **Snapshot (F1).** Folder `3_leech_bridge/` holds 17 files (14 Python, 3 JSON), 24,944,533 bytes, SHA-256 `e17ca96c601c487d1c7521cdcce37319bfc08831039b241cefcc044f2b51c727`; no cache file exists and the digest is unchanged after the audit.
* **Codebook (F2).** `out/codebook.json` has 39,992 entries, 39,992 distinct 24-integer addresses, all 39,992 in the tree's Leech lattice, with norm squared divisible by 8 for every one. Its key set equals `data/codebook.json`'s 39,992 parts and every address matches that file.
* **Move corpus (F3).** Schema `cent-move-corpus/1`, provenance names the 442 Lean files, 80,361 contiguous IDs `m00000`..`m80360`, 442 sequences, 1,487,183 total occurrences, 80,361 distinct vectors, every vector 24 integers in the tree's Leech lattice, no missing sequence reference, and 19,911,027 document bytes. The summary matches on every count: source files 442, source tokens 1,487,625 = 1,487,183 + 442, inventory parts 39,992, addresses 39,992, move files 442, distinct moves 80,361, total moves 1,487,183 and bytes 19,911,027. Its `elapsed_seconds` value `20.4` is wall-clock, not a mathematical fact.
* **Class map (F4).** The tree's `leech2.class_of` on the 80,361 moves gives 63,257 distinct 24-bit class words and F2 rank 24. Exactly one distinct move has class 0: the zero vector, with 8,824 occurrences. On all 442 sequences the XOR of the per-move class words equals the class word of the sequence's summed vector (0 failures).
* **Types and q-form (F5).** The tree's 98,280 type-2 classes give the distinct census `{0: 1, 2: 526, 3: 39992, 4: 39842}` and weighted census `{0: 8824, 2: 17787, 3: 800401, 4: 660171}`. For every one of the 80,361 moves, `(norm2/16) mod 2` equals `leech2.q_form(class)` (0 mismatches).
* **Exact move statistics (F6).** Across distinct moves the exact mean norm squared is `17509696/26787` (653.66..., printed 654), the exact median is 592, and the top 50 moves carry `581288/1487183` occurrences (39.0865%, printed 39%). The weighted mean over all ticks is `426420496/1487183`. The top five are `m00000` 50,931 (norm 176, type 3), `m00001` 47,193 (144, type 3), `m00002` 40,012 (208, type 3), `m00003` 36,325 (208, type 3) and `m00004` 34,112 (128, type 4), matching the supplied demo output's counts, types and norms.
* **Controls and refusals (F7).** All 14 supplied Python files parse as AST. The static scan finds 43 float literals, 16 `float()` calls, 9 files importing numpy, 2 importing scipy, 4 with random generators, `cKDTree` in `correction.py`, and SVD sites in `addressing.py`, `embed.py` and `reconstruct.py`. The new module has 0 float sites and no inexact import, imports no supplied module, and reports no held check and no Lean verification. The SVD codebook build, KD-tree correction demo (including its 1,670/1,686 and 99.1% figures), random corruption, closure null, wall-clock timing, old 442-file source snapshot and demo percentages are refused as exact laws; the folder is read as data and no supplied source file is re-extracted.
* **GLM surface and tests (F8).** `substrate/leech_bridge.py` holds `audit()`; `tool leech bridge` with three English routes and `tools leech-bridge` (text and `--json`) answer with marks F1-F8 first. The audit runs in 7.4 s. `tests/test_leech_bridge.py` has 10 focused tests and all pass in 9.44 s; the tool/module checks pass with 95 subtests. `GLM.py -q "what is in leech bridge"` answers through the toolbox with marks 8/8. No held check ran, no stored measurement was retaken and no Lean verification is claimed. The item stays at *Lean written*.

*Last altered 21 December 2026 (Phase 422: §8 result and Tier 0 completed; marks F1-F8 met).*
