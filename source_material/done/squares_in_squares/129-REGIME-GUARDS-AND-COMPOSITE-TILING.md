# 129 — Regime guards and the composite tiling scan

Run 177 · 2026-12-03 · governed by `DIRECTORS-NOTE.md`

**Score unchanged: 22.208484395** over 1,000 rows — **555 beats**, **445 grid ties**, **244 of the 555
beats carry an exact certificate**. `submission.csv` and the root `WHITEBOARD.md` are untouched.

This run does two things. It turns doc 128's regime taxonomy into an **executable guard** (`record_guard`
R5), so the checkpoint cannot go stale without a guard firing. And it runs the first **exact composite
scan** over the 293 open ties: 1,306,998 replication and tiling constructions, decided in `Decimal` and
integers with no solver and no relaxation, in **5.3 s**. **Zero open ties are beaten.** The zero is not a
budget artefact: a defect-budget theorem (below) excludes most of the band outright and bounds the rest to
a nine-row component set, which the scan enumerates completely.

---

## 1. R5 — the regime guard

Doc 128 is a *record*: it fixes 149 grid-lock / 509 frontier / 342 saturated rows, the beat split
1 / 212 / 342, the tie split 152 locked + 293 open, the totals 555 / 445, the score, and the certificate
union 244. Before this run nothing checked any of those integers against the delivered table. R3 anchors
the beat counts (`\d{3}/1000` claims in prose) to `sqscore`, and R4 checks `src` labels against poses; a
promotion that moved one tie to a beat inside the frontier band would leave doc 128's taxonomy silently
wrong and **no guard would fire**, because none of `149`, `509`, `342`, `152`, `293`, `244` is a beat count.

R5 closes that. `synthesis_census.EXPECTED` holds the twelve checkpoint entries, and
`synthesis_census.regime_counts()` re-derives them from `submission.csv` + `table.json` + the catalogue
(`status: proved`) + `cert_tally.tally()`, in `Decimal` only:

| key | value | how it is computed |
|---|---|---|
| `score` | 22.208484395 | `Σ (L/√n − 1)` in `Decimal`, 9 dp |
| `beats` / `ties` | 555 / 445 | `L < K − 1e-12` on the table |
| `grid_lock` / `frontier` / `saturated` | 149 / 509 / 342 | `r = K² − n` at `≤ 4`, `5..26`, `≥ 27` |
| `grid_lock_beats` / `frontier_beats` / `saturated_beats` | 1 / 212 / 342 | the same split, beats only |
| `ties_locked` / `ties_open` | 152 / 293 | ties at `r ≤ 4` or catalogue-proved; the rest |
| `certificates` | 244 | `cert_tally.tally()["union"]` |

Two properties make it safe. First, the fast path is *checked against the full census*: `census()` asserts
`regime_counts()["beats"] == sqscore.beats`, `["ties"] == sqscore.grid` and the same 9-dp score before it
writes its ledger, so a table that made the two disagree would stop the census rather than pass both.
Second, the guard has a **negative control**: planting `ties_open = 294` and `beats = 554` in `EXPECTED`
makes `check_expected()` return exactly those two drifts, and `record_guard` turns each into an R5
violation naming the document, the key, the recorded value and the current one. On the delivered table the
drift list is empty and the guard's summary line now carries the counts:

```
[record_guard] delivered 22.208484395, beats 555, rows 1000; regimes 149/509/342,
ties 152 locked + 293 open, certificates 244; ...
```

`cert_tally.py` was refactored for this (its `main()` became `tally()` + an unchanged printer); its output
and exit status are byte-identical to run 170's.

---

## 2. The defect budget — the theorem the scan is built on

Let a box of side `L` hold disjoint components `C_i`, each with bounding-box side `L_i` and `n_i` cells,
`N = Σ n_i`. Because the components are disjoint and inside the box, `Σ L_i² ≤ L²`. Hence

```
    Σ e_i ≤ L² − N,          e_i = L_i² − n_i          (the component's bbox defect)
```

A grid beat needs `L < K = ceil(√N)`, so `L² < K² = N + r`, so

```
    Σ e_i < r.                                          (the budget)
```

This is exact — no tolerance, no rounding, no solver. Two consequences drive everything below:

- **Replication.** A `k × k` copy has `N = k²n₀` and `L = kL₀`, so `Σe = k²e₀` and a beat needs
  `k² e₀ < r(N)`. For the open band (`r ≤ 26`) that forces `e₀ < 6.5`: **only the nine** lowest-defect
  rows can ever replicate into a hit.
