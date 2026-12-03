# 127 — From-scratch exact parametric tilings: 12.72M constructions, zero grid beats

Run 175 · 2026-12-02 · governed by `DIRECTORS-NOTE.md`

## 0. The answer in one paragraph

**The from-scratch constructor works, and for the families actually enumerated its sweep is a clean
negative.** `scripts/parametric_tiling.py` builds axis blocks, tilted strips and diagonal corridors at
primitive rational spinors `(cos, sin) = ((q²−p²)/(p²+q²), 2pq/(p²+q²))`, `gcd(p,q)=1`, `p<q≤30`, with
**integer-exact** bounding boxes (`L = L_num/d`, `d = p²+q²`) and zero overlap by construction; the
exact `qsqrt2` SAT gate checks every emitted layout. The `--selftest` passes **11/11** (A, C, D, E, G,
H, I, O exact; a duplicated cell refused; the delivered n = 5 and n = 10 benchmarks gated). The main
sweep enumerated **12,326,500** constructions (A–I) and the staggered F pass **389,655**, over **509**
rows of the r = K²−n ∈ 5..26 band in n ≤ 1000: **zero rows have L < K − 1e-9**. Six rows
(n = 42, 56, 57, 72, 73, 74) achieve exactly L = K, which is below their delivered side only by the
CSV's 1.8e-9 render pad; those are ties, not grid beats, and were not promoted. **No C1–C4 promotion;
score stands at 22.208484395.**

## 1. The constructor

`scripts/parametric_tiling.py`, exact `Fraction` throughout. A spinor `(p, q)` has
`d = p²+q²`, `c = (q²−p²)/d`, `s = 2pq/d`; every side is computed as `L_num/d` in integer arithmetic.

| family | layout | exact side | N |
|---|---|---|---:|
| **A** | `[block a×b][strip m →]` | `max(a+mc+s, b, ms+c)` | `ab+m` |
| **C** | `[block a×b]` over `[strip m]` | `max(a, mc+s, b+ms+c)` | `ab+m` |
| **D** | `[block a×b][strip m][block e×e]` | `max(a+mc+s+e, b, e, ms+c)` | `ab+m+e²` |
| **E** | `[block a×b]` over `[strip m]` over `[block e×e]` | `max(a, mc+s, e, b+ms+c+e)` | `ab+m+e²` |
| **G** | diagonal chain `A + ribbon m + B` | `max(a+mc+s+e, b+ms+c+e)` | `ab+m+e²` |
| **H** | **two-zone L-channel**: block `a×b`, corridor ribbon `m`, far block `e×f`, both zones at opposite corners of the bbox; the corridor's exact clear width is `c+s` | `max(a+mc+s+e, b+ms+c+f)` | `ab+m+ef` |
| **I** | **corner-notched block**: `a×a` block with a `k×k` top-right notch, ribbon `m` from the notch's inner corner, far block `e×e` | `max(a, a−k+mc+s+e, a−k+ms+c+e)` | `a²−k²+m+e²` |
| **O** | `a×a` block minus the top-right cell + corner diamond | `a + (c+s)/2` | `a²` |
| **F** | three stacked blocks, two tilted strips (bounded `q≤12`) | `max(a, m₁c+s, m₂c+s, b₁+b₂+b₃+(m₁+m₂)s+2c)` | `a(b₁+b₂+b₃)+m₁+m₂` |

The strips are separated by construction: a right strip's leftmost point is the block's right edge, a
top strip's bottom edge is the block's top, and the diagonal families place each block at the
corridor's far corner. **H** is the true two-zone L-shape: A and B occupy opposite corners of the
overall box and the tilted corridor between them is exactly the ribbon's `c+s` channel. **I** cuts a
`k×k` notch from the block and runs the corridor out of it. The O diamond nests in the removed cell
because `(c+s)/2 ≤ 1`. Every layout is passed to the exact gate before it is reported.

`--selftest` output (11/11):

```
A (1,2,2,2,1): N=5 L=3.400000000 ok=True viol=0
C (1,2,2,2,1): N=5 L=3.400000000 ok=True viol=0
D (1,2,2,2,1,2): N=8 L=5.400000000 ok=True viol=0
E (1,2,2,2,1,2): N=8 L=5.400000000 ok=True viol=0
G (1,2,2,2,1,2): N=8 L=5.400000000 ok=True viol=0
H (1,2,2,2,1,2,3): N=7 L=5.400000000 ok=True viol=0
I (1,2,3,1,1,1): N=8 L=3.000000000 ok=True viol=0
O (1,2,2): N=4 L=2.700000000 ok=True viol=0
duplicate control: ok=False viol=1
delivered n=5: L=2.707106782 ok=True (<3=True)
delivered n=10: L=3.707106783 ok=True (<4=True)
selftest: 11/11 PASS
```

