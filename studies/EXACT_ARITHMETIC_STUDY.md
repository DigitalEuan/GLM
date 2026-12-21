# exact arithmetic study — intake study (draft)

## Tier 0 — the coarse read

**Question.** Does the supplied item `exact_arithmetic_study` help the GLM as it offers, once its tests pass, its finite claims are proved in Lean and its help is measured?

**Verdict.** Its tests pass where it stands — the 250-step battery and the round-trip control — its pre-registration is written, and the six claims of §5 are written in `RequestProject/GLM/ExactArithmetic.lean`, pass the static check, and carry a package test that agrees with the exact engine on all 15 cases. The help it gives is measured in §8 — the exact route certifies 9 of 9 decisions and gets none wrong, the binary64 control is right once — and the GLM now answers the nine through the `dynamics` query kind of §9 — announced in `SYSTEM.md` and `DIGEST.md` and answered as `report dynamics`, which re-reads the four battery decisions and four parameter sets the battery never ran — so I3 is met. The build that would make its Lean verified, and the four pre-existing failures I4 counts, are what this study does not claim.

**Deciding figure.** Taken 6 December 2026 against the bars §3 fixed: on the nine discrete decisions of §4 the exact route certifies 9 of 9 and gets none wrong, the binary64 control on the same decimal-string inputs is right once (the dyadic control, decision 7), and the GLM without the item answers 0 of 9 — all three bars met. The item's 250-step battery, re-run from the supplied files, also reproduces its stored `results/results_250/summary.json` case for case, 15 of 15.

