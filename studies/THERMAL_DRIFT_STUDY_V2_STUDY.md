# thermal drift study v2 — intake study (draft)

## Tier 0 — the coarse read

**Question.** Does the supplied item `thermal_drift_study_v2` help the GLM as it offers, once its tests pass, its finite claims are proved in Lean and its help is measured?

**Verdict.** Measured for help: five named tests pass here (I1 met, 1 January 2027: the prime self-checking experiment exp6, the recurrence p-sweep exp1 with its dyadic-p control, the octonion probe exp2, the SECDED laundering and zip probe exp5, and the environment probe exp0); four reproduce the supplied results byte-identical, exp0 reports this machine with differences that are recorded, not adjusted (§8), and the soak exp4 fails as supplied (a `NameError` in `_write`, §8), so it is not a named test. The attestation exp3, run here against the GLM pin 3184b63, reproduces the supplied results byte-identical too (§8); the whole package is now examined. The mark of help (I3) is met, 1 January 2027: the GLM's `tool prime checkpoint` answers the three declared questions 3 of 3 in exact integers where the GLM without it answered 0 of 3 (§8); regression (I4) is met, 1 January 2027: the package's named tests pass with the help in the tree, 6 of 6 (§9); the Lean obligations of §5 are none owed. The item stands at *absorbed*.

**Deciding figure.** The prime self-checking experiment reproduces the supplied figures exactly on the seed 20270101 in a scratch copy: 2000 of 2000 injected single bit-flips in the 9,592-prime set below 100,000 caught by self-verification (trial division + set order, no reference copy), 51 of 2000 caught by float64 plausibility alone, 2000 of 2000 by a stored bitwise reference; Wilson's identity holds on the first 40 primes below 2,000 (2 to 173) and breaks on 39 of 40 injected intermediate flips. The recurrence p-sweep reproduces the supplied figures byte-identical too: prime-p float64 drift up to 136 ULP (p=1009 plus) against at most 7 ULP on the dyadic-p control (p=8 plus), exact denominators 395 bits (p=3 minus) and 2,749 bits (p=2039), and 0 divergent checksums over 38 streams run 5 times cool and 5 times loaded. The octonion probe is byte-identical too: the exact rational layer asserts a zero norm-identity defect and an exactly unit S^7 walk over 1,000 steps; the norm-identity defect is at most 2^-35 in float64, 1/64 in float32 and 3/2^18 in snorm16; snorm16 deviates from the exact associator by 8.19% even on components in [-1,1] (860.6% unnormalised); and the float64 walk shows 0 silent-flip candidates over 5 cool and 5 loaded runs. The SECDED laundering and zip probe is byte-identical too: of 20 single bit-flips in a 1,600,000-byte float64 stream, 10 leave the zlib level 9 size unchanged and the rest move it by -3 to +5 bytes while direct comparison catches 20 of 20; all 338 single-bit flips injected into 32,768 SECDED codewords (16,384 payload bytes) are corrected on read, the delivered bytes are bit-identical to the intended bytes, and the delivered zip equals the clean zip. The environment probe runs but records the machine it runs on and is not byte-identical: here it reports an AMD Ryzen 7 3800X (4 logical CPUs), a containerized Linux 7.0.0-38 kernel, 0 thermal zones and 0 hwmon devices, and its verdict reads "Some thermal/energy interfaces present; see lists" because its recursive glob matches the empty `/sys/class/powercap/` directory itself -- a false positive, since no RAPL counter file exists there; the supplied record (Intel Xeon Platinum 8575C, 3 CPUs, not containerized) reads "No thermal or energy counters are exposed in this environment". The soak exp4 cannot run as supplied: it stops with `NameError: name 'outfile' is not defined` in `_write` (line 171, reached from line 145 on the first progress write and from line 147 at the end), writes no result file, and the package's own `results/exp4_soak_long.log` holds the same traceback; its Part A exposure arithmetic matches the supplied JSON exactly (31/600 machine-hours, expected events 31/2,000,000 fleet mid, 31/6,000,000 fleet low, 31/600,000 pessimistic; 95% hours 10,000, 30,000, 3,000). The GLM exact-answer attestation is byte-identical too, run here in a scratch copy with a temporary worktree of the pinned commit 3184b63abfb0f8fa4bd5c8ba736d81626d75510e (2026-12-30T21:46:05+13:00): both queries return exit 0 with exact rationals in the answer and no float literal (address of golay: depth 14, plane-0 mask 0x000220, |v|^2 = 9938997/64; address of monster: depth 13, plane-0 mask 0x000120, |v|^2 = 8773277/64), and det_int([[2,1,0],[1,3,1],[0,1,4]]) returns the integer 18. The help it gives the GLM (I3) is measured: through `tool prime checkpoint` the GLM answers 3 of 3 on the same frozen seed -- 2000 of 2000 single bit-flips caught with no reference copy (trial division alone 1751, set order alone 1572), Wilson's theorem holds on the first 40 primes below 2,000 and breaks on 39 of 40 injected flips, and the float64 plausibility check catches 51 of 2000 against 2000 of 2000 by a stored bitwise reference -- where the GLM without the tool answered 0 of 3; the path is exact integers and Fractions only (binary64 emulated exactly, 0 float sites).

