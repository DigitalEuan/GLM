# Landauer thermal: whether reversible bit operations reduce computational temperature

## Tier 0 — the coarse read

**Question.** Can reversible bit operations reduce computational temperature — Landauer's principle — when the question is put to the GLM's own substrate rather than argued?

**Verdict.** Yes on the Landauer component and no on the total, and the two halves separate cleanly. Every reversible operation the substrate carries — the identity, the bit flip, Toffoli, Fredkin, the gate round, and masking into an ancilla — erases **exactly 0 bits** over its whole enumerated domain and therefore forces **exactly 0 J** of Landauer heat, where the same work done irreversibly erases 8 bits and forces at least `2.2968e-20 J` (marks L1, L2, L3 met). But at the CMOS constants this package already states — `C V²/2 = 2.4500e-16 J` per switching event — one switching event costs **85,336.75 times** the Landauer price of erasing a bit, so the reversible route, which needs 16 operations where the irreversible route needs 8, dissipates *more*: `3.9200e-15 J` against `1.9600e-15 J`, and its temperature rise is `4.8069e-12 K` against `2.4035e-12 K`. The total temperature goes **up**, not down (L4). Three further findings qualify the claim: a bit flip is not an erasure, so binary and Gray counting both erase nothing and Gray's advantage is switching energy alone (L5); a carrier held inside the Golay code pays **12 bits** of erasure at every normalisation that no reversible gate sequence can avoid, because the gates do not conserve the syndrome (L6); and the erasure reversibility avoids is deferred rather than escaped, falling due in full when the ancilla is reclaimed.

**Deciding figure.** 6 of 6 declared marks hold, 3 of them confirming the expected answer and 3 qualifying or refuting it; `k_B T ln 2` at the layer's 300 K is bracketed to `[2.8710e-21, 2.8710e-21] J` with relative width `3.4544e-42`, and the switching-to-Landauer ratio per operation is exactly `85336.75`.

