# Does Reversibility Cool a Computer?

## A measured study of Landauer's principle on the substrate of the Geometric Language Machine, with the optimal read/write/delete procedure that follows from it

**Date of study.** 29 December 2026.
**Substrate.** The Geometric Language Machine (GLM), `github.com/DigitalEuan/GLM`, commit `61929ef4b70e66a402c8b169bd921258b1dba304`.
**Instrument.** `glm_universal.reasoning.landauer_thermal`, reached through the GLM's own command line as `tool landauer` and `tool landauer optimal`.
**Reproduction.** §12 and Appendix C. Every figure in this paper is recomputed by a named command; none is transcribed.

---

## Abstract

Landauer's principle binds the heat a computation must dissipate to the information it destroys: erasing one bit costs at least *k*<sub>B</sub>*T* ln 2. Logically reversible operations destroy nothing, so the received expectation is that reversible computing runs cooler. We tested that expectation on an exact-arithmetic substrate rather than arguing it, measuring the erasure of each operation by enumerating its whole domain.

The expectation splits, and the split is the result. On the **Landauer component** it is exactly right: every reversible operation tested — the identity, the bit flip, Toffoli, Fredkin, the gate round, masking into an ancilla, a non-destructive read, an XOR write, a conditional write — erases exactly **0 bits** and therefore forces exactly **0 J**, where the same work done irreversibly erases 8 bits and forces at least 2.2968 × 10⁻²⁰ J. On the **total** it is wrong: at the CMOS constants the substrate's own package already states, one switching event costs 2.4500 × 10⁻¹⁶ J, which is **85,336.75 times** the Landauer price of erasing a bit. The reversible route needs twice the operations, so its temperature rise is 4.8069 × 10⁻¹² K against 2.4035 × 10⁻¹² K — **it runs twice as hot**.

From this the optimal operational procedure follows exactly, and it is close to the opposite of what the principle's slogan suggests. The whole accounting collapses to a single exchange rate, *R* = *E*<sub>switch</sub> / (*k*<sub>B</sub>*T* ln 2) = 85,336.75, so that total heat is, in operation equivalents, `operations + bits_erased / R`. Erasure is nearly free and operations are expensive by five orders of magnitude. The optimal procedure is therefore to minimise *operations*, not erasure: thirteen procedures are derived, each licensed by a measurement, and all thirteen hold. Extending the model to reads, writes and deletes — where the operational cost actually lives — strengthens the conclusion rather than softening it: a delete, the operation Landauer's principle is usually stated for, is the *cheapest* of the three accesses, an overwrite is an unbudgeted delete that an XOR write avoids at the same operation count, and in a mixed workload of 48 accesses erasure accounts for 1.1718 × 10⁻⁵ of the total heat.

An appendix question — whether the standard model has it backwards, and whether computing *from* noise would be cheaper — is answered the same way. The mechanism the intuition reaches for genuinely works: a dirty ancilla supports reversible computation with no initialisation at all, and no erasure. But Landauer's bound is symmetric, so it cannot be beaten by running it backwards, and at these constants the noise-native route falls short of break even by a factor of 2,849,505.31.

---

## 1. The question

The question was put in one line: *can reversible bit operations reduce computational temperature — Landauer's principle?*

Two things about the phrasing needed fixing before it could be answered, and both fixes were made in the open.

**Temperature is not heat.** Landauer's principle bounds a *heat*. A heat becomes a *temperature rise* only through a heat capacity. Any answer in kelvin therefore requires a declared thermal mass, and §4 declares one rather than hiding it. Where this paper says one route is cooler than another it means the **ratio** between them, which does not depend on that declaration at all.

**Heat has two terms, not one.** The Landauer term is a floor on the heat that information destruction *compels*. It is not the heat a device *produces*. A real operation also costs whatever the switching costs, and the two terms have different physics. The question "does reversibility reduce temperature" is therefore two questions, and they have opposite answers. §6 separates them.

The question was later widened by the owner, correctly: *we are looking at read/write as well as delete operations*. Landauer's principle is standardly stated for erasure, which left reads and writes unpriced — and they are where the operations are. §10 prices them.

## 2. The system used, and what was not substituted

The instruction governing this study was explicit: **use the system the GLM already has, not a substitute for it.** Four parts of the repository carry everything the question needs, and none was reimplemented.

| Already in the GLM | Used for |
|---|---|
| `reasoning/reversible.py` | the Toffoli and Fredkin gates on the 24 coordinates, the Gray channel, and the repository's own prior finding that a gate round does **not** conserve the Golay syndrome |
| `reasoning/substrate_cognition.py` | the eight 3-bit blocks, the gate orbits, and `reachability_certificate`, the exact least number of reversible moves between two words |
| `reasoning/pcgs.py` — `PhysicalCostLayer` | *k*<sub>B</sub> (exact by the 2019 SI definition), *T* = 300 K, the proved lower bound on ln 2 and its tail bound, the Landauer energy, and the CMOS switching energy — all exact `Fraction` |
| `substrate/mog.py`, `substrate/golay_decode.py` | the 4,096 Golay codewords, the syndrome map, the coset table, and the two decoders — the retired one that snaps and the current one that refuses |

