# 128 — The exact system definition: 2D square packing from spinor to certificate

Run 176 · 2026-12-03 · governed by `DIRECTORS-NOTE.md`

**Milestone checkpoint.** Score **22.208484395** over 1,000 rows: **555 beats**, **445 grid ties**,
**244 of the 555 beats carry a standalone exact certificate**. `submission.csv` and the root
`WHITEBOARD.md` are untouched. This document is the canonical definition of the system those numbers
describe: what a legal state is, how the exact predicates are built, how solutions are constructed and
bracketed, how the 1,000 rows are organised, and what the last 175 runs established as law versus what
they merely failed to find.

> **Reading order.** §1 is the algebra; §2 is the planner and the regime taxonomy; §3 is the three
> structural laws; §4 is what transfers to exact-provenance computation and the GLM; §5 is the visual
> showcase; §6–§7 are the ledger and the reproduction. Every number in §2 and §3 is computed by
> `scripts/synthesis_census.py` from the delivered CSV and `table.json`, not asserted from memory.
>
> **Run 177 update.** The counts below are now *enforced*: `synthesis_census.EXPECTED` records this
> document's twelve checkpoint entries and `record_guard` **R5** re-derives them from the CSV on every
> guard call (and the census asserts the fast path equals the full census). Report 129 also closes the
> composite channel for three families with a defect-budget theorem: 1,306,998 replication and tiling
> constructions beat **0 of the 293 open ties**. Nothing in §2 or §3 changed.

---

## 0. The definition in one paragraph

A packing is a finite set of unit squares, each given by a centre `(x_i, y_i)` and a spinor
`u_i = (c_i, s_i) = (cos θ_i, sin θ_i)`. Legality is two families of predicates: **containment** in a
square of side `L`, which is two interval inequalities per cell, and **separation**, which is a four-way
disjunction of interval inequalities per pair (the separating-axis theorem). When every spinor is a
**rational** point of the unit circle — `(c, s) = ((q² − p²)/(p² + q²), 2pq/(p² + q²))` for integers
`p < q` — both families are rational linear inequalities in the centres and `L`, so a fixed choice of
separating axis per pair makes the feasible set a rational polytope and its optimal `L` a rational
number carried by a sign-test certificate. Variable spinors destroy that convexity but not the
certification: an arbitrary decimal pose is certified by a rational interval enclosure
(`interval_verifier.py`), and a pose whose angles are rational-tangent is certified in its own field
(`snap_certify.py`, `field: "Q"`). The 45° corner is the one case that leaves `Q` and it leaves it in the
cheapest possible way, by `√2` (`qsqrt2.py`). The reduction from "pack squares" to "decide a rational
linear system" is therefore a **pipeline with a convergent residual**: construct at exact spinors,
snap, bracket, polish at fixed angles, then decide with the exact gate — not a claim that minimal
packings are rational (they are not: `n = 39` needs a degree-5 field).

---

## 1. (a) Exact algebraic formulation and the reduction process

### 1.1 The state

**Definition 1 (state).** For `n ≥ 1`, a state is `S = ((x_i, y_i, θ_i))_{i<n}` with
`x_i, y_i, θ_i ∈ ℝ`. Write

```
u_i = (c_i, s_i) = (cos θ_i, sin θ_i)      v_i = (−s_i, c_i)
h_i = (|c_i| + |s_i|) / 2                  (the axis half-extent of cell i)
```

Cell `i` is the closed set `Q_i = { c_i + α u_i + β v_i : |α| ≤ ½, |β| ≤ ½ }`, a unit square. A state is
**legal at side `L`** iff `Q_i ⊆ [0, L]²` for every `i` and `int Q_i ∩ int Q_j = ∅` for every `i < j`.

**Definition 2 (side).** `L(S) = max(W(S), H(S))` with
`W = max_i (x_i + h_i) − min_i (x_i − h_i)` and `H` the same in `y`. `L(S)` is the smallest axis-aligned
square that contains `S`; it is exactly `max` of two affine functions of the centres.

### 1.2 The two predicate families

**Proposition 1 (containment is two interval tests).** `Q_i ⊆ [0, L]²` iff

```
h_i ≤ x_i ≤ L − h_i        and        h_i ≤ y_i ≤ L − h_i .
```

