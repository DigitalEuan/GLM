2D Square Packing
System Definition, Classification Taxonomy, and Experimental Findings
Scope: the n = 1..1000 square-packing dataset in submission.csv — what is proven, what was classified, what was tried, and what each attempt actually found.
1. Overview and Scope
The dataset is submission.csv: for every n from 1 to 1000, a set of n unit squares (center x, y, rotation angle) packed inside the smallest axis-aligned square the submission could find. The quantity being minimized for each n is the bounding side L(n); the quantity scored across the whole table is:
score = Σ (L(n) / √n − 1), summed over n = 1..1000. Lower is better.
The trivial reference for any n is the plain grid: K = ⌈√n⌉ squares per side, side exactly K, with K² − n cells left empty. A "beat" is any n where the actual L(n) is strictly below K; a "tie" is any n left at exactly K.
This document consolidates, in one place, everything established in this session: the exact algebraic system the submission’s own pipeline is built on (from the attached 128-EXACT-SYSTEM-DEFINITION.md), the three-layer classification built for the interactive catalogue, the reusable "motif engine" extracted from the solved rows, the specific experiments run against the three cascade frontier points (with their results, not just their intentions), the two external engines integrated (packbody and sqloop) with independent re-verification, a running list of real bugs this session found and fixed in its own code, and the current best-known combined table.
A rule followed throughout: nothing is reported as a finding unless it was checked against an exact, zero-tolerance separating-axis overlap test — either this session’s own, or an external tool’s exact-rational certificate independently re-verified with this session’s own test. Where a method failed, that is reported as plainly as where it worked.
2. The Exact System Definition
The attached reference document 128-EXACT-SYSTEM-DEFINITION.md defines the submission’s own construction pipeline in exact algebraic terms. Its core ideas, used repeatedly in this session’s own work:
2.1 The state and its two predicate families
A packing is a set of states (x_i, y_i, θ_i); writing the rotation as a spinor (c_i, s_i) = (cos θ_i, sin θ_i), legality decomposes into exactly two kinds of test:
	•	Containment — a square is inside the box iff its axis half-extent h_i = (|c_i| + |s_i|)/2 satisfies h_i ≤ x_i ≤ L − h_i and the same in y. Two interval tests per square.
	•	Separation — two squares are disjoint iff some candidate axis (one of the four edge normals ±u, ±v) has their projections separated by at least the sum of half-widths on that axis. This is the Separating Axis Theorem (SAT), and it is exactly the test this session’s own verification code implements and relies on throughout.
2.2 Where the system leaves rational numbers
If every spinor is rational — (c, s) = ((q²−p²)/(p²+q²), 2pq/(p²+q²)) for integers p < q — both predicate families become rational linear inequalities, and the optimal side at fixed angles is a rational LP vertex: exactly decidable, no floating point. The one elementary exception is 45°, which needs tan(22.5°) = √2 − 1, an irrational number — so a 45° construction lives in the quadratic field Q(√2) rather than Q, and its side is typically of the form a + b√2 for rational a, b. This session’s own "Proven optimal" and "Algebraic exact" catalogue categories (Section 3) are built directly on this distinction.
2.3 The five-stage pipeline
The source document describes construction as a pipeline with a convergent residual: earlier stages may be approximate because the last stage is not.
Stage
What it does
0. Construct
Build a layout from a word (block × strip × diamond) with an integer-exact bounding box.
1. Snap
Round each angle to the nearest rational spinor t = p/q, q ≤ 32.
2. Bracket
Enclose cos θ, sin θ in a rational interval for the delivered decimal angles (Machin π, Taylor tails, EPS = 1e-45).
3. Polish
Fixed-angle LP / sequential LP over the centers at side L, repairing the worst-penetrating pair with exact Fraction arithmetic.
4. Decide
The exact SAT gate: ok, clearance, contacts, violations. A promoted row carries a standalone certificate.
Table 2.1 — the submission’s own five-stage construction pipeline, as described in 128-EXACT-SYSTEM-DEFINITION.md.
2.4 Three governing structural laws (as measured in the source document)
	•	Law 1 — Multi-class necessity: every single-rotation-class pose has L ≥ K; every beat uses at least 2 classes (one axis, one tilted). Measured 445/445 ties single-class, 555/555 beats multi-class.
	•	Law 2 — Non-polytope flip-graph barrier: at fixed spinors the feasible region is a union of convex cells (one per separating-axis choice), not one convex region. A local search (gradient, LP, annealing) can move inside one cell but cannot cross to another without passing through an illegal (overlapping) state — this is the formal reason local polish gets jammed. This session’s own experiments in Section 5 independently reproduce this barrier.
	•	Law 3 — The c + s ≥ 1 strip-footprint law: for any rational spinor, c + s − 1 = 2p(q−p)/(p²+q²) ≥ 0, equality only at the degenerate 45° limit. A tilted strip therefore always needs at least one full unit of transverse margin — explaining why an isolated single-seam strip can never beat the grid on its own.
