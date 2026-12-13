# Spatial Arithmetic — the encoding, the operator channel and the precedence claim

## Tier 0 — the coarse read

**Question.** Does the supplied item `spatial_arithmetic_study` help the GLM as it offers, once its tests pass, its finite claims are proved in Lean and its help is measured?

**Verdict.** measured: six marks are read in §9 — I1 to I4 met, I5 written and statically checked with its build record owed, I6 read on the declared scope and not claimed — the review cut two of §4's declarations, the flat copy of the Cube surface layer is retired so that every Lean name has one definition, and the help is zero. Phase 252 gives it one road: the item's three claims answer a question (`tool spatial
arithmetic`, §10). Phase 253 reads it on the machine's own structures (§11): the
encoding names a structure's size and nothing else, and at a structure's own
scale the channel reads nothing, so the item is available and is not an
instrument on an information structure.

**Deciding figure.** 41 of 41 round trips, 16 of 16 interior reads, and 9 of 9 expressions agreeing while the left-to-right control separates 3; and on the machine's own structures 3 of 3 sizes read with each value naming its count again, while 25 of 25 distances at a structure's own extent read nothing.

**Recomputed by.** (hand-written argument; nothing to recompute)

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 7 December 2026 by `python3 -m glm_universal.intake scaffold spatial_arithmetic_study` (directive D22). Every passage still marked as to be written is filled in, and the marks of §3 fixed, before any code of the round exists; the intake's measured gate refuses the study while any is left.*

