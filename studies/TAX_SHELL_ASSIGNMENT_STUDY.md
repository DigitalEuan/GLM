# Rule R-M2: a shell-octad TAX-to-medium assignment for the pair-codeword spectrum

## Tier 0 — the coarse read

**Question.** Under the candidate pair-codeword spectrum `S2 = {16, 20, 24, 28, 32, 36, 40, 48}` of `TAX_PAIR_SPECTRUM_STUDY`, which new assignment rule maps one neutral main-group formula unit to a weight in `S2` from periodic-table data alone, with no weight or tax fitted to the measured water index?

**Verdict.** Pre-registered only; no reading run and no code written. Rule **R-M2** (the shell-octad rule) assigns one octad (weight 8) per occupied electron shell summed over the atoms of one neutral formula unit: `w = 8 * s`, where `s` is the sum of periodic-table period numbers of the atoms. A weight is admitted only when it lies in `S2`, so `s in {2, 3, 4, 5, 6}` gives weights `{16, 24, 32, 40, 48}`; a single period-1 atom gives `w = 8` (the vacuum octad) and is refused `no_pair_weight`, and `s >= 7` is refused `no_pair_weight`. Predicted indices are `(24 + wQ)/(24 + 8Q)`: `Ne` gives `1.114959`, `H2O` and `O2` give `1.344878`, `CO2` and `CH4` give `1.574797` (the candidate ceiling), and `NH3` gives `1.459838`. The rule uses only formula composition and periodic-table periods; no measured index, required tax, threshold or weight is fitted from `n_meas`. The failed water reading, rule R-M1, prediction, fail line and D-027, D-028 and D-029 stay unchanged. Because `S2` differs from D-029 and proposed gate G4 is unsigned, no reading is admitted under R-M2; no reading runs here. The recorded water reading also misses the R-M2 prediction for `H2O` (`1.344878` against `1.33335`, difference `0.011528 > 0.005`); that old result stays failed and is not repaired or retaken. **Outcome (Phase 604).** Rule R-M2 is falsified by the fixed water reading: its `H2O` prediction `1.344878` misses `n_meas = 1.33335` by `0.011528 > 0.005`. The pair-codeword spectrum `S2` is also falsified, because all 8 of its weights miss the same reading beyond `0.005` (closest `w = 32`, difference `0.011528`). Proposed gate G4 is withdrawn and closed, not signed. R-M2 and `S2` are closed failed candidates; no reading is admitted or run, and no new fitted rule or spectrum is added.

**Deciding figure.** Rule R-M2 maps `w = 8s` with period sum `s in {2, 3, 4, 5, 6}` to weights `{16, 24, 32, 40, 48}` inside `S2`; 5 admitted weights, 5 exact index values from `1.114959` to `1.574797`; 0 weights or taxes fitted from `n_meas`; 0 readings run; 0 code files written; failed water reading and D-027/D-028/D-029 unchanged; proposed gate G4 unsigned at pre-registration, then withdrawn and closed at Phase 604; R-M2 falsified on water (`1.344878` against `1.33335`, difference `0.011528 > 0.005`) and all 8 weights of `S2` fail the same reading; no new fitted rule or spectrum.

**Recomputed by.** (hand-written argument; nothing to recompute)

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 1 January 2027 (pre-registration before any code or new reading; Phase 603).*

## 1. What this study pre-registers

`TAX_PAIR_SPECTRUM_STUDY` (Phase 602) pre-registers the candidate pair-codeword spectrum `S2 = {a + b : a, b in {8, 12, 16, 24}} = {16, 20, 24, 28, 32, 36, 40, 48}`, with tax `T = wQ`, locked denominator `24 + 8Q` (D-028), vacuum `8Q` kept (D-028), and ceiling `(24 + 48Q)/(24 + 8Q) = 1.574797...`. It declares no rule that assigns a weight in `S2` to a medium. This study pre-registers that rule, **R-M2**, before any code or new reading. It runs no reading and writes no code.

