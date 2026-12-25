# The rotated rows' exact frame — 555 packings in Fraction with no binary64 fallback

## Tier 0 — the coarse read

**Question.** 555 of the 1,000 supplied square-table rows carry at least one square at a rational angle in radians. A rational angle's cosine is transcendental, so `square_table.py` refuses those rows by name. Can the machine give the 555 rotated rows an exact, float-free frame — rational bounds for a square's cosine, sine and half-extent, plus exact quadratic checks — so it can verify each row and learn from the reference set without binary64 floats?

**Verdict.** Every one of the 555 rotated rows and all 295,465 squares in them has an exact frame: the stored decimal centre and angle as `Fraction`, a frame that encloses the cosine and sine in rational intervals at 64 bits, a half-extent interval, and exact quadratic checks (`c^2 + s^2` contains 1 and `u · v` contains 0) on every frame; 176,654 cells are rotated. All 100,834,333 pairs are decided apart: 0 overlaps and 0 ambiguous pairs, with the certified clearance lower bound 1.03380674903494631×10⁻¹³. Every row's bounding width fits its stored side within clearance (the upper bracket exceeds the stored side by at most 1.224181×10⁻¹⁹); 346 rows need a translation to sit inside `[0, L]^2`, while 209 rows sit inside within the item's 10⁻⁹ clearance. No float literal, float call or inexact library is on the path. The tool `tool rotated frame` gives the census, `tool rotated frame row 5` gives one row, and the phrase routes reach both.

**Deciding figure.** 555 rotated rows, 295,465 squares, 176,654 rotated cells, 100,834,333 pairs decided (0 overlaps, 0 ambiguous), 251,805 SAT pairs after 90,918,851 x-sweep skips, 9,915,482 inspected candidates (3,147,242 x-pruned and 6,516,435 y-pruned), 0 quadratic failures, worst certified clearance 1.03380674903494631×10⁻¹³, 346 translated rows, 5 of 5 module marks plus F6, 9 tests, and 175.5 seconds for the full census on 4 workers.

