# cent compiler unread folders — patches, refutation ledger and capability registry, read without the owner's Lean build

## Tier 0 — the coarse read

**Question.** What do the three unread folders of the supplied `cent_compiler_v12` item — `patches/`, `review/` and `tools/` — hold, are their claims true and exact, and can their results be made available to the GLM without editing the supplied compiler or running the owner-side Lean build?

**Verdict.** Measured exactly and read only: the three folders are read and their claims hold; `scale` is declared `implemented_tested` in the capability registry but refused as an unknown operation contract by the transfer lookup; the supplied item is unchanged and all six marks P1, R1, C1, C2, A1 and I1 are met.

**Deciding figure.** `d10_unblock.patch` has 343 sections (314 mode-only, 29 changed, 73 hunks, 7 new files), is a superset of `d8` and `d9`, and its reverse dry-run checks 339 files with exit 0 and 0 failed hunks; the refutation ledger is `ok` with 13 instances, 8 generated negatives, 10 derived obligations and 0 authored; the capability registry has 29 atomic and 12 composite primitives, 41 contracts all `implemented_tested`, and tiers 13/8/5/3, yet the transfer lookup knows 10 names and refuses `scale` as an unknown operation contract. The supplied item is unchanged: 343 non-cache files, 4,824,833 bytes, SHA-256 `71094ca3ba14…`.

