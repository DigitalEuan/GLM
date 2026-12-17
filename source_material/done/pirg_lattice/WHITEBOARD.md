# pirg_lattice development whiteboard

Last updated: 2026-12-11
Working copy: `/home/ubuntu/pirg_lattice_workspace/repo/source_material/ToDo/hiding_in_floats/pirg_lattice`
Remote source: `https://github.com/DigitalEuan/GLM/tree/main/source_material/ToDo/hiding_in_floats/pirg_lattice`

## Project goal

Build and validate exact-rational and integer machinery for discrete numerical decisions. The system must issue a sound certificate or return `inconclusive`; it must not infer a decision from a rounded value when the exact structure cannot support that decision.

## Working rules

- The GitHub source remains untouched until Euan explicitly approves any commit or push.
- This working copy is the development and review area.
- Every generated result used as evidence must remain available as a reproducible file.
- Scientific claims must be labelled as validated, empirical, or conjectural.
- Work proceeds in phases, with a review checkpoint after each phase.
- Re-read the project specification and ledger before finalising each major phase.

## Current baseline

- Python application test: **26/26 groups pass**.
- Repository checkout: `main` at commit `ff7548f` before the current Phase 5 changes.
- Python package invocation requires the package parent directory on `PYTHONPATH`.
- Independent JavaScript check: **passes** after replacing the broken modular inverse and truncating round-trip example.
- The Phase 1–4 snapshot is saved on GitHub at commit `ff7548f`; current Phase 5 edits remain in this isolated working copy until review.

## Development phases

### Phase 1 — Reproducible baseline

Status: **complete; awaiting Euan review**

Acceptance criteria:

- [x] Independent JavaScript check validates an exact rational identity.
- [x] Independent JavaScript modular-inverse and bounded reconstruction checks pass.
- [x] README documents the correct package-root test command.
- [x] Theorem ledger is audited against executable tests and open work is explicit.
- [x] Python and JavaScript checks pass from documented commands.
- [x] The whiteboard records the evidence and any remaining baseline limitations.

### Phase 2 — Exactness contracts

Status: **complete; awaiting Euan review**

Define and property-test reduced-rational, certificate-soundness, reconstruction, orbit, and radix invariants.

Pilot acceptance criteria:

- [x] Tests are deterministic and require only the Python standard library.
- [x] Generated cases use a fixed seed and report the seed and case counts.
- [x] Every certificate returned by `decide()` agrees with exact comparison.
- [x] Brackets preserve Farey determinant and enclosure invariants.
- [x] Modular reconstruction round-trips generated admissible ratios.
- [x] Radix termination and orbit recurrence invariants hold on generated cases.
- [x] The pilot is replayable from a documented command.

### Phase 3 — Open ledger items

Status: **complete; awaiting Euan review**

Promote T2 into executable tests, formalise T3 hypotheses, design the quadratic horizon battery for P7, and specify falsification tests for C1–C4.

Execution order:

- [~] T2: implement a height-refinement proxy; original tri-graded operators are absent, so the full diamond regression is blocked.
- [x] T3: state hypotheses and executable anchor/congruence checks without claiming the full theorem.
- [x] P7: define the quadratic horizon battery, budgets, observables, and stopping rules.
- [x] C1–C4: define provisional mappings, falsifiers, and evidence labels for each conjecture.
- [x] Re-read the preregistration, theorem ledger, and whiteboard before Phase 3 review.

### Phase 4 — Experiment runner

Status: **complete; awaiting Euan review**

Add deterministic experiment commands, metadata, JSON outputs, replay checks, and separate cost/certification measurements.

Pilot acceptance criteria:

- [x] A standard-library runner regenerates the E5b quadratic-cap battery.
- [x] Output JSON includes experiment identity, parameters, seed, model, and per-row measurements.
- [x] Replay checks validate the cap-step law from generated output.
- [x] Exact-cost measurements are kept separate from certificate/soundness measurements.
- [x] The runner is documented and does not overwrite recorded results by default.

### Phase 5 — Demonstration and adversarial tests

Status: **complete; awaiting Euan review**

