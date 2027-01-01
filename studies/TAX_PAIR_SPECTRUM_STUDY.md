# The pair-codeword TAX spectrum pre-registered after the failed water reading

## Tier 0 — the coarse read

**Question.** After the water A-T1 reading failed the rule R-M1 prediction and exceeded the single-codeword ceiling, which new TAX spectrum can be pre-registered from the settled Golay codeword weights without fitting a tax to the measured index, what ceiling does it give, and what ceiling-only test follows before any new measurement?

**Verdict.** Pre-registered only; no reading run and no code written. From the four settled Golay codeword weights `{8, 12, 16, 24}` (D-029), the candidate **pair-codeword tax spectrum** takes every sum of two codeword weights, `S2 = {16, 20, 24, 28, 32, 36, 40, 48}`, with tax `T = wQ` and the locked denominator `24 + 8Q` (D-028). The vacuum stays the single octad `8Q` (D-028); the lightest medium state is weight `16` at index `1.114959`, and the ceiling is weight `48 = 24 + 24` at `(24 + 48Q)/(24 + 8Q) = 1.574797...`. The spectrum is built only from the four codeword weights and integer addition: no measured index, no required tax from the failed reading, and no threshold is fitted to `n_meas = 1.33335`. The failed water reading, rule R-M1, prediction, fail line and the settled gates D-027, D-028 and D-029 stay unchanged. Because the candidate spectrum differs from D-029, it is a candidate for a new owner gate G4 and admits no reading while D-029 stands. No new assignment rule is declared here, so A-T1 and A-L1 are not admitted; only the ceiling-only candidate A-F2 can test the new ceiling after G4. **Outcome (Phase 604).** The fixed water reading falsifies the pair-codeword spectrum before any gate or reading: every weight in `S2` misses `n_meas = 1.33335` by more than the `0.005` fail line (closest `w = 32` at `1.344878`, difference `0.011528`; `w = 28` at `1.287398`, difference `0.045951`; all other weights worse). Proposed gate G4 is therefore withdrawn and closed, not signed. Both `S2` and rule R-M2 are closed failed candidates; no reading is admitted or run, and no new fitted rule or spectrum is added.

**Deciding figure.** 8 weights `{16, 20, 24, 28, 32, 36, 40, 48}` from pair sums of the settled codeword weights `{8, 12, 16, 24}`; 8 exact index values from `1.114959` to ceiling `1.574797`; ceiling above the single-codeword ceiling `1.229919` by `0.344878`; 0 values fitted to `n_meas`; 0 readings run; 0 code files written; D-027, D-028, D-029 and the failed water reading unchanged; proposed gate G4 unsigned at pre-registration, then withdrawn and closed at Phase 604 after 8 of 8 weights fail the recorded water reading (closest difference `0.011528 > 0.005`); no new fitted rule or spectrum.

**Recomputed by.** (hand-written argument; nothing to recompute)

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 1 January 2027 (pre-registration before any code or new reading; Phase 602).*

## 1. What the recorded diagnosis says, and what it does not supply

`SCALE_CALIBRATION_STUDY` §4.4 records the failed A-T1 reading of `TAX_READING_STUDY` (Phase 600):

* the fixed water record gives rule R-M1 the valence count `2*1 + 6 = 8`, weight `w = 8` (the vacuum octad), tax `T = 8Q` and prediction `n_pred = 1`;
* the taken reading is `n_meas = 1.33335 ± 1.5×10^-5` on 1 January 2027 from IAPWS R9-97 (Harvey, Gallagher and Levelt Sengers 1998, Table 6 and Table 2; based on Tilton and Taylor 1938), with no in-house time-of-flight run;
* `abs(n_meas - 1) = 0.33335` exceeds the pre-registered `0.005` fail line, so the prediction failed and mark W1 is missed;
* `1.33335` exceeds the single-codeword ceiling `(24 + 24Q)/(24 + 8Q) = 1.229919...` by `0.103431...`;
* a law with `n(T) = (24 + T)/(24 + 8Q)` would need `T = 12.156989...`, a weight `31.197732...`, outside `{8, 12, 16, 24}` and `2.804779...` above `24Q = 9.352210...`.

The diagnosis gives two qualitative defects: the single-codeword ceiling is below a measured liquid index, and no single settled weight exceeds 24. It does **not** supply any constant for the new spectrum. The required tax `12.156989...`, its weight `31.197732...`, the measured index `1.33335` and the water record are not inputs to this pre-registration. No tax is inverted from a measured index (`SCALE_CALIBRATION_STUDY` §5).

The failed reading, the record, rule R-M1, the prediction, the fail line, κ (D-027), the tick budget `24 + 8Q` (D-028) and the single-codeword tax spectrum (D-029) stay unchanged. Nothing here repairs the failed prediction.

