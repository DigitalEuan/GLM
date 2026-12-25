# formula_wheel — the split: four exact layers and the evidence schema

## Tier 0 — the coarse read

**Question.** Can the `formula_wheel` item be split under owner direction D-008: run the 41 preregistered cases through four exact, read-only layers (the exact standalone reference, raw EXT10, EXT10 + rank/P/T/C, and the full 24-coordinate carrier); formalize the eleven evidence-envelope fields as a lightweight schema check against the existing protocol hashes; and keep Priority 2 and Priority 5 deferred with no measured RF validation or Lean verification claimed?

**Verdict.** All four marks hold. The read-only adapter `engineering/formula_wheel_adapter.py` runs the same 41 cases through the exact standalone reference (41/41 dimensional and 41/41 derivable under both SI and explicit angle policies; protocol hash `eb5112…afc1` and source SHA-256 match the supplied record), raw EXT10 (41/41 dimensional agreement), EXT10 + rank/P/T/C (19/41 hold, 31/41 agree with the preregistered dimensional expectation), and the full 24-coordinate carrier through the 2-adic digit stack and Golay MOG facets (19/41 hold, 31/41 agree; 40 named quantities used by the cases round-trip). The ten stricter mismatches are the vector products and contractions whose scalar dimensions agree but whose tensor rank or parity does not, with exact failing digit planes, difference coordinates and Golay MOG facets recorded for every mismatch. The eleven fields of the evidence-envelope schema validate all four engineering envelopes against their existing protocol hashes and refuse a field set that is not exact, malformed hashes and changed hashes. Priority 2 and Priority 5 stay deferred and blocked in the ledger; no RF validation or Lean verification is claimed.

**Deciding figure.** 41 preregistered cases through four exact layers: reference 41/41 for both policies, raw EXT10 41/41 agreement, EXT10 + rank/P/T/C and full carrier each 19/41 held and 31/41 agreeing, 40/40 carriers round-trip, 11 envelope fields checked against 4 existing producer hashes and the supplied formula hash, 5 tests pass.

