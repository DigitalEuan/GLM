# Phantom-hunt, third sortie -- the conic rung (W2) flown, the frontier deepened

Run: `src/sortie3_queue.py` (+ the frontier/hunt drivers), engines
`src/ph_conic.py` (new) and `src/ph_lp.py` (sortie-2, fallback). Ledger:
`sortie3_ledger.jsonl`; certificates: `certs/sortie3/*.json`; table:
`sortie3_frontier_table.csv`.

## What was flown

1. **The W2 rung (arbitrary-precision conic solving).** The SDPA-GMP binary
   is not available in this sandbox, so the rung was flown in-house in the
   same precision class: an **exact rational vertex refinement** -- the grid
   conic program is scouted by float64 HiGHS, its active system is re-solved
   as an EXACT rational linear system over GMP integers (fractions.Fraction;
   mpmath confirmed on the gmpy2 backend), and the exact vertex is
   reconstructed dyadically and certified by the unchanged exact-Sturm
   arbiter.  Margins drop from sortie-2's float-fuzz floors (3e-4) to
   dyadic-fuzz floors (2^-40 and beyond), which is where the tighter bounds
   come from.
2. **Frontier deepening (the degree ladder).** 51 + 21 planned runs across
   d = 1, 2, 3, 4, 8, 23, 24 at degrees m = 9..28, contact structures
   (dual-shell / published CE forced-double-root sets / omega-free), and
   beta ladders around the published shapes.
3. **The d = 23 hunt** (Gate E's guarded target): CE contact structures at
   the published width, omega-free structures, degree ladder m = 9..28.

## Headline results (centre density, min-distance-2 normalisation)

Matched-degree gains of the exact-vertex rung over the sortie-2 engine
(same beta, same omega, same degree):

| d | m | sortie-2 | sortie-3 refined | gain |
|---|---|----------|------------------|------|
| 1 | 9  | 0.602600 | 0.593362 | 1.5% |
| 1 | 11 | 0.570800 | 0.539906 | 5.4% |
| 2 | 11 | --       | 0.363743 | (beats sortie-2's m=13: 0.382152) |
| 3 | 11 | 0.391983 | 0.271386 | 30.8% |
| 4 | 11 | 0.337033 | 0.297433 | 11.7% |

Deepest certified bounds per dimension (this sortie; sortie-2 frontier in
parentheses): d=1: **0.539906** @ m=11 (0.550113 @ m=17); d=2: **0.363743**
@ m=11 (0.382152 @ m=13); d=3: **0.271386** @ m=11 (0.391983 @ m=11);
d=4: **0.297433** @ m=11 (0.337033 @ m=11); d=8: **0.271338** @ m=11
(re-confirmed); d=23: the m=9 smoke 28.515043 stands (higher-degree hunt
rows budget-blocked, see below).  Tripwire (never below an achieved
density): **0 violations in 70+ attempts**.  Parity-law exhibits: even
degrees m = 22, 26, 28 all rejected by the certifier, exactly as the
parity law requires.

## The published anchors, corrected

CE 2003 Table 3 (centre density, m = 5/6 forced double roots): d=3:
0.18616, d=4: **0.13126**, d=8: **0.06251** (m=11: within 1.000001 of E8),
d=23: **0.71601**, d=24: 1.01998 (m=11: within 1.0007071 of Leech).  The
second-sortie table had carried the ACHIEVED densities (0.125, 0.0625) in
the d=4/d=8 published columns; corrected in this edition.  Also newly
mined: CE's construction (Sec. 7 + Appendix C) is itself a
prescribed-double-root + exact-rational + Sturm pipeline -- the published
certificates live inside our family, and their normalisation f(0) = fhat(0)
reads V(0) = 1, bound = beta^{d/2} in our variables.

## The measured wall

At m >= ~21 (d=1) / ~13-19 (d >= 2), the cutting-plane loop no longer
converges to an exactly certifiable candidate within the sandbox budget
(2 cores; 8-10 cut rounds; Sturm certification cost explodes past the
pgcd fix -- primitive-normalised Euclid -- at degree ~25+).  The wall is
now MEASURED, not guessed: matching the published six-digit values at
CE's own construction degrees (23/27) and beyond (25-40) needs the fully
pinned contact structure (CE's 5-6 forced double roots + their (r, z)
nonlinear optimisation) or a real SOS/SDP pass -- either is now a
bounded, well-posed engineering task on exactly certified machinery.
