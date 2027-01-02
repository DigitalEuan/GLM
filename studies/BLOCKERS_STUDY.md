# What is holding the GLM back — six blockers, each with its measurement and the smallest experiment that would remove it

## Tier 0 — the coarse read

**Question.** Between what this system does now and reasoning over natural language, mathematics, physics, chemistry and Python script, what is actually in the way — and can each obstacle be demonstrated with a measurement rather than described with an adjective?

**Verdict.** Every blocker names a measurement: the pre-registered language probe scores 2 correct, 1 wrong and 31 refused of 34 against a declared pass mark, so it fails; the lexicon now holds 62 of the 127 words the probe uses and widening it moved the score by nothing, so the binding blocker is the parser rather than the vocabulary; and of this round's measured results 7 of the 11 derive an answer rather than look one up.

**Deciding figure.** <!--figure:probe-correct-->2<!--/figure--> correct, <!--figure:probe-wrong-->1<!--/figure--> wrong and <!--figure:probe-refused-->31<!--/figure--> refused of <!--figure:probe-questions-->34<!--/figure--> pre-registered questions, against a declared pass mark of <!--figure:probe-pass-mark-->17<!--/figure--> correct and at most 1 wrong.

**Recomputed by.** `glm_universal.reasoning.blockers.measure`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 28 December 2026 (T12: the tier-0 verdict is quoted in the body, so the stronger tier contract holds).*

**The answer, in short.** Every blocker names a measurement: the pre-registered language probe scores 2 correct, 1 wrong and 31 refused of 34 against a declared pass mark, so it fails; the lexicon now holds 62 of the 127 words the probe uses and widening it moved the score by nothing, so the binding blocker is the parser rather than the vocabulary; and of this round's measured results 7 of the 11 derive an answer rather than look one up.


*Last altered 15 December 2026 (Phase 296: the probe gains seven school-operation questions, with the pass mark declared again at 17 of 34 before the widened run; the grammar-alone run reads 2 correct, 1 wrong and 31 refused of 34, while the question path reads 33 correct, 0 wrong and 1 refusal with all 34 paraphrases kept.)*

*Last altered 15 December 2026 (Phase 286: the probe gains six questions for the six laws the typed planner gained on 14 December 2026, with the pass mark declared again before the widened run; the grammar-alone run reads 2 correct, 1 wrong and 23 refused of 26.)*

*Last altered 31 October 2026 (repository check: run commands rewritten to start from the repository root, `PYTHONPATH=src` and `src/GLM.py`; the text is otherwise unchanged.)*

---

## 0. What this document is

The rest of this round is about improving something the system already does.
This document is about the distance between that and what a reader would call
reasoning. It is deliberately unflattering, and it is written to be checkable:
every blocker names the measurement that demonstrates it and the smallest
experiment that would remove it, and the language probe was declared — its
questions, its scoring and its pass mark — before it was run.

## 1. Three things that are not the same

Almost every misunderstanding of a system like this one comes from running
three different mechanisms together. They are kept apart here, and every
measured result of the round is assigned to exactly one of them:

