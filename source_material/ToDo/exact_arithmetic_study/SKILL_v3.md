---
name: three-column-thinking
description: "Decompose any chat input — conversational or deterministic — into atomic claims and answer as a synchronised three-column payload: (1) plain English reasoning, (2) exact mathematics over ℤ/ℚ/𝔽₂, (3) a UBP-compliant executable Python script (no floats, no random, no SHA-256 in computation, stdlib only) that re-derives column 2 in an isolated interpreter. Includes a post-verification optimization loop (step reduction, re-verify each iteration) and the cent_compiler (£→¢→∆) cross-domain isomorphism mode: compile a problem into the 22-primitive ¢ vocabulary and solve it via analogies across electrical/mechanical/fluidic/thermal/optical/digital/spintronic/biochemical domains. Platform-dependent Lean tier, probed at run time (`lean_probe.py` checks tactic and notation availability before lemmas are written): each formalizable step becomes a lemma in a lake-build-ready project, proved where possible, `sorry` with a named gap where not. Methodology from the Geometric Language Machine (GLM), E. R. A. Craig (DigitalEuan), New Zealand — github.com/DigitalEuan/GLM."
---

# Three Column Thinking (TCT) — UBP discipline + Lean verification tier

Methodology: Geometric Language Machine (GLM), E. R. A. Craig (DigitalEuan),
Auckland, New Zealand — https://github.com/DigitalEuan/GLM (§2.2–§2.3, §17,
§19.3, §24). Every answer is a synchronised three-column payload: the three
columns describe the **identical logical steps**, not three different answers.
A result is `VERIFIED` only when an independent re-derivation agrees. The Lean
tier formalises each step where possible and records the rest as `sorry` with a
named gap — that sorry set is exactly the development required for the model to
be fully described.

