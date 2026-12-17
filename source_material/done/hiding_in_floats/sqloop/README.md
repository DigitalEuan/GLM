# sqloop — the square-packing improvement loop

Score = sum over n = 1..1000 of (L(n) / sqrt(n) - 1).  Lower is better.

| | score |
|---|---|
| your table (squares_in_squares commit 35f8e74) | 22.208484395 |
| with the 32 rows in `results/` | **22.206110528** |
| with only the 24 rows that need no ledger change | 22.206876532 |

The final study record is in [`FINAL_STUDY.md`](FINAL_STUDY.md). The living development plan and whiteboard are in [`DEVELOPMENT_PLAN.md`](DEVELOPMENT_PLAN.md) and [`WHITEBOARD.md`](WHITEBOARD.md). The promoted canonical score is `22.20511073830447` with 37 exact certificates; lower is better. The earlier frozen baseline was `22.205663765882246` with 34 exact certificates.

## Needs

Python 3.10+, `numpy`, `scipy`, and a C++17 compiler.  (`matplotlib` only for `draw.py`.)
Tested on Linux.  macOS should work (the build falls back if `-march=native` is refused) but has not been tested.

Tell the scripts where your repository is:

    export SQ_REPO=/path/to/GLM/source_material/ToDo/squares_in_squares

They only read from it.  Everything is written inside this folder.

## 1. Reproduce the promoted canonical state

    python3 -I src/verify_gadgets.py data/gadgets.jsonl
    python3 -I src/loop.py --rounds 12 --name canonical_regression \
        --extra data/best_pool.pkl --gadgets data/gadgets.jsonl
    python3 -I src/export.py out/canonical_regression/pool.pkl \
        --to out/canonical_regression/export

Expected results: 90 validated gadgets, zero improved targets, score `22.20511073830447`, zero closure changes, and 37 exact certificates. The complete bridge evidence is in [`out/bridge_replay_20261211.zip`](out/bridge_replay_20261211.zip).

## 2. Put the rows into your repository

Uses `packbody_plugin.py` from the previous delivery, which re-judges every row with your own tools.

    mkdir -p $SQ_REPO/workspace/push/packbody/loop
    cp -r export/certificates $SQ_REPO/workspace/push/packbody/loop/
    cd $SQ_REPO
    python3 packbody_plugin.py stage              # dry run
    python3 packbody_plugin.py promote --write    # changes submission.csv and table.json, keeps a backup

Rows n = 333, 372, 409, 410, 450, 453, 456, 491 replace rows that have a frozen-angle certificate in
your ledger.  `cert_tally.py` (run by `synthesis_census.py`) then asks for an import record for them.
Either register them your usual way, or leave those 8 files out: the other 24 pass `sqscore`,
`provenance_repair --guard`, `synthesis_census` and `glm_wheels --audit`.  `record_guard` will list
documents that still quote the old total.

## 3. Keep searching

    python3 -I src/spiral.py --hours 8

One turn takes about 15 to 20 minutes on 2 cores; more cores help directly.  It continues from
`data/best_pool.pkl`, appends new rectangles to `data/gadgets.jsonl`, and can be stopped at any time.
Expect many empty turns: the heavy rectangles are already tight.

Other tools:

| command | what it does |
|---|---|
| `src/keystones.py out/check/pool.pkl` | which rectangles limit the most rows |
| `src/transfer.py RUNDIR out.jsonl data/gadgets.jsonl` | carry a tilted block to roomier rectangles |
| `src/lattice.cpp` (built on demand) | tilted-block search with exact best framing |
| `src/floor.py` | what can be proven about the lowest possible score |
| `src/draw.py data/gadgets.jsonl pic.png 12` | pictures of the most improved rectangles |
| `src/verify_gadgets.py data/gadgets.jsonl` | independent overlap check of the rectangle file |
| `src/loop.py --csv other.csv ...` | import better rows from another submission file (each re-certified) |

`RUNDIR` is a folder made by `keystones.py` (default `out/keys`).

## The idea

A *rectangle patch* (w, h, d, f) is w·h + d unit squares inside a (w+f) × (h+f) rectangle.
Patches chained corner to corner across a K × K grid add their extra squares:
s(K² + Σd) ≤ K + max f, as long as the widths and heights each fit into K.
So a row's side is set by the *worst* f in its chain, and one tighter patch can lower many rows.

The loop: chain patches → certify exactly → find the patches that limit most rows → tighten them → repeat.

## What was learned

* **Sawtooth.**  Write n = K² + D (D = squares above the previous square number).  For fixed D the
  excess L − K never increases with K, because adding an L-shaped strip keeps D.
* **Sensitivity.**  A what-if run (not real packings) with every patch tighter by δ gave:
  δ = 0.001 → 22.1765, 0.005 → 22.0546, 0.01 → 21.902.  Roughly 30 score points per unit of δ.
* **Keystones.**  353 patches limit the rows a chain can explain.  The top 45 carry 44 % of the weight.
  The heaviest are s(5)'s patch (proven optimal) and the one behind s(65) (Göbel).
* **What worked.**  One 9×15 patch with 3 extra squares went from f = 0.612885 to 0.608713: a large
  tilted block inside a frame of upright squares that had not been fully settled.
* **What did not.**  Parametric tilted rows (1,428 valid rectangles, none useful); removing corner
  squares so patches join flush (no change); public record packings as extra patch donors (no change);
  squeezing whole composed rows (1e-12 to 8e-8).
* **The floor.**  `floor.py` proves at least 2.664 for n ≤ 1000 (relying on a 2026 preprint,
  arXiv 2609.37410).  The true minimum lies somewhere between that and the best packings known.
  The floor itself keeps rising as n goes beyond 1000, so no single total can serve for all n.

## Credits and sources

* The chain composition follows Chris Deotte's multi-gadget fault-line idea (Kaggle), seen through
  https://github.com/tiagocabo/kaggle-squares-in-squares.  The code here is an independent implementation.
* `data/gadgets.jsonl` was found by optimising rectangles starting from patches cut out of your table
  and from scratch.
* If you import other people's submissions with `--csv`, check the competition rules and credit them.
