# 127 — From-scratch exact parametric tilings: 6.49M constructions, zero beats

Run 175 · 2026-12-02 · governed by `DIRECTORS-NOTE.md`

## 0. The answer in one paragraph

**The from-scratch constructor works and its sweep is a clean negative.** `scripts/parametric_tiling.py`
builds axis blocks and tilted strips/ribbons at primitive rational spinors
`(cos, sin) = ((q²−p²)/(p²+q²), 2pq/(p²+q²))`, `gcd(p,q)=1`, `p<q≤30`, with **integer-exact** bounding
boxes (common denominator `d=p²+q²`, side `L = L_num/d`) and a zero-overlap guarantee by construction;
the exact `qsqrt2` SAT gate confirms every emitted layout. The `--selftest` passes **8/8**: all five
families exact, a duplicated cell refused, and the delivered n = 5 (2.707106782 < 3) and n = 10
(3.707106783 < 4) benchmarks gated exactly. The sweep enumerated **6,101,756** main-family
constructions (A/C/D/E/G/O) and **389,655** staggered two-strip constructions (F), across **509 rows**
of the r = K²−n ∈ 5..26 band in n ≤ 1000: **zero rows beat the grid (L < K−1e-9) and zero rows beat
the delivered side**. The closest any family comes is a **tie at K** (n = 5 at 3, n = 10/11 at 4);
for the target rows K = 11..14 the best margin is **+2.6e-2…+2.76e-2**, and from K = 22 it is the
corner diamond's **K + 0.5166571**. **No candidate entered C1–C4; nothing was promoted; score stands at
22.208484395.**

## 1. The constructor

`scripts/parametric_tiling.py`, exact `Fraction` throughout. A spinor `(p, q)` has
`d = p²+q²`, `c = (q²−p²)/d`, `s = 2pq/d`; a layout's side is computed as `L_num/d` with integer
arithmetic, so the comparison to `K` is exact.

| family | layout | exact side | N |
|---|---|---|---:|
| **A** | `[block a×b][strip m →]` | `max(a+mc+s, b, ms+c)` | `ab+m` |
| **C** | `[block a×b]` over `[strip m]` | `max(a, mc+s, b+ms+c)` | `ab+m` |
| **D** | `[block a×b][strip m][block e×e]` | `max(a+mc+s+e, b, e, ms+c)` | `ab+m+e²` |
| **E** | `[block a×b]` over `[strip m]` over `[block e×e]` | `max(a, mc+s, e, b+ms+c+e)` | `ab+m+e²` |
| **G** | diagonal chain `A + ribbon m + B` | `max(a+mc+s+e, b+ms+c+e)` | `ab+m+e²` |
| **O** | `a×a` block minus the top-right cell + corner diamond | `a + (c+s)/2` | `a²` |
| **F** | three stacked blocks, two tilted strips | `max(a, m₁c+s, m₂c+s, b₁+b₂+b₃+(m₁+m₂)s+2c)` | `a(b₁+b₂+b₃)+m₁+m₂` |

The strips are separated by construction: a right strip's leftmost point is the block's right edge
(`x = a`), a top strip's bottom edge is the block's top (`y = b`), and the diagonal chain places each
block at the ribbon's far corner. The O diamond nests in the removed corner cell because its
half-diagonal `(c+s)/2 ≤ 1`; the exact gate confirms the zero-overlap claim for every family.

`--selftest` output:

```
A (1,2,2,2,1): N=5 L=3.400000000 ok=True viol=0
C (1,2,2,2,1): N=5 L=3.400000000 ok=True viol=0
D (1,2,2,2,1,2): N=8 L=5.400000000 ok=True viol=0
E (1,2,2,2,1,2): N=8 L=5.400000000 ok=True viol=0
O (1,2,2): N=4 L=2.700000000 ok=True viol=0
duplicate control: ok=False viol=1
delivered n=5: L=2.707106782 ok=True (<3=True)
delivered n=10: L=3.707106783 ok=True (<4=True)
selftest: 8/8 PASS
```

## 2. Sweep and removal closure

