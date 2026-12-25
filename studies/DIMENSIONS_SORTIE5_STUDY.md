# The fifth sortie — the six-contact construction, its exact engine, and the wall ledger

## Tier 0 — the coarse read

**Question.** What does folder `Designed-Dimensions_fifth-sortie/` of the supplied `dimensions_aristotle` item hold that the GLM can check exactly, and do its claims stand: the fraction-free Bareiss engine, the Laguerre zero-padding fix, the published six-contact construction read as a linear solve in the even self-dual sector, the 13-row flight ledger and the lattice shell data?

**Verdict.** The exact engine claims stand, the folder's wall is real, and the published construction is clarified by exact linear algebra; the prose outruns the stored ledger in four places. The Laguerre zero-padding fix is real (the naive transform fails with `IndexError` on `[1, -1]`, the hardened transform returns `[0, 1]`), fast condition rows equal the original rows on `m = 9` and `m = 11`, and the Bareiss affine basis and active vertex equal exact rational elimination. The published six-contact construction reads exactly as 14 even Laguerre coefficients against 14 double-zero conditions at the seven printed contacts: the 14x14 determinant is non-zero modulo 1000003 (so non-zero over Q), so the two-decimal contacts break the vanishing-determinant degeneracy. The `m = 33` even-sector system has 31 rows in 32 unknowns with rank 31 and one free parameter; it fails because the even sector gives `U = V`, so the contact at `T_p` forces `U(T_p) = 0` against the strict primal sign `U(T_p) < 0`. The parity law forces odd degree. All 13 ledger rows failed (0 certified, 7 distinct tags, two `max_rounds` exception rows); the report's m=28 parity row is stored as `scout LP failed at every stride`, its pass-one feasibility and fifth-shell claims are not in the ledger, its zero tripwire claim is vacuous (no row has a tripwire field), and the claimed selftest record 1431.935029 appears only in the report and paper, not in the code or ledger; the reported contact radius 1.9716 is inconsistent with `T_p` (the exact radius floors to 1.9711). The E8, A2 and D4 shell counts hold, and five perturbations are refused. The LP flights, 40-digit Poisson checks, sympy symbolic test and any Lean verification are left open.

**Deciding figure.** All eight marks H1–H8 met, audit marks M1–M6 met 6/6 in 2.09 s: 44 files (2,556,707 bytes); the consolidated manifest's 198 entries give 32 present, 27 matched, 5 stale, 166 absent and 12 extra; 7 of 8 Python files need absent libraries; the 14x14 even-sector determinant is 26528 modulo 1000003; `m=33` has rank 31 in 32 unknowns with 1 free parameter and `U(T_p)=0` against `U(T_p)<0`; the ledger has 13 rows, 0 certified, 7 tags, 6 duplicates and time total 10042/5 s; E8/A2/D4 shells match; five perturbations refused.

**Recomputed by.** `glm_universal.reasoning.sortie5_audit.audit`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

---

*Created 20 December 2026 by the intake round of Phase 409 (directives D13, D22 and D23): the pre-registration of the D23 folder read of `dimensions_aristotle/Designed-Dimensions_fifth-sortie/`, written before any module of the round exists. Closed 20 December 2026: §8 written after the measurement.*

## 0. What this document is

A **pre-registration** for one folder read under D23. The supplied item `dimensions_aristotle` is at *tested* in the intake ledger; [`DIMENSIONS_ARISTOTLE_STUDY.md`](DIMENSIONS_ARISTOTLE_STUDY.md) re-derived the sextet atlas and Lemma EIO in §8 and §9; [`DIMENSIONS_CERTIFICATE_STUDY.md`](DIMENSIONS_CERTIFICATE_STUDY.md) took `phantom-hunt-certrep/`; [`DIMENSIONS_EXPLORATIONS_STUDY.md`](DIMENSIONS_EXPLORATIONS_STUDY.md) took `explorations/`; [`DIMENSIONS_SORTIE6_STUDY.md`](DIMENSIONS_SORTIE6_STUDY.md) took `sortie6-package/`. The folder register now lists four unread folders: `Designed-Dimensions_fourth-sortie/`, `Designed-Dimensions_fifth-sortie/`, `lattice_studies/`, `sortie3-package/`. This round reads `Designed-Dimensions_fifth-sortie/` (44 files, 2,556,707 bytes) — the sortie just before the sixth, and the folder that carries `ph_core.py` and `ph_lattices.py`, two modules the sortie-6 package imported but did not hold.

