# The sortie-6 package — Gate M, four exact certificates, and the quadratic-field gap

## Tier 0 — the coarse read

**Question.** What does folder `sortie6-package/` of the supplied `dimensions_aristotle` item hold that the GLM can check exactly, and do its claims stand: the Gate M modular shell engine, the four stored rational certificates of the sixth sortie, the quadratic-field contact probes and the twin-root isolation demonstration?

**Verdict.** Gate M, the four stored certificates and the twin-root demonstration stand as exact checks; the quadratic-field certifier does not stand as stated. Gate M is rebuilt in exact integers to order 30: Delta is integral and equal to the Euler product, tau(n) = sigma_11(n) mod 691, theta_Leech = E6^2 + 1008 Delta has norm-4 = 196560 and norm-6 = 16773120 and matches all twelve stored shells at norms 4..26, 196560 = 1104 + 759*128 + 98304 with 759 octads counted on the tree's own G24, and theta_E8 = E4 matches the four E8 shells by enumeration. All four stored sortie-6 rational certificates pass every exact condition; the stored six-decimal bounds are a truncation of the exact square roots, so two (0.444677 and 0.300170) are one below the nearest rounding and never overstate. The 10-row flight ledger and run log agree: four certified rows and six named walls. In the quadratic-field ledger (15 rows), Q0 is 3/3 ok, ten Q1 rows fail with `Ubar(T_p) > 0`, and two d=2 Q1 rows are accepted at delta=1/64; but the stated gcd root reduction is false for irrational roots (counterexample `t - sqrt(2)`) and the source skips the root count when B = 0, so the two accepted Q1 rows are left open, not claimed proved or disproved. The report's `delta = 1/32` statement has no ledger row. The twin pair demonstration holds: two roots 2^-20 apart, Sturm count 2, two disjoint rational isolating intervals each hold one root, and a 1100-rung sign ladder sees zero sign changes. The simplex flight, the VAS and Bareiss runtimes, the missing study PDF, an independent Leech construction and the "no floats anywhere" wording (ledger metadata uses floats) are not taken.

**Deciding figure.** All eight marks H1–H8 met: 36 files (472,358 bytes), 13 of 14 checksums match and the PDF is absent, 7 of 9 supplied Python files need absent modules; Gate M to order 30 with the twelve shells 196560, 16773120, 398034000, 4629381120, 34417656000, 187489935360, 814879774800, 2975551488000, 9486551299680, 27052945920000, 70486236999360, 169931095326720 and 196560 = 1104 + 759*128 + 98304; four certificates exact with truncated bounds 0.596512, 0.444677, 0.350827, 0.300170; ledger 10 rows (4 certified, 6 walls); qledger 15 rows (Q0 3/3, Q1 2 accepted left open, 10 refused); twin Sturm count 2 with 0 sign changes on 1,101 rungs; audit marks M1–M6 met 6/6 in 2.87 s.

**Recomputed by.** `glm_universal.reasoning.sortie6_audit.audit`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

---

