# The supplied leechlean round folder `2_LEECHLEAN_STUDY` audited against the current tree

## Tier 0 — the coarse read

**Question.** Does the supplied folder `source_material/ToDo/leechlean/2_LEECHLEAN_STUDY` stand as a closed round that installed the leechlean port, its tests, its Lean compile and its `tool leechlean` surface in the tree, and can its audit be made reachable to the GLM?

**Verdict.** No — the supplied round folder does not stand as a closed round: marks R1, R3, R5 and R8 are met and R2, R4, R6 and R7 miss (4 of 8). Its claimed port is not in the tree, its compile claim contradicts its own logs (`EXIT 137` and `ABORT`), its 15 of 15 help cannot be reached (all 15 questions and 6 controls are refused), and its gate did not close (stage `tested`, 3 gaps, 53 errors). What stands is its six Lean files, five byte-identical and the codec with the repaired import, and the stored report's consistent integer arithmetic.

**Deciding figure.** 4 of 8 marks R1–R8 met (R1, R3, R5, R8; R2, R4, R6, R7 missed): 25 files and 646,404 bytes at digest `ff8f24f2…784b`; 0 of 8 claimed port paths same in the tree (2 different, 6 absent); 6 of 6 Lean files in the tree and in `AxiomAuditAll.lean` with 98 declarations and 0 code `sorry`, `admit`, custom `axiom` or `native_decide`; 0 of 15 questions answered and 6 of 6 controls refused on the current surface; stored report 15/15 right, 0 wrong, baseline 0/15 and 6 controls, with 42.5% and 51.6% and a margin of 91 per-mille consistent.

