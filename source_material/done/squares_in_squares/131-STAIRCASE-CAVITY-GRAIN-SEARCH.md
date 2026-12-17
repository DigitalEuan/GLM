# 131 — The staircase cavity, the flexing core, and the defect budget that is not there

Run 179 · 2026-12-03 · governed by `DIRECTORS-NOTE.md`

**Score unchanged: 22.208484395** over 1,000 rows — **555 beats**, **445 grid ties**, **244 of the 555
beats carry an exact certificate**. `submission.csv` and the root `WHITEBOARD.md` are untouched.

This run was sent to build the motif the best solves appear to wear — a wall-anchored axis staircase
shell, a tilted core whose angle flexes along the cavity spine, rattlers in the pockets — and to test it
on the open ties with the largest missing-cell budgets. It built the generator, and then the audit
refused the premise. Three findings, in the order they arrived:

1. **The per-square defect budget is false.** `Σ((|c|+|s|)² − 1) ≤ L² − n` is violated by **551 of the
   555 delivered beats**; the `n = 730` pose spends 289.0 of bbox waste against a slack of 27.4. The
   integral it rests on replaces a rotated square's horizontal chord by its width, and the chord tapers
   to the vertices. The exact version of the budget survives for **bbox-disjoint components** — the form
   run 177 actually used — but the interleaved form cannot be used, and the run retires it here.
2. **With the budget gone, a capacity argument closes the motif anyway**, and needs only one fact: a
   tilted square is at least `w_min = 343/265 = 1.294340` wide at 21.2°, while the shell's cell spacing
   is `s = (L−1)/(K−2) ≈ 1.03`. Every cell removed from the shell therefore creates **less than one**
   tilted slot, while the deficit forces **more than one** square into the cavity, at every depth and at
   every row. **40 of 40** open ties with `r ≥ 18` are refused at seam depths 0–4.
3. **The dynamics agree.** Thirteen motif builds at the brief's targets — `n = 1000` at three `δ`, the
   S-curved spine, the five largest-`r` rows and the four smallest-`K` rows — stall at **0.2689 …
   0.4369** of penetration in **14.1 s**; **0** poses reach the 1e-6 floor, so `regularize.py` and
   C1–C4 are not entered. Nothing is promoted.

The generator itself is sound and control-tested (**9/9**, 1.1 s): its shell gates exactly, its counts
are exact, and its flex really walks the declared spinor band along the spine. The run's result is a
closed channel and a corrected theorem, not a candidate.

---

## 1. The audit, and the retraction

### 1.1 The bound that survives

At a height `y` the squares crossing `y` have disjoint x-intervals inside `[0, L]`. An axis square's
chord is exactly 1 at every height, so at most `floor(L)` axis squares cross `y`; integrating the axis
count gives

    #axis ≤ floor(L)·L      hence      #tilted ≥ n − floor(L)·L.

For a beat `L < K` and `floor(L) = K−1`. The audit checks this on all 555 delivered beats: **0
violations**. At `n = 1000`, `L = 31.98` it asks for `≥ 9` tilted squares (the delivered grid row is at
`L = 32` and is not a beat, so nothing is violated); at `n = 272` it asks for `≥ 1` and the pose has
**94**. It is rigorous, and it is weak: it says nothing about angles.

### 1.2 The bound that is false

The natural companion — and the premise this run was built on — is an area budget on tilt. A unit square
at angle `θ` has bbox side `w = |cos θ| + |sin θ|` and bbox area `w²`, while its own area is 1, so
`e = w² − 1 = sin 2θ` looked like wasted area, and with disjoint bboxes `Σe ≤ L² − n` follows. Bboxes do
not stay disjoint, and the delivered catalogue is the counterexample:

| n | K | r | slack `L²−n` | `Σe` | gap | tilted | steepest | wall-anchored |
|---|---|---|---|---|---|---|---|---|
| 39 | 7 | 10 | 7.386 | 14.749 | **−7.363** | 15 | 43.7° | 33 |
| 127 | 12 | 17 | 12.259 | 44.983 | **−32.724** | 57 | 30.2° | 21 |
| 272 | 17 | 17 | 15.828 | 57.286 | **−41.458** | 94 | 89.7° | 29 |
| 730 | 28 | 54 | 27.395 | 289.000 | **−261.605** | 289 | 45.0° | 103 |