The folder holds:

* `SORTIE5_REPORT.md` and `phantom-hunt/SORTIE5_REPORT.md` (identical), the run report: the published six-contact construction deciphered, a feasibility atlas, the measured wall, the delivered engine and the named next computation.
* `MANIFEST-consolidated.txt`: the contents list of the **consolidated edition** (198 files), not of this 44-file folder.
* `packing-study-src/` (31 files: 13 TeX, 12 PNG figures, `cover.html`, `refs.bib`, 4 LaTeX build side files). Section 7.7 of `sec7-attacks.tex` is "The fifth sortie: the six contacts, deciphered and flown".
* `phantom-hunt/src/` (8 Python files): `ph_s5.py` (the sortie-5 engine: Bareiss fraction-free affine basis and active vertex, fast exact condition rows, kappa 0/1/2 arbiters, pair-bracketed cuts, tie audit), `sortie5_sixcontact.py` (the driver and its selftest), `diag_s5_anchor.py` (the anchor scout-LP diagnostic), and the carried pipeline `ph_core.py`, `ph_lp.py`, `ph_conic.py`, `ph_duality.py`, `ph_lattices.py`.
* `phantom-hunt/sortie5_ledger.jsonl`: 13 flight rows, all `ok: false`, in seven tags.

## 1. What the folder offers, and what is taken

**What is taken this round** is the exact, checkable content:

* the folder census, the duplicated report, and the manifest comparison: how much of `MANIFEST-consolidated.txt` belongs to this folder, what matches, what went stale and what is new; which supplied Python files can run from this folder in this workspace;
* the exact arithmetic core claims: the zero-padding fix of `to_laguerre` (naive failure on a zero remainder, hardened round-trip), the equality of the fast condition rows and the per-basis-vector construction on the selftest cases, the equivalence of the Bareiss fraction-free solvers with exact rational elimination, and the two identical definitions of `certify_structured_k1`;
* the published six-contact construction read as exact linear algebra: the degree relation 4m+2 = 26 for m = 6, the 14 even Laguerre coefficients against the 14 double-zero conditions at the seven printed contacts, the exact determinant test (non-zero at the two-decimal values, so the vanishing-determinant degeneracy is broken there), the 1-dimensional even-sector ray at m = 33 with its exact sign obstruction, the parity law for odd dimension, and the contact-radius bound;
* the 13-row ledger and the report's claims about it: certified count, wall reasons, exception rows, duplicate tags, time total, the m=28 parity row, and the claims that are not stored in the ledger;
* the lattice shell data of `ph_lattices.py` in exact integers and rationals: the E8 enumeration against 240 sigma_3(n), the A2 shell counts against the representation formula, and the D4 scaled shells;
* the selftest claims checked against the folder's own source: what the selftest actually tests, and whether the reported m=13 w3 record 1431.935029 appears anywhere in this folder.

**Left open (not taken):** the LP flights themselves (scipy is absent, and each row took 3 s to 300 s); the 40-digit Poisson checks of `ph_lattices.py` and the symbolic selftest of `ph_duality.py` (mpmath and sympy are absent); the feasibility atlas claims that the ledger does not store (kappa=2 six/seven-contact rows, fifth-shell rows, pass-one feasibility flags); any certificate beyond this folder; and any Lean verification.

## 2. The questions

