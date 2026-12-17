# 122 — D3 tally, import re-render, and the n = 111/112 defect

Run 170 · 2026-12-02 · governed by `DIRECTORS-NOTE.md`

This run did the three things the direction list asked for: it applied run 169's
inflation lesson to the other imported rows, extended the certificate ledger by a
declared tranche, and put the n = 111/112 defect to the exact gate as a
construction rather than a sweep. **One score move, +2.241e-8; no D2 candidate
passes.** `submission.csv` changed only through the import re-render (C1–C4 on
every promoted row); the root `WHITEBOARD.md` is untouched.

Gate used throughout (unchanged):

| gate | statement | instrument |
|---|---|---|
| C1 | exact SAT on the rendered Fractions, every pair, four axes | `true_geom` via `import_house163.verify` |
| C2 | delivered side − rendered side > 1e-9 (a **side** margin) | `import_house163.C2_FLOOR` |
| C3 | strictly positive verified `sqscore` gain; beats/grid recomputed | `sqscore.guard` |
| C4 | table `L` = CSV extent (D0, ≤ 1e-9), provenance digest, channel + closure 0 | `sqscore.load`, `provenance_repair`, `import_house163.violations` |

---

## 1. D3A — the import re-render at 2e-10

Run 169 showed n = 260's refusal was the repository's `1 + 1e-9` render
inflation, not the catalogue's side: at `1 + 2e-10` the same certificate gates
with a 9.767e-9 side margin. The other imported exact rows were rendered at
`1 + 1e-9`, so the same question applies to them. `scripts/render_tighten.py`
takes every imported row that has a witness file (26 house + 3 field = 29;
n = 260 is already at 2e-10, and the chain row n = 332 has no witness), renders
the **same rational/field certificate** at the ladder 2e-10, 3e-10, 5e-10, 7e-10,
1e-9, and promotes the first inflation whose exact SAT passes **and** whose side
gain over the delivered row is more than 1e-9.

All 29 pass at **2e-10**:

| n range | side gain | min slack | score each |
|---|---|---|---|
| 127–305 | 8.600e-9 (n = 127) … 1.358e-8 (n = 305) | 0.0 (n = 228) … 1.4e-10 | 7.63e-10 … 7.79e-10 |

The n = 228 zero is a legal touching contact (`slack = 0`), not an overlap; every
other row clears by at least 3.8e-11. Total **+2.241e-8**, applied to the table
and the CSV with a D0 of **3.55e-15**, channel **0 above the chain envelope, 0
closed**. The two import ledgers were updated to the applied `new_L` (their
`tightened` note points here) so the certificate tally's import check remains a
statement about the current row.

Score: **22.208484417841 → 22.208484395432** (9 dp unchanged at 22.208484395;
beats 555, grid 445).

This is a certainty/rounding gain, not a geometry gain: no side moved relative
to its certificate, only the pad between the certificate and the 10-dp render
shrank. It is the same operation run 169 did for n = 260, now with no refusal.

## 2. D3B — the declared certification tranche

The instrument is one LP per row (`frozen_opt.attempt`): the delivered state's
own angle multiset is frozen, and a refusal at `L0 − 1e-6` is the certificate.
`scripts/cert_tranche.py` selects the next slice from the 322 beats the census
still shows without a certificate: the uncertified **c = 2** rows first, then the
**lowest-n** uncertified beats, capped at 12. `frozen_opt.py --rows` now takes an
explicit declared row list, so the slice is stated rather than implied by a head
sort.

| n | class c | head | seconds | verdict |
|---|---:|---:|---:|---|
| 419, 420, 421, 422, 423, 457 | 134, 39, 47, 53, 43, 57 | 0.0201–0.0225 | 6.9–11.2 | certified |
| 486, 489, 493, 530, 531, 534 | **2** | 0.0213–0.0225 | 6.1–12.3 | certified |

**12 of 12 certified**, no candidates. The ledger's union is now **243** frozen
rows across 43 declared slices. The lowest c = 2 rows were 486, 489, 493; the
lowest-n open beats were 419–423 and 457 — both halves of the request are in the
slice.

The census counts 553 beats (its last update predates the run-168/169 imports);
`cert_tally` counts 555 from the table. The 322 vs 323 difference is that stale
census row, not a missing certificate.

## 3. The re-tally (doc 121 D3)

`scripts/cert_tally.py --write` re-checks every frozen certificate against the
current table (`|L0 − L| ≤ 1e-9`) and unions it with the imported exact rows:

| quantity | run 169 | **run 170** |
|---|---:|---:|
| beats | 555 | 555 |
| frozen certificates issued | 231 | **243** |
| frozen still valid at the current side | 201 | **213** |
| frozen stale | 30 | 30 |
| imported exact rows | 31 | 31 |
| **union (certified beats)** | 232 | **244** |
| **rest on the decimal CSV** | 323 | **311** |
| max n certified | 496 frozen / 332 imported | **534 frozen** / 332 imported |

