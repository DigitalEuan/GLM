# 130 — The diamond frame generalised, and the wrap-up

Run 178 · 2026-12-03 · governed by `DIRECTORS-NOTE.md`

**Score unchanged: 22.208484395** over 1,000 rows — **555 beats**, **445 grid ties**, **244 of the 555
beats carry an exact certificate**. `submission.csv` and the root `WHITEBOARD.md` are untouched.

This run takes the delivered `n = 5` pose — four corner pockets around one 45° square — and generalises it
into an exact `Q(√2)` family: an `m × m` grain of unit squares at 45° (bounding box exactly `m√2`)
centred in a box whose four corners carry `p × p` blocks of upright squares, at side
`L = 2p + m/√2`. The layout is **exactly tight for every `(m, p)`**: the inner corner of each pocket
lies on the diamond's boundary, so there are four exact point contacts and nothing is rounded. All
**371** `(m, p)` pairs with `n ≤ 1000` are enumerated in integers and `Q(√2)`; **230** are feasible,
**15** beat their own ceiling, **64** are rows that are still open ties, and **none** of the 293 open
ties is beaten. Then the five largest-deficit open ties are attacked bottom-up: a central diamond
grain plus free upright squares in a box 0.005 under `K`, relaxed with coupled `(x, y, θ)` dynamics.
The relaxation stalls at **1.097e-3 … 2.485e-3** of penetration — three orders of magnitude above the
1e-6 that would enter the exact path — with the pose inside the box and **0** candidates. Nothing is
promoted.

---

## 1. The seed, read exactly

The delivered row is `L = 2.707106782448`, four axis squares at `(0.5, 0.5)`, `(2.207107, 0.5)`,
`(0.5, 2.207107)`, `(2.207107, 2.207107)` and one tilted square at `(1.353553, 1.353553)` with word
`(√2/2, √2/2)`. Its exact side is

    L = 2 + 1/√2 = 2.70710678118654752440…

which is **1.261452475599e-9 under the delivered print** — the render pad, and the same agreement doc
120 §C3 recorded (`2.7071067824` against `2 + √2/2`, 1.26e-9). Read as a frame plus a grain, the row is
`a = 2`, `m = 1`: an `m × m` grain whose *half*-bbox is `m/√2`, inside a frame whose total allowance is
`a`.

Two exact facts make the generalisation work:

* the grain's bounding box is **exactly `m√2`**, because an `m × m` block of unit squares in the rotated
  frame has centres `((u−v)/√2, (u+v−(m−1))/√2)` and its bbox is `2(m−1)/√2 + √2 = m√2`;
* the **inner corner `(p, p)` of every pocket is on the diamond's boundary**: the diamond is
  `{|dx| + |dy| ≤ m/√2}` and `|dx| + |dy| = (L/2 − p) + (L/2 − p) = L − 2p = m/√2` exactly.
  Every other point of the pocket is strictly outside, because `L/2 − x + L/2 − y ≥ L − 2p` on
  `[0, p]²` with equality only at `(p, p)`.

Selftest control 3 machine-checks that second fact on **140 inner corners** (every feasible `m ≤ 7`,
`p ≤ 6`, all four pockets): the corner cell and the grain have an exact axis slack of `0`.

## 2. The family and its exact laws

For integers `m, p ≥ 1`:

| quantity | value | exactness |
| --- | --- | --- |
| cells | `n = m² + 4p²` | integer |
| side | `L = 2p + m/√2 = 2p + (m/2)√2` | `Q(√2)` |
| grain bbox | `m√2` | `Q(√2)` |
| feasible iff | `L ≥ m√2` ⇔ `m ≤ 2√2 p ≈ 2.8284 p` | exact sign test |
| slack | `L² − n = 2√2 p m − m²/2 = m(2√2 p − m/2)` | exact identity, checked on (1,1), (2,5), (4,6), (7,9) |

The slack is positive for **every** feasible member (`m ≤ 2√2p < 4√2p`), so the family never sits below
its own diagonal: it can only beat through the ceiling slack `K(n) − √n < 1`. That is the whole
arithmetic of the sweep, and it is why the answers are so clean: `L < K(n)` ⇔ `m(2√2p − m/2) < r(n)`
in effect, with the exact `K` deciding the last unit.

Feasibility also fixes the range the brief asked for: `m√2 ≤ L < K ≤ 32` gives `m ≤ 22`, so `m = 1..22`
*is* the arithmetic range at `n ≤ 1000`; the sweep runs to `m = 31` to cover the corner-block cases that
exceed it.

