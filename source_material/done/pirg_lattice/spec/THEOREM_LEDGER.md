# THEOREM / CONJECTURE LEDGER (PIRG-X, machine-relevant subset)
Statuses follow the draft. Validated here = executable check run in this repo.

- T1 fibre orbit (mu, lambda, T_B)     : VALIDATED (tests in core/fibre.py use)
- T2 tri-graded confluence              : height-refinement proxy VALIDATED (500 cases); original diamond operators absent, so full T2 remains BLOCKED
- T3 rational similarity <-> det=c^2    : hypotheses specified and modular-anchor audit VALIDATED (200 cases); full similarity theorem remains OPEN
- T4 SL2 det/invertibility under L/R    : VALIDATED (stern_brocot_bracket det==1 checks)
- T5 eps_m injectivity / reconstruction : VALIDATED on 1/3, 340/49, 100/3, 1/49 vs m=2^24; None outside height bound or when xhat==0 exceeds budget. reconstruct_mod also returns the zero rational (0,1) honestly when the residue is 0 and the budget allows it.
- T6 ERC identity                       : VALIDATED for 1/3,1/7 at k=0..8
- P7 horizon law  T <~ log(delta/eps)/lambda : BATTERY SPECIFIED, not run; remains a labelled empirical law
- C1..C4                                : PROVISIONAL MAPPING + FALSIFIERS SPECIFIED, not run; remain labelled conjectures

## E5b Phase-4 runner

- Two quadratic models were regenerated with six cap rows each under
  `results/generated/`.
- Replay passed for both files, including the cap-step law
  `cap_step = log2_budget - 1`.
- The output records `numerator_bits_at_cap`, `denominator_bits_at_cap`, and
  `max_bits_at_cap` separately. The legacy `bits_at_cap` field was ambiguous
  across the two recorded cases and is not used by the regenerated output.
- This pilot measures exact-state cost only. It does not measure certificate
  soundness or certification yield, and no such claim is entered in the ledger.

## Phase-6 recovery and formal checks

- Recovery audit: the original T2 rewrite operators, diamond generator, and
  authoritative C1–C4 draft were not found in the project, parent-study, or
  relevant tracked source paths. T2 therefore remains BLOCKED and C1–C4
  remain PROVISIONAL.
- No Lean, Coq, or Isabelle executable is installed in this environment.
- Exact finite proof obligations for definitions that are present passed in
  `formal_checks.py`: 4,128 reductions, 1,176 brackets, 3,528 decisions,
  1,960 reconstructions, 4,224 fibre cases, 768 defined anchors, and 132
  undefined split-prime anchor cases.
- These are finite executable checks, not universal formal proofs. They do not
  replace the missing T2 or C1–C4 definitions.

## E5 prereg summary
0 wrong certificates vs 30 wrong f64 verdicts on the 100-case slice (f64 wrong cases are
exactly those with delta below f64 resolution, rounded onto the threshold).
Reconciliation with the paper's 43/100: densest sub-range (j>=16, c<=5) is under-sampled
here relative to the paper's delta grid; direction and mechanism identical.

## E5 addendum (this continuation)

- **E5 (gradient-descent threshold replay, 100 cases, seed 17, height cap N=2^16):**
  f64 wrong 47/100 — every sub-resolution delta rounded onto the threshold, plus literal
  boundary case. PIRG-X unsound certificates: **0/100**, inconclusive: **0/100**.
  The one earlier "1 wrong" was bookkeeping: at exact boundary eta=2 the D18 layer
  certifies `cert_not_event` (not-converge), which is TRUE since marginal != converge.
- **Bug found & fixed in decide():** original version certified a WRONG-verdict
  certificate at the exact boundary (polarity bug around boundary-touching
  endpoints). New decide() uses strict bracket-endpoint semantics: lo==boundary ->
  cert_not_event; hi==boundary -> cert_event; exact hits compared exactly.
  Regression: 8/8 decisions correct incl. boundary hit, sub-resolution deltas
  down to 2^-60 (f64 frozen at "marginal" there), soundness invariant holds.
- Paper reconciliation: paper reports 43/100 float64 errors; this battery 47/100 —
  same mechanism (D3), grid placed further into the sub-resolution band (deltas
  10^-10..10^-21 all below f64 eps), so higher error rate is expected, not anomalous.


## Round-3 results
- T2 confluence: 500/500 diamonds agree across heights 2^8 vs 2^10; 0 conflicts; soundness invariant: 0 violations across 6000 certified cases (3000-case sweep x 2 heights).
- T3 anchors: congruent(x, embed(x,m)) 200/200 (numerator-divisibility fix verified; earlier failure was stale pycache). Hensel ladder 97 -> 9409 -> 88,529,281 -> 7.84e15 certifies in 3 lifts.
- E1-E4 affine horizon battery (results/E1_E4_horizon.json): certifiable fraction 1.00 at T=50/200/800 for budgets 2^8/2^12/2^16 — no height pressure in the affine class, consistent with the D7 cost dichotomy; quadratic-class horizon battery remains open (E5b).

## Phase-1 reproducibility audit

- Python application test: 26/26 groups passed from the documented package-parent command.
- Independent JavaScript check: exact BigInt round-trip and bounded reconstruction passed.
- The previous JavaScript check used integer truncation for `1/3` and had a broken modular-inverse loop; it was replaced in the isolated development copy.
- T2 is retained as a validated computational sweep, not promoted to a formal theorem until its executable test is checked in.

## Phase-3 ledger audit

- T2 height-refinement proxy: 500 cases, seed 20261211, 1,000 certificate observations, 0 soundness violations.
- T3 modular-anchor audit: 200 cases, 477 defined congruence checks, 0 audit violations.
- The proxy and audit are not substitutes for the missing T2 rewrite operators or the full T3 similarity statement.
- P7 is specified in `spec/PHASE3_LEDGER_PLAN.md` using the parent Hénon precision-pair and horizon controls; no new confirmatory battery was run.
- C1–C4 are provisionally mapped to the parent study's four empirical families. The mapping must be confirmed if the missing original C1–C4 draft is recovered.
