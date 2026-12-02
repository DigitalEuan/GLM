# Exact provenance review — Rule 30 / GLM study

**Created 1 December 2026.** Read against `data/cc_1M.npy`, `scripts/r7_wobble.py`,
`data/r7_wobble.json`, `worklog.md` (Round 7) and the study's floating-point sites.
**Instrument:** `scripts/wobble_exact.py` (new, `--selftest`), ledger `data/r7_wobble_exact.json`.
**Nothing in the study is changed by this review; no claim is promoted or withdrawn. One reported
figure is corrected.**

---

## 0. Result in one paragraph

The Round 7 wobble result is the study's one place where a *materialised scalar* replaced a
*process*, and the substitution changed the conclusion. `r7_wobble.py` computes
`|D(n)|/√(n)` at five milestone n in float64 and the Round 7 summary then quotes the interval
**"0.40 to 1.54"** as a bound. Both endpoints are point values at chosen milestones — 0.40 is
`|D(100)|/10`, 1.536 is `|D(10⁶)|/1000`. The accumulator `D(n) = 2·Σa(i) − n` is an exact integer at
every n, so the supremum of `|D(n)|/√n` is exactly decidable (compare `D_i²·n_j` against `D_j²·n_i`
in integers), and it is **2.6511 at n = 24,979** — a milestone the script never sampled, 72 % above
the quoted upper end. The ratio exceeds 1.54 at **103,018** of the million n (10.3 %), and the window
supremum grows as the window grows: **1.633** on [1,10], **2.092** at n = 1462, **2.651** at
n = 24,979. The script's own five milestones already show it: the *running* supremum at n = 100, 1e3,
1e4, 1e5, 1e6 is **1.633, 1.633, 2.092, 2.651, 2.651**, so the quoted upper end is exceeded by
n = 10⁴ in the same output that quotes it. Read exactly, the data says what a fair coin says; read as
an interval, it said "bounded", which is the one reading the data does not support.

---

## 1. Where the study materialises

| quantity | how it is computed today | what is lost |
| --- | --- | --- |
| `D(n)` | `2*np.cumsum(cc) - n`, exact `int64` | nothing — the process is already exact |
| `|D|/√n` | `np.sqrt` in float64 at five milestones | the n at which the ratio is largest, and the fact that it is not at a milestone |
| growth rate | `np.polyfit(log10|D|, log10 n, 1)` → **0.799** | an error bar, and any pointwise statement; a global fit says nothing about `sup` |
| density | `n_pos/len(steps)` → 0.500768 | nothing material — but it is quoted as a float where `15649/31250` is exact |
| autocorrelation | `np.corrcoef` → 0.99999… | nothing decision-relevant; noted for completeness |
| p-values in the hypothesis engine | float tail probabilities in the coincidence guard | the sample size that produced them, at five declared layers |
| the stored column itself | `data/cc_1M.npy`, `uint8` | nothing — `wobble_exact` re-derives its first 512 cells from Rule 30 and compares (`regeneration.matches_rule30`), so the file is a verified input, not an assumption |

The first row is the good news and the study should say it louder: **`D` is integer-exact end to end.**
Everything the wobble claims rests on an integer sequence, so nothing in Round 7 *needed* a float
except the square root, and a square root is exactly the thing that can be carried as a bound
(`|D|/√n > c` ⇔ `D² > c²n`).

## 2. The correction, with its own data

`wobble_exact.py`, over the stored million cells (`ones = 500,768`, density `15649/31250`,
`D(10⁶) = 1536`):

| window | window supremum of `|D|/√n` | attained at | `|D|` | exact `D²/n` |
| --- | ---: | ---: | ---: | --- |
| [1, 10] | 1.6330 | n = 6 | 4 | 16/6 |
| [1, 100] | 1.6330 | n = 6 | 4 | 16/6 |
| [1, 1 000] | 1.6330 | n = 6 | 4 | 16/6 |
| [1, 10 000] | 2.0923 | n = 1 462 | 80 | 6400/1462 |
| [1, 100 000] | **2.6511** | **n = 24 979** | **419** | **175561/24979** |
| [1, 1 000 000] | 2.6511 | n = 24 979 | 419 | 175561/24979 |

Per decade the picture is **not monotone**: 1.633 (`[1,10)`), 1.265 (`[10,100)`), 1.532
(`[100,1000)`), 2.092 (`[1000,10⁴)`), 2.651 (`[10⁴,10⁵)`), 1.776 (`[10⁵,10⁶)`, at n = 964,778), 1.536
(the single point n = 10⁶). The largest ratio is in the fourth decade, not at the end, and even the
sixth decade still reaches 1.776 — above the quoted upper end. This is why milestone sampling fails:
`|D|` grows and `√n` grows, and their ratio has no reason to be largest at the last milestone.

Threshold counts, exactly decided: `|D|/√n > 1.54` at **103,018** n; `> 1.6` at 72,686; `> 1.7` at
23,065; `> 2.0` at 5,827; `> 2.651` at exactly 1. So the reported interval is not "the range the
ratio stays in" by any reading — it is two sampled points, and the sample's own running maximum
(`1744` at n = 10⁶, quoted in the same worklog) already contradicts its upper end, since
`1744/1000 = 1.744`.

