# 120 — Testing the radix-grid application (§8.3): a true theorem about a subfamily, asserted as a necessity

*2 December 2026. Tests `exact_arithmetic_study/exact_arithmetic_visibility_study_002.pdf` §8.3 against the
1000-row table this study already holds. Instrument: `scripts/radix_packing_test.py` (one run, no floats
decide anything — the sides are read from `table.json` and the CSV, the closed form is Decimal at 40
digits).*

## 1. The claim, quoted

> "For grid-aligned packing of n unit squares, the minimal container side is ceil(sqrt(n)); when sqrt(n)
> is itself an integer the packing is perfect with zero waste, which corresponds exactly to the diagonal
> identity line n=d on the radix grid. When n is not a perfect square, a tilted packing can beat the
> orthogonal default, **but only if the rotation angle's sine and cosine are both rational** — which
> requires a primitive (coprime) Pythagorean triple (a,b,c) … These primitive rational angles correspond
> precisely to the coprime coordinates (gcd(a,b)=1) … tilting a packing by a non-coprime angle causes the
> lattice points to clash and forces the container size upward, increasing the waste score."

## 2. Four separable parts, tested

| part | statement | result |
|---|---|---|
| C1 | `L(n) <= ceil(sqrt n)` for every n, equality on the grid packings | **holds** — 1000/1000; **445** rows sit exactly on the grid side, **555** strictly below |
| C2 | `n = m²` ⇒ `L(n) = m` exactly (zero waste) | **holds** — all 31 squares, to the table's 1e-9 |
| C3 | every beat over the grid is achieved at **rational** sin/cos | **false** — refuted at n = 5, and by the poses themselves |
| C4 | "non-coprime angle" is a distinct angle that clashes | **does not parse** — a non-primitive triple is a scale of a primitive one |

The 445/555 split matches the study's own numbers after the house import (was 446/554), which is a free
cross-check that the test reads the delivered table and not a copy.

## 3. C3 is false, and the smallest non-square row is the counterexample

```
n = 5:  grid side ceil(sqrt 5) = 3      table 2.7071067824
        closed form 2 + sqrt(2)/2 = 2.707106781186547524400844362104849039285
        agreement 1.26e-9  (the table's 1e-9 import inflation)
```

The 5-square packing is the classic one: four in a 2×2 block, the fifth tilted **45°** into the middle.
At 45°, `sin = cos = √2/2` are **irrational**, and there is no Pythagorean triple anywhere in the
construction. So the first row that leaves the grid already contradicts "only if".

It is not a corner case. From the delivered poses of the 555 beat rows, with each angle reduced mod π/2
and measured by the smallest denominator its `tan(θ/2)` needs to reproduce the angle to 1e-9:

* **177** rows keep every angle inside a rational spinor with `q <= 1e5` — the Pythagorean subfamily;
* **137** rows need `q >= 1e8` for a 1e-9 match — they are not small-denominator rational poses at all.

So the condition the claim calls necessary is absent from the majority of the rows that beat the grid.
Rational spinors describe a **subfamily**, not a law.

## 4. C4/C5 do not parse

`(3,4,5)` and `(6,8,10)` are the same direction: the spinors agree to machine precision
(0.600000000000000, 0.800000000000000). Scaling a triple by k does not produce a new angle, so there is no
"non-coprime angle" at which lattice points could clash — `gcd(a,b)=1` is a statement about the
**representation** of a rational direction, not about the rotation. The clash sentence has no referent.

## 5. What is true, and the application of the method that does work

The parts that hold are the orthogonal ones, and they are worth keeping: the grid default is a genuine
lower-value construction, `L(n) <= ceil(√n)` is a real bound, the perfect squares are exactly `n = d`, and
the identity line is a faithful picture of that row set.

The **method** — decide in exact arithmetic, not in floats — has a working application in this very study,
and it is the one the table is built on:

1. **Certification.** Every promoted row is decided by the float-free gate: 27 imported rows, 231 rows with
   a frozen-angle certificate, the whole 22.209488272 score resting on the CSV being legal, which is
   decided in `Fraction` with no tolerance.
2. **The Pythagorean subfamily is a construction, not a necessity.** 177 of the 555 beat rows have every
   recorded angle within 1e-9 of a rational spinor with `q <= 1e5` — they *admit* that representation, they
   are not exact poses themselves (the CSV is decimal). Our own exact ones are the 27 imported rows, whose
   witnesses are literally rational spinors. That is the correct use of the radix-grid intuition: rational
   spinors give poses whose legality is free to decide, so they are the right *construction* subfamily —
   not the only possible packing.

## 6. The boundary, and what it says about the QP failure

§8.4 of the paper makes the point itself: the radix grid "never asks whether rounding corrupted a decision,
because no rounding ever occurs in its computation". Exactness there is a property of the **object**, built
from integers. It is not a property of a **search**.

That is exactly the line this study's regularizer fell over (doc 119 §11). A float QP reached a pose with
2e-12 of penetration and the exact gate still refused it, because the object handed to the gate had been
produced by rounding; the poses that certify are the ones *constructed* from rational spinors and then moved
by rational amounts. The method's boundary is therefore:

> **exact objects are cheap to decide; exact searches are not.** Build the pose exactly, decide it exactly;
> do not expect a numerical search to land in a zero-tolerance set.

That statement is worth more than the §8.3 application, and it is supported by both studies' data.

## 7. If a working geometric application is wanted

Two candidates, in order of cost:

1. **Construct in the subfamily and certify.** Generate packings whose angles are primitive Pythagorean
   (`t = p/q`, small `q`), certify each with the existing gate, and measure whether any beat the current
   table on a row that is still above the floor — the 177 rational-spinor rows say the construction class
   is viable. This is a real use of the coprime structure: it is the set where exactness is free.
2. **Ask the grid a question about the table it can answer exactly.** The radix layer decides termination
   of `n/d` exactly; the packing analogue is the exact comparison `L(n) < L(n-1)`-style chain laws, which
   the study already certifies in `Fraction` (`chain3`). Extending the chain law's exact-decidability over
   more rows is a float-free application that does not depend on the false necessity claim.

---

## 8. Addendum after review — the angle test made exact, and the two constructions run

### 8.1 The angle test is a theorem now, and the scan was a screen

The review was right: the §3 denominator scan multiplied floats (`math.tan`, `Fraction(t)` on a float,
`math.atan` back), so the document's "no floats decide anything" was true of C1/C2/C4 and false of that
scan. It is now split in two, and only the first decides anything.

**Exact, by theorem.** Of the 1000 rows, **445** have every recorded angle exactly `0`; every other row
carries a **nonzero rational** angle (the CSV stores 12-dp decimals, read as exact Fractions).

> **Theorem (Lindemann–Weierstrass).** If θ ∈ ℚ and both cos θ and sin θ are rational, then θ = 0.
> *Proof.* e^{iθ} = cos θ + i sin θ ∈ ℚ(i) is algebraic, iθ is algebraic, and e^α is transcendental for
> every nonzero algebraic α; hence iθ = 0.

> **Corollary.** No row with a nonzero recorded angle is exactly a rational-spinor pose *at that angle*.
> The rational-spinor representation is always an approximation, whose error is measurable.

That is a stronger statement than the paper's claim and it inverts its emphasis: a rational **direction**
is an *irrational angle*. "Rational sin and cosine" is a statement about the pose's representation, not
about a rational number of radians — which is why the subfamily is constructible and why the CSV can
never be exactly inside it except trivially.

**Screen, labelled.** The `177 of 555 / 137 need q ≥ 1e8` figures are a float screen of how closely a
decimal angle approaches a small-denominator spinor. They measure approximation quality, nothing else, and
are now printed under that label. The refutation of C3 does not rest on them: n = 5 is closed-form.

