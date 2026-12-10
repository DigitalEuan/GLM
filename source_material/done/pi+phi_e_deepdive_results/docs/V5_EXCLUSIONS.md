# `ubp_unified_v5.py` v5.5.0 — what did **not** fit in

Companion to [`scripts/ubp_unified_v5.py`](../scripts/ubp_unified_v5.py) (version
5.5.0, "audit-aligned").  The refined script keeps the file name, the public API
and the command-line interface of v5.4.0 — nothing that existed was removed, and
a name-by-name comparison of the two files shows **no public class, method,
function or module-level constant deleted**.

This document is the other half of that promise: the list of claims, figures and
code paths that could *not* be carried into the new version as working,
verified functionality, and what the script does with each instead.  The
classification follows the audit ledger in [`VERDICTS.md`](VERDICTS.md):

| group | meaning |
|---|---|
| **A** | verified — proved in Lean; carried into the script and re-checked at run time |
| **B** | corrected — the earlier version was wrong; the script now carries the corrected version |
| **C** | open — genuine mathematics nobody can prove today; carried only as a recorded open problem |
| **D** | not mathematics — interpretation; carried as naming, never as a result |

---

## 1. Claims that are wrong, and are therefore *not* implemented as stated

These are in the script only through `AuditLedger` (group B) and through the
corrected computation.  The wrong version is never computed as if it were right.

| # | the claim as it stood | why it does not fit | what v5.5.0 does instead |
|---|---|---|---|
| B1 | rank-1 α⁻¹ factored as `137 + 2L[1/(3π) + 7/65]` | that expression equals `137.0268915…`, not the rank-1 value | `LeagueFormulas.factorisation_check()` computes both forms and reports that only `137 + L − 2L[1/(3π) + 7/65]` matches |
| B2 | the `L²/w` terms are "second order" / "two-loop" | `w = 13L` exactly, so they are linear in `L` | `LeagueFormulas.second_order_is_linear()` proves the two collapses by exact rational equality |
| B3 | League-3 agreement "0.17 %" | the relative error is `0.4037 %`; `0.0017` is the log₁₀ residual in dex | `rho_lambda_error_report()` returns the true percentage and flags the confusion |
| B4 | the monodromy identity is evidence about the seeds | `2πi·a·b = 2i·(π·b·a)` for **any** complex `a, b` | recorded in the ledger; no monodromy "evidence" function is provided |
| B5 | replacing `π` by 3 shifts the hull | `⌊3φe⌋ = 13` as well | `VerifiedSeeds.alternative_hulls()` and `substitution_table()` show the hull unchanged and the muon error at 319.5 % |
| B6 | `√196560 = 443` | 196560 is not a perfect square | `LeechLatticeEngine.kissing_sqrt_report()` returns the integer square root with both bracketing squares |
| B7 | "departure from Class C begins at `k = 4`" | a weight-4 word is equidistant from several codewords, so the outcome depends on the decoder's tie-breaking convention | `GolayStability.weight_four_split()` reports the tie count and marks the escape convention-dependent |
| B8 | `snap_to_codeword` is a decoder | it is a bounded-distance corrector for weight ≤ 3; the covering radius is 4 | behaviour unchanged (compatibility), but documented, and a genuine minimum-distance decoder `nearest_codeword` / `decode_complete` was added |
| B9 | the α correction ported to the muon gives "22.9 %" | not reproducible from any reading of the formulas | `muon_analogues()` computes the two analogues that *are* defined (1.36357 %, 0.0923070 %) and shows both are worse than `169/w` |
| B10 | `ΔM = 2πi·e·φ` is a constant | the increment is `2πi·φ·exp z`, a function of the base point | recorded in the ledger; the script does not expose a constant monodromy increment |
| P2-6 | "φ shears" | the only eigenvalue of a shear is 1; φ is the eigenvalue of the Fibonacci matrix, i.e. a **stretch** | `SeedProvenance` documents the motion types; the `shear_1` / `shear_2` correction factors keep their names for compatibility but are *fitted multipliers*, not shears |
| L-11 | φ enters as an eigenvalue of the lattice symmetry group | φ is never an eigenvalue of a finite-order map; it is a character (trace) value | `SeedProvenance.LAYERS` |
| P4-3 | φ is the cheapest self-similarity a lattice supports | true only in dimension 2; the plastic number is a smaller Pisot number | `SeedProvenance.cheapest_report()` computes the plastic number and the comparison |
| FP-18 | 24 is forced | 23 is forced; 24 is a parity extension chosen for self-duality | `PackingAnalysis.golay_report()` and `perfect_lengths()` |

## 2. Claims that are open mathematics — carried, never computed

Nothing in the script may depend on these, and nothing does.  They appear only
as `AuditLedger` group-C entries.

* **C1 — algebraic independence of π and e.**  The framework's *minimality* and
  *necessity* arguments for the seed triple need it.  It is a standard open
  problem: it is not even known whether `π + e` or `πe` is irrational.  Any
  function that claimed to establish the minimality of `{π, φ, e}` would be
  claiming a solution to an open problem, so no such function exists in v5.5.0.
* **C2 — irrationality of `ℳ = πφe`, `w` and `L`.**  A consequence of C1, and
  equally open.  The script therefore never asserts that the wobble is
  irrational; it computes with an exact rational *approximation* of it, which is
  all a finite computation can ever do.
* **C3 — transcendence of π (Lindemann) and of e (Hermite).**  Classical and
  true, but not available in the pinned proof library, so the audit carries them
  as explicit hypotheses.  The script records them as inputs, not as results.

