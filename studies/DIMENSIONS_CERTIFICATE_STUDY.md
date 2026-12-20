# The phantom-hunt certificate folder — exact rational Cohn–Elkies certificates and the E8 shells

## Tier 0 — the coarse read

**Question.** Does folder `phantom-hunt-certrep/` of the supplied `dimensions_aristotle` item — the second-sortie phantom-hunt certificate-reproduction sequence — give the GLM a real exact instrument, and do its five stored rational certificates and E8 shell counts hold under an independent exact check?

**Verdict.** Not measured yet: the folder is read and its claims are declared below; no module or tool of this round exists, and §8 is written after the measurement.

**Deciding figure.** Not measured yet; the eight marks H1–H8 below fix it before any code of the round.

**Recomputed by.** `glm_universal.reasoning.cohn_elkies.audit`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 20 December 2026 by the intake round of Phase 406 (directives D13, D22 and D23): the pre-registration of the D23 folder read of `dimensions_aristotle/phantom-hunt-certrep/`, written before any module of the round exists.*

## 0. What this document is

A **pre-registration** for one folder read under D23. The supplied item `dimensions_aristotle` is at *tested* in the intake ledger; its study [`DIMENSIONS_ARISTOTLE_STUDY.md`](DIMENSIONS_ARISTOTLE_STUDY.md) re-derived the sextet atlas and Lemma EIO in §8 and §9 and left the item's remaining folders in its D23 register (three `named`, seven `unread`). This round reads one of the unread folders: `phantom-hunt-certrep/`, the certificate-reproduction sequence. It is a pre-registration written before the module of the round exists; §8 is written after the measurement.

The item is [`source_material/ToDo/dimensions_aristotle`](../source_material/ToDo/dimensions_aristotle) (kind: full study). The folder `phantom-hunt-certrep/` holds 26 files: 8 Python (`src/ph_core.py`, `ph_duality.py`, `ph_lattices.py`, `ph_lp.py`, `run_gates.py`, `smoke_core.py`, `hunt_d23.py`, `diag_plain_lp.py`), 5 certificate JSONs (`certs/d1_cert.json`, `d2`, `d3`, `d4`, `d8`), `gate_verdicts.json`, 6 gate logs (`logs/gate0_engine.log`, `gateA_duality.log`, `gateB_reproduction.log`, `gateC_poisson.log`, `gateD_certifier.log`, `gateE_d23gate.log`), `comparison_table.csv`, `MANIFEST.txt`, 2 markdown (`README.md`, `gate_report.md`), 1 TeX (`report/report.tex`) and 1 `.DS_Store`. The `MANIFEST.txt` lists 25 files including `report/report.pdf`; the round checks the manifest against the disk.

## 1. What the folder offers, and what is taken

The folder offers a **certificate-reproduction sequence** for the linear-programming bounds of Cohn and Elkies:

* **An exact rational engine** over Q (`ph_core.py`): a polynomial ring, the Laguerre basis `L_j^(alpha)` with `alpha = d/2 - 1`, an exact monomial ↔ Laguerre map, a Sturm chain root count on a half-line, an exact multiplicity audit, and two half-line certifiers.
* **A structured certificate family** (`ph_lp.py`): `f(x) = exp(-pi beta |x|^2) U(2 pi beta |x|^2)` with `U(t) = -(t - T_p)^2 G(t)` (an exact double contact at the rational `T_p`) and `V(t) = sum_j (-1)^j a_j L_j^(alpha)(t) = prod (t - omega)^2 W(t)` (exact double zeros at rational `omegas`), with `V >= 0` on `[0, oo)`. The exact bound is `Delta <= beta^(d/2) / V(0)`, so `Delta^2 <= beta^d / V(0)^2` is a rational number.
* **Five stored certificates**, one per dimension `d = 1, 2, 3, 4, 8` (`certs/d*_cert.json`): `beta`, `T_p`, `m`, `kappa`, `omegas`, the exact monomial and Laguerre coefficient lists of `U` and `V`, `V0`, `bound_square_exact`, the 40-digit `bound_decimal_40` and `certified_r2`.
* **Gate logs** 0, A, B, C, D, E and a `gate_report.md` saying all gates pass, E is "unlocked + smoked" and the d=23 hunt is deferred.
* **A float LP search** (numpy/scipy/HiGHS) that found the bounds, the claim that the unstructured grid LP is unbounded (the "cancellation ray"), a 40-digit mpmath Poisson identity check on four lattices, the parity law that the degree `m` must be odd, and direct E8 shell counts against `240 sigma_3(n)` for `|x|^2 = 2, 4, 6, 8, 10, 12`.
* **Published comparisons** (`comparison_table.csv`): the certified bounds against published LP and achieved centre densities for `d = 1, 2, 3, 4, 8`, and the `no-cert` rows for `d = 24`; the d=23 smoke certificate.

