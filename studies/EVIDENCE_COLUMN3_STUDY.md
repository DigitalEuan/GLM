# Evidence column 3 — the frames, reverse and Python surfaces replay what their payloads carry

## Tier 0 — the coarse read

**Question.** Can the evidence model replay the column-3 script that the frames, reverse and Python surfaces already carry, so their answered results are checkable without replay and certified with replay, without moving any answer?

**Verdict.** Yes. `runtime/evidence.py` now reads the column-3 script from the routed payload of the frames, reverse and Python surfaces. Without replay, their answered results are `checkable` with `replayed` None; with replay, each script runs, verifies and the result is `certified` with `replayed` True. The answer and every other field do not move, and a refused verdict stays `refused` with `replayed` None. A mutated Python column-3 script fails replay, the old result-model check holds, and the path has no float site.

**Deciding figure.** 4 of 4 marks C1-C4 met: 3 surfaces carrying a column-3 script (frames, reverse, Python), 3 checkable plain results and 1 refused verdict, 3 replayed results verified and certified, 2 failing mutant scripts, 0 moved answers, 0 float sites; 4 tests pass in `test_evidence_column3.py`.

**Recomputed by.** `glm_universal.runtime.evidence_column3.column3_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 31 December 2026 (Phase 551: declared and measured in one round).*

## 1. What was wired

`runtime/evidence.py` keeps `from_routed`'s answer, evidence, theorem, budget, ambiguity and refusal fields unchanged and adds two helpers:

* `_payload_column3(surface, payload)` reads the column-3 script a routed payload already carries: the frames' `Reading.script` and `column2` text, the Python speech payload's `column3` script and `column2` lines, and for an answered reverse answer the script rendered by `reverse_tct_script.render_script`. It also reports whether column 2 is present. The engineering surface still carries no column 3.
* `_replay_column3(surface, script)` runs that script: the frames' own gate `question_frames.run_gate` for a frame script, and `runtime.python_tct.run_column3` in a fresh isolated interpreter for the Python and reverse scripts. It returns True when the script verifies, False when it does not, and None when it could not be run.

An answered result of these 3 surfaces is `checkable` without replay and `replayed` None. With replay and a verifying script it is `certified` with `replayed` True; a failing script gives `replayed` False and `uncertified`; a script that could not run gives `replayed` None and `checkable` when column 2 is present. A refused verdict keeps `boundary` `refused` and `replayed` None. This fills the frames, reverse and Python part of `EVIDENCE_MODEL_STUDY.md` §7.5 and takes one part of the `evidence-rest` row of `WORK.yaml`.

## 2. What the report shows

| surface | question | column-3 script | plain result | replayed result |
|---|---|---|---|---|
| frames | first declared set-B frame question | the reading's script | checkable, replayed None | certified, replayed True |
| reverse | `say: 2 + 3` | rendered certificate script | checkable, replayed None | certified, replayed True |
| python | `2 + 2` | the payload's script | checkable, replayed None | certified, replayed True |

The declared refusal control is the second set-B question, refused by its frame: its result is `refused` with `replayed` None. The mutant controls are the mutated Python column-3 script of `python_speech.mutated_script` and a script that asserts false: both fail replay (verdict False). The answer text of each surface is identical with replay off and on. The old result-model check holds: the trilinear column-3 replay still verifies, and the result model still carries its 11 fields.

## 3. The marks

| mark | what must hold | how it is read |
|---|---|---|
| **C1** | the frames, reverse and Python payloads carry their column-3 script and column 2 | `column3_report()["carries"]` |
| **C2** | without replay their answered results are checkable with replayed None; answers do not move and a refusal stays refused | `column3_report()["plain"]` |
| **C3** | with replay their answered results run the script, verify and are certified | `column3_report()["replays"]` |
| **C4** | a mutated Python column-3 script fails replay; the old result-model check holds and the path has no float site | `column3_report()["mutant"]`, `["checks"]["mutant_old_exact_ok"]` |

**Yes.** All 4 marks hold: C1-C4 met. There are 3 surfaces wired, 3 plain results checkable, 3 replayed results certified, 1 refused verdict and 2 failing mutant scripts, with 0 moved answers and 0 float sites.

## 4. The closing read, files and checks

Yes. `runtime/evidence.py` now reads the column-3 script from the routed payload of the frames, reverse and Python surfaces. Without replay, their answered results are `checkable` with `replayed` None; with replay, each script runs, verifies and the result is `certified` with `replayed` True. The answer and every other field do not move, and a refused verdict stays `refused` with `replayed` None. A mutated Python column-3 script fails replay, the old result-model check holds, and the path has no float site.

* The adapter: `src/glm_universal/runtime/evidence.py`.
* The report: `src/glm_universal/runtime/evidence_column3.py`.
* The tests: `src/glm_universal/tests/test_evidence_column3.py` (4 tests).
* Prior studies: `studies/EVIDENCE_MODEL_STUDY.md` §7.5, `studies/EVIDENCE_IN_USE_STUDY.md` §7.5, `studies/QUOTED_MEASUREMENTS_STUDY.md` §3.
* This study: `studies/EVIDENCE_COLUMN3_STUDY.md` and `studies/EVIDENCE_COLUMN3_STUDY.yaml`.

Focused checks: `pytest src/glm_universal/tests/test_evidence_column3.py src/glm_universal/tests/test_evidence_model.py -q`, `tools brief --check`, `tools dates`, `git diff --check`.

No held check, stored retake or Lean build ran (Q-002, Q-003); no Lean verification is claimed.
