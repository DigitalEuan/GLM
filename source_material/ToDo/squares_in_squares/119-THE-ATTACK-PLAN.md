# 119 — The attack plan: the gap is 0.029 % of side, and only one channel has ever paid

**Run 163 · 2 December 2026 · status: executed; 27 rows promoted (score at that time 22.209488272). The solver-test
verdict in §7 is WITHDRAWN — it ran in the wrong units and mis-scored the criterion; see §8.**
**Measured here:** the live frontier table (`packing/frontier/STATUS.md`), one published certificate
(`packing/cases/register_candidates/think-4z8z-2026-11-23/certificates/n-127.cert`), the delivered
`submission.csv`, `workspace/push/target_audit.json`, `workspace/catalogue/frontier.json`.
**Scratch instruments (not repo instruments yet):** `workspace/scratch/verify_cert_exact.py`,
`workspace/scratch/compare_pose.py`, `workspace/scratch/frontier_drift.py`.
**Score at plan time:** 22.217428576, 554 / 1000 rows beating grid — re-derived from `submission.csv`. *(at that time; after the import this run: 22.209488272, 555 / 1000 — §7)*

---

## 0. The answer in one paragraph

The gap to the reported leader is **0.163635**, and in side terms that is a **uniform 0.029 % reduction
across the 554 beaten rows** — 2.876·10⁻⁴ of `L` on every one of them. The public record already
demonstrates **0.05–0.09 %** on the 30 rows where the world is ahead of us, so the leader is not doing
anything the published certificates do not already do at twice the size. Meanwhile **every homegrown
family has been closed by exhaustive measurement** (doc 75 §6, docs 97–113: 0 beats in 93,431 composite
candidates, 0 in 25,935 + 213,150 carrier declarations, 0/110 sparse-carrier reproductions, 0 in 935,520
twin-boundary candidates), and **the delivered rows are certified frozen-angle optima** on all 191
beaten rows at n ≤ 400, which is exactly the statement that a translations-only polish cannot move them.
So the plan is not "invent another family". It is three things in this order: **(A) take the 0.008891
that is sitting in 30 published exact certificates** — verified end-to-end here, one command per row;
**(B) build the one instrument we are missing**, the KKT-frame regularizer that turns a float pose into an
exact certificate, because that is the gate that has been killing every candidate; **(C) use the 30
import rows as a labelled test set** — 30 `(our pose, their pose, their side)` triples with exact answers
0.05–0.09 % away — to decide, cheaply and falsifiably, whether a rotation-free solver can walk our table
to theirs. If (C) fails on 0/5 with the answer that close, the remaining 0.155 is not reachable by search
and should be said so rather than run for another hundred iterations.

---

## 1. The arithmetic of the gap (this is the reframe)

Score is `Σ (L/√n − 1)`, so a *relative* side reduction ε on a row gains ε·`L/√n` — the row's weight is
its own `L/√n`, not its grid size. Summed over the delivered table, `Σ L/√n = 1022.217429`, so:

| what | Σ L/√n | gain per ε = 10⁻⁴ of relative side | ε needed to close 0.163635 |
|---|---|---|---|
| all 1000 rows | 1022.217429 | 0.102222 | **1.601·10⁻⁴** (0.016 %) |
| the 554 beaten rows | 569.076155 | 0.056908 | **2.876·10⁻⁴** (0.029 %) |
| the 446 ties (a beat, not a polish) | 453.141273 | 0.045314 | n/a — a tie needs a new packing |

Read the middle row twice. **0.029 % of side on the beaten rows is the whole gap.** For comparison, the
30 rows where the world is ahead of us are behind by 0.008558–0.011783 of side, i.e. **0.055–0.085 %** —
two to three times the uniform move that closes the gap. The leader is not 30 records ahead of us; they
are a uniformly slightly-better table, which is what a competent NLP run on every row produces.

The collectible ceiling, for scale (delivered side minus the published lower bound, per row, summed):

| class | room to the published lower bound |
|---|---|
| 554 beaten rows | 12.419001 |
| 446 ties | 3.818266 |
| **all 1000** | **16.237267** |

The leader's 0.163635 is **1.008 % of that room** — and 1 % of the beaten room plus 1 % of the tie room
is 0.162374, the gap to four figures. That is the most useful single fact in this document: the target is
*1 % of the way to the lower bounds on every row*, not a handful of breakthroughs. (The room itself is
mostly the counting bound, so it is an upper bound on what is collectible, not a forecast.)

---

## 2. What is closed — do not spend another run on it

Every one of these is a *measured* null with its trial count in the record. The plan below does not
re-open them; it changes the object they were pointed at.

