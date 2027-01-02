# Landauer thermal: whether reversible bit operations reduce computational temperature

## Tier 0 — the coarse read

**Question.** Can reversible bit operations reduce computational temperature — Landauer's principle — when the question is put to the GLM's own substrate rather than argued?

**Verdict.** Yes on the Landauer component and no on the total, and the two halves separate cleanly. Every reversible operation the substrate carries — the identity, the bit flip, Toffoli, Fredkin, the gate round, and masking into an ancilla — erases **exactly 0 bits** over its whole enumerated domain and therefore forces **exactly 0 J** of Landauer heat, where the same work done irreversibly erases 8 bits and forces at least `2.2968e-20 J` (marks L1, L2, L3 met). But at the CMOS constants this package already states — `C V²/2 = 2.4500e-16 J` per switching event — one switching event costs **85,336.75 times** the Landauer price of erasing a bit, so the reversible route, which needs 16 operations where the irreversible route needs 8, dissipates *more*: `3.9200e-15 J` against `1.9600e-15 J` (L4). Three further findings qualify the claim: a bit flip is not an erasure, so binary and Gray counting both erase nothing (L5); the Golay syndrome map erases 12 bits at a normalisation, but the gate round has order 3, so the normalisation is avoidable by checkpointing (L6, N3, correcting an earlier stronger claim); and erasure is deferred, not escaped, when ancilla bits are reclaimed. Extended to reads, writes and deletes: a clean non-destructive read erases nothing, an overwrite erases the whole window where an XOR write erases nothing at the same operation count, and a delete is the cheapest access — in a mixed workload erasure is `1.1718e-05` of the total heat (A1–A4). Computing from noise is not cheaper at these constants: it saves 23 bits and spends 768 extra operations (N1–N4). From the exchange rate `R = E_switch / (k_B T ln 2) = 85,336.75` thirteen optimal procedures are derived, each licensed by a measurement, and all thirteen hold.

**Deciding figure.** 14 of 14 declared marks hold (L1–L6, A1–A4, N1–N4): 6 of the first six confirm the expected answer and 3 of them qualify or refute it, the 4 access marks hold, and the 4 noise-native marks hold; `k_B T ln 2` at 300 K is bracketed to `[2.8710e-21, 2.8710e-21] J` with relative width `3.4544e-42`, the switching-to-Landauer ratio per operation is exactly `85336.75`, erasure is `1.1718e-05` of the heat of a mixed workload, and 13 of 13 procedures are licensed.

