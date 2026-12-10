# Summary of changes for run 1f18daa0-97a8-464e-9168-0c26cc52cd4a
## New `ubp_unified_v5.py` — version 5.5.0, "audit-aligned"

The refined script is at `scripts/ubp_unified_v5.py`. The original is untouched at `archive/data/ubp_unified_v5.py` for comparison.

**Compatibility, verified rather than assumed.** Same file name, same public API, same CLI. I compared the two files name by name: no public class, method, function or module-level constant was removed (69 were added). All existing flags (`--test --run --calibrate --leech --monster --bw --physics --triad --demo --output`) were exercised and behave as before; the full suite passes 196/196 checks (143 original + 53 new) and `--test` still exits non-zero on failure.

**What the new version adds** — a Part 2B "audit layer" that carries this study's results into the code. Every number in it is recomputed in exact rational arithmetic and checked against the interval the corresponding Lean proof certifies, so the script and the proofs cannot drift apart silently:

- `AuditLedger` — the claim-by-claim ledger (13 verified / 15 corrected / 3 open / 8 not-mathematics), queryable by id or group.
- `VerifiedSeeds` — π, φ, e, ℳ, hull, w, L, Y as exact fractions, each checked against its certified interval; `alternative_hulls()` shows that reading 13 out of the seeds is a choice of monomial (πe/φ→5, πφ²e→22, πφe²→37).
- `LeagueFormulas` — the League 1–4 formulas with their audited relative errors, plus the corrections: the misprinted rank-1 factorisation, the "second order" terms that are linear because w = 13L, the ρ_Λ error being 0.4037 % rather than 0.17 %, the two muon analogues that replace the unreproducible 22.9 %, and the rank-3 coefficient search confirming 31/11 optimal for denominators ≤ 8000.
- `EvidenceLedger` — the bit-score table: the α⁻¹ agreement scores 0.23 bits ("not evidence"), the muon 3.33, the proton 1.93–2.00. `--physics` now prints this under the atlas, and `get_ultimate_predictions()` returns it in an additive `evidence` block (skip `NON_PARTICLE_KEYS` when iterating).
- `PackingAnalysis`, `SeedProvenance`, `GolayStability` — 23 is forced and 24 is a parity extension; the seed layer placement, φ-stretch-not-shear and plastic-number corrections; and the League-2 results in audited form (all 2325 weight-≤3 patterns corrected, the weight-4 decoding boundary, the 12-flip Class-B threshold).
- `GolayCodeEngine` gains a genuine minimum-distance decoder (`nearest_codeword`, `decode_complete`, `is_codeword`, `COVERING_RADIUS`), while `snap_to_codeword` keeps its old behaviour and is now documented as the bounded-distance corrector it is. `LeechLatticeEngine.kissing_sqrt_report()` records that 196560 is not a perfect square. A duplicated block in the particle-physics constructor was removed. New flags `--audit` and `--evidence`; the JSON and markdown run reports now include an audit section.

**The list of what doesn't fit in** is `docs/V5_EXCLUSIONS.md`: the fourteen claims that are wrong and how the corrected version is computed instead; the three that are open mathematics and are recorded but never relied on; the eight that are interpretation rather than mathematics; three figures in the source material that cannot be reproduced at all; the code paths kept for compatibility but quarantined (float prototypes, the unbound QFT/Verlinde stubs, the uninstalled router, the provisional Ω_k); the deliberate non-changes; and one convention caveat (the script and the Lean development use different Golay bit orderings, so pattern-naming integers are not transferable — witnesses are constructed in the script's own coordinates).

`scripts/README.md` is the usage guide, and the top-level `README.md` now links both. No Lean sources were modified. All work is committed and pushed.


# Summary of changes for run 86cd4513-e169-47d6-adfb-0abaef672b9b
The new sub-study is complete and lives in `Projection/` (Lean namespace `UBPProjection`), wired into the build via `lakefile.toml`. The whole project builds cleanly (`lake build`, 8072 jobs, no errors, no warnings from these files), contains no `sorry`, and adds no axioms — the `#print axioms` audit at the end of `Projection/All.lean` shows every headline theorem depending only on `propext`, `Classical.choice`, `Quot.sound`.