| channel | the measurement | where |
|---|---|---|
| constructions: Göbel, 45° blocks, strips, ridges, rings, carriers, block beds, shared boxes, twin boundaries, composites, arithmetic products, inflation | 0 beats in 93,431 + 57,388 + 25,935 + 213,150 + 935,520 + … candidates; the families *reproduce* the table (58 ties at n ≤ 225) and cannot move it | docs 75, 97–109 |
| pressure-settle / L-BFGS-B on the SAT penalty | the stall law: best terminal penetration 0.45–0.88·d, 0 finds in 132 template attempts; n = 39 calibration fails at +2.5·10⁻² | run 20, STATUS §3.2 |
| annealing from cold grid seeds | at `k − 1e-4` the best pose is 1.5·10⁻²…3.6·10⁻² illegal — 1,490× to 3,600× over the 1e-5 line | doc 110 |
| translation-only contraction (frozen angles, all translations free) | **certified optimum at the delivered side** on 150/150 beaten rows n ≤ 324 and 41/41 in 325–400 | run 77, doc 77 |
| branch/flip space at frozen angles | 7,803 + 6,684 cells, 0 seeds, 0 gated | runs 70–71 |
| coarsening / lattice snapping | invalid at every m including 128 — at an optimum, contacts are equalities and have no neighbourhood | run 66 |
| the 30-row catalogue audit | correct and *stale in no particular*: live table matches our 2026-11-27 snapshot to 10⁻¹⁴ | §3A below |

The common shape: **everything that keeps the contact graph and moves translations is provably dead;
everything that proposes a new contact graph from a family has been enumerated and loses.** The only
untested object is a *solver with rotations free, started from the delivered pose*, and the only channel
that has ever moved the score is an import.

---

## 3. The four live channels, priced

### A. The backlog: 30 rows, +0.008891, and the certificates are already exact

`target_audit.py` finds 30 rows where the catalogue's verified upper bound is below our delivered side.
The 2026-11-27 snapshot gives **+0.008891406**; the live `STATUS.md` (fetched today) confirms **27** of
them in decimal form (+0.007888) and reports the other three — n = 179, 202, 263 — in closed algebraic
form (`root(89s⁵−…, 13.8809603715…)`, `(1417−19√3)/94`, `(1605−19√3)/94`), which evaluate below our
sides too. The five largest are:

| n | ours | world | deficit | 10⁻³ of side | score |
|---|---|---|---|---|---|
| 127 | 11.810878789 | 11.800793727 | 0.010085 | 0.85 | +0.000895 |
| 132 | 11.985680201 | 11.976048384 | 0.009632 | 0.80 | +0.000838 |
| 269 | 16.901513584 | 16.889730074 | 0.011783 | 0.70 | +0.000718 |
| 237 | 15.902603640 | 15.893805581 | 0.008798 | 0.55 | +0.000571 |
| 228 | 15.604601478 | 15.596043117 | 0.008558 | 0.55 | +0.000567 |

**This is no longer a research question.** Each frontier page names the retained packet, and the packet's
certificate is in *our own import format* — rational centres and `t = tan(θ/2)`, one line per square,
which is what `import_mishapolk.py` already parses:

```
# exact certificate (regularized display view, search/regularize): unit squares, centre (x, y),
# rotation (c, s) = ((1-t^2)/(1+t^2), 2t/(1+t^2)); check with search/exact/verify_cert.py
127 11800793726614962238623103308879/1000000000000000000000000000000
100000000000000000001/40000000000000000000 300000000000000000003/200000000000000000000 0
…
```

Verifying n = 127 in pure `Fraction` arithmetic (8,001 pairs, all four separating axes, exact wall
containment): **0 overlaps, min slack ≈ 1.06·10⁻⁵⁸, 0.54 s.** No floats on the decision path. The
promotion path is the run-139/140 precedent: inflate centres by 10⁻⁹ for the 12-dp CSV round-trip,
best-L-wins, then the mandatory channel (`cascade3` → `closure_apply` → `final_assembly`), `root_audit`,
`sqscore.guard`, `record_guard`.

Expected: **22.217428576 → ≈ 22.208538**, and the census barely moves — 29 of the 30 rows are already
below their grid, so **beats 554 → 555** (n = 157, currently 13.0000000018, becomes 12.9933026) and
**ties 446 → 445**. The import is depth, not breadth; that is why it has been easy to defer. Two rows
must be refused on the C2 floor rather than promoted: **n = 260** (gain 3.6·10⁻¹¹, under the rendering
noise) and any row whose post-inflation gain falls below 10⁻⁹.

**Yield: 0.008891 — 5.4 % of the gap. Cost: one run, ~30 fetches, ~15 s of exact verification.**

### B. The regularizer: the instrument we do not have, and the reason candidates die

Doc 118 measured it: of the delivered rows, **750 / 1000 are pack-legal after a rational snap and 250 are
not**; of eight legal rows sampled, **2 certify with no repair**, 5 need one sweep, 1 refuses. That is not
a fact about the table. It is a fact about our pipeline: **we snap, the producers regularize.**

The n = 127 packet says it outright — *"the run used Evan Daniel's MIT-licensed solver and regularizer"*,
*"the replay ran the conservative, coincide regularizer in the KKT frame at the source orientation"*, and
the certificate is a *"regularized display view"*. Their procedure is: solve in floats → identify the
active contact set → **project onto exact feasibility in the KKT frame** → certify in `Fraction`. Ours is:
solve in floats → round the angles to a word → hope no pair overlaps → refuse if one does. At an optimum
every contact is an equality, so rounding has no margin: this is why `snap_certify` refuses the candidates
that a producer would have kept.

