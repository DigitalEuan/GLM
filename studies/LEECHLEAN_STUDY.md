# leechlean — intake study (draft)

## Tier 0 — the coarse read

**Question.** Does the supplied item `leechlean` help the GLM as it offers, once its tests pass, its finite claims are proved in Lean and its help is measured?

**Verdict.** **Half taken.** The Lean half is in the tree: six files, imported by `AxiomAuditAll.lean`, read by `lean_check` (434 files, 9,818 declarations, OK) and read again by `tests/test_leech_lean.py` (8 tests) — **audited here, not built**, because this workspace has no Lean build to run. The Python half declares I3 and it is now taken (`LEECH_LEAN_PARTS_STUDY.md`; Phase 354): 438 of 438 Lean files round-trip byte-exact by the ported part lexer, and the supplied codebook's 39,992 parts stand at 39,992 distinct Leech addresses while the permuted control loses the rank agreement. The full Python bridge is left (§1).

Three things the round can already say. The import bug that stopped the item building as supplied is fixed and pinned by a test: the codec imports `LeechLeanGolay`, not `LechLeanGolay`. The codec's codeword literal is the extended Golay code: 4,096 distinct 24-bit words, each zero or of weight at least eight, closed under XOR with its twelve `[I12 | B]` rows. And the six files carry their claims in `theorem` form with no `sorry`, `admit`, `native_decide` or `axiom` outside a comment.

**Deciding figure.** I3 taken (Phase 354, `LEECH_LEAN_PARTS_STUDY.md`): 438 of 438 Lean files round-trip **byte-exact**, 39,992 codebook parts stand at 39,992 distinct Leech addresses, and the permuted control loses the rank agreement (`474685303/526258160` undisplaced against `88452717/174879037`); marks P1-P5 met.

**Recomputed by.** `glm_universal.lean_check.check_tree`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Last altered 18 December 2026 (Phase 354: I3 taken in `LEECH_LEAN_PARTS_STUDY.md` — the part lexer round trip, the injective codebook and the permuted control; the marks P1-P5 met).*

*Created 9 December 2026 by `python3 -m glm_universal.intake scaffold leechlean` (directive D22). Every passage still marked as to be written is filled in, and the marks of §3 fixed, before any code of the round exists; the intake's measured gate refuses the study while any is left. Last altered 9 December 2026: Tier 0, §1 and the §3 marks filled from the six files in the tree and from `tests/test_leech_lean.py`. Last altered 10 December 2026: the tier-0 verdict reworded to the body's own words (audited here, not built) and the recomputed-by cell made a name that resolves.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

## 0. What this document is

A **pre-registration** for the intake of one supplied item. Not yet measured: this is a draft pre-registration written at intake. No mark has been taken, and no module of the round exists.

The item is [`source_material/ToDo/leechlean`](../source_material/ToDo/leechlean) (kind: code); its record is `leechlean` in [`source_material/INTAKE.yaml`](../source_material/INTAKE.yaml), where it stands at *tested*.

## 1. What the item offers, and what is taken from it

A Python package that addresses the recurring parts of Lean 4 files on the Leech lattice — a byte-exact part lexer (442/442 corpus files round-trip), part-to-address with an injective codebook of 39,992 parts, the Lambda/2Lambda coset layer with error correction of corrupted address streams, files as address paths over ticks, the lattice-graph of joinings, and the move algebra between addresses — with eighteen measured reports and a demo per layer.  Its codec demo runs on this workspace with numpy alone and reproduces its claim (1,686 of 1,686 ticks on the lattice, byte-exact round trip).  Its six study Lean files: four are already the tree's own `GLM/IntakeChecks/` copies and two are new (42 declaration names); one of the new two imports `RequestProject.GLM.IntakeChecks.LechLeanGolay`, a misspelled module that exists nowhere, so it cannot build as supplied.  Measured by studies/scripts/lean_to_add_census.py.

**This round takes the six Lean files, and only them.** They are in the tree at `src/lean/RequestProject/GLM/IntakeChecks/`, imported by `AxiomAuditAll.lean`, and each one carries its claim as a theorem:

