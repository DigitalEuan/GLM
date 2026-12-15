# Hiding in floats — an order question answered exactly, or refused by name

## Tier 0 — the coarse read

**Question.** The intake item `hiding_in_floats` carries seven supplied packages on what floating point hides. Its written gain is "answers with a stated bound and a named refusal": an exact comparison whose certificate is the precision it took, and an honest refusal where no answer is reached. Nothing of it was in the package. What does it give the machine, and can the machine be asked?

**Verdict.** It gives an order question answered exactly: which of two written reals is below the other, the precision at which they separated with both rationals as the certificate, and a refusal by name when the declared budget runs out first. That is now `tool compare`, and it holds all five declared marks: four witness pairs where a binary64 answers equal and the truth is not equal, 100 random rational pairs agreeing with Fraction, the refusal at a small budget and the decision at a larger one, the router and the refusal of a notation it does not read, and no float on the path.

**Deciding figure.** 4 of 4 witnesses answered with the rounded answer differing, 100 of 100 random pairs agreeing with Fraction, 1 refusal at a small budget and 1 decision at a larger one, 5 of 5 marks, 14 tests of `test_exact_compare.py` and 13 of `test_exact_surd.py` (27 tests).

**Recomputed by.** `glm_universal.reasoning.exact_compare.compare_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

**Code:** [`exact_compare.py`](../src/glm_universal/reasoning/exact_compare.py), reached as `tool compare`
**Supplied item:** `source_material/ToDo/hiding_in_floats` (byte as supplied)
**Created 10 December 2026.**
**Last altered 15 December 2026** (Phase 297 measured the
`Process-Based Exact Arithmetic` folder in §8 and carried its canonical
multi-radical equality as `reasoning/exact_surd.py`, reached by `tool compare`;
Phase 221 replaced the `random` null model with `integrity.stream_words`;
Phase 222 re-took the reading in §4, which is no longer timed).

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

All five hold; `holds` is true.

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
  measured it -- but no tool answers "pi to k bits, with its bound" yet. The
  item's `Process-Based Exact Arithmetic` folder is measured in §8: its exact
  canonical equality is carried by `exact_surd`, while its LLL recognizer of a
  quadratic surd from a decimal and its approximate-input floor stay open.
* **Does not give:** the item's ten cross-domain witnesses as a report subject,
  and the decision lattice of `pirg_lattice` as a comparison under the query
  kinds that already ask whether one quantity is below another. Those stay
  open, and the item's record says so.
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

All five checks hold, and the five D marks of §2 stand; the study now holds 27 tests. The folder's part that
stays open is its pure-integer LLL recognizer `recognize_quad_surd` (a small
quadratic surd recovered from a decimal within a tolerance), with its
non-refinable approximate-input floor; no question reaches those yet, so they
are a declared follow-up rather than a half-wired tool.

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

## The folders, one at a time


The register D23 asks for: one row per folder of the supplied item,
what it holds, and its verdict. `named` means the study names the
folder and does not read it; `unread` means the study does not name
it at all. Neither is a reading, and the census counts both.


| folder | what it holds | verdict |
|---|---|---|
| `Process-Based Exact Arithmetic/` | 15 files: 7 Python, 4 Lean | taken in §8 |
| `atlas_of_exact-arithmetic_discoveries/` | 27 files: 11 text, 9 Python, 6 Lean | unread |
| `elf/` | 137 files: 74 Word, 35 Python, 17 spreadsheets, 8 CSV | named |
| `model_sketch/` | 10 files: 5 Python, 3 text, one Lean, one markdown | taken in §8 |
| `pirg_lattice/` | 19 files: 11 Python, 4 JSON | named |
| `sqloop/` | 117 files: 64 JSON, 36 Python, 5 C++ | named |
| `square_packing/` | 4 files: 2 markdown, one Word, one HTML | no code |

*Last altered 15 December 2026 (Phase 299: the exact simplex measured in §8 is carried as `reasoning/exact_simplex.py` and `tool simplex`, with its own study `EXACT_SIMPLEX_STUDY.md`; D23: the folder register -- every folder of the supplied item, with what it holds and its verdict; `Process-Based Exact Arithmetic/` and `model_sketch/` are taken in §8, the four `study4_*` packing scripts measured there).*