*Proof.* The projection of `Q_i` on the `x` axis is the interval `[x_i − h_i, x_i + h_i]`, because the
extreme `x` value over the square is attained at a corner and equals `x_i ± (|c_i| + |s_i|)/2`. An
axis-aligned box contains a set iff it contains both coordinate projections. ∎

**Proposition 2 (separation is a four-way disjunction).** For `i ≠ j`, `int Q_i ∩ int Q_j = ∅` iff there
is a `q ∈ {u_i, v_i, u_j, v_j}` with

```
| (c_j − c_i) · q |  ≥  h_i(q) + h_j(q),        h_i(q) = ( |u_i·q| + |v_i·q| ) / 2 .
```

*Proof.* Two convex polygons are disjoint (up to boundary contact) iff some edge normal of one of them
separates them; the edge normals of a square with frame `(u, v)` are `±u, ±v`, so the candidate set is
the four axes above. The projection of `Q_i` on a unit `q` is an interval of half-width
`h_i(q)` centred at `c_i·q`; the two projections are disjoint iff the centre distance exceeds the sum
of the half-widths. ∎

Both propositions are **exact sign tests** in the field generated by the spinors: no arctangent, no
square root, no epsilon. `qsqrt2.gate(state, words, cls)` returns `ok`, `L`, `clearance` (the worst
pair's best-axis slack), `contacts` (pairs at exactly zero slack) and `violations` (pairs whose best
slack is negative), all in `cls`. `clearance ≥ 0` is the legality test; `clearance == 0` means an exact
contact.

**Corollary 1 (fixed spinors give a rational LP).** If every `(c_i, s_i)` is rational, then for fixed
`L` both families are rational linear inequalities in `(x_i, y_i)`. Choosing one separating axis per
pair turns the disjunction of Proposition 2 into a conjunction, and the feasible set is a rational
polytope. Minimising `L` over it is a rational LP: the optimum is attained at a vertex (a rational
point) or the system is infeasible/unbounded, and either verdict is a finite sign test. This is the
sense in which the system "reduces towards exact rational linear/bilinear inequalities": **linear** at
fixed spinors, **bilinear** only through `L·(c_i, s_i)` when the spinors are variables.

### 1.3 The spinor alphabet

**Definition 3 (rational spinor).** For `t = tan(θ/2) ∈ Q`,

```
c = (1 − t²)/(1 + t²)        s = 2t/(1 + t²)        c² + s² = 1 identically.
```

With `t = p/q` in lowest terms (`p < q`), the project's normal form is

```
(c, s) = ( (q² − p²)/(p² + q²), 2pq/(p² + q²) ),      gcd(p, q) = 1 .
```

Two identities are used constantly:

```
c² + s² = ((q²−p²)² + (2pq)²)/(p²+q²)² = 1
c + s   = 1 + 2p(q − p)/(p² + q²)  ≥ 1,   equality only at the degenerate p = q.
```

The second is the exact content of the strip-footprint law (§3.3): a tilted cell's axis footprint is
`c + s ≥ 1`, so it can never be squeezed into a sub-unit margin.

**Where `√2` enters.** `θ = 45°` needs `t = tan 22.5° = √2 − 1 ∉ Q`. That single case is why the field
tower exists: `qsqrt2.Q2` is `a + b√2` with `a, b ∈ Q`, and `exact_field.Quad(d)` generalises it to
`Q(√d)`. The zero test is exact (`sign(a + b√2)` compares `a²` with `2b²` in the mixed-sign case), so a
45° contact is decided by integers. The 45° rows are exactly of this kind: `n = 5` and `n = 10` have the exact optima
`2 + ½√2` and `3 + ½√2` (delivered with the 1.3e-9 render pad, `2.707106782448` and
`3.707106782648`), both in `Q(√2)`.

### 1.4 The reduction pipeline

The system is not solved by one algorithm; it is solved by a five-stage pipeline whose last stage is a
decision and whose earlier stages are allowed to be approximate **because** the last stage is not.

