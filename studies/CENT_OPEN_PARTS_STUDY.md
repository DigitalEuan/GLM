# The cent compiler's open parts — a measured evaluation of the compiler, SPICE, applications and reports

## Tier 0 — the coarse read

**Question.** What do the four open parts of the supplied `cent_compiler_v12` item — the compiler and its tests, the SPICE emitter and its 22 netlists, the 22 application proposals, and the notes and reports — give the machine, and can their evaluation close them without the owner's Lean build?

**Verdict.** The four open supplied parts are evaluated and close: the compiler passes its own controls, the 22 netlists are well formed but no SPICE simulator is present, the 22 proposals are historical show-work, and the notes are historical records. No new package code is absorbed, and the item still waits on the owner's build record and the compiler's two known certificate gaps.

**Deciding figure.** 27 of 27 own suites pass with `GLM_CLI` set to `src/GLM.py`, `cent test` passes 7 of 7, `tests/show_work.py` passes 22 of 22, all 22 netlists end `.END`, and the legacy application suite is 6 of 7 pass plus 1 declared dimensional check.

**Recomputed by.** (hand-written argument; nothing to recompute)

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

**Code:** [`cent_bridge.py`](../src/glm_universal/cent_bridge.py) and [`physical_compiler.py`](../src/glm_universal/reasoning/physical_compiler.py), reached as `tool compile`
**Supplied item:** `source_material/ToDo/cent_compiler_v12` (byte as supplied; every command below ran in a scratch copy at `/tmp/cent_eval`)
**Created 17 December 2026.** Last altered 17 December 2026.

---

## 1. What was open, and why this round takes it

[`CENT_COMPILER_STUDY.md`](CENT_COMPILER_STUDY.md) records the compiler on the answering path: `tool compile` answers one relation with its atomic steps, the enumerated implementations, the cheapest proposal, the five fidelity layers, a netlist and the certificate's checks and gaps. It holds six of its seven marks (C4 fails on the square-root certificate's two named gaps). The intake record leaves four parts of the supplied item open: the compiler and its own tests, the SPICE emitter and 22 netlists, the 22 application proposals, and the notes and reports. The owner's Lean build record is a separate blocker for the whole item. This round evaluates those four parts without that build and without any held check.

The marks below are fixed before the result table is written (D13). All work used a scratch copy of the supplied item, so the supplied tree stayed byte as supplied.

## 2. The bar, declared before the result table

| mark | what it claims | bar |
|---|---|---|
| **O1** | the compiler tree is evaluated by its own controls | `cent test` passes 7 of 7; `tests/run_all.py` passes every suite with `GLM_CLI` set to this tree's `src/GLM.py`; `tests/test_all.py` is read with proposal 07 classified by the item itself as a declared dimensional check, not a bug |
| **O2** | the SPICE emitter and the 22 netlists are evaluated | every one of the 22 `examples/proposal_*.cir` files is non-empty, has at least 4 lines and ends `.END`; the item's physical and core tests pass; a simulator run is claimed only if a simulator is present |
| **O3** | the 22 application proposals are evaluated | `tests/show_work.py` completes all 22 and the original application suite gives 6 of 7 PASS plus 1 declared dimensional check; the five proposals resting on corrected or dropped axioms are named |
| **O4** | the notes and reports are evaluated | the framework, validation report, README, demo output and expansion archive are read and classified; the documentation consistency check passes; nothing historical is absorbed as current |
| **O5** | the disposition is recorded | the four evaluated parts are closed with this evidence; the compiler's two known certificate gaps stay open as the compiler's own work; the item keeps its `lean_written` stage and waits on the owner's build record and those gaps; no held check ran and no Lean verification is claimed |

## 3. The measurement

Every command ran in the scratch copy `/tmp/cent_eval` with the workspace `.venv`, and `PYTHONPATH` was pointed at the workspace `src/` only where the package was used. The item's own tests run without the package.

