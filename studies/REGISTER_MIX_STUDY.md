# The register dial — the attention simulator and the bench, promoted out of the sandbox

## Tier 0 — the coarse read

**Question.** The two sandbox studies ended with the same opening: the attention construction is an exact dial whose two ends — the coordinatewise bundle and the hard selection — this substrate already ships. Can that dial be promoted out of the sandbox with a bar declared before measurement, and does it give the machine anything it did not have?

**Verdict.** Promoted, and not a selector: the dial is now `tool mix`, exact at every step but the exponential, and it meets all four declared marks — the cold end is the coordinatewise bundle on 12 of 12 queries with no exponential at all, all 48 turns are rational distributions that sum to 1, the effective support falls strictly on 12 of 12, and a depth budget one term below the computed depth is refused by name on 36 of 36 turns — but at the top of the dial the top row of `energy` carries weight 0.011554 over an effective support of 136.6 of 149 rows, so within the depth budget the dial never leaves the bundle's own average: it answers *what the register does under a temperature*, never *which row means the query*.  The shipped distance selector is still the semantic answer, and the tool prints it beside its own.

**Deciding figure.** 12 of 12 cold ends exactly the bundle at depth 0, 48 of 48 turns a distribution, 12 of 12 supports falling from 149 to between 43.5 and 136.6 rows at temperature 64, and 36 of 36 refusals one term below the computed depth (0, 15, 19, 36 terms for `energy` at temperatures 0, 1, 4, 64).

