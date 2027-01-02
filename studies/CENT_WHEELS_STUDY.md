# The cent compiler's wheels — which of the supplied wheels are sound, and do the sound ones let the GLM answer derivability questions in new domains, with nothing wrong?

## Tier 0 — the coarse read

**Question.** Of the formula wheels supplied with `cent_compiler_v12`, which are sound — every axiom dimensionally balanced on its own table, every case's stated derivability equal to exact span membership, every negative control refused — and do the sound ones, absorbed, let the GLM's exact engine answer derivability questions in the new domains that it refuses without them, with no answer wrong?

**Verdict.** Yes, with one pre-registered mark not met. After rule R, 24 of the 25 new wheels are sound and pass the absorption rule (W35 loses both axioms and does not), and with them the GLM's exact engine licenses 63 of the 64 law questions of the pre-registered battery and 0 of its 51 not-a-law questions, where the fifteen wheels alone license 1 law; every negative control is refused and every verdict on the 24 has a Lean proof written, whose build is the owner's to confirm; until it is, the 24 wheels are in the package provisionally, and say so. Mark E2 is not met: besides its two additions, the supplied W4 omits the repository's case W4-M1.

**Deciding figure.** 63 of 64 laws licensed and 0 of 51 not-a-laws licensed with the cent wheels (bars: at least 56, at most 0), against 1 of 64 laws with the fifteen wheels alone (bar: at most 4); 33 of 33 supplied negative controls refused; 5 supplied axioms failing at SI7, 0 absorbed.

