# 118 — The exact read: what the table decides, and what the arithmetic decides for it

**Run 162 · 1 December 2026 · status: audit complete, nothing promoted, score and submission untouched.**
**Instruments:** `scripts/provenance_read.py` (new, `--selftest`), `scripts/exact_words.py` (run 151), `scripts/interval_verifier.py` (doc 72 §5), `scripts/true_geom.py`, `scripts/sqscore.py`, `scripts/record_guard.py`.
**Ledger:** `workspace/push/provenance_read.json`.
**Score:** 22.217428576, 554 / 1000 rows beating grid — unchanged and re-derived here from `submission.csv` alone. *(at that time)*

---

## 0. Result in one paragraph

The supplied "exact provenance" idea — keep every quantity as a process rather than a
materialised value — was read against the delivered table, and it separates three things this
repository had been reading as one. **(i) The score is exact where it is quoted:** an enclosure of
`Σ L/√n − 1` built from `isqrt` bounds has width below 10⁻²⁴ given the stored `L`, and the quoted
nine and twelve decimals are both determined; `L` itself is the only float in the chain, and its
40-digit recomputation differs from it by at most 2·10⁻¹⁵ across the rows sampled. **(ii) Two of the
table's numbers are conventions, not geometry:** 445 of the 446 tie rows are *not* at `grid`, they are
at `grid + (0 … 1.9·10⁻⁹)`, because the finalize step scales the pose by `1 + 2·10⁻⁹`; that clearance
adds **5.34·10⁻⁸** to the quoted score, so the eighth decimal is the guard's, not the packings'. And
the 554/446 split rests on a smallest beat gain of **1.13·10⁻⁵**, 113 times the 10⁻⁷ import threshold,
so the split is real geometry — the point is that it was never measured against the clearance it sits
on top of. **(iii) The C1 blocker of doc 116 is a vocabulary problem with a number:** 448 of the 1000
delivered rows carry at least one cell whose angle is **not an exact word** (93,779 of 500,500 cells,
18.7 %), and the audit that refuses them (`exact_words.classify`) and the judge that could accept a
rational pose (`interval_verifier`) both already exist in `scripts/`. What does not exist is a *search*
that emits a pose in that vocabulary — which is exactly what process-over-value would have changed.

---

## 1. What the exact read confirms

`scripts/provenance_read.py` reads only `workspace/submission/submission.csv` and decides every count
in `Fraction` or `int`; the sole floats are the stored `L` and the beat test `sqscore` itself uses.

| quantity | exact result | reading |
| --- | --- | --- |
| score, enclosure from `isqrt` bounds | `[22.217428576459146260544752, …]`, width < 10⁻²⁴ | all 20 decimals the instrument tests are decided |
| `sqscore`'s own Decimal sum | `22.217428576459144153…` | 2.1·10⁻¹⁵ below the enclosure |
| score sensitivity to `L` at δ = 10⁻¹² | 6.18·10⁻¹¹ | ≥ 10 decimals are justified from the stored `L` |
| cross-check through `sqscore` itself | 0 rows differ, worst extent delta 0.0, beats 554 | the audit reads the table the scorer reads |
| rows / beats / ties | 1000 / 554 / 446 | reproduces the delivered record |
| tie offsets | 32 distinct values, `2·10⁻⁹·(k−1)/k`, worst residual 9.7·10⁻¹³ | the clearance is k-dependent, not a pad |
| cells / rotated cells | 500,500 / 171,467 (34.3 %) | 446 rows are wholly axis-aligned |
| tightest beat | n = 655, `grid − L = 2.889·10⁻⁴`, gain 1.129·10⁻⁵ | 113× the 10⁻⁷ import threshold |
| beats with gain < 10⁻⁷ | 0 | no nominal beats; the split is geometry |
| `L` vs 40-digit `L` (n = 2, 30, 56, 90, 655, 998, 1000) | 0 … 1.97·10⁻¹⁵ | the float64 `L` is the only lossy step |