**Recomputed by.** `glm_universal.reasoning.leech_round.report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Last altered 25 December 2026 (repository check: the digest in the deciding figure uses the same ellipsis as the body).*

*Created 21 December 2026 by the intake round of Phase 436 (directives D7, D13 and D23): the pre-registration of the D23 folder read of `leechlean/2_LEECHLEAN_STUDY/`, written before the module of the round exists.*

## 0. What this document is

A **pre-registration** for one folder read under D23. The supplied item `leechlean` is at *Lean written* in [`source_material/INTAKE.yaml`](../source_material/INTAKE.yaml). Its earlier studies took the part lexer and codebook ([`LEECH_LEAN_PARTS_STUDY.md`](LEECH_LEAN_PARTS_STUDY.md)), folder `3_leech_bridge/` ([`LEECH_BRIDGE_STUDY.md`](LEECH_BRIDGE_STUDY.md)), the engine folder ([`LEECH_ENGINE_STUDY.md`](LEECH_ENGINE_STUDY.md)), the demo folder ([`LEECH_DEMO_STUDY.md`](LEECH_DEMO_STUDY.md)) and the held-out diagnostic ([`LEECH_ABLATION_STUDY.md`](LEECH_ABLATION_STUDY.md)). The item's D23 register in [`LEECHLEAN_STUDY.md`](LEECHLEAN_STUDY.md) still marks `2_LEECHLEAN_STUDY/` as `named`: the folder has been named since the intake of 9 December 2026, and its six Lean files were read by the Lean deliveries census, but the folder itself has not been read as a round.

The folder is a **round report** dated 11 November 2026: 25 files that claim a round installed the leechlean port (`reasoning/leech_lean.py`, `reasoning/leech_lean_tools.py`, `reasoning/leech_lean_study.py`), its four test files, a `tool leechlean` surface with English routes, five evaluation cases, a `provisional.json` entry, a measured help of 15 of 15 questions, and a standalone Lean compile of two check files.

This round reads that claim against the current tree, exactly and without running any supplied module. It does not retake any stored measurement and it claims no Lean verification.

## 1. What the folder offers, and what is claimed

**The folder's files (25, read only):** 7 Python (`leech_lean.py`, `leech_lean_tools.py`, `leech_lean_study.py`, `test_leech_lean.py`, `test_leech_lean_tools.py`, `test_leech_lean_study.py`, `test_leechlean_in_glm.py`), 6 Lean (`LeechLeanGolay.lean`, `LeechLeanCodec.lean`, `Derivability.lean`, `NextTerm.lean`, `RuleThirtyBits.lean`, `SporadicOrderCheck.lean`), 3 markdown (`LEECHLEAN_STUDY.md`, `SUMMARY.md`, `SCRIPTS_USED.md`), 2 YAML (`LEECHLEAN_STUDY.yaml`, `INTAKE_snapshot.yaml`), 2 text (`intake_check_final.txt`, `intake_record_final.txt`), 2 logs (`leechlean_codec_compile.log`, `leechlean_complete.log`), 1 JSON (`leechlean_report.json`), 1 patch (`leechlean_round_final.patch`) and 1 `.webloc`.

**The round's claims, as written in the folder:**

* **The port is installed.** `SUMMARY.md` says the port is "installed at absorption": `reasoning/leech_lean.py`, `reasoning/leech_lean_tools.py`, `reasoning/leech_lean_study.py`, a `Tool("leechlean", …)` entry with English routes, five tool-kind cases in `evaluation/cases.py`, and a `wheels/_data/provisional.json` entry. The supplied `leechlean_round_final.patch` shows 37 `diff --git` sections, 13 new files, and a data core (`_data/leech_lean_core.json.gz`) declared binary with no content in the patch.
* **The measured help.** `leechlean_report.json` records 15 of 15 questions right, 0 wrong, 0 of 15 baseline right, 6 of 6 controls refused or flagged, and a 30-file leave-one-file-out sample with the move model at `51.6%` against the part model at `42.5%` (margin `91` per-mille points, `all_checks_hold: true`). Its `LEECHLEAN_STUDY.md` carries marks I1 met, I2 pending one step, I3 met, I4 pending.
* **The Lean compile.** `SUMMARY.md` item 1 says the round "compiled both new Lean check files standalone"; the same file's item 3 says the codec's standalone compile "OOM'd in the 4 GB sandbox" and is "the one open Lean step". The folder's logs read `EXIT 137` (`leechlean_codec_compile.log`) and `ABORT: the standalone Lean compile has not recorded its pass` (`leechlean_complete.log`).
* **The gate chain.** `SUMMARY.md` says "the gate chain (`retest` → `advance lean_written` → `accept` → `absorb-ahead`) did not run to completion in this session"; `intake_record_final.txt` records `stage: tested` with 3 gaps, and `intake_check_final.txt` ends `45 records; 53 error(s), 8 note(s): FAILED`.

**What is taken this round** is the exact, checkable content read from the folder and the tree (marks R1–R8 below): the folder classification and digest, the claimed port paths against the tree's files and tool surface, the six Lean files' static audit and the tree's copies, the logs and the round's record, the stored report's integer arithmetic, the 15 questions and 6 controls against the current tool surface, and the audit's own reachability.

**Left open (not taken):** any installation of the supplied port, any re-run of the supplied tests (they import the absent `leechlean` package and the absent data core; the item battery also imports `numpy`, which is not installed here), any stored figure retaken, any Lean build or verification, any held check.

## 2. The questions

* **R1.** What is in folder `2_LEECHLEAN_STUDY`, and do its supplied bytes stay unchanged?
* **R2.** Is the round's claimed port installed in the current tree — the three modules, the data core, the four test files, the `tool leechlean` surface, the English routes, the evaluation cases and the `provisional.json` entry?
* **R3.** Does the Lean half stand: are the six supplied Lean files in the tree, imported by `AxiomAuditAll.lean`, and free of code occurrences of `sorry`, `admit`, custom `axiom` and `native_decide`?
* **R4.** Do the logs and the round's own record agree that the Lean compile passed?
* **R5.** Is the stored report `leechlean_report.json` internally consistent by exact integer arithmetic?
* **R6.** Can the reported 15 of 15 help be reached through the current surface — do the 15 questions and 6 controls of the supplied study run and hold?
* **R7.** Did the round close its own intake gate?
* **R8.** Is this audit reachable, exact and clean: a module with 0 float sites, `tool leech round`, English routes, `tools leech-round`, focused tests, supplied bytes unchanged, no held check, no stored retake, no Lean claim, and the folder register row moved?

## 3. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **R1** | the folder and its classification | the folder holds 25 files and 646,404 bytes, the digest of §4.1 is the recorded one, and the digest is the same before and after the report | met |
| **R2** | the claimed port stands in the tree | `reasoning/leech_lean.py` is the supplied 916-line port (not a different file), `leech_lean_tools.py`, `leech_lean_study.py`, the data core and the four test files are present, `tool leechlean` and its English routes exist, and `provisional.json` and `evaluation/cases.py` name leechlean | missed |
| **R3** | the Lean half stands in the tree | the six supplied Lean files are in `src/lean/RequestProject/GLM/IntakeChecks/`, five byte-identical and the codec differing only by the repaired import; all six are named in `AxiomAuditAll.lean`; the code of every supplied file has 0 `sorry`, 0 `admit`, 0 custom `axiom` and 0 `native_decide` | met |
| **R4** | the Lean compile claim agrees with the logs and the record | the codec compile log records a pass, the complete log does not abort, and the round's summary and study agree that both files compiled clean | missed |
| **R5** | the stored report is internally consistent | the stored grades, baseline, controls, counts and percentages agree by exact integer arithmetic with the report's own counts, checks and deciding figure | met |
| **R6** | the reported help is reached through the current surface | all 15 supplied questions are answered right through `tool leechlean` and the flagged control is flagged instead of refused | missed |
| **R7** | the round closed its own intake gate | the final record is past `tested` with no gap and the final intake check passes (no error) | missed |
| **R8** | reachability, exactness and integrity | `reasoning/leech_round.py`, `tool leech round [files\|port\|lean\|report\|questions]`, four English routes, `tools leech-round`, focused tests; the new module has 0 float sites; the supplied folder's bytes are unchanged; no held check ran, no stored measurement was retaken and no Lean verification is claimed; the register row in `LEECHLEAN_STUDY.md` moves `2_LEECHLEAN_STUDY/` from `named` | met |

A missed mark is the finding, not a fault of the line. A missed mark in R2, R4, R6 or R7 reports the supplied round, not this round's own work.

## 4. Exact protocol

### 4.1 The folder digest and classification

The folder is `source_material/ToDo/leechlean/2_LEECHLEAN_STUDY`. Every file under it is read as bytes, sorted by its relative POSIX path. A file's kind is its suffix without the dot (`.webloc` → `webloc`). The **folder digest** is the SHA-256 of the concatenation, in sorted path order, of `path.encode("utf-8")`, the 8-byte little-endian length of the file's bytes, and the file's bytes. The digest is computed before and after the report and both must equal.

### 4.2 The port table

Eight claimed tree paths are compared with the supplied folder:

| supplied | tree path |
|---|---|
| `leech_lean.py` | `src/glm_universal/reasoning/leech_lean.py` |
| `leech_lean_tools.py` | `src/glm_universal/reasoning/leech_lean_tools.py` |
| `leech_lean_study.py` | `src/glm_universal/reasoning/leech_lean_study.py` |
| `_data/leech_lean_core.json.gz` (not in the folder; named in the patch) | `src/glm_universal/reasoning/_data/leech_lean_core.json.gz` |
| `test_leech_lean.py` | `src/glm_universal/tests/test_leech_lean.py` |
| `test_leech_lean_tools.py` | `src/glm_universal/tests/test_leech_lean_tools.py` |
| `test_leech_lean_study.py` | `src/glm_universal/tests/test_leech_lean_study.py` |
| `test_leechlean_in_glm.py` | `src/glm_universal/tests/test_leechlean_in_glm.py` |

Each row's status is `same` when both files exist with equal SHA-256, `different` when both exist with different bytes, or `absent` when the tree path does not exist. The supplied size and line count, the tree size and line count and the tree's first docstring line are recorded.

The tool surface is read from `runtime/toolbox.py`: `tool_named("leechlean")` (is it present?) and the count of English route patterns whose target starts with `tool leechlean`. The evaluation cases are read as the count of `leechlean` in `evaluation/cases.py`; the provisional list as the count of `leechlean` in `wheels/_data/provisional.json`. The patch is counted statically: its `diff --git` sections, its `new file mode` lines and its `Binary files` lines.

The tree's Lean file count is the number of `.lean` files under `src/lean`; the round's `SUMMARY.md` quote is "442/442 files".

### 4.3 The Lean static audit

For each of the six supplied Lean files: its supplied size and lines; its tree copy at `src/lean/RequestProject/GLM/IntakeChecks/<name>`; status `same` or `different`. The tree codec's import line is read for the repaired spelling `RequestProject.GLM.IntakeChecks.LeechLeanGolay`; the supplied codec's imports are read for the misspelling `LechLeanGolay`.

The static code audit strips comments: nested block comments `/- … -/` and line comments `-- …` are removed from the text. On the stripped code the audit counts declarations (`^\s*(?:private |protected )?(?:theorem|lemma|def|abbrev|structure|inductive|instance)\b`) and occurrences of `\bsorry\b`, `\badmit\b`, `^\s*(?:private\s+)?axiom\b` and `\bnative_decide\b`. It also counts the raw text hits of `sorry` and `native_decide` without stripping, to show that the only hits are in the comments that say there are none.

`AxiomAuditAll.lean` is read for the six module names.

### 4.4 The logs and the round's record

Read as text, stripped: `leechlean_codec_compile.log` (the reply is `EXIT 137`), `leechlean_complete.log` (`ABORT: the standalone Lean compile has not recorded its pass`), `intake_check_final.txt` (last line matched for `<records> records; <errors> error(s), <notes> note(s): <verdict>`), `intake_record_final.txt` (the `stage:` line, the count of `gap(s)` and the gap lines, and the `next_step` line), `LEECHLEAN_STUDY.yaml` (the declaration `declared:` and `met:` mark lists) and `LEECHLEAN_STUDY.md` (the string `**I2 pending one step.**` and `**I4** is the closing step`).

In `SUMMARY.md` the round is read for both statements: the first-item claim (matched by `compiled both new Lean check files standalone`) and the open-codec claim (matched by `the codec's standalone compile is the one open Lean step`), and the uncompleted gate-chain statement (matched by `did not run to completion in this session`).

