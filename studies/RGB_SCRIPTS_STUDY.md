# RGB Study Scripts — exact core, byte contracts and finite defects, audited exactly

## Tier 0 — the coarse read

**Question.** Does the supplied `rgb_study/scripts/` folder — 32 Python scripts for RGB-bin retrieval, certificates, query variants, a sparse index, address/relation storage and persisted audio replay — give the GLM exact reusable evidence, and do its core exact formulas hold when re-derived without running or importing any supplied script?

**Verdict.** The folder is read exactly and its core exact formulas hold independently: RGB packing, bin and sparse site identities, interval and unvisited lower bounds, the top-256 retrieval oracle, the bounded-query variant invariants, the sparse spatial ordering, the Step 38/40/42/44 byte equations, the Step 39 gate truth table and the Step 44 compact model schema. Six finite defects are recorded: the intake record says 27 scripts while the folder has 32; the parent documents reference three scripts that are absent; the certificate declares four states but returns only two, and the documented `inconclusive` state is never emitted; 13 numeric true divisions remain in image scaling and timing metrics; and 9 scripts carry 20 hard-coded `/home/ubuntu` path constants while `data/dpishaB8rzyn.jpg` is absent. Supplied scripts are not run or imported; PIL, image, audio, puzzle, wall-clock, RSS and benchmark claims are refused. All eight marks F1-F8 are met.

**Deciding figure.** 8 of 8 marks F1-F8 met; 32 Python files, 329,106 bytes, SHA-256 `5b1a828f...7958`, 6,232 lines, 0 float literals, 0 `float()` calls, 35 `/` operators (22 path joins, 13 numeric); 4 declared certificate states, 2 emitted, 2 unreachable; all 262,144 centre bins have no unvisited bound at maximum radius; `tool rgb scripts` and `tools rgb-scripts` answer with marks F1-F8 first.

**Recomputed by.** `glm_universal.reasoning.rgb_scripts.audit`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 21 December 2026 by the intake round of Phase 427 (directives D23 and D7): the pre-registration of the D23 folder read of `rgb_study/scripts/`, written before any module of the round exists. It follows `RGB_STUDY.md` (the parent item study whose folder register leaves `scripts/` and `working/` named). The module and tests are written after this pre-registration; §8 is written after the measurement.*

## 0. What this document is

A **pre-registration** for one folder read under D23. The supplied item `rgb_study` is at `study_drafted` in `source_material/INTAKE.yaml` and its disposition is `helps`; its parent study [`RGB_STUDY.md`](RGB_STUDY.md) covers the RGB decisions and its D23 register lists `scripts/` as `named` with 32 Python scripts and `working/` as `named` with 116 files. This round reads `scripts/` only: 32 `.py` files, 329,106 bytes, SHA-256 `5b1a828f0db34656662b1faaf7b028f1de09dadb5523170d6536164aef527958`. The parent README, Whiteboard and intake record are read read-only for the finite document defects; `working/` and its 116 stored artifacts are not audited or taken this round. The module and tests are written after this pre-registration; §8 is written after the measurement.

The item is [`source_material/ToDo/rgb_study`](../source_material/ToDo/rgb_study) (kind: full study). Folder `scripts/` holds exactly 32 files, all Python, 329,106 bytes, no cache file, no other file. Its folder digest, with a null byte between the relative path and the SHA-256 of each file in sorted path order, is `5b1a828f0db34656662b1faaf7b028f1de09dadb5523170d6536164aef527958`.

## 1. What the folder offers, and what is taken

The folder offers 32 scripts in four groups:

* **RGB core and retrieval.** `tct_phase5_rgb_bins.py` (395 lines) holds the exact RGB packing, width-4 bin identity, sparse site and residual class, bin and unvisited lower bounds, the bounded top-256 RGB-bin candidate query, the 256-rank byte contract helpers and the image scaling helper. `tct_phase5_rgb_retrieval_certificate.py` (131 lines) adds the four-state completeness certificate and candidate digest. `tct_phase5_rgb_shell_topk_variants.py` (365 lines) holds five named query variants, five shell-cache storage modes, two cache admissions and FIFO/LRU capacity behaviour.
* **Sparse index.** `tct_phase5_sparse_index.py` (285 lines) holds the 128-axis sparse site, residual class, width-4 spatial cells, Chebyshev shell offsets, spatial candidate ordering and bounded/exhaustive candidate query with a brute-force oracle.
* **Storage, gate, replay and compact model.** `tct_phase5_step38_model_persistence_reuse.py` holds the address/rank/escape/model byte accounting; `tct_phase5_step39_model_use_gate.py` holds the analysis-only gate; `tct_phase5_step40_token_framing_contract.py` holds the bitmap framing; `tct_phase5_step41_reversible_read_perspectives.py`, `tct_phase5_step42_persisted_audio_replay.py` and `tct_phase5_step43_model_reuse_horizons.py` hold the persisted replay and horizon equations; `tct_phase5_step44_compact_persisted_model.py` holds the compact binary model and its SHA-256 digest wrap; `tct_phase5_step44_schema_overhead_review.py` states the schema and wrapped-size equations.
* **Experiments and regressions.** The remaining scripts include `tct_phase4_backoff_pipeline_v2.py`, `tct_phase5_deployment_pipeline.py`, `tct_phase5_policy_family_review.py`, `tct_phase5_adaptive_family_experiment.py`, `tct_phase5_rgb_regression.py`, `tct_phase5_rgb_cold_variant_regression.py`, the two shell benchmarks, the two unified pipeline scripts, `tct_phase5_shape_layers.py`, `tct_phase5_sparse_backend_adapter.py`, `tct_phase5_sparse_index_optimized.py`, and steps 18, 32-37. They depend on PIL, wall-clock timing or external data and are parsed statically only.

**Taken this round, after exact verification:**

* the folder snapshot and hygiene, with no supplied edit and no cache;
* the static census of all 32 scripts without running or importing any supplied module: parse, lines, imports, local import resolution, float sites, division classification, PIL/time/resource importers and hard-coded path constants;
* the independent exact RGB core: packing, width-4 bin identity, sparse site identity, residual class, spatial cells, shell counts, interval/bin/unvisited bounds, top-256 reference oracle by `(squared_rgb_distance, packed_value)`, certificate states, tie ordering, bound soundness on deterministic fixtures, and the two unreachable certificate states with the maximum-radius proof over all 262,144 centre bins;
* the independent exact query-variant invariants over five variant names, five shell-cache storage modes, two admissions and capacities, and the sparse spatial ordering against its brute-force oracle;
* the exact Step 38/40/42/44 byte equations, the Step 39 gate truth table, the Step 44 compact model builder/parser and schema round-trip and rejections;
* the finite document and code defects and the refusals stated in §6.

**Left open and not taken:** the supplied scripts as executable modules; all PIL/image loading, resizing and real-image regression numbers; audio, puzzle or image decoding and replay; wall-clock, throughput, per-query latency, RSS or memory benchmarks; the stored `working/` artifacts and the parent README/Whiteboard claimed measurements; and the owner-side Lean build.

## 2. The questions