<!-- generated: blockers-ledger -->
| measured result | what it is | why it is that | measured in |
|---|---|---|---|
| register lookup by exact name (the describe solver) | `table` | the name is matched against the register index; no quantisation happens and no geometry is consulted | `glm_universal.runtime.session` |
| retrieval of a perturbed carrier over the norm ladder | `addressed` | the query is not the stored key -- it is the key plus a declared offset -- and the lattice cell is what recovers the identity | `glm_universal.reasoning.norm_escalation` |
| register, chemistry, physics, harmony and program-text classification of a perturbed carrier | `addressed` | the same mechanism answering a coarser question; the answer is still a label the register holds | `glm_universal.reasoning.operation_escalation` |
| dimensional exponent recovery | `addressed` | the exponents are read out of the cell, not computed; what the geometry supplies is the reading | `glm_universal.reasoning.operation_escalation` |
| equation checking over recovered exponent vectors | `derived` | the seven integer additions and the comparison are done by the system over values it recovered; no register holds the answer to the claim being checked | `glm_universal.reasoning.operation_escalation` |
| the containment order of the norm family | `derived` | every containment is composed from a handful of relative rules and then checked on generated points; none is stored | `glm_universal.substrate.norm_family` |
| the periodic eigenvalue at m = 3 (lambda = 9) | `derived` | the periodic law gives lambda = m^2, and a fresh interpreter re-derives 9 from the declared m and turn count alone (record ring-eigenvalue-m3) | `glm_universal.reasoning.derive_rule` |
| the step-with-delta transmission at k1 = 1, k2 = 2, g = 2 (8/13) | `derived` | the matching-conditions law gives T = 4*k1*k2/((k1 + k2)^2 + g^2), and a fresh interpreter re-derives 8/13 from the declared numbers alone (record step-delta-transmission-8-13) | `glm_universal.reasoning.derive_rule` |
| the radix-2 butterfly count of size 8 (12) | `derived` | the program reports 12 butterflies, and a fresh interpreter re-derives (N/2)*log2(N) = 12 from N alone (record fft-8-butterflies) | `glm_universal.reasoning.derive_rule` |
| the uniform maximum-entropy density on [1, 5] (1/4) | `derived` | the law's density field is 1/(b - a), and a fresh interpreter re-derives 1/4 from the declared ends alone (record uniform-density-1-5) | `glm_universal.reasoning.derive_rule` |
| the Kraft sum of the code 0, 01, 011 (7/8) | `derived` | the decider reads 7/8 as an exact Fraction, and a fresh interpreter re-derives it from the declared words and alphabet size alone (record ud-kraft-0-01-011) | `glm_universal.reasoning.derive_rule` |
| the rate posterior's normalising constant after 3 flips in 20 bits (23940) | `derived` | the Beta(k + 1, n - k + 1) law gives (n + 1)!/(k!*(n - k)!), and a fresh interpreter re-derives 23940 from the declared counts alone (record rate-posterior-3-20) | `glm_universal.reasoning.derive_rule` |
| the gradient-descent multiplier at eta = 2/5 and a = 3 (-1/5) | `derived` | the template's multiplier law gives 1 - eta*a, and a fresh interpreter re-derives -1/5 and |−1/5| < 1 from the declared eta and a alone (record gd-multiplier-2-5-3) | `glm_universal.reasoning.derive_rule` |
| the squared Griess distance of energy from torque (3/8) | `derived` | the layer-escalation instrument reports 3/8 with the substrate layer first and dimension, tensor_rank and nominal_kind carrying the difference; a fresh interpreter re-derives (1 + 1 + 1)/8 = 3/8 from the declared coordinate differences and scale alone (record layer-energy-torque-3-8) | `glm_universal.reasoning.derive_rule` |
| the power from voltage 12 V and resistance 4 ohm (36 W) | `derived` | the typed chain planner composes the unasked current 3 A through P = V I, and a fresh interpreter re-derives 36 W from the declared voltage and resistance alone (record stepwise-power-36) | `glm_universal.reasoning.derive_rule` |
| the thermal voltage at 300 K (k_B T / q) | `derived` | the thermal voltage is k_B T / q from the SI constants exactly, and a fresh interpreter re-derives it at 300 K from the declared constants alone (record thermal-voltage-300) | `glm_universal.reasoning.derive_rule` |
| the fb trace resistance at 22.9 mm (687/15625000 ohm) | `derived` | the trace resistance is rho L / (w t), and a fresh interpreter re-derives 687/15625000 ohm from the declared geometry and copper resistivity alone (record fb-trace-resistance) | `glm_universal.reasoning.derive_rule` |
| the molar mass of water (3603/200 = 18.015) | `derived` | the molar mass is recomputed on read from the formula and the element register as 2 x 1.008 + 15.999, and a fresh interpreter re-derives 3603/200 from the declared weights and counts alone (record molar-mass-water-3603-200) | `glm_universal.reasoning.derive_rule` |
| the definite integral of 3x^2 + 2x from 0 to 2 (12) | `derived` | the school form integrates exactly as F(2) - F(0), and a fresh interpreter re-derives 12 from the declared coefficients and limits alone (record integral-3x2-2x-0-2) | `glm_universal.reasoning.derive_rule` |
| the limit of sin(5x)/x as x goes to 0 (5) | `derived` | the school form applies sin(t)/t -> 1 at t = 0 to give a / b, and a fresh interpreter re-derives 5 from the declared numbers alone (record sine-limit-5x-x) | `glm_universal.reasoning.derive_rule` |
| the projectile's maximum height at 30 degrees, 20 m/s and g = 10 m/s^2 (5 m) | `derived` | the school form squares the exact sine 1/2 and divides by twice gravity, and a fresh interpreter re-derives 5 m from the declared speed, exact sine and gravity alone (record projectile-height-30-20-10) | `glm_universal.reasoning.derive_rule` |
| the exact energy of a 400 nm photon (1989/4000000000000000000000 J), rounded to 4.97e-19 J | `derived` | the school form computes h c / lambda exactly and rounds it by its declared 3-significant-figure rule; a fresh interpreter re-derives the exact rational 1989/4000000000000000000000 J from the declared constants and wavelength alone (record photon-energy-400nm) | `glm_universal.reasoning.derive_rule` |
| 3 metres in feet (1250/127 = 9.8425 rounded) | `derived` | the convert frame divides by the exact foot factor 381/1250 metre, and a fresh interpreter re-derives 1250/127 from the declared length and factor alone (record metres-3-in-feet) | `glm_universal.reasoning.derive_rule` |
| the train's speed from 150 m in 25 s (6 m/s) | `derived` | the typed derivation planner applies speed = distance / time, and a fresh interpreter re-derives 6 m/s from the declared premises alone (record task-S1) | `glm_universal.reasoning.derive_tasks` |
| the block's density from 2400 g and 300 cm^3 (8 g/cm^3) | `derived` | the typed derivation planner applies density = mass / volume, and a fresh interpreter re-derives 8 g/cm^3 from the declared premises alone (record task-S2) | `glm_universal.reasoning.derive_tasks` |
| 2.5 km in metres (2500 m) | `derived` | the typed derivation planner multiplies the length by the declared factor, and a fresh interpreter re-derives 2500 m from the declared premises alone (record task-S3) | `glm_universal.reasoning.derive_tasks` |
| the greatest of 1.5 m, 140 cm and 1600 mm (8/5 m = 1.6 m) | `derived` | the typed derivation planner converts each height to m and takes the greatest, and a fresh interpreter re-derives 8/5 m from the declared premises alone (record task-S4) | `glm_universal.reasoning.derive_tasks` |
| the molar mass of H2O on the declared masses (18 g/mol) | `derived` | the typed derivation planner sums the element masses by count, and a fresh interpreter re-derives 18 g/mol from the declared premises alone (record task-S5) | `glm_universal.reasoning.derive_tasks` |
| the oxygen mass fraction of H2O on the declared masses (8/9) | `derived` | the typed derivation planner divides the oxygen mass by the molar mass, and a fresh interpreter re-derives 8/9 from the declared premises alone (record task-S6) | `glm_universal.reasoning.derive_tasks` |
| 2(3x - 4) + 5x simplified to 11x - 8 (3 at x = 1) | `derived` | the school form collects like terms to 11x - 8, and a fresh interpreter re-derives the value 3 at x = 1 from the declared coefficients alone (record like-terms-2-3x-4-5x) | `glm_universal.reasoning.derive_rule` |
| the roots of x^2 - 5x + 6 = 0 (x = 2 and x = 3, sum 5) | `derived` | the school form finds the exact rational roots 2 and 3 from the discriminant 1, and a fresh interpreter re-derives their sum 5 from the declared coefficients alone (record quadratic-roots-2-3) | `glm_universal.reasoning.derive_rule` |
| the derivative of 4x^3 - 2x^2 + 7x - 9 (12x^2 - 4x + 7, 15 at x = 1) | `derived` | the school form differentiates the polynomial to 12x^2 - 4x + 7, and a fresh interpreter re-derives its value 15 at x = 1 from the declared coefficients alone (record derivative-4x3-2x2-7x-9) | `glm_universal.reasoning.derive_rule` |
| the indefinite integral of 3x^2 + 2x (x^3 + x^2 + C; 2 at x = 1 with C = 0) | `derived` | the school form integrates the polynomial to x^3 + x^2 + C, and a fresh interpreter re-derives 2 at x = 1 with C = 0 from the declared coefficients alone (record indefinite-integral-3x2-2x) | `glm_universal.reasoning.derive_rule` |
| 2 + 2 = 4 by exact integer addition | `derived` | the typed planner adds the two parsed operands, and a fresh interpreter re-derives 4 from the declared numbers alone (record arithmetic-add-2-2) | `glm_universal.reasoning.derive_rule` |
| the greatest common divisor of 12 and 18 (6) | `derived` | the typed planner runs Euclid's algorithm on the pair, and a fresh interpreter re-derives 6 from the declared pair alone (record gcd-12-18) | `glm_universal.reasoning.derive_rule` |
| 91 is not prime: its least divisor greater than 1 is 7 (91 = 7 x 13) | `derived` | the typed planner tests primality by trial division and reports 91 = 7 x 13, and a fresh interpreter re-derives the least divisor 7 from the declared number alone (record prime-91-factor-7) | `glm_universal.reasoning.derive_rule` |
| the prefix code with lengths 1, 2, 3, 3 (Kraft sum 1) | `derived` | the prefix-code frame returns code 0, 10, 110, 111 with Kraft sum 1, and a fresh interpreter re-derives 1/2 + 1/4 + 1/8 + 1/8 = 1 from the declared lengths and alphabet size alone (record prefix-kraft-1-2-3-3) | `glm_universal.reasoning.derive_rule` |
| energy is more abstract than water on the abstract_concrete scale (difference 3/4) | `derived` | the order plan compares the stored abstract_concrete values 1/4 for energy and 1/1 for water, and a fresh interpreter re-derives the exact difference 3/4 from the declared values alone (record abstract-concrete-energy-water-3-4) | `glm_universal.reasoning.derive_rule` |
| 100 degrees Celsius in Fahrenheit (212) | `derived` | the temperature computation applies F = 9/5 C + 32 exactly, and a fresh interpreter re-derives 212 from the declared Celsius amount alone (record temperature-100c-to-fahrenheit-212) | `glm_universal.reasoning.derive_rule` |
| 3 metres in feet and inches (9 feet 10.11 inches; 15000/127 inches total) | `derived` | the compound-feet computation divides by the exact inch factor 254/10000 metre and takes whole feet, and a fresh interpreter re-derives the exact 15000/127 inches from the declared length and factors alone (record compound-feet-3m-total-inches) | `glm_universal.reasoning.derive_rule` |
| 2 kilograms is heavier than 3 pounds (3 pounds = 136077711/100000000 kg) | `derived` | the comparison converts 3 pounds to kilograms with the exact pound factor and compares it with 2 kg, and a fresh interpreter re-derives 136077711/100000000 kg and the ordering from the declared numbers alone (record measured-compare-3lb-in-kg) | `glm_universal.reasoning.derive_rule` |
| the median of 2, 4, 6, 8 (5) | `derived` | the median computation sorts the numbers and takes the mean of the two middle values, and a fresh interpreter re-derives 5 from the declared list alone (record median-2-4-6-8) | `glm_universal.reasoning.derive_rule` |
| the rational square root of 9/16 (3/4) | `derived` | the root is the exact integer-root quotient of numerator and denominator and squares back to 9/16, and a fresh interpreter re-derives 3/4 from the declared fraction alone (record sqrt-9-16) | `glm_universal.reasoning.derive_rule` |
| the atomic mass of carbon-14 (652196866358/46574705121 u = 14.003242 u) | `derived` | the isotope computation applies A + Delta/(1 u c^2) with the AME2020 mass excess 3019.89328 keV and the CODATA 2018 constant 931494.10242 keV, and a fresh interpreter re-derives the exact rational mass from the declared terms alone (record isotope-mass-carbon-14) | `glm_universal.reasoning.derive_rule` |
| 0 degrees Celsius in Fahrenheit (32) | `derived` | the temperature computation applies F = 9/5 C + 32 exactly, and a fresh interpreter re-derives 32 from the declared Celsius amount alone (record temperature-0c-to-fahrenheit-32) | `glm_universal.reasoning.derive_rule` |
| 25 degrees Celsius in Fahrenheit (77) | `derived` | the temperature computation applies F = 9/5 C + 32 exactly, and a fresh interpreter re-derives 77 from the declared Celsius amount alone (record temperature-25c-to-fahrenheit-77) | `glm_universal.reasoning.derive_rule` |
| 212 degrees Fahrenheit in Celsius (100) | `derived` | the temperature computation applies C = 5/9 (F - 32) exactly, and a fresh interpreter re-derives 100 from the declared Fahrenheit amount alone (record temperature-212f-to-celsius-100) | `glm_universal.reasoning.derive_rule` |
| 2 metres in feet and inches (6 feet 6.74 inches; 10000/127 inches total) | `derived` | the compound-feet computation divides by the exact inch factor 254/10000 metre and takes whole feet, and a fresh interpreter re-derives the exact 10000/127 inches from the declared length and factors alone (record compound-feet-2m-total-inches) | `glm_universal.reasoning.derive_rule` |
| 1.8 metres in feet and inches (5 feet 10.87 inches; 9000/127 inches total) | `derived` | the compound-feet computation divides by the exact inch factor 254/10000 metre and takes whole feet, and a fresh interpreter re-derives the exact 9000/127 inches from the declared length and factors alone (record compound-feet-1-8m-total-inches) | `glm_universal.reasoning.derive_rule` |
| 30 inches in feet and inches (2 feet 6 inches; 30 inches total) | `derived` | the compound-feet computation splits 30 inches into two whole feet and 6 inches, and a fresh interpreter re-derives the exact total 30 inches from the declared length alone (record compound-feet-30in-total-inches) | `glm_universal.reasoning.derive_rule` |
| a kilogram of feathers and a kilogram of steel have the same weight (difference 0 kg) | `derived` | the comparison converts both masses to the same unit and subtracts them, and a fresh interpreter re-derives the difference 0 from the declared amounts and factor alone (record measured-compare-feathers-steel-difference-0) | `glm_universal.reasoning.derive_rule` |
| 7 feet is longer than 2 metres (2667/1250 m = 2.1336 m) | `derived` | the comparison converts 7 feet to metres with the exact foot factor and compares it with 2 metres, and a fresh interpreter re-derives 2667/1250 m and the ordering from the declared numbers alone (record measured-compare-7ft-in-m) | `glm_universal.reasoning.derive_rule` |
| 5 kilometres is longer than 3 miles (603504/125 m = 4828.032 m) | `derived` | the comparison converts 3 miles to metres with the exact mile factor and compares it with 5 kilometres, and a fresh interpreter re-derives 603504/125 m and the ordering from the declared numbers alone (record measured-compare-3mi-in-m) | `glm_universal.reasoning.derive_rule` |
| the median of 3, 9, 7 (7) | `derived` | the median computation sorts the numbers and takes the middle value, and a fresh interpreter re-derives 7 from the declared list alone (record median-3-9-7) | `glm_universal.reasoning.derive_rule` |
| the median of 10, 2, 5 (5) | `derived` | the median computation sorts the numbers and takes the middle value, and a fresh interpreter re-derives 5 from the declared list alone (record median-10-2-5) | `glm_universal.reasoning.derive_rule` |
| the median of 1, 3, 3, 9 (3) | `derived` | the median computation sorts the numbers and takes the mean of the two middle values, and a fresh interpreter re-derives 3 from the declared list alone (record median-1-3-3-9) | `glm_universal.reasoning.derive_rule` |
| the rational square root of 9 (3) | `derived` | the root is the exact integer square root and squares back to 9, and a fresh interpreter re-derives 3 from the declared fraction alone (record sqrt-9) | `glm_universal.reasoning.derive_rule` |
| the rational square root of 144 (12) | `derived` | the root is the exact integer square root and squares back to 144, and a fresh interpreter re-derives 12 from the declared fraction alone (record sqrt-144) | `glm_universal.reasoning.derive_rule` |
| the rational square root of 25 (5) | `derived` | the root is the exact integer square root and squares back to 25, and a fresh interpreter re-derives 5 from the declared fraction alone (record sqrt-25) | `glm_universal.reasoning.derive_rule` |
| the atomic mass of oxygen-16 (1489916863655/93149410242 u = 15.994915 u) | `derived` | the isotope computation applies A + Delta/(1 u c^2) with the AME2020 mass excess -4737.00217 keV and the CODATA 2018 constant 931494.10242 keV, and a fresh interpreter re-derives the exact rational mass from the declared terms alone (record isotope-mass-oxygen-16) | `glm_universal.reasoning.derive_rule` |
| the atomic mass of uranium-235 (3649033880845/15524901707 u = 235.043928 u) | `derived` | the isotope computation applies A + Delta/(1 u c^2) with the AME2020 mass excess 40918.782 keV and the CODATA 2018 constant 931494.10242 keV, and a fresh interpreter re-derives the exact rational mass from the declared terms alone (record isotope-mass-uranium-235) | `glm_universal.reasoning.derive_rule` |
| the W1 Ohm wheel derives power = current^2 * resistance and at 2 A and 5 ohm gives 20 W (wheel derivability) | `derived` | the wheel's exact certificate is 1 x [voltage = current * resistance] + 1 x [power = voltage * current], giving power = current^2 * resistance; at current 2 A and resistance 5 ohm the exact evaluation is 20 W, and a fresh interpreter re-derives 20 from the declared numbers alone (record wheel-ohm-power-current-2-resistance-5) | `glm_universal.reasoning.derive_rule` |
| the hypothesis engine refutes 'n^2 + n + 41 is prime for every n' at its least counterexample n = 40 (1681 = 41^2, not prime) | `derived` | the engine's exact predicate reads n = 40 as 1681 = 41^2, not prime, with the Lean theorem euler_not_prime_40; a fresh interpreter re-derives 40 by exact trial division from the declared polynomial and start alone (record conjecture-euler-least-counterexample-40) | `glm_universal.reasoning.derive_rule` |
| the stepwise chain at pressure 5, area 2 and velocity 3 gives power 30 W (W6 then W5; stepwise chain planner) | `derived` | W6 gives force = pressure * area = 10 and W5 gives power = force * velocity = 30; a fresh interpreter re-derives 30 from the three declared numbers alone (record stepwise-power-pressure-5-area-2-velocity-3) | `glm_universal.reasoning.derive_rule` |
| the radix-2 FFT of size 16 has 32 butterflies in 4 stages of 8 (typed planner) | `derived` | the butterfly count is (N/2)*log2(N) = 8*4 = 32 for size 16, and a fresh interpreter re-derives 32 from the declared size alone (record fft-16-butterflies) | `glm_universal.reasoning.derive_rule` |
| the W3 capacitor at capacitance 1/2 and voltage 4 has energy 4 J (wheel derivability) | `derived` | the W3 electrostatics wheel derives energy = 1/2 * capacitance * voltage^2, and at capacitance 1/2 and voltage 4 the exact evaluation is 4 J; a fresh interpreter re-derives 4 from the declared numbers alone (record wheel-capacitor-energy-capacitance-half-voltage-4) | `glm_universal.reasoning.derive_rule` |
| the first 64 cells of Rule 30's centre column have 35 black cells, share 35/64 (hypothesis engine) | `derived` | the Rule 30 centre computation from one black cell gives 35 black cells in 64, and a fresh interpreter re-derives the exact share 35/64 by simulating the declared rule alone (record rule30-centre-64-share-35-64) | `glm_universal.reasoning.derive_rule` |
| the stepwise chain at pressure 4, area 3 and velocity 2 gives power 24 W (W6 then W5; stepwise chain planner) | `derived` | W6 gives force = pressure * area = 12 and W5 gives power = force * velocity = 24; a fresh interpreter re-derives 24 from the three declared numbers alone (record stepwise-power-pressure-4-area-3-velocity-2) | `glm_universal.reasoning.derive_rule` |
| the radix-2 FFT of size 32 has 80 butterflies in 5 stages of 16 (typed planner) | `derived` | the butterfly count is (N/2)*log2(N) = 16*5 = 80 for size 32, and a fresh interpreter re-derives 80 from the declared size alone (record fft-32-butterflies) | `glm_universal.reasoning.derive_rule` |
| the W3 capacitor at capacitance 2 and voltage 3 has energy 9 J (wheel derivability) | `derived` | the W3 electrostatics wheel derives energy = 1/2 * capacitance * voltage^2, and at capacitance 2 and voltage 3 the exact evaluation is 9 J; a fresh interpreter re-derives 9 from the declared numbers alone (record wheel-capacitor-energy-capacitance-2-voltage-3) | `glm_universal.reasoning.derive_rule` |
| the first 32 cells of Rule 30's centre column have 18 black cells, share 9/16 (hypothesis engine) | `derived` | the Rule 30 centre computation from one black cell gives 18 black cells in 32, and a fresh interpreter re-derives the exact share 9/16 by simulating the declared rule alone (record rule30-centre-32-share-9-16) | `glm_universal.reasoning.derive_rule` |
| the stepwise chain at pressure 6, area 2 and velocity 5 gives power 60 W (W6 then W5; stepwise chain planner) | `derived` | W6 gives force = pressure * area = 12 and W5 gives power = force * velocity = 60; a fresh interpreter re-derives 60 from the three declared numbers alone (record stepwise-power-pressure-6-area-2-velocity-5) | `glm_universal.reasoning.derive_rule` |
| the radix-2 FFT of size 64 has 192 butterflies in 6 stages of 32 (typed planner) | `derived` | the butterfly count is (N/2)*log2(N) = 32*6 = 192 for size 64, and a fresh interpreter re-derives 192 from the declared size alone (record fft-64-butterflies) | `glm_universal.reasoning.derive_rule` |
| the W3 capacitor at capacitance 4 and voltage 1/2 has energy 1/2 J (wheel derivability) | `derived` | the W3 electrostatics wheel derives energy = 1/2 * capacitance * voltage^2, and at capacitance 4 and voltage 1/2 the exact evaluation is 1/2 J; a fresh interpreter re-derives 1/2 from the declared numbers alone (record wheel-capacitor-energy-capacitance-4-voltage-half) | `glm_universal.reasoning.derive_rule` |
| the first 24 cells of Rule 30's centre column have 13 black cells, share 13/24 (hypothesis engine) | `derived` | the Rule 30 centre computation from one black cell gives 13 black cells in 24, and a fresh interpreter re-derives the exact share 13/24 by simulating the declared rule alone (record rule30-centre-24-share-13-24) | `glm_universal.reasoning.derive_rule` |
| the stepwise chain at pressure 4, area 3 and velocity 7 gives power 84 W (W6 then W5; stepwise chain planner) | `derived` | W6 gives force = pressure * area = 12 and W5 gives power = force * velocity = 84; a fresh interpreter re-derives 84 from the three declared numbers alone (record stepwise-power-pressure-4-area-3-velocity-7) | `glm_universal.reasoning.derive_rule` |
| the radix-2 FFT of size 128 has 448 butterflies in 7 stages of 64 (typed planner) | `derived` | the butterfly count is (N/2)*log2(N) = 64*7 = 448 for size 128, and a fresh interpreter re-derives 448 from the declared size alone (record fft-128-butterflies) | `glm_universal.reasoning.derive_rule` |
| the W3 capacitor at capacitance 6 and voltage 2/3 has energy 4/3 J (wheel derivability) | `derived` | the W3 electrostatics wheel derives energy = 1/2 * capacitance * voltage^2, and at capacitance 6 and voltage 2/3 the exact evaluation is 4/3 J; a fresh interpreter re-derives 4/3 from the declared numbers alone (record wheel-capacitor-energy-capacitance-6-voltage-two-thirds) | `glm_universal.reasoning.derive_rule` |
| the first 30 cells of Rule 30's centre column have 17 black cells, share 17/30 (hypothesis engine) | `derived` | the Rule 30 centre computation from one black cell gives 17 black cells in 30, and a fresh interpreter re-derives the exact share 17/30 by simulating the declared rule alone (record rule30-centre-30-share-17-30) | `glm_universal.reasoning.derive_rule` |
| the stepwise chain at pressure 9, area 4 and velocity 3 gives power 108 W (W6 then W5; stepwise chain planner) | `derived` | W6 gives force = pressure * area = 36 and W5 gives power = force * velocity = 108; a fresh interpreter re-derives 108 from the three declared numbers alone (record stepwise-power-pressure-9-area-4-velocity-3) | `glm_universal.reasoning.derive_rule` |
| the radix-2 FFT of size 256 has 1024 butterflies in 8 stages of 128 (typed planner) | `derived` | the butterfly count is (N/2)*log2(N) = 128*8 = 1024 for size 256, and a fresh interpreter re-derives 1024 from the declared size alone (record fft-256-butterflies) | `glm_universal.reasoning.derive_rule` |
| the W3 capacitor at capacitance 8 and voltage 3/4 has energy 9/4 J (wheel derivability) | `derived` | the W3 electrostatics wheel derives energy = 1/2 * capacitance * voltage^2, and at capacitance 8 and voltage 3/4 the exact evaluation is 9/4 J; a fresh interpreter re-derives 9/4 from the declared numbers alone (record wheel-capacitor-energy-capacitance-8-voltage-three-quarters) | `glm_universal.reasoning.derive_rule` |
| the first 40 cells of Rule 30's centre column have 23 black cells, share 23/40 (hypothesis engine) | `derived` | the Rule 30 centre computation from one black cell gives 23 black cells in 40, and a fresh interpreter re-derives the exact share 23/40 by simulating the declared rule alone (record rule30-centre-40-share-23-40) | `glm_universal.reasoning.derive_rule` |
| the stepwise chain at pressure 7, area 2 and velocity 6 gives power 84 W (W6 then W5; stepwise chain planner) | `derived` | W6 gives force = pressure * area = 14 and W5 gives power = force * velocity = 84; a fresh interpreter re-derives 84 from the three declared numbers alone (record stepwise-power-pressure-7-area-2-velocity-6) | `glm_universal.reasoning.derive_rule` |
| the radix-2 FFT of size 512 has 2304 butterflies in 9 stages of 256 (typed planner) | `derived` | the butterfly count is (N/2)*log2(N) = 256*9 = 2304 for size 512, and a fresh interpreter re-derives 2304 from the declared size alone (record fft-512-butterflies) | `glm_universal.reasoning.derive_rule` |
| the W3 capacitor at capacitance 9 and voltage 2/3 has energy 2 J (wheel derivability) | `derived` | the W3 electrostatics wheel derives energy = 1/2 * capacitance * voltage^2, and at capacitance 9 and voltage 2/3 the exact evaluation is 2 J; a fresh interpreter re-derives 2 from the declared numbers alone (record wheel-capacitor-energy-capacitance-9-voltage-two-thirds) | `glm_universal.reasoning.derive_rule` |
| the first 28 cells of Rule 30's centre column have 15 black cells, share 15/28 (hypothesis engine) | `derived` | the Rule 30 centre computation from one black cell gives 15 black cells in 28, and a fresh interpreter re-derives the exact share 15/28 by simulating the declared rule alone (record rule30-centre-28-share-15-28) | `glm_universal.reasoning.derive_rule` |
| the stepwise chain at pressure 9, area 4 and velocity 3 gives power 108 W (W6 then W5; stepwise chain planner) | `derived` | W6 gives force = pressure * area = 36 and W5 gives power = force * velocity = 108; a fresh interpreter re-derives 108 from the three declared numbers alone (record stepwise-power-pressure-9-area-4-velocity-3) | `glm_universal.reasoning.derive_rule` |
| the radix-2 FFT of size 1024 has 5120 butterflies in 10 stages of 512 (typed planner) | `derived` | the butterfly count is (N/2)*log2(N) = 512*10 = 5120 for size 1024, and a fresh interpreter re-derives 5120 from the declared size alone (record fft-1024-butterflies) | `glm_universal.reasoning.derive_rule` |
| the W3 capacitor at capacitance 10 and voltage 1/5 has energy 1/5 J (wheel derivability) | `derived` | the W3 electrostatics wheel derives energy = 1/2 * capacitance * voltage^2, and at capacitance 10 and voltage 1/5 the exact evaluation is 1/5 J; a fresh interpreter re-derives 1/5 from the declared numbers alone (record wheel-capacitor-energy-capacitance-10-voltage-one-fifth) | `glm_universal.reasoning.derive_rule` |
| the first 44 cells of Rule 30's centre column have 25 black cells, share 25/44 (hypothesis engine) | `derived` | the Rule 30 centre computation from one black cell gives 25 black cells in 44, and a fresh interpreter re-derives the exact share 25/44 by simulating the declared rule alone (record rule30-centre-44-share-25-44) | `glm_universal.reasoning.derive_rule` |
| the stepwise chain at pressure 8, area 5 and velocity 2 gives power 80 W (W6 then W5; stepwise chain planner) | `derived` | W6 gives force = pressure * area = 40 and W5 gives power = force * velocity = 80; a fresh interpreter re-derives 80 from the three declared numbers alone (record stepwise-power-pressure-8-area-5-velocity-2) | `glm_universal.reasoning.derive_rule` |
| the radix-2 FFT of size 2048 has 11264 butterflies in 11 stages of 1024 (typed planner) | `derived` | the butterfly count is (N/2)*log2(N) = 1024*11 = 11264 for size 2048, and a fresh interpreter re-derives 11264 from the declared size alone (record fft-2048-butterflies) | `glm_universal.reasoning.derive_rule` |
| the W3 capacitor at capacitance 12 and voltage 1/4 has energy 3/8 J (wheel derivability) | `derived` | the W3 electrostatics wheel derives energy = 1/2 * capacitance * voltage^2, and at capacitance 12 and voltage 1/4 the exact evaluation is 3/8 J; a fresh interpreter re-derives 3/8 from the declared numbers alone (record wheel-capacitor-energy-capacitance-12-voltage-one-quarter) | `glm_universal.reasoning.derive_rule` |
| the first 48 cells of Rule 30's centre column have 26 black cells, share 13/24 (hypothesis engine) | `derived` | the Rule 30 centre computation from one black cell gives 26 black cells in 48, and a fresh interpreter re-derives the exact share 13/24 (= 26/48 reduced) by simulating the declared rule alone (record rule30-centre-48-share-13-24) | `glm_universal.reasoning.derive_rule` |
| the stepwise chain at pressure 5, area 6 and velocity 4 gives power 120 W (W6 then W5; stepwise chain planner) | `derived` | W6 gives force = pressure * area = 30 and W5 gives power = force * velocity = 120; a fresh interpreter re-derives 120 from the three declared numbers alone (record stepwise-power-pressure-5-area-6-velocity-4) | `glm_universal.reasoning.derive_rule` |
| the radix-2 FFT of size 4096 has 24576 butterflies in 12 stages of 2048 (typed planner) | `derived` | the butterfly count is (N/2)*log2(N) = 2048*12 = 24576 for size 4096, and a fresh interpreter re-derives 24576 from the declared size alone (record fft-4096-butterflies) | `glm_universal.reasoning.derive_rule` |
| the W3 capacitor at capacitance 14 and voltage 1/2 has energy 7/4 J (wheel derivability) | `derived` | the W3 electrostatics wheel derives energy = 1/2 * capacitance * voltage^2, and at capacitance 14 and voltage 1/2 the exact evaluation is 7/4 J; a fresh interpreter re-derives 7/4 from the declared numbers alone (record wheel-capacitor-energy-capacitance-14-voltage-one-half) | `glm_universal.reasoning.derive_rule` |
| the first 52 cells of Rule 30's centre column have 28 black cells, share 7/13 (hypothesis engine) | `derived` | the Rule 30 centre computation from one black cell gives 28 black cells in 52, and a fresh interpreter re-derives the exact share 7/13 (= 28/52 reduced) by simulating the declared rule alone (record rule30-centre-52-share-7-13) | `glm_universal.reasoning.derive_rule` |

