# The packing method, not its table: a placement certificate and what a second word buys

## Tier 0 — the coarse read

**Question.** What does the supplied squares item give the GLM as a *method*, rather than as a score table — and can the machine use it on its own numbers?

**Verdict.** It gives a placement certificate. A placement is unit squares with exact centres and spinors; legality is containment and separation, both decided by exact sign tests over a word set (the axis, a rational spinor `t = p/q`, and 45°). The certificate carries the worst pair's slack, the contacts, the violations and the density. Three laws come with it, and the tree now measures all three on the supplied table: every beat carries a tilted square and no tie does (555 and 445 rows); the clearance has an exactly summed price (5.3231178×10⁻⁸ of score over the 445 ties); and a pose outside the word set is refused by name, never rounded. Five of five declared marks hold.

**Deciding figure.** 5 of 5 marks and 4 of 4 bracket marks; 555 beats and 445 ties read, with 555 tilted rows and 176,654 tilted cells; the tie price 0.000000053231178 and the tilt gain 6.729185574; the declared pair certified at clearance 0 and density 6−4·√2 = 0.343145750; 21 tests; 4,545 milliseconds for the report.

**Recomputed by.** `glm_universal.reasoning.placement.packing_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

**Code:** [`placement.py`](../src/glm_universal/reasoning/placement.py)
**Supplied item:** `source_material/done/squares_in_squares` (byte as supplied)
**Created 11 December 2026.**
**Last altered 17 December 2026** (Phase 324: the item is absorbed and filed in
`source_material/done/squares_in_squares`; the nine declared marks P1–P5 and
B1–B4 are stated met beside their measured table).
**Last altered 16 December 2026** (§8 records the rotated rows as an optimized 2D square-in-square packing reference set and the completed follow-up exact float-free frame in `ROTATED_FRAME_STUDY.md`; the origin-anchored side gap is corrected there).

---

## 1. The method, read from the item

The owner's word of 11 December 2026 is that the item is a 2D packing system
squeezed as far as it goes, that its table is not what matters, and that the
question is what its method can bring the GLM. The item states the method
itself in `128-EXACT-SYSTEM-DEFINITION.md` §0–§1, and it is small:

1. **A state.** A finite set of unit squares, each with a centre `(x, y)` and a
   spinor `(c, s) = (cos θ, sin θ)`. The centres and the spinors are the whole
   state.
2. **Containment.** A square sits in the box of side `L` when
   `h ≤ x ≤ L − h` and the same in `y`, with `h = (|c| + |s|)/2` its axis
   half-extent. Two interval tests per square, decided by a sign.
3. **Separation.** Two squares are apart when some edge normal of one of them
   separates their projections: `|Δ·q| ≥ h_i(q) + h_j(q)` on that axis. Four
   candidate axes per pair, each decided by a sign.
4. **A word set.** A rational spinor `t = p/q` gives rational `(c, s)`, so both
   families are rational sign tests. The axis is `t = 0`; 45° is the one word
   that leaves the rationals, and it leaves them by `√2` only.
5. **A certificate.** A verdict, the worst pair's best-axis slack (the
   `clearance`), the pairs at exactly zero slack (contacts) and the pairs below
   zero (violations). `clearance ≥ 0` is legality; `clearance = 0` is an exact
   contact.
6. **A density.** `n / L²` for the placement, which is the item's score in
   another form.
7. **A refusal.** An angle that is not a word has no certificate. The item
   counts 448 of its 1,000 rows carrying at least one such cell (18.7 % of
   500,500 cells) and refuses them by name, never snapping them to a neighbour.

Three laws come with the method, and the tree now measures all three on the
supplied table:

* **Density needs a second word.** 445 of 445 ties are single-class axis poses
  with no tilted cell; 555 of 555 beats carry at least one tilted class
  (`128` §3.1, `31` §3).
* **The clearance is part of the figure.** The tie rows sit a little above the
  grid because the finalize step scales the pose, and that guard writes the
  eighth decimal of the quoted score (`118` §2.2).
* **A pose outside the word set is refused, not rounded.** The exact-word
  vocabulary cannot judge 448 rows, and the item says so by name.

## 2. The bar, declared before any measurement

Five marks, written in `WHITEBOARD.md` before the module existed. The study
fails as a whole if any mark fails.

| mark | what it claims |
|---|---|
| **P1** | A declared two-square arrangement is certified exactly: inside the box of side `1 + √2`, every pair apart, one exact contact, and the density `6 − 4·√2`. |
| **P2** | On the supplied table read by the tree's own reader, every row that beats the grid carries at least one tilted cell and no row that ties carries one. |
| **P3** | The clearance has a price and the tilt has a gain, both summed as rational intervals at 64 bits: the ties' excess lies between 0 and 10⁻⁷, and the beats' gain reads 6.729185574 at nine decimals, the item's own figure. |
| **P4** | An angle that is not a word is refused by the cause `not-a-word`, and an overlapping arrangement is refused by the cause `overlap` — neither is reported as a fit. |
| **P5** | No float on the path: no float literal and no `float()` call in the module. |

**The bracket marks, declared in the same place on 11 December 2026.**

| mark | what it claims |
|---|---|
| **B1** | A placement the caller declares is certified from its text: `x y word` items, then `at side`, with `axis`, `45` and `t=p/q` as words. |
| **B2** | Every rotated row is decided by the bracket at the declared depth: no row stays ambiguous. |
| **B3** | No rotated row overlaps. |
| **B4** | The bracket's clearance is a rational interval, and the gap between the pose and the stored side is measured. |

**The one correction, recorded.** P3 was first written to ask the beats'
interval to *contain* the item's 6.7291855743 at ten decimals. That was wrong
about the data: a rounded decimal can sit just below an interval that holds the
exact sum, and it did — the exact sum is 6.729185574349286, and its ten-decimal
rounding is 6.7291855743, which is 4.9×10⁻¹¹ below it. The mark now asks the
interval's own nine-decimal reading to equal the item's 6.729185574, which is
the statement the measurement supports. The first wording and its failure are
recorded here rather than folded into the mark.

## 3. What the machine answers

The method's census:

```
the packing method: 555 of the 1000 supplied rows beat the grid and every one
carries a tilted square; the 445 that tie carry none. The ties' excess over the
grid is 0.000000053231178 of score, the tilts' gain is 6.729185574. 5 of 5
declared marks hold.
```

The declared arrangement, certified:

```
the declared pair: one axis square and one at 45 degrees, in a box of side
1+sqrt(2). The certificate: 1 pair apart, clearance 0, 0 violations; the
density is 6-4*sqrt(2) = 0.343145.
```

One supplied row's density and its word:

```
row 5: the side is 2.707106782448, the grid side is 3, and 5 unit squares in
that box use a density of 0.682274642.
```

## 4. The measurement

`packing_report()` certifies the declared pair, reads the table once, and takes
each mark from those numbers.

| mark | declared | measured |
|---|---|---|
| **P1** | certified, clearance 0, one contact, density `6 − 4·√2` | inside, 1 pair apart, clearance 0, 1 contact, 0 violations, density `6 − 4·√2` = 0.343145750 |
| **P2** | every beat tilted, no tie tilted | 555 beats, 445 ties, 555 tilted rows, 176,654 tilted cells, both directions hold |
| **P3** | tie price in `(0, 10⁻⁷)`, gain reads 6.729185574 | tie price 0.000000053231178; gain 6.729185574349, nine-decimal reading 6.729185574 |
| **P4** | `not-a-word` and `overlap` refused | both refused by cause, neither reported as a fit |
| **P5** | no float site | none |

All five hold; `holds` is true; the report takes 4,545 ms.

The four bracket marks, taken by `bracket_report`:

| mark | declared | measured |
|---|---|---|
| **B1** | a declared placement is certified from its text | the pair at `0.5 0.5 axis; 1.7071067812 0.7071067812 45 at 2.4142135624` is inside, 1 pair, clearance 1.3×10⁻¹¹ |
| **B2** | every rotated row is decided | 555 of 555 `ok`, 0 `ambiguous` |
| **B3** | no rotated row overlaps | 0 overlaps over 100,834,333 pairs |
| **B4** | the clearance is an interval and the side gap is measured | the tightest gap is `[1.81×10⁻¹³, 3.36×10⁻¹²]`; the origin-anchored side gap runs from −0.010489 to +15.970 (see the width correction below and in §8) |

All four hold (4 of 4). B2 and B3 are the census of §8; B1 and B4 are the
declared pair and the gap. P1, P2, P3, P4 and P5 met; B1, B2, B3 and B4 met.

The declared pair is worth stating in full, because it is the whole method in
two squares. One axis square at `(1/2, 1/2)`; one at 45° at
`(1 + √2/2, √2/2)`. The tilted square's left vertex is `(1, √2/2)`, on the axis
square's right edge, so the pair's best-axis slack is exactly zero; it touches
the box's right wall and bottom wall, so the box side is exactly `1 + √2`. The
density is `2 / (1 + √2)² = 6 − 4·√2`.

### The item's own figures beside the tree's

| quantity | the item's documents | the tree's read of the supplied table |
|---|---|---|
| rows beating the grid | 554 (`118`, run 162) | 555 |
| rows tying the grid | 446 (`118`, run 162) | 445 |
| ties' excess over the grid | 5.3378504×10⁻⁸ over 446 ties | 5.3231178×10⁻⁸ over 445 ties |
| tilts' gain | 6.729185574 (`128` §2.2) | 6.729185574349 |
| rows with a non-word cell | 448 (`118` §3) | not measured here |

The two counts differ by one row, and the price differs in the ninth decimal,
because the item's own documents record an earlier run of the same table
(`118` is run 162; the supplied `table.json` is later). The owner's decision
of 16 December 2026 settles the table's score reading: the exact score of the
supplied `submission.csv` is authoritative in `SQUARE_TABLE_STUDY.md`; the two
counts still state both readings rather than quoting one as the other.

## 5. Against the GLM

* The reader is `reasoning/placement`, reached as `certify(items, side)` for a
  declared arrangement and `packing_report()` for the marks.
* `tool place` states the method's census, `tool place pair` the declared
  certificate and `tool place row 5` one supplied row's density. The sentence
  routes `the packing method`, `place the pair` and `packing density of row 5`
  reach the planner's `place` frame, and `GLM.py -q` answers with them.
* The exact arithmetic is the tree's own: `Surd` is the one new type, and the
  two table sums use `exact_real.sqrt(n).at(64)` for the square roots and
  `square_table` for the table, the grid and the beat test. One definition of
  each (D21).
* The refusals carry one cause each: `not-a-word`, `overlap`, `outside`,
  `side`, `empty`, `tie-below-grid`.
* 21 tests pass in `tests/test_placement.py` (30.4 s): the surd signs and the
  field identity, the word set and its refusal, the certified pair with its
  clearance and density, the overlap and outside controls, a touching pair, the
  alphabet law, the two sums, the report's five marks, the absence of any
  float, a declared placement certified from its text, a declared overlap, a
  word and a side refused by name, a rotated row decided, an overlap refused by
  the bracket, the bracket's declared width, and the gap to the stored side.

## 6. What it gives the machine

* **Gives:** a certificate for a placement the caller declares — inside or
  outside, apart or overlapping, the worst pair's slack, the contacts, the
  violations and the density — in exact arithmetic, with a named refusal for a
  word the machine does not hold.
* **Reaches:** `reasoning/placement.certify` and `packing_report`, and
  `tool place` on the answering path with its three sentence routes.
* **Shows:** the five marks of §4, the four bracket marks, the declared pair,
  the three laws and 21 tests.
* **Does not give:** a search for a better packing or a proof that a packing
  is optimal. The bracket track in §8 decides the 555 rotated rows; the item's
  own search engines need its working tree, which is not copied here, so
  nothing here improves one of its rows.

### The information-packing reading

The item's own framing (`31`) is that a packing is a sentence over an exact
relation alphabet. Read that way, the method's lesson for the GLM is not about
squares:

* **The word set is the resource.** One word — the axis — sits at the grid:
  445 of 445 ties carry no tilted cell. Every one of the 555 beats carries a
  second word. A machine that answers in one vocabulary is at its grid; density
  is bought by adding a word, and the item's own tower (`Q`, `Q(√2)`, `Q(√5)`,
  …) is a price list for those words.
* **The last digits of a quoted figure belong to its clearance.** The ties'
  excess is 5.32×10⁻⁸ of score, written by the guard that keeps the pose legal.
  A figure quoted without its clearance is not a property of the arrangement
  alone. The GLM's own studies quote figures; this is the rule they should
  carry.
* **A word the machine cannot write must be refused, not rounded.** 448 of the
  item's rows carry a cell outside its word set, and the item names them rather
  than snapping them. The tree's `square_table` does the same for all 555
  rotated rows.

## 7. A placement the caller declares

The certificate began as one fixed pair. It now takes the caller's own
placement, written as ``x y word`` items and a side:

```
place 0.5 0.5 axis; 1.7071067812 0.7071067812 45 at 2.4142135624
```

A coordinate is a rational or a decimal, a word is `axis`, `45` or `t=p/q`, and
the side is a rational. `parse_placement` reads it and `certify` decides it in
the exact surd arithmetic. A decimal pose is certified honest to its own
digits: the pair above is inside with clearance `1.3×10⁻¹¹`, not the exact 0 of
the word pair — the decimals are not the word, and the certificate says so
rather than rounding the answer to the one the caller expected. The control
`0.5 0.5 axis; 0.6 0.6 axis at 2` is refused with one violation and clearance
−0.9.

A word outside the set is refused by name (`not-a-word`), and a declaration
without a side is refused `side`. The sentence route `place <...> at <side>`
reaches the same path.

## 8. The bracket track: the 555 rotated rows

The exact word set refuses the rows whose cells carry a decimal angle, because
a decimal angle's cosine is not a word. The item's own answer is an enclosure,
and the tree now takes it. `certify_bracket` brackets each angle's cosine and
sine by the tree's own series (`rational_cos_approx`, `rational_sin_approx`) at
40 bits, so each is `[value − 2⁻⁴⁰, value + 2⁻⁴⁰]`, and it runs the method's two
tests as interval tests:

* **containment** — a square's half-extent `h = (|c| + |s|)/2` is an interval,
  so `x ± h` is one too; a square is outside only when its whole interval is
  outside, and the pose's own extent `[L_lo, L_hi]` is bracketed and compared
  with the stored side;
* **separation** — a pair is apart when the *lower* bound of its best-axis gap
  is above zero, overlapping when the upper bound is below, and `ambiguous`
  otherwise;
* **the prune** — the axis-aligned boxes are tested first (SAT holds on any
  axis, so a pair whose boxes are apart is already certified). Most pairs in a
  packing are, and the prune is what makes a census of 100,834,333 pairs
  feasible at all.

Row 5 is the shape of the answer:

```
row 5: the side is 2.707106782448 against a grid side of 3, so it beats the
 grid; 5 unit squares in that box use a density of 0.682274642. a stored angle
 0.785398163397 radians, which is not an exact word; the bracket track decides
 it at 40 bits: ok, 0 overlaps, 0 undecided, clearance [0.000000000891,
 0.000000000891], and the pose sits -0.000000000369 inside the stored side.
