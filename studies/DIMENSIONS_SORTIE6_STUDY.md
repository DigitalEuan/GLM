# The sortie-6 package — Gate M, four exact certificates, and the quadratic-field gap

## Tier 0 — the coarse read

**Question.** What does folder `sortie6-package/` of the supplied `dimensions_aristotle` item hold that the GLM can check exactly, and do its claims stand: the Gate M modular shell engine, the four stored rational certificates of the sixth sortie, the quadratic-field contact probes and the twin-root isolation demonstration?

**Verdict.** Not measured yet — this document pre-registers the folder read and its marks; §8 is written after the measurement.

**Deciding figure.** Not measured yet.

**Recomputed by.** `glm_universal.reasoning.sortie6_audit.audit`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 20 December 2026 by the intake round of Phase 408 (directives D13, D22 and D23): the pre-registration of the D23 folder read of `dimensions_aristotle/sortie6-package/`, written before any module of the round exists.*

## 0. What this document is

A **pre-registration** for one folder read under D23. The supplied item `dimensions_aristotle` is at *tested* in the intake ledger; its study [`DIMENSIONS_ARISTOTLE_STUDY.md`](DIMENSIONS_ARISTOTLE_STUDY.md) re-derived the sextet atlas and Lemma EIO in §8 and §9; [`DIMENSIONS_CERTIFICATE_STUDY.md`](DIMENSIONS_CERTIFICATE_STUDY.md) took `phantom-hunt-certrep/`; [`DIMENSIONS_EXPLORATIONS_STUDY.md`](DIMENSIONS_EXPLORATIONS_STUDY.md) took `explorations/`. The item's folder register still lists five unread folders: `Designed-Dimensions_fifth-sortie/`, `Designed-Dimensions_fourth-sortie/`, `lattice_studies/`, `sortie3-package/` and `sortie6-package/`. This round reads `sortie6-package/`. The pre-registration is §1–§4; §8 is written after the measurement.

The item is [`source_material/ToDo/dimensions_aristotle`](../source_material/ToDo/dimensions_aristotle) (kind: full study). The folder `sortie6-package/` holds 36 files:

* `MANIFEST.txt` (3,285 bytes) and `CHECKSUMS.sha256` (1,376 bytes): the contents list and 14 SHA-256 entries; the manifest names `Designed-Dimensions_Study.pdf`, which is not on disk in this package.
* `packing-study-src/` (14 files: `cover.html`, `main.tex`, `refs-inline.tex`, `refs.bib`, `sec-front.tex`, `sec1-question.tex` to `sec6-computation.tex`, `sec7-attacks.tex`, `sec7-conjectures.tex`, `sec8-programme.tex`): the LaTeX source of the 56-page study; Section 7.7 is "The sixth sortie: the walls and the windows" with Table 8 and equation (25).
* `phantom-hunt/SORTIE6_REPORT.md` (6,293 bytes): the run report for six upgrades (Bareiss simplex, VAS root isolation, Gate M, quadratic fields) and the 10-row flight table.
* `phantom-hunt/src/` (9 Python files): `ph_bareiss.py` (fraction-free simplex in adjugate form), `ph_isolate.py` (VAS root isolation by Vincent continued fractions), `ph_gateM.py` (the modular window: E4, E6, Delta, tau mod 691, theta_Leech = E6^2 + 1008 Delta, E8 shells), `ph_qfield.py` (certificates over a real quadratic field K = Q(sqrt(s))), `sortie6_engine.py` (shim over the sortie-4 engine), `sortie6_run.py` (the 10-job runner), `sortie6_qrun.py` (the algebraic probes), `smoke6_isolate.py`, `smoke6_bareiss.py` (validation batteries).
* `phantom-hunt/certs_sortie6/` (4 JSON certificates): `R_d1_m9_b1.0.json`, `R_d2_m9_b1.0.json`, `W3_d8_m11_b1.2.json`, `W_d4_m11_b1.0.json` with monomial `U`, `V`, `g`, `T_p`, `omegas`, `V0`, `bound_square`, `bound6`.
* `phantom-hunt/sortie6_ledger.jsonl` (10 rows), `sortie6_qledger.jsonl` (14 rows), `gateM_report.json`, `logs/gateM.log`, `logs/sortie6_run.log`, 1 `.DS_Store`.

## 1. What the folder offers, and what is taken

**What is taken this round** is the exact, checkable content:

* the folder inventory and checksums (13 of 14 entries present and matching; the PDF absent; the package's own dependency gap: which supplied Python files import modules not present in the folder);
* **Gate M** rebuilt in exact integers to order 30: E4/E6 from divisor sums, Delta = (E4^3 - E6^2)/1728 integral and equal to the Euler product q*prod(1-q^n)^24, tau(n) = sigma_11(n) mod 691, theta_Leech = E6^2 + 1008 Delta with shells at norms 4..26 equal to the stored list, the minimal shell decomposition 196560 = 1104 + 759*128 + 98304 with 759 octads verified from the tree's own G24 weight-8 count, and theta_E8 = E4 against direct E8 enumeration;
* the **four stored rational certificates** verified exactly (same exact conditions as sortie 4: U(0)=1, exact double root at T_p with G=-U/(t-T_p)^2 positive beyond, V the alternating Laguerre transform of U with exact double zeros at the omegas and W>0 beyond 0, V0=V(0), bound square beta^d/V0^2, the stored six-decimal bound), plus consistency between the certificates, the 10-row flight ledger and the run log;
* the **quadratic-field ledger** read for consistency, the exact K-sign rule checked on samples, and the logical status of the K-certifier's root reduction examined;
* the **twin-root demonstration** of the root isolation smoke test rebuilt independently with Sturm counts and a 1100-rung sign ladder, plus the smoke's small exact Taylor-shift and Mobius checks.

**Left open (not taken):** the 10-job simplex flight itself (wall-clock 13–547 s per row; the six wall rows are search outcomes, not exact claims); the VAS and Bareiss engines' runtime (the supplied modules that import `ph_core`, `ph_exact`, `ph_pinned`, `ph_lattices`, `sortie4_engine` or `sortie4_run` cannot run inside this package alone); the degree-45 35-root isolation timing; the accepted Q1 quadratic-field certificates (the root reduction has a gap — §4 and §8.5); the Leech lattice itself (the theta identity is checked as a q-series; no independent Leech construction is present); the `STUDY-REPORT.md`-style statements beyond the package; and any Lean verification.

## 2. The questions

* **Q1.** What does the folder contain, do the stored checksums match the disk, and which supplied Python files can run from this package alone?
* **Q2.** Does Gate M reproduce exactly: the order-30 expansions, Delta two ways, tau mod 691, the twelve stored Leech shells, the 196560 decomposition over 759 octads and the four E8 shells?
* **Q3.** Do the four stored sortie-6 certificates pass every exact condition, what are their exact bounds, and how do the stored six-decimal `bound6` values relate to them?
* **Q4.** Are the flight ledger and the run log consistent with the four certificates and the six wall rows?
* **Q5.** What does the quadratic-field ledger say, is the K-sign rule exact, and is the claimed reduction "A + B sqrt(s) has a positive root iff A and B share one" valid?
* **Q6.** Does the twin-root demonstration stand (two roots 2^-20 apart at 100, two disjoint isolating intervals, 1100-rung ladder blind), and do the small smoke arithmetic checks hold?
* **Q7.** Which claims are taken, refused or left open, and where does the report's wording outrun its evidence?
* **Q8.** Can the exact sortie-6 audit be reached by a tool and an English question, with focused tests, exact arithmetic, no float and no held check?

## 3. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| H1 | the folder read | all 36 files of `sortie6-package/` are classified by type and role; the 14 `CHECKSUMS.sha256` entries are checked against the disk (the present ones match and a missing file is named); the imports of the nine supplied Python files are checked and those that cannot run from this package alone are named; `sortie6-package/` moves from `unread` to `taken` in the `dimensions_aristotle` register; supplied bytes are unchanged | pending |
| H2 | Gate M rebuilt | in exact integers to order 30: E4 and E6 from divisor sums; Delta integral and equal to the Euler product; tau(n) = sigma_11(n) mod 691; theta_Leech = E6^2 + 1008 Delta with norm-4 = 196560, norm-6 = 16773120 and the twelve stored shells at norms 4..26 equal; 196560 = 1104 + 759*128 + 98304 with 759 the tree's own G24 octad count; E8 shells 240, 2160, 6720, 17520 equal 240 sigma_3(n); the stored `gateM_report.json` checks all true and its shell and E8 detail match | pending |
| H3 | the four certificates | all four stored certificates satisfy the exact conditions: `V` equals the alternating Laguerre transform of `U`, `U(0) = 1`, `certify_u`, `certify_v`, `V0 = V(0)`, `g = -U/(t - T_p)^2`, `bound_square = beta^d / V0^2`; the stored `bound6` is checked against the exact square root in integer arithmetic; the 10-row ledger and the run log agree on the four certified rows and six wall rows | pending |
| H4 | the quadratic-field audit | the 14 qledger rows are read and counted (Q0 rows, Q1 accepted and refused rows, failure reasons); the K-sign function is checked on sample pairs; the counterexample `P(t) = t - sqrt(2)` is recorded to show the claimed `gcd(A,B)` root reduction is false for irrational roots; the code path that skips the root count when `B = 0` is named; report statements not supported by the ledger (the `delta = 1/32` row) are named; the accepted Q1 certificates are left open, not claimed proved or disproved | pending |
| H5 | the twin-root controls | in exact rationals: `(t - 100)(t - 100 - 2^-20)` has two distinct positive roots (Sturm count 2); two disjoint rational intervals each hold exactly one root; the 1100-rung sign ladder on [0, 120] sees 0 sign changes; the smoke's Taylor-shift and Mobius samples are recomputed; the VAS engine runtime and the degree-45 35-root timing are read as the folder's claim, not re-run | pending |
| H6 | controls and refusals | at least four perturbations are refused: a Gate M shell identity with 1008 changed to 1007 fails the classical counts; a certificate with a changed coefficient or `T_p` fails verification; a changed checksum entry fails the checksum comparison; a changed ledger bound fails consistency; and the source-import check flags the missing modules | pending |
| H7 | what is taken, refused or left open | the claims are classified in a table: Gate M, the four certificates, ledger consistency, the twin demonstration and the checksum comparison taken; the simplex flight, the VAS/Bareiss runtimes, the accepted Q1 certificates, the `delta = 1/32` statement, the missing PDF, an independent Leech construction and the "no floats anywhere" wording (metadata uses floats) named as refused or left open | pending |
| H8 | available to the GLM | `reasoning/sortie6_audit.py` holds the audit in integers, `Fraction` and exact decimal strings only (no float); `tool sortie six` and its English routes answer with the marks first; `tools sortie-six` answers on the command line; focused tests pass; the `dimensions_aristotle` record carries `glm_use` and the evidence; no held check ran, no stored measurement was changed or retaken, and no Lean verification is claimed | pending |

## 4. Controls

* **The special values of Gate M.** The stored shells at norms 4 and 6 are the classical 196560 and 16773120; norm 2 is zero; the twelve shells must match the stored report exactly. The decomposition 196560 = 1104 + 759*128 + 98304 is checked with 759 from the tree's own G24 octad count and the geometric counts 1104 = C(24,2)*4 and 98304 = 4096*24.
* **The four certificates.** Each is checked against the exact conditions used for the sortie-4 certificates, with `g` checked against `-U/(t - T_p)^2`, and a perturbed certificate must fail.
* **The checksum and ledger controls.** The stored checksum file is verified line by line; a changed hash is refused. The ledger's certified rows are compared with the certificate JSON files; a changed bound is refused.
* **The K-sign and reduction control.** Exact signs of `a + b*sqrt(s)` are checked against `a^2` versus `s*b^2` on sample pairs. The counterexample `t - sqrt(2)` (A = t, B = -1) shows the stated gcd reduction is false for irrational roots; the source's `if _trim(A) and _trim(B)` branch shows the rational case B = 0 skips the root count. The accepted Q1 rows are therefore reported as left open, not as refuted.
* **The twin-root control.** The two roots 2^-20 apart are isolated by Sturm counts, not by sign changes; the 1100-rung ladder check reproduces the smoke's blind-spot number in exact rational arithmetic.

## 5. Lean obligations

No Lean file is written this round. The finite claims (the q-series coefficients to order 30, the polynomial identities and Sturm counts, the certificate checks) are exact integer and rational statements verified by execution; no Lean verification is claimed. The Lean obligations L1–L5 of `DIMENSIONS_ARISTOTLE_STUDY.md` §5 remain the owner's build.

## 6. What this round does not do

* It does not run the 10-job simplex flight or any of the six wall rows; it does not claim the new certificate is optimal beyond the stated exact bound.
* It does not run the supplied Python modules that need files absent from this package (`ph_core`, `ph_exact`, `ph_pinned`, `ph_lattices`, `sortie4_engine`, `sortie4_run`, `golay_exhaustive.json`).
* It does not prove or refute the accepted Q1 quadratic-field certificates; it records the gap in their root reduction and leaves them open.
* It does not check the missing `Designed-Dimensions_Study.pdf`, any claim outside this package, or any Lean verification.
* It does not edit, rename or date anything under `source_material/`; the supplied folder stays byte as supplied.
* It does not read or run any other folder of `dimensions_aristotle`; it does not run any held check, the cache census, a pinned take or a sign-off gate; it does not retake or change a stored measurement.

## 7. Files

* `source_material/ToDo/dimensions_aristotle/sortie6-package/` — the folder read (36 files; byte as supplied).
* `studies/DIMENSIONS_SORTIE6_STUDY.md` — this study; `studies/DIMENSIONS_SORTIE6_STUDY.yaml` — its manifest.
* `studies/DIMENSIONS_ARISTOTLE_STUDY.md` — its folder register: `sortie6-package/` moves from `unread` to `taken`.
* `src/glm_universal/reasoning/sortie6_audit.py` — the exact sortie-6 audit and its marks.
* `src/glm_universal/runtime/toolbox.py` (`tool sortie six`, its English routes), `src/glm_universal/tools.py` (`tools sortie-six`).
* `src/glm_universal/constants.py` — the folder path constant `SORTIE6_ITEM`.
* `src/glm_universal/tests/test_sortie6_audit.py` — the focused tests; `src/glm_universal/tests/README.md` — its row.
* `source_material/INTAKE.yaml` — the `dimensions_aristotle` record: `glm_use`, evidence and next step.

## 8. The result

**Not measured yet.** The pre-registration is §1–§4; this section is written after the measurement and closes the round.
