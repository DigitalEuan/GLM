# thermal drift study v2 — intake study (draft)

## Tier 0 — the coarse read

**Question.** Does the supplied item `thermal_drift_study_v2` help the GLM as it offers, once its tests pass, its finite claims are proved in Lean and its help is measured?

**Verdict.** Not yet measured: this is a draft pre-registration written at intake.

**Deciding figure.** None yet: no mark has been taken.

**Recomputed by.** (hand-written argument; nothing to recompute)

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 1 January 2027 by `python3 -m glm_universal.intake scaffold thermal_drift_study_v2` (directive D22). Every passage still marked as to be written is filled in, and the marks of §3 fixed, before any code of the round exists; the intake's measured gate refuses the study while any is left. Last altered 1 January 2027 (Phase 577: the prime self-checking experiment is marked as the first part to investigate and the folder register is added).*

## 0. What this document is

A **pre-registration** for the intake of one supplied item. Not yet measured: this is a draft pre-registration written at intake. No mark has been taken, and no module of the round exists.

The item is [`source_material/ToDo/thermal-drift-study-v2`](../source_material/ToDo/thermal-drift-study-v2) (kind: full study); its record is `thermal_drift_study_v2` in [`source_material/INTAKE.yaml`](../source_material/INTAKE.yaml), where it stands at *triaged*.

## 1. What the item offers, and what is taken from it

a measured study package (v2, 1 January 2027) on thermal bit-flips, exact arithmetic and the correction wall: the X(n) recurrence p-sweep (exact rationals vs float64/float32, dyadic-p control), exact vs float64/float32/snorm16 octonions, GLM exact-answer attestation, a TMR exposure soak, a Hamming SECDED laundering demo and zip probe, and a prime/modular self-check probe with a bare-metal protocol; the recorded perspective is primes as self-referencing checkpoints -- 100% of 2,000 injected single bit-flips in a computed prime set caught by self-verification with no reference copy, 2.6% by float64 plausibility, and Wilson's theorem breaking on 97.5% of injected intermediate flips; supplied with 25 files, 21 of 21 manifest checks OK, and recorded results

This round takes the whole package for investigation. **The first part to investigate is the prime self-checking experiment** (the owner's stated interest, 1 January 2027): `exp6_prime_probe.py` and `STUDY.md` §6.2, where a computed prime set certifies itself with no stored reference copy and a modular identity (Wilson's theorem) trips on an injected flip. The parts after it, in order: exp1 recurrence p-sweep with its dyadic-p control, exp2 octonions (exact vs float64/float32/snorm16), exp3 GLM exact-answer attestation, exp5 SECDED laundering and zip probe, exp0 environment probe, and exp4 soak (short run only; the long soak is not run here). The supplied figures stay as supplied: the intake has not yet run this code here, and no supplied figure is claimed as measured here.

## 2. The questions

* **Q1 (first part to investigate).** Does `exp6_prime_probe.py` reproduce the supplied prime self-checking figures here: 100% of 2,000 injected single bit-flips caught in a computed prime set with no reference copy, 2.6% caught by float64 plausibility, and Wilson's theorem breaking on 97.5% of injected intermediate flips?
* **Q2 (first part).** What does modular self-checking give the GLM: can a prime-set or modular checkpoint be a native exact self-verification on the GLM's answer path, shown against a float64 plausibility control on the same inputs?
* **Q3.** Does the rest of the package reproduce here, and which parts help the GLM on a figure measured against the GLM without them?
* **Q4.** Do the item's own scripts pass where it stands (named tests through `intake advance thermal_drift_study_v2 tested`)?
* **Q5.** Are its finite and arithmetical claims proved in Lean (§5)?

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| I1 | the item's named tests | every named test passes (`intake advance thermal_drift_study_v2 tested`) |
| I2 | the Lean obligations of §5 | every file is in the build, imported by `AxiomAuditAll.lean`, and the build record of `scripts/rebuild_lean.sh` (a passing `lake build`) matches it and every file it imports |
| I3 | the help it gives | TO WRITE: the figure, its control and the bar, fixed now |
| I4 | no regression | the package's tests pass after absorption |

## 4. Controls

TO WRITE: the GLM without the item, on the same frozen inputs; a shuffled or ablated variant of the item where one makes sense.

## 5. Lean obligations

TO WRITE: the finite claims a Lean file must prove before absorption.

## 6. What this round does not do

TO WRITE.

## The folders, one at a time

The register D23 asks for: one row per folder of the supplied item, what it holds, and its verdict. `named` means the study names the folder and does not read it; `unread` means the study does not name it at all. Neither is a reading, and the census counts both.

| folder | what it holds | verdict |
|---|---|---|
| `thermal-drift-study/` | 25 files: `STUDY.md` (Q1-Q10 and §6.2 on primes as self-referencing checkpoints), `README.md`, `reply-draft.md`, `SIGN-OFF.md` (signature blank, names v1 while the study is v2), `MANIFEST.sha256` (21 entries, 21 of 21 OK), `run_all.sh`, `run_soak.sh`, `exp0_env_probe.py` to `exp6_prime_probe.py`, and `results/` (10 recorded files); no round has run the code here yet -- the prime self-checking experiment (`exp6_prime_probe.py`, §6.2) is the first part to investigate | named |

The row is `named`: the study names the folder and no round has run its code here yet. A round that runs the folder changes the verdict to `taken` and records what it showed.

## 7. Files

* The item, `source_material/ToDo/thermal-drift-study-v2`:
  * `thermal-drift-study/MANIFEST.sha256`
  * `thermal-drift-study/README.md`
  * `thermal-drift-study/SIGN-OFF.md`
  * `thermal-drift-study/STUDY.md`
  * `thermal-drift-study/exp0_env_probe.py`
  * `thermal-drift-study/exp1_recurrence.py`
  * `thermal-drift-study/exp2_octonion.py`
  * `thermal-drift-study/exp3_glm_attest.py`
  * `thermal-drift-study/exp4_soak.py`
  * `thermal-drift-study/exp5_zip_probe.py`
  * `thermal-drift-study/exp6_prime_probe.py`
  * `thermal-drift-study/reply-draft.md`
  * `thermal-drift-study/results/exp0_env_probe.json`
  * `thermal-drift-study/results/exp1_recurrence.json`
  * `thermal-drift-study/results/exp2_octonion.json`
  * `thermal-drift-study/results/exp3_glm_attest.json`
  * `thermal-drift-study/results/exp4_soak.json`
  * `thermal-drift-study/results/exp4_soak_long.log`
  * `thermal-drift-study/results/exp5_zip_probe.json`
  * `thermal-drift-study/results/exp6_prime_probe.json`
  * `thermal-drift-study/results/run_all_log.txt`
  * `thermal-drift-study/run_all.sh`
  * `thermal-drift-study/run_soak.sh`
* The intake record: `source_material/INTAKE.yaml`, id `thermal_drift_study_v2`.

## 8. The measurement

Not yet taken.
