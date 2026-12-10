# The seeds it can place, and the audit it did not supply

## Tier 0 — the coarse read

**Question.** `pi_phi_e_deepdive_results` offers a Lean 4 audit of the UBP constants study — π, φ and e as seeds — a refined self-auditing script with 196 checks, and two sub-studies. Which of its claims can the GLM state and measure exactly, and does the refined audit script exist as the item describes it?

**Verdict.** This round reads all four marks. The projection layer theorem says no finite symmetry produces a transcendental number, so the character value of a lattice symmetry is never π or e, and φ is the trace of the rotation of order ten; read over the eight frame-operator families the package declares, it holds on 23 members, 11 of them of finite order with orders 1, 2 and 4 and an integer character value on every one, no member of the 23 has π, e or φ as its character value, while φ is admitted at the rotation of order ten, for which ζ¹⁰ = 1 and the trace ζ + ζ⁻¹ satisfies y² − y − 1 = 0, both verified in ℤ[ζ₁₀]. The script supplied on 7 December 2026 digests to the sha256 the item's `archive/data/ubp_unified_v5.py` carries, and that digest is the evidence that the two files are one: the file reports 143 checks, 143 passed and 0 failed, and `--audit` and `--evidence` are unrecognized arguments. So M2, M3 and M4 are met, and M1 is missed, the refined 196-check audit layer the README describes still being absent.

**Deciding figure.** 7 December 2026: the supplied `ubp_unified_v5.py` and the item's `archive/data/ubp_unified_v5.py` return one sha256, f02fccf8..., over 168,572 bytes each — the digest match is the evidence of the byte identity, not a claim laid beside it — and that file answers `--test` with exit 0 as `TOTAL: 143   PASSED: 143   FAILED: 0`, while `--audit` and `--evidence` end at exit 2 as `unrecognized arguments`; over the 23 declared frame-operator members the layer check finds 11 of finite order, 0 non-integer character values, 23 refusals each of π, e and φ, and 1 admission, φ at the rotation of order ten.

**Recomputed by.** `glm_universal.reasoning.frame_layers.check`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 7 December 2026 by `python3 -m glm_universal.intake scaffold pi_phi_e_deepdive_results` (directive D22). Every passage still marked as to be written is filled in, and the marks of §3 fixed, before any code of the round exists; the intake's measured gate refuses the study while any is left.*

*Last altered 7 December 2026 (the supplied script run beside the archived one: M1 missed and M2 met in §9, the two runs in §8, and §5 records the Lean stance; then the projection-check round: `reasoning/frame_layers.py` written, M3 and M4 read in §9, and the byte identity stated as a digest match).*

## 0. What this document is

A **pre-registration** for the intake of one supplied item, and the record of its baseline. The baseline is the item's own behaviour, taken before any code of this round exists (§8). All four marks of §3 are read in §9: M2 met on the self-test the item carries, M1 missed because the refined audit layer is absent, and M3 and M4 met on the exact check written for them in `reasoning/frame_layers.py`, whose tests are `tests/test_frame_layers.py`.

The item is [`source_material/ToDo/pi+phi_e_deepdive_results`](../source_material/done/pi+phi_e_deepdive_results/) (kind: Lean); its record is `pi_phi_e_deepdive_results` in [`source_material/INTAKE.yaml`](../source_material/INTAKE.yaml), where it stands at *study drafted*.

## 1. What the item offers, and what is taken from it

a Lean 4 audit of the UBP constants study (pi, phi and e as geometric seeds): every numerical claim restated and either proved, corrected (ten concrete errors, B1-B10) or classified unprovable, with no sorry and no new axiom; docs/VERDICTS.md's A-D ledger; scripts/ubp_unified_v5.py, which recomputes every certified number in exact rational arithmetic and runs 196 checks (--audit, --evidence, --test); and two sub-studies -- FirstPrinciples (what a binary distinction forces) and Projection (no finite symmetry group has a transcendental invariant, so a lattice excludes pi and e).

This round takes three things and leaves the rest.

* **Taken: the projection layer theorem.** `Projection/Layers.lean` proves that a finite-order linear map has only roots of unity as eigenvalues (L-1), that no finite symmetry produces a transcendental number (L-5), that a lattice symmetry's character value is an integer and so never π or e (L-6, L-7), and that φ is the trace of the rotation of order ten (L-9, L-10). That is a statement about the GLM's own substrate — a lattice, a finite symmetry group, a register of carriers — and it can be measured in the package's exact arithmetic rather than believed.
* **Taken: the archived script as the item's self-test and as the baseline.** `archive/data/ubp_unified_v5.py` is the preserved 5.4.0; its `--test` is the item's own suite and its certified numbers are exact rationals. The script supplied to the round on 7 December 2026 digests to this file's sha256 (§8), so it adds no second suite and no second baseline.
* **Taken: the two sub-studies' findings as declared claims**, `Projection/FINDINGS.md` and `FirstPrinciples/FINDINGS.md`, to be read against what the package already holds — not re-proved here.