## 3. The sweep — 371 pairs, 230 feasible, 0 open ties beaten

`scripts/diamond_wrap.py --scan`, part 1, **15.2 s**, float-free:

| step | count |
| --- | --- |
| `(m, p)` pairs with `n ≤ 1000` (`m = 1..31`, `p = 1..15`) | 371 |
| feasible (`m ≤ 2√2 p`, grain inside the box) | 230 |
| decided by the exact gate (45 of them by `qsqrt2.gate` in full) | 53 |
| beat their own ceiling `K(n)` | 15 |
| rows of the family that are still open ties | 64 |
| **open ties beaten, removal closure included** | **0** |

Two economies make this exact and cheap, and both are worth naming:

* **The gate is only run where it decides something.** A hit needs `K(m') > L` for some open tie
  `m' ≤ N`, and `K` is non-decreasing, so it needs `K(N) > L`: a member whose margin `L − K(N)` is
  `≥ 0` cannot close onto a tie even if it were illegal. The gate therefore runs on the 15
  ceiling-beaters, the open-tie rows with margin `< 1`, and every layout with `n ≤ 200`; the remaining
  177 are decided by the margin alone.
* **Removal closure collapses to the row itself.** A pose covers every `m' ≤ N`, but only rows with
  `m' > floor(L)²` can have `K(m') > L`, and for this family `floor(L)² ≤ N` only when `m = 1` — where
  `L = 2p + 0.7071`, `floor(L) = 2p`, `floor(L)² = 4p² = N − 1`. So the closure window is `{N}`, and the
  15 beating members are *already-delivered* rows, never ties.

Every one of the 15 beats is `m = 1` — `n = 4p² + 1` for `p = 1..15` (`5, 17, 37, 65, 101, 145, 197,
257, 325, 401, 485, 577, 677, 785, 901`). **No member with `m ≥ 2` beats its own ceiling at all.** The
family is the known Block45 law plus corner pockets, and the table already dominates it: against the
delivered sides the family is worse by `0.031576686` at `n = 17`, `0.108487170` at `37`, `0.171572873`
at `65 … 577` and `0.186291497` at `677, 785, 901`, and better only at `n = 5`, by the 1.26e-9 render
pad. There is nothing to promote, and nothing to re-render.

## 4. The 64 open-tie rows the family does build

The family is not disjoint from the frontier band: **64 of the 293 open ties are rows of it**
(`n = m² + 4p²`, `m = 2..25`), spread over the whole band (`r = 5` for 8 of them, then `7, 8, 9, 11, 12,
13, 16, 17, 19, 20, 21` and `24`). Every one sits **above** its ceiling:

| statistic | value |
| --- | --- |
| rows visited | 64 |
| closest margin `L − K` | **+0.414213562** at `n = 20` (`m = 2, p = 2`) |
| median margin | +4.071067812 |
| largest margin | +6.727922061 |
| gated (margin `< 1`) | 10 |

The closest row is worth reading exactly: `n = 20`, `L = 4 + √2 = 5.414213562`, `K = 5`, so the margin
is **`√2 − 1`** — the family's best is a `0.414` loss on the tightest row it touches. Its own slack is
`8√2 − 2 = 9.313708` against a deficit of `r = 5`, i.e. the layout cannot pay for itself by a factor of
1.86. That is the pattern on all 64 rows: the member's slack exceeds the row's deficit, which *is* the
statement `L > K`.

## 5. The five largest-deficit open ties

The brief's example was `n = 998` at `r = 26`. **`n = 998` is not an open tie**: the delivered side is
`31.986238620`, a beat, and no open tie has `r = 26` (the histogram stops at **one** row with `r = 25`).
Taking the instruction literally — the five open ties with the largest `r` — gives

| `n` | `K` | `r` | delivered |
| --- | --- | --- | --- |
| 999 | 32 | 25 | `32 + 1.938e-9` |
| 937 | 31 | 24 | `31 + 1.936e-9` |
| 1000 | 32 | 24 | `32 + 1.938e-9` |
| 877 | 30 | 23 | `30 + 1.934e-9` |
| 938 | 31 | 23 | `31 + 1.936e-9` |

These are the hardest rows in the study: each is short of the grid by nothing at all, so a beat has to be
a genuinely different packing, not a re-render.

## 6. The wrap test — seed, dynamics, residual

