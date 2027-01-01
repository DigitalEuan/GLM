# The first TAX refractive-index reading: the water material-data record fixed and the A-T1 time-of-flight reading pre-registered

## Tier 0 — the coarse read

**Question.** Under rule R-M1 and the fail lines of `SCALE_CALIBRATION_STUDY` §2, which real material-data record for a declared medium can be fixed independently of the refractive index, and what one admitted A-T1 time-of-flight reading follows before any measurement runs?

**Verdict.** Failed prediction, measured 1 January 2027. The first real ten-field record for liquid water (`H2O`, 293.15 K, 101.325 kPa) fixed the rule R-M1 prediction `n_pred = 1`; the taken reading gives `n_meas = 1.33335` with absolute uncertainty `1.5×10^-5` at the sodium D line (IAPWS R9-97; Harvey, Gallagher and Levelt Sengers 1998, Table 6 and Table 2; based on Tilton and Taylor 1938). `abs(n_meas - n_pred) = 0.33335` exceeds the pre-registered fail line `0.005`, and the uncertainty `1.5×10^-5` is within the `0.001` limit, so the reading is a failed prediction, not inconclusive; mark W1 is missed. The measured value also exceeds the codeword-spectrum ceiling `1.229919` by `0.103431`. No time-of-flight apparatus exists in this workspace: the value is the published reference absolute measurement at the declared conditions (table pressure 0.1 MPa, whose difference from 101.325 kPa is below the stated uncertainty), not a new in-house time-of-flight run. No prediction, fail line or record was changed after the fact.

**Deciding figure.** 1 reading taken on 1 January 2027; `n_meas = 1.33335 ± 1.5×10^-5` against `n_pred = 1`; difference `0.33335 > 0.005` fail line; uncertainty `1.5×10^-5 <= 0.001` limit; outcome failed; W1 missed, H1-H5 met; value exceeds the codeword ceiling `1.229919`; 6 focused tests pass.

**Recomputed by.** `glm_universal.reasoning.tax_medium.first_reading_result`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 1 January 2027 (pre-registration before any reading; Phase 599). Last altered 1 January 2027 (Phase 600: reading taken and study closed; prediction failed, mark W1 missed).*

## 1. What this study pre-registers

`TAX_MEDIUM_ASSIGNMENT_STUDY` (closed, Phase 598) implements rule R-M1 and the ten-field material-data record in cold `reasoning/tax_medium.py`: a formula unit of main-group elements admits the Golay weight `w = v` for the periodic-table valence count `v in {8, 12, 16, 24}` and predicts `n_pred = (24 + wQ)/(24 + 8Q)`; a record with all ten fields fixed before the reading is validated, and any measured index in the record or the assignment is refused `circular_assignment`. Rule R-M1 gives `H2O` the valence count `2*1 + 6 = 8`, so `w = 8`, `T = 8Q` and `n_pred = 1` exactly.

This study does two things and stops before any reading:

1. it fills the first **real material-data record** for liquid water from data that are fixed independently of the refractive index, and validates it with `validate_record`;
2. it pre-registers **one admitted reading**, the A-T1 time-of-flight ratio, with the prediction fixed by rule R-M1 and the fail line and uncertainty limit carried from `SCALE_CALIBRATION_STUDY` §2.

The pre-registration recorded no reading: `first_reading_report()` returns `reading_run = False`, `readings_run = 0` and `measured_index = None`. The reading was taken on 1 January 2027 (Phase 600) and is recorded in §5; the pre-registration text stays as declared.

## 2. The first real material-data record

The record is `tax_medium.FIRST_RECORD`. Every field is exact and fixed before any measurement; the only optical datum in a reading would be the measured index, and it is absent here.

| field | value | why it is independent of the refractive index |
|---|---|---|
| **F1** | `H2O` (water) | the identity and formula from `data_objects.molecules` (row water), composition only |
| **F2** | valence count `8` (from `2*1 + 6`) | rule R-M1 from periodic-table group numbers only |
| **F3** | liquid | at 293.15 K and 101.325 kPa, below water's normal boiling point 373.15 K from `data_objects.substance_points` (NIST Chemistry WebBook SRD 69) |
| **F4** | temperature `29315/100` K (293.15 K), pressure `101325/1000` kPa (101.325 kPa) | conditions chosen by the protocol, exact fractions |
| **F5** | vacuum wavelength `589 nm` (sodium D line) | probe declared before measurement; `589 nm` is a wavelength standard, not an index |
| **F6** | water `H2O` from `data_objects.molecules`; normal boiling point row from NIST Chemistry WebBook SRD 69 in `data_objects.substance_points`; conditions and probe declared before measurement | provenance from the existing registers and the protocol; no refractive index used |
| **F7** | `A-T1` time-of-flight ratio | protocol chosen by this pre-registration |
| **F8** | uncertainty `1/1000` (0.001 absolute) | the declared limit from `SCALE_CALIBRATION_STUDY` §2, at most 0.001 absolute |
| **F9** | `abs(n_meas - n_pred) > 1/200` (0.005 absolute) | the declared A-T1 fail line from `SCALE_CALIBRATION_STUDY` §2 |
| **F10** | `prediction_fixed_before_measurement` | the prediction and record are fixed before the measurement; no measured index enters the prediction |