| mark | declared | measured |
|---|---|---|
| **O1** | compiler tree and its own controls | met — `cent test` 7 of 7 simulations (exit 0); `tests/run_all.py` 27 of 27 suites and 1061 of 1061 checks with `GLM_CLI=/workspace/chats/1c4495dac4c80fdbc340144f/src/GLM.py` (116.1 s, exit 0); `tests/test_transfer_contracts.py` 107 of 107 with that variable; `tests/test_all.py` 14 of 15 with core 7 of 7, delta-sigma showcase pass, and original applications 6 of 7 plus proposal 07's declared dimensional check; `tests/test_physical.py` 36 of 36; `tests/test_core.py` 75 of 75; `tests/test_ui.py` 29 of 29; `tests/test_glm_application_audit.py` 19 of 19; `tests/test_glm_direct_questions.py` 12 of 12 |
| **O2** | SPICE emitter and 22 netlists | met — 22 of 22 `examples/proposal_*.cir` files present, non-empty, at least 4 lines and ending `.END`; physical tests 36 of 36 and core tests 75 of 75; the emitter and netlists are read; `ngspice` is not installed on this machine, so no simulator run is claimed and the item's own phrase is structural netlists, not measured circuits |
| **O3** | 22 application proposals | met — `tests/show_work.py` 22 of 22 proposals pass and writes 22 `.cir` files; the original `tests/test_all.py` application group is 6 of 7 PASS plus 1 DIMENSIONAL CHECK (proposal 07); proposals 13, 15, 17, 18 and 19 rest on the corrected or dropped W22, W25, W32, W34 and W35 data recorded in `CENT_WHEELS_STUDY`; the applications README describes the formula show-work as legacy and not current transfer proposals |
| **O4** | notes and reports | met — `docs/README.md` calls the expansion blueprints historical and archived under `docs/archive/expansion/` (6 files); `docs/CENT_FRAMEWORK.md` 15,440 bytes, `docs/VALIDATION_REPORT.md` 12,836 bytes and historical 38 of 39 (1 dimensional check), root `README.md` 46,871 bytes, `examples/demo_output.txt` 3,925 bytes; `tests/check_docs_consistency.py` reports package tree, total counts and UI counts OK (exit 0); the demo output contains an old traceback for the legacy `cent spice` command and ends mid-line, so it is a record, not a reproducible transcript |
| **O5** | disposition recorded | met — this study and manifest record all four parts; the intake record closes parts 5 to 8 with this evidence; the compiler's two certificate gaps remain one open part, so the item stays at `lean_written`; its blockers are the owner's Lean build record and those two gaps; no held corpus or cache check ran |

One failure in the first scratch pass was environmental, not an item defect: `tests/run_all.py` first reported 26 of 27 suites and 1060 of 1061 checks because `glm_live.glm_cli_path()` could not find the sibling `src/GLM.py`; with `GLM_CLI` set, the remaining suite passes 107 of 107 and the full run reports 27 of 27 suites and 1061 of 1061 checks, with README consistency OK.

## 4. What was read, part by part

**Part 5 — the compiler and its tests.** The code and checks are sound and reproducible. The compiler passes all seven simulations, all 27 suites, all 1061 checks, and all test files listed above. `tests/test_all.py` exits 1 by design on the item's own classification: proposal 07 is a declared dimensional tautology, called `DIMENSIONAL CHECK` by the item, so 14 of 15 is the expected result and nothing is hidden. The compiler's two certificate gaps for the square-root formula remain the compiler's own open work; `CENT_COMPILER_STUDY` already reports them on the answering path.

**Part 6 — SPICE emission and 22 netlists.** The 22 `.cir` files are well formed as text files and carry `.END`. The item's own physical tests pass 36 of 36. No SPICE simulator is available here, so this is a structural check only. No new GLM module is added: the existing `cent_bridge` and `physical_compiler` already expose the compiler and its netlist emission.

**Part 7 — the 22 application proposals.** `tests/show_work.py` completes 22 of 22 and writes 22 netlists in the scratch copy. The original application test group gives 6 of 7 pass and 1 declared dimensional check. Proposals 13, 15, 17, 18 and 19 use the corrected or dropped wheel data; the application README and the wheels study already say so. The proposals are historical show-work and are not absorbed as new answers. They add no claim beyond the compiler study and the wheels study.

**Part 8 — notes and reports.** The docs README calls the expansion folder historical and archived; its 6 files are design history. `docs/VALIDATION_REPORT.md` is labelled historical and reports 38 of 39 with one dimensional check. `docs/CENT_FRAMEWORK.md` is the framework statement. The root README describes the current scope and the historical status of the roadmap. `examples/demo_output.txt` is an old transcript with a traceback from the legacy `cent spice` command and a line that stops mid-sentence at the end; it is not a test. The docs consistency check passes. No current claim depends on these historical notes.

## 5. Against the machine

The existing answering path does not change. `tool compile` remains the compiler answer, and its certificate gaps and guard are still carried as `CENT_COMPILER_STUDY` records. The evaluation adds no package code and changes no pinned answer. It closes the four open parts in the intake record with evidence, and it records the bounds of that evidence: no SPICE simulation, no Lean verification, and no claim that the historical proposals or reports are current.

## 6. What the four parts give, and what stays open

The four open supplied parts are evaluated and close: the compiler passes its own controls, the 22 netlists are well formed but no SPICE simulator is present, the 22 proposals are historical show-work, and the notes are historical records. No new package code is absorbed, and the item still waits on the owner's build record and the compiler's two known certificate gaps. The remaining blockers are not hidden by this evaluation: the compiler's two gaps (`validated transfer handoff`, `stage boundary contracts` on the square-root formula) remain open as the compiler's own work, and the owner's `scripts/rebuild_lean.sh` run and `confirm-build cent_compiler_v12` step remain for the build record. No held check ran, and no Lean verification is claimed.

## 7. Re-running it

```
cd /tmp/cent_eval
.venv/bin/python cent test
GLM_CLI=/workspace/chats/1c4495dac4c80fdbc340144f/src/GLM.py .venv/bin/python tests/run_all.py
.venv/bin/python tests/show_work.py
.venv/bin/python tests/check_docs_consistency.py
```

The scratch copy is used because `tests/show_work.py` writes `examples/proposal_*.cir`; the supplied item stays unchanged.