| file | what it states |
|---|---|
| `Derivability` | `Derivable` over ℚ: a law follows from axioms when a combination of them equals it (`derivable_of_combination`), and fails when a linear functional separates it (`not_derivable_of_functional`), with a force example and an energy-not-from-speed example |
| `LeechLeanCodec` | the 4,096-codeword literal, `support`, `sameParity`, `parityOf`, `inLeech`, and the part slices |
| `LeechLeanGolay` | the parity block `B`, `rowMask`, `codeword`, `codewords`, and that the message→codeword map is injective, by `testBit` |
| `NextTerm` | `agreed`, `nextTerm`, and that an agreed next term is sound (`nextTerm_sound`), witnessed (`nextTerm_witness`), and absent when the candidates split (`nextTerm_none_of_split`) |
| `RuleThirtyBits` | Rule 30 as Wolfram states it (`rule30_wolfram`), the integer step and its two `testBit` laws, and 64 centre bits |
| `SporadicOrderCheck` | 26 sporadic group orders, none repeated, each factorised (`order_M11`, `order_M12`, `order_J1`, `order_M22`, …) by `norm_num` |

**What is left is the Python half**: the `leechlean` bridge (13 modules, a codebook of 39,992 parts, the coset layer, the lattice graph, the move algebra) and its eighteen reports. Two reasons. The package already has an address layer, and its own study measured it: `ADDRESS_RETRIEVAL_STUDY` found the address a real index and **beaten decisively by plain text**. So a second address layer is not the next step to absorb; it is a measurement to make before absorbing, and that is exactly what §3's I3 declares. And the item's Python half needs numpy at run time, which the package does not carry on a result path.

So this round takes the formal half, fixes the import that stopped it building, and leaves the engine for a round that measures it rather than adopts it.

## 2. The questions

* **Q1.** Do the item's own tests pass where it stands (`tests/test_leech_lean.py`)?
* **Q2.** Are its finite and arithmetical claims proved in Lean (§5)?
* **Q3.** Does taking it into the GLM help, on a figure measured against the GLM without it?
* TO WRITE: the item's own questions.

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| I1 | the item's named tests | every named test passes (`intake advance leechlean tested`) — **met 9 December 2026**: `tests/test_leech_lean.py`, 8 tests, all passing, which read the six files: present, imported by the audit, every import resolving, the codec's import spelled right, 4,096 distinct codewords, distance, XOR closure, and no hole outside a comment |
| I2 | the Lean obligations of §5 | every file is in the build, imported by `AxiomAuditAll.lean`, and the build record of `scripts/rebuild_lean.sh` (a passing `lake build`) matches it and every file it imports — **half met 9 December 2026**: all six are in the tree and imported by the audit, `lean_check` reads 434 files and 9,818 declarations, OK; the build record is the owner's, and nothing here is *built* |
| I3 | the help it gives | **the figure:** the share of the corpus's Lean files that the item's part lexer round-trips byte-exact, and whether every part receives a distinct address. **The control:** the package's existing text path over the same files, and the item's codebook with its addresses permuted. **The bar:** every file round-trips byte-exact with no file changed, every part gets a distinct address, and the permuted control must lose the addressing — otherwise the addresses carry nothing a position does not. **Met, 18 December 2026** (`LEECH_LEAN_PARTS_STUDY.md`): 438 of 438 files round-trip byte-exact, 39,992 codebook parts at 39,992 distinct Leech addresses, and the permuted control loses the rank agreement; marks P1-P5 met |
| I4 | no regression | the package's tests pass after absorption — the Lean half adds six files and two import lines, and `lean_check` and the touched tests are run |

## 4. Controls

TO WRITE: the GLM without the item, on the same frozen inputs; a shuffled or ablated variant of the item where one makes sense.

## 5. Lean obligations

* `RequestProject.GLM.IntakeChecks.Derivability` — audited
* `RequestProject.GLM.IntakeChecks.LeechLeanCodec` — audited
* `RequestProject.GLM.IntakeChecks.LeechLeanGolay` — audited
* `RequestProject.GLM.IntakeChecks.NextTerm` — audited
* `RequestProject.GLM.IntakeChecks.RuleThirtyBits` — audited
* `RequestProject.GLM.IntakeChecks.SporadicOrderCheck` — audited

