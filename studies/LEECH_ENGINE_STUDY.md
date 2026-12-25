# The leechlean engine — the Python package, its stored records, and the float defects

## Tier 0 — the coarse read

**Question.** Does folder `leechlean/leechlean/` of the supplied `leechlean` item — the 14-file Python engine behind the address codebook, the Leech core, the coset layer, the correction layer, the library graph and the move algebra — give the GLM exact reusable evidence, and do its stored finite records hold when re-derived without importing or running any supplied module?

**Verdict.** The exact stored records of the engine's sibling data hold, and the engine itself is read statically without running or importing it. All six audit marks M1-M6 are met. Six of the eight study marks are met; two pre-registered clauses H5 and H6 are missed against the stored records: 5 of 25 shared joinings match the library core counts because the other 20 are structural joins, not tick joins; each correction sieve sums to 1,500, not the 2,800 in the pre-registration. The folder holds 14 Python files, 125,648 bytes, all parse, no cache, 0 `/home/z` paths, 0 clock calls and 1 write site; the engine itself is not float-free (52 float literals, 21 float calls, 24 random calls, 1 hash call, 11 numpy files, 2 scipy files). The codebook has 39,992 distinct Leech addresses with exact energies and 1,487,625 tokens; the tree class map gives 39,390 occupied cosets and minimum squared distance 32; the codec has 442 exact round trips, the library 80,375 unique edges and 55,269 contexts, the stitch 1,746 ticks and 4 new parts, and 120 sample ticks match the current `Code.lean`; the file subgraph has 137 nodes and 415 edges all exact, the correction internal identities hold, 12 claims and six perturbations are refused, and no held check ran and no Lean verification is claimed.

**Deciding figure.** 6/6 audit marks M1-M6 met; 6/8 study marks H1-H8 met (pre-registered H5 and H6 clauses missed: 5/25 shared joins match and sieve sums are 1,500); 14 Python files, 125,648 bytes, digest `d9543bd6...93bd`; 39,992 distinct Leech addresses; 39,390 occupied cosets; minimum distance squared 32; 442 exact codec round trips; 5 of 25 shared joins matched; 6 perturbations refused.

**Recomputed by.** `glm_universal.reasoning.leech_engine_audit.audit`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 21 December 2026 by the intake round of Phase 432 (directives D13, D22 and D23): the pre-registration of the D23 folder read of `leechlean/leechlean/`, written before any module of the round exists.*

## 0. What this document is

A **pre-registration** for one folder read under D23. The supplied item `leechlean` is at *Lean written* in the intake ledger. Its studies already took the part lexer and codebook (`LEECH_LEAN_PARTS_STUDY.md`), the folder `3_leech_bridge/` (`LEECH_BRIDGE_STUDY.md`) and the rest of the item through `LEECHLEAN_STUDY.md`. The item's D23 register still names `leechlean/leechlean/` (the engine), `demo/` and `2_LEECHLEAN_STUDY/` (which holds the Lean files and the owner-side build). This round reads the owner-free engine folder `leechlean/leechlean/`; the Lean build and `2_LEECHLEAN_STUDY/` stay with the owner. The engine itself is read statically without running or importing it.

The folder is [`source_material/ToDo/leechlean/leechlean`](../source_material/ToDo/leechlean/leechlean): 14 Python files, 125,648 bytes, with non-cache digest `d9543bd6f3ff399e229f7aa90f510cee4faf17fa895e32495d8fce98be9e93bd`. It holds the package modules `leech_core.py`, `lean_parts.py`, `parts_stats.py`, `embed.py`, `addressing.py`, `codec.py`, `cosets.py`, `correction.py`, `dynamics.py`, `library.py`, `lattice_graph.py`, `moves.py`, `fingerprint.py` and the empty `__init__.py`. The sibling `data/` folder holds 15 JSON records and one NPZ library; they are the stored records the engine's own experiments wrote.

## 1. What the folder offers, and what is taken

The folder offers the complete Python engine for the supplied Leech-lattice addressing system:

* the **integer Leech core** (`leech_core.py`) built from the 12x12 Golay parity block;
* the **part lexer** (`lean_parts.py`) and **part inventory** (`parts_stats.py`);
* the **context embedding and addressing** (`embed.py`, `addressing.py`) with PPMI/SVD and radial displacement;
* the **address-stream codec** (`codec.py`);
* the **Leech/2Leech coset layer** (`cosets.py`, with its own Hermite normal form basis);
* the **correction layer** (`correction.py`, with the congruence sieve, class syndrome and KD-tree decoder);
* the **walk geometry** (`dynamics.py`) and **file fingerprints** (`fingerprint.py`);
* the **library graph** (`library.py`, `lattice_graph.py`) and **move algebra** (`moves.py`).

