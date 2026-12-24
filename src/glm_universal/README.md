# `glm_universal` — GLM-3+, the Universal MOG-Cube Geometric Language Machine

## Tier 0 — the coarse read

**Question.** What is in the package, and what state is each sub-package in?

**Verdict.** No float on any path that feeds a result.

**Deciding figure.** Eleven sub-packages, every published number recomputed on demand by a `*_report` function rather than quoted.

**Recomputed by.** `glm_universal.figures.package_figures`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 24 December 2026 (repository tidy-up: the package README rewritten to the current tree, with the current sub-package table, navigation, counts and links).*

**Version:** 1.23.0
**Author:** Euan R. A. Craig (DigitalEuan), Auckland, New Zealand
**Parent:** [`../../README.md`](../../README.md)
**Repository map:** [`../../GLM_REPOSITORY_MAP.md`](../../GLM_REPOSITORY_MAP.md)

## About

`glm_universal` is the Python package of the Geometric Language Machine (GLM).
The GLM is a reasoning system built on an exact substrate: the extended binary
Golay code, the Leech lattice, and exact integer and rational arithmetic. It
answers from its registers and from derivations, and it refuses when no
derivation is licensed.

The package declares eleven sub-packages in `__all__`: `substrate`,
`data_objects`, `reasoning`, `semantics`, `recipe`, `language`, `runtime`,
`migration`, `benchmarks`, `capabilities` and `evaluation`. The instrument and
support sub-packages sit beside them: `corpus`, `signoff`, `knowledge`,
`intake`, `engineering`, `sandbox` and `wheels`. `tests` holds the test suite,
and `examples` holds the demonstration scripts.

Standard library only. No float on any path that feeds a result. No randomness
anywhere. Every published number is recomputed on demand by a `*_report`
function rather than quoted.

The aim is in [`../../AIM.md`](../../AIM.md), the build order in
[`../../BUILD_ORDER.md`](../../BUILD_ORDER.md), and the engines already in the
tree in [`../../CAPABILITY_MAP.md`](../../CAPABILITY_MAP.md). The system as it
is now is in [`../../SYSTEM.md`](../../SYSTEM.md). Open work is in
[`../../STATUS.md`](../../STATUS.md) and [`../../WORK.yaml`](../../WORK.yaml).

## Where to start

| read | what it answers |
|---|---|
| [`../../README.md`](../../README.md) | the repository, the system and the way in |
| [`../../AIM.md`](../../AIM.md) | what we build, the two measures, and how a round is judged |
| [`../../ENTRY.md`](../../ENTRY.md) | what to read, in what order, and what may be skipped |
| [`../../SYSTEM.md`](../../SYSTEM.md) | every instrument and its current figure |
| [`../../DIGEST.md`](../../DIGEST.md) | every document at tier 0, on one page |
| [`../../GLM_REPOSITORY_MAP.md`](../../GLM_REPOSITORY_MAP.md) | the tree's five faces and where a new file goes |
| [`../../FIGURES.md`](../../FIGURES.md) | every count the documentation quotes, recomputed |
| [`tests/README.md`](tests/README.md) | the per-file table of the test suite |
| [`../lean/RequestProject/GLM/README.md`](../lean/RequestProject/GLM/README.md) | the Lean development |

## Before you run a command

* Run commands from the repository root with `PYTHONPATH=src` (`src/GLM.py`
  adds it itself).
* **The standing checks are held** (the owner's decision; see
  [`../../AGENTS.md`](../../AGENTS.md) §0). `corpus --check`, `--refresh`,
  `--write` and `--remeasure`, the cache census, the pinned takes and sign-off
  runs do not run without the owner's word. Read-only commands such as
  `tools brief`, `signoff --verify` and `tools layout` still answer.
* Need `pyyaml` and `pytest`? Create a virtual environment once:
  `python3 -m venv .venv && .venv/bin/pip install -q pyyaml pytest`.

## What is in the package

