# The leechlean demo folder — four demos, the sample file, the stitched file and the move journey

## Tier 0 — the coarse read

**Question.** Does folder `demo/` of the supplied `leechlean` item — four demo scripts, their four stored output files and two Lean files — give the GLM exact reusable evidence, and do its finite claims hold when re-derived without importing or running any supplied script?

**Verdict.** The exact checkable content of the four demos holds, while their random, sampled, model and old-corpus figures are refused. Folder `demo/` holds 10 files (4 Python, 4 text, 2 Lean; 36,459 bytes; digest `cdea94f4...2c24`). All four Python files parse and are not float-free (3 float literals, 3 float calls, 5 random calls, 1 write site, 4 numpy imports); 0 Python `/home/z` paths and 1 old `/home/z` path in `demo_output.txt`. The bundled sample equals the tree's `Golay/Code.lean` byte for byte: 1,686 tokens, all addressed in the Leech lattice, byte-exact round trip, energy 42,200 (10,550 bits), path squared 450,896 and work integral matching the stored vector. The stitched file is exactly the rename plus corollary: 1,746 ticks, 1,053 structural, re-derived 1,741 context-verified, 0 part-known, 5 new, 1,736 known joins and 9 new, four new parts with count sum 5 and valid distinct addresses clear of the codebook, projection byte-exact and six contexts matching. The directed repertoire has 80,361 moves over 1,487,183 ticks, top six match; the proof journey has 216 ticks (39+177), exact energy means `950/39` and `4282/177`, move mean `11344/43`, class types `{2:1,3:103,4:111}`, net squared 368, tortuosity `3545/23` and eight known moves. `kw:theorem` has class type 2 and 1,670/1,686 is `835/843` (prints 99.1%). All six audit marks M1-M6 and all eight study marks G1-G8 are met; 8 claim families and six perturbations are refused; no held check ran and no Lean verification is claimed. The exact evidence is answerable through `tool leech demo`, but no new application gain is claimed.

**Deciding figure.** 6/6 audit marks M1-M6 met; 8/8 study marks G1-G8 met; 10 files, 36,459 bytes, digest `cdea94f4...2c24`; sample 1,686 tokens byte-exact with energy 42,200 and path squared 450,896; stitched 1,746 ticks (1,741 context, 5 new) with 4 new parts; 80,361 directed moves over 1,487,183 ticks; proof journey 216 ticks, net squared 368, tortuosity 154.1; 8 claims and 6 perturbations refused; no new application gain claimed.

**Recomputed by.** `glm_universal.reasoning.leech_demo_audit.audit`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 21 December 2026 by the intake round of Phase 433 (directives D13, D22 and D23): the pre-registration of the D23 folder read of `leechlean/demo/`, written before any module of the round exists.*

## 0. What this document is

A **pre-registration** for one folder read under D23. The supplied item `leechlean` is at *Lean written* in `source_material/INTAKE.yaml`. Its studies already took the part lexer and codebook, folder `3_leech_bridge/`, folder `leechlean/` and the rest of the item: [`LEECHLEAN_STUDY.md`](LEECHLEAN_STUDY.md), [`LEECH_ENGINE_STUDY.md`](LEECH_ENGINE_STUDY.md), [`LEECH_BRIDGE_STUDY.md`](LEECH_BRIDGE_STUDY.md) and [`LEECH_LEAN_PARTS_STUDY.md`](LEECH_LEAN_PARTS_STUDY.md). The item's D23 register still names `demo/` as `named` and `2_LEECHLEAN_STUDY/` as `named`; the Lean build and `2_LEECHLEAN_STUDY/` stay with the owner. This round reads the owner-free `demo/` folder.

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

**Measured 21 December 2026 (Phase 433).** Audit marks M1-M6 are met 6/6. Study marks G1, G2, G3, G4, G5, G6, G7 and G8 are met. The supplied folder is unchanged after the audit.

