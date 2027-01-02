# The TAX-to-medium assignment rule and the independent material data needed before any TAX reading

## Tier 0 — the coarse read

**Question.** Under the settled codeword-tax spectrum (D-029: `T = wQ`, `w in {8, 12, 16, 24}`, denominator `24 + 8Q` of D-028), which rule assigns a TAX value to a real medium, and which material data fixed independently of the refractive index must exist before any TAX reading may run?

**Verdict.** Yes, for the rule and the record on the declared cases. Cold `reasoning/tax_medium.py` applies rule R-M1 (Golay weight `w` = periodic-table valence-electron count per neutral formula unit, admitted only for `w in {8, 12, 16, 24}`), gives the exact predicted indices `1`, `1.057479`, `1.114959` and `1.229919` (w = 24 equals the ceiling), validates the 10-field material-data record including the A-F2 ceiling-only path, and refuses unadmitted counts, mixtures, d/f-block formula units, incomplete records and index-based assignment by name. No reading runs and no real material record is filled.

**Deciding figure.** 5 of 5 marks M1-M5 met: 6 of 6 declared cases R1-R6 pass with 0 wrong; `H2O` gives `1`, `O2` `1.057479`, `CO2` `1.114959` and `SO3` `1.229919` (equal to the ceiling); 10 record fields checked; 0 float sites; 5 focused tests pass; 0 readings run and 0 real material records filled (one in-memory schema probe only).

**Recomputed by.** `glm_universal.reasoning.tax_medium.medium_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 1 January 2027 (pre-registration before any code, record or reading; Phase 597). Last altered 1 January 2027 (Phase 598: measured result; marks M1-M5 met).*

## 1. What this study pre-registers

`TAX_INDEX_LAW_STUDY` (closed, Phase 596) makes the settled law exact in `reasoning/tax_index.py`: the budget is `24 + 8Q` (D-028), the codeword taxes are `T = wQ` with `w in {8, 12, 16, 24}` (D-029), the vacuum is `w = 8` with `n = 1`, the ceiling is `(24 + 24Q)/(24 + 8Q) = 1.229919...`, and `medium_reading(medium)` refuses every real medium with `material_data_missing`. `SCALE_CALIBRATION_STUDY` §5 forbids inverting a measured index to a TAX. Two things remain before any reading: an exact rule that assigns `w` to a medium from data fixed independently of the index, and those data themselves. This study pre-registers both. It runs no reading.

**Assignment rule R-M1 (declared before any reading).**

1. Each candidate medium has one declared neutral formula unit (element symbols and integer subscripts), fixed before the reading.
2. The formula unit must contain only main-group elements: H, He, and groups 1, 2 and 13-18 of the periodic table. The valence-electron count of each atom is its periodic-table group count: H 1, He 2, group 1 = 1, group 2 = 2, group 13 = 3, group 14 = 4, group 15 = 5, group 16 = 6, group 17 = 7, group 18 = 8. A formula unit with a d-block or f-block element is refused `no_valence_rule`.
3. The valence-electron count of the formula unit is the integer `v = sum over atoms of the atom's valence count` (for example `H2O: 2*1 + 6 = 8`).
4. If `v in {8, 12, 16, 24}`, the medium's Golay weight is `w = v` and its tax is `T = wQ`. Otherwise the medium is refused `no_codeword_weight`.
5. The predicted index is `n_pred = (24 + wQ)/(24 + 8Q)`. The rule adds no vacuum offset: an admitted medium with `w = 8` has `n_pred = 1` exactly, the same value as the vacuum. This is a declared consequence, not an error.
6. A medium without one neutral stoichiometric formula unit — a mixture such as air, a solution, an alloy, or a glass without a fixed formula unit — is refused `no_formula_unit`.
7. The rule reads only the formula unit and the periodic table. An index, dielectric constant or any other optical measurement must not enter the assignment or the prediction; if one does, the assignment is refused `circular_assignment`.

**What the rule is and is not.** R-M1 is a declared candidate mapping chosen for exactness (integer counts), independence (periodic-table data) and falsifiability (each admitted medium has one fixed predicted index). It is not derived from the substrate model and is not fitted to any known index; no measured index is quoted or compared in this study. A different candidate rule is a new pre-registration and cannot replace R-M1 after a reading.

## 2. The independent material-data record

Before any reading, one record per candidate medium must be filled with all ten fields below and dated; the index is measured only afterwards. A missing field refuses the record `material_data_missing`.

| field | data | independence rule |
|---|---|---|
| **F1** | medium name and neutral formula unit: element symbols and integer subscripts; one stoichiometric formula unit; no mixture or solution | fixed by composition, not by optics |
| **F2** | valence-electron count `v`: integer sum from the declared periodic-table table (R-M1 step 2); where `v in {8, 12, 16, 24}`, `w = v` | periodic table only |
| **F3** | phase and form: gas, liquid, or solid with crystal form | fixed before the reading |
| **F4** | conditions: temperature, pressure and density if relevant at the reading | fixed before the reading |
| **F5** | probe frequency or vacuum wavelength: one declared value; a declared list for A-F1 | fixed before the reading |
| **F6** | sample provenance and purity: source, lot and stated purity; supplied material only through the intake (D22) | fixed before the reading |
| **F7** | measurement kind and protocol: A-T1 time-of-flight ratio, A-L1 length or wavelength ratio, or A-F2 ceiling test (`SCALE_CALIBRATION_STUDY` §2) | fixed before the reading |
| **F8** | declared measurement uncertainty: at most `0.001` absolute, else inconclusive | fixed before the reading |
| **F9** | fail line: `abs(n_meas - n_pred) > 0.005` for A-T1 and A-L1; `n_meas > 1.229919 + 0.005` for A-F2 | fixed before the reading |
| **F10** | non-circularity declaration: the prediction `n_pred = (24 + wQ)/(24 + 8Q)` and `w` are fixed before the measurement; no measured index enters the prediction fields and no measured index is inverted to `T` | written with the record, before the reading |