**Assignment rule R-M2 (declared before any code or new reading).**

1. Each candidate medium has one declared neutral formula unit of main-group elements, fixed before any reading. A mixture, solution, alloy or glass without one formula unit is refused `no_formula_unit`. A formula unit with a d-block or f-block element is refused `no_shell_rule`.
2. The main-group element set and symbols are the same 44 symbols as rule R-M1. Each atom's occupied-shell count is its periodic-table period number: period 1: H, He; period 2: Li, Be, B, C, N, O, F, Ne; period 3: Na, Mg, Al, Si, P, S, Cl, Ar; period 4: K, Ca, Ga, Ge, As, Se, Br, Kr; period 5: Rb, Sr, In, Sn, Sb, Te, I, Xe; period 6: Cs, Ba, Tl, Pb, Bi, Po, At, Rn; period 7: Fr, Ra.
3. For one formula unit, the period sum is `s = sum over atoms of the atom's period number`. The weight is `w = 8 * s`: one octad per occupied electron shell.
4. The weight is admitted only when `w in S2`. Because `w` is a multiple of 8 and `S2 = {16, 20, 24, 28, 32, 36, 40, 48}`, the admitted period sums are `s in {2, 3, 4, 5, 6}`, giving weights `{16, 24, 32, 40, 48}`. Any other `s` is refused `no_pair_weight`. In particular a single period-1 atom gives `w = 8`, the vacuum octad, and is refused: under R-M2 a medium does not take the vacuum weight.
5. The tax is `T = wQ` and the predicted index is `n_pred = (24 + wQ)/(24 + 8Q)`, with `Q = Y + 1/8` and the locked denominator `24 + 8Q` of D-028. The rule adds no vacuum offset.
6. The rule reads only the formula unit and periodic-table period numbers. A measured index, dielectric constant, required tax or any other optical datum must not enter the assignment or the prediction; if one is passed in, the assignment is refused `circular_assignment`. No tax is inverted from a measured index (`SCALE_CALIBRATION_STUDY` §5).
7. R-M2 is an independent candidate rule. It uses occupied-shell count (period number) rather than R-M1's valence-electron count (group number). It does not replace R-M1, does not repair R-M1, and does not change the failed water record.

**What the rule is and is not.** R-M2 is a declared candidate mapping chosen for exactness (integer periodic-table counts), independence (period numbers only) and falsifiability (each admitted medium gets one fixed predicted index). It is not derived from the substrate model and is not fitted to any known index. The recorded water value is not an input.

## 2. Declared cases

| case | formula | period sum `s` | weight `w = 8s` | declared result |
|---|---|---|---|---|
| R1 | `H2O` | `1 + 1 + 2 = 4` | `32` | admitted in `S2`; `T = 32Q`; predicted index `(24 + 32Q)/(24 + 8Q)` printed `1.344878`; measured flag false |
| R2 | `Ne` | `2` | `16` | admitted in `S2`; predicted index printed `1.114959` (the lightest medium weight in the rule) |
| R3 | `CO2` | `2 + 2 + 2 = 6` | `48` | admitted in `S2`; predicted index printed `1.574797`, equal to the pair-codeword ceiling |
| R4 | `O2`, `NH3`, `CH4`, `Ar` | `4`, `5`, `6`, `3` | `32`, `40`, `48`, `24` | admitted; predicted indices printed `1.344878`, `1.459838`, `1.574797`, `1.229919` |
| R5 | `He`, `SO3`, `Fe2O3`, `N2+O2` | `1`, `3 + 2 + 2 + 2 = 9`, main-group refusal, mixture refusal | `8`, `72`, none, none | refused `no_pair_weight` (He weight 8 is the vacuum octad; SO3 weight 72 is outside `S2`); refused `no_shell_rule`; refused `no_formula_unit` |
| R6 | assignment given a measured index, or a prediction holding one | not applicable | not applicable | refused `circular_assignment`; no answer; prediction always carries `measured = false`; no T computed from an index |

