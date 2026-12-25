# The square table read exactly — the authoritative score, its bound, and a stale metadata record

## Tier 0 — the coarse read

**Question.** The intake item `squares_in_squares` offers 1,000 packings of `n` unit squares with a side `L` each, scored as the sum of `L/sqrt(n) - 1`. Its own instruments score that sum in binary64, so the published number is rounded and no row's order against the grid is a fact. What does the table give the machine when it is read exactly, and can the machine be asked?

**Verdict.** It gives an exact read and the authoritative score as a rational interval with its bound: 1,000 rows and 500,500 squares, 445 rows verified exactly (0 overlaps, 0 outside the box, 65,832,167 pairs decided), the other 555 refused by name because they carry a rotated square, 555 rows beating the grid decided in integers, and the exact score of `submission.csv`, `22.2084843954324771046923660249729295109987` within `1.767e-37`. All five of the five declared marks hold: S3 checks the exact rational interval of the supplied rows, and the stale metadata record `score_true = 22.217428576459...` is noted separately. The owner's decision of 16 December 2026 settles the reading: the exact score of `submission.csv` is authoritative, and the stale record had not been updated when the table was regenerated.

**Deciding figure.** 1,000 rows, 500,500 submission rows in 1,000 puzzles, 445 rows verified, 555 refused as rotated, 0 overlaps, 65,832,167 pairs decided, 555 rows beating the grid, the authoritative score `22.2084843954324771046923660249729295109987` within `1.767e-37`, 5 of 5 marks, 21 tests, and 23.8 seconds for the whole report.