`validate_record(FIRST_RECORD)` gives `valid` with all ten required fields, and `prediction_for_record(FIRST_RECORD)` gives the fixed prediction with `measured = False`.

## 3. The pre-registered A-T1 reading

* **Reading.** A-T1 from `SCALE_CALIBRATION_STUDY` §2: measure the time-of-flight ratio of light through the declared medium and vacuum at the declared probe, `n_meas = t_medium / t_vacuum`. One arm holds liquid water at 293.15 K and 101.325 kPa; the reference arm holds vacuum. The probe vacuum wavelength is 589 nm (sodium D line), declared before measurement.
* **Prediction side.** Only `24`, the assigned weight `w = 8`, `Q`, the budget `24 + 8Q` and `T = 8Q`: `n_pred = (24 + 8Q)/(24 + 8Q) = 1` exactly. No `κ`, `h`, `c`, `N_A` and no measured index enters the prediction.
* **Fail line.** Fail the prediction if `abs(n_meas - 1) > 0.005` (`1/200` absolute). The measurement uncertainty must be at most `0.001` absolute; otherwise the result is inconclusive, not a pass (`SCALE_CALIBRATION_STUDY` §2 and §5).
* **Non-circularity.** The record and the prediction contain no measured index. Computing `T` from a measured index is forbidden: the record, rule R-M1, the prediction and the fail line are fixed before the measurement and are not repaired after it.
* **Result rule for all later rounds.** Once the reading runs, record the measured value, its uncertainty and its day. A miss is recorded as a failed prediction; an uncertainty wider than `0.001` absolute is inconclusive; the record, rule, prediction and fail line are not changed after the fact.
* **Reading taken (1 January 2027).** No time-of-flight apparatus exists in this workspace. The reading is taken from the published absolute refractive-index data at the declared medium, temperature and sodium D line: IAPWS R9-97 / Harvey, Gallagher and Levelt Sengers, J. Phys. Chem. Ref. Data 27, 761 (1998), Table 6 (water at 20 °C, 0.1 MPa, sodium D line 0.58926 µm: `n = 1.33335`) with Table 2 absolute uncertainty `1.5×10^-5` (0.40-0.70 µm, 5-60 °C, ambient liquid), based on the absolute measurements of Tilton and Taylor (1938). The 0.1 MPa table pressure differs from the declared 101.325 kPa by 1.325 kPa, below the printed uncertainty; the sodium D line 0.58926 µm is the declared 589 nm sodium D probe. The target quantity is the same; no in-house time-of-flight measurement is claimed.

## 4. Declared cases

| case | input | declared result |
|---|---|---|
| U1 | `FIRST_RECORD` | valid with 10 fields; `H2O` from the molecule register; 293.15 K and 101.325 kPa below the NIST boiling point row 373.15 K; no index field |
| U2 | `prediction_for_record(FIRST_RECORD)` | `status = predicted`, `w = 8`, `T = 8Q`, `n_pred = 1` exactly (printed `1.000000`), `measured = False` |
| U3 | record fail line and uncertainty | fail line `abs(n_meas - n_pred) > 1/200` (0.005) and uncertainty `1/1000` (0.001) at the `SCALE_CALIBRATION_STUDY` §2 limit |
| U4 | a measured index in the record or the assignment | refused `circular_assignment`; `measured = False` in every prediction |
| U5 | `first_reading_report()` | `reading_run = False`, `readings_run = 0`, `measured_index = None`; the study stays open |
| U6 | a later reading result | above the fail line: recorded as a failed prediction; uncertainty wider than `1/1000`: inconclusive; nothing repaired after the reading |

## 5. Marks declared before measurement