```

The clearance is `8.91×10⁻¹⁰` and the pose sits `3.69×10⁻¹⁰` *outside* the
stored side. That is the clearance's price measured, not assumed: the stored
side is the item's scaled one, and each row's pose is a hair larger than it.
The bracket says so in every row it decides.

### The census

The census over all 555 rotated rows, at 40 bits, in four parallel processes:
**555 decided `ok`, 0 overlaps, 0 undecided**, over 100,834,333 pairs, in
1,817 s of wall time. Every row the exact word set refused is now decided.

The tightest pair gap anywhere in the table lies in `[1.81×10⁻¹³, 3.36×10⁻¹²]`.
It is decided, and a coarser bracket would have called that row undecided — the
depth is part of the answer, not a detail.

**The side-gap correction (16 December 2026).** The side gap here is `side − max(x + h, y + h)` from the origin, not the bounding width and height. It therefore reads translation as a side convention. The exact frame in `ROTATED_FRAME_STUDY.md` computes the proper extent: every row's stored side equals its bracketed width/height to within `1.224181×10⁻¹⁹` (the upper bracket), so the range `−0.010489 to +15.970` and the "not one convention" / "twice the extent" readings above are artifacts of the origin anchor. Row 5's width equals its stored side and its whole pose is shifted by `+3.69×10⁻¹⁰` inside the box; row 994 is centred on the origin, with squares spanning `±15.970` and width equal to its stored side. What is true: 346 of the 555 rows have coordinates outside `[0, L]^2` and need a free translation, while 209 sit inside within `10⁻⁹`. Translation changes no separation, containment as width/height, or score. The old `certify_bracket` function still reports its origin-anchored gap; the frame is authoritative for width.

The bracket track decides the rows; it does not prove the item's geometry
optimal, and an `ambiguous` row would be reported as one. None is.

**The rotated rows are a reference set for spatial packing (16 December
2026).** The dataset is an optimized 2D square-in-square packing reference
set, intended for the GLM to study and generalize spatial packing strategies.
**Follow-up completed (16 December 2026):** the exact float-free frame is
built in `reasoning/rotated_frame.py` and measured in
`ROTATED_FRAME_STUDY.md` — 555 rows, 295,465 squares, 176,654 rotated cells,
100,834,333 pairs decided (0 overlaps, 0 ambiguous), 5 of 5 module marks plus
the tool mark F6, 9 tests; `tool rotated frame` and `tool rotated frame <n>`
reach it; the `rotated-rows-frame` row is removed from `WORK.yaml`.

## 9. Re-running it

```bash
PYTHONPATH=src python3 -m glm_universal.reasoning.placement
PYTHONPATH=src python3 src/GLM.py -q "the packing method"
PYTHONPATH=src python3 src/GLM.py -q "place the pair"
PYTHONPATH=src python3 src/GLM.py -q "place the bracket for row 5"
PYTHONPATH=src python3 src/GLM.py -q "place 0.5 0.5 axis; 1.7071067812 0.7071067812 45 at 2.4142135624"
PYTHONPATH=src python3 -m pytest src/glm_universal/tests/test_placement.py -q
```