**What is taken this round** is the exact, checkable content: the folder census and source scan; the stored codebook and corpus summary; the stored coset occupancy, coset types and minimum distance; the stored codec, walk-energy, library and stitch arithmetic; the stored file subgraph and shared joinings; the internal exact identities of the stored correction records; the sample address stream against the current tree's `Code.lean`; the refusals and perturbations; and the plain-English answering path.

**Left open (not taken):** importing or running any supplied engine module; rebuilding the PPMI/SVD embedding or the codebook; the KD-tree correction demo and its sampled percentages; random closure nulls, random q-invariance checks and random corruption; fingerprint PCA/k-means metrics; quantizer float means; wall-clock timing; the old 442-file source corpus (the current tree has 438 Lean files); any Lean build; and any held check or stored-measurement retake.

## 2. The questions

1. What files does the engine folder hold, what does the static scan find, and does the folder match its recorded snapshot?
2. Does the stored 39,992-part codebook hold distinct Leech points, exact energy `|A|^2/8`, exact token counts, granularity counts, displacement flags, shell histogram, top 50, coverage and landmarks?
3. Does the stored coset occupancy reproduce from the tree's own `leech2` class map and type-2 table, and is the minimum codebook distance squared exactly 32 (the stored float `32.00000000000001` being a float artefact)?
4. Do the stored codec, walk energy, library, stitch manifest and sample address stream satisfy their exact arithmetic and agree with the codebook and current tree file?
5. Do the stored file subgraph and shared joinings agree with the codebook, the tree's lattice substrate and the library core?
6. Do the stored correction records satisfy their internal exact counts while their sampled run is refused as a reproducible law?
7. Which float, hash, random, SVD, KD-tree and old-snapshot claims are refused, and do six perturbations fail cleanly?
8. Is the verified content answerable in plain English through `tool leech engine`, its English routes, its command-line tool and its focused tests?

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| H1 | folder census and source scan | 14 Python files, 125,648 bytes, digest `d9543bd6...93bd`, no cache, all 14 parse, 0 hardcoded `/home/z` paths, 0 clock calls, 1 write site; float literals, float calls, math, hash and random sites recorded exactly |
| H2 | codebook and corpus summary | 39,992 entries, 39,992 distinct Leech addresses, every energy equals `norm2//8`, token counts sum 1,487,625, granularity counts `{token: 29422, bigram: 10421, frame: 63, tactic: 86}`, 3,659 displaced, shell histogram, top 50 counts, coverage and 16 landmarks match `corpus_summary.json`; stored float fields are refused |
| H3 | coset occupancy and minimum distance | tree `leech2` class map gives 39,390 occupied classes, occupancy `{1: 38801, 2: 577, 3: 11, 4: 1}`, class types `{2: 414, 3: 19617, 4: 19359}`, granularity-by-type matching `exp_cosets.json`; minimum pairwise squared distance exactly 32 by lattice minimum and an exhibited type-1 pair; mean parts per class exact fraction `39992/39390`; stored float fields refused |
| H4 | stored experiment arithmetic and sample stream | codec: 442 files, 442 stored round-trips, 1,487,625 tokens, stream bytes `24*n = 35,703,000`, exact ratio `35703000/4830283`; dynamics: weighted energy `sum(count*energy) = 38,601,590` and exact mean `38,601,590/1,487,625`; library core: 29,422 token parts equal library parts, 80,375 edges, 55,269 contexts, edge counts sum 1,487,183, 442 files, 1,487,625 tokens; stitch: 1,746 ticks, 1,745 joins, 4 new parts, 5 new ticks, context examples match library; sample: first 120 ticks match the current `Code.lean` tokens, addresses and energies |
| H5 | file subgraph and shared joinings | `file_subgraph_Golay_Code.json` has 137 nodes and 415 edges, all node addresses and energies match the codebook, all edges join present nodes, all norms and class types match the codebook and tree substrate; `exp_graph.json` `n_parts = 20,458` equals structural codebook token parts and `constituent_census` sums to it; the 25 shared joinings match the library core counts and file frequencies |
| H6 | stored correction records | 12 conditions; each has sieve counts summing 2,800, syndrome `n = 2,800`, `class_preserving + class_changing = 2,800`, decoders `lattice_in + quant_moved = 2,800`, `0 <= correct <= 2,800`, and the slip/burst on-lattice counts consistent; the random sampled run and derived detection/correction rates are refused as reproducible laws |
| H7 | refusals and perturbations | float embedding/SVD/PPMI, Pearson correlations, KD-tree correction, random corruption, random closure null, random q-invariance, fingerprint PCA/k-means, quantizer float metrics, wall-clock fields and the old 442-file snapshot are refused; six perturbations are refused; the new module has 0 float sites and imports no supplied module; no held check ran and no Lean verification is claimed |
| H8 | answering path | `tool leech engine` with topic routes, seven English routes, `tools leech-engine`, eight focused tests, `intake use leechlean` pass, and `GLM.py -q` exit 0 with plain-English answers |