**Recomputed by.** `glm_universal.reasoning.rotated_frame.frame_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

**Code:** [`rotated_frame.py`](../src/glm_universal/reasoning/rotated_frame.py)
**Supplied item:** `source_material/done/squares_in_squares` (byte as supplied)
**Created 16 December 2026.**
**Last altered 17 December 2026** (Phase 324: the item is absorbed and filed in
`source_material/done/squares_in_squares`; the six declared marks F1–F6 are
stated met beside their measured table).
**Last altered 16 December 2026** (the exact float-free frame for the 555 rotated rows is built and measured, and the translation/anchor reading of the earlier bracket track is corrected).

---

## 1. Why a frame, and what it carries

The supplied table stores each square by a rational centre `(x, y)` and an angle `theta` in radians, both as decimal strings. For angle 0 the square has rational half-extent `1/2`, so `square_table.py` verifies it exactly. For a rotated square the half-extent is

```
h = (|cos theta| + |sin theta|) / 2,
```

and for a non-zero rational `theta` the cosine is transcendental. There is no exact algebraic word of the kind `placement.spinor` accepts.

The item's own verification model (`scripts/packlib.py`) defines the container side as the larger of the bounding-box width and height; it is translation-invariant. A frame therefore encloses each rotation in exact rational intervals:

* `c = [c_lo, c_hi]` encloses `cos theta`;
* `s = [s_lo, s_hi]` encloses `sin theta`;
* `u = (c, s)` and `v = (-s, c)` are the two orthonormal axes;
* `h = (|c| + |s|) / 2` is the axis half-extent;
* the exact quadratic checks confirm the frame is a rotation: the interval for `c^2 + s^2` contains 1, and the interval for `u · v = (-s)c + c s` contains 0.

The bounds come from the tree's own rational sine and cosine series (`transcendental.rational_cos_approx`, `rational_sin_approx`) at the shared depth `placement.BRACKET_DEPTH` (64 bits); no float is built anywhere. The stored coordinates and side are exact `Fraction` decimals. Containment and pairwise separation are interval SAT tests: a pair is apart when the lower bound of its best separating-axis gap is non-negative, overlapping when the upper bound is below zero, and ambiguous otherwise. The inner pair loop scales every exact bound to integers at a common denominator and rounds outward; the arithmetic remains exact `Fraction` at the frame boundary, with no float.

The frame is for verification and study, not a claim that the stored decimal angle is an exact algebraic word. The transcendental angle remains a rational input; the frame encloses its cosine and sine in rational arithmetic and names any undecided comparison rather than guessing. It reports both the bounding-width fit (the item's model) and whether the stored coordinates happen to sit inside `[0, L]^2` (an anchor check the item's model does not require).

## 2. The bar, declared before any measurement

| mark | what it claims |
|---|---|
| **F1** | Every one of the 555 rotated rows has a frame for every one of its squares: 295,465 squares, including 176,654 rotated cells, each with exact rational angle, centre and bounds; no row is dropped. |
| **F2** | Every frame passes the exact quadratic checks: the interval for `c^2 + s^2` contains 1 and the interval for `u · v` contains 0; 0 failures. |
| **F3** | Every pair of every rotated row is decided apart: all 100,834,333 pairs have a non-negative lower bound or are certified apart by an exact bounding-box prune; 0 overlaps and 0 ambiguous pairs. |
| **F4** | Every row's bounding width and height are bracketed exactly and compared with its stored side: all 555 fit the stored side within the item's clearance, and the rows whose stored coordinates need a translation into `[0, L]^2` are named separately. |
| **F5** | No float on the path: no float literal, no `float()` call, no inexact library and no float clock in the module (`module_float_sites` returns `{}`). |
| **F6** | The frame is reachable from the GLM: `tool rotated frame` gives the census, `tool rotated frame <n>` gives one row's frame with its exact bounds and verdict, and the English phrase routes reach them. |

**F4's wording was amended while the frame was built.** The first draft treated the stored side as the anchored box `[0, L]^2`, as definition 2 of the item might suggest. Row 994 showed that the supplied table's own verifier (`packlib.verify`) uses bounding width and height and never requires the origin anchor: row 994 is centred on the origin and its width equals its stored side. The mark now requires the width fit and reports the anchor as separate information. The amendment is recorded here rather than hidden.

The frame depth is the existing `placement.BRACKET_DEPTH` (64 bits), one definition shared with the packing bracket track. The full census is measured at that declared depth.

## 3. What the machine answers

One rotated row (row 5, the first rotated row):

```
row 5: the exact float-free frame at 64 bits holds 5 squares and 1 rotated
cells; separation ok, stored-box containment inside (translation needed:
False), width gap 0.000000000000, closest certified slack 0.000000000891;
quadratic checks ok; 10 pairs, 0 overlaps, 0 ambiguous.
```

The frame encloses a rotated square's direction instead of rounding it. Row 5's angle is `0.785398163397` radians, not π/4; its exact bounds at 64 bits are `[0.707106781186864527112664990243944449, 0.707106781186864527221085207492494892]` for the cosine and `[0.707106781186230521577206797822941181, 0.707106781186230521685627015071491624]` for the sine; the frame's quadratic check confirms `c^2 + s^2` contains 1 and `u · v` contains 0. The width gap is 0 to the printed places, and the stored-box containment is inside within the item's 10⁻⁹ clearance.

The full census via `tool rotated frame`:

```
the rotated rows' frame: 555 rows, 176654 rotated cells in 295465 squares
at 64 bits; separation True (100834333 pairs, 0 overlaps, 0 ambiguous),
quadratic checks True, stored-box outside rows 346 (translation is
reported separately). 5 of 5 module marks hold.
```

The 346 stored-box outside rows are not failures of the packing: their width fits the stored side, and a free translation puts them inside the box. The item's own model scores width and height, not the origin.

## 4. The measurement

`frame_report()` takes 175.5 seconds on this workspace with 4 workers and prints:

| mark | declared | measured |
|---|---|---|
| **F1** | 555 rows, 295,465 cells, 176,654 rotated cells, no row dropped | **Holds**: 555 rows, 295,465 cells, 176,654 rotated cells, 0 dropped |
| **F2** | every frame passes both quadratic checks | **Holds**: 295,465 frames checked, 0 failures |
| **F3** | every pair decided apart, 0 overlaps, 0 ambiguous | **Holds**: 100,834,333 pairs, 0 overlaps, 0 ambiguous; 90,918,851 skipped by the x-sweep; 9,915,482 inspected (3,147,242 x-pruned, 6,516,435 y-pruned, 251,805 SAT-checked); worst certified clearance lower bound `1.03380674903494631×10⁻¹³` (`0.000000000000103380674903494631`) |
| **F4** | width fits stored side, translated rows named | **Holds**: all 555 widths fit; width gap from `-0.0000000000000000001224181` (upper bracket rounding) to `0`; 0 width exceeds; 209 rows sit inside `[0, L]^2`, 346 need translation (including row 994 centered at the origin) |
| **F5** | no float site | **Holds**: `module_float_sites` returns `{}` |
| **F6** | tool and phrase routes reach the frame | **Holds**: `tool rotated frame row 5` answers; both phrase routes map to it; `test_rotated_frame.py` passes 9 tests |

F1, F2, F3, F4, F5 and F6 met: all six of the six declared marks hold.

**The side-gap correction, stated plainly.** The earlier bracket track (`PACKING_METHOD_STUDY.md` §8) measured `max(x + h)` and `max(y + h)` from the origin, not the bounding width and height. That made row 994 look as if the stored side were twice its extent (it is centred at the origin, from −15.97 to +15.97) and row 5 look 3.69×10⁻¹⁰ outside its side (it is translated by that hair; its width equals the stored side). The exact frame computes the proper width and height: every stored side equals its row's bracketed width/height to within 1.224181×10⁻¹⁹ (the upper bracket), and the only issue is that 346 rows are not anchored in `[0, L]^2`. Translation does not change any pairwise separation, containment as width/height or score. The old `certify_bracket` extent display is left as it was; the new frame is the authoritative reading.

## 5. What it leaves

* **The stored-side convention is now read correctly, but the anchor is still arbitrary.** The stored side is the bounding width/height, not an anchored coordinate origin. 346 rows need a translation into `[0, L]^2`; row 994 is centred on the origin. The frame reports both facts and judges neither translation as a defect. If a future consumer requires anchored coordinates, the translation is a single rational shift.
* **A transcendental angle has no finite algebraic word.** The frame is an exact rational enclosure, not an exact closed form. The 448 rows whose cells a naming test calls outside the word vocabulary still have exact bracket frames; a future exact field certificate for a particular construction is a different object.
* **What the machine can now do that it could not before:** build a frame for a rotated cell in `Fraction`, check its quadratic rotation identities exactly, decide containment and separation for any rotated row, answer the census and a row through `tool rotated frame` and `tool rotated frame <n>`, and learn from the 555-row reference set without a binary64 fallback. The full census is 175.5 s on 4 workers; a single row is milliseconds, so the answering path stays interactive.
* **What it does not give:** a proof that any packing is optimal, a search for a better packing, or an exact algebraic word for a transcendental angle. The authoritative table score remains `22.2084843954324771046923660249729295109987` within `1.767e-37` from `SQUARE_TABLE_STUDY.md`, with the stale metadata `score_true` noted separately.

## 6. Re-running it

```bash
PYTHONPATH=src python3 -m glm_universal.reasoning.rotated_frame
PYTHONPATH=src python3 src/GLM.py -q "rotated frame row 5"
PYTHONPATH=src python3 src/GLM.py -q "rotated frame"
PYTHONPATH=src python3 -m pytest src/glm_universal/tests/test_rotated_frame.py -q
```

*Last altered 16 December 2026 (the float-free frame built, the full 555-row census measured, and the translation/anchor correction recorded).*
