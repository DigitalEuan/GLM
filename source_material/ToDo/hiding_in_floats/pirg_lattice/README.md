# pirg_lattice — Exact-Rational Decision Lattice

Pure-rational iteration, decision, and residue machinery implementing the
**Absolute Exactness Protocol** demonstrated in *Does Exact Arithmetic Reveal
What Floats Hide? An Exact-Arithmetic Visibility Study* (E. R. A. Craig,
2 Dec 2026). The package operationalises the study's root finding (D9) and
applies it across base-lattice, decision, residue-lifting, extent, and
horizon layers.

## Why: the round-trip identity (D9)

A materialised number — float16 through float64, decimal at 25/50/100 digits —
fails the identity `(n/d) -> materialise -> materialised * d == n` for at least
one pair at every tested precision. Discrete decisions implemented as tests on
materialised values inherit this failure, often while the float and exact
states differ by nothing measurable (max gap 5.6e-17 in the study's
gradient-descent stagnation case; 5.3e-16 in diffusion). Only keeping values as
**ratios with provenance** (numerator, denominator as integers) is exact by
construction — a method change, not a precision increase.

## The systems

### `core/` — the three load-bearing layers

**`pirg_core.py`** — exact recursion + Farey bracketing.
`reduce_pair` (gcd normalisation), `stern_brocot_bracket(x, N)` which locates
the exact rational `x` inside a Stern–Brocot/Farey tree under a denominator
height cap `N` (returns an enclosing Farey interval `[a/b < x < c/d]`,
`cb − ad = 1`), and `reconstruct_mod(xhat, m, hb)` which reconstructs an
exact rational from a single residue `xhat mod m` via continued-fraction/
half-extended-Euclid inverse — the modular form of the round-trip identity.

**`decide.py`** — the decision oracle. `decide(x, boundary, N)` returns
`cert_event | cert_not_event | inconclusive` for the pre-registered event
`x < boundary`. Certificates are issued **only** when bracket structure forces
the answer; a bracket that straddles the boundary returns `inconclusive`
rather than guessing. Soundness contract (verified in `app_test.py`):
certificates always agree with the exact comparison, including at margins of
2^-60 (below any float granularity), at exact hits, and sub-resolution caps
where only `inconclusive` (honest) or a provably correct coarse certificate
may appear.

**`fibre.py`** — the radix / orbit fibre. `radix_split(d) = (d_B, d_perp)`,
`terminates(n,d)` (terminates iff `gcd(d_perp, base) = 1` — pure integer,
never a materialised decimal), and `orbit(n,d)` producing the exact remainder
sequence `R_k = n·B^k mod d`, quotient digits, and pre-period/period `(mu, lam)`
on repetition — e.g. `1/7 -> 142857, period 6`. `popcount` for
ECW (Hamming-weight) statistics.

### `expand/` — certified extensions

- **`anchor.py`** (L4): square Hensel anchors. Embeds an exact rational mod
  `m` (denominator must be invertible; a split prime returns `None` — honest
  incompleteness, never a false residue), lifts `m -> m^2`, and audits any
  claimed residue with `congruent` / `audit_S3`. `certified_upto` reports the
  largest modulus at which the embedding is defined.
- **`extent.py`** (L1): box dilation and coprime density.
  `visible_points(N)` (exact 2-D count of `gcd(n,d)=1`) is verified against
  the closed form `|V_N| = 2·Σ φ(d) − 1` for `N = 10, 32, 64`.
- **`depth.py`** (L2): one-more-digit stepping through the fibre
  (`step_digit`), for extending a certified window by a single digit.

### `results/` — recorded experiments

- **E5b (`E5b_quad_*.json`, two cases)** — capped exact iteration of
  `x <- x^2 + c`. Number-of-bits doubles *every* step(orbit height β²ᵗ).
  The **cap-aware law**: `cap_step ≈ log2(budget) − 1`, verified exactly
  (log2_budget 8→cap_step 7, 10→9, 12→11, 14→13, 16→15, 18→17) in both
  `E5b_quad_a1-10` and `E5b_quad_c1-4`, with numerator, denominator, and
  maximum bit lengths recorded per row.
  This is the D7 cost dichotomy in action: quadratic denominators →
  doubly-exponential growth [widely known]. Mandated abort is the measurement.
- **E5 (`E5_gd_threshold.json`)** — gradient-descent horizontal-fraction
  threshold battery (float64 misclassification band eta = 2/a ± delta).
- **E1–E4 (`E1_E4_horizon.json`)** — horizon-ladder runs against the
  float64 and decimal baselines.

### `spec/`

