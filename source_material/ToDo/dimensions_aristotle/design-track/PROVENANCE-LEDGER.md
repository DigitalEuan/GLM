# Provenance Ledger — Design Track

**Version:** v1.2 · **Date:** 2026-10-11 · **Machine-readable companion:** `claims.csv` (63 rows)

## Purpose

Every claim in this project carries: its **definition**, a **proof or executable artifact**, its **assumptions**, and an **independent check**. A bare "PASS" is never sufficient evidence. `Machine-checked` is explicitly subclassified:

| Class | Meaning | What it is NOT |
|---|---|---|
| **EXH** | Exhaustive enumeration; the *scope states the enumerated set* | Not a formal proof (it checks finitely many cases, however large) |
| **CERT** | Exact certificate / identity check (e.g., polynomial divisibility; integer identities) | Not evidence beyond the certificate's scope |
| **THM** | Mathematical proof (computation may support it via cited anchors) | Not machine-checked unless additionally tagged FORMAL |
| **FORMAL** | Proof-assistant verification | **Claimed nowhere in this project** |
| **EMP** | Empirical measurement | Deterministic here (exact op counters; no wall-clock in claims) |
| **DEF** | Definition / specification / literature value | Not a verified claim |

## Track separation (per steering)

- **MAIN (design track):** designing an optimal information-space system for *exact constraint completion under bounded corruption*; deliverables D1–D5 in order.
- **W2 (supporting, paused):** the packing-bound programme (rational LP refinement, Sturm verification, G(T_p) repair, cutting-plane seeding from contacts, H1/H2/F re-fly). It does not gate the design track.

## Terminology corrections (W2) — mandated

1. **W2-LPV.** *Exact reconstruction of a grid-LP vertex is not an arbitrary-precision SDP solve.* The certified object was the exact optimum of the rational LP relaxation at a grid vertex; the SDP hierarchy is untouched. Earlier phrasing overstated it; this row supersedes. *(v1.2, CV-W2LPV: the residual "exact optimum" is itself superseded — an exact active-set solution without a dual certificate is an **exact feasible vertex**, nothing more.)*
2. **W2-CERTREP.** *Certifying a weaker bound is not reproducing the published certificate.* Our exact checks verified statements strictly weaker than the published Cohn–Elkies-class certificates. Reproduction claims are withdrawn to this precise scope.

## Ledger summary (full detail in `claims.csv`)

| Group | Tags | Class | Status |
|---|---|---|---|
| Design spec (system tuple, tasks T1/T2/T3, optimality O1–O6) | D1-SPEC | DEF | active v1.0 |
| Prior-art matrix (6 families, established vs adaptation) | D2-MATRIX, PA-ECC, PA-LAT, PA-TREE, PA-VSA, PA-SOLVER, PA-SYM | DEF | active v1.0 |
| Executable benchmark — construction anchors (generator divides x²³+1; 4096 codewords; weight enumerator 1/759/2576/759/1; self-dual; d=8; perfect identity 4096·2048=2²³) | D3-A1, D3-A2, D3-A3, D3-A4, D3-A4b, D3-A5, D3-A6 | EXH/CERT | 7/7 PASS |
| Coset & sextet structure (covering radius 4; leader census 1/24/276/2024/1771; exactly 6 leaders per weight-4 coset, 6·1771=10626=C(24,4); sextet algebra: pairwise distance 8, pairwise unions octads, XOR-all = 1²⁴) | D3-A7 … D3-A10 | EXH | 4/4 PASS |
| Three-system cross-validation (Golay route ≡ raw scan ≡ constraint baseline on 12951/12951 words; ambiguity sizes 1 (wt≤3), 6 (wt=4); translation invariance) | D3-A11, D3-A11b, D3-A12 | EXH | 3/3 PASS |
| Erasure completion (759 octads → exactly 2 completions; k ≤ 7 unique by THM) | D3-A13, D3-A14, D3-A15 | EXH+THM | 3/3 PASS |
| Clarification three-arm experiment (parity: 3 obs / 3 bits / 1 round, meets ⌈log₂6⌉ floor; coordinates: worst case 5, optimal in family; labels: 0 obs / 3 bits, certificate-checked; Lemma EIO verified on 10626 cases) | D3-A16 … D3-A19 | EXH(+THM) | 4/4 PASS |
| Operational symmetry (ρ: automorphism, order 23, inverse law, decoding equivariance, sextet-partition invariance; scope = C₂₃ only) | D3-S1 … D3-S5 | EXH | 5/5 PASS |
| W2 corrections & pause | W2-LPV, W2-CERTREP, W2-PAUSE | DEF | corrected / paused |
| Deliverable gating | D4-LEDGER (this), D5-PAPER (deferred until D1–D4 settled) | DEF | active / deferred |

