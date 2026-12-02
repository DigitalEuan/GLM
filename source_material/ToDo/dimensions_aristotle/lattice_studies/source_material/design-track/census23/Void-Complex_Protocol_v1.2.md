# Void-Complex Protocol v1.1 — the "negative-lattice" study, properly founded

**Status:** v1.2 (2026-10-11) — Phases A–C executed (DS-4, 43/43 checks) and the
Phase B census **corrected and extended** (census pass, CP-* rows: a real b-pool
coefficient defect found and fixed; all 16 d=2 classes re-certified as A₁²⁴-type
deep-hole vertices; the AB/CBout anomaly dissolved — see ledger v1.4).  The
remaining 22 types are scoped to non-half-lattice centers (n > 2) with the frame
engine delivered (CP-CONV, CP-FR).  Earlier status: v1.1 (DS-4).
Erratum applied: v1 stated |M₂₄| = 311,351,040; the correct order is
**244,823,040** = 2¹⁰·3³·5·7·11·23, certified here by Schreier–Sims (VP-GAMMA,
VP-ERRM24).  Headline executed results: 16 deep points measured exactly (φ² = 16),
two certified **A₁²⁴-type deep-hole vertices** with the full mark identity
(VP-A124), and the M₂₄-alignment: **7 of the 16 classes have syndrome orbits equal
to the 1,771 sextet classes exactly** — the six-way-ambiguity cosets correspond to
real geometric deep-hole cosets for those classes (VP-M2).  **Nothing here gates
D5; W2 remains paused.**  (v1 text preserved below; the executed deltas are marked
[EXECUTED v1.1] where they amend it.)

**Review alignment (adopted):** the external review's two-part structure is taken over
verbatim as the study design — (1) define and measure the Euclidean void complex of
Λ₂₄; (2) test a specified map from the 1,771 sextets to those geometric features —
with the explicit caveat that *"either outcome is useful; don't treat a visual
embedding of tetrads as evidence that the two structures coincide."*

---

## 0. What the 43.2373% is, and what it is not (CV-FRAC)

The figure 1,771/4,096 = 43.2373% is the **ambiguous coset fraction** of the extended
Golay code in 𝔽₂²⁴ — a census of finite Hamming-space cosets whose nearest-codeword
sets are six weight-4 errors (sextets). It is uniform over syndromes (and over all
2²⁴ received words, cosets being equal-size); under the bounded workload uniformly
sampled it is 10,626/12,951 = 82.0477%; at exactly wt-4 it is 100%; at wt ≤ 3 it is
0%. It is **not** a volume fraction between Euclidean spheres, and no statement in
this protocol may use it as one.

**Operational honesty (also CV-H2H):** the thing that already "picks up" the
ambiguous region is the clarification channel — the Sextet Mirror's 3-bit evidence
contract (floor-met, oracle-specified, adversarially profiled). A Euclidean void
study is explanatory geometry; it is **not** a recovery mechanism, and this protocol
claims no recovery gain from it.

## 1. Why a literal "negative lattice" on the Hamming side is impossible (proved, arithmetic)

The 1,771 deep-hole cosets live in the quotient group 𝔽₂²⁴/G₂₄ (order 4,096 = 2¹²).
If they formed a subgroup under the inherited addition, their number would divide
4,096 (Lagrange). But 1,771 = 7 · 11 · 23 is odd and greater than 1 — it does not
divide 2¹². **So the negative space is not a lattice under the inherited operation.**
Any lattice, order, or group structure on it would be a *new construction* — exactly
what the standing rule ("no new geometry unless it addresses a measured limitation")
permits only through this protocol's Part 2 map test, never by assertion.

## 2. Object 1 — the Euclidean void complex of Λ₂₄

**Embedding (already certified in-study).** Thread B's certificate chain
(`golay_leech_certify.py`, 60/60) builds Λ₂₄ exactly: HNF det 2³⁶ → unimodular, even,
196,560 distinct norm-4 vectors, θ_Λ = E₄³ − 720Δ, no roots → Λ₂₄ by
Conway–Sloane uniqueness. The coordinate model is integer/rational; **all arithmetic
stays in pure ℚ** (integer model, squared distances — no square roots, no floats, no
randomness, no numpy).

**Definitions.**
- *Clearance:* φ(x)² = min over lattice points λ of ‖x − λ‖² (exact rational values
  at rational probe points).
- *Hole center:* a local maximum of φ in a fundamental region — equivalently a vertex
  of the Voronoi cell (a rational point, being the solution of a rational linear
  system in the exact model).
- *Void complex:* hole representatives, their clearance values, their adjacency
  (shared Voronoi facets), and their symmetry orbits.

**Prior art to be sourced before any quantitative claim (the C2(b) lesson).** The
covering-radius and hole-classification theory of Λ₂₄ (Conway–Parker–Sloane line;
the 23 hole orbits) enters as **DEF-class literature anchors with explicit
references** — cited, not asserted. Any number the protocol uses from the literature
is either re-verified in exact ℚ at its orbit representatives or marked unverified.

