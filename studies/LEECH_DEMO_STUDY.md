# The leechlean demo folder — four demos, the sample file, the stitched file and the move journey

## Tier 0 — the coarse read

**Question.** Does folder `demo/` of the supplied `leechlean` item — four demo scripts, their four stored output files and two Lean files — give the GLM exact reusable evidence, and do its finite claims hold when re-derived without importing or running any supplied script?

**Verdict.** To be measured under marks G1-G8.

**Deciding figure.** To be measured under marks G1-G8.

**Recomputed by.** `glm_universal.reasoning.leech_demo_audit.audit`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 21 December 2026 by the intake round of Phase 433 (directives D13, D22 and D23): the pre-registration of the D23 folder read of `leechlean/demo/`, written before any module of the round exists.*

## 0. What this document is

A **pre-registration** for one folder read under D23. The supplied item `leechlean` is at *Lean written* in `source_material/INTAKE.yaml`. Its studies already took the part lexer and codebook (`LEECH_LEAN_PARTS_STUDY.md`), folder `3_leech_bridge/` (`LEECH_BRIDGE_STUDY.md`), folder `leechlean/` (`LEECH_ENGINE_STUDY.md`) and the rest of the item through `LEECHLEAN_STUDY.md`. The item's D23 register still names `demo/` as `named` and `2_LEECHLEAN_STUDY/` as `named`; the Lean build and `2_LEECHLEAN_STUDY/` stay with the owner. This round reads the owner-free `demo/` folder.

The folder is [`source_material/ToDo/leechlean/demo`](../source_material/ToDo/leechlean/demo): 10 files, 36,459 bytes, with non-cache digest `cdea94f45eb64850f509eeaf12e820931550f4382d974db43cfdbc20a9042c24`. It holds four Python demos (`demo_encode_decode.py`, `demo_coset_correction.py`, `demo_stitching.py`, `demo_moves.py`), their four stored output text files, the sample Lean file `sample_Golay_Code.lean` and the stitched Lean file `stitched_Golay_Code_v2.lean`. The demos read the sibling `data/` records of the item: `codebook.json`, `library_core.npz`, `exp_moves.json` and `v2_stitch_manifest.json`.

## 1. What the folder offers, and what is taken

The folder offers one runnable demonstration for each layer of the item:

* **encode and decode** (`demo_encode_decode.py`): encodes a Lean file to one Leech address per token, checks lattice membership, decodes back to exact bytes and reports energy, path length, a shuffled control, work integral and the first six ticks;
* **coset correction** (`demo_coset_correction.py`): corrupts the sample address stream by jitter, flip or slip, reports the congruence sieve, the Lambda/2Lambda class syndrome and correction back to parts;
* **stitching** (`demo_stitching.py`): renames a theorem, adds a corollary, classifies every tick and joining against the library graph, assigns fresh Leech addresses to new parts, projects back to exact bytes and prints a sampled graph continuation;
* **moves** (`demo_moves.py`): derives the directed move repertoire from the library graph, reports its class types and law, walks the proof of one theorem as a journey and prints stored head-to-head model accuracies.

**What is taken this round** is the exact, checkable content: the folder snapshot and static scan; the sample file against the current tree's `Code.lean`, its 1,686 tokens, addresses, exact round trip, energy, path squared, work integral and first six ticks; the correction demo's exact count arithmetic and the class type of `kw:theorem`; the exact stitching transformation, tick and structural counts, re-derived tick and joining classification, four new parts and their addresses, exact projection and six context attestations; the directed move repertoire derived from the library core and codebook, its top six moves and exact statistics; the proof journey of `syn_eq_iff_isCodeword_symmDiff`; the refusals and six perturbations; and the plain-English answering path.

**Left open (not taken):** importing or running any supplied demo or engine module; the random shuffled control of `demo_encode_decode.py`; the random corruption run and its sampled sieve, syndrome, detection and correction rates; the random pairing sample and sampled continuation query; the stored move model accuracies and corpus journey medians from the old 442-file snapshot; the old `/home/z` path in `demo_output.txt`; any Lean build; and any held check or stored-measurement retake.