**Modules, in the order the graded cost model recommends** (the cost/benefit table is in `Projection/README.md`):

1. `Layers.lean` — the headline. Eigenvalues of a finite-order linear map are roots of unity; traces of finite-order matrices are algebraic; hence no finite symmetry group acting linearly on a lattice can produce a transcendental invariant. Two unconditional lattice-level corollaries (`lattice_character_ne_pi`, `lattice_character_ne_e`) put "π and e cannot come from Layer 1" on the board as theorems, with transcendence carried as an explicit hypothesis only where genuinely needed. φ, by contrast, is native: it is `2cos(π/5)`, the trace of an order-10 rotation, and equals ζ + ζ⁻¹ in a cyclotomic field. The correction is formalised too: φ is *never* an eigenvalue of a finite-order map, so it enters as a character/trace value, not an eigenvalue of Co₀.
2. `OneParameter.lean` — the three motion types: rotation with π as the generator of the period lattice (`cos x = 1 ↔ x ∈ 2πℤ`) and an infinite fibre; shear with eigenvalue 1 and polynomial growth, contrasted with the Fibonacci matrix, whose eigenvalue is φ with exponential growth (so φ *stretches*, it does not shear — this correction is proved, not asserted); e as the time-1 value of the identity flow, with fibre ℝ.
3. `Fibre.lean` — the projection/fibre formalism: trace is a class function with infinite fibres, two same-trace integer shears that are not conjugate, the floor fibre over 13 is the interval [13,14), and three genuinely different exponent monomials (πφe, πφ³, π⁴/e²) all have hull 13. "Run 13 backwards" is therefore provably impossible.
4. `Cheapest.lean` — φ is the smallest quadratic Pisot number (finite case analysis), the plastic number is a strictly smaller Pisot number of degree 3 (so φ is cheapest in dimension 2, not absolutely), and φ is badly approximable / not Liouville — the packing-relevant property, kept distinct from self-similarity.
5. `Cost.lean` — the NRCI ladder 8/(8+n) is independent of Q, so Q is a gauge choice and not an observable; a `GradedCost` structure with monotonicity; and a word-metric shortcut/distortion theorem for the step set {±1, ±13}.
6. `Surprisal.lean` — the bit-score ledger: α⁻¹ scores under 1 bit, the proton fit 2–3 bits, the muon fit 3–4 bits, wrapping the previously proved fit-capacity bounds, plus the general statement that doubling the candidate family costs exactly one bit.
7. `Independence.lean` (appendix) — the trdeg ℚ(π,e) question has exactly two branches and no third; each is formalised conditionally. If π·e is transcendental, the monad, wobble and leakage are all irrational; conversely a rational monad *forces* π·e to be algebraic, so the framework's independence claim and a rational ℳ cannot both hold.

**Documentation:** `Projection/README.md` gives the short answer, the graded cost model table, the directory layout, build instructions and method notes; `Projection/FINDINGS.md` lists every finding with a verdict tag, and states up front what is out of reach — algebraic independence of π and e, any necessity claim about modelling choices (sufficiency is provable, necessity never is), the full icosian construction of the Leech lattice (the ℤ[φ]-module statement is available as a hypothesis), and anything treating "meaning", "Time" or "resonance" as physics rather than as defined cost functions. The top-level `README.md` links to the new sub-study.

All work is committed and pushed.

# Summary of changes for run 689e6b6a-0bd1-44d5-aa00-bf5e34c28b14
## A first-principles sub-study of UBP — new directory `FirstPrinciples/`

I added a self-contained sub-study that starts from the framework's own logical beginning — *there is a binary distinction and it can be toggled* — and works forward, asking at each step what is **forced**, what is **chosen**, and what has to be brought in **from outside**. Everything is machine-checked: the whole directory builds with `lake build`, contains no `sorry`, adds no axiom, and every headline theorem depends only on Lean's three standard axioms (audited by the `#print axioms` block in `FirstPrinciples/Findings.lean`).

