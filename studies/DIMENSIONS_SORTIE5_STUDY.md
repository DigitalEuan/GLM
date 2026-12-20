# The fifth sortie — the six-contact construction, its exact engine, and the wall ledger

## Tier 0 — the coarse read

**Question.** What does folder `Designed-Dimensions_fifth-sortie/` of the supplied `dimensions_aristotle` item hold that the GLM can check exactly, and do its claims stand: the fraction-free Bareiss engine, the Laguerre zero-padding fix, the published six-contact construction read as a linear solve in the even self-dual sector, the 13-row flight ledger and the lattice shell data?

**Verdict.** Not measured yet — this document pre-registers the folder read and its marks; §8 is written after the measurement.

**Deciding figure.** Not measured yet.

**Recomputed by.** `glm_universal.reasoning.sortie5_audit.audit`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 20 December 2026 by the intake round of Phase 409 (directives D13, D22 and D23): the pre-registration of the D23 folder read of `dimensions_aristotle/Designed-Dimensions_fifth-sortie/`, written before any module of the round exists.*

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
| H1 | the folder read | all 44 files of `Designed-Dimensions_fifth-sortie/` are classified by type and role; the two report copies match; `MANIFEST-consolidated.txt` is compared with the disk (present, matching, stale, absent, extra); the imports of the eight supplied Python files are checked and those that cannot run in this workspace are named; `Designed-Dimensions_fifth-sortie/` moves from `unread` to `taken` in the `dimensions_aristotle` register; supplied bytes are unchanged | pending |
| H2 | the exact core and engine claims | the naive `to_laguerre` fails on `[1, -1]` with `alpha = 0` and the hardened routine returns `[0, 1]`; round-trips hold; the fast condition rows equal the original rows exactly on `m = 9` (one omega) and `m = 11` (two omegas); the Bareiss affine basis and active vertex agree with exact rational elimination on the same system and on a control system; `certify_structured_k1` has two identical definitions; the selftest source is read and its actual checks are stated | pending |
| H3 | the published construction and even sector | `4*6 + 2 = 26`; 14 even Laguerre coefficients for degree 26 against 14 double-zero conditions at the seven printed contacts; the 14x14 determinant is non-zero over the rationals (certified modulo a prime) and a repeated-contact control has determinant zero; at `m = 33` the 31-row even-sector system in 32 unknowns is consistent over the rationals and leaves one free parameter; the even sector gives `U = V`, so the contact at `T_p` forces `U(T_p) = 0` against the strict primal sign `U(T_p) < 0`; the parity law makes even degree impossible; `T_p < 8*pi` and the contact radius is below 2, with the quoted 1.9716 checked against the exact radius | pending |
| H4 | the ledger and the report | all 13 rows are read: 0 certified, 7 distinct tags, duplicate count, exact time total, exception rows (`max_rounds` not defined), wall reasons, the m=28 parity row; the report's ledger claims are classified as supported, vacuous or absent; the `m = 13` w3 record 1431.935029 is searched in the folder and its absence from the selftest source is recorded | pending |
| H5 | the lattice shells and controls | E8 enumeration matches 240 sigma_3(n) for n = 1..6; the A2 scaled shell counts match the representation formula on a stated range; the D4 scaled shell counts match the known theta coefficients up to a stated shell; four perturbations are refused (repeated contact determinant zero, inconsistent linear system rejected, E8 constant changed fails, ledger row flipped or even-sector rank dropped fails) | pending |
| H6 | what is taken, refused or left open | the claims are classified in a table: folder census, exact core, Bareiss solver, published-construction determinant, m=33 ray and sign obstruction, parity law, shell counts taken; the LP flights, 40-digit Poisson checks, sympy symbolic test, lost atlas claims, report's selftest m=13 claim and the rounded radius slip refused or left open | pending |
| H7 | available to the GLM | `reasoning/sortie5_audit.py` holds the audit in integers, `Fraction` and exact strings only (no float); `tool sortie five` and its English routes answer with the marks first; `tools sortie-five` answers on the command line; focused tests pass; the `dimensions_aristotle` record carries `glm_use` and the evidence; no held check ran, no stored measurement was changed or retaken, and no Lean verification is claimed | pending |
| H8 | the folder's value to the machine | the round states in study §8 how the exact-Bareiss engine, the decoded even-sector construction and the ledger audit let the GLM derive answers instead of quoting a stored table | pending |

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

**Not measured yet.** The pre-registration is §1–§4; this section is written after the measurement and closes the round.