Three details are worth keeping. First, the 2.1·10⁻¹⁵ gap between the enclosure and `sqscore` is not
an error: `sqscore` scores `Decimal(repr(L))`, and `repr` is the shortest decimal that round-trips,
not the binary value — a 17-digit materialisation of a 53-bit number. It is harmless at nine decimals
and it is the reason a score cannot be quoted as "exact" past about the fifteenth digit. Second, the
enclosure's width is not the score's uncertainty: it is the width *given* `L`. The uncertainty is in
`L`, and the sensitivity row makes it explicit — if every stored `L` is off by 10⁻¹², the score cannot
move by more than 6.18·10⁻¹¹, so about ten decimals are justified and the ninth is comfortable. Third,
the audit is checked against the scorer rather than trusted: `--check` imports `sqscore` and compares
every row's `L` and the beat count, and it reports zero disagreements, so a divergence between the two
`extent` implementations would fail loudly instead of quietly auditing a different table.

## 2. What the exact read corrects

### 2.1 The tie rows are not at `grid`

`sqscore.is_beat` classifies a row as a tie when `L ≥ grid(n) − 10⁻¹²`. Read exactly, 445 of the 446
tie rows sit *above* `grid`, and the offset is **not a constant**: it takes 32 distinct values over
`k = grid(n) = 1…32`, from 0 (n = 1, the single square, exactly 1) through 1.0, 1.334, 1.5, 1.6,
1.666, 1.714, 1.75 ×10⁻⁹ up to 1.938·10⁻⁹ (n = 999, 1000). The ladder follows
`2·10⁻⁹·(k−1)/k` with a worst residual of 9.7·10⁻¹³ — the 12-decimal coordinate storage's own
quantum in a difference — i.e. the deliberate `+2·10⁻⁹` finalize scale
applied as a pose scale rather than a fixed pad — so it is the k×k grid's interior spacing that is
scaled, not the container. The mechanism is not established here; the fit and its residual are
measured. So a "tie" is a row that is very slightly worse than the grid by an amount the guard
chooses, not a row that matches it.

### 2.2 That clearance has a price, and it is in the eighth decimal

Summed exactly over the 446 tie rows, `Σ (L − grid)/√n = 5.3378504·10⁻⁸`. The score without the
clearance would quote **22.217428523**, against the delivered **22.217428576**. The difference lands on
the eighth decimal of a nine-decimal record. This is not a defect — the clearance buys the no-overlap
guarantee, and doc 05 §4 already prices it "three orders below the 10⁻⁷ import-gain threshold" — but the
delivered score is *not* a property of the packings alone: its last two digits are a property of the
guard that writes them. Any future change to the clearance constant changes the quoted score without
changing a single pose, and nothing in `record_guard` would notice, because `record_guard` checks the
score against `submission.csv` and `submission.csv` is written by the finalize step it is checking.

### 2.3 The beat/clearance interaction is the one that could bite

The tightest beat has a gain of 1.129·10⁻⁵; the largest tie clearance is 1.938·10⁻⁹. The two are
separated by four orders of magnitude, so no row changes class. But the *ordering* is not: had the
clearance been at the same order as the tightest gain, `is_beat`'s 10⁻¹² tolerance would have been
deciding the 554 / 446 split. The safe statement, and the one this instrument now makes, is: the split
is decided by margins ≥ 10⁻⁵, and the clearance contributes ≤ 2·10⁻⁹ to any row.

## 3. What the exact read exposes: the C1 blocker is a vocabulary, not a missing judge

Doc 116 §3 records the blocker in its own words:

> The exact certificate formats accept `Q`/`Quad(d)` directions, while a delivered mixed pose has
> arbitrary angles; a legal float candidate would still need a new interval-t certification route.

and §5 item 1 asks for "either an exact-word module (D2), or a rigorous interval verifier for rational
angles". Both of those exist in this repository already, and both were written before doc 116:

* `scripts/exact_words.py` (run 151) classifies an angle into `Q` (rational, i.e. the rational-t words
  `(q²−p², 2pq)/(p²+q²)`), `Q(√k)` (45° is k = 2, `atan(1/2)` is k = 5), or *not a word*, and builds the
  word exactly in its field;
* `scripts/interval_verifier.py` takes a pose with **rational centres and algebraic unit directions** —
  the axis word, the 45° word, or a rational slope `(q, p)/√(p²+q²)`, which is the rational-t word — and
  certifies the 4N wall bounds and a strictly positive SAT slack for every pair, in `Fraction` only.

The post-projection route exists end to end as well: `scripts/snap_certify.py` snaps every angle to a
rational spinor `t = sin/(1+cos)` at `q ≤ 10⁵`, repairs the snapping residual in exact `Fraction`
arithmetic and adjudicates a `field: "Q"` certificate (its control 9 is a genuinely mixed-axis pose),
and `pocket_insert.py` already names it as the adjudicator. So the missing thing is neither a format,
a judge, nor even a projection. It is that the **search seeks in the wrong vocabulary and projects
afterwards**: `pocket_insert.py` (and `refine_packing.cpp`) move `θ` as a float, so the pose arrives
at the gate with angles that no field can name, and the word it is later snapped to is a repair of
the search's answer rather than the answer itself. Running `exact_words.classify` over the delivered
table measures exactly how much of the table is in that position:

| class | cells | meaning |
| --- | ---: | --- |
| axis / `Q` word | 394,403 | 78.8 % — the axis word, plus rational Pythagorean words |
| 45° word, `Q(√2)` | 11,548 | 2.3 % — median `|cos²θ − ½| = 4.5·10⁻¹³` |
| **refused, not a word** | **93,779** | **18.7 %** — no field in the certificate vocabulary |
| rows containing ≥ 1 refused cell | **448 / 1000** | the rows C1 cannot judge, by construction |

Note what the 45° column also confirms: the delivered table's near-45° cells are honestly at 45°
(98.4 % within 10⁻¹⁰ of `cos² = ½`), unlike the import certificates of doc 05 §3, whose "45°" rows
carry the rational `t = 225058681/543339720`, i.e. √2−1 + 10⁻¹⁰. The two frontiers are written in two
different vocabularies, and the delivered one is the vocabulary the judges refuse.

**The process-over-value fix, and what it costs.** Parameterise each cell by `t = tan(θ/2)` instead of
`θ`. Then `(c, s) = ((1−t²)/(1+t²), 2t/(1+t²))` is rational whenever `t` is, every centre is already an
exact decimal, and the whole pose is a `Q` sentence that `interval_verifier` certifies and
`verify_certificates` accepts as a `Q` certificate — no new mathematics, and it is the same t-basis the
import track has used since doc 05 §3. The cost is real and should be stated: a true 45° rotation is
`t = √2 − 1`, irrational, so a t-parameterised search cannot use the 45° word exactly; it uses a
rational neighbour (which is what the imports already do). And the search must be *run* in `t`, not
post-projected: snapping a finished float pose to the nearest word changes the geometry by ~10⁻¹⁰·L,
which is the order of the clearance, so the snapped pose may overlap — a re-solve with the word fixed,
not a rounding.

**Recommendation, in order.**
1. Do not build a third judge. `exact_words` + `interval_verifier` already answer C1 for any pose in
   the vocabulary.
2. Add a `--word` mode to `pocket_insert.py` that carries `t` (rational) as the rotation variable and
   seeds from the rationalisation of the current pose, so every candidate it returns is already a
   sentence. Keep the float module as the control.
3. Before any of that, re-read the 448 blocked rows: 552 rows *are* expressible today, so the
   deliverable already contains 552 rows C1 can judge and 448 it cannot. That census, not a new
   theorem, is what the next promotion attempt needs.

## 4. What exact provenance does not fix

* **The 84 side-only mishapolk rows** need their geometry from upstream. No amount of exact arithmetic
  recovers a certificate that was never supplied.