**On the application question.** The user asks whether the GLM can make real use of `leechlean` through application. This round answers only the evidence side. It makes the exact demo artifacts answerable and separates them from the illustrative random, sampled and old-corpus figures. It does not claim a new application gain. A real use test must be pre-registered against the current 438-file tree and must beat a plain-text baseline; the stored move model comparison is not that test.

## 2. The questions

1. What files does the demo folder hold, what does the static scan find, and does the folder match its recorded snapshot?
2. Is the bundled sample file byte-identical to the current tree's `Golay/Code.lean`, and do its tokens, addresses, round trip, energy, path squared, work integral and first six ticks hold exactly?
3. Does the correction demo's exact count arithmetic hold, is `kw:theorem` of class type 2, and are its random run figures refused cleanly?
4. Does `stitched_Golay_Code_v2.lean` equal the stated rename plus corollary, and do its 1,746 ticks, 1,053 structural ticks, re-derived classification, four new parts, extended projection and six context attestations hold?
5. Does the directed move repertoire derived from the library core and codebook match the stored 80,361 moves over 1,487,183 ticks, its top six moves and its exact statistics?
6. Does the proof journey of `syn_eq_iff_isCodeword_symmDiff` have the stated 216 ticks (39 statement and 177 proof), class types, net displacement, tortuosity and first eight known moves?
7. Which shuffle, correction, sampling, model, median and old-snapshot figures are refused, and do six perturbations fail cleanly?
8. Is the verified content answerable in plain English through `tool leech demo`, its English routes, its command-line tool and its focused tests?

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| G1 | folder census and source scan | 10 files: 4 Python, 4 text, 2 Lean; 36,459 bytes; digest `cdea94f4...2c24`; no cache; all 4 Python parse; 442 Python lines; 3 float literals, 3 float calls, 5 random calls, 1 write site, 4 numpy imports, 4 leechlean imports, 0 math/hash/clock calls, 0 Python `/home/z` paths; 1 old `/home/z` path in `demo_output.txt`; the new module has 0 float sites and imports no supplied module |
| G2 | sample encode, decode and dynamics | `sample_Golay_Code.lean` is byte-identical to the current `RequestProject/GLM/Golay/Code.lean`; 1,686 tokens; every token in the codebook; 1,686 addresses in the tree's Leech lattice; byte-exact round trip; total energy 42,200 and 10,550 bits; path squared 450,896; work integral equals the stored vector and is on the lattice; first six tick energies and addresses match; the shuffled control 407,056, its ratio `1.108` and the old `/home/z` path are refused |
| G3 | correction demo | sample ticks 1,686; `kw:theorem` has Lambda/2Lambda class type 2 by the tree class map and type-2 table; 1,670 of 1,686 is exactly `835/843` and prints `99.1%`; the random slip run, sieve values, syndrome counts, detection and correction rates are refused as reproducible exact laws |
| G4 | stitching demo | `stitched_Golay_Code_v2.lean` equals the sample with the rename and corollary inserted; 1,746 ticks and 1,053 structural ticks; tree tokenizer and library core independently re-derive 1,741 context-verified, 0 part-known, 5 new, 1,736 known joins and 9 new joins, matching the manifest status sequences; four new parts with counts `{1,1,2,1}` sum 5, energies `78,90,86,88`, addresses valid, distinct and clear of the codebook; extended projection is byte-exact; six context examples match library counts; the sampled query is refused |
| G5 | directed move repertoire | library core and codebook give 80,361 directed moves over 1,487,183 ticks; exact distinct mean norm squared `17509696/26787` prints 654, median 592, top-50 share `581288/1487183` prints 39%; top six moves match counts, norms, class types and endpoints; the class law holds on the two most common moves; the random pair null and random class-pairing check are refused |
| G6 | proof journey | `syn_eq_iff_isCodeword_symmDiff` has 216 ticks (39 statement and 177 proof); exact energy means `950/39` and `4282/177` both print 24; exact move mean squared norm `11344/43` prints 264; class types `{2:1, 3:103, 4:111}`; net squared displacement 368; tortuosity `3545/23` prints `154.1`; the first eight moves have norms `224,176,160,336,384,480,544,160` and are all in the repertoire; stored corpus medians and model accuracies are refused |
| G7 | refusals and perturbations | the random shuffle, correction run, class pairing, sampled query, move models, corpus medians, old 442-file snapshot and `/home/z` path are refused; six perturbations are refused; the new module has 0 float sites and 0 certain float divisions; no held check ran and no Lean verification is claimed |
| G8 | answering path and tests | `tool leech demo` with the declared topic routes, English routes, `tools leech-demo`, eight focused tests, a passing `GLM.py -q` question and a recorded `intake use leechlean` pass put the result on the path |

