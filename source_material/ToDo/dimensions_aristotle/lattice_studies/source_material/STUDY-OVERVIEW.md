# Designed Dimensions Study — Master Record

**Version 1.0 · 2026-10-10 · Compiled from the full project worklog and all delivered artifacts**

| Track | Status |
|---|---|
| **MAIN — design track** (information-system design, D1–D5) | D1–D4 **delivered**; D5 (revised paper) **deferred** pending review |
| **W2 — packing-bound programme** (phantom hunt, sorties I–VI) | **Paused**; machinery certified-correct; next rungs named |
| **Paper** `Designed-Dimensions_Study.pdf` (52 pp) | **Typesetting frozen** — no new version until design spec + experiments settle |

This document is the single entry point to the entire study. It records what was asked, what was built, what was proven or machine-certified, what was falsified, what failed and why, and where everything lives.

---

## 1. The study in one page

The project began as a survey-and-speculation study of **sphere-packing across dimensions** — why dimensions 8 and 24 are "magic" — and evolved, under successive expert review and an explicit steering directive, into a **constrained design experiment in information geometry**. Three formulations of the central question mark its history:

1. **v1 (survey):** *What makes dimensions 8 and 24 special, and is there a designed "landscape" of dimensions?*
2. **v2 (certified programme):** *Which packing/computational claims about special dimensions survive exact-arithmetic certification and adversarial attack?*
3. **v3 (current, steering-mandated):** *Which designed representation supports our required operations with the lowest total cost, under explicit uncertainty, while retaining checkable guarantees?*

The steering directive fixed the object of design as a candidate system

> **𝒮 = (X, E, 𝒯, K, c, D)** — representation space, task-object encoding, supported operations, corruption/uncertainty model, resource cost, and decoding-with-ambiguity —

with the main task **exact constraint completion under bounded corruption**, instantiated on the extended binary Golay code G24. Packing-bound work was demoted to a supporting track (W2). Two controls were installed: a **provenance ledger** (no bare "PASS"; every claim carries definition, artifact, assumptions, independent check) and **dual-track separation** (W2 cannot block the design line). A standing rule: *no new geometry or conjecture unless it addresses a measured limitation.*

**Methodological constants throughout:** exact rational/integer arithmetic only (gmpy2 / Fraction / pure 𝔽₂ integers); no floats in any certified claim, no randomness, no rounding, no numpy in certified paths; floats confined to non-claim-bearing scouts, with every claim arbitrated by exact Sturm/integer checks. Evidence classes: **EXH** (exhaustive enumeration, scope stated) / **CERT** (exact certificate check) / **THM** (proof) / **FORMAL** (proof assistant — claimed nowhere) / **EMP** (deterministic empirical) / **DEF** (definition/literature).

---

## 2. Phase timeline

| Phase | Worklog tasks | Focus | Key outputs |
|---|---|---|---|
| I. Construction | 1–2 | First paper: magic dimensions, Ψ(d) margin, Designed-Dimensions axioms, conjectures C1–C6 | Paper v1 (21 pp), 4 figures |
| II. Falsify & certify | 3–4 | Two conjectures falsified; certified Golay/Leech chain; Attacks A–D | Paper 26→33 pp; `golay_leech_certify.py` (60 checks); `conjecture_attacks.py` |
| III. Attack E | 6 | Tile-volume floor; Heisenberg coin stack | Paper 38 pp; two named constants resolved |
| IV. Consolidation | 7 | Withdraw geodesic headline; repair definitions; re-diagnose SDP wall | Paper 46 pp; "three central results"; errata fixed in print |
| V. Phantom hunt | 5, 8–13 | SDP rung → certificate reproduction → conic rung → pinned (r,z) → free-omega → three-instrument rung | Sorties I–VI; certified bound frontier d≤8 deepened; first d=24 free-omega certificate; landscape render; Paper 48→49→52 pp |
| VI. Design pivot | DS-1 | Steering: constrained design experiment; deliverables 1–4 | `DesignSpec_v1.pdf`, `PriorArt_Matrix_v1.pdf`, `golay_benchmark.py` (26 anchors), provenance ledger |

---

## 3. Thread A — The paper

**`download/Designed-Dimensions_Study.pdf`** — final delivered state: **52 pages** (cover + TOC + 50 body), **8 figures, 11 tables, 29 references**, Tectonic/LaTeX, 0 build errors, QA warnings all verified as checker false-positives. Grew through nine reviewed revisions (21 → 26 → 33 → 34 → 38 → 46 → 48 → 49 → 52 pp), each tied to a worklog task above.

### Section map (final)

| § | Content |
|---|---|
| Front | Abstract; reader guide; provenance statement (script-caught and review-caught corrections listed in print) |
| §1 | The question; the forbidden zone; KL asymptote |
| §2 | Magic dimensions; accurate Viazovska eigenfunction-pair mechanism (Interlude II) |
| §3 | The magic margin Ψ(d); unboundedness proposition; certified interval table; **two errata** |
| §4 | Designed-Dimensions axioms; homogeneity vs isotropy; 4-object protocol |
| §5 | Cube counterexample; repaired Venkov–McMullen dichotomy; Shannon convention pinned |
| §6 | **The certified carrier** (centre of gravity): Golay/Leech protocol, corrections box, receiver model |
| §7 | Six attacks on the survivors (A–E + sortie narrative I–VI: §7.2–§7.7) |
| §8 | Conjecture ledger; work programme (W1–W4); consolidation coda |

### The three central results (post-consolidation)

1. **Two falsifications** (see §7 ledger below) — with tombstone entries.
2. **The certified Golay/Leech carrier computation** (60/60 checks) — promoted to next-paper status.
3. **The tile-volume floor** `vol T ≥ 1/δ_d` — a theorem in all dimensions under its containment hypothesis.

### Headline constants (all exact-arithmetic derived)