The union is disjoint: the 30 stale frozen certificates are exactly rows that
now have imported exact certificates (the 26 house rows, n = 179, 202, 263 and
n = 260), so they are counted once, on the import side. The 12 new certificates
are disjoint from both sets.

## 4. D2 — the n = 111 / n = 112 defect, tested

> **Run 171 reclassification.** The two constructions below are **probes**, not
> bounds. The coupled (x, y, θ) relaxation in doc 123 measures their exact
> minimum gaps at the target sides: staircase **−5.620326e-3** at 10.997 and
> insert **−1.108732e-1** at 10.996783398 (full exact scans; the gate's
> first-refusal value is not the minimum). The tectonic plate/ribbon family is
> also refused: **−1.742315e-1** (n = 111) and **−2.151798e-1** (n = 112) at
> 11.6. No candidate closes.

**The defect.** n = 111 is 11² − 10 (r = 10); n = 112 is 11² − 9 (r = 9). A record
there is a pose of that many unit squares in a square of side **L < 11**, i.e. a
word that absorbs the missing cells inside K − ε.

**Why the word must be mixed (c ≥ 2).** In an axis-aligned row of width < 11 at
most ten unit squares fit; 111 squares would need twelve rows, hence height
≥ 12. So any pose at L < 11 has at least one tilted cell, and the defect word
has to interlock a tilted class with the axis part. n = 110 is the nearest
delivered mixed object: side 10.996783398, 67 axis + 43 tilted cells, c = 16.

Two constructions were put to the gate.

**(a) The staircase word (c = 1, the control).** The 11×11 grid minus the ten
cells with i + j ≥ 19: rows 11…8 carry 7, 8, 9, 10 squares and rows 1…7 carry 11.
Exact gate: **legal, min slack 0.0, extent exactly 11.000000000**. It is a tie,
not a beat — the exact 11-side grid, with ten cells missing but the same bbox.
Translation-only squeeze at 10.99 keeps a residual penetration of 2.17e-3: the
full axis rows cannot compress, which is the row-count argument above measured.

**(b) The mixed insert (c = 17).** The n = 110 beat plus an axis square dropped
into its largest empty axis-aligned square (half-side 0.330730 at
(1.3505, 10.6661)), then a fixed-angle minimum-translation relaxation inside
10.996783398. The relaxation reaches a float residual of 8.35e-2, and the exact
gate on the rendered pose **refuses C1**: worst gap **−3.6732e-2** at the pair
(inserted square, base cell 0). The same dynamics at 11.02 keeps 7.16e-2 and at
11.10 keeps 2.01e-2, so it is a shortfall of this word, **not** a proof that no
mixed pose exists — translations alone cannot create a unit void in a tight
pose.

**Verdict.** No candidate passes C1–C4 with a geometric gain:
- (a) C1 pass; C2's 1.8e-9 margin is the grid's render pad (side exactly 11.0 vs
  the padded delivered 11.0000000018), and the row would remain a tie. Promoted
  would be a pad-strip worth 1.7e-10, not a beat. **Refused** as non-geometric,
  consistent with the project's treatment of the 1e-9 face squeeze.
- (b) C1 fail at −3.6732e-2; C2–C4 not reached.

No removal closure was triggered (it is conditional on a pass), and
`submission.csv` / `WHITEBOARD.md` are unchanged by D2. The next D2 step is a
mixed word with a *lattice law* for the tilted class, not a translation of an
already-tight pose: the defect band has to be built into the word, as in the
house163 witnesses, rather than inserted into a record.

## 5. Record and guards

- Report: this file. Doc 121 §4(e), §5, D3 updated to 244/311 and 534.
- `STATUS.md`, `04-RUN-LOG.md` (row 170), `NEXT_STEPS.md`, `DIRECTORS-NOTE.md`
  carry the run and the new counts.
- Guards: `sqscore.py` (22.208484395432, 555/445), `record_guard.py` including
  R4, `cert_tally.py`, `frozen_opt.py --selftest`, `py_compile` on every touched
  script.
- Ledgers: `workspace/push/render_tighten.json`, `cert_tranche.json`,
  `cert_tally.json`, `frozen_opt.json` (43 slices), and the two import ledgers'
  `new_L` updates.

## Reproduction

```
python3 scripts/render_tighten.py --check      # 29/29 at 2e-10
python3 scripts/render_tighten.py --apply      # score +2.241e-8
python3 scripts/cert_tranche.py                # declares the 12 rows
python3 scripts/frozen_opt.py --rows 419,420,421,422,423,457,486,489,493,530,531,534
python3 scripts/cert_tally.py --write          # union 244 / rest 311
python3 scripts/defect_relax.py staircase 0 10.99
python3 scripts/defect_relax.py insert 0 10.99678339845
```

`defect_relax.py` is discovery only (floats propose; the exact gate disposes);
it writes no table, no submission and no certificate.
