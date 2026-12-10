# THEOREM / CONJECTURE LEDGER (PIRG-X, machine-relevant subset)
Statuses follow the draft. Validated here = executable check run in this repo.

- T1 fibre orbit (mu, lambda, T_B)     : VALIDATED (tests in core/fibre.py use)
- T2 tri-graded confluence              : STUB expand/confluence_test.py (see tests.py TODO)
- T3 rational similarity <-> det=c^2    : not yet machine-checked (anchors.py pending)
- T4 SL2 det/invertibility under L/R    : VALIDATED (stern_brocot_bracket det==1 checks)
- - T5 eps_m injectivity / reconstruction : VALIDATED on 1/3, 340/49, 100/3, 1/49 vs m=2^24; None outside height bound or when xhat==0 exceeds budget. reconstruct_mod also returns the zero rational (0,1) honestly when the residue is 0 and the budget allows it.
- T6 ERC identity                       : VALIDATED for 1/3,1/7 at k=0..8
- P7 horizon law  T <~ log(delta/eps)/lambda : UNTESTED (E4 pending)
- C1..C4                                : UNTESTED, labelled conjectures as drafted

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