## 6. What this round does not do

TO WRITE.

## 7. Files

* The item, `source_material/ToDo/leechlean`:
  * `.DS_Store`
  * `2_LEECHLEAN_STUDY/Derivability.lean`
  * `2_LEECHLEAN_STUDY/GLM Integration of Leechlean S - Z.webloc`
  * `2_LEECHLEAN_STUDY/INTAKE_snapshot.yaml`
  * `2_LEECHLEAN_STUDY/LEECHLEAN_STUDY.md`
  * `2_LEECHLEAN_STUDY/LEECHLEAN_STUDY.yaml`
  * `2_LEECHLEAN_STUDY/LeechLeanCodec.lean`
  * `2_LEECHLEAN_STUDY/LeechLeanGolay.lean`
  * `2_LEECHLEAN_STUDY/NextTerm.lean`
  * `2_LEECHLEAN_STUDY/RuleThirtyBits.lean`
  * `2_LEECHLEAN_STUDY/SCRIPTS_USED.md`
  * `2_LEECHLEAN_STUDY/SUMMARY.md`
  * `2_LEECHLEAN_STUDY/SporadicOrderCheck.lean`
  * `2_LEECHLEAN_STUDY/intake_check_final.txt`
  * `2_LEECHLEAN_STUDY/intake_record_final.txt`
  * `2_LEECHLEAN_STUDY/leech_lean.py`
  * `2_LEECHLEAN_STUDY/leech_lean_study.py`
  * `2_LEECHLEAN_STUDY/leech_lean_tools.py`
  * `2_LEECHLEAN_STUDY/leechlean_codec_compile.log`
  * `2_LEECHLEAN_STUDY/leechlean_complete.log`
  * `2_LEECHLEAN_STUDY/leechlean_report.json`
  * `2_LEECHLEAN_STUDY/leechlean_round_final.patch`
  * `2_LEECHLEAN_STUDY/test_leech_lean.py`
  * `2_LEECHLEAN_STUDY/test_leech_lean_study.py`
  * `2_LEECHLEAN_STUDY/test_leech_lean_tools.py`
  * `2_LEECHLEAN_STUDY/test_leechlean_in_glm.py`
  * `3_leech_bridge/export_from_codebook.py`
  * `3_leech_bridge/leechlean/__init__.py`
  * `3_leech_bridge/leechlean/addressing.py`
  * `3_leech_bridge/leechlean/codec.py`
  * `3_leech_bridge/leechlean/correction.py`
  * `3_leech_bridge/leechlean/cosets.py`
  * `3_leech_bridge/leechlean/embed.py`
  * `3_leech_bridge/leechlean/lattice_graph.py`
  * `3_leech_bridge/leechlean/lean_parts.py`
  * `3_leech_bridge/leechlean/leech_core.py`
  * `3_leech_bridge/leechlean/library.py`
  * `3_leech_bridge/leechlean/moves.py`
  * `3_leech_bridge/leechlean/parts_stats.py`
  * `3_leech_bridge/out/codebook.json`
  * `... and 67 more`
* The intake record: `source_material/INTAKE.yaml`, id `leechlean`.

## 8. The measurement

**I3 taken, 18 December 2026 (Phase 354).** The part lexer is ported into `reasoning/lean_parts.py` and the codebook is read by `reasoning/leech_lean.py`, reached by `tool lean parts` (see `LEECH_LEAN_PARTS_STUDY.md`): 438 of 438 `.lean` files under `src/lean` round-trip byte-exact with unchanged file digests (1,527,595 tokens); the supplied codebook's 39,992 parts stand at 39,992 distinct Leech addresses (0 collisions, 0 not in the lattice, 0 energy mismatches); 29,386 of 34,366 distinct corpus token parts are held and 4,980 are counted and named; the exact rank agreement between energy and count is `474685303/526258160` undisplaced and `276753069/311666263` all, against the permuted control's `88452717/174879037` and `103928674/205763123`; 5 of 5 marks P1-P5 hold. The full help measurement of §7 and the Lean build remain as declared.

