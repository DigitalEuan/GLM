# The quoted recorder from package import — stored measurements read before a block starts

## Tier 0 — the coarse read

**Question.** Can the stored-measurement recorder see a stored measurement read before a recording block starts, without changing what a plain block records and without re-taking a stored measurement?

**Verdict.** Yes. `quoted_measurements.py` now arms a process-wide recorder at package import (`glm_universal/__init__.py`), and `recording(include_prior=True)` starts from the process-wide set at block entry, so a stored measurement read before a block starts is named; a plain block keeps its contract. All four declared marks R1-R4 are met: in one fresh interpreter the package import leaves the recorder armed and the empty prior block names one stored measurement (`data_objects/_data/physics_660.json`); a plain empty block names none and a plain read names only its own target; a prior block names the prior read plus its target; the excluded block adds no name; both census call sites request the prior reading and the stored quoted lists stay 116 and 117; `disarm()` restores the saved open functions; the changed path has 0 float sites.

**Deciding figure.** 4 of 4 marks R1-R4 met: one fresh process, package import armed, prior block names 1 stored measurement (`data_objects/_data/physics_660.json`); plain block names only its own read; prior block names 2; excluded block adds 0; 2 of 2 census call sites pass `include_prior=True`; stored quoted lists 116 and 117 unchanged; `disarm()` restores the saved open functions; the three frozen-path `source_digest` fields moved with the shared source; 0 float sites; 3 tests pass in `test_quoted_recorder.py`.