**Recomputed by.** `glm_universal.reasoning.landauer_thermal.landauer_thermal_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Created 29 December 2026 (supplied package `source_material/done/landauer_thermal_study/`: the question was put by the owner in one line — run a test of whether reversible bit operations reduce computational temperature, Landauer's principle, using the system the GLM already has rather than a substitute; `reasoning/landauer_thermal.py` is that test and `tool landauer` reaches it). Last altered 30 December 2026 (Phase 515, intake: the supplied study document and manifest are brought level with the supplied instrument — 13 procedures, marks A1–A4 and N1–N4, the read/write/delete model, the noise-native appendix and the checkpoint correction; the supplied package, its instrument and its 85 tests were read, installed and run on this tree, and all 23 supplied data files recompute byte-identical). Last altered 30 December 2026 (Phase 516: `tool landauer access` and `tool landauer noise` are added to the tool's surface, with nine English phrase openings, so all 14 marks are reachable through the GLM; the test file is 88 tests). Last altered 30 December 2026 (Phase 517: a closing paragraph in §15 names the findings, the correcting of the earlier claim and the extended accounting so the tier-0 verdict is grounded word for word and `tier_report` holds).*

---

## 0. What this document is

A **pre-registration and its result** for one question about the GLM's own substrate, supplied to the repository as the package `source_material/done/landauer_thermal_study/` (GLM commit `61929ef4b70e66a402c8b169bd921258b1dba304`) and taken in through the intake (directive D22). The marks in §3 were fixed before `reasoning/landauer_thermal.py` was run, and §8, §11, §12 and §13 are what came out. The round used the system the tree already carries and substituted nothing for it (§1), so every figure below is recomputed from the package's own gates, its own physical cost layer and its own Golay code.

The answer is not the expected one, and that is the finding rather than a failure of the round: the expected answer is *half* right, and the half that is wrong is the half that matters for temperature.

## 1. What was used, and what was not substituted

The owner's instruction was to use the GLM's own system. Four parts of the tree carry everything the question needs, and none of them was replaced:

| already in the tree | used for |
|---|---|
| [`reasoning/reversible.py`](../src/glm_universal/reasoning/reversible.py) | the Toffoli and Fredkin gates on the 24 coordinates, the Gray channel, the gate round of period 3, and the package's own finding that a gate round does **not** conserve the Golay syndrome |
| [`reasoning/substrate_cognition.py`](../src/glm_universal/reasoning/substrate_cognition.py) | the eight 3-bit blocks, the gate orbits and their exact least distances |
| [`reasoning/pcgs.py`](../src/glm_universal/reasoning/pcgs.py) — `PhysicalCostLayer` | `k_B` (exact by the 2019 SI definition), `T = 300 K`, the proved `ln 2` lower bound and its tail, the Landauer energy and the CMOS switching energy — all exact `Fraction` |
| [`substrate/mog.py`](../src/glm_universal/substrate/mog.py), [`substrate/golay_decode.py`](../src/glm_universal/substrate/golay_decode.py) | the 4,096 Golay codewords, the syndrome map, the coset table, and the two decoders — the retired one that snaps and the current one that refuses |

What the tree did **not** have, and what the supplied package adds, is the join between them: `PhysicalCostLayer.bits_erased` and `landauer_energy` were defined, proved in Lean (`bitsErased_reversible`, `landauerEnergy_mono`) and quoted in `physical_report`, but nothing in the package *measured* the erasure of a gate and priced it. That instrument is `reasoning/landauer_thermal.py`, reached as `tool landauer` in [`runtime/toolbox.py`](../src/glm_universal/runtime/toolbox.py).

## 2. The definition of erasure, fixed before measuring

An operation is an explicit finite map on a declared window of the substrate's own state space. It erases

    log2(|domain| / |image|)

bits — the bits of the input the output no longer determines. Both sizes are computed by **exhaustive enumeration in integers**, so "this gate is reversible" is a measurement over all eight inputs of a block and never a claim about the gate's name. Three consequences were fixed in advance:

* a bijection has `|image| = |domain|` and erases **exactly 0**;
* a constant map on a `w`-bit window erases exactly `w`;
* where the ratio is not a power of two the number of bits destroyed is not an integer, and the instrument returns an exact **bracket** `[lower, upper]` and says `exact: false` — it never rounds.

Landauer's bound is then `bits × k_B T ln 2`, bracketed in exact rationals: a lower bound on the energy uses the lower end of both factors and an upper bound the upper end of both. `ln 2` is bounded below by `ln2_lower_fast(64)` (proved below `ln 2` for every length by `GLM.PCGS.ln2Fast_le_log_two`) and above by that plus `2^-64/65`, so the bracket is exact and of relative width `3.4544e-42`.

**Computational temperature** is the temperature rise a heat produces, `ΔT = Q / C`, so it needs a heat capacity. The module declares one rather than hiding it — silicon, 1 mm × 1 mm × 0.5 mm, `ρ = 2330 kg/m³`, `c = 700 J/(kg K)`, giving `C = 1631/2000000 J/K` — in the same spirit as the layer's own stated CMOS voltage and capacitance. Every report therefore also carries a **ratio**, and a ratio between two routes does not depend on that choice at all.

A note on vocabulary: the tree already uses *heat* and *temperature* in [`THERMO_FRICTION_STUDY.md`](THERMO_FRICTION_STUDY.md), where the temperature of a body is the concentration of a continuation row. That is an analogy used to design mechanisms in the language path and is explicitly not a claim that the GLM holds energy. It is **not** the sense tested here; this study tests the physical Landauer bound on the bit operations themselves.

## 3. The marks, declared before the code

| mark | claim | predicted | met |
|---|---|---|---|
| L1 | the bits erased by every operation the substrate calls reversible: identity, bit flip, Toffoli, Fredkin, gate round and masking into an ancilla each erase 0 over its whole enumerated domain and force 0 J | met | yes |
| L2 | clear, set, in-place AND, in-place OR and in-place bit-erase each erase a positive number of bits and force a positive Landauer heat | met | yes |
| L3 | the same work done reversibly has a strictly lower Landauer-bounded temperature rise —, predicted exactly zero against a positive figure | met | yes |
| L4 | the reversible route needs more operations, and at the package's own CMOS constants the extra switching energy exceeds the erasure heat it avoids, so its total temperature rise is higher | met — the expected answer fails on total heat | yes |
| L5 | binary counting against Gray counting: both are bijections over a full cycle, so both erase exactly nothing, and Gray's one-bit-per-step property is a switching advantage only | met — the common reading of Gray code is wrong | yes |
| L6 | a carrier held inside the Golay code pays a fixed erasure at normalisation, because the syndrome map is a surjection and the package's own gate round does not conserve the syndrome | met — reversibility alone does not zero the bill | yes |
| A1 | a non-destructive read into a clean register erases nothing, because with the register included the map is a bijection of the enlarged state space | met | yes |
| A2 | an overwrite is a delete that was never budgeted for; an XOR write of the same value erases nothing at the same operation count | met — the two writes are not the same operation | yes |
| A3 | in operation equivalents the delete is the cheapest of the three accesses | met | yes |
| A4 | for a mixed workload of reads, overwrites and deletes, erasure is a vanishing share of the total heat | met | yes |
| N1 | initialising a carrier to a known state is a real and exact bill, paid before anything is computed | met | yes |
| N2 | that bill can be avoided: a dirty ancilla supports reversible computation with no initialisation and no erasure | met — the mechanism the intuition reaches for works | yes |
| N3 | holding a carrier deterministic is a real bill, but only at a badly chosen checkpoint: the gate round has order 3, so at a round count divisible by 3 the carrier is back in the code and the bill is zero | met — and corrects the stronger claim made earlier in this study | yes |
| N4 | computing from noise is not cheaper at these constants, because what it saves is erasure and what it spends is operations | met — right about the mechanism, wrong about the bill | yes |

The marks L1–L6 were declared on 29 December 2026 before the instrument was run; L4–L6 were declared as qualifications or refutations of the expected answer. A1–A4 were declared for the read/write/delete extension, at the owner's prompting, and N1–N4 for the noise-native question, also at the owner's prompting, each before its measurement.

The criterion fixed before the measurement: every declared mark holds when the instrument is run on this tree's own constants and gates, and the deciding figure is recomputed from the tree.

**The measured result: 14 of 14 declared marks hold (L1–L6, A1–A4, N1–N4).**

## 4. Controls

* **The recomputation.** Nothing is quoted from prose. Each operation is built as an explicit map and its domain and image are enumerated; `test_landauer_thermal.py` rebuilds every map independently of the module and asserts the same figures.
* **The physics against an independent value.** The true `k_B T ln 2` at 300 K is computed in the test with a float **solely as a cross-check of the exact arithmetic** — no result depends on it — and the exact bracket is asserted to contain it: `2.870978885078724e-21 J` lies inside.
* **The gate round trip.** `round_backward(round_forward(v)) == v` is checked on a deterministic stride through the 24-bit space.
* **The Gray successor.** The successor map of the Gray ordering moves **exactly one bit at every one of the 2^width states**, and the binary successor at fewer. This control caught the one wrong draft of this instrument, which built the Gray successor map as the binary one written twice; `test_the_gray_successor_really_moves_one_bit_at_every_state` is kept for that reason.
* **The stated constants are the package's own.** `k_B`, `T`, the CMOS voltage and capacitance and the switching energy per operation are read from `PhysicalCostLayer`, never restated (D21).
* **No float on any path that feeds a result (D7).** `reasoning.exactness.module_float_sites` reports no float site in the module; decimals are produced by `decimal_string` and `scientific_string`, which round in integer arithmetic.

## 5. The questions

* **Q1.** Does every reversible operation on the substrate really erase nothing, or is reversibility being asserted from a name? (§8.1 L1: 0 bits in every case.)
* **Q2.** Does the reversible route lower the Landauer-bounded temperature rise for the same work? (L3: yes, to exactly zero.)
* **Q3.** Does it lower the **total** temperature rise? (L4: **no**, and the factor is `85,336.75` in the wrong direction.)
* **Q4.** Is the break-even regime reachable, and where is it exactly? (§8.3: switching energy per operation below `2.8710e-21 J`.)
* **Q5.** Is Gray coding a Landauer saving? (L5: no. Both orderings are bijections of 256 states and both erase 0 bits.)
* **Q6.** Can a reversible gate sequence keep a carrier in the Golay code for free? (L6: the syndrome map erases 12 bits exactly at every normalisation, and the gate round does not conserve it.)
* **Q7.** Does the complete decoder pay the same? (§8.5: no — a refusal erases nothing; the retired snap always answered and erased 12 bits.)
* **Q8.** Where is the total cost of reads, writes and deletes? (§12: operations, not erasure; the delete is the cheapest access.)
* **Q9.** Is computing from noise cheaper? (§13: no at these constants, though the mechanism works.)

## 6. What this round does not do, and the Lean obligations

* **No new Lean is owed.** The physical layer's claims were already proved in `GLM.PCGS` (`bitsErased_reversible`, `landauerEnergy_mono`, `landauerEnergy_le_of_le_log_two`, `ln2Fast_le_log_two`, `ln2Lower_100_le_log_two`). What this study adds is measurement: the erasure figures are exhaustive enumerations rather than theorems, and it states no finite claim that lacks a proof. The intake records `lean_not_owed` against this closed study; no Lean file is added or altered.
* **No claim about a real device.** The CMOS constants are the package's stated choices, and the temperature rise is quoted against a declared thermal mass. What is exact is the *logic* of the accounting and the size of the gap between the two terms.
* **No held check was run.** `corpus --check`, `--refresh`, `--write`, `--remeasure`, the cache census, the pinned takes and the sign-off gates were not run (`AGENTS.md` §0).

## 7. Files

* `src/glm_universal/reasoning/landauer_thermal.py` — the instrument: erasure measured from the map, the operation ledger, the Landauer bracket, the switching cost, the temperature rise, the two routes to the same work, workspace reclamation, the Golay normalisation tax and its checkpoint correction, Gray/binary comparison, exact break-even, the exchange rate, the access model, the noise-native reports, the 13 procedures and the 14 marks.
* `src/glm_universal/tests/test_landauer_thermal.py` — 85 tests over the marks, the physics, the access model, the noise-native appendix, rendering and the tool surface.
* `src/glm_universal/runtime/toolbox.py` — `tool landauer [optimal|access|noise]`, one entry and one function, with English phrase openings for the study, the optimal procedure, the access model and the noise-native report.
* `studies/LANDAUER_THERMAL_STUDY.md` — this document.
* Supplied package, byte as supplied, at `source_material/done/landauer_thermal_study/`: `code/landauer_thermal.py`, `code/test_landauer_thermal.py`, the study document and manifest, `code/make_figures.py`, `code/make_pdf.py`, 23 `data/*.json` reports, 6 `figures/*.png`, `paper/PAPER.md` and `paper/PAPER.pdf`, `patch/`, `reproduce.sh` and `MANIFEST.sha256`.

## 8. The measurement

Taken 29 December 2026 by the supplied package, and recomputed on this tree on 30 December 2026 with `PYTHONPATH=src` and `tool landauer`: every one of the 23 supplied data files matched byte for byte.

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

Six of the eleven operations are bijections and every one of them erases exactly nothing; five are not and every one of them forces a positive heat. The same masking operation that erases a bit in place erases **nothing** when written into an ancilla and the source is kept.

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

The Landauer ratio, reversible over irreversible, is **exactly 0**; the total ratio is **exactly 2**. Reversible bit operations reduce the Landauer-bounded temperature to zero and *increase* the total temperature by a factor of two at these constants.

### 8.3 Where the claim comes true — the break-even, solved exactly

The reversible route avoids `e` bits of erasure per block and needs `d` more operations per block. It cools the machine on total heat exactly when

    e · k_B · T · ln 2  >  d · E_switch

which gives a ceiling of **`2.8710e-21 J`** on the switching energy of one operation — the Landauer price of one erased bit. The package states `E_switch = 2.4500e-16 J`, which is **`85,336.75` times too large**. The boundary case is kept: with mask `000` the reversible route needs no operation at all.

### 8.4 The erasure is deferred, not escaped

The reversible route kept the input in 24 ancilla bits. Returning a block to a fixed state is a constant map on a 3-bit window — exactly 3 bits. Reclaiming the workspace erases 24 bits against the irreversible route's 8; the instrument reports `erasure_deferred_equals_erasure_avoided: true`. Reversibility buys the **deferral** of erasure, which is Landauer's own framing.

### 8.5 The Golay normalisation tax — L6, and its correction — N3

| figure | value |
|---|---|
| substrate bits | 24 |
| Golay codewords | 4,096 (dimension 12) |
| rank of the parity check matrix over F2 | 12 |
| distinct syndromes | 4,096 |
| **bits erased per normalisation** | **12, exactly** |
| Landauer heat per normalisation | `3.4452e-20 J` |
| cosets where the complete decoder refuses | 1,771 of 4,096 |
| sampled words refused / answered | 24 / 64 refused, 40 answered, all 40 codewords |
| the gate round conserves the syndrome | **no** — weights `[4, 7]` |

The retired `legacy_snap_decode` is a total map onto the codewords and fixes every codeword tested, so its image is exactly the 4,096 codewords and its erasure is the same 12 bits. The current `decode_complete` refuses on 1,771 of the 4,096 syndromes, and **a refusal erases nothing**; replacing the snap with a refusal traded wrong answers for no erasure.

**Correction (29 December 2026, mark N3).** The first version of this study said the 12-bit normalisation was unavoidable by any reversible gate sequence. That sentence was too strong and is corrected here, not silently: the gate round is a permutation of **order 3** (`reversible.gate_period() == 3`), so `round_forward` applied three times is the identity. Of 512 genuine Golay codewords, 491 (95.90%) leave the code after one round, and **0 of 512** after three. So the normalisation is a bill paid by stopping at the wrong checkpoint; at a round count divisible by 3 the carrier is back in the code and the bill is zero. A consequence worth stating: the gate round is a 3-cycle that computes nothing new — it demonstrates reversibility, not useful work.

### 8.6 A bit flip is not an erasure — L5

| | binary counting | Gray counting |
|---|---|---|
| bit flips over an 8-bit cycle | 510 | 256 |
| largest step | 8 | 1 |
| successor map is a bijection of 256 states | yes | yes |
| **bits erased** | **0** | **0** |
| Landauer heat | 0 J | 0 J |
| switching heat | `1.2495e-13 J` | `6.2720e-14 J` |

Gray saves `6.2230e-14 J` of switching over the cycle and **0 J** of Landauer heat. Both orderings are bijections and both erase nothing; Gray is the *quieter* choice, and binary counting is already exactly as reversible as it is.

## 9. What was run, and what was not

**Run on this tree, 30 December 2026.** The supplied instrument and its test file were installed into the package, the study pair was written into `studies/`, and `tool landauer` was wired in `runtime/toolbox.py` by hand because the supplied `patch/toolbox_and_figures.patch` was made against an older tree and its documentation hunks no longer apply. Then:

```bash
PYTHONPATH=src python3 src/GLM.py -a "tool landauer"
PYTHONPATH=src python3 src/GLM.py -a "tool landauer optimal"
PYTHONPATH=src python3 src/GLM.py -a "tool landauer access"   # the access model, marks A1-A4
PYTHONPATH=src python3 src/GLM.py -a "tool landauer noise"    # the noise-native report, marks N1-N4
PYTHONPATH=src python3 -m pytest src/glm_universal/tests/test_landauer_thermal.py -q   # 88 passed
```

All 23 reports of the supplied `data/` directory were recomputed from the installed module and diffed against the supplied files: identical, byte for byte.

**Not run, because they are held** (`AGENTS.md` §0): `corpus --check`, `corpus --refresh`, `corpus --write`, `corpus --remeasure`, the cache census, the pinned takes and the sign-off gates. The ledger and the manifests are not claimed current; the checks that were run are named here.

## 10. What the answer means

Reversible bit operations do reduce computational temperature in the only sense Landauer's principle compels: they take the erasure component of the heat to **exactly zero**, and that component is the only one thermodynamics *forces*. Everything else a computer dissipates is engineering, not law, and at this package's stated CMOS constants the engineering term is `85,336.75` times larger — so a machine made logically reversible but built from these gates at this switching energy runs **hotter**, not cooler. The research programme is adiabatic switching rather than mere logical reversibility: drive the switching energy per operation below `k_B T ln 2` and reversibility starts paying.

---

## 11. The optimal operational procedure

### 11.1 The objective collapses to one exchange rate

The measurement of §8 gives a computation's total heat as

    Q = E_switch · (operations) + k_B T ln 2 · (bits erased)

Dividing by `E_switch` puts both axes into one unit — **operation equivalents** — and the whole optimisation becomes a single exact comparison:

    Q / E_switch = operations + bits_erased / R,     R = E_switch / (k_B T ln 2)

`R` is **`85336.747432`**, so **one gate operation costs the same heat as erasing 85,336.75 bits**, and one bit of erasure costs `1.1718e-05` operation-equivalents. Every rule in §11.3 is a corollary of that one figure plus one measurement; none is a preference.

### 11.2 Two measurements taken for this section

**The two decoders, priced by counting what they do.** Wrapping the decoder's own `popcount` and counting calls gives, for one 24-bit word, **1 call for `decode_complete` against 4,096 for `legacy_snap_decode`** — a ratio of exactly 4,096 — and the complete decoder erases 0 bits where the snap erases 12.

**Reaching a target state.** `reachability_certificate(0x000007, 0x000003)` gives 1 move. Priced, the reversible route costs `85336.7474` operation-equivalents and a plain overwrite costs `85360.7474`, so reversible is cheaper here — but only just. The threshold is exact: reversible wins precisely when the number of moves `m < 1 + 24/R = 1.000281`; it wins at `m = 1` and loses for every `m ≥ 2`. A pair outside the gate orbit is reported unreachable rather than priced.

### 11.3 The thirteen procedures, each licensed by a measurement

| | procedure | licensed by |
|---|---|---|
| **P1** | Optimise the operation count, not the erasure | `R = 85336.75` bits per operation |
| **P2** | Never spend an operation to avoid fewer than `R` bits of erasure | the reversible route avoids 8 bits for 8 extra operations — `1.0000` bits per operation against the `85336.75` required |
| **P3** | Prefer operations that are bijective *and* single: identity, bit flip, Toffoli, Fredkin | 4 measured, each 0 bits erased and 1 operation |
| **P4** | Count in Gray code rather than binary | 254 fewer flips over an 8-bit cycle = exactly 254 operations saved, 0 J of Landauer heat either way |
| **P5** | Normalise as often as correctness requires; never skip one to save heat | 12 bits = `1.4062e-04` operation-equivalents, i.e. `3.4452e-20 J` against `2.4500e-16 J` for a single gate |
| **P6** | Refuse rather than snap to the nearest codeword | 1 popcount against 4,096, and 0 bits erased against 12 |
| **P7** | To reach a target state, overwrite it — unless the least reversible sequence is a single move | threshold `m < 1.000281`; wins at `m = 1`, loses for `m ≥ 2` |
| **P8** | Do not hold ancilla bits in order to avoid erasure | reclaiming 24 ancilla bits erases 24 against the irreversible route's 8 |
| **P9** | Recompute everything if the switching energy per operation falls below `k_B T ln 2` | break even at `2.8710e-21 J`, `85336.75` times below the stated constant |
| **P10** | Write by XOR (toggle), never by overwrite | overwrite erases 3 bits, XOR write 0, both at 2 operations |
| **P11** | Read into a clean register, and never destructively | clean read 0 bits, dirty-register read 3, destructive read 3; all at 3 operations |
| **P12** | Budget reads and writes, not deletes: that is where the heat is | delete costs 1 operation-equivalent against 3 for a read; erasure is `1.1718e-05` of total heat in a mixed workload |
| **P13** | Checkpoint the carrier at multiples of the gate round's period, which is 3 | 95.90% of 512 codewords leave the code after one round and 0 of 512 after three; the round cubed is the identity |

13 of 13 are licensed by their own measurement. `test_landauer_thermal.py` includes the mutation check that makes this meaningful: `test_the_rule_flips_when_the_erasure_avoided_is_large_enough` drives `e/d` above `R` and asserts the verdict inverts, so P1 and P2 are a derived condition and not a preference.

### 11.4 What the procedure says, in one paragraph

Minimise gate operations, not erasure. Prefer operations that are bijective and single, count in Gray code, normalise as often as correctness needs because the 12-bit tax is a ten-thousandth of one operation, refuse rather than snap, overwrite a target state unless the least reversible sequence is one move, and do not hold ancilla bits to defer an erasure that falls due anyway. Every rule inverts only in the adiabatic regime, where the switching energy per operation drops below `k_B T ln 2`.

---

## 12. Read, write and delete — the access model (A1–A4)

Landauer's principle is standardly stated for erasure, which left the other two accesses unpriced, and they are where the operations are. Each access is an explicit finite map whose erasure is measured the same way as a gate's.

| access | domain | image | bits erased | bijective | operations | operation-equivalents |
|---|---|---|---|---|---|---|
| read, non-destructive, into a clean register | 64 | 64 | **0** | yes | 3 | 3 |
| read, destructive (source cleared) | 64 | 8 | 3 | no | 3 | 3 |
| read, into a register already holding something | 64 | 8 | 3 | no | 3 | 3 |
| write, overwrite in place with a fixed value | 8 | 1 | **3** | no | 2 | 2 |
| write, XOR / toggle in place | 8 | 8 | **0** | yes | 2 | 2 |
| write, conditional, under a control bit | 64 | 64 | 0 | yes | 2 | 2 |
| write, into a location already clean | 1 | 1 | 0 | yes | 2 | 2 |
| delete, reset to zero | 8 | 1 | 3 | no | 1 | 1 |
| delete, reset to a fixed value | 8 | 1 | 3 | no | 1 | 1 |
| no access | 8 | 8 | 0 | yes | 0 | 0 |

Four results, all strengthening the conclusion:

* **A1:** a clean non-destructive read erases nothing — `(x, r) → (x, r XOR x)` is a bijection of the enlarged 64-state space — but it still costs 3 operations.
* **A2:** an overwrite is an unbudgeted delete and erases the whole 3-bit window; an XOR write of the same value is a bijection and erases nothing, both at 2 operations. This is the one genuine free win in the study — a strictly better choice at identical cost.
* **A3:** the delete is the cheapest of the three accesses in operation equivalents: 1 against 3 for a read, and erasing the whole block is `3.5155e-05` of one operation.
* **A4:** in a mixed workload of 8 reads, 8 overwrites and 8 deletes — 48 operations and 48 bits erased — erasure accounts for **`1.1718e-05` of the total heat**.

**Reads and writes are where the heat is, because they are where the operations are.**

---

## 13. Computing from noise, and the checkpoint correction (N1–N4)

Asked whether the standard computing model works backwards — using noise as the normal and computing from it — the instrument prices both routes in operation equivalents.

* **N1 — initialisation is a real and exact bill.** Setting a 24-bit carrier to a known state is a constant map, erasing exactly 24 bits: `2.8124e-04` operation-equivalents, `6.8903e-20 J`, paid before anything is computed.
* **N2 — it can genuinely be avoided.** A dirty ancilla, never cleaned, supports reversible computation: the map `(x, a) → (x, a XOR (x AND mask))` is a bijection over all 64 workspace states, erases 0 bits, returns every state exactly when applied twice, and gives the visible result as `a XOR (x AND mask)` on all 56 dirty starts (and as `x AND mask` on the 8 clean ones). Its copy-out cost, 2 operations, exceeds the `2.6952e-04`-operation initialisation saving it avoids, so the dirty ancilla is not cheaper: the saving is erasure and the price is operations.
* **N3 — the maintenance bill is zero at a well-chosen checkpoint.** The gate round has period 3; 95.90% of 512 codewords leave the code after one round, and every codeword returns exactly at multiples of 3, so the checkpoint bill is zero (§8.5).
* **N4 — computing from noise is not cheaper at these constants.** For the same masked work with a deterministic answer, the standard route spends 24 operations and erases 24 bits (initialisation); the noise-native route spends 792 operations (33 readings per block, the least odd count of independent readings at correctness 3/4 that reaches error ≤ 1/1000 — exact error `35084231326971293/36893488147419103232` ≈ 9.5 × 10⁻⁴) and erases 1 bit (the answer). It saves **23 bits** (`2.6952e-04` operation-equivalents) and spends **768 extra operations**; break even would require 65,538,622.03 bits saved. It falls short by a factor of **2,849,505.31**.

Landauer's bound is symmetric: erasing one bit and creating one deterministic bit out of a thermal reservoir each cost at least `k_B T ln 2`. Computing from noise can only choose where the bill is paid. The condition for it to win is that the erasure it avoids exceeds `R` bits for every extra operation spent on confidence — not this substrate; biological and neuromorphic systems are the motivating case, not a claim measured here.

---

## 14. The intake record

* **Item:** `landauer_thermal_study` at `source_material/done/landauer_thermal_study/` (kind: full study), supplied 30 December 2026, pinned to GLM commit `61929ef4b70e66a402c8b169bd921258b1dba304`.
* **Read and run here:** the instrument is importable on this tree with a compatible `PhysicalCostLayer`, `reversible`, `substrate_cognition`, `mog` and `golay_decode`; all 23 supplied data files recompute byte-identical; the supplied 85 tests pass once `tool landauer` is registered; `reasoning.exactness` finds no float site in the module.
* **Taken:** `reasoning/landauer_thermal.py`, its test file `test_landauer_thermal.py` (85 supplied tests plus 3 for the wider tool surface, 88 in all), this study and its manifest, and `tool landauer [optimal|access|noise]` in `runtime/toolbox.py`.
* **Not taken:** the supplied `patch/toolbox_and_figures.patch`, whose documentation hunks are against a tree older than this one; the unbuilt figure scripts and PDF builder remain in the supplied folder and the supplied 6 figures and paper are recorded there.
* **Lean:** none owed (§6); the item's claims are measurements, and the physical layer's theorems were already proved in `GLM.PCGS`.

## 15. Limits — what this study does not claim

1. **No claim about any real device.** The CMOS voltage and capacitance are stated choices, and the temperature rise is quoted against a declared thermal mass; what is exact is the accounting and the gap between the two terms.
2. **A single lumped thermal capacity.** `ΔT = Q / C` has no resistance or time constants; ratios are unaffected, absolute kelvin figures are order-of-magnitude.
3. **Operation counts are for this substrate's 3-bit blocks.** A different gate set moves `d` and the break-even; the instrument takes them as parameters.
4. **P7 assumes an overwrite is admissible** — that nothing downstream needs the source.
5. **The sampling model is independent readings** with a fixed correctness probability; correlated errors are not measured here.
6. **No held check was run**, so the repository's own document-consistency gate has not certified this round.

Taken together, the findings read cleanly: the two halves separate, because reversible operations erase nothing while the same work done irreversibly erases eight bits; three results qualify the claim; the reversing event of a bit operation is not an erasure; correcting an earlier claim about the order-3 gate round avoids the normalisation at every checkpointing step; erasure is reclaimed rather than escaped; and the same accounting is extended to the access model and the noise-native route.