The worst case is `n = 636` (`K = 26`, `r = 40`, a delivered beat): 324 tilted squares at 45°, defect
**324.000** against a slack of **25.926**, gap **−298.074**. Across the 555 beats: **551 violations**.

The step that fails is the integral. `Σ_i w_i·(height_i)` is not `Σ w_i²`, because the horizontal chord
of a rotated square at height `y` is not its width — it tapers to the vertices, and `∫ chord dy` is the
area 1. At a height where a 45° square is near its tip its chord is small, and a neighbour can sit in
the same x-band. Overlapping bboxes are exactly what the best solves exploit: `n = 730` is a 17 × 17
45° grain whose triangular corner waste is filled by an axis staircase — the brief's motif, worn
backwards.

### 1.3 What is true, and the hypothesis that must be written down

For **components with pairwise disjoint bboxes** the budget is exact: `Σ L_i² ≤ L²`, so
`Σ e_i ≤ L² − N` with `e_i = L_i² − n_i`. That is run 177's form, and its three families (replication,
four-quadrant guillotine, L-margin border) place their components in separate regions, so its pruning
stands. The retraction is narrower and precise: the **per-square** version is false, and no argument may
use `Σ(|c_i|+|s_i|)² − 1` over the squares of one interleaved pose as a budget against `L² − n`.
`composite_scan.py`'s docstring now carries the hypothesis where it previously left it implicit.

---

## 2. The capacity lemma

### 2.1 The shell

The shell is the maximal axis lattice at side `L = K − δ`: `K−1` rows and `K−1` cells per row, with the
slack `L − (K−1)` spread over the inner gaps, so the extreme cells sit at `0.5` and `L − 0.5` and every
row spans the box exactly. Its spacing is

    s = (L−1)/(K−2) = 1 + g,        g = (1−δ)/(K−2),

and the seam drops a window of `w` cells from each of the `K−2` lower rows, sliding it by an integer step
(a diagonal, or an S that goes out and back); the top row stays full and closes the cavity. Then

    shell(w) = (K−2)(K−1−w) + (K−1),       core(w) = n − shell(w) = (2K−1−r) + (K−2)w,

and the cavity's horizontal width is

    W(w) = (w+1)s − 1  ~  w + (w+1)g.

### 2.2 The lemma

A tilted square at any angle in the declared band has width **and** height at least

    w_min = |cos| + |sin| at t = 3/16 (21.2°) = 343/265 = 1.294340.

At any height the free interval of width `W(w)` holds at most `⌊W(w)/w_min⌋` of them, and each spends at
least `w_min` of height, so with `H = (K−2)s = L−1` the cavity holds at most

    capacity(w) = ⌊H/w_min⌋ · ⌊W(w)/w_min⌋.

The motif needs `capacity(w) ≥ core(w)`. It never holds:

* `w = 0` has capacity 0, while `core(0) = 2K−1−r > 0` for every open tie (`r ≤ 25 < 43`);
* `w ≥ 1` has `capacity(w) ≤ ⌊H/w_min⌋·⌊w·s/w_min⌋ < ⌊H/w_min⌋·w`, and `⌊H/w_min⌋ < K−2` in the band,
  while `core(w) > (K−2)w`. So `capacity(w) < core(w)` for every `w`.

In one line: **the shell's spacing `s ≈ 1.03` is narrower than the narrowest tilted square, `1.294`, so
removing a column from the shell creates less than one tilted slot while the deficit forces more than one
square into the cavity.** Deepening the cavity never catches up: capacity grows at
`L·s/w_min² ≈ 13.8…19.7` squares per unit of depth, the core at `K−2 = 20…30`.

### 2.3 The numbers at the brief's first target

`n = 1000`, `K = 32`, `r = 24`, `δ = 0.02`, `s = 1.032667`, `W_MIN = 343/265`:

| w | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| core(w) | 39 | 69 | 99 | 129 | 159 |
| capacity(w) | 0 | 0 | 23 | 46 | 69 |
| gap | −39 | −69 | −76 | −83 | −90 |

The slope test `L·s/w_min² = 19.71 < K−2 = 30` is what makes the gap widen rather than close. Bound (i)
independently asks for `≥ 9` tilted squares, which the shell already supplies 39 of — so the obstruction
is the cavity's *width*, not the box's capacity for tilt.

### 2.4 The lemma is angle-sharp

