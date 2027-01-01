# Evidence CLI result — the common result model on the remaining command-line surfaces

## Tier 0 — the coarse read

**Question.** Can `GLM.py --result` print the common result model for the five remaining command-line modes — `--converse`, `--steps`, `--ask`, `--python` and `--reverse` — one row per input text, without changing any answer, default output or the existing `-q --result` row?

**Verdict.** Yes. `GLM.py --result` now prints the common result model for all five remaining command-line modes — `--ask`, `--converse`, `--steps`, `--python` and `--reverse` — as one JSON list of result rows, through the new `runtime/evidence_cli.py`. All four declared marks C1-C4 are met: 12 declared cases across the five modes give 13 rows for 13 input texts, every row with all 16 keys; every declared status, surface and answer is unchanged and each plain mode still prints its own answer or refusal with the same exit code; refused controls keep `status="refused"` with a non-empty refusal and exit 1; column 3 verifies on the 6 answered cases with a script under `--verify-tct` and stays None on rows with none; `-q --result` is unchanged; and the new modules have 0 float sites.

**Deciding figure.** 4 of 4 marks C1-C4 met: 5 modes covered, 12 declared cases (4 `--ask`, 2 `--converse`, 2 `--steps`, 2 `--python`, 2 `--reverse`), 13 rows for 13 inputs with all 16 keys; 6 verified replays certified and 7 rows with `replayed=None` (2 converse rows and 5 refusal controls); 5 refusal controls refused with a non-empty refusal and exit 1; `-q --result` equals `routed_result` with code 0; 0 float sites; 3 tests pass in `test_evidence_cli_result.py`.