* **Q1.** Does `scripts/` match the recorded 32-file snapshot without cache or edits, and what are its static Python facts?
* **Q2.** Do the exact RGB core identities, lower bounds, top-256 oracle, certificate states, variant invariants and sparse spatial ordering reproduce independently from deterministic fixtures without running a supplied script?
* **Q3.** Do the exact byte equations, the use gate and the compact model schema close and round-trip exactly, and which finite defects and claims must be recorded or refused?
* **Q4.** Can the GLM call one exact tool and one CLI command that report the verified facts first, record the finite defects and refusals, and keep the supplied bytes unchanged?

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| **F1** | folder snapshot and hygiene | `scripts/` has exactly 32 files, all `.py`; 329,106 bytes; SHA-256 `5b1a828f0db34656662b1faaf7b028f1de09dadb5523170d6536164aef527958`; no cache file; unchanged after the audit; no supplied byte edited |
| **F2** | supplied static files | all 32 supplied Python files parse; 6,232 lines total; 0 float literals; 0 `float()` calls; 35 `/` operators = 22 path joins (right operand a string or f-string) + 13 numeric true divisions (10 image scalings `image.height * width / image.width` and 3 timing metrics `wall_seconds / wall_seconds`, `value * 1000 / queries`, `wall / max(1, len(rows))`); the four exact-audit files `step42`, `step43`, `step44`, `step44_schema_overhead_review` have 0 float sites and 0 `/` operators; 10 scripts import PIL, 10 import `time`, 8 import `resource`; every local script import resolves to a name in the folder; 20 string constants in 9 scripts contain `/home/ubuntu`; the new module has 0 float sites, 0 certain float divisions, no inexact import and imports no supplied module |
| **F3** | exact RGB geometry, oracle and certificate | source constants match: `RGB_BIN_WIDTH=4`, `RGB_BIN_COUNT=64`, `MAX_CANDIDATES=256`, `SMOOTHING_BASE=16`; independent packing/unpacking, bin tuple, sparse site id, residual class and spatial cell identities match on the fixture palette and boundary values; shell offsets for radii 0..31 have counts `1,26,98,...` given by `1 if r==0 else 24*r*r+2` and sum to `32^3=32768`; on the 512-colour grid palette (coordinates `0,36,...,252`) with 32 deterministic queries (16 palette, 16 non-palette) the reference top-256 list equals brute force by `(squared_rgb_distance, packed_value)`, every returned list is certified tie-complete or exact exhaustive, every populated bin bound is at most the actual minimum squared distance of its palette values, and every non-`None` unvisited bound is at most the actual minimum over unvisited palette values; on the 64-colour grid palette with 8 palette queries the state is `exact_exhaustive` and all 64 values are ordered correctly; an explicit equal-distance tie fixture orders by packed value; all 262,144 centre bins at maximum radius give `unvisited_rgb_lower_bound is None`; declared states are `certified_complete`, `certified_tie_complete`, `exact_exhaustive`, `inconclusive`, emitted states are only the middle two, and `certified_complete` and `inconclusive` are unreachable |
| **F4** | exact query variants and sparse index | independent variant reimplementation exercises the five named variants (`variant1_shell_cache`, `variant2_bounded_topk`, `variant1_bounded_shell_cache`, `variant3_precomputed_rgb_tuples`, `variant4_bounded_shell_cache_precomputed_tuples`), five shell storage modes (`tuple`, `array_u32`, `bytes_u32`, `bin_refs`, `palette_indices`), two admissions (`first_use`, `second_use`) and capacities `None` and 8: every storage encode/decode round-trips the exact integer values and every candidate list equals the reference oracle on 24 fixture queries (2,400 lists compared, 0 mismatches); sparse exhaustive query equals brute force under `(manhattan_distance, chebyshev_distance, site_id, value)` on 8 queries over the 64-colour palette, and the shell offsets and site/spatial identities hold |
| **F5** | exact byte equations, gate and compact schema | source constants match: Step 38/40 `ADDRESS_BYTES=3`, `RANK_BYTES=1`, `ESCAPE_BYTES=1`, `FREQUENCY_COUNT_BYTES=4`, `MAX_CANDIDATES=256`, `CHECKPOINT_DENOMINATOR=8`; Step 42 `MODEL_MAGIC=b'C3M42\x01'` (6 bytes), `PAYLOAD_MAGIC=b'C3P42\x01'` (6 bytes), `AUDIO_OFFSET=65535`, `PCM_OFFSET=32768`; Step 44 `MODEL_MAGIC=b'C3M44\x01'` (6 bytes), `MODEL_DIGEST_BYTES=32`, `REUSE_ANCHOR=1`, `REUSE_HORIZON=7`, `ADDRESS_LIMIT=1<<24`; for the deterministic example transitions 37, hits 20, misses 17: Step 38 raw 111, minimum 71, explicit 88 bytes; `ceil_div(t,8)==(t+7)//8` for `t=0..4096` with `8*ceil_div(t,8)>=t` and `<t+8`; bitmap bytes 5; Step 40 payload `20+51+5=76`; Step 44 compact model with 3 contexts and 7 candidates is `10+12+15+21=58` bytes; Step 42 fixed payload header is 25 bytes; wrapped payload size is `32+25+5+20+51=133` bytes; the Step 39 gate accepts 1 valid row and rejects 8 single-condition failures with the recorded reasons; the Step 44 builder/parser round-trips the synthetic 58-byte model and rejects bad magic, bad length, unsupported perspective, over-cap candidate count and out-of-range address; the Step 43/44 arithmetic audit is exactly verified on its four files |
| **F6** | finite documents, defects and refusals | six finite defects are recorded: intake says 27 scripts in `scripts/` while the folder has 32; parent README/Whiteboard reference three scripts absent from the folder (`tct_phase5_step30_exact_address_storage.py`, `tct_phase5_step31_indexed_address_relation_lookup.py`, `tct_phase5_rgb_retrieval_certificate_regression.py`); the certificate declares four states but emits only two, so `certified_complete` and `inconclusive` are unreachable; the Whiteboard and intake describe `inconclusive` output that the code never returns; 13 numeric true divisions remain in scaling and timing metrics (while the four exact-audit files have 0); and 9 scripts contain 20 `/home/ubuntu` path constants while `data/dpishaB8rzyn.jpg` is absent; PIL/image, audio, puzzle, wall-clock, RSS, benchmark and stored `working/` measurement claims, supplied-script execution and Lean verification are refused |
| **F7** | GLM surface and tests | `tool rgb scripts` with three English routes and `tools rgb-scripts` answer with marks F1-F8 first in text and JSON; `GLM.py -q "what is in rgb scripts"` exits 0 with marks `8/8`; focused tests pass; `test_connected_machine.py` names the module; the new module has 0 float sites, 0 certain float divisions, no inexact or supplied import |
| **F8** | records and manifests | the study manifest and Tier 0 report are current; `RGB_STUDY.md` folder register moves `scripts/` from `named` to `taken`; `source_material/INTAKE.yaml` rgb_study studies/evidence/next step agree; `WORK.yaml`, `STATUS.md` and `WHITEBOARD.md` record the round; no cache under `source_material/` |

