# cent compiler scale route — fixed-factor multiplication, derived without a manual contract

## Tier 0 — the coarse read

**Question.** The supplied `cent_compiler_v12` capability registry calls `scale` `implemented_tested`, but its transfer lookup refuses `scale` as an unknown operation contract and its compile certificate marks the `scale` stage as a gap. Is `scale` already settled by the compiler's own declarations and the GLM's exact arithmetic, and can a derived route replace the manual contract the earlier studies proposed, without editing the supplied compiler or running the owner-side Lean build?

**Verdict.** Measured exactly and read only: `scale` is settled by six of the compiler's own declaration files and declared `implemented_tested` in its registry; the transfer gap is only the missing operation contract and adapter, while `mult` passes 3/3 fixed vectors through `log-domain-arithmetic`; the derived rule `scale(x, k) = mult(x, k)` gives exact rational products on the fixed vectors without a manual contract or supplied edit, and its limit (positive-only adapter, partial compile transfer) is recorded. All six marks S1–S4, A1 and I1 are met.

**Deciding figure.** Six declaration files checked with all nine declaration checks true; `cent transfer scale` refused as an unknown operation contract (10 known names); `cent transfer mult` passes 3/3 fixed vectors with 9/9 checks via `log-domain-arithmetic`; the velocity formula has 1/3 stages passing with its `scale` stage at factor `2/1` and gap; the derived rule gives 5/5 exact scale vectors, maps the stage to `mult(energy, 2)` and gives `3/2` for `energy = 3/4`; 10 focused tests pass. The supplied item is unchanged: 343 non-cache files, 4,824,833 bytes, SHA-256 `71094ca3ba14…`.