## 3. Why this matters to P2, and what the honest statement is

The Round 7 theorem is sound and is the right shape:

> `|D(n)| ≤ C·√n` for all n ⟹ `|f(n) − ½| ≤ C/(2√n) → 0`, i.e. normality.

But the hypothesis is a *bound for all n*, and no finite sample can supply one; a sample can only
falsify a candidate `C`, and it does — `C = 1.54` is falsified 103,018 times. What the data can
support is the weaker and still sufficient statement `|D(n)| = o(n)`, and only as a *consistency*
check, not evidence: for a fair coin the law of the iterated logarithm gives `limsup |D|/√n ÷
√(2 ln ln n) = 1`, i.e. an asymptotic rate of 2.15 at n ≈ 25,000 and 2.29 at N = 10⁶. The measured
2.651 at n = 24,979 is above that rate, which the LIL allows at finite n, and is the same order.
**So the correct reading of
Round 7 is: the centre column's accumulator is statistically indistinguishable from a fair coin's at
this scale, which is consistent with normality and is not evidence for it.** That is a stronger
position than "bounded between 0.40 and 1.54", because it cannot be refuted by the next decade of
data — and the study's own `no_finite_certificate_problem2` theorem says no finite sample could
settle P2 anyway, so a claim that reads like a bound was always going to be the weaker asset.

Two process-shaped replacements, both one function:

1. **Report the pair, not the ratio.** For each N: `(argmax n ≤ N, |D(n)|, D²/n as a Fraction)`. That
   is `wobble_exact.sup_ratio`; it is exact, it names the witness, and it cannot be misread as a bound
   because it always carries its window.
2. **State growth claims pointwise.** `|D(n)| ≤ n^(a/b)` for all n ≤ N is decidable in integers
   (`|D|^b ≤ n^a`). Run it: it fails at n = 2 for every exponent tested (1/2, 3/4, 4/5, 5/6, 7/8,
   9/10), because `D(2) = 2 > √2`. So the honest form is "`|D(n)| ≤ n^p` for all n in `[n₀, N]`",
   with `n₀` and the first break reported — and the float slope 0.799 should be labelled a fit, not a
   rate.

## 4. The hypothesis engine's guards

`glm_engine/hypothesis_engine.py` and `v16_implementation_report.md` run five layer-aware guards, of
which the coincidence guard computes a p-value at five sample sizes. A p-value is precisely a
materialised scalar: it is a function of (statistic, sample size, null model), and the v16 report's
own lesson — "H44 survives at all 5 layers" — is a statement about that function, not about the
number. The exact replacement is the usual one and costs nothing here because the test statistics are
counts: compute the tail as a rational (or a rational bound from the integer counts) and report it per
layer, so a guard verdict cannot depend on which sample size was chosen to print. Not measured in this
review; recorded because it is the same substitution as §2 in a second place.

## 5. What this review does not change

* `D(n)` was already exact; the wobble spectrum (`±1` steps), the autocorrelation and the comparison
  with a true ΔΣ modulator are unaffected.
* The Lean statements (`wobbleBoundedness_sqrt`, `wobbleBoundedness_LIL`,
  `wobbleBoundedness_implies_normality`) are conjectures about the centre column, not about the
  sample; nothing here touches them, and the correction above makes the conjectures *more* clearly
  conjectural, which is what a Lean file should carry.
* No figure in `RULE30_STUDY.md` was changed. If `RULE30_STUDY.md` quotes the 0.40–1.54 interval, that
  sentence should be replaced by §2's table and labelled as a windowed supremum — a one-line edit the
  study's owner should make, not this review.

## 6. Reproduction

```bash
python3 scripts/wobble_exact.py --selftest   # hermetic: no data file read, 9 controls
python3 scripts/wobble_exact.py --check      # the full read + data/r7_wobble_exact.json
```

`wobble_exact.py` reads the stored `.npy` with the standard library only (it is `uint8`), validating
the header's shape and dtype, builds `D` as exact integers, decides the supremum by integer
cross-multiplication, and refuses to write a ledger if the column does not match Rule 30 on its first
512 cells. Controls: a four-cell column gives `D = [1, 0, 1, 2]`; the supremum of `|D|/√n` is 1 at
n = 1 (first argmax wins); `|D| ≤ √n` fails at n = 2; the strict threshold count is 0 at 1 and 3 at ½;
the decade sweep includes the last partial decade; and the bit-packed and index-addressed Rule 30
implementations agree, which is what pins the orientation rather than assuming it.

**Limitations.** The supremum is over the stored window `n ≤ 10⁶`; nothing here says anything about
larger n, and by construction nothing here can bear on P2. The comparison with `√(2 log log N)` is an
order-of-magnitude consistency remark, not a test. `RULE30_STUDY.md` itself was read for this review
but its figure list was not re-generated.
