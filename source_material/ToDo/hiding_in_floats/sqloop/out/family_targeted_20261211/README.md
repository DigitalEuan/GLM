# Family-targeted optimization experiment (2026-12-11)

## Objective

Target the repeated geometric families observed near normalized excess values `F≈0.608713` and `F≈0.637029`, including validated neighbouring rectangle shapes, and test whether the exact-certificate yield or 1,000-row score improves beyond `out/final_optimized`.

## Method

The pilot manifest is `family_keys.txt`. It contains the two family representatives and neighbouring shapes that were present in the canonical `out/keys/need.txt` set. `raw/pilot.log` and `raw/pilot.jsonl` preserve the focused basin-hopping run (`12` seconds per active keystone, deterministic seed `20261211`). The pilot produced two tightened approximate candidate states: `(9,15,+4)` and `(11,16,+5)`.

Those two candidate states were donated to `src/loop.py` together with `out/final_optimized/pool.pkl` for a six-round deterministic full-pool replay. The replay log is `raw/family_replay.log`; its generated pool is `../family_replay/pool.pkl`.

## Results

The replay began at score `22.205663765882246`, made no exact-certified row improvement, and terminated after the first round because the score gain was zero. Exact export nevertheless re-verified all `34` existing certificates. The replay distribution has the same score, certificate count, and row states as the finalized baseline.

The apparent lack of gain is informative: the neighbouring rectangles tightened in isolation to approximately `F=0.707106781`, but the canonical donor enumeration found no chain whose exact construction beats an existing row. This avoids counting floating-point candidate states as certificates.

## Limitations and next steps

This was a focused family test, not an exhaustive global search. The keyattack stage only searches the validated keystone set and its locally represented neighbours; it does not prove that no other rectangle topology can improve the two families. The full replay uses the deterministic donor ordering and exact certificate construction already present in `src/loop.py` and `src/gadgets.cpp`. Any future expansion should add new topologies or wider rectangle dimensions, then repeat exact export and the full verification suite.
