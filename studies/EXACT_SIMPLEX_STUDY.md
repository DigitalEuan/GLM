# An exact rational two-phase simplex — an optimum in `Fraction`, or a named refusal

Created 15 December 2026 (Phase 299).

## Tier 0 — the coarse read

**Question.** The supplied item `hiding_in_floats/model_sketch/study4_exact_lp_engine.py` carries an exact two-phase simplex over `Fraction`. The tree holds a phase-one feasibility check in `info_inequality`, but no optimizing linear-program solver and no tool that answers a linear program a caller writes. What does the supplied engine give the machine as a tool, and can the machine be asked?

**Verdict.** It gives an exact rational linear-program solver: the maximum of a written objective over non-negative variables, with `<=`, `>=` and `=` constraints, Phase I for the constraints that need artificial variables, and Bland's rule in both phases. It returns the optimum and one optimal point in `Fraction`, or refuses an infeasible or unbounded program by name. That is now `tool simplex`, and it holds all seven declared marks: four declared programs at 7, 4, 7 and 9, each certified by brute-force vertex enumeration; the named refusals; Beale's cycling program at 1; the zero-sum game at value 0 with strategies 1/6, 1/2 and 1/3; the coupled packing step at alpha 1 on both grids; the tool and its two English routes; and no float on the path.

**Deciding figure.** 7 of 7 marks; four declared programs at 7, 4, 7 and 9; Beale's cycling program at 1; the game at value 0 with strategies 1/6, 1/2 and 1/3; alpha 1 on both packing grids; 17 tests.

