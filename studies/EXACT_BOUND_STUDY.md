# The bound that shrinks — a named real to k bits, with the rational it sits within

## Tier 0 — the coarse read

**Question.** The intake item `hiding_in_floats` offers a bound that shrinks to zero: ask a quantity to a named precision and get a rational with a guarantee of how far it can be from the value, plus an honest refusal where no such bound exists. The process machinery was already in the package; no question reached it. What does it give the machine, and can the machine be asked?

**Verdict.** It gives a named real to k bits, with the rational it sits within and that bound stated as its certificate: `tool bound pi to 12 bits` answers with a rational within `1/4096`, the interval it names, and no float anywhere on the path. A rational the package holds exactly answers with a bound of zero, and a depth past the declared cap is refused by name. All five declared marks held: 20 of 20 checks of the bound against a deeper approximation, every bound exactly `2**-k`, the three refusals, the router through `GLM.py -q`, and no float literal or `float()` call.

**Deciding figure.** 20 of 20 bound checks on five constants at four depths, a worst gap of 0.952099 of the stated bound, every bound exactly `2**-k` at six depths, 3 of 3 refusals and 1 exact value with a bound of 0, 5 of 5 marks, and 15 tests.

**Recomputed by.** `glm_universal.reasoning.exact_bound.bound_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

**Code:** [`exact_bound.py`](../src/glm_universal/reasoning/exact_bound.py), reached as `tool bound`
**Supplied item:** `source_material/done/hiding_in_floats` (byte as supplied)
**Created 10 December 2026.**
**Last altered 17 December 2026** (Phase 323: the supplied item is absorbed and filed in `source_material/done/hiding_in_floats`, so its path follows the move).

---

## 1. What was already taken, and what was not

`reasoning/exact_real` holds every process the package knows: `pi`, `e`, `phi`,
`sqrt` and any root, each promising `at(k)` within `2**-k`. `EXACT_ARITHMETIC_STUDY`
measured that promise on its own battery. What was missing was the question:
nothing on the answering path said "give me this value to k bits and tell me
the bound". A promise no question can ask is not a faculty.

The same folder holds an alias named "Process-Based Geometric Arithmetic
(Study 2)" that points at `Desktop/hiding_in_floats/…` on the machine it was
made on, so it is a dead pointer here. The study it stands for is
`exact_arithmetic_study`, which the tree already carries.

## 2. The bar, declared before any measurement

Five marks. The study fails as a whole if any mark fails.

| mark | what it claims |
|---|---|
| **B1** | On five constants at four depths, the reported rational is within the stated bound of a deeper approximation of the same process, 20 checks anywhere. |
| **B2** | Every reported bound is exactly `2**-bits` at six depths, so the bound shrinks with the bits asked for at any depth it is asked. |
| **B3** | A depth past the cap, a negative depth and a notation the module does not read are refused by name; a rational the package holds exactly is answered with a bound of zero. |
| **B4** | The router answers through `GLM.py -q` with the bound in the text, and refuses a depth past the cap naming the cap. |
| **B5** | No float on the path: no float literal and no `float()` call. |

Declared before the run: the bound is the module's contract (`at(k)` within
`2**-k`), not a measurement of the gap, and no float is built anywhere on the
path, the decimal included; the deeper approximation used to check
it is 64 bits deeper and belongs to the same process; and the cap of 4096 bits
is declared, not discovered.

## 3. What the machine answers

```
pi to 12 bits: the rational 35195972/11203125 (3.141620931659...) is within
1/4096 (2**-12) of pi, so the value lies in [144151498187/45888000000,
144173904437/45888000000]. The bound is the module's own contract, not a
measurement: deeper bits give a smaller bound. A binary64 cannot answer past
53 bits of precision.
```

```
sqrt(2) to 40 bits: the rational 1554944255987/1099511627776
(1.4142135623724243487231433391571044921875...) is within 1/1099511627776
(2**-40) of sqrt(2), ...
```

A value the package holds exactly:

```
3/10 to 16 bits: the rational 3/10 is the value itself, so its bound is 0 --
nothing was approximated. A binary64 cannot hold it at all.
```

And a depth past the cap:

```
refused: bound_notation: 5000 bits is past the declared cap of 4096; a deeper
question is asked in several steps, not one
```

## 4. The measurement

`bound_report()` takes 0.01 seconds:

| mark | declared | measured |
|---|---|---|
| **B1** | 20 of 20 within the bound | 20 of 20; the worst gap is 0.952099 of the stated bound |
| **B2** | every bound exactly `2**-bits` | `1/256`, `1/65536`, `1/16777216`, `1/4294967296`, `1/18446744073709551616`, `1/340282366920938463463374607431768211456` at 8, 16, 24, 32, 64 and 128 bits |
| **B3** | three refusals and one zero bound | `bound_notation`, `bound_notation`, `parse_real`; `3/10` at 16 bits with a bound of `0` |
| **B4** | the router answers, the cap is named | answered with `1/4096`; refused with `4096` |
| **B5** | no float literal, no `float()` call | none |

All five hold; `holds` is true.

## 5. Against the GLM

* `tool bound <a real> to <k> bits` answers through `runtime.toolbox`, and
  `GLM.py -q "pi to 12 bits, with its bound"` reaches it through the sentence
  router, as do `"pi to 12 bits"`, `"what is the bound on sqrt(2) to 40 bits"`
  and `"what is 3/10 to 16 bits"`.
* The answer carries the rational, the bound, the interval and the decimal to
  `min(bits, 64)` places, the decimal written by integer division.
* A depth past the cap, a negative depth, a notation the module does not read
  and a question with no depth are each refused with the reason.
* 15 tests pass in `tests/test_exact_bound.py`, and the bound is checked against a
  deeper approximation on five constants at four depths, 20 checks in all.
* The decimal in the answer is `exact_forms.decimal`, the package's one writer
  (D21), not a second copy: cutting a rational to places by integer division was
  already defined there.

## 6. What it gives the machine

* **Gives:** a named real to k bits, with the rational it sits within, that
  bound stated as its certificate, and the interval it names; a bound of zero
  where the value is held exactly; and a refusal by name past the declared cap.
* **Reaches:** `tool bound <real> to <k> bits` on the answering path, through
  `reasoning/exact_bound` over the processes of `reasoning/exact_real`.
* **Shows:** the five marks of §4 and the 18 tests.
* **Does not give:** a bound for a value whose process is not one this module
  holds (a limit the item calls uncomputable is still refused rather than
  bounded); the item's ten cross-domain witnesses as a report subject; and the
  decision lattice of `pirg_lattice`. Those stay open, and the item's record
  says so.
* **Open:** Lean, as everywhere here.

## 7. Re-running it

```bash
PYTHONPATH=src python3 -c "from glm_universal.reasoning import exact_bound as eb; import json; print(json.dumps(eb.bound_report(), indent=2, default=str))"
PYTHONPATH=src python3 -c "from glm_universal.runtime.toolbox import run_tool; print(run_tool('tool bound pi to 12 bits'))"
PYTHONPATH=src python3 src/GLM.py -q "pi to 12 bits, with its bound"
```
