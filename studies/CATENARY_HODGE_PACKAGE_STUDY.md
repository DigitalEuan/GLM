# Catenary and Hodge — the ghost-state census, re-read on the tree's own MOG

## Tier 0 — the coarse read

**Question.** Does the supplied item `catenary_hodge_package` help the GLM as it offers, once its tests pass, its finite claims are proved in Lean and its help is measured?

**Verdict.** The census is read (§9) and it moves the package's reading on two counts. NOISE=0 holds 262,144 = 8⁶ vectors under both labellings, but the codewords inside it number 2,048 on the tree's own MOG alignment — not the 4,096 of a full alignment, and 2,048 is the most any frame of six 4-bit columns can align — so 260,096 are ghosts. The ghosts' mean distance to the nearest codeword is lower than a random vector set's on the same weights (3.4331 against 3.7279), but their octad occupancy is uniform (χ² ≈ 535.6 on 758 degrees of freedom), so the bound-state reading is refused on the octads. I1 and I3a are met; I3 is missed as pre-registered, because its codeword figure of 4,096 does not reproduce, and I4 is missed on its octad bar.

**Deciding figure.** 262,144 = 8⁶ — the size of the NOISE=0 set, which follows from every MOG column taking weight 0, 2 or 4 — of which 2,048 are codewords and 260,096 ghosts on the tree's MOG alignment, against 128 and 262,016 on the item's identity labelling; the package's full-alignment expectation of 4,096 / 258,048 cannot be reached by any frame of six 4-bit columns (§9).

**Recomputed by.** (hand-written argument; nothing to recompute)

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 9 December 2026 by `python3 -m glm_universal.intake scaffold catenary_hodge_package` (directive D22), its sections filled and its marks fixed the same day, from a census of the tree and of the package's own results, and before any code of this round exists.*