* **Q1.** What does the folder hold, does `MANIFEST-consolidated.txt` describe this folder, and which supplied Python files can run here?
* **Q2.** Do the exact-core claims hold: the `to_laguerre` zero-padding fix, the fast condition rows equal to the original rows, the Bareiss solvers equal to rational elimination, and the duplicate `certify_structured_k1` definition?
* **Q3.** Does the published six-contact construction stand as exact linear algebra: 4m+2 = 26, 14 coefficients against 14 double zeros, a non-zero determinant at the printed contacts, the m=33 even-sector ray and its sign obstruction, the parity law, and the contact-radius inequality?
* **Q4.** What does the 13-row ledger say, and which report claims about it are supported, vacuous or absent from this folder?
* **Q5.** Do the lattice shell claims hold in exact counts: E8 enumeration against 240 sigma_3(n), the A2 formula, and the D4 scaled shells?
* **Q6.** Which claims are taken, refused or left open, and where do the report and code disagree (the selftest's m=13 record, the radius value, the parity row's reason)?
* **Q7.** Can the exact fifth-sortie audit be reached by a tool and an English question, with focused tests, exact arithmetic, no float and no held check?

## 3. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| H1 | the folder read | all 44 files of `Designed-Dimensions_fifth-sortie/` are classified by type and role; the two report copies match; `MANIFEST-consolidated.txt` is compared with the disk (present, matching, stale, absent, extra); the imports of the eight supplied Python files are checked and those that cannot run in this workspace are named; `Designed-Dimensions_fifth-sortie/` moves from `unread` to `taken` in the `dimensions_aristotle` register; supplied bytes are unchanged | met — 44 files (2,556,707 bytes): 13 TeX, 12 PNG, 8 Python, 4 LaTeX side, 1 HTML, 1 BibTeX, 2 markdown, 1 jsonl, 1 text, 1 `.DS_Store`; reports identical; consolidated manifest 198 entries with 32 present, 27 matched, 5 stale (four TeX files and `ph_core.py`), 166 absent, 12 extra; no certs or logs folder; 7 of 8 Python files need absent scipy/mpmath/sympy, only `ph_core.py` stands alone; folder moves to `taken`; bytes unchanged and no `__pycache__` (§8.1) |
| H2 | the exact core and engine claims | the naive `to_laguerre` fails on `[1, -1]` with `alpha = 0` and the hardened routine returns `[0, 1]`; round-trips hold; the fast condition rows equal the original rows exactly on `m = 9` (one omega) and `m = 11` (two omegas); the Bareiss affine basis and active vertex agree with exact rational elimination on the same system and on a control system; `certify_structured_k1` has two identical definitions; the selftest source is read and its actual checks are stated | met — naive raises `IndexError`, hardened returns `[0, 1]`, round-trips hold; condition rows equal on m=9 (3 rows) and m=11 (5 rows); Bareiss equals RREF (particular, basis and residuals, free dim 5); active vertex `[7, -3, 5/2]` equals on both; two identical `certify_structured_k1` definitions; the selftest tests four items and the m=13 claim is absent (§8.2) |
| H3 | the published construction and even sector | `4*6 + 2 = 26`; 14 even Laguerre coefficients for degree 26 against 14 double-zero conditions at the seven printed contacts; the 14x14 determinant is non-zero over the rationals (certified modulo a prime) and a repeated-contact control has determinant zero; at `m = 33` the 31-row even-sector system in 32 unknowns is consistent over the rationals and leaves one free parameter; the even sector gives `U = V`, so the contact at `T_p` forces `U(T_p) = 0` against the strict primal sign `U(T_p) < 0`; the parity law makes even degree impossible; `T_p < 8*pi` and the contact radius is below 2, with the quoted 1.9716 checked against the exact radius | met — 14 even coefficients and 14 conditions; determinant 26528 mod 1000003 (non-zero over Q) and 0 on the repeated-contact control; m=33 has 31 rows, 32 variables, rank 31 and 1 free parameter; `U = V` in the even sector gives the exact sign contradiction at `T_p`; the parity ratio holds and makes even degree impossible; `T_p < 8*pi`; exact radius floors to 1.9711, so the quoted 1.9716 is inconsistent (§8.3) |
| H4 | the ledger and the report | all 13 rows are read: 0 certified, 7 distinct tags, duplicate count, exact time total, exception rows (`max_rounds` not defined), wall reasons, the m=28 parity row; the report's ledger claims are classified as supported, vacuous or absent; the `m = 13` w3 record 1431.935029 is searched in the folder and its absence from the selftest source is recorded | met — 13 rows, 0 certified, 7 distinct tags, 6 duplicates, time total 10042/5 s, two `max_rounds` exceptions, m=28 row reason `scout LP failed at every stride` at 27/10 s, 0 tripwire fields; report's 13 rows supported, zero tripwire vacuous, pass-one and fifth-shell and kappa-2 claims not in the ledger; 1431.935029 in report and paper only, not in code, ledger or selftest (§8.4) |
| H5 | the lattice shells and controls | E8 enumeration matches 240 sigma_3(n) for n = 1..6; the A2 scaled shell counts match the representation formula on a stated range; the D4 scaled shell counts match the known theta coefficients up to a stated shell; four perturbations are refused (repeated contact determinant zero, inconsistent linear system rejected, E8 constant changed fails, ledger row flipped or even-sector rank dropped fails) | met — E8 shells 240, 2160, 6720, 17520, 30240, 60480 match 240 sigma_3(n); A2 scaled and dual match the divisor-character formula for N=1..30; D4 scaled shells at 4, 8, 12 are 24, 24, 96; five perturbations refused (§8.5) |
| H6 | what is taken, refused or left open | the claims are classified in a table: folder census, exact core, Bareiss solver, published-construction determinant, m=33 ray and sign obstruction, parity law, shell counts taken; the LP flights, 40-digit Poisson checks, sympy symbolic test, lost atlas claims, report's selftest m=13 claim and the rounded radius slip refused or left open | met — the classification table is in §8.6 |
| H7 | available to the GLM | `reasoning/sortie5_audit.py` holds the audit in integers, `Fraction` and exact strings only (no float); `tool sortie five` and its English routes answer with the marks first; `tools sortie-five` answers on the command line; focused tests pass; the `dimensions_aristotle` record carries `glm_use` and the evidence; no held check ran, no stored measurement was changed or retaken, and no Lean verification is claimed | met — no float site; `tool sortie five` with three English routes and five topic routes, `tools sortie-five`; 10 focused tests pass; the GLM route and intake use recorded; no held check ran and no Lean verification is claimed (§8.7) |
| H8 | the folder's value to the machine | the round states in study §8 how the exact-Bareiss engine, the decoded even-sector construction and the ledger audit let the GLM derive answers instead of quoting a stored table | met — §8.8 states the derived capabilities and the link to the sortie-6 package's missing `ph_core.py` and `ph_lattices.py` |