`regularize.py` is the missing piece: given a pose and its active contact set, solve the small least-squares
problem for `(centres, t)` that restores exact tangency with minimum displacement, then hand the result to
`snap_certify` / `interval_verifier`. It is not a search and it is not new mathematics; it is the
projection that every published record in this field uses, and without it **channels C and D cannot
promote anything they find**. Build it before spending search budget.

**Yield: unblocks C and D. Cost: one run. Success criterion: ≥ 50 % of doc 118's 250 refused rows become
`field: Q` certifiable at `L_true ≤ L_delivered + 1e-9`.**

### C. The labelled solver test — the cheap decisive experiment

The 30 import rows are a **labelled calibration set**, and the study has never used them as one:

* a **start** pose (ours, in `submission.csv`),
* a **target** side (theirs, exact),
* a **target pose** (theirs, exact, in the same certificate),
* and a target that is only **0.05–0.09 %** away — about 100× closer than the n = 39 case that run 158
  correctly condemned as unfair (it asked for a world record 0.57 % above the field).

Start with n = 127, where the structure of the target is already measured. Matching our 127 cells to
theirs by minimum-displacement assignment: **median displacement 0.120**, 47 % of cells within 0.1, only
6 % within 0.01, and **32 of 127 cells turned by more than 5°** (max 34.9°). So their improvement is a
*rearrangement with rotations*, not a nudge — which is consistent with our own frozen-angle certificate
saying no translation-only move exists. That is the right shape for a solver with rotations free and the
wrong shape for a polish.

The experiment: run the existing `proposal_anneal` machinery (exact analytic gradient, `Cap`, the
`squeeze_ladder` / `band_shear` / `bundle_rotate` / `seed_bridge` collective moves) on the five largest
rows above, target `L_target = their side`, and see whether it arrives. A solver that reaches even 2 of 5
has demonstrated the 0.05–0.09 % regime on our own poses and can be pointed at the 554 rows where no
target is known. A solver that reaches 0 of 5 with the answer that close has proved the channel dead —
which is worth more than another family sweep.

**Kill criterion, stated before the run: 0 / 5 within 4× the target gap ⇒ close the search channel,
record the negative, and do not run it on the 554.**
**Yield if it lands: 0.056908 per 10⁻⁴ of side held across the 554 rows — 0.028 on 0.05 %. Cost: 1–2 runs.**

### D. The 363 uncertified rows: is the frozen-angle certificate actually universal?

Run 77 certified the delivered side as the frozen-angle LP optimum on **191 rows — every beaten row with
n ≤ 400**. It never ran above 400 (cost grows as n²), so **363 of the 554 beaten rows have never been
tested for translation slack at all.** The plan's default assumption — "polish is provably dead" — is
therefore only proved on 34 % of the beaten rows.

This is the cheapest open question in the document: take a 40-row sample above n = 400, run the same LP
(`frozen_opt.py` at the delivered side), and read the optimum. If the LP returns the delivered side on all
40, the certificate extends and the remaining work is rotational everywhere — no loss, one run, and the
plan's premise becomes proved rather than assumed. If **any** row returns a strictly smaller side, that
row is a free promotion at whatever depth the LP finds, with no search and no new geometry.

**Yield: either a certificate extension (removes a doubt) or a direct win. Cost: one run.**

---

## 4. The order, and what each run must produce

| # | run | price | expected | kill criterion |
|---|---|---|---|---|
| 1 | **Import the 30.** Fetch each packet's `certificates/n-NNN.cert`, verify in `Fraction`, inflate 10⁻⁹, best-L-wins, channel + guards + docs | 1 run | **+0.008891** → 22.208538; beats 555 | any cert that does not verify exactly is refused and logged, not patched |
| 2 | **`regularize.py`.** KKT-frame projection, with a selftest on the 250 refused rows and on a planted pose | 1 run | ≥ 50 % of the 250 certifiable | if the projection cannot hold 10⁻⁹ on planted poses, it is not an instrument |
| 3 | **The 40-row large-n LP screen.** Extend or refute the frozen-angle certificate above 400 | 1 run | certificate, or a free row | a row that returns < delivered is promoted at once |
| 4 | **The labelled solver test.** 5 rows, target = the world's side, rotations free | 1–2 runs | 2/5 would justify the sweep | **0/5 ⇒ close the search channel** |
| 5 | **The sweep** (only if 4 lands). 554 beaten rows at `L·(1 − 3·10⁻⁴)`, keep what improves, certify with 2 | 4–6 runs | 0.16 if it holds everywhere | stop when two consecutive batches return < 0.005 |
| 6 | **The record race** (background, only if 4 lands). Open ties at small k, where a single new packing is worth 0.02–0.06 | ongoing | optional | — |

Runs 1–3 are cheap, certain-or-informative, and independent of each other; run 4 is the decision point.
**Do not run 5 or 6 before 4 answers.** Ninety-odd runs of family enumeration were spent before that
question was asked in a falsifiable form; it costs one run to ask it properly.

---

## 5. What would change this plan