The next phase will turn the current invariant checks into small, readable
tests that show the protocol operating on concrete inputs. Each case will
print the exact input, the returned label, the relevant certificate or
`inconclusive` reason, and an independently computed truth value.

Planned test cases:

- a near-boundary pair at `2^-60` where exact arithmetic separates two cases
  that binary64 cannot distinguish;
- a coarse-cap case that must return `inconclusive` rather than guess;
- a terminating decimal fraction and a repeating fraction with their radix
  orbit summaries;
- positive and negative modular reconstruction, including the repaired
  negative-numerator branch;
- a Hensel anchor with a defined lift and a split-prime case that honestly
  returns `None`;
- an E5b cap run showing exact numerator/denominator growth and the replayed
  abort law.

Acceptance criteria:

- [x] Demonstration tests are deterministic and runnable with one documented command.
- [x] Every case displays exact input, result, and independently checked truth.
- [x] At least one certificate, one honest `inconclusive`, and one honest
  undefined operation are visible in the output.
- [x] The tests include an adversarial float comparison without using floats
  in the exact decision path.
- [x] Generated demonstration data remains available under `results/generated/`.

### Phase 6 — Missing-definition recovery and formal checks

Status: **complete; awaiting Euan review**

Recover the original T2 rewrite operators and C1–C4 draft if they are
available in the parent study or Git history. If recovered, implement the
actual diamond regression and replace the provisional conjecture mapping with
the original statements. If they are not recovered, keep the blockers explicit
and add formal proofs only for the definitions that are present.

Phase 6 results:

- [x] Searched the isolated project, parent exact-arithmetic study, and
  relevant tracked remote paths for the original T2 and C1–C4 definitions.
- [x] Confirmed that the original T2 rewrite operators and diamond generator
  remain absent.
- [x] Confirmed that the authoritative C1–C4 draft remains absent; only the
  provisional mapping and falsifiers are available.
- [x] Added exact finite proof obligations for implemented definitions.
- [x] Recorded the absence of a Lean, Coq, or Isabelle executable.
- [x] Documented the formal-check scope and non-claims in
  `spec/PHASE6_FORMAL_CHECKS.md`.

Finite exact-check evidence:

- 4,128 reductions;
- 1,176 Farey brackets;
- 3,528 decision cases;
- 1,960 reconstructions;
- 4,224 radix/orbit cases;
- 768 defined anchors and 132 undefined split-prime anchors.

These are executable finite proof obligations for present definitions. They
are not universal formal proofs and do not replace the missing T2 or C1–C4
specifications.

### Phase 7 — Research deliverable

Status: planned

Prepare the why/how/results paper in Overleaf-ready form, with explicit limits and evidence tiers.

## Decisions

- Phase 1 starts with the known JavaScript defect rather than adding new mathematical scope.
- The JavaScript check will use exact `BigInt` numerator/denominator arithmetic and a bounded reconstruction witness.
- The package remains base-10-specific unless a later design review approves radix parameterisation.
- The current snapshot may be committed and pushed to the configured GitHub
  remote at Euan's explicit request; future uploads still require approval.

## Findings log

