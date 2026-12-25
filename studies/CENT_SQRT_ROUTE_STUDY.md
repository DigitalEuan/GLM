# cent compiler sqrt route — a passing adapter unwired in the compile certificate

## Tier 0 — the coarse read

**Question.** The supplied `cent_compiler_v12` compile certificate marks both the `scale` and the `sqrt` stages of `velocity = (2 * energy / mass)^(1/2)` as gaps, yet `cent transfer sqrt --validate` passes 3/3 fixed vectors through `log-domain-sqrt`. Is `sqrt` already settled by a passing operation contract and adapter and blocked only by the missing compile-stage wiring, and what exact boundary handoff do the three stages leave for future compiler wiring or the owner-side Lean build, without editing supplied bytes or claiming Lean verification?

**Verdict.** Measured exactly and read only: `sqrt` is settled by its own operation contract, target interface and registry entry, and `cent transfer sqrt --validate` passes 3/3 fixed vectors through `log-domain-sqrt` with 9/9 checks, also when no mechanism is named. The velocity compile certificate still marks stage 3 `sqrt` as a gap and leaves boundary 2 -> 3 unresolved, because the compile transfer map has no stage interface or adapter mapping for it. Side by side, `scale` has its meaning settled in 6 declarations but its transfer refused and is derived as `scale(x, k) = mult(x, k)`, `div` passes 3/3, and the exact-boundary sample `energy = 3/4`, `mass = 3/8` gives `3/2 -> 4 -> 2`. The handoff names the owner Lean build and optional compiler-side wiring. All ten marks Q1–Q4, R1–R4, A1 and I1 are met.

**Deciding figure.** `sqrt` contract 13/13 checks; direct transfer 3/3 fixed vectors and 9/9 checks via `log-domain-sqrt` with adapter `cent_compiler/targets/glm.py:log_domain_sqrt`; compile velocity stages `scale`/`div`/`sqrt` have statuses `gap`/`pass`/`gap` with 1/3 passing and 2 unresolved boundaries; the exact sample chain gives `_scale1 = 3/2`, `_div2 = 4/1`, `velocity = 2/1`; 12 focused tests pass. The supplied item is unchanged: 343 non-cache files, 4,824,833 bytes, SHA-256 `71094ca3ba14…`.