| package | what it holds | README |
|---|---|---|
| `substrate/` | exact integer and F₂ linear algebra, Golay code, MOG trio and sextet, Leech lattice, digit stack, higher-dimension rungs, isomorphism and superposition | [`substrate/README.md`](substrate/README.md) |
| `data_objects/` | registers of carriers: physics (**726 quantities**), chemistry (118 elements and 52 diatomics), **51 molecules**, mathematics, lexicon, spatial, harmonics and economics; frozen exact-rational snapshots | [`data_objects/README.md`](data_objects/README.md) |
| `reasoning/` | substrate-native reasoning and measured study instruments: product algebra, metric, analogy, verifier, coherence, layers, exact reals, deep holes, LLVQ, Lean addressing and more | [`reasoning/README.md`](reasoning/README.md) |
| `semantics/` | the meaning carrier, reference resolution, relations with witnesses, the grounded graph and the audit of the inherited concept graph | [`semantics/README.md`](semantics/README.md) |
| `recipe/` | a declarative domain description, its shared primitives, and one generic path from a description to carriers, readings, audit, query surface and refusal boundary | [`recipe/README.md`](recipe/README.md) |
| `language/` | declarative question shapes (and an infix form for notations) with the generic matchers that read them | [`language/README.md`](language/README.md) |
| `runtime/` | parser, session, Three Column Thinking engine and the `GLM.py` CLI; **<!--figure:query-kinds-->32 query kinds<!--/figure-->**, **<!--figure:report-subjects-->68 report subjects<!--/figure-->** over **<!--figure:registers-->8 registers<!--/figure-->** | [`runtime/README.md`](runtime/README.md) |
| `migration/` | the repository's stored state, migrated literally into canonical form | [`migration/README.md`](migration/README.md) |
| `benchmarks/` | five scored task suites with declared evidence tiers, baselines and findings | [`benchmarks/README.md`](benchmarks/README.md) |
| `capabilities/` | 36 capability probes (23 hold, 13 break): what the machine can do and the exact place each thing it cannot do stops | [`capabilities/README.md`](capabilities/README.md) |
| `evaluation/` | **<!--figure:evaluation-cases-->245 CLI cases<!--/figure-->** over all query kinds and report subjects, each in a fresh interpreter | [`evaluation/README.md`](evaluation/README.md) |
| `corpus/` | documents as data: inventory by rule, generated blocks, inline figures, Leech addresses, measurement cache, checks and gate | [`corpus/README.md`](corpus/README.md) |
| `signoff/` | the sign-off ledger: a digest over each test file's dependencies, so only changed units run, and `--release` verifies every unit | — |
| `knowledge/` | the corpus as what the GLM knows: counted, not trained; the `corpus` query kind | [`knowledge/README.md`](knowledge/README.md) |
| `intake/` | the intake pipeline and ledger for supplied material (D22) | — |
| `engineering/` | electrical and mechanical formula wheels, exact Smith chart, delta-sigma audio loop, and the question surface | — |
| `sandbox/` | occupants worth running but not yet worth relying on; no module that computes an answer imports them | [`sandbox/README.md`](sandbox/README.md) |
| `wheels/` | all wheels in one place: the engineering and domain wheels, their junctions and provision wheels | — |
| `tests/` | **<!--figure:test-files-->480 test files<!--/figure-->**, with per-file counts and what each file checks | [`tests/README.md`](tests/README.md) |
| `examples/` | six runnable demonstration scripts and a generated transcript | [`examples/README.md`](examples/README.md) |

## Quick start

The CLI entry point (`GLM.py`) lives at the repository root (`src/GLM.py`), not
inside this folder. From that root:

```bash
PYTHONPATH=src python3 src/GLM.py -q "report benchmarks" -c 1
PYTHONPATH=src python3 src/GLM.py -q "pi groups force, mass, acceleration, length, time"
PYTHONPATH=src python3 -m pytest src/glm_universal/tests -q
PYTHONPATH=src python3 src/glm_universal/examples/demo_tct.py
PYTHONPATH=src python3 -m glm_universal.benchmarks
PYTHONPATH=src python3 -m glm_universal.tools brief
```

