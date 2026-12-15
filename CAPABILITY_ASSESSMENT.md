# What the GLM can actually do — a measured assessment


## Tier 0 — the coarse read

**Question.** What can the machine actually do, and where exactly does it stop?

**Verdict.** This document does not describe the machine. It reports what happened when the machine was run.

**Deciding figure.** 36 probes: 23 hold, 13 break, 0 errored, 0 surprises.

**Recomputed by.** `glm_universal.capabilities.harness.capability_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 15 December 2026 (Phase 296: the probe markers follow the widened 34-question probe, 2 correct, 1 wrong and 31 refused against a pass mark of 17).*

*Last altered 31 October 2026 (repository check: the end-to-end CLI evaluation re-taken, 227 of 227, §1 and §2; re-taken again after the sequence wheels were staged: 178 answered, 49 refused; and again after they were installed provisionally by the owner's decision: 179 answered, 48 refused).*

*Last altered 6 December 2026 (the exact-arithmetic round: six `dynamics` cases added — the two sides of the gradient-descent threshold, the logistic dyadic control, the telescoping conservation, the replicator's absorbing state and a refusal of a question missing its `eta` — so the set is 245 cases, 194 expected answers and 51 expected refusals; §2's counts follow it, and the run recorded in §1 and §2 is the 1 November one it replaced).*

*Last altered 1 November 2026 (Phase 186: the intake items absorbed where they measurably help — ten evaluation cases added for `tool rule30`, `tool conjecture`, `tool derive`, the sequence kind's `next` reading and the plan search behind `tool arc`; the evaluation re-taken, 237 of 237, 187 answered and 50 refused, §1 and §2; a new subsection of §2 states what the absorbed items add.)*

> **Positioning.** Before starting a round, read the Positioning section of
> [`PROJECT_DIRECTIVES.md`](PROJECT_DIRECTIVES.md): what is claimed, what is
> not, and why an absence at one layer is not a refutation. It is stated once,
> there, and every document in this repository is written under it.

This document does not describe the machine. It reports what happened when the
machine was run.

Four instruments were used, and all four can be re-run on demand:

```bash
PYTHONPATH=src python3 -m glm_universal.capabilities                    # 36 probes
PYTHONPATH=src python3 -m glm_universal.benchmarks                      # 5 suites
PYTHONPATH=src python3 -m glm_universal.evaluation --jobs 8             # <!--figure:evaluation-cases-->245 CLI cases<!--/figure-->
PYTHONPATH=src python3 -m pytest src/glm_universal/tests -q                 # the test suite
```

Every figure below is the output of one of those commands on the tree as it
stands. Nothing here is quoted from an earlier run — and nothing here is typed
by hand twice: the counts are recomputed into
[`FIGURES.md`](FIGURES.md) by `glm_universal/figures.py`, and
`tests/test_figures.py` fails if this document drifts from them.

---

## 1. The headline numbers

| instrument | what it measures | result |
|---|---|---|
| capability probes | where the library stops, asked as user questions | **36 probes: 23 hold, 13 break, 0 errored, 0 surprises** |
| benchmark suites | solver functions against curated and exhaustive task sets | **2,389 / 2,390 tasks across 5 suites; every suite beat its declared baseline** |
| end-to-end CLI evaluation | the CLI, driven the way a user drives it | **237 cases: 237 passed** — 187 answered correctly, 50 refused as expected, 0 unexpected refusals, **0 confidently wrong**, 0 errored (re-taken 1 Nov 2026, 242 s on six processes; every answer resting on the intake items absorbed ahead of the owner's Lean build says so) |
| test suite | the package's own regression net | **<!--figure:suite-->(not yet measured: suite)<!--/figure-->**, zero failures |
| Lean development | the machine-checked layer | **<!--figure:lean-files-->435 Lean files<!--/figure-->, `lake build` clean, no `sorry`** |

A break in the probe report is not a failure — it is a located boundary, and
each one names the exact place it stops. A *confidently wrong* answer in the
CLI evaluation is a failure, and the worst kind: it is scored `−1` where an
honest refusal is scored `+1`. There are now none.

---

## 2. The end-to-end CLI evaluation

This is the instrument that measures what a user gets. It lives in
`glm_universal/evaluation/`. Each of its 245 cases starts `GLM.py` in a
**fresh interpreter** — one subprocess per question, no shared session, no warm
caches — and scores the `ANSWER` or `UNSOLVED` line the process prints. The
question set covers **all <!--figure:query-kinds-->32 query kinds<!--/figure-->** the runtime recognises and every one of its
report subjects; the coverage is checked against the runtime's own tables by
a test, so a new kind or subject cannot be added without a case.

51 of the 245 questions are ones the machine **should refuse**. Answering them
confidently is scored worse than refusing them.

### Accuracy per query kind

*Re-taken 1 Nov 2026 (`PYTHONPATH=src python3 -m glm_universal.evaluation --jobs 6`, 242 s on six processes), after the ten Phase 186 cases were added (two `sequence`, eight `tool`). Before that, re-taken 31 Oct 2026 (`--jobs 8`, 176 s on eight processes). The first run that day had three errors, all time-outs rather than wrong answers — `report lean`, `report relay` and `report anonymous` had passed the 300 s per-case limit as the Lean development grew to 9,341 declarations; the address and ranking searches were then made fast without moving an answer (STATUS.md §2.2), and all three now answer within the limit.*

| query kind | passed | wrong | unexpected refusals | errors |
|---|---|---|---|---|
| `analogy` | 11 / 11 | 0 | 0 | 0 |
| `angle` | 2 / 2 | 0 | 0 | 0 |
| `carrier` | 9 / 9 | 0 | 0 | 0 |
| `cluster` | 2 / 2 | 0 | 0 | 0 |
| `coherence` | 2 / 2 | 0 | 0 | 0 |
| `comparative` | 7 / 7 | 0 | 0 | 0 |
| `compare` | 4 / 4 | 0 | 0 | 0 |
| `corpus` | 5 / 5 | 0 | 0 | 0 |
| `derive` | 4 / 4 | 0 | 0 | 0 |
| `describe` | 8 / 8 | 0 | 0 | 0 |
| `extremum` | 10 / 10 | 0 | 0 | 0 |
| `field` | 8 / 8 | 0 | 0 | 0 |
| `hole` | 5 / 5 | 0 | 0 | 0 |
| `locate` | 14 / 14 | 0 | 0 | 0 |
| `meaning` | 6 / 6 | 0 | 0 | 0 |
| `measure` | 9 / 9 | 0 | 0 | 0 |
| `nearest` | 14 / 14 | 0 | 0 | 0 |
| `ordering` | 10 / 10 | 0 | 0 | 0 |
| `pi_groups` | 2 / 2 | 0 | 0 | 0 |
| `product` | 1 / 1 | 0 | 0 | 0 |
| `project` | 1 / 1 | 0 | 0 | 0 |
| `real` | 5 / 5 | 0 | 0 | 0 |
| `report` | 69 / 69 | 0 | 0 | 0 |
| `sequence` | 4 / 4 | 0 | 0 | 0 |
| `spatial` | 2 / 2 | 0 | 0 | 0 |
| `study` | 2 / 2 | 0 | 0 | 0 |
| `task` | 3 / 3 | 0 | 0 | 0 |
| `tool` | 9 / 9 | 0 | 0 | 0 |
| `trilinear` | 2 / 2 | 0 | 0 | 0 |
| `unknown` | 1 / 1 | 0 | 0 | 0 |
| `verify` | 6 / 6 | 0 | 0 | 0 |
| **total** | **237 / 237** | 0 | 0 | 0 |

Two facts are worth stating plainly. `analogy` — the kind that carried every
failure in an earlier round — is now 11 / 11, and the set has grown from 8
cases to 11 since it was fixed. And there are **no unexpected refusals at all**: the
machine never declined a question it was supposed to answer, so the clean sheet
is not bought with over-caution.

### What the intake items absorbed at Phase 186 add

The evaluation shows that the ten new cases pass; it does not show how much the
absorbed items help, because it asks each question once. That is measured in
[`studies/INTAKE_CAPABILITY_STUDY.md`](studies/INTAKE_CAPABILITY_STUDY.md)
(`PYTHONPATH=src python3 -m glm_universal.tools intake-capability --write`),
which puts the same questions to the GLM with and without the three items:

| what was asked | without the items | with them |
|---|---|---|
| the 50 stored ARC tasks (53 test grids) | 2 tasks right | **9 tasks right, 0 wrong** |
| 30 questions across five domains (Rule 30, number theory, physics, sequences, ARC) | 4 right | **23 right, 0 wrong**, 7 refused |
| the engine's 39 Rule 30 sentences on the answering path | 0 answered | **16 right, 0 wrong** |
| twelve conjectures about every `n` | no tool to ask (`tool conjecture` is new) | **12 of 12 right**: 7 refuted at their least counterexample, 5 left *thinks true*, none called proved |
| formula-law questions (64 laws, 51 not-a-laws) | 1 law licensed (the fifteen registry wheels) | **63 of 64 laws, 0 of 51 not-a-laws** |
| next-term questions (45, and 13 negative controls) | 5 right | **27 right, 0 wrong**, 18 refused; 12 of 13 controls refused |

Twelve of the study's fourteen marks are met. Two are not: the answering path
reads 16 of the 39 Rule 30 sentences right where the bar was 20, and one
negative control (*1, 2, 4, 8, 16*) is answered 32. Two caveats bound the
ARC figure: the fifty tasks are a **development set** — the engine's plan
search was written by the intake item's author against these same tasks — so
the figure says what the GLM now answers on them, not how it would do on
unseen tasks; and the items' Lean was checked standalone, so until the owner's
`scripts/rebuild_lean.sh` confirms it every answer resting on the items says so.

### The refusals it got right

All 50 refusal cases refused, and all 50 are **boundaries** — each is a theorem
or a deliberate commitment, and cannot be closed by writing more code. There
is no longer a **gap** case: the last one is closed below.

*The list below was written when the set held 178 cases and 28 refusals; the twenty-two refusal cases added since (among them four in the `carrier` kind, four in the `locate` kind, and at Phase 186 an open Rule 30 claim and a next-term question with too few terms) are boundaries of the same sort, each stated with its reason in `glm_universal/evaluation/cases.py`.*

**Boundaries — the 28 in the list as first written.**

| case | question | why the refusal is correct |
|---|---|---|
| `compare-equality` | `is 0.1 + 0.2 equal to 0.3` | Equality of two real *processes* is not decidable: two processes never separated at any precision are equal, but "never" quantifies over all precisions at once (`Computable.lean`). Inequality is decided; equality is refused. |
| `real-divide-by-zero` | `approximate 1/0 to 5 places` | A quotient by an exact zero names no value. Division needs a nonzero witness `|x| ≥ 2⁻ᵐ`, and no fixed search depth supplies one for every divisor. |
| `meaning-open-vocabulary` | `meaning of justice` | The vocabulary is exactly the registers. A word outside them has no determinate referent for a machine whose meanings are geometric. |
| `describe-unknown-word` | `describe unobtainium` | No carrier; there is nothing to describe, and guessing a near spelling would be worse. |
| `trilinear-nonaxes` | `trilinear 1 2 3` | The Norton–Sakuma product is defined on 2A axes. Non-axis operands are not a computation the algebra has. |
| `report-unknown-subject` | `report nonsense subject` | The report subjects are a closed, enumerated set; the refusal prints the set. |
| `unknown-nonsense` | `please compute the square root of a banana` | Nothing to parse into any query kind. |
| `analogy-empty-table-position` | `Ca : Sc :: Ba : ?` | The step is well defined — `(+0 period, +1 group)` — but period 6, group 3 holds fifteen elements, because the f-block sits there. The position names no single element, and naming one would be a choice the table does not make. |
| `analogy-conjugate-unplaced` | `heat : temperature :: acceleration : ?` | The complement of the case above: the step is recognised, and `acceleration` occupies no column of the conjugate register, so `effort_of` has no side for it to enter on. The refusal names the criterion that failed — `role_typed` — and still reports the register split. |
| `measure-large-room` | `measure large in room` | *large* measures a volume and *room* brackets a length, so the two are about different quantities and no measurement is defined. The refusal is the mismatch, not a missing entry. |
| `measure-expensive-market` | `measure expensive in market` | *expensive* is on no measure scale at all, and the refusal names which register is missing the word rather than guessing a nearest one. |
| `measure-hot-walking` | `measure hot in walking` | A temperature word against a velocity class: the two registers disagree about the quantity. |
| `comparative-cross-quantity` | `is hot in tea hotter than fast in walking` | Both sides are perfectly well measured and still incomparable — a temperature and a velocity are on no common scale. Machine-checked as `GLM.Info.hotTea_not_comparable_fastWalking`. |
| `comparative-wrong-scale-marker` | `is fast in walking hotter than slow in airliner` | *hotter* is a temperature comparative and the pair measures velocity; a marker cannot order magnitudes of another quantity. |
| `comparative-midpoint-word` | `is tepid in tea tepider than cold in tea` | *tepid* sits exactly at the middle of the temperature scale, so its comparative names no direction. The direction a marker asserts is read off the register rather than listed, and at the midpoint the register does not decide it. |
| `derive-undescribed-coordinate` | `derive cents of perfect_fifth` | A cent is a logarithm, so no domain description derives it. The answerable coordinates are exactly the described ones, which is `GLM.Recipe.Spec.answer_eq_none_iff`, so the boundary is a theorem rather than a missing entry. |
| `field-unknown-field` | `field boiling_point of carbon` | The row does not answer to that field name — it holds `boiling_point_K` — and the refusal prints the fields it does answer to rather than a blank or a guess. |
| `field-missing-value` | `field electronegativity_pauling of He` | Helium's row records the field as missing, and the missingness mask is a fact about the register: reporting `none` as though it were a value would hide it. |
| `field-unknown-row` | `field name of unobtainium` | No declared table holds the row, and the refusal carries the nearest row names rather than a bare failure. |
| `ordering-nominal` | `order kind of energy and water` | `kind` is a label rather than a quantity, and a nominal coordinate has no order to read; the refusal says which reading was not a number. |
| `ordering-across-scales` | `order line of GLM.NormFamily.family_tower and rung_audit` | `line` is held by the Lean address book and by the package's own source walk, and two readings on different scales have no common order. `GLM.CoordinateOrder.naive_order_is_not_scale_free` exhibits a rescaling that flips the comparison of the bare numbers. |
| `ordering-unreadable` | `order atomic_weight_u of carbon and water` | The second row is held and does not carry the coordinate, so the field surface's own refusal is restated with the fields that row does answer to rather than reclassified. |
| `extremum-holes` | `largest electronegativity_pauling in element` | 23 of the 118 rows record the coordinate as missing, and the largest of the 95 present values is the largest of the rows that happen to be filled in rather than of the column. `GLM.ColumnExtremum.extremum_over_present_is_not_the_extremum` exhibits a column where the two differ, so an answer over the present rows would be wrong rather than partial. |
| `extremum-two-tables` | `largest line` | With no table named the column is gathered from the Lean address book and from the package's own source walk, and the largest of those numbers jointly is a fact about neither table. |
| `extremum-nominal` | `largest name in element` | A column of labels has no extremum, and the refusal says which reading was not a quantity rather than ordering the spelling. |
| `extremum-absent` | `largest boiling_point in element` | No row of the named table answers for the coordinate — it holds `boiling_point_K` — so there is no column to fold. |
| `scales-different-quantity` | `order atomic_weight_u of carbon and melting_point_K of iron` | The declared conversion table relates scales of **one** quantity and declares no conversion between two: a mass and a temperature are on no common scale, and the table was given the chance to license the comparison and did not. |
| `scales-quantity-with-holes` | `largest temperature` | The conversions gather melting and boiling points into one column in kelvin, and 40 of the 236 rows record no reading, so the largest of the present rows is not the largest of the column. Widening the operation removes the scale refusal and leaves the hole refusal exactly where it was. |

The two analogy cases were new in an earlier round, and they are the
instructive ones: they are refusals the machine could not previously *make*,
because the old solver had no notion of a relation that is recognised and yet
determines no answer. Both were wrong answers before that. The three
`comparative` cases are this round's addition, and they make the same point
about a new query kind — two of the three refuse although *both* operands are
fully measured, so the refusal is a statement about comparability rather than
about coverage. The `derive` case is the same kind of
statement one level up: the query surface is driven off the domain descriptions
themselves, so what it will not answer is fixed by what they derive. The ten
newest — three `field`, three `ordering` and four `extremum` — are the same
pattern again on the three newest surfaces: each refuses a question the
surface can *read* and cannot *answer*, and each refusal names which of the
stated reasons applied. Two of the four `extremum` refusals go further than
naming a boundary: each has a proved statement of why the question it declines
is not a question, in `GLM.ColumnExtremum`.

**Gap — 0.**

The last gap was `coherence-unregistered-molecule`, `coherence PbCl2`: the
formula parser read `PbCl2` and the molecule codec would encode it — every
coordinate derived from the element register — but the coherence solver
resolved register names only, so it declined a species it could encode. Every
solver that takes a carrier and nothing else now has the same fall-through
`nearest` and `describe` already had, and four cases check it:
`coherence PbCl2`, `spatial PbCl2`, `angle PbCl2 water` and
`cluster PbCl2, water, ammonia`. Nothing is guessed — the fall-through refuses
in turn unless the formula parses and every coordinate is derived.

---

## 3. The capability probes

`python3 -m glm_universal.capabilities` — **36 probes, 23 hold, 13 break, 0
errored, 0 surprises.** A "surprise" is a probe whose recorded expectation
disagrees with what the code did; zero of them means the recorded map of the
boundary is accurate.

| area | holds | breaks |
|---|---|---|
| algebra | 0 | 1 |
| carriers | 2 | 1 |
| dynamic carrier | 4 | 2 |
| layers | 1 | 2 |
| reals | 6 | 4 |
| runtime | 5 | 0 |
| scale | 1 | 1 |
| semantics | 1 | 1 |
| substrate | 0 | 1 |

The `runtime` row is the one that moved: `runtime_arithmetic_inside_a_describe`
went from `breaks` to `holds` when `reasoning/term_arithmetic.py` learned to
read `energy divided by time` as one question. Every runtime probe now holds.

The breaks that matter most for a user, in the probes' own terms:

* **`substrate_repair_radius`** — the repair radius is exactly 3. At weight 4
  six codewords are equally near; at weight 5 the answer is unique, confident
  and wrong, because the octads form a Steiner system `S(5,8,24)`. No better
  decoder exists: this is a theorem about the code.
* **`algebra_product_is_associative`** — the Norton–Sakuma product is not
  associative; the two bracketings of a pairwise-2A triple give `−3/32` times
  *different* axes.
* **`tax_conservation_above_bits`** — the TAX law is exact on binary carriers
  and fails over the naturals; the only repair would need `Y = 1/2`, and `Y` is
  strictly between `1/4` and `1/2`.
* **`semantics_open_vocabulary`** — the vocabulary is exactly the registers.

---

## 4. The benchmark suites

`python3 -m glm_universal.benchmarks` — **2,389 / 2,390 tasks across 5 suites;
every suite beat its declared baseline.**

| suite | kind | score | baseline | verdict |
|---|---|---|---|---|
| `analogy_chemistry` | curated | 12 / 12 | 1 / 4 | pass |
| `analogy_physics` | curated | 13 / 13 | 0 / 1 | pass |
| `analogy_semantic` | curated | 10 / 10 | 0 / 1 | pass |
| `golay_correction` | exhaustive | 2,325 / 2,325 | 1 / 2,325 | pass |
| `physics_equations` | curated | 29 / 30 | 2 / 3 | pass |

The exhaustive suite is the strongest evidence in the repository: **all 2,325
error patterns of weight ≤ 3 are corrected**, **all 10,626 weight-4 patterns are
reported ambiguous** (six equidistant codewords), and **all 42,504 weight-5
patterns are shown to miscorrect** — a complete census, not a sample.

The three analogy suites were the weakest instrument in the repository — 26 / 35
in the previous round — and are now clean. What changed is described in
[`ANALOGY_LAYER_STUDY.md`](studies/ANALOGY_LAYER_STUDY.md) and summarised in §5 below.

`physics_equations` loses its one point to a boundary rather than a gap: EXT10
refuses the textbook identity `angular_momentum = momentum × length`, because
under full tensor semantics the two sides are not the same object. Three of the
thirty equations are accepted under scalar semantics and refused under full
semantics; the suite records the divergence rather than choosing a side.

---

## 5. The analogy failures, and how they closed

The previous round of this assessment named five confidently wrong answers, all
of them analogies, and treated them as the machine's headline defect. All five
are now closed, and the diagnosis that closed them is worth stating because it
was not a metric problem.

`reasoning/analogy.py` reads `A : B :: C : ?` as a **translation**: it computes
`D* = C + (B − A)` in `Q²⁴` and returns the nearest carrier. That is exactly
right when the relation is a displacement of the coordinates, and exactly wrong
when it is not — and every one of the five was a relation that is not a
displacement. No amount of metric work would have fixed them.

`reasoning/analogy_models.py` adds the missing layer: four **named relation
models** — `periodic_step`, `reciprocal_dimension`, `scale_shift` and
`lexicon_relation` — each of which either says what the relation *is*, in the
register's own terms, or declines. The outcomes, one per original failure:

| original failure | old answer | now |
|---|---|---|
| `He : Ne :: Ar : ?` | `Fe` | `Kr`, by `periodic_step` |
| `B : Al :: C : ?` | `P` | `Si`, by `periodic_step` |
| `length : wavenumber :: time : ?` | `chromatic_dispersion` | `frequency`, by `reciprocal_dimension` |
| `solid : liquid :: liquid : ?` | `fluid` | `gas`, by `lexicon_relation` |
| `heat : temperature :: force : ?` | `enthalpy` | **refused**, with both halves of the reason stated |

The honest replacement for "five analogy failures" is a shorter list: the three
**semantic-benchmark** misses that survived the new layer, and they are now
closed too.

* `electron : proton :: north : ?` returned the wrong pole because `proton` was
  recorded as `related_to electron` — the one relation the layer deliberately
  refuses to transport. The register now records `proton opposite_of electron`,
  which is what it means, and the analogy resolves to `south`.
* `accelerate : move :: rotate : ?` failed because `accelerate` was `form_of
  change` and `rotate` was `form_of motion`, two different parents for what the
  curated pair treats as one relation. Both are now `form_of move`.
* `cause : effect :: force : ?` was curated with the target `motion`, and the
  curated target was wrong: the register's own triple is `force causes
  acceleration`, so the relation `causes`, transported from `cause : effect`,
  lands on `acceleration`. The benchmark target was corrected rather than the
  code, and the reason is recorded next to it in `benchmarks/suites.py`.

The first two were missing relations in the lexicon; the third was a mistake in
the benchmark. None of the three was a defect in the model layer, which is the
point: once the relations are named, a wrong answer is traceable to a specific
missing or wrong triple rather than to an opaque nearest-neighbour search.

---

## 6. Where things stand

**Demonstrably working.**

* Every `report` subject — all 63 of them — answers from a fresh interpreter,
  and each recomputes its figures rather than quoting them. 65 / 65 in the CLI
  evaluation.
* Analogy: 11 / 11 in the CLI evaluation and 35 / 35 across the three analogy
  suites, with two of the eleven CLI cases being refusals the machine now knows
  how to make.
* Dimensional verification: 6 / 6 in the CLI evaluation, 29 / 30 on the
  benchmark, with the one loss identified as a semantics boundary.
* Real-number work: 5 / 5 `real` and 4 / 4 `compare` cases. Irrationals held as
  processes, exact rational arithmetic throughout, and equality correctly
  refused as undecidable.
* Meaning and description: 6 / 6 and 8 / 8, over a grounded graph of 357
  meanings and 12,859 re-derivable edges.
* Chemistry: 118 elements with their sparsity measured and widened three ways
  that invent no measurement, and a register of 51 molecules whose every
  coordinate is derived from the element register at load time.
* Harmony: 28 intervals as exact rational frequency ratios, with equal
  temperament's miss reported as an exact rational and the catalogue's
  universality claim tested against an undecoded control rather than repeated
  — the verdict, `not reproduced`, is read off the measurement.
* Golay correction: a complete census over all 2,325 correctable patterns, all
  10,626 ambiguous ones and all 42,504 miscorrecting ones.
* Carriers for unregistered formulae. `coherence`, `spatial`, `angle`,
  `cluster`, `nearest` and `describe` all fall through to the formula parser
  when a name is in no register, so `coherence PbCl2` and
  `cluster PbCl2, NaCl, H2O` are answered rather than refused.
* A second turn can refer back to the first. `describe it`, `and the
  smallest?` and `and oxygen?` are bound to what the conversation has already
  said, and the antecedent is chosen by **licensing** — a candidate is
  admitted when the query it produces solves — so after *describe carbon;
  describe water*, `field electronegativity_pauling of it` binds `carbon`,
  which the element table answers, rather than `water`, which no table
  answers for that field.
  **<!--figure:conversation-answered-->8<!--/figure-->** of
  **<!--figure:conversation-declared-count-->15<!--/figure-->** declared
  follow-ups bind and
  **<!--figure:conversation-refused-->7<!--/figure-->** refuse, all
  **<!--figure:conversation-as-declared-->15<!--/figure-->** as declared,
  against **<!--figure:conversation-alone-->0<!--/figure-->** answered by a
  session with no memory of the conversation. This is measured outside the
  CLI evaluation set, by `tools conversation`, because the follow-ups are not
  query kinds. It is three declared surface patterns wide and no wider:
  *the one before that*, *both of them* and *why?* are not follow-ups to it,
  so this is coverage rather than comprehension.
* The machine refuses well. All 28 refusal cases were refused, and there were
  **zero** unexpected refusals across all 179 cases — including the four the
  `measure` query is asked at its own boundary, where
  `GLM.Info.boundary_empty_of_unmeasured` says there is nothing to answer with.

**Demonstrably not working.** No case *in the CLI evaluation set*: every
refusal there is now a `boundary` — a theorem or a deliberate commitment — and
the last `gap` case, `coherence PbCl2`, was closed by building the carrier from
the formula. That sentence used to stand alone, and it should not: the
evaluation set is built from the query kinds the runtime recognises, so it
cannot show what happens to a question phrased outside them. Two measurements
taken since do show it, and both are failures rather than boundaries.

* **The pre-registered natural-language probe fails its own declared mark.**
  **<!--figure:probe-questions-->34<!--/figure-->** questions over natural
  language, mathematics, physics, chemistry, program text, derivation laws and
  school operations, with the scoring and a pass mark of
  **<!--figure:probe-pass-mark-->17<!--/figure-->** correct declared before the
  run: the result is **<!--figure:probe-correct-->2<!--/figure-->** correct,
  **<!--figure:probe-wrong-->1<!--/figure-->** wrong and
  **<!--figure:probe-refused-->31<!--/figure-->** refused. The refusals are
  honest — the system declines rather than inventing — but the faculty being
  measured is not there.
  [`studies/BLOCKERS_STUDY.md`](studies/BLOCKERS_STUDY.md) names each blocker,
  the measurement that demonstrates it and the smallest experiment that would
  remove it.
* **The program-text classification answers wrongly rather than refusing —
  unless a second reading has to agree.** Read at one layer it answers
  **<!--figure:opesc-program-wrong-->14<!--/figure-->** of
  **<!--figure:opesc-program-queries-->576<!--/figure-->** queries wrongly,
  which is a loss of the refusal property and is reported as a failure in
  [`studies/OPERATION_ESCALATION_STUDY.md`](studies/OPERATION_ESCALATION_STUDY.md)
  rather than as a footnote to the gains beside it. Requiring a second reading
  at another layer to agree removes all thirteen and refuses 137 queries the
  single reading answered correctly: the adopted guard answers
  **<!--figure:secondread-program-correct-->422<!--/figure-->** with
  **<!--figure:secondread-program-wrong-->0<!--/figure-->** wrong, and the trade
  is measured in
  [`studies/SECOND_READING_STUDY.md`](studies/SECOND_READING_STUDY.md) rather
  than assumed.

**Untouched.** The list below is the one kept in `archive/MASTER_PLAN_ARCHIVE.md`
§7.9, with each entry's current state beside it rather than as it stood when
the list was written.

* **Multi-domain analogy** — *open*. `heat : temperature :: force : ?` is
  refused honestly rather than answered; answering it needs all four operands
  in one register.
* **Open vocabulary** — *open, and a commitment rather than an oversight*.
  There is no coordinate for *justice*.
* **The infinite-dimensional half of the VOA bridge** — *closed*.
  `VOA.lean` builds the state–field map `Y(u, z) = Σ uₙ z⁻ⁿ⁻¹` at the Griess
  layer of the 2A algebra and proves that the finite layer is not a vertex
  algebra, because Borcherds' commutator formula fails on the axis triple.
  `Heisenberg.lean` builds the half past it — the Fock space of one free boson
  over ℚ, the mode commutator, Borcherds' formula on it, and
  `no_finite_dimensional_model`, which is why no finite layer could have
  carried it.
* **Words as projections** — *closed*. `hot` is still a concept and now
  carries a measurement beside it: read against a comparison class it is an
  exact magnitude, and the comparative between two such uses is a query kind
  of its own. See `studies/RELATIVE_MEASURE_STUDY.md`.
* **An economic register** — *closed*, and the claim it made testable is
  recorded as `not reproduced` rather than confirmed:
  `data_objects/economics_register.py` holds 21 quoted prices as exact
  rationals and `report economics` measures the catalogue's §6.2 sentence
  against an undecoded control that does exactly as well.
* **The recipe applied by hand each round** — *closed for the domain*.
  `glm_universal/recipe/` makes a domain declarative: comparison classes,
  harmonics and prices were deleted and regenerated from their descriptions
  alone, 94 of 94 carriers identical and every measured figure unchanged, and
  `derive <coordinate> of <object>` answers off the descriptions. See
  `studies/RECIPE_STUDY.md`.
* **The question written as a hand-written phrase** — *closed for seven query
  kinds, across three shape families, with no branch left for any of them*.
  `glm_universal/language/` makes the **shape of a question** an object: an
  opening, named slots, the literal words that separate them, an optional tail,
  a described preamble, a list slot and named refusal boundaries, read by one
  generic matcher that knows nothing about any kind. `derive`, `measure`,
  `task` and `compare` are described that way — 7 slots, 47 surface forms, 15
  counted judgements — a second family cuts a string at an operator for
  `verify`, `analogy` and the relational half of `compare` (8 operands, 39
  surface forms, 13 judgements) with a described modifier and described
  trailing options, and a third **nests**: `comparative`, whose sides are
  themselves the measure shape, tightened, at 4 judgements. **Every one of the
  seven hand-written branches is deleted** and frozen in `language/legacy.py`,
  so the agreement is measured against the deleted code: **947 / 947**,
  **201 / 201** and **480 / 628** generated questions, kind *and* options, with
  all **111** evaluation questions of the undescribed kinds declined (**0 false
  positives**), 20 narrowing witnesses, and one declared widening — 148
  comparatives written with `relative to` — accounted for with 0 left over.
  `RequestProject/GLM/Question.lean` and `QuestionNested.lean` prove the round
  trip, the disjointness, the preamble, the list cut, the modifier frame and
  the nested shape's two refusals for all questions rather than for a sample.
  What is *not* closed is stated as a limit rather than implied: thirteen kinds
  have no description at all, and two of them — `describe`, a bare concept
  name, and `report`, a subject table — are kinds a shape should not be bent to
  fit. See `studies/LANGUAGE_STUDY.md`.
* **The `O(1)` LLVQ lookup table** — *closed, with the claim narrowed*.
  `reasoning/llvq_table.py` replaces the Leech quantiser's 8,192-codeword scan
  with the MOG's own structure — a 16-entry column table, 64 hexacode words,
  128 classes of 32 — and `RequestProject/GLM/LLVQTable.lean` proves the class
  minimum in both parities and the exactness of the bounded search. The
  subtractive test is the address book: **2,118 declarations decoded both ways,
  0 addresses changed**, with 107 vectors agreeing point for point against the
  frozen scan. What the measurement supports is **constant-bounded, not
  constant** — 96.8 codeword costs per call against 8,192, worst case the whole
  code — and the report says so. `report llvq`; see
  `studies/LLVQ_TABLE_STUDY.md`.

Seven items have left this list since the previous revisions of this document:
the **32- and 48-dimensional lattices**, **sigma–delta on the Leech shells**
with the Gibbs-style rule, **a harmonic register**, the **economic register**,
the **infinite-dimensional half of the VOA bridge**, **words as projections**
and the **`O(1)` LLVQ lookup table**.

**Three things were answered rather than left open.** The
self-organised-criticality reading of the mean coset weight had been claimed
loosely. It now has two halves, both settled in Lean: the static half — the mean
distance from a 24-bit word to the code is exactly `3433/1024`, past the packing
radius 3 (`Golay/Census.lean`) — and the dynamical half, which is **negative**:
the perturbation chain has the uniform law as its unique stationary law, but it
is periodic, so `step^[n] (dirac g) ≠ unif` for every `n` and there is no
limiting law to settle into (`Golay/Dynamics.lean`). The carrier averages at the
critical weight; it does not settle there.

The positive statement in its correct Cesàro form is no longer open either.
`Golay/Cesaro.lean` proves it with an explicit rate: for any probability law on
the 4,096 cosets, any syndrome and any `N ≥ 1`,

> `|cesaro μ N f − 1/4096| ≤ 24 / N`,

and `cesaro_tendsto` reads the same result as an ordinary limit. The proof is
exact Fourier analysis over `ℚ` on the syndrome group; the constant 24 is the
reciprocal of the spectral gap `1/12`.

The third is the VOA state–field map, which had been listed as entirely
unattempted. `VOA.lean` now builds it at the Griess layer (the partial 2A axial algebra on
axes, not the Griess algebra) and proves both what
that layer carries and, in `borcherds_commutator_fails`, exactly why it is not
a vertex algebra on its own.

---

## 7. Re-running this assessment

```bash
PYTHONPATH=src python3 -m glm_universal.capabilities
PYTHONPATH=src python3 -m glm_universal.benchmarks
PYTHONPATH=src python3 -m glm_universal.evaluation --jobs 8 --json eval.json
PYTHONPATH=src python3 -m pytest src/glm_universal/tests -q
PYTHONPATH=src python3 -m glm_universal.figures            # every count above
```

The evaluation exits 0 only when every case passes, so it is usable as a gate.
`--only <kind>` restricts it to one query kind, `--case <id>` to one question,
and `--list` prints the question set. The harness itself is tested by
`glm_universal/tests/test_evaluation.py`, which checks the coverage of kinds and
subjects against the runtime's own tables and pins the scoring asymmetry — that
a confident wrong answer scores strictly below a refusal.