| Quantity | Value |
|---|---|
| Packing density Δ(E₈) | π⁴/384 ≈ 0.2537 |
| Packing density Δ(Λ₂₄) | π¹²/12! ≈ 0.0019295 |
| Centre densities (Conway–Sloane radius-one) | δ(E₈)=1/16 · δ(Λ₂₃)=1/2 · δ(Λ₂₄)=1 · δ(Q₃₂)=3¹⁶/2²⁴ |
| Magic margin Ψ(d)=log₂(2^(d−1)Δ_d/ζ(d)) | Ψ(8)=5.015 bits (32.3×) · Ψ(24)=13.982 bits (16,186×) |
| E₈ / Leech above KL asymptote | 7× / 41× |
| Q₃₂ certified crossing | Ψ ≥ 14.53 bits at d = 32 (margin unbounded above; envelope crossing at large d) |
| Shaping gain / dB-bits identity | πe/6 ≈ 1.5329 dB = 0.5·log₂(πe/6) = 0.254614 bits/dim (exact sympy identity) |
| Riser Δ₂₄/Δ₂₃ | 1.012725 (+1.27%) — the only rising step among best-known d = 1..25 |
| Currency trilogy at d=24 (log₂ gaps: cube vs Euclid) | radius −24.0 · volume +9.02 · energy −10.61 (winner flips twice; volume is the riggable currency; πe/6 is the volume↔energy exchange rate) |

---

## 4. Thread B — Certified computations and attacks

### 4.1 The Golay/Leech certification chain — `download/golay_leech_certify.py` (60/60 PASS, 21.6 s)

The study's flagship exact computation, self-certifying at every link:

- **Code construction:** QR-generator Golay [23,12,7] via g(x)=x¹¹+x⁹+x⁷+x⁶+x⁵+x+1 | x²³+1; extended G24 [24,12,8]; self-duality GGᵀ=0; weight enumerator {1, 759, 2576, 759, 1}; d=8 exhaustive.
- **Steiner structure:** S(5,8,24) with λ₅=1 verified **exhaustively on all 42,504 five-subsets** (+λ₄=5, λ₃=21, λ₂=77, λ₁=253); completion search with coprime-schedule invariance.
- **Full 2²⁴ classification:** 9,523,200 uniquely-decodable words (56.77%) / 7,254,016 six-way-ambiguous (43.23% of all words — equal to the ambiguous *coset* fraction 1,771/4,096, since cosets have equal size; a distribution-free census, not a corruption-scenario probability — see CV-FRAC); covering radius 4; punctured [23,12,7] perfect tiling of 2²³ (4096·2048 = 2²³).
- **Lattice certificate:** HNF det(span a+c)=2³⁷ → even part + one odd vector → det 2³⁶ → unimodular + even + 196,560 distinct norm-4 vectors → θ = E₄³ − 720Δ → no roots → **Λ₂₄ by Conway–Sloane uniqueness**.
- **Decoding economics:** end-to-end F→O→v_O on 42,504/42,504 chains at 188 µs/chain; syndrome decoder ≈ 2.6k ops vs ≈ 98k naive.

### 4.2 The five attacks (`conjecture_attacks.py`, `attack_e_certify.py`)

| Attack | Result |
|---|---|
| **A — Riser audit** | Exactly ONE rising step in best-known Δ_d, d=1..25: the +1.27% riser into 24. Proven **dilemma**: either optima rise into 24, or some 23-dimensional packing beats every known one by ≥1.27% (**the phantom record**). Cylinder/product obstruction: Δ_{d+1} ≥ Δ_d·V_{d+1}/(2V_d). |
| **B — Tiling duality** | Theorem: coding constants **are** packing constants (M_ε cap; achieved iff K tiles). Voronoi norms of A₂, D₃, E₈, Λ₂₄ hit the Euclidean constant exactly. Born: **C8** (minimal tiling cells). |
| **C — Snowflake & Heisenberg** | Snowflake's Assouad dividend evaporates under matching (instance-checked). Heisenberg reduced to a single constant comparison θ_{H¹}. |
| **D — dB-bits** | h(Gauss)−h(uniform at equal variance) = 0.5·log₂(πe/6) exactly; the shaping gain is a noise-entropy tax. Universal-dividend and capacity-gap consequences **withdrawn** at consolidation (entropy gap is a noise-object calculation, one-sided). |
| **E — Two named constants** | **C8 floor (theorem):** any translative tile containing the unit ball has vol T ≥ 1/δ_d — no convexity/symmetry hypotheses; plane exact 2√3 (regular hexagon); equality census d = 1, 2, 3, 8, 24; six conditional graves (d = 10, 11, 13, 18, 20, 22). **θ_{H¹} ≥ π²/(8√3) = 0.712277** via the exactly-tangent coin stack; c(H¹) ≥ 16/√3 = 9.2376 vs 2 for Euclid-4; ratio pinned in [8/√3, 64/π²] = [4.62×, 6.48×] under the declared Haar–Euclid normalisation contract. |

### 4.3 Consolidation corrections (review-driven, fixed in print)

- **Geodesic headline withdrawn with proof:** the Korányi gauge fails its own geodesy axiom (midpoint test) — "the coin stack is its own disproof." The Heisenberg result stands as a *doubling-homogeneous-space packing* result, ratio conditional on the declared normalisation.
- **"One structured bit" repaired:** witness information is counted in the cost model (this seeded the design-track clarification experiment).
- **SDP wall (ii) re-diagnosed:** the "degenerate feasible ray" cannot exist (Cohn–Elkies consistency); it was a formulation artifact — empirically buried later as a grid effect (V(0)=1.276×10¹⁹).
- Snowflake argument re-proved via midpoint failure; C2(b) **proved** (tangent-arc); Table 1 endpoints fixed (second erratum); Vance authorship fixed; 8-row errata table; entropy identity separated from false capacity consequence.

---

## 5. Thread C — The phantom hunt (sorties I–VI) · W2, paused

**The target.** The Attack-A dilemma says: either optima rise into d=24, or a 23-dimensional packing ≥1.27% denser than every known one exists. The hunt tries to kill or catch the phantom using Cohn–Elkies-class certified upper bounds on centre density, pushed to the deepest possible certified frontier.

