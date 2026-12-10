# Hiding in floats — an order question answered exactly, or refused by name

## Tier 0 — the coarse read

**Question.** The intake item `hiding_in_floats` carries seven supplied packages on what floating point hides. Its written gain is "answers with a stated bound and a named refusal": an exact comparison whose certificate is the precision it took, and an honest refusal where no answer is reached. Nothing of it was in the package. What does it give the machine, and can the machine be asked?

**Verdict.** It gives an order question answered exactly: which of two written reals is below the other, the precision at which they separated with both rationals as the certificate, and a refusal by name when the declared budget runs out first. That is now `tool compare`, and it holds all five declared marks: four witness pairs where a binary64 answers equal and the truth is not equal, 100 random rational pairs agreeing with Fraction, the refusal at a small budget and the decision at a larger one, the router and the refusal of a notation it does not read, and no float on the path.

**Deciding figure.** 4 of 4 witnesses answered with the rounded answer differing, 100 of 100 random pairs agreeing with Fraction, 1 refusal at a small budget and 1 decision at a larger one, 5 of 5 marks, and 12 tests.

**Recomputed by.** `glm_universal.reasoning.exact_compare.compare_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

**Code:** [`exact_compare.py`](../src/glm_universal/reasoning/exact_compare.py), reached as `tool compare`
**Supplied item:** `source_material/ToDo/hiding_in_floats` (byte as supplied)
**Created 10 December 2026.**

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
1/3 + 2^-60 is above 1/3: decided at 61 bits, with 1/3 + 2^-60 at
1152921504606846979/3458764513820540928 and 1/3 at 1/3, a slack of
1/2305843009213693952. A binary64 would answer equal.
```

```
10000000000000001 is above 10000000000000000: decided at 1 bits, with
10000000000000001 at 10000000000000001 and 10000000000000000 at
10000000000000000, a slack of 1/2. A binary64 would answer equal.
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

`compare_report()` takes 0.02 seconds:

| mark | declared | measured |
|---|---|---|
| **D1** | 4 of 4 right, rounded differing on each | 4 of 4 right, rounded "equal" on all four |
| **D2** | 100 of 100 agreeing, inside the budget | 100 of 100 agreeing, deepest decision at 9 bits |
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
* 12 tests pass in `tests/test_exact_compare.py`.

## 6. What it gives the machine

* **Gives:** an order question answered exactly, with the precision it took as
  the certificate, and a refusal by name where the declared budget runs out
  first; beside it, the 53-bit rounded answer as the control that shows what a
  float would have said.
* **Reaches:** `tool compare <a>, <b>` on the answering path, through
  `reasoning/exact_compare`, over the processes `reasoning/exact_real` already
  holds.
* **Shows:** the five marks of §4 and the 12 tests.
* **Does not give:** a bound that shrinks to zero for a named constant, which
  the item's `Process-Based Exact Arithmetic` part offers and which this round
  did not take; the item's ten cross-domain witnesses as a report subject; and
  the decision lattice of `pirg_lattice` as a comparison under the query kinds
  that already ask whether one quantity is below another. Those stay open, and
  the item's record says so.
* **Open:** Lean, as everywhere here.

## 7. Re-running it

```bash
PYTHONPATH=src python3 -c "from glm_universal.reasoning import exact_compare as ec; import json; print(json.dumps(ec.compare_report(), indent=2, default=str))"
PYTHONPATH=src python3 -c "from glm_universal.runtime.toolbox import run_tool; print(run_tool('tool compare 1/3 + 2^-60, 1/3'))"
PYTHONPATH=src python3 src/GLM.py -q "is 1/3 + 2^-60 below 1/3"
```
