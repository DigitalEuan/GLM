# The union census code read by its own words

## Tier 0 — the coarse read

**Question.** Can the union census code use the post-hoc reading that `DOMAIN_WHEELS_STUDY.md` §7.3 and §7.5 already declared as its rule — a one-wheel answer counts as in-wheel, and a label matches up to any non-zero multiple — while keeping the positive-multiple comparison beside it and leaving the stored census untouched?

**Verdict.** `engineering.domains.census` now counts an answer the licensed union gives from one wheel alone as in-wheel, so every gained row uses more than one wheel; it matches labels up to any non-zero multiple (`same_relation_any`) on `gained_right`, `naive_new` and `naive_refused`; and it reports the positive-multiple comparison beside them in `positive`. Two small exact controls pin both changes: the one-wheel control moves its two answers to in-wheel and leaves no gained row, and the label control reads 3 of 3 gained answers right under any non-zero multiple against 2 of 3 under the positive-multiple comparison. The old domain frame, answers and report hold, and the stored census was not retaken.

**Deciding figure.** 4 of 4 marks C1-C4 met; one-wheel control 3 questions, 2 in-wheel (2 one-wheel answers moved), 0 gained; label control 30 questions, 3 in-wheel, 3 gained, 3 right up to any non-zero multiple and 2 under the positive-multiple comparison; 0 float sites; 4 tests pass in `test_domain_census.py`.

**Recomputed by.** `glm_universal.engineering.domains_census.census_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 18 December 2026 (Phase 349; the marks C1-C4 and the two small exact controls were declared in `engineering/domains_census_tasks.py` before the code of the round).*

## 1. The reading and the controls

`DOMAIN_WHEELS_STUDY.md` §2.5 declares *in-wheel* as "some single wheel derives it (old or new)" and a gained answer *right* when `(t, formula)` is a declared law; §7.3 reads the labels as matching "any target" of a relation, so a rearrangement with the other side as target must match. The census code had two narrower readings: `in_one_wheel` asked only wheels holding all three names, and the label comparison used `same_relation` (a positive multiple), which a swapped target negates.

`engineering/domains.py` now reads both words on its main counts:

* **In-wheel.** The direct check `in_one_wheel` still asks the wheels holding all three names. After it, a licensed union answer whose certificate uses one wheel alone counts as `in_wheel`, not `gained`; `one_wheel_in_wheel` records how many answers moved. Every row in `rows` is a multi-wheel gained row.
* **Labels.** `gained_right`, `naive_new` and `naive_refused` use `same_relation_any` (up to any non-zero multiple). The older positive-multiple reading is kept beside them in `positive` with `gained_right`, `naive_new` and `naive_refused`, using `same_relation`.
* **Stored census.** The census and full retake stay locked. No stored census is written or read afresh; `census_report()` checks that both `census_state()` and the stored census file's bytes are unchanged across the report; `domains_reread` still reads older censuses whose gained rows carry the one-wheel flag.

The controls in `engineering/domains_census_tasks.py` are exact and small:

* `one_wheel`: names `frequency`, `period`, `area`; label `frequency = 1 / period`. W13 derives frequency from period and ignores area, so the control has 3 questions, 2 in-wheel (both one-wheel answers moved), 0 gained, and 0 right.
* `label_multiple`: names `volume`, `volume_flow_rate`, `time`, `area`, `length`; label `volume_flow_rate = volume / time`. The control has 30 questions, 3 direct in-wheel, 3 multi-wheel gained, 3 right up to any non-zero multiple, and 2 right under the positive-multiple comparison.

Together the two controls pin both changes: the one-wheel control moves its two answers to in-wheel and leaves no gained row, and the label control matches its declared counts.

## 2. The marks

| mark | what must hold | how it is read |
|---|---|---|
| **C1** | the census counts an answer the licensed union gives from one wheel alone as in-wheel, not gained, so every gained row uses more than one wheel | the `one_wheel` control's counts and `rows`, and every gained row's wheel count |
| **C2** | the census compares labels up to any non-zero multiple on its main counts, and reports the positive-multiple comparison beside them | the `label_multiple` control's main and `positive` counts |
| **C3** | the old domain frame, answers and report hold, and the stored census is not retaken or changed | old answers, the five wheels and ten junctions, `D4` met, `census_state()` unchanged and the stored census bytes unchanged across the report |
| **C4** | the path has no float site and no held check or Lean claim is made | `model_float_sites == {}`, `certain_float_divisions == ()`, `exact_path_ok` |

All four marks hold: C1-C4 met.

## 3. Files and checks

* The census rule: `src/glm_universal/engineering/domains.py`, with `engineering/domains_reread.py` reading older censuses.
* The declared controls: `src/glm_universal/engineering/domains_census_tasks.py`.
* The report: `src/glm_universal/engineering/domains_census.py`.
* The tests: `src/glm_universal/tests/test_domain_census.py` (4 tests).
* The item: `studies/DOMAIN_WHEELS_STUDY.md` §7.5.
* This study: `studies/DOMAIN_CENSUS_STUDY.md` and `studies/DOMAIN_CENSUS_STUDY.yaml`.

Focused checks: `pytest src/glm_universal/tests/test_domain_census.py src/glm_universal/tests/test_domains.py src/glm_universal/tests/test_domain_control.py -q`, `study_manifest --check`, `brief --check`, `tools dates`, `git diff --check`.

*Last altered 18 December 2026 (Phase 350 review: the review checks the stored census bytes unchanged, reads C1 and C2 directly from the declared expectations, fixes the stale `domains_reread` note to past tense, and covers the report's `positive` and legacy `post_hoc` fields; C1-C4 still hold with 4 tests).*

*Last altered 18 December 2026 (Phase 349).*