**Recomputed by.** `glm_universal.reasoning.exact_simplex.simplex_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

**Code:** [`exact_simplex.py`](../src/glm_universal/reasoning/exact_simplex.py), reached as `tool simplex`
**Supplied item:** `source_material/ToDo/hiding_in_floats` (byte as supplied)
**Created 15 December 2026.**

---

## 1. What the tree held

The supplied item `hiding_in_floats/model_sketch/study4_exact_lp_engine.py`
carries an exact two-phase simplex with Bland's anti-cycling rule: it
maximizes a linear objective over `Fraction`s, adds slack, surplus and
artificial variables as the constraints need them, and prints
`EXACT_LP_ENGINE_VERIFIED=True` (measured in
[`EXACT_COMPARE_STUDY.md`](EXACT_COMPARE_STUDY.md) §8).

The tree holds no optimizing linear-program solver over `Fraction`. Its only
simplex is `reasoning/info_inequality.simplex_feasible`, a phase-one
feasibility check (`A x = b`, `x >= 0`) that the entropy proofs use; it
returns no objective value and answers no linear program a caller writes.
`tool compare` and `tool bound` compare or enclose reals; neither maximizes a
linear form.

The supplied script also applies the same kernel twice: to an asymmetric
zero-sum game (exact rational mixed strategies) and to a coupled packing step
(perturb one square, raise `alpha`). Both controls are kept in the benchmark.

## 2. The bar, declared before any measurement

Seven marks. The study fails as a whole if any mark fails. The benchmark was
declared here before the module was written or run.

| mark | what it claims |
|---|---|
| **S1** | Four declared linear programs (two `<=` constraints; an equality; a `>=` constraint that needs Phase I; three variables) each return the exact optimum and a feasible optimal point. Each optimum is checked by brute-force vertex enumeration over the same constraints, an independent exact method, not the simplex. |
| **S2** | Refusals are by name: an infeasible program and an unbounded program each raise `SimplexRefusal` with that cause, and five malformed programs are refused, each with what is wrong. |
| **S3** | Beale's cycling linear program (the classic example that cycles under Dantzig's rule) terminates under Bland's rule at the exact optimum `1`, at a feasible point whose value is `1`. |
| **S4** | The zero-sum game with payoff matrix `[[0,-2,3],[2,0,-1],[-3,1,0]]` has value `0`, row strategy `(1/6, 1/2, 1/3)` and column strategy `(1/6, 1/2, 1/3)`, and both satisfy the minmax inequalities exactly. |
| **S5** | The coupled packing step of the supplied engine reaches `alpha = 1` on both declared grids: the perturbed `n = 5` grid at `L = 2 + 725/1024` and the perturbed `n = 10` grid at `L = 3 + 725/1024`. |
| **S6** | The tool answers: `tool simplex max ...` and `tool simplex game ...` return the exact optimum and the game value, a malformed program is refused, and one English opening each reaches them. |
| **S7** | No float on the path: the module holds no float literal, no `float()` call and no integer division that makes a float. |

Declared before the run: the four LP controls and the game and packing
controls are written below; the brute-force checker enumerates vertices in
`Fraction` arithmetic and is used only as the independent certificate; no
timing is a mark; a base-2 or binary64 comparison is not part of this study.

The four declared LP controls, as the tool reads them:

1. `max 3x + 2y; 2x + y <= 4; x + 2y <= 5` (optimum `7`, at `(1, 2)`).
2. `max x + y; x + 2y = 5; x <= 3; y <= 2` (optimum `4`, at `(3, 1)`).
3. `max x + 2y; x + y >= 2; x <= 3; y <= 2` (optimum `7`, at `(3, 2)`).
4. `max 2x + 3y + z; x + y + z <= 4; x + 2y <= 5; z <= 2` (optimum `9`, for
   example at `(1, 2, 1)`; §8 records the draft's slip here).

Beale's cycling program, as declared:

```
max 10x1 - 57x2 - 9x3 - 24x4;
1/2x1 - 11/2x2 - 5/2x3 + 9x4 <= 0;
1/2x1 - 3/2x2 - 1/2x3 + x4 <= 0;
x1 <= 1
```

Optimum `1`, for example at `(1, 0, 1, 0)`.

## 3. What the machine answers

```
simplex: the maximum of the written objective is 7, at x=1, y=2; every value
is exact (Fractions), and every variable is non-negative.
```

```
simplex game: the value of the zero-sum game is 0; the row player's optimal
strategy is (1/6, 1/2, 1/3) and the column player's is (1/6, 1/2, 1/3); every
value is exact (Fractions).
```

The refusals name their cause:

```
refused: the linear program is infeasible: no non-negative point satisfies
every constraint
```

```
refused: the linear program is unbounded: the objective has no maximum
```

```
refused: only a maximum is written: start with 'max'
```

With no argument, `tool simplex` runs the declared benchmark:

```
exact simplex: 7 of 7 marks hold (S1 holds; S2 holds; S3 holds; S4 holds;
S5 holds; S6 holds; S7 holds); Beale's cycling program stops at 1; the
zero-sum game has value 0 with row strategy (1/6, 1/2, 1/3) and column
strategy (1/6, 1/2, 1/3); the coupled packing step reaches alpha 1 and 1 on
the n=5 and n=10 grids.
```

## 4. The measurement

`simplex_report()` recomputes the seven marks; no mark names a duration.

| mark | says | result |
|---|---|---|
| **S1** | four declared programs return the exact optimum and a feasible optimal point, each certified by brute-force vertex enumeration | met: 7, 4, 7 and 9; the brute-force maxima are the same four values, and every returned point is feasible and attains its value |
| **S2** | an infeasible and an unbounded program are refused with that cause, and five malformed programs are refused, each with what is wrong | met: `infeasible` and `unbounded` by cause; five malformed texts refused, each message names the fault |
| **S3** | Beale's cycling program stops under Bland's rule at the exact optimum 1 | met: value 1 at `(1, 0, 1, 0)`, and the brute-force maximum is 1 |
| **S4** | the declared zero-sum game has value 0, the same row and column strategy (1/6, 1/2, 1/3), and both minmax inequalities hold | met: value 0, both strategies `(1/6, 1/2, 1/3)`, row guarantee 0 and column cap 0 |
| **S5** | the coupled packing step reaches alpha = 1 on the declared n = 5 and n = 10 grids | met: alpha 1 on both grids, one step each |
| **S6** | the tool answers the declared linear program and game, refuses a malformed program, and one English opening each reaches them | met: the LP answers 7 at `x=1, y=2`, the game answers value 0, the malformed program is refused, and both openings reach the tool |
| **S7** | the module holds no float literal, no `float()` call and no integer division that makes a float | met: no float site and no certain float division |

All seven hold; `holds` is true. `tests/test_exact_simplex.py` adds 17 tests,
all passing.

## 5. Against the GLM

* `tool simplex max ...` and `tool simplex game ...` answer through
  `runtime.toolbox`, and the English openings `solve the linear program ...`
  and `solve zero-sum game ...` reach them through the sentence router.
* The answer carries the optimum and the point, or the value and both
  strategies, so the caller can check it without trusting it.
* An infeasible program, an unbounded program, a malformed program and a
  float coefficient are each refused with the reason.
* 17 tests pass in `tests/test_exact_simplex.py`.

## 6. What it gives the machine

* **Gives:** an optimizing linear program answered exactly: the maximum of a
  written objective over non-negative variables, with `<=`, `>=` and `=`
  constraints, Phase I and Bland's rule, the optimum and one optimal point in
  `Fraction`, or a refusal by name. Beside it, the exact value and both
  optimal mixed strategies of a zero-sum game, and the coupled packing grow
  step of the supplied engine.
* **Reaches:** `tool simplex <program>`, `tool simplex game <payoff>` and
  `tool simplex` for the benchmark, through `reasoning/exact_simplex`.
* **Shows:** the seven marks of §4 and the 17 tests of
  `test_exact_simplex.py`.
* **Does not give:** a text route for the coupled packing step's coordinates;
  the step is carried as a function and measured, not asked in English. The
  supplied engine's `MR.sign()` weakness is not copied: the module carries no
  multi-radical sign test, and `exact_surd` decides surd equality exactly.
* **Open:** the item's LLL decimal recognizer and approximate-input floor stay
  a declared follow-up, as `EXACT_COMPARE_STUDY.md` §8 records. Lean, as
  everywhere here.

## 7. Re-running it

```bash
PYTHONPATH=src python3 -c "from glm_universal.reasoning import exact_simplex as xs; import json; print(json.dumps(xs.simplex_report(), indent=2, default=str))"
PYTHONPATH=src python3 -c "from glm_universal.runtime.toolbox import run_tool; print(run_tool('tool simplex max 3x + 2y; 2x + y <= 4; x + 2y <= 5'))"
PYTHONPATH=src python3 src/GLM.py -q "solve the linear program max 3x + 2y; 2x + y <= 4; x + 2y <= 5"
```

## 8. The one declaration that was wrong

The draft of §2 declared the three-variable control's optimum as `8`. The
first run gave `9`, and the independent brute-force enumeration gave `9` as
well, at `(1, 2, 1)` and at `(3, 1, 0)`. The draft's arithmetic was wrong: the
constraint `x + y + z <= 4` does not stop `y = 2` with `z = 1` and `x = 1`,
which gives `2 + 6 + 1 = 9`. The control's declared optimum is corrected to
`9` here, before the final measurement, and S1 is read on the corrected
control. The mark's claim is the solver's agreement with the independent
brute-force certificate, not the draft's number; the slip is kept in the
record rather than hidden.

*Last altered 15 December 2026 (Phase 299: the study created, the benchmark
declared in §2, the seven marks measured in §4, and the draft's one wrong
control recorded in §8).*