## 4. Controls

* **Codebook control.** Every address is tested by the tree's `leech2.in_leech`, not by the supplied module's own predicate; every energy is recomputed as `norm2//8`.
* **Class-map control.** Occupancy and class types use the tree's `leech2.class_of`, `leech2.type2_classes()` and `leech2.q_form`, not the supplied coset module.
* **Minimum-distance control.** Leech minimum norm squared is 32, so distinct points are at distance squared at least 32; an exhibited pair at distance squared 32 fixes the minimum at exactly 32.
* **Summary control.** `corpus_summary.json` top 50, coverage and landmarks are compared with codebook-derived token counts; the stored `surprisal_bits` floats are not used as exact inputs.
* **Stitch control.** `v2_stitch_manifest.json` sequence lengths and status counts are recounted from the stored sequences; eight context examples are compared with `library_core.npz`.
* **Sample-stream control.** The first 120 tokens of the current tree's `RequestProject/GLM/Golay/Code.lean` are read with the tree's own `reasoning.lean_parts.tokenize`; parts, addresses and energies must equal the stored sample.
* **Perturbation controls.** Six perturbations of the stored inputs are offered to the audit predicates and each must be refused: a wrong codebook energy, an address changed off the lattice, a duplicate address, a token count total off by one, a truncated stitch sequence and a wrong class type.

## 5. Lean obligations

No Lean file is created or changed this round. The six item Lean files remain at *Lean written* and wait on the owner-side build; this round claims no Lean verification.

## 6. What this round does not do

* It does not import, execute or edit any supplied Python module or data byte.
* It does not rebuild the codebook, embedding, library or corpus.
* It does not run any held check, retake any stored measurement, or run the supplied demos.
* It does not claim that the engine is float-free: the scan records its float, numpy, scipy, hash and random sites.
* It does not verify the sampled correction percentages, closure null, fingerprint metrics, quantizer means, PCA variance or wall-clock values.
* It does not verify the old 442-file source snapshot against the current 438-file Lean tree; only the stored `Code.lean` sample and exact stored arithmetic are checked.

## 7. Files

* The supplied folder: `source_material/ToDo/leechlean/leechlean/` (read only).
* The sibling stored records: `source_material/ToDo/leechlean/data/` (read only).
* The new module: `src/glm_universal/reasoning/leech_engine_audit.py`.
* The new test file: `src/glm_universal/tests/test_leech_engine_audit.py`.
* The wiring: `src/glm_universal/constants.py`, `src/glm_universal/runtime/toolbox.py`, `src/glm_universal/tools.py`.
* The folder register and records: `studies/LEECHLEAN_STUDY.md`, `source_material/INTAKE.yaml`, `WORK.yaml`, `STATUS.md`, `WHITEBOARD.md`.

## 8. The result

**Measured 21 December 2026 (Phase 432).** Audit marks M1-M6 are met 6/6. Study marks H1-H8 are met 6/8: H1, H2, H3, H4, H7 and H8 are met, and H5 and H6 are missed because two pre-registered clauses did not match the stored records.