Of the measured results of this round, 3 are `addressed`, 95 are `derived`, 1 are `table`.  what is demonstrated here is coverage and mechanism, not reasoning: the probe measures how much open natural language the system takes at all, the ledger says which of table lookup, geometric addressing and derivation each measured result actually is, and the blockers name what stands between the two.
<!-- end generated -->

The distinction is mechanical, not rhetorical. *Table* means a name was matched
against an index. *Addressed* means the query was **not** the stored key — it
was the key plus a declared offset — and the lattice cell is what recovered the
answer; the geometry is doing work, but the answer is still something a
register holds. *Derived* means no register holds the answer to the question
asked: the system computed it.

Read that way, most of what this project measures is in the middle class. That
is a real capability and a narrow one, and it is the honest description of what
the escalation rounds have bought.

## 2. The pre-registered language probe

**Declared before the run**, in `glm_universal.reasoning.blockers`: twenty
questions, four from each of five domains; each asked in a canonical phrasing
and again in a declared paraphrase; an asking scores *correct* when the session
answers and the declared fragment appears in the answer or in the solution's
checkable `expected` mapping, *wrong* when it answers and the fragment does
not, and *refused* when it does not answer; the probe passes if at least 10 of
the 20 canonical askings are correct with at most 1 wrong.

<!-- generated: blockers-probe -->
| domain | question | a right answer contains | canonical | paraphrased | query kind |
|---|---|---|---|---|---|
| natural language | *what does velocity mean?* | `velocity` | `refused` | `correct` | `unknown` |
| natural language | *what is velocity the derivative of?* | `position` | `refused` | `refused` | `describe` |
| natural language | *is energy more abstract than water?* | `energy` | `refused` | `refused` | `unknown` |
| natural language | *why is the sky blue?* | `rayleigh` | `refused` | `refused` | `unknown` |
| mathematics | *what is 2 + 2?* | `4` | `correct` | `refused` | `describe` |
| mathematics | *is 91 prime?* | `no` | `refused` | `refused` | `unknown` |
| mathematics | *what is the greatest common divisor of 12 and 18?* | `6` | `refused` | `refused` | `describe` |
| mathematics | *what is the prime limit of the interval 3/2?* | `3` | `refused` | `refused` | `describe` |
| physics | *describe speed_of_light* | `speed_of_light` | `correct` | `correct` | `describe` |
| physics | *what are the dimensions of force?* | `M` | `refused` | `refused` | `unknown` |
| physics | *is force equal to mass times acceleration dimensionally?* | `true` | `refused` | `refused` | `compare` |
| physics | *convert 3 metres to feet* | `9.84` | `refused` | `refused` | `unknown` |
| chemistry | *describe C* | `carbon` | `wrong` | `refused` | `describe` |
| chemistry | *what is the atomic weight of carbon?* | `12.011` | `refused` | `refused` | `describe` |
| chemistry | *which block of the periodic table is chlorine in?* | `halogen` | `refused` | `refused` | `unknown` |
| chemistry | *what is the molar mass of water?* | `18` | `refused` | `refused` | `describe` |
| program text | *which file is GLM.NormFamily.family_tower in?* | `NormFamily.lean` | `refused` | `refused` | `unknown` |
| program text | *which module defines the function rung_audit?* | `norm_escalation` | `refused` | `refused` | `unknown` |
| program text | *what does glm_universal.substrate.norm_family.completeness return?* | `complete` | `refused` | `refused` | `unknown` |
| program text | *how many rungs does the norm family have?* | `25` | `refused` | `refused` | `unknown` |
| derivation laws | *construct prefix code with lengths 1, 2, 3, 3* | `Kraft sum` | `refused` | `refused` | `unknown` |
| derivation laws | *decide unique decodability: 0, 10, 110, 111* | `uniquely decodable` | `refused` | `refused` | `unknown` |
| derivation laws | *derive maximum entropy density on [1, 5]* | `f*(x) = 1/(` | `refused` | `refused` | `derive` |
| derivation laws | *solve eigenvalue problem for y(x): d2(y)/dx2 + lambda*y = 0; y(0) = 0; y(L) = 0* | `lambda_n = (n*pi/L)^2` | `refused` | `refused` | `error` |
| derivation laws | *derive transmission coefficient for V(x) = V0*step(x), E > V0* | `T = 4*k1*k2/` | `refused` | `refused` | `derive` |
| derivation laws | *derive decimation-in-frequency fft for N = 8* | `3 stages of 4 butterflies` | `refused` | `refused` | `derive` |
| derivation laws | *derive rate posterior for k = 3 errors in n = 20 bits* | `Beta(k + 1, n - k + 1)` | `refused` | `refused` | `derive` |
| school operations | *simplify the expression: 2(3x - 4) + 5x* | `11x - 8` | `refused` | `refused` | `unknown` |
| school operations | *find the roots of x^2 - 5x + 6 = 0* | `x = 2` | `refused` | `refused` | `verify` |
| school operations | *find the derivative of f(x) = 4x^3 - 2x^2 + 7x - 9* | `12x^2 - 4x + 7` | `refused` | `refused` | `verify` |
| school operations | *evaluate the definite integral: the integral from 0 to 2 of (3x^2 + 2x) dx* | `= 12` | `refused` | `refused` | `unknown` |
| school operations | *what is the value of the limit as x goes to 0 of sin(5x)/x* | `5` | `refused` | `refused` | `describe` |
| school operations | *a projectile is launched from level ground at an angle of 30 degrees with an initial speed of 20 m/s. Ignoring air resistance and using g = 10 m/s^2, what is the maximum height reached?* | `5` | `refused` | `refused` | `verify` |
| school operations | *a photon has a wavelength of 400 nm. Using Planck's constant h = 6.63e-34 J s and c = 3e8 m/s, what is its approximate energy?* | `4.97` | `refused` | `refused` | `error` |

