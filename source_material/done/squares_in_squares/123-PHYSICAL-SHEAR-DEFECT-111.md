# 123 — Physical shear-seam defect: the coupled (x, y, θ) attack on n = 111/112

Run 171 · 2026-12-02 · governed by `DIRECTORS-NOTE.md`

Run 170's two probes froze every angle. This run gave every cell three degrees of
freedom, built the tectonic plate/ribbon word, compressed the box, and put the
resulting states to the exact gate. **No candidate passes C1; nothing is
promoted.** The value of the run is the measured clearance: the exact minimum
gap of each construction at the target side, and the two structural reasons the
family cannot close.

Gate (unchanged): C1 exact SAT on the rendered Fractions; C2 delivered side −
rendered side > 1e-9; C3 strictly positive verified `sqscore`; C4 D0 ≤ 1e-9,
provenance, channel and closure 0.

## 1. The constructions

**Tectonic word (n = 111).** Two axis-aligned plates of 5×10 cells (50 + 50) at
`[0,5]×[0,10]` and `[5.9,10.9]×[0.9,10.9]` (a 0.9 shear offset), and 11 unit
squares rotated at the rational spinor `t = 1/2`,

    (cos θ, sin θ) = ((1 − t²)/(1 + t²), 2t/(1 + t²)) = (3/5, 4/5),

laid along the seam at `x = 5.55` from `y = 0.9` to `y = 10.1`. Count
`50 + 50 + 11 = 111`. The box starts at **11.6** and shrinks in 0.02 steps; the
plates are the "sliding tectonic blocks" and the diamonds are the shear ribbon.

**n = 112 variant.** The same two plates with a twelfth diamond appended at the
top of the seam (`50 + 50 + 12 = 112`), i.e. the 9-cell defect instead of the
10-cell one.

**Staircase word (control).** The exact 11×11-minus-10-cell staircase, 111 axis
cells, legal at 11.0. The compression ladder starts at 11.0 and takes 0.003
steps.

**Insert word.** The delivered n = 110 beat (side 10.996783398) plus one square
at the best void slot. Run 170 used an axis square; the all-angle scan (0…44°,
2° grid) puts the largest empty square at **half-side 0.327 at 2°**, at
`(1.364, 10.656)`; a unit square therefore overlaps by at least 0.173. That is
the seed.

## 2. The coupled dynamics, and what they measured

Two solvers were built and both were run.

**(a) Rigid-body impulses.** Minimum-translation-axis impulses split between the
pair, torque from the impulse at the contact midpoint, velocity damping and the
box clamp. At the insert seed in an 11.05 box it reduced the worst penetration
from 3.39e-1 to 7.4e-2 by sweep 500 and then **diverged to 1.56e-1**: the box
clamp keeps returning energy. Recorded and discarded as unstable.

**(b) Position-based coupled descent (the verdict instrument).** Every
overlapping pair is projected apart by half its minimum penetration
(translations), then each square is offered `θ ± δ`; a rotation is accepted
**only if the global maximum penetration strictly falls**. The step decays on a
stall and re-heats. This is monotone in the worst overlap by construction.