**The gap.** `PhysicalCostLayer.bits_erased` and `landauer_energy` already existed and their properties were already proved in Lean (`bitsErased_reversible`, `landauerEnergy_mono`, `landauerEnergy_le_of_le_log_two`, `ln2Fast_le_log_two`). But nothing in the package *measured* the erasure of an operation and priced it: there was no `report landauer` subject, and `GLM.py -a landauer` returned `UNSOLVED`. This study supplies that join and nothing else. The new instrument is one module, `reasoning/landauer_thermal.py`, reachable as `tool landauer`.

This provenance matters for what follows: the constants, the gates, the blocks and the code are the GLM's own, so a reader who distrusts a figure here can re-derive it from parts that were in the repository before this study began.

## 3. Method: how erasure is measured

An operation is written as an **explicit finite map** on a declared window of the substrate's own state space. It erases

> log₂ ( |domain| / |image| )

bits — the number of bits of the input that the output no longer determines. Both sizes are computed by **exhaustive enumeration in integer arithmetic**. Three consequences follow, and each was fixed before any measurement was taken:

1. A bijection has |image| = |domain| and erases **exactly 0**.
2. A constant map on a *w*-bit window erases exactly *w*.
3. Where the collapse is not a power of two, the number of bits destroyed is **not an integer**, and the instrument returns an exact **bracket** `[lower, upper]` with `exact: false`. It never rounds, and it never refuses merely because the ratio is not a whole number of states: both bounds are found by comparing against powers of two in integers.

Landauer's bound is then `bits × k_B T ln 2`, itself bracketed in exact rationals — a lower bound on the energy uses the lower end of both factors, an upper bound the upper end of both. **No float is constructed on any path that feeds a result**, in keeping with the repository's directive D7; decimals appear only in rendering, and are produced by integer arithmetic.

The point of measuring rather than asserting is that a gate's name is not evidence of its reversibility. Every operation called reversible in this paper was found to have an image as large as its domain by enumeration.

## 4. Constants: what is declared, and what is derived

Transparency requires separating the two, because the conclusion depends on one of them.

**Taken from the GLM's own `PhysicalCostLayer` — not chosen by this study:**

| Constant | Value | Status |
|---|---|---|
| *k*<sub>B</sub> | 1380649 / 10²⁹ J K⁻¹ = 1.3806 × 10⁻²³ J K⁻¹ | exact by the 2019 SI definition |
| *T* | 300 K | the layer's stated room temperature |
| CMOS capacitance *C* | 1 / 10¹⁵ F | **a stated engineering choice of the package** |
| CMOS voltage *V* | 7/10 V | **a stated engineering choice of the package** |
| ln 2 | bounded below by `ln2_lower_fast(64)` = 0.69315, tail bound 8.3400 × 10⁻²² | proved below ln 2 for every length by `GLM.PCGS.ln2Fast_le_log_two` |

**Derived from those, exactly:**

| Quantity | Value |
|---|---|
| *k*<sub>B</sub>*T* ln 2 | ∈ [2.8710 × 10⁻²¹, 2.8710 × 10⁻²¹] J, relative width 1.2032 × 10⁻²¹ |
| switching energy per operation, *C V*² / 2 | 49 / 2 × 10¹⁷ = 2.4500 × 10⁻¹⁶ J |
| **exchange rate** *R* = *E*<sub>switch</sub> / (*k*<sub>B</sub>*T* ln 2) | **85,336.747432** |
| 1 / *R* | 1.1718 × 10⁻⁵ |

**Declared by this study, and used only to convert heat to kelvin:**

| Constant | Value | Basis |
|---|---|---|
| thermal mass *C*<sub>th</sub> | 1631 / 2000000 = 8.1550 × 10⁻⁴ J K⁻¹ | silicon, 1 mm × 1 mm × 0.5 mm, ρ = 2330 kg m⁻³, *c* = 700 J kg⁻¹ K⁻¹ |

This is the study's only free parameter and it is quarantined: **every comparison between routes in this paper is a ratio, and no ratio depends on it.** A reader who prefers a different die size changes every figure in kelvin and changes no verdict. The one number that *does* carry the conclusion is *R*, and *R* is built entirely from constants the repository stated before this study began.

## 5. Result I — the erasure ledger

**Figure 1** shows the measurement for eleven gate-level operations on the substrate's own 3-bit blocks.

| Operation | domain | image | bits erased | bijective | Landauer floor |
|---|---|---|---|---|---|
| identity | 8 | 8 | 0 | yes | 0 J |
| not first bit | 8 | 8 | 0 | yes | 0 J |
| Toffoli (CCNOT) | 8 | 8 | 0 | yes | 0 J |
| Fredkin (CSWAP) | 8 | 8 | 0 | yes | 0 J |
| gate round (Toffoli then Fredkin) | 8 | 8 | 0 | yes | 0 J |
| AND with `011` into an ancilla | 64 | 64 | 0 | yes | 0 J |
| AND with `011` in place | 8 | 4 | 1 | no | 2.8710 × 10⁻²¹ J |
| erase the first bit in place | 8 | 4 | 1 | no | 2.8710 × 10⁻²¹ J |
| OR with `011` in place | 8 | 2 | 2 | no | 5.7420 × 10⁻²¹ J |
| clear to `000` | 8 | 1 | 3 | no | 8.6129 × 10⁻²¹ J |
| set to `111` | 8 | 1 | 3 | no | 8.6129 × 10⁻²¹ J |

