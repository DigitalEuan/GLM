# Phase 6 recovery and formal-check record

## Recovery question

Phase 6 asked whether the original T2 tri-graded rewrite operators, the
recorded diamond generator, and the authoritative C1–C4 draft could be
recovered from the isolated project, the parent exact-arithmetic study, or the
tracked GitHub source.

## Recovery result

The recovery audit found no source definitions for those items. The relevant
project scope contains the Phase 3 plan, ledger, proxy, and audit, but not the
original operators or generator. The parent exact-arithmetic study contains
supporting empirical material but no authoritative T2 operator specification
or C1–C4 draft. The remote `main` tree adds no recoverable definitions in the
project or parent-study paths.

The unrelated `sqloop` material in the broader repository was not treated as a
source for PIRG-X. Matching words such as “diamond” or “C1” in generated logs,
packing studies, and other projects do not define the missing PIRG-X objects.

No Lean, Coq, or Isabelle executable is installed in this environment. The
formal-check implementation therefore uses exact finite proof obligations in
Python. It does not claim a universal formal theorem and does not substitute a
proxy for the missing T2 or C1–C4 definitions.

## Exact proof obligations

`formal_checks.py` runs from the package-parent directory:

```text
PYTHONPATH=. python -m formal_checks
```

The checks use exhaustive finite ranges and exact `Fraction` or integer
arithmetic for the definitions that are present:

- canonical reduction and ratio preservation;
- Farey determinant and bracket enclosure;
- decision-label soundness for a finite exact grid;
- bounded modular reconstruction, including the negative-numerator branch;
- radix factorisation, termination, digit recurrence, and orbit metadata;
- defined anchor congruence and honest undefined split-prime behavior.

The Phase 6 run passed:

```text
reductions=4128
brackets=1176
decisions=3528
reconstructions=1960
fibres=4224
defined_anchor_cases=768
undefined_anchor_cases=132
```

These counts are finite witnesses for the implemented contracts. They are not
universal proofs over all integers or rationals.

## Non-claims and next recovery action

T2 remains blocked because the three grades, rewrite rules, two diamond paths,
input distribution, and join equality are absent. C1–C4 remain provisional
because their authoritative statements and provenance are absent. No new
empirical claim is promoted by this phase.

A future recovery attempt should search a supplied archive, commit, or source
bundle that contains the missing definitions. A formal theorem-prover port can
then be scoped to the recovered definitions rather than invented from the
proxy behavior.