**Recomputed by.** `glm_universal.reasoning.exact_arithmetic_study.report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 5 December 2026 by `python3 -m glm_universal.intake scaffold exact_arithmetic_study` (directive D22). Last altered 6 December 2026: §§1–6 written before any module of the round exists — what is taken and what is left, the item's own nine questions, the marks with I3's figure, control and bar fixed, the battery, the controls and the Lean obligations — while the item's supplied files were read and its 250-step battery re-run. The 250-step table of §4 had been read when I3's bars were written (as the cent-wheels study's §0 admits the same of rule R); the bars are what the later measurement must meet, not results. §8 is not yet taken.*

*Last altered 6 December 2026 (the Lean round): `RequestProject/GLM/ExactArithmetic.lean` written for the six claims of §5 and imported by `AxiomAuditAll.lean`, `lean_check` passing, so the record stands at *Lean written*; the verdict, §0, §5, §7 and §8 brought level, and the package test of §5 named as still owed.*

*Last altered 6 December 2026 (the engine moved into the package): the exact engine the §5 test had carried — the fifteen cases, the five domain steps, the denominator book and the run — is `glm_universal/reasoning/exact_arithmetic.py`, so the §8 measurement and the query kind that will serve it take one copy; the test now checks that engine against the supplied run instead of holding a second one, 20 tests passing.*

*Last altered 6 December 2026 (the §5 package test, and a review of the Lean file): `RequestProject/GLM/ExactArithmetic.lean` reviewed against Mathlib's own lemma names — the unused step lemma and two hand-rolled coprime lemmas cut, `gd_threshold` corrected to read the lower bound the proof needs, and the three `rfl` base cases replaced, since `1 * x₀` is not definitionally `x₀` on `ℚ` — and the package test written: `glm_universal/tests/test_exact_arithmetic.py` reads the file's statements and agrees with the exact engine on the windows of all 15 cases, 20 tests passing. The record stays at *Lean written*: the build is still the owner's.*

*Last altered 6 December 2026 (the query kind): the `dynamics` kind written — §4's nine questions parsed and answered from the engine, six evaluation cases passing, and the GLM answering nine of nine where its baseline was none (§9).*

*Last altered 6 December 2026 (the §8 measurement): I3 taken — the nine decisions of §4 answered by the exact engine, the binary64 control and the GLM, all three bars met (9 of 9 certified and none wrong, binary64 right once, GLM 0 of 9) — with the three findings it records (the item's denominator flag is a non-decrease flag; the float replicator absorbs at step 1058, outside the battery; the query kind is the next round's work) and I4's four pre-existing failures stated rather than waved through. `reasoning/exact_arithmetic.py` simplified where the shared engine made the test's own copy unnecessary.*

*Last altered 15 December 2026 (Phase 294: §11 -- the exact dynamics cases extended into reusable templates, with the Hénon template record-only and a fate refusal, and the declared 10-case benchmark met at 10 of 10 exact, 0 wrong).*

## 0. What this document is

A **pre-registration** for the intake of one supplied item, at the stage the item's tests pass, its finite claims are proved in Lean and its help is measured against the bars fixed here. The package now holds the engine (`reasoning/exact_arithmetic.py`) and the measurement (`reasoning/exact_arithmetic_study.py`); §8 is the measurement, and the build that would make the Lean verified (I2) is the owner's.

The item is [`source_material/ToDo/exact_arithmetic_study`](../source_material/ToDo/exact_arithmetic_study) (kind: full study); its record is `exact_arithmetic_study` in [`source_material/INTAKE.yaml`](../source_material/INTAKE.yaml), where it stands at *Lean written*: the two scripts named in I1 pass there, and the six claims of §5 are written in `RequestProject/GLM/ExactArithmetic.lean` and pass `python3 -m glm_universal.lean_check`. The item is the owner's *Exact-Arithmetic Visibility Study* (2026-12-02): a protocol, a five-domain battery under a written pre-registration, a control report, a discovery ledger and an independent second-language implementation. This round takes its exact instruments and its decisions; §1 says what it leaves.

## 1. What the item offers, and what is taken from it

exact arithmetic as evidence rather than as more digits: division histories as geometric traces, where an exact quotient exists and where a float or a rational approximation must be refused; the exact stability threshold eta = 2/a, the conservation identity of the telescoping correction, the replicator odds law and denominator-growth certificates, over 12 cases x 6 semantics under a pre-registration, with controls, an independent JS check and a stated limit (no finite precision certifies a basin decision past its horizon)

**Taken in this round**, as the evidence it is:

* **The protocol** (`aep/ABSOLUTE_EXACTNESS_PROTOCOL.txt`): a quantity is kept as its generating *process* — a rational, an expression, a certificate — and never as a materialised expansion, and every discrete question (zero, sign, regime, absorption, activation, periodicity) is answered by an exact or a certified route. The item's own test of that rule is D9: the round-trip `(n/d)·d = n` holds for an exact rational and fails for every materialised representation tried (decimal at 25, 50 or 100 digits fails 4–5 of the 10 pairs; float64 fails 1 of 10; float16 2 of 10).
* **Four exact instruments**, stated as claims the GLM's already-float-free engine can be asked to carry: the stability threshold `η = 2/a` with the multiplier law `x_t = (1 − ηa)^t x_0`; the replicator odds law `odds_t = odds_0 (f_1/f_2)^t` with the strict invariance `0 < x_t < 1`; the telescoping conservation identity of the piecewise-affine corrected diffusion, `Σu_{t+1} = Σu_t` identically; and the denominator-growth aperiodicity certificate with its cost boundary (+2 denominator bits per step on a quadratic update, ≈4 per step on the item's affine one, both measured).
* **The confirmatory battery** (`exact_arithmetic_study.py`, the supplied `results/results_250` and `results/results_2000`, `controls.py`, `roundtrip_battery.py`): the answers §4's decisions are read from, re-run from the supplied files. Note a counting slip in the item: `PREREGISTRATION.md` says 12 cases and lists 14; the runner's 250-step summary holds 15 (`gd_G-thresh-1e40` runs beyond the list). This study counts what the runner runs: **15**.
* **The item's two later document notes** (its `README.md`, items 4 and 6, added by the owner 6 December 2026): `Architectural_and_Mathematical_Findings_v2_001.txt`, where every claim of the v1 architectural note was recomputed from scratch in exact integer/rational arithmetic — the Rump polynomial's exact `−54767/66192`, the von Staudt–Clausen primes of `ζ(1−2k)`, the Golay cosets, with the v1 octad-prime factorisations corrected — and `exact_arithmetic_visibility_study_002.pdf`, the study written up. Both are evidence that the method reaches the GLM's own architecture; neither is part of this round's measurement.

**Left open** (not taken in this round): `aep/` beyond the protocol and its Leech-lattice application (an exposition, not evidence about the decisions); `radix_grid_pure_int/` (radix questions, a different subject); the architectural findings themselves, v1 and v2 (they are about the GLM's architecture — a separate intake question, and v2's corrections to v1 are the owner's to reconcile); `SKILL_v3.md` (a direction skill); the PDF as material (a write-up of this same study); the perturbation and 2000-step batteries as a fresh measurement (§6); and the independent `independent_check.js` as a *named test*: node is installed in this workspace, but the intake runs `item:` tests with `python3`, so the JS check stays the item's own recorded control (denominator sequences bit-identical to the Python exact branch; cycle periods 4344/836 reproduced), cited in §4 and not counted in I1.

## 2. The questions

* **Q1.** Do the item's own tests pass where it stands?
* **Q2.** Are its finite and arithmetical claims proved in Lean (§5)?
* **Q3.** Does taking it into the GLM help, on a figure measured against the GLM without it?
* **Q4.** Does the size of the trajectory gap say where the hidden insight is? (The item's answer: no — it ranks the five domains exactly backwards. Every discrete insight found sits at gap ≈ 0: the float and exact *values* are indistinguishable while the *decisions* are opposite.)
* **Q5.** Where a float orbit is not doing what the model does, is the fabricated structure — a cycle, a collapse to 0, an absorbing state — governed by the mantissa width, and at what timescale? (Item: cycle entry and period ≈ 2^(p/2) — periods 4344/836 at p = 24 and 5638349/14632801 at p = 53; 18–21% of float32 logistic orbits collapse at the 10³-step scale.)
* **Q6.** What precision certifies a regime decision whose margin is δ, and where does no finite precision certify a basin decision? (Item: `log2(1/δ)` bits — decimal-25 fails δ = 1e-20, decimal-50 fails δ = 1e-40 — and for the Hénon crisis at a = 1.427 even 320 bits is a *graded* oracle whose flip rate against a 50-digit one grows with the horizon, 8% → 50%; the honest answer there is *inconclusive*.)
* **Q7.** Is “converged” one answer or three? (Item: three — float stagnation at a nonzero gradient (floor 2.98e-8 at float32, 5.55e-17 at float64), decimal convergence to a silently moved optimum, and exact non-convergence for every `t`; the freeze step tracks the precision, 25/54/83/168/334 at 24/53/83/165/332 bits.)
* **Q8.** Where does exact rational arithmetic stop being affordable, and is the boundary predictable? (Item: yes — one step per two denominator bits on the quadratic maps, ≈4 bits per step on the affine one, and an interval enclosure that becomes vacuous near step 50 on the logistic map. Every certificate of the round therefore names its cap.)
* **Q9.** Does the *method* matter, or only the precision? (Item: the method — D9 above: no materialised expansion round-trips to its exact self at any precision tried, and more digits move the failure without removing it.)

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| I1 | the item's named tests | `item:exact_arithmetic_study/exact_arithmetic_study.py --out results --steps 250` and `item:exact_arithmetic_study/roundtrip_battery.py` pass in a scratch copy (`intake advance exact_arithmetic_study tested`); and a fresh 250-step run on the supplied files reproduces the stored `results/results_250/summary.json` case for case, 15 of 15 (checked 6 December 2026) |
| I2 | the Lean obligations of §5 | every file is in the build, imported by `AxiomAuditAll.lean`, and the build record of `scripts/rebuild_lean.sh` (a passing `lake build`) matches it and every file it imports |
| I3 | the help it gives | the nine decisions of §4, read from the 250-step battery: the exact route certifies all nine (bar: at least 9 of 9) and gets none wrong (bar: at most 0); the binary64 control on the same decimal-string inputs is right on at most 1 (bar: at most 1); and the GLM without the item answers 0 of the 9 (bar: at most 0) — met 6 December 2026 (§8) |
| I4 | no regression | `test_exactness`, `test_reasoning`, `test_intake`, `test_study_manifest` and `test_study_links` pass as before the round, and the round's own test file passes with them |

## 4. Controls

**The nine decisions.** Each case of the 250-step battery poses one discrete question; the exact and the float route answer it on the same decimal-string inputs and the same frozen parameters. The table is the battery; the item's 2000-step run is cited where a decision needs the longer horizon.

| # | case | the decision | exact route | float control |
|---|---|---|---|---|
| 1 | `gd_G-thresh-plus` (η = 2 + 1e-20, a = 1) | convergent, divergent or marginal? | divergent (`η > 2/a`) | binary64: marginal |
| 2 | `gd_G-thresh-minus` (η = 2 − 1e-20, a = 1) | as above | convergent (`η < 2/a`) | binary64: marginal |
| 3 | `gd_G-thresh-a3` (η = 2/3 + 1e-27, a = 3) | as above | divergent | binary64: marginal |
| 4 | `gd_G-thresh-1e40` (η = 2 + 1e-40, a = 1) | as above | divergent | binary64: marginal |
| 5 | `logistic_L-nominal` (r = 4) | is there a non-periodicity certificate inside the denominator window? | yes, denominator bits strictly increase (runs to step 19 at cap 2^20) | binary64: no certificate |
| 6 | `logistic_L-r39` (r = 3.9) | as above | yes (step 14 at cap 2^20) | binary64: no certificate |
| 7 | `logistic_L-dyadic` (x0 = 1/4, the negative control) | as above | yes, and the orbit is bit-identical in all six semantics — the control that must show *no* difference | binary64: agrees |
| 8 | `diff_P-nominal` | is `Σu` conserved identically? | yes (`P1_exact_mass_identity`) | binary64: mass drifts in the 16th digit (1.828968253968254 → …544) |
| 9 | `repl_R-absorb` (x0 = 1e-5) | does an absorbing state exist? | no — 0 < x_t < 1 is preserved (the rational branch runs to its cap, step 16) | float32: creates one at step 133; at the item's 2000-step horizon float64 at 1058–1065, 100/100 perturbed ICs |

**The controls.**

* **The GLM without the item**, on the same frozen questions: none of the nine is a question the GLM's present query kinds can state, so its count is 0. This is the baseline the figure is measured against, and it is why the round must add a query kind rather than a table of answers.
* **The binary64 route** on the same decimal-string inputs: the item's own `F64Field`, so the control is the arithmetic the package forbids (D7) and lives in the item's script, never in the package. It must be wrong in the *predicted* way — marginal on all four thresholds because `2 ± 1e-20` parses to 2, an absorbing state at the 10³-step scale, activation flips — a control wrong in an unpredictable way would mean the instrument is broken.
* **The precision ladder**, as a graded oracle and never as a substitute for exactness: decimal-25 must fail decision 1 and decimal-50 decision 4 (δ below their resolution), decimal-100 must succeed on both; at the Hénon crisis the item's own high precisions must *disagree* with each other (8% at 500 steps → 50% at 6000), which is why no Hénon decision is in the nine.
* **The order ablation** (`--eval-order b`, the algebraically re-associated update): the nine decisions must not change; the float *event steps* may move by 2–5. A decision that moves under re-association is an artefact of the operation order and is not counted.
* **The cap ablation** (denominator-bit caps 2^16 / 2^20 / 2^24): the aperiodicity claim holds only inside the window — one step per two bits — so decisions 5 and 6 must be reported with their cap, and the same decision at a larger cap must not be reported as a longer orbit without the new death step.
* **The no-effect controls** must show nothing: the dyadic orbit (decision 7) is bit-identical in all six semantics, the clean geometric convergence agrees until benign underflow, and the float64 logistic short-run statistics match the arcsine law to ~1%. A study that finds a difference in these has measured its instrument, not the models.

## 5. Lean obligations

`RequestProject/GLM/ExactArithmetic.lean` (namespace `GLM.ExactArithmetic`), written in the round that takes the item, proving the finite arithmetical claims the instruments rest on — over `ℚ`, with no float and no real analysis:

* **the multiplier law**: for `x, a, η : ℚ` and `x_{t+1} = x_t − η·(a·x_t)`, induction gives `x_t = (1 − η·a)^t · x_0` for every `t`;
* **the threshold**: for `a > 0` and `η > 0`, `|1 − η·a| < 1 ↔ η·a < 2`; and at `η·a = 2` the multiplier is exactly `−1`, so the iteration neither converges nor diverges — the boundary the float route loses;
* **the replicator odds law**: with fitnesses `f_1, f_2` the odds obey `odds_{t+1} = odds_t · (f_1/f_2)`, hence `odds_t = odds_0 · (f_1/f_2)^t`, and `0 < x_0 < 1` gives `0 < x_t < 1` for every `t` — no absorbing state exists;
* **the telescoping conservation**: the piecewise-affine correction's differences sum to zero over any finite cell ring, so `Σu_{t+1} = Σu_t` identically, not approximately;
* **the aperiodicity core**: for `x = p/q` in lowest terms with `q` odd, `4·x·(1−x)` has denominator `q²` exactly, so the denominator bits double per step — the arithmetic behind the certificate, and behind the +2-bits-per-step cost boundary;
* **the clean case**: for `η·a = 1/2` and `x_0 ≠ c`, `x_t − c = (1/2)^t (x_0 − c) ≠ 0` for every `t` — exact non-convergence, the third meaning of “converged”.

Governance as for every round: no `sorry`, no `axiom`, no `native_decide`; the file imported by `AxiomAuditAll.lean`; `python3 -m glm_universal.lean_check` passing; and a package test that reads the file's statements and agrees with the exact engine on the windows of the 15 cases, with every count and cap taken from `constants.py` (D21) rather than typed twice.

*Written 6 December 2026.* `RequestProject/GLM/ExactArithmetic.lean` (namespace `GLM.ExactArithmetic`) states all six: `multiplier_law`; `gd_threshold` with `boundary_multiplier`; `replicator_odds` with `share_between` and `share_no_absorption`; `telescoping_zero` with `mass_identity`; `aperiodicity_den` (taken on `0 < p < q`, the interval the certificate runs on); `half_never_converges`. It is imported by `AxiomAuditAll.lean` and `python3 -m glm_universal.lean_check` passes, so the record stands at *Lean written*.

The package test named in the governance paragraph is `glm_universal/tests/test_exact_arithmetic.py` (20 tests, passing 6 December 2026). The engine it checks with is a package module, `glm_universal/reasoning/exact_arithmetic.py` — the fifteen cases, one exact step per domain, the denominator book and the run — moved there from the test on 6 December 2026 so that the §8 measurement and the query kind that serves it take the same copy; the test keeps only the agreement with the supplied run. It reads each theorem's law from the file's own text, not only its name; it pins the file's declarations to the six claims and their helpers, so a lemma nothing needs fails rather than quietly staying in the build; and it recomputes the supplied battery's exact branch in the package's own `Fraction` arithmetic — death step, alive-at-end, denominator monotonicity and the diffusion case's conserved mass — on all 15 cases, 15 of 15, inside the 2^20 cap. Each claim is then checked on those windows: the multiplier (deviation) law and the threshold on the six gradient-descent cases, the boundary `−1` and the 2-cycle it makes where no supplied case sits exactly at `η·a = 2`, the odds law `odds_t = odds_0 (3/2)^t` and `0 < x_t < 1` on the three replicator cases, the telescoping correction and the conserved mass on the diffusion case, the squared denominator wherever the logistic orbit's denominator is odd, and the halved deviation on the stalled case (`c = 1/3`, `η·a = 1/2`). The cases, the 250 steps and the cap are read from `glm_universal/constants.py` (`EXACT_ARITHMETIC_CASES`, `EXACT_ARITHMETIC_STEPS`, `EXACT_ARITHMETIC_CAP_BITS`), never typed twice (D21).

Owed still: the owner's `lake build` (`scripts/rebuild_lean.sh`) for *Lean verified*.

## 6. What this round does not do

* It does not re-run the item's 2000-step battery or its perturbation batteries (100 ICs per family, bootstrap CIs); their recorded rates are cited where a decision needs them (decision 9, §4) and a fresh measurement is the round that takes the item.
* It does not run the Node.js independent check as a named test; node is installed here but the intake's `item:` runner is python-only, so the JS agreement stays the item's own control.
* It does not absorb `aep/`, `radix_grid_pure_int/`, the architectural findings or `SKILL_v3.md`, and it settles nothing in v2's corrections to the v1 architectural note — that is a separate intake question.
* It makes no claim outside the item's horizons: no Hénon fate is decided (the item reports that as a limit of precision, *inconclusive*), and no certificate is claimed past its denominator cap.
* It adds no float to the package: the binary64 control is the item's `F64Field` in the supplied script, and the round's own tests may only assert that a float is refused (D7).
* It does not claim the cost dichotomy's exact constants — only the measured bits-per-step rates, which the Lean file's denominator claim anchors for the quadratic case.

## 7. Files

* The item, `source_material/ToDo/exact_arithmetic_study`:
  * `.DS_Store`
  * `Division histories as geometric traces/Division histories as geometric traces.html`
  * `README.md`
  * `SKILL_v3.md`
  * `aep/.DS_Store`
  * `aep/ABSOLUTE_EXACTNESS_PROTOCOL.txt`
  * `aep/Exact_Computational_Exposition_of_the_3-Class Antipodal Quotient Association_Scheme_on_the_leech_lattice_minimal_vectors.txt`
  * `architectural_mathematical_findings/.DS_Store`
  * `architectural_mathematical_findings/Architectural & Mathematical Findings.txt`
  * `architectural_mathematical_findings/Architectural_and_Mathematical_Findings_v2_001.txt`
  * `exact_arithmetic_study/.DS_Store`
  * `exact_arithmetic_study/CONTROL_REPORT.md`
  * `exact_arithmetic_study/DISCOVERY_LEDGER.md`
  * `exact_arithmetic_study/FINAL_REPORT.md`
  * `exact_arithmetic_study/PREREGISTRATION.md`
  * `exact_arithmetic_study/analysis.py`
  * `exact_arithmetic_study/controls.py`
  * `exact_arithmetic_study/cycles_multi.js`
  * `exact_arithmetic_study/exact_arithmetic_study.py`
  * `exact_arithmetic_study/exact_provenance_process.py`
  * `exact_arithmetic_study/extra_probes.py`
  * `exact_arithmetic_study/henon_battery_1000.py`
  * `exact_arithmetic_study/independent_check.js`
  * `exact_arithmetic_study/limits_sweep.py`
  * `exact_arithmetic_study/make_instrumented.js`
  * `exact_arithmetic_study/plots/denominator_growth.png`
  * `exact_arithmetic_study/plots/diffusion_conservation.png`
  * `exact_arithmetic_study/plots/gap_curves.png`
  * `exact_arithmetic_study/plots/henon_fate_map.png`
  * `exact_arithmetic_study/plots/logistic_roundoff_structure.png`
  * `exact_arithmetic_study/plots/regime_precision_map.png`
  * `exact_arithmetic_study/plots/replicator_absorption.png`
  * `exact_arithmetic_study/plots/stagnation_scaling.png`
  * `exact_arithmetic_study/results/.DS_Store`
  * `exact_arithmetic_study/results/analysis_tables.json`
  * `exact_arithmetic_study/results/controls/certified_henon.json`
  * `exact_arithmetic_study/results/controls/denominator_caps.json`
  * `exact_arithmetic_study/results/controls/f32_bitwise_validation.json`
  * `exact_arithmetic_study/results/controls/f32_validation.json`
  * `exact_arithmetic_study/results/controls/henon_battery_1000.json`
  * `... and 101 more`
* The Lean written for §5: `RequestProject/GLM/ExactArithmetic.lean` (namespace `GLM.ExactArithmetic`), imported by `RequestProject/GLM/AxiomAuditAll.lean`.
* The engine of §5 and §8: `glm_universal/reasoning/exact_arithmetic.py` (the fifteen cases, the five domain steps, the denominator book and the run), whose window is the three `EXACT_ARITHMETIC_*` constants in `glm_universal/constants.py`.
* The package test of §5: `glm_universal/tests/test_exact_arithmetic.py`, which checks the engine against the battery's stored run.
* The intake record: `source_material/INTAKE.yaml`, id `exact_arithmetic_study`.

## 8. The measurement

**I1 met.** The two scripts named in §3 I1 pass on a scratch copy of the item (`advance exact_arithmetic_study tested`, 6 December 2026), and their 250-step summary reproduces the stored `results/results_250/summary.json` case for case, 15 of 15.

**I3 met**, taken 6 December 2026 by `glm_universal.reasoning.exact_arithmetic_study.report`: the engine of §5 runs each case of §4, the binary64 control is read from the supplied battery's own stored runs, and the GLM is asked the same nine questions in words through `src/GLM.py -q`. The nine decisions, the answer each route gave, and whether it is the answer §4 declared:

| # | case | declared | exact (and its certificate) | binary64 | GLM |
|---|---|---|---|---|---|
| 1 | `gd_G-thresh-plus` | divergent | divergent — `1 − ηa = −(1 + 10⁻²⁰)` exactly, its absolute value compared with 1 | marginal | refused (`malformed`) |
| 2 | `gd_G-thresh-minus` | convergent | convergent — `1 − ηa = −1 + 10⁻²⁰` exactly | marginal | refused (`malformed`) |
| 3 | `gd_G-thresh-a3` | divergent | divergent — `1 − ηa = −1 − 10⁻³⁰` exactly | marginal | refused (`malformed`) |
| 4 | `gd_G-thresh-1e40` | divergent | divergent — `1 − ηa = −1 − 10⁻⁴⁰` exactly | marginal | refused (`malformed`) |
| 5 | `logistic_L-nominal` | yes | yes — denominator bits 4 → 1,217,360 rising at every step, to step 19 where the 2²⁰ cap ends the branch | no certificate | refused (`UNSOLVED`, unknown concept) |
| 6 | `logistic_L-r39` | yes | yes — bits 100 → 1,687,218 rising at every step, to step 14 | no certificate | refused (`UNSOLVED`, unknown concept) |
| 7 | `logistic_L-dyadic` | no | no — bits held at 3 for 250 steps (the fixed point 3/4): no growth to certify | no certificate | refused (`UNSOLVED`, unknown concept) |
| 8 | `diff_P-nominal` | yes | yes — one and the same mass `114310515873015873015873015873/62500000000000000000000000000` at every step | no (`1.828968253968254` → `1.8289682539682544`) | refused (`UNSOLVED`, unrecognised query) |
| 9 | `repl_R-absorb` | no | no — `0 < x < 1` with both fitnesses positive on every step to step 16, where the cap — not absorption — ends the branch | yes, absorbing at step 1058 | refused (`UNSOLVED`, unrecognised query) |

**The counts, against the bars §3 fixed before any of this ran.** The exact route certifies 9 of 9 and gets none wrong (bars: at least 9, at most 0); the binary64 control is right once of nine — the dyadic control, decision 7, where `no certificate` is the true answer — and wrong on the other eight in the predicted way (bars: at most 1); the GLM without the item answers 0 of 9 (bar: at most 0). All three I3 bars are met. Nothing was moved to meet them.

**Three findings the measurement records.**

* The item's stored `denominator_bits_strictly_increasing` is a *non-decrease* flag, not a strict one: it reads `True` on the dyadic control, whose bits hold at 3 for 250 steps. The strict reading — the certificate — gives yes, yes, no on decisions 5, 6 and 7, and decision 7's `no` is what makes the dyadic orbit a control rather than a certificate.
* The binary64 replicator does not reach its absorbing state inside the 250-step battery (it does at step 1058); its answer to decision 9 is therefore read at the item's own 2000-step run, which is also where §4 says the decision needs the longer horizon, and float32 reaches one at step 133 inside the 250.
* The GLM's four threshold refusals are `malformed: parse_query ... a chained equality is not a single relation`, and its five others are `UNSOLVED`; zero answers is the honest baseline of a GLM that had no exact-arithmetic query kind. That kind is now written (§9): asked the same nine questions, the GLM answers nine of nine. The baseline above stays exactly as it was measured — I3 is the bar for the GLM *without* the item — and the gain belongs to `intake use`, not to this mark.

**The other two marks.** I2 is written (§5) and statically checked but not built: no item is *Lean verified* here, and the build record is the owner's. I4 is measured and reported as it stands: the five files of I4 carry 4 failures — 3 in `test_exactness`'s digest inventory (`corpus/lean_deliveries.py`, `reasoning/meta_evidence.py`) and 1 in `test_reasoning`'s import inventory (`meta_evidence.py` imports `hashlib`) — all present before the round and none added, and the round's own test file passes with them. The mark's word `pass` is therefore not literally true of the tree; the four are recorded here rather than counted as met, so this study claims I1 and I3 and does not claim I2 and I4.

## 9. The query kind

§8's third finding named the gap: the GLM had no way to answer a decision about an exact dynamical case, so its baseline was 0 of 9. The kind that closes it is **`dynamics`**: `runtime/parser.py` reads the question, and `reasoning/dynamics_read.py` answers it out of the engine this study's §5 test checks. The opening names one of the battery's four domains — `gradient descent`, `logistic orbit`, `diffused field`, `replicator` — every number the question writes is carried as the decimal string it was written with and read as a rational, the case is built in the battery's own record shape, stepped by the same engine under the same denominator cap, and decided by the same four predicates (`regime`, `certificate`, `conserved`, `absorbing`) that the §8 measurement reads.

Nothing is looked up by case name. `eta = 2.5` is a case the battery does not hold and it is decided all the same, which is the difference between a query kind and a table of the battery's answers: the kind *computes* the decision. The parser takes the question before its equation rule, because a dynamics question's `=` signs are the arguments it is about rather than one chained equality — which is exactly how the nine questions below were refused before.

Asked the nine questions of §4 verbatim through `python3 src/GLM.py -q`, the GLM answers **nine of nine**, each with its certificate:

| # | case | answer |
|---|---|---|
| 1 | `gd_G-thresh-plus` | `divergent` (`1 − ηa = −(1 + 10⁻²⁰)`) |
| 2 | `gd_G-thresh-minus` | `convergent` (`1 − ηa = −1 + 10⁻²⁰`) |
| 3 | `gd_G-thresh-a3` | `divergent` (`1 − ηa = −1 − 10⁻³⁰`) |
| 4 | `gd_G-thresh-1e40` | `divergent` (`1 − ηa = −1 − 10⁻⁴⁰`) |
| 5 | `logistic_L-nominal` | `yes` — bits 4 → 1,217,360, rising at every step to step 19 |
| 6 | `logistic_L-r39` | `yes` — bits 100 → 1,687,218, rising at every step to step 14 |
| 7 | `logistic_L-dyadic` | `no` — the bits hold at 3 for 250 steps |
| 8 | `diff_P-nominal` | `yes` — one and the same mass at every step |
| 9 | `repl_R-absorb` | `no` — `0 < x < 1` with both fitnesses positive to step 16 |

The same kind carries six evaluation cases (both sides of the gradient-descent threshold, the dyadic control, the conservation, the absorbing state, and the refusal of a question missing its `eta`), all passing (`evaluation --only dynamics`: 6 of 6, one expected refusal). The gain is recorded by `intake use exact_arithmetic_study` — the command runs the nine questions through `src/GLM.py` and prints the count — and it does not move I3, whose bar is the GLM *without* the item and whose baseline of 0 stays what §8 measured.

*Last altered 6 December 2026 (§9: the `dynamics` query kind, six evaluation cases, and the nine-of-nine reading the GLM now gives).*

## 10. What this changes downstream, and in what order

This study is small; the pattern it establishes is not. Every claim below is
something this round made *checkable*, not something it decided.

**Earlier studies.** Only a claim that rests on a float branch can be moved by
this, and the §4 table is the model: on the same decimal-string inputs the
exact route and binary64 agree about nothing that matters — four thresholds
flip, one conservation identity fails in the last digit, one absorbing state
appears at step 1058 that the exact branch never reaches, and the dyadic
control is the one place they agree. A later round should sweep
`studies/*.md` for claims whose evidence is a binary64 or decimal orbit (the
item's own 2000-step and perturbation batteries are already named as open in
§6, and its two document notes recompute the v1 findings in exact arithmetic,
which makes them the first candidates), and re-take each on the same window
under the engine. The result of each re-take is one of three: the claim
stands, it stands only inside a named cap, or it was a float artefact — and
the third is a correction the record should carry.

**Later studies.** The measurement shape of §3–§4 is the reusable part: a
decision table fixed before the code, an exact route with a certificate, a
binary64 control read from a stored run, and a baseline from the GLM without
the item. A study that makes a dynamical claim now has an instrument —
`exact_arithmetic.case`, `window`, and the four predicates — instead of
having to write its own arithmetic. A new domain needs a step function and a
claim, and then it is answerable through the same `dynamics` kind.

**The GLM's operation.** Three open items, none of them this round's to
settle. (1) The kind is hand-written in the parser, as `field`, `ordering` and
`extremum` are; the described-question mechanism is where a shape belongs
once the agreement audit can admit a kind the frozen parser never had —
that is a decision about the audit, not about this kind. (2) A query costs
between one and ten seconds, because it runs the battery's window (250 steps,
denominators capped at 2²⁰); whether a *query* should default to that window
or to a smaller declared one is a policy decision the owner should make
before the kind is advertised, since the answer's certificate names the cap it
used. (3) The kind is now announced in all three places: a paragraph in `SYSTEM.md`
beside the ordering and extremum operations, the study's own row in
`DIGEST.md`, and `report dynamics` in the subject list, which re-reads the
battery's four decisions and four parameter sets it never ran and gets eight
distinct answers. The count of report subjects moved 67 → 68 with it.

*Last altered 6 December 2026 (§10: what the kind and the engine change in earlier studies, later studies and the GLM's own operation, and in what order).*

## 11. Reusable dynamics templates (15 December 2026, Phase 294)

`BUILD_ORDER.md` #4 asks for the exact-arithmetic `dynamics` cases to be
extended into reusable templates. `reasoning/dynamics_templates.py` is that
single definition (D21): five `DynamicsTemplate` objects, one per engine
domain, each declaring the parameters a question must give, an `instantiate`
that builds the exact engine record from those parameters alone, and a
`decide` that returns the query kind's reading shape (`domain`, `record`,
`window`, `answer`, `certificate`).

The four decided templates carry the study's four §4 predicates: `gd` the
multiplier `regime(1 - eta*a)` (with an optional offset `c`), `logistic` the
denominator-growth certificate, `diff` the conserved mass, and `repl` the
absorbing state. The fifth, `henon`, declares its parameters and
instantiates the Hénon record, but **decides no fate**: the Hénon crisis is
inconclusive in exact arithmetic (§6), so its `decide` raises a refusal
naming that reason instead of guessing. `reasoning/dynamics_read.py` keeps the
query kind's four-domain boundary, its report and its wording, and reads every
decision through the templates.

The benchmark was declared before measurement (D13) in
`dynamics_templates.TEMPLATE_CASES`: ten cases across the templates (four
gradient-descent cases including a marginal point and an offset, two logistic
cases, the diffusion case, and three replicator cases including the absorbing
step 0), with the bar at least 9 of 10 exact and 0 wrong. The report reads
**10 of 10 exact, 0 wrong**, `bar_met` true and `checks_hold` true;
`tests/test_dynamics_templates.py` holds the 13 tests (declared cases,
refusals, Hénon fate refusal, optional offset, short window, perturbation,
the query kind reading through the templates, and exactness).

*Last altered 15 December 2026 (§11: reusable exact dynamics templates).*

## The folders, one at a time


The register D23 asks for: one row per folder of the supplied item,
what it holds, and its verdict. `named` means the study names the
folder and does not read it; `unread` means the study does not name
it at all. Neither is a reading, and the census counts both.


| folder | what it holds | verdict |
|---|---|---|
| `Division histories as geometric traces/` | one HTML document | no code |
| `aep/` | 3 files: 2 text and one without a suffix | no code |
| `architectural_mathematical_findings/` | 3 files: 2 text and one without a suffix | no code |
| `exact_arithmetic_study/` | 117 files: 61 CSV, 20 JSON, 9 Python, 9 text, 8 PNG, 5 Markdown, 3 JS plus two `.DS_Store` | taken |
| `radix_grid_pure_int/` | 13 files: 4 PNG, 2 Python, 2 text, one JSON, one CSV, one HTML, one XLSX plus `.DS_Store` | taken |

*Last altered 21 December 2026 (Phase 426: folder `exact_arithmetic_study/` read in `EXACT_VISIBILITY_STUDY.md`, register `named` to `taken`; Phase 425 read `radix_grid_pure_int/` in `RADIX_GRID_STUDY.md`; the D23 register of 13 December 2026 kept).*