### 4.5 The stored report's arithmetic

`leechlean_report.json` is read as JSON. On its numbers the audit recomputes, in exact integer arithmetic:

* the grades (15 entries, all `right`), the baseline (15 entries, all `refused`) and the controls (6 entries: five `refused`, one `flagged`);
* `right` 15, `wrong` 0, `baseline_right` 0;
* each stored check from the numbers: `twelve_of_fifteen` (`right >= 12`), `zero_wrong` (`wrong == 0`), `baseline_zero` (`baseline_right == 0`), `controls_held` (no control answered right), `move_beats_part` (`margin_points_pm >= 30`);
* the part percentage `(part_hits * 1000) // part_total` in per-mille (`425` → `42.5%`) and the move percentage `(move_hits * 1000) // move_total` (`516` → `51.6%`);
* the margin `move_pm - part_pm` (`91`), and the strings the report stores for all three;
* that the `deciding_figure` string carries `15 of 15`, `0 wrong`, `0 of 15`, `6 of 6`, `51.6%`, `42.5%` and `+9.1 points`, and that `all_checks_hold` is true.

### 4.6 The 15 questions and 6 controls on the current surface

The supplied `leech_lean_study.py` holds 15 question strings and 6 control strings. This module declares them as constants (`QUESTIONS` and `CONTROLS`, copied verbatim) and checks that each string is present in the supplied file's text. Each question string is sent to `runtime.toolbox.run_tool` in the current process; a question is **answered** when `run_tool` returns `ok` and its text does not start `refused`; otherwise it is **refused**, and the refusal text is the tool's. Each control string is run the same way and recorded as `refused`, `flagged` or `answered`; a control is **held** when it is refused or flagged, except the corrupted-as-clean control (`n5`), which is held only when the tool returns a refusal or a flag naming the corruption; on the current surface any refusal is recorded, and the flagged expectation is reported separately.

