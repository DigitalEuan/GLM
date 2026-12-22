# Scale and calibration: candidate real measurements, gates and falsification thresholds

## Tier 0 — the coarse read

**Question.** Which real measurements of time, length and frequency could test the scale and calibration chain, which of those tests are independent of the anchor κ, what must be settled before any tick-rate calibration may run, and what fail line and non-circularity check does each candidate test carry?

**Verdict.** Pending measurement after pre-registration: this document lists the candidate real measurements, separates the anchor-free predictions such as `n(T) = (24 + T)/27` from the κ-dependent time and length outputs, gates every tick-rate calibration on the tick-budget question and on what κ names, and gives each candidate test a pre-declared falsification threshold and a non-circularity check. No calibration measurement is run in this round, and no runtime or reasoning code is written.

**Deciding figure.** This pre-registration round has 0 measurements run; it declares 10 candidate tests in 3 measurement kinds (time, length, frequency): 6 κ-dependent candidates, 4 anchor-free candidates; 2 owner decisions gate every tick-rate test; 1 separate housekeeping item is queued (the `test_nl_composition.py` harvest count drift, 1863 against 1704).

**Recomputed by.** `glm_universal.reasoning.kappa_anchor.kappa_report` for the current anchor figures; no new evaluation module is written in this pre-registration round.

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 22 December 2026 by the development round of Phase 473 (directives D7 and D13; owner direction D-021, D-022 and D-024): the scale and calibration study is pre-registered here and stops before implementation. Holds, labels and the iron catch test stay unchanged.*

## 0. What this document is

This is a pre-registration, not a measurement round. It declares which real measurements could test the scale chain, what each would test, which owner decisions gate them, and how each test could fail. It does not add code, change runtime or reasoning behaviour, run a calibration measurement, or claim any result.