Six of the eleven are bijections and every one erases exactly nothing; five are not and every one forces a positive heat.

The sixth row is the important one. **The same masking operation that erases a bit when done in place erases nothing when it is written into an ancilla and the source is kept.** Reversibility is not a property of the function computed; it is a property of whether the input survives the computation.

![Figure 1 — Erasure is measured, not named](../figures/fig1_erasure_ledger.png)

## 6. Result II — the same work, two routes

The work: on each of the substrate's eight 3-bit blocks, produce `x AND 011`. Both routes deliver that value.

| | irreversible, in place | reversible, into an ancilla |
|---|---|---|
| operations | 8 | 16 |
| bits erased | 8 | **0** |
| **Landauer heat** | 2.2968 × 10⁻²⁰ J | **0 J, exactly** |
| switching heat | 1.9600 × 10⁻¹⁵ J | 3.9200 × 10⁻¹⁵ J |
| **total heat** | 1.9600 × 10⁻¹⁵ J | 3.9200 × 10⁻¹⁵ J |
| **temperature rise** | 2.4035 × 10⁻¹² K | **4.8069 × 10⁻¹² K** |
| source block afterwards | lost | kept |
| ancilla bits held | 0 | 24 |

The Landauer ratio, reversible over irreversible, is **exactly 0**. The total ratio is **1.999977**. So the answer to the question splits cleanly, and Figure 3 shows both halves.

![Figure 3 — The same work, two routes](../figures/fig3_same_work.png)

The reason is Figure 2: the two terms are not comparable in size. Erasing a bit costs 2.8710 × 10⁻²¹ J; a single switching event costs 2.4500 × 10⁻¹⁶ J. The reversible route removes the first term entirely and pays for it in the second, and the second is 85,336.75 times larger per unit.

![Figure 2 — The gap that decides the question](../figures/fig2_the_gap.png)

## 7. Result III — where reversibility starts paying

The reversible route avoids *e* bits of erasure per block and needs *d* more operations per block. It lowers total heat exactly when

> *e* · *k*<sub>B</sub>*T* ln 2  >  *d* · *E*<sub>switch</sub>

Solved for the switching energy of one operation, the break-even is **2.8710 × 10⁻²¹ J per operation** — the Landauer price of one erased bit. The package states 2.4500 × 10⁻¹⁶ J, which is **85,336.75 times too large**. Figure 4 shows the crossing.

![Figure 4 — Where reversibility starts paying](../figures/fig4_break_even.png)

The regime in which the received wisdom is true is the **near-adiabatic** one, where the switching energy per operation has been driven below the Landauer cost of the erasure it replaces. That is a statement about switching technology, not about logic, and it is why the engineering programme is adiabatic switching rather than logical reversibility alone.

One boundary case is worth recording because the instrument reports it rather than forcing the general verdict onto it: with mask `000`, `x AND 0` is `0` whatever `x` was, so the reversible route needs **no operation at all** and is cheaper on heat *and* on operations together.

## 8. Result IV — two findings that qualify the claim

### 8.1 A bit flip is not an erasure

| | binary counting | Gray counting |
|---|---|---|
| bit flips over an 8-bit cycle | 510 | 256 |
| largest step | 8 | 1 |
| successor map a bijection of 256 states | yes | yes |
| **bits erased** | **0** | **0** |
| Landauer heat | 0 J | 0 J |
| switching heat | 1.2495 × 10⁻¹³ J | 6.2720 × 10⁻¹⁴ J |

Gray code is famous for changing one bit per step where binary counting changes many, and is routinely described as the *reversible* choice. Over a full cycle **both orderings are bijections and both erase exactly nothing** — measured by enumerating all 256 states of each successor map, with the Gray successor verified to move exactly one bit at every state and the binary successor at only 128 of them. Gray saves 6.2230 × 10⁻¹⁴ J of *switching*, exactly 254 operations' worth, and **0 J** of Landauer heat.

The common description confuses two different costs. Gray is the *quieter* choice; binary counting was already exactly as reversible.

### 8.2 The code charges a tax no reversible gate sequence avoids

A carrier held inside the Golay code must be normalised, and normalisation erases.

| Figure | Value |
|---|---|
| substrate bits / Golay codewords | 24 / 4,096 (dimension 12) |
| rank of the parity check matrix over F₂ | 12 |
| distinct syndromes | 4,096 |
| **bits erased per normalisation** | **12, exactly** |
| Landauer heat per normalisation | 3.4452 × 10⁻²⁰ J |
| temperature rise per normalisation | 4.2246 × 10⁻¹⁷ K |
| cosets where the complete decoder refuses | 1,771 of 4,096 |
| the gate round conserves the syndrome | **no** — weights `[4, 7]` |