The count of the current surface: questions answered, questions refused, controls refused, controls flagged, controls held, and whether the flagged control got a flag.

### 4.7 The static audit of the supplied Python

For each of the seven supplied Python files: bytes, lines, `exactness.module_float_sites(path)` and `len(module_certain_float_divisions(path))`, whether an `import random` line appears, and whether an `import numpy` line appears. No supplied module is imported or executed.

## 5. Controls and refusals

* **Known-file control.** A supplied file that the tree also holds unchanged (`SporadicOrderCheck.lean`) compares `same`.
* **Known-tree control.** The tree's `reasoning/leech_lean.py` exists with the earlier part-address book; the audit records its size and lines so that the difference from the supplied 916-line port is visible.
* **Report control.** The report's own stored percentages are recomputed from its counts; a mismatch of one per-mille would make R5 miss.
* **Refusals.** The tool refuses an unknown topic. The audit refuses to import or run any supplied module, runs no held check, retakes no stored measurement and claims no Lean verification.

## 6. Lean obligations

No Lean file is written or changed this round. The six supplied Lean files are read as text and their tree copies compared byte for byte. No Lean verification is claimed; the owner-side build (`scripts/rebuild_lean.sh` and `intake confirm-build leechlean`) remains open.

## 7. Files

* `source_material/ToDo/leechlean/2_LEECHLEAN_STUDY/` — the supplied folder, read only (bytes unchanged).
* `studies/LEECH_ROUND_STUDY.md` — this study; `studies/LEECH_ROUND_STUDY.yaml` — its manifest.
* `src/glm_universal/reasoning/leech_round.py` — the folder digest, the port table, the Lean static audit, the logs and record, the report arithmetic, the question surface and the marks.
* `src/glm_universal/runtime/toolbox.py` — `tool leech round [files|port|lean|report|questions]` and its English routes.
* `src/glm_universal/tools.py` — `tools leech-round [what] [--json]`.
* `src/glm_universal/tests/test_leech_round.py` — the focused tests; `src/glm_universal/tests/README.md` — its row; `src/glm_universal/tests/test_connected_machine.py` — its tool-module set gains `leech_round`.
* `studies/LEECHLEAN_STUDY.md` — the register row for `2_LEECHLEAN_STUDY/` and the dated note.
* `source_material/INTAKE.yaml` — the `leechlean` record: the study, the test and the next step.
* `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md` — the round's record.