## 4. Controls

* **The zero-padding control.** `to_laguerre([1, -1], 0)` = `L_1^0` is the smallest polynomial whose remainder trims to nothing early; the naive loop raises `IndexError`, the hardened loop returns `[0, 1]`. Round-trips are checked for `alpha` in {0, 21/2, 12}.
* **The solver control.** The actual `m = 11` condition system is solved by both the Bareiss and the RREF affine basis; particular solution, nullspace basis and residuals are compared. A deterministic active system with a redundant row is solved by both active-vertex routines.
* **The determinant control.** The 14x14 matrix at the seven printed contacts is non-singular modulo 1000003 (a certificate of non-zero determinant over Q); a control with one contact repeated gives determinant zero, showing the test separates singular from non-singular contact sets.
* **The even-sector contradiction.** With odd Laguerre coefficients zero, `V = U`; `T_p` is the first contact omega; a kappa = 0 certificate requires `U(T_p) < 0` while `V(T_p) = 0` forces `U(T_p) = 0`. This is an exact contradiction independent of the ray.
* **The shell controls.** E8 by direct enumeration, A2 by direct enumeration against the divisor-character formula, D4 scaled shells against the known theta coefficients; the 240 constant perturbed to 239 fails at the first shell.
* **The ledger control.** A ledger row flipped from `ok: false` to `ok: true` makes the zero-certified mark fail; a perturbed even-sector contact set dropping the rank makes the one-free-parameter count fail.