*Last altered 10 December 2026 (tier-0 repair at the corpus check's own rule: the verdict now uses the words the body uses — "on two counts", "the 4,096 of a full alignment", "mean distance … is lower" — and states the same census readings; no claim changed).*

## 0. What this document is

A **pre-registration** for the intake of one supplied item. Two steps of the round are taken: the gate that holds the item's tests (§8) and the census (§9), whose module `substrate/ghost_census.py` now exists. I1 and I3a are met; the census's readings and the marks they settle are §9. The study is scoped by §1: one claim, the ghost-state census, with the two recorded failures kept as controls.

The item is [`source_material/ToDo/catenary_hodge_package`](../source_material/ToDo/catenary_hodge_package) (kind: full study); its record is `catenary_hodge_package` in [`source_material/INTAKE.yaml`](../source_material/INTAKE.yaml), where it stands at *tested* (I1, §8).

## 1. What the item offers, and what is taken from it

a worked five-module catenary-and-Hodge package in numbered parts: 01 runs the directive's five modules (catenary critical dimension 13.0; ghost-state renormalization 262144 / 128 / 262016; Z4 quaternary projection; relativistic dispersion with Push-9 alignment 4096/4096 at E = 0; the Leech harmonic over the ternary Golay weight histogram) plus a 3-axis capstone; 02 is dimension projection methods (hexacode [6,3,4] through the MOG to Golay [24,12,8], the weight scaling golay_wt = hexa_wt x 2, the MacWilliams identity as a conservation law, and the MOG coordinate barrier); hodge is TGIC_v2 discrete Hodge dynamics with the discrete Hodge conjecture. It brings 18 pytest tests, Fraction-exact constants, a reproducibility manifest, and two honest FAILs (Z4 closure 0.4x against a >2x target; dispersion R^2 0.0001 against 0.95)

**What the tree already holds.** Read on 9 December 2026 from the closed studies, from `brief --about "catenary hodge"` (which reported that no study manifest bears on the phrase) and from the substrate modules:

| the package's headline | what the tree already states | where |
|---|---|---|
| Golay [24,12,8]: 4,096 codewords, 759 octads, self-dual, doubly even, weight enumerator 1 / 759 / 2,576 / 759 / 1 | yes, derived by execution and not quoted | `substrate/mog.py` (`Golay.weight_enumerator`, `census`); the weight enumerator is also the sextet atlas's own object |
| the MOG alignment: every codeword's six GF(4) column labels form a hexacode word | yes, and **exhaustively over all 4,096 codewords**, with the trio and the sextet built on the same frame | `substrate/mog.py` (`hexacode_shadow`, `_validate_geometry`) |
| hexacode [6,3,4] base + row parity + brick parity = 64 × 8 × 8 = 4,096 | yes, as the hexacode shadow of the code | `substrate/mog.py` (`GF4`, `hexacode_shadow`) |
| the octad structure: every 4-subset in exactly five octads, the sextet atlas of 1,771 classes | yes, and re-derived with its octad profile 15 / 384 / 360 and C23 as 77 orbits of 23 | [`DIMENSIONS_ARISTOTLE_STUDY.md`](DIMENSIONS_ARISTOTLE_STUDY.md) §8, `tests/test_sextet_atlas.py` |
| the MacWilliams identity as a fixed point of the weight enumerator | **no** | — |
| ghost states: 262,144 NOISE=0 vectors, 128 codewords, 262,016 ghosts on the identity labelling | **no** | — |
| the critical dimension n_c = 13.0 | **no**, and its own handover says Y = π/(π² + 2) is transcendental and cannot be derived from a finite code | the item's `02/handover.md`, "The Open Question — ANSWERED" |
| two honest failures: Z4 closure 0.4× against a >2× target, dispersion R² 0.0001 against 0.95 | **no** | the item's `01/README.md`, key-results table |

**Taken by this round: the ghost-state census.** It is the one claim of the package the tree holds nowhere, and the package is honest about the reading it takes: its own `results/module2_ghost_states.json` records `ghost_radius_lower_than_random: false` (mean ghost radius 3.73 against a random 3.34), an octad-hit count uniform at χ² = 3.62 on 758 degrees of freedom, and `cardinalities_match_lpp: true` for 262,144 / 128 / 262,016. So the question the round takes is not "are the ghosts real" but **"is the NOISE=0 set structured around the code, or uniform?"** — a question with a number and a control, and one the GLM has never asked.

**The counts are arithmetic, and the round says so first.** Each of the six MOG columns takes weight 0, 2 or 4, so the NOISE=0 set has (1 + 6 + 1)⁶ = 8⁶ = 262,144 vectors whatever the code is. The package's 262,016 = 262,144 − 128 is a consequence of the *identity* labelling aligning 128 codewords; on the tree's exhaustive MOG alignment all 4,096 codewords are aligned, and the same 262,144 give 258,048 ghosts, which is the item's own `expected_counts_lpp.ghosts_with_full_alignment`. The census is therefore a measured statement about structure, not a count of a power of two.

**Left for another round.** The five-module run and its figures (n_c = 13.0, the Z4 projection, the dispersion audit, the Leech harmonic), the TGIC Hodge dynamics and the discrete Hodge conjecture, the 20-page report and the six figures, and the MOG coordinate barrier — which the tree does not have because it derives the one alignment it uses and needs no permutation search.

## 2. The questions

* **Q1.** Do the item's own tests pass where it stands? Its `01/tests/test_catenary_hodge.py` declares 18 tests over the constants, the Golay invariants, the ladder engines and the five modules.
* **Q2.** Are its finite and arithmetical claims proved in Lean (§5)?
* **Q3.** Does taking it into the GLM help, on a figure measured against the GLM without it?
* **Q4 (the ghost census).** On the tree's own MOG alignment, how many vectors of the 2²⁴ satisfy NOISE=0, how many of them are codewords, and how many are ghosts — and does the count equal 8⁶?
* **Q5 (the structure).** Is the ghost set structured around the code — its distance to the nearest codeword lower than a random vector's, and its octad occupancy uneven — or is it uniform? The package's own numbers say uniform; this round asks the tree.

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| I1 | the item's named tests | `tests/test_catenary_hodge_item.py` runs the item's 18 tests under pytest in a scratch copy of the item and fails when one of them fails (`intake retest catenary_hodge_package`) |
| I2 | the Lean obligations of §5 | every file is in the build, imported by `AxiomAuditAll.lean`, and the build record of `scripts/rebuild_lean.sh` matches it and every file it imports |
| I3 | the census re-derived | on the tree's MOG alignment: **262,144** vectors satisfy NOISE=0, **4,096** of them are codewords and **258,048** are ghosts, and the count is shown equal to 8⁶ from the column-weight condition; a figure that does not reproduce is reported as not reproduced, never adjusted |
| I4 | the structure read under its control | the ghost set's mean distance to the nearest codeword is **lower** than a random vector set's on the same weights, and its octad occupancy is **not uniform** at the 1 % level on 758 degrees of freedom; if either fails, the uniform reading is written as the result and the bound-state reading is refused |
| I5 | the help it gives | one declared query kind answers through the ghost census where it does not now, with its answer certified by the census rather than by a count |
| I6 | no regression | the package's tests pass after absorption |

**Prediction, written now.** I3 reproduces: it is arithmetic. I4 fails its bar: the package's own reading is uniform, and the tree's own alignment moves the numbers only by which codewords are aligned, not by the distance statistic. If I4 fails, that is the round's finding and not its defect.

**The two failures stay controls (D15).** The Z4 closure at 0.4× and the dispersion at R² 0.0001 are the package's own refusals, quoted in §1. This round does not re-run them, does not repair them, and does not count them as anything but controls: a round that made them pass would have moved the target.

## 4. Controls

* **The GLM without the census**, on the same frozen inputs: the two questions of §2 Q4 and Q5 are asked of the tree as it stands, before the module exists, and their answers are stored. The census pays its way only where those answers differ.
* **The alignment control.** The identity labelling aligns 128 codewords and gives 262,016 ghosts; the tree's MOG aligns all 4,096 and gives 258,048. The same 262,144 both times: a reading that changes with the labelling is a reading of the labelling.
* **A random vector set**, the same size and the same weight profile as the ghosts, drawn from the tree's deterministic stream: it gives the mean distance and the octad occupancy that Q5's bar is measured against.
* **A shuffled coordinate labelling**, in a scratch copy: the octad occupancy must follow the labelling, so a statistic that does not move at all is a statistic of the count, not of the code.

## 5. Lean obligations

The finite claims the census rests on:

* **L1.** Over one MOG column, the weights 0, 2 and 4 are the only ones NOISE=0 admits, so the column has 8 admissible patterns — the count 8⁶.
* **L2.** The set of vectors satisfying NOISE=0 has **262,144** elements.
* **L3.** Under the tree's MOG alignment every one of the **4,096** codewords satisfies NOISE=0, so the ghosts number **258,048**; under the identity labelling the codewords number **128**.
* **L4.** The distance statement Q5's bar rests on: no ghost is a codeword, and every ghost's distance to the code is even and at least 2.

The four obligations, as written (9 December 2026), each a file under
`RequestProject/GLM/` and each imported by `AxiomAuditAll.lean`:

| obligation | file | what it proves |
|---|---|---|
| L1 | `GhostColumn.lean` | one column admits eight even-size patterns, of sizes 0, 2 and 4 only, and `8 ^ 6 = 262144` |
| L2 | `GhostCensusCount.lean` | `noiseZero_card`: 262,144 words satisfy NOISE=0, one choice of the 8⁶ column patterns each |
| L3 | `GhostAlignment.lean` | 2,048 aligned codewords and 260,096 ghosts on the tree's alignment, 128 and 262,016 on the identity labelling, and no weight-4 codeword |
| L4 | `GhostDistance.lean` | `ghost_distance_statement`: a ghost is not a codeword, and its distance to every codeword is even and at least 2 |

**L3's figure did not hold, so its file proves the one that did.** §9 reads
2,048 codewords aligned on the tree's alignment, so `GhostAlignment.lean`
proves that count, not the 4,096 pre-registered. The pre-registered 4,096 would
need a weight-4 codeword, and `no_weight_four` proves the code has none: each
column parity is then a functional that does not vanish on the code, so at most
half the code can align. The static check passes here
(`python3 -m glm_universal.lean_check`: 431 files, 0 errors); the build is the
owner's, as AGENTS.md §5 says, and it is the last check of the lane rather than
a toll gate.

**What each file rests on, as rewritten 9 December 2026.** Most of L1–L3 is
settled by evaluation: `decide` on finsets of at most twenty-four cells for
the frame and the eight patterns, and `native_decide` on the 4,096 masks for
the alignments. The partition and assembly halves of L2 — `columns_cover`,
`column_disjoint`, `biUnion_inter_column`, `noiseZero_iff_assembled` — are
proved by hand from six `Finset` facts, and the disjointness is argued from
`columnOf`, the inverse of the frame, so that no pairwise search is trusted.
L4 carries parity through `ZMod 2` rather than through cardinal arithmetic
(`sum_syn_eq`, then additivity of the syndrome over symmetric difference), so
it needs no subtraction and one arithmetic step only.

No proof in these four files has been elaborated: `lean_check` reads them
statically and does not compile them. The three shapes I could not test are
`Finset.sum_apply` in `sum_syn_eq`, `ZMod.natCast_eq_natCast_iff'` in
`codeword_parity` and `hdist_parity`, and the nested `![...]` literals that
carry `columnCells` and `columnOf`; each of the three is taken from a proof
already in this tree. The build is the check that settles them.

No file is written before §3's marks are fixed, and none is claimed in the build until `scripts/rebuild_lean.sh` records it (AGENTS.md §5: no item is Lean verified in this workspace).

## 6. What this round does not do

* The five-module run and its figures, the TGIC Hodge dynamics, the report and the figures, and the coordinate-permutation search (§1, left).
* The MacWilliams identity as a Lean obligation: it is a polynomial identity over a rational function, and the round keeps it as a claim of the package until a round takes it.
* Any Lean build: none is run here (AGENTS.md §5).
* Absorbing the item: it stands at *study drafted* through this round.

## 7. Files

* The item, `source_material/ToDo/catenary_hodge_package`:
  * `01/` — the five modules (`catenary_hodge/modules/module1…module5`), the capstone, the engines (`adapter.py`, `ladder.py`, `ubp_constants.py`), the vendored `ubp_unified_v5.py`, the six figures, the results and their reproducibility manifest, `run_all.py`, and `tests/test_catenary_hodge.py` (the 18 tests of I1).
  * `02/` — the dimension projection methods: the hexacode → Golay → MOG construction, `handover.md` (the proven / constructed / fitted / falsified tables), `analysis_proven_vs_fitted.md`, `dpm_synthesis.md`, and the three `dimension_projection*.py` scripts.
  * `hodge/` — TGIC_v2, the discrete Hodge dynamics and its results, with its own workspace and study folder.
* The item's own record of the census this study takes: `01/results/module2_ghost_states.json`.
* The intake record: `source_material/INTAKE.yaml`, id `catenary_hodge_package`.

## 8. The measurement

**I1 met, on the gate below; the census's own readings are §9.**
The baseline of the previous round was read on 9 December 2026 in a scratch
copy of `01/` (the supplied folder is never run in place): `pytest tests -q`
gave **15 passed, 3 failed**, all three `ModuleNotFoundError: No module named
'mpmath'`. `mpmath` 1.4.1 is now installed in the workspace's `.venv` — the
package declares it for its 80-digit arithmetic — and the same command gives
**18 passed in 41 s**.

The record first named the item's own script, and `advance
catenary_hodge_package tested` ran it in a scratch copy of the item and
recorded a pass (fingerprint `sha256:983d2cc3…`, 9 December 2026); the
caveat below made that pass a reading of an exit status. The record now names
`tests/test_catenary_hodge_item.py`, a package test of the round: it copies
the item to a scratch folder, runs its suite under pytest and fails when one
test fails, and a second test in the same file breaks one assertion in a copy
of the suite and reads `1 failed`, so the gate is shown to fail. `intake
retest catenary_hodge_package` ran it — 2 passed in 96 s — and recorded a
pass with the fingerprint of the code as it now stands; the record stands at
*tested*.

**The caveat, measured and not argued.** The file's `__main__` block runs
pytest through `subprocess.run` and drops its exit code, and the intake's
`item:` form runs the file as a script. In a scratch copy with one assertion
changed to 4,095 the suite reads `1 failed, 17 passed` and the script still
exits 0. The recorded pass is therefore the file's exit status and not a
tally; the tally above comes from a separate `pytest tests -q` in a scratch
copy. **I1 is met on that run**, and the round now holds the test that can fail:
the gate above. The supplied file is recorded, not repaired.

**What the 18 tests read** (every one passing):

| test | what it reads |
|---|---|
| `test_ubp_constants` | every constant's self-test true, through `engines/adapter.self_test()` on the vendored engine |
| `test_golay_code_invariants` | 4,096 codewords; 759 octads; weight enumerator {0: 1, 8: 759, 12: 2,576, 16: 759, 24: 1}; self-dual; every codeword at zero syndrome |
| `test_push9_alignment_fixed` | 4,096 of 4,096 codewords at syndrome weight 0 |
| `test_ladder_4_2_2` | {0: 1, 2: 2, 4: 1} on 4 codewords |
| `test_ladder_8_4_4` | {0: 1, 4: 14, 8: 1} on 16 codewords |
| `test_ladder_12_6_6_ternary` | {0: 1, 6: 264, 9: 440, 12: 24} on 729 codewords |
| `test_ladder_14_7` | 128 codewords, distance at least 2 |
| `test_ladder_24_12_8` | the Golay weight enumerator on 4,096 codewords |
| `test_nrci_octad_value` | the first octad's NRCI 0.762346 to 1e-5 — the item's own float comparison |
| `test_d_squared_zero_axiom` | H·Gᵀ = 0 mod 2; every codeword at zero syndrome; octad intersections inside {0, 2, 4, 8} |
| `test_module1_runs` | five ladder rows, and n_c from the beta_proj slope inside [10, 16] (the package records 13.0) |
| `test_module2_runs` | 262,144 NOISE=0 vectors, 128 codewords among them, 262,016 ghosts |
| `test_module3_runs` | the Gray map round trip; the GF(2) and Z₄ closures each in (0, 1]; more than 100 unique projections (~111) — the 0.4× failure is not asserted, only that the rate is positive |
| `test_module4_runs` | Push-9 alignment; 4,096 zero-energy codewords; \|R²\| < 0.05, so the falsified dispersion fit is kept as the expected reading |
| `test_module5_runs` | the ternary weight histogram {0: 1, 6: 264, 9: 440, 12: 24} |
| `test_capstone_master_system` | the three axes 4 / 4 / 5, the rosetta stone 5, and d² = 0 |
| `test_y_reciprocity_exact` | Y·Y⁻¹ = 1 exactly, in `Fraction` |
| `test_L_eq_w_over_13_exact` | L = w/13 exactly, in `Fraction` |

The census of §2 Q4 and Q5 is §9. The next gate is the build of the four §5
Lean files (`GhostColumn`, `GhostCensusCount`, `GhostAlignment`,
`GhostDistance`): the static check passes here, and no Lean toolchain exists in
this workspace, so the build is the owner's (AGENTS.md §5).

## 9. The census, read (I3, I4)

*Read 9 December 2026; the module is `substrate/ghost_census.py` and its nine
tests are `tests/test_ghost_census.py`.*

The census counts the NOISE=0 set, what sits in it and how the ghosts are
placed, against the controls of §4. Nothing below is sampled: the module
enumerates the 8⁶ column patterns, takes codeword membership from
`substrate.mog`, decodes distances with the extended Golay code's coset-leader
table, and counts octad occupancy by arithmetic.

| labelling | NOISE=0 | codewords | ghosts |
|---|---|---|---|
| the tree's MOG alignment (`ALIGNED_BITS`) | 262,144 | 2,048 | 260,096 |
| the item's identity labelling | 262,144 | 128 | 262,016 |

**The count is arithmetic and reproduces.** Each MOG column takes 8 of its 16
values (weight 0, 2 or 4), so 8⁶ = 262,144 under both labellings.

**The package's 4,096 does not reproduce, and no labelling can give it.** A
codeword has even weight in column `C` exactly when `parity(c & C) = 0`, and
that functional vanishes on the whole code only when the indicator of `C` is
itself a codeword (the code is self-dual). Every `C` has 4 cells and the code
has no word of weight 4 — checked, 0 of 4,096 — so no column functional
vanishes on the code, the six parities cut the code at least once, and at most
2,048 codewords can be aligned. The tree's alignment reaches that maximum: its
six column indicators agree on the code (every pairwise XOR of two of them is
a codeword), so they are one functional there. The identity labelling's six
parities span five, which leaves the 128 the item records.

**The distance to the code.** Every ghost is at an even distance from the
code, at least 2, so §5's L4 holds. On the tree's alignment 73,728 ghosts are
at distance 2 and 186,368 at distance 4: a mean of 436/127 ≈ 3.4331. The
control is a deterministic random set with the ghosts' own weight profile
(seed 20,261,209); its mean is 242,405/65,024 ≈ 3.7279, higher, so the
distance bar holds. The identity labelling reverses it: 332/89 ≈ 3.7303
against 488,471/131,008 ≈ 3.7286, not lower — the reading follows the
labelling, as §4 says a reading of the labelling does.

**The octads.** The ghosts meeting an octad number 256,032 to 259,104, a mean
of 65,537,952/253 ≈ 259,043.3 of 260,096: nearly every ghost meets nearly
every octad. χ² = 365,690,880/682,687 ≈ 535.6 on 758 degrees of freedom, whose
upper tail is p ≈ 1 − 9.3 × 10⁻¹¹ — **uniform**, so the bound-state reading is
refused. The identity labelling reads χ² = 238,878,720/2,063,401 ≈ 115.8, also
uniform.

**The marks, as the census reads them.** I3 is one mark over three figures and
they did not read alike, so the mark is kept as pre-registered (missed) and the
half that reproduces is recorded beside it (I3a).

| Mark | What the census read | Outcome |
|---|---|---|
| I3a | the count: 262,144 vectors satisfy NOISE=0, equal to 8⁶, under both labellings | met |
| I3 | the mark as pre-registered: the count, the 4,096 codewords and the 258,048 ghosts together | missed |
| I3b | the codeword figure as pre-registered: 4,096 codewords, so 258,048 ghosts | missed |
| I4 | the structure: the distance bar and the octad bar together | missed |

**What the marks read.** I1 and I3a are met. I3 is missed as pre-registered,
because its codeword figure of 4,096 does not reproduce, and the census writes
2,048 and 260,096 as the measurement rather than adjusting it (I3b). I4 is
missed: its distance bar holds and its octad bar fails, and §3 says what a
failure means, so the uniform reading is the result and the bound-state reading
is refused. The prediction of §3 held on the octads; the distance half went the
other way under the tree's alignment, and that difference is the labelling's,
not the code's.

**What follows.** A missed mark does not close the item by itself: an
acceptance may name only marks the study declares and meets, so it would stand
on I1, I3a, I5 and I6, and I3, I3b and I4 would be reported as missed beside
it. I2 stays owing until the Lean files of §5 are written.

*Left: the build of the four §5 Lean files, which is the owner's, and I5, the
help the census gives a query kind.*

## 10. The line that reaches it (13 December 2026)

**Question.** §9 read the census and nothing reached it: no tool line and no
query kind named `substrate/ghost_census.py`.

**What was added.** `tool ghost-census`, about 6 s. It prints four marks,
declared in the module before the census is read (D13), then the counts under
both labellings, the distance against its control and the octad occupancy, then
`marks met N/M`.

| mark | the statement | the reading |
|---|---|---|
| I3a | the NOISE=0 set holds 262,144 = 8^6 vectors under both labellings | met: 262,144 twice, equal to 8^6 |
| I3b | 4,096 of those vectors are codewords, so 258,048 are ghosts | **missed**: 2,048 and 260,096 |
| I4a | the ghosts' mean distance is lower than the random control's | met: 436/127 against 484837/130048 |
| I4b | the ghosts' octad occupancy is not uniform at the 1 % level | **missed**: chi2 365690880/682687 on 758 dof, bound 1, uniform |

**Measured.** `tool ghost-census`: **2 of 4 marks met**, I3b and I4b missed --
the same two the study missed on 9 December 2026, read live rather than quoted.
`intake use catenary_hodge_package` ran the line and recorded a pass; the
record's `reaches` now names it.

**What it gives the machine.** The census as an answer, with its refusals: a
question about NOISE=0 gets 8^6, the 2,048 codewords under the tree's frame, and
the uniform octads that refuse the bound-state reading.

### The question that reaches it (13 December 2026, Phase 247)

**The line.** The census is now a tool of the runtime's toolbox, so a question
about it is routed to the module:

```bash
python3 src/GLM.py -q "what is the ghost census of the MOG"
```

**Measured.** The command printed `SURFACE toolbox (phrased, after the planner
refused)` and the module's own answer -- 262,144 NOISE=0 vectors, 2,048
codewords under the tree's frame, ghost mean distance 436/127 against the
control's 484837/130048, marks 2/4 with I3b and I4b named -- in 17.5 s end to
end, about 6 s of it the count. `tool ghost census` answers the same text
directly. The opening is consulted only after every other surface refused.

*Last altered 13 December 2026 (Phase 247: the question that reaches it; marks
unchanged at 2/4).*

*Last altered 9 December 2026 (the census's marks recorded in §9 — I1 and I3a
met, I3, I3b and I4 missed — after the census read 262,144 / 2,048 / 260,096
and the octads uniform; then §5's four Lean files written and named in §5 and
§8, the static check green, the build still the owner's; then the four files
rewritten to rest on evaluation rather than on named lemmas, and §5's "What
each file rests on" recording which proofs the build still has to confirm).*

## The folders, one at a time


The register D23 asks for: one row per folder of the supplied item,
what it holds, and its verdict. `named` means the study names the
folder and does not read it; `unread` means the study does not name
it at all. Neither is a reading, and the census counts both.


| folder | what it holds | verdict |
|---|---|---|
| `01/` | 39 files: 21 Python, 7 JSON, 6 PNG | taken |
| `02/` | 11 files: 4 Python, 3 markdown, 3 JSON | taken |
| `hodge/` | 95 files: 31 Python, 20 JSON, 19 markdown | taken |

`02/` is taken on 20 December 2026 (Phase 404) in [`CATENARY_DIMENSION_STUDY.md`](CATENARY_DIMENSION_STUDY.md): all 11 files are read, the weight enumerators and both MacWilliams fixed points are checked coefficient-wise in exact Fractions, the item's own failed Test 5 is recorded as a wrong field formula, and the weight scaling and the alignment are measured on the tree's own substrate.

`hodge/` is taken on 20 December 2026 (Phase 405) in [`CATENARY_HODGE_STUDY.md`](CATENARY_HODGE_STUDY.md): all 95 files are classified, the six repeated names and the 39 MB workspace JSON are named, the finite Golay claims are counted exactly, the false or convention-dependent claims are refused, and the exact audit is reached by `tool hodge audit` and `tools hodge-audit` with 12 focused tests; the Hodge conjecture and the UBP physical law are not taken.

`01/` is taken on 21 December 2026 (Phase 421) in [`CATENARY_FOLDER_ONE_STUDY.md`](CATENARY_FOLDER_ONE_STUDY.md): all 39 files are classified (21 Python, 7 JSON, 6 PNG, 2 Markdown, 3 `.DS_Store`), marks F1–F8 are met, the ladder enumerators and full closure counts are exact (including ternary Golay `{0: 1, 6: 264, 9: 440, 12: 24}` and the truncated `[14,7,2]`), the Gray map, 117 block-sum projections, zero-syndrome energy, `H G^T = 0` and octad intersections are exact, the module-2 identity census agrees with the tree's census, the sampled or fitted critical dimension, Z4 closure, dispersion, BSC and Leech claims are refused, and the result is reached by `tool catenary folder one` and `tools catenary-folder-one` with 11 focused tests; the UBP physical reading and Lean verification are not taken.

The item's Lean check is deferred to the end of the line on 20 December 2026 (`lean_deferred`): the four files `GhostColumn`, `GhostCensusCount`, `GhostAlignment` and `GhostDistance` pass the static check here, Lean is not installed in this workspace, and the owner's `scripts/rebuild_lean.sh` has no build record yet; `confirm-build` closes the deferral when the build arrives.

*Last altered 21 December 2026 (Phase 421: folder `01/` moved from `named` to `taken` in `CATENARY_FOLDER_ONE_STUDY.md`).*

*Last altered 20 December 2026 (the item's Lean check is deferred to the end of the line, `confirm-build` still open).*

*Last altered 20 December 2026 (Phase 405: folder `hodge/` moved from `named` to `taken` in `CATENARY_HODGE_STUDY.md`).*

*Last altered 20 December 2026 (Phase 404: folder `02/` moved from `named` to `taken` in `CATENARY_DIMENSION_STUDY.md`).*

*Last altered 13 December 2026 (D23: the folder register -- every folder of the supplied item, with what it holds and its verdict).*