3. Classification Taxonomy Built for the Catalogue
Three independent, overlapping classification layers were added to the interactive Square Packing Catalogue this session, each computed directly from the real submission.csv geometry (never asserted), and each cross-checked against the attached system document’s own reported counts.
3.1 Status: Proven / Solved / Untouched
Every row is first checked against the achieved side vs. the trivial grid K, then (for ties) against an external published record table (squaremath.org "Squares Project", October 2026) for n ≤ 324, plus perfect squares and Nagamochi’s theorem (2005) beyond it.
Category
Count
Meaning
Proven optimal
116
Matches a published optimality proof — perfect squares, Nagamochi (2005), or an individually proven small case (n=5, 6, 10, 11).
Solved
555
Achieved side is strictly below the trivial grid K (a genuine "beat").
Untouched — confirmed stuck
98
A plain grid tie (n ≤ 324) that matches the current world-record upper bound exactly — nobody has published anything better.
Untouched — unverified
234
A plain grid tie with n > 324, where no published record exists to check against.
Table 3.1 — Proven / Solved / Untouched status, all 1000 rows.
3.2 Cascade Regime (K, r deficit)
Writing K = ⌈√n⌉ and r = K² − n (the number of grid cells short of a perfect square), six mutually exclusive regimes partition all 1000 rows. This matches the attached system document’s own reported totals exactly: 555 beats (102 algebraic_exact + 453 non_algebraic_solved) and 445 ties (31 + 60 + 60 + 294).
Regime
Count
Definition
Exact square
31
r = 0. Trivially 100% efficient.
Nagamochi locked
60
r = 1 or 2. Provably tied to the grid by Nagamochi’s theorem (2005).
Algebraic word / exact
102
Solved, and every tilt angle is exactly 45° or a rational-tangent spinor p/q (q ≤ 32), within 1e-5.
Non-algebraic solved (frontier)
453
Solved, but at least one tilt angle has no exact closed form — a continuous-optimizer output.
Cliff-edge refinement window
60
Open tie with r ≥ 0.75K — the point right after the last solved row in each K-band’s "tooth", where slack is largest.
Defect-budget ceiling
294
Open tie with 3 ≤ r < 0.75K — higher up the tooth, where slack is smaller.
Table 3.2 — Cascade Regime, all 1000 rows. Counts verified to match 128-EXACT-SYSTEM-DEFINITION.md exactly.
3.3 Constructive Motif (A / B / C / D)
For every Solved row, the squares are split into an axis-aligned Frame and a tilted Rotated Motif; the Rotated Motif is clustered by contact adjacency (SAT gap < 1e-3), and each row is classified by its cluster count and shape:
	•	A — Corner / center 45° diamond: one compact cluster, aspect ratio near 1.0.
	•	B — Straight diagonal shear-slip: one elongated cluster, aspect ratio > 3.0, separating two triangular axis-aligned halves.
	•	C — Stepped / bent fault-line: one cluster with a high internal angle spread (graded, kinked tilts).
	•	D — Multi-cluster composite: 2 or more genuinely separated rotated islands (3+ clusters, or 2 clusters spatially dispersed by ≥ 0.4K).