**What is taken this round** is the exact, checkable content: whether the five stored certificates really carry the rational structure they claim (Laguerre identity, exact double roots, half-line positivity, exact bound square, 40-digit decimal), the parity law on those certificates, the E8 shell counts and the exact tripwire against the achieved densities. If it survives, the checker goes on the answering path as an exact instrument over those certificates.

**Left open (not taken):** the float LP search and its "cancellation ray" (numpy and scipy, and D7 forbids float on a result path); the 40-digit mpmath Poisson verification (mpmath is absent from `.venv` and the check is numeric); the d=23 smoke certificate and the d=24 no-cert row; the published LP values themselves; any new Cohn–Elkies optimisation; and a Lean proof of the Sturm certificate.

## 2. The questions

* **Q1.** What does the folder actually contain, file by file, and does the manifest match the disk?
* **Q2.** Does the folder's exact rational engine (Laguerre basis, Sturm counts, multiplicity, certifiers) reproduce the folder's own Gate 0 and Gate D self-tests when rebuilt independently in `Fraction`?
* **Q3.** Does each of the five stored certificates satisfy the structured conditions exactly: `U` and `V` from the Laguerre coefficients, `U(0) = 1`, a double root at `T_p` with `G > 0` beyond it, double zeros at the `omegas` with `W > 0` beyond `0`, `V0 = V(0)`, `bound_square_exact = beta^d / V0^2`, and the 40-digit decimal?
* **Q4.** Does the parity law hold: is `m` odd in every certificate, and does the exact leading-coefficient identity force it?
* **Q5.** Do the direct E8 shell counts match `240 sigma_3(n)` and the stored `gateC_poisson.log`?
* **Q6.** Do the controls separate: do perturbed certificates fail, does the folder's unused opposite-sign dual helper refuse them, and do the exact bound squares clear the achieved densities?
* **Q7.** What of the folder is taken, refused or left open — in particular the float LP, the 40-digit Poisson check, the d=23 smoke certificate and the d=24 no-cert row?
* **Q8.** Can the exact certificate audit be reached by a tool and an English question, with focused tests, exact arithmetic, no float and no held check?

## 3. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| H1 | the folder read | all 26 files of `phantom-hunt-certrep/` are classified by type and role; `MANIFEST.txt`'s 25 entries are compared with the disk and any listed file missing from disk is named; `phantom-hunt-certrep/` moves from `unread` to `taken` in the `dimensions_aristotle` folder register; supplied bytes are unchanged | pending |
| H2 | the exact engine rebuilt | in `Fraction` only: Laguerre basis `L_j^(alpha)`, exact monomial ↔ Laguerre round trip, Sturm root count on half-lines, exact multiplicity audit, half-line positivity; the 5 Gate 0 self-tests and the 7 Gate D certifier self-tests reproduce their stored outcomes | pending |
| H3 | the five stored certificates | for every `d` in 1, 2, 3, 4, 8: `U_monomial` equals `from_laguerre(U_laguerre, d/2 - 1)` and `V_monomial` equals `from_laguerre([(-1)^j a_j], d/2 - 1)`; `U(0) = 1`; `mult(U, T_p) = 2` with negative Taylor coefficient and `G = -U/(t - T_p)^2` positive on `[T_p, oo)`; each `omega` is an exact double root of `V`; `W = V / prod (t - omega)^2` has `W(0) > 0`, `lc(W) > 0` and no distinct root in `(0, oo)`; `V0 = V(0)`; `bound_square_exact = beta^d / V0^2`; `bound_decimal_40` is the nearest 40-significant-digit decimal to `sqrt(bound_square_exact)`, checked in exact integer arithmetic | pending |
| H4 | the parity law | the leading-coefficient identity `lc(V) / lc(U) = (-1)^m` and `lc(U) = -lc(G)` holds exactly on every certificate; every certified degree `m` is odd; with `G > 0` beyond `T_p` and `V >= 0` beyond `0` the exact sign identity forces `m` odd | pending |
| H5 | the E8 shells | direct enumeration of the E8 lattice vectors gives `240, 2160, 6720, 17520, 30240, 60480` at `|x|^2 = 2, 4, 6, 8, 10, 12`, equal to `240 sigma_3(n)` and to the stored `gateC_poisson.log` | pending |
| H6 | the controls and refusals | at least four perturbations of a stored certificate are rejected by the exact verifier (a changed `T_p`, a changed `omega`, a sign-flipped `V`, a deleted double factor); the folder's unused `ph_core.certify_dual_halfline` refuses every stored certificate because its sign is the opposite of the Cohn–Elkies `V >= 0` condition; and every exact `bound_square_exact` strictly exceeds the square of the achieved centre density (`1/4, 1/12, 1/32, 1/64, 1/256` for `d = 1, 2, 3, 4, 8`) | pending |
| H7 | what is taken, refused or left open | the folder's claims are classified in a table: the exact certificate verifier and E8 shell counts taken; the float LP search, the 40-digit mpmath Poisson check, the d=23 smoke certificate, the d=24 no-cert row and the published values refused or named as not taken; the item's own gate report read as the item's claim, not re-run | pending |
| H8 | available to the GLM | `reasoning/cohn_elkies.py` holds the audit in integers and `Fraction` only (no float); `tool cohn elkies` and its English routes answer with the marks first; `tools cohn-elkies` answers on the command line; focused tests pass; the `dimensions_aristotle` record carries `glm_use` and the evidence; no held check ran, no stored measurement was changed or retaken, and no Lean verification is claimed | pending |