A-F2 tests the ceiling only and needs F1 and F3-F10; it needs no assigned `w`, because its prediction is the ceiling `(24 + 24Q)/(24 + 8Q) = 1.229919`. A-T1 and A-L1 need all ten fields including F2. No material record is filled in this study.

## 3. Declared cases

| case | rule input | declared result |
|---|---|---|
| R1 | `H2O`: `v = 2*1 + 6 = 8` | `w = 8`, `T = 8Q`, `n_pred = 1` exactly |
| R2 | `O2`: `v = 2*6 = 12` | `w = 12`, `T = 12Q`, `n_pred` printed `1.057479` |
| R3 | `CO2`: `v = 4 + 2*6 = 16` | `w = 16`, `T = 16Q`, `n_pred` printed `1.114959` |
| R4 | `SO3`: `v = 6 + 3*6 = 24` | `w = 24`, `T = 24Q`, `n_pred` printed `1.229919`, equal to the ceiling |
| R5 | `N2` (`v = 10`), carbon as diamond (`v = 4`), air (mixture), a formula unit with an iron atom | refused `no_codeword_weight` (N2, carbon), `no_formula_unit` (air), `no_valence_rule` (iron) |
| R6 | an assignment using a measured index to choose `w`; a record with one field missing | refused `circular_assignment`; refused `material_data_missing`; no answer, no index used |

The printed values are the exact D-029 law values from `tax_index.py`, truncated to 6 decimal places. No material index is measured or quoted.

## 4. Marks declared before measurement

| mark | what it measures | how it is measured |
|---|---|---|
| **M1** | assignment rule | R-M1 is exact and complete: integer periodic-table valence counts for main-group formula units; only `{8, 12, 16, 24}` admitted; `v = 8` gives `n_pred = 1`; the rule has no optical input |
| **M2** | law consistency | admitted weights map to the D-029 taxes and indices (`T = wQ`; `1`, `1.057479`, `1.114959`, `1.229919`); `w = 24` equals the ceiling; values strictly increase with `w` |
| **M3** | refusal safety | `v` outside the codeword set, mixtures, d/f-block formula units, incomplete records and index-based assignment are refused by name; 0 wrong |
| **M4** | data independence | the 10-field record is required; every field is fixed before the reading; fail lines and uncertainty limits are carried from `SCALE_CALIBRATION_STUDY` §2; the record never stores a measured index as a prediction input |
| **M5** | integrity | this is a pre-registration only: no reading run, no material record filled, no code written, no stored measurement re-taken, no held check run and no Lean claim |

**Declared before code.** Marks M1-M5 and cases R1-R6 were declared before any rule code, data record or reading exists.

**Yes.** All 5 marks hold: M1-M5 met.

**Result (measured 1 January 2027).** `medium_report()` gives `wrong = 0` and marks M1-M5 all true. Cases R1-R4: `H2O` (`v = 8`), `O2` (`v = 12`), `CO2` (`v = 16`) and `SO3` (`v = 24`) give weights `8, 12, 16, 24`, taxes `wQ` and predicted indices `1`, `1.057479`, `1.114959` and `1.229919` (equal to the ceiling). Case R5 refuses `N2` and `C` with `no_codeword_weight`, the mixture `N2+O2` with `no_formula_unit` and `Fe2O3` with `no_valence_rule`. Case R6 refuses an assignment given a measured index with `circular_assignment`, a record missing a field with `material_data_missing`, and a record carrying an index key with `circular_assignment`. The record validator accepts the A-T1 and A-F2 schema probes, requires the nine fields F1 and F3-F10 for A-F2, and refuses wide uncertainty, a wrong fail line, a false non-circularity declaration and a valence mismatch. The exactness scan finds 0 float sites; the 5 focused tests pass; 0 readings run and 0 real material records are filled.

## 5. What this study does not claim

* It does not claim R-M1 is the true physical assignment, and it does not fit the rule to any known index. It declares a candidate rule so that a reading can fail it.
* It does not claim a real medium has a codeword weight; it fills no real material record and quotes no measured index. The record validator is tested with one in-memory schema probe that is not material data.
* It does not run a reading, edit `reasoning/tax_index.py`, add a tool, re-take a stored measurement, run a held check or claim Lean verification (Q-002, Q-003).
* It does not change the settled definitions of D-027, D-028 or D-029, or the fail lines of `SCALE_CALIBRATION_STUDY`.

## 6. Files and status

* Prior studies: `studies/SCALE_CALIBRATION_STUDY.md` §2, §4.3 and §5; `studies/TAX_INDEX_LAW_STUDY.md` §1.
* Law: `src/glm_universal/reasoning/tax_index.py`; tests: `test_tax_index.py`.
* Code: `src/glm_universal/reasoning/tax_medium.py`, declared measurement-only in `runtime/toolbox.py`.
* Test: `src/glm_universal/tests/test_tax_medium.py` (5 tests pass).
* This study: `studies/TAX_MEDIUM_ASSIGNMENT_STUDY.md` and `studies/TAX_MEDIUM_ASSIGNMENT_STUDY.yaml`.
* Status: closed, measured; no TAX reading run, no real material record filled and no stored measurement re-taken.
