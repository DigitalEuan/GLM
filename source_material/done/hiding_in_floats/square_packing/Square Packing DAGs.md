# Square Packing DAGs

*Date: 7 December 2026. Source of the counts: `table.json` of the squares_in_squares repo (commit 35f8e74), recomputed with the attached `stats.py`. Companion to the interactive page.*

Two pictures of what we know about the 2D square-packing project: **the packing system itself** and **the computation built around it**. Each node is one thing we know, tagged in the vocabulary of the *exact arithmetic visibility study*. Holes are things the picture needs that nobody has.

## How to read this

- An arrow `u --> v` means *u is used to establish v*. A hole sits upstream of the statements it would complete.
- Coordinates throughout: **K = ⌈√n⌉**, **k = ⌊√n⌋**, **r = K² − n** (repo), **D = n − k²** (sawtooth, `n = k² + D`). For non-square n, **D + r = 2k + 1**.
- Your sawtooth `n = K² + D` uses the floor for K; this document writes that integer as k to keep K = ⌈√n⌉ as in the repo (hole `h_conv`).
- Both graphs were checked acyclic in code (system: 46 nodes, 72 edges; computation: 36 nodes, 51 edges).

### Status vocabulary

| Tag | Status | Meaning | System | Computation |
|---|---|---|---:|---:|
| P | Proven | Elementary argument or exact arithmetic that can be re-derived here. | 9 | 2 |
| C | Exactly certified | An exact certificate exists and has been replayed in Fraction / interval arithmetic. | 2 | 6 |
| L | Literature, not re-checked | A proof or result reported elsewhere (paper, preprint, Lean log). Quoted from the repo notes; I did not re-derive it. | 3 | 1 |
| M | Measured | A count or observation over the table or over search runs. True for what was looked at; no proof beyond it. | 13 | 9 |
| D | Definition / convention | A name, a format or a convention. Neither true nor false; the study's 'artifact' class. | 5 | 9 |
| W | What-if model | A calculation on a model, not on real packings (the study's 'model dynamics' class). | 0 | 1 |
| J | Labelled conjecture | A claim somebody holds without a derivation. | 1 | 0 |
| H | Hole | Something the picture needs and nobody has. Drawn dashed, upstream of what it would support. | 13 | 8 |

## 1 · The packing system

**What the picture says.** Definitions (K, k, r, D) lead to a few proven laws (grid bound, removal, area bound, the L-strip step). The L-strip step gives the cascade theorem and the Cascade Family Planner, which generates upper bounds along a column of fixed D. The regimes by r (Grid Lock, Open Frontier, Saturated) and the three laws are measured on the table. The families that fill the table are separate recipes, and the angle vocabulary and field census describe them. Nothing yet links the recipes into one rule.

```mermaid
flowchart LR
  a_prob["D · s(n): least square side holding n unit squares"]:::sD
  a_score["D · Score = Σ (L(n)/√n − 1), n ≤ 1000"]:::sD
  a_K["D · K = ⌈√n⌉ and k = ⌊√n⌋"]:::sD
  a_r["D · r = K² − n  (deficit below the next square)"]:::sD
  a_D["D · Sawtooth  n = k² + D,  D = n − k²"]:::sD
  a_id["P · D + r = 2k + 1"]:::sP
  a_grid["P · Grid bound  s(n) ≤ K"]:::sP
  a_mono["P · Removal:  s(n) ≤ s(n+1)"]:::sP
  a_area["P · Area bound  s(n) ≥ √n"]:::sP
  a_floor["L · Proven floor: Σ ≥ 2.6642 for n ≤ 1000"]:::sL
  a_lstrip["P · L-strip step: side k+δ → k+1+δ adds 2k+1 cells"]:::sP
  a_casc["P · Cascade theorem: one (D, k₀, δ<1) ⇒ every k ≥ k₀"]:::sP
  a_noninc["P · Excess δ(D,k) = s(k²+D) − k never rises with k"]:::sP
  a_planner["P · Cascade Family Planner"]:::sP
  a_cols["M · 60 D-columns cover n ≤ 1000"]:::sM
  a_tabnon["M · Table obeys the law: 909 pairs, 9 tiny rises"]:::sM
  a_notsat["M · Cascade is not saturated: 451 of 555 beats improve on k−1"]:::sM
  a_lock["L · Grid Lock r ≤ 4: 149 rows, 148 ties"]:::sL
  a_open["M · Open Frontier r = 5..26: 509 rows, 212 beats, 297 ties"]:::sM
  a_sat["M · Saturated r ≥ 27: 342 rows, all beaten"]:::sM
  a_l1["M · Law 1  Multi-Class Necessity"]:::sM
  a_l2["M · Law 2  Flip-graph barrier"]:::sM
  a_l3["M · Law 3  Strip footprint c + s ≥ 1"]:::sM
  a_g_grid["P · Grid family: 445 ties, axes only"]:::sP
  a_g_named["C · Named constructions (Göbel 45° strips, de Winter): 55 rows"]:::sC
  a_g_survey["M · Survey records (Friedman SVGs: exact, aux): 78 rows"]:::sM
  a_g_comm["M · Community and search records: 268 rows"]:::sM
  a_g_house["M · house163 rows: 30"]:::sM
  a_g_der["C · Derived rows (chain3, closure, removal): 124"]:::sC
  a_vocab["M · Angle vocabulary: 445 axes-only · 98 {0°,45°} · 457 other"]:::sM
  a_field["M · Field census: 447 grid · 100 pose · 26 side-field · 4 rational-t · 424 continuous"]:::sM
  a_nonrat["L · Optima need not be rational: n = 5, n = 39"]:::sL
  a_goal["J · Aim: total ≈ 22.000001 (yours, 'I think' optimum)"]:::sJ
  h_unify["H · No rational rule (K, r, D) → construction"]:::sH
  h_l1["H · Law 1 untested beyond n ≤ 1000"]:::sH
  h_ties["H · 293 open ties"]:::sH
  h_front["H · Why the frontier sits where it does (j* ≈ 0.75K)"]:::sH
  h_bases["H · No base for D ≥ 38 up to k = 31"]:::sH
  h_lim["H · No closed form for the limit δ*(D)"]:::sH
  h_inter["H · Interleaved multi-domain and off-grid blocks not enumerated"]:::sH
  h_cont["H · Are the 424 'continuous' rows really non-algebraic?"]:::sH
  h_auth["H · No authorship tag: provenance is not human vs algorithm"]:::sH
  h_eff["H · 'Efficiency score' not defined"]:::sH
  h_conv["H · Two K's: ⌈√n⌉ (repo) vs ⌊√n⌋ (sawtooth)"]:::sH
  h_pre["H · arXiv 2609.37410 not checked"]:::sH
  h_beyond["H · n > 1000: extended table not fully verified"]:::sH
  a_prob --> a_score
  h_eff --> a_score
  a_prob --> a_K
  a_K --> a_r
  h_conv --> a_r
  a_K --> a_D
  h_eff --> a_D
  h_conv --> a_D
  a_r --> a_id
  a_D --> a_id
  a_K --> a_grid
  a_prob --> a_mono
  a_prob --> a_area
  a_area --> a_floor
  a_K --> a_floor
  h_pre --> a_floor
  a_D --> a_lstrip
  a_lstrip --> a_casc
  a_casc --> a_noninc
  a_mono --> a_planner
  a_casc --> a_planner
  a_noninc --> a_planner
  a_D --> a_cols
  a_planner --> a_cols
  a_noninc --> a_tabnon
  a_cols --> a_tabnon
  a_tabnon --> a_notsat
  h_lim --> a_notsat
  a_grid --> a_lock
  a_r --> a_lock
  h_pre --> a_lock
  a_grid --> a_open
  a_r --> a_open
  a_id --> a_open
  h_ties --> a_open
  h_front --> a_open
  h_unify --> a_open
  a_r --> a_sat
  a_id --> a_sat
  h_front --> a_sat
  a_lock --> a_l1
  a_open --> a_l1
  a_sat --> a_l1
  h_l1 --> a_l1
  a_l1 --> a_l2
  a_l2 --> a_l3
  h_inter --> a_l3
  a_grid --> a_g_grid
  a_lock --> a_g_grid
  a_l1 --> a_g_grid
  a_l1 --> a_g_named
  a_l1 --> a_g_survey
  a_l1 --> a_g_comm
  a_l1 --> a_g_house
  a_planner --> a_g_der
  a_g_grid --> a_vocab
  a_g_named --> a_vocab
  a_g_survey --> a_vocab
  a_g_comm --> a_vocab
  a_g_house --> a_vocab
  a_g_der --> a_vocab
  h_auth --> a_vocab
  h_unify --> a_vocab
  a_vocab --> a_field
  h_cont --> a_field
  h_unify --> a_field
  a_field --> a_nonrat
  a_floor --> a_goal
  a_score --> a_goal
  a_notsat --> a_goal
  h_lim --> a_goal
  h_beyond --> a_goal
  classDef sP fill:#d7f0e6,stroke:#14795a,color:#14171d;
  classDef sC fill:#d6eef4,stroke:#0b7a96,color:#14171d;
  classDef sL fill:#dfe7f7,stroke:#3a63c4,color:#14171d;
  classDef sM fill:#f7ead2,stroke:#a5670a,color:#14171d;
  classDef sD fill:#e6e8ec,stroke:#6a7280,color:#14171d;
  classDef sW fill:#eadcf5,stroke:#8548b5,color:#14171d;
  classDef sJ fill:#f5dce9,stroke:#b3326f,color:#14171d;
  classDef sH fill:#fbe0dd,stroke:#c23b2e,color:#14171d,stroke-dasharray: 5 3;
```

### Nodes (in dependency order)

#### `a_prob` — s(n): least square side holding n unit squares
**Definition / convention** · definition  

Unit squares may rotate freely and may touch but not overlap. s(n) is the smallest side of a containing square. The benchmark keeps the best known side L(n) for n = 1..1000 as a table of poses.

- *Source / evidence:* doc 128 §1
- *Supports:* `a_K`, `a_area`, `a_mono`, `a_score`

#### `h_unify` — No rational rule (K, r, D) → construction
**Hole** · law  

The families (grid, 45° strips, survey, community, search) are separate recipes. Nothing in the repo derives which recipe applies at which n, or predicts the base slack δ*(D) of a column. This is the gap your question points at.

- *Possible route:* Cross-tabulate each row's recipe against (K, r, D) and its field class; look for a rule the table already obeys but nobody has written down.
- *Supports:* `a_field`, `a_open`, `a_vocab`

#### `h_l1` — Law 1 untested beyond n ≤ 1000
**Hole** · law  

Law 1 is measured on the 1000 table rows. No proof, no search for a counter-example in the public records or the extended table.

- *Possible route:* Run the tilt test on every public record and extended-table row; look for a tie containing a tilt or a beat with none.
- *Supports:* `a_l1`

#### `h_ties` — 293 open ties
**Hole** · value  

Neither beaten nor proved optimal. Any one could be a true optimum. They are the main open question inside the table.

- *Possible route:* Family-level proof (as for r = 5) or a single beat. A tie-only list by (K, r) would show which families are closest.
- *Supports:* `a_open`

#### `h_front` — Why the frontier sits where it does (j* ≈ 0.75K)
**Hole** · law  

Doc 128 gives a frontier position m*(K) and j* ≈ 0.75K. I found no derivation of it.

- *Possible route:* Fit the table's first-beat position against K; test whether it is a function of r/K or of D.
- *Supports:* `a_open`, `a_sat`

#### `h_bases` — No base for D ≥ 38 up to k = 31
**Hole** · value  

The cascade has nothing to inherit in these 23 columns. D = 38 first exists at k = 19, where r = 1, then r = 3 at k = 20 (inside Grid Lock). r = 5 at k = 21 is the first with room to beat.

- *Possible route:* Targeted search at k ≥ 21 for D = 38..60 with r ≥ 5.

#### `h_lim` — No closed form for the limit δ*(D)
**Hole** · law  

The table gives upper bounds on each column's limit and they are still moving. A formula or proof for δ*(D) would turn the sawtooth from a measured staircase into a law.

- *Possible route:* Study how the 37 column records change with k; look for a pattern in the differences.
- *Supports:* `a_goal`, `a_notsat`

#### `h_inter` — Interleaved multi-domain and off-grid blocks not enumerated
**Hole** · law  

Doc 128 records that interleaved multi-domain lattices, two-seam lattices and off-grid block sizes are not covered by the negative searches.

- *Source / evidence:* doc 128 §3.3
- *Supports:* `a_l3`

#### `h_cont` — Are the 424 'continuous' rows really non-algebraic?
**Hole** · value  

No algebraic word was found. They may be algebraic of high degree (n = 39 is degree 5) or the pose may never have been lifted.

- *Source / evidence:* doc 49; doc 65
- *Possible route:* Lift the poses to exact contact equations and compute the degree; doc 65 started this.
- *Supports:* `a_field`

#### `h_auth` — No authorship tag: provenance is not human vs algorithm
**Hole** · value  

A src label says where a row came from (a survey SVG, a public record, a search run). It does not say whether a person or a program found the pattern. Your human/algorithm contrast needs that tag.

- *Possible route:* Tag each row by hand: person-drawn, program-found, program-refined-from-a-person's-design.
- *Supports:* `a_vocab`

#### `h_eff` — 'Efficiency score' not defined
**Hole** · value  

You found 'the efficiency score and the sawtooth perspective'. The efficiency score is not defined in the repo or in this session, and I will not guess it.

- *Possible route:* You: one line giving the definition.
- *Supports:* `a_D`, `a_score`

#### `h_conv` — Two K's: ⌈√n⌉ (repo) vs ⌊√n⌋ (sawtooth)
**Hole** · definition  

Doc 128 uses K = ⌈√n⌉ with r = K² − n. Your sawtooth n = K² + D uses the floor. Doc 09 calls D 'r'. One agreed notation is needed before a report.

- *Source / evidence:* doc 128; doc 09
- *Possible route:* Agree names: K = ⌈√n⌉, k = ⌊√n⌋, r = K² − n, D = n − k² (used on this page).
- *Supports:* `a_D`, `a_r`

#### `h_pre` — arXiv 2609.37410 not checked
**Hole** · law  

The floor and parts of the Grid Lock regime lean on this preprint (it also reports a gap in an older proof). I quoted it from the repo notes without reading it.

- *Possible route:* Read it; re-run floor.py with and without it.
- *Supports:* `a_floor`, `a_lock`

#### `h_beyond` — n > 1000: extended table not fully verified
**Hole** · value  

extended_table_5000.json holds 4,000 rows with 805 beats from 33 seeds via closure. An older note in doc 09 says 772 non-grid rows had no stored state. Your 22.000001 aim covers n above 1000.

- *Source / evidence:* doc 09; doc 121
- *Possible route:* Re-derive states and run the certify pipeline over the extended rows.
- *Supports:* `a_goal`

#### `a_score` — Score = Σ (L(n)/√n − 1), n ≤ 1000
**Definition / convention** · value  

Lower is better. Grid ceiling (L = ⌈√n⌉ everywhere) is 28.937670. Table: 22.208484395 (555 beats, 445 ties). With our 32 rows: 22.206110528.

- *Source / evidence:* doc 128; loop README
- *Rests on:* `a_prob`, `h_eff`
- *Supports:* `a_goal`

#### `a_K` — K = ⌈√n⌉ and k = ⌊√n⌋
**Definition / convention** · definition  

The two integers around √n. K is the next square root up, k the previous one. For a perfect square K = k.

- *Source / evidence:* doc 128 notation
- *Rests on:* `a_prob`
- *Supports:* `a_D`, `a_floor`, `a_grid`, `a_r`

#### `a_mono` — Removal:  s(n) ≤ s(n+1)
**Proven** · law  

Delete one square from an optimal packing of n+1 squares. So a good packing of n+1 squares also bounds every smaller n.

- *Source / evidence:* trivial
- *Rests on:* `a_prob`
- *Supports:* `a_planner`

#### `a_area` — Area bound  s(n) ≥ √n
**Proven** · law  

n unit squares have area n, so the container has side at least √n.

- *Source / evidence:* trivial
- *Rests on:* `a_prob`
- *Supports:* `a_floor`

#### `a_r` — r = K² − n  (deficit below the next square)
**Definition / convention** · definition  

r = 0 at squares and reaches 62 for n ≤ 1000. This is the repo's coordinate; its regimes (Grid Lock, Open Frontier, Saturated) are drawn on r.

- *Source / evidence:* doc 128 §2
- *Rests on:* `a_K`, `h_conv`
- *Supports:* `a_id`, `a_lock`, `a_open`, `a_sat`

#### `a_D` — Sawtooth  n = k² + D,  D = n − k²
**Definition / convention** · definition  

Your n = K² + D, written here with k = ⌊√n⌋. D counts the squares above the previous square number: 1..2k for non-square n. As n rises D climbs 1 → 2k, then resets at (k+1)². That is the sawtooth. In the repo's doc 09 this D is called 'r'.

- *Source / evidence:* doc 09; your message
- *Rests on:* `a_K`, `h_eff`, `h_conv`
- *Supports:* `a_cols`, `a_id`, `a_lstrip`

#### `a_grid` — Grid bound  s(n) ≤ K
**Proven** · law  

Lay unit squares in a K × K grid. This is the baseline every row is compared with; summed over n ≤ 1000 it gives the ceiling 28.937670.

- *Source / evidence:* trivial
- *Rests on:* `a_K`
- *Supports:* `a_g_grid`, `a_lock`, `a_open`

#### `a_floor` — Proven floor: Σ ≥ 2.6642 for n ≤ 1000
**Literature, not re-checked** · value  

floor.py sums a per-row lower bound ½ + √(n − ⌊√n⌋ + ¼) taken from arXiv 2609.37410, a 2026 preprint I have not checked. The true minimum total lies somewhere between about 2.66 and the best packings known (22.206 here). The floor keeps rising for n > 1000, so no single total fits all n.

- *Source / evidence:* loop/src/floor.py; README
- *Rests on:* `a_area`, `a_K`, `h_pre`
- *Supports:* `a_goal`
- *See also (other picture):* `b_floor`

#### `a_id` — D + r = 2k + 1
**Proven** · law  

For non-square n, K = k+1, so D + r = (n − k²) + ((k+1)² − n) = 2k+1. Checked on all 969 non-square rows: 0 violations. It joins the two coordinate systems: small r means large D.

- *Source / evidence:* computed today
- *Rests on:* `a_r`, `a_D`
- *Supports:* `a_open`, `a_sat`

#### `a_lstrip` — L-strip step: side k+δ → k+1+δ adds 2k+1 cells
**Proven** · law  

A width-1 L-shaped strip along two sides of a (k+δ)-square has arms of length k+1+δ and k+δ. For δ < 1 it holds (k+1) + k = 2k+1 unit squares. n grows by 2k+1, the side by 1, and D stays the same.

- *Source / evidence:* doc 09; derived here
- *Rests on:* `a_D`
- *Supports:* `a_casc`
- *See also (other picture):* `b_chain`

#### `a_lock` — Grid Lock r ≤ 4: 149 rows, 148 ties
**Literature, not re-checked** · law  

Proved ties: r = 1, 2 Nagamochi (run log); r = 3 Daniel 2026 (Lean, k ≥ 6); r = 4 reported Lean-conditional (Hosono). The single beat is n = 5 (r = 4, side 2 + ½√2), the smallest row where a tilt pays. Attributions are as the repo records them.

- *Source / evidence:* doc 128 §2; run log 04
- *Rests on:* `a_grid`, `a_r`, `h_pre`
- *Supports:* `a_g_grid`, `a_l1`

#### `a_casc` — Cascade theorem: one (D, k₀, δ<1) ⇒ every k ≥ k₀
**Proven** · law  

If k₀² + D fits in a square of side k₀ + δ with δ < 1, then k² + D fits in k + δ for all k ≥ k₀ (repeat the L-strip step). The invariant of a residue family is the pair (D, δ).

- *Source / evidence:* doc 09 'ideal cascade'
- *Rests on:* `a_lstrip`
- *Supports:* `a_noninc`, `a_planner`
- *See also (other picture):* `b_chain`

#### `a_open` — Open Frontier r = 5..26: 509 rows, 212 beats, 297 ties
**Measured** · value  

Four of the ties are catalogue-proved (the r = 5 family: n = 44, 59, 76, 95), so 293 ties are open. Beat counts by r: 0/30 at r = 1, 1/29 at r = 4, 5/26 at r = 10, 10/23 at r = 16, 14/21 at r = 20, 19/19 at r = 26. The beat rate climbs steadily; nothing in the table says why it climbs at that pace.

- *Source / evidence:* doc 128 §2; counted today
- *Rests on:* `a_grid`, `a_r`, `a_id`, `h_ties`, `h_front`, `h_unify`
- *Supports:* `a_l1`

#### `a_sat` — Saturated r ≥ 27: 342 rows, all beaten
**Measured** · value  

Up to r = 62. Every row in this band has a packing below K. Within the table only; no argument for larger k.

- *Source / evidence:* counted today
- *Rests on:* `a_r`, `a_id`, `h_front`
- *Supports:* `a_l1`

#### `a_noninc` — Excess δ(D,k) = s(k²+D) − k never rises with k
**Proven** · law  

Apply the L-strip step to an optimal packing: s((k+1)² + D) ≤ s(k² + D) + 1. So for fixed D the excess over k can only stay or fall as k grows.

- *Source / evidence:* follows from the cascade
- *Rests on:* `a_casc`
- *Supports:* `a_planner`, `a_tabnon`

#### `a_l1` — Law 1  Multi-Class Necessity
**Measured** · law  

Tie ⇒ no tilted cell; beat ⇒ at least one tilted cell. Checked today on the stored poses: 445/445 ties are axes-only and 555/555 beats contain a tilted cell (angle mod π/2, tolerance 1e-6). A measurement, not a theorem; the number of angle classes depends on the tolerance.

- *Source / evidence:* doc 128 §3; counted today
- *Rests on:* `a_lock`, `a_open`, `a_sat`, `h_l1`
- *Supports:* `a_g_comm`, `a_g_grid`, `a_g_house`, `a_g_named`, `a_g_survey`, `a_l2`

#### `a_planner` — Cascade Family Planner
**Proven** · law  

Combines removal closure s(n) ≤ s(n+1), the suffix minimum f(n) = min over N ≥ n of L(N), and the (D, δ) invariant: L(n) ≤ k + running-minimum δ over smaller k. It generates upper bounds only (a 'floor generator'); it cannot prove a row is optimal. Earlier in this project it was applied to every row and matched the chain values (969 of 969); I have not recounted that today.

- *Source / evidence:* doc 09; loop compose / closure
- *Rests on:* `a_mono`, `a_casc`, `a_noninc`
- *Supports:* `a_cols`, `a_g_der`
- *See also (other picture):* `b_closure`

#### `a_l2` — Law 2  Flip-graph barrier
**Measured** · law  

A fixed-angle LP cannot reach a target in another contact branch. The flip graph is not a polytope and has 4 separating axes per pair, so branches must be crossed by a move that changes angles. Structural statement from doc 128 §3.2 backed by search; no proof.

- *Source / evidence:* doc 128 §3.2
- *Rests on:* `a_l1`
- *Supports:* `a_l3`

#### `a_g_grid` — Grid family: 445 ties, axes only
**Proven** · value  

445 rows at L = K (plus at most 2e-9 clearance). An upper bound by construction. 152 of them are proved optimal (148 in Grid Lock + 4 in the r = 5 family); 293 are open.

- *Source / evidence:* doc 128 §2
- *Rests on:* `a_grid`, `a_lock`, `a_l1`
- *Supports:* `a_vocab`

#### `a_g_named` — Named constructions (Göbel 45° strips, de Winter): 55 rows
**Exactly certified** · certificate  

gobel2, gobelS, gobel3 and one de Winter row; 12.1% of the total gain. The Göbel sides sit in Q(√2). On the stored poses only 18 of the 55 use nothing but 0° and 45°; the other 37 contain further angles. I have not traced why.

- *Source / evidence:* table.json src labels
- *Rests on:* `a_l1`
- *Supports:* `a_vocab`

#### `a_g_survey` — Survey records (Friedman SVGs: exact, aux): 78 rows
**Measured** · value  

The largest single source: 29.9% of the total gain. Records from a public survey. Certificate status varies by row and is not tabulated here. 43 rows use only 0° and 45°.

- *Source / evidence:* table.json src labels
- *Rests on:* `a_l1`
- *Supports:* `a_vocab`

#### `a_g_comm` — Community and search records: 268 rows
**Measured** · value  

mishapolk 207, run18-frontier 51, busyaprime 10; 28.7% of the gain. mishapolk rows carry exact rational sides; 133 have full exact geometry replayed in Fraction with 0 failures and 84 are side-only (run-37 census, doc 05; not recounted). run18-frontier rows are float-only 12-digit states. Only 8 of these 268 rows are 0°/45°-only.

- *Source / evidence:* doc 05 §2; table.json
- *Rests on:* `a_l1`
- *Supports:* `a_vocab`

#### `a_g_house` — house163 rows: 30
**Measured** · value  

A provenance label only (house163:nNNN); 6.0% of the gain. All 30 contain angles other than 0° and 45°. I did not trace the origin of this label.

- *Source / evidence:* table.json
- *Rests on:* `a_l1`
- *Supports:* `a_vocab`

#### `a_cols` — 60 D-columns cover n ≤ 1000
**Measured** · value  

D = 1..60 all occur for non-square n ≤ 1000. In the table 37 columns contain at least one beat; 23 columns (D = 38..60) contain none up to k = 31. There are 349 distinct δ values among the beats (rounded to 1e-6).

- *Source / evidence:* counted today from table.json
- *Rests on:* `a_D`, `a_planner`
- *Supports:* `a_tabnon`

#### `a_l3` — Law 3  Strip footprint c + s ≥ 1
**Measured** · law  

Negative searches, scoped to named families: 12.3M + 0.39M constructions and 1.3M composite candidates found no violation. It rules nothing out outside those families.

- *Source / evidence:* doc 128 §3.3
- *Rests on:* `a_l2`, `h_inter`

#### `a_g_der` — Derived rows (chain3, closure, removal): 124
**Exactly certified** · certificate  

Exactness is inherited from a parent: chain3 rows are L(parent) + an integer; closure and removal rows are envelope minima. 23.3% of the gain. They add no new geometry; they spread a few parents over many n.

- *Source / evidence:* doc 05 §2
- *Rests on:* `a_planner`
- *Supports:* `a_vocab`

#### `a_tabnon` — Table obeys the law: 909 pairs, 9 tiny rises
**Measured** · decision  

Pairs of consecutive k at fixed D: 909. 456 fall strictly. 9 rise, by at most 1.5e-08. That is above the 2e-9 finalize clearance but far below any geometry (1e-5 is the smallest beat gain). I read them as pose-rounding noise; an exact audit of those 9 pairs would settle it.

- *Source / evidence:* counted today
- *Rests on:* `a_noninc`, `a_cols`
- *Supports:* `a_notsat`

#### `a_vocab` — Angle vocabulary: 445 axes-only · 98 {0°,45°} · 457 other
**Measured** · value  

Counted today on stored poses. Share of the total gain: 0% / 35.3% / 64.7%. Rows using only the angles a person can name and draw carry about a third of the improvement; the rest contain at least one further angle.

- *Source / evidence:* counted today; see 'Human vs algorithm'
- *Rests on:* `a_g_grid`, `a_g_named`, `a_g_survey`, `a_g_comm`, `a_g_house`, `a_g_der`, `h_auth`, `h_unify`
- *Supports:* `a_field`

#### `a_notsat` — Cascade is not saturated: 451 of 555 beats improve on k−1
**Measured** · value  

Of 555 beats, 104 inherit δ from the row one k lower and 451 are strictly better (this includes 37 first beats). New records still arrive at every k: 1 at k = 2, 31 at k = 31. 33 of 60 columns changed at the last or second-last k (partly the cut-off at n = 1000). The staircase δ(D,k) shows no limit yet.

- *Source / evidence:* counted today
- *Rests on:* `a_tabnon`, `h_lim`
- *Supports:* `a_goal`

#### `a_field` — Field census: 447 grid · 100 pose · 26 side-field · 4 rational-t · 424 continuous
**Measured** · value  

From doc 49. 'Continuous' means the side lies in no square-free field of degree ≤ 21 at small height. It records the absence of an algebraic word, not a proof that none exists.

- *Source / evidence:* doc 49 §3b
- *Rests on:* `a_vocab`, `h_cont`, `h_unify`
- *Supports:* `a_nonrat`

#### `a_nonrat` — Optima need not be rational: n = 5, n = 39
**Literature, not re-checked** · law  

n = 5 has side 2 + ½√2 (proved optimal). n = 39 is Schadt's 2026 S5 pose, side 6.81072208306864, a degree-5 Galois number. So 'exact certification needs rational sin and cos' (study §8.3) holds for certification, not for the best packings themselves.

- *Source / evidence:* doc 128; doc 113
- *Rests on:* `a_field`

#### `a_goal` — Aim: total ≈ 22.000001 (yours, 'I think' optimum)
**Labelled conjecture** · value  

Labelled conjecture. No derivation of 22.000001 exists in the repo or in this session. Proven floor 2.664, table 22.208484395, ours 22.206110528. The what-if run (uniform tightening of every patch) would reach 22.0 at about δ ≈ 0.007; that is a model, not a packing.

- *Source / evidence:* your message; loop README
- *Rests on:* `a_floor`, `a_score`, `a_notsat`, `h_lim`, `h_beyond`
- *See also (other picture):* `b_sens`

## 2 · The computation

**What the picture says.** Your CSV and the repo feed PackBody, a float search. Exactness enters afterwards through the certify pipeline, the guards and the plugin. The loop composes rectangle patches into chains, finds the keystone patches, tightens them and re-certifies. It produced 32 certified rows. The engine builds only upper bounds; the only lower bound is `floor.py`, which depends on a preprint.

```mermaid
flowchart LR
  b_csv["D · loose_polish_candidates_001.csv (your upload)"]:::sD
  b_repo["D · Repo squares_in_squares @ 35f8e74"]:::sD
  b_fmt["D · submission.csv: id, n, square_id, x, y, angle"]:::sD
  b_score["C · sqscore with exact enclosure"]:::sC
  b_clear["D · Finalize clearance: scale 1 + 2e-9, round to 12 digits"]:::sD
  b_table["M · table.json: 1000 rows, L + pose + src"]:::sM
  b_prov["M · Provenance labels (14 sources)"]:::sM
  b_engine["M · PackBody: C++ energy, L-BFGS, basin hopping, SLP squeeze"]:::sM
  b_model["D · Contact model (doc 132)"]:::sD
  b_cert["C · Exact certify in Fraction"]:::sC
  b_interval["C · interval_verifier: enclosures for decimal angles"]:::sC
  b_pipe["C · construct → snap → bracket → polish → decide"]:::sC
  b_guard["D · Guards: record_guard · glm_wheels · cert_tally · provenance_repair · synthesis_census"]:::sD
  b_plugin["D · packbody_plugin.py: stage / promote --write"]:::sD
  b_gadget["D · Patch (w, h, d, f)"]:::sD
  b_chain["P · Chain: s(K² + Σd) ≤ K + max f"]:::sP
  b_closure["P · Closure: suffix minimum + removal"]:::sP
  b_lib["M · Patch library (data/gadgets.jsonl)"]:::sM
  b_rect["M · Rectangle optimiser: squeeze LP + basin hopping"]:::sM
  b_key["M · Keystones: 353 limiting patches"]:::sM
  b_patch["C · 9×15+3 patch: f 0.612885 → 0.608713"]:::sC
  b_sens["W · What-if: every patch tighter by δ"]:::sW
  b_neg["M · Negatives: no gain"]:::sM
  b_loop["M · The loop (spiral.py)"]:::sM
  b_result["C · 22.208484395 → 22.206110528 (32 rows)"]:::sC
  b_floor["L · floor.py: Σ ≥ 2.6642"]:::sL
  b_repro["D · Reproduction package"]:::sD
  b_ext["M · Beyond 1000: extended_table_5000.json"]:::sM
  hb_vocab["H · No search emits poses in the exact vocabulary"]:::sH
  hb_float["H · 51 float-only rows (run18-frontier)"]:::sH
  hb_side["H · 84 side-only rows (mishapolk)"]:::sH
  hb_ledger["H · 8 of our 32 rows need import records"]:::sH
  hb_proc["H · Rows store materialised poses, not the process that made them"]:::sH
  hb_lower["H · The engine only produces upper bounds"]:::sH
  hb_ext["H · Rows above 1000 not verified"]:::sH
  hb_label["H · Results not yet labelled in the study's vocabulary"]:::sH
  b_repo --> b_fmt
  b_fmt --> b_score
  b_fmt --> b_clear
  b_fmt --> b_table
  b_score --> b_table
  hb_proc --> b_table
  b_table --> b_prov
  hb_float --> b_prov
  hb_side --> b_prov
  b_csv --> b_engine
  b_engine --> b_model
  b_engine --> b_cert
  b_table --> b_interval
  b_cert --> b_pipe
  b_interval --> b_pipe
  hb_vocab --> b_pipe
  b_prov --> b_guard
  b_pipe --> b_guard
  b_cert --> b_plugin
  b_guard --> b_plugin
  hb_ledger --> b_plugin
  b_engine --> b_gadget
  b_gadget --> b_chain
  b_chain --> b_closure
  b_table --> b_closure
  b_gadget --> b_lib
  b_table --> b_lib
  b_engine --> b_rect
  b_lib --> b_rect
  b_chain --> b_key
  b_lib --> b_key
  b_rect --> b_patch
  b_key --> b_patch
  b_key --> b_sens
  b_rect --> b_neg
  b_lib --> b_neg
  hb_label --> b_neg
  b_key --> b_loop
  b_rect --> b_loop
  b_cert --> b_loop
  b_closure --> b_loop
  b_patch --> b_result
  b_closure --> b_result
  b_cert --> b_result
  b_loop --> b_result
  hb_label --> b_result
  b_score --> b_floor
  hb_lower --> b_floor
  b_result --> b_repro
  b_closure --> b_ext
  hb_ext --> b_ext
  classDef sP fill:#d7f0e6,stroke:#14795a,color:#14171d;
  classDef sC fill:#d6eef4,stroke:#0b7a96,color:#14171d;
  classDef sL fill:#dfe7f7,stroke:#3a63c4,color:#14171d;
  classDef sM fill:#f7ead2,stroke:#a5670a,color:#14171d;
  classDef sD fill:#e6e8ec,stroke:#6a7280,color:#14171d;
  classDef sW fill:#eadcf5,stroke:#8548b5,color:#14171d;
  classDef sJ fill:#f5dce9,stroke:#b3326f,color:#14171d;
  classDef sH fill:#fbe0dd,stroke:#c23b2e,color:#14171d,stroke-dasharray: 5 3;
```

### Nodes (in dependency order)

#### `b_csv` — loose_polish_candidates_001.csv (your upload)
**Definition / convention** · definition  

The starting table of candidate packings; the seed of PackBody.

- *Source / evidence:* first session
- *Supports:* `b_engine`

#### `b_repo` — Repo squares_in_squares @ 35f8e74
**Definition / convention** · definition  

table.json (L, pose state, src per row), submission.csv, docs 01 to 163, scripts/. Our work only reads from it.

- *Source / evidence:* GitHub DigitalEuan/GLM
- *Supports:* `b_fmt`

#### `hb_vocab` — No search emits poses in the exact vocabulary
**Hole** · process  

As of doc 118: the audit (exact_words) and the judge (interval_verifier) exist, but nothing searches in that vocabulary. Search is float; certification comes afterwards.

- *Source / evidence:* doc 118 §0
- *Possible route:* A search that moves along a word (t = p/q, Q(√2) poses) instead of free floats.
- *Supports:* `b_pipe`

#### `hb_float` — 51 float-only rows (run18-frontier)
**Hole** · certificate  

12-digit states with no exact material anywhere.

- *Source / evidence:* table.json
- *Supports:* `b_prov`

#### `hb_side` — 84 side-only rows (mishapolk)
**Hole** · certificate  

Exact rational side, but the geometry is only finalize-float (run-37 census; not recounted).

- *Source / evidence:* doc 05 §2
- *Supports:* `b_prov`

#### `hb_ledger` — 8 of our 32 rows need import records
**Hole** · process  

n = 333, 372, 409, 410, 450, 453, 456, 491 replace rows that hold frozen-angle certificates; cert_tally asks for an import record. record_guard also lists documents that quote the old total.

- *Source / evidence:* loop README
- *Possible route:* Register the 8 rows the repo's usual way, or leave them out (24 rows remain valid).
- *Supports:* `b_plugin`

#### `hb_proc` — Rows store materialised poses, not the process that made them
**Hole** · process  

The study's round-trip identity (D9: process vs materialised value) is not tested. Only rows in an exact family have a generating word; for the 424 continuous rows the table holds the value but no construction.

- *Source / evidence:* study §D9
- *Possible route:* Store a generating word beside every row that has one; mark the rest 'no word'.
- *Supports:* `b_table`

#### `hb_lower` — The engine only produces upper bounds
**Hole** · law  

No lower-bound or optimality component exists besides floor.py, which depends on a preprint.

- *Possible route:* Read the preprint; consider certificate-style lower bounds for single rows (e.g. n = 5, 10).
- *Supports:* `b_floor`

#### `hb_ext` — Rows above 1000 not verified
**Hole** · certificate  

See the system DAG: the extended table has not been through the certify pipeline.

- *Source / evidence:* doc 09
- *Supports:* `b_ext`

#### `hb_label` — Results not yet labelled in the study's vocabulary
**Hole** · decision  

no_effect / precision_effect / semantic_instability / exact_structure_candidate / inconclusive have not been applied to our results or to the negatives. 'Inconclusive' would be honest for several of them.

- *Source / evidence:* study §pre-registered labels
- *Possible route:* Assign each result and negative one label with the criterion that decides it.
- *Supports:* `b_neg`, `b_result`

#### `b_fmt` — submission.csv: id, n, square_id, x, y, angle
**Definition / convention** · definition  

500,500 cell rows over 1000 packings. Angles in radians, 12 decimals.

- *Source / evidence:* repo
- *Rests on:* `b_repo`
- *Supports:* `b_clear`, `b_score`, `b_table`

#### `b_engine` — PackBody: C++ energy, L-BFGS, basin hopping, SLP squeeze
**Measured** · process  

Built from your CSV in the first session. A float search that finds poses; it proves nothing by itself.

- *Source / evidence:* packbody_plugin.py
- *Rests on:* `b_csv`
- *Supports:* `b_cert`, `b_gadget`, `b_model`, `b_rect`

#### `b_score` — sqscore with exact enclosure
**Exactly certified** · certificate  

The score from stored L is enclosed with isqrt bounds to width below 1e-24. L is the only float in the chain.

- *Source / evidence:* doc 118 §1
- *Rests on:* `b_fmt`
- *Supports:* `b_floor`, `b_table`
- *See also (other picture):* `a_score`

#### `b_clear` — Finalize clearance: scale 1 + 2e-9, round to 12 digits
**Definition / convention** · definition  

Tie rows sit at K + (0 … 1.9e-9). Doc 118 measured that this adds 5.34e-8 to the quoted score: the eighth decimal belongs to the guard, not the packing.

- *Source / evidence:* doc 118 §0
- *Rests on:* `b_fmt`

#### `b_model` — Contact model (doc 132)
**Definition / convention** · definition  

Written model of the engine's contact structure.

- *Source / evidence:* 132-PACKBODY-CONTACT-MODEL.md
- *Rests on:* `b_engine`

#### `b_cert` — Exact certify in Fraction
**Exactly certified** · certificate  

A rational spinor t = tan(θ/2) = p/q gives cos and sin exactly. Pairwise separating-axis tests on edge normals and the container fit are decided in Fraction; 45° poses use Q(√2). Output: galois-certificate/1 files.

- *Source / evidence:* doc 02; doc 128 §4
- *Rests on:* `b_engine`
- *Supports:* `b_loop`, `b_pipe`, `b_plugin`, `b_result`

#### `b_gadget` — Patch (w, h, d, f)
**Definition / convention** · definition  

w·h + d unit squares inside a (w+f) × (h+f) rectangle.

- *Source / evidence:* loop README
- *Rests on:* `b_engine`
- *Supports:* `b_chain`, `b_lib`

#### `b_table` — table.json: 1000 rows, L + pose + src
**Measured** · value  

555 beats and 445 ties (counted today). `state` holds materialised 12-digit poses; `state_digest` guards integrity.

- *Source / evidence:* table.json
- *Rests on:* `b_fmt`, `b_score`, `hb_proc`
- *Supports:* `b_closure`, `b_interval`, `b_lib`, `b_prov`

#### `b_chain` — Chain: s(K² + Σd) ≤ K + max f
**Proven** · law  

Patches placed corner to corner across a K × K grid, widths and heights each fitting into K. Follows Chris Deotte's multi-gadget fault-line idea (seen via tiagocabo/kaggle-squares-in-squares); independent implementation. Relies on the same idea as the L-strip step.

- *Source / evidence:* loop/src/compose.py
- *Rests on:* `b_gadget`
- *Supports:* `b_closure`, `b_key`
- *See also (other picture):* `a_lstrip`, `a_casc`

#### `b_floor` — floor.py: Σ ≥ 2.6642
**Literature, not re-checked** · value  

Per-row bound summed over n ≤ 1000; relies on arXiv 2609.37410.

- *Source / evidence:* loop/src/floor.py
- *Rests on:* `b_score`, `hb_lower`
- *See also (other picture):* `a_floor`

#### `b_prov` — Provenance labels (14 sources)
**Measured** · value  

grid 445 · mishapolk 207 · chain3 88 · exact 76 · run18-frontier 51 · gobel 54 · house163 30 · closure 18 · removal 18 · busyaprime 10 · aux 2 · dewinter 1.

- *Source / evidence:* counted today
- *Rests on:* `b_table`, `hb_float`, `hb_side`
- *Supports:* `b_guard`
- *See also (other picture):* `a_vocab`

#### `b_interval` — interval_verifier: enclosures for decimal angles
**Exactly certified** · certificate  

Rational enclosures of cos, sin and |sin 2θ| for the delivered decimal angles (EPS 1e-45). 0 ambiguous of 1000 rows in the last full run.

- *Source / evidence:* doc 72 §5; doc 118
- *Rests on:* `b_table`
- *Supports:* `b_pipe`

#### `b_closure` — Closure: suffix minimum + removal
**Proven** · process  

Applies s(n) ≤ s(n+1) across rows and takes the running minimum. The Cascade Family Planner as code.

- *Source / evidence:* loop/src/loop.py
- *Rests on:* `b_chain`, `b_table`
- *Supports:* `b_ext`, `b_loop`, `b_result`
- *See also (other picture):* `a_planner`

#### `b_lib` — Patch library (data/gadgets.jsonl)
**Measured** · value  

Rectangles found by optimising patches cut from your table and from scratch.

- *Source / evidence:* loop/data
- *Rests on:* `b_gadget`, `b_table`
- *Supports:* `b_key`, `b_neg`, `b_rect`

#### `b_pipe` — construct → snap → bracket → polish → decide
**Exactly certified** · process  

Each stage removes freedom and the last is a sign test, so a promoted pose carries a proof. Limits: snapping with q ≤ 32 moves angles by about 1e-3 rad, and a fixed-angle LP cannot reach another contact branch.

- *Source / evidence:* doc 128 §4
- *Rests on:* `b_cert`, `b_interval`, `hb_vocab`
- *Supports:* `b_guard`
- *See also (other picture):* `a_l2`

#### `b_rect` — Rectangle optimiser: squeeze LP + basin hopping
**Measured** · process  

C++ core (rectcore). Heavy rectangles are mostly tight; most turns return nothing.

- *Source / evidence:* loop/src/rect.py
- *Rests on:* `b_engine`, `b_lib`
- *Supports:* `b_loop`, `b_neg`, `b_patch`

#### `b_key` — Keystones: 353 limiting patches
**Measured** · value  

The top 45 carry 44% of the weight. Heaviest: s(5)'s patch (proven optimal) and the one behind s(65) (Göbel).

- *Source / evidence:* loop/src/keystones.py
- *Rests on:* `b_chain`, `b_lib`
- *Supports:* `b_loop`, `b_patch`, `b_sens`

#### `b_ext` — Beyond 1000: extended_table_5000.json
**Measured** · value  

4,000 rows above n = 1000, 805 beats from 33 seeds via closure; lattice-exact rows (4,794 built).

- *Source / evidence:* doc 121; doc 09
- *Rests on:* `b_closure`, `hb_ext`
- *See also (other picture):* `h_beyond`

#### `b_guard` — Guards: record_guard · glm_wheels · cert_tally · provenance_repair · synthesis_census
**Definition / convention** · process  

Repo tools that re-judge a candidate before it counts.

- *Source / evidence:* repo scripts
- *Rests on:* `b_prov`, `b_pipe`
- *Supports:* `b_plugin`

#### `b_patch` — 9×15+3 patch: f 0.612885 → 0.608713
**Exactly certified** · certificate  

A large tilted block inside a frame of upright squares that had not been fully settled. The one real structural gain.

- *Source / evidence:* loop out
- *Rests on:* `b_rect`, `b_key`
- *Supports:* `b_result`

#### `b_sens` — What-if: every patch tighter by δ
**What-if model** · value  

δ = 0.001 → 22.1765, 0.005 → 22.0546, 0.01 → 21.902; about 30 score points per unit δ. Not real packings.

- *Source / evidence:* loop sensitivity run
- *Rests on:* `b_key`
- *See also (other picture):* `a_goal`

#### `b_neg` — Negatives: no gain
**Measured** · value  

Parametric tilted rows (1,428 valid rectangles, none useful); corner removal for flush joins; public records as donors; whole-row squeeze (1e-12 to 8e-8); lattice and family generators.

- *Source / evidence:* loop README
- *Rests on:* `b_rect`, `b_lib`, `hb_label`
- *See also (other picture):* `a_l3`

#### `b_loop` — The loop (spiral.py)
**Measured** · process  

Chain → certify → keystones → tighten → repeat. One turn is 15–20 minutes on 2 cores; many turns are empty.

- *Source / evidence:* loop/src/spiral.py
- *Rests on:* `b_key`, `b_rect`, `b_cert`, `b_closure`
- *Supports:* `b_result`

#### `b_plugin` — packbody_plugin.py: stage / promote --write
**Definition / convention** · process  

Re-judges every candidate row with the repo's own tools, keeps a backup, then writes submission.csv and table.json.

- *Source / evidence:* first delivery
- *Rests on:* `b_cert`, `b_guard`, `hb_ledger`

#### `b_result` — 22.208484395 → 22.206110528 (32 rows)
**Exactly certified** · certificate  

All 32 rows certified exactly. The 24 rows that need no ledger change give 22.206876532.

- *Source / evidence:* loop README
- *Rests on:* `b_patch`, `b_closure`, `b_cert`, `b_loop`, `hb_label`
- *Supports:* `b_repro`
- *See also (other picture):* `a_score`

#### `b_repro` — Reproduction package
**Definition / convention** · process  

sqloop.zip (scripts + 32 exact certificates), submission_22_206111.zip, README. Reproduces the result in about 20 s on 2 cores.

- *Source / evidence:* dist/
- *Rests on:* `b_result`

## 3 · Holes in both pictures

Sorted by how many statements sit downstream of each hole. "Possible route" is a suggestion, not a result.

| Hole | Picture | Downstream | What is missing | Possible route |
|---|---|---:|---|---|
| `h_conv` Two K's: ⌈√n⌉ (repo) vs ⌊√n⌋ (sawtooth) | system | 26 | Doc 128 uses K = ⌈√n⌉ with r = K² − n. Your sawtooth n = K² + D uses the floor. Doc 09 calls D 'r'. One agreed notation is needed before a report. | Agree names: K = ⌈√n⌉, k = ⌊√n⌋, r = K² − n, D = n − k² (used on this page). |
| `h_eff` 'Efficiency score' not defined | system | 25 | You found 'the efficiency score and the sawtooth perspective'. The efficiency score is not defined in the repo or in this session, and I will not guess it. | You: one line giving the definition. |
| `hb_proc` Rows store materialised poses, not the process that made them | computation | 17 | The study's round-trip identity (D9: process vs materialised value) is not tested. Only rows in an exact family have a generating word; for the 424 continuous rows the table holds the value but no construction. | Store a generating word beside every row that has one; mark the rest 'no word'. |
| `h_pre` arXiv 2609.37410 not checked | system | 14 | The floor and parts of the Grid Lock regime lean on this preprint (it also reports a gap in an older proof). I quoted it from the repo notes without reading it. | Read it; re-run floor.py with and without it. |
| `h_front` Why the frontier sits where it does (j* ≈ 0.75K) | system | 13 | Doc 128 gives a frontier position m*(K) and j* ≈ 0.75K. I found no derivation of it. | Fit the table's first-beat position against K; test whether it is a function of r/K or of D. |
| `h_ties` 293 open ties | system | 12 | Neither beaten nor proved optimal. Any one could be a true optimum. They are the main open question inside the table. | Family-level proof (as for r = 5) or a single beat. A tie-only list by (K, r) would show which families are closest. |
| `h_unify` No rational rule (K, r, D) → construction | system | 12 | The families (grid, 45° strips, survey, community, search) are separate recipes. Nothing in the repo derives which recipe applies at which n, or predicts the base slack δ*(D) of a column. This is the gap your question points at. | Cross-tabulate each row's recipe against (K, r, D) and its field class; look for a rule the table already obeys but nobody has written down. |
| `h_l1` Law 1 untested beyond n ≤ 1000 | system | 11 | Law 1 is measured on the 1000 table rows. No proof, no search for a counter-example in the public records or the extended table. | Run the tilt test on every public record and extended-table row; look for a tie containing a tilt or a beat with none. |
| `h_auth` No authorship tag: provenance is not human vs algorithm | system | 3 | A src label says where a row came from (a survey SVG, a public record, a search run). It does not say whether a person or a program found the pattern. Your human/algorithm contrast needs that tag. | Tag each row by hand: person-drawn, program-found, program-refined-from-a-person's-design. |
| `hb_float` 51 float-only rows (run18-frontier) | computation | 3 | 12-digit states with no exact material anywhere. | — |
| `hb_label` Results not yet labelled in the study's vocabulary | computation | 3 | no_effect / precision_effect / semantic_instability / exact_structure_candidate / inconclusive have not been applied to our results or to the negatives. 'Inconclusive' would be honest for several of them. | Assign each result and negative one label with the criterion that decides it. |
| `hb_side` 84 side-only rows (mishapolk) | computation | 3 | Exact rational side, but the geometry is only finalize-float (run-37 census; not recounted). | — |
| `hb_vocab` No search emits poses in the exact vocabulary | computation | 3 | As of doc 118: the audit (exact_words) and the judge (interval_verifier) exist, but nothing searches in that vocabulary. Search is float; certification comes afterwards. | A search that moves along a word (t = p/q, Q(√2) poses) instead of free floats. |
| `h_cont` Are the 424 'continuous' rows really non-algebraic? | system | 2 | No algebraic word was found. They may be algebraic of high degree (n = 39 is degree 5) or the pose may never have been lifted. | Lift the poses to exact contact equations and compute the degree; doc 65 started this. |
| `h_lim` No closed form for the limit δ*(D) | system | 2 | The table gives upper bounds on each column's limit and they are still moving. A formula or proof for δ*(D) would turn the sawtooth from a measured staircase into a law. | Study how the 37 column records change with k; look for a pattern in the differences. |
| `h_beyond` n > 1000: extended table not fully verified | system | 1 | extended_table_5000.json holds 4,000 rows with 805 beats from 33 seeds via closure. An older note in doc 09 says 772 non-grid rows had no stored state. Your 22.000001 aim covers n above 1000. | Re-derive states and run the certify pipeline over the extended rows. |
| `h_inter` Interleaved multi-domain and off-grid blocks not enumerated | system | 1 | Doc 128 records that interleaved multi-domain lattices, two-seam lattices and off-grid block sizes are not covered by the negative searches. | — |
| `hb_ext` Rows above 1000 not verified | computation | 1 | See the system DAG: the extended table has not been through the certify pipeline. | — |
| `hb_ledger` 8 of our 32 rows need import records | computation | 1 | n = 333, 372, 409, 410, 450, 453, 456, 491 replace rows that hold frozen-angle certificates; cert_tally asks for an import record. record_guard also lists documents that quote the old total. | Register the 8 rows the repo's usual way, or leave them out (24 rows remain valid). |
| `hb_lower` The engine only produces upper bounds | computation | 1 | No lower-bound or optimality component exists besides floor.py, which depends on a preprint. | Read the preprint; consider certificate-style lower bounds for single rows (e.g. n = 5, 10). |
| `h_bases` No base for D ≥ 38 up to k = 31 | system | 0 | The cascade has nothing to inherit in these 23 columns. D = 38 first exists at k = 19, where r = 1, then r = 3 at k = 20 (inside Grid Lock). r = 5 at k = 21 is the first with room to beat. | Targeted search at k ≥ 21 for D = 38..60 with r ≥ 5. |

## 4 · Human vs algorithm: what the table can and cannot say

Your hypothesis is that the difference between human-solved and algorithm-found grids is the clue to why no rational 2D packing system is visible. The table has no authorship tag, so the closest proxies are **provenance** (where a row came from) and **angle vocabulary** (which angles its cells use). All numbers below were counted from `table.json`.

### 4.1 Angle vocabulary on the stored poses

| Vocabulary | Rows | Share of gain over grid |
|---|---:|---:|
| Axes only | 445 | 0.0% |
| 0° and 45° only | 98 | 35.3% |
| Some other angle | 457 | 64.7% |

Axes-only rows are exactly the 445 ties; all 555 beats contain a tilted cell. Angles are read mod π/2 with tolerance 1e-6. Total gain over the grid is 6.729186.

### 4.2 Provenance × angle vocabulary

| Provenance group | Rows | Share of gain | Axes only | 0°/45° only | Other angle |
|---|---:|---:|---:|---:|---:|
| Grid ties | 445 | 0.0% | 445 | 0 | 0 |
| Named constructions (Göbel, de Winter) | 55 | 12.1% | 0 | 18 | 37 |
| Survey records (Friedman SVGs) | 78 | 29.9% | 0 | 43 | 35 |
| Community and search records | 268 | 28.7% | 0 | 8 | 260 |
| house163 label | 30 | 6.0% | 0 | 0 | 30 |
| Derived (chain3, closure, removal) | 124 | 23.3% | 0 | 29 | 95 |
| **All rows** | **1000** | **100.0%** | **445** | **98** | **457** |

### 4.3 Does the cascade explain the beats?

For each beat at (k, D), its excess δ is compared with the row one k lower in the same column. *Inherits* means the same δ (what the cascade theorem guarantees); *new* means strictly better.

| Provenance group | Beats | Inherits | New record | New share |
|---|---:|---:|---:|---:|
| Named constructions (Göbel, de Winter) | 55 | 11 | 44 | 80% |
| Survey records (Friedman SVGs) | 78 | 25 | 53 | 68% |
| Community and search records | 268 | 15 | 253 | 94% |
| house163 label | 30 | 3 | 27 | 90% |
| Derived (chain3, closure, removal) | 124 | 50 | 74 | 60% |
| **All beats** | **555** | **104** | **451** | **81%** |

### 4.4 Observations (not conclusions)

1. **Measured.** The line between rule and search runs along the D-direction versus the base slack. The cascade is a proven, exact, integer rule that moves a solution along a column. It does not say where a column starts or how low it can go. Those starting slacks come from search, a survey, or a named construction.
2. **Measured.** Human-nameable vocabulary stops at about a third of the gain: 98 rows use only 0° and 45°; 457 rows carry the other 64.7% and contain further angles. The table has no tag saying who found what (hole `h_auth`).
3. **Measured.** The one place a human-style rule exists is the tie region: all 445 ties are axes-only, 152 are proved (r ≤ 4 and the r = 5 family), and the 293 open ties sit where proofs stop and searches begin.
4. **Literature.** Exactness and optimality are different axes: n = 5 is 2 + ½√2 and n = 39 is a degree-5 Galois number. A rational-angle vocabulary can certify a packing but cannot be assumed to contain the optimum. A rule for the system may live in algebraic fields rather than rational angles.
5. **Candidate, untested.** Tag every row (person-drawn / program-found / program-refined) and check whether the tag predicts field class, inherit-versus-new, and position in (K, r). If it does, the human/algorithm boundary is real structure; if not, it is a provenance artefact.

## 5 · Limits and corrections

- The 9 pairs where δ(D,k) rises with k do so by at most 1.5e-08. An earlier message called this about 2e-9; that was wrong. They are far below any real geometry (smallest beat gain 1e-5) and are read as pose-rounding noise, pending an exact audit.
- Attributions for the Grid Lock proofs (Nagamochi, Daniel, Hosono) and the preprint arXiv 2609.37410 are quoted from repo notes; I did not read or re-derive them.
- Counts taken from older repo censuses (mishapolk 133 full-geometry / 84 side-only; field census 447/100/26/4/424; the 969-of-969 chain match) were not recounted.
- The "efficiency score" is not defined anywhere I could see and is not used.
- The angle test reads stored 12-digit radians with tolerance 1e-6; the repo's own exact-word audit (doc 118) counts 448 rows with a non-word angle under a different definition, and the two counts have not been reconciled.

## 6 · Questions before the report

1. What is the efficiency score (hole `h_eff`)?
2. Which notation do you want: K = ⌈√n⌉ with sawtooth in k = ⌊√n⌋ (used here), or another (hole `h_conv`)?
3. Which rows do you know to be human-solved? Even a rough list lets us build the authorship tag.
4. Which holes can you see that are missing from section 3?