## 5. Lean obligations

No Lean file is written this round. The finite claims (polynomial identities, exact ranks and determinants, shell counts) are exact integer and rational statements verified by execution; no Lean verification is claimed. The Lean obligations L1–L5 of `DIMENSIONS_ARISTOTLE_STUDY.md` §5 remain the owner's build.

## 6. What this round does not do

* It does not run the LP flights, the supplied modules that need scipy, mpmath or sympy, or any 40-digit Poisson check.
* It does not claim a new packing bound or certificate; it audits the folder's exact claims and records its wall.
* It does not edit, rename or date anything under `source_material/`; the supplied folder stays byte as supplied, and no `__pycache__` is made there.
* It does not read other folders of `dimensions_aristotle` as sources; it does not run any held check, the cache census, a pinned take or a sign-off gate; it does not retake or change a stored measurement.

## 7. Files

* `source_material/ToDo/dimensions_aristotle/Designed-Dimensions_fifth-sortie/` — the folder read (44 files; byte as supplied).
* `studies/DIMENSIONS_SORTIE5_STUDY.md` — this study; `studies/DIMENSIONS_SORTIE5_STUDY.yaml` — its manifest.
* `studies/DIMENSIONS_ARISTOTLE_STUDY.md` — its folder register: `Designed-Dimensions_fifth-sortie/` moves from `unread` to `taken`.
* `src/glm_universal/reasoning/sortie5_audit.py` — the exact fifth-sortie audit and its marks.
* `src/glm_universal/runtime/toolbox.py` (`tool sortie five`, its English routes), `src/glm_universal/tools.py` (`tools sortie-five`).
* `src/glm_universal/constants.py` — the folder path constant `FIFTH_SORTIE_ITEM`.
* `src/glm_universal/tests/test_sortie5_audit.py` — the focused tests; `src/glm_universal/tests/README.md` — its row.
* `source_material/INTAKE.yaml` — the `dimensions_aristotle` record: `glm_use`, evidence and next step.

## 8. The result

All eight marks H1–H8 are met and the audit marks M1–M6 are met 6/6 in 2.09 s. The measurement is `glm_universal.reasoning.sortie5_audit.audit`. The published construction is clarified by exact linear algebra; the prose outruns the stored ledger in four places, and the folder's wall and the Laguerre zero-padding fix are real.

### 8.1 The folder read and the stale consolidated manifest (H1)

The folder holds 44 files, 2,556,707 bytes: 13 TeX sources, 12 PNG figures, 8 Python files, 4 LaTeX side files (`main.aux`, `main.log`, `main.out`, `main.toc`), `cover.html`, `refs.bib`, two markdown reports, one JSONL ledger, `MANIFEST-consolidated.txt` and one `.DS_Store`. The two reports (`SORTIE5_REPORT.md` and `phantom-hunt/SORTIE5_REPORT.md`) are byte-identical. `MANIFEST-consolidated.txt` is the contents list of the **consolidated edition** (198 entries), not of this folder: 32 listed files are present, 27 match hash and size, 5 are stale (`packing-study-src/sec-front.tex`, `sec7-attacks.tex`, `sec7-conjectures.tex`, `sec8-programme.tex` and `phantom-hunt/src/ph_core.py`, all updated for the fifth sortie), 166 listed files are absent, and 12 files are extra (the sortie-5 report and ledger, `ph_s5.py`, `sortie5_sixcontact.py`, `diag_s5_anchor.py`, the four LaTeX side files, `MANIFEST-consolidated.txt` and `.DS_Store`). The manifest does not list the report or the ledger. There is no `certs` folder and no `logs` folder. Seven of the eight supplied Python files need absent libraries: `ph_lp.py`, `ph_conic.py`, `ph_s5.py`, `diag_s5_anchor.py` and `sortie5_sixcontact.py` reach scipy (and through `ph_lp` mpmath), `ph_duality.py` needs mpmath and sympy, and `ph_lattices.py` needs mpmath; only `ph_core.py` is stdlib-only. No supplied file was edited and no `__pycache__` was created in the folder.