* **Folder and source (G1, M1).** `demo/` holds 10 files (4 Python, 4 text, 2 Lean), 36,459 bytes, digest `cdea94f45eb64850f509eeaf12e820931550f4382d974db43cfdbc20a9042c24`, no cache; all four Python files parse, total 442 lines, 3 float literals, 3 float calls, 5 random calls, 1 write site (`demo_stitching.py`), 4 numpy imports and 4 leechlean imports, 0 math/hash/clock calls and 0 Python `/home/z` paths. One old `/home/z` path is recorded in `demo_output.txt`. The Python scripts are not float-free; the new module has 0 float sites and 0 certain float divisions and imports no supplied module.
* **Sample file and dynamics (G2, M2).** `sample_Golay_Code.lean` is byte-identical to the current `RequestProject/GLM/Golay/Code.lean`; it has 1,686 tokens, all 1,686 in the codebook and on the tree's Leech lattice, with byte-exact round trip, total energy 42,200 lattice units (10,550 bits), path squared 450,896, and work integral `[-84, 230, 1602, 3370, 3716, 10050, 4010, 558, 5878, -1392, -2818, -3202, -3310, -1314, 1228, 430, -942, 1774, 908, 544, 2254, 72, -166, -876]`, on the lattice and equal to the stored vector. The first six tick energies `82, 20, 44, 8, 76, 30` and addresses match the stored output. The shuffled control 407,056, its stored ratio `1.108` (consistent with `450896/407056` at three places) and the old `/home/z` path are refused.
* **Correction arithmetic (G3, M3).** The sample has 1,686 ticks; `kw:theorem` has class word 15,552,512 and class type 2 by the tree class map and type-2 table. The stored 1,670 of 1,686 is exactly `835/843` and prints `99.1%`. The stored sieve (`0+0+0+1686=1686`), syndrome (1,686 changing, error class type 2 for all 1,686), detection (1,686 of 1,686, 0 false alarms) and correction class lookup (4) satisfy their internal count bounds. The slip run uses a NumPy random generator with seed 7; its sieve, syndrome, detection and correction values are refused as reproducible exact laws.
* **Stitching (G4, M4).** `stitched_Golay_Code_v2.lean` equals the sample with the two `syn_eq_iff_isCodeword_symmDiff` occurrences renamed to `cosets_named_by_syndromes` and the `syn_eq_coset` corollary inserted before `end GLM.Golay24`. It has 1,746 ticks and 1,053 structural ticks. Re-deriving frames with the tree tokenizer and classifying against the library core gives 1,741 context-verified, 0 part-known and 5 new ticks, 1,736 known joins and 9 new joins; the status sequences match the stored manifest (`c/n` and `k/n`). There are four new parts with counts `1,1,2,1` (sum 5), energies `78,90,86,88` and address prefixes `[18,0,0,0]`, `[18,0,0,0]`, `[0,0,18,0]`, `[0,0,18,2]`; all four addresses are valid Leech points, distinct and clear of the codebook. Every stitched token is addressed, all addresses are in the lattice, and the extended codebook projects back byte-exact. Six provenance contexts under `f:theorem|body=by|len2=5` match the library counts 324, 133, 109, 329, 24, 324. The sampled continuation query (seed 7) is refused as an unverified graph proposal.
* **Directed moves (G5, M5).** From the library core edges and codebook addresses the repertoire has 80,361 directed moves over 1,487,183 ticks; exact distinct mean squared norm is `17509696/26787` (prints 654), median is 592, top-50 share is `581288/1487183` (prints 39%), and the six most common moves match the stored counts, norms, class types and endpoints (50,931; 47,193; 40,012; 36,325; 34,112; 22,880). There are 63,257 class words, `80361/63257` moves per occupied class (prints 1.27), move type census `{0:1, 2:526, 3:39992, 4:39842}`, and the class law holds on the two most common moves. The stored random pair null 954 and the random class-pairing sample are refused.
* **Proof journey (G6, M5).** `syn_eq_iff_isCodeword_symmDiff` has 216 ticks: 39 statement and 177 proof. Exact energy means are `950/39` and `4282/177` (both print 24); exact move mean squared norm is `11344/43` (prints 264); class types are `{2:1, 3:103, 4:111}`; net squared displacement is 368; tortuosity is `3545/23` (prints 154.1); the first eight moves have norms `224,176,160,336,384,480,544,160` and all are in the repertoire. The stored corpus medians 100.0/85.8 and stored model accuracies 40.6%, 45.8%, 38.8% and 42.1% match their stored records and printed lines but are refused as old-corpus model laws.
* **Refusals and perturbations (G7, M6).** Eight claim families are refused: random shuffle, correction random run, class-pairing sample, sampled query, stored move models, corpus journey medians, old 442-file snapshot and old `/home/z` path. All six perturbations are refused: wrong sample energy, address off the lattice, wrong stitched transform, new-part collision, wrong journey class type and wrong top-move count. No held check ran and no Lean verification is claimed.
* **Answering path and tests (G8, M6).** `tool leech demo [topic]` has the topics `demo`, `folder`, `sample`, `correction`, `stitching`, `moves`, `journey` and `refusals`, with eight English routes; `tools leech-demo [what] --json` answers in text and JSON; 8 focused tests in `tests/test_leech_demo_audit.py` pass; `GLM.py -q "what is the leechlean demo"` exits 0 and answers in plain English; `intake use leechlean` records the passing run. Folder `demo/` moves from `named` to `taken` in `LEECHLEAN_STUDY.md`; the item stays at *Lean written*.

**What this says about application.** The demos are exact illustrations of encoding, stitching and move geometry, not a measured application gain. The head-to-head move model is a stored old-corpus result and is not re-run here. The GLM can now answer the verified demo facts in plain English and knows which demo figures are only illustrative. A real use test must be pre-registered against the current tree and must beat a plain-text baseline before the item can claim an application gain.

*Last altered 21 December 2026 (Phase 433: §8 result and Tier 0 completed; marks M1-M6 and G1-G8 met, 8 claims and six perturbations refused, no new application gain claimed).*