## 4. Controls

* **Perturbed certificates.** Four perturbations of a stored certificate must each be refused by the exact verifier: a changed `T_p` (the double root is lost), a changed `omega` (the prescribed double zero is lost), a negated `V` (`W(0) < 0` fails the `V >= 0` side), and `V` with a deleted double factor (the exact division leaves a remainder).
* **The folder's own opposite-sign helper.** `ph_core.certify_dual_halfline` requires `W(T_q) < 0`, the opposite of the `V >= 0` condition the pipeline certifies with (`W > 0`); it is checked on the stored certificates, and the sign convention is settled from the actual certifier in `ph_lp.certify_structured`, not from the docstring.
* **The exact tripwire.** The bound is an upper bound on the centre density; its exact square is compared in `Fraction` with the exact square of the achieved centre density (`1/4, 1/12, 1/32, 1/64, 1/256` for `d = 1, 2, 3, 4, 8`), so no float enters the separation.
* **The E8 shell control.** The shell counts are obtained by direct lattice enumeration, not by quoting `240 sigma_3(n)`; the formula is then compared against the enumeration and against the stored log.
* **The good case and the broken case on a small synthetic certificate.** A tiny valid certificate is accepted by the rebuilt verifier, and the same certificate with one broken condition is rejected, so the verifier is known to accept as well as refuse.

## 5. Lean obligations

No Lean file is written this round. The finite claims (polynomial identities, Sturm root counts, multiplicity audits, the parity sign identity, the E8 shell enumeration) are exact `Fraction` and integer statements verified by execution; no Lean verification is claimed. The Lean obligations L1–L5 of `DIMENSIONS_ARISTOTLE_STUDY.md` §5 remain the owner's build.

## 6. What this round does not do

* It does not run the float LP search (numpy/scipy/HiGHS), the 40-digit mpmath Poisson identity check, or any numerical approximation as a result; it does not take the "cancellation ray" as exact.
* It does not take the d=23 smoke certificate or the d=24 no-cert row, and it does not try to reproduce the published LP values.
* It does not edit, rename or date anything under `source_material/`; the supplied folder stays byte as supplied.
* It does not read or run any other folder of `dimensions_aristotle`; it does not run any held check, the cache census, a pinned take or a sign-off gate; it does not retake or change a stored measurement; it does not claim Lean verification.

## 7. Files

* `source_material/ToDo/dimensions_aristotle/phantom-hunt-certrep/` — the folder read (26 files; byte as supplied).
* `studies/DIMENSIONS_CERTIFICATE_STUDY.md` — this study; `studies/DIMENSIONS_CERTIFICATE_STUDY.yaml` — its manifest.
* `studies/DIMENSIONS_ARISTOTLE_STUDY.md` — its folder register: `phantom-hunt-certrep/` moves from `unread` to `taken`.
* `src/glm_universal/reasoning/cohn_elkies.py` — the exact certificate audit and its marks.
* `src/glm_universal/runtime/toolbox.py` (`tool cohn elkies`, its English routes), `src/glm_universal/tools.py` (`tools cohn-elkies`).
* `src/glm_universal/tests/test_cohn_elkies.py` — the focused tests; `src/glm_universal/tests/README.md` — its row.
* `source_material/INTAKE.yaml` — the `dimensions_aristotle` record: `glm_use`, evidence and next step.

## 8. The result

Not measured yet. §8 is written after the measurement.