### 8.2 The exact core and the Bareiss engine (H2)

`to_laguerre([1, -1], 0)` = `L_1^0`: the naive triangular loop raises `IndexError` when the remainder trims to empty early; the hardened routine zero-pads and returns `[0, 1]`, the exact expected Laguerre coefficients. Round-trips hold for sample polynomials with `alpha` in {0, 21/2, 12}. The fast condition-row builder equals the original per-basis-vector builder exactly on the selftest cases: `m = 9` with omega 3705/100 gives 3 rows, `m = 11` with omegas 3705/100 and 4994/100 gives 5 rows, same rows and same right-hand sides. On the actual `m = 11` condition system (10 unknowns), the Bareiss fraction-free affine basis and exact RREF agree in particular solution, nullspace basis and residuals; the free dimension is 5. On a deterministic consistent active system with a redundant row, the Bareiss active vertex and RREF active vertex both give `[7, -3, 5/2]` with used rows `[0, 1, 2]`. `ph_s5.py` defines `certify_structured_k1` twice; the two function bodies are AST-identical. The driver's selftest source checks exactly four things (fast rows equal original, Bareiss basis satisfies the system, Bareiss vertex equals exact_active_vertex, end-to-end `d=1, m=11` bound within 2% of a sortie-4 reference); it contains no `m=13` or 1431.935029 check, and its fourth check reads `certs/sortie4/P_d1_m11_b1.0_tp1.0_z1.0.json`, which is absent from this folder.

### 8.3 The published construction and the even-sector obstruction (H3)

The published table's `using m = 6` counts forced double zeros, so the polynomial space reaches degree `4*6 + 2 = 26`. Degree 26 has 14 even Laguerre coefficients (`j = 0, 2, ..., 26`); the seven contacts are the six `CE_Z6/100` values plus the isodual contact `T_p = 2441314/100000`, and each contact gives two conditions (value and derivative zero), so there are 14 conditions for 14 coefficients. The exact 14x14 matrix at the printed two-decimal contacts has determinant 26528 modulo 1000003, hence non-zero over Q: the printed values break the vanishing-determinant degeneracy, so the zero polynomial is the only even-sector solution at those contacts. A control with one contact repeated gives determinant zero, showing the test separates singular from non-singular contact sets.

At `m = 33`, `kappa = 0`, the even-sector system has 32 unknowns, 31 rows (one `U(0)=1` row, 16 odd-Laguerre-zero rows and 14 contact rows), rank 31 modulo 1000003 with the augmented rank also 31, so it is consistent over Q and leaves exactly one free parameter, as the report says. It fails the sign conditions for an exact structural reason: the even sector sets all odd Laguerre coefficients of `U` to zero, so the alternating dual is `V = U`; the seven contacts include `omega_0 = T_p`, so `V(T_p) = 0` forces `U(T_p) = 0`, while the `kappa = 0` arbiter requires the strict primal sign `U(T_p) < 0`. Thus no member of the ray can certify. For the parity law, the leading coefficient of the alternating dual satisfies `lc(V) = (-1)^m lc(U)` (checked exactly on sample degrees 9 and 28); with `lc(G) > 0` and `lc(V) > 0`, `m` must be odd, so even degree cannot certify regardless of the LP. The printed `T_p` satisfies `T_p < 8*pi` using `pi > 3.14`, so the contact radius squared `T_p/(2*pi)` is below 4 and the radius is below 2. The exact radius floors to 1.9711 at four decimals (`T_p/(2*pi) = 3.8855...`), so the report's quoted 1.9716 is inconsistent with the printed `T_p`: `2*pi*1.9716^2 > 24.424 > 24.41314` for both rational bounds 3.14159 and 3.14160.