**Recomputed by.** `glm_universal.engineering.formula_wheel_adapter.layers_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Created 17 December 2026 (Phase 332) under owner direction D-008.*

## 1. What the split asks

The session record's Priority 1 asks for the same held-out cases through four representations, with identical labels and metrics and a read-only adapter. Priority 4 asks for a stable evidence schema; the record's section 9 names eleven envelope fields and section 11.1 gives the protocol hashes. Owner direction D-008 splits what can run now from what needs external data or Lean:

* **4.1** build a read-only adapter in `src/glm_universal` with `PYTHONPATH=src` and run the 41 preregistered cases through the four layers; do not mutate package data or adopt `ensure_physics_relations()` or `round(float())`; keep everything exact.
* **4.2** formalize the eleven evidence-envelope fields as a lightweight schema check against the existing protocol hashes.
* **4.3** keep Priority 2 (blind RF ranking on calibrated VNA S11(f) traces or a real load) and Priority 5 (explicit physical operators in Lean) deferred and blocked; claim no measured RF validation or Lean verification.
* **4.4** run focused checks, update the `formula_wheel` record and commit locally; run no held checks.

## 2. The four exact layers

The adapter loads `source_material/ToDo/formula_wheel/02_glm_formula_wheel_study_v2.py` read-only, checks its SHA-256 (`c6dfbd…d201`) and protocol hash (`eb5112…afc1`) against the record, and verifies its 41 `(id, equation)` cases equal the local transcription in `engineering/wheels.py`. The load disables bytecode writing, so the supplied folder gains no `__pycache__` and stays byte-for-byte unchanged.

| layer | representation | cases | held | agrees with preregistered dimensional expectation |
|---|---|---:|---:|---:|
| reference | supplied script, SI and explicit angle policies | 41 | 41 dimensional and 41 derivable in each policy | 41/41 |
| raw EXT10 | ten exact rational exponents from the 726-quantity register | 41 | 29 | 41/41 |
| EXT10 + rank/P/T/C | exponents plus tensor rank and the register's P, T, C anomalies | 41 | 19 | 31/41 |
| full carrier | 24-coordinate physics carrier on the 2-adic digit stack, Golay MOG facets | 41 | 19 | 31/41 |

The raw EXT10 layer has 29 equations that hold as raw exponent equalities; the other 12 are preregistered negative-dimensional controls, so the layer agrees with the preregistered expectation on 41/41 cases.

The stricter layer's ten mismatches are `W4-02`, `W5-03`, `W6-01`, `W6-02`, `W7-01`, `W7-02`, `W8-03`, `W9-03`, `W10-02` and `W10-03`: vector products and contractions whose scalar dimensions agree but whose tensor rank or parity does not. That is the rank/P/T/C layer doing its job, not an error in the reference: the preregistered expectation is dimensional only. The full carrier repeats the same 19/41 holds and 31/41 agreements, with exact failing digit planes, difference coordinates and Golay MOG facets recorded for every mismatch.

The full carrier is the 24-coordinate physics layout in the standard basis, because a general physics carrier is not an integral point of the Leech lattice. The adapter checks that all 40 named quantities used by the cases round-trip through `PhysicsCodec`, and the substrate 2-adic stack is faithful for every carrier. No empirical Golay–Leech advantage is claimed.

## 3. The marks, declared before the code

| mark | what must hold | how it is read |
|---|---|---|
| **L1** | the read-only adapter runs the 41 preregistered cases through the exact standalone reference, raw EXT10, EXT10 + rank/P/T/C and the full 24-coordinate carrier; reference hash and source hash match the supplied record; all arithmetic exact | layer counts, source/protocol digest checks, 40/40 carrier round-trips, `module_float_sites` empty |
| **L2** | the eleven evidence-envelope fields are checked against the existing protocol hashes, with malformed envelopes refused | `validate_evidence_envelopes()` on the four producer envelopes and negative mutations |
| **L3** | Priority 2 and Priority 5 stay deferred and blocked in the ledger; no measured RF validation or Lean verification is claimed | `source_material/INTAKE.yaml` record `formula_wheel` and this study's claim boundary |
| **L4** | focused tests and checks pass, and the `formula_wheel` record is updated and committed locally; no held check runs | pytest, tool route, `study_manifest --check`, `tools brief --check`, `intake check`, `tools dates`, `git diff --check` |

All four marks hold: L1, L2, L3 and L4 met. No Lean verification is claimed and no held check is run.

## 4. The evidence-envelope schema

`engineering/study.py` now names the record's eleven fields once in `EVIDENCE_FIELDS`: `claim_id`, `capability`, `input_hash`, `protocol_hash`, `outcome_type`, `observations`, `expected_outcome`, `assumptions`, `provenance`, `uncertainty_or_limitations`, and `execution_status`. `evidence_envelopes()` fills all eleven for the four engineering producers. `validate_evidence_envelope()` is a lightweight check: exact field set, non-empty strings and observations, 64-hex `input_hash` and `protocol_hash`, and equality with the existing producer hash when supplied; `validate_evidence_envelopes()` checks all four against `PROTOCOL_HASHES`. The supplied formula reference hash is also in `KNOWN_PROTOCOL_HASHES`, so the adapter's protocol hash is checked against the record's section 11.1 value.

## 5. Deferred parts and the claim boundary

Priority 2 (blind RF ranking of `glm_smith_matching_candidates.csv`) remains deferred: the supplied table has no `glm_score` and no held-out row, and needs calibrated VNA S11(f) traces, a real load and held-out frequencies. Priority 5 (typed physical operators in Lean) remains deferred: `engineering/operators.py` is built and tested, but no Lean file is written or verified here. Lean is not installed in this workspace. No measured RF validation, no Golay–Leech advantage and no Lean verification is claimed. The standing corpus checks and full retake stay held and were not run.

## 6. Files and checks

* The supplied item: `source_material/ToDo/formula_wheel/` (read only).
* The adapter and tool: `src/glm_universal/engineering/formula_wheel_adapter.py`, `src/glm_universal/engineering/study.py`, `src/glm_universal/engineering/__init__.py`, `src/glm_universal/runtime/toolbox.py` (`tool formula wheel layers` and its English route).
* Tests: `src/glm_universal/tests/test_formula_wheel_adapter.py`; existing `test_engineering.py`, `test_wheels.py`, `test_formula_wheel_ranking.py`.
* The study: `studies/FORMULA_WHEEL_LAYERS_STUDY.md` and `studies/FORMULA_WHEEL_LAYERS_STUDY.yaml`.
* The intake record: `source_material/INTAKE.yaml`, id `formula_wheel`.

`layers_report()` recomputes the four layer counts and digests from the supplied script and the register; `tool formula wheel layers` prints the same summary. The read-only test snapshots the whole supplied `formula_wheel` folder and the physics register before and after a fresh load, and confirms that no `__pycache__` exists. Focused checks: `test_formula_wheel_adapter.py` 5/5, `test_engineering.py` 87/87, `test_wheels.py` 34/34, `test_formula_wheel_ranking.py` 10/10; `src/GLM.py -q "run the formula wheel layers study"` answers; `study_manifest --check` is current at 270/270; `brief --check` holds 16 rows, 4 waiting on the owner and 270 manifests; `intake check` holds 66 records with 0 errors and 17 notes; `tools dates` is sound; `git diff --check` is clean.

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Last altered 18 December 2026 (Phase 333: the review fixes the accidental bytecode cache, keeps one protocol-hash definition, shares the case-sense helper and strengthens the read-only test; Phase 332 created the study).*
