# wobble — bit reversibility, the one claim the tree does not carry

## Tier 0 — the coarse read

**Question.** Does the supplied item `wobble` help the GLM as it offers, once its tests pass, its finite claims are proved in Lean and its help is measured?

**Verdict.** Part measured: the item's own tests pass (I1, 9 December 2026) and the bit-cost instrument answers every declared question (I3, 15 December 2026); the Lean claims are written and statically checked, but the build record is owed (I2), so the item is not verified or absorbed. Its claim is the bit-reversibility half of §1 — Gray code moves exactly one bit at every step, positional counting costs two bits per step, and the delta-sigma residue is bounded at every step by `q` — so the round takes that half and leaves the rest (§1, §3, §5).

**Deciding figure.** The bit-cost instrument answers 3 of 3 declared questions exactly and holds its three checks: the positional mean over `2^k` steps is `2 - 2^(1-k)` (`16777215/8388608` at k = 24), the Gray ordering is `1` flip per step, and the random-pair null is `12` on 24-bit words; over the first 10,000 steps of a 24-bit counter positional binary moves 19,995 bits, a mean of 3999/2000 with a largest single step of 14 bits, and Gray code moves one bit at every step — the item's own recorded 1.9995, 14 and 1.0 exactly.

**Recomputed by.** `glm_universal.reasoning.bit_cost.bit_cost_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 9 December 2026 by `python3 -m glm_universal.intake scaffold wobble --study WOBBLE_BIT_REVERSIBILITY_STUDY` (directive D22). Last altered 15 December 2026 (Phase 292: §9 -- I3 taken, `reasoning/bit_cost` and `tool bit cost`, the three declared questions and the three check values; Tier 0 brought level). Last altered 10 December 2026: the Tier 0 verdict restated in the body's own words (the claim, not the surfaces it sits beside), the deciding figure's `3999/2000` stated in §4, and the Recomputed-by cell pointed at `reversible.transition_counts`, which recomputes the step costs; the module the cell named (`bit_cost`) still does not exist. Last altered 9 December 2026: §§1–6 written before any module of the round exists — what is taken and what is left, the questions, the marks with I3's figure, control and bar fixed, the controls and the Lean obligations — while the item's supplied files were read and its Protocol I figures were recomputed exactly. Then §8: I1 taken in a scratch copy with `numpy` installed there, the first script stopped by a hard-coded `/home/z` output folder and the second by a module the item never supplies, neither on a claim. Last altered the same day, on the owner's direction ("you will just need to be intelligent about discovering the file tree supplied and editing files paths so tests can actually run"): §2 Q1, §3 I1, §6 and §8 rewritten for the intake's new portability — both named tests pass, and `wobble` advanced *study drafted → tested*. Last altered the same day: §5 and §7 rewritten for `RequestProject/GLM/WobbleBits.lean`, which states L1 to L4 against `Reversible.lean`'s own lemmas and passes the static check; the build is still the owner's.*

## 0. What this document is

A **pre-registration** for the intake of one supplied item, at the stage the item's own tests pass, its finite claims are proved in Lean and its help is measured against the bars fixed here. No code of the round exists yet: §8 is not taken, and the bars below are what the later measurement must meet, not results.

The item is [`source_material/ToDo/wobble`](../source_material/ToDo/wobble) (kind: full study); its record is `wobble` in [`source_material/INTAKE.yaml`](../source_material/INTAKE.yaml), where it stands at *triaged*. It is the owner's own study series of 27 August 2026: a directive, a bit-reversibility study, a number-theory study over 67 numbers, an exact integer number-theory study and a delta-sigma note, with three scripts and seven JSON result files.

## 1. What the item offers, and what is taken from it

Four studies in one folder on exact integer wobble, floating-point drift and delta-sigma: the transition cliffs of positional binary against Gray code, Landauer erasure and reversible gates, bits read as lattice defects, a 67-number wobble survey, and the claim that the delta-sigma error-correction trajectory is itself a computation that recovers `log2(N)` bits.

**Taken in this round**, as the evidence it is:

* **Protocol I of `bit_reversibility_study.py`** (`Exact Integer Wobble/bit_reversibility_study.json`): a 24-bit counter over 10,000 steps. Positional binary records a mean of 1.9995 transitions per step, a largest single step of 14 bits and a transition entropy of 1.9994; Gray code records 1.0 and 1. These are the only figures of the item the round takes as its own, and §4 recomputes both from the definition, in integers.
* **The delta-sigma residue claim** (`Floating Point Drift and Delta-Sigma - working with values no single carrier can hold.txt`, and `Exact Integer Wobble/mantissa.py`): with the accumulator kept in integers, the error `N·p − q·A_N` at step `N` is the accumulator's own residue, so it is bounded by `q` and the relative error falls as `1/N` — one bit of the fraction per doubling of `N`, which is the item's "recovers `log2(N)` bits".
* **The instrument**: a declared reading of the cost of an ordering of 24-bit addresses — mean bit flips per step and the largest step — which is what the GLM does not have (§3, I3).

**Left open** (not taken in this round):

* The number-theory studies. `Exact Integer Wobble/GLM_Complete_Number_Theory_Evidence.md` is the closed study `GLM_Complete_Number_Theory_Evidence` (verdict: the claim is narrower and testable), `glm_study_findings_catalog.md` is `GLM_STUDY_CATALOG_AUDIT` and `glm_unification_blueprint.md` is the closed `glm_unification_blueprint` item. Their prime-entropy and twin-prime figures (0.244 against 0.355, standard deviations 0.247 and 0.160; twin pairs 0.029 apart) do not separate: the standard deviations are larger than the gap, so the round does not take them as evidence either way. **Phase 424** read the folder in [`EXACT_WOBBLE_STUDY.md`](EXACT_WOBBLE_STUDY.md): its finite exact integer and rational records are taken there, while its float entropies, reflectance optics and persistence claims remain refused.
* `extended_number_theory.json`: its seven sections (sturmian, mantissa, harmony, golay_census, cesaro, nrci, reversible) name families the Lean tree already proves (`Sturmian.lean`, `Mantissa.lean`, `Harmony.lean`, `Golay/Census.lean`, `Golay/Cesaro.lean`, `Reversible.lean`), so it adds no claim.
* Protocols II, III and IV as measurements: bits as topological defects, the reversible-gate erasure counts and the carrier classification are restatements of `Reversible.lean`'s own facts and are left as the item's claims until a round asks a question of them.
* The two HTML schematics and the two figures: exposition.

## 2. The questions

* **Q1.** Do the item's own tests pass where it stands? (The scripts import `numpy` and name folders of the machine they were written on. Neither is a claim, so the round must find the tree it was given and make the paths work, not read a stop as a failed claim: it answers *yes, on both counts*, once the intake makes the copy portable — §3 I1, §8.)
* **Q2.** Are the finite and arithmetical claims of §5 proved in Lean?
* **Q3.** Does taking the instrument into the GLM help, on a figure measured against the GLM without it?
* **Q4.** Is "positional counting costs two bits per step" exact, or an average of a partial run? (Round: both — the full `k`-bit cycle costs `2^(k+1) − 1` bit flips over `2^k` steps, so the mean is `2 − 2^(1−k)`, and the item's 1.9995 is that figure over the first 10,000 steps of the full 24-bit one.)
* **Q5.** Is Gray code's one bit per step a fact of the map or of the sample? (Round: `n ⊕ (n >> 1)` moves exactly one bit at every step, for every `n`.)
* **Q6.** Is the delta-sigma error bounded, or only observed to fall? (Round: bounded at every step by `q`, exactly, which is what the `O(1/N)` claim needs.)

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| I1 | the item's named tests | `item:bit_reversibility_study.py` and `item:Exact Integer Wobble/exact_integer_study.py` both pass under `intake retest`, in a scratch copy whose foreign paths the intake makes portable and which holds the `numpy` the record's `libs` names; and the round's own exact computation reproduces Protocol I (1.9995, 14, 1.0, 1). **Met, 9 December 2026**: `wobble: 2 of 2 passed`, and `advance wobble tested` accepted it (§8). The first run that day failed on a hard-coded `/home/z` folder and a missing module, neither on a claim |
| I2 | the Lean obligations of §5 | every file is in the build, imported by `AxiomAuditAll.lean`, and the build record of `scripts/rebuild_lean.sh` (a passing `lake build`) matches it and every file it imports. **Written and statically checked, 9 December 2026** — `WobbleBits.lean` states L1 to L4, the audit imports it, and `lean_check` reports OK (432 files, 9776 declarations) — **not yet met**: no build record exists, so no file is Lean verified |
| I3 | the help it gives | the instrument answers three declared questions about an ordering of 24-bit addresses — mean flips per step, the largest single step, and the cost under the Gray ordering — with exact integers; bar: at least 2 of the 3 answered where the GLM without it answers 0; and the three check values hold exactly (positional mean over `2^k` steps `2 − 2^(1−k)`, Gray `1`, the random-pair null `12` on 24-bit words) |
| I4 | no regression | `test_exactness`, `test_reasoning`, `test_intake`, `test_study_manifest` and `test_study_links` pass as before the round, and the round's own test file passes with them |

I1 is met (9 December 2026) and I3 is met (15 December 2026); I2 is written and statically checked, and I4 is the regression gate.

## 4. Controls

* **The recomputation.** The item's Protocol I figures are recomputed from the definition in exact integers, not read from its JSON: `reversible.transition_counts` over `reversible.counting_sequence(24, "binary")` gives, over the first 10,000 steps, `Σ popcount(n ⊕ (n+1)) = 19,995`, which in lowest terms is `3999/2000` — the mean per step — and the largest term is 14, the step from 8,191 to 8,192. The full 24-bit cycle is `Σ_{n<2^24} popcount(n ⊕ (n+1)) = 33,554,431 = 2^25 − 1`, a mean of `2 − 2^(1−24)`; the largest step in the full cycle is 25, the step that leaves the window, so "the cliff is `k`" holds inside the cycle and `k+1` at its end — a distinction the item's 10,000-step run cannot see and this study states.
* **Gray.** `popcount((n ⊕ (n>>1)) ⊕ ((n+1) ⊕ ((n+1)>>1))) = 1` checked for every `n` below `2^20` (1,048,575 steps, 0 exceptions), to be replaced by the Lean theorem of §5.
* **The null.** Two independent 24-bit words are 12 bits apart in expectation, which is the cost of a *random* ordering; the instrument must report 12 on shuffled addresses and 1.9999… on the counting order, so a figure near 12 says the ordering carries no structure.
* **The GLM without the item** answers 0 of I3's three questions: it holds wobble scores (`Rule30/Wobble.lean`, `WobbleLandscape.lean`, `Sturmian`'s `wobbleEntropy`) and no reading of an ordering's bit cost.

## 5. Lean obligations

One file, `RequestProject/GLM/WobbleBits.lean`, four claims, each finite or arithmetical. Three rest on the tree's own `Reversible.lean` (`gray_single_bit`, `sum_flipCount`, `flipCount_allones`) and are stated there in the study's terms; the cliff bound and the integer residue are new:

* **L1.** `gray_step_one`: `∃ i, ∀ j, ((gray n).testBit j ≠ (gray (n+1)).testBit j) ↔ j = i` — consecutive Gray codes differ at exactly one position, at every `n`; and `gray_distance_one`: `GLM.GrayJump.d2 n (n+1) = 1` for `n + 1 < 2^24`, the same step in the jump metric.
* **L2.** `binary_cycle_total`: `Σ_{n < 2^w} flipCount n = 2^(w+1) − 1`, where `flipCount n` is the tree's own count of the bits that change in the step `n → n+1` (the study's `popcount (n ⊕ (n+1))`); `binary_cycle_total_24` gives the item's window, and the mean over the cycle is `2 − 2^(1−w)` (at `w = 24`, 33,554,431 over 16,777,216 steps).
* **L3.** `binary_cliff_inside`: `n + 1 < 2^w → flipCount n ≤ w`, so no step inside the window costs more than `w`; `binary_cliff_end`: `flipCount (2^w − 1) = w + 1`, the step that leaves the window. Together: the cliff is `w` inside the cycle and `w + 1` at its end, and the ratio against Gray is `w`.
* **L4.** `delta_sigma_residue` and `delta_sigma_bound`: with `carryCount p q n = (n·p)/q` and `residue p q n = (n·p) mod q`, `q·carryCount + residue = n·p` and `residue < q` for `0 < q`, so `n·p − q·A_n` is the accumulator and the relative error is below `q/(n·p)` — the exact form of the `O(1/N)` claim.

## 6. What this round does not do

* Any measurement of the item's help: §8 is not taken.
* The number-theory claims, the prime and twin-prime entropies, the constants: left open in §1, with the reason stated.
* Any use of `numpy` in the package: a record's `libs` names it, the intake installs it once below `/tmp/glm-intake-libs` and copies it into the test's run folder, and `.venv` and the package stay stdlib and PyYAML (D21 keeps one declaration per path).
* Any Lean build: none is run here (AGENTS.md §5).

## 7. Files

* The item, `source_material/ToDo/wobble`:
  * `Exact Integer Wobble/GLM_Complete_Number_Theory_Evidence.md`
  * `Exact Integer Wobble/GLM_Exact_Number_Theory_Study.md`
  * `Exact Integer Wobble/bit_reversibility_study.json`
  * `Exact Integer Wobble/exact_integer_number_theory.json`
  * `Exact Integer Wobble/exact_integer_study.py`
  * `Exact Integer Wobble/extended_number_theory.json`
  * `Exact Integer Wobble/glm_awareness.json`
  * `Exact Integer Wobble/mantissa.py`
  * `Exact Integer Wobble/null_model_comparison.png`
  * `Exact Integer Wobble/null_model_control.json`
  * `Exact Integer Wobble/number_theory_study.json`
  * `Exact Integer Wobble/tmm_spectra.json`
  * `Exact Integer Wobble/tmm_spectra.png`
  * `Floating Point Drift and Delta-Sigma - working with values no single carrier can hold.txt`
  * `GLM_Bit_Reversibility_Study.md`
  * `GLM_Number_Theory_Study.md`
  * `bit_reversibility_study.py`
  * `bit_study_1.txt`
  * `engine_architecture.html`
  * `glm_study_findings_catalog.md`
  * `glm_unification_blueprint.md`
  * `mechanical_schematic.html`
  * `study_directive_bit_reversibility.md`
* The intake record: `source_material/INTAKE.yaml`, id `wobble`.
* The round's own files: `src/lean/RequestProject/GLM/WobbleBits.lean` (L1 to L4), `src/glm_universal/intake/compat/phase1_convergence.py` (the three generators the item names and does not bring), with `src/glm_universal/intake/actions.py` (`make_portable`, `install_libs`, the space-holding reference) and `src/glm_universal/intake/gates.py` (`test_path` reads the same reference).

## 8. The measurement

**I1, taken 9 December 2026 — met.** The first attempt that day failed on nothing but where the item was written: `bit_reversibility_study.py` died at line 23 on `os.makedirs("/home/z/my-project/research/bit_study_results")` (`PermissionError: '/home/z'`), and `Exact Integer Wobble/exact_integer_study.py` could neither be named (its folder holds a space) nor run (`ModuleNotFoundError: No module named 'phase1_convergence'`). The owner's direction was that this is the intake's work, not the item's fault. So the intake now does four things to a scratch copy, and records each in the result's `detail`:

* **It makes the paths portable.** :func:`glm_universal.intake.actions.make_portable` reads every `.py` file of the copy and points each quoted absolute path at the deepest suffix of itself that the copy holds, else at the run folder `_out`. Every path of the author's machine went to `_out`; the item's own bytes are untouched (D22).
* **It names a path that holds a space.** An `item:` reference is resolved to the longest prefix of its words that the copy holds, here `Exact Integer Wobble/exact_integer_study.py`.
* **It supplies what the item names and did not bring.** `glm_universal/intake/compat/phase1_convergence.py` holds the three generators the study imports — `sqrt_babylonian` (Heron), `pi_machin_generator` (Machin), `e_taylor_generator` (Taylor) — in exact `Fraction`s, written from the item's own method. They are copied into `_out`, which the rewritten `sys.path.insert` names.
* **It installs the package the test needs beside the test.** The record's `libs: [numpy]` installs numpy once below `/tmp/glm-intake-libs` and copies it into `_out`; nothing enters the package or `.venv`.

**Both named tests pass**, `PYTHONPATH=src` and nothing else: `wobble: 2 of 2 passed`. `advance wobble tested` accepted the results and the record moved *study drafted → tested*.

What the two scripts print:

* `bit_reversibility_study.py` (exit 0): Protocol I entropy `1.9994 → 0.0000`, TAX ratio `2.00×`; Protocol II Toffoli `8/8`, Fredkin `8/8`, 100-op test `PASS`; Protocol III `20/20` kink rotations conserved; Protocol IV `100.0%` at threshold `HW <= 7`.
* `Exact Integer Wobble/exact_integer_study.py` (exit 0), over its own set of 25 primes, 15 composites, 12 twin pairs and 7 constants: prime wobble entropy mean `0.2796` (std `0.2563`) against composite `0.4023` (std `0.1596`); prime binary period mean `27.25` against composite `5.75`; twin pairs `0.0361` apart in entropy; constants `0.8451` against rationals `0.5198`. The direction of the item's prime/composite claim (0.244 against 0.355) reappears on this smaller set, with the same defect §1 records: the standard deviations exceed the gap.
* The same run shows a sentinel read as data: for `sqrt(2)`, `phi`, `pi` and `e` the binary period column prints `-2`, which is the function's own "capped at 100,000" return, because those denominators (2^1301 bits for `sqrt(2)` after ten Heron steps) have periods far beyond the cap. The comparative means of §1 are safe (they keep only periods above zero), but the constant rows' period column is a sentinel, not a measurement, and the item does not say so.

The claim-level reading stands from the first attempt: **Protocol IV's 100% is a weight threshold, not a topological one.** Fifty physics carriers average weight 3.90 against fifty chemistry carriers' 9.88, split at `HW ≤ 7`; their mean maximum Betti-0 is the same in both classes (5.92 and 5.92) and their persistence means differ by 0.17 (3.7924 against 3.6193). The persistent-homology half of the protocol decides nothing at that threshold.

**I2, written 9 December 2026 — the proof is owed.** `RequestProject/GLM/WobbleBits.lean` states the four claims of §5 and is imported by `AxiomAuditAll.lean`. `lean_check` passes: 432 files (181 `module` files), 9776 declarations, no `sorry`, no `axiom`, no import cycle, every import resolving and every file named by the audit. Three claims cite the tree's existing lemmas (`gray_single_bit`, `sum_flipCount`, `flipCount_allones`); the cliff bound inside the window and the integer residue are new, and the second rests only on `Nat.div_add_mod` and `Nat.mod_lt`. **This is a static check, not a build**: no Lean toolchain exists on this machine, so no proof here is typechecked, and the mark stays open until `scripts/rebuild_lean.sh` runs on the owner's machine and writes the build record.

What this leaves: the item's Protocol I figures are confirmed by the round's own exact computation (§4) and by its own run, and its two scripts now run where they stand. The next mark is I3's instrument; then the build for I2.

## 9. I3: the bit-cost instrument (15 December 2026)

**What was built.** `reasoning/bit_cost.py` is the instrument I3 named. It
answers the three declared questions about an ordering of 24-bit addresses in
exact integers and fractions (D7): the mean flips per step of the positional
binary ordering, the largest single step of that ordering, and the cost of
the Gray ordering. `reasoning/reversible.py` supplies the bit vector, the
Gray code and the Hamming step, so the instrument and the rest of the tree
read a 24-bit address by one definition (D21). `tool bit cost` puts the
instrument on the answering path, with the English opening `what is the bit
cost of the 24-bit binary counter`.

**The three check values, seen.** `checks_hold` enumerates both cycles for
every width up to eight and compares them with the closed forms, then a
24-bit report reads:

| check | value |
|---|---|
| positional mean over `2^k` steps | `2 - 2^(1-k)` = `16777215/8388608` at k = 24 |
| Gray ordering | `1` flip per step (largest step 1) |
| random-pair null on 24-bit words | `12` |

The three declared questions are all answered (3 of 3; the bar is 2 of 3,
where the GLM without the instrument answers 0). The item's Protocol I is
recomputed exactly: over the first 10,000 steps of the 24-bit counter the
positional mean is `3999/2000` with largest step `14`, and the Gray ordering
is `1` with largest step `1` — the item's own 1.9995, 14 and 1.0.

**The gate, written before the instrument was measured** (D13),
`tests/test_bit_cost.py`: the three declared questions answered with the
three check values exact; the closed forms equal an enumerated cycle for
widths 1 to 8; the random-pair null equals an enumeration at width 4;
Protocol I equals the item's own figures; an ordering is measured exactly;
`tool bit cost` answers the report and the English opening reaches it.
Seen: **12 passed**. `tool bit cost` answers through `GLM.py -q "what is the
bit cost of the 24-bit binary counter"` and `intake use wobble` records that
run. I2 (the Lean build) is still the owner's step.

**What this does not say.** The number-theory claims stayed left open in §1 until Phase 424 read the folder in [`EXACT_WOBBLE_STUDY.md`](EXACT_WOBBLE_STUDY.md); the float entropy and optical claims remain refused. No Lean build ran, so no file is Lean verified and the item is not absorbed.

## The folders, one at a time


The register D23 asks for: one row per folder of the supplied item,
what it holds, and its verdict. `named` means the study names the
folder and does not read it; `unread` means the study does not name
it at all. Neither is a reading, and the census counts both.


| folder | what it holds | verdict |
|---|---|---|
| `Exact Integer Wobble/` | 14 files: 7 JSON, 2 Python, 2 markdown, 2 PNG | taken |

*Last altered 21 December 2026 (Phase 424: D23 folder `Exact Integer Wobble/` read in `EXACT_WOBBLE_STUDY.md`, register `named` to `taken`; §9 I3 taken on 15 December 2026; D23 folder register of 13 December 2026 kept).*