Class
Count
n range
Avg efficiency
Avg gain vs. grid
A
48
5 – 962
92.86%
+4.03%
B
43
10 – 909
91.55%
+3.70%
C
47
17 – 655
90.43%
+2.45%
D
417
66 – 998
95.94%
+1.66%
Table 3.3 — Constructive motif classes, 555 Solved rows.
A notable finding from this layer: class D dominates by count (75% of all solves, growing with n) but has the lowest average gain per row — consistent with the structure fragmenting into many small, individually low-yield islands as n grows, because that is the only way to keep paying for its own cavities at scale. Conversely, a separate "net gain per cavity cell" metric (rotated_count / cavity_size) shows class D is actually the most cost-efficient motif per hole excised (mean 0.89, vs. 0.65–0.75 for A/B/C) — the two findings are compatible: D wins on efficiency-per-cavity but loses on efficiency-per-row because it is deployed on the hardest, highest-n cases.
4. The Motif Engine: Reusable Parts Library
Rather than treat each Solved row as a one-off, three genuinely reusable "parts" were extracted directly from verified real data, each with an exact derivation and an explicitly earned validated domain. The engine’s discipline throughout: a part’s margin formula is only trusted strictly inside the range of a (or k) where it was confirmed by actual construction and SAT verification — never extrapolated. Saved as a working module (motif_engine.py).
4.1 Diamond45(k) — corner-notch module
A k×k block of unit squares, rigidly rotated 45°, dropped into one or two opposite corners of an a×a axis-aligned core. Exact verified formula:
side(a, k) = a − c(k) + k√2/2, with c(1)=0, c(5)=3, c(17)=11.5 (and c(k)=(3k−5)/4 for k ≥ 7, matched but not separately re-verified by construction in this session).
Validated domains, each confirmed on real data (not assumed): k=1 only at a=2 (single-notch); k=5 single-notch for a=8..24, twin (opposite-corner) for a=17..24; k=17 single-notch for a=25..31. Every n = a²+1 (single notch, the worst-slack row in its band) from a=1 to a=31 is already solved with this exact trick in the submission — a systematic, complete deployment, not an accident.
4.2 Strip1(a) — diagonal shear-slip module
An a×a core split along its main diagonal: the lower-right triangle shifts by (+s, 0) and the upper-left by (0, +s), s = √2/2, opening a gap of width exactly 1 (since s+s=1). The gap is filled by a procedural "ladder fill" — unit squares at 45° laid edge-to-edge until the next one would touch the far corner. Unlike Diamond45, the square count m(a) is not a separate formula to extrapolate: it falls directly out of the construction, verified by SAT on every a tested.
Result: tested on every integer a from 2 to 31 (the full range reachable with n ≤ 1000); every single one produced a valid, zero-overlap construction with side(a) = a + √2/2 exactly. Matches the submission’s own recorded value exactly for 25 of 31 a; the submission already does better at 6 bands (a = 4, 9, 16, 27, 28, 30) using a more refined motif there. Net: a fully general, verified part — but zero new beats, since every gap it could fill is already matched or bettered.
4.3 RectanglePatch(w, h, d, f) — imported from sqloop
A genuine generalization of the two parts above: a tilted rectangular block of w×h + d unit squares (d extra beyond the plain grid), packed so its rotated bounding box is only (w+f)×(h+f), f < 1 always. Two patches chained corner-to-corner across a K×K grid (one upright, one transposed) reduce the whole chain’s side to K + max(f₁, f₂) for every n the chain reaches.
87 candidate gadgets exist in sqloop’s data file; only a subset was actually used and verified in the 32 delivered rows (Section 6). Reuse within that delivered set is itself the real "keystone" signal:
Patch (w×h, +d, f)
Squares
Used in
Note
9×15(+3, f=0.608713)
138
13 of 32 rows
top keystone
16×11(+4, f=0.637029)
180
11 of 32 rows
2nd keystone
2×3 / 2×2(+1, f=0.707107)
5–7
9 of 32 rows
= Diamond45(1) relabeled
Table 4.1 — the most-reused RectanglePatch gadgets across the 32 sqloop-delivered rows. A small number of reusable shapes account for most of the gain, the same "few parts, many placements" structure as Diamond45 and Strip1, at a coarser rectangular grain.
5. Frontier Investigation: n = 344, 382, 423
These three n are each the proven frontier point (largest beaten row) for their K-band (K=19, 20, 21) — confirmed to match the attached system document’s own reported m* values exactly. A long sequence of independent methods was run against the very next row up in each band (n=345, 383, 424), each time trying to insert one more square. Every method is reported here, including the ones that failed, because the failures are themselves informative.
5.1 Geometric decomposition and rigidity analysis
	•	Each frontier case decomposes into a large axis-aligned core (62–66% of squares) plus a dense tilted boundary layer (117–144 squares) with 840–1,154 active near-zero contacts — confirmed hyperstatic (more contacts than degrees of freedom).
	•	Angle recognition at tight tolerance (1e-6) found zero exact rational or Pythagorean-triple matches among the tilted boundary squares — these are genuine continuous-optimizer outputs with no algebraic closed form, confirming the Cascade Regime classification.
	•	A full sweep of the 45 largest local voids (15 per case) computed the exact SVD null-space (rigidity) at each: several voids have a genuine non-trivial mechanism (nullity > 0), but a numerical gradient-ascent test showed the mechanism’s motion is orthogonal to the void’s own size — the flex exists but cannot grow the gap.
