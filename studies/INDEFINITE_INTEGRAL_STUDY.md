# Indefinite integrals in the school forms — exact polynomial antiderivatives

## Tier 0 — the coarse read

**Question.** Can the school forms answer an indefinite integral of a polynomial in `x` exactly — with the constant of integration stated and without a float — while keeping the definite integral and the forty supplied school questions unchanged?

**Verdict.** **6 of 6 marks met.** The random probe found that `what is the integral of x squared?` refused while the definite integral `what is the integral from 0 to 2 of x squared dx?` answered. The new school form `indefinite-integral` reads `the integral of <polynomial> dx` (with optional `indefinite`), takes the exact rational antiderivative already used by the definite-integral form, and appends ` + C` to the antiderivative. Eight declared questions answer through the ordinary routed path; two non-polynomial controls refuse by name; four old controls and the forty supplied school questions keep their answers.

**Deciding figure.** 6 of 6 marks met; 8 of 8 indefinite-integral questions answered exactly, 2 of 2 refusals named, 4 of 4 old answers kept, forty supplied cases still 25 as supplied and 26 as read with 0 wrong, 22 school forms with no float site on the path, and the language harvest holds 1,583 records after this round's form and manifest join it.

**Recomputed by.** `glm_universal.reasoning.indefinite_integrals.indefinite_integral_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Created 16 December 2026 (Phase 310; pre-registered before code).*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Last altered 16 December 2026 (Phase 310: the indefinite-integral form and its measurement).*

## 0. What this document is

This study is Phase 310. It started from random questions put to the GLM as development leads. The random probe found that `what is the integral of x squared?` refused: the school forms held a definite-integral reader with two limits, but no reader for an indefinite integral, even though the exact polynomial antiderivative was already in `reasoning/school_forms.py`. The definite-integral operation already computes that antiderivative; only the form and its reading were missing.

## 1. What is pre-registered, before code

The declarations are in `reasoning/indefinite_integral_tasks.py`, written before the change to `reasoning/school_forms.py`:

* the new form id `indefinite-integral`, reading `integral of <expression> dx` with the optional word `indefinite`;
* eight routed questions (`I1`–`I8`) with their expected exact fragments and the form name;
* two refusal controls (`IR1`, `IR2`) whose non-polynomial integrands must keep refusing `not a polynomial`;
* four old controls (`O1`–`O4`) that must keep their answers, including a definite integral;
* six marks (`I1`–`I6`);
* the form count after this round: 22 school forms;
* the language harvest after this round's form and manifest: 1,583 records, 1,214 structured, 45 prose, 324 YAML and 262 study manifests.

## 2. The marks

Declared before the first run:

| mark | met when |
|---|---|
| **I1** | All eight declared indefinite-integral questions answer through the ordinary routed path with their exact values and the form name `indefinite-integral`; 0 wrong. |
| **I2** | Both refusal controls refuse with the named gap `not a polynomial`; neither is answered. |
| **I3** | All four old controls keep their fragments, and the forty supplied school questions still read 25 answered as supplied and 26 as read, 0 wrong, 12 of 12 marks. |
| **I4** | No float site is on the path (`module_float_sites` returns `{}` for `school_forms.py` and the new Phase 310 modules). |
| **I5** | The school forms hold 22 forms, `indefinite-integral` is declared once, and its answer states the constant of integration `C`. |
| **I6** | The stored measurement is current, and the earlier language and school studies (Phases 302–309) still hold with current stored measurements at 1,583 records. |

## 3. The form

`reasoning/school_forms.py` adds one form and one reader before the existing definite-integral form:

* the reader takes `the integral of <polynomial> dx` without limits, and the optional word `indefinite`;
* a question that starts `integral from ... to ...` stays with the definite-integral form;
* the computation uses the existing exact `_polynomial`, `_poly_integral` and `_poly_text` helpers over `Fraction`, and appends ` + C` to the antiderivative;
* a non-polynomial integrand, such as `sin(x)` or `1/x`, is refused by name with `not a polynomial`;
* the exact renderer writes terminating rational coefficients as exact decimals (`0.2x^5`, `0.75x^4`) and recurring ones as fractions (`(1/3)x^3`); the two declared fragments for `I5` and `I6` use that rendering, as the first run confirmed.

No earlier form changes its computation. The four spoken-power phrases of Phase 309 still read in the polynomial expressions.

## 4. What came out

**6 of 6 marks met.** `indefinite_integral_report()` (stored in `reasoning/_data/indefinite_integrals_study.json`) reports:

| mark | result |
|---|---|
| **I1** | Holds: 8 of 8 indefinite-integral questions answer with their exact values and the form name. |
| **I2** | Holds: 2 of 2 refusal controls refuse `not a polynomial`. |
| **I3** | Holds: 4 of 4 old controls kept; the forty supplied school questions stay 25 as supplied and 26 as read, 0 wrong, 12 of 12 marks. |
| **I4** | Holds: no float site in `reasoning/school_forms.py`, `reasoning/indefinite_integrals.py` or `reasoning/indefinite_integral_tasks.py`. |
| **I5** | Holds: 22 forms are declared, `indefinite-integral` is declared once, and its answer states `+ C`. |
| **I6** | Holds: the stored measurement is current; the earlier language and school studies hold with current stored measurements at 1,583 records. |

`test_indefinite_integrals.py` covers the declared questions, refusals, old controls, exactness, routing, form census, the stored measurement and the study marks.

## 5. What is not claimed

No Lean theorem or build is claimed this round. Lean is not installed here. The standing corpus checks, cache census, pinned takes and sign-off gates are held and not run. The form reads polynomials in `x` only; it does not integrate general functions symbolically and does not add the constant of integration as a chosen value.

## 6. Re-running it

```bash
PYTHONPATH=src .venv/bin/python -m glm_universal.reasoning.indefinite_integrals
PYTHONPATH=src .venv/bin/python -m pytest src/glm_universal/tests/test_indefinite_integrals.py -q
PYTHONPATH=src .venv/bin/python src/GLM.py -q "what is the integral of x squared?"
```

The workspace interpreter is `.venv/bin/python`.