**The clear list you asked for is `FirstPrinciples/FINDINGS.md`** — 37 findings in order (FP-1 … FP-35 plus two refinements), each with a one-line statement, the Lean theorem name, and a verdict tag (Forced / Derived / Input / Chosen / Generic / Not evidence / Open), followed by 2 bridges to the parent audit and 3 explicitly open items. `FirstPrinciples/README.md` is the accompanying guide (short answer, layout, build instructions, method notes).

### What the chain establishes

**Stages 0–2 are genuinely first-principles and genuinely work.** From "there is a distinction" alone: two states is minimal and universal; `n` cells give exactly `2ⁿ` states; the toggle is the only non-trivial reversible unary operation; any ring on a two-element carrier is `ZMod 2`; the state space is `(ZMod 2)ⁿ`, and its commutativity is a *theorem* (every self-inverse group is abelian). Toggle count is then the substrate's metric, unique decoding inside radius `t` needs minimum distance `2t+1`, and an even minimum distance always leaves an ambiguous state. Counting Hamming balls gives the sphere-packing bound (proved for arbitrary length, radius and code), whose equality case for three-error correction **picks out lengths 7 and 23 and no others in the range 4 ≤ n ≤ 2000** — an exhaustive kernel-checked search, no native evaluation. At length 24 the same code leaves over 43 % of the space uncovered; the 23 → 24 step is proved in general (parity extension raises an odd minimum distance by exactly one, 7 → 8) but by the radius result it adds detection, never correction. So the number the substrate forces is **23**; 24 is a self-duality preference.

**Stage 3 is where first principles stop.** Everything the combinatorial stages produce is an integer, and each seed is irrational, so no seed is a ratio of substrate counts: π, φ, e are an **independent input**, not a consequence of the binary principle. Each is nevertheless forced by the rôle it is given (φ the unique positive solution of `x² = x+1`, π the least positive zero of sine, e the unique base with unit growth rate at 0), and the three split further: φ is algebraic and so reachable by root extraction, while π and e are reachable by no algebraic operation (conditional on Lindemann/Hermite, carried as hypotheses). The step that multiplies them into `ℳ = πφe` and reads off 13 is a free choice — `⌊πe/φ⌋ = 5`, `⌊πφ²e⌋ = 22`, `⌊πφe²⌋ = 37` are equally available.

**Stage 4 measures the evidence** (new, and the most consequential part). A formula "integer + multiple of a small constant" is an arithmetic progression, and a progression of spacing `s` lands within `s/2` of *any* target. Applied to the three headline fits, and compared against the parent study's own verified accuracies:

| fit | generic guarantee (holds for *every* target in range) | achieved | ratio |
|---|---|---|---|
| `α⁻¹ = 137 + L` | `2.3×10⁻⁴` | `1.96×10⁻⁴` | `< 1.2×` |
| `m_μ/m_e = 169/w` | `2.97×10⁻³` | `2.94×10⁻⁴` | between 10× and 11× |
| `m_p/m_e = 1836 + 2Lσ` | `1.5×10⁻⁶` | `3.74×10⁻⁷` | between 4× and 5× |

So the fine-structure agreement carries essentially no evidential weight, the muon fit is worth about one decimal digit, the proton fit about a factor four. The general statement is also proved: a family of `N` candidate predictions matches only a target set of Lebesgue measure `≤ 2Nδ`. **Stage 5** disposes of the decorative arithmetic: `3, 6, 9` is one number counted three ways and holds of any three-element set, and 24 has eight divisors and half a dozen equally simple decompositions.

### Repository changes