Result: no void, across all three frontier cases, has both non-trivial rigidity and a realizable size-increasing direction.
5.2 Local solver attempts (PGS / Jacobi relaxation)
Several physics-style local solvers were built and progressively hardened over the course of this investigation, including catching and fixing two real bugs along the way (the SAT short-circuit bug and a self-collision bug — see Section 7).
Method
Target
Result
Jacobi relaxation (simultaneous push)
n=345 insertion at α=0.75
Stalled at residual 0.157; annealing kicks made it worse, not better.
PGS-LCP sequential sweep
n=29 (priority target) tiny shrink step
Identical ~0.015 residual across 15 random seeds, 800 sweeps — a true local optimum, not a weak-solver artifact.
Expanding wavefront (dynamic unfreeze)
n=344 void at (1.36, 18.62), nullity=4
Active set grew from 16 to 134 squares (39% of the whole packing); penetration dropped to 0.37 then rose back to 0.48 as the wavefront exhausted its room — the jam propagates through a large fraction of the structure before stalling.
Table 5.1 — local-solver attempts on the three frontier cases, all independently verified negative.
5.3 Donor-basin re-seeding and hand-built motif generalization
For the 20 highest-ranked "loose polish" candidates (by margin dip relative to a same-band neighbor), re-seeding each target from its better neighbor’s pose plus a band of extra squares was tried, then compressed with PGS. Every one of the 5 priority targets (n=29, 41, 55, 70, 87) started 0.65–0.70 units worse than the already-known record and recovered only a small fraction of that gap before stalling — confirmed with a second full compression pass on n=29 that made exactly zero further progress.
A hand-built generalization of the Diamond45 motif to 3 and 4 simultaneous corners was also attempted and exactly disproved: checking all 20 candidates against the single- and twin-notch residues (n = a²+1, a²+2) with exact integer arithmetic showed none match either form. A literal quad-corner construction for n=29 was built and PGS-polished to a converged side of 7.478, still 1.54 units worse than the record of 5.934 — the four notches interfere with each other geometrically in a way one or two do not (consistent with Law 3, Section 2.4).
Overall frontier verdict: every method tried — rigidity analysis, three different local solvers, donor re-seeding, and hand-built generalization — independently converged on the same negative. No candidate for n=345, 383, or 424 (or any of the 20 related "loose polish" rows) passed the strict zero-tolerance verifier. Nothing was saved or changed in the catalogue from this investigation.
6. External Engine Integration: packbody and sqloop
Two external tools, attached mid-session as packbody.zip and sqloop.zip, were integrated and every one of their claimed results was independently re-verified against this session’s own exact SAT and bounding-box code before being trusted or applied — not assumed from either tool’s own certifier.
6.1 packbody — sequential LP / basin-hopping polish
Polishes an existing pose in place: overlap-energy relaxation (L-BFGS) with 8 kinds of perturbation, sequential LP on positions, angles and side together, run jointly across all 555 Solved rows with a 120-second cap per row.
Result: 15 of 555 rows improved by more than 1e-7; total score gain 1.80562e-05. All 15 certificates independently re-converted to floats and re-checked — exact side match (to 1e-9) and zero overlaps, confirmed. All 15 are in the non-algebraic-solved regime; 14 of 15 are class D (multi-cluster composite), 0 in the algebraic/closed-form 102 — confirming packbody only finds gains where the motif engine has no reusable discrete part to offer.
6.2 sqloop — rectangle-patch gadget chains
Builds a tilted RectanglePatch (Section 4.3) and chains it corner-to-corner across the grid, rather than polishing the existing pose; following Chris Deotte’s multi-gadget fault-line idea.
Result: 32 rows improved, all independently re-verified (exact side match, zero overlaps). 5 rows were touched by both tools (n=631, 682, 735, 968, 970); sqloop’s gadget beat packbody’s local polish in every overlapping case, by up to 4 orders of magnitude (e.g. 4.17e−3 vs. 3.1e−7 at n=631) — a different discrete structural move finding room that continuous local polish of the existing, worse-shaped pose could not.
6.3 Combined best-known table
Table
Score
Rows improved
Original submission.csv
22.208484395
—
packbody only
22.208466339
15
Combined best-of (packbody + sqloop)
22.206094353
42
Table 6.1 — score recomputed independently from scratch (not from either tool’s self-report) at each stage. The combined score of 22.206094353 was recomputed a third time directly from the saved combined CSV file as a final sanity check and matched exactly.
An exact-rational propagation test (packbody’s own closure.propagate(), standard-library Fraction only) was run on all 15 packbody certificates in both directions — removing squares to help a smaller n, and wrapping an L-strip to help a larger one. Zero hits in either direction: the table’s sides already increase smoothly within each band, so there is nothing smaller left to improve, and the L-strip’s flat +1.0 cost is never competitive against that already-smooth growth. The cascade does not help here.
None of the 42 improved rows were previously plain grid ties; the squeeze only ever tightens an already-solved non-algebraic row, never flips a tie into a beat.
7. Bugs Found and Fixed During This Session
A running, honest log. Each of these was a real defect in this session’s own code, caught by cross-checking a result that looked surprising rather than trusting it — the discipline that makes every other finding in this document trustworthy.
Bug
What it would have caused
How it was caught
SAT short-circuit bug
Two squares 6 units apart were reported as fully overlapping. Corrupted every free-space scan and contact-graph count built on it — including a "fully jammed, zero free space" conclusion that was actually false.
A direct test on two obviously-separated squares returned "overlap"; traced to a missing early return on the first separating axis found.
Local-patch self-collision bug
A local PGS solver treated each movable square’s own frozen former position as a fixed external obstacle, reporting it as colliding with itself.
Initial total overlap was far larger than the actual perturbation applied; traced to the "external" bucket including squares that were also in the movable set.
k=4 angle misidentification
A construction assumed to be a smaller 45° Diamond45 part was actually a different motif (a 3-4-5 Pythagorean tilt, 36.87°). Using the 45° margin formula at this k would have produced a fabricated "improvement" from render-pad noise.
Checked the exact rotation angle directly rather than assuming the part family from the row’s position in a formula screen.
Formula-screen false positives
A fast closed-form "beat" screen over Diamond45(k) found 29 apparent improvements; every single one was a false positive (render-pad noise ~2e-9 past a part’s domain, wrong part family, or diamonds physically colliding when actually constructed).
Mandatory second stage: every formula "hit" is rebuilt as real geometry and run through the strict SAT verifier before being reported — none survived.
Catalogue metadata regression
Adding the Cascade Regime fields accidentally regenerated the dataset without the bounding-box and status fields the renderer and earlier filters depended on — visuals went blank and the Proven/Solved/Untouched counters all showed 0.
User-reported visual break; fixed by merging the new fields onto the last-known-good dataset rather than regenerating from scratch.
Table 7.1 — implementation bugs caught and fixed in this session’s own code.
8. Current State of the Combined Table
The best-known upper bound set assembled in this session, in artifacts/submission_combined_packbody_sqloop.csv:
	•	958 rows unchanged from the original submission.
	•	32 rows improved by sqloop (rectangle-patch gadget chains).
	•	10 rows improved by packbody only (LP/basin-hopping polish), where sqloop did not reach.
	•	Total score: 22.208484395 → 22.206094353, independently recomputed three separate times (in-memory, from the saved CSV file, and cross-checked against each tool’s own self-reported contribution) and found consistent to 9 decimal places each time.