Box at `L = K − 0.005`. Seed: a central `m = 4` grain (16 squares at 45°, bbox `5.657` — `m² = 16`, the
largest grain the widest deficit can conceivably pay for), then **free upright squares** on a jittered
`K × K` lattice with every cell that overlaps the diamond removed and the outermost corner cells dropped
until the count is exact (the same corner-notch shape the delivered frontier rows carry). No strip
template and no declared contact graph.

Dynamics, **coupled `(x, y, θ)`**, 300 iterations, no solver:

* **centres** — min-translation separation on the active SAT axis, both squares pushed by `pen/2`, step
  annealed `0.6 → 0.11`, walls clamped every pass;
* **angles** — a per-square coordinate descent over a 5-point fan (`±2δ`, `δ` annealed `0.02 → 0.004`)
  on the local penetration sum, applied to the grain and the 40 most-penetrating squares. One global
  vectorised evaluation per trial, so a sweep costs five passes, and each square takes *its own* best
  offset — a block coordinate descent, not a collective rotation;
* **escapes** — a `2e-4` kick every 25 iterations, with the best pose tracked separately;
* **cold stage** — 200 full-step passes with no jitter, to drive the float residual to its floor
  (control 9 shows this reaching `9.59e-14` on the `n = 5` repair).

Two seeds per row (grain centred; grain in the corner), 10 relaxations in **23.5 s**:

| `n` | seed | seed pen | relaxed | cold | needed side | vs `K` | tilted |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 999 | centre | 2.363e-3 | 2.363e-3 | **1.249e-3** | 31.995000 | −0.005 | 16 |
| 999 | corner | 2.611e-3 | 2.611e-3 | **2.485e-3** | 31.995000 | −0.005 | 18 |
| 937 | centre | 2.419e-3 | 2.419e-3 | **1.097e-3** | 30.995000 | −0.005 | 16 |
| 937 | corner | 2.632e-3 | 2.632e-3 | **1.197e-3** | 30.995000 | −0.005 | 16 |
| 1000 | centre | 2.587e-3 | 2.587e-3 | **1.299e-3** | 31.995000 | −0.005 | 16 |
| 1000 | corner | 2.666e-3 | 2.666e-3 | **1.199e-3** | 31.995000 | −0.005 | 16 |
| 877 | centre | 2.138e-3 | 2.138e-3 | **1.187e-3** | 29.995000 | −0.005 | 16 |
| 877 | corner | 2.870e-3 | 2.870e-3 | **1.124e-3** | 29.995000 | −0.005 | 16 |
| 938 | centre | 1.940e-3 | 1.940e-3 | **1.155e-3** | 30.995000 | −0.005 | 16 |
| 938 | corner | 5.047e-3 | 5.047e-3 | **1.109e-3** | 30.995000 | −0.005 | 16 |

**0 candidates below 1e-6.** The pose sits inside the box (the needed side is exactly `K − 0.005`, i.e.
the walls are not the binding constraint) and overlaps by 1.1e-3 to 2.5e-3. The grain survives at 16
tilted squares in every run — the dynamics never wants to melt it — and on `n = 999`/corner it rotates two
further squares on its own, to 18.

## 7. What the stall says, and what it does not

The measured statement is narrow and worth keeping narrow:

* the residual is **stable under a 2.7× iteration increase** (`300` and `800` iterations both give
  `1.249e-3` at `n = 999`/centre), so it is a local minimum of the projection, not an unfinished run;
* the method is a **separation projection**: it resolves overlaps by pushing pairs apart, and its
  known failure mode is a jammed lattice (control 8: 25 squares in a `4.995` box stall at exactly
  `5.000e-3`, which area forbids anyway). A stall of `1e-3` here is therefore evidence about *this*
  dynamics, not a theorem about the row;
* the theorem this run *does* have is arithmetic and belongs to the family: `L² − n = m(2√2 p − m/2)`,
  so a member's slack must be under the row's deficit `r`, and no member with `m ≥ 2` ever manages it.
  Nothing in §6 bounds the tilted count of a general packing, and this report does not claim it does.

## 8. The promotion gate

C1–C4 were **not entered**: no candidate reached 1e-6, so `regularize.py` (whose joint SLP enumerates
every pair with clearance `< 5e-2` — a half-million constraints at `n ≈ 1000`) was not invoked, and
nothing was snapped for a verdict. The gate path itself is control-tested end to end (selftest
control 9): the delivered `n = 5` pose, kicked `1e-7` in its positions, has penetration `1.04e-7`; at
`L = 2.7071067812965` the coupled relaxation plus the cold stage reach `9.59e-14`, the rational-spinor
snap and the exact gate accept it (`ok = True`, `0` violations), and `verify_certificates` accepts the
`field: "Q"` certificate. So the route from a float near-miss to a C1/C3 pass is exercised; it simply has
nothing to exercise it on in the band.