## 3. Statements that are not mathematical propositions

Retained as vocabulary, because the framework is written in it — but never
reported as findings.

* **D1** `L/w = 1/13` and `ℳ/13 = 1 + L` are the definition of `L` rewritten.
  They are computed (they are useful shorthands) but are labelled definitional.
* **D2** "the integers are structural, not fitted."  `137 = 220 − 83` holds of
  infinitely many pairs; nothing forces any of these decompositions.
* **D3** "zero free parameters."  True of `137 + L` and `169/w`; false of every
  refinement.  The coefficients `2/3, 14/5, 1/2, 38/7, 31/11, 11/15, 3/5, 29/24`
  were selected for agreement, and `1836` is a measured input.  This caveat is
  attached to the output of `get_ultimate_predictions()` itself.
* **D4** the `10⁻¹²⁰` benchmark is a one-significant-figure placeholder, so
  agreement with it to `0.4 %` is not a physical prediction.
* **D5** the seed-replacement test changes the seeds but leaves the downstream
  integers `13` and `169` untouched, so it measures the sensitivity of a fixed
  formula, not of a re-derived pipeline.  `substitution_table()` carries this
  caveat in a comment at the point where the un-re-derived `13` is used.
* **D6** hull / wobble / sink leakage / coherence horizon / observer / matter
  crystallisation are namings.  As *defined cost functions* they compute; as
  physics they are outside what any checker can address.
* **D7** `196884 − 196560 = 18²` is exact; the inference to a "Monster
  connection" is not a statement.
* **D8** answers established by search over unlisted candidate families
  ("no third correction term exists", "no generating function") are not
  general statements.  The one exception is the rank-3 coefficient, which *is*
  a theorem because the family is affine in the coefficient — and that one is
  implemented, in the stronger form (`denominators ≤ 8000`, not `≤ 200`).

## 4. Figures in the source material that cannot be reproduced at all

These are not implemented in any form, because there is nothing to implement.

* the follow-up report's **22.9 %** muon figure (B9): no reading of the formulas
  produces it, and it is not in the accompanying script;
* the follow-up report's **Q3 generating functions**: the three candidate forms
  use coefficients `a₁, a₂` that the report never defines, so its three error
  figures cannot be checked;
* the League-4 **winding-number table** for non-integer exponents: the winding
  number of `exp(z)·z^α·φ` is not defined for non-integer `α`; for integer `n`
  it is `n`, and pairing `n = 13` with `⌊πφe⌋` is a coincidence of notation.

## 5. Code paths kept for compatibility but *not* part of the verified core

Unchanged from v5.4.0, and still explicitly quarantined:

* `ExperimentalFloatQualityMetrics`, `ExperimentalFloatStateEncoder` — legacy
  float prototypes retained for comparison; the exact `Fraction` versions are
  the ones in use.
* `_qft_beta_function`, `_parafermion_phase`, `_verlinde_formula` — prototypes,
  deliberately **not** bound to `PhysicsALU`.  `_verlinde_formula` returns `1`
  without evaluating an S-matrix, so binding it would misrepresent it.
* `_new_route` — the experimental router extension is defined but not installed.
* `Omega_k` in the canonical Φ-grammar table — retained and explicitly reported
  as `PROVISIONAL`; it does not match, and the test suite asserts that the
  mismatch is disclosed rather than hidden.
* the particle atlas as a whole — a *comparison* table.  Its `global_error`
  averages relative errors over predictions of very different provenance
  (parameter-free, fitted, and anchored on a measured value), so it is a summary
  statistic, not a score.

## 6. Deliberate non-changes (behaviour compatibility)

Requested behaviour was preserved even where the audit suggests a different
convention, so that existing calls keep returning what they returned before:

* `snap_to_codeword` still returns the input unchanged with
  `correctable=False` beyond weight 3.  The complete decoder is a *new,
  separate* method.
* `get_ultimate_predictions()` returns all its previous keys with the same
  meanings; the new `evidence` block is additive.  Consumers that iterate over
  the returned dict should skip `NON_PARTICLE_KEYS`
  (`global_error`, `sink_metadata`, `evidence`).
* `UBPUltimateSubstrate.get_pi/get_e/get_phi` and the globals `_PI`, `_E`,
  `_PHI`, `_SINK_L` are untouched.  The audit layer uses its own longer
  continued fractions (`_HP_PI`, `_HP_E`, `_HP_PHI`) so that the certified
  intervals can be checked with margin, without changing any existing number.
* the atlas targets, the `phi_generator` layer names and the canonical
  Φ-grammar verdict thresholds are unchanged.

## 7. A convention caveat

The Lean development and this script use **different bit orderings** for the
Golay code (different generator matrices).  Integers that name specific error
patterns in the audit — `15`, `30`, `28414` — therefore do not name the same
patterns here.  Where the script needs a witness (for instance the twelve-flip
Class-B witness) it *constructs* one in its own coordinates rather than copying
the integer across.  The structural facts (weight distribution, minimum distance
8, covering radius 4, the 12-flip threshold) are ordering-independent and agree.

---

## Reproducing this list

```bash
cd scripts
python3 ubp_unified_v5.py --audit       # ledger + every certified interval re-checked
python3 ubp_unified_v5.py --evidence    # the bit-score ledger alone
python3 ubp_unified_v5.py --test        # full suite, including section [P] (audit layer)
```

`--test` exits non-zero if any check fails.
