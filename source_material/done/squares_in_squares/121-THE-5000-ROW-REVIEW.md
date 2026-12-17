# 121 — The 5,000-row review: results, groups, repeated failures, and what the division-history geometry adds

*2 December 2026. Run 167. Instrument: `scripts/fivek_review.py` (`--write` →
`workspace/push/fivek_review.json`). Sources: `workspace/submission/table.json` + `submission.csv`
(n = 1..1000, scored) and `workspace/push/extended_table_5000.json` (n = 1001..5000, **our
constructions only**). This document reviews; it changes no row, and `submission.csv` is untouched.*

## 0. The one-paragraph answer

The delivered table was **555 beats and 445 ties for 22.209488272** (at that time): the beats carry **15.105728** and
the ties **7.103760**. Every tie is axis-aligned and every beat uses at least two direction classes, so
on this table the vacuum is exactly the single-class set (and one half of that is a theorem, §8). The
frontier is the band `r = 5..26` in `r = K² − n`; the 293 open ties are worth **4.6029**; the leader's
0.163635 is a **1 % side reduction across the beat rows**, not a set of records. The 1001..5000 window
adds 4,000 rows, **805 beats, all produced by 33 seeds through the exact closure**, and no new phase:
1,972 upper-half rows have no construction at all and 1,223 lower-half rows are untouched. The failures
repeat in five ways — wrong object, wrong region, wrong tool, representation limit, instrument defect —
and the catalogue's 30-row claim (**+0.008891**) was already 89 % banked by run 163 — 26 rows, 0.007940304 — so the residual **0.001004** was banked by runs 168–169 (the three number-field rows and n = 260). The attached
division-history investigation contributes one exact structural reading, one theorem that explains the
repeated relaxation failures, and no side law.

## 1. The delivered window, decomposed

`fivek_review.py §1`, exact side comparison at the study's 1e-8 margin; the score is a 40-digit
`Decimal` sum.

| quantity | value |
|---|---:|
| rows | 1,000 |
| beats over `⌈√n⌉` | **555** |
| ties at `⌈√n⌉` | **445** |
| score, beats | **15.105728** |
| score, ties | **7.103760** |
| score, total | **22.209488272** (12 dp: 22.209488272266) |
| rows with every recorded angle exactly 0.0 | **445** |
| axis rows that beat the grid | **0** |
| beats with all angles 0.0 | **0** |

The tie half of the score is not zero because a grid row at `n = K² − r` has side `K > √n`: the ties
are *at* the grid side, not at the area wall. The score is therefore a sum of two different things —
`7.10` of "we are at the grid and the grid is above the area bound", and `15.11` of "we are below the
grid". Only the second half can be attacked by a construction; the first half can only be attacked by a
record at that row.

## 2. The frontier, recomputed

`r = K² − n`, `K = ⌈√n⌉`: how far below the next perfect square the count sits. Beaten / total:

```
r=0:0/31   r=1:0/30   r=2:0/30   r=3:0/29   r=4:1/29   r=5:1/28   r=6:2/28   r=7:2/27
r=8:3/27   r=9:3/26   r=10:5/26  r=11:5/25  r=12:7/25  r=13:7/24  r=14:8/24  r=15:8/23
r=16:10/23 r=17:10/22 r=18:12/22 r=19:12/21 r=20:14/21 r=21:15/20 r=22:16/20 r=23:17/19
r=24:18/20 r=25:18/19 r=26:19/19 r=27:18/18 r=28:18/18 r=29:17/17 r=30:17/17
```

`r ≥ 27`: **342/342 beaten**. This reproduces doc 114's table bucket for bucket except **`r = 12`,
which is 7/25 now and was 6/25 then** — the extra row is **n = 132**, imported by run 163
(`house163:n132`, 11.9760483946 against K = 12). So the only difference between doc 114's frontier and
today's is the house import, which is the free cross-check that this instrument reads the current table.

The reading is the one doc 114 established: `r ≤ 3` is dead (area bound plus proof), `r ≥ 27` is
finished, and the live band is `r = 5..26`, where the beat rate climbs monotonically. What matters for
this review is the *shape* of the climb: it is almost exactly one beat per r-step, i.e. **one new row per
band position**, not a family breakthrough. The table is a staircase of individual records.

Per band (`k: beat/tie`), 1..1000:

```
1:0/3    2:1/4    3:2/5    4:3/6    5:4/7    6:5/8    7:6/9    8:7/10   9:9/10   10:10/11
11:11/12 12:13/12 13:14/13 14:15/14 15:16/15 16:17/16 17:19/16 18:20/17 19:21/18 20:23/18
21:24/19 22:25/20 23:27/20 24:28/21 25:30/21 26:31/22 27:32/23 28:34/23 29:35/24 30:36/25
31:37/3
```

Each band's ties are the five proved rows (`r = 0..4`, by the published proofs) plus the live-band rows
(`r = 5..26`) not yet beaten; everything else is beaten. Band 31 shows only 3 ties because the window
ends at n = 1000 and its live-band rows happen to be beaten.

## 3. The 1,001–5,000 window: what it is, and what it is not

**It is not a record table.** Its `L` is the best side *we have constructed*, and every row without a
construction stands at the grid. Reading its beat rate as difficulty, or its depth sum as a score, would
be reading our own effort rather than the landscape. `fivek_review.py §5`:

| quantity | value |
|---|---:|
| rows | 4,000 |
| beats | **805** |
| ties at grid | **3,195** |
| sum of depth `L/√n − 1` | 36.1851 (mean 0.009046) |
| beat depth | median **1.22·10⁻²**, min 7.10·10⁻³, max 2.89·10⁻² |
| **seeds** (non-grid, non-closure) | **33** — 29 Göbel `a·b` designs + 4 catalogue rows |
| closure parents / closure rows | **31 / 772**, median run **23**, longest **59** |
| lower-half rows (`j = n − k² ≤ k`) | 2,028, of which **805** beaten |
| upper-half rows (`j > k`) | **1,972, of which 0 beaten** |
| beat `r` range | **36..140** (none below 27) |

Three facts follow.

1. **The window is a leverage test, not a frontier map.** 33 seeds, extended exactly, cover 772 rows.
   That is the closure lever doing what it is supposed to do: one certified base opens a diagonal. The
   median run is 23 rows per seed, the longest 59.