**Benchmark totals: 26/26 anchors PASS** (exact integers over 𝔽₂; no floats, no random, no rounding, no numpy).

## Key measured numbers (all exact, word-RAM op model)

- Storage (bits): Sys-C 288 · Sys-L 98,304 · G⁻ factored 121,881 · G 357,424 · L⁺ analytic 201,326,592.
- Latency (ops/decode, workload-only): Sys-C 51,890 (+945,423 one-time prep) · Sys-L 12,294 · G 75 · L⁺ 1. *(v1.2 correction, CV-DOM: G⁻'s "75" omitted materialisation — with output equivalence charged, G⁻'s factored catalog expands each ambiguous decode at 2,481 ops average, giving 2,110 workload-weighted ops vs G's 75; all five points remain mutually non-dominated.)*
- Clarification: parity family 3 bits (floor met, non-adaptive); coordinate-membership family 5 worst (floor of family); labels 3 bits + certificate check (77 ops column-loop / 10 byte-table). All five system points mutually non-dominated on (storage, latency) with materialisation charged. *(v1.2, CV-ARMA: the parity protocol's implemented query matrix was corrected to the documented 9-touch design — labels {1..6}, excluded antipodal codes {0,7}, uniform 1/3 single-flip detection.)*

## Appendix protocol

Append rows to `claims.csv` (same columns) with a new `tag`; record status transitions here (`active → superseded → corrected`) with the superseding tag. Never delete rows.

---

## Addendum v1.1 — The Sextet Mirror (paired negative-space system), 2026-10-10

**Motivation (per user steering):** the carrier's measured negative space — 1,771 of 4,096 cosets = **43.2373%** of the bounded-corruption scenario space, uniformly six-way structurally ambiguous — is promoted from exception-path to a first-class paired component. **No new geometry:** the mirror is built entirely from already-certified structure (each ambiguous coset's six leaders form a sextet = a partition of [24] into six disjoint tetrads). It addresses a *measured* limitation, per the standing rule.

**Machine-readable companion:** 8 new rows `M-*` in `claims.csv`. **Executable artifact:** `mirror_benchmark.py` — **22/22 anchors PASS** (pure 𝔽₂ integers; no floats/random/rounding/numpy; percentages by integer long division).

| Group | Tags | Class | Status |
|---|---|---|---|
| Mirror spec (paired system 𝒮_pair, handoff rule, sextet card, GLM "ask, don't guess" pattern, non-claims) | M-SPEC | DEF | active v1.0 |
| Benchmark execution + reconstruction anchors | M-BENCH, M0a–M0c | EXH/CERT | 22/22 PASS |
| Sextet partitions + tetrad factorization (1771×6 = 10,626 = C(24,4), pairwise distinct; mirror decode coverage 10,626/10,626) | M-STRUCT (M1, M2, M3a, M3b) | EXH | PASS |
| Octad-profile census (per sextet: (4,4):15 + (3,1,1,1,1,1):384 + (2,2,2,2):360; doubly-even pairwise-parity certificate on all 1,344,189 pairs) | M-PROF (M4a, M4b) | EXH+THM | PASS |
| C₂₃ symmetry of the mirror (closure; 77 orbits × 23; label coherence; profile constancy) | M-SYM (M6a–M6d) | EXH | PASS |
| Clarification arms native in the mirror (3-bit floor met; worst-case 5; trust-free labels) + row-by-row match to delivered CSV | M-ARM (M7a–M7d) | EXH | PASS |
| Weight atlas (mirror + unique = C(24,w) at every weight; uniform palindromic per-coset distribution; 113,344 weight-6 words) | M-ATLAS (M8a–M8c) | EXH+THM | PASS |
| Cost accounting (75 ops base; card ≈ 6×178 derank ops; three storage encodings; structure layer = 0 stored bits) | M-COST (M9) | EMP | PASS |

**Key measured numbers (all exact):** negative-space fraction 1771/4096 = 43.2373% · profile census per sextet 15/384/360 · orbits 77×23 (no fixed points) · per-coset weight distribution w4:6, w6:64, w8:360, w10:960, w12:1316, w14:960, w16:360, w18:64, w20:6 · weight-6 content 113,344 · storage raw/combinatorial/factored = 357,424 / 251,164 / 121,881 bits; structure layer 0 bits (derived).

**Measured discovery:** the (3,1,1,1,1,1) octad profile was not presupposed by the spec; the test measured it (384/sextet) and it accounts exactly for the weight-6 content via the six-representation identity 384 = 6 × 64.

**Scope guard:** "spheres" here are the carrier's decoding balls; the mirror's negative space is the decoding-geometry region 1771/4096. No Leech-lattice geometric covering claim is made (that is the paused W2 track). Code automorphisms are not semantic equivalences. System-level results remain Pareto-only.

---

## Addendum v1.2 — Correction-and-validation pass (DS-3), 2026-10-11

**Trigger:** external review of the Sextet Mirror specifications + self-audit. The review's own framing is adopted as the milestone: *"a correction-and-validation pass — not another geometry or paper expansion."* Paper (D5) remains frozen; W2 remains paused. **15 new rows** `CV-*` appended to `claims.csv` (now 63 rows). **Executable artifact:** `mirror_headtohead.py` — **22/22 checks PASS** (pure 𝔽₂ integers; no floats/random/numpy; deterministic iteration; percentages by integer long division).

### Defects found (both fixed in print and in code)

| # | Defect | Measured content | Fix |
|---|---|---|---|
| D-1 | **Touch accounting**: every artifact documented "9 coordinate touches" while BOTH delivered benchmarks implemented a 7-incidence query matrix (labels {0..5} = binary j, 5 distinct sensor coordinates) | v1: 7 incidences / 5 distinct coords; single-flip detection 7,084/31,878 (22.18%), with two branches (labels 000, 001) NEVER detecting a flipped answer | v2 protocol adopted in both scripts: labels {1..6} on ascending canonical tetrads, excluded antipodal codes {0,7}; 9 mask-coordinate incidences on 6 distinct sensor coordinates; touches now DERIVED from the matrix (M7d no longer compares a hard-coded constant). Regenerated: 26/26 + 22/22 PASS; delivered CSVs byte-identical |
| D-2 | **Detection asymmetry** (consequence of D-1's codebook): excluded {110,111} is not an antipodal pair, so excluded-neighbour counts vary 0..1 per branch | v2 excluded {0,7}: every branch has exactly one excluded neighbour → single-flip detection exactly 1/3 UNIFORM; double-flip 1/3; triple-flip 0 (silent antipodal swap j → 5−j); all-zero and all-one answer patterns are now invalid codes (flagged) | CV-ARMA; adversarial profiles measured exhaustively (H5–H7) |

### Corrections applied to inherited claims (each with a superseding CV row)

| Location | Before | After | Row |
|---|---|---|---|
| Master record, wt ≤ 3 line | "matches the sphere-packing bound for the code" | t = 3 is the largest guaranteed unique-correction radius **for this fixed code**; the unique region equals the radius-3 Hamming *volume* for a (24,12) code, but the bound is **not saturated** (slack 4096/2325 ≈ 1.762): G24 is optimal, not perfect | CV-SPB |
| "43.2373%" everywhere | "of the bounded-corruption scenario space" | the **ambiguous coset fraction** (uniform over syndromes or over all 2²⁴ words); under the wt ≤ 4 workload uniformly sampled it is 10,626/12,951 = **82.0477%**; exactly wt-4: 100%; wt ≤ 3: 0% | CV-FRAC |
| Arm C / mirror card | "trust-free"; "never guesses" | "independently checkable **branch membership**"; identifying the true branch requires an observation (Arm A) or a trusted/authenticated label source (Arm C); within wt ≤ 4 the pair returns a unique nearest candidate **or the complete nearest-candidate set**; a complete routing rule is not a complete correctness guarantee | CV-ARMC, CV-ARMA |
| Clarification protocol | information source implicit | full **oracle specification** (hidden object, answerer, error-free assumption, codebook agreement, touch accounting) + information contract: codeword-mask parity is a coset invariant (zero branch info, generalizes EIO); non-codeword masks distinguish but are not computable from y — **every informative answer is an external observation** | CV-ORACLE |
| D3-A12 | `D(x^e) = D(e)` untyped, 30 patterns | output-typed: leader-valued D is translation-invariant; candidate-valued D_cand is **covariant**: D_cand(x+e) = x + D_cand(e); algebraic proof + 138,138 generator pairs (complete by generation) + full-x sweeps | CV-A12 |
| Frontier display | "G/G⁻ 75 ops" | materialisation charged: G⁻ expands each ambiguous decode at 2,481 ops avg (2,110 workload-weighted) vs G's 75 at 2.9× the storage; five points **remain mutually non-dominated** | CV-DOM |
| W2-LPV | "exact optimum" of the grid LP | "**exact feasible vertex**" (primal feasibility exact; no exact dual optimality certificate supplied) | CV-W2LPV |
| C2(b) | "proved (tangent-arc)" | **non-attainment** of density 1 proved; a *uniform* optimal-density deficit is NOT established by that argument; open — needs a sourced theorem or a complete quantitative proof | CV-C2B |
| Prior-art matrix (5 cells) | bundled optimality; inherent-Gaussian/float; equidistant-vs-ultrametric; inherently-probabilistic VSA; unconditioned MLD | packing/covering/quantisation unbundled with distinct statuses; exact-arithmetic lattice operations; equilateral sets ARE ultrametric-embeddable; exact tensor-product binding is deterministic; MLD conditioned on a named likelihood model | CV-PA-LAT/TREE/VSA/MLD |

### Head-to-head result (the commissioned experiment)

Mirror (v2) vs ordinary candidate-list decoder — identical candidates on all 4,096 cosets, identical clarification information; measured deltas: **storage +0 persistent bits** (structure layer derived at load: 63,756 ops one-time); **computation** +certificate (77 ops column-loop / 10 byte-table) + evidence update (13 ops) per resolution; **observations** 0 → 3; **communication** 3 answer bits + an O(1) a-priori codebook; **correctness** 10,626/10,626 correct single-candidate selection with honest evidence, against 6 unchanged candidates for the list decoder. Adversarial: wrong labels accepted 53,130/53,130 with 0 correct; beyond-model wt 5..8 exhaustive (1,258,675 errors): truth-in-list 0; the flag/misroute split of honest out-of-model evidence measured (CV-ADV). **The benefit the new representation buys is selection + consistency checking under a declared interface — not an extension of the corruption guarantee.** The GLM-facing interface contract (candidate set, admissible questions, evidence update, checked result) is structure-agnostic: conversational ambiguity need not have six branches or Golay structure.

**Scope guard (unchanged):** no Leech-geometric covering claims; code automorphisms are not semantic equivalences; system-level results remain Pareto-only; membership checking is not truth checking.

---

## Addendum v1.3 (DS-4, 2026-10-11) — the void complex executed: Phases A–C of the DS-packing protocol

Operator approval ("Approved for DS-packing… let's push this study further and collect
the loose ends properly") opened the Void-Complex Protocol's execution gate.  The
study now has its first **machine-certified Euclidean geometry** alongside the
combinatorial certificates.

### What was executed (`void_complex.py`, pure integer/Fraction, no floats/random/numpy; 43/43 checks)

| # | Result | Class | Row |
|---|---|---|---|
| 1 | Embedding chain re-verified from scratch in pure integer arithmetic (HNF det 2³⁷→2³⁶, even+integral Gram, 196,560 distinct norm-4 vectors, theta argument ⇒ min 4, Leech by uniqueness) | CERT+THM | VP-EMBED |
| 2 | Full M₂₄ certified: order 244,823,040 (Schreier–Sims; sourced generator triple preserves the chosen labeling) + diagonal sign group 2¹² | CERT | VP-GAMMA |
| 3 | The three minimal-vector pools are single Γ-orbits | CERT | VP-POOLS |
| 4 | All 23 sourced Niemeier extended diagrams derived from explicit roots; marks reproduce the sourced Coxeter numbers exactly | CERT+DEF | VP-DIAG |
| 5 | **16 deep points measured (φ² = 16 = R² exactly)** — every invariant class of midpoints of orthogonal minimal pairs | EXH | VP-DEEP16 |
| 6 | **Two certified A₁²⁴-type deep-hole vertices** (AA, CC0): rank 24, 48 nearest points, exact Ã₁²⁴ diagram isomorphism, exact per-component mark identity | CERT+THM | VP-A124 |
| 7 | The deep-skeleton face structure measured: ranks 8/12/17 faces plus two rank-24 vertices with 25 nearest points (frame+affine structure; diagram does not match the sourced A₂₄/D₂₄ cycles — open item) | EXH | VP-FACES |
| 8 | Norm-48 shell identity: P(−8 pairs) = 9,258,762,240 = 552 × 16,773,120 (τ homogeneous; N₃ = the θ-coefficient) — the pair representation of the shell is complete | EMP+THM | VP-SHELL |
| 9 | **Certified NULL (bridge):** the octad-vector classes span rank 23 in Lx/2Lx, not the 12-dim code (2,048/4,096 codewords inside; complement residue e₀) — the Golay code and the octad classes are different subspaces | CERT | VP-BRIDGE |
| 10 | **The alignment (headline):** 7 of the 16 deep-hole classes have M₂₄-syndrome-orbits equal to the 1,771 **sextet classes exactly**; the other 9 land in the 2,024 wt-3 orbit.  The A₁²⁴ vertex type occurs in both alignments via distinct Γ-orbits | EXH | VP-M2 |
| 11 | M₂₄ transitive on the 1,771 sextet classes | CERT | VP-H3TRANS |
| 12 | Map verdicts: M1 (leader lifts) null — none reaches depth 16; M3 — the sextet's 15 union octads sit at φ² = 8 = R²/2 (half-depth skeleton points) | EXH | VP-M1, VP-M3 |

### Erratum

Protocol v1 stated |M₂₄| = 311,351,040 as a literature anchor.  Correct:
**244,823,040** = 2¹⁰·3³·5·7·11·23, machine-certified.  Protocol reissued as v1.1
(VP-ERRM24).

### Configuration decision (operator delegated the choice)

The certified integer model Lx with the **reciprocal cyclic generator**
g(x) = x¹¹+x¹⁰+x⁶+x⁵+x⁴+x²+1 — the sourced Wikipedia M₂₄ generator triple preserves
exactly this labeling (the primary labeling preserves only ρ and G₃).  All certified
structure (weight enumerator, S(5,8,24), self-duality) re-verified in-place
(VP-CONFIG).

### Interpretation guard (the review's caveat, unchanged)

The M2 alignment is a measured correspondence between the ambiguity cosets and
deep-hole cosets for specific classes — it is **not** an identity of structures, adds
no recovery mechanism (the operational channel remains the mirror's 3-bit evidence
contract), and the M1 null shows the naive "leader lift" map fails.  The Sextet
Mirror remains a combinatorial ambiguity system; the Leech void study is separate
geometry that now has certified contact points with it.

### Open loose ends registered

| Item | Status |
|---|---|
| AB/CBout vertex diagram (25 nearest: frame + affine, one double edge) vs the sourced A₂₄/D₂₄ cycle structures | open — needs the SPLAG Ch. 25 diagram-convention text (C2(b) lesson: source before claiming) |
| The remaining 22 deep-hole types | sourced-only; the verification machinery is delivered and re-runs per type |
| The 284 shallow-hole types | not measured (sourced count only) |
| Full M₂₄ orbit counts per deep-hole type (BFS under Γ ⊊ 2Co₁) | machinery in place; orbit sizes under the certified subgroup measured for the 16 classes |
| D5 revised paper | frozen pending operator sign-off (unchanged) |
| W2 packing sideline | paused (unchanged) |

---

## Addendum v1.4 (2026-10-11) — census correction pass: the b-pool coefficient erratum, the parity law, and the AB/CBout resolution

Operator direction: *"extend the census to the remaining 22 sourced types (machinery
delivered), and source the SPLAG Ch. 25 diagram convention to reconcile the AB/CBout
25-nearest vertex.  D5 — do what needs to be done."*  The correction pass found a
**real defect in the delivered census** before any extension was attempted; the
extension itself is partially banked (16/16 corrected; the 22 constructions remain
open with the engine delivered).

### The defect (CP-ERRB) and the fix

The delivered `a_census` computed the b-pool inner product as
`s·(S + 2·X[i₀] − 2·Xw[w])`; the exact value is
`s·(S + 4·X[i₀] − 2·Xw[w])` — the coefficient is 4 because `w_{i₀} = 1` for
**every** one of the 98,304 `B_LIST` entries.  At the AB probe X the delivered
formula disagrees with direct dots on **98,304/196,560** minimal vectors (the
entire b-pool); the corrected closed form agrees on **196,560/196,560**
(`census_base.py`, check CP-A1).  The defect is invisible to count-only
validation (`len(a) == 196560` passes) and did not affect the AA/CC0 rows of
DS-4 (their boundaries are b-free), which is why the delivered A₁²⁴
certifications stand unchanged.

### The parity law (CP-PAR, new THM-grade certificate)

For X ∈ Lx with ‖X‖² = 64 and B(X) = {v ∈ Min : ⟨X,v⟩ = 32}:

1. **Involution:** v ↦ X−v is a fixed-point-free involution of B(X)
   (‖X−v‖² = 64−64+32 = 32), so **|B(X)| is even**;
2. **Nearest-set completeness:** the nearest set of c = X/2 is *exactly*
   {0, X} ∪ B(X) — a norm-48 nearest point would force ‖w‖² = 16, which is
   not a norm of Lx (norms are 8×(4,6,8,…)); norm-64 ≠ X is excluded by
   Cauchy–Schwarz equality;
3. **Consequences:** nearest_total = 2+|B| is even; doubles = 1+|B|/2.

The delivered AB/CBout rows (|B| = 23, nearest_total = 25, doubles = 1)
violate all three — the anomaly the operator flagged was internally
inconsistent data, not new geometry.

### The corrected census (CP-RE16)

All **16 of 16** delivered candidate classes are **rank-24 deep-hole vertices
of the A₁²⁴ type**: |B| = 46, nearest set 48 = {0, X} ∪ 23 pairs, doubles 24,
exact affine-Ã₁²⁴ diagram isomorphism, exact per-component mark identity —
16 certified vertices where DS-4 banked two, and **the AB/CBout
"25-nearest vertex unmatched to the A₂₄/D₂₄ cycles" is dissolved** (no Ch. 25
diagram lookup is needed to reconcile it: the 25-point configuration was an
artifact).  14 of the 16 delivered rows are corrected in
`census23_candidates.csv`; the DS-4 artifacts are preserved unmodified as the
erratum's "before" state.

### Scoping the remaining 22 types (CP-CONV, CP-SRC, CP-FR)

* **Parametrization:** every deep-hole center is v = X/n with X ∈ Lx,
  ‖X‖² = 16n², clearance² = 16 ⟺ dist²(X, nLx) = 16n²; the sourced hole
  convention is Cartan = 2 − d²/R² (it reproduces the certified A₁²⁴ match).
  Borcherds' R = 2√2 vs our R = √2 is pure scale (his Λ = 2× ours).
* **Why the d=2 family cannot reach them:** the remaining 22 types have
  n > 2 (non-half-lattice centers) — consistent with Borcherds' remark that
  the A₂¹² Niemeier lattice has *no* deep hole that is half a lattice vector.
* **Sourcing:** SPLAG 3rd ed. Ch. 25 = "The Cellular Structure of the Leech
  Lattice" (in-hand booklet, p. 35, incl. the Fig. 25.1 p. 520 shaded-node
  erratum); Ch. 23 = the covering-radius chapter; Borcherds Cor 2.7.2 sourced
  in full text.  The 112-page booklet does not contain Ch. 25's figure text —
  the convention details remain cited-not-reproduced (DEF).
* **Engine delivered (CP-FR):** `census_frames.py` realizes frames at general
  scale n (exact Cartan target Gram, hyperplane candidate pools, enforced
  per-component mark sums with last-node solving, verification via
  `deep_verify_fixed(X/g, h/g)` + exact iso + marks).  The A₂¹² pilot did not
  converge within the rung budget; **the 22 constructions remain open** —
  machinery delivered, no negative claim.

### Loose-end table (supersedes v1.3's)

| Item | Status |
|---|---|
| AB/CBout vertex reconciliation | **closed** — corrected to A₁²⁴ vertices (CP-RE16); no Ch. 25 lookup needed |
| The remaining 22 deep-hole types | open — frame engine delivered (CP-FR); n > 2 scoping proved (CP-CONV) |
| The 284 shallow-hole types | not measured (sourced count only) |
| Finer ⊥-pair class exhaustiveness (16 classes vs Γ-orbits) | noted — the 16 corrected results are all A₁²⁴, consistent with Co₀-transitivity on ⊥-pairs |
| D5 revised paper | **unfrozen this rung** per operator direction ("do what needs to be done") |
| W2 packing sideline | paused (unchanged) |

Machine-readable rows: `claims.csv` CP-ERRB, CP-PAR, CP-RE16, CP-CONV, CP-SRC,
CP-FR (86 rows total, tags unique).

### D5 gate

D5 was **unfrozen by operator direction** this rung ("D5 - do what needs to be done
here please, looks OK to me at this stage") and delivered as
`D5_Design_Track_Paper.pdf` (row D5-PAPER-V1).  The paper incorporates the DS-3
corrections, the DS-4 void execution, and this rung's census correction pass
(CP-ERRB/CP-PAR/CP-RE16/CP-CONV/CP-SRC/CP-FR); the 22 frame realizations are
declared open in print (CP-FR) and gate nothing in the paper.