### 8.4 The 13-row ledger and the report's claims (H4)

All 13 rows are `ok: false` and `stage: S5`, `d: 23`; there are 0 certified rows and 7 distinct tags, so 6 tags are repeated by later attempts (`S5_m25_sh4`, `S5_m27_sh4`, `S5_m29_sh4`, `S5_m31_sh4` appear more than once). The exact time total is `10042/5` seconds (2008.4 s). Two rows are exceptions with `why = "S5 exception: name 'max_rounds' is not defined"` (`S5_m31_sh4` and `S5_m29_sh4`, both time 0). The other reasons are root counts: 3, 4, 6, 8 (three times), 10 and 14 distinct roots of `U` in `(T_p, oo)`, 5 and 14 distinct roots of `G` in `(T, oo)`, and one `scout LP failed at every stride`. The `S5_m28_parity` row has time 27/10 s (rounds to 3 s) and reason `scout LP failed at every stride`, not a parity-law rejection; the parity law is proved in §8.3 independently. No row carries a `tripwire` field (the source writes it only for certified rows), so the report's "zero tripwire violations" is vacuous. The stored `nomega` values are {0, 4, 7} and the stored `m` values are {25, 27, 28, 29, 31}; there are no omega-5 rows, no rows with `kappa = 2` recorded, no `seven` or `sevenE` rows and no rows above m=31. The report's feasibility-atlas claims (pass-one feasible for the first four shells, fifth shell infeasible at m=31..39, kappa=2 six/seven-contact infeasibility) are not stored in the ledger and have no pass flag; the two scout rows omit the `kappa` field. The report and the paper claim the selftest re-certified the `m = 13` w3 record 1431.935029 in under a second, but 1431.935 appears nowhere in the source code or ledger; the selftest tests `d = 1, m = 11` against an absent certs folder.

### 8.5 The lattice shells and the controls (H5)

`ph_lattices.py` uses mpmath at 40 digits, absent here, so its Poisson check is not re-run; its exact shell builders are checked in integers and rationals. Direct E8 enumeration gives 240, 2160, 6720, 17520, 30240, 60480 at squared norms 2..12, matching `240 sigma_3(n)` for n = 1..6. A2 scaled shells `4(m^2 + mn + n^2)` match the representation formula `6 sum_{d|N} chi_3(d)` for N = 1..30; the dual A2 scaled shells `(m^2 - mn + n^2)/3` match the same formula for N = 1..30. D4 scaled shells `2 sum n_i^2` over even-parity quadruples give 24 at 4, 24 at 8 and 96 at 12, matching the theta coefficients. Five perturbations are refused: a repeated contact makes the 14x14 determinant zero; an inconsistent linear system is rejected by both the Bareiss and RREF solvers; changing the E8 constant 240 to 239 fails at the first shell; flipping a ledger row to certified fails the zero-certified mark; and repeating a contact in the m=33 even-sector system drops the rank from 31 to 29.

### 8.6 What is taken, refused or left open (H6)