## 2. Sweep and removal closure

For every `K = 1..32` and `r = 5..26` with `n = K²−r` in 1..1000 and `ceil(√n) = K`, the sweep
enumerates sub-K block sizes `a, b ∈ {max(1,K−4) … K−1}` (a block of side ≥ K cannot be in an `L < K`
layout), the corridor lengths fixed by `n`, all primitive `p < q ≤ 30`, and the H/I corridor and notch
variants. The F family is a separate bounded pass (`q ≤ 12`, block heights `{1, K//2, K−1}`). A
construction with `N` squares at `L` covers every row `n ≤ N` by removal; the closure is propagated as
a suffix minimum of `L` over `N ≥ n`, using the full-construction side as the conservative upper
bound.

| outcome | count |
|---|---:|
| main-family constructions (A/C/D/E/G/H/I/O) | **12,326,500** |
| staggered F constructions | **389,655** |
| band rows checked (r = 5..26, n ≤ 1000) | **509** |
| rows with **L < K − 1e-9** | **0** |
| rows at L = K that beat the delivered side (pad ties) | 6 (n = 42, 56, 57, 72, 73, 74) |

### The exact clearances, by K

| K | rows | best margin L−K | family / row |
|---:|---:|---:|---|
| 4 | 2 | **0** (tie) | C, n = 10 |
| 5–6 | 4/6 | **0** (tie) | C, n = 17, 26 |
| 7–9 | 8/10/12 | **0** (tie) | I, n = 37, 50, 65 |
| 10 | 14 | +2.814474e-2 | A, n = 82 |
| 11 | 16 | +2.757036e-2 | A, n = 101 |
| 12 | 18 | +2.699598e-2 | A, n = 122 |
| 13 | 20 | +2.642160e-2 | A, n = 145 |
| 14 | 22 | +2.584721e-2 | A, n = 170 |
| 15–21 | 22 each | +0.101091 … +0.507754 | A |
| 22–31 | 22 each | **+0.5166571** | O |
| 32 | 3 | +3.117748 | D |

The six L = K rows are exactly the ties at the grid side; their delivered sides are K + 1.8e-9 because
of the CSV render pad, so a `rows beating the delivered side` screen reports them. They are **not**
grid beats (`L < K − 1e-9` fails), and promoting them would only recover the render pad, not a
geometric improvement. **No promotion.**

The staggered F pass is also empty: 389,655 constructions, 0 grid beats, 0 true delivered-side beats
beyond the same pad ties. H and I are included in the main count; they tie the grid at K = 7..9 via the
notched block but do not go below K.

## 3. What this negative does and does not say

**It says:** within families A–I, at the enumerated sub-K block sizes (K−4…K−1) and all primitive
spinors `q ≤ 30` (F at `q ≤ 12` and three block heights), no construction reaches `K − 1e-9` on any
row of the open band. The best is a tie at K, and the target K = 11..14 rows sit
`+2.58e-2…+2.76e-2` above K. The structural reason for the block+strip families is exact: every strip
has `c+s ≥ 1`, so it cannot fit a sub-unit margin.

**It does not say:** anything about all rational packings, all block sizes, or non-parametric
rearrangements. A construction outside A–I (for example a multi-domain staggered lattice with two
independent seam directions, or blocks not aligned to the sweep's K−4…K−1 grid) is not enumerated
here and remains open. The earlier wording that a beat "needs a non-parametric rearrangement" was
broader than this sweep supports; the measured statement is the family-scoped one above.

## 4. Ledger

- No candidate passed C1–C4; the six L = K rows are pad ties and were not promoted.
- `submission.csv` and the root `WHITEBOARD.md` are untouched; score **22.208484395** (555 beats, 445
  grid ties), unchanged; Item 5 not run.
- `scripts/parametric_tiling.py` writes no files and promotes nothing; floats appear only in display.

## 5. Guards and reproduction

```
python3 scripts/parametric_tiling.py --selftest   # 11/11 PASS
python3 scripts/parametric_tiling.py --sweep      # 12,326,500 constructions, 0 grid beats
python3 scripts/parametric_tiling.py --staggered  # 389,655 constructions, 0 beats
python3 scripts/sqscore.py --guard
python3 scripts/record_guard.py
python3 scripts/cert_tally.py
python3 scripts/glm_wheels.py --audit
```

Scope: the main sweep enumerates sub-K block sizes (K−4…K−1), all primitive spinors q ≤ 30, and the
H/I corridor variants; F is bounded to q ≤ 12 and three block heights. This is a bounded enumeration
of the named families, not a proof over all rational packings.