`s ≈ 1.033` at `K = 32`, and `cos θ + sin θ = 1.033` at `θ ≈ 1.9°`. So a one-cell cavity can hold a grain
only within about **2°** of the axis. The brief's window (20°–45°) is not marginal, it is two orders of
magnitude away, and no choice of `δ` changes it: `s−1 = (1−δ)/(K−2) ≤ 0.045` across the whole band.

---

## 3. The forty rows

All open ties with `r ≥ 18` (`r` histogram 18:10, 19:9, 20:7, 21:5, 22:4, 23:2, 24:2, 25:1; `K = 22…32`),
at `δ = 0.02`, seam depths 0–4. Abridged to the largest-`r` rows and the two sparsest:

| n | K | r | core 0/1/2/3/4 | capacity 0/1/2/3/4 | verdict |
|---|---|---|---|---|---|
| 999 | 32 | 25 | 38/68/98/128/158 | 0/0/23/46/69 | refused |
| 937 | 31 | 24 | 37/66/95/124/153 | 0/0/23/46/69 | refused |
| 1000 | 32 | 24 | 39/69/99/129/159 | 0/0/23/46/69 | refused |
| 877 | 30 | 23 | 36/64/92/120/148 | 0/0/22/44/66 | refused |
| 941 | 31 | 20 | 41/70/99/128/157 | 0/0/23/46/69 | refused |
| 510 | 23 | 19 | 26/47/68/89/110 | 0/0/16/32/48 | refused |
| 466 | 22 | 18 | 25/45/65/85/105 | 0/0/16/32/48 | refused |
| 943 | 31 | 18 | 43/72/101/130/159 | 0/0/23/46/69 | refused |

**Refused at every depth 0–4: 40 of 40.** The closest gap anywhere is **−25** (`w = 0` at the sparsest
row, `n = 466`: core 25, capacity 0). `L·s/w_min²` runs **13.76…19.71** against `K−2 = 20…30`, so the
slope is unfavourable on every single row — there is no tie where a deeper seam helps.

---

## 4. The generator

`scripts/cavity_grain.py`. Three parts, exactly as briefed:

* **Axis staircase shell.** The `(K−1)²` lattice with the slack in the gaps; a window of `w` cells
  dropped from each of the `K−2` lower rows, sliding by an integer step — `m ≈ K/4` for the diagonal,
  and `m(1−cos 2πj/(K−2))/2` for the S, which goes out and back. The top row is full, closing the
  cavity; the mouth is at the bottom wall.
* **Flexing tilted core.** `core(w)` squares placed along the spine at `t = tan(θ/2)` walking
  `FLEX_T = (3/16, 1/5, 1/4, 2/7, 1/3, 3/8, 2/5)` — 21.2°, 22.6°, 28.1°, 31.9°, 36.9°, 41.1°, 43.6° —
  out to the steep end and back, so the grain's angle varies along the cavity the way `n = 272`'s does,
  plus 2 rattlers at the mouth.
* **Two-stage settling.** Stage 1 relaxes the core and rattlers against the pinned shell (the literal
  brief); stage 2 releases everything, because a wall-anchored shell cannot flex at all. Coupled
  `(x, y, θ)` projection, then a cold full-step polish, then — only below 1e-6 — the rational-spinor snap
  and the exact gate.

Controls (**9/9**, 1.1 s):

1. `e_1(t) = sin 2θ` exactly: 0 at 0°, 0 at 90°, 1.0 at 45°; `E_MIN = 47424/70225 = 0.675315`,
   `W_MIN = 343/265`, `E_MAX = 0.9988`, and `e_1` is strictly increasing on the seven spinors.
2. Bound (i) asks `≥ 9` tilted at `n = 1000`, `≥ 1` at `n = 272` where the pose has 94.
3. The budget is **false** at `n = 636, 730, 272` — the retraction is a control, not a footnote.
4. Shell counts 961 / 931 / 901 at `K = 32`, `w = 0/1/2`; the diagonal seam visits 9 windows, the S
   goes out and back.
5. The shell gates exactly at `K = 32, w = 1` (931 cells) and `K = 6, w = 2` (17 cells), **0**
   violations, with the exact wall-contact identity: left/top `K−1` every row, bottom `K−1−w`, right
   `K−1−n₀` where `n₀` rows have their window at the far right.