**Standing architecture (sortie II onward):** float scout (deterministic) → **exact rational certificate** (gmpy2/Fraction) → **exact Sturm arbitration** (zero distinct roots, sign conditions, even-multiplicity contacts admitted). Every claim is exact; tripwires quarantine any bound worse than achieved densities (A₂/D₄/E₈/Λ₂₃/Leech anchors).

### Sortie ledger

| Sortie | Instrument | Outcome |
|---|---|---|
| **I** (float SDP rung) | Laguerre–Gaussian ansatz; cvxpy scout; exact Sturm arbiter | **No certified d=23 bound.** Three walls diagnosed: grid-LP precision drop, "degenerate ray" (later re-diagnosed as formulation error), float-fuzz vs exact-Sturm certification gap. Remedy named: arbitrary-precision conic class. |
| **II** (certificate reproduction) | 6 gates: symbolic duality (A), exact LP certificates (B), 40-digit Poisson (C), even-multiplicity admission (D), d=23 protocol (E) | **All gates green** (E unlocked). Symbolic Laguerre–Gaussian duality proven per basis element, d=1..24; Poisson residuals ≤ 10⁻³⁷ on ℤ/A₂/D₄/E₈; E₈ shells = 240σ₃(n) exact. **Parity law discovered:** certificates need odd m. First certified bounds banked (table below). |
| **III** (exact conic rung) | Float HiGHS scout → **exact rational active-set vertex solve over GMP integers** → dyadic reconstruction → Sturm | 22 certified cells, 0 tripwire violations; **5–31% tighter at matched degree** vs sortie II. CE's printed contacts shown to be their optimised *boundary* (pinned values infeasible). Budget wall measured at m ≈ 21 for d ≥ 25. |
| **IV** (pinned six-contact, (r,z) raster) | 733 cells, exact ℚ, unified primal verdict admitting multiplicity-k merges | **0 certified — a structural measurement, not a failure:** 621 contact-side infeasible (G(T_p)>0), 112 far-field Sturm failures (5–9 roots). The feasible wedge of the published CE construction **pinches shut at d ≥ 23**. Flip locus (six-fold merge curve, G(T_p)=0) localised to a ≈10⁻¹³-wide band at d = 37 but never crossed on the rational grid. |
| **V** (free-omega) | Chebyshev-Gram SDP scout (Markov–Lukacs PSD on the half-line, deterministic Clarabel IPM); contacts **discovered** by the optimisation, not pinned | **6/12 certified**, incl. the study's **first strict contact-free certificates** (route A) and **five matched-degree-or-better improvements** (d=4 m9 −31.6%). Hardening chunk added exact Sturm root isolation (twin-root fix), discovery-certify cutting loop, exact G(T_p)-repair line search → **first d=24 free-omega certificate** (H5_d24_m15, bound 43.381870). m ≥ 17 wall precisely characterized. |
| **VI** (three instruments) | gram-first branch order; strict route-B vertex solve (no margin floors); 60-dps probe layer | One latent **sign defect found and permanently fixed** (grid G-rows; all banked certificates unaffected — arbiter-judged). **New: deepest certified d=8 bound 0.202047 (m13)**, independently re-verified from the certificate dump. Contact strictness delivered (G(T_p) > 0 at d=24 m15/17/19); blockers isolated to far G-wells, V0-skip closure, route-B pass-1 structural infeasibility, and a float64 ceiling in the conic LP at m=19. |

### Certified frontier (centre-density upper bounds, min-distance-2 normalisation; lower = stronger; all exact ℚ + Sturm)

| d | Sortie II | Sortie III | Sortie V/VI best | Published CE anchor |
|---|---|---|---|---|
| 1 | 0.550113 @m17 | **0.539906 @m11** (ladder to m19: 0.549345) | — | — |
| 2 | 0.382152 @m13 | 0.363743 @m11 | 0.351670 @m11 (V) | — |
| 3 | 0.391983 @m11 | **0.271386 @m11** (−30.8%) | — | 0.18616 |
| 4 | 0.337033 @m11 | 0.297433 @m11 | **0.253764 @m9** (V, −31.6%) | 0.13126 |
| 8 | 0.271338 @m11 | 0.271338 @m11 | **0.202047 @m13** (VI) | 0.06251 |
| 23 | smoke 28.515043 @m9 | budget-blocked (m 13–21) | open — the gate | 0.71601 |
| 24 | — | — | 43.381870 @m15 (V-hardened, route A+) | 1.01998 |

The d=23 gate is open by protocol: the pipeline is certified-correct end-to-end, the scout *discovers* contacts at d=23/24 (e.g. d=24 m15: {7.03, 21.90, 30.94, 40.58, 80.24}), but the exact endgame does not yet certify those cells. **W2 is paused** with the next rungs named: far-well endgame from exact dual columns; route-B seed-pruning ladder; d=23 pass-1 strictness row; log-scaled far rows; scout delivering G(T_p)>0 directly.

### Structural laws established by the hunt

- **Parity law:** certificate families require odd m (observed in sorties II–V; holds at the SDP level).
- **Strictness boundary:** at m ≥ 17, d ≥ 23, the scout optimum sits *on* the G(T_p) > 0 boundary — monomial-lift repair has V0-damage ≥ V(0), closing that window.
- **Grid artifacts are real and catchable:** the "cancellation ray" (V(0) ~ 10¹⁹) and a twice-lost grid-row sign flip were both exposed by exact arbitration of scout output.

---

## 6. Thread D — The design track (current main line)

**Steering (user directive):** stop expanding the packing narrative; run a *constrained design experiment*. Define the system 𝒮=(X,E,𝒯,K,c,D), fix the main task (**exact constraint completion under bounded corruption**), specify three sub-tasks separately, compare competing designs against a Pareto frontier (no weighted scores), respect the five-element optimality discipline, and deliver in strict order: spec → prior-art matrix → executable benchmark → results/failure ledger → only then a revised paper.

### Deliverables (all in `download/design-track/`)

