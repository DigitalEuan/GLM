# Run Log — Condensed Ledger

Full JSON ledgers: `download/run<N>_outcomes.json`. Current score:
**22.208484395** (555/1000 rows beat grid; guarded by `sqscore.guard`, run 170).
The table below is the run history: the 22.887471 figure it opens with is historical,
superseded at run 47 by the audit re-score.

| Run | Date | Focus | Key outcomes |
| --- | --- | --- | --- |
| 1–5 | earlier | table assembly | parse survey, seed classification, cascades, Goebel family; Leech map tiers; positive control |
| 6 | earlier | audit | level audit; 879/1000 spurious fits at strict budget → certification moved to certificate route |
| 7 | earlier | structure | shell law (937/937 hold); deletion lemma (999/999 pairs monotone) |
| 8 | earlier | Galois | 1,169 certificates; exact verification v0 |
| 9–11 | earlier | push | improvement candidates all fail; scan-blindness theorem; run-11 audit formalised in Lean |
| 12 | 2026-11-04 | consolidation | 3→1 sorries in Basic.lean; exact v1 554; k²+1 family frontier discovered (gobelS/gobel2 constructions) |
| 13 | 2026-11-04 | Griess/Conway fulfilment | exact v3 **875** (321→0 snap_failed; two verifier bugs fixed); real Golay code built+verified; Layers.lean written (compile blocked on heartbeat) |
| 14 | 2026-11-04 | heartbeat + docs | this run — see below |

## Run 14 in detail

User request: fix the `TCT.Octads.lean` heartbeat issue; make use of
the GLM repository's Lean (`workspace/glm-repo`, DigitalEuan/GLM —
confirmed already cloned); tidy the documentation into Markdown.

### The heartbeat fix (GLM-repo idiom)

Run 13 emitted the 759 octads as a 24 KB literal; `decide` on it hit
the 200,000-heartbeat `isDefEq` limit, and `native_decide` could not
evaluate the literal either.

The GLM repository's own files (`Rule30/ShortcutNetworkData.lean`,
`TriadChance.lean` — which natively verifies a 735,471-element
family; `Escalation/GolayTies.lean` — the full Golay coset census
1/24/276/2024/1771) showed the working idiom: **compute the data, and
verify facts with `unfold <defs>; native_decide`**. Applied:

- `GolayData.lean` — 12 generator rows packed as 24-bit ℕ masks
  (`golayRows`); `golayWord m` by XOR-fold over `testBit`;
  `Hdata`/`golayH` unchanged.
- `Octads.lean` — `octadIdx := (filter over 4096 messages by
  weight-8).map codeIdx`; `octadIdx_length = 759` by `native_decide`;
  membership facts by construction (the filter predicate *is* the
  fact).
- Cross-check: the computed 759-octad set is asserted equal (in
  `emit_lean_layers.py`) to the run-13 Python enumeration — same set,
  different order (systematic vs cyclic basis).

### Layers.lean (rewrite, compile-verified this run)

- `syn24_zero`, `syn24_add` (linearity), `zmod2_self_add` (char 2);
- `synSearch_sound` / `synSearch_mem` — search soundness/completeness
  by list induction;
- `MOG.correct_idempotent` for `golayMOG`: a matched pattern has the
  same syndrome as the word, so the corrected word has zero syndrome
  (char 2), the second search hits the zero word at the head of the
  list, and correction by zero is the identity;
- `substrate_indist_zero_two`, `integer_distinguishes_zero_two`,
  `integer_indist_zero_half`, `rational_distinguishes_zero_half`,
  `scan_blind_to_clearance` (carried from run 11), `zero_correctable`,
  `golay_decode_succeeds_of_mem`.

### Documentation (this run)

`download/docs/`: `00-OVERVIEW.md`, `01-LAYERS.md`,
`02-EXACT-VERIFICATION.md`, `03-REPRODUCE.md`, this file;
`download/README.md` rewritten as an index; `REPRODUCE.md` at the
repo root updated.

### Environment (recurring)

The sandbox was recycled again before this run (5th time; scripts,
elan toolchain, all Mathlib oleans and the Mathlib *package source*
lost). Recovery: `/tmp/my-project` snapshot rsync; elan reinstall;
`git clone --depth 1 --branch v4.8.0` of Mathlib; `lake exe cache
get` (4,331 oleans from the official cache). The re-fetch of the
Mathlib package source is new this run — the `/tmp` snapshot did not
preserve `.lake/packages/mathlib` (its lakefile and toolchain were
gone), so the clone step was added to the recovery chain.


## Run 14 addendum (post-compile)

All three user asks delivered, and the compile surfaced a real finding:

- **Heartbeat**: resolved by the GLM-repo idiom (computed data +
  `set_option maxHeartbeats` + `native_decide`); TCT.Octads and
  TCT.GolayData build green.
- **Layers.lean**: compile-verified, 0 errors, 0 sorry; axiom check
  clean (`propext, Quot.sound, Classical.choice` only).
- **Theorem correction (mathematical finding)**: the run-11 statement
  of `scan_blind_to_clearance` (|v−w| < 25/10¹⁴ ⟹ ScanPerceive v =
  ScanPerceive w) is **false** — counterexample v = 0.49·10⁻¹²,
  w = 0.51·10⁻¹² (difference within budget, yet round(0.49) = 0 and
  round(0.51) = 1; verified by `#eval`). The triangle chain only gives
  < 5/4, which is why the run-11 "proof" never compiled. Corrected
  statement, now proved: **|Δscan| ≤ 1**. The run-11 audit's
  conclusion (value scans cannot certify at clearance scale) stands —
  a ±1 step at 12 decimals is exactly the noise floor.


## Run 15 — mimoclaw continuation (frontier reproduced + instruments)

User request: continue after running the repository in mimoclaw.ai
(attachments: NEXT_STEPS.md, REPRODUCE.md, import_atlas.py,
atlas_import.json, gobel4.py).

1. **Sources staged**: sparse checkout of evand/square-packing `lists/`
   (best.json 324 entries + 650 certs, 6.0M) at
   `workspace/sources/atlas/lists` — disk hit 100% mid-staging; freed
   2.3G by dropping the full clones for the sparse subtree. The live
   register equals the Oct-17 snapshot the mimoclaw ledger used (no
   drift in 2.5 weeks).
2. **import_atlas reproduced exactly**: 76 applied / 244 rejected / 4
   skipped, +0.050264 → 22.837207; **cascade3 + closure_apply
   fixpoint in one round**: 33 chain conversions → **22.823536,
   454/1000 beat grid**; `final_assembly` round-trip clean (500,500
   rows, 0 issues) and `score_submission` recomputes the same score.
3. **gobel4 re-confirmed** on the new frontier: 546 tied targets,
   0 representations below grid — the honest negative stands.
4. **gap_analysis.py** written to the NEXT_STEPS spec and validated
   **11/11 row-for-row** against its published §2 census (proven basis
   + wall_2026: s(k²−3)=k k≥2, s(k²−4)=k k≥5). Measured: gap 0.769115,
   d* = 0.0387, deepest roots 12, 31, 44, 58, 76, 94.
5. **atlas_exact_replay.py** (P5): all 76 imported states verified
   exactly in Fraction arithmetic (rational t-rotations; container +
   pairwise SAT); max |L − side_exact| = 1.889e-09 (finalize gap).
6. `download/exact_snap.json` refreshed on the new table (run-14
   record kept as `exact_snap_run14.json`).


## Run 16 — NEXT_STEPS agenda round (P1-P3)

1. **Design intel** (inspect_states/map/lattice.py): the 2026 frontier
   is ONE corner-anchored tilted band at a FREE angle (n=51: 3x7@45deg,
   n=84: 6x9@28deg, n=258: 49sq@33.8deg) + wall-hugging axis fills —
   exactly the class NEXT_STEPS 3-6 required. Register is AT GRID on
   every open root: they are open for everyone.
2. **P1 gobel5.py** (new family, that architecture): full sweep 13584
   candidates, 0 verify-fails, **0 records, 8489 near-misses** —
   including **159 states at gap exactly 0.0000 on 23 tied rows**
   (roots 12/31/44/58/76 among them; 1x2 band at 36.87deg, the 3-4-5
   angle). The near-miss map is the P2 asset
   (download/gobel5_results.json).
3. **P2 polish.py**: bounded fine-axis campaign (angle/anchor/phase)
   over the top-50 seeds; running at save time.
4. **P3 register watch**: idempotent re-run — 0 new rows; no drift
   since Oct-17.

## Run 39 — the CRAM translation (2026-11-17)

Source: Hoover, Blayney, Whittington, *Classical Energies Learn to Reason
1,000× Faster than Looped Models*, arXiv:2611.17309v1. Four of its mechanisms
were translated into this domain and measured separately. **Score unchanged
(22.218056945); 0/24 push runs below the record; submission untouched.**
Instrument `scripts/cram_relax.py`, ledger `workspace/push/cram_relax.json`,
record `06-CRAM-RELAX.md`, notes `notes/run39_NOTES.md`.

1. **Relation cost / PL scoring — stands as a ranking rule.** 21,602
   contacts, 18 relation cells fitted at the delivered solutions (costs
   0.6307…10.6741). AUC 1.000 against an angle-destroyed control and 0.794
   against a position-destroyed one; the PL score predicts where relaxation
   lands at Spearman 0.368 / 0.744 / 0.562 (n = 40/70/110), best-scored
   quarter 4–23× lower in final energy than the worst-scored.
2. **Calibrated threshold — does not transfer.** τ = 0 exactly (1000/1000
   rows at E ≤ 1e-12); 0/304 corrupted boards accepted (lowest 7.16e-3); a
   0.1% squeeze already puts 0/400 rows at or below τ (median E 4.33e-4).
   In a hinge energy E = 0 *is* feasibility, so the threshold is the
   feasibility test and grades nothing.
3. **Focused relaxation — not demonstrated.** Best at n = 20 and gentle
   corruption, clearly worse at n = 240 amp 0.08 (+39% over full) *with* 6×
   the per-body moves: the interior of a jammed packing is load-bearing,
   unlike a Sudoku cell.
4. **Two-layer settle — a weak, inconsistent positive.** n = 240 amp 0.01
   1.17e-2 vs 1.84e-2; n = 110 amp 0.04 7.99e-2 vs 9.21e-2; worse at the
   extremes. No run (0/96) reached E ≤ 1e-6 or a single-body fixed point, so
   C and D are compared as descent rates at equal budget, not as solvers.

## Run 52 — G-1: the r = 1 column in the exact t-basis

`scripts/r1_atoms.py` (`workspace/push/r1_atoms.json`), record
`20-R1-ATOMS.md`. Both bands (k = 8..24 and k = 25..31) use the same alphabet
`{axis, pi/4}`, so the 0.520815 step is an ARRANGEMENT: it is carried by a
17x17 diamond that is half-full at k = 24 (145/289) and full from k = 25
(289/289, side 17*sqrt2). By-product: across all 31 rows the field of delta is
the field of the alphabet. Same run: `scripts/record_guard.py` implemented
(`19` §7), and the ten current-facing documents corrected to the run-47 table.

## Run 53 — G-2: the seam declared, solved, certified

`scripts/seam_wheels.py` (`workspace/push/seam_wheels.json`), record
`21-SEAM-WHEELS.md`; `M-diamond` registered as a reconstruction wheel in
`motif_wheels.py` (selftest 13/13; seam_wheels selftest 20/20). Both r = 1 atoms
rebuilt from integers in Q(sqrt 2) — n = 65 as p = 5 with 8+8 wall columns and
delta = 5/sqrt2 - 3, n = 626 as p = 17 with 25+24 columns and
delta = 17/sqrt2 - 23/2 — each gated exactly at penetration 0, with no tilted
square touching a wall in either. An LP over (side, block translation) with one
declared separating axis per seam pair returns the delivered side on all 14
full-diamond rows: mirroring is a no-op, the seam turn costs 1.121320 / 1.307612
(infeasible on four rows), a moved partial row costs 0.500000 / 0.742641. Zero
survivors, no row changed. The base-less window is priced out — the best of
r = 38..60 is r = 38 at 0.022703, one seventh of the 0.1637 gap — while the open
columns pay 0.153 (r = 1) to 0.590 (r = 6) for a base at the column's own slack.
Karakus's bound added as a pre-gate prune (exact at k^2-1); controls: 29/29
k^2-1 rows sit at the grid and 20/20 s(k^2-k) members beat it.

## Run 54 — G-2b: the diamond as a mask

`scripts/diamond_mask.py` (selftest 10/10), ledger `workspace/push/diamond_mask.json`,
record `22-DIAMOND-MASK.md`. The block is now (frame, integer mask, fill) rather
than a `p x p` extent; the frame comes from one site (never the centroid) and the
lattice coordinates from differences of `(x+y)` and `(x-y)`. Three of the four
rows run 53 refused reconstruct exactly — n = 325, 530, 577 as 19x5, 26x5, 29x5
diagonal strips, plus n = 226 as the 5x5 full control — each certified at the
delivered side by an exact bisection that returns a two-sided bracket (lo exactly
infeasible, hi exactly feasible) with no declared-axis branch at all. n = 290 is
not a partial diamond: 25 of its 50 tilted squares sit on a second 45 deg lattice
offset by 0.384808, so one frame cannot hold it.

Count-preserving boundary edits (trim an outer row, add a boundary run, move a
row end) at fixed n on all four rows: no gain anywhere, every feasible edit costs
0.7635 to 0.9142 of side, and the k = 1 and k = 2 runs cost the same because the
binding constraint is the strip's width, not its length. Trimming an outer row is
rejected at the exact gate at every nominated side.

Three corrections, each of which lowers a published number: the pinned-L LP bug
(the coefficient of L was zeroed while the bound fixed it, so rows were evaluated
at L = 0); `exactly_infeasible` renamed `candidate_rejected_exact` with the eight
half-step neighbours tried; and the ranks re-priced per legal start, forward only,
with the residue class checked (`n = k^2+6` at k = 2 is n = 10, a residue-1 row).
With that, `cascade_rank`'s `now` is 0.000000 for every column — delivered slack
falls with k, so no column gains by re-placing its own base — and the best
base-less start is r = 38 at n = 614 for 0.058535, replacing run 53's 0.153449 /
0.589705 / 0.584422 / 0.425392 and 0.022703.

Also corrected: `21` §8 claimed a Bui seam near theta = 0.2 rad could not be
certified exactly because the angle is not in Q(sqrt 2). Wrong — for rational
t = tan(theta/2), cos and sin are rational, so the orientation is exactly
representable. The paper's area argument stands; the field argument does not.

## Run 55 — construction grammars: the n = 10 seed wheel, the two-frame motif

`scripts/seed_wheels.py` (selftest 7/7), ledger `workspace/push/seed_wheels.json`,
record `23-SEED-WHEELS.md`. Two new families, each a wheel with a declared
grammar, count law, exact builder, gate, canonical scorer and a ledger of
survivors AND refusals.

PART A, the two-tilt seed at n = 10 (the top of the optimistic r = 1 column):
400 wall-anchored cells (2 tilt classes x 10x10 sqrt2/2 frames x 2 declared
8-square fills) certify 44, all at or above the grid, best exactly 4.000000; the
wall grammar buys nothing. 36 centred cells using the delivered 8-anchor fill
reach 3.707106791, which is the delivered side plus the pad — the wheel contains
the delivered row as a cell and nothing beats it. 436 cells, 80 certified, 0
gains; the Karakus floor is 3.192582, so 0.51 of admissible side is untouched and
the binding component is the FILL, not the tilt pair. No seed has slack below
0.707107, so there is nothing to cascade — the payoff is zero by absence, not by
ranking.

PART B, the two-frame motif: n = 290 now reconstructs exactly as a union of two
(frame, mask) pairs — 5x5 + 5x5 sites, 240 upright, non-lattice offset
0.2721*sqrt2 = 0.384808, exact gate at penetration 0, rebuild error 1.7e-9 — with
n = 226 as a one-frame control through the same path.

Two instrument repairs: orientation matching is now a greedy distance-sorted
bijection (sorted position sequences swapped on the dense 10-square row), and the
lattice split folds a residual of -1e-9 back to frac 0.0 (it was reading one
lattice as 24+1 on n = 226 and as three on n = 290).

## Run 56 — n = 10 is a proved optimum; the table is exact on every proved row

`scripts/optima.py`, ledger `workspace/push/optima.json`, record
`24-N10-OPTIMAL.md`. Retracts run 55's "0.51 of theoretically admissible side":
s(10) = 3 + 1/sqrt2 is PROVED optimal (Stromquist, EJC 10 (2003) #R8, Thm 1), so
the Karakus floor 3.192582 sits 0.514524 below the optimum and that gap is bound
looseness, not packing space. Checked exactly on the delivered row: snap(L-3) =
1/2*sqrt2, the exact gate passes at 3 + 1/2*sqrt2 with penetration 0, and none of
the 80 certified seed cells goes below it — the wheel recovered the proved
optimum, which makes run 55 a forced negative and n = 10 an optimality control.

Extended to a battery over every exactly-known s(n): 42 proved rows (squares
1..31^2 plus 1, 2, 3, 5, 6-9, 10, 14, 15, 24, 35) check at = 42, above = 0,
below = 0. So no score is available on any proved row, and the only proved rows
that beat the grid are n = 5 and n = 10, both exactly optimal. The whole
remaining 0.1637 of gap must live in rows whose optimum is unknown.

Consequence for the target: not a larger n = 10 fill search. Proved rows are out;
among unproved rows the forward-only ranking of run 54 already says no column
gains by re-placing its own base, so value needs a better base on an unproved row
in an open column. Catalogue values for those rows are floats and can nominate,
never certify.

## Run 57 — open-row literature crosswalk and the n = 11 check

`scripts/crosswalk.py`, ledger `workspace/push/crosswalk.json`, record
`25-OPEN-ROW-CROSSWALK.md`. Twelve open rows checked against Friedman DS7 Table 1
(best known construction, with author and figure) and Table 2 (best known lower
bound), plus Stromquist Thm 2 for s(11). Status: 10 at_published, 2
beats_published (n = 28 below Gobel's 3+2sqrt2 by 3.98e-3, n = 29 below
Gensane/Ryckelynck by 5.7e-4), 0 above_published. Six of the ten "at" rows match
a published closed form to 1e-9, i.e. the table IS those constructions to the pad
(Hamalainen n=18, Wainwright n=19, Friedman n=26, Gobel n=27, and the grid rows).
No import target, and the forward-only value of a base exactly at any published
side is 0.000000, so importing cannot pay regardless of construction quality.

n = 11 focused check: delivered 3.877083592 vs Trump 3.8771 (delta -8.5e-9), and
the row's single non-axis angle is 49.8181 deg, which is 40.1819 deg mod 90 —
Trump's "about 40.182 deg" to four decimals. It also sits below Stromquist's
0/45-restricted optimum 2+2sqrt(8/9) = 3.885618, which is the property his paper
isolates. So the delivered n = 11 row IS Trump's construction: the positive
control passes, and n = 11 is a benchmark rather than a target, with 0.088229 of
bound gap that run 56 warns is not room.

Rerank consequence: proved rows out (run 56), imports out (this run), and bound
slack cannot rank what is left. Any remaining gain needs a construction strictly
below the published record on an open row — extend a family to an uncovered row,
or invent a multi-angle motif — and must be ranked by constructibility, not by a
bound.

## Run 58 — full-range frontier crosswalk

`scripts/frontier.py`, ledger `workspace/push/frontier.json`, record
`26-FRONTIER-CROSSWALK.md`. All 1000 rows classified against the Kingbird
catalogue (Ellsworth's revision), whose own completeness statement makes a
full-range crosswalk possible for n <= 324: "for the n <= 324 not pictured, the
trivial packing is the best known". Basis split: 146 catalogue_2026, 135
trivial_rule, 6 ds7_2009, 38 pictured-but-not-extracted, 675 unresolved above 324.

Resolved 287 rows: at = 231, beats = 56, ABOVE = 0. So there are NO import
targets on any row where the record is complete, extending run 57's 12-row result
to 287. Current records matched exactly (to the pad): n = 50 (7+4/7, Schadt 2025),
55, 71, 83 (the 672-degree record), 87, 205, 626.

56 resolved rows have the delivered side below the extracted catalogue value
(margins up to -3.2e-2). That is NOT claimed as 56 records: the label-value
mapping came from a page the fetch truncated inside several entries, and margins
of 1e-2 are the signature of a shifted comparison rather than of record-breaking
constructions. Flagged for the triangular-table pass.

713 rows stay unresolved: 675 because the catalogue's completeness statement stops
at n = 324 (it pictures only n = 626 in 324 < n <= 1000), and 38 because the
pictured value was truncated. The fix is the triangular table view plus
parse_svg_packing.py, not new mathematics.

Consequence: importing is closed as a score route over every resolved row; a new
score needs a construction below the published record, which no bound can rank, so
the next ranking signal is constructibility.

## Run 59 — triangular-table correction

Fetched the Kingbird "Triangular Table View", which states its rule and attaches
every value to its own n: "for the n not shown, the closest packing shown to the
right of it is the best known packing (with the appropriate number of squares
removed)". Run 58's "n <= 324 unpictured -> trivial ceil(sqrt n)" was WRONG: it
understates best_known on ~100 rows and so could only have hidden a target, never
invented one. scripts/frontier.py updated to the correct rule (TT anchors,
triangular_anchor@k basis, anchor_truncated), schema frontier/2.

Result over 1000 rows: at 236, beats 80, ABOVE 0, unresolved 684 (675 above 324,
9 left of a truncated anchor). 316 rows resolved. Zero import targets confirmed
against the weakest admissible standard.

The run-58 worry that the 56 beats were an offset artifact is REFUTED: with values
attached to their own n, 80 rows still sit below best_known, and 61 of them are
same-n comparisons (n = 51: 7.690355939 vs 7.700799235; n = 126: 11.742640689 vs
11.774735132; n = 303: 17.901811279 vs 17.931255096). The other 19 are inherited
anchors and say nothing about records.

Validity checked: every row holds exactly n squares (0 exceptions) and
packlib.verify passes 51 sampled rows with worst_pen -1.3e-10..-2.6e-10, w == h == L.
An ad-hoc float verifier written during this run reported +2.9e-1 penetrations on
rows that match the catalogue to 2e-9; it misused seam_wheels.EXT/AXES_OF and is
retracted — its numbers are void.

Still open: 675 rows above n = 324 and 9 anchor-truncated rows; the triangular page
continues past 324 but the fetch truncated there twice. No construction built, no
row changed.

## Run 60 — complete frontier crosswalk (1000/1000)

Fetched the triangular table with curl (the page reader truncates near n=324);
scripts/parse_tt.py parses it locally -> workspace/push/tt.json, 215 shown rows,
0 ambiguous cells, 0 unparseable values. Structural finding: the page's scope ENDS
at n=324 (complete file, 215 cells, zero square-<n>.svg links above 324), which is
exactly the band the catalogue's completeness statement covers. Above 324 the
catalogue lists pictured records only; our gallery parse finds one in 325..1000
(n=626), matching an independent count of five records above 324.

Rule applied: best_known(n) = min(trivial(n), nearest shown row n' >= n) -- the
strictest admissible reading, which can only add targets.

Result: 1000/1000 resolved. at 519, beats 481, ABOVE 0.
Basis: {'catalogue_2026': 146, 'triangular_table': 74, 'trivial_rule': 105, 'trivial_above_324': 675}.
The nine rows whose own value had been truncated (146, 154, 171, 180, 228, 235,
291, 292, 293) are all recovered exactly and are all at or below the catalogue.
Beats split: 79 at n<=324, 402 above; margins 423 >1e-2,
48 1e-3..1e-2, 10 <1e-3, largest n=677 (-0.479185).
The sub-1e-3 block is grid-relaxation, not records; no record claim is made.
Entries 26 §9, ledger frontier.json schema frontier/2, script parse_tt.py (new).

## Run 61 — correction: above 324 is not resolvable, and trivial is not a stand-in

Run 60 parsed the triangular table with curl (215 cells) but assigned the trivial
grid to the 675 unpictured rows above n=324, reporting 1000/1000 resolved. WRONG.
The catalogue's own s(k^2+1) family sits at k + 0.5355339 for k = 12,13,14,15,17
(145, 170, 197, 226, 290); nothing ends the family at k=17, and at 325 = 18^2+1 it
gives 18.5355 against the trivial 19. So trivial is provably not the catalogue's
best known above 324 — the source simply makes no completeness claim there and
pictures one record in 325..1000 (n=626). The tell was n=677 = 26^2+1, 0.479 below
trivial: an ordinary family member, not a record.

Corrected state: 325 rows resolved (n<=324), at 246, beats 79, ABOVE
0; 675 rows above 324 marked no_source_above_324 with best_known null.
Beats split 79 same-n / 0 inherited; largest same-n margin
-0.032094. The nine truncated rows are exact.

frontier.py no longer returns a value above 324. Record 26 §9 rewritten; the
"1000/1000" text is gone rather than superseded in place, since it was never true.

## Run 62 — Bui's staircase: the nomination implemented exactly and refused

Source identified (arXiv:2508.04603v2, Hong Duc Bui). §3.1.1 implemented exactly
over Q with the rational parameter t = tan(theta/2), sealed in its bounding square
with a greedy cell fill; the §3.1.2 "ABCD closure" is figure-dependent and is
explicitly NOT claimed. 132 cells, 132/132 verified by packlib.verify, 0 gains;
best cell -0.078 (n=294: L=19 against delivered 17.6568). Density 0.227-0.823
against the table's ~0.95. Recorded bug: the squares must be rotated by -theta,
not +theta, or every cell overlaps. Reopening it needs §4 (trapezoid) + §5
(square reduction), not another spin. Entries 27-BUI-STAIRCASE.md, script
bui_wheel.py (selftest 8/8), ledger bui_wheel.json schema bui/1.

## Run 63 — G-3: the expressiveness ladder, delivered with its quotes marked

Six rungs, in one record: (1) float/scan tolerance, (2) exact algebraic closure in
Q(sqrt2), (3) the Lambda_24 resolution sweep, (4) elementary-move rigidity,
(5) rotation is elementary, (6) the catalogue's own n<=324 boundary. Four rungs
recomputed here and checked; two are quoted and named as quoted (float/scan,
rigidity), never counted as checks. Rung 3 is the finding: the Lambda_24 predicate
tested at eight scales declares tilted rows illegal 87/87 at every scale and
untilted rows legal 168/168 somewhere - coarsening never creates the structure.
Entries 28-EXPRESSIVENESS-LADDER.md, script ladder.py, ledger ladder.json
schema ladder/1.

## Run 64 — the SAT/disjunctive model: assessed, and the honest boundary named

Answer to "would SAT help": as the non-overlap *test* it is already the gate
(packlib); as an *optimisation with the disjunction fixed* it has been decisive
(lp_seam pins every delivered full-diamond row); as a *global* disjunctive solve it
is not attempted, and the reason is measured rather than asserted: disj_census says
3811/499500 pairs are tight at n=1000 (0.76%), each with effectively 2 branches,
giving 1e300729 leaves. Entries 19 §11, script disj_census.py, ledger
disj_census.json schema disj/1.

## Run 65 — the §11.5 bounded probe: 18 cells, 0 feasible (LP later withdrawn)

Feasibility at fixed side L0-eps, theta frozen, delivered axis assignment frozen,
six slack-heaviest rows x k in {8,12,20}. All 18 refused for `rigid core spans`.
The free set was chosen by wall contact, so the refusal was built in; and the LP
itself carried three defects. Superseded by run 67; the refusals are still true
because that filter runs outside the LP. Entries 29-SAT-PROBE-AND-RESOLUTION.md
Part A (with its erratum), ledger sat_probe.json schema satprobe/1.

## Run 66 — resolution reduction: can a coarse lattice hold the answer?

Ten delivered rows snapped to a 1/m lattice (centres, and separately angles) at
m in {2,4,8,16,32,64,128}. The answer is structural: the snapped packing is
INVALID at every m, including m=128, because at an optimum every load-bearing
contact has penetration exactly 0 and any displacement opens a violation
elsewhere. Six or seven of the ten rows fail packlib.verify with pen>0 at every
resolution. The side cost is small once m>=32 (-0.0058 at m=64, -0.0050 at
m=128) and irrelevant: the gate is binary. At m<=4 the loss exceeds the whole gap
(-0.2088 at m=4; -0.1643 for m=2 with theta snapped). Dithering needs an
admissible residual (a display averages quantisation error); a packing has none.
Entry 29 Part B, script resolution_probe.py, ledger resolution_probe.json
schema resolution/1.

## Run 67 — the earned free set: no k changes the answer, and k = n certifies

Answer to "make the refusal earned": seed the free set with the squares that
achieve the four extremes, grow by tight-pair rings, price every ring where the
frozen core stops spanning. The core stops spanning only at k = 161 / 184 / 267 /
298 of n = 294 / 295 / 299 / 298 (55-100% of the squares), and the LP refuses at
every one of those k and every larger ring up to k = n: 0 feasible, 0 gains.
At k = n the refusal is a certificate - feasible at L0 and infeasible at
L0 - 1e-6 with all translations free means the delivered side is the exact
optimum of the declared-axis, fixed-orientation LP.

Three LP defects were found and fixed on the way, each caught by the same
invariant: the delivered state must be feasible at its own side. (i) global
translation written into pair rows; (ii) i/j coefficient order and inequality
direction (appended as <= when the condition is >=); (iii) required separation
used h_i+h_j instead of 0.5 + Eu[owner, other]. The invariant is now permanent:
sat_probe.py --selftest, 6/6. Entries 30-EARNED-FREE-SET.md, script
extreme_probe.py, ledger extreme_probe.json schema extremeprobe/1.

## Run 68 — the algebraic-word framing, audited

A framing was proposed for the front page: packings as sentences over an exact
relation alphabet, score moving with the alphabet and not with search length, the
pile-of-angle-words route already closed, discrete non-block multi-angle rotation
the one live object. Every figure in it was checked against the delivered table
before it directs a run.

Confirmed by our instruments: run 5's 280 certificates over 7 angles (n <= 1050,
then 1001..5000) converted 0 rows; run 52's 0.520815 step uses the same
{axis, pi/4} alphabet in both bands (17x17 diamond, 145/289 -> 289/289); run 55's
436 cells at n = 10 certify 80 and gain 0, Karakus floor 3.192582.

Corrected: the 45-degree rung carries 43.2% of the total gain and 23.2% of the 553
beats, not 70%; the "0.67k + 4" density wall exists in no ledger; and the three
"thinnest wall margin" rows (n = 656, 184, 819) are at the grid in the delivered
table -- L = k to 2e-9, gain 0.000000, r = 20/12/22 -- while 447 rows share that
position and none of the quoted margins (0.00029 / 0.00040 / 0.00130) is
reproducible from any sqscore quantity, so the nomination is recorded and not
acted on.

One external claim is current and load-bearing: Khalili and Gharabaghi report
s(k^2-5) = k for every k >= 7 (Squares Project T-298, 2026-11-13, at V0/C1) --
real and reported, but not verified in our record. Contact check: the 25 rows
k = 7..31 all sit at the grid, 0 beats, so our table contradicts nothing.
Entry 31-GLM-ALGEBRAIC-WORDS.md.

## Run 69 — the wall margin, and one row's branch-rotation search

The phrase "wall margin" from the run-68 framing was replaced by a definition and
then computed, rather than argued. The area wall sqrt(n) is the only wall that is
a theorem; the grid k = ceil(sqrt(n)) is a convention 553 rows already beat. So
mu(n) = L(n) - sqrt(n) (side above the area wall), rho(n) = mu/sqrt(n) = score,
held(n) = k - L, value(n) = 1/sqrt(n). Exact for the table as delivered: the 50-
digit Decimal re-derivation of L agrees to 6.2e-16 at n = 18 and exactly at
184/656/819.

All 1000 rows: 999 have mu > 0 (n = 1 is exactly 0), range 0 .. 0.585786, median
mu 0.441761, median rho 0.017494, 251 rows above mu = 0.5, 7 above 0.55. The 15
thinnest positive margins are exactly the 15 smallest perfect squares (1.0e-9 ..
1.9e-9, the finalize pad) -- the zero-room band is proved, not merely thin. The
four largest rho in the table are n = 2, 6, 10, 11, all named proved optimal.

Verdict on the three rows named in the framing: NOT special. n = 184 / 656 / 819
sit at the grid (held = -1.9e-9 = 0 to table precision), rank 517 / 604 / 610 of
1000 by mu and 159 / 637 / 702 by rho, against median 0.441761 / 0.017494. All
three are below mu = 0.5; n = 18 alone carries 3.2x the normalised margin of 184.
The "thinnest margin" reading was inverted.

Target rule, fixed before searching: not proved by the record, n <= 20, largest
rho. It selects n = 18 (L0 = 4.822875657118104, rho = 0.136763, rank 8/1000;
mu = 0.580235, rank 2). Excluding n = 11 was a correction: the naive rule picks
it, but README/04 quote s(11) proved while 01-LAYERS and workspace/docs call it
open -- an inconsistency recorded in 32 section 5, not resolved here.

Search at n = 18: words are exact rational t = tan(theta/2) (0, sqrt2-1, 1/2,
1/3, 1/4); 3,940 declared cells (branch assignment by delivered angle class, 90
single re-wordings, 3,825 pair re-wordings), 1,620 re-slot cells (a tilted square
moved to another slot with a new word), all priced by the run-67 corrected
declared-axis LP at L0 - eps, eps = 1e-2 .. 1e-6, then 1,171 cells settled by
cram_relax at L0 - 1e-3 and reported by packlib.finalize + verify.

Outcome: 0 LP-feasible, 0 gate-accepted, 0 gains, in every pass. Controls: the
identity is feasible at L0 and rigid only to 3.0898e-8; a loose 2x2 grid at side
2.2 shrinks to 2.05 and gates (pen -0.05); proved row n = 12 at 3.99 is refused.
Refusal, not impossibility: the declared axes are conservative and a different
contact graph is outside the cell space. No row of the table changed.
Entry 32-WALL-MARGIN-AND-BRANCH-ROT.md.

## Run 70 — the cent-compiler contract, audited; the T1 branch flip, implemented

Two cards (cent-operation/1 jamming_branch_escape; cent-mechanism/1
t1-dislocation-glide) asked for a discrete change to the contact topology: flip
which SAT axis, and which owner, separates a tight pair, couple it to an
algebraic angle step, then contract with the LP. That is a degree of freedom run
69 did not touch -- there the axis per pair was re-derived from the trial
geometry -- so it was implemented rather than argued.

Figures checked first. "0.76% tight pairs" is true only at n = 1000 (3811/499500,
disj_census.json); at the rows the mechanism targets it is 16.99% (18), 28.95%
(20), 20.46% (30), 9.18% (39), so the M-card's "<=1% of pairs" invariant is false
for every mid-size row. "n = 5 rotational lock L = 2.7081" is wrong twice: s(5) =
2 + sqrt2/2 = 2.707107 and it is PROVED, so the test escape_n5_rotational_trap can
only refuse. "0/8 gated" is run 41's pressure-push result over four weightings,
not a run-64/65 measurement. "run 50: 0/300 vs 25/150" is unverifiable: there is
no Run 50 entry in this log, no notes/run50_NOTES.md, and neither ratio appears in
the tree. "exact_authority Fraction, floats_allowed false" is not achievable in
this pipeline: the contraction is a float HiGHS LP and the certificate is
packlib.verify at 12 dp with ~2e-9 clearance. And packlib.verify takes a state,
not (poses, L).

Implementation (scripts/t1_glide.py): branch a in {u_i, v_i, u_j, v_j}, delivered
= argmin penetration; cells = base (control) + one flipped contact edge at an
extreme achiever (3 alternatives) + that flip with one endpoint re-worded from
{0, sqrt2-1, 1/2, 1/3, 1/4} + two flipped edges (capped); side ladder L0 - eps,
eps = 1e-2 .. 1e-6, 5e-10 pad, all translations free; the gate is the only judge.

Results: n = 18 (1,071 cells), n = 20 (4,572), n = 30 (2,160) -- 7,803 cells, 0
LP-feasible, 0 gate-accepted, 0 gains; the base cell is refused at 1e-2 on all
three (the run-69 rigidity, 3.1e-8). Controls: a loose 2x2 grid shrinks 2.2 ->
2.19 and gates; a forced u_i branch on two stacked unit squares is feasible and
gated at side 2.001 and refused at 1.5, so the branch machinery is not vacuous.

The contract is implementable and bounded but earns nothing: no unblock, its
positive test row is proved optimal, and mid-size rows may be among the 152 proved
grid floors. No row of the table changed. Entry 33-CENT-CONTRACT-T1-GLIDE.md.

## Run 71 — the queued action (flip + free-set expansion), and the seed it needs

`33` §7 queued one cell of the T1 card that run 70 never entered: a branch flip
combined with free-set expansion, on a seed whose LP is not already rigid at L0.
It was implemented (scripts/flipgrow.py) rather than argued.

Slack was measured, not assumed. The wall margin `mu` is not slack, so three
quantities were taken: the base depth (largest `eps` with the delivered branches
feasible at `L0 - eps`), the flip depth (the same after one declared flip) and
the pad slack (interior room at `L0`). All 42 open rows at n = 4-60 were searched
in wall-margin order -- the rows with the most nominal room first -- over every
contact edge at an extreme achiever and its three alternative branches.

Result: 2,228 edges, 6,684 flips, base depth 0 at every row, 0 seeds at
`L0 - 1e-6`, so the free-set ladder was never entered: 0 cells, 0 gated, 0 gains.
Two monotonicities make the refusal exhaustive rather than a sample: feasibility
is monotone in the free set (so "all free" is the strongest test, and expansion
can only find a smaller repair, never more room) and monotone in `eps` (a refusal
at 1e-6 refuses every larger shrink). The window below 1e-6 was probed: 1e-7
gives 0 seeds on the top five rows; 1e-8 gives 20 seeds out of 78 flips on
n = 18/11, the ladder enters 400 cells and the gate refuses every one -- the LP's
own tolerance scale, and the clearest case yet for the gate as the only judge.

The count explains the measurement: at every row 4-120 the number of binding
constraints (contacts on their argmin axis plus active walls) exceeds `2n`, the
least over-determined row being n = 5 at +2, with n = 18 at +4. A flip relaxes
one pair and adds none, so it cannot open room in a frame that is over-determined
before the flip. Controls fire both ways: a loose 2x2 grid at 2.2 reports base
depth 1e-2 and one flipped branch seeds and gates; two unit squares at their
exact optimum (2.0) refuse the base and every flip.

What this closes: single-flip cells with free-set expansion at any open row
n <= 60. What it leaves: two-flip cells, a new contact (outside the cell space),
rows above 60, and the 675 rows above n = 324 that have no source. No row of the
table changed. Entry 34-FLIP-AND-FREE-SET.md.

## Run 72 — cubes in a cube: the extrusion question, answered by the LP and the gate

`declp`'s 3D analogue was built rather than argued (scripts/declp3.py): n
axis-parallel unit cubes in a cube, one declared separating axis per pair,
translations and the side L as variables, L minimised. The gate is exact and
stronger than the 2D one -- coordinates are rounded to 12 dp and read as
`Fraction`s, so penetration and side are rational arithmetic on the recorded
numbers and the verdict carries no tolerance constant.

The question: is the 3D optimum the extrusion of the delivered 2D row, or
strictly better? Two cubes in a box of side L < 2 must intersect in every axis,
so L(n) >= 2 for n >= 2, and the 2x2x2 grid gives 2 for n <= 8 -- the 3D optimum
for 2 <= n <= 8 is exactly 2. Against that: the 2D row needs 2.7071 at n = 5 and
3 at n = 6, 7, 8. So the extrusion is optimal at n = 2, 3, 4 only, and strictly
beaten from n = 5, by 2.7071 -> 2 and 3 -> 2. At n = 10, 12, 16, 20 the cube grid
(3) also beats the row (3.7071, 4, 4, 5). At n = 9 the two tie at 3 and L(9)
stays open in (2, 3].

The decisive detail is `desc(extr) = L2` on every row: the extrusion is rigid
under its own declared axes, so the improvement at n = 5-8 is a different
structure, not a polished copy. Exhaustive enumeration of all 6^C(n,2) declared
structures gives the best LP side 2.000000 for n = 2 (6 branches), 3 (216) and
4 (46,656), agreeing with the lemma; above n = 4 the enumeration is 6.0e7 at
n = 5, so no LP lower bound is claimed there and the larger rows are
constructions, not optima.

The degradation control (z pinned, x/y declared, must reproduce `declp`) caught
three defects before any result existed: the two containment constants, the
missing centring of states, and a saturated 2D reference window. Run 67's lesson
in a new place -- a copied constraint system drifts by a constant and still
looks like a certificate.

No row of the table changed; the 2D score is untouched. Entry
35-CUBES-IN-A-CUBE.md.

## Run 73 — n = 9, and then every n: the cube grid is optimal, the score is rotation

Run 72 left n = 9 open in (2, 3]. The route chosen was a big-M disjunctive MILP
over all 6^C(n,2) declared structures at once (declp3.py --milp). It closes n = 4
and n = 5 in ~9 s each, both grid-optimal to 1e-3, and at n = 9 (216 binaries,
36 tight equalities) it did not close: 60 s budget expired, and the 300 s command
cap killed the run. A solver's silence is not a theorem.

The theorem is nine lines. Cubes occupy [c-1/2, c+1/2] inside [0,L], so all
centres lie in a box of side L-1; two cubes are disjoint iff their centres differ
by >= 1 in some coordinate; and if L-1 < m for an integer m, splitting the centre
box into m^d sub-boxes of side (L-1)/m < 1 gives at most one centre per sub-box.
With m = floor(L-1)+1: n > k^d implies L >= k+1, which the k-grid attains. Hence
L_d(n) = ceil(n^(1/d)) for every n in every dimension -- L(9) = 3 exactly, and
there is no 3D ladder at all.

The same argument in 2D says axis-parallel squares can never beat ceil(sqrt n).
Checked against the delivered table, exactly: 447 rows are axis-aligned and all
447 sit at the grid (0 exceptions); 553 rows beat it and none is axis-aligned;
447 + 553 = 1000, so on this table containing a rotated square is *equivalent* to
beating the grid. The angles agree (pi/2 dominates with 66,445 squares, then
pi/4 with 11,731). Runs 65-71 spent four runs closing branch-flip cells; this is
why they had to fail -- on an aligned row no rearrangement of positions can ever
gain, by proof. The lever is the angle word, which is what 31 and 28 already say.

Housekeeping: the 46,656-branch n = 4 enumeration is now behind --exhaustive
(default run is seconds), and --selftest is an alias for --control. No row of the
table changed. Entry 36-CUBE-GRID-IS-OPTIMAL.md.

## Run 74 — the branch space at frozen angles: an exact leaf, an empty bound

Run 73 nominated a 2D branch-space MILP at frozen angles, "which would certify a
row optimal for its angle multiset instead of failing to improve it". It is
built (`bb2d.py`) and the nomination is closed negatively, with a measured
cause.

The model is exact, and that is the point: for two convex unit squares the
separating-axis theorem says non-overlap iff one of {u_i, v_i, u_j, v_j}
separates them, so "one (axis, sign) per pair plus a translation" is an
equivalence, not a relaxation -- unlike `declp`, whose verdict is only about the
declaration it was given. The B&B is ours: node LP with continuous branch
weights w (sum_a w_a = 1), tight big-M computed from the containment box, branch
on the least-integral pair, exact gate at every leaf.

The bound is empty. With w continuous a pair can put 1/8 on each of its four
axes and both signs, and the two signs cancel, so Delta c = 0 is feasible while
every branch is "paid for" by its own big-M. Measured: the root relaxation is
max_i 2h_i -- the largest square's own extent -- on every row (1.0 at n = 6, 9,
13; 1.414214 at n = 5, 10; 1.409216 at n = 11; 1.322876 at n = 18) against sides
of 2.7-4.8. The cheap alternative, dropping the undecided pairs, gives sqrt(2)
at every node. So B&B is enumeration: n = 2 and n = 3 close (7 and 111 nodes,
agreeing with all 4 and 64 structures enumerated exhaustively); n = 5, 6, 9, 10
do not close at 6,000 nodes, and the families are 8^4*4^6 = 16.8M and 8^9*4^36
~ 6.3e29. No row of the table is certified by it.

The leaf does work. `structure_lp` solves one complete structure with 2n+1
columns in ~1.5 ms, reproduces `declp`'s own optimum on the delivered structure
(differences +6.9e-8, +4.7e-8, +2.7e-8 at n = 5, 10, 18) and agrees with the
full leaf LP on the delivered structure and on a flip. `--flips k` therefore
closes a finite family exactly: every structure within k declared-branch changes
of the delivered one, each solved to its own minimum side. At k = 2 that is
87,767 structures over n = 5, 10, 11, 13, of which 9,179 have a different
optimum and 74,028 are not feasible inside L0+0.5; 0 improve, 0 are gated. The
nearest competitor is +2.36e-1 at n = 5, +4.04e-2 at n = 10, +4.48e-3 at n = 11
(the tightest neighbourhood in the table), +1.04e-2 at n = 18; n = 13 is
completely rigid (0 of 234 single and 0 of 27,261 double flips move). Of the
1,543 single flips only 322 change anything, so counting "tested" structures
without the moved denominator overstates this kind of search fivefold.

Two defects were caught by the degradation control and by nothing else: the w
columns were first placed at offs[p]+a instead of 2n+1+offs[p]+a, so the branch
weights overlapped the translation columns, and the translation box was derived
for [0, L] while the model's container is [-L/2, L/2]. Both made every leaf
infeasible.

Also this run: the dimension theorem is scoped to the axis-parallel class
everywhere it is stated (in 2D the n = 5 row beats ceil(sqrt n) by rotation,
2.707107 < 3, so the restriction is not pedantic); run 72's n = 5 and n = 10
"3D strictly better" verdicts are corrected -- a rotated row is not a cube
packing, `extrude_ok` is False there, and `desc(extr) = L2` was the descent
refusing an illegal start, not rigidity; and `declp3.py --milp` is retired (126
lines) because the counting argument subsumes it, it never closed n = 9, and its
relaxation is the same construction measured empty here.

No row of the table changed. Entry 37-ANGLE-FROZEN-BRANCH-SPACE.md.

## Run 75 — the n = 11 near-miss spent, and W1 started

Run 74 left a list. This run spends its cheapest item and starts its first, and
finds one instrument defect on the way.

**W4, the n = 11 near-miss, is one flip and a dead end.** The competitor that
`--flips 2` priced at 3.8815589 is reached by a *single* declared-branch change —
pair (7, 8), branch 3 (`i.v`, sign −1) to branch 0 (`i.u`, sign +1) — and the
k = 1 sweep had already reported the same number, so no pair of flips cooperates.
Certified through `finalize` and the gate the structure needs 3.881558957, i.e.
+4.475366e−3 over the record; its side, like the record's, is set by containment
rather than by a contact, so the flip is paid in spread. Nothing in the two-change
family gates below `L0 − 4e-8`, and the LP optimum cannot be beaten by a gate at
the same structure, so the margin cannot be spent. The row can only move by
changing its angle multiset. Recorded in `37` §9.

**The gate call was dead.** `--flips` and the B&B gated raw LP states; those carry
the LP's own 1e-9 shortfall in every pair, so the 12-dp gate reads it as
penetration and refuses at every side — the delivered row's own LP state included
(`pen 1.46e-9`). A genuine improvement would have been recorded as `False` and
dropped silently. Certification now goes `packlib.finalize` → `declp.gate`, with
`GAIN_MIN = 4e-8`, and control 5 pins the refusal and the certificate on both the
delivered structure and the near miss. All three ledgers regenerate identically
apart from their timing fields.

**W1 started: the seam offset is a parameter, and it is determined.**
`seam_offset.py` reads the n = 290 row — the table's only two-lattice atom, 2 × 25
tilted plus 240 upright — groups its tilted centres into frames by the 45°
residue, and then slides one frame along the seam by a declared set of 17 surd
shifts, bracketing the side and certifying in `Q(√2)`. The measured offset is
`Δ(x−y) = 18 − (25/2)√2 = 0.322330`, `Δ(x+y) = 0` exactly — not the `0.384808`
of `22` §3, which is twice one frame's `(x−y)` grid residue (correction in `38`
§2). Every shift costs exactly its own size (+1.767767e−1 at `√2/8`, +3.535534e−1
at `2√2/8`) and past `2√2/8` the atom does not pack inside `L0 + 4` at all: the
seam is tight, 0 certified gains. Controls: n = 226 groups to one frame and
reproduces its side; n = 290 at `s = 0` rebuilds the row with error 0.0; a
0.25-moved copy is refused. No row changed. Entries `37` §9 and
`38-SEAM-OFFSET.md`.

## Run 76 — what next, ranked: the row census and the frozen-angle certificate

Two runs of negatives left no ordered target list, so this run writes one (eight
entries, `39` §1) and starts the two cheapest. It also records where my own
proposal was wrong.

**The 675-row block is not one block.** `row_census.py` puts every row against the
strongest published floor (`max(area, Karakus)`) with no search. Of the 447 grid
rows, **60 cannot beat the grid at all** by arithmetic alone — `n = k²` by area,
`n = k²−1` by Karakus, which is exact there — and **26 of those 60 are above
n = 324**, where the record currently says nothing can be proved. The remaining
387 open grid rows split cleanly: above 324 every row with residue `m ≤ 20`
beats, and all **247** failures have `m ≥ 21`. So the block is 26 proved rows,
305+ rows that already beat, and 247 unattempted rows in one residue band — a
construction target, not a source problem. Control: no delivered row violates its
floor, all 553 beats included.

**Head does not rank candidates.** I proposed choosing rows by remaining head; it
sums to 6.295 over the open grid rows, forty times the 0.163635 gap, and all 553
beats have head ≥ 0.01 because the area/Karakus floors are weak. The ranking is
uninformative exactly where it was meant to be used. The usable output is the
residue split and the closed rows; recorded in `39` §2 rather than dropped.

**The delivered side is the frozen-angle optimum, 87 rows in.** `frozen_opt.py`
asks run 67's `k = n` question per row: with every square free and the delivered
declaration, does anything fit `L0 − 1e−6`? All **87 of 87** beating rows with
n ≤ 200 are refused, i.e. certified, in 27 s; run 67's n = 294 refusal reproduces
as a control. This is a statement about the declared axis, not about every branch
structure. No row changed. Entries `39-RANKED-NEXT.md`.

## Run 77 — the catalogue block certified, the band above it too, and one ledger

`39` priced item 2 as a five-minute slice; it turned out to be the whole block,
because only 150 of the 553 beats sit at n ≤ 324.

**150 of 150 — the entire catalogue block.** `frozen_opt.py` refused a demand of
`L0 − 1e−6` at every beating row with n ≤ 324: 0 candidates, 147 s. So at each of
those rows no translation of the delivered angles, at the delivered axis
declaration, fits below the delivered side. The cost is ~n² (63 rows above n = 200
cost 122.7 s, the 87 below cost 24.3 s; slowest row 4.75 s at n = 303).

**The first rows past the frontier refused too.** I expected slack in
325 ≤ n ≤ 400, where the residue band m ≥ 21 puts the delivered sides within
0.02–0.05 of the zero-waste ceiling: **41 of 41** certified in 228 s, union
**191 of 191**. The certificate is not a small-n artefact. `frozen_opt.json` now
accumulates slices, so a band probe cannot erase the block below it.

**One ledger, stamped.** `row_census.py` ingests the certificate and gives every
row one status: **60** closed by a published bound, **191** `opt@declared`, **362**
beat-open, **387** grid-open. Stamping exposed a definitional defect: at a closed
row the old `head` formula returned `(L − grid)/√n`, a positive "opportunity" where
a published bound forbids any gain. It was tiny (max 5.0e−10, at n = 4) but wrong;
`head` is now exactly 0 there, asserted for all 60 by control 4.

**Attribution of the 0.163635 measured to be impossible.** The most generous
conceivable total — zero-waste ceilings over the 387 open grid rows (7.005752) plus
the headroom on the 553 beats (15.022691) — is **22.028443, 135× the gap**;
restricted to `head` it is 21.005091, 128×. No bound this project holds localises
the gap, and control 5 asserts that inequality so the negative stays visible. Item
3's accounting half is dead; its bookkeeping half is now the census. No row changed.
Entries `40-BLOCK-AND-ONE-LEDGER.md`.

## Run 78 — a construction aimed at the band (no beats), and the exact side of every row

The band turned out to be a catalogue edge, not a geometric wall, which is what
made it attackable at all.

**What the 247 are.** Above n = 324 the open rows are contiguous in the residue m,
one block per k, and each block starts exactly one past that k's last record
(k=18: beats m ≤ 20, open 21..35 … k=31: beats m ≤ 37, open 38..39). Since packing
n squares at L packs n−1 at L, the band's first row per k is the easiest, so 14
attempts speak for 247 rows. At the mean gain of the 403 beats above 324
(0.008808), the band is worth 2.176 — and 19 rows at that quality would cover the
whole 0.163635 gap.

**The construction: extend the record by one square.** Each anchor's box already
beats the grid, so one free unit square inside `L = k+1 − 1e−6` would beat the
band's first row outright. Scanned at 1/16 over six orientations (0, 45°, and four
small Pythagorean tilts): **0 of 14** free, the best placement overlapping by
0.094–0.142 (mean 0.1196), the *same* margin at every orientation — the free space
is box-shaped, not a hole a tilt could enter — and **70 local LPs** (new square plus
30 neighbours free) all infeasible. **0 gate passes.** The largest empty square in
each record is 0.86–0.91 across: the records are jammed. The family is nested, so
this closes it for every band row of every k. It does not prove the rows optimal:
a tilted boundary layer *built* rather than extended is untouched, and that is now
the only item on the list with score in it.

**The exact side of every row.** `exact_sides.py` computes `L = A + B·√2/2` with
`Fraction` arithmetic, decides maxima by squaring (never a float), and searches the
ideal over denominators ≤ 24 and |B'| ≤ 12: **447 rows in ℚ** (every one exactly
`⌈√n⌉`), **100 in ℚ(√2)**, **4 Pythagorean**, and **449 not expressible** because
their angles are polished rather than constructed. n = 50 comes out `53/7`, the
value doc `19` decoded independently; n = 326 is `15 + 5√2/2` even though its
stored side is rational, which is why B has to be searched rather than read off the
walls. Exact arithmetic and `sqscore.extent` disagree on 0 of 551 rows (worst
1.03e−13); 25 rows have no ideal inside the declared box (residual up to 2.4e−4)
and are recorded as such. No row changed. Entries `41-BAND-ATTEMPT-AND-EXACT-SIDES.md`.

## Run 79 — the tilted boundary layer built from scratch: capacity `m ≤ 0`

Run 78 closed one cheap route into the band (no row is one square from the
records); this run builds the other and closes it too.

**What the layer is.** n = 326's cell map, read exactly: a (k+1)-grid with two
opposite corners cut away in a 45° diamond (85 cells) and two 5×5 blocks of 45°
squares on the rotated unit lattice laid in the cuts (50), net −35 squares for
−0.4645 of side, at `15 + (5/2)√2`. Two structural facts: a 45° block's bounding
box is `√2 j` for `j²` squares, and a unit square's width is ≥ 1 in every
direction, so a seam of fractional width holds nothing — the tilt must be a whole
block traded against grid cells.

**Built and gated.** `layer_construct.py` generates that layer from `(j, delta,
sx, sy)` — trimmed axis grid plus two `j×j` rotated blocks at opposite corners —
and certifies through `packlib.finalize` then `declp.gate` at tol 0. Swept over
`j ≤ 8`, twelve deltas and a 5×5 offset grid, 24 gate calls per row: **0 of 14**.
The best gated build is the plain k×k grid at side k (`m_cap = 0`); with one
diamond or more it is `k² − 2`. **Capacity `m ≤ 0` at every k, against a band
requirement of m ≥ 21–38.**

**Why it loses, with the number.** At the n=326 record's own side the clean build
carries 290 where the plain grid carries 324 and the polished record 326: a j=5
diamond displaces ≈ 84 cells and returns 50, net −34. On an integer grid the
diamond trade is negative by area at every j. The table's 54 clean records at
m ≤ 13 are *polished* — fractional shifts, which is why their sides are
`A + B√2/2` with non-integer A (`15 + 5√2/2`, `13 + 4√2`, `k + √2/2`,
`467/17 − 11√2/2`) — and the menu of those families tops out at **m = 13 at any
k**, while the band starts at 21. No row changed. Entries
`42-LAYER-FROM-SCRATCH.md`.

## Run 80 — every solve we hold: no slack in a row, and the table is sixty slacks

Asked whether any solve we hold can be refined slightly further (not the ones
proven optimal), and whether a cascade family planner would propagate it.

**Refinement: 0 of 553.** Only 191 beating rows had ever been shrink-tested (run
77, a refusal at eps = 1e-6, which says nothing below a micro-unit); the 362
above n = 400 were untested because the global LP is dense and O(n²).
`refine_cascade.py` runs `declp.solve`'s formulation restricted to a radius where
pairs can still bind, frees the whole **wall ring** (every extreme-edge square
plus its 1.3-neighbourhood, cap 200, never hit), and walks a demand ladder from
1e-2 down to 1e-7, finalizing and gating every accepted round. All 553 refuse —
every beating row is locally wall-pinned at frozen angles. Controls: the local LP
agrees with `declp.solve` on feasibility; a rigid 5×5 grid refuses; a wall
loosened by +0.02 is put back in two rounds; the raw LP state is refused by the
gate and the finalized one accepted; the cascade arithmetic matches a hand sum.

**Cascade: the channel is already applied.** Against the *causal* class leader
(a larger row cannot serve a smaller one), **969 of 969** non-square rows sit
exactly at their residue class's chain value; 0 are open at 1e-8. The 25 rows
that look open at 1e-9 are `finalize`'s own 2e-9 scale, margin and not slack —
the same 25 run 42 saw from the stale table, now exact.

**So the table is a 60-parameter object**, `total = Σ_r Σ_k (k + δ*(r))/√n − 1000`
with `d(total)/dδ*(r) = W(r)`, `W(1) = 3.6453` over 31 rows. A class leader's
refinement propagates by the chain translation to its whole class, worth Δ·W(r)
— the leverage the user's hypothesis predicted, and exactly why the null result
matters: there is nothing to propagate. Only the 60 leaders can matter, and the
23 classes still at δ = 1 are the band's residues from runs 78–79. Left open and
named: rotation-enabled refinement (the LP freezes angles) and margin mining
(~1e-7 total, spends the 2e-9 rounding margin; not taken). No row changed. Entries
`43-NO-SLACK-SIXTY-SLACKS.md`.

## Run 81 — the space around each band anchor, over all orientations

Asked for the reverse of run 78's placement question: what is the largest empty
square in each block's last record, at any orientation, and is the deficit to
fitting another unit square uniform in orientation or only a right-angle artefact.

**The instrument.** `space_around.py` writes the largest square centred at a
point p and rotated by θ in closed form — containment, then four SAT axes per
packed square, each an affine bound on the side — so `s(p, θ)` is exact and
cheap; only the maximum over p is searched (covering grid, local subgrid on the
sharp peaks, pattern search to 1e-10), and every reported value is re-checked by
the same closed form and by an independent vertex-projection SAT. Five controls:
two unit squares in a 2-box give exactly 1; a rigid 10×10 grid gives 0; a holed
grid gives exactly 1 and gates at L = 8 + 1e-6; a 0.4 strip gives 0.4 at 0° and
0.4/√2 at 45°; and 729 placements of a mixed-angle state agree with the
vertex SAT.

**The answer.** Fourteen anchors (n = k² + M(k)), three boxes each, 17
orientations over 0..45°: the largest empty square is **0.695 to 0.807** of a
unit (mean 0.748), and the maximum is at **0° in all 42 states**. At 45° it
falls to 0.569–0.632, so tilt costs 0.115–0.176 of side (mean 0.144). The
deficit to one more unit square is therefore **0.193–0.305**, not ~0.1, and it
is not a right-angle artefact: the free space is rectangular and rotating the
candidate only makes it harder to fit. Moving the record in the larger beating
box (corner or centred) changes the answer by ≤ 0.003, so the bottleneck is the
interior of the layer. **0 of 42 states reaches 1, so nothing gates and no row
changed.**

**A correction, found on the way.** Run 78's scan required a separation of `1.0`
on the *packed* square's axes; a candidate tilted by θ needs `0.5k + 0.5` there
(k = |cos θ| + |sin θ| ≤ √2), so at a tilt its recorded overlap was too small and
"largest empty square = 1 − margin" (0.86–0.91) was an over-estimate. The verdict
is untouched — that scan was optimistic and still found no placement — but doc 41
now carries the correction. Left open: `s_max` is a verified achievable side, not
a proven maximum (dense 0.05-grid re-checks agree to ≤ 2e-5), and everything here
freezes the record; the measured deficit is the target a rearranged layer would
have to buy, not a route. Entries `44-SPACE-AROUND.md`.

## Run 82 — the same space, certified; and the initial placing varied

Two follow-ups to run 81: turn "achieved" into "proved with a gap", and see what
a different initial placing does to the numbers.

**Two independent upper bounds, both proved.** (a) A fitting square contains its
inscribed disk, so `s <= 2 c(p)` for the clearance `c`, hence
`s_max <= 2 max_p c(p)`; `c` is 1-Lipschitz, so a covering-grid branch and bound
prunes against the achieved side and certifies the maximum clearance from above.
(b) A square at angle θ contains an axis-aligned square of side
`s/(cos θ + sin θ)`, so `s <= √2 M(0)`; `s(p, 0)` is 2-Lipschitz, so a quadtree
certifies the axis-aligned maximum `M(0)` — at every anchor to **1e-4**. The
reported upper side is the smaller of the two; the disk bound won in all 42
states.

**The intervals.** Achieved 0.695–0.807, certified upper 0.788–0.886, gap
**0.071–0.098** per anchor (mean 0.088); `M(0)` equals the achieved global value
at all 14. The largest upper side over all 42 states is **0.8869 < 1**, so **no
unit square fits at any orientation** — proved, with at least 0.113 of side to
spare. The gap is bound looseness, not search error: the disk bound is exact only
in a strip and overstates the side by up to 69% at a corner, which control 6
pins exactly (0.4686 certified against a true 0.4 on a 0.4 strip).

**The initial placing, varied.** `--blocks b` splits the box into `b × b`
sub-blocks searched independently. With the same budget this is a resolution
lever: one global grid at 0.6 spacing loses 0.13 at k = 27 and k = 31 and 0.055
at k = 24; `b = 2` and `b = 4` recover all of them, and the winning block is
always in the upper half (the pocket sits on the boundary layer). It also
**corrected an anchor**: k = 29 is 0.736113, not 0.71218, verified exactly and
certified afresh (gap 0.0714; deficit 0.264 instead of 0.288). One honest cost:
at k = 23, `b = 4` gives 0.75268 against 0.75290, because a pocket on a block
boundary is split.

Left open and named: the certificate brackets the global maximum but does not
prove it is at 0° (the disk bound has no orientation in it); a tight value needs
an orientation-aware bound. No row changed. Entries `45-CERTIFIED-SPACE.md`.

## Run 83 — the mixed-field grammar: 0° and 45° as sentences, and the seam's exact price

**The question this run is built around.** The lattice perspective works up to a
point and then stops, and the reason is one sentence: `√2` is irrational, so no
scale and no symmetry label can make a 45° pose satisfy an integer lattice
predicate. That is a theorem about the predicate, and this run treats it as the
object of study: the alphabet is lifted one step to ℚ(√2), where the 0° and 45°
words are both legal and their seam is measurable in the same exact arithmetic.
Doc `19` §5 is corrected accordingly — the ladder's third rung is recorded there as
an interface measurement and its constructive lift, not as an anti-pattern.

**The arithmetic.** `scripts/qsqrt2.py` is `a + b√2` over `Fraction`, with the sign
decided by `a²` versus `2b²` in the mixed cases (no tie exists), so a contact is
exactly 0. The gate is the SAT predicate over the field: separated iff some axis
`q` of either square has `|d·q| >= 1/2 + ext_other(q)`, and the container side is a
field element, so "beats the grid" is a field comparison. Controls: 14,640 signs
against 70-digit `Decimal`; a 3×3 grid with 20 exact contacts (12 edge + 8 corner)
at `L = 3`; **274** states where the exact gate and `packlib.verify` agree, each at
least 1e-3 from contact; two overlaps refused with exactly `-1` and `-1/2`.

**Seven sentences, certified** (`scripts/mixed_field.py`, 6 controls):
the 45° pair at `1 + 3/4√2`; the `t = 1/2` pair at `72/35`; the `t = 1/5` pair at
`450/221`; the **corner glue** — four 0° squares in the corners, one tilted square
between them — at `2 + 1/2√2 = 2.707107` with **four exact contacts**, five squares
against the grid's 3 (gain 0.292893, exact density `(90 - 40√2)/49 = 0.682275`),
and at `19/7` for `t = 1/2` and `t = 1/3`; the `t = 1/5` glue at `47/17`; and the
ring nine at `2 + √2 = 3.414214`. Every side is the tight side of its family:
1e-3 less is refused, all seven.

**The seam law.** For the corner glue `L(θ) = 2 + 1/(cos+sin)`, and
`(cos+sin)² = 1 + sin 2θ <= 2` with equality only at 45°, so the 45° word is the
unique cheapest bridge in the family and every rational tilt pays an exact tax:
`5/7 - 1/2√2` for `t = 1/2` and `1/3`, `13/17 - 1/2√2` for `1/5`,
`25/31 - 1/2√2` for `1/7`. **The minimal glue word is one tilted square and it
couples four 0° squares at once** — four diagonal seams, each exactly tight. The
honest negative sits next to it: a diamond bridges a seam but cannot replace a
square, because the 3×3 ring around one needs `2 + √2` against the grid's 3.

**The modulator.** A first-order ΔΣ carrier with rational step `1/1000` on the
exact coordinates: the running average converges like `1/(M N)` (4.5e-4 → 1.9e-8
over `N = 1..10^4`) and the sentence does not. One rung of five is legal, and only
at a side larger by 1.9e-8; every refused rung is an overlap at the exact side or
below it. The irrational object exists in the discrete machine as the pair
`(a, b)`; the stream is its bounded shadow, and the bound is measured.

**The escalation, exactly.** At `N = 2` the shallowest tilt tested wins among the
words (`t = 1/7`, `1568/775`) and all words lose to the axis pair at 2; at `N = 5`
the 45° glue wins, with `t = 1/2` behind by `5/7 - 1/2√2`. The rational words have
a finite integral model (scale 70, 442, 1550); the 45° word has none, for the field
reason — which is why the second coordinate `b` is the label no scale can supply.

**The census.** 447 of 1000 delivered rows are exactly the 0° word (the 447 sides
in ℚ), 100 are the 45° word up to a 4.5e-13 rad decimal, 2 mix words, and **451 use
no word at all**. A lifted grammar cannot retrofit a decimal table; it has to
build — and 447 rows are already sentences of it. No row changed. Entries
`46-MIXED-FIELD.md`.

## Run 84 — the lift, the exact carrier, and the seam production rules

**What changed in the instruments, not in the table.** Run 83 measured the mixed
field; this run makes its three open pieces exact. `scripts/qsqrt2.py` gains a
symbolic reconstructor (`recover_side`, `recover_point`, `lift_sentence`, 10
controls) and `scripts/mixed_field.py` is rewritten around an exact carrier, the
seam production rules and a budgeted lift (14 controls). Ledgers
`workspace/push/uplift.json` (new; one record per mixed row) and
`workspace/push/mixed_field.json`. **No row changed, no score claimed,
`submission.csv` untouched.**

**Upgrade 1 — the symbolic perception lifter.** Given a decimal sentence and its
words, the lifter recovers the exact ℚ(√2) state: the box side by height-bounded
rational basis recovery (`a + b√2`, `b = num/den` for `den <= 8`, three stages so
that a row with side `3 + 4/3√2` is visible), the boundary layer by wall anchoring,
the rest by contact peeling — two independent equations at a time, 2×2 Cramer over
the field — and the squares the contact graph does not pin by coordinate-height
recovery on the row's own lattice denominator. The decimals only choose the
topology; every returned number is exact and `gate` decides. One fix is now a
control: the link list is directed (`i -> j` with `-sgn`, `j -> i` with `+sgn`);
reading both ends with one sign mirrors every placement built from it.

Measured on the 100 mixed rows (n = 5..974): **97 lifted, gate clearance exactly 0
on all 97, 0 violations, 127,837 certified contacts over 37,260 squares (9,003 of
them 45°), 26,024 centres by peel and 5,618 by recovery, and all 97 sides in
ℚ(√2) \ ℚ.** The three that do not lift are named: n = 51 and n = 295 have sides
that no small-height `a + b√2` fits — the residual falls as the coefficient bound
widens (2.74e-5 → 1.81e-5 → 1.13e-6 for n = 51) or stays flat at 1.33e-5 (n = 295),
and 1e-7 is far outside both — and n = 126 is one coordinate short (124/126
placed). **The 100 decimal shadows are 97 exact
sentences and 3 float artefacts** — the census line of `46` §6 is now a measured
split, and every one of the 97 sides being irrational is that section's obstruction
restated on the rows themselves.

**Upgrade 2 — the pure-algebraic ΔΣ carrier.** The accumulator is a field element,
the quantizer is the exact floor (`grid_round(z, M) = floor_q2(zM + 1/2)/M`), and
no `float()` exists in the carrier, the state, the Pell substitution, the seam
builder or the quantizer — control 4 walks the *bytecode*, because a source grep
trips over the docstrings. Two ladders against the gate: ΔΣ at `M = 1000` over
`N = 1..2000` is legal at **2 of 11** rungs (only at sides above the exact one, in
a stroboscopic pattern: the verdict is the sign of the bbox-defining coordinate's
quantization error); the Pell substitution `√2 -> p/q` is legal at **6 of 12**
convergents, and that ladder now has a closed form — the corners map to `1/2` and
`3/2 + r/2`, so the side is exactly `2 + r/2` and

    side excess = (r − √2)/2,        gate ⟺ r >= √2,

which proves the alternation for every rational `r` instead of tabulating twelve
residuals. **A rational carrier converges to the sentence and never returns it**;
legality is a half-line and the exact sentence is its endpoint, reached only by the
pair `(a, b)`.

**Upgrade 3 — the seam production rules.** `S(k, m)`: four `k × k` axis blocks in
the corners and an `m`-diamond 45° strip on the anti-diagonal (`k = 1, m = 1` is
the run-83 corner glue). Closed forms, exact:

    side        L(k, m) = 2k + m√2/2
    count       N(k, m) = 4k² + m
    void        V(k, m) = L² − N = 2km√2 + m²/2 − m
    side cost   L(k, m) − 2k = m√2/2
    gain        ⌈√N⌉ − L = 1 − m√2/2

The seam has no slack parameter: consecutive diamonds are `1/√2` apart, which is
exactly a 45° square's axis extent `√2/2`, so every consecutive pair is a contact
and the strip's band width is `√2` with zigzag amplitude `√2/2`. **54/54 certified**
for `k = 2..10`, `m = 1..6`: gate yes at the closed-form side, no at `L − 1e-9`.
`gain = 1 − m√2/2` changes sign at `m = √2`, so a single diamond is a strict
improvement over the plain `(2k+1)²` grid at `4k²+1` squares for **every** block
size, while `m >= 2` loses (the strip's void grows in `m` twice over). It is a
proved grammar for a family the delivered table already dominates (by 0.03–0.17 of
side at n = 17, 37, 65, 101, 325, 401), so it changes no row — which is what it was
asked to be: the general form of the corner glue with the price written in `(k, m)`,
instead of a patch aimed at one doomed `n`.

**Honest negatives, stated.** A rational carrier cannot certify the irrational
sentence, and the gap is now a closed form rather than a residual table. Three of
the 100 rows are not ℚ(√2) sentences at all. `S(k, m)` is proved minimal only
within its own contact structure, and it is dominated on the table. No row changed.

Entries `47-LIFT-CARRIER-SEAM.md`; `46` §4 carries a supersession note and §6 the
lift's measured split; records `31`–`47`.

## Run 85 — the field tower, the wheel engine, and a second domain

**What this run is.** Run 84 left three things domain-specific: the ring logic
lived inside ℚ(√2), the declared-law wheel pattern lived inside packing, and the
reconstruction's fallback was a per-coordinate height search. This run extracts the
first two, replaces the third, and uses them to close the census.
`scripts/exact_field.py` (7 controls) and `scripts/glm_wheels.py` (12 controls) are
new; `qsqrt2` and `mixed_field` keep their 10 + 14 controls unchanged. Ledgers
`workspace/push/glm_wheels.json`, `q_census.json`, `outlier_probe.json`.
**No row changed, no score claimed, `submission.csv` untouched.**

**The tower.** `exact_field` is Z, Q, Q(√d) for any square-free d, and rational
t-basis points, with every decision derived from one `sign()`: comparisons are the
sign of a difference, `floor` is a bisection on sign tests inside an exact bracket,
`ceil = −floor(−z)`, and the mixed sign cases reduce to `a²` vs `d b²` (no nonzero
rational solution, since d is square-free). 1,400 signs across d = 2,3,5,6,7,10,13
agree with 70-digit `Decimal`; 600 floors satisfy `k ≤ z < k+1`. `qsqrt2.Q2` is now
`Quad` with d = 2; the API is unchanged and every sampled lift verdict is identical.

**The audit, as a deliverable.** `no_float_calls`/`audit_module` walk **code
objects** — source text cannot fake a pass — and the audit is itself tested against
a planted `float(z) > 0`. It exempts exactly three declared things: display
(`__float__`, `decimal`), the self-test (which plants the offender), and
`float_state` (which feeds `packlib` as an independent float-side witness). Run-85
audit: **145 decision functions across the three instruments, 0 naming float.**

**The engine.** A domain registers an alphabet (atomic words with exact measure and
extent), five syntax slots — `Tile`, `Frame`, `Strip`, `Glue`, `SymmetryFold` — with
closed-form laws and exact builders, and a witness suite. `Wheel.spin` only
enumerates declared cells, takes a `Refusal` with a named law, runs every witness,
and records the verdict; `Engine` holds domains and contains no geometry. Every
claim must pass **four** witnesses of different kinds: the exact gate, a topological
witness (contact graph / factor complexity), a conservation identity, and an
independent 70-digit `Decimal` recomputation whose signs must equal the exact ones
(control 10 shows it rejecting a claim off by 1e-9).

**Spatial geometry.** 28 cells, **25 certified**, 3 refused by
`strip_needs_diamond` (S(k,0) is the plain 2k grid: no seam). The closed-form
families: grids `k²` at k; pockets `4k²+1` at `2k + 1/2√2` (n = 5 at k = 1);
strips `4k²+m` at `2k + m√2/2`; rational-t glues at `19/7`, `47/17`; and the
diagonal fold, whose law is that N and L are invariant. Gain is `1 − m√2/2`, so only
m = 1 wins. **n = 10 and n = 40 are registered as atoms, not as closed-form cells** —
their lifted sentences are certified with all four witnesses but neither is
`4k² + m`, and a ladder covering them is deferred rather than fitted.

**Sturmian sequences — the second domain.** The same engine, the same slots, nothing
geometric: mechanical words over an exact slope, rotation frames, orbit windows,
consecutive-window glues and reversals. **6 of 7 cells certified**; the refusal is
the point — slope 1/2 is refused by `not_sturmian` with `p(2) = 2 ≠ 3`, because a
rational slope is periodic and periodicity is exactly the failure of `p(m) = m+1`.
The certified cells carry `√2` in their weight laws (`18 − 5√2`, `15 − 3√2`). The
coboundary law had to be corrected during the run: `∂(uv) = ∂u ⊕ ∂v` is **false**;
the seam-aware identity is `∂(uv) = ∂u ⊕ (u₋₁ ⊕ v₀) ⊕ ∂v`.

**The census, and a correction to run 84.** All **447** pure-Q rows are certified at
clearance exactly 0 with side exactly `⌈√n⌉` — 419,281 exact contacts over 205,282
squares, 136 rows certified by the exact gate and 311 by an exact lattice lemma
(distinct half-integer centres in an integer box ⟹ separated by ≥ 1 on some axis,
which is the SAT condition for this word), the two paths agreeing wherever both run.
And run 84's "3 float artefacts" was wrong for two of the three: `recover_side`
allowed `b` denominator 3 while forcing `a` onto 1/8 and 1/64 grids, and both n = 51
and n = 295 have sides with third-denominators — `16/3 + 5/3√2` and
`22/3 + 22/3√2`. With the search fixed the mixed lift is **99/100** (128,895
contacts over 37,606 squares, 9,180 tilted, 26,016 peeled + 5,795 recovered, all at
clearance 0), and the only failure is n = 126, where 125 of 126 centres lie in the
field and one 45° square's coordinate is off every small-height lattice tested. The
probe across square-free d ≤ 21 finds ℚ(√2) for all three rows and no other field.

**The exact 2D cage.** The per-coordinate height fallback is replaced by a joint
object: lattice candidates within 1e-7 of each stored coordinate, filtered by the
box and by the exact SAT predicate against every placed square, returned canonically
(nearest, ties lexicographic), with an empty cage returning nothing. It recovers the
freed square of S(2,1) exactly and is what refuses n = 126's square 120 rather than
proposing a value that would fail the gate.

**Deferred, and named.** A closed-form ladder covering n = 10 and n = 40 from their
lifted states; a resolution of n = 126's single square; and a third domain (lattice
shells in ℚ(√d), or the parity-coboundary complex as a domain rather than a witness)
to test "domain-agnostic" harder than two domains can.

Entries `48-FIELD-TOWER-AND-WHEELS.md`; `47` §1.4 carries the correction note;
records `31`–`48`.

## Run 86 — a third domain, an induction that failed, a complete field census

**What this run is.** Three of run 85's open items, taken in order: register a third,
structurally distinct domain on the same wheel engine; try to promote the lifted atoms
(n = 5, 10, 40) from atoms into closed-form families; and close n = 126 plus classify
every remaining row. One of the three produced a negative, and the negative is the
result. **No row changed, no score claimed, `submission.csv` untouched.**

**Third domain: lattice shells.** `scripts/lattice_shells.py` registers `Z^d`, `D4` and
`E8` on the same engine with no arithmetic in common with the packing domain: vectors
are held *doubled* (a point of (1/2)Z^d is a tuple of ints `y` meaning y/2), so norms
are `sum(y*y)/4`, inner products integer sums, and theta coefficients exact counts.
The five slots get new meanings — `Tile` = a shell, `Frame` = the minimal shell and its
kissing graph, `Strip` = the ball as annuli, `Glue` = a direct sum, `SymmetryFold` =
`v -> -v` — and the witnesses are exact-norm, kissing-topology, theta-conservation and
an independent 70-digit Decimal recomputation. Theta series are computed, not looked
up: Z^2 1,4,4,0,4,8,0; Z^3 1,6,12,8,6,24,24; Z^4 1,8,24,32,24,48,96; D4
1,0,24,0,24,0,96; E8 1,0,240,0,2160, with kissing numbers 4/24/240 and root degrees
8/56 (Z^2 has no root graph). The wheel spins **24 of 28 cells certified**, and the
four refusals are laws: `empty_shell` for D4 at m = 3 and E8 at m = 1 (even lattices,
odd norm), `rank_budget` for Z^2 (+) E8 (rank 10) and Z^4 (+) E8 (rank 12).
`theta(A (+) B) = theta(A)*theta(B)` is checked cell by cell: Z^2 (+) D4 enumerates
(1,4,28,96,124), equal to the convolution of the summands' theta series at every m.

**Friction, recorded rather than smoothed.** Four places where the engine was only
*conventionally* domain-agnostic: (1) a real bug — running `glm_wheels.py` as a script
makes it `__main__`, so a domain module importing it gets a second module object with
different `Claim`/`Refusal` classes and `except Refusal` silently fails; fixed with one
`sys.modules.setdefault` line; (2) `Wheel.spin`'s row schema is packing-shaped (it
reads `n`, `laws["extent"]`, `meta["beats"]/["gain"]`); (3) `DecimalWitness` assumes a
`Quad` scalar, so the lattice domain needed its own Decimal witness even though the
witness *protocol* generalized; (4) "four witnesses" is per family — the kissing
witness applies only to `Frame`/`Atom`, so a `Glue` cell has three kinds of evidence,
and control 16 asserts three rather than pretending otherwise.

**The induction, and why it failed.** `scripts/grammar_induction.py` asks one exact
question: is a lifted atom a composition of the declared vocabulary? A template occurs
iff one of the five isometries of the unit square — identity, the two axis
reflections, the diagonal reflection, a quarter turn — carries its centres *and its
words* into the state under a single translation; a cover is a set of disjoint
occurrences; only an exact cover counts. Over 45 states (the three atoms plus every
related lifted row that lifts inside the budget) and 13 templates, the answer is
**1 exact decomposition in 45** — n = 5 via `Pocket1`, which is the closed form we
already had and is the same sentence as the atom. `Strip2,1` and `Glue1/2` occur in
zero states; `Pocket1`/`Fold1` occur only in n = 5 itself. What the search does show is
precise: the best cover is always `Tile1` and it covers *exactly the axis squares* —
n = 10 8/10 (2 diamonds), n = 40 24/40 (16 diamonds), n = 19 11/19, n = 26 17/26,
n = 27 22/27, mean 0.7324 — and n = 40 additionally contains four exact 2x2 `Tile2`
blocks (16 squares). So the atoms are irreducible over the *families* while being
trivially decomposable over the *alphabet* (Tile (+) diamond, N = a + d). The missing
piece is named: a diamond-placement primitive, because `Pocket` and `Strip` embed
diamonds only in their own fixed patterns and these rows tile irregular diamond sets.

**n = 126 closes on a distinction.** The lift places 124 squares and *recovers square 98
exactly* as `(5 - 2 sqrt2, 19/2)` — height 2, missed before because its neighbour
needed a third-denominator component — leaving square 120. That square touches exactly
two squares and both contacts constrain the *same* SAT axis, so the two equations are
identical: `y - x = 11/2 + (5/2) sqrt2`, rank 1. The stored pose satisfies it to
1.5e-9, and the exact feasible set on that line is a segment
`x in [1.3357864376269049, 1.3713203435596426]` of width 0.0355339059, with the left
end bound by partner 109 and the right end by 98. The cage at tolerance 1e-7 and 1e-4 is
**empty** (the stored coordinate is not a small-height field element), but the cage at
large tolerance contains **173** Q(sqrt2) placements at clearance 0 (denominators
<= 32, heights <= 8), the nearest at `x = 43/32`, L1 distance 8.2e-3. The honest ledger
is therefore two numbers: **99/100 poses lifted exactly**, and **100/100 rows whose
contact topology has a Q(sqrt2) realisation**. They are different claims and must not
be merged.

**The 1,000-row field census.** `scripts/field_triage.py` gives every row one exact
class, with 70-digit Decimal trigonometry (Taylor series, exact-precision range
reduction, no float), a continued-fraction test for rational `t = tan(theta/2)` with a
declared 1e-12 residual, and the exact `recover_scalar` side test on a deliberately
small lattice (denominators <= 8, height <= 4). Result: **447** grid, **99** Q(sqrt2)
pose, **18** Q(sqrt2) side (including n = 126 at `15/2 + 3 sqrt2`), **5** Q(sqrt7) side
(n = 18 at `7/2 + sqrt7/2`, then 53, 151, 234, 747), **3** Q(sqrt5) side (n = 335, 373,
454 at `99/8 + 23/8 sqrt5` and neighbours), **4** rational-t (n = 50, 171, 198 with t
denominators <= 3; n = 230 with <= 7) and **424** continuous. The 26 side-field rows are
the new residue: exact boxes, no rotation argument, no wheel cell.

**Deferred, and named.** A diamond-placement primitive with the induction search as its
acceptance test; a Q(sqrt7) wheel for the side-field rows (a one-parameter change to
the same engine); a fourth domain as the next stress test. Entries
`49-THIRD-DOMAIN-AND-FIELD-CENSUS.md`; records `31`–`49`.

---

## Run 87 — one contract, a cage without monkeypatching, and the diamond primitive

**What was asked.** Three items left open by doc 49, with the table, `submission.csv`
and the root whiteboard untouched: generalise the engine's schema and witness
contracts; fold run 86's n = 126 probe into `qsqrt2.py` as a mode with a permanent
control; build the diamond-placement primitive and pass the induction acceptance test.

**The contract.** `Wheel.spin` no longer writes `n`, `extent`, `gain`. It writes
**size**, **measure**, **invariant** and a witness count; `Claim.n` is a read-only
alias so no builder changed. Witness suites are declared per family
(`Witness.families`) and filtered by one `Domain.suite(claim)`; only `KissingWitness`
scopes itself, and now it says so itself instead of relying on the wheel's ordering.
One `DecimalWitness` with a per-domain `scalar` (a `Quad` of any `d`, a `Fraction`, an
`int`, a `Decimal`) replaces the packing-only 70-digit witness. The result is one
table for three domains — 28/31 spatial, 6/7 sequence, 24/28 lattice certified — with
`w` = 4 or 3 per row, and 17 controls passing. The friction is gone at the level it
was described: nothing inside the wheel, the suite or the Decimal witness knows what
a square is.

**The cage.** `qsqrt2.cage_segment(state, words, pos, L, j)` derives the rank, the
contact law, the feasible segment and the `Q(sqrt2)` enumeration from the state
alone — no typed bounds, no spy, no monkeypatch. `lift_sentence` returns `pos` and
`lo` so the state can be read. For n = 126 it reports rank 1, law
`y - x = 11/2 + 5/2 sqrt2`, the segment `x in [1.3357864, 1.3713203]` (width
0.0355339) and the nearest placement `x = 43/32` at L1 8.2e-3, which passes the exact
gate at clearance 0.

**And a correction.** The permanent control asserts the cage holds **4** `Q(sqrt2)`
placements, not 173, and asserts the 173 separately under `legacy=True`. Run 86's
number counted candidates whose *rational part* fell in the band — a `Q(sqrt2)` value
was filtered by `x.a` — and its box test checked `y` containment but not `x`, so
squares parked outside the container were admitted and the exact gate, which only
asks for pairwise separation, passed them. The legacy switch keeps that number
reproducible so the correction cannot be buried. The scientific conclusion is
unchanged: n = 126 is an off-lattice pose with on-lattice topology.

**The diamond.** `DiamondField` declares `cells` (a bent grid, or explicit axis
centres) and `slots`; the insertion rule drops colliding axis cells and derives L, the
void, the gain and the contact graph. The acceptance test is exact in all three cases:
n = 10 (8 axis + 2 diamonds, 8 of 16 axis cells dropped, `L = 3 + 1/2 sqrt2`), n = 19
(11 + 8, `L = 3 + 4/3 sqrt2`) and n = 40 (24 + 16, `L = 4 + 2 sqrt2`) — 10/10, 19/19,
40/40 covered, every field identical to its Atom cell with L reproduced. Three
`DiamondField` cells are certified on the spatial wheel. Honest limits: n = 19 and
n = 40 list their axis cells explicitly because those sets are not product grids, and
`strip_needs_diamond` still fires for `S(k, 0)` because the Strip builder does not yet
consume a field.

**Verification.** `glm_wheels --selftest` 17/17; `qsqrt2 --selftest` 11/11;
`grammar_induction --selftest` 3/3; `lattice_shells` via the wheel; float audit
**174 functions, 0 offenders**; `record_guard.py` OK. No row changed.

Entries `50-ENGINE-CONTRACT-AND-DIAMOND.md`; records `31`-`50`.

---

## Run 88 — the strip as a field, and cells from run parameters

**What was asked.** Close doc 50's first two limits: wire the Strip builder to consume a
DiamondField so `S(k,0)` is no longer refused as `strip_needs_diamond`, and generate
n = 19 / n = 40's axis cell sets from a declared cell algebra instead of explicit lists,
with every control and the float audit green.

**The strip.** `p_strip(k, m)` no longer refuses at m = 0. It assembles from
`strip_field(k, m)`: two k-runs per axis separated by a seam of width `m*sqrt2/2`, plus m
slots on the anti-diagonal at `(k + (2i+1)sqrt2/4, k + (2(m-1-i)+1)sqrt2/4)`. At m = 0
the seam width is 0, the slot list is empty and the carrier is the plain 2k grid, so the
cell certifies with N = 4k^2, L = 2k and **gain 0** — the honest statement that an empty
seam buys nothing. The spatial wheel is therefore **31/31 certified, 0 refused**: the
packing domain's last three refusals are gone because the thing they said was missing now
exists. Control 19 pins `S(k,0)` to `p_grid(2k)` (same cells, same L, gain 0, k = 1..4)
and checks `S(k,m)` against the run-84 sentence for m >= 1; control 5 was rewritten,
since "the wheel must have at least one refused cell" is no longer true — it now asserts
that no spatial cell refuses and exercises every refusal law on a constructed cell
(`degenerate_cell`, `negative_seam`, `unknown_field`, `no_diamond`,
`declaration_overlaps`), with the other two wheels still refusing by `not_sturmian`,
`empty_shell` and `rank_budget`. The mechanism is tested harder than before.

**The algebra.** Run 87's claim that n19 and n40 "are not product grids" was wrong. Tested
against their slot lists, both carriers are exactly a product minus collisions: n19 with
X = {1/2,3/2} u {1/2+a,3/2+a,5/2+a}, Y = {1/2,3/2,5/2} u {3/2+a,5/2+a} (a = 4/3 sqrt2),
carrier 25 -> 11 cells; n40 with X = Y = {1/2,3/2,5/2} u {3/2+2sqrt2,5/2+2sqrt2,
7/2+2sqrt2}, carrier 36 -> 24. A field is now two short run lists plus its slots, where a
run is `(start, step, count)` in Q(sqrt2) and the carrier is the product of the two
skeletons; run 87's "bent grid" is the two-run case. Control 18 compares the generated
cells against the run-87 census cell by cell (8/11/24, all equal), and refuses to pass if
a field needs more than two runs per axis. The drop counts move in the honest direction —
n19 0 -> 14, n40 0 -> 12 — because the carriers are now full products and the insertion
rule does the trimming; N, L, void and contacts are identical to run 87 and the induction
acceptance test is still 10/10, 19/19, 40/40 exact.

**Verification.** `glm_wheels --selftest` **19/19** (was 17); spin spatial **31/31**,
sequences 6/7, lattice 24/28; float audit **177 functions, 0 offenders**;
`grammar_induction --selftest` 3/3 with the acceptance exact; `qsqrt2 --selftest` 11/11;
`field_triage --selftest` 4/4; `record_guard.py` OK. No row changed.

Entries `51-STRIP-AS-FIELD.md`; records `31`-`51`.

---

## Run 89 — one build path, and a count that cannot go stale

**What was asked.** Rewire `p_pocket` through `strip_field(k, 1)` so strips and pockets
share one build path, and remove the dead `checks` counter from `glm_wheels`' selftest so
the control count is derived rather than hardcoded, with all 19 controls and the float
audit green.

**One path.** `p_pocket(k)` now assembles from `strip_field(k, 1)` through the same
`_assemble_field`, keeping its own family and parameters — the pocket *is* S(k,1), so two
builders were two spellings of one object, and run 84's `Q_mixed_strip` is now only the
witness (control 12's cage recovery, control 19's cross-check) rather than the source.
Control 19 carries the equality for k = 1, 2, 3: same state, same words, same L, same
N = 4k^2 + 1, families distinct. The wheel's Pocket rows are unchanged (5 at
`2 + 1/2 sqrt2`, 17 at `4 + 1/2 sqrt2`, 37 at `6 + 1/2 sqrt2`), all certified, spatial
31/31.

**One count.** `checks = 0` was incremented nowhere and the summary line was a hardcoded
number that run 88 had already broken. The counter is gone: each control announces itself
through `say(...)`, and the summary is `len(announced)` — so the number is the number of
controls that ran. The `--selftest` branch of `main` also stopped returning the count as
its exit status (it used to `return selftest()`); it runs the controls and returns 0, so a
passing selftest exits 0 and a failing one raises.

**Verification.** `glm_wheels --selftest` 19 controls (counted), exit 0; spin spatial
**31/31**, sequences 6/7, lattice 24/28; float audit **177 functions, 0 offenders**;
`grammar_induction --selftest` 3/3; `qsqrt2 --selftest` 11/11; `field_triage --selftest`
4/4; `record_guard.py` OK. No row changed; nothing new was discovered.

Entries `52-ONE-BUILD-PATH.md`; records `31`-`52`.

---

## Run 90 — one seam law, a malformed declaration, and the ridge rungs

**What was asked.** Unify the Strip/Pocket laws, add a control proving a genuinely
malformed field declaration is refused by `declaration_overlaps` rather than certifying,
and extend the spatial wheel to the census's remaining algebraic rungs (Q(sqrt5),
Q(sqrt7), rational-t) with exact sides calibrated against the delivered table and exact
refusal laws where constraints fail.

**One seam law.** `_assemble_field` already sets `diamonds`, so `p_strip`'s second
assignment was dead; `p_pocket` now carries the same `seam` law. Strip and Pocket claims
differ only in family and parameters — the pocket *is* S(k,1), now stated in the claim.

**Malformed declarations.** Control 20 refuses three ways, all by `declaration_overlaps`:
two coincident slots and two slots 1/10 apart (caught by the gate, because the insertion
rule cannot see slot-slot overlap at all), and a slot over an axis cell with the rule
switched off (caught by the rule). The second case is the one that made the gate load-bearing.

**The ridge.** The strip's seam width is not a special case: with the tilted square
centred in the seam, the two binding contact conditions are `(1+w)(c+s)/2 = (1+c+s)/2`
and `(1+w)/2 = (1+c+s)/2`, so `w* = min(1/(c+s), c+s)` and **L = 2k + w***, exactly, at
clearance 0. At 45 degrees that is `sqrt2/2` — the Strip, cell for cell. The other members:
`Slope` 2:1 in Q(sqrt5) at `L = 2k + 1/3 sqrt5`; `Seventh` with the word `(sqrt7/4, 3/4)`
in Q(sqrt7) at `L = 2k + 6 - 2 sqrt7`; `Tilt` t = 1/2 at `L = 2k + 5/7`. Nine new cells
(k = 1, 2, 3), all four witnesses, **spatial 40/40 certified, 0 refused**. The circle
identity is checked in the field, so no word is normalised numerically.

**One gate, any field.** `qgate(cls, ...)` is a port of `qsqrt2.gate` over any
`exact_field.Quad(d)`; the gate, contact-graph, conservation and Decimal witnesses read
the claim's field instead of assuming sqrt2, and `_tag` rebuilds the grid side in that
field (the first failure of the run was literally "cannot mix Q(sqrt 2) with Q(sqrt 5)").
Control 21 proves the port agrees with the original exactly on the three atoms and that
the 45-degree ridge reproduces the Strip.

**Calibration.** At n = 5 the delivered side is `2 + 1/2 sqrt2 = 2.707107`; the rungs lose
by `1.39e-3` (Seventh), `7.18e-3` (Tilt) and `3.83e-2` (Slope) — 45 degrees remains the
best angle of the family. n = 17 and n = 37 cannot be calibrated: those delivered rows
carry an orientation outside the axis/45-degree alphabet, so they do not lift and have no
exact side; the cells are recorded as **uncalibrated, not as wins**.

**Verification.** `glm_wheels --selftest` **21 controls** (derived count), exit 0; spin
spatial **40/40**, sequences 6/7, lattice 24/28; float audit **197 functions, 0
offenders**; induction acceptance 10/10, 19/19, 40/40 exact; `qsqrt2 --selftest` 11/11;
`field_triage --selftest` 4/4; `record_guard.py` OK. No row changed.

Entries `53-RIDGE-AND-RUNGS.md`; records `31`-`53`.

---

## Run 91 — one gate, parametrised by its field

**What was asked.** Parametrise `qsqrt2`'s gate over the field class instead of keeping a
second copy in `glm_wheels`, make control 21 compare the two on every spatial cell, and cut
any helpers the run-90 additions left unused.

**One procedure.** `frame_extent`, `axis_extent`, `side`, `pair_axes` and `gate` in
`qsqrt2` now take `cls` -- an `exact_field.Quad` subclass -- defaulting to the class read
off the first coordinate (`field_of`). Every constant is built from it (`cls(F(1,2))`,
`cls(2)`, `cls(0)`), so a Q(sqrt5) or Q(sqrt7) sentence is decided by the same code, and
every existing caller of `Q.gate(state, words)` is unchanged and returns the same numbers.
`glm_wheels` loses `qgate`, `qpairs`, `qside`, `qframe_extent` and `qaxis_extent` (~60
lines of duplicated algebra); `gate_of`/`pairs_of` pass the claim's field class through.
Two run-90 helpers nothing called are gone as well: `field_class` and `sqrt_in`. The float
audit drops from 197 to 191 decision functions -- seven removed, one added (`field_of`).

**Control 21, widened.** It now builds all 40 spatial cells through the domain and checks,
for each, that the inferred-class and declared-class verdicts agree on ok/L/clearance/
contacts/violations, that `gate_of(claim)` equals both, and that for **every pair** the
axis vectors and slack signs from `Q.pair_axes` and `pairs_of` are identical. The ridge
assertions stay: the 45-degree member is `S(k,1)` cell for cell, and every rung gates at
clearance 0 with its exact side and calibration.

**Verification.** `glm_wheels --selftest` 21 controls, exit 0; spin spatial **40/40**,
sequences 6/7, lattice 24/28; float audit **191 functions, 0 offenders**;
`qsqrt2 --selftest` 11/11 (the parametrised gate still passes the cage controls);
`grammar_induction --selftest` 3/3; `field_triage --selftest` 4/4; `record_guard.py` OK.
No number moved; no row changed.

Entries `54-ONE-GATE.md`; records `31`-`54`.

## Run 92 — the bar, and the word the table actually uses

**What was asked.** Generalize the ridge and the strip builders so the ridge family holds
m tilted squares over Q(√2), Q(√5), Q(√7) and rational-t rungs, deriving the exact seam
width w*(m) and the slot placement algebraically; reproduce `strip_field(k, m)` at 45° and
the single-seed ridge at m = 1; then decide honestly whether any (k, m) captures the
census's n = 18 row at `7/2 + √7/2`, and if not, read that row's pose to name the
grammatical word behind its side.

**One procedure.** The bar is m tilted unit squares edge to edge along `−v = (s, −c)`, slot
`i` at `centre + (i − (m−1)/2)(s, −c)`, so consecutive slots share an edge for every m.
Because the bar's centre moves by `+w/2` and the far blocks by `+w`, every block-slot
slack is **linear** in the seam width: with `d(w)·q = P + Q w` and
`need = 1/2 + (|c|+|s|)/2` on every axis, `|d(w)·q| = need` has the closed-form roots
`(±need − P)/Q`. `ridge_widths` collects them in the field, `ridge_width` returns the
smallest root at which the exact gate passes — a contact width by construction, with no
scan and no tolerance. `p_ridge(d, c, s, k, family, params, m=1)` gates the sentence and
`p_slope`/`p_seventh`/`p_tilt` take m; refusals stay declared (`word_off_circle`,
`no_contact_width`, `ridge_cuts_corner`, `degenerate_cell`, `negative_seam`).

**Control 22.** At 45° the ridge equals `strip_field(k, m)` cell for cell, slot for slot
and side for side on all nine `(k, m)` with `k, m = 1..3` (`L = 2k + m√2/2`, `N = 4k² + m`),
and `m = 1, k = None` still gives run 90's `min(1/(c+s), c+s)`. The exact law
`w*(2) = 2w*(1)` holds on all four rungs; past m = 2 the binding pair re-binds — the 45°
rung stays linear through m = 4 while the Q(√7) rung's m = 3 is **smaller** than
`3·w*(1)` (`−1/2 + √7`), which the control reports rather than asserting away. The wheel
gains `m = 2` at `k = 2, 3` on the three non-45 rungs (m = 2, k = 1 is refused
`contact_graph_thin`, the same floppiness that keeps `S(1, 2)` out), so the spatial wheel
is **46/46** certified.

**The n = 18 answer, once.** `N = 18` forces `(k, m) = (2, 2)`; the four rungs give
`4 + √2`, `4 + 2/3√5`, `4 + 4/7√7` and `38/7` against the row's `7/2 + √7/2`, and the seam
width it would need, `(√7 − 1)/2`, is not any rung's `w*(1)` or `w*(2)`. So **no member
captures the row**, asserted per rung. Reading the row instead: its 12-dp tilt recovers at
70 digits to `cos = 1/4 + 1/4√7`, `sin = −1/4 + 1/4√7` (on the unit circle exactly), so
run 90's Q(√7) word was an invention and `_sqrt7_word` is now the table's own — and all 36
coordinates of the 18 centres recover in Q(√7) with denominators ≤ 16. The pose is 10 axis
squares on `±(5/4 + √7/4)²` plus 8 tilted ones, giving
`L = 2(5/4 + √7/4) + 1 = 7/2 + √7/2 = 3 + 2cos`. An **odd** rational part and a cosine
term, where the ridge's side is an even `2k` plus a seam width with flush blocks: the row
is a ring sentence, and the mismatch is grammatical, not a near miss in the width.

**Verification.** `glm_wheels --selftest` **22 controls**, exit 0; spin spatial **46/46**,
sequences 6/7, lattice 24/28; float audit **195 functions, 0 offenders**;
`grammar_induction --selftest` 3/3; `qsqrt2 --selftest` 11/11; `field_triage --selftest`
4/4; `record_guard.py` OK. No row changed.

Entries `55-THE-BAR-AND-THE-WORD.md`; records `31`-`55`.

## Run 93 — the Q(√7) family, its one word, and a ring that refuses

**What was asked.** Recover the exact word, pose counts and side for every census row whose
side lies in Q(√7); decide honestly whether they follow n = 18's ring law or split into
sub-families; then build and gate-verify a field-general Ring family, registering the Q(√7)
word so n = 18 at `7/2 + √7/2` is constructed rather than read.

**Recovered.** Run 86's sweep names five rows — n = 18, 53, 151, 234, 747 — and control 23
re-derives each from its own pose: extremes recovered in Q(√7) at 70 digits
(denominators ≤ 16), side = `far − near + 1` equal from x and from y. Every one carries the
*census word* `((1+√7)/4, (√7−1)/4)` (unit-checked exactly), though the alphabets differ:
1, 3, 2, 1 and 663 distinct tilt angles, with 8, 6, 24, 36 and 2 squares at the word.

| n | axis | tilted | side | k |
|---|---|---|---|---|
| 18 | 10 | 8 | `7/2 + ½√7` | 1 |
| 53 | 39 | 14 | `13/2 + ½√7` | 5/2 |
| 151 | 125 | 26 | `23/2 + ½√7` | 5 |
| 234 | 198 | 36 | `29/2 + ½√7` | 13/2 |
| 747 | 83 | 664 | `53/2 + ½√7` | 25/2 |

**The law.** A ring's corner squares sit flush at `±(k + c)`, so
`L = 2k + 3/2 + (c + s)` — `ring_side` — which is `7/2 + ½√7` at `k = 1` and so contains run
92's `3 + 2cos` as its `k = 1` case (`2cos = 1/2 + ½√7`). Solving it per row: **integer k for
two rows (18, 151) and half-integer k for three (53, 234, 747)** — the family splits by the
parity of `k`, not by the side law.

**The ring sentence refuses.** `ring_frame`, `ring_candidates`, `ring_field` and `p_ring`
are in `glm_wheels`, field-general, with the exact gate as arbiter; every candidate at
Q(√7) and 45°, `k = 1, 2` collides or misses the derived side, so the family refuses with
the declared law `ring_unresolved` and **no Ring cell is registered**. Reading the census
pose says why: its 18 squares are 10 boundary axis squares + 4 tilted in the edge gaps + 4
in a central pinwheel — a different sentence shape from four corner modules — and its
sibling tilted pairs are exactly unit-apart while its module-to-frame distances carry
0.03–0.07 of slack, so the recorded pose is a polished decimal packing, not an exact contact
sentence. The exact ring needs the module tangent to the frame and to its gap/pinwheel
neighbours at once: a coupled solve the run did not finish, recorded as the next job.

**Verification.** `glm_wheels --selftest` **23 controls**, exit 0; spin spatial **46/46**,
sequences 6/7, lattice 24/28; float audit **200 functions, 0 offenders**;
`grammar_induction --selftest` 3/3; `qsqrt2 --selftest` 11/11; `field_triage --selftest`
4/4; `record_guard.py` OK. No row changed.

Entries `56-THE-SQRT7-FAMILY-AND-THE-RING.md`; records `31`-`56`.

## Run 94 — the ring, solved from its own tangencies

**What was asked.** Replace run 93's four-corner-module ansatz with the true 10 + 4 + 4
grammar revealed by n = 18: a C2 perimeter of 10 axis squares, 4 edge-gap tilted squares and
a 4-square pinwheel at the Q(√7) word; extract the tight contact topology from the census row
so every wall and pair tangency is declared; solve the coupled tangencies exactly in Q(√7),
verify the 18-square sentence at `L = 7/2 + ½√7` with clearance 0 through the exact gate, and
register the certified Ring cell; then test the same grammar at the next integer-k Q(√7) row
(n = 151, k = 5) or record the exact obstruction.

**The topology, extracted.** The row is 4 corner squares at `(±a, ±a)` (`a = k + c`), a
3-square run up the left wall, a run down the right wall, one square inward on each horizontal
wall — 10 axis squares, **14 flush wall faces** (`4k + 10` in general) — plus **4 gap squares**
each wedged across a wall gap by two contacts, plus **4 pinwheel squares** (two `v`-steps from
each gap square, closing on the *opposite* gap square). The gaps are derived: vertical
`2c − 1` = 0.8229, horizontal `2c + 2k − 2` = 1.8229 at k = 1.

**The solve.** A tilted square's own axes are `u = (c, s)`, `v = (−s, c)`, so a tilted–axis
tangency on `u` is `|(q − p)·u| = 1/2 + (|c| + |s|)/2` and a tilted–tilted one is
`|(q − p)·v| = 1`. Two equations on the orthogonal pair fix a point: `p5` from the right wall's
run end and the bottom-right corner, `p6 = p5 + v`, `p7` and `p8` each from one chain step and
one pinwheel contact on `−p5`; the other four are the C2 images. Exact, denominators 16:
`p5 = (9/16 + 3/16√7, −19/16 + 1/16√7)`, `p6 = (13/16 − 1/16√7, −15/16 + 5/16√7)`,
`p7 = (21/16 − 7/16√7, −1/16 + 5/16√7)`, `p8 = (25/16 − 11/16√7, 3/16 + 9/16√7)`.

**The certificate.** 22 declared tangencies, every one an exact contact under the gate's own
strict reading (`max_axis slack == 0`); the gate then certifies **N = 18, `L = 7/2 + ½√7`,
clearance 0, 26 contacts, 0 violations** — the 22 declared plus 4 that follow (the bottom and
top wall squares against the opposite chain end, and the two inner diagonals `p6/−p7`,
`−p6/p7`). The `Ring k=1` cell is registered: spatial **47/47 certified, 0 refused**, four
witnesses. The constructed sentence reproduces the delivered n = 18 pose to **1.8e-9** — the
scale of the CSV's own 1e-9 shims — so **n = 18 is now constructed from grammar**, and run 93's
"0.03–0.07 of slack, a polished decimal packing" was an artifact of reading the corner-module
sentence's distances instead of this one's.

**The generalisation, and the split.** The pinwheel's closure contact has `u`-separation
exactly 1 at every `k`, so the question is its `v`-offset: `2·p5·v + 2 = 5/4 − (4k − 1)/4·√7`,
equal to −0.734313 at `k = 1` (inside the unit — the contact exists) but −3.380065, −6.025816
and −11.317319 at `k = 2, 3, 5`, so the exact closure slack is `−13/4 + (4k − 1)/4·√7`, positive
and growing by √7 per `k`. The family therefore refuses `k ≥ 2` under the declared law
`ring_chain_adrift` — a measured tangency that is not a tangency, not a collision (at `k = 2`
the drifted chain also overlaps the perimeter, and the law fires first). And the census's own
`k = 5` row is not the ring's member even in count: the ring would have `N = 4k + 14 = 34` at
`L = 23/2 + ½√7` — the census's own side — while n = 151 is a 151-square staircase (125 axis
squares in 21 staggered columns at `±(j + c)` and `±(j + 1/2 − s)`, plus 26 tilted, 24 at the
word). The side law generalises across all five Q(√7) rows; the sentence splits at `k = 1`.

**Verification.** `glm_wheels --selftest` **24 controls**, exit 0 (control 24 is the ring:
declared tangencies, contacts, wall faces, the 1.8e-9 census agreement, the `k = 2, 3, 5`
refusals with their exact slack; control 23 now points at it); spin spatial **47/47**, sequences
6/7, lattice 24/28; float audit **207 functions, 0 offenders**; `grammar_induction --selftest`
3/3; `qsqrt2 --selftest` 11/11; `field_triage --selftest` 4/4; `record_guard.py` OK. No row
changed.

Entries `57-THE-RING-SOLVED.md`; records `31`-`57`.


## Run 95 — the staircase, and the line between a refusal and a collision

**Two questions from run 94, both answered by measurement.** (1) The Ring's `k >= 2` refusal is
*structural*: at `k = 3, 4, 5` the drifted sentence still passes the exact gate at clearance 0
with 0 violations and fails only its declared tangencies — 8 of the 22, four of them the
pinwheel closure, with exact slack `-13/4 + (4k - 1)/4 Sqrt7` — while only at `k = 2` is the
drift large enough to *collide* as well (3 violations, clearance `-21/4 + 7/4 Sqrt7` ~= -0.620).
Control 24 now records the gate verdict alongside the closure slack for `k = 2, 3, 4, 5`; doc 57
section 5 carries the table. Refusal and collision are different events and are no longer
reported as one.

**(2) n = 151 is a multi-layer staircase, and its axis layer is grammar.** Every axis coordinate
is `m +- c`, so the 125 axis squares sit on two lattices offset by `2c`: block `A`
`(a - c, b + c)` for `a < b` (55 squares), block `B` `(a + c, b - c)` for `a >= b` (66), plus
four corner caps — `125 = 55 + 66 + 4 = 4k^2 + 4k + 5` at `k = 5`, at `L = 2k + 1 + 2c`, the
family's one side law. The blocks never touch (a block-A/block-B pair would need an integer
shift of `1 +- 2c`), so the diagonal seam is real, and the 24 tilted squares fill it as a
two-layer brick wall: in the word frame `u = (c, s)`, `v = (-s, c)` the bricks have consecutive
integer `u = u_0 + j` in twelve columns, and each is tangent **along its own `v`** to
`B(a, a)` or `A(a, a + 1)`, walking `a = -k .. k - 2` with the column repeated when
`a % 3 == 0` — the labels at `k = 5` are `[-5, -4, -3, -3, -2, -1, 0, 0, 1, 2, 3, 3]`. The two
bricks of a column are `2c(c + s) - (1 + s)` apart, so they close edge-to-edge iff `c - s = 1/2`:
the wall is the Q(sqrt 7) word's own, and control 5 refuses the 45-degree word by
`staircase_layer_gap`.

**The certificate.** `staircase_field` -> `p_staircase(5)` gates **N = 149 at
`L = 23/2 + 1/2 Sqrt7` with clearance exactly 0, 449 contacts, 0 violations**, all 24
declarations exact; the `Staircase k=5` cell is registered and the spatial wheel is **48/48
certified**. The 149 centres reproduce the delivered n = 151 row to **9.0e-8**.

**Where 151 stops, exactly.** The wall's thirteenth column (`a = k - 1`) pinches the top-right
cap by `-163/128 + 61/128 Sqrt7 = -0.012572`, one violation; the slide that removes that pinch
by construction immediately produces another at `-0.005557`, so the wall is jammed and no gauge
admits 26 bricks. That is why the table rotates the last two squares: their word is
0.6147618 rad, whose `cos`/`sin` recovered in Q(sqrt 7) at heights <= 4096 has norm
`868927/1024 - 656073/2048 Sqrt7 != 1` and is not Pythagorean (no `t` with denominator
<= 1024). A field-general Q(sqrt 7) staircase therefore constructs **149 of the 151**, with the
family law `N(k) = 4k^2 + 4k + 5 + 2|columns(k)|` (149 at `k = 5`; 15, 37, 67, 103, 149, 203
at `k = 1..6`); the 151st pair is an exact refusal, not a failure. At n = 149 the family's table
side is `12 + 1/2 Sqrt2`, so it does not beat the table.

**The pocket, decided exactly.** `staircase_cage` covers the L-box with exact `Quad` boxes in the
candidate word's own frame, and prunes a box only where that is provable -- wholly inside one
square's no-fit octagon, or wholly outside the box --
so the surviving cover is a sound superset of the feasible centres. For the census word against
the 149 squares the cover is 24 boxes at side 1/8 spanning `5/8` in `u` and `3/4` in `v`, with a
witness centre `(97/16, 31/16)`; both extents below 1 mean at most one centre fits, so the
pocket's word-aligned capacity is exactly **1**. The square it holds is the cap brick -- the last
column's `A` brick repeated one column out, `u + 12`, `v = (17 + Sqrt7)/8`, exactly tangent along
`u` to its twin -- and the exact gate certifies **N = 150 at the same side, clearance 0, 451
contacts**. With that brick in place the cage is empty even for the census word: the pocket is
closed.

**The word spin.** The layers are `v_A - v_B = 2c(c + s) - (1 + s)` apart, so the residual is
`2c(c+s) - (1+s) - 1 = s(2(c - s) - 1)`: zero iff `s = 0` (the degenerate axis word) or
`c - s = 1/2`, which pins the census word alone. Spun over **62 declared unit words** -- the 45
degree word in Q(sqrt 2), Slope 2:1 in Q(sqrt 5), the Seventh and every other unit word of
Q(sqrt 7) at height <= 8, every Pythagorean word with denominator <= 13 -- the constructor is
actually run and closes at exactly one, refusing the rest by `staircase_layer_gap` with their own
exact residuals (45: `-1/2 Sqrt2`; Slope 2:1: `2/5 - 1/5 Sqrt5`; Seventh: `-15/8 + 3/8 Sqrt7`;
t = 1/2: `-28/25`; t = 1/3: `-9/25`; t = 1/5: `5/169`).

**The second word.** Run against the 150-square sentence, the same cage is empty for **78 of 78
field-compatible words** -- all 22 unit words of Q(sqrt 7) at height <= 8 and every Pythagorean
word with denominator <= 13, embedded in Q(sqrt 7) so the test stays in one field -- so no second
exact word places the 151st square at this side: the pocket is closed for `Q(sqrt 7) union
Q_Pyth`, and the table's escape is a rotation in neither. The sweep is **66 cages, not 78** -- a
quarter turn `(c, s) -> (-s, c)` leaves the square unchanged, so one representative per rotation
class decides every word in it. A `k = 1..9` calibration spin at the
family word never beats a delivered row either (`k = 1` behind by 0.8229, `k = 3` and `k = 5` by
0.1158, `k = 6` by 0.0447; `k = 2, 4, 7, 8, 9` uncalibrated), every comparison exact in
`Decimal`. No row changed.

**The mixed sentence, and the honest answer on 151.** The census's own row spends two squares on
a **rotation of 0.614761828896 rad**, exactly `19211307153/31250000000`. The angle is rational but
its cosine is not a field element, so this is *measured* where it cannot be caged. Rounded **up**
at `1e-25` into Q(sqrt 7) (`cos^2 + sin^2 >= 1`, the caged square is the table's square grown by
`1e-25`), the rotation finds a placement against the exact 149 and the exact gate certifies
**N = 150 at `23/2 + 1/2 Sqrt7`, clearance 0, 449 contacts** (449 is the mixed sentence's own
gate; the census cap-brick 150 is 451). **The 151st is excluded exactly.** Two unit
squares of one word overlap unless their centres differ by at least 1 along one of that word's
axes, so the pair is settled axis by axis. Along `u` the `(2, 1)` rectangle's cage is **empty**
(run 96 corrects this: that cage rules out only the *tangent* pair, exactly 1 apart, so the `u`
half rests instead on the single cage's cover extent `3/4 < 1` and the free `u` span `0.447289`).
Along `v` the new `staircase_chords` proof closes it: at a fixed `u` the sentence forbids a union
of exact `Quad` intervals (a square covers `(u, v)` iff all four of its axis tests fail, so its
forbidden set is the intersection of four linear intervals), the free set is the exact complement,
and each block of `u` shrinks every forbidden interval to the part common to the whole block --
under-approximating the forbidden set, so the free set is over-approximated and the bound is
sound. Over 16 blocks of the cage's own window all 16 close, largest single free chord
`0.558490` (run 96 corrects the *read*: the quantity that proves the pair is the **union** of the
blocks' free sets, `0.624681 < 1` -- a per-block chord alone would miss a pair whose two `u` values
fall in different blocks) < 1:
no two squares of the table's rotation are 1 apart along either axis, in exact `Q(sqrt 7)`
arithmetic, no scan, no tolerance. With the cap brick in place the cage is empty for the rotation
too, and with the **census** word the `(1, 2)` rectangle cage is empty -- the same fact as
capacity 1 read another way. So **151 is refused at the census side by proof**; what is certified
is the 150.  The box cage alone cannot settle this pair (its per-axis test is weaker than
pointwise coverage, so the `(1, 2)` cover degenerates), and the instrument had two honest repairs
on the way: the candidate-cell bucket radius is now read off the rows (`ceil` of the largest
separation need) instead of being hard-coded to 2 -- which is only sound for a unit square -- and
the rational pre-filter run 95 added was *skipping* the cells that kill a box, so it is gone (the
cage is tight again; the 66-class sweep costs 21.6 s). The delivered row
reaches 151 by tolerance instead -- replaying its own two rotation squares against the exact 149
gives worst pair slack `-2.365e-9` (an odd square against a wall brick), an overlap, so the
table's n = 151 is a 12-decimal pose held at ~`1e-9` and not a packing at the exact side.

**The suite's cost.** The cage work run 95 added is paid back where it was spent: the 78-word
second-word sweep now runs **66 rotation classes** (a quarter turn cannot change a cage's answer),
and the bucket radius is read off the rows instead of assumed. The sweep goes from **40.0 s to
21.6 s** with every verdict unchanged
(149 cage capacity 1, cover `5/8` x `3/4`; 66 of 66 empty; cap brick still `du = 1` tangent), and
the whole suite is **27 controls, exit 0** in about two minutes. The remaining time is not the
cage: the single largest item is `p_staircase(5)`'s independent 70-digit witness (7.7 s).

**Verification.** `glm_wheels --selftest` **27 controls**, exit 0 (control 25 is the staircase:
the 55 + 66 + 4 split, the twelve-column walk and its repeats, all 24 tangencies exact, the
149-square certificate, the 9.0e-8 census agreement, the exact pinch, the odd word's
non-membership in the field, the exact cage with capacity 1, the certified 150, the cap brick's
`du = 1` tangency and the empty cage against the 150; control 26 is the 62-word spin, the
78-word second-word test in 66 rotation-class cages, and control 27 the mixed word: the table's
`19211307153/31250000000` rad closing a certified 150, excluding the 151st exactly (the `u` cover extent `3/4`
and free `u` span `0.447289`, and the chord proof capping every free `v`-chord below 1 over 16
blocks),
the census word's rectangle cage empty, and the delivered pair's measured `-2.365e-9` overlap); spin spatial **48/48**, sequences 6/7, lattice 24/28; float audit
green (241 functions, 0 offenders); `grammar_induction --selftest` 3/3; `qsqrt2 --selftest`
11/11; `field_triage --selftest` 4/4; `record_guard.py` OK.

Entries `58-THE-STAIRCASE.md`; records `31`-`58`.

## Run 96 — the honest score, the window above 1000, and the 7-rung bridge

**Three questions, no row moved.** (1) Does any exact sentence on `glm_wheels.py` beat the
delivered row at the same `N`? (2) What do the same families emit above `n = 1000`, where the
table and the float tables stop? (3) Where does that put us on the seven-rung ladder, and what is
the next grammatical move? A fourth item came first and is a repair.

**The chord check, made sound and made uniform.** Run 95's `staircase_chords` reported the largest
*single block's* free chord (`0.558490`), but a `V`-separation is `dv >= 1` whatever `du` is, and
the table's rotation has a `5/4`-wide `v`-window — so a pair whose two `u` values fall in
different blocks was not covered. The instrument now accumulates every closed block's free
intervals and decides on their **union**: the span is `0.624681 < 1`, the sound quantity, and
control 27 asserts the union exceeds the largest block's chord. `--chord-spin` then runs the same
two instruments (`staircase_cage` and the new `staircase_pair_span`, which answers both axes by a
quarter turn) over the **census word and all 66 rotation classes** — the 78 field-compatible words:
**66 of 66 non-empty cages** (every class places one square against the exact 149), 36 with
capacity exactly 1 and 30 decided by the chord span, and **66 of 66 `no-pair`** — free spans
`0.428760 … 0.780198` (`u`) and `0.440099 … 0.822876` (`v`), none reaching 1. It is 2 m 02 s on
its own and is deliberately **not** in the selftest; the suite is unchanged in cost at
**1 m 51.9 s** after the `u`-axis repair (control 27 now builds the pair span, +2 s). Doc 58 section 7.2
carries the table.

**The honest score: 0 of 364.** `scripts/family_spin.py --calibrate` spins Ridge, Strip, Diamond,
Ring and Staircase over Q(sqrt 2), Q(sqrt 5), Q(sqrt 7) and three rational-t words. Each member's
side is exact `Quad`; the delivered side is recomputed from the 12-dp pose as exact rational input
at 70 digits, so every gap is decisive, and a gap under `1e-6` is called *parity* because the
table's own pose tolerance is ~2e-9. Result: **364 members share a count with a delivered row,
0 beat it, 6 are at parity, 358 are behind.** The six parity rows are the atoms the grammar was
built from — `n = 5` (45-degree ridge = Strip `S(1,1)`), the diamonds `n = 10, 19, 40`, the ring
`n = 18` — each `+1.26e-9 … +1.71e-9`, i.e. agreeing with the table to the table's own polish and
not beating it. Every other member is behind and the shortfall **grows**: closest is the Seventh at
`n = 5` by `0.001391`; at `N = 901` the 45-degree rung is `30.70711` against `30.52082`, row
scores `+0.023002` against `+0.016796`, so splicing it in would **raise** the total by `0.0062`
(`N = 903`: `+0.0528`). The algebra says why: every family is single-word, `L = 2k + w` with
`w = m min(1/(c+s), c+s)` — minimised at `x = c + s = 1`, the 45-degree word, `w = 1/2 Sqrt2` —
while the delivered rows at `N = 4k^2 + 1` sit at `2k + O(1/k)`. **The table is not reproducible by
this alphabet**: it explains the *sides* of 576 of 1000 rows (447 grid, 99 Q(sqrt 2) pose, 18
Q(sqrt 2) side, 5 Q(sqrt 7) side, 3 Q(sqrt 5) side, 4 rational-t) and constructs 6 of them as
sentences; the other **424 rows have no field class at all**.

**The window above 1000, exact and zero-drift.** `--beyond` gates the rungs whose counts the table
does not have. Strip / 45-degree ridge at `N = 4k^2 + m`, `L = 2k + m Sqrt2/2`: `N = 1025`
`L = 32 + 1/2 Sqrt2` (void `-1/2 + 32 Sqrt2` = 44.754834, **3724 contacts**), `N = 1026`, `1027`;
and at `k = 22`, `N = 1937` `L = 44 + 1/2 Sqrt2` (void `-1/2 + 44 Sqrt2`, **7228 contacts**),
`1938`, `1939` — `gate_L == L` on every rung, depth `L/sqrt N - 1` = 0.015808 … 0.064733, and at
`N = 1025` the side is **0.292893 inside the grid's 33**. The same rung over all seven words
(`k = 16`, `N = 1025`, 3724 contacts each) orders them exactly as the field predicts — `32 + 1/2
Sqrt2` (45), `38 - 2 Sqrt7` (Seventh), `229/7` (t = 1/2 and 1/3, the same mirror square), `32 +
1/3 Sqrt5` (Slope), `32 + 2/7 Sqrt7` (census), `557/17` (t = 1/5) — because `w = min(x, 1/x)` is
minimised at `x = 1`. **The staircase does not scale**: its wall's column count grows at ~`8k/3`
while the box's `u`-window grows at `2k`, so from `k = 6` the bricks cut into the frame — 38
violations at `k = 6` (worst clearance `-0.812193`), 56 at `k = 7`, 297 at `k = 21` (`N = 1963`,
bbox `62.71` against the law's `44.82`), and **no gauge** among 25 slides `u0 + i/4` at `k = 6`
gates. The staircase is a reading of the census's one row, not a family; its side law is `k = 5`
only. Ring `k = 2, 3` refuse by `ring_chain_adrift` and the diamond atoms stay at `n <= 40`, so
above 1000 the honest rungs are the ridge's. No row claimed.

**The bridge.** Doc 59 maps the instruments onto the seven rungs: rung 1 (Golay substrate) holds the
leech 24-pocket address and its retraction — after the run-33 audit its only signal *is* the
rotation flag; rung 2 (integer) holds the 447 axis rows at `ceil sqrt n` and cannot even see the 553
beating rows; rung 3 (rational/algebraic) is home — Q(sqrt 2), Q(sqrt 5), Q(sqrt 7), rational-t,
the gate, the cage, the chord union, and the lossless ceiling; rung 4 (scan) is the delivered table
itself, whose `2e-9` pose is why the mixed 151 overlaps by `-2.365e-9`; rung 5 (topology) classifies
our contact graphs but cannot propose one; rung 6 (Griess/Conway) is **empty** — a Golay shadow is
not a `Co_0` label on an exact carrier; rung 7 (certificate) is our strongest, and its refusals
carry the discipline of `climb_principled`. The blindnesses are named with numbers: the 0.614761828896
rad word is in no field at height <= 4096 and is not Pythagorean (so "151 is impossible" is a
statement about `Q(sqrt 7) union Q_Pyth`, plus a measured `-2.365e-9` overlap — not about squares);
one word per family is why `w >= 1/2 Sqrt2` and why the table's `2k + O(1/k)` is unreachable; and
424 of 1000 rows are outside any field. The next move is one production, not a search: **a second
word in the same sentence**, declared by a *mixed* tangency, so the closure is a polynomial
identity in both words — the ring's `2 p5.v + 2 = 5/4 - (4k - 1)/4 Sqrt7` is the template, and the
falsifier is whether any word pair closes below `2k + w` at `k <= 8` (decidable with the cage and
the chord union already here).

**Verification.** `glm_wheels.py --selftest` **27 controls, exit 0, 1 m 51.9 s** (the `u`-axis repair added ~2 s, no inflation);
`--audit` green; `--chord-spin` 66/66 `no-pair`; `family_spin.py --calibrate` 364/0/6/358 and
`--beyond strip|words|stair` all gated with zero drift; spin spatial **48/48**, sequences 6/7,
lattice 24/28; `grammar_induction --selftest` 3/3; `qsqrt2 --selftest` 11/11; `field_triage
--selftest` 4/4; `record_guard.py` OK. No row changed and no score is claimed.

**Two repairs after the fact, both recorded here rather than quietly edited in.** (i) The `u` half of
the 151 exclusion does not rest on the `(2, 1)` rectangle cage — that cage asks only whether the
*tangent* pair (centres exactly 1 apart) fits, and a pair further apart is legal and invisible to it.
Control 27 now uses the single cage's **cover extent** `3/4 < 1` (asserted exactly) and the free `u`
span `0.447289` from `staircase_pair_span`, with the `v` half unchanged (the 16-block union,
`0.624681`); doc 58 §7.1 says the same. (ii) The calibration's sides are the family law, so
`family_spin.py --gate-ks 1,2,3,15` now runs the exact gate on 84 ridge members — every word ×
`m = 1,2,3` at `k = 1,2,3` and the whole `k = 15` column (`N = 901..903`) — all `ok` at clearance
exactly 0 with `gate_L == L`; with the ring `k = 1` and the three diamond atoms that is **88 of the
364** sides, so the column the score argument quotes is certified feasible as well as exact. At
`k = 15, m = 1` every word reads **3252 contacts**. Doc 59 §1 records which `k` the sides were gated
at. Selftest still 27 controls; audit still 0 offenders.

Entries `58-THE-STAIRCASE.md` (section 7.2), `59-ESCALATION-LADDER-BRIDGE.md`; records `31`-`59`.

## Run 97 — the two-word seam: one word in a block, and why a mixed pair cannot break the floor

**Two questions, no row moved.** (1) What do the delivered rows that sit below `2k + ½√2` actually
do with their rotations? (2) Can a field-exact **two-word coupled tangency** be built, and does any
such sentence break that floor or beat the table at the same count? Root `WHITEBOARD.md` and
`submission.csv` are untouched.

**The rows below the floor, measured.** A new `family_spin.py --motifs` (read-only over
`submission.csv`, ledger `workspace/push/row_motifs.json`) walks the 15 rows at the ridge's own
counts `N = 4k² + 1`: fourteen sit strictly below `2k + ½√2` (`N = 5` sits exactly on it), and from
`k = 4` every one of them uses exactly two rotation classes, axis and 45°. The tilted count at
`N = 677, 785, 901` is `289 = 17²`, and projecting those 289 centres onto the 45° word's own axes
gives **17 distinct `u` levels and 17 distinct `v` levels with every gap exactly `1.000000`** — a
17×17 lattice of *one* word, at the *same* `u` and `v` ranges in all three rows. That is a
homometric **block**, not a coupling: it is the object that carries those rows below the floor.

**The rows that really carry two words are mirror pairs.** 443 rows carry two or more tilted
classes; 363 of them give every square its own angle (the relaxed rung) and are excluded from the
pairing. Of the rest, 26 rows have exactly two classes, 9 of those are **mirror pairs**
`(θ, 90° − θ)`, and 56 have a mixed tangency tight to `|residual| < 1e-6` — a real tangency at the
table's `1e-9` polish. 52 are below the floor. `n = 198` is the cleanest: `36.870° / 53.130°` are
the 3-4-5 words `(4/5, 3/5)` and `(3/5, 4/5)`, and their exact mixed tangency is **`28/25`**, not
`1`. `n = 37` does the same with three words, `45° ± 2.913°`.

**The two facts that decide the builder's reach.** (i) The floor is a *per-square* price: a unit
square at word `θ` in the ridge's cross is tangent to the blocks at `φ(θ) = min(x, 1/x)`,
`x = |c| + |s|`, and for a unit word `x ∈ [1, √2]`, so `φ ≥ ½√2` with equality exactly at 45° —
every square in a mixed bar pays it separately (`seam_floor`, control 28 asserts `φ·x = 1` and the
equality). (ii) A mixed tangency is never cheaper than a same-word one: two different words need
`(1 + |cos Δ| + |sin Δ|)/2 > 1` along the first's own axis, exactly `1` only for the same word
(`two_word_need`; the 3-4-5 pair pays `28/25`). So two words cannot cancel a seam, only add one.

**The builder and the spin.** `glm_wheels.py` now carries a field-exact two-word seam: word 1 at
the seam centre (the ridge's own slot), word 2 at the mixed need from it along word 1's `-v` (a
vertex-to-edge tangency across two words, which no single-word sentence can express), and the width
from `two_word_gauge` — a **closed form**, because the blocks ride outward with `w` while the bar
rides outward with `w/2`, so every block-slot separation is monotone in `w` and the minimal width is
a maximum of exact linear roots (no scan, no tolerance). `two_word_pair` gates it and records `L`,
`N`, void, contacts, seam and both floors; control 28 asserts the gauge equals the gate's own
`L − 2k`. `--two-word-spin`: 36 distinct word pairs inside their own field (`Q(√2)`: 45°, `t =
1/2, 1/3, 1/5`, `pyth-3/4`, `pyth-5/12`; `Q(√7)`: Seventh, census, five rationals) × `k = 1..8` =
**288 sentences, all gated at clearance 0**, seam **constant in `k`** per pair over
`2.019084…2.533523`, margin over the floor `1.311977…1.826416`, every mixed need
`1.002088…1.204980`: **0 below `2k + ½√2`, 0 beating the delivered row** at the same
`N = 4k² + 2`. At the same count the single-word `m = 2` ridge sits at `2k + √2 = 2k + 1.414214`,
so the coupled sentences are `0.605…1.119` *wider*: coupling is not a route to the floor.

**Verdict, and the production that would move.** In the cross topology the refusal is structural
and now has its mechanism: per-square floor plus a mixed need above `1`. The table's actual escape
is the block (§ above), which is not a seam at all; that is the next production, with a falsifier —
build a 45° block of `s²` squares with axis fill in the four corner triangles and ask whether the
exact gate reproduces `L = 2k + 0.520815` at `N = 4k² + 1` for `k = 13, 14, 15` (and
`2k + 0.535534` for `k ≤ 12`). Not claimed: that no two-word sentence of *any* topology can beat
the floor — the table's own two-word rows are corner wedges at small `N`, where the seam is not a
cross, and the run says so.

**Verification.** `glm_wheels.py --selftest` **28 controls, exit 0, 1 m 50.7 s** (control 28 is the
new one, ~2 s); `--audit` **253 functions, 0 offenders**; `--two-word-spin` 288/288 gated, 1 m 43 s;
`family_spin.py --motifs` 15 ridge-count rows + 443 two-word rows, 32 s; `--calibrate`, `--gate-ks
1,2,3,15`, `--beyond strip|words|stair`, `grammar_induction.py`, `qsqrt2.py`, `field_triage.py` and
`record_guard.py` all unchanged and green. No row changed, no score claimed.

Entries `60-TWO-WORD.md`; records `31`–`60`.

## Run 98 in detail — the 45° block: a certified floor-breaker that is not a record

User request: build the production doc 60 named — `s²` squares at the 45° word with axis fill in
the four corner triangles, `T(k, s)` and `N(k, s) = s² + 4T` and the closed-form contact side
`L(k, s)` from exact `Q(√2)` roots — gate it over small `(k, s)`, at `(k = 4, s = 5, N = 65)` and at
`(k = 13, s = 17, N = 677)`, and test honestly whether `L − 2k` breaks the single-word floor `½√2`
and matches or beats the delivered slacks `0.535534` / `0.520815`; leave `submission.csv` and root
`WHITEBOARD.md` alone unless the score can actually move.

**The production.** `block45_count(s, k)` is integer arithmetic: `T = k(k+1)/2` per corner (the
staircase sum), `N = s² + 2k(k+1)`. The block's faces are `x + y = L ∓ s/√2`, `y − x = ±s/√2`, so
each corner triangle has legs `t = L − s/√2`, and `t = k + 1` makes the staircase square at
`(k−1, 0)` meet the face at its corner — tangency. `block45_side` is then the exact contact
`L = max(s/√2 + k + 1, 2s/√2)`, in `Quad(2)`, no root-finding: the separation roots *are* the law.
`_block45_sentence` builds `s²` tilted squares plus four staircases; `p_block45` gates it and
records `L`, `N`, void, contacts, block/corner counts and the gap to the floor; `block45_spin`
sweeps and writes `workspace/push/block45_spin.json`.

**Two corrections the gate forced on the algebra.** (1) The first sweep wrote `L = s/√2 + k + 1`
only, and 84 of 198 rows came back `block45_side_mismatch` — precisely the rows with `t < s/√2`,
where the block's own diagonal `2s/√2` sets the box. The law is now the maximum, and the refusal
that caught it is kept. (2) `p_block45` raised `KeyError` on a count the table does not carry
(1237); it now records `table_side = None` instead. Neither is a silent patch: both are refusals
that fired.

**Feasibility is one inequality, derived and then checked against the gate.** The staircases at
the two ends of a wall interpenetrate exactly when `L < 2k`, i.e. `k > s/√2 + 1`, so
`feasible ⟺ k ≤ ⌊s/√2⌋ + 1`. The sweep agrees on **all 121 rows** (70 gated, 51 refused by
`block45_corner_collision`), and the refusal counts grow with the overshoot: at `s = 17`, `k = 14`
collides on 4 pairs, `k = 16` on 24, `k = 17` on 40.

**The floor, broken.** In the contact branch `L − 2k = s/√2 + 1 − k`, minimised over the feasible
window at exactly `frac(s/√2)`. Eight certified rows sit below `2k + ½√2`, the smallest excess
**0.020815** at `(k = 13, s = 17)`: `N = 653`, `L = 26.020815280171307…`, 2308 exact contacts,
clearance 0, 439 tilted + 214 axis. Then 0.071068 at `(10, 8)`, 0.121320 at `(3, 3)`, 0.242641 at
`(6, 5)`, 0.363961 at `(9, 7)`, 0.414214 at `(2, 2)`, 0.535534 at `(5, 4)`, 0.656854 at `(8, 6)`.
The single-word floor is the ridge's floor, not a law of squares — that much is settled, exactly.

**The asked points.** `(k = 4, s = 5)`: `T = 10`, `N = 65`, `L = 5/√2 + 5 = 8.5355339059…`, 172
contacts, and the delivered side at `n = 65` minus this one is **`0E−69`** — the table's own
`5 + 5/2√2`. Its slack `0.535534` *is* `5/√2 − 3`. Parity, and the strongest confirmation
available: the production reproduces a delivered row's side from a count law and a contact root.
`(k = 13, s = 17, N = 677)`: **count refusal**. `N(13, 17) = 653`; `677` would need `T = 97` per
corner, and `T` is triangular (91 at `k = 13`, 105 at `k = 14`). `677` is not in the family for
*any* `(s, k)` with `s ≤ 30, k ≤ 25` (control 29 asserts the search). The delivered row at 677 is
also not this production in its own anatomy: `388 = 4 × 97` axis squares, and its corners have
`t = 14.5` — half a unit of slack, which is how six extra squares per corner fit. Same story at
`n = 901`: its count **is** the family's `(17, 17)` (`153 = T(17,17)` per corner), but `k = 17`
is infeasible at `s = 17` (40 collisions; the wall-anchored fill needs `L ≥ 34`, the family has
30.020815) and the delivered row sits half a unit wider at `30.520815`, `t = 18.5`.

**Scale, and why no row moves.** Above 1000 the family gates exactly: `(25, 17)` is `N = 1237` at
`L = 35.677670…` with 4532 contacts, `(35, 24)` is `N = 2425` at `49.748737…` with 9112, `(50, 35)`
is `N = 5020` at `71.355339…` with 19230 — all clearance 0. They beat `⌈√N⌉` (1237 and 2425 sit
just above a perfect square), but `L/√N → 1` along the minimal-excess ladder: 1.018273 at 653,
1.013752 at 1309, 1.006879 at 5164, 1.003490 at 20025, 1.001765 at 79248, 1.000888 at 315300.
`N ≈ 2s²`, `L ≈ s√2 = √N`: the block **is** the grid in the limit, one `O(1)` above it, and the
`frac(s/√2)` excess is bought by matching the grid's diagonal rather than beating it. So the
session's headline question answers itself: the grammar certifies `L < 2k + ½√2` at every scale,
and those inequalities are not records — **0 of 70 gated rows beats a delivered row**, at any
count. Seven counts are exact parity (`N = 5, 40, 65, 89, 124, 148, 233`), i.e. the table's rows
there *are* this production; nothing is improved.

**Next.** The block's gap is its corner fill's integrality: a contact staircase needs integer legs
and the table's low-slack rows use half-integer ones. That is the next production, with its
falsifier named in doc 61 §8: the `t ∈ ℤ + ½` corner fill, asked whether any `(s, k)` reaches
`L = 2k + 0.520815` at `N = 677, 785, 901` with clearance 0.

**Verification.** `glm_wheels.py --selftest` **29 controls, exit 0, 2 m 0 s** (control 29 is new: the count
law over `s, k ≤ 8`, both side branches, the two showcase sentences with their delivered-row
parities, the `k = 14` collision, and the absence of `N = 677` in the family); `--audit` **258
functions, 0 offenders**; `--block-spin` 121 rows (70 gated / 51 refused), 8 below the floor, 0
beating the table, `2 m 16 s`, ledger `workspace/push/block45_spin.json`; the feasibility and
minimal-excess laws re-checked against the ledger (121/121, 8/8); bare run exit 0;
`record_guard.py` OK; `family_spin.py --calibrate/--gate-ks/--beyond`, `grammar_induction.py`,
`qsqrt2.py`, `field_triage.py` unchanged and green; README/STATUS footers byte-identical.
**No row changed, no score claimed, `submission.csv` and root `WHITEBOARD.md` untouched.**

Entries `61-BLOCK45.md`; records `31`–`61`.

## Run 99 in detail — the half-integer corner fill: the side is exact, the fill is not

User request: build the `t ∈ ℤ + ½` corner fill doc 61 §8 named — half-integer-shifted axis
corner triangles on the 45° block, with the exact count `T(s, k)`, the total `N = s² + 4T` and
the closed-form contact side `L(s, k)` from `Q(√2)` separation roots — gate it over small
`(s, k)` and at `N = 677, 785, 901` (`k = 13, 14, 15`, `s = 17`); report honestly whether any
certified sentence breaks `L < 2k + ½√2` and reaches `L − 2k ≈ 0.520815` at those counts; emit
`N > 1000` rows only if it certifies; tag the result with rung-3/rung-7 provenance; and leave
`submission.csv` and root `WHITEBOARD.md` alone unless the score can move.

**The production.** `block45half_count(s, k)` is integer arithmetic: a unit axis square
`[i, i+1] × [j, j+1]` sits in the corner triangle `x, y ≥ 0`, `x + y ≤ t` iff its far corner
does, `i + j + 2 ≤ t`, so `t = k + ½` gives `i + j ≤ k − 2` and `T = k(k−1)/2` per corner,
`N = s² + 2k(k−1)`. `block45half_side` is the exact `L = max(s/√2 + k + ½, s√2)` in `Q(√2)`;
`_block45half_sentence` builds `s²` tilted squares plus four `m = k−2` staircases;
`p_block45half` gates it and records `L`, `N`, void, contacts, the floor gap and the dominance
law; `block45half_spin` sweeps and `block45half_calibrate` reads the three delivered sides.

**The arithmetic corrected doc 61 §8.** A triangle's unit-square count is a function of `⌊t⌋`
only: `T(k + ½) = T(k) = k(k−1)/2`, and every staircase square is `1/(2√2) = 0.353553` clear of
the block's face. So the half unit admits **no extra triangle square** — doc 61's reading of
`t = 14.5` and "six extra squares per corner" as half-unit staircase squares is wrong, and the
delivered 677 row's `388 = 4 × 97` axis squares are not four corner staircases. What the half
unit buys is slack, and the exact consequence is a dominance law.

**Dominance.** The half member at `k` and run 98's integer contact member at `k − 1` have the
same count (`s² + 2k(k−1) = s² + 2(k−1)k`) and sides `max(h + k + ½, 2h)` against `max(h + k, 2h)`,
`h = s/√2`, so `L_int ≤ L_half ≤ L_int + ½`: exactly `½` in the fill branch, `0` when the block's
own diagonal sets both (`(5, 2)`: both `5√2`), and `k + ½ − h` in between (`(3, 2)`:
`5/2 − 3/2√2 = 0.378680`). All three are asserted in control 30. The law is measurable against
the table: at the seven counts run 98 reproduces exactly (`N = 5, 40, 65, 89, 124, 148, 233`)
the half member's side is exactly `½` behind the delivered side — `−0.500000` at six of them and
`−0.4999999999999` at `N = 89`, which is the delivered pose's own `1e-9`. So `t ∈ ℤ + ½` can
never be the better sentence.

**Feasibility is one inequality, derived and then checked.** Corner 0's staircase reaches
`x = k − 1`, corner 1's starts at `L − (k−1)`, in the same row band, so they meet exactly when
`L < 2k − 2`. The sweep agrees on **all 124 rows** (76 gated, 48 refused by
`block45half_corner_collision`, 0 law mismatches); at `s = 17` the window is `k ≤ 14` and the
colliding pairs grow `4, 12, 24, 40` at `k = 15, 16, 17, 18` — the same counts run 98 measured,
because the two families' staircases are the same objects.

**The floor, honestly.** The family's excess `L − 2k = s/√2 + ½ − k` crosses zero inside the
window: the closest certified value above is **`+0.035534`** at `(5, 4)` (`N = 49`) and the
closest below **`−0.085786`** at `(2, 2)` (`N = 8`), so **29 of 76 gated rows sit below
`2k + ½√2`** — the inequality is met, at essentially every scale. It is still not a record, and
for a different reason than run 98's: here `k` is the corner parameter, not the ridge's, so a
negative `L − 2k` says the block's half-diagonal is shorter than the staircase index, not that a
packing is tight. The like-for-like comparison is at the same `N`, and there the family is behind
every delivered row it shares a count with: **0 beats, 0 parity, 53 gated rows with a delivered
count**, closest `−0.207107` at `N = 13`, `−0.292893` at `N = 85`, `−0.328427` at `N = 56`,
`−0.449747` at `N = 133`, exactly `−0.5` at the seven parity counts.

**The falsifier, sharper than doc 61 could state it.** The delivered rows' exact lifted sides are
`29/2 + 17/2√2`, `33/2 + 17/2√2`, `37/2 + 17/2√2` — i.e. **exactly** `s/√2 + k + ½` at
`k = 14, 16, 18`. The half-integer *side* law is the delivered side with no tolerance. The count
is the other half of the question, and it does not follow: the corner fill at those sides holds
`N = 653, 769, 901` against the rows' `677, 785, 901`, **short by 24, 16, 0**; only `k = 14` is a
sentence (clearance 0, **2256 contacts**); at `k = 16` (12 pairs) and `k = 18` (40 pairs) the two
staircases on each wall meet. So the delivered 901 row is the half-integer corner fill's count
*and* its side in an arrangement the centred corner fill cannot take — a sharper statement than
doc 61's "the family's count but infeasible". `677` is no count of the family at all; `785` is a
count only at `(5, 20)` (`L = 24.036 < 2k − 2 = 38`) and is refused. The requested `k = 16, 17,
18` rows (`N = 769, 833, 901`) are therefore all refused, not emitted as certificates. Two exact
readings next door: at `N = 709, 769, 833` the delivered rows are grids at `L = 27, 28, 29` and
the half side law sits exactly `0.520815 = 17/√2 − 23/2` above them; at `N = 901` it coincides.

**Above 1000.** The fill gates exactly: `(25, 20)` is `N = 1385` at `L = 41/2 + 25/2√2`
(38.177670), void `−2609/4 + 1025/2√2` (72.534451), **5016 contacts**, `0.177670` outside the
grid's 38. The law rows `(35, 27)` (`N = 2629`, `L = 55/2 + 35/2√2`) and `(50, 37)` (`N = 5164`,
`L = 75/2 + 25√2`) are recorded as law only — `L/√N` 1.025852, 1.019015, 1.013837 — because above
1000 the half family is its integer sibling plus `½` and adds nothing to run 98's ladder.

**The rungs.** Rung 2 is blind to the half: the corner count is a function of `⌊t⌋`, so
`T(k + ½) = T(k)` exactly (`integer_indist_zero_half`). Rung 3 sees it and sees it **as slack**:
in `Q(√2)` the legs differ, `L` moves by `½` while `N` does not, and the delivered sides are
exactly the half-integer legs (`rational_distinguishes_zero_half`, in its packing form). Rung 7
decides: the exact gate at clearance 0 accepts `k = 14` and refuses `k = 16, 18`, so seeing the
half is not certifying it. The Lean anchors are conceptual references only; no Lean build is
attempted.

**Next.** The gap is a count, not a side: `24, 16, 0` squares at the same three sides, which
cannot sit in the corner triangles (legs `14.5` hold at most 91). They are notch/band squares,
and the delivered 677 pose is an off-centre block with two wide bands. The next production is the
**band fill** — the free-region row count under the exact `L1` law `d(a) + d(b) ≥ s/√2` — with
the falsifier `B(17, 14) = 97` per corner (388 total), `B(17, 16) = 124`, `B(17, 18) = 153`, gated
at `k = 16` and `k = 18`.

**Verification.** `glm_wheels.py --selftest` **30 controls, exit 0, 2 m 30 s** (control 30 is new:
the count law over `s, k ≤ 8` including `T_half(s,k) = T_int(s,k−1)`, both side branches, the
three dominance cases, the gated `(17, 14)` with its `½`, the `k = 15`/`k = 18` collisions, the
exact 677 side identity, the 24/16/0 deltas, the feasibility flags, and both count facts);
`--audit` **265 functions, 0 offenders**; `--block-half-spin` 124 rows (76 gated / 48 refused),
29 below the floor, 0 beating, 0 parity, `3 m 18 s`, ledger `workspace/push/block45half_spin.json`
with the three-row calibration (653 gated / 769 and 901 refused, short by 24/16/0);
`--block-half-beyond` gated `N = 1385` plus two law rows, `22 s`, ledger
`workspace/push/block45half_beyond.json`; feasibility and dominance re-checked against the ledger
(124/124, 53/53); bare run exit 0; `record_guard.py` OK; `family_spin.py`,
`grammar_induction.py`, `qsqrt2.py`, `field_triage.py` unchanged and green; README/STATUS footers
byte-identical. **No row changed, no score claimed, `submission.csv` and root `WHITEBOARD.md`
untouched.**

Entries `62-BLOCK45-HALF.md`; records `31`–`62`.

## Run 100 in detail — two composable exact plugins, and the chain between them

User request: prototype and gate-verify two composable, float-free mathematical "GLM Plugins" as
clean, domain-agnostic modules wired into `exact_field.py` / `glm_wheels.py` — (1) an exact
rational Bernstein enclosure that certifies an interval polynomial bound (quadratic separation or
chord clearance) in one algebraic pass without float sampling and cross-checks against a
`staircase_chords` / `staircase_cage` witness, and (2) a quadratic-norm residue mask (mod 8 / 12 /
24) over exact `Quad(d)` elements that rejects impossible unit-tangency pairs before the full
4-axis SAT gate, benchmarked for speedup and exact equivalence across the certified wheel cells;
document the chain as doc 63; keep every selftest control, `record_guard.py` and the zero-float
bytecode audit green; leave `submission.csv` and root `WHITEBOARD.md` untouched.

**The build.** `exact_field.py` gains the generic stages: `bernstein_coeffs` (Horner in `t` for
`x = a + h t`, then `c_k = Σ_{j≤k} C(k,j)/C(n,j) b_j`), `bernstein_enclosure(poly, a, b, splits)`
(`lo`, `hi`, `sign`, and subdivision that unions per-part enclosures), `bernstein_quadratic(c0, c1,
need, a, b)` for the separation form `(c0 + t c1)² − need²`, `bernstein_nodes(poly, a, b, steps)`
as the independent staircase witness, `norm_residue(x, mod)` and
`residue_norm_filter(cls, elements, mods)`. `glm_wheels.py` gains the domain drivers:
`bernstein_axis_certificate`, `bernstein_pair_slide` (a contact pair slid along its tight axis,
certified, with the gate consulted at both endpoints), `bernstein_interval_certificate`,
`bernstein_cage_crosscheck`, `plugin_bernstein_demo`, `plugin_bernstein_cage`,
`pair_tangency_residuals` (eight signed residuals in pure integer `Z[√d]` arithmetic after the
`2D²` scaling), `residue_pair_screen`, `residue_benchmark`, and two run modes with ledgers.

**The Bernstein stage is sound and incomplete, and that is asserted, not hoped.** `x² + 1` on
`[−1, 1]` has Bernstein coefficients `[2, 0, 2]`, so the coarse enclosure is `[0, 2]` and the sign
is 0 — true, and useless; one subdivision gives `lo = 1`. The same holds for the convex quadratic
`(t − ½)² + 1/100`. On `Block45(5, 4)` the first contact pair `(0, 1)`, tight on `(−½√2, ½√2)`
with `d0 = d1 = 1` and `need = 1`, is certified positive with `lo = 5/4` on `[½, 1]` and correctly
refused on `[−1, 1]` (the chord `1 + t` crosses zero), while the gate's own endpoint slacks are
`½` and `1`. The run-95/96 cage replay agrees in both directions: at the 149-cell staircase both
extents (`5/8`, `3/4`) and the chord (`1/12 + 11/48√7`) are short and the cage is capacity 1; on
`Block45(5, 4)` the extents are `33/4` and `23/2`, the chord instrument refuses
(`pair_not_excluded`), and every Bernstein verdict is "not short" — `agree` either way.

**The residue mask is a projection, and two details decide whether it is worth anything.** The
scaling by `2D²` is what makes the modular reduction legal (it acts on an exact integer, not a
rounded value); but the scaling *alone* makes the mask vacuous, because every residual is then
divisible by a power of `D`, and at `D = 4` every residue was 0 mod 8 — a 0 % rejection rate, caught
by the first benchmark before anything was reported. Dividing each residual by its content
`gcd(|A|, |B|)` is a scaling by a nonzero rational, so the zero set is untouched and the residues
become informative. With that, the mask is *exact* at mod 8 for `d ∈ {2, 5, 7}`: a primitive
`A + B√d` is never `0 mod 8`, because `N ≡ 0 (mod 8)` with `B` odd would need `A² ≡ d` for
`d ≡ 2, 3, 5, 6, 7` (impossible) and with `B` even forces `A` even (not primitive).

**The benchmark, exactly as measured** (`perf_counter_ns` integers, so the benchmark is float-free;
`--plugin-residue`, ledger `workspace/push/plugin_residue.json`):

| cell | pairs | contacts | rejected | survivors | extra | speedup |
|---|---:|---:|---:|---:|---:|---:|
| Block45(5,4) | 266 | 172 | 70 | 196 | 24 | 1.15× |
| Block45(10,8) | 1102 | 794 | 252 | 850 | 56 | 1.11× |
| Block45Half(5,4) | 182 | 112 | 70 | 112 | 0 | 1.36× |
| Block45Half(17,14) | 2978 | 2256 | 722 | 2256 | 0 | 1.12× |
| Lattice(3/2,1) synthetic | 342 | 90 | 90 | 252 | 162 | 1.14× |

Zero false rejections at mod 8, 12 and 24 on every row; every contact survived; mod 8, 12 and 24
select the same pairs everywhere (mod 8 is already complete there). The mask costs about an eighth
of the exact pass (9.4 ms vs 72.5 ms; 103 ms vs 801 ms), and the end-to-end gain is capped by
contact density — 65–76 % of candidate pairs are contacts, so Amdahl, not the mask, sets the
1.1–1.4×. The synthetic lattice is the honest counter-example: 162 of its 252 survivors are
diagonal neighbours with one tight axis and one loose one, which a necessary-condition mask cannot
reject. So the claim is exactness on the Block45Half cells, soundness everywhere, and a measured
(not hoped-for) bound on the gain.

**A latent rung bug, found and fixed.** `Q`'s comparisons dropped to plain `Fraction` and lost the
mixin's `.sign()`, so an enclosure sign test could have raised instead of comparing; `Q._diff` now
returns `Q(F.__sub__(self, o))` and control 31 pins `Q(1) < Q(2)`.

**Verification.** `glm_wheels.py --selftest` **31 controls, exit 0, 2 m 37 s** (control 31 is new:
the rational comparison, the exact basis change on two intervals, the sound-but-loose enclosure and
its refinement, node containment at `splits = 1, 2, 4`, the slide certificate with the gate's
endpoint agreement, the cage/chord cross-check, the residue screen's invariants and zero false
rejections at three moduli, exactness on `Block45Half(5,4)`, and the plugin's own residues on three
contact pairs); `--audit` **294 functions, 0 offenders**; `--plugin-bernstein` (slide + cage
replay, ledger `workspace/push/plugin_bernstein.json`) and `--plugin-residue` both exit 0; bare run
exit 0; `record_guard.py` OK; control 21's 40/40 spatial cells, controls 1–30 and the run-99
sweeps unchanged; README/STATUS footers byte-identical from `## Current results`.
**No row changed, no score claimed, `submission.csv` and root `WHITEBOARD.md` untouched.**

Entries `63-PLUGINS.md`; records `31`–`63`.

## Run 101 in detail — the certificate boundary, and the max-slack stage doc 63 §6 named

User request: establish the formal boundary between exact algebraic ground truth (rungs 3 and 7)
and display/scan projections (rung 4) by building the serialized certificate verifier first,
alongside doc 63 §6's next plugin stage — (1) a float-free JSON schema holding exact field tags,
exact container side, exact unit-circle words and exact centres, with a standalone zero-float
verifier that checks `R^T R = I`, `det R = 1`, all `4N` wall inequalities and all pairwise 4-axis
SAT separations (recording the witness axis and exact gap, accepting `≥ 0` at clearance 0) and
returns either a verified summary or the exact first failed inequality, distinguishing
`infeasible` from `outside this representation`; serializing and round-tripping Ring n = 18,
Staircase 149/150, Block45(5,4) and Block45Half(17,14) into
`workspace/push/galois_certificates.json` with CSV/print decimals flagged display-only; (2) a
sound cheap exact max-slack bound that rejects pairs before the full gate, eliminating the
diagonal survivors the mod-8 mask passed, benchmarked on doc 63 §2's five rows; (3) doc 64 with
the schema, the exact-vs-display ledger (eight areas) and an honest doc 63 §6 update, keeping
32+ controls, `record_guard.py` and the zero-float audit green.

**The format.** `galois-certificate/1` carries a `conventions` block, a `display_only` ledger and
a list of certificates; each certificate is `{id, family, field, N, L, origin, cells, expected}`.
A scalar is a canonical fraction string under `Q` and an `[a, b]` pair under `Quad(d)`; the parser
refuses a decimal spelling rather than rounding it. Each cell stores its rotation **row-major**
(`[ux, vx, uy, vy]`), so `R^T R = I` and `det R = 1` are checked rather than assumed; `L` and
`origin` are the sentence's own tight box, which is why the ring's origin is `-7/4 - 1/4√7` and
the block's is `0`. The path previously held an older export -- a flat list of sides with
`s_exact`, `s_float` and a float `verified_worst_pen`, no frame and no container -- which is
replaced here and kept in git history (commit `3668c31`) as the example of a summary that
mentions exactness without being a certificate.

**The verifier.** `scripts/verify_certificates.py` rebuilds each sentence from the file alone
(imports the tower only, never `glm_wheels`) and checks schema, number format, `R^T R = I`,
`det R = 1`, every wall, the declared side, every pair's four axes with its witness axis and exact
gap, and the declared summary — stopping at the first exact failed inequality with kind
`infeasible` (the object is representable and an inequality is false) or `outside_representation`
(a decimal, a wrong scalar shape, an unknown tag, a duplicate id, a loose declared `L`, a declared
summary the object does not have). Its `--selftest` mutates the shipped document nine ways —
decimal string, reflection frame, non-unit frame, centre pushed through a wall, loose declared
side, wrong format tag, duplicate id, declared count, declared summary — and asserts each is
refused at its own check while the untouched document still verifies.

**What is serialized.** Seven certificates, 302 KB of exact strings: `tile2` (Q, N = 4,
L = 2, 6 contacts), `ring18` (Quad(7), 18, `7/2 + 1/2√7`, 26), `staircase149` (149,
`23/2 + 1/2√7`, 449), `staircase150` (150, same side, 451), `block45_5_4` (Quad(2), 65,
`5 + 5/2√2`, 172), `block45half_17_14` (653, `29/2 + 17/2√2`, 2256) and `slope21` (Quad(5), 5,
`2 + 1/3√5`, 4). Every number in that table is the verifier's recomputation; the builder's claim
lives in `expected` and a mismatch is a failure. Voids are exact field elements
(`-16 + 23/2√7` for the 150-square staircase).

**The stage, and the correction it needed.** `pair_max_slack_bound` bounds a pair's **max** slack
by `|A + B√d| ≥ 1/(|A| + |B|S)` — a nonzero norm is a positive integer, and `z > 0` is an integer
comparison of `A²` with `dB²` — so a pair with `max slack > 0` is neither a contact nor a
violation and may be dropped. The request's "tightest axis" phrasing names the *minimum* slack,
which is exactly what keeps a diagonal neighbour (one axis exactly tight, one loose); doc 64 §5
records the correction. Measured: on `Block45(5,4)` the bound speaks for all 94 non-contacts and
leaves exactly the 172 contacts; on the synthetic lattice it removes the 162 diagonal survivors
the mask passed (252 → 90).

**The chain, and two numbers that moved.** `--chain` runs five rows × three configurations
(`mask`, `bound`, `mask+bound`) with the prune timed as its own stage:

| cell | pairs | contacts | gate calls (mask+bound) | pipeline vs gate | filters alone |
|---|---:|---:|---:|---:|---:|
| Block45(5,4) | 266 | 172 | 172 | 2.08× | 1.26× |
| Block45(10,8) | 1102 | 794 | 794 | 2.92× | 1.14× |
| Block45Half(5,4) | 182 | 112 | 112 | 2.19× | 1.33× |
| Block45Half(17,14) | 2978 | 2256 | 2256 | 4.96× | 1.08× |
| Lattice(3/2,1) synthetic | 342 | 90 | 90 | 4.65× | 2.55× |

First correction: an earlier version of this benchmark reported 4–6× for the filters alone
because it timed only the post-prune work while `Q.gate` was timing its own `Quad` prune over all
212,878 pairs at N = 653. Timing the prune and deciding it on integer components
(`_zabs_ge`, one integer sign test per axis) fixed it: the end-to-end gain is 1.9–5.1× and the
filters' own contribution is the 1.08–2.55× column — a cheaper exact prune was worth more than
either filter on contact-dense cells. Second correction: the mod-8 mask is **contact-safe but not
verdict-safe** (an overlap has no tight axis either, so the mask hides it), while the bound is
verdict-safe; control 32 puts a 1/10 overlap in front of both and asserts that the mask hides the
violation and the bound keeps it. `hidden = 0` on all five benchmark rows.

**Verification.** `glm_wheels.py --selftest` **32 controls, exit 0, 2 m 37 s** (control 32 new:
the bound's soundness `0 < lo <= exact max slack` on all 94, the box `0 != positive_lower_bound`
identities, mask/bound/both gate calls `196/172/172` with equivalence, the lattice `252 → 90`, the
overlap counter-example, the integer/Quad mask agreement, the four-certificate JSON round-trip
and the refused decimal); `--audit` **324 functions, 0 offenders** (the verifier module included:
12 decision functions); `--certificates` 7/7 verified plus 9 mutations refused; `--chain` with
ledger `workspace/push/plugin_chain.json`; `python3 scripts/verify_certificates.py` 7 verified,
0 failed; bare run exit 0; `record_guard.py` OK; README/STATUS footers byte-identical.
**No row changed, no score claimed, `submission.csv` and root `WHITEBOARD.md` untouched.**

Entries `64-CERTIFICATES.md`; records `31`–`64`.

### Run 101 addendum — the verifier's SAT pass, on integers

Same run, same artifacts, same records: the certificate file is byte-identical, and this addendum
records a change to the *verifier* only.

The SAT pass used to be the producer's formulation read twice: `qsqrt2.pair_axes` multiplies `Quad`
values, and `verify_certificates.py` multiplied `Quad` values. Two copies of one formula disagree
only by typo; they do not check each other. The deciding pass is now integer-scaled:

```
one even common denominator D over every coordinate and frame component
2 D^2 * slack  =  2 |delta . q|  -  ( D^2 + |u_other . q| + |v_other . q| )     in Z[sqrt d]
```

`delta` and `q` are the `D`-scaled centre difference and axis, `abs` and `max` are the tower's
integer sign rule on integer components, and the only rebuilt field element is the gap in the
report, produced *after* the verdict. Nothing in that pass is `Quad` arithmetic, and its own
`co_names` name no producer function (control 32 asserts this, and asserts the integer primitives
are the ones present).

The `Quad` formulation is not deleted — it becomes `sat_pass_reference`, a witness. The verifier's
`--selftest` runs `cross_check`, which compares the two implementations pair for pair: on the
shipped document all **4,532** candidate pairs agree on the verdict sign *and* on the exact largest
slack (the reference value scaled by `2D^2` equals the integer residual, integer pair for integer
pair). The seven certificates produce exactly the same summaries as before the change — contacts
6, 26, 449, 451, 172, 2256, 4; clearance 0 everywhere — so nothing about what is certified moved,
only how it is decided.

Two measured side effects. The document pass is **5 s → 0.55 s** (the `Quad` pass on 653 cells was
the cost; `sat_pass_reference` is still available for the cross-check and the selftest spends 9.7 s
on it, against 50 s before). And a bug the integer rewrite exposed in my own first attempt: I
carried `delta . q` without its absolute value, which turned negative projections into large
negative slacks and made ring18 report an overlap at pair (1, 5) with gap −32 at scale 16. The
shipped document refused it immediately — six certificates failed at `sat` — which is the
behaviour a verifier should have; the fix is one `_iabs`, and the contact counts then matched the
producer's exactly.

Checks: `--selftest` **32 controls**, exit 0, 2 m 38 s; `--audit` **339 functions, 0 naming
`float`** (verifier 27, was 12); `--certificates` 7/7 and the 9 mutations each refused at its own
check; `verify_certificates.py --selftest` 7 verified, 9 mutations, 4,532 pairs cross-checked;
bare run exit 0; `record_guard.py` OK; README/STATUS footers byte-identical.

**No row changed, no score claimed, `submission.csv` and root `WHITEBOARD.md` untouched.**

The honest limit: this is independence of *implementation*, measured, and both implementations were
written by the same author, so a shared misreading of the SAT statement would survive the
cross-check. What rules that out is external — agreement with `Q.gate` on contacts, clearance and
void, and the nine mutations each failing at its own check.

#### The tenth mutation and the fuzz

Every one of the nine mutations died before the SAT pass — at the number format, the frame, a wall,
the declared side or the summary — so the integer pass's own failure path was never exercised by a
mutation. It is now, twice. A three-square sentence (`N = 3`, `L = 2`, origin 0) has cells at
`(1/2, 1/2)`, `(7/5, 1/2)` and `(3/2, 3/2)`: the first covers `[0,1]²`, the second `[9/10, 19/10] x
[0,1]` (an overlap of `1/10` in `x`, and of `1` in `y`), the third `[1,2]²` (an exact contact with
each of them), and the span is exactly `[0,2]²`, so `L = 2` is the sentence's own side and every
wall holds. Nothing before the SAT pass can refuse it; the integer pass must, and it does:
`infeasible / sat`, pair `[0, 1]`, gap `-1/10`. Written a second time in `Quad(2)` it reports the
same gap, so the number is not an artefact of one tag or one scale. Both mutations are appended to
the shipped document (7 verified + 1 refused), which is the shape of a forgery that gets furthest:
a well-formed sentence that simply fails.

The fuzz exists because one document only exercises the pairs it happens to contain. `fuzz`
generates random exact sentences — a field tag, 2–7 centres from mixed denominators with random
`√d` parts, unit frames from that field's own words, which are enumerated by one integer search
(`ab + ce = 0`, `a² + d b² + c² + d e² = m²`) rather than hard-coded — and a third of the centres
are coincidences or `1/10`, `9/10`, `1/2`, `3/5` displacements, so strict overlaps, near-overlaps,
exact contacts and separated pairs all appear. Four seeds of 400 sentences give **9,729 candidate
pairs: 64 contacts, 5,314 overlaps, 4,351 separated, denominators up to 120, 0 mismatches** between
the integer pass and the `Quad` witness, compared on the exact largest slack of every pair and not
merely on its sign.

The fuzz caught a real defect on its first run, which is the reason to write one. `sat_pass_scaled`
returned the clearance and the gap by dividing the integer residual by `D` instead of `2D²`: at
`D = 10` a violation of `1/10` printed as `1`. Every clearance in the shipped document is exactly
`0`, where the divisor cannot show, and the printed-side comparison in the fuzz was the only thing
that could see it. Verdicts, contact counts and orderings never moved — the decision was right and
the number was wrong — and the gap is now scaled consistently, with the fuzz and the tenth
mutation (`-1/10`, which would have printed as `-1`) both pinning it down.

Checks after the change: `--selftest` 32 controls; `--audit` **342 functions, 0 naming `float`**
(verifier 30); `--certificates` 7/7 with the same seven summaries and **11 mutations** refused;
`verify_certificates.py --selftest` (7 verified, 11 mutations, 4,532 pairs cross-checked, 145 fuzz
pairs); `--fuzz 400` on four seeds, 0 mismatches; bare run exit 0; `record_guard.py` OK;
README/STATUS footers byte-identical.

**No row changed, no score claimed, `submission.csv` and root `WHITEBOARD.md` untouched.**

What the fuzz does not establish: the sentences are random in their centres and frames, not in their
*structure*, so it samples the pass rather than proving it; and both passes are still mine, so a
shared misreading of the SAT statement would survive both the cross-check and the fuzz.

## Run 102 — the relaxed rung: coverage, and what exact lifting reaches

Doc 65. The instrument from run 101 is turned on the 424 rows that have never had an exact sentence.

**Coverage, 1,000 rows.** 546 carry a certified exact sentence (447 pure-Q grid rows from run 84's
census + 99 Q(sqrt 2) pose lifts from runs 84-85), 30 are `side-only` (the container side is
algebraic but the pose was never lifted; n = 126 is the one where even that failed), and 424 are
`relaxed` (the run-86 class `continuous`). New in this run: a **carrier census** — a carrier is a
square whose stored angle has no exact word at the declared heights. 453 rows carry at least one,
and the split is `1-10`: 14 rows, `11-100`: 123, `>100`: 316. **Every one of the 424 relaxed rows
carries at least one carrier**, and in 361 of them a carrier sits on the bounding box.

**Targets (chosen before lifting).** The three notches 677/785/901 (already `Q(sqrt2) pose` — kept as
the reference), the continuous rows that bracket them (680, 689, 733, 788, 845, 904), and the
relaxed rows with the most slack `L - sqrt N` (11, 17, 39, 68, 86).

**Lifting (`qsqrt2.lift_sentence`, carriers dropped, every survivor written as a
`galois-certificate/1` and checked by `verify_certificates`).** **3 of 14 lift at clearance 0**: the
three notches, at `29/2 + 17/2 sqrt2`, `33/2 + 17/2 sqrt2`, `37/2 + 17/2 sqrt2`, with 2375, 2785 and
3227 contacts and certificates the verifier accepts. **0 rows beat their delivered side materially**:
the exact sides are 3.8447e-9, 3.8507e-9 and 3.8547e-9 *below* the published ones — the table's
polish overshoot, not a gain. **11 refuse, in two groups.** `not-on-lattice` (680, 733, 788, 845 —
exactly the four rows whose sides are the rationals 186/7, 193/7, 200/7, 207/7, i.e. the `2k + 4/7`
rung of run 90's rational-t family): the side is recovered and the geometry is not, because
dropping 90-110 carriers leaves squares the surviving contact equations do not pin. `side-not-
recovered` (689, 904, 11, 17, 39, 68, 86): the core's own span is not within 1e-7 of the declared
Q(sqrt2) lattice, so there is no `L` to place cells in at all.

**Completion.** The probe (contacts from the delivered pose, exact 2x2 solves over the certified
families' words, every candidate accepted only by the full gate) has a positive control: remove one
cell from the certified 677 sentence and the axis word puts it back at the same side with clearance
0 and 2375 contacts. No relaxed row could be probed — the probe needs a lifted core, and none of the
11 has one — so the honest count is 0 carriers replaced out of 0 attempted, and the obstruction is
upstream of completion.

Two bugs in the probe were found and fixed by that control, both the same family as run 101's: the
pair predicate had been read as the *minimum* slack over the four axes (a pair's clearance is its
maximum), and contacts were emitted per axis without requiring the pair's largest slack to be zero,
which made two cells at the same height but far apart look like a tangency.

**Next geometric hypothesis.** The four `2k + 4/7` rows have cheap sides and expensive angles, so
the next production is a construction, not a lift: a rational-t sentence at side `2k + 4/7` (the
missing rung of run 90's `2k + 5/7` family) at the counts 680/733/788/845, with the gate as the
arbiter — either it certifies the relaxed rung for the first time at the published side, or it gates
strictly below and becomes a real score candidate.

Checks: `landscape65.py --selftest` 6 controls (32 s); `--audit` **366 functions, 0 naming
`float`** (`landscape65` added, its 24 included); `--selftest` 32 controls; `verify_certificates
--selftest` 11 mutations + fuzz; bare run exit 0; `record_guard.py` OK; README/STATUS footers
byte-identical. Ledger `workspace/push/landscape65.json`.

**No row changed, no score claimed, `submission.csv` and root `WHITEBOARD.md` untouched.**

Entries `65-LANDSCAPE.md`; records `31`-`65`.

## Run 103 — a bounded core lift, and the `2k + 4/7` rung started

Doc 65 §8. Two jobs: make the run-102 stage cheap and clean, then start the construction doc 65
named.

**Cleanup.** `landscape65.py` lost the debug-round debris — the unused `gcd` import, a dead branch in
`word_kind`, a recomputed extent in `probe_carrier`, a stale docstring — and the carrier-drop
semantics are now one function, `drop_carriers(words) -> (keep, dropped)`, documented where it lives:
carriers are *removed*, never snapped to the axis word; kept cells keep their delivered order; the
dropped indices come back so completion addresses a carrier by its **delivered** index.

**The cost bound.** `qsqrt2.recover_leftovers` takes an optional `budget` in work units
(`recover_point` calls) and returns `(miss, exhausted)`; `lift_sentence` threads it and reports
`budget_exhausted` on a refusal. `None` is the old unbounded search, so every earlier caller — the
verifier's own lift path included — is unchanged. `landscape65` declares `RECOVER_BUDGET = 120`.
Measured on the same fourteen rows: the whole run is **306 s** (269.6 s of it lifting) instead of
~45 minutes, with notch lifts at 10.6/13.2/16.2 s (was ~40 s each) and the four `not-on-lattice`
refusals at 33.9/60.4/58.0/67.7 s (was 3–9 min each). **Every verdict is unchanged row by row** — 3
lifted with the same sides and contacts and verified certificates, 4 `not-on-lattice`, 7
`side-not-recovered`, same 546/30/424 tally and same carrier bands — and the refusals now record
`unrecovered` and `budget_exhausted: true`.

**The `2k + 4/7` rung (`scripts/rat47.py`, new).** Three parts, gate as arbiter.

*Strip lemma, exact over the alphabet:* over all 82 rational-t words with `q <= 16` plus the 45° word,
the bbox width `|cos| + |sin|` is at least **1**, attained only by `t = 0` and `t = 1`. Since
`4/7 < 1`, no unit square fits a `4/7` margin — the rung is **not** a block-plus-seam packing.

*Skeleton, measured:* all four rows are `N = m² + 4` (`m = 26..29`) at side exactly `2k + 4/7`, and
their angles snap to the same two-word structure — `m² − 52` axis squares, exactly **28** at the
3-4-5 word (`t = 1/2`) and exactly **28** at `t = 1/3`, with worst deviations 1.6e−3 to 3.6e−3. The
snapped pose gates **1 to 2 violations**: 680 at −3.07e−5, 733 at −6.9e−4 and −3.7e−4, 788 at
**−2e−11**, 845 at −1.6e−3 and −2e−4. So the delivered pose is one or two pairs away from a
rational-t sentence, and 788's is at rounding scale.

*Repair, exact:* re-choosing words cannot close them. Top-4 per cell, then pairwise 6×6, scored by the
exact per-pair clearance, swaps **nothing** in all four rows — the defect is positional, not angular.
And lifting the snapped pose from scratch pins only 142/19/302/19 squares and refuses
(`not-on-lattice`, budget exhausted), so re-labelling the delivered pose cannot reach the rung either.

**Certificates: 0 of 4.** The next experiment is named: 788's 2e−11 pair is the cheapest positional
repair (a certificate carries any Q(√2) coordinate, so that scale is arithmetic, not a tolerance), and
the constant 28 + 28 band is a fixed module worth deriving from its contact law, as doc 53 derived the
ridge's width.

Checks: `rat47.py --selftest` 4 controls; `landscape65.py --selftest` 6 controls (32 s); `qsqrt2.py
--selftest` 11 controls; `--audit` **382 functions, 0 naming `float`** (`landscape65` 25, `rat47` 15,
both in the audit list); `--selftest` 32 controls; `verify_certificates --selftest` 11 mutations +
fuzz; bare run exit 0; `record_guard.py` OK; README/STATUS footers byte-identical.

**No row changed, no score claimed, `submission.csv` and root `WHITEBOARD.md` untouched.**

Entries `65-LANDSCAPE.md`; records `31`-`65`.

## Run 104 — the rung's last pair closes above the rung, and the 28 + 28 band's law

**The positional repair (`rat47pos.py`).** Run 103 left the rung one or two pairs short and showed that
angles cannot close them. Run 104 moves one cell of each offending pair along a SAT axis of the pair,
orientations fixed: the feasible set is an exact interval union in Q (two rational rays per axis,
intersected over the pairs and with the box, so the side cannot grow), the witness is the first feasible
move — the pair's own constraint turning non-negative, i.e. exact contact and clearance 0 — and a
two-pair row is repaired one pair at a time by accepting the move that strictly lowers the gate's
overlap count. **All four rows close with clearance exactly 0 and a verified certificate**: 680 (cell
244 by 3.0743e−5), 733 (cell 280 by 6.9151e−4, then cell 471 by 3.6617e−4, 2 contacts), 788 (cell 195
by **2e−11**), 845 (cell 254 by 1.5524e−4, then cell 763 by 6.4547e−4, 2 contacts) — and **all four
sit above the rung**, exactly: 1.9274e−9 (680, 733), 1.9304e−9 (788), 1.9324e−9 (845) as Fractions
(`3373/1750000000000`, `13513/7·10^12`, `13527/7·10^12`). The excess is a wall problem: the wide wall's
tightest cell has 6.8–7.5e−11 of inward room, 26–28× short, and 7 ∤ 10^12 while every coordinate of the
pose is a multiple of 1/10^12. So "does it close at 200/7" has the answer no — it closes one lattice
step above, as an exact zero-clearance sentence.

**The band's law (`rat47law.py`).** The census is exact: `m² − 52` axis cells (624/677/732/789) plus
28 + 28. The module is a **7.48-thick strip**: across four independently polished rows its thickness
agrees to **5.8e−11** (each ~5.4e−10 above the rational `187/25`), it is pinned to the wall it touches
to 8e−12, and its free length wanders **3.6e−3** — because 28 cells carry only 28–29 intra-band
contacts, so the band is a chain, not a rigid body. The intra-band contact types are **five, four
identical in all four rows, one count flipping 8↔9** (`t=1/2`–`t=1/2` on `v`, and `t=1/3`–`t=1/3` on
`v`), the classification safe for any threshold in `[1e−10, 1.4e−4]`. The band-to-axis interface is
**not** fixed (28–32 contacts in 11–13 types). And the rung's `4/7` is a **lattice shift**: two
interpenetrating lattices `Z²` and `(Z + 4/7)²` give **18 column gaps of exactly 3/7 in every row**
(closest 2.9e−10 … 3.2e−6), which is what the strip lemma predicted — not a seam, a shift.

**Above 1000.** The arithmetic is exact (`N = m² + 4 = (m² − 52) + 56`, sides 228/7, 284/7, 319/7 at
m = 32, 40, 45) and the growth is translation only: copying the outer 3-wide band outward takes 845 to
965 cells at side 32.571428573361 with the excess **unchanged digit for digit**
(`13527/7000000000000`), so the side extends past 1000 without drift — but the count does not (965
against 1028), because the outer band is not periodic (58 cells in the last 3 units against 87). The
rows share a count law, not a shape; an exact `N > 1000` row needs a fresh construction, which is the
next production.

Checks: `rat47pos.py --selftest` 5 controls; `rat47law.py --selftest` 5; `rat47.py --selftest` 4;
`landscape65.py --selftest` 6; `qsqrt2.py --selftest` 11; `glm_wheels.py --selftest` 32;
`verify_certificates --selftest` 11 mutations; `--audit` **427 functions, 0 naming `float`**
(`rat47pos` 26, `rat47law` 19, both in the audit list); bare runs exit 0; `record_guard.py` OK;
README/STATUS footers byte-identical.

**No row changed, no score claimed, `submission.csv` and root `WHITEBOARD.md` untouched.**

Entries `65-LANDSCAPE.md` §9; records `31`–`65`.

## Run 105 — the candidate search: 0 of 10 beats, five first certified sentences, and a new field

**The instrument (`cand105.py`).** Two levers were tested and one was killed on the way in: a
homothety of a delivered row's positions cannot lower its side, because the container *is* the bbox
(`lambda* = 1` with a wall binding — selftest control 5). The lever that can is the square's
*extent*, `(|c| + |s|)/2`, minimal (1/2) exactly at the axis words. Its floor is the **axis bound** —
the bbox with every word axis — which is `<=` the bbox of *every* word assignment, so equality with
the delivered bbox is a proof that no relabelling of any subset can lower that row.

**Part 1 — the candidates.** Ten rows by one rule (largest relative void `(L^2-n)/n` in each range):
six above 324 (330, 333, 329, 332, 331, 325) and four below (68, 66, 67, 69), each tested with
whole-motif swaps and single-cell swaps in Q(sqrt 2) and gated exactly at clearance 0. **0 of 10
beat.** Nine rows have the axis bound *equal* to the delivered bbox (gap exactly 0), so they are
provably closed to relabelling; the one exception, n = 333, lowers its bbox by exactly `9.2835e-4`
and the gate refuses it with 116 overlaps against the delivered 115 — contact-blocking, not spacing.
For n = 331 and n = 66 the all-axis relabelling is itself a clean packing at the same side: a second
exact pose for the row, not a smaller one.

**Part 2 — first exact sentences.** Five rows (325, 329, 331, 66, 67) carried exactly-worded angles
(worst snap `<= 3.2e-13`) but only the table's `1e-9` shim, so the clearance was positive and no
certificate existed. One exact slide to the nearest contact — along that pair's own unit axis, by
exactly its slack — makes each tight: all five now verify with clearance 0 and one contact, at sides
equal to the delivered ones digit for digit, `741421356313/40000000000`, `2332106781659/125000000000`,
`467677669577/25000000000`, `4328427125631/500000000000` and `2176776695739/250000000000`. These are
firsts: the shipped document's seven cells include none of these rows.

**Part 3 — the off-axis motifs, as algebra.** The strip penalty is `|c| + |s| - 1`: 0 at the axis,
0.414214 at 45 degrees, 0.366025 at 60, 0.260074 at 72. `sin60 = sqrt3/2` is refused by Q(sqrt2),
Q(sqrt5) and Q(sqrt7), so hexagonal needed a new field: this run builds the first certified
**Q(sqrt 3)** sentence (N = 2, one corner contact, side `3/2 + (1/2)sqrt3 = 2.366025`, verified).
At N = 2 it beats the 45 degree corner (`1 + sqrt2 = 2.414214`) by 0.0482 and loses to the axis pair
(2) by exactly the penalty. Golden is worse than that: `cos72` is in Q(sqrt5) but `sin72` is not —
its square's discriminant `20480 = 64^2 * 5` is not a square — so a 72 degree square is a degree-4
object no Q(sqrt5) rung can carry.

Checks: `cand105.py --selftest` 5 controls; bare run exit 0 (10 rows, 325 s); `--audit` **460
functions, 0 naming `float`** (cand105 33); every earlier selftest still green; `record_guard.py`
OK; README/STATUS footers byte-identical.

**No row changed, no score claimed, `submission.csv` and root `WHITEBOARD.md` untouched.**

Entries `66-CANDIDATES.md`; records `31`–`65`.

## Run 106 — the census certified (552 rows), the 45 degree repair, and a jammed two-cell trade

**The instrument (`cand106.py`).** Run 105 certified five rows by hand; this run asks whether the
slide is a property of five rows or of the table. One screen (snap every angle to a unit word,
`<= 1e-9`) puts **553** of the 1,000 rows in the census (the worst row, n = 743, is 1.27 away);
one `survey` pass per row returns the overlapping pairs *and* the tightest separated pair's
slack; one `slide_best` closes that pair on **every** positive axis at once; the exact gate and a
`galois-certificate/1` decide. The ledger is compact (`cand106.json`: per row a verdict, the
slide, the side, the contacts), so the selftest stays at 5 controls.

**Part 1 — 552 of 553 certified, 547 for the first time.** The batch (2441 s) certifies **552**
rows at clearance exactly 0 with verified certificates; 550 by a slide (549 single-axis, one
all-axis) and 2 (n = 678, 679) by the repair of part 2. The all-axis case is **n = 634**: its
tightest pair has both separations at `1 + 77/10^12`, so closing one axis leaves the pair
separated (its SAT slack is the max over axes) — closing both needs `t = 77/10^12*sqrt2` along
`(1,1)/sqrt2`, and that certifies at `L = 6426776695777/250000000000` with 2 contacts. The single
exception is n = 1, one square with no pair to contact: **already tight, nothing to certify**.
Run 105's five rows (325, 329, 331, 66, 67) are inside the 552 at identical sides, so **547 rows
are newly certified** — the shipped document had seven cells, none of these rows. Three
representative certificates (first, middle, last row of the census) are written to
`workspace/push/cand106_samples.json` and re-verified by the standalone verifier alone: n = 2 at
`L = 2`, n = 427 at `1312500000119/62500000000`, n = 1000 at `16000000000969/500000000000`,
**3 verified, 0 failed**. 551 of the 552 sides are identical to the delivered ones and one moves
— n = 2 certifies at exactly `L = 2`, `1e-9` below the delivered `2 + 1/10^9`, because its slide
moved the bbox-defining cell; that is the shim and the row's own floor (a 2 x 1 grid's side is 2),
not a gain, and the guard's 553/1000 count is untouched. So 547 rows stop being a pose with a
tolerance and become a sentence with a witness.

**Part 2 — the 45 degree repair, generalised.** Run 104's move is rational; the 45 degree axes
are `Q2(0, +-1/2)`, so the step becomes `t = (sign(proj)*need - proj)/k` with `k = +-d.q` and `d`
one of the eight signed unit directions, smallest `|t|` first, the exact gate as arbiter, no
`Decimal` anywhere. On the asked rows it is honest and half-successful: **n = 330 goes 6 -> 3
overlaps in four exact moves** (three `-x`, one diagonal `-1 + 1414025346279/2*10^12*sqrt2` —
the 45 degree case working), then refuses because the fifth move does not lower the count, the
three survivors (216, 233), (224, 247) and their common clearance
`-1/2 + 352353905641/10^12*sqrt2` being mutually coupled; **n = 332 does not start** — its 159
overlaps are dense enough that the first move leaves 159, so the loop stops after one step.
Neither closes into a certificate. What the repair *does* close is the census's two near-misses:
n = 678 and n = 679 each have one overlap at their exact words (slack
`-1 + 1414213561901/2*10^12*sqrt2`), one diagonal step of that size fixes it, and both certify at
`L = 1326776695393/50000000000` with 1 contact.

**Part 3 — the two-cell trade has no depth-one instance.** Doc 66 §7's trade (free slack inside,
spend it by pulling the wall cell in) is enumerated exhaustively on two certified rows rather
than searched: every bbox wall cell, every bbox-adjacent partner, all eight signed directions.
**n = 66: 1216 combinations, n = 325: 2880, every one with `tau = 0`** — not small, exactly zero,
and none turned down by a gate, so the moves do not exist. Both sentences are *jammed at depth
one*: every neighbour of every wall cell is in contact along a narrowing axis in every one of the
eight directions, so there is no interior slack to spend. The mechanism is proven live by control
5, which shrinks a 4 x 3 sentence's box from 4 to **3**; the refusal is a property of the rows,
not of the instrument. A first four-direction run reported the same verdict and was wrong to
trust (a widening axis can free room in that blind spot) — the eight-direction count is the
recorded one.

Checks: `cand106.py --selftest` 5 controls; `cand105.py --selftest` 5; `rat47.py` 4;
`rat47pos.py` 5; `rat47law.py` 5; `landscape65.py` 6; `qsqrt2.py` 11; `glm_wheels.py --selftest`
32; `verify_certificates --selftest` 11 mutations; `--certificates` 7 shipped; `--audit` **485
functions, 0 naming `float`** (cand106 25, in the audit list); every mode run to completion, exit 0
(`--batch` 2441 s, `--repair`, `--couple`, `--retry`); `record_guard.py` OK; README/STATUS
footers byte-identical.

**Correction (run 107, doc 68 §1).** The `tau = 0` of part 3 is `cand106.wall_room`'s pair rule,
which caps a pair on its narrowing axes and blocks as soon as one is negative. A pair is legal
while *some* axis is separated, so that rule over-reports blocks (on the exact knight pair
`dx = 1`, `dy = 2` it reads 0 where the truth is unbounded); with the corrected rule all 1216 and
2880 combinations have positive room. "Jammed at depth one" is therefore wrong; what run 106
measured, correctly and for a different reason, is that no two-cell trade lowers L — the face is
multiply defined. The substitution of this paragraph is the only change to this entry.

**No row changed, no score claimed, `submission.csv` and root `WHITEBOARD.md` untouched.**

Entries `67-CENSUS-CERTIFIED.md`; records `31`–`66`.

## Run 107 — depth two is open, the side does not move, and n = 330's three-overlap cycle stays blocked

Run 106 asked two questions — is a certified sentence *jammed at depth one* (doc 66 §7's two-cell
trade), and can n = 330's three coupled overlaps be cleared by moving several cells at once
(doc 67 §§2–3) — and this run answers both with one instrument, `scripts/observer_chain.py`
(6 controls, float-free, in the bytecode audit), built on the two Lean contracts: `readCost`
(`ObserverY.lean`) and the MOG syndrome diagnosis at weight ≤ 3 (`GolaySemantics.lean`). The
contracts are re-computed exactly from the Lean data, not quoted.

**Part 0 — the instrument that answered the first question was wrong, and the run says so first.**
`cand106.wall_room` caps a pair by the maximum over *narrowing* axes and returns `0` as soon as a
narrowing axis is negative; but a pair is legal while **some** axis is separated, so an axis that is
constant, widening, or already negative constrains nothing. Control 1 pins the difference on an
exact knight pair (`dx = 1`, `dy = 2`, moving `+x`): `wall_room` reads `0`, `room_set` reads
unbounded (the `y` axis is slack `+1` and never entered). Consequence: **run 106's "jammed at depth
one" is an artifact** — with the corrected rule **all 90 of n = 66's and all 216 of n = 325's
inward probes have positive room**. Doc 67 §3 and the run-106 entry carry the correction.

**Part 1 — the directed depth-two tracer.** Both certified rows are reproduced and checked first:
n = 66 at `L = 4328427125631/500000000000`, n = 325 at `L = 741421356313/40000000000`, both
`verified`. The tight graph (SAT slack exactly 0) has **3** pairs at n = 66 and **1** at n = 325.
From every bbox wall cell and every inward direction the tracer spends the cell's *corridor* (the
sum of successive rooms, each closing the next contact) and then walks wall → tight blocker 1 →
tight blocker 2 → pocket, pruning whenever a required receding direction is itself a tight contact
of an outside cell and keeping a chain only if its interior cells can hold it and every tight
contact inside survives the shear.

| | n = 66 | n = 325 |
|---|---|---|
| wall cells (faces `lo_x, hi_x, lo_y, hi_y`) | 30 (7, 8, 8, 7) | 72 (18, 18, 18, 18) |
| inward probes / with positive corridor | 90 / **90** | 216 / **216** |
| corridor range | `231/10^12` … `742640687523/10^12 − √2/2` = 0.035533 | `27/250000000000` … `80761184477/10^11 − √2/2` = 0.100500 |
| two-cell chains with room > 0 | 68 | 144 |
| three-cell chains | 12 | 0 |
| pruned at blocker 2 / by the shear test | 4 / 558 | 0 / 1224 |
| **probes that shrink L** | **0** | **0** |
| runtime | 23.87 s | 200 s |

So the sentences are *open*, not jammed, and still **no chain moves the side**: 0 of 90, 0 of 68
and 0 of 12 at n = 66, and 0 of 216, 0 of 144 and 0 of 0 at n = 325, with `dL >= 0` for every
survivor (the ten probes that were gated certify at clearance 0 — six at `dL = 0`, four at
`dL > 0` by at most `231/10^12 + 231/2·10^12·√2`: legal moves that leave the side or grow it). The
reason is exact and in the second column: the bounding-box face is **multiply defined** — 7–8 cells
per face at n = 66 and 18 at n = 325 — so moving one face cell inward leaves the side where it is
until *every* face cell moves. That is a face slide, not a two-cell chain.

**Part 2 — the coupled repair.** From run 106's four moves, n = 330 has `L =
118003255389229/6312500000000` and **three violated pairs, all disjoint**: `(184, 195)` with
`−2 + 2828238908803/2·10^12·√2`, `(216, 233)` with `−1/2 + 353548007689/10^12·√2`, `(224, 247)`
with `−1/2 + 352353905641/10^12·√2` (the first is the pair cell 195's own diagonal step created,
which is why the cluster is `{184, 195, 216, 224, 233, 247}`). Three is inside the MOG's exact
diagnosis range (control 4: weights 1–3 injective, weight 4 colliding), so the fault set is named
and the search is exhaustive over it: the three pairs are disjoint, so **0** subsets of two cells
hit all three and **8** of three do; 8 × 8³ = **4096** joint motions, each at its exact clearing
time, **all 4096 clear the three named pairs and not one leaves zero violations**. The debt
histogram is 2:3, 3:13, 4:90, 5:222, 6:404, 7:537, 8:531, 9:436, 10:491, 11:525, 12:481, 13:273,
14:59, 15:30, 16:1, so the minimum is **2**: cells `{184, 216, 224}` (directions `−diag`, `anti`,
`anti`) at `t = 1 − 40644125503/10^11·√2` break `(170, 184)` by `−2 + 278387009073/25·10^10·√2`
and `(201, 216)` by `−2 + 1115740420767/10^12·√2`, with `dL = 0`. **n = 330 stays blocked**, by an
exact inequality rather than a generic failure: clearing the three overlaps needs `t` in
`0.42…1.46`, and at that travel a cell reaches a *new* 45 degree neighbour two cells away. The
`taxMOG` ordering is honest but not decisive (a 2-cell repair leaving one pair costs `2 + 1 = 3`,
tied with a 3-cell repair clearing all three, so only the gate may break the tie), and with the
2-cell branch empty every candidate scores `3 + debt >= 5`.

**Controls (6).** 1 the corrected pair rule (knight pair: 0 versus unbounded); 2 `room_set` on a
stock sentence (positive room, gate-certified move); 3 a 2-cell joint move with `taxMOG` 3; 4 the
MOG census (weights 1–3 injective, 1771 colliding classes at 4); 5 a depth-one-jammed row that
opens at depth two and shrinks L from 4 to **3**; 6 three disjoint coupled overlaps — 0 hitting
sets of size 2, resolved by one 3-cell step at `taxMOG` 3, gated at clearance 0 with 3 contacts and
certified.

Checks: `observer_chain.py --selftest` 6 controls; `cand106.py --selftest` 5; `cand105.py
--selftest` 5; `rat47.py` 4; `rat47pos.py` 5; `rat47law.py` 5; `landscape65.py` 6; `qsqrt2.py` 11;
`glm_wheels.py --selftest` 32; `verify_certificates --selftest` 11 mutations; `--certificates` 7
shipped; `--audit` **520 functions, 0 naming `float`** (observer_chain 35, cand106 25, in the audit
list); every mode run to completion, exit 0; `record_guard.py` OK; README/STATUS run-history line
byte-identical.

**No row changed, no score claimed, `submission.csv` and root `WHITEBOARD.md` untouched** — no
verified certificate achieved a strictly smaller side anywhere in either search.

Entries `68-OBSERVER-CHAIN.md`; records `31`–`67`.

## Run 108 — the face slide spends the 1e-9 polish, the high-slack rows refuse, and the metric gains 7.9e-9

Doc 68 §4 left one move untested: translate every cell that realises one side of a certified row's
bounding box inward by a common exact `t`. This run settles it with `scripts/face_slide.py` (4
controls, 25 decision functions, float-free, in the audit list), and the answer has two halves.

**Part 1 — the slide.** For a face and an inward direction the feasible set is the interval `[0, T]`
with `T` the smallest pair cap (each pair survives while *some* axis is separated; axes not separated
at `t = 0` are skipped, the error run 106's `wall_room` made). Every one of the eight faces has
strictly positive room: `231/10^12` on all four faces of n = 66 — bound by pairs (0,1), (15,16),
(15,21), (0,5) — and `27/250000000000` on all four of n = 325 — (97,3), (107,90), (102,0),
(112,93). A *single* face slide still changes `L` by exactly zero, and that is the second half:
the container is a square, `L` is the larger of the two extents, and both rows are square to the
delivered precision, so the other axis binds. Sliding **both faces of an axis** shortens it by their
two rooms at once and the squeeze follows: n = 66 goes from `4328427125631/500000000000` to
`21642135627/2500000000` (`dL = -231/500000000000` = −4.62e−10) and n = 325 from
`741421356313/40000000000` to `18535533907609/1000000000000` (`dL = -27/125000000000` = −2.16e−10),
each at **clearance 0 with a verified certificate** (`verify_certificates.py`). The same squeeze on
the 33 exact-worded rows with n ≤ 40 shrinks **31** of them with verified certificates
(`Σ dL = -26881/10^12` = −2.6881e−8); the slides are exactly the `1e-9` polish coming off (n = 2:
`2000000001/1000000000` → `2`), not a smaller packing.

**Part 2 — the 448 uncertified rows.** Ranked by their own metric term `L/√n − 1` (exact, rigorous
intervals) with `L²−n` beside it: the top 15 are n = 11 (1.168985), 18, 17, 29, 28, 39, 37, 41, 53,
55, 54, 68, 69, 70, 71 — all small or medium rows far above the area bound, all with transcendental
carriers. Each was attacked constructively: snap the stored angles to the exact words (worst gap
3.4e−3 rad), repair every overlap by the smallest exact slide, slide to contact, squeeze, certify.
**Three certify and all three are worse** — n = 11 by `+6011784170943/2644100000000000` = +2.27e−3,
n = 17 by `+458356142729/675500000000000` = +6.79e−4, n = 41 by `+11725495717/1750000000000` =
+6.70e−3 — and none of the three admits a face slide afterwards. **Twelve stall** with overlaps left
(18: 16→14, 28: 16→15, 29: 20→1, 37: 20→13, 39: 21→7, 53: 24→13, 54: 26→16, 55: 17→16, 68: 52→50,
69: 24→15, 70: 32→29, 71: 31→30). **No row improves**, so the 448 stay uncertified and their
delivered sides stand.

**Part 3 — the exact metric.** `score = Σ L/√n − 1` over the 1,000 rows, bounded rigorously with
integer square roots (no float, no Decimal, no tolerance): the delivered table scores
`22.645990612927686` (the repo's own formula; the leaderboard number 22.218056945 differs by 0.428
and the *delta* is independent of it). With the 33 verified improvements the bounds give
`Δ = -0.000000007885757`, i.e. **−7.885757e−9**, strictly better. The candidate is
`workspace/push/submission_candidate.csv`: the **1,026 changed square rows only**, coordinates
rounded to 12 places, every one re-gated exactly and still clearing at `clearance ≥ 0`
(`rounded_regate` in `workspace/push/face_slide.json`). **`submission.csv` is not updated** — the
gain is the deliberate safety polish, no packing improved, and the patch is left for the user to
apply. The full 553-row sweep is **not** complete (≈2 s a row, the large 45°-heavy rows dominate);
this run measured n ≤ 40 plus the two named rows and leaves the other 518 to the next run.

Checks: `face_slide.py --selftest` 4 controls; `observer_chain.py --selftest` 6; `cand106.py
--selftest` 5; `cand105.py --selftest` 5; `rat47.py` 4; `rat47pos.py` 5; `rat47law.py` 5;
`landscape65.py` 6; `qsqrt2.py` 11; `glm_wheels.py --selftest` 32; `verify_certificates --selftest`
11 mutations; `--certificates` 7 shipped; `--audit` **547 functions, 0 naming `float`**
(face_slide 27, observer_chain 35, cand106 25, in the audit list); `record_guard.py` OK;
README/STATUS run-history line byte-identical.

**No row changed, no score claimed, `submission.csv` and root `WHITEBOARD.md` untouched.**

Entries `69-FACE-AND-SCORE.md`; records `31`–`68`.

## Run 109 — the relational layer: pin chains, no free void, and a verified "win" that the truth rejects

Run 106–108 moved cells one or two at a time. This run asks the semantic question instead: what holds
a packing together, and can a *coupled* move — a group, a re-orientation, a void trade — break it?
`scripts/semantic_pack.py` (3 controls, 28 decision functions, float-free, in `--audit`) builds four
exact relational objects and attacks five rows (11, 17, 18, 29, 330).

**The structure.** Contacts (slack-0 pairs), pins (wall cells whose contact narrows under the inward
direction), depth-2 bottleneck chains (wall → pin → pin), and void pockets (connected components of
wall cells with room). Every analysable row is **relationally closed**: n = 11 has 5 contacts, 2 pins,
2 chains and one free wall cell with `3.53e−4` of room; n = 17 has 9 contacts, 3 pins, 4 chains, no
pockets; n = 29 has 23 contacts, 1 pin, 1 chain, no pockets; n = 330 has 30 contacts, 2 pins, 2 chains,
no pockets. n = 18 stalls at 16 overlaps after snapping. At n = 330 the 28 free wall cells are all on
`hi_x`/`hi_y` while both binding cells (`lo_x`, `lo_y`) are pinned: free space sits on the sides that do
not set the side, which is the relational restatement of runs 106–108.

**The attacks.** 234 coupled moves judged by the gate at clearance 0: rigid translations of 2–5-cell
connected clusters along the eight directions (95), 45°/90° re-orientations of those clusters about
their own centres (134), and pin-into-void trades (1). 92 legal, **one model win**, zero true wins.

**The model win, and its rejection.** At n = 330 a rigid move of cells {14, 32} by
`−13 + (928542037565257/10^14)√2` along `(√2/2, √2/2)` gates at clearance 0 and its certificate
**verifies** (N = 330, 25 contacts) at `L_model = 9500099491707/10^12 + (13/2)√2 = 18.692488`, beating
the table's `18.692672` by `1.85e−4`. Written into `submission.csv` and scored by the repo's own
`sqscore`, the same coordinates have true side `18.692916` against the delivered row's `18.692388` —
`2.43e−4` **worse**, and the table score moves `22.218056945 → 22.218085993`. The patch was reverted
immediately; `sqscore` and `record_guard` are green on the delivered table.

**Why.** The certificate is exact for the *snapped* pose — at n = 330, 236 of 330 angles are not words
(gaps to `6.9e−3` rad). The table's L is a model value too: it overstates that row's true side by
`2.84e−4`, so "candidate beats table L" is not a sound test there. And the representation question has
a sharper answer than "higher degree": the gate's separations involve `cos`/`sin` of non-word angles,
which are transcendental for rational non-zero angles (Lindemann–Weierstrass), so **no algebraic field
can certify such a row at all**. The sound routes are a snapping error budget (`true side ≥ model − ε`),
certified interval arithmetic, or a genuine extension only for algebraic angles (e.g. `Q(√2,√3)` for
30°/60° words). The 553 word-exact rows need none of it, and remain the whole of the repository's
verified frontier.

Checks: `semantic_pack.py --selftest` 3 controls; `face_slide` 4; `observer_chain` 6; `cand106` 5;
`cand105` 5; `verify_certificates --selftest` 11 mutations; `--certificates` 7 shipped; `glm_wheels
--selftest` 32; `--audit` **575 functions, 0 naming `float`** (semantic_pack 28, face_slide 27,
observer_chain 35, cand106 25); `sqscore` guard OK 22.218056945 / 553 beats; `record_guard.py` OK;
README/STATUS run-history line byte-identical.

**No row changed, no score claimed, `submission.csv` and root `WHITEBOARD.md` untouched.**

Entries `70-RELATIONAL.md`; records `31`–`69`.

## Run 110 — the table is reconciled, the ε guard is in place, and free angles buy nothing legal

Run 109 left two loose ends: the table's per-row sides did not agree with the submission, and no angle
had ever been allowed to move. Both are closed, with three new float-free instruments
(`true_geom.py` 7, `reconcile_table.py` 6, `semantic_pack.py` 36 decision functions) and one
discovery-only one (`relax_angles.py`, deliberately outside the audit).

**1. `table.json` reconciled.** `reconcile_table.py` compares every row's `L` with the true side of
`submission.csv` at 40 decimal digits (`Decimal` `cos`/`sin` from Taylor series, exact reduction — no
float). **357 of 1000 rows were stale** by more than `1e−9`, 343 by more than `1e−3`, the largest by
`9.0e−2` (n = 696). The two totals explain each other exactly: `Σ L_table/√n − 1 = 22.645990612927686`
(run 108's number) and `Σ L_true/√n − 1 = 22.218056944873789` (`sqscore`'s delivered score), differing
by `0.427933668053897 = Σ (L_table − L_true)/√n`. There was never a scoring discrepancy — the first
number was the score of the *model* table. `--write` set `L` to the true side, kept `L_model`, moved the
provenance to `table.meta.json` (a `_meta` key would break `face_slide.score_of`), and the re-audit
reports 0 stale rows and a gap of 0 with `sqscore` and `record_guard` green.

**2. The ε(gap) containment guard.** `ε = 2·max|θ − word(θ)|` bounds `|true side − model side|`
(the half-extent is 1-Lipschitz in the angle and the side is a difference of extrema). A candidate is
promotable only if it agrees with the true side within ε, is overlap-free at 40 digits, and its true
side is strictly below the row's true delivered side. The bars are now n = 11 `3.871321392`, 17
`4.668646323`, 18 `4.819512197`, 29 `5.926803177`, 330 `18.678566016`. Run 109's artifact is refused
automatically (model `18.692487647`, true `18.692915843`, ε `1.38e−2`: inside the budget, but it has
overlaps at true angles and does not beat the delivered true side); the rigid/re-orientation searches on
11/17/29 re-run with the guard give 0 model wins and 0 promotions.

**3. Coupled position-and-angle relaxation.** `relax_angles.py` frees every `(Δx, Δy, Δθ)`, relaxes the
whole row by L-BFGS-B on `side + 1e6·Σ penetration²` (3 restarts from the delivered pose), projects back
to feasibility by minimising overlap alone, and measures survivors at 40 digits. Result: every shrunk
state has 11–41 overlaps, and the best **legal** state is worse than delivered on all four rows —
n = 11 `+9.3e−8`, 17 `+3.7e−7`, 18 `+2.8e−7`, 29 `+2.0e−3`. The delivered packings sit on the
feasibility boundary; the three small rows are locally optimal to `~1e−7` under coupled moves, n = 29
only to `2e−3`. None of the four is near word-exact (offsets 0.084–0.364 rad), so nothing here could be
certified even if it had improved — discovery and certification stayed separate.

Checks: `true_geom --selftest` 3 controls; `reconcile_table --selftest` 2; `relax_angles --selftest` 2;
`semantic_pack --selftest` 4; `face_slide` 4; `observer_chain` 6; `cand106` 5; `cand105` 5; `rat47` 4;
`rat47pos` 5; `rat47law` 5; `landscape65` 6; `qsqrt2` 11; `verify_certificates --selftest` 11
mutations; `--certificates` 7 shipped; `glm_wheels --selftest` 32; `--audit` **596 functions, 0 naming
`float`** (semantic_pack 36, face_slide 27, true_geom 7, reconcile_table 6); `sqscore` guard OK
22.218056945 / 553 beats; `record_guard.py` OK; README/STATUS run-history line byte-identical.

**No row changed, no score claimed, `submission.csv` and root `WHITEBOARD.md` untouched.**

Entries `71-RECONCILE-AND-RELAX.md`; records `31`–`70`.

## Run 111 — n = 29 gets its definitive push, the ten loose-gap rows are screened, and doc 72 collates the phase

The only row with a loose legal gap left over from run 110 was n = 29 (`2e−3` against `1e−7` elsewhere),
so it got the constrained treatment: a hinge that punishes the side for exceeding a target instead of
rewarding smallness, six targets from `1e−4` to `4e−3`, up to four restarts each, projection to
feasibility after every attempt, and `true_geom` at 40 digits as the only judge. **No legal state beats
`5.933833464`** — the best is `5.933929467`, `9.6e−5` worse, and the ladder is monotone in its target,
which is the classic signature of a local minimum approached from above.

The screen put the same ladder on doc 69's ten highest-slack rows. Every one has a positive legal gap in
one band (`6.2e−5 … 3.3e−4`), with n = 29 in the middle: there is no uniquely loose row left to chase.
And the band is schedule loss, not structure — n = 11, 17, 18 collapse to `+9.3e−8`, `+3.7e−7`, `+2.8e−7`
under run 110's stronger schedule, and the ladder beats the general schedule on the six bigger rows
(`+1.95e−3 … +3.19e−3`). A ladder gap is an upper bound on the local room, never a measurement of it.

`72-SYNTHESIS-AND-NEXT.md` then collates runs 60–111: the 552 certified rows, the exact carriers
(`Q(√2)` eight words, `Q(√7)` family, one `Q(√5)` instance), the integer-scaled SAT verifier with its
mutation controls, the face-squeeze bounds (`−4.62e−10`, `−2.16e−10`, 31 of 33 worded rows), the ε(gap)
containment guard and the reconciled table (357 rows, `22.645990612927686` vs `22.218056944873789`), plus
the six architectural invariants (untrusted discovery, float-free certification with 596 audited
functions, one scorer, two independent witnesses, bounded claims, guarded prose) and four falsifiable
promotion criteria (C1 certifiable pose, C2 strictly smaller true side with zero overlap, C3 gain above
`ε` and the rendering noise, C4 the metric moves) with three row-selection rules (R1 word-exact, R2 a
loose legal gap on a certifiable row, R3 a named new mechanism).

Checks: `relax_angles --selftest` 2 controls; `true_geom` 3; `reconcile_table` 2; `semantic_pack` 4;
`face_slide` 4; `observer_chain` 6; `cand106` 5; `cand105` 5; `rat47` 4; `rat47pos` 5; `rat47law` 5;
`landscape65` 6; `qsqrt2` 11; `verify_certificates --selftest` 11 mutations; `--certificates` 7 shipped;
`glm_wheels --selftest` 32; `--audit` **596 functions, 0 naming `float`**; `sqscore` guard OK
22.218056945 / 553 beats; `record_guard.py` OK; README/STATUS run-history line byte-identical.

**No row changed, no score claimed, `submission.csv` and root `WHITEBOARD.md` untouched.**

Entries `72-SYNTHESIS-AND-NEXT.md`; records `31`–`71`.

## Run 112 — constructive pattern seeds: macro-block topologies lose, and the deficit says why

The repair route is exhausted (run 111), so this run stopped perturbing the delivered pose and built
packings from scratch: `pattern_seeds.py` reads only `n` and `L_delivered`, synthesises seeds from
macro-blocks — arrays of unit squares at a fixed angle — places them with a shelf packer over bounding
boxes (so overlap-freedom is structural), and judges every seed with `true_geom` at 40 digits.

Four topologies: **A** two 45° blocks with a bent transition strip and an upright residue, **B** an upright
core with four 45° perimeter bands (the L-cut frame), **C** Pythagorean lattices at arctan(3/4), (5/12),
(8/15), (2/1), and **D** an upright near-square reference with no tilt at all. Nine rows: the open
residue rows above 324 (680, 733, 845, 904, 971 — all non-word, so no exact sentence exists for them) and
the four highest-slack mid-range rows (29, 41, 53, 55).

**No family beats the delivered side on any row.** D loses least (`0.68–2.26%`), then B (`3.6–12.2%`),
then A (`6.8–31.9%`), then C (`42–48%`); all 36 seeds with a result have zero `true_geom` violations at 40
digits. Criterion C2 fails everywhere, so nothing is lifted and `submission.csv` stays untouched.

The interesting part is the exact decomposition `void = (Σ bbox areas − n) + (L² − Σ bbox areas)`, i.e.
tilt waste plus packing waste, recorded per family and row. A `k×k` block at 45° has a bounding box
`k√2` on a side — **it doubles its area** — and a `b×b` block at a Pythagorean angle costs
`b²(c + s)²` (1.96 at 3-4-5, 1.83 at 8-15-17, 1.710 at 5-12-13). A tilted *body* therefore pays its area
twice, which caps family C at nothing better than `0.71 n` of box waste before any placement, and which
is why the optimiser's best A and B seeds on every large row use almost no tilt (`k = 2`, `band = 1`,
tilt waste exactly `8` and `4`) and then lose to D by packing waste from the extra boxes. The delivered
table tilts only a *one-cell boundary staircase*, where the surplus triangle is perimeter-order: body
tilt costs its area again, edge tilt costs a strip. Family D's remaining `1.0–2.3%` is pure shelf
non-nesting (49–57 void units at n ≥ 680 against a delivered void of 26–33), not tilt.

`73-PATTERN-SEEDS.md` records the tables, the decomposition and the three next steps worth trying: a
boundary-staircase family E (the only topology whose tilt is perimeter-order, and the shape the delivered
table actually uses), a nesting packer, and — before any of it can promote — an interval-arithmetic
verifier, because the open rows are non-word and C1 blocks any float placement.

Checks: `pattern_seeds --selftest` 5 controls; every other selftest green; `glm_wheels --audit` **596
functions, 0 naming `float`** (`pattern_seeds` is discovery-side and deliberately outside the audit, like
`relax_angles`); `sqscore` guard OK 22.218056945 / 553 beats; `record_guard.py` OK; README/STATUS
run-history line byte-identical. **No row changed, no score claimed.**

Entries `73-PATTERN-SEEDS.md`; records `31`–`72`.

## Run 113 — the boundary staircase gets its verifier and its packer, and two laws close the fringe route

Doc 73 §5 named three next steps — a rational-interval verifier, a corner-nesting packer, a boundary
family E — and this run executes all three on the same nine rows (29, 41, 53, 55, 680, 733, 845, 904,
971). **No row changed; `submission.csv` and the root `WHITEBOARD.md` are untouched**, because nothing
beats `L_delivered` and C2 fails everywhere.

`scripts/interval_verifier.py` is the second judge doc 72 §5 C1 asks for: a strictly float-free
(`fractions.Fraction`, roots by `isqrt` on scaled integers) interval verifier that brackets every
direction — axis word exact, quarter word `sqrt 2` to 80 bits, rational slope `(q, p)/sqrt(p^2 + q^2)`
exact when the norm is a square — checks all **4N wall bounds** against a declared rational side and, for
every pair, a separating axis with a **strictly positive rational lower bound** on the slack (the two
axis-aligned directions first, since SAT holds on any axis, then the four cell axes). It refuses an exact
contact as `inconclusive` — an enclosure straddles zero — which is why every construction carries a `1e-9`
hairline, and it certifies an overlap when the best axis' upper bound is negative. **7 controls**,
including both refusals; and it is now **inside the float audit** (`glm_wheels --audit` 613 functions, 0
naming `float`, 596 before).

The shelf is replaced by `nest_pack`, corner insertion over bounding boxes: every free corner of every
placed box is a candidate and the lowest-leftmost fit wins, so a residue strip sits beside the block
instead of under it. **A gains `1.0` of side on eight of nine rows, B gains `0.24–0.88`**, B now ties the
upright reference D on six rows — and the run corrects doc 73 §4 in the same breath: for upright blocks
the boxes *tile*, so `sum bbox = n` and `L^2 - sum bbox` is the container's own leftover (49, 51, 55, 57,
53 units on 680…971), unchanged by any packer. The residual was never shelf loss; it is `ceil(sqrt n)`.

Family E is an upright core plus one-cell tilted cells seated along one or two walls, and its seats are
**derived**: two cells of the same direction at the same outward coordinate need `Delta >=
1/max(|c|, |s|)` along the wall (the binding term is the cell's own `u`/`v` axis), and the first outward
position that clears a solid axis wall column puts the fringe's outer edge `|c| + |s|` past the wall.
Both numbers are `>= 1`, with equality only at the axis limit, so a tilted fringe cell is never denser
than the axis column it replaces (control 10 asserts it over all sixteen slopes). Consequence, measured
at the delivered side on every row: **not one fringe cell fits** — the smallest protrusion is `1`, and
`L_delivered - floor(L)` is 0.56–0.95 — so E's fill is exactly `floor(L)^2` and the shortfall is
`n - floor(L)^2` = **4, 5, 4, 6, 4, 4, 4, 4, 10 cells**. All nine fills are certified by the interval
verifier strictly **below** `L_delivered` (3,844 wall bounds and 461,280 pairs at n = 971, 0 violations, 0
inconclusive, tightest certified slack `1e-9`), so the losses are proved rather than measured.

The `t = 1/q` sweep at n = 971 (core `30 x 31`, one column of room) is the requested denominator test:
**952 cells at `q = 1` → 958 → 959 → 960 → 961 at `q >= 7`**, void 51.5 → 42.5, monotone and saturating
exactly where the tilt vanishes — at `q = 7` the fringe *is* the 31st axis column, and all 9 cells the
45-degree staircase could contribute are recovered by removing it. With that, two statements close the
route: **T1**, an all-lattice pose of `n` cells needs side `>= ceil(sqrt n)` and all nine target rows beat
the grid, so no integer-lattice construction can pass C2 on them; and **T2**, the one-cell wall fringe is
dominated by the axis column it replaces. The remaining route is **interior** tilt — the delivered rows
carry 56 tilted cells in a *band* at `3-4-5` and `1/3`, not at a wall — which is what run 114 would have
to name.

Checks: `interval_verifier --selftest` 7 controls and `--check` on the 9 stored recipes (`certified`, 0
refused); `pattern_seeds --selftest` 10 controls; `true_geom` 3; `reconcile_table` 2; `semantic_pack` 4;
`face_slide` 4; `observer_chain` 6; `cand106` 5; `cand105` 5; `rat47` 4; `rat47pos` 5; `rat47law` 5;
`landscape65` 6; `qsqrt2` 11; `verify_certificates --selftest` 11 mutations; `--certificates` 7 shipped;
`glm_wheels --selftest` 32; `--audit` **613 functions, 0 naming `float`**; `sqscore` guard OK
22.218056945 / 553 beats; `record_guard.py` OK; README/STATUS run-history line byte-identical.
**No row changed, no score claimed.**

Entries `74-BOUNDARY-STAIRCASE.md`; records `31`–`73`.

## Run 114 — the grid wall is priced, not argued with: 0 rows behind the record, 0.03 % of a cell short

Asked to stop polishing the rows that are already beaten and attack the 447 un-optimised grid rows, this run
measured the wall first and searched second.

**Benchmark.** `published_census.py` carries the Squares Project best-known list of 2026-10-20 (all 324
cases, 5 dp, tolerance `2e-5`) and compares it with the delivered rows: **303 equal, 21 better, 0 behind**
(the 21 are worth `0.006414` over the record). The catalogue therefore holds no score: `s(12) = 4` is
conjectured with floor 3.9715, `s(k^2 - 3) = k` is proved for `k >= 6`, and the 2026 improvements are already
in the table (n = 29 `5.93384`, n = 86 `9.82054`, n = 183 `13.99959`, n = 232 `15.76418`).

**What an unbeaten row costs.** With `n = k^2 - j`, a packing beats iff its void `V = L^2 - n < j`. The
frontier rows of the 30 bands spend **87–99.9 %** of that budget (`n = 183` at `0.999`, `n = 655` at
`0.999`), so the next row up must give up a median **0.72 unit^2** of empty area, 0.45–0.99 at the large
bands. This retires the "effort-limited frontier" reading: it is a geometric wall, and the published record
agrees with it wherever it reaches.

**Where the last 0.03 % is.** `void_insert.py` finds the largest square that fits in each frontier pose's free
space exactly (separating axis over four edge normals; controls: an emptied `3 x 3` corner reads 1.0000, a
full one 0.0000). The answer is bimodal — **0.45–0.83** of a cell for `k <= 20` (a genuine void, so a
rearrangement) and **0.9994–0.9999** for `k >= 21`, where it also equals `1 - (k - L)/k` to within `6e-4` in
ten of eleven bands. These large-`k` frontier poses are **uniformly compressed `k x k` lattices**: every gap
shrinks by `(k - L)/k`, so no hole is a cell (`k = 23`, `delta = 0.010223`, is the exception: a real 0.7534
notch).

**The attempt.** `--seat` inserts a cell at the best free-space point, frees the 1–6 cells it penetrates,
hinges the container at `k - 1e-3` (so any legal seating is automatically a beat), asks for `1e-9` clearance
and runs L-BFGS-B on `3(freed + 1)` variables, judged by `true_geom` at 40 digits. Eleven bands (k = 21…31):
**no beat**. With the hinge the state lands at `k + 2e-9` with 2–11 violations and the container short by
~`4e-3`; without it the cell seats perfectly (`2e-16`) but the side grows to `k + 1.1e-4…2.4e-4`. Local
freedom cannot create 0.03 % because the compression is uniform: room taken from one hole is given back to
the next. That is also why no world record crosses these rows.

**What each campaign is worth.** Beating the next row in every band by *inheriting* the frontier's own side
(no new construction) is worth **+0.23251** — more than the 0.163635 gap to the reported leader, so the grid
campaign can pay for it at 100 % success. The **553 beaten rows** leave **15.02** score unclaimed below them;
a 1 % capture is **+0.15023** and 5 % is **+0.75113**, so 1.1 % of that room is the entire gap. The
recommendation is recorded in doc 75: the compressed-lattice rows need a *global* move that redistributes the
compression (block substitution on the `k x k` pose), not a local push; the beaten-row polish is the
guaranteed payer.

Checks: `void_insert --selftest` 2 controls (1.0000 / 0.0000); `published_census` reproduces the delivered
score `22.218056945` / 553 beats / 447 grid rows; `sqscore` guard OK; `record_guard.py` OK; README/STATUS
run-history line byte-identical. **No row changed, no score claimed, `submission.csv` untouched.**

Entries `75-GRID-WALL-CENSUS.md`; records `31`–`74`.

## Run 115 — block substitution is refuted by a theorem, and the 45° families give nothing on the unsolved rows

Two follow-ups to run 114, plus a correction.

**Correction.** The band census is **30 bands, not 29 or 31**. Run 114's loop ran `k = 2..31` and silently
dropped band k = 32 — whose frontier is n = 998 and whose next row is 999, a real target. With it in, the
inheritance bound is **+0.23251** (was 0.23207), and band k = 32 measures a free square of **0.7171**, a
genuine notch rather than a sliver, with the cheapest large-band price in the table (+0.120).

**The campaign: swap a p x q block for one holding pq - h + 1 cells at a larger pitch.** `block_swap.py`
enumerates every near-full block (1–3 holes, at least 4 cells, p <= q <= 7) of all twelve `k >= 21` frontier
poses and tests the substitute against the block's own compressed box, using the record side for the count as
the fast filter. **No block fits in any band**, and the same block is best everywhere: a **3 x 3 holding six
cells (three holes), needing seven cells in 2.9991–3.0000**. The shortfall is `2.2e-5…8.9e-5`, which is the
compression itself (`3·delta/k` predicts 3.3e-5 at k = 26 against 2.2e-5 measured), and the optimiser cannot
close it — packing seven into those boxes stalls at penetration `1.8e-8`, `2.3e-8`, `7.2e-8` (k = 26, 29, 31)
after 2500 iterations and four restarts. It is **impossible rather than hard**: `s(7) = 3` is proved, so
seven unit squares never fit below 3. Block substitution is closed on the compressed-lattice rows by a
published theorem, not by a search budget. (An unrestricted first run "won" by repacking a 7 x 7 block that
held one lonely cell — which is why the filter is stated.)

**The family question.** Do Block45, Block45Half or the ridge give even a slightly-better-than-base packing on
the 447 unsolved rows? `grid_families.py` writes the three exact count/side laws (660 members at N <= 1000,
369 of them at counts the table already beats) and uses the deletion fact — a packing of N cells covers every
`n <= N` — to take the best covering member per unbeaten row: **0 beaten, 0 at parity, 444 behind**, closest
`+0.0711` (n = 212, 242, 243, 244), 17 rows within 0.15, 43 within 0.25, median `+0.6066`, max `+0.7071` =
½√2, the ridge's own floor. So the 45° families beat the base grid **only** at counts where the table already
beats it; on the unsolved set they are 0.07–0.71 behind, and the seam cost `w >= ½√2` is the reason. One
artifact is recorded rather than hidden: the ridge at m = 1 read N = 2 at L = 1.7071 and produced a single
bogus "beat" at n = 2 until the validity floor `m >= 2` was imposed (`s(2) = 2`).

**Where that leaves the campaign.** The sliver bands are refuted (§5), the families give nothing (§6), and the
only openings left are the two notch rows (k = 23, 32; price 0.530 and 0.120, real 0.72–0.75 holes) and four
Block45 near-misses at `+0.0711` — all of which need a rearrangement, not a substitution or a local move.
The beaten-row polish remains the guaranteed payer (1 % of its 15.02 unclaimed room is 0.15023).

Checks: `void_insert --selftest` 2 controls; `published_census` reproduces `22.218056945` / 553 beats /
447 grid rows / 30 frontier bands; `block_swap` and `grid_families` rerun clean; `sqscore` guard OK;
`record_guard.py` OK; README/STATUS run-history line byte-identical. **No row changed, no score claimed,
`submission.csv` untouched.**

Entries `75-GRID-WALL-CENSUS.md` (rewritten with the 30-band table, §5 block substitution, §6 families);
records `31`–`75`.

## Run 116 — the standing card is placed (reviewed), and the re-squeeze lead is opened and controlled

**Deliverable of the request.** `DIRECTORS-NOTE.md` sits at the project top level and is the first pointer in
`README.md`, `STATUS.md` and `00-OVERVIEW.md`. It states the orientation, the "no floats" operating definition
(discovery proposes, proof promotes), the proved leverage, the open leads and the C1–C4 gate, and it carries a
review table: every number was checked against the repository. **One factual error was corrected** — the
compression statement concerns the band's frontier pose (`m* = k^2 - j*`, `j* = 18…26` at k >= 21), not
`n = k^2 - 1`, which is a frontier row nowhere in the table. Everything else (552/553 certified, 613 audited
functions, 447 grid rows, 30 bands, 303 equal / 21 ahead, free cell 0.9994–0.9999, notches 0.7534 and 0.7171,
369 family counts, `+0.0711` near-misses, `-7.89e-9` face squeeze) was confirmed with its source.

**Development step: `resqueeze.py`.** Insert a cell at the exact free-space point, then patch-coordinate
relaxation with overlapping 4.5-wide patches, sweeps in random order and a **monotone acceptance test**, the
container at `k`. The control (pose alone, no insertion) was run first and paid twice: a first version hinged
the box at `k - 1e-3` and **destroyed a legal pose** (pen 0.59, 234 violations) — the target is `k`, and the
margin was an invented impossibility; with that fixed the control reads pen `2.4e-14` (max contact `7e-8`),
side `26.0000000013`, 76 violations, establishing the floor (~`1e-8`) and the substantive finding that
**penalty descent inflates the pose to `k`**, spending the frontier's own `delta` instead of gaining room.

Runs with the insertion: k = 26 (sliver) ends at side `26.0000000013`, 79 violations, max penetration `4.6e-6`
— the sliver restated to `1e-9`; k = 32 (notch) ends at side **`31.996876`**, `3.1e-3` *inside* `k` and worth
`9.9e-5`, but with 17 violations at max penetration `9.4e-2`, having accepted `1/168` then `0/168` patch moves
before jamming. So the notch is **real room** — the side genuinely goes below `k` — and the obstruction is
combinatorial (17 pairs), not spatial. No beat, no row changed. The named next step is a hard side projection
(exact container, no penalty) plus contact-graph repair on the jamming pairs.

Checks: control run recorded above; `published_census`, `block_swap`, `grid_families`, `void_insert --selftest`,
`sqscore` guard and `record_guard.py` all re-run green; README/STATUS history line byte-identical. No row
changed, no score claimed, `submission.csv` untouched.

Entries `DIRECTORS-NOTE.md` (new, top level), `75-GRID-WALL-CENSUS.md` §10; records `31`–`76`.

## Run 117 — the k = 32 notch answered under a hard constraint, and the polish campaign priced

**Request.** Take the k = 32 notch further: hard side projection instead of a penalty, repair the jamming
pairs from the contact graph, and say whether n = 999 gets below 32 with zero overlap at 40 digits. If it
stalls, price a 1 % capture on the 553 beaten rows. Everything governed by `DIRECTORS-NOTE.md`.

**`notch32.py`.** Walls are a projection, never a penalty: after every move each cell is clamped into the
box, so any reported state satisfies the side exactly. The repair is a descent on the contact graph — the
exact separating slide for the deepest pair along its best axis, kept only if `(pairs, sumsq, deepest)`
strictly improves, deepest 12 pairs per pass. A first draft dropped the monotone acceptance test and the
sweeps exploded the pose (3 → 559 violations, max 0.58); restoring acceptance and fixing degenerate slide
algebra made the instrument trustworthy. Recorded, because that is the second time in two runs a control
saved the result.

**Answer: no.** Start = frontier 998 at 31.986238620 plus an inserted cell; the finer scan (140 x 33, six
refine rounds) finds a **0.8394** free square, not the 0.7171 of run 114, so the cell is 0.1606 short. It
bites 3 pairs at 0.0939. 23 passes of exact slides move the deepest bite only `9.392e-2 -> 9.389e-2`; then
no single slide helps, and a constrained sweep accepts **0/168** patches. Final at 40 digits:
side `31.99687592223010338076867830301645689164` (`3.124e-3` inside k, worth 9.9e-5) with **6 violations**.
The three pairs are mutually blocking; 1.4e-2 of side slack cannot absorb a 9.4e-2 bite. No candidate, no
C1/C2, `submission.csv` untouched.

**Polish pricing (`polish_pricing.py`).** A 1 % capture needs `dL = 0.01(k - sqrt(n))` per row:
**0.00399 - 0.00984, median 0.00708** — against run 111's measured legal-gap band `6.2e-5 - 3.3e-4`.
**0 of 553 rows** need less than 3e-3; every row needs more than the entire band. Best-case polish ceiling
(every row moves by 3.3e-4): **+0.00999**; band floor: +0.00188; face-squeeze: 2.7e-8. So 1 % (0.21742 for
one pp of `e`, 0.15023 for 1 % of the room) costs **21.8x the whole campaign**, and the honest ceiling of any
polish is about +0.01 — one sixteenth of the 0.163635 gap. Cheapest rows are the low-capture ones
(e < 0.1: 80 rows, 0.0202 worth, dL median 0.0047), still 14x the band.

Checks: `sqscore`, `record_guard`, `void_insert --selftest` re-run green; README/STATUS history line
byte-identical; no row changed, no score claimed. Entries doc 75 §11-§12; records 317-318.

## Run 117 (second pass) — the counts reconciled, the ceiling measured, and anchors as commands

**Request.** Reconcile doc 75 §11's 3-vs-6 and scope the k = 32 "no"; measure the polish ceiling with the
hard-projection repair on real rows; build `scripts/anchor_chain.py` on the GLM's stepwise contract with a
certified exact row and a refusal control; add it to `--audit`; log in doc 77. Governed by DIRECTORS-NOTE.

**Reconciled.** Not two answers: the repair's screen counts pairs with penetration > 1e-9 (3, deepest
9.389e-2); `true_geom.check` counts every exact slack < 0 (6). The extra three are near-tangent, between 0
and -1e-9. Same gap at scale in the polish sample (n=507: 68 by the screen, 119 at 40 digits). The "no" is
now scoped in doc 75 §11 and doc 77 §2 to one insertion point (0.8394 free square, 140x33 + refine), one
move set (exact single-cell slides + 4.5-wide patch descent), container exactly 32.

**Measured.** `polish_ceiling.py` shrinks a row's own container by delta, clamps (hard projection), repairs,
judges at 40 digits. 12 stratified rows, k = 17..32: **every ceiling 0.00000** — no row closes even at
delta = 3e-5, each stalling in one or two passes. Mechanism: zero-clearance poses overlap everywhere at
once under a clamp and have no slack to trade. So the polish ceiling is 0, not the +0.00999 the band
comparison allowed and not the 0.15-0.22 a 1 % capture is worth. Caveat recorded: whole-box clamp is the
worst case for a tight pose, so the claim is about this instrument.

**Anchors.** `anchor_chain.py` bridges `glm_universal.reasoning.stepwise_script`: a Step carries the command
in both columns plus the count as its exact value, and is admitted only when `step_check` AND an exact
Q(sqrt 2) placement gate pass (no overlap, contacts exactly 0, walls exactly on the container, requirements
earlier). n = 10 reconstructs exactly: 10/10 admitted (4 ANCHOR_CORNER, 4 PROPAGATE_SLIDE, 2 STACK_BLOCK),
side exactly 3 + 1/2 sqrt2, zero overlap, contact graph 11 edges, cells 3 and 7 wall-only (the pinwheel).
Refusal control: cell 1 moved 1/4 into cell 0 is refused for the geometry, exact slack -1/4. Two bugs were
caught by the controls (a doubled requirement index, and a first control refused by an index mismatch rather
than geometry) and are recorded in doc 77 §4.

**Verdict on the project's question.** As a certificate language, exactly yes: a legal packing is a chain of
anchor commands with exact per-step admission and exact refusals. As a generator, no: every command is read
off a finished pose, and the chain refuses where a search is (a cell touching no wall and no placed cell).
It is a verified transcript, not yet a solver.

**Checks.** `anchor_chain --selftest` green; `chain_check` green; `glm_wheels --audit` 632 functions, 0
offenders (anchor_chain 19); `sqscore`, `record_guard`, `void_insert --selftest` green; README/STATUS history
byte-identical; no row changed, no score claimed. Entries doc 77 (new), doc 75 §11; records 319-320.

## Run 118 — the boundary control closes the polish ceiling, and the anchor grammar goes forward

**Request.** Add the boundary-only clamp control across the same 12 rows (doc 77 §3 caveat); take
anchor_chain from transcript to constructor — a Q(√7) row as an admitted chain, and a forward
goal-directed search at a target L, tested on a small exact target and the n = 212 Block45
regime; log in doc 78; keep every guard green. Governed by DIRECTORS-NOTE.

**Boundary control — the loophole is closed.** `--control boundary` shrinks the box by delta and
translates only the cells protruding past the shrunken wall, each by its exact minimal amount, then
runs the identical repair and the same 40-digit judge. 12/12 rows, all three deltas: **ceiling
0.00000**, extrapolated +0.00000. Both initialisations fail at delta = 3e-5 on every row, so the
ceiling is a property of the poses and the move set, not of the clamp. **Local polish is closed.**

**Q(√7).** anchor_chain is field-generic: n = 18 rebuilds from coords (a+b√7)/q, q <= 32 (worst read
1.8e-9), with directions axis and the Ring word ((1+√7)/4, (√7−1)/4). 18/18 admitted (4 corner, 6
slide, 8 stack), side exactly 7/2 + 1/2√7, zero overlap, chain_check green. Same commands, same two
gates, second field.

**Forward settler.** `settle(n, L, field)` admits determined anchors only at clearance >= 0, exact
refusals, backtracking. n = 4 at L = 2: 4/4, exact span 2. n = 5 at 2 + 1/2√2: **4/5, DFS exhausted
at 221 nodes** (not a cap) — the optimal fifth cell closes on two non-frontier cells and the
generator only closes on the frontier, so the missing command is exactly **two-parent STACK_BLOCK**.
n = 212 at L = 15: 14 cells in a 5.5-wide corner, frontier dies; no answer within 900 s, reported as
no answer within budget, not as impossibility.

**Verdict.** A verified transcript plus a partial constructor: it settles corner-and-stack targets
exactly and is provably unable to reach the proved 5-cell optimum with one-parent closure. To settle
at grid scale the missing command and a best-first order are required.

**Checks.** anchor_chain --selftest (28/28 anchors, both fields, refusal at exact slack −1/4);
chain_check green on both rows; glm_wheels --audit re-run after the refactor; sqscore, record_guard,
void_insert --selftest green; README/STATUS history byte-identical; no row changed, no score
claimed. Entries doc 78 (new), doc 77 §3; records 321-322.

## Run 119 — the n = 5 claim made genuine, and the two-parent command added

**Request.** Re-run the n = 5 exhaustion with no per-node candidate cap and no node limit, confirm or
correct doc 78 §3, then add the two-parent STACK_BLOCK and retest. Governed by DIRECTORS-NOTE.

**Re-test.** With caps and the `[:12]` truncation removed (state-deduped DFS): **4/5, tree exhausted,
69 nodes / 68 states**. The claim holds; the count is corrected from 221 (an artefact of the capped
bookkeeping). Doc 78 §3 rewritten.

**Diagnosis.** The closure generator *does* produce the optimal fifth cell from the optimal four corner
cells; the search never reached that state. Two causes: (a) no two-parent command; (b) ANCHOR_CORNER was
offered only at depth 0 after the rewrite, so the four-corner state was unreachable and every branch died
at depth 1.

**The command.** Two tangency equations are linear in the centre, so the candidate is solved exactly (2x2
in Q(sqrt 2)) over the axis pairs of both parents *and the candidate* — the 45 degree cell touches two axis
cells along its own axis. Also tried and abandoned: free enumeration of the 2-D field lattice (~10 000
points within radius 3/2; 65 s for 19 nodes) — solving the constraints is the right algorithm.

**Retest.** n = 4 at L = 2: 4/4, span exactly 2. n = 5 at 2 + 1/2√2: **5/5**, span exactly the target,
248 nodes / 260 states, settling the known optimum (four corner cells + (1 + 1/4√2, 1 + 1/4√2) at 45).
n = 212 at L = 15 is only a budget-limited probe (node cap 25: 25 cells, full 15 span, not
terminated); the earlier "14 cells in a 5.5-wide corner" was pre-fix and is withdrawn.

**Verdict.** The constructor now settles the proved 5-cell optimum exactly; the missing-command diagnosis
was right. Guards green (re-audited), no row changed, no score claimed. Entries doc 78 §3; records 323-324.

## Run 120 — constraint intersection, two audited speedups, and n = 6, 7

**Request.** Replace the two-parent sweep with direct exact-constraint intersection; add a cheap bounds
pre-filter and a failure-pair memo; run the settler on n = 6 and n = 7 at best known sides with honest stall
diagnosis; log in doc 79. Governed by DIRECTORS-NOTE.

**Generator.** Corners need no solve; wall+contact is one division (the wall pins a coordinate and the
tangency is linear in the other); two-parent STACK_BLOCK is a 2x2 exact solve over both parents' axes and the
candidate's. The lattice sweep is gone from the closure path.

**Speedups, measured.** (a) Integer-only sqrt(d) bounds prefilter: skipped 98.3% of pairs at n=5, 99.4% at
n=6 and n=7. (b) Failure-pair memo: 86.1% hits at n=5, 88.0% at n=7. Combined effect on the comparable run:
n=5 settlement 248 nodes / 140.8 s -> 69 nodes / 30.6 s (3.6x fewer nodes, 4.6x faster).

**n = 6 and n = 7.** Both settle completely at their best known sides: n=6 at L=3 -> 6/6 (17 nodes, 43
states, 8.75 s), n=7 at L=3 -> 7/7 (128 nodes, 159 states, 102.6 s), spans exactly 3 = the proved optima.
**No stalls**, so no exhaustion/missing-command/budget diagnosis applies to either. The only stall in the
table is frontier-mode n=5, which remains genuine exhaustion (69 nodes expand to 68 states, stack empties).

**Stated limit.** Settling 6 and 7 at L=3 exercises the 3x3 grid regime, where every cell is corner- or
contact-closed; it does not test the grammar where the grid fails. That remains n=212 (budget-limited probe)
and the unbeaten rows (no attempt yet).

**Checks.** anchor_chain --selftest green (both fields, refusal at -1/4); --forward wrote its JSON;
glm_wheels --audit re-run; sqscore, record_guard, void_insert --selftest green; history byte-identical;
no row changed, no score claimed. Entries doc 79 (new); records 325-326.

## Run 121 — attributable speedup, dead code out, an unbeaten row, and a CLI

**Request.** Fix the confounded doc 79 §2 comparison by re-measuring the old generator at the same width and
ordering; trim dead code; point the settler at an unbeaten grid row with an honest settle/exhaust/missing
verdict; give the project a CLI. Governed by DIRECTORS-NOTE.

**Speedup, corrected.** The old sweep generator is back as `mode="sweep"`. At width 8 with contact-first
ordering: sweep 60 nodes / 25.8 s, intersection 69 nodes / 31.2 s. So the 248 -> 69 nodes gain was the **width
and the ordering**, not the generator: for the same generator, uncapped/unordered 248 / 140.8 s vs capped at 8
with ordering 60 / 25.8 s (4.1x fewer nodes, 5.5x faster). The intersection generator is marginally slower
(more raw candidates: 75 353 vs 53 364) and buys derivation instead of guessing. Doc 79 §2 rewritten; the
prefilter/memo rates stand as measurements, their isolated share is not claimed.

**Dead code.** `_offset_cache`/`_OFFSETS` and the unused `lattice=` argument removed; `determined_candidates`
kept only as `mode="frontier"` because its closure is evidence.

**Unbeaten row.** `sq_cli.py row 12 --cap 20`: n = 12, k = 4, delivered 4.0000000015, unbeaten -> settled 8/12
in 21 nodes, with **73 determined anchors still available** at the deepest state. Verdict: **budget/order
limit**, not exhaustion, not a missing command. n = 23 (k = 5) produced no result in 900 s: **throughput-
limited**, state space nowhere near closed, candidates still being produced — cost per node, not grammar.

**CLI.** `scripts/sq_cli.py` with `settle`, `row`, `verify`, `audit`; exact sides typed as `2+1/2r2`. Verified
by running it.

**Checks.** anchor_chain --selftest green; sq_cli verify 10 (side 3 + 1/2 sqrt2, 10 anchors, 0 overlaps);
sq_cli audit 106 functions 0 offenders; glm_wheels --audit re-run; sqscore, record_guard, void_insert
--selftest green; history byte-identical; no row changed, no score claimed. Entries doc 80 (new), doc 79 §2.

## Run 122 — time-budgeted rows, and the honest scaling answer

**Request.** Stop `sq_cli.py row` burning a budget and reporting nothing: give it best-effort partial progress
within a wall clock, then say whether the anchor line can realistically reach the ~990-cell unbeaten rows.

**Time budget.** `settle(..., progress=PATH)` checkpoints the deepest placement whenever it improves, each cell
as exact `[x_a,x_b,y_a,y_b,c_a,c_b,s_a,s_b,dir,i]` text; `row --seconds N` runs it in a child, kills at the
deadline and reloads the checkpoint into a gated partial pose. Round trip verified (n=5: 5 cells, span
2+1/2 sqrt2, 0 overlaps, 69 nodes / 87 states).

**Measured with the budget.** n = 12 in 45 s -> 8/12, span exactly 4, 0 overlaps, **73** anchors available.
n = 23 in 150 s -> 11/23, span exactly 5, 0 overlaps, **129** anchors available. Both are budget/order limits,
not exhaustion and not a missing command — the distinction is now observable, where the 900 s silence destroyed
it.

**Scaling answer: no.** candidates scale with placed count squared: pairs/node 9 (d=4), 175 (5), 270 (6), 381
(7), i.e. ~7d^2 at ~388 pairs/s -> d=990 is ~17 700 s per node, and a single non-backtracking 990-cell chain is
a 4 866 h (203-day) floor, before refusals (measured 3-18 nodes per cell, so 3-18x worse). And speed is not the
binding problem: every settlement lands exactly on its target, the unbeaten rows are 1.5e-9 above the grid, and
reproducing the grid is worth 1e-9 per row against the 4e-3-1e-2 the score needs. The line is a certifier, not
a scoring instrument; it is kept as `sq_cli verify` and not scaled. Next cheapest test named: a per-row
non-closure perturbation over 20 rows at ~10 s each.

**Checks.** round trip exact; both row probes reported with verdicts; verify 10 and audit clean; anchor_chain
--selftest, sqscore, record_guard, void_insert --selftest, glm_wheels --audit green; history identical; no row
changed, no score claimed. Entries doc 81 (new).

## Run 123 — the non-closure perturbation test: no tail

**Request.** Run the cheap test doc 81 named: a non-closure perturbation (free positions at ~1e-6 slack) across
20 of the 447 unbeaten rows at ~10 s each, and report the measured dL distribution with an honest verdict.

**Instrument.** `scripts/perturb.py` (new): Decimal-40 geometry from true_geom, three move families (jitter,
inward pull of a container-extreme cell, two-cell slide), deltas 1e-6..1e-3, plateau moves kept with a 0.02 drift
cap, neighbour-window pair tests. Only `float(dL)` is floating, for reporting.

**Controls first, because a null needs them.** Inflating an n=16 grid by 0.2 % (6.0e-3 of slack) is closed to
5.0e-3; 0.001 % (3.0e-5) to 8e-6; 0.00001 % (3e-7) to 0. The route is live and its sensitivity floor is ~1e-5.

**Result.** 20 rows evenly spaced across the 447, 10 s each: **dL = 0 on 20/20**, 0 violations, 339-3771 moves
per row. Distribution min = median = max = 0; rows at or above the legal-gap floor: 0/20; score value 0. Pushing
deltas down to 1e-10 on three rows still gives 0.

**Why, measured.** The delivered poses have **no touching contacts** and a **minimum pair gap of 1.17e-10 to
1.53e-10**: they are grids inflated by rounding noise, so the entire internal headroom is ~1e-10 (worth 1e-11 of
score) and any real improvement needs the contact topology to change — a global combinatorial search, which
neither this move set, nor the run-117 clamps, nor the closure grammar can express.

**Verdict.** No tail; do not scale. The 447 rows need a different packing structure (the resqueeze/block-swap
family), scored by measured dL per row before being scaled.

**Checks.** perturb --selftest and --control green; 20-row run and the 1e-10 ladder as above; tightness measured
at 40 digits; sqscore, record_guard, void_insert --selftest, anchor_chain --selftest, glm_wheels --audit green;
history identical; no row changed, no score claimed. Entry doc 82 (new).

## Run 124 — the structure-changing route: no tail, and a bug in the instrument

**Request.** Run the resqueeze/block-swap family on ~20 of the 447 unbeaten rows with a per-row budget, measure
dL, report the distribution, and prove the mechanism can fire before trusting any null.

**Mechanism.** Penalty relaxation (squeeze with the container hinged at L0 - 4e-3, project overlaps out under a
weak wall term, legalise by the smallest 40-digit-legal expansion), with three attempts per row: plain, one cell
teleported into a void (or displaced), and a 2x2 block rotated 90 degrees. dL counts only on a legal pose.

**Controls.** A: inflate n=16 by 3.75e-3 and hinge back -> 100.0 % recovered, legal. B: displace a cell of n=12
by 0.3 -> absorbed and legalised. The mechanism fires at the scale the score needs.

**Bugs the controls exposed.** resqueeze's patch solver penalises only patch-vs-outside pairs (intra-patch
overlaps invisible) and its patch enumeration returns an empty list for a pose flat in one direction and can skip
the last row/column; the first version of this driver also counted illegal poses as gains. Run 116's null came
from an instrument with the first two, so that conclusion is on notice for a re-run.

**Result.** 14 of 20 rows measured inside budget: dL min -1.6e-1, median 0, max 0, **0 rows positive**, 0
violations in every reported pose. The only legal outcomes are the delivered side or an expansion of
5e-2..1.6e-1: legalisation pays the compression back, so this route cannot hold a shrink on a packed grid.

**Verdict.** No tail; the remaining honest attempt is combinatorial (choose a different tiling, then relax),
with this relaxer as the second half of the pipeline.

**Checks.** structure --control green; 20-row run as above; perturb and anchor_chain selftests green; sqscore,
record_guard, void_insert --selftest, glm_wheels --audit green; history identical; no row changed, no score
claimed. Entry doc 83 (new).

## Run 125 — the 20-row table completed, and the null's cause measured

**Request.** Let the run-124 table finish, put the full distribution in doc 83, and re-run run 116's band test
on the corrected driver so its null is either confirmed or retracted.

**Result (20 rows).** 20 evenly spaced unbeaten rows, three attempts each at 3 s: dL min 0, median 0, max 0,
**0/20 positive**; and the squeeze's exact 40-digit side equals the delivered side on every row, so no attempt
was ever in a position where legality could matter.

**Why every row is zero.** One relaxation sweep costs 5.3 s (n = 33, 13 patches), 72.6 s (n = 439, 194 patches)
and 163.3 s (n = 942, 426 patches) at 374-410 ms per patch solve — 1.8x to 54x the per-attempt budget. The
deadline check sits between patches, so the sweep is cut early and the pose never leaves the delivered side.
Where a sweep does complete (n = 33 with a 10 s deadline) the squeeze reaches 5.998000642275 (-2.0e-3) and
legalisation pays it back to 6.497795892793: a **net loss of 4.98e-1**.

**Verdict, corrected.** Run 124's "cannot hold a shrink" is narrowed: no gain where the mechanism ran,
**untested at scale**, with throughput of the patch solve (not geometry) as the named bottleneck. Doc 83
sections 3-4 rewritten; the earlier partial-sweep magnitudes are kept with their regime named.

**Band re-run (doc 84).** `resqueeze.py --corrected`, 60 s per band, on k = 26 (control and insert) and k = 32:
**no beat on any band**. k = 26 settles at 26.0000000016 (control) and 26.0000000037 (insert); k = 32 drives the
999-cell pose to 31.906664808 with 4.13e-3 penetration and the first near-legal rung (f = 0.1) lands at
35.097331289, 3.1 above the grid side. **Null confirmed, violation counts (76, 79, 17) retracted** as artifacts
of the unpenalised intra-patch pairs and the empty patch list. Both runs are sweep-limited and say so.

**Checks.** structure --control green (100 % recovery of 3.75e-3, absorb of 0.3); sqscore 22.218056945, 553
beats, 447 grid; record_guard OK; perturb, anchor_chain, void_insert, true_geom selftests green; glm_wheels
--audit 657 functions, 0 offenders; submission.csv and WHITEBOARD.md untouched. Entries docs 83 (rewritten),
84 (new).

## Run 126 — the patch solve is 57-67x cheaper, and the structure route's null survives completed sweeps

**Request.** Accelerate the patch-solve throughput so relaxation sweeps fit inside a budget; re-run the 20-row
structure table with a budget where sweeps actually complete, writing `workspace/push/structure125_sweeps.json`
and updating doc 83 / this log; keep every guard green.

**Where the time went.** Profiling (`probe126_profile.py`) put essentially all of it inside L-BFGS-B: a median
9-cell patch is 27 variables, scipy's 2-point finite differences spend 3c+1 = 28 objective calls per gradient,
and one objective call copied three n-element arrays and ran `pen_vec` over ~150 pairs at **43 us** — 28 x 120
iterations x 43 us = the measured 145-153 ms per patch (264 ms when all 33 cells of n = 33 fall in one patch).

**The acceleration.** Two steps, neither touching the function being minimised: the pose is compacted to the
patch plus its neighbourhood, and the gradient is first batched into one stacked call (2.2 ms) and then made
**analytic** — the derivative of the max-separation over the four edge normals, including the rotating axis and
the `hx(theta)` cusp at theta = 0 (0.27 ms). `--check-solver` verifies it against scipy's own finite differences
at three **generic perturbed points** (6.6e-6, 8.7e-6, 1.25e-5 relative, same final objective to 1e-22) and
measures 57-67x. That control earned its keep immediately: the first batched gradient agreed with scipy at the
start pose to 1.7e-17 and was **2.7e7 wrong one step away**, because it perturbed the pose captured when the
problem was built instead of the `z` it was handed.

**Sweeps now fit.** 5.3 s / 72.6 s / 163.3 s per sweep at n = 33 / 439 / 942 become **0.4 s / 1.0 s / 3.2 s** at a
relaxed pose, and ~9 s at n = 942 at a stressed pose with `--iters 10`. `--control` stays green
(A: **100.0 %** recovery of 3.75e-3; B: 0.3 displacement absorbed at 4.0030).

**Two more findings.** (a) At a fixed wall clock, fewer L-BFGS iterations per patch visit and more *completed
sweeps* leave a lower residual penalty (n = 662, 25 s: 2 sweeps and 6.60e-3 at `--iters 20`, 1 sweep and 1.12e-2
at 120), so the cap is a throughput choice with the objective unchanged. (b) Run 125's driver handed the whole
per-attempt budget to `relax`, which sweeps until its deadline, so the projection stage always ran with zero time
left: every row was judged on a pose nobody had tried to legalise. The budget is now split **60/40**.

**The re-run (doc 83 section 3).** 20 rows, 20 s per attempt, `--iters 10 --proj-iters 40`: **a completed sweep on
20/20 rows**, **19/20 squeezes reach `L0 - 4e-3`** (all but n = 1, which has nothing to move), and **dL is 0 on
20/20**. The residual penetration after projection grows from 1.1e-4 (n = 33) to 1.6e-2 (n = 942), so the
expansion ladder needs f = 1 % up to n = 393 and f = 10 % beyond: **payback 4.6e-2 at n = 33 and 3.0 at n = 942,
i.e. 10x to 750x the gain being banked.** 10,415 patch solves in 359 s of compute.

**Verdict.** Run 124's null is **reinstated on evidence rather than inference**: with sweeps completing, the
squeeze is found every time and legality is what refuses it, so the route has **no tail**. The move that would
matter is a legal rearrangement — a row slide or a block swap into a void — not a penalty walk that compresses
first and asks for forgiveness later. Docs 83 (rewritten around the completed-sweep table) and 85 (new:
throughput, the gradient, the two driver findings).

**Checks.** structure --control green (A 100.0 %, B 4.0030); --check-solver green; sqscore **22.218056945**, 553
beats, 447 grid; record_guard OK; perturb, anchor_chain, void_insert, true_geom selftests green; glm_wheels
--audit **657 functions, 0 offenders**; py_compile OK; `submission.csv` and `WHITEBOARD.md` untouched.

## Run 127 — the legal rearrangement move: it fires on every row and shrinks none

**The move.** `scripts/legal_slide.py`: band slides (a row or column translated along the wall it is parallel
to), single-cell slides, and a block swap into a void. Every candidate is accepted only if the exact 40-digit
separating-axis slack **at the destination** is `>= 0`, so the pose is legal at every accepted step and nothing
is ever compressed into overlap to be repaired later. Only moved-vs-unmoved pairs are tested, which is
*complete* rather than a sample: a common translation preserves the moved group's internal offsets exactly in
`Decimal`, so those pairs cannot change, and unmoved pairs cannot either.

**Five controls, all green.** P (positive, tighten): a 4x4 grid with one row displaced by 0.25 in `u` goes from
side **4.25 to 4.00** with one legal move, and the resulting pose is re-checked pair by pair — the accepted move
is certified, not assumed. N (negative, refusals): three single-cell moves into overlap are refused with exact
slacks **-1** at pair (5, 6), **-1/2** at (5, 6) and **-1** at (5, 1). N3 (negative, regression): a cell moved
4 units onto a *distant* occupied cell is refused at exact **-1**. N2 (non-vacuity): a free cell slides 1/2 into
empty space and *is* accepted, so the refusals above are about overlap and not about the move never firing.
V (positive, block swap): a 3x3 grid with its centre removed yields **7 exact seats**, the outside cell swaps
into the hole at slack exactly **0**, and the side falls **5.00 to 3.00**.

The three refusals are single-cell on purpose: in a grid a band slide along its own wall is legal by
construction, so an earlier negative control built on a band was testing nothing.

**The bug the sample found.** The first `check_move` tested the mover's **old** neighbour list, which is sound
for a short step and wrong for a long one — a cell slid 9.5 units passed *over* its old neighbours and landed on
a cell that had never been in its list, and the move was accepted. The first sample run gave it away by
reporting wall clearances of **3.3, 9.5, 7.7, 6.7, 6.5 units** on poses that are jammed at 1e-10, identical on
all four walls. The fix looks the pairs up at the destination (`near_at`), and N3 is its regression test. This
is the failure mode the whole line of work exists to avoid — except the *checker* was the one hoping, which is
worse, because a locally-sound legality test makes every downstream number look better, never worse.

**The sample.** Six unbeaten rows (33, 159, 439, 662, 883, 942), 20 s each, budget respected. **Slides accepted:
0 on 6/6. Void swaps: 1 on every row. dL: 0 on 6/6 — no row beats its delivered side.** Wall clearance is
**3.33e-10, 1.54e-10, 9.50e-11, 7.70e-11, 6.70e-11, 6.50e-11**: every wall cell has under 1e-9 of legal room
before it touches its neighbour, while the move ladder's smallest step is 1/512, so no slide can fire — and
that is a measurement, not a budget effect (rows 33 and 159 finished the whole analysis in 1.7 s and 6.4 s and
still accepted nothing). The swap is legal and **side-neutral**: the vacated cell is one of a full column on
that wall, so the wall is redefined rather than moved. On n = 33 and n = 159 — the two rows where the
independent whole-pose 40-digit pass fits in the budget — the swapped pose is the delivered side with **0
violations**.

**Verdict.** The move set is live, exact, and legal on real rows; it does not shrink a delivered row. That is
the third instrument to say the blocker is structural (polish ceiling 0.00000 at 12/12 rows; legalising a
squeeze costs 4.6e-2 to 3.0; perturbation dL 0 on 20/20). The named next step is to run this move set on the
**relaxed** poses the projection stage produces, where clearance is 1.1e-4 to 1.6e-2 and a legal slide has room
to fire.

**Doc 85, audited.** Every sweep-time figure now carries its provenance: per-patch rates are **measured**
(2.1-2.4 ms warm, 374-410 ms pre-change), every "sweep time" is **estimated** by multiplying that rate by the
patch count (run 125's 5.3 / 72.6 / 163.3 s and run 126's 0.4 / 1.0 / 3.2 s — no sweep ever completed in run
125), and completion is **counted**, with a per-row appendix over all 20 rows of the re-run (**20/20 rows with
at least one completed sweep**, 18/20 also aborted one). One number is corrected: the n = 33 pre-change column
read 264 ms and is **517 ms** on the first (importing) call, 264 ms being the warm batched figure.

**Checks.** structure --control green (A 100.0 %, B 4.0030, absorbed at 4.0030358954); --check-solver green
(batched vs scipy-FD f 2.400972e-17 vs 2.400934e-17, 65.5x); perturb, anchor_chain, void_insert, true_geom
selftests green; sqscore **22.218056945**, 553 beats, 447 grid; record_guard OK; glm_wheels --audit **678
functions, 0 offenders** (657 + `legal_slide`'s 21); py_compile OK; `submission.csv` and root `WHITEBOARD.md`
untouched. Docs: 86 (new), 85 (audited); record `workspace/push/legal_slide127.json` and `.log`.

## Run 128 — the move set on the relaxed poses: no squeeze is convertible, and the cost is `p · L`

**Request.** Run the legal move set on the relaxed poses the projection stage produces, where clearance is
`1e-4` to `1.6e-2` rather than `1e-10`; report per-row dL, moves accepted and whether any squeeze becomes
convertible; keep the five controls and every guard green.

**The pipeline.** `legal_relaxed.py` drives run 126's squeeze + projection unchanged (20 s, `--split 0.6`,
`--iters 10`, `--proj-iters 40`), hands the pose over as `repr(float)` strings (exact for the float64), and from
there everything is `legal_slide`'s `Decimal` at 40 digits: an exact whole-pose scan, the **minimum uniform scale**
that makes the pose legal (bisected; a pair's slack is monotone in the scale), then the legal moves. The relaxed
pose is *not* legal, so it has to be legalised before a move can be legal at all, and the cheapest legalisation
the pipeline's own family admits is that minimum scale — not a `10^k` ladder rung.

**The result, 6 rows (33, 159, 439, 662, 883, 942).** Squeeze reproduced on 6/6 (`−3.93e-3` against the `4e-3`
target). Residual depth **3.59e-3 … 5.21e-2**, `f*` **1.0036 … 1.0531**, payback **1.80e-2 … 1.59** against the
`3.9e-3` banked: **4.6× to 401× the gain**, dL **−1.40e-2 … −1.59**, **0/6 convertible**. After legalisation the
clearance is **2.8e-3 … 6.1e-2** — five to seven orders above a delivered pose's `1e-10` — and the moves do fire:
**7 accepted per row** (4 ladder + 3 at the side-minimising bisected step). They recover **1.3e-5 … 2.6e-4**, i.e.
**0.005 % … 0.07 %** of the payback. No void swap fires: no unit seat is free in a pose already `4e-3` inside the
delivered side.

**The law.** Payback `= p · L` — the depth times the side — reproducing the measured payback to **1 % for
n ≥ 439** (0.83 at n = 33, where the binding spread is under `L`). Convertibility needs
`p < gain / L`: **6.5e-4** at n = 33 down to **1.3e-4** at n = 942; the projection leaves `p` over that bar by
**5.5× to 407×**. So the local continuous stage cannot be the one that pays for legality, and the combinatorial
stage now has a number to hit.

**Three new controls, and two bugs they caught.** E (the largest legal step is not the useful step: 2 units of
legal room, 1e-3 of useful step; the side is convex in the step, so a ternary search finds it), F (`f*` equals
`1/(1−1e-3)` to twelve digits and the payback is exactly `3d`, the spread, not `d × side`), S (the `REACH` sweep
agrees with the O(n²) pass on **99** violations and their worst slack, on a **compressed** pose — vacuous
without the compression). Bug 1: `wall_cells`' exact edge equality breaks after a scale, so the first smoke test's
"clearance 0 / 0 moves" was its own empty wall set, not the geometry — fixed with `WALL_TOL = 1e-18`. Bug 2: the
written claim that the ladder cannot take a 1e-3 gap was **wrong** — it fires by overshooting, and it is the side
gate, not the step size, that decides; run 127's zeros were `1e-10` of room, where no positive step is legal.

**One figure corrected.** Docs 85/86 quote `1.1e-4 … 1.6e-2` as the residual penetration; that is
`post_project_pen`, the **sum of squared penetrations** (`total_pen(...)[0]`), not a depth. The depth measured
here is `3.59e-3 … 5.21e-2`, so the clearance promise was real and the pose is more penetrated than the number
implied. The old `4.6e-2 … 3.0` paybacks stand as the ladder's cost; the minimum scale is `1.80e-2 … 1.59`, a
2.5× reduction that still loses on every row.

**Checks.** `legal_slide --selftest` **8 controls** green (P, N, N3, N2, V, E, F, S); `structure --control` green
(A 100.0 %, B absorbed at 4.0030358954); `--check-solver` green (86.0× / 57.9×, |df| 3.78e-22); `perturb`,
`anchor_chain`, `void_insert`, `true_geom` selftests green; `sqscore` **22.218056945**, 553 beats, 447 grid;
`record_guard` OK; `glm_wheels --audit` **684 functions, 0 offenders** (678 + `legal_slide`'s 6 new); `py_compile`
OK; `submission.csv` and `WHITEBOARD.md` untouched. Doc 87 (new); record `workspace/push/legal_relaxed128.json`
and the two `.log` files.

## Run 129 — screening the combinatorial moves by the `p < gain / L` bar: none passes

**Request.** Test arrangements from combinatorial moves (teleport, 2x2 block rotation, void swap) at
`L0 - 4e-3` on ~10 unbeaten rows across 3-5 seeds each, report median `p` and spread rather than one draw,
stop early where a row/seed is clearly above the convertibility bar `p < gain / L`, attribute by move family,
write doc 88 and keep every guard green without touching doc 87's numbers.

**The screen.** `p_screen.py` runs `structure.attempt`'s squeeze-and-project (8 s per draw, unchanged from run
126), measures the exact depth `p` with `legal_slide.check_pose`, and compares it with the draw's **own** bar
`gain / L0`. A candidate under the bar is converted; one inside a 10x margin is priced on request and earns the
row two more seeds; one further out is recorded and stopped. Ten rows (33, 75, 160, 250, 350, 439, 560, 662,
770, 883) x 3 seeds x 4 families = **128 candidates**.

**Result: 0 of 128 under the bar.** 99 over it, 29 with no candidate at all. Closest is **2.58x**, and it is the
*control* (plain squeeze) at n = 33; the best combinatorial draw is 2.61x (void swap) and 2.62x (displace). The
best family by median `p` changes with the row (plain at 5 rows, displace at 3, rotate at 2), so the depth is
set by the row's scale, not by which cell moved. Rotation is the worst family by median ratio (293x against
141-142x) and is systematically worst on the large rows (658x at n = 439); it disturbs the pose more than the
projection can repair.

**The void-swap family had to be implemented to be tested.** `structure.attempt`'s kind 1 samples a free-space
point with 1.02 clearance and **found one in 0 of 32 draws** -- every kind-1 candidate was its displacement
fallback, so the teleport family was never instantiated. The available void move is run 127's legal one (a wall
cell to an exact unit-lattice seat, then squeeze); it found a seat in **3 of 32 draws**, all at n = 33, and none
above that row. A narrower first version (one seeded cell per wall) found 1 in 31 -- the widening is what makes
availability a measurement. Where available it lands at 2.61x, i.e. no better.

**Confirmations at 20 s.** The best draw of each family (all at n = 33) was re-run at 2.5x the budget with the
full exact conversion, so the screen is checked against a dL instead of assumed: ratios **2.58x / 2.51x /
2.86x / 2.79x**, and every one lost side -- **dL -4.573e-3 / -4.348e-3 / -5.507e-3 / -5.267e-3**, all certified
at 40 digits with 0 violations. `p` moved by under 9 % against the 8 s values, so the screen is not a budget
artefact. The crossing is `p* = gain/(0.83 L) ~ 7.8e-4` at n = 33, and the best draw is 2.1-2.6x above it; at
n = 770 and 883 the requirement is 700x and 580x away.

**Verdict.** A random single-cell combinatorial move changes *where* the overlap is, not *how deep*: it cannot
supply the factor doc 87's bar asks for. The order-of-magnitude gaps are all on the large rows, and the only row
within reach needs a 2.1-2.6x reduction in depth -- which is an arrangement-level, not a move-level, change.
Doc 87's numbers are unchanged (its record is read by control 1, not rewritten).

**Checks.** `p_screen --selftest` **4 controls** green (bar arithmetic reproducing doc 87's n = 33 row exactly,
the decision function's five cases, non-vacuity, and a real 407x rejection); `legal_slide --selftest` **8
controls**; `structure --control` and `--check-solver`; `perturb`, `anchor_chain`, `void_insert`, `true_geom`
selftests; `sqscore` **22.218056945**, 553 beats, 447 grid; `record_guard` OK; `glm_wheels --audit` **684
functions, 0 offenders**; `py_compile` OK; `submission.csv` and `WHITEBOARD.md` untouched. Doc 88 (new); records
`workspace/push/p_screen129.json` and `p_screen129_confirm.json`.

## Run 130 — the full range, score leverage, and a constructed pocket net: no candidate

**Request.** Audit the whole row range (including `n > 1000`) and rank every unbeaten row by the marginal score
a unit of side buys, so budget goes to high-leverage rows instead of uniform spacing; then build a structurally
lower-residual arrangement (doc 88 §7) on the top-ranked rows with the exact-field/primitives, measuring its
pre-relaxation side and residual `p` against the `p < gain/L` bar; then log it in doc 89 and keep every guard
and control green.

**The range.** `submission.csv` is 500,500 square entries over **1,000 rows, `n = 1..1000`** — the scored range,
and `sqscore.guard()` asserts 1,000 rows. `json/extended_table_5000.json` measures **`n = 1001..5000`** (4,000
rows), and doc 08 constructs designs to 9,900; nothing above 9,900 is measured. Unbeaten rows: **447 scored
(31 area-optimal `n = k^2`, 416 with room) and 3,195 in the extension (39 / 3,156)** — 3,642 of the 5,000 rows
measured, and 79.9 % of the extension against 44.7 % of the scored window.

**Leverage.** `d(score)/dL = -1/sqrt n`, so the row weight is `sqscore.marginal(n) = 1/sqrt n`. The top 20 rows
by that weight hold **2.013853 of the 416 scored rows' 7.195366 ceiling — 28.0 %**; but nine of the 20 are
**proved optimal** (`s(2)=s(3)=2`, `s(6..9)=3`, `s(14)=s(15)=4`, `s(24)=5`, `s(35)=6`) and hold **1.124859 =
55.9 %** of that top-20 room. The band price recomputed from the rows (frontier `m*` = largest beaten row of the
band) reproduces doc 75 — `k=32` `V=25.119` `d=+0.119`, `k=23` `19.530/+0.530`, `k=5` `-0.131` — and the
intersection of high leverage, area-affordable price and open status is exactly **`n = 20..23`** (band 5,
`d = -0.131`) and then **`n = 12, 13`** (band 4, `+0.032`). Above 1000 the price is not merely negative but
enormous (`k=33` **-28.08**, `k=36` -22.10): the extension's frontiers spend a third of their void budget where
the scored frontiers spend 87-99.9 %.

**The construction.** The four-corner pocket net, in `Q(sqrt 2)`: an `a x a` upright block in each corner and
one 45-degree cell at the centre, contacts exact, `L = 2a + sqrt2/2`, `n = 4a^2+1`, beating the grid by exactly
`1 - sqrt2/2 = 0.292893` with `p = 0`. At `a = 1` it is `2 + sqrt2/2 = s(5)`, the *proved* optimum — the
control is a theorem, not a plausibility check. It is **rigid**: over 384 `(a,b,p)` candidates the arithmetic
beats the grid 12 times and the exact constraint set admits **8**, all `p=1, a=b, n ≡ 1 (mod 4)` — the diagonal
pair forces equal corners, containment forces `p/sqrt2 <= a`, and then `L < k` needs `p < sqrt2`. Its density
deficit is `2 sqrt2 a - 1/2 ~ 2.83a` cells, so at `k=32` it gives up 41.9 cells to save 0.2929 of side.

**Against the tables.** Over the 35 rows `n = 4a^2+1 <= 5000`: the family is **never** better in the scored
range (the table beats it on 14 of its 15 rows by 0.032-0.186) and **better on 11 extension rows** by
0.042-0.293 (median 0.234) — e.g. `n = 1157` 34.970563 -> 34.707107. Unscored, so nothing is promoted; what it
shows is that the extension's sides are not tight, consistent with its -28 void price.

**The residual measurement.** Built at the row's own count (windmill + wall-to-wall columns) and measured at
`L_t = k - 1/8`: `p = sqrt2/2 + 1/8 + (columns-1)` exactly — a **constant**, while the bar `(1/8)/L_t` falls
like `1/L`. So `p/bar` is **19.1x** at `k=3` (n=6,7), 32.4x at `k=5` (n=20,21), 87.8x at `k=4` (n=12,13) and
**722.2x** at `k=32` (n=1001-1024). The exact anchor grammar was measured too, and reported as a limitation:
`settle(6, 3)` builds 6/6 in 8.9 s, `settle(6, 2.99)` reaches 5/6 at a 60-node cap in 36.3 s, and `settle(10,
3)` does not close in 300 nodes / 120 s.

**Verdict.** No candidate; `submission.csv` and root `WHITEBOARD.md` untouched; score `22.218056945`, 553 beats,
447 unbeaten rows, unchanged. The budget answer is `n = 20..23` then `12, 13`; the construction answer is that a
closed-form exact-contact family pays at one count per band and nowhere else.

**Checks.** `range_leverage --selftest` **5 controls** (score re-derived from `table.json`'s L strings, 553/447,
`ceiling = 0` exactly at `n = 4, 100, 961`, strict monotonicity of `1/sqrt n`, doc 75's band price reproduced);
`construct_seam --selftest` **4 controls** (`windmill(1) = s(5)` with `exact_gate` worst penetration 0, refusal
at `L - 1/100` with exact overflow `1/100`, 8/384 rigidity, row 5 equal to the pad); `p_screen --selftest` 4;
`legal_slide --selftest` 8; `structure --control`, `--check-solver`; `perturb`, `anchor_chain`, `void_insert`,
`true_geom`; `sqscore` **22.218056945** (553 / 447); `record_guard` OK; `glm_wheels --audit` **684 functions, 0
offenders**; `py_compile` OK. Doc 89 (new); records `workspace/push/range_leverage130.json` and
`construct_seam130.json`.

## Run 131 — band 5 by theorem, the 11 rows certified, and what the stored poses are

**Request.** Attack `n = 20..23` (band `k = 5`, `d = -0.131`) directly in `Q(sqrt 2)` — construct an exact-contact
arrangement below `L = 5`, or exhaust/bound the contact-lattice family with an exact proof; certify the 11
pocket-net extension rows and update the extension census without touching `submission.csv`; diagnose the 33
stored poses behind the `-22..-28` void deficit and test whether repairing them generalises; log in doc 90.

**Band 5.** The delivered rows 20–24 are the plain 5×5 grid (`src = grid`, one angle class `0.0`), and the band's
frontier is `n = 19` at `4.8856180847`. The target is only *sub*-5: 20 cells in `5 - eps` leaves 4.9 unit^2 of
void, the same 79.6 % density the 19-cell pose already has. **The pocket mechanism is provably 3 cells short.**
For four upright corner blocks `a_i x b_i` in exact contact with one 45° cell, the four contact equations give
`(a1+b1)+(a4+b4) = (a2+b2)+(a3+b3) = 2L - sqrt2`, i.e. `L = (s+sqrt2)/2` with `s` integer; `L < 5` forces
`s <= 8` (`s=8` -> `4.7071`, `s=9` -> `5.2071`), and `a*b <= (a+b)^2/4` then caps the corners at 16 cells:
**n <= 17**. Enumerated too — 604 admissible tuples below 5, maximum 17, attained by `windmill(2)` at
`4.7071067811` with `exact_gate` penetration `0`, so the bound is tight and the enumeration is not blind. A pure
tilted block cannot substitute: `(p+q)/sqrt2 >= sqrt(2pq) > sqrt(pq)`, so 20 cells in one would need
`L >= sqrt(40) = 6.3246`. No arrangement found; the exact anchor-closure builder places 6 of 20 at a 6-node cap
(3.0 s) — recorded as a budget measurement, not a proof. **No candidate, nothing promoted.**

**The 11.** Each pocket pose is now gated exactly (containment + every pair that can overlap, with the sound
prune `|dx|,|dy| < sqrt2`): all 11 return `ok`, 0 violations, worst penetration exactly `0`. Certified sides
`34.707106781187` (n=1157), 40.707…, 44.707…, **48.707… (n=2305, was 49.0)**, 50.707…, **52.707… (n=2705)**,
54.707…, 58.707…, **62.707… (n=3845)**, 64.707…, 68.707… — gains 0.0416–0.2929. Three rows move **tie ->
beaten**, so the extension's unbeaten count goes **3,195 -> 3,192** and the full measured range **3,642 -> 3,639**;
the scored range is unchanged (553/447). The certified sides are written as a patch
(`json/extended_table_5000_certified.json`, 11 rows with their gates); the run-41 table stays byte-identical and
`submission.csv` is untouched.

**The 33 stored poses.** 28 of 33 use exactly two angle classes `{0, pi/4}` (Göbel, 47–51 % tilted); every pose
has thousands of pairs at *exactly* zero slack (2,470…13,338) and no overlaps, so they are contact structures, not
sloppy ones; each pose's non-contact pairs share a **single uniform gap** (8 pairs at 0.0607 for n=1028; 942 at
0.1011 for n=1765; five values in total: 0.0251, 0.0398, 0.0459, 0.0607, 0.1011); and a 0.5-grid probe finds **no
free square of either orientation** in any pose above 2000 (best centres `-0.0208…-0.2433`, i.e. inside cells).
So the `-28` is not a defective pose: `d(k) = V - (j*-1)` is negative because the extension's frontiers sit 36–61
cells below `k^2` where the scored bands sit 18–26, so the band's area budget (60 at `k=33`) dwarfs the pose's
void (31.9); `n` exceeds `floor(L)^2` by only 1–60, i.e. 97 % occupancy. **Repair does not generalise**: the
sheet's `delta` is a clearance in one direction while the side is the max of two extents, so closing it moves
nothing; recovering it needs re-tilting (off 45°, out of `Q(sqrt 2)`), i.e. a rearrangement. The only
certificate-bearing family still gains a fixed 0.2929 at `n ≡ 1 (mod 4)` and nothing else.

**Verdict.** Nothing promoted; `submission.csv` and root `WHITEBOARD.md` untouched; score `22.218056945`, 553
beats, 447 unbeaten rows, unchanged. The extension gain (11 certified sides, 3 rows tie -> beaten) is C4 material
in the unscored range only.

**Checks.** `band5 --selftest` **4 controls** (bound 17 attained by `windmill(2)` with gate 0; `s=8` vs `s=9`;
`(p+q)/sqrt2 >= sqrt(2pq)` on 64 `(p,q)`; the 5×5 grid holds 25 at `L=5`); `ext_census --selftest` **4** (windmill
clean; duplicate cell refused with penetration exactly 1.0; pocket row 5 reproduces the scored pad and all 11
certified rows are `n > 1000`; 33 poses, tilted share 0.50 at n=2036); `range_leverage` 5; `construct_seam` 4;
`p_screen` 4; `legal_slide` 8; `structure --control`, `--check-solver`; `perturb`, `anchor_chain`, `void_insert`,
`true_geom`; `sqscore` **22.218056945** (553 / 447); `record_guard` OK; `glm_wheels --audit` **684 functions, 0
offenders**; `py_compile` OK. Doc 90 (new); records `workspace/push/band5_131.json`,
`workspace/push/ext_census131.json`, `json/extended_table_5000_certified.json`.

## Run 132 — beaten-row leverage, the slack census, and the payback on delivered rows

**Request.** Rank the beaten (not proved-optimal) scored rows by unclaimed room `(L - sqrt(n))/sqrt(n)` and
current slack; run a bounded tightening pass with coordinates *and* angles free on the top of that ranking,
gating every candidate exactly and promoting only C1–C4 passes; log in doc 91.

**The ranking.** `room = L/sqrt(n) - 1` is the row's own score. Two rows are filtered as proved-optimal — `n = 5`
(`2 + sqrt2/2`) and `n = 10` (`3 + sqrt2/2`); the other proved values are grids or `n = 3`, so they never enter.
That leaves **551 rows holding 14.639746101** of the 22.218056945 (the 449 grid rows hold 7.578310844). Top of
the list: `n = 11` (3.877083591506, room 0.168985), 18 (0.136763), 17 (0.133983), 19 (0.120838), then 26, 29, 28,
27, 39, 38. The room is a **long tail**: the top ten hold 7.8 % (1.142559), and band by band it is 0.169 at
k=4, 0.392 at 5, 0.403 at 6, then flat 0.42–0.57 across 26 bands to k=32. `n = 17` is delivered at 4.675530 —
*below* the pocket's 4.707107 — so the band-5 frontier is not the pocket, consistent with run 131.

**The slack census (exact, all 551 rows).** A uniform contraction about the box centre is legal exactly while
`g >= max over pairs of (min over axes of (h_a+h_b)/|d.q|)`, computed in Decimal at 40 digits and re-gated with
`legal_slide.check_pose`. Result: **0 loose**, 246 at the `finalize` pad (`g = 1 - 1.8e-9`), **305 exactly tight**
(`g = 1` to 40 digits); `g` ranges over `[0.99999999959, 1]`; the largest free gain anywhere is 4.745e-09 of side
and the sum over the 551 rows is 4.798e-07 — the pad, not a pose property. **Every delivered beat is a fully
jammed contact structure: there is no slide and no shift that reduces a side.**

**The bounded pass.** `structure.attempt` from the *delivered* pose (patch relaxation of `(x, y, t)`, angles
free) to `L0 - 0.004`, then `p_screen.measure` and `p_screen.convert` at 40 digits. Ten top-leverage rows, two
seeds, 8 s each: **20 attempts, 20 conversions, 0 positive dL**; `dL` in `[-0.1305, -0.0021]`, median `-1.881e-2`.
Fitting `dL = delta - c p L` gives **c = 0.578–0.835, median 0.745** (doc 87's analytic 0.83, less what the band
slides and exact tightening recover); `p` is within a factor of two of `delta` in every attempt because the pose
has no slack to give. Summed at the rows' margins the attempts would cost `-0.1426` of score. The smallest
overlap (`n = 27` seed 1, `p = 1.553e-3`) gives the smallest loss (`-2.083e-3`) — the ordering of `p` is the
ordering of `dL` almost row for row.

**Verdict.** Nothing promoted; **551/551 jammed, 0/20 moved**; `submission.csv` and root `WHITEBOARD.md`
untouched; score `22.218056945`, 553 beats, 447 unbeaten, unchanged. A bounded tightening can only pay on a pose
that already has slack, and the census showed that set is empty — so a scored row can only move by a
*constructive* pose at the row's own count, not by tightening the delivered one.

**Checks.** `beaten_leverage --selftest` **4** (tight grid `g = 1`, gain 0; loosened grids at 1.05 and 1.25
contract to exactly 0.1 and 0.5 with `g = 1/s` — the control that caught the max-over-axes rule bug giving
`g = 1.9` on a legal grid; the real n=18 pose legal at 40 digits and gaining at most the pad; a duplicated cell
refused with one violation); `range_leverage` 5; `construct_seam` 4; `band5` 4; `ext_census` 4; `p_screen` 4;
`legal_slide` 8; `structure --control`, `--check-solver`; `perturb`, `anchor_chain`, `void_insert`, `true_geom`;
`sqscore` **22.218056945** (553 / 447); `record_guard` OK; `glm_wheels --audit` **684 functions, 0 offenders**;
`py_compile` OK. Doc 91 (new); records `workspace/push/beaten_leverage132.json`,
`workspace/push/tighten132.json`.

## Run 133 — the pure band-slide path, with no squeeze stage

**Request.** Test legal band-slide tightening *directly* on the delivered poses of the top-leverage beaten rows
(no squeeze stage), prove the path is live first with a synthetic gapped/slideable pose, report per-row `dL`, and
fold the findings into doc 91 without altering its run-132 numbers.

**Liveness (4 controls, all green).** A: the library's 4x4 with a row shifted 0.25 — ladder path fires, side
`4.25 -> 4.0` in 1 move. B: the same pose with a `1e-3` gap — the exact-step path fires where the ladder's 1/512
rung cannot see the gap, side `4.001 -> 4.00000069`. C: **real combinatorics** — delivered `n = 17` with a `0.05`
gap inserted under its top wall: side `4.725530095176 -> 4.675530095138`, `dL = 0.050000000038`, 3 moves, 0
violations, i.e. the gap recovered to `3.8e-11` of the delivered reference using the same 17 cells and angles.
D: a tight 4x4 grid — 0 moves, `dL = 0` exactly (the null is not vacuous).

**The delivered poses (top 20 by room, 12 s each, `legal_slide.tighten` 8 rounds then `tighten_exact` 8 rounds,
every wall's cells tried as band, single cell and whole wall set, a move taken only if the side strictly
shrinks).** **20 rows: 0 moves accepted, 0 violations, `dL = 0` exactly on every one**, 0 rows exceeding run 132's
slack bound. The clearance census explains the null rather than the budget: on **nine** rows a single wall cell
has real room (`0.451` at n=18, `0.464` at n=38, `0.413` at n=55, `0.380` at n=29, `0.375` at n=68, `0.172` at
n=27, `0.102` at n=39, `0.050` at n=52), yet the **whole wall set** moves by at most `4.2e-10` on every row —
the `finalize` pad — so the extreme is defined by a cell in a different band that cannot move. The freedom is
**interior** and never reaches the bounding box.

**How it complements `g* = 1`.** Run 132's contraction bound is about *scaling* (all coordinates by one factor);
a band slide is *one band translating*, outside that family, so a positive `dL` here would not have contradicted
`g*`. It returns zero anyway, for a different reason: not "no room", but "room that does not reach the boundary".
Two independent single-parameter families — scale and single-band translate — both fail to reduce a side, and the
nine rows where run 132 allows the pad (`1.6–1.7e-9`) are consistent: that slack is reachable by a scale, not by
a slide, and no row exceeds its bound.

**Verdict.** Nothing promoted; 0/20 rows reduce a side by legal moves alone; `submission.csv` and root
`WHITEBOARD.md` untouched; score `22.218056945`, 553 beats, 447 unbeaten, unchanged. §1–§4 of doc 91 are
unchanged; the new findings are its §5.

**Checks.** `pure_slide --selftest` **4** (A–D above); `beaten_leverage` 4; `band5` 4; `ext_census` 4;
`range_leverage` 5; `construct_seam` 4; `p_screen` 4; `legal_slide` 8 (P, N, N2, N3, E, F, S, V); `structure
--control`, `--check-solver`; `perturb`, `anchor_chain`, `void_insert`, `true_geom`; `sqscore` **22.218056945**
(553 / 447); `record_guard` OK; `glm_wheels --audit` **684 functions, 0 offenders**; `py_compile` OK. Record
`workspace/push/pure_slide133.json`.

## Run 134 — the band-slide null over all 551 beaten rows, and why it is geometric

**Request.** Extend the run-133 pure band-slide test from the top 20 rows to all 551 beaten rows, keeping the
controls green, and say plainly whether any tightening family remains worth testing.

**Coverage.** `pure_slide.py --all` over the 551 rows of `beaten_leverage.rank` (proved optima `n = 5, 10` still
excluded), in four rank-index chunks, 1 s of search per row plus the exact per-wall diagnostics; merged record
`workspace/push/pure_slide134_all.json`. Controls: A–D green, plus a new **E** which is load-bearing — on the
library's gapped 4x4 the extremal cell cannot move alone (`0`) while the band through it moves `0.25` and the
slide recovers `dL = 0.25`, so a per-cell "pinning" test cannot replace the move set. That control exists because
this run's first draft used exactly that wrong argument (adding cells to a group removes internal constraints, so
pinning is not monotone).

**Result.** **526 rows `dL = 0` exactly; 25 rows between `2.0e-13` and `5.5e-13`** (the side-minimising search's
tolerance, five orders below the `finalize` pad); **0 rows above `1e-9`**; 47 moves accepted, all worthless; **0
violations at 40 digits over all 551 final poses**. The largest `dL` in the table is `5.517e-13` (`n = 917`).

**Why (the part that matters).** The side is `max(span_x, span_y)` and a band/single-cell/wall-set move
translates along one axis only. **507 of the 551 rows have `span_x = span_y = L`**, so no single-axis move can
reduce the maximum — and all **507 return `dL = 0` exactly**, an impossibility rather than a search result. The
**44 rows with one binding axis** are precisely where the 25 tiny `dL` values live. Exactly shrinking both spans
at once is a uniform contraction, which run 132's `g* = 1` forbids at 40 digits: the two instruments are the two
halves of one statement.

**Verdict and recommendation.** No tightening family is left: uniform contraction (551/551 forbidden, exact),
single-axis translation (551/551 null, 507 impossible by geometry), squeeze-and-legalise (20/20 negative under
`dL = delta - c p L` with `p ~ delta`), and the void swap (no free square in any measured pose). **Spend the next
budget on constructive poses at a row's own count** — and start with the 44 one-binding-axis rows, which are the
only scored rows where a single-axis reduction is even geometrically permitted, and with band 5 (`n = 20..23`),
where run 131 proved the pocket is 3 cells short and a new mechanism is needed. Nothing promoted;
`submission.csv` and root `WHITEBOARD.md` untouched; score `22.218056945`, 553 beats, 447 unbeaten.

**Checks.** `pure_slide --selftest` **5 controls** (A–E); `beaten_leverage` 4; `band5` 4; `ext_census` 4;
`range_leverage` 5; `construct_seam` 4; `p_screen` 4; `legal_slide` 8 (P, N, N2, N3, E, F, S, V); `structure
--control`, `--check-solver`; `perturb`, `anchor_chain`, `void_insert`, `true_geom`; `sqscore` **22.218056945**
(553 / 447); `record_guard` OK; `glm_wheels --audit` **684 functions, 0 offenders**; `py_compile` OK.


## Run 135 — 2026-11-25 — constructive poses: the angle question is closed, band 5 rebuilt, and the 44 "one-axis" rows are square-tied

**Brief.** Runs 132–134 left no tightening family standing (contraction `g* = 1` on 551/551, squeeze-and-legalise
20/20 negative, band slides `<= 5.5e-13` on 551/551). This run spends the budget on **construction from
scratch**: band 5 (`n = 20..23`, seeking `L < 5`) and the 44 rows run 134 called one-binding-axis, using exact
multi-angle / rational-spinor lattice seams where the two axes are not forced into a square tie.

**Family I — the four-corner seam at any exact angle (48 certified `(word, k, m)`).** Four axis-aligned `k x k`
blocks plus a strip of `m` cells at angle `theta` has side `L(k,m) = 2k + 1/(c+s) + (m-1)*max(c,s)` — at
45 degrees that is doc 47's `2k + m*sqrt2/2` exactly (control 2, and the pose is cell-for-cell equal to
`mixed_field.strip_sentence`). Both terms are `>= sqrt2/2` **with equality iff `c = s`**, so 45 degrees is the
unique cheapest word at every count: no exact-field angle or rational spinor can undercut it. Measured at `n = 17`:
`4.707106781` (45 deg), `4.714285714` (3-4-5), `4.755928946` (ring `Q(sqrt 7)`), `4.764705882` (5-12-13).
Every word caps at **17 cells below `L = 5`** (`n = 18` needs `5.414` at 45 degrees, more elsewhere); the family
reproduces `s(5) = 2.707106781` exactly at `(k,m) = (1,1)`, which is the positive control on the assembler.

**Family II — band 5 built from scratch (16 patterns, 0 hits).** Each count is the `5 x 5` grid minus
`j = 25 - n` cells in four notch shapes, squeezed from the explicit pose (`p_screen.squeeze_from`), measured at
40 digits and legalised exactly (`p_screen.convert`, which asserts its own output legal). **All 16 land strictly
above 5**, from `5.001898` (n = 20, centre notch — a shortfall of `1.898e-3`, the run's closest near-miss)
through `5.058075`. Controls: a 4x4 grid inflated to `4.2` converts to `4.15` (`dL = +0.05`, certified), and the
same grid already at `4.0` returns `dL = -0.002643` — no fake gain at a proved optimum.

**Family III — the 44 rows are not axis-free.** Exact spans at 40 digits give a free-axis slack of at most
**`1.575e-10`** (n = 934), with **41/44 below `1e-12`** and 44/44 below `1e-9`: the second axis misses the side
by the finaliser's own noise. So **all 551 beats are square-tied to `1.6e-10`** and run 134's 507/44 split is a
last-digit effect, not two geometries — the tiny `dL` values there were the pad, not room. A from-scratch
construction at `n >= 303` is outside this budget and is recorded as such: the exact anchor grammar places
**12 cells of 303 / 330 / 335** at a 12-node cap (37.7 / 38.1 / 37.9 s, `exhausted = false`).

**Verdict.** Nothing promoted; `submission.csv` and root `WHITEBOARD.md` untouched; score `22.218056945`, 553
beats, 447 unbeaten. The constructive route is closed for band 5 on four exact words, and the one-axis premise is
corrected. Next budget, if any: the real corner notches (`k = 23` `0.7534`, `k = 32` `0.7171`), where the void is
a shape rather than a squashed cell — and expect to spend it on construction, not measurement. Doc 92.

**Checks.** `construct92 --selftest` **5 controls**; `pure_slide` 4+E; `beaten_leverage` 4; `band5` 4;
`ext_census` 4; `range_leverage` 5; `construct_seam` 4; `p_screen` 4; `legal_slide` 8; `structure --control`,
`--check-solver`; `perturb`, `anchor_chain`, `void_insert`, `true_geom`; `sqscore` **22.218056945** (553 / 447);
`record_guard` OK; `glm_wheels --audit` **684 functions, 0 offenders**; `py_compile` OK.

## Run 136 — 2026-11-25 — the two corner notches: measured, priced, and closed by rigidity

**Brief.** Doc 75 left two structural openings (`k = 23` hole `0.7534`, `k = 32` hole `0.7171` /
`0.8394`) and this run went at both. Instrument `scripts/notch136.py`
(`--diagnose`, `--room`, `--strips`, `--insert`, `--selftest`); ledger
`workspace/push/notch136.json`.

**Frame.** `table.json` stores each pose at its *construction* orientation while the scored CSV holds
it rotated to the minimal box: `n = 509` reads `22.9935885` against `22.9897771` (`Δ = 3.81e-3`),
`n = 998` reads `31.9968759` against `31.9862386` (`Δ = 1.06e-2`). Every notch statement is therefore
made in the delivered frame, and run 117's "reached `31.996876`" was `1.06e-2` *worse* than the
frontier it was aiming at — still a beat of row 999, but worth `9.9e-5` instead of `4.35e-4`.

**Holes (delivered frame, `100x17` + refine).** `k = 23`: side **`0.7328`** at `(-6.9514, -4.0482)`,
`θ = 0.2543`, `0.2672` short of a cell, an **interior void**. `k = 32`: **`0.7612`** at
`(27.5951, 0.3916)`, `θ = 0.0292`, `0.2388` short, a **wall notch** whose floor is set by cells 594
and 881 sitting exactly on `y = 0`.

**Rigidity.** Largest legal translation of the six cells nearest each hole along ±x/±y:
**`3.213e-10`** (`k = 23`) and **`1.3e-5`** (`k = 32`, excluding one outlier). Joint migration of the
four facing slabs (1.6 deep, 2.6 wide, against the whole complement): **`8.7e-11`** and **`1.3e-5`**;
the `k = 32` floor slab is empty because the hole is on the floor. The one outlier (cell 881, `0.25`
down) is free only *out of the box* — it sets the bbox floor itself, so spending the room costs
`0.25/√999 = 7.9e-3`, **18× the whole prize**.

**Insertion, exact (40 digits).** At the best centre: `k = 23` → 4 violations, depth `0.2229` (axis)
/ `0.2761` (45°); `k = 32` → 2 violations, `0.1555`, box growing to `32.0963`, and 3 violations,
`0.3169` at 45°. The void is 2–4 contacts deep at every exact word.

**Prize, exact.** Row 510: **`4.527e-4`**; row 999: **`4.354e-4`**; total **`8.881e-4`** — `0.38 %`
of the `0.23251` band programme. Verdict: both notches are closed by rigidity, not failed search; a
beat is a re-tiling, which doc 94 refuses as undecidable. Nothing promoted.
Checks: `notch136 --selftest` **3 controls**; the frame calibration reproduces doc 75's `0.7171` on
the table pose (`0.7151`).

## Run 137 — 2026-11-25 — the worklist: 4 of 30 bands are decidable, and the table is at the world frontier

**Brief.** After 136 runs the question was not geometric: which remaining claims are decidable at
all, and whether the GLM can do more than check at the end. Instrument `scripts/glm_plan.py`
(`--selftest`, `--frontier`); ledger `workspace/push/glm_plan.json`; claims are
`glm_wheels.Claim` records, so `--audit` covers them.

**Decidability.** Per band: cells to add `j`, doc 75's void price, the frontier pose's angle-class
count and the prize. Four rules — R1 structured pose (`<= 4` classes), R2 small-pose regime
(`n + j <= 64`), R3 void to save `<= 0.25` unit², R4 `V/j <= 0.999` — give **4 scheduled**
(`k = 3, 4, 5, 7`, `0.19194`) against **26 refused** (`0.04056`). The refusals are the result: every
refused band is a 5–26 cell obligation on a 6–189 class continuum pose (`k = 23`: 47 classes, `j = 20`;
`k = 32`: 147 classes, `j = 26`), which is exactly why runs 116/117/136 could not decide them.

**The ceiling.** `k = 3`'s `0.1196` cannot be collected: `s(6) = 3` is proved (Kearney–Shiu
2001/2002), as are `s(5)`, `s(7)`, `s(8)`, `s(9)`. The real small prizes are `k = 4` (row 12 open,
`4` vs LB `3.9715`), `k = 5` (row 20, `5` vs `4.905`) and `k = 7` (row 42, `7` vs `6.8475`) —
`0.0723` together.

**Frontier.** Against The Squares Project's published list (best known and best proved lower bound,
2026-10-20) for `n <= 100`: **0 rows behind** (so nothing to import), and the certified room to the
proved bounds is **`1.14087` over 55 rows** — 4.9× the band programme. Top: `n = 86` `0.03424`,
68 `0.03260`, 89 `0.03177`, 51 `0.03086`, 84 `0.03005`, 55 `0.02936`, 83 `0.02906`, 85 `0.02903`.
Each of the top ten is **38–79× a notch**, so the band/notch framing mis-ranks effort by two orders
of magnitude.

**GLM, three jobs.** Decide (new), certify (684 functions, 0 offenders), schedule (rank by measured
room). It cannot generate a pose: every gain in the table came from a construction, never from a
wheel. **24D/Golay:** window `11/1000` rows; **28,548** distinct angle classes (no 24-vocabulary);
the tilt-support Golay law is false on **540/1000** rows; the codec and doc 16 §5's combinatorial
address survive, with one finite test specified (Witt octads on the contact-class graph).

**Verdict.** Nothing promoted. Four scheduled claims, of which only `0.0723` is collectible; the
frontier ranking says to attack per row. Checks: `glm_plan --selftest` **4**; `sqscore`
**22.218056945** (553/447); `record_guard` OK; `glm_wheels --audit` **684 functions, 0 offenders**.

## Run 138 — 2026-11-25 — proved-optimal refusal, the verified bounds table, and the octad test

**Brief.** Doc 94 left three things as prose or hand-work: the proved-optimal ceiling (noted in
text), the published bounds table (hand-transcribed), and the Witt-octad test (specified, not run).
This run makes all three instruments. New `scripts/pub_bounds_check.py`, `scripts/witt_octad.py`;
`glm_plan` extended with rule **R5**; ledgers `pub_bounds_check.json`, `witt_octad.json`,
`glm_plan.json`; the source of record saved as `workspace/push/pub_frontier_20261020.html`.

**R5 — proved-optimal refusal.** If the claim's target row `n+1` is marked proved optimal in the
frontier, the claim is refused outright: either the proved optimum is at or above the frontier side
(impossible) or a packing attaining it already exists (already solved). The set is read from the
source's `aria-label="optimal"` badges — **49 rows in `1..100`** — not from a literal. Band `k = 3`
is now **refused by the instrument**: "R5 target row 6 is proved optimal (s = 3.0)". **3 scheduled
(k = 4, 5, 7; `0.07237`) / 27 refused**, and all three carry `requires_world_record: true`
(`s(12) <= 4`, `s(20) <= 5`, `s(42) <= 7` are all above the frontier sides `3.8771 / 4.8856 /
6.9267`). Selftest **control 5** asserts the R5 refusal, the scheduled set `[4, 5, 7]`, and the
world-record flags.

**Bounds, machine-checked: 17 diffs, room `1.14087` -> `1.09647`.** `pub_bounds_check` re-reads the
same project's live frontier table (`frontier.html`, saved), parses all 324 rows from `data-value`
attributes, and diffs `PUB` in `Decimal` (tolerance `5e-5`); its selftest plants a false lower bound
at n = 12 and requires the diff to be caught. Result (re-attributed in run 139: these are **survey drift, not transcription** — `PUB`
matches the 23 October PDF edition on every number it prints): 16 lower bounds tightened in the
month since the edition (n=37 `6.44` vs `6.4975`, n=31 `5.9525` vs `5.9775`, …, four of them —
44, 76, 95, 96 — risen to their upper bounds by new proofs),
and **one upper bound moved**: the live table has `s(90) <= 9.9940387665828706` (jazivxt 2026) where
the PDF said `10`, so **our row 90 at `10.0000000019` is behind by `5.96e-3` of side, worth
`6.28e-4`** — the only row in `1..100` where a published packing beats the delivered table. Verified
room: **`1.09647` over 51 rows** (transcribed: `1.14087` over 55); the top-eight ranking is
unchanged (`n = 86` still `0.03424`), so doc 94's conclusion survives the correction of its number.
The proved set also grew 45 -> 49 (rows 44, 76, 95, 96 proved since the PDF).

**Octad test — FAIL, structurally.** Tester validated on the design first: the 759 weight-8 Golay
words give every 5-subset of 24 in exactly one octad, deleting one octad loses exactly `C(8,5)=56`
5-subsets, and an injected `K8` is found as one 8-clique. On the data (79-class vocabulary of the
596 structured rows, canonical top-24 point set, window 256): exact contact graph `|V|=64, |E|=0,
omega=1` — **zero exact contacts between different direction classes**; near contact (`tau=0.02`)
`|V|=64, |E|=13, omega=3`; co-occurrence `|V|=79, |E|=138, omega=4`; all-rows coverage 15/42504
5-subsets with multiplicity 1..12. No `S(5,8,24)` acts: a block of 8 does not exist, so the axiom is
not false but untestable. The finding to keep is that exact tangency in this table never crosses a
direction class (doc 75's sliver picture, measured graph-theoretically), asserted as control 4 —
row 5 is looser still, all five cells `>= 0.207` apart at a proved-optimal side.

**Verdict.** Nothing promoted. Doc 94 corrected by doc 95 §4: room `1.09647`/51 rows, one row behind
(`n = 90`, `6.28e-4`), `k = 3` refused by R5, octad test closed. Next: fetch and certify the n = 90
packing through C1–C4 (the only import on the table, seven times both notches).
Checks: `pub_bounds_check --selftest` 3; `witt_octad --selftest` 5; `glm_plan --selftest` 5;
`sqscore` **22.218056945** (553/447); `record_guard` OK; `glm_wheels --audit` **684 functions,
0 offenders**; full guard set green; `py_compile` OK.

## Run 139 — 2026-11-25 — the deltas were drift, and the n = 90 import is real

**Brief.** Two things run 138 left as claims: the 17 bound deltas were blamed on my transcription, and
the n = 90 gain was priced from a table rather than from a packing. This run machine-checks the first
and certifies the second. `pub_bounds_check` extended to a three-way `PDF | PUB | live`
classification; new `scripts/import_n090.py`; ledgers `pub_bounds_check.json`, `import_n090.json`;
the PDF edition saved with its extracted text, and the published exact rational certificate saved.

**The attribution: 0 transcription errors, 17 drift.** `PUB` was transcribed from the PDF edition
(v0.7.0, **23 October 2026**). The instrument now parses that edition's text and diffs all three
numbers per row in `Decimal`. Result: `PUB` agrees with the edition on all 200 numbers it prints, so
**no delta is a transcription error**; the live table is a month newer, marks **all 17** changed rows
`recent result`, and **4 of the 16 lower-bound rises are rows 44, 76, 95, 96 — exactly the four rows
proved optimal since the edition**, where a proved bound closes on its upper bound (`6.9725 → 7`,
`8.965 → 9`, `9.965 → 10`, `9.97 → 10`). The other twelve are tighter bounds (`3.9715 → 3.9716` at
n=12 … `6.44 → 6.4975` at n=37); the upper-bound move is n=90 (`10 → 9.9940387665828706`, the new
house of 15–21 November). Verified room: unchanged, **`1.09647` over 51 rows** — it is computed from
`live`, so it never depended on the attribution; what changes is the lesson, that `PUB` is a
snapshot and any figure quoted from it must be re-derived live at the moment of quoting.

**The import: C1 and C2 pass exactly.** The published house carries an exact rational reading copy
(90 rows of `[cx, cy, tan(theta/2)]` with a rational `center_scale`). Because
`cos(2 arctan t) = (1-t^2)/(1+t^2)` and `sin(2 arctan t) = 2t/(1+t^2)` are **rational** for rational
`t`, the whole certificate lives in `Q`: corners, four-axis separating slacks and the bounding box are
exact `Fraction`s, no float and no interval anywhere in the decision. Over 4005 pairs: **0 overlaps,
0 zero-slack touches, minimum slack `1e-73`** (pair 15,19 — the record's own `8.994e-73` contraction
as geometry), **side `9.9940387665828698`**, equal to the published exact decimal. Against our
`10.0000000019` that is a margin of `5.961e-3` and a gain of **`6.283693757e-4`**
(`22.218056945 → 22.2174286`); rendered at our `1e-9` frame convention (a CSV cannot keep a `1e-73`
contact) the pose stays legal with `1e-9` slack at side `9.9940387755769091`, gain
**`6.283684276e-4`**. Selftest 5 controls, including a displaced square (`-0.5` slack) so the checker
is not vacuous and the Pythagorean `t = 1/2 → (3/5, 4/5)` rotation.

**Verdict.** The `6.28e-4` is real: `6.283693757e-4` exact, `6.283684276e-4` deliverable. Nothing
promoted — writing row 90 moves `DELIVERED_SCORE`, `record_guard`'s totals and the §1 figures of
`README`/`STATUS` together, and that constant cascade is queued as its own change, with the
attribution stated (doc 96 §3). Next: that promotion, then re-derive the room.
Checks: `import_n090 --selftest` 5; `pub_bounds_check --selftest` 4; `glm_plan --selftest` 5;
`witt_octad --selftest` 5; full guard set green; `sqscore` **22.218056945** (553/447);
`record_guard` OK; `glm_wheels --audit` **684 functions, 0 offenders**; `py_compile` OK.

## Run 140 — 2026-11-25 — row 90 promoted; the top-room rows are polycrystals; the twin family is dominated

**Brief.** Three jobs: promote the n = 90 certificate that passed C1–C4 in run 139, diagnose the
crystal structure of the highest-room rows, and prototype a commensurate grain-boundary constructor.
New `scripts/promote_n090.py`, `scripts/crystal_domains.py`, `scripts/twin_boundary.py`; ledgers
`crystal_domains.json`, `twin_boundary.json`. **One row changed: n = 90.**

**Promotion.** The exact certificate (jazivxt, improved by de Winter) is inflated by `1e-9`,
re-boxed, and written at the table's own precision (10 decimals for centres, 12 for radians). The
render carries a proof rather than a tolerance: centres move ≤ `9.89e-11`, angles ≤ `4.35e-13`, so
no corner moves more than `d = 9.92e-11`, pairwise slack changes by ≤ `4d`, and the written row is
legal with **min slack `6.03e-10`** and side `≤ 9.9940387757752980`, measured at `9.9940387756`.
Delivered score **`22.218056945 → 22.217428576`** (−`6.283680e-4`), beats **553 → 554**, grid ties
**447 → 446**, room **`1.09647` → `1.09584` over 51 rows**, beaten-row headroom **`15.022691` →
`15.076155`**. Every quoted total moved with it (`sqscore`, `record_guard.CANON = 22.21742`,
`DIRECTORS-NOTE` §1, `README`, `STATUS`, `REPRODUCE`, `RECONCILIATION`, `00-OVERVIEW`,
`05-MECHANICS`, `19-…`, `NEXT_STEPS`, `GLM_INVESTIGATION`), and six older run docs' title-block
claims are tagged *historical: at that time* instead of rewritten. Attribution: the packing is
jazivxt's and de Winter's; this run adds the independent exact verification and the render.

**Diagnosis.** `crystal_domains` decides, in `Decimal` at 50 digits, classes (mod pi/2), contacts
(clearance ≤ `1e-9`, edge vs corner by tight-axis count), grain boundaries, domains, same-class
sub-domains and the `3m - 3` rigidity count. The top-room rows are **polycrystals**: 2–9 orientation
classes, 6–35 grain contacts, one connected network (n = 86 and 88 have two domains). n = 72 is the
control — one class, 239 contacts, zero grain contacts, the `8 x 9` grid, which only ties the grid.
Edge contacts are **0.43–0.62** of `3m - 3`, so no row is rigid by counting. `L²/n = 1.11–1.37`, and
the 51 room rows hold `3.72277` of geometric slack against `1.09584` of booked room: **the room is
29 % of the distance to a zero-waste pose**.

**Twin constructor.** Two rigid blocks of unit cells, B rotated by a rational spinor
`tan(θ/2) = p/q` (so `cos, sin` are rational) and placed `a2 + g` above A: zero overlap by
construction, exact SAT as an independent gate. **935{,}520 candidates** (12 spinors × 5 gaps ×
every integer split × 14 rows). Result: the best side is always an integer equal to `ceil(√n)`, and
the optimiser always picks `p/q = 1/1` — the degenerate 90° "twin", i.e. two plain grids. **Theorem:**
for two blocks glued along a straight line, `n ≤ max(a1,b1)(a2+b2)` forces `L ≥ ceil(√n)`, so the
family can at best tie the grid and is provably dominated on all 554 beating rows. One strict
improvement at n = 72 (`1.78e-9`, score `2.47e-11`) is our own frame padding and sits below the C2
noise floor: **refused, 0 promotions.**

**Verdict.** +`6.2837e-4` delivered, 0 from the constructor, and a structural statement worth more
than the search: butted blocks cannot help; the next instrument must build an *interleaved*
commensurate interface (doc 97 §4).
Checks: `crystal_domains --selftest` 4; `twin_boundary --selftest` 5; `import_n090 --selftest` 5;
`pub_bounds_check --selftest` 4; `glm_plan --selftest` 5; `witt_octad --selftest` 5; full guard set
green; `sqscore` **22.217428576** (554/446); `record_guard` OK; `glm_wheels --audit` **684
functions, 0 offenders**; `py_compile` OK.

no row changed |

## Run 141 — 2026-11-25 — the interleaved interface: built, gated, and priced out

**Brief.** Doc 97 §3 capped the butted twin family at `L >= ceil(sqrt n)` and
§4 named the next instrument: an interface that interpenetrates instead of
butting. Build it, sweep `n = 18, 19, 51`, gate every candidate exactly, promote
only on a strictly positive verified gain. New `scripts/interleaved_boundary.py`,
ledger `workspace/push/interleaved_boundary.json`, doc 98.

**Constructor.** Axis substrate (rectangle / stepped top / corner notch) plus one
or two rational-spinor grains placed *inside* the substrate's bbox, with the
collision resolved from one side only: `give="block"` deletes tilted cells, the
substrate keeps every cell; `give="sub"` deletes substrate cells so the whole grain
survives and the axis grain grows a notch under it. Lost cells are made up by
enlarging the substrate and thinning back to exactly `n`. Every coordinate lies on
`Z/22100`, so the hot loop is integer (`pair_slack2` = twice the exact slack,
denominators cleared, sign unchanged), the winning pose is converted back to
`Fraction` and re-decided by `import_n090`'s independent SAT. The `Fraction`
version cost 15 ms per placement; the integer rewrite 110 us, which made the full
space affordable: 270,000 placements in 30 s.

**Controls (9).** The one that matters is the positive control: `4x4 + 3x3` at the
3-4-5 spinor, moved to `(1,3)`, gives interleaved side **7.2000** against doc 97's
butted bound **8.2000** for the very same blocks — interleaving *does* break the
cap. Also: the stepped top edge deletes 2 cells where the solid rectangle deletes 3;
`give="sub"` trades 2 substrate cells for all 9 tilted ones; a buried grain is
annihilated; the three-domain bookkeeping identity holds exactly; the fast bbox
equals the corner bbox.

**Search.** 6 spinors x 5x5 corner offsets x both yield rules x every near-square
block x every substrate family: **n = 18: 53,700 placements / 47,786 exact-count
assemblies**; **n = 19: 50,400 / 44,711**; **n = 51: 165,900 / 157,724**. Best
interleaved sides **5.000000, 5.000000, 8.000000** against delivered **4.822876,
4.885618, 7.690356** — i.e. exactly the grid, on all three. Every winner uses
spinor **`1/1`** (90 degrees, the identity rotation) with `give="block"`, 2/1/2
cells deleted at the seam and exact SAT 0 overlaps at minimum slack 0.

**Why it collapses (new, exact).** A `b1 x b2` grain at spinor angle `theta` has
`W H = b1b2 + (b1^2+b2^2) c s >= b1b2 (1 + sin 2theta)`, so its own side is at
least `sqrt(b1b2) sqrt(1 + sin 2theta)` while an axis grain of the same count needs
`sqrt(b1b2)`; the seam can return at most one cell row. A grain of `m` cells can
only profit if `sqrt(m(1+x)) - sqrt(m) < 1`, `x = sin 2theta` — the exact test
`(m x - 1)^2 < 4m`. For `q <= 4` the thresholds are **6, 6, 10, 8, 17 cells**
(spinors `1/2, 1/3, 2/3, 1/4, 3/4`). The `n = 51` winner's grain has 49 cells, so
every non-degenerate spinor is priced out there and 90 degrees is forced; at
`n = 18, 19` the one admissible band is fully swept and still loses to the grid.

**Verdict.** 0 promotable, nothing promoted, `submission.csv` and root
`WHITEBOARD.md` untouched. The gain recorded this run is **0.000000000**: the
delivered total stands at **22.217428576** (554 beats, 446 grid ties). The value is *(at that time)*
structural — two grains cannot do it, at any interface, for counts where the seam
is worth less than the tilt — which points the next instrument at *many* short
grain contacts (the delivered rows carry 2-9 orientation classes), not at a better
line.
Checks: `interleaved_boundary --selftest` 9; `twin_boundary` 5; `glm_plan` 5;
`import_n090` 5; `pub_bounds_check` 4; `witt_octad` 5; `crystal_domains` 4;
`motif_wheels` 13/13; `structure --control`/`--check-solver`; the full guard set
green; `sqscore` **22.217428576** (554/446); `record_guard` OK; `glm_wheels
--audit` 0 offenders; `py_compile` OK. No row changed.

no row changed |

## Run 142 — 2026-11-25 — the tilt price across the table: it is not the separator

**Brief.** Doc 98 priced a single near-square grain in an axis substrate (a grain of `m` cells at
spinor angle `theta` pays only if `sqrt(m(1+x)) - sqrt(m) < 1`, `x = sin 2theta`). Apply that
inequality to every delivered row, class by class, extending doc 97's `crystal_domains` from 14
targets to all 1,000; compare the 554 beats with the 446 ties and especially the 51 verified-room
rows; decide the next constructor from the evidence. New `scripts/tilt_audit.py`, ledger
`workspace/push/tilt_audit.json`, doc 99.

**Instrument.** The deliverable CSV is read as decimal text; orientation classes are taken mod
`pi/2` at `TAU = 1e-6` rad and re-run at `TAU/100` and `TAU*100`; `x = |sin 2theta|` is enclosed
from a Machin-bracketed `pi` (width 2.1e-90) with Taylor tail bounds at `EPS = 1e-45`; every price
verdict is an exact rational comparison on those endpoints. **0 ambiguous decisions**, and the
closest doc-98 decision in the table is 7.169e-4 from its threshold. 20 decision functions, 0
naming `float`; **8 controls** (Machin against an independent 55-digit value, sin/cos enclosures,
doc 98's 6/6/10/8/17-cell thresholds, 522 rational cases, +-90/180-degree invariance, the gap
rule, 554/446 against `sqscore`, bytecode).

**Result.** The 446 ties are **1 class each, 205,192 cells, 0 tilted cells**, largest `|sin 2theta|`
**1e-45** — every tie is an axis grid. The 554 beats have **0 rows without a tilt**, 125,490 tilted
cells (42.5 %), 110 two-class rows and 444 with >= 3 classes (max 589). Doc 98's inequality **prices
out a class in 508 of the 554 beats** — 43,144 tilted cells (34.4 %) — and in 105 of the 110
two-class rows; of the 147 tilted classes with `m >= 20`, **144 are priced out**, and the class `x`
quartiles are 0.000 / 0.861 / 0.995. It prices out nothing in the ties, which carry no grain at
all. At `TAU*100` the population grows to 518 rows / 52,104 cells (merging enlarges classes) while
the 110 two-class partitions are identical at all three tolerances. The 51 verified-room rows: 30
carry a priced-out class, 18 are two-class, and 534 of their 651 tilted cells (82 %) are priced out.

**Why the inequality does not bite.** The rejected classes do not own their bounding boxes: in the
110 two-class beats the tilted class's bbox is filled to **median 0.879** (min 0.444, max 0.998) and
to **0.937 of the row's own box density** (>= 0.9 in 75 rows), with gains 0.0053-0.1310. The axis
lattice is inside the tilted class's bbox, so the box area the inequality charges for is used, not
wasted. Doc 98 §8(3) named this interlock as the escape; the table already contains it whole.

**Correction and decision.** Doc 98's "two grains cannot do it" is corrected: it is true for
butted grains and for deletion-based interleaving, and false for area sharing (110 delivered rows,
`n = 5..974`). Next prototype: **`shared_box.py`**, two whole lattices in one shared box with no
deletions — not a polycrystal sweep (the class partition is tolerance-unstable on 362 rows, while
the two-class structure is stable 110/110) and not a contact-network edit (the room rows are floppy
and every tightening family is measured null). Area window: a beat needs `n > (k-1)^2`, so only the
top `2k-1` counts of a band are reachable, and the frontier `j* = 18..26 <= 2k-1` for `k >= 21` is
inside it. Entry test before any sweep: reproduce >= 20 of the 110 two-class `(n, side)` pairs with
0 overlaps under `import_n090`'s exact SAT. No constructor was written this run (refused and
recorded in doc 99 §10).

Checks: `tilt_audit --selftest` 8; `interleaved_boundary` 9; `twin_boundary` 5; `notch136`;
`glm_plan` 5; `pure_slide`; `beaten_leverage`; `band5`; `ext_census`; `range_leverage`;
`construct_seam`; `p_screen`; `legal_slide`; `structure --control`/`--check-solver`; `perturb`;
`anchor_chain`; `void_insert`; `true_geom`; `row_census`; `motif_wheels` 13/13; `crystal_domains`
4; `import_n090` 5; `pub_bounds_check` 4; `witt_octad` 5; `leech_audit_fix`; `verify_certificates`;
`sqscore` **22.217428576** (554/446); `record_guard` OK; `glm_wheels --audit` 0 offenders;
`py_compile` OK.

no row changed |

## Run 143 — 2026-11-25 — the shared box built, and refused by its own entry test

Doc 99 §9 left a constructor spec and a gate. This run finished the coverage measurement, built the
constructor, and ran the gate before any sweep. New `scripts/shared_box.py`, extended
`scripts/tilt_audit.py`, ledgers `workspace/push/shared_box.json` and `workspace/push/tilt_audit.json`,
doc 100.

**Coverage, all classes.** `tilt_audit` now measures bbox fill for **every** priced-out class (a
unit-bucket index over the row's cells; new per-class `inside` / `coverage` / `cover_ratio`, per-row
`po_*`, aggregate `po_*`). Over the 508 beating rows: **873 priced-out classes, 43,144 cells**, pooled
bbox-sharing ratio **0.918 / 0.951 / 0.973** (q1/median/q3) with min 0.688, **719 at >= 0.90**,
**0 below 0.50**, and exactly **1** class with no other cell inside its bbox (in the one row where
every priced-out class is like that). The 110-row two-class probe of doc 99 is unchanged (coverage
median 0.879, ratio 0.937), so the sharing is population-wide and doc 99 §6 was a faithful sample.

**The constructor.** `shared_box.py` builds two **whole** rectangle blocks of lattice — an axis
`a1 x a2` block and a `b1 x b2` block at a rational spinor — in opposite corners of one square box,
**no deletions**. The smallest legal side is **closed form**: the four axis slacks are affine in `L`,
so `s* = max(containment, min(r_x, r_y, r_u, r_v))` — no bisection, no scan; `legal` re-decides from
the slacks; every built pose is re-certified as exact `Fraction` cells by `import_n090.pair_slack`
over all pairs. 9 controls, all exact: spinor identity; `4x4 + 2x2` at 53.13° giving `s* = 214/35 =
6.1142857` exactly, legal there and illegal 1e-9 below; the built pose at **20 cells, 0 overlaps**,
min slack exactly 0; a `1/4` squeeze breaking 2 cell pairs; the shared side beating doc 97's butted
bound (**6.114286 < 6.800000**, saving 0.685714); the degenerate `p = q` (90°) member being the grid
(`4x4 + 1x1` = 17 cells at side 5); `shapes(0)` empty; containment on three further configurations;
and 16 decision functions naming no `float`. One real bug surfaced through the SAT and is fixed: the
block must be translated by its **cell-corner** bbox, not its centre bbox, or it sits half a cell
into its neighbour (first build: min slack `-1/2`, one overlap).

**The gate.** Entry test: reproduce the delivered `(n, side)` of >= 20 of the 110 two-class rows at
1e-8 with an exact-SAT certificate, over every split, divisor-pair shape with aspect <= 3 and the six
spinors `1/1, 1/2, 2/3, 1/3, 1/4, 3/4`. Result **0 / 110 — FAIL**, in about 19 s, so no sweep was
run. No row had a split that failed to fit (0), **no configuration beat the delivered side (0)**, the
closest configuration is genuinely tilted in **0 / 110** rows (always the degenerate `1/1`, i.e. a
plain grid split), the family's best side equals the grid `k` in **106 / 110** and is **below it in
0**, and the deficit `|s* - L|` is **0.1144 / 0.3171 / 1.3934** (min/median/max; quartiles 0.1144 /
0.2929 / 0.3171 / 0.4645 / 1.3934). Closest row n = 19 (delivered 4.885618 against 5, `4x4 + 1x3`),
worst n = 489 (22.606602 against 24, `21x22 + 3x9`); delivered savings over `k` run 0.0503-0.4792.

**The diagnosis.** A full `b1 x b2` block's bbox is `W H = b1b2 + (b1²+b2²) sin2theta/2 >=
b1b2(1 + sin 2theta)`, and because a block *is* a full rectangle of unit cells, its cell-disjointness
**is** its rectangle-disjointness (control 3 checks both directions against the cell SAT). Two disjoint
rectangles inside a box of side `L` have areas that add: `L² >= n + m_B sin 2theta`, so a beat is only
possible for a small tilted class near the top of a band — and the measured minimum over all splits
never gets there (0/110 below `k`). **Two full lattices can share a container but not a bounding
box**; filling your own bbox is exactly what makes sharing impossible. A translation-domain census of
the delivered rows says the table does not use full blocks either: projecting each class onto its own
lattice frame and reducing centres mod 1 at 1e-6, **0 / 110** rows are two single lattices, the
smaller class spans 1-7 domains, the larger **4-54**, and **110 / 110** rows have a class with at
least 4 domains. The carrier must therefore be **sparse or notched** (fill < 1, several translation
domains), which corrects doc 99 §9's carrier while keeping its mechanism and its gate.

No sparse-carrier constructor was written (it needs its own carrier spec, count law and controls).
**Refused: the sweep. Promoted: nothing. `submission.csv` and root `WHITEBOARD.md` untouched; the
delivered total stands at 22.217428576 (554 beats, 446 ties).** *(at that time)*

Checks: `shared_box --selftest` 9; `shared_box` entry test + census (0/110, 0/110); `tilt_audit
--selftest` 8; `interleaved_boundary` 9; `twin_boundary` 5; `notch136`; `glm_plan` 5; `pure_slide`;
`beaten_leverage`; `band5`; `ext_census`; `range_leverage`; `construct_seam`; `p_screen`;
`legal_slide`; `structure --control`/`--check-solver`; `perturb`; `anchor_chain`; `void_insert`;
`true_geom`; `row_census`; `motif_wheels` 13; `crystal_domains` 4; `import_n090` 5;
`pub_bounds_check` 4; `witt_octad` 5; `leech_audit_fix`; `verify_certificates`; `sqscore`
**22.217428576** (554/446); `record_guard` OK; `glm_wheels --audit` 0 offenders; `py_compile` OK.

no row changed |

## Run 144 — 2026-11-25 — the sparse seam carrier built, and refused by its own entry test

Doc 100 corrected run 143's carrier and named the next prototype: a **sparse/notched** carrier (fill
< 1, a few translation domains) with its own spec, count law and controls, and doc 99 §9's gate run
**first** — reproduce 20 of the 110 delivered two-class `(n, side)` pairs before any sweep.
`seam_carrier.py` builds it: five integers `(k1, k2, o, m, s)` declare **two axis runs per axis**
offset by a seam `s·w` (`w = √2/2`, the 45° cell's own half-extent, `w²·2 = 1` exactly) with an
interlock `o`, plus a **centred 45° bar of `m` cells**; the carrier is the product of the two runs'
lists (`P = (k1+k2)²` cells), a carrier cell is **dropped iff it touches a slot** (the notch), and the
side is `L = k1 + k2 + s·w − o = a + (s/2)√2` in closed form while the count `n = P − dropped + m` is
read off the assembled pose. Every verdict is `qsqrt2.gate` on `Q(√2)` with no tolerance, plus exact
containment; **9 controls**, exit 0 — seam identity, the `n = 5` atom at `2 + ½√2`, a `1e-9` box
shrink refused, the notch load-bearing (keeping `(2,2,1,2,1)`'s 8 dropped cells gives **22
overlapping pairs**, `(3,3,0,4)`'s **10**), sparseness at fill **0.6823 / 0.7277 / 0.6549 / 0.7113** with axis domains **4 / 4 / 2 / 4**
and tilt domains **1**, containment and the two atoms (`n = 5`, `n = 10` at `3 + ½√2`, `n = 9`, `n =
32`), the illegal `(2,3,1,3)` refused with 2 overlapping pairs, the exact side against a 60-digit
Decimal, one counter/gate agreement control (the counter reproduces `assemble` and `check` equals the
raw gate), and **14 decision functions, 0 naming float** in bytecode.

**The entry test: 2 / 110 (threshold 20) -> FAIL. No sweep was run.** The two reproduced are the
family's own calibration atoms — `n = 5` from `(1,1,0,1,1)` and `n = 10` from `(2,2,1,2,1)` (8 cells
dropped, 11 exact contacts) — and both are exactly the delivered rows. The failure is measured, not
inferred, and it sorts three ways: **30** of the 110 rows have a declaration that hits the delivered
side **and** the delivered count (`L = 1 + a + ½√2 − 1` identically, `m` searched over the delivered
tilted-class size ±2); **28 of those 30 are refused by the exact gate** because the two axis runs
overlap each other
(`n = 27, 38, 40, 52, 67, 104, 125, 149, 174, 201, 231, 262, 296, 331, 369, 408, 449, 492, 493, 538,
585, 586, 634, 635, 686, 853, 909, 974`) — the notch only removes cells the *bar* covers and has no authority over
carrier-carrier overlap; **52** more rows are in the family's side group but no member reaches their
count (`n = 65` at `5 + 5/2√2` needs `k1+k2 ≤ 7`, so `P ≤ 49` and `n ≤ 74` with no drops against a
delivered 65); and **28** rows are not of the form `a + (s/2)√2` at all (`n = 11, 18, 19, 26, 28, 50,
51, 54, 70, 85, 123, 126, 178, 230, 234, 295, 367, 368, 407, 448, 491, 626, 677, 730, 785, 842, 901,
962` — 82 of 110 are in the side group, against doc 100's 101 which allowed every rational `b`). The
give-way variant that lets run 1 win was rejected at design time (`n = 10 -> 8`, `n = 27 -> 19`: it
over-drops and destroys the count), so the obstruction is the family's, not the implementation's: a
**notched product** can share with the bar but not with itself, and the delivered rows need both.
**The bar size is not the artefact, and there is one gate.** The entry test searches `m` over
`m_hint ± 2`, with `MAX_M` raised **90 -> 330** because the largest delivered hinted class is 324 —
at 90 it had given **36** rows an *empty* window (a worse artefact than one size). All 110 windows
are now non-empty (3, 4 or 5 bar sizes). That buys five more rows reaching *both* delivered numbers
(`n = 40, 492, 585, 634, 909`; **25 -> 30** count-and-side matches, **23 -> 28** refusals, the no-count
class **57 -> 52**), and five of the refusals needed a bar size other than the hint (`n = 40` at
`m = 18` vs 16; `492` 30/29, `585` 33/32, `634` 34/33, `909` 257/256) — the window is doing its job
and every newcomer is still refused. The `quick_ok` bucket pre-filter is also gone: it was a second
SAT scan beside the gate, and the module now has exactly one legality decision, `check` ->
`qsqrt2.gate` on the rebuilt pose. The cost is that all **873** count-matched declarations per sweep
are gated in full, so `qsqrt2.gate(..., stop=True)` was added — the same loop, predicate and `ok`,
returning at its first overlapping pair, defaulting to `False` so every other caller is unchanged.
The band-restricted counter (one pass for the whole window), the offset-keyed collision memo, and
that early exit keep the 110-row sweep at **5 m 24 s** in `Q(√2)`.

**Refused: the sweep. Promoted: nothing. `submission.csv` and root `WHITEBOARD.md` untouched; the
delivered total stands at 22.217428576 (554 beats, 446 ties).** Doc 101. *(at that time)*

Checks: `seam_carrier --selftest` 9; `seam_carrier` entry test 2/110 (fail) + ledger; `shared_box
--selftest` 9; `tilt_audit --selftest` 8; `interleaved_boundary` 9; `twin_boundary` 5; `notch136`;
`glm_plan` 5; `pure_slide`; `beaten_leverage`; `band5`; `ext_census`; `range_leverage`;
`construct_seam`; `p_screen`; `legal_slide`; `structure --control`/`--check-solver`; `perturb`;
`anchor_chain`; `void_insert`; `true_geom`; `row_census`; `motif_wheels` 13; `crystal_domains` 4;
`import_n090` 5; `pub_bounds_check` 4; `witt_octad` 5; `leech_audit_fix`; `verify_certificates`;
`sqscore` **22.217428576** (554/446); `record_guard` OK; `glm_wheels --audit` 0 offenders;
`py_compile` OK.

no row changed |

## Run 145 — 2026-11-26 — the block-bedded carrier: runs disjoint by law, 48 *(retracted in run 146: the true number is 19/110, a FAIL — see doc 102 §8)*

Doc 101 §6 closed run 144 with one instruction: the next carrier must be sparse **by construction** —
translates disjoint by a law, not by a drop rule — because run 144's notched *product* could share
area with its bar but not with itself, and 28 of its 30 count-matched rows were refused by the exact
gate for that reason. `block_bed.py` builds that carrier. Each axis carries **two runs separated by a
positive gap** `g = L − K > 0` (run 1 over `[0, k]`, run 2 over `[L−(K−k), L]`) — no interlock at all,
so any two carrier cells are separated by at least `g` on one axis or by exactly `0` inside a run, for
**any** gap and **any** split: carrier–carrier overlap is impossible by arithmetic, and the gate has
nothing to refuse. The two axes' splits are **independent** (`kx`, `ky`), the tilted class is a
**centred p×q block** (the closed rectangle whose edge normals are `±(√2/2, ±√2/2)`, whose union *is*
the block's cells), and a carrier cell is **dropped iff its interior meets the block** — the bed, one
four-inequality SAT against the whole block instead of a pair scan, checked cell by cell against the
gate in control 7. Side `L = a + (s/2)√2` in closed form and *generated*; count `n = K² − dropped +
p·q` by construction; every verdict `qsqrt2.gate` on `Q(√2)` with no tolerance, plus exact
containment and the span. **10 controls**, exit 0 — the gap law on five declarations including two
asymmetric ones, the bed load-bearing (keeping it refills 24 / 40 / 35 cells and is refused), the
`n = 5` atom at `2 + ½√2`, a `1e-9` box shrink refused, sparseness at fill **0.6823 / 0.8579 /
0.8922 / 0.9126 / 0.7412** (carrier **0.5458 / 0.5147 / 0.5490 / 0.4416 / 0.3980**, domains axis
**4** / tilt **1**), containment and the family's own refusal of an oversized block, the bed rule =
the gate's pairwise predicate on all `K²` cells of four declarations, **22** decision functions **0
naming float**, one counter/one gate agreement on six declarations, and pose identity — at `n = 5, 65,
124` the built pose *is* the delivered pose up to symmetry. The entry test runs **first** and
**passes**: **48 / 110** delivered two-class `(n, side)` pairs reproduced (threshold 20) in **2 m
40 s**, every one gated at 0 violations — **0 refusals of any kind**, so run 144's obstruction is gone
rather than bypassed. **45 of the 48 need `kx ≠ ky`**: with one split for both axes the family reaches
19, and a scan of the 13 symmetric one-cell misses finds no asymmetric count match either, so the
split is the decisive parameter and not a fudge on a near miss. What remains is arithmetic: **28**
rows are outside the side group `a + (s/2)√2` and **34** are inside it with no declaration at their
count (the carrier has four translates; the delivered axis classes have 4–54, doc 100 §7). The entry
gate now **authorises a sweep**, and the question it must ask is not "can the family rebuild the
table" but "can it reach a row's count at a side below the delivered one" — the count law prunes it
(`K ≈ √n`) and the independent splits cost one pass per `(K, kx)`, ~1.5 s per row at n ≈ 900. **No
sweep ran in this visit; nothing promoted**: `submission.csv` and root `WHITEBOARD.md` untouched, the
delivered total stands at **22.217428576** (554 beats, 446 ties). Doc 102. *(at that time)*


## Run 146 — 2026-11-26 — the beat probe: 0 beats in 949,243 trials, and the 48 was a counting defect

The probe run 145's entry test was supposed to authorise ran before it was authorised, because the
first thing it needed was a counter, and the counter was wrong. `split_counts` — the table that gives
the bed's `D` for every y split from one x pass — compared its *offset* windows (relative to the box
centre) against *absolute* y positions, and took the near end of the second run (`cb[:K-ky]`) where
the runs anchor at `0` and at `L` and the far end (`cb[ky:]`) is the one a split uses. Either defect
alone changes the count. The entry test used that table only as a filter and then gated the survivor
— but it never compared the gated pose's count with `n`, so 48 declarations that the wrong filter
admitted, and that the gate passed (the gate decides disjointness, not the count), were counted as
reproductions. **All 48 of run 145's "reproductions" have `family_n != n`; the ledger's own field says
so.** Repaired: `split_counts` shifts and slices correctly, a hit now requires `r["ok"] and r["n"] == n`,
and control 9 compares the split table with `bed_count` on *every* split of four declarations instead
of on one — the check whose absence let the defect through. **The corrected entry test is 19/110, one
short of the 20-row gate: a FAIL.** Every one of the 19 is a **symmetric** declaration (`kx = ky =
K/2`, `K = 2k`) with a **square** block (`1×1, 4×4, 5×5, 7×7, 8×8, 11×11, 15×15, 18×18`), i.e. the
family reproduces the delivered table exactly where the delivered pose is x–y symmetric — the "45
asymmetric hits" do not exist, and the free split is not the decisive parameter. Doc 102 §8.

**The probe itself answers the question the defect was standing in front of.** A beat needs a legal
pose of the row's `n` at a side strictly below the delivered one; every cell has area 1, so `L*L >= n`
leaves only the window `[√n, L_del)`, and the count law `n = K*K − D + p*q` pins `K` to `√n ± 4`.
`beat_probe.py` (new, doc 103) searches exactly that: **910** (row, side) windows over the 110 rows,
**949,243** `(side, K, shape)` trials — every shape with `p*q ≤ 330` whose bbox fits the box, and
**every split** `1 ≤ kx, ky ≤ K−1` — with an exact integer table `O(K²)` per shape (comparisons in
`(A + B√2)/4`, a rounded key only to find the boundary, `_sgn` to walk it). A split whose count equals
`K*K + pq − n` is rebuilt by `block_bed.check` and gated; a hit requires `r["n"] == n`. **Result, in
23 minutes: 0 count matches, 0 gate refusals, 0 beats.** Not one declaration reaches a delivered count
below its delivered side, so there was nothing for the gate to refuse — the wall is arithmetic, not
geometry. **The sensitivity control is what makes the null mean something**: the identical search with
the delivered side *included* re-finds **19 / 19** ties at exactly their delivered side and never
below (same declarations as the entry test), so the search can find a tie and finds none lower.
**The family only explains the table — 19 of 110 rows tied, 0 beaten — and only its symmetric part.**
No candidate, so **C1–C4 was not entered**; `submission.csv` and root `WHITEBOARD.md` untouched; the
delivered total stands at **22.217428576** (554 beats, 446 ties). Doc 103. **What this redirects:** *(at that time)*
more translates per axis (`r` runs, `r−1` positive gaps — the law and the bed rule survive unchanged
and this probe prices them), and a finer side law `a + b√2` for the 28 out-of-group rows. **Do not
sweep this family:** its reach is 19 ties and none of its parameters moves a side down.


**Run 147 (2026-11-26) — the audit of the defect class, and the r-run carrier: more translates buy no
reach.** Run 146 repaired one instance of the class (an analytic count with no cross-check, a gate
that accepted a pose without its count). The audit of the other carriers and sweep instruments found
**four more**: `seam_carrier.entry_test` accepted `r["ok"]` alone (repaired to `and r["n"] == n`, and
control 9 now compares the batched counter with `assemble` on **every** bar size in a five-wide window
for eight declarations, not one size of six); `shared_box.entry_test` accepted on `overlaps == 0` alone
(repaired to require `cert["n"] == n` and the target side) and its `beats_family` counted
**closed-form** "better" configurations with **no pose built at all** — a beat claim with no
certificate, now built, gated and certified row by row (`certify_better`, `better_cert`,
`beats_family_certified`), with control 10 checking the closed form against the independent exact SAT
on the built pose for eight configurations and control 11 checking the certificate itself;
`motif_wheels.judge` gated a state at the declared `n` without requiring the state to carry `n`
cells (now `count_mismatch`, selftest 13/13 still green); `ext_census` wrote a side from the
declaration without recording the pose's count (now `count_ok`, skipped if it fails, selftest OK).
**No published number moved**: `seam_carrier` re-runs 2/110, `shared_box` 0/110 with 0 `better` rows,
the other two are unchanged — the defects were latent, not realised. `block_bed_r.py` (doc 104) is the
requested extension: **r equal runs per axis** with `r - 1` equal gaps `(L - K)/(r - 1) > 0`, the same
bedding rule and the same `n = K^2 - D + p*q`, with the analytic `D` cross-checked against
`assemble_r` on every declaration tried and a hit requiring `r["ok"] and r["n"] == n`. **The r = 2
member is run 145's symmetric split exactly** (control 1: same positions, same gap) and reproduces
**19/19 of its rows at 19/19 of its declarations**. The entry test is **19/110** again — `r = 2`: 19,
`r = 3..6`: **0** — a FAIL by one. The beat probe over the **19 reach rows** (the only rows the family
reaches at all; a 110-row sweep at five run counts is >2 h, and run 146's full-110 `r = 2` probe
already returned 0 in 949,243 trials) searches 183 (row, side) windows and **124,176**
(side, K, shape) trials: **0 count matches, 0 refusals, 0 beats**, with `--control` re-finding
**19/19** ties at exactly their delivered side. **Extra translates buy no reach**: the gap shrinks as
`r` grows and the block beds more of the carrier, so the count surface grows without the side
falling. No candidate, so **C1–C4 was not entered**; `submission.csv` and root `WHITEBOARD.md`
untouched; the delivered total stands at **22.217428576** (554 beats, 446 grid ties). *(at that time)*

**Run 148 (2026-11-26) — the carrier's ceiling: the whole surface swept, and the block's position
spent.** Runs 145–147 *visited* the block-bedded carrier (19/110 reproduced, then 949,243 and 124,176
trials, 0 beats). The count is a **step function of the side** — each carrier cell is bedded on one open
interval of sides, so `D(L)` is a finite step function — so the family's whole `(side, count)` surface
can be swept once, exactly, instead of probed per row: `carrier_ceil.py` puts every endpoint in
`(m + n√2)/4` with integer `m, n` and orders them with the integer sign test, so the sweep names no
tolerance. **At `n ≤ 100` (25,935 declarations, `K ≤ 10`, `p+q ≤ 14`, sides `< 10.5`) the family reaches
98 of 100 counts, ties 16 rows exactly (20, 30, 40, 42, 56, 57, 58, 65, 72–74, 89, 91–94) and beats
none**; the falsifier — 49 proved-optimal rows, which no legal pose can beat — **fires on nothing**. At
`n ≤ 225` (213,150 declarations, `K ≤ 15`, `p+q ≤ 21`) it reaches 129 of 225 counts, **ties 24 rows
(…, 101, 111–114, 116, 117, 124) and beats none**, with 96 counts never attained at all and 57 rows
sitting above their delivered side by a measured deficit (`n = 28` by `0.003983`, `n = 90` by
`0.005961`, `n = 12` by `√2 − 1`). **Band 5 is answered inside the map**: with `L < 5` the block must fit
(`p+q ≤ 7`) and `K = 4` needs `p·q − D = 4`, and the family's least side at 20 is exactly
`5.000000000000` — the tie, not a beat. Then the family's **last unspent parameter, the block's
position**, is spent on the seven open (non-proved) tie rows `12, 20, 30, 42, 56, 72, 91`: 40 sides ×
7×7 offsets × every `(K, split, shape)` = **421,713 declarations, 0 nominations**, with every proved row
refused before any geometry is looked at. The reason is structural: a beat needs `K ≤ k−1` and `L < k`,
so the seam gap is under one unit and the block always beds cells — the least bed slides down only to
2, 3, 4, 5, 7, 7, 10 as `k` grows, while the count law's cheapest declaration asks for **0**. Two facts
forbid a shortcut: the reachable bed is **not an interval** (a symmetric declaration takes only even
values, `{8, 10, 12}`) and it **steps by up to 4**, so offsets must be enumerated, not bisected.
**No candidate, so C1–C4 was not entered**; `submission.csv` and root `WHITEBOARD.md` untouched; the
delivered total stands at **22.217428576** (554 beats, 446 grid ties). Doc 105. *(at that time)*

**Run 149 (2026-11-26) — the block's position decided, not sampled; and three run-148 claims
corrected.** Run 148's third measurement was a *probe* (40 sides × 7×7 offsets × every declaration =
421,713 declarations, 0 nominations); a probe's zero is a sample. This run replaces it with a decision.
One carrier cell against one block rectangle is the SAT test of two squares: four strict half-spaces,
**affine in `(L, cx, cy)`**, so each cell's bed-set is **convex** and a box in those three parameters
carries an exact floor (cells bedded at every point) and ceiling (cells bedded at some point). A branch
and bound prunes a box when the floor exceeds the count law's demand `D* = K² + m − n` or the ceiling
falls short; an empty box list is a theorem. On the seven open, non-proved tie rows
`12, 20, 30, 42, 56, 72, 91`: **1,579 declarations, 15,349 boxes, every box emptied, 0 survivors** — no
side below the grid side and no position of the block attains a row's count. The same engine runs the
**notched** block (`p×q` minus an `a×b` corner, `a, b ≤ 2`) through **6,038 declarations and 69,614
boxes** with the same result; the L is exactly the union of two full rectangles `(p−a)×q` and
`a×(q−b)`, so its floor is the union of their forced sets and its ceiling the full block's possible
set, and the notch lowers the demand by `a·b` while freeing at most the band a corner can reach.
**8 controls**, including a planted-configuration walk (no false zero) — which is what caught the
missing seam law `L ≥ K` in the first draft, where a "hit" turned out to be a carrier whose two runs
overlap. **The run-148 sweep was then re-run and three of its claims corrected:** `family_map`'s default
`counts_max = 130` was filtering the wide map, so the same 213,150 declarations reach **223 of 225**
counts and tie **58** rows (not 129 and 24; `n = 131`, listed as never attained, is attained on
`L ∈ (12, 12.292893218814]` by `(12,1,1,1,9)` inside that very box); "unattained below the cap" was
written as "unattained anywhere", which the cap cannot support; and the `n ≤ 100` map's two missing
counts are **3 and 99**, not 1 and 2. Ledgers regenerated (`carrier_ceil.json`, `carrier_ceil_wide.json`,
`carrier_offset.json`). **No candidate, so C1–C4 was not entered**; `submission.csv` and root
`WHITEBOARD.md` untouched; **22.217428576** (554 beats, 446 grid ties). Doc 106; doc 105 §0.

**Run 150 (2026-11-26) — the same exact decision on every open row, the complete shape box, and two
defects in run 149's own framing.** Run 149 decided the block's position on seven rows; this run decides
every open, non-proved row up to 100 — the sixteen the sweep calls `tie reached` (`open_rows()` derives
them from the sweep's ledger and asserts the result, so the scope is not hand-picked) plus `n = 12` — and
widens the parameter box to the complete one. **Seventeen rows: 7,381 declarations, 94,339 boxes, every
box list emptied, 0 survivors**; `n = 65` is the expensive row at 46,134 boxes. Four new rows are k = 9
(65, 73, 74) and five are k = 10 (89, 92..94 plus 91 re-run).

**Two defects in run 149's framing, both now fixed.** (a) *The interval's end was the grid side; a beat
needs the delivered side minus the project's `1e-8` floor.* For fourteen of the sixteen rows (and for
`n = 12`) the two differ by 1.6e-9 and run 149's domain was a **superset**, so its verdicts stand as
stated. But `n = 40, 65, 89` deliver 1.7e-9 **below** their grid side and the family attains the count
**at** the delivered side with `K < k`, i.e. inside `[√n, k]` — so those rows can never be emptied on a
grid-side interval, and a hit there is a tie, not a beat. The minima pass found it on its own: `n = 65`'s
least bed under the grid-side interval is **0** (its cheapest declaration attains the count at 8.5355).
`domain()` now ends at `min(k, delivered(n) − 1e-8)` with `delivered(n)` read exactly from the CSV.
(b) *`SMAX = 13` was a cap only at `k = 10`.* The complete bound is `p + q ≤ isqrt(2k²−1)` — 5, 7, 8, 9,
11, 12, 14 for `k = 4..10` — so nothing was lost for `k ≤ 9`, but `k = 10` gained `p + q = 14` and with it
the 7×7 block. `PMAX = 10` was never binding.

**`n = 12`'s minimum is certified rather than read off a sample.** The minima ask the same search for the
least `v` with a hit, every smaller `v` having been emptied: `D = 0` is emptied, `D = 1` is emptied, `D = 2`
is a **hit** at `(L, cx, cy) = (3.999999735963447809, 2.025124976626836406, 1.560660450042059492)`, where
the counter reads 2. So the least bed over the legal domain is **exactly 2** and the row is one cell short
at the `K = 3`, 2×2 declaration (`D* = 1`); the row's cheapest demand `D* = 0` (a `K = 3`, 1×3 block) is
still 2 cells short. `n = 20` reads 5 against `D* = 0` at `(4,1,3,1,4)` and 2 at `(4,2,2,2,2)`. Rows whose
cheapest demand is larger are reported with the root floor and *not* minimised — no number is dressed up
as an answer it is not.

**Controls 9/9** (the minimiser added as 9, the interval end as 6b: 4.9999999916 at row 20, 8.5355338977 at
row 65). Ledgers `carrier_offset.json` (plain: 17 rows) and `carrier_minima.json` (new). The notched
family is unchanged: seven rows, an interval that is a superset of the beat interval there. **No
candidate, so C1–C4 was not entered**; `submission.csv` and root `WHITEBOARD.md` untouched;
**22.217428576** (554 beats, 446 grid ties). Docs 105 (three figures) and 106 (§3 rewritten, §5, §6, §7, §8).

**Run 151 (2026-11-26) — the n <= 100 block frozen, and the high rows' scalable motifs audited
exactly.** Part 1 closed the block: `b9c211a` and `1c82914` are pushed (branch
`freebuff/4f844fe855227d42b936412b`), and nothing below 101 was touched again. Part 2 asked the
question the brief put in front of the campaign — have the delivered rows in 101..1000 actually
*exploited* the literature's scalable constructions? — with an instrument instead of an opinion.

`scripts/scale_motifs.py` (new, float-free, 24 decision functions / 0 naming float) rebuilds every row
whose cells are 0/45-degree words as an exact Q(sqrt 2) pose from the CSV's decimal text: **519 of the
1000 rows** (446 all-axis, 73 with 45-degree cells). From those bases it grows the three families of the
brief, each from its own law: **(A)** k x k products with cell trims — every n in
[`k^2 m - m + 1`, `k^2 m`] at side `kL`; **(B)** Friedman's unit-border inflation
`n -> n + 2 floor(L) + 1` at `L + 1`, iterated to 12 steps, the floor exact in Q(sqrt 2); **(C)** a b x b
block at the 45-degree / 8-15-17 / 3-4-5 word with an exact greedy corner fill (each cell adjudicated by
the SAT predicate, bucketed by integer cell).

**Result: 33,074 candidates over all 900 rows of the window, 0 strict beats.** A 28,904 candidates over
900 rows, best margin **-1.5e-9** (row 133: a 2x2 product of row 34 gives 12.000000003 against a
delivered 12.000000002). B 4,052 over 547 rows, best margin **+1.9e-9**: row 962 is reached by twelve
different bases, and the cascade from row 901 lands at 31.520815300 against the rendered 31.520815284 —
the table's row *is* the cascade, and the 1.9e-9 is the CSV's 12-dp rendering. C 118 over 91 rows, best
margin -0.177: the parametric family lands on grid ties and is 1-2 units above the table everywhere
(45-degree b=10: 166 cells at 14.142 = 9.8 % above sqrt n, against the delivered 13.000 at 0.9 %; 8-15-17
b=10: 147 at 13.529 = 11.6 % against 12.657 = 4.4 %). Across the window **425 of the 900 rows are
reproduced to 1e-6** by these families, 17 are within 1e-2, 458 are more than 1e-2 above.

**The named motifs, specifically.** The brief's `n = 272` (delivered **16.965586**, a general-angle pose —
it is *not* an exact 0/45-degree base) is not in the rational-block family's count law at any `b <= 20`,
`extra <= 2`: its neighbours are 259 (17.588 vs 16.591), 289 (18.000 vs 17.000) and 293 (18.941 vs
17.623), 1.0-1.3 above. So the spinor motif as reconstructed cannot reach the row, and the delivered pose
at 272 is not the motif.

**Controls 9/9** (the CSV read exactly, the 3x3 gate, row 20's rebuild, the product and border count laws,
the planted duplicate, both words at b=6 with their spare area, the margin rule at row 120, the bytecode
audit). Ledger `workspace/push/scale_motifs.json` (base census, per-family census, every strict beat —
none, and the best candidate at every row). **No promotion: zero candidates passed the margin, so C1-C4
was never entered**; `submission.csv` and root `WHITEBOARD.md` untouched; **22.217428576** (554 beats, 446
grid ties). Doc 107.

**Run 152 (2026-11-26) — the beat count the guard could not see, and exact bases beyond Q(sqrt 2).**
Two defects, both closed by measurement.

*The record.* The README summary said **553 / 1000** rows beat the grid while `sqscore` reported **554**,
and `record_guard` passed it. Nothing in the guard was broken: both of its fatal rules key off
`SCORE_RE = 2[0-9]\.[0-9]{5,9}`, so a beat count was never *looked at* — row 90's promotion moved the
score and the beat count in the same commit, every document updated for the score passed, and `553/1000`
stayed. Five lines carried the stale count with current-state context: `README.md:48`, `STATUS.md:386`
(also `Grid-tied 447` and `Total improvement -6.719613`), `STATUS.md:569`, `REPRODUCE.md:6` and
`00-OVERVIEW.md:14`; all five are fixed (554, 446, -6.720241). **R3 is new**: a line that counts the
beats must quote `sqscore.summarise()`'s count when it is a claim — a table row, a currency sentence, or
a line naming the *current* score; a line naming only a superseded score is history (the `09-CASCADE.md`
run-38 quote stays), same TAGS opt-out as R1/R2. On the fixed record R3 flags nothing and the guard
reads `delivered 22.217428576, beats 554 ... 401 totals, 21 beat counts`. Its limit is stated: R3 is
**line-scoped**, so `REPRODUCE.md` and `00-OVERVIEW.md`, which put the score on one line and the count on
the next, were invisible to it and were fixed by hand.

*The bases.* `scripts/exact_words.py` (new, 10 decision functions, 0 naming float, 8 controls) decides
which rows are exact sentences over the whole **degree-2 catalogue**: the rational words (Pythagorean and
half-angle, all in Q), and every word with `cos^2`, `sin^2` rational in `Q(sqrt k)` — 45 degrees is k=2,
`atan(1/2)` is `cos^2 = 4/5` (k=5), `atan(1/3)` is `9/10` (k=10), 30 degrees is `3/4` (k=3). Quarter
turns are the **axis word** (the unit square is invariant), which run 151's 0/pi/pi4 test refused — that
is where most of the new rows come from. The fit is sized to the data: `cos^2` within **1e-10** of a
rational with denominator <= 2000 (the 12-decimal angle perturbs it by ~1e-12; a random real misses by
~1e-7), `sin^2` taken as the exact complement and required to match to the same band, and the rebuilt
side must reproduce the delivered side to 5e-9.

The census goes from **519 to 552 recovered bases** (Q 450, Q(sqrt 2) 102) and the 33 new rows are
`19, 26, 50, 66, 85, 104, 125, 149, 171, 174, 198, 201, 202, 230, 231, 262, 296, 331, 369, 408, 449,
492, 493, 538, 585, 586, 634, 635, 678, 679, 686, 853, 974`. **Two of them are not exact sentences:**
at 45 degrees, rows **678** and **679** overlap by one pair at clearance **-3.34e-10** — their poses rest
on a 45-degree block that is off by ~1e-10 rad. Run 152 gates the extension's 33 inferred sentences
before trusting them, so both are dropped: **550 trusted bases** (Q 450, Q(sqrt 2) 100; words axis 446,
mixed 104) and **450 refused** (448 not a declared word + 2 overlapping at the gate). The other
quadratic fields are **empty — measured, not assumed**: no row in 1..1000 is a Q(sqrt 3), Q(sqrt 5) or
Q(sqrt 10) sentence, though the classifier's controls recover `atan(1/2)`, `atan(1/3)` and 30 degrees
from the angle alone. The 448 refusals are not near-misses: median **71 distinct angle values** per row
(min 2, max 998) — general-position poses, not lattice motifs.

*The re-run.* **36,043 candidates over all 900 rows of 101..1000, 0 strict beats**: A 31,577 candidates
(900 rows, best -1.498e-9 at row 133), B 4,348 (554 rows, best +1.936e-9 at row 962), C 118 (91 rows,
best -0.177). The wider census moves exactly one frontier side: at n=500 the newly recovered row 125 gives
a 2x2 product at **23.414214** where run 151's best was 23.485281 — still **0.56 above** the delivered
22.850605. n=272 stays 18.000000 against 16.965586. No promotion: zero candidates cleared the margin, so
C1-C4 was never entered; `submission.csv` and root `WHITEBOARD.md` untouched; **22.217428576** (554
beats, 446 ties). Controls: `exact_words` 8/8, `scale_motifs` 13/13, 25 decision functions (including a 3x3 grid at `atan(1/2)`
in Q(sqrt 5) gating at exactly `9/sqrt 5`), `record_guard` clean. Ledger gains `base_fields`, `refused`
and `base_gate`. Doc 108.

**Run 153 (2026-11-26) — the prose beat count closed, and a composite family that is bounded by the
area bound.** R3's claim test in run 152 knew only table rows, currency sentences and lines naming the
score, so `RECONCILIATION.md`'s canonical block — score on one line, `rows beating the grid:
**553/1000**` on the next, under `## Canonical state` — was invisible. Three additions close it: a line
under a heading that declares the current state (`canonical|current|delivered|results|status|frontier|
state`) is a claim whatever its shape; history is decided per **paragraph** (so a run-log entry with a
superseded score at the end of one line and its beat count at the start of the next stays history); and
fenced code is skipped. The scan examines 19 beat counts on claim lines, flags exactly
`RECONCILIATION.md:10`, and that line is fixed (`554/1000`, noting 553 before the run-140 promotion).
Two shapes that a naive prose rule would have flagged are correctly exempt and worth recording:
`04-RUN-LOG.md:116` (`454/1000 beat grid`, Run 14, score on the previous line) and `09-CASCADE.md:21` /
`NEXT_STEPS.md:44` (tables quoting the superseded `22.218056945, 553/1000`); counts of something else
(`929/1000` verified rows, `540/1000` tilt-support rows, `875/1000` title counts) stay out because the
beat vocabulary is still required.

**Family D — composites.** The 550 trusted bases now seed a fourth family: a base in `[0, L]^2` and an
exact motif's square bbox in `[L, L+S]^2` (the far corner), with both L-shaped strips — the whole free
area `2 L S` — filled to the integer lattice. The motif library is the twelve C poses (3 words x
`b = 2..5`) plus the smallest bases themselves (`L <= 6`), since a base is the densest rigid tile we
own; the count is `n = n_base + m + 2 nx ny` with `nx = floor(L+S) - ceil(L)`, `ny = floor(L)`, both
exact, and trims `r = 0,1,2` give three counts per `(base, motif)` at the same side (784 distinct rows
reached). Validity is structural (the two bboxes meet only along lines); the built pose is gated in the
selftest and in C1.

**The bound, and the result.** Since `n <= L^2`, `m <= S^2` and the strips hold at most `2 L S`, every
composite satisfies `n <= (L+S)^2`: family D can never be denser than a perfect tiling of its own frame,
so it can tie the grid and never beat it. The measurement matches exactly — **57,388 candidates over
784 rows, 0 strict beats**, the closest at **-1.448e-9** (row 111, `base36` in `base25`: 11.000000003
against the delivered 11.000000002, a grid tie) and the second closest at **-0.0032** (row 110): the
only composites near a delivered side are the ones that *are* the grid. Over the whole window 436 of the
900 best-per-row margins are more than 1e-2 above. The full audit is now **93,431 candidates over all
900 rows, 0 beats** — A 31,577 (best -1.498e-9, row 133), B 4,348 (+1.936e-9, row 962), C 118 (-0.177),
D 57,388 (-1.448e-9). D is the best candidate at 70 rows and improves n=272 from 18.000000 to
**17.742641** (still 0.777 above 16.965586); n=500 stays with A at 23.414214.

**Why the negative is structural.** (A) multiplies a packing by `k^2` in side `kL` and so preserves
density; (B) raises it toward 1 and its ceiling is the grid, which is why its best margins are +-2e-9
and why it reproduces the table; (C) is a rotated block in its own bbox and can use at most `b^2/(bw)^2`
of it (0.66 realised at 45 degrees); (D) is bounded by `(L+S)^2`. A composition of rigid tiles cannot
beat a row that is denser than the grid, and 554 delivered rows are.

**Controls 15/15** (run 152's 13 plus the composite law — row 20 + the 45-degree 3x3 motif = 60 cells at
`L = 9.242640689`, exactly `L + S`, strips `2 x 3 x 5 = 30`, the built pose gating with 96 contacts —
and the frontier probe: rows 20/50/120's best composite is n=266 at -0.177). `exact_words` 8/8,
`record_guard` clean. **No promotion**: zero candidates cleared the margin, so C1-C4 was never entered;
`submission.csv` and root `WHITEBOARD.md` untouched; **22.217428576** (554 beats, 446 ties). Doc 109.

**Run 154 (2026-11-26) — the two-stage solver built, and the annealer's 1e-2 wall.**
The brief was the one thing 153 runs had never done: stop asking the exact machinery to *find* a
packing and let a numerical search *propose* one, then force it through the exact pipeline. So this run
built the missing half. `scripts/proposal_anneal.py` is Stage 1 and the only float in the campaign:
perturbed-grid, strip, 45-degree-wedge and random seeds; squared-penetration energy over the four SAT
axes plus a boundary term; a shrink continuation `k -> k - 5e-5 -> k - 1e-4` with a **hard** box; four
seconds per seed. `scripts/snap_certify.py` is Stage 2 and has no float at all: it turns each angle into
`t = sin/(1+cos)` in `Decimal`, fits `t` to a rational with denominator `<= 32`, rebuilds the orientation
as the rational spinor `((1-t^2)/(1+t^2), 2t/(1+t^2))`, snaps the centres to rationals with denominator
`<= 1e9`, repairs overlaps by an exact Gauss-Seidel sweep (each sweep pushes the later square of a pair
along its best axis by exactly the penetration and clamps it into `[0, L]^2`), and adjudicates with
`qsqrt2.gate(..., exact_field.Q)` plus `verify_certificates` in field `"Q"`. **The targets** were measured
exactly, not by float: of the 446 grid ties, 249 have deficit `r = k^2 - n <= 12`, and excluding
Nagamochi's proved `r = 1, 2` and applying the brief's priority (`r = 3, 4` at `k = 11..15`) gives 20 rows
— tier A 117, 140, 118, 165, 141, 192, 221, 166, 193, 222; tier B 111, 133, 112, 157, 134, 113, 158, 135,
184, 159 — every one with a delivered side of exactly `k`. **Stage 1 found nothing that qualifies:** at
`k - 1e-4`, inside the container to the last digit, the best worst-penetration is **1.49e-2** (n = 112)
and the worst **3.60e-2** (n = 133), i.e. 1,490x to 3,600x above the `1e-5` pass line, with a tight
distribution that is the signature of a search stuck on the lattice it starts from. **Stage 2 ran on all
twenty anyway** for conversion diagnostics: the snap is nearly free on near-lattice poses (most rows
unchanged, `t = 0` exactly representable), while the exact repair *raises* the worst penetration on 18 of
20 rows (up to 5.9x) because separating a pair in an over-full box hands the overlap to the neighbour —
and the exact gate then refuses all 20 at `ok`, before the margin is ever consulted. **0 of 20 pass
C1-C2**; `submission.csv` and root `WHITEBOARD.md` untouched; score **22.217428576**, 554 beats, 446
grid ties. Controls: `snap_certify` **7/7** (spinor identity, the CSV angle 0.927295218001612 re-snapping
to `t = 1/2`, a rational 3x3 grid gating with 20 contacts and passing C1/C2, a 0.1-overlap chain
repaired to residual 0 in 2 sweeps, an illegal pose refused at the gate, a legal tie refused at C2, and
the module's own bytecode audit at 0 float offenders); `exact_words` 8/8; `scale_motifs` 15/15;
`record_guard` clean; `glm_wheels --audit` **703 functions, 0 offenders** with `snap_certify` added to
the audited list and `proposal_anneal` deliberately excluded as the declared float stage. The finding is
structural, not budgetary: a `1e-4` shrink of a jammed `k x k` lattice needs a rearrangement, and a
spinor with denominator <= 32 quantises to ~1e-3 rad (1.5e-2 of slop at k = 15), so a proposal that only
just clears `1e-5` cannot survive the snap — the next version must **anneal on the word alphabet itself**
(rational spinors as the move set), which makes the snap the identity. Doc 110.

**Run 155 (2026-11-26) — the calibration gate, and the solver it stopped.** The brief put a tripwire in
front of the target run: `proposal_anneal.py --selftest` must discover packings that beat the integer grid,
cold, at `n = 5` (`L <= 2.71`), `n = 10` (`L <= 3.72`) and `n = 39` (`L <= 6.85`), with max overlap
`< 1e-6`, and no `n > 100` work is allowed until it does. Both stages were rebuilt first. **Stage 1** is now
a genuine multi-body solver: a smooth SAT energy (log-sum-exp over the four axes of every pair, softplus'd so
overlaps cost their square), joint **L-BFGS-B over all 3n coordinates**, a **Lubachevsky-Stillinger inflation**
(1% side steps with a relaxed pose at each), **basin-hopping** as the global escape, and a simultaneous Jacobi
**quench** instead of run 154's sequential sweep. **Stage 2** got the precision and the repair the brief asked
for: `cf_convergents` walks the continued fraction of `t = sin/(1+cos)` and keeps the last convergent with
`q <= 100000` (the 3-4-5 angle returns `t = 1/2` exactly; 45 degrees gives `q = 80782`, `|t - p/q| = 5.42e-11`,
i.e. under `3e-9` of slop at `k = 15`), and `relax_simultaneous` replaces the sequential push with an exact
**damped Jacobi** residual field over `Fraction`s plus an exact closure at `pen + 1e-18`. **The gate's verdict:
5 PASS (`-1.367e-4` at 2.71, 51 s), 10 PASS (`+4.441e-16` at 3.72, 97 s), 39 FAIL (`+3.301e-2` at 6.85, one
restart, 526 s)** — so, by the brief's own rule, the target run did not happen: no row of 101..1000 was
searched, no candidate reached C1, `submission.csv` and root `WHITEBOARD.md` untouched, score still
**22.217428576** (554 beats, 446 ties). The gate earned its keep twice on the way: it caught the SAT measure
being **inverted** (the pair's state is the MINIMUM penetration / MAXIMUM slack — the first draft took the
other one and reported a full unit of overlap for a legal five-square lattice) and a shrink schedule six
times too coarse. It also forced the **clamped-grid floor** the brief asked for: `snap_certify --baseline`
measures the trivial lattice at `L = k - 1e-4` exactly in `Q` and gets **1.000e-4 on all twenty rows**
(11-26 violations) — ten times *worse* than the `1e-5` pass line, and 149x better than run 154's best
proposal (`1.49e-2`), which is the clearest statement yet of how far that solver was from useful. The failure
is a cost failure, not a mystery: one `solve` at `n = 39` takes ~8 minutes (160 basin-hopping steps, each an
L-BFGS run with a numeric gradient), `n = 118` has 19x the pairs and 3x the coordinates, and the gate's budget
is checked between restarts, so the slow case got one attempt. The named next step is the **analytic gradient**
(one pass instead of `3n` finite differences, ~100x at `n = 118`) plus bounded per-solve restarts and
defect-lattice seeds; until then the solver is calibrated at five and ten squares and refused at thirty-nine.
Controls: `snap_certify` **8/8** (24 decision functions, 0 float), `exact_words` 8/8, `scale_motifs` 15/15,
`record_guard` clean, `glm_wheels --audit` **0 offenders**. Doc 111.

### Run 156 — 2026-11-26 — the analytic gradient lands, and the gate moves from cost to search

The brief named run 155's three bottlenecks and all three are now in `scripts/proposal_anneal.py`, measured:
**(a)** `energy_grad` returns the smooth energy and `dE/d(x, y, theta)` for all `3n` coordinates in one
vectorised pass — penetration, softmax smooth-minimum, softplus and walls differentiated in closed form —
verified against central differences at **`2.46e-9`** over 135 coordinates (`n = 5`, `n = 40`) inside
`--selftest`; measured **86.1x** on 60 L-BFGS-B iterations at `n = 39` (3.12 s -> 0.04 s), one gradient
pass costing 1.24x a value evaluation at `n = 118` (5.28 -> 6.54 ms), which means **~1,835 gradient passes
fit in 12 s at `n = 118` where finite differences managed ~6**. **(b)** `Cap(seconds)` raises `StopRun` from
*inside* L-BFGS-B's and basinhopping's callbacks, so a restart returns its last iterate at the cap — the
gate's three cases now take **8.2 s / 12.3 s / 38.5 s** with 8/12/15 s per-restart caps, against run 155's
**526 s single restart** at `n = 39`. **(c)** `seed_defect` removes the `m^2 - n` missing cells at the
boundary and corners, and `seed_corner` builds a `floor(sqrt n) x floor(sqrt n)` block plus the leftover
cells tilted into the margin, joining strip/lattice/random. **The gate's verdict: gradient PASS, and then
n = 5 FAIL (`+1.450e-1`), n = 10 FAIL (`+9.333e-2`), n = 39 FAIL (`+3.626e-2`)** in 59.1 s total — so, by
the brief's own rule, the `n > 100` run did not happen: no row of 101..1000 was searched, no candidate
reached C1, `submission.csv` and root `WHITEBOARD.md` untouched, score still **22.217428576** (554 beats,
446 ties). The failure is no longer about cost. Twelve configurations (both new seeds plus strip and random,
perturbation scales 0.06-0.8 position and 0.3-1.6 radians, thousands of basin steps each) all jam at
`8.2e-2` to `1.9e-1` at `n = 5`: the optimum at `2 + 1/sqrt 2` needs its fifth square *between* the block's
corners, a topological rearrangement no single-square jitter can make, because the gap it must pass through
is closed at the current pose. The named next step is therefore a **move set** — teleport-into-hole using
run 127's `legal_slide` void seats, block swaps, or a constructive enumeration of the block-plus-`r`
topology — not a faster version of the same perturb-and-relax. The clamped-grid floor stands unchanged from
run 155: `snap_certify --baseline` penetrates **1.000e-4 on all twenty rows**, ten times worse than the
`1e-5` pass line, so everything this solver produced (>= `2.7e-2`) is worse than doing nothing.
Controls: `snap_certify` **8/8** (24 decision functions, 0 float), `exact_words` 8/8, `scale_motifs` 15/15,
`sqscore` 22.217428576, `record_guard` clean, `glm_wheels --audit` **0 offenders**. Doc 112.

### Run 157 — 2026-11-26 — the structural move, and the gate opening at five and ten

Run 156 named a move set as the next step and this is it. **`squeeze_ladder`** takes the jam apart
deliberately: pick a cell, drop it near the centroid at 45 degrees (both jittered), let L-BFGS-B
re-form around it, quench, keep only improvements. A jitter and a seat search cannot put a square
*inside* a solid block -- every seat with room is outside it -- which is exactly why `n = 5` sat at
`1.45e-1`; the squeeze makes the cell illegal on purpose and the block opens into the `2 + 1/sqrt 2`
arrangement of four corner squares plus a 45-degree centre. Two more seat moves from run 127's family
join it in `_StructStep`, scored by the exact four-axis slack: **teleport into a void seat** and
**block swap** (a lattice cell and a tilted one exchange places). The gate now reads **n = 5 PASS
`-7.514e-05` in 3.3 s**, **n = 10 PASS `-4.632e-05` in 4.7 s**, **n = 39 FAIL `+2.727e-2` in 41.0 s**,
**49.1 s total**, with the two new controls green: gradient `2.46e-9`, and the seat finder pinned to
`legal_slide` on the 3x3-minus-centre pose (72 pair slacks agree to `0.0e+00`, all 7 exact seats
legal). Four bugs stood between the move and the pass and each is recorded in doc 112 section 6: the
slack port was short by half a unit and took the min where run 127 takes the max; the cap abort
returned the last step instead of the best pose (a `-4e-5` pose came back as `3.6e-1`); the ladder
ran last so it never ran; and it ran on the inflation's smeared output where it fails ten times in a
row, passing only on a fresh lattice block (1-6 attempts). **n = 39 is still refused** -- 83% density
needs a scale-aware move (a five-cell squeeze does not open a 39-cell pose) -- so no row of 101..1000
was searched, no candidate reached C1, `submission.csv` and root `WHITEBOARD.md` untouched, score
still **22.217428576** (554 beats, 446 ties). Controls: `snap_certify` **8/8** (24 decision functions,
0 float), `exact_words` 8/8, `scale_motifs` 15/15, `record_guard` clean, `glm_wheels --audit`
**0 offenders**. Doc 112.

### Run 158 — 2026-11-27 — band shear, strip rotation, and a calibration case that measures the wrong job

Run 157 named a scale-aware move as the fix for `n = 39`; this run builds the three the brief names and
measures what the case costs. **`band_shear`** takes a contiguous run of cells on one of four axes (x, y,
both diagonals), shifts it transversely and leans the boundary strips on both sides into the seam with a
common sign; **`bundle_rotate`** grows a nearest-neighbour chain and rotates it *rigidly* about its
centroid, so a ribbon turns without any cell moving relative to its neighbours; **`seed_bridge`** puts two
axis sub-grids in opposite corners and seats the leftovers at a fixed tilt in the diagonal seam
(`seat_at_angle`, run 127's four-axis slack over an `11 x 11` centre scan); `struct_ladder` gives them the
keep-best ladder (40 % cell squeeze, 30 % shear, 20 % bundle, 10 % bundle+seam) and `_StructStep` spends
40 % of its moves on the two collective moves. Gate: **n = 5 PASS `-7.215e-05` in 3.3 s**, **n = 10 PASS
`-4.632e-05` in 4.0 s**, **n = 39 FAIL `+2.500e-02` in 30.4 s**, **37.9 s total**, gradient `2.46e-09`,
seat control 72/72 slacks to `0.0e+00`. The collective moves bought `2.3e-3` at 39 — nothing. Four
measurements say why: the case's side 6.85 is **0.57 % above the best known packing in the world**
(6.81072208306864, Schadt 2026, degree 5, Galois `S5`); forty bridge variants land at best `+2.5775e-02`
(median `6.748e-02`); deflation from a *valid* 7.00 pose floors at `+1.1778e-02` at 6.95 and `+3.541e-02`
at 6.85, unchanged when the path and the per-step relaxation are doubled (`3.5413e-2` against `3.5414e-2`)
— a jam, not a budget; and the solver *passes the work it is for*: **`n = 39` at `L = 6.9999` gives
`+4.663e-15` in 5.3 s**. The target regime is close but not open either — `n = 118` at 10.9999 reaches
`+2.069e-05` with `defect` (50 s), twice the `1e-5` line, while `bridge` (`1.35e-1`) and `strip`
(`9.11e-2`) are actively harmful there. **So the gate still refuses: no row of 101..1000 was searched, no
candidate reached C1, `submission.csv` and root `WHITEBOARD.md` untouched, score still 22.217428576**
(554 beats, 446 ties). Doc 113 recommends (and does not action) replacing the third case with the target
regime — `n = 39` at `7 - 1e-4`, or `n = 118` at `11 - 1e-4` — because as written the case asks for a
record packing, not for the job. Controls: `snap_certify` **8/8** (24 decision functions, 0 float),
`exact_words` 8/8, `scale_motifs` 15/15, `record_guard` clean, `glm_wheels --audit` **0 offenders**. Doc 113.

### Run 159 — 2026-11-27 — the landscape, and the ten-row list aimed at proved optima

The brief asked to close the last factor of two at `n = 118, L = 11 - 1e-4` and then run the ten open ties.
The first is impossible: **`s(k^2 - 3) = k` is proved for every `k >= 6`** (Daniel 2026, Lean, `Valid7`,
rebuilt by the Squares Project with two exact checkers), and the catalogue records **`n = 118` proved with
upper = lower = 11**; its companion **`s(k^2 - 4) = k` (k >= 5)** covers `117, 140, 165, 192, 221` as
reported-proved (`ValidTilt9`, reported independently by Hosono). So the whole ten-row list of runs 154-158
was a list of rows that can neither be beaten nor promoted, and **nothing was re-cut and nothing was run**.
The same wall shows on an *open* row: `n = 111` (k=11, r=10, catalogue best known = the grid) at
`L = 10.9999` lands at **`+2.151e-05`**, twice the `1e-5` line -- `k - 1e-4` on an open tie means beating the
best packing known to anyone by `1e-4`, and a 97.5 %-dense pose has no slack to give. Two real `--run`
defects fell out of using it: `--budget 6` took **80.1 s** (the clock was checked only between passes and
each seed kept its own 15 s cap; `solve_best` now splits the remaining budget across the seeds, and the
uncapped quench is scaled to the time left -- the same row costs **6.2 s**), and the seed order is now wired
as run 158 measured it (**`defect` first**). THE LANDSCAPE: the score recomputes to `22.217428576459`
(= `15.076155` beaten + `7.141273` tied); of the 446 ties **152 rows / 2.5008 are locked by proof** (`r <= 4`
or a proved case) and **293 rows / 4.6029 are open**. The r-frontier is measured and clean: `0/120` beaten at
`r <= 3`, a single `1e-9`-pad "beat" at `r = 4`, then `1/28, 2/28, ... 19/19` rising to **every row beaten at
`r >= 27`** -- so the frontier is exactly `r = 5..26`. No known family reaches that band: the October 2026
L-shaped result (grid plus two tilted bands) covers `r >= 8 sqrt(K) + 21` (66 at K=32), i.e. the region this
table has already beaten. The catalogue audit found **30 rows where its verified bound is now below ours**
(the card's "0 behind" was true of the September snapshot; `n = 127`'s `11.810878789` is exactly the
catalogue's previous ceiling, superseded on 16 November 2026): imports worth **+0.008891**, certain, no
search. The leader's `0.163635` is a **1 % side reduction across the 554 beaten rows** -- 1.1 % of their
`15.076` headroom, i.e. polish, not records. Added `scripts/target_audit.py` (import / beaten / open tie /
locked for all 1000 rows, with the score at stake and the frontier table) and
`workspace/catalogue/frontier.json` (324 case records, retrieved 2026-11-27); `PROVED_R` is now `(0,1,2,3,4)`
with the `r <= 12` cap gone, so `--rank` returns the open band (111, 133, 112, 157, 134, ...) instead of the
proved rows. No promotion, `submission.csv` and root `WHITEBOARD.md` untouched, score still
**22.217428576**. Controls: `sqscore` 22.217428576 (554 beats, 446 grid), `record_guard` clean,
`glm_wheels --audit` **708 functions, 0 offenders**, `snap_certify` **8/8** (24 decision functions, 0 float),
gate unchanged (`n = 5` PASS, `n = 10` PASS, `n = 39` FAIL `+2.556e-02`). Doc 114.
| 161 | 2026-11-27 | D0 provenance + D1 open-tie pocket insertion | **D0:** `provenance_repair.py` copied **358** stale `table.json` states from `submission.csv` and fixed the one post-reconcile side (n = 90, `10.0000000018 → 9.9940387756`); `state_src`/`state_digest` on every row, guard `|extent−L| ≤ 1e-9`, **0** overlap, score **22.217428576** (554 beats, 446 ties) unchanged; `reconcile_table` **0 stale sides**, `frontier_census` **0 states differ**, `record_guard` now calls the guard. **D1:** of **293** open ties, **26** have a beaten predecessor; top pockets 656 `0.762`, 56 `0.745`, 999 `0.733`, 30 `0.727`. Bounded 4–8-cell insertion on 29→30, 55→56, 509→510, 655→656, 998→999: **0 pack-legal candidates** (closest 29→30 residual `0.006773`, side `5.966913431` vs grid 6); no C1/C2 entered, nothing promoted. **C1 blocker:** `Q`/`Quad(d)` certificates cannot cover the delivered mixed arbitrary angles; a legal D1 pose needs an interval-trig certificate or an exact-word module. `submission.csv` and root `WHITEBOARD.md` untouched; `glm_wheels --audit` **708 functions, 0 offenders**. Doc 116. |
| 162 | 2026-11-27 | Rational-spinor C1 + widened analytic D1 | **C1 unblocked:** `snap_certify` writes exact `field: "Q"` frames from rational spinors; new control 9 (axis + 3-4-5 + 5-12-13, L = 4) passes C1 and C2 vs 4.1; `interval_verifier` accepts exact `spin(c,s)` (control 8). **D1:** 16-cell module with vectorized analytic gradient (central-difference checked), clamped axis-aligned seed, local damped projection reverted when worse; 4-cell baseline kept. 24 bounded records over the top 26 actionable rows: 16 cells improves 55 (`0.027390 → 0.016633`), 211 (`0.090959 → 0.081257`), 509 (`0.021520 → 0.014819`), 604 (`0.021744 → 0.020807`), 655 (`0.021513 → 0.018633`), 998 (`0.050671`); 4 cells better at 29 (`0.007303`) and 998 (`0.043369`); 20 cells at 655 worse (`0.029871`). **0 pack-legal candidates**; C1/C2 not entered, nothing promoted. `submission.csv` and root `WHITEBOARD.md` untouched; `sqscore` **22.217428576** (554/446), `record_guard` clean, `glm_wheels --audit` **708 functions, 0 offenders**. Doc 117. |
| 163 | 2026-12-02 | House import: 27 records, score 22.217428576 → 22.209488272 | 26 published house records + 1 chain row (n = 332) promoted exactly, superseding run 140's n = 90 row; `submission.csv` and `table.json` re-verified as the CSV pose. Doc 116. |
| 164 | 2026-12-02 | The radix application (§8.3) tested against the 1000-row table | C1 holds (1000/1000: **445 ties, 555 below**), C2 holds (31 squares), **C3 FALSE at n = 5** (2.7071067824 vs `2 + √2/2`, agreement 1.26e-9), C4/C5 do not parse — (3,4,5) and (6,8,10) give the identical spinor. The application fails; the exact-decide method is validated. Doc 120. |
| 165 | 2026-12-02 | Exact angle theorem, subfamily certification, chain audit, regularizer settled | Lindemann–Weierstrass: 445 rows have every angle exactly 0 and every other row a nonzero **rational** angle, so no such row is exactly a rational-spinor pose; the denominator scan relabelled a float screen; `pythagorean_certify.py` and `chain_law_exact.py` added; `regularize.py` committed as a **documented negative** (`--accept` exits 1). Doc 119 §12, doc 120 §8. |
| 166 | 2026-12-02 | One-band-above rerun at the 2e-9 margin; subfamily over all 1000 rows | Parent search unchanged — **6 rows, same parents** (731←679, 732←679, 733←680, 789←734, 963←903, 964←903), so the 6 is not a margin artefact. Subfamily sweep with exact 1e-12 centres: `q ≤ 100` → **450/1000** (445 axis + 5 tilted), `q ≤ 1000` → **453/1000** (445 + 8, adding 5, 202, 680); failing tilted rows' median overshoot 1.0e-5 → **5.2e-8**, max 9.8e-4 → 7.1e-5. Doc 120 §8.2/§8.3. |
| 167 | 2026-12-02 | The 5,000-row review | `scripts/fivek_review.py`: delivered table decomposes **555 beats / 445 ties**, score **22.209488272** (at that time) = 15.105728 + 7.103760; all 445 ties axis-aligned, all 555 beats tilted, and **`c = 1` ⇔ tie** (forward half proved). r-frontier recomputed (342/342 at `r ≥ 27`; only `r = 12` differs from doc 114, by the n = 132 house import). Extended window: 4,000 rows, **805 beats**, **33 seeds → 772 closure rows** (31 parents, median run 23, max 59), every beat lower-half (`j ≤ k`), **0/1,972** upper-half rows built, sum depth 36.1851. Five groupings, five failure causes, six ranked directions; **11 `grid`-labelled rows are not grid poses** (n = 90, 423, 465, 556, 604, 655, 707, 761, 818, 876, 936). The attached division-history study supplies the class-census grouping and the non-planarity reason for the relaxation failures, and no side law. No row changed. Doc 121. |
| 168 | 2026-12-02 | Field import: three house records banked; 11 stale `src` labels fixed | `scripts/import_house163_field.py` reads the algebraic-number-field witnesses n = 179, 202, 263 (`Q(α)`, power basis; α from the producer's isolating interval at 100 digits), checks each spinor on the circle (≤1e-100) and the pose's bbox against the stated side (0 at 100 dp), then renders at 10 dp / 12 dp and gates exact Fractions: **3/3 legal**, min slack 8.7–9.2e-10, gains 0.000212 + 0.000250 + 0.000542; n = 260 not banked here (its score gain is 8.02e-10, and run 163's 1+1e-9 inflation had pushed the rendered side 2.73e-9 above ours — a side-margin miss, fixed in run 169). Score **22.209488272 → 22.208484418** (−0.001003854), beats 555, grid 445, D0 3.6e-15; chain envelope and removal closure checked on the merged table (0/0). `scripts/fix_stale_src.py` relabels the 11 rows: n = 90 → `dewinter`, the ten busyaprime rows → `busyaprime`. `record_guard` gains **R4** (`src == "grid"` ⇒ all angles 0; all angles 0 ⇒ L at the grid side). Doc 121 §D1 corrected: 26 of the 30 catalogue rows were already banked by run 163. |
| 169 | 2026-12-02 | n = 260 re-rendered and banked; certificate ledger re-tallied | Run 163's n = 260 refusal printed "C2: gain -2.733e-09 <= 1e-9": the number is the **side** margin C2 checks (mislabelled "gain"; the row's score difference is -1.69e-10), not a score floor. The catalogue side is 1.2927e-8 below ours; the 1+1e-9 render inflation overshoots by 2.733e-9. `scripts/bank_n260.py` parameterizes the inflation: 1e-10 breaks contact pair 70/71 (slack -5.7e-12), **2e-10** passes the exact gate with side margin 9.767e-9, min slack 6.3e-11, worth 6.057e-10. Score 22.208484418446 → 22.208484417841 (9 dp unchanged), beats 555, grid 445, D0 3.6e-15; channel 0/0. `import_house163.py`'s message now says "side margin"; the run-163/168 ledgers carry the corrected reason. `scripts/cert_tally.py` (D3): 30 of 231 frozen certificates stale (26 house + n = 179, 202, 260, 263), all imported-exact now; **union 232 of 555** (201 + 31, disjoint), **323 rest**, max n = 496. |
| 170 | 2026-12-02 | Import re-render, D3 tranche, n = 111/112 defect | Run 169's inflation lesson applied to the other imports: `render_tighten.py` re-renders the 29 witnessed imported exact rows at `1 + 2e-10`; **29/29** pass the exact SAT with side gains 8.600e-9…1.358e-8 (> 1e-9), score **+2.241e-8**, 22.208484417841 → 22.208484395432, D0 3.55e-15, channel 0/0. D3 tranche: `cert_tranche.py` declares 12 rows (lowest-n open beats + open c = 2), `frozen_opt.py --rows` certifies **12/12**; re-tally **243 issued / 213 valid / 30 stale / 31 imported = union 244 of 555**, **311 rest**, max n 534. D2: the staircase word (11²−10) gates exactly at 11.0 (a tie; its 1.8e-9 C2 margin is the render pad, not a beat) and the mixed insert (n = 110 + one square, c = 17) is refused by C1 at −3.6732e-2; no promotion, submission.csv/WHITEBOARD untouched by D2. Report 122. |
| 171 | 2026-12-02 | Physical shear-seam defect: coupled (x, y, θ) relaxation | `shear_seam.py` builds the tectonic word (two 5×10 plates + 11 diamonds at t = 1/2, n = 111; a 12th diamond gives n = 112) and the insert word (n = 110 + one square; the all-angle void scan gives half-side 0.327 at 2°) and runs two coupled dynamics: rigid-body impulses (unstable: 7.4e-2 → 1.56e-1 at 11.05) and position-based projection with global-max angle acceptance (monotone). Exact minimum gaps of the 10-dp renders (full pair scan, not the gate's first refusal): staircase **−5.620326e-3** at 10.997 (pair 20/21, a full axis row), insert **−1.108732e-1** at 10.996783398 (pair 66/110), tectonic n = 111 **−1.742315e-1** and n = 112 **−2.151798e-1** at 11.6 (adjacent diamonds). **0 rotations accepted** at the staircase jam (torque-free); the ribbon's 0.92 pitch needs ≥1.0 of seam. **None of the four probed states is collision-free** at L < 11 − 1e-8 (the gaps above), so the run did not enter its snap/repair step; this measures the four probes, not the existence question. No C1–C4 pass, no closure, submission.csv/WHITEBOARD untouched. Score 22.208484395 (555/445). Run 170's attempts labelled probes in doc 122. Report 123. |
| 172 | 2026-12-02 | Trust-region regularizer (Item 2) passes; Item 4 refuses | `scripts/regularize.py` now runs a joint (dx, dy, θ, dL) trust-region SLP over every pair with clearance < 5e-2 and every wall, with a movement penalty, a trust region that halves when the recomputed worst violation fails to fall, and a phase-1 target box / phase-2 growth split; HiGHS at 1e-10 feasibility (the 1e-7 default was the §12 stall), then a fixed-angle LP polish and exact Fraction worst-pair repair. `--accept` **PASS, exit 0, 57 s**: n = 127 kick +1.798431e-3, n = 132 +1.970409e-3, n = 269 +1.960082e-3, all tight boxes refused; criterion 1 corrected to L ≤ L0 + 1e-12 (the delivered n = 127 snap is −1.378e-10 after run 170's 2e-10 re-render; repair shaves 1.3e-15). Item 4: only n = 228's near-miss was persisted in `solver_state_163b.json`; at the world's side 15.596043 it certifies only at 15.626915 (+3.0872e-2), and it does not certify at 15.601289 or 15.604600 (120 exact steps); no C1–C4 pass, no promotion, submission.csv/WHITEBOARD untouched. Item 5 not run. Score 22.208484395 (555/445). Report 124. |
| 173 | 2026-12-02 | Bounded Item 4 (n = 127, 132) and the cleaned acceptance | `regularize.py`: Criterion 1 is strict (L ≤ L0) with the 2e-10 render allowance gated as a named `render_floor` sub-check (`--strict` disables it; n = 127 strict False/floor True at 1.3e-15, n = 132/269 strict True); phase-2 bisection (6 fixed-angle LP trials) on the side, cutting the planted kicks from 1.8–2.0e-3 to **2.566488e-4 / 5.708041e-4 / 6.125238e-4**; the SLP merit is the total violation and the near-miss is anchored in its own box first (`anchor`: n = 127 11.803136436 ok=False max 2.466e-3, n = 132 11.981040627 ok=False max 3.914e-3, n = 228 15.601289191 ok=False max 8.217e-3). `--accept` PASS, exit 0. `solver_test163b.py`: per-row checkpoints `solver_state_163b_<n>.json` and `--hard`; 180 s capped regeneration n = 127 (E 4.793e-5, side_best 11.803136476, need +2.343e-3, closed 76.77%) and n = 132 (E 2.960e-4, side_best 11.981040869, need +4.992e-3, closed 48.17%). Conversion at the world's side: n = 127 certifies only at 11.811907453 (+1.111372e-2), n = 132 at 12.002248398 (+2.620001e-2), both above the delivered sides 11.8007937288 / 11.9760483858 — C1 fails at the target, C2/C3 fail; no promotion, submission.csv/WHITEBOARD untouched, Item 5 not run. Score 22.208484395 (555/445). Report 125. |
| 174 | 2026-12-02 | Jam-escape stop-gate refused; discrete template LP scan refused | `jam_escape_gate.py`: 12 deterministic collective trials on the n = 127 near-miss (181 pairs; top gaps −1.191e-3..−1.071e-3) — six cluster rotations ±0.02/0.05/0.10 rad, two cluster shifts, two selective reliefs (±0.03 rad on the ten deepest pairs) — each followed by the no-growth anchor SLP at the delivered side 11.8007937288, 25 iterations, exact snap/gate if v ≤ 1e-9. Best residual **5.788e-3** (cluster10 shift), rotations 4.1e-2..4.4e-1; **no trial legalized, 9.9 s of the 90 s cap**, so no SAT/C1–C4 entered. With run 173's anchor failure the **Item 4 near-miss repair channel (n = 127/132/228) is closed as a documented negative**. `discrete_scan.py`: **1,140 fixed-angle LP trials** (190 on each of n = 111, 112, 134, 135, 159, 160) at L = K − 1e-8 from a loose (K + 0.01) delivered state; templates axis / strip w=1..3 / diagonal w=1..3 / two-zone cuts K//3, K//2, 2K//3; rational spinors t ∈ {1/8,1/6,1/5,1/4,1/3,3/8,1/2} (θ = 2 atan t); 3 seam shifts each; HiGHS 1e-10. **1,134 LP-infeasible; six feasible (the axis trial of each row) with exact-gate overlap +1.00e-8, refused; 0 candidates; no C1–C4, no promotion.** Score 22.208484395 (555/445), submission.csv/WHITEBOARD untouched, Item 5 not run. Report 126. |
| 175 | 2026-12-02 | From-scratch exact parametric tilings: 6.49M constructions, zero beats | `scripts/parametric_tiling.py` builds axis blocks + tilted strips/ribbons at primitive rational spinors (p<q≤30, c=(q²−p²)/d, s=2pq/d, d=p²+q²) with integer-exact bounding boxes and zero overlap by construction; exact `qsqrt2` gate on every emitted layout. `--selftest` **8/8**: A/C/D/E/O exact, duplicate refused, delivered n=5 (2.707106782<3) and n=10 (3.707106783<4) gated. Sweep: **12,326,500** main constructions (A/C/D/E/G/H/I/O) + **389,655** staggered F, across **509** band rows (r=K²−n ∈5..26, n≤1000): **0 grid beats (L<K−1e-9), 0 delivered-side beats**; the closest is a tie at K (n=5,10,11,17,26,37,50; I ties K=7..9 at n=37/50/65); six rows (n=42,56,57,72,73,74) reach L=K and beat the delivered side only by its 1.8e-9 render pad, not promoted; for K=11..14 the best is K+2.76e-2..+2.58e-2, for K=22..31 K+0.5166571 (O corner diamond), K=32 K+3.117748. No C1–C4 entered, no promotion; score 22.208484395 (555/445), submission.csv/WHITEBOARD untouched, Item 5 not run. Report 127. |
| 176 | 2026-12-03 | The exact system definition (doc 128) and the SVG showcase | `scripts/synthesis_census.py` re-decides the delivered table exactly (D0 `max |L − extent| = 3.56e-31`) and records the regime taxonomy: **Proved Grid Lock** `r ≤ 4`, **149** rows (1 beat `n = 5`, 148 ties, 0 class-unstable); **Open Frontier Band** `r = 5..26`, **509** rows (212 beats, 297 ties, 4 catalogue-proved `n = 44, 59, 76, 95` → **293 open**, 105 class-unstable); **Saturated Multi-Class Band** `r ≥ 27`, **342** rows (**342 beats**, 0 ties, 269 class-unstable). Score decomposes `2.556334846 + 12.858207539 + 6.793942010 = 22.208484395`; beat rate `0/120` at `r ≤ 3`, `1/29` at `r = 4`, monotone `1/28 … 19/19` over the band, `100 %` from `r = 27`; frontier `j*(K) = K² − m*` runs 4 (K=3) → 26 (K=32). 156 proved-optimal rows = 152 locked ties + 4 below-grid (5, 11, 17, 19). Laws re-decided: 445/445 ties single-class axis with **0** tilted cells; 555/555 beats carry a tilted class (min `c = 2`; 157 carry a 45° class); class count tolerance-stable on 626 of the 1,000 rows, all 374 unstable rows beats. `scripts/render_best_solves.py` writes seven showcase SVGs (n = 5, 10, 39, 118, 127, 272, 730) plus the grid-vs-multi-class comparison and `workspace/visuals/index.json`: Decimal geometry with `tilt_audit.trig_of` (1e-45), the four-axis SAT contact test in Decimal, `--selftest` 4/4, drawn bbox == table L to 1e-9 on all seven. Doc 128 is the canonical milestone checkpoint. No promotion; `submission.csv` and root `WHITEBOARD.md` untouched; guards green (`sqscore` 22.208484395 / 555 / 445, `record_guard` 135 docs / 561 totals, `cert_tally` 244/555, `glm_wheels --audit` 708 functions / 0 offenders). |
| 177 | 2026-12-03 | Regime guard R5; exact composite tiling over the 293 open ties | `record_guard` gains **R5**: doc 128's twelve checkpoint entries (score, 555 beats / 445 ties, 149/509/342 regimes with 1/212/342 beats, 152 locked + 293 open ties, 244 certificates) are re-derived from `submission.csv` + `table.json` + the catalogue + `cert_tally.tally()` (refactored out of `main()`, output unchanged) in `Decimal`, and compared with `synthesis_census.EXPECTED`; the census asserts the fast path equals the full trigonometric census (beats, ties, 9-dp score). Negative control: planting 294 open / 554 beats returns exactly those two drifts. **Scan:** `scripts/composite_scan.py` decides **1,306,998** constructions in **5.3 s** with no solver and no relaxation, pruned by the **defect-budget theorem** (`Σe_i ≤ L² − N`, so a beat needs `Σe_i < r`: a `k×k` copy needs `k²e₀ < r(N)`, a four-component join `Σe_i < r`; the four smallest defects sum to `14.963426676`, so 213 of the 293 open ties are excluded by theorem and the other 80 reduce to the nine rows with `e < 6`). (a) 224 replications — four beat their own ceiling (best `n₀ = 241, k = 2 → N = 964`, `L = 31.974234194 < 32`), but all four sit `0.4387`–`0.4636` above the delivered side there; (b) 20,800 four-quadrant leaves, none beating its ceiling (best `K + 0.242641`); (c) 1,285,974 border tilings (5,172 single + 1,280,802 mixed), 4,370 beating their ceiling (best `n = 677`, `26.520815282` vs `K = 27`, the delivered construction re-derived). **0 of the 293 open ties beaten, at any side, by any margin**; the closest approach anywhere is `1.5e-8` of side at `n = 332`, worth `8.2e-10` (under the 1e-9 floor) at a row that is not an open tie. C1–C4 not entered (no candidate); the gate path is control-tested (2×2 of `n = 118`, 472 cells, side 22.000000004, exact gate ok, 0 violations). No promotion; `submission.csv` and root `WHITEBOARD.md` untouched; guards green (`sqscore` 22.208484395 / 555 / 445, `record_guard` R1–R5 clean, `cert_tally` 244/555, `glm_wheels --audit` 708 functions / 0 offenders, `composite_scan --selftest` 4/4). Report 129. |
| 178 | 2026-12-03 | Exact `Q(√2)` generalisation of the n = 5 diamond frame; bottom-up wrap test on the five largest-r open ties | `scripts/diamond_wrap.py`. **Part 1:** the delivered `n = 5` row is the `(m, p) = (1, 1)` member of `n = m² + 4p²`, `L = 2p + m/√2` — an `m × m` grain of unit squares at 45° (bbox exactly `m√2`) between four `p × p` upright pockets, with the pocket's inner corner on the diamond's boundary for every `(m, p)` (`|dx| + |dy| = L − 2p = m/√2`), i.e. four exact point contacts and no rounding; the delivered side is `2 + √2/2` plus its 1.261e-9 render pad (control 1), and control 2 gates `(2,5)` at exactly `10 + √2` (104 cells, 302 contacts). All **371** `(m, p)` with `n ≤ 1000` (`m = 1..31`, `p = 1..15`) enumerated in integers and `Q(√2)`: **230 feasible** (`m ≤ 2√2 p`; `m√2 ≤ L < K ≤ 32` caps `m` at 22, so the brief's range is the arithmetic range), **53 gated exactly** (45 by `qsqrt2.gate` in full, the rest by the same exact predicate over a conservative pair list — control 10 requires the two to agree, checked to `n = 580`; control 3 verifies 140 inner corners at slack exactly 0; control 4 refuses `m > 2√2p`), **15 ceiling beats, all at `m = 1`** (`n = 4p² + 1`, the Block45 law; the table is better by `0.031576686` at 17, `0.108487170` at 37, `0.171572873` at 65…577, `0.186291497` at 677/785/901, and only `n = 5` is better by the render pad). **64 of the 293 open ties are rows of the family and 0 are beaten**: margins `L − K` run `√2 − 1 = 0.414214` (n = 20, `L = 4 + √2` vs `K = 5`, slack `8√2 − 2 = 9.313708` against `r = 5`) to `6.727922`, median `4.071068`. The pruning is exact: a hit needs `K(N) > L` (K non-decreasing), so `L − K(N) ≥ 0` rules out every tie at once, and removal closure has a non-empty window only where `floor(L)² ≤ N` — only `m = 1`, whose window is the member itself. **Part 2:** the five largest-deficit open ties (`999/25, 937/24, 1000/24, 877/23, 938/23`; `n = 998` is a delivered beat at `31.986238620`, not an open tie, and no open tie has `r = 26`) seeded at `L = K − 0.005` with a central 4 × 4 diamond grain plus free upright squares (jittered lattice, diamond-overlapping cells removed, outermost corner cells dropped; no strip template, no declared contact) and relaxed with coupled `(x, y, θ)` dynamics (min-translation separation projection, per-square 5-point `θ` fan on the grain + 40 most-penetrating squares, `2e-4` escapes, 200-pass cold stage): 10 relaxations in 23.5 s stall at **1.097e-3 … 2.485e-3** penetration, identical at 300 and 800 iterations (a local minimum, not an unfinished run), pose inside the box (needed side exactly `K − 0.005`), 16–18 tilted squares left; **0 candidates below 1e-6**, so `regularize.py` was not entered and C1–C4 not reached. The C1 route is control-tested end to end: the delivered `n = 5` pose kicked `1e-7` (penetration 1.04e-7) is repaired to `9.59e-14`, snapped to rational spinors, gated `ok` with 0 violations and certified `field: "Q"` (control 9). No promotion; `submission.csv` and root `WHITEBOARD.md` untouched; score 22.208484395 (555 beats, 445 ties, 244 certificates); guards green (`sqscore` 22.208484395 / 555 / 445, `record_guard` R1–R5 clean, `cert_tally` 244/555, `glm_wheels --audit` 708 functions / 0 offenders, `diamond_wrap --selftest` 10/10). Run 178 report: 130, with the study summary. |
| 179 | 2026-12-03 | Staircase cavity + flexing core: the per-square defect budget is refuted; a capacity lemma closes the motif | `scripts/cavity_grain.py`. **The audit:** the per-square defect budget `Σ((|c|+|s|)²−1) ≤ L²−n` is **false** — **551 of the 555** delivered beats violate it (worst `n = 636`: defect **324.000** against slack **25.926**, 324 squares at 45°; `n = 730`: 289.000 vs 27.395; `n = 272`: 57.286 vs 15.828; `n = 39`: 14.749 vs 7.386). The integral fails on the chord, which tapers to the vertices (`∫ chord dy = 1`, not `w²`), so overlapping bboxes — which the best solves exploit — are exactly what it forbids. The exact **component** form (`bbox-disjoint` components, `Σ(L_i²−n_i) ≤ L²−N`) is run 177's and stands; `composite_scan`'s docstring now states the hypothesis. Bound (i) `#tilted ≥ n−(K−1)L` survives with **0** violations in 555. **The capacity lemma:** with the shell the `(K−1)²` lattice at spacing `s = (L−1)/(K−2) ≈ 1.03` and a `w`-deep seam, `core(w) = (2K−1−r)+(K−2)w` while the cavity holds `capacity(w) = ⌊(L−1)/w_min⌋·⌊((w+1)s−1)/w_min⌋` with `w_min = 343/265 = 1.294340` (21.2°); `capacity < core` at every `w` (slope `L s/w_min² = 13.76…19.71` vs `K−2 = 20…30`), and it is angle-sharp (`s` is beaten only below ~1.9°). **40 of 40** open ties with `r ≥ 18` refused at depths 0–4, closest gap `−25`; `n = 1000` core `39+30w` vs capacity `0,0,23,46,69`. **Dynamics:** 13 builds (`n = 1000` at `δ = 0.02/0.05/0.25` + S spine, `999/937/877/938`, four smallest-`K` rows) stall at **0.2689…0.4369** penetration in **14.1 s**, the pose exactly filling the box (`side−K = −δ`), **0** below 1e-6, so `regularize.py`/C1–C4 were not entered. `--selftest` **9/9** (1.1 s); total **16.2 s**. No promotion; `submission.csv` and root `WHITEBOARD.md` untouched; score 22.208484395 (555/445), guards green (`sqscore` 22.208484395/555/445, `record_guard` R1–R5, `cert_tally` 244/555, `glm_wheels --audit` 708 functions/0 offenders). Run 179 report: 131. |
| 180 | 2026-12-03 | The 353 tie rows decoded and probed: 60 are provably closed, 293 are the frontier, 0 candidates | The brief's list (12–13, 20–22, … 937–958, 999–1000) is exactly **every non-beat row with `r ≥ 3`** (the 92 excluded non-beats are `r ≤ 2`). Composition: **56** rows at `r ≤ 4` (grid lock, **proved impossible**; 28 at r = 3, 28 at r = 4), **4** catalogue-proved (44, 59, 76, 95), **293** open. Ledger sweep over every `workspace/push/*.json|*.jsonl` record with an `n` in the list and a side below `K(n)`: **0 legal** (residual < 1e-6) — the 174 hits are run 179's own illegal cavity seeds (n = 1000 at 31.95, 0.329 penetration). `interleaved_boundary.py` widened from its 9 × 9 substrate default to 22 × 22 and aimed at the cheapest ties: `n = 466` legal at **23.0** against `K = 22`, `n = 510` at **26.0** against 23 (butted sums, no compression), and `n ≥ 605` **unbuildable** (block capped at 10 × 10 = 100 cells over ≤ 484 substrate, so `n ≤ 584`). Neighbouring beats are nearly all tilted (`n = 998`: 997 of 998 tilted, 0.013761 below 32), so the mechanism is a rotated grain with a boundary compensation, not an insert; bound (i) at `L = K − ε` asks only `K − r` tilted (4 at 466/510, 7 at 999, 8 at 1000) and gives no attack surface. **Verdict: move on** — the set needs a large-n interleaved constructor (substrate ≥ 20 × 20, grains 100+ cells), not another sweep; the productive channel remains tighter exact poses at the 555 beaten rows. No promotion; `submission.csv` and root `WHITEBOARD.md` untouched; score 22.208484395 (555/445), guards green. Run 180 report: 131 §10. |