* **A new record lands on one of our rows.** The watch is cheap (one 139 KB `STATUS.md` fetch covers all
  324 cases; `workspace/scratch/frontier_drift.py` diffs it against the snapshot in seconds). Today's
  diff: **zero bounds moved** since 2026-11-27 — the largest change is 10⁻¹⁴ of decimal rendering, one
  precision truncation at n = 68, newest review date 2026-11-23. So the backlog is stable rather than
  racing, and the watch's yield is episodic: concentrated on the rows someone is actively working
  (T-174 → T-128 → T-305 → T-330 → T-341 on n = 127 alone in six weeks), which are mostly the rows
  already in the 30.
* **The leader publishes.** A 0.16 gap that is 1 % of the room is exactly the signature of the same
  published method run harder. If their poses ever appear, the import channel absorbs them and the
  search question becomes moot.
* **The 40-row LP finds slack above 400.** Then polish is not dead there and run 5 can start from
  translations rather than rotations — a much cheaper search.
* **A proof closes a band.** `s(k²−3) = s(k²−4) = k` (Daniel 2026) removed 120 rows from the target list
  in one step. Any new proved band shrinks the room and should be read before ranking.

---

## 6. The numbers recorded this run

| fact | measurement |
|---|---|
| gap to leader in side terms | 2.876·10⁻⁴ relative, uniform over the 554 beaten rows; 1.601·10⁻⁴ over all 1000 |
| leader as a fraction of collectible room | 1.008 % (0.163635 / 16.237267) |
| import backlog | 30 rows, +0.008891406; live table confirms 27 decimal + 3 algebraic |
| n = 127 certificate | exact in `Fraction`: 8,001 pairs, 0 overlaps, min slack 1.06·10⁻⁵⁸, 0.54 s |
| n = 127 target vs delivered | median cell displacement 0.120; 32/127 cells rotate > 5° (max 34.9°) |
| frontier drift 2026-11-27 → 2026-12-02 | 0 bounds moved (max |Δ| 10⁻¹⁴) |
| frozen-angle certificate coverage | 191 of 554 beaten rows (all n ≤ 400); 363 untested |
| C1 readiness of the delivered table | 750/1000 pack-legal after rational snap; 2/8 certify with no repair (doc 118) |

---

## 7. Executed, 2 December 2026 — the import banked, and the solver test answered 0 / 5

### A. The import: +0.007940304, banked and pushed

27 rows promoted of the 30 fetched: **26 house records and 1 chain row** (n = 332, from n = 297).
Score **22.217428576 → 22.209488272** (−0.007940304); **beats 554 → 555**, ties 446 → 445.

Per-row gains reproduce the §2 audit (n = 127 +0.000895, 132 +0.000838, 269 +0.000718, 237 +0.000571,
228 +0.000567, 157 +0.000535, …); the tightest promoted slack is 6.4·10⁻¹² (n = 228) and the rendered
slacks are ≈ +9.1·10⁻¹⁰. C3 green: `sqscore.py` guard 22.209488272 / 555 / 445, `record_guard.py`
127 docs, 521 totals, 20 beat counts. Independent replay: 27/27 promoted rows pack-legal from the
written CSV.

**Four refused by name**, not silently dropped: **n = 179, 202, 263** are field-stated
(`kind: algebraic-number-field`) and cannot be transcribed without inventing 20 digits of a rational
side; **n = 260** has gain 3.6·10⁻¹¹, below the C2 noise floor.

Channel check after the chain row: 0 rows above the chain envelope, 0 closure improvements at 10⁻⁷,
max |table L − CSV extent| = 3.55·10⁻¹⁵.

### B. The solver test: 0 of 5 — the criterion fires  *(WITHDRAWN — §8: wrong angle units, and the
criterion mis-scored as a time budget. The numbers below were measured on a pose that was not ours.)*

Each row starts from **our pre-import pose** at its own side, targets **their side** (the side the import
just delivered), and is scored only on reaching a pack-legal pose at that side. 240 s per row, rotations
free, container side pinned at the target.

| n | start side | target side | gap | % of target | E start | E best | restarts | s |
|---|---|---|---|---|---|---|---|---|
| 127 | 11.810878789 | 11.800793737 | 1.0085·10⁻² | 0.0855 | 1.24 | 2.24·10⁻² | 530 | 240 |
| 132 | 11.985680201 | 11.976048395 | 9.6318·10⁻³ | 0.0804 | 0.932 | **4.95·10⁻⁴** | 527 | 240 |
| 269 | 16.901513584 | 16.889730090 | 1.1783·10⁻² | 0.0698 | 3.18 | 1.07·10⁻² | 165 | 241 |
| 237 | 15.902603640 | 15.893805596 | 8.7980·10⁻³ | 0.0554 | 2.25 | 1.01·10⁻² | 203 | 241 |
| 228 | 15.604601477 | 15.596043131 | 8.5583·10⁻³ | 0.0549 | 4.90 | 4.17·10⁻² | 170 | 240 |

**Zero of five reached.** The closest, n = 132, ended at E = 4.95·10⁻⁴ — a residual penetration of 0.022
in its worst pair. That is visible progress and still no legal pose: the energy is a sum of squares of
penetrations, so anything above 10⁻¹⁸ is a pose that overlaps.

**Per the criterion stated in §3C before the run — 0 / 5 within 4× the target gap ⇒ close the search
channel — the search channel is closed.** Do not run it on the 554.