## 2. The candidate pair-codeword spectrum

The four admitted Golay codeword weights of D-029 are `{8, 12, 16, 24}`. The candidate spectrum takes every sum of two such weights:

`S2 = {a + b : a, b in {8, 12, 16, 24}} = {16, 20, 24, 28, 32, 36, 40, 48}`.

The tax of a weight `w in S2` is `T = wQ`, where `Q = Y + 1/8`, and the predicted index is

`n(w) = (24 + wQ)/(24 + 8Q)`.

The vacuum is unchanged: the single octad `w = 8` at `T = 8Q` and `n = 1` (D-028). The lightest medium state in S2 is `w = 16` at `16Q`, so a medium in this candidate spectrum cannot take the vacuum weight 8. The maximum is `w = 48 = 24 + 24`, giving the candidate ceiling `(24 + 48Q)/(24 + 8Q) = 1.574797...`.

| weight `w` | index `n(w)` printed to 6 places |
|---|---|
| 16 (`8 + 8`) | `1.114959` |
| 20 (`8 + 12`) | `1.172439` |
| 24 (`8 + 16`) | `1.229919` |
| 28 (`12 + 16`) | `1.287398` |
| 32 (`8 + 24` or `16 + 16`) | `1.344878` |
| 36 (`12 + 24`) | `1.402358` |
| 40 (`16 + 24`) | `1.459838` |
| 48 (`24 + 24`) | `1.574797` |

The weight 24 value equals the old single-codeword ceiling because it is the same weight `24`; weights 28, 32, 36, 40 and 48 are above the old ceiling. The new ceiling `1.574797...` is `0.344878...` above the old ceiling and below `2`.

**Why pair sums.** This is the next closure of the settled codeword spectrum under tax addition: one codeword is the vacuum octad and one codeword is the old medium spectrum; the smallest composite medium state is two octads. The construction uses only the four weights of D-029, integer addition and the locked denominator of D-028. It is a declared candidate, not a derivation that nature must follow. A different construction is a different pre-registration.

**No fitting from the measured water index.** No value of `S2`, the ceiling, the table or any threshold is chosen from `n_meas`, from the required tax `12.156989...`, from the weight `31.197732...` or from the failed reading. The measured value does not lie exactly on any S2 value; this is a consequence of the construction, not a target. The failed reading is kept as failed and is not re-scored under this candidate.

## 3. Gate and admission status

* **Old gates unchanged.** D-027 (κ name), D-028 (tick budget `24 + 8Q`) and D-029 (single-codeword spectrum `T = wQ` for `w in {8, 12, 16, 24}`, ceiling `1.229919...`) stay as recorded. G1, G2 and G3 of `SCALE_CALIBRATION_STUDY` are not edited.
* **Candidate spectrum differs from D-029.** The pair-codeword spectrum is not the settled spectrum, so it is not under test while D-029 stands. It is pre-registered as a candidate for a new owner gate **G4** (proposed, not signed): if the owner signs G4, the pair-codeword spectrum is the spectrum under test for new readings and the old codeword spectrum remains a closed, failed record. Without G4, no reading uses S2 and the old gates stay in force.
* **No new assignment rule.** This study declares no rule that assigns a weight in S2 to a real medium. Rule R-M1 is not repaired or replaced here. A-T1 and A-L1 are not admitted under S2 until a new independent assignment rule is pre-registered before any reading. The water record and rule R-M1 stay in `TAX_MEDIUM_ASSIGNMENT_STUDY` and `TAX_READING_STUDY` unchanged.
* **Ceiling-only candidate.** A-F2 of `SCALE_CALIBRATION_STUDY` §2 needs no assigned weight. After G4 is signed, A-F2 may test the new ceiling on a medium selected from a pre-existing independent source table before measurement. The fail line for that future test is fixed here as `n_meas > (24 + 48Q)/(24 + 8Q) + 1/200` (`1.574797... + 0.005`), with measurement uncertainty at most `0.001` absolute, as in `SCALE_CALIBRATION_STUDY` §2. No reading runs in this round; no old A-T1 reading is retaken or repaired.

## 4. Declared marks of this pre-registration