6. `n = 1000`: core `39 + 30w` against capacity `0, 0, 23, 46, 69`; slope 19.71 < 30.
7. The flex uses all 7 spinors along the spine.
8. A 5 × 5 grid at `L = 5` settles to **0.0** cold penetration — the dynamics does not invent overlap.
9. The smallest motif (`n = 28`, `K = 6`, `w = 2`): capacity 6 < core 11, the settling stalls at
   **3.70e−2**, and the exact path is correctly not entered.

---

## 5. The dynamics

Thirteen builds: `n = 1000` at `δ = 0.02, 0.05, 0.25` and the S spine, plus `999, 937, 877, 938` at
`δ = 0.05`, the four smallest-`K` rows at `δ = 0.02`, and one S build there. Seam depth `w = 1` (the
cheapest cavity), `m = ⌊K/4⌋`, 60 pinned passes, 120 released iterations, 200 cold passes.

| n | δ | shape | seed | pinned | released | cold | side−K | tilted | Σe (seed) |
|---|---|---|---|---|---|---|---|---|---|
| 1000 | 0.05 | diag | 8.97e−1 | 8.25e−1 | 3.59e−1 | **3.29e−1** | −0.050000 | 70 | 58.40 |
| 999 | 0.05 | diag | 8.97e−1 | 8.31e−1 | 3.25e−1 | **2.69e−1** | −0.050000 | 73 | 57.57 |
| 877 | 0.05 | diag | 8.97e−1 | 8.62e−1 | 5.34e−1 | **4.31e−1** | −0.050000 | 67 | 54.13 |
| 1000 | 0.02 | diag | 8.97e−1 | 8.25e−1 | 3.53e−1 | **3.06e−1** | −0.020000 | 73 | 58.40 |
| 1000 | 0.25 | diag | 8.97e−1 | 8.35e−1 | 3.71e−1 | **2.94e−1** | −0.250000 | 70 | 58.40 |
| 1000 | 0.05 | s | 8.97e−1 | 8.63e−1 | 4.62e−1 | **3.31e−1** | −0.050000 | 77 | 58.40 |
| 943 | 0.02 | diag | 9.22e−1 | 8.61e−1 | 4.85e−1 | **4.37e−1** | −0.020000 | 77 | 61.48 |

**Cold residuals 0.2689 … 0.4369; 0 below 1e−6; 0 poses entered the exact path.** The pose always fills
the box exactly (`side − K = −δ`), because the shell spans it by construction, so nothing is lost to a
shrinking bbox — the overlap is real. The stage-1 pinned pass barely moves the seed (0.86–0.92): with the
shell immovable and the cavity 0 cells wide at `w = 1`, the core has no legal place to go, which is
precisely what the capacity lemma says. Releasing the shell lets it find 0.27–0.44 — still 10⁵ times the
1e-6 floor. The seed's own `Σe` (53–61) exceeds every row's slack by construction; that is the *measured*
cost of the declared flex band, and — after §1 — it is a warning, not a proof.

---

## 6. What this does not prove

* **Not** that no beat exists at these rows. It proves the *staircase-cavity shell with a flexing core*
  cannot be one, at any seam depth, for any angle in the declared band — a statement about this motif,
  which is all the brief asked.
* The capacity lemma assumes the shell is the `(K−1)`-row lattice with a seam. That is the best case:
  bound (i) caps axis cells at `(K−1)²`, a shell with fewer rows leaves a bigger core, and a
  non-lattice shell with wider spacing would lower `⌊H/w_min⌋` at least as fast as it widens `W`.
* It does not say tilt is useless. `n = 730` is 289 squares at 45° and it is a delivered beat; what the
  lemma says is that tilt needs *room*, and a cavity carved out of a near-full axis lattice has none.
  The room has to be bought with deficit, and the band's deficit is `r ≤ 25`.
* Nothing here touches the gate, the score or a row: no candidate was produced, so removal closure was
  not run and nothing was promoted.

---

## 7. Gate status

* C1–C4: not entered (0 poses below 1e-6; `regularize.py` not run).
* Promotion: none. `submission.csv`, `table.json`, `workspace/catalogue/frontier.json` untouched.
* Score: **22.208484395** — 555 beats, 445 ties, 244 certificates, unchanged.
* Guards: `sqscore.py --guard` **22.208484395 / 555 / 445**; `record_guard.py` **R1–R5 clean**;
  `cert_tally.py` **244 of 555**; `glm_wheels.py --audit` **0 float offenders**.

---

