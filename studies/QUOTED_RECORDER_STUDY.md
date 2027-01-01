# The quoted recorder from package import — stored measurements read before a block starts

## Tier 0 — the coarse read

**Question.** Can the stored-measurement recorder see a stored measurement read before a recording block starts, without changing what a plain block records and without re-taking a stored measurement?

**Verdict.** Not measured. This document pre-registers a recorder armed at package import: in a fresh process the package import arms the recorder and the one stored measurement it opens (`data_objects/_data/physics_660.json`) is named by a block that includes the prior reading; a plain block still names only reads inside it; both answer censuses request the prior reading; `disarm()` restores the saved open functions. Marks R1-R4 are declared before code.

**Deciding figure.** Pre-registered follow-up: in a fresh process the package import leaves the recorder armed and an empty prior block names one stored measurement (`data_objects/_data/physics_660.json`); a plain block still names only reads inside it; a prior block names the prior read plus its own read; a non-`_data` file and a write-mode open are not named; both answer censuses request the prior reading; `disarm()` restores the saved open functions; marks R1-R4 are declared before code.

**Recomputed by.** — (pre-registration; nothing to recompute yet)

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 1 January 2027 (pre-registration before any process-recorder code, report or measurement exists; Phase 571).*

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

## 3. Marks declared before code

| mark | what must hold | how it is read |
|---|---|---|
| **R1** | in a fresh process, package import leaves the recorder armed, and the empty prior block names exactly `data_objects/_data/physics_660.json` | `quoted_recorder_report()["fresh"]["armed_at_import"]`, `["fresh"]["prior_empty"]` |
| **R2** | the plain block keeps its contract (empty plain block names nothing; a plain read names only that read); a prior block names the prior read plus its read; a non-`_data` read and a write-mode open add nothing | `["fresh"]` cases C, D1, D2, E |
| **R3** | both answer censuses request the prior reading at their call sites; the stored quoted lists are recorded and left unchanged | `["call_sites"]`, `["stored"]` |
| **R4** | after a block the recorder is still armed; `disarm()` restores the saved open functions; the changed and read modules have 0 float sites | `["fresh"]["armed_after"]`, `["fresh"]["restored"]`, `["exactness"]` |

## 4. What this study does not claim

* It does not see a stored measurement read before `glm_universal` is imported and the recorder is armed; the package import is the earliest arming point of this design.
* It does not re-take the stored censuses or the three frozen-path payloads; only the `source_digest` field of the three stored frozen-path files moves.
* It does not change any answer, refusal, default output or the recording contract of a plain block.

## 5. Files and status

* Planned changed modules: `src/glm_universal/quoted_measurements.py`, `src/glm_universal/__init__.py`, `src/glm_universal/reasoning/evidence_model_study.py`, `src/glm_universal/reasoning/evidence_in_use_study.py`.
* Planned new report: `src/glm_universal/runtime/quoted_recorder.py`.
* Planned tests: `src/glm_universal/tests/test_quoted_recorder.py`.
* Prior studies: `studies/QUOTED_MEASUREMENTS_STUDY.md` §3, `studies/QUOTED_GUARD_STUDY.md`, `studies/EVIDENCE_MODEL_STUDY.md`, `studies/EVIDENCE_IN_USE_STUDY.md`.
* This study: `studies/QUOTED_RECORDER_STUDY.md` and `studies/QUOTED_RECORDER_STUDY.yaml`.

No process-recorder code, report, test or measurement exists yet. No held check, stored retake or Lean build ran (Q-002, Q-003); no Lean verification is claimed.