| mark | what it checks | result |
|---|---|---|
| **P1** | exact spectrum | S2 is exactly `{16, 20, 24, 28, 32, 36, 40, 48}`: every sum of two weights from `{8, 12, 16, 24}`, with minimum 16 and maximum 48; vacuum stays `8Q` | met |
| **P2** | exact ceiling and table | each of the 8 weights gives `n(w) = (24 + wQ)/(24 + 8Q)`; maximum at `w = 48` prints `1.574797`, above the old ceiling `1.229919` by `0.344878` and below `2` | met |
| **P3** | no fitting from `n_meas` | no weight, ceiling or threshold uses the measured index `1.33335`, the required tax `12.156989...` or the weight `31.197732...`; S2 is built only from the four codeword weights of D-029 and integer addition; no index is inverted to T (`SCALE_CALIBRATION_STUDY` §5) | met |
| **P4** | old records unchanged | the failed water A-T1 reading and its mark W1 missed, rule R-M1, the prediction, the fail line, the record and D-027, D-028, D-029 are unchanged; no old reading is re-scored or retaken | met |
| **P5** | gate honesty | the candidate differs from D-029; proposed gate G4 is unsigned; no reading is admitted while D-029 stands; no new assignment rule is declared, so A-T1 and A-L1 are not admitted; 0 readings run | met |
| **P6** | integrity | pre-registration only: no code, test, tool, stored measurement or corpus change; no held check run and no Lean build or Lean claim (Q-002, Q-003); this study and its manifest are dated and committed | met |

**Declared before any code or new reading.** Marks P1-P6 and the candidate spectrum were written before any implementation, new material record or new reading exists. This is a pre-registration record, not a measurement result.

## 5. What this study does not claim

* It does not repair the failed water A-T1 reading, does not change rule R-M1, and does not change D-027, D-028 or D-029.
* It does not claim that the pair-codeword spectrum is the true physical spectrum or that a real medium has a weight in S2.
* It does not declare a new assignment rule to a medium; A-T1 and A-L1 remain unmet under S2 until one is pre-registered.
* It does not run any reading, write any code, edit any existing study, re-take any stored measurement, run any held check or claim Lean verification.
* It does not fit a weight, tax or ceiling to the measured water index; the required tax `12.156989...` is recorded as history in `SCALE_CALIBRATION_STUDY` §4.4, not used as an input here.

## 6. Files and status

* Prior studies: `studies/SCALE_CALIBRATION_STUDY.md` §2, §4.3 and §4.4; `studies/TAX_INDEX_LAW_STUDY.md`; `studies/TAX_MEDIUM_ASSIGNMENT_STUDY.md`; `studies/TAX_READING_STUDY.md`.
* This study: `studies/TAX_PAIR_SPECTRUM_STUDY.md` and `studies/TAX_PAIR_SPECTRUM_STUDY.yaml`.
* Code and tests: none written in this round.
* Status: closed, failed candidate; rule R-M1 and settled gates D-027/D-028/D-029 unchanged; no reading run.

## 7. Outcome at Phase 604 — falsified and G4 withdrawn

**The pair-codeword spectrum is falsified by the fixed water reading.** The fixed water reading of `TAX_READING_STUDY` (Phase 600) gives `n_meas = 1.33335 ± 1.5×10^-5` at the sodium D line, with the fixed `0.005` fail line. Every weight in `S2` predicts an index outside that fail line:

| weight `w` | predicted index | difference from `1.33335` | result against `0.005` fail line |
|---|---|---|---|
| 16 | `1.114959` | `-0.218390` | fail |
| 20 | `1.172439` | `-0.160910` | fail |
| 24 | `1.229919` | `-0.103430` | fail |
| 28 | `1.287398` | `-0.045951` | fail |
| 32 | `1.344878` | `+0.011528` | fail |
| 36 | `1.402358` | `+0.069008` | fail |
| 40 | `1.459838` | `+0.126488` | fail |
| 48 | `1.574797` | `+0.241447` | fail |

The closest weight is `w = 32`, and its difference `0.011528` is still above `0.005`. The spectrum has no weight that matches the fixed water reading. So the pair-codeword spectrum is already falsified by a reading already recorded; it is closed as a failed candidate and is not repaired, refitted or re-scored.

**Rule R-M2 is also falsified.** `TAX_SHELL_ASSIGNMENT_STUDY` (Phase 603) assigns `H2O` the weight `32` and predicts `1.344878`; the recorded water reading differs by `0.011528 > 0.005`. Rule R-M2 is therefore also falsified by the fixed water reading. It is closed as a failed candidate.

**Decision on gate G4: withdrawn and closed, not signed.** Gate G4 was proposed to admit `S2` as the spectrum under test for new readings. Since `S2` is already falsified by the fixed water reading, admitting it would add no testable candidate and no admitted reading could pass it on water. Gate G4 is withdrawn and closed without signature. No reading is admitted under `S2` or R-M2.

**No further fitted rule or spectrum.** No new assignment rule and no new tax spectrum is added in this round or as a repair of these candidates. The failed water reading, rule R-M1, the prediction, the fail line and D-027, D-028 and D-029 stay unchanged. No code, no test and no reading run.