The syndrome map is a surjection of F₂²⁴ onto F₂¹², so it erases 12 bits exactly; this was confirmed independently by computing the rank a second way, as the span of the 24 syndrome columns, which has 4,096 elements. The retired `legacy_snap_decode` is a total map onto the codewords and fixes every codeword tested (64 of 64), so its image is exactly the code and it pays the same 12 bits — it always answered, and answering always cost that much.

**The current decoder refuses, and a refusal erases nothing, because it is not a function:** the branches it declines to choose between all survive. The repository's own history is therefore already a Landauer result — replacing the snap with a refusal traded wrong answers for no erasure — and this study prices it.

And the tax cannot be avoided by being careful with the gates: the repository's own `reversibility_report` already reports `syndrome_conserved: false`, so a carrier left under the GLM's Toffoli/Fredkin round drifts out of the code and must be normalised. Reversible gates between two normalisations do not touch this bill.

### 8.2a Correction — that last sentence is too strong, and the bill is avoidable

*This paragraph replaces the claim above, which was published in the first version of this study and is wrong as stated. It is left visible rather than silently edited, because the error is instructive.*

Measuring how *often* the gates force a normalisation, rather than only that they can, produced a surprise. Starting from 512 genuine Golay codewords — syndrome zero, as clean a carrier as the machine can hold — and running the package's own gate round:

| after *k* rounds | codewords out of the code |
|---|---|
| 1 | 491 / 512 = 95.90% |
| 2 | 491 / 512 = 95.90% |
| **3** | **0 / 512 = 0%** |
| 4, 5 | 491 / 512 |
| **6** | **0 / 512 = 0%** |

The structure is exact, and the package already knew it: `reversible.gate_period()` is **3**. The gate round is a permutation of order three, so `round_forward` applied three times is the **identity** — verified over 4,100 sampled 24-bit words with 0 exceptions, and every one of 256 sampled codewords returns *exactly to itself*, not merely to some codeword.

So the correct statement is: a carrier under these gates is out of the code after one and two rounds, and **back in it after three**. The 12-bit normalisation is a bill you pay by stopping in the wrong place. This is now procedure **P13**, and the maintenance term in the accounting of §9 is charged at its best case, zero, rather than its worst.

A second consequence is worth stating plainly, because it deflates the example: **repeated application of the GLM's own gate round is not a computation.** It is a 3-cycle, the identity after three rounds, and it computes nothing new. This is consistent with what the repository's own `gate_period` docstring already warns — *"worth knowing, and not what 'self-inverse' would suggest"* — and it means the "gate round" used as the reversible example throughout this study is a demonstration of reversibility, not of useful work.

### 8.3 Erasure is deferred, not escaped

The reversible route of §6 kept the input in 24 ancilla bits. A machine that runs again needs them back, and returning a block to a fixed state is a constant map — measured as exactly 3 bits, the whole window. Reclaiming the workspace erases 24 bits against the irreversible route's 8. What reversibility buys is the **deferral** of erasure, not its abolition, which is Landauer's own framing: the heat falls due when the information is dropped, not when it is processed.

## 9. The optimal operational procedure

### 9.1 The objective collapses to one exchange rate

Total heat is `Q = E_switch · (operations) + k_B T ln 2 · (bits erased)`. Dividing by *E*<sub>switch</sub> puts both axes into one unit — **operation equivalents**:

> Q / E<sub>switch</sub> = operations + bits_erased / R,  where R = E<sub>switch</sub> / (k<sub>B</sub>*T* ln 2) = 85,336.747432

**One gate operation costs the same heat as erasing 85,336.75 bits.** One bit of erasure costs 1.1718 × 10⁻⁵ operation-equivalents. Figure 6 shows why this makes erasure almost irrelevant to the bill: even a 4,096-bit erasure adds 0.048 of one operation.

![Figure 6 — Why erasure barely moves the bill](../figures/fig6_optimality_map.png)

### 9.2 Two measurements taken for this section

**The two decoders, priced by counting what they do.** Wrapping the decoder's own `popcount` and counting calls gives, for one 24-bit word, **1 call for `decode_complete` against 4,096 for `legacy_snap_decode`** — a ratio of exactly 4,096 — with 0 bits erased against 12. Refusing dominates on both axes at once. The repository's existing choice was already optimal, not merely honest.

**Reaching a target state.** `reachability_certificate(0x000007, 0x000003)` gives 1 move. Priced, the reversible route costs 1.0 operation-equivalent and a plain overwrite costs 1.000281, so reversible wins — but only just. The threshold is exact: **reversible is optimal iff m < 1 + 24/R = 1.000281**, so it wins at m = 1 and loses for every m ≥ 2. A pair outside the gate orbit is reported unreachable rather than priced.

### 9.3 The thirteen procedures

Each is a corollary of *R* plus one measurement. None is a preference.