| ID | Finding | State | Evidence |
|---|---|---|---|
| F1 | Core Python test suite passes | confirmed | `python -m pirg_lattice.app_test`, 26/26 groups |
| F2 | JavaScript modular inverse is broken | confirmed | `node independent_check.js`, division by zero |
| F3 | JavaScript round-trip example truncates `1/3` | confirmed | source inspection and output `false` |
| F4 | README test command is incomplete from repository root | confirmed | import fails without package parent on `PYTHONPATH` |
| F5 | Independent JavaScript verifier now passes | confirmed | exact BigInt round-trip and bounded reconstruction |
| F6 | T2 ledger wording overstated its stub status | corrected | round-3 records 500/500 diamonds; executable extraction remains open |
| F7 | Negative-numerator branch of `reconstruct_mod()` was unsound | repaired | contract regression for `-39/29` modulo `10009` |
| F8 | Contract pilot passed 2,750 scheduled cases | confirmed | seed `20261211`; standard-library-only runner |
| F9 | Original T2 rewrite operators and C1–C4 draft are absent from this subtree | blocked | targeted tree search and parent-study cross-reference |
| F10 | T2 height-refinement proxy and T3 anchor audit pass | confirmed | 500 proxy cases; 200 anchor cases; 477 defined congruence checks |
| F11 | P7 and provisional C1–C4 batteries now have frozen falsifiers | specified | `spec/PHASE3_LEDGER_PLAN.md`; no new confirmatory run |
| F12 | Legacy E5b `bits_at_cap` field mixed numerator and denominator conventions | corrected | regenerated runner exposes both lengths and their maximum |
| F13 | E5b pilot cap-step law holds for both recorded quadratic models | confirmed | generated JSON replay; 6 rows per model; `cap_step = log2_budget - 1` |
| F14 | E5b pilot measures exact-state cost only | confirmed | output metadata marks certification measurements as not measured |
| F15 | Existing tests verify invariants but do not yet present a compact user-facing demonstration matrix | confirmed | `app_test.py` passes 26/26 groups but mixes many cases and does not print truth/certificate evidence together |
| F16 | The most useful next development is an adversarial demonstration phase | planned | exact-vs-float boundary, inconclusive cap, residue reconstruction, anchor honesty, and E5b cost cases |
| F17 | Demonstration runner covers all planned Phase 5 evidence classes | confirmed | 11 deterministic cases; certificates, inconclusive, undefined anchor, float collapse, radix, reconstruction, and E5b output |
| F18 | Original T2 and authoritative C1–C4 definitions were not recovered | confirmed blocker | bounded source audit across project, parent study, and relevant tracked remote paths |
| F19 | Present exact-rational contracts pass finite exact proof obligations | confirmed | `formal_checks.py`; 15,916 finite observations reported in `spec/PHASE6_FORMAL_CHECKS.md` |

## Review gates

- **Phase 1 review:** after the independent checks, README, and ledger audit are complete.
- **Phase 2 review:** after property tests and exactness contracts are defined and passing.
- **Phase 3 review:** before any large experiment battery is run.
- **Phase 4 review:** before interpreting new numerical results.
- **Final specification review:** re-read README, preregistration, theorem ledger, and this whiteboard before delivery.
- **Phase 6 review:** after the recovery audit, finite exact checks, and explicit non-claims are complete.

## Change log

- 2026-12-11: Whiteboard created; Phase 1 opened; baseline recorded.
- 2026-12-11: Phase 1 fixes applied; Python 26/26 and JavaScript checks pass; ledger audited.
- 2026-12-11: Phase 2 approved; deterministic exactness-contract pilot opened.
- 2026-12-11: Pilot exposed the rational-reconstruction modulus precondition; the test now uses `m=10009` for height bound `h=40` and records the admissibility rule.
- 2026-12-11: Pilot found and repaired a real negative-numerator bug in `reconstruct_mod()`; a regression case is now part of the contract pilot.
- 2026-12-11: Corrected the orbit pilot to check the final-to-cycle-start transition because `orbit()` returns unique residues plus `(mu, lambda)` metadata.
- 2026-12-11: Phase 2 pilot passed 2,750 scheduled cases; repaired negative reconstruction; documented the contract runner.
- 2026-12-11: Phase 3 approved; ledger work opened in T2 → T3 → P7 → C1–C4 order.
- 2026-12-11: Phase 3 proxy/audit passed; P7 and provisional C1–C4 plans specified; missing T2 operators and original C1–C4 draft recorded as blockers.
- 2026-12-11: Phase 4 approved; deterministic E5b runner pilot opened.
- 2026-12-11: E5b outputs regenerated after replacing ambiguous `bits_at_cap` with numerator, denominator, and maximum bit lengths; replay passed for both six-row batteries.
- 2026-12-11: E5b cost measurements were explicitly separated from certification measurements; Phase 4 pilot acceptance criteria passed and review gate opened.
- 2026-12-11: Euan authorised uploading the isolated snapshot; post-Phase-4 review identified a demonstration/adversarial test phase as the next development target.
- 2026-12-11: Phase 5 demonstration runner implemented; 11 cases passed and replayed from `results/generated/phase5_demonstrations.json`.
- 2026-12-11: Phase 6 recovery audit completed; missing T2/C1–C4 definitions were not found; exact finite proof obligations passed and formal scope was documented.