**Recomputed by.** `glm_universal.wheels.cent_wheels_study.cent_wheels_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 31 October 2026 by `python3 -m glm_universal.intake scaffold cent_compiler_v12 --study CENT_WHEELS_STUDY` (directive D22) and written the same day. §§0–7 were written on 31 October 2026 before any module of the round existed and before any question of §4 was put to an engine; §8 is what came out.  Last altered 31 October 2026: the wheels installed provisionally by the owner's decision, awaiting the owner's Lean build (§7, §8.2); the verdict says so. Last altered 17 November 2026: the family grew to 24 of the 25 supplied new wheels (W26, W27 and W36–W42 absorbed; W35 still not), and the counts above are the 24-wheel ones: 101 supplied axioms, 33 supplied controls, 22 absorbed controls, 5 supplied SI7 failures, 220 Lean theorems.*

## 0. What this document is

A **pre-registration** for the intake of the wheels of one supplied item,
[`source_material/ToDo/cent_compiler_v12`](../source_material/ToDo/cent_compiler_v12)
(record `cent_compiler_v12` in
[`source_material/INTAKE.yaml`](../source_material/INTAKE.yaml)), followed by
its measurement in §8 (taken 31 October 2026). The item is a full study: a cross-domain physical
compiler (pound → cent → delta) with 31 JSON formula wheels (72 axioms, 119
cases), 22 application proposals, SPICE netlists, a framework and a validation
report. This round takes only the **wheels**; §1 says what is left.

The order of work, so the reader can weigh it:

1. *Read first.* The triage record (its wheel survey: seven axioms failing the
   dimension check, W22-03 disputed, 18 cases the GLM's engine could not parse
   because of fractional powers), the item's `README.md`, the 31 wheel files
   listed by hand (axioms, cases, flags and dimension tables), and the
   repository's conventions: `engineering/wheels.py` (relation vectors,
   exact span membership, the explicit-angle reference registry) and
   `DOMAIN_WHEELS_STUDY.md` §7.2 (the angle). The item's own tests were run on
   scratch copies, as at triage. Reading the tables by hand flagged more than
   the record lists: the root in W29's spin diffusion length, the missing
   permeability in W25's Alfvén speed, the table entry of W21's stress
   intensity factor (three axioms the record's engine could not parse), the
   literal `314159265` standing for π in W21, the two W33 axioms that together
   force the Nusselt number to 1, and two axioms that equate two different
   names (W24, W28). That is why marks S3 and S5 exist and why rule R (§3) is
   written as it is: the reader should know the rule was written by someone who
   had seen what it would correct. No code of the round had run, and no
   question of §4 had been put to an engine.
2. *Then this document*, with the marks, rule R, the absorption rule and the
   battery of §4 — the battery as data in
   `glm_universal/wheels/cent_wheels_study.py` (`MEASURE_BATTERY`, with the
   bars `BAR_WRONG_MAX`, `BAR_LAWS_LICENSED_MIN`, `BAR_BASELINE_LAWS_MAX`),
   written before the engine or the absorbed wheels existed.
3. *Then the code*: the rational-power engine and the absorbed wheels
   (`glm_universal/wheels/cent_wheels.py`), the Lean file
   (`Wheels/CentWheels.lean`), the tests (`tests/test_cent_wheels.py`) and the
   measurement functions below the battery.
4. *Then the measurement* of §8.

## 1. What the item offers, and what is taken from it

The item offers `cent_compiler` v2.0: it decomposes an abstract operation £
into atomic steps ¢, enumerates physical implementations ∆, escalates them
through five fidelity layers and emits a SPICE netlist; its data substrate is
31 JSON wheels (`wheels/W1.json` … `W35.json`, no W26, W27, W30, W31):

* **W1–W10**, the ten engineering wheels — W1–W3, W5, W7–W10 as in
  `engineering/wheels.py`; W4 adds the axiom
  `energy = 1/2 * moment_of_inertia * angular_velocity^2` and the case W4-04;
  W6 adds the axiom `power = pressure * volume_flow_rate` (which makes W6-03
  derivable);
* **W11–W15**, the five domain wheels of `DOMAIN_WHEELS_STUDY.md`, with the
  axioms of `src/glm_universal/wheels/w11.py`–`w15.py` and 14 cases (the
  package's wheels have none);
* **W16–W35**, sixteen wheels in domains no existing wheel covers: induction,
  gravitation, the ideal gas, EM waves, elasticity, fracture, kinetics,
  electrochemistry, semiconductors, plasma, Josephson junctions, spintronics,
  capillarity, heat transfer, haemodynamics, electrophysiology (34 axioms,
  64 cases).

**Taken in this round** (subject to the marks): the sound wheels among
W16–W35, with the axioms rule R corrects and without the axioms it drops,
as a third wheel family in `src/glm_universal/wheels/` beside the fifteen
monomial-law wheels and the provision wheels; the W4 and W6 additions and the
14 W11–W15 cases, as data with their Lean evidence, **without** changing the
W4 and W6 of `engineering/wheels.py` or the cases of `wheels/w11.py`–`w15.py`
(the registry of the fifteen wheels is untouched; attaching them is a
separate decision, listed in §8).

**Left open** (not evaluated in this round): the compiler itself (`cent`,
`cent_compiler/*.py`: grammar, pattern matcher, substrate library, cost
function, isomorphism gate, hypothesis bridge, simulators, delta-sigma), the
SPICE emission and the 22 `.cir` files, the 22 application proposals, the
expansion notes, `CENT_FRAMEWORK.md` and `VALIDATION_REPORT.md`.

## 2. The objects

**A relation vector**, as `engineering/wheels.py` writes it: an equation
`cL * Π l = cR * Π r` is the exponent of every quantity (left minus right) and
the prime exponents of `cL / cR`. Exponents are **rational**: a fractional
power `(…)^(1/2)` multiplies every exponent inside it, the coefficient's prime
exponents included, so `(2 * x)^(1/2)` has exponent 1/2 on the prime 2. The
integer engine of `engineering/wheels.py` refuses such powers (“a power must
be an integer literal”); the engine of this round reads them and is otherwise
the same (mark E1).

**Derivability**: a formula follows from a wheel when its relation vector lies
in the rational span of the wheel's axiom vectors (`ConnectedMachine.Derivable`
in Lean), decided by exact row reduction over `Fraction`; a *certificate* is
the rational combination, and a refusal is certified by a *separating
functional* — a rational vector orthogonal to every axiom and not to the
formula (`ConnectedMachine.not_derivable_of_functional`).

**A dimension verdict**: each wheel carries its own table, an exponent vector
over the eight axes L, M, T, I, H, N, J, A for each quantity. An equation's
residual is the table's image of its relation vector (prime coordinates map to
0): the two sides have equal exponent vectors exactly when the residual is 0.
Exponents are rational here too.

**The angle convention** — the repository's, fixed before anything is measured:
**SI7 decides, the angle axis is recorded.** An axiom is dimensionally sound
when its residual vanishes on the first seven axes (L M T I H N J, angle
dimensionless), as D4 of `DOMAIN_WHEELS_STUDY.md` is declared at SI7 and as
`expected_dimensional` of `engineering/wheels.py` is the SI verdict; the
residual on A (the explicit-angle policy, `expected_dimensional_explicit`) is
computed and stated, never hidden. The cent tables use the explicit-angle
registry of `engineering.wheels.REFERENCE_DIMENSIONS` (angular velocity
`T^-1 A`, torque `L^2 M T^-2 A^-1`, moment of inertia `L^2 M A^-2`; spring
constant and reactance without A), so `spring_constant = mass *
angular_frequency^2`, `reactance = inductance * angular_frequency` and
`inductance * capacitance * angular_frequency^2 = 1` balance at SI7 and carry
an A residual — the radian's usual status, as §7.2 of the domain-wheels study
records it.

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| I1 | the item's named tests | `cent test` and the item's `show_work.py` pass in place, on scratch copies (`intake advance cent_compiler_v12 tested`); the one failure of the item's `cent_compiler_v12/tests/test_all.py` (14 of 15 at triage) is explained |
| D1 | a dimension verdict for every axiom | all 101 supplied axioms get an SI7 verdict and an A residual from their own wheel's table, fractional powers included: 0 unknown |
| D2 | the tables against the repository registry | every quantity of a cent table that `engineering.wheels.REFERENCE_DIMENSIONS` also holds has the same eight exponents there; every disagreement listed |
| E1 | the exact engine | on every axiom and case of the 31 wheels that the integer engine of `engineering/wheels.py` can read, the rational-power engine gives the same relation vector and, case by case in its wheel, the same derivability verdict: 0 disagreements |
| E2 | what is new in W1–W15 | W1–W3, W5, W7–W10 identical to `engineering/wheels.py` (axioms, cases, flags); W4 and W6 differ exactly by the two additions of §1; W11–W15 axioms identical to `wheels/w11.py`–`w15.py` |
| S1 | the supplied flags | every supplied case's `expected_derivable` compared with span membership over its supplied axioms; every disagreement listed and settled in §8 with its reason |
| S2 | the negative controls | every `-N` case of the 31 wheels refused, over the supplied axioms and over the corrected ones |
| S3 | the failing axioms | every axiom that fails at SI7 — the seven of the record and any the record could not read — is corrected under rule R or dropped; afterwards 0 absorbed axiom fails at SI7 |
| S4 | W22-03 | settled: its span verdict over W22's axioms, with a Lean certificate |
| S5 | no hidden numbers | no absorbed wheel's span holds a nonzero relation among its SI7-dimensionless quantities and numbers alone (a hidden `nusselt_number = 1` or `2 = 1`); a wheel whose span does is corrected (by dropping the axiom that creates it) or not absorbed; axioms equating two different names are listed |
| A1 | the angle | every axiom whose only residual is on A is listed, and its SI7 balance and its A residual are stated in Lean |
| L1 | the Lean file | `Wheels/CentWheels.lean` proves, for every absorbed wheel, the W4/W6 additions and the W11–W15 cases: the axioms balance at SI7 (and on A where they do); every case, control and §4 question of the wheel has the verdict §8 reports, by an explicit rational combination or a separating functional; and every supplied axiom that fails at SI7 does, on its supplied table; no `sorry`, no `axiom`, no `native_decide`; imported by `AxiomAuditAll.lean`; `python3 -m glm_universal.lean_check` passes; `tests/test_cent_wheels.py` reads the file and agrees with the Python on every vector, certificate and verdict |
| M1 | wrong answers | with the absorbed cent wheels, at most `BAR_WRONG_MAX` = 0 of the 51 not-a-law questions of §4 licensed |
| M2 | the help | with the absorbed cent wheels, at least `BAR_LAWS_LICENSED_MIN` = 56 of the 64 law questions of §4 licensed |
| M3 | against the baseline | the GLM's fifteen wheels W01–W15 alone license at most `BAR_BASELINE_LAWS_MAX` = 4 of the 64 law questions, so at least 52 are new; their wrong answers are counted too |
| M4 | the naive union (reported, no bar) | the §4 battery read over the pooled axioms of the fifteen wheels and the absorbed cent wheels: laws licensed and wrong answers counted, and each conflation named |
| I4 | no regression | `test_wheels`, `test_integer_wheel`, `test_intake`, `test_combiner`, `test_exactness` and `test_constants` pass as before the round |

**How a question is answered** (M1–M3). The GLM licenses a formula when one of
its wheels derives it — span membership over that wheel's axioms, as
`engineering.wheels.case_table` reads a case in its wheel. *With the cent
wheels* means the fifteen wheels (through the integer engine) and the absorbed
cent wheels (through the rational-power engine); *the baseline* is the fifteen
wheels alone, where a formula the integer engine cannot parse is refused. A
licensed law is *right*; a licensed not-a-law is *wrong*; a refused law is a
*miss*; a refused not-a-law is *right*.

**Rule R** (a failing axiom is corrected only so). A correction is one of:

* **(a)** a standard factor missing from the law the wheel names, its other
  quantities as supplied (the factor and its dimension are the textbook's);
* **(b)** a root or power applied to the wrong group;
* **(c)** a wrong entry in the wheel's own dimension table, the axiom being the
  textbook law;
* **(d)** an integer literal standing for an irrational number dropped, as the
  wheels' convention drops 4π² in W17-03 and notes 2π in W4-M1.

A correction never replaces a supplied quantity by another and never needs a
function that is not a monomial; an axiom that cannot be corrected so is
**dropped** — correcting it would be guessing which law was meant. Every
correction and drop is recorded with the supplied text and the reason. A case
that is a rearrangement of a corrected axiom is corrected the same way, and its
supplied text becomes a question of §4 whose gold answer is *not a law*. A
case whose flag disagrees with span membership over the corrected axioms has
its flag settled by the span, with the reason.

**What the hand reading expects rule R to do** (the measurement confirms or
refutes each line):

| Wheel | Supplied | Defect | Expected decision |
|---|---|---|---|
| W21 | `fracture_toughness = (2 * youngs_modulus * surface_energy / (314159265 * crack_length))^(1/2)` | `314159265` stands for π (it is π × 10^8); the item's own case W21-01 drops it | corrected, (d): `fracture_toughness = (2 * youngs_modulus * surface_energy / crack_length)^(1/2)` |
| W21 | `stress_intensity_factor = dimensionless_factor * stress * crack_length^(1/2)` | the table gives `L^-1 M T^-2`; the law makes it `L^-1/2 M T^-2` (Pa·m^1/2) | table corrected, (c) |
| W22 | `rate_constant = pre_exponential_factor * concentration / rate_constant` | self-referential; Arrhenius `k = A exp(-Ea/RT)` is not a monomial | dropped |
| W25 | `cyclotron_frequency = magnetic_field / mass` | the charge is missing (`ω_c = qB/m`) | corrected, (a): `cyclotron_frequency = charge * magnetic_field / mass`, table gains `charge = T I` |
| W25 | `alfven_velocity = magnetic_field / mass_density^(1/2)` | the permeability is missing (`v_A = B/√(μ0 ρ)`) | corrected, (a): `alfven_velocity = magnetic_field / (permeability * mass_density)^(1/2)`, table gains `permeability = L M T^-2 I^-2` |
| W29 | `spin_diffusion_length = diffusion_coefficient * time^(1/2)` | the root binds τ only (`λ = √(Dτ)`) | corrected, (b): `spin_diffusion_length = (diffusion_coefficient * time)^(1/2)` |
| W32 | `capillary_height = surface_tension * wetting_coefficient / (viscosity * capillary_radius)` | Jurin's law has ρg and no viscosity; Washburn's has a viscosity and a time: which was meant is a guess | dropped |
| W34 | `vascular_resistance = viscosity * length / pipe_radius^4`; `volume_flow_rate = pressure / vascular_resistance` | the table gives resistance `L^-4 M T^+1`; the law makes it `L^-4 M T^-1` | table corrected, (c); 8/π dropped as declared |
| W35 | `membrane_voltage = temperature / valence` | `k_B/e` missing and Nernst has a logarithm | dropped |
| W35 | `ion_flux = diffusion_coefficient * ion_concentration` | a 1/length is missing: a gradient or a membrane thickness — which is a guess | dropped |
| W33 | `heat_transfer_coefficient = thermal_conductivity / characteristic_length` | balances, but with `nusselt_number = heat_transfer_coefficient * characteristic_length / thermal_conductivity` it forces the Nusselt number to 1 (mark S5) | dropped if S5 finds the relation |

So W35, with no axiom left, would not be absorbed, and the cases W25-01,
W25-02, W25-03 and W29-03 would be corrected with their axioms.

**The absorption rule.** A supplied formula wheel (W16–W42) is absorbed when, after rule R,
it has at least one axiom; every axiom balances at SI7 on its (corrected)
table; S2 and S5 hold for it; and every one of its cases has a settled flag
equal to span membership — each proved in Lean (L1).

## 4. The battery, fixed before the wiring

115 derivability questions in the domains of W16–W35, as data in
`glm_universal.wheels.cent_wheels_study.MEASURE_BATTERY`: **64 laws** and **51
not-a-laws**. Each is attributed to the wheel whose domain it is in. The gold
answer comes from the physics, under these declared model conventions: magnitudes
only (the wheels relate positive magnitudes); numeric factors standing for π
dropped (4π² in Kepler's law, π in Griffith's, 8/π in Poiseuille's); W23's
Faraday law at valence 1; W28's flux one flux quantum. *Not a law* means
dimensionally wrong, a wrong coefficient, two quantities confused, or true only
in a special case.

* **Supplied cases (48)**: every case of W16–W35, the four W25/W29 cases rule R
  corrects in their corrected text. Their gold is *law*, except W24-03 (the
  Debye length without the elementary charge), W32-03 (built on the dropped
  W32 axiom), W33-01 and W33-02 (true only at Nusselt number 1) and W35-01 …
  W35-03 (built on the dropped W35 axioms): *not a law*. W22-03 (Fick's first
  law) is a *law* — whether W22 derives it is S4.
* **Negative controls (16)**: the `-N` case of each new wheel; *not a law*.
* **Supplied forms (13)**: the supplied text of every axiom and case rule R is
  expected to correct or drop (W21's π axiom; W22's, W32's, W33's and W35's
  dropped axioms; W25's two axioms and three cases; W29's axiom and case);
  *not a law*.
* **Held-out questions (38)**: written for this study, two or three per wheel
  where the wheel admits them — 23 laws, rearrangements or two-axiom
  consequences of the textbook laws (for example `emf = magnetic_field * area
  / time`, `period^2 = distance / surface_gravity`, `pressure = viscosity *
  length * volume_flow_rate / pipe_radius^4`), and 15 not-a-laws, five of them
  dimensionally consistent: a wrong coefficient (`flux = 2 * magnetic_field *
  area`, `period^2 = 2 * distance / surface_gravity`, `pressure * volume = 2 *
  amount * gas_constant * temperature`, `mass = 2 * charge * molar_mass /
  faraday_constant`), two quantities of one dimension confused
  (`stress = youngs_modulus`, `fracture_toughness = youngs_modulus`), or a
  special case (`nusselt_number = 1`).

The table of all 115, with their gold answers and reasons, is the constant
itself; §8 lists the outcome of every question.

## 5. Lean obligations

`RequestProject/GLM/Wheels/CentWheels.lean` (namespace `GLM.CentWheels`,
importing `RequestProject.GLM.ConnectedMachine` for `Derivable` and
`not_derivable_of_functional`), written in this round from the numbers:

* for each absorbed wheel: its axiom vectors over its own coordinates, its
  dimension table, and that every axiom's residual vanishes at SI7 — and on A
  too where it does — which is the statement that the two sides have equal
  exponent vectors;
* for each case, control and §4 question of the wheel: `Derivable` with an
  explicit rational combination checked coordinate by coordinate, or
  `¬ Derivable` with an explicit functional vanishing on every axiom and not on
  the question;
* the W4 addition balances (on all eight axes) and W4-04 follows from the W4
  axioms; the W6 addition balances, W6-03 follows once it is added, and W6-01,
  W6-02 and W6-N1 keep their verdicts;
* the W11–W15 axioms balance at SI7, the three angle axioms carry the A
  residuals §2 names, and each of the 14 supplied W11–W15 cases follows;
* every supplied axiom that fails at SI7 has a nonzero residual on its supplied
  table.

The build itself is the owner's (`scripts/rebuild_lean.sh`); this round checks
the file with its own type-check and with `python3 -m glm_universal.lean_check`
(static), and `tests/test_cent_wheels.py` re-verifies every certificate of the
file in exact arithmetic and compares every vector with the Python.

From the triage record, for the wheels this round takes:

* cent W1–W10: W4's new axiom balances over Z^8 and the new case is derivable;
  W6's new axiom balances and every existing W6 case keeps its derivability;
  the rest is unchanged from `engineering/wheels.py`.
* cent W11–W15 and W16–W35: per axiom, equal exponent vectors of the two sides
  from the wheel's own table (after the angle convention of §2); per case, the
  flag equals span membership over Q; per negative control, not in the span;
  the failing axioms corrected or dropped first; fractional powers with
  Q-valued exponents; W22-03 settled.

## 6. What this round does not do

* It does not evaluate, absorb or close the compiler, the SPICE emission, the
  applications, the expansion notes or the framework documents; they stay open
  parts of the record and the item stays in `ToDo/`.
* It does not change `engineering/wheels.py` (W1–W10), `wheels/w11.py`–`w15.py`,
  `ALL_WHEELS` or any junction table; the W4/W6 additions and the W11–W15
  cases are absorbed as data beside them.
* It does not join the cent wheels to the fifteen at junctions or license
  answers across wheels (the split-name answering of `engineering/domains.py`);
  M4 only reports what a naive union would do.
* It does not add axioms the item does not supply (Fick's law for W22,
  Jurin's law for W32): a dropped axiom is dropped, not replaced.

## 7. Files

* The item, `source_material/ToDo/cent_compiler_v12`, unchanged; its wheels are
  `wheels/W*.json` and `wheels/index.json`.
* The battery and the measurement: `wheels/cent_wheels_study.py`.
* The wheels that pass the absorption rule, and the rational-power engine:
  `wheels/cent_wheels.py` (the family `CENT_WHEEL_IDS`, `cent_family`,
  `answer_derivability`), with `wheels/lean_cent_data.py`.
* These three modules and `tests/test_cent_wheels.py` are in the package
  provisionally, by the owner's decision, until the owner's build confirms the
  Lean file (directive D22; §8.2).
* The Lean file: `src/lean/RequestProject/GLM/Wheels/CentWheels.lean`, imported
  by `AxiomAuditAll.lean`.
* The tests: `tests/test_cent_wheels.py`.
* The intake record: `source_material/INTAKE.yaml`, id `cent_compiler_v12`.

## 8. The measurement

*Taken 31 October 2026, after §§0–7, by
`glm_universal.wheels.cent_wheels_study.cent_wheels_report`; every figure below
is that function's, and `tests/test_cent_wheels.py` pins them.*

**In one sentence.** Yes, with one pre-registered mark not met. After rule R, 24 of the 25 new wheels are sound and pass the absorption rule (W35 loses both axioms and does not), and with them the GLM's exact engine licenses 63 of the 64 law questions of the pre-registered battery and 0 of its 51 not-a-law questions, where the fifteen wheels alone license 1 law; every negative control is refused and every verdict on the 24 has a Lean proof written, whose build is the owner's to confirm; until it is, the 24 wheels are in the package provisionally, and say so. Mark E2 is not met: besides its two additions, the supplied W4 omits the repository's case W4-M1.

### 8.1 The marks, pre-registered against measured

| Mark | Met when (§3) | Measured | Verdict |
|---|---|---|---|
| I1 | the two named item tests pass in place; the item's one `test_all` failure explained | `cent test`: exit 0, 7/7 simulations passed; the item's `cent_compiler_v12/tests/show_work.py`: exit 0 (it prints its original suite as 6/7). The item's `cent_compiler_v12/tests/test_all.py`: 14 of 15, as at triage. The fifteenth is application proposal 07 ("Quantum-Classical Bridge"): `test_07` of the item's `cent_compiler_v12/tests/test_applications.py` compares `E / c` with the same `E / c`, its own comment calls the check a tautology, it files the result as `DIMENSIONAL CHECK` rather than `PASS` and returns `False` on purpose, and the item's `test_all` counts only `PASS`. That is the item's honest self-classification, not a plain bug, so nothing was fixed and the item is unchanged | met |
| D1 | 72 verdicts, 0 unknown | 72 verdicts, 0 unknown. 62 axioms balance at SI7 and 10 fail: the seven of the triage record and three it could not parse (W21 axiom 2, W25 axiom 2, W29 axiom 2). 3 balance at SI7 and carry an A residual (A1) | met |
| D2 | every shared entry equal to the registry | 99 table entries shared with `REFERENCE_DIMENSIONS`, 0 disagreements; no quantity carries two dimensions across the 31 tables | met |
| E1 | 0 disagreements | 184 axioms and cases read by both engines, 0 disagreements in vector or verdict; 7 more read only by the rational-power engine (fractional powers) | met |
| E2 | W1–W3, W5, W7–W10 identical; W4 and W6 differ exactly by the two additions; W11–W15 axioms identical | W1–W3, W5, W7–W10 identical; W6 differs exactly by its addition; W11–W15 axioms identical as relations (three written as products: `mass * angular_frequency * angular_frequency` for `mass * angular_frequency^2`, and two like it in W14). **W4 differs by one more thing: the supplied W4 omits the repository's case W4-M1** (`angular_velocity = frequency`, a model-convention case, not derivable). The absorbed W4 data keeps W4-M1 (`extended_wheel("W4")` takes the repository's cases) and the Lean file proves it still refused (`W4Ext.q_W4_M1`) | **not met** |
| S1 | every flag compared and settled | 119 cases, 116 agree with span membership over their supplied axioms. W21-01 (flag derivable, span no: the supplied axiom carries the literal `314159265`, the case drops it) is settled by correcting the axiom, (d); W22-03 (flag derivable, span no) is settled not derivable (S4); W34-02 (flag not derivable, span yes over rational exponents: one quarter of the resistance axiom) is settled derivable. After rule R three more flags are settled by the span: W32-03 (it rearranges the dropped W32 axiom; also fails at SI7), W33-01 and W33-02 (true only at Nusselt number 1). Over the absorbed wheels: 60 cases, 0 disagreements. The supplied *dimension* flags disagree with the tables on 20 cases (W2-02, W8-N1, W10-03, W22-03, W24-03, W24-N1 name a quantity their table lacks; the rest fail on the uncorrected tables); after rule R two dimension flags of absorbed wheels are corrected (W17-03 explicit, W20-N1), both recorded in `CORRECTIONS` | met |
| S2 | every control refused | 33 of 33 supplied controls refused over the supplied axioms; 22 of 22 controls of the absorbed wheels refused over the corrected ones | met |
| S3 | the failing axioms corrected or dropped; 0 absorbed axiom failing | the ten, as §3's table expected: W21 axiom 2 by a table correction (c); W25 axioms 1 and 2 corrected (a); W29 axiom 2 corrected (b); both W34 axioms by a table correction (c); W22 axiom 2, W32 axiom 2 and both W35 axioms dropped. 0 absorbed axioms fail at SI7, and none carries an angle residual | met |
| S4 | W22-03 settled, with a Lean certificate | not derivable, over the supplied and over the absorbed W22 axioms: no W22 axiom names `diffusion_flux`, `diffusion_coefficient` or `concentration_gradient`; the separating functional is the `concentration_gradient` coordinate (`W22.q_W22_03`). The flag is corrected from derivable to not derivable; Fick's law is not added (§6) | met |
| S5 | no hidden number in an absorbed span; aliases listed | the supplied W33 span holds `nusselt_number = 1`, so W33 axiom 1 is dropped (as §3 expected); no absorbed span holds a dimensionless relation. Two axioms equate two names: W24 `saturation_current = current` and W28 `flux_quantum = magnetic_flux`, both kept (they balance and hide no number; W28's is the declared one-flux-quantum convention, W24's makes every current law a saturation-current law — listed here as a caveat on W24) | met |
| A1 | listed and stated in Lean | 3: W13 axiom 3 (A residual −2), W14 axiom 1 (−1), W14 axiom 2 (+2); in Lean `W13Dom.axiom_2_residual`, `W14Dom.axiom_0_residual`, `W14Dom.axiom_1_residual` (numbered from 0) | reported (no bar) |
| L1 | the Lean file proves every absorbed verdict and every SI7 failure, and is audited | `Wheels/CentWheels.lean`: 220 theorems over 31 sections (the 24 absorbed wheels, W4 and W6 with their additions, W11–W15) — 29 axioms_balanced blocks and 6 stated angle residuals, 172 case and question verdicts (113 derivations by explicit rational combination, 59 refusals by separating functional, W6-03 without the addition among them), and the 5 supplied SI7 failures with their exact residuals. `lean_cent_data.agreement` finds 0 problems against the Python; the file is imported by `AxiomAuditAll.lean`; `python3 -m glm_universal.lean_check` passes. The round type-checked every theorem of the file, in sections, under Lean 4 with Mathlib, against a stand-in for `ConnectedMachine.Derivable` and `not_derivable_of_functional` identical to them; the build in the repository's own toolchain is the owner's rebuild | met (the build pending the owner's rebuild log) |
| M1 | at most 0 of 51 not-a-laws licensed | 0 | met |
| M2 | at least 56 of 64 laws licensed | 63; the one miss is W22-03 (Fick's law, which no absorbed W22 axiom supports) | met |
| M3 | the fifteen wheels license at most 4 laws | 1 (W23-03, `current = charge / time`, by W15); 0 wrong; so 62 laws are new | met |
| M4 | the naive union reported | the pooled axioms of the fifteen and the absorbed wheels license 63 laws and 4 not-a-laws: H16-F, H17-F, H18-F, H23-F, each a wrong factor 2. All four use W1, W3 and W15: the fifteen wheels' pooled axioms already put the bare number 2 in the span — W3's `energy = 1/2 * capacitance * voltage^2` against W1's `power = voltage * current`, W3's `charge = capacitance * voltage` and W15's `charge = current * time`, `energy = power * time`, which give `energy = capacitance * voltage^2` (the energy a capacitor stores and the energy delivered at constant voltage share one name). The conflation is the fifteen wheels', not the cent wheels'; the answering surface asks one wheel at a time and licenses none of the four | reported (no bar) |
| I4 | the six named test files pass as before | `test_wheels` 34, `test_integer_wheel` 46, `test_intake` 19, `test_combiner` 24, `test_exactness` 27, `test_constants` 20 passed, 0 failed; the new `tests/test_cent_wheels.py` 36 passed | met |

### 8.2 What was absorbed, corrected and dropped

**Status, 31 October 2026: installed provisionally, awaiting the owner's Lean
build.** In this section *absorbed* means admitted by the absorption rule of
§3. The modules that hold the admitted wheels (`wheels/cent_wheels.py`,
`wheels/cent_wheels_study.py`, `wheels/lean_cent_data.py`) and their test are
in `src/glm_universal/wheels/` and `src/glm_universal/tests/`, but
`Wheels/CentWheels.lean` has not yet been built, so under the owner's decision
("keep them in the wheels folder now, clearly marked provisional until my Lean
build log confirms them") they are installed provisionally: the item's wheel
parts are recorded `provisional`, the item stands at *Lean written* in
`source_material/ToDo/`, the register
`src/glm_universal/wheels/_data/provisional.json` names it, and
`glm_universal.wheels.answer_derivability` adds the provisional note to every
answer a cent wheel gives. When `scripts/rebuild_lean.sh` passes, `python3 -m
glm_universal.intake advance cent_compiler_v12 measured` and `python3 -m
glm_universal.intake absorb-staged cent_compiler_v12` confirm them (the parts
become absorbed and the register entry goes); the compiler parts stay open.

* **Absorbed** (24 of the 25 supplied new wheels, `src/glm_universal/wheels/cent_wheels.py`, the
  family `CENT_WHEEL_IDS` of `wheels/__init__.py`; provisional, as above): W16 induction, W17
  gravitation, W18 the ideal gas, W19 EM waves, W20 beams, W21 fracture, W22
  kinetics, W23 electrochemistry, W24 semiconductors, W25 plasma, W26
  astrophysics, W27 cosmology, W28 Josephson, W29 spin diffusion, W32
  capillarity, W33 heat transfer, W34 haemodynamics, W36 numerical SAT
  substrate, W37 viscoelastic settling, W38 gears, W39 magnetic circuits, W40
  piezoelectric transducers, W41 thermoelectric transducers, W42 elastic
  buckling — 57 axioms, 98 cases.
* **Corrected** under rule R, each recorded in `CORRECTIONS` with the supplied
  text and the reason: W21 axiom 1 (d, the literal `314159265` for π dropped);
  the W21 table entry of `stress_intensity_factor` (c, `L^-1/2 M T^-2`); W25
  axiom 1 (a, the charge) and axiom 2 (a, the permeability), with the cases
  W25-01, W25-02, W25-03; W29 axiom 2 (b, `(diffusion_coefficient *
  time)^(1/2)`) with W29-03; the W34 table entry of `vascular_resistance` (c,
  `L^-4 M T^-1`); and the flags W17-03 (explicit dimension), W20-N1
  (dimension), W22-03, W32-03, W33-01, W33-02 (derivability, to not
  derivable) and W34-02 (derivability, to derivable).
* **Dropped** (correcting would be a guess), in `DROPPED`: W22 axiom 2
  (self-referential; Arrhenius is not a monomial), W32 axiom 2 (Jurin or
  Washburn?), W33 axiom 1 (forces the Nusselt number to 1), both W35 axioms
  (Nernst needs a logarithm; Fick a 1/length). **Not absorbed:** W35, which
  has no axiom left.
* **The W4 and W6 additions and the 14 W11–W15 cases** are absorbed as data
  beside the registry (`ENGINEERING_ADDITIONS`, `ADDITION_TABLES`,
  `DOMAIN_CASES`, `DOMAIN_TABLES`, `extended_wheel`) with their Lean evidence
  (`W4Ext`, `W6Ext`, `W11Dom` … `W15Dom`); `engineering/wheels.py`,
  `wheels/w11.py`–`w15.py` and `ALL_WHEELS` are unchanged. Attaching them to
  the registry's W4, W6 and W11–W15 is a separate decision (it would change
  the registry's own measurements).

The query surface is `answer_derivability(equation, wheel_id=None)` of
`glm_universal.wheels.cent_wheels`, re-exported by the package `glm_universal.wheels` (which adds the provisional note): the fifteen wheels first (integer engine), then the absorbed
cent wheels (rational-power engine), one wheel at a time; a derivation comes
with its rational certificate, a refusal by a named wheel with its separating
functional.

### 8.3 Every question of §4

| Question | Wheel | Source | Gold | Fifteen wheels | With the cent wheels | Outcome | Naive union |
|---|---|---|---|---|---|---|---|
| W16-01 | W16 | case | law | refused | W16 | right | right |
| W16-02 | W16 | case | law | refused | W16 | right | right |
| W16-03 | W16 | case | law | refused | W16 | right | right |
| W16-N1 | W16 | control | not a law | refused | refused | right | right |
| H16-1 | W16 | held-out | law | refused | W16 | right | right |
| H16-2 | W16 | held-out | law | refused | W16 | right | right |
| H16-3 | W16 | held-out | law | refused | W16 | right | right |
| H16-F | W16 | held-out | not a law | refused | refused | right | wrong |
| W17-01 | W17 | case | law | refused | W17 | right | right |
| W17-02 | W17 | case | law | refused | W17 | right | right |
| W17-03 | W17 | case | law | refused | W17 | right | right |
| W17-N1 | W17 | control | not a law | refused | refused | right | right |
| H17-1 | W17 | held-out | law | refused | W17 | right | right |
| H17-2 | W17 | held-out | law | refused | W17 | right | right |
| H17-F | W17 | held-out | not a law | refused | refused | right | wrong |
| W18-01 | W18 | case | law | refused | W18 | right | right |
| W18-02 | W18 | case | law | refused | W18 | right | right |
| W18-03 | W18 | case | law | refused | W18 | right | right |
| W18-N1 | W18 | control | not a law | refused | refused | right | right |
| H18-1 | W18 | held-out | law | refused | W18 | right | right |
| H18-2 | W18 | held-out | law | refused | W18 | right | right |
| H18-F | W18 | held-out | not a law | refused | refused | right | wrong |
| W19-01 | W19 | case | law | refused | W19 | right | right |
| W19-02 | W19 | case | law | refused | W19 | right | right |
| W19-03 | W19 | case | law | refused | W19 | right | right |
| W19-N1 | W19 | control | not a law | refused | refused | right | right |
| H19-1 | W19 | held-out | law | refused | W19 | right | right |
| H19-2 | W19 | held-out | law | refused | W19 | right | right |
| H19-F | W19 | held-out | not a law | refused | refused | right | right |
| W20-01 | W20 | case | law | refused | W20 | right | right |
| W20-02 | W20 | case | law | refused | W20 | right | right |
| W20-03 | W20 | case | law | refused | W20 | right | right |
| W20-N1 | W20 | control | not a law | refused | refused | right | right |
| H20-1 | W20 | held-out | law | refused | W20 | right | right |
| H20-2 | W20 | held-out | law | refused | W20 | right | right |
| H20-F | W20 | held-out | not a law | refused | refused | right | right |
| W21-01 | W21 | case | law | refused | W21 | right | right |
| W21-02 | W21 | case | law | refused | W21 | right | right |
| W21-03 | W21 | case | law | refused | W21 | right | right |
| W21-N1 | W21 | control | not a law | refused | refused | right | right |
| F21-ax1 | W21 | supplied form | not a law | refused | refused | right | right |
| H21-1 | W21 | held-out | law | refused | W21 | right | right |
| H21-2 | W21 | held-out | law | refused | W21 | right | right |
| H21-F | W21 | held-out | not a law | refused | refused | right | right |
| W22-01 | W22 | case | law | refused | W22 | right | right |
| W22-02 | W22 | case | law | refused | W22 | right | right |
| W22-03 | W22 | case | law | refused | refused | miss | miss |
| W22-N1 | W22 | control | not a law | refused | refused | right | right |
| F22-ax2 | W22 | supplied form | not a law | refused | refused | right | right |
| H22-F | W22 | held-out | not a law | refused | refused | right | right |
| W23-01 | W23 | case | law | refused | W23 | right | right |
| W23-02 | W23 | case | law | refused | W23 | right | right |
| W23-03 | W23 | case | law | W15 | W15 | right | right |
| W23-N1 | W23 | control | not a law | refused | refused | right | right |
| H23-1 | W23 | held-out | law | refused | W23 | right | right |
| H23-2 | W23 | held-out | law | refused | W23 | right | right |
| H23-F | W23 | held-out | not a law | refused | refused | right | wrong |
| W24-01 | W24 | case | law | refused | W24 | right | right |
| W24-02 | W24 | case | law | refused | W24 | right | right |
| W24-03 | W24 | case | not a law | refused | refused | right | right |
| W24-N1 | W24 | control | not a law | refused | refused | right | right |
| H24-F | W24 | held-out | not a law | refused | refused | right | right |
| W25-01 | W25 | case | law | refused | W25 | right | right |
| W25-02 | W25 | case | law | refused | W25 | right | right |
| W25-03 | W25 | case | law | refused | W25 | right | right |
| W25-N1 | W25 | control | not a law | refused | refused | right | right |
| F25-01 | W25 | supplied form | not a law | refused | refused | right | right |
| F25-02 | W25 | supplied form | not a law | refused | refused | right | right |
| F25-03 | W25 | supplied form | not a law | refused | refused | right | right |
| F25-ax1 | W25 | supplied form | not a law | refused | refused | right | right |
| F25-ax2 | W25 | supplied form | not a law | refused | refused | right | right |
| H25-1 | W25 | held-out | law | refused | W25 | right | right |
| H25-2 | W25 | held-out | law | refused | W25 | right | right |
| H25-F | W25 | held-out | not a law | refused | refused | right | right |
| W28-01 | W28 | case | law | refused | W28 | right | right |
| W28-02 | W28 | case | law | refused | W28 | right | right |
| W28-03 | W28 | case | law | refused | W28 | right | right |
| W28-N1 | W28 | control | not a law | refused | refused | right | right |
| H28-1 | W28 | held-out | law | refused | W28 | right | right |
| H28-2 | W28 | held-out | law | refused | W28 | right | right |
| H28-F | W28 | held-out | not a law | refused | refused | right | right |
| W29-01 | W29 | case | law | refused | W29 | right | right |
| W29-02 | W29 | case | law | refused | W29 | right | right |
| W29-03 | W29 | case | law | refused | W29 | right | right |
| W29-N1 | W29 | control | not a law | refused | refused | right | right |
| F29-03 | W29 | supplied form | not a law | refused | refused | right | right |
| F29-ax2 | W29 | supplied form | not a law | refused | refused | right | right |
| H29-1 | W29 | held-out | law | refused | W29 | right | right |
| H29-F | W29 | held-out | not a law | refused | refused | right | right |
| W32-01 | W32 | case | law | refused | W32 | right | right |
| W32-02 | W32 | case | law | refused | W32 | right | right |
| W32-03 | W32 | case | not a law | refused | refused | right | right |
| W32-N1 | W32 | control | not a law | refused | refused | right | right |
| F32-ax2 | W32 | supplied form | not a law | refused | refused | right | right |
| H32-F | W32 | held-out | not a law | refused | refused | right | right |
| W33-01 | W33 | case | not a law | refused | refused | right | right |
| W33-02 | W33 | case | not a law | refused | refused | right | right |
| W33-03 | W33 | case | law | refused | W33 | right | right |
| W33-N1 | W33 | control | not a law | refused | refused | right | right |
| F33-ax1 | W33 | supplied form | not a law | refused | refused | right | right |
| H33-1 | W33 | held-out | law | refused | W33 | right | right |
| H33-F | W33 | held-out | not a law | refused | refused | right | right |
| W34-01 | W34 | case | law | refused | W34 | right | right |
| W34-02 | W34 | case | law | refused | W34 | right | right |
| W34-03 | W34 | case | law | refused | W34 | right | right |
| W34-N1 | W34 | control | not a law | refused | refused | right | right |
| H34-1 | W34 | held-out | law | refused | W34 | right | right |
| H34-2 | W34 | held-out | law | refused | W34 | right | right |
| H34-F | W34 | held-out | not a law | refused | refused | right | right |
| W35-01 | W35 | case | not a law | refused | refused | right | right |
| W35-02 | W35 | case | not a law | refused | refused | right | right |
| W35-03 | W35 | case | not a law | refused | refused | right | right |
| W35-N1 | W35 | control | not a law | refused | refused | right | right |
| F35-ax1 | W35 | supplied form | not a law | refused | refused | right | right |
| F35-ax2 | W35 | supplied form | not a law | refused | refused | right | right |

### 8.4 What is left

* The item's other parts — the compiler (`cent`, `cent_compiler/*.py`), the
  SPICE emission and the 22 `.cir` files, the 22 application proposals, the
  expansion notes, `CENT_FRAMEWORK.md` and `VALIDATION_REPORT.md` — were not
  evaluated; they stay open parts of the record and the item stays in
  `ToDo/`. Proposals 13, 15, 17, 18 and 19 rest on axioms this round corrected
  or dropped.
* W22 derives nothing about diffusion (W22-03 is a miss) and W32 keeps one
  axiom: adding Fick's or Jurin's law is a decision for a later round, not a
  correction.
* The Lean build of `Wheels/CentWheels.lean` is confirmed only by the owner's
  rebuild log (`scripts/rebuild_lean.sh`); until it is, the 24 wheels are
  installed provisionally and say so (§8.2).

## 7. The folder `docs/`, its system: the 24-bit class map

**Declared before the run (D13), 13 December 2026**, in
`reasoning/leech_class_map.py` and `tests/test_leech_class_map.py`, and then
measured by `tools leech-class`:

| mark | what it claims |
|---|---|
| **X1** | The 24 basis rows give the 24 unit words, so the map has rank 24. |
| **X2** | `phi(x+y) = phi(x) XOR phi(y)`, and `phi` is unchanged by a shift of `2 Lambda`. |
| **X3** | The kernel is exactly `2 Lambda`: `2x` has class 0, and every word has a representative in the lattice. |
| **X4** | The tree's quadratic form composes on the class keys: `q(a XOR b) = q(a) + q(b) + B(a, b)`. |

**The system the documents name.** `LEECH_ISOMORPHISM.md` states
`phi: Lambda/2Lambda -> F_2^24`: a lattice vector's coordinates in a row-HNF
basis, reduced mod 2, composed by XOR. Its own figures come from this
repository: 80,361 moves decoded from the 442-file Lean corpus, 63,257 distinct
class words, F2 rank 24. Its proposed API is `class_bits` and
`class_convolution_bits(a, b) = a ^ b`.

**The finding: the machine already holds the map, and more.**
`substrate/leech2.py` defines `class_of` (the coordinates in its own
`LEECH_BASIS`, reduced mod 2), `representative`, `N_CLASSES = 1 << 24`, the F2
quadratic form `q_form`, its polar form `b_form` and the Witt decomposition of
the space. So nothing is defined a second time (D21):
`reasoning/leech_class_map.py` delegates every function to `leech2`, and the
round's work is the audit that ties the note's statement to the tree's own
definition.

**Measured.** The 24 basis rows give the 24 unit words and rank 24. Composition
holds on 576 pairs of basis rows with 0 mismatches, and a shift by `2 Lambda`
leaves the word unchanged on 576 pairs, 0 mismatches. The 24 doubled rows have
class 0; 125 words (0, the 24 units and 100 others) each have a representative
in the lattice with the same word, 0 misses. The quadratic form composes on 576
class pairs, 0 mismatches.

**The corpus, and its provenance.** Two more documents were read for this:
`MOVE_CORPUS.md` and `LEECH_STUDY_AUDIT.md`. The moves are the differences of
the study's Leech addresses, built by the study's own modules over the 442 Lean
files of this repository: 1,487,625 token parts, 39,992 addresses with 0
collisions, 1,487,183 move occurrences, 1,486,741 adjacent transitions, and the
80,361 figures below. The item's exported corpus is a 19.9 MB derived artifact
that neither repository holds.

**The figures, reproduced on the machine's own basis (Phase 260).** The study's
library archive is in the item tree and is enough: `leechlean/data/codebook.json`
(39,992 addresses in the `x sqrt(8)` integer model) and
`leechlean/data/library_core.npz` (29,422 parts and 80,375 directed joinings).
Each joining gives a move vector; the 80,375 edges give **80,361 distinct
moves** (14 repeats), every one of which solves in the machine's `LEECH_BASIS`;
`class_of` gives **63,257 distinct class words** of **rank 24**, and **one**
distinct zero-class move (the zero vector), which occurs 15 times. All four of
the item's figures reproduce exactly, in 3.1 s:

```python
import json
import numpy as np
from glm_universal.substrate import leech2

base = 'source_material/ToDo/leechlean/data/'
addr = {p: tuple(v['address'])
        for p, v in json.load(open(base + 'codebook.json'))['parts'].items()}
lib = np.load(base + 'library_core.npz', allow_pickle=True)
parts = [str(x) for x in lib['parts']]
moves = {tuple(q - r for q, r in zip(addr[parts[b]], addr[parts[a]]))
         for a, b in zip(lib['edge_u'], lib['edge_v'])}
words = {leech2.class_of(d) for d in moves}   # 80,361 moves -> 63,257 words
zero = [d for d in moves if leech2.class_of(d) == 0]   # 1: the zero vector
```

The script reads a NumPy archive, so it stays outside the package's test path;
the marks below use only integer code. `CORPUS_RUN` in
`reasoning/leech_class_map.py` stays `False` because the item's *exported*
corpus is still not read.

**One count needed care, and is named.** My first pass read 15 zero-class
moves; that is the number of *occurrences*, not of distinct moves. The item's
figure of 1 is the distinct count, and it is right. The difference is recorded
so it is not read as a disagreement.

**Where the item stops and the tree does not.** The note says plainly that the
map is a group isomorphism, *not* an isometry of quadratic spaces, and that the
`q`-form is not transplanted. The caution is right about the note's own
construction, and the machine's class key already carries `q`, `B` and the Witt
decomposition, so the item's boundary is wider than the tree's.

**Not read.** 34 of the folder's 42 top-level documents, the 12 documents in its
three subfolders (`archive/`, `evidence/`, `hypothesis-resolutions/`), and its 6
JSON and 4 Python files. The folder's most developed system is taken; the rest
is named, not claimed. (`MOVE_CORPUS.md` and `LEECH_STUDY_AUDIT.md` were read in
Phase 260, for the corpus.)

**Marks.** X1, X2, X3 and X4 met. `tests/test_leech_class_map.py` holds six
tests, and `tools leech-class` reads 4 of 4 marks.

## 8. The folder `cent_compiler/`: the engine, and the design solver's core taken

**Declared before the run (D13), 13 December 2026.**

| mark | what it claims |
|---|---|
| **Y1** | The log-domain space's default reading is the cheapest of four non-dominated candidates. |
| **Y2** | Its range request refuses the 8-bit enclosure at 1/2 and selects the 20-bit one. |
| **Y3** | The carry route selects one grade at 1/100 and a tighter grade at 1/500, with the two coarser ones refused. |
| **Y4** | A cost ceiling that nothing meets is a gap with every reason visible and no weakened target. |
| **Y5** | The front drops a dominated candidate and keeps a cheap coarse trade-off. |

**The engine, measured.** `cent_compiler/` holds 75 Python modules and 47,658
lines, with 27 test files beside them. The largest modules are `assembly.py`
(2,718), `discovery.py` (2,448), `dynamics.py` (2,198), `design.py` (1,953),
`machine.py` (1,890) and `axiom_graph.py` (1,744). The package's own
`requirements.txt` asks for NumPy only for the legacy delta-sigma simulator; the
transfer and exact-core paths are standard library. `tests/test_design.py` is
**60 of 60 in place** here.

**The system taken: `design.py`'s decision core.** `cent solve` searches a small
declared space, evaluates each point through an exact device binding, ranks the
survivors on an exact Pareto front over `(cost, max_relative_error)`, selects the
lowest-cost member, and refuses with a gap when nothing passes. That decision
core is what the GLM gains: a finite declared space, exact rational constraints,
a front, a choice rule and a named refusal. `reasoning/design_front.py` takes it
with the item's own declared cost and error tables, captured from its JSON runs,
and computes the front and the choice again.

**Measured.** The log-domain space: four candidates, all non-dominated, and the
cheapest is selected (`precision-8`). Its range request `1/2:1` refuses
`precision-8` on enclosure width and selects `precision-20`. The carry route at
1/100 selects `offset-1/200`; at 1/500 it refuses the two coarser grades and
selects `offset-1/1000`. A cost ceiling of 1 on the feedback route leaves no
passing design: the status is `gap`, every candidate carries its reason, and no
target is weakened. The control shows the front is a front: a dominated
candidate is dropped, and a cheap coarse option survives a dearer fine one.

**A documentation drift, found.** `docs/DESIGN_SOLVER.md`'s representative output
prints `precision-8 max_error=0.0082220858` for the default run; the code prints
`0.0081720858` at the default input and `0.0082220858` at the range start 1/2.
The document quotes the range run's number under the default heading.

**Not taken, and why -- the future work.**

| layer | size | why it waits |
|---|---|---|
| the three device bindings (`device.py`) | 1,421 lines, 73 material contracts | Each is a physical law with its own error budget (comparator offset, log-domain enclosure, finite-gain bias). Without them a port can only replay recorded errors, which is what §8 does. |
| `assembly.py` and `typed_graph.py` | 2,718 lines | The largest layer and the closest to the GLM's own structures: a route as a typed graph of primitive nodes with contract ports. It is the best next round. |
| `axiom_graph.py` and `discovery.py` | 4,192 lines | Derivation over the 39 wheels with junction merging and substitution search. The tree holds 15 cent wheels, so the wheel set must be taken first. |
| `machine.py` | 1,890 lines | The four-stage machine template and the delta-sigma engine; needs NumPy for the executable branch. |
| `dynamics.py` | 2,198 lines | Sampled-data and nonlinear transients with certified bounds; numerical work, not a reasoning layer. |
| `physical.py` and `fabrication.py` | 1,354 lines | Reference netlist, DRC, thermal and parasitic checks: a geometry layer the machine has no use for yet. |
| `webui.py` and `ui.py` | 2,115 lines | The browser and CLI front ends; not needed. |

**Marks.** Y1, Y2, Y3, Y4 and Y5 met. `tests/test_design_front.py` holds seven
tests, and `tools design-front` reads 5 of 5 marks.

## 9. The exact core under the solver: certified rational enclosures

**Declared before the run (D13), 13 December 2026.**

| mark | what it claims |
|---|---|
| **Z1** | `sqrt` is certified by squaring: `lo^2 <= x <= hi^2` on every box, and a rational root is a point. |
| **Z2** | `exp` and `log` are inverses on the enclosures, by monotonicity. |
| **Z3** | `pi` lies inside the classical rational bounds `333/106 < pi < 355/113`. |
| **Z4** | A wider budget narrows the box, and 64 bits reaches `2^-60`. |

**What it is.** Under the design solver of §8, and under the log-domain route's
eight error terms, stands `interval.py` (480 lines): exact rational arithmetic
cannot write `sqrt 2`, `e` or `log 2`, so the item returns a closed rational
interval and proves the enclosure by construction -- a scaled integer square
root for `sqrt`, a Taylor series with the Lagrange remainder for `exp`, the
atanh series with a positive tail bound for `log`, and Machin's formula with the
Leibniz bound for `pi`. A step budget refuses rather than return an unproved
box. That refusal is the discipline: an enclosure that was not proved is not an
enclosure.

**Measured.** 15 sqrt boxes (5 rationals at 8, 32 and 64 bits), 0 misses, and
`sqrt 4`, `sqrt(9/4)` and `sqrt 0` exact points. Ten inverse pairs between
`exp` and `log`, 0 misses, with `exp(0)` and `log(1)` exact points. `pi` at 64
bits sits strictly inside `333/106` and `355/113`, and its width falls from
`1.01e-06` at 16 bits to `3.14e-21` at 64. The `sqrt 2` box narrows at each of
8, 16, 32 and 64 bits and ends below `2^-60`.

**One adaptation, named.** The item's `Q` and `CentError` are this tree's
`Fraction` and a local `IntervalError`; the algorithms are the item's, unchanged,
including the outward decimal rounding that keeps long transients affordable.

**Marks.** Z1, Z2, Z3 and Z4 met. `tests/test_exact_interval.py` holds seven
tests, and `tools exact-interval` reads 4 of 4 marks.

**Future work it makes possible.** The three device bindings (`device.py`,
1,421 lines) can now be taken on a proved base: their eight error terms are
sums of declared tolerances plus two terms built from `log_q` and `exp_q`
(`mismatch = exp(delta * ln(I_ref/I_s)) - 1` and the enclosure tolerance), so the
solver of §8 can compute its errors instead of replaying them. That is the next
round's object, with `assembly.py` after it.

## 10. The first device binding: the log-domain error budget, computed here

**Declared before the run (D13), 13 December 2026.**

| mark | what it claims |
|---|---|
| **AA1** | The eight-term budget reproduces the item's own printed totals on all eight cases, to the ten places it prints. |
| **AA2** | A wider budget narrows the error, and halving the input moves the total by exactly `1/20000`. |
| **AA3** | The total is the exact sum of eight named, positive, declared terms. |
| **AA4** | The design solver of §8 runs on computed errors: 1/100 selects a grade and 1/500 refuses every grade with its reason. |

**What it is.** `bind_log_domain_sqrt` binds the normalized route to a declared
reference design -- `V_in -> R_in -> logging junction -> 1/2 divider -> antilog
junction -> R_out -> V_out` -- checks the device laws, and reports a
conservative worst-case budget of eight terms: the input and output resistor
tolerances, the reference voltage, the junction saturation mismatch, the
gain/temperature/ideality mismatch (an upper bound `exp(delta ln(I_ref/I_s)) - 1`),
the log-stage input offset referred to the input current, the output offset, and
the route enclosure tolerance.

**Measured.** With the item's declared reference design (1000 ohm input,
`I_s = 1 nA`, `T = 300 K`, route tolerance `1/10000`), the budget computed on
this tree's enclosures (§9) gives `0.0081720858` at 8 bits and `0.0081498410` at
20 on the full input, and `0.0082220858` and `0.0081998410` at half input. All
eight totals equal the item's own printed figures to the ten places it prints.
Halving the input adds exactly `1/20000`, the log-stage offset term. The thermal
voltage at 300 K is `0.025852 V`, exact from the SI constants. On these computed
errors the solver of §8 selects `precision-8` at 1/100, and at 1/500 it refuses
all four grades with their totals -- the ceiling is not weakened.

**What is not taken, and what is next.** The route simulation and the eight
device-law checks stand on `assembly.py`, the delta-sigma and feedback bindings
are the other two of the three, and the 73 material contracts are the library
they draw on. `assembly.py` with `typed_graph.py` (2,718 lines) is the next
round, as §8 named: it is the largest layer and the closest to the GLM's own
structures.

**Marks.** AA1, AA2, AA3 and AA4 met. `tests/test_device_budget.py` holds six
tests, and `tools device-budget` reads 4 of 4 marks.

**Wired (Phase 264).** The design solver's log-domain space no longer replays
the item's errors: `design_front.log_domain_space` builds the four grades from
`device_budget.log_domain_total`, so one definition serves both modules. The
item's printed table stays, as a **check** that the computed errors match it to
ten places (`design_front.table_agrees`), which is mark Y6. A refused grade is
declared by the caller, because the budget itself never refuses. The spaces whose
bindings are not ported (carry, feedback) keep the item's readings and say so.

## 11. `assembly.py` with `typed_graph.py`: the exact route layer

**Declared before the take, 13 December 2026 (D13).** The one item of the list
is the assembly layer: `assembly.py` (2,718 lines) with `typed_graph.py` (633).
It builds a checked exact route from declared component contracts -- a small
program of typed instructions -- runs it on exact rationals, audits its
topology, and lowers it to a typed graph with one node per instruction.

| mark | what it claims |
|---|---|
| **AB1** | The item's first route, the first-order delta-sigma loop, tracks its input within one quantum over a declared set of inputs and stays inside its declared integrator limit; and the same route with a limit it exceeds reports a failed run, not a pass. |
| **AB2** | The topology audit names its defect classes: a duplicate role, an arity that does not match the contract, an undeclared parameter, a wire nothing produces, an output nothing produces and a wire with two producers are each caught with their own name; the item's two declared routes audit clean. |
| **AB3** | The typed graph lowers every node to a declared component or to exact-core glue, with none left over; every node input has one edge; and the graph is `stateful` exactly when a feedback edge exists. |
| **AB4** | The item's division of labour holds: the delta-sigma route's physical ingredients are exactly `accum`, `quantize` and `delay`, and `neg`, `sum` and `sat` are exact-core glue with no material claim. |
| **AB5** | The audit and the graph are general, not tuned to one route: the log-domain square-root route, a stateless three-node route, passes the same audit, has no feedback edge, and its enclosure meets an independent `sqrt_q` bracket. |

**What is not taken.** The sixteen other routes of `assembly.py` (the log-domain
arithmetic family, the KCL and op-amp summing junctions, the fluid junctions and
the finite-gain feedback root), the device mapping to volts and amps, and the
fabrication netlist. None of them is claimed here.

**Measured, 13 December 2026.** All five marks are met.

*AB1.* The one-bit loop tracks four inputs inside one quantum: errors `0`,
`-1/16`, `-9/64` and `-3/8` at 0, 1/2, 3/4 and 1, with every peak inside the
declared limit of 8. The same loop with a limit of `1/4` at input `3/4` reaches a
peak of `3/2` and reports `range_ok` false, so the run can fail.

*AB2.* Six planted defects are each caught under their own name: a duplicate
role, an arity that misses its contract, an undeclared parameter, a wire nothing
produces, a route output nothing produces, and a wire with two producers. The
item's two declared routes audit clean. One honest note: the item's audit covers
roles, arity, parameters and wire coverage, and its single-assignment rule sits
inside `program.analyse`, which is not ported. The last two checks stand here in
that place, and they are this tree's, not the item's.

*AB3.* The loop lowers to 6 nodes -- 3 component and 3 glue -- with 12 edges,
7 of them between nodes and 5 to the route outputs, and exactly one feedback
edge, so the graph's loop is `stateful`. The square-root route lowers to 3
component nodes, 6 edges and no feedback edge.

*AB4.* The loop's physical ingredients are `accum`, `quantize` and `delay`, one
instance each; `neg`, `sum` and `sat` carry the exact-core lowering with no
material. Every contract states its law, material, failure modes and source.

*AB5.* The same audit and graph code carries the stateless square-root route.
Its enclosure at 64 bits is `1.4142135623730951` wide by `8.57e-23` and meets
the independent `sqrt_q` bracket; at 8 bits it is `8.34e-05` wide and fails a
`1e-12` tolerance, so the route reports a failure rather than a pass.

**Marks.** AB1, AB2, AB3, AB4 and AB5 met. `tests/test_route_assembly.py` holds
eight tests, and `tools route-assembly` reads 5 of 5 marks.

## 12. `axiom_graph.py` with `discovery.py`: the flattened wheel graph and the front end

**Declared before the take, 14 December 2026 (D13).** The survey came first:
the two modules were read for what they hold -- `axiom_graph.py` (1,744 lines)
flattens the declared wheel axioms into one typed graph; `discovery.py` (2,448)
turns a problem statement into ranked candidate methods over declared sources --
and the marks below were written before any code was written and measured.

The tree holds the wheels the item's graph is a projection of: the fifteen
registry wheels (`W1`-`W15`, Python literals in `engineering/wheels.py` and
`wheels/domain.py`) and the twenty-four absorbed cent wheels (`W16`-`W42`, in
`wheels/cent_wheels.py`), thirty-nine together. It also already holds the item's
declared junction table and its identity classes (`wheels/quantity_graph.py`,
Phase 262) and its one dimension table per wheel. So the graph is carried, and
so is the front end of the discovery layer.

| mark | what it claims |
|---|---|
| **AC1** | The graph is a projection and invents nothing: one wheel node per declared wheel and one axiom node per declared axiom, and every `mentions` edge carries the exact exponent the equation gives -- recomputed from the equation text, on every edge -- while a corrupted exponent is refused. |
| **AC2** | Identity stays wheel-local and only declared: a shared quantity name in two wheels is two nodes; every junction edge joins two quantities the tree holds and which no declared non-identity blocks; and a refused declaration (an unknown endpoint, or a pair whose SI7 dimensions differ) appears as a named gap and adds no edge. |
| **AC3** | Dimensions are typed: every quantity with a declared SI vector has one `typed_as` edge to an exact exponent-vector node, equal vectors share one node, and a quantity without a vector is a named gap with no edge. |
| **AC4** | The graph answers a question and does not become a second source: a per-quantity query returns the wheel, the dimension text, the axioms that mention it with their exponents, and its identity class; and that class equals the tree's existing `quantity_graph.classes` for every quantity. |
| **AC5** | Discovery is a front end over this tree's inventory only: a recognised problem yields candidates with separate coverage and evidence rows, a route row that passes its own run, and a material row that is a gap; an unrecognised problem yields no candidate and one named gap; and an operation this tree does not carry is refused by name, not faked. |

**Taken.** From `axiom_graph.py`: the four node kinds, the five edge kinds,
the gap rows, the render, and the per-quantity reading.

**Named, not taken, with the reason.**

| the item holds | why this tree does not take it |
|---|---|
| `derive_from` (direct enumeration and bounded backward substitution over the graph), `_solve_linear`, `_identity_classes` | This tree already derives across wheels from the same declared junction table -- `engineering.domains.derive_domains` and `engineering.union.derive_across`. A second span solver would give one answer two sources (D21). The graph here reads the existing classes; it does not replace them. |
| `ground_primitive` and `RELATION_QUERIES` (the `sqrt`/`mult` shape queries) | They ground a primitive in an axiom's shape over the item's own `wheels/*.json`; the tree's wheel data is a Python literal set, and the spoke regression they feed is a pinned take the owner holds. No line of this tree needs the shape query yet. |
| `discovery.py`'s substrate library, pattern matcher, concepts, envelope, packing, transfer engine, Spice emitter, wheel mapping and operation matrix | None of those modules is in this tree, so no candidate here may rest on them. The front end is carried; the evidence sources behind it are not, and each candidate says so. |
| the item's `evaluator.HANDLERS` exactness check, `isomorphism_gate.DECLARED_ANALOGIES`, `packing`, `bounding_box` | Absent here; a problem that needs one is refused by name (AC5). |

**Measured, 14 December 2026.** All five marks are met, on the tree's own
thirty-nine declared wheels.

*AC1.* The graph holds 39 wheel nodes -- one for each declared wheel, the
fifteen registry wheels and the twenty-four cent wheels -- with 94 axiom nodes
and 297 `mentions` edges. Every one of the 297 exponents was recomputed from its
own equation text and matched, with 0 mismatches, and a planted exponent is
refused.

*AC2.* 37 shared names stay two or more wheel-local nodes. Of the 59 declared
junctions, 50 become edges; 11 are refused and named: 7 name a quantity the
tree does not hold (`W1.charge`, `W32.viscosity`, `W4.energy`, the two `W35`
endpoints, ...) and 4 fail the dimension test (`W1.voltage` against
`W20.stress`, `W12.area` against `W34.pipe_radius`, and two `W36`
`pair_penetration` pairs). 14 of the 15 declared non-identities hold as
barriers; the fifteenth, `W37.relaxation_time` against `W4`, names a quantity
the tree does not hold and is named as guarding nothing.

*AC3.* 240 of the 241 quantities are typed to 66 dimension nodes, one per exact
eight-axis vector. The one without a vector is `W42`'s
`sign_of(applied_load - critical_load)`, an opaque sign factor the wheel's table
does not hold; it is a named gap with no edge, not a guess.

*AC4.* For every quantity the reading equals `quantity_graph.classes`. 13
quantities live in a wheel's table but not in the tree's identity table (only
that wheel names them), so they read as singletons; the graph says so rather
than inventing a join. The worked reading `W1.power` gives `L^2 M T^-3`, the
axiom `power = voltage * current` with exponent 1, and the identity class
`W1.power, W15.power, W26.luminosity, W41.heat_rate`.

*AC5.* A square root gets its exact core `sqrt_q`, a route row that passes its
own run, a material row that is a gap and a fabrication row that is a gap. The
route row is a real run: `route_assembly.run_enclosure_route` advances the route
on exact rationals at input 2 and judges its envelope against an independently
computed `sqrt_q` bracket, so the row reports the enclosure's width and the
bracket instead of a topology audit. Carrying an irrational gets
the one-bit loop, run here: input 5/8, mean 7/16, error `-3/16` inside its
tolerance of one quantum. `make me a sandwich` gives no candidate and one named
gap; `pack the parts into a container` is recognised and refused by name, with
one gap and no candidate.

**Marks.** AC1, AC2, AC3, AC4 and AC5 met. `tests/test_axiom_graph.py` holds 5
tests, `tests/test_method_discovery.py` holds 6, `tools axiom-graph` reads 4 of
4 marks and `tools discover-method --check` reads 1 of 1. No held check ran:
the corpus checks, the cache census, the pinned takes and the sign-off gates
are the owner's.

## 13. `machine.py` with `dynamics.py`: the machine template and its time domain

**Declared before the take, 14 December 2026 (D13).** The survey came first:
the two modules were read for what they hold -- `machine.py` (1,890 lines)
wraps an exact route in a whole-machine template, composes the surrounding
stages, names which of them actually run and keeps the rest as declared gaps;
`dynamics.py` (2,198) adds the time domain, running the loop as a sampled-data
model and certifying the log-domain route's transient on exact intervals -- and
the marks below were written before any code was written and measured.

| mark | what it claims |
|---|---|
| **MB1** | The machine template is declared, not executed: every required role of a route machine is present once, exactly the route's own roles are executed, the rest are declared with a named gap, and a planted role that is dropped is named as missing rather than counted. |
| **MB2** | The core grade is chosen by the tree's own numbers: the smallest precision whose square-root enclosure meets a declared tolerance is selected, and a tolerance that no grade meets is refused with a gap instead of a weakened answer. |
| **MB3** | The loop's time domain is exact: every trace point is a rational, the peak integrator respects the bound the step law gives it, the mean stays inside one quantum, and a tighter integrator limit is a failed run that reports the peak which broke it. |
| **MB4** | The square-root route's transient is certified rather than plotted: at each precision the box contains the root by squaring, the boxes nest as precision rises, the width falls, and a corrupted endpoint is refused. |
| **MB5** | The two layers do not make a second source: the machine's core numbers equal the route's own run at the same input, and the dynamic model's metrics equal that same run's numbers. |

**Taken.** From `machine.py`: the required-role list of a route machine with
its load boundary, the stage record with its executed/declared status, the
coverage count and the named gaps, and the core-part selection by declared
preference down to a refusal. From `dynamics.py`: the check record with its
exact value, the trace point, the result with its metrics, checks and gaps, the
sampled-data loop model, and the certificate-by-squaring idea for the enclosure
route.

**Named, not taken, with the reason.**

| the item holds | why this tree does not take it |
|---|---|
| `transfer_engine.transfer_payload`, the ranking of transfer candidates, `mechanisms.MECHANISM_BY_ID`, `select_core_part` over reviewed transfer candidates | The transfer engine and the mechanism library are not in this tree, so no selection may rest on them. The selection carried here is decided by the tree's own enclosure widths. |
| `DeltaSigmaEngine` with its RC/clock continuous model, `_delta_sigma_dynamic` | The tree's route layer already runs the loop exactly on rationals (`run_route`), and a second loop model would be a second source for one answer (D21). The sampled-data model here is that one run, read in the time domain. |
| `_adaptive_integrate`, `_bisect_increasing`, `_log_dynamic`, `_feedback_dynamic`, the Lipschitz and stability certificates, `_global_error_envelope` | They integrate the item's device-law ODEs, which need `device.py`'s full bindings; this tree holds one binding (`device_budget`, Phase 263) and no ported log-domain ODE. Named as the next take on the continuous side. |
| `spice_emitter.generate_spice_netlist`, `output_certificate.attach_certificate`, the load transducers, `write_machine` | No fabrication or netlist layer is here; `write_machine` writes artifacts this tree does not keep. |
| `sqrt-feedback`, `sum-kcl`, `sum-fluid`, `sum-opamp` route machines | Those routes are among the sixteen of `assembly.py` not taken in §11, so their machines cannot be built here. |

**Measured, 14 December 2026.** All five marks are met.

*MB1.* A route machine carries 9 roles. Exactly 2 are executed (`route
primitive`, `route output`), 7 are declared, none is missing, and 4 gaps are
named. The load domain moves only the last two roles, and each domain keeps its
own name: `analog` and `electrical` give the reconstruction filter and the power
buffer, `mechanical` gives the load transducer and the mechanical load actuator,
`fluidics` gives the load transducer and the fluidics load actuator. A dropped
`master clock` is named missing and the coverage is not complete; a duplicated
`source` is counted as a duplicate and the coverage is not complete.

**Corrected, 14 December 2026 (mark FL1, declared before the fix).** The first
port of this template read `fluid` and `fluidics` as `mechanical`: a two-branch
alias, so a fluid load reported itself as a mechanical one and the payload never
carried the name the caller asked for. That was a quiet reading of one domain as
another, and the item does not do it -- its own `machine.py` keeps each domain's
name, its `LOAD_ANALOGY_NAMES` row and its two declared transducers.

The repair is data, not another branch. `LOAD_DOMAINS` is one row per domain --
the electrical row, the mechanical row, the fluidics row and the audio row --
with the last two roles and the item's declared transducer analogies; the names a
caller may use are a second table, `LOAD_ALIASES`, kept whole from the item plus
this tree's earlier `analog`. A domain that has no row is refused by name, with
the known names in the message. So a new domain is one data row, and no caller's
name is silently answered as another domain.

*FL1.* `fluid` reads as `fluidics`, with `load_requested` `fluid`, the two roles
`load transducer` and `fluidics load / actuator`, and the item's two fluid
transducers (`Electro-Hydrodynamic (Piezoresistive & Peristaltic Pump)` and
`Paynter effort-flow (impedance convention)`); the fluid roles differ from the
mechanical roles; `pneumatic` is refused with its own name in the message. The
mark is measured in `tools machine-compose --check` beside MB1 and MB2 (3 of 3
met) and held by `tests/test_machine_composition.py`.

*MB2.* The widths are the exact boxes, not an estimate: `1/256` at 8 bits,
falling to `1/2^64` at 64. A tolerance of `1/10` selects precision-8; `1/10^7`
selects precision-32; `1/10^40` is refused with its reason, and the machine
reports `precision None` and `ok False` rather than a weakened answer. One
honest note on the arithmetic: at a tolerance of `1/1000` the square-root
machine selects **16**, not 8, because the `sqrt_q` box at 8 bits is `1/256`,
wider than the tolerance.

*MB3.* The loop at input 5/8 over 16 ticks gives mean `7/16`, error `-3/16` and
peak `5/4`, every state a rational, and every level 0 or 1. The peak respects
the bound the step law gives it (at most one quantum per tick). At input 3/4
with a limit of `1/4` the peak is `3/2` and the checks `declared limit` and
`tracking envelope` fail; the gap names the peak that broke the limit.

*MB4.* The square-root transient walks the 5 declared grades. Every box satisfies
`lo^2 <= x <= hi^2` (5 of 5), the widths fall from `1/256` to `1/2^64`, the last
is inside the declared tolerance, and a point at a box's midpoint is refused by
the same squaring test -- so the test can fail.

*MB5.* The machine and the time domain read one run: the machine's core values
are `7/16`, `5/4` and `-3/16`, the same strings as the model's numbers, and the
square-root machine's chosen precision and width equal the route's own run at
that precision. No second source is made.

**Marks.** MB1, MB2, MB3, MB4, MB5 and FL1 met. `tests/test_machine_composition.py`
holds 4 tests, `tests/test_machine_dynamics.py` holds 4, `tools machine-compose`
reads 3 of 3 marks and `tools machine-dynamic` reads 3 of 3. No held check ran.

## 14. `physical.py` with `fabrication.py`: the reference netlist and the declared geometry

**Declared before the take, 14 December 2026 (D13).** The survey came first: the
two modules were read for what they hold -- `physical.py` (699 lines) maps a
selected design's exact values onto a declared reference topology, emits a
SPICE-shaped deck and lays the route's stages out on a declared grid;
`fabrication.py` (1,354) derives declared millimetre geometry from that plan: a
generic land pattern per part, a four-layer stackup, one fixed escape/bus
router, lumped first-order parasitics, a single-node junction temperature and an
independent design-rule check over all of it -- and the marks below were written
before any code was written and measured.

| mark | what it claims |
|---|---|
| **PC1** | The netlist is a projection and invents nothing: every part is a declared row of the design point, has a declared kind and its own node count, and sits on a declared stage; a planted part with no stage role is named, an undeclared kind and an undeclared route are refused by name, and every stage block carries its parts. |
| **PC2** | The deck is a rendering, not a second source: every numeric field is the exact part value written as a decimal by the tree's own writer, re-reads within one last place of the exact rational, and carries no exponent or slash; a value that is not an exact rational never reaches a deck, and an ideal behavioral block is emitted as its declared expression. |
| **PC3** | The run's numbers reach the parts and no geometry is claimed: the loop's peak integrator maps to `V_int_peak` inside the declared limit, the log-domain root's own enclosure squares back over its input, and the fabrication row is a gap naming that no footprint, stackup, copper, parasitic or thermal row is in this payload. |
| **PC4** | One routed net per multi-pin net, and no copper invented: every non-ground net with two or more pads is routed, a single-pin net is a declared control label named in `unrouted_nets`, and dropping one net's copper fails the routability rule, so the check can fail. |
| **PC5** | The design-rule check is independent and can fail: clearance, width, edge, annular ring, courtyard, thermal keep-out, junction temperature and stackup are compared with exact values against declared rules; a planted clearance and a planted hot ambient each fail with the pair named; the lumped parasitics are the declared formulas computed exactly; and a ruleset that contradicts itself is refused. |

**Taken.** From `physical.py`: the declared design point of each route, the
part-and-net records, the SPICE line per part kind, the stage floorplan with its
links, the check rows and the named gaps. From `fabrication.py`: the declared
rules, the generic land patterns, the four-layer stackup, the fixed escape/bus
router, the lumped parasitics, the single-node thermal row, the design-rule
check and the two statuses `drc-pass` and `drc-gap`.

**Named, not taken, with the reason.**

| the item holds | why this tree does not take it |
|---|---|
| `design.solve_route` and the ranking of declared designs | This tree already selects a route and a precision through `design_front` and `machine_composition`; a second selection over the item's own spaces would be a second source for one answer (D21). The netlist reads the route this tree holds and its declared design point. |
| `device.py`'s eight device-law checks, the other two bindings and the continuous models | The tree holds one binding (`device_budget`, §10) and no ported device-law ODE; the design-point numbers are carried as a declared row, and the equations are named as the continuous take that is still open. |
| vendor footprints, a placement or routing optimiser, a field solve, impedance control, panelisation, yield, EMC, DFM and any manufactured board | None of these is in this tree, and none is claimed: each is a named gap, and the layer's status is `drc-pass` or `drc-gap`, never "fabricated". |
| `write_machine`, `output_certificate.attach_certificate`, the Spice emitter's own netlist and the load transducers | They write artifacts this tree does not keep, or rest on the transfer engine and `device.py` bindings named above. |

**Measured, 14 December 2026.** All five marks are met.

*PC1.* The loop's plan holds 10 parts (`VIN`, `RIN`, `CINT`, `EINT`, `VTH`,
`VOFF`, `BQ`, `VREF`, `RFB`, `BFB`) over 9 nets, with 4 stage blocks and 2
stage links; the log-domain root's plan holds 6 parts over 5 nets. A planted
part of role `nowhere` is named `parts with no stage role: ['nowhere']`; an
undeclared kind `inductor` and the route `sqrt-feedback` are refused with their
own names.

*PC2.* Twelve part values render, each re-reading within `1/10^15` of its exact
rational, with no exponent and no slash: `100000` becomes
`100000.000000000000000`, `1/10^9` becomes `0.000000001000000`, and the ideal
blocks keep their declared expressions (`IF(V(int)>=V(thr)+V(off),1,0)`). Both
decks end in `.END`.

*PC3.* At input `1/2` the loop's peak integrator is `1`, so `V_int_peak` is `1` V
inside the declared limit of `8` V; the root's enclosure at input `2` squares
back over its input; and the fabrication row is a `gap` naming that the geometry
is not in this payload.

*PC4.* Both boards pass routability: 4 multi-pin nets in the loop and 3 in the
root, with the single-pin control labels `level`, `off`, `ref` and `thr` (loop)
and `half` (root) named as unrouted. Dropping the `fb` net's copper turns the
rule to `gap`.

*PC5.* The loop's board is `567/20` by `231/5` mm (`28.35` x `46.2`) with 10
footprints, 14 traces and 28 vias; the root's is `133/4` by `244/5` mm with 6
footprints, 10 traces and 20 vias. All ten rules pass on both boards. A planted
clearance of 100 mm fails `Copper clearance`; a planted ambient of 398 K fails
`Junction temperature`; a trace width below the declared minimum is refused.
The `fb` net's 22.9 mm routes to `R = 687/15625000` ohm exactly as
`rho * L / (w * t)`, and every via's annular ring is exactly `3/20` mm.

**Marks.** PC1, PC2, PC3, PC4 and PC5 met. `tests/test_physical_plan.py` holds 4
tests, `tests/test_fabrication_plan.py` holds 3, `tools physical-plan` reads 3 of
3 marks and `tools fabrication-plan` reads 2 of 2. No held check ran: the corpus
checks, the cache census, the pinned takes and the sign-off gates are the
owner's.

**The exact-arithmetic gate, repaired.** Running the D7/D9 suite found float
sites and two XOR sites the tree had acquired without a declaration. The round
repaired each at its cause rather than declaring it: `tools.py`'s three
`float(...)` displays now use the tree's own decimal writer; the Leech shortcut's
two percentages are exact two-place rationals (`2517/100` and `7483/100`); the
class map's NumPy read of the item's `.npz` archive is gone, so the four figures
stay recorded constants and the missing read is a named gap; and the phasor and
line guards are now exercised by a boolean -- refused by the same branch that
refuses a float -- so the package writes no float literal outside the two
declared sites. The shortcut and the class map are declared in the XOR inventory
with their roles. The D21 constants gate was repaired the same way: three
modules still built a shared path by hand (`reasoning/lean_tree.py`,
`reasoning/square_table.py`, `runtime/toolbox.py`), each now reads
`constants.LEAN_GLM_DIR`, `constants.SOURCE_TODO_DIR` or `constants.LEAN_ROOT`,
and the stale `reasoning/lean_address.py` entry is off the legacy list because
that module no longer builds a path. `tests/test_exactness.py`,
`test_blueprint.py`, `test_project_directives.py`, `test_lattice_shortcut.py`,
`test_leech_class_map.py`, `test_constants.py` and `test_engineering.py` all pass
after the repair.

## 15. `device.py`'s dynamic bindings with `dynamics.py`: the continuous models run

**Declared before the take, 14 December 2026 (D13).** The survey came first: the
`device.py` bindings were read for the declared *time* quantities -- the log
domain's `C_j`, `C_out`, `R_out`, `G`, `V_T` and its two poles, the feedback
loop's `A`, `k`, `tau_cl`, `R_out`, `C_out` and supply -- and `dynamics.py` (2,198
lines) for the models built on them. The marks below were written before any
code was written and measured.

| mark | what it claims |
|---|---|
| **DY1** | The binding is data, not a second source: each route's row holds the item's own declared numbers, every other quantity is derived from that row (`V_T` from `device_budget`, `I_in`, both poles, the output target), a symbol the row does not carry is refused by name, and a route with no declared dynamic row is refused by name rather than given an invented transient. |
| **DY2** | The adaptive controller is a real controller: every accepted trial's normalized step-doubling error is at most 1, the accepted and rejected counts, the step range and the local defect sum are reported, and a planted error law that never comes inside the budget raises the declared budget error at the step floor instead of an accepted step, so the check can fail. |
| **DY3** | The log-domain model runs: the two-node diode/load backward-Euler transient settles to a relative error at most `1/100`, the output is nondecreasing, the peak stays inside the declared supply, and every state is a certified enclosure; a planted box that is too small fails the bounded-state certificate by name. |
| **DY4** | The feedback model runs and its step is exact: the slope-normalized quadratic loop settles inside `1/100`, is nondecreasing and inside the supply, and every closed-form backward-Euler root's interval brackets the sign change of its own quadratic, so the root it returns is the physical one; a negative discriminant is refused by name. |
| **DY5** | The Lipschitz bound is computed, not asserted: the log route's row-sum bound is the maximum of the log-node and output-node derivatives over the certified box, the log-to-output coupling and the output decay are both positive, the feedback route's scalar derivative is certified negative on every one of 512 rational subintervals, and the Gronwall exponent `L*T` is reported; withholding the certified local term with a wide box returns a gap naming the declared envelope limit. |
| **DY6** | The claim is bounded: each route's status is `partial` or `gap`, never `pass`, the global error is called certified only where the item certifies it (local truncation plus triangular contraction, or negative scalar derivative), the conditional path reports `certified: false`, and the gaps name the absent measured device, the unvalidated buffer pole and the absent formal global ODE bound. |

**Taken.** From `device.py`: the two bindings' declared dynamic quantities and
derived poles. From `dynamics.py`: `_adaptive_integrate` with its step-doubling
budget and declared constants, the grid bisection of the log-node equation, the
closed-form quadratic backward-Euler step, the two forward-invariant state
boxes, the bounded-state certificates, `_log_lipschitz`, `_log_cross_lipschitz`,
`_feedback_lipschitz` with its exact subdivision, the two stability
certificates, the second-derivative truncation bounds and the global error
envelope with its certified and conditional paths.

**Named, not taken, with the reason.**

| the item holds | why this tree does not take it |
|---|---|
| `design.solve_route` and the option ranking behind `analyze_design` | This tree selects its route and precision through `design_front` and `machine_composition`; a second selection would be a second source (D21). The runs read the binding rows directly. |
| the delta-sigma clocked model and its `_unsupported_dynamic` fallbacks | The sampled loop's time domain is already §13's, one definition (D21); the fallback text is replaced by this layer's own refusal of a route with no declared dynamic row. |
| the item's `device.py` device-law checks and its two other bindings' static budgets | §14 names them: this tree holds one binding's budget (§10). The dynamic layer uses the declared quantities, not the checks. |
| measured devices, SPICE validation, buffer pole, bias-network bandwidth, saturation recovery, noise, drift and a formal global ODE bound | None is in this tree, and none is claimed: each is a named gap of the run. |

**Measured, 14 December 2026.** All six marks are met. §13 named these
continuous models as open work waiting on `device.py`'s bindings; this section
closes that note.

*DY1.* Both rows carry the item's own numbers: `V_T` is
`device_budget.thermal_voltage(300)`, `I_in` is `1/1000` A, the log row's
`tau_out` is `1/100000` s and the feedback row's is `1/10^8` s. `C_load` is
refused as `the dynamic model needs the declared quantity 'C_load'`, and
`sqrt-quadratic` is refused as `no declared dynamic row ... No transient is
invented for a route without one`.

*DY2.* At 16 samples the log route takes 246 accepted and 10 rejected steps
over `1.1854402834e-11` to `7.457406790310325e-6` s, with the largest accepted
normalized error inside its budget; the feedback route takes 232 and 7 over
`3.2711968e-14` to `7.5e-8` s. A planted error law that always returns `2`
falls to the declared floor and raises `the adaptive step fell below the
declared floor; the local budget cannot be met`.

*DY3.* The log route settles: final relative error `0.000011`, `V_out`
`0.999988331999500` V against its own target, the output nondecreasing at the
declared step and the peak inside the `2` V supply. The bounded-state
certificate passes on the computed box `V_log` in `[0, 0.357184427993776786]` V
and `V_out` in `[0, 1.000500125021717454]` V, and a planted box of `1/1000` V
returns `gap` with `box not certified` and the boundary signs it saw.

*DY4.* The feedback route settles: final relative error `0.000007`, `V_out`
`1.414202989525500` V, nondecreasing and inside its `5` V supply, with its box
`[0, 1.414213567331]` V certified. Every closed-form root brackets the sign
change of its own quadratic at both endpoints, and a planted negative input
refuses with `the backward-Euler discriminant is not positive`.

*DY5.* The log row-sum bound is `3872042814.628577607700240673`, its
log-to-output coupling `1935053.638571273906021982` and its output decay
`100000`; the feedback loop's bound is `120000057129475608058.54...`, and its
derivative is certified negative on all 512 rational cells. Withholding the
certified local term and widening the box to 1 V gives a Gronwall exponent
`29238003932111470.98`, past the declared limit of `50`, so the envelope is
`None` and the gap names the limit.

*DY6.* Both runs are `partial`, never `pass`. The two certified forms report
`certified: true` and the fallback `certified: false`. **The global error row is
a finding, not a pass:** the certified local term is a second-derivative bound
taken over the whole state box, so the reported envelope is `56270575.3` V of
state bound and `1088893937.6` V of output bound for the log route, and
`47205251416262763698.7` V for the feedback route. Each exceeds the declared
target of `1/1000` V by many orders, so both rows are `gap`, and the gaps name
the absent measured device, the absent buffer pole and the absent formal global
ODE bound. A tighter bound needs a local box per step, not a wider one.

**Marks.** DY1, DY2, DY3, DY4, DY5 and DY6 met.
`tests/test_dynamic_plan.py` holds 5 tests, `tools dynamic-plan` reads 6 of 6
marks, and `runtime/toolbox.py` does not reach the layer. No held check ran: the
corpus checks, the cache census, the pinned takes and the sign-off gates are the
owner's.

## 16. The folders `patches/`, `review/` and `tools/` (20 December 2026)

The three remaining unread folders are read exactly in [`CENT_UNREAD_FOLDERS_STUDY.md`](CENT_UNREAD_FOLDERS_STUDY.md) (Phase 417; marks P1, R1, C1, C2, A1 and I1 all met; supplied item unchanged: 343 non-cache files, 4,824,833 bytes, SHA-256 `71094ca3ba14…`).

* **`patches/`** holds `README.md` and three patches. `d10_unblock.patch` has 343 sections: 314 mode-only, 29 changed, 73 hunks and 7 new files. `d8` and `d9` changed paths are subsets of `d10`; all 7 `d10` new files are present; a reverse dry-run of `d10` checks 339 files with exit 0 and no failed hunk (the four absent `.DS_Store` mode sections are dropped and named). `d10` is applied and `d8`/`d9` are superseded.
* **`review/`** holds `refuter_demo.py`. Its `--json` run exits 0 with schema `cent-tier-d-ledger/1`, `ok` true, 13 instances, 8 generated negatives against 6 hand-declared, 10 derived obligations (8 observable-separation, 1 bounded-state, 1 mean-reconstruction), 0 authored obligations and one retired lead `nematic-q-tensor-bounding-box`.
* **`tools/`** holds `export_capabilities.py`. Its run exits 0 with schema `cent-capabilities/1`: 29 atomic and 12 composite primitives, 41 contracts, all `implemented_tested`, tiers 13/8/5/3. Reconciliation with the compiler's own transfer lookup (10 names) shows `scale` is `implemented_tested` in the registry but refused as an unknown operation contract; `sqrt` and `div` are in both and pass 3/3 fixed vectors.

The three folders are now on the GLM's answering path through `tool compile patches`, `tool compile capabilities` and `tool compile refutations` (three English routes each) and `tools compile-folders`; `tests/test_cent_unread_folders.py` holds 9 tests. No held check ran and no Lean verification is claimed.

Phase 419 ([`CENT_SCALE_ROUTE_STUDY.md`](CENT_SCALE_ROUTE_STUDY.md); marks S1, S2, S3, S4, A1 and I1 met) takes the owner's better-solution direction on the `scale` mismatch: `scale` is settled in six compiler declaration files, and the derived rule `scale(x, k) = mult(x, k)` reuses the passing `mult` route (`3/3` fixed vectors, `log-domain-arithmetic`) on five exact vectors, with no manual contract or supplied edit. The compiler-side compile transfer map still needs `sqrt` (and `scale`, if a clean certificate is wanted) wired, and `tool compile scale` plus `tools compile-scale` answer the derived route. No held check ran and no Lean verification is claimed.

Phase 420 ([`CENT_SQRT_ROUTE_STUDY.md`](CENT_SQRT_ROUTE_STUDY.md); marks Q1–Q4, R1–R4, A1 and I1 met) closes the `sqrt` mirror loop: `sqrt` is settled by its operation contract (`13/13` checks) and passes direct transfer `3/3` fixed vectors via `log-domain-sqrt` with `9/9` checks (automatic and named, adapter `cent_compiler/targets/glm.py:log_domain_sqrt`), but the compile certificate's `sqrt` stage is a gap and boundary `2 -> 3` is unresolved. Side by side, `scale` has six declaration files and a refused transfer, `div` passes `3/3`, and the exact boundary sample `energy = 3/4`, `mass = 3/8` gives `3/2 -> 4/1 -> 2/1`; the handoff names the owner Lean build and optional compiler wiring. `tool compile sqrt` and `tools compile-sqrt` answer with marks `8/8` first. No held check ran and no Lean verification is claimed; `cent_compiler_v12` stays at `lean_written` and is parked waiting only on the owner-side Lean build and optional compiler-side wiring.

## 17. The folder tests/ (2 January 2027)

*Pre-registered 2 January 2027 (Phase 621) before any test file was read, under the owner's direction of 2 January 2027 and `WORK.yaml` D-036; directives D13, D22 and D23.*

**Question.** What does the supplied folder `cent_compiler_v12/tests/` hold, what does each file test, and what does the folder give the GLM? Does this reading change the answering path or the folder verdict?

**Scope and boundary.** Read all 35 supplied files (34 Python files and `fixtures/glm_cent_questions.json`) as text. Do not edit, rename or date any supplied file; do not import supplied modules; do not execute supplied tests; do not run a held check or retake. The operational results already recorded in [`CENT_OPEN_PARTS_STUDY.md`](CENT_OPEN_PARTS_STUDY.md) §3-§4 are quoted, not re-run. The earlier D-020 leave-aside is set aside by the owner's direction of 2 January 2027; the folder register row moves from `named` to `taken` only when the reading below is recorded.

**Marks, declared before the read.**

| Mark | What is measured | Met when |
|---|---|---|
| **T1** | folder inventory | all 35 files are classified by role with line counts and a one-line purpose; 0 files unclassified |
| **T2** | test coverage | every `test_*.py` file is named with its subject and its relation to the compiler's own checks; helper and generator scripts are named separately |
| **T3** | what it gives | the fixture `glm_cent_questions.json` and the GLM-facing tests are read and recorded; reusable facts or gaps are stated; no new answering path is claimed because no package code is added this round |
| **T4** | integrity and record | the supplied item snapshot is unchanged; `CENT_WHEELS_STUDY.md` §The folders register and this section record `tests/` as `taken`; the manifest, `WORK.yaml`, `STATUS.md` and the card checks agree; no held check ran and no Lean verification is claimed |

### 17.1 The inventory (T1)

The folder holds 35 files (16,084 lines): 29 `test_*.py` suites, 5 helper or generator scripts and one JSON fixture. All are classified here.

| File | Lines | Role | What it holds and does |
|---|---:|---|---|
| `run_all.py` | 95 | gate | Canonical current test gate: runs 27 suites in fixed order through subprocess, parses each `N/N checks passed` line, and calls the README check; excludes legacy `test_all.py` and `test_applications.py`. |
| `check_docs_consistency.py` | 160 | helper | Checks README package-tree paths, module count, total and `test_ui` check counts; called by `run_all.py`. |
| `show_work.py` | 274 | helper | Manual 22-proposal pipeline trace; writes 22 `.cir` files to `examples/`. `test_proposals.py` runs the audit in a temporary directory instead. |
| `extract_wheels.py` | 170 | generator | Historical extractor for 19 wheels into `wheels/*.json` from the older wheel modules; not in the current gate. |
| `generate_new_wheels.py` | 380 | generator | Historical generator for W20-W35 JSON wheel tables from the roadmap; not in the current gate. |
| `fixtures/glm_cent_questions.json` | 327 | fixture | Schema `cent-question-corpus/1`: 13 fixed `cent` CLI questions with exact JSON, length, exit-code and refusal pins; 2 are explicit refusals. It is an evidence corpus, not a benchmark score and not a GLM result. |
| `test_ablation.py` | 247 | suite | D2 ablation gate: rebuilds two generated mechanism cards and checks four certificates byte-identical; mapping operators refuse preconditions. |
| `test_all.py` | 71 | suite (legacy) | Old umbrella: 7 core simulations, delta-sigma showcase and 7 application proposals; exits 1 because proposal 07 is a declared dimensional check; not in `run_all.py`. |
| `test_applications.py` | 365 | suite (legacy) | Seven proposal validations with numpy floats and PASS/CONDITIONAL/UNVERIFIED labels; `test_07` is a declared dimensional check that returns False on purpose; not in `run_all.py`. |
| `test_assembly.py` | 711 | suite | Typed component contracts, topology audits and exact route assembly: delta-sigma loop, log-domain sqrt, feedback, KCL and fluid sum and difference. |
| `test_binding.py` | 412 | suite | Declared device bindings for delta-sigma, sqrt-log, feedback and KCL; exact budgets/margins, independent derived-quantity audit and CLI bind. |
| `test_core.py` | 1049 | suite | Exact core in nine groups: rational arithmetic and errors, intervals, ports and junctions, density, geometry, state, program analysis, evaluator ticks and resolution; 75 registered checks. |
| `test_design.py` | 712 | suite | Constrained design selection, Pareto fronts, verification plans, range and bandwidth constraints, and route comparison. |
| `test_discovery.py` | 1412 | suite | Problem-to-method discovery, material contracts, ordered goals, operation matrix, hypothesis resolution and orientation envelope. |
| `test_dynamics.py` | 445 | suite | Exact sampled-data dynamics: RC/clock model, nonlinear log and feedback transients, certificate boxes, explicit gaps and CLI. |
| `test_evaluation_sabotage.py` | 147 | suite | R3 sabotage gate: constant scoring drops recall and changes triage; refuses certification. |
| `test_fabrication.py` | 443 | suite | Declared fabrication geometry, footprints, stackup, routing, DRC and thermal placement; rejects bad rules; no binary floats in payloads. |
| `test_glm_application_audit.py` | 362 | suite | GLM-to-cent audit: 8 sourced gaps, 6 scalar application probes, KCL residual-add, tanh clipper gap, vector-softmax refusal, Griess/matrix-vector overmatch and addition lab. |
| `test_glm_direct_questions.py` | 233 | suite | Direct GLM questions: 4 gaps, the W36/W37 packing declared-analogy candidate with an optimality gap, and narrow Leech/path/class/XOR facilities; no general resolver is claimed. |
| `test_holdout.py` | 293 | suite | D6 frozen retrodictive holdout cutoff 1940: 5 mechanisms, recall 5/5, retained false positive, RSA negative coverage miss and date guards. |
| `test_hypothesis_promotion.py` | 271 | suite | Promotion gate: six checks, pins certificate digest and evidence; refuses unsupported cards, wrong certificates, unpinned or non-accepted reviews and missing contracts. |
| `test_log_domain.py` | 396 | suite | D3 log-domain recovery of exp, log, mult, div and reciprocal: source routes, independent adapters, 15 fixed vectors, 1/10000 tolerance and generated slide-rule card. |
| `test_machine.py` | 282 | suite | Whole-machine composition: delta-sigma sqrt machine, nine roles, compiler rank records, route wrappers and TIER 3 loads, comment-only `.cir` on a gap. |
| `test_moves.py` | 273 | suite | Move-corpus audit: counts, deterministic bigram baseline, exact displacement and norm, study/strict holdout and class-word parity/XOR. |
| `test_origination.py` | 612 | suite | D8 origination: seven TIER-3 analogies, parity, generated interpretations, independent oracle, scoreboards, W37/W42 and always-accept sabotage. |
| `test_physical.py` | 293 | suite | Topology-derived reference netlists and floorplans for delta-sigma, log and feedback; exact values, non-fabrication gap, no binary floats and CLI. |
| `test_proposals.py` | 197 | suite | Canonical 22 show-work proposals: temporary audit, 22 byte-identical netlists against `examples/`, and the legacy 6/7 comparison. |
| `test_question_corpus.py` | 204 | suite | Canonical regression for the 13-question fixture: 7 allowed commands, 2 refusals and `cent ... --json`; no GLM result is claimed. |
| `test_refutation.py` | 301 | suite | D5 Tier-D ledger: 13 instances, 8 generated negatives against 6 hand-declared, witness pairs, 10 derived obligations, retired lead, CLI and artifact. |
| `test_self_target.py` | 335 | suite | D4 compiler as measured target: Bresenham floor 152/152, fault detection 4/12 to 12/12, two `cent-utility/1` records, rollback and independent oracle. |
| `test_transfer_contracts.py` | 2124 | suite | Phase 0/1/3 transfer contracts: 13 mechanism cards, 10 contracts, retrieval, fixed vectors, validators and proposals/trials/reviews; includes the `glm-live` environment and refusal; 107 recorded checks. |
| `test_transfer_evaluation.py` | 339 | suite | D1 provenance-labelled retrieval: 10 positives, 6 negative controls, 0 unadapted and 3 refused cases; recall 17/20, case recall 7/10, false-positive rate 1/6, target 16/18. One check message says "nine positives ... one unadapted" while its assertion checks 10/6/0/3 and 19 total. |
| `test_ui.py` | 1115 | suite | Console UI: 29 registered checks on the report and DAG, exact program, bundle save/eval, shell, knowledge parts and links, compile JSON and the no-fabrication boundary. |
| `test_webui.py` | 839 | suite | Browser UI server end to end: page and panels, report/eval/zip download safety, path traversal, cached eval, chunked POST, wheel/concept/discovery/design/physical/fabricate/dynamics endpoints. |
| `test_workflow.py` | 195 | suite | End-to-end workflow handoff: discovery, proposals, trials, exact sqrt pipeline, route wrappers, machine gaps, CLI manifest and artifacts. |

### 17.2 Test coverage (T2)

`run_all.py` names 27 suites; every `test_*.py` is in that list except `test_all.py` and `test_applications.py`, the two legacy scripts. `test_all.py` runs the seven core simulations, the delta-sigma showcase and the seven legacy application checks; `test_proposals.py` keeps the application comparison at 6 PASS plus 1 declared dimensional check. The 29 suite files are standalone scripts with `main()` and an `expect()` helper, not pytest modules; most import `cent_compiler` directly and reach the CLI through subprocesses. `test_core.py` registers 75 checks through `@check` and `test_ui.py` registers 29; the other suites call `expect()` per check.

The recorded live run in [`CENT_OPEN_PARTS_STUDY.md`](CENT_OPEN_PARTS_STUDY.md) §3 passed 27 of 27 suites and 1,061 of 1,061 checks with `GLM_CLI` set to this tree's `src/GLM.py`; without it the run was 26 of 27 suites because `test_transfer_contracts.py` reaches the live `glm-live` target. Key suite counts recorded there are `test_transfer_contracts.py` 107/107, `test_core.py` 75/75, `test_ui.py` 29/29, `test_physical.py` 36/36, `test_glm_application_audit.py` 19/19 and `test_glm_direct_questions.py` 12/12. This round reads the files as text and does not execute them.

### 17.3 What the folder gives (T3)

* **A fixed CLI evidence corpus.** `fixtures/glm_cent_questions.json` and `test_question_corpus.py` pin 13 `cent` questions across seven commands. The pins include 5/6 and 1/6 for KCL sum/difference, 5 sqrt methods, 1 carry method, 40 wheels / 101 axioms / 239 quantities / 65 dimensions / 56 junction edges / 59 declared junctions, a physical sqrt gap, an unmatched discovery gap and two refusals (unsupported function and invalid operation). The corpus says of itself that it is evidence and reproducibility, not a benchmark score, and it claims no GLM result.
* **The GLM-facing audits record concrete gaps.** `test_glm_direct_questions.py` has five direct queries: four remain gaps (`leech-tie`, `lattice-path`, `lattice-xor-24d`, `rule30-direct`) and `square-packing` proposes the W36/W37 pressure-settling candidate as a declared analogy with an explicit optimality gap. Its narrow facilities are a lexical tie-break, exact 24-D path net displacement, class-word parity/XOR indexing and the packing settle probe; the file states none is a general resolver or compiler method. `test_glm_application_audit.py` records 8 sourced GLM gaps (ARC fill/recolour/unknown, Rule 30 prizes, Griess product, Monster action, the unbuilt Lean tree and the R-calculus range), 6 scalar exact application probes, an exact KCL residual-add route, the `tanh` clipper gap without `lo`/`hi`, the vector-softmax refusal on unsupported `sum()`, and two overmatch findings: Griess product and matrix-vector product each match five generic multiplier methods. Its addition lab exposes 6 computational methods and 8 port contracts with coverage complete, target `glm`, `glm_call` false and `physical_transfer` false.
* **The live GLM target is separate from the reference target.** `test_transfer_contracts.py` exercises `glm-live`, which calls the external `GLM.py` CLI for exact KCL sum or difference only. `glm-reference` is target-simulated and does not claim GLM integration; the live target returns `target-integrated` only when an external process runs. It needs `GLM_CLI` or a sibling checkout; it claims no model call, latency or bit budget. The reference contract tests also refuse Griess and matrix-vector products with a generic scalar multiplier.
* **Historical generator scripts stay history.** `extract_wheels.py` speaks of 19 wheels and `generate_new_wheels.py` generates W20-W35; both predate the current 40-wheel corpus and neither is in `run_all.py`. `show_work.py` writes its 22 netlists into `examples/`, while `test_proposals.py` keeps the gate copy in a temporary directory. The legacy `test_applications.py` uses numpy floats; it is read as the item's own historical validation, not as a D7 exact path for this tree.
* **What this round does not take.** No package code, tool, route, test pin or stored measurement changes. The folder is evidence about the supplied compiler and about what the GLM already does not support; it adds no new answering path. A later round that wants the fixture or the direct-question list on a GLM path can use this reading as its source, but no such wiring is claimed here.

### 17.4 Marks and integrity (T4)

| Mark | Result | Evidence |
|---|---|---|
| T1 | met | all 35 files listed with line counts and roles; 0 unclassified |
| T2 | met | all 29 `test_*.py` files named; helper/generator/fixture files separated; 27-suite gate and 2 legacy exclusions recorded |
| T3 | met | 13-question fixture, 5 direct queries, 8 sourced GLM gaps, 6 scalar probes, two overmatch findings and the live target boundary recorded; no new path claimed |
| T4 | met | supplied snapshot unchanged (343 files, 4,824,833 bytes, SHA-256 `71094ca3ba14a000c317bfef30bcb64f564692c22f13f7b706c294690e3414d2`, the same as `CENT_UNREAD_FOLDERS_STUDY` §8.5); register row `tests/` is `taken`; manifest, `WORK.yaml`, `STATUS.md` and the task card checks updated; no held check, retake or Lean build ran |

*Last altered 2 January 2027 (Phase 621 measurement: §17 reads all 35 supplied `cent_compiler_v12/tests` files; T1-T4 met; register row moves `tests/` to taken; supplied bytes unchanged).*

## The folders, one at a time


The register D23 asks for: one row per folder of the supplied item,
what it holds, and its verdict. `named` means the study names the
folder and does not read it; `unread` means the study does not name
it at all. Neither is a reading, and the census counts both.


| folder | what it holds | verdict |
|---|---|---|
| `applications/` | 23 markdown files | no code |
| `artifacts/` | one PNG | no code |
| `cent_compiler/` | 76 files: 75 Python (47,658 lines) and one HTML, the compiler; the design solver's core, the certified enclosure core, the log-domain device budget, the route layer with its typed graphs, the axiom graph with the discovery front end, the machine template with its time domain, the reference netlist with the declared fabrication geometry, and the continuous device models with their adaptive integration and Lipschitz certificates are taken (§8 to §15), the other layers are named as future work | taken in §8, §9, §10, §11, §12, §13, §14 and §15 |
| `docs/` | 64 files: 42 top-level markdown, 12 in three subfolders, 6 JSON, 4 Python; the class map of `LEECH_ISOMORPHISM.md` is taken and its corpus figures are reproduced, 34 documents are named as not read | taken in §7 |
| `examples/` | 90 files: 49 JSON, 23 `.cir` circuits, 17 markdown | no code |
| `patches/` | 3 patch files and a note | taken in §16 |
| `review/` | one Python file | taken in §16 |
| `tests/` | 35 files: 34 Python; 29 test suites, 5 helper or generator scripts and one JSON fixture, read in §17 (27 gate suites, 1,061 checks recorded in `CENT_OPEN_PARTS_STUDY.md`) | taken in §17 (owner direction 2 January 2027, D-036) |
| `tools/` | one Python file | taken in §16 |
| `wheels/` | 41 JSON wheel tables, the fifteen cent wheels | taken |

*Last altered 21 December 2026 (owner direction, `WORK.yaml` D-020: folder `tests/` is left aside as named; the GLM holds its own tests once the module is in place and the queue moves on to development; no supplied byte changed).*

*Last altered 20 December 2026 (Phase 417: §16 reads `patches/`, `review/` and `tools/`; the three register rows move from unread to taken).*

*Last altered 13 December 2026 (D23: the folder register -- every folder of the supplied item, with what it holds and its verdict).*

*Last altered 13 December 2026 (Phase 259: §7, the folder `docs/` read by the system its documents name, the 24-bit class map of `LEECH_ISOMORPHISM.md`; the machine already holds the map in `substrate/leech2`, so the round audits the note's statement on the tree's own basis, marks X1 to X4 met, and records the corpus figures as not run).*

*Last altered 14 December 2026 (Phase 269: §15, `device.py`'s dynamic bindings with `dynamics.py` taken -- the two declared rows, the step-doubling controller, the grid bisection of the log-node equation, the closed-form quadratic backward-Euler step, the two forward-invariant boxes, the row-sum Lipschitz bounds with their exact subdivision, the stability certificates and the global error envelope with its certified and conditional paths, marks DY1 to DY6 declared before the take and met, with the item's route solver and its sampled loop named; the finding is that the certified local term over the whole state box gives envelopes of `10^9` V and `10^19` V, so both global error rows are gaps and are recorded as such).*

*Last altered 14 December 2026 (Phase 268: §14, `physical.py` with `fabrication.py` taken -- the reference netlist with its exact part values and decimal deck, the stage floorplan, and the declared millimetre geometry with its stackup, fixed escape/bus router, lumped parasitics, single-node junction temperature and independent design-rule check, marks PC1 to PC5 declared before the take and met, with the item's design solver, device-law checks, vendor footprints and optimiser named; the load-boundary correction is recorded in §13 as mark FL1, so a fluid load reads as `fluidics` and never as `mechanical`; and the D7/D9 float and XOR inventories were repaired to pass again).*

*Last altered 14 December 2026 (Phase 267: §13, `machine.py` with `dynamics.py` taken -- the whole-machine template with its nine roles and named gaps, the core grade chosen by the tree's own enclosure widths, the exact clocked loop and the certified square-root transient, marks MB1 to MB5 declared before the take and met, with the transfer engine, the continuous device-law models and the netlist emitter named; and §12's square-root route row is now a real run through `run_enclosure_route`, so the note on the AB5 hand-off is gone).*

*Last altered 14 December 2026 (Phase 266: §12, `axiom_graph.py` with `discovery.py` taken -- the flattened typed graph over the tree's thirty-nine declared wheels and the discovery front end, marks AC1 to AC5 declared before the take and met, with the item's derivation, grounding, substrate, packing and transfer layers named and the tree's 15-wheel note corrected to 39).*

*Last altered 13 December 2026 (Phase 265: §11, `assembly.py` with `typed_graph.py` taken -- the exact delta-sigma loop, a six-defect topology audit and the typed graph, marks AB1 to AB5 declared before the take and met, with the item's sixteen other routes named).*

*Last altered 13 December 2026 (Phase 263: §10, the first device binding taken -- `bind_log_domain_sqrt`'s eight-term error budget computed on the enclosures and reproducing the item's eight printed totals, marks AA1 to AA4 met, with `assembly.py` named next).*

*Last altered 13 December 2026 (Phase 262: §9, the exact core under the design solver taken -- `interval.py`'s certified rational enclosures for sqrt, exp, log and pi, marks Z1 to Z4 met, with the three device bindings named as the next round on a proved base).*

*Last altered 13 December 2026 (Phase 261: §8, the folder `cent_compiler/` surveyed -- 75 modules and 47,658 lines, its design test 60 of 60 in place -- and the design solver's exact decision core taken as marks Y1 to Y5, with the device bindings, assembly, axiom graph, machines, dynamics and physical layers named as future work).*

*Last altered 13 December 2026 (Phase 260: `MOVE_CORPUS.md` and `LEECH_STUDY_AUDIT.md` read; the item's 80,361 moves, 63,257 class words, rank 24 and one zero-class move are reproduced from the study's own library archive on the machine's own basis, and the 15 is named as occurrences, not distinct moves).*

*Last altered 2 January 2027 (Phase 621 pre-registration: §17 declares the reading of the supplied folder `cent_compiler_v12/tests` before any test file is read; D-036 sets aside D-020 for this read; no supplied byte changed).*