**Recomputed by.** `glm_universal.runtime.evidence_cli_result.evidence_cli_result_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Created 1 January 2027 (pre-registration before any CLI result code, report or measurement exists; Phase 565, committed as 63fa28f1). Last altered 1 January 2027 (Phase 567 review; marks C1-C4 still met).*

## 1. What this study pre-registers

This study is pre-registered (D13) for the next line left by [EVIDENCE_IN_USE_STUDY.md](EVIDENCE_IN_USE_STUDY.md) §7.5 and [EVIDENCE_MODEL_STUDY.md](EVIDENCE_MODEL_STUDY.md) §7.5 (STATUS.md §2.1 item 7, the `evidence-rest` row). Phase 171 gave `-q` and `--query-file` the `--result` reading of the common result model. The other five command-line modes still print their own objects: `--converse`, `--steps`, `--ask`, `--python` and `--reverse`.

This study tests only that missing `--result` reading. It keeps every surface's answer, every default output, the evaluation, the stored censuses and the prior studies unchanged. It changes no answer. The result model is the one declared by [EVIDENCE_MODEL_STUDY.md](EVIDENCE_MODEL_STUDY.md): the eleven fields of `glm_universal.runtime.evidence.FIELDS` plus the five auxiliary keys (`question`, `status`, `surface`, `kind`, `theorems_declared`), 16 keys in all.

No new intake material is needed.

## 2. Declared result readings by mode

With `--result`, each of the five modes prints one JSON list with one object per input text, each object the `as_dict()` row of a `Result`. Without `--result`, the mode prints exactly as it does now. The row is built from the same object the mode already uses to print its answer:

* **`--ask TEXT`**: each text goes through the multi-surface router exactly as `-q` routes it; the row is `from_routed(text, routed, replay=verify)`. The surface, kind, evidence, boundary and column 3 are the result model's existing readings for that routed verdict.
* **`--python SOURCE`**: each source goes through the unchanged `speak_text` and `bridge_for(None)` path; the row is `from_routed(source, Routed("python", answered, body, payload=payload), replay=verify)`. The answer is the value literal; the boundary is `checkable` without replay and `certified` with a verifying replay.
* **`--reverse TEXT`**: each text goes through the unchanged `answer_any(text)` path; the row is `from_routed(text, Routed("reverse", answered, body, payload=answer), replay=verify)`, with body `verdict: sentence` when answered and `refused: refusal: reason` when refused.
* **`--steps TEXT`**: each text goes through one `StepwiseConversation` in order; the row starts from `from_solution(text, chain_solution(answer), replay=False)` with surface `stepwise`, budget `{"steps": len(chain.steps)}`; under `--verify-tct` the chain's own rendered script is run and `replayed` and `boundary` are set from its verdict (`certified` for True, `uncertified` for False).
* **`--converse TEXT`**: successive texts run through one `Discourse(GeometricSession(), surfaces=True)` in order; the row starts from `from_solution(turn.asked, solution, replay=False)` with `surface="conversation"`, `question` set to the typed text, `budget={"turn": turn.index}`, and evidence `dialogue` added when the turn is after the first or bound to an earlier turn. A `FollowUpError` is a refused row with `refusal` naming its reason and text.

The exit code of a `--result` run follows `-q --result`: 0 when every row is answered or open and no replay returned False, 1 otherwise. The modes without `--result` keep their own exit codes.

## 3. Controls

1. **Coverage.** Each of the five modes with `--result` returns one JSON list; the row count equals the number of input texts; every row carries all 16 result keys. `-q ... --result` keeps its existing row.
2. **Answers unchanged.** For each declared case below, the row's `status`, `surface` and `answer` equal the declared values, the plain mode without `--result` still prints its declared answer or refusal, and the `--result` exit code equals the plain exit code.
3. **Refusals.** Each declared refusal case gives `status="refused"`, a non-empty `refusal`, `boundary="refused"`, `replayed=None` and exit 1.
4. **Column 3.** With `--verify-tct`, each declared answered case whose surface carries a column-3 script reports `replayed=True` and `boundary="certified"`. A row whose surface carries no column-3 script reports `replayed=None`.
5. **Scope.** `-q ... --result` for `verify force = mass * acceleration` equals `GLM.routed_result(session, question, replay=True).as_dict()`. The new modules have 0 float sites and 0 certain float divisions. No stored result, evaluation case or prior study file is edited. No held check, stored retake or Lean build runs.

### Declared cases

`--ask`:

* `verify force = mass * acceleration`: answered, surface `planner`, kind `verify`, answer `force = mass * acceleration holds under scalar semantics`, boundary `checkable`, plain exit 0, replay certified.
* `say: 2 + 3`: answered, surface `reverse`, answer `SAID: the sum of two and three`, boundary `checkable`, plain exit 0, replay certified.
* `2 + 2`: answered, surface `python`, answer `4`, boundary `checkable`, plain exit 0, replay certified.
* `nonsense gibberish`: refused, surface `planner`, refusal `unrecognised query`, plain exit 1.

`--python`:

* `2 + 2`: answered, surface `python`, answer `4`, boundary `checkable`, plain exit 0, replay certified.
* `1 / 0`: refused, plain exit 1.

`--reverse`:

* `say: 2 + 3`: answered, surface `reverse`, answer `SAID: the sum of two and three`, boundary `checkable`, plain exit 0, replay certified.
* `entails: 2 + 2 = 5`: refused, plain exit 1.

`--steps`:

* `what is the sum of the atomic numbers of hydrogen and helium`: answered, surface `stepwise`, kind `stepwise`, answer `3`, boundary `checkable`, plain exit 0, replay certified.
* `nonsense gibberish`: refused, plain exit 1.

`--converse`:

* `locate albedo`, then `why?`: two rows, plain exit 0. Turn 0 is `open`, surface `conversation`, kind `locate`, answer starting `physics:albedo reads as the junction`, evidence `lattice`. Turn 1 is answered, kind `why`, answer starting `turn 0 asked 'locate albedo' as a whole query`, evidence includes `computation` and `dialogue`. Neither row has a column 3, so `replayed` is None.
* `why?` alone: refused, refusal names `no-antecedent`, plain exit 1.

## 4. Marks declared before code

None of these marks is marked met before measurement.

| mark | what must hold | met when |
|---|---|---|
| C1 | coverage | each of `--ask`, `--converse`, `--steps`, `--python` and `--reverse` with `--result` prints one JSON list, one row per input text, every row with all 16 result keys; `-q --result` keeps its existing row |
| C2 | answers unchanged | every declared case keeps its declared status, surface and answer; the plain mode without `--result` still prints its declared answer or refusal and the same exit code as the `--result` run |
| C3 | refusals and column 3 | every declared refusal case is `status="refused"` with a non-empty refusal, `boundary="refused"`, `replayed=None` and exit 1; with `--verify-tct` every declared answered case with a column-3 script is `replayed=True` and `certified`, and a row with no column 3 has `replayed=None` |
| C4 | scope and record | `-q --result` equals `GLM.routed_result(...).as_dict()`; no stored measurement, evaluation case or prior study is edited; 0 float sites in the new modules; no held check, stored retake or Lean verification is claimed |

**Measured result.** All 4 marks hold: C1, C2, C3 and C4 are met. The report ran the real CLI on the 12 declared cases. All 12 cases have `rows_present`, `keys_ok`, `rows_match`, `plain_phrases`, `plain_code_agrees`, `result_code_expected`, `refusal_ok` and `verify_rows_match` true. Coverage is `--ask` 4 cases and 4 rows, `--converse` 2 cases and 3 rows, `--steps` 2 cases and 2 rows, `--python` 2 cases and 2 rows, and `--reverse` 2 cases and 2 rows; every row has all 16 result keys. The 5 refusal controls (`--ask nonsense gibberish`, `--python 1 / 0`, `--reverse entails: 2 + 2 = 5`, `--steps nonsense gibberish`, `--converse why?`) each give `status="refused"`, a non-empty `refusal`, `boundary="refused"`, `replayed=None` and exit 1. Under `--verify-tct`, the 6 answered cases with a column-3 script (`--ask verify`, `--ask say:`, `--ask 2 + 2`, `--python 2 + 2`, `--reverse say:`, `--steps` sum) report `replayed=True` and `boundary="certified"`; the 2 `--converse` rows have no column 3 and report `replayed=None`. `-q verify force = mass * acceleration --result --verify-tct` prints the same row as `GLM.routed_result(...).as_dict()` with code 0. The exactness scan finds 0 float sites and 0 certain float divisions on the two new modules.

One measured limit is recorded. The refused `--python` and `--reverse` rows carry the result model's generic refusal text (`the surface refused without naming a reason`), because the unchanged `from_routed` rule does not read those surface texts as words of refusal. The plain modes still name their own reason (`PYTHON_ERROR`, `UNREADABLE`) and exit 1. This study keeps `from_routed` unchanged, so the limit stays recorded.

**Review pass (Phase 567).** A fresh read removed the trivial `_row` wrapper and unneeded row fields in `evidence_cli.py`, replaced `__import__("GLM")` with a plain import in the report, and moved the five `GLM.py` hooks behind one helper `_print_cli_results`. The measurement and marks are unchanged: C1-C4 met 4 of 4.

## 5. What this study does not claim

* It does not change any answer, any default output, the evaluation or a stored measurement.
* It does not add column 3 to a surface that has none, and it does not change `from_routed`, `from_solution` or the kind-to-evidence table.
* It does not retake any stored census; the standing checks stay held (Q-002).
* It does not claim Lean verification (Q-003).
* It does not run a held check, a stored retake or a Lean build.

## 6. Files and status

* This study: `studies/EVIDENCE_CLI_RESULT_STUDY.md` and `studies/EVIDENCE_CLI_RESULT_STUDY.yaml`.
* Prior studies, left unchanged: `studies/EVIDENCE_IN_USE_STUDY.md`, `studies/EVIDENCE_MODEL_STUDY.md`, `studies/EVIDENCE_COLUMN3_STUDY.md`, `studies/EVIDENCE_ENGINEERING_COLUMN3_STUDY.md`.
* Existing code read, left unchanged: `src/GLM.py`, `src/glm_universal/runtime/evidence.py`, `src/glm_universal/runtime/router.py`.
* New CLI result readings: `src/glm_universal/runtime/evidence_cli.py`.
* New report: `src/glm_universal/runtime/evidence_cli_result.py`.
* Tests: `src/glm_universal/tests/test_evidence_cli_result.py` (3 tests pass).
* Changed CLI entry: `src/GLM.py` (`--result` on the five remaining modes; default output unchanged).

Focused checks: `pytest src/glm_universal/tests/test_evidence_cli_result.py -q` (3 passed), `pytest src/glm_universal/tests/test_wiring_round.py -k availability -q`, `tools brief --check`, `tools dates`, `git diff --check`.

The report is cold: no answering path calls it. No held check, stored retake or Lean build ran (Q-002, Q-003); no Lean verification is claimed.