* **Folder and source (H1, M1).** Folder `leechlean/leechlean/` holds 14 Python files, 125,648 bytes, 3,095 lines, digest `d9543bd6f3ff399e229f7aa90f510cee4faf17fa895e32495d8fce98be9e93bd`, no cache, all 14 parse, 0 hardcoded `/home/z` paths, 0 clock calls, 1 write call (`library.py:savez_compressed`). The scan finds 52 float literals, 21 float calls, 5 math calls, 1 hash call, 24 random calls, 11 numpy files, 2 scipy files (`correction.py`, `embed.py`), 2 math files (`addressing.py`, `parts_stats.py`), 1 hash file (`embed.py`), 6 random files and 10 float files. The engine is not float-free. The new audit module has 0 float sites, 0 certain float divisions and no inexact import.
* **Codebook and summary (H2, M2).** 39,992 entries, 39,992 distinct 24-integer Leech addresses, every energy equals `norm2//8`, token counts sum 1,487,625, granularity counts are `{token: 29422, bigram: 10421, frame: 63, tactic: 86}`, 3,659 displaced, the shell histogram, top 50, coverage (`0.4008`, `0.6212`, `0.8191`, `0.9618` at 10/100/1000/10000), 16 landmarks and integer summary fields match; stored float fields are refused.
* **Cosets and minimum distance (H3, M3).** The tree `leech2` class map gives 39,390 occupied classes with occupancy `{1: 38801, 2: 577, 3: 11, 4: 1}`, class types `{2: 414, 3: 19617, 4: 19359}` and matching granularity-by-type counts. Minimum pairwise squared distance is exactly 32, exhibited by the type-1 pair `b:ident:Bool.and_eq_true|sym:]` and `b:ident:rcases|ident:List.mem_append.1`; the stored `32.00000000000001` and `2.8284271247461903` are refused as float artefacts. The exact mean parts per class is `39992/39390 = 19996/19695`.
* **Stored experiments and sample (H4, M4).** Codec: 442 files, 442 exact round trips, 1,487,625 tokens, address stream `24*n = 35,703,000` bytes, ratio `35703000/4830283` (7.391), against raw bytes 4,830,283. Dynamics: weighted energy `sum(count*energy) = 38,601,590`, stored `38601590.0`, exact mean `7720318/297525`. Library core: 29,422 token parts equal library parts, 80,375 unique edges, 55,269 contexts, edge counts 1,487,183 = tokens minus files, 442 files and 1,487,625 tokens. Stitch: 1,746 ticks, 1,745 joins, 4 new parts with count sum 5, tick counts `{c: 1741, n: 5}`, join counts `{k: 1736, n: 9}`, 8/8 context examples match the library, and new addresses are valid, distinct and not in the codebook. Sample: first 120 ticks match the current `RequestProject/GLM/Golay/Code.lean` tree tokens (1,686 tokens), addresses and energies.
* **Graph and shared joins (H5 missed, M5 met).** `file_subgraph_Golay_Code.json` has 137 nodes and 415 edges; all node addresses, energies and constituents match the codebook, all edges join present nodes, all norms and class types match. `exp_graph.json` has 20,458 structural codebook parts and its constituent census matches. However only 5 of the 25 shared joinings match the library core counts; 20 are refused because the graph counts structural joins while `library_core.npz` counts all-token tick joins. H5 is therefore missed against its pre-registered clause; the audit reads the stored records and records the 5 matched and 20 refused honestly. Correction internal identities also hold, with each sieve summing 1,500 (not 2,800, so H6 is missed) while syndrome counts are 2,800 and the class partitions hold; 48 stored rate fields and the unseeded random run are refused.
* **Refusals and perturbations (H7, M6).** Twelve claim families are refused (embedding/SVD/PPMI, Pearson correlations, KD-tree correction, random corruption, closure null, q-invariance, fingerprint PCA/k-means, quantizer means, wall clock, old 442-file snapshot, move recompute and correction rates); all six perturbations are refused; no held check ran and no Lean verification is claimed.
* **Answering path and tests (H8, M6).** `tool leech engine [topic]` has seven topics (`engine`, `codebook`, `cosets`, `experiments`, `graph`, `correction`, `refusals`), seven English routes and `tools leech-engine`; 8 focused tests in `tests/test_leech_engine_audit.py` pass; `GLM.py -q` answers in plain English; `intake use leechlean` records the passing run. Folder `leechlean/` moves from `named` to `taken`. The item stays at *Lean written*: the owner-side Lean build for `2_LEECHLEAN_STUDY/` is still open.

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Last altered 21 December 2026 (Phase 432: §8 result and Tier 0 completed; audit marks M1-M6 met 6/6, study marks H1-H8 6/8 with H5 and H6 missed on the stored records).*