| stage | instrument | what it produces | exact? |
|---|---|---|---|
| 0. construct | `parametric_tiling.py`, `block_bed.py`, `seam_carrier.py`, `interleaved_boundary.py` | a layout from a word (block × strip × diamond) with an **integer-exact** bounding box `L_num/d` | yes by construction |
| 1. snap | `snap_certify.py` | nearest rational spinor `t = p/q`, `q ≤ 32`, written as a `field: "Q"` frame | yes after the snap; the snap itself changes the pose |
| 2. bracket | `interval_verifier.py`, `tilt_audit.py` | rational enclosure of `cos θ`, `sin θ` and `abs(sin 2θ)` for the **delivered decimal** angles (Machin π, Taylor series with rational tails, `EPS = 1e-45`) | enclosure, not a point |
| 3. polish | `regularize.py`, `pocket_insert.py` | fixed-angle LP/SLP over centres at `L`, worst-pair Fraction repair | LP with rational data → rational vertex |
| 4. decide | `qsqrt2.gate`, `verify_certificates.py`, `snap_certify` | `ok`, `clearance`, `contacts`, `violations` — and for a promoted row a standalone `galois-certificate/1` | yes, tolerance-free |

**What the pipeline claims.** Each stage strictly reduces the residual (snap removes the angle
freedom; the LP removes the centre freedom; the gate removes the arithmetic error), and the final
stage is a sign test, so a promoted pose carries a proof rather than a measurement. **What it does not
claim.** (i) That minimal packings are rational: `n = 39`'s optimum `6.81072208306864` is a degree-5
Galois pose (Schadt 2026, `S5`; doc 113), so no rational word reaches it. (ii) That snapping is
faithful for an arbitrary pose: a spinor with `q ≤ 32` quantises to about `1e-3` rad, which is
`1.5e-2` of slop at `k = 15` — run 154 measured exactly that, and it is why a proposal good enough to
survive the snap must already be a word construction. (iii) That a fixed-angle LP can reach a target
the pose's branch does not contain; that is the flip-graph barrier of §3.2.

**Why the bracket is needed at all.** 448 of the 1,000 delivered rows have no exact degree-2 word at all
(doc 108), so they have no rational spinor to snap to. For those the exact statement is an enclosure: `interval_verifier`
decides a predicate whenever its rational interval is one-sided and reports an ambiguity otherwise. The
published audit over all 1,000 rows (doc 99) found **0 ambiguous decisions** with `EPS = 1e-45`, which is
what makes the "0 overlap" claim meaningful on the decimal CSV rather than a float assertion.

---

## 2. (b) The cascade family planner and the regime taxonomy

### 2.1 Deficit coordinates and removal closure

**Definition 4 (deficit).** For row `n`, `K(n) = ceil(√n)` (exact by `isqrt`) and `r(n) = K² − n`. `r` is
the number of unit cells missing from the `K × K` grid. `r = 0` is a perfect square; `0 < r < 2K − 1`
keeps `n` inside band `K`.

**Proposition 3 (removal closure).** If a legal state with `N` cells has side `L`, then for every
`n ≤ N` the first `n` cells are legal at side `≤ L`.

*Proof.* Dropping cells cannot create an overlap, and `L(S) = max` over two affine functions of the
remaining centres, so it cannot increase. ∎

This is the cascade: a construction at `N` is an upper bound for **every** row below it, and the planner
keeps the suffix minimum `f(n) = min_{N ≥ n} L(N)`. `parametric_tiling.sweep` implements exactly that
suffix minimum; `closure_apply.py` and `cascade*.py` do it on the delivered table. The consequence for
score is asymmetric: a breakthrough at `N` propagates to every `n ≤ N`, so its value is
`Σ_{n≤N} ΔL/√n`, which is dominated by the small rows. A construction that improves a large row in
place is worth `ΔL/√n`; the same side at a small row is worth far more.

### 2.2 The three regimes, measured