**Recomputed by.** (hand-written argument; nothing to recompute)

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 1 January 2027 by `python3 -m glm_universal.intake scaffold thermal_drift_study_v2` (directive D22). Every passage still marked as to be written is filled in, and the marks of §3 fixed, before any code of the round exists; the intake's measured gate refuses the study while any is left. Last altered 1 January 2027 (Phase 588: I4 no regression met with the help in the tree, 6 of 6 named tests pass, §9 written; I1, I3 and I4 met; acceptance and absorption; item moved to done/. Phase 587: study added. Phase 577: the prime self-checking experiment is marked as the first part to investigate and the folder register is added; Phase 578: §§3-6 and §8 written before any code of the round exists -- I3's figure, control and bar, the controls, the Lean obligations (none owed), what the round does not do, and the measurement plan with `item:thermal-drift-study/exp6_prime_probe.py` named first; Phase 579: I1 taken -- `item:thermal-drift-study/exp6_prime_probe.py` passes and reproduces the supplied results byte-identical, `intake advance thermal_drift_study_v2 tested`, controls read in exact integers, §8 written and folder verdict `taken`; Phase 580: exp1 recurrence p-sweep named as a test (`item:thermal-drift-study/exp1_recurrence.py`, with `libs: [numpy]`), passes in the intake scratch copy and reproduces the supplied results byte-identical, §8 extended and the folder row brought level; Phase 581: exp2 octonion probe named as a test (`item:thermal-drift-study/exp2_octonion.py`), passes in the intake scratch copy and reproduces the supplied results byte-identical, §8 extended and the folder row brought level; Phase 582: exp5 SECDED laundering and zip probe named as a test (`item:thermal-drift-study/exp5_zip_probe.py`), passes in the intake scratch copy and reproduces the supplied results byte-identical, §8 extended and the folder row brought level; Phase 583: exp0 environment probe named as a test (`item:thermal-drift-study/exp0_env_probe.py`), passes in the intake scratch copy, reports this machine and is not byte-identical as expected -- its verdict is a false positive from the empty `/sys/class/powercap/` directory, recorded as a difference and not adjusted, §8 extended and the folder row brought level; Phase 584: exp4 soak attempted short in the intake scratch copy and fails as supplied with a `NameError` in `_write` before any result is written, matching the supplied long-soak log; not named as a test (a named failing test fails the *tested* stage), Part A arithmetic reproduced in exact Fractions, §8 extended and the folder row brought level); Phase 585: the I3 help round -- `reasoning/prime_checkpoint.py` and `tool prime checkpoint` answer the three declared questions 3 of 3 in exact integers, the GLM use is recorded and I3 is marked met, §8 extended; the record stays at tested, I4 open; Phase 586: exp3 GLM exact-answer attestation run in the intake scratch copy against a temporary worktree of the pinned commit 3184b63 and reproduces the supplied results byte-identical, §8 extended and the folder row brought level).*

## 0. What this document is

A **pre-registration** for the intake of one supplied item, parts measured: the item's own prime self-checking experiment, its recurrence p-sweep, its octonion probe and its SECDED laundering and zip probe have run here and reproduce the supplied figures (I1 met, §8), its environment probe has run here and records this machine (§8), its GLM attestation exp3 has run here against the pinned commit 3184b63 and reproduces the supplied results byte-identical (§8), and its soak exp4 was attempted here and fails as supplied (no result written, §8), and the help it gives the GLM (I3) is now measured and taken through `tool prime checkpoint` (1 January 2027, §8).

The item is [`source_material/done/thermal-drift-study-v2`](../source_material/done/thermal-drift-study-v2) (kind: full study); its record is `thermal_drift_study_v2` in [`source_material/INTAKE.yaml`](../source_material/INTAKE.yaml), where it stands at *tested*.

## 1. What the item offers, and what is taken from it

a measured study package (v2, 1 January 2027) on thermal bit-flips, exact arithmetic and the correction wall: the X(n) recurrence p-sweep (exact rationals vs float64/float32, dyadic-p control), exact vs float64/float32/snorm16 octonions, GLM exact-answer attestation, a TMR exposure soak, a Hamming SECDED laundering demo and zip probe, and a prime/modular self-check probe with a bare-metal protocol; the recorded perspective is primes as self-referencing checkpoints -- 100% of 2,000 injected single bit-flips in a computed prime set caught by self-verification with no reference copy, 2.6% by float64 plausibility, and Wilson's theorem breaking on 97.5% of injected intermediate flips; supplied with 25 files, 21 of 21 manifest checks OK, and recorded results