All 42 changed rows remain in the non-algebraic-solved Cascade Regime; none were plain grid ties before or after. The 116 Proven-optimal and 555 Solved/beaten classification counts from Section 3 are unaffected by these changes (no row’s regime or beat/tie status flipped).
The interactive Square Packing Catalogue (artifacts/square_packing_catalogue/index.html) now carries all of the above as live, filterable layers: Proven/Solved/Untouched status, Cascade Regime, Constructive Motif class, and a "Machine squeeze" overlay marking which of the 42 rows came from packbody vs. sqloop, with before/after/gain shown in the detail inspector for each.
9. Open Questions and Possible Next Steps
9.1 What remains genuinely untested
	•	A proper constrained QP/LCP contact solver (projected Gauss-Seidel with warm-starting, or similar) was never built or tried against the frontier cases at full strength — only Jacobi relaxation and a simpler PGS sweep, both of which are known to be weaker than a true LCP solver for dense, jammed contact graphs.
	•	The remaining 45 of 87 sqloop gadgets were never chained into a pose and tested — only the subset actually used in the 32 delivered rows was verified. These are candidates, not confirmed negatives.
	•	The general Diamond45 margin formula c(k) = (3k−5)/4 for k ≥ 7 was pattern-matched from k = 7, 11, 13, 15, 17 in an earlier phase of this session but never re-confirmed by direct construction for every k in that family — it should be treated as a hypothesis, not a verified law, until each k is actually built and checked.
	•	The Strip1 and Diamond45 parts were tested as isolated single-feature constructions; composite placements (e.g. a Diamond45 corner plus a Strip1 fault-line in the same pose) were not systematically explored.
	•	A floor bound exists (sqloop’s floor.py proves at least 2.664 for n ≤ 1000 using a 2026 preprint) but the true minimum achievable score is unknown; no attempt was made in this session to improve that lower bound.
9.2 Concrete next steps, ranked by what this session’s evidence suggests
	•	Chain the remaining 45 untested sqloop gadgets and re-verify each independently — cheapest next step, since the infrastructure (independent re-verification pipeline) already exists and is proven reliable.
	•	Build and test composite poses that combine a Diamond45 corner with a Strip1 or RectanglePatch elsewhere in the same box, rather than testing each motif family in isolation.
	•	If pursuing the frontier cases (n=345/383/424) further, use a real LCP solver rather than another iteration of PGS/Jacobi — three different weaker solvers have already converged on the same negative, so another weak-solver attempt is unlikely to add information.
	•	Re-run the "net gain per cavity cell" efficiency ranking (Section 3.3) restricted to the Cliff-edge refinement window regime specifically — this session ranked loose-polish candidates by margin dip, but never by this alternative efficiency metric, which surfaced the class D vs. class A/B/C distinction elsewhere.