**Check of the period sums and weights.** `H2O`: periods 1, 1 and 2, sum 4, weight 32. `Ne`: period 2, sum 2, weight 16. `CO2`: periods 2, 2 and 2, sum 6, weight 48. `O2`: sum 4, weight 32. `NH3`: periods 2, 1, 1 and 1, sum 5, weight 40. `CH4`: periods 2, 1, 1, 1 and 1, sum 6, weight 48. `Ar`: period 3, sum 3, weight 24. `He`: period 1, weight 8, not in `S2`. `SO3`: periods 3, 2, 2 and 2, sum 9, weight 72, not in `S2`.

## 3. The recorded water reading stays unchanged and is not fitted

The failed water A-T1 reading of `TAX_READING_STUDY` (Phase 600; consequence recorded in `SCALE_CALIBRATION_STUDY` §4.4) stays exactly as recorded: `n_meas = 1.33335 ± 1.5×10^-5`, day 1 January 2027, IAPWS R9-97 / Harvey, Gallagher and Levelt Sengers 1998, against the fixed rule R-M1 prediction `n = 1`; difference `0.33335 > 0.005`, outcome failed, mark W1 missed; the value also exceeds the old single-codeword ceiling `1.229919`. Rule R-M1, the record, the prediction and the fail line are not edited.

Rule R-M2 predicts for `H2O` the index `1.344878...` (weight 32, from the period sum 4). The recorded water reading `1.33335` differs from this by `0.011528...`, which is above the `0.005` fail line. So the recorded water reading also misses R-M2 on water; the old reading stays failed and is not repaired, retaken or re-scored. This pre-registration does not adjust the rule to remove that difference: the rule uses only periodic-table periods, and no weight, tax, ceiling or threshold is fitted to `n_meas`, to the required tax `12.156989...`, or to the earlier prediction. A future reading of a new medium would need its own pre-declaration and would not change either failed result.

## 4. Gates, scope and what stays unchanged

* **Settled gates unchanged.** D-027 (κ name), D-028 (tick budget `24 + 8Q`) and D-029 (single-codeword spectrum `{8, 12, 16, 24}`, ceiling `1.229919...`) remain as recorded. `SCALE_CALIBRATION_STUDY` G1, G2 and G3 are not edited.
* **Candidate spectrum gate.** `S2` differs from D-029. Proposed owner gate G4 of `TAX_PAIR_SPECTRUM_STUDY` is unsigned, so neither `S2` nor rule R-M2 is admitted for any reading while D-029 stands.
* **No reading and no code.** This was a pre-registration only: no assignment code, no test, no tool, no material record and no reading run. At Phase 604 the fixed water reading falsified R-M2 and `S2`, gate G4 was withdrawn and closed, and the study closed failed; no implementation or reading follows.
* **R-M1 unchanged.** R-M1 remains the closed failed candidate of `TAX_MEDIUM_ASSIGNMENT_STUDY` and `TAX_READING_STUDY`; R-M2 is a new candidate, not a repair.

## 5. Declared marks of this pre-registration

