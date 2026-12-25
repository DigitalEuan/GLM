# The naive control over the domain wheels, wheel pair by wheel pair

## Tier 0 — the coarse read

**Question.** Does the naive union of the domain wheels make wrong cross-wheel derivations when the comparison is taken wheel pair by wheel pair, as Phase 66's was, instead of over all fifteen wheels at once where the global conflation leaves every question underived?

**Verdict.** Over all 105 unordered pairs of the fifteen wheels, the naive pair union makes 90 two-input derivations whose certificate uses both wheels, on 11 pairs, after 267 one-wheel answers are set aside. The licensed pair union refuses 72 of the 90 (80%), answers 18 with the same formula, and every cross-wheel answer among the 18 crosses a declared junction of the pair (12 answers); the other 6 are one-wheel answers. No licensed answer is a different formula. Over the ten engineering wheels alone, 4 pairs make 43 such naive derivations: 34 refused by the licensed union, 3 hydraulic-power answers across W5/W6, and 6 one-wheel answers from W1/W2.

**Deciding figure.** 5 of 5 marks N1-N5 met; 105 pairs, 42,594 two-input questions, 90 naive cross-wheel derivations each recorded with its licensed outcome, 72 refused by the licensed pair union (80%), 18 same formula (12 cross-wheel across a declared junction, 6 one-wheel), 0 different; 0 float sites; 2 tests pass in `test_domain_control.py`.

**Recomputed by.** `glm_universal.engineering.domains_control.control_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 18 December 2026 (Phase 345).*

## 1. The control

`engineering/domains_control.py` takes the control **wheel pair by wheel pair**, as `DOMAIN_WHEELS_STUDY.md` §7.5 asks. For every unordered pair of two distinct wheels among the fifteen, it forms the pair's distinct quantity names and runs every two-input question *derive t from y and z* with `t`, `y`, `z` distinct.

* The **naive pair union** is `domains.split_system(wheels=(A, B), split=False)`: every shared name is one variable, with no junction discipline.
* A naive derivation is **cross-wheel** when its certificate uses both wheels (`len(found.wheels) == 2`); 267 one-wheel answers in the naive pair union are recorded but set aside.
* The **licensed pair union** is `domains.derive_domains(t, (y, z), wheels=(A, B))`, which tries every copy of every name over the split union with the declared junction table and non-identities.

The control uses canonical quantity names and exact arithmetic. It does not grade formulas against physics labels because `evaluation/domain_cases.py` (the labels of Phase 157 §2.5) is not present; it measures whether the licensed union refuses the naive cross-wheel derivations and whether every answer it keeps is licensed by a declared junction or by one wheel alone. Over all 105 pairs the control covers 42,594 two-input questions; the licensed pair union refuses 72 of the 90 naive derivations (80%), 12 cross-wheel answers cross a declared junction, and over the ten engineering wheels alone, 4 pairs make 43 naive derivations: 34 refused by the licensed union, 3 hydraulic-power answers across W5/W6, and 6 one-wheel answers from W1/W2.

## 2. The marks

| mark | what must hold | how it is read |
|---|---|---|
| **N1** | the control is taken wheel pair by wheel pair over all 105 pairs of the fifteen wheels, each on every two-input question over its distinct names | `coverage_ok`: the 105 unordered pairs are all present, and every row's question count matches its distinct names |
| **N2** | the naive pair union makes derivations whose certificate uses both wheels; every such derivation and its licensed outcome is recorded | `naive_found_ok`: the 90 recorded derivations are unique, each has two naive wheels and a licensed outcome, and the outcome counts match the totals |
| **N3** | the licensed pair union refuses at least three quarters of the naive cross-wheel derivations and never answers a different formula | `licensed_refused * 4 >= naive_cross * 3`, `different_formula == 0` |
| **N4** | every cross-wheel answer of the licensed pair union crosses a declared junction of the pair, and every other naive cross-wheel derivation is refused or answered from one wheel | `licensed_cross == with_junction`, `without_junction == 0`, and the outcomes sum to `naive_cross` |
| **N5** | the path has no float site, the old domain report is unchanged, and no held check or Lean claim is made | `model_float_sites == {}`, `exact_path_ok`, the old report's five domain wheels W11-W15 and 10 junctions |

The review records every naive cross-wheel derivation in `control_report()["control"]["derivations"]` with its pair, target, inputs, naive formula and wheels, and its licensed outcome (`refused`, `one_wheel` or `cross_wheel`, with formula, wheels and junctions); the three-example limit is removed. `coverage_ok` checks every unordered pair and each row's question count, `naive_found_ok` checks the recorded derivations, and `exact_path_ok` checks the old report's five wheel ids and ten junctions.

All five marks hold: N1-N5 met.

## 3. Files and checks

* The control: `src/glm_universal/engineering/domains_control.py`.
* The tests: `src/glm_universal/tests/test_domain_control.py` (2 tests).
* The item: `studies/DOMAIN_WHEELS_STUDY.md` §7.5.
* This study: `studies/DOMAIN_CONTROL_STUDY.md` and `studies/DOMAIN_CONTROL_STUDY.yaml`.

Focused checks: `pytest src/glm_universal/tests/test_domain_control.py src/glm_universal/tests/test_domains.py src/glm_universal/tests/test_context_offer.py -q`, `study_manifest --check`, `brief --check`, `tools dates`, `git diff --check`.

*Last altered 18 December 2026 (Phase 346 review: every naive cross-wheel derivation and its licensed outcome is recorded, and the N1, N2 and N5 checks are tightened).*

*Last altered 18 December 2026 (Phase 345).*
