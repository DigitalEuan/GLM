# Hiding in floats — an order question answered exactly, or refused by name

## Tier 0 — the coarse read

**Question.** The intake item `hiding_in_floats` carries seven supplied packages on what floating point hides. Its written gain is "answers with a stated bound and a named refusal": an exact comparison whose certificate is the precision it took, and an honest refusal where no answer is reached. Nothing of it was in the package. What does it give the machine, and can the machine be asked?

**Verdict.** It gives an order question answered exactly: which of two written reals is below the other, the precision at which they separated with both rationals as the certificate, and a refusal by name when the declared budget runs out first. That is now `tool compare`, and it holds all five declared marks: four witness pairs where a binary64 answers equal and the truth is not equal, 100 random rational pairs agreeing with Fraction, the refusal at a small budget and the decision at a larger one, the router and the refusal of a notation it does not read, and no float on the path. Its follow-up from the supplied `Process-Based Exact Arithmetic` folder is carried too: `tool recognize` lifts a decimal to a small quadratic surd by pure-integer LLL, and `tool measurement` compares a non-refinable approximate-input floor with a written real; both hold all six marks M1-M6 of §9.

**Deciding figure.** 4 of 4 witnesses answered with the rounded answer differing, 100 of 100 random pairs agreeing with Fraction, 1 refusal at a small budget and 1 decision at a larger one, 5 of 5 D marks and 6 of 6 M marks, 14 tests of `test_exact_compare.py`, 13 of `test_exact_surd.py` and 18 of `test_exact_input.py` (45 tests).