**Declared before the run:** the probe passes if at least 17 of 34 canonical askings are correct with at most 1 wrong.

**What happened:** 2 correct, 1 wrong, 31 refused — **passed = `False`**.  In paraphrase: 2 correct, 0 wrong, 32 refused, with 31 of 34 questions scoring the same both ways.  17 of the canonical askings were not recognised as any query kind at all.

a refusal costs the probe a point and is not a failure of the refusal contract; a wrong answer is both. The probe measures coverage of natural language, and the pass mark was declared before the run.
<!-- end generated -->

The probe scores <!--figure:probe-correct-->2<!--/figure--> correct,
<!--figure:probe-wrong-->1<!--/figure--> wrong and
<!--figure:probe-refused-->31<!--/figure--> refused of
<!--figure:probe-questions-->34<!--/figure-->; the lexicon holds
<!--figure:probe-lexicon-held-->62<!--/figure--> of the
<!--figure:probe-lexicon-words-->127<!--/figure--> words it uses, and
this round's measured results include 7 that
derive an answer rather than look one up (the live ledger's derived count is
<!--figure:probe-derived-->95<!--/figure-->).

**What that shows, carefully.** The probe fails its declared mark, and it fails
it in a particular way: almost every miss is a *refusal*, and most refusals are
the query not being recognised as any kind of query at all. That is a coverage
failure, not a safety failure — the system does not invent answers it does not
have — and the one wrong answer is instructive: asked to describe the element
`C`, it answers with the carrier's geometry rather than with anything a person
asking about carbon wanted. The answer is true and it is not responsive, which
is a third failure mode the scoring rule deliberately counts as wrong.