**Recomputed by.** `glm_universal.reasoning.register_mix.mix_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in §4 and §5, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

**Code:** [`register_mix.py`](../src/glm_universal/reasoning/register_mix.py), reached as `tool mix`
**Run:** `PYTHONPATH=src python3 -c "from glm_universal.reasoning import register_mix as rm; rm.mix_report()"`
**Supersedes:** nothing. The sandbox modules stay where they are; they are the studies' own record.

---

## 1. What this study is

`studies/ATTENTION_SIMULATOR_STUDY.md` measured that the supplied paper's
simulator runs on this substrate exactly, needs a *declared* exponential depth,
and is norm-dominated on the live meaning registers: the shipped distance
selector is the semantic form. `studies/AGGREGATION_BENCH_STUDY.md` then ran
fifteen mixing methods against one pre-registered bar, and no newcomer beat the
shipped selector.

Both studies ended the same way: the module stays in the sandbox. Both named
the same reason to promote something: the construction is a working dial
between two ends the substrate already has, and no study had measured the dial
*as a faculty* — a question the machine can be asked, answered exactly, with a
cost and a refusal.

This study promotes that dial and nothing else. The material it works with is
the simulator's exact arithmetic (the Taylor exponential, the computed depth,
the row-max shift) and the bench's own scoring (the two-sided Cauchy–Schwarz
scale that bounds every score for any query). The sandbox is not emptied: the
simulator and the bench keep their places as records, and the promoted code is a
new module, `reasoning/register_mix`, that recomputes rather than quoting them.

## 2. The bar, declared before any measurement

Five marks. Each is a claim that can fail, and the study fails as a whole if any
line fails.

| mark | what it claims |
|---|---|
| **P1** | **The cold end is the bundle, exactly.** On each of 12 declared queries, at temperature 0 the attended mixture equals the coordinatewise mean of the register with zero error, and needs no exponential (`depth = 0`). |
| **P2** | **Every turn is a distribution.** On 12 queries at 4 declared temperatures (48 turns), every weight is a positive rational and the weights sum to exactly 1. |
| **P3** | **The dial is monotone.** On each of the 12 queries the effective support `1 / sum w²` falls strictly from temperature 0 to 1 to 4 to 64 — the dial turns in one direction, with no reversals. |
| **P4** | **The depth is computed, and the budget is enforced.** The needed depth rises (never falls) with the temperature on each query, and a budget one below the needed depth is refused **by name** on every turn that uses an exponential. |
| **P5** | **The answer is reachable through the machine's own surface.** `tool mix <row> at <temperature>` answers through `runtime.toolbox`, the sentence router maps "mix <row> at <temperature>" to it, and an unknown row, a negative temperature and a non-rational temperature are each refused. |

Declared refusals before the run, not failures: the exponential is never exact
(transcendental) — the bar asks for a *computed bound*, not zero error; and this
promotion does **not** claim the dial beats the shipped selector. The bench
measured that it does not, and §6 records the comparison the tool prints beside
every answer.

## 3. What is promoted, and what is not

Promoted, as one part, `attention_promoted`:

* the exact scoring (the bench's two-sided scale, `[0, 2]` by theorem),
* the exact softmax at a declared temperature with the Taylor depth *computed*
  from the measured range,
* the cold end (uniform weights, `depth = 0`) and the warm end (the inner-product
  argmax, unchanged at every positive temperature),
* the cost instruments (depth, bit cost, effective support),
* the refusal above the declared depth budget of 96 terms,
* and one question on the answering path: `tool mix`.

Not promoted, and staying in the sandbox: the paper's full `U`, the elementary
operation ports, the fifteen-method bench, the Padé family, the top-k and
polynomial families. They are the studies' measurements, and nothing in the
package imports them.

## 4. The measurement

The report dials the first 12 rows of the lexicon register (149 rows, 24
coordinates) at temperatures 0, 1, 4 and 64, and takes 9 seconds on this
machine.  Every line of the bar, as measured:

| mark | declared | measured |
|---|---|---|
| **P1** cold end | the mixture equals the bundle, no exponential | 12 of 12 equal, `depth = 0` on all 12 |
| **P2** distribution | positive rationals, sum 1 | 48 of 48 turns |
| **P3** monotone | support falls at every step | 12 of 12 queries, 149 → 43.5 to 136.6 rows at temperature 64 |
| **P4** depth and budget | depth computed; budget below it refused by name | depth 0, 15, 19, 36 for `energy`; 36 of 36 turns refused at `depth - 1` |

One turn of the dial, `energy` as the query, reads:

| temperature | top row | its weight | effective support | depth | bits |
|---|---|---|---|---|---|
| 0 | `abstract` (all tied) | 0.006711 | 149.000000 | 0 | 9 |
| 1 | `completeness` | 0.006773 | 148.996736 | 15 | 921 |
| 4 | `completeness` | 0.006961 | 148.947739 | 19 | 1,105 |
| 64 | `completeness` | 0.011554 | 136.576067 | 36 | 2,139 |

The figure that decides what this is: even at temperature 64 the attention is
*almost the bundle*.  Support 136.6 of 149 rows for `energy`, top weight
0.011554, and the support over the 12 queries never falls below 43.5 rows — the
top row is the largest rounding of a wide cloud, not an answer.  The scores are bounded
in `[0, 2]` by the two-sided scale, so a temperature high enough to concentrate
attention needs a depth above the declared budget and is refused: the exact
dial **cannot reach the hard end** on this register.  The bench already measured
why — the inner-product argmax is dominated by the rows' radii — and the dial
reproduces that finding from the other side.  A near-hard mixture on this
register is available, but only from the temperature dial of the sandbox bench
with scaled scoring, not from this bounded, exact one.

## 5. Against the GLM

The tool was asked through the machine's own surface, not the module:

* **48 of 48 turns** through `runtime.toolbox.run_tool` for the 12 queries at
  the 4 temperatures answered, with **0** figure mismatches against a fresh
  recompute of the same turn.
* The sentence router maps "mix energy at 4" to `tool mix energy at 4`, so the
  question can be asked in English and reaches the same answer.
* Three misuse controls, each refused and not answered: an unknown row
  (`no row named`), a non-rational temperature (`is not a rational number`),
  and a negative temperature (refused by the module).
* Compared with the shipped selector on the same query, the tool prints both:
  for `energy` at temperature 4 the dial's top row is `completeness` at
  0.006961, and *the nearest by the shipped distance is `energy`*.  The GLM does
  not swap one for the other, and the answer says so.
* The shipped selector is also the *better* answer where the two disagree, and
  this study measured it rather than assuming it: the dial's top row is the
  query's own nearest neighbour on **0 of 12** queries at every temperature,
  because the dial is still 43 to 149 rows wide at every temperature it can
  answer at.
* 13 tests in `tests/test_register_mix.py` pass, including the cross-check that
  the promoted softmax equals the bench's `softmax_exact` at the same depth on
  the same scores — the promoted copy and the sandbox original cannot drift
  apart silently.

## 6. What it gives the machine

* **Gives:** an exact rational mixture over a named register at a declared
  rational temperature, with the exponential's depth *computed* from the
  measured score range, the remaining error bounded by
  `range^(depth+1)/(depth+1)!`, the weights' bit cost, the effective support,
  the attended mixture, and a refusal above the declared budget of 96 terms.
  The cold end is the shipped bundle exactly; the warm end is the
  inner-product argmax.
* **Reaches:** `tool mix <row> at <temperature>` on the answering path —
  `runtime.toolbox` and the sentence router — recomputed every time by
  `reasoning/register_mix`, which imports nothing from the sandbox.
* **Shows:** the four marks of §4, the 48 turns of §5 with 0 mismatches, the
  three refusals, and the printed comparison with the shipped selector.
* **What it does not do.** The dial meets every mark of §2 and still answers
  no meaning question: at the top of the dial the top row of `energy` carries
  weight 0.011554, the mixture stays close to the bundle's own average, and the
  support leaves 136.6 of 149 rows attended — so a reader who takes the top row
  as what the query means is reading the bundle's rounding.  The 48 turns are
  distributions, and a distribution over 136 rows is not a selection.  Which row
  *means* the query is the shipped selector's question, and its answer is
  printed beside the dial's.
* **Does not give:** a better selector.  The bench measured that no inner-product
  family member beats the shipped distance selector, and this study's own turn
  at temperature 4 shows the same: the dial is an instrument for *what a
  register's attention does*, not a way to answer *which row is meant*.  Anyone
  reading the top row as a meaning is reading a rounding of the bundle.
* **Open:** Lean (§3 of the attention study's obligations still stands — no
  Lean toolchain here), and the record stays at `tested` for that reason; the
  part `attention_promoted` is absorbed on the strength of the marks above.

## 6a. One repair the promotion forced

The first run of this report read the register through `Fraction(int(c))`, and
**every carrier on this substrate is a rational, not an integer** — the lexicon
rows are eighths.  The truncation moved nothing that the four marks measure
(the support still falls, the cold end is still the bundle), but it moved the
carriers and the bit costs: `energy`'s support read 16 coordinates where the
carrier has 23, and the weight cost at temperature 4 read 915 bits where it is
1,105.  The readers now take `Fraction(c)`; the table of §4 is the repaired run,
and the same defect was found and repaired in the inspection reader of
`reasoning/substrate_inspection` in the round that followed.  No mark was
weakened to absorb the change.

## 7. Re-running it

```bash
PYTHONPATH=src python3 -c "from glm_universal.reasoning import register_mix as rm; import json; print(json.dumps(rm.mix_report(), default=str, indent=2))"
PYTHONPATH=src python3 -c "from glm_universal.runtime.toolbox import run_tool; print(run_tool('tool mix energy at 1/4'))"
PYTHONPATH=src python3 src/GLM.py -q "mix energy at 4"
```
