# cent compiler scale route — fixed-factor multiplication, derived without a manual contract

## Tier 0 — the coarse read

**Question.** The supplied `cent_compiler_v12` capability registry calls `scale` `implemented_tested`, but its transfer lookup refuses `scale` as an unknown operation contract and its compile certificate marks the `scale` stage as a gap. Is `scale` already settled by the compiler's own declarations and the GLM's exact arithmetic, and can a derived route replace the manual contract the earlier studies proposed, without editing the supplied compiler or running the owner-side Lean build?

**Verdict.** To be measured at close.

**Deciding figure.** To be measured at close.

**Recomputed by.** `glm_universal.reasoning.cent_scale_route.report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 21 December 2026 by the intake round of Phase 419 (directives D13, D22 and D23): the pre-registration of the open `scale` question left by `CENT_CERTIFICATE_GAPS_STUDY.md` and `CENT_UNREAD_FOLDERS_STUDY.md`, written before any module of this round exists. The owner's input for this round is that `scale` is properly settled in the GLM system and should not need a manual contract; this study tests the better solution named that way, a route derived from fixed-factor multiplication.*

## 0. What this document is

A **pre-registration** for one follow-up study on the supplied item `cent_compiler_v12`, which stands at *lean_written* in `source_material/INTAKE.yaml`. `CENT_UNREAD_FOLDERS_STUDY.md` found that the compiler's capability registry declares `scale` as `implemented_tested`, while the compiler's own `cent transfer scale` lookup refuses it as an unknown operation contract. That study recorded a compiler-side change as open and named "giving `scale` a transfer contract or correcting the registry's claim" as one option.

This round takes the owner's better-solution direction: `scale` is already settled as exact rational multiplication, so it should not need a new hand-written transfer contract. The round measures what the compiler's own declarations say, tests whether the existing `mult` route can carry `scale`, derives the `scale(x, k) = mult(x, k)` rule exactly, and records what the derived route does not settle.

This round does not edit the supplied compiler, does not add an operation contract to supplied code, and does not claim Lean verification or a clean compile certificate.

## 1. What the item offers, and what is taken

The supplied compiler settles `scale` in several of its own declarations:

* `cent_compiler/vocabulary.py` declares `scale` as an atomic classical primitive with numeric input and output and a rational `factor`, with domain `explicit rational factor (no implied 1/2)`.
* `cent_compiler/material_contracts.py` gives it one input port `x`, one output port `y` and a rational `factor` parameter.
* `cent_compiler/grammar.py` decomposes multiplication by a constant and division by a constant into `scale` nodes; `cent_compiler/evaluator.py` evaluates `scale` as `x * factor`.
* `cent_compiler/program.py` declares arity `(1, 1)` and the required parameter `factor`; `cent_compiler/discovery.py` describes it as an exact rational factor applied to one numeric value.
* `cent_compiler/transfer_engine.py` has an operation contract and an executable reference adapter for `mult` but none for `scale`.

**What is taken this round:**

* an exact read-only audit of those `scale` declarations in the supplied files;
* the compiler's own transfer probes for `scale` and `mult`, and the compiled `scale` stage of the square-root formula;
* a derived `scale` route: `scale(x, k) = mult(x, k)` through exact rational multiplication, checked on fixed vectors and compared with the compiler's own `mult` fixed vectors;
* a barrier list: the positive-input limit of the compiler's `mult` reference adapter, the unchanged refusal of `cent transfer scale`, and the unchanged partial compile certificate;
* an exact read-only audit module, one GLM tool `tool compile scale` with English routes, a CLI `tools compile-scale`, and focused tests;
* a snapshot of the supplied item's non-cache files showing that no supplied byte changed.

**Left open:** the owner's `scripts/rebuild_lean.sh` and `confirm-build cent_compiler_v12` step; any compiler-side change that wires `scale` or `sqrt` into the supplied compile transfer map; and any claim about a fabricated or measured device.

## 2. The questions

* **Q1.** Is `scale` settled in the compiler's own declarations (vocabulary, material interface, grammar, evaluator, program and discovery), and does the capability registry agree?
* **Q2.** Is the transfer gap a missing meaning or only a missing operation contract and adapter, given the compiler's own `mult` route and the compiled formula stage?
* **Q3.** Does the derived rule `scale(x, k) = mult(x, k)` reproduce exact rational scaling on fixed vectors, including negative, zero and fractional factors, and match the compiler's `mult` fixed vectors and GLM exact multiplication?
* **Q4.** Can the derived route answer through a tool with English routes and a CLI, exactly and without editing supplied bytes, a held check or a Lean claim?

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| **S1** | the compiler's own `scale` declarations | all six declaration checks hold: `vocabulary.py` declares `scale` atomic, classical, `numeric` to `numeric`, parameter `factor: rational`, domain `explicit rational factor (no implied 1/2)`; the capability registry gives `scale` status `implemented_tested` with those wire kinds and parameter; `material_contracts.py` gives ports `x` input and `y` output plus a rational `factor` parameter; `grammar.py` emits `scale` for a constant multiplication and for division by a constant with factor `1/k`; `evaluator.py` `_h_scale` computes `x * factor`; `program.py` gives arity `(1, 1)` and required parameter `factor`, and `discovery.py` gives the exact rational factor description |
| **S2** | the gap is a lookup/adapter omission | `cent transfer scale --validate` is refused with `unknown operation contract 'scale'` and the known list of 10 names; the registry still says `implemented_tested`; `glm-reference` has no `scale` adapter; `cent transfer mult --validate` passes 3/3 fixed vectors through `log-domain-arithmetic` with all 9 checks passing and adapter `cent_compiler/targets/glm.py:log_domain_mult`; the compiled square-root formula has a first `scale` stage with factor `2/1`, output `_scale1`, gap reason `no declared log-domain transfer adapter for primitive 'scale'`, while its `div` stage passes 3/3 and its `sqrt` stage is a gap, so the compile transfer status is `partial` with 1/3 stages passing |
| **S3** | the derived multiplication route | the fixed scale vectors `(3/4, 2) -> 3/2`, `(3/4, -2) -> -3/2`, `(5/3, 2/5) -> 2/3`, `(7/5, 0) -> 0` and `(-4/7, 1) -> -4/7` all give exact rational products; the compiler's three `mult` fixed vectors `3/4 * 2/3 = 1/2`, `1/2 * 1/3 = 1/6`, `2 * 1/2 = 1` are read from its validated payload and agree with exact multiplication; the velocity formula's `scale` stage with factor `2` maps to `mult(energy, 2)` and the sample `energy = 3/4` gives `3/2`; a wrong-factor control fails the check while the real route holds |
| **S4** | what the derived route does and does not settle | the route is declared as `scale(x, k) = mult(x, k)` and adds no operation contract to supplied code; supplied bytes are unchanged; `cent transfer scale` still refuses; the compile transfer status stays `partial`; the compiler's `mult` reference adapter is recorded as positive-input only with tolerance `1/10000`, while exact rational multiplication covers negative and zero values too; no clean compile certificate or compiler edit is claimed |
| **A1** | reachability and exactness | `reasoning/cent_scale_route.py` reports S1–S4 before the figures, caches its report, and has no float site or certain float division; `tool compile scale` answers through its English routes with marks first; `tools compile-scale` prints the marks first and `--json` parses; `tests/test_cent_scale_route.py` passes |
| **I1** | integrity and record | the supplied item snapshot is unchanged (343 non-cache files, 4,824,833 bytes, SHA-256 `71094ca3ba14a000c317bfef30bcb64f564692c22f13f7b706c294690e3414d2`); no held check ran; no measurement was retaken; no Lean file was written and no Lean verification is claimed; the study record, manifest, register and stamps are updated and the item stays at *lean_written* |

The study fails as a whole if any mark fails. No Lean verification is claimed; no held check is run; no supplied byte is edited.

## 4. Controls

* The declaration audit reads the supplied files as text only, with fixed substring checks, and records the file count and line numbers; it does not import supplied modules.
* The transfer probes run the supplied compiler through `cent_bridge` subprocesses with `PYTHONDONTWRITEBYTECODE=1`;
  the default Python in this checkout stays the GLM's own interpreter.
* The derived route uses `fractions.Fraction` only. Its five fixed vectors include positive, negative, fractional, zero and identity factors. A wrong-factor control changes the result of one vector and must fail S3.
* The compiler's `mult` fixed vectors are read from the compiler's own payload, not typed from memory, and are checked for exact equality with `a * b`.
* The positive-input limit of the compiler's `mult` reference adapter is checked from the target profile's declared operation interface: its `mult` inputs are positive exact rationals, while the GLM exact route accepts any rational. This limit is a recorded barrier, not a hidden assumption.
* The tool and CLI checks verify the marks-first line; the exactness census checks the new module has no float site and no certain float division.
* The supplied snapshot is taken before and after all probes and compared.

## 5. Lean obligations

No Lean obligation is added this round. The item's owner-side `scripts/rebuild_lean.sh` and `confirm-build cent_compiler_v12` remain open. No Lean kernel build, axiom audit or Lean verification is claimed.

## 6. What this round does not do

* It does not edit the supplied compiler, add an operation contract to supplied code, or wire `scale` into the supplied transfer lookup.
* It does not claim a clean square-root compile certificate or a validated transfer for `scale` in the supplied compiler.
* It does not claim that the compiler's log-domain `mult` adapter handles negative or zero inputs, because its declared target interface is positive exact rationals.
* It does not claim Lean verification, a fabricated device, or a held check.
* It does not choose a new `source_material/ToDo` item or move the item out of *lean_written*.

## 7. Files

* The supplied item: `source_material/ToDo/cent_compiler_v12/` (read only).
* The round's code (written after this pre-registration): `src/glm_universal/reasoning/cent_scale_route.py`, `src/glm_universal/runtime/toolbox.py` (`tool compile scale`, English routes), `src/glm_universal/tools.py` (`compile-scale`), `src/glm_universal/tests/test_cent_scale_route.py`.
* The study: `studies/CENT_SCALE_ROUTE_STUDY.md` and `studies/CENT_SCALE_ROUTE_STUDY.yaml`.
* The intake record: `source_material/INTAKE.yaml`, id `cent_compiler_v12`.

## 8. The measurement

To be recorded after the module and tests exist.