## The folders, one at a time


The register D23 asks for: one row per folder of the supplied item,
what it holds, and its verdict. `named` means the study names the
folder and does not read it; `unread` means the study does not name
it at all. Neither is a reading, and the census counts both.


| folder | what it holds | verdict |
|---|---|---|
| `2_LEECHLEAN_STUDY/` | 25 files: 7 Python, 6 Lean, 3 markdown, 2 YAML, 2 text, 2 logs, 1 report JSON, 1 patch, 1 webloc; the round's port and tool are absent from the tree, its six Lean files stand (five byte-identical, the codec repaired) | taken |
| `3_leech_bridge/` | 17 files: 14 Python, 3 JSON | taken |
| `data/` | 17 files: 15 JSON and one `.npz` | no code |
| `demo/` | 10 files: 4 Python, 4 text, 2 Lean | taken |
| `docs/` | 4 Word documents | no code |
| `figures/` | 18 PNG figures | no code |
| `leechlean/` | 14 Python files, the engine | taken |

`3_leech_bridge/` is taken on 21 December 2026 (Phase 422) in [`LEECH_BRIDGE_STUDY.md`](LEECH_BRIDGE_STUDY.md): all 17 files are classified (14 Python, 3 JSON), marks F1-F8 are met, the 39,992-part codebook equals the supplied data codebook on every key and address with every address in the tree's Leech lattice, the 442-file move corpus has 80,361 distinct moves over 1,487,183 ticks all in the lattice and matches its summary, the class map gives 63,257 class words of rank 24 with one zero-class move (8,824 occurrences) and zero homomorphism failures on all 442 sequences, the distinct type census `{0: 1, 2: 526, 3: 39992, 4: 39842}` and q-form checks hold, and the exact move statistics match the rounded demo top five and mean/median/top-50 figures; the supplied float, SVD, KD-tree, random, wall-clock and old 442-file snapshot claims are refused, and the result is reached by `tool leech bridge` and `tools leech-bridge` with 10 focused tests.

`leechlean/` is taken on 21 December 2026 (Phase 432) in [`LEECH_ENGINE_STUDY.md`](LEECH_ENGINE_STUDY.md): the 14 Python files (125,648 bytes, SHA-256 `d9543bd6...93bd`) are read statically and their sibling stored data is audited exactly; audit marks M1-M6 are met 6/6 and study marks H1-H8 6/8 with two pre-registered clauses H5 and H6 missed on the stored records (5 of 25 shared joins match, 20 refused; correction sieve sums are 1,500 not 2,800); the codebook has 39,992 distinct Leech addresses, 39,390 occupied cosets with minimum squared distance 32, 442 exact codec round trips, 55,269 contexts, 1,746 stitch ticks and 120 sample ticks matching `Code.lean`; the file subgraph has 137 nodes and 415 exact edges; 12 claim families and six perturbations are refused; the engine is not float-free and no Lean verification is claimed; `tool leech engine` and `tools leech-engine` with 8 focused tests put the result on the path.

`demo/` is taken on 21 December 2026 (Phase 433) in [`LEECH_DEMO_STUDY.md`](LEECH_DEMO_STUDY.md): the 10 files (4 Python, 4 text, 2 Lean; 36,459 bytes; SHA-256 `cdea94f4...2c24`) are read in full and their finite claims re-derived exactly; marks M1-M6 and G1-G8 are met 8/8; the sample file is byte-identical to the current `Golay/Code.lean` with 1,686 tokens, all on the Leech lattice, byte-exact round trip, energy 42,200 and path squared 450,896; the stitched file is exactly the rename plus corollary with 1,746 ticks, 1,053 structural, re-derived 1,741 context-verified, 0 part-known, 5 new, 1,736 known joins and 9 new, four new parts and byte-exact projection; the directed move repertoire has 80,361 moves over 1,487,183 ticks, the top six match, and the proof journey has 216 ticks, net squared 368 and tortuosity 154.1; `kw:theorem` is class type 2 and 1,670/1,686 is `835/843` (prints 99.1%); the random shuffle, correction run, class-pairing sample, sampled query, move models, corpus medians and old 442-file snapshot are refused, eight claims and six perturbations in all; no new application gain is claimed; `tool leech demo` with eight topic routes, `tools leech-demo` and 8 focused tests put the result on the path. The owner-side build for `2_LEECHLEAN_STUDY/` remains open.

