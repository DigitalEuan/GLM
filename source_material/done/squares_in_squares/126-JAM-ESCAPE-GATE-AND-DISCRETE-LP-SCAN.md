# 126 — Jam-escape stop-gate refused; discrete template LP scan refused

Run 174 · 2026-12-02 · governed by `DIRECTORS-NOTE.md`

## 0. The answer in one paragraph

**Both bounded attacks are refused, and neither enters C1–C4.** The n = 127 near-miss stop-gate ran
12 collective trials in **9.9 s** (cap 90 s): the best SLP residual is **5.788e-3** (the exact gate
needs 1e-9), the six cluster rotations make it worse (4.1e-2 … 4.4e-1), and no trial legalizes inside
11.8007937288. With run 173's anchor failure, the **Item 4 near-miss repair channel is closed as a
documented negative**. The discrete rational-spinor template scan ran **1,140 fixed-angle LP trials**
(190 on each of n = 111, 112, 134, 135, 159, 160) at L = K − 1e-8 from a loose (K + 0.01) state:
1,134 are LP-infeasible, and the six feasible points are the axis relaxation whose exact-gate overlap
is **+1.00e-8**, so the gate refuses all six. **Zero candidates, no promotion; score 22.208484395.**

## 1. The n = 127 jam-escape stop-gate

Pose: `workspace/push/solver_state_163b_127.json` (snapped and rebased). It has **181 overlapping
pairs**; the ten deepest gaps are **−1.191e-3 … −1.071e-3**. Twelve deterministic trials (fixed seed
173), each followed by the no-growth anchor SLP **at the delivered side 11.8007937288**, capped at 25
iterations, then the exact rational snap and the exact gate if the SLP reaches 1e-9:

| trial | SLP residual v | iters | gate |
|---|---:|---:|---|
| cluster10 rot +0.02 | 4.058e-2 | 25 | — |
| cluster10 rot −0.02 | 4.937e-2 | 25 | — |
| cluster10 rot +0.05 | 1.653e-1 | 25 | — |
| cluster10 rot −0.05 | 1.901e-1 | 25 | — |
| cluster10 rot +0.10 | 3.615e-1 | 25 | — |
| cluster10 rot −0.10 | 4.410e-1 | 25 | — |
| cluster20 rot +0.05 | 6.524e-2 | 25 | — |
| cluster20 rot −0.05 | 8.941e-2 | 25 | — |
| cluster10 shift +0.005,+0.005 | **5.788e-3** | 24 | — |
| cluster20 shift −0.005,+0.005 | 6.433e-3 | 25 | — |
| relief top10 +0.03 | 9.846e-3 | 25 | — |
| relief top10 −0.03 | 7.703e-3 | 25 | — |

The clusters are the cells incident to the ten (or twenty) deepest pairs, rotated rigidly about their
centroid; the relief trials add ±0.03 rad to the upper member of each of the ten deepest pairs.

**Result: REFUSED.** No trial got within three orders of magnitude of the 1e-9 gate, so none entered
the snap, exact SAT or C1–C4. The whole batch used **9.9 s of the 90 s budget**; the coarse rotations
tear the contact graph (v up to 4.4e-1), and the best move (a 5e-3 cluster translation) leaves
5.8e-3 of violation — one order *worse* than the unperturbed anchor's 2.5e-3 max. This is the
stop-gate's answer, not a tuning problem.

**Formal closure.** Together with run 173's anchor measurement (the near-miss's own basin stalls at
total 3.9e-2, max 2.5e-3), three independent attacks on n = 127 now agree: the unperturbed anchor SLP,
the collective-move batch, and the growth phase's +1.11e-2 certificate. **The Item 4 near-miss repair
channel for n = 127/132/228 is closed as a documented negative.** Reopening it requires a
zero-overlap construction, not another projection or local move.

## 2. The discrete rational-spinor template + fixed-angle LP scan

Rows: the highest-leverage open ties in r = 5..12 (r = K² − n), all delivered exactly at the grid side
K + 1.8e-9:

| n | K | r | delivered L |
|---:|---:|---:|---:|
| 111 | 11 | 10 | 11.0000000018 |
| 112 | 11 | 9 | 11.0000000018 |
| 134 | 12 | 10 | 12.0000000018 |
| 135 | 12 | 9 | 12.0000000018 |
| 159 | 13 | 10 | 13.0000000018 |
| 160 | 13 | 9 | 13.0000000018 |

Templates, all at rational-spinor angles θ = 2 atan(t), t = p/q:

* **axis** — the delivered state itself, all cells free (the baseline);
* **strip w** — a contiguous w-column band rotated rigidly by θ (w = 1, 2, 3);
* **diagonal w** — the |x−y| ≤ w/2 band rotated by θ (w = 1, 2, 3);
* **two-zone** — left/right blocks split at column K//3, K//2 or 2K//3, the right block rotated by θ;
* shifts: (0,0), (0.005,0), (0,0.005) for strips/diagonals; (0,0), (0.01,0), (0,0.01) for zones.

Spinors: t ∈ {1/8, 1/6, 1/5, 1/4, 1/3, 3/8, 1/2} (θ ≈ 14.3°, 18.9°, 22.6°, 28.1°, 36.9°, 41.1°,
53.1°). Each row starts from a uniformly loose copy, scale (K + 0.01)/K, so the translation-only LP
has room to close. The LP is `declp.solve` at **L = K − 1e-8** (HiGHS, 1e-10 feasibility); every
LP-feasible point goes to `declp.gate` (12-dp state, exact SAT, canonical side); a gate-ok point would
then go to the exact rational snap/gate.

**Result: 190 LP trials per row, 1,140 total.**

| outcome | count |
|---|---:|
| LP infeasible | **1,134** |
| LP feasible, exact gate refused | **6** (the axis trial of each row) |
| gate-ok | **0** |
| exact rational candidates | **0** |

The six feasible points are all the **axis** template: the LP compresses the loose grid to
L = K − 1e-8 and returns a state whose true extent is K − 1e-8 but whose pair overlap is exactly
**+1.00e-8** — the declared-axis relaxation has spent the requested compression as penetration. The
exact gate (SAT tolerance 0) refuses every one. Every rotated template is LP-infeasible: rotating a
band of the delivered grid creates conflicts the translation space cannot resolve. **No C1–C4 was
entered; nothing was promoted.**

This is a negative for this template family, not a lower bound: the fixed-angle LP is a
translation-space feasibility test, and these templates never supply the zero-overlap slack it would
need. A from-scratch layout with that slack remains the constructive route.

## 3. Ledger

- `submission.csv` and the root `WHITEBOARD.md` are **untouched**; no candidate passed C1–C4.
- Score **22.208484395**, 555 beats, 445 grid ties (unchanged).
- Item 5 remains blocked: no row promoted.
- New instruments: `scripts/jam_escape_gate.py` (bounded stop-gate, no writes),
  `scripts/discrete_scan.py` (bounded LP scan, no writes; the exact gate decides).
- Floats live only in the search stage; every reported side comes from the exact gate/snap.

## 4. Guards

`python3 scripts/sqscore.py --guard`, `scripts/record_guard.py` (R4), `scripts/cert_tally.py`,
`scripts/glm_wheels.py --audit` (0 float offenders), `py_compile` on both new scripts.

## Reproduction

```
python3 scripts/jam_escape_gate.py                 # 12 trials, 9.9 s, REFUSED
python3 scripts/discrete_scan.py --all             # 1,140 LP trials, 0 candidates
python3 scripts/discrete_scan.py --rows 111 --budget 90
```