This round takes the whole package for investigation. **The first part to investigate is the prime self-checking experiment** (the owner's stated interest, 1 January 2027): `exp6_prime_probe.py` and `STUDY.md` §6.2, where a computed prime set certifies itself with no stored reference copy and a modular identity (Wilson's theorem) trips on an injected flip. The parts after it, in order: exp1 recurrence p-sweep with its dyadic-p control, exp2 octonions (exact vs float64/float32/snorm16), exp3 GLM exact-answer attestation, exp5 SECDED laundering and zip probe, exp0 environment probe, and exp4 soak (short run only; the long soak is not run here). The prime self-checking experiment has now run here and reproduced the supplied figures exactly (§8). The recurrence p-sweep has now run here too and reproduced the supplied `results/exp1_recurrence.json` byte-identical (§8). The octonion probe has now run here too and reproduced the supplied `results/exp2_octonion.json` byte-identical (§8). The SECDED laundering and zip probe has now run here too and reproduced the supplied `results/exp5_zip_probe.json` byte-identical (§8). The environment probe has now run here too: it passes, records this machine, and is not byte-identical to the supplied record (§8). The soak exp4 was attempted here too and fails as supplied before it writes any result (a `NameError` in `_write`, §8); it is not a named test and no soak figure is claimed. The GLM exact-answer attestation has now run here too, against a temporary worktree of the pinned commit 3184b63, and reproduced the supplied `results/exp3_glm_attest.json` byte-identical (§8). Every script of the package has now been run or attempted here (exp4 fails as supplied, §8); no supplied figure is claimed as measured here that §8 does not record. The help round for I3 is done: `reasoning/prime_checkpoint.py` and `tool prime checkpoint` answer the three declared questions in exact integers (§8), and the GLM use is recorded.

## 2. The questions

* **Q1 (first part to investigate).** Does `exp6_prime_probe.py` reproduce the supplied prime self-checking figures here: 100% of 2,000 injected single bit-flips caught in a computed prime set with no reference copy, 2.6% caught by float64 plausibility, and Wilson's theorem breaking on 97.5% of injected intermediate flips?
* **Q2 (first part).** What does modular self-checking give the GLM: can a prime-set or modular checkpoint be a native exact self-verification on the GLM's answer path, shown against a float64 plausibility control on the same inputs?
* **Q3.** Does the rest of the package reproduce here, and which parts help the GLM on a figure measured against the GLM without them?
* **Q4.** Do the item's own scripts pass where it stands (named tests through `intake advance thermal_drift_study_v2 tested`)?
* **Q5.** Are its finite and arithmetical claims proved in Lean (§5)?

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| I1 | the item's named tests | every named test passes (`intake advance thermal_drift_study_v2 tested`). **Met, 1 January 2027**: `item:thermal-drift-study/exp6_prime_probe.py` passes (exit 0), and a scratch run's `results/exp6_prime_probe.json` is byte-identical to the supplied file (§8); the second named test `item:thermal-drift-study/exp1_recurrence.py` passes (exit 0) with `libs: [numpy]`, and a scratch run's `results/exp1_recurrence.json` is byte-identical to the supplied file (§8); the third named test `item:thermal-drift-study/exp2_octonion.py` passes (exit 0) with `libs: [numpy]`, and a scratch run's `results/exp2_octonion.json` is byte-identical to the supplied file (§8); the fourth named test `item:thermal-drift-study/exp5_zip_probe.py` passes (exit 0) using the standard library only, and a scratch run's `results/exp5_zip_probe.json` is byte-identical to the supplied file (§8); the fifth named test `item:thermal-drift-study/exp0_env_probe.py` passes (exit 0) using the standard library only; its output records the machine and is not byte-identical (the differences, including a false-positive verdict from the empty `/sys/class/powercap/` directory, are reported in §8). The soak `exp4_soak.py` was attempted and fails as supplied (§8); it is not named as a test, because the *tested* stage needs every named test's last result to be a pass. The GLM attestation `exp3_glm_attest.py` is not a named test either: the intake scratch copy holds the item alone and no GLM checkout at the pin `3184b63`, so it ran here in a scratch copy beside a temporary worktree of that commit and reproduced the supplied results byte-identical (§8) |
| I2 | the Lean obligations of §5 | every file is in the build, imported by `AxiomAuditAll.lean`, and the build record of `scripts/rebuild_lean.sh` (a passing `lake build`) matches it and every file it imports |
| I3 | the help it gives | **the figure (three declared questions, read in exact integers):** (1) does a single bit-flip in the computed prime set break trial division or set order (count out of 2,000 seeded flips, no reference copy)? (2) does Wilson's theorem hold on the first 40 primes below 2,000 (2 to 173, of the 303 below 2,000), and on what share of injected intermediate flips does it break (count out of 40)? (3) what share of float64 flips does a plausibility check catch, against a stored bitwise reference (count out of 2,000)? **The control:** the same frozen inputs (seed 20270101) read by the GLM without the item, which answers 0 of the 3; the prime check with either half ablated -- trial division alone and set order alone; and the float64 plausibility check on the same 2,000 flips. **The bar:** every supplied exp6 figure reproduces exactly here -- prime-set self-verification catches 2000 of 2000, float64 plausibility catches 51 of 2000 (2.6% supplied), the bitwise reference catches 2000 of 2000, Wilson holds exactly and breaks on 39 of 40 (97.5%) -- or is reported as not reproduced, never adjusted; trial division alone misses at least one flip; and the GLM's exact prime-check routine answers 3 of 3 where the GLM without it answers 0. **Met, 1 January 2027**: `tool prime checkpoint` (`reasoning/prime_checkpoint.py`, 0 float sites) answers 3 of 3 on the frozen seed -- 2000 of 2000 single bit-flips caught (trial division alone 1751, set order alone 1572), Wilson's theorem holds on the first 40 primes below 2,000 and breaks on 39 of 40, float64 plausibility catches 51 of 2000 against 2000 of 2000 by a stored bitwise reference -- where the GLM without the tool answered 0 of 3; the GLM use is recorded (§8) |
| I4 | no regression | the package's tests pass after absorption. **Met, 1 January 2027**: `intake retest thermal_drift_study_v2` ran all six named tests against the tree with `tool prime checkpoint` and `reasoning/prime_checkpoint.py` in place and passed 6 of 6 (`tests/test_prime_checkpoint.py` 9 passed); no existing answer moved (§9) |