*Created 20 December 2026 by the intake round of Phase 408 (directives D13, D22 and D23): the pre-registration of the D23 folder read of `dimensions_aristotle/sortie6-package/`, written before any module of the round exists. Closed 20 December 2026: §8 written after the measurement.*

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
| H1 | the folder read | all 36 files of `sortie6-package/` are classified by type and role; the 14 `CHECKSUMS.sha256` entries are checked against the disk (the present ones match and a missing file is named); the imports of the nine supplied Python files are checked and those that cannot run from this package alone are named; `sortie6-package/` moves from `unread` to `taken` in the `dimensions_aristotle` register; supplied bytes are unchanged | met — 36 files (472,358 bytes): 12 TeX, 9 Python, 5 JSON, 2 log, 2 jsonl, 1 HTML, 1 BibTeX, 1 markdown, 1 text, 1 checksums, 1 `.DS_Store`; 13 of 14 SHA-256 entries match and `Designed-Dimensions_Study.pdf` is listed but absent; 7 of 9 Python files need absent modules (`ph_core`, `ph_exact`, `ph_lattices`, `ph_pinned`, `sortie4_engine`, `sortie4_run`; only `ph_bareiss.py` stands alone) and `golay_exhaustive.json` is absent; folder moves to `taken`; supplied bytes unchanged (§8.1) |
| H2 | Gate M rebuilt | in exact integers to order 30: E4 and E6 from divisor sums; Delta integral and equal to the Euler product; tau(n) = sigma_11(n) mod 691; theta_Leech = E6^2 + 1008 Delta with norm-4 = 196560, norm-6 = 16773120 and the twelve stored shells at norms 4..26 equal; 196560 = 1104 + 759*128 + 98304 with 759 the tree's own G24 octad count; E8 shells 240, 2160, 6720, 17520 equal 240 sigma_3(n); the stored `gateM_report.json` checks all true and its shell and E8 detail match | met — all order-30 checks true, the twelve shells equal the stored list, 759 octads counted from the tree's G24, the decomposition and four E8 shells hold, and the stored report and gateM log match (§8.2) |
| H3 | the four certificates | all four stored certificates satisfy the exact conditions: `V` equals the alternating Laguerre transform of `U`, `U(0) = 1`, `certify_u`, `certify_v`, `V0 = V(0)`, `g = -U/(t - T_p)^2`, `bound_square = beta^d / V0^2`; the stored `bound6` is checked against the exact square root in integer arithmetic; the 10-row ledger and the run log agree on the four certified rows and six wall rows | met — all 12 exact checks pass on each of the four certificates; the bounds are 0.596512, 0.444677, 0.350827, 0.300170, each the truncation floor of the exact square root (two differ from the nearest rounding by one in the last place); the 10-row ledger and log agree on the four certified and six wall rows (§8.3, §8.4) |
| H4 | the quadratic-field audit | the 15 qledger rows are read and counted (Q0 rows, Q1 accepted and refused rows, failure reasons); the K-sign function is checked on sample pairs; the counterexample `P(t) = t - sqrt(2)` is recorded to show the claimed `gcd(A,B)` root reduction is false for irrational roots; the code path that skips the root count when `B = 0` is named; report statements not supported by the ledger (the `delta = 1/32` row) are named; the accepted Q1 certificates are left open, not claimed proved or disproved | met — 15 rows: Q0 3/3 ok, Q1 12 with two d=2 rows accepted at delta=1/64 (flat, bound square equal to Q0 d=2), ten refused all with `Ubar(T_p) > 0`; the K-sign samples pass; the counterexample and the `B = 0` branch are recorded; the report says `1/32` but the ledger has no such row; the two accepted Q1 rows are left open (§8.5) |
| H5 | the twin-root controls | in exact rationals: `(t - 100)(t - 100 - 2^-20)` has two distinct positive roots (Sturm count 2); two disjoint rational intervals each hold exactly one root; the 1100-rung sign ladder on [0, 120] sees 0 sign changes; the smoke's Taylor-shift and Mobius samples are recomputed; the VAS engine runtime and the degree-45 35-root timing are read as the folder's claim, not re-run | met — Sturm count 2 in (0, oo); intervals [99, 100 + 2^-21] and [100 + 2^-21, 101] hold 1 root each; the 1,101-rung ladder sees 0 sign changes; Taylor shift `[17, 14, 3]` and Mobius `[1, 4, 6]` hold (a smoke comment typo prints 16t where 14 is checked); sqrt(2) isolated to width at most 2^-19 in 18 bisections; the VAS and Bareiss runtimes are not re-run (§8.6) |
| H6 | controls and refusals | at least four perturbations are refused: a Gate M shell identity with 1008 changed to 1007 fails the classical counts; a certificate with a changed coefficient or `T_p` fails verification; a changed checksum entry fails the checksum comparison; a changed ledger bound fails consistency; and the source-import check flags the missing modules | met — the four perturbations are refused (Gate M with 1007 gives norm-4 different from 196560; `U(0)` changed to 2 fails; a flipped checksum hash differs; a ledger bound raised by 10^-6 fails the comparison) and the import check flags the seven files (§8.6) |
| H7 | what is taken, refused or left open | the claims are classified in a table: Gate M, the four certificates, ledger consistency, the twin demonstration and the checksum comparison taken; the simplex flight, the VAS/Bareiss runtimes, the accepted Q1 certificates, the `delta = 1/32` statement, the missing PDF, an independent Leech construction and the "no floats anywhere" wording (metadata uses floats) named as refused or left open | met — the classification table is in §8.7 |
| H8 | available to the GLM | `reasoning/sortie6_audit.py` holds the audit in integers, `Fraction` and exact decimal strings only (no float); `tool sortie six` and its English routes answer with the marks first; `tools sortie-six` answers on the command line; focused tests pass; the `dimensions_aristotle` record carries `glm_use` and the evidence; no held check ran, no stored measurement was changed or retaken, and no Lean verification is claimed | met — no float site; `tool sortie six` with three English routes and a certificate route, `tools sortie-six`; 17 focused tests pass; the GLM route and intake use recorded; no held check ran and no Lean verification is claimed (§8.8) |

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