From Python:

```python
from glm_universal.runtime import GeometricSession

sess = GeometricSession()
print(sess.ask("velocity : acceleration :: momentum : ?").answer)
print(sess.ask("report information loss").answer)
```

## Architecture

```
src/glm_universal/
├── README.md                  ← you are here
├── __init__.py                ← package-level exports, __version__
├── constants.py               ← D21: one place for constants, paths and pinned values
├── figures.py                 ← recomputes every documented count; writes FIGURES.md
├── layout.py                  ← the repository map as a rule
├── tools.py                   ← command line for the study instruments
├── integrity.py               ← the one place a digest is computed (D3)
├── derived.py                 ← guard on the derived-artefact layer
├── lean_check.py              ← static check of the Lean tree
├── substrate/                 ← STEP 1: the algebraic and geometric foundation
├── data_objects/              ← STEP 2: typed carriers over the substrate
├── reasoning/                 ← STEP 3: substrate-native reasoning and study instruments
├── semantics/                 ← STEP 3½: meaning as the encoded thing
├── recipe/                    ← STEP 3¾: the domain description made an object
├── language/                  ← STEP 3⅞: the question shape made an object
├── runtime/                   ← STEP 4: query processing, reports and TCT
├── migration/                 ← STEP 5: the stored state, brought in literally
├── benchmarks/                ← STEP 6: scored task suites
├── capabilities/              ← STEP 7: where the machine stops
├── evaluation/                ← STEP 8: the machine measured from outside
├── corpus/                    ← documents as data: checks, blocks, addresses, gate
├── signoff/                   ← the sign-off ledger over the suite
├── knowledge/                 ← the corpus as what the GLM knows
├── intake/                    ← the intake pipeline for supplied material
├── engineering/               ← formula wheels, Smith chart, delta-sigma and ask
├── sandbox/                   ← worth running, not yet worth relying on
├── wheels/                    ← the engineering and domain wheels, with junctions
├── tests/                     ← the test suite and its per-file table
└── examples/                  ← demonstration scripts
```

Each sub-package README lists its modules, commands and measured figures. The
CLI entry point at the repository root (`src/GLM.py`) is also part of this
package's surface; it is a thin shell over `runtime/`.

Sub-packages read in one direction: `substrate` and `data_objects` are the
floor; `semantics`, `language` and `recipe` build on them; `reasoning` reads
all three; `runtime` runs the result; `knowledge`, `corpus`, `intake` and
`signoff` measure and guard it.

## What the system does

* **Substrate.** The extended binary Golay [24,12,8] code (4,096 codewords,
  759 octads), complete decoding that refuses rather than guesses past the
  packing radius, the Leech lattice Λ₂₄ with its 196,560 minimal vectors built
  three ways, the MOG trio and sextet, and the exact 10-plane 2-adic digit
  stack.
* **Registers.** Physics (**726 quantities**), chemistry (118 elements and 52
  diatomics), **51 molecules**, mathematics, lexicon, spatial, harmonics and
  economics — **<!--figure:registers-->8 registers<!--/figure-->** in all.
  Absent measurements stay absent; a gap is not decoded as a zero.
* **Reasoning and meaning.** Exact rational reasoning over the substrate:
  proportional analogy, the Griess metric, the Norton–Sakuma 2A algebra,
  coherence measures, dimension layers and exact real numbers. In the meaning
  layer, notation is resolved to a meaning or refused with a reason, and every
  relation carries the arithmetic that re-derives it.
* **Runtime.** **<!--figure:query-kinds-->32 query kinds<!--/figure-->** and
  **<!--figure:report-subjects-->68 report subjects<!--/figure-->**. Every
  query is answered three times (Three Column Thinking): **Language** (the
  chain in plain English), **Mathematics** (exact rational statements) and
  **Script** (self-contained Python that recomputes the answer in a fresh
  interpreter and asserts it against column 2).