`scripts/synthesis_census.py` reads the delivered CSV, decides each row's `(K, r)`, side and
orientation classes, and verifies the table's `L` against the pose's own side (`max |L − extent| =
3.56e-31`, so the numbers below are the delivered pose's). The partition is exact and covers all 1,000
rows:

| regime | `r` | rows | beats | ties | locked ties | open ties | score in the regime |
|---|---|---:|---:|---:|---:|---:|---:|
| **Proved Grid Lock** | `0..4` | 149 | 1 | 148 | 148 | 0 | 2.556334846 |
| **Open Frontier Band** | `5..26` | 509 | 212 | 297 | 4 | **293** | 12.858207539 |
| **Saturated Multi-Class Band** | `27..62` | 342 | **342** | 0 | 0 | 0 | 6.793942010 |
| total | | **1000** | **555** | **445** | **152** | **293** | **22.208484395** |

The four locked ties inside the frontier band are the catalogue-proved rows `n = 44, 59, 76, 95` (the
`r = 5` family `s(k² − 5) = k`, catalogue `status: proved`). The single beat in the grid-lock regime is
`n = 5` (`r = 4`, `L = 2 + ½√2`), the smallest row where a tilt pays. So **156 proved-optimal rows**
= 152 locked ties + 4 below-grid proved optima (`n = 5, 11, 17, 19`), and the open competition is
**293 ties** against `L = K`.

The score column is the exact sum of `L/√n − 1` over the regime's rows; the three add to
`22.208484395432`, which is `sqscore`'s delivered total at its 30-digit precision. The beat gains
`(K − L)/√n` add to `6.729185574`, the whole distance from the grid ceiling `28.937670`.

### 2.3 The beat rate by deficit

The regime boundary is not a convention; it is a measured phase change. Rows per `r`, and how many of
them are beaten:

| `r` | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rows | 31 | 30 | 30 | 29 | 29 | 28 | 28 | 27 | 27 | 26 | 26 | 25 | 25 | 24 | 24 | 23 |
| beats | 0 | 0 | 0 | 0 | 1 | 1 | 2 | 2 | 3 | 3 | 5 | 5 | 7 | 7 | 8 | 8 |

| `r` | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31+ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rows | 23 | 22 | 22 | 21 | 21 | 20 | 20 | 19 | 20 | 19 | 19 | 18 | 18 | 17 | 17 | 272 |
| beats | 10 | 10 | 12 | 12 | 14 | 15 | 16 | 17 | 18 | 18 | 19 | 18 | 18 | 17 | 17 | **272** |

`r ≤ 3` is **0 of 120**; `r = 4` is 1 of 29 (the 45° diamond); the band `5..26` climbs monotonically from
1/28 to 19/19; from `r ≥ 27` every row is beaten. The "Saturated" regime is saturated in the precise
sense that no row there is still a grid tie.

### 2.4 The cascade frontier per band

For each band `K`, the **frontier** is the largest beaten row `m*(K)`; `j*(K) = K² − m*` is its deficit.
The frontier is where the cascade stops: every row above `m*` in the band is still a tie.

| `K` | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `m*` | 5 | 11 | 19 | 29 | 41 | 55 | 71 | 90 | 110 | 132 | 157 | 183 | 211 | 241 | 273 | 308 |
| `j*` | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 10 | 11 | 12 | 12 | 13 | 14 | 15 | 16 | 16 |

| `K` | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `m*` | 344 | 382 | 423 | 465 | 509 | 556 | 604 | 655 | 707 | 761 | 818 | 876 | 936 | 998 |
| `j*` | 17 | 18 | 18 | 19 | 20 | 20 | 21 | 21 | 22 | 23 | 23 | 24 | 25 | 26 |

`j*` grows roughly as `0.75 K`, from 4 at `K = 3` to 26 at `K = 32`, i.e. the band closes from the bottom:
the rows closest to the grid are beaten first, and the last surviving ties are 18–26 cells below the
band top at large `K`. Band 32 is clamped by `n ≤ 1000`, so its frontier is the table's own top
(`m* = 998`, `j* = 26`).

### 2.5 The constructive motifs

The planner's alphabet is small. Each motif is a **word**: blocks of axis lattice, strips at one rational
spinor, and a diamond, composed so that every contact is exact by construction.

| motif | word | evidence |
|---|---|---|
| **45° corner diamond** | `a × a` block minus one cell, one cell at 45° in the notch | `n = 5` (`2 + ½√2`), `n = 10` (`3 + ½√2`); family **O** in `parametric_tiling.py`; 157 of the 555 beats carry a 45° class |
| **Staggered herringbone** | three stacked blocks with two tilted strips between them | family **F**, bounded `q ≤ 12`; 389,655 constructions, 0 beats |
| **Tilted frame** | block + strip to the right (A), block over strip (C), block-strip-block (D, E, G) | families **A/C/D/E/G**; the strip's footprint is `c + s ≥ 1` |
| **Notched block** | `a × a` block with a `k × k` corner notch, corridor out of the inner corner, far block | family **I**; ties `K = 7..9` (`n = 37, 50, 65`) |
| **Two-zone L-channel** | two blocks in opposite corners, tilted corridor of clear width `c + s` between them | family **H**; included in the 12.33M main sweep |
| **Pure grid** (baseline) | `K × K` minus `r` cells | 445 ties; the boundary every motif must beat |

The delivered table's high-`n` beats are mosaics of these words rather than single words: `n = 127` is
13 classes (70 axis + 57 tilted), `n = 272` is 27 classes, `n = 730` is a clean two-class word
(441 axis + 289 at 45°). That is why the class count is a structural description only at small `c`
(§3.1).

---

## 3. (c) The three governing structural laws

### 3.1 Law 1 — Multi-Class Necessity

**Statement.** Every `c = 1` pose has `L ≥ K`, and every beat has `c ≥ 2` with at least one tilted class.

**Measured.** 445 of 445 ties are single-class axis poses with **zero** tilted cells
(`tie_tilted_any = 0`); 555 of 555 beats carry at least one tilted class; the minimum class count over
the 555 beats is **2**; the beat histogram starts `c = 2: 106, c = 3: 27, c = 4: 13, c = 5: 9,
c = 6: 9`. The grid-lock regime is 148/149 single-class; the one exception is `n = 5`.

**Why it holds, structurally.** A single-class pose is one rotated lattice. At a multiple of 90° it is
the axis lattice, and the area argument for unit squares on an integer lattice gives `L ≥ ceil(√n)`
(`T1`, doc 72). At any other angle the class pays a bbox premium: a grain of `m` cells at spinor angle
`θ` has bbox area `≥ m(1 + |sin 2θ|)` (doc 98's exact inequality), so a single tilted class can only
pay for itself when `sqrt(m(1 + |sin 2θ|)) − sqrt(m) < 1`, and the measured record is consistent with
that price at every count the table reaches (the 12.72M-construction A–I sweep ties at best). The
measured 445/445 is the exact statement; no proof over all counts is claimed here. It is
**tolerance-free** because it is about `|sin 2θ|`, not about a clustering: a cell is tilted iff
`|sin 2θ| > 1e-6`.

**Caveat, stated rather than hidden.** The *class count* is a 1e-6-rad description. Re-running the
partition at `TAU/100` and `TAU×100` changes the count on 374 of 1,000 rows — 0 in the grid-lock
regime, 105 in the frontier, 269 in the saturated band — all of them beats whose cells sit at
general-position angles (e.g. `n = 998` carries 998 distinct angle strings within `±1e-8`). So the law's
robust form is: **a tie has no tilted cell, a beat has one**; the count `c ≥ 2` is the coarse
consequence, structural at `c ≤ 3` and descriptive above it.

### 3.2 Law 2 — The non-polytope flip-graph barrier

**Statement.** At fixed spinors the feasible set is a union of convex polytopes indexed by the
separating-axis choice (one of four per pair), and the legal region is not convex. Local repair moves
(trust-region SLP on centres, L-BFGS on a soft penalty, annealing) move *inside* one cell of that union;
crossing to another cell requires a discrete change of the contact graph, which no local method can
make because the intermediate poses are all illegal.

**Why, exactly.** Proposition 2's disjunction is a union of `4^{n(n−1)/2}` branch systems; fixing the
branch makes each system convex (Corollary 1), and the union of two convex sets that meet only at a
lower-dimensional illegal set is disconnected in the interior of the legal region. The "flip graph" is
the adjacency graph of these cells; a local step changes centres continuously, so it cannot change the
branch without passing through an overlap.

**Measured.** (i) `jam_escape_gate.py` ran 12 collective trials on `n = 127` (cluster rotations
±0.02/0.05/0.10 rad, cluster shifts, ±0.03 rad relief on the ten deepest pairs) each followed by the
no-growth anchor SLP: best residual **5.788e-3** against the `1e-9` line, rotations 4.1e-2…4.4e-1, **0
trials legalized**. (ii) `discrete_scan.py` ran **1,140 fixed-angle LP trials** (190 each on `n = 111,
112, 134, 135, 159, 160) at `K − 1e-8` over axis/strip/diagonal/two-zone templates at seven rational
spinors and three seam shifts: **1,134 LP-infeasible**, six feasible (axis only) with exact overlap
`+1.00e-8`, **0 candidates**. (iii) The growth phase's certificates sit `+1.111372e-2` (`n = 127`) and
`+2.620001e-2` (`n = 132`) above the delivered sides, and the near-miss anchors fail in their own boxes
first (max violation `2.466e-3` at `n = 127`), so the failure is a jam, not a target artefact.
(iv) Free-angle annealing lands on the `k × k` lattice it starts from (run 154).

The positive side of the law is what makes certification possible: **inside** a branch, the problem is
an LP with rational data, and its optimum is rational and checkable. The barrier is exactly the price of
the disjunction.

### 3.3 Law 3 — The `c + s ≥ 1` strip-footprint law

**Statement.** An isolated single-seam tilted strip cannot beat the grid. Its footprint in the
transverse direction is `c + s`, and `c + s ≥ 1` for every rational spinor, so it needs at least one
full unit of margin — which a sub-`K` box does not have once the block is placed.

**Exact identity.** For `(c, s) = ((q²−p²)/(p²+q²), 2pq/(p²+q²))`:

```
c + s − 1 = 2p(q − p)/(p² + q²)  ≥ 0,     equality only at p = q (the degenerate 45° limit).
```

**Measured.** `parametric_tiling.py` enumerated **12,326,500** main constructions (A–I, including the
true two-zone L-channel **H** and the corner-notched **I**) plus **389,655** staggered **F**
constructions over the **509** rows of the frontier band: **0 rows with `L < K − 1e-9`**. The closest
are ties at `K` (six rows — `n = 42, 56, 57, 72, 73, 74` — reach exactly `L = K` and beat the delivered
side only by its `1.8e-9` render pad; they are pad ties, not grid beats, and were not promoted). Per-`K`
margins: `+2.814474e-2` at `K = 10`, `+2.757036e-2` at `K = 11`, `+2.699598e-2` at `K = 12`,
`+2.642160e-2` at `K = 13`, `+2.584721e-2` at `K = 14`, then `+0.101…+0.508` for `K = 15..21`, the
corner diamond's `+0.5166571` for `K = 22..31`, and `+3.117748` at `K = 32`.

**Scope.** This is a family-scoped negative, not a statement about all rational packings. A–I are
single-seam words; an interleaved multi-domain lattice with two independent seam directions, or blocks
off the sweep's `K−4…K−1` size grid, is not enumerated and remains open (report 127 §3). The related
measured facts that bound the search: 935,520 butted twin-boundary candidates cannot beat the grid (doc
97), 270,000 interleaved placements lose to the grid at every high-room target (doc 98), and the
carrier family is closed by a branch-and-bound over its last free parameter (docs 105–106).

---

## 4. (d) Transferable lessons for exact-provenance computation and the GLM

**4.1 Reduce before you compute.** The single most valuable move in this project is the spinor
substitution. It converts a transcendental optimisation (angles) into a rational linear system
(centres) plus a discrete choice (branches), and it makes the optimum's *field* explicit: `Q` at
rational spinors, `Q(√2)` at 45°, a degree-5 field at `n = 39`. The lesson generalises: when a problem
has a trigonometric parametrisation, look for the rational parametrisation of the constraint manifold
first; the arithmetic you save is the whole difference between an estimate and a proof.

**4.2 Make "no floats" enforceable, not aspirational.** `glm_wheels.py --audit` walks the AST of every
core module and refuses a decision function that names a float literal or a float-returning call; it
currently checks **708 functions with 0 offenders**, and it exempts only declared `selftest` blocks.
Discovery instruments (`relax_angles`, `pattern_seeds`, `void_insert`, `block_swap`, `resqueeze`,
`proposal_anneal`, `render_best_solves`) are outside the audit by design, and the boundary is stated in
`DIRECTORS-NOTE.md` §1. The transferable rule: provenance is a property of the *pipeline*, so the audit
must know which stages are allowed to be approximate and must be unable to see a float anywhere else.

**4.3 Separate the convex part from the combinatorial part.** Every result in §3.2 has the same shape:
inside a branch, certification is cheap and exact; across branches, search is expensive and
incomplete. The practical consequence is a budget rule this study learned the hard way (runs 154–158,
173–175): do not spend local-search budget on a target whose branch does not contain a legal pose, and
do not claim a negative about all packings from a negative about one word family. State the family, the
enumeration, and the bound — the negative is then a theorem about the family and a fact about the
budget.

**4.4 Interval arithmetic is the bridge from proposals to proofs.** The pipeline needs a way to accept
a pose that was not constructed in a field: `interval_verifier` supplies it with rational enclosures
(Machin π, Taylor tails, `EPS = 1e-45`) and refuses to decide when the enclosure straddles. This is the
general pattern for GLM-native computation: a proposal may come from anywhere, but it becomes a result
only when an enclosure pins every predicate to one side. The 0-ambiguous-decision audit on 1,000 rows is
what makes that pattern credible at scale.

**4.5 What the transfer looks like in one sentence.** The GLM claim is that a computation can *show its
work* in an exact alphabet; this project's evidence is that a 1,000-row optimisation can be run so that
every promoted number is a sign test in a named field, every refused candidate is a recorded negative
with its own numbers, and the only floats in the system are the ones declared as discovery or display.

---

## 5. The visual showcase

`scripts/render_best_solves.py` reads the delivered CSV and writes the SVGs in `workspace/visuals/`.
Geometry is Decimal from the CSV text with `tilt_audit.trig_of`'s Machin-bracketed π (enclosure
`1e-45`); the contact test is the four-axis SAT predicate of Proposition 2, run in Decimal with a
`1e-6` display tolerance. The dashed box is the container of side `L` from `table.json`; the dots mark
active contact pairs (including corner contacts). Axis classes are neutral; tilted classes take the
palette. Trivial `L = K` grids are excluded except for `n = 118` (the proved `r = 3` boundary, shown
as the reference the tilts must beat) and the comparison panel.

### 5.1 How a multi-class motif breaks the grid boundary

![grid versus multi-class at n = 5](workspace/visuals/grid-vs-multiclass-n005.svg)

Same scale, same 3×3 boundary. The grid needs the full `3 × 3` cell (`L = K = 3`); four axis cells plus
one at 45° close the box at `2 + ½√2 = 2.7071067811865475`, which is `0.2928932188134525` below `K`. The
diamond pays for the two corner columns the grid cannot use — the smallest instance of Law 1.

### 5.2 The curated non-trivial solves

| row | figure | `L` | `K` | classes | contacts | gain `(K−L)/√n` |
|---|---|---:|---:|---:|---:|---:|
| `n = 5` | [n005.svg](workspace/visuals/n005.svg) | 2.7071067824480 | 3 | 2 | 4 | +0.130985829 |
| `n = 10` | [n010.svg](workspace/visuals/n010.svg) | 3.7071067826480 | 4 | 2 | 11 | +0.092620968 |
| `n = 39` | [n039.svg](workspace/visuals/n039.svg) | 6.8107220847740 | 7 | 3 | 68 | +0.030308723 |
| `n = 118` | [n118.svg](workspace/visuals/n118.svg) | 11.0000000018180 | 11 | 1 | 409 | tie (render pad) |
| `n = 127` | [n127.svg](workspace/visuals/n127.svg) | 11.8007937288000 | 12 | 13 | 301 | +0.017676698 |
| `n = 272` | [n272.svg](workspace/visuals/n272.svg) | 16.9655011790227 | 17 | 27 | 707 | +0.002091798 |
| `n = 730` | [n730.svg](workspace/visuals/n730.svg) | 27.5208152840200 | 28 | 2 | 2576 | +0.017735422 |

### n = 5 — the 45° corner diamond

![n = 5](workspace/visuals/n005.svg)

Four axis cells at the corners of the `2 + ½√2` box, one cell at 45° in the middle, touching each
corner cell at a corner point. This is the elementary word every later diamond motif is built from, and
the one below-grid row in the proved grid-lock regime.

### n = 10 — the proved `3 + ½√2`

![n = 10](workspace/visuals/n010.svg)

Eight axis cells plus two at 45° in a single tilted 1×2 grain. Proved optimal, so the figure is also a
control: no construction may go below it, and the A–I sweep does not.

### n = 39 — a degree-5 Galois pose

![n = 39](workspace/visuals/n039.svg)

Three classes: 24 axis cells, 7 at 37.425°, 8 at 43.716°. The optimum is Schadt's `S5` pose
(`6.81072208306864`), a field no rational spinor word reaches — the cleanest counterexample to "all
minima are rational", and the reason the pipeline brackets rather than assumes a field.

### n = 118 — the proved grid boundary (`r = 3`)

![n = 118](workspace/visuals/n118.svg)

The `k² − 3` row: proved `s(k² − 3) = k` for every `k ≥ 6`, so this row can never be beaten. It is shown
as the reference panel: the missing three cells are the whole room a tilt would have to find, and the
`c + s ≥ 1` law says it cannot.

### n = 127 — thirteen classes, the largest near-miss

![n = 127](workspace/visuals/n127.svg)

The row that absorbed runs 173–175. 70 axis cells frame a 57-cell tilted mass at twelve distinct
angles; `L = 11.8007937288` against `K = 12`. Every local attack on it failed (§3.2), which is why it is
the canonical picture of the flip-graph barrier rather than a candidate.

### n = 272 — a saturated-band two-domain interlock

![n = 272](workspace/visuals/n272.svg)

27 classes, 178 axis cells and a fan of tilted grains; `L = 16.965501` against `K = 17`. Saturated band:
the row is beaten, but only by `0.0021` of gain, which is what "the band is saturated" costs — the
remaining room in the high bands is thin.

### n = 730 — the high-`n` two-class winner

![n = 730](workspace/visuals/n730.svg)

441 axis cells and a 17×17 diamond grain at 45° (289 cells), two classes, `L = 27.520815284` against
`K = 28`. The cleanest large example of area sharing between two lattices (Law 1 in its constructive
form), and the shape a scalable high-`n` motif would have to generalise.

---

## 6. Ledger

- **No promotion.** `submission.csv` and the root `WHITEBOARD.md` are untouched; the score stands at
  **22.208484395** (555 beats, 445 grid ties), 244/555 with standalone exact certificates.
- **The six `L = K` rows are pad ties, not beats** (`n = 42, 56, 57, 72, 73, 74`); the delivered side is
  `K + 1.8e-9` only because of the CSV render pad, and a promotion would recover the pad, not geometry.
- **New instruments in this run:** `scripts/synthesis_census.py` (the regime, class and law census;
  writes `workspace/push/synthesis_census.json`) and `scripts/render_best_solves.py` (the eight SVGs and
  `workspace/visuals/index.json`). Both are display/measurement instruments; neither promotes anything.
- **Guards, all green:** `sqscore.py --guard` (22.208484395, 555, 445), `record_guard.py` (135 docs,
  561 totals, 0 src/pose claims), `cert_tally.py` (244 of 555), `glm_wheels.py --audit` (708 functions,
  0 float offenders).

## 7. Reproduction

```
python3 scripts/synthesis_census.py --json     # regimes, laws, per-K frontier
python3 scripts/render_best_solves.py          # workspace/visuals/*.svg + index.json
python3 scripts/render_best_solves.py --selftest
python3 scripts/parametric_tiling.py --selftest   # 11/11 PASS
python3 scripts/sqscore.py --guard
python3 scripts/record_guard.py
python3 scripts/cert_tally.py
python3 scripts/glm_wheels.py --audit
```

`render_best_solves.py` needs no third-party package; `synthesis_census.py` needs none beyond the
repository. The guards need `numpy` for `sqscore.extent` only (the counts and the score are Decimal).

---

### Appendix: the notation, in one block

```
n            number of unit squares (1..1000)
K(n)         ceil(sqrt n), exact via isqrt
r(n)         K^2 - n, the grid deficit
L(S)         max of the two axis extents of the state
(c_i, s_i)   spinor of cell i, c^2 + s^2 = 1
h_i          (|c_i| + |s_i|)/2, the axis half-extent
(p, q)       primitive spinor parameters, c = (q^2-p^2)/d, s = 2pq/d, d = p^2+q^2
Q(d)         the field a + b*sqrt(d); Q = Q(1), Q(sqrt 2) = qsqrt2.Q2
gate(S)      (ok, L, clearance, contacts, violations) — exact sign tests
c            number of orientation classes at TAU = 1e-6 rad
```

*This document is the canonical milestone checkpoint: 22.208484395, 555 beats, 445 grid ties, 244/555
certificates, `submission.csv` and `WHITEBOARD.md` untouched.*