**Recomputed by.** `glm_universal.reasoning.cent_unread_folders.report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 28 December 2026 (T12: the tier-0 verdict is quoted in the body, so the stronger tier contract holds).*

**The answer, in short.** Measured exactly and read only: the three folders are read and their claims hold; `scale` is declared `implemented_tested` in the capability registry but refused as an unknown operation contract by the transfer lookup; the supplied item is unchanged and all six marks P1, R1, C1, C2, A1 and I1 are met.


---

*Created 20 December 2026 by the intake round of Phase 417 (directives D13, D22 and D23): the pre-registration of the three unread folders left by `cent_compiler_v12` in `CENT_WHEELS_STUDY.md` §The folders, one at a time, written before any module of this round exists.*

*Last altered 20 December 2026 (Phase 417: the result, tables, checks, boundaries and marks P1–I1 are recorded in §8).*

## 0. What this document is

A **pre-registration** for one follow-up study on the supplied item `cent_compiler_v12`, which stands at *lean_written* in `source_material/INTAKE.yaml`. `CENT_WHEELS_STUDY.md` records every folder of the item in its D23 register; three folders are still `unread`: `patches/` (three patch files and a README), `review/` (one Python file) and `tools/` (one Python file). `CENT_OPEN_PARTS_STUDY.md` evaluated the four open parts (compiler/tests, SPICE, applications, notes) and `CENT_CERTIFICATE_GAPS_STUDY.md` explained the two certificate gaps. This round reads the three remaining folders, verifies their own claims exactly, and puts their work on the GLM's answering path if it works.

This round does not edit the supplied compiler, does not claim a clean square-root certificate, and does not claim Lean verification.

## 1. What the item offers, and what is taken

The three folders hold:

* `patches/README.md` and three `git diff` patches (`d8_origination.patch`, `d9_origination.patch`, `d10_unblock.patch`); the README says `d10` is the newest and superset, applied 14 November 2026, that 314 of 343 entries are mode-only, and that it adds the D8/D9/D10 origination work and W42.
* `review/refuter_demo.py`, a working Tier-D demonstration that prints the generated refutation ledger from `cent_compiler.refutation.build_ledger`.
* `tools/export_capabilities.py`, which renders the compiler's capability registry from `cent_compiler.vocabulary.capability_report` to JSON.

**What is taken this round:**

* exact patch statistics, subset checks, presence of the added files, and a reverse dry-run of `d10` against a scratch copy of the supplied tree;
* the refutation ledger's own JSON, its schema, counts, witnesses and derived obligations;
* the capability registry's own JSON: primitives, tiers, statuses and contracts, plus a reconciliation against the compiler's transfer operation lookup for `scale`, `sqrt` and `div`;
* an exact read-only audit module, three GLM tools with English routes, and a CLI;
* a snapshot of the supplied item's non-cache files showing that no supplied byte changed.

**Left open:** the owner's `scripts/rebuild_lean.sh` and `confirm-build cent_compiler_v12` step; a compiler-side change that would make the square-root certificate clean; and any claim about a fabricated or measured device, or any SPICE simulation.

## 2. The questions

* **Q1.** Do `d8` and `d9` carry only changes that `d10` also carries, and does `d10` match the current supplied tree?
* **Q2.** What does the generated refutation ledger hold, and are its counts, witnesses and obligations internally consistent?
* **Q3.** What does the capability registry declare, and does its declared support match the compiler's transfer operation lookup?
* **Q4.** Can the GLM answer questions about the patches, the refutation ledger and the capability registry exactly through tools with English routes, without changing supplied bytes or claiming a held check?

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| **P1** | the patches | `d10_unblock.patch` has 343 sections, 314 mode-only sections, 29 changed files, 73 hunks and 7 new files; its changed paths contain all changed paths of `d8` and `d9`; all 7 new files exist in the supplied tree; a reverse dry-run of `d10` (the four absent `.DS_Store` mode sections dropped) checks 339 files with exit 0 and no failed hunk |
| **R1** | the refutation ledger | `review/refuter_demo.py --json` exits 0; schema `cent-tier-d-ledger/1`, generator `tier-d-witness-search`, `ok` true; 13 instances, 8 generated negatives, 6 hand-declared negatives (`exceeds_hand_declared` true), 10 derived obligations (8 `observable-separation`, 1 `bounded-state`, 1 `mean-reconstruction`), 0 authored obligations, 1 retired lead `nematic-q-tensor-bounding-box`; every negative has a schema `cent-tier-d-witness/1` witness with two different values, and every obligation has schema `cent-tier-d-obligation/1` and `authored` false |
| **C1** | the capability registry | `tools/export_capabilities.py` exits 0; schema `cent-capabilities/1`; 29 atomic and 12 composite primitives; 41 contracts whose names equal the primitive set; all 41 statuses are `implemented_tested`; the four tier sizes are 13, 8, 5 and 3; `scale`, `sqrt` and `div` each have a contract with status `implemented_tested` |
| **C2** | registry and transfer lookup reconciliation | the compiler's own `cent transfer scale` request is refused as an unknown operation contract; the lookup's known operation list has 10 names; `scale` is in the 41-name registry but absent from the lookup; `sqrt` and `div` are in both and pass transfer validation 3 of 3; the audit records the mismatch rather than treating the registry as a promise of transfer support |
| **A1** | GLM reachability and exactness | `reasoning/cent_unread_folders.py` reports P1, R1, C1 and C2 before the figures, has no float site, and gives exact JSON; `tool compile patches`, `tool compile capabilities` and `tool compile refutations` answer through English routes; `tools compile-folders` (plain and `--json`) answers; focused tests pass |
| **I1** | integrity and record | every non-cache supplied file under `source_material/ToDo/cent_compiler_v12/` has the same recorded digest before and after; no supplied byte is edited; no held check runs; no Lean file or Lean verification is claimed; the register in `CENT_WHEELS_STUDY.md` moves `patches/`, `review/` and `tools/` from `unread` to `taken`; the study, manifest, intake record, `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md` and tests README record the result; the item stays at *lean_written* |

All six marks are expected to be read from the output; a missed mark is reported as a missed mark, not hidden.

## 4. Controls

* **Known superset.** If `d10` is the newest patch, every changed path of `d8` and `d9` must be in `d10`.
* **Known applied tree.** The reverse dry-run of `d10` on a scratch copy must pass with no failed hunk; the four `.DS_Store` mode-only sections are named and dropped because those files are not supplied.
* **Ledger internal consistency.** The ledger's own `ok` must be true only when the generated negatives exceed the 6 hand-declared ones, exactly one lead is retired, and no obligation is authored; the audit checks the fields, not just the flag.
* **Registry/lookup mismatch.** The capability registry must be read as a declaration; the compiler's transfer lookup is a separate check. `scale` must be found in the registry and refused by the lookup, so the audit cannot pass by copying one list.
* **Supplied-byte snapshot.** A digest over every non-cache file of the supplied item is read before and after the probes and must match; scripts and compiler run with bytecode writing disabled.

## 5. Lean obligations

No Lean file is written this round. The supplied item's existing Lean obligations and the owner's build record remain open; this audit claims no Lean verification and uses exact JSON values and integer counts checked by execution.

## 6. What this round does not do

* It does not run `lake build`, a held corpus check, the cache census, a pinned take or a sign-off gate; it does not retake or change a stored measurement.
* It does not edit, rename or date any file under `source_material/ToDo/cent_compiler_v12/`, and creates no new file there; supplied scripts and compiler run with `PYTHONDONTWRITEBYTECODE=1`.
* It does not import any supplied Python module from `source_material/`; it reaches the supplied scripts and compiler only through `cent_bridge` subprocesses.
* It does not claim a clean square-root certificate, a composed transfer certificate, a fabricated or measured device, or a SPICE simulation.
* It does not change `tool compile`, `tool compile gaps` or their existing answers and marks.

## 7. Files

* `source_material/ToDo/cent_compiler_v12/patches/`, `review/`, `tools/` — the supplied folders, read only.
* `studies/CENT_UNREAD_FOLDERS_STUDY.md` — this study; `studies/CENT_UNREAD_FOLDERS_STUDY.yaml` — its manifest.
* `studies/CENT_WHEELS_STUDY.md` — the D23 folder register, whose three rows move to `taken`.
* `studies/CENT_OPEN_PARTS_STUDY.md`, `studies/CENT_CERTIFICATE_GAPS_STUDY.md` — the earlier studies.
* `src/glm_universal/cent_bridge.py` — the compiler bridge; adds read-only subprocess calls for the two supplied scripts.
* `src/glm_universal/reasoning/cent_unread_folders.py` — the new audit module and report.
* `src/glm_universal/runtime/toolbox.py`, `src/glm_universal/tools.py` — the three tools, English routes and `tools compile-folders`.
* `src/glm_universal/tests/test_cent_unread_folders.py` — the focused tests.
* `src/glm_universal/tests/test_connected_machine.py` — the literal module set.
* `source_material/INTAKE.yaml`, `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md`, `src/glm_universal/tests/README.md` — the record.

## 8. The result

**Verdict.** Measured exactly and read only: the three folders are read and their claims hold; the registry/transfer mismatch on `scale` is recorded; the supplied item is unchanged. **All six marks P1, R1, C1, C2, A1 and I1 are met.**

### 8.1 The patches (P1)

| Patch | Bytes | Sections | Mode-only | Changed | Hunks | Adds | Deletes | New files |
|---|---|---|---|---|---|---|---|---|
| `d8_origination.patch` | 130,821 | 340 | 329 | 11 | 22 | 1,391 | 22 | 4 |
| `d9_origination.patch` | 262,724 | 342 | 320 | 22 | 52 | 4,660 | 66 | 6 |
| `d10_unblock.patch` | 328,804 | 343 | 314 | 29 | 73 | 6,081 | 355 | 7 |

`patches/README.md` is 1,447 bytes and says `d10` is the newest superset, applied on 14 November 2026, with 314 of 343 entries mode-only. The audit confirms the counts and confirms that all changed paths (and new files) of `d8` and `d9` are subsets of `d10`.

All seven files added by `d10` are present: `cent_compiler/origination.py`, `cent_compiler/origination_scale.py`, `examples/origination/README.md`, `examples/origination/ledger.json`, `examples/origination/ledger_scale.json`, `tests/test_origination.py` and `wheels/W42.json`. The reverse dry-run of `d10` on a scratch copy drops the four absent `.DS_Store` mode-only sections (`.DS_Store`, `cent_compiler/.DS_Store`, `docs/.DS_Store`, `examples/.DS_Store`), checks 339 files, exits 0 and reports 0 failed hunks. As an extra control the supplied `tests/test_origination.py` ran in the scratch copy: 56/56 checks passed, exit 0.

### 8.2 The refutation ledger (R1)

`review/refuter_demo.py --json` exits 0. The ledger has schema `cent-tier-d-ledger/1`, generator `tier-d-witness-search`, and `ok` true. The summary is: 13 instances, 8 generated negatives, 6 hand-declared negatives (`exceeds_hand_declared` true), 10 derived obligations, 0 authored obligations, 1 retired lead.

| Generated negative (probe) | Witness values | Retired lead |
|---|---|---|
| area (`nematic-q-director-x` vs `nematic-q-director-3-4`) | `2/1` vs `66/25` | `nematic-q-tensor-bounding-box` |
| carrier (`kcl-conservation` vs `opamp-summing`) | current vs voltage | — |
| carrier (`kcl-conservation` vs `fluid-continuity`) | current vs flow | — |
| carrier (`opamp-summing` vs `fluid-continuity`) | voltage vs flow | — |
| operation (`log-domain-sqrt` vs `log-domain-arithmetic`) | sqrt vs arithmetic | — |
| code@1/2 (`two-tick-quantized-carry` vs `one-tick-floor-carry`) | `1,1,1,0,0,0` vs `0,1,0,1,0,1` | — |
| law (`mult` vs `div`) | `a*b` vs `a/b` | — |
| law (`sum` vs `difference`) | `a+b` vs `a-b` | — |

The 10 derived obligations are 8 `observable-separation`, 1 `bounded-state` and 1 `mean-reconstruction`; all have schema `cent-tier-d-obligation/1`, `authored` false and a non-empty `derived_from`. Every negative has schema `cent-tier-d-witness/1` and a witness whose two values differ. The ledger's own `ok` condition and the audit's field checks agree.

### 8.3 The capability registry (C1) and its reconciliation (C2)

`tools/export_capabilities.py` exits 0 with schema `cent-capabilities/1`. It declares 29 atomic and 12 composite primitives, 41 contracts whose names equal the primitive set, and every contract has status `implemented_tested`. The tiers are classical 13, conservative 8, continuum 5 and stochastic_topological 3.

* Atomic (29): `sum`, `neg`, `mult`, `scale`, `accum`, `rate`, `wrap`, `spatial`, `exp`, `log`, `sat`, `hysteresis`, `delay`, `grad`, `div_spatial`, `curl`, `laplacian`, `boundary`, `junction_0`, `junction_1`, `gyrator`, `transformer`, `dissipate`, `store_pot`, `store_kin`, `transduce`, `noise`, `quantize`, `entropy`.
* Composite (12): `recip`, `div`, `sqrt`, `eq`, `translinear`, `state_space`, `pid`, `phase_locked_loop`, `transmission_line`, `kalman_observer`, `thermo_electric`, `delta_sigma_modulator`.
* Contracts for `scale`, `sqrt` and `div` each have status `implemented_tested`.

The compiler's own transfer lookup is narrower: a `cent transfer scale` request is refused as an unknown operation contract, and its known list has 10 names: `difference`, `div`, `exp`, `log`, `mult`, `quantized_carry`, `reciprocal`, `sign`, `sqrt`, `sum`.

* 35 registry names are absent from the 10-name transfer lookup, including `scale`; 4 transfer names (`difference`, `quantized_carry`, `reciprocal`, `sign`) are absent from the registry (notice `reciprocal` against the registry's `recip`).
* `scale` is `implemented_tested` in the registry but refused by the transfer lookup as an unknown operation contract: the registry declares primitive support and does not promise a transfer adapter for every primitive.
* `sqrt` and `div` are in both lists and pass the compiler's own transfer validation 3/3 fixed vectors (`sqrt` via `log-domain-sqrt`, `div` via `log-domain-arithmetic`).

### 8.4 Delivery and checks (A1)

* `reasoning/cent_unread_folders.py` reports marks P1, R1, C1 and C2 before the figures, has no float site, caches its exact report, and leaves the supplied item unchanged.
* `tool compile patches`, `tool compile capabilities` and `tool compile refutations` answer through English routes; `tools compile-folders` prints the marks first and accepts `--json`.
* `tests/test_cent_unread_folders.py`: 9 passed in 3.18 s.
* Three direct GLM queries (`were the cent compiler patches applied`, `what operations can the cent compiler implement`, `show the compiler refutation ledger`) each exited 0 through the toolbox route and printed `marks 4/4 met`.

### 8.5 Integrity and record (I1)

* Supplied item snapshot before and after: 343 non-cache files, 4,824,833 bytes, SHA-256 `71094ca3ba14a000c317bfef30bcb64f564692c22f13f7b706c294690e3414d2`; no supplied byte changed and no file was created there. Supplied scripts and compiler ran with `PYTHONDONTWRITEBYTECODE=1`.
* No held check ran, no stored measurement was retaken, no Lean file was written and no Lean verification is claimed.
* The register in `CENT_WHEELS_STUDY.md` §16 moves `patches/`, `review/` and `tools/` from `unread` to `taken`. `tools item-depth` reports 0 unread folders in the 12 recent items; its one remaining missing row is `erdos_lefttosolve_study/raw`, which is not this item.
* The item stays at *lean_written*; its owner-side `scripts/rebuild_lean.sh` and `confirm-build cent_compiler_v12` remain open.

| Mark | Result | Evidence |
|---|---|---|
| P1 | met | d10 343 sections / 314 mode-only / 29 changed / 73 hunks / 7 new files; d8 and d9 subsets; reverse dry-run 339 files exit 0; 56/56 origination checks |
| R1 | met | ledger ok; 13 instances, 8 negatives, 10 derived obligations, 0 authored, 1 retired lead; witness and obligation fields check |
| C1 | met | 29 atomic + 12 composite, 41 contracts, all implemented_tested, tiers 13/8/5/3 |
| C2 | met | scale implemented_tested in registry, refused unknown operation contract by transfer lookup; sqrt and div pass 3/3 |
| A1 | met | 9 focused tests pass; three tools, routes and CLI answer; no float site |
| I1 | met | supplied snapshot unchanged; register rows taken; no held check; record updated; stage stays `lean_written` |

**Still open.** The compiler-side change that would make the square-root certificate clean (including giving `scale` a transfer contract or correcting the registry's claim about transfer support, and wiring `sqrt`), and the owner's Lean build and `confirm-build cent_compiler_v12` step. The `erdos_lefttosolve_study/raw` register row is separate open work.