## 8. The result

Measured 21 December 2026 by `glm_universal.reasoning.leech_round.report`: **4 of 8 marks met** (R1, R3, R5, R8); R2, R4, R6 and R7 miss, and each miss is a finding about the supplied round, not about this audit. The folder's bytes are unchanged (25 files, 646,404 bytes, digest `ff8f24f24e27a6a016f7a6602eebeede22b3f0646db919c00284e7d81243784b`).

### 8.1 The folder and its classification (R1)

The folder holds **25 files in 646,404 bytes**: 7 Python, 6 Lean, 3 markdown, 2 YAML, 2 text, 2 logs, 1 JSON, 1 patch and 1 `.webloc`. The digest of §4.1 is `ff8f24f2…784b` before and after the report, and the tree's digest and file count are unchanged. R1 is met.

### 8.2 The claimed port in the tree (R2)

| supplied | tree path | supplied | tree | status |
|---|---|---|---|---|
| `leech_lean.py` | `reasoning/leech_lean.py` | 916 lines, 34,838 bytes | 403 lines, 14,552 bytes | different |
| `leech_lean_tools.py` | `reasoning/leech_lean_tools.py` | 443 lines | — | absent |
| `leech_lean_study.py` | `reasoning/leech_lean_study.py` | 347 lines | — | absent |
| (not in folder; named in patch) | `reasoning/_data/leech_lean_core.json.gz` | — | — | absent |
| `test_leech_lean.py` | `tests/test_leech_lean.py` | 218 lines | 116 lines | different |
| `test_leech_lean_tools.py` | `tests/test_leech_lean_tools.py` | 170 lines | — | absent |
| `test_leech_lean_study.py` | `tests/test_leech_lean_study.py` | 75 lines | — | absent |
| `test_leechlean_in_glm.py` | `tests/test_leechlean_in_glm.py` | 332 lines | — | absent |