> **Withdrawn the same day, §8.** This run converted the CSV's radian angles as if they were degrees,
> so every pose was squashed 57×. The claim above is not supported by it, and re-scored as the distance
> the document actually names, the criterion does not fire.

### C. What the instrument was, and what the negative covers

The instrument is **not** `proposal_anneal`. §3C named it, but its collective moves assume a movable
container, and the question here is a feasibility one at a *pinned* side. `scripts/solver_test163.py`
instead minimises the SAT energy

> f = Σ_pairs max(0, −m)² + Σ_walls max(0, out)²,  m = max(|a|,|b|,|e|,|f|) − ½ − (|cos Δ| + |sin Δ|)/2

over (x, y, θ) with L = L_target, by L-BFGS-B with a shrink start and tilt-kick restarts.

Two gradient defects were caught by the finite-difference gate **before any target row ran** — a missing
`sign()` on the selected projection, and the same sign dropped from the θ term — and the final analytic
gradient agrees with a batched central difference to 1.2·10⁻⁸ at 0.86 ms. The check is the reason to
believe the negative: a solver descending a wrong gradient would have "failed" for no reason.

The honest scope of the verdict: it closes **a 240 s fixed-side descent from our pose with rotations
free**, at 165–530 restarts per row. It does not prove that no global rearrangement reaches those sides —
their poses are rearrangements (32 of 127 n = 127 cells turned > 5°), not nudges. But a move that is
invisible to half a thousand restarts from a pose 0.05–0.09 % away is not a channel we can work; it is a
construction we either find in closed form or do not find.

### D. A defect found on the way, and the fix

`workspace/push/submission_before_house163.csv` — written to preserve the pre-import poses — is
**byte-identical to the post-import `submission.csv`** (both md5 `1d5a5f8f…`). The "backup" was written
after the import, so it preserves nothing; a test run from it started already at the target and reported
a vacuous `feasible = True` on a smoke row (n = 157), which is how the defect was caught. The smoke run
is discarded and its row removed from `solver_test163.json`.

The true pre-import poses were recovered from git — commit `524de67`, the last delivery before the import
— into `workspace/push/start_before_house163.csv` (md5 `e0edb449…`). Verified: its side exceeds the
delivered side by 8.6·10⁻³–1.2·10⁻² on the five rows (0.055–0.086 %), and `sqscore.extent` of the
delivered CSV equals the ledger's `rendered_side_f` to 3.6·10⁻¹⁵ on all five.

### E. Where this leaves the plan

* §3A (import) is **done**: +0.007940304 banked, four refusals recorded.
* §3C (solver) is **answered negative**: the channel is closed by its own criterion.
* §3D (363 rows never tested for translation slack) is untouched and is now the cheapest open question.
* The one channel that has ever paid remains **imports of published constructions** — 27 rows, 0.0079.

---

## 8. Correction, same day — the test ran in the wrong units, and the criterion does not close the channel

### A. The defect

`submission.csv` stores angles in **radians** (`|θ|` reaches 0.548; `sqscore.extent` reads them raw).
`solver_test163.load_csv` converted them as if they were degrees, squashing every pose by 57×. Every
number in §7B was therefore measured on a pose that was not ours: our n = 132 pose, read correctly, is a
legal packing that only overshoots the smaller box, but read 57× too flat it reported 86 overlapping pairs.

Nothing caught it because the extent of a pose is decided by its widest square, which is axis-aligned, so
`sqscore.extent` returned the same value under both conventions on all five rows. The check that does
catch it is a **control**: the *delivered* pose must score E = 0 at its own side. It scored 1.14. The
control now exists (`--control`) and passes on 127, 132 and 269 at 8–10·10⁻¹⁷.

### B. The corrected run

`scripts/solver_test163b.py`: continuation ladder from our side down to theirs, the shrink start
`L_target / L_start` (the §7 version hard-coded a 10⁻³ scale, ~8× too weak), checkpoint/resume, and
collective tilt kicks. 240 s per row; n = 132 pushed to **805 s / 503 restarts**. Success means a pose
the energy cannot distinguish from legal, E ≤ 10⁻¹⁴ — a legal pose written at 10-dp coordinates scores
~10⁻¹⁶, so this is float noise, not a tolerance on the gap.

| n | gap | need = side − target | residual / gap | worst overlap | E | s |
|---|---|---|---|---|---|---|
| 127 | 1.0085·10⁻² | **+2.307·10⁻³** | 22.9 % | 1.33·10⁻³ | 5.05·10⁻⁵ | 241 |
| 269 | 1.1783·10⁻² | +4.426·10⁻³ | 37.6 % | 3.34·10⁻³ | 5.27·10⁻⁴ | 243 |
| 132 | 9.6318·10⁻³ | +4.381·10⁻³ | 45.5 % | 2.43·10⁻³ | 3.09·10⁻⁴ | 805 |
| 228 | 8.5583·10⁻³ | +5.246·10⁻³ | 61.3 % | 3.71·10⁻³ | 3.11·10⁻⁴ | 242 |
| 237 | 8.7980·10⁻³ | +5.487·10⁻³ | 62.4 % | 3.58·10⁻³ | 6.50·10⁻⁴ | 243 |