All eight marks H1–H8 are met and the audit marks M1–M6 are met 6/6 in 2.87 s. The measurement is `glm_universal.reasoning.sortie6_audit.audit`.

### 8.1 The folder read and its gaps (H1)

The folder holds 36 files, 472,358 bytes: 12 TeX sources, 9 Python files, 5 JSON files (4 certificates and `gateM_report.json`), 2 logs, 2 JSONL ledgers, 1 HTML, 1 BibTeX, 1 markdown report, 1 text manifest, 1 checksum file and 1 `.DS_Store`. `CHECKSUMS.sha256` holds 14 entries: 13 files are present and all 13 match their stored SHA-256; `Designed-Dimensions_Study.pdf` is listed but not on disk. The package cannot run its Python alone: 7 of the 9 supplied files import modules absent from the folder — `ph_gateM.py` needs `ph_lattices`, `ph_isolate.py` and `smoke6_isolate.py` need `ph_core`, `ph_qfield.py` needs `ph_core` and `ph_pinned`, `smoke6_bareiss.py` needs `ph_core` and `ph_exact`, `sortie6_engine.py` needs `sortie4_engine`, `sortie6_run.py` needs `sortie4_engine` and `sortie4_run`; only `ph_bareiss.py` needs nothing outside the standard library. The `golay_exhaustive.json` census file that `ph_gateM.py` looks for is also absent. No supplied file was edited; no `__pycache__` was made in the folder.

### 8.2 Gate M rebuilt in exact integers (H2)

To order 30: E4 and E6 from divisor sums; Delta = (E4^3 - E6^2)/1728 has integer coefficients and equals q*prod(1 - q^n)^24 coefficient for coefficient; tau(n) = sigma_11(n) mod 691 holds for n = 1..30; theta_Leech = E6^2 + 1008 Delta has zero norm-2 coefficient, 196560 at norm 4 and 16773120 at norm 6, and its twelve shells at norms 4..26 equal the stored `gateM_report.json` list: 196560, 16773120, 398034000, 4629381120, 34417656000, 187489935360, 814879774800, 2975551488000, 9486551299680, 27052945920000, 70486236999360, 169931095326720. The minimal shell decomposes as 196560 = 1104 + 759*128 + 98304: 1104 = C(24,2)*4 frames, 759 octads counted independently on the tree's own G24 weight-8 words, 98304 = 4096*24. theta_E8 = E4 matches direct E8 enumeration at shells 240, 2160, 6720, 17520. All six stored report checks are true and the stored gateM log text matches.

### 8.3 The four stored certificates (H3)