## 8. Reproduce

    /tmp/sqvenv/bin/python scripts/cavity_grain.py --selftest    # 9/9, 1.1 s
    /tmp/sqvenv/bin/python scripts/cavity_grain.py --scan        # 15.1 s, ledger written

Total **16.2 s** against the brief's 4-minute cap. Ledger: `workspace/push/cavity_grain.json`
(555 audit rows, 40 capacity rows, 13 dynamics records).

---

## 9. Next

The two live directions are unchanged in kind but sharper in number:

1. **A shell that is not a lattice.** Every refusal above comes from `s ≈ 1.03` being narrower than a
   tilted square. A shell whose cells are *clustered* — gaps of 0.3–0.5 in the four corners, tight in
   the middle — could open a cavity wide enough for a grain without paying `(K−2)` cells per unit of
   width. Bound (i) says the axis count cannot exceed `(K−1)²`, so this trades shell cells for cavity
   width at the same total; whether the exchange rate beats `w_min` is the open question, and it is a
   one-row integer program.
2. **A row where the deficit is large enough to buy the width.** `capacity(w) ≥ core(w)` needs
   `w·s ≥ w_min` and `2K−1−r ≤ 0`, i.e. `r ≥ 2K−1 ≈ 43–63` — above the band's ceiling of 26, which is
   why the motif cannot live there. A row at `r ≥ 2K−1` is a saturated row; if one is ever beaten, the
   cavity construction becomes available, and the machinery here is ready for it.

---

## 10. Probe (run 180): the 353 tie rows, read and poked

The brief asked whether the remaining "untouched" grids can be improved at all. The list of 353 rows
(12–13, 20–22, … 937–958, 999–1000) is exactly **every non-beat row with `r ≥ 3`** — the 92 non-beats
excluded from it are the `r ≤ 2` rows. Its composition is not uniform:

| class | rows | can it be beaten? |
|---|---|---|
| `r ≤ 4` (grid lock) | **56** (28 at `r = 3`, 28 at `r = 4`) | **no** — proved impossible |
| catalogue-proved | **4** (44, 59, 76, 95) | no |
| open ties | **293** | unknown — this is the frontier |

So 60 of the 353 cannot move by any construction, and the real target is the 293 the last sixteen runs
have attacked. Three checks this run:

* **Ledger sweep.** Every `workspace/push/*.json` and `*.jsonl` record with an `n` in the list and a side
  below `K(n)` was extracted. **0 are legal** (residual < 1e-6); the 174 hits are this run's own doomed
  cavity seeds (`n = 1000` at 31.95 with 0.329 penetration and friends). No unpromoted candidate exists.
* **Interleaved-boundary probe.** The constructor that produced the nearby beats
  (`interleaved_boundary.py`: exact in integers, structurally pruned, re-decided by the independent SAT)
  was widened from its 9 × 9 substrate default to 22 × 22 and aimed at the cheapest open ties. `n = 466`
  returns a **legal** 466-cell pose at side **23.0** against `K = 22`; `n = 510` returns **26.0** against
  `23`. Both are butted sums, not compressions. Above `n = 605` it builds **nothing**: its tilted block
  is capped at 10 × 10 = 100 cells over a substrate of at most 484, so `n ≤ 584` is a structural limit,
  not a parameter.
* **What the neighbouring beats actually are.** `n = 998` sits 0.013761 below `K = 32` with **997 of its
  998 squares tilted**; `n = 730` sits 0.479 below with 289 tilted. Beats in this band are "rotate
  nearly everything and compensate at the boundary", not "insert a few diamonds" — which is why bound
  (i), `#tilted ≥ K − r + (K−1)ε` at `L = K − ε` (only 4 at 466/510, 7 at 999, 8 at 1000), is a weak
  constraint and gives no attack surface.

**Verdict: move on from this row set as a search target.** A win there is worth ~0.4 of side (the area
law `L ≥ sqrt(K²−r)` allows any gain from 1e-9 up to `r/(2K) = 0.39…0.50`), so it is a jump, not a
nudge, and sixteen runs with ~20M exact constructions have found none. The row set needs a *new
constructor* — a large-n interleaved grain (substrate ≥ 20 × 20, grains of 100+ cells, staircase
boundary) — not another sweep of the existing ones. The other productive direction is the one that has
actually moved the score since run 168: tighter exact poses at the **555 already-beaten rows**.