**Recomputed by.** `glm_universal.reasoning.cent_scale_route.report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

---

*Created 21 December 2026 by the intake round of Phase 419 (directives D13, D22 and D23): the pre-registration of the open `scale` question left by `CENT_CERTIFICATE_GAPS_STUDY.md` and `CENT_UNREAD_FOLDERS_STUDY.md`, written before any module of this round exists. The owner's input for this round is that `scale` is properly settled in the GLM system and should not need a manual contract; this study tests the better solution named that way, a route derived from fixed-factor multiplication.*

*Last altered 21 December 2026 (Phase 419: the result, tables, checks, boundaries and marks S1–I1 are recorded in §8).*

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

All values below come from `cent_scale_route.report()` and the focused checks.

### 8.1 The compiler's own declarations (S1)

Six supplied files are read as text: `vocabulary.py`, `material_contracts.py`, `grammar.py`, `evaluator.py`, `program.py` and `discovery.py`. All nine declaration checks hold:

| check | value read |
|---|---|
| vocabulary contract | `scale` is `atomic`, `classical`, `numeric -> numeric`, parameter `factor: rational`, domain `explicit rational factor (no implied 1/2)`, error `invalid_input` |
| capability registry | status `implemented_tested`; atomic; classical; inputs `numeric`; output `numeric`; params `factor: rational`; same domain |
| material interface | one `x` input port, one `y` output port; parameter `factor` rational `any exact rational` (`fixed declared gain`); operating range `exact rational or certified interval input` |
| grammar | a constant multiplication emits `COp("scale", ...)` on either side; division by a constant emits `scale` with factor `1/k` |
| evaluator | `_h_scale` reads `factor = q(p["factor"])` and returns `x * factor` |
| program | arity `(1, 1)` and required parameter `{"factor": True}` |
| discovery | basis `exact rational factor applied to one numeric value` |

### 8.2 The gap is lookup and adapter only (S2)

* `cent transfer scale --validate` is refused with `unknown operation contract 'scale'; known: difference, div, exp, log, mult, quantized_carry, reciprocal, sign, sqrt, sum` (10 names).
* The registry still gives `scale` status `implemented_tested`; the `glm-reference` target declares 10 operations and has no `scale` adapter.
* `cent transfer mult --validate` passes: status `pass`, 3 of 3 fixed vectors passed, mechanism `log-domain-arithmetic`, candidate `mult-to-glm-reference-via-log-domain-arithmetic`, adapter `cent_compiler/targets/glm.py:log_domain_mult`, 9 of 9 checks passed. Its output certificate status is `partial`, so no clean certificate is claimed.
* On `velocity = (2 * energy / mass)^(1/2)`, compile transfer status is `partial` with 1 of 3 stages passing: stage 1 is `scale` with output `_scale1`, factor `2/1`, operation `null`, status `gap`, reason `no declared log-domain transfer adapter for primitive 'scale'`; `div` passes 3/3; `sqrt` is a gap.

### 8.3 The derived multiplication route (S3)

The declared rule is `scale(x, k) = mult(x, k)`. The five fixed vectors hold exactly:

| vector | x | k | expected | got |
|---|---|---|---|---|
| `scale-positive-integer` | `3/4` | `2/1` | `3/2` | `3/2` |
| `scale-negative-factor` | `3/4` | `-2/1` | `-3/2` | `-3/2` |
| `scale-fraction` | `5/3` | `2/5` | `2/3` | `2/3` |
| `scale-zero-factor` | `7/5` | `0/1` | `0/1` | `0/1` |
| `scale-identity` | `-4/7` | `1/1` | `-4/7` | `-4/7` |

The compiler's own three `mult` fixed vectors agree exactly with `a * b`: `3/4 * 2/3 = 1/2`, `1/2 * 1/3 = 1/6`, `2 * 1/2 = 1/1`. The velocity formula's `scale` stage with factor `2` maps to `mult(energy, 2)` and gives `3/2` for `energy = 3/4`. The GLM planner answers `what is (3/4) * 2` as number `3/2`. The wrong-factor control with factor `3` gives `9/4` against expected `3/2` and fails as required.

### 8.4 What the route settles and what it leaves (S4)

* The route adds no operation contract to supplied code (`manual_contract_added` false) and edits no supplied byte.
* `cent transfer scale` still refuses, and the compile transfer status stays `partial`; no clean square-root certificate is claimed.
* The compiler's `mult` reference interface accepts `positive exact rational` inputs only with tolerance `1/10000`; exact rational multiplication also covers negative and zero values, which is why the GLM exact route is the wider part of the answer.

### 8.5 Reachability and checks (A1)

* `reasoning/cent_scale_route.py` reports S1–S4 before the figures, caches its report, and has no float site or certain float division.
* `tool compile scale` answers through its English routes (`show the compiler scale route`, `how does the cent compiler handle scale`, `how is scale handled in the cent compiler`, `why does the compiler need a manual scale contract`); `GLM.py -q "show the compiler scale route"` exits 0 as `SURFACE toolbox (phrased, after the planner refused)` with `compile scale: marks 4/4 met.`.
* `tools compile-scale` prints the marks first and `--json` parses; `tests/test_cent_scale_route.py`: 10 passed in 2.63 s.

### 8.6 Integrity and record (I1)

* Supplied item snapshot before and after: 343 non-cache files, 4,824,833 bytes, SHA-256 `71094ca3ba14a000c317bfef30bcb64f564692c22f13f7b706c294690e3414d2`; no supplied byte changed and no file was created there. Supplied scripts and compiler ran with `PYTHONDONTWRITEBYTECODE=1`.
* No held check ran, no stored measurement was retaken, no Lean file was written and no Lean verification is claimed.
* Phase 418 (separate commit) added the D23 register row for `erdos_lefttosolve_study/raw`; `tools item-depth` reads `marks 3/3 read here met`, 0 unread recent folders and 0 missing rows.
* The item stays at *lean_written*; its owner-side `scripts/rebuild_lean.sh` and `confirm-build cent_compiler_v12` remain open.

| Mark | Result | Evidence |
|---|---|---|
| S1 | met | 6 declaration files, 9/9 checks, registry status `implemented_tested` |
| S2 | met | scale refused (10 known names); mult 3/3 fixed vectors, 9/9 checks, `log-domain-arithmetic`; velocity 1/3 stages, scale gap factor 2, div 3/3, sqrt gap |
| S3 | met | 5/5 exact fixed vectors; mult fixed vectors agree; velocity sample `3/2`; wrong-factor control fails |
| S4 | met | no manual contract or edit; scale still refuses; compile partial; positive-only mult adapter recorded |
| A1 | met | 10 tests pass; tool, English routes and CLI answer; no float site |
| I1 | met | supplied snapshot unchanged; no held check; record updated; stage stays `lean_written` |

**Still open.** The compiler-side change that wires `sqrt` (and `scale`, if a clean square-root certificate is wanted) into the supplied compile transfer map, and the owner's Lean build and `confirm-build cent_compiler_v12` step. The derived scale route itself is settled for the GLM without that change: no manual `scale` contract is needed.