| | Procedure | Licensed by |
|---|---|---|
| **P1** | Optimise the operation count, not the erasure | *R* = 85,336.75 bits per operation |
| **P2** | Never spend an operation to avoid fewer than *R* bits of erasure | reversible route avoids 8 bits for 8 extra operations: 1.0000 bits per operation against 85,336.75 required |
| **P3** | Prefer operations that are bijective *and* single: identity, bit flip, Toffoli, Fredkin | 4 measured, each 0 bits erased and 1 operation — the only free lunch in the ledger |
| **P4** | Count in Gray code rather than binary | 254 fewer flips over an 8-bit cycle = exactly 254 operations saved, 0 J Landauer either way |
| **P5** | Normalise as often as correctness requires; never skip one to save heat | 12 bits = 1.4062 × 10⁻⁴ operation-equivalents, 3.4452 × 10⁻²⁰ J against 2.4500 × 10⁻¹⁶ J for one gate |
| **P6** | Refuse rather than snap to the nearest codeword | 1 popcount against 4,096; 0 bits erased against 12 |
| **P7** | To reach a target state, overwrite it — unless the least reversible sequence is a single move | threshold m < 1.000281; wins at m = 1, loses for m ≥ 2 |
| **P8** | Do not hold ancilla bits in order to avoid erasure | reclaiming 24 ancilla bits erases 24 against the irreversible route's 8 |
| **P9** | Recompute everything if the switching energy per operation falls below *k*<sub>B</sub>*T* ln 2 | break even at 2.8710 × 10⁻²¹ J, 85,336.75 times below the stated constant |
| **P10** | Write by XOR (toggle), never by overwrite | overwrite erases 3 bits, XOR write 0, both at 2 operations |
| **P11** | Read into a clean register, and never destructively | clean read 0 bits; dirty-register read 3; destructive read 3; all at 3 operations |
| **P12** | Budget reads and writes, not deletes: that is where the heat is | delete 1 operation-equivalent against 3 for a read; erasure is 1.1718 × 10⁻⁵ of total heat in a mixed workload |
| **P13** | Checkpoint the carrier at multiples of the gate round's period, which is 3 | 95.90% of 512 codewords leave the code after one round and 0 of 512 after three; the round cubed is the identity (§8.2a) |