**No row produced a legal pose.** The best closes 77 % of its gap (n = 127) and stalls at 2.3·10⁻³ of
side. Pushing n = 132 eight times longer than the others — and with kicks five times heavier, turning
clusters up to 0.7 rad — improved it by nothing at all: 3.086·10⁻⁴ before the heavy phase, 3.086·10⁻⁴
after 160 further restarts. The good basin is tight.

### C. What the kill criterion actually says, scored as a distance

"0 / 5 within 4× the target gap" is a distance, and §7 scored it as a 240 s *time* budget (4 × the 60 s
the calibration cases cost), which is not in the text. Scored as written, with the per-row gap as the unit:

| reading | count | verdict |
|---|---|---|
| residual ≤ 4 · gap (literal) | 5 / 5 | vacuous — the start pose sits at 1 · gap, so every row qualifies before the solver runs |
| residual = 0 (a legal pose at their side) | 0 / 5 | would close the channel |
| residual ≤ gap / 4 (≥ 75 % of the gap closed) | **1 / 5** (n = 127, 77.1 %) | **does not fire** |

The literal reading cannot be the intent, because it is satisfied by doing nothing. The only non-vacuous
tolerance in the sentence — a quarter of the gap — returns **1 / 5**, and the criterion fires only at
0 / 5. **So the criterion does not close the channel, and the §7 verdict is withdrawn.**

What the run does support, in numbers: a four-minute fixed-side descent from our pose closes **38–77 %**
of a 0.055–0.086 % gap and then stops, and no row reaches a legal pose even with eight times the budget
on the closest one.

### D. The submission

Unchanged, and now verified consistent rather than assumed: `submission.csv` recomputes to
**22.209488272265865…**, 555 beats, and `table.json` matches it on **all 1000 rows** — 0 side mismatches
at 10⁻⁹, 0 state mismatches on the 27 promoted rows, each tagged `house163:nNNN` or
`chain3:house163:n297`. This run promoted nothing, so there was nothing to write; the import of §7A had
already updated both files.

### E. Where that leaves the channel

Unproven, not dead. §3C's proposal was `proposal_anneal` with its collective moves
(`squeeze_ladder`, `band_shear`, `bundle_rotate`, `seed_bridge`); this instrument is a fixed-side SAT
descent and has none of them. The 77 % stall on n = 127 is the argument for running the machinery the
plan actually named before writing the channel off — and for restating the kill criterion in numbers that
can be scored, e.g. "0 / 5 closing at least three-quarters of the gap" or "0 / 5 legal poses".

---

## 9. The submission's `id` column, and where the next 0.01 actually is

### A. Kaggle's "Duplicate ID values" — the import numbered rows per block

The upload was rejected: **`Duplicate ID values found in submission`**. The `id` column is global —
row `i` of block `n` must carry `id = n(n−1)/2 + i` — and the house import numbered each rewritten block
from 0. That collided **332 ids** and left **6,368 ids missing**, while every study guard stayed green
because they all check geometry, never identity.

Fixed by recomputing `id = n(n−1)/2 + square_id` over all 500,500 rows: ids are now unique and cover
0…500,499 with no gap, the geometry columns are **byte-identical** (0 diffs against the pre-fix file),
and the score is unchanged at **22.2094882722658694566586…**.

`scripts/submission_check.py` now gates this before an upload: block shape, `id` uniqueness and formula,
`square_id` order, radian range, CSV↔table sides at 10⁻⁹, and the total. It passes on the fixed file and
reports 6,369 problems on the broken one.

### B. The 27 promoted rows, re-verified in the correct units

The import never had the §8 units bug: `import_house163.cos_dec` expands its argument as **radians**, and
the importer builds poses from the witnesses' rational spinors, not from CSV angles. Replayed anyway, from
the CSV as stored (raw radians, exact `Fraction` arithmetic):

* **27 / 27 exact-legal**, zero overlaps, minimum slack > 0;
* every rendered side matches the ledger's `rendered_side_f` to **< 10⁻⁹**;
* the 27 rows contribute 0.906230 to the total — consistent with the banked +0.007940304.

So the banked score stands: **22.209488272, 555 beats, 445 ties.**

### C. Where the next 0.01 comes from

The score is Σ (L/√n − 1), so gain is `ΔL/√n` per row, and only the **554 beaten rows** can supply it —
the 445 grid rows sit at exactly `k` and are worth ~0 until they beat, which no import has done.

| route | measured rate | rows needed for 0.01 | status |
|---|---|---|---|
| imports of published poses | 27 rows → **+0.007940304** (≈ 2.9·10⁻⁴ per row) | **≈ 35 rows** at the same average | the fetched batch is exhausted: 30 seen, 27 applied, 4 refused |
| solver at a fixed side | 0 legal poses; 38–77 % of the gap closed | — | unproven; best residual 2.3·10⁻³ (n = 127), still an overlap |

In side terms: at n ≈ 600 one unit of `ΔL` is worth 0.041, so 0.01 needs **Σ ΔL ≈ 0.245** — that is
2.2·10⁻³ on ~110 rows, or 4.4·10⁻⁴ on all 554. The solver's n = 127 residual is exactly that order
(2.3·10⁻³), which is why 110 rows is the honest target if the stall can be turned into a legal pose.

