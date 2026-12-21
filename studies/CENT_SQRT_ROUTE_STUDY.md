# cent compiler sqrt route — a passing adapter unwired in the compile certificate

## Tier 0 — the coarse read

**Question.** The supplied `cent_compiler_v12` compile certificate marks both the `scale` and the `sqrt` stages of `velocity = (2 * energy / mass)^(1/2)` as gaps, yet `cent transfer sqrt --validate` passes 3/3 fixed vectors through `log-domain-sqrt`. Is `sqrt` already settled by a passing operation contract and adapter and blocked only by the missing compile-stage wiring, and what exact boundary handoff do the three stages leave for future compiler wiring or the owner-side Lean build, without editing supplied bytes or claiming Lean verification?

**Verdict.** To be measured at close.

**Deciding figure.** To be measured at close.

**Recomputed by.** `glm_universal.reasoning.cent_sqrt_route.report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 21 December 2026 by the intake round of Phase 420 (directives D13, D22 and D23): the pre-registration of the open `sqrt` question left by `CENT_CERTIFICATE_GAPS_STUDY.md`, `CENT_UNREAD_FOLDERS_STUDY.md` and `CENT_SCALE_ROUTE_STUDY.md`, written before any module of this round exists. This study closes the `sqrt` mirror loop on `cent_compiler_v12` and compares `scale` and `sqrt` side by side on the square-root velocity certificate before the next item `catenary_hodge_package/01` is taken.*

## 0. What this document is

A **pre-registration** for one closing study on the supplied item `cent_compiler_v12`, which stands at *lean_written* in `source_material/INTAKE.yaml`. `CENT_CERTIFICATE_GAPS_STUDY.md` found that the compiled formula `velocity = (2 * energy / mass)^(1/2)` is partial: its `div` stage passes 3/3 fixed vectors, while its `scale` and `sqrt` stages are gaps. `CENT_SCALE_ROUTE_STUDY.md` answered `scale` with the derived exact rule `scale(x, k) = mult(x, k)` and left `sqrt` open. The same certificate-gaps study recorded that the compiler's own single-operation transfer validation for `sqrt` passes 3/3 fixed vectors through `log-domain-sqrt`, while the compile certificate does not wire that adapter into its `sqrt` stage.

This round mirrors the discipline of `CENT_SCALE_ROUTE_STUDY.md`: read-only supplied snapshot, exact rational arithmetic with no floats, `PYTHONDONTWRITEBYTECODE=1` on every `cent_bridge` subprocess, no edit to supplied bytes, no new Lean obligations, and the item stays at *lean_written*. It compares `scale` and `sqrt` side by side, verifies the exact-boundary summary of all three stages, and leaves one clean handoff for any future compiler-side wiring or owner-side Lean build.

This round does not edit the supplied compiler, does not wire `sqrt` or `scale` into its compile transfer map, and does not claim a clean compile certificate or Lean verification.

## 1. What the item offers, and what is taken

The supplied compiler settles `sqrt` as an operation contract and already supplies a passing adapter, unlike `scale`:

* `cent_compiler/transfer_engine.py` declares `sqrt` with input `x` as a nonnegative rational, output `root` as a nonnegative rational or certified enclosure, semantics "root is the nonnegative value whose square is x.", reference `exact-interval` expression `sqrt_q(x)` at `cent_compiler/interval.py`, tolerance `1/10000`, and a declared test `sqrt-four` with input `4`, expected `2`, tolerance `0`.
* `cent_compiler/targets/glm.py` declares the `glm-reference` `sqrt` interface: inputs `positive exact rational`, `precision` integer in `1..64`, and positive exact rational `tolerance`; outputs a certified rational enclosure, an independent `sqrt_q` checker, and a passed boolean for overlap and declared width; law `root = exp((1/2) * log(x))`; the executable adapter is `log-domain-sqrt` at `cent_compiler/targets/glm.py:log_domain_sqrt`.
* The capability registry gives `sqrt` status `implemented_tested`, kind `composite`, tier `composite`, domain `x >= 0`, inputs `numeric`, output `interval`, params `precision: int = 64`, notes `exact point interval for rational roots, otherwise certified`.
* `cent_compiler/vocabulary.py`, `material_contracts.py`, `grammar.py`, `evaluator.py`, `program.py` and `discovery.py` also declare `sqrt`; the operation contract and direct transfer payload are the evidence read this round.

By contrast, `scale` is settled by six declaration files and its registry status is `implemented_tested`, but its transfer lookup refuses it as an unknown operation contract (10 known names); `CENT_SCALE_ROUTE_STUDY.md` derives it exactly as `scale(x, k) = mult(x, k)`.

**What is taken this round:**

* an exact read-only audit of the supplied `sqrt` operation contract, target interface, registry entry and direct transfer validation, both with no mechanism named and with `log-domain-sqrt` named;
* the compiled `velocity = (2 * energy / mass)^(1/2)` certificate stage list and its two boundaries, compared side by side with the derived `scale` route and the passing `div` stage;
* an exact-boundary summary for all three stages with an exact rational chain sample (`energy = 3/4`, `mass = 3/8` gives `_scale1 = 3/2`, `_div2 = 4`, `velocity = 2`);
* a single handoff section naming what future compiler-side wiring would need and what the owner-side Lean build still owes;
* an exact read-only audit module, one GLM tool `tool compile sqrt` with English routes, a CLI `tools compile-sqrt`, and focused tests;
* a snapshot of the supplied item's non-cache files showing that no supplied byte changed.

**Left open:** the owner's `scripts/rebuild_lean.sh` and `intake confirm-build cent_compiler_v12` step; any compiler-side change that adds stage interfaces for `scale` and `sqrt` and maps `sqrt` to the existing passing adapter (and chooses how to wire `scale`, for example through the derived `mult` route); and any claim about a fabricated or measured device.

## 2. The questions

* **Q1.** Is `sqrt` settled as an operation contract in the supplied compiler, with declared semantics, domain, tolerance, reference and test, an `implemented_tested` capability registry entry, and a declared `glm-reference` target interface and law?
* **Q2.** Does `cent transfer sqrt --validate` pass 3/3 fixed vectors through its own `log-domain-sqrt` mechanism, both with no mechanism named and with `log-domain-sqrt` named, with the expected candidate, adapter and nine checks passing, and how do its exact rational enclosures compare with the declared tolerance?
* **Q3.** Is the compile certificate's `sqrt` gap only missing stage wiring, given the passing direct transfer: what are the status, operation, interface and reason of the `sqrt` stage, the boundary before it, and the composition result on the velocity formula?
* **Q4.** Can the three stages of `velocity = (2 * energy / mass)^(1/2)` (`scale` derived via `mult`, `div`, `sqrt`) be summarised side by side with exact rational boundary evidence and one clean handoff for future compiler wiring or the owner-side Lean build, through a tool with English routes and a CLI, without editing supplied bytes, running a held check or claiming Lean verification?

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| **Q1** | the supplied `sqrt` contract is settled | the operation payload gives id `sqrt`, name `square root`, input `x: nonnegative rational`, output `root: nonnegative rational or certified enclosure`, semantics `root is the nonnegative value whose square is x.`, reference kind `exact-interval` expression `sqrt_q(x)` path `cent_compiler/interval.py`, tolerance `1/10000`, and test `sqrt-four` input `4` expected `2` tolerance `0`; the target interface declares `sqrt` among the 10 operations with input `x: positive exact rational`, `precision` integer in `1..64`, positive exact rational `tolerance`, outputs `root: certified rational enclosure`, `checker: independent sqrt_q enclosure`, `passed: boolean for overlap and declared width`, and law `root = exp((1/2) * log(x))`; the registry gives `sqrt` status `implemented_tested`, kind `composite`, tier `composite`, domain `x >= 0`, inputs `numeric`, output `interval`, params `precision: int = 64`, notes `exact point interval for rational roots, otherwise certified` |
| **Q2** | the direct `sqrt` transfer passes exactly | `cent transfer sqrt --validate` (no mechanism named) returns status `pass`, ok true, 3/3 fixed vectors passed, mechanism `log-domain-sqrt`, candidate id `sqrt-to-glm-reference-via-log-domain-sqrt`, adapter `cent_compiler/targets/glm.py:log_domain_sqrt` with entrypoint `log_domain_sqrt` and operation kind `certified_enclosure`, 9/9 checks passed, and output certificate status `partial`; the same call with `mechanism="log-domain-sqrt"` passes 3/3, selects the same mechanism and candidate and passes 9/9 checks; the fixed vectors are `sqrt-two` (`x = 2/1`), `sqrt-half` (`x = 1/2`) and `sqrt-nine` (`x = 9/1`), each passed with tolerance `1/10000`; for every vector the exact rational source and target root enclosures overlap, each width is at most the tolerance, and the target enclosure brackets the nonnegative square root of `x` (`lo >= 0`, `lo^2 <= x <= hi^2`) |
| **Q3** | the compile `sqrt` gap is missing wiring only | compiling `velocity = (2 * energy / mass)^(1/2)` yields compile transfer status `partial` with 3 stages in order `scale`, `div`, `sqrt` and 1/3 stages passing; stage 3 has primitive `sqrt`, input `_div2`, output `velocity`, interface null, status `gap`, operation null, reason `no declared log-domain transfer adapter for primitive 'sqrt'`; the two boundaries are both `unresolved`: boundary 1 -> 2 wire `_scale1` reason `no declared stage interface for scale`, and boundary 2 -> 3 wire `_div2` reason `no declared stage interface for sqrt`; composition is not validated with reason `1/3 stage(s) have validated handoffs; composition is not certified` and 0 compatible, 2 unresolved, 0 incompatible boundaries |
| **Q4** | side-by-side comparison and exact-boundary handoff | the report places `scale` and `sqrt` side by side: `scale` has 6 declaration files and registry `implemented_tested`, transfer refused as `unknown operation contract 'scale'` with 10 known names, no adapter, derived rule `scale(x, k) = mult(x, k)` with 5/5 exact vectors and velocity sample `3/4 * 2 = 3/2`; `sqrt` has a declared contract and passing direct transfer 3/3 via `log-domain-sqrt` but compile stage 3 gap and boundary 2 -> 3 unresolved; the three-stage exact-boundary summary lists `scale` (index 1, input `energy`, output `_scale1`, factor `2/1`, gap, derived route via `mult`, exact sample `3/4 * 2 = 3/2`), `div` (index 2, inputs `_scale1` and `mass`, output `_div2`, pass 3/3 headlessly with mechanism `log-domain-arithmetic`, exact sample `(3/2) / (3/8) = 4/1`), and `sqrt` (index 3, input `_div2`, output `velocity`, gap, passing direct transfer 3/3 via `log-domain-sqrt`, exact sample `sqrt(4/1) = 2/1`); the handoff names the owner-side `scripts/rebuild_lean.sh` plus `intake confirm-build cent_compiler_v12`, and the optional compiler-side wiring (stage interfaces for `scale` and `sqrt`, and mapping compile `sqrt` to the existing validated `log-domain-sqrt` adapter) |
| **R1** | `sqrt` direct transfer result | the measured transfer result matches Q1-Q2: status `pass`, 3/3 fixed vectors, 9/9 checks, mechanism `log-domain-sqrt`, candidate `sqrt-to-glm-reference-via-log-domain-sqrt`, adapter `cent_compiler/targets/glm.py:log_domain_sqrt`, both automatic and named mechanism calls; the reported fixed-vector inputs and passed flags are exact and the reported output certificate status is `partial` |
| **R2** | compile `sqrt` wiring result | the measured compile stage and boundary summary matches Q3: stage order `['scale', 'div', 'sqrt']`, statuses `['gap', 'pass', 'gap']`, `div` 3/3 vectors passed, `sqrt` stage gap reason `no declared log-domain transfer adapter for primitive 'sqrt'`, boundary 2 -> 3 `unresolved` with reason `no declared stage interface for sqrt`, composition not validated, compile transfer `partial` with 1/3 stages passing |
| **R3** | side-by-side exact-boundary result | the measured scale-versus-sqrt comparison and the three-stage chain hold exactly: scale declarations 6/6 and derived route 5/5, sample chain `energy = 3/4` and `mass = 3/8` gives `_scale1 = 3/2`, `_div2 = 4/1`, `velocity = 2/1`; the reported barriers distinguish `scale` (meaning settled, transfer refused, derived route) from `sqrt` (contract and adapter pass, compile stage and stage interface unwired); the handoff section names the owner build commands and optional compiler wiring without editing supplied code |
| **R4** | limits, integrity and parked state | supplied bytes are unchanged before and after all probes (343 non-cache files, 4,824,833 bytes, SHA-256 `71094ca3ba14a000c317bfef30bcb64f564692c22f13f7b706c294690e3414d2`); no operation contract or compiler edit is added; the compile transfer stays `partial` and no clean certificate is claimed; the `sqrt` target interface accepts positive exact rationals while the operation declares `x >= 0` (zero is not covered by the fixed vectors or target interface), irrational roots are certified enclosures within tolerance `1/10000` and the output certificate stays `partial`; no new Lean obligation is written, no Lean verification is claimed, no held check ran and no measurement was retaken; the item stays at *lean_written* and is parked waiting only on the owner-side Lean build and optional compiler-side wiring |
| **A1** | reachability and exactness | `reasoning/cent_sqrt_route.py` reports the eight module marks Q1-Q4 and R1-R4 before the figures, caches its report, and has no float site or certain float division; `tool compile sqrt` answers through its English routes with marks first; `tools compile-sqrt` prints the marks first and `--json` parses; `GLM.py` answers a phrased query; `tests/test_cent_sqrt_route.py` passes |
| **I1** | integrity and record | the supplied item snapshot is unchanged (343 non-cache files, 4,824,833 bytes, SHA-256 `71094ca3ba14a000c317bfef30bcb64f564692c22f13f7b706c294690e3414d2`); no held check ran; no measurement was retaken; no Lean file was written and no Lean verification is claimed; the study record, manifest, register and stamps are updated and the item stays at *lean_written* |

The study fails as a whole if any mark fails. No Lean verification is claimed; no held check is run; no supplied byte is edited.

## 4. Controls

* The contract audit reads the compiler's own JSON payloads through `cent_bridge` subprocesses and checks fixed strings and values; it does not import supplied modules or edit supplied files.
* The transfer probes run the supplied compiler through `cent_bridge` subprocesses with `PYTHONDONTWRITEBYTECODE=1`; the default Python in this checkout stays the GLM's own interpreter.
* The direct `sqrt` validation is checked twice: once with no mechanism named (the compiler must select `log-domain-sqrt` itself) and once with `mechanism="log-domain-sqrt"` named. The reported mechanism must be `log-domain-sqrt`, not `log-domain-arithmetic`.
* The fixed-vector evidence is converted to `fractions.Fraction` only. For each vector the audit checks exact enclosure overlap, width at most tolerance, and `lo^2 <= x <= hi^2` with `lo >= 0`; no float is built on the path (D7).
* The compile stage and boundary facts are read from the compiler's compiled payload rather than typed from memory; a single-stage or wrong-boundary control must fail the audit.
* The exact-boundary sample uses `Fraction` arithmetic only: `3/4 * 2 = 3/2`, `(3/2) / (3/8) = 4`, and the exact rational root of `4` is `2`. The sample shows arithmetic evidence across the boundaries; it does not claim a composed compiler execution.
* The tool and CLI checks verify the marks-first line; the exactness census checks the new module has no float site and no certain float division.
* The supplied snapshot is taken before and after all probes and compared.

## 5. Lean obligations

No Lean obligation is added this round. The item's owner-side `scripts/rebuild_lean.sh` and `intake confirm-build cent_compiler_v12` remain open. No Lean kernel build, axiom audit or Lean verification is claimed.

## 6. What this round does not do

* It does not edit the supplied compiler, add an operation contract to supplied code, or wire `sqrt` or `scale` into the supplied compile transfer map.
* It does not claim a clean square-root compile certificate or a composed target execution.
* It does not claim that the `sqrt` target adapter handles zero, because its declared target interface accepts positive exact rationals while the operation domain says `x >= 0`; irrational roots are certified enclosures within tolerance `1/10000`, not exact point values.
* It does not claim Lean verification, a fabricated device, or a held check.
* It does not move the item out of *lean_written* and does not edit the next item `catenary_hodge_package/01`.

## 7. Files

* The supplied item: `source_material/ToDo/cent_compiler_v12/` (read only).
* The round's code (written after this pre-registration): `src/glm_universal/reasoning/cent_sqrt_route.py`, `src/glm_universal/runtime/toolbox.py` (`tool compile sqrt`, English routes), `src/glm_universal/tools.py` (`compile-sqrt`), `src/glm_universal/tests/test_cent_sqrt_route.py`.
* The study: `studies/CENT_SQRT_ROUTE_STUDY.md` and `studies/CENT_SQRT_ROUTE_STUDY.yaml`.
* The intake record: `source_material/INTAKE.yaml`, id `cent_compiler_v12`.
* The register, status and whiteboard: `WORK.yaml`, `STATUS.md`, `WHITEBOARD.md`.

## 8. The measurement

To be recorded after the module and tests exist.