## 4. Controls

* **The GLM without the item.** On the same frozen inputs (seed 20270101, 2,000 seeded single bit-flips, the first 40 primes below 2,000), no `GLM` query kind or tool answers the three declared questions of I3: before this round the tree held no prime-set checkpoint reading, so the count was 0 of 3 (measured: `tool prime checkpoint` refused as no such tool, and the three natural questions unrecognised, §8); with `tool prime checkpoint` it answers 3 of 3.
* **The supplied record.** The scratch run's `results/exp6_prime_probe.json` is compared field by field with the supplied `results/exp6_prime_probe.json` (the recorded run of 1 January 2027); a field that differs is reported as a difference, not smoothed away.
* **Ablation of the prime check.** The same 2,000 seeded flips are judged by trial division alone (set order dropped) and by set order alone (trial division dropped). Both halves are needed to claim 100%: a flip that lands on another prime in order is caught only by the structure check, and a flip to a composite between two neighbours is caught only by trial division.
* **The float64 control.** The same 2,000 flips in the float64 recurrence output are judged by a plausibility check (magnitude range, not NaN) and by a stored bitwise reference; plausibility must stay blind while the bitwise reference catches all.
* **A shuffled set.** The set-order check on a shuffled prime list must fail at the first position, so the order half carries structure and is not a pass by construction.
* **Exactness of the round's own path.** Any module the round adds is read by `reasoning.exactness`: integers and `Fraction` only, 0 float sites (D7).

## 5. Lean obligations

