# 125 — Bounded Item 4: n = 127 and n = 132, and the cleaned acceptance

Run 173 · 2026-12-02 · governed by `DIRECTORS-NOTE.md`

## 0. The answer in one paragraph

**The acceptance is clean and still passes, and the growth overshoot is now measured rather than
guessed.** Criterion 1 is strict (`L ≤ L0`), with the 2e-10 render allowance gated as a named
`render_floor` sub-check; the phase-2 bisection cuts the planted-kick costs from 1.8–2.0e-3 to
**2.81e-4 / 5.23e-4 / 6.71e-4**, and on n = 228 the overshoot falls from +0.030872 to **+0.028943**.
`solver_test163b.py` now writes one checkpoint per row, and a **180 s hard cap** regenerated n = 127
(76.77% of its gap closed) and n = 132 (48.17%). Neither converts at the world's side: n = 127
certifies only at **+0.011054**, n = 132 at **+0.027281**, both worse than the delivered sides, so
**no C1–C4 pass, no promotion, and Item 5 was not run**.

## 1. Acceptance cleanup

### A. Criterion 1 is strict, the render allowance is named

`certify.legal_at_target` and C2 remain strict. In `accept()` the criterion is now two values:

* `intact_strict` — `L ≤ L0` exactly (the general criterion);
* `render_floor` — `L ≤ L0 + 1e-12`, the named sub-check for the **rendered delivered CSV**.

`--strict` disables the floor. Measured: n = 127 `intact_strict = False`, `render_floor = True`
(the 1.3e-15 repair of the −1.378e-10 snap left by run 170's 2e-10 re-render); n = 132 and n = 269
pass the strict test. The output prints both names, so a future reader sees which one carried the row.

### B. Phase-2 bisection

After the growth LP finds a legal pose, `separate` bisects the side between the target (infeasible)
and the pose extent (feasible) with the angles frozen: six iterations, each one centre LP at the
mid side with the 1e-9 clearance and the exact gate. The returned pose is the smallest one the fixed
angles allow; the reported `L` is its exact extent.

| row | before bisection | after bisection |
|---|---:|---:|
| n = 127 kick | +1.798431e-3 | **+2.810028e-4** |
| n = 132 kick | +1.970409e-3 | **+5.233878e-4** |
| n = 269 kick | +1.960082e-3 | **+6.710343e-4** |
| n = 228 near-miss | +3.087242e-2 | **+2.894273e-2** |

`python3 scripts/regularize.py --accept` → **PASS, exit 0** (n = 127, 132, 269; tight boxes refused;
all certificates verified). The n = 228 row shows the bisection is not a magic shrink: for that pose
family the fixed-angle minimum really is +2.89e-2, not the +5.2e-3 the solver was missing.

## 2. Checkpoint fix and the bounded regeneration

`solver_test163b.py` wrote `workspace/push/solver_state_163b.json` as `store["_state"]`, which every
invocation overwrote — the reason only n = 228 survived run 163b. It now writes
`workspace/push/solver_state_163b_<n>.json` per row (and merges `_state` instead of replacing it),
and takes `--hard <seconds>` for a cap that includes the continuation ladder.

| row | cap | E_best | side_best | need | closed | rounds |
|---|---:|---:|---:|---:|---:|---:|
| 127 | 180 s | 4.793e-5 | 11.803136476 | +2.343e-3 | **76.77%** | 99 |
| 132 | 180 s | 2.960e-4 | 11.981040869 | +4.992e-3 | **48.17%** | 88 |

Both poses are saved (`solver_state_163b_127.json`, `_132.json`). The 127 row reproduces run 163b's
77.1% within a minute; the 132 row is weaker than the 805 s run's 54.5%, as the cap requires.

## 3. Conversion and the C1–C4 gate

Each saved pose went through `regularize` at the world's side. The certificate at the reported side
verifies in exact arithmetic; the side is the bisected fixed-angle minimum.

| n | world's side | near-miss side_best | regularized L | inflation | legal at target | delivered L |
|---:|---:|---:|---:|---:|---|---:|
| 127 | 11.800793729 | 11.803136476 | **11.811847778** | **+1.105405e-2** | **false** | 11.8007937288 |
| 132 | 11.976048386 | 11.981040869 | **12.003329198** | **+2.728081e-2** | **false** | 11.9760483858 |

Adjudication:

* **C1** (exact SAT at the candidate side): the certificate verifies at 11.811847778 / 12.003329198,
  but **not at the world's side** — `legal_at_target = false` — so there is no candidate at the
  target.
* **C2** (delivered side − rendered side > 1e-9): fails for both, because the regularized side is
  **above** the delivered side (11.811848 > 11.800794; 12.003329 > 11.976048).
* **C3** (positive verified `sqscore` gain): fails with C2.
* **C4**: not reached.

**No promotion. `submission.csv` and the root `WHITEBOARD.md` are untouched; the score stands at
22.208484395 (555 beats, 445 grid ties). Item 5 was not run.**

The shape of the negative is worth keeping: the regularizer turns a **1e-3 planted kick** into a
certificate at 2.8e-4–6.7e-4 of side, but it cannot turn a **2.3e-3 / 5.0e-3 near-miss** into a pose
at the world's side — it legalizes at 1.1e-2 / 2.7e-2. The missing 1e-2 is a rearrangement, not a
repair, which is the same conclusion doc 119 §8 reached from the other side.

## 4. Record and guards

- `scripts/regularize.py`: strict/floor sub-checks, the bisection, the updated docstring.
- `scripts/solver_test163b.py`: per-row checkpoints, `--hard`.
- This report; `04-RUN-LOG.md` row 173; `STATUS.md`, `NEXT_STEPS.md`, `DIRECTORS-NOTE.md`.
- Guards: `sqscore.py --guard`, `record_guard.py` (R4), `cert_tally.py`, `glm_wheels.py --audit`,
  `py_compile` on both edited scripts.

## Reproduction

```
python3 scripts/regularize.py --accept                 # PASS, exit 0
python3 scripts/solver_test163b.py --row 127 --budget 180 --hard 180
python3 scripts/solver_test163b.py --row 132 --budget 180 --hard 180
python3 scripts/regularize.py --json <pose.json>       # one pose at one side
```