**0 of 8** claimed paths are the same in the tree, 2 are different and 6 are absent. The tree's `reasoning/leech_lean.py` is the Phase 354 part-address book (its first line names the part address book), not the supplied 916-line engine adapter; the tree's `tests/test_leech_lean.py` is the 8-test Lean audit of 9 December 2026, not the supplied 218-line port test. `tool_named("leechlean")` is `None`, no English route targets `tool leechlean` (0), `evaluation/cases.py` mentions `leechlean` 0 times, and `wheels/_data/provisional.json` mentions it 0 times. The supplied patch has 37 `diff --git` sections, 13 new files and 2 binary files (the data core has no content in the patch). The tree holds **438** `.lean` files, not the round's 442. R2 misses.

### 8.3 The Lean half in the tree (R3)

All six supplied Lean files are in `src/lean/RequestProject/GLM/IntakeChecks/`: `LeechLeanGolay.lean` (217 lines, 20 declarations), `Derivability.lean` (70, 6), `NextTerm.lean` (153, 11), `RuleThirtyBits.lean` (80, 9) and `SporadicOrderCheck.lean` (83, 30) are **byte-identical**; `LeechLeanCodec.lean` (831 lines, 22 declarations) is **different** only by the documented import repair: the supplied file imports `RequestProject.GLM.IntakeChecks.LechLeanGolay` (missing an `e`), and the tree's imports `RequestProject.GLM.IntakeChecks.LeechLeanGolay` with a three-line comment. `AxiomAuditAll.lean` names all six modules (6/6). On the stripped code the six files give **98 declarations**, **0 `sorry`**, **0 `admit`**, **0 custom `axiom`** and **0 `native_decide`**; the unstripped text has 2 `sorry` hits and 6 `native_decide` hits, all inside the comments that say there are none. R3 is met.

### 8.4 The compile claim against the logs and the record (R4)

The round's own evidence contradicts its claim. `SUMMARY.md` item 1 says the round "compiled both new Lean check files standalone"; item 3 of the same file says the codec's standalone compile "OOM'd in the 4 GB sandbox" and is "the one open Lean step". The folder's logs read `EXIT 137` (`leechlean_codec_compile.log`) and `ABORT: the standalone Lean compile has not recorded its pass` (`leechlean_complete.log`). The study records **I2 pending one step** and **I4** pending, with I1 and I3 met. R4 misses.

### 8.5 The stored report's arithmetic (R5)

`leechlean_report.json` is internally consistent by exact integer arithmetic: 15 of 15 grades `right`, 0 `wrong`, 15 of 15 baseline `refused` (0 right), 6 controls (5 `refused` and `n5_corrupted_as_clean` `flagged`); `(36442 × 1000) // 85603 = 425` → `42.5%`; `(42575 × 1000) // 82419 = 516` → `51.6%`; margin `516 − 425 = 91` per-mille points, matching the stored strings; all five stored checks match the numbers, and the deciding figure carries all seven declared fragments. This says the stored record is consistent, **not** that its 15 of 15 was recomputed: the module that measured it is not in the tree (R2). R5 is met.

### 8.6 The 15 questions and 6 controls on the current surface (R6)

The supplied study's 15 question strings (12 distinct commands: q1 = q4, q8 = q9 = q15) and 6 control strings are read from `leech_lean_study.py`. Sent through `runtime.toolbox.run_tool` on the current tree: **0 of 15 answered, 15 refused** (`refused: no tool named 'leechlean …'`); **6 of 6 controls refused**, 0 flagged, **5 of 6 controls held** under the declared rule, and the corrupted-as-clean control `n5` expected `flagged` but got `refused`, so it is not held. The reported 15 of 15 cannot be reached, let alone reproduced. R6 misses.