* **Measurement and proof.** **<!--figure:evaluation-cases-->245 CLI cases<!--/figure-->**
  run the machine end to end in fresh interpreters; 36 capability probes locate
  where it can and cannot answer; five benchmark suites score 2,390 tasks; and
  the formal counterpart is <!--figure:lean-files-->435 Lean files<!--/figure-->
  with 0 `sorry`. The Lean address book parses
  <!--figure:lean-declarations-->9,859<!--/figure--> declarations and gives
  each one a deterministic 24-coordinate Leech address.
* **Corpus and ledger.** The documents are held as data: classified by rule,
  addressed, generated where they can be, and checked. The sign-off ledger
  records a digest over each test file's dependencies, so a unit that has not
  changed need not run again, and a unit that has changed cannot be reported as
  green.

Refusals are results: they mark a boundary and state its reason. The measured
capabilities and boundaries are in
[`../../CAPABILITY_ASSESSMENT.md`](../../CAPABILITY_ASSESSMENT.md) and
[`../../REASONING_CAPABILITY.md`](../../REASONING_CAPABILITY.md).

## Tests

The suite has <!--figure:test-files-->480 test files<!--/figure-->; per-file
counts and what each file checks are in
[`tests/README.md`](tests/README.md). Every count quoted anywhere in the
documentation is recomputed in [`../../FIGURES.md`](../../FIGURES.md).

The sign-off ledger groups the suite by dependency. `signoff --plan` reads the
ledger, `signoff --run` runs only the stale test files, and `signoff --close`
runs what is owed with the exhaustive cases on. These commands are held with
the standing checks (see [`../../AGENTS.md`](../../AGENTS.md) §0).

## Design invariants

| Invariant | Enforced by |
|---|---|
| Exact arithmetic only (`int`, `Fraction`) | `class_stack` raises `TypeError` on float |
| No randomness anywhere | AST scan of every module for a `random` import |
| Standard library only | AST scan against an allow-list |
| Facts computed, not quoted | `*_report` functions recompute on demand |
| Generated column-3 scripts are float-free | `script_is_exact` scans them by AST |
| A benchmark cannot report a score without a declared evidence tier | `benchmarks/harness.py` |

## Provenance and further reading

Ported and unified from earlier GLM trees: `workflow/GLM/glm_lean/` (GLM-1,
GLM-2, GLM-3), `workflow/GLM/glm_machine/` (GLM v37), `workflow/GLM/GMHGL/` (UBP
substrate engine), `workflow/GLM/data_object/` (encoding experiments, MOG cube,
spatial arithmetic) and `light/aristotle_01/` (Y constant, Lean 4 verification).

The formal counterpart — the same definitions stated and proved as theorems in
Lean 4, <!--figure:lean-files-->435 Lean files<!--/figure--> — is in
[`src/lean/RequestProject/GLM/`](../lean/RequestProject/GLM/README.md), with its
own README; there is no second copy. The build runs on the owner's machine
(`lake build` or `scripts/rebuild_lean.sh`); Lean is not installed in this
workspace. The write-ups are in [`../../studies/`](../../studies/) at the
repository root, indexed by [`../../ENTRY.md`](../../ENTRY.md).

The package's version history — every round from v0.4.0 to the present — is in
[`../../archive/PACKAGE_README_ARCHIVE.md`](../../archive/PACKAGE_README_ARCHIVE.md),
under *The `glm_universal` package README's own changelog*.

This README names its parent ([`../../README.md`](../../README.md)) and links
to every sub-package README. Each of those carries a tier-0 block, and all
appear as rows of the generated [`../../DIGEST.md`](../../DIGEST.md). The
corpus system checks the chain (`python3 -m glm_universal.corpus --check`,
held with the standing checks) and rebuilds everything derived with
`--refresh`.