**None is owed.** The item names no Lean file and states no finite proposition to prove: its claims are measured counts on a fixed seed (2,000 seeded flips in the 9,592 primes below 100,000, and the first 40 primes below 2,000 for Wilson's identity), read by its scripts in exact integers. The round's own readings -- the detection counts, the trial-division and set-order rates, and Wilson's identity on the 40 primes -- are finite computations over fixed inputs, held by a focused test file in exact integers. A general theorem (for example, that any single bit-flip in any computed prime set breaks either primality or order) is not the item's claim and would be a separate item. So `intake lean-none thermal_drift_study_v2` records this once the study is closed, and the two Lean stages then pass as owed nothing; no Lean verification is claimed (Q-003).

## 6. What this round does not do

* Any soak: neither the long soak (`run_soak.sh`, default 45 minutes) nor a long `exp4_soak.py` run happens here; the short attempt shows that `exp4_soak.py` crashes as supplied before it writes its result (§8), and no exposure or soak figure is claimed.
* Any network clone of the GitHub GLM to run `exp3_glm_attest.py`: the pinned commit `3184b63` is already in this repository's history, so the attestation ran here against a temporary `git worktree` of that commit (removed after the run), and no network clone was made (§8).
* Any bare-metal run of the Part C protocol of `exp6_prime_probe.py`: it is a design, and this VM exposes no EDAC or RAPL interface (the package's own exp0 measured that absence on its machine, and exp0 here finds 0 thermal zones, 0 hwmon devices and 0 RAPL counter files, §8).
* Any absorption of the item, any edit of `source_material/`, any stored retake (Q-002) or Lean build (Q-003); no held check is run.
* Any absorption of the item, or any general theorem beyond the fixed-input readings: the help round built the module and tool (`reasoning/prime_checkpoint.py`, `tool prime checkpoint`) and measured I3 on the frozen seed; absorption and regression (I4) stay open.
* Any supplied figure claimed as measured here before a scratch run records it in §8.

## The folders, one at a time

The register D23 asks for: one row per folder of the supplied item, what it holds, and its verdict. `named` means the study names the folder and does not read it; `unread` means the study does not name it at all. Neither is a reading, and the census counts both.

| folder | what it holds | verdict |
|---|---|---|
| `thermal-drift-study/` | 25 files: `STUDY.md` (Q1-Q10 and §6.2 on primes as self-referencing checkpoints), `README.md`, `reply-draft.md`, `SIGN-OFF.md` (signature blank, names v1 while the study is v2), `MANIFEST.sha256` (21 entries, 21 of 21 OK), `run_all.sh`, `run_soak.sh`, `exp0_env_probe.py` to `exp6_prime_probe.py`, and `results/` (10 recorded files); the prime self-checking experiment (`exp6_prime_probe.py`, §6.2) has run here and reproduces the supplied results byte-identical (§8), and the recurrence p-sweep (`exp1_recurrence.py`, with its dyadic-p control) has also run here and reproduces the supplied results byte-identical (§8); the octonion probe (`exp2_octonion.py`) has also run here and reproduces the supplied results byte-identical (§8); the SECDED laundering and zip probe (`exp5_zip_probe.py`) has also run here and reproduces the supplied results byte-identical (§8); the environment probe (`exp0_env_probe.py`) has also run here and records this machine; it is not byte-identical to the supplied record, and its verdict is a false positive from the empty `/sys/class/powercap/` directory (§8); the soak (`exp4_soak.py`) was attempted here and fails as supplied with a `NameError` in `_write` before writing any result (§8); the help round's `reasoning/prime_checkpoint.py` and `tool prime checkpoint` are in the tree and answer the three declared questions 3 of 3 (§8); the GLM attestation (`exp3_glm_attest.py`) has also run here against a temporary worktree of the pinned commit `3184b63` and reproduces the supplied results byte-identical (§8); every script of the folder is now run or attempted (exp4 fails as supplied, §8) | taken |

The row is `taken`: the study read the folder, ran its first part here and recorded what it showed. The remaining scripts of the folder stay named as later parts in §1 and §8.

## 7. Files

* The item, `source_material/done/thermal-drift-study-v2`:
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

**I1, taken 1 January 2027 -- met.** `item:thermal-drift-study/exp6_prime_probe.py` ran in the intake's scratch copy and passed (exit 0): `thermal_drift_study_v2: 1 of 1 passed`, and `intake advance thermal_drift_study_v2 tested` accepted it and moved the record *study drafted -> tested*. A separate scratch copy run here wrote `results/exp6_prime_probe.json` **byte-identical** to the supplied `results/exp6_prime_probe.json` (the recorded run of 1 January 2027): the script is deterministic on its seed 20270101, and every figure of the package's §6.2 reproduces here exactly.

What the run records, read in exact counts from the scratch output (a rate is a `Fraction` of the counted trials; no float on the round's own path, D7):

| measurement | count | supplied |
|---|---|---|
| prime-set flips detected by self-verification (trial division + set order, no reference copy) | 2000 of 2000 = 1 | 100% |
| float64 flips detected by plausibility alone | 51 of 2000 = 0.0255 | 2.6% |
| float64 flips detected with a stored bitwise reference | 2000 of 2000 = 1 | 100% |
| Wilson's identity holds exactly on the first 40 primes below 2,000 | true | true |
| Wilson's identity breaks on an injected intermediate flip | 39 of 40 = 0.975 | 97.5% |

**The controls, read in exact integers here** (same seed 20270101, the same 2,000 flips, over the 9,592 primes below 100,000):

* **Ablation.** Trial division alone catches 1751 of 2000 (misses 249: a flip that lands on another prime still in the set's order); the set-order check alone catches 1572 of 2000 (393 of 500 in lowest terms; it misses a flip to a composite that stays between the two neighbours). Both halves are needed for the 2000 of 2000.
* **Shuffled set.** The order check on a seeded shuffle of the prime list fails at index 1, so the order half reads structure and is not a pass by construction.
* **Wilson's 97.5% is p = 2.** The first 40 primes below 2,000 are 2 to 173, out of the 303 primes below 2,000; the one of the 40 on which the identity does not break is p = 2, where (p-1)! = 1 and 1 XOR 2^k is odd and still congruent to p-1 = 1 (mod 2). On the 39 odd primes the injected flip breaks the identity 39 of 39 = 1. The supplied 97.5% is exact as recorded; its reason is the trivial prime, not a miss on an odd one. So the figure is stated over the first 40 primes below 2,000 and not over odd primes.
* **The float64 control.** Plausibility (0 < vf < 10, not NaN) is blind to 1949 of the 2000 flips; the stored bitwise reference catches all 2000.
* **What "no reference copy" means here.** The prime check keeps the set itself, its values and its order: trial division runs on the flipped value, and the order check compares it with its two neighbours. No second copy of the answers is kept.

**I1, second named test, 1 January 2027 -- met.** `item:thermal-drift-study/exp1_recurrence.py` was added to the record's `tests` with `libs: [numpy]` (numpy 2.6.0 installed in the intake's run folder; the supplied study used NumPy 2.5.1), and `intake retest thermal_drift_study_v2` passed 2 of 2 named tests (exit 0). A separate scratch copy run here wrote `results/exp1_recurrence.json` **byte-identical** to the supplied `results/exp1_recurrence.json` (SHA-256 `91fe990e2eb2fda02d62fbf6eef38e80e83714cdd92bc442266654d0ca6f0e2b`): 38 rows (12 prime p, 4 dyadic controls, 3 other controls; plus and minus variants, N = 250 steps), exact vs float64 vs float32, and the cool-vs-loaded determinism check. Read in exact integers:

| measurement | value | supplied |
|---|---|---|
| rows | 38 (24 prime, 8 dyadic, 6 other) | 38 |
| exact denominator bits | 395 (p=3 minus) to 2,749 (p=2039) | 395 / 2,749 |
| float64 ULP drift, prime p | 0 to 136 (p=1009 plus) | p=3: 0-78; p=1009: 34-136; p=2039: 69-107 |
| float64 ULP drift, dyadic control (4, 8, 16, 1024) | 0 to 7 (p=8 plus) | 0-7 |
| float64 ULP drift, non-dyadic other (10, 100, 1000) | 0 to 162 (p=1000 plus) | 0-162 |
| determinism: streams tested | 38, each 5 cool runs and 5 loaded runs | 38 x 5 x 2 |
| divergent streams within cool runs | 0 | 0 |
| divergent streams within loaded runs | 0 | 0 |
| streams differing cool vs loaded | 0 | 0 |
| silent-flip candidates | 0 | 0 |

**What exp1 measures and what it does not.** The dyadic-p control separates representation from heat: on the same machine at the same moment, powers of 2 keep float64 drift at 7 ULP or below, while prime p reaches 136 ULP and p=1000 reaches 162 ULP. The cool-vs-loaded check is determinism under load in a VM; the supplied study itself records that it does not show the die heated (§4.3 of the package STUDY.md), so no thermal claim is taken from it. The exact layer (Fractions) had zero drift at every p.

**I1, third named test, 1 January 2027 -- met.** `item:thermal-drift-study/exp2_octonion.py` was added to the record's `tests` (`numpy` was already in `libs`), and `intake retest thermal_drift_study_v2` passed 3 of 3 named tests (exit 0). A separate scratch copy run here wrote `results/exp2_octonion.json` **byte-identical** to the supplied `results/exp2_octonion.json` (SHA-256 `85222ea2e57db40a2f8258d6c75c802eb3e998e133434b8b3fab1b1ed681c63f`): seed 20260101 (the package's own seed for this experiment), M = 200 seeded triples, K = 1,000 walk steps, 4 formats (exact rationals, float64, float32, snorm16). Read from the scratch output:

| measurement | exact rational | float64 | float32 | snorm16 |
|---|---|---|---|---|
| norm-identity defect, max (unnormalised inputs) | 0 (asserted) | 2^-35 (about 2.9e-11) | 1/64 = 0.015625 | 3/2^18 (about 1.1e-05) |
| associator error vs exact, max relative (unnormalised) | -- | 6.30e-14 | 2.99e-04 | 8.61 = 860.6% |
| associator error vs exact, max relative, components in [-1,1] | -- | 2.79e-13 | 5.96e-05 | 0.0819 = 8.19% |
| S^7 walk max abs(norm - 1), 1,000 steps | 0 (asserted) | 2^-52 (about 2.2e-16) | 1.79e-07 | 4.88e-05 |
| S^7 walk final abs(norm - 1) | 0 | 0 | 2.98e-08 | 7.99e-06 |

**What exp2 measures and what it does not.** The exact rational layer holds the norm identity and the unit walk exactly (the script asserts both); every other column is rounding, not physics. The exact associator is large (max component about 5,912.85, mean about 1,066.87): non-associativity is real algebra, and each format's error against it is the budget that could be misread as physics. On components in [-1,1] (snorm16's native range) snorm16 still deviates by 8.19%; fed unnormalised inputs it saturates and the deviation reaches 860.6%. The determinism check repeats the float64 walk 5 times cool and 5 times loaded: identical within each set, equal across sets, 0 silent-flip candidates. As in exp1, this is determinism under load in a VM and no thermal claim is taken from it.

**I1, fourth named test, 1 January 2027 -- met.** `item:thermal-drift-study/exp5_zip_probe.py` was added to the record's `tests` (standard library only; `numpy` stays in `libs` for exp1 and exp2), and `intake retest thermal_drift_study_v2` passed 4 of 4 named tests (exit 0). A separate scratch copy run here wrote `results/exp5_zip_probe.json` **byte-identical** to the supplied `results/exp5_zip_probe.json` (SHA-256 `dffe382cd4c948e6f86a023fea9897e71821460a40ed391f92c8857e9641a6a4`): zlib 1.3, the same library as supplied. Read in exact counts:

| measurement | count | supplied |
|---|---|---|
| float64 stream tested for zip sensitivity | 200,000 values = 1,600,000 bytes | same |
| zlib level 9 clean size | 1,505,728 bytes (ratio 0.94108) | same |
| single-bit flips that leave the zip size unchanged | 10 of 20 | 10 of 20 |
| single-bit flips that change it (range) | 10 of 20, -3 to +5 bytes | same |
| flips caught by direct bitwise comparison | 20 of 20 | all |
| SECDED payload | 16,384 bytes = 32,768 codewords | same |
| single-bit flips injected into codewords (every 97th) | 338 | 338 |
| flips detected and corrected on read | 338 of 338 | 338 |
| delivered bytes bit-identical to intended | true | true |
| zip of delivered equals zip of clean | true | true |

**What exp5 measures and what it does not.** The measurement is about the correction wall, not about arithmetic drift: (1) compression is no detector for a bit-flip in a float64 stream -- 10 of 20 flips do not move the size at all and the rest move it by a few bytes with an inconsistent sign, while direct comparison catches 20 of 20; (2) an error-correcting layer repairs all 338 injected flips before software sees the bits, so the delivered data is bit-identical to the clean data and its zip is the same -- no function of the delivered data alone can show that a flip happened; (3) only the correction counter sees it (338 injected, 338 corrected). The `counter_is_the_window` block is a design note (Linux EDAC `ce_count`, Windows WHEA, IPMI SEL) with literature figures; it is not measured on this VM, which exposes no EDAC or RAPL interface. The script uses float64 in its own zip demonstration; that is the supplied script's code, not the round's path.

**I1, fifth named test, 1 January 2027 -- met.** `item:thermal-drift-study/exp0_env_probe.py` was added to the record's `tests` (standard library only), and `intake retest thermal_drift_study_v2` passed 5 of 5 named tests (exit 0). A separate scratch copy run here wrote `results/exp0_env_probe.json` (exit 0). The script records the machine it runs on (clock, kernel, CPU, interfaces), so it is **not byte-identical** to the supplied `results/exp0_env_probe.json` and cannot be. Compared field by field:

| field | this run | supplied | status |
|---|---|---|---|
| timestamp_utc | 2027-01-01T17:11:49.092350+00:00 | 2027-01-01T05:48:25.061708+00:00 | differs (a clock reading) |
| platform | Linux-7.0.0-38-generic-x86_64-with-glibc2.39 | Linux-6.12.21-x86_64-with-glibc2.39 | differs |
| python | 3.12.3 | 3.12.3 | same |
| cpu.model | AMD Ryzen 7 3800X 8-Core Processor | INTEL(R) XEON(R) PLATINUM 8575C | differs |
| cpu.logical_cpus | 4 | 3 | differs |
| cpu.cpu_mhz_samples | 4 x 3899.998 | 3 x 2800.000 | differs |
| interfaces.thermal_zones | [] | [] | same |
| interfaces.hwmon | [] | [] | same |
| interfaces.powercap_rapl | ["/sys/class/powercap/"] | [] | differs (false positive, see below) |
| sensors_cli / perf_cli / turbostat_cli | false / false / false | false / false / false | same |
| containerized | true | false | differs |
| expected_on_bare_metal | unchanged | (text) | same |
| verdict | "Some thermal/energy interfaces present; see lists" | "No thermal or energy counters are exposed in this environment" | differs (false positive) |

**The difference, and its cause.** On this machine `/sys/class/powercap/` is an empty directory: it holds no `intel-rapl:*` entry and no `energy_uj` file, and `/sys/class/thermal/` holds only four `cooling_device*` directories (no `thermal_zone*`). The probe's recursive glob `/sys/class/powercap/**` returns the directory path `/sys/class/powercap/` itself, so `powercap_rapl` is non-empty and the verdict reads "Some thermal/energy interfaces present; see lists". That verdict is a false positive of the supplied script: 0 thermal zones, 0 hwmon devices and 0 energy counters exist here. It is reported as a difference, not adjusted. The practical reading is unchanged: no temperature or energy counter is readable on this VM, so no thermal claim is taken from exp1, exp2 or exp4, and the bare-metal protocol stays a design. The script's environment-dependent fields also differ (`containerized` is true here, because `/.dockerenv` exists; the kernel and CPU differ); that is expected for a probe.

**Attempted, failed: exp4 soak, 1 January 2027.** `exp4_soak.py` was tried in a scratch copy at the short duration of 30 s (`exp4_soak.py 30`, numpy 2.6.0 in the run folder). It does not complete: it stops with `NameError: name 'outfile' is not defined` at `exp4_soak.py` line 171 in `_write`, reached from line 145 (the first incremental progress write, at 300 block-time entries = 100 three-way blocks). Part B writes no result file:

| run | outcome |
|---|---|
| 30 s scratch run | crash at lines 145 -> 171; `results/exp4_soak.json` not written; the three workers stay alive after the main process dies (blocked at the queue exit), and the run was still alive after 100 s, then killed |
| 0 s scratch run | no blocks; crash at lines 147 -> 171, exit 1 in under 1 s, no hang, no file written |
| supplied `results/exp4_soak_long.log` | the same traceback at the same lines (145 -> 171) |

**The cause, and what it means.** `outfile` is a local name assigned in `main()` (line 92), but `_write()` reads it as a global name (line 171). No machine can write the result file with this script as supplied, and the package's own long-soak log shows the same crash. The supplied `results/exp4_soak.json` records `complete: false`, wall 1,799.25 s and 167,922 three-way block comparisons, yet the supplied script cannot reach 100 comparisons without crashing: that JSON does not come from this script text unchanged (an earlier revision, or a hand-made record). It is reported as a difference, not adjusted. No soak figure is reproduced or claimed here. `exp4_soak.py` is not added to the record's `tests`, because a named test whose last result is a failure or a timeout fails the record's *tested* stage (every named test must have a last recorded pass).

**What does reproduce: Part A arithmetic.** Part A is deterministic and was recomputed here in exact `Fraction` arithmetic: exposure 62 s on 3 cores = 31/600 machine-hours; expected events = 31/2,000,000 (fleet mid, 3 per 10,000 h), 31/6,000,000 (fleet low, 1 per 10,000 h), 31/600,000 (pessimistic, 1 per 1,000 h); hours for a 95% chance of one event = 3/lambda = 10,000 h, 30,000 h, 3,000 h. These match the supplied JSON fields exactly. Part A is arithmetic on published rates and the package's exposure estimate (62 s); it measures nothing about this machine.

**I3, taken 1 January 2027 -- met.** The help round built `src/glm_universal/reasoning/prime_checkpoint.py` and its tool `tool prime checkpoint` (in `runtime/toolbox.py`, with four English phrase openings), and recorded the GLM use (`intake use thermal_drift_study_v2`: pass, 1 January 2027). The module reads the same frozen inputs as exp6 (seed 20270101, 2,000 seeded flips, the first 40 primes below 2,000) in exact integers and Fractions only: `reasoning.exactness.module_float_sites` reports 0 sites and 0 certainly-float divisions. Question 3 is about float64 values, so the module emulates binary64 itself: a finite double is its exact rational value, and each addition, multiplication and division is the exact rational result rounded once to nearest binary64 (ties to even), held as its 64-bit pattern; a bit-flip is an XOR on that pattern.

| declared question | answer through `tool prime checkpoint` | supplied exp6 | GLM without the tool |
|---|---|---|---|
| 1. single bit-flips in the computed prime set caught by trial division or set order (count of 2,000) | 2000 of 2000 | 100% (2000 of 2000) | not answered |
| 1. ablations: trial division alone / set order alone | 1751 / 1572 | 1751 / 1572 (measured here, §I1 controls) | not answered |
| 2. Wilson's theorem on the first 40 primes below 2,000 (2 to 173, of 303) | holds | holds | not answered |
| 2. breaks on injected intermediate flips (count of 40) | 39 of 40 | 97.5% (39 of 40) | not answered |
| 3. float64 plausibility catches (count of 2,000) | 51 of 2000 | 2.6% (51 of 2000) | not answered |
| 3. stored bitwise reference catches (count of 2,000) | 2000 of 2000 | 100% (2000 of 2000) | not answered |

**The control, measured before the tool existed.** Before this round `tool prime checkpoint` was refused (`refused: no tool named 'prime checkpoint'`), and the three natural questions were unrecognised (`UNSOLVED unrecognised query`): the GLM without the item answered 0 of 3. After wiring, `src/GLM.py -q "tool prime checkpoint"` answers 3 of 3; each question also answers alone (`tool prime checkpoint 1`, `2`, `3`), and the phrased question "does a single bit-flip in a computed prime set break trial division or set order" routes to `tool prime checkpoint 1` and answers. So the bar is met: every supplied exp6 figure reproduces exactly here, trial division alone misses 249 of 2000 (at least one), and the GLM's exact prime-check routine answers 3 of 3 where the GLM without it answered 0.

**What the help is, and is not.** One routine on the answering path turns three measured exp6 facts into answers the GLM gives in exact arithmetic, on the frozen inputs of the study; it is a reading of fixed inputs, not a general theorem, and no Lean claim is made (Q-003). I4 (no regression) is open until absorption; the new module's focused test file `src/glm_universal/tests/test_prime_checkpoint.py` passes 9 tests, and the toolbox availability census is level: 108 tools, 400 reasoning modules with 314 reached and 86 declared, 0 undeclared.

**exp3, run 1 January 2027 -- reproduced byte-identical.** `exp3_glm_attest.py` was run in a scratch copy with `GLM_DIR` default (`../GLM`) supplied by a temporary `git worktree` of commit `3184b63abfb0f8fa4bd5c8ba736d81626d75510e` (2026-12-30T21:46:05+13:00) -- the pin is in this repository's history, so no network clone was made -- and wrote `results/exp3_glm_attest.json` **byte-identical** to the supplied `results/exp3_glm_attest.json` (SHA-256 `2d5186759cad2509a5ab4ec70aed0b2ab334c82bf12edfec7b5a1e1c399b0aa6`; the worktree was removed after the run). Read from the output:

| measurement | value | supplied |
|---|---|---|
| GLM commit pinned | 3184b63abfb0f8fa4bd5c8ba736d81626d75510e, 2026-12-30T21:46:05+13:00 | same |
| query `address of golay` | exit 0, depth 14, plane-0 mask 0x000220, abs(v)^2 = 9938997/64, exact rationals in the answer, 0 float literals | same |
| query `address of monster` | exit 0, depth 13, plane-0 mask 0x000120, abs(v)^2 = 8773277/64, exact rationals in the answer, 0 float literals | same |
| `det_int([[2,1,0],[1,3,1],[0,1,4]])` | 18, type `int` | 18 |

It is not added to the record's `tests`: the intake's scratch copy holds the item folder alone and no GLM checkout at the pin, and the test reference carries no environment variable, so a named run would fail for want of `GLM_DIR` rather than test the script. The result is recorded here from the manual scratch run, as a difference-free reproduction.

**All parts of the package are now examined.** Five named tests pass (exp6, exp1, exp2, exp5, exp0); exp3 ran here and reproduces byte-identical; exp4 fails as supplied before it writes any result (a `NameError` in `_write`, §8); and the help round for I3 is done (`tool prime checkpoint`, §8). I1 and I3 are met (1 January 2027); I2 is none owed (§5); I4 is open and comes with absorption.

## 9. Absorption and no regression

**Criterion.** Accepted when I1, I3 and I4 are met on this tree: the named tests pass, the help answers the three declared questions, and the package's tests pass again with the help in the tree.

**Result.** I1, I3 and I4 met: five named tests pass, the help answers 3 of 3, and the package's tests pass after absorption with 0 regression.

**I4, taken 1 January 2027 -- met.** With `tool prime checkpoint` and `reasoning/prime_checkpoint.py` in the tree (the I3 help round), `intake retest thermal_drift_study_v2` ran all six named tests against the current code and passed 6 of 6: the five package scripts exit 0, and the help's focused test file `tests/test_prime_checkpoint.py` passes 9 tests. No existing answer moved. The item is absorbed into `reasoning/prime_checkpoint` and `runtime/toolbox`; the record advances to *absorbed* and the item moves to `done/`.