2. **Every beat is in the lower half of its band** (`j ≤ k`, equivalently `r ≥ k+1 ≥ 32`), which is the
   region the 1..1000 table already beats completely. The upper half — 1,972 rows, 49 % of the window —
   has **zero** constructions. This is the same phase boundary doc 08 named in 2026-11-17 ("the
   uncovered 47 % is the upper half of every band"), now measured at 4,000 rows: it has not moved.
3. **The `r ≥ 27 ⇒ beaten` rule does not scale.** In 1..1000, all 342 rows with `r ≥ 27` are beaten; in
   1001..5000, all 2,028 lower-half rows have `r ≥ 32` and only 805 are beaten. The rule was an artifact
   of the small window, where `r ≥ 27` only occurs near the bottom of a band. The scale-invariant
   statement is the half-band one: **`j ≤ k` is where constructions live, `j > k` is where they do not**.
   Even inside `j ≤ k`, only 40 % of the extended window is covered, because coverage needs a seed.

## 4. The five groupings that actually separate the data

**(a) Status.** 555 beats / 445 ties. Useful, but it is a score partition, not a structural one.

**(b) `r = K² − n`.** The frontier variable (§2). It separates proved-dead (`r ≤ 4`), live (`5..26`) and
finished (`≥ 27`) — but only inside 1..1000 (§3.3).

**(c) Direction-class census `e`.** Group the squares of a pose by angle mod π/2; `e` is the sorted list
of class sizes, `c = |e|` the number of classes. This is the grouping the attached investigation
supplies (§8). Measured on the delivered table:

| `c` | rows | of which beats |
|---:|---:|---:|
| 1 | **445** | **0** |
| 2 | 109 | 109 |
| 3 | 24 | 24 |
| 4 | 11 | 11 |
| 5 | 8 | 8 |
| 6 | 6 | 6 |
| 7 | 1 | 1 |
| 8 | 2 | 2 |
| 9 | 7 | 7 |
| ≥ 10 | 387 | 387 |

The split is perfect: **`c = 1` ⇔ tie and `c ≥ 2` ⇔ beat**, on this table. Half of that is a theorem
(§8); the other half is the delivered poses. Among the 555 beats, `c` has median **49** (q1 4, q3 120,
max **898** at n = 998).

**(d) Source / lever.** The ledger's `src` label names the instrument that produced the row:

| label | rows | note |
|---|---:|---|
| `grid` | 456 | **11 of these are not grid poses** (see §6e) |
| `mishapolk` | 207 | run 30 register import, −0.173983 |
| `chain3` | 88 | exact chain filling |
| `exact` | 77 | exact SVG certificates |
| `run18-frontier` | 54 | community register |
| `gobel2` | 34 | Göbel strip, two-parameter |
| `house163` | 26 | house records, run 163 |
| `gobelS` / `gobel3` | 18 / 2 | Göbel variants |
| `removal` / `closure` | 18 / 18 | removal closure / L-extension |
| `aux` | 2 | auxiliary |

**(e) Certification status.** These sets overlap and must not be added:

| set | rows | doc |
|---|---:|---|
| proved optimal (152 ties + 4 below-grid) | **156** | 114 |
| imported exact certificates | 31 | 116, 163, 168–169 |
| frozen-angle certificate union (max n = 534) | 213 valid + 31 imported = 244 | 118/119, 121, 122 |
| rational-spinor subfamily legal at own side (`q ≤ 1000`) | 453 (445 axis + 8 tilted) | 120 §8.2 |
| one-band-above chain parents | 6 | 120 §8.3 |

The open remainder is the 293 open ties (4.6029) plus the beat rows outside the current certificate
union. The re-tally (`cert_tally.py`, D3) is **244 of 555**: 213 frozen-angle certificates still valid
at the delivered side (243 issued; 30 stale), plus 31 imported exact rows, disjoint. The other **311**
beats rest on the decimal CSV alone. Run 170 added 12 certificates (the lowest-n open beats and the open
`c = 2` rows) and re-rendered the 29 witnessed imports at 2e-10 (report 122). Doc 119's 231/554 was never a union with the 27 imports — those 27 were among the 231, and
their certificates went stale when the house import moved their sides.

## 5. Methods, and what each actually yielded

| method | record | yield |
|---|---|---|
| Source import — Mishapolk register (run 30) | 207 rows, verified bounds at all 1000 n | **−0.173983**, the largest move in the project |
| Source import — house records (run 163) | 27 rows, exact certificates | **−0.007940304** (22.217428576 → 22.209488272) |
| Source import — de Winter `n = 90` (run 140) | 1 row, exact rational certificate | **−0.000628** |
| Catalogue re-read (run 159) | 30 rows where the published bound is above ours | 26 rows banked by run 163 (0.007940304); 4 rows banked by runs 168–169 (0.001003854); n = 260's run-163 refusal was a 1e-9-inflation artefact |
| Analytic families — Göbel strip, diamond+staircase | 34 + 18 + 2 rows; 17 + 5 family finds | rows, not score moves |
| Removal closure + L-extension | 18 + 18 rows in 1..1000; **772 rows above 1000 from 31 parents** | the multiplier, not the seed |
| Chain (`chain3`) | 88 rows, exact staircase law | 414 staircase rows total; 6 one-band-above |
| Exact gate | every shipped row; 500,500-row CSV round trip | the score is legal at all |
| Frozen-angle certificate | 213 valid + 31 imported = 244 rows | proof coverage, no score |
| Rational-spinor subfamily | 453/1000 | a construction class, no promotion |

**Every score move since run 9 has been an import.** No analytic family, carrier, solver or search has
moved a row in that time. That is not a failure of effort; it is the measured shape of the problem
(§6a–c). The closure and chain levers multiply an import across rows; they do not create one.

## 6. The failures, by cause

**(a) The wrong object.** Every carrier built to reproduce the delivered two-class beats fails its entry
test: block-bedded **19/110** (a FAIL by one), sparse seam **2/110**, shared box **0/110**. The reason is
measured, not guessed: the delivered two-class rows are each **unions of lattice translates** (the
larger class spans 4–54 domains), not single lattices or blocks, so a whole-block carrier is modelling
the wrong object. The beat probe then closed
the family arithmetically: **949,243 trials, 0 beats**. Four instruments were also found accepting poses
without their count (run 147) — no published number moved, but the lesson is that the instruments fail
silently more often than the mathematics does.

**(b) The wrong region.** Every scalable family lives at large `r`: the L-band construction covers
`r ≥ 8√K + 21` (66 at K = 32), while the 293 open ties sit at `r = 5..26`. The composite family,
motifs (33,074 + 36,043 candidates), shared box and interleaved boundary (270,000 placements) all return
**0 beats** for the same reason: they are aimed at the region the table already beats. A family cannot
win a row it cannot reach.

**(c) The wrong tool.** A float QP reached **2·10⁻¹²** of penetration and the exact gate refused it; the
exact snap then *raised* the residual on 18 of 20 rows. The regularizer's own gate fails: n = 127 passes
criteria 1–2 and fails 3, n = 132 fails with `separation did not converge`. The anneal passes at n = 5
and 10 only after structural moves, and jams at `2.5·10⁻²` at n = 39 against a `10⁻⁵` line. The boundary
is stated in doc 120 §6 and has not moved: **exact objects are cheap to decide; exact searches are not.**
The attached document supplies the *reason* this is structural rather than caution (§9d).

**(d) The representation limit.** Rational spinors certify 445/445 axis rows and **8/555** tilted rows at
`q ≤ 1000`; the other 547 miss by a median **5.2·10⁻⁸** (max 7.1·10⁻⁵). A tenfold larger denominator
bought 3 rows and cut the median overshoot 200×, which is the signature of a representation limit, not a
search budget. The delivered tilted poses are not near small-denominator directions — the
Lindemann–Weierstrass corollary (doc 120 §8.1) says they cannot be, at their recorded angles.

**(e) The instrument defect.** Four were found and repaired in runs 145–147 (count not tied to `n`,
`quick_ok` bypassing the gate, a closed-form beat count with no pose built, a side written without its
count). A fifth is live and harmless today: **11 rows labelled `grid` are not grid poses** — n = 90
(de Winter, 13 distinct angles), 423, 465, 556, 604, 655, 707, 761, 818, 876, 936, with 13–331 distinct
angles. The label is stale, the score is unaffected, and `record_guard` does not test it. A one-line
assertion (`src == "grid" ⇒ every angle 0`) would have caught it.

**(f) The stale source.** 30 catalogue rows where the world improved after our snapshot, worth 0.008891 in all -- 26 already banked by run 163 (0.007940304), the other four banked by runs 168–169 (0.001003854: three number-field rows and n = 260, whose run-163 refusal was a render-inflation artefact, not a score floor);
17 survey drifts between the PDF and the live table, 0 transcription errors. This is a *maintenance*
failure, and it is the only certain gain on the board.

## 7. What the attached investigation establishes

"Division histories as geometric traces" is about the factorisation `N = ∏ pᵢ^{eᵢ}`, not about
packings. Its results, as I read them:

1. A history is a monotone path in the box `[0,e₁]×…×[0,e_k]`; there are `M = (Σeᵢ)!/∏eᵢ!` of them, all
   of length `Σeᵢ` (§2).
2. The deformation graph (adjacent unequal steps swapped) has `E = (M/n)·Σ_{i<j} eᵢeⱼ` edges — verified
   on 12 exponent vectors and reducing to the permutohedron's `n!(n−1)/2` when all `eᵢ = 1` (§9).
3. Its 2-cells are commutating squares and braid hexagons, with closed-form counts in `M, n` and the
   power sums `P₂, P₃, P₄` (§12–13).
4. For distinct primes the object is the Cayley graph of `S_n` in the weak Bruhat order (permutohedron);
   for repeated primes it is the **parabolic quotient** `S_n/(S_{e₁}×…×S_{e_k})` (§14).
5. That quotient is an **evenly-sheeted fiber bundle of degree `∏eᵢ!`** at every cell dimension checked —
   vertices, type-changing edges and genuine 2D faces (§15).
6. Weighted length is invariant (`log N`), while "area under the remaining-value curve" varies and is
   **exactly uncorrelated** with bendiness (§16).
7. The naive weight-polytope over-connects the space, and for mixed exponents the flip graph is
   **non-planar** — `(2,2,1)` is 30 vertices / 48 edges and cannot be a convex polytope's skeleton. So
   the mixed-exponent object is not a polytope, and no Euler/facet count can close (§11, §17).
8. Total face count is the ordered Bell number at every `n` checked (§8).

Points 1–8 are internally cross-checked by at least two methods each. None of them is a statement about
unit squares in a square.

## 8. The dictionary, and the one exact equivalence

| investigation | this table |
|---|---|
| prime `pᵢ` | **direction class** (an angle mod π/2: axis, 45°, a `Q(√k)` word, a rational spinor) |
| exponent `eᵢ` | number of squares in that class |
| factorisation `N = ∏pᵢ^{eᵢ}` | **class census** `e` of a pose |
| division history | a **build order**: the order in which classes are laid down |
| `M` | number of class-words with that census |
| fiber `∏eᵢ!` | label permutations inside the classes |
| all `eᵢ = 1` (permutohedron) | one square per class (a "generic" pose) |
| repeated `eᵢ` (parabolic quotient) | a pose with several squares at the same angle |
| mixed exponents, provably not polytope graphs | every beat is mixed-class; the doc proves `(2,2,1)` and `(2,1,1,1)` are not polytope graphs |

**Proposition (exact).** A pose with one direction class cannot beat the grid.
*Proof.* Rotate the container by minus that angle: the pose becomes an axis-aligned packing of `n` unit
squares in a square of the same side `L`, with every centre in `[½, L−½]²`. Partition that range in each
axis into `⌊L⌋` intervals of length at most 1 (possible because `L − 1 ≤ ⌊L⌋`). Two centres in the same
x-interval and the same y-interval differ by less than 1 on both axes, so their unit squares overlap in
their interiors; hence at most one square per cell and `n ≤ ⌊L⌋²`. If `L < K = ⌈√n⌉` then
`⌊L⌋ ≤ K−1` and `n ≤ (K−1)² < n`, a contradiction. Hence `L ≥ K`. ∎

**Table fact (instrument, exact zero test).** All 445 grid rows have every recorded angle exactly `0.0`;
all 555 rows below the grid have at least one nonzero angle. So `c = 1` exactly on the ties and `c ≥ 2`
exactly on the beats: **the vacuum is the single-class set.** The forward direction is the proposition;
the converse is a fact about the delivered poses, and it is the cleanest structural statement in the
table.

This is the sense in which the investigation "anchors" the squares: a packing is a word over direction
classes, the vacuum is the one-letter word, and every record is a genuine multiset word. It is a
classification, not a construction.

## 9. What transfers, measured

**(a) The census as a grouping key — yes.** §4c is a real partition (perfect on beat/tie), and it is the
right column to add to the ledger: `(n, L, c, e, M, F)`. For the 555 beats the medians are
`c = 49`, `log₁₀ M = 295.3` (min 0.7), `log₁₀ F = 791.2`; the instrument computes the doc's edge law
`E = (M/n)Σeᵢeⱼ` for every row and asserts its integrality, which holds on all 1,000 censuses.

**(b) The census as a depth predictor — no, measured.** Correlation of depth with `c` over the beats is
**−0.323**; inside the 109 two-class rows, correlation of depth with the minority fraction is **+0.173**.
Both are weak, and the second is the wrong sign for the natural "more tilt, more gain" story. So the
census groups rows but does not rank them: use it to select *which* rows to look at, not to predict how
much is there.

**(c) The fiber degree as an orbit count — only with care.** `F = ∏eᵢ!` is the number of labelled
class-words per multiset word (the doc's covering degree). For the 445 axis rows `M = 1` and `F = n!`:
the label space is `n!` copies of one word, which is exactly the redundancy of any "which square goes
down first" enumeration of a grid row. But the *pose's* symmetry group is smaller than `F` whenever
same-class squares sit in different positions, so `F` is an upper bound on the orbit factor, not the
factor. The operational rule is: quotient by the stabiliser you can exhibit, never by `F` blindly.

**(d) The non-planarity theorem — this is the valuable transfer.** The doc proves that some
mixed-exponent flip graphs are **not polytope graphs** — `(2,2,1)` is 30 vertices / 48 edges and cannot
be the skeleton of a convex 2-polytope — and that the failure is structural, not a miscount. The table's
beats are **all** mixed-class (§8), so the class of objects a convex relaxation would model contains
provably non-convex members. A *general* relaxation of the mixed-class legal set therefore cannot be
sound. The repeated failure here — the QP at `2·10⁻¹²` and the LP screens of doc 119 §11–12 — is not bad
luck or insufficient precision; it is the expected behaviour of a convex method applied to a class that
is not convex in general. The exact gate is not caution; for this class it is the only correct arbiter.

## 10. What does not transfer

* **No side law.** The investigation's `N` is multiplicative and its invariants are `log N`; `L` is a
  length and the objective is `L/√n`. Nothing in the document maps a factorisation to a side, and the
  prime arithmetic has no metric role in a packing.
* **The length invariant is trivial here.** "Every history of `N` has length `log N`" becomes "every
  build of a pose has the same side" — true and useless for search.
* **Bendiness/AUC independence is about orders, not poses.** It compares two statistics of the orderings
  of a *fixed* factorisation. A pose has no canonical build order, so the pair is not a pose statistic
  without first choosing an anchor order — which is the thing we lack.
* **The face counts and Fubini identity are counts of a word complex.** They do not bound, rank or
  generate packings. Using them as a search budget would be a category error; `M` is astronomical
  (median `10²⁹⁵`), so the "history space" is a descriptor, never an enumeration.

## 11. Direction, ranked

**D1 — Bank the catalogue's residual. +0.001004, done (runs 168–169).** No search, no new mathematics:
26 of the 30 rows were already banked by run 163 (0.007940304, which this review had double-counted as
unclaimed); run 168 banked the three number-field rows (n = 179, 202, 263) and run 169 banked n = 260 at
a 2e-10 render inflation (run 163's refusal was a side-margin miss, not a score floor). Falsifier: the
live table no longer shows those improvements.

**D2 — Attack `r = 5..12` as a defect problem, not a family problem.** A row at `r ≤ 12` is a `K×K` grid
with `r` cells missing; a record there is a pose that absorbs a 12-cell defect inside `K − ε`. That is a
finite combinatorial object (which cells are removed, and how a shear absorbs them), and it is the only
description under which the target is small. Every family built so far is aimed at large `r` (§6b), and
the L-band construction reaches only `r ≥ 8√K + 21`; no known family is aimed lower. Cost: high; the
right first step is one hand-built sentence at n = 111 or 112, certified, not another sweep. Falsifier: a
proof that no shear absorbs fewer than `8√K + 21` cells — which would close the band and move the target
upward.

**D3 — Finish the certificate ledger.** Re-tallied after run 170 (`cert_tally.py`, ledger
`workspace/push/cert_tally.json`): **244 of 555** beats carry a certificate — **213** frozen-angle
certificates still valid at the delivered side (243 issued; 30 stale), plus **31** imported exact rows,
disjoint (the 30 stale frozen certificates are exactly the rows the imports replaced: the 26 house rows,
n = 179, 202, 263 and n = 260). **311** beats rest on the decimal CSV. Max certified n = **534**
(frozen), 332 (imported). Run 170 certified a declared 12-row tranche (`frozen_opt --rows`: the lowest-n
open beats 419–423, 457 and the open c = 2 rows 486, 489, 493, 530, 531, 534), 12/12. Extending the
union is a certainty gain (C1/C3), not a score gain. Cost: one LP per row, 6–12 s; the instrument exists
(`frozen_opt --rows`, `snap_certify`, `pythagorean_certify`).

**D4 — Index by census and use it to choose targets.** Add `(c, e, M, F)` to the row ledger; target the
109 two-class rows first (smallest mixed object), then `c = 3` (24 rows). Do **not** rank by `c`: the
correlation is −0.32 (§9b). Cost: one instrument column.

**D5 — Add the stabiliser/orbit check.** Before any enumeration, compute the pose's symmetry order (D4
of the container × equal-class squares whose positions are also exchanged) and require the enumeration's
reported count to divide by it. This is the class of defect runs 145–147 kept finding. Cost: low.

**D6 — Keep every relaxation a proposal.** The planarity theorem (§9d) says the mixed-class legal set is
not a polytope; a QP/LP may suggest, the exact gate decides. Written into the promotion rule, this is
already the practice; the theorem makes it a reason rather than a habit.

Also: fix the `src` label on the 11 rows (§6e) and add the assertion, so the source table can be read as
a construction census.

## 12. Reproduction

```bash
python3 scripts/fivek_review.py --write     # ~3 s; prints §1–§5 and writes fivek_review.json
```

Inputs: `workspace/submission/table.json` (delivered), `workspace/push/extended_table_5000.json`
(construction census). The instrument decides beat/tie in `Fraction` at the 1e-8 margin, the axis test
by exact `theta == 0.0`, and the score in 40-digit `Decimal`; the class census is a 1e-9 screen and is
labelled as one. `workspace/push/fivek_review.json` carries the per-row census for all 1,000 rows
(`n, c, e, log10M, log10F, E, depth`) so later work can index by it without recomputing.

## 13. What would change this review

1. A certified beat at `r ≤ 12` — it would move the frontier for the first time since the current band was
   named, and it would falsify the premise that no known family reaches the band.
2. A carrier that passes its entry test at ≥ 20/110 — it would falsify §6a's "wrong object" diagnosis.
3. An exact certificate for a `q > 1000` tilted row — it would falsify §6d's representation limit.
4. A census functional with `|corr(depth)| > 0.6` — it would make §4c predictive rather than descriptive.
5. A catalogue re-fetch that moves more than the 30 known rows — it would make D1 a larger, still-certain
   gain.
