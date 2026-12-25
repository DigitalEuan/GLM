# Folder Exact Arithmetic Study — exact branch, controls and finite claims, audited exactly

## Tier 0 — the coarse read

**Question.** Does the supplied `exact_arithmetic_study/exact_arithmetic_study/` folder — the exact-arithmetic visibility study itself, with its runner, controls, four summaries, 60 run CSVs, stored control records, figures and reports — give the GLM exact reusable evidence, and do its finite exact records hold when re-derived from the stored inputs without running the supplied scripts?

**Verdict.** The exact branch, the stored exact fields and the finite exact controls hold, and the float, empirical, figure, log and document defect claims are refused. Folder `exact_arithmetic_study/` is read in full (117 files: 61 CSV, 20 JSON, 9 Python, 9 text, 8 PNG, 5 Markdown, 3 JS plus two `.DS_Store` files of 6,148 bytes each; 33,533,333 bytes; SHA-256 `5880ab84...2354`). All 15 cases in all four summaries reproduce their exact branch fields (60/60 case records), all 67,500 run-CSV `exact_denom_bits` values match the re-derived exact trajectory frozen after the cap, and the exact controls hold. Five finite document defects are recorded: the reports say 12 cases where the code and summaries have 15; three input notes state finite decimals as `1/7` or `1/3` or give the wrong threshold delta; the denominator-cap keys are off by one exponent; the exact multiplier display round away tiny deltas; and the giant control-CSV bits beyond step 19 are stored-only. All eight marks F1-F8 are met.

**Deciding figure.** 8 of 8 marks F1-F8 met; 117 files, 33,533,333 bytes, SHA-256 `5880ab84...2354`; 60/60 exact summary records match; 67,500/67,500 run-CSV rows match exact denominator bits; 80/80 round-trip booleans match; five cap deaths (`15,17,19,21,23`) match actual caps `2^16..2^24`; `tool exact visibility` and `tools exact-visibility` answer with marks F1-F8 first.

**Recomputed by.** `glm_universal.reasoning.exact_visibility.audit`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 21 December 2026 by the intake round of Phase 426 (directives D23 and D7): the pre-registration of the D23 folder read of `exact_arithmetic_study/exact_arithmetic_study/`, written before any module of the round exists. It follows `EXACT_ARITHMETIC_STUDY.md` (the parent item study whose folder register leaves this folder named). The module and tests are written after this pre-registration; §8 is written after the measurement.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

## 0. What this document is

A **pre-registration** for one folder read under D23. The supplied item `exact_arithmetic_study` is at *Lean written* in `source_material/INTAKE.yaml` and its disposition is `helps`; its parent study [`EXACT_ARITHMETIC_STUDY.md`](EXACT_ARITHMETIC_STUDY.md) covers the exact-arithmetic decisions, and its D23 register lists `exact_arithmetic_study/` as `named` (`radix_grid_pure_int/` is already taken). This round reads the exact-arithmetic study folder itself: 117 files — 9 Python, 3 JS, 5 Markdown, 61 CSV, 20 JSON, 9 text, 8 PNG plus two `.DS_Store` files — and writes its audit module and tests after this pre-registration. §8 is written after the measurement.

The item is [`source_material/ToDo/exact_arithmetic_study`](../source_material/ToDo/exact_arithmetic_study) (kind: full study). Folder `exact_arithmetic_study/` holds 117 files and 33,533,333 bytes: 61 CSV, 20 JSON, 9 Python, 9 text, 8 PNG, 5 Markdown, 3 JS and 2 `.DS_Store` (6,148 bytes each, 12,296 bytes total). Its non-cache folder digest, with a null byte between the relative path and the SHA-256 of each file in sorted path order, is `5880ab84cda238ca72cb69ba32886cb869241e40d55a4a6e4fdb0ea735312354`.

## 1. What the folder offers, and what is taken

The folder offers the full battery of the exact-arithmetic visibility study:

* **`exact_arithmetic_study.py`** (812 lines, stdlib only): the 15-case runner over logistic, Hénon, gradient descent, two-strategy replicator and 1-D diffusion dynamics, with six semantics (`exact`, `f64`, `f32`, `dec25`, `dec50`, `dec100`), a `Fraction` exact branch with denominator-bit cap, event flags, invariants, gaps and `to_head` bounded decimal heads. It is parsed statically only; it is not run or imported.
* **`roundtrip_battery.py`** (163 lines): the `(n/d)*d == n` round-trip matrix across 10 rational pairs and 8 arithmetic semantics, stored as `roundtrip_battery.json`.
* **`controls.py`** (629 lines): the control battery (float32 validation, mpmath ladder, denominator caps, perturbations, long-run structure, rational intervals) that imports the runner and float/numpy/mpmath modules; it is not run.
* **The other six Python files** (`analysis.py`, `extra_probes.py`, `henon_battery_1000.py`, `limits_sweep.py`, `validated_intervals.py`, `exact_provenance_process.py`): analysis, probes and intervals using floats, numpy, mpmath or decimal, plus the 256-line pure `Fraction` Process DAG; all are parsed statically only and not run.
* **The three JS files** (`cycles_multi.js`, `independent_check.js`, `make_instrumented.js`): independent Node checks; parsed as text only and not run.
* **Four run archives** `results/results_250`, `results/results_250_orderb`, `results/results_2000`, `results/results_2000_orderb`: each with `summary.json` (15 cases, `cap_bits=1048576`, eval order `a` or `b`) and 15 case CSVs.
* **The controls folder** `results/controls`: 14 JSON files, including `denominator_caps.json`, `roundtrip_battery.json`, `js_check.json`, `certified_henon.json`, `analysis_tables.json`, plus the control CSV `logistic_L-nominal.csv`.
* **`results/analysis_tables.json`**, 5 Markdown reports (`PREREGISTRATION.md`, `FINAL_REPORT.md`, `DISCOVERY_LEDGER.md`, `CONTROL_REPORT.md`, `results/pilots.md`), 9 text logs, and 8 8-bit RGBA PNG headers under `plots/`.

**Taken this round, after exact verification:**

* the folder census and snapshot, with no supplied edit and no cache;
* the static facts of the 9 Python and 3 JS files, without running or importing any supplied module;
* the exact branch of all 15 cases re-derived from the stored inputs with integers and `Fraction` only: death step, alive-at-end, denominator-bit monotonicity, non-periodicity certificate, exact mass conservation, empty exact events and the six exact GD regime classes, matched against all four summaries (60/60 case records);
* all 67,500 run-CSV rows (step sequence and `exact_denom_bits`), plus the control CSV structure, its first 19 exact bits and its freeze rule;
* the exact finite controls: five denominator-cap deaths, the 80-cell round-trip matrix booleans and counts, the JS E/D/G/A exact checks, the certified-Hénon summary counts, the analysis-table joins and all 20 JSON parses;
* the finite document defects and the exact input deltas;
* the refusals stated in §6.

**Left open and not taken:** the supplied Python and JS scripts as executable modules; all float32/float64/decimal/mpmath trajectories, gaps, regimes and events other than the exact branch; Node long-run/cycle/horizon results; perturbation/bootstrap/Wilson statistics; PNG pixels; narrative logs; `.DS_Store`; wall-clock or qualitative claims; and the giant exact bits beyond step 19 of the control CSV.

## 2. The questions