`PREREGISTRATION.md` (open data, defined  before battery) and
`THEOREM_LEDGER.md` — findings ledger with the labelled-conjecture boundary
suggested by the study's Section-4 discipline (artifact / model dynamics /
labelled conjecture).

### `app_test.py` — the application test (this revision; reran 26/26 green)

From the directory containing the `pirg_lattice/` package, run:

```
cd source_material/ToDo/hiding_in_floats
PYTHONPATH=. python -m pirg_lattice.app_test
```

The independent BigInt check can be run from the same directory:

```
node pirg_lattice/independent_check.js
```

The deterministic exactness-contract pilot can also be run from that
directory:

```
PYTHONPATH=. python -m pirg_lattice.contract_test
```

The pilot uses a fixed seed and checks reduced-pair, bracket, certificate,
bounded-reconstruction, radix, and orbit invariants. Bounded rational
reconstruction requires a modulus large enough for the selected height bound.

The Phase 3 ledger proxy and anchor audit are run from the same directory with:

```
PYTHONPATH=. python -m phase3_regression
```

The T2 check is a documented height-refinement proxy, not the missing original
tri-graded diamond implementation. The T3 check audits modular anchors, not
the full rational-similarity theorem. Their hypotheses, blockers, and the P7
and C1–C4 falsification plans are recorded in `spec/PHASE3_LEDGER_PLAN.md`.

The Phase 4 E5b runner writes new outputs under `results/generated/`:

```
PYTHONPATH=. python -m pirg_lattice.experiment_runner \
  --experiment e5b --case all --output pirg_lattice/results/generated
PYTHONPATH=. python -m pirg_lattice.experiment_runner \
  --experiment e5b --replay pirg_lattice/results/generated
```

The runner records numerator, denominator, and maximum bit lengths separately.
Its E5b output measures exact-state cost; certification metrics are explicitly
marked as not measured rather than being inferred from cost.

The Phase 5 demonstration runner presents concrete inputs, exact results,
independent truth checks, and evidence:

```
PYTHONPATH=. python -m pirg_lattice.demonstration_test
PYTHONPATH=. python -m pirg_lattice.demonstration_test \
  --replay pirg_lattice/results/generated/phase5_demonstrations.json
```

It covers sub-float boundary decisions, an honest `inconclusive` result,
terminating and repeating radix orbits, positive and negative reconstruction,
defined and undefined anchors, and both E5b cost cases. Floats are used only
in the explicitly labelled adversarial baseline.

Phase 6 recovery and exact finite proof obligations are documented in
`spec/PHASE6_FORMAL_CHECKS.md`. Run the checks from the package-parent
directory with:

```
PYTHONPATH=. python -m formal_checks
```

This command checks only definitions present in the checkout. It does not
claim universal formal proofs and does not recreate the missing T2 or C1–C4
specifications.

The active development plan and verification state are recorded in
`WHITEBOARD.md`.

covers (1) radix split + termination decisions (pure integer),
(2) cycle structure of orbit(1/7) = 142857 with scanned (mu, lam) +
confidence, (3) decide() certificates incl. straddling polarity
(regression from round 2), sub-f64 margins 2^-60, and no-overclaim from
coarse caps, (4) Hensel square anchors with split-prime honesty
(`None` ≠ a false residue), (5) totient closed form against brute force,
(6) rational reconstruction round-trips (D9 in modular form: exact ratios
from a single residue), (7) E5b cap-step law replayed from the saved
results, (8) D9 materialised-float round-trip failure (the package's
reason to exist).

## Quick start

```python
from fractions import Fraction
from pirg_lattice.core.decide import decide
from pirg_lattice.core.pirg_core import reconstruct_mod
from pirg_lattice.expand.anchor import Anchor

x = Fraction(1,3)
print(decide(x, Fraction(1,2), 100))     # ('cert_event', bracket)
# sub-float resolution decision:
print(decide(x, Fraction(1,3) + Fraction(1,2**60), 2**30))
a = Anchor(x, 5); a.lift(); print(a.hats, a.levels)
```

## Relation to the study

The package is the companion machinery to the visibility study's conclusion:
*"the decision should be made, or certified, in exact or interval arithmetic,
not inferred from a floating value that looks clean."* Every certificate
produced here is issued from integer or rational structure alone — the E5b
battery, `terminates`, `decide`, and `reconstruct_mod` never materialise a
float or a rounded decimal at any point in the pipeline.


---

# Documentation Record — the full why / how / what

This section is the complete documentation record of the package: not a API
reference (that is the section above) but the standing explanation of why the
machinery exists, how it is allowed to operate, and what it can and cannot
claim. It is written to be readable on its own, by someone who has not read
the parent study.