| folder claim | classification |
|---|---|
| 44 files, two identical reports, consolidated manifest comparison | verified on disk; the manifest is the consolidated edition (198 entries, 32 present, 27 match, 5 stale, 166 absent) |
| supplied Python runs in this workspace | refuted: 7 of 8 files need absent scipy, mpmath or sympy; only `ph_core.py` stands alone; no certs or logs folder |
| Laguerre zero-padding hardening | verified: naive fails on `[1, -1]`, hardened returns `[0, 1]` and round-trips |
| fast condition rows equal original | verified exactly on m=9 (3 rows) and m=11 (5 rows) |
| Bareiss affine basis and active vertex equal rational elimination | verified on the actual m=11 system and a control system |
| duplicate `certify_structured_k1` | recorded: two definitions, AST-identical |
| published construction is a linear solve with `4m+2=26` | verified as exact linear algebra; 14 coefficients against 14 conditions, non-zero determinant at the printed 2-dp contacts |
| m=33 even-sector ray has one free parameter | verified: rank 31 in 32 unknowns, consistent; fails by the exact `U = V` sign contradiction at `T_p` |
| parity law forces odd degree | verified from `lc(V)=(-1)^m lc(U)` |
| contact radius 1.9716 | refused as printed: exact radius floors to 1.9711; the inequality `r < 2` holds |
| 13 ledger rows, zero tripwire violations | 13 rows and 0 certified verified; zero tripwire is vacuous (no tripwire field exists on failed rows) |
| m=28 even control failed by parity law in 3 s | ledger says 2.7 s and `scout LP failed at every stride`; parity law itself is proved in §8.3 |
| feasibility atlas: pass-one feasible, fifth shell infeasible, kappa=2 rows | not stored in the ledger; no pass flag, no omega-5 row, no kappa-2 field; left as report claims |
| selftest re-certified m=13 w3 1431.935029 | not in this folder: absent from source and ledger; the selftest tests d=1, m=11 and needs an absent certs folder |
| LP flights, 40-digit Poisson check, sympy symbolic duality test | not re-run: absent libraries and wall-clock search |
| Lean verification | none claimed |

**Taken on the answering path:** the exact fifth-sortie audit `audit`, marks M1–M6, `tool sortie five` with three English routes and five topic routes, `tools sortie-five`, and 10 focused tests. **Left open:** the LP flights, the 40-digit Poisson check, the sympy symbolic test, the unsupported atlas claims and the m=13 selftest claim.

### 8.7 The instrument and checks (H7)

`reasoning/sortie5_audit.py` reads the folder read-only and uses integers, `Fraction` and exact strings only; its JSON reading uses `parse_float=Fraction`; `exactness.module_float_sites` reports no float site. `tool sortie five` answers with the six marks first and has English routes (`show the sortie five audit`, `what does the fifth sortie say`, `what is the six contact construction`) and topic routes (`published`, `ledger`, `core`, `shells`, `manifest`); `tools sortie-five` answers on the command line; both were seen to exit 0 with the figures above. `tests/test_sortie5_audit.py` has 10 tests and passed; `tests/test_idle_parts.py` passed 18 tests. `intake use dimensions_aristotle` ran the GLM route and recorded a pass. No held check ran; no stored measurement was retaken or changed; no Lean verification is claimed.

### 8.8 What the machine gains (H8)

This round gives the GLM four capabilities it did not have before. It can build the exact condition matrix of a pinned-contact packing certificate and test singularity with an exact determinant certificate modulo a prime, instead of trusting a stored LP output. It can verify its own fraction-free linear algebra against rational elimination and use the same routine as a derivation step for new certificate systems. It can derive why a whole family cannot certify — here the even-sector ray collapses because `U = V` forces `U(T_p) = 0` against the required strict sign, and the parity law rules out even degree — rather than reporting only that an LP failed. And it can separate a stored ledger from prose claims: the report's parity-law reason, pass-one feasibility, zero tripwire statement and m=13 selftest record are each checked against what the folder actually stores. The folder also supplies `ph_core.py` and `ph_lattices.py`, the two modules the sortie-6 package imported but did not hold; the exact parts audited here close that dependency gap, and the zero-padding control now protects the GLM's own Laguerre transforms on even-sector inputs.

*Last altered 20 December 2026 (Phase 409: the pre-registered fifth-sortie folder read is closed; all eight marks H1–H8 are met, the exact audit is in `reasoning/sortie5_audit.py`, and §8 records the taken, refused and left-open claims).*