| # | Artifact | Content |
|---|---|---|
| D1 | `DesignSpec_v1.pdf` (exactly 2 pp) | System tuple instantiated on G24; tasks T1 (completion under partial observation) / T2 (recovery under corruption) / T3 (disambiguation via extra observations) specified separately; optimality statements **O1–O6** each naming class, budget, noise model, objective, bound; **Lemma EIO**; word-RAM cost model; explicit non-claims. |
| D2 | `PriorArt_Matrix_v1.pdf` (landscape, 2 pp) | Six families — error-correcting codes, Euclidean lattices, trees & ultrametrics, vector-symbolic architectures, constraint solvers & proof systems, symmetry reduction — each with guarantee / assumptions / cost / relevance / provenance class. Trees+VSA **excluded** from the benchmark under the no-new-geometry rule. |
| D3 | `golay_benchmark.py` + `results.json` + CSVs | **26/26 anchors PASS**, pure 𝔽₂ integers (no floats/random/rounding/numpy); three independent implementations (Golay route, raw object scan, constraint-solver baseline) cross-validated **identically on 12,951/12,951 words** (all of weight ≤ 4; all 4096 cosets). |
| D4 | `PROVENANCE-LEDGER.md` + `claims.csv` (40 rows) | Every claim with definition / artifact / assumptions / independent check; classes EXH/CERT/THM/FORMAL/EMP/DEF; W2 terminology corrections (W2-LPV, W2-CERTREP) and W2-PAUSE recorded. |
| D5 | *(deferred)* | Revised paper — only after D1–D4 are reviewed and settled. |

### Measured system frontier (exact op counters, word-RAM model; all five points mutually non-dominated)

| System | Storage (bits) | Latency (ops/decode) | Notes |
|---|---|---|---|
| Sys-C (combinatorial scan) | 288 | 51,890 (+945,423 one-time prep) | trivial storage, expensive decode |
| Sys-L (leader table) | 98,304 | 12,294 | table-driven |
| G⁻ (Golay, factored tables) | 121,881 | 75 (+sextet-expand when ambiguous) | syndrome route |
| G (Golay, full tables) | 357,424 | 75 | |
| L⁺ (analytic closure) | 201,326,592 | 1 | pure lookup; enormous storage |

**Reported as Pareto only** — no optimality claim is made beyond the O1–O6 statements.

### Substantive design findings

- **wt ≤ 3: unique recovery — the largest guaranteed unique-correction radius for this fixed code** (t = 3 from d = 8). The unique region 2¹²·Σᵢ≤₃C(24,i) = 9,523,200 words equals the radius-3 Hamming *volume* for a (24,12) code, but the Hamming bound is **not saturated** (slack 2²⁴/9,523,200 = 4096/2325 ≈ 1.762): G24 is an optimal (24,12,8) code, not a perfect one — perfection belongs to the punctured G23. *(Corrected 2026-10-11, CV-SPB: the earlier "matches the sphere-packing bound" phrasing overstated.)*
- **wt = 4: uniformly 6-way structural ambiguity** — an *impossibility witness*, not an implementation flaw (6·1771 = 10,626 = C(24,4): every weight-4 vector is a coset leader; the six leaders of each weight-4 coset are pairwise at distance 8, pairwise XORs are octads, XOR-of-all = 1²⁴).
- **Clarification three-arm experiment** (the steering-mandated first experiment, on 1,771 ambiguous cosets):
  - **Parity questions:** 3 observations / 3 bits / 1 round — **meets the ⌈log₂6⌉ = 3-bit information floor**, non-adaptively. *(Oracle model now explicit — CV-ORACLE: the answers are external observations of the hidden error; no branch information is computable from the received word alone.)*
  - **Coordinate-membership queries** *(renamed from "coordinate witnesses" per review)*: worst case 5 reveals — provably optimal *within its family*; the gap to 3 is structural, not adaptivity.
  - **Branch labels:** 0 observations / 3 bits, certificate-checked (77 ops column-loop / 10 byte-table) — the certificate proves **compatibility**, not truth: identifying the true branch needs an observation or a trusted label source (CV-ARMC).
  - **Lemma EIO (information-free queries):** parity questions on unions of tetrads carry **zero** information — verified exhaustively on all 10,626 cases.
- **Operational symmetry:** C₂₃ automorphism verified with order, inverse law, decoding equivariance, and sextet-partition invariance (scope = C₂₃ only; code automorphisms ≠ semantic equivalences).
- **Accuracy separation:** identical correctness across all systems for wt ≤ 4 — differences are geometry vs implementation, exactly as the corruption model predicts.

### The Sextet Mirror — paired negative-space system (addendum D1-M, 2026-10-10)

Responding to the steering question *"can we have the known Leech/Golay setup and at the same time a mirror of that setup to handle the 40-something % negative space?"* — yes, and the mirror was already latent in the certified structure. The carrier's **negative space** (1,771 of 4,096 cosets = the **ambiguous coset fraction 43.2373%** — uniform over syndromes or over all 2²⁴ words; under the wt ≤ 4 workload uniformly sampled it is 10,626/12,951 = **82.0477%**, and 100% at exactly wt-4 — CV-FRAC) is exactly the region whose six leaders form **sextets**: partitions of all 24 coordinates into six disjoint tetrads. The mirror makes that region a first-class system component — **no new geometry** (standing rule), only a re-presentation of certified structure, with a tangible test:

- **`mirror_benchmark.py`: 22/22 checks PASS** (pure 𝔽₂; no floats/random/numpy), with row-by-row cross-validation against the *delivered* D3 artifacts (`coset_catalog.csv`, `clarification_costs.csv`).
- **Certified atlas (new measurements):** the catalog **factorizes all C(24,4) = 10,626 four-subsets** into 1,771 partition-classes; octad-profile census per sextet **(4,4):15 · (3,1,1,1,1,1):384 · (2,2,2,2):360** (the 3+1+…+1 profile is a measured discovery, accounting exactly for the weight-6 content via 384 = 6×64); C₂₃ acts with **77 orbits × 23** (no fixed sextets) and coherent branch labels; the weight atlas is **uniform and palindromic** across all 1,771 cosets (w4:6, w6:64, w8:360, w10:960, w12:1316, …, w20:6) with mirror + unique regions summing to C(24,w) at every weight.
- **Costs:** base decode 75 ops (same routing as the carrier); the **structure layer costs zero stored bits** (derived from syndrome + catalog on demand); carrier encodings raw/combinatorial/factored = 357,424 / 251,164 / 121,881 bits; clarification 3 bits (floor-met).
- **Paired coverage:** primary (wt ≤ 3 unique) ⊔ mirror (wt = 4 sextet card) = all 4,096 cosets, disjoint — by covering radius 4 the pair handles *every* word of 𝔽₂²⁴; within the wt ≤ 4 model it returns a unique nearest candidate or the complete nearest-candidate set (6). Outside that model it can still miscorrect — a complete routing rule is not a complete correctness guarantee (CV-ARMC, CV-ADV).
- **GLM operational interface:** the **sextet card** — six labeled candidate completions + the ready 3-bit parity question set + an exact certificate — is the "ask, don't guess" pattern for dialogue systems, with the review-mandated caveat that **membership checking is not truth checking** (application pattern, DEF class; the semantic→constraint mapping layer remains the declared future work).
- Artifacts: `MirrorSpec_v1.pdf` (2-pp spec addendum; v2 with corrected protocol + oracle model), `mirror_benchmark.py`, `mirror_results.json`, `mirror_sextets.csv` (1,771 rows), `mirror_verification_log.txt`; ledger rows `M-*` in `claims.csv` + ledger addendum v1.1.

### Correction-and-validation pass (DS-3, 2026-10-11) — review-driven, before any D5 motion

The external review set the milestone: *"keep the Sextet Mirror, repair its information contract, and demonstrate one measured benefit over a conventional ambiguity list."* Executed in full (`mirror_headtohead.py`, **22/22 PASS**; 15 `CV-*` ledger rows; ledger addendum v1.2; both benchmarks regenerated — 26/26 + 22/22 — with delivered CSVs byte-identical):

- **Two defects found and fixed.** (1) *Touch accounting*: artifacts documented 9 coordinate touches while both delivered benchmarks implemented a 7-incidence matrix (labels {0..5}, 5 distinct sensor coordinates); (2) *detection asymmetry*: that codebook's excluded set {110,111} left two branches blind to single flipped answers (22.18% detection). **Corrected protocol v2** (now in both scripts): labels {1..6} on ascending canonical tetrads, excluded antipodal codes {0,7} — 9 mask-coordinate incidences on 6 distinct sensor coordinates, touches derived not hard-coded, selection unchanged 10,626/10,626, single-flip detection **exactly 1/3 uniform** across branches, double-flip 1/3, triple-flip 0 (silent antipodal swap j → 5−j), and both truncated-evidence patterns (all-zero, all-one answers) flagged as invalid codes.
- **Oracle contract specified** (CV-ORACLE): hidden object = the true error; answers = external observations of it (error-free by assumption); codebook agreed a priori, sextet-independent, derived per-sextet from the catalog (zero persistent bits). Information contract proved + verified: codeword-mask parity answers are coset invariants — zero branch information (generalizes Lemma EIO); non-codeword masks distinguish but are not computable from y. **No branch information is computable from the received word alone.**
- **Head-to-head vs an ordinary candidate-list decoder** (CV-H2H): identical candidates on all 4,096 cosets; identical 3-bit evidence; measured deltas — storage **+0 persistent bits** (derivation 63,756 ops one-time), certificate 77 ops (column-loop) / 10 (byte-table) + evidence update 13 ops per resolution, observations 0 → 3, communication 3 bits + O(1) codebook; with honest evidence the mirror returns **one checked candidate, correct 10,626/10,626**, where the list decoder still outputs 6. The measured benefit is **selection + consistency checking under a declared interface** — not an extension of the corruption guarantee.
- **Adversarial + beyond-model** (CV-ADV): wrong labels pass the certificate in 53,130/53,130 scenarios with 0 correct (membership ≠ truth); flips profiled exactly (above); wt 5..8 **exhaustive** (1,258,675 errors): truth-in-list **0**; wt-5 and wt-7 are 100% unique-path miscorrections; wt-8 has exactly 759 undetected errors (the octads); wt-6's wrong-6-list count 113,344 equals the mirror region's certified weight-6 content (M-ATLAS cross-check); honest out-of-model evidence is flagged inconsistent in 33,860/113,344 (wt-6) and 158,968/637,560 (wt-8) cases and silently misroutes in the rest.
- **Inherited claims closed** (CV-SPB, CV-A12, CV-DOM, CV-W2LPV, CV-C2B, CV-PA-*): sphere-packing wording fixed (G24 optimal, not perfect; slack 4096/2325); covariance restated output-typed with algebraic proof (D_cand(x+e) = x + D_cand(e)); frontier recomputed with materialisation charged — G⁻ = (121,881 bits, 2,110 weighted ops) vs G = (357,424 bits, 75 ops), **five points remain mutually non-dominated**; W2-LPV downgraded to "exact feasible vertex"; C2(b) downgraded to non-attainment-only (uniform deficit open); prior-art matrix cells corrected and regenerated as v2.
- Artifacts: `mirror_headtohead.py` + `headtohead_results.json` (design-track), `MirrorSpec_v2.pdf`, `PriorArt_Matrix_v2.pdf`, ledger addendum v1.2, `Void-Complex_Protocol_v1.md` (the negative-lattice push, specified — not yet executed).

### DS-packing executed (DS-4, 2026-10-11) — the void complex: Phases A–C of the Void-Complex Protocol

Operator approval ("Approved for DS-packing … collect the loose ends properly") opened the protocol's execution gate. Executed as `void_complex.py` — pure integer/Fraction, no floats, no randomness, no numpy, **43/43 checks PASS in one 80-second run** (17 `VP-*` ledger rows; ledger v1.3; protocol reissued v1.1 with the |M₂₄| erratum):