- **Joins.** A four-component join needs `Σ e_i < r ≤ 26`. The nine smallest component defects are
  `2.328427, 3.743, 4.032, 4.861, 4.869, 5.260, 5.571, 5.599, 5.924` (`n = 5, 10, 11, 17, 19, 18, 27,
  26, 28`), and **the four smallest sum to 14.963426676**. So no four-component join can beat any open
  tie with `r ≤ 14` — **213 of the 293 are excluded by theorem, not by enumeration** — and the remaining
  **80** can only be reached by drawing all four components from those nine rows.

The defect distribution makes the budget bite: of the 555 beats, **9** have `e < 6`, **69** have `e < 13`,
**407** have `e < 26`, and the median is `22.469` — close to the whole budget. This is why the scan is
seconds rather than years, and why its zero is informative.

---

## 3. Family (a) — uniform `k × k` replication

**224 constructions** (`k ≥ 2`, `k²n₀ ≤ 1000`), every one enumerated, every side exact (`k · L₀`).
**0 open ties beaten.** Four constructions do beat their own ceiling, and they are worth naming because
they show the mechanism works and why it does not transfer:

| `n₀` | `k` | `N` | `L = kL₀` | `K(N)` | margin | delivered side at `N` | gap |
|---|---|---|---|---|---|---|---|
| 157 | 2 | 628 | 25.986605227 | 26 | −0.013394773 | 25.535533908 | +0.451071320 |
| 183 | 2 | 732 | 27.999160361 | 28 | −0.000839639 | 27.535533908 | +0.463626453 |
| 211 | 2 | 844 | 29.987099256 | 30 | −0.012900744 | 29.535533908 | +0.451565348 |
| 241 | 2 | 964 | 31.974234194 | 32 | −0.025765806 | 31.535533908 | +0.438700286 |

All four are in the saturated band (`r = 48, 52, 56, 60`), where the table is already `0.44–0.46` better.
The best replication cannot reach an open tie at all: `L = 31.974` puts its coverage window at
`(floor(L)², N] = (1022, 964]`, which is empty — and the sole open tie with `K = 32` is `n = 1000`, 36
cells above the construction. The closest approach to a *delivered* side is a different case: the `2 × 2`
of `n = 5` sits at `5.414213565` against the delivered `5.000000002` at `n = 20`, a clearance of
`+0.414214`.

---

## 4. Family (b) — 4-quadrant guillotine joins

Four beaten rows (with repetition — copies are legal) at offsets `(0,0)`, `(L₁,0)`, `(0,L₁)`, `(L₁,L₂)`;
side `L = max(L₁+L₂, L₃+L₄, L₁+L₃, L₂+L₄)`. The budget leaves **407 components** with `e < 26`; the
depth-first enumeration over them, pruned by `Σe < 26`, `n ≤ 1000` and `L_i + L_j < 32`, visits
**20,800 leaves** — the complete set of four-component joins that can possibly beat. **0 beat their own
ceiling** (best `11.242640690` at `N = 104`, four copies of `n = 26`, versus `K = 11`, `+0.242641`), and
**0 open ties are beaten**; the closest to a delivered side is the same `2 × 2` of `n = 5` at
`+0.414214`.

The reason is structural, and the budget states it: a join inherits the components' defects, and four
components that are each within `K_i` of their own row still sum to a side above the ceiling of their
union. For the 213 ties with `r ≤ 14`, no join of *any* four beaten rows can work (the four best defects
already sum to 14.963). For the other 80, the enumeration above is exhaustive and empty.

---

## 5. Family (c) — `L`-margin / notched border tiling

An `a × a` axis block at the corner, copies of a beaten packing of side `s = L − a` in the top strip
(height `s`, width `L`) and the right strip (width `s`, height `a`), with the strip leftovers filled by
axis unit cells. The construction is area-exact: `N = L² − m·e_sub` with `m = m_top + m_right`, so the
budget is exactly `m·e_sub < r` — and `m ≥ 2` bounds the sub-rows to `e_sub < 13`, the 69 candidate rows.
A second pass lets the top and right strips use *different* packings.

