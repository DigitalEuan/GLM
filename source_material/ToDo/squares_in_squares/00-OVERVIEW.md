# TCT Square-Packing Table — Project Overview

> Restored from the supplied attachment and aligned with the canonical Run 52 repository state.

> **Start here every run: [`DIRECTORS-NOTE.md`](DIRECTORS-NOTE.md)** — the standing perspective: what we are doing, what “no floats” means here, what is already proved (as leverage), the open leads, and the C1–C4 promotion gate. Read it before proposing a route; update it in the same commit if a number changes. Historical Run 15/32/36 values remain in the run ledger.

This is the working repository for the **TCT competition table**: a
1,000-row table of container side lengths `L(n)` for packing `n` unit
squares into the smallest square container, scored as
`Σ (L(n)/√n − 1)` over `n = 1..1000`.

**Current canonical score: 22.208484418** (rounded **22.208484**; set by the run-168
field import of n = 179, 202, 263, after the run-163 house import and the run-47
re-score, 555/1000 rows beat grid, gap to the reported leader 0.163635).
Enforced by `scripts/sqscore.py`'s `guard()` and checked against every document
by `scripts/record_guard.py` since Run 52. Run 15's 22.823536, Run 32's
22.645991 and Run 36's 22.642386651 remain historical milestones.

## What exists

| Artifact | Where | Status |
| --- | --- | --- |
| 1,000-row table with per-row provenance | `download/table.json` | stable, 9 sources (`grid`, `exact`, `gobelS`, `gobel2`, `gobel3`, `chain3`, `removal`, `closure`, `aux`) |
| Exact geometric verification of table rows | `download/exact_snap.json` | refreshed on the run-15 frontier (run-14 record: 875/1000; see also `atlas_exact_replay.json`: 76/76 imported states exact-verified in Fraction arithmetic) |
| Galois certificates (minimal polynomials + invariants) | `download/galois_certificates.json` | 1,169 certificates |
| Leech-map cross-check of row geometry | `download/leech_map.json` | 3-tier classification, cross-checked against exact verification |
| Lean formalisation of the layer theory | `workspace/lean/tct_squares/TCT/` | `Basic.lean` compiled (1 deliberate `sorry`); `Layers.lean`/`GolayData.lean`/`Octads.lean` on the real Golay code (run 14) |
| Process audit (score-integrity checks) | `download/process_audit.json` | all checks green |

## The three pillars

1. **The table itself** (`table.json`), with every row carrying its
   construction source and numerical provenance. Rows 1–8, 10, 14,
   15, 24, 35 are provably optimal (literature); 94 rows are provably
   optimal today counting the Nagamochi class (run 12, section B of
   the run log).

2. **Exact verification** (`02-EXACT-VERIFICATION.md`): the geometry
   of every row that has a certificate is re-checked in exact
   `Fraction` arithmetic — container fit and pairwise square
   non-overlap as closed predicates over the certificate field.
   The earlier Run 15 certificate boundary is historical; the Run 36 record
   reports 1,000/1,000 delivered submission rows passing the SAT gate and CSV
   round-trip.

3. **The layer theory** (`01-LAYERS.md`): a perception-layer lattice
   from floor parity (with the real binary Golay code as the
   error-correcting substrate) up through Griess and Conway labels to
   certificates, formalised in Lean 4 / Mathlib.

## Where to read next

- `DIRECTORS-NOTE.md` — **the standing card: orientation, no-float definition, proved leverage, open leads, C1–C4 gate** (added run 116)
- `118-EXACT-PROVENANCE-READ.md` — the exact read of the delivered table: which numbers the packings decide, which the clearance decides, and the 448 of 1,000 rows the exact-word vocabulary cannot judge (run 162)
- `01-LAYERS.md` — the layer lattice and its Lean formalisation
- `02-EXACT-VERIFICATION.md` — exact verification, what broke, what was fixed, what remains
- `03-REPRODUCE.md` — every command, in order
- `04-RUN-LOG.md` — the condensed ledger of all 14 runs

Data files are in `download/`; scripts in `scripts/` (78); the Lean
project in `workspace/lean/tct_squares/` (Mathlib v4.8.0). The roadmap
is `docs/NEXT_STEPS.md` (from the mimoclaw session); the gap instrument
is `scripts/gap_analysis.py` (validated 11/11 against its published census).