| mark | what it measures | how it is measured |
|---|---|---|
| **H1** | first real record | ten fields filled for liquid water from the molecule and NIST boiling-point registers and the declared protocol, validated `valid`, with no index data |
| **H2** | fixed prediction | rule R-M1 gives `w = 8`, `T = 8Q` and `n_pred = 1` exactly, equal to `(24 + 8Q)/(24 + 8Q)`, with `measured = False` |
| **H3** | protocol and fail lines | one A-T1 reading at 589 nm with fail line `abs(n_meas - n_pred) > 1/200` (0.005) and uncertainty limit `1/1000` (0.001) from `SCALE_CALIBRATION_STUDY` §2 |
| **H4** | non-circularity | a measured index in the record or the assignment is refused `circular_assignment`; the record carries no index field; the prediction carries `measured = False` |
| **H5** | integrity | pre-registration test: no reading run then, no stored measurement re-taken, no held check run and no Lean claim; exactness scan finds 0 float sites; focused tests pass (6 at close) |
| **W1** | reading result | met when the reading is taken and agrees within the fail line; missed when it disagrees; **missed**: the taken reading gives `1.33335` against `1`, difference `0.33335 > 0.005` |

**Declared before measurement.** Cases U1-U6 and marks H1-H5 and W1 were declared before any reading or measured index exists.

**Pre-registration result (measured 1 January 2027).** `first_reading_report()` gives `wrong = 0`, marks H1-H5 all true, `records_filled = 1`, `reading_run = False`, `measured_index = None`. The record validates as `valid` with all ten fields; the independent register checks hold (`H2O` from the molecule register; boiling point `373.15 K` at `101.325 kPa`; `293.15 K < 373.15 K`); rule R-M1 gives `n_pred = 1` exactly; the fail line is `abs(n_meas - n_pred) > 1/200` and the uncertainty limit is `1/1000`; a measured index in the record or the assignment is refused `circular_assignment`. The exactness scan finds 0 float sites and the 5 pre-registration tests pass. Mark **W1** was pending until the reading below.

**Reading result (measured 1 January 2027).** The reading is taken on 1 January 2027: `n_meas = 26667/20000 = 1.33335`, absolute uncertainty `3/200000 = 1.5×10^-5`, from IAPWS R9-97 / Harvey, Gallagher and Levelt Sengers 1998 (Table 6 at 20 °C, 0.1 MPa, sodium D line 0.58926 µm; Table 2 uncertainty `1.5×10^-5`), based on Tilton and Taylor 1938. Against the fixed prediction `n_pred = 1`, `abs(n_meas - n_pred) = 33335/100000 = 0.33335`, which exceeds the pre-registered fail line `1/200 = 0.005`; the uncertainty `1.5×10^-5` is at most the declared limit `1/1000 = 0.001`, so the result is not inconclusive. The prediction **failed** and mark **W1 is missed**. The measured value also exceeds the codeword-spectrum ceiling `(24 + 24Q)/(24 + 8Q) = 1.229919...` by `0.103431...`, so the reading also falsifies the codeword ceiling on water. `first_reading_result()` returns `outcome = failed`, `W1 = False`, marks H1-H5 true, `reading_run = True`, `readings_run = 1`, `measured_index = 1.33335`, `wrong = 0` and 0 float sites; the 6 focused tests pass. The record, rule R-M1, prediction and fail line stay as fixed before the reading; a failed prediction is recorded as failed and not repaired.

## 6. What this study does not claim

* It does not claim an in-house A-T1 time-of-flight run: the reading is taken from the published reference absolute-index data at the declared conditions (IAPWS R9-97) because no time-of-flight apparatus exists in this workspace.
* It does not repair the failed prediction: the record, rule R-M1, prediction and fail line are unchanged after the reading, and mark W1 stays missed.
* It does not run another reading under the failed rule; a new rule or a new pre-registration is needed before any further TAX reading.
* It does not re-take any stored measurement, run any held check or claim Lean verification (Q-002, Q-003).
* It does not change the settled definitions of D-027, D-028 or D-029, or the fail lines of `SCALE_CALIBRATION_STUDY`.

## 7. Files and status

* Prior studies: `studies/SCALE_CALIBRATION_STUDY.md` §2, §4.3 and §5; `studies/TAX_INDEX_LAW_STUDY.md` §1; `studies/TAX_MEDIUM_ASSIGNMENT_STUDY.md` §1-§3.
* Code: `src/glm_universal/reasoning/tax_medium.py` (`FIRST_RECORD`, `first_reading_report`, `FIRST_READING_VALUE`, `FIRST_READING_UNCERTAINTY`, `FIRST_READING_DAY`, `FIRST_READING_SOURCE`, `first_reading_result`), declared measurement-only in `runtime/toolbox.py`.
* Tests: `src/glm_universal/tests/test_tax_reading.py` (6 tests pass); `test_tax_medium.py` (5 tests pass).
* This study: `studies/TAX_READING_STUDY.md` and `studies/TAX_READING_STUDY.yaml`.
* Status: closed, measured; result failed, mark W1 missed, marks H1-H5 met; no in-house time-of-flight run and no stored measurement re-taken.