- **Phase A — embedding re-verified from scratch** (VP-EMBED): pure-integer HNF (det 2³⁷ → 2³⁶ by one odd generator: index-2), Gram even+integral, all 196,560 pool vectors lattice-distinct at norm 4, theta argument forcing a = −720 (no roots), Leech by CS uniqueness. **Full M₂₄ certified** (order 244,823,040, Schreier–Sims; the sourced Wikipedia generator triple preserves the chosen reciprocal-generator labeling — a recorded configuration decision, VP-CONFIG) plus the 2¹² diagonal sign group. The three pools are single Γ-orbits (VP-POOLS). All 23 sourced Niemeier extended diagrams derived from explicit roots with marks reproducing the sourced Coxeter numbers exactly (VP-DIAG).
- **Phase B — the deep-hole census** (VP-DEEP16, VP-A124, VP-FACES): all **16 invariant classes of midpoints of orthogonal minimal-vector pairs are deep points (φ² = 16 = R² exactly)**. Two of them (AA, CC0) are **certified A₁²⁴-type deep-hole vertices**: nearest rank 24, 48 nearest lattice points (46 minimal in 23 antipodal pairs + {0, 2c}), the nearest-point diagram isomorphic to the sourced Ã₁²⁴ (24 double edges, distance convention √8), and the **per-component mark identity exact** — the study's first machine-certified Euclidean geometry. The other 14 sit on measured deep-skeleton faces (ranks 8/12/17 ⇒ face dims 16/12/7); two further rank-24 vertices (AB, CBout) have a 25-point frame+affine nearest set whose diagram does not match the sourced A₂₄/D₂₄ cycles — registered open (needs the SPLAG Ch. 25 convention text; C2(b) lesson). Shell identity: P(−8 pairs) = 9,258,762,240 = 552 × 16,773,120 — the norm-48 pair representation is complete (VP-SHELL).
- **Phase C — the map tests** (VP-BRIDGE, VP-M1..M3, VP-H3TRANS): the naive coset bridge is a **certified NULL** (the octad-vector classes span rank 23 in Lx/2Lx, not the 12-dim code; 2,048/4,096 codewords inside). **M1 (leader lifts): null** — none reaches depth 16. **M2 (orbit alignment): positive** — the deep-hole classes' M₂₄-syndrome-orbits split exactly into the ambiguity census: **7 classes have orbits equal to the 1,771 sextet classes (full containment — the half-lattice cosets of those deep holes ARE the six-way-ambiguity cosets)**, and 9 land in the 2,024 wt-3 orbit; the A₁²⁴ vertex type occurs in **both** alignments through distinct Γ-orbits (AA → wt-3, CC0 → sextet). **M3**: the sextet's 15 union octads sit at φ² = 8 = R²/2 — half-depth skeleton points, not holes. M₂₄ is transitive on the 1,771 sextet classes; census equivariance verified under generators.
- **Erratum:** protocol v1's |M₂₄| = 311,351,040 corrected to 244,823,040 (VP-ERRM24); protocol v1.1 issued.
- **Interpretation guard (unchanged):** the M2 alignment is a measured coset correspondence for specific classes — not an identity of structures, not a recovery mechanism; the mirror's 3-bit evidence contract remains the operational channel.
- Artifacts: `void_complex.py`, `void_complex_results.json` (43/43), `void_complex_verification_log.txt`, `void_hole_candidates.csv`, `Void-Complex_Protocol_v1.md` → v1.1, ledger v1.3, claims.csv 80 rows.

### Census correction pass (2026-10-11, CP-* rows) — the b-pool erratum, the parity law, AB/CBout closed

Operator direction: *"extend the census to the remaining 22 sourced types (machinery delivered), and source the SPLAG Ch. 25 diagram convention to reconcile the AB/CBout 25-nearest vertex."* The correction pass ran **before** any extension and found a real defect:

- **The defect (CP-ERRB):** the delivered census's b-pool inner-product formula used coefficient 2 where the exact value is 4 (valid only when X[i₀]=0). At the AB probe it mismatches direct dots on **98,304/196,560** minimal vectors (the whole b-pool); the corrected form matches 196,560/196,560. Count-only validation could not see it; AA/CC0 were unaffected (b-free boundaries), so the DS-4 A₁²⁴ certifications stand.
- **The parity law (CP-PAR):** for a half-lattice deep center (X ∈ Lx, ‖X‖²=64), the minimal boundary B(X) is closed under the fixed-point-free involution v ↦ X−v, so |B| is even; the nearest set is exactly {0, X} ∪ B(X) (norm-48 nearest points impossible in Lx); nearest_total = 2+|B| even; doubles = 1+|B|/2. The delivered AB/CBout rows (23/25/1) violated all three — internally inconsistent data, not new geometry.
- **The corrected census (CP-RE16):** **all 16 of 16** d=2 classes are rank-24 A₁²⁴-type deep-hole vertices (|B|=46, nearest 48, doubles 24, exact Ã₁²⁴ iso + mark identity) — sixteen certified vertices where DS-4 banked two, and **the AB/CBout "25-nearest unmatched" anomaly is dissolved** (artifact; no Ch. 25 lookup needed). 14 of 16 delivered rows corrected in `census23_candidates.csv`; the DS-4 artifacts preserved as the erratum's "before" state. Downstream note: the VP-M2 syndrome-orbit facts (F₂ data) are unchanged, but the 16 classes are now all known to be A₁²⁴-type — the "both alignments" statement survives with that reading.
- **Scoping the 22 (CP-CONV):** every deep-hole center is v = X/n with X ∈ Lx, ‖X‖²=16n², clearance²=16 ⟺ dist²(X, nLx)=16n²; the sourced hole convention is Cartan = 2 − d²/R²; Borcherds' R=2√2 vs our R=√2 is pure scale. The remaining 22 types have **n > 2** (non-half-lattice centers; cf. Borcherds' remark that A₂¹² has no half-lattice deep hole) — the d=2 family cannot reach them.
- **Sourcing (CP-SRC):** SPLAG 3rd ed. Ch. 25 = "The Cellular Structure of the Leech Lattice" (in-hand 3rd-edition booklet p. 35, incl. the Fig. 25.1 p. 520 shaded-node erratum); Ch. 23 = the covering-radius chapter; Borcherds Cor 2.7.2 sourced in full text. The booklet does not contain Ch. 25's figure text — convention details cited-not-reproduced (DEF).
- **Engine delivered, constructions open (CP-FR):** `census_frames.py` realizes frames at general scale n (exact Cartan target Gram, hyperplane pools, enforced per-component mark sums with last-node solving, verification at scale n + exact iso + marks). The A₂¹² pilot did not converge within the rung budget; the 22 constructions remain **open** with the machinery delivered — no negative claim.
- Artifacts: `census_base.py`, `census_frames.py` (in scripts/design-track/), `census23_audit.json`, `census23_log.txt`, `census23_candidates.csv`, `census23_frames_log.txt`; claims.csv 86 rows; ledger v1.4; protocol v1.2.

