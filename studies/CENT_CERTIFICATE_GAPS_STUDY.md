# cent compiler certificate gaps — what the square-root certificate lacks, measured read only

## Tier 0 — the coarse read

**Question.** What do the two gaps on the square-root formula's `cent_compiler_v12` certificate mean, and can the package explain and locate them exactly without editing the supplied compiler or running the owner-side Lean build?

**Verdict.** Measured exactly and read only: the two gaps are located and explained, the square-root certificate stays partial, the supplied compiler is unchanged, and all six marks K1–K6 are met.

**Deciding figure.** Five declared formulas compile; four have clean check lists and `velocity = (2 * energy / mass)^(1/2)` is partial with failed checks `validated transfer handoff` and `stage boundary contracts`. On that formula the three stages are `scale` (gap), `div` (pass, 3/3 fixed vectors, `log-domain-arithmetic`) and `sqrt` (gap); of two boundaries, 0 are compatible, 2 unresolved and 0 incompatible. Direct transfer validation passes `div` 3/3 and `sqrt` 3/3 via `log-domain-sqrt`, while `scale` is refused as an unknown operation contract. The supplied item is unchanged: 343 non-cache files, 4,824,833 bytes, SHA-256 `71094ca3ba14…`.

**Recomputed by.** `glm_universal.reasoning.cent_certificate_gaps.report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 28 December 2026 (T12: the tier-0 verdict is quoted in the body, so the stronger tier contract holds).*

**The answer, in short.** Measured exactly and read only: the two gaps are located and explained, the square-root certificate stays partial, the supplied compiler is unchanged, and all six marks K1–K6 are met.


---

*Created 20 December 2026 by the intake round of Phase 416 (directives D13 and D22): the pre-registration of the one open compiler question left by `cent_compiler_v12` in `CENT_OPEN_PARTS_STUDY.md` §6, written before any module of this round exists.*

*Last altered 20 December 2026 (Phase 416: the result, the tables, the checks, the boundaries and the marks K1–K6 are recorded in §8).*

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

**Verdict.** Measured exactly and read only: the two gaps are located and explained; the square-root certificate stays partial and the supplied compiler is unchanged. **All six marks K1–K6 are met.**

### 8.1 The census (K1)

The five declared formulas of `physical_compiler.FORMULAS` compile through `cent_bridge.compile_formula`. A certificate is called clean when every check in its check list has status `pass`, as `physical_compiler` does; the raw certificate note on all five is the declared proposal boundary, not a failed check.

| Formula | certificate check list | Failed checks | Transfer status |
|---|---|---|---|
| `velocity = (2 * energy / mass)^(1/2)` | partial | `validated transfer handoff`, `stage boundary contracts` | `partial` |
| `y = sqrt(5)` | clean | none | no transfer record |
| `force = mass * acceleration` | clean | none | `pass` |
| `pressure = force / area` | clean | none | `pass` |
| `resistance = voltage / current` | clean | none | `pass` |

Four are clean and one is partial. The partial formula and its two failed checks are exactly the pre-registered ones.

### 8.2 The stages and boundaries (K2)

| Stage | Primitive | Status | Fixed vectors | Mechanism or reason |
|---|---|---|---|---|
| 1 | `scale` | gap | 0/0 | `no declared log-domain transfer adapter for primitive 'scale'` |
| 2 | `div` | pass | 3/3 | `log-domain-arithmetic` |
| 3 | `sqrt` | gap | 0/0 | `no declared log-domain transfer adapter for primitive 'sqrt'` |

The transfer status is `partial` with reason `1/3 stage(s) have validated handoffs; composition is not certified` and metrics `stages = 3`, `passed = 1`.

| Boundary | Wire | Status | Reason | Checks |
|---|---|---|---|---|
| 1 -> 2 | `_scale1` | unresolved | `no declared stage interface for scale` | topology true; operation_contracts, domain_compatible, interface_compatible false |
| 2 -> 3 | `_div2` | unresolved | `no declared stage interface for sqrt` | topology true; operation_contracts, domain_compatible, interface_compatible false |

Boundary metrics: 2 total, 0 compatible, 2 unresolved, 0 incompatible. Neither boundary is `incompatible`, and the reason names a missing stage interface, not a domain disagreement. `composition.validated` is false.

### 8.3 The direct transfer probes (K3)

| Probe | Status | Result | Mechanism | Reason |
|---|---|---|---|---|
| `div` | pass | 3/3 | `log-domain-arithmetic` | none |
| `sqrt` (no mechanism named) | pass | 3/3 | `log-domain-sqrt` | none |
| `sqrt` (`log-domain-sqrt` named) | pass | 3/3 | `log-domain-sqrt` | none |
| `scale` | refused | 0/0 | none | `transfer: "unknown operation contract 'scale'; known: difference, div, exp, log, mult, quantized_carry, reciprocal, sign, sqrt, sum"` |

The compiler's own validator shows three different facts behind the two generic gap names.

### 8.4 The root cause (K4)

* **`sqrt` has a working adapter that the compile certificate does not wire.** Its direct `cent transfer sqrt --validate` passes 3 of 3 fixed vectors through `log-domain-sqrt`, but the compile stage has no operation or stage interface (`unmapped_compile_stages = [scale, sqrt]`).
* **`scale` has no operation contract at all.** Its transfer request is refused by the compiler's own contract lookup; there is no adapter to wire.
* **Both boundaries are unresolved, not domain mismatches.** With `scale` and `sqrt` lacking declared stage interfaces, the composition reports 2 unresolved, 0 compatible and 0 incompatible, and `composition.validated` is false.
* **The certificate stays partial.** No clean certificate is claimed for the square-root formula; a clean one needs a compiler-side change that this round does not make. The clean control `force = mass * acceleration` has no failed check and transfer status `pass`; an unknown symbol and an empty formula are refused.

### 8.5 Delivery and checks (K5)

* `reasoning/cent_certificate_gaps.py` reports marks K1–K4 before the figures, has no float site, and caches its exact report.
* `tool compile gaps` with three English routes (`show the compile gaps`, `why is the compile certificate partial`, `what are the compiler certificate gaps`) answers through the toolbox; `tools compile-gaps` prints the marks first and accepts `--json`.
* `tests/test_cent_certificate_gaps.py`: 9 passed in 6.70 s.
* Focused old-frame check `tests/test_hidden_memory.py -k TheBenchmarkInWords`: 6 passed in 1.36 s; `tools hidden-memory --verify-only --json` reports 8/8 checks passed and declared set counts 6 correct, 2 correct refusals, 0 wrong, with the longer-walk refusal naming `tool hidden memory longer`.

### 8.6 Integrity and boundaries (K6)

* Supplied item snapshot before and after the probes: 343 non-cache files, 4,824,833 bytes, SHA-256 `71094ca3ba14a000c317bfef30bcb64f564692c22f13f7b706c294690e3414d2` (recorded in the report; files and bytes match before and after). No supplied byte was edited, no file was created there, and the compiler subprocess runs with `PYTHONDONTWRITEBYTECODE=1`.
* No held check ran, no stored measurement was retaken, no Lean file was written and no Lean verification is claimed.
* The item stays at *lean_written*; its owner-side `scripts/rebuild_lean.sh` and `confirm-build cent_compiler_v12` remain open, as does a compiler-side change that would give `scale` a contract and wire `sqrt` into the compile certificate.

| Mark | Result | Evidence |
|---|---|---|
| K1 | met | 5 compiled, 4 clean, 1 partial, two named failed checks |
| K2 | met | 3 stages (scale, div, sqrt), 1 pass 3/3; 2 boundaries, 2 unresolved |
| K3 | met | div 3/3; sqrt 3/3 via `log-domain-sqrt`; scale refused |
| K4 | met | root cause stated; clean control; certificate stays partial |
| K5 | met | 9 focused tests pass; tool, routes and CLI answer; no float site |
| K6 | met | supplied snapshot unchanged; no held check; record updated; stage stays `lean_written` |

**Still open.** The compiler-side change (a `scale` operation contract and wiring the passing `log-domain-sqrt` adapter and stage interfaces into the compile transfer map), and the owner's Lean build and `confirm-build cent_compiler_v12` step.