**Widened on 15 December 2026 (Phase 286).** Before the widened probe was run,
`reasoning.blockers.PROBE` gained six questions in the domain `derivation
laws`, one for each law the typed planner gained on 14 December 2026: prefix
code, unique decodability, maximum entropy, the eigenvalue problem,
transmission and the FFT. Each carries a declared paraphrase that is a second
instance of the same law, because the law's reader takes its own instruction
form. The pass mark was declared again before the widened run: at least 13 of
the 26 canonical askings correct, with at most 1 wrong. The cached grammar-alone
run reads 2 correct, 1 wrong and 23 refused of 26 (passed `False`); on the
question path the router answers 25 correct, 0 wrong and 1 refused of 26, all 26
paraphrases keep the verdict, and the declared mark passes. The six new
questions are read by the frames surface and answered by the six planner laws;
the first twenty still go through the typed planner and the grammar as before.
The generated blocks on this page were not refreshed: `corpus --refresh` is held
by the owner (AGENTS.md §0).

**Widened again on 15 December 2026 (Phase 296).** Before the widened probe
was run, `reasoning.blockers.PROBE` gained seven questions in the domain
`school operations`, one for each school form added that day: collecting like
terms, rational quadratic roots, a derivative, a definite integral, a sine
limit, a projectile's exact height and a photon's rounded energy.  Each carries
a declared paraphrase that asks a second case with the same right fragment, so
a form that only repeats a memorised answer would fail.  The pass mark was
declared again before the widened run: at least **17 of 34** canonical askings
correct, with at most 1 wrong.  The cached grammar-alone run reads **2 correct,
1 wrong and 31 refused of 34** (paraphrase stability 31 of 34, passed `False`);
the question path reads **33 correct, 0 wrong and 1 refused of 34**, with all 34
paraphrases keeping the verdict and the declared mark passing.  By reader the
typed planner answers 26 (19 earlier questions plus the seven school ones),
the frames answer 7 and the grammar gives the one refusal; by surface the
planner holds 27 of 34 (26 answers and the refusal) and frames 7 of 34; the seven
school answers are plans of the `school` frame with faculty `derive`, taking
the planned answers from 19 to 26 and the `derive`/`table` split from 7/12 to
14/12.  The generated probe table below and the other documents' inline
figures were not refreshed by `corpus --write`, which is held by the owner;
the cached measurement is current in `reasoning/_data/blockers.json`.