**Recomputed by.** `glm_universal.reasoning.cent_sqrt_route.report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

---

*Created 21 December 2026 by the intake round of Phase 420 (directives D13, D22 and D23): the pre-registration of the open `sqrt` question left by `CENT_CERTIFICATE_GAPS_STUDY.md`, `CENT_UNREAD_FOLDERS_STUDY.md` and `CENT_SCALE_ROUTE_STUDY.md`, written before any module of this round exists. This study closes the `sqrt` mirror loop on `cent_compiler_v12` and compares `scale` and `sqrt` side by side on the square-root velocity certificate before the next item `catenary_hodge_package/01` is taken.*

*Last altered 21 December 2026 (Phase 420: the result, side-by-side comparison, exact-boundary summary, handoff and marks Q1–R4, A1 and I1 are recorded in §8).*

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

All values below come from `cent_sqrt_route.report()` and the focused checks.

### 8.1 The supplied `sqrt` contract is settled (Q1)

The operation payload and target interface give:

| item | value read |
|---|---|
| operation | id `sqrt`, name `square root`; input `x: nonnegative rational`; output `root: nonnegative rational or certified enclosure`; semantics `root is the nonnegative value whose square is x.` |
| reference | kind `exact-interval`; expression `sqrt_q(x)`; path `cent_compiler/interval.py` |
| tolerance and test | tolerance `1/10000`; test `sqrt-four` input `4`, expected `2`, tolerance `0` |
| target interface | `glm-reference` declares 10 operations including `sqrt`; input `x: positive exact rational`, `precision` integer in `1..64`, `tolerance` positive exact rational; outputs `root: certified rational enclosure`, `checker: independent sqrt_q enclosure`, `passed: boolean for overlap and declared width`; law `root = exp((1/2) * log(x))` |
| registry | status `implemented_tested`; kind `composite`; tier `composite`; domain `x >= 0`; inputs `numeric`; output `interval`; params `precision: int = 64`; notes `exact point interval for rational roots, otherwise certified` |

All 13 contract checks hold. The operation domain is `nonnegative rational`, while the target interface accepts `positive exact rational`; the zero boundary is recorded as a limit in §8.5.

### 8.2 The direct `sqrt` transfer passes exactly (Q2)

* `cent transfer sqrt --validate` with no mechanism named: status `pass`, ok true, 3/3 fixed vectors passed, mechanism `log-domain-sqrt`, candidate `sqrt-to-glm-reference-via-log-domain-sqrt`, adapter `cent_compiler/targets/glm.py:log_domain_sqrt` with entrypoint `log_domain_sqrt` and operation kind `certified_enclosure`, 9/9 checks passed, output certificate status `partial`.
* The same call with `mechanism="log-domain-sqrt"` named: status `pass`, 3/3 fixed vectors, the same mechanism, candidate and adapter, 9/9 checks passed.
* The fixed vectors are `sqrt-two` (`x = 2/1`), `sqrt-half` (`x = 1/2`) and `sqrt-nine` (`x = 9/1`), each passed at precision 20 with tolerance `1/10000`. For every vector, exact rational arithmetic confirms that the source and target root enclosures overlap, each width is at most `1/10000`, and the target enclosure brackets the nonnegative square root (`lo >= 0`, `lo^2 <= x <= hi^2`).

The mechanism is `log-domain-sqrt`, not `log-domain-arithmetic`, and the output certificate stays `partial`.

### 8.3 The compile `sqrt` stage is a gap from missing wiring (Q3)

Compiling `velocity = (2 * energy / mass)^(1/2)` gives compile transfer status `partial`, output certificate status `partial`, failed checks `validated transfer handoff` and `stage boundary contracts`, and 1/3 stages passing:

| stage | index | inputs -> output | status | operation / mechanism | note |
|---|---|---|---|---|---|
| `scale` | 1 | `energy` -> `_scale1` | gap | none | factor `2/1`; interface null; reason `no declared log-domain transfer adapter for primitive 'scale'` |
| `div` | 2 | `_scale1`, `mass` -> `_div2` | pass | `div` / `log-domain-arithmetic` | 3/3 fixed vectors; certificate `pass`; interface operation `div` |
| `sqrt` | 3 | `_div2` -> `velocity` | gap | none | interface null; reason `no declared log-domain transfer adapter for primitive 'sqrt'` |

Both boundaries are `unresolved`: boundary 1 -> 2 has wire `_scale1` and reason `no declared stage interface for scale`; boundary 2 -> 3 has wire `_div2` and reason `no declared stage interface for sqrt`. The boundary metrics are 0 compatible, 2 unresolved and 0 incompatible. Composition is not validated: `1/3 stage(s) have validated handoffs; composition is not certified`.

The `sqrt` gap is therefore not a missing contract or adapter: the contract and the passing `log-domain-sqrt` adapter exist, and the compile transfer map does not wire them into stage 3 or declare the stage interface.

### 8.4 Side by side and the exact-boundary summary (Q4, R3)

| aspect | `scale` | `sqrt` |
|---|---|---|
| meaning | settled in 6 compiler declaration files; registry `implemented_tested` | operation contract settled: 13/13 checks; registry `implemented_tested` composite |
| transfer lookup / adapter | refused as `unknown operation contract 'scale'` (10 known names); no `scale` adapter | passes 3/3 fixed vectors via `log-domain-sqrt`, 9/9 checks, adapter `cent_compiler/targets/glm.py:log_domain_sqrt` |
| compile stage | stage 1 `scale`, gap, factor `2/1` | stage 3 `sqrt`, gap, interface null |
| GLM route | derived exactly as `scale(x, k) = mult(x, k)`: 5/5 fixed vectors, including negative and zero | no derived route needed; existing direct adapter passes |
| remaining barrier | needs meaning carried to a transfer contract or the derived `mult` route in compiler wiring | needs compile-stage wiring and a declared stage interface only |

`div` already passes its compile stage 3/3 fixed vectors via `log-domain-arithmetic`. The exact-boundary summary for all three stages uses `Fraction` arithmetic only:

| boundary / stage | exact rational calculation | result |
|---|---|---|
| stage 1 `scale` (`energy * factor`, derived via `mult`) | `3/4 * 2/1` | `_scale1 = 3/2` |
| stage 2 `div` (`_scale1 / mass`) | `(3/2) / (3/8)` | `_div2 = 4/1` |
| stage 3 `sqrt` (exact rational root of `_div2`) | `sqrt(4/1)` | `velocity = 2/1` |

The sample is exact arithmetic evidence across the boundaries; it is not a composed compiler execution. The compiler's own `sqrt-four` test agrees (`4 -> 2`).

**Handoff for future compiler wiring or the owner-side Lean build.**

* Owner-side Lean build: run `scripts/rebuild_lean.sh` on the owner machine, then `intake confirm-build cent_compiler_v12`. No new Lean obligation is written here, no Lean verification is claimed, and the item stays at *lean_written*.
* Optional compiler-side wiring: declare a stage interface for `scale` at boundary 1 -> 2 (wire `_scale1`) and for `sqrt` at boundary 2 -> 3 (wire `_div2`); map compile primitive `sqrt` to the existing validated candidate `sqrt-to-glm-reference-via-log-domain-sqrt` via mechanism `log-domain-sqrt` and adapter `cent_compiler/targets/glm.py:log_domain_sqrt`; choose the scale route for compiler wiring, either the derived exact rule `scale(x, k) = mult(x, k)` from `CENT_SCALE_ROUTE_STUDY` (owner direction D-016) or another declared contract. If both stages and both boundaries validate, the compile transfer can move from `partial` 1/3 to clean; that is not claimed here.
* Parked state: `cent_compiler_v12` is parked cleanly waiting only on the owner-side Lean build and optional compiler-side wiring. No supplied byte is edited and no held check is run.

### 8.5 Limits and integrity (R4, I1)

* The supplied item snapshot before and after all probes is unchanged: 343 non-cache files, 4,824,833 bytes, SHA-256 `71094ca3ba14a000c317bfef30bcb64f564692c22f13f7b706c294690e3414d2`; no supplied byte changed and no file was created there. Probes ran through `cent_bridge` subprocesses with `PYTHONDONTWRITEBYTECODE=1`.
* `sqrt` target interface accepts positive exact rationals while the operation declares `x >= 0`: zero is not covered by the target interface or the three fixed vectors. Irrational roots are certified rational enclosures within tolerance `1/10000`, not exact point values, and the direct output certificate is `partial`.
* Compile transfer remains `partial` with 1/3 stages passing; no clean compile certificate or composed execution is claimed.
* `scale` still refuses its transfer lookup, and its derived exact route covers negative and zero values; the positive-only limit of the compiler's `mult` adapter from `CENT_SCALE_ROUTE_STUDY` still stands for compiler-side use.
* No new Lean obligation was written, no Lean verification is claimed, no held check ran and no stored measurement was retaken.
* The item stays at *lean_written*; its owner-side `scripts/rebuild_lean.sh` and `intake confirm-build cent_compiler_v12` remain open, and optional compiler wiring remains open.

### 8.6 Reachability and checks (A1)

* `reasoning/cent_sqrt_route.py` reports the eight module marks Q1–Q4 and R1–R4 before the figures, caches its report, and has no float site or certain float division.
* `tool compile sqrt` answers through its English routes (`show the compiler sqrt route`, `how does the cent compiler handle sqrt`, `how is sqrt handled in the cent compiler`, `why is sqrt unwired in the compile certificate`); `GLM.py -q "show the compiler sqrt route"` exits 0 as `SURFACE toolbox (phrased, after the planner refused)` with `compile sqrt: marks 8/8 met.`.
* `tools compile-sqrt` prints the marks first and `--json` parses; `tests/test_cent_sqrt_route.py`: 12 passed.

### 8.7 Integrity and record (I1)

* Supplied snapshot unchanged (343 non-cache files, 4,824,833 bytes, SHA-256 `71094ca3ba14...`); no supplied byte changed.
* No held check ran, no stored measurement was retaken, no Lean file was written and no Lean verification is claimed.
* Study record, manifest, register and stamps are updated; the next item `catenary_hodge_package/01` is not edited here; `cent_compiler_v12` stays at *lean_written* and is parked waiting only on the owner-side Lean build and optional compiler-side wiring.

| Mark | Result | Evidence |
|---|---|---|
| Q1 | met | operation contract, target interface and registry: 13/13 checks |
| Q2 | met | direct transfer 3/3 fixed vectors via `log-domain-sqrt`, 9/9 checks, automatic and named; exact enclosures within `1/10000` |
| Q3 | met | stage 3 `sqrt` gap reason, interface null; boundary 2 -> 3 unresolved; composition not certified; 1/3 stages |
| Q4 | met | side-by-side comparison and three-stage exact-boundary summary with handoff |
| R1 | met | direct transfer result `pass`, 3/3, 9/9, adapter `cent_compiler/targets/glm.py:log_domain_sqrt`, certificate `partial` |
| R2 | met | stages `scale`/`div`/`sqrt` = `gap`/`pass`/`gap`; div 3/3; boundary 2 -> 3 unresolved; compile `partial` 1/3 |
| R3 | met | exact chain `3/4 * 2 = 3/2`, `(3/2)/(3/8) = 4/1`, `sqrt(4/1) = 2/1`; scale 5/5, sqrt 3/3, div 3/3 |
| R4 | met | supplied snapshot unchanged; zero-domain gap, enclosure tolerance and partial output certificate recorded; no edit, no held check, no new Lean obligation; item parked at `lean_written` |
| A1 | met | 12 tests pass; tool, 4 English routes and CLI answer with marks first; no float site |
| I1 | met | supplied snapshot unchanged; no held check or retake; record updated; item stays `lean_written` |

**Still open.** The owner-side `scripts/rebuild_lean.sh` and `intake confirm-build cent_compiler_v12` step, and the optional compiler-side wiring that would declare the `scale` and `sqrt` stage interfaces and map compile `sqrt` to its passing `log-domain-sqrt` adapter. The `sqrt` route itself is already settled for the GLM without that change.