**Recomputed by.** `glm_universal.reasoning.landauer_thermal.landauer_thermal_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Created 29 December 2026. The question was put by the owner in one line — run a test of whether reversible bit operations reduce computational temperature, Landauer's principle, using the system the GLM already has rather than a substitute. `reasoning/landauer_thermal.py` is that test and `tool landauer` reaches it.*

---

## 0. What this document is

A **pre-registration and its result** for one question about the GLM's own substrate. The marks in §3 were fixed before `reasoning/landauer_thermal.py` existed, and §8 is what came out. The round used the system the tree already carries and substituted nothing for it (§1), so every figure below is recomputed from the package's own gates, its own physical cost layer and its own Golay code.

The answer is not the expected one, and that is the finding rather than a failure of the round: the expected answer is *half* right, and the half that is wrong is the half that matters for temperature.

## 1. What was used, and what was not substituted

The owner's instruction was to use the GLM's own system. Four parts of the tree carry everything the question needs, and none of them was replaced:

| already in the tree | used for |
|---|---|
| [`reasoning/reversible.py`](../src/glm_universal/reasoning/reversible.py) | the Toffoli and Fredkin gates on the 24 coordinates, the Gray channel, and the package's own finding that a gate round does **not** conserve the Golay syndrome |
| [`reasoning/substrate_cognition.py`](../src/glm_universal/reasoning/substrate_cognition.py) | the eight 3-bit blocks, the gate orbits and their exact least distances |
| [`reasoning/pcgs.py`](../src/glm_universal/reasoning/pcgs.py) — `PhysicalCostLayer` | `k_B` (exact by the 2019 SI definition), `T = 300 K`, the proved `ln 2` lower bound and its tail, the Landauer energy and the CMOS switching energy — all exact `Fraction` |
| [`substrate/mog.py`](../src/glm_universal/substrate/mog.py), [`substrate/golay_decode.py`](../src/glm_universal/substrate/golay_decode.py) | the 4,096 Golay codewords, the syndrome map, the coset table, and the two decoders — the retired one that snaps and the current one that refuses |

What the tree did **not** have, and what this round added, is the join between them: `PhysicalCostLayer.bits_erased` and `landauer_energy` were defined, proved in Lean (`bitsErased_reversible`, `landauerEnergy_mono`) and quoted in `physical_report`, but nothing in the package *measured* the erasure of a gate and priced it. There was no `report landauer` subject and `landauer` was an unrecognised query (`GLM.py -a landauer` → `UNSOLVED`). That instrument is `reasoning/landauer_thermal.py`, reached as `tool landauer`.

## 2. The definition of erasure, fixed before measuring

An operation is an explicit finite map on a declared window of the substrate's own state space. It erases

    log2(|domain| / |image|)

bits — the bits of the input the output no longer determines. Both sizes are computed by **exhaustive enumeration in integers**, so "this gate is reversible" is a measurement over all eight inputs of a block and never a claim about the gate's name. Three consequences were fixed in advance:

* a bijection has `|image| = |domain|` and erases **exactly 0**;
* a constant map on a `w`-bit window erases exactly `w`;
* where the ratio is not a power of two the number of bits destroyed is not an integer, and the instrument returns an exact **bracket** `[lower, upper]` and says `exact: false` — it never rounds. This is the same discipline the package already applies to `ln 2`, which it brackets from both sides rather than quoting.

Landauer's bound is then `bits × k_B T ln 2`, bracketed in exact rationals: a lower bound on the energy uses the lower end of both factors and an upper bound the upper end of both, so the bracket is valid whichever end is quoted. `ln 2` is bounded below by `ln2_lower_fast(64)` (proved below `ln 2` for every length by `GLM.PCGS.ln2Fast_le_log_two`) and above by that plus `2^-64/65`, so the bracket is exact and of relative width `3.4544e-42`.

**Computational temperature** is the temperature rise a heat produces, `ΔT = Q / C`, so it needs a heat capacity. The module declares one rather than hiding it — silicon, 1 mm × 1 mm × 0.5 mm, `ρ = 2330 kg/m³`, `c = 700 J/(kg K)`, giving `C = 1631/2000000 J/K` — in the same spirit as the layer's own stated CMOS voltage and capacitance. Every report therefore also carries a **ratio**, and a ratio between two routes does not depend on that choice at all. Where this study says a route is cooler, it means the ratio.

A note on vocabulary: the tree already uses *heat* and *temperature* in [`THERMO_FRICTION_STUDY.md`](THERMO_FRICTION_STUDY.md), where the temperature of a body is the concentration of a continuation row. That is an analogy used to design mechanisms in the language path and is explicitly not a claim that the GLM holds energy. It is **not** the sense tested here; this study tests the physical Landauer bound on the bit operations themselves.

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| L1 | the bits erased by every operation the substrate calls reversible | each of the identity, the bit flip, Toffoli, Fredkin, the gate round and masking into an ancilla erases exactly 0 over its whole enumerated domain, and forces 0 J |
| L2 | the bits erased by every irreversible operation | clear, set, in-place AND, in-place OR and in-place bit-erase each erase a positive number of bits and force a positive Landauer heat |
| L3 | the same computational work, irreversibly against reversibly | the reversible route's Landauer-bounded temperature rise is strictly lower — predicted: exactly zero against a positive figure |
| L4 | the **total** heat of the same work | predicted **not** met: the reversible route needs more operations, and at the package's own CMOS constants the extra switching energy exceeds the erasure heat it avoids, so its total temperature rise is **higher** |
| L5 | binary counting against Gray counting | predicted: both are bijections over a full cycle, so both erase exactly nothing, and the famous one-bit-per-step property of Gray code is a **switching** advantage and not a Landauer one |
| L6 | the erasure a carrier held inside the Golay code pays | predicted: positive and unavoidable, because the syndrome map is a surjection and the package's own gate round does not conserve the syndrome |

L4 to L6 were declared as *qualifications or refutations of the expected answer* before the instrument was run. A round that only confirmed the expectation would have measured the wrong thing.

## 4. Controls

* **The recomputation.** Nothing is quoted from prose. Each operation is built as an explicit map and its domain and image are enumerated; `test_landauer_thermal.py` rebuilds every map independently of the module and asserts the same figures.
* **The physics against an independent value.** The true `k_B T ln 2` at 300 K is computed in the test with a float **solely as a cross-check of the exact arithmetic** — no result depends on it — and the exact bracket is asserted to contain it. The bracket does: `2.870978885078724e-21 J` lies inside, and the bracket's own relative width is `3.4544e-42`.
* **The gate round trip.** `round_backward(round_forward(v)) == v` is checked on a deterministic stride through the 24-bit space, so the reversibility being priced is the package's own and is verified, not assumed.
* **The Gray successor.** The successor map of the Gray ordering is asserted to move **exactly one bit at every one of the 2^width states**, and the binary successor at fewer. This control is not decoration: the first draft of this instrument built the Gray successor map as the binary one written twice, and the erasure conclusion was right for the wrong reason. The test `test_the_gray_successor_really_moves_one_bit_at_every_state` is what caught it, and it is kept for that reason.
* **The stated constants are the package's own.** `k_B`, `T`, the CMOS voltage and capacitance and the switching energy per operation are read from `PhysicalCostLayer`, never restated (D21). If the owner changes them, every figure here moves and the tests say so.
* **No float on any path that feeds a result (D7).** Decimals in this document and in the tool's text are produced by `decimal_string` and `scientific_string`, which round in integer arithmetic.

## 5. The questions

* **Q1.** Does every reversible operation on the substrate really erase nothing, or is reversibility being asserted from a name? (§8 L1: measured over the whole domain of each map, 0 bits in every case.)
* **Q2.** Does the reversible route lower the Landauer-bounded temperature rise for the same work? (L3: yes, to exactly zero.)
* **Q3.** Does it lower the **total** temperature rise? (L4: **no**, and the factor is `85,336.75` in the wrong direction.)
* **Q4.** Is the break-even regime reachable, and where is it exactly? (§8: switching energy per operation below `2.8710e-21 J`, i.e. below the Landauer price of the erasure it replaces — the near-adiabatic regime, `85,336.75` times below the stated CMOS constant.)
* **Q5.** Is Gray coding a Landauer saving? (L5: no. Both orderings are bijections of 256 states and both erase 0 bits; Gray saves `6.2230e-14 J` of *switching* over an 8-bit cycle and 0 J of Landauer heat.)
* **Q6.** Can a reversible gate sequence keep a carrier in the Golay code for free? (L6: no. The syndrome map has rank 12 over F2 and 4,096 values, so it erases 12 bits exactly at every normalisation; the package's own gate round moves the carrier to syndrome weights `[4, 7]` and does not conserve it.)
* **Q7.** Does the complete decoder pay the same? (§8: no, and for a reason worth stating — a **refusal erases nothing**, because it is not a function. The retired legacy snap always answered and so erased the same 12 bits.)

## 6. What this round does not do

* **No new Lean.** The physical layer's claims were already proved in `GLM.PCGS` (`bitsErased_reversible`, `landauerEnergy_mono`, `landauerEnergy_le_of_le_log_two`, `ln2Fast_le_log_two`, `ln2Lower_100_le_log_two`). What this round adds is measurement, and the erasure figures here are exhaustive enumerations rather than theorems. A Lean statement that a Toffoli gate erases nothing would be a true and easy addition; it is not claimed as proved.
* **No claim about a real device.** The CMOS constants are the package's stated choices, and the temperature rise is quoted against a declared thermal mass. What is exact here is the *logic* of the accounting and the size of the gap between the two terms, not a measurement of any silicon.
* **No held check was run.** `corpus --check`, `--refresh`, `--write`, `--remeasure`, the cache census, the pinned takes and the sign-off gates were not run (`AGENTS.md` §0). What was run is named in §9.
* **Nothing is committed or pushed.** The round leaves the tree changed and says so.

## 7. Files

* `src/glm_universal/reasoning/landauer_thermal.py` — the instrument: erasure measured from the map, the operation ledger, the Landauer bracket, the switching cost, the temperature rise, the two routes to the same work, the workspace reclamation, the Golay normalisation tax, the Gray/binary comparison, the exact break-even, and the six marks.
* `src/glm_universal/tests/test_landauer_thermal.py` — 47 tests over the marks, the physics, the rendering and the tool surface.
* `src/glm_universal/runtime/toolbox.py` — `tool landauer`, one entry and one function.
* `studies/LANDAUER_THERMAL_STUDY.md` — this document.

## 8. The measurement

Taken 29 December 2026 by `tool landauer` and by `landauer_thermal_report()`, from the repository root with `PYTHONPATH=src`.

### 8.1 The operation ledger — erasure is measured, not named

| operation | domain | image | bits erased | reversible | Landauer floor |
|---|---|---|---|---|---|
| identity | 8 | 8 | 0 | yes | 0 J |
| not first bit | 8 | 8 | 0 | yes | 0 J |
| Toffoli (CCNOT) | 8 | 8 | 0 | yes | 0 J |
| Fredkin (CSWAP) | 8 | 8 | 0 | yes | 0 J |
| gate round (Toffoli then Fredkin) | 8 | 8 | 0 | yes | 0 J |
| AND with `011` into an ancilla | 64 | 64 | 0 | yes | 0 J |
| clear to `000` | 8 | 1 | 3 | no | `8.6129e-21 J` |
| set to `111` | 8 | 1 | 3 | no | `8.6129e-21 J` |
| AND with `011` in place | 8 | 4 | 1 | no | `2.8710e-21 J` |
| OR with `011` in place | 8 | 2 | 2 | no | `5.7420e-21 J` |
| erase the first bit in place | 8 | 4 | 1 | no | `2.8710e-21 J` |

Six of the eleven operations are bijections and every one of them erases exactly nothing; five are not and every one of them forces a positive heat. The last row of the reversible group is the important one: the *same* masking operation that erases a bit when done in place erases **nothing** when it is written into an ancilla and the source is kept. Reversibility is not a property of the function computed but of whether the input survives it.

### 8.2 The same work, two routes — L3 and L4

The work: on each of the substrate's eight 3-bit blocks, produce `x AND 011`.

| | irreversible, in place | reversible, into an ancilla |
|---|---|---|
| operations | 8 | 16 |
| bits erased | 8 | 0 |
| Landauer heat | `2.2968e-20 J` (lower bound) | **0 J, exactly** |
| switching heat | `1.9600e-15 J` | `3.9200e-15 J` |
| total heat | `1.9600e-15 J` | `3.9200e-15 J` |
| temperature rise | `2.4035e-12 K` | `4.8069e-12 K` |
| source block afterwards | lost | kept |
| ancilla bits held | 0 | 24 |

The Landauer ratio, reversible over irreversible, is **exactly 0**. The total ratio is **exactly 2**. So the answer to the owner's question splits: reversible bit operations reduce the Landauer-bounded computational temperature to zero, and *increase* the total computational temperature by a factor of two at these constants.

### 8.3 Where the claim comes true — the break-even, solved exactly

The reversible route avoids `e` bits of erasure per block and needs `d` more operations per block. It cools the machine on total heat exactly when

    e · k_B · T · ln 2  >  d · E_switch

which, solved for the switching energy of one operation, gives a ceiling of **`2.8710e-21 J`** — the Landauer price of one erased bit. The package states `E_switch = 2.4500e-16 J`, which is **`85,336.75` times too large**. The claim is true in the near-adiabatic regime and nowhere else, and the size of the engineering gap is that factor. This is not a rounding: both figures are exact rationals and the ratio is `71242650483698193615557169529775341224025128960000000000 / 834841409207106295345160507049825558631452708553489`, as `break_even_report` returns it.

The boundary case is worth keeping: with mask `000`, `x AND 0` is `0` whatever `x` was, so the reversible route needs **no operation at all** — it is cheaper on heat *and* on operations together, and the instrument says so rather than forcing the general verdict onto it.

### 8.4 The erasure is deferred, not escaped

The reversible route kept the input in 24 ancilla bits. A machine that runs again needs them back, and returning a block to a fixed state is a constant map on a 3-bit window — measured as exactly 3 bits, the whole window. Reclaiming the workspace erases at least what the irreversible route erased, coordinate for coordinate, and the instrument reports `erasure_deferred_equals_erasure_avoided: true`. What reversibility buys is therefore not the abolition of erasure but the **deferral** of it, which is exactly Landauer's own framing: the heat is payable when the information is dropped, not when it is processed.

### 8.5 The Golay normalisation tax — L6

| figure | value |
|---|---|
| substrate bits | 24 |
| Golay codewords | 4,096 (dimension 12) |
| rank of the parity check matrix over F2 | 12 |
| distinct syndromes | 4,096 |
| syndrome map is a surjection | yes |
| **bits erased per normalisation** | **12, exactly** |
| Landauer heat per normalisation | `3.4452e-20 J` |
| temperature rise per normalisation | `4.2246e-17 K` |
| cosets where the complete decoder refuses | 1,771 of 4,096 |
| sampled words refused / answered | 24 / 64 refused, 40 answered, all 40 codewords |
| the gate round conserves the syndrome | **no** — weights `[4, 7]` |

The retired `legacy_snap_decode` is a total map onto the codewords and fixes every codeword tested (64 of 64 sampled), so its image is exactly the 4,096 codewords and its erasure is the same 12 bits — it always answered, and answering always cost that much. The current `decode_complete` refuses on 1,771 of the 4,096 syndromes, and **a refusal erases nothing**, because it is not a function: the branches it declines to choose between all survive. The tree's own history is therefore already a Landauer result — replacing the snap with a refusal traded wrong answers for no erasure, and this round prices it.

And the tax is not avoidable by being more careful with the gates: `reversibility_report` reports `syndrome_conserved: false`, so a carrier left under the GLM's own Toffoli/Fredkin round drifts out of the code and must be normalised. Reversible gates between two normalisations do not touch this bill.

### 8.6 A bit flip is not an erasure — L5

| | binary counting | Gray counting |
|---|---|---|
| bit flips over an 8-bit cycle | 510 | 256 |
| largest step | 8 | 1 |
| successor map is a bijection of 256 states | yes | yes |
| **bits erased** | **0** | **0** |
| Landauer heat | 0 J | 0 J |
| switching heat | `1.2495e-13 J` | `6.2720e-14 J` |

Gray saves `6.2230e-14 J` of switching over the cycle and **0 J** of Landauer heat. Both orderings visit every state once and return, so both are bijections and both erase nothing. The Gray successor was checked to move exactly one bit at every one of the 256 states and the binary successor at only 128 of them, so the difference measured here is real and is a difference in switching activity. The common description of Gray code as the *reversible* choice confuses two different costs: it is the *quieter* choice, and binary counting is already exactly as reversible as it is.

## 9. What was run, and what was not

**Run.**

```bash
# the instrument, through the GLM's own CLI
PYTHONPATH=src python3 src/GLM.py -a "tool landauer"
PYTHONPATH=src python3 src/GLM.py -a "tool wiring availability"   # 386 reasoning modules: 310 reached, 76 declared, undeclared 0, stale 0
PYTHONPATH=src python3 src/GLM.py -q "report reversible"           # the package's own Part V figures, quoted in §8.5
PYTHONPATH=src python3 -m glm_universal.figures --write            # FIGURES.md only
PYTHONPATH=src python3 -m glm_universal.corpus.study_manifest --sync