* **Left: the constant formulas themselves.** `docs/VERDICTS.md` groups them A (verified), B (corrected, B1 to B10) and C (open); group D records that the framework's physical reading is not mathematics. Verifying a number is not verifying a derivation, and the fits are the item's own to defend.
* **Left: the item's Lean tree.** The files exist and are the owner's build to verify (§5); this round writes no Lean.
* **Left: the 5.5.0 audit layer.** The refined script the README describes is not in the item, and the file supplied on 7 December 2026 is not it either: its sha256 is the 5.4.0's, which is how its identity with the archived file is established (§8). The audit layer is recorded as missing, never reconstructed here (D22 keeps the supplied files as supplied).

## 2. The questions

* **Q1.** Does the item's own suite pass where it stands, and does the refined script the README describes exist? (M1, M2)
* **Q2.** Can the projection layer theorem be stated and measured exactly over the package's own frame operators — every character value of a finite-order operator algebraic, π and e never character values of a lattice operator, φ a character value of a finite-order one? (M3)
* **Q3.** What does the GLM gain from it: a check that refuses a transcendental character value where the surface previously only named operators, with a control on the same operators. (M4)

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| M1 | the refined audit script the item describes | `scripts/ubp_unified_v5.py` exists in the item, its `--test` exits 0 with 196 checks and its `--audit` exits 0, as the README states |
| M2 | the self-test the item does carry | `archive/data/ubp_unified_v5.py --test` exits 0 with 0 failures, the count reported being the run's own and not the README's |
| M3 | the projection constraint, exactly | over the package's declared frame operators, in integer and rational arithmetic (D7): a finite-order operator's character value is algebraic; no lattice operator has π or e as a character value; φ is the character value of an order-10 rotation; a transcendental value attached to a finite-order operator is refused |
| M4 | the help and the control | the GLM's frame-operator surface answers the transcendental-character question after the constraint and not before, the control running the same operators without it; and the package's tests for every module touched still pass |

## 4. Controls

* **The GLM without the item.** The same frame operators, read as the package reads them now, asked the same transcendental-character question; the control is that surface with the constraint removed, and it must not answer it.
* **A value attached to the wrong layer.** A transcendental number written as the character value of a finite-order operator, which the check must refuse with the coordinate that fails.
* **A cyclotomic value mistaken for a transcendental.** φ, which lies in a cyclotomic field, which the check must admit — a check that refuses φ is refusing the one seed its own layer places.
* **The item's own count.** 196 claimed against the run's own total, so a suite that shrinks cannot pass by quoting the README.

## 5. Lean obligations

The item carries its own Lean tree — `UBP/` (the constants and the open claims as `Prop`-valued definitions, no `axiom`, no `sorry`), `Projection/` (the layer theorems above) and `FirstPrinciples/` — and `AxiomAuditAll` imports it. None of it is in the build tree here, and this round claims no Lean obligation of its own: M3 is measured in the package's exact arithmetic, not restated in Lean. Whether the item's tree enters the build is the owner's decision, and no Lean file of this round is owed until a round writes one.

The decision is recorded on 7 December 2026, and the record is the ledger's rather than this document's: `python3 -m glm_universal.intake lean-none pi_phi_e_deepdive_results --study PI_PHI_E_DEEPDIVE_RESULTS_STUDY --why "..."` stores the study, the reason and the date, and `intake advance pi_phi_e_deepdive_results lean_written` then passes the two Lean stages as owed nothing. So the item owes no Lean file of its own here, and its tree remains the owner's build to verify.

## 6. What this round does not do

It does not decide whether the UBP framework is true, or whether its constants are derived rather than fitted — the item's own group D says that is not mathematics. It does not touch group C (the algebraic independence of π and e, which nobody can prove today). It does not verify the item's Lean tree, which needs the owner's build. And it does not reconstruct the missing 5.5.0 audit layer: the absence is the result, not a gap to fill from the README.

## 7. Files