**The experiment blocker 1 declares has now been run**, and it changes how
this section should be read. Hand-written into the system's own query grammar,
six of the twenty questions are answered rather than two; ten more are held by
a register row or a shipped function that no query kind returns; four are held
nowhere. So the seventeen refusals are three different failures, and the
parser — the instrument this blocker names — is worth four of them.
[`PROBE_ORACLE_STUDY.md`](PROBE_ORACLE_STUDY.md) is the measurement, its
declared translations and its two scoring rules.

Paraphrase matters more than it should. One question scores differently in its
two phrasings, which for a system with a fixed query grammar is expected, and
is the measurement behind blocker 4.

## 3. The blockers

<!-- generated: blockers-table -->
| blocker | what it means | the measurement that demonstrates it | the smallest experiment that would remove it |
|---|---|---|---|
| **there is no parser from open natural language to a query** | the session recognises a fixed grammar of query kinds; a question outside it is not misunderstood, it is not understood at all | `probe.canonical.refused` = 31 and `probe.unrecognised` = 17 | take the twenty probe questions and hand-write the query each one should become; measure how many of the twenty the existing solvers then answer. That separates 'cannot parse' from 'cannot answer' without building a parser -- run in reasoning/probe_oracle.py, which finds the parser worth 4 of the 20 and a surface onto what the registers already hold worth 10 |
| **the lexicon is small and closed** | words the lexicon does not hold cannot be grounded, and most words of an ordinary question are not in it | `lexicon.coverage` = 62/127 | add the missing content words of the probe to the lexicon with their primitives, and re-run the probe; if the score does not move, the blocker is the parser and not the vocabulary |
| **answers are fields, not compositions** | the registers hold values; the system has one measured operation that composes two of them into a third, and it composes exponents only | `faculty.derived_count` = 95 | extend the equation operation from checking a claim to solving one -- given two operands and the claim, emit the third exponent vector -- and measure exactness against the register |
| **surface form decides whether a question is answered** | the same question in two phrasings is not the same query to the system | `probe.stable` = 31 | paraphrase each probe question three ways rather than one and report the spread; a faculty that is stable under paraphrase would show equal scores |
| **program text is a register the system does not have** | the Lean development is addressed; this package's own Python is not addressed by anything, and nothing reads a script as a carrier | `python.nearest_shares_module` = 60 | the experiment in python_addressing is that smallest experiment, run here: address 240 functions by 24 syntax counts and measure nearest-neighbour module agreement against a digest control and chance |
| **the refusal contract buys safety at the cost of coverage** | the ladder refuses rather than answering wrongly, and the price is the refused queries; nothing in the system reduces that price except a better reading | `escalation.refused` = 101 | measure whether a second, independent reading -- the lexical address book -- answers any of the queries the ladder refuses, which would show refusals are a single-channel limit rather than an information limit |
<!-- end generated -->