**Recomputed by.** `glm_universal.reasoning.exact_compare.compare_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

**Code:** [`exact_compare.py`](../src/glm_universal/reasoning/exact_compare.py), reached as `tool compare`; [`exact_input.py`](../src/glm_universal/reasoning/exact_input.py), reached as `tool recognize` and `tool measurement`
**Supplied item:** `source_material/done/hiding_in_floats` (byte as supplied)
**Created 10 December 2026.**
**Last altered 25 December 2026** (repository check: the tier-0 recomputed name is one resolvable function).
**Last altered 17 December 2026** (Phase 323: the item is absorbed and filed in
`source_material/done/hiding_in_floats`; D1-D5 are stated met beside the other
marks, so all 23 of 23 declared marks D1-D5, M1-M6, X1-X6 and C1-C6 hold).
**Last altered 16 December 2026** (Phase 311 measured §9's LLL decimal
recognizer and approximate-input floor: 6 of 6 marks, 18 tests, `tool
recognize` and `tool measurement`; Phase 297 measured the `Process-Based
Exact Arithmetic` folder in §8 and carried its canonical multi-radical
equality as `reasoning/exact_surd.py`, reached by `tool compare`; Phase 221
replaced the `random` null model with `integrity.stream_words`; Phase 222
re-took the reading in §4, which is no longer timed).

---

## 1. What was already taken, and what was not

The 10 December triage read the item and wrote its gain. Three of its parts
reproduce as ledger results: `model_sketch` (5 of 5 marks), `pirg_lattice`
(26 of 26 groups) and the eight atlas scripts. None of them was on the
answering path, so the machine could not be asked anything the item is about.

The item's own witness is the point of the name: a float answers a question
about order, and answers it wrongly. `1/3 + 2^-60` against `1/3` is the
smallest such case. A binary64 holds both as the same value, so it answers
"equal"; the truth is that the first is above the second.

A written real is a notation the module reads: a fraction, an integer, a
decimal, pi, e, phi, sqrt(...) or an arithmetic combination of those.  Two
written reals are the two sides of the order question.

Two of the item's parts are left alone on the owner's instruction: `elf` and
the `sqloop` / `square_packing` pair are active projects elsewhere.

## 2. The bar, declared before any measurement

Five marks. The study fails as a whole if any mark fails.

| mark | what it claims |
|---|---|
| **D1** | The four witness pairs are answered correctly, and the 53-bit rounded answer differs from the exact one on each. |
| **D2** | 100 random rational pairs agree with `Fraction`'s own order, each decided inside the declared budget. |
| **D3** | The refusal is real: a rational within `2**-40` of pi is undecided at budget 40 and decided at budget 96, and pi against pi is undecided at 96. |
| **D4** | The router answers the witness pair, and a notation the module does not read is refused with the notations it does. |
| **D5** | No float on the path: the module holds no float literal and no `float()` call. |

Declared before the run: the budget is 96 bits and is declared, not
discovered; the rounded answer is a control, not a result; and the 53-bit
rounding is done in exact rational arithmetic, so the control cannot itself be
the thing it measures.

## 3. What the machine answers

```
1/3 + 2^-60 is above 1/3: both sides are rationals known exactly
(1152921504606846979/3458764513820540928 and 1/3), so the order needs no
budget. A binary64 would answer equal.
```

```
0.1 + 0.2 is equal to 0.3: both sides are rationals known exactly (3/10 and
3/10), so the order needs no budget. A binary64 would answer equal.
```

A process against a rational does need the budget, and says how much it took:

```
sqrt(2) is below 1.4142135623730951: decided at 54 bits, with sqrt(2) at
12738103345051545/9007199254740992 and 1.4142135623730951 at
14142135623730951/10000000000000000, a slack of 1/18014398509481984. A
binary64 would answer equal.
```

The refusal, when the budget runs out first:

```
undecided at 40 bits: <pi to 40 bits> and pi are not separated within that
budget, so their order is not known -- not separated within 40 bits: the two
enclosures still overlap, so the order is not known at this budget -- raise it,
or accept that the two may be the same number.
```

And a notation it does not read:

```
refused: parse_real: 'banana' is not a notation this module reads; it
understands sqrt(<rational>), pi, e, phi, <integer>, <numerator>/<denominator>,
and any arithmetic combination of those, e.g. (1+sqrt(5))/2 or pi/4.
```

## 4. The measurement

`compare_report()` is not timed: it recomputes five marks and reports each one,
and no mark names a duration (a timing is a property of the machine, not of the
comparison):

| mark | declared | measured |
|---|---|---|
| **D1** | 4 of 4 right, rounded differing on each | 4 of 4 right, rounded "equal" on all four |
| **D2** | 100 of 100 agreeing, inside the budget | 100 of 100 agreeing, each at no budget because both sides are exact rationals (the pairs are drawn from `integrity.stream_words`, not from `random`) |
| **D3** | undecided at 40, the larger budget of 96 decides, undecided against itself | undecided / above / undecided |
| **D4** | the router answers, the unknown notation is refused | answered; refused with the notations named |
| **D5** | no float literal, no `float()` call | none |

All five hold; `holds` is true. D1, D2, D3, D4 and D5 met, so all 23 of 23 declared marks D1-D5, M1-M6, X1-X6 and C1-C6 hold.

## 5. Against the GLM

* `tool compare <a>, <b>` answers through `runtime.toolbox`, and
  `GLM.py -q "is 1/3 + 2^-60 below 1/3"` reaches it through the sentence
  router.
* The answer carries the order, the precision it took, both rationals and the
  slack, so the caller can check it without trusting it.
* A single side, an empty side and a notation the module does not read are each
  refused with the reason.
* 14 tests pass in `tests/test_exact_compare.py`.

## 6a. The repair: the tool was trapped by its own boundary

On 10 December the owner asked whether the machine could be trapped by mantissa
or rounding artefacts. The question found one artefact in this tool, of the
same kind the item is about, in the tool's own design: for `0.1 + 0.2` against
`0.3` it answered **undecided at 96 bits**. Both sides are the rational `3/10`
and the order is a fact, so that answer was a boundary artefact of the rule
this module was written on ("`0` means undecided at this precision").

The repair: where both sides are rationals known exactly, the order is decided
directly and the certificate is the two rationals themselves. The process case
(`sqrt(2)` against its printed 17-digit decimal) still spends the budget, and
that is right -- there the number is not held, only a converging process.

`compare_report()` still holds its five marks after the repair: D2's deepest
decision falls from 9 bits to none, because every random pair is now an exact
rational pair.

## 6. What it gives the machine

* **Gives:** an order question answered exactly, with the precision it took as
  the certificate, and a refusal by name where the declared budget runs out
  first; beside it, the 53-bit rounded answer as the control that shows what a
  float would have said.
* **Reaches:** `tool compare <a>, <b>` on the answering path, through
  `reasoning/exact_compare`, over the processes `reasoning/exact_real` already
  holds.
* **Shows:** the five marks of §4, the 14 tests of `test_exact_compare.py` and the 11 tests and five checks of §8.
* **Does not give:** a bound that shrinks to zero as a question of its own. The
  bound is already in the package -- `exact_real` returns a rational within
  `2**-k` for `pi`, `e`, `phi`, `sqrt` and any root, and `EXACT_ARITHMETIC_STUDY`
  measured it -- but no tool answers "pi to k bits, with its bound" yet
  (though `tool bound` does answer it, as `EXACT_BOUND_STUDY` records). The
  item's `Process-Based Exact Arithmetic` folder is measured in §8: its exact
  canonical equality is carried by `exact_surd`, and its LLL recognizer of a
  quadratic surd from a decimal and its approximate-input floor are carried
  as `tool recognize` and `tool measurement` in §9, 6 of 6 marks.
* **Does not give:** the item's ten cross-domain witnesses as a report subject
  (they are carried as `tool atlas`, §10), and the decision lattice of
  `pirg_lattice` as a second report subject (it is carried as the capped
  comparison lane of `tool compare`, §11). Those two report subjects stay
  open; the computations are reached as tools, and the item's record says so.
* **Open:** Lean, as everywhere here.

## 7. Re-running it

```bash
PYTHONPATH=src python3 -c "from glm_universal.reasoning import exact_compare as ec; import json; print(json.dumps(ec.compare_report(), indent=2, default=str))"
PYTHONPATH=src python3 -c "from glm_universal.runtime.toolbox import run_tool; print(run_tool('tool compare 1/3 + 2^-60, 1/3'))"
PYTHONPATH=src python3 src/GLM.py -q "is 1/3 + 2^-60 below 1/3"
```

## 8. The `Process-Based Exact Arithmetic` folder, measured

Phase 297 read the folder's seven Python scripts and ran its own suites in
place from `scripts/`. The three phase suites print their verification lines
(`PHASE1_L0_L3_VERIFIED=True`, `PHASE2_L4_L5_VERIFIED=True`,
`PHASE3_L6_L8_VERIFIED=True`) and `epistemic_bench.py` prints six comparisons:
its exact track gives five `EQUAL` and one `UNDETERMINED` (the approximate
input `[1.41, 1.42]` against `sqrt(2)`), while its float track prints the
rounded control beside each one, failing on `(sqrt(8))^2 == 8`.

The capability the tree did not hold is exact equality of written surds.
Before this round `compare_notation` returned `undecided` on the item's
controls `(sqrt(8))^2` against `8`, `sqrt(3 + 2*sqrt(2))` against
`1 + sqrt(2)` and `1 + sqrt(2) + sqrt(3)` against itself. The new module
`src/glm_universal/reasoning/exact_surd.py` carries the item's canonical
multi-radical algebra: rational sums of square roots of distinct square-free
integers, prime-conjugate division, rational-square denesting, and equality by
Besicovitch linear independence. `exact_compare.compare_notation` tries that
algebra whenever a side contains `sqrt` and keeps its existing process
comparison for everything outside it; `tool compare` reports the canonical
forms at 0 bits.

The five checks of this section, declared and measured 15 December 2026:

| check | says | result |
|---|---|---|
| 1 | the item's three phase suites run in place and each prints its `VERIFIED=True` line. | met |
| 2 | `epistemic_bench.py` prints six comparisons: the exact track gives five `EQUAL` and one `UNDETERMINED`; the float control prints beside them and fails on `(sqrt(8))^2 == 8`. | met |
| 3 | before this round `compare_notation` returned `undecided` on `(sqrt(8))^2` against `8`, `sqrt(3 + 2*sqrt(2))` against `1 + sqrt(2)` and `1 + sqrt(2) + sqrt(3)` against itself. | met |
| 4 | after `exact_surd`, those controls and `sqrt(9/4)` against `3/2`, the quadratic and multi-radical inverse controls, the Ramanujan denesting and `(sqrt(3) - 1)^2` against `4 - 2*sqrt(3)` all answer `equal` at 0 bits; `tool compare sqrt(8)*sqrt(8), 8` reports equal; `pi` against itself and the non-denestable `sqrt(2 + sqrt(2))` against itself stay `undecided`. | met |
| 5 | `test_exact_surd.py` adds 11 tests, all passing, and `exact_surd.py` has no float literal or `float()` call. | met |

All five checks hold, and the five D marks of §2 stand. The folder's remaining
part is its pure-integer LLL recognizer `recognize_quad_surd` (a small
quadratic surd recovered from a decimal within a tolerance) and its
non-refinable approximate-input floor; §9 declares and measures both, carries
them as `reasoning/exact_input.py` and exposes them as `tool recognize` and
`tool measurement`. The study now holds 45 tests: 14 in `test_exact_compare.py`,
13 in `test_exact_surd.py` and 18 in `test_exact_input.py`.

### The four `study4_*` packing scripts, measured

Phase 297 also ran the four `study4_*` scripts of `model_sketch/`, the folder
the register below used to mark `named`. Three of them import
`study4_square_packing_engine`, `study4_packing_application` and
`study4_autonomous_relaxer`, which the item supplies only as Word files in
`elf/Study 4_ Discrete-Tick Reachability & The Computable Wall/`. The round
read those three Word files into `/tmp/study4_run`, outside the tree, and ran
each script there; the supplied files stay byte as supplied. All four exit 0.
What each one printed:

| script | what it printed | verdict |
|---|---|---|
| `study4_exact_lp_engine.py` | `NASH_EXACT_VALUE=0`, `NASH_EXACT_PROBS=[1/6, 1/2, 1/3]`, `LP_PACKING_N5_ALPHA=1`, `LP_PACKING_N10_ALPHA=1`, `EXACT_LP_ENGINE_VERIFIED=True` | works: the exact two-phase simplex with Bland's rule solves the asymmetric zero-sum game exactly and drives the coupled packing step to `alpha = 1` on both grids |
| `study4_rect_patch_chain.py` | the 27-square two-patch chain at `L = 5 + sqrt(2)` has `viol=0`; the bisection gives `L <= 6355063/1048576` (about 6.06066036) with `Phi == 0` | works: an exact `Q(sqrt(2))` construction with no overlap, and an exact rational upper bound from the bisection |
| `study4_active_cluster_relaxer.py` | `viol=3 -> 2`, `phi` about 1.822803 -> 1.413574 | partial: the relaxer lowers the violation and does not clear it |
| `study4_alpha_homotopy_packing.py` | `alpha` stops at `113/128`, `87/128` and `119/128` on the three grids | does not reach its claim: the homotopy never gets `alpha` to 1 |

The two that work are the parts worth carrying. The exact simplex is a
capability the tree did not hold: every linear problem the tree solved before
this round was a comparison, a bound or the phase-one feasibility check of
`info_inequality`, not an optimizing linear program over `Fraction`. It is now
carried as `reasoning/exact_simplex.py` and `tool simplex`, with its own study
[`EXACT_SIMPLEX_STUDY.md`](EXACT_SIMPLEX_STUDY.md) (8 of 8 marks: four declared
programs certified by brute-force vertex enumeration, Beale's cycling program
at 1, the zero-sum game at value 0, and the coupled packing step at alpha 1 on
both grids with its final coordinates answered exactly; 21 tests). The patch chain adds nothing the tree lacks, because `exact_surd`
already holds `Q(sqrt(2))` and the tree's placement code already builds these
grids.

The two that do not work are still useful. The homotopy's stall at `113/128`
and `119/128` is the number the LP engine's own docstring says it closes, and
this run reaches those two values independently, so the two scripts agree on
where the homotopy stops. The relaxer's `3 -> 2` says its monotonic line
search lowers the potential without clearing it.

One weakness to name: the engine's `MR.sign()` is exact only when the value
holds at most `sqrt(2)`. For more radicals it brackets and answers `-1` when
the bracket straddles zero, so it can report a wrong sign. The tree does not
copy that: `exact_surd` decides equality exactly and `exact_real` refuses by
name when its budget cannot separate two values.

## 9. The folder's follow-up: the decimal recognizer and the measurement floor

Declared 16 December 2026 (Phase 311), before the module or the tool was
written. The follow-up named at the end of §8 has two parts: the supplied
pure-integer LLL recognizer `recognize_quad_surd` (a small quadratic surd
recovered from a decimal within a declared tolerance) and the non-refinable
approximate-input floor `ApproxInputProc` (a bounded measurement compared
with an exact value, undecided while the floor overlaps the target). Both are
carried in `reasoning/exact_input.py` and exposed as `tool recognize` and
`tool measurement` only if the marks below hold.

| mark | what it claims |
|---|---|
| **M1** | The LLL recognizer lifts the declared decimal controls: `2.414213562373095` within `1/1000000000000` to `1 + sqrt(2)`, `3.23606797749979` within `1/1000000000000` to `1 + sqrt(5)`, `1.414213562373095` to `sqrt(2)`, `1.7320508075688772` to `sqrt(3)`, `2.23606797749979` to `sqrt(5)`, `0.5857864376269049` to `2 - sqrt(2)` and `3.4641016151377544` to `2*sqrt(3)`, all at the same tolerance `1/1000000000000`. For each one the candidate is a quadratic surd with a non-zero radical coefficient and the exact interval `[q - eps, q + eps]` contains it. |
| **M2** | The undetermined controls stay honest: `2.41` within `1/10`, `1.5` and `0.3333333333333333` within `1/1000000000000`, and the two-radical decimal `3.1462643699419726` within `1/1000000000000` each return `undetermined` with no candidate and a reason naming the tolerance. |
| **M3** | Refusals are by name: a non-positive tolerance, a tolerance below the declared lattice floor `1/1000000000000000000000`, a non-rational approximation and a non-rational tolerance each raise `ExactInputError` naming the failing quantity; measurement bounds with `lo > hi` raise `ExactInputError`, and an unread target text raises `ValueError`. |
| **M4** | The approximate-input floor answers its declared controls: `[1.41, 1.42]` against `sqrt(2)` is `undecided` with reason `approximate_floor_overlaps_target`, width `1/100` and its provenance kept, and stays the same verdict at budgets 16 and 96; `[1.40, 1.41]` is `below` `sqrt(2)` with a separation certificate; `[1.42, 1.43]` is `above`; a point floor `[3/2, 3/2]` against `3/2` is `equal`; and a target on a non-zero floor's endpoint is `undecided` and overlaps. |
| **M5** | The tools and routes answer: `tool recognize 2.414213562373095 within 1/1000000000000` returns `1 + sqrt(2)`, `tool recognize 2.41 within 1/10` returns `undetermined`, and an unread notation is refused; `tool measurement 1.41, 1.42 against sqrt(2)` returns `undecided`, the `1.40, 1.41` and `1.42, 1.43` floors return `below` and `above`, and malformed bounds or a reversed interval are refused; the three declared English routes reach the tools. |
| **M6** | No float on the path: the module holds no float literal, no `float()` call and no integer division that makes a float. |

The study fails as a whole if any mark fails. The LLL scale `10**18`,
maximum denominator `1000` and candidate radicands `(2, 3, 5, 6, 7)` are the
supplied item's declared values, kept as single constants; no timing is a
mark.

Measured 16 December 2026 by `exact_input.input_report()`; no mark names a
duration:

| mark | says | result |
|---|---|---|
| **M1** | seven declared positive decimal controls lift to their exact quadratic surds, each inside its tolerance interval | met: `1 + sqrt(2)`, `1 + sqrt(5)`, `sqrt(2)`, `sqrt(3)`, `sqrt(5)`, `2 - sqrt(2)` and `2*sqrt(3)`; every candidate matched and lay in `[q - eps, q + eps]` |
| **M2** | four declared undetermined controls stay undetermined with no candidate | met: `2.41` at `1/10`, `1.5` and `1/3`'s decimal at `1/1000000000000`, and the two-radical decimal; each returned `undetermined` with `no_small_surd_within_<eps>` |
| **M3** | seven malformed cases are refused by name | met: zero and negative tolerance, tolerance below the lattice floor, non-rational approximation and tolerance, reversed bounds, unread target; each message named the fault |
| **M4** | the floor controls answer as declared | met: overlap undecided with reason `approximate_floor_overlaps_target`, width `1/100`, provenance kept and same verdict at budgets 16 and 96; below and above separated with certificates; point floor equal; endpoint overlapping |
| **M5** | the tools and three English routes answer and refuse as declared | met: `tool recognize` answered `1 + sqrt(2)`, returned `undetermined` on `2.41`, and refused an unread notation; `tool measurement` answered overlap, below and above and refused malformed and reversed bounds; all three routes reached the tools |
| **M6** | no float literal, `float()` call or certain float division on the path | met: no float sites and no certain float divisions in `reasoning/exact_input.py` |

All six hold; `holds` is true. `tests/test_exact_input.py` adds 18 tests, all
passing.

## 10. The ten cross-domain witnesses of the supplied atlas

Declared 17 December 2026 (Phase 314), before `reasoning/cross_domain_atlas.py`,
its tool entry or its tests were written. §8 named the folder
`atlas_of_exact-arithmetic_discoveries/` as unread. This section takes the ten
cross-domain witnesses of case studies 1 to 10 from the supplied scripts
`scripts/tct_01_gauss.py` and `scripts/tct_02_to_10_col3.py`, carries their
exact arithmetic in the package, and exposes a recomputed census as
`tool atlas` and the English route `read the cross-domain atlas`.

Why a tool and not a `report` subject: adding a report subject changes
`REPORT_SUBJECTS` and moves every pinned report answer, while the pinned takes
are held by the owner. A tool census adds the same on-demand computation with
no change to the report-subject list or any held answer. The ten witnesses are
the supplied item's own ten; case studies 11 to 14, the Lean files and the
stored output files stay named, not claimed.

| mark | what it claims |
|---|---|
| **X1** | The Gauss-map witness `F_31 / F_32 = 1346269 / 2178309` terminates in 30 steps by both an exact `Fraction` Gauss map and the integer Euclidean algorithm; both continued fractions equal `[1] * 29 + [2]`, the backward reconstruction equals the starting fraction, and the supplied small witnesses `3/4 -> [1, 3]` and `5/8 -> [1, 1, 1, 2]` agree. |
| **X2** | The Hilbert witness solves `H_12 x = 1` exactly with every coordinate `1`, and the closed-form integer inverse of `H_4` multiplies `H_4` to the exact identity. |
| **X3** | The Cassini witness gives `F_18 F_20 - F_19^2 = -1`, `F_39 F_41 - F_40^2 = 1` and `F_40 F_42 - F_41^2 = -1`; the D'Hondt witness gives an exact tie `Fraction(1, N) == Fraction(3, N) / 3` for every `N` from 1 to 1000. |
| **X4** | The ReLU pre-activation is exactly `-1/10^8 < 0`, the simplex reduced cost is exactly `1/10^9 > 0`, and the branching-process witness has `R0 = 100000000000000001/100000000000000000 > 1` and `surv = 6/1000000000000000003 > 0`. |
| **X5** | The PageRank witness solves its six-state system exactly, with all six coordinates summing to `1` and the third greater than the second; the `(3/5, 4/5)` rotation keeps the squared length exactly `1` for 100 steps; the audio witness gives `Fraction(440, 48000) * 1200 = 11`; and the currency triangle returns `1000000` to `1000000` exactly. |
| **X6** | `tool atlas` and the English route answer with all ten witnesses and 6 of 6 marks; a malformed argument is refused by name; and `reasoning/cross_domain_atlas.py` holds no float literal, no `float()` call and no certain float division. |

The study fails as a whole if any mark fails. All ten witnesses come from the
supplied scripts and are recomputed in exact `Fraction` arithmetic; no float
is constructed on the path.

Measured 17 December 2026 by `cross_domain_atlas.atlas_report()`:

| mark | result |
|---|---|
| **X1** | met: both paths give 30 steps and `[1] * 29 + [2]`, reconstruction returns `1346269/2178309`, and both small witnesses agree |
| **X2** | met: `H_12` gives twelve exact `1`s and `H_4 * H_4^-1` is the exact identity |
| **X3** | met: the three Cassini determinants are `-1`, `1`, `-1` and all 1000 D'Hondt ties hold |
| **X4** | met: `pre = -1/100000000 < 0`, `rc = 1/1000000000 > 0`, `R0 = 100000000000000001/100000000000000000 > 1` and `surv = 6/1000000000000000003 > 0` |
| **X5** | met: PageRank sums to 1 with `pi[2] > pi[1]`, the rotation keeps norm 1 through 100 steps, audio gives 11, and the currency triangle returns 1000000 |
| **X6** | met: `tool atlas` and the English route answer, a malformed argument is refused, and no float site or certain float division sits in `reasoning/cross_domain_atlas.py` |

All six hold; `holds` is true. `tests/test_cross_domain_atlas.py` adds 8
tests, all passing. No Lean file is owed: these are exact computations over
supplied data, not a finite theorem claim.

## 11. The capped comparison from `pirg_lattice`

Declared 17 December 2026 (Phase 315), before `reasoning/pirg_decide.py` and
the capped lane of `tool compare` were written. §6 names the remaining open
item of `hiding_in_floats`: the decision lattice of `pirg_lattice` as a
comparison under the query kinds that already ask whether one quantity is
below another. This section carries its `decide(x, boundary, N)` oracle as a
capped rational comparison, reachable as `tool compare capped <N> <a>, <b>`
and two English routes. Ordinary `tool compare` is unchanged. The capped lane
answers only for non-negative exact rational sides; it refuses a notation with
no rational value, and a negative value, by name.

Why a new module and not a change to `exact_compare`: the uncapped engine and
its five marks stay as they are, and the capped oracle has its own witness
and refusal contract. No report subject, report-subject list or held stored
measurement is touched.

| mark | what it claims |
|---|---|
| **C1** | The five supplied battery cases of `PIRG_LATTICE_STUDY.md` §3 come out exactly: `1/3 < 1/2` at cap 100 is `cert_event` with `[0/1, 1/3]`; `1/3 < 1/3 + 2^-60` at cap `2^30` is `cert_event` with `[0/1, 1/3]`; `1/3 < 1/3 - 2^-60` at cap `2^30` is `cert_not_event` with `[0/1, 1/3]`; `1000001/1000003 < 1/2` at cap 3 is `cert_not_event` with `[2/3, 1/1]`; and `9/20 < 2/5` at cap 3 is `inconclusive` with `[1/3, 1/2]`. |
| **C2** | The oracle is sound on a declared finite battery: over every pair from 16 declared non-negative rational values and 20 boundary values, and caps 1 to 20, every certified answer agrees with exact `Fraction` comparison, every bracket has `|cb - ad| = 1` and contains the value, and no wrong certificate is issued. |
| **C3** | The cap is the capability: `9/20` against `2/5` is `inconclusive` at cap 3 where exact comparison is above, and the same pair is certified `cert_not_event` at cap 20. |
| **C4** | The tool and routes answer: `tool compare capped 100 1/3, 1/2` returns `cert_event` with its witness; `tool compare capped 3 9/20, 2/5` returns `inconclusive` and its figures omit `exact_order`; a non-positive, non-integer or missing cap is refused by name, a negative value is refused by name, and a side that is not an exact rational (such as `pi`) is refused by name; the two English routes reach the tool. |
| **C5** | No float site, no `float()` call and no certain float division sits in `reasoning/pirg_decide.py`. |
| **C6** | The ordinary comparison is unchanged: `EXACT_COMPARE_STUDY` still holds its five D marks, `tool compare 1/3 + 2^-60, 1/3` still answers, and `is 1/3 below 1/2` still routes to `tool compare 1/3, 1/2`. |

The study fails as a whole if any mark fails. All arithmetic is exact
`Fraction` and `int`; no timing is a mark.

**Amendments before the final measurement.** The first draft of C2 put
negative values in the value grid, and the supplied `pirg_lattice` bracket
starts at `0/1` and does not bracket a negative value. The oracle is
faithful to the supplied source for non-negative values; this module
refuses a negative value by name rather than return a wrong boundary
answer, C2's grid is the 16 declared non-negative values, and C4 names the
negative-value refusal. C3's first draft said the exact comparison was
`below` for `9/20` against `2/5`; `9/20` is greater, so the wording is
`above`. After review, C4 also checks that the inconclusive tool result
omits `exact_order` from its figures, and the tool accepts only the exact
word `capped` as the lane selector.

Measured 17 December 2026 by `pirg_decide.capped_report()`:

| mark | result |
|---|---|
| **C1** | met: all five battery cases match their declared verdicts and brackets |
| **C2** | met: 6,400 grid decisions checked, 0 wrong certificates, 0 bad witnesses |
| **C3** | met: cap 3 inconclusive with exact order above; cap 20 `cert_not_event` with `[4/9, 9/20]` |
| **C4** | met: `tool compare capped` answers the event and the inconclusive case, omits `exact_order` from the inconclusive figures, refuses bad caps, a missing cap, `pi` and a negative value, and both English routes reach it |
| **C5** | met: no float site and no certain float division in `reasoning/pirg_decide.py` |
| **C6** | met: the ordinary comparison still holds 5 of 5 D marks, answers `1/3 + 2^-60` above `1/3` and keeps `is 1/3 below 1/2` on `tool compare` |

All six hold; `holds` is true. `tests/test_pirg_decide.py` adds 9 tests,
all passing. No Lean file is owed: this is an exact computation over
supplied data, not a finite theorem claim.

## The folders, one at a time


The register D23 asks for: one row per folder of the supplied item,
what it holds, and its verdict. `named` means the study names the
folder and does not read it; `unread` means the study does not name
it at all. Neither is a reading, and the census counts both.


| folder | what it holds | verdict |
|---|---|---|
| `Process-Based Exact Arithmetic/` | 15 files: 7 Python, 4 Lean | taken in §8 |
| `atlas_of_exact-arithmetic_discoveries/` | 27 files: 11 text, 9 Python, 6 Lean | named; case studies 1–10 taken in §10, 11–14 and Lean outputs named |
| `elf/` | 137 files: 74 Word, 35 Python, 17 spreadsheets, 8 CSV | named |
| `model_sketch/` | 10 files: 5 Python, 3 text, one Lean, one markdown | taken in §8 |
| `pirg_lattice/` | 19 files: 11 Python, 4 JSON | moved out (absorbed as the `pirg_lattice` item, filed in `done/pirg_lattice`) |
| `sqloop/` | 117 files: 64 JSON, 36 Python, 5 C++ | named |
| `square_packing/` | 4 files: 2 markdown, one Word, one HTML | no code |

*Last altered 17 December 2026 (Phase 323: the supplied item is absorbed and filed in `source_material/done/hiding_in_floats`, so its path follows the move; D1-D5 are stated met, so all 23 of 23 declared marks hold).*

*Last altered 17 December 2026 (Phase 322: the `pirg_lattice` folder row is `moved out`, because the item is absorbed and filed in `done/pirg_lattice`).*

*Last altered 17 December 2026 (Phase 315: §11 carries the capped comparison from `pirg_lattice` in `reasoning/pirg_decide.py` and `tool compare capped`; marks C1-C6 all hold, 9 tests pass, and the item's §6 open line is closed).*

*Last altered 17 December 2026 (Phase 314: §10 carries the ten cross-domain witnesses of the supplied atlas in `reasoning/cross_domain_atlas.py` and `tool atlas`; marks X1-X6 all hold, 8 tests pass, and the folder row is no longer unread).*