# the tests
PYTHONPATH=… python3 -m pytest src/glm_universal/tests/test_landauer_thermal.py -q   # 47 passed
```

**Not run, because they are held** (`AGENTS.md` §0): `corpus --check`, `corpus --refresh`, `corpus --write`, `corpus --remeasure`, the cache census, the pinned takes (`tools friction-four`, `tools contact-basin`) and the sign-off gates. `corpus.gate.locked()` returned `None` in this clone — the `.glm_corpus_gate_lock.json` file is not in the repository — but the hold is the owner's standing decision of 12 December 2026 and was respected without asking, because nothing in this round needed one of those commands.

**One pre-existing failure, not caused by this round.** `test_repository_hygiene.py::test_no_tracked_file_exceeds_the_bound` fails on a clean checkout of `61929ef` as well as here, on 29 supplied files under `source_material/` that exceed 10 MB each. Verified by stashing this round's changes and re-running. It is reported, not touched.

**What this round moved in the declared figures.** Adding a test file moved `test_files` 480 → 481, which `test_figures.py` caught in eight documents; adding a reasoning module moved the count 385 → 386 and the reached count 309 → 310, which `tool wiring availability` reports as `undeclared 0, stale 0` because `tool landauer` reaches it; and adding a study document satisfied `test_every_cited_study_exists`. Each was repaired where the tree declares it.

## 10. What the answer means

Reversible bit operations do reduce computational temperature in the only sense Landauer's principle compels: they take the erasure component of the heat to **exactly zero**, and that component is the only one thermodynamics *forces*. Everything else a computer dissipates is engineering, not law, and at this package's stated CMOS constants the engineering term is `85,336.75` times larger — so a machine made logically reversible but built from these gates at this switching energy runs **hotter**, not cooler.

That is why the research programme is adiabatic switching rather than mere logical reversibility, and the break-even computed in §8.3 is the same statement as an inequality: drive the switching energy per operation below `k_B T ln 2` and reversibility starts paying, leave it above and it never does. The GLM can now say that with a figure rather than a sentence, and it can say the two things that are easy to miss: that fewer bit flips is not less erasure, and that a code which corrects errors pays for it in heat that no reversible gate sequence recovers.

---

## 11. The optimal operational procedure (added 29 December 2026)

*Last altered 29 December 2026 (§11 added on the owner's question: "can we define the optimal operational procedures with what we know?"; `reasoning/landauer_thermal.py` gains `exchange_rate`, `operation_equivalents`, `heat_in_operation_equivalents`, `optimal_route`, `decoder_cost_report`, `target_reach_report`, `procedure_table` and `optimality_report`, `tool landauer` gains the `optimal` argument, and `test_landauer_thermal.py` gains 15 tests, 47 → 62).*

### 11.1 The objective collapses to one exchange rate

The measurement of §8 gives a computation's total heat as

    Q = E_switch · (operations) + k_B T ln 2 · (bits erased)

Dividing by `E_switch` puts both axes into one unit — **operation equivalents** — and the whole optimisation becomes a single exact comparison:

    Q / E_switch = operations + bits_erased / R,     R = E_switch / (k_B T ln 2)

`R` is **`85336.747432`**, so **one gate operation costs the same heat as erasing 85,336.75 bits**, and one bit of erasure costs `1.1718e-05` operation-equivalents. Every rule in §11.3 is a corollary of that one figure plus one measurement; none is a preference.

### 11.2 Two measurements taken for this section

**The two decoders, priced by counting what they do.** The package retired `legacy_snap_decode` because it answered wrongly. Wrapping the decoder's own `popcount` and counting calls gives, for one 24-bit word, **1 call for `decode_complete` against 4,096 for `legacy_snap_decode`** — a ratio of exactly 4,096 — and the complete decoder erases 0 bits where the snap erases 12. Refusing dominates on both axes at once, so the tree's existing choice was already optimal and not merely honest.

**Reaching a target state.** `reachability_certificate(0x000007, 0x000003)` gives 1 move. Priced: the reversible route costs `85336.7474` operation-equivalents and a plain overwrite costs `85360.7474`, so **reversible is cheaper here** — but only just. The threshold is exact: reversible wins precisely when the number of moves `m < 1 + 24/R = 1.000281`. It wins at `m = 1` and loses for every `m ≥ 2`. A pair outside the gate orbit is reported unreachable rather than priced.

### 11.3 The nine procedures, each licensed by a measurement

| | procedure | licensed by |
|---|---|---|
| **P1** | Optimise the operation count, not the erasure | `R = 85336.75` bits per operation |
| **P2** | Never spend an operation to avoid fewer than `R` bits of erasure | the reversible route avoids 8 bits for 8 extra operations — `1.0000` bits per operation against the `85336.75` required |
| **P3** | Prefer operations that are bijective *and* single: identity, bit flip, Toffoli, Fredkin | 4 measured, each 0 bits erased and 1 operation — the only free lunch in the ledger |
| **P4** | Count in Gray code rather than binary | 254 fewer flips over an 8-bit cycle = exactly **254 operations saved**, 0 J of Landauer heat either way |
| **P5** | Normalise as often as correctness requires; never skip one to save heat | 12 bits = `1.4062e-04` operation-equivalents, i.e. `3.4452e-20 J` against `2.4500e-16 J` for a single gate |
| **P6** | Refuse rather than snap to the nearest codeword | 1 popcount against 4,096, and 0 bits erased against 12 |
| **P7** | To reach a target state, overwrite it — unless the least reversible sequence is a single move | threshold `m < 1.000281`; wins at `m = 1`, loses for `m ≥ 2` |
| **P8** | Do not hold ancilla bits in order to avoid erasure | reclaiming 24 ancilla bits erases 24 against the irreversible route's 8 — deferred, not avoided |
| **P9** | Recompute everything if the switching energy per operation falls below `k_B T ln 2` | break even at `2.8710e-21 J`, `85336.75` times below the stated constant |

9 of 9 are licensed by their own measurement. `test_landauer_thermal.py` includes the mutation check that makes this meaningful: `test_the_rule_flips_when_the_erasure_avoided_is_large_enough` drives `e/d` above `R` and asserts the verdict inverts, so P1 and P2 are a derived condition and not a preference.

### 11.4 What the procedure says, in one paragraph

Minimise gate operations, not erasure. Prefer operations that are bijective and single, count in Gray code, normalise as often as correctness needs because the 12-bit tax is a ten-thousandth of one operation, refuse rather than snap because refusing is cheaper *and* erases nothing, overwrite a target state unless the least reversible sequence is one move, and do not hold ancilla bits to defer an erasure that falls due anyway. Every rule inverts only in the adiabatic regime, where the switching energy per operation drops below `k_B T ln 2`.

The shape of the answer is worth stating plainly: **at these constants the thermodynamically optimal procedure is almost the opposite of the one a naive reading of Landauer suggests.** Landauer says erasure is the thing that costs; the arithmetic says erasure is nearly free and *operations* are expensive, by five orders of magnitude. Reversibility is the right answer to a question about thermodynamic law and the wrong answer to a question about this machine's temperature.