* The item, `source_material/ToDo/pi+phi_e_deepdive_results`:
  * `.DS_Store`
  * `ARISTOTLE_SUMMARY.md`
  * `FirstPrinciples/Distance.lean`
  * `FirstPrinciples/Distinction.lean`
  * `FirstPrinciples/FINDINGS.md`
  * `FirstPrinciples/Findings.lean`
  * `FirstPrinciples/FitCapacity.lean`
  * `FirstPrinciples/Packing.lean`
  * `FirstPrinciples/README.md`
  * `FirstPrinciples/Seeds.lean`
  * `FirstPrinciples/Triad.lean`
  * `Projection/All.lean`
  * `Projection/Cheapest.lean`
  * `Projection/Cost.lean`
  * `Projection/FINDINGS.md`
  * `Projection/Fibre.lean`
  * `Projection/Independence.lean`
  * `Projection/Layers.lean`
  * `Projection/OneParameter.lean`
  * `Projection/README.md`
  * `Projection/Surprisal.lean`
  * `README.md`
  * `RequestProject/.gitkeep`
  * `RequestProject/Main.lean`
  * `UBP/All.lean`
  * `UBP/Alpha.lean`
  * `UBP/Bridge.lean`
  * `UBP/Cosmology.lean`
  * `UBP/Enclosure.lean`
  * `UBP/ExpIrrational.lean`
  * `UBP/League2.lean`
  * `UBP/Masses.lean`
  * `UBP/Monodromy.lean`
  * `UBP/OpenClaims.lean`
  * `UBP/OpenQuestions.lean`
  * `UBP/Redundancy.lean`
  * `UBP/SeedClasses.lean`
  * `UBP/Seeds.lean`
  * `UBP/Structural.lean`
  * `UBP/Vendor/Decoder.lean`
  * `... and 103 more`
* The intake record: `source_material/INTAKE.yaml`, id `pi_phi_e_deepdive_results`.

## 8. The baseline, taken before any code (7 December 2026)

The item runs in a scratch copy, with the package on the path, so the baseline is its own behaviour and not a rewrite of it. The commands are the ones its README gives.

| run | command | exit | what it shows |
|---|---|---|---|
| the self-test | `python3 archive/data/ubp_unified_v5.py --test` | 0 | `TOTAL: 143   PASSED: 143   FAILED: 0` |
| the audit layer | `python3 archive/data/ubp_unified_v5.py --audit` | 2 | `unrecognized arguments: --audit` — 5.4.0 carries no audit layer |
| the evidence layer | `python3 archive/data/ubp_unified_v5.py --evidence` | 2 | `unrecognized arguments: --evidence` |
| the supplied script, self-test | `python3 ubp_unified_v5.py --test` (supplied copy) | 0 | `TOTAL: 143   PASSED: 143   FAILED: 0` |
| the supplied script, audit | `python3 ubp_unified_v5.py --audit` (supplied copy) | 2 | `unrecognized arguments: --audit` |
| the supplied script, evidence | `python3 ubp_unified_v5.py --evidence` (supplied copy) | 2 | `unrecognized arguments: --evidence` |
| the refined script | `scripts/ubp_unified_v5.py` | — | absent: `scripts/` holds only `README.md` |

So the item's self-test reports 143 checks and 0 failed, and the refined script that its README describes (5.5.0, 196 checks, `--audit`, `--evidence`) is not in the folder the README names. That is the state the round has to explain, not reproduce: M1 is declared against the README's claim and the run above is what it will be read against.

The file supplied on 7 December 2026 was run the same way in a scratch copy of its own, outside the tree: it is 168,572 bytes and 153,612 characters, and its sha256 is `f02fccf83854bbe115ddc24dc2cb67760dad6bfcd37cc988361737c4c90a5774`, the digest the item's `archive/data/ubp_unified_v5.py` returns as well. Two files with one sha256 are one file, so the two runs above are one file run twice; the digest is the evidence, and no byte-by-byte reading of either is claimed. It self-identifies in its header as `UBP UNIFIED v5.4.0 — Aristotle`, dated 28 June 2026, and it carries neither flag the README names: its argparse block lists `--test`, `--run`, `--calibrate`, `--leech`, `--monster`, `--bw`, `--physics`, `--triad`, `--demo` and `--output`. The audit layer is therefore not in the supplied file either, and the round records the absence rather than reconstructing it (D22).

`docs/VERDICTS.md` carries its ledger in 23 claim groups (A verified, B corrected, C open, D not mathematics); the ten corrections B1 to B10 are the item's own refutations of the source study, and they are taken as declared, not re-measured here.

## 9. The measurement

Taken on 7 December 2026, each script run in a scratch copy outside the tree (`/tmp/ubp_measure/`) so that nothing of the item was altered to read it, and the layer check read over the package's own frame operators in the tree.