Every one of the four stored certificates passes all 12 exact checks: `V` is the alternating Laguerre transform of `U`, the degrees match `m`, `U(0) = 1`, `V(0) = V0 > 0`, `certify_u(U, T_p)`, `certify_v(V, omegas)`, `g = -U/(t - T_p)^2` exactly, `bound_square = beta^d/V0^2`, the degree is odd and the leading-coefficient ratio holds. The stored `bound6` values are exact floors: for R_d1_m9_b1.0 0.596512 (nearest 0.596512), R_d2_m9_b1.0 0.444677 (nearest 0.444678), W3_d8_m11_b1.2 0.350827 (nearest 0.350827), W_d4_m11_b1.0 0.300170 (nearest 0.300171). Two stored bounds are one unit in the last place below the nearest rounding; truncation never overstates. The new d=4, m=11 certificate is W_d4_m11_b1.0 with exact bound square recorded in the JSON.

### 8.4 The flight ledger and the run log (H3)

The ledger has 10 rows: the four certified tags above and six wall rows — `W_d1_m13_b1.0` (W has 2 distinct roots in (0, oo)), `W_d8_m13_b1.2` (pass-1 simplex budget), `W_d23_m15` (G-side: 2 distinct roots of G in (T, oo)), `W_d1_m15_b1.0` and `W_d8_m15_b1.2` (pass-1 budget), `W_d8_m25_ce` (pass-2 ladder infeasible/budget). Each certified ledger row matches its certificate JSON in `d`, `m`, `beta`, `V0`, `bound_square` and `bound6`; the run log has the certified lines with the same bounds and the wall lines with the same reasons. The ledger carries 17 float metadata fields (`time`, `ratio_over_published`, `vs_sortie4_pct`), so the report's "no floats anywhere" wording is outrun by its own metadata, even though the certificate path and stored certificate values are exact strings.

### 8.5 The quadratic-field ledger and the certifier gap (H4)

The qledger has 15 rows: three Q0 rational anchors (all ok) and twelve Q1 rows (d in {2, 8, 23}, s in {2, 3}, delta in {1/8, 1/64}). Two Q1 rows are accepted — `Q1_d2_s2_d1/64` and `Q1_d2_s3_d1/64` — both flat against the rational bound with the same bound square as Q0 d=2: `83333391753215942679961/1000000000000000000000000`. Ten Q1 rows fail, every one with reason `Ubar(T_p) > 0`. The exact sign rule for `a + b sqrt(s)` passes all sample pairs (`3 - 2 sqrt(2) > 0`, `2 - sqrt(3) > 0`, `1 - sqrt(2) < 0`, `-1 + sqrt(2) > 0`, zero). The claimed reduction — `A + B sqrt(s)` has a positive real root iff `A` and `B` share one — is false for irrational roots: with `A(t) = t` and `B(t) = -1`, `A` and `B` share no root (gcd degree 0), yet `t - sqrt(2)` has the positive root `sqrt(2)`. In addition, the source sets `h = pgcd(A, B) if _trim(A) and _trim(B) else []`, so when `B = 0` the root count is skipped entirely; a rational polynomial such as `t - 1` with one positive root would be counted as zero by that branch. Therefore the two accepted Q1 rows are left open: this audit neither proves nor disproves them. The report and Section 7.7 say `delta = 1/32` already fails at d=2, but the stored ledger probes only delta in {1/8, 1/64} and has no 1/32 row; that statement is unsupported by the stored data.

### 8.6 The twin-root demonstration and controls (H5, H6)