---

## 7. Conjecture ledger (final paper state)

| Tag | Statement | Status |
|---|---|---|
| C† | Magic margin maximised at d = 24 | **FALSIFIED** — Ψ unbounded (Schmidt/Rogers c·d·2^(−d)); certified Q₃₂ crossing at d=32 |
| C†† | Packing geodesy dichotomy | **FALSIFIED** — (ℝⁿ, ℓ_∞) cube tiling counterexample |
| C2 | Density staircase rises at magic dimensions | **Refined** — empirically dead at best-known level; single riser 23→24 (+1.27%); dilemma = phantom record; C2(b) **downgraded 2026-10-11**: non-attainment of density 1 proved (tangent-arc), uniform optimal-density deficit NOT established — open (CV-C2B) |
| C3 | No free lunch (geometry pays somewhere) | **Alive, currency-declared** — radius/energy currencies survive, duality theorem gained; kill criterion re-aimed at step-p |
| C5 | Shannon self-design | **Alive, sharpened** — exact exchange rate 0.5·log₂(πe/6); converse re-aimed at bounding I(X;X+N) directly |
| C6 | Exceptional dimensions gate on geodesy | **Alive, re-scoped** — geodesy is *not* the gate; Korányi-kernel comparisons conditional on normalisation contract |
| C7 | Shape, not continuity | **Alive; performance half RESOLVED** — tiling is code-neutral |
| C8 | Minimal tiling cells (born Attack B) | **Born, floored in Attack E** — vol T ≥ 1/δ_d is a theorem (containment hypothesis); tightness open; six conditional graves |

---

## 8. The error record (institutional memory)

The study treats caught errors as results. All were fixed in print or in the ledger, with provenance.

**Script-caught (4):** Δ(E₈) convention (1/16 → π⁴/384 for packing density; centre density fixed to CS radius-one); Table 1 Δ₂₃ doubled (0.003808 → 0.001905, erratum); Attack-E Korányi group-law trap (naive 2·Im law fails triangle inequality; (1/2)·Im law pinned); coset/bookkeeping bugs in the Poisson gate (D₄ key n vs n²; E₈ dual shells λ=n not 4n).

**Review-caught:** geodesic headline withdrawn (midpoint-test proof); "one structured bit" witness accounting; SDP "degenerate ray" re-diagnosis; snowflake distance-set argument replaced; entropy/capacity separation; Table 1 upper endpoints (2^(d−1)·ζ terms); Vance authorship; C2(b) closed; envelope-crossing scoping; 0.5990 identified as upper-bound exponent. **DS-3 review pass (2026-10-11):** mirror touch accounting (documented 9, implemented 7 — fixed to the documented 9-touch design); Arm-A codebook detection asymmetry (two blind branches — fixed by antipodal excluded pair); M7d cross-checked a hard-coded touch constant instead of deriving it; "trust-free"/"never guesses" overclaims rewritten; 43.2373% presented as a scenario-space probability (now an ambiguous coset fraction with distribution-conditioned values); "matches the sphere-packing bound" overstated (G24 optimal, not perfect); G/G⁻ equal-latency display omitted materialisation; W2-LPV "exact optimum" → "exact feasible vertex"; C2(b) tangent-arc argument proves non-attainment only.

**Hunt-infrastructure (latent bugs found by exact arbitration):** kernel-from-RREF construction, coset packing, min-distance zero-word, membership transpose, sympy-HNF OOM; the "degenerate cancellation ray" = grid artifact (V(0)=1.276×10¹⁹, tripwire-fired); a G-grid sign flip **lost twice** to solver-escalation reverts before being permanently fixed with an empirical probe (sortie VI); mpf-vs-Fraction comparison silently killing seeds; a report-line crash silently terminating failed chunks; np.roots missing twin roots (replaced by exact Sturm isolation); float64 ceiling in the conic LP at m=19.

**Terminology corrections (mandated, in the ledger):** **W2-LPV** — exact reconstruction of a grid-LP vertex is *not* an arbitrary-precision SDP solve. **W2-CERTREP** — certifying a weaker bound is *not* reproducing the published certificate.

---

## 9. Deliverable map