### 8.2 Construct in the subfamily and certify — all 1000 rows

`scripts/pythagorean_certify.py` snaps each row's pose to rational spinors and gates it exactly at the
row's own side. Centres are kept **exact at 1e-12** (the CSV's own resolution), so the only substitution is
the angle; an earlier 1e-10 quantisation made 69 axis-aligned rows fail on a 5e-11 centre shift, which was
an artifact of the instrument, not of the table. The fast gate selects candidate pairs by each square's
bounding box (a superset of the exact prune) and runs the certified `QS.pair_axes` on those; it returns
identical verdicts to `QS.gate` on n = 5, 127, 132, 600, 1000, and the script refuses to run if they differ.

| | q ≤ 100 | q ≤ 1000 |
|---|---|---|
| axis-aligned rows legal at their own side | **445 / 445** | **445 / 445** |
| tilted rows legal at their own side | **5 / 555** | **8 / 555** |
| total | 450 / 1000 | 453 / 1000 |
| failing tilted rows: median overshoot | 1.0·10⁻⁵ | 5.2·10⁻⁸ |
| failing tilted rows: max overshoot | 9.8·10⁻⁴ | 7.1·10⁻⁵ |

The tilted rows that do certify are `q ≤ 100` → {50, 171, 198, 230, 487}; `q ≤ 1000` adds {5, 202, 680}.

**Reading.** The subfamily certifies every axis-aligned row trivially — the snap is the identity — and
**1–1.4 % of the tilted rows**. A tenfold larger denominator buys 3 rows and cuts the median overshoot by
200×, which is the signature of a representation limit, not a search failure: the delivered tilted poses are
not near small-denominator rational directions, exactly as §8.1 predicted (137 rows needed q ≥ 10⁸ in the
screen). So the subfamily is a real exact-construction class with a sharp boundary — the grid plus a
handful of loose tilts — and it cannot certify a dense tilted packing by snapping alone. The concrete
negative is that 547 tilted rows still miss by a median 5·10⁻⁸ at q ≤ 1000: small, but not zero, so this
route yields no certificate for them.

### 8.3 The exact chain law over all 1000 rows — `scripts/chain_law_exact.py`

The chain construction (`chain_convert`) fills the 1-wide band of the `(L+1)` box, so its provable content
is `L(n) ≤ L(k²) + 1` with `k = isqrt(n)`, and `L(k²) = k` is proved (C2). Every comparison is a rational
comparison of the table's sides, with the import ledger's 1e-9 inflation carried as the exact margin 2e-9.

| statement | result |
|---|---|
| `L(n) ≤ L(k²) + 1` on all 1000 rows | **holds, 0 violations** |
| rows attaining it with equality (the staircase) | **414** (= the 445 grid rows minus the 31 perfect squares) |
| rows strictly below it | **586** |
| rows exactly one band above *any* smaller existing row (stronger inheritance form) | **6** — 731←679, 732←679, 733←680, 789←734, 963←903, 964←903 |

The parent search in the last row first used exact equality on the inflated sides, which is the same bug the
margin exists to prevent, so it was rerun as `|L(n) − L(parent) − 1| ≤ 2·10⁻⁹`. The count is unchanged at
6 with the same parents, so the number was not an artifact; the code now measures it the same way as the
bound itself.

**What extends, and what it says.** The chain law's exact content on this table *is* the staircase: 414
rows whose exactness is inherited from an exact square parent with no search, and not one row above the
bound. The 586 rows below it cannot be reached by band filling, which is precisely why the search channel
exists. The stronger form is nearly empty (6 rows), so "one band above an existing row" is not a route to
new exact rows — the band fill is a *proof of a bound*, not a generator.

### 8.4 The boundary, kept

With the angle test moved to a theorem, the sentence that survives review is the one from §6, and it is
now the only place exactness is asserted:

> exact objects are cheap to decide; exact searches are not.