- New directory `FirstPrinciples/` with `Distinction.lean`, `Distance.lean`, `Packing.lean`, `Seeds.lean`, `FitCapacity.lean`, `Triad.lean`, `Findings.lean`, plus `README.md` and `FINDINGS.md`.
- Registered as a Lean library in `lakefile.toml` and added to the default build targets.
- The top-level `README.md` now links the sub-study; `ARISTOTLE_SUMMARY.md` was left untouched, and nothing in the existing audit was modified except to be reused (the sub-study imports the parent's enclosure arithmetic and verified constants rather than duplicating them).

All work is committed and pushed.


# Summary of changes for run fe6bc88a-67b8-4451-90f6-77e808da5fb0
The UBP constants study is now a complete, self-contained, machine-checked repository. Everything builds with `lake build`, contains no `sorry` and no new `axiom`, and every headline result depends only on Lean's three standard axioms (audited by the `#print axioms` block in `UBP/All.lean`).

**Completed in this session**

1. **`docs/VERDICTS.md` — the claim-by-claim ledger** you asked for. Every claim of the study and of the five reports is placed in exactly one of four groups: **A Verified** (proved, with the theorem named), **B Corrected** (the study's version is wrong; the corrected version is proved), **C Open** (genuine mathematics nobody can prove today, plus two classical theorems the pinned Mathlib does not carry, used only as explicit hypotheses), **D Not mathematics** (interpretation, naming, physical reading).

2. **A full `README.md`**: headline outcome, repository layout, build/reproduction instructions, an explanation of the verified interval-arithmetic method used for every numerical claim, a table of the vendored modules (including `GLM3.lean`, whose `Λ/2Λ` census, `M₂₄` orbit–stabiliser count and Griess ledger the audit re-uses), a reading guide, and credits/provenance. The original upload, reports, scripts and Lean data files are preserved unmodified under `archive/`.

3. **New formalisation, `UBP/League2.lean`** — League 2 had no audit module. Proved: `[1]²⁴` is a Golay codeword; **every** error pattern of weight ≤ 3 is decoded back to it (the report's "crossing rate 0 %", proved universally rather than sampled); Class-B matter states require **at least 12 flipped bits**, and 12 suffice — the exact `k = 12` threshold; the NRCI coherence horizon separates Class C (0.4913) from Class B (0.6204). It also corrects the report's `k = 4` row: some weight-4 patterns escape to weight-16 states, others are still corrected back.

4. **New formalisation, `UBP/OpenQuestions.lean`** — the League-1 follow-up report. The rank-2 residual and implied `c₃ = 1.0128×10⁻⁴` are verified; the `31/11` substitution checks (`e` is 18,861× worse, `w+2` is 112.6× worse, `9/11 − w = 6.0159×10⁻⁴`) are verified; and **the optimality of the coefficient `31/11` is proved for all rationals of denominator ≤ 8000**, where the report had brute-forced only ≤ 200 — the formula is affine in the coefficient, so the result follows structurally rather than by search.

5. **Extra corrections proved in `UBP/Monodromy.lean`**: `π = |Im(log(−1))|`, and the fact that the monodromy increment of `exp(z)·log(z)·φ` is `2πi·φ·exp z`, a function of the base point — the quoted constant `2πi·e·φ` is only its value at `z = 1`, so the seed `e` enters through the base point, not the branch cut.

**Where the study stands after the audit**

- Verified: every quoted accuracy for `1/α`, the four mass ratios, `ρ_Λ` and the seed-replacement table; `⌊πφe⌋ = 13`; the monodromy identity and winding integral; the Golay/Leech structural arithmetic; the League-2 results (in stronger form than the report); irrationality of all three seeds, with `e` proved from scratch.
- Corrected: ten specific errors (B1–B10), including a misprinted factorisation, a "second-order" term that is actually linear because `w = 13L`, a League-3 error figure off by 2.3× (a dex residual printed as a percentage), a wrong hull claim, `√196560 = 443` for a non-square, an unreproducible "22.9 %" figure, and the base-point-dependent monodromy increment.
- Not provable: the minimality/necessity argument, which needs the algebraic independence of `π` and `e` — an open problem, which also leaves the irrationality of `ℳ`, `w`, `L` open.
- Not mathematics: the "structural, not fitted" attribution, the "zero free parameters" description of the fitted refinements, and the physical vocabulary throughout.

All work is committed and pushed.