### 8.7 The round's own gate (R7)

`intake_record_final.txt` records `stage: tested` with **3 gaps** (no recorded result for each of the three staged tests), and its next step is to finish the codec compile and run `complete_leechlean_intake`; `intake_check_final.txt` ends `45 records; 53 error(s), 8 note(s): FAILED`. `SUMMARY.md` says the gate chain did not run to completion in the session. R7 misses.

### 8.8 The supplied Python, statically

Six of the seven supplied Python files have no float site and no certain float division (`module_float_sites == {}`, 0 divisions): the three port modules and the three staged tests. The item battery `test_leechlean_in_glm.py` has float sites (it imports `numpy`). Two supplied library files import `random` (`leech_lean.py` inside a function, `leech_lean_study.py` at the top). No supplied module is imported or executed by this round.

### 8.9 Reachability and integrity (R8)

`tool leech round [files|port|lean|report|questions]` prints the marks first; `tools leech-round [what] [--json]` answers in text and JSON; four English routes reach the tool; the answer is read through `src/GLM.py -q "show the leechlean round"`; `tests/test_leech_round.py` has 10 tests and passes; the new module has `module_float_sites == {}` and `module_certain_float_divisions == ()`; the supplied folder is unchanged; the register row in `LEECHLEAN_STUDY.md` moves `2_LEECHLEAN_STUDY/` from `named` to `taken`; the item stays at *Lean written*; no held check ran, no stored measurement was retaken and no Lean verification is claimed. R8 is met.

### 8.10 What this means for the GLM

What stands from the supplied round: **its six Lean files** are in the tree and audited (five byte-identical, the codec with the repaired import, 98 declarations, 0 code hole or axiom substitute), and **its stored report is arithmetically consistent** (15/15, baseline 0/15, six controls, 42.5% against 51.6%, margin 91 per-mille). What does not stand: the claimed port is not installed (the tree's `leech_lean.py` is the earlier part-address book, and the port modules, data core, tests, `tool leechlean`, routes, evaluation cases and provisional entry are absent), the compile claim contradicts its own logs (`EXIT 137`, `ABORT`), the reported 15 of 15 help cannot be reached (0 of 15 answered, 6 of 6 controls refused), and the round did not close its gate (`tested`, 3 gaps, 53 errors).

**Next development tasks.**

1. Do not cite the round's 15 of 15 or its compile claim as a result: the study records R2, R4, R6 and R7 missed, and the item stays at *Lean written*.
2. If the port is wanted, it is a fresh declared round: install the three modules, the data core, the four test files, `tool leechlean` with routes and the evaluation cases as its own work, with the supplied port's `random` imports and the standalone compile of `LeechLeanCodec.lean` settled in that round.
3. The owner-side build is still open: `scripts/rebuild_lean.sh` and `intake confirm-build leechlean`; no Lean verification is claimed here. The tree's own part lexer and address book stay reached through `tool lean parts`.
4. Reuse this audit's reading of the folder: `tool leech round port` says whether the claimed port stands, `tool leech round lean` reads the Lean half, and `tool leech round questions` lists the supplied questions' state.

### 8.11 Deviations and notes

* The supplied folder's patch count is 37 `diff --git` sections (the §1 text first wrote 36); the count is measured and corrected here.
* A control is held when its outcome matches its declared expectation; `n5_corrupted_as_clean` expects `flagged` and is therefore not held under refusal.
* The supplied folder's own study marks are parsed from `LEECHLEAN_STUDY.yaml` (`met: I1, I3`); the mark rows of §3 are this round's R1–R8.
* No supplied file is edited; `source_material/INTAKE.yaml` is the only file changed under `source_material/`.
* `studies/LEECH_ROUND_STUDY.yaml` is regenerated by `glm_universal.corpus.study_manifest --sync` after this section is written.