* **Q1.** Does the supplied folder match its recorded census and digest without cache or edits, and what are its static Python and JS files?
* **Q2.** Do all exact summary fields of all 15 cases in all four archives reproduce the exact branch from the stored inputs, and do the exact events and GD classes match?
* **Q3.** Do all 60 run CSVs and the control CSV agree with the re-derived exact denominator-bit trajectory and the cap/freeze rule, and do the exact controls hold?
* **Q4.** Can the GLM call one exact tool and one CLI command that report the verified facts first, record the finite document defects and the refused claims, and keep the supplied bytes unchanged?

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| **F1** | folder snapshot and hygiene | 117 files: 61 CSV, 20 JSON, 9 Python, 9 text, 8 PNG, 5 Markdown, 3 JS plus 2 `.DS_Store` (6,148 bytes each, 12,296 total); 33,533,333 bytes; SHA-256 `5880ab84...2354`; no cache; unchanged after the audit; no supplied byte edited; all eight PNG headers are the recorded sizes (`plots/denominator_growth.png` 980×616, `plots/diffusion_conservation.png` 1540×560, `plots/gap_curves.png` 2800×504, `plots/henon_fate_map.png` 840×700, `plots/logistic_roundoff_structure.png` 1540×560, `plots/regime_precision_map.png` 1120×504, `plots/replicator_absorption.png` 980×588, `plots/stagnation_scaling.png` 1400×560), all 8-bit RGBA PNG |
| **F2** | supplied static files | all 9 supplied Python files parse; total 2,805 lines, 116 float literals, 45 `float()` calls with per-file counts matching the recorded table; the 3 JS files are read-only text (70/455/20 lines) and not run; no `/home` or Windows path found; the new module has 0 float sites, 0 certain float divisions, no inexact import and imports no supplied module |
| **F3** | exact summaries | all 4 summaries (`results_250` 250/a, `results_250_orderb` 250/b, `results_2000` 2000/a, `results_2000_orderb` 2000/b; `cap_bits=1048576`; 15 cases each) reproduce the re-derived exact branch on every field: `alive_at_end`, `death_step`, `denominator_bits_strictly_increasing`, `nonperiodicity_certificate_in_window`, `mass_conserved_exactly`; 60/60 records match; exact events are `{}` in 60/60; death steps are `19, None, 14, 17, 20, None, None, None, None, None, None, 16, None, 17, None` in case order (`25` means none); monotonicity is false only for `gd_G-stagnation`; mass conservation is true only for `diff_P-nominal`; the six exact GD regime classes match the stored `exact` classes (four divergent threshold cases, two convergent controls) |
| **F4** | CSV records | all 61 CSV files parse; the 60 run CSVs have 250 or 2000 rows (67,500 run rows total) with steps `1..n`, and every `exact_denom_bits` value matches the re-derived exact denominator bit length with the frozen previous value after the cap death (0 mismatches); the control CSV has 60 rows, its first 19 exact bits match the re-derived exact trajectory, and its rows 20..60 match the stored cap-`2^24` freeze pattern (rows 20..23 stored huge values up to 19,477,745, rows 24..60 frozen at 9,738,873); 67,560 CSV data rows in all |
| **F5** | controls and JSON records | all 20 JSON files parse; the five denominator-cap records match actual caps `2^16,2^18,2^20,2^22,2^24` with deaths `15,17,19,21,23` and monotonic true (key names are off by one and recorded as a defect); all 80 round-trip cells' `roundtrip_exact` booleans equal exact rational equality `Fraction(result) == n`, the 8 failure counts are `2,0,0,1,5,5,4,0`, and the maximum residual and worst pair match exactly for 7 of 8 semantics (the float64 stored maximum `1/9007199254740992` is recorded stored-only because its shortest repr cannot be converted without a binary float); JS exact checks E (denominators steps 0..12), D (odds law 40 steps), G (exact mass 12 steps) and A (four exact GD classes) hold; certified-Hénon summary matches its 17 records (3 escapes, 1 premature float64, divergence min/median/max 1/2/2, non-null vacuous steps 14 with min/median/max 390/404/425); analysis tables for 250 and 2000 match the summaries' case order, exact death step and non-periodicity certificate |
| **F6** | finite documents, defects and refusals | the five finite defects are recorded: reports say "12 cases" while the runner and summaries have 15 (60 case records, 360 case-semantic records); `logistic_L-r39` note says `x0=1/7` but stored input is `1/7 - 1/(7×10^30)`; `gd_G-stagnation` note says `c=1/3` but stored input is `1/3 - 1/(3×10^30)`; `gd_G-thresh-a3` PREREG says `+1e-27` and the script note says `+1e-29` while the stored delta is `+1/(3×10^30)`; diffusion `u0` uses finite decimals, not exact `1/3,1/6,1/7,1/9`; also the cap-key exponent off-by-one, the 25-digit exact multiplier display rounding tiny deltas, and the stored-only giant control-CSV bits rows 20..23; non-exact semantics, floats/decimal/mpmath, Node runs, empirical/perturbation/PNG/log/wall-clock/qualitative claims and supplied-script execution are refused |
| **F7** | GLM surface and tests | `tool exact visibility` with three English routes and `tools exact-visibility` answer with marks F1-F8 first in text and JSON; `GLM.py -q "what is in exact visibility"` exits 0 with marks `8/8`; focused tests pass; the new module has 0 float sites, 0 inexact or supplied imports |
| **F8** | records and manifests | the study manifest and Tier 0 report are current; `EXACT_ARITHMETIC_STUDY.md` folder register moves `exact_arithmetic_study/` from `named` to `taken`; `source_material/INTAKE.yaml` exact_arithmetic_study studies/evidence/next step agree; `WORK.yaml`, `STATUS.md` and `WHITEBOARD.md` record the round; no cache under `source_material/` |

## 4. Controls

* **Exact-branch control.** Every case is re-derived from the stored input strings with integer numerator/denominator reductions and `Fraction` only, no supplied code and no floats. The logistic `r=4`, anti-coordination replicator and GD threshold formulas are evaluated by exact integer recurrence or exact closed form; Hénon and diffusion use exact `Fraction` steps. A wrong input parse, recurrence, cap, freeze or event rule fails the stored summary or CSV record.
* **Summary control.** All four archives (two step counts, two evaluation orders) are checked against one re-derivation per case, so evaluation-order invariance and horizon invariance of the exact branch are tested over 60 records rather than sampled.
* **CSV control.** All 67,500 run rows are compared, step by step, against the exact trajectory with the frozen value after cap death; the 60-row control CSV is checked for its first 19 re-derived bits and for the stored cap-`2^24` freeze pattern; giant fractions beyond step 19 are not rebuilt and are recorded stored-only.
* **Control-record control.** The round-trip matrix is checked cell by cell with exact rational/decimal parsing; binary float residual fields that require a binary float model (the float64 maximum) are recorded stored-only; the JS E/D/G/A exact checks, certified-Hénon summary counts and analysis-table joins are recomputed from their stored records.
* **Document and refusal control.** Finite numeric defects in the reports and notes are recorded rather than repaired; float/decimal/mpmath/Node/empirical/PNG/log/wall-clock/qualitative claims are refused; supplied scripts are neither imported nor run; the folder digest before and after the audit must agree and no cache file may appear.
* **Exactness and snapshot controls.** The new module is scanned for float sites and certain float divisions; the folder digest before and after the audit is compared; no supplied module is imported and no `__pycache__` is created.