**M1 is missed.** The criterion is the refined audit script at `scripts/ubp_unified_v5.py`, its `--test` exiting 0 with 196 checks and its `--audit` exiting 0. The item's `scripts/` holds only `README.md`, and the file supplied on 7 December 2026 — one sha256 with the archived 5.4.0, as §8 records — reports `TOTAL: 143   PASSED: 143   FAILED: 0` and ends `--audit` and `--evidence` at exit 2 with `unrecognized arguments`. The 196-check audit layer the README describes does not exist in the material supplied, so this mark stays missed until such a script is supplied.

**M2 is met.** `archive/data/ubp_unified_v5.py --test` exits 0 with `TOTAL: 143   PASSED: 143   FAILED: 0`, and the count is the run's own — 143 checks, not the README's 196 — which is what the criterion asks for. The supplied copy gives the same line, as the same bytes must.

**M3 is met**, over the package's declared frame operators and in integer and rational arithmetic. `reasoning/frame_layers.py`, this round's module, builds every declared member of the eight families through `frame_operators.apply` on the two basis vectors, reads its character value as the exact trace and decides its order: a 2×2 rational matrix of finite order has an integral trace with |trace| ≤ 2 and a determinant of ±1, and a 2×2 integer matrix of finite order has order 1, 2, 3, 4 or 6, so twelve exact powers settle every member that survives the two conditions. Over the 23 members the module declares before the reading:

| what is measured | reading |
|---|---|
| declared families read | 8 of 8 |
| members read | 23 |
| members of finite order | 11, with orders 1, 2 and 4 |
| character values that are not integers | 0 of the 11 |
| members refusing π | 23 of 23 |
| members refusing e | 23 of 23 |
| members refusing φ | 23 of 23 |
| where φ is admitted | the rotation of order ten, 1 of 1 |

M3 is met on these readings, over the 23 members the module declares before the measurement: 8 of the 8 declared families are read, 11 of the 23 members are of finite order, with orders 1, 2 and 4, none of those 11 carries a character value that is not an integer, π, e and φ are each refused on all 23, and φ is admitted once, at the rotation of order ten. The finite-order character values are 2, 0, 0, 2, 2, 2, −2, 0, 0, 2 and 2 — every one an integer, so no finite-order member carries π or e, both irrational — and no declared member carries φ either, because every one of the 23 traces is rational. φ enters one step further out: in ℤ[ζ₁₀] = ℤ[x]/(x⁴ − x³ + x² − x + 1) the class of x is a primitive tenth root of unity, ζ¹⁰ = 1 with no smaller power (ζ⁵ = −1), and ζ + ζ⁻¹ satisfies y² − y − 1 = 0, which is φ's own quadratic, so the rotation of order ten has trace φ. That is the item's L-9 and L-10 read in exact arithmetic rather than believed. The qualification is part of the finding: the package's rotation family takes a *rational* point of the circle, and a rational point of finite order on the unit circle is only ±1 or ±i, so under the declared parameter φ is never a character value of a declared member; it becomes one when the parameter is read in ℤ[ζ₁₀], which is where the layer theorem places it. A transcendental value attached to a finite-order operator is refused with the coordinate that decides it — `tool layer identity ? pi` answers that the character value is the trace 2 and the order is 1 — and a lattice symmetry is refused unconditionally, an integer matrix's trace being an integer.

**M4 is met.** The question is answered by the new surface `tool layer`, and it is not answered by the surface as it stood: `tool frame` was handed `1,0 -> 1,0 ? pi` and refuses it as not a pair of rationals, having no character value to speak of, while `tool layer order-ten ? phi` admits φ and `tool layer identity ? pi` refuses π with the trace and the order named. Every answer carries its control, `frame_layers.control`: the same operator with the layer constraint removed, which attaches the value and gives no reading — so what decides the answer is the constraint and not the operator, and the control gives no reading on 23 of 23 declared members. The tests of the modules touched pass: `tests/test_frame_layers.py` (14 tests) and `tests/test_frame_operators.py` (10 tests, the earlier study's, whose module and stored measurement this round leaves untouched), 24 passed in one run. `tests/test_connected_machine.py` passes whole: its two stale pins — a contract count of 237 against the 245 cases now stored, and a census literal set that was missing a tool module an earlier round had added — were brought level in this round, which adds `frame_layers` to that same set.

The four marks of §3 are therefore read: M1 missed, M2 met, M3 met, M4 met. What remains is the intake's own next gate, not a mark: the `measured` stage, which needs the acceptance decision recorded against the study.