**Recomputed by.** `glm_universal.reasoning.square_table.square_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

**Code:** [`square_table.py`](../src/glm_universal/reasoning/square_table.py); the round adds the `tool squares` entry for it
**Supplied item:** `source_material/done/squares_in_squares` (byte as supplied)
*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

**Created 11 December 2026.**
**Last altered 17 December 2026** (Phase 324: the item is absorbed and filed in
`source_material/done/squares_in_squares`; the criterion and result are stated
for acceptance, and the `workspace/` folder is `taken`).
**Last altered 16 December 2026** (the owner settles the score reading as authoritative: S3 checks the exact rational score interval of the supplied rows, the stale metadata `score_true` is noted separately, all five marks hold, and the rotated rows are recorded as an optimized 2D square-in-square packing reference set with a follow-up exact float-free frame).

---

## 1. What was already taken, and what was not

The item is a working project of 425 MB: 120+ numbered study documents, 78
scripts and its own exact verifier. It was read on 7 December 2026 and probe
numbers were recorded (22.218057 for its working file against 22.642387
documented), then set aside as *elsewhere* by the owner's instruction of
10 December 2026. The owner's instruction of 11 December 2026 is that it is
ready for testing and use here, so this round takes it.

What the tree could not do is read it exactly. `scripts/packlib.py` computes a
square's half-extent as `0.5 * (|cos t| + |sin t|)` in numpy and compares
penetrations in binary64; `scripts/score_submission.py` builds the score with
`n ** 0.5`. Both are honest instruments for a search that runs inside the item.
Neither can tell the machine whether a row fits, whether two squares overlap,
or whether a row beats the grid, because a binary64 answer to those questions
is a guess near the boundary.

Two of the item's own scripts already know this: `scripts/exact_sides.py`
records that a decimal angle is rational, that the cosine of a non-zero
rational is transcendental, and that only rows whose angles are exact words
(0, pi/4, a Pythagorean angle) have an algebraic side. This round does not
repeat that work; it reads the one case that needs no number field at all —
angle 0, where the half-extent is exactly `1/2` — and refuses the rest **by
name** rather than approximating them.

The table as supplied is the copy that predates the documents' run 168. The
documents state 22.208484418 as canonical; these rows give 22.208484395, which
is `2.2567522895307634e-8` below it. That is a different table version, not an
error in either.

## 2. The bar, declared before any measurement

The five marks are those of `WHITEBOARD.md`, written before the module existed.
Two readings were corrected **before the marks were measured, and are recorded
here rather than in a later repair**:

* **The fit's box.** The table stores each state `1/10**9` past its declared
  side. That is the item's own clearance — `packlib.verify_state(tol=1e-9)`,
  and `finalize(gap=2e-9)` writes it so CSV rounding can never make two squares
  overlap. So "the container fit" is decided inside that declared clearance,
  and the excess past the side is measured exactly and printed beside it. Judge
  the states against `L` with no margin and 445 of 445 rows "fail" by exactly
  `1/10**9`; that is the item's convention, not a defect.
* **S4's comparison.** The mark's words are "`L^2` against `n`". The grid side
  is `ceil(sqrt(n))`, so beating the grid is `L^2` against `ceil(sqrt(n))^2`.
  Against `n` the test is the area bound, and **0** rows pass it: a packing of
  `n` unit squares cannot have `L^2 < n`. The mark is measured on the grid
  comparison it names, and both counts are printed.

| mark | what it claims |
|---|---|
| **S1** | All 1,000 rows of the supplied table are read, and the 500,500 submission rows are grouped into 1,000 puzzles of `n` squares each, with 0 rows dropped. |
| **S2** | Every row whose squares all sit at angle 0 is verified exactly -- the container fit and every pairwise non-overlap decided in `Fraction` -- and every other row is refused by name with its count. |
| **S3** | The exact score of the supplied rows is stated as a rational interval at a declared depth with its bound, a deeper interval nests inside it, and the stale metadata `score_true` (22.217428576459...) is noted separately. |
| **S4** | Each row's order against the grid is decided by `L^2` against `n` in integers, the count of rows that beat the grid is printed, and it agrees with a second integer path. |
| **S5** | No float on the path: no float literal and no `float()` call in the module. |

**S3's wording was amended on 16 December 2026** by the owner's decision: the supplied rows' exact score is authoritative, and the old requirement that the interval contain the metadata `score_true` treated a stale record as truth. The mark now checks the exact rational interval of the supplied rows; the metadata value is reported beside it and does not decide the mark.

**The criterion.** The study fails as a whole if any mark fails. All five
declared marks S1–S5 must hold.

The declared depth for the score is 128 bits. It is declared, not discovered:
at 128 bits and at 256 bits the interval agrees to every one of its 40 printed
places.

## 3. What the machine answers

```
the supplied square table, read exactly: 1,000 rows, 500,500 squares grouped
into 1,000 puzzles, 0 dropped.  445 rows sit at angle 0 and every one fits its
side and keeps its squares apart -- 0 overlaps, 0 outside the box, 65,832,167
pairs decided, the closest pair 31/500000000000 apart.  The other 555 rows
carry a rotated square and are refused by name.  555 rows beat the grid, by two
integer paths that agree.  The authoritative exact score is
22.2084843954324771046923660249729295109987, within
0.0000000000000000000000000000000000001767.  The table's metadata record of
22.217428576459... is stale and is noted separately; it is 0.0089441810266670
above the authoritative score.
```

A single row, and the clearance it keeps:

```
row 1: side 1, one square at (1/2 + 1/10**9, 1/2 + 1/10**9), angle 0 --
it fits inside the item's 1/10**9 clearance, and its excess past the side is
exactly 1/10**9.
```

A rotated row is refused, not approximated:

```
refused: rotated-square -- row 326 stores 326 squares, some at an angle that is
a rational number; the cosine of a non-zero rational is transcendental, so no
exact half-extent exists in the item's vocabulary.  The item's own
scripts/exact_sides.py records the same limit.
```

## 4. The measurement

`square_report()` takes 23.8 seconds on this workspace and prints:

| mark | declared | measured |
|---|---|---|
| **S1** | 1,000 rows, 500,500 submission rows, 1,000 puzzles, 0 dropped | 1,000 / 500,500 / 1,000 / 0, no ragged group |
| **S2** | every angle-0 row exact, the rest refused by name | 445 verified, 555 refused as `rotated-square`, 0 overlaps, 0 outside the box, 13,862 squares inside the 1e-9 clearance, worst excess exactly `1/10**9`, 65,832,167 pairs decided (2,419,671 enumerated), closest pair `31/500000000000` |
| **S3** | the exact score of the supplied rows is a rational interval with its bound, a deeper run nests, and the stale metadata is noted separately | **Holds**: interval `[22.2084843954324771046923660249729295109090, 22.2084843954324771046923660249729295112626]`, bound `1.767e-37`; the authoritative score `22.2084843954324771046923660249729295109987` lies in it; the 256-bit interval nests inside the 128-bit one; the stale metadata `score_true` is `22.217428576459...`, outside it by `0.0089441810266670`, noted separately and not used to decide the mark |
| **S4** | two integer paths agree, count printed | 555 rows beat the grid, 0 rows below the area bound, 0 paths disagreed |
| **S5** | no float literal, no `float()` call | none (`exactness.module_float_sites` returns `{}`) |

S1, S2, S3, S4 and S5 met. All five of the five declared marks hold.

**The S3 finding, stated plainly.** The metadata record says `score_true` is over
the true sides `L` and names `submission.csv` as its state source. The table's
own `L` values give `22.2084843954324771046923660249729295109987`; a second
exact path at twice the depth (256 bits) gives the same 40 places. The owner's
decision of 16 December 2026 is that this exact score of `submission.csv` is
the authoritative score for the table. The metadata `score_true` of
`22.217428576459...` is stale: it had not been updated when the table was
regenerated. It is `0.0089441810266670` above the authoritative score, and it
is noted separately rather than treated as the target. The documents'
canonical 22.208484418 is 2.2567522895307634e-8 above what these rows give —
a later version of the same table. **The item is supplied and is not edited
(D22); the stale record is noted here.**

## 5. What it leaves

* **The rotated rows are a reference set for spatial packing.** 555 of 1,000
  rows carry a square at a rational angle, and no exact half-extent exists for
  them in the item's word vocabulary. The dataset is an optimized 2D
  square-in-square packing reference set, intended for the GLM to study and
  generalize spatial packing strategies. The item's own `exact_sides.py` takes
  the ideal construction as the algebraic object. **Follow-up completed (16
  December 2026):** the exact float-free frame is built in
  `reasoning/rotated_frame.py` and measured in `ROTATED_FRAME_STUDY.md` — 555
  rows, 295,465 squares, 176,654 rotated cells, 100,834,333 pairs decided
  (0 overlaps, 0 ambiguous), 5 of 5 module marks plus F6, 9 tests; reached by
  `tool rotated frame` and `tool rotated frame <n>`.
* **The bound is on the square roots, not on the state.** The interval is exact
  given the stored decimals; the decimals themselves carry a `1/10**9`
  clearance against the ideal packing, which is the item's convention for CSV
  round-tripping.
* **S3 holds, and the stale metadata is kept visible.** The mark checks the
  exact rational interval of the supplied rows and a deeper nesting run; the
  metadata `score_true` is reported beside it as stale and does not decide the
  mark. `test_square_table.py` pins both the interval and the stale value.
* **What the machine can now answer** that it could not before: whether a row
  of the supplied table fits and keeps its squares apart, whether it beats the
  grid, and what the table scores as a rational interval with a bound — each
  decided in `Fraction`, with a named refusal for a row it cannot decide. Both
  questions reach the machine through `tool squares`, and the sentence routes
  "score the square table" and "score the square table 26" reach the planner's
  `squares` frame.

## The folders, one at a time


The register D23 asks for: one row per folder of the supplied item,
what it holds, and its verdict. `named` means the study names the
folder and does not read it; `unread` means the study does not name
it at all. Neither is a reading, and the census counts both.


| folder | what it holds | verdict |
|---|---|---|
| `json/` | 23 JSON result files | no code |
| `notes/` | 17 markdown notes | no code |
| `scripts/` | 287 files: 282 Python, 3 JavaScript, one JSON and one shell | named |
| `workspace/` | 880 files: 358 JSON, 243 SVG, 131 Python, 47 markdown | taken |

The `workspace/` folder is taken. Its submission files
`workspace/submission/table.json`, `workspace/submission/submission.csv` and
`workspace/submission/table.meta.json` are the table read exactly in §1 and
§4; its 31 YAML sources under `workspace/sources/` enter the `yaml_tags`
census and `s299_T263.yaml` is the witness read by `language_sources`. Its most
developed system, `workspace/scripts/packlib.py`, is the item's own
numpy/float verifier (`import numpy as np`), set aside because the tree puts no
float on the path (D7) and numpy is not installed in this workspace's `.venv`;
the exact `square_table.py` and `rotated_frame.py` readers supersede it.

*Last altered 17 December 2026 (Phase 324: the supplied item is absorbed and filed in `source_material/done/squares_in_squares`, so its path follows the move; the criterion and the result are stated, and the `workspace/` folder is `taken`).*

*Last altered 16 December 2026 (the owner settles the score reading as authoritative: S3 checks the exact rational score interval of the supplied rows, the stale metadata `score_true` is noted separately, all five marks hold; the rotated rows are a packing reference set and their follow-up exact float-free frame is completed in `ROTATED_FRAME_STUDY.md`).*
*Last altered 13 December 2026 (D23: the folder register -- every folder of the supplied item, with what it holds and its verdict).*