**1,285,974 constructions** (5,172 single-type + 1,280,802 mixed strips), **4,370 beat their own ceiling**,
**0 open ties beaten**. The best ceiling margin is `a = 1` with `n_sub = 626` at `N = 677`:
`L = 26.520815282 < K = 27` (margin `−0.479184718`), but the delivered side at 677 is `26.520815284`, so
this is the delivered recipe's own construction re-derived, not a beat. The closest approach to any
delivered side is at `n = 332`: `a = 1` with `n_sub = 297` gives `L = 18.739455562` against the delivered
`18.739455577`, i.e. `1.5e-8` below — worth `8.2e-10` of score, under the 1e-9 floor, at a row that is
not an open tie (`r = 29`). Nothing to promote.

---

## 6. What the 293 open ties would need

The open band is `r = 5..26`, and its `r`-histogram is front-loaded: 23 ties at `r = 5`, 26 at `r = 6`,
falling to 2 at `r = 24`, 1 at `r = 25`, 0 at `r = 26`; the largest open tie is `n = 1000` (`r = 24`).
Only **80** of the 293 have `r ≥ 15`, the threshold below which the four-component budget cannot be met by
*any* four beaten rows. For those 80, a composite must be built from the nine rows with `e < 6` — and the
two families that do exactly that (b, and c with `a = 1`) are enumerated above and return nothing.

So the barrier is now a *defect* barrier, stated where it can be attacked: a composite beats an open tie
with budget `r` only if its components' defects fit inside `r`, and every delivered beat has `e ≥ 2.328`
(so at most `⌊(r−1)/2.328⌋ ≤ 10` components, and at `r = 5` at most one). The rows whose defects are small
enough to matter are exactly the low rows (`n = 5, 10, 11, 17, 18, 19, 26, 27, 28`) — the nine the scan
draws from. A family that wants the frontier must produce a *new* low-defect pose **inside** the band, not
rearrange the existing ones.

---

## 7. The promotion gate

No candidate beat a delivered side at an open tie, so C1–C4 were **not entered** and nothing was promoted.
The gate path is nevertheless implemented and control-tested, so a future hit is one call from a verdict:
`build_replication` lays `k × k` copies in exact `Decimal`, `gate_cells` snaps each angle to a rational
spinor (`snap_certify.snap_t` / `spinor`, field `Q`) and runs the exact `qsqrt2.gate` on `Fraction`
coordinates. The control is the `2 × 2` of the `n = 118` grid: **472 cells, side 22.000000004, gate ok,
0 violations** — the same route run 162 used for C1. `n = 5`'s `2 × 2` (the closest case in (b)) is
correctly *not* a candidate: `5.414213565` against `5.000000002`.

---

## 8. Deltas against doc 128 and the guards

Doc 128's twelve checkpoint entries are reproduced **exactly** — no delta, which is what R5 now enforces
on every guard call. `sqscore.py --guard` reports 22.208484395 / 555 / 445; `cert_tally.py` reports
union 244 of 555 (243 issued, 213 valid, 30 stale, 31 imported); `glm_wheels.py --audit` reports
**708 functions, 0 offenders**; `composite_scan.py --selftest` is **4/4**. The new scripts decide in
`Decimal`, integers and `Fraction` only (the sole `float()` calls are print formatting), and they are
discovery instruments, so they are not added to the byte-audit list — the certification side's 708-function
count is unchanged.

---

## 9. Ledger and reproduction

```
python3 scripts/composite_scan.py --selftest     # 4/4: budget, positive + negative control, gate
python3 scripts/composite_scan.py                # 1,306,998 constructions, 5.3 s
python3 scripts/synthesis_census.py             # the census, and the fast/full agreement assert
python3 scripts/record_guard.py                  # R1–R5
python3 scripts/cert_tally.py                    # 244 of 555
python3 scripts/glm_wheels.py --audit            # 708 / 0
```

The scan's ledger is `workspace/push/composite_scan.json`: per family the construction count, the leaves
visited, the number that beat their own ceiling, the closest case, the hits (empty) and the whole hit list
if a future table produces one.

---

## 10. What this run adds to the record

1. **Doc 128 is now enforced, not just written.** R5 re-derives the taxonomy from the CSV on every guard
   call; a promotion in the frontier band can no longer leave the checkpoint stale.
2. **The composite channel is closed for three families — with a reason, not a search budget.** The
   defect budget `Σe_i < r` is a theorem; it excludes 213 of the 293 open ties for all four-component
   joins, and it reduces the other 80 to a nine-row component set that the scan enumerates completely.
3. **The 293 open ties are not reachable by rearranging our own beats.** All three families together
   (1,306,998 constructions, 5.3 s) beat zero of them, at any side, by any margin. The next constructive
   attempt has to produce a *new* low-defect pose in the band; the enumeration says where the budget is.