## 4. Controls

* **File control.** The sample file is compared byte for byte with the current tree's `Code.lean`; the stitched file is compared with the exact string transformation written by the demo, not with itself.
* **Codebook control.** Every token address is checked by the tree's `leech2.in_leech`, not by a supplied module; energies are recomputed as `norm2 // 8`.
* **Classification control.** Tick and joining status are re-derived from the tree's `lean_parts` tokenizer and frames and the stored library core, then compared with the manifest status sequences after mapping the status letters.
* **Move control.** Move vectors are differences of codebook addresses along the stored library edges; counts are summed from the edge counts; class types use the tree's `leech2.class_of`, `leech2.type2_classes` and `leech2.q_form`.
* **Journey control.** The theorem bounds, body boundary, energies, moves, class types, net displacement and tortuosity are derived from the sample token stream with the tree tokenizer and codebook.
* **Perturbation controls.** Six perturbations are offered to the audit predicates and each must be refused: a wrong sample energy, an address changed off the lattice, a wrong stitched transformation, a new part address colliding with the codebook, a wrong journey class type and a wrong top-move count.
* **Refusal control.** The new module is scanned for float sites and certain float divisions; no supplied script or module is imported, no supplied byte is edited, and no held check or stored measurement retake runs.

## 5. Lean obligations

No Lean file is created or changed this round. The six item Lean files remain at *Lean written* and wait on the owner-side build; this round claims no Lean verification. The two bundled demo Lean files are read as data only.

## 6. What this round does not do

* It does not import, execute or edit any supplied Python demo or engine module.
* It does not run `demo_encode_decode.py`, `demo_coset_correction.py`, `demo_stitching.py` or `demo_moves.py`, and it does not write the stitched file again.
* It does not run any held check, retake any stored measurement, rebuild the codebook or library, or compile Lean.
* It does not verify the random shuffle, the corruption sample, the class-pairing sample, the sampled continuation, the move model accuracies, the corpus tortuosity medians or the old 442-file snapshot as exact laws.
* It does not claim that the demo folder is float-free: the scan records its float, numpy, random and write sites.
* It does not claim that `leechlean` has an application gain in the GLM; it records what exact evidence is available for a later use test.

## 7. Files

* The supplied folder: `source_material/ToDo/leechlean/demo/` (read only).
* The sibling stored records: `source_material/ToDo/leechlean/data/` (read only).
* The new module: `src/glm_universal/reasoning/leech_demo_audit.py`.
* The new test file: `src/glm_universal/tests/test_leech_demo_audit.py`.
* The wiring: `src/glm_universal/constants.py`, `src/glm_universal/runtime/toolbox.py`, `src/glm_universal/tools.py`.
* The folder register and records: `studies/LEECHLEAN_STUDY.md`, `source_material/INTAKE.yaml`, `WORK.yaml`, `STATUS.md`, `WHITEBOARD.md`.

## 8. The result

To be written after the measurement.

*Last altered 21 December 2026 (Phase 433: pre-registration written before the audit module exists).*