Compression results at the target sides (exact minimum gap from a full scan of
all pairs of the 10-dp render; `verify`'s first-refusal value is not used):

| seed | n | side | min exact gap | pair | C1 |
|---|---:|---:|---:|---|---|
| staircase | 111 | 10.997000000 | **−5.620326e-3** | (20, 21) | fail |
| insert | 111 | 10.996783398 | **−1.108732e-1** | (66, 110) | fail |
| tectonic | 111 | 11.600000000 | **−1.742315e-1** | (102, 103) | fail |
| tectonic | 112 | 11.600000000 | **−2.151798e-1** | (106, 107) | fail |

The insert ladders also ran with room: float residual **8.378e-2** at 11.08 and
**1.855e-2** at 11.30 (no exact pose saved), so the seed is locally rigid even
where a legal packing certainly exists; those numbers are **probe residuals, not
geometric bounds**. The tectonic ladder at 12.0 keeps 1.592e-1.

**The torque diagnostic.** On the exact staircase compressed to 10.997 the angle
pass accepted **0 rotations in 300 sweeps** (the `torques 0` column of every
sweep). The θ degree of freedom is present but never useful at this jam: any
rotation enlarges the square's support and raises the worst overlap, so the
state sits in a torque-free local minimum. The two failing pairs are instructive:

- staircase (20, 21): two adjacent cells of a **full axis row** (rows 1–7 carry
  eleven cells). A row of eleven unit squares has width exactly 11 in its
  minimal direction, so a 10.997 box forces a 3e-3 row overlap; the projection
  cannot push it into the ten-cell defect corner, which touches only rows 8–11.
- tectonic (102, 103) and (106, 107): **adjacent ribbon diamonds**, spaced 0.92
  apart while a unit square needs 1.0 (1.414 at 45°) of seam per cell.

## 3. Why this family cannot close (the structural clearance)

1. **Every unit square is at least 1 wide in every direction.** Its support
   width is `|cos φ| + |sin φ| ≥ 1`, with equality only on an axis. A ribbon
   cell therefore cannot fit a channel narrower than 1; at 45° it needs √2 =
   1.414. A two-plate seam with a ribbon is at least `a + 1 + b` wide unless the
   plates are notched — and the notch cells are the defect itself.
2. **The ribbon needs more seam than the plates have.** 11 (12) ribbon cells
   side-by-side need 11 (12) units along the seam; the plates are 10 tall, so
   the seam is at most 10. The seed's 0.92 pitch is over-dense by construction;
   no translation or rotation can add seam length.
3. **The defect word's full rows are a hard barrier.** The staircase is a tie at
   exactly 11.0; below that, its 11-cell rows overlap by the compression, and
   the exact gate names the first such pair (20, 21) at −5.62e-3 for 10.997.
   The defect corner is available only to rows 8–11.
4. **The n = 110 pocket is closed.** The all-angle void scan gives a maximum
   half-side of 0.327 (2°), so the 111th unit square must overlap by ≥ 0.173;
   the coupled relaxation reduces the worst gap to −1.109e-1 but not to zero.

## 4. Adjudication

**None of the four probed states is collision-free**: the full-pair exact scans
above return negative minimum gaps, so the run did not enter its rational snap /
Fraction repair step (that step is defined only for a collision-free pose). This
**measures the four probes, not the existence question** — it is not a proof
that no packing of 111 or 112 unit squares fits below 11, only that these four
constructions do not. No candidate passes C1–C4; no removal closure was
triggered; `submission.csv` and the root `WHITEBOARD.md` are untouched. The score
stands at **22.208484395** (555 beats, 445 grid ties).

Per the run brief, Run 170's two attempts are now labelled **probes** in doc 122,
with the exact gaps above recorded there and here.

## 5. Record and guards

- New instrument: `scripts/shear_seam.py` (two solvers, four seeds, compression
  ladder, pose dump, and `--scan` for the full-pair exact minimum). Discovery
  only — floats propose, the exact gate disposes.
- Docs: this file; doc 122's §4 probe note; `04-RUN-LOG.md` row 171; `STATUS.md`,
  `NEXT_STEPS.md`, `DIRECTORS-NOTE.md`.
- Guards: `sqscore.py --guard`, `record_guard.py` (R4), `cert_tally.py`,
  `glm_wheels.py --audit`, `py_compile` on the new script.

## Reproduction

```
python3 scripts/shear_seam.py staircase --iters 400 --side 10.997 --shrink 0.003
python3 scripts/shear_seam.py insert   --iters 400 --side 10.99678339845 --shrink 0.003
python3 scripts/shear_seam.py tectonic --iters 400 --side 11.6 --shrink 0.02
python3 scripts/shear_seam.py tectonic --extra 1 --iters 400 --side 11.6 --shrink 0.02
```

The pose dump is `/tmp/shear_pose_<mode>.json`. The four probe poses are committed
at their measured sides under `workspace/push/shear_probe_poses/`, and the
numbers in §2 are reproduced directly from them:

```
python3 scripts/shear_seam.py --scan workspace/push/shear_probe_poses/staircase_10997.json
python3 scripts/shear_seam.py --scan workspace/push/shear_probe_poses/insert_1099678.json
python3 scripts/shear_seam.py --scan workspace/push/shear_probe_poses/tectonic111_116.json
python3 scripts/shear_seam.py --scan workspace/push/shear_probe_poses/tectonic112_116.json
```

`--scan` renders the dump exactly as the gate does (10 dp centres, 12 dp angle,
`cos_dec`/`sin_dec`), checks every pair on all four axes in `Fraction`, and
prints the full-pair minimum with its pair; it also prints `import_house163.verify`'s
first refusal, which is not the minimum.
