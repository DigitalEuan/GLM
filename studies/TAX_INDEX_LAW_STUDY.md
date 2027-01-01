# The anchor-free TAX index law under the settled gates: exact spectrum, ceiling and refusals

## Tier 0 — the coarse read

**Question.** After decisions D-027, D-028 and D-029 settle the κ name, the tick budget `24 + 8Q` and the codeword tax spectrum `T = wQ`, what exact codeword taxes, anchor-free refractive indices and ceiling follow, and does the law refuse invalid weights, the retired integer spectrum and every medium reading while the TAX-to-medium assignment and independent material data are missing?

**Verdict.** Yes, for the model-side law on the declared cases. `reasoning/tax_index.py` gives the codeword taxes `T = wQ` for `w in {8, 12, 16, 24}`, the vacuum identity `n(8Q) = 1`, the values `1.057479` (w = 12), `1.114959` (w = 16) and the ceiling `1.229919` (w = 24) below the retired integer ceiling `1.770080`, and refuses weights 0, 4 and 20, the retired integer spectrum, a non-codeword tax and every material reading with `material_data_missing`. No index is read from a material, no runtime constant is edited and no held check runs.

**Deciding figure.** 5 of 5 marks H1-H5 met: 6 of 6 declared cases C1-C6 pass with 0 wrong; index values `1.000000`, `1.057479`, `1.114959` and ceiling `1.229919` against the retired integer `1.770080`; 0 float sites; 5 focused tests pass.

**Recomputed by.** `glm_universal.reasoning.tax_index.tax_index_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 1 January 2027 (pre-registration before any code, report or measurement exists; Phase 595). Last altered 1 January 2027 (Phase 596: measured result; marks H1-H5 met).*

## 1. What this study pre-registers

`SCALE_CALIBRATION_STUDY` settles gate G3 by decision D-029: the tax spectrum is the codeword tax `T = wQ` for `w in {8, 12, 16, 24}`, where `Q = Y + 1/8`; the vacuum is `w = 8` at `T = 8Q`; the ceiling is `w = 24` at `T = 24Q`; integer TAX is retired. Gate G1 (D-028) fixes the denominator `24 + 8Q`, and gate G2 (D-027) fixes κ without entering the law. The next step on the `frame-operators` row is to make this settled law exact in a cold helper without reading any material index.

**Declared mechanism.**

1. New cold module `glm_universal/reasoning/tax_index.py`, with `Q` imported from `reasoning/coherence.py` (one definition, D21) and `Fraction` arithmetic throughout (D7).
2. The budget is `24 + 8Q`; the codeword weights are `(8, 12, 16, 24)`; the tax of weight `w` is `T = wQ`; the index is `n(w) = (24 + wQ)/(24 + 8Q)`.
3. `index_of(tax, spectrum="codeword")` accepts only an exact codeword tax; any other tax, any non-codeword weight, and the retired integer spectrum are refused by name. `medium_reading(medium)` always refuses with `material_data_missing`, because no rule assigns TAX to a real medium and no independent material data are in the tree.
4. The report `tax_index_report()` computes the declared cases C1-C6, marks H1-H5, the exactness scan and `wrong = 0` for the model cases; an exactness scan must find 0 float sites.
5. No tool, phrase opening, runtime constant or stored figure is added or edited; the old rounded tool outputs are unchanged.

**Declared stored change.** No stored measurement is taken or changed.

## 2. Declared cases

| case | call | declared result |
|---|---|---|
| C1 | `code_tax(8)`, `index_for_weight(8)` | tax `8Q`; index exactly `1` |
| C2 | `index_for_weight(12)` | `(24 + 12Q)/(24 + 8Q)` printed `1.057479` (6 decimal places, truncated) |
| C3 | `index_for_weight(16)` | `(24 + 16Q)/(24 + 8Q)` printed `1.114959` |
| C4 | `index_for_weight(24)`, `ceiling()` | `(24 + 24Q)/(24 + 8Q)` printed `1.229919`; ceiling equals it and is below the retired integer ceiling `48/(24 + 8Q)` printed `1.770080` |
| C5 | `code_tax(0)`, `code_tax(4)`, `code_tax(20)`, `index_of(Q, spectrum="integer")` | every call refused with a named reason; no answer |
| C6 | `medium_reading("diamond")` | refused with reason `material_data_missing`; no index used or returned |

## 3. Marks declared before code

| mark | what it measures | how it is measured |
|---|---|---|
| **H1** | codeword spectrum and vacuum identity | taxes for `w = 8, 12, 16, 24` are exactly `wQ`; `Q = Y + 1/8`; `n(8) = 1`; the budget is `24 + 8Q` |
| **H2** | law values | C2 and C3 give the declared formula values and truncated decimal strings `1.057479` and `1.114959`; the values strictly increase with weight |
| **H3** | ceiling and retired contrast | C4 gives `n(24)` printed `1.229919`, equal to `ceiling()` and below the retired integer ceiling printed `1.770080` and below `2` |
| **H4** | refusal safety | C5 refuses weights 0, 4, 20 and the retired integer spectrum by name; C6 refuses a material reading with `material_data_missing`; 0 wrong |
| **H5** | integrity | exactness scan finds 0 float sites; 5 focused tests pass; no stored measurement re-taken, no held check and no Lean build or Lean claim |

**Declared before code.** Marks H1-H5 and cases C1-C6 were declared before `reasoning/tax_index.py`, `tests/test_tax_index.py` or the report existed.

**Yes.** All 5 marks hold: H1-H5 met.

**Result (measured 1 January 2027).** `tax_index_report()` gives `wrong = 0` and marks H1-H5 all true. Case C1: the taxes are exactly `wQ` for `w = 8, 12, 16, 24`, the budget is `24 + 8Q`, and `n(8) = 1` exactly. Cases C2-C3: the indices print `1.057479` and `1.114959` and equal `(24 + wQ)/(24 + 8Q)` exactly; the values strictly increase with weight. Case C4: `n(24)` prints `1.229919`, equals `ceiling()`, and lies below the retired integer ceiling printed `1.770080` and below `2`. Case C5: weights 0, 4 and 20, the `integer` spectrum and a non-codeword tax are refused by name. Case C6: `medium_reading("diamond")` is refused with reason `material_data_missing`, no answer, and no index used. The exactness scan finds 0 float sites and no certain float division; the 5 focused tests pass.

## 4. What this study does not claim

* It does not test the TAX refractive-index law against any real material and runs no calibration measurement. It does not claim a physical medium has a codeword weight.
* It does not edit the older rounded outputs of `reasoning/salvage.py`, `reasoning/kappa_anchor.py` or `tool kappa`; those stay as stored, and any later reading must use the locked definitions of D-028 and D-029.
* It does not re-take any stored measurement, run any held check or claim Lean verification (Q-002, Q-003).

## 5. Files and status

* Code: `src/glm_universal/reasoning/tax_index.py`, declared measurement-only in `runtime/toolbox.py`.
* Test: `src/glm_universal/tests/test_tax_index.py` (5 tests pass).
* Prior study: `studies/SCALE_CALIBRATION_STUDY.md` §4.3.
* This study: `studies/TAX_INDEX_LAW_STUDY.md` and `studies/TAX_INDEX_LAW_STUDY.yaml`.
* Status: closed, measured; no TAX reading and no stored measurement re-taken.