## Part I — WHY: the question this package answers

### The observation that started it

In decimal arithmetic, `1/3 * 3` never returns exactly `1` — at 25 digits,
at 50, at 100, at any number of digits. The residue moves but never
disappears. The natural reflex, "use more precision", does not fix this; it
only relocates where the residue appears. The parent study
(*Does Exact Arithmetic Reveal What Floats Hide?*, E. R. A. Craig,
2 Dec 2026) took that observation seriously and formalised it as finding
**D9, the round-trip identity**:

> A materialised number — binary32, binary64, decimal at any digit count —
> fails the identity `(n/d) -> materialise -> materialised * d == n` for at
> least one tested pair at every precision, in every base. By pigeonhole:
> finitely many digit strings cannot represent infinitely many rationals
> exactly. Only keeping the value as its **generating ratio** — numerator
> and denominator, unmultiplied-out — is exact *by construction*.

This is a property of the **representation method**, not of precision.
That single sentence is the reason this package exists.

### Why the round-trip failure matters more than it looks

Discrete decisions in real numerical code — *is it zero? is it stable?
has it converged? is this state absorbing? is this ReLU active?* — are
implemented as tests on materialised values. If materialised values do not
carry their own exactness, the decisions inherit the failure. The parent
study demonstrated this across five dynamical-system domains, and the
failure mode was always the same and always the alarming one:

- The decisions went wrong **where the float and the exact value were
  indistinguishable** — max gap 5.6e-17 in the gradient-descent stagnation
  case, 5.3e-16 in diffusion, "never" in the replicator screen. Gap-based
  monitoring saw nothing, because there was nothing to see.
- Floats answered the discrete question **confidently and wrongly**:
  fabricating an absorbing state (replicator, 100/100 perturbed initial
  conditions), misclassifying a stability regime on both sides of the true
  threshold (gradient descent, 43/100), fabricating roundoff attractors and
  a collapse-to-zero fate (logistic map).
- "More digits" is a **budget, not a fix**: for the Hénon basin-fate case,
  50-digit decimal and 320-bit binary *disagreed with each other* at long
  horizons. High precision is a graded oracle. Only exactness is a
  decision oracle — and only inside its feasible window.

### What exact arithmetic actually buys

Not better numbers. In several domains the float value was already
indistinguishable from the exact one. What exact arithmetic buys is
**certificates for discrete decisions**:

- an exact stability threshold (eta = 2/a in the study's gradient descent),
- a strict-invariance proof (0 < x < 1 forever, in logistic and replicator),
- an exact conservation identity (the telescoping diffusion correction),
- a terminability decision computed losslessly for *every* fraction at once
  (the study's radix-grid supplement),
- and, where nothing can be certified, an honest output: **"inconclusive."**

This package is the operational form of that conclusion: machinery that
makes the certified decision, or refuses to decide, in exact rational and
integer arithmetic only.

## Part II — HOW: the operating discipline

The machinery is governed by four rules, each traceable to a failure the
parent study documented. These are design constraints, not aspirations.

### Rule 1 — Never materialise

No value in a decision path may pass through a float, a rounded decimal, or
any other materialised approximation. Values are `fractions.Fraction`
ratios or plain Python integers. The pure-integer layers (`terminates`,
`reconstruct_mod`, the radix orbit) use modular arithmetic on the ratio
itself. The package's reason to exist is the D9 failure, so its own
pipeline must be incapable of committing it. `app_test.py` group 8 keeps
a live specimen of the float failure on file as the negative control.

### Rule 2 — Certificates or nothing (no overclaim)

A decision function returns one of exactly three things:
`cert_event`, `cert_not_event`, or `inconclusive`.
A certificate is issued **only** when structure *forces* the answer — e.g.
a Farey bracket `[a/b < x < c/d]` (with `cb − ad = 1`) that lies entirely
on one side of the boundary. A bracket that straddles returns
`inconclusive`. This mirrors the study's hardest-won lesson (the Hénon
domain): the correct output of an uncertifiable question is "inconclusive",
not the answer implied by whichever precision happened to be running.
Soundness is tested at margins of 2^-60 — below any float's granularity —
and at exact boundary hits, and coarse-cap cases where only `inconclusive`
or a provably correct coarse answer may appear.

### Rule 3 — Honesty about incompleteness

Where a method genuinely cannot apply, the machinery returns a marker of
incompleteness, never a plausible filler. The canonical case: a Hensel
anchor embedding requires the denominator to be invertible mod `m`; a split
prime modulus returns `None` — recorded as "not defined here", not as a
residue that happens to look right. Likewise the E5b runs record
the explicit numerator and denominator bit lengths at the mandated abort: the
measurement of the quadratic-map cost dichotomy *is* the abort, honestly
reported, not hidden.

### Rule 4 — Every claim carries its evidence tier

Following the parent study's Section-4 discipline, everything the package
asserts is sorted into one of three kinds, and the sorting is recorded in
`spec/THEOREM_LEDGER.md`:

1. **Numerical artifacts** — properties of arithmetic, not of models
   (float drift, stagnation floors, freeze steps). Reported, not treated
   as discoveries.
2. **Model dynamics** — truths that survive all precisions and are visible
   only with the exact instrument (the eta = 2/a boundary, the strict
   invariances, the conservation identity, the cap-aware step law).
3. **Labelled conjectures** — new-looking scalings (2^(p/2) attractor
   scale, freeze-step ~ precision-bits, the horizon law) kept explicitly at
   conjecture level with minimal cases and controls, ready for
   mathematical follow-up, never asserted as theorems.

The evidence tier is part of the record: a claim without its tier is
treated as not made.

### How the layers fit together

The package mirrors the study's own stack, bottom-up:

- **core** (D9 in constructive form): exact recursion; Farey/Stern–Brocot
  bracketing that localises an exact rational under a denominator cap;
  modular rational reconstruction — recovering the exact ratio from a
  single residue, i.e. round-tripping *without ever materialising*.
- **decide**: the consumer of brackets — the certificate oracle of Rule 2.
- **fibre**: the radix layer — the terminability decision and orbit
  structure (`1/7 -> 142857, period 6`) computed in pure integers, the
  study's radix-grid supplement turned into reusable machinery.
- **expand**: certified extensions — Hensel square anchors (lifting a
  residue m -> m^2 with audit), exact box-dilation counts verified against
  the totient closed form, and one-more-digit fibre stepping.
- **results**: recorded experiments replayed by the test suite, so the
  recorded numbers and the code cannot silently drift apart.

## Part III — WHAT: deliverables, claims, and limits

### What is delivered

- Working, tested machinery for exact decisions: `decide`, `terminates`,
  `orbit`, `reconstruct_mod`, `Anchor`, `visible_points`.
- An application test (`python -m pirg_lattice.app_test`, 26/26 groups)
  that replays the saved results and re-verifies every soundness contract
  named above on each run.
- A pre-registration (`spec/PREREGISTRATION.md`) written before the
  confirmatory batteries, and a findings ledger
  (`spec/THEOREM_LEDGER.md`) with the evidence tiers.
- Recorded batteries: E5b (the cap-aware law, verified exactly:
  log2_budget 8->7, 10->9, 12->11, 14->13, 16->15, 18->17), E5
  (the gradient-descent misclassification band), E1-E4 (horizon ladders).

### What is claimed

That for discrete decisions — zero, sign, regime, absorption, activation,
terminability — the certified-exact route is available today for affine
and rational updates, that it decides correctly exactly where float tests
fail silently at zero value gap, and that the machinery above implements
that route with certificates and honest refusal rather than guesses.

### What is *not* claimed

- **No general speed win.** The cost dichotomy is accepted as a boundary:
  quadratic-map denominators grow doubly-exponentially and the exact
  branch is infeasible past ~15-20 steps. The cap law turns that boundary
  into a measurement, not a defeat.
- **No long-horizon chaos certification.** For chaotic fate decisions
  beyond the certified window (the study's Hénon case), no finite precision
  certifies the answer — including this machinery's own graded extensions.
  The correct output there is `inconclusive`, and this package says so.
- **No theorem status for the scaling laws.** The precision-scaling,
  freeze-step, attractor-scale, and horizon laws are labelled conjectures
  with minimal cases and independent implementations, not proofs.
- **No claim beyond the screening domains.** The parent study's domains
  were deliberately small (1-2-D maps, an 8-cell PDE). Transfer to richer
  systems is future work (the study's recommended phase-2 battery:
  Lorenz-63 with rational Runge-Kutta, rank-reversal decisions, rational
  ReLU networks, shadow-execution for learned PDE solvers).

### Provenance

Package: `pirg_lattice`, companion machinery to the parent study above,
under the Geometric Language Machine (GLM) protocol and its Absolute
Exactness Protocol. Author: E. R. A. Craig (DigitalEuan), Pollok,
Auckland, New Zealand. The independent second-language check
(`independent_check.js`, Node.js BigInt rationals) reproduces the minimal
cases; the pre-registered event definitions and falsification conditions
are recorded in the parent study, Sections 2.3 and 5.