The sweep targets the open band: for every `K = 1..32` and `r = 5..26` with `n = K²−r` in 1..1000 and
`ceil(√n) = K`, it enumerates sub-K block sizes `a, b ∈ {max(1,K−4) … K−1}` (a block of side ≥ K
cannot be in an `L < K` layout), the strip length `m = n − ab` (and the D/E/G variants with `m₂`), and
all primitive `p < q ≤ 30`. The F family is a separate bounded pass (`q ≤ 12`, block heights
`{1, K//2, K−1}`). A construction with `N` squares at `L` covers every row `n ≤ N` by removal; the
sweep propagates that closure as a suffix minimum of `L` over `N ≥ n`, using the full-construction
side as the (conservative) upper bound.

| outcome | count |
|---|---:|
| main-family constructions (A/C/D/E/G/O) | **6,101,756** |
| staggered F constructions | **389,655** |
| band rows checked (r = 5..26, n ≤ 1000) | **509** |
| rows with **L < K − 1e-9** | **0** |
| rows beating the delivered side | **0** |

### The exact clearances, by K

| K | rows | best margin L−K | family / row |
|---:|---:|---:|---|
| 4 | 2 | **0** (tie) | C, n = 10 |
| 5–8 | 4/6/8/10 | **0** (tie) | C, n = 17, 26, 37, 50 |
| 9 | 12 | +2.871913e-2 | A, n = 65 |
| 10 | 14 | +2.814474e-2 | A, n = 82 |
| 11 | 16 | +2.757036e-2 | A, n = 101 |
| 12 | 18 | +2.699598e-2 | A, n = 122 |
| 13 | 20 | +2.642160e-2 | A, n = 145 |
| 14 | 22 | +2.584721e-2 | A, n = 170 |
| 15–21 | 22 each | +0.101091 … +0.507754 | A |
| 22–31 | 22 each | **+0.5166571** | O |
| 32 | 3 | +3.117748 | D |

The only zero margins are **ties at the grid side K** (n = 5, 10, 11, 17, 26, 37, 50); no family
reaches below K. For the brief's first target rows: n = 101..116 (K = 11) have their best parametric
side at **K + 2.757e-2**, and the r = 9/10 rows n = 111/112 sit above that minimum — the block+strip
geometry cannot close the sub-K gap, because every strip has `c+s ≥ 1` and therefore cannot fit a
margin below one unit.

The staggered F pass is also empty: 389,655 constructions, **0 grid beats, 0 delivered beats**. The
diagonal-chain G and two-zone D/E families are included in the main count; their ribbon length makes
the side larger than the block+strip minimum, never smaller.

## 3. Why this is a negative, not a failed run

The constructor is the requested object: from scratch, exact Fractions, zero overlap before any
optimisation, analytic bounding boxes, all primitive spinors `q ≤ 30`, removal closure applied. What it
measures is that these parametric families are **grid-dominated on the open band**: the best they can
do is tie the grid at small K and sit `2.6e-2…0.52` above K for the target rows. A beat of the open
ties needs a non-parametric rearrangement (the 293 truly open ties in the study's census), not another
block+strip enumeration.

## 4. Ledger

- No candidate passed C1–C4; C1/C2 were not entered because no constructed side is below the delivered
  side. `submission.csv` and the root `WHITEBOARD.md` are untouched.
- Score **22.208484395** (555 beats, 445 grid ties), unchanged; Item 5 not run.
- `scripts/parametric_tiling.py` is the new instrument; it writes no files and promotes nothing.
- Floats appear only in display (`float(L)`); every side, margin and gate is exact `Fraction`.

## 5. Guards and reproduction

```
python3 scripts/parametric_tiling.py --selftest   # 8/8 PASS
python3 scripts/parametric_tiling.py --sweep      # 6,101,756 constructions, 0 beats
python3 scripts/parametric_tiling.py --staggered  # 389,655 constructions, 0 beats
python3 scripts/sqscore.py --guard
python3 scripts/record_guard.py
python3 scripts/cert_tally.py
python3 scripts/glm_wheels.py --audit
```

Scope note: the main sweep enumerates sub-K block sizes (K−4…K−1) and all primitive spinors q ≤ 30;
the staggered F pass is bounded to q ≤ 12 and three block heights. This is a bounded enumeration of
the named families, not a proof over all rational packings.