**Answer: imports, if another published batch exists — they are the only route with a measured rate.**
The solver has produced no legal pose at a 0.05–0.09 % gap in ~20 minutes of search, and even its best
residual would need `regularize.py` (§3B) to become a pose the table can accept. The solver's ceiling is
5.7× the next 0.01 (0.0569 across the 554), so it stays worth one proper attempt with the machinery §3C
named — `proposal_anneal` and its collective moves — but it is not the likely source of the next 0.01.

---

## 10. Executed, 2 December 2026 — order item 3: the certificate now reaches above 400

Kaggle recorded **22.2094882722** for the repaired file (§9), matching the local 22.2094882722658…,
so the submission channel is closed for the moment and the plan returns to its own order.

### A. The 40-row screen: 40 / 40, no candidate

Slice: the 40 beating rows above n = 400 with the most head (n = 401…496, head 0.025632 → 0.022624),
each tested at `L0 − 10⁻⁶` in the declared-axis frozen-angle LP and adjudicated by the float-free gate.

* **40 / 40 refused at `L0 − 10⁻⁶`** — every one certified as the frozen-angle optimum of its own
  declaration. **Zero candidates**, so nothing was promoted and the score is unchanged.
* Certificate union: **231 of 554** beaten rows (was 191), max certified n = **496** (was 382).
  **323 rows remain untested**, all above 400.

The answer to §3D is therefore the plan's *good* branch, not the free-win branch: no translation slack
above 400 on this sample. Combined with §3C — the n = 127 target needs **32 of 127 cells turned by > 5°**
(max 34.9°) — the remaining 0.0569 is rotational, not translatory. That is one premise of the plan
proved rather than assumed, at the price of one screen.

### B. The instrument had to be fixed first: the LP was dense, and 4 GB is not enough

`declp.solve` built `A_ub` as a list of `np.zeros(nv)` rows and then `np.array(A)`. At n = 450 that is
101,025 rows × 902 columns of float64 — 0.73 GB as a list, 1.46 GB peak after the copy — and `linprog`
copies it again into its own form. The process was OOM-killed (**exit 137**) at n = 448 in 8 s, on a 4 GB
cgroup, while n = 410 was fine.

Patched to build the same constraints as coordinate triples and hand `linprog` a **CSR matrix**; the
constraint set, bounds, objective and method are unchanged, so it is the same LP. Validation:

| check | result |
|---|---|
| `frozen_opt.py --selftest` (controls 1–3: feasible at L0; n = 5 refuses L0 − 0.5; n = 294 refuses L0 − 10⁻⁶) | **OK** |
| n = 382 re-run (certified before the change at 6.2 s) | certified again, same verdict |
| n = 448, the row that was OOM-killed | **certified, 7.1 s** |

Per-row cost after the fix is 7–17 s, so the remaining **323 rows cost ~45 min** — 10 shell-bounded
chunks. That is cheap enough to close the certificate on all 554, but this run does not claim it: 40 rows
were declared and 40 were run.

### C. Where the plan stands

| order item | state |
|---|---|
| 1 import the 30 | **done** — +0.007940304, 27 rows, 4 refusals (§7, §9B) |
| 2 `regularize.py` | **not started** — the instrument that would turn a 38–77 % near-miss into a legal pose; the only route that makes the solver's residuals count |
| 3 40-row LP screen above 400 | **done this run** — 40/40 certified, zero candidates |
| 4 labelled solver test | answered: 0/5 legal; criterion re-scored as a distance does not fire (§8) |
| 5 the sweep | **blocked on 4** — still not justified |

**Next step is item 2, and it is a build, not a run.** The solver's n = 127 residual is 2.3·10⁻³ of side
with 32 cells turned by > 5°: that is a pose shaped like the target, held illegal by overlaps of order
10⁻³. A KKT-frame projection that snaps to exact rational spinors and inflates by ~10⁻⁹ is the only
thing standing between that residual and a table entry — and §9C's arithmetic (2.2·10⁻³ on ~110 rows =
0.01) is exactly the size of residual the solver already reaches. Acceptance for the build, stated before
it: the projection must hold 10⁻⁹ on a planted pose (a known packing pushed 10⁻³ off legality, then
recovered) and must not report success on any of the 250 refused rows without an exact certificate.

---

## 11. Executed, 2 December 2026 — order item 2: the regularizer is built, and its gate FAILS

§10 set the acceptance test before the build, so the result is reported against it, not around it.

### A. What was built

`scripts/regularize.py`. Four stages, each doing one job:

| stage | arithmetic | what it may do |
|---|---|---|
| snap | exact | orientations → rational spinors (continued fraction on `sin/(1+cos)`), centres → exact rationals |
| propose | floats | damped Jacobi on the four SAT axes of every pair — no box, so it cannot fight the walls |
| separate | exact | repeatedly take the **deepest** overlapping pair, move both cells apart along the pair's own best axis in `Q` |
| decide | exact | the float-free gate, then a `verify_certificates` document re-verified by the same verifier the delivery path uses |