**What gets measured (Phase B):** per hole type — representative coordinates,
clearance², degree (number of equidistant nearest lattice points), the isomorphism
type of the nearest-neighbor diagram, adjacency counts to other hole types, and the
orbit structure. Verification method: for each orbit representative, check its
Voronoi-vertex defining system and its neighbor diagram in exact ℚ.

## 3. Object 2 — the sextet → void map test

Candidate maps, each specified before testing (no map is "found" post hoc):

- **M1 (half-vector lift):** sextet S = {T₀,…,T₅} ↦ a canonical hole candidate built
  from S's coset (e.g. the point over the coset suggested by a chosen leader, at the
  scaling the certified embedding dictates). Test: is the image a hole center? Does
  the sextet's combinatorial data (octad profile (4,4):15 · (3,1,1,1,1,1):384 ·
  (2,2,2,2):360) predict the image's clearance/degree?
- **M2 (orbit alignment):** compute the sextet orbits under the code's automorphism
  group — exactly, by permutation-orbit enumeration with generated generators
  (operationalized today: C₂₃ with 77 orbits × 23; extending to full M₂₄ generation
  is part of this protocol; |M₂₄| = 244,823,040 as a literature anchor; corrected from v1's 311,351,040 per the erratum above). Compare the
  orbit decomposition against the hole-orbit decomposition of Object 1. An
  equivariant map must send orbits into orbits: **if the two orbit decompositions
  are incompatible (e.g. no dimension-preserving assignment), no symmetry-equivariant
  map exists — a clean, exactly certified null result.**
- **M3 (predictive test):** does sextet structure predict void connectivity
  ("pointy voids with linked arms")? Exact census comparison — no statistical
  sampling, no randomness.

**Success / null criteria.** The map *exists* (as a theorem-grade statement) only if
it is (i) exactly defined, (ii) symmetry-equivariant on the computed orbits, and
(iii) predictive in the M3 census. If any part fails, the null result is recorded in
the ledger (tags VP-*), and the conclusion stands exactly as the review framed it:
the Sextet Mirror remains a certified combinatorial ambiguity system, and the Leech
void study is a separate geometry — not a hidden identity.

## 4. Non-goals and anti-claims

1. No claim that 43.2373% (or 82.0477%) measures Euclidean volume.
2. No subgroup/lattice claim on the 1,771 cosets (impossible, §1).
3. No recovery-mechanism claim: the operational recovery channel is evidence bits
   (the mirror), not geometry.
4. No visualization-based evidence; renderings may illustrate, never prove.
5. No new conjecture entries without a measured-limitation link (this protocol is
   the link: the operator-commissioned negative-lattice direction + the review's
   void-complex proposal).
6. No floats, no randomness, no numpy; percentages by integer long division.

## 5. Execution plan and cost anchors

| Phase | Content | Anchor / feasibility | Status |
|---|---|---|---|
| A | Re-verify the certified embedding chain (196,560 min vectors, det 2³⁶, evenness) on the integer model; fix the exact coordinate convention used by all later phases | 60/60 chain exists (`golay_leech_certify.py`) | **done (VP-EMBED)** |
| B | Hole representatives: clearances², degrees, neighbor diagrams, adjacency — exact ℚ, orbit representatives only (per the sourced classification; count re-verified, not trusted) | rational linear systems; 23-ish orbit reps (count to be re-derived) | **corrected + extended: 16/16 d=2 classes are A₁²⁴-type rank-24 vertices (census erratum fixed, CP-ERRB/CP-RE16); the other 22 types scoped to n>2 centers, frame engine delivered, constructions open (CP-CONV, CP-FR)** |
| C | Sextet orbits under full M₂₄ (exact permutation machinery); map tests M1–M3; ledger verdict | orbit code exists for C₂₃; M₂₄ generators to be built and order-verified against the literature anchor | **done: M24 certified (244,823,040), transitive on the 1,771 sextets; M1 null, M2 positive alignment, M3 half-depth census (VP-M1..M3, VP-H3TRANS)** |

[EXECUTED v1.1] Deliverables banked: `void_complex.py`, `void_complex_results.json`
(43/43 checks), `void_complex_verification_log.txt`, `void_hole_candidates.csv`,
17 VP-* ledger rows, ledger v1.3.  Configuration decision recorded (VP-CONFIG):
the certified integer model with the reciprocal cyclic generator, chosen because
the sourced Wikipedia M₂₄ generator triple preserves exactly that labeling.

Deliverables on completion: `void_complex_results.json` + a verification log, ledger
rows VP-* in `claims.csv`, and either a sourced map theorem or a certified null
result — both recorded as study outcomes.

## 6. Immediate next step

Phase A (embedding re-verification on the integer model) is executable immediately
and reuses certified machinery; Phases B–C start after the operator reviews this
protocol, in keeping with the review's milestone ordering (correction-and-validation
first — done; new geometry only through this gate).