## 4. Controls

* **Independent-oracle control.** The new module reimplements packing, bin tuples, bounds, top-256 ordering, certificate, query variants, sparse ordering and spatial keys from integer formulas. Every fixture query is compared with a brute-force key sort. No supplied module is imported or run.
* **Bound and tie control.** Populated-bin lower bounds are compared with the actual minimum squared distance among fixture palette values in each bin; unvisited bounds are compared with the actual minimum over unvisited palette values; equal-distance ties are checked by packed value; the maximum-radius None property is checked for all `64^3=262,144` centre bins.
* **Variant and sparse control.** All five variant names, five storage modes, two admissions and capacities `None` and 8 are exercised; each storage mode encodes and decodes the exact integer candidates; the sparse exhaustive query is compared with its independent spatial-order brute force.
* **Byte and schema control.** The Step 38/40/42/44 equations are evaluated with exact integers on deterministic examples; `ceil_div` is checked for transitions `0..4096`; the Step 39 gate truth table is checked by single-condition mutations; the Step 44 compact builder/parser is checked byte for byte and with five bad inputs refused.
* **Document, refusal and snapshot control.** Finite defects in the parent documents and scripts are recorded rather than repaired; supplied scripts are neither imported nor run; the folder digest before and after the audit must agree and no cache file may appear; float/PIL/runtime/external-data/Lean claims are refused.
* **Exactness control.** The new module is scanned for float sites and certain float divisions, for inexact imports and for any supplied-module import.

## 5. Lean obligations

No Lean file is written this round. The finite exact integer claims are verified by execution; no Lean verification is claimed. The owner-side Lean build stays outstanding.

## 6. Refusals

* All supplied scripts are neither run nor imported; parsed text is used for static facts only.
* PIL/image resizing and all real-image regression, shape, deployment and unified-pipeline claims are refused because PIL is not executed and the input images are absent.
* Audio, puzzle and stored `working/` artifact measurements, including the README/Whiteboard numbers, are refused because they are not re-measured and their external inputs are absent.
* Wall-clock timings, throughput, per-query latency, RSS/memory benchmarks, cache capacity benchmark timings and any speed comparison are refused; the 13 numeric true divisions include scaling and timing and are recorded, not turned into claims.
* Supplied-script wire compatibility is not claimed for the full audio payload; the fixed header size, bitmap size, wrapped-size equation, compact model schema and compact model bytes are verified exactly, but no audio waveform is encoded or decoded.
* No held check (`corpus --check/--refresh/--write/--remeasure`, cache census, pinned takes, sign-off gates) is run, and no stored measurement is edited or retaken. No Lean verification is claimed.

## 7. What the GLM gains

One exact tool, `tool rgb scripts` (three English routes), and one CLI, `tools rgb-scripts`, give the GLM the exact core of the RGB study scripts: RGB packing, width-4 bins, sparse sites, interval and unvisited bounds, the top-256 oracle and its certificate, the five query variants and their storage invariants, the sparse spatial ordering, the Step 38/40/42/44 byte equations, the Step 39 gate truth table and the Step 44 compact binary model schema, together with the 32-file snapshot, static census, six finite defects and explicit refusals. The GLM can now answer exact questions about what these scripts do arithmetically and what they cannot support without the missing data and runtime stack, without running them.

## 8. Result after measurement

Written after the module, tool, CLI and tests are built and checked.