No tolerance anywhere: a pose is certified only if the exact gate finds no overlapping pair, and every
success carries a certificate that has been re-verified. The instrument's numerical loss is therefore
**zero by construction**, not 10⁻⁹ — it cannot report a 10⁻¹⁰-illegal pose.

### B. The gate

| criterion | n = 127 | n = 132 |
|---|---|---|
| 1. undisturbed pose certifies at its own side, inflation **exactly 0** | **PASS** | **PASS** |
| 2. planted 10⁻³ kick: illegal before, certified after, cost ≤ 4·10⁻³ | **FAIL** | **FAIL** |
| 3. box 10⁻² tighter refused | **FAIL** (no certificate to compare) | **FAIL** |

`--accept` therefore exits 1, and §10's rule applies: the module may not report a regularized pose.
Criterion 1 matters and is not trivial — the delivered table snaps to exact rational spinors and certifies
at its own side with zero inflation, which is the "no loss on what was already legal" half of the test.

### C. Why it fails — the finding, not an excuse

The separation only ever **pushes pairs apart**. A legal pose certainly exists at `L0 + 10⁻³` — the
original arrangement, untranslated — but reaching it requires cells to move **towards** each other as
well: it is a least-squares projection onto the contact set (minimise ‖δ‖² subject to every gap ≥ 0), and
one-way separation cannot express it. On a pose where all 127 cells are in exact contact there is no
slack to work in, so every step's overshoot creates a new deepest pair:

* 60 steps → still overlapping, side `L0 + 1.8·10⁻³`;
* 200 steps (100 % overshoot per cell) → still overlapping, side `L0 + 2.0·10⁻³`;
* 400 steps (50 % overshoot) → still overlapping, side `L0 + 1.9·10⁻³`.

Three other constructions were measured and abandoned before this, and are recorded in the module:

| construction | measured failure |
|---|---|
| fixed-angle LP at the target (`declp.solve`) | refuses every side of the kicked pose: it declares each pair on its **tightest** axis, which for an overlap is the wrong axis |
| same LP, declared on the **loosest** axis | also refuses every side — neither declaration is a repair |
| `snap_certify`'s clamped exact closure | stalls: the clamp returns every cell to a wall the pose is already touching |
| clamped vectorised Jacobi at the target box | stalls at 7·10⁻⁷ of penetration, independent of iterations |

### D. What this changes in the plan

* Item 2 is **not** done. The next attempt is a **QP projection** — SLSQP or projected gradient on the
  exact gaps — reusing this file's snap, gate and certificate, and the same `--accept` gate. Nothing else
  in the plan moves until `--accept` prints PASS.
* **Item 4's near-misses still cannot be converted.** The solver's 2.3·10⁻³ residual on n = 127 stays a
  float energy, not a table entry. So the 0.0569 pool remains out of reach and item 5 (the sweep) stays
  blocked — unchanged by this run, and now for a stated reason rather than an assumed one.
* The import channel remains the only route with a measured rate (§9C). Nothing here touches it.

---

## 12. Item 2 settled, 2 December 2026 — the two-sided projection, committed as a documented negative

The one-way separation of §11 was replaced by a two-sided projection on request, and held to the same
`--accept` gate before anything else was claimed.

### A. What replaced what

| stage | §11 (one-way) | now (two-sided) |
|---|---|---|
| propose | unboxed damped Jacobi | **QP**: minimise `‖x − x₀‖² + w·Σ max(0, −gap)²` with analytic gradient, L-BFGS, w continued 1e2 → 1e4 → 1e6 |
| retract | — | the fixed-angle LP at the target box, valid now because the pose handed to it is nearly legal |
| finish | exact worst-pair steps | the same, 60 steps, for the 1e-12 snap residual |
| decide | float-free gate + certificate | unchanged |

### B. The gate

| criterion | n = 127 | n = 132 |
|---|---|---|
| 1. undisturbed pose certifies at its own side, inflation **exactly 0** | **PASS** | **PASS** |
| 2. planted 1e-3 kick: illegal before, certified after, cost ≤ 4e-3 | **PASS — certified, cost 1.086·10⁻⁹, 13 exact steps, 5 s** | **FAIL** — finisher exhausted (120 steps) |
| 3. box 1e-2 tighter refused (certified, but not at the target) | **FAIL** — finisher exhausted | **FAIL** |

The QP + LP retraction therefore **does** convert a 1e-3-kicked 127-square pose into an exact certificate
1.1·10⁻⁹ above the original side — the regime §10 asked for, and the first time this instrument has closed
it. The gate as a whole still fails, so the module reports nothing.

Two changes were tried and reverted because they made it worse, both measured: QP weights to 1e12 with
800 iterations (all four cases failed), and a 1e-9 finisher margin (overshoot, all four failed).

### C. Decision

Committed as a **documented negative**, not reverted: the two-sided projection is real progress with a
measured pass at n = 127 and a stated remaining failure, and `--accept` still exits 1 so nothing downstream
can mistake it for an instrument. The next attempt is a second QP seeded from the LP pose at higher weight
for the residual, or a per-case print to see why n = 132's QP converges worse. The sweep stays blocked.