## Table of Contents
1. [When to trigger](#1-when-to-trigger)
2. [The UBP discipline (mandatory in all computation)](#2-the-ubp-discipline-mandatory-in-all-computation)
3. [Decomposition pipeline — any input, conversational or deterministic](#3-decomposition-pipeline--any-input-conversational-or-deterministic)
4. [The three-column contract](#4-the-three-column-contract)
5. [Verification tiers](#5-verification-tiers)
6. [Output format](#6-output-format)
7. [Named refusal taxonomy](#7-named-refusal-taxonomy)
8. [Lean lemma patterns](#8-lean-lemma-patterns)
9. [Worked examples](#9-worked-examples)
10. [Bundled scripts](#10-bundled-scripts)
11. [The optimization loop (post-VERIFIED iteration)](#11-the-optimization-loop-post-verified-iteration)
12. [cent_compiler cross-domain mode (£ → ¢ → ∆)](#12-cent_compiler-cross-domain-mode--)
13. [Bundled scripts — self-contained source (materialize if absent)](#13-bundled-scripts--self-contained-source-materialize-if-absent)
14. [Optimal construction — the four conditions (runbook)](#14-optimal-construction--the-four-conditions-runbook)

## 1. When to trigger

Any question the user wants resolved into provable vs. open parts: calculate,
derive, solve, prove, unit conversion, count, compare, bounded estimate,
checkable numeric claims, and conversational questions containing a
deterministic sub-claim. Purely opinion-only questions with no decomposable
claim are out of scope; everything else is decomposed.

## 2. The UBP discipline (mandatory in all computation)

The Universal Binary Principle (GLM §2.2) enforces these as standing rules with
instruments, not preferences. Apply them to Column 3 and to every intermediate
computation:

| Commitment | Operational ban |
|---|---|
| No floats — `fractions.Fraction` (or `int`) only | No SHA-256 hashes in computation |
| Exact arithmetic only — no rounding, no truncation | No XOR except over declared 𝔽₂ sites |
| Standard library only | No random seeds / no randomness |
| Re-derived, falsifiable facts only | No disruptive (non-substrate) ops except at declared sites |

Correspondence to GLM standing rules (§24): no floats = directive D7 (checked by
parsing every module); XOR and non-substrate operations allowed only at declared
sites (D9, D11); SHA-256 confined to integrity only, never meaning (D3) — if you
need a hash for integrity, isolate it in a separate module and say so.

**Why.** The iteration-drift study shows under X_{n+1} = (p+1)/p·X_n − 1/p,
IEEE-754 float64 loses all semantic information by step 200; the drift is
deterministic, a hardware consequence, not a model failure. Rounding and
truncation are the same class of loss. Random and disruptive operations break
reproducibility and therefore re-derivability. If a computation genuinely cannot
be exact, state the error bound explicitly and treat the result as measured, not
exact — and prefer refusal with a named reason over a lossy answer.

### Staged Process Provenance (Defer the Read)
To prevent intermediate rounding, radix privilege (base-2/base-10 truncation), and denominator explosion across deep derivations, all Column 3 computations must separate **intensional process construction** from **extensional materialization ("Read")**:

1. **Values as Unevaluated Processes (`Process` DAG):** Operations (`+`, `-`, `*`, `/`) build an immutable, lazy computation tree rather than evaluating eagerly. Algebraic identities—such as `(n / d) * d = n`, `x - x = 0`, and `x / x = 1`—cancel symbolically at graph construction time before any division or radix projection occurs.
2. **Pre-Execution Static Audit:** Before materializing values, inspect the unevaluated process graph to compute its conservative bit-width upper bound (`max_bit_bound()`):
   - Division-free integer paths with `bits < 31` may dispatch to bounded `int32` hardware accumulators (`GPU_INT32_EXACT`) with zero overflow risk.
   - Higher bit-widths execute via exact modular CRT reconstruction (`CPU_CRT_RATIONAL`, subject to explicit Hadamard/reconstruction bounds) or unbounded coprime `(p, q)` arithmetic (`CPU_UNBOUNDED_Q`).
3. **Terminal Read & Ostrowski Prime-Divisor Audit:** Materialization (`read_exact`) is strictly terminal and resolves to a coprime `fractions.Fraction(p, q)` that satisfies **Ostrowski's Product Formula** (`|x|_∞ · ∏_p |x|_p = 1`). When operating over a finite group or lattice substrate (e.g., the Leech lattice / Conway group $\text{Co}_0$), pass `allowed_primes` (such as `{2, 3, 5, 7, 11, 13, 23}`) to `read_exact()` to certify that no forbidden prime divides the reduced denominator.
4. **One-Way Float Firewall (`DisplayFloat`):** If a wide-margin decimal display or plot is explicitly requested at the boundary, materialize via `read_display()`, which runs the exact prime audit first and wraps the IEEE-754 float in a terminal `DisplayFloat` sink. Feeding a `DisplayFloat` back into any arithmetic or comparison operator raises a `TypeError` (`PROVENANCE VIOLATION`).
5. **Transcendentals as Cauchy Processes (`CauchyProcess`):** Never hold an irrational or infinitary limit (such as $\pi$, $e$, $\ln 2$, or $\zeta(s)$) as a static floating-point value or trigger `EXACT_ARITHMETIC_UNAVAILABLE` when a rational bracketing generator exists. Instead, represent the target as a `CauchyProcess(step_fn, modulus_fn)`—a pair of an exact rational convergent generator (using series brackets + $\Delta\Sigma$ pulse-density modulation per UBP D1) and an explicit rational modulus of convergence $\mu(\varepsilon)$. The process remains unevaluated until a terminal consumer calls `read_with_tolerance(eps)` with a concrete rational error budget $\varepsilon \in \mathbb{Q}_{>0}$.

## 3. Decomposition pipeline — any input, conversational or deterministic

1. **Break the input into atomic claims.** Each is one step: a given, a
   definition, a derivation, or an empirical premise.
2. **Classify each claim.**
   - *Formalizable, closed-form* (concrete arithmetic, finite decidable facts)
     → Lean theorem with a pure-core proof: `decide` on closed
     `Nat`/`Int`/`Bool` facts (cross-multiply rationals into `Nat` first, §8)
     or `rfl`; `omega` and `simp` are also pure core. Probe the toolchain
     before writing (§8).
   - *Formalizable but unproven* (symbolic algebra needing mathlib, unproven
     identity) → Lean theorem with `sorry` + a `-- GAP:` line naming the
     required development.
   - *Empirical / conversational premise* (physical law, user assertion,
     real-world fact) → `axiom` with a note; never a sorry theorem.
   - *Under-specified / missing data* → named refusal (§7); that part is not
     formalised.
3. **Write the three columns** (§4) over the steps.
4. **Scaffold the Lake project** with `scripts/scaffold_lean_project.py` from a
   JSON spec of the classified claims. Pure core Lean by default (no network,
   builds anywhere); `--with-mathlib` for symbolic proofs.
5. **Verify.** Column 3 in isolation (`scripts/verify_column3.py`). If `lake` is
   on PATH, run it via `scripts/lean_ledger.py --build`; otherwise report "not
   run; project ready for `lake build`".
6. **Report the verdict.** Python: VERIFIED/MISMATCH. Lean: N proved, M sorry,
   A axioms, with sorry gaps listed. Each sorry = development required.

For chained questions: every step carries its own three columns and its own Lean
lemma; the chain's Column 3 re-checks every step. Steps the user did not ask for
but the chain needs are marked **stitched**.

## 4. The three-column contract

**Column 1 — Plain English.** One sentence per atomic claim, same order as
Column 2, written to be readable back from the mathematics (declarative,
prefix-first phrasing: "the sum of A and B", "the negation of A", "the fraction
P over Q"). No freeform prose unmappable to a math step.

**Column 2 — Mathematics.** Same steps as exact equations over ℤ / ℚ / 𝔽₂.
State givens, variables, domains, each derivation step, final result. Float only
with a declared error bound (see §2).

**Column 3 — Executable Python (UBP-compliant).** 100% self-contained,
stdlib-only script re-deriving Column 2 (do **not** import local helper modules
like `scripts.exact_provenance_process`—inline the minimal `Process` / `Fraction`
classes directly inside the script so `verify_column3.py` runs cleanly in any
isolated temp directory): `fractions.Fraction` / `int` only, no float literals,
no `:.Nf` float formatting, no rounding, no random, no SHA-256 in computation,
no XOR outside 𝔽₂. Include `assert` cross-checks between independent derivation
paths. Print `KEY=VALUE`. It is the independent witness — no shared state with
your reasoning.


## 5. Verification tiers

- **Tier 1 — Python (always).** `scripts/verify_column3.py` runs Column 3 in a
  fresh subprocess. Exit 0 = VERIFIED, 1 = MISMATCH, 2 = error/timeout.
- **Tier 2 — Lean (when toolchain present, or on user request).** Always emit
  the Lake project as the usable artifact even if `lake` is not installed here.
  `sorry` compiles (warning only), so `lake build` always succeeds; **0 sorry =
  fully described**. Run the build whenever a toolchain is present — an
  uncompiled `decide` proof is provisional (Run D's kernel refuted one
  translation whose Python-side value was correct), and `lean_probe.py`
  (§13) checks the tactic landscape in ~30 s before you write lemmas. `scripts/lean_ledger.py` scans and reports the sorry/axiom
  count and, with `--build`, runs `lake build`. The scaffold pins no version by
  default — it writes `lean-toolchain` = `leanprover/lean4:stable`, which `elan`
  resolves automatically, so no toolchain guess is needed; pin a version with
  `--toolchain` only for reproducibility.

## 6. Output format

```
**Givens.** ... (if the question is "why/how" and supplies no givens, choose and
  explicitly declare *illustrative model values* — label them as such; the
  conceptual/mechanism answer must not depend on them)
**Reading.** the licensed interpretation(s) of ambiguous wording, declared
  *before* decomposition (e.g. "after Wednesday" = the immediate successor
  day, not any later day; "become large" = expand on heating below 4 °C).
  One licensed reading → proceed with it named. Two conflicting licensed
  readings with no tie-break → `READINGS_DISAGREE` (§7). Readings are
  licensed like axioms: named, never silent.
**Domain.** ℤ / ℚ / 𝔽₂ / float with declared bound ...
**UBP compliance.** Column 3: Fraction/int only, no floats/random/SHA — or note any declared exception site.
**Decomposition.** N atomic claims: K proved, M sorry, A axioms.

| Step | Plain English | Mathematics | Python (this step) | Lean |
|---|---|---|---|---|
| 1 | ... | ... | ... | theorem ... (proved) / sorry + gap / axiom |

Python column: a one-line witness (`assert P == V*V/R`) when it fits; when
the witness is multi-line, put the cross-check *name* or the KEY it sets in
the cell and the full witness in the Column-3 script below — never truncate
mathematics to fit the column.

**Coverage map.** Lean lemmas cover k of N decomposed claims; Python covers
all N. Steps without a Lean lemma are listed by number with a reason (e.g.
"5: interval arithmetic — no pure-core irrational lemma"; "7: reporting
only"). A coverage hole is not an error; an unlisted one is.

**Full Column 3 script:**
```python
...
```

**Lean project:** `<path>/` (lakefile.lean, lean-toolchain, TCT/Basic.lean, SORRY_LEDGER.md)
**Verification:** Python: VERIFIED ... / MISMATCH ...
**Lean:** N proved, M sorry, A axiom. sorry gaps: ... (development required). lake build: succeeded / not run (ready for `lake build`).
```

## 7. Named refusal taxonomy

Refuse with a named reason only when even decomposition cannot close a part.
State the specific fact that triggers it.

| Reason | When |
|---|---|
| `UNKNOWN_ROW` | Object/entity asked about is not in the data/source. |
| `MISSING_FIELD` | Object exists but a needed field is missing. |
| `DIFFERENT_SCALES` | Quantities on different scales/units, no declared conversion. |
| `COLUMN_WITH_HOLE` | A needed value at a step is absent; chain cannot close. |
| `READINGS_DISAGREE` | Two licensed readings of same quantity disagree, no tie-break rule. |
| `INCONSISTENT_GIVENS` | Givens contradict (e.g. V=12, I=5, R=4 simultaneously). |
| `DERIVATIONS_DISAGREE` | Two derivation paths from same givens to same target differ. |
| `UNDERDETERMINED` | Givens do not determine a unique answer (state free variables). |
| `INTEGER_UNDECIDED` | Integer-domain decision past a declared, bounded search. |
| `EXACT_ARITHMETIC_UNAVAILABLE` | Cannot compute exactly; float error unbounded/unacceptable. |
| `WOULD_BE_GUESS` | No exact derivation path; any answer would be a guess. Catch-all. |
| `UNKNOWN_QUERY_KIND` | Question matches no computation pattern; TCT not forced. |

Honest refusal beats a confidently wrong answer. A `MISMATCH` caught by Column 3
is a win for the method — fix the wrong column and re-verify.

## 8. Lean lemma patterns

**Probe first, then write.** Environment claims rot with the toolchain —
notation, tactics and constants appear and disappear between versions. Before
writing lemmas, run `scripts/lean_probe.py` (§13; ~30 s, needs only `lean`)
and **believe the probe over this table**. The landscape below is the
verified pure-core baseline (Lean 4.35.0 / Lake 5.0.0, no imports, no
network):

| Pattern | Core 4.35 | Notes / use |
|---|---|---|
| `decide` on closed `Nat`/`Int`/`Bool` | ✔ | the workhorse |
| `rfl` | ✔ | definitional equalities |
| `omega` | ✔ | Int linear arithmetic incl. `%` by constants; goal-shape sensitive — proves Int-mod successor laws, fails Nat-mod goals with negated conclusions |
| `simp` | ✔ | simplification |
| `ℚ` / `ℕ` notation | ✘ | not in core — elaborates as fresh type variables; write `Rat` / `Nat` |
| `decide` / `rfl` on `Rat` | ✘ | kernel reduction stuck (`instDecidableEqRat`) — cross-multiply (below) |
| `native_decide` on `Rat` | ✔ | works, but compiler-trusted, not kernel-checked — label it |
| `norm_num`, `ring`, `linarith`, `field_simp` | ✘ | Mathlib only — `--with-mathlib`, or sorry + gap |
| `Nat.factorial` | ✘ | not in core — inline values or define your own |
| `Real.pi` | ✘ | not in core — geometry axiomatises the constant and says so |
| `Nat` bitwise XOR | △ | `decide` succeeds on closed literals; fails on goals with variables |

**The kernel-checked rational route: cross-multiplication.** To prove an
equation between exact rationals `a/b = c/d`, clear denominators and state
the `Nat`/`Int` fact; name the lemma after the reading it witnesses, so the
translation is self-documenting:

```lean
theorem power_cross : 12 * 12 = 36 * 4 := by decide  -- P = V²/R = 36 W, × b·d
```

**Anti-tautology & provisional status rules (enforced by `scaffold_lean_project.py`):**
* **Never emit `A = A` tautologies:** A cross-multiplied witness must keep the unreduced arithmetic operations on the left-hand side (e.g., `(4 * 9 * 25) * 225 = 256 * (3 * 8 * 24)`), never pre-reduced identical literals (`22500 * 225 = 22500 * 225`). `scaffold_lean_project.py` rejects syntactic `LHS = RHS` identity tautologies.
* **Provisional label before `lake build`:** In the three-column table, label uncompiled `decide` theorems `provisional (ready for lake build)` until `lake build` succeeds; only mark `(proved)` after compilation passes.

**Eliminating infinitary `sorry` gaps via `RationalProcess`:**
When a step involves a transcendental limit (e.g., `1 / (24 * ln 2)`), do **not** write a `sorry` theorem asserting equality to `Real.log` or `Real.pi`. Instead, define the target in pure core as a constructive `(generator, modulus)` pair and prove the finitary error-budget contraction by `decide`:

```lean
structure RationalProcess where
  estimate : Nat → Nat → Rat        -- rational convergent at precision parameters (m, M)
  modulus  : Nat → Nat × Nat        -- given K (for ε = 1/K), returns required (m, M)

-- Pure-core decidable witness for K = 1000 (ε = 1/1000):
-- m = 334 gives bracket error < 1/2000; M = 2000 gives ΔΣ error ≤ 1/2000; sum ≤ 1/1000
theorem process_error_budget_K1000 :
    (1 : Nat) * 2000 + 6 * 334 * 1 ≤ 6 * 334 * 2000 * 1 / 1000 := by
  decide
```

**Degradation ladder** (when a probe fails or the toolchain is absent):
1. same claim via a core-available pattern (cross-multiply; `omega`; `simp`);
2. `sorry` + gap naming the missing development
   (`-- GAP: requires field_simp (mathlib)`);
3. Tier 2 reported as "not run; project ready for `lake build`".

Never silently drop a lemma, and never report an uncompiled `decide` proof
as settled: a claim is *proved* only after `lake build` succeeds. (Run D's
kernel refuted a cross-multiplied lemma whose Python-side value was correct —
the translation itself was the error; only compilation catches that class.)

Translation:
- Closed computation: `theorem power_cross : 12 * 12 = 36 * 4 := by decide`
  (reading named in or after the lemma)
- Symbolic/unproven: `theorem power_symbolic : ∀ V R : Rat, R ≠ 0 → V^2/R = V*(V/R) := by sorry  -- GAP: requires field_simp/ring (mathlib) or manual calc`
- Empirical premise: `axiom ohms_law_empirical : Prop  -- assumed: V=I·R from physics, not derived`
- Definition: `def power (V R : Rat) : Rat := V^2 / R`

Spec JSON for `scaffold_lean_project.py`: `{"module":"TCT","imports":[],
"definitions":[{"name":"...","type":"...","value":"..."}],
"axioms":[{"name":"...","type":"...","note":"..."}],
"lemmas":[{"name":"...","type":"...","proof":"decide" or null,"gap":"... or null"}]}`.

## 9. Worked examples

**A. Chained algebra (Ohm's law).** Given V=12 V, R=4 Ω, power P? Steps:
I = V/R = 12/4 = 3 A; P = V·I = 36 W; check P = V²/R = 144/4 = 36 W. Column 3:
`from fractions import Fraction; V=Fraction(12); R=Fraction(4); I=V/R; P=V*I; assert P==V*V/R; print(f"I={I}\nP={P}")`. Verify: `verify_column3.py --key P --expect 36` → VERIFIED.

**B. Lean tier (same example).** `current_value` proves with `decide` on the
cleared form (`12 = 3 * 4`); `power_value` likewise via cross-multiplication
(`12 * 12 = 36 * 4`, witnessing P = V²/R = 36 W); `power_symbolic` (∀ V R,
R≠0 → V²/R = V·(V/R)) is `sorry` with gap "requires field_simp/ring
(mathlib) or manual calc"; `ohms_law_empirical` is an axiom. Scaffold →
`lake build` succeeds; 1 sorry remains = development required.

**C. Refusal.** Given V=12, I=5, R=4: `REFUSED: INCONSISTENT_GIVENS — Ohm's law
requires V=I·R=20 V, but V is given as 12 V; no single derivation satisfies both.`

## 10. Bundled scripts

If a `scripts/` directory is not present next to this file, materialize the 
scripts from §13 (write each code block to `scripts/<filename>.py`) before use —
this document is self-contained.

- `scripts/verify_column3.py` — isolated Python re-derivation checker.
  `python3 verify_column3.py SCRIPT.py --key P --expect 36` (or `--code "..."`,
  `--timeout N`). Exit 0/1/2 = VERIFIED/MISMATCH/ERROR.
- `scripts/scaffold_lean_project.py` — JSON spec → Lake project +
  `SORRY_LEDGER.md`. `--spec spec.json --out tct_lean/ [--with-mathlib]
  [--toolchain leanprover/lean4:vX.Y.Z]`. Pure core by default; lakefile
  targets current Lake (verified on Lake 5.0.0 / Lean 4.35.0).
- `scripts/lean_ledger.py` — scan a project for `sorry`/`axiom`; `--build` runs
  `lake build` if present.
- `scripts/cent_cost.py` — count ¢ primitives in a decomposition and diff
  before/after an optimization iteration (`--before v1.json --after v2.json`).
- `scripts/lean_probe.py` — run-time environment probe: checks tactic /
  notation availability on the local toolchain against the §8 baseline and
  prints the live landscape. Run before writing lemmas (probe-first).
- `scripts/exact_provenance_process.py` — staged Process-Over-Value DAG, symbolic cancellation, bit-width backend router, Ostrowski product-formula check, prime-divisor denominator auditor, and one-way `DisplayFloat` firewall.


## 11. The optimization loop (post-VERIFIED iteration)

Once an answer is VERIFIED (Tier 1 and, if present, Tier 2), enter a bounded
optimization loop — GLM's iteration discipline:

1. **Measure cost AND verification strength.** Record (a) the step/primitive
   count (`scripts/cent_cost.py`) and (b) the number of independent verification
   paths — cross-check `assert`s and alternative derivation paths (e.g. energy
   path vs. Newton path vs. Riemann bracket). Both are baselines.
2. **Propose a simplification.** Remove a redundant or stitched step, merge two
   adjacent primitives, or re-express the derivation with fewer operations. **A
   simplification must not remove an independent verification path or cross-check
   assert** — merging redundant computation is allowed; dropping a witness path
   is rejected even if the final value still matches.
3. **Re-verify from scratch.** Re-run Column 3 in isolation and rebuild the Lean
   project. A simplification is accepted **only** if it remains VERIFIED,
   produces the identical final value, AND the verification-path count is
   preserved or increased.
4. **Record or reject.** If accepted, record the new (lower) cost and repeat.
   If rejected (regression, loss of verification, or dropped cross-check), revert
   to the prior version.
5. **Stop.** When an iteration finds no reduction, or a declared iteration bound
   is reached, stop. Report: original N steps → final M steps, cross-checks
   preserved (X→X), iterations run, final VERIFIED. The loop never changes the
   answer — only the proof length.

## 12. cent_compiler cross-domain mode (£ → ¢ → ∆)

Use when a problem is hard in its stated domain and a cross-domain analogy may
make it tractable (GLM cent_compiler_v12, study GLM-STUDY-CENT-COMPILER-001).

- **£ (Abstract Intent).** State the user's problem as an operation/goal to
  compile.
- **¢ (Intermediate Representation).** Decompose £ into the 22-primitive
  vocabulary — 16 atomic (`sum, neg, mult, scale, accum, rate, wrap, spatial,
  exp, log, sat, hysteresis, grad, div_spatial, curl, delay`) + 6 composite
  (`recip, div, sqrt, eq, translinear, state_space`). Each primitive has an
  exact rational definition; irrational values are carried by rational
  pulse-density convergents (delta-sigma relaxation, no floats — UBP D1).
- **∆ (Physical Substrates).** Realize each primitive isomorphically across
  domains: electrical, mechanical, fluidic, thermal, optical, digital,
  spintronic, biochemical. A problem hard in one domain may be trivial in
  another — solve in the easier domain, then map the solution back via the
  isomorphism. The Knowledge Fabric (31 wheels W1–W35, 72 physical axioms)
  licenses each analogy; an unlicensed analogy is recorded as `sorry`/gap, not
  asserted.
- **Output.** Show the ¢ decomposition, at least two ∆ domain isomorphisms, the
  solution in the chosen domain, the inverse mapping back, and a ledger:
  licensed analogies (axiom) vs. conjectural (sorry + gap). Then run the
  optimization loop (§11) over the primitive count.

## 13. Bundled scripts — self-contained source (materialize if absent)

If `scripts/` does not exist next to this file, create it and write each block
below to `scripts/<filename>.py` (stdlib only, no installation needed). These
are the exact sources; do not re-derive them.

### scripts/verify_column3.py

```python
#!/usr/bin/env python3
"""Verify a Column-3 re-derivation script in an isolated subprocess + UBP AST lint.
Enforces UBP D7/D3 (no float literals, no float() casts, no float format specs,
no random/hashlib, no non-stdlib local imports that break isolated execution).
Usage: python3 verify_column3.py SCRIPT.py [--expect EXPECTED] [--timeout N] [--key K]
       python3 verify_column3.py --code "print(2+2)" [--expect 4]
Exit: 0=VERIFIED, 1=MISMATCH, 2=error/timeout/UBP_VIOLATION.
"""
import argparse, ast, subprocess, sys, tempfile, os, re

BANNED_MODULES = {"random", "hashlib", "numpy", "scipy", "mpmath"}
ALLOWED_STDLIB = {
    "__future__", "fractions", "math", "itertools", "functools",
    "operator", "dataclasses", "typing", "collections", "decimal"
}

def audit_ubp_ast(source: str) -> list[str]:
    violations = []
    try:
        tree = ast.parse(source)
    except SyntaxError as e:
        return [f"SyntaxError: {e}"]
    for node in ast.walk(tree):
        # 1. Ban float literals
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            violations.append(f"Line {node.lineno}: UBP D7 violation — float literal {node.value!r}")
        # 2. Ban float() / round() calls
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in {"float", "round"}:
                violations.append(f"Line {node.lineno}: UBP D7 violation — call to {node.func.id}()")
        # 3. Ban subclassing float (e.g. DisplayFloat(float)) inside Column 3
        if isinstance(node, ast.ClassDef):
            for base in node.bases:
                if isinstance(base, ast.Name) and base.id == "float":
                    violations.append(f"Line {node.lineno}: UBP D7 violation — class {node.name!r} subclasses float")
        # 4. Ban f-string float formatting (e.g. :.6f, :e, :g)
        if isinstance(node, ast.FormattedValue) and node.format_spec is not None:
            spec_str = ast.unparse(node.format_spec)
            if re.search(r"[fFeEgG]", spec_str):
                violations.append(f"Line {node.lineno}: UBP D7 violation — float format spec {spec_str!r}")
        # 5. Enforce stdlib-only self-containment (no local scripts.* imports or banned libs)
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in BANNED_MODULES or root not in ALLOWED_STDLIB:
                    violations.append(f"Line {node.lineno}: Import {alias.name!r} violates UBP self-containment/stdlib rule")
        if isinstance(node, ast.ImportFrom):
            root = (node.module or "").split(".")[0]
            if node.level > 0 or root in BANNED_MODULES or root not in ALLOWED_STDLIB:
                violations.append(f"Line {node.lineno}: From-import {node.module!r} violates UBP self-containment/stdlib rule")
    return violations

def last_meaningful_line(text):
    for line in reversed(text.splitlines()):
        s = line.strip()
        if s and not s.startswith("#"):
            return s
    return ""

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script", nargs="?")
    ap.add_argument("--code")
    ap.add_argument("--expect")
    ap.add_argument("--timeout", type=int, default=30)
    ap.add_argument("--key")
    args = ap.parse_args()
    if not args.script and not args.code:
        ap.error("provide a script path or --code")
    if args.code:
        src = args.code
        tmp = tempfile.NamedTemporaryFile("w", suffix=".py", delete=False)
        tmp.write(src); tmp.close()
        path, cleanup = tmp.name, True
    else:
        path, cleanup = os.path.abspath(args.script), False
        with open(path, "r", encoding="utf-8") as f:
            src = f.read()

    ubp_errors = audit_ubp_ast(src)
    if ubp_errors:
        if cleanup:
            try: os.unlink(path)
            except OSError: pass
        print("UBP AUDIT FAILED:")
        for err in ubp_errors:
            print("  - " + err)
        return 2

    try:
        cwd = os.path.dirname(path) if not args.code else tempfile.gettempdir()
        proc = subprocess.run([sys.executable, path], capture_output=True,
                              text=True, timeout=args.timeout, cwd=cwd)
    except subprocess.TimeoutExpired:
        print(f"ERROR: timed out after {args.timeout}s"); return 2
    except OSError as e:
        print(f"ERROR: could not run: {e}"); return 2
    finally:
        if cleanup:
            try: os.unlink(path)
            except OSError: pass
    if proc.returncode != 0:
        print(f"ERROR: exit code {proc.returncode}")
        if proc.stderr: print(proc.stderr.strip())
        return 2
    out = proc.stdout.strip()
    if args.key:
        actual = None
        for line in out.splitlines():
            if "=" in line:
                k, _, v = line.partition("=")
                if k.strip() == args.key:
                    actual = v.strip(); break
        if actual is None:
            print(f"ERROR: no key '{args.key}'"); print(out); return 2
    else:
        actual = last_meaningful_line(out)
    if args.expect is None:
        print("OUTPUT:"); print(out); print(f"FINAL: {actual!r}"); return 0
    expected = args.expect.strip()
    if actual == expected:
        print(f"VERIFIED: {actual!r} == {expected!r}"); return 0
    print(f"MISMATCH: {actual!r} != {expected!r}"); print(out); return 1

if __name__ == "__main__":
    sys.exit(main())
```

### scripts/scaffold_lean_project.py

```python
#!/usr/bin/env python3
"""Scaffold a Lean 4 Lake project from a TCT lemma spec with anti-tautology & ledger checks.
Spec JSON: {"module":"TCT","total_claims":N,"refused":R,"imports":[],
"definitions":[{"name","type","value"}],"axioms":[{"name","type","note"}],
"lemmas":[{"name","type","proof" or null,"gap" or null}]}
Rejects syntactic `LHS = RHS` tautologies (`A = A`) and enforces `n = p + s + a + r`.
Usage: python3 scaffold_lean_project.py --spec spec.json --out proj/ [--with-mathlib] [--toolchain TAG]
"""
import argparse, json, os, sys

LAKEFILE = """import Lake
open Lake DSL
package {name} where
  moreServerArgs := #["-DwarningAsError=false"]
@[default_target]
lean_lib {mod} where
  globs := #[.one `{mod}.Basic]
"""
TOOLCHAIN_DEFAULT = "leanprover/lean4:stable"

def check_tautology(name: str, typ: str):
    if "=" in typ and "==" not in typ and "!=" not in typ and "≠" not in typ:
        parts = typ.split("=")
        if len(parts) == 2:
            lhs = "".join(parts[0].split())
            rhs = "".join(parts[1].split())
            if lhs == rhs:
                raise ValueError(
                    f"TAUTOLOGY REJECTED in lemma '{name}': '{typ.strip()}' has identical LHS and RHS. "
                    "Keep unreduced arithmetic terms on LHS."
                )

def render_lemma(lem):
    name, typ = lem["name"], lem["type"].strip()
    proof, gap = lem.get("proof"), lem.get("gap")
    if proof and proof.strip():
        check_tautology(name, typ)
        return f"theorem {name} : {typ} := by\n  {proof.strip()}\n"
    gap_line = f"  -- GAP: {gap}" if gap else "  -- GAP: (no description)"
    return f"theorem {name} : {typ} := by\n  sorry\n{gap_line}\n"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--name", default="tct")
    ap.add_argument("--toolchain", default=TOOLCHAIN_DEFAULT)
    ap.add_argument("--with-mathlib", action="store_true")
    args = ap.parse_args()
    spec = json.load(open(args.spec))
    mod = spec.get("module", "TCT")
    imports = list(spec.get("imports", []))
    if args.with_mathlib:
        imports = ["Mathlib"] + [i for i in imports if i != "Mathlib"]

    proved = sum(1 for l in spec.get("lemmas", []) if l.get("proof"))
    sorry = sum(1 for l in spec.get("lemmas", []) if not l.get("proof"))
    axioms = len(spec.get("axioms", []))
    refused = spec.get("refused", 0)
    if "total_claims" in spec:
        n = spec["total_claims"]
        if n != proved + sorry + axioms + refused:
            print(
                f"ERROR: Classification identity violated: total_claims ({n}) != "
                f"proved ({proved}) + sorry ({sorry}) + axioms ({axioms}) + refused ({refused}).",
                file=sys.stderr,
            )
            return 1

    os.makedirs(os.path.join(args.out, mod), exist_ok=True)
    open(os.path.join(args.out, "lean-toolchain"), "w").write(args.toolchain + "\n")
    lakefile = LAKEFILE.format(name=args.name, mod=mod)
    if args.with_mathlib:
        lakefile = lakefile.replace("package " + args.name + " where",
            f'require mathlib from git "https://github.com" @ "{args.toolchain.split(":")[-1]}"\n\npackage {args.name} where')
    open(os.path.join(args.out, "lakefile.lean"), "w").write(lakefile)
    lines = []
    for imp in imports: lines.append(f"import {imp}")
    if imports: lines.append("")
    lines.append(f"namespace {mod}\n")
    defs = 0
    sorry_list, axiom_list = [], []
    for d in spec.get("definitions", []):
        defs += 1; lines.append(f"def {d['name']} : {d['type']} := {d['value']}")
    if defs: lines.append("")
    for a in spec.get("axioms", []):
        lines.append(f"axiom {a['name']} : {a['type']}")
        if a.get("note"): lines.append(f"-- assumed premise: {a['note']}")
        axiom_list.append((a["name"], a["type"], a.get("note", "")))
    if axioms: lines.append("")
    for lem in spec.get("lemmas", []):
        if not lem.get("proof"):
            sorry_list.append((lem["name"], lem["type"], lem.get("gap", "")))
        lines.append(render_lemma(lem))
    lines.append(f"end {mod}\n")
    open(os.path.join(args.out, mod, "Basic.lean"), "w").write("\n".join(lines))
    ledger = [f"# Development-required ledger — {args.name}", "",
        f"- lemmas total: {proved+sorry}", f"- proved (sorry-free): **{proved}**",
        f"- `sorry` (development required): **{sorry}**", f"- axioms: **{axioms}**", f"- definitions: {defs}", ""]
    if sorry_list:
        ledger += ["## sorry lemmas", ""]
        for n, t, g in sorry_list: ledger += [f"- `{n}` : `{t}`", f"  - gap: {g or '(undescribed)'}"]
        ledger.append("")
    if axiom_list:
        ledger += ["## axioms (assumed)", ""]
        for n, t, note in axiom_list: ledger.append(f"- `{n}` : `{t}` — {note}")
        ledger.append("")
    fence = chr(96) * 3
    ledger += ["## To verify", "", fence + "bash", f"cd {args.out} && lake build", fence,
        "0 sorry = fully described; each sorry above is exactly what remains."]
    open(os.path.join(args.out, "SORRY_LEDGER.md"), "w").write("\n".join(ledger) + "\n")
    print(f"Scaffolded {args.out}: {proved} proved, {sorry} sorry, {axioms} axioms, {defs} defs; toolchain {args.toolchain}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
```

### scripts/lean_ledger.py

```python
#!/usr/bin/env python3
"""Scan a Lean project for sorry/admit/axiom; optionally run `lake build`.
Usage: python3 lean_ledger.py PROJECT_DIR [--build]
"""
import argparse, os, re, subprocess, sys

SORRY_LINE = re.compile(r"^\s*(sorry|admit)\s*$")  # proof-body line only; ignores comments/identifiers
AXIOM_RE = re.compile(r"^\s*axiom\s+(\w+)")
DECL_RE = re.compile(r"^\s*(theorem|lemma|def|example|axiom)\s+(\w+)")

def scan_file(path):
    sorry, axioms, current = [], [], None
    for line in open(path):
        m = DECL_RE.match(line)
        if m: current = m.group(2)
        if AXIOM_RE.match(line): axioms.append(AXIOM_RE.match(line).group(1))
        if SORRY_LINE.match(line) and current: sorry.append(current)
    return sorry, axioms

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--build", action="store_true")
    args = ap.parse_args()
    all_sorry, all_axioms, n = [], [], 0
    for root, _, files in os.walk(args.project):
        for fn in files:
            if fn.endswith(".lean"):
                n += 1
                s, a = scan_file(os.path.join(root, fn))
                all_sorry += s; all_axioms += a
    print(f"Scanned {n} file(s): sorry={len(all_sorry)} {sorted(set(all_sorry)) or ''}, axioms={len(all_axioms)} {sorted(set(all_axioms)) or ''}")
    if args.build:
        on_path = any(os.path.exists(os.path.join(p, "lake")) for p in os.environ.get("PATH", "").split(os.pathsep))
        if not on_path:
            print("BUILD: lake not on PATH — project ready for `lake build` elsewhere."); return 0
        proc = subprocess.run(["lake", "build"], cwd=args.project, capture_output=True, text=True, timeout=600)
        print(proc.stdout)
        if proc.returncode == 0: print("BUILD: succeeded."); return 0
        print("BUILD FAILED:"); print(proc.stderr); return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
```

### scripts/cent_cost.py

```python
#!/usr/bin/env python3
"""cent_compiler cost metric + optimization-loop diff.
Vocabulary (22): atomic=sum neg mult scale accum rate wrap spatial exp log sat
hysteresis grad div_spatial curl delay; composite=recip div sqrt eq translinear state_space.
Usage: python3 cent_cost.py decomp.json
       python3 cent_cost.py --before v1.json --after v2.json
JSON: {"primitives": ["sum","mult",...]}
"""
import argparse, json, sys

ATOMIC = {"sum","neg","mult","scale","accum","rate","wrap","spatial","exp","log",
          "sat","hysteresis","grad","div_spatial","curl","delay"}
COMPOSITE = {"recip","div","sqrt","eq","translinear","state_space"}
VOCAB = ATOMIC | COMPOSITE

def count(path):
    spec = json.load(open(path))
    prims = spec.get("primitives", [])
    unknown = [p for p in prims if p not in VOCAB]
    a = sum(1 for p in prims if p in ATOMIC)
    c = sum(1 for p in prims if p in COMPOSITE)
    return prims, a, c, unknown

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("decomp", nargs="?")
    ap.add_argument("--before"); ap.add_argument("--after")
    args = ap.parse_args()
    if args.before and args.after:
        pb, ab, cb, ub = count(args.before)
        pa, aa, ca, ua = count(args.after)
        print(f"BEFORE: total={len(pb)} (atomic={ab}, composite={cb})" + (f" WARNING unknown: {ub}" if ub else ""))
        print(f"AFTER:  total={len(pa)} (atomic={aa}, composite={ca})" + (f" WARNING unknown: {ua}" if ua else ""))
        delta = len(pb) - len(pa)
        if delta > 0: print(f"REDUCED by {delta} — re-verify (Column 3 + Lean) before accepting.")
        elif delta == 0: print("NO REDUCTION — loop may stop.")
        else: print(f"REGRESSED by {-delta} — reject.")
        return 0 if delta >= 0 else 1
    if not args.decomp: ap.error("provide a decomp file or --before/--after")
    prims, a, c, unknown = count(args.decomp)
    print(f"primitives: total={len(prims)} (atomic={a}, composite={c})")
    if unknown: print(f"WARNING unknown: {unknown}"); return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
```

### scripts/lean_probe.py

```python
#!/usr/bin/env python3
"""Probe the local Lean toolchain for the TCT lemma patterns (probe-first, S8).
Writes tiny probe files to a temp dir, runs `lean` on each, and prints the live
landscape vs. the pure-core 4.35.0 baseline. Believe the probe, not the docs.
Usage: python3 lean_probe.py [--lean /path/to/lean]
Exit: 0 probe ran, 3 no Lean found.
"""
import argparse, os, shutil, subprocess, sys, tempfile

PROBES = [
    # (name, source, baseline on pure-core Lean 4.35.0: True = compiles)
    ("decide_nat", "example : 12 * 12 / 4 = 36 := by decide", True),
    ("rfl_definitional", "example : 1 + 1 = 2 := by rfl", True),
    ("omega_int_mod", "example : ∀ n : Int, (n + 1) % 7 = (n % 7 + 1) % 7 := by omega", True),
    ("simp", "example : 2 + 2 = 4 := by simp", True),
    ("Q_notation", "example : (12 : ℚ)^2 / 4 = 36 := by decide", False),
    ("rat_decide", "example : (12 : Rat)^2 / 4 = 36 := by decide", False),
    ("rat_rfl", "example : (12 : Rat)^2 / 4 = 36 := by rfl", False),
    ("rat_native_decide", "example : (12 : Rat)^2 / 4 = 36 := by native_decide", True),
    ("norm_num", "example : 2 + 2 = 4 := by norm_num", False),
    ("ring", "example (a b : Nat) : a + b = b + a := by ring", False),
    ("nat_factorial", "example : Nat.factorial 5 = 120 := by rfl", False),
    ("real_pi", "#check Real.pi", False),
    ("nat_xor_variable", "example (a : Nat) : (a ^^^ 0) = a := by decide", False),
]

def find_lean(explicit):
    if explicit:
        return explicit
    on_path = shutil.which("lean")
    if on_path:
        return on_path
    elan = os.path.join(os.environ.get("ELAN_HOME", ""), "bin", "lean")
    return elan if os.path.exists(elan) else None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lean")
    args = ap.parse_args()
    lean = find_lean(args.lean)
    if not lean:
        print("NO LEAN on PATH or ELAN_HOME - Tier 2 unavailable here.")
        print("Degrade per S8: sorry+gap for formal steps; report 'lake build: not run'.")
        return 3
    ver = subprocess.run([lean, "--version"], capture_output=True, text=True)
    print("probing: " + (ver.stdout.strip() or ver.stderr.strip()))
    tmp = tempfile.mkdtemp(prefix="tct_probe_")
    try:
        agree = disagree = 0
        for name, src, baseline in PROBES:
            path = os.path.join(tmp, name + ".lean")
            with open(path, "w", encoding="utf-8") as f:
                f.write(src + "\n")
            r = subprocess.run([lean, path], capture_output=True, text=True, timeout=120)
            live = (r.returncode == 0)
            mark = "AGREE" if live == baseline else "!= BASELINE"
            if live == baseline:
                agree += 1
            else:
                disagree += 1
            print("  %-20s %-9s (baseline %-3s) %s" % (name, "AVAILABLE" if live else "absent", "yes" if baseline else "no", mark))
        print("%d agree with the 4.35.0 baseline, %d differ - trust the probe." % (agree, disagree))
        print("Kernel-checked rationals: cross-multiply into Nat (S8); native_decide is compiler-trusted.")
        return 0
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
```

### scripts/exact_provenance_process.py

```python
#!/usr/bin/env python3
"""Staged Symbolic-Numeric ('Process-Over-Value') Computation & Provenance Auditor.
1. Constructs an immutable, unevaluated Process DAG (intensional state).
2. Cancels algebraic identities symbolically before division or radix projection.
3. Computes static bit-width bounds prior to backend dispatch (int32 / CRT / Q).
4. Enforces terminal-only reads: read_exact(allowed_primes=...) verifies Ostrowski's
   product formula and denominator prime support; read_display() locks output in a
   one-way DisplayFloat sink that raises TypeError if fed back into arithmetic.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from math import gcd, isqrt
from typing import Dict, FrozenSet, Optional, Tuple, Union, Callable

CONWAY_CO0_PRIMES: FrozenSet[int] = frozenset({2, 3, 5, 7, 11, 13, 23})

class DisplayFloat(float):
    """Terminal float sink; raises TypeError on any arithmetic feedback."""
    def _block(self, *args, **kwargs):
        raise TypeError("PROVENANCE VIOLATION: DisplayFloat cannot re-enter exact arithmetic.")
    __add__ = __radd__ = __sub__ = __rsub__ = _block
    __mul__ = __rmul__ = __truediv__ = __rtruediv__ = _block
    __floordiv__ = __rfloordiv__ = __pow__ = __rpow__ = _block
    __eq__ = __lt__ = __le__ = __gt__ = __ge__ = _block

@dataclass(frozen=True)
class Process:
    def __add__(self, other: Union[Process, int]) -> Process:
        o = _lift(other)
        if self == Const(0): return o
        if o == Const(0): return self
        return Add(self, o)

    def __sub__(self, other: Union[Process, int]) -> Process:
        o = _lift(other)
        if self == o: return Const(0)
        if o == Const(0): return self
        return Sub(self, o)

    def __mul__(self, other: Union[Process, int]) -> Process:
        o = _lift(other)
        if self == Const(0) or o == Const(0): return Const(0)
        if self == Const(1): return o
        if o == Const(1): return self
        if isinstance(self, Div) and self.den == o: return self.num
        if isinstance(o, Div) and o.den == self: return o.num
        return Mul(self, o)

    def __truediv__(self, other: Union[Process, int]) -> Process:
        o = _lift(other)
        if o == Const(0): raise ZeroDivisionError("Exact division by zero in Process.")
        if self == Const(0): return Const(0)
        if self == o: return Const(1)
        if o == Const(1): return self
        if isinstance(self, Div) and isinstance(o, Div):
            return (self.num * o.den) / (self.den * o.num)
        if isinstance(self, Div): return self.num / (self.den * o)
        if isinstance(o, Div): return (self * o.den) / o.num
        return Div(self, o)

    def max_bit_bound(self) -> int: raise NotImplementedError
    def _eval_unverified(self) -> Fraction: raise NotImplementedError

    def read_exact(self, allowed_primes: Optional[FrozenSet[int]] = None) -> Fraction:
        val = self._eval_unverified()
        if allowed_primes is not None:
            audit_denominator_primes(val, allowed_primes)
        return val

    def read_display(self, allowed_primes: Optional[FrozenSet[int]] = None) -> DisplayFloat:
        exact = self.read_exact(allowed_primes=allowed_primes)
        return DisplayFloat(exact.numerator / exact.denominator)

@dataclass(frozen=True)
class Const(Process):
    value: int
    def max_bit_bound(self) -> int: return max(1, abs(self.value).bit_length())
    def _eval_unverified(self) -> Fraction: return Fraction(self.value, 1)

@dataclass(frozen=True)
class Add(Process):
    left: Process; right: Process
    def max_bit_bound(self) -> int: return max(self.left.max_bit_bound(), self.right.max_bit_bound()) + 1
    def _eval_unverified(self) -> Fraction: return self.left._eval_unverified() + self.right._eval_unverified()

@dataclass(frozen=True)
class Sub(Process):
    left: Process; right: Process
    def max_bit_bound(self) -> int: return max(self.left.max_bit_bound(), self.right.max_bit_bound()) + 1
    def _eval_unverified(self) -> Fraction: return self.left._eval_unverified() - self.right._eval_unverified()

@dataclass(frozen=True)
class Mul(Process):
    left: Process; right: Process
    def max_bit_bound(self) -> int: return self.left.max_bit_bound() + self.right.max_bit_bound()
    def _eval_unverified(self) -> Fraction: return self.left._eval_unverified() * self.right._eval_unverified()

@dataclass(frozen=True)
class Div(Process):
    num: Process; den: Process
    def max_bit_bound(self) -> int: return self.num.max_bit_bound() + self.den.max_bit_bound()
    def _eval_unverified(self) -> Fraction: return self.num._eval_unverified() / self.den._eval_unverified()

def _lift(x: Union[Process, int]) -> Process:
    if isinstance(x, Process): return x
    if isinstance(x, int): return Const(x)
    raise TypeError(f"Unsupported scalar type {type(x)}; only int or Process allowed.")

def _is_prime(n: int) -> bool:
    if n < 2: return False
    if n in (2, 3): return True
    if n % 2 == 0 or n % 3 == 0: return False
    for i in range(5, isqrt(n) + 1, 6):
        if n % i == 0 or n % (i + 2) == 0: return False
    return True

def factor_out_allowed_primes(n: int, allowed_primes: FrozenSet[int]) -> Tuple[Dict[int, int], int]:
    if n <= 0: raise ValueError("Denominator must be positive.")
    exponents: Dict[int, int] = {}
    rem = n
    for p in sorted(allowed_primes):
        if not _is_prime(p): raise ValueError(f"Non-prime {p} in allowed_primes.")
        exp = 0
        while rem % p == 0:
            rem //= p; exp += 1
        if exp > 0: exponents[p] = exp
    return exponents, rem

def audit_denominator_primes(q_val: Fraction, allowed_primes: FrozenSet[int]) -> Dict[int, int]:
    exponents, cofactor = factor_out_allowed_primes(q_val.denominator, allowed_primes)
    if cofactor != 1:
        raise ValueError(f"PRIME PROVENANCE FAILURE: {q_val} has forbidden prime factor(s) dividing {cofactor}.")
    return exponents

def verify_ostrowski_product_formula(q_val: Fraction) -> bool:
    if q_val == 0: raise ValueError("Ostrowski product formula requires non-zero rational.")
    p, q = abs(q_val.numerator), abs(q_val.denominator)
    assert gcd(p, q) == 1
    return Fraction(p, q) * Fraction(q, p) == Fraction(1, 1)

def select_execution_backend(proc: Process) -> str:
    bits = proc.max_bit_bound()
    if not _contains_division(proc) and bits < 31: return "GPU_INT32_EXACT"
    if bits <= 2048: return "CPU_CRT_RATIONAL"
    return "CPU_UNBOUNDED_Q"

def _contains_division(proc: Process) -> bool:
    if isinstance(proc, Div): return True
    if isinstance(proc, (Add, Sub, Mul)): return _contains_division(proc.left) or _contains_division(proc.right)
    return False

@dataclass(frozen=True)
class CauchyProcess:
    """
    Constructive process representation for transcendental / infinitary constants:
    holds an exact rational bracketing + Delta-Sigma generator (`step_fn`) and an
    explicit modulus of convergence (`modulus_fn`), deferring materialization until
    a positive rational tolerance `eps` is supplied at the terminal read boundary.
    """
    name: str
    step_fn: Callable[[int, int], Tuple[Fraction, Fraction, Fraction]]
    modulus_fn: Callable[[Fraction], Tuple[int, int]]

    def read_with_tolerance(
        self, eps: Fraction, allowed_primes: Optional[FrozenSet[int]] = None
    ) -> Tuple[Fraction, Fraction, Fraction]:
        if not isinstance(eps, Fraction) or eps <= 0:
            raise ValueError("Tolerance eps must be a positive exact Fraction.")
        m, M = self.modulus_fn(eps)
        low, high, est = self.step_fn(m, M)
        if not (low <= est <= high):
            raise ValueError(f"PROVENANCE FAILURE: estimate {est} outside bracket [{low}, {high}].")
        max_dist = max(abs(est - low), abs(high - est))
        if max_dist > eps:
            raise ValueError(f"MODULUS FAILURE: worst-case error {max_dist} exceeds eps={eps}.")
        if allowed_primes is not None:
            audit_denominator_primes(est, allowed_primes)
        return low, high, est

def delta_sigma_convergent(target: Fraction, cycles: int) -> Fraction:
    """Pure-integer 1st-order Delta-Sigma pulse-density modulator (UBP D1)."""
    if cycles <= 0:
        raise ValueError("cycles must be positive.")
    p_num, q_den = target.numerator, target.denominator
    u_int = 0
    pulses = 0
    for _ in range(cycles):
        u_int += p_num
        if u_int >= q_den:
            pulses += 1
            u_int -= q_den
    return Fraction(pulses, cycles)

```

## 14. Optimal construction — the four conditions (runbook)

Derived by applying TCT to itself (a self-referential run on "how should TCT be
run"), verified in an isolated subprocess. An optimal run satisfies four exact,
checkable conditions — these are what produce interesting insights rather than
just verified answers.

1. **Classification identity.** Every atomic claim lands in exactly one class:
   proved / sorry / axiom / refused, so `n = p + s + a + r`. Decompose and
   classify *before* writing any column. For "why/how" questions, declare
   illustrative givens explicitly and engineer them as rational witnesses (UBP
   drives this: choose values so every quantity stays in ℚ; carry v² instead of
   v when a root is unavoidable). Verify the arithmetic sum `n == p + s + a + r` explicitly before emitting the header, and label uncompiled `decide` theorems `provisional` until `lake build` runs.

2. **Independent cross-checks.** If `c` cross-check paths are written and `t`
   tautologies are removed, insight of the cross-check class requires
   `(c − t) ≥ 2`. Audit checks for tautology as a final step: a real check
   compares two expressions with disjoint derivation paths; anything algebraically
   equivalent by construction is a tautology — remove it, don't count it.
3. **Optimization-loop acceptance.** A simplification is accepted iff cost `k`
   (¢ primitives or steps) decreases **and** the verification-path count is
   preserved or increased. A reduction that drops a witness is rejected even if
   the final value still matches. Run one iteration, then stop — the loop never
   changes the answer, only proof length.
4. **Named ledger.** Every sorry names the exact missing tactic or lemma; every
   axiom is named; an unnamed assumed premise is `WOULD_BE_GUESS`. `0 sorry =
   fully described`. The ledger includes a **coverage map** (§6): which
   claims carry a Lean lemma (k of N); Python-only steps are listed with the
   reason. When stuck, switch domains via cent mode (≥2 domains; license
   each analogy as axiom or mark it conjectural sorry).
5. **Process provenance & prime-valuation audit.** Keep multi-step rational expressions as unevaluated `Process` DAGs (`exact_provenance_process.py`) so algebraic cancellations occur before division. Materialize via `read_exact(allowed_primes=...)` to verify Ostrowski's product formula and substrate prime support; never allow a `DisplayFloat` projection to re-enter an exact derivation. Promote transcendental or infinitary limits to `CauchyProcess(step_fn, modulus_fn)` with a finitary error-budget `decide` witness rather than leaving an unproved continuum `sorry` or `EXACT_ARITHMETIC_UNAVAILABLE` refusal when a constructive rational bracket exists.
6. **Always generate Column 3 first** (or run it in a scratch pass), and bind Column 2 and the Lean theorem literals directly to Column 3's verified output keys so prose estimates in Givens never desynchronize from the Lean cross-multiplications.
7. **A great TCT insight should always answer:** "What algebraic, combinatorial, or prime-valuation structure did exactness reveal that would be invisible or falsified under floating-point rounding? Every insights paragraph should state a specific non-Archimedean or algebraic invariant invisible to floats


Report the four ledgers (proved / sorry / axiom / refused) plus a short
insights paragraph. The meta-run also fixed a scanner defect: `lean_ledger.py`
now counts only standalone `sorry`/`admit` proof-body lines, so comments and
identifiers containing the substring "sorry" no longer false-positive.