The facts and figures below come from the existing reports in this repository: `source_material/ToDo/lean_to_add/aristotle_01/SUBSTRATE_LIGHTSPEED_REPORT.md`, `source_material/ToDo/lean_to_add/aristotle_01/substrate_speed_of_light.md`, and `studies/FRAME_OPERATOR_STUDY.md`. No held check runs; no corpus check, cache census, pinned take or sign-off gate runs; `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed, and no timing, memory or benchmark claim is made. "Tick-rate calibration" here means a test of the model's absolute time, length or frequency scale, not a run-time measurement of the machine.

## 1. What is fixed, and what is still open

**The chain in exact form.** One work unit has energy `E1 = κ / N_A`. The tick is `τ = h · N_A / κ`. A cell lasts `(24 + T) · τ` and has length `(24 + T) · c · τ`. At `κ = 190 kJ/mol`, the existing report gives `τ ≈ 2.1002 fs`, `λ1 = c · τ ≈ 629.6 nm`, and a cell of `27` ticks `≈ 17.0 µm`. Every dimensionful output is proportional to `1/κ`; a change of `κ` is a change of units. The report's anchor-covariance result and the `cellLength_ratio_kappa_free` result say the same thing: only dimensionless ratios can carry a substrate claim.

**Tick budget: two values are open.** The rounded budget is `27 = 24 + 3` ticks. The exact tax of a nonzero Golay codeword is `8Q = 8Y + 1 = 3.117403`, where `Q = Y + 1/8` and `Y = 1/(π + 2/π)`. The exact budget is therefore `24 + 8Q = 27.117403` ticks. The difference is about `0.435 %`, and it shifts the cell length from `17.0 µm` to `17.07 µm` when the other choices are held fixed. The choice between `27` and `24 + 8Q` is a definition choice, not a measurement.

**What κ names: the missing convention.** The GLM's diatomic register gives `D0(Br2) = 190.2 ± 0.3 kJ/mol`, the `0 K` dissociation energy. The element register gives the bromine homonuclear bond energy `193 kJ/mol`, the `298 K` value. The anchor `κ = 190 kJ/mol` lies inside the `D0` interval, but the repository has not declared whether `κ = 190` names the `0 K` `D0` quantity or the `298 K` bond enthalpy. The two conventions split by `3/193`, about `1.55 %`. That split is larger than the third-digit shift (`190 → 190.2`, `0.105 %`), the register half-width (`0.158 %`) and the tick-budget rounding (`0.435 %`). Until the convention is declared, a high-precision tick-rate result cannot say which value it had to match.

**Tax spectrum: open for the anchor-free law.** The report declares two possible tax spectra: integer TAX with `T ≤ 24`, which caps `n` at `48/27 = 16/9 = 1.7778`; and codeword TAX `w · (Y + 1/8)`, whose reachable index range is only about `[1.004, 1.235]`. The report calls fixing this spectrum the model's highest-value next step. An anchor-free test of `n(T)` is not gated on `κ`, but it cannot give one sharp prediction until the spectrum and the law's denominator (`27` or `24 + 8Q`) are declared. The tests below state this as gate G3.

**Anchor-free law.** `n(T) = (24 + T) / (24 + T0)` with `T0 = 3` for the rounded budget, so `n(T) = (24 + T) / 27`. It contains no `κ`, `h`, `N_A` or `c`. `n(3) = 1` and `n(8) = 32/27 ≈ 1.1852`; causality forces `T0` to be the minimum tax. Because it is dimensionless, it is a statement about tick accounting and can be tested without settling the `0 K` versus `298 K` question about `κ`.

## 2. Candidate real measurements

Each candidate is a real-world measurement that could be made later, not one already made here. The "fail line" is the pre-declared falsification threshold: the test fails when the measured value misses the prediction by more than that threshold, after counting the stated measurement uncertainty. The non-circularity check asks whether any constant used on the prediction side comes from the measurement being tested.

### 2.1 κ-dependent candidates (time, length and frequency)

| id | kind | candidate real measurement | prediction and what it would test | gate and status | pre-declared fail line | non-circularity check |
|---|---|---|---|---|---|---|
| **K-T1** | frequency / time | Measure the optical frequency `f` (period `1/f`) of a light source whose photons carry one work unit, for example a red line near `630 nm`. | `τ = h N_A / κ ≈ 2.1002 fs` and `f = 1/τ ≈ 4.76 × 10^14 Hz` at `κ = 190`. Tests whether one tick equals the anchor photon period. It is a κ re-expression, not new substrate evidence. | G1 and G2. Candidate only; not run. | Fail if the relative difference between measured and predicted `f` is more than `0.01` (1 %). The measurement uncertainty must be at most `0.002` relative; otherwise the test is inconclusive and does not count. | Passing: prediction side uses `h` and `N_A` (SI exact values) and `κ` from the bond register; the measured frequency comes from a Cs clock and does not supply `h`, `N_A` or `κ`. No target value enters the prediction. |
| **K-T2** | time | Measure the duration of one declared cell event (a physical process that the model says lasts one cell). | `T_cell = (24 + T0) τ`; `5.67 × 10^-14 s` for 27 ticks, or about `5.70 × 10^-14 s` for `24 + 8Q`. Tests the absolute cell duration and the tick budget. | G1 and G2. Candidate only; no independent one-cell event is declared, so not admitted yet. | Fail if relative difference is more than `0.01` (1 %); measurement uncertainty at most `0.002` relative. | Constants on the prediction side (`h`, `N_A`, `κ`, budget) do not come from the clock measurement. Circularity is blocked for a different reason: there is no pre-declared rule that says which real event is one cell. Until such a rule exists, the test is not admitted. |
| **K-L1** | length | Measure a real length independently identified as one cell, for example a structural spacing or an absorption or scattering length that the model maps to one cell without using the anchor photon. | `ℓ_cell = (24 + T0) c τ ≈ 17.0 µm` for 27 ticks; `≈ 17.07 µm` for `24 + 8Q`. Tests the absolute length scale. | G1 and G2. Candidate only; no independent one-cell length is declared, so not admitted yet. | Fail if relative difference is more than `0.02` (2 %); measurement uncertainty at most `0.002` relative. | Constants (`h`, `N_A`, `c` SI exact, `κ`, budget) are disjoint from the length measurement. A length obtained by measuring the anchor wavelength and multiplying by `27` is not independent: it carries the same information as K-T1 and is excluded. |
| **K-L2** | length | Measure the wavelength `λ1` of a photon carrying one work unit. | `λ1 = c τ ≈ 629.6 nm` at `κ = 190`. Tests the conversion of the anchor energy into a length; it carries the same information as K-T1 because `λ1 = c / f`. | G1 and G2. Candidate only; not run. | Fail if relative difference from the declared prediction is more than `0.01` (1 %); measurement uncertainty at most `0.002` relative. | Prediction side uses `h`, `N_A`, `c` (SI exact) and `κ` from the register; the target wavelength is measured against the metre realization. Disjoint. It is not independent evidence for the substrate beyond κ. |
| **K-F1** | frequency | Measure a molecular vibrational frequency or atomic transition frequency and compare it with the tick scale (`1/τ`). | The existing report notes that the tick is on a molecular-vibration timescale. The model gives no rule that assigns a named transition or vibration to a whole number of work units. | G1 and G2. Screened out: no quantitative prediction for a named transition, so not admitted. | If a later study declares a named transition and a work-unit count before measuring, fail if relative difference is more than `0.01` (1 %); uncertainty at most `0.002` relative. | The narrow constant check could be disjoint (prediction uses `h`, `N_A`, `κ`), but assignment of the transition to work units is missing. Any assignment fitted to the measured frequency would be circular, so the candidate stays out. |

### 2.2 Anchor-free candidates (time, length and frequency domain)

These candidates test the dimensionless refractive-index law, not the κ scale. Their predictions use only model integers and the declared tax of the medium. They are not gated on the `0 K` versus `298 K` question, but they need the tax spectrum and law form fixed first (G3).

| id | kind | candidate real measurement | prediction and what it would test | gate and status | pre-declared fail line | non-circularity check |
|---|---|---|---|---|---|---|
| **A-T1** | time | Measure the time-of-flight ratio of light through a declared medium and vacuum at a declared optical frequency: `n_meas = t_medium / t_vacuum`. | `n(T) = (24 + T) / 27` for a medium whose TAX `T` is fixed by a pre-declared rule (or the chosen exact-budget form). Tests the anchor-free law and its tax assignment. | G3. Candidate only; not run. | Fail if `abs(n_meas - n_pred) > 0.005` for any medium in the pre-declared held-out set. Measurement uncertainty must be at most `0.001` absolute; otherwise the result is inconclusive. | Passing: prediction side uses only `24`, `T` and `27` (or `24 + T0`). `T` must be assigned by a rule written before measurement, such as a declared Golay weight or integer-tax rule, and must not be computed as `27 n_meas - 24`. No `κ`, `h`, `c`, `N_A` or measured `n` enters the prediction. |
| **A-L1** | length | Measure the wavelength compression ratio or an interferometric phase ratio between vacuum and a declared medium: `n_meas = λ_vacuum / λ_medium`. | Same `n(T)` law and tax assignment as A-T1, by an independent length-based method. | G3. Candidate only; not run. | Fail if `abs(n_meas - n_pred) > 0.005` for any medium in the pre-declared held-out set; measurement uncertainty at most `0.001` absolute. | Passing: prediction side uses only `24`, `T`, `27` (or `24 + T0`); `T` is fixed before measurement; the measured wavelength ratio does not supply any constant in the prediction. |
| **A-F1** | frequency | Frequency-resolved refractometry: measure `n(f)` for the same declared medium at two or more declared optical frequencies. | For a fixed medium and fixed `T`, the simple law predicts `n` independent of probe frequency; it has no dispersion term. Tests that simple form. | G3. Candidate only; not run. | Fail if the spread between measured `n` values at the declared frequencies is more than `0.005`, or if any value misses its predicted `n(T)` by more than `0.005`; uncertainty at most `0.001` absolute. | Passing at pre-registration: prediction side contains only `24`, `T`, `27` (or `24 + T0`) and no frequency-dependent measured constant. `T` and the frequency list are declared before the measurement. If a later model adds dispersion, that needs a new pre-registration. |
| **A-F2** | frequency / refractometry | Measure the refractive index of a pre-declared held-out material whose expected index is well above `2` (for example a high-index optical material chosen from an independent list before measurement). | Under the integer-TAX spectrum (`T ≤ 24`), the law caps every medium at `n ≤ 16/9 = 1.7778`. Under the codeword-tax spectrum, the ceiling is about `1.235`. Tests the law's hard ceiling directly. | G3. Candidate only; not run. The spectrum must be declared first; if both spectra are still open, report both ceilings and score neither as a single pass. | Under the declared spectrum, fail if the measured index exceeds the ceiling by more than `0.005` absolute (`> 1.7778 + 0.005` for integer TAX, or `> 1.235 + 0.005` for codeword tax). Measurement uncertainty at most `0.001` absolute. | Passing: prediction side uses only `24`, the maximum TAX of the declared spectrum and the denominator. The material's index is not used inside the prediction; prior handbook classification may select the sample, but its measured `n` is target data only. |

**Candidates screened out before admission.** Besides K-F1, two other real measurements are commonly suggested and are not admitted yet. A **cell-sized structural length** without an independent rule for which feature is one cell fails the assignment part of the check, not the constant check (it overlaps K-L1). A **molecular vibration period as a direct tick** fails because the model does not assign a specific vibration to a work unit. Both stay listed so a later round does not mistake them for new tests. Each keeps the same fail line as its family (1 % relative for a dimensionful scale, 0.005 absolute for a refractive index) if a later pre-registration supplies the missing rule.

## 3. Anchor-free against κ-dependent

| class | predictions | constants on the prediction side | depends on κ? | depends on tax spectrum? | what it can test |
|---|---|---|---|---|---|
| **Anchor-free dimensionless** | `n(T) = (24 + T)/(24 + T0)` | `24`, `T`, denominator `27` or `24 + T0` | No | Yes: integer TAX ceiling `16/9` or codeword ceiling about `1.235` | Whether the index law matches measured indices and whether any medium breaks its ceiling. No `0 K` or `298 K` decision is needed. |
| **κ-dependent dimensionful** | `τ = h N_A/κ`, `T_cell`, `ℓ_cell`, `λ1`, and their frequencies | `h`, `N_A`, `c` (SI exact), `κ`, tick budget `27` or `24 + 8Q` | Yes, every output scales by `1/κ` | Yes for cell and length through the budget; not for `τ` | Whether a measured time, length or frequency equals the anchor scale. A pass can only confirm `κ` and the chosen definitions; it cannot test a dimensionless substrate claim on its own. |

The split matters: the `0 K` versus `298 K` convention (`1.55 %`) is larger than the tick-budget choice (`0.435 %`). A κ-dependent measurement cannot be scored against a single number while both are open, because the difference between declared predictions can be larger than a sensible fail line. The anchor-free law avoids that problem completely; its open problem is the tax spectrum and the rule that assigns TAX to a real medium.

## 4. Gates before any calibration run

G1 — tick-budget gate. Tick-rate calibration does not run or score until the owner settles whether the budget is `27 = 24 + 3` or the exact `24 + 8Q = 27.1174`. A run made before settlement is recorded as gated and is not evidence for either value. Once settled, the chosen value is written into every prediction before measurement.

G2 — κ-name gate. Tick-rate calibration does not run or score until the owner settles what `κ = 190 kJ/mol` names: the `0 K` dissociation energy `D0(Br2) = 190.2 ± 0.3 kJ/mol`, or the `298 K` bond enthalpy `193 kJ/mol`. A run made before settlement is recorded as gated. Once settled, the convention, the value and its uncertainty are declared before measurement, and `κ` is never fitted to the target measurement.

G3 — tax-spectrum and law-form gate for anchor-free tests. Before scoring A-T1, A-L1, A-F1 or A-F2, the model declares which tax spectrum is under test (integer TAX with ceiling `16/9`, or codeword tax with its lower ceiling) and whether the law uses `27` or `24 + 8Q`. If the spectrum is still open, both predictions are reported and neither is scored as a single pass. This gate does not depend on `κ`.

**Rule for all later rounds.** For every admitted test, write a measurement protocol first: the measured quantity, instrument and its uncertainty, sample or medium, the pre-declared tax assignment, the chosen gate values, the predicted value and the exact fail line. Then measure. A missed threshold is a failed prediction and is recorded as such; it is not repaired by changing `κ`, the budget, the tax spectrum, the medium or the threshold after the fact. A measurement whose uncertainty is wider than the pre-declared resolution is inconclusive, not a pass.

## 5. Non-circularity rule, stated once

For every candidate, the prediction side and the measurement side must be disjoint. The prediction side may contain only SI-defined constants (`h`, `c`, `N_A`), a pre-declared `κ` from the bond register, pre-declared model integers (`24`, `T`, `T0`, the budget) and a TAX value assigned to the medium by a rule written before measurement. The measurement side may contain the target time, length, frequency or index and the instrument realization. No constant on the prediction side may be fitted to the target measurement. In particular:

* Writing `T = 27 n_meas - 24` from the measured index and then quoting `(24 + T)/27` back as a prediction is circular and is forbidden. This is why the report's water coincidence (`T ≈ 12`) is reported as a coincidence, not as evidence.
* Fitting `κ` to the measured tick or wavelength and then quoting the same measurement as agreement is circular and is forbidden.
* Deriving a length from the measured anchor wavelength and multiplying by `27` repeats K-T1; it is not an independent test of a cell length.

The per-candidate tables in §2 already name the constants on each side and mark the two assignment gaps (K-T2, K-L1) and the screened-out candidates.

## 6. Pre-registration marks and the result of this round

| Mark | What is checked | Met when | Result |
|---|---|---|---|
| **S1** | candidate list | §2 lists real candidate measurements in time, length and frequency, and states what each would test | met |
| **S2** | separation | §1 and §3 separate anchor-free predictions such as `n(T) = (24 + T)/27` from κ-dependent outputs, and name the missing `0 K` versus `298 K` convention on `κ = 190 kJ/mol` | met |
| **S3** | gates | §4 gates every tick-rate calibration on the tick-budget question (`27` against `24 + 8Q`) and on what `κ` names, and states that a gated run is not scored | met (declared; nothing run) |
| **S4** | fail lines | every candidate test in §2 has a pre-declared falsification threshold and a stated measurement-uncertainty limit | met |
| **S5** | non-circularity | every candidate test in §2 has a non-circularity check; §5 states the rule that no constant on the prediction side comes from the measurement | met |
| **S6** | separate housekeeping item | the `test_nl_composition.py` harvest count drift (`1863` against `1704`) is queued separately in §7, and no runtime, test or evaluation code is edited in this round | met (queued; no code edited) |
| **S7** | pre-registration record and holds | the study and its manifest are committed and pushed to `freebuff/1c4495dac4c80fdbc340144f`; holds, labels and the iron catch test (`55.84` against `55.845`, D-021) stay unchanged; no held check runs | met in this round |

**Result.** Pre-registration only. No calibration measurement ran, no stored calibration report was created, and no pass or fail is claimed for any candidate. The candidate tests stay pending until the owner settles G1 and G2 (and the model settles G3 for the anchor-free tests). A later round that runs them must use the fail lines and non-circularity checks above, or write a new pre-registration before measuring.

## 7. Separate queued housekeeping item

The existing `test_nl_composition.py` failure is queued separately and is not part of this scale and calibration study. On the current tree the test reports a harvest count of `1863` against the stored expectation `1704`; this is a pre-existing drift in a stored module measurement, and `reasoning/nl_composition.py` has no diff in the recent rounds. No runtime code, test file or stored module measurement is edited in this round. The repair belongs in its own housekeeping round, with its own change, manifest sync and record entry. It must not be folded into a calibration change, and it does not block this pre-registration.

## 8. The next upcoming development tasks, and the benefit note

**How this round helps the GLM.** It turns the scale and calibration discussion into a fixed checklist: what could be measured, what each measurement would test, what must be decided first, and how each test could fail. It also makes clear that the dimensionful outputs are a restatement of `κ` and the tick budget, while the anchor-free index law is the part that can be tested without `κ`.

**Why the next tasks are next.** No calibration measurement can run honestly until the owner settles the tick budget (`27` or `24 + 8Q`) and what `κ` names (`0 K` `D0` or `298 K` bond enthalpy), and until the model fixes the tax spectrum for the anchor-free law. Those are decisions about definitions, not measurements. The `test_nl_composition.py` drift is independent housekeeping and stays separate.

Next upcoming development tasks (held document and figures checks are not on this list):

1. **Owner decisions for the gates** — settle the tick budget (`27` against `24 + 8Q`), what `κ` names (`0 K` `D0(Br2) = 190.2 ± 0.3 kJ/mol` against the `298 K` value `193 kJ/mol`), and the tax spectrum (integer TAX against codeword tax). Until then, tick-rate calibration stays gated.
2. **After the gates, pre-register and run one admitted calibration test** — start with the anchor-free ceiling test (A-F2) or the independent time-of-flight index test (A-T1), using the fail lines and non-circularity checks in §2; store the result with the day and do not edit labels or thresholds.
3. **Housekeeping round for `test_nl_composition.py`** — repair the stored harvest count drift (`1863` against `1704`) in its own round, without runtime changes to the calibration path.
4. **Parked owner items** — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