In exact rationals, `p(t) = (t - 100)(t - 100 - 2^-20)` has two distinct positive roots (Sturm count 2 in (0, oo), gap 1/1048576). The rational midpoint 100 + 2^-21 splits them into two disjoint intervals [99, 100 + 2^-21] and [100 + 2^-21, 101], each with Sturm count 1. The 1,101-rung sign ladder `x = 120k/1100` (k = 0..1100) sees no root on a rung and 0 sign changes, so the ladder is blind to the twin pair. The smoke's Taylor shift gives `p(t+2) = [17, 14, 3]` and Mobius gives `(t+1)^2 p(t/(t+1)) = [1, 4, 6]`; the smoke file's comment prints `17 + 16t + 3t^2` where its own check and the true value are 14, a comment typo. `t^2 - 2` is isolated in [1, 3/2] and narrowed by exact bisection to width at most 2^-19 in 18 steps with Sturm count 1 throughout. The four perturbations are refused: Gate M with 1007 instead of 1008 fails the classical shell counts; a certificate with `U(0)` changed to 2 fails verification; a flipped checksum hash fails comparison; a ledger bound raised by 10^-6 fails the certificate-ledger comparison. The VAS and Bareiss engines and the degree-45 35-root timing are not re-run.

### 8.7 What is taken, refused or left open (H7)

| folder claim | classification |
|---|---|
| folder census 36 files, 13 of 14 checksums match, PDF absent | verified on disk; the missing PDF is named |
| supplied Python alone re-runs the package | refuted: 7 of 9 files import absent modules and `golay_exhaustive.json` is absent |
| Gate M: Delta two ways, tau mod 691, theta_Leech shells to norm 26, E8 shells | proved in exact integers; the stored report and log match |
| 196560 = 1104 + 759*128 + 98304 | verified with 759 octads independent from the tree's G24 |
| four stored rational certificates | verified exactly; `bound6` values are floors and never overstate |
| 10-row flight ledger and run log | consistent with the four certificates and six wall reasons |
| Q0 anchors and ten refused Q1 rows | read from the ledger; refusal reason `Ubar(T_p) > 0` |
| two accepted d=2 Q1 rows | left open: the gcd reduction is false for irrational roots and the B=0 branch skips the root count |
| `delta = 1/32` already fails | refused as unsupported: no 1/32 row exists in the qledger; the report wording outruns the data |
| twin-root isolation demonstration | verified with exact Sturm counts; the 1100-rung ladder is blind; the smoke comment typo (16t/14t) is recorded |
| the 10-job simplex flight and six wall rows | not re-run: wall-clock budgeted search, 13-547 s per row; read only |
| VAS and Bareiss engines, degree-45 35-root timing | not re-run: the supplied modules need absent files |
| independent Leech construction | left open: the theta identity is checked as a q-series only |
| "no floats anywhere" | outrun by 17 float metadata fields in the ledger; the certificate path is exact strings |
| Lean verification | none claimed |

**Taken on the answering path:** the exact sortie-6 audit `audit`, marks M1–M6, `tool sortie six` with three English routes and a certificate route, `tools sortie-six`, and 17 focused tests. **Left open:** the simplex flight, the VAS/Bareiss runtimes, the two accepted Q1 rows, the missing PDF, an independent Leech construction, claims outside this package and any Lean proof.

### 8.8 The instrument and checks (H8)

`reasoning/sortie6_audit.py` reads the folder read-only and uses integers, `Fraction` and exact decimal strings only; `exactness.module_float_sites` reports no float site. `tool sortie six` answers with the six marks first and has English routes (`show the sortie six audit`, `what does gate m say`, and a certificate route `show the sortie six certificate R_d1_m9_b1.0`); `tools sortie-six` answers on the command line; both were seen to exit 0 with the figures above. `tests/test_sortie6_audit.py` has 17 tests and passed; `tests/test_idle_parts.py` passed 18 tests; the combined run passed 35 tests. `intake use dimensions_aristotle` ran the GLM route and recorded a pass. No held check ran; no stored measurement was retaken or changed; no Lean verification is claimed.

*Last altered 20 December 2026 (Phase 408: the pre-registered sortie-6 package folder read is closed; all eight marks H1–H8 are met, the exact audit is in `reasoning/sortie6_audit.py`, and §8 records the taken, refused and left-open claims).*