## 4. The program-text experiment, run rather than proposed

Blocker 5 says program text is a register the system does not have. The
smallest experiment that would show whether the substrate reaches it at all is
small enough to run here, so it was: address this package's own Python
functions by 24 counts of syntax — arguments, branches, calls, comprehensions,
depth, and nothing else — quantise each to the nearest point of rung `A`, and
ask how often a function's nearest neighbour comes from the same module.

<!-- generated: blockers-python -->
| reading | nearest neighbour shares a module | of | rate |
|---|---|---|---|
| 24 syntax counts, quantised to the nearest point of rung `A` | 60 | 240 | 25.0 % |
| a digest of the function's own name, quantised the same way | 11 | 240 | 4.6 % |
| chance — two functions drawn at random | — | 240 | 6.5 % |

240 functions over 19 modules, addressed by 24 counts of syntax and nothing else — no name, no module, no path.  the vector holds syntax counts only -- no name, no module, no path -- so a rate above chance is the geometry carrying something about the code.

Beside it, the vocabulary measurement: of the 127 content words the probe uses, the lexicon holds 62 and does not hold 65 — a coverage of 48.8 % against a lexicon of 149 words.
<!-- end generated -->

The reading beats both controls. That is not "the system understands Python":
the vector holds no semantics, the experiment answers one question about
locality, and nothing in the running system consults it. What it does show is
that the blocker is an absence of machinery rather than an absence of signal —
the geometry has something to grip on, and building the register is the
follow-up rather than a gamble.