## 5. Lean obligations

No Lean file is written this round. The finite exact rational claims are verified by execution; no Lean verification is claimed. The parent item's `ExactArithmetic.lean` and the owner's `scripts/rebuild_lean.sh` stay as they are.

## 6. Refusals

* All non-exact semantics (`f64`, `f32`, `dec25`, `dec50`, `dec100`) numeric trajectories, gaps, drift, event steps and regime classes are refused; only finite exact string/boolean records that are internally checked are taken.
* Float/numpy/mpmath/decimal numerical outputs, Node JS long-run/cycle/horizon/statistics results, perturbation/bootstrap/Wilson/confidence-interval claims, PNG pixels and figure rendering, narrative logs, `.DS_Store` and wall-clock timings are refused.
* Supplied Python and JS scripts are not executed or imported.
* The giant exact control-CSV bits rows 20..23 are stored-only, not rebuilt; the float64 stored maximum residual is stored-only, not re-derived without a binary float.
* No held check (`corpus --check/--refresh/--write/--remeasure`, cache census, pinned takes, sign-off gates) is run, and no stored measurement is edited or retaken. No Lean verification is claimed.

## 7. What the GLM gains

One exact tool, `tool exact visibility` (three English routes), and one CLI, `tools exact-visibility`, give the GLM the verified exact branch of the 15-case exact-arithmetic study over four archives, the exact denominator-growth/death record for every case, the exact controls (caps, round-trip matrix, JS checks, certified-Hénon counts) and the finite defects, with all float and empirical claims explicitly refused. The existing parent query kind `EXACT_ARITHMETIC_STUDY` answers the nine decisions; this folder audit makes the stored exact record of that study callable and auditable in the tree.

## 8. Result after measurement

The folder audit lives in `reasoning/exact_visibility.py`, with 0 float sites, 0 certain float divisions, no inexact import and no supplied import; the folder stays at 117 files, 33,533,333 bytes and SHA-256 `5880ab84...2354` with no cache. All 60 exact summary records match (15 cases in each of the four archives, inputs equal, exact events empty in 60/60, GD exact classes 6/6): deaths are 19 (`L-nominal`), 14 (`L-r39`), 17 (`H-crisis`), 20 (`H-classic`), 16 (`R-absorb`), 17 (`R-stagnate`) and none for the other nine cases; monotonicity under the stored non-decreasing rule is false only for `gd_G-stagnation`; exact mass conservation is true only for `diff_P-nominal`. All 67,500 run-CSV rows match the re-derived exact denominator bits (deaths store the over-cap bits on the death row and freeze the previous bits after), and the 60-row control CSV matches its first 19 exact bits and the cap-`2^24` freeze pattern at 9,738,873 after death step 23 (rows 20..23 stored-only). The five cap deaths 15/17/19/21/23 match actual caps `2^16..2^24` with the stored key names off by one; all 80 round-trip booleans and eight failure counts match, seven residual rows match exactly, and the float64 stored residual `1/9007199254740992` is recorded stored-only; JS E/D/G/A checks, certified-Hénon counts (17 records, 3 escapes, 1 premature, 14 non-null vacuous steps) and analysis-table joins hold. Nine finite defects are recorded: reports say 12 cases where the code and summaries have 15; the three finite-decimal input deltas (`-1/(7×10^30)`, `-1/(3×10^30)`, `+1/(3×10^30)`); the threshold text mismatch; four diffusion cells are not exact `1/3,1/6,1/7,1/9`; cap keys off by one; two exact multiplier heads round away tiny deltas; the `denominator_bits_strictly_increasing` field is a non-decreasing test (true for constant dyadic bits 3); and the giant control bits are stored-only. `tool exact visibility` with three English routes and `tools exact-visibility` answer with marks F1-F8 first in text and JSON; `GLM.py -q "what is in exact visibility"` exits 0 with marks 8/8; 10 focused tests pass in 26.41 s. No held check ran and no Lean verification is claimed.