* **The 64 no-cert survey rows** have no construction to be exact *about* — doc 02's honest boundary.
* **`√n` is irrational**, so the score cannot be a rational number; D18's answer (a certified
  enclosure, never a stored truncation) is the right one and is what `provenance_read.score_enclosure`
  now does. The score is a *process* — `Σ L/√n − 1` with `isqrt` bounds — and every digit quoted from
  it should be read as "at this enclosure width", which is what §1's table now says.
* **The angle itself.** A 12-decimal radian angle is an exact rational; its cosine is not. Nothing
  makes the delivered pose exact *as stored*; the only exact objects are the words (§3).

## 5. What the supplied process module needs before it can carry this study

The supplied `exact_provenance_process.py` has the right shape — an immutable DAG, symbolic identity
before division, a terminal display sink, static bit bounds — and two of its ideas are vindicated
above: never let a decision depend on a materialised value (§2.3, and the Rule 30 ratio in that
study's review), and keep a denominator as a bound rather than a decimal (§1). Four things stop it
being usable here as written.

1. **There is no canonical form, so "cancel before division" only fires on syntactic identity.**
   `(Const(2) / Const(6)) * Const(3)` does not cancel — the `Div`'s denominator is `Const(6)` and the
   multiplier is `Const(3)` — and `Const(2) * Const(3)` is a `Mul`, never `Const(6)`. `read_exact`
   still returns the right number, but any *audit* over the DAG sees the terms the programmer wrote,
   not the value's factorisation. Since the stated next step is "prime-divisor auditing (checking that
   denominators only contain allowed group primes)", a purely syntactic DAG would report the primes of
   `2·6·3` for a value of `1`, i.e. a false violation on every non-trivial expression. Fix:
   constant-fold and gcd-reduce at construction (or a `normalise()` pass), and hash-cons so that
   `self == o` becomes value equality.
2. **`verify_ostrowski_product_formula` cannot fail.** It computes `Fraction(p, q) * Fraction(q, p) == 1`,
   which is true for every coprime `p, q` and says nothing about the process that produced them; no
   p-adic valuation is computed anywhere. It certifies `Fraction`'s normalisation, not provenance.
   Replace it with the audit that was left out: for the reduced `q`, enumerate its prime support and
   assert support ⊆ allowed set, reporting the valuation `v_p(q)` for each — that is a statement about
   the object and it can fail.
3. **The `DisplayFloat` firewall is a discipline, not an enforcement.** `float(d)`,
   `d.as_integer_ratio()`, `d.real`, `Decimal(d)`, `math.fsum([d])` and numpy coercion all bypass the
   dunders, and because `__eq__` raises while `__hash__` is inherited, a `set`/`dict` lookup raises only
   when a hash collision reaches equality. The repository already has the durable form of this rule —
   D9/D11's declared inventory plus a scan in `tests/test_exactness.py` — and that, not dunder blocking,
   is what makes a float site visible.
4. **`read_exact` is recursive and unmemoised**, so a reused subprocess is evaluated once per path (a
   DAG becomes a tree at read time) and depth is bounded by the recursion limit. A 500,500-cell table
   needs an iterative post-order with memoisation; with hash-consing this is also what gives §5.1 its
   canonical form. Related: `_lift` accepts `int` only, so a `Fraction` or a 12-decimal string cannot
   enter the graph without an integer scaling step — and that scaling is itself a materialisation, which
   the design should record as a node (`materialised at 10⁻¹²`) rather than assume away. The
   `DisplayFloat` gate catches re-entry *after* a display read; the CSV's round happens *before* the
   process is built, and nothing marks it.

Minor: `Div.max_bit_bound` ignores cancellation, so `select_execution_backend` over-estimates exactly
in the cases the design exists for — conservative is right, but the label `GPU_INT32_EXACT` should be
read as "proved safe", never as "tight".

## 6. Reproduction