*Last altered 13 December 2026 (Phase 256: §15 -- `aristotle/` taken by its most developed system, the Leech-lattice shortcut, read on the machine's own Golay code).*

## 0. What this document is

A **pre-registration** for the intake of one supplied item. Not yet measured: no mark has been taken, and no module of the round exists. The marks of §3 are fixed here, before the code that reads them; the baseline in §8 is taken from the item as supplied, in a scratch copy, so that nothing of it is altered to read it.

The item is [`source_material/ToDo/spatial_arithmetic_study`](../source_material/ToDo/spatial_arithmetic_study) (kind: full study, 14 MB); its record is `spatial_arithmetic_study` in [`source_material/INTAKE.yaml`](../source_material/INTAKE.yaml), where it stands at *triaged*.

*Created 7 December 2026 by `python3 -m glm_universal.intake scaffold spatial_arithmetic_study` (directive D22); its sections filled and its marks fixed the same day, before any code of this round.*

## 1. What the item offers, and what is taken from it

Spatial Arithmetic: computing with 3D geometric relationships, with its ARC-AGI part and paper

The arithmetic core is one script, `experiments/spatial_arithmetic_final.py` (28 KB), which carries both the engine and the item's own tests. Four claims are taken, each quoted from the README or read off the script:

* **(a) operand encoding.** A number is a non-planar unit-distance cycle; `encode_operand` gives it `n = 2|v| + 4` nodes, `+1` when the value is negative, and `decode_operand` returns `±((n − 4) // 2)`, the sign from the parity of `n − 4`. The README states the decode as `value = ±((nodes - 4) / 2)` and gives the table `+5 → 14`, `−3 → 11`, `0 → 4`.
* **(b) the operator channel.** `OPCODE_TABLE` reads the distance between two shapes, as a ratio to the larger radius and rounded to an integer, into one of four operations: `3 → MULTIPLY`, `4 → ADD`, `5 → SUBTRACT`, `6 → DIVIDE`.
* **(c) precedence.** `observe_expression` decodes every operand and opcode, then evaluates in two passes (multipliers 3 and 6 first, then 4 and 5). The README justifies this by placement: "By placing MULTIPLY closer than ADD, `3 + 4 × 5` naturally evaluates as `3 + (4 × 5) = 23`".
* **(d) exactness.** Division returns `Fraction`, "exact rational arithmetic with no floating-point error".

Its stated figures are taken as claims to check, not as evidence: parity 42/42, the unsigned pipeline 1452/1452, the signed pipeline 768/768, expressions 9/9.

**Left for another round.** The `ARC_AGI/04` corpus (361 files of encodings, tables and benchmark data), `PAPER.html`, `demo.html`, `STUDY.md`'s survey of what is not yet built, and the superseded scripts `spatial_arithmetic_v2.py` to `v4.py` — none of them changes the four claims above, and the item's own file list marks them as earlier versions or a separate programme. `ubp_eml_alu_sovereign.py` and the `aristotle/` folders are likewise left: they are the engine the encoding came from, not the claim taken.

## 2. The questions

* **Q1.** Do the item's own tests pass where it stands, and is the figure it prints its own (§8)?
* **Q2.** Is the encoding of (a) a bijection between the integers of a declared range and the node counts it gives them — and is the decode its left inverse on every one?
* **Q3.** What carries the operation: the geometry, or an integer read off it? The channel is `round(d / radius)` into a four-entry table, so the question is what happens to the reading as the ratio moves, and where the precedence of (c) is decided.
* **Q4.** Does taking it into the GLM help, on a figure measured against the GLM without it, and does any of it pay its way as a surface?
* **Q5.** Are its finite and arithmetical claims proved in Lean (§5)?

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| I1 | the item's own tests | `experiments/spatial_arithmetic_final.py` exits 0 in a scratch copy, reporting 0 failures, the counts being the run's own and not the README's |
| I2 | the encoding is a bijection | over the declared range −20 to 20 (41 values), `n(v) = 2\|v\| + 4 + [v < 0]` is injective and `±((n − 4) // 2)` is its left inverse on all 41, checked in integer arithmetic only (D7) and written independently of the item's script |
| I3 | the operator channel is one integer, read at a threshold | the reading is unchanged while the ratio stays inside `(m − ½, m + ½)` for the table's `m`, and no round returns a multiplier outside {3, 4, 5, 6} when the ratio is held within ½ of one of them; declared as the check that the channel carries one integer and not a continuum |
| I4 | precedence is the table's, not the arrangement's | the nine declared expressions agree with exact `Fraction` arithmetic under standard precedence on all nine, and the precedence pass depends only on the decoded multipliers — a scene rebuilt with the same multipliers in the same order and different distances gives the same answer, which is the control |
| I5 | the Lean obligations of §5 | every file is in the build, imported by `AxiomAuditAll.lean`, and the build record of `scripts/rebuild_lean.sh` matches it and every file it imports; the stages may pass under `intake lean-defer` if the owner defers the build |
| I6 | no regression, and the help | the package's tests pass after the round; the help is stated as the figure I3 and I4 give, with the control of §4 — if no surface pays its way, the round records that and installs nothing, which is a result and not a failure to reach one |

## 4. Controls

* **The GLM without the item.** The same nine expressions evaluated in the package's own `Fraction` arithmetic under standard precedence. It is the reference the item's answers are compared against in I4, and it is computed without any geometry.
* **The geometry removed.** The same expressions evaluated from the decoded labels and multipliers alone — no shapes, no distances, no rounding. If the item's answers and these agree on all nine, the geometry carried no information the labels did not; the control does not decide whether the encoding is *valid*, only whether it is *load-bearing* for the answer.
* **The arrangement permuted.** A scene built with the same multipliers in the same order but different gap distances (within ½ of each multiplier) must give the same answer. This is the control I4 names: it separates the table from the placement.
* **The threshold off by half.** Ratios moved to `m ± ½` are the boundary; moved to `m ± ½ ± ε` they fall to a neighbouring multiplier. The round reports which side each declared perturbation lands, rather than asserting robustness it has not measured.

## 5. Lean obligations

One file, `RequestProject/GLM/SpatialArithmetic.lean`, imported by `AxiomAuditAll.lean`, stating the two claims that are finite and arithmetical. The file was already in the tree, and it already carries the encoding — `nodeCount`, `decodeNodeCount`, `nodeCount_roundtrip` and `nodeCount_injective` — because an earlier round formalised the same codec from the two archive scripts the item was built on; this round adds the section that reads the *final* script's table, and records one step of drift between the two (see §9).

1. `n(v) = 2|v| + 4 + [v < 0]` is injective on ℤ, and `±((n(v) − 4) // 2) = v` for every `v` — the encoding is a bijection onto its image, which is I2's claim without the range bound.
2. The four multipliers are distinct and strictly ordered `3 < 4 < 5 < 6`, and the two-pass evaluation applied to a three-operand expression gives the same value as the parenthesisation standard precedence names — which is I4's arithmetic content, stated on a symbolic expression rather than on the nine cases.

Neither needs an enumeration or a decision procedure beyond `omega`; the range bound of 41 values in I2 stays in the Python check, where it belongs. Nothing in §1's (b) or (c) about *shape* is a Lean claim, and the round does not pretend otherwise.

## 6. What this round does not do

It does not port the geometry. Nothing of the round reads a coordinate or a float: the node count and the rounded multiplier are integers, and every comparison is exact (D7). It does not reproduce the `ARC_AGI/04` corpus's benchmarks, the paper, or the interactive demo, and it does not take `STUDY.md`'s list of built-but-unintegrated channels (the dihedral angle channel, fractional binding) — those are offers for a later round, named in §1 as left.

It also does not assume the item pays its way. The four claims taken are an encoding and a lookup; the GLM already carries exact rational arithmetic, so the honest outcome may be *measured and not installed*, recorded in §8 with the reason. That is written here, before the reading, so that it cannot be read as a retreat after one.

## 7. Files

* The item, `source_material/ToDo/spatial_arithmetic_study`:
  * `.DS_Store`

**Moved on 13 December 2026.** The ARC-AGI programme was moved out of the item
to `source_material/ToDo/ARC_AGI` by the owner's instruction: it is a separate
programme and not part of this unit.  Its files are byte as supplied; only the
path changed (§13).  The entries below beginning `ARC_AGI/` are now under that
folder.

  * `ARC_AGI/.DS_Store`
  * `ARC_AGI/04/.DS_Store`
  * `ARC_AGI/04/20.08.26bak_README.md`
  * `ARC_AGI/04/BENCHMARKS.md`
  * `ARC_AGI/04/CALIBRATION_LOG.md`
  * `ARC_AGI/04/Elements encoding experiment:test_Barnes256.txt`
  * `ARC_AGI/04/MOG_experiment_1.txt`
  * `ARC_AGI/04/README.md`
  * `ARC_AGI/04/bak_4.8.26_README.md`
  * `ARC_AGI/04/data/benchmark_20260802_164212.json`
  * `ARC_AGI/04/data/benchmark_final_20260802_165333.json`
  * `ARC_AGI/04/data/bond_encodings.json`
  * `ARC_AGI/04/data/e1_e2_kb_pair_sweep.json`
  * `ARC_AGI/04/data/e3_kb_reactions.json`
  * `ARC_AGI/04/data/e4_balance_study.json`
  * `ARC_AGI/04/data/e5_per_bit_leech_wide_search.json`
  * `ARC_AGI/04/data/e6_composite_metric.json`
  * `ARC_AGI/04/data/e6_seed_offset_sweep.json`
  * `ARC_AGI/04/data/e6_stacked_mog_search.json`
  * `ARC_AGI/04/data/e7_encoding_spec_study.json`
  * `ARC_AGI/04/data/element_encodings.json`
  * `ARC_AGI/04/data/golay_mog_results.json`
  * `ARC_AGI/04/data/learned_patterns.json`
  * `ARC_AGI/04/data/molecule_encodings.json`
  * `ARC_AGI/04/data/training_bond_geometry.json`
  * `ARC_AGI/04/data/training_full_table.json`
  * `ARC_AGI/04/data/training_log.json`
  * `ARC_AGI/04/data/training_run_001.json`
  * `ARC_AGI/04/data/training_run_002.json`
  * `ARC_AGI/04/data/training_run_003_molecules.json`
  * `ARC_AGI/04/data/training_run_004_bonds.json`
  * `ARC_AGI/04/elements.md`
  * `ARC_AGI/04/encoding_definition_attempt_03-08.26/.DS_Store`
  * `ARC_AGI/04/encoding_definition_attempt_03-08.26/ARISTOTLE_SUMMARY.md`
  * `ARC_AGI/04/encoding_definition_attempt_03-08.26/GOLAY_MOG_PERIODIC_TABLE_PLAN.md`
  * `ARC_AGI/04/encoding_definition_attempt_03-08.26/LIGHTSPEED_STUDY_SYNTHESIS.md`
  * `ARC_AGI/04/encoding_definition_attempt_03-08.26/README.md`
  * `ARC_AGI/04/encoding_definition_attempt_03-08.26/RequestProject/.gitkeep`
  * `ARC_AGI/04/encoding_definition_attempt_03-08.26/RequestProject/GolayMOG.lean`
  * `... and 361 more`
* The intake record: `source_material/INTAKE.yaml`, id `spatial_arithmetic_study`.

## 8. The measurement

The baseline only, taken 7 December 2026 in a scratch copy (`/tmp/sa_measure/item`, outside the tree) so that nothing of the item was altered to read it: `experiments/spatial_arithmetic_final.py` exits 0 with `✓ ALL TESTS PASSED`, 10 test blocks, 19 check marks and 0 failure marks, and prints its own figures — `1452/1452 = 100.0%` for the unsigned pipeline and `768/768 = 100.0%` for the signed one. The counts are the run's own; the README's 42/42 parity figure and 9/9 expression figure are claims §3 checks and this baseline does not settle.

One thing of the tree has to be said here, because it is a property of what was supplied and not of what the round does: `ARC_AGI/04/scripts/ubp_unified_v5.py` is a relative link to `../../GMHGL/ubp_unified_v5.py`, a folder the item was not supplied with, so the link dangles. It is recorded, not repaired (D22: files byte as supplied, links as supplied). The intake's scratch copy for an item's own test now copies a link as a link rather than following it — without that the whole copy failed on this one entry — so the test above runs, and no file of the item was touched to make it run.

All six marks are read in §9; I5's build record is owed there, and the manifest's `marks` moves only for what §9 reads.

## 9. The readings

Four of the six marks are met here — I1 to I4 — with I5 written and statically checked and its build record still owed, and I6 read on the scope §3 declares and not claimed.

Taken 7 December 2026 in `reasoning/spatial_arithmetic.py`, exact throughout — integers and `Fraction`, no float on a path that feeds a reading (D7) — with `tests/test_spatial_arithmetic.py` holding the fifteen tests that keep each figure where it stands.

**I1 is met.** The item's own test, `item:experiments/spatial_arithmetic_final.py` in the ledger, runs in the intake's scratch copy and exits 0: 10 test blocks, 19 check marks, 0 failure marks, and the script's own `1452/1452` and `768/768`. The counts are the run's own, as the mark asks; nothing in this study supplied them.

**I2 is met.** Over −20 to 20, `n(v) = 2|v| + 4 + [v < 0]` gives 41 distinct node counts and `±((n − 4) // 2)` returns every value. The check is written independently of the item's script and reads no coordinate: the counts are integers, and the round trip is integer arithmetic.

| what is measured | reading |
|---|---|
| values read | 41, from −20 to 20 |
| distinct node counts | 41, spanning 4 to 45 |
| round trips through `n` and back | 41 of 41 |
| counts below the base (3, 2, 1, 0) | each decodes to 0, as the item's own guard does |

**I3 is met.** The channel is `round(d / radius)` into four multipliers, so the question is what it carries. Over `m` in 3, 4, 5 and 6, every ratio at `m ± 3/8` and at `m ± 49/100` — sixteen interior reads — returns `m`, and no ratio inside the half-interval returns anything else. At exactly the boundary the tie rule decides, and the round reports where each tie lands rather than claiming a half-open interval it has not measured: 3.5 reads 4, 4.5 reads 4, 5.5 reads 6 and 6.5 reads 6, all four inside the table, while 8.5 falls outside it and reads nothing. One integer, read at a threshold.

**I4 is met.** The nine expressions of the item's own test agree with exact `Fraction` arithmetic under standard precedence on all nine, and the left-to-right control separates exactly three of them — `10-2x3`, `1+2x3+4` and `-5+3x(-2)` — which is what a precedence claim has to show: agreement where the readings coincide says nothing, and these three are where they do not. The placement control closes the second half: a gap of `m × r` between shapes of radius `r` gives the ratio `m` exactly, so all four multipliers read the same at radii 1, 3 and 5, and the answer does not depend on how large the arrangement is. Division is exact by construction (`7/3` is `Fraction(7, 3)`, not a float), and division by zero raises rather than producing one.

**What the three readings together say.** The encoding is a linear bijection between the integers and the node counts at or above 4 — the geometry gives a shape one integer and nothing more — and the operation is one integer read off a distance and looked up in a four-entry table, with the precedence taken from the table's order rather than from the arrangement. So the item's four claims hold, and what holds is an encoding and a lookup. The GLM already carries exact rational arithmetic, so the round **installs nothing**: the reading is a measurement, `reasoning/spatial_arithmetic.py`, and no surface rests on it. That is the outcome §6 said could be the honest one, written before the reading was taken.

**I5 is written and statically checked; its mark is not met here.** The encoding claim of §5 was already in `RequestProject/GLM/SpatialArithmetic.lean` — `nodeCount_roundtrip` and `nodeCount_injective` state exactly I2's arithmetic, with `even_nodeCount_iff_nonneg` saying where the sign is kept — and this round added §4 of that file for the final script's table and its precedence: `ratioMultipliers_nodup` and `ratioMultipliers_ordered` (3, 4, 5, 6 distinct and strictly ordered) and `readings_separate` (`1 + 2 × 3` is 7 where the left-to-right control reads 9). A review of that first draft cut two of its declarations: `ratio_at_any_radius` (`m · r / r = m`) was not one of §5's obligations and its docstring claimed a geometric fact about arrangements that the identity does not establish, and `twoPass_is_standard` stated `twoPass a b c = a * b + c` by `rfl`, which restates the definition rather than proving anything. The review also corrected `twoPass` itself: it read `a * b + c`, so the docstring's `1 + 2 × 3` was false of the term it named, and it now reads `a + b * c`. No `sorry`, no `axiom`, no `native_decide`; `python3 -m glm_universal.lean_check` reports OK, and the file is in `AxiomAuditAll.lean`'s import list, which `tests/test_axiom_guard.py` checks. I5's met-when also asks for the build record of `scripts/rebuild_lean.sh`, which runs on the owner's machine, so the build record is owed and the mark is written and statically checked rather than met, `intake lean-defer` being the owner's route past it.

One finding belongs to the record rather than to a mark. The file's §2 formalises an *earlier* version of the codec, where the operation is a clearance in edge lengths of `4, 5, 6, 7`; the script the item supplies reads a *distance ratio* of `3, 4, 5, 6`. The same four operations, one step apart: the round proves the ordering and the precedence for the table the final script actually has, and says where the older table sits, rather than relabelling the formalisation to match.

**I6 is read on 7 December 2026: its gate is green on the scope §3 declares, and the package-wide sentence it asks for is still not true.** The gate it names is that the package's tests pass after the round, and the first reading of it was withheld because five failures stood: two in `tests/test_dates.py` and three in `tests/test_exactness.py`. All five were repaired rather than waived. The dates pair had one cause — a sentence in `tests/test_lean_address.py` about the stored address table began with the word `Created 4 December 2026`, the dates tool reads any such phrase as the file's creating, and the file's own older stamp of 31 October 2026 then read as “altered before it was made”; the sentence now states the table's date as prose and no stamp was moved. The exactness three had one cause too — `corpus/lean_deliveries.py`, `reasoning/machine_reading_frozen.py` and `reasoning/meta_evidence.py` each opened a `hashlib` entry point of their own, which the digest inventory reported as an undeclared site and which the D3 rule forbids the kernel outright; all three now take their digest from `integrity.file_digest`, the package's one digest layer (D21), the value each computes unchanged. Re-run after both repairs the gate reads **195 passed, 1 skipped, 0 failed, 205 subtests** over the nine files named above plus `tests/test_lean_deliveries.py` and `tests/test_dates.py`, with `tests/test_exactness.py` 27 of 27.

What then kept the mark open was a different five, in `tests/test_lean_address.py` — a file the declared scope never covered, red for pre-existing reasons of its own. Three followed from the Lean tree holding two copies of one layer: `RequestProject/GLM/Cube/Surface.lean` and `RequestProject/GLM/CubeSurface.lean` both sat in `AxiomAuditAll.lean` and declared 80 of the same names, and `Cube/Stabiliser.lean` and `CubeStabiliser.lean` 48 more, so `test_no_duplicate_names`, `test_names_are_fully_qualified_and_unique` and `test_the_shuffle_is_a_permutation_of_the_feature_addresses` failed on them — 128 names declared twice, 9,873 declarations for 9,745 of them. The pair retired is the flat one, and which copy is canonical was already recorded rather than decided here: `salvage_second.py` reads `Cube/Surface.lean` and `Cube/Stabiliser.lean`, `ENTRY.md` calls that pair the re-verified and extended form the restoring round left, and `Cube/HexTiles.lean` already carries every `GF(4)` definition the flat surface declared for itself, so the 22 names it did not repeat were not lost with it. `lean_check --write-audit` regenerated `AxiomAuditAll.lean`'s import list without the two modules and reports OK on 427 files and 9,696 declarations, with no duplicate-declaration warning; the address book rebuilt at **9,723 declarations over 420 files**, and every name is now declared once. The fourth was the citation scanner: Python joins adjacent string literals at compile time, so a name broken across two lines to keep the width is one name in the source, and the scan now joins the fragments before it looks for names — it had read `GLM.SeedLayers.lattice_` as a whole citation because `character_ne_pi` sat on the next line. Two of the names it reported are illustrations rather than citations — `lean_address.py` names a family that had gone from the tree, and `session.py` gives one example of how a name splits into words — and both are now recorded as illustrations; `test_session.py` joins the fixture list, because the declarations it hands the context reader are made up. The fifth was this study's neighbour: `corpus --remeasure` wrote fresh measurements of the 9,723 declarations and `corpus --write` regenerated `LEAN_ADDRESS_STUDY.md`'s block, which now states **9,723 declarations checked**, with `FIGURES.md` re-rendered at 426 files and 105,288 lines. Re-run, the gate reads **266 passed, 2 skipped, 0 failed, 228 subtests** across the ten files, `tests/test_lean_address.py` alone reading 71 passed and 23 subtests, and `figures --check` matches a fresh computation. That is the gate green on what §3 declares, and the package-wide sentence the mark asks for is still not true — for a reason this round did not make and cannot repair in its own time. Thirty of the tree's fifty-nine measurement caches are stale: their digests moved when `runtime/parser.py`, `runtime/session.py`, `runtime/tct_engine.py` and `runtime/toolbox.py` were edited earlier in this session, and restoring the two retired Cube files leaves the count at thirty unchanged, which is how the retirement is cleared of being the cause. A stale cache fails the test that asserts it — `tests/test_query_escalation.py` passes seventeen cases and then errors on `the measurement cache is absent or stale; re-take it with … tools queryesc --write` — and re-taking a single cache here takes more than three minutes, so the close's stage 0 is hours of work and is named as owed rather than run. `corpus --check` is red for a second and separate reason that no re-take clears: `machine_reading_frozen` is a cached module with no re-taking command in `tools.py`, and the census counts a cache without a command as a failure by construction, so that gate cannot pass in this tree at all. Both are written into the ledger's next step; neither is a failure of the item's arithmetic, and neither is hidden.

The help half of I6 is stated, and the help is zero. No surface is installed, and what the round contributes is the finding: the item's four claims are an encoding and a lookup the package already carries in exact arithmetic. §6 said before the reading that this could be the honest outcome, so it is recorded as one.

## 10. The reading, reached by a question

§9 left the item's reading with no road from a question to it. Phase 252 adds
one, and declares what it must show **before** the reading below was taken:

| mark | what it claims | met when |
|---|---|---|
| **S1** | the tool line reads the item's three claims and can fail | `tool spatial arithmetic` prints the three marks before the figures and exits 0 at 3 of 3, and a planted wrong reading (I4's agreement at 8 of 9) makes the same line exit 1 and name I4 |
| **S2** | a question reaches it | one declared English opening maps to the tool, `GLM.py -q "what is the spatial arithmetic"` answers from the toolbox surface, and no declared question of another surface moves its verdict with the openings on and off (`test_connected_two`'s W6) |
| **S3** | the part is not idle, by the census's own rule | `tools idle` reports no idle part, and the wiring census reaches the module with nothing undeclared or stale |

What the marks deliberately do not claim: no query kind is added (the toolbox
is the repository's own road to a module, CONNECTED_MACHINE_STUDY C4), and
**I5 stays owed** — the Lean obligations are written and statically checked and
no build record exists, so this study is not Lean verified by this round.

**The reading, taken 13 December 2026: S1, S2 and S3 met.**

* **S1.** `python3 -m glm_universal.tools spatial-arithmetic` prints
  `spatial arithmetic: marks 3/3 read here met` before any figure and exits 0.
  With I4's agreement planted at 8 of 9 the same line reads
  `marks 2/3 read here met, missed I4` and exits 1;
  `test_the_tool_line_moves_when_a_mark_does` plants exactly that, so the line
  is a check and not a print.
* **S2.** `phrase_tool("what is the spatial arithmetic")` returns
  `tool spatial arithmetic`, and `GLM.py -q "what is the spatial arithmetic"`
  answers `SURFACE toolbox (phrased, after the planner refused)` with the
  item's own figures, 9.3 s end to end. `test_connected_two` passes whole —
  15 tests, 129 subtests — so no declared question of another surface moves
  its verdict with the openings on and off (W6).
* **S3.** `tools idle` reads 56 tools, 36 reached by a question, and nothing
  idle; the wiring census reads **231 of 289** reasoning modules reached and
  58 declared, with `undeclared` and `stale_declarations` empty.

The help is no longer zero: one road runs from a question to the item's own
reading. The item's record carries the run — `intake use` recorded a pass on
13 December 2026 — and the intake's never-run backlog falls from 8 to 7
(`constants.INTAKE_NEVER_RUN`). Nothing else moved: no query kind was added,
no Lean build ran, and I5 is still owed to the owner's machine.

## 11. Is the item useful on the machine's own structures?

§9 left the item as an encoding and a lookup, and §10 gave it a question.  A
user asked what §9 does not answer: can the machine use this while it
investigates an information structure?  Two marks are declared here, before the
reading.  Both are read through `tool spatial arithmetic`, and the counts are
the machine's own (`substrate.mog`), not a table typed here (D21).

| mark | what it claims | met when |
|---|---|---|
| **S4** | the encoding reads a structure's size and nothing else | each of the machine's structures decodes, its value re-encodes to the same count and its magnitude is `(count - 4) // 2`, while a structure of fewer than four parts falls out of the image; the tool line exits 1 when one does |
| **S5** | the channel reads nothing at a structure's own scale | with the radius the structure's whole extent (24 parts), every distance 0 to 24 reads nothing (25 of 25), while the radius that makes the ratio `m` reads all four multipliers |

What the marks do not claim: that the item is useful.  S4 can be met by a
reading that says the item is **not** useful, and that reading would go in the
record.  Nothing is installed by §11: the module stays a measurement, and the
tool line gains the two clauses and their control.

**The reading, taken 13 December 2026: S4 and S5 met.**

* **S4.** The machine's three structures read: the carrier's 24 coordinates
  name 10, the code's 4,096 codewords name 2,046, and its 759 octads name
  −377. Each value re-encodes to its own count (`nodes(10) = 24`,
  `nodes(2046) = 4096`, `nodes(-377) = 759`), its magnitude is
  `(count - 4) // 2` and its sign comes from the count's parity. So the
  reading is the count in another form: the encoding says how many parts a
  structure has, and nothing else about it. A structure of three parts falls
  out of the image — the item's guard returns 0, which is not a reading of
  that structure — and the tool line exits 1 with `fell out of the image`
  when a fourth, planted structure is below the base
  (`test_the_tool_line_moves_when_a_structure_does_not_read`).
* **S5.** With the radius the structure's whole extent (24 parts), the ratio of
  a distance to the extent is at most `1`, so all 25 distances from 0 to 24
  read nothing: `2.5` is the table's lowest boundary. The control puts the
  radius at `d / m` and reads all four multipliers, 4 of 4. The channel is not
  scale-free: it carries one integer when a caller picks the radius that makes
  the ratio 3 to 6, and carries nothing at a structure's own scale.

**The answer to the question that was asked.** The item is **available** — a
tool line, a CLI and a question (§10) — and it is **not useful as an
instrument** on an information structure: the encoding reads the number of parts and gives
it back written differently, and the channel needs a radius chosen for it.
What it is useful for is what §9 and §10 give: the item's own claims, read
exactly and reachable by a question.  Nothing is installed by §11.

**§11 read the encoding only.**  A user asked the wider question -- the item
is a *method of calculating*, so what of its calculator? -- and that is §12.

## 12. The calculator: a layout of shapes computes a value

§9 read the encoding, the channel and the precedence, and treated the
engine's placement as a test fixture.  It is more than that.  The item's
`build_expression` lays operand shapes on a line at gaps that name the
operation, and its `observe_expression` reads the sizes back to values and the
gaps back to operations.  That is a **calculator**: the answer comes from the
layout, not from the expression.  Two further rules calculate: `natural_add`
joins two shapes at one edge, and `MODIFIER_TABLE` reads one of five unary
modifiers from an angle, so four binary operations and five modifiers give
twenty operations.

`reasoning/scene_calculator.py` takes those three rules exactly.  A scene is a
list of node counts and one exact position for each shape's centre; every
shape has one unit of radius, so a gap is the multiplier exactly (§9's I4
placement control says the reading does not depend on the radius).  The reader
is given the sizes and the positions and nothing else: no order, no operator
name, no value.

| mark | what it claims | met when |
|---|---|---|
| **T1** | the calculator computes | the nine expressions of the item's own test are laid out and read back, all nine agree with exact `Fraction` arithmetic under standard precedence, and a planted wrong computation makes the tool line exit 1 |
| **T2** | the reader works from the layout alone | the reader is given the counts and the positions *in a shuffled order* and recovers the same terms and answer, while a gap outside the table refuses |
| **T3** | the join's limit is exact | on all seven declared pairs without a sign the merged count names the sum, and on all five declared pairs with a sign it names `|a| + |b|` (or that and one) and not the sum, so the merge carries sizes and not signs |
| **T4** | the angle channel is twenty operations | five modifiers read from a whole-degree angle with integer edges, each applied exactly at one value, a reciprocal of zero refusing and an angle outside 0 to 180 refusing |

What the marks do not claim: that the arithmetic is new.  It is the GLM's own
exact arithmetic, read through `spatial_arithmetic.evaluate`; the gain is the
route -- a layout of parts and sizes can be read, and a value can be computed
from it.

**The reading, taken 13 December 2026: T1, T2, T3 and T4 met.**

* **T1.** `tool spatial arithmetic` reads `the calculator: 9 of 9 expressions
  computed from the layout alone, 9 recovered and 9 agreeing with exact
  arithmetic`.  A plant at 8 of 9 makes the same line exit 1 with
  `missed the calculator`.  `tools spatial-calc "3+4*5"` prints `3+4*5 = 23`,
  the layout `[10, 12, 14]` nodes at `0, 4, 7` and the read-back
  `3 add 4 multiply 5`.
* **T2.** Given the seven shapes of `1+2x3+4` with their positions reversed,
  the reader returns the same terms and `11`.  A gap of 2 and a gap of 7 both
  refuse (`a gap of 2 carries nothing`), because neither is a multiplier of
  the table.
* **T3.** Seven pairs without a sign agree (`0,0` through `8,5`); five pairs
  with a sign do not: `5,-3` merges to 25 nodes and names 8 where the sum is
  2, and `-5,-3` names 9 where the sum is -8.  So the merge is
  `|a| + |b|`, one more when both are negative, and never a negative value: a
  join carries sizes, not signs.
* **T4.** Five modifiers at edges 23, 68, 113 and 158 degrees: `7` at 22
  degrees, `49` at 25, `-7` at 70, `1/7` at 115, `7` at 160 from `-7`.  A
  reciprocal of zero and an angle of 181 degrees both refuse.

**What the reading gives.** The item is a calculator, and the GLM can now use
three of its rules: a layout of sizes and separations computes an exact value
(T1, T2), a merged pair names the sum of two sizes and not of two numbers
(T3), and an angle selects one of twenty exact operations (T4).  Nothing of `source_material` was edited, and no held check ran.

## 13. The folders, one at a time

A user read the earlier rounds as a top-level look, and was right: §9 and §12
read the engine and passed over four folders by name.  This section is the
register the rule now asks for (D23), with one row per folder and its verdict.

| folder | what it holds | verdict |
|---|---|---|
| `aristotle/` | 140 files, 2.7 MB: seven numbered submissions (`01` to `06`, `07_leech_lattice`), 39 Python files including `ubp_unified_v5.py`, `tgic_v3.py`, `ldp_codec.py` and `dimension_mapping.py`, 18 Lean files under `RequestProject/`, and the `Main.lean` of five of the submissions | **taken in §15** -- the most developed system is `07_leech_lattice/` (nine Lean files, a self-contained engine, an audit and three documents); `01` to `06` are the same four engines with a Lean submission at each step, read as versions of that programme |
| `experiments/` | 14 scripts: the final engine `spatial_arithmetic_final.py`, four earlier versions `v2` to `v4`, the EML ALU, and seven probes (`exp1` to `exp10b`) | **taken in §9 and §12** -- the final engine is the calculator; the four versions are read as versions of the same code and the probes as probes, not as claims |
| `spatial_totient_kinetics/` | 3 files: the engine, its document and one law JSON | **taken in §14** -- the closed form for the sub-cycles of an N-gon and the defect equation, with the item's own 124,251-case census reproduced |
| `study_notes/` | 11 text files: the author's notes, plans, the visual draft and the topological draft | **no code** -- read for the claims §1 names (the dihedral channel and fractional binding), and those are taken in §12 |
| `ARC_AGI/` | 224 files, 11 MB: the ARC-AGI programme, its encodings, tables and benchmarks | **moved out** -- to `source_material/ToDo/ARC_AGI` on 13 December 2026 by the owner's instruction (it is a separate programme), with `git mv` so the files stay byte as supplied |

**The move, recorded.** `git mv source_material/ToDo/spatial_arithmetic_study/ARC_AGI
source_material/ToDo/ARC_AGI`; no file's bytes changed.  The intake record keeps
its own path `ToDo/spatial_arithmetic_study`, which the move does not touch, and
its item tests name `experiments/`, which stays.  The moved folder is a top-level
item now, and the intake ledger holds no record of it, so `intake adopt ARC_AGI
--kind code` gave it one at *received* with what it offers and why it moved;
`intake check` reads 65 records and 0 errors.  That record has never been run
through the GLM, so the never-run backlog rises by one and
`constants.INTAKE_NEVER_RUN` is 8, recorded rather than left to drift.  `tests/test_item_depth.py`
reads the folder list from the disk, so a folder that appears without a row, or
an `ARC_AGI/` row that stopped saying it moved, fails the test.

Nothing of the item was edited by the move, and no held check ran.

## 14. The second system: the sub-cycles of an N-gon

`spatial_totient_kinetics/` holds a system of its own, and it is the most
developed thing in the item after the engine: a theorem, a closed form and a
census.  An observer at vertex 0 of a regular N-gon who jumps `k` vertices
visits `N / gcd(N, k)` vertices, so a jump closes a proper sub-polygon exactly
when `gcd(N, k) > 1`; counting those jumps over `k = 2 .. N//2` is the
**definition** of the sub-cycle count.  The item's theorem is the closed form
`C(N) = floor(N/2) - phi(N)/2`, and its defect equation is the change in that
count when polygons A and B are joined:
`C(A+B) - C(A) - C(B) = [A and B both odd] + (phi(A) + phi(B) - phi(A+B)) / 2`.

`reasoning/totient_cycles.py` takes the two definitions, the closed form and
the defect equation, in integers only.  The item's radius and its "geometric
tension" are floats and are **not** ported: no reading below needs them, and
D7 allows no float on a path that feeds a figure.

| mark | what it claims | met when |
|---|---|---|
| **U1** | the closed form equals the definition | every polygon from 3 to 999 edges, the jump-walk and `floor(N/2) - phi(N)/2` agree on all 997 |
| **U2** | the totient is read twice | the product formula and a sieve agree on all 997 values from 3 to 999 |
| **U3** | the defect equation equals the direct defect | every unordered pair from 3 to 60 (1,711 pairs) agrees with `C(A+B) - C(A) - C(B)` |
| **U4** | the census is the item's | 124,251 reactions over unordered pairs 3 to 500 give the item's own counts: 66,649 exothermic, 55,054 endothermic and 2,548 iso-resonant |

**The reading, taken 13 December 2026: U1, U2, U3 and U4 met.**

* **U1.** 997 polygons, 0 mismatches.  A handful a person can draw: a square
  has 1 sub-cycle (the two long diagonals of a 4-gon), a pentagon 0, a
  nine-gon 1 and a twelve-gon 4.
* **U2.** 997 values, 0 mismatches, so the closed form rests on one totient and
  the totient is right on this window.
* **U3.** 1,711 pairs, 0 mismatches.  The equation is not assumed: every pair
  is read both ways.
* **U4.** The census is exact and it is the item's: 66,649 + 55,054 + 2,548 =
  124,251 pairs, the three counts the item's document states to the unit.
* **The refusals.** A polygon of two edges has no reading (0 by both rules,
  because `phi(1)` and `phi(2)` are odd and the closed form needs an even
  totient); a totient of zero refuses with `n >= 1`.

**What the reading gives the GLM.** Two exact functions the machine did not
have: the totient of an integer, and the number of internal loops of a ring of
`n` parts -- a property read from the part count alone, which is what an
information structure with a cyclic part gives you.  `tools totient` prints the
four marks and the census; it costs about 9 s, because the jump-walk is the
check and the check is not the shortcut.  Nothing is installed ahead of the
intake's gates: the module is a reading, like §9's, and its use is declared
here rather than promoted.

## 15. `aristotle/`: the Leech-lattice shortcut

`aristotle/` holds seven numbered submissions, `01` to `06` and
`07_leech_lattice`: 140 files, 39 Python engines, 22 result files and 18 Lean
files under `RequestProject/`, with a `Main.lean` in five of the submissions.
The submissions repeat one set of engines (`ubp_unified_v5.py`, `tgic_v3.py`,
`ldp_codec.py`, `dimension_mapping.py`) with a Lean submission beside them, so
they are steps of one programme; `07_leech_lattice/` is the last and the most
developed, and it is what this section takes.

It is a **metric** shortcut, not an arithmetic one, and it says so: an integer
goes to three Gray-coded bytes in a 24-bit word, the word snaps to the nearest
Golay codeword (covering radius 4, one table lookup), the step `2(c2 - c1)` is
an exact Leech-lattice vector of norm `4 d^2`, and the distance before snapping
is `popcount(gray(a XOR b))` -- three instructions, whatever the gap between
the integers.  Nine Lean files carry its guarantees, `Decoder.lean` and
`Shortcut.lean` among them.

**Run here.** `python3 lattice_shortcut.py --selftest`: 20 checks, all pass, in
0.26 s.  One of them is a finding about the engine the submission came from:
the legacy snap leaves 43.4 % of states uncorrected, so those states were never
on the code.

`reasoning/lattice_shortcut.py` takes the integer map, the snap on the
machine's own Golay code (`substrate/mog.py`; no second code, D21), the O(1)
metric and the lattice class of a step.  `tools lattice-shortcut` prints the
marks and the figures in 0.6 s.

| mark | what it claims | met when |
|---|---|---|
| **V1** | the item's guarantees hold on the machine's code | on 400 integers every snapped state is a codeword, within four bits of its word, every step's `d^2` is one of 0, 8, 12, 16 and 24, and its norm is `4 d^2` |
| **V2** | the item's aggregates are reproduced | 10,000 consecutive integers from 1,000,000 give its own figures: 526 distinct states, 2,517 collisions (25.17 %) and 7,482 octads (74.83 %) over 9,999 steps |
| **V3** | the O(1) formula is the direct distance | `popcount(gray(a XOR b))` equals the Hamming distance of the two encodings on 1,600 pairs |
| **V4** | the tie is a choice, and its size is measured | the item's rule and the rule its document names are different rules; the reading counts the words they differ on, the states each names, and the ties the machine's decoder refuses |

**The reading, taken 13 December 2026: V1, V2, V3 and V4 met.**

* **V1.** 400 integers, all four conditions hold.  The machine's decoder is
  already complete, so the item's fix (a full 4,096-syndrome leader table) is
  what the machine already does; its legacy-snap finding does not apply here.
* **V2.** Exactly its figures: 526 states, 25.17 % collisions, 74.83 % octads,
  every step quantised by 4.
* **V3.** 1,600 pairs, no disagreement.
* **V4.** The two rules differ on 136 of the 400 words, and the rule the
  document names gives 525 distinct states against the item's 526 -- so the
  published 526 / 25.17 % / 74.83 % belong to the rule the *code* uses.  The
  machine's decoder refuses the tie: 178 of the 400 words have six equally near
  codewords, and it returns `ambiguous` rather than choosing.

**The finding.** The item's document says its snap breaks a weight-4 tie by
"minimum weight, then smallest coordinate mask".  Its code does not: it keeps
the first error pattern found in *combination* order, and the two rules name
different codewords on a third of the sampled words.  The reading keeps both,
and keeps the machine's refusal beside them, so the choice is visible where it
is made.

**What the reading gives the GLM.** The integer map and the 24-dimensional
metric of an integer pair, measured on the machine's own code, with the
machine's refusal of a tie kept.  It is not an arithmetic shortcut: it does not
factor, test primality or skip to a target.  The item's Lean files are read
statically only -- Lean is not installed here.