## 4a. The vocabulary experiment, run rather than proposed

Blocker 2 named its own smallest experiment: *add the missing content words of
the probe to the lexicon with their primitives, and re-run the probe; if the
score does not move, the blocker is the parser and not the vocabulary.* That
experiment has now been run. Fifty-four concepts were written into
`glm_universal.data_objects.semantic_lexicon` — the probe's chemistry,
mathematical, program-text and verb vocabulary — each with all ten semantic
primitives and up to four relations, and beside them a declared morphology:
a finite, hand-written table of surface forms (`defines` → `define`,
`metres` → `metre`, `rungs` → `rung`), with no stemming rule and no guessing.

The prediction and the rule for reading the outcome were both recorded in
`glm_universal.reasoning.blockers.VOCABULARY_EXPERIMENT` before the words were
written.

<!-- generated: blockers-vocabulary -->
| measurement | before the words were added | after | change |
|---|---|---|---|
| content words of the probe the register holds | 10 of 69 | 62 of 127 | 48.8 % |
| the same, after the declared surface forms | 10 of 69 | 74 of 127 | 58.3 % |
| concepts in the register | 95 | 149 | +54 |
| the probe, canonical askings: correct | 2 | 2 | — |
| the probe, canonical askings: wrong | 1 | 1 | — |
| the probe, canonical askings: refused | 17 | 31 | — |

**Declared before the words were written:** the probe's canonical score does not move by more than one asking: the refusals are the session failing to recognise a query kind, not the lexicon failing to hold a word.

**How the outcome is read, also declared first:** coverage must rise by at least half of the words that were missing for the experiment to have been carried out at all; if it does and the canonical score moves by at most one asking, the vocabulary is not the binding constraint and blocker `parse` is.

**What happened:** 54 concepts and 93 declared surface forms were added; the strict coverage of the probe's content words rose from 10 of 69 to 62 of 127, and every remaining word is an inflection the declared forms resolve. The probe's canonical score moved by 0 askings — **prediction held = `True`**.

the vocabulary is not the binding constraint: the register now holds the probe's words and the probe scores the same.
<!-- end generated -->

**What that shows.** The register now holds the probe's vocabulary — 57 of the
69 content words the probe uses outright, and the remaining twelve through the
declared surface forms — and widening it moved the probe's score by nothing:
the probe scores exactly what it scored without it. The vocabulary was not what
the probe was measuring: blocker 1, the absence of a parser from open natural
language to a query, is the binding one, and blocker 2 is settled — as a
negative result about itself. The words are worth keeping anyway, because the
register they are in is the one a parser would have to read, but nothing in
this round's score is bought by them, and the study says so rather than
reporting the coverage rise as progress.

## 5. What this does and does not claim

It claims exactly the faculty measured, under the perturbation declared:

* **Not claimed:** general reasoning, understanding, or competence in any of
  the five domains. The probe is the measurement of how much open natural
  language the system takes at all, and it is 2 of 20.
* **Not claimed:** that the escalation results elsewhere in this round are
  reasoning. They are geometric addressing of perturbed carriers, which is the
  middle class of §1, and one operation — dimensional equation checking — that
  reaches the third.
* **Claimed:** that each blocker above is demonstrated by the measurement
  beside it, on the sample and the perturbation declared, and that the
  experiments named would settle the corresponding question.

## 6. How to re-run this

```bash
PYTHONPATH=src python3 -m glm_universal.tools blockers           # the stored measurement
PYTHONPATH=src python3 -m glm_universal.tools blockers --write   # re-take it (about a minute)
PYTHONPATH=src python3 -m pytest src/glm_universal/tests/test_blockers.py -q
```