`submission.csv` and the root `WHITEBOARD.md` are untouched, `synthesis_census.EXPECTED` is unchanged,
and `sqscore` still reads `22.208484395` over 555 beats and 445 ties.

## 9. Deltas against docs 128–129 and the guards

| record | before | after |
| --- | --- | --- |
| score / beats / ties | 22.208484395 / 555 / 445 | unchanged |
| certificates | 244 of the beats | unchanged |
| `record_guard` | R1–R5 green (137 docs) | R1–R5 green (138 docs: this one) |
| `glm_wheels --audit` | 708 functions, 0 float offenders | unchanged (no core module touched) |
| open composite channel (doc 129) | closed by the defect budget | still closed |
| diamond-frame channel (this doc) | — | closed: 230 feasible, 0 beats, 0 hits |
| bottom-up relaxation channel (this doc) | — | stall at 1.1–2.5e-3, 0 candidates |

`diamond_wrap.py` is a new instrument and is not added to the audit list; its part 1 is float-free
(`Fraction`, `Q2`, integers — the float calls are display formatting and the conservative pair list of
§3), and part 2 is a float proposal engine by construction, like `defect_relax.py` and `shear_seam.py`.

## 10. Ledger and reproduction

```
python3 scripts/diamond_wrap.py --selftest     # 10/10, 18.7 s
python3 scripts/diamond_wrap.py --scan         # part 1 15.2 s, part 2 23.5 s, 39 s wall
```

The ledger is `workspace/push/diamond_wrap.json`: every `(m, p)` margin, the 15 beat rows with their
exact side and their difference from the delivered side, the 64 open-tie rows with margins, and the ten
relaxation records with seed, relaxed and cold residuals.

Selftest controls: (1) `(1,1)` reproduces `n = 5` at exactly `2 + √2/2` with clearance 0 and the
1.261e-9 pad; (2) `(2,5)` is legal at exactly `10 + √2`, 104 cells, 302 contacts; (3) 140 inner corners
touch with slack exactly 0; (4) `m > 2√2p` sticks out of its own box (`(4,1)`, `(5,1)`, `(31,1)`,
`(8,2)`); (5) the slack identity holds exactly and `16 < r = 25`; (6) the pair list equals brute force
at reach 2.05 and contains every overlapping pair; (7) a legal 4 × 4 grid is not moved by the
projection; (8) 25 squares in `4.995` cannot be rescued (`5.000e-3`); (9) the kicked `n = 5` pose is
repaired to `9.59e-14`, gated and certified; (10) the conservative pair gate and `qsqrt2.gate` agree
(ok and side) on 37 layouts, the last two at `n = 580` and `500`.

## 11. What this run adds — and the study summary

Three things:

1. **The `n = 5` motif is now a one-parameter family with an exact law.** `n = m² + 4p²`,
   `L = 2p + m/√2`, tight by four point contacts for every `(m, p)`; the delivered row is `(1, 1)` up to
   the render pad; the family's other 14 ceiling-beaters are the known Block45 rows, all already banked
   and all already beaten by the table.
2. **The family is closed on the band.** It builds 64 of the 293 open ties and loses every one, the
   closest by `√2 − 1` at `n = 20`, because its own slack `m(2√2p − m/2)` exceeds the row's deficit on
   every member with `m ≥ 2`.
3. **The bottom-up relaxation channel is measured, not asserted.** Coupled `(x, y, θ)` dynamics from a
   diamond-grain seed in a box 0.005 under `K` reach 1.1–2.5e-3 of penetration and stop there, stably,
   with the pose inside the box and no candidate.

The study summary, then, is this. Every constructive channel the record has opened is now closed with a
number: single-seam block + strip families (docs 109, 114), exact parametric tilings with 12.3M
constructions (doc 127), composites of our own beats under the defect budget (doc 129), and now the
`n = 5` diamond frame and a bottom-up relaxation (this doc). The score stands at `22.208484395` over 555
beats and 445 ties, with 244 certified. What remains is exactly what doc 129 §6 named: a **new
low-defect pose inside the band** — a packing whose side is under `K` at a row with `r ≤ 25`, built from
a contact graph nobody has written down yet, not from any rearrangement of what the table already holds.
The three routes this study has used to find such poses (replication, seam templates, diamond frames)
all inherit a defect that the band cannot pay; the next one will have to start from the contact graph.