The pre-registered representation diagnostic is measured in [`LEECH_ABLATION_STUDY.md`](LEECH_ABLATION_STUDY.md) (21 December 2026, Phase 434). On the current 444-file tree (370 train, 74 test; 1,290,706 training transitions; 232,995 held-out transitions; 1,024 context parts), marks B1-B8 are met 8/8: plain text 95,931 (41.2 %), raw 24-integer features 79,327 (34.0 %), current Leech codebook 78,872 (33.9 %), current class words 73,231 (31.4 %), unique 24-bit class assignment 73,231 (31.4 %), random-class control 76,510 (32.8 %). The unique repair changes 602 words (7 in context) and no hit count; the random control beats the current class words by 3,279 hits. No application gain is claimed, no held check ran, no stored measurement was retaken and no Lean verification is claimed; the supplied item is unchanged.

`2_LEECHLEAN_STUDY/` is taken on 21 December 2026 (Phase 436) in [`LEECH_ROUND_STUDY.md`](LEECH_ROUND_STUDY.md): the 25 files (646,404 bytes, digest `ff8f24f2...784b`) are classified and read statically; marks R1-R8 give 4 met (R1, R3, R5, R8) and four findings on the supplied round: its claimed port is not in the tree (the tree's `leech_lean.py` is the 403-line part-address book of Phase 354, the tools and study modules, the data core and the four test files are absent, and `tool leechlean` with its routes, the evaluation cases and the provisional entry are absent), its compile claim contradicts its own logs (`EXIT 137` for the codec, `ABORT` in the complete log), its 15/15 help cannot be reached (all 15 questions and 6 controls are refused, 0 of 6 held), and its gate did not close (stage `tested`, 3 gaps, final check `45 records; 53 error(s)` FAILED); what stands is the Lean half (six files, five byte-identical, the codec differing only by the repaired import, all six in `AxiomAuditAll.lean`, 98 declarations with 0 code `sorry`, `admit`, custom `axiom` or `native_decide`) and the stored report's integer arithmetic (15 right, 0 wrong, baseline 0/15, 6 controls, part 42.5% and move 51.6%, margin 91 per-mille); the supplied Python files are read statically (6 of 7 exact, the item battery imports numpy, two library files import random); no held check ran, no stored measurement was retaken and no Lean verification is claimed; `tool leech round` and `tools leech-round` put the audit on the path. The owner-side build for `2_LEECHLEAN_STUDY/` remains open.

*Last altered 21 December 2026 (Phase 436: folder `2_LEECHLEAN_STUDY/` moved from `named` to `taken` in `LEECH_ROUND_STUDY.md`).*

*Last altered 21 December 2026 (Phase 434: `LEECH_ABLATION_STUDY.md` measured the held-out next-part diagnostic; marks B1-B8 met 8/8).*

*Last altered 31 December 2026 (Phase 544: `LEECH_ABLATION_STUDY.md` recomputed on the 444-file tree; marks B1-B8 still met 8/8).*
*Last altered 31 December 2026 (Phase 543: `LEECH_ABLATION_STUDY.md` recomputed on the 442-file tree; marks B1-B8 still met 8/8).*

*Last altered 21 December 2026 (Phase 433: folder `demo/` moved from `named` to `taken` in `LEECH_DEMO_STUDY.md`).*

*Last altered 21 December 2026 (Phase 432: folder `leechlean/` moved from `named` to `taken` in `LEECH_ENGINE_STUDY.md`).*

*Last altered 21 December 2026 (Phase 422: folder `3_leech_bridge/` moved from `named` to `taken` in `LEECH_BRIDGE_STUDY.md`).*

*Last altered 13 December 2026 (D23: the folder register -- every folder of the supplied item, with what it holds and its verdict).*
