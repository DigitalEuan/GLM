# 125 — Bounded Item 4: n = 127 and n = 132, and the cleaned acceptance

Run 173 · 2026-12-02 · governed by `DIRECTORS-NOTE.md`
(addendum: near-miss-first anchor and total-merit SLP, same day)

## 0. The answer in one paragraph

**The acceptance is clean and still passes; the minimal-side report now starts from the near-miss
itself, and that is what proves the growth phase is not a target-anchor artefact.** Criterion 1 is
strict (`L ≤ L0`), with the 2e-10 render allowance gated as a named `render_floor` sub-check. The
phase-2 bisection cuts the planted-kick costs to **2.566e-4 / 5.708e-4 / 6.125e-4**. The SLP now
accepts on the **total** violation (the LP's own objective) instead of the max: on n = 127 the anchor
attempt then runs 52 iterations instead of 3, but it still cannot legalize the near-miss — it drives
the total from 6.37e-2 to 3.93e-2 while the deepest pair *worsens* from 1.19e-3 to 2.47e-3. The
fallback growth certifies n = 127 only at **+1.1114e-2** and n = 132 at **+2.6200e-2**, both above the
delivered sides, so **no C1–C4 pass, no promotion, and Item 5 was not run**.

## 1. Acceptance cleanup

### A. Criterion 1 is strict, the render allowance is named

`certify.legal_at_target` and C2 remain strict. In `accept()` the criterion is now two values:

* `intact_strict` — `L ≤ L0` exactly (the general criterion);
* `render_floor` — `L ≤ L0 + 1e-12`, the named sub-check for the **rendered delivered CSV**.

`--strict` disables the floor. Measured: n = 127 `intact_strict = False`, `render_floor = True`
(the 1.3e-15 repair of the −1.378e-10 snap left by run 170's 2e-10 re-render); n = 132 and n = 269
pass the strict test.

### B. The SLP merit, and the near-miss-first anchor

Two changes matter for the minimal-side report.

1. **The merit is the total, not the max.** The LP minimises the sum of its slate slacks; the old
   line search accepted only if the *max* violation fell. On a pose with 181 overlapping pairs the LP
   reduces the total while the deepest pair stays put, so every trial looked like a failure, the
   trust region collapsed after three accepted steps, and the near-miss was declared jammed at every
   side. The acceptance now uses the total; the max remains the stopping test (< 1e-10).
2. **The anchor is the pose's own box.** `separate` computes the exact extent of the input pose; if it
   is above the target, it first runs the no-growth SLP **in that box, from that pose**. The outcome
   is recorded in `anchor` (`side`, `ok`, `max`, `total`, `iters`) whether it succeeds or not, and
   only then does the target-anchored phase 1/2 run. This is the "start from the near-miss itself"
   report.

### C. Bisection

After the growth LP finds a legal pose, `separate` bisects the side between the target (infeasible)
and the pose extent (feasible) with the angles frozen: six iterations, each one centre LP at the
mid side with the 1e-9 clearance and the exact gate.

| row | before bisection | after bisection |
|---|---:|---:|
| n = 127 kick | +1.798431e-3 | **+2.566488e-4** |
| n = 132 kick | +1.970409e-3 | **+5.708041e-4** |
| n = 269 kick | +1.960082e-3 | **+6.125238e-4** |

`python3 scripts/regularize.py --accept` → **PASS, exit 0** (n = 127, 132, 269; tight boxes refused;
all certificates verified).

## 2. Checkpoint fix and the bounded regeneration

`solver_test163b.py` wrote `workspace/push/solver_state_163b.json` as `store["_state"]`, which every
invocation overwrote — the reason only n = 228 survived run 163b. It now writes
`workspace/push/solver_state_163b_<n>.json` per row (and merges `_state` instead of replacing it),
and takes `--hard <seconds>` for a cap that includes the continuation ladder.

| row | cap | E_best | side_best | need | closed | rounds |
|---|---:|---:|---:|---:|---:|---:|
| 127 | 180 s | 4.793e-5 | 11.803136476 | +2.343e-3 | **76.77%** | 99 |
| 132 | 180 s | 2.960e-4 | 11.981040869 | +4.992e-3 | **48.17%** | 88 |

Both poses are saved. The 127 row reproduces run 163b's 77.1% within a minute; the 132 row is weaker
than the 805 s run's 54.5%, as the 180 s cap requires.

## 3. Conversion, the anchor, and the C1–C4 gate

Each saved pose went through `regularize` at the world's side. The record now carries the anchor
attempt at the pose's own extent, then the fallback certificate.

| n | world's side | near-miss side_best | **anchor** (own side) | anchor max | anchor total | fallback L | inflation |
|---:|---:|---:|---|---:|---:|---:|---:|
| 127 | 11.800793729 | 11.803136476 | 11.803136436, **ok=False** | 2.466e-3 | 3.932e-2 | **11.811907453** | **+1.111372e-2** |
| 132 | 11.976048386 | 11.981040869 | 11.981040627, **ok=False** | 3.914e-3 | 1.232e-1 | **12.002248398** | **+2.620001e-2** |
| 228 | 15.5960431312 | 15.601289195 | 15.601289191, **ok=False** | 8.217e-3 | 1.263e-1 | **15.626187373** | **+3.014424e-2** |

### A. What the anchor proves

The growth phase's +1.1e-2 / +2.6e-2 is **not** an artefact of anchoring at the target. Starting
from the near-miss at its own extent — the smallest box that contains it — the SLP cannot legalize
it either. It reduces the total (6.37e-2 → 3.93e-2 on n = 127) but the deepest pair gets *worse*
(1.19e-3 → 2.47e-3), and the same happens at +1e-3, +2e-3, +5e-3 and +1.1e-2 of extra room. The
near-miss's contact graph is jammed in its own basin; the +1.1e-2 is the nearest legal pose the
growth phase reaches from the original pose, not a starting-point mistake. This is the same
conclusion the solver reached from the other side (0/5 legal poses at the target), now measured with
the repair instrument itself.

### B. Adjudication

* **C1** (exact SAT at the candidate side): certificates verify at 11.811907453 / 12.002248398 /
  15.626187373, but **not at the world's side** (`legal_at_target = false` for all three).
* **C2** (delivered side − rendered side > 1e-9): fails — the fallback side is **above** the delivered
  side (11.811907 > 11.800794; 12.002248 > 11.976048; 15.626187 > 15.596043).
* **C3**: fails with C2. **C4**: not reached.

**No promotion. `submission.csv` and the root `WHITEBOARD.md` are untouched; the score stands at
22.208484395 (555 beats, 445 grid ties). Item 5 was not run.**

## 4. Record and guards

- `scripts/regularize.py`: strict/floor sub-checks, total-merit SLP, near-miss-first anchor,
  bisection, updated docstring.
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