```
download/
├── STUDY-OVERVIEW.md                  ← this document
├── Designed-Dimensions_Study.pdf      ← the paper, 52 pp, FROZEN (D5 gate)
├── Designed-Dimensions_landscape.png  ← exact-arithmetic render (3200×2140, 4 sheets, byte-reproducible PNG)
│
├── design-track/                      ← MAIN track (current)
│   ├── DesignSpec_v1.pdf              ← D1: 2-page design specification
│   ├── PriorArt_Matrix_v1.pdf         ← D2: prior-art matrix (6 families)
│   ├── golay_benchmark.py             ← D3: 26-anchor executable benchmark (pure 𝔽₂)
│   ├── results.json                   ← D3: machine-readable anchors + measured frontier
│   ├── coset_catalog.csv              ← D3: 4,096 cosets with leaders
│   ├── clarification_costs.csv        ← D3: 1,771 ambiguous cosets × three arms
│   ├── verification_log.txt           ← D3: full run log
│   ├── claims.csv                     ← D4: 80-row machine-readable ledger (D3/M-* + 15 CV-* + 17 VP-* void rows)
│   ├── PROVENANCE-LEDGER.md           ← D4: ledger narrative + evidence classes (v1.1 mirror + v1.2 correction + v1.3 void addenda)
│   ├── MirrorSpec_v1.pdf              ← D1-M: 2-pp paired negative-space system spec (superseded by v2)
│   ├── MirrorSpec_v2.pdf              ← DS-3: corrected protocol, oracle contract, head-to-head result (3 pp)
│   ├── PriorArt_Matrix_v2.pdf         ← DS-3: prior-art matrix with the 5 review corrections (landscape, 2 pp)
│   ├── mirror_benchmark.py            ← tangible test: 22/22 exact-𝔽₂ checks (corrected v2 Arm-A protocol)
│   ├── mirror_results.json            ← mirror checks, atlas, costs, distribution-conditioned fractions
│   ├── mirror_sextets.csv             ← 1,771 sextets: leaders, colex ranks, orbits, profiles
│   ├── mirror_verification_log.txt    ← full mirror run log
│   ├── mirror_headtohead.py           ← DS-3: head-to-head + adversarial suite (22/22 checks)
│   ├── headtohead_results.json        ← DS-3: audit, oracle contract, dominance recompute, beyond-model census
│   ├── void_complex.py                ← DS-4: the void complex executed (43/43 checks, pure integer)
│   ├── void_complex_results.json      ← DS-4: machine-readable hole census + map tests + bridge
│   ├── void_complex_verification_log.txt ← DS-4: full run log
│   ├── void_hole_candidates.csv       ← DS-4: the 16 deep-point classes with verdicts (pre-correction; see census23_candidates.csv)
│   ├── census23_audit.json            ← census pass: corrected records + erratum (CP-*)
│   ├── census23_candidates.csv        ← census pass: corrected 16-class table (all A1^24 vertices)
│   ├── census23_frames.json/.txt      ← census pass: frame-engine status for the 22 types (open)
│   └── Void-Complex_Protocol_v1.md    ← the negative-lattice push, protocol v1.1 (A–C executed)
│
├── golay_leech_certify.py             ← 60-check certified Golay/Leech chain
├── certification_report.txt           ← its full log
├── conjecture_attacks.py / attacks_report.txt        ← Attacks A–D computations
├── attack_e_certify.py / attack_e_report.txt        ← Attack E computations (42 checks)
├── phantom_sdp.py / phantom_hunt_report.txt         ← Sortie I pipeline + walls
├── SORTIE5_REPORT.md / sortie5_table.csv            ← free-omega flight
├── SORTIE6_REPORT.md / sortie6_table.csv            ← three-instrument rung
├── sortie4_pinned_raster.csv (733 cells) · sortie4_flip_locus.csv (111 witnesses) · sortie4_summary.json
├── phantom-hunt-certrep.zip            ← sealed sortie-II pipeline (30 files, sha256 manifest)
├── Designed-Dimensions_third-sortie.zip← sealed sortie-III package (81 files)
├── Phantom-Hunt_Certificate-Reproduction_Report.pdf
└── fig5_attacks.py · fig6_constants.py ← paper figure scripts

scripts/
├── phantom-hunt/    ← full W2 source tree (ph_core/ph_conic/ph_sdp/route_a_repair/...),
│                       ledgers (sortie3–6 .jsonl), certs/, logs/ — re-runnable
└── design-track/    ← benchmark + ledger builder
```

**Re-run entry points:**
- Benchmark: `python3 download/design-track/golay_benchmark.py` (exact integers; 26 anchors + three-system cross-validation).
- Hunt resume: `cd scripts/phantom-hunt/src && PH5_GRAM_FIRST=1 PH5_STRICT_B=1 PH_MP_DPS=60 timeout 570 python3 -u sortie6_rung.py --wall 500 --retry` (ledger skips completed tags).

---

## 10. Current state and next actions

**Main track (D5 unfrozen per operator direction this rung):**
1. D5 = the consolidated design-track paper (in assembly this rung): the spec, prior art, benchmark, mirror, correction pass, void complex, census correction.
2. Review of the census correction (CP-ERRB/CP-PAR/CP-RE16) — it supersedes 14 of the 16 delivered DS-4 Phase-B rows.
3. **D5 delivered**: `design-track/D5_Design_Track_Paper.pdf` (9 pp; tectonic; QA WARN-only with verified false positives) + `D5_cover.html` (editable cover source).
2. On sign-off, either (a) proceed to **D5** — the revised paper with Section 6 as its centre of gravity — or (b) extend the benchmark (the natural next experiment per the spec: full Pareto sweep with corruption level w as the swept axis).
3. Any new geometry or conjecture must first address a **measured** limitation.

**DS-packing (the void complex; approved and running):**
1. Close the remaining 22 deep-hole types: run `census_frames.py` to convergence (wider seed families / deeper pruning, or sourced center representatives) — the n > 2 scoping and the engine are delivered (CP-CONV, CP-FR). [AB/CBout is closed — CP-RE16.]
2. Optional: finer ⊥-pair class exhaustiveness (the 16 classes vs full Γ-orbit enumeration).
3. Optionally: extend the 284 shallow-hole-type census from the certified shallow points (χ_O measured at φ² = 8).
4. The M2 alignment (7 classes → the sextet cosets) is the first measured bridge between the Hamming ambiguity structure and the Euclidean void geometry; the natural question it earns: *which* Γ-invariant of a sextet picks out its aligned deep-hole class — a specified-map question like M1, answerable with the delivered machinery.

**W2 (paused; reopen on request):** the three named instruments are wired and the resume command above re-enters the hunt. The named next rungs (far-well endgame from exact dual columns; route-B seed-pruning ladder; d=23 pass-1 strictness; log-scaled far rows) are all on certified machinery.

**D5 (unfrozen this rung):** the operator signed off ("looks OK to me at this stage"); the paper is in assembly — it incorporates D1–D4, the DS-3 corrections, DS-4, and the census correction pass.

**Standing constraint for all future work:** exact ℚ arithmetic in every certified claim; no floats, no randomness, no rounding, no numpy on claim paths; evidence classes per the provenance ledger; "machine-checked" always subclassified (EXH / CERT / FORMAL).
