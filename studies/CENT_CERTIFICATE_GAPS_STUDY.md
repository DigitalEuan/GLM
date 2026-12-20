# cent compiler certificate gaps — what the square-root certificate lacks, declared before measurement

## Tier 0 — the coarse read

**Question.** What do the two gaps on the square-root formula's `cent_compiler_v12` certificate mean, and can the package explain and locate them exactly without editing the supplied compiler or running the owner-side Lean build?

**Verdict.** Not yet measured; pre-registered.

**Deciding figure.** Pre-registered before any module of the round exists; the exact figures follow in §8.

**Recomputed by.** `glm_universal.reasoning.cent_certificate_gaps.report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 20 December 2026 by the intake round of Phase 416 (directives D13 and D22): the pre-registration of the one open compiler question left by `cent_compiler_v12` in `CENT_OPEN_PARTS_STUDY.md` §6, written before any module of this round exists.*

## 0. What this document is

A **pre-registration** for one follow-up study on the supplied item `cent_compiler_v12`, which stands at *lean_written* in `source_material/INTAKE.yaml`. `CENT_COMPILER_STUDY.md` put `tool compile` on the answering path and recorded that its certificate is clean on four of five formulas but partial on `velocity = (2 * energy / mass)^(1/2)`, with two gaps: `validated transfer handoff` and `stage boundary contracts`. `CENT_OPEN_PARTS_STUDY.md` evaluated the four remaining supplied parts and left those two gaps as the compiler's own open work. This round takes that question without the owner's Lean build.

This round does not edit the supplied compiler and does not claim a clean certificate for the formula.

## 1. What the item offers, and what is taken

The supplied compiler decomposes a formula into a DAG of primitives, enumerates physical proposals, matches a structural SPICE template and attaches an output certificate. The existing package module `reasoning/physical_compiler.py` compiles five declared formulas through `cent_bridge.compile_formula`, which runs the supplied `cent` program as a subprocess. Its report already records the five formulas and the certificate status.

**What is taken this round:**

* the exact certificate status and named gaps for the five declared formulas, with the square-root formula as the only partial one;
* the stage-by-stage transfer record and typed boundary record the compiler emits for that formula;
* the compiler's own single-operation transfer validation for `div`, `sqrt` and `scale`, to separate a missing adapter from a wiring gap;
* an exact read-only audit module, a tool line and English routes that answer why the compiled certificate is partial;
* a snapshot of the supplied item's non-cache files showing that no supplied byte changed.

**Left open:** the owner's `scripts/rebuild_lean.sh` and `confirm-build cent_compiler_v12` step; a compiler-side change that would make the square-root certificate clean; and any claim about a fabricated or measured device, or any SPICE simulation.

## 2. The questions

* **Q1.** Which of the five declared formulas has a partial certificate, and which named checks fail?
* **Q2.** For that formula, what does the compiler record for each stage and each typed stage boundary?
* **Q3.** Does the compiler's own transfer validator have a working adapter for the stages its compile certificate calls gaps?
* **Q4.** Is each gap caused by missing arithmetic/adapter support, by a wiring omission in the compile certificate, or by an unsupported primitive?
* **Q5.** Can the package answer Q1–Q4 exactly through a tool with English routes, without changing supplied bytes, claiming a clean certificate or running a held check?

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| **K1** | the compile certificate census | the five formulas of `physical_compiler.FORMULAS` compile; exactly 4 have clean certificates and 1 is partial; the partial formula is `velocity = (2 * energy / mass)^(1/2)` and its failed checks are exactly `validated transfer handoff` and `stage boundary contracts` |
| **K2** | the stage and boundary audit | the partial formula has 3 stages in DAG order (`scale`, `div`, `sqrt`); 1 stage passes with 3 of 3 fixed vectors (`div`), 2 stages are gaps; the transfer status is `partial`; there are 2 boundaries, 0 compatible, 2 unresolved, each with its reason |
| **K3** | the direct transfer probe | the compiler's own `cent transfer` validation passes `div` with 3 of 3 vectors (`log-domain-arithmetic`) and passes `sqrt` with 3 of 3 vectors through its own advertised mechanism `log-domain-sqrt` (also selected when no mechanism is named); `scale` is refused as an unknown operation contract |
| **K4** | the root-cause reading | the audit states exactly which stages lack a compile adapter mapping, which has no operation contract at all, and that the two boundary gaps follow from the missing stage interfaces rather than a domain mismatch; it does not claim a clean certificate or that the supplied compiler was changed |
| **K5** | reachability and exactness | `reasoning/cent_certificate_gaps.py` reports K1–K4 before the figures, has no float site, refuses an unknown formula, and gives a clean empty result for a formula whose certificate has no gaps; `tool compile gaps` with three English routes and `tools compile-gaps` (plain and `--json`) answer; focused tests pass |
| **K6** | integrity and record | every non-cache supplied file under `source_material/ToDo/cent_compiler_v12/` has the recorded digest before and after; no supplied byte is edited; no held check runs; no Lean file or Lean verification is claimed; the study, manifest, intake record, `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md` and tests README record the result; the item stays at *lean_written* |

All six marks are expected to be read from the output; a missed mark is reported as a missed mark, not hidden.

## 4. Controls

* **Known-pass stage.** `div` must pass the compile handoff and the direct transfer validation, with 3 of 3 fixed vectors. A failure there would mean the probe or compiler changed.
* **Known-clean formula.** A formula with no certificate gap (for example `force = mass * acceleration`) must give an empty gap audit, so the audit cannot be a hard-coded answer.
* **Mechanism control.** `sqrt` must pass with its advertised `log-domain-sqrt` mechanism and must not be passed off as `log-domain-arithmetic`; the audit reports the mechanism the compiler selects.
* **Unknown operation.** `scale` must be refused by the compiler's transfer contract lookup, and the refusal must be recorded as a reason, not treated as a pass.
* **Supplied-byte snapshot.** A digest over every non-cache file of the supplied item is read before and after the probes and must match; the compiler subprocess runs with bytecode writing disabled so the probes write nothing there.
* **Boundary distinction.** The audit must distinguish `unresolved` from `incompatible`; an unresolved boundary means no declared interface exists for that stage, not that two declared domains disagree.

## 5. Lean obligations

No Lean file is written this round. The supplied item's existing Lean obligations and the owner's build record remain open; this audit claims no Lean verification and uses exact JSON values and integer counts checked by execution.

## 6. What this round does not do

* It does not run `lake build`, a held corpus check, the cache census, a pinned take or a sign-off gate; it does not retake or change a stored measurement.
* It does not edit, rename or date any file under `source_material/ToDo/cent_compiler_v12/`, and creates no new file there; the compiler runs with `PYTHONDONTWRITEBYTECODE=1`.
* It does not import any supplied Python module from `source_material/`; it reaches the compiler only through `cent_bridge` subprocesses.
* It does not claim a clean certificate for the square-root formula, a composed transfer certificate, a fabricated or measured device, or a SPICE simulation.
* It does not change `tool compile`'s existing answer or its marks.

## 7. Files

* `source_material/ToDo/cent_compiler_v12/` — the supplied item, read only (non-cache bytes unchanged).
* `studies/CENT_CERTIFICATE_GAPS_STUDY.md` — this study; `studies/CENT_CERTIFICATE_GAPS_STUDY.yaml` — its manifest.
* `studies/CENT_COMPILER_STUDY.md`, `studies/CENT_OPEN_PARTS_STUDY.md` — the earlier studies whose open gaps this round explains.
* `src/glm_universal/cent_bridge.py` — the compiler bridge; adds one read-only single-transfer validation call.
* `src/glm_universal/reasoning/physical_compiler.py` — the existing five-formula compile report.
* `src/glm_universal/reasoning/cent_certificate_gaps.py` — the new audit module and report.
* `src/glm_universal/runtime/toolbox.py`, `src/glm_universal/tools.py` — `tool compile gaps`, the English routes and `tools compile-gaps`.
* `src/glm_universal/tests/test_cent_certificate_gaps.py` — the focused tests.
* `src/glm_universal/tests/test_connected_machine.py` — the literal module set.
* `source_material/INTAKE.yaml`, `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md`, `src/glm_universal/tests/README.md` — the record.

## 8. The result

The result is recorded after the measurement and checks run. All six marks K1–K6 are declared in §3; §8 reports what works, what fails and what remains open.
