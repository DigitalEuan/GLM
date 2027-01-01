# The first TAX refractive-index reading: the water material-data record fixed and the A-T1 time-of-flight reading pre-registered

## Tier 0 — the coarse read

**Question.** Under rule R-M1 and the fail lines of `SCALE_CALIBRATION_STUDY` §2, which real material-data record for a declared medium can be fixed independently of the refractive index, and what one admitted A-T1 time-of-flight reading follows before any measurement runs?

**Verdict.** Pending measurement after pre-registration: the first real ten-field material-data record is filled for liquid water (`H2O`, valence 8) at 293.15 K and 101.325 kPa with a 589 nm vacuum probe, using the molecule register and the NIST boiling point and no index data; `validate_record` accepts it; rule R-M1 fixes `w = 8`, `T = 8Q` and the predicted index `n_pred = 1` exactly; and one admitted A-T1 time-of-flight reading is pre-registered with the fail line `abs(n_meas - 1) > 1/200` (0.005) and the uncertainty limit `1/1000` (0.001) from `SCALE_CALIBRATION_STUDY` §2. No TAX reading runs and no measured index is stored.

**Deciding figure.** Pending reading; 1 real material-data record filled and validated (10 fields); 1 admitted reading pre-registered (A-T1); predicted index `1` exactly; fail line `0.005`; uncertainty limit `0.001`; 0 readings run; 0 measured indices stored; 5 focused tests pass.

**Recomputed by.** `glm_universal.reasoning.tax_medium.first_reading_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 1 January 2027 (pre-registration before any reading; Phase 599).*

## 1. What this study pre-registers

`TAX_MEDIUM_ASSIGNMENT_STUDY` (closed, Phase 598) implements rule R-M1 and the ten-field material-data record in cold `reasoning/tax_medium.py`: a formula unit of main-group elements admits the Golay weight `w = v` for the periodic-table valence count `v in {8, 12, 16, 24}` and predicts `n_pred = (24 + wQ)/(24 + 8Q)`; a record with all ten fields fixed before the reading is validated, and any measured index in the record or the assignment is refused `circular_assignment`. Rule R-M1 gives `H2O` the valence count `2*1 + 6 = 8`, so `w = 8`, `T = 8Q` and `n_pred = 1` exactly.

This study does two things and stops before any reading:

1. it fills the first **real material-data record** for liquid water from data that are fixed independently of the refractive index, and validates it with `validate_record`;
2. it pre-registers **one admitted reading**, the A-T1 time-of-flight ratio, with the prediction fixed by rule R-M1 and the fail line and uncertainty limit carried from `SCALE_CALIBRATION_STUDY` §2.

No reading runs in this study. `first_reading_report()` returns `reading_run = False`, `readings_run = 0` and `measured_index = None`.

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
| **H5** | integrity | no reading run, no measured index stored, no stored measurement re-taken, no held check run and no Lean claim; exactness scan finds 0 float sites; 5 focused tests pass |
| **W1** | reading result | met when the reading is taken and agrees within the fail line; missed when it disagrees; pending now |

**Declared before measurement.** Cases U1-U6 and marks H1-H5 and W1 were declared before any reading or measured index exists.

**Pre-registration result (measured 1 January 2027).** `first_reading_report()` gives `wrong = 0`, marks H1-H5 all true, `records_filled = 1`, `reading_run = False`, `measured_index = None`. The record validates as `valid` with all ten fields; the independent register checks hold (`H2O` from the molecule register; boiling point `373.15 K` at `101.325 kPa`; `293.15 K < 373.15 K`); rule R-M1 gives `n_pred = 1` exactly; the fail line is `abs(n_meas - n_pred) > 1/200` and the uncertainty limit is `1/1000`; a measured index in the record or the assignment is refused `circular_assignment`. The exactness scan finds 0 float sites and the 5 focused tests pass. Mark **W1** stays pending because no reading runs in this study.

## 6. What this study does not claim

* It does not run the A-T1 reading, does not measure any refractive index, and does not state that the prediction agrees or disagrees with any measurement.
* It does not fill a second record or change the record, rule R-M1, prediction or fail line after a reading.
* It does not re-take any stored measurement, run any held check or claim Lean verification (Q-002, Q-003).
* It does not change the settled definitions of D-027, D-028 or D-029, or the fail lines of `SCALE_CALIBRATION_STUDY`.

## 7. Files and status

* Prior studies: `studies/SCALE_CALIBRATION_STUDY.md` §2, §4.3 and §5; `studies/TAX_INDEX_LAW_STUDY.md` §1; `studies/TAX_MEDIUM_ASSIGNMENT_STUDY.md` §1-§3.
* Code: `src/glm_universal/reasoning/tax_medium.py` (`FIRST_RECORD`, `first_reading_report`), declared measurement-only in `runtime/toolbox.py`.
* Tests: `src/glm_universal/tests/test_tax_reading.py` (5 tests pass); `test_tax_medium.py` (5 tests pass).
* This study: `studies/TAX_READING_STUDY.md` and `studies/TAX_READING_STUDY.yaml`.
* Status: open; pre-registration measured, marks H1-H5 met, mark W1 pending; no TAX reading run.