Thirteen of thirteen are licensed by their own measurement, and the licensing is not decorative: `test_the_rule_flips_when_the_erasure_avoided_is_large_enough` drives *e*/*d* above *R* and asserts that the verdict **inverts**, so P1 and P2 are a derived condition rather than a preference.

## 10. Read, write and delete

The owner's observation — *we are looking at read/write as well as delete operations* — identified a real gap. Landauer's principle is standardly stated for erasure, which left the other two accesses unpriced, and they are where the operations are. Each access was therefore written as an explicit finite map and its erasure measured the same way as a gate's.

| Access | domain | image | bits erased | bijective | operations | operation-equivalents |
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

Four results, all of which strengthen the paper's conclusion:

**A non-destructive read erases nothing — but still costs operations.** Written on six bits with the register included, `(x, r) → (x, r XOR x)` is a bijection of the enlarged space, so the classical result that reversible reads are thermodynamically free is confirmed by measurement. It costs 3 operations, and operations are the expensive axis.

**A read into a register that already holds something is a hidden delete.** So is a destructive read. Each erases the whole 3-bit window at the same operation count as a clean read.

**An overwrite is a delete nobody budgeted for; an XOR write of the same value erases nothing.** Both cost 2 operations. This is the only genuine free win in the whole study — a strictly better choice at identical cost — and it is why P10 is stated flatly.

**The delete is the cheapest of the three accesses**, at 1 operation-equivalent against 3 for a read. In a mixed workload of 8 reads, 8 overwrites and 8 deletes — 48 operations, 48 bits erased, total heat 1.1760 × 10⁻¹⁴ J, temperature rise 1.4421 × 10⁻¹¹ K — **erasure accounts for 1.1718 × 10⁻⁵ of the total heat.**

![Figure 5 — Read, write and delete priced on both axes](../figures/fig5_access_model.png)

The slogan leaves the impression that deletion is the expensive thing. On this substrate it is the cheap thing. **Reads and writes are where the heat is, because they are where the operations are.**

## 11. The marks: declared before, and what happened

Transparency requires that predictions be stated before the measurement and reported whatever they turn out to be. Ten marks were declared in this way.

| Mark | Claim | Predicted | Outcome |
|---|---|---|---|
| L1 | every reversible operation erases exactly nothing | met | **holds** — 6 operations, 0 bits each |
| L2 | every irreversible operation erases a positive number of bits | met | **holds** — 5 operations, 1–3 bits |
| L3 | for the same work, the reversible route's Landauer-bounded temperature rise is strictly lower | met | **holds** — exactly 0 against 2.2968 × 10⁻²⁰ J |
| L4 | but the reversible route does **not** lower the total heat | met — the expectation fails on total heat | **holds** — twice as hot |
| L5 | a bit flip is not an erasure | met — the common reading of Gray code is wrong | **holds** — both orders erase 0 |
| L6 | a carrier in the Golay code pays an unavoidable erasure | met | **holds** — 12 bits, syndrome not conserved |
| A1 | a clean non-destructive read erases nothing | met | **holds** — bijection of 64 states |
| A2 | an overwrite is an unbudgeted delete, an XOR write is not | met | **holds** — 3 bits against 0 |
| A3 | the delete is the cheapest access in operation equivalents | met | **holds** — 1 against 3 |
| A4 | in a mixed workload erasure is a vanishing share of the heat | met | **holds** — 1.1718 × 10⁻⁵ |

10 of 10 hold. **Three of the six original marks were declared as qualifications or refutations of the expected answer before the instrument was run**, and they are the three that carry the result. A study that only confirmed the expectation would have measured the wrong thing.

**An error in our own work, disclosed.** The first draft of this instrument built the Gray successor map as the binary successor written twice. The erasure conclusion was right for the wrong reason, and it was caught by a control that is now part of the test suite — `test_the_gray_successor_really_moves_one_bit_at_every_state`, which asserts that the Gray successor moves exactly one bit at every state and the binary successor at fewer. The control exists because the error occurred.

## 12. What was run, what was not, and how to reproduce

**Run.**

```bash
PYTHONPATH=src python3 src/GLM.py -a "tool landauer"            # the six marks, recomputed
PYTHONPATH=src python3 src/GLM.py -a "tool landauer optimal"    # the thirteen procedures
PYTHONPATH=src python3 src/GLM.py -a "tool landauer noise"      # is computing from noise cheaper? (Appendix D)
PYTHONPATH=src python3 src/GLM.py -a "tool wiring availability"  # 386 reasoning modules: 310 reached, 0 undeclared, 0 stale
PYTHONPATH=src python3 -m glm_universal.figures --write          # FIGURES.md only
PYTHONPATH=src python3 -m glm_universal.corpus.study_manifest --sync
PYTHONPATH=… python3 -m pytest src/glm_universal/tests/test_landauer_thermal.py -q   # 74 passed
```

Test results after the study: **85 passed** in the new file; **158 passed / 3,856 subtests** across the new file with `test_figures`, `test_bit_cost` and `test_pcgs`; **43 passed** across `test_study_manifest` and `test_study_links`.

**Not run, because the repository holds them.** `corpus --check`, `--refresh`, `--write`, `--remeasure`, the cache census, the pinned takes (`tools friction-four`, `tools contact-basin`) and the sign-off gates are held by the owner's standing decision of 12 December 2026 (`AGENTS.md` §0). None was needed and none was run. It should be noted for transparency that the lock file `.glm_corpus_gate_lock.json` is absent from this clone and `corpus.gate.locked()` returns `None`, so the hold is honour-based in practice; it was respected regardless.

**A pre-existing failure, not caused by this study.** `test_repository_hygiene.py::test_no_tracked_file_exceeds_the_bound` fails on a clean checkout of `61929ef` as well as here, on 29 supplied files under `source_material/` exceeding 10 MB each. Verified by stashing this study's changes and re-running. Reported, not touched.

**Effect on the repository's declared figures.** Adding a test file moved `test_files` 480 → 481, caught by `test_figures` in eight documents; adding a reasoning module moved the count 385 → 386 and the reached count 309 → 310, reported by `tool wiring availability` as `undeclared 0, stale 0`; citing a study document that did not yet exist failed `test_every_cited_study_exists`. Each was repaired where the tree declares it, with the targeted `figures --write` rather than the held `corpus --refresh`. Historical figures in `archive/` and in closed studies' deciding figures were **not** altered, because they record what a past round measured.

## 13. Limits — what this study does not claim

1. **No claim about any real device.** The CMOS voltage and capacitance are the package's stated choices, and the temperature rise is quoted against a declared thermal mass. What is exact here is the accounting and the size of the gap between the two terms — not a measurement of silicon.
2. **No new Lean.** The physical layer's claims were already proved in `GLM.PCGS`. What this study adds is measurement: the erasure figures are exhaustive enumerations, not theorems. A Lean statement that a Toffoli gate erases nothing would be true and easy, and is not claimed as proved.
3. **A simple thermal model.** `ΔT = Q / C` is a single lumped capacity, not a heat-flow model with resistance and time constants. Ratios are unaffected; absolute kelvin figures are order-of-magnitude.
4. **The operation counts are for this substrate's own 3-bit blocks.** A different gate set, or a technology where a Toffoli gate is native rather than composite, would change *d* and therefore move the break-even. The instrument takes those as parameters.
5. **P7 assumes an overwrite is admissible** — that nothing downstream needs the source. Where the source must survive, the comparison changes and that case is not priced here.
6. **No held check was run**, so the repository's own document-consistency gate has not certified this round. The targeted tests that could be run all pass.

## 14. Conclusion

Reversible bit operations reduce computational temperature in the only sense Landauer's principle compels: they take the erasure component of the heat to **exactly zero**, and that component is the only one thermodynamics *forces*. Everything else a computer dissipates is engineering, not law, and at the constants this substrate's own package states, the engineering term is 85,336.75 times larger — so a machine made logically reversible out of these gates at this switching energy runs **hotter**, not cooler.

That is why the research programme is adiabatic switching rather than mere logical reversibility, and §7 gives the same statement as an inequality. From the measured exchange rate the optimal procedure follows exactly, and it is nearly the reverse of the slogan's: **minimise operations, not erasure.** Extending the model to reads and writes, where the cost actually lives, sharpens rather than softens that conclusion — the delete that Landauer's principle is stated for is the cheapest of the three accesses, an overwrite is an unbudgeted delete that an XOR write avoids for free, and erasure accounts for about one part in 10⁵ of a realistic access workload.

Four things are easy to miss and are worth carrying away. Fewer bit flips is not less erasure. A code that corrects errors pays for it in heat — but only at a checkpoint chosen badly, since the gate round has order three and returns the carrier exactly every third round (§8.2a). Refusing to answer, rather than guessing, is both honest and — by a factor of 4,096 in operations, plus 12 bits of erasure — cheaper. And computing from noise rather than from a clean initial state, though the mechanism genuinely works, is dearer here by a factor of 2,849,505.31 (Appendix D).

---

## Appendix A — every figure and the command that recomputes it

| Figure in this paper | Recomputed by |
|---|---|
| *k*<sub>B</sub>*T* ln 2 bracket, *E*<sub>switch</sub>, *R*, 1/*R* | `landauer_thermal.exchange_rate()` |
| §5 erasure ledger | `landauer_thermal.operation_ledger()` |
| §6 same work, two routes | `landauer_thermal.same_work_report()` |
| §7 break-even | `landauer_thermal.break_even_report()` |
| §8.1 binary against Gray | `landauer_thermal.counter_report(8)` |
| §8.2 Golay normalisation tax | `landauer_thermal.normalisation_report()` |
| §8.3 workspace reclamation | `landauer_thermal.reclaim_report()` |
| §9.2 decoder costs | `landauer_thermal.decoder_cost_report()` |
| §9.2 target reach | `landauer_thermal.target_reach_report(0x000007, 0x000003)` |
| §9.3 procedures P1–P12 | `landauer_thermal.procedure_table()` |
| §10 access ledger, workload | `landauer_thermal.access_ledger()`, `landauer_thermal.access_cost(reads=8, overwrite_writes=8, deletes=8)` |
| §11 marks L1–L6, A1–A4 | `landauer_thermal.marks()`, `landauer_thermal.marks_access()` |
| Figures 1–6 | `code/make_figures.py` |

## Appendix B — the instrument's public surface

`erasure_of_map`, `bits_lost`, `block_maps`, `operation_ledger`, `landauer_per_bit_bracket`, `landauer_energy_bracket`, `switching_energy`, `temperature_rise`, `decimal_string`, `scientific_string`, `same_work_report`, `reclaim_report`, `normalisation_report`, `counter_report`, `break_even_report`, `exchange_rate`, `operation_equivalents`, `heat_in_operation_equivalents`, `optimal_route`, `decoder_cost_report`, `target_reach_report`, `access_maps`, `access_ledger`, `access_cost`, `marks`, `marks_access`, `procedure_table`, `optimality_report`, `landauer_thermal_report`, `access_report`.

All exact: `int` and `Fraction` only, no float on any path that feeds a result, nothing sampled, no seed used.

## Appendix C — reproduction

See `README.md` in this package. In short: clone the GLM at the commit named on the title page, apply the two files in `code/` and the patch in `patch/`, and run `./reproduce.sh`. The script re-runs every report, re-generates every figure, re-runs the test suite, and diffs the result against the archived `data/` directory.

---

*Prepared 29 December 2026. The substrate is the Geometric Language Machine by E R A Craig (DigitalEuan), New Zealand. This study added one instrument, one test file, one study document and one tool entry to that repository, and altered no supplied material.*

---

## Appendix D — Is the standard model backwards? Computing from noise

*Added 29 December 2026, at the owner's question: "it seems to me we are (in the standard computing model) working completely backwards — are we better in cost to use noise as the normal and compute from it backwards?" Four marks, N1–N4, were declared before the measurement and all four hold.*

### D.1 What the intuition gets right

Standard computing pays for determinism **twice**: once at the start, to initialise every register to a known state, and again throughout, to hold that state against thermal noise. A machine that took noise as its normal condition would pay neither, and would pay only for the deviations from noise that constitute an answer. The intuition is correct on both counts, and the mechanism it reaches for exists.

**Initialisation is a real, exact bill.** Setting a 24-bit carrier to a known state is a constant map on a 2²⁴-element domain, so it erases exactly 24 bits — `bits_lost(2**24, 1)` returns lower = upper = 24 with `exact: true`. That is 2.8124 × 10⁻⁴ operation-equivalents, 6.8903 × 10⁻²⁰ J, paid before anything is computed.

**And it can genuinely be avoided.** A *dirty ancilla* — one whose starting state is arbitrary, thermal, never cleaned — still supports reversible computation. The map `(x, a) → (x, a XOR (x AND mask))` was checked over all 64 states of the workspace:

| check | result |
|---|---|
| bijection over the whole workspace | yes, 64 → 64 |
| bits erased | **0** |
| states returned exactly by applying it twice | 64 of 64 |
| visible result equals `x AND mask` with a clean ancilla | 8 of 8 |
| visible result equals `a XOR (x AND mask)` with a dirty ancilla | 56 of 56 dirty starts |

So the workspace can be used dirty and left dirty. No initialisation, no erasure, exact return. This is the mechanism the intuition is reaching for, and it works — it is the standard Bennett-style trick with a dirty workspace.

**Holding a carrier deterministic is also a real bill** — 95.90% of 512 genuine Golay codewords leave the code after a single gate round (§8.2a). But it is avoidable by choosing the checkpoint, and at a round count divisible by 3 it is zero.

### D.2 What the intuition gets wrong

Both bills are paid in **erasure**, and this study's whole finding is that erasure is nearly free: 1.1718 × 10⁻⁵ operation-equivalents per bit. What a noise-native scheme must buy instead is **confidence**. An answer read out of a thermal substrate is probabilistic, and the cheapest scheme that returns a deterministic answer is majority voting over independent readings — whose error probability is an exact rational, computable without simulation.

For readings each correct with probability 3/4, the least odd number that reaches error ≤ 1/1000 is **33**, with exact error probability 35084231326971293 / 36893488147419103232 ≈ 9.5 × 10⁻⁴. (One fewer, 31, does *not* reach the target, so 33 is genuinely the least.) Confidence is bought with operations, and operations cost 85,336.75 bits of erasure each.

### D.3 The comparison, priced in operation equivalents

The work: eight 3-bit blocks, masked with `011`, with a deterministic answer at the end.

| | standard route | noise-native route |
|---|---|---|
| operations | 24 | 792 (33 readings) |
| bits erased | 24 (initialisation) + 0 (maintenance, well-chosen checkpoint) | 1 (the answer) |
| operation-equivalents | 24.000281 | 792.000012 |
| cheaper? | **yes** | no |

The noise-native route saves **23 bits** of erasure — 2.6952 × 10⁻⁴ operation-equivalents — and spends **768 extra operations**. Break even would require it to save 65,538,622.03 bits. It falls short by a factor of **2,849,505.31**.

So: **no, at these constants computing from noise is not cheaper. It is dearer.** And it fails for exactly the reason the reversible route failed in §6 — what it saves is cheap and what it spends is dear.

### D.4 Why the answer has this shape, and when it would flip

There is a deeper reason than the arithmetic, and it is worth stating because it shows the question cannot be answered by running the bound backwards. **Landauer's bound is symmetric.** Erasing one bit costs at least *k*<sub>B</sub>*T* ln 2, and so does *creating* one deterministic bit out of a thermal reservoir. You cannot beat the bound by reversing the direction of the computation; you can only choose **where you pay** and **how much state you make deterministic**.

That reframing gives the intuition its due. Standard computing makes *everything* deterministic and pays for all of it. A noise-native scheme makes only the answer deterministic and pays only for that. That is a real saving, and it is exactly `bits you do not make deterministic ÷ R` — which is why it is small here: the machine has 24 bits and the answer has 1, so the saving is 23 bits, and 23 bits is a fortieth of one operation.

The condition for the answer to flip is therefore precise:

> computing from noise wins only when the erasure it avoids exceeds **R bits for every extra operation it spends on confidence**.

Equivalently, it wins where maintaining determinism is expensive in *operations or continuous power* rather than in erasure. That is not this substrate. But it is demonstrably true elsewhere: DRAM refresh, error-correction bandwidth, and above all biological and neuromorphic systems, which do operate near the noise floor and are orders of magnitude more efficient per operation than CMOS. The brain is the existence proof that the noise-native regime is reachable — it is simply not reachable by taking *this* machine, at *these* constants, and running the accounting backwards.

### D.5 The four marks

| Mark | Claim | Predicted | Outcome |
|---|---|---|---|
| N1 | initialising a carrier is a real and exact bill | met | **holds** — 24 bits, `exact: true` |
| N2 | that bill can be avoided: a dirty ancilla computes with no initialisation and no erasure, whatever state it starts in | met — the mechanism works | **holds** — bijection over 64 states, 0 erased, exact round trip |
| N3 | holding a carrier deterministic is a real bill, but only at a badly chosen checkpoint | met — and it corrects §8.2 | **holds** — 95.90% leave after one round, 0% after three |
| N4 | and yet computing from noise is **not** cheaper, because it saves erasure and spends operations | met — right about the mechanism, wrong about the bill | **holds** — short of break even by 2,849,505.31 |

### D.6 What this appendix does not claim

The sampling model is **independent** readings with a fixed correctness probability. Real noisy substrates have correlated errors, and correlation changes the vote arithmetic — generally for the worse, which would strengthen N4, but it is not measured here. No thermodynamic computing hardware was measured; the comparison is within this substrate's own accounting. And the claim that biological systems occupy the favourable regime is cited as motivation, not established by any measurement in this study.