```bash
python3 scripts/provenance_read.py --selftest   # hermetic: no table read, 8 controls
python3 scripts/provenance_read.py --check      # the full read + workspace/push/provenance_read.json
python3 scripts/record_guard.py                 # the new doc is inside the guard
python3 scripts/exact_words.py --selftest
```

The instrument's own controls: a 2×2 grid has extent 2 and row score 0; a 45° cell has extent √2; a
bracketed √2 is strict on both sides; the digits are *counted* (`1e-13` decides 12, not 13); the
sensitivity is the reciprocal sum; the clearance of `L = 2.5` at n = 4 is exactly 1/4; and the fit
recovers a planted ladder. The full read is a `--check`, not the selftest, so the controls stay fast
and do not depend on the delivered table.

**Limitations.** The enclosure is conditional on the stored `L`; the `L` uncertainty is measured, not
propagated per row (§1's last row is a sample, not a census). The word census classifies angles only:
it says a pose *is* a sentence, not that it packs exactly in the word's field — that is
`interval_verifier`'s job and was not run over the 552 expressible rows here. The clearance cost is
computed from the tie rows only, which is where the scale shows; the 554 beat rows carry the same
+2·10⁻⁹ scale on their sides, so the quoted 22.217428576 is low by a similar amount *on their behalf*
as well. No candidate was searched, no pose was re-solved, and nothing was promoted.

## 7. The `--word` mode: what the vocabulary certifies, measured

`pocket_insert.py --word` now seeks and adjudicates in the word vocabulary. New in the script:
`to_words` (angle → `snap_certify.snap_t` → rational spinor, centres on the 1e9 grid),
`first_quadrant` (the translation the exact judges need), `word_repair` (20 sweeps of
`snap_certify`'s simultaneous relaxation, then a worst-pair closure with a 1e-9 bump, under a 20 s
box), `word_judge` (a `Q` certificate built and re-verified by `verify_certificates`, `adjudicate`'s
1e-8 beat, `interval_verifier` as the second judge, disagreement reported and never averaged), and
`--census` with its ledger `workspace/push/pocket_word_census.json` (`--census-reuse` runs the exact
stages on a saved screen, which is what makes the sampling above repeatable in under a minute).

Convention, and the debugging pass it cost: the third column is the angle θ in radians;
`snap_t(θ)` returns `tan(θ/2)`; `spinor(t)` returns `(cos θ, sin θ)`. So the angle comes back as
`atan2(s, c)`, not `2·atan2(s, c)` — a doubled reconstruction snaps a 45° cell to 90° and shows up as
a census of 446/1,000 instead of 750/1,000.

**The census.** Snapping every delivered row to words and gating the snapped pose (`packlib.verify`,
the float gate `true_geom` agrees with): **750 of 1,000 rows stay overlap-free**. The 250 that break do
so by at most **9.83·10⁻⁶**. That number is about overlaps only. The snap also moves a row's own side,
by at most **5.17·10⁻⁷**, and it *shrinks or holds* the side in only **183** of the 1,000 rows — 64 of
the 275 overlap-free rows with n ≤ 300. So "three quarters of the table are already sentences" is true
in the separation sense and false in the side sense: the snap moves each coordinate by ~10⁻¹⁰, and a
row sitting on a zero-clearance contact at its own side usually grows by a hair when that contact is
quantised.

**Do the overlap-free rows certify?** Spread sample of eight, each gated legal *before* and after the
snap, each adjudicated against its own delivered side:

| n | repair | outcome |
|---|---|---|
| 1 | none | certified (a single cell: nothing to repair) |
| 257 | none | certified at the delivered side (drift −3.6·10⁻¹⁵) |
| 36, 72, 108, 143, 219 | 1 relaxation sweep, 0.02–0.32 s | certified at the delivered side |
| 181 | 20 s box exhausted | refused: the exact gate still has overlaps |

**Two of eight certify with no repair**, seven of eight certify in all. The stronger reading — that the
750 are certifiable as they stand — does not survive the exact gate: they are overlap-free, but most sit
a few 10⁻¹⁰ *above* their delivered side, and one sweep of the closure brings them back. The earlier
version of this section said the 183 shrank or held and then called all 750 certifiable; this is the
measurement that corrects it.

**The 250 broken rows.** Same adjudication against the row's own side, all six sampled — n = 28, 39, 54,
105, 107, 110: **none certifies**, each exhausting the 20 s box with 65–678 closure steps and residual
overlaps. With the looser search container (`k − 1e-5`) two of them did certify in an earlier run (L
5.824444719 and 6.810722087, i.e. **+1.01·10⁻⁷** and **+2.65·10⁻⁹** over the delivered side); at the side
the table actually claims, they do not. "Certified inside the grid box" is not "certified at no cost",
and the difference is exactly the 10⁻⁷ that row 28 was paying.

**The two-judge check earns its place.** Its first real disagreement was the caller's fault:
`interval_verifier` was handed the search container `k − 1e-5`, and refused legal poses whose snap had
cost them 2·10⁻⁹ of side — a wall failure, not an overlap. It now judges legality alone, with the
container left to the gate, and `inconclusive` (which is what an exact contact produces) is no longer
scored as disagreement. The remaining report is the one that matters: a judge may say `certified`
against a gate that sees overlaps, or `refused` against a gate that sees none.

**The search trials.** Re-running `--word` on 29 → 30 and 55 → 56 (8 cells, 2 restarts, 8 s): both
candidates are not pack-legal (best objective 0.0101 and 0.0214, L 5.9669 and 7.9729) and both are
refused by name — 20 sweeps plus 106 and 33 closure steps leave residual 2.87·10⁻² and 2.38·10⁻². The
delivered seed of row 29 is itself word-legal after the snap (L = 5.933833…, zero violations), which
is the useful half of the result: the *starting point* is a sentence even where the search is not.

**One defect found in the adjudicator, not fixed here.** `snap_certify.angle_of` returns `2θ`: for the
word `(3/5, 4/5)` it gives 1.854590436003, whose pose angle is 0.927295218. `certificate` builds the
rotation by θ (`[c, −s, s, c]`), and `verify_certificates` agrees with `qsqrt2` on the same poses, so
the doubling is in `angle_of`/`render` only — `snap_certify`'s CSV writer would emit every rotated
angle doubled. No script in `scripts/` calls it, so it is recorded here rather than patched: that file
belongs to another pipeline.

**Limitations.** The census is a float screen in `packlib`; the exact gate was run on fourteen rows
(eight overlap-free, six broken), not on all 750 or all 250. The sample stops at n = 300 because the
exact judges are O(n²) in interval and `Fraction` arithmetic — a 998-cell row ran past 200 s in
`interval_verifier` alone. The 20 s box is a chosen budget, not a property of the vocabulary. `--word`
still adjudicates the best *float* candidate; it does not search the vocabulary directly. No `--word`
candidate has yet beaten a delivered row.

## 8. Next, in order

1. **Run the two judges over the 552 expressible rows** (`exact_words` word per cell →
   `interval_verifier`) and record how many certify. §7 answers the easier half of it (750 of 1,000
   rows survive the snap in `packlib`'s float gate); the exact gate over all of them is still open.
2. **Close the 250 broken rows** (§7): none of the six sampled certifies at its own delivered side, and
   every one exhausts the 20 s box. A float pre-repair before the snap, or a closure that bumps the
   worst pair only when it is the same pair as last time, are both worth trying before the vocabulary
   is blamed again.
3. **Decide the clearance's status in the record.** 5.34·10⁻⁸ of the quoted score is the guard's. Say so
   in `00-OVERVIEW.md` beside the score, or make `record_guard` assert the clearance-removed score too;
   either way the next reader should not have to rediscover it.
4. **Leave the 448 blocked rows alone until 1 and 2 report.** They are not a defect; they are the
   population the vocabulary cannot describe, now counted.