| mark | what it checks | result |
|---|---|---|
| **A1** | rule exactness | R-M2 is fully declared: one neutral main-group formula unit, 44-symbol periodic-table period table, `s` = sum of period numbers, `w = 8s`, admitted only when `w in S2`, named refusals `no_formula_unit`, `no_shell_rule`, `no_pair_weight`, `circular_assignment` | met |
| **A2** | exact predictions | admitted weights are `{16, 24, 32, 40, 48}` inside `S2`; R1-R4 give `(24 + wQ)/(24 + 8Q)` printed `1.114959`, `1.344878`, `1.574797` (equal to ceiling) and the four values of R4; every prediction has `measured = false` | met |
| **A3** | no fitting | no weight, tax, ceiling or threshold uses `n_meas = 1.33335`, the required tax `12.156989...` or the weight `31.197732...`; the weight comes only from periodic-table period numbers; no index is inverted to T | met |
| **A4** | old records unchanged | the failed water reading, mark W1 missed, rule R-M1, the prediction, the fail line and D-027, D-028, D-029 are unchanged; the recorded water comparison is stated honestly (`1.344878` against `1.33335`, difference `0.011528 > 0.005`) and not repaired or retaken | met |
| **A5** | gate and scope | `S2` differs from D-029; gate G4 is unsigned; no reading is admitted while D-029 stands; R-M2 does not replace R-M1; 0 readings run | met |
| **A6** | integrity | pre-registration only: no code, test, tool, stored measurement or corpus change; no held check run and no Lean build or Lean claim (Q-002, Q-003); this study and its manifest are dated and committed | met |

**Declared before any code or new reading.** Cases R1-R6 and marks A1-A6 were written before any R-M2 implementation or new reading exists.

## 6. What this study does not claim

* It does not claim that R-M2 is the true physical assignment or that any real medium has a weight in `S2`.
* It does not repair the failed water A-T1 reading or change rule R-M1, D-027, D-028 or D-029.
* It does not claim a new reading or a pass for any medium; the recorded water reading also misses the R-M2 prediction and stays failed.
* It does not write code, run a reading, re-take a stored measurement, run a held check or claim Lean verification.
* It does not fit a weight, tax, ceiling or threshold to `n_meas`.

## 7. Files and status

* Prior studies: `studies/TAX_PAIR_SPECTRUM_STUDY.md` §1-§3; `studies/SCALE_CALIBRATION_STUDY.md` §2, §4.4 and §5; `studies/TAX_MEDIUM_ASSIGNMENT_STUDY.md`; `studies/TAX_READING_STUDY.md`.
* This study: `studies/TAX_SHELL_ASSIGNMENT_STUDY.md` and `studies/TAX_SHELL_ASSIGNMENT_STUDY.yaml`.
* Code and tests: none written in this round.
* Status: closed, failed candidate; rule R-M2 and its parent pair-codeword spectrum are falsified by the fixed water reading; proposed gate G4 withdrawn and closed; no reading run; failed water reading, R-M1 and D-027/D-028/D-029 unchanged.

## 8. Outcome at Phase 604 — R-M2 falsified and G4 closed

**R-M2 is falsified by the fixed water reading.** R-M2 assigns `H2O` the weight `32` and predicts `n = 1.344878`. The fixed water reading gives `n_meas = 1.33335 ± 1.5×10^-5`, so the difference is `0.011528`, above the fixed `0.005` fail line. R-M2 is closed as a failed candidate. Its pre-registered marks A1-A6 remain met as a record of complete pre-registration; that does not make the rule pass a reading.

**The parent pair-codeword spectrum is also falsified.** Every weight in `S2 = {16, 20, 24, 28, 32, 36, 40, 48}` predicts an index that misses `n_meas = 1.33335` by more than `0.005` (closest `w = 32`, difference `0.011528`; `w = 28`, difference `0.045951`; all other weights worse). So `S2` itself has already failed the recorded water reading, independently of which rule assigns a weight to water. `TAX_PAIR_SPECTRUM_STUDY` §7 records the full table and closes `S2` as a failed candidate.

**Decision on gate G4: withdrawn and closed, not signed.** Gate G4 was proposed to admit `S2` for new readings. Since `S2` is already falsified by the fixed water reading, G4 is withdrawn and closed without signature. No reading is admitted under `S2` or R-M2.

**No new fitted rule or spectrum.** No replacement rule and no replacement spectrum is added. Rule R-M1, the failed water reading, the prediction, the fail line and D-027, D-028 and D-029 stay unchanged. No code, no test and no reading run.