**Recomputed by.** `glm_universal.runtime.quoted_recorder.quoted_recorder_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 1 January 2027 (pre-registration before any process-recorder code, report or measurement exists; Phase 571, committed as 7f1b9021). Last altered 1 January 2027 (Phase 573 review: one open-wrapper helper shared by `arm()` and `recording()`, one path form for the exact module scan, one armed-state helper in the fresh script, and the unused mark table and report keys removed; measured result and marks R1-R4 unchanged).*

## 1. What this study pre-registers

`STATUS.md` §2.1 item 7 notes the limit: the recorder still sees only files read after it starts. This study pre-registers a recorder armed at package import, so a block can include the stored measurements a process read before the block started.

**Declared mechanism.**

1. `glm_universal/quoted_measurements.py` gains `arm()`, `armed()` and `disarm()`. `arm()` wraps `builtins.open` and `io.open` once for the rest of the process and returns the shared set of stored measurement names (package-relative POSIX paths under a `_data` directory of the package, read mode only) read from arming onward; a second call returns the same set without wrapping again. `armed()` reports whether the process-wide wrapper is installed. `disarm()` restores the `builtins.open` and `io.open` saved when `arm()` ran, empties the shared set and makes `armed()` false.
2. `recording()` keeps its contract by default: a plain block records only the stored measurements read inside it. The new keyword `include_prior=True` seeds the block's set with a copy of the process-wide set at block entry and adds the reads inside the block. Nested blocks each see their own reads.
3. `glm_universal/__init__.py` imports `quoted_measurements` and calls `arm()` before importing the subpackages, so the stored measurement the package reads at import is recorded.
4. The two answer censuses request the prior reading: `reasoning/evidence_model_study.py` `compute()` runs its outer block with `recording(include_prior=True)`, and `reasoning/evidence_in_use_study.py` `result_row()` runs its per-question block with `recording(include_prior=True)`. No stored census payload or quoted list is re-taken.
5. `_note` keeps its rule (files under a `_data` directory of the package, read mode only) with a cheap name prefilter: a path whose string (or bytes) form does not contain `_data` is skipped before it is resolved. Nothing here interprets a file.

**Declared stored change.** `reasoning/frozen_path.py`, `reasoning/budget_guard_frozen.py` and `reasoning/ties_ladder_frozen.py` list `quoted_measurements.py` in their `_SOURCES`, so the stored `source_digest` field of the three frozen-path records moves to the digest of their sources after the shared file changes; their payloads are not re-taken and do not move. The two evidence censuses stay stale as stored and are not re-taken (Q-002).

## 2. Declared fresh-process cases

The report runs one fresh interpreter (`PYTHONPATH=src`, `PYTHONDONTWRITEBYTECODE=1`) and records:

| case | what the script does | what the report records |
|---|---|---|
| A | saves the plain `builtins.open` and `io.open`, imports `glm_universal` | whether the recorder is armed and both functions are the armed wrapper |
| B | enters an empty `recording(include_prior=True)` block | the sorted names (declared: the one stored measurement read at package import, `data_objects/_data/physics_660.json`) |
| C | enters an empty plain `recording()` block | the sorted names (declared: none) |
| D1 | a plain `recording()` block reads `reasoning/_data/stacked_dialogue_study.json` | the sorted names (declared: that file only, not the prior read) |
| D2 | a prior `recording(include_prior=True)` block reads the same file | the sorted names (declared: the prior read plus that file) |
| E | a prior block reads `integrity.py` (not under `_data`) and opens a temporary file for writing | the sorted names (declared: the prior read only) |
| F | after the blocks, reports whether the recorder is still armed; calls `disarm()` | whether `disarm()` restores the saved plain functions and leaves `armed()` false |

The report also reads the two census call sites statically (the function source of `evidence_model_study.compute` and `evidence_in_use_study.result_row` contains a call to `recording` with the keyword `include_prior=True`) and records the stored `quoted` list lengths of the two censuses without changing them.

**Measured result.** All 4 marks hold: R1-R4 met. One fresh interpreter ran the declared script. `armed_at_import` is true and `prior_empty` is `["data_objects/_data/physics_660.json"]`; `plain_empty` is `[]` and `plain_read` is `["reasoning/_data/stacked_dialogue_study.json"]`; `prior_read` is both names. Case E ran after the two read blocks, so its prior set already held both names and the excluded block added none (`prior_excluded == excluded`, `excluded_added == []`). `armed_after` and `restored` are true. Both census call sites (`evidence_model_study.compute`, `evidence_in_use_study.result_row`) pass `include_prior=True`, and the stored `quoted` list lengths are 116 and 117 as stored (not re-taken). The three frozen-path records (`lattice_frozen_path`, `budget_guard_frozen`, `ties_ladder_frozen`) list `quoted_measurements.py` in `_SOURCES`: their stored `source_digest` fields moved to the new digests and their payloads did not move. The exactness instrument reports 0 float sites on the changed and read modules.

## 3. Marks declared before code

| mark | what must hold | how it is read |
|---|---|---|
| **R1** | in a fresh process, package import leaves the recorder armed, and the empty prior block names exactly `data_objects/_data/physics_660.json` | `quoted_recorder_report()["fresh"]["armed_at_import"]`, `["fresh"]["prior_empty"]` |
| **R2** | the plain block keeps its contract (empty plain block names nothing; a plain read names only that read); a prior block names the prior read plus its read; a non-`_data` read and a write-mode open add nothing | `["fresh"]` cases C, D1, D2, E |
| **R3** | both answer censuses request the prior reading at their call sites; the stored quoted lists are recorded and left unchanged | `["call_sites"]`, `["stored"]` |
| **R4** | after a block the recorder is still armed; `disarm()` restores the saved open functions; the changed and read modules have 0 float sites | `["fresh"]["armed_after"]`, `["fresh"]["restored"]`, `["exactness"]` |

**Yes.** All 4 marks hold: R1-R4 met.

## 4. What this study does not claim

* It does not see a stored measurement read before `glm_universal` is imported and the recorder is armed; the package import is the earliest arming point of this design.
* It does not re-take the stored censuses or the three frozen-path payloads; only the `source_digest` field of the three stored frozen-path files moves.
* It does not change any answer, refusal, default output or the recording contract of a plain block.

## 5. Files and status

* Changed modules: `src/glm_universal/quoted_measurements.py`, `src/glm_universal/__init__.py`, `src/glm_universal/reasoning/evidence_model_study.py`, `src/glm_universal/reasoning/evidence_in_use_study.py`.
* New report: `src/glm_universal/runtime/quoted_recorder.py`.
* Tests: `src/glm_universal/tests/test_quoted_recorder.py` (3 tests pass).
* Phase 573 review: `quoted_measurements.py` shares one `_reader` helper between `arm()` and `recording()`; `quoted_recorder.py` scans every exact module by one package-root path, uses one `installed()` helper in the fresh script, and drops the unused `MARKS` table and the two unused report keys; the test scans by the same one path. Because `quoted_measurements.py` is listed in the three frozen-path records' `_SOURCES`, their stored `source_digest` fields moved with its new digest and their payloads did not move. No measured figure, case, control or mark changed.
* Prior studies: `studies/QUOTED_MEASUREMENTS_STUDY.md` §3, `studies/QUOTED_GUARD_STUDY.md`, `studies/EVIDENCE_MODEL_STUDY.md`, `studies/EVIDENCE_IN_USE_STUDY.md`.
* This study: `studies/QUOTED_RECORDER_STUDY.md` and `studies/QUOTED_RECORDER_STUDY.yaml`.

Focused checks: `pytest src/glm_universal/tests/test_quoted_recorder.py -q`, `pytest src/glm_universal/tests/test_quoted_measurements.py src/glm_universal/tests/test_quoted_guard.py -q`, `pytest src/glm_universal/tests/test_wiring_round.py -k availability -q`, `tools brief --check`, `tools dates`, `git diff --check`.

The report is cold: no answering path calls it. The stored censuses stay stale as stored and were not re-taken. No held check, stored retake or Lean build ran (Q-002, Q-003); no Lean verification is claimed.